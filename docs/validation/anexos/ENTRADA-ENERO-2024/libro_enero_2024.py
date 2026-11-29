"""D5 de ENTRADA-ENERO-2024.md: lo de «Cuándo vale» (ADR-0100 §2) que sale del libro de ENERO de
2024 sin leer ningun resultado.

Con la declaracion ya escrita en `knowledge/corpus/libros.yaml` (D4), por el lector unico
(`corpus.libro`), sobre las filas de los dias de enero de 2024 que devuelve el lector y sobre
ninguna otra: fuera de esos dias no se cuenta nada (el lector no las devuelve ni las cuenta).

- Las seis columnas se piden como CABECERAS ESPERADAS: `dateStart`, `side`, `entryPrice`,
  `initialSL`, `avgClosePrice` y `dateEnd`. Si falta alguna, el mensaje del lector nombra SOLO las
  esperadas que faltan, y se sale con codigo 4. De `avgClosePrice` y `dateEnd` NO se usa ningun
  valor: se quitan de cada fila en cuanto el lector la devuelve, sin mirarlos.
- Se cuentan: las filas; las que no traen `initialSL` (ADR-0100 §3: quedan fuera, contadas); las
  que traen un `side` que no es `buy` ni `sell`; y las que traen un `entryPrice` que no es un
  numero. Limite: el lector salta SIN CONTAR las filas con `dateStart` vacio
  (`src/botsito/corpus/libro.py`, el `if not crudo: continue`), asi que esas no salen aqui.
- De los dias laborables de enero de 2024 (lunes a viernes, el dia en `huso_operativa`, que es el
  `_dia` del lector), cuantos tienen al menos una fila y la LISTA de los que no tienen ninguna, sin
  recuento por dia; y cuantas filas caen en sabado o domingo.

Sin veredicto de «valida» o «no valida»: eso se juzga con el video, en su rama. Imprime SOLO
recuentos y fechas de enero de 2024.

    uv run python docs/validation/anexos/ENTRADA-ENERO-2024/libro_enero_2024.py \\
        --raiz . --salida <fichero>
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

# La ruta LITERAL y entera del libro (la guardia de Claude Code decide por ella).
LIBRO = "corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"  # noqa: E501
MES = "2024-01"
CABECERAS = ("dateStart", "side", "entryPrice", "initialSL", "avgClosePrice", "dateEnd")
SIN_VALOR = ("avgClosePrice", "dateEnd")  # columnas de resultado: solo se comprueba que existen
LADOS = ("buy", "sell")
FALTAN_COLUMNAS = 4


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
    from botsito.corpus.libros import cargar_libros, sha256_de

    salida: list[str] = []

    def decir(texto: str = "") -> None:
        salida.append(texto)
        print(texto)

    ocupados = [
        c for c in set(casos_ocultos(raiz)) | set(casos_reservados(raiz)) if f"-{MES}-" in c
    ]
    if ocupados:
        raise SystemExit(f"ERROR: {MES} tiene {len(ocupados)} casos en particiones: no se lee")
    if MES in cargar_meses_reservados(raiz):
        raise SystemExit(f"ERROR: {MES} esta en meses_reservados.yaml: no se lee")
    huso_dias = cargar_registro(raiz / "knowledge" / "spec" / "parametros.yaml").texto(
        "huso_operativa"
    )
    libro = raiz / LIBRO
    sha = sha256_de(libro)
    declaracion = cargar_libros(raiz).get(sha)
    if declaracion is None:
        raise SystemExit("ERROR: el libro no esta declarado en libros.yaml: D5 va despues de D4")
    dias: list[date] = []
    d = date(2024, 1, 1)
    while d.month == 1:
        dias.append(d)
        d += timedelta(days=1)
    try:
        filas = filas_de_los_dias(
            libro,
            {x.isoformat() for x in dias},
            PESTANA_OPERACIONES,
            CABECERAS,
            declaracion,
            huso_de_los_dias=huso_dias,
        )
    except LibroError as exc:
        decir(f"PARADA (c): {exc}")
        Path(args.salida).write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")
        return FALTAN_COLUMNAS
    for fila in filas:
        for clave in SIN_VALOR:
            fila.pop(clave, None)  # sin mirarlo

    sin_stop = sum(1 for f in filas if not f.get("initialSL"))
    lado_raro = sum(1 for f in filas if str(f.get("side") or "") not in LADOS)

    def no_es_numero(valor: object) -> bool:
        try:
            return not Decimal(str(valor)).is_finite()
        except InvalidOperation:
            return True

    entrada_rara = sum(1 for f in filas if no_es_numero(f.get("entryPrice")))
    laborables = [x for x in dias if x.weekday() < 5]
    con_filas = {str(f["_dia"]) for f in filas}
    sin_ninguna = [x.isoformat() for x in laborables if x.isoformat() not in con_filas]
    en_fin_de_semana = sum(1 for f in filas if date.fromisoformat(str(f["_dia"])).weekday() >= 5)

    decir(
        f"LIBRO: {sha[:12]}...; lecturas declaradas: "
        f"{[(lec.formato, lec.huso) for lec in declaracion.lecturas]}"
    )
    decir(f"DIAS pedidos: los {len(dias)} de enero de 2024, en {huso_dias} (huso_operativa)")
    decir(
        f"COLUMNAS esperadas, todas presentes: {list(CABECERAS)} "
        f"(de {list(SIN_VALOR)} no se usa ningun valor)"
    )
    decir(
        f"FILAS devueltas por el lector: {len(filas)} (las de dateStart vacio, saltadas sin "
        f"contar por el lector, no estan)"
    )
    decir(f"sin initialSL: {sin_stop}")
    decir(f"con side que no es {' ni '.join(LADOS)}: {lado_raro}")
    decir(f"con entryPrice que no es un numero: {entrada_rara}")
    decir(f"filas en sabado o domingo: {en_fin_de_semana}")
    decir(
        f"DIAS laborables de enero de 2024: {len(laborables)}; con al menos una fila: "
        f"{sum(1 for x in laborables if x.isoformat() in con_filas)}; sin ninguna: "
        f"{len(sin_ninguna)}"
    )
    decir(f"sin ninguna fila: {', '.join(sin_ninguna) if sin_ninguna else '(ninguno)'}")
    Path(args.salida).write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
