"""Genera el golden del journal v3 (trabajo/rejilla-h4-servidor, F2; D3 de su encargo) a partir
del golden v2 (tests/golden/journal_v2/): los mismos casos, linea a linea, con `v` 3, el mismo hash
FIJO de prueba en `capa_hash`, y cuatro lineas `vela_h4` intercaladas (tres en `continua`, una en
`rota`); la cadena (seq y prev) se recalcula. El script de pruebas de MQL5
(mql5/Scripts/BotsitoPruebasCapa.mq5) escribe estas mismas lineas, en el mismo sitio, byte a byte.

Donde va cada `vela_h4` (la clave: el fichero y la linea del v2 DETRAS de la que va):
- continua, detras de `sesiones` (linea 5 del 26): la apertura de las 20:00 del 26, como al final
  de `AlConectar` (D2);
- continua, detras de la `cuenta` del reinicio (linea 9 del 26): la MISMA apertura, que tras cada
  arranque se repite (D2; el golden no trae ahi `reloj` ni `sesiones`, como el v2);
- continua, detras de `sesiones` del cambio de dia (linea 2 del 27): la apertura de las 00:00 del
  27, como en `OnTimer`, tras `cambio_de_dia` y `sesiones` (D2);
- rota, detras de `negativa` (linea 3): una, porque D3 pide al menos una en cada cadena. NO es el
  orden del EA: tras una `negativa` el EA se quita y no escribe `vela_h4`. El golden prueba los
  bytes del escritor, no el orden del EA.

Uso (las dos carpetas, por argumento: el golden v2 y la salida; nada sale de __file__), desde la
raiz del repositorio:

    uv run python docs/validation/anexos/REJILLA-H4/fase2/generar_golden_v3.py A B

Escribe <salida>/continua/... y <salida>/rota/... con los mismos nombres que el v2.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from botsito.mql5bridge.journal import CLAVES, GENESIS, canonica, hash_linea, leer

CAPA_HASH_PRUEBA = "0123456789abcdef" * 4
# (cadena, fichero, linea del v2 detras de la que va) -> (srv, gmt, apertura)
VELAS = {
    ("continua", "journal_20261026.jsonl", 5): (
        "2026-10-26T23:52:00",
        "2026-10-26T21:52:00",
        "2026-10-26T20:00:00",
    ),
    ("continua", "journal_20261026.jsonl", 9): (
        "2026-10-26T23:56:00",
        "2026-10-26T21:56:00",
        "2026-10-26T20:00:00",
    ),
    ("continua", "journal_20261027.jsonl", 2): (
        "2026-10-27T00:00:00",
        "2026-10-26T22:00:00",
        "2026-10-27T00:00:00",
    ),
    ("rota", "journal_20261028.jsonl", 3): (
        "2026-10-28T09:00:00",
        "2026-10-28T07:00:00",
        "2026-10-28T08:00:00",
    ),
}


def _vela(srv: str, gmt: str, apertura: str) -> dict[str, object]:
    return {
        "v": 3,
        "seq": 0,
        "srv": srv,
        "gmt": gmt,
        "desfase_s": 7200,
        "ev": "vela_h4",
        "datos": {"apertura": apertura},
        "regla": None,
        "condicion": None,
        "capa_hash": CAPA_HASH_PRUEBA,
        "spec_hash": None,
        "risk_hash": None,
        "ambiguas": None,
        "prev": "",
    }


def main(origen: Path, salida: Path) -> None:
    usadas = set()
    for cadena in sorted({p.parent for p in origen.rglob("*.jsonl")}):
        nombres = sorted(p.name for p in cadena.glob("*.jsonl"))
        leer([(n, (cadena / n).read_bytes()) for n in nombres])  # el v2 de partida valida
        prev, seq = GENESIS, 0
        destino = salida / cadena.relative_to(origen)
        destino.mkdir(parents=True, exist_ok=True)
        escritos = []
        for n in nombres:
            objetos = []
            for i, b in enumerate((cadena / n).read_bytes()[:-1].split(b"\n"), start=1):
                objetos.append(json.loads(b))
                clave = (cadena.name, n, i)
                if clave in VELAS:
                    objetos.append(_vela(*VELAS[clave]))
                    usadas.add(clave)
            lineas = []
            for o in objetos:
                if o["prev"] == GENESIS:
                    prev, seq = GENESIS, 0
                seq += 1
                o = {**o, "v": 3, "seq": seq, "capa_hash": CAPA_HASH_PRUEBA, "prev": prev}
                linea = canonica({k: o[k] for k in CLAVES})
                prev = hash_linea(linea)
                lineas.append(linea)
            contenido = b"".join(x + b"\n" for x in lineas)
            (destino / n).write_bytes(contenido)
            escritos.append((n, contenido))
        leer(escritos)
        print(f"{destino}: {len(escritos)} ficheros, hash final {prev}")
    if usadas != set(VELAS):
        raise SystemExit(f"velas sin sitio: {sorted(set(VELAS) - usadas)}")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
