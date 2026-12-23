"""Ni el modulo comun de la medida del huso ni el guion de NAS100 llevan escrita una cifra o un huso
de la regla: se leen de su criterio (ADR-0002; ADR-0104). El guion del EURUSD lo vigila
`tests/unit/test_huso_por_velas.py`, desde antes de que su cuenta pasara al modulo."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]


def constantes(fichero: str) -> list[object]:
    """Las de todo el fichero, menos sus docstrings."""
    arbol = ast.parse((RAIZ / fichero).read_text(encoding="utf-8"))
    docstrings = {
        id(n.body[0].value)
        for n in ast.walk(arbol)
        if isinstance(n, ast.Module | ast.FunctionDef | ast.ClassDef)
        and n.body
        and isinstance(n.body[0], ast.Expr)
        and isinstance(n.body[0].value, ast.Constant)
    }
    return [
        n.value for n in ast.walk(arbol) if isinstance(n, ast.Constant) and id(n) not in docstrings
    ]


@pytest.mark.parametrize(
    ("fichero", "numeros", "textos"),
    [
        # 0 y 1 son los extremos de una fraccion, y no estan en ningun criterio
        ("src/botsito/corpus/huso.py", {0, 1}, {"UTC", "Europe/Madrid"}),
        # los codigos de salida, los desfases del diagnostico y las cuentas con el calendario
        ("scripts/huso_nas100.py", {0, 1, 3, 10, 12, 15, 24, 100}, {"Europe/Madrid"}),
    ],
)
def test_ninguna_cifra_ni_huso_de_la_regla(
    fichero: str, numeros: set[int], textos: set[str]
) -> None:
    """Por lista de lo que SI puede haber: una cifra nueva hay que ponerla aqui y decir por que."""
    hay = constantes(fichero)
    assert {c for c in hay if isinstance(c, int | float) and not isinstance(c, bool)} <= numeros
    escritas = {c for c in hay if isinstance(c, str)}
    assert not escritas & (textos | {"0.80", "0.50", "0.90", "0.99", "0.10", "1.5", "2", "0.9"})
