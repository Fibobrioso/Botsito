"""Lo comun de los guiones que miden POR VELAS el huso de un libro (ADR-0039 §5; ADR-0104).

Salio de `scripts/huso_por_velas.py` el 2026-12-23 (rama `trabajo/huso-libro-nas100`), sin cambiar
ninguna cuenta: el guion del EURUSD y `scripts/huso_nas100.py` usan las mismas funciones, cada uno
con su criterio. Es puro: no abre libros ni velas, no lee configuracion y no lleva ninguna cifra ni
huso de la regla. Las cifras llegan en `Criterio`, y la vela de cada minuto la da quien llama.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

NO_CONCLUYENTE = "NO CONCLUYENTE"


class HusoError(ValueError):
    """La medida no se puede hacer con lo que hay. Nunca nombra un dia ni una fila."""


@dataclass(frozen=True)
class Criterio:
    margen_puntos: int
    husos: tuple[str, str]
    umbral_decide: Decimal
    umbral_otro: Decimal


@dataclass(frozen=True)
class Fila:
    """Una fila comparable: su instante UTC leido con cada huso, y su entrada."""

    instantes: Mapping[str, datetime]
    entrada: Decimal


@dataclass(frozen=True)
class Rango:
    minima: int
    maxima: int
    escala: int  # puntos por unidad de precio: del dataset, no de aqui


@dataclass(frozen=True)
class Comparables:
    filas: list[Fila]
    # Hubo filas de los dias pedidos que con un huso caen en un dia y con el otro en otro -o fuera
    # de los pedidos-. De ellas sale SOLO esto: un booleano (ADR-0039 §5).
    frontera: bool
    # Filas comparables cuya entrada no es un numero: no se pueden medir.
    sin_entrada: int


def umbral(valor: Any, clave: str, nombre: str) -> Decimal:
    """Una fraccion entre 0 y 1, escrita como texto decimal."""
    if not isinstance(valor, str):
        raise HusoError(f"{nombre}: `{clave}` va como texto decimal, entre comillas")
    try:
        d = Decimal(valor)
    except InvalidOperation as exc:
        raise HusoError(f"{nombre}: `{clave}` no es un decimal") from exc
    if not d.is_finite() or d < 0 or d > 1:
        raise HusoError(f"{nombre}: `{clave}` es una fraccion entre 0 y 1")
    return d


def dos_husos(husos: Any, nombre: str) -> tuple[str, str]:
    """Exactamente dos husos distintos y conocidos."""
    if not isinstance(husos, list):
        raise HusoError(f"{nombre}: `husos` son exactamente dos husos distintos")
    try:
        # Desempaquetar en dos nombres ES la regla: exactamente dos husos.
        primero, segundo = (str(h) for h in husos)
    except (TypeError, ValueError) as exc:
        raise HusoError(f"{nombre}: `husos` son exactamente dos husos distintos") from exc
    if primero == segundo:
        raise HusoError(f"{nombre}: `husos` son exactamente dos husos distintos")
    for h in (primero, segundo):
        try:
            ZoneInfo(h)
        except (ZoneInfoNotFoundError, ValueError) as exc:
            raise HusoError(f"{nombre}: huso {h!r} desconocido") from exc
    return primero, segundo


def criterio_de(margen: int, husos: Any, decide: Any, otro: Any, nombre: str) -> Criterio:
    """El criterio con sus dos umbrales validados: el segundo, por debajo del primero."""
    los_dos = dos_husos(husos, nombre)
    umbral_decide = umbral(decide, "umbral_decide", nombre)
    umbral_otro = umbral(otro, "umbral_otro", nombre)
    if umbral_otro >= umbral_decide:
        raise HusoError(f"{nombre}: `umbral_otro` tiene que quedar por debajo de `umbral_decide`")
    return Criterio(margen, los_dos, umbral_decide, umbral_otro)


def comparables(
    lecturas: Mapping[str, Sequence[Mapping[str, str | None]]], husos: tuple[str, str]
) -> Comparables:
    """Las filas que el lector devuelve con LOS DOS husos y con el MISMO `_dia` en los dos.

    Una fila se reconoce por su texto crudo -`dateStart` y `entryPrice`-, que no depende del huso:
    su dia con cada huso depende solo de ese texto. Una fila que solo sale con un huso, o con dias
    distintos, es de frontera y se descarta: puede ser, con el otro huso, de un dia reservado.
    """
    a, b = husos
    por_huso: dict[str, dict[tuple[str, str], list[Mapping[str, str | None]]]] = {
        h: defaultdict(list) for h in husos
    }
    for h in husos:
        for fila in lecturas[h]:
            clave = (str(fila.get("dateStart")), str(fila.get("entryPrice")))
            por_huso[h][clave].append(fila)
    frontera = False
    sin_entrada = 0
    filas: list[Fila] = []
    for clave in sorted(set(por_huso[a]) | set(por_huso[b])):
        fa, fb = por_huso[a].get(clave, []), por_huso[b].get(clave, [])
        dias_a = {str(f.get("_dia")) for f in fa}
        dias_b = {str(f.get("_dia")) for f in fb}
        if not fa or len(fa) != len(fb) or dias_a != dias_b:
            frontera = True
            continue
        for x, y in zip(fa, fb, strict=True):
            try:
                entrada = Decimal(str(x.get("entryPrice")))
            except InvalidOperation:
                sin_entrada += 1
                continue
            if not entrada.is_finite():
                sin_entrada += 1
                continue
            filas.append(
                Fila(
                    {
                        a: datetime.fromisoformat(str(x["_instante_utc"])),
                        b: datetime.fromisoformat(str(y["_instante_utc"])),
                    },
                    entrada,
                )
            )
    return Comparables(filas, frontera, sin_entrada)


def minuto(instante: datetime) -> datetime:
    return instante.replace(second=0, microsecond=0)


def medir(
    filas: Sequence[Fila],
    vela_de: Callable[[datetime], Rango | None],
    criterio: Criterio,
) -> dict[str, tuple[int, int, int]]:
    """`huso -> (dentro, total, sin vela)`. Puro: la vela la da quien llama. Una fila sin vela
    cuenta en el total y no dentro, como en la medida a mano."""
    cuenta: dict[str, tuple[int, int, int]] = {}
    for h in criterio.husos:
        dentro = total = sin_vela = 0
        for fila in filas:
            total += 1
            vela = vela_de(minuto(fila.instantes[h]))
            if vela is None:
                sin_vela += 1
                continue
            puntos = int(fila.entrada * vela.escala)
            m = criterio.margen_puntos
            if vela.minima - m <= puntos <= vela.maxima + m:
                dentro += 1
        cuenta[h] = (dentro, total, sin_vela)
    return cuenta


def decidir(cuenta: Mapping[str, tuple[int, int, int]], criterio: Criterio) -> str:
    """§5 literal: un huso >= umbral_decide Y el otro <= umbral_otro. Si no, NO CONCLUYENTE."""
    a, b = criterio.husos
    if cuenta[a][1] == 0:
        return NO_CONCLUYENTE
    tasa = {h: Decimal(cuenta[h][0]) / Decimal(cuenta[h][1]) for h in (a, b)}
    for uno, otro in ((a, b), (b, a)):
        if tasa[uno] >= criterio.umbral_decide and tasa[otro] <= criterio.umbral_otro:
            return uno
    return NO_CONCLUYENTE
