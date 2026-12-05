"""Las medidas largas de `trabajo/validar-en-lote` sobre el historial REAL de git.

Este fichero NO empieza por `test_`: la corrida normal de pytest (y por tanto `make check`) no lo
recoge. Se lanza a mano, por su ruta y con `-s` para ver las cifras:

    uv run pytest tests/contract/historial_real.py -s

Son miles de procesos de git (la referencia pregunta cuatro por fichero, unos 4.140 por ronda sobre
los cinco directorios). Mide los criterios (a), (e) y (f) del encargo
(docs/encargos/trabajo-validar-en-lote.md; resultados en docs/validation/VALIDAR-EN-LOTE.md):
(a) la referencia y el lote dan la misma lista, elemento a elemento, en los cinco directorios;
(e) en tres rondas seguidas, la referencia y despues el lote sobre los cinco, el lote tarda como
    mucho la mitad que la referencia en las tres;
(f) los procesos del lote por directorio: como mucho 12, y cuantos ficheros caen al camino fichero
    a fichero y por que clase de motivo.
No imprime contenido: hallazgos (que hoy son cero), recuentos y tiempos.
"""

from __future__ import annotations

import subprocess
import time
from collections import Counter
from pathlib import Path
from unittest import mock

import pytest

from botsito.comun import historial
from botsito.comun.historial import (
    DIRECTORIO_EVIDENCIA,
    DIRECTORIO_FEEDBACK,
    DIRECTORIO_FOTOGRAMAS,
    DIRECTORIO_MANIFIESTOS,
    DIRECTORIO_TRANSCRIPCIONES,
    hay_git,
    modificaciones_en_historial,
    modificaciones_en_historial_por_fichero,
)

DIRECTORIOS = (
    DIRECTORIO_EVIDENCIA,
    DIRECTORIO_FEEDBACK,
    DIRECTORIO_MANIFIESTOS,
    DIRECTORIO_TRANSCRIPCIONES,
    DIRECTORIO_FOTOGRAMAS,
)
TOPE_DE_PROCESOS = 12  # criterio (f) del encargo
RONDAS = 3  # criterio (e)


@pytest.fixture(autouse=True)
def _con_git(repo: Path) -> None:
    if not hay_git(repo):
        pytest.skip("sin git: estas medidas son sobre el historial real")


@pytest.mark.parametrize("directorio", DIRECTORIOS)
def test_a_la_referencia_y_el_lote_dan_la_misma_lista(repo: Path, directorio: str) -> None:
    referencia = modificaciones_en_historial_por_fichero(repo, directorio)
    lote = modificaciones_en_historial(repo, directorio)
    assert referencia is not None, "hay git pero la referencia no se pudo evaluar"
    print(
        f"\n(a) {directorio}: referencia {len(referencia)} hallazgos, lote "
        f"{None if lote is None else len(lote)}"
    )
    assert lote == referencia, {
        "solo_en_la_referencia": sorted(set(referencia) - set(lote or [])),
        "solo_en_el_lote": sorted(set(lote or []) - set(referencia)),
    }


@pytest.mark.parametrize("directorio", DIRECTORIOS)
def test_a_el_primer_commit_que_elige_el_lote_es_el_de_la_referencia(
    repo: Path, directorio: str
) -> None:
    """Hoy el historial real no tiene ningun hallazgo, y (a) compara dos listas vacias. Esto mira
    mas adentro: para cada fichero que el lote decide, el primer commit que elige es el ultimo del
    `log -m --diff-filter=A -- <ruta>` de la referencia, el que saldria en «modificado desde»."""
    pedidos: list[str] = []
    original = historial._objetos

    def anotar(r: Path, nombres: list[str]) -> list[str | None] | None:
        pedidos.extend(nombres)
        return original(r, nombres)

    with mock.patch.object(historial, "_objetos", anotar):
        modificaciones_en_historial(repo, directorio)
    altas: dict[str, str] = {}  # ruta -> el primer commit que eligio el lote
    for nombre in pedidos:
        alta, _, ruta = nombre.partition(":")
        if alta != "HEAD":
            altas[ruta] = alta
    distintas = []
    for ruta, alta in altas.items():
        log = subprocess.run(
            ["git", "-c", "core.quotepath=false", "log", "-m", "--format=%H"]
            + ["--diff-filter=A", "--no-renames", "--", ruta],
            cwd=repo,
            capture_output=True,
            encoding="utf-8",
            check=True,
        ).stdout.split()
        if not log or log[-1] != alta:
            distintas.append(ruta)
    print(
        f"\n(a) {directorio}: {len(altas)} primeros commits decididos por el lote, "
        f"{len(distintas)} distintos de los de la referencia"
    )
    assert distintas == []


@pytest.mark.parametrize("directorio", DIRECTORIOS)
def test_f_procesos_del_lote_por_directorio(repo: Path, directorio: str) -> None:
    motivos: Counter[str] = Counter()
    original = historial._origen_o_motivo

    def anotar(
        del_recorrido: list[str],
        de_todo: list[str],
        padres: dict[str, list[str]],
        fechas: dict[str, int],
        min_descendiente: dict[str, int],
    ) -> tuple[str | None, str]:
        alta, motivo = original(del_recorrido, de_todo, padres, fechas, min_descendiente)
        if alta is None:
            motivos[motivo] += 1
        return alta, motivo

    with (
        mock.patch.object(historial, "_origen_o_motivo", anotar),
        mock.patch.object(subprocess, "run", wraps=subprocess.run) as espia,
    ):
        modificaciones_en_historial(repo, directorio)
    print(
        f"\n(f) {directorio}: {espia.call_count} procesos; caen al camino fichero a fichero "
        f"{sum(motivos.values())}, por clase {dict(motivos)}"
    )
    assert espia.call_count <= TOPE_DE_PROCESOS


def test_e_cronometro_tres_rondas(repo: Path) -> None:
    cifras: list[tuple[float, float]] = []
    for _ in range(RONDAS):
        inicio = time.perf_counter()
        for directorio in DIRECTORIOS:
            modificaciones_en_historial_por_fichero(repo, directorio)
        medio = time.perf_counter()
        for directorio in DIRECTORIOS:
            modificaciones_en_historial(repo, directorio)
        fin = time.perf_counter()
        cifras.append((medio - inicio, fin - medio))
    print()
    for n, (referencia, lote) in enumerate(cifras, start=1):
        print(
            f"(e) ronda {n}: referencia {referencia:.2f} s, lote {lote:.2f} s, "
            f"lote/referencia {lote / referencia:.3f}"
        )
    assert all(lote <= referencia / 2 for referencia, lote in cifras), cifras
