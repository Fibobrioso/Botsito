"""«Para la orden de cierre» de VOZ-ENERO-2024.md: aplica a un CLON DESECHABLE las lineas que se
proponen para el cierre (la F de la Next Action y la Technical Debt de PROJECT_STATE.md; el
`Estado` de R4.10 y de G.8 en la hoja de ruta), para correr despues sobre el clon los tests que
leen esos ficheros, y dice los bytes de PROJECT_STATE.md que quedan.

La raiz del clon va por argumento (regla 2 de CLAUDE.md): el guion nunca escribe en el repositorio
de trabajo. Sale con error si alguna linea de partida no esta tal cual, una sola vez.

    uv run python docs/validation/anexos/VOZ-ENERO-2024/simular_cierre.py --raiz <clon>
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

F_ANTES = (
    "Analytics; grabado del 2 al 29) y con su vídeo registrado sin voz (v22, VIDEO-ENERO-2024.md); "
    "el vídeo de voz (alrededor de una hora, sobre la grabación original) entra por "
    "trabajo/voz-enero-2024; julio"
)
F_DESPUES = (
    "Analytics; libro del 2 al 29) y sus vídeos: v22, sin voz, del 3 al 26 (VIDEO-ENERO-2024.md), y "
    "v23, la voz del trader sobre v22 (VOZ-ENERO-2024.md: «Cuándo vale», sin comprobar); julio"
)
TD_ANTES = (
    "- Copia de seguridad de las crudas y los WAV … falta v18, v19, v20, v21 y v22 (entera en "
    "HISTORIA, Technical Debt ACORTADA)\n"
)
TD_DESPUES = (
    "- Copia de seguridad de las crudas y los WAV … falta v18 a v23 (entera en HISTORIA, Technical "
    "Debt ACORTADA)\n"
    "- kb find devuelve la transcripción de v23, que no es evidencia (fuentes.yaml, v23).\n"
)
R410_ANTES = (
    "(ADR-0100 §2, recuadro del 2026-11-30); julio de 2024 se graba con voz en directo."
)
R410_DESPUES = (
    "(ADR-0100 §2, recuadro del 2026-11-30); julio de 2024 se graba con voz en directo. Con v23 "
    "(`trabajo/voz-enero-2024`, VOZ-ENERO-2024.md): v22 va del 3 al 26 de enero, hasta las 11:57; "
    "de las 93 filas del libro, 26 aparecen, 8 fallan y 59 quedan sin comprobar. «Cuándo vale» de "
    "enero, no comprobado: Aleks pide al trader la grabación del 2, de la tarde del 26 y del 29 si "
    "existe, un segundo vídeo de voz sobre lo que v23 no comenta, la configuración de la sesión y "
    "qué marca el aspa; la lectura definitiva, en la rama de julio, antes de §3."
)
G8_ANTES = (
    "la carpeta vieja sigue en C: hasta que Aleks apruebe borrarla, después de la copia en Drive."
)
G8_DESPUES = (
    "la carpeta vieja está en `D:\\corpus_viejo` desde el 2026-11-30 (la movió Aleks) y borrarla "
    "espera a la copia en Drive."
)


def _cambiar(ruta: Path, antes: str, despues: str) -> None:
    texto = ruta.read_text(encoding="utf-8")
    if texto.count(antes) != 1:
        sys.exit(f"{ruta.name}: la linea de partida aparece {texto.count(antes)} veces: {antes[:60]}")
    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8", newline="\n")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True)
    raiz = Path(p.parse_args().raiz).resolve()
    if (Path.cwd().resolve() == raiz) or not (raiz / ".git").exists():
        sys.exit("la raiz tiene que ser un clon desechable, no el repositorio de trabajo")
    ps = raiz / "PROJECT_STATE.md"
    hoja = raiz / "docs" / "plan" / "HOJA-DE-RUTA.md"
    _cambiar(ps, F_ANTES, F_DESPUES)
    _cambiar(ps, TD_ANTES, TD_DESPUES)
    _cambiar(hoja, R410_ANTES, R410_DESPUES)
    _cambiar(hoja, G8_ANTES, G8_DESPUES)
    print(f"PROJECT_STATE.md: {len(ps.read_bytes())} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
