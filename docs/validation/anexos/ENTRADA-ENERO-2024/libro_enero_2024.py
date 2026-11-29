"""D5 de ENTRADA-ENERO-2024.md: lo de «Cuándo vale» (ADR-0100 §2) que sale del libro de ENERO de
2024 sin leer ningun resultado.

Con la declaracion ya escrita en `knowledge/corpus/libros.yaml` (D4), por el lector unico
(`corpus.libro`), sobre las filas de los dias de enero de 2024 que devuelve el lector y sobre
ninguna otra: fuera de esos dias no se cuenta nada (el lector no las devuelve ni las cuenta).

La pestaña, escrita ANTES de abrir: «Analytics», la unica hoja del libro, con su nombre exacto
(estructura_enero_2024.txt; respuestas del consultor del 2026-11-29). Las dos lecturas, segun el
punto 2 de la primera respuesta de ese dia:

- **Las cabeceras.** Las seis columnas (`dateStart`, `side`, `entryPrice`, `initialSL`,
  `avgClosePrice` y `dateEnd`) se piden como CABECERAS ESPERADAS para UN SOLO dia sin
  operaciones, el sabado 2024-01-06: el lector comprueba la cabecera y, si falta alguna, su
  mensaje nombra SOLO las esperadas que faltan (se sale con codigo 4). **Pedir un sabado
  garantiza que no se DEVUELVE ni se usa ningun valor de resultado, no que no se cargue**: el
  lector parsea la hoja entera y convierte en diccionario las celdas de cada fila antes de
  filtrar por dia (`src/botsito/corpus/libro.py`, `_fila_como_dict` antes del filtro; hallazgo a1
  de la segunda pasada del revisor, aceptado por el consultor). Si devolviera filas de ese dia, de
  `avgClosePrice` y `dateEnd` no se mira ningun valor: se quitan en cuanto el lector las devuelve,
  y solo se dice cuantas filas eran.
- **Las filas.** Para todos los dias de enero de 2024, SOLO `dateStart`, `side`, `entryPrice` e
  `initialSL`. Se cuentan: las filas; las que no traen `initialSL` (ADR-0100 §3: quedan fuera,
  contadas); las que traen un `side` que no es `buy` ni `sell`; las que traen un `entryPrice` que
  no es un numero; y las que caen en sabado o domingo (no lo pide D5: una operacion sin mercado es
  lo que el video tendria que explicar). Limite: el lector salta SIN CONTAR las filas con
  `dateStart` vacio (`src/botsito/corpus/libro.py`, el `if not crudo: continue`).
- De los dias laborables de enero de 2024 (lunes a viernes, el dia en `huso_operativa`, que es el
  `_dia` del lector), cuantos tienen al menos una fila y la LISTA de los que no tienen ninguna, sin
  recuento por dia.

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
# La pestaña, escrita antes de abrir (ADR-0037 §5): la unica hoja del libro, con su nombre EXACTO,
# «Analytics», que sale del diagnostico autorizado (estructura_enero_2024.txt; respuesta del
# consultor del 2026-11-29, 2.a, punto 1 (i)); Aleks la habia nombrado «analytics». Los libros de
# 2026 traian PESTANA_OPERACIONES; este no la usa.
PESTANA_ENERO_2024 = "Analytics"
MES = "2024-01"
CABECERAS_TODAS = ("dateStart", "side", "entryPrice", "initialSL", "avgClosePrice", "dateEnd")
CABECERAS_LEIDAS = ("dateStart", "side", "entryPrice", "initialSL")
SIN_VALOR = ("avgClosePrice", "dateEnd")  # columnas de resultado: solo se comprueba que existen
DIA_SIN_OPERACIONES = "2024-01-06"  # sabado: la cabecera, sin devolver ni usar ningun valor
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
    from botsito.corpus.libro import LibroError, filas_de_los_dias
    from botsito.corpus.libros import cargar_libros, sha256_de

    salida: list[str] = []

    def decir(texto: str = "") -> None:
        salida.append(texto)
        print(texto)

    def parar(exc: Exception) -> int:
        decir(f"PARADA (c): {exc}")
        Path(args.salida).write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")
        return FALTAN_COLUMNAS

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

    # 1. Las seis cabeceras, para un solo dia sin operaciones.
    try:
        del_sabado = filas_de_los_dias(
            libro,
            {DIA_SIN_OPERACIONES},
            PESTANA_ENERO_2024,
            CABECERAS_TODAS,
            declaracion,
            huso_de_los_dias=huso_dias,
        )
    except LibroError as exc:
        return parar(exc)
    for fila in del_sabado:
        for clave in SIN_VALOR:
            fila.pop(clave, None)  # sin mirarlo
    n_sabado = len(del_sabado)
    del del_sabado

    # 2. Las filas de todos los dias, con las cuatro columnas que se pueden leer.
    try:
        filas = filas_de_los_dias(
            libro,
            {x.isoformat() for x in dias},
            PESTANA_ENERO_2024,
            CABECERAS_LEIDAS,
            declaracion,
            huso_de_los_dias=huso_dias,
        )
    except LibroError as exc:
        return parar(exc)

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
        f"LIBRO: {sha[:12]}...; pestaña {PESTANA_ENERO_2024!r}; lecturas declaradas: "
        f"{[(lec.formato, lec.huso) for lec in declaracion.lecturas]}"
    )
    decir(
        f"COLUMNAS esperadas, las seis presentes: {list(CABECERAS_TODAS)}, pedidas solo para el "
        f"{DIA_SIN_OPERACIONES} (sabado; filas de ese dia: {n_sabado}; de {list(SIN_VALOR)} no se "
        f"mira ningun valor)"
    )
    decir(
        f"DIAS pedidos: los {len(dias)} de enero de 2024, en {huso_dias} (huso_operativa), con "
        f"{list(CABECERAS_LEIDAS)}"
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
