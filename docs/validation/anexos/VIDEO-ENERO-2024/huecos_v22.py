"""VIDEO-ENERO-2024.md, F1: los huecos sin texto de una transcripcion frente a los silencios del
audio, con la regla del encargo (copiada en §1.0 antes de medir).

Lee SOLO el manifiesto de la transcripcion (`knowledge/corpus/transcripciones/<id>.yaml`: sus
`huecos`, que no llevan texto) y la salida de `ffmpeg … -af silencedetect=noise=-50dB:d=30` del
video entero (solo `silence_start` y `silence_end`). No lee la cruda ni ningun texto.

Por cada hueco de 5 minutos o mas: su duracion, los segundos que caen en silencios y la etiqueta
«silencio» (al menos la mitad en silencios) o «voz que el ASR se salto».

    uv run python docs/validation/anexos/VIDEO-ENERO-2024/huecos_v22.py \\
        --manifiesto knowledge/corpus/transcripciones/<id>.yaml --silencios <salida de ffmpeg>
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

MINIMO_MS = 5 * 60 * 1000


def _hms(ms: int) -> str:
    s = ms // 1000
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--manifiesto", required=True)
    p.add_argument("--silencios", required=True)
    args = p.parse_args()
    doc = yaml.safe_load(Path(args.manifiesto).read_text(encoding="utf-8"))
    texto = Path(args.silencios).read_text(encoding="utf-8", errors="replace")
    inicios = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", texto)]
    finales = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", texto)]
    silencios = [(int(a * 1000), int(b * 1000)) for a, b in zip(inicios, finales, strict=False)]
    huecos = doc.get("huecos") or []
    print(f"transcripcion: {Path(args.manifiesto).stem}")
    print(f"duracion del video: {_hms(int(doc['duracion_video_s'] * 1000))}")
    print(f"huecos sin texto de mas de {doc['hueco_transcripcion_s']} s (manifiesto): {len(huecos)}")
    print(f"silencios de 30 s o mas a -50 dB (silencedetect): {len(silencios)}")
    largos = [h for h in huecos if h["ms"] >= MINIMO_MS]
    print(f"huecos de 5 min o mas: {len(largos)}; suman {_hms(sum(h['ms'] for h in largos))}")
    print("desde\thasta\tduracion\ten silencio\tetiqueta")
    for h in largos:
        a, b = h["desde_ms"], h["hasta_ms"]
        dentro = sum(max(0, min(b, y) - max(a, x)) for x, y in silencios)
        etiqueta = "silencio" if dentro * 2 >= h["ms"] else "voz que el ASR se salto"
        print(f"{_hms(a)}\t{_hms(b)}\t{_hms(h['ms'])}\t{_hms(dentro)}\t{etiqueta}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
