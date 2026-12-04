# Anexo · el guion que preparó los manifiestos de F17 (`manifiesto_f17.py`)

Rama `trabajo/f17-corrida-historial`, F4 (`docs/validation/F17-CORRIDA-HISTORIAL.md`, «F4 · Congelar,
con la respuesta a la PARADA 2 aplicada»). Pegado entero por la respuesta del consultor a la PARADA 2
(punto 0), para que el revisor y el consultor lo vean. Vivió en la carpeta de trabajo de la sesión,
fuera del repo; no es código del repo y no se ejecuta desde aquí.

- Versión que revisó el consultor (la pegada en la PARADA 2): sha256
  `87665b0efa3a125f9d539fc054a8027420f11b293dd0a652e2dc1f343237d023`.
- **Versión final, la que preparó los cuatro manifiestos** (con los cambios (a) a (d) de la
  respuesta, y la lista de ficheros por argumento): sha256
  `8bffd9587fd3052af007988b746e9021bc6536b132446334916bc686f3f8f89f`.
- Cabeceras de comentario que antepone al YAML: `cabecera_f17.txt` (sha256
  `65e826a435e4eff3bc03cdf7cc3ad5cda3ba02d32d7cf9e4ce44db8c38a948b5`), en enero, julio y agosto; y
  `cabecera_f17_abril.txt` (sha256 `1a5db083a01673aa90b938198d5b3e2a6850fa9ed6cc90d3aa3e815ba6c945fd`),
  en abril. Su texto es el de las primeras líneas de cada manifiesto en `data/manifests/f17/`.

## El guion final

```python
"""Prepara, en la carpeta de trabajo, el manifiesto `schema_f17_historial: 1` de un mes del historial
de F17, con los campos de su README y el control leido con `leer_control` del lector (codigo de
main); `cuadra` con `control_cuadra_con_registro`; el sufijo con `sufijo_de`; y lo valida con
`validar_manifiesto`. No imprime ninguna fila de ticks ni de M1: de esos ficheros solo mide bytes,
sha256, filas y fin de linea.

    uv run python manifiesto_f17.py <AAAA-MM> <cabecera.txt> <commit del .mq5> <salida.yaml> <n> <fichero> [<fichero> ...]

Los ficheros del mes se pasan uno a uno por argumento, con su ruta literal (la forma que propone la
guardia; respuesta del consultor a la PARADA 2), y <n> es cuantos se esperan: si no coincide, para.
La ruta de cada fichero en el manifiesto es `f17/<AAAA-MM>/<nombre>`, relativa a la carpeta de
datos, como pide el README. Si algo no cuadra, sale con codigo 2 y no escribe nada.
"""

import hashlib
import importlib.util
import re
import sys
from pathlib import Path

import yaml

from botsito.cases.criterio_fidelidad import cargar_criterio
from botsito.config.registro import cargar_registro

RAIZ = Path("C:/Users/USER/Desktop/Bot v3")
spec = importlib.util.spec_from_file_location(
    "lector_f17", "C:/Users/USER/Desktop/Bot v3/scripts/leer_historial_f17.py"
)
L = importlib.util.module_from_spec(spec)
sys.modules["lector_f17"] = L
spec.loader.exec_module(L)

mes, cabecera, commit, salida, esperados = (
    sys.argv[1],
    Path(sys.argv[2]),
    sys.argv[3],
    Path(sys.argv[4]),
    int(sys.argv[5]),
)
argumentos = [Path(a) for a in sys.argv[6:]]


def para(motivo: str) -> None:
    print(f"PARA: {motivo}; no se escribe nada", file=sys.stderr)
    sys.exit(2)


# (d) el numero de ficheros esperado, contra los argumentos
if len(argumentos) != esperados:
    para(f"se esperaban {esperados} ficheros y llegan {len(argumentos)} por argumento")


def medir(p: Path) -> dict:
    b = p.read_bytes()
    # (b) un fichero vacio para
    if not b:
        para(f"{p.name} esta vacio (0 bytes)")
    lf = b.count(b"\n")
    crlf = b.count(b"\r\n")
    ultima_sin_fin = 1 if b and not b.endswith(b"\n") else 0
    fin = "CRLF" if crlf == lf and lf > 0 else ("LF" if crlf == 0 else "MIXTO")
    return {
        "bytes": len(b),
        "sha256": hashlib.sha256(b).hexdigest(),
        "filas": lf + ultima_sin_fin - 1,
        "fin_de_linea": fin,
    }


ficheros = []
controles = []
otros = []
for p in sorted(argumentos):
    if not p.is_file():
        otros.append(p.name)
        continue
    if m := L.PATRON_TICKS.match(p.name):
        tipo = "ticks"
    elif m := L.PATRON_M1.match(p.name):
        tipo = "m1"
    elif L.PATRON_CONTROL.match(p.name):
        m = None
        tipo = "control"
        controles.append(p)
    else:
        otros.append(p.name)
        continue
    # (a) cada fichero de ticks y de M1 es F17_<mes>-...
    if m is not None and m.group(1) != mes:
        para(f"{p.name} no es del mes {mes}")
    ficheros.append({"ruta": f"f17/{mes}/{p.name}", "tipo": tipo, **medir(p)})

if len(controles) != 1 or otros:
    para(f"controles {len(controles)}, otros {otros}")

control = L.leer_control(controles[0])
# (a) las filas desde y hasta del control caen dentro del mes
for clave in ("desde", "hasta"):
    if control.get(clave, "")[:7].replace(".", "-") != mes:
        para(f"la fila {clave} del control ({control.get(clave)}) no es del mes {mes}")

reloj = L.RelojServidor.del_registro(
    cargar_registro(Path("C:/Users/USER/Desktop/Bot v3/knowledge/spec/parametros.yaml"))
)
csv_d, reg_d = L.control_cuadra(control, reloj)
cuadra = L.control_cuadra_con_registro(control, reloj)

dias = sorted(
    m.group(1)
    for k in control
    if (m := re.fullmatch(r"dia_(\d{4}-\d{2}-\d{2})_ticks", k))
)
sin_ticks = [d for d in dias if int(control[f"dia_{d}_ticks"]) <= 0]

fuente = Path("C:/Users/USER/Desktop/Bot v3/tools/mql5/ExportarTicksFTMO.mq5")
doc = {
    "schema_f17_historial": 1,
    "dataset_id": f"f17-historial-{mes}-{L.sufijo_de(ficheros)}",
    "mes": mes,
    "ficheros": ficheros,
    "dias": {"pedidos": len(dias), "con_ticks": len(dias) - len(sin_ticks), "sin_ticks": sin_ticks},
    "primer_tick_msc_servidor": int(control[f"mes_{mes}_primer_msc"]),
    "primera_m1_servidor_s": int(control["primera_m1_servidor_s"]),
    "control": {
        "time_trade_server_s": int(control["time_trade_server_s"]),
        "time_gmt_s": int(control["time_gmt_s"]),
        "desfase_servidor_gmt_min": int(control["desfase_servidor_gmt_min"]),
        "cuadra": cuadra,
    },
    "script": {
        "ruta": "tools/mql5/ExportarTicksFTMO.mq5",
        "version": control["version_script"],
        "sha256": hashlib.sha256(fuente.read_bytes()).hexdigest(),
        "commit": commit,
    },
    "cuenta": {
        "servidor": control["servidor"],
        "empresa": control["empresa"],
        "build": int(control["build"]),
    },
    "declarado_por": (
        "Aleks, 2026-12-04 (copiado tal cual de MQL5\\Files a la carpeta del mes, sin abrir con"
        " Excel ni renombrar; la sesion midio bytes, sha256, filas y fin de linea en la copia)"
    ),
    "congelado_el": "2026-12-04",
    "rama": "trabajo/f17-corrida-historial",
    "informe": "docs/validation/F17-CORRIDA-HISTORIAL.md",
}

construccion = list(cargar_criterio(RAIZ).construccion)
problemas = L.validar_manifiesto(doc, construccion)
# (c) cuadra False o un problema del esquema: para sin escribir el YAML
if not cuadra:
    para(f"cuadra es False: desfase del CSV {csv_d} min, el registro da {reg_d} min")
if problemas:
    para("ESQUEMA: " + "; ".join(problemas))

texto = cabecera.read_text(encoding="utf-8") + yaml.safe_dump(
    doc, allow_unicode=True, sort_keys=False, width=100
)
salida.write_text(texto, encoding="utf-8", newline="\n")

tipos = {t: sum(1 for f in ficheros if f["tipo"] == t) for t in ("ticks", "m1", "control")}
finales = sorted({f["fin_de_linea"] for f in ficheros})
print(f"MES {mes}: {doc['dataset_id']}")
print(f"  ficheros: {tipos} ({len(argumentos)} por argumento, {esperados} esperados); fin de linea: {finales}")
print(f"  dias: pedidos {doc['dias']['pedidos']}, con ticks {doc['dias']['con_ticks']}")
print(f"  control: desfase del CSV {csv_d} min, el registro da {reg_d} min, cuadra {cuadra}")
print(f"  version {doc['script']['version']}, sha256 del .mq5 {doc['script']['sha256']}")
print("  ESQUEMA: OK")
print(f"  escrito en {salida}")
```
