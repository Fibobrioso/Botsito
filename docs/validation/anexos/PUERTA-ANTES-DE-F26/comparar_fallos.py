"""Comparacion contra main de trabajo/puerta-antes-de-f26: los tests nuevos son exactamente los que
fallan en el clon de main con el test de la rama, y por que falla cada funcion.

Entradas (rutas por argumento): la coleccion de test_puerta_holdout.py en main y en la rama
(`pytest --co -q`), y el log de la ejecucion en el clon de main con el test de la rama (`-rf`).
Uso: python comparar_fallos.py <ids-main> <ids-rama> <log-main-con-tests-rama> [<salida>]
Con <salida>, escribe ademas lo impreso en ese fichero, con LF."""

import builtins
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Nada de lo que imprime lleva una fecha: el tramo del repo real de este fichero de tests nombra
# un caso real, y su dia no se escribe. Cada fecha sale como <fecha>.
_FECHA = re.compile(r"20\d{2}-\d{2}-\d{2}")
# Y los ids sinteticos de los tests no salen como `fb-`/`ev-`: `knowledge validate` lee como cita
# cualquier cadena con esa forma en docs/ (la misma regla que en la fase 0).
_ID = re.compile(r"\b(fb|ev)-")
_SALIDA: list[str] = []


def print(*partes: object) -> None:  # noqa: A001 - sustituye a print a proposito
    linea = " ".join(_ID.sub(r"\1_sintetico-", _FECHA.sub("<fecha>", str(p))) for p in partes)
    builtins.print(linea)
    _SALIDA.append(linea)


def ids(ruta: str) -> set[str]:
    return {
        x.strip()
        for x in Path(ruta).read_text(encoding="utf-8", errors="replace").splitlines()
        if x.startswith("tests/") and "::" in x
    }


en_main, en_rama = ids(sys.argv[1]), ids(sys.argv[2])
nuevos = en_rama - en_main
quitados = en_main - en_rama
FALLO = re.compile(r"^FAILED (tests/\S+?::.+?)(?: - (.*))?$")
fallan: dict[str, str] = {}
otras: Counter[str] = Counter()
for linea in Path(sys.argv[3]).read_text(encoding="utf-8", errors="replace").splitlines():
    m = FALLO.match(linea)
    if m:
        fallan[m.group(1)] = m.group(2) or "(sin mensaje)"
    elif linea.startswith(("ERROR ", "FAILED ")):
        otras[linea[:60]] += 1
print("tests en main:", len(en_main), "| en la rama:", len(en_rama))
print("nuevos:", len(nuevos), "| quitados:", len(quitados))
print("fallan en el clon de main con el test de la rama:", len(fallan))
print("nuevos que NO fallan en main:", sorted(nuevos - set(fallan)))
print("fallan y NO son nuevos:", sorted(set(fallan) - nuevos))
print("otras lineas FAILED/ERROR sin mensaje:", sum(otras.values()))
# El motivo: la primera linea `E ` del traceback de cada test (cabecera `____ nombre ____`).
CABECERA = re.compile(r"^_+ (test_\S.*?) _+$")
motivo: dict[str, str] = {}
actual: str | None = None
for linea in Path(sys.argv[3]).read_text(encoding="utf-8", errors="replace").splitlines():
    m = CABECERA.match(linea)
    if m:
        actual = m.group(1)
    elif actual and linea.startswith("E ") and actual not in motivo:
        motivo[actual] = linea[1:].strip()
print("tracebacks con motivo:", len(motivo))
por_funcion: dict[str, Counter[str]] = defaultdict(Counter)
for tid in fallan:
    nombre = tid.split("::", 1)[1]
    funcion = nombre.split("[", 1)[0]
    por_funcion[funcion][motivo.get(nombre, "(sin traceback)")[:100]] += 1
print()
for funcion in sorted(por_funcion):
    total = sum(por_funcion[funcion].values())
    print(f"{funcion} ({total}):")
    for msg, n in por_funcion[funcion].most_common():
        print(f"  {n} x {msg}")

if len(sys.argv) > 4:
    Path(sys.argv[4]).write_text("\n".join(_SALIDA) + "\n", encoding="utf-8", newline="\n")
