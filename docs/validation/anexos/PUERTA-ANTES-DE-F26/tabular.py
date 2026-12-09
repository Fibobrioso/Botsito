"""Tabula la salida de medir_formas.py: por familia, cuantas filas hay con cada combinacion de
(la puerta antes, gastar lanza o no, bytes, la puerta despues). Uso: python tabular.py <salida>"""

import re
import sys
from collections import Counter
from pathlib import Path

FILA = re.compile(
    r"^(?P<fam>\d+) .*?\| puerta antes=(?P<antes>\S+) \| gastar (?P<gastar>no lanza|lanza)"
    r".*?\| bytes (?P<bytes>\S+) \| puerta despues=(?P<despues>\S+)$"
)
cuenta: Counter[tuple[str, ...]] = Counter()
for linea in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    m = FILA.match(linea)
    if m:
        cuenta[(m["fam"], m["antes"], m["gastar"], m["bytes"], m["despues"])] += 1
for clave in sorted(cuenta, key=lambda k: (int(k[0]), k[1:])):
    print(cuenta[clave], " ".join(clave))
print("filas:", sum(cuenta.values()))
