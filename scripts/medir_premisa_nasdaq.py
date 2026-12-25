"""La medida del backtest del trader en NAS100, con su lectura (ADR-0102, punto 5; ADR-0103; R4.11).

Ramas `trabajo/comando-premisa-nasdaq` (docs/validation/COMANDO-PREMISA-NASDAQ.md) y
`trabajo/enmienda-premisa-nasdaq`. Escrito y probado con libros inventados, antes de que llegue
ningún libro del trader.

QUÉ MIDE: sobre todos los meses comprobados juntos, la R de cada operación (P entre D) en dos formas
del spread, tal cual y restándolo; su esperanza y dos percentiles por remuestreo por días de
mercado; la lectura de cada forma y la final, con sus rebajas; y, aparte y sin tocar la lectura, si
los límites de cuenta d) y e) caben con cada riesgo que se prueba. Lo que va sin lectura se imprime
aparte.

LOS DOS MODOS se piden por su nombre. `freno` mira, una sola vez, los dos primeros meses comprobados
que aportan operaciones medidas, y solo dice N y «para» o «sigue». `lectura` da N y qué mes toca
pedir mientras falten meses por declarar; con todos declarados, o en cuanto los que faltan ya no
dejan que salga gana, da la única lectura, o insuficiente.

LO QUE EL COMANDO NO SABE: que un mes que ya no se pide estaba entregado (ese se termina de
comprobar y se declara antes de lanzar la lectura), ni que el freno se está relanzando. Para ver
que el freno sale igual byte a byte se lanza con su misma declaración y con `--raiz` en un árbol
del commit de entonces: la salida lleva el sha256 de los ficheros del criterio enteros, y otra
rama puede haber tocado alguno.

QUÉ ES UNA OPERACIÓN: las filas de una misma apuesta son una sola, salvo para el control del signo y
para la suma en dólares, que van fila a fila. Una orden sin llenar y una fila de otro mes quedan
fuera y contadas; una D que no pasa del spread, también. Si una sin llenar repite otra llenada y no
se declara así, para: puede ser una posición que sigue abierta.

EL CRITERIO no vive aquí: ninguna cifra suya está en este guion. Sale, bajo la raíz que llega por
argumento, de `docs/plan/PREMISA-NASDAQ.yaml` y de lo que ese fichero nombra en
`docs/plan/PREMISA-COSTES.yaml`, `docs/plan/MEDIDA-COSTES-2024.yaml`,
`docs/plan/META-TECHO-PAREJAS.yaml`, `knowledge/cases/criterio_fidelidad.yaml`,
`knowledge/spec/parametros.yaml` y `knowledge/cuentas/ftmo-2step-swing-100k.yaml`. Lo que vive
dentro de una frase se saca con un patrón estricto (`FRASES`); si la frase no casa, para. Las reglas
que están en prosa van programadas aquí: por eso `medir` también para si PREMISA-NASDAQ.yaml no es,
byte a byte, el texto del que se escribieron (`REGLAS`).

LA DECLARACIÓN es un yaml que escribe la rama de entrada ANTES de leer ninguna fila. Claves exactas
en cada mapa: ni falta ni sobra ninguna, y lo que no se sabe se escribe. Los números van entre
comillas; las citas tienen que estar tal cual en su fuente, un .md de docs/validation o de
docs/encargos. El ejemplo mínimo, inventado, que da N 0 y el primer mes que toca pedir:

    declarado_el: "2027-01-10"       # el día de ESTA versión de la declaración
    rama: trabajo/entrada-inventada
    operativa: sin escribir          # o {cita, fuente, tarde: true o false}; obligatoria con libros
    meses: {}                        # los de la lista, en su orden; solo un saltado puede ir con
                                     # alguno anterior sin declarar
    freno: sin mirar                 # o {salida: sigue o para, cita, fuente}, lo que dijo
    caso_no_previsto_tarde: false    # o un texto que dice cuál
    apalancamiento: sin comprobar    # o "1:N", el de la plataforma en la cuenta
    costes_reales: sin leer          # o {sin_via: {cita, fuente}}, el escrito de Aleks;
                                     # o {cita, fuente, comision: "0", meses: {mes: "1.9"}}, con
                                     # todos los de la lista y los de fuera que hagan falta;
                                     # cada mes, su mediana en puntos del índice o `no cubre`;
                                     # la mediana, de un mes terminado antes de declarado_el

Cada mes es uno de estos tres bloques (el ejemplo completo está en el informe de la rama):

    "2024-07":
      estado: comprobado
      declaracion_del_trader: {cita: ..., fuente: ..., lo_habia_visto: false, tarde: true}
      libro: {ruta: "C:/inventado/julio.xlsx", sha256: "<64 hex en minúscula>"}  # tal como lo da
                                     # la plataforma, y no en otro mes con la misma pestaña
      pestana: hoja-inventada
      cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
      filas: 71                      # todas las de la pestaña bajo la cabecera, y de ellas:
      filas_de_otro_mes: 0           # las de un día que no es de este mes, o sin dateStart
      filas_sin_llenar: 0            # las de este mes sin salida ni resultado, vacíos o a 0
      filas_sin_llenar_repetidas: 0  # de esas, las que repiten otra llenada (inicio, dirección,
                                     # entrada y stop) y se vio o se dijo que se cancelaron
      grabado: {primero: "2024-07-01", ultimo: "2024-07-31"}
      dias_sin_velas: {dataset: inventado-2024-07, dias: ["2024-07-04"]}
      unidad_minima: "0.01"          # el escalón del precio, en el precio del libro. Un precio
                                     # a una millonésima de él o menos de un múltiplo suyo se
                                     # lee como ese múltiplo (`precio_sin_ruido`)
      precio_por_punto: "1"          # cuánto precio del libro es un punto: 1, 10, 0.1...
      horario: {huso: Europe/Madrid, tramos: [{desde: "09:30", hasta: "12:00"}]}
      temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
    "2024-04":
      estado: no válida
      que_falto: "texto libre, que no se imprime"
      dias_operados: 12              # no más que los del mes, o `sin comprobar`
      causas: [sesiones sin grabar o sin voz, otra]
    "2024-08":
      estado: saltado
      motivo: ya operado o recorrido
      declaracion_del_trader: {cita: ..., fuente: ..., lo_habia_visto: true, tarde: false}

USO (nada sale de `__file__` ni del directorio de trabajo; un `--libro` por cada mes comprobado, con
la misma ruta absoluta que declara):

    uv run python scripts/medir_premisa_nasdaq.py --modo <freno o lectura> --raiz <repo> \\
        --declaracion <yaml> --libro 2024-07=<ruta> --libro 2024-04=<ruta>

SALE con 0 si da un resultado (la palabra del freno; el cálculo entero; solo N y qué mes toca pedir;
o insuficiente), con 2 ante el primer error y con 3 si no calcula, y dice por qué: el freno ya dijo
para, no toca ese modo, los costes están sin leer, la comisión no es 0, o un mes no se puede medir.
Ningún libro se abre antes de que la declaración entera pase, y ni el 2 ni el 3 llevan filas, cifras
ni recuentos.

Si en el cálculo entero se quitó ruido de algún precio, una línea dice de qué mes y en cuántas
celdas; sin ruido no sale.

NUNCA IMPRIME el R, el precio, la fecha ni el resultado de una operación o de un día, ni la
esperanza o los percentiles de un mes solo; tampoco dentro de un error: un mensaje nombra la clave,
el mes y la regla, nunca el valor recibido, y de una excepción solo su tipo. Tampoco los textos
libres de la declaración, ni qué mes o qué día falla un límite de cuenta.
"""

from __future__ import annotations

import argparse
import calendar
import hashlib
import math
import posixpath
import re
import sys
import zipfile
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, NoReturn, cast
from xml.etree import ElementTree as ET
from zoneinfo import ZoneInfo

from botsito.cases.criterio_fidelidad import (
    BASE_SALDO_CORTE,
    PosicionCerrada,
    cargar_criterio,
    remuestreo_por_dias,
)
from botsito.comun.husos import HusoDesconocidoError, huso_canonico
from botsito.comun.yaml_estricto import cargar_yaml, leer_yaml
from botsito.config.registro import cargar_registro
from botsito.corpus.libro import filas_de_los_dias
from botsito.corpus.libros import Lectura, declaracion_de, sha256_de
from botsito.engine.perfil_cuenta import cargar_perfil

NASDAQ = Path("docs") / "plan" / "PREMISA-NASDAQ.yaml"
COSTES = Path("docs") / "plan" / "PREMISA-COSTES.yaml"
MEDIDA = Path("docs") / "plan" / "MEDIDA-COSTES-2024.yaml"
META = Path("docs") / "plan" / "META-TECHO-PAREJAS.yaml"
FIDELIDAD = Path("knowledge") / "cases" / "criterio_fidelidad.yaml"
PARAMETROS = Path("knowledge") / "spec" / "parametros.yaml"
PERFIL = Path("knowledge") / "cuentas" / "ftmo-2step-swing-100k.yaml"
CRITERIO = (NASDAQ, COSTES, MEDIDA, META, FIDELIDAD, PARAMETROS, PERFIL)

CALCULO, ERROR, NO_CALCULA = 0, 2, 3
POR_CIENTO = 100
CUARTILES = (25, 75)
PALABRAS = {"una": 1, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4}
EN_LETRA = {numero: palabra for palabra, numero in PALABRAS.items()}
ENERO = "2024-01"  # el mes del que habla meses.enero_de_2024: ninguna clave lo dice en AAAA-MM
FORMAS = ("tal_cual", "menos_spread")
LETRAS = ("d", "e")

# Cada frase del criterio de la que sale algo, por su clave en PREMISA-NASDAQ.yaml. Casan enteras.
FRASES = {
    "medidas.fuera_maximo": (
        r"si entre las de sin stop inicial y las de D igual a 0 pasan del (\d+) % de las filas del "
        r"mes, el mes es no válida"
    ),
    "medidas.control": (
        r"en cada mes, una fila llenada, con stop inicial y con D mayor que "
        r"condiciones\.spread_puntos_del_indice no casa si su P pasa de ese spread en valor "
        r"absoluto y su signo no es el de su resultado en USD; se mira fila a fila, antes de "
        r"medidas\.misma_apuesta; si no casan más de (\w+) y son más que el porcentaje de "
        r"medidas\.fuera_maximo sobre esas filas, el comando para antes de imprimir nada y se "
        r"sigue si_el_comando_para"
    ),
    "lectura.meses_que_no_valieron": (
        r"junto a la lectura se listan los que cayeron, con su causa y los días que llevaban "
        r"operados \(se nombran así, ([^()]+?), y ([^()]+); cualquier otra se declara como otra\), "
        r"y los saltados por ya operados o recorridos; los dos cuentan igual para dos_que_faltan"
    ),
    "lectura.sobre": r"todos los meses comprobados juntos, y nunca con menos de (\w+)",
    "lectura.cuando": (
        r"una sola vez, cuando los (\w+) meses de la lista están declarados \((.+?), (.+?) o "
        r"(.+?)\), o antes si se cumple dos_que_faltan"
    ),
    "lectura.freno.cuando": (
        r"una sola vez, con los (\w+) primeros meses comprobados de la lista que aporten "
        r"operaciones medidas, .+"
    ),
    "lectura.freno.si_sigue": r"(no quiere decir nada bueno ni malo), y se dice así(; .+)",
    "lectura.dos_que_faltan": (
        r"en cuanto (\w+) meses de la lista han caído o se han saltado ya no puede salir gana y no "
        r"se piden más; .+"
    ),
    "lectura.insuficiente": (
        r"no quedan meses por pedir y, además, o hay menos de (\w+) comprobados que aporten "
        r"operaciones medidas o N es menor que rentabilidad n_minimo; solo se da N"
    ),
    "lectura.gana": (
        r"al menos (\w+) meses comprobados que aporten operaciones medidas, N al menos "
        r"rentabilidad n_minimo, esperanza al menos rentabilidad esperanza_minima_r y percentil "
        r"rentabilidad percentil_remuestreo mayor que 0"
    ),
    "medidas.comision": r"(\d+), salvo lo de costes_reales",
    "costes_reales.mientras_no_este_leido": r"una lectura gana es «([^«»]+)»; .+",
    "formas_del_spread.lecturas_distintas": r"no_concluyente, .+",
    "meses.enero_de_2024": r"([^;]+); se dice junto a cualquier cifra que lo incluya",
    "hereda_de_medida_2024.columnas": (
        r"las de medida_2024 columnas, y además (\w+), el instante de la salida"
    ),
}
# Las que dicen el mismo número de meses que lectura.sobre.
COMO_SOBRE = ("lectura.insuficiente", "lectura.freno.cuando")
REMITE = "premisa "  # así empieza un valor que está en PREMISA-COSTES.yaml

# El PREMISA-NASDAQ.yaml del que se escribieron las reglas en prosa de este guion. Si el yaml se
# enmienda, se relee el guion entero con él y solo entonces se cambia.
REGLAS = "b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c"

FRENO, LECTURA = "freno", "lectura"
MODOS = (FRENO, LECTURA)
PARA, SIGUE = "para", "sigue"

SIN_COMPROBAR = "sin comprobar"
SIN_LEER = "sin leer"
SIN_VIA = "sin_via"
SIN_ESCRIBIR = "sin escribir"
SIN_MIRAR = "sin mirar"
NO_CUBRE = "no cubre"
OTRA = "otra"
MOTIVO_SALTADO = "ya operado o recorrido"  # el único de lectura.meses_que_no_valieron
FIN_DEL_DIA = "24:00"

DIA = re.compile(r"\d{4}-\d{2}-\d{2}", re.ASCII)
MES = re.compile(r"\d{4}-(0[1-9]|1[0-2])", re.ASCII)
SHA256 = re.compile(r"[0-9a-f]{64}", re.ASCII)
NUMERO = re.compile(r"\d+(\.\d+)?", re.ASCII)
CON_SIGNO = re.compile(r"-?\d+(\.\d+)?", re.ASCII)
APALANCAMIENTO = re.compile(r"1:(\d+(\.\d+)?)", re.ASCII)
HORA = re.compile(r"([01]\d|2[0-3]):[0-5]\d", re.ASCII)
CELDA = re.compile(r"[+-]?\d+(\.\d+)?([eE][+-]?\d{1,3})?", re.ASCII)

# Donde el repo guarda lo que escribe el trader y lo que se mide. Lo demás no vale de fuente: ni el
# corpus, ni los datos, ni un caso, que solo se abre por su puerta (ADR-0033).
CARPETAS_DE_FUENTES = (("docs", "validation"), ("docs", "encargos"))
EXPOSICIONES = Path("docs") / "validation" / "HOLDOUT-EXPOSICIONES.md"
PRIMERO = "primero se comprueban la declaración y la escala de los precios"
MARGEN_DEL_RUIDO = Fraction("0.000001")  # de `unidad_minima`: hasta aquí, incluido, es ruido
ABIERTA = "puede ser una posición que sigue abierta (remuestreo.mes_sin_terminar)"

CLAVES_RAIZ = (
    "declarado_el",
    "rama",
    "operativa",
    "meses",
    "freno",
    "caso_no_previsto_tarde",
    "apalancamiento",
    "costes_reales",
)
CLAVES_COMPROBADO = (
    "estado",
    "declaracion_del_trader",
    "libro",
    "pestana",
    "cabeceras",
    "filas",
    "filas_de_otro_mes",
    "filas_sin_llenar",
    "filas_sin_llenar_repetidas",
    "grabado",
    "dias_sin_velas",
    "unidad_minima",
    "precio_por_punto",
    "horario",
    "temporalidades",
)
CLAVES_DE_FILAS = tuple(clave for clave in CLAVES_COMPROBADO if clave.startswith("filas"))
CLAVES_NO_VALIDA = ("estado", "que_falto", "dias_operados", "causas")
CLAVES_SALTADO = ("estado", "motivo", "declaracion_del_trader")
CLAVES_TRADER = ("cita", "fuente", "lo_habia_visto", "tarde")


class Parada(ValueError):  # noqa: N818  # el nombre es el del diseño
    """Código 2: el primer error. El texto nombra dónde y la regla, nunca un valor recibido."""

    def __init__(self, ident: str, texto: str) -> None:
        super().__init__(texto)
        self.ident = ident
        self.texto = texto


def _parada(ident: str, donde: str, regla: str) -> Parada:
    return Parada(ident, f"{donde}: {regla}")


def _linea_no_calcula(ident: str, texto: str) -> str:
    return f"NO CALCULA [{ident}]: {texto}"


# --------------------------------------------------------------------------- el criterio


@dataclass(frozen=True)
class Criterio:
    """Lo que sale de los siete yaml. Nada de esto se escribe en el guion."""

    lista: tuple[str, ...]
    spread: Fraction  # puntos del índice
    capital: Fraction  # USD
    riesgo: Fraction  # USD por operación, el de las condiciones
    riesgos: tuple[tuple[str, Fraction], ...]  # los que se prueban: su texto, en %, y los USD
    diaria: Fraction  # fracción del capital
    total: Fraction  # fracción del capital
    n_minimo: int
    minima: Fraction  # R
    replicas: int
    semilla: int
    p_bajo: int
    p_alto: int
    alto_minimo: Fraction  # R
    orden: tuple[str, ...]  # sin `insuficiente`
    huso_datos: str
    huso_corte: ZoneInfo
    columnas: tuple[str, ...]  # fecha, dirección, entrada, stop, salida e instante de la salida
    compra: str
    venta: str
    comprobado: str
    no_valida: str
    saltado: str
    causas: tuple[str, ...]
    tope_fuera: int  # por ciento
    tope_sin_casar: int  # filas de un mes
    minimo_meses: int  # que aportan, para leer y para mirar el freno
    meses_para_gana: int  # que aportan
    tope_faltan: int  # con tantos caídos o saltados no se piden más
    si_sigue: str
    provisional: str
    lecturas_distintas: str
    rotulo_enero: str
    shas: tuple[tuple[str, str], ...]


def _casar(clave: str, frase: Any) -> tuple[str, ...]:
    casa = re.fullmatch(FRASES[clave], frase) if isinstance(frase, str) else None
    if casa is not None:
        return casa.groups()
    raise _parada("criterio/frase", clave, "la frase no casa con su patrón")


def _cuantos(clave: str, palabra: str) -> int:
    if palabra not in PALABRAS:
        raise _parada("criterio/frase", clave, "la frase no dice un número que se sepa leer")
    return PALABRAS[palabra]


def _fraccion_de(valor: Any) -> Fraction:
    return Fraction(str(valor))


def _entero_de(valor: Any) -> int:
    return int(str(valor))


def _porcentaje(valor: Any, premisa: Any) -> str:
    """Con el texto que trae su yaml: el de PREMISA-NASDAQ, o el de la clave de la premisa a la que
    remite."""
    texto = str(valor)
    if not texto.startswith(REMITE):
        return texto
    for clave in texto.removeprefix(REMITE).split("."):
        premisa = premisa[clave]
    return str(premisa)


def cargar_el_criterio(raiz: Path) -> Criterio:
    """Los siete yaml, bajo la raíz que llega por argumento, con sus frases y sus cruces."""
    try:
        shas = tuple((ruta.name, sha256_de(raiz / ruta)) for ruta in CRITERIO)
        nq = leer_yaml(raiz / NASDAQ)
        premisa = leer_yaml(raiz / COSTES)
        medida = leer_yaml(raiz / MEDIDA)
        meta = leer_yaml(raiz / META)
        rentabilidad = cargar_criterio(raiz).rentabilidad
        registro = cargar_registro(raiz / PARAMETROS)
        perfil = cargar_perfil(raiz / PERFIL)
        if rentabilidad is None:
            raise KeyError("rentabilidad")
        lista = tuple(str(mes) for mes in nq["meses"]["lista"])
        if not all(MES.fullmatch(mes) for mes in lista):
            raise ValueError("lista")
        frases = {
            "medidas.fuera_maximo": nq["medidas"]["fuera_maximo"],
            "medidas.control": nq["medidas"]["control"],
            "lectura.meses_que_no_valieron": nq["lectura"]["meses_que_no_valieron"],
            "lectura.sobre": nq["lectura"]["sobre"],
            "lectura.cuando": nq["lectura"]["cuando"],
            "lectura.freno.cuando": nq["lectura"]["freno"]["cuando"],
            "lectura.freno.si_sigue": nq["lectura"]["freno"]["si_sigue"],
            "lectura.dos_que_faltan": nq["lectura"]["dos_que_faltan"],
            "lectura.insuficiente": nq["lectura"]["insuficiente"],
            "lectura.gana": nq["lectura"]["gana"],
            "medidas.comision": nq["medidas"]["comision"],
            "costes_reales.mientras_no_este_leido": nq["costes_reales"]["mientras_no_este_leido"],
            "formas_del_spread.lecturas_distintas": nq["formas_del_spread"]["lecturas_distintas"],
            "meses.enero_de_2024": nq["meses"]["enero_de_2024"],
            "hereda_de_medida_2024.columnas": nq["hereda_de_medida_2024"]["columnas"],
        }
        orden = [str(clave) for clave in nq["lectura"]["orden"]]
        comision = _fraccion_de(nq["condiciones"]["comision"])
        spread = _fraccion_de(nq["condiciones"]["spread_puntos_del_indice"])
        capital = _fraccion_de(nq["condiciones"]["cuenta_usd"])
        riesgo = _fraccion_de(_porcentaje(nq["condiciones"]["riesgo_por_operacion"], premisa))
        a_prueba = nq["limites_de_cuenta"]["riesgos_que_se_prueban_pct"]
        porcentajes = {
            texto: _fraccion_de(texto) for texto in (_porcentaje(x, premisa) for x in a_prueba)
        }
        columnas = medida["columnas"]
        del_lector = (
            str(columnas["fecha"]),
            str(columnas["direccion"]["columna"]),
            str(columnas["entrada"]),
            str(columnas["stop_inicial"]),
            str(columnas["salida"]),
        )
        compra = str(columnas["direccion"]["compra"])
        venta = str(columnas["direccion"]["venta"])
        comprobado = str(medida["cuando_vale"]["comprobado"])
        no_valida = str(medida["cuando_vale"]["no_valida"])
        p_alto = _entero_de(meta["propios"]["percentil_alto"])
        alto_minimo = _fraccion_de(
            meta["propios"]["techo_no_gana_si_percentil_alto_por_debajo_de_r"]
        )
        huso_datos = registro.texto("huso_operativa")
        base = registro.opcion("firma_base_perdida_diaria")
        saldo_del_perfil = Fraction(perfil.decimal("saldo_inicial_cuenta"))
        huso_corte = perfil.huso_corte()
    except Exception as exc:
        raise _parada(
            "criterio/leer", "el criterio", f"no se puede leer bajo la raíz ({type(exc).__name__})"
        ) from None

    casadas = {clave: _casar(clave, frases[clave]) for clave in FRASES}
    primeras, ultima = casadas["lectura.meses_que_no_valieron"]
    causas = (*primeras.split(", "), ultima)
    if len(set(causas)) != len(causas) or not all(causa.strip() for causa in causas):
        raise _parada(
            "criterio/frase", "lectura.meses_que_no_valieron", "una causa va vacía o repetida"
        )
    minimo_meses = _cuantos("lectura.sobre", *casadas["lectura.sobre"])
    for clave in COMO_SOBRE:
        if _cuantos(clave, *casadas[clave]) != minimo_meses:
            raise _parada("criterio/frase", clave, "no dice el mismo número que lectura.sobre")
    todos, *estados = casadas["lectura.cuando"]
    if _cuantos("lectura.cuando", todos) != len(lista) or estados[:2] != [comprobado, no_valida]:
        raise _parada(
            "criterio/frase",
            "lectura.cuando",
            "no dice cuántos meses tiene meses.lista, o no nombra los estados de medida_2024",
        )
    meses_para_gana = _cuantos("lectura.gana", *casadas["lectura.gana"])
    tope_faltan = _cuantos("lectura.dos_que_faltan", *casadas["lectura.dos_que_faltan"])
    if len(lista) - tope_faltan >= meses_para_gana:
        raise _parada(
            "criterio/frase",
            "lectura.dos_que_faltan",
            "con esos meses de menos todavía puede salir gana",
        )
    if _fraccion_de(casadas["medidas.comision"][0]) != comision or comision != 0:
        raise _parada(
            "criterio/frase",
            "medidas.comision",
            "tiene que ser igual a condiciones.comision, y las dos nulas",
        )
    if sorted(orden) != sorted(("insuficiente", "gana", "no_gana", "no_concluyente")):
        raise _parada("criterio/frase", "lectura.orden", "no son las cuatro lecturas")
    if base != BASE_SALDO_CORTE:
        raise _parada(
            "criterio/base-diaria",
            "firma_base_perdida_diaria",
            "la regla de limites_de_cuenta solo describe el saldo de corte",
        )
    if capital != saldo_del_perfil:
        raise _parada(
            "criterio/capital",
            "condiciones.cuenta_usd",
            "no es igual al saldo inicial del perfil de cuenta",
        )
    return Criterio(
        lista=lista,
        spread=spread,
        capital=capital,
        riesgo=capital * riesgo / POR_CIENTO,
        riesgos=tuple((texto, capital * pct / POR_CIENTO) for texto, pct in porcentajes.items()),
        diaria=Fraction(rentabilidad.perdida_diaria_max),
        total=Fraction(rentabilidad.perdida_total_max),
        n_minimo=rentabilidad.n_minimo,
        minima=Fraction(rentabilidad.esperanza_minima_r),
        replicas=rentabilidad.replicas_remuestreo,
        semilla=rentabilidad.semilla_remuestreo,
        p_bajo=rentabilidad.percentil_remuestreo,
        p_alto=p_alto,
        alto_minimo=alto_minimo,
        orden=tuple(clave for clave in orden if clave != "insuficiente"),
        huso_datos=huso_datos,
        huso_corte=huso_corte,
        columnas=(*del_lector, *casadas["hereda_de_medida_2024.columnas"]),
        compra=compra,
        venta=venta,
        comprobado=comprobado,
        no_valida=no_valida,
        saltado=estados[-1],
        causas=causas,
        tope_fuera=int(casadas["medidas.fuera_maximo"][0]),
        tope_sin_casar=_cuantos("medidas.control", *casadas["medidas.control"]),
        minimo_meses=minimo_meses,
        meses_para_gana=meses_para_gana,
        tope_faltan=tope_faltan,
        si_sigue="".join(casadas["lectura.freno.si_sigue"]),
        provisional=casadas["costes_reales.mientras_no_este_leido"][0],
        lecturas_distintas=str(frases["formas_del_spread.lecturas_distintas"]),
        rotulo_enero=casadas["meses.enero_de_2024"][0],
        shas=shas,
    )


# --------------------------------------------------------------------------- la declaración


@dataclass(frozen=True)
class Cita:
    donde: str
    cita: str
    fuente: str


@dataclass(frozen=True)
class DelTrader:
    cita: Cita
    lo_habia_visto: bool
    tarde: bool


@dataclass(frozen=True)
class Operativa:
    cita: Cita
    tarde: bool


@dataclass(frozen=True)
class Comprobado:
    mes: str
    trader: DelTrader
    ruta: str
    sha256: str
    pestana: str
    cabeceras: tuple[str, ...]
    filas: int
    de_otro_mes: int  # de esas filas
    sin_llenar: int  # de esas filas
    repetidas: int  # de las sin llenar
    primero: str
    ultimo: str
    sin_velas: tuple[str, ...]
    unidad: Fraction  # precio del libro
    punto: Fraction  # precio del libro
    escala: str  # las dos anteriores, con el texto que se declaró
    huso: str
    tramos: tuple[tuple[str, str], ...]
    temporalidades: tuple[str, ...]


@dataclass(frozen=True)
class NoValida:
    mes: str
    dias_operados: str
    causas: tuple[str, ...]


@dataclass(frozen=True)
class Saltado:
    mes: str
    trader: DelTrader


@dataclass(frozen=True)
class Freno:
    """Lo que dijo el freno cuando se miró."""

    salida: str
    cita: Cita


@dataclass(frozen=True)
class CostesLeidos:
    cita: Cita
    comision: Fraction
    medianas: Mapping[str, Fraction | None]  # None: el historial no lo cubre


@dataclass(frozen=True)
class CostesSinVia:
    """El escrito de Aleks: no hay vía para leerlos."""

    cita: Cita


@dataclass(frozen=True)
class Declaracion:
    operativa: Operativa | None
    meses: Mapping[str, Comprobado | NoValida | Saltado]
    freno: Freno | None  # None: sin mirar
    caso_tarde: bool
    apalancamiento: str | None  # tal como se declara; None: sin comprobar
    costes: CostesLeidos | CostesSinVia | None  # None: sin leer

    def comprobados(self) -> list[Comprobado]:
        return [m for m in self.meses.values() if isinstance(m, Comprobado)]

    def faltan(self) -> int:
        """Los que han caído o se han saltado."""
        return len(self.meses) - len(self.comprobados())

    def citas(self) -> list[Cita]:
        """Todas, en el orden en que se comprueban."""
        salida = [self.operativa.cita] if self.operativa is not None else []
        for m in self.meses.values():
            if isinstance(m, Comprobado | Saltado):
                salida.append(m.trader.cita)
        if self.freno is not None:
            salida.append(self.freno.cita)
        if self.costes is not None:
            salida.append(self.costes.cita)
        return salida


def leer_documento(ruta: Path) -> tuple[Any, str]:
    """La declaración y el sha256 de los mismos bytes, leídos una sola vez."""
    try:
        datos = ruta.read_bytes()
        return cargar_yaml(datos.decode("utf-8")), hashlib.sha256(datos).hexdigest()
    except Exception as exc:
        raise _parada(
            "declaracion/leer", "la declaración", f"no se puede leer ({type(exc).__name__})"
        ) from None


def _mapa(valor: Any, claves: Sequence[str], donde: str) -> dict[str, Any]:
    if not isinstance(valor, dict) or set(valor) != set(claves):
        raise _parada(
            "declaracion/forma",
            donde,
            f"es un mapa con estas claves y ninguna más: {_juntos(claves)}",
        )
    return valor


def _juntos(textos: Sequence[str]) -> str:
    return ", ".join(textos)


def _es_texto(valor: Any) -> bool:
    return isinstance(valor, str) and bool(valor.strip())


def _texto(valor: Any, ident: str, donde: str) -> str:
    if not _es_texto(valor):
        raise _parada(ident, donde, "tiene que ser un texto, y no vacío")
    return str(valor)


def _si_no(valor: Any, donde: str) -> bool:
    if not isinstance(valor, bool):
        raise _parada("declaracion/forma", donde, "tiene que ser true o false")
    return valor


def _es_entero(valor: Any) -> bool:
    return isinstance(valor, int) and not isinstance(valor, bool) and valor >= 0


def _es_dia(valor: Any) -> bool:
    if not isinstance(valor, str) or DIA.fullmatch(valor) is None:
        return False
    try:
        date.fromisoformat(valor)
    except ValueError:
        return False
    return True


def _positivo(valor: Any, donde: str) -> Fraction:
    if isinstance(valor, str) and NUMERO.fullmatch(valor):
        x = Fraction(Decimal(valor))
        if x > 0:
            return x
    raise _parada("declaracion/unidad", donde, "es un número mayor que cero, entre comillas")


def _cita(bloque: Mapping[str, Any], donde: str) -> Cita:
    return Cita(
        donde,
        _texto(bloque["cita"], "declaracion/cita", f"{donde}.cita"),
        _texto(bloque["fuente"], "declaracion/fuente", f"{donde}.fuente"),
    )


def _del_trader(valor: Any, donde: str) -> DelTrader:
    bloque = _mapa(valor, CLAVES_TRADER, donde)
    return DelTrader(
        cita=_cita(bloque, donde),
        lo_habia_visto=_si_no(bloque["lo_habia_visto"], f"{donde}.lo_habia_visto"),
        tarde=_si_no(bloque["tarde"], f"{donde}.tarde"),
    )


def _operativa(valor: Any) -> Operativa | None:
    donde = "operativa"
    if isinstance(valor, dict):
        bloque = _mapa(valor, ("cita", "fuente", "tarde"), donde)
        return Operativa(_cita(bloque, donde), _si_no(bloque["tarde"], f"{donde}.tarde"))
    if valor != SIN_ESCRIBIR:
        raise _parada("declaracion/operativa", donde, f"es un mapa o el texto «{SIN_ESCRIBIR}»")
    return None


def dias_naturales(mes: str) -> list[str]:
    anio, numero_de_mes = (int(parte) for parte in mes.split("-"))
    ultimo = calendar.monthrange(anio, numero_de_mes)[1]
    return [date(anio, numero_de_mes, dia).isoformat() for dia in range(1, ultimo + 1)]


def _es_laborable(dia: str) -> bool:
    return date.fromisoformat(dia).weekday() < calendar.SATURDAY


def dias_de_mercado(mes: str, sin_velas: Collection[str]) -> list[str]:
    """Los del mes entero: de lunes a viernes, menos los que no tienen ninguna vela."""
    return [dia for dia in dias_naturales(mes) if _es_laborable(dia) and dia not in sin_velas]


def _libro(valor: Any, donde: str) -> tuple[str, str]:
    libro = _mapa(valor, ("ruta", "sha256"), donde)
    ruta = _texto(libro["ruta"], "declaracion/libro", f"{donde}.ruta")
    if not _es_absoluta(ruta):
        raise _parada("declaracion/libro", f"{donde}.ruta", "tiene que ser absoluta")
    sha = libro["sha256"]
    if not isinstance(sha, str) or SHA256.fullmatch(sha) is None:
        raise _parada("declaracion/libro", f"{donde}.sha256", "no es un sha256 en minúscula")
    return ruta, sha


def _es_absoluta(ruta: str) -> bool:
    # las dos, para que dé lo mismo en Windows y en la CI
    return PureWindowsPath(ruta).is_absolute() or PurePosixPath(ruta).is_absolute()


def _cabeceras(valor: Any, donde: str, crit: Criterio) -> tuple[str, ...]:
    if (
        not isinstance(valor, list)
        or not all(_es_texto(cabecera) for cabecera in valor)
        or len(valor) != len(crit.columnas) + 1
        or tuple(valor[:-1]) != crit.columnas
        or len(set(valor)) != len(valor)
    ):
        raise _parada(
            "declaracion/cabeceras",
            donde,
            "son las columnas del criterio, en su orden, y al final la del control",
        )
    return tuple(valor)


def _grabado(valor: Any, donde: str, mes: str) -> tuple[str, str]:
    grabado = _mapa(valor, ("primero", "ultimo"), donde)
    naturales = dias_naturales(mes)
    for clave in ("primero", "ultimo"):
        if not _es_dia(grabado[clave]) or grabado[clave] not in naturales:
            raise _parada("declaracion/dias", f"{donde}.{clave}", "no es un día de ese mes")
    if grabado["primero"] > grabado["ultimo"]:
        raise _parada("declaracion/dias", donde, "el primero va después del último")
    return grabado["primero"], grabado["ultimo"]


def _sin_velas(valor: Any, donde: str, mes: str) -> tuple[str, ...]:
    bloque = _mapa(valor, ("dataset", "dias"), donde)
    _texto(bloque["dataset"], "declaracion/dias", f"{donde}.dataset")
    dias = bloque["dias"]
    laborables = dias_de_mercado(mes, ())
    if (
        not isinstance(dias, list)
        or not all(_es_dia(dia) and dia in laborables for dia in dias)
        or len(set(dias)) != len(dias)
    ):
        raise _parada(
            "declaracion/dias",
            f"{donde}.dias",
            "es una lista de días de ese mes, de lunes a viernes y sin repetir",
        )
    if len(dias) == len(laborables):
        raise _parada("declaracion/dias", f"{donde}.dias", "no deja ningún día de mercado")
    return tuple(dias)


def _horario(valor: Any, donde: str) -> tuple[str, tuple[tuple[str, str], ...]]:
    ident = "declaracion/horario"
    horario = _mapa(valor, ("huso", "tramos"), donde)
    try:
        huso = huso_canonico(horario["huso"]).key
    except HusoDesconocidoError:
        raise _parada(ident, f"{donde}.huso", "no es un nombre IANA exacto") from None
    if not isinstance(horario["tramos"], list) or not horario["tramos"]:
        raise _parada(ident, f"{donde}.tramos", "es una lista no vacía")
    tramos: list[tuple[str, str]] = []
    for valor_tramo in horario["tramos"]:
        tramo = _mapa(valor_tramo, ("desde", "hasta"), f"{donde}.tramos")
        desde, hasta = tramo["desde"], tramo["hasta"]
        if (
            not isinstance(desde, str)
            or not isinstance(hasta, str)
            or HORA.fullmatch(desde) is None
            or (hasta != FIN_DEL_DIA and HORA.fullmatch(hasta) is None)
            or desde >= hasta
        ):
            raise _parada(
                ident, f"{donde}.tramos", "cada tramo va de HH:MM a HH:MM, dentro de un día"
            )
        tramos.append((desde, hasta))
    return huso, tuple(tramos)


def _temporalidades(valor: Any, donde: str) -> tuple[str, ...]:
    claves = ("sesgo", "liquidez", "caja")
    bloque = _mapa(valor, claves, donde)
    return tuple(
        _texto(bloque[clave], "declaracion/temporalidades", f"{donde}.{clave}") for clave in claves
    )


def _mes_comprobado(mes: str, valor: Any, crit: Criterio) -> Comprobado:
    en = f"meses.{mes}"
    bloque = _mapa(valor, CLAVES_COMPROBADO, en)
    trader = _del_trader(bloque["declaracion_del_trader"], f"{en}.declaracion_del_trader")
    if trader.lo_habia_visto and not trader.tarde:
        raise _parada(
            "declaracion/trader",
            f"{en}.declaracion_del_trader",
            "dijo a tiempo que ya lo había visto: ese mes se salta",
        )
    ruta, sha = _libro(bloque["libro"], f"{en}.libro")
    pestana = _texto(bloque["pestana"], "declaracion/libro", f"{en}.pestana")
    cabeceras = _cabeceras(bloque["cabeceras"], f"{en}.cabeceras", crit)
    for clave in CLAVES_DE_FILAS:
        if not _es_entero(bloque[clave]):
            raise _parada("declaracion/forma", f"{en}.{clave}", "es un entero, cero o más")
    llenadas = bloque["filas"] - bloque["filas_de_otro_mes"] - bloque["filas_sin_llenar"]
    if llenadas < 0:
        raise _parada(
            "declaracion/forma",
            f"{en}.filas",
            "son todas, y las de otro mes y las que no se llenaron no pueden ser más",
        )
    if bloque["filas_sin_llenar_repetidas"] > bloque["filas_sin_llenar"]:
        raise _parada(
            "declaracion/forma",
            f"{en}.filas_sin_llenar_repetidas",
            "son de las que no se llenaron, y no pueden ser más",
        )
    primero, ultimo = _grabado(bloque["grabado"], f"{en}.grabado", mes)
    sin_velas = _sin_velas(bloque["dias_sin_velas"], f"{en}.dias_sin_velas", mes)
    if llenadas == 0 and not any(
        primero <= dia <= ultimo for dia in dias_de_mercado(mes, sin_velas)
    ):
        raise _parada(
            "declaracion/dias",
            f"{en}.grabado",
            "sin filas llenadas, no abarca ningún día de mercado",
        )
    unidad = _positivo(bloque["unidad_minima"], f"{en}.unidad_minima")
    punto = _positivo(bloque["precio_por_punto"], f"{en}.precio_por_punto")
    if {str(n).rstrip("0") for n in punto.as_integer_ratio()} != {"1"}:
        raise _parada("declaracion/unidad", f"{en}.precio_por_punto", "no es una potencia de diez")
    huso, tramos = _horario(bloque["horario"], f"{en}.horario")
    return Comprobado(
        mes=mes,
        trader=trader,
        ruta=ruta,
        sha256=sha,
        pestana=pestana,
        cabeceras=cabeceras,
        filas=bloque["filas"],
        de_otro_mes=bloque["filas_de_otro_mes"],
        sin_llenar=bloque["filas_sin_llenar"],
        repetidas=bloque["filas_sin_llenar_repetidas"],
        primero=primero,
        ultimo=ultimo,
        sin_velas=sin_velas,
        unidad=unidad,
        punto=punto,
        escala=(
            f"precio por punto {bloque['precio_por_punto']}; "
            f"unidad mínima {bloque['unidad_minima']}"
        ),
        huso=huso,
        tramos=tramos,
        temporalidades=_temporalidades(bloque["temporalidades"], f"{en}.temporalidades"),
    )


def _mes_no_valida(mes: str, valor: Any, crit: Criterio) -> NoValida:
    en = f"meses.{mes}"
    bloque = _mapa(valor, CLAVES_NO_VALIDA, en)
    _texto(bloque["que_falto"], "declaracion/forma", f"{en}.que_falto")
    dias = bloque["dias_operados"]
    if dias != SIN_COMPROBAR and not (_es_entero(dias) and dias <= len(dias_naturales(mes))):
        raise _parada(
            "declaracion/forma",
            f"{en}.dias_operados",
            f"es un entero, no mayor que los días del mes, o «{SIN_COMPROBAR}»",
        )
    causas = bloque["causas"]
    admitidas = (*crit.causas, OTRA)
    if (
        not isinstance(causas, list)
        or not causas
        or not all(isinstance(causa, str) and causa in admitidas for causa in causas)
        or len(set(causas)) != len(causas)
    ):
        raise _parada(
            "declaracion/causa",
            f"{en}.causas",
            f"es una lista no vacía, sin repetir, con las causas del criterio u «{OTRA}»",
        )
    return NoValida(mes, str(dias), tuple(causas))


def _mes_saltado(mes: str, valor: Any) -> Saltado:
    en = f"meses.{mes}"
    bloque = _mapa(valor, CLAVES_SALTADO, en)
    if bloque["motivo"] != MOTIVO_SALTADO:
        raise _parada("declaracion/motivo", f"{en}.motivo", "no es el único motivo admitido")
    trader = _del_trader(bloque["declaracion_del_trader"], f"{en}.declaracion_del_trader")
    if not trader.lo_habia_visto or trader.tarde:
        raise _parada(
            "declaracion/trader",
            f"{en}.declaracion_del_trader",
            "un mes solo se salta si dijo a tiempo que ya lo había visto",
        )
    return Saltado(mes, trader)


def _meses(valor: Any, crit: Criterio) -> dict[str, Comprobado | NoValida | Saltado]:
    if not isinstance(valor, dict):
        raise _parada("declaracion/forma", "meses", "es un mapa de mes a bloque")
    if list(valor) != [mes for mes in crit.lista if mes in valor]:
        raise _parada("declaracion/meses", "meses", "son de meses.lista, y en su orden")
    salida: dict[str, Comprobado | NoValida | Saltado] = {}
    for mes, bloque in valor.items():
        if not isinstance(bloque, dict) or "estado" not in bloque:
            raise _parada("declaracion/forma", f"meses.{mes}", "es un mapa con su estado")
        estado = bloque["estado"]
        if estado not in (crit.comprobado, crit.no_valida, crit.saltado):
            raise _parada("declaracion/estado", f"meses.{mes}.estado", "no es de los admitidos")
        if estado == crit.saltado:
            salida[mes] = _mes_saltado(mes, bloque)
            continue
        if len(salida) != crit.lista.index(mes):
            raise _parada(
                "declaracion/meses",
                f"meses.{mes}",
                "queda sin declarar uno anterior de meses.lista, y solo un saltado puede ir así",
            )
        de = _mes_comprobado if estado == crit.comprobado else _mes_no_valida
        salida[mes] = de(mes, bloque, crit)
    return salida


def _freno(valor: Any) -> Freno | None:
    ident, donde = "declaracion/freno", "freno"
    if not isinstance(valor, dict):
        if valor != SIN_MIRAR:
            raise _parada(ident, donde, f"es un mapa o el texto «{SIN_MIRAR}»")
        return None
    bloque = _mapa(valor, ("salida", "cita", "fuente"), donde)
    if bloque["salida"] not in (PARA, SIGUE):
        raise _parada(ident, f"{donde}.salida", f"es «{PARA}» o «{SIGUE}»")
    return Freno(bloque["salida"], _cita(bloque, donde))


def _apalancamiento(valor: Any) -> str | None:
    if valor == SIN_COMPROBAR:
        return None
    if isinstance(valor, str):
        casa = APALANCAMIENTO.fullmatch(valor)
        if casa is not None and Decimal(casa[1]) > 0:
            return valor
    raise _parada(
        "declaracion/apalancamiento",
        "apalancamiento",
        f"es un texto 1:N, con N mayor que cero, o «{SIN_COMPROBAR}»",
    )


def _costes(valor: Any, crit: Criterio, declarado_el: str) -> CostesLeidos | CostesSinVia | None:
    ident, donde = "declaracion/costes", "costes_reales"
    if not isinstance(valor, dict):
        if valor != SIN_LEER:
            raise _parada(ident, donde, f"es un mapa o el texto «{SIN_LEER}»")
        return None
    if SIN_VIA in valor:
        escrito = _mapa(valor, (SIN_VIA,), donde)[SIN_VIA]
        en = f"{donde}.{SIN_VIA}"
        return CostesSinVia(_cita(_mapa(escrito, ("cita", "fuente"), en), en))
    bloque = _mapa(valor, ("cita", "fuente", "comision", "meses"), donde)
    cita = _cita(bloque, donde)
    comision = bloque["comision"]
    if not isinstance(comision, str) or CON_SIGNO.fullmatch(comision) is None:
        raise _parada(ident, f"{donde}.comision", "es un número, entre comillas")
    if not isinstance(bloque["meses"], dict):
        raise _parada("declaracion/forma", f"{donde}.meses", "es un mapa de mes a mediana")
    medianas: dict[str, Fraction | None] = {}
    for mes, mediana_del_mes in bloque["meses"].items():
        if not isinstance(mes, str) or MES.fullmatch(mes) is None:
            raise _parada(ident, f"{donde}.meses", "una de sus claves no es un mes AAAA-MM")
        if mediana_del_mes == NO_CUBRE:
            medianas[mes] = None
        elif isinstance(mediana_del_mes, str) and NUMERO.fullmatch(mediana_del_mes):
            if dias_de_mercado(mes, ())[-1] >= declarado_el:
                raise _parada(
                    ident,
                    f"{donde}.meses",
                    "una mediana es de un mes que no había terminado antes de declarado_el",
                )
            medianas[mes] = Fraction(Decimal(mediana_del_mes))
        else:
            en = f"{donde}.meses.{mes}" if mes in crit.lista else f"{donde}.meses"
            raise _parada(
                ident, en, f"cada mes lleva un número, cero o más y entre comillas, o «{NO_CUBRE}»"
            )
    for mes in crit.lista:
        if mes not in medianas:
            raise _parada(
                ident,
                f"{donde}.meses",
                f"falta {mes}: van todos los de meses.lista, se midan o no",
            )
    return CostesLeidos(cita, Fraction(Decimal(comision)), medianas)


def interpretar(doc: Any, crit: Criterio) -> Declaracion:
    """La declaración entera, con el primer error; solo faltan sus fuentes y los `--libro`."""
    raiz = _mapa(doc, CLAVES_RAIZ, "la raíz de la declaración")
    if not _es_dia(raiz["declarado_el"]):
        raise _parada("declaracion/forma", "declarado_el", "no es un día AAAA-MM-DD")
    _texto(raiz["rama"], "declaracion/forma", "rama")
    operativa = _operativa(raiz["operativa"])
    meses = _meses(raiz["meses"], crit)
    freno = _freno(raiz["freno"])
    caso = raiz["caso_no_previsto_tarde"]
    if caso is not False and not _es_texto(caso):
        raise _parada(
            "declaracion/forma", "caso_no_previsto_tarde", "es false o un texto que dice cuál"
        )
    decl = Declaracion(
        operativa=operativa,
        meses=meses,
        freno=freno,
        caso_tarde=caso is not False,
        apalancamiento=_apalancamiento(raiz["apalancamiento"]),
        costes=_costes(raiz["costes_reales"], crit, raiz["declarado_el"]),
    )
    comprobados = decl.comprobados()
    if freno is not None and len(comprobados) < crit.minimo_meses:
        raise _parada(
            "declaracion/freno",
            "freno",
            f"solo se mira con {EN_LETRA[crit.minimo_meses]} meses comprobados",
        )
    if comprobados and operativa is None:
        raise _parada(
            "declaracion/operativa", "operativa", "sin ese escrito no se abre ningún libro"
        )
    for m in comprobados:
        if m.temporalidades != comprobados[0].temporalidades:
            raise _parada(
                "declaracion/temporalidades",
                f"meses.{m.mes}.temporalidades",
                "no son las del primer mes medido: en esta medida, ese mes no vale",
            )
    pestanas: set[tuple[str, str]] = set()
    for m in comprobados:
        if (m.sha256, m.pestana) in pestanas:
            raise _parada(
                "declaracion/libro",
                f"meses.{m.mes}.libro",
                "es la misma pestaña del mismo libro que la de otro mes",
            )
        pestanas.add((m.sha256, m.pestana))
    return decl


def _texto_de_la_fuente(cita: Cita, raiz: Path, vedadas: Collection[Path]) -> str:
    donde = f"{cita.donde}.fuente"
    if _es_absoluta(cita.fuente) or "\\" in cita.fuente:
        raise _parada("declaracion/fuente", donde, "es una ruta relativa a la raíz, con /")
    try:
        base = raiz.resolve()
        resuelta = (raiz / cita.fuente).resolve()
        dentro = resuelta.is_relative_to(base)
        carpeta = resuelta.relative_to(base).parts[:-1][:2] if dentro else ()
        admitida = carpeta in CARPETAS_DE_FUENTES and resuelta.suffix == ".md"
        if admitida and resuelta not in vedadas:
            return resuelta.read_text(encoding="utf-8")
    except (OSError, ValueError) as exc:
        raise _parada(
            "declaracion/fuente", donde, f"no se puede leer ({type(exc).__name__})"
        ) from None
    raise _parada(
        "declaracion/fuente",
        donde,
        "tiene que ser un .md de docs/validation o de docs/encargos, y no el de las exposiciones",
    )


def comprobar_citas(decl: Declaracion, raiz: Path, declaracion: Path) -> None:
    """Cada cita, tal cual en su fuente, y cada fuente, de las admitidas."""
    vedadas = {declaracion.resolve(), (raiz / EXPOSICIONES).resolve()}
    for cita in decl.citas():
        if cita.cita not in _texto_de_la_fuente(cita, raiz, vedadas):
            raise _parada("declaracion/cita", f"{cita.donde}.cita", "no está tal cual en su fuente")


def emparejar_libros(pares: Sequence[str], decl: Declaracion) -> dict[str, Path]:
    """Un `--libro` por cada mes comprobado y ninguno más, con la misma ruta que declara."""
    ident, donde = "declaracion/argumento", "--libro"
    rutas: dict[str, str] = {}
    for par in pares:
        mes, _, ruta = par.partition("=")
        if not mes or not ruta or mes in rutas:
            raise _parada(ident, donde, "cada uno es MES=RUTA, una sola vez por mes")
        rutas[mes] = ruta
    comprobados = decl.comprobados()
    if set(rutas) != {m.mes for m in comprobados}:
        raise _parada(ident, donde, "va uno por cada mes que se mide, y ninguno más")
    for m in comprobados:
        if PureWindowsPath(rutas[m.mes]).as_posix() != PureWindowsPath(m.ruta).as_posix():
            raise _parada(ident, donde, f"la ruta de {m.mes} no es la que declara")
    return {m.mes: Path(rutas[m.mes]) for m in comprobados}


# --------------------------------------------------------------------------- los libros


@dataclass(frozen=True)
class Fila:
    """Una fila del libro, ya validada, o las de una misma apuesta juntas. Nada se imprime."""

    orden: int  # posición en el libro, desde 1
    dia: str  # AAAA-MM-DD de `inicio` en huso_operativa
    inicio: datetime  # en UTC y con huso
    fin: datetime
    direccion: int  # 1 compra, -1 venta
    entrada: Decimal  # precio del libro
    stop: Decimal | None  # None: sin stop inicial
    salida: Decimal
    usd: Decimal | Fraction  # la suma de una apuesta es exacta


def instante(texto: str, lecturas: Sequence[Lectura]) -> datetime | None:
    """El instante en UTC, por la primera lectura declarada del libro que casa. None si no casa
    ninguna o si la hora se repite o no existe en su huso (el cambio de hora)."""
    for lectura in lecturas:
        try:
            pared = datetime.strptime(texto.strip(), lectura.patron)
        except ValueError:  # su texto lleva el valor: no se copia
            continue
        local = pared.replace(tzinfo=ZoneInfo(lectura.huso))
        if local.replace(fold=0).utcoffset() != local.replace(fold=1).utcoffset():
            return None
        try:
            return local.astimezone(UTC)
        except OverflowError:
            return None
    return None


def _cabe_en_la_cuenta(fin: datetime, huso: ZoneInfo) -> bool:
    """Si existe la medianoche siguiente en el huso de la firma: el último día del calendario no
    la tiene, y la cuenta la mira."""
    try:
        fin.astimezone(huso) + timedelta(days=1)
    except OverflowError:
        return False
    return True


def _celda(cruda: Mapping[str, Any], columna: str) -> str:
    return str(cruda.get(columna) or "").strip()


def _mala(mes: str, papel: str, causa: str) -> Parada:
    return _parada("libro/celda", mes, f"{papel}: {causa}")


def _numero_de(texto: str, mes: str, papel: str, *, positivo: bool) -> Decimal:
    if not texto:
        raise _mala(mes, papel, "vacía")
    if CELDA.fullmatch(texto) is None:
        raise _mala(mes, papel, "ilegible")
    x = Decimal(texto)
    if positivo and x <= 0:
        raise _mala(mes, papel, "no positivo")
    return x


def precio_sin_ruido(leido: Decimal, unidad: Fraction) -> Decimal:
    """El múltiplo de `unidad` más cercano, si está a `MARGEN_DEL_RUIDO` de ella o menos; si no, el
    precio tal cual. Un fichero guarda 18999.99 como 18999.990000000002, y eso no es otro precio."""
    exacto = Fraction(leido)
    multiplo = round(exacto / unidad) * unidad
    if exacto == multiplo or abs(exacto - multiplo) > MARGEN_DEL_RUIDO * unidad:
        return leido
    with localcontext() as contexto:  # la unidad es un decimal: con estas cifras sale exacto
        contexto.prec = multiplo.numerator.bit_length() + multiplo.denominator.bit_length()
        return Decimal(multiplo.numerator) / Decimal(multiplo.denominator)


def _quitar_el_ruido(cruda: Mapping[str, Any], m: Comprobado) -> tuple[dict[str, Any], int]:
    """La fila con su entrada, su stop inicial y su salida ya sin ruido, y en cuántas de las tres lo
    había. El resultado en USD no se toca, y lo que no es un número se queda como está."""
    _, _, c_entrada, c_stop, c_salida, _, _ = m.cabeceras
    limpia, celdas = dict(cruda), 0
    for columna in (c_entrada, c_stop, c_salida):
        texto = _celda(cruda, columna)
        if CELDA.fullmatch(texto) is None:
            continue
        leido = Decimal(texto)
        precio = precio_sin_ruido(leido, m.unidad)
        if precio != leido:
            limpia[columna] = format(precio, "f")
            celdas += 1
    return limpia, celdas


def _vacia_o_a_0(texto: str) -> bool:
    return not texto or (CELDA.fullmatch(texto) is not None and Decimal(texto) == 0)


def _es_sin_llenar(cruda: Mapping[str, Any], m: Comprobado) -> bool:
    """Una fila sin salida ni resultado en USD, vacíos o iguales a 0. Con resultado, el libro la da
    por llenada, y `_fila` para en su salida."""
    _, _, _, _, c_salida, _, c_usd = m.cabeceras
    return _vacia_o_a_0(_celda(cruda, c_salida)) and _vacia_o_a_0(_celda(cruda, c_usd))


def _apuesta_de(cruda: Mapping[str, Any], m: Comprobado) -> tuple[object, ...]:
    """Lo que hace que dos filas sean de la misma apuesta. No valida nada: de una fila sin llenar
    no se valida ninguna celda."""
    _, c_lado, c_entrada, c_stop, _, _, _ = m.cabeceras
    precios = (_celda(cruda, columna) for columna in (c_entrada, c_stop))
    return (
        str(cruda["_instante_utc"]),
        _celda(cruda, c_lado),
        *(Decimal(x) if CELDA.fullmatch(x) else x for x in precios),
    )


def _fila(
    cruda: Mapping[str, Any], m: Comprobado, lecturas: Sequence[Lectura], crit: Criterio
) -> Fila:
    """Todas las celdas, también en la fila que luego sale fuera; después, las horas y la D."""
    _, c_lado, c_entrada, c_stop, c_salida, c_fin, c_usd = m.cabeceras
    lado = _celda(cruda, c_lado)
    if not lado:
        raise _mala(m.mes, "la dirección", "vacía")
    if lado not in (crit.compra, crit.venta):
        raise _mala(m.mes, "la dirección", "ilegible")
    entrada = _numero_de(_celda(cruda, c_entrada), m.mes, "la entrada", positivo=True)
    del_stop = _celda(cruda, c_stop)
    stop = _numero_de(del_stop, m.mes, "el stop inicial", positivo=True) if del_stop else None
    de_la_salida = _celda(cruda, c_salida)
    if _vacia_o_a_0(de_la_salida):
        raise _mala(m.mes, "la salida", f"vacía o a 0; {ABIERTA}")
    salida = _numero_de(de_la_salida, m.mes, "la salida", positivo=True)
    del_fin = _celda(cruda, c_fin)
    if not del_fin:
        raise _mala(m.mes, "el instante de la salida", "vacía")
    fin = instante(del_fin, lecturas)
    if fin is None or not _cabe_en_la_cuenta(fin, crit.huso_corte):
        raise _mala(m.mes, "el instante de la salida", "ilegible")
    usd = _numero_de(_celda(cruda, c_usd), m.mes, "el resultado en USD", positivo=False)
    inicio = datetime.fromisoformat(str(cruda["_instante_utc"])).astimezone(UTC)
    if fin < inicio:
        raise _parada("libro/horas", m.mes, "una fila sale antes de entrar")
    if stop is not None:
        unidades = abs(Fraction(entrada) - Fraction(stop)) / m.unidad
        if unidades.denominator != 1:
            raise _parada(
                "libro/unidad",
                m.mes,
                f"{PRIMERO}; una D no da un número entero de unidades mínimas",
            )
    return Fila(
        orden=int(str(cruda["_orden"])),
        dia=str(cruda["_dia"]),
        inicio=inicio,
        fin=fin,
        direccion=1 if lado == crit.compra else -1,
        entrada=entrada,
        stop=stop,
        salida=salida,
        usd=usd,
    )


def juntar_apuestas(filas: Sequence[Fila]) -> list[Fila]:
    """Las filas con el mismo inicio, dirección, entrada y stop inicial, en una sola operación: su
    salida es la peor de las suyas, porque no se lee cuánto cerró cada una; su instante, el último;
    su resultado en USD, la suma; y su sitio en el libro, el de la primera."""
    grupos: dict[tuple[datetime, int, Decimal, Decimal | None], list[Fila]] = {}
    for f in filas:
        grupos.setdefault((f.inicio, f.direccion, f.entrada, f.stop), []).append(f)
    return [
        replace(
            grupo[0],
            orden=min(f.orden for f in grupo),
            fin=max(f.fin for f in grupo),
            salida=min(grupo, key=lambda f: f.direccion * Fraction(f.salida)).salida,
            usd=sum((Fraction(f.usd) for f in grupo), Fraction(0)),
        )
        for grupo in grupos.values()
    ]


def comprobar_por_dentro(ruta: Path, m: Comprobado) -> None:
    """Lo que el lector único leería mal sin decirlo (medido con libros inventados): una pestaña o
    una columna repetida, otra hoja que la declarada, y las celdas que no guardan su valor en el
    sitio.

    Solo rechaza y no devuelve ningún dato. Si falta la pestaña o la cabecera, lo dice el lector."""

    def mal(regla: str) -> Parada:
        return _parada("libro/lector", m.mes, f"{PRIMERO}; {regla}")

    with zipfile.ZipFile(ruta) as z:
        hojas = ET.fromstring(z.read("xl/workbook.xml")).findall("{*}sheets/{*}sheet")
        nombres = [hoja.get("name") for hoja in hojas]
        if m.pestana not in nombres:
            return
        if nombres.count(m.pestana) > 1:
            raise mal("la pestaña declarada está repetida")
        n = nombres.index(m.pestana)
        fichero = f"xl/worksheets/sheet{n + 1}.xml"  # la que coge el lector, por su orden
        relaciones = "xl/_rels/workbook.xml.rels"
        if relaciones in z.namelist():
            suya = [valor for clave, valor in hojas[n].items() if clave.endswith("}id")]
            destinos = [
                posixpath.normpath(posixpath.join("/xl", relacion.get("Target", "")))
                for relacion in ET.fromstring(z.read(relaciones))
                if [relacion.get("Id")] == suya
            ]
            es_la_suya = destinos == [f"/{fichero}"]
        else:
            es_la_suya = len(hojas) == 1
        if not es_la_suya:
            raise mal("la pestaña declarada no es la hoja que coge el lector")
        filas = ET.fromstring(z.read(fichero)).findall("{*}sheetData/{*}row")

    letras: list[str] = []
    for fila in filas:
        celdas = [(str(c.get("r", "")).rstrip("0123456789"), c) for c in fila.findall("{*}c")]
        if not letras:  # hasta dar con la cabecera
            textos = [
                (letra, "".join(t.text or "" for t in c.findall(".//{*}t")) or c.findtext("{*}v"))
                for letra, c in celdas
            ]
            pedidas = [(letra, texto) for letra, texto in textos if texto in m.cabeceras]
            if len({texto for _, texto in pedidas}) != len(pedidas):
                raise mal("una de las columnas declaradas está repetida")
            letras = [letra for letra, _ in pedidas]
            continue
        # la que no dice su sitio puede ser de cualquiera
        suyas = [(letra, c) for letra, c in celdas if not letra or letra in letras]
        if len({letra for letra, _ in suyas}) != len(suyas) or any(
            not letra
            or c.get("t") in ("s", "b")
            or c.find(".//{*}rPh") is not None
            or (c.find("{*}f") is not None and not c.findtext("{*}v"))
            for letra, c in suyas
        ):
            raise mal("una celda de las columnas declaradas no es de las que el lector lee bien")


def leer_libro(
    m: Comprobado,
    ruta: Path,
    crit: Criterio,
    raiz: Path,
    con_ruido: dict[str, int] | None = None,
) -> list[Fila]:
    """Las filas llenadas del mes, sin juntar, por el lector único, con todos sus días pedidos.

    El lector aparta las filas de otro mes sin decir cuántas: por eso se declaran, y las tres
    cuentas (todas, las de otro mes y las que no se llenaron) tienen que cuadrar.

    El ruido de los decimales se quita aquí, antes de mirar nada de ninguna fila: lo que sigue
    solo ve precios limpios. En `con_ruido` se apunta en cuántas celdas del mes lo había."""
    try:
        if sha256_de(ruta) != m.sha256:
            raise _parada("libro/sha", m.mes, f"{PRIMERO}; el sha del libro no es el declarado")
        del_libro = declaracion_de(raiz, ruta)
        comprobar_por_dentro(ruta, m)
        crudas = filas_de_los_dias(
            ruta,
            dias_naturales(m.mes),
            m.pestana,
            list(m.cabeceras),
            del_libro,
            huso_de_los_dias=crit.huso_datos,
        )
    except Parada:
        raise
    except Exception as exc:
        raise _parada(
            "libro/lector", m.mes, f"{PRIMERO}; el lector no lo acepta ({type(exc).__name__})"
        ) from None
    if len(crudas) + m.de_otro_mes != m.filas:
        raise _parada("libro/recuento", m.mes, f"{PRIMERO}; no trae las filas declaradas")
    limpias = [_quitar_el_ruido(cruda, m) for cruda in crudas]
    crudas = [limpia for limpia, _ in limpias]
    if con_ruido is not None:
        con_ruido[m.mes] = sum(celdas for _, celdas in limpias)
    llenadas = [cruda for cruda in crudas if not _es_sin_llenar(cruda, m)]
    if len(crudas) - len(llenadas) != m.sin_llenar:
        raise _parada(
            "libro/recuento", m.mes, f"{PRIMERO}; las filas sin llenar no son las declaradas"
        )
    con_salida = {_apuesta_de(cruda, m) for cruda in llenadas}
    repetidas = sum(
        _es_sin_llenar(cruda, m) and _apuesta_de(cruda, m) in con_salida for cruda in crudas
    )
    if repetidas != m.repetidas:
        raise _parada(
            "libro/recuento",
            m.mes,
            f"{PRIMERO}; las filas sin llenar que repiten otra llenada no son las declaradas: "
            f"{ABIERTA}",
        )
    if not {str(cruda["_dia"]) for cruda in llenadas} <= set(dias_de_mercado(m.mes, m.sin_velas)):
        raise _parada("libro/dia", m.mes, f"{PRIMERO}; una fila cae en un día que no es de mercado")
    return [_fila(cruda, m, del_libro.lecturas, crit) for cruda in llenadas]


def comprobar_escalas(comprobados: Sequence[Comprobado], filas: Mapping[str, list[Fila]]) -> None:
    """Es el mismo instrumento: en puntos, los precios de los meses han de quedar juntos. Si otra
    potencia de diez los juntaría más, alguna escala está mal declarada y el spread pesaría lo que
    no es. Con la misma mal puesta en todos los meses, o con un mes solo, aquí no se ve nada."""
    con_filas = [m for m in comprobados if filas[m.mes]]
    if len(con_filas) < 2:
        return
    puntos = [mediana([Fraction(f.entrada) for f in filas[m.mes]]) / m.punto for m in con_filas]
    if round(math.log10(max(puntos) / min(puntos))):
        raise _parada(
            "libro/unidad",
            _juntos([m.mes for m in con_filas]),
            f"{PRIMERO}; con el precio por punto declarado de cada uno, los precios de los meses "
            "no quedan juntos",
        )


# --------------------------------------------------------------------------- la medida


@dataclass(frozen=True)
class Medida:
    """Una operación medida, en puntos del índice. Nada de esto se imprime."""

    mes: str
    orden: int
    dia: str
    inicio: datetime
    fin: datetime
    d: Fraction
    p: Fraction  # tal cual, sin restar nada
    entrada: Fraction
    signo_usd: int  # -1, 0 o 1


@dataclass(frozen=True)
class Saldo:
    """Un saldo que se mira, y el de corte contra el que se mira."""

    dia: date
    clase: str  # minimo, despues o medianoche
    corte: Fraction
    valor: Fraction


@dataclass(frozen=True)
class Forma:
    rs: tuple[Fraction, ...]
    esperanza: Fraction
    bajo: Fraction | None
    alto: Fraction | None
    descartadas: int
    lectura: str


def _signo(x: Fraction | Decimal) -> int:
    return (x > 0) - (x < 0)


def _d_no_pasa(f: Fila, m: Comprobado, crit: Criterio) -> bool:
    """Con stop inicial y una D que no pasa del spread de las condiciones: también la igual a 0."""
    if f.stop is None:
        return False
    return abs(Fraction(f.entrada) - Fraction(f.stop)) / m.punto <= crit.spread


def _medidas(m: Comprobado, filas: Sequence[Fila], crit: Criterio) -> list[Medida]:
    return [
        Medida(
            mes=m.mes,
            orden=f.orden,
            dia=f.dia,
            inicio=f.inicio,
            fin=f.fin,
            d=abs(Fraction(f.entrada) - Fraction(f.stop)) / m.punto,
            p=(Fraction(f.salida) - Fraction(f.entrada)) * f.direccion / m.punto,
            entrada=Fraction(f.entrada) / m.punto,
            signo_usd=_signo(f.usd),
        )
        for f in filas
        if f.stop is not None and not _d_no_pasa(f, m, crit)
    ]


def pasa_de_fuera_maximo(fuera: int, filas: int, tope: int) -> bool:
    return fuera * POR_CIENTO > tope * filas


def comprobar_control(
    comprobados: Sequence[Comprobado], filas: Mapping[str, Sequence[Fila]], crit: Criterio
) -> None:
    """En cada mes, el signo de P contra el del resultado en USD, en las filas que se mueven más
    que el spread y antes de juntarlas: una apuesta cerrada en trozos puede tener la peor salida
    de un signo y el dinero del otro. Si no casan más de las admitidas, no se imprime nada."""
    for m in comprobados:
        sueltas = _medidas(m, filas[m.mes], crit)
        no_casan = sum(abs(o.p) > crit.spread and _signo(o.p) != o.signo_usd for o in sueltas)
        if no_casan > crit.tope_sin_casar and pasa_de_fuera_maximo(
            no_casan, len(sueltas), crit.tope_fuera
        ):
            raise _parada(
                "libro/control",
                m.mes,
                f"{PRIMERO}; el signo de P no casa con el del resultado en USD en más filas de "
                "las que admite medidas.control",
            )


def _dias_que_abarca(m: Comprobado, filas: Sequence[Fila]) -> list[str]:
    """Los de mercado del primero al último que grabó o que tiene fila, lo que abarque más."""
    con_fila = [f.dia for f in filas]
    desde, hasta = min([m.primero, *con_fila]), max([m.ultimo, *con_fila])
    return [dia for dia in dias_de_mercado(m.mes, m.sin_velas) if desde <= dia <= hasta]


def _cifras(x: int) -> int:
    # una cota de las cifras decimales; len(str(x)) tiene un tope en Python
    return x.bit_length() // 3 + 1


def percentil_exacto(
    rs: Sequence[Fraction],
    dias_op: Sequence[str],
    dias: Sequence[str],
    *,
    replicas: int,
    semilla: int,
    percentil: int,
) -> tuple[Fraction | None, int]:
    """El de `remuestreo_por_dias`, sin su redondeo, y las réplicas descartadas.

    Los R entran multiplicados por su denominador común: las sumas son enteros que caben en la
    precisión y solo redondea el cociente final, que `limit_denominator` devuelve exacto porque su
    denominador no pasa de las operaciones que caben en una réplica."""
    if not rs or not dias:
        return None, 0
    comun = math.lcm(*(r.denominator for r in rs))
    enteros = [int(r * comun) for r in rs]
    por_dia: dict[str, int] = {}
    for dia in dias_op:
        por_dia[dia] = por_dia.get(dia, 0) + 1
    n_max = len(dias) * max(por_dia.values())
    cota = len(dias) * sum(abs(e) for e in enteros) + 1
    with localcontext() as contexto:
        contexto.prec = _cifras(cota) + 2 * _cifras(n_max) + 3
        posiciones = [
            PosicionCerrada(dia, Decimal(e), Decimal(1), False, "", Decimal(0), Decimal(0))
            for dia, e in zip(dias_op, enteros, strict=True)
        ]
        valor, descartadas = remuestreo_por_dias(
            posiciones, dias, replicas=replicas, semilla=semilla, percentil=percentil
        )
    if valor is None:
        return None, descartadas
    return Fraction(valor).limit_denominator(n_max) / comun, descartadas


def lectura_de_forma(
    n: int,
    aportan: int,
    esperanza: Fraction,
    bajo: Fraction | None,
    alto: Fraction | None,
    crit: Criterio,
) -> str:
    """La primera del orden del criterio que se cumple; un percentil sin definir no cumple nada."""
    cumple = {
        "gana": aportan >= crit.meses_para_gana
        and n >= crit.n_minimo
        and esperanza >= crit.minima
        and bajo is not None
        and bajo > 0,
        "no_gana": esperanza < 0 or (alto is not None and alto < crit.alto_minimo),
        "no_concluyente": True,
    }
    return next(clave for clave in crit.orden if cumple[clave])


def _medir_forma(
    rs: Sequence[Fraction], ops: Sequence[Medida], dias: Sequence[str], crit: Criterio
) -> Forma:
    dias_op = [o.dia for o in ops]
    bajo, descartadas = percentil_exacto(
        rs,
        dias_op,
        dias,
        replicas=crit.replicas,
        semilla=crit.semilla,
        percentil=crit.p_bajo,
    )
    alto, _ = percentil_exacto(
        rs,
        dias_op,
        dias,
        replicas=crit.replicas,
        semilla=crit.semilla,
        percentil=crit.p_alto,
    )
    esperanza = sum(rs, Fraction(0)) / len(rs)
    lectura = lectura_de_forma(len(rs), len({o.mes for o in ops}), esperanza, bajo, alto, crit)
    return Forma(tuple(rs), esperanza, bajo, alto, descartadas, lectura)


def _spread_del_mes(mes: str, decl: Declaracion) -> tuple[Fraction, bool] | None:
    """(spread mediano que se le aplica, si el historial lo cubre); None si no hay ninguno."""
    if not isinstance(decl.costes, CostesLeidos):
        return None
    leidas = [x for x in decl.costes.medianas.values() if x is not None]
    if not leidas:
        return None
    suya = decl.costes.medianas[mes]
    return (max(leidas), False) if suya is None else (suya, True)


def _exceso(mes: str, decl: Declaracion, crit: Criterio) -> Fraction:
    """Lo que el spread real pasa del de las condiciones; nunca se devuelve nada."""
    spread = _spread_del_mes(mes, decl)
    return Fraction(0) if spread is None else max(Fraction(0), spread[0] - crit.spread)


def medir_formas(
    ops: Sequence[Medida], dias: Sequence[str], decl: Declaracion, crit: Criterio
) -> tuple[dict[str, Forma], dict[str, dict[str, Fraction]]]:
    """Las dos formas del spread y, por mes, lo que resta cada una, con los costes que haya."""
    restas: dict[str, dict[str, Fraction]] = {}
    for m in decl.comprobados():
        exceso = _exceso(m.mes, decl, crit)
        restas[m.mes] = {"tal_cual": exceso, "menos_spread": crit.spread + exceso}
    formas = {
        nombre: _medir_forma([(o.p - restas[o.mes][nombre]) / o.d for o in ops], ops, dias, crit)
        for nombre in FORMAS
    }
    return formas, restas


# --------------------------------------------------------------------------- los límites de cuenta


def saldos_de_cuenta(
    ops: Sequence[Medida],
    rs: Sequence[Fraction],
    stops: Sequence[Fraction],
    capital: Fraction,
    riesgo: Fraction,
    huso: ZoneInfo,
) -> list[Saldo]:
    """Los saldos que se miran de UNA cuenta, día a día; `stops` es lo que cuesta cada stop, en R.

    Una operación está abierta desde su inicio hasta que se suma, así que la que cierra a las 00:00
    y la que empata detrás siguen en `pendientes` cuando toca mirarlas."""
    if not ops:
        return []
    pendientes = sorted(range(len(ops)), key=lambda i: (ops[i].fin, ops[i].orden))
    un_dia = timedelta(days=1)
    saldo = capital
    traza: list[Saldo] = []

    def con_stops(hasta: datetime) -> Fraction | None:
        abiertas = [stops[i] for i in pendientes if ops[i].inicio <= hasta]
        return saldo - riesgo * sum(abiertas, Fraction(0)) if abiertas else None

    hoy = min(o.inicio for o in ops).astimezone(huso).date() - un_dia
    ultimo = max(o.fin for o in ops).astimezone(huso).date()
    while hoy <= ultimo:
        corte = saldo
        while pendientes and ops[pendientes[0]].fin.astimezone(huso).date() == hoy:
            minimo = con_stops(ops[pendientes[0]].fin)
            if minimo is not None:
                traza.append(Saldo(hoy, "minimo", corte, minimo))
            saldo += riesgo * rs[pendientes.pop(0)]
            traza.append(Saldo(hoy, "despues", corte, saldo))
        # las 00:00 de reloj del día siguiente, no veinticuatro horas más
        medianoche = datetime.combine(hoy + un_dia, time(0), tzinfo=huso).astimezone(UTC)
        con_abiertas = con_stops(medianoche)
        if con_abiertas is not None:
            traza.append(Saldo(hoy, "medianoche", corte, con_abiertas))
        hoy += un_dia
    return traza


def fallos(
    saldos: Sequence[Saldo], capital: Fraction, diaria: Fraction, total: Fraction
) -> tuple[str, ...]:
    """Las letras que fallan: d) si la pérdida del día llega al límite; e) si un saldo lo pasa."""
    falla = {
        "d": any(s.corte - s.valor >= diaria * capital for s in saldos),
        "e": any(s.valor < capital - total * capital for s in saldos),
    }
    return tuple(letra for letra in LETRAS if falla[letra])


def _fallos_por_forma(
    ops: Sequence[Medida],
    formas: Mapping[str, Forma],
    restas: Mapping[str, Mapping[str, Fraction]],
    riesgo: Fraction,
    crit: Criterio,
) -> dict[str, tuple[str, ...]]:
    """Con ese riesgo, una cuenta por forma y por mes; la forma falla si falla en algún mes."""
    salida: dict[str, tuple[str, ...]] = {}
    for nombre, forma in formas.items():
        letras: set[str] = set()
        for mes, resta in restas.items():
            suyas = [(o, r) for o, r in zip(ops, forma.rs, strict=True) if o.mes == mes]
            saldos = saldos_de_cuenta(
                [o for o, _ in suyas],
                [r for _, r in suyas],
                [max(Fraction(1), (o.d + resta[nombre]) / o.d) for o, _ in suyas],
                crit.capital,
                riesgo,
                crit.huso_corte,
            )
            letras.update(fallos(saldos, crit.capital, crit.diaria, crit.total))
        salida[nombre] = tuple(letra for letra in LETRAS if letra in letras)
    return salida


# --------------------------------------------------------------------------- lo que se imprime


def mediana(xs: Sequence[Fraction]) -> Fraction:
    """El central, o la media de los dos centrales."""
    orden = sorted(xs)
    mitad = len(orden) // 2
    return orden[mitad] if len(orden) % 2 else (orden[mitad - 1] + orden[mitad]) / 2


def cuartil(xs: Sequence[Fraction], q: int) -> Fraction:
    """Por rango inferior, como el percentil de `remuestreo_por_dias`."""
    return sorted(xs)[(q * (len(xs) - 1)) // POR_CIENTO]


def numero(x: Fraction | None, *, signo: bool) -> str:
    if x is None:
        return "sin definir"
    return f"{x:+.4f}" if signo else f"{x:.4f}"


def _lineas_de_meses(decl: Declaracion, *, antes_de_leer: bool = False) -> list[str]:
    """Los que no valieron y los saltados; antes de leer, de los primeros solo la causa."""
    caidos = [
        f"mes que no valió: {m.mes}; causa: {' | '.join(m.causas)}"
        + (
            ""
            if antes_de_leer
            else f"; días operados: {m.dias_operados}; qué faltó, en la declaración, "
            f"meses.{m.mes}.que_falto"
        )
        for m in decl.meses.values()
        if isinstance(m, NoValida)
    ]
    saltados = [
        f"mes saltado: {m.mes}; motivo: {MOTIVO_SALTADO}"
        for m in decl.meses.values()
        if isinstance(m, Saltado)
    ]
    return [
        *(caidos or ["meses que no valieron: ninguno"]),
        *(saltados or ["meses saltados: ninguno"]),
    ]


def _lineas_de_costes(
    comprobados: Sequence[Comprobado], decl: Declaracion, crit: Criterio
) -> list[str]:
    if isinstance(decl.costes, CostesSinVia):
        return ["sin vía para leerlos"]
    lineas: list[str] = []
    for m in comprobados:
        spread = _spread_del_mes(m.mes, decl)
        if spread is None:
            return ["leídos, ningún mes cubierto"]
        valor, cubierto = spread
        porque = "" if cubierto else ", el mayor de los que hay, porque el historial no lo cubre"
        resta = numero(_exceso(m.mes, decl, crit), signo=False)
        lineas.append(
            f"{m.mes}: spread mediano {numero(valor, signo=False)}{porque}; se resta además {resta}"
        )
    return lineas


def _lineas_de_avisos(comprobados: Sequence[Comprobado], decl: Declaracion) -> list[str]:
    lineas: list[str] = []
    for m in comprobados:
        if m.trader.tarde and m.trader.lo_habia_visto:
            lineas.append(f"{m.mes}: el trader reconoció tarde que ya lo había visto")
        elif m.trader.tarde:
            lineas.append(f"{m.mes}: la declaración del trader llegó tarde")
    if decl.operativa is not None and decl.operativa.tarde:
        lineas.append("la operativa se escribió después de empezar a operar")
    if decl.caso_tarde:
        lineas.append(
            "hubo un caso no previsto decidido con cifras de R ya leídas; cuál, en la declaración, "
            "caso_no_previsto_tarde"
        )
    return lineas


def _lineas_de_limites(
    ops: Sequence[Medida],
    formas: Mapping[str, Forma],
    restas: Mapping[str, Mapping[str, Fraction]],
    crit: Criterio,
) -> list[str]:
    """Si cabe cada riesgo que se prueba. No tocan la lectura."""
    lineas: list[str] = []
    caben: list[Fraction] = []
    for texto, riesgo in crit.riesgos:
        fallan = [
            f"falla {letra}) en {nombre}"
            for nombre, letras in _fallos_por_forma(ops, formas, restas, riesgo, crit).items()
            for letra in letras
        ]
        lineas.append(
            f"riesgo {texto} %: " + ("; ".join(["no cabe", *fallan]) if fallan else "cabe")
        )
        if not fallan:
            caben.append(riesgo)
    if not caben:
        lineas.append("no cabe con ninguno: no se migra, aunque la lectura sea gana")
    elif len(caben) < len(crit.riesgos) and caben == [min(riesgo for _, riesgo in crit.riesgos)]:
        lineas.append(
            "solo cabe con el menor: el riesgo no baja por esta cifra; lo decide un ADR propio"
        )
    return lineas


def _dinero_sin_el_spread(
    sueltas: Mapping[str, Sequence[Fila]],
    restas: Mapping[str, Mapping[str, Fraction]],
    decl: Declaracion,
    crit: Criterio,
) -> Fraction:
    """La suma en USD de todas las filas llenadas, antes de juntarlas, menos el spread de cada una,
    con lo que resten los costes reales de su mes. Lo que vale un punto sale de la propia fila; en
    la que no se mueve más que el spread no se resta, porque ahí esa división no dice nada."""
    total = Fraction(0)
    for m in decl.comprobados():
        for f in sueltas[m.mes]:
            usd = Fraction(f.usd)
            p = abs(Fraction(f.salida) - Fraction(f.entrada)) / m.punto
            total += usd
            if p > crit.spread:
                total -= abs(usd) / p * restas[m.mes]["menos_spread"]
    return total


def _rebajas(
    comprobados: Sequence[Comprobado],
    decl: Declaracion,
    lecturas: Collection[str],
    dinero: Fraction,
) -> list[str]:
    """Todas las que se dan. La del dinero, solo si las dos formas dan gana."""
    if "gana" not in lecturas:
        return []
    lineas: list[str] = []
    vistos = [m.mes for m in comprobados if m.trader.lo_habia_visto and m.trader.tarde]
    if vistos:
        lineas.append(
            "rebaja: incluye un mes que el trader reconoció tarde haber visto: " + _juntos(vistos)
        )
    if decl.caso_tarde:
        lineas.append("rebaja: hubo un caso no previsto decidido con cifras de R ya leídas")
    if set(lecturas) == {"gana"} and dinero <= 0:
        lineas.append(
            "rebaja: la suma de los resultados en USD, menos el spread, no es mayor que 0"
        )
    return lineas


def _lectura_final(
    lecturas: Sequence[str], rebajas: Sequence[str], decl: Declaracion, crit: Criterio
) -> str:
    if len(set(lecturas)) > 1:
        return "no_concluyente"
    if lecturas[0] != "gana":
        return lecturas[0]
    if rebajas:
        return "no_concluyente"
    sin_costes = _spread_del_mes(crit.lista[0], decl) is None  # sin vía, o ningún mes cubierto
    return crit.provisional if sin_costes else "gana"


def _esta_en_horario(o: Medida, m: Comprobado) -> bool:
    hora = o.inicio.astimezone(ZoneInfo(m.huso)).strftime("%H:%M")
    return any(desde <= hora < hasta for desde, hasta in m.tramos)


def _lineas_sin_lectura(
    ops: Sequence[Medida],
    comprobados: Sequence[Comprobado],
    formas: Mapping[str, Forma],
    restas: Mapping[str, Mapping[str, Fraction]],
    dias: Sequence[str],
    decl: Declaracion,
    crit: Criterio,
) -> list[str]:
    ds = [o.d for o in ops]
    central = mediana(ds)
    bajo, alto = (numero(cuartil(ds, q), signo=False) for q in CUARTILES)
    lineas = [
        f"D en puntos del índice: cuartil inferior {bajo}; mediana {numero(central, signo=False)}; "
        f"cuartil superior {alto}"
    ]
    if decl.apalancamiento is None:
        lineas.append("no cabrían por margen: no se calcula, el apalancamiento está sin comprobar")
    else:
        veces = Fraction(Decimal(decl.apalancamiento.partition(":")[2]))
        no_caben = sum(crit.riesgo / o.d * o.entrada / veces > crit.capital for o in ops)
        lineas.append(f"no cabrían por margen con apalancamiento {decl.apalancamiento}: {no_caben}")
    media_de_inversas = sum((1 / d for d in ds), Fraction(0)) / len(ds)
    for nombre, forma in formas.items():
        valor = (forma.esperanza - crit.minima) / media_de_inversas
        cola = "; la esperanza ya está por debajo del mínimo" if valor < 0 else ""
        lineas.append(
            f"{nombre}: deslizamiento por operación hasta la esperanza mínima, en puntos del "
            f"índice: {numero(valor, signo=True)}{cola}"
        )
    primero = comprobados[0]
    fuera = sum(not _esta_en_horario(o, primero) for o in ops)
    lineas.append(f"fuera del horario declarado de {primero.mes}: {fuera}")
    otros = [m.mes for m in comprobados if (m.huso, m.tramos) != (primero.huso, primero.tramos)]
    if otros:
        lineas.append(f"declaran otro horario: {_juntos(otros)}")
    for nombre in formas:
        fijo = _medir_forma([(o.p - restas[o.mes][nombre]) / central for o in ops], ops, dias, crit)
        lineas.append(f"{nombre} con lote fijo: {_cifras_de(fijo, crit)}; sin lectura")
    return lineas


def _cifras_de(forma: Forma, crit: Criterio) -> str:
    return (
        f"esperanza {numero(forma.esperanza, signo=True)}; "
        f"percentil {crit.p_bajo} {numero(forma.bajo, signo=True)}; "
        f"percentil {crit.p_alto} {numero(forma.alto, signo=True)}; "
        f"réplicas descartadas {forma.descartadas}"
    )


def _rotular(lineas: Sequence[str], comprobados: Sequence[Comprobado], crit: Criterio) -> list[str]:
    """Con enero medido, su frase va al final de toda línea que no sea un título."""
    if all(m.mes != ENERO for m in comprobados):
        return list(lineas)
    rotulo = f" [{ENERO}: {crit.rotulo_enero}]"
    return [linea if linea.startswith("## ") else linea + rotulo for linea in lineas]


# --------------------------------------------------------------------------- la resolución


def _cortes(
    comprobados: Sequence[Comprobado],
    filas: Mapping[str, Sequence[Fila]],
    abarca: Mapping[str, Sequence[str]],
    crit: Criterio,
) -> list[str]:
    """Lo que impide calcular, todo junto, mes a mes."""
    lineas: list[str] = []
    for m in comprobados:
        suyas = filas[m.mes]
        fuera = sum(f.stop is None or _d_no_pasa(f, m, crit) for f in suyas)
        if pasa_de_fuera_maximo(fuera, len(suyas), crit.tope_fuera):
            lineas.append(
                _linea_no_calcula(
                    "fuera-maximo",
                    f"{m.mes}: las filas sin stop inicial y las de D que no pasa del spread pasan "
                    f"de medidas.fuera_maximo; hay que declararlo «{crit.no_valida}»",
                )
            )
        if abarca[m.mes][-1:] != dias_de_mercado(m.mes, m.sin_velas)[-1:]:
            lineas.append(
                _linea_no_calcula(
                    "mes-sin-terminar",
                    f"{m.mes}: no llega al último día de mercado del mes; no se lee nada de él "
                    "hasta que termine",
                )
            )
    return lineas


def se_ve_un_dia(dias_op: Sequence[str], dias: Sequence[str], crit: Criterio) -> bool:
    """`lectura.pocos_dias`: si un percentil podría ser la media de R de un solo día.

    De las réplicas que traen alguna operación, qué parte trae las de un día solo; si llega a la que
    el percentil más extremo deja a su lado, ese percentil puede ser justo el R de ese día."""
    n, con_ops = len(dias), len(set(dias_op))
    ninguno = Fraction(n - con_ops, n) ** n
    uno_solo = con_ops * (Fraction(n - con_ops + 1, n) ** n - ninguno)
    extremo = min(crit.p_bajo, 100 - crit.p_alto)
    return uno_solo * 100 >= extremo * (1 - ninguno)


def falta_muestra(ops: Sequence[Medida], dias: Sequence[str], crit: Criterio) -> bool:
    """Lo que hace insuficiente una lectura: pocos meses que aporten, poca N o pocos días."""
    return (
        len({o.mes for o in ops}) < crit.minimo_meses
        or len(ops) < crit.n_minimo
        or se_ve_un_dia([o.dia for o in ops], dias, crit)
    )


def _la_comision(decl: Declaracion) -> tuple[str, str] | None:
    """El corte de una comisión distinta de 0, si la hay."""
    if not isinstance(decl.costes, CostesLeidos) or decl.costes.comision == 0:
        return None
    return "comision", (
        "la comisión de costes_reales es distinta de 0, y este comando no lleva programada la "
        "fórmula de costes_reales.comision"
    )


def no_toca(crit: Criterio, decl: Declaracion, modo: str) -> tuple[str, str] | None:
    """Por qué ese modo no se lanza con esa declaración: se sabe sin abrir ningún libro."""
    if decl.freno is not None and decl.freno.salida == PARA:
        return "medida-terminada", (
            "el freno dijo para: la medida terminó como no_gana y no se lee ni se declara nada más"
        )
    if modo == LECTURA:
        return None
    if decl.freno is not None:
        return "freno-ya-mirado", "el freno ya se miró, y se mira una sola vez"
    if decl.faltan() >= crit.tope_faltan:
        return "freno-no-toca", (
            f"faltan {EN_LETRA[crit.tope_faltan]} meses de la lista: el freno ya no se mira, toca "
            "la lectura"
        )
    if len(decl.meses) == len(crit.lista):
        return "freno-no-toca", (
            f"los {EN_LETRA[len(crit.lista)]} meses están declarados: el freno ya no se mira, toca "
            "la lectura"
        )
    if len(decl.comprobados()) < crit.minimo_meses:
        return "freno-no-toca", f"todavía no hay {EN_LETRA[crit.minimo_meses]} meses comprobados"
    return _la_comision(decl)


def _mirar_el_freno(
    ops: Sequence[Medida], abarca: Mapping[str, Sequence[str]], decl: Declaracion, crit: Criterio
) -> tuple[int, list[str], bool]:
    """Solo N y la palabra, con los primeros meses que aportan y nada de los demás."""
    aportan = [mes for mes in abarca if any(o.mes == mes for o in ops)]
    miden = aportan[: crit.minimo_meses]
    if len(miden) < crit.minimo_meses:
        texto = (
            f"todavía no hay {EN_LETRA[crit.minimo_meses]} meses comprobados que aporten "
            "operaciones medidas"
        )
        return NO_CALCULA, [_linea_no_calcula("freno-no-toca", texto)], False
    posteriores = crit.lista[crit.lista.index(miden[-1]) + 1 :]
    if any(mes in decl.meses and not isinstance(decl.meses[mes], Saltado) for mes in posteriores):
        texto = "ya hay un mes posterior declarado: el freno ya no se mira"
        return NO_CALCULA, [_linea_no_calcula("freno-tarde", texto)], False
    suyas = [o for o in ops if o.mes in miden]
    dias = [dia for mes in sorted(miden) for dia in abarca[mes]]
    para = False
    if not falta_muestra(suyas, dias, crit):
        formas, _ = medir_formas(suyas, dias, decl, crit)
        para = all(forma.lectura == "no_gana" for forma in formas.values())
    lineas = [f"N {len(suyas)}", f"FRENO: {PARA if para else SIGUE}"]
    return CALCULO, lineas if para else [*lineas, f"{SIGUE} {crit.si_sigue}"], True


def resolver(
    crit: Criterio,
    decl: Declaracion,
    filas: Mapping[str, Sequence[Fila]],
    modo: str,
    con_ruido: Mapping[str, int] | None = None,
) -> tuple[int, list[str], bool]:
    """(código, líneas, si lleva los sha256), con los libros ya leídos y sin ninguna IO. Lo que se
    sabe sin abrirlos lo mira antes `no_toca`. `con_ruido`: por mes, las celdas de precio en que
    `leer_libro` quitó ruido; solo se dice en el cálculo entero."""
    sueltas, filas = filas, {mes: juntar_apuestas(suyas) for mes, suyas in filas.items()}
    comprobados = decl.comprobados()
    abarca = {m.mes: _dias_que_abarca(m, filas[m.mes]) for m in comprobados}
    cortes = _cortes(comprobados, filas, abarca, crit)
    if cortes:
        return NO_CALCULA, cortes, False

    ops = [medida for m in comprobados for medida in _medidas(m, filas[m.mes], crit)]
    if modo == FRENO:
        return _mirar_el_freno(ops, abarca, decl, crit)

    pendientes = [mes for mes in crit.lista if mes not in decl.meses]
    if pendientes and decl.faltan() < crit.tope_faltan:
        lineas = [
            f"N {len(ops)}",
            f"meses comprobados: {_juntos([m.mes for m in comprobados]) or 'ninguno'}",
            *_lineas_de_meses(decl, antes_de_leer=True),
            f"toca pedir {pendientes[0]}",
        ]
        return CALCULO, lineas, False

    dias = [dia for mes in sorted(abarca) for dia in abarca[mes]]
    if falta_muestra(ops, dias, crit):
        lineas = [f"N {len(ops)}", "LECTURA: insuficiente", *_lineas_de_meses(decl)]
        if pendientes:
            lineas.append(f"meses que ya no se piden: {_juntos(pendientes)}")
        return CALCULO, _rotular(lineas, comprobados, crit), False

    comision = _la_comision(decl)
    if comision is not None:
        return NO_CALCULA, [_linea_no_calcula(*comision)], False
    if decl.costes is None:
        texto = (
            "los costes de US100.cash están sin leer y no hay escrito de Aleks de que no hay vía: "
            "la lectura no se lanza"
        )
        return NO_CALCULA, [_linea_no_calcula("costes-sin-leer", texto)], False
    formas, restas = medir_formas(ops, dias, decl, crit)
    lineas = _informe(
        comprobados, filas, sueltas, ops, formas, restas, dias, decl, crit, con_ruido or {}
    )
    return CALCULO, _rotular(lineas, comprobados, crit), True


def _informe(
    comprobados: Sequence[Comprobado],
    filas: Mapping[str, Sequence[Fila]],
    sueltas: Mapping[str, Sequence[Fila]],  # las mismas, antes de juntarlas
    ops: Sequence[Medida],
    formas: Mapping[str, Forma],
    restas: Mapping[str, Mapping[str, Fraction]],
    dias: Sequence[str],
    decl: Declaracion,
    crit: Criterio,
    con_ruido: Mapping[str, int],
) -> list[str]:
    """Las líneas del cálculo completo, sin el rótulo de enero ni el sello."""
    sin_stop = sum(f.stop is None for m in comprobados for f in filas[m.mes])
    d_corta = sum(_d_no_pasa(f, m, crit) for m in comprobados for f in filas[m.mes])
    una_a_una = [o for m in comprobados for o in _medidas(m, sueltas[m.mes], crit)]
    sin_signo = sum(o.p == 0 for o in una_a_una)
    casan = sum(o.p != 0 and _signo(o.p) == o.signo_usd for o in una_a_una)
    lecturas = [forma.lectura for forma in formas.values()]
    ruido = [f"{m.mes}, {con_ruido[m.mes]}" for m in comprobados if con_ruido.get(m.mes)]
    lineas = [
        "## La medida",
        f"N {len(ops)}; meses: {_juntos([m.mes for m in comprobados])}",
        f"fuera de la medida: sin stop inicial {sin_stop}; D que no pasa del spread {d_corta}; "
        f"filas de órdenes sin llenar {sum(m.sin_llenar for m in comprobados)}; "
        f"filas de otro mes {sum(m.de_otro_mes for m in comprobados)}",
        "control, fila a fila (signo de P tal cual frente al del resultado en USD): casan "
        f"{casan}; no casan {len(una_a_una) - casan - sin_signo}; sin signo {sin_signo}",
        *(
            f"{m.mes}: {m.escala}; días declarados sin velas {len(m.sin_velas)}"
            for m in comprobados
        ),
        *(
            [
                "celdas de precio leídas como el múltiplo más cercano de la unidad mínima, por el "
                f"ruido de sus decimales: {'; '.join(ruido)}"
            ]
            if ruido
            else []
        ),
        "## Costes reales",
        *_lineas_de_costes(comprobados, decl, crit),
        "## R por riesgo",
        *(
            f"{nombre}: {_cifras_de(forma, crit)}; lectura {forma.lectura}"
            for nombre, forma in formas.items()
        ),
        "la lectura usa los valores sin redondear",
        "## Límites de cuenta",
        *_lineas_de_limites(ops, formas, restas, crit),
        "operaciones que no entran en la cuenta (sin stop inicial o con D que no pasa del spread): "
        f"{sin_stop + d_corta}",
    ]
    no_puede: list[str] = []
    if len({o.mes for o in ops}) < crit.meses_para_gana:
        no_puede.append(
            f"no puede salir gana: menos de {EN_LETRA[crit.meses_para_gana]} meses comprobados que "
            "aporten operaciones medidas"
        )
    dinero = _dinero_sin_el_spread(sueltas, restas, decl, crit)
    rebajas = _rebajas(comprobados, decl, lecturas, dinero)
    juntas = lecturas[0] if len(set(lecturas)) == 1 else crit.lecturas_distintas
    return [
        *lineas,
        "## Meses y avisos",
        *_lineas_de_meses(decl),
        *_lineas_de_avisos(comprobados, decl),
        "## Lectura",
        *no_puede,
        f"las dos formas: {juntas}",
        *rebajas,
        f"LECTURA: {_lectura_final(lecturas, rebajas, decl, crit)}",
        "## Sin lectura",
        *_lineas_sin_lectura(ops, comprobados, formas, restas, dias, decl, crit),
    ]


# --------------------------------------------------------------------------- la orden


def medir(
    raiz: Path, declaracion: Path | None, libros: Sequence[str], modo: str
) -> tuple[int, list[str]]:
    """(código de salida, líneas). Ningún libro se abre antes de que la declaración entera pase."""
    if declaracion is None:
        texto = "sin declaración no se lee ningún libro ni ninguna cifra"
        return NO_CALCULA, [_linea_no_calcula("sin-declaracion", texto)]
    try:
        crit = cargar_el_criterio(raiz)
        if dict(crit.shas)[NASDAQ.name] != REGLAS:
            raise _parada(
                "criterio/frase",
                NASDAQ.name,
                "no es el texto del que se escribieron las reglas de este guion: hay que releerlas",
            )
        doc, sha = leer_documento(declaracion)
        decl = interpretar(doc, crit)
        comprobar_citas(decl, raiz, declaracion)
        rutas = emparejar_libros(libros, decl)
        negativa = no_toca(crit, decl, modo)
        if negativa is not None:
            return NO_CALCULA, [_linea_no_calcula(*negativa)]
        con_ruido: dict[str, int] = {}
        filas = {
            m.mes: leer_libro(m, rutas[m.mes], crit, raiz, con_ruido) for m in decl.comprobados()
        }
        comprobar_escalas(decl.comprobados(), filas)
        comprobar_control(decl.comprobados(), filas, crit)
        codigo, lineas, con_sello = resolver(crit, decl, filas, modo, con_ruido)
        if con_sello:
            lineas = [*lineas, f"sha256 de la declaración: {sha}"]
            lineas += [f"sha256 de {nombre}: {suyo}" for nombre, suyo in crit.shas]
        return codigo, lineas
    except Parada as exc:
        return ERROR, [_linea_de_error(exc)]
    except Exception as exc:  # su texto puede llevar una fecha o un precio: solo el tipo
        return ERROR, [
            _linea_de_error(
                _parada("interno", "el comando", f"un error no previsto ({type(exc).__name__})")
            )
        ]


def _linea_de_error(parada: Parada) -> str:
    return f"ERROR [{parada.ident}]: {parada.texto}. No se imprime ninguna fila ni ninguna cifra"


class _Argumentos(argparse.ArgumentParser):
    """El de siempre, pero su error no repite lo recibido."""

    def error(self, message: str) -> NoReturn:
        raise _parada(
            "declaracion/argumento",
            "la línea de comandos",
            "falta o sobra un argumento; una ruta con espacios va entre comillas",
        )


def main(argv: Sequence[str]) -> int:
    cast(Any, sys.stdout).reconfigure(encoding="utf-8", newline="\n")
    parser = _Argumentos(description="La premisa del trader en NAS100 (ADR-0102)")
    parser.add_argument("--modo", required=True, choices=MODOS)
    parser.add_argument("--raiz", required=True, type=Path)
    parser.add_argument("--declaracion", type=Path)
    parser.add_argument("--libro", action="append", default=[], metavar="MES=RUTA")
    try:
        args = parser.parse_args(argv)
    except Parada as exc:
        print(_linea_de_error(exc))
        return ERROR
    codigo, lineas = medir(args.raiz, args.declaracion, args.libro, args.modo)
    print("\n".join(lineas))
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
