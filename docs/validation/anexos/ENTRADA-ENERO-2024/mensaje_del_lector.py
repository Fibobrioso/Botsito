"""PARADA (c) de ENTRADA-ENERO-2024.md: el mensaje del lector unico (`corpus.libro`) al pedirle el
libro de ENERO de 2024 con cada formato del vocabulario (`corpus.libros.FORMATOS`).

`huso_enero_2024.py` dio «0 de 2»: ningun formato casa con todas las filas. Pero aquel guion trata
como «no casa» CUALQUIER error del lector que no sea de columnas, y el lector tiene otros (no es un
xlsx, falta la pestana, la hoja no tiene filas, XML mal formado). Este dice CUAL es, con el
mensaje del lector tal cual: el lector esta hecho para que sus mensajes no lleven ni un valor ni
una posicion del libro (`src/botsito/corpus/libro.py`, cada `raise LibroError`). No imprime nada
mas.

Pide los dias de enero de 2024 y ninguno mas, con las columnas de D5 como cabeceras esperadas, y
comprueba antes 0 casos de 2024-01 en particiones y que 2024-01 no esta en meses_reservados.yaml.

    uv run python docs/validation/anexos/ENTRADA-ENERO-2024/mensaje_del_lector.py \\
        --raiz . --salida <fichero>
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

LIBRO = "corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"  # noqa: E501
MES = "2024-01"
CABECERAS = ("dateStart", "side", "entryPrice", "initialSL", "avgClosePrice", "dateEnd")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True, help="raiz del repositorio")
    p.add_argument("--salida", required=True, help="fichero donde se escribe la salida")
    args = p.parse_args(argv)
    raiz = Path(args.raiz).resolve()
    sys.path.insert(0, str(raiz / "src"))

    from botsito.cases.holdout import cargar_meses_reservados, casos_ocultos, casos_reservados
    from botsito.config.registro import cargar_registro
    from botsito.corpus.libro import PESTANA_OPERACIONES, LibroError, filas_de_los_dias
    from botsito.corpus.libros import FORMATOS, Declaracion, Lectura, sha256_de

    casos = set(casos_ocultos(raiz)) | set(casos_reservados(raiz))
    if any(f"-{MES}-" in c for c in casos) or MES in cargar_meses_reservados(raiz):
        raise SystemExit(f"ERROR: {MES} tiene dias en particiones o esta reservado: no se lee")
    huso_dias = cargar_registro(raiz / "knowledge" / "spec" / "parametros.yaml").texto(
        "huso_operativa"
    )
    libro = raiz / LIBRO
    sha = sha256_de(libro)
    dias = set()
    d = date(2024, 1, 1)
    while d.month == 1:
        dias.add(d.isoformat())
        d += timedelta(days=1)
    salida = [f"LIBRO: {sha[:12]}...; dias pedidos: {len(dias)} (los de enero de 2024)"]
    for formato in FORMATOS:
        hipotesis = Declaracion(sha, (Lectura(formato, "UTC"),))
        try:
            filas = filas_de_los_dias(
                libro, dias, PESTANA_OPERACIONES, CABECERAS, hipotesis, huso_de_los_dias=huso_dias
            )
        except LibroError as exc:
            salida.append(f"{formato!r}: LibroError: {exc}")
        else:
            salida.append(f"{formato!r}: casa con todas las filas ({len(filas)} de enero)")
    texto = "\n".join(salida) + "\n"
    print(texto, end="")
    Path(args.salida).write_text(texto, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
