"""La medida del backtest del trader con costes: las dos medidas de ADR-0100 §3 y su lectura de §4.

Rama `trabajo/preparacion-julio-2024` (docs/validation/PREPARACION-JULIO-2024.md), R4.10. Escrito
y probado antes de que llegue julio de 2024: en esa rama no se ejecuto sobre ningun libro real.

EL CRITERIO no vive aqui, y este guion no lleva ninguna cifra dentro. Lo lee, bajo la raiz que llega
por argumento, de `docs/plan/MEDIDA-COSTES-2024.yaml` (ADR-0101, fijado por
`tests/unit/test_medida_costes_2024.py`), de `docs/plan/PREMISA-COSTES.yaml` (ADR-0100, fijado por
`tests/unit/test_premisa_costes.py`), de `knowledge/cases/criterio_fidelidad.yaml` (el bloque
`rentabilidad`, `escala_puntos` y `construccion`), de `docs/plan/META-TECHO-PAREJAS.yaml` y de
`huso_operativa` en `knowledge/spec/parametros.yaml`.

LA DECLARACION es un yaml que escribe la rama de entrada ANTES de leer ninguna fila y que vive en
sus anexos (su forma, con un ejemplo inventado, en PREPARACION-JULIO-2024.md, «La declaracion»):

    declarado_el: "AAAA-MM-DD"
    rama: trabajo/<rama de entrada>
    nunca_operados:                 # la linea escrita del trader, citada tal cual
      - cita: <texto literal, que tiene que estar en la fuente>
        fuente: docs/validation/<informe>.md
        meses: ["2024-01", "2024-07"]
    meses:
      "2024-01":
        libro: {ruta: <ruta absoluta del libro>, sha256: <sha256 de sus bytes>}
        pestana: <la pestana de operaciones, escrita antes de abrir>
        cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, <columna del control>]
        filas: <numero de filas del mes en el libro>
        dias_de_mercado: {primero: "AAAA-MM-DD", ultimo: "AAAA-MM-DD"}
        cuando_vale: <estado>
        no_operadas: [<numero de fila>, ...]   # solo enero: la regla 1 del recuadro
        columna_control: <la columna del resultado en USD>
        que_falto: <texto>                      # solo, y siempre, con «no válida»

El numero de fila de `no_operadas` es la posicion de la fila entre las del mes, en el orden del
libro (el `_orden` del lector cuando se le piden todos los dias naturales del mes); nunca su fecha.

Uso (la raiz, la declaracion y cada libro, por argumento; nada sale de `__file__` ni del directorio
de trabajo, y la ruta de cada libro es absoluta y la misma que declara):

    uv run python scripts/medir_premisa_costes.py --raiz <repo> --declaracion <yaml> \\
        --libro 2024-01=<ruta> --libro 2024-07=<ruta>

Sale con 0 si calculo, con 3 si no calcula nada (y dice por que) y con 2 ante un error, que para sin
imprimir ninguna fila, ninguna cifra y ningun recuento del total.

LO QUE IMPRIME (`imprime` y `no_imprime` del criterio): por mes, solo recuentos; del total, N, la
mediana de D (en pips), el recuento del control y, para cada medida y cada forma del spread, la
esperanza, los dos percentiles y la lectura de §4, y la lectura de la medida por ADR-0101, cada
linea con el rotulo del recuadro de enero. Nunca un R, un precio, una fecha ni un resultado de una
operacion o de un dia, ni la esperanza o los percentiles de un mes solo.
"""

from __future__ import annotations

import argparse
import calendar
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, cast

from botsito.cases.criterio_fidelidad import (
    CriterioError,
    CriterioRentabilidad,
    PosicionCerrada,
    cargar_criterio,
    remuestreo_por_dias,
)
from botsito.comun.yaml_estricto import YamlError, leer_yaml
from botsito.config.registro import RegistroError, cargar_registro
from botsito.corpus.libro import LibroError, filas_de_los_dias
from botsito.corpus.libros import LibrosError, declaracion_de, sha256_de

PREMISA = Path("docs") / "plan" / "PREMISA-COSTES.yaml"
MEDIDA = Path("docs") / "plan" / "MEDIDA-COSTES-2024.yaml"
META = Path("docs") / "plan" / "META-TECHO-PAREJAS.yaml"
PARAMETROS = Path("knowledge") / "spec" / "parametros.yaml"

CALCULO = 0
ERROR = 2
NO_CALCULA = 3

CLAVES_DECLARACION = frozenset({"declarado_el", "rama", "nunca_operados", "meses"})
CLAVES_MES = frozenset(
    {
        "libro",
        "pestana",
        "cabeceras",
        "filas",
        "dias_de_mercado",
        "cuando_vale",
        "no_operadas",
        "columna_control",
    }
)
QUE_FALTO = "que_falto"
CLAVES_NUNCA = frozenset({"cita", "fuente", "meses"})
INSUFICIENTE = "insuficiente"
MEDIDAS = (("por_riesgo", "R por riesgo"), ("con_lote_fijo", "R con lote fijo"))
SIN_STOP = "sin stop inicial"
NO_OPERADA = "no operada (regla 1 del recuadro)"


class MedidaError(ValueError):
    """Para sin imprimir ninguna fila: el mensaje nombra el mes y la regla, nunca un valor."""


class SinCalculoError(ValueError):
    """No se calcula nada, y se dice por que."""


# --------------------------------------------------------------------------- el criterio


@dataclass(frozen=True)
class Criterio:
    """Lo que el guion lee del repo: nada de esto se escribe aqui."""

    propuestos: tuple[str, ...]
    maximo_de_meses: int
    con_la_excepcion: str
    estado_con_la_excepcion: str
    comprobado: str
    no_valida: str
    dias_con_la_excepcion: tuple[str, str]
    meses_de_la_extension: frozenset[str]
    fecha: str
    lado: str
    compra: str
    venta: str
    entrada: str
    stop_inicial: str
    salida: str
    escala: int
    puntos_por_pip: int
    spread_pips: Decimal
    c_pips: Decimal
    formas: tuple[str, str]
    rentabilidad: CriterioRentabilidad
    percentil_alto: int
    alto_minimo: Decimal
    orden_de_lectura: tuple[str, ...]
    huso: str
    rotulo: str


def _mes_de(texto: str) -> tuple[int, int]:
    anio, mes = texto.split("-")
    return int(anio), int(mes)


def cargar_el_criterio(raiz: Path) -> Criterio:
    """Los cinco ficheros, bajo la raiz que llega por argumento."""
    try:
        premisa = leer_yaml(raiz / PREMISA)["backtest_del_trader"]
        medida = leer_yaml(raiz / MEDIDA)
        meta = leer_yaml(raiz / META)["propios"]
        criterio = cargar_criterio(raiz)
        huso = cargar_registro(raiz / PARAMETROS).texto("huso_operativa")
        propuestos = tuple(str(m) for m in premisa["meses"]["propuestos"])
        (anio,) = {_mes_de(m)[0] for m in propuestos}
        numeros = {_mes_de(m)[1] for m in criterio.construccion}
        numeros -= {_mes_de(m)[1] for m in propuestos}
        cuando = medida["cuando_vale"]
        dias = medida["dias_de_mercado"]["con_la_excepcion"]
        columnas = medida["columnas"]
        primera, segunda = (str(f) for f in medida["medidas"]["formas_del_spread"])
        if INSUFICIENTE not in premisa["lectura"]["antes"] or criterio.rentabilidad is None:
            raise KeyError(INSUFICIENTE)
        return Criterio(
            propuestos=propuestos,
            maximo_de_meses=int(premisa["meses"]["maximo_de_meses"]),
            con_la_excepcion=str(medida["meses"]["con_la_excepcion"]),
            estado_con_la_excepcion=str(cuando["con_la_excepcion"]),
            comprobado=str(cuando["comprobado"]),
            no_valida=str(cuando["no_valida"]),
            dias_con_la_excepcion=(str(dias["primero"]), str(dias["ultimo"])),
            meses_de_la_extension=frozenset(f"{anio:04d}-{n:02d}" for n in numeros),
            fecha=str(columnas["fecha"]),
            lado=str(columnas["direccion"]["columna"]),
            compra=str(columnas["direccion"]["compra"]),
            venta=str(columnas["direccion"]["venta"]),
            entrada=str(columnas["entrada"]),
            stop_inicial=str(columnas["stop_inicial"]),
            salida=str(columnas["salida"]),
            escala=criterio.tolerancias.escala,
            puntos_por_pip=int(medida["unidades"]["puntos_por_pip"]),
            spread_pips=Decimal(str(premisa["condiciones"]["spread_pips"])),
            c_pips=Decimal(str(premisa["medidas"]["c_pips"])),
            formas=(primera, segunda),
            rentabilidad=criterio.rentabilidad,
            percentil_alto=int(meta["percentil_alto"]),
            alto_minimo=Decimal(str(meta["techo_no_gana_si_percentil_alto_por_debajo_de_r"])),
            orden_de_lectura=tuple(str(x) for x in premisa["lectura"]["orden"]),
            huso=huso,
            rotulo=str(medida["imprime"]["rotulo"]),
        )
    except (OSError, YamlError, KeyError, TypeError, ValueError, CriterioError, RegistroError) as e:
        raise MedidaError(f"el criterio no se puede leer bajo la raiz ({type(e).__name__})") from e


# --------------------------------------------------------------------------- la declaracion


@dataclass(frozen=True)
class MesDeclarado:
    mes: str
    ruta: str
    sha256: str
    pestana: str
    cabeceras: tuple[str, ...]
    filas: int
    primero: str
    ultimo: str
    cuando_vale: str
    no_operadas: tuple[int, ...]
    columna_control: str
    que_falto: str


@dataclass(frozen=True)
class Declaracion:
    meses: dict[str, MesDeclarado]
    nunca: tuple[Mapping[str, Any], ...]


def _texto(valor: Any, donde: str) -> str:
    if not isinstance(valor, str) or not valor.strip():
        raise MedidaError(f"la declaracion: {donde} no es un texto")
    return valor


def _entero(valor: Any, donde: str) -> int:
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise MedidaError(f"la declaracion: {donde} no es un entero")
    return valor


def _dia(valor: Any, donde: str) -> str:
    texto = _texto(valor, donde)
    try:
        return date.fromisoformat(texto).isoformat()
    except ValueError:
        raise MedidaError(f"la declaracion: {donde} no es un dia AAAA-MM-DD") from None


def _mapa(valor: Any, claves: set[str], donde: str) -> dict[str, Any]:
    if not isinstance(valor, dict) or set(valor) != claves:
        raise MedidaError(f"la declaracion: {donde} con {sorted(claves)}, exactamente")
    return valor


def _lista(valor: Any, donde: str) -> list[Any]:
    if not isinstance(valor, list):
        raise MedidaError(f"la declaracion: {donde} no es una lista")
    return valor


def _mes_declarado(mes: str, bloque: Any) -> MesDeclarado:
    try:
        anio, numero = _mes_de(mes)
        date(anio, numero, 1)
    except ValueError:
        raise MedidaError(f"la declaracion: {mes!r} no es un mes AAAA-MM") from None
    if not isinstance(bloque, dict):
        raise MedidaError(f"la declaracion: {mes} no es un mapa")
    claves = set(bloque)
    if not claves >= CLAVES_MES or claves - CLAVES_MES - {QUE_FALTO}:
        raise MedidaError(f"la declaracion: {mes} con {sorted(CLAVES_MES)} y, si va, {QUE_FALTO}")
    libro = _mapa(bloque["libro"], {"ruta", "sha256"}, f"{mes}.libro")
    dias = _mapa(bloque["dias_de_mercado"], {"primero", "ultimo"}, f"{mes}.dias_de_mercado")
    return MesDeclarado(
        mes=mes,
        ruta=_texto(libro["ruta"], f"{mes}.libro.ruta"),
        sha256=_texto(libro["sha256"], f"{mes}.libro.sha256"),
        pestana=_texto(bloque["pestana"], f"{mes}.pestana"),
        cabeceras=tuple(
            _texto(c, f"{mes}.cabeceras") for c in _lista(bloque["cabeceras"], f"{mes}.cabeceras")
        ),
        filas=_entero(bloque["filas"], f"{mes}.filas"),
        primero=_dia(dias["primero"], f"{mes}.dias_de_mercado.primero"),
        ultimo=_dia(dias["ultimo"], f"{mes}.dias_de_mercado.ultimo"),
        cuando_vale=_texto(bloque["cuando_vale"], f"{mes}.cuando_vale"),
        no_operadas=tuple(
            _entero(n, f"{mes}.no_operadas")
            for n in _lista(bloque["no_operadas"], f"{mes}.no_operadas")
        ),
        columna_control=_texto(bloque["columna_control"], f"{mes}.columna_control"),
        que_falto=_texto(bloque[QUE_FALTO], f"{mes}.{QUE_FALTO}") if QUE_FALTO in bloque else "",
    )


def leer_declaracion(ruta: Path) -> Declaracion:
    try:
        doc = leer_yaml(ruta)
    except (OSError, YamlError) as exc:
        raise MedidaError(f"la declaracion no se puede leer ({type(exc).__name__})") from exc
    doc = _mapa(doc, set(CLAVES_DECLARACION), "la raiz")
    _dia(doc["declarado_el"], "declarado_el")
    _texto(doc["rama"], "rama")
    nunca = _lista(doc["nunca_operados"], "nunca_operados")
    if not nunca:
        raise MedidaError("la declaracion: nunca_operados va vacio")
    for i, entrada in enumerate(nunca):
        _mapa(entrada, set(CLAVES_NUNCA), f"nunca_operados[{i}]")
        _texto(entrada["cita"], f"nunca_operados[{i}].cita")
        _texto(entrada["fuente"], f"nunca_operados[{i}].fuente")
        for m in _lista(entrada["meses"], f"nunca_operados[{i}].meses"):
            _texto(m, f"nunca_operados[{i}].meses")
    meses = doc["meses"]
    if not isinstance(meses, dict) or not meses:
        raise MedidaError("la declaracion: meses es un mapa no vacio")
    return Declaracion({str(m): _mes_declarado(str(m), b) for m, b in meses.items()}, tuple(nunca))


def comprobar_declaracion(decl: Declaracion, crit: Criterio, raiz: Path) -> None:
    """Los errores de la declaracion (paran) y los casos en que no se calcula (lo dice), en este
    orden: los estados, un solo mes, los meses, «no válida», las no operadas fuera de enero y la
    cita de `nunca_operados`. Ningun libro se ha abierto todavia."""
    for m in decl.meses.values():
        if m.mes == crit.con_la_excepcion:
            if m.cuando_vale != crit.estado_con_la_excepcion:
                raise MedidaError(
                    f"{m.mes}: su Cuando vale solo puede ser «{crit.estado_con_la_excepcion}»"
                )
        elif m.cuando_vale not in (crit.comprobado, crit.no_valida):
            raise MedidaError(
                f"{m.mes}: su Cuando vale es «{crit.comprobado}» o «{crit.no_valida}»"
            )
        if bool(m.que_falto) != (m.cuando_vale == crit.no_valida):
            raise MedidaError(
                f"la declaracion: {m.mes}: {QUE_FALTO} va solo, y siempre, con «{crit.no_valida}»"
            )
    if len(decl.meses) == 1:
        raise SinCalculoError(
            "un solo mes declarado: ninguna cifra de §3 sin los dos meses (ADR-0100 §2)"
        )
    declarados = set(decl.meses)
    extension = declarados - set(crit.propuestos)
    if not set(crit.propuestos) <= declarados or not extension <= crit.meses_de_la_extension:
        raise MedidaError(
            "los meses son los propuestos de PREMISA-COSTES.yaml y, si los hay, los de la extension"
        )
    if len(declarados) > crit.maximo_de_meses:
        raise MedidaError("mas meses que maximo_de_meses de PREMISA-COSTES.yaml")
    no_validos = [m for m in decl.meses.values() if m.cuando_vale == crit.no_valida]
    if no_validos:
        faltas = "; ".join(f"{m.mes}, {m.que_falto}" for m in no_validos)
        raise SinCalculoError(
            f"«{crit.no_valida}»: no se lee ninguna cifra (ADR-0101, punto 2). "
            f"Lo que falto: {faltas}"
        )
    marcadas = [
        m.mes for m in decl.meses.values() if m.no_operadas and m.mes != crit.con_la_excepcion
    ]
    if marcadas:
        raise SinCalculoError(
            f"filas marcadas como no operadas en {', '.join(marcadas)}: la regla 1 es solo de "
            "enero; lo decide la rama de ese mes, no este comando"
        )
    cubiertos: list[str] = []
    for entrada in decl.nunca:
        try:
            texto = (raiz / str(entrada["fuente"])).read_text(encoding="utf-8")
        except OSError:
            raise MedidaError(
                f"no existe la fuente de nunca_operados {entrada['fuente']}"
            ) from None
        if str(entrada["cita"]) not in texto:
            raise MedidaError(f"la cita de nunca_operados no esta en {entrada['fuente']}")
        cubiertos.extend(str(x) for x in entrada["meses"])
    if sorted(cubiertos) != sorted(declarados):
        raise MedidaError("cada mes declarado va, una sola vez, en una cita de nunca_operados")


# --------------------------------------------------------------------------- los dias y las filas


def dias_naturales(mes: str) -> list[str]:
    anio, numero = _mes_de(mes)
    ultimo = calendar.monthrange(anio, numero)[1]
    return [date(anio, numero, d).isoformat() for d in range(1, ultimo + 1)]


def dias_de_mercado(m: MesDeclarado, crit: Criterio) -> list[str]:
    """De lunes a viernes, del primero al ultimo, ambos incluidos (MEDIDA-COSTES-2024.yaml)."""
    if m.mes == crit.con_la_excepcion and (m.primero, m.ultimo) != crit.dias_con_la_excepcion:
        raise MedidaError(
            f"la declaracion: {m.mes}: sus dias de mercado son los de MEDIDA-COSTES-2024.yaml"
        )
    naturales = dias_naturales(m.mes)
    if m.primero not in naturales or m.ultimo not in naturales or m.primero > m.ultimo:
        raise MedidaError(
            f"la declaracion: {m.mes}: el primer y el ultimo dia son del mes, en orden"
        )
    primero, ultimo = date.fromisoformat(m.primero), date.fromisoformat(m.ultimo)
    if primero.weekday() >= calendar.SATURDAY or ultimo.weekday() >= calendar.SATURDAY:
        raise MedidaError(
            f"la declaracion: {m.mes}: el primer y el ultimo dia que cuentan son de mercado"
        )
    salida: list[str] = []
    dia = primero
    while dia <= ultimo:
        if dia.weekday() < calendar.SATURDAY:
            salida.append(dia.isoformat())
        dia += timedelta(days=1)
    return salida


@dataclass(frozen=True)
class Operacion:
    """Lo que se mide de una fila. Nada de esto se imprime."""

    dia: str
    d: int  # puntos
    p: Decimal  # puntos, tal cual
    signo_usd: int


@dataclass
class Mes:
    mes: str
    filas: int = 0
    medidas: list[Operacion] = field(default_factory=list)
    fuera: dict[str, int] = field(default_factory=dict)


def _decimal(valor: Any, que: str, mes: str) -> Decimal:
    try:
        x = Decimal(str(valor).strip())
    except (InvalidOperation, ValueError):
        x = Decimal("NaN")
    if valor is None or not x.is_finite():
        raise MedidaError(f"{mes}: una fila con {que} ilegible (no se dice cual ni su valor)")
    return x


def _signo(x: Decimal) -> int:
    return (x > 0) - (x < 0)


def leer_mes(m: MesDeclarado, ruta: Path, crit: Criterio, raiz: Path) -> tuple[Mes, list[str]]:
    """Las filas del mes por el lector unico, con todos los dias naturales del mes pedidos."""
    esperadas: tuple[str, ...] = (crit.fecha, crit.lado, crit.entrada, crit.stop_inicial)
    esperadas += (crit.salida, m.columna_control)
    if m.cabeceras != esperadas:
        raise MedidaError(
            f"la declaracion: {m.mes}: las cabeceras declaradas no son {list(esperadas)}"
        )
    if not ruta.is_absolute() or Path(m.ruta).as_posix() != ruta.as_posix():
        raise MedidaError(
            f"la declaracion: {m.mes}: la ruta del libro es absoluta y la misma que declara"
        )
    mercado = dias_de_mercado(m, crit)
    try:
        if sha256_de(ruta) != m.sha256:
            raise MedidaError(f"{m.mes}: el sha256 del libro no es el declarado")
        filas = filas_de_los_dias(
            ruta, dias_naturales(m.mes), m.pestana, list(esperadas), declaracion_de(raiz, ruta),
            huso_de_los_dias=crit.huso,
        )  # fmt: skip
    except (OSError, LibroError, LibrosError) as exc:
        raise MedidaError(f"{m.mes}: {exc}") from exc
    if len(filas) != m.filas:
        raise MedidaError(f"{m.mes}: el libro no trae el numero de filas declarado")
    if not set(str(f["_dia"]) for f in filas) <= set(mercado):
        raise MedidaError(f"{m.mes}: una fila cae en un dia que no es de mercado (no se dice cual)")
    no_operadas = set(m.no_operadas)
    if len(no_operadas) != len(m.no_operadas) or not no_operadas <= set(range(1, m.filas + 1)):
        raise MedidaError(
            f"la declaracion: {m.mes}: un numero de no_operadas repetido o fuera de las filas"
        )
    salida = Mes(m.mes, filas=len(filas))
    for f in filas:
        if int(str(f["_orden"])) in no_operadas:
            salida.fuera[NO_OPERADA] = salida.fuera.get(NO_OPERADA, 0) + 1
            continue
        if not str(f.get(crit.stop_inicial) or "").strip():
            salida.fuera[SIN_STOP] = salida.fuera.get(SIN_STOP, 0) + 1
            continue
        lado = str(f.get(crit.lado) or "")
        if lado not in (crit.compra, crit.venta):
            raise MedidaError(f"{m.mes}: una fila con la direccion ilegible (no se dice cual)")
        direccion = 1 if lado == crit.compra else -1
        entrada = _decimal(f.get(crit.entrada), "la entrada", m.mes)
        stop = _decimal(f.get(crit.stop_inicial), "el stop inicial", m.mes)
        cierre = _decimal(f.get(crit.salida), "la salida", m.mes)
        usd = _decimal(f.get(m.columna_control), "el resultado en USD", m.mes)
        d = abs(entrada - stop) * crit.escala
        if d != d.to_integral_value():
            raise MedidaError(f"{m.mes}: una D que no da un numero entero de puntos")
        if d == 0:
            raise MedidaError(f"{m.mes}: una D igual a 0 es un error, no una fila fuera")
        p = (cierre - entrada) * direccion * crit.escala
        salida.medidas.append(Operacion(str(f["_dia"]), int(d), p, _signo(usd)))
    return salida, mercado


# --------------------------------------------------------------------------- la medida y la lectura


def mediana_de(distancias: Sequence[int]) -> Decimal:
    """La mediana de D en Decimal: el central, o la media de los dos centrales si son pares (la de
    `statistics.median`, sin pasar por float). La forma de la de
    `docs/validation/anexos/DIAGNOSTICO-PREMISA/premisa.py`."""
    orden = sorted(distancias)
    n = len(orden)
    if n == 0:
        raise ValueError("mediana de nada")
    if n % 2:
        return Decimal(orden[n // 2])
    return (Decimal(orden[n // 2 - 1]) + Decimal(orden[n // 2])) / 2


def lectura_de_4(
    n: int,
    esperanza: Decimal | None,
    bajo: Decimal | None,
    alto: Decimal | None,
    n_minimo: int,
    esperanza_min: Decimal,
    alto_minimo: Decimal,
    orden: Sequence[str],
) -> str:
    """ADR-0100 §4, en el orden del yaml (sin no_valida ni insuficiente): gana si N >= n_minimo,
    esperanza >= esperanza_minima_r y percentil bajo > 0; no_gana si la esperanza < 0 o el
    percentil alto < el umbral; el resto, no_concluyente. La forma de la de premisa.py."""
    cumple = {
        "gana": n >= n_minimo
        and esperanza is not None
        and esperanza >= esperanza_min
        and bajo is not None
        and bajo > 0,
        "no_gana": (esperanza is not None and esperanza < 0)
        or (alto is not None and alto < alto_minimo),
        "no_concluyente": True,
    }
    return next(clave for clave in orden if cumple[clave])


def lectura_por_adr_0101(lecturas: Mapping[str, str], no_concluyente: str) -> tuple[str, bool]:
    """ADR-0101, punto 1: la que dan las dos formas si es la misma; si no, no_concluyente, por el
    spread sin determinar (el segundo valor lo dice)."""
    distintas = set(lecturas.values())
    if len(distintas) == 1:
        return next(iter(distintas)), False
    return no_concluyente, True


@dataclass(frozen=True)
class Forma:
    esperanza: Decimal | None
    bajo: Decimal | None
    alto: Decimal | None
    descartadas: int
    lectura: str


def medir_forma(
    rs: Sequence[Decimal], dias_op: Sequence[str], dias: Sequence[str], crit: Criterio
) -> Forma:
    """La esperanza, los dos percentiles por remuestreo por dias (una posicion de riesgo 1 por
    operacion, con su R como resultado, como premisa.py) y la lectura de §4."""
    r = crit.rentabilidad
    pos = [
        PosicionCerrada(dia, x, Decimal(1), False, "", Decimal(0), Decimal(0))
        for dia, x in zip(dias_op, rs, strict=True)
    ]
    kw = {"replicas": r.replicas_remuestreo, "semilla": r.semilla_remuestreo}
    bajo, descartadas = remuestreo_por_dias(pos, dias, percentil=r.percentil_remuestreo, **kw)
    alto, _ = remuestreo_por_dias(pos, dias, percentil=crit.percentil_alto, **kw)
    esperanza = sum(rs, Decimal(0)) / len(rs) if rs else None
    lectura = lectura_de_4(
        len(rs), esperanza, bajo, alto, r.n_minimo, r.esperanza_minima_r, crit.alto_minimo,
        crit.orden_de_lectura,
    )  # fmt: skip
    return Forma(esperanza, bajo, alto, descartadas, lectura)


def _r(x: Decimal | None) -> str:
    return "sin definir" if x is None else f"{x:+.3f}"


def informe(meses: Sequence[Mes], dias: Sequence[str], crit: Criterio) -> list[str]:
    """Las lineas que se imprimen: recuentos por mes y, del total, solo lo de `imprime`."""
    rot = f"  [{crit.rotulo}]"
    lineas = ["## Por mes (solo recuentos)"]
    for m in meses:
        fuera = ", ".join(f"{motivo} {n}" for motivo, n in sorted(m.fuera.items())) or "ninguna"
        lineas.append(f"{m.mes}: filas {m.filas}; medidas {len(m.medidas)}; fuera: {fuera}")
    ops = [o for m in meses for o in m.medidas]
    r = crit.rentabilidad
    lineas += ["", "## Total", f"N {len(ops)}{rot}"]
    if len(ops) < r.n_minimo:
        if len(meses) < crit.maximo_de_meses:
            lineas.append(
                "N es menor que n_minimo: aplica la extension de ADR-0100 §2 (un mes mas; la "
                f"decision mira solo N); ni esperanza, ni percentiles, ni lectura{rot}"
            )
        else:
            lineas.append(f"{INSUFICIENTE} (ADR-0100 §2, con maximo_de_meses meses){rot}")
        return lineas
    if len([m for m in meses if m.medidas]) == 1:
        lineas.append(
            "solo un mes aporta operaciones medidas: el total seria el de un mes solo, que "
            "no_imprime prohibe (lectura.un_mes_solo); ni esperanza, ni percentiles, ni "
            f"lectura{rot}"
        )
        return lineas
    pip = Decimal(crit.puntos_por_pip)
    c = crit.c_pips * pip
    mediana = mediana_de([o.d for o in ops])
    sin_signo = [o for o in ops if o.p - c == 0]
    casan = [o for o in ops if o.p - c != 0 and _signo(o.p - c) == o.signo_usd]
    lineas += [
        f"mediana de D: {mediana / pip} pips{rot}",
        "control (el signo de P tal cual menos c frente al del resultado en USD): casan "
        f"{len(casan)}, no casan {len(ops) - len(casan) - len(sin_signo)}, sin signo "
        f"{len(sin_signo)}{rot}",
    ]
    restas = {crit.formas[0]: Decimal(0), crit.formas[1]: crit.spread_pips * pip}
    dias_op = [o.dia for o in ops]
    for clave, titulo in MEDIDAS:
        lineas += ["", f"### {titulo}"]
        lecturas: dict[str, str] = {}
        for forma, resta in restas.items():
            netos = [o.p - resta - c for o in ops]
            if clave == "por_riesgo":
                rs = [x / o.d for x, o in zip(netos, ops, strict=True)]
            else:
                rs = [x / mediana for x in netos]
            res = medir_forma(rs, dias_op, dias, crit)
            lecturas[forma] = res.lectura
            lineas.append(
                f"{forma}: esperanza {_r(res.esperanza)}; percentil {r.percentil_remuestreo} "
                f"{_r(res.bajo)} y percentil {crit.percentil_alto} {_r(res.alto)} por remuestreo "
                f"por dias ({len(dias)} dias, replicas descartadas {res.descartadas}); lectura de "
                f"§4: {res.lectura}{rot}"
            )
        lectura, por_spread = lectura_por_adr_0101(lecturas, crit.orden_de_lectura[-1])
        motivo = " por el spread sin determinar (las dos formas, arriba)" if por_spread else ""
        lineas.append(f"lectura de la medida (ADR-0101, punto 1): {lectura}{motivo}{rot}")
    return lineas


# --------------------------------------------------------------------------- la orden


def _libros(pares: Sequence[str]) -> dict[str, Path]:
    salida: dict[str, Path] = {}
    for par in pares:
        mes, sep, ruta = par.partition("=")
        if not sep or not mes or not ruta or mes in salida:
            raise MedidaError("cada --libro es MES=RUTA, una vez por mes")
        salida[mes] = Path(ruta)
    return salida


def medir(raiz: Path, declaracion: Path | None, libros: Sequence[str]) -> tuple[int, list[str]]:
    """(codigo de salida, lineas). Ningun libro se abre antes de que la declaracion pase."""
    if declaracion is None:
        return NO_CALCULA, ["NO CALCULA: sin declaracion, no se lee ningun libro ni ninguna cifra"]
    try:
        crit = cargar_el_criterio(raiz)
        decl = leer_declaracion(declaracion)
        comprobar_declaracion(decl, crit, raiz)
        rutas = _libros(libros)
        if set(rutas) != set(decl.meses):
            raise MedidaError("un --libro por cada mes declarado, y ninguno mas")
        meses: list[Mes] = []
        dias: list[str] = []
        for mes in sorted(decl.meses):
            leido, mercado = leer_mes(decl.meses[mes], rutas[mes], crit, raiz)
            meses.append(leido)
            dias.extend(mercado)
        return CALCULO, informe(meses, dias, crit)
    except SinCalculoError as exc:
        return NO_CALCULA, [f"NO CALCULA: {exc}"]
    except MedidaError as exc:
        return ERROR, [f"ERROR: {exc}. No se imprime ninguna fila ni ninguna cifra"]


def main(argv: Sequence[str]) -> int:
    cast(Any, sys.stdout).reconfigure(encoding="utf-8", newline="\n")
    parser = argparse.ArgumentParser(description="ADR-0100 §3 y §4, con el criterio de ADR-0101")
    parser.add_argument("--raiz", required=True, type=Path)
    parser.add_argument("--declaracion", type=Path)
    parser.add_argument("--libro", action="append", default=[])
    args = parser.parse_args(argv)
    codigo, lineas = medir(args.raiz, args.declaracion, args.libro)
    print("\n".join(lineas))
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
