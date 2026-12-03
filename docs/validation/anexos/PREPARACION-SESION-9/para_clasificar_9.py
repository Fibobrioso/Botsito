"""La lista para clasificar, SIN R, de trabajo/preparacion-sesion-9 (respuesta del consultor a la
PARADA final, punto 5; la herencia de la PARADA final de RECORRIDA-3, punto 0).

Lee SOLO salidas ya escritas (ninguna vela, ningun tick, ningun caso):
- la corrida del punto 3 de la respuesta: `motor arnes --simular --diagnostico-cuenta-diaria`
  (`diaria.DIAGNOSTICO.cuenta=diaria.txt` de esta carpeta), clasificada con `patrones.py` de
  `anexos/RECORRIDA-CONSTRUCCION-2/` (cargado por su ruta, sin copiarlo: las mismas reglas literales
  del consultor, T0 y P1 a P7, y la marca «posible M»);
- las bitacoras de `motor decisiones` con la CUENTA POR MES y la spec 19.1.6
  (`data/preparacion-sesion-9/decisiones/bitacora.DIAGNOSTICO.<dia>.txt`, de 0.2 de esta rama), que
  solo existen para los dias pedidos alli: julio del 1 al 17 y seis dias de abril y enero.

Por fila: dia, sesion, lado, instante (UTC), la clase P de la diaria (con su detalle si no lleva
cifras) y, donde haya bitacora, las reglas que prohiben abrir en la sesion en ese instante con la
cuenta por mes (la ultima linea «prohibido abrir_operacion por:» o «deja de estar prohibido» de la
sesion anterior o igual a ese minuto) y las que bloquean la colocacion en ese mismo cierre. Si entre
ellas esta RN-032 o RN-036 (los frenos de la cuenta), la fila se marca «FRENADA POR LA CUENTA POR
MES». Sin bitacora, «sin bitacora».

NO imprime precios, entradas, R, PnL, lotes ni resultados de operaciones: ni la columna de entrada
de la salida ni el detalle con cifras de `patrones.py` (las distancias en puntos).

Uso (desde la raiz):
    uv run python docs/validation/anexos/PREPARACION-SESION-9/para_clasificar_9.py

Las rutas son LITERALES (la salida, la carpeta y los 20 dias con bitacora de 0.2): la guardia de
Claude Code nego la primera version, que recorria con `glob` una carpeta llegada por argumento («el
codigo nombra la carpeta ., que contiene material protegido, y no se puede decidir que abrira
dentro»), y su mensaje pide rutas literales; es la salida que el consultor dio por valida para
`compuerta_9.py` (respuesta a la PARADA final, punto 7).
"""

from __future__ import annotations

import importlib.util
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

# por ruta LITERAL (la guardia de Claude Code niega cargar un modulo por una ruta calculada)
_spec = importlib.util.spec_from_file_location(
    "patrones_rc2", "docs/validation/anexos/RECORRIDA-CONSTRUCCION-2/patrones.py"
)
assert _spec is not None and _spec.loader is not None
patrones = importlib.util.module_from_spec(_spec)
sys.modules["patrones_rc2"] = patrones
_spec.loader.exec_module(patrones)

LINEA = re.compile(r"^DIAGNOSTICO-DECISIONES \| (\S+) (\S+) \d\d:\d\d \((\d\d):(\d\d)Z\) \| (.*)$")
PROHIBIDO = re.compile(r"^prohibido abrir_operacion por: (.*)$")
DEJA = "deja de estar prohibido abrir_operacion"
BLOQUEO = re.compile(r"^RN-\d+ no ejecuta accion:colocar_orden_limite \([^)]*\): la prohiben (.*)$")
GATE = re.compile(r"(RN-\d+) \[(dispara|desconocido)\]")
FRENOS = ("RN-032", "RN-036")
CIFRA = re.compile(r"\d")
SALIDA = Path("docs/validation/anexos/PREPARACION-SESION-9/diaria.DIAGNOSTICO.cuenta=diaria.txt")
CARPETA = Path("data/preparacion-sesion-9/decisiones")
# los dias con bitacora de 0.2 (sesiones-9.txt, la orden de la corrida), en literal
DIAS_CON_BITACORA = (
    "2026-07-01", "2026-07-02", "2026-07-03", "2026-07-06", "2026-07-07", "2026-07-08", "2026-07-09",
    "2026-07-10", "2026-07-13", "2026-07-14", "2026-07-15", "2026-07-16", "2026-07-17", "2026-04-13",
    "2026-04-15", "2026-04-24", "2026-04-27", "2026-01-19", "2026-01-21", "2026-01-22",
)  # fmt: skip


def leer_bitacoras(carpeta: Path) -> dict[tuple[str, str], list[tuple[int, str, tuple[str, ...]]]]:
    """(dia, sesion) -> [(minuto UTC del cierre, tipo, gates)], en orden; tipo: «prohibe», «deja»
    o «bloquea». Los minutos son del dia (hh*60+mm), en UTC (la hora «Z» de la bitacora)."""
    por: dict[tuple[str, str], list[tuple[int, str, tuple[str, ...]]]] = defaultdict(list)
    for dia in DIAS_CON_BITACORA:
        ruta = carpeta / f"bitacora.DIAGNOSTICO.{dia}.txt"
        for ln in ruta.read_text(encoding="utf-8").splitlines():
            m = LINEA.match(ln)
            if not m:
                continue
            dia, sesion, hh, mm, cuerpo = m.groups()
            minuto = int(hh) * 60 + int(mm)
            if p := PROHIBIDO.match(cuerpo):
                por[(dia, sesion)].append((minuto, "prohibe", tuple(GATE.findall(p.group(1)))))
            elif cuerpo.startswith(DEJA):
                por[(dia, sesion)].append((minuto, "deja", ()))
            elif b := BLOQUEO.match(cuerpo):
                por[(dia, sesion)].append((minuto, "bloquea", tuple(GATE.findall(b.group(1)))))
    return por


def dias_con_bitacora(carpeta: Path) -> set[str]:
    return {d for d in DIAS_CON_BITACORA if (carpeta / f"bitacora.DIAGNOSTICO.{d}.txt").exists()}


def reglas_en(eventos: list[tuple[int, str, tuple[str, ...]]], minuto: int) -> tuple[list[str], list[str]]:
    """Las que prohiben abrir en `minuto` (el estado tras el ultimo cambio <= minuto) y las que
    bloquean la colocacion en ese mismo cierre."""
    activas: tuple[tuple[str, str], ...] = ()
    bloquean: set[str] = set()
    for m, tipo, gates in eventos:
        if m > minuto:
            break
        if tipo == "prohibe":
            activas = gates  # type: ignore[assignment]
        elif tipo == "deja":
            activas = ()
        elif tipo == "bloquea" and m == minuto:
            bloquean |= {f"{g} [{t}]" for g, t in gates}
    return [f"{g} [{t}]" for g, t in activas], sorted(bloquean)


def main(salida: Path, carpeta: Path) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # type: ignore[union-attr]
    filas, sesgo = patrones.leer(salida)
    clasificadas = patrones.clasificar(filas, sesgo)
    eventos = leer_bitacoras(carpeta)
    con_bitacora = dias_con_bitacora(carpeta)
    print(f"# Para clasificar, sin R (trabajo/preparacion-sesion-9). Salida: {salida.name}; "
          f"bitacoras (cuenta por mes, spec 19.1.6): {len(con_bitacora)} dias")  # fmt: skip
    print(f"# {len(filas)} filas, {len(sesgo)} sesiones con rn003")
    print()
    print("## Por fila")
    print("dia | sesion | quien | lado | instante UTC | clase (diaria) | hora perdida | "
          "con la cuenta por mes: prohiben abrir en ese instante | bloquean la colocacion en ese "
          "cierre | marca")  # fmt: skip
    por_mes: dict[str, Counter[str]] = defaultdict(Counter)
    frenadas: Counter[str] = Counter()
    for patron, detalle, marca, fila in clasificadas:
        quien, dia, sesion, lado, instante, _entrada, _resultado = fila.split(" | ", 6)
        t = datetime.fromisoformat(instante)
        minuto = t.hour * 60 + t.minute
        clase = patron + (f" [{detalle}]" if detalle and not CIFRA.search(detalle) else "")
        if dia in con_bitacora:
            prohiben, bloquean = reglas_en(eventos.get((dia, sesion), []), minuto)
            frena = any(g.split(" ")[0] in FRENOS for g in prohiben + bloquean)
            texto_marca = "FRENADA POR LA CUENTA POR MES" if frena else "-"
            prohiben_t = ", ".join(prohiben) or "ninguna"
            bloquean_t = ", ".join(bloquean) or "ninguna"
            if frena:
                frenadas[dia[:7]] += 1
        else:
            prohiben_t = bloquean_t = "sin bitacora"
            texto_marca = "sin bitacora"
        print(f"{dia} | {sesion} | {quien} | {lado} | {t.strftime('%H:%M:%S')} | {clase} | "
              f"{'si' if marca else 'no'} | {prohiben_t} | {bloquean_t} | {texto_marca}")  # fmt: skip
        por_mes[dia[:7]][patron] += 1
        por_mes["total"][patron] += 1
    print()
    print("## Recuento por mes (clases de la diaria) y filas frenadas por la cuenta por mes")
    clases = sorted({p for c in por_mes.values() for p in c})
    print("mes | " + " | ".join(clases) + " | frenadas por la cuenta por mes (dias con bitacora)")
    for mes in [m for m in sorted(por_mes) if m != "total"] + ["total"]:
        n_fr = sum(frenadas.values()) if mes == "total" else frenadas[mes]
        print(f"{mes} | " + " | ".join(str(por_mes[mes][p]) for p in clases) + f" | {n_fr}")
    return 0


if __name__ == "__main__":
    sys.exit(main(SALIDA, CARPETA))
