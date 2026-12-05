"""El paso de ffmpeg de la CI lleva su propio límite y reintentos (`trabajo/limpieza-tests-ci`, B).

Hasta esta rama, `sudo apt-get install ffmpeg` no tenía límite propio: cuando el runner se colgaba
instalándolo, el job se quedaba parado hasta los 20 minutos de su `timeout-minutes` y se cancelaba
antes de `make check` (HISTORIA.md lo registra varias veces; docs/validation/LIMPIEZA-TESTS-CI.md,
B). Este test fija que el paso de ffmpeg tenga un límite propio menor que el del job, que cada
intento vaya con `timeout` y DENTRO de `sudo` (para que su señal de matar llegue a `apt-get`, que
corre como root), que haya más de un intento y que antes de cada uno se recomponga un `dpkg` que un
intento matado pudo dejar a medias. Lo que no cubre: un run que no registra ningún paso (un runner
que no arrancó); eso lo dice `docs/runbooks/RITUAL.md`.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

CI = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"


def _job() -> dict[str, Any]:
    flujo = yaml.safe_load(CI.read_text(encoding="utf-8"))
    jobs = flujo["jobs"]
    assert len(jobs) == 1, list(jobs)  # un solo job: el que corre `make check`
    job: dict[str, Any] = next(iter(jobs.values()))
    return job


def _paso_de_ffmpeg(job: dict[str, Any]) -> dict[str, Any]:
    pasos = [p for p in job["steps"] if "apt-get install" in str(p.get("run", ""))]
    assert len(pasos) == 1, pasos
    paso: dict[str, Any] = pasos[0]
    return paso


def test_el_paso_de_ffmpeg_lleva_limite_propio_menor_que_el_del_job() -> None:
    job = _job()
    paso = _paso_de_ffmpeg(job)
    limite = paso.get("timeout-minutes")
    assert isinstance(limite, int), paso
    assert isinstance(job["timeout-minutes"], int)
    assert 0 < limite < job["timeout-minutes"], (limite, job["timeout-minutes"])


def test_el_paso_de_ffmpeg_reintenta_con_timeout_y_recompone_dpkg() -> None:
    paso = _paso_de_ffmpeg(_job())
    run = str(paso["run"])
    intentos = re.search(r"for \w+ in ((?:\d+ ?)+); do", run)
    assert intentos is not None, run
    n_intentos = len(intentos.group(1).split())
    assert n_intentos >= 2, intentos.group(1)
    tope = re.search(r"\btimeout (?:--kill-after=(\d+) )?(\d+) ", run)
    assert tope is not None, run
    assert "dpkg --configure -a" in run, run
    # todos los intentos, con su margen para matar, caben en el límite propio del paso
    por_intento = int(tope.group(2)) + int(tope.group(1) or 0)
    assert n_intentos * por_intento < int(paso["timeout-minutes"]) * 60, (n_intentos, por_intento)


def test_el_timeout_corre_dentro_de_sudo() -> None:
    """`sudo timeout … sh -c '…apt-get…'` y no `timeout … sudo sh -c '…'` (la forma de P-G b.2).
    Fuera de `sudo`, el SIGKILL de `--kill-after` mataría a `sudo` y no a `apt-get`, que no lo
    recibe; dentro, `timeout` es root y lo manda a su grupo de procesos (revisor de
    trabajo/limpieza-tests-ci, b3)."""
    run = str(_paso_de_ffmpeg(_job())["run"])
    assert re.search(r"\bsudo timeout\b", run), run
    assert not re.search(r"\btimeout\b[^\n]*\bsudo\b", run), run
