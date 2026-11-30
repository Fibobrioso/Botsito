"""«Para la orden de cierre» de VIDEO-ENERO-2024.md: aplica a un CLON DESECHABLE las lineas que se
proponen para el cierre (la F de la Next Action y la Technical Debt de PROJECT_STATE.md; el
`Estado` de R4.10 y de G.8 en la hoja de ruta), para correr despues sobre el clon TODOS los tests
que leen esos ficheros.

La raiz del clon va por argumento (regla 2 de CLAUDE.md): el guion nunca escribe en el repositorio
de trabajo. Sale con error si alguna linea de partida no esta tal cual, una sola vez.

    uv run python docs/validation/anexos/VIDEO-ENERO-2024/simular_cierre.py --raiz <clon>
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

F_ANTES = (
    "enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md: libro en Europe/Madrid, pestaña "
    "Analytics; grabado del 2 al 29), julio de 2024 pendiente, y §3 y §4, en la rama de julio con "
    "los dos meses."
)
F_DESPUES = (
    "enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md: libro en Europe/Madrid, pestaña "
    "Analytics; grabado del 2 al 29) y con su vídeo registrado sin voz (v22, VIDEO-ENERO-2024.md); "
    "el vídeo de voz (alrededor de una hora, sobre la grabación original) entra por "
    "trabajo/voz-enero-2024; julio de 2024 pendiente, con voz en directo, y §3 y §4, en la rama de "
    "julio con los dos meses."
)
TD_ANTES = (
    "- Copia de seguridad de las crudas y los WAV … falta v18, v19, v20 y v21 (entera en HISTORIA, "
    "Technical Debt ACORTADA)\n"
)
TD_DESPUES = (
    "- Copia de seguridad de las crudas y los WAV … falta v18, v19, v20, v21 y v22 (entera en "
    "HISTORIA, Technical Debt ACORTADA)\n"
    "- La transcripción de v22 es texto del ASR sobre música; kb find y transcript show la "
    "devuelven; no se cita ni localiza (fuentes.yaml, v22).\n"
)
R410_ANTES = (
    "y la rama del vídeo de enero y la de julio excluyen las siete capturas de Analytics que mandó "
    "el trader."
)
R410_DESPUES = (
    "y la rama del vídeo de enero y la de julio excluyen las siete capturas de Analytics que mandó "
    "el trader. El vídeo de enero (v22) está registrado sin voz (`trabajo/video-enero-2024`, "
    "VIDEO-ENERO-2024.md); los días, las operaciones y las condiciones de enero se comprueban con "
    "el vídeo de voz del trader, de alrededor de una hora sobre la grabación original, que entra "
    "por `trabajo/voz-enero-2024` (ADR-0100 §2, recuadro del 2026-11-30); julio de 2024 se graba "
    "con voz en directo."
)
G8_ANTES = "- **Quién:** el código, hecho (F39i); falta el traslado de Aleks.\n"
G8_DESPUES = "- **Quién:** el código, hecho (F39i); el traslado, Aleks (2026-11-29).\n"
G8_HECHO_ANTES = (
    "y Aleks repite el traslado con la guardia simulada denegando las cuatro.\n"
)
G8_HECHO_DESPUES = (
    "y Aleks repite el traslado con la guardia simulada denegando las cuatro.\n"
    "- **Estado:** HECHA (`stable/F39i-guardia-enlaces` y el traslado del 2026-11-29: "
    "docs/validation/anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md, C4, las cuatro "
    "denegadas). `Bot v3\\corpus` es una unión a `D:\\BotsitoCorpus\\corpus`; la carpeta vieja "
    "sigue en C: hasta que Aleks apruebe borrarla, después de la copia en Drive.\n"
)


def sustituir(ruta: Path, antes: str, despues: str) -> None:
    texto = ruta.read_bytes().decode("utf-8")
    if texto.count(antes) != 1:
        raise SystemExit(f"ERROR: {ruta.name}: la linea de partida sale {texto.count(antes)} veces")
    ruta.write_bytes(texto.replace(antes, despues).encode("utf-8"))


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True, help="raiz del clon desechable")
    raiz = Path(p.parse_args(argv).raiz).resolve()
    estado = raiz / "PROJECT_STATE.md"
    hoja = raiz / "docs/plan/HOJA-DE-RUTA.md"
    sustituir(estado, F_ANTES, F_DESPUES)
    sustituir(estado, TD_ANTES, TD_DESPUES)
    sustituir(hoja, R410_ANTES, R410_DESPUES)
    sustituir(hoja, G8_ANTES, G8_DESPUES)
    sustituir(hoja, G8_HECHO_ANTES, G8_HECHO_DESPUES)
    tam = len(estado.read_bytes())
    print(f"PROJECT_STATE.md del clon: {tam} bytes (tope 25.000)")
    return 0 if tam < 25000 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
