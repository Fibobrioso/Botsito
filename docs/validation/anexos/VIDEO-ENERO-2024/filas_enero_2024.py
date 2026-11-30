"""VIDEO-ENERO-2024.md (fase 0.2 y F3): las filas del libro de ENERO de 2024, del 2 al 29, con SOLO
`dateStart`, `side`, `entryPrice` e `initialSL`, por el lector unico (`corpus.libro`).

Dos salidas, y la raiz y las dos rutas llegan por argumento:

- `--resumen`: lo que se puede commitear. Por fila: el dia, la hora de `dateStart` tal como viene
  en el libro (Europe/Madrid, declarada en `libros.yaml`), la sesion por la hora (07-11 u 11-15,
  rotulo en hora de Madrid) y el lado. Ningun precio: entrada y stop juntos darian D (ADR-0100 §3).
- `--privada`: la tabla de trabajo para comparar con el video, CON la entrada y el stop. Va FUERA
  del repositorio (el guion se niega a escribirla dentro) y no se commitea nunca.

No pide ninguna otra columna: el lector comprueba solo estas cuatro cabeceras. Limite heredado de
ENTRADA-ENERO-2024.md §D5: el lector convierte en diccionario las celdas de cada fila antes de
quedarse con las pedidas; las que no se piden no se devuelven ni se usan.

    uv run python docs/validation/anexos/VIDEO-ENERO-2024/filas_enero_2024.py \\
        --raiz . --resumen <fichero del repo> --privada <fichero fuera del repo>
"""

from __future__ import annotations

import argparse
from datetime import date, timedelta
from pathlib import Path

from botsito.cases.holdout import cargar_meses_reservados, casos_ocultos, casos_reservados
from botsito.config.registro import cargar_registro
from botsito.corpus.libro import filas_de_los_dias
from botsito.corpus.libros import cargar_libros, sha256_de

LIBRO = "corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"  # noqa: E501
PESTANA = "Analytics"
MES = "2024-01"
CABECERAS = ("dateStart", "side", "entryPrice", "initialSL")
PRIMER_DIA = date(2024, 1, 2)
ULTIMO_DIA = date(2024, 1, 29)  # el trader paro el 29 (ENTRADA-ENERO-2024.md, D5, anadido)


def _sesion(hora: str) -> str:
    h = int(hora[:2])
    return "07-11" if h < 11 else "11-15" if h < 15 else "fuera"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True)
    p.add_argument("--resumen", required=True)
    p.add_argument("--privada", required=True)
    args = p.parse_args()
    raiz = Path(args.raiz).resolve()
    privada = Path(args.privada).resolve()
    if privada.is_relative_to(raiz):
        raise SystemExit("ERROR: la tabla privada lleva precios y no va dentro del repositorio")

    ocupados = [c for c in set(casos_ocultos(raiz)) | set(casos_reservados(raiz)) if f"-{MES}-" in c]
    if ocupados:
        raise SystemExit(f"ERROR: {MES} tiene {len(ocupados)} casos en particiones: no se lee")
    if MES in cargar_meses_reservados(raiz):
        raise SystemExit(f"ERROR: {MES} esta en meses_reservados.yaml: no se lee")
    huso = cargar_registro(raiz / "knowledge" / "spec" / "parametros.yaml").texto("huso_operativa")
    libro = raiz / LIBRO
    declaracion = cargar_libros(raiz).get(sha256_de(libro))
    if declaracion is None:
        raise SystemExit("ERROR: el libro no esta declarado en libros.yaml")

    dias = []
    d = PRIMER_DIA
    while d <= ULTIMO_DIA:
        dias.append(d.isoformat())
        d += timedelta(days=1)
    filas = filas_de_los_dias(libro, set(dias), PESTANA, CABECERAS, declaracion, huso_de_los_dias=huso)
    filas.sort(key=lambda f: str(f["dateStart"]))

    resumen = [
        f"# Filas del libro de enero de 2024, del {PRIMER_DIA} al {ULTIMO_DIA}, en {huso}: "
        f"{len(filas)} (solo dia, hora, sesion y lado; ningun precio)",
        "n\tdia\thora\tsesion\tlado",
    ]
    priv = ["n\tdia\thora\tsesion\tlado\tentryPrice\tinitialSL"]
    for n, f in enumerate(filas, 1):
        hora = str(f["dateStart"]).split(" ")[1]
        fila = f"{n}\t{f['_dia']}\t{hora}\t{_sesion(hora)}\t{f['side']}"
        resumen.append(fila)
        priv.append(f"{fila}\t{f['entryPrice']}\t{f['initialSL']}")
    por_dia: dict[str, int] = {}
    for f in filas:
        por_dia[str(f["_dia"])] = por_dia.get(str(f["_dia"]), 0) + 1
    resumen.append(f"# dias con filas: {len(por_dia)}")
    Path(args.resumen).write_text("\n".join(resumen) + "\n", encoding="utf-8", newline="\n")
    privada.write_text("\n".join(priv) + "\n", encoding="utf-8", newline="\n")
    print(f"filas: {len(filas)}; dias con filas: {len(por_dia)}")
    print(f"claves de cada fila devuelta: {sorted(filas[0]) if filas else []}")
    print(f"forma de dateStart (primera fila, solo la forma): {'AAAA/MM/DD HH:MM:SS' if filas and len(str(filas[0]['dateStart'])) == 19 else 'otra'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
