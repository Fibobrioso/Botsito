"""D3 de ENTRADA-ENERO-2024.md: el huso del libro de ENERO de 2024, medido por velas (ADR-0039 §5).

Repite `docs/validation/anexos/ENTRADA-JULIO/huso_julio.py` (y este a
`docs/validation/anexos/RELOJ-INVIERNO/huso_enero.py`): el procedimiento de
`knowledge/corpus/libros.yaml` tal cual, con las funciones de `scripts/huso_por_velas.py` (codigo de
`main`) y sus cifras de `knowledge/corpus/criterio_huso.yaml`: entrada dentro de [minima - 2,
maxima + 2] puntos de la M1 de Dukascopy del minuto, UTC frente a Europe/Madrid, decide un huso si
da >= 0.90 y el otro <= 0.50.

Lo que cambia respecto de los dos anteriores, y por que (encargo de `trabajo/entrada-enero-2024`,
D3):

- **La raiz y la salida, por argumento** (regla 2 de `CLAUDE.md`): `--raiz` y `--salida`. Los
  anexos de enero y julio de 2026 sacaban la raiz de `__file__`; este no.
- **Los dias.** Como en los dos: TODOS los dias del mes y ninguno mas, despues de comprobar con
  `casos_ocultos` y `casos_reservados` que ninguno de ese mes esta en una particion, y con
  `meses_reservados.yaml` que el mes no esta reservado entero. Si alguno lo esta, sale con error
  sin leer el libro.
- **Una vela, solo del dataset del mes del libro.** `vela_de` busca el minuto en la serie M1 del
  MES DEL LIBRO y en ninguna otra: un minuto que no esta en ella (fin de semana, hueco, o un
  instante que con un huso cae en el mes de al lado) cuenta como «sin vela», se dice cuantas son y
  no se busca otro dataset. Los anexos anteriores buscaban el dataset del mes del instante.
- **Etc/GMT-2, SOLO como dato**, como en `huso_enero.py`: se cuenta igual, sobre las filas
  comparables entre UTC y Etc/GMT-2, y NO entra en el veredicto.
- **Los controles**, con el MISMO metodo sobre tres libros ya declarados que cubren los dos
  veredictos: enero de 2026 (invierno, UTC), agosto de 2026 (UTC) y julio de 2026 (Europe/Madrid).
  Si el veredicto de un control no coincide con su huso declarado, el metodo no sirve y sale con
  codigo 3. El control con la herramienta de `main` sobre sus dias `dev` va fuera de este guion.
- **La pestaña de cada libro, escrita antes de abrir** (ADR-0037 §5): la de enero de 2024 es
  «analytics», su unica hoja (respuesta del consultor del 2026-11-29 a la PARADA (c), punto 1);
  los controles de 2026 siguen con `PESTANA_OPERACIONES`.
- **El mensaje del lector, tal cual** (desde el 2026-11-29): solo «no casa con ningun formato»
  hace probar el formato siguiente; cualquier otro error del lector (la pestaña, la cabecera,
  el XML) se dice con su mensaje y se sale con codigo 4. La primera version agrupaba todos los
  errores como «formato» y dijo «no hay un unico formato» cuando lo que faltaba era la pestaña.
- **Las columnas, antes que el formato.** El lector comprueba las cabeceras antes de leer ninguna
  fila y, si falta alguna de las pedidas, su mensaje nombra SOLO las esperadas que faltan: si es
  eso, se imprime y se sale con codigo 4 sin probar formatos (PARADA (c) del encargo).

Lee del libro SOLO `dateStart` y `entryPrice`, por el lector unico (`corpus.libro`), con una
declaracion EN MEMORIA por huso. Imprime SOLO recuentos y tasas: ni fechas, ni instantes, ni
precios.

    uv run python docs/validation/anexos/ENTRADA-ENERO-2024/huso_enero_2024.py \\
        --raiz . --salida <fichero>
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

# Rutas LITERALES y enteras, una por libro: la guardia de Claude Code no deja ejecutar un guion que
# nombre la carpeta del material adicional sin decir que fichero abre dentro.
LIBROS = {
    "2024-01": "corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx",  # noqa: E501
    "2026-01": "corpus/Estrategia del trader/Material adicional de su operativa/backtesting-analytics ENERO 2026.xlsx",  # noqa: E501
    "2026-08": "corpus/Estrategia del trader/Material adicional de su operativa/backtesting-analytics AGOSTO 2026.xlsx",  # noqa: E501
    "2026-07": "corpus/Estrategia del trader/Material adicional de su operativa/Backtest Julio 2026/backtesting-analytics_JULIO_2026.xlsx",  # noqa: E501
}
# El tercer candidato, solo como dato (como en RELOJ-INVIERNO M1).
TERCERO = "Etc/GMT-2"
# La pestaña del libro de enero de 2024, escrita antes de abrir (ADR-0037 §5): su unica hoja. Aleks
# la nombro «analytics» el 2026-11-29 (respuesta del consultor del 2026-11-29, punto 1), el lector
# no la encontro, y su nombre EXACTO, «Analytics», con mayuscula, sale del diagnostico autorizado
# (estructura_enero_2024.txt; respuesta del consultor del 2026-11-29, 2.a, punto 1 (i)). Los libros
# de 2026 de los controles traen PESTANA_OPERACIONES.
PESTANA_ENERO_2024 = "Analytics"
NO_CASA = "no casa con ningun formato"  # el unico error del lector que hace probar otro
FALTAN_COLUMNAS = 4


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", required=True, help="raiz del repositorio")
    p.add_argument("--salida", required=True, help="fichero donde se escribe la salida")
    args = p.parse_args(argv)
    raiz = Path(args.raiz).resolve()
    sys.path.insert(0, str(raiz / "src"))
    sys.path.insert(0, str(raiz / "scripts"))

    import huso_por_velas as hpv

    from botsito.cases.fidelidad import cargar_config
    from botsito.cases.holdout import cargar_meses_reservados, casos_ocultos, casos_reservados
    from botsito.config.ajustes import carpeta_datos
    from botsito.config.registro import cargar_registro
    from botsito.corpus.libro import PESTANA_OPERACIONES, LibroError, filas_de_los_dias
    from botsito.corpus.libros import FORMATOS, Declaracion, Lectura, cargar_libros, sha256_de
    from botsito.data.dataset import buscar_manifiesto, cargar_manifiesto, cargar_serie
    from botsito.data.velas import a_minuto

    salida: list[str] = []

    def decir(texto: str = "") -> None:
        salida.append(texto)
        print(texto)

    def dias_del_mes(mes: str) -> set[str]:
        """Todos los dias del mes, si NINGUNO esta en una particion y el mes no esta reservado."""
        ocupados = [
            c for c in set(casos_ocultos(raiz)) | set(casos_reservados(raiz)) if f"-{mes}-" in c
        ]
        if ocupados:
            raise SystemExit(f"ERROR: {mes} tiene {len(ocupados)} casos en particiones: no se lee")
        if mes in cargar_meses_reservados(raiz):
            raise SystemExit(f"ERROR: {mes} esta en meses_reservados.yaml: no se lee")
        anio, m = (int(x) for x in mes.split("-"))
        d = date(anio, m, 1)
        dias: set[str] = set()
        while d.month == m:
            dias.add(d.isoformat())
            d += timedelta(days=1)
        return dias

    def leer(libro: Path, dias: set[str], formato: str, huso: str, pestana: str) -> list[dict]:
        hipotesis = Declaracion(sha256_de(libro), (Lectura(formato, huso),))
        return filas_de_los_dias(
            libro, dias, pestana, hpv.COLUMNAS, hipotesis, huso_de_los_dias=huso_dias
        )

    def formato_de(libro: Path, dias: set[str], pestana: str) -> str | None:
        """El formato que casa con TODAS las filas: se prueba cada uno del vocabulario. Un error
        del lector no dice ni valor ni posicion, asi que de aqui sale solo el nombre del formato.
        Si lo que falla no es el formato (la pestaña, las columnas, el XML), el mensaje del
        lector se dice tal cual y no hay formato."""
        validos = []
        for formato in FORMATOS:
            try:
                leer(libro, dias, formato, "UTC", pestana)
            except LibroError as exc:
                if NO_CASA in str(exc):
                    continue
                decir(f"PARADA (c): {exc}")
                return None
            validos.append(formato)
        decir(
            f"FORMATOS del vocabulario que casan con todas las filas: {len(validos)} de "
            f"{len(FORMATOS)}"
        )
        if len(validos) != 1:
            decir("PARADA (c): no hay un unico formato que case con todas las filas")
            return None
        return validos[0]

    criterio = hpv.cargar_criterio(raiz)
    huso_dias = cargar_registro(raiz / "knowledge" / "spec" / "parametros.yaml").texto(
        "huso_operativa"
    )
    declarados = cargar_libros(raiz)
    datos = carpeta_datos(raiz)
    prefijo = cargar_config(raiz).dataset_prefijo

    decir(
        f"CRITERIO: {hpv.FICHERO_CRITERIO} (margen {criterio.margen_puntos} puntos; decide >= "
        f"{criterio.umbral_decide} y el otro <= {criterio.umbral_otro}; husos "
        f"{list(criterio.husos)}); tercero, solo dato: {TERCERO}"
    )
    decir(f"DIAS: todos los del mes, en {huso_dias} (huso_operativa)")
    decir("VELAS: solo las del dataset del mes del libro; un minuto que no esta en el, «sin vela»")
    codigo = 0
    for mes, rel in LIBROS.items():
        libro = raiz / rel
        sha = sha256_de(libro)
        dias = dias_del_mes(mes)
        ruta_m = buscar_manifiesto(raiz, f"{prefijo}{mes}")
        serie = cargar_serie(cargar_manifiesto(ruta_m), datos)
        velas = {
            int(v.inicio): hpv.Rango(int(v.minima), int(v.maxima), serie.escala)
            for v in serie.velas
        }

        def vela_de(instante, velas=velas):
            return velas.get(int(a_minuto(instante)))

        decl = declarados.get(sha)
        pestana = PESTANA_ENERO_2024 if mes == "2024-01" else PESTANA_OPERACIONES
        decir(f"\n== {mes}: libro {sha[:12]}...; pestaña {pestana!r}; dataset {ruta_m.stem}")
        if decl is None:
            formato, declarado = formato_de(libro, dias, pestana), None
            if formato is None:
                codigo = FALTAN_COLUMNAS
                continue
        else:
            (formato,) = {lec.formato for lec in decl.lecturas}
            (declarado,) = {lec.huso for lec in decl.lecturas}
        husos = (*criterio.husos, TERCERO)
        lecturas = {h: leer(libro, dias, formato, h, pestana) for h in husos}
        comp = hpv.comparables(lecturas, criterio.husos)
        cuenta = hpv.medir(comp.filas, vela_de, criterio)
        veredicto = hpv.decidir(cuenta, criterio)
        par = hpv.Criterio(
            criterio.margen_puntos, ("UTC", TERCERO), criterio.umbral_decide, criterio.umbral_otro
        )
        comp3 = hpv.comparables(lecturas, par.husos)
        cuenta3 = hpv.medir(comp3.filas, vela_de, par)
        decir(f"formato {formato!r}; declarado: {declarado or 'NO (sin entrada en libros.yaml)'}")
        decir(
            f"FILAS comparables: {len(comp.filas)}; sin entrada numerica: {comp.sin_entrada}; "
            f"descartadas por frontera de dia: {'si' if comp.frontera else 'no'}"
        )
        for h in criterio.husos:
            d, n, s = cuenta[h]
            tasa = f"{Decimal(100 * d) / Decimal(n):.1f} %" if n else "-"
            decir(f"{h}: {d}/{n} = {tasa} ({s} sin vela)")
        d, n, s = cuenta3[TERCERO]
        tasa = f"{Decimal(100 * d) / Decimal(n):.1f} %" if n else "-"
        decir(
            f"{TERCERO} (solo dato; {len(comp3.filas)} filas comparables con UTC): {d}/{n} = "
            f"{tasa} ({s} sin vela)"
        )
        decir(
            f"VEREDICTO (ADR-0039 §5, entre {criterio.husos[0]} y {criterio.husos[1]}): {veredicto}"
        )
        if declarado is not None:
            coincide = veredicto == declarado
            decir(
                f"CONTROL: declarado {declarado} -> "
                f"{'COINCIDE' if coincide else 'NO COINCIDE: el metodo no sirve'}"
            )
            if not coincide and codigo == 0:
                codigo = hpv.CONTROL_FALLA
    Path(args.salida).write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")
    return codigo


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
