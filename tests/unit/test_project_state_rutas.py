"""Las rutas de codigo y documentacion citadas en PROJECT_STATE existen.

Nacio de la auditoria global del 2026-09-05: `src/botsito/evidence/historial.py` llevaba desde
ADR-0006 en `comun/` y la seccion Important Files seguia citando la ruta vieja sin que ningun test
lo viera. Desde la dieta (`trabajo/dieta-y-skills`, 2026-10-01) esa seccion vive en
docs/state/HISTORIA.md, que es archivo y puede citar rutas de entonces; la guardia pasa a mirar
PROJECT_STATE ENTERO, que es lo que una sesion lee como presente. `data/` queda fuera: no esta en
git y la CI no la tiene.

Desde `trabajo/deuda-a-su-fichero` (2026-12-08) la deuda abierta vive en docs/state/DEUDA.md, que
tambien es presente: sus rutas se miran igual, con la misma expresion. La de PROJECT_STATE sigue
como estaba, y ahora exige ademas que exista docs/state/DEUDA.md, porque su puntero lo cita.
"""

from __future__ import annotations

import re
from pathlib import Path

_RUTA = re.compile(r"(?<![\w/])((?:src|docs|knowledge|tests|scripts|config)/[\w./-]+)")


def test_las_rutas_de_project_state_existen(repo: Path) -> None:
    texto = (repo / "PROJECT_STATE.md").read_text(encoding="utf-8")
    citadas = sorted({m.group(1).rstrip(".") for m in _RUTA.finditer(texto)})
    assert citadas, "PROJECT_STATE no cita ninguna ruta"
    faltan = [r for r in citadas if not (repo / r).exists() and not r.endswith("/")]
    assert faltan == [], f"rutas citadas en PROJECT_STATE que no existen: {faltan}"


def rutas_de_la_deuda_que_faltan(repo: Path) -> list[str]:
    """Lo mismo que el test de arriba, sobre docs/state/DEUDA.md."""
    ruta = repo / "docs" / "state" / "DEUDA.md"
    assert ruta.is_file(), "falta docs/state/DEUDA.md"
    texto = ruta.read_text(encoding="utf-8")
    citadas = sorted({m.group(1).rstrip(".") for m in _RUTA.finditer(texto)})
    assert citadas, "docs/state/DEUDA.md no cita ninguna ruta"
    return [r for r in citadas if not (repo / r).exists() and not r.endswith("/")]


def test_las_rutas_de_la_deuda_existen(repo: Path) -> None:
    faltan = rutas_de_la_deuda_que_faltan(repo)
    assert faltan == [], f"rutas citadas en docs/state/DEUDA.md que no existen: {faltan}"


def test_una_ruta_inexistente_en_la_deuda_falla(tmp_path: Path) -> None:
    """Roto a proposito: una deuda que cita una ruta que no existe."""
    (tmp_path / "docs" / "state").mkdir(parents=True)
    (tmp_path / "docs" / "state" / "README.md").write_text("x\n", encoding="utf-8")
    (tmp_path / "docs" / "state" / "DEUDA.md").write_text(
        "# Deuda\n\nLa regla, en `docs/state/README.md`.\n\n"
        "- Una deuda (`src/botsito/no_existe.py:12`; docs/validation/NO-EXISTE.md §3).\n",
        encoding="utf-8",
    )
    assert rutas_de_la_deuda_que_faltan(tmp_path) == [
        "docs/validation/NO-EXISTE.md",
        "src/botsito/no_existe.py",
    ]
