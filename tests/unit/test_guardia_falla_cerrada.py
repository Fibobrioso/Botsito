"""La guardia falla CERRADA: si no puede decidir, la herramienta no se ejecuta.

Rama `trabajo/guardia-bloquea` (2026-12-22, docs/validation/GUARDIA-BLOQUEA.md; D1 y D4 de su
encargo). Hasta entonces habia tres maneras de que un fallo dejara pasar: Claude Code sigue adelante
si un hook `PreToolUse` sale con un codigo distinto de 0 y 2, no arranca o agota su plazo, salvo con
`"onFailure": "block"`; `guardia.py` devolvia 0 ante un fallo interno que no mencionara material
sensible; y `solo_lectura.py` no capturaba un fallo propio, que sale con 1.

Aqui se comprueba el AJUSTE y los dos guiones. Que Claude Code haga caso del ajuste solo se puede
ver en vivo: esta en el informe.
"""

from __future__ import annotations

import importlib.util
import io
import json
import os
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any

import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[2]
CLAUDE = RAIZ / ".claude"
GUIONES = {"guardia": CLAUDE / "hooks" / "guardia.py", "solo": CLAUDE / "hooks" / "solo_lectura.py"}


# ---------------------------------------------------------------- el ajuste, en los tres sitios
def _hooks_pretooluse(doc: dict[str, Any]) -> Iterator[dict[str, Any]]:
    for entrada in (doc.get("hooks") or {}).get("PreToolUse") or []:
        yield from entrada["hooks"]


def _sin_ajuste(doc: dict[str, Any]) -> list[str]:
    """Los hooks PreToolUse de `doc` que dejarian pasar si fallan."""
    return [
        str(h.get("command", h)) for h in _hooks_pretooluse(doc) if h.get("onFailure") != "block"
    ]


def _frontmatter(fichero: Path) -> dict[str, Any]:
    texto = fichero.read_text(encoding="utf-8")
    assert texto.startswith("---\n"), fichero.name
    doc = yaml.safe_load(texto[4:].partition("\n---\n")[0])
    assert isinstance(doc, dict), fichero.name
    return doc


def _sitios() -> dict[str, dict[str, Any]]:
    sitios = {"settings.json": json.loads((CLAUDE / "settings.json").read_text(encoding="utf-8"))}
    for agente in sorted((CLAUDE / "agents").glob("*.md")):
        sitios[agente.name] = _frontmatter(agente)
    return sitios


def test_todo_hook_pretooluse_bloquea_si_falla() -> None:
    sitios = _sitios()
    con_hook = {n for n, doc in sitios.items() if list(_hooks_pretooluse(doc))}
    assert con_hook >= {"settings.json", "revisor.md", "auditor-encargo.md"}
    faltan = {n: f for n, doc in sitios.items() if (f := _sin_ajuste(doc))}
    assert faltan == {}, 'sin `"onFailure": "block"`: un fallo suyo deja pasar la herramienta'


def test_un_hook_nuevo_sin_el_ajuste_se_ve() -> None:
    """Que el test de arriba puede fallar: un hook mas, sin el ajuste o con `continue`."""
    bueno = {"type": "command", "command": "a", "onFailure": "block"}
    for malo in ({"type": "command", "command": "b"}, {"command": "b", "onFailure": "continue"}):
        doc = {"hooks": {"PreToolUse": [{"matcher": "Read", "hooks": [bueno]}, {"hooks": [malo]}]}}
        assert _sin_ajuste(doc) == ["b"]


def test_el_ajuste_no_va_en_un_hook_asincrono() -> None:
    """La documentacion dice que `onFailure` no hace nada en un hook `async`: seria decorativo."""
    for nombre, doc in _sitios().items():
        for h in _hooks_pretooluse(doc):
            assert not h.get("async") and not h.get("asyncRewake"), nombre


# ------------------------------------------------------------------- un fallo interno provocado
@pytest.fixture
def modulos() -> Iterator[dict[str, ModuleType]]:
    """Los dos guiones, cargados aparte: lo que se rompe aqui no lo ven los demas tests."""
    salida = {}
    for clave, fichero in GUIONES.items():
        spec = importlib.util.spec_from_file_location(f"falla_cerrada_{clave}", fichero)
        assert spec is not None and spec.loader is not None
        modulo = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = modulo
        spec.loader.exec_module(modulo)
        salida[clave] = modulo
    yield salida
    for clave in GUIONES:
        sys.modules.pop(f"falla_cerrada_{clave}", None)


INOCUOS = {
    "Read": {"file_path": "docs/a.md"},
    "Glob": {"pattern": "*.md"},
    "Bash": {"command": "echo hola"},
    "PowerShell": {"command": "Get-ChildItem docs"},
}


def _main(modulo: ModuleType, evento: Any, monkeypatch: pytest.MonkeyPatch) -> int:
    crudo = io.BytesIO(json.dumps(evento).encode("utf-8"))
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=crudo))
    codigo = modulo.main()
    assert isinstance(codigo, int)
    return codigo


def _lanza(*_: Any, **__: Any) -> Any:
    raise RuntimeError("fallo provocado")


@pytest.mark.parametrize("roto", ["decidir", "Politica"])
@pytest.mark.parametrize("herramienta", sorted(INOCUOS))
def test_un_fallo_interno_de_la_guardia_bloquea_sin_material_de_por_medio(
    modulos: dict[str, ModuleType],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    herramienta: str,
    roto: str,
) -> None:
    g = modulos["guardia"]
    evento = {"tool_name": herramienta, "tool_input": INOCUOS[herramienta], "cwd": str(RAIZ)}
    assert _main(g, evento, monkeypatch) == 0  # el mismo evento, sin romper nada, pasa
    monkeypatch.setattr(g, roto, _lanza)
    assert _main(g, evento, monkeypatch) == 2
    mensaje = capsys.readouterr().err
    assert "fallo" in mensaje and "RuntimeError: fallo provocado" in mensaje


def test_un_fallo_interno_de_solo_lectura_bloquea(
    modulos: dict[str, ModuleType],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    s = modulos["solo"]
    evento = {"tool_name": "Bash", "tool_input": {"command": "git status"}}
    assert _main(s, evento, monkeypatch) == 0
    monkeypatch.setattr(s, "motivo", _lanza)
    assert _main(s, evento, monkeypatch) == 2
    assert "RuntimeError: fallo provocado" in capsys.readouterr().err


@pytest.mark.parametrize(("clave", "pieza"), [("guardia", "analizar_bash"), ("solo", "tokenizar")])
def test_un_bloqueo_sin_motivo_o_que_no_se_puede_decir_bloquea_igual(
    modulos: dict[str, ModuleType], monkeypatch: pytest.MonkeyPatch, clave: str, pieza: str
) -> None:
    """Del ataque: los dos preguntaban `if motivo`, y uno vacio era «pasa»."""
    modulo = modulos[clave]
    guardia = modulo if clave == "guardia" else modulo.guardia

    def bloquea(*_: Any, **__: Any) -> Any:
        raise guardia.BloqueoError("")

    evento = {"tool_name": "Bash", "tool_input": {"command": "git status"}, "cwd": str(RAIZ)}
    with monkeypatch.context() as m:
        m.setattr(guardia, pieza, bloquea)
        assert _main(modulo, evento, m) == 2
        m.setattr(sys, "stderr", SimpleNamespace(write=_sin_sitio, flush=_sin_sitio))
        assert _main(modulo, evento, m) == 2
    assert _main(modulo, evento, monkeypatch) == 0


def _sin_sitio(*_: Any) -> Any:
    raise OSError("no queda sitio")


# -------------------------------------------------------------- lo que no es un evento, por stdin
def _proceso(guion: str, entrada: bytes) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(GUIONES[guion])],
        input=entrada,
        capture_output=True,
        check=False,
        env={**os.environ, "PYTHONUTF8": "1"},
    )


@pytest.mark.parametrize("guion", sorted(GUIONES))
@pytest.mark.parametrize(
    "entrada",
    [
        b"[]",
        b'["Read"]',
        b'"Read"',
        b"3",
        b"null",
        b"true",
        b"",
        b"{",
        b"\xff\xfe",
        b"[" * 100_000,
        b'{"tool_name": "Bash", "tool_input": ["git status"]}',
        b'{"tool_name": "Bash", "tool_input": "git status"}',
        b'{"tool_name": "Bash", "tool_input": {"command": ["git", "status"]}}',
        b'{"tool_name": ["Bash"], "tool_input": {"command": "git status"}}',
        b'{"tool_input": {"command": "git status"}}',
        b'{"tool_name": "Bash", "tool_input": {"cmd": "git status"}}',
        b'{"tool_name": "Bash", "tool_input": null}',
        b"{}",
    ],
    ids=lambda e: e[:24].decode("latin-1") or "vacio",
)
def test_lo_que_no_es_un_evento_sale_con_2(guion: str, entrada: bytes) -> None:
    r = _proceso(guion, entrada)
    assert r.returncode == 2, r.stderr[-300:]
    assert r.stderr.strip(), "bloquea sin decir por que"


@pytest.mark.parametrize(
    ("herramienta", "campo"),
    [("Read", "file_path"), ("Grep", "path"), ("Glob", "pattern"), ("PowerShell", "command")],
)
def test_un_campo_que_no_es_texto_se_bloquea(
    modulos: dict[str, ModuleType], herramienta: str, campo: str
) -> None:
    """`str()` de una lista daba una ruta que no existe, y pasaba."""
    g = modulos["guardia"]
    evento = {"tool_name": herramienta, "tool_input": {campo: ["docs"]}, "cwd": str(RAIZ)}
    assert "no es texto" in str(g.decidir(evento, g.Politica(RAIZ)))


@pytest.mark.parametrize(
    ("guion", "evento"),
    [
        ("guardia", {"tool_name": "Read", "tool_input": {"file_path": "x\ud800.cruda-NO-LEER"}}),
        ("solo", {"tool_name": "Bash", "tool_input": {"command": "echo a > x\ud800"}}),
    ],
)
def test_un_motivo_que_no_se_puede_escribir_bloquea_igual(
    guion: str, evento: dict[str, Any]
) -> None:
    """Un sustituto suelto en la ruta: se decidia negar y el proceso moria al ESCRIBIR el motivo,
    con un 1 que dejaba pasar."""
    r = _proceso(guion, json.dumps(evento).encode("ascii"))
    assert r.returncode == 2, r.stderr[-300:]
