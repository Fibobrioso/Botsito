"""El huso de un libro del trader en NAS100, MEDIDO POR VELAS (ADR-0104, que aplica ADR-0039 §5).

Rama `trabajo/huso-libro-nas100`, escrito y probado con libros inventados antes de que llegue
ninguno del trader. La cuenta es la de `scripts/huso_por_velas.py` (`botsito.corpus.huso`); lo que
cambia para NAS100, y por que:

- la tolerancia se escribe en PUNTOS DEL INDICE y se pasa a unidades con la escala del dataset;
- decide el 80 %, no el 90 % (ADR-0104, punto 1);
- se usan todos los dias del mes, porque en NAS100 no hay reparto ni dias reservados;
- solo cuentan las filas llenadas, una vez cada pareja de hora y entrada, y hace falta un minimo;
- se niega si dentro del mes cambia la distancia entre los dos husos;
- un control con las horas de ESE libro y entradas inventadas en las velas de ESE mes;
- el diagnostico -un minuto de mas o de menos, y los desfases fijos- se imprime siempre, y NUNCA
  declara un huso.

    uv run python scripts/huso_nas100.py --libro <xlsx> --mes AAAA-MM --formato "<formato>"
        --precio-por-punto <1, 10, 0.1...> --dataset <id de las velas> --salida <fichero>
        [--pestana <nombre exacto de la hoja>] [--raiz <repo>]

`--salida` es siempre un fichero nuevo, para no pisar el libro ni otra medida.

Codigos: 0, sale un huso; 3, NO CONCLUYENTE, o el libro ya esta declarado y no coincide; 1, no se
pudo medir y no hay veredicto; 2, los argumentos.

TODAS las cifras de la regla salen de `knowledge/corpus/criterio_huso_nas100.yaml`, y el spread del
control, de `docs/plan/PREMISA-NASDAQ.yaml` (ADR-0002). El libro se abre SOLO con el lector unico, y
antes se mira por dentro con `comprobar_por_dentro` de `scripts/medir_premisa_nasdaq.py`: el lector
da por buenas celdas que lee mal, y eso saldria como un huso que no concluye. No escribe en
`libros.yaml`.

Imprime SOLO recuentos y tasas: ni fechas, ni horas, ni precios, ni nada de resultados. Lo que el
lector aparta sin decirlo -una fila sin fecha o de otro mes- no sale en ningun recuento.
"""

from __future__ import annotations

import argparse
import random
import re
import sys
from collections import Counter
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast
from zoneinfo import ZoneInfo

from medir_premisa_nasdaq import CELDA, Parada, comprobar_por_dentro, dias_naturales

from botsito.comun.yaml_estricto import YamlError, leer_yaml
from botsito.config.ajustes import AjustesError, carpeta_datos
from botsito.config.registro import RegistroError, cargar_registro
from botsito.corpus.huso import (
    NO_CONCLUYENTE,
    Criterio,
    Fila,
    HusoError,
    Rango,
    comparables,
    criterio_de,
    decidir,
    medir,
    minuto,
    umbral,
)
from botsito.corpus.libro import PESTANA_OPERACIONES, LibroError, filas_de_los_dias
from botsito.corpus.libros import (
    FORMATOS,
    Declaracion,
    Lectura,
    LibrosError,
    cargar_libros,
    sha256_de,
)
from botsito.data.dataset import DatasetError, buscar_manifiesto, cargar_manifiesto, cargar_serie
from botsito.data.velas import a_datetime
from botsito.domain.velas import SerieVelas

RAIZ = Path(__file__).resolve().parents[1]
FICHERO_CRITERIO = "knowledge/corpus/criterio_huso_nas100.yaml"
FICHERO_PREMISA = "docs/plan/PREMISA-NASDAQ.yaml"
FICHERO_REGISTRO = "knowledge/spec/parametros.yaml"
SALIDA_DEL_LIBRO = "avgClosePrice"  # solo se mira si esta vacia o a 0
COLUMNAS = ("dateStart", "entryPrice", SALIDA_DEL_LIBRO)
DECLARA, NO_SE_PUDO, NO_CONCLUYE = 0, 1, 3
# El diagnostico prueba las horas enteras, de UTC-12 a UTC+14; las medias horas, no. No deciden.
HORAS_FIJAS = range(-12, 15)
UTC_ = "UTC"
_MES = re.compile(r"20\d{2}-(0[1-9]|1[0-2])", re.ASCII)
_NUMERO = re.compile(r"\d+(\.\d+)?", re.ASCII)

Cuenta = dict[str, tuple[int, int, int]]
Lecturas = Mapping[str, Sequence[Mapping[str, str | None]]]
VelaDe = Callable[[datetime], Rango | None]

CAUSAS = {
    "pocas_filas": "menos filas comparables que el minimo; las que no tienen fecha o son de otro "
    "mes no se cuentan en ningun sitio: mira --mes y el libro",
    "los_dos_altos": "un huso llega y el otro no se queda abajo: la prueba no distingue",
    "un_minuto_movido": "ninguno llega, y con un minuto de mas o de menos si",
    "ninguno_llega": "ningun huso llega al umbral",
    "faltan_velas": "al huso que saldria le falta la vela en demasiadas filas",
    "el_control_falla": "con entradas inventadas en las velas de este mes, la regla no acierta",
}


# ------------------------------------------------------------------------------- el criterio
@dataclass(frozen=True)
class CriterioNas:
    instrumento: str
    comun: Criterio  # con el margen ya en unidades minimas
    avisa_por_debajo_de: Decimal
    filas_minimas: int
    libros: int
    aciertos_minimo: Decimal
    filas_sin_vela_maximo: Decimal
    semilla: int
    spread: int  # en unidades minimas


def _claves(doc: Any, claves: set[str], donde: str) -> dict[str, Any]:
    if not isinstance(doc, dict) or set(doc) != claves:
        raise HusoError(f"{donde}: claves {sorted(claves)}, exactamente")
    return doc


def _entero(valor: Any, clave: str) -> int:
    if isinstance(valor, bool) or not isinstance(valor, int) or valor < 1:
        raise HusoError(f"{FICHERO_CRITERIO}: `{clave}` es un entero de 1 o mas")
    return valor


def en_unidades(puntos: Any, escala: int, clave: str) -> int:
    """De puntos del indice a unidades minimas del dataset. Si no da un entero, no se mide."""
    if not isinstance(puntos, str) or _NUMERO.fullmatch(puntos) is None:
        raise HusoError(f"`{clave}` va como texto decimal, en puntos del indice")
    valor = Decimal(puntos) * escala
    if valor != int(valor):
        raise HusoError(
            f"`{clave}` no da un numero entero de unidades con la escala del dataset ({escala})"
        )
    return int(valor)


def criterio_desde_doc(doc: Any, spread_puntos: Any, escala: int) -> CriterioNas:
    """Lectura ESTRICTA: las claves exactas, y ninguna cifra por defecto."""
    doc = _claves(
        doc,
        {
            "adr",
            "instrumento",
            "tolerancia_puntos_del_indice",
            "husos",
            "umbral_decide",
            "umbral_otro",
            "avisa_por_debajo_de",
            "filas_minimas",
            "control",
        },
        FICHERO_CRITERIO,
    )
    control = _claves(
        doc["control"],
        {"libros", "aciertos_minimo", "filas_sin_vela_maximo", "semilla"},
        f"{FICHERO_CRITERIO}, `control`",
    )
    comun = criterio_de(
        en_unidades(doc["tolerancia_puntos_del_indice"], escala, "tolerancia_puntos_del_indice"),
        doc["husos"],
        doc["umbral_decide"],
        doc["umbral_otro"],
        FICHERO_CRITERIO,
    )
    if UTC_ not in comun.husos:
        raise HusoError(f"{FICHERO_CRITERIO}: uno de los dos `husos` es UTC")
    return CriterioNas(
        instrumento=str(doc["instrumento"]),
        comun=comun,
        avisa_por_debajo_de=umbral(
            doc["avisa_por_debajo_de"], "avisa_por_debajo_de", FICHERO_CRITERIO
        ),
        filas_minimas=_entero(doc["filas_minimas"], "filas_minimas"),
        libros=_entero(control["libros"], "control.libros"),
        aciertos_minimo=umbral(
            control["aciertos_minimo"], "control.aciertos_minimo", FICHERO_CRITERIO
        ),
        filas_sin_vela_maximo=umbral(
            control["filas_sin_vela_maximo"], "control.filas_sin_vela_maximo", FICHERO_CRITERIO
        ),
        semilla=_entero(control["semilla"], "control.semilla"),
        spread=en_unidades(spread_puntos, escala, "condiciones.spread_puntos_del_indice"),
    )


def _yaml(raiz: Path, fichero: str) -> dict[str, Any]:
    try:
        doc = leer_yaml(raiz / fichero)
    except (OSError, YamlError) as exc:
        raise HusoError(f"{fichero}: {exc}") from exc
    if not isinstance(doc, dict):
        raise HusoError(f"{fichero}: no es un mapa")
    return doc


def instrumento_de(raiz: Path) -> str:
    return str(_yaml(raiz, FICHERO_CRITERIO).get("instrumento"))


def cargar_criterio(raiz: Path, escala: int) -> CriterioNas:
    """El spread no se copia en el criterio: es el de PREMISA-NASDAQ.yaml."""
    condiciones = _yaml(raiz, FICHERO_PREMISA).get("condiciones")
    if not isinstance(condiciones, dict):
        raise HusoError(f"{FICHERO_PREMISA}: falta `condiciones`")
    spread = condiciones.get("spread_puntos_del_indice")
    return criterio_desde_doc(_yaml(raiz, FICHERO_CRITERIO), spread, escala)


# ------------------------------------------------------------------- las velas y el calendario
def huso_operativa(raiz: Path) -> str:
    return cargar_registro(raiz / FICHERO_REGISTRO).texto("huso_operativa")


def manifiesto_del_mes(
    raiz: Path, dataset: str, mes: str, *, justo_la_vispera: bool = False
) -> dict[str, Any]:
    """El manifiesto, si es de NAS100 y cubre el mes desde su vispera UTC. Con `huso_operativa` por
    delante de UTC, el primer dia del mes empieza la vispera."""
    manifiesto = cargar_manifiesto(buscar_manifiesto(raiz, dataset))
    instrumento = instrumento_de(raiz)
    if manifiesto["simbolo"] != instrumento:
        raise HusoError(f"el dataset no es de {instrumento}")
    dias = [date.fromisoformat(d) for d in dias_naturales(mes)]
    vispera = dias[0] - timedelta(days=1)
    desde, hasta = (date.fromisoformat(str(manifiesto[c])) for c in ("desde", "hasta"))
    if justo_la_vispera and desde != vispera:
        raise HusoError("el dataset no empieza el dia UTC anterior al mes")
    if desde > vispera or hasta < dias[-1]:
        raise HusoError("el dataset no cubre el mes entero desde el dia UTC anterior")
    return manifiesto


def velas_de(raiz: Path, manifiesto: dict[str, Any]) -> SerieVelas:
    return cargar_serie(manifiesto, carpeta_datos(raiz))


def exigir_misma_distancia(mes: str, husos: tuple[str, str]) -> None:
    """Se mira en el calendario del mes, hora a hora, y no en las filas del libro."""
    zonas = [ZoneInfo(h) for h in husos]
    distancias = set()
    for dia in dias_naturales(mes):
        for hora in range(24):
            pared = datetime.combine(date.fromisoformat(dia), time(hora))
            a, b = (pared.replace(tzinfo=z).utcoffset() for z in zonas)
            assert a is not None and b is not None
            distancias.add(b - a)
    if len(distancias) != 1:
        raise HusoError("dentro del mes cambia la distancia entre los dos husos: no se mide")


# --------------------------------------------------------------------------------- el libro
def numero_de(texto: str | None) -> Decimal | None:
    """El numero de una celda, escrito como lo admite el comando de la premisa; si no, None."""
    limpio = str(texto).strip()
    return Decimal(limpio) if CELDA.fullmatch(limpio) else None


def sin_llenar(celda: str | None) -> bool:
    """La salida vacia o igual a 0: una orden que no se lleno, o una posicion que sigue abierta."""
    return celda is None or not celda.strip() or numero_de(celda) == 0


def mirar_por_dentro(libro: Path, mes: str, pestana: str, columnas: Sequence[str]) -> None:
    """Lo que el lector unico leeria mal sin decirlo. Solo rechaza; no devuelve ningun dato."""
    pedido = cast(Any, SimpleNamespace(mes=mes, pestana=pestana, cabeceras=tuple(columnas)))
    try:
        comprobar_por_dentro(libro, pedido)
    except Parada as exc:
        raise HusoError(
            f"el lector no leeria bien este fichero ({exc}). Se arregla el lector, y no es una "
            "parada del libro (PREMISA-NASDAQ-FRASES.md, F9)"
        ) from None
    except OSError as exc:
        raise HusoError(f"el libro no se puede abrir ({type(exc).__name__})") from None
    except Exception as exc:
        raise HusoError(
            f"el libro no es un xlsx que se pueda leer ({type(exc).__name__})"
        ) from None


def leer(
    libro: Path,
    mes: str,
    pestana: str,
    columnas: Sequence[str],
    declaracion: Declaracion,
    huso_de_los_dias: str,
) -> Sequence[Mapping[str, str | None]]:
    """Las filas de todos los dias del mes, sabados y domingos incluidos, con el lector unico."""
    try:
        return filas_de_los_dias(
            libro,
            dias_naturales(mes),
            pestana,
            columnas,
            declaracion,
            huso_de_los_dias=huso_de_los_dias,
        )
    except OverflowError:
        raise HusoError("una fecha del libro no cabe en el calendario") from None


def limpiar(
    lecturas: Lecturas, husos: Sequence[str]
) -> tuple[dict[str, list[Mapping[str, str | None]]], int, int]:
    """Fuera las sin llenar y, despues, las repeticiones de hora y entrada; y cuantas hay.

    El dia de una fila depende solo de su texto: con un huso salen todas las filas iguales o
    ninguna. Por eso se cuentan una vez, salgan con un huso o con los dos."""

    def operacion(fila: Mapping[str, str | None]) -> tuple[str, object]:
        entrada = fila.get("entryPrice")
        x = numero_de(entrada)
        return str(fila.get("dateStart")), str(entrada) if x is None else x

    veces: Counter[tuple[tuple[str, object], bool]] = Counter()
    limpias: dict[str, list[Mapping[str, str | None]]] = {}
    for h in husos:
        veces |= Counter((operacion(f), sin_llenar(f.get(SALIDA_DEL_LIBRO))) for f in lecturas[h])
        primeras: dict[tuple[str, object], Mapping[str, str | None]] = {}
        for f in lecturas[h]:
            if not sin_llenar(f.get(SALIDA_DEL_LIBRO)):
                # lo que no es un numero aqui, tampoco lo es en `comparables`
                ilegible = numero_de(f.get("entryPrice")) is None
                primeras.setdefault(operacion(f), {**f, "entryPrice": ""} if ilegible else f)
        limpias[h] = list(primeras.values())
    vacias = sum(n for (_, vacia), n in veces.items() if vacia)
    repetidas = sum(n - 1 for (_, vacia), n in veces.items() if not vacia)
    return limpias, vacias, repetidas


# -------------------------------------------------------------------------------- la medida
@dataclass(frozen=True)
class Medida:
    veredicto: str
    causa: str  # "" si el veredicto es un huso
    filas: int
    sin_llenar: int
    repetidas: int
    sin_entrada: int
    frontera: bool
    cuenta: Cuenta
    a_un_minuto: dict[tuple[str, int], tuple[int, int]]
    fijos: tuple[str, ...]
    control: dict[str, int | None]  # aciertos del peor de los dos modos; None, no se prueba


def _tasa(dentro: int, total: int) -> Decimal:
    return Decimal(dentro) / Decimal(total)


def _movida(
    filas: Sequence[Fila], vela_de: VelaDe, criterio: Criterio, huso: str, mueve: timedelta
) -> tuple[int, int]:
    """Cuantas entran si el instante leido con `huso` se mueve. La cuenta es la de `medir`."""
    movidas = [
        Fila(dict.fromkeys(criterio.husos, f.instantes[huso] + mueve), f.entrada) for f in filas
    ]
    dentro, total, _ = medir(movidas, vela_de, criterio)[huso]
    return dentro, total


def controlar(filas: Sequence[Fila], vela_de: VelaDe, criterio: CriterioNas, huso: str) -> int:
    """Con las horas del libro, que esta escrito en `huso`, y entradas inventadas en sus velas,
    cuantos libros acierta la regla. El peor de dos modos: la entrada repartida por la vela, y en
    su borde, con el spread en la mitad. Una fila sin vela cuenta como fuera, igual que en la
    medida."""
    peor = criterio.libros
    velas = [vela_de(minuto(f.instantes[huso])) for f in filas]
    for modo in ("dentro", "borde"):
        azar = random.Random(f"{criterio.semilla}|{huso}|{modo}")
        aciertos = 0
        for _ in range(criterio.libros):
            inventadas = []
            for f, v in zip(filas, velas, strict=True):
                if v is None:
                    precio, escala = 0, 1
                elif modo == "dentro":
                    precio, escala = azar.randint(v.minima, v.maxima), v.escala
                else:
                    compra = azar.choice((True, False))
                    precio, escala = v.maxima + criterio.spread if compra else v.minima, v.escala
                inventadas.append(Fila(f.instantes, Decimal(precio) / escala))
            aciertos += decidir(medir(inventadas, vela_de, criterio.comun), criterio.comun) == huso
        peor = min(peor, aciertos)
    return peor


def medir_filas(
    lecturas: Lecturas, vela_de: VelaDe, criterio: CriterioNas, precio_por_punto: Decimal
) -> Medida:
    """Puro: las filas que da el lector con cada huso, y la vela de cada minuto."""
    comun = criterio.comun
    limpias, vacias, repetidas = limpiar(lecturas, comun.husos)
    comp = comparables(limpias, comun.husos)
    filas = [Fila(f.instantes, f.entrada / precio_por_punto) for f in comp.filas]
    cuenta = medir(filas, vela_de, comun)
    a_un_minuto: dict[tuple[str, int], tuple[int, int]] = {}
    fijos: list[str] = []
    if filas:
        for h in comun.husos:
            for m in (-1, 1):
                a_un_minuto[h, m] = _movida(filas, vela_de, comun, h, timedelta(minutes=m))
        for k in HORAS_FIJAS:
            dentro, total = _movida(filas, vela_de, comun, UTC_, timedelta(hours=-k))
            if _tasa(dentro, total) >= comun.umbral_decide:
                fijos.append(f"UTC{k:+d} {dentro}/{total}")
    control: dict[str, int | None] = {}

    def medida(veredicto: str, causa: str = "") -> Medida:
        return Medida(
            veredicto,
            causa,
            len(filas),
            vacias,
            repetidas,
            comp.sin_entrada,
            comp.frontera,
            cuenta,
            a_un_minuto,
            tuple(fijos),
            control,
        )

    if len(filas) < criterio.filas_minimas:
        return medida(NO_CONCLUYENTE, "pocas_filas")
    huso = decidir(cuenta, comun)
    if huso == NO_CONCLUYENTE:
        if any(_tasa(d, n) >= comun.umbral_decide for d, n, _ in cuenta.values()):
            return medida(NO_CONCLUYENTE, "los_dos_altos")
        if any(_tasa(d, n) >= comun.umbral_decide for d, n in a_un_minuto.values()):
            return medida(NO_CONCLUYENTE, "un_minuto_movido")
        return medida(NO_CONCLUYENTE, "ninguno_llega")
    se_prueba = {
        h: _tasa(sin_vela, n) <= criterio.filas_sin_vela_maximo
        for h, (_, n, sin_vela) in cuenta.items()
    }
    if not se_prueba[huso]:
        return medida(NO_CONCLUYENTE, "faltan_velas")
    for h in comun.husos:
        control[h] = controlar(filas, vela_de, criterio, h) if se_prueba[h] else None
    if any(
        a is not None and _tasa(a, criterio.libros) < criterio.aciertos_minimo
        for a in control.values()
    ):
        return medida(NO_CONCLUYENTE, "el_control_falla")
    return medida(huso)


def avisos(m: Medida, criterio: CriterioNas) -> list[str]:
    """Lo que el informe de la rama de entrada tiene que decir aunque el huso se declare (D1c)."""
    if m.causa:
        return []
    dentro, total, _ = m.cuenta[m.veredicto]
    salida = []
    if _tasa(dentro, total) < criterio.avisa_por_debajo_de:
        salida.append(
            f"la tasa del huso que sale queda por debajo de {criterio.avisa_por_debajo_de}"
        )
    if any(m.a_un_minuto[m.veredicto, k][0] > dentro for k in (-1, 1)):
        salida.append("con un minuto de mas o de menos, la tasa del huso que sale es mas alta")
    return salida


# ------------------------------------------------------------------------- el libro entero
@dataclass(frozen=True)
class Informe:
    sha: str
    formato: str
    dataset: str
    declarado: str | None  # el huso de libros.yaml, si el libro ya esta declarado
    criterio: CriterioNas
    medida: Medida

    @property
    def codigo(self) -> int:
        if self.medida.causa or self.declarado not in {None, self.medida.veredicto}:
            return NO_CONCLUYE
        return DECLARA


def _declarado(libros: Mapping[str, Declaracion], sha: str, formato: str) -> str | None:
    declaracion = libros.get(sha)
    if declaracion is None:
        return None
    if len(declaracion.lecturas) != 1:
        raise HusoError("el libro declarado tiene mas de una lectura: no es un control simple")
    (lectura,) = declaracion.lecturas
    if lectura.formato != formato:
        raise HusoError("--formato no es el declarado para este libro")
    return lectura.huso


def medir_libro(
    raiz: Path,
    libro: Path,
    mes: str,
    formato: str,
    precio_por_punto: Decimal,
    dataset: str,
    pestana: str = PESTANA_OPERACIONES,
) -> Informe:
    """Todo lo que se puede mirar sin abrir el libro va antes de abrirlo."""
    manifiesto = manifiesto_del_mes(raiz, dataset, mes, justo_la_vispera=True)
    criterio = cargar_criterio(raiz, int(manifiesto["escala"]))
    exigir_misma_distancia(mes, criterio.comun.husos)
    serie = velas_de(raiz, manifiesto)
    velas = {
        a_datetime(v.inicio): Rango(int(v.minima), int(v.maxima), serie.escala) for v in serie.velas
    }
    huso_de_los_dias = huso_operativa(raiz)
    libros = cargar_libros(raiz)
    mirar_por_dentro(libro, mes, pestana, COLUMNAS)
    sha = sha256_de(libro)
    declarado = _declarado(libros, sha, formato)
    lecturas = {
        h: leer(
            libro,
            mes,
            pestana,
            COLUMNAS,
            Declaracion(sha, (Lectura(formato, h),)),
            huso_de_los_dias,
        )
        for h in criterio.comun.husos
    }
    medida = medir_filas(lecturas, velas.get, criterio, precio_por_punto)
    return Informe(sha, formato, str(manifiesto["dataset_id"]), declarado, criterio, medida)


def _pct(dentro: int, total: int) -> str:
    return f"{dentro}/{total} = {100 * _tasa(dentro, total):.1f} %"


def lineas(i: Informe) -> list[str]:
    m, c = i.medida, i.criterio
    salida = [
        f"LIBRO: {i.sha[:12]}... formato {i.formato!r}",
        f"CRITERIO: {FICHERO_CRITERIO} (margen {c.comun.margen_puntos} unidades; decide >= "
        f"{c.comun.umbral_decide} y el otro <= {c.comun.umbral_otro}; minimo {c.filas_minimas} "
        "filas)",
        f"DATASET: {i.dataset}",
        f"FILAS comparables: {m.filas}; sin llenar: {m.sin_llenar}; repetidas: {m.repetidas}; "
        f"sin entrada numerica: {m.sin_entrada}; descartadas por frontera de dia: "
        f"{'si' if m.frontera else 'no'}",
    ]
    if m.filas:
        for h, (d, n, s) in m.cuenta.items():
            salida.append(f"{h}: {_pct(d, n)} ({s} sin vela)")
        for (h, k), (d, n) in m.a_un_minuto.items():
            que = "menos" if k < 0 else "mas"
            salida.append(f"diagnostico, no declara: {h} con un minuto de {que}: {_pct(d, n)}")
        salida.append(
            f"diagnostico, no declara: desfases fijos que llegan a {c.comun.umbral_decide}: "
            f"{', '.join(m.fijos) or 'ninguno'}"
        )
    for h, a in m.control.items():
        que = "no se prueba, le faltan velas" if a is None else f"acierta {_pct(a, c.libros)}"
        salida.append(f"control del mes con el libro en {h}: {que}")
    salida += [f"AVISO, va al informe de la rama de entrada: {a}" for a in avisos(m, c)]
    causa = f" ({m.causa}: {CAUSAS[m.causa]})" if m.causa else ""
    salida.append(f"== VEREDICTO (ADR-0104): {m.veredicto}{causa}")
    if i.declarado is not None:
        que = "COINCIDE" if i.codigo == DECLARA else "NO COINCIDE: se para"
        salida.append(f"== YA DECLARADO: {i.declarado} -> {que}")
    elif not m.causa:
        salida.append(
            "== Vale solo si el control a) tambien ha salido: el libro de EURUSD ya declarado, con "
            "scripts/huso_por_velas.py (ADR-0104, punto 6)"
        )
    return salida


# ------------------------------------------------------------------------- los argumentos
def mes_valido(texto: str) -> str:
    if _MES.fullmatch(texto) is None:
        raise argparse.ArgumentTypeError("el mes va como AAAA-MM, de 2000 a 2099")
    return texto


def potencia_de_diez(texto: str) -> Decimal:
    """Los precios del libro que hacen un punto del indice: 1, 10, 0.1..."""
    if _NUMERO.fullmatch(texto) is not None:
        x = Decimal(texto)
        if x > 0 and {str(n).rstrip("0") for n in x.as_integer_ratio()} == {"1"}:
            return x
    raise argparse.ArgumentTypeError("es una potencia de diez mayor que 0")


ERRORES = (
    HusoError,
    LibroError,
    LibrosError,
    DatasetError,
    AjustesError,
    RegistroError,
    OSError,
)


def main(argv: Sequence[str]) -> int:
    cast(Any, sys.stdout).reconfigure(encoding="utf-8", newline="\n")
    p = argparse.ArgumentParser(prog="huso_nas100.py", description="El huso de un libro de NAS100")
    p.add_argument("--libro", required=True, type=Path)
    p.add_argument("--mes", required=True, type=mes_valido)
    p.add_argument("--formato", required=True, choices=sorted(FORMATOS))
    p.add_argument("--precio-por-punto", required=True, type=potencia_de_diez)
    p.add_argument("--dataset", required=True)
    p.add_argument("--salida", required=True, type=Path)
    p.add_argument("--pestana", default=PESTANA_OPERACIONES)
    p.add_argument("--raiz", type=Path, default=RAIZ)
    a = p.parse_args(list(argv))
    try:
        # Antes de medir: ni se pisa el libro, ni queda el veredicto de otra corrida.
        if a.salida.exists() or not a.salida.parent.is_dir():
            raise HusoError("--salida es un fichero nuevo en una carpeta que ya existe")
        informe = medir_libro(
            a.raiz, a.libro, a.mes, a.formato, a.precio_por_punto, a.dataset, a.pestana
        )
        texto = "\n".join(lineas(informe)) + "\n"
        a.salida.write_text(texto, encoding="utf-8", newline="\n")
    except ERRORES as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return NO_SE_PUDO
    print(texto, end="")
    return informe.codigo


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
