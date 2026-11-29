"""Diagnostico de la PARADA (c) de ENTRADA-ENERO-2024.md: la estructura del cuaderno del libro de
ENERO de 2024, autorizado SOLO para este libro (sha 3e7c874f...62dc) por la respuesta del consultor
del 2026-11-29 (2.a), punto 1: enero de 2024 no tiene ningun dia reservado, y la restriccion de
ADR-0037 §5 de no enumerar es contra un fichero que contenga dias reservados.

Lee del zip SOLO dos miembros, `[Content_Types].xml` y `xl/workbook.xml`, y de
`xl/worksheets/sheet1.xml` solo si existe (sin leerlo). Imprime:
- el espacio de nombres raiz de `xl/workbook.xml`, y si es el que reconoce el lector (`_NS` de
  `src/botsito/corpus/libro.py`, SpreadsheetML transicional) o el de SpreadsheetML estricto;
- el numero de elementos `sheet` (en cualquier espacio de nombres) y, de cada uno, su atributo
  `name` con `repr()`, para que se vean espacios y mayusculas;
- si existe `xl/worksheets/sheet1.xml` (si o no);
- el `ContentType` que `[Content_Types].xml` da al cuaderno, tal cual.
No abre `xl/worksheets/`, ni `sharedStrings.xml`, ni ningun otro miembro, ni imprime ninguna
celda. Si el sha256 del fichero no es el de este libro, sale sin leer.

Solo biblioteca estandar. La raiz y la salida, por argumento (regla 2 de CLAUDE.md):

    uv run python docs/validation/anexos/ENTRADA-ENERO-2024/estructura_enero_2024.py \\
        --raiz . --salida <fichero>
"""

from __future__ import annotations

import argparse
import hashlib
import io
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

# La ruta LITERAL y entera del libro, y su sha: el diagnostico vale solo para este fichero.
LIBRO = "corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"  # noqa: E501
SHA256 = "3e7c874f8a731a442cc4dac2506131aabf416a98aabdaa0b8f4dccc46c2762dc"
# Los dos espacios de nombres de SpreadsheetML (ECMA-376 / ISO 29500): el transicional es el `_NS`
# del lector; el estricto, el de los xlsx «Strict Open XML».
NS_TRANSICIONAL = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_ESTRICTO = "http://purl.oclc.org/ooxml/spreadsheetml/main"
CUADERNO = "xl/workbook.xml"
TIPOS = "[Content_Types].xml"
HOJA_1 = "xl/worksheets/sheet1.xml"


def _ns_y_local(etiqueta: str) -> tuple[str, str]:
    if etiqueta.startswith("{"):
        ns, local = etiqueta[1:].split("}", 1)
        return ns, local
    return "", etiqueta


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True, help="raiz del repositorio")
    p.add_argument("--salida", required=True, help="fichero donde se escribe la salida")
    args = p.parse_args(argv)
    libro = Path(args.raiz).resolve() / LIBRO
    contenido = libro.read_bytes()
    sha = hashlib.sha256(contenido).hexdigest()
    if sha != SHA256:
        raise SystemExit(
            f"ERROR: el sha256 no es el del libro autorizado ({sha[:12]}...): no se lee"
        )
    salida = [f"LIBRO: {sha[:12]}... (el autorizado)"]
    with zipfile.ZipFile(io.BytesIO(contenido)) as z:
        try:
            z.getinfo(HOJA_1)
            hay_hoja_1 = "si"
        except KeyError:
            hay_hoja_1 = "no"
        cuaderno = ElementTree.fromstring(z.read(CUADERNO))
        tipos = ElementTree.fromstring(z.read(TIPOS))
    ns_raiz, local_raiz = _ns_y_local(cuaderno.tag)
    if ns_raiz == NS_TRANSICIONAL:
        cual = "el transicional, el que reconoce el lector (_NS)"
    elif ns_raiz == NS_ESTRICTO:
        cual = "el ESTRICTO (Strict Open XML), que el lector no reconoce"
    else:
        cual = "ni el transicional ni el estricto"
    salida.append(
        f"{CUADERNO}: elemento raiz {local_raiz!r}; espacio de nombres {ns_raiz!r}: {cual}"
    )
    hojas = [h for h in cuaderno.iter() if _ns_y_local(h.tag)[1] == "sheet"]
    salida.append(f"elementos `sheet`: {len(hojas)}")
    for i, h in enumerate(hojas, start=1):
        ns_h = _ns_y_local(h.tag)[0]
        salida.append(f"  sheet {i}: name={h.get('name')!r} (espacio de nombres {ns_h!r})")
    salida.append(f"existe {HOJA_1}: {hay_hoja_1}")
    tipo = next(
        (
            o.get("ContentType")
            for o in tipos.iter()
            if _ns_y_local(o.tag)[1] == "Override" and o.get("PartName") == "/" + CUADERNO
        ),
        None,
    )
    salida.append(f"ContentType del cuaderno ({TIPOS}, PartName /{CUADERNO}): {tipo!r}")
    texto = "\n".join(salida) + "\n"
    print(texto, end="")
    Path(args.salida).write_text(texto, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
