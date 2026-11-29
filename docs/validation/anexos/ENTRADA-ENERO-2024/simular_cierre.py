"""«Para la orden de cierre» de ENTRADA-ENERO-2024.md: aplica a un CLON DESECHABLE las lineas que
se proponen para el cierre (la F de la Next Action de PROJECT_STATE.md y el `Estado` de R4.10 en la
hoja de ruta), para correr despues sobre el clon TODOS los tests que leen esos ficheros.

La raiz del clon va por argumento (regla 2 de CLAUDE.md): el guion nunca escribe en el repositorio
de trabajo. Sale con error si alguna linea de partida no esta tal cual.

    uv run python docs/validation/anexos/ENTRADA-ENERO-2024/simular_cierre.py --raiz <clon>
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

F_ANTES = (
    "F17 (ADR-0099 §5; F17-HISTORIAL.md y F17-ORDENES.md, sin correr) y el backtest del trader con "
    "costes (ADR-0100, R4.10), pendientes."
)
F_DESPUES = (
    "F17 (ADR-0099 §5; F17-HISTORIAL.md y F17-ORDENES.md, sin correr), pendiente; el backtest del "
    "trader con costes (ADR-0100, R4.10): enero de 2024 en el corpus y en vistos.yaml, con la "
    "guardia y sus velas, pero SIN DECLARAR, porque el lector no encuentra en su libro la pestaña "
    "esperada (ENTRADA-ENERO-2024.md, PARADA c; decide el consultor); julio de 2024, pendiente."
)
R410_ANTES = "- **Hecho cuando:** su lectura de ADR-0100 §4, escrita.\n- **Estado:** ABIERTA."
R410_DESPUES = (
    "- **Hecho cuando:** su lectura de ADR-0100 §4, escrita.\n"
    "- **Estado:** ABIERTA. Enero de 2024 (`trabajo/entrada-enero-2024`, ENTRADA-ENERO-2024.md): "
    "la guardia lo lee, sus velas M1 están, y su libro está en el corpus y en vistos.yaml, pero "
    "sin declarar: el lector no encuentra ni `backtesting-analytics` ni `analytics` (PARADA c, "
    "decide el consultor). Julio de 2024, pendiente, y con él §3 y §4 sobre los dos meses "
    "(ADR-0100 §2, recuadro del 2026-11-28)."
)


def sustituir(ruta: Path, antes: str, despues: str) -> None:
    texto = ruta.read_text(encoding="utf-8")
    if texto.count(antes) != 1:
        raise SystemExit(f"ERROR: {ruta.name}: la linea de partida sale {texto.count(antes)} veces")
    ruta.write_bytes(texto.replace(antes, despues).encode("utf-8"))


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True, help="raiz del clon desechable")
    raiz = Path(p.parse_args(argv).raiz).resolve()
    sustituir(raiz / "PROJECT_STATE.md", F_ANTES, F_DESPUES)
    sustituir(raiz / "docs/plan/HOJA-DE-RUTA.md", R410_ANTES, R410_DESPUES)
    tam = len((raiz / "PROJECT_STATE.md").read_bytes())
    print(f"PROJECT_STATE.md del clon: {tam} bytes (tope 25.000)")
    return 0 if tam < 25000 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
