"""Ninguna sesion de esta carpeta llega a un conector ni a otro servidor MCP.

Rama `trabajo/conectores-y-decimales` (2026-12-24, docs/validation/CONECTORES-Y-DECIMALES.md; D1 de
su encargo, decision de Aleks del mismo dia): el Google Drive y el Gmail de Aleks aparecian en las
sesiones, y la guardia no mira las herramientas `mcp__`. Lo cierra `.claude/settings.json`, con
piezas que tapan cosas distintas:

- `disableClaudeAiConnectors`: Claude Code no carga los conectores de claude.ai;
- `mcp__*` en `deny`: quita toda herramienta de cualquier servidor, tambien los de los plugins;
- las que leen los recursos de un servidor, cuyo nombre no empieza por `mcp__`.

Mira el fichero, no una sesion: que de verdad no aparezca ninguna lo comprueba Aleks a mano.
"""

from __future__ import annotations

import copy
import json
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any

import pytest

AJUSTES = Path(__file__).resolve().parents[2] / ".claude" / "settings.json"
AJUSTE = "disableClaudeAiConnectors"
PATRON = "mcp__*"
DE_RECURSOS = ("ListMcpResourcesTool", "ReadMcpResourceTool", "ReadMcpResourceDirTool")
# Nombres de las cuatro clases de servidor vistas en una sesion el 2026-12-24.
DE_UN_SERVIDOR = (
    "mcp__claude_ai_Google_Drive__download_file_content",
    "mcp__claude_ai_Gmail__download_gmail_attachment",
    "mcp__plugin_design_notion__authenticate",
    "mcp__claude-in-chrome__computer",
    "mcp__memory__memory_read",
)


def _ajustes() -> dict[str, Any]:
    leido: dict[str, Any] = json.loads(AJUSTES.read_text(encoding="utf-8"))
    return leido


def _abierto(ajustes: dict[str, Any]) -> list[str]:
    """Lo que queda sin cerrar: vacio si estan las cinco piezas."""
    deny = ajustes.get("permissions", {}).get("deny", [])
    abierto = [] if ajustes.get(AJUSTE) is True else [AJUSTE]
    abierto += [n for n in DE_UN_SERVIDOR if not any(fnmatchcase(n, p) for p in deny)]
    if PATRON not in deny:
        abierto.append(PATRON)
    return abierto + [n for n in DE_RECURSOS if n not in deny]


def test_los_conectores_estan_cerrados() -> None:
    assert _abierto(_ajustes()) == []


def test_nada_los_vuelve_a_abrir() -> None:
    """`deny` manda sobre `allow` y `ask`: un nombre de servidor ahi solo confundiria."""
    permisos = _ajustes()["permissions"]
    otros = [*permisos.get("allow", []), *permisos.get("ask", [])]
    assert not [p for p in otros if "mcp" in p.lower()]


@pytest.mark.parametrize("pieza", [PATRON, *DE_RECURSOS])
def test_si_falta_una_pieza_de_deny_se_ve(pieza: str) -> None:
    ajustes = copy.deepcopy(_ajustes())
    ajustes["permissions"]["deny"].remove(pieza)
    assert pieza in _abierto(ajustes)


@pytest.mark.parametrize("valor", [False, None, "true", 1], ids=repr)
def test_si_el_ajuste_no_es_true_se_ve(valor: object) -> None:
    """Tampoco vale el texto «true»: el ajuste es un booleano."""
    assert AJUSTE in _abierto({**_ajustes(), AJUSTE: valor})


@pytest.mark.parametrize("mal", ["mcp_*", "mcp__", "mcp__claude_ai_*", "MCP__*", "mcp__*__"])
def test_un_patron_mal_escrito_se_ve(mal: str) -> None:
    ajustes = copy.deepcopy(_ajustes())
    deny = ajustes["permissions"]["deny"]
    deny[deny.index(PATRON)] = mal
    assert PATRON in _abierto(ajustes)
