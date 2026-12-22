"""Oráculo de la premisa en NAS100: segunda implementación, directa y sin prisa, para los tests.

Sale de docs/plan/PREMISA-NASDAQ.yaml, de los yaml a los que remite y de D5 a D8 del encargo, sin
mirar el guion. Recibe una declaración ya válida y las operaciones en memoria, y devuelve el código
y las líneas que tienen que salir, sin las del sello. Todo en puntos del índice y en `Fraction`.
"""

from __future__ import annotations

import math
import random
from collections.abc import Mapping, Sequence
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, NamedTuple, TypedDict
from zoneinfo import ZoneInfo

from botsito.comun.yaml_estricto import leer_yaml

TAL_CUAL = "tal_cual"
MENOS_SPREAD = "menos_spread"
FORMAS = (TAL_CUAL, MENOS_SPREAD)
ENERO = "2024-01"
SIN_COMPROBAR = "sin comprobar"
FUERA_MAXIMO_PCT = 5  # medidas.fuera_maximo
MESES_MINIMOS = 2  # lectura.sobre y lectura.antes_de_leer
CAIDOS_TOLERADOS = 1  # lectura.meses_que_no_valieron


class Op(TypedDict):
    orden: int
    dia: str
    inicio: datetime
    fin: datetime
    direccion: int
    entrada: Decimal
    stop: Decimal | None
    salida: Decimal
    usd: Decimal


class Medida(NamedTuple):
    """Una operación con stop inicial y D distinta de 0. Los precios, en puntos del índice."""

    mes: str
    dia: str
    orden: int
    inicio: datetime
    fin: datetime
    entrada: Fraction
    d: Fraction
    p: Fraction
    usd: Decimal


class Remuestreo(NamedTuple):
    bajo: Fraction | None
    alto: Fraction | None
    descartadas: int


@lru_cache(maxsize=32)
def _leer(ruta: Path, contenido: bytes) -> Any:
    # El contenido va en la clave para que un yaml cambiado por un test se vuelva a leer.
    return leer_yaml(ruta)


def _yaml(raiz: Path, relativa: str) -> Any:
    ruta = raiz / relativa
    return _leer(ruta, ruta.read_bytes())


def _numero(x: Fraction) -> str:
    n = round(abs(x) * 10000)
    return f"{n // 10000}.{n % 10000:04d}"


def _con_signo(x: Fraction | None) -> str:
    if x is None:
        return "sin definir"
    return ("-" if x < 0 else "+") + _numero(x)


def _no_calcula(ident: str, texto: str) -> str:
    return f"NO CALCULA [{ident}]: {texto}"


def _dias_con_velas(mes: str, bloque: Mapping[str, Any]) -> list[str]:
    """Los días de mercado del mes entero: de lunes a viernes, menos los que no tienen velas."""
    dias = []
    dia = date.fromisoformat(f"{mes}-01")
    while dia.isoformat()[:7] == mes:
        if dia.weekday() < 5 and dia.isoformat() not in bloque["dias_sin_velas"]["dias"]:
            dias.append(dia.isoformat())
        dia += timedelta(days=1)
    return dias


def _primero_y_ultimo(bloque: Mapping[str, Any], ops: Sequence[Op]) -> tuple[str, str]:
    """Lo que abarque más entre lo que el trader dice que grabó y las filas del libro."""
    primero = bloque["grabado"]["primero"]
    ultimo = bloque["grabado"]["ultimo"]
    for op in ops:
        primero = min(primero, op["dia"])
        ultimo = max(ultimo, op["dia"])
    return primero, ultimo


def _repetidas(ops: Sequence[Op]) -> int:
    """Cuantas tienen otra igual antes."""
    repetidas = 0
    for i, una in enumerate(ops):
        for otra in ops[:i]:
            if (
                una["inicio"] == otra["inicio"]
                and una["fin"] == otra["fin"]
                and una["direccion"] == otra["direccion"]
                and una["entrada"] == otra["entrada"]
                and una["stop"] == otra["stop"]
                and una["salida"] == otra["salida"]
                and una["usd"] == otra["usd"]
            ):
                repetidas += 1
                break
    return repetidas


def _medir_mes(mes: str, bloque: Mapping[str, Any], ops: Sequence[Op]) -> list[Medida]:
    punto = Fraction(bloque["precio_por_punto"])
    medidas = []
    for op in ops:
        if op["stop"] is None or op["stop"] == op["entrada"]:
            continue
        entrada = Fraction(op["entrada"]) / punto
        stop = Fraction(op["stop"]) / punto
        salida = Fraction(op["salida"]) / punto
        medidas.append(
            Medida(
                mes=mes,
                dia=op["dia"],
                orden=op["orden"],
                inicio=op["inicio"],
                fin=op["fin"],
                entrada=entrada,
                d=abs(entrada - stop),
                p=(salida - entrada) * op["direccion"],
                usd=op["usd"],
            )
        )
    return medidas


@lru_cache(maxsize=4)
def _sorteos(semilla: int, replicas: int, cuantos_dias: int) -> tuple[tuple[int, ...], ...]:
    """Los índices de día de cada réplica. No dependen de las operaciones, solo de cuántos días."""
    azar = random.Random(semilla)
    todos = []
    for _ in range(replicas):
        todos.append(tuple(azar.randrange(cuantos_dias) for _ in range(cuantos_dias)))
    return tuple(todos)


def _remuestrear(
    valores: Sequence[tuple[str, Fraction]],
    dias: Sequence[str],
    sorteos: Sequence[Sequence[int]],
    percentil_bajo: int,
    percentil_alto: int,
) -> Remuestreo:
    """Percentiles de la media agrupada por días. En enteros sobre denominadores comunes: exacto."""
    comun = math.lcm(*[valor.denominator for _, valor in valores])
    suma = dict.fromkeys(dias, 0)
    cuantas = dict.fromkeys(dias, 0)
    for dia, valor in valores:
        suma[dia] += valor.numerator * (comun // valor.denominator)
        cuantas[dia] += 1
    sumas = [suma[dia] for dia in dias]
    cuentas = [cuantas[dia] for dia in dias]

    con_operaciones = []
    for sorteo in sorteos:
        total, n = 0, 0
        for i in sorteo:
            total += sumas[i]
            n += cuentas[i]
        if n > 0:
            con_operaciones.append((total, n))
    descartadas = len(sorteos) - len(con_operaciones)
    if not con_operaciones:
        return Remuestreo(None, None, descartadas)

    comun_n = math.lcm(*{n for _, n in con_operaciones})
    medias = sorted(total * (comun_n // n) for total, n in con_operaciones)
    bajo = medias[(percentil_bajo * (len(medias) - 1)) // 100]
    alto = medias[(percentil_alto * (len(medias) - 1)) // 100]
    unidad = Fraction(1, comun * comun_n)
    return Remuestreo(bajo * unidad, alto * unidad, descartadas)


def _medianoche(dia: date, huso: ZoneInfo) -> datetime:
    return datetime.combine(dia, time(0, 0), tzinfo=huso).astimezone(UTC)


def _cerradas_antes(ops: Sequence[Medida], instante: datetime) -> int:
    cuantas = 0
    for op in ops:
        if op.fin < instante:
            cuantas += 1
    return cuantas


def _saldos_del_mes(
    ops_del_mes: Sequence[Medida],
    restado: Fraction,
    capital: Fraction,
    riesgo: Fraction,
    huso: ZoneInfo,
) -> list[tuple[Fraction, Fraction]]:
    """Todo saldo que hay que mirar en la cuenta del mes, cada uno con el de corte de su día."""
    ops = sorted(ops_del_mes, key=lambda op: (op.fin, op.orden))
    saldos = [capital]  # saldos[k]: el que queda cuando ya se han sumado las k primeras
    stops = []
    for op in ops:
        saldos.append(saldos[-1] + riesgo * (op.p - restado) / op.d)
        stops.append(riesgo * max(Fraction(1), (op.d + restado) / op.d))

    mirados = []
    for k, op in enumerate(ops):
        empieza_el_dia = _medianoche(op.fin.astimezone(huso).date(), huso)
        corte = saldos[_cerradas_antes(ops, empieza_el_dia)]
        minimo = saldos[k]
        for i, otra in enumerate(ops):
            sin_sumar = i >= k
            if sin_sumar and otra.inicio <= op.fin:
                minimo -= stops[i]
        mirados.append((corte, minimo))
        mirados.append((corte, saldos[k + 1]))

    dia = min(op.inicio for op in ops).astimezone(huso).date()
    ultimo = max(op.fin for op in ops).astimezone(huso).date()
    while dia <= ultimo:
        las_00_00 = _medianoche(dia, huso)
        empezo_el_que_acaba = _medianoche(dia - timedelta(days=1), huso)
        corte = saldos[_cerradas_antes(ops, empezo_el_que_acaba)]
        saldo = saldos[_cerradas_antes(ops, las_00_00)]
        for i, op in enumerate(ops):
            if op.inicio <= las_00_00 <= op.fin:
                saldo -= stops[i]
        mirados.append((corte, saldo))
        dia += timedelta(days=1)
    return mirados


def _mediana(ordenados: Sequence[Fraction]) -> Fraction:
    n = len(ordenados)
    if n % 2 == 1:
        return ordenados[n // 2]
    return (ordenados[n // 2 - 1] + ordenados[n // 2]) / 2


def _en_horario(op: Medida, horario: Mapping[str, Any]) -> bool:
    hora = op.inicio.astimezone(ZoneInfo(horario["huso"])).strftime("%H:%M")
    return any(tramo["desde"] <= hora < tramo["hasta"] for tramo in horario["tramos"])


def _lineas_de_meses(
    meses: Mapping[str, Any], no_validos: Sequence[str], saltados: Sequence[str]
) -> list[str]:
    lineas = []
    for mes in no_validos:
        causas = " | ".join(meses[mes]["causas"])
        lineas.append(
            f"mes que no valió: {mes}; causa: {causas};"
            f" días operados: {meses[mes]['dias_operados']};"
            f" qué faltó, en la declaración, meses.{mes}.que_falto"
        )
    if not no_validos:
        lineas.append("meses que no valieron: ninguno")
    for mes in saltados:
        lineas.append(f"mes saltado: {mes}; motivo: {meses[mes]['motivo']}")
    if not saltados:
        lineas.append("meses saltados: ninguno")
    return lineas


def oraculo(
    raiz: Path, declaracion: Mapping[str, Any], filas: Mapping[str, Sequence[Op]]
) -> tuple[int, list[str]]:
    premisa_nasdaq = _yaml(raiz, "docs/plan/PREMISA-NASDAQ.yaml")
    premisa = _yaml(raiz, "docs/plan/PREMISA-COSTES.yaml")
    medida_2024 = _yaml(raiz, "docs/plan/MEDIDA-COSTES-2024.yaml")
    propios = _yaml(raiz, "docs/plan/META-TECHO-PAREJAS.yaml")["propios"]
    rentabilidad = _yaml(raiz, "knowledge/cases/criterio_fidelidad.yaml")["rentabilidad"]
    perfil = _yaml(raiz, "knowledge/cuentas/ftmo-2step-swing-100k.yaml")["parametros"]

    lista = premisa_nasdaq["meses"]["lista"]
    condiciones = premisa_nasdaq["condiciones"]
    capital = Fraction(condiciones["cuenta_usd"])
    spread = Fraction(condiciones["spread_puntos_del_indice"])
    riesgo_pct = premisa["backtest_del_trader"]["condiciones"]["riesgo_por_operacion_pct"]
    riesgo = capital * Fraction(riesgo_pct) / 100
    n_minimo = rentabilidad["n_minimo"]
    esperanza_minima = Fraction(rentabilidad["esperanza_minima_r"])
    p_bajo = rentabilidad["percentil_remuestreo"]
    p_alto = propios["percentil_alto"]
    techo_no_gana = Fraction(propios["techo_no_gana_si_percentil_alto_por_debajo_de_r"])
    literal_comprobado = medida_2024["cuando_vale"]["comprobado"]
    literal_no_valida = medida_2024["cuando_vale"]["no_valida"]

    meses = declaracion["meses"]
    comprobados = []
    no_validos = []
    saltados = []
    for mes in lista:
        if mes not in meses:
            continue
        if meses[mes]["estado"] == literal_comprobado:
            comprobados.append(mes)
        elif meses[mes]["estado"] == literal_no_valida:
            no_validos.append(mes)
        else:
            saltados.append(mes)

    def con_rotulo(lineas: list[str]) -> list[str]:
        if ENERO not in comprobados:
            return lineas
        rotulo = premisa_nasdaq["meses"]["enero_de_2024"].split(";")[0]
        rotuladas = []
        for linea in lineas:
            if linea.startswith("## "):
                rotuladas.append(linea)
            else:
                rotuladas.append(f"{linea} [{ENERO}: {rotulo}]")
        return rotuladas

    # Los cortes, todos juntos, mes a mes.
    cortes = []
    for mes in comprobados:
        ops = filas[mes]
        fuera = 0
        for fila in ops:
            if fila["stop"] is None or fila["stop"] == fila["entrada"]:
                fuera += 1
        if fuera * 100 > FUERA_MAXIMO_PCT * len(ops):
            cortes.append(
                _no_calcula(
                    "fuera-maximo",
                    f"{mes}: las filas sin stop inicial y las de D igual a 0 pasan de"
                    f" medidas.fuera_maximo; hay que declararlo «{literal_no_valida}»",
                )
            )
        _, ultimo = _primero_y_ultimo(meses[mes], ops)
        if ultimo < _dias_con_velas(mes, meses[mes])[-1]:
            cortes.append(
                _no_calcula(
                    "mes-sin-terminar",
                    f"{mes}: no llega al último día de mercado del mes;"
                    " no se lee nada de él hasta que termine",
                )
            )
        if meses[mes]["filas_identicas"] == SIN_COMPROBAR and _repetidas(ops):
            cortes.append(
                _no_calcula(
                    "filas-identicas",
                    f"{mes}: hay filas idénticas en todo lo que se lee"
                    " y filas_identicas está sin comprobar",
                )
            )
    if cortes:
        return 3, cortes

    medidas_de = {mes: _medir_mes(mes, meses[mes], filas[mes]) for mes in comprobados}

    def basta(algunos: Sequence[str]) -> bool:
        n_de_algunos = 0
        aportan = 0
        for mes in algunos:
            n_de_algunos += len(medidas_de[mes])
            if medidas_de[mes]:
                aportan += 1
        return n_de_algunos >= n_minimo and aportan >= MESES_MINIMOS

    sobran = []
    for i, mes in enumerate(lista):
        anteriores = [otro for otro in lista[:i] if otro in comprobados]
        if mes in meses and basta(anteriores):
            sobran.append(
                _no_calcula(
                    "mes-de-mas",
                    f"{mes}: los meses anteriores de la lista ya bastaban;"
                    " este no tenía que entrar",
                )
            )
    if sobran:
        return 3, sobran

    medidas = [op for mes in comprobados for op in medidas_de[mes]]
    n = len(medidas)
    if not basta(comprobados):
        for mes in lista:
            if mes not in meses:
                return 0, con_rotulo([f"N {n}", f"toca pedir {mes}"])
        return 0, con_rotulo(
            [f"N {n}", "LECTURA: insuficiente", *_lineas_de_meses(meses, no_validos, saltados)]
        )

    # Costes reales: lo que la mediana pase del spread de las condiciones, mes a mes.
    costes = declaracion["costes_reales"]
    medianas: dict[str, Fraction] = {}
    if costes != "sin leer":
        for mes, valor in costes["meses"].items():
            if valor != "no cubre":
                medianas[mes] = Fraction(valor)
    ademas = dict.fromkeys(comprobados, Fraction(0))
    lineas_de_costes = []
    if costes == "sin leer":
        lineas_de_costes.append("sin leer")
    elif not medianas:
        lineas_de_costes.append("leídos, ningún mes cubierto")
    else:
        for mes in comprobados:
            if mes in medianas:
                mediana_del_mes = medianas[mes]
                porque = ""
            else:
                mediana_del_mes = max(medianas.values())
                porque = ", el mayor de los que hay, porque el historial no lo cubre"
            ademas[mes] = max(Fraction(0), mediana_del_mes - spread)
            lineas_de_costes.append(
                f"{mes}: spread mediano {_numero(mediana_del_mes)}{porque};"
                f" se resta además {_numero(ademas[mes])}"
            )

    restado = {}
    for mes in comprobados:
        restado[TAL_CUAL, mes] = ademas[mes]
        restado[MENOS_SPREAD, mes] = spread + ademas[mes]

    # R por riesgo, con los días en orden cronológico y, para comparar, en el de la lista.
    dias_de = {}
    for mes in comprobados:
        primero, ultimo = _primero_y_ultimo(meses[mes], filas[mes])
        con_velas = _dias_con_velas(mes, meses[mes])
        dias_de[mes] = [dia for dia in con_velas if primero <= dia <= ultimo]
    dias = [dia for mes in sorted(comprobados) for dia in dias_de[mes]]
    dias_como_la_lista = [dia for mes in comprobados for dia in dias_de[mes]]

    # D9: de los n^n sorteos posibles, los que solo cogen un dia con operaciones y dias vacios.
    cuantos = len(dias)
    con_algo = len({op.dia for op in medidas})
    sin_nada = (cuantos - con_algo) ** cuantos
    de_uno_solo = con_algo * ((cuantos - con_algo + 1) ** cuantos - sin_nada)
    if 100 * de_uno_solo >= min(p_bajo, 100 - p_alto) * (cuantos**cuantos - sin_nada):
        return 3, [
            _no_calcula(
                "pocos-dias",
                "las operaciones están en tan pocos días que un percentil podría ser el resultado"
                " de un solo día, que no se imprime nunca",
            )
        ]
    sorteos = _sorteos(
        rentabilidad["semilla_remuestreo"], rentabilidad["replicas_remuestreo"], len(dias)
    )

    def lectura(esperanza: Fraction, remuestreo: Remuestreo) -> str:
        bajo, alto = remuestreo.bajo, remuestreo.alto
        if n >= n_minimo and esperanza >= esperanza_minima and bajo is not None and bajo > 0:
            return "gana"
        if esperanza < 0 or (alto is not None and alto < techo_no_gana):
            return "no_gana"
        return "no_concluyente"

    esperanza_de = {}
    remuestreo_de = {}
    lectura_de = {}
    cambia_con_el_orden = False
    for forma in FORMAS:
        erres = [(op.dia, (op.p - restado[forma, op.mes]) / op.d) for op in medidas]
        esperanza = sum((r for _, r in erres), Fraction(0)) / n
        remuestreo = _remuestrear(erres, dias, sorteos, p_bajo, p_alto)
        otro = _remuestrear(erres, dias_como_la_lista, sorteos, p_bajo, p_alto)
        esperanza_de[forma] = esperanza
        remuestreo_de[forma] = remuestreo
        lectura_de[forma] = lectura(esperanza, remuestreo)
        if lectura(esperanza, otro) != lectura_de[forma]:
            cambia_con_el_orden = True
    if cambia_con_el_orden:
        return 3, [
            _no_calcula(
                "orden-de-dias",
                "alguna lectura cambia según el orden en que se juntan los días de los meses,"
                " y ninguna clave lo fija",
            )
        ]

    # La medida y su control.
    sin_stop = 0
    d_cero = 0
    for mes in comprobados:
        for fila in filas[mes]:
            if fila["stop"] is None:
                sin_stop += 1
            elif fila["stop"] == fila["entrada"]:
                d_cero += 1
    casan = 0
    no_casan = 0
    sin_signo = 0
    for op in medidas:
        if op.p == 0:
            sin_signo += 1
        elif (op.p > 0 and op.usd > 0) or (op.p < 0 and op.usd < 0):
            casan += 1
        else:
            no_casan += 1

    lineas = [
        "## La medida",
        f"N {n}; meses: {', '.join(comprobados)}",
        f"fuera de la medida: sin stop inicial {sin_stop}; D igual a 0 {d_cero}",
    ]
    repetidas = sum(_repetidas(filas[mes]) for mes in comprobados)
    if repetidas > 0:
        lineas.append(
            f"filas idénticas a otra de su mes, declaradas órdenes distintas: {repetidas}"
        )
    lineas.append(
        "control (signo de P tal cual frente al del resultado en USD):"
        f" casan {casan}; no casan {no_casan}; sin signo {sin_signo}"
    )
    for mes in comprobados:
        suyo = meses[mes]
        lineas.append(
            f"{mes}: precio por punto {suyo['precio_por_punto']};"
            f" unidad mínima {suyo['unidad_minima']};"
            f" días declarados sin velas {len(suyo['dias_sin_velas']['dias'])}"
        )
    lineas += ["## Costes reales", *lineas_de_costes, "## R por riesgo"]
    for forma in FORMAS:
        remuestreo = remuestreo_de[forma]
        lineas.append(
            f"{forma}: esperanza {_con_signo(esperanza_de[forma])};"
            f" percentil {p_bajo} {_con_signo(remuestreo.bajo)};"
            f" percentil {p_alto} {_con_signo(remuestreo.alto)};"
            f" réplicas descartadas {remuestreo.descartadas}; lectura {lectura_de[forma]}"
        )
    lineas.append("la lectura usa los valores sin redondear")

    # Los límites de cuenta, solo si ganan las dos formas.
    rebajas = []
    lineas.append("## Límites de cuenta")
    if lectura_de[TAL_CUAL] == "gana" and lectura_de[MENOS_SPREAD] == "gana":
        husos = [par["valor"] for par in perfil if par["nombre"] == "firma_huso_corte"]
        huso = ZoneInfo(husos[0])
        tope_diario = Fraction(rentabilidad["perdida_diaria_max"]) * capital
        suelo = capital - Fraction(rentabilidad["perdida_total_max"]) * capital
        for forma in FORMAS:
            falla_d = False
            falla_e = False
            for mes in comprobados:
                if not medidas_de[mes]:
                    continue
                for corte, saldo in _saldos_del_mes(
                    medidas_de[mes], restado[forma, mes], capital, riesgo, huso
                ):
                    if corte - saldo >= tope_diario:
                        falla_d = True
                    if saldo < suelo:
                        falla_e = True
            lineas.append(
                f"{forma}: d) {'falla' if falla_d else 'no falla'};"
                f" e) {'falla' if falla_e else 'no falla'}"
            )
            if falla_d:
                rebajas.append(f"rebaja: falla d) en {forma}")
            if falla_e:
                rebajas.append(f"rebaja: falla e) en {forma}")
        lineas.append(
            "operaciones que no entran en la cuenta (sin stop inicial o con D igual a 0):"
            f" {sin_stop + d_cero}"
        )
    else:
        lineas.append("no se comprueban: las dos formas no dan gana")

    # Meses y avisos.
    lineas.append("## Meses y avisos")
    lineas.extend(_lineas_de_meses(meses, no_validos, saltados))
    vistos_tarde = []
    for mes in comprobados:
        del_trader = meses[mes]["declaracion_del_trader"]
        if del_trader["tarde"] and del_trader["lo_habia_visto"]:
            vistos_tarde.append(mes)
            lineas.append(f"{mes}: el trader reconoció tarde que ya lo había visto")
        elif del_trader["tarde"]:
            lineas.append(f"{mes}: la declaración del trader llegó tarde")
    if declaracion["operativa"]["tarde"]:
        lineas.append("la operativa se escribió después de empezar a operar")
    hubo_caso_tarde = declaracion["caso_no_previsto_tarde"] is not False
    if hubo_caso_tarde:
        lineas.append(
            "hubo un caso no previsto decidido con cifras de R ya leídas;"
            " cuál, en la declaración, caso_no_previsto_tarde"
        )

    # La lectura final.
    caidos_por_el_trader = []
    for mes in no_validos:
        # Fuera de «otra», las causas admitidas son las seis que dependen del trader.
        if any(causa != "otra" for causa in meses[mes]["causas"]):
            caidos_por_el_trader.append(mes)
    if "gana" in lectura_de.values():
        if len(caidos_por_el_trader) > CAIDOS_TOLERADOS:
            rebajas.append(
                "rebaja: más de un mes cayó por algo que depende del trader:"
                f" {', '.join(caidos_por_el_trader)}"
            )
        if vistos_tarde:
            rebajas.append(
                "rebaja: incluye un mes que el trader reconoció tarde haber visto:"
                f" {', '.join(vistos_tarde)}"
            )
        if hubo_caso_tarde:
            rebajas.append("rebaja: hubo un caso no previsto decidido con cifras de R ya leídas")
    if lectura_de[TAL_CUAL] == lectura_de[MENOS_SPREAD]:
        las_dos = lectura_de[TAL_CUAL]
        final = las_dos
    else:
        las_dos = premisa_nasdaq["formas_del_spread"]["lecturas_distintas"]
        final = "no_concluyente"
    if final == "gana" and rebajas:
        final = "no_concluyente"
    if final == "gana" and not medianas:
        final = "gana, PROVISIONAL"
    lineas.append("## Lectura")
    lineas.append(f"las dos formas: {las_dos}")
    lineas.extend(rebajas)
    lineas.append(f"LECTURA: {final}")

    # Lo que se imprime sin lectura.
    lineas.append("## Sin lectura")
    des = sorted(op.d for op in medidas)
    mediana_d = _mediana(des)
    lineas.append(
        f"D en puntos del índice: cuartil inferior {_numero(des[(25 * (n - 1)) // 100])};"
        f" mediana {_numero(mediana_d)};"
        f" cuartil superior {_numero(des[(75 * (n - 1)) // 100])}"
    )
    apalancamiento = declaracion["apalancamiento"]
    if apalancamiento == SIN_COMPROBAR:
        lineas.append("no cabrían por margen: no se calcula, el apalancamiento está sin comprobar")
    else:
        veces = Fraction(apalancamiento.split(":")[1])
        no_caben = 0
        for op in medidas:
            if riesgo / op.d * op.entrada / veces > capital:
                no_caben += 1
        lineas.append(f"no cabrían por margen con apalancamiento {apalancamiento}: {no_caben}")

    media_de_uno_entre_d = sum((1 / op.d for op in medidas), Fraction(0)) / n
    for forma in FORMAS:
        deslizamiento = (esperanza_de[forma] - esperanza_minima) / media_de_uno_entre_d
        linea = (
            f"{forma}: deslizamiento por operación hasta la esperanza mínima,"
            f" en puntos del índice: {_con_signo(deslizamiento)}"
        )
        if deslizamiento < 0:
            linea += "; la esperanza ya está por debajo del mínimo"
        lineas.append(linea)

    primer_comprobado = comprobados[0]
    horario = meses[primer_comprobado]["horario"]
    fuera_de_horario = 0
    for op in medidas:
        if not _en_horario(op, horario):
            fuera_de_horario += 1
    lineas.append(f"fuera del horario declarado de {primer_comprobado}: {fuera_de_horario}")
    con_otro_horario = []
    for mes in comprobados:
        suyo = meses[mes]["horario"]
        if suyo["huso"] != horario["huso"] or suyo["tramos"] != horario["tramos"]:
            con_otro_horario.append(mes)
    if con_otro_horario:
        lineas.append(f"declaran otro horario: {', '.join(con_otro_horario)}")

    for forma in FORMAS:
        con_lote_fijo = [(op.dia, (op.p - restado[forma, op.mes]) / mediana_d) for op in medidas]
        esperanza = sum((r for _, r in con_lote_fijo), Fraction(0)) / n
        remuestreo = _remuestrear(con_lote_fijo, dias, sorteos, p_bajo, p_alto)
        lineas.append(
            f"{forma} con lote fijo: esperanza {_con_signo(esperanza)};"
            f" percentil {p_bajo} {_con_signo(remuestreo.bajo)};"
            f" percentil {p_alto} {_con_signo(remuestreo.alto)};"
            f" réplicas descartadas {remuestreo.descartadas}; sin lectura"
        )
    return 0, con_rotulo(lineas)
