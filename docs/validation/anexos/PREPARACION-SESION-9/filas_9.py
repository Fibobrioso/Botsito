"""0.4 de trabajo/preparacion-sesion-9: las filas de la linea base vigente que puede mover cada
candidata que tiene sesiones propias, contadas por patron y por sesion, sin precios ni R.

Lee SOLO salidas commiteadas o de esta rama:
- `anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt` (la corrida 1 de RECORRIDA-3, la
  linea base vigente, con una cuenta por mes y la spec ANTERIOR a A-43 = no_cuenta: con
  `toma_antes_de_la_ventana = cuenta`);
- `anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt`, seccion «### Esperas» (ADR-0097);
- `anexos/PREPARACION-SESION-9/sesiones-9.txt`, seccion de las tomas de antes de las 7 que la spec
  vigente rechaza (A-43).

Imprime, para A-43 (las sesiones con una toma previa) y para A-59 (las sesiones con una espera):
por sesion, cuantas filas de cada patron hay en ella (bot y trader), y el total en julio y en toda
la construccion. Son las filas QUE PUEDEN cambiar, no las que cambian: lo que cambia solo lo dice
una corrida con el cambio. Uso (desde la raiz del repo):
    uv run python docs/validation/anexos/PREPARACION-SESION-9/filas_9.py
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

PATRONES = Path("docs/validation/anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt")
CUENTA = Path("docs/validation/anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt")
SESIONES = Path("docs/validation/anexos/PREPARACION-SESION-9/sesiones-9.txt")
FILA = re.compile(r"^(P\d|T0) [^:\[]*(?:\[[^\]]*\])*[^:]*: (bot|trader) \| (\d{4}-\d{2}-\d{2}) \| (\S+) \|")


def filas() -> dict[tuple[str, str], Counter[str]]:
    por: dict[tuple[str, str], Counter[str]] = {}
    for ln in PATRONES.read_text(encoding="utf-8").splitlines():
        m = FILA.match(ln)
        if m:
            por.setdefault((m.group(3), m.group(4)), Counter())[f"{m.group(1)} {m.group(2)}"] += 1
    return por


def tomas() -> list[tuple[str, str]]:
    salida, dentro = [], False
    for ln in SESIONES.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## Tomas de antes de las 7"):
            dentro = True
            continue
        m = re.match(r"^\s+(\d{4}-\d{2}-\d{2}) \| (\S+) \|", ln)
        if dentro and m:
            salida.append((m.group(1), m.group(2)))
    return salida


def esperas() -> list[tuple[str, str]]:
    salida, dentro = [], False
    for ln in CUENTA.read_text(encoding="utf-8").splitlines():
        if ln.startswith("### Esperas"):
            dentro = True
            continue
        if dentro and ln.startswith("esperas:"):
            break
        m = re.match(r"^(\d{4}-\d{2}-\d{2}) \| (\S+) \|", ln)
        if dentro and m:
            salida.append((m.group(1), m.group(2)))
    return salida


def informe(nombre: str, sesiones: list[tuple[str, str]], por: dict) -> None:
    unicas = sorted(set(sesiones))
    print(f"\n## {nombre}: {len(sesiones)} en {len(unicas)} sesiones")
    julio, total = Counter(), Counter()
    for s in unicas:
        c = por.get(s, Counter())
        total.update(c)
        if s[0].startswith("2026-07"):
            julio.update(c)
        detalle = ", ".join(f"{k} {v}" for k, v in sorted(c.items())) or "ninguna fila"
        print(f"{s[0]} {s[1]} | {sum(c.values())} filas | {detalle}")
    for etiqueta, c in (("julio", julio), ("toda la construccion", total)):
        detalle = ", ".join(f"{k} {v}" for k, v in sorted(c.items())) or "ninguna"
        print(f"total en {etiqueta}: {sum(c.values())} filas ({detalle})")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    por = filas()
    print(f"filas leidas de patrones-cuenta-por-mes.txt: {sum(sum(c.values()) for c in por.values())}")
    informe("A-43: sesiones con una toma de antes de las 7 (spec vigente, sesiones-9.txt)", tomas(), por)
    informe("A-59: sesiones con una espera de ADR-0097 (cuenta-por-mes.txt de RECORRIDA-3)", esperas(), por)
    return 0


if __name__ == "__main__":
    sys.exit(main())
