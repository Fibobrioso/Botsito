"""Oráculo de la premisa en NAS100: segunda implementación, directa y sin prisa, para los tests.

Sale de docs/plan/PREMISA-NASDAQ.yaml y de los yaml a los que remite, sin mirar el guion. Recibe una
declaración ya válida y, por mes comprobado, las filas llenadas sueltas; devuelve el código y las
líneas que tienen que salir, sin las de los sha256. Todo en puntos del índice y en `Fraction`.
"""

from __future__ import annotations

import math
import random
import re
from bisect import bisect_left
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
EN_LETRAS = {"uno": 1, "dos": 2, "tres": 3, "cuatro": 4}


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


class Fila(NamedTuple):
    """Una fila llenada, o las de una misma apuesta ya juntas. Los precios, en puntos del índice."""

    mes: str
    dia: str
    orden: int
    inicio: datetime
    fin: datetime
    direccion: int
    entrada: Fraction
    d: Fraction | None  # None: sin stop inicial
    p: Fraction
    usd: Fraction


class Medida(NamedTuple):
    """Una operación con stop inicial y D mayor que el spread de las condiciones."""

    mes: str
    dia: str
    orden: int
    inicio: datetime
    fin: datetime
    entrada: Fraction
    d: Fraction
    p: Fraction


class Remuestreo(NamedTuple):
    bajo: Fraction | None
    alto: Fraction | None
    descartadas: int


class Criterio(NamedTuple):
    nasdaq: Mapping[str, Any]
    lista: Sequence[str]
    capital: Fraction
    spread: Fraction
    riesgo_premisa: str
    riesgos: Sequence[str]
    fuera_maximo_pct: int
    meses_para_gana: int
    meses_para_leer: int
    meses_del_freno: int
    faltan_para_no_pedir: int
    n_minimo: int
    esperanza_minima: Fraction
    percentil_bajo: int
    percentil_alto: int
    techo_no_gana: Fraction
    replicas: int
    semilla: int
    perdida_diaria: Fraction
    perdida_total: Fraction
    comprobado: str
    no_valida: str


@lru_cache(maxsize=32)
def _leer(ruta: Path, contenido: bytes) -> Any:
    # El contenido va en la clave para que un yaml cambiado por un test se vuelva a leer.
    return leer_yaml(ruta)


def _yaml(raiz: Path, relativa: str) -> Any:
    ruta = raiz / relativa
    return _leer(ruta, ruta.read_bytes())


def _cifra(texto: str, patron: str) -> int:
    """Una cifra del criterio que el yaml escribe dentro de una frase, en número o en letras."""
    casa = re.search(patron, texto)
    if casa is None:
        raise ValueError(f"el yaml ya no dice «{patron}»: {texto}")
    dicho = casa.group(1)
    return EN_LETRAS[dicho] if dicho in EN_LETRAS else int(dicho)


def _criterio(raiz: Path) -> Criterio:
    nasdaq = _yaml(raiz, "docs/plan/PREMISA-NASDAQ.yaml")
    premisa = _yaml(raiz, "docs/plan/PREMISA-COSTES.yaml")
    cuando_vale = _yaml(raiz, "docs/plan/MEDIDA-COSTES-2024.yaml")["cuando_vale"]
    propios = _yaml(raiz, "docs/plan/META-TECHO-PAREJAS.yaml")["propios"]
    rentabilidad = _yaml(raiz, "knowledge/cases/criterio_fidelidad.yaml")["rentabilidad"]

    def valor(escrito: str) -> str:
        """Lo que está escrito, o lo que hay en la clave de PREMISA-COSTES.yaml que nombra."""
        if not escrito.startswith("premisa "):
            return escrito
        nodo = premisa
        for clave in escrito.removeprefix("premisa ").split("."):
            nodo = nodo[clave]
        return str(nodo)

    lectura = nasdaq["lectura"]
    return Criterio(
        nasdaq=nasdaq,
        lista=nasdaq["meses"]["lista"],
        capital=Fraction(nasdaq["condiciones"]["cuenta_usd"]),
        spread=Fraction(nasdaq["condiciones"]["spread_puntos_del_indice"]),
        riesgo_premisa=valor(nasdaq["condiciones"]["riesgo_por_operacion"]),
        riesgos=[valor(r) for r in nasdaq["limites_de_cuenta"]["riesgos_que_se_prueban_pct"]],
        fuera_maximo_pct=_cifra(nasdaq["medidas"]["fuera_maximo"], r"pasan del (\d+) %"),
        meses_para_gana=_cifra(lectura["gana"], r"al menos (\w+) meses comprobados"),
        meses_para_leer=_cifra(lectura["insuficiente"], r"menos de (\w+) comprobados"),
        meses_del_freno=_cifra(lectura["freno"]["cuando"], r"los (\w+) primeros meses"),
        faltan_para_no_pedir=_cifra(lectura["dos_que_faltan"], r"en cuanto (\w+) meses"),
        n_minimo=rentabilidad["n_minimo"],
        esperanza_minima=Fraction(rentabilidad["esperanza_minima_r"]),
        percentil_bajo=rentabilidad["percentil_remuestreo"],
        percentil_alto=propios["percentil_alto"],
        techo_no_gana=Fraction(propios["techo_no_gana_si_percentil_alto_por_debajo_de_r"]),
        replicas=rentabilidad["replicas_remuestreo"],
        semilla=rentabilidad["semilla_remuestreo"],
        perdida_diaria=Fraction(rentabilidad["perdida_diaria_max"]),
        perdida_total=Fraction(rentabilidad["perdida_total_max"]),
        comprobado=cuando_vale["comprobado"],
        no_valida=cuando_vale["no_valida"],
    )


def leer_precios(
    entrada: str, stop: str, salida: str, unidad_minima: str
) -> tuple[tuple[Fraction | None, Fraction | None, Fraction | None], int]:
    """Los tres precios leídos sin el ruido de los decimales, y en cuántas celdas lo había."""
    unidad = Fraction(unidad_minima)
    margen = unidad / 1_000_000
    con_ruido = 0

    def leer(celda: str) -> Fraction | None:
        nonlocal con_ruido
        if not celda.strip():
            return None
        escrito = Fraction(celda.strip())
        multiplo = round(escrito / unidad) * unidad
        if abs(escrito - multiplo) > margen:
            return escrito
        con_ruido += multiplo != escrito
        return multiplo

    leidos = (leer(entrada), leer(stop), leer(salida))
    return leidos, con_ruido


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


def _primero_y_ultimo(bloque: Mapping[str, Any], filas: Sequence[Fila]) -> tuple[str, str]:
    """Lo que abarque más entre lo que el trader dice que grabó y las filas del libro."""
    primero = bloque["grabado"]["primero"]
    ultimo = bloque["grabado"]["ultimo"]
    for fila in filas:
        primero = min(primero, fila.dia)
        ultimo = max(ultimo, fila.dia)
    return primero, ultimo


def _en_puntos(mes: str, bloque: Mapping[str, Any], ops: Sequence[Op]) -> list[Fila]:
    punto = Fraction(bloque["precio_por_punto"])
    filas = []
    for op in ops:
        entrada = Fraction(op["entrada"]) / punto
        filas.append(
            Fila(
                mes=mes,
                dia=op["dia"],
                orden=op["orden"],
                inicio=op["inicio"],
                fin=op["fin"],
                direccion=op["direccion"],
                entrada=entrada,
                d=None if op["stop"] is None else abs(entrada - Fraction(op["stop"]) / punto),
                p=(Fraction(op["salida"]) / punto - entrada) * op["direccion"],
                usd=Fraction(op["usd"]),
            )
        )
    return filas


def _juntar(ops: Sequence[Op], filas: Sequence[Fila]) -> list[Fila]:
    """Una operación por apuesta: la peor salida, el último instante, la suma y el primer sitio."""
    apuestas: dict[tuple[Any, ...], list[Fila]] = {}
    for op, fila in zip(ops, filas, strict=True):
        misma = (op["inicio"], op["direccion"], op["entrada"], op["stop"])
        apuestas.setdefault(misma, []).append(fila)
    juntas = []
    for suyas in apuestas.values():
        juntas.append(
            suyas[0]._replace(
                orden=min(fila.orden for fila in suyas),
                fin=max(fila.fin for fila in suyas),
                p=min(fila.p for fila in suyas),
                usd=sum((fila.usd for fila in suyas), Fraction(0)),
            )
        )
    return juntas


def _las_medidas(operaciones: Sequence[Fila], spread: Fraction) -> list[Medida]:
    return [
        Medida(op.mes, op.dia, op.orden, op.inicio, op.fin, op.entrada, op.d, op.p)
        for op in operaciones
        if op.d is not None and op.d > spread
    ]


def _pocos_dias(medidas: Sequence[Medida], dias: Sequence[str], c: Criterio) -> bool:
    """De los m^m sorteos posibles con alguna operación, los que las traen todas de un solo día."""
    m = len(dias)
    k = len({op.dia for op in medidas})
    todos: int = m**m
    sin_nada: int = (m - k) ** m
    de_uno_solo: int = k * ((m - k + 1) ** m - sin_nada)
    extremo = min(c.percentil_bajo, 100 - c.percentil_alto)
    return 100 * de_uno_solo >= extremo * (todos - sin_nada)


@lru_cache(maxsize=8)
def _sorteos(semilla: int, replicas: int, cuantos_dias: int) -> tuple[tuple[int, ...], ...]:
    """Los índices de día de cada réplica. No dependen de las operaciones, solo de cuántos días."""
    azar = random.Random(semilla)
    todos = []
    for _ in range(replicas):
        todos.append(tuple(azar.randrange(cuantos_dias) for _ in range(cuantos_dias)))
    return tuple(todos)


def _remuestrear(
    valores: Sequence[tuple[str, Fraction]], dias: Sequence[str], c: Criterio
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
    for sorteo in _sorteos(c.semilla, c.replicas, len(dias)):
        n = sum([cuentas[i] for i in sorteo])
        if n > 0:
            con_operaciones.append((sum([sumas[i] for i in sorteo]), n))
    descartadas = c.replicas - len(con_operaciones)
    if not con_operaciones:
        return Remuestreo(None, None, descartadas)

    comun_n = math.lcm(*{n for _, n in con_operaciones})
    medias = sorted(total * (comun_n // n) for total, n in con_operaciones)
    bajo = medias[(c.percentil_bajo * (len(medias) - 1)) // 100]
    alto = medias[(c.percentil_alto * (len(medias) - 1)) // 100]
    unidad = Fraction(1, comun * comun_n)
    return Remuestreo(bajo * unidad, alto * unidad, descartadas)


def _leer_forma(
    medidas: Sequence[Medida], dias: Sequence[str], restado: Mapping[str, Fraction], c: Criterio
) -> tuple[Fraction, Remuestreo, str]:
    """Esperanza, percentiles y lectura de una forma del spread."""
    erres = [(op.dia, (op.p - restado[op.mes]) / op.d) for op in medidas]
    esperanza = sum((r for _, r in erres), Fraction(0)) / len(erres)
    remuestreo = _remuestrear(erres, dias, c)
    bajo, alto = remuestreo.bajo, remuestreo.alto
    aportan = len({op.mes for op in medidas})
    if (
        aportan >= c.meses_para_gana
        and len(medidas) >= c.n_minimo
        and esperanza >= c.esperanza_minima
        and bajo is not None
        and bajo > 0
    ):
        return esperanza, remuestreo, "gana"
    if esperanza < 0 or (alto is not None and alto < c.techo_no_gana):
        return esperanza, remuestreo, "no_gana"
    return esperanza, remuestreo, "no_concluyente"


def _hay_comision(costes: Any) -> bool:
    return "comision" in costes and Fraction(costes["comision"]) != 0


def _medianas(costes: Any) -> dict[str, Fraction]:
    """El spread mediano de cada mes que el historial cubre, también de los que no se miden."""
    if costes == "sin leer" or "sin_via" in costes:
        return {}
    return {mes: Fraction(v) for mes, v in costes["meses"].items() if v != "no cubre"}


def _se_resta_ademas(
    meses: Sequence[str], medianas: Mapping[str, Fraction], spread: Fraction
) -> dict[str, Fraction]:
    ademas = {}
    for mes in meses:
        mediana = medianas.get(mes, max(medianas.values(), default=Fraction(0)))
        ademas[mes] = max(Fraction(0), mediana - spread)
    return ademas


def _por_forma(ademas: Mapping[str, Fraction], spread: Fraction) -> dict[str, dict[str, Fraction]]:
    return {
        TAL_CUAL: dict(ademas),
        MENOS_SPREAD: {mes: spread + mas for mes, mas in ademas.items()},
    }


def _medianoche(dia: date, huso: ZoneInfo) -> datetime:
    return datetime.combine(dia, time(0, 0), tzinfo=huso).astimezone(UTC)


def _peores_del_mes(
    ops_del_mes: Sequence[Medida], restado: Fraction, huso: ZoneInfo
) -> tuple[Fraction, Fraction]:
    """(La mayor caída desde el saldo de corte de su día, el menor saldo), en R desde el capital."""
    ops = sorted(ops_del_mes, key=lambda op: (op.fin, op.orden))
    fines = [op.fin for op in ops]
    saldos = [Fraction(0)]  # saldos[k]: el que queda cuando ya se han sumado las k primeras
    stops = []
    for op in ops:
        saldos.append(saldos[-1] + (op.p - restado) / op.d)
        stops.append(max(Fraction(1), (op.d + restado) / op.d))

    mirados = []
    for k, op in enumerate(ops):
        empieza_el_dia = _medianoche(op.fin.astimezone(huso).date(), huso)
        corte = saldos[bisect_left(fines, empieza_el_dia)]
        minimo = saldos[k]
        for i in range(k, len(ops)):  # las que aún no se han sumado, ella incluida
            if ops[i].inicio <= op.fin:
                minimo -= stops[i]
        mirados.append((corte, minimo))
        mirados.append((corte, saldos[k + 1]))

    dia = min(op.inicio for op in ops).astimezone(huso).date()
    ultimo = fines[-1].astimezone(huso).date()
    while dia <= ultimo:
        las_00_00 = _medianoche(dia, huso)
        empezo_el_que_acaba = _medianoche(dia - timedelta(days=1), huso)
        corte = saldos[bisect_left(fines, empezo_el_que_acaba)]
        cerradas = bisect_left(fines, las_00_00)
        saldo = saldos[cerradas]
        for i in range(cerradas, len(ops)):
            if ops[i].inicio <= las_00_00:
                saldo -= stops[i]
        mirados.append((corte, saldo))
        dia += timedelta(days=1)
    return max(corte - saldo for corte, saldo in mirados), min(saldo for _, saldo in mirados)


def _lineas_de_limites(
    raiz: Path,
    medidas: Sequence[Medida],
    restado: Mapping[str, Mapping[str, Fraction]],
    c: Criterio,
) -> list[str]:
    perfil = _yaml(raiz, "knowledge/cuentas/ftmo-2step-swing-100k.yaml")["parametros"]
    huso = ZoneInfo(next(par["valor"] for par in perfil if par["nombre"] == "firma_huso_corte"))
    de_cada_mes: dict[str, list[Medida]] = {}
    for op in medidas:
        de_cada_mes.setdefault(op.mes, []).append(op)
    peores = {
        forma: [_peores_del_mes(ops, restado[forma][mes], huso) for mes, ops in de_cada_mes.items()]
        for forma in FORMAS
    }

    lineas = []
    caben = []
    for pct in c.riesgos:
        riesgo = c.capital * Fraction(pct) / 100
        fallan = []
        for forma in FORMAS:
            if any(riesgo * caida >= c.perdida_diaria * c.capital for caida, _ in peores[forma]):
                fallan.append(f"falla d) en {forma}")
            suelo = c.capital - c.perdida_total * c.capital
            if any(c.capital + riesgo * menor < suelo for _, menor in peores[forma]):
                fallan.append(f"falla e) en {forma}")
        if fallan:
            lineas.append(f"riesgo {pct} %: no cabe; {'; '.join(fallan)}")
        else:
            lineas.append(f"riesgo {pct} %: cabe")
            caben.append(pct)
    if not caben:
        lineas.append("no cabe con ninguno: no se migra, aunque la lectura sea gana")
    elif len(c.riesgos) > 1 and caben == [min(c.riesgos, key=Fraction)]:
        lineas.append(
            "solo cabe con el menor: el riesgo no baja por esta cifra; lo decide un ADR propio"
        )
    return lineas


def _suma_en_dolares(
    filas: Sequence[Fila], ademas: Mapping[str, Fraction], spread: Fraction
) -> Fraction:
    """Fila a fila, sin juntar las de una misma apuesta y también las que no se miden."""
    suma = Fraction(0)
    for fila in filas:
        suma += fila.usd
        if abs(fila.p) > spread:
            suma -= (spread + ademas[fila.mes]) * abs(fila.usd / fila.p)
    return suma


def _mediana(ordenados: Sequence[Fraction]) -> Fraction:
    n = len(ordenados)
    if n % 2 == 1:
        return ordenados[n // 2]
    return (ordenados[n // 2 - 1] + ordenados[n // 2]) / 2


def _en_horario(op: Medida, horario: Mapping[str, Any]) -> bool:
    hora = op.inicio.astimezone(ZoneInfo(horario["huso"])).strftime("%H:%M")
    return any(tramo["desde"] <= hora < tramo["hasta"] for tramo in horario["tramos"])


def oraculo(
    raiz: Path,
    declaracion: Mapping[str, Any],
    filas: Mapping[str, Sequence[Op]],
    modo: str,
    con_ruido: Mapping[str, int] | None = None,
) -> tuple[int, list[str]]:
    """El código y las líneas que tienen que salir. `con_ruido`: mes -> celdas con ruido."""
    if modo not in ("freno", "lectura"):
        raise ValueError(f"no hay modo «{modo}»")
    c = _criterio(raiz)
    meses = declaracion["meses"]
    costes = declaracion["costes_reales"]
    comprobados = []
    no_validos = []
    saltados = []
    sin_declarar = []
    for mes in c.lista:
        if mes not in meses:
            sin_declarar.append(mes)
        elif meses[mes]["estado"] == c.comprobado:
            comprobados.append(mes)
        elif meses[mes]["estado"] == c.no_valida:
            no_validos.append(mes)
        else:
            saltados.append(mes)
    ya_faltan = len(no_validos) + len(saltados) >= c.faltan_para_no_pedir

    # Lo que no necesita abrir ningún libro.
    salida_del_freno = None
    if declaracion["freno"] != "sin mirar":
        salida_del_freno = declaracion["freno"]["salida"]
    comision_sin_programar = _no_calcula(
        "comision",
        "la comisión de costes_reales es distinta de 0, y este comando no lleva programada la "
        "fórmula de costes_reales.comision",
    )
    if salida_del_freno == "para":
        return 3, [
            _no_calcula(
                "medida-terminada",
                "el freno dijo para: la medida terminó como no_gana y no se lee ni se declara"
                " nada más",
            )
        ]
    if modo == "freno":
        if salida_del_freno == "sigue":
            return 3, [
                _no_calcula("freno-ya-mirado", "el freno ya se miró, y se mira una sola vez")
            ]
        no_toca = None
        if ya_faltan:
            no_toca = "faltan dos meses de la lista: el freno ya no se mira, toca la lectura"
        elif not sin_declarar:
            no_toca = "los cuatro meses están declarados: el freno ya no se mira, toca la lectura"
        elif len(comprobados) < c.meses_del_freno:
            no_toca = "todavía no hay dos meses comprobados"
        if no_toca is not None:
            return 3, [_no_calcula("freno-no-toca", no_toca)]
        if _hay_comision(costes):
            return 3, [comision_sin_programar]

    # Los libros: las filas sueltas, y las de una misma apuesta juntas.
    sueltas_de = {}
    operaciones_de = {}
    medidas_de = {}
    for mes in comprobados:
        sueltas_de[mes] = _en_puntos(mes, meses[mes], filas[mes])
        operaciones_de[mes] = _juntar(filas[mes], sueltas_de[mes])
        medidas_de[mes] = _las_medidas(operaciones_de[mes], c.spread)

    # Los cortes, todos juntos, mes a mes.
    cortes = []
    dias_de = {}
    for mes in comprobados:
        cuantas = len(operaciones_de[mes])
        fuera = cuantas - len(medidas_de[mes])
        if fuera * 100 > c.fuera_maximo_pct * cuantas:
            cortes.append(
                _no_calcula(
                    "fuera-maximo",
                    f"{mes}: las filas sin stop inicial y las de D que no pasa del spread pasan de"
                    f" medidas.fuera_maximo; hay que declararlo «{c.no_valida}»",
                )
            )
        primero, ultimo = _primero_y_ultimo(meses[mes], sueltas_de[mes])
        con_velas = _dias_con_velas(mes, meses[mes])
        if ultimo < con_velas[-1]:
            cortes.append(
                _no_calcula(
                    "mes-sin-terminar",
                    f"{mes}: no llega al último día de mercado del mes;"
                    " no se lee nada de él hasta que termine",
                )
            )
        dias_de[mes] = [dia for dia in con_velas if primero <= dia <= ultimo]
    if cortes:
        return 3, cortes

    def juntos(algunos: Sequence[str]) -> tuple[list[Medida], list[str]]:
        """Las operaciones medidas de unos meses y sus días de mercado, en orden cronológico."""
        medidas = [op for mes in algunos for op in medidas_de[mes]]
        return medidas, [dia for mes in sorted(algunos) for dia in dias_de[mes]]

    medianas = _medianas(costes)
    aportan = [mes for mes in comprobados if medidas_de[mes]]

    if modo == "freno":
        los_del_freno = aportan[: c.meses_del_freno]
        if len(los_del_freno) < c.meses_del_freno:
            return 3, [
                _no_calcula(
                    "freno-no-toca",
                    "todavía no hay dos meses comprobados que aporten operaciones medidas",
                )
            ]
        posteriores = c.lista[c.lista.index(los_del_freno[-1]) + 1 :]
        if any(mes in comprobados or mes in no_validos for mes in posteriores):
            return 3, [
                _no_calcula(
                    "freno-tarde", "ya hay un mes posterior declarado: el freno ya no se mira"
                )
            ]
        medidas, dias = juntos(los_del_freno)
        restado = _por_forma(_se_resta_ademas(los_del_freno, medianas, c.spread), c.spread)
        para = (
            len(medidas) >= c.n_minimo
            and not _pocos_dias(medidas, dias, c)
            and all(_leer_forma(medidas, dias, restado[f], c)[2] == "no_gana" for f in FORMAS)
        )
        if para:
            return 0, [f"N {len(medidas)}", "FRENO: para"]
        return 0, [
            f"N {len(medidas)}",
            "FRENO: sigue",
            "sigue no quiere decir nada bueno ni malo; el mes siguiente se pide igual, y el"
            " trader no espera a esta palabra para empezarlo",
        ]

    def con_rotulo(lineas: Sequence[str]) -> list[str]:
        if ENERO not in comprobados:
            return list(lineas)
        rotulo = c.nasdaq["meses"]["enero_de_2024"].split(";")[0]
        return [x if x.startswith("## ") else f"{x} [{ENERO}: {rotulo}]" for x in lineas]

    def lineas_de_meses(antes_de_leer: bool) -> list[str]:
        lineas = []
        for mes in no_validos:
            linea = f"mes que no valió: {mes}; causa: {' | '.join(meses[mes]['causas'])}"
            if not antes_de_leer:
                linea += (
                    f"; días operados: {meses[mes]['dias_operados']};"
                    f" qué faltó, en la declaración, meses.{mes}.que_falto"
                )
            lineas.append(linea)
        if not no_validos:
            lineas.append("meses que no valieron: ninguno")
        for mes in saltados:
            lineas.append(f"mes saltado: {mes}; motivo: {meses[mes]['motivo']}")
        if not saltados:
            lineas.append("meses saltados: ninguno")
        if ya_faltan and sin_declarar:
            lineas.append(f"meses que ya no se piden: {', '.join(sin_declarar)}")
        return lineas

    medidas, dias = juntos(comprobados)
    n = len(medidas)
    if sin_declarar and not ya_faltan:
        return 0, con_rotulo(
            [
                f"N {n}",
                f"meses comprobados: {', '.join(comprobados) or 'ninguno'}",
                *lineas_de_meses(antes_de_leer=True),
                f"toca pedir {sin_declarar[0]}",
            ]
        )
    if len(aportan) < c.meses_para_leer or n < c.n_minimo or _pocos_dias(medidas, dias, c):
        return 0, con_rotulo(
            [f"N {n}", "LECTURA: insuficiente", *lineas_de_meses(antes_de_leer=False)]
        )
    if _hay_comision(costes):
        return 3, [comision_sin_programar]
    if costes == "sin leer":
        return 3, [
            _no_calcula(
                "costes-sin-leer",
                "los costes de US100.cash están sin leer y no hay escrito de Aleks de que no hay"
                " vía: la lectura no se lanza",
            )
        ]

    # La medida y su control, que mira fila a fila.
    sueltas = [fila for mes in comprobados for fila in sueltas_de[mes]]
    operaciones = [op for mes in comprobados for op in operaciones_de[mes]]
    sin_stop = sum(1 for op in operaciones if op.d is None)
    d_corta = len(operaciones) - sin_stop - n
    sin_llenar = sum(meses[mes]["filas_sin_llenar"] for mes in comprobados)
    de_otro_mes = sum(meses[mes]["filas_de_otro_mes"] for mes in comprobados)
    casan = 0
    no_casan = 0
    sin_signo = 0
    for fila in sueltas:
        if fila.d is None or fila.d <= c.spread:
            continue
        if fila.p == 0:
            sin_signo += 1
        elif fila.p * fila.usd > 0:
            casan += 1
        else:
            no_casan += 1
    lineas = [
        "## La medida",
        f"N {n}; meses: {', '.join(comprobados)}",
        f"fuera de la medida: sin stop inicial {sin_stop}; D que no pasa del spread {d_corta};"
        f" filas de órdenes sin llenar {sin_llenar}; filas de otro mes {de_otro_mes}",
        "control, fila a fila (signo de P tal cual frente al del resultado en USD):"
        f" casan {casan}; no casan {no_casan}; sin signo {sin_signo}",
    ]
    for mes in comprobados:
        suyo = meses[mes]
        lineas.append(
            f"{mes}: precio por punto {suyo['precio_por_punto']};"
            f" unidad mínima {suyo['unidad_minima']};"
            f" días declarados sin velas {len(suyo['dias_sin_velas']['dias'])}"
        )
    ruido = con_ruido or {}
    limpiadas = [f"{mes}, {ruido[mes]}" for mes in comprobados if ruido.get(mes, 0) > 0]
    if limpiadas:
        lineas.append(
            "celdas de precio leídas como el múltiplo más cercano de la unidad mínima, por el"
            f" ruido de sus decimales: {'; '.join(limpiadas)}"
        )

    # Costes reales: lo que la mediana pase del spread de las condiciones, mes a mes.
    ademas = _se_resta_ademas(comprobados, medianas, c.spread)
    restado = _por_forma(ademas, c.spread)
    lineas.append("## Costes reales")
    if "sin_via" in costes:
        lineas.append("sin vía para leerlos")
    elif not medianas:
        lineas.append("leídos, ningún mes cubierto")
    else:
        for mes in comprobados:
            if mes in medianas:
                dicho = _numero(medianas[mes])
            else:
                dicho = (
                    f"{_numero(max(medianas.values()))}, el mayor de los que hay, porque el"
                    " historial no lo cubre"
                )
            lineas.append(f"{mes}: spread mediano {dicho}; se resta además {_numero(ademas[mes])}")

    # R por riesgo.
    lineas.append("## R por riesgo")
    esperanza_de = {}
    lectura_de = {}
    for forma in FORMAS:
        esperanza, remuestreo, lectura = _leer_forma(medidas, dias, restado[forma], c)
        esperanza_de[forma] = esperanza
        lectura_de[forma] = lectura
        lineas.append(
            f"{forma}: esperanza {_con_signo(esperanza)};"
            f" percentil {c.percentil_bajo} {_con_signo(remuestreo.bajo)};"
            f" percentil {c.percentil_alto} {_con_signo(remuestreo.alto)};"
            f" réplicas descartadas {remuestreo.descartadas}; lectura {lectura}"
        )
    lineas.append("la lectura usa los valores sin redondear")

    # Los límites de cuenta se contestan aparte: no tocan la lectura.
    lineas.append("## Límites de cuenta")
    lineas.extend(_lineas_de_limites(raiz, medidas, restado, c))
    lineas.append(
        "operaciones que no entran en la cuenta (sin stop inicial o con D que no pasa del"
        f" spread): {sin_stop + d_corta}"
    )

    # Meses y avisos.
    lineas.append("## Meses y avisos")
    lineas.extend(lineas_de_meses(antes_de_leer=False))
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
    rebajas = []
    if "gana" in lectura_de.values():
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
        las_dos = c.nasdaq["formas_del_spread"]["lecturas_distintas"]
        final = "no_concluyente"
    if final == "gana":
        if _suma_en_dolares(sueltas, ademas, c.spread) <= 0:
            rebajas.append(
                "rebaja: la suma de los resultados en USD, menos el spread, no es mayor que 0"
            )
        if rebajas:
            final = "no_concluyente"
        elif not medianas:
            final = "gana, PROVISIONAL"
    lineas.append("## Lectura")
    if len(aportan) < c.meses_para_gana:
        lineas.append(
            "no puede salir gana: menos de tres meses comprobados que aporten operaciones medidas"
        )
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
        riesgo = c.capital * Fraction(c.riesgo_premisa) / 100
        no_caben = 0
        for op in medidas:
            if riesgo / op.d * op.entrada / veces > c.capital:
                no_caben += 1
        lineas.append(f"no cabrían por margen con apalancamiento {apalancamiento}: {no_caben}")

    media_de_uno_entre_d = sum((1 / op.d for op in medidas), Fraction(0)) / n
    for forma in FORMAS:
        deslizamiento = (esperanza_de[forma] - c.esperanza_minima) / media_de_uno_entre_d
        linea = (
            f"{forma}: deslizamiento por operación hasta la esperanza mínima,"
            f" en puntos del índice: {_con_signo(deslizamiento)}"
        )
        if deslizamiento < 0:
            linea += "; la esperanza ya está por debajo del mínimo"
        lineas.append(linea)

    primer_comprobado = comprobados[0]
    horario = meses[primer_comprobado]["horario"]
    fuera_de_horario = sum(1 for op in medidas if not _en_horario(op, horario))
    lineas.append(f"fuera del horario declarado de {primer_comprobado}: {fuera_de_horario}")
    con_otro_horario = []
    for mes in comprobados:
        suyo = meses[mes]["horario"]
        if suyo["huso"] != horario["huso"] or suyo["tramos"] != horario["tramos"]:
            con_otro_horario.append(mes)
    if con_otro_horario:
        lineas.append(f"declaran otro horario: {', '.join(con_otro_horario)}")

    for forma in FORMAS:
        con_lote_fijo = [(op.dia, (op.p - restado[forma][op.mes]) / mediana_d) for op in medidas]
        esperanza = sum((r for _, r in con_lote_fijo), Fraction(0)) / n
        remuestreo = _remuestrear(con_lote_fijo, dias, c)
        lineas.append(
            f"{forma} con lote fijo: esperanza {_con_signo(esperanza)};"
            f" percentil {c.percentil_bajo} {_con_signo(remuestreo.bajo)};"
            f" percentil {c.percentil_alto} {_con_signo(remuestreo.alto)};"
            f" réplicas descartadas {remuestreo.descartadas}; sin lectura"
        )
    return 0, con_rotulo(lineas)
