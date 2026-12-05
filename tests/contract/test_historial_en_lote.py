"""`modificaciones_en_historial` en lote frente a su referencia fichero a fichero.

Rama `trabajo/validar-en-lote` (docs/validation/VALIDAR-EN-LOTE.md). Fase 0: la medida de 0.0.13
del encargo, un repo temporal con una rama descartada por `merge -s ours`. Se monta aqui y no en un
guion suelto: la guardia de Claude Code niega `git init` y `git merge -s` fuera de `tests/`
(GIT_SUBCOMANDOS y GIT_MERGE_ESTRATEGIAS de `.claude/hooks/guardia.py`), y la suite de `tests/` es
la forma que admite.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from botsito.comun.historial import modificaciones_en_historial

D = "knowledge/evidence"
EV = f"{D}/v1/ev-v1-000001-aaaaaaaa.yaml"
EV2 = f"{D}/v1/ev-v1-000002-bbbbbbbb.yaml"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, encoding="utf-8"
    ).stdout.strip()


def _repo(carpeta: Path) -> Path:
    _git(carpeta, "init", "-q", "-b", "main")
    _git(carpeta, "config", "user.email", "t@t")
    _git(carpeta, "config", "user.name", "t")
    _git(carpeta, "config", "core.autocrlf", "false")
    return carpeta


def _escribir(repo: Path, ruta: str, texto: str) -> None:
    (repo / ruta).parent.mkdir(parents=True, exist_ok=True)
    (repo / ruta).write_bytes(texto.encode("utf-8"))


def _commit(repo: Path, mensaje: str = "c") -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", mensaje)


def test_0_0_13_log_m_no_poda_la_rama_descartada_por_merge_ours(tmp_path: Path) -> None:
    """main da de alta EV; una rama da de alta EV2; main avanza; `merge -s ours` descarta la rama,
    y EV2 nunca llega a HEAD. Medido en la fase 0 con git 2.55.0.windows.5: sin `-m`, el log de
    EV2 poda la rama (no ve nada); con `-m`, la recorre y ve el alta, y el log del directorio
    tambien. Por eso la funcion de hoy da «borrado o renombrado» para EV2. Si otro git podara con
    `-m`, la funcion de hoy no veria EV2 y daria []: el test lo dice, en vez de fallar."""
    repo = _repo(tmp_path)
    _escribir(repo, EV, "id: x\n")
    _commit(repo, "alta de EV")
    _git(repo, "checkout", "-q", "-b", "rama")
    _escribir(repo, EV2, "id: descartado\n")
    _commit(repo, "alta de EV2 en la rama")
    alta_en_rama = _git(repo, "rev-parse", "HEAD")
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "m.txt", "m\n")
    _commit(repo, "main avanza")
    _git(repo, "merge", "-s", "ours", "--no-ff", "-q", "-m", "descarta la rama", "rama")

    assert _git(repo, "log", "--format=%H", "--", EV2) == ""
    con_m = _git(repo, "log", "-m", "--format=%H", "--diff-filter=A", "--no-renames", "--", EV2)
    del_directorio = _git(
        repo, "log", "-m", "--format=", "--name-only", "--diff-filter=A", "--no-renames", "--", D
    )
    hoy = modificaciones_en_historial(repo, D)
    print(f"\ncon -m: {con_m.split()}; directorio: {del_directorio.split()}; hoy: {hoy}")
    if alta_en_rama in con_m.split():
        assert EV2 in del_directorio.split()
        assert hoy == [f"borrado o renombrado: {EV2}"]
    else:
        assert hoy == []
