"""Las filas declaradas de A-43 (trabajo/activar-respuestas-2026-12-02; respuesta del consultor a la
PARADA 1b, punto 1, y su añadido de las 11:10): las ORDENES del bot cuyo escenario nace de una
liquidez de M15 que solo vale con `toma_antes_de_la_ventana = cuenta`, en la corrida base de julio.

Que hace. Corre `botsito motor decisiones --meses 2026-07 --bitacora <dias> --carpeta <carpeta>`
llamando a `botsito.cli.main` con esos mismos argumentos, sobre el codigo del repo tal cual (no
edita ni parchea ningun fichero de src/). Antes, en tiempo de ejecucion y solo en este proceso,
sustituye `botsito.engine.primitivas_broker.primitivas_escritas` por una envoltura que devuelve las
MISMAS primitivas salvo el predicado `la_toma_es_de_la_sesion`, que queda envuelto: llama al
original, devuelve SU resultado sin cambiarlo y, cuando es SI con el valor `cuenta`, recalcula de
solo lectura (`liquidez_m15` y `m1_entre` de los datos del dia, `cruza` de domain) si la primera M1
que cruza el nivel entre la formacion del pivote y la apertura de la sesion cerro antes de
`ventana_inicio` (`engine/primitivas.py:338-346`): esa toma solo vale con `cuenta`.

Por que da lo mismo que `motor decisiones`: la envoltura no cambia ningun resultado ni ningun
estado (solo lee los datos del Momento, que son de solo lectura, y anota en un diccionario propio),
asi que el motor decide lo mismo; la corrida imprime la linea `base:` de `engine/decisiones.py`,
que tiene que ser la del control de D0 (10 parejas y 20 operaciones de mas en julio).

Despues lee las bitacoras que escribio esa corrida y, para cada toma anotada, el escenario que se
abre con ella en esa sesion, las zonas ligadas a ese escenario y las ordenes colocadas en esas
zonas. Imprime solo dia, sesion, hora y direccion (y si la orden se lleno y a que hora), sin precios,
R, dinero ni resultados.

Uso, desde la raiz del repo:
  uv run python docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/tomas_previas.py \
      data/activar-respuestas-2026-12-02/decisiones-base <dias AAAA-MM-DD separados por comas>
"""

from __future__ import annotations

import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from botsito import cli
from botsito.domain.pivotes_m15 import cruza
from botsito.engine import primitivas_broker
from botsito.engine.interprete import Primitivas, Resultado, Tri
from botsito.engine.primitivas import HECHO_SESGO, LADO_DE_LA_LIQUIDEZ, TOMA_PREVIA_CUENTA

MADRID = ZoneInfo("Europe/Madrid")
ANOTADAS: dict[tuple[str, str, int], tuple[int, str, int]] = {}
original = primitivas_broker.primitivas_escritas


def _local(minuto: int) -> datetime:
    return datetime.fromtimestamp(minuto * 60, UTC).astimezone(MADRID)


def envuelta(registro, *a, **k):  # type: ignore[no-untyped-def]
    base = original(registro, *a, **k)
    f = base.predicados["la_toma_es_de_la_sesion"]

    def observada(args, momento, estado):  # type: ignore[no-untyped-def]
        r = f(args, momento, estado)
        if not (isinstance(r, Resultado) and r.valor == Tri.SI):
            return r
        if registro.opcion(str(args["antes_de_la_ventana"])) != TOMA_PREVIA_CUENTA:
            return r
        desde, ventana = momento.desde_sesion, momento.desde_ventana
        lado = LADO_DE_LA_LIQUIDEZ.get(str(estado.hechos.get(HECHO_SESGO)))
        if desde is None or ventana is None or lado is None:
            return r
        pivote = momento.datos.liquidez_m15(momento.instante, lado)
        criterio = registro.opcion(str(args["criterio"]))
        previas = momento.datos.m1_entre(int(pivote.formado_en), desde)
        primera = next((v for v in previas if cruza(v, pivote, criterio)), None)
        if primera is not None and int(primera.fin) <= ventana:
            dia = _local(int(momento.instante)).strftime("%Y-%m-%d")
            clave = (dia, str(momento.sesion), int(pivote.formado_en))
            ANOTADAS.setdefault(clave, (int(momento.instante), str(pivote.lado), int(primera.fin)))
        return r

    predicados = dict(base.predicados)
    predicados["la_toma_es_de_la_sesion"] = observada
    return Primitivas(predicados, base.acciones, base.acumuladores)


RE_LINEA = re.compile(r"^DIAGNOSTICO-DECISIONES \| (\S+) (\S+) (\d\d:\d\d) \((\d\d:\d\dZ)\) \| (.*)$")
RE_ESCENARIO = re.compile(r"^escenario (\d+) abierto, con la toma de (\d\d:\d\d)")
RE_ZONA = re.compile(r"^zona:(\d+) \((compra|venta)\) ligada en la sesion (\S+), escenario (\d+):")
RE_ORDEN = re.compile(r"^orden (o\d+) \((\w+), (compra|venta)\) en zona:(\d+):")
RE_LLENADA = re.compile(r"^orden (o\d+): colocada -> llenada a las (\d\d:\d\d:\d\d) \((\S+)\)")


def ordenes_de(carpeta: Path, dia: str, sesion: str, hora_toma: str) -> tuple[str | None, list[str]]:
    """El escenario de la sesion abierto con la toma de `hora_toma` y sus ordenes."""
    texto = (carpeta / f"bitacora.DIAGNOSTICO.{dia}.txt").read_text(encoding="utf-8")
    escenario, zonas, ordenes, llenadas = None, set(), [], {}
    for ln in texto.splitlines():
        m = RE_LINEA.match(ln)
        if not m or m.group(2) != sesion:
            continue
        hora, hora_z, cuerpo = m.group(3), m.group(4), m.group(5)
        if (e := RE_ESCENARIO.match(cuerpo)) and e.group(2) == hora_toma and escenario is None:
            escenario = e.group(1)
        elif (z := RE_ZONA.match(cuerpo)) and escenario is not None and z.group(4) == escenario:
            zonas.add(z.group(1))
        elif (o := RE_ORDEN.match(cuerpo)) and o.group(4) in zonas:
            ordenes.append((o.group(1), hora, hora_z, o.group(2), o.group(3)))
        elif ll := RE_LLENADA.match(cuerpo):
            llenadas[ll.group(1)] = f"{ll.group(2)} ({ll.group(3)})"
    filas = [
        f"  {dia} | {sesion} | {hora} ({hz}) | {lado} | {oid} ({tipo}), "
        + (f"llenada a las {llenadas[oid]}" if oid in llenadas else "sin llenar")
        for oid, hora, hz, tipo, lado in ordenes
    ]
    return escenario, filas


def main() -> int:
    carpeta, dias = sys.argv[1], sys.argv[2]
    primitivas_broker.primitivas_escritas = envuelta  # type: ignore[assignment]
    argv = ["motor", "decisiones", "--carpeta", carpeta, "--meses", "2026-07", "--bitacora", dias]
    print("orden: botsito " + " ".join(argv))
    codigo = cli.main(argv)
    print(f"codigo de motor decisiones: {codigo}")
    if codigo != 0:
        return codigo
    sin_orden = 0
    filas: list[str] = []
    tomas: list[str] = []
    for (dia, sesion, _formado), (inst, lado, fin) in sorted(ANOTADAS.items(), key=lambda kv: kv[1][0]):
        hora_toma = _local(inst).strftime("%H:%M")
        escenario, suyas = ordenes_de(Path(carpeta), dia, sesion, hora_toma)
        tomas.append(
            f"  {dia} | {sesion} | toma a las {hora_toma} | {lado} de M15, primera toma previa en "
            f"la M1 que cierra {_local(fin).strftime('%H:%M')} | escenario {escenario} | "
            f"{len(suyas)} ordenes"
        )
        filas += suyas
        sin_orden += not suyas
    print("ORDENES del bot cuyo escenario nace de una toma que solo vale con cuenta "
          "(dia | sesion | hora de colocacion | direccion | orden):")
    print("\n".join(filas) if filas else "  ninguna")
    print(f"total de ordenes: {len(filas)}")
    print(f"tomas que solo valen con cuenta: {len(tomas)}; de ellas, sin ninguna orden: {sin_orden}")
    print("\n".join(tomas))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
