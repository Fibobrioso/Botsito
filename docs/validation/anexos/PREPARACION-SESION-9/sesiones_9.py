"""0.2 y 0.3 (c) de trabajo/preparacion-sesion-9: lo que ensenaria la lamina, sesion por sesion, con
la cuenta por mes, y las tomas de antes de las 7 que la spec vigente rechaza.

Que hace. Corre `botsito motor decisiones --meses <meses> --bitacora <dias> --carpeta <carpeta>`
llamando a `botsito.cli.main` con esos mismos argumentos, sobre el codigo del repo tal cual (no
edita ni parchea ningun fichero de src/). Antes, en tiempo de ejecucion y solo en este proceso,
envuelve dos cosas, que solo OBSERVAN:

1. el predicado `la_toma_es_de_la_sesion` (patron de
   `anexos/ACTIVAR-RESPUESTAS-2026-12-02/tomas_previas.py`): llama al original y devuelve SU
   resultado; cuando es NO con `toma_antes_de_la_ventana = no_cuenta`, recalcula de solo lectura si
   la primera M1 que cruza el nivel entre la formacion del pivote y la apertura de la sesion cerro
   antes de `ventana_inicio` (`engine/primitivas.py:338-346`): esa toma es la que A-43 rechaza;
2. `engine.decisiones.resumir`: llama al original y guarda, de la PRIMERA llamada (la base, con la
   bitacora), las operaciones del trader y las parejas, para contar por sesion las del trader sin
   pareja (las laminas de tipo b) y las del bot (las de tipo a, si se llenaron).

La corrida imprime la linea `base:` de `engine/decisiones.py` y la de la base repetida sin
bitacora («igual: si»): si el observador cambiara algo, no daria lo mismo.

Despues lee las bitacoras y, por sesion de los dias pedidos, cuenta: escenarios abiertos, ordenes
colocadas, llenadas, esperas de ADR-0097 (y cuantas se enviaron despues), no envios de ADR-0081, y
las reglas que prohiben abrir (`prohibido abrir_operacion por:`) con cuantos cierres cada una. Imprime
solo dia, sesion, recuentos e ids de reglas: sin precios, R, dinero, lotes ni resultados.

Uso, desde la raiz del repo:
  uv run python docs/validation/anexos/PREPARACION-SESION-9/sesiones_9.py \
      <carpeta en data/> <meses AAAA-MM,...> <dias AAAA-MM-DD,...>
"""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from botsito import cli
from botsito.domain.pivotes_m15 import cruza
from botsito.engine import decisiones, primitivas_broker
from botsito.engine.interprete import Primitivas, Resultado, Tri
from botsito.engine.primitivas import HECHO_SESGO, LADO_DE_LA_LIQUIDEZ, TOMA_PREVIA_NO_CUENTA

MADRID = ZoneInfo("Europe/Madrid")
TOMAS: dict[tuple[str, str, int], tuple[int, str, int]] = {}
BASE: dict[str, object] = {}
original_primitivas = primitivas_broker.primitivas_escritas
original_resumir = decisiones.resumir


def _local(minuto: int) -> datetime:
    return datetime.fromtimestamp(minuto * 60, UTC).astimezone(MADRID)


def envuelta(registro, *a, **k):  # type: ignore[no-untyped-def]
    base = original_primitivas(registro, *a, **k)
    f = base.predicados["la_toma_es_de_la_sesion"]

    def observada(args, momento, estado):  # type: ignore[no-untyped-def]
        r = f(args, momento, estado)
        if not (isinstance(r, Resultado) and r.valor == Tri.NO):
            return r
        if registro.opcion(str(args["antes_de_la_ventana"])) != TOMA_PREVIA_NO_CUENTA:
            return r
        desde, ventana = momento.desde_sesion, momento.desde_ventana
        lado = LADO_DE_LA_LIQUIDEZ.get(str(estado.hechos.get(HECHO_SESGO)))
        if desde is None or ventana is None or lado is None:
            return r
        pivote = momento.datos.liquidez_m15(momento.instante, lado)
        if pivote is None:
            return r
        criterio = registro.opcion(str(args["criterio"]))
        previas = momento.datos.m1_entre(int(pivote.formado_en), desde)
        primera = next((v for v in previas if cruza(v, pivote, criterio)), None)
        if primera is not None and int(primera.fin) <= ventana:
            dia = _local(int(momento.instante)).strftime("%Y-%m-%d")
            clave = (dia, str(momento.sesion), int(pivote.formado_en))
            TOMAS.setdefault(clave, (int(momento.instante), str(pivote.lado), int(primera.fin)))
        return r

    predicados = dict(base.predicados)
    predicados["la_toma_es_de_la_sesion"] = observada
    return Primitivas(predicados, base.acciones, base.acumuladores)


def resumir_observado(nombre, motor, ops_bot, ops_trader, tol):  # type: ignore[no-untyped-def]
    r = original_resumir(nombre, motor, ops_bot, ops_trader, tol)
    if "trader" not in BASE:
        BASE["trader"] = list(ops_trader)
        BASE["bot"] = list(ops_bot)
        BASE["parejas"] = set(r.parejas)
    return r


RE_LINEA = re.compile(r"^DIAGNOSTICO-DECISIONES \| (\S+) (\S+) (\d\d:\d\d) \((\d\d:\d\dZ)\) \| (.*)$")
RE_PROHIBIDO = re.compile(r"^prohibido abrir_operacion por: (.*)$")
RE_GATE = re.compile(r"(RN-\d+) \[dispara\]")


def contar(carpeta: Path, dia: str) -> dict[str, Counter[str]]:
    por: dict[str, Counter[str]] = defaultdict(Counter)
    texto = (carpeta / f"bitacora.DIAGNOSTICO.{dia}.txt").read_text(encoding="utf-8")
    for ln in texto.splitlines():
        m = RE_LINEA.match(ln)
        if not m:
            continue
        ses, cuerpo = m.group(2), m.group(5)
        c = por[ses]
        if cuerpo.startswith("escenario ") and " abierto" in cuerpo:
            c["escenarios"] += 1
        elif re.match(r"^orden o\d+ \(", cuerpo):
            c["colocadas"] += 1
        elif re.match(r"^orden o\d+: colocada -> llenada", cuerpo) or re.match(
            r"^orden o\d+: modificada -> llenada", cuerpo
        ):
            c["llenadas"] += 1
        elif cuerpo.startswith("orden NO enviada") and "lado malo" in cuerpo:
            c["esperas"] += 1
        elif cuerpo.startswith("orden NO enviada"):
            c["no_envios"] += 1
        elif re.match(r"^orden o\d+: enviada tras esperar", cuerpo):
            c["enviadas_tras_esperar"] += 1
        elif "sin orden en este cierre: disparan RN-011, RN-015" == cuerpo.split(": ", 1)[-1] or (
            cuerpo.endswith("sin orden en este cierre: disparan RN-011, RN-015")
        ):
            c["cierres_sin_orden_sin_bloqueo"] += 1
        if p := RE_PROHIBIDO.match(cuerpo):
            for g in RE_GATE.findall(p.group(1)):
                c[f"prohibe {g}"] += 1
    return por


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    carpeta, meses, dias = sys.argv[1], sys.argv[2], sys.argv[3]
    primitivas_broker.primitivas_escritas = envuelta  # type: ignore[assignment]
    decisiones.resumir = resumir_observado  # type: ignore[assignment]
    argv = ["motor", "decisiones", "--carpeta", carpeta, "--meses", meses, "--bitacora", dias]
    print("orden: botsito " + " ".join(argv))
    codigo = cli.main(argv)
    print(f"codigo de motor decisiones: {codigo}")
    if codigo != 0:
        return codigo
    trader = BASE["trader"]
    bot = BASE["bot"]
    parejas = BASE["parejas"]
    con_pareja_t = {t for t, _ in parejas}  # type: ignore[union-attr]
    con_pareja_b = {b for _, b in parejas}  # type: ignore[union-attr]
    print("\n## Por sesion de los dias pedidos (recuentos; sin precios, R ni resultados)")
    print(
        "dia sesion | trader | trader sin pareja (laminas b) | bot (laminas a) | bot con pareja | "
        "escenarios | colocadas | llenadas | esperas (enviadas despues) | no envios | cierres con "
        "RN-011/RN-015 sin orden ni bloqueo | prohiben abrir (cierres)"
    )
    for dia in dias.split(","):
        por = contar(Path(carpeta), dia)
        for ses in ("07-11", "11-15"):
            t = [o for o in trader if o.dia == dia and o.sesion == ses]  # type: ignore[attr-defined]
            b = [o for o in bot if o.dia == dia and o.sesion == ses]  # type: ignore[attr-defined]
            tb = sum(1 for o in t if decisiones.clave_op(o) not in con_pareja_t)
            bp = sum(1 for o in b if decisiones.clave_op(o) in con_pareja_b)
            c = por.get(ses, Counter())
            gates = ", ".join(
                f"{k.removeprefix('prohibe ')} {v}" for k, v in sorted(c.items()) if k.startswith("prohibe")
            )
            print(
                f"{dia} {ses} | {len(t)} | {tb} | {len(b)} | {bp} | {c['escenarios']} | "
                f"{c['colocadas']} | {c['llenadas']} | {c['esperas']} ({c['enviadas_tras_esperar']}) | "
                f"{c['no_envios']} | {c['cierres_sin_orden_sin_bloqueo']} | {gates or 'ninguna'}"
            )
    print("\n## Tomas de antes de las 7 que la spec vigente rechaza (A-43, no_cuenta), en los meses pedidos")
    print("dia | sesion | primer cierre en que RN-004 la mira (Madrid) | lado del pivote | la M1 previa que cruza cierra (Madrid)")
    for (dia, ses, _f), (inst, lado, fin) in sorted(TOMAS.items(), key=lambda kv: kv[1][0]):
        print(
            f"  {dia} | {ses} | {_local(inst).strftime('%H:%M')} | {lado} | "
            f"{_local(fin).strftime('%H:%M')}"
        )
    print(f"total: {len(TOMAS)} tomas en {len({(d, s) for d, s, _ in TOMAS})} sesiones")
    return 0


if __name__ == "__main__":
    sys.exit(main())
