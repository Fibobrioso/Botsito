"""0.0.3 a 0.0.6 de trabajo/puerta-antes-de-f26, medidos SIN git: `holdout.abrir` se sustituye por
un registrador que deja pasar (la puerta firmada, simulada) y `gastar_pregunta` es la real, que no
necesita git. Rondas y kit sinteticos, como los de tests/unit/test_puerta_holdout.py.

Uso: uv run pytest -s -q -p no:cacheprovider <este fichero>
"""

from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import Any

import pytest

from botsito.cases import holdout
from botsito.cases.holdout import FICHERO_PREREGISTRO, preguntas_del_preregistro

CONFIG_KAPPA = """simbolo: XXXYYY
dataset_prefijo: prueba-
ventana_local: {desde: "00:00", hasta: "15:00"}
sesiones:
  - {nombre: "07-11", desde: "07:00", hasta: "11:00"}
  - {nombre: "11-15", desde: "11:00", hasta: "15:00"}
anclajes_candidatos:
  - {etiqueta: madrid-00, hora: "00:00", huso: Europe/Madrid, coincide_con_sesiones: false}
  - {etiqueta: ny-17, hora: "17:00", huso: America/New_York, coincide_con_sesiones: true}
min_velas_ventana: 850
etiquetas: [compra, venta, no_trade]
particiones: {dev: 0, holdout-1: 1, holdout-2: 1, holdout-3: 0}
"""
RELLENO = (
    "# PREREGISTRO\n\numbral: 0.8\n\n## Preguntas\n\n"
    "- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | de que va\n"
)
S1, S2 = "2026-09-15-sesion-01", "2026-09-16-sesion-02"
DOS = "caso-xxxyyy-2026-05-05"
DEV = "caso-xxxyyy-2026-05-07"
VENTA = "07-11: venta; 11-15: no_trade"
COMPRA = "07-11: compra; 11-15: no_trade"
ILEGIBLE = "si esto se parsea, se ha leido una etiqueta"


def _label(raiz: Path, sesion: str, caso: str, valor: str, literal: str = "lo que dijo") -> None:
    from botsito.feedback.modelo import escribir_registro

    escribir_registro(
        raiz / "knowledge" / "feedback",
        {
            "sesion": sesion,
            "fecha": sesion[:10],
            "recibido_el": sesion[:10],
            "procedencia": "trader_hoja",
            "medio": "escrito",
            "objetivo": {"tipo": "caso", "id": caso},
            "accion": "LABEL_CASE",
            "respuesta_literal": literal,
            "valor_resultante": valor,
            "registrado_por": "aleks",
        },
    )


def _kit(raiz: Path, vistos: str = "meses: []\ndias: []\n") -> None:
    kit = raiz / "knowledge" / "cases" / "kit"
    (kit / S1).mkdir(parents=True)
    (kit / "config.yaml").write_text(CONFIG_KAPPA, encoding="utf-8")
    (kit / "vistos.yaml").write_text(vistos, encoding="utf-8")
    (kit / S1 / "particiones.yaml").write_text(
        f"sesion: {S1}\nseed: 1\nasignacion:\n  {DOS}: holdout-2\n  {DEV}: dev\n", encoding="utf-8"
    )
    (raiz / "docs" / "validation").mkdir(parents=True)
    (raiz / FICHERO_PREREGISTRO).write_text(RELLENO, encoding="utf-8")


@pytest.fixture
def abiertas(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    llamadas: list[str] = []
    monkeypatch.setattr(holdout, "abrir", lambda _r, p, _q: llamadas.append(p))
    return llamadas


def _correr(raiz: Path, b: str = S2, renombrar: str | None = None) -> str:
    from botsito.cases.paquete import kappa_entre_sesiones
    from botsito.feedback.modelo import cargar_feedback

    registros = cargar_feedback(raiz / "knowledge" / "feedback")
    if renombrar is not None:
        registros = [
            dataclasses.replace(r, sesion=renombrar) if r.sesion == S2 else r for r in registros
        ]
    try:
        kappa_entre_sesiones(raiz, registros, S1, b, True, "P1", "holdout-2")
        return "SIN ERROR"
    except Exception as exc:  # noqa: BLE001 - es una medida
        return f"{type(exc).__name__}: {exc}"


def _informe(nombre: str, raiz: Path, abiertas: list[str], error: str) -> None:
    estado = preguntas_del_preregistro((raiz / FICHERO_PREREGISTRO).read_text(encoding="utf-8"))
    print(
        f"\n[{nombre}] abrir llamado con {abiertas}; P1 queda {estado['P1']}; "
        f"el mensaje nombra el caso reservado: {DOS in error}\n    {error[:300]}"
    )


ESCENARIOS: dict[str, dict[str, Any]] = {
    "0.0.3 reservado solo en la ronda a": {"labels": [(S1, DOS, COMPRA), (S1, DEV, VENTA), (S2, DEV, VENTA)]},
    "0.0.3 reservado solo en la ronda b": {"labels": [(S2, DOS, COMPRA), (S1, DEV, VENTA), (S2, DEV, VENTA)]},
    "0.0.4 desarrollo en una sola ronda": {"labels": [(S1, DOS, COMPRA), (S2, DOS, COMPRA), (S1, DEV, VENTA)]},
    "0.0.4 desarrollo mal formado": {
        "labels": [(S1, DOS, COMPRA), (S2, DOS, COMPRA), (S1, DEV, ILEGIBLE), (S2, DEV, ILEGIBLE)]
    },
    "0.0.4 duplicado del reservado": {
        "labels": [(S1, DOS, COMPRA), (S2, DOS, COMPRA), (S1, DOS, VENTA, "otra respuesta")]
    },
    "0.0.4 nombre de ronda invalido (registros renombrados en memoria)": {
        "labels": [(S1, DOS, COMPRA), (S2, DOS, COMPRA)],
        "renombrar": "ronda-b",
    },
    "0.0.4 vistos.yaml ilegible": {
        "labels": [(S1, DOS, COMPRA), (S2, DOS, COMPRA)],
        "vistos": "meses: []\n",
    },
}


@pytest.mark.parametrize("nombre", list(ESCENARIOS))
def test_medir_kappa(tmp_path: Path, abiertas: list[str], nombre: str) -> None:
    esc = ESCENARIOS[nombre]
    _kit(tmp_path, esc.get("vistos", "meses: []\ndias: []\n"))
    for etiqueta in esc["labels"]:
        _label(tmp_path, *etiqueta)
    renombrar = esc.get("renombrar")
    error = _correr(tmp_path, b=renombrar or S2, renombrar=renombrar)
    _informe(nombre, tmp_path, abiertas, error)


def test_medir_stderr_de_la_cli(
    tmp_path: Path, abiertas: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    """0.0.5: por la CLI, el error de `calcular` sale por stderr y nombra el caso reservado."""
    from botsito import cli

    _kit(tmp_path)
    for etiqueta in [(S1, DOS, COMPRA), (S1, DEV, VENTA), (S2, DEV, VENTA)]:
        _label(tmp_path, *etiqueta)
    capsys.readouterr()
    codigo = cli.main(
        [
            "--repo", str(tmp_path), "kit", "kappa", "--sesion-a", S1, "--sesion-b", S2,
            "--incluir-holdout", "--pregunta", "P1", "--particion", "holdout-2",
        ]
    )
    salida = capsys.readouterr()
    print(
        f"\n[0.0.5 CLI] salida {codigo}; abrir con {abiertas}; caso reservado en stderr: "
        f"{DOS in salida.err}; en stdout: {DOS in salida.out}\n    stderr: {salida.err[:300]}"
    )

