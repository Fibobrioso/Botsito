"""Las comprobaciones con velas de la entrada de un mes de NAS100 (PREMISA-NASDAQ-FRASES.md, F8).

Rama `trabajo/huso-libro-nas100`, escrito y probado con datos inventados y con las velas publicas de
2023, antes de que llegue ningun libro. Tres ordenes, cada una con su salida corta:

    uv run python scripts/velas_nas100.py escala --carpeta <raiz de crudos> --dia AAAA-MM-DD
        [--bajar]
    uv run python scripts/velas_nas100.py dias-sin-velas --dataset <id> --mes AAAA-MM
    uv run python scripts/velas_nas100.py precios --libro <xlsx> --mes AAAA-MM
        --precio-por-punto <1, 10, 0.1...> --dataset <id> [--pestana <nombre exacto de la hoja>]

`escala` dice que potencia de diez pone la mediana del precio de un dia en el nivel del Nasdaq 100
de 2024, y la usa quien congela: aqui no se fija. Lee `<carpeta>/USATECHIDXUSD/<dia>.bi5`; con
`--bajar`, si no esta, lo baja y lo deja ahi. Nunca escribe un manifiesto.

`dias-sin-velas` da la lista que pide la declaracion de `scripts/medir_premisa_nasdaq.py`: los dias
de lunes a viernes, en `huso_operativa`, sin ninguna vela. Aparte, los dias UTC que el manifiesto da
por ausentes o por vacios: pueden ser de la descarga y no del mercado, y se comprueban antes.

`precios` mira las tres reglas de F8 con el libro YA declarado en `libros.yaml`. Dice si o no y, si
es no, que regla falla y en cuantas filas. Nunca un precio, una fecha ni un numero de fila, y nunca
lee el resultado en USD. Avisa si una fila llenada no trae cuando salio, o dice que salio antes de
entrar, porque ahi para el comando de la premisa. LO QUE NO VE: las filas sin fecha de entrada o de
otro mes, que no se cuentan en ningun sitio; un stop multiplicado por cien que siga dentro de lo que
recorrio el mes; ni si la distancia al stop es un numero entero de unidades minimas, que mira aquel.

Codigos: 0, sale; 3, `precios` dice no; 1, no se pudo mirar; 2, los argumentos.
"""

from __future__ import annotations

import argparse
import statistics
import sys
from collections.abc import Mapping, Sequence
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from typing import Any, cast
from zoneinfo import ZoneInfo

from huso_nas100 import (
    ERRORES,
    NO_SE_PUDO,
    RAIZ,
    SALIDA_DEL_LIBRO,
    HusoError,
    huso_operativa,
    instrumento_de,
    leer,
    manifiesto_del_mes,
    mes_valido,
    mirar_por_dentro,
    numero_de,
    potencia_de_diez,
    sin_llenar,
    velas_de,
)
from medir_premisa_nasdaq import dias_de_mercado, instante

from botsito.corpus.libro import PESTANA_OPERACIONES
from botsito.corpus.libros import Lectura, declaracion_de
from botsito.data.dukascopy import (
    Descarga,
    DescargaError,
    FormatoBi5Error,
    con_cache,
    decodificar_bi5,
    descarga_http,
    es_plana_sin_volumen,
    url_dia,
)
from botsito.data.velas import a_datetime

SALE, DICE_NO = 0, 3
# El nivel del Nasdaq 100 en 2024, en puntos (encargo de la rama, D5a). El maximo es cuatro veces el
# minimo: como mucho cabe una potencia de diez.
NIVEL = (10_000, 40_000)
MARGEN = Fraction(1, 10)  # F8: la decima parte de lo que recorrio el mes
COLUMNAS = ("dateStart", "entryPrice", "initialSL", SALIDA_DEL_LIBRO, "dateEnd")
REGLAS = ("entrada", "salida", "stop")


# --------------------------------------------------------------------------------- escala
def potencia(mediana: int) -> int:
    """La unica potencia de diez que pone la mediana en su nivel. La escala de un manifiesto es un
    entero, asi que no se prueba nada por debajo de 1."""
    minimo, maximo = NIVEL
    escala = 1
    while mediana > maximo * escala:
        escala *= 10
    if mediana < minimo * escala:
        raise HusoError("ninguna potencia de diez pone la mediana del precio en su nivel: se para")
    return escala


def escala(
    raiz: Path, carpeta: Path, dia: date, bajar: bool, descarga: Descarga = descarga_http
) -> list[str]:
    simbolo = instrumento_de(raiz)
    fichero = carpeta / simbolo / f"{dia.isoformat()}.bi5"
    cuerpo: bytes | None
    if fichero.is_file():
        cuerpo = fichero.read_bytes()
    elif bajar:
        cuerpo = con_cache(carpeta, descarga)(url_dia(simbolo, dia))
    else:
        raise HusoError("el dia no esta en la carpeta; con --bajar se baja")
    if cuerpo is None:
        raise HusoError("el proveedor no tiene ese dia: prueba con otro de mercado")
    cierres = [
        int(v.cierre) for v in decodificar_bi5(cuerpo, dia)[0] if not es_plana_sin_volumen(v)
    ]
    if not cierres:
        raise HusoError("ese dia no tiene ninguna vela con mercado: prueba con otro")
    return [
        f"VELAS de {simbolo} en ese dia: {len(cierres)}",
        f"ESCALA: {potencia(statistics.median_low(cierres))}",
    ]


# ------------------------------------------------------------------------- dias-sin-velas
def dias_sin_velas(raiz: Path, dataset: str, mes: str) -> list[str]:
    manifiesto = manifiesto_del_mes(raiz, dataset, mes)
    zona = ZoneInfo(huso_operativa(raiz))
    con_velas = {
        a_datetime(v.inicio).astimezone(zona).date().isoformat()
        for v in velas_de(raiz, manifiesto).velas
    }
    de_lunes_a_viernes = dias_de_mercado(mes, ())
    sin = [dia for dia in de_lunes_a_viernes if dia not in con_velas]

    def toca(dia: str) -> bool:
        """Si el dia UTC cae, entero o en parte, en uno de lunes a viernes del mes."""
        inicio = datetime.combine(date.fromisoformat(dia), time(), tzinfo=UTC)
        bordes = (inicio, inicio + timedelta(days=1, minutes=-1))
        return any(b.astimezone(zona).date().isoformat() in de_lunes_a_viernes for b in bordes)

    salida = [
        f"DATASET: {manifiesto['dataset_id']}",
        f"DIAS de lunes a viernes sin ninguna vela, en {zona.key}: {len(sin)}",
        *(f"- {dia}" for dia in sin),
    ]
    for que, clave in (("ausentes (404)", "ausentes"), ("vacios", "sin_datos")):
        dias = sorted(str(d) for d in manifiesto["dias"][clave] if toca(str(d)))
        salida.append(f"APARTE, dias UTC que el manifiesto da por {que}: {len(dias)}")
        salida += [f"- {dia}" for dia in dias]
        if dias:
            salida.append("  pueden ser de la descarga: se comprueban antes de declarar la lista")
    return salida


# --------------------------------------------------------------------------------- precios
def mes_de_la_salida(
    fila: Mapping[str, str | None], lecturas: Sequence[Lectura], zona: ZoneInfo
) -> str | None:
    """El mes en que salio una fila; None si no se lee, si no cabe en el calendario o si es de antes
    de la entrada: esa fecha no dice de que mes es la salida."""
    try:
        fin = instante(str(fila.get("dateEnd") or ""), lecturas)
        if fin is None or fin < datetime.fromisoformat(str(fila["_instante_utc"])):
            return None
        fin.astimezone(zona) + timedelta(days=1)  # como lo mira el comando de la premisa
        return fin.astimezone(zona).strftime("%Y-%m")
    except OverflowError:
        return None


def precios(
    raiz: Path,
    libro: Path,
    mes: str,
    precio_por_punto: Decimal,
    dataset: str,
    pestana: str = PESTANA_OPERACIONES,
) -> tuple[int, list[str]]:
    manifiesto = manifiesto_del_mes(raiz, dataset, mes)
    huso = huso_operativa(raiz)
    zona = ZoneInfo(huso)
    declaracion = declaracion_de(raiz, libro)
    serie = velas_de(raiz, manifiesto)
    del_mes = [
        v for v in serie.velas if a_datetime(v.inicio).astimezone(zona).strftime("%Y-%m") == mes
    ]
    if not del_mes:
        raise HusoError("el mes no tiene ninguna vela")
    minimo = Fraction(min(int(v.minima) for v in del_mes), serie.escala)
    maximo = Fraction(max(int(v.maxima) for v in del_mes), serie.escala)
    recorrido = maximo - minimo
    desde, hasta = minimo - recorrido * MARGEN, maximo + recorrido * MARGEN

    def puntos(celda: str | None) -> Fraction | None:
        x = numero_de(celda)
        return None if x is None else Fraction(x) / Fraction(precio_por_punto)

    mirar_por_dentro(libro, mes, pestana, COLUMNAS)
    filas = leer(libro, mes, pestana, COLUMNAS, declaracion, huso)
    llenadas = [f for f in filas if not sin_llenar(f.get(SALIDA_DEL_LIBRO))]
    if not llenadas:
        raise HusoError("el libro no tiene ninguna fila llenada en el mes: no hay nada que mirar")
    fallan = dict.fromkeys(REGLAS, 0)
    sin_stop = de_otro_mes = sin_instante = 0
    for f in llenadas:
        entrada = puntos(f.get("entryPrice"))
        fallan["entrada"] += entrada is None or not desde <= entrada <= hasta
        sale_en = mes_de_la_salida(f, declaracion.lecturas, zona)
        sin_instante += sale_en is None
        if sale_en is not None and sale_en != mes:
            de_otro_mes += 1
        else:
            salida = puntos(f.get(SALIDA_DEL_LIBRO))
            fallan["salida"] += salida is None or not desde <= salida <= hasta
        if not str(f.get("initialSL") or "").strip():
            sin_stop += 1
        elif entrada is not None:
            stop = puntos(f.get("initialSL"))
            fallan["stop"] += stop is None or abs(entrada - stop) > recorrido
    casa = not any(fallan.values())
    lineas = [
        f"FILAS llenadas: {len(llenadas)}; sin llenar, fuera: {len(filas) - len(llenadas)}; sin "
        f"stop inicial, fuera de la regla del stop: {sin_stop}; con la salida en otro mes, fuera "
        f"de la regla de la salida: {de_otro_mes}; sin instante de salida que valga, miradas como "
        f"del mes: {sin_instante}",
        f"PRECIOS: {'si' if casa else 'no'}",
        *(f"- falla {regla}: {n} filas" for regla, n in fallan.items() if n),
    ]
    if sin_instante:
        lineas.append(
            f"AVISO: {sin_instante} filas llenadas no traen cuando salieron, no se lee o es antes "
            "de entrar: el comando de la premisa para en la primera"
        )
    return SALE if casa else DICE_NO, lineas


# ------------------------------------------------------------------------- los argumentos
def _dia(texto: str) -> date:
    try:
        return date.fromisoformat(texto)
    except ValueError:
        raise argparse.ArgumentTypeError("el dia va como AAAA-MM-DD") from None


def main(argv: Sequence[str], descarga: Descarga = descarga_http) -> int:
    cast(Any, sys.stdout).reconfigure(encoding="utf-8", newline="\n")
    p = argparse.ArgumentParser(prog="velas_nas100.py", description="Velas de NAS100 (F8)")
    ordenes = p.add_subparsers(dest="orden", required=True)
    e = ordenes.add_parser("escala")
    e.add_argument("--carpeta", required=True, type=Path)
    e.add_argument("--dia", required=True, type=_dia)
    e.add_argument("--bajar", action="store_true")
    d = ordenes.add_parser("dias-sin-velas")
    q = ordenes.add_parser("precios")
    q.add_argument("--libro", required=True, type=Path)
    q.add_argument("--precio-por-punto", required=True, type=potencia_de_diez)
    q.add_argument("--pestana", default=PESTANA_OPERACIONES)
    for o in (d, q):
        o.add_argument("--dataset", required=True)
        o.add_argument("--mes", required=True, type=mes_valido)
    for o in (e, d, q):
        o.add_argument("--raiz", type=Path, default=RAIZ)
    a = p.parse_args(list(argv))
    codigo = SALE
    try:
        if a.orden == "escala":
            lineas = escala(a.raiz, a.carpeta, a.dia, a.bajar, descarga)
        elif a.orden == "dias-sin-velas":
            lineas = dias_sin_velas(a.raiz, a.dataset, a.mes)
        else:
            codigo, lineas = precios(
                a.raiz, a.libro, a.mes, a.precio_por_punto, a.dataset, a.pestana
            )
    except (*ERRORES, DescargaError, FormatoBi5Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return NO_SE_PUDO
    print("\n".join(lineas))
    return codigo


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
