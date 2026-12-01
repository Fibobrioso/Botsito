"""VOZ-ENERO-2024.md, F1: los huecos sin texto de la transcripcion de v23, como dato y sin regla.

Lee SOLO el manifiesto de la transcripcion (`knowledge/corpus/transcripciones/<id>.yaml`: sus
`huecos`, que no llevan texto). No lee la cruda ni ningun texto, ni el audio. Imprime todos los
huecos del manifiesto (los de `hueco_transcripcion_s` o mas, la definicion de «hueco» de esta rama,
fijada antes de mirar) y marca los de 2 minutos o mas, que el encargo pide listar.

    uv run python docs/validation/anexos/VOZ-ENERO-2024/huecos_v23.py \\
        --manifiesto knowledge/corpus/transcripciones/<id>.yaml --salida <fichero>
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

DOS_MINUTOS_MS = 2 * 60 * 1000


def _hms(ms: int) -> str:
    s = ms // 1000
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--manifiesto", required=True)
    p.add_argument("--salida", required=True)
    args = p.parse_args()
    doc = yaml.safe_load(Path(args.manifiesto).read_text(encoding="utf-8"))
    huecos = doc.get("huecos") or []
    largos = [h for h in huecos if h["ms"] >= DOS_MINUTOS_MS]
    lineas = [
        f"# transcripcion: {Path(args.manifiesto).stem}",
        f"# duracion del video: {_hms(int(doc['duracion_video_s'] * 1000))}",
        f"# segmentos: {doc['segmentos']}",
        f"# huecos sin texto de {doc['hueco_transcripcion_s']} s o mas (manifiesto): {len(huecos)};"
        f" suman {_hms(sum(h['ms'] for h in huecos))}",
        f"# de ellos, de 2 min o mas: {len(largos)}; suman {_hms(sum(h['ms'] for h in largos))}",
        "desde\thasta\tduracion\t2 min o mas",
    ]
    for h in huecos:
        marca = "si" if h["ms"] >= DOS_MINUTOS_MS else "no"
        lineas.append(f"{_hms(h['desde_ms'])}\t{_hms(h['hasta_ms'])}\t{_hms(h['ms'])}\t{marca}")
    Path(args.salida).write_text("\n".join(lineas) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lineas[:5]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
