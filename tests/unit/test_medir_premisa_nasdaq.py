"""El comando de la premisa en NAS100 (`scripts/medir_premisa_nasdaq.py`; ADR-0102, punto 5;
`docs/plan/PREMISA-NASDAQ.yaml`; rama `trabajo/comando-premisa-nasdaq`), sobre libros y
declaraciones INVENTADOS en un repo temporal: ningun test lee un libro real.

El id de cada caso es el de su fila en la matriz del informe (M01 a M194). Las cifras esperadas
estan hechas a mano, con la cuenta al lado, y se escriben como texto o numero literal. Un precio
inventado parte de 20000, y salvo que se diga otra cosa D son 10 puntos: con P puntos, R es P / 10
tal cual y (P - 1,5) / 10 menos el spread. En la cuenta, 1 R son 500 USD: d) falla al perder 6 R
en un dia (3.000 USD) y e) al bajar de -12 R (94.000 USD).

El repo temporal lleva los siete yaml del criterio, con `replicas_remuestreo` en 50 (solo en la
copia) y con parametros.yaml recortado a los dos parametros que se leen, para no tardar.
"""

from __future__ import annotations

import ast
import calendar
import copy
import hashlib
import importlib.util
import io
import random
import re
import runpy
import shutil
import sys
import zipfile
from collections import Counter
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from fractions import Fraction
from itertools import product, zip_longest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any, TypedDict
from zoneinfo import ZoneInfo

import pytest
import yaml

from botsito.cases.criterio_fidelidad import CriterioError, PosicionCerrada, remuestreo_por_dias
from botsito.comun.yaml_estricto import cargar_yaml
from botsito.corpus.libros import Lectura, sha256_de
from tests.unit.oraculo_premisa_nasdaq import oraculo

RAIZ = Path(__file__).resolve().parents[2]
COMANDO = RAIZ / "scripts" / "medir_premisa_nasdaq.py"
PREMISA_NASDAQ = "docs/plan/PREMISA-NASDAQ.yaml"
PREMISA_COSTES = "docs/plan/PREMISA-COSTES.yaml"
MEDIDA = "docs/plan/MEDIDA-COSTES-2024.yaml"
META = "docs/plan/META-TECHO-PAREJAS.yaml"
FIDELIDAD = "knowledge/cases/criterio_fidelidad.yaml"
PARAMETROS = "knowledge/spec/parametros.yaml"
PERFIL = "knowledge/cuentas/ftmo-2step-swing-100k.yaml"
CRITERIO = (PREMISA_NASDAQ, PREMISA_COSTES, MEDIDA, META, FIDELIDAD, PARAMETROS, PERFIL)

LISTA = ("2024-07", "2024-04", "2024-08", "2024-01")
CAUSAS = (
    "cambiar de temporalidades",
    "no terminar el mes o no entregar en plazo lo pedido",
    "un libro que cambia al volver a exportarlo o que no se puede volver a exportar",
    "sesiones sin grabar o sin voz",
    "pasar de fuera_maximo",
    "otro spread, comisión o deslizamiento, o que no se vean ni se digan",
)
PESTANA = "hoja-inventada"
CABECERAS = [
    "dateStart",
    "side",
    "entryPrice",
    "initialSL",
    "avgClosePrice",
    "dateEnd",
    "rPnL",
]
FUENTE = "docs/validation/FUENTE-INVENTADA.md"
CITA_OPERATIVA = "sesgo en H4, liquidez en M15 y caja en M1"
CITA_NO_VISTO = "ese mes no lo he operado ni recorrido"
CITA_VISTO = "ese mes ya lo recorrí entero"
CITA_IDENTICAS = "son dos órdenes a la vez"
CITA_COSTES = "las medianas inventadas del historial"
CITAS = (CITA_OPERATIVA, CITA_NO_VISTO, CITA_VISTO, CITA_IDENTICAS, CITA_COSTES)

CAPITAL = Fraction(100000)
RIESGO = Fraction(500)
FIN_DE_ERROR = ". No se imprime ninguna fila ni ninguna cifra"
LINEAS_DE_SELLO = 8

Doc = dict[str, Any]
Cambio = Callable[[Doc], None]


# =========================================================================== los ayudantes


class Op(TypedDict):
    """Una operacion inventada: el mismo dict que recibe el oraculo y que da `guion.Fila(**op)`."""

    orden: int
    dia: str
    inicio: datetime
    fin: datetime
    direccion: int
    entrada: Decimal
    stop: Decimal | None
    salida: Decimal
    usd: Decimal


def madrid(dia: str, hora: str) -> datetime:
    """El instante UTC de una hora de Madrid, que en todos estos dias es tambien la de Praga."""
    local = datetime.fromisoformat(f"{dia}T{hora}").replace(tzinfo=ZoneInfo("Europe/Madrid"))
    return local.astimezone(UTC)


def op(
    dia: str,
    hora: str = "10:00",
    fin: str | None = None,
    *,
    d: str = "10",
    p: str = "5",
    lado: int = 1,
    entrada: str = "20000",
    usd: str | None = None,
) -> Op:
    """Una operacion con su D y su P en precio. `fin`: «HH:MM», «AAAA-MM-DD HH:MM», o 5 minutos
    despues. El USD, si no se dice, lleva el signo de P. El orden lo pone `numerar`."""
    inicio = madrid(dia, hora)
    if fin is None:
        cierre = inicio + timedelta(minutes=5)
    elif " " in fin:
        otro_dia, otra_hora = fin.split(" ")
        cierre = madrid(otro_dia, otra_hora)
    else:
        cierre = madrid(dia, fin)
    precio, avance = Decimal(entrada), Decimal(p)
    return {
        "orden": 0,
        "dia": dia,
        "inicio": inicio,
        "fin": cierre,
        "direccion": lado,
        "entrada": precio,
        "stop": precio - lado * Decimal(d),
        "salida": precio + lado * avance,
        "usd": avance.compare(Decimal(0)) if usd is None else Decimal(usd),
    }


def sin_stop(o: Op) -> Op:
    """La misma operacion, sin stop inicial."""
    otra = o.copy()
    otra["stop"] = None
    return otra


def numerar(ops: Sequence[Op]) -> list[Op]:
    """Las operaciones con su posicion en el libro, desde 1, en el orden en que vienen."""
    salida = []
    for n, o in enumerate(ops, start=1):
        otra = o.copy()
        otra["orden"] = n
        salida.append(otra)
    return salida


def ultimo_dia(mes: str) -> int:
    return calendar.monthrange(int(mes[:4]), int(mes[5:]))[1]


def mercado(mes: str) -> list[str]:
    """Los dias de lunes a viernes de un mes."""
    dias = [date.fromisoformat(f"{mes}-{n:02d}") for n in range(1, ultimo_dia(mes) + 1)]
    return [d.isoformat() for d in dias if d.weekday() < 5]


JULIO, ABRIL, AGOSTO, ENERO = (mercado(m) for m in LISTA)  # 23, 22, 22 y 23 dias


def repartir(dias: Sequence[str], n: int, **kw: Any) -> list[Op]:
    """`n` operaciones iguales, una por dia y hora: a las 10:00 en todos los dias, luego a las
    11:00, y asi. Con n = 3 x dias, tres al dia (10:00, 11:00 y 12:00)."""
    return [op(dias[i % len(dias)], f"{10 + i // len(dias)}:00", **kw) for i in range(n)]


def fila_de(o: Op, huso: str = "Europe/Madrid") -> list[str]:
    """La fila del libro, como texto, en el orden de CABECERAS y con las horas en `huso`."""

    def reloj(x: datetime) -> str:
        return x.astimezone(ZoneInfo(huso)).strftime("%Y/%m/%d %H:%M:%S")

    return [
        reloj(o["inicio"]),
        "buy" if o["direccion"] == 1 else "sell",
        str(o["entrada"]),
        "" if o["stop"] is None else str(o["stop"]),
        str(o["salida"]),
        reloj(o["fin"]),
        str(o["usd"]),
    ]


def escribir_libro(ruta: Path, filas: Sequence[Sequence[str]], cabeceras: Sequence[str]) -> None:
    """Un xlsx minimo, hecho con zipfile. Una celda vacia no se escribe."""

    def celda(ref: str, valor: str) -> str:
        return f'<c r="{ref}" t="inlineStr"><is><t>{valor}</t></is></c>'

    letras = "ABCDEFGH"
    xml = ['<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">']
    xml.append("<sheetData>")
    for n, valores in enumerate([list(cabeceras), *filas], start=1):
        celdas = "".join(celda(f"{letras[i]}{n}", v) for i, v in enumerate(valores) if v != "")
        xml.append(f'<row r="{n}">{celdas}</row>')
    xml.append("</sheetData></worksheet>")
    with zipfile.ZipFile(ruta, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr(
            "xl/workbook.xml",
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<sheets><sheet name="{PESTANA}" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        z.writestr("xl/worksheets/sheet1.xml", "".join(xml))


def recorte(texto: str, *nombres: str) -> str:
    """Un parametros.yaml con solo esos parametros, copiados tal cual."""
    bloques = re.split(r"(?m)^(?=  - nombre: )", texto)
    elegidos = [b for b in bloques if b.split("\n", 1)[0].removeprefix("  - nombre: ") in nombres]
    assert len(elegidos) == len(nombres)
    return "parametros:\n" + "".join(elegidos)


class Repo:
    """Un repo temporal con la copia del criterio, una fuente con todas las citas inventadas, sus
    libros (en `inventados/`) y su libros.yaml. La declaracion se escribe en `declaracion`."""

    def __init__(self, raiz: Path, replicas: int = 50) -> None:
        self.raiz = raiz
        self.declaracion = raiz / "declaracion.yaml"
        self.libros: Doc = {}
        for rel in CRITERIO:
            (raiz / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(RAIZ / rel, raiz / rel)
        entero = (RAIZ / PARAMETROS).read_text(encoding="utf-8")
        self.escribir(PARAMETROS, recorte(entero, "huso_operativa", "firma_base_perdida_diaria"))
        self.cambiar(FIDELIDAD, "replicas_remuestreo: 10000", f"replicas_remuestreo: {replicas}")
        self.escribir(FUENTE, "# Inventada\n\n" + "".join(f"- «{c}»\n" for c in CITAS))
        self.escribir_libros()

    def escribir(self, rel: str, texto: str) -> Path:
        ruta = self.raiz / rel
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto, encoding="utf-8", newline="\n")
        return ruta

    def cambiar(self, rel: str, viejo: str, nuevo: str) -> None:
        """Cambia un texto que aparece UNA vez en la copia de un yaml del criterio."""
        texto = (self.raiz / rel).read_text(encoding="utf-8")
        assert texto.count(viejo) == 1, viejo
        self.escribir(rel, texto.replace(viejo, nuevo))

    def escribir_libros(self) -> None:
        self.escribir("knowledge/corpus/libros.yaml", yaml.safe_dump({"libros": self.libros}))

    def libro(
        self,
        mes: str,
        filas: Sequence[Sequence[str]],
        huso: str = "Europe/Madrid",
        cabeceras: Sequence[str] = CABECERAS,
    ) -> Path:
        """Escribe el libro de un mes y lo declara en libros.yaml, con sus horas en `huso`."""
        ruta = self.raiz / "inventados" / f"libro_{mes}.xlsx"
        ruta.parent.mkdir(parents=True, exist_ok=True)
        escribir_libro(ruta, filas, cabeceras)
        self.libros[sha256_de(ruta)] = {
            "fichero": ruta.name,
            "lecturas": [{"formato": "AAAA/MM/DD HH:MM:SS", "huso": huso}],
            "medida": "inventada, para el test",
            "declarado_el": "2026-12-22",
            "fuente": ["ADR-0039"],
        }
        self.escribir_libros()
        return ruta

    def declarar(self, doc: Any) -> Path:
        texto = yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=1000)
        return self.escribir("declaracion.yaml", texto)


def del_trader(*, visto: bool = False, tarde: bool = False) -> Doc:
    """La declaracion del trader sobre un mes."""
    cita = CITA_VISTO if visto else CITA_NO_VISTO
    return {"cita": cita, "fuente": FUENTE, "lo_habia_visto": visto, "tarde": tarde}


def comprobado(mes: str, filas: int) -> Doc:
    """El bloque de un mes comprobado, grabado entero, sin dias sin velas y con horario de 09:30 a
    12:00. La ruta y el sha son de mentira hasta que `preparar` escribe el libro."""
    return {
        "estado": "comprobado",
        "declaracion_del_trader": del_trader(),
        "libro": {
            "ruta": f"C:/inventado/{mes}.xlsx",
            "sha256": hashlib.sha256(mes.encode()).hexdigest(),
        },
        "pestana": PESTANA,
        "cabeceras": list(CABECERAS),
        "filas": filas,
        "grabado": {"primero": f"{mes}-01", "ultimo": f"{mes}-{ultimo_dia(mes)}"},
        "dias_sin_velas": {"dataset": "dataset-inventado", "dias": []},
        "unidad_minima": "0.01",
        "precio_por_punto": "1",
        "horario": {"huso": "Europe/Madrid", "tramos": [{"desde": "09:30", "hasta": "12:00"}]},
        "temporalidades": {"sesgo": "H4", "liquidez": "M15", "caja": "M1"},
        "filas_identicas": "sin comprobar",
    }


def no_valida(*causas: str, dias: int | str = 3) -> Doc:
    """El bloque de un mes «no válida». Lo que falto no se tiene que imprimir nunca."""
    return {
        "estado": "no válida",
        "que_falto": "zzz: un texto libre, 20123.45 el 2024-04-09",
        "dias_operados": dias,
        "causas": list(causas),
    }


def saltado() -> Doc:
    return {
        "estado": "saltado",
        "motivo": "ya operado o recorrido",
        "declaracion_del_trader": del_trader(visto=True),
    }


def costes(meses: Mapping[str, str], comision: str = "0") -> Doc:
    """`costes_reales` leidos: por mes, su mediana o «no cubre»."""
    return {"cita": CITA_COSTES, "fuente": FUENTE, "comision": comision, "meses": dict(meses)}


@dataclass
class Caso:
    """Una declaracion y las operaciones de cada mes comprobado."""

    doc: Doc
    filas: dict[str, list[Op]]


def caso(meses: Mapping[str, Sequence[Op] | Doc], **raiz: Any) -> Caso:
    """Un caso: por mes, sus operaciones (queda comprobado) o su bloque ya hecho. `raiz` cambia
    claves de la raiz de la declaracion."""
    bloques: Doc = {}
    filas: dict[str, list[Op]] = {}
    for mes, que in meses.items():
        if isinstance(que, dict):
            bloques[mes] = que
        else:
            filas[mes] = numerar(que)
            bloques[mes] = comprobado(mes, len(que))
    doc: Doc = {
        "declarado_el": "2027-01-10",
        "rama": "trabajo/entrada-inventada",
        "operativa": {"cita": CITA_OPERATIVA, "fuente": FUENTE, "tarde": False},
        "meses": bloques,
        "caso_no_previsto_tarde": False,
        "apalancamiento": "1:20",
        "costes_reales": "sin leer",
    }
    return Caso(copy.deepcopy(doc | raiz), filas)


def con_dos_que_no_valen(julio: Doc, abril: Doc, p: str = "5", **raiz: Any) -> Caso:
    """Julio y abril, sin medir; agosto (66) y enero (69), tres compras iguales por dia."""
    return caso(
        {
            "2024-07": julio,
            "2024-04": abril,
            "2024-08": repartir(AGOSTO, 66, p=p),
            "2024-01": repartir(ENERO, 69, p=p),
        },
        **raiz,
    )


def base(p: str = "5", **raiz: Any) -> Caso:
    """El caso de siempre: julio (69) y abril (66), tres compras iguales por dia de mercado."""
    return caso({"2024-07": repartir(JULIO, 69, p=p), "2024-04": repartir(ABRIL, 66, p=p)}, **raiz)


def _hasta(doc: Doc, ruta: str) -> tuple[Any, str]:
    *camino, clave = ruta.split(".")
    nodo: Any = doc
    for paso in camino:
        nodo = nodo[paso]
    return nodo, clave


def pon(ruta: str, valor: Any) -> Cambio:
    """El cambio que pone `valor` en una ruta como «meses.2024-07.filas»."""

    def cambio(doc: Doc) -> None:
        nodo, clave = _hasta(doc, ruta)
        nodo[clave] = copy.deepcopy(valor)

    return cambio


def quita(ruta: str) -> Cambio:
    def cambio(doc: Doc) -> None:
        nodo, clave = _hasta(doc, ruta)
        del nodo[clave]

    return cambio


def todos(*cambios: Cambio) -> Cambio:
    def cambio(doc: Doc) -> None:
        for c in cambios:
            c(doc)

    return cambio


def con_meses(*meses: str) -> Cambio:
    """Deja justo esos meses y en ese orden; el que no estaba, «no válida»."""

    def cambio(doc: Doc) -> None:
        doc["meses"] = {m: doc["meses"].get(m, no_valida("otra")) for m in meses}

    return cambio


def medir(
    comando: ModuleType, repo: Repo, declaracion: Path | None, libros: Sequence[str]
) -> tuple[int, list[str]]:
    codigo, lineas = comando.medir(repo.raiz, declaracion, list(libros))
    return int(codigo), list(lineas)


def preparar(
    repo: Repo,
    c: Caso,
    *,
    crudas: Mapping[str, Sequence[Sequence[str]]] | None = None,
    huso: str = "Europe/Madrid",
    cabeceras: Sequence[str] = CABECERAS,
) -> list[str]:
    """Escribe los libros del caso, pone su ruta y su sha en la declaracion y da los `--libro`.
    `crudas`: las filas ya como texto, en lugar de las de las operaciones."""
    repo.libros.clear()
    libros = []
    for mes, ops in c.filas.items():
        filas = (crudas or {}).get(mes) or [fila_de(o, huso) for o in ops]
        ruta = repo.libro(mes, filas, huso, cabeceras)
        c.doc["meses"][mes]["libro"] = {"ruta": ruta.as_posix(), "sha256": sha256_de(ruta)}
        libros.append(f"{mes}={ruta.as_posix()}")
    return libros


def lanzar(comando: ModuleType, repo: Repo, c: Caso, **kw: Any) -> tuple[int, list[str]]:
    """De punta a punta: escribe los libros y la declaracion, y llama a `medir`."""
    libros = preparar(repo, c, **kw)
    return medir(comando, repo, repo.declarar(c.doc), libros)


def resolver(comando: ModuleType, crit: Any, c: Caso) -> tuple[int, list[str]]:
    """El nucleo, sin libros ni disco: la misma salida que `medir`, sin el sello."""
    suyas = {mes: [comando.Fila(**o) for o in ops] for mes, ops in c.filas.items()}
    codigo, lineas, calculado = comando.resolver(crit, comando.interpretar(c.doc, crit), suyas)
    assert calculado == (codigo == 0 and lineas[0] == "## La medida")
    return int(codigo), list(lineas)


def con_memoria(cargar: Callable[[Path], Any]) -> Callable[[Path], Any]:
    """`cargar_el_criterio` sin repetir la lectura de siete yaml con los mismos bytes."""
    memoria: dict[tuple[bytes, ...], Any] = {}

    def cargar_una_vez(raiz: Path) -> Any:
        try:
            clave = tuple((raiz / rel).read_bytes() for rel in CRITERIO)
        except OSError:
            return cargar(raiz)
        if clave not in memoria:
            memoria[clave] = cargar(raiz)
        return memoria[clave]

    return cargar_una_vez


@pytest.fixture(scope="module")
def comando() -> Iterator[ModuleType]:
    """El guion, cargado por su ruta."""
    spec = importlib.util.spec_from_file_location("medir_premisa_nasdaq", COMANDO)
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["medir_premisa_nasdaq"] = modulo  # lo pide @dataclass al crear la clase
    try:
        spec.loader.exec_module(modulo)
        modulo.__dict__["cargar_el_criterio"] = con_memoria(modulo.cargar_el_criterio)
        yield modulo
    finally:
        sys.modules.pop("medir_premisa_nasdaq", None)


@pytest.fixture(scope="module")
def repo(tmp_path_factory: pytest.TempPathFactory) -> Repo:
    """El repo temporal de los tests que no tocan el criterio. Tapa el `repo` de conftest."""
    return Repo(tmp_path_factory.mktemp("premisa") / "repo")


@pytest.fixture(scope="module")
def crit(comando: ModuleType, repo: Repo) -> Any:
    return comando.cargar_el_criterio(repo.raiz)


def rebajas(lineas: Sequence[str]) -> list[str]:
    return [x for x in lineas if x.startswith("rebaja: ")]


ROTULO = " [2024-01: lo operó en EURUSD]"


def sin_rotulo(lineas: Sequence[str]) -> list[str]:
    """Las lineas de una salida con enero medido, sin su rotulo."""
    assert all(x.endswith(ROTULO) for x in lineas if not x.startswith("## "))
    return [x.removesuffix(ROTULO) for x in lineas]


def linea(lineas: Sequence[str], inicio: str) -> str:
    """La unica linea que empieza asi."""
    [unica] = [x for x in lineas if x.startswith(inicio)]
    return unica


def seccion(lineas: Sequence[str], titulo: str) -> list[str]:
    """Las lineas de una seccion, sin su titulo."""
    resto = list(lineas[lineas.index(titulo) + 1 :])
    fin = next((i for i, x in enumerate(resto) if x.startswith("## ")), len(resto))
    return resto[:fin]


def con_r(forma: str, r: str, fin: str) -> str:
    """La linea de una forma cuando todas las replicas dan lo mismo."""
    return (
        f"{forma}: esperanza {r}; percentil 5 {r}; percentil 95 {r}; réplicas descartadas 0; {fin}"
    )


AMBIGUOS = ("libro/sha", "libro/lector", "libro/recuento", "libro/dia", "libro/unidad")


def comprobar_error(salida: tuple[int, list[str]], ident: str, contiene: str = "") -> None:
    """Un codigo 2: una linea, con su id y su final, sin ningun valor recibido. Lo inventado que
    no vale lleva «zzz»; ademas, ninguna fecha entera y ningun mes de fuera de la lista."""
    codigo, lineas = salida
    assert codigo == 2 and len(lineas) == 1, lineas
    texto = lineas[0]
    assert "\n" not in texto
    assert texto.startswith(f"ERROR [{ident}]: "), texto
    assert texto.endswith(FIN_DE_ERROR)
    assert contiene in texto
    assert "zzz" not in texto.casefold()
    assert not re.search(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}", texto)
    assert set(re.findall(r"\d{4}-\d{2}", texto)) <= set(LISTA)
    if ident in AMBIGUOS:
        assert "primero se comprueban la declaración y la escala de los precios" in texto


# =========================================================================== el ejemplo entero

EJEMPLO = [
    "## La medida",
    "N 135; meses: 2024-07, 2024-04",
    "fuera de la medida: sin stop inicial 0; D igual a 0 0",
    "control (signo de P tal cual frente al del resultado en USD): "
    "casan 135; no casan 0; sin signo 0",
    "2024-07: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "2024-04: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "## Costes reales",
    "sin leer",
    "## R por riesgo",
    "tal_cual: esperanza +0.5000; percentil 5 +0.5000; percentil 95 +0.5000; "
    "réplicas descartadas 0; lectura gana",
    "menos_spread: esperanza +0.3500; percentil 5 +0.3500; percentil 95 +0.3500; "
    "réplicas descartadas 0; lectura gana",
    "la lectura usa los valores sin redondear",
    "## Límites de cuenta",
    "tal_cual: d) no falla; e) no falla",
    "menos_spread: d) no falla; e) no falla",
    "operaciones que no entran en la cuenta (sin stop inicial o con D igual a 0): 0",
    "## Meses y avisos",
    "meses que no valieron: ninguno",
    "meses saltados: ninguno",
    "## Lectura",
    "las dos formas: gana",
    "LECTURA: gana, PROVISIONAL",
    "## Sin lectura",
    "D en puntos del índice: cuartil inferior 10.0000; mediana 10.0000; cuartil superior 10.0000",
    "no cabrían por margen con apalancamiento 1:20: 0",
    "tal_cual: deslizamiento por operación hasta la esperanza mínima, "
    "en puntos del índice: +4.0000",
    "menos_spread: deslizamiento por operación hasta la esperanza mínima, "
    "en puntos del índice: +2.5000",
    "fuera del horario declarado de 2024-07: 45",
    "tal_cual con lote fijo: esperanza +0.5000; percentil 5 +0.5000; percentil 95 +0.5000; "
    "réplicas descartadas 0; sin lectura",
    "menos_spread con lote fijo: esperanza +0.3500; percentil 5 +0.3500; percentil 95 +0.3500; "
    "réplicas descartadas 0; sin lectura",
]


def test_el_ejemplo_entero_hecho_a_mano(comando: ModuleType, repo: Repo) -> None:
    """45 dias de mercado (23 y 22) x 3 = 135. D = 10 y P = 5: R = 0,5 y (5 - 1,5) / 10 = 0,35, y
    como todas son iguales toda replica da lo mismo. Margen: 500 / 10 x 20000 / 20 = 50.000, caben.
    Deslizamiento: (0,5 - 0,1) / (1 / 10) = 4 y (0,35 - 0,1) x 10 = 2,5. Fuera de 09:30 a 12:00,
    las 45 de las 12:00. Detras, los ocho sha256."""
    codigo, lineas = lanzar(comando, repo, base())
    assert codigo == 0
    assert lineas[:-LINEAS_DE_SELLO] == EJEMPLO

    def sha(ruta: Path) -> str:
        return hashlib.sha256(ruta.read_bytes()).hexdigest()

    assert lineas[-LINEAS_DE_SELLO:] == [
        f"sha256 de la declaración: {sha(repo.declaracion)}",
        f"sha256 de PREMISA-NASDAQ.yaml: {sha(repo.raiz / PREMISA_NASDAQ)}",
        f"sha256 de PREMISA-COSTES.yaml: {sha(repo.raiz / PREMISA_COSTES)}",
        f"sha256 de MEDIDA-COSTES-2024.yaml: {sha(repo.raiz / MEDIDA)}",
        f"sha256 de META-TECHO-PAREJAS.yaml: {sha(repo.raiz / META)}",
        f"sha256 de criterio_fidelidad.yaml: {sha(repo.raiz / FIDELIDAD)}",
        f"sha256 de parametros.yaml: {sha(repo.raiz / PARAMETROS)}",
        f"sha256 de ftmo-2step-swing-100k.yaml: {sha(repo.raiz / PERFIL)}",
    ]


def _ventas(c: Caso) -> None:
    c.filas = {m: numerar(repartir(mercado(m), len(f), lado=-1)) for m, f in c.filas.items()}


def _stop_al_otro_lado(c: Caso) -> None:
    for ops in c.filas.values():
        for o in ops:
            o["stop"] = Decimal(20010)


def _abril_con_otra_escala(c: Caso) -> None:
    """Un punto del indice son 10 de precio, y el escalon, 0,1: todo por 10 da los mismos puntos."""
    c.filas["2024-04"] = numerar(repartir(ABRIL, 66, d="100", p="50", entrada="200000"))
    c.doc["meses"]["2024-04"] |= {"precio_por_punto": "10", "unidad_minima": "0.1"}


@pytest.mark.parametrize(
    "cambio",
    [
        pytest.param(_ventas, id="ventas"),
        pytest.param(_stop_al_otro_lado, id="M77"),
        pytest.param(_abril_con_otra_escala, id="M44-M176"),
    ],
)
def test_lo_que_no_cambia_ni_una_letra_del_ejemplo(
    comando: ModuleType, crit: Any, cambio: Callable[[Caso], None]
) -> None:
    """Ventas en lugar de compras, el stop al otro lado (D es un valor absoluto) o un mes con otra
    escala de precio: la D, la P y la entrada en puntos son las mismas. La escala que se declara
    si se imprime, tal cual."""
    c = base()
    cambio(c)
    codigo, lineas = resolver(comando, crit, c)
    otra = "2024-04: precio por punto 10; unidad mínima 0.1; días declarados sin velas 0"
    if otra in lineas:
        lineas[lineas.index(otra)] = EJEMPLO[5]
    assert (codigo, lineas) == (0, EJEMPLO)


# =========================================================================== 1. el criterio


def test_el_criterio_del_repo_se_lee(comando: ModuleType) -> None:
    """M01: los siete yaml de verdad, con el parametros.yaml entero."""
    crit = comando.cargar_el_criterio(RAIZ)
    assert comando.basta([50, 50], crit) and not comando.basta([50, 49], crit)
    assert (comando.CALCULO, comando.ERROR, comando.NO_CALCULA) == (0, 2, 3)


MINIMO = """\
declarado_el: "2027-01-10"
rama: trabajo/entrada-inventada
operativa: sin escribir
meses: {}
caso_no_previsto_tarde: false
apalancamiento: sin comprobar
costes_reales: sin leer
"""

CRITERIOS_ROTOS: list[tuple[str, str, str, str, str, tuple[str, ...]]] = [
    ("M02-clave", FIDELIDAD, '  esperanza_minima_r: "0.10"', '  zzz: "0.10"', "criterio/leer", ()),
    ("M02-yaml", META, "propios:\n", "propios: [\n", "criterio/leer", ()),
    (
        "M03",
        PREMISA_NASDAQ,
        "pasan del 5 % de las filas",
        "pasan de un 5 % de las filas",
        "criterio/frase",
        ("medidas.fuera_maximo",),
    ),
    (
        "M04-cuantos",
        PREMISA_NASDAQ,
        "si más de uno cayó por algo",
        "si más de varios cayó por algo",
        "criterio/frase",
        ("lectura.meses_que_no_valieron",),
    ),
    (
        "M04-lista",
        PREMISA_NASDAQ,
        "(solo estas causas, ",
        "(entre otras, ",
        "criterio/frase",
        ("lectura.meses_que_no_valieron",),
    ),
    (
        "M06-sobre",
        PREMISA_NASDAQ,
        "y nunca con menos de dos",
        "y nunca con menos de varios",
        "criterio/frase",
        ("lectura.sobre",),
    ),
    (
        "M06-antes",
        PREMISA_NASDAQ,
        "n_minimo o hay menos de dos meses",
        "n_minimo o hay menos de varios meses",
        "criterio/frase",
        ("lectura.antes_de_leer.cuando",),
    ),
    (
        "M06-insuficiente",
        PREMISA_NASDAQ,
        "además, o hay menos de dos meses",
        "además, o hay menos de varios meses",
        "criterio/frase",
        ("lectura.insuficiente",),
    ),
    (
        "M06-comision",
        PREMISA_NASDAQ,
        "comision: 0, salvo lo de costes_reales",
        "comision: nada, salvo lo de costes_reales",
        "criterio/frase",
        ("medidas.comision",),
    ),
    (
        "M06-comision-no-0",
        PREMISA_NASDAQ,
        "  comision: 0\n",
        "  comision: 2\n",
        "criterio/frase",
        ("medidas.comision", "condiciones.comision"),
    ),
    (
        "M06-provisional",
        PREMISA_NASDAQ,
        "una lectura gana es «gana, PROVISIONAL»",
        "una lectura gana es provisional",
        "criterio/frase",
        ("costes_reales.mientras_no_este_leido",),
    ),
    (
        "M06-distintas",
        PREMISA_NASDAQ,
        "lecturas_distintas: no_concluyente, por",
        "lecturas_distintas: gana, por",
        "criterio/frase",
        ("formas_del_spread.lecturas_distintas",),
    ),
    (
        "M06-enero",
        PREMISA_NASDAQ,
        "EURUSD; se dice junto a cualquier cifra que lo incluya",
        "EURUSD; se dice",
        "criterio/frase",
        ("meses.enero_de_2024",),
    ),
    (
        "M06-dateEnd",
        PREMISA_NASDAQ,
        "dateEnd, el instante de la salida",
        "dateEnd, la hora de la salida",
        "criterio/frase",
        ("hereda_de_medida_2024.columnas",),
    ),
    (
        "M06-orden",
        PREMISA_NASDAQ,
        "orden: [insuficiente, gana, no_gana, no_concluyente]",
        "orden: [insuficiente, gana, no_gana]",
        "criterio/frase",
        ("lectura.orden",),
    ),
    (
        "M09",
        PARAMETROS,
        "valor: saldo_corte_diario",
        "valor: saldo_inicial_cuenta",
        "criterio/base-diaria",
        (),
    ),
    ("M10", PREMISA_NASDAQ, "cuenta_usd: 100000", "cuenta_usd: 50000", "criterio/capital", ()),
]


@pytest.mark.parametrize(
    ("rel", "viejo", "nuevo", "ident", "claves"),
    [pytest.param(*resto, id=nombre) for nombre, *resto in CRITERIOS_ROTOS],
)
def test_un_criterio_que_no_casa_para(
    comando: ModuleType,
    tmp_path: Path,
    rel: str,
    viejo: str,
    nuevo: str,
    ident: str,
    claves: tuple[str, ...],
) -> None:
    """Un yaml cambiado para el comando, y si es una frase el mensaje nombra su clave."""
    repo = Repo(tmp_path / "repo")
    repo.cambiar(rel, viejo, nuevo)
    salida = medir(comando, repo, repo.escribir("declaracion.yaml", MINIMO), [])
    comprobar_error(salida, ident)
    assert not claves or any(c in salida[1][0] for c in claves)


def test_falta_un_yaml_del_criterio(comando: ModuleType, tmp_path: Path) -> None:
    """M02."""
    repo = Repo(tmp_path / "repo")
    (repo.raiz / META).unlink()
    salida = medir(comando, repo, repo.escribir("declaracion.yaml", MINIMO), [])
    comprobar_error(salida, "criterio/leer")


def test_las_causas_son_seis_y_la_ultima_lleva_comas(comando: ModuleType, crit: Any) -> None:
    """M05: valen las seis enteras y «otra»; los trozos de la sexta, no."""
    comando.interpretar(caso({"2024-07": no_valida(*CAUSAS, "otra")}).doc, crit)
    for trozo in ("otro spread", "comisión o deslizamiento", "que no se vean ni se digan"):
        with pytest.raises(comando.Parada) as parada:
            comando.interpretar(caso({"2024-07": no_valida(trozo)}).doc, crit)
        assert parada.value.ident == "declaracion/causa"


def _uno_sin_stop() -> Caso:
    """Julio con 70 filas y una sin stop: 1 de 70 es el 1,4 %."""
    julio = [*repartir(JULIO, 69), sin_stop(op("2024-07-01", "15:00"))]
    return caso({"2024-07": julio, "2024-04": repartir(ABRIL, 66)})


def _dos_caidos() -> Caso:
    """Julio y abril, caidos los dos por algo que depende del trader."""
    return con_dos_que_no_valen(no_valida(CAUSAS[3]), no_valida(CAUSAS[4]))


CRITERIOS_CAMBIADOS: list[tuple[str, str, str, str, Callable[[], Caso], str]] = [
    ("n", FIDELIDAD, "n_minimo: 100", "n_minimo: 136", base, "toca pedir 2024-08"),
    (
        "spread",  # (5 - 2,5) / 10 = 0,25
        PREMISA_NASDAQ,
        '  spread_puntos_del_indice: "1.5"',
        '  spread_puntos_del_indice: "2.5"',
        base,
        con_r("menos_spread", "+0.2500", "lectura gana"),
    ),
    (
        "esperanza",  # 0,35 ya no llega a 0,36
        FIDELIDAD,
        'esperanza_minima_r: "0.10"',
        'esperanza_minima_r: "0.36"',
        base,
        con_r("menos_spread", "+0.3500", "lectura no_concluyente"),
    ),
    (
        "alto",
        META,
        "percentil_alto: 95",
        "percentil_alto: 90",
        base,
        "tal_cual: esperanza +0.5000; percentil 5 +0.5000; percentil 90 +0.5000; "
        "réplicas descartadas 0; lectura gana",
    ),
    (
        "diaria",  # la primera del dia puede perder 500, que son el 0,5 % justo
        FIDELIDAD,
        'perdida_diaria_max: "0.03"',
        'perdida_diaria_max: "0.005"',
        base,
        "tal_cual: d) falla; e) no falla",
    ),
    (
        "total",  # la primera del mes baja a 99.500, menos de 99.600
        FIDELIDAD,
        'perdida_total_max: "0.06"',
        'perdida_total_max: "0.004"',
        base,
        "tal_cual: d) no falla; e) falla",
    ),
    (
        "riesgo",  # el 1,2 % son 1.200 USD: 1.200 / 10 x 20000 / 20 = 120.000
        PREMISA_COSTES,
        'riesgo_por_operacion_pct: "0.5"',
        'riesgo_por_operacion_pct: "1.2"',
        base,
        "no cabrían por margen con apalancamiento 1:20: 135",
    ),
    (
        "fuera",  # 1 de 70 pasa del 1 %
        PREMISA_NASDAQ,
        "pasan del 5 % de las filas",
        "pasan del 1 % de las filas",
        _uno_sin_stop,
        "NO CALCULA [fuera-maximo]: 2024-07: las filas sin stop inicial y las de D igual a 0 "
        "pasan de medidas.fuera_maximo; hay que declararlo «no válida»",
    ),
    (
        "caidos",
        PREMISA_NASDAQ,
        "si más de uno cayó",
        "si más de dos cayó",
        _dos_caidos,
        "LECTURA: gana, PROVISIONAL [2024-01: lo operó en EURUSD]",
    ),
]


@pytest.mark.parametrize(
    ("rel", "viejo", "nuevo", "hacer", "esperada"),
    [pytest.param(*resto, id=f"M07-{nombre}") for nombre, *resto in CRITERIOS_CAMBIADOS],
)
def test_una_cifra_cambiada_en_el_yaml_cambia_la_salida(
    comando: ModuleType,
    tmp_path: Path,
    rel: str,
    viejo: str,
    nuevo: str,
    hacer: Callable[[], Caso],
    esperada: str,
) -> None:
    """M07 y M08: ninguna cifra vive en el guion. El riesgo es POR CIENTO y las dos perdidas, una
    fraccion. Con el yaml sin tocar, la linea no sale."""
    repo = Repo(tmp_path / "repo")
    antes = resolver(comando, comando.cargar_el_criterio(repo.raiz), hacer())
    assert esperada not in antes[1]
    repo.cambiar(rel, viejo, nuevo)
    despues = resolver(comando, comando.cargar_el_criterio(repo.raiz), hacer())
    assert esperada in despues[1]


# =========================================================================== 2. la declaracion


def test_sin_declaracion_no_calcula(comando: ModuleType, tmp_path: Path) -> None:
    """M11: antes incluso que el criterio, que en una raiz vacia no esta."""
    assert comando.medir(tmp_path, None, []) == (
        3,
        ["NO CALCULA [sin-declaracion]: sin declaración no se lee ningún libro ni ninguna cifra"],
    )


def test_la_declaracion_minima_y_main(
    comando: ModuleType, repo: Repo, capsys: pytest.CaptureFixture[str]
) -> None:
    """M15 y M55, por la linea de comandos: sin ningun mes, N 0 y el primero de la lista. Un mes a
    medias no se declara, asi que es el que toca pedir."""
    ruta = repo.escribir("declaracion.yaml", MINIMO)
    argumentos = ["--raiz", str(repo.raiz), "--declaracion", str(ruta)]
    assert comando.main(argumentos) == 0
    assert capsys.readouterr().out == "N 0\ntoca pedir 2024-07\n"
    assert comando.main(["--raiz", str(repo.raiz)]) == 3


def test_main_con_sus_libros(
    comando: ModuleType, repo: Repo, capsys: pytest.CaptureFixture[str]
) -> None:
    c = base()
    libros = preparar(repo, c)
    argumentos = ["--raiz", str(repo.raiz), "--declaracion", str(repo.declarar(c.doc))]
    capsys.readouterr()
    assert comando.main([*argumentos, *(x for libro in libros for x in ("--libro", libro))]) == 0
    assert capsys.readouterr().out.splitlines()[:-LINEAS_DE_SELLO] == EJEMPLO


def test_el_guion_sale_con_su_codigo_y_en_utf_8(
    repo: Repo, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Lanzado como un guion y con la consola en cp1252."""
    cruda = io.BytesIO()
    consola = io.TextIOWrapper(cruda, encoding="cp1252", newline="\r\n")
    monkeypatch.setattr(sys, "stdout", consola)
    monkeypatch.setattr(sys, "argv", [str(COMANDO), "--raiz", str(repo.raiz)])
    with pytest.raises(SystemExit) as fin:
        runpy.run_path(str(COMANDO), run_name="__main__")
    consola.flush()
    escrito = cruda.getvalue()
    assert fin.value.code == 3
    assert "sin declaración".encode() in escrito and b"\r" not in escrito


COMPLETA = """\
declarado_el: "2027-02-20"
rama: trabajo/entrada-inventada
operativa:
  cita: "sesgo en H4, liquidez en M15 y caja en M1"
  fuente: docs/validation/INVENTADO.md
  tarde: false
meses:
  "2024-07":
    estado: comprobado
    declaracion_del_trader:
      cita: "julio no lo he operado ni recorrido"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: false
      tarde: true
    libro:
      ruta: "C:/inventado/julio.xlsx"
      sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    pestana: hoja-inventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
    filas: 71
    grabado: {primero: "2024-07-01", ultimo: "2024-07-31"}
    dias_sin_velas: {dataset: inventado-2024-07, dias: ["2024-07-04"]}
    unidad_minima: "0.01"
    precio_por_punto: "1"
    horario:
      huso: Europe/Madrid
      tramos: [{desde: "09:30", hasta: "12:00"}, {desde: "15:30", hasta: "18:00"}]
    temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
    filas_identicas:
      cita: "son dos órdenes a la vez"
      fuente: docs/validation/INVENTADO.md
  "2024-04":
    estado: no válida
    que_falto: "texto libre, que no se imprime"
    dias_operados: 12
    causas:
      - sesiones sin grabar o sin voz
      - otra
  "2024-08":
    estado: saltado
    motivo: ya operado o recorrido
    declaracion_del_trader:
      cita: "agosto ya lo recorrí entero"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: true
      tarde: false
caso_no_previsto_tarde: false
apalancamiento: "1:20"
costes_reales:
  cita: "mediana de julio, 1,9 puntos"
  fuente: docs/validation/INVENTADO.md
  comision: "0"
  meses:
    "2024-07": "1.9"
    "2026-10": "2.1"
    "2024-02": no cubre
"""


def test_la_declaracion_completa_del_informe(comando: ModuleType, crit: Any) -> None:
    """El ejemplo de la forma, tal cual: sus 71 filas en los 22 dias de julio con velas."""
    dias = [d for d in JULIO if d != "2024-07-04"]
    c = Caso(cargar_yaml(COMPLETA), {"2024-07": numerar(repartir(dias, 71))})
    assert resolver(comando, crit, c) == (0, ["N 71", "toca pedir 2024-01"])


def rica() -> Doc:
    """Una declaracion valida con los cuatro meses y de todo: dos comprobados, uno caido y uno
    saltado, filas identicas declaradas y costes leidos. Sus libros NO existen: si el comando los
    abriera antes de acabar con la declaracion, el error seria `libro/lector`."""
    c = caso(
        {
            "2024-07": repartir(JULIO, 3),
            "2024-04": no_valida(CAUSAS[3], "otra"),
            "2024-08": saltado(),
            "2024-01": repartir(ENERO, 3),
        },
        costes_reales=costes({"2024-07": "1.9", "2024-01": "no cubre", "2026-10": "2.1"}),
    )
    c.doc["meses"]["2024-07"]["filas_identicas"] = {"cita": CITA_IDENTICAS, "fuente": FUENTE}
    return c.doc


LIBROS_RICA = ["2024-07=C:/inventado/2024-07.xlsx", "2024-01=C:/inventado/2024-01.xlsx"]


def test_una_declaracion_buena_llega_a_los_libros(comando: ModuleType, repo: Repo) -> None:
    """M61: la de los casos de abajo, sin tocar, pasa entera y para en el primer libro."""
    comprobar_error(
        medir(comando, repo, repo.declarar(rica()), LIBROS_RICA), "libro/lector", "2024-07"
    )


J, A, G, E = (f"meses.{m}" for m in LISTA)
FORMA = "declaracion/forma"
MALAS: list[tuple[str, Cambio, str]] = [
    ("M13-falta", quita("declarado_el"), FORMA),
    ("M13-sobra", pon("zzz", 1), FORMA),
    ("M13-dia", pon("declarado_el", "2027-13-45"), FORMA),
    ("M13-rama", pon("rama", "  "), FORMA),
    ("M13-rama-numero", pon("rama", 7), FORMA),
    ("M13-mes-no-mapa", pon(A, "zzz"), FORMA),
    ("M13-filas-texto", pon(f"{J}.filas", "3"), FORMA),
    ("M13-filas-bool", pon(f"{J}.filas", True), FORMA),
    ("M13-filas-negativas", pon(f"{J}.filas", -3), FORMA),
    ("M13-identicas", pon(f"{J}.filas_identicas", "zzz"), FORMA),
    ("M14", pon(f"{J}.estado", "zzz a medias"), "declaracion/estado"),
    ("M14-falta", quita(f"{J}.estado"), FORMA),
    ("M16", quita(f"{J}.declaracion_del_trader"), FORMA),
    (
        "M18",
        pon(f"{J}.declaracion_del_trader", del_trader(visto=True)),
        "declaracion/trader",
    ),
    ("M20-falta", quita("operativa"), FORMA),
    ("M20-sin-cita", quita("operativa.cita"), FORMA),
    ("M20-sin-escribir", pon("operativa", "sin escribir"), "declaracion/operativa"),
    ("M20-otro-texto", pon("operativa", "zzz"), "declaracion/operativa"),
    ("M22", pon(f"{E}.temporalidades.caja", "zzz"), "declaracion/temporalidades"),
    ("M22-vacia", pon(f"{J}.temporalidades.caja", ""), "declaracion/temporalidades"),
    ("M23-operativa", pon("operativa.cita", "zzz no esta"), "declaracion/cita"),
    ("M23-trader", pon(f"{G}.declaracion_del_trader.cita", "zzz no esta"), "declaracion/cita"),
    ("M23-identicas", pon(f"{J}.filas_identicas.cita", "zzz no esta"), "declaracion/cita"),
    ("M25-vacia", pon("operativa.cita", ""), "declaracion/cita"),
    ("M25-espacios", pon(f"{J}.declaracion_del_trader.cita", "   "), "declaracion/cita"),
    ("M27-que-falto", quita(f"{A}.que_falto"), FORMA),
    ("M27-que-falto-vacio", pon(f"{A}.que_falto", "  "), FORMA),
    ("M27-dias", quita(f"{A}.dias_operados"), FORMA),
    ("M27-causas", quita(f"{A}.causas"), FORMA),
    ("M27-dias-texto", pon(f"{A}.dias_operados", "zzz"), FORMA),
    ("M27-dias-negativos", pon(f"{A}.dias_operados", -1), FORMA),
    ("M27-sin-ninguna", pon(f"{A}.causas", []), "declaracion/causa"),
    ("M28", pon(f"{A}.causas", ["zzz"]), "declaracion/causa"),
    ("M28-repetida", pon(f"{A}.causas", ["otra", "otra"]), "declaracion/causa"),
    ("M31", pon(f"{A}.libro", {"ruta": "C:/zzz.xlsx", "sha256": "0" * 64}), FORMA),
    ("M32-sin-motivo", quita(f"{G}.motivo"), FORMA),
    ("M32-sin-cita", quita(f"{G}.declaracion_del_trader"), FORMA),
    ("M32-otro-motivo", pon(f"{G}.motivo", "zzz se fue la luz"), "declaracion/motivo"),
    ("M32-no-visto", pon(f"{G}.declaracion_del_trader", del_trader()), "declaracion/trader"),
    (
        "M33",
        pon(f"{G}.declaracion_del_trader", del_trader(visto=True, tarde=True)),
        "declaracion/trader",
    ),
    ("M34-caso", quita("caso_no_previsto_tarde"), FORMA),
    ("M34-caso-true", pon("caso_no_previsto_tarde", True), FORMA),
    ("M34-caso-vacio", pon("caso_no_previsto_tarde", ""), FORMA),
    ("M34-apalancamiento", quita("apalancamiento"), FORMA),
    ("M34-costes", quita("costes_reales"), FORMA),
    ("M34-sin-velas", quita(f"{J}.dias_sin_velas"), FORMA),
    ("M34-operativa-tarde", quita("operativa.tarde"), FORMA),
    ("M34-operativa-tarde-texto", pon("operativa.tarde", "zzz"), FORMA),
    ("M34-tarde", quita(f"{J}.declaracion_del_trader.tarde"), FORMA),
    ("M34-tarde-texto", pon(f"{J}.declaracion_del_trader.tarde", "zzz"), FORMA),
    ("M34-visto-texto", pon(f"{J}.declaracion_del_trader.lo_habia_visto", "zzz"), FORMA),
    ("M35-ruta", pon(f"{J}.libro.ruta", "zzz/julio.xlsx"), "declaracion/libro"),
    ("M35-sha", pon(f"{J}.libro.sha256", "zzz"), "declaracion/libro"),
    ("M35-sha-mayusculas", pon(f"{J}.libro.sha256", "A" * 64), "declaracion/libro"),
    ("M35-pestana", pon(f"{J}.pestana", " "), "declaracion/libro"),
    ("M35-cabeceras", pon(f"{J}.cabeceras", CABECERAS[:-1]), "declaracion/cabeceras"),
    ("M35-orden", pon(f"{J}.cabeceras", CABECERAS[::-1]), "declaracion/cabeceras"),
    ("M35-control", pon(f"{J}.cabeceras", [*CABECERAS[:-1], "side"]), "declaracion/cabeceras"),
    ("M37-fuera", pon(f"{J}.grabado.primero", "2024-06-30"), "declaracion/dias"),
    ("M37-despues", pon(f"{J}.grabado.ultimo", "2024-08-01"), "declaracion/dias"),
    (
        "M37-inverso",
        pon(f"{J}.grabado", {"primero": "2024-07-20", "ultimo": "2024-07-10"}),
        "declaracion/dias",
    ),
    (
        "M39",  # sabado y domingo, y ninguna fila
        todos(
            pon(f"{J}.filas", 0),
            pon(f"{J}.grabado", {"primero": "2024-07-06", "ultimo": "2024-07-07"}),
        ),
        "declaracion/dias",
    ),
    (
        "M40-repetido",
        pon(f"{J}.dias_sin_velas.dias", ["2024-07-04", "2024-07-04"]),
        "declaracion/dias",
    ),
    ("M40-otro-mes", pon(f"{J}.dias_sin_velas.dias", ["2024-08-01"]), "declaracion/dias"),
    ("M40-sabado", pon(f"{J}.dias_sin_velas.dias", ["2024-07-06"]), "declaracion/dias"),
    ("M40-sin-dataset", pon(f"{J}.dias_sin_velas.dataset", ""), "declaracion/dias"),
    ("M42", pon(f"{J}.dias_sin_velas.dias", JULIO), "declaracion/dias"),
    ("M43-falta", quita(f"{J}.unidad_minima"), FORMA),
    ("M43-cero", pon(f"{J}.unidad_minima", "0"), "declaracion/unidad"),
    ("M43-negativa", pon(f"{J}.unidad_minima", "-0.01"), "declaracion/unidad"),
    ("M43-sin-comillas", pon(f"{J}.unidad_minima", 0.01), "declaracion/unidad"),
    ("M43-punto-cero", pon(f"{J}.precio_por_punto", "0.0"), "declaracion/unidad"),
    ("M43-punto-texto", pon(f"{J}.precio_por_punto", "zzz"), "declaracion/unidad"),
    ("M43-punto-cinco", pon(f"{J}.precio_por_punto", "5"), "declaracion/unidad"),
    ("M43-punto-cuarto", pon(f"{J}.precio_por_punto", "0.25"), "declaracion/unidad"),
    ("M43-punto-medio", pon(f"{J}.precio_por_punto", "0.5"), "declaracion/unidad"),
    ("M45-huso", pon(f"{J}.horario.huso", "Europe/Zzz"), "declaracion/horario"),
    ("M45-huso-minusculas", pon(f"{J}.horario.huso", "europe/madrid"), "declaracion/horario"),
    ("M45-sin-tramos", pon(f"{J}.horario.tramos", []), "declaracion/horario"),
    (
        "M45-hora",
        pon(f"{J}.horario.tramos", [{"desde": "9:30", "hasta": "12:00"}]),
        "declaracion/horario",
    ),
    (
        "M45-medianoche",
        pon(f"{J}.horario.tramos", [{"desde": "22:00", "hasta": "02:00"}]),
        "declaracion/horario",
    ),
    ("M46-cero", pon("apalancamiento", "1:0"), "declaracion/apalancamiento"),
    ("M46-negativo", pon("apalancamiento", "1:-20"), "declaracion/apalancamiento"),
    ("M46-ilegible", pon("apalancamiento", "zzz"), "declaracion/apalancamiento"),
    ("M46-numero", pon("apalancamiento", 20), "declaracion/apalancamiento"),
    ("M48-sin-comision", quita("costes_reales.comision"), FORMA),
    ("M48-comision", pon("costes_reales.comision", "zzz"), "declaracion/costes"),
    ("M48-negativa", pon("costes_reales.meses.2024-07", "-1.9"), "declaracion/costes"),
    ("M48-mediana", pon("costes_reales.meses.2024-07", "zzz"), "declaracion/costes"),
    ("M48-mediana-de-fuera", pon("costes_reales.meses.2026-10", "zzz"), "declaracion/costes"),
    ("M48-mes", pon("costes_reales.meses.2024-13", "1.9"), "declaracion/costes"),
    ("M49-sin-fuente", quita("costes_reales.fuente"), FORMA),
    ("M49-cita", pon("costes_reales.cita", "zzz no esta"), "declaracion/cita"),
    ("M50", quita("costes_reales.meses.2024-01"), "declaracion/costes"),
    ("M51", pon(f"{E}.unidad_minima", "0"), "declaracion/unidad"),
    ("M52", con_meses(*LISTA, "2024-02"), "declaracion/meses"),
    ("M53", con_meses("2024-07", "2024-08", "2024-01"), "declaracion/meses"),
    ("M54", con_meses("2024-04", "2024-07", "2024-08", "2024-01"), "declaracion/meses"),
]


@pytest.mark.parametrize(
    ("cambio", "ident"), [pytest.param(c, ident, id=nombre) for nombre, c, ident in MALAS]
)
def test_una_declaracion_mala_para_sin_abrir_ningun_libro(
    comando: ModuleType, repo: Repo, cambio: Cambio, ident: str
) -> None:
    doc = rica()
    cambio(doc)
    comprobar_error(medir(comando, repo, repo.declarar(doc), LIBROS_RICA), ident)


@pytest.mark.parametrize(
    "contenido",
    [
        pytest.param(None, id="M12-no-existe"),
        pytest.param(b"meses: [zzz", id="M12-roto"),
        pytest.param(b"rama: zzz\nrama: zzz\n", id="M12-clave-repetida"),
        pytest.param("rama: zzz inventó".encode("latin-1"), id="M12-no-es-utf-8"),
    ],
)
def test_una_declaracion_que_no_se_puede_leer(
    comando: ModuleType, repo: Repo, tmp_path: Path, contenido: bytes | None
) -> None:
    ruta = tmp_path / "zzz.yaml"
    if contenido is not None:
        ruta.write_bytes(contenido)
    comprobar_error(medir(comando, repo, ruta, []), "declaracion/leer")


def test_una_declaracion_que_no_es_un_mapa(comando: ModuleType, repo: Repo) -> None:
    """M13."""
    comprobar_error(medir(comando, repo, repo.declarar(["zzz"]), []), FORMA)


@pytest.mark.parametrize(
    "fuente",
    [
        pytest.param("docs/validation/ZZZ.md", id="M23-no-existe"),
        pytest.param("docs/validation/LATIN-1.md", id="M23-no-es-utf-8"),
        pytest.param("../fuera.md", id="M23-fuera"),
        pytest.param("{raiz}/" + FUENTE, id="M23-absoluta"),
        pytest.param("declaracion.yaml", id="M24-la-propia"),
        pytest.param("docs/../declaracion.yaml", id="M24-la-propia-con-rodeo"),
        pytest.param(PREMISA_NASDAQ, id="M24-un-yaml"),
        pytest.param(PERFIL, id="M24-el-perfil"),
        pytest.param("corpus/nota.md", id="M24-corpus"),
        pytest.param("data/nota.md", id="M24-data"),
        pytest.param("DATA/nota.md", id="M24-data-mayusculas"),
        pytest.param("docs/../data/nota.md", id="M24-data-con-rodeo"),
        pytest.param("docs/validation/../../data/nota.md", id="M24-data-desde-los-informes"),
        pytest.param(FUENTE.replace("/", "\\"), id="M23-barra-invertida"),
    ],
)
def test_una_fuente_que_no_vale(comando: ModuleType, repo: Repo, fuente: str) -> None:
    """La cita SI esta en el fichero siempre que este se puede leer: lo que falla es la fuente."""
    nota = f"«{CITA_OPERATIVA}»\n"
    for rel in ("corpus/nota.md", "data/nota.md"):
        repo.escribir(rel, nota)
    (repo.raiz.parent / "fuera.md").write_text(nota, encoding="utf-8")
    latina = repo.raiz / "docs" / "validation" / "LATIN-1.md"
    latina.write_bytes(f"{CITA_OPERATIVA} inventó".encode("latin-1"))
    doc = rica()
    doc["operativa"]["fuente"] = fuente.format(raiz=repo.raiz.as_posix())
    if fuente in (PREMISA_NASDAQ, PERFIL):
        doc["operativa"]["cita"] = "ADR-0"  # esta en los dos
    contiene = "UnicodeDecodeError" if "LATIN-1" in fuente else ""
    salida = medir(comando, repo, repo.declarar(doc), LIBROS_RICA)
    comprobar_error(salida, "declaracion/fuente", contiene)


def test_la_declaracion_no_se_cita_a_si_misma(comando: ModuleType, repo: Repo) -> None:
    """Guardada entre los informes: por el sitio valdria, y toda cita estaria en ella."""
    c = caso({})
    suya = "docs/validation/DECLARACION-INVENTADA.md"
    c.doc["operativa"]["fuente"] = suya
    ruta = repo.escribir(suya, repo.declarar(c.doc).read_text(encoding="utf-8"))
    comprobar_error(medir(comando, repo, ruta, []), "declaracion/fuente", "operativa")


@pytest.mark.parametrize(
    "libros",
    [
        pytest.param([], id="ninguno"),
        pytest.param(LIBROS_RICA[:1], id="falta-uno"),
        pytest.param([*LIBROS_RICA, "2024-04=C:/inventado/zzz.xlsx"], id="sobra-uno"),
        pytest.param([*LIBROS_RICA, LIBROS_RICA[0]], id="repetido"),
        pytest.param([LIBROS_RICA[0], "2024-01=C:/otra/zzz.xlsx"], id="otra-ruta"),
        pytest.param([*LIBROS_RICA, "zzz"], id="sin-mes"),
    ],
)
def test_los_libros_del_argumento_son_los_declarados(
    comando: ModuleType, repo: Repo, libros: list[str]
) -> None:
    comprobar_error(medir(comando, repo, repo.declarar(rica()), libros), "declaracion/argumento")


def test_la_ruta_de_un_libro_puede_llevar_un_igual(comando: ModuleType, repo: Repo) -> None:
    doc = rica()
    doc["meses"]["2024-07"]["libro"]["ruta"] = "C:/a=b/julio.xlsx"
    libros = ["2024-07=C:/a=b/julio.xlsx", LIBROS_RICA[1]]
    salida = medir(comando, repo, repo.declarar(doc), libros)
    comprobar_error(salida, "libro/lector", "2024-07")


def test_la_ruta_del_argumento_vale_con_barras_de_windows(comando: ModuleType, repo: Repo) -> None:
    libros = [r"2024-07=C:\inventado\2024-07.xlsx", LIBROS_RICA[1]]
    comprobar_error(medir(comando, repo, repo.declarar(rica()), libros), "libro/lector", "2024-07")


@pytest.mark.parametrize("comision", ["2.5", "-1", "0.01"])
def test_una_comision_distinta_de_0_no_calcula(
    comando: ModuleType, repo: Repo, comision: str
) -> None:
    """M47: sin abrir ningun libro, que aqui no existen."""
    doc = rica()
    doc["costes_reales"]["comision"] = comision
    assert medir(comando, repo, repo.declarar(doc), LIBROS_RICA) == (
        3,
        [
            "NO CALCULA [comision]: la comisión de costes_reales es distinta de 0 y cómo pasa a "
            "puntos lo decide la rama que lea ese historial"
        ],
    )


# =========================================================================== 3. los meses, y N

NO_VALIO = (
    "mes que no valió: {mes}; causa: {causa}; días operados: {dias}; "
    "qué faltó, en la declaración, meses.{mes}.que_falto"
)
SALTADO = "mes saltado: {mes}; motivo: ya operado o recorrido"
RESUELTOS = [NO_VALIO.format(mes="2024-08", causa="otra", dias=3), SALTADO.format(mes="2024-01")]

SOLO_N: list[tuple[str, Callable[[], Caso], list[str]]] = [
    ("M55", lambda: caso({"2024-07": no_valida("otra")}), ["N 0", "toca pedir 2024-04"]),
    (
        "M56",
        lambda: caso(
            {
                "2024-07": no_valida(CAUSAS[3], "otra", dias=12),
                "2024-04": no_valida("otra", dias="sin comprobar"),
                "2024-08": saltado(),
                "2024-01": saltado(),
            },
            operativa="sin escribir",
        ),
        [
            "N 0",
            "LECTURA: insuficiente",
            NO_VALIO.format(mes="2024-07", causa="sesiones sin grabar o sin voz | otra", dias=12),
            NO_VALIO.format(mes="2024-04", causa="otra", dias="sin comprobar"),
            SALTADO.format(mes="2024-08"),
            SALTADO.format(mes="2024-01"),
        ],
    ),
    (
        "M57",
        lambda: caso({"2024-07": no_valida("otra"), "2024-04": repartir(ABRIL, 66)}),
        ["N 66", "toca pedir 2024-08"],
    ),
    (
        "M109",
        lambda: caso({"2024-07": repartir(JULIO, 60), "2024-04": repartir(ABRIL, 39)}),
        ["N 99", "toca pedir 2024-08"],
    ),
    (
        "M110-M190",
        lambda: caso({"2024-07": repartir(JULIO, 150)}),
        ["N 150", "toca pedir 2024-04"],
    ),
    (
        "M88-M186",  # abril, comprobado y sin ninguna fila, no aporta: seria la cifra de julio solo
        lambda: caso({"2024-07": repartir(JULIO, 120), "2024-04": []}),
        ["N 120", "toca pedir 2024-08"],
    ),
    (
        "M112",
        lambda: caso(
            {
                "2024-07": repartir(JULIO, 60),
                "2024-04": repartir(ABRIL, 39),
                "2024-08": no_valida("otra"),
                "2024-01": saltado(),
            }
        ),
        ["N 99", "LECTURA: insuficiente", *RESUELTOS],
    ),
    (
        "M112-un-mes",
        lambda: caso(
            {
                "2024-07": repartir(JULIO, 120),
                "2024-04": [],
                "2024-08": no_valida("otra"),
                "2024-01": saltado(),
            }
        ),
        ["N 120", "LECTURA: insuficiente", *RESUELTOS],
    ),
    (
        "M112-ninguno",
        lambda: caso({m: repartir(mercado(m), 10) for m in LISTA[:3]} | {"2024-01": saltado()}),
        [
            "N 30",
            "LECTURA: insuficiente",
            "meses que no valieron: ninguno",
            SALTADO.format(mes="2024-01"),
        ],
    ),
    (
        "M133-insuficiente",
        lambda: caso({m: repartir(mercado(m), 10) for m in LISTA}),
        [
            "N 40 [2024-01: lo operó en EURUSD]",
            "LECTURA: insuficiente [2024-01: lo operó en EURUSD]",
            "meses que no valieron: ninguno [2024-01: lo operó en EURUSD]",
            "meses saltados: ninguno [2024-01: lo operó en EURUSD]",
        ],
    ),
    (
        "M114",  # 64 + 40 filas = 104; fuera 3 de 64 (4,7 %) y 2 de 40 (5 % justo): N = 99
        lambda: caso(
            {
                "2024-07": [*repartir(JULIO, 61), *(sin_stop(op(d, "15:00")) for d in JULIO[:3])],
                "2024-04": [*repartir(ABRIL, 38), *(op(d, "15:00", d="0") for d in ABRIL[:2])],
            }
        ),
        ["N 99", "toca pedir 2024-08"],
    ),
]


@pytest.mark.parametrize(
    ("hacer", "esperadas"), [pytest.param(h, x, id=nombre) for nombre, h, x in SOLO_N]
)
def test_solo_n(
    comando: ModuleType, crit: Any, hacer: Callable[[], Caso], esperadas: list[str]
) -> None:
    """Sin 100 operaciones o sin dos meses que aporten: ni esperanza, ni percentiles, ni nada."""
    assert resolver(comando, crit, hacer()) == (0, esperadas)


@pytest.mark.parametrize(
    ("hacer", "cabecera"),
    [
        pytest.param(
            lambda: caso({"2024-07": repartir(JULIO, 60), "2024-04": repartir(ABRIL, 40)}),
            "N 100; meses: 2024-07, 2024-04",
            id="M111",
        ),
        pytest.param(
            lambda: caso(
                {
                    "2024-07": saltado(),
                    "2024-04": repartir(ABRIL, 60),
                    "2024-08": repartir(AGOSTO, 60),
                }
            ),
            "N 120; meses: 2024-04, 2024-08",
            id="M58-M38",
        ),
        pytest.param(
            lambda: caso(
                {
                    "2024-07": repartir(JULIO, 50),
                    "2024-04": repartir(ABRIL, 30),
                    "2024-08": repartir(AGOSTO, 20),
                }
            ),
            "N 100; meses: 2024-07, 2024-04, 2024-08",
            id="M113",
        ),
    ],
)
def test_con_cien_y_dos_meses_se_calcula(
    comando: ModuleType, crit: Any, hacer: Callable[[], Caso], cabecera: str
) -> None:
    codigo, lineas = resolver(comando, crit, hacer())
    assert codigo == 0 and lineas[:2] == ["## La medida", cabecera]
    assert "LECTURA: gana, PROVISIONAL" in lineas


@pytest.mark.parametrize(
    ("agosto", "enero"),
    [
        pytest.param(repartir(AGOSTO, 66), repartir(ENERO, 66), id="M59"),
        pytest.param(no_valida("otra"), saltado(), id="M60"),
    ],
)
def test_un_mes_de_mas_no_calcula(comando: ModuleType, crit: Any, agosto: Any, enero: Any) -> None:
    """Con julio y abril ya habia 135 y dos meses: agosto y enero no tenian que entrar, se midan
    o no."""
    c = base()
    c = caso({**c.filas, "2024-08": agosto, "2024-01": enero})
    texto = "los meses anteriores de la lista ya bastaban; este no tenía que entrar"
    assert resolver(comando, crit, c) == (
        3,
        [
            f"NO CALCULA [mes-de-mas]: 2024-08: {texto}",
            f"NO CALCULA [mes-de-mas]: 2024-01: {texto}",
        ],
    )


def test_basta_y_meses_de_mas(comando: ModuleType, crit: Any) -> None:
    """El segundo mes no sobra nunca, por muchas que traiga el primero: hacen falta dos."""
    for ns, si in [([50, 50], True), ([100, 1], True), ([99], False), ([150], False)]:
        assert comando.basta(ns, crit) is si
    assert not comando.basta([150, 0], crit) and not comando.basta([98, 1], crit)
    de_mas = comando.meses_de_mas
    assert de_mas([("2024-07", 150), ("2024-04", 10)], crit) == []
    assert de_mas([("2024-07", 150), ("2024-04", 0), ("2024-08", 5)], crit) == []
    assert de_mas([("2024-07", 60), ("2024-04", 40), ("2024-08", 5)], crit) == ["2024-08"]


# =========================================================================== 4. el libro


def tres_filas() -> tuple[Caso, list[list[str]]]:
    """Julio con tres filas (los dias 1, 2 y 3, a las 10:00) y sus textos, para romper la del 2."""
    c = caso({"2024-07": repartir(JULIO, 3)})
    return c, [fila_de(o) for o in c.filas["2024-07"]]


CELDAS = [
    ("M67-vacia", 1, "", "la dirección: vacía"),
    ("M67-mayuscula", 1, "Buy", "la dirección: ilegible"),
    ("M67-long", 1, "long", "la dirección: ilegible"),
    ("M68-entrada-vacia", 2, "", "la entrada: vacía"),
    ("M68-texto", 2, "zzz", "la entrada: ilegible"),
    ("M68-coma", 2, "20000,5", "la entrada: ilegible"),
    ("M68-miles", 2, "20,000.5", "la entrada: ilegible"),
    ("M69-nan", 2, "NaN", "la entrada: ilegible"),
    ("M69-infinito", 4, "Infinity", "la salida: ilegible"),
    ("M69-guion-bajo", 4, "20_005", "la salida: ilegible"),
    ("M72", 3, "n/a", "el stop inicial: ilegible"),
    ("M73-stop", 3, "0", "el stop inicial: no positivo"),
    ("M73-entrada", 2, "-20000", "la entrada: no positivo"),
    ("M73-salida", 4, "0.0", "la salida: no positivo"),
    ("M79-abierta", 4, "", "la salida: vacía"),
    ("M78-vacia", 5, "", "el instante de la salida: vacía"),
    ("M78-formato", 5, "02/07/2024 10:05", "el instante de la salida: ilegible"),
    ("M78-otro-formato", 5, "2024-07-02 10:05:00", "el instante de la salida: ilegible"),
    ("M170-repetida", 5, "2024/10/27 02:30:00", "el instante de la salida: ilegible"),
    ("M68-usd-vacio", 6, "", "el resultado en USD: vacía"),
    ("M68-usd-coma", 6, "1,5", "el resultado en USD: ilegible"),
    ("M70-exponente-enorme", 6, "1e1000", "el resultado en USD: ilegible"),
]


@pytest.mark.parametrize(
    ("columna", "valor", "que"), [pytest.param(c, v, q, id=nombre) for nombre, c, v, q in CELDAS]
)
def test_una_celda_mala_para_y_no_se_ensena(
    comando: ModuleType, repo: Repo, columna: int, valor: str, que: str
) -> None:
    """M188: el mes y la columna; ni el valor ni la fila."""
    c, filas = tres_filas()
    filas[1][columna] = valor
    assert lanzar(comando, repo, c, crudas={"2024-07": filas}) == (
        2,
        [f"ERROR [libro/celda]: 2024-07: {que}{FIN_DE_ERROR}"],
    )


@pytest.mark.parametrize(
    ("stop", "columna", "valor", "que"),
    [
        pytest.param("", 4, "", "la salida: vacía", id="M82-sin-stop"),
        pytest.param("20000", 5, "zzz", "el instante de la salida: ilegible", id="M82-d-0"),
    ],
)
def test_una_fila_de_fuera_tambien_se_comprueba_entera(
    comando: ModuleType, repo: Repo, stop: str, columna: int, valor: str, que: str
) -> None:
    c, filas = tres_filas()
    filas[1][3], filas[1][columna] = stop, valor
    codigo, lineas = lanzar(comando, repo, c, crudas={"2024-07": filas})
    assert (codigo, lineas) == (2, [f"ERROR [libro/celda]: 2024-07: {que}{FIN_DE_ERROR}"])


@pytest.mark.parametrize(
    ("columna", "valor", "n"),
    [
        pytest.param(6, "5.68e-14", 40, id="M70"),
        pytest.param(3, "", 39, id="M71"),
        pytest.param(3, "20000", 39, id="M74"),
        pytest.param(4, "20005.005", 40, id="M76"),
        pytest.param(3, "20010", 40, id="M77"),
        pytest.param(5, "2024/07/03 10:00:00", 40, id="M81"),
        pytest.param(5, "2024/07/06 11:00:00", 40, id="M166"),
        pytest.param(1, " buy ", 40, id="direccion-con-espacios"),
        pytest.param(2, " 20000 ", 40, id="precio-con-espacios"),
    ],
)
def test_una_celda_rara_que_vale(
    comando: ModuleType, repo: Repo, columna: int, valor: str, n: int
) -> None:
    """Sobre la tercera de 40 filas, la del 3 de julio a las 10:00."""
    c = caso({"2024-07": repartir(JULIO, 40)})
    filas = [fila_de(o) for o in c.filas["2024-07"]]
    filas[2][columna] = valor
    assert lanzar(comando, repo, c, crudas={"2024-07": filas}) == (
        0,
        [f"N {n}", "toca pedir 2024-04"],
    )


@pytest.mark.parametrize(
    ("columna", "valor", "ident"),
    [
        pytest.param(3, "19990.005", "libro/unidad", id="M75"),
        pytest.param(5, "2024/07/02 09:59:59", "libro/horas", id="M80"),
        pytest.param(0, "", "libro/recuento", id="M66"),
        pytest.param(0, "2024/08/02 10:00:00", "libro/recuento", id="M64"),
        pytest.param(0, "2024/07/06 09:00:00", "libro/dia", id="M65-sabado"),
        pytest.param(0, "02-07-2024 zzz", "libro/lector", id="M187"),
    ],
)
def test_una_fila_que_no_puede_estar(
    comando: ModuleType, repo: Repo, columna: int, valor: str, ident: str
) -> None:
    c, filas = tres_filas()
    filas[1][columna] = valor
    comprobar_error(lanzar(comando, repo, c, crudas={"2024-07": filas}), ident, "2024-07")


def test_una_fila_en_un_dia_sin_velas(comando: ModuleType, repo: Repo) -> None:
    """M65."""
    c, _ = tres_filas()
    c.doc["meses"]["2024-07"]["dias_sin_velas"]["dias"] = ["2024-07-02"]
    comprobar_error(lanzar(comando, repo, c), "libro/dia", "2024-07")


@pytest.mark.parametrize("declaradas", [2, 4])
def test_el_recuento_no_dice_ninguno_de_los_dos_numeros(
    comando: ModuleType, repo: Repo, declaradas: int
) -> None:
    """M63."""
    c, _ = tres_filas()
    c.doc["meses"]["2024-07"]["filas"] = declaradas
    codigo, lineas = lanzar(comando, repo, c)
    comprobar_error((codigo, lineas), "libro/recuento", "2024-07")
    assert not re.search(r"\b[234]\b", lineas[0])


def test_el_mismo_libro_en_dos_meses(comando: ModuleType, repo: Repo) -> None:
    """M36: la misma pestana del mismo libro no puede ser la de los dos."""
    c = caso({"2024-07": repartir(JULIO, 3), "2024-04": repartir(ABRIL, 3)})
    [julio, _] = preparar(repo, c)
    c.doc["meses"]["2024-04"]["libro"] = c.doc["meses"]["2024-07"]["libro"]
    libros = [julio, julio.replace("2024-07=", "2024-04=")]
    salida = medir(comando, repo, repo.declarar(c.doc), libros)
    comprobar_error(salida, "declaracion/libro", "2024-04")


def test_otro_sha_otra_pestana_sin_declarar_y_sin_el_control(
    comando: ModuleType, repo: Repo
) -> None:
    """M61 y M62."""
    c, filas = tres_filas()
    libros = preparar(repo, c)
    bien = copy.deepcopy(c.doc)
    c.doc["meses"]["2024-07"]["libro"]["sha256"] = "1" * 64
    salida = medir(comando, repo, repo.declarar(c.doc), libros)
    comprobar_error(salida, "libro/sha", "2024-07")

    otra = copy.deepcopy(bien)
    otra["meses"]["2024-07"]["pestana"] = "zzz"
    salida = medir(comando, repo, repo.declarar(otra), libros)
    comprobar_error(salida, "libro/lector", "2024-07")

    repo.libros.clear()
    repo.escribir_libros()
    salida = medir(comando, repo, repo.declarar(bien), libros)
    comprobar_error(salida, "libro/lector", "2024-07")

    sin_control = [f[:-1] for f in filas]
    salida = lanzar(comando, repo, c, crudas={"2024-07": sin_control}, cabeceras=CABECERAS[:-1])
    comprobar_error(salida, "libro/lector", "2024-07")


def test_un_libro_en_utc_y_el_dia_de_madrid(comando: ModuleType, repo: Repo) -> None:
    """M86 y M87: las 22:30 UTC del 10 de julio son las 00:30 del 11 en Madrid, y las del 31, ya
    agosto. El dia sin velas dice en cual de los dos cae."""

    def con(o: Op, sin_velas: list[str]) -> tuple[int, list[str]]:
        c = caso({"2024-07": [*repartir(JULIO[:3], 3), o]})
        c.doc["meses"]["2024-07"]["dias_sin_velas"]["dias"] = sin_velas
        return lanzar(comando, repo, c, huso="UTC")

    del_once = op("2024-07-11", "00:30")
    assert fila_de(del_once, "UTC")[0] == "2024/07/10 22:30:00"
    assert con(del_once, ["2024-07-10"]) == (0, ["N 4", "toca pedir 2024-04"])
    comprobar_error(con(del_once, ["2024-07-11"]), "libro/dia", "2024-07")
    comprobar_error(con(op("2024-08-01", "00:30"), []), "libro/recuento", "2024-07")


def test_un_libro_con_solo_la_cabecera(comando: ModuleType, repo: Repo) -> None:
    """M88, de punta a punta."""
    c = caso({"2024-07": []})
    assert lanzar(comando, repo, c) == (0, ["N 0", "toca pedir 2024-04"])


IDENTICAS = (
    "NO CALCULA [filas-identicas]: 2024-07: hay filas idénticas en todo lo que se lee y "
    "filas_identicas está sin comprobar"
)


@pytest.mark.parametrize("fuera", [False, True], ids=["M83", "M83-de-las-de-fuera"])
def test_dos_filas_identicas(comando: ModuleType, crit: Any, fuera: bool) -> None:
    """M83 y M84: 20000.00 es 20000. Sin comprobar no calcula; declaradas ordenes distintas, se
    miden las dos (69 + 2 + 66 = 137), salvo que sean de las de fuera (135)."""
    una, otra = op("2024-07-05", "16:00"), op("2024-07-05", "16:00", entrada="20000.00")
    par = [sin_stop(una), sin_stop(otra)] if fuera else [una, otra]
    c = caso({"2024-07": [*repartir(JULIO, 69), *par], "2024-04": repartir(ABRIL, 66)})
    assert resolver(comando, crit, c) == (3, [IDENTICAS])
    c.doc["meses"]["2024-07"]["filas_identicas"] = {"cita": CITA_IDENTICAS, "fuente": FUENTE}
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert lineas[1] == ("N 135" if fuera else "N 137") + "; meses: 2024-07, 2024-04"


def test_dos_filas_que_se_distinguen_en_una_celda(comando: ModuleType, crit: Any) -> None:
    """M85."""
    par = [op("2024-07-05", "16:00"), op("2024-07-05", "16:00", usd="2")]
    c = caso({"2024-07": [*repartir(JULIO, 69), *par], "2024-04": repartir(ABRIL, 66)})
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0 and lineas[1].startswith("N 137;")


def test_un_error_en_el_segundo_libro_manda_y_no_dice_nada_del_primero(
    comando: ModuleType, repo: Repo
) -> None:
    """M89 y M90: julio, ademas, esta sin terminar (hasta el 30), pero el error manda."""
    c = caso({"2024-07": repartir(JULIO[:-1], 3), "2024-04": repartir(ABRIL, 3)})
    c.doc["meses"]["2024-07"]["grabado"]["ultimo"] = "2024-07-30"
    filas = [fila_de(o) for o in c.filas["2024-04"]]
    filas[2][6] = "zzz"
    assert lanzar(comando, repo, c, crudas={"2024-04": filas}) == (
        2,
        [f"ERROR [libro/celda]: 2024-04: el resultado en USD: ilegible{FIN_DE_ERROR}"],
    )


@pytest.mark.parametrize(
    "excepcion",
    [CriterioError("2024-07-05: zzz 20000.5"), RuntimeError("zzz"), KeyError("2024-07-05")],
    ids=["CriterioError", "RuntimeError", "KeyError"],
)
def test_una_excepcion_no_prevista_da_solo_su_tipo(
    comando: ModuleType, repo: Repo, monkeypatch: pytest.MonkeyPatch, excepcion: Exception
) -> None:
    """M91 y M187."""

    def revienta(*_: Any, **__: Any) -> None:
        raise excepcion

    monkeypatch.setattr(comando, "resolver", revienta)
    c, _ = tres_filas()
    comprobar_error(lanzar(comando, repo, c), "interno", type(excepcion).__name__)


def test_el_instante_de_la_salida(comando: ModuleType) -> None:
    """M170: la hora que se repite (27-10) y la que no existe (31-03) no se saben leer en Madrid;
    en UTC son una hora cualquiera. Y cada formato declarado se prueba en su turno."""
    barras, guiones = "AAAA/MM/DD HH:MM:SS", "AAAA-MM-DD HH:MM:SS"
    local, utc = Lectura(barras, "Europe/Madrid"), Lectura(guiones, "UTC")
    lee = comando.instante
    assert lee("2024/07/01 10:00:00", [local]) == datetime(2024, 7, 1, 8, 0, tzinfo=UTC)
    assert lee("2024/01/10 10:00:00", [local]) == datetime(2024, 1, 10, 9, 0, tzinfo=UTC)
    assert lee("2024/10/27 02:30:00", [local]) is None
    assert lee("2024/03/31 02:30:00", [local]) is None
    assert lee("2024-10-27 02:30:00", [local, utc]) == datetime(2024, 10, 27, 2, 30, tzinfo=UTC)
    for malo in ("", "ayer", "2024/07/01", "2024/13/01 10:00:00"):
        assert lee(malo, [local, utc]) is None
    assert lee("9999/12/31 23:59:59", [Lectura(barras, "America/New_York")]) is None


# =========================================================================== 5. los dias

Llamada = tuple[list[str], list[str]]


@pytest.fixture
def llamadas(comando: ModuleType, monkeypatch: pytest.MonkeyPatch) -> list[Llamada]:
    """Lo que recibe el remuestreo en cada llamada: el dia de cada operacion y la lista de dias."""
    vistas: list[Llamada] = []
    original = comando.percentil_exacto

    def espia(rs: Any, dias_op: Any, dias: Any, **kw: Any) -> Any:
        vistas.append((list(dias_op), list(dias)))
        return original(rs, dias_op, dias, **kw)

    monkeypatch.setattr(comando, "percentil_exacto", espia)
    return vistas


DEL_10_AL_19 = [d for d in JULIO if "2024-07-10" <= d <= "2024-07-19"]  # 8 dias
DESDE_EL_10 = [d for d in JULIO if d >= "2024-07-10"]  # 16 dias
DEL_10_AL_19_GRABADO = {"primero": "2024-07-10", "ultimo": "2024-07-19"}
LOS_BORDES_DE_FUERA = [sin_stop(op("2024-07-31")), op("2024-07-01", d="0")]


@pytest.mark.parametrize(
    ("ops", "cambios", "esperados"),
    [
        pytest.param(repartir(JULIO, 69), {"grabado": DEL_10_AL_19_GRABADO}, JULIO, id="M92-M101"),
        pytest.param(  # las dos que estiran son de las de fuera: 2 de 50, el 4 %
            [*repartir(DEL_10_AL_19, 48), *LOS_BORDES_DE_FUERA],
            {"grabado": DEL_10_AL_19_GRABADO},
            JULIO,
            id="M93",
        ),
        pytest.param(repartir(DEL_10_AL_19, 48), {}, JULIO, id="M94"),
        pytest.param(
            repartir([d for d in JULIO if d != "2024-07-04"], 66),
            {"dias_sin_velas": {"dataset": "inventado", "dias": ["2024-07-04"]}},
            [d for d in JULIO if d != "2024-07-04"],
            id="M95",
        ),
        pytest.param(
            repartir(DESDE_EL_10, 48),
            {"grabado": {"primero": "2024-07-10", "ultimo": "2024-07-31"}},
            DESDE_EL_10,
            id="M100",
        ),
        pytest.param(
            repartir(JULIO[:-1], 66),
            {
                "grabado": {"primero": "2024-07-01", "ultimo": "2024-07-30"},
                "dias_sin_velas": {"dataset": "inventado", "dias": ["2024-07-31"]},
            },
            JULIO[:-1],
            id="M106-sin-velas",
        ),
        pytest.param(  # un sabado: las filas lo estiran a los dos lados
            repartir(JULIO, 69),
            {"grabado": {"primero": "2024-07-06", "ultimo": "2024-07-06"}},
            JULIO,
            id="un-solo-dia-y-sin-mercado",
        ),
    ],
)
def test_los_dias_del_sorteo(
    comando: ModuleType,
    crit: Any,
    llamadas: list[Llamada],
    ops: list[Op],
    cambios: Doc,
    esperados: list[str],
) -> None:
    c = caso({"2024-07": ops, "2024-04": repartir(ABRIL, 66)})
    c.doc["meses"]["2024-07"] |= cambios
    assert resolver(comando, crit, c)[0] == 0
    assert llamadas and all(sorted(dias) == [*ABRIL, *esperados] for _, dias in llamadas)


def test_el_orden_en_que_se_juntan_los_meses(
    comando: ModuleType, crit: Any, llamadas: list[Llamada]
) -> None:
    """M88, M96 y M97: agosto no tiene filas y aporta sus dias; julio, saltado, no aporta ninguno.
    Se sortea en orden cronologico y, para ver si la lectura cambia, en el de la lista."""
    c = caso(
        {
            "2024-07": saltado(),
            "2024-04": repartir(ABRIL, 60),
            "2024-08": [],
            "2024-01": repartir(ENERO, 60),
        }
    )
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert sin_rotulo(lineas)[1] == "N 120; meses: 2024-04, 2024-08, 2024-01"
    assert {tuple(dias) for _, dias in llamadas} == {
        (*ENERO, *ABRIL, *AGOSTO),
        (*ABRIL, *AGOSTO, *ENERO),
    }


def test_una_operacion_que_cruza_la_medianoche_va_en_el_dia_en_que_abre(
    comando: ModuleType, crit: Any, llamadas: list[Llamada]
) -> None:
    """M99: en el sorteo, el dia de su dateStart: cuatro el 10 y tres el 11."""
    cruza = op("2024-07-10", "23:50", "2024-07-11 00:20")
    c = caso({"2024-07": [*repartir(JULIO, 69), cruza], "2024-04": repartir(ABRIL, 66)})
    assert resolver(comando, crit, c)[0] == 0
    por_dia = Counter(llamadas[0][0])
    assert (por_dia["2024-07-10"], por_dia["2024-07-11"]) == (4, 3)


@pytest.mark.parametrize(
    ("de_julio", "de_abril", "esperado"),
    [pytest.param(3, 2, 3, id="M194-cinco-dias"), pytest.param(3, 3, 0, id="M194-seis-dias")],
)
def test_en_tan_pocos_dias_que_se_veria_uno_no_calcula(
    comando: ModuleType, crit: Any, de_julio: int, de_abril: int, esperado: int
) -> None:
    """De 45 dias, k con operaciones: solo uno sale en k x ((46-k)^45 - (45-k)^45) de los 45^45
    sorteos. Con 5 dias son el 5,09 % (5,11 % de los que cogen algo), y con 6, el 2,04 %."""

    def en_pocos(dias: Sequence[str]) -> list[Op]:
        return [op(dia, f"{10 + i // 6}:{i % 6}0", p="4") for dia in dias for i in range(25)]

    c = caso({"2024-07": en_pocos(JULIO[:de_julio]), "2024-04": en_pocos(ABRIL[:de_abril])})
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == esperado
    if esperado == 3:
        assert lineas == [
            "NO CALCULA [pocos-dias]: las operaciones están en tan pocos días que un percentil "
            "podría ser el resultado de un solo día, que no se imprime nunca"
        ]


@pytest.mark.parametrize("con_operaciones", [1, 2, 3, 4])
def test_la_parte_de_un_dia_solo_se_cuenta_sorteo_a_sorteo(
    comando: ModuleType, con_operaciones: int
) -> None:
    """Los 4^4 = 256 sorteos de cuatro dias, uno a uno, contra la formula y con todo percentil. El
    alto cuenta lo que deja por encima: 95 es como 5. Con un dia, 175 sorteos cogen algo y los 175,
    ese solo: el 100 %, y no el 68 % de los 256."""
    dias = ["a", "b", "c", "d"]
    con = dias[:con_operaciones]
    sorteos = [set(s) & set(con) for s in product(dias, repeat=4)]
    parte = Fraction(sum(len(s) == 1 for s in sorteos), sum(bool(s) for s in sorteos))
    for p in range(1, 100):
        for crit in (
            SimpleNamespace(p_bajo=p, p_alto=0),
            SimpleNamespace(p_bajo=100, p_alto=100 - p),
        ):
            assert comando.se_ve_un_dia(con * 3, dias, crit) is (parte >= Fraction(p, 100))


@pytest.mark.parametrize(
    ("en_la_lista", "esperado"),
    [pytest.param("-0.1", 3, id="M97-M192"), pytest.param("0.2", 0, id="M97-no-cambia")],
)
def test_si_el_orden_de_los_dias_cambia_la_lectura_no_calcula(
    comando: ModuleType,
    crit: Any,
    monkeypatch: pytest.MonkeyPatch,
    en_la_lista: str,
    esperado: int,
) -> None:
    """El percentil 5 se finge: 0,1 en orden cronologico y otro en el de la lista. Con -0,1 un
    gana pasa a no_concluyente; con 0,2 sigue en gana, y lo impreso es lo cronologico."""

    def fingido(
        rs: Any, dias_op: Any, dias: Sequence[str], *, replicas: int, semilla: int, percentil: int
    ) -> tuple[Fraction, int]:
        bajo = Fraction("0.1") if dias[0] == "2024-04-01" else Fraction(en_la_lista)
        return (bajo if percentil == 5 else Fraction("0.9")), 0

    monkeypatch.setattr(comando, "percentil_exacto", fingido)
    codigo, lineas = resolver(comando, crit, base())
    assert codigo == esperado
    if esperado == 3:
        assert lineas == [
            "NO CALCULA [orden-de-dias]: alguna lectura cambia según el orden en que se juntan "
            "los días de los meses, y ninguna clave lo fija"
        ]
    else:
        assert "tal_cual: esperanza +0.5000; percentil 5 +0.1000; " in linea(
            lineas, "tal_cual: esperanza"
        )


def test_el_percentil_es_exacto(comando: ModuleType) -> None:
    """M117: -1/3, -1/3 y 2/3 en un dia suman 0, y en Decimal, 1E-28; y tres dias de 1/3 dan 1/3.
    Con dos dias, uno de 1 y otro de -1, el percentil 0 es la replica que coge dos veces el malo y
    el 100, la que coge dos veces el bueno. Sin operaciones o sin dias, sin definir."""

    def lee(rs: list[str], dias_op: list[str], dias: list[str], percentil: int) -> Any:
        fracciones = [Fraction(r) for r in rs]
        return comando.percentil_exacto(
            fracciones, dias_op, dias, replicas=50, semilla=20261107, percentil=percentil
        )

    assert lee(["-1/3", "-1/3", "2/3"], ["a", "a", "a"], ["a"], 5) == (0, 0)
    assert lee(["1/3", "1/3", "1/3"], ["a", "b", "c"], ["a", "b", "c"], 5) == (Fraction(1, 3), 0)
    assert lee(["1", "-1"], ["a", "b"], ["a", "b"], 0) == (-1, 0)
    assert lee(["1", "-1"], ["a", "b"], ["a", "b"], 100) == (1, 0)
    assert lee([], [], ["a"], 5) == (None, 0) and lee(["1"], ["a"], [], 5) == (None, 0)


def test_una_replica_sin_operaciones_se_descarta(comando: ModuleType) -> None:
    """M98 y M94: con un dia de mercado vacio al lado, una de cada cuatro replicas no coge ninguna
    operacion y no cuenta; las demas dan 1."""
    valor, descartadas = comando.percentil_exacto(
        [Fraction(1)], ["a"], ["a", "b"], replicas=50, semilla=20261107, percentil=5
    )
    assert valor == 1 and 0 < descartadas < 50


@pytest.mark.parametrize("percentil", [5, 95])
def test_el_sorteo_es_el_de_la_funcion_del_repo(comando: ModuleType, percentil: int) -> None:
    """El mismo sorteo que `remuestreo_por_dias` (MEDIDA-COSTES-2024.yaml, remuestreo), con R
    enteros, donde los dos solo difieren en el redondeo de la division a 28 cifras."""
    dias = [f"dia-{n}" for n in range(9)]
    rs, dias_op = [2, -1, 3, -4, 1, 7, -2], [dias[n] for n in (0, 0, 2, 3, 3, 6, 8)]
    una = dict(replicas=200, semilla=20261107, percentil=percentil)
    posiciones = [
        PosicionCerrada(d, Decimal(r), Decimal(1), False, "", Decimal(0), Decimal(0))
        for r, d in zip(rs, dias_op, strict=True)
    ]
    esperado, descartadas = remuestreo_por_dias(posiciones, dias, **una)
    valor, suyas = comando.percentil_exacto([Fraction(r) for r in rs], dias_op, dias, **una)
    assert esperado is not None and suyas == descartadas
    assert abs(valor - Fraction(esperado)) < Fraction(1, 10**20)


def test_los_dias_de_mercado_de_un_mes(comando: ModuleType) -> None:
    """Agosto acaba en sabado: su ultimo dia de mercado es el 30."""
    assert comando.dias_de_mercado("2024-07", []) == JULIO and len(JULIO) == 23
    assert comando.dias_de_mercado("2024-08", [])[-1] == "2024-08-30"
    sin_dos = comando.dias_de_mercado("2024-07", ["2024-07-04", "2024-07-31"])
    assert len(sin_dos) == 21 and sin_dos[-1] == "2024-07-30"


# =========================================================================== 6. lo que corta


def test_pasar_de_fuera_maximo(comando: ModuleType) -> None:
    """M102 y M103: estricto, y sin dividir por 0 filas."""
    pasa = comando.pasa_de_fuera_maximo
    assert pasa(6, 100, 5) and pasa(1, 19, 5)
    assert not pasa(5, 100, 5) and not pasa(1, 20, 5) and not pasa(0, 0, 5)


FUERA_MAXIMO = (
    "NO CALCULA [fuera-maximo]: 2024-07: las filas sin stop inicial y las de D igual a 0 pasan de "
    "medidas.fuera_maximo; hay que declararlo «no válida»"
)
SIN_TERMINAR = (
    "NO CALCULA [mes-sin-terminar]: 2024-07: no llega al último día de mercado del mes; "
    "no se lee nada de él hasta que termine"
)


@pytest.mark.parametrize(
    ("sin", "con_0", "corta"),
    [
        pytest.param(6, 0, True, id="M102"),
        pytest.param(5, 0, False, id="M103"),
        pytest.param(3, 3, True, id="M104"),
        pytest.param(2, 3, False, id="M103-M184"),
    ],
)
def test_el_5_por_ciento_de_las_filas(
    comando: ModuleType, crit: Any, sin: int, con_0: int, corta: bool
) -> None:
    """Julio con 100 filas, de las que `sin` van sin stop y `con_0` con D igual a 0."""
    julio = [
        *repartir(JULIO, 100 - sin - con_0),
        *(sin_stop(op(d, "16:00")) for d in JULIO[:sin]),
        *(op(d, "17:00", d="0") for d in JULIO[:con_0]),
    ]
    c = caso({"2024-07": julio, "2024-04": repartir(ABRIL, 66)})
    codigo, lineas = resolver(comando, crit, c)
    if corta:
        assert (codigo, lineas) == (3, [FUERA_MAXIMO])
        return
    assert codigo == 0  # 100 - 5 de julio y 66 de abril
    assert lineas[1:3] == [
        "N 161; meses: 2024-07, 2024-04",
        f"fuera de la medida: sin stop inicial {sin}; D igual a 0 {con_0}",
    ]
    assert linea(lineas, "operaciones que no entran").endswith(": 5")


def test_un_mes_sin_terminar(comando: ModuleType, crit: Any) -> None:
    """M105 y M108: hasta el 30 de julio, y el 31 es de mercado. No dice a que dia llega, ni N, ni
    que mes toca."""
    c = caso({"2024-07": repartir(JULIO[:-1], 40)})
    c.doc["meses"]["2024-07"]["grabado"]["ultimo"] = "2024-07-30"
    assert resolver(comando, crit, c) == (3, [SIN_TERMINAR])


def test_agosto_hasta_el_viernes_30_esta_terminado(comando: ModuleType, crit: Any) -> None:
    """M106."""
    c = caso(
        {
            "2024-07": saltado(),
            "2024-04": repartir(ABRIL, 60),
            "2024-08": repartir(AGOSTO[:-1], 60),
        }
    )
    c.doc["meses"]["2024-08"]["grabado"]["ultimo"] = "2024-08-30"
    assert resolver(comando, crit, c)[0] == 0


def test_todos_los_cortes_juntos(comando: ModuleType, crit: Any) -> None:
    """M107: julio, por dos causas; abril, por otra."""
    c = caso(
        {
            "2024-07": [*repartir(JULIO[:-1], 10), sin_stop(op("2024-07-02", "16:00"))],
            "2024-04": [*repartir(ABRIL, 5), op("2024-04-01")],
        }
    )
    c.doc["meses"]["2024-07"]["grabado"]["ultimo"] = "2024-07-30"
    assert resolver(comando, crit, c) == (
        3,
        [FUERA_MAXIMO, SIN_TERMINAR, IDENTICAS.replace("2024-07", "2024-04")],
    )


# =========================================================================== 7. la lectura

INFIMO = Fraction("1e-30")


@pytest.mark.parametrize(
    ("n", "esperanza", "bajo", "alto", "lectura"),
    [
        pytest.param(100, "0.1", INFIMO, "0.5", "gana", id="M115"),
        pytest.param(100, Fraction("0.1") - INFIMO, "0.01", "0.5", "no_concluyente", id="M115-no"),
        pytest.param(99, "0.5", "0.4", "0.6", "no_concluyente", id="sin-n"),
        pytest.param(100, "0.5", "0", "0.6", "no_concluyente", id="M116-M117"),
        pytest.param(100, -INFIMO, "-0.3", "0.5", "no_gana", id="M118"),
        pytest.param(100, "0", "-0.1", "0.1", "no_concluyente", id="M119"),
        pytest.param(100, "0.05", "-0.1", Fraction("0.1") - INFIMO, "no_gana", id="M120"),
        pytest.param(100, "0.05", "-0.1", "0.1", "no_concluyente", id="M120-justo"),
        pytest.param(100, "0.2", "0.05", "0.09", "gana", id="M121"),
        pytest.param(100, "0.2", None, None, "no_concluyente", id="sin-percentil"),
        pytest.param(100, "-0.2", None, None, "no_gana", id="sin-percentil-y-pierde"),
    ],
)
def test_la_lectura_de_una_forma(
    comando: ModuleType, crit: Any, n: int, esperanza: Any, bajo: Any, alto: Any, lectura: str
) -> None:
    def f(x: Any) -> Fraction | None:
        return None if x is None else Fraction(x)

    assert comando.lectura_de_forma(n, f(esperanza), f(bajo), f(alto), crit) == lectura


def test_la_esperanza_justa_no_se_pierde_en_el_redondeo(comando: ModuleType, crit: Any) -> None:
    """M115 y M117: con D = 30, tres al dia de P 11,5, 11,5 y -9,5. Menos el spread, R son 1/3, 1/3
    y -11/30, que suman 0,3: la media de todos los dias es 0,1 justo, y en Decimal se queda por
    debajo. Tal cual, 13,5 / 30 / 3 = 0,15."""

    def tres(dias: list[str]) -> list[Op]:
        horas = (("10:00", "11.5"), ("11:00", "11.5"), ("12:00", "-9.5"))
        return [op(d, h, d="30", p=p) for d in dias for h, p in horas]

    codigo, lineas = resolver(comando, crit, caso({"2024-07": tres(JULIO), "2024-04": tres(ABRIL)}))
    assert codigo == 0
    assert con_r("tal_cual", "+0.1500", "lectura gana") in lineas
    assert con_r("menos_spread", "+0.1000", "lectura gana") in lineas
    assert "LECTURA: gana, PROVISIONAL" in lineas


@pytest.mark.parametrize(
    ("kw", "tal_cual", "menos_spread"),
    [
        pytest.param({"p": "-5"}, "-0.5000", "-0.6500", id="M118"),
        # D = 1000: 50 / 1000 = 0,05 y 48,5 / 1000: positiva, pero el percentil 95 no llega a 0,10
        pytest.param({"p": "50", "d": "1000"}, "+0.0500", "+0.0485", id="M120"),
    ],
)
def test_no_gana_en_las_dos_formas(
    comando: ModuleType, crit: Any, kw: Doc, tal_cual: str, menos_spread: str
) -> None:
    """M122 y M145: la misma en las dos, y los limites de cuenta no se comprueban."""
    c = caso({"2024-07": repartir(JULIO, 69, **kw), "2024-04": repartir(ABRIL, 66, **kw)})
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert con_r("tal_cual", tal_cual, "lectura no_gana") in lineas
    assert con_r("menos_spread", menos_spread, "lectura no_gana") in lineas
    assert seccion(lineas, "## Límites de cuenta") == [
        "no se comprueban: las dos formas no dan gana"
    ]
    assert seccion(lineas, "## Lectura") == ["las dos formas: no_gana", "LECTURA: no_gana"]


@pytest.mark.parametrize(
    ("pares", "impares", "tal_cual", "menos_spread"),
    [
        # todas de P = 1: 0,1 justo, y -0,05
        pytest.param("1", "1", ("+0.1000", "gana"), ("-0.0500", "no_gana"), id="M123-gana-no_gana"),
        # 23 dias a 0,7 y 22 a -0,3: 9,5 / 45 = 0,2111; y 0,15 menos, 0,0611
        pytest.param(
            "7",
            "-3",
            ("+0.2111", "gana"),
            ("+0.0611", "no_concluyente"),
            id="M123-gana-no_concluyente",
        ),
        # 23 dias a 0,55 y 22 a -0,45: 2,75 / 45 = 0,0611; y 0,15 menos, -0,0889
        pytest.param(
            "5.5",
            "-4.5",
            ("+0.0611", "no_concluyente"),
            ("-0.0889", "no_gana"),
            id="M123-no_concluyente-no_gana",
        ),
    ],
)
def test_las_dos_formas_que_no_dan_lo_mismo(
    comando: ModuleType,
    crit: Any,
    pares: str,
    impares: str,
    tal_cual: tuple[str, str],
    menos_spread: tuple[str, str],
) -> None:
    """M123 y M145: tres operaciones iguales al dia, y los dias alternan `pares` e `impares`. Los
    percentiles, con 45 dias que se apartan 0,5 de la media, caen a unos 0,12 de ella."""

    def alternos(dias: list[str]) -> list[Op]:
        return [
            op(d, f"{10 + h}:00", p=impares if i % 2 else pares)
            for i, d in enumerate(dias)
            for h in range(3)
        ]

    c = caso({"2024-07": alternos(JULIO), "2024-04": alternos(ABRIL)}, caso_no_previsto_tarde="zzz")
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    for forma, (esperanza, lectura) in (("tal_cual", tal_cual), ("menos_spread", menos_spread)):
        suya = linea(lineas, f"{forma}: esperanza")
        assert suya.startswith(f"{forma}: esperanza {esperanza};")
        assert suya.endswith(f"; lectura {lectura}")
    assert "no se comprueban: las dos formas no dan gana" in lineas
    # la rebaja que no es de la cuenta se ve si ALGUNA forma da gana (D5)
    con_gana = "gana" in (tal_cual[1], menos_spread[1])
    una = "rebaja: hubo un caso no previsto decidido con cifras de R ya leídas"
    assert seccion(lineas, "## Lectura") == [
        "las dos formas: no_concluyente, por el spread sin determinar",
        *([una] if con_gana else []),
        "LECTURA: no_concluyente",
    ]


TRADER = "rebaja: más de un mes cayó por algo que depende del trader: 2024-07, 2024-04"


@pytest.mark.parametrize(
    ("julio", "abril", "esperadas"),
    [
        pytest.param(no_valida(CAUSAS[3]), no_valida(CAUSAS[5]), [TRADER], id="M125"),
        pytest.param(no_valida("otra", CAUSAS[4]), no_valida(CAUSAS[1]), [TRADER], id="M30"),
        pytest.param(no_valida(CAUSAS[3]), no_valida("otra"), [], id="M126-M29"),
        pytest.param(no_valida(CAUSAS[3]), saltado(), [], id="M126-saltado"),
        pytest.param(no_valida("otra"), no_valida("otra"), [], id="M29-dos-otra"),
    ],
)
def test_los_meses_caidos_por_el_trader(
    comando: ModuleType, crit: Any, julio: Doc, abril: Doc, esperadas: list[str]
) -> None:
    codigo, rotuladas = resolver(comando, crit, con_dos_que_no_valen(julio, abril))
    lineas = sin_rotulo(rotuladas)
    assert codigo == 0 and "las dos formas: gana" in lineas
    assert rebajas(lineas) == esperadas
    final = "no_concluyente" if esperadas else "gana, PROVISIONAL"
    assert linea(lineas, "LECTURA: ") == f"LECTURA: {final}"


@pytest.mark.parametrize(
    ("ruta", "valor", "esperada", "aviso"),
    [
        pytest.param(
            "caso_no_previsto_tarde",
            "zzz el 2024-07-05",
            "rebaja: hubo un caso no previsto decidido con cifras de R ya leídas",
            "hubo un caso no previsto decidido con cifras de R ya leídas; "
            "cuál, en la declaración, caso_no_previsto_tarde",
            id="M127-M132",
        ),
        pytest.param(
            "meses.2024-04.declaracion_del_trader",
            del_trader(visto=True, tarde=True),
            "rebaja: incluye un mes que el trader reconoció tarde haber visto: 2024-04",
            "2024-04: el trader reconoció tarde que ya lo había visto",
            id="M129-M17",
        ),
        pytest.param(
            "meses.2024-04.declaracion_del_trader",
            del_trader(tarde=True),
            "",
            "2024-04: la declaración del trader llegó tarde",
            id="M19",
        ),
        pytest.param(
            "operativa.tarde",
            True,
            "",
            "la operativa se escribió después de empezar a operar",
            id="M21",
        ),
    ],
)
def test_lo_que_llega_tarde_se_dice_y_a_veces_rebaja(
    comando: ModuleType, crit: Any, ruta: str, valor: Any, esperada: str, aviso: str
) -> None:
    """Con los costes sin leer, un gana rebajado no es PROVISIONAL."""
    c = base()
    pon(ruta, valor)(c.doc)
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert seccion(lineas, "## Meses y avisos")[2:] == [aviso]
    assert seccion(lineas, "## Lectura") == (
        ["las dos formas: gana", esperada, "LECTURA: no_concluyente"]
        if esperada
        else ["las dos formas: gana", "LECTURA: gana, PROVISIONAL"]
    )
    assert "zzz" not in "\n".join(lineas)


def test_con_no_gana_no_hay_rebajas_pero_si_avisos(comando: ModuleType, crit: Any) -> None:
    """M130, M134 y M193: todo lo que rebajaria a la vez, sobre un no_gana; y ningun texto libre."""
    c = con_dos_que_no_valen(
        no_valida(CAUSAS[2]),
        no_valida(CAUSAS[5], dias=0),
        p="-5",
        caso_no_previsto_tarde="zzz 20123.45",
    )
    c.doc["operativa"]["tarde"] = True
    c.doc["meses"]["2024-08"]["declaracion_del_trader"] = del_trader(visto=True, tarde=True)
    c.doc["meses"]["2024-01"]["declaracion_del_trader"] = del_trader(tarde=True)
    codigo, rotuladas = resolver(comando, crit, c)
    lineas = sin_rotulo(rotuladas)
    assert codigo == 0
    assert seccion(lineas, "## Meses y avisos") == [
        NO_VALIO.format(mes="2024-07", causa=CAUSAS[2], dias=3),
        NO_VALIO.format(mes="2024-04", causa=CAUSAS[5], dias=0),
        "meses saltados: ninguno",
        "2024-08: el trader reconoció tarde que ya lo había visto",
        "2024-01: la declaración del trader llegó tarde",
        "la operativa se escribió después de empezar a operar",
        "hubo un caso no previsto decidido con cifras de R ya leídas; cuál, en la declaración, "
        "caso_no_previsto_tarde",
    ]
    assert seccion(lineas, "## Lectura") == ["las dos formas: no_gana", "LECTURA: no_gana"]
    assert "zzz" not in "\n".join(lineas) and "20123" not in "\n".join(lineas)


def test_enero_lleva_su_rotulo_en_toda_linea(comando: ModuleType, crit: Any) -> None:
    """M133 y M180: P = 0,5: R = 0,05 y -0,1. El deslizamiento es (0,05 - 0,1) / 0,1 = -0,5 y
    (-0,1 - 0,1) / 0,1 = -2, y el rotulo va detras de su frase."""
    c = caso(
        {
            "2024-07": repartir(JULIO, 60, p="0.5"),
            "2024-04": saltado(),
            "2024-08": no_valida("otra"),
            "2024-01": repartir(ENERO, 60, p="0.5"),
        }
    )
    codigo, lineas = resolver(comando, crit, c)
    rotulo = " [2024-01: lo operó en EURUSD]"
    assert codigo == 0
    assert all(x.endswith(rotulo) != x.startswith("## ") for x in lineas)
    assert f"N 120; meses: 2024-07, 2024-01{rotulo}" in lineas
    for forma, valor in (("tal_cual", "-0.5000"), ("menos_spread", "-2.0000")):
        assert linea(lineas, f"{forma}: deslizamiento") == (
            f"{forma}: deslizamiento por operación hasta la esperanza mínima, en puntos del "
            f"índice: {valor}; la esperanza ya está por debajo del mínimo{rotulo}"
        )


# =========================================================================== 8. los costes reales


@pytest.mark.parametrize(
    ("meses", "seccion_de_costes", "tal_cual", "menos_spread", "final"),
    [
        pytest.param(  # (69 x 0,45 + 66 x 0,5) / 135 = 64,05 / 135; el otro, 0,15 menos
            {"2024-07": "2.0", "2024-04": "1.5"},
            [
                "2024-07: spread mediano 2.0000; se resta además 0.5000",
                "2024-04: spread mediano 1.5000; se resta además 0.0000",
            ],
            "+0.4744",
            "+0.3244",
            "gana",
            id="M136-M143",
        ),
        pytest.param(
            {"2024-07": "1.2", "2024-04": "0"},
            [
                "2024-07: spread mediano 1.2000; se resta además 0.0000",
                "2024-04: spread mediano 0.0000; se resta además 0.0000",
            ],
            "+0.5000",
            "+0.3500",
            "gana",
            id="M137",
        ),
        pytest.param(  # julio (5 - 0,4) / 10 = 0,46 y abril 0,44: 60,78 / 135
            {"2024-07": "1.9", "2024-04": "no cubre", "2026-10": "2.1"},
            [
                "2024-07: spread mediano 1.9000; se resta además 0.4000",
                "2024-04: spread mediano 2.1000, el mayor de los que hay, porque el historial no "
                "lo cubre; se resta además 0.6000",
            ],
            "+0.4502",
            "+0.3002",
            "gana",
            id="M138-M139",
        ),
        pytest.param(  # 0,5 mas en los dos: 0,45 y 0,3
            {"2024-07": "no cubre", "2024-04": "no cubre", "2026-10": "2.0", "2026-11": "1.8"},
            [
                f"{mes}: spread mediano 2.0000, el mayor de los que hay, porque el historial no "
                "lo cubre; se resta además 0.5000"
                for mes in ("2024-07", "2024-04")
            ],
            "+0.4500",
            "+0.3000",
            "gana",
            id="M140",
        ),
        pytest.param(
            {"2024-07": "no cubre", "2024-04": "no cubre", "2026-10": "no cubre"},
            ["leídos, ningún mes cubierto"],
            "+0.5000",
            "+0.3500",
            "gana, PROVISIONAL",
            id="M141",
        ),
        pytest.param(  # 5,5 mas: (5 - 5,5) / 10 = -0,05 y -0,2; las 135 siguen casando
            {"2024-07": "7", "2024-04": "7.0"},
            [
                "2024-07: spread mediano 7.0000; se resta además 5.5000",
                "2024-04: spread mediano 7.0000; se resta además 5.5000",
            ],
            "-0.0500",
            "-0.2000",
            "no_gana",
            id="M142-M144",
        ),
    ],
)
def test_los_costes_reales(
    comando: ModuleType,
    crit: Any,
    meses: dict[str, str],
    seccion_de_costes: list[str],
    tal_cual: str,
    menos_spread: str,
    final: str,
) -> None:
    codigo, lineas = resolver(comando, crit, base(costes_reales=costes(meses)))
    assert codigo == 0
    assert seccion(lineas, "## Costes reales") == seccion_de_costes
    assert linea(lineas, "tal_cual: esperanza").startswith(f"tal_cual: esperanza {tal_cual};")
    assert linea(lineas, "menos_spread: esperanza").startswith(
        f"menos_spread: esperanza {menos_spread};"
    )
    assert linea(lineas, "control ").endswith("casan 135; no casan 0; sin signo 0")
    assert linea(lineas, "LECTURA: ") == f"LECTURA: {final}"


# =========================================================================== 9. la cuenta


def mov(dia: str, hora: str, fin: str, r: str, d: str = "10") -> Op:
    """Una operacion que acaba en `r` veces su D."""
    return op(dia, hora, fin, d=d, p=str(Decimal(r) * Decimal(d)))


def racha(dia: str, n: int, desde: int = 10, d: str = "10") -> list[Op]:
    """`n` operaciones de -1 R seguidas, una por hora y de cinco minutos cada una."""
    return [mov(dia, f"{h:02d}:00", f"{h:02d}:05", "-1", d) for h in range(desde, desde + n)]


def ganadoras(dia: str, n: int = 3) -> list[Op]:
    """`n` operaciones de +1,5 R seguidas."""
    return [mov(dia, f"{10 + i}:00", f"{10 + i}:05", "1.5") for i in range(n)]


Patron = Mapping[str, Sequence[Op]]


def que_gana(mes: str, patron: Patron | None = None, por_dia: int = 3) -> list[Op]:
    """Un mes que gana de sobra, con +1,5 R tres veces cada dia, salvo los dias de `patron`."""
    salida: list[Op] = []
    for dia in mercado(mes):
        salida.extend((patron or {}).get(dia, ganadoras(dia, por_dia)))
    return salida


D_EN_LAS_DOS = ["rebaja: falla d) en tal_cual", "rebaja: falla d) en menos_spread"]
X, Y = "2024-07-10", "2024-07-11"  # miercoles y jueves

# Cada dia normal suma 4,5 R, asi que sin los limites los dos meses ganan en las dos formas. Las
# cuentas van en R contra el corte del dia: tal cual, -1 R y un stop que cuesta 1; menos el spread,
# con D = 10, -1,15 R y un stop de 1,15. Cinco seguidas son 5 y 5,75: ninguna llega a 6.
PATRONES: dict[str, tuple[Patron, list[str]]] = {
    # con D = 7,5 el spread son 0,2 R: 5 x 1,2 = 6 justos; tal cual, 5
    "M147": ({X: racha(X, 5, d="7.5")}, D_EN_LAS_DOS[1:]),
    # la sexta gana, pero antes de sumarla pudo perder: 5 + 1 = 6
    "M148": ({X: [*racha(X, 5), mov(X, "15:00", "15:05", "2")]}, D_EN_LAS_DOS),
    # el minimo es 4 + 1 = 5, y la salida se pasa del stop: 4 + 2 = 6
    "M149": ({X: [*racha(X, 4), mov(X, "14:00", "14:05", "-2")]}, D_EN_LAS_DOS),
    # trece el primer dia: -13 R
    "M151-d-y-e": (
        {JULIO[0]: racha(JULIO[0], 13)},
        [
            "rebaja: falla d) en tal_cual",
            "rebaja: falla e) en tal_cual",
            "rebaja: falla d) en menos_spread",
            "rebaja: falla e) en menos_spread",
        ],
    ),
    # seis abiertas a la vez, que ganan las seis: al cerrar la primera, 6 stops
    "M152": ({X: [mov(X, f"10:0{i}", f"11:0{i}", "1.5") for i in range(6)]}, D_EN_LAS_DOS),
    "M152-cinco": ({X: [mov(X, f"10:0{i}", f"11:0{i}", "1.5") for i in range(5)]}, []),
    # la que abre justo a las 15:00 cuenta al sumar la que cierra a las 15:00: 4 + 2
    "M153": (
        {X: [*racha(X, 4), mov(X, "14:00", "15:00", "1.5"), mov(X, "15:00", "16:00", "1.5")]},
        D_EN_LAS_DOS,
    ),
    # cierran a la vez: al sumar la de +3, la de -1 sigue abierta: 4 + 2
    "M154": (
        {X: [*racha(X, 4), mov(X, "14:00", "15:00", "3"), mov(X, "14:30", "15:00", "-1")]},
        D_EN_LAS_DOS,
    ),
    # primero la de -2,2: 3 + 2,2 + 1 = 6,2 antes de sumar la de +3
    "M155": (
        {X: [*racha(X, 3), mov(X, "13:00", "15:00", "-2.2"), mov(X, "13:30", "15:00", "3")]},
        D_EN_LAS_DOS,
    ),
    # al reves en el libro: 3 + 2 = 5, y despues ya van 0
    "M155-al-reves": (
        {X: [*racha(X, 3), mov(X, "13:30", "15:00", "3"), mov(X, "13:00", "15:00", "-2.2")]},
        [],
    ),
    # la de +3 cierra la primera aunque sea la ultima fila: +3 - 5 - 1 = -3
    "M156": ({X: [*racha(X, 6, desde=12), mov(X, "10:00", "10:05", "3")]}, []),
    # la sexta abre despues de las cinco y gana al dia siguiente: solo la ven las 00:00
    "M157": ({X: [*racha(X, 5), mov(X, "17:00", f"{Y} 09:00", "1.5")]}, D_EN_LAS_DOS),
    # la misma, pero abre a las 00:00:00
    "M158": (
        {X: racha(X, 5), Y: [mov(Y, "00:00:00", "09:00", "1.5"), *ganadoras(Y)]},
        D_EN_LAS_DOS,
    ),
    # cierra a las 00:00:00: es del dia que empieza, con las otras cinco
    "M159": (
        {X: [*ganadoras(X), mov(X, "23:00", f"{Y} 00:00:00", "-1")], Y: racha(Y, 5)},
        D_EN_LAS_DOS,
    ),
    # abre y cierra a las 00:00:00: a esa hora estaba abierta
    "M160": (
        {X: racha(X, 5), Y: [mov(Y, "00:00:00", "00:00:00", "1.5"), *ganadoras(Y)]},
        D_EN_LAS_DOS,
    ),
    # el corte del 11 es -3, sin restar el stop de la abierta: 4 + 1 + 1 = 6 contra ese corte
    "M161": (
        {X: [*racha(X, 3), mov(X, "17:00", f"{Y} 20:00", "1.5")], Y: racha(Y, 5)},
        D_EN_LAS_DOS,
    ),
    # abierta del 8 al 10: cuenta en las cinco del 9
    "M162": (
        {
            "2024-07-08": [mov("2024-07-08", "10:00", f"{X} 20:00", "1.5")],
            "2024-07-09": racha("2024-07-09", 5),
        },
        D_EN_LAS_DOS,
    ),
    # abre el viernes 12 y cierra el sabado: no es ningun error
    "M166": (
        {
            "2024-07-12": [
                *ganadoras("2024-07-12"),
                mov("2024-07-12", "17:00", "2024-07-13 10:00", "1"),
            ]
        },
        [],
    ),
    # las 22:30 UTC del 10 son las 00:30 del 11 en Praga: seis el 11
    "M167": (
        {X: [*ganadoras(X), mov(X, "23:00", f"{Y} 00:30", "-1")], Y: racha(Y, 5)},
        D_EN_LAS_DOS,
    ),
    # las de fuera, abiertas todo el dia y con una perdida enorme, ni suman ni cuentan
    "M172": (
        {
            X: [
                *racha(X, 5),
                sin_stop(op(X, "09:00", "20:00", p="-500")),
                op(X, "09:30", "20:30", d="0", p="-400"),
            ]
        },
        [],
    ),
    # todo a partir de las 15:00, fuera del horario declarado
    "M173": ({X: [*racha(X, 5, desde=15), mov(X, "20:00", "20:05", "2")]}, D_EN_LAS_DOS),
    "M174": ({}, []),
}


def comprobar_cuenta(lineas: list[str], esperadas: list[str]) -> None:
    """Las dos formas ganan, asi que sin los limites la lectura seria gana; con las rebajas de la
    cuenta, y solo con ellas, pasa a no_concluyente."""
    assert "las dos formas: gana" in lineas
    assert rebajas(lineas) == esperadas
    final = "no_concluyente" if esperadas else "gana, PROVISIONAL"
    assert linea(lineas, "LECTURA: ") == f"LECTURA: {final}"
    for forma in ("tal_cual", "menos_spread"):
        d, e = (
            "falla" if f"rebaja: falla {letra}) en {forma}" in esperadas else "no falla"
            for letra in "de"
        )
        assert f"{forma}: d) {d}; e) {e}" in lineas


@pytest.mark.parametrize("nombre", PATRONES)
def test_los_limites_de_cuenta(comando: ModuleType, crit: Any, nombre: str) -> None:
    """El patron va en julio; abril gana entero."""
    patron, esperadas = PATRONES[nombre]
    c = caso({"2024-07": que_gana("2024-07", patron), "2024-04": que_gana("2024-04")})
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    comprobar_cuenta(lineas, esperadas)
    fuera = 2 if nombre == "M172" else 0
    assert linea(lineas, "operaciones que no entran").endswith(f": {fuera}")


@pytest.mark.parametrize("nombre", ["M151-d-y-e", "M152", "M154", "M155-al-reves", "M157", "M159"])
def test_los_limites_de_cuenta_de_punta_a_punta(
    comando: ModuleType, repo: Repo, nombre: str
) -> None:
    """Lo mismo, por `medir` y con sus libros."""
    patron, esperadas = PATRONES[nombre]
    c = caso({"2024-07": que_gana("2024-07", patron), "2024-04": que_gana("2024-04")})
    codigo, lineas = lanzar(comando, repo, c)
    assert codigo == 0
    comprobar_cuenta(lineas, esperadas)


ABRE_EL_31 = "2024-07-31"
CIERRA_EL_1 = "2024-08-01"


@pytest.mark.parametrize(
    ("meses", "esperadas"),
    [
        pytest.param(  # basta un mes, y puede ser el segundo
            {
                "2024-07": que_gana("2024-07"),
                "2024-04": que_gana(
                    "2024-04",
                    {"2024-04-10": [mov("2024-04-10", f"10:0{i}", "11:00", "1") for i in range(6)]},
                ),
            },
            D_EN_LAS_DOS,
            id="M151-abril",
        ),
        # julio son solo doce de -1 R, cuatro al dia: tal cual acaba en 94.000 justos, que no es
        # bajar de 94.000; con D = 15, 1,1 R cada una y 13,2 en total: 93.400. Si julio siguiera
        # operando, la siguiente podria perder y bajaria tambien tal cual
        pytest.param(
            {
                "2024-07": [o for dia in JULIO[:3] for o in racha(dia, 4, d="15")],
                "2024-04": que_gana("2024-04", por_dia=5),
            },
            ["rebaja: falla e) en menos_spread"],
            id="M150",
        ),
        pytest.param(  # -8 R al empezar cada mes: 96.000 en cada cuenta; en una sola, 92.000
            {
                "2024-07": que_gana("2024-07", {d: racha(d, 4) for d in JULIO[:2]}, por_dia=5),
                "2024-04": [*racha(ABRIL[0], 4), *racha(ABRIL[1], 4)],
            },
            [],
            id="M146",
        ),
        pytest.param(  # la de julio cierra en agosto y agosto no la ve: 5, y no 6
            {
                "2024-07": que_gana(
                    "2024-07",
                    {
                        ABRE_EL_31: [
                            *ganadoras(ABRE_EL_31),
                            mov(ABRE_EL_31, "18:00", f"{CIERRA_EL_1} 20:00", "1.5"),
                        ]
                    },
                ),
                "2024-04": saltado(),
                "2024-08": que_gana("2024-08", {CIERRA_EL_1: racha(CIERRA_EL_1, 5)}),
            },
            [],
            id="M171-agosto",
        ),
        pytest.param(  # y en la de julio si esta, a las 00:00 del 1 de agosto: 5 + 1
            {
                "2024-07": que_gana(
                    "2024-07",
                    {
                        ABRE_EL_31: [
                            *racha(ABRE_EL_31, 5),
                            mov(ABRE_EL_31, "17:00", f"{CIERRA_EL_1} 09:00", "1.5"),
                        ]
                    },
                ),
                "2024-04": saltado(),
                "2024-08": que_gana("2024-08"),
            },
            D_EN_LAS_DOS,
            id="M171-julio",
        ),
    ],
)
def test_una_cuenta_por_mes(
    comando: ModuleType, crit: Any, meses: dict[str, Any], esperadas: list[str]
) -> None:
    codigo, lineas = resolver(comando, crit, caso(meses))
    assert codigo == 0
    comprobar_cuenta(lineas, esperadas)


def test_el_dia_de_la_cuenta_es_el_de_la_firma(
    comando: ModuleType, crit: Any, tmp_path: Path
) -> None:
    """M168: Praga y Madrid dan los mismos instantes; con Nueva York en la copia del perfil, la que
    cierra a las 00:30 de Praga es del dia 10, y el 11 se queda en cinco."""
    otro = Repo(tmp_path / "repo")
    otro.cambiar(PERFIL, 'valor: "Europe/Prague"', 'valor: "America/New_York"')
    patron, _ = PATRONES["M167"]
    c = caso({"2024-07": que_gana("2024-07", patron), "2024-04": que_gana("2024-04")})
    comprobar_cuenta(resolver(comando, crit, c)[1], D_EN_LAS_DOS)
    nueva_york = comando.cargar_el_criterio(otro.raiz)
    comprobar_cuenta(resolver(comando, nueva_york, c)[1], [])


def test_todas_las_rebajas_a_la_vez(comando: ModuleType, crit: Any) -> None:
    """M128: todas a la vista, y la lectura es una."""
    patron = {AGOSTO[7]: racha(AGOSTO[7], 5, d="7.5")}  # el de M147
    c = caso(
        {
            "2024-07": no_valida("otra", CAUSAS[4]),
            "2024-04": no_valida(CAUSAS[1]),
            "2024-08": que_gana("2024-08", patron),
            "2024-01": que_gana("2024-01"),
        },
        caso_no_previsto_tarde="zzz",
    )
    c.doc["meses"]["2024-01"]["declaracion_del_trader"] = del_trader(visto=True, tarde=True)
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert seccion(sin_rotulo(lineas), "## Lectura") == [
        "las dos formas: gana",
        "rebaja: falla d) en menos_spread",
        TRADER,
        "rebaja: incluye un mes que el trader reconoció tarde haber visto: 2024-01",
        "rebaja: hubo un caso no previsto decidido con cifras de R ya leídas",
        "LECTURA: no_concluyente",
    ]


# --------------------------------------------------------------------------- la traza de saldos

Movimiento = tuple[Op, str]  # la operacion y su R; lo que cuesta cada stop va aparte


def saldos(
    comando: ModuleType, movs: Sequence[Movimiento], coste: str = "1", del_reves: bool = False
) -> Any:
    """`saldos_de_cuenta` con 100.000 de capital, 500 de riesgo y el dia de Praga. `del_reves` le
    da la lista al reves, cada una con su orden del libro."""
    ops = [
        comando.Medida(
            mes=o["dia"][:7],
            orden=n,
            dia=o["dia"],
            inicio=o["inicio"],
            fin=o["fin"],
            d=Fraction(10),
            p=Fraction(0),
            entrada=Fraction(20000),
            signo_usd=0,
        )
        for n, (o, _) in enumerate(movs, start=1)
    ]
    rs, stops = [Fraction(r) for _, r in movs], [Fraction(coste)] * len(movs)
    if del_reves:
        ops, rs = ops[::-1], rs[::-1]
    return comando.saldos_de_cuenta(ops, rs, stops, CAPITAL, RIESGO, ZoneInfo("Europe/Prague"))


def vista(traza: Any) -> list[tuple[str, str, int, int]]:
    """(dia, clase, corte, valor) de cada saldo; aqui todos son enteros."""
    assert all(s.corte.denominator == s.valor.denominator == 1 for s in traza)
    return [(s.dia.isoformat(), s.clase, int(s.corte), int(s.valor)) for s in traza]


def fallan(comando: ModuleType, traza: Any) -> tuple[str, ...]:
    return tuple(comando.fallos(traza, CAPITAL, Fraction(3, 100), Fraction(6, 100)))


def seguidas(dia: str, n: int, desde: int = 10, r: str = "-1") -> list[Movimiento]:
    return [(o, r) for o in racha(dia, n, desde)]


def test_la_traza_de_la_medianoche(comando: ModuleType) -> None:
    """M157: cinco de -1 R y otra que abre a las 17:00 y gana 1,5 R (750) al dia siguiente."""
    traza = saldos(comando, [*seguidas(X, 5), (op(X, "17:00", f"{Y} 09:00"), "1.5")])
    assert vista(traza) == [
        (X, "minimo", 100000, 99500),
        (X, "despues", 100000, 99500),
        (X, "minimo", 100000, 99000),
        (X, "despues", 100000, 99000),
        (X, "minimo", 100000, 98500),
        (X, "despues", 100000, 98500),
        (X, "minimo", 100000, 98000),
        (X, "despues", 100000, 98000),
        (X, "minimo", 100000, 97500),
        (X, "despues", 100000, 97500),
        (X, "medianoche", 100000, 97000),
        (Y, "minimo", 97500, 97000),
        (Y, "despues", 97500, 98250),
    ]
    assert fallan(comando, traza) == ("d",)


def test_la_traza_de_varios_dias(comando: ModuleType) -> None:
    """M162, M163 y M164: L, abierta del 8 al 10 a las 20:00, gana 1,5 R; el 9 no cierra nada, y se
    mira el corte menos su stop; el 10, otra de -1 R con L abierta. El primer corte es el capital, y
    ninguno resta el stop de L."""
    largo = (op("2024-07-08", "10:00", f"{X} 20:00"), "1.5")
    traza = saldos(comando, [largo, (op(X, "12:00"), "-1")])
    assert vista(traza) == [
        ("2024-07-08", "medianoche", 100000, 99500),
        ("2024-07-09", "medianoche", 100000, 99500),
        (X, "minimo", 100000, 99000),
        (X, "despues", 100000, 99500),
        (X, "minimo", 100000, 99000),
        (X, "despues", 100000, 100250),
    ]


def test_la_traza_de_un_fin_de_semana(comando: ModuleType) -> None:
    """M165: del viernes 12 al lunes 15 hay tres 00:00."""
    traza = saldos(comando, [(op("2024-07-12", "17:00", "2024-07-15 09:00"), "1.5")])
    assert vista(traza) == [
        ("2024-07-12", "medianoche", 100000, 99500),
        ("2024-07-13", "medianoche", 100000, 99500),
        ("2024-07-14", "medianoche", 100000, 99500),
        ("2024-07-15", "minimo", 100000, 99500),
        ("2024-07-15", "despues", 100000, 100750),
    ]


@pytest.mark.parametrize(
    ("operacion", "dia", "siguiente"),
    [
        pytest.param(op(Y, "00:00:00", "00:00:00"), X, Y, id="M160"),
        pytest.param(
            op("2024-01-10", "23:00", "2024-01-11 00:30"), "2024-01-10", "2024-01-11", id="M167"
        ),
    ],
)
def test_la_que_cierra_pasada_la_medianoche(
    comando: ModuleType, operacion: Op, dia: str, siguiente: str
) -> None:
    """Abierta a las 00:00 y sumada al dia que empieza. En enero, 00:30 son las 23:30 UTC."""
    assert vista(saldos(comando, [(operacion, "-1")])) == [
        (dia, "medianoche", 100000, 99500),
        (siguiente, "minimo", 100000, 99500),
        (siguiente, "despues", 100000, 99500),
    ]


@pytest.mark.parametrize(
    ("larga", "corta", "esperadas"),
    [
        # la corta abre a las 00:30 del 1 de abril: «24 horas mas» seria la 01:00 y la contaria
        pytest.param(
            op("2024-03-30", "12:00", "2024-04-01 12:00"),
            op("2024-04-01", "00:30", "01:00"),
            [("2024-03-30", 99500), ("2024-03-31", 99500)],
            id="M169-marzo",
        ),
        # la corta abre a las 23:30 del 27: «24 horas mas» serian las 23:00 y no la contaria
        pytest.param(
            op("2024-10-26", "12:00", "2024-10-28 12:00"),
            op("2024-10-27", "23:30", "2024-10-28 00:30"),
            [("2024-10-26", 99500), ("2024-10-27", 99000)],
            id="M169-octubre",
        ),
    ],
)
def test_las_00_00_son_las_del_reloj_en_el_cambio_de_hora(
    comando: ModuleType, larga: Op, corta: Op, esperadas: list[tuple[str, int]]
) -> None:
    traza = vista(saldos(comando, [(larga, "1"), (corta, "1")]))
    assert [(dia, valor) for dia, clase, _, valor in traza if clase == "medianoche"] == esperadas


def test_dos_en_la_misma_medianoche(comando: ModuleType) -> None:
    """El 10 cierran cuatro de -1 R: 98.000. Una abre a las 23:50 y cierra a las 00:00:00 del 11
    con -1 R, y otra abre a las 00:00:00: las dos estan abiertas. 98.000 - 1.000 = 97.000 contra
    100.000 son 3.000 justos; con una sola serian 2.500. El corte del 11 es 98.000."""
    cierra = (op(X, "23:50", f"{Y} 00:00:00"), "-1")
    abre = (op(Y, "00:00:00", "01:00"), "1")
    traza = saldos(comando, [*seguidas(X, 4), cierra, abre])
    assert vista(traza)[8:] == [
        (X, "medianoche", 100000, 97000),
        (Y, "minimo", 98000, 97000),
        (Y, "despues", 98000, 97500),
        (Y, "minimo", 98000, 97000),
        (Y, "despues", 98000, 98000),
    ]
    assert fallan(comando, traza) == ("d",)


def test_tres_que_cierran_a_la_vez(comando: ModuleType) -> None:
    """Con 1.500 perdidos, cierran a las 15:00 y en este orden -1 R, +2 R y -1 R. Al sumar la
    primera siguen abiertas las tres: 98.500 - 1.500 = 97.000, 3.000 justos."""
    tres = [(op(X, f"13:{m}", "15:00"), r) for m, r in (("00", "-1"), ("10", "2"), ("20", "-1"))]
    traza = saldos(comando, [*seguidas(X, 3), *tres])
    assert vista(traza)[6:] == [
        (X, "minimo", 100000, 97000),
        (X, "despues", 100000, 98000),
        (X, "minimo", 100000, 97000),
        (X, "despues", 100000, 99000),
        (X, "minimo", 100000, 98500),
        (X, "despues", 100000, 98500),
    ]
    assert fallan(comando, traza) == ("d",)
    # el empate lo rompe el orden del libro, no el de la lista
    movs = [*seguidas(X, 3), *tres[:2]]
    assert saldos(comando, movs, del_reves=True) == saldos(comando, movs)


@pytest.mark.parametrize(
    ("r", "coste", "esperado"),
    [
        # corte del 10, 98.800; antes de sumar la cuarta, 97.000 - 2 x 600 = 95.800: 3.000 justos
        pytest.param("-1.2", "1.2", ("d",), id="menos_spread"),
        # 99.000 - (97.500 - 2 x 500) = 2.500
        pytest.param("-1", "1", (), id="tal_cual"),
    ],
)
def test_un_solape_entre_dias_en_el_borde(
    comando: ModuleType, r: str, coste: str, esperado: tuple[str, ...]
) -> None:
    """D = 7,5 y todas pierden su stop: L, del 8 al 10 a las 12:00; dos el 8, ninguna el 9 y
    cuatro el 10 antes que L."""
    larga = (op("2024-07-08", "09:00", f"{X} 12:00"), r)
    movs = [larga, *seguidas("2024-07-08", 2, r=r), *seguidas(X, 4, desde=8, r=r)]
    assert fallan(comando, saldos(comando, movs, coste)) == esperado


@pytest.mark.parametrize(
    ("corte", "valor", "esperado"),
    [
        pytest.param("100000", "97000", ("d",), id="d-justo"),
        pytest.param("100000", "97000.01", (), id="d-por-poco"),
        pytest.param("94500", "94000", (), id="e-justo"),
        pytest.param("94500", "93999.99", ("e",), id="e-por-poco"),
        pytest.param("100000", "93000", ("d", "e"), id="las-dos"),
    ],
)
def test_los_bordes_de_d_y_de_e(
    comando: ModuleType, corte: str, valor: str, esperado: tuple[str, ...]
) -> None:
    """M147 y M150: d) falla al LLEGAR a 3.000; e), al BAJAR de 94.000."""
    saldo = comando.Saldo(
        dia=date(2024, 7, 10), clase="despues", corte=Fraction(corte), valor=Fraction(valor)
    )
    assert fallan(comando, [saldo]) == esperado
    assert fallan(comando, []) == ()


# =========================================================================== 10. sin lectura


def con_20001() -> Caso:
    """D = 10 y entrada 20000: 500 / 10 x 20000 / 10 = 100.000 justos, y cabe. La de 20001, no."""
    c = base(apalancamiento="1:10")
    c.filas["2024-07"][0] = numerar([op("2024-07-01", entrada="20001")])[0]
    return c


def con_dos_d() -> Caso:
    """Julio con D = 10 (69) y abril con D = 20 (66), P = 5 en todas."""
    return caso({"2024-07": repartir(JULIO, 69), "2024-04": repartir(ABRIL, 66, d="20")})


def con_horario(julio: Doc, abril: Doc) -> Caso:
    c = base()
    c.doc["meses"]["2024-07"]["horario"] = julio
    c.doc["meses"]["2024-04"]["horario"] = abril
    return c


def horario(desde: str, hasta: str, huso: str = "Europe/Madrid") -> Doc:
    return {"huso": huso, "tramos": [{"desde": desde, "hasta": hasta}]}


def con_control() -> Caso:
    """Tres mas en julio: P > 0 con USD negativo, P > 0 con USD 0, y P = 0 con USD positivo."""
    raras = [
        op("2024-07-05", "16:00", usd="-3"),
        op("2024-07-05", "17:00", usd="0"),
        op("2024-07-05", "18:00", p="0", usd="7"),
    ]
    return caso({"2024-07": [*repartir(JULIO, 69), *raras], "2024-04": repartir(ABRIL, 66)})


DESLIZAMIENTO = "deslizamiento por operación hasta la esperanza mínima, en puntos del índice:"


@pytest.mark.parametrize(
    ("hacer", "esperadas"),
    [
        # 69 de 10 y 66 de 20: en el orden, el 33.º y el 67.º (desde 0) son 10 y el 100.º es 20.
        # R 0,5 y 0,25: (34,5 + 16,5) / 135 = 0,3778. Media de 1/D, 10,2 / 135; el deslizamiento,
        # (51 - 13,5) / 10,2 = 3,6765 y (35,7 - 13,5) / 10,2 = 2,1765. Con lote fijo, 5 / 10
        pytest.param(
            con_dos_d,
            [
                "D en puntos del índice: cuartil inferior 10.0000; mediana 10.0000; "
                "cuartil superior 20.0000",
                f"tal_cual: {DESLIZAMIENTO} +3.6765",
                f"menos_spread: {DESLIZAMIENTO} +2.1765",
                con_r("tal_cual con lote fijo", "+0.5000", "sin lectura"),
                con_r("menos_spread con lote fijo", "+0.3500", "sin lectura"),
            ],
            id="M175-M179-M182",
        ),
        pytest.param(
            con_20001, ["no cabrían por margen con apalancamiento 1:10: 1"], id="M177-justo"
        ),
        pytest.param(
            lambda: base(apalancamiento="1:9.5"),
            ["no cabrían por margen con apalancamiento 1:9.5: 135"],
            id="M177-todas",
        ),
        pytest.param(
            lambda: base(apalancamiento="sin comprobar"),
            ["no cabrían por margen: no se calcula, el apalancamiento está sin comprobar"],
            id="M178",
        ),
        # las de las 10:00 entran y las de las 12:00 no; manda julio, aunque abril diga otro
        pytest.param(
            lambda: con_horario(horario("10:00", "12:00"), horario("00:00", "24:00")),
            ["fuera del horario declarado de 2024-07: 45", "declaran otro horario: 2024-04"],
            id="M181",
        ),
        # las 10:00 de Madrid son las 04:00 de Nueva York
        pytest.param(
            lambda: con_horario(*[horario("04:00", "06:00", "America/New_York")] * 2),
            ["fuera del horario declarado de 2024-07: 45"],
            id="M181-huso",
        ),
        pytest.param(
            lambda: con_horario(*[horario("12:00", "24:00")] * 2),
            ["fuera del horario declarado de 2024-07: 90"],
            id="M181-24:00",
        ),
        pytest.param(
            con_control,
            [
                "N 138; meses: 2024-07, 2024-04",
                "control (signo de P tal cual frente al del resultado en USD): "
                "casan 135; no casan 2; sin signo 1",
            ],
            id="M183",
        ),
    ],
)
def test_lo_que_va_sin_lectura(
    comando: ModuleType, crit: Any, hacer: Callable[[], Caso], esperadas: list[str]
) -> None:
    codigo, lineas = resolver(comando, crit, hacer())
    assert codigo == 0
    for esperada in esperadas:
        assert esperada in lineas
    otro = [x for x in lineas if x.startswith("declaran otro horario")]
    assert otro == [x for x in esperadas if x.startswith("declaran otro horario")]


def test_la_mediana_y_los_cuartiles(comando: ModuleType) -> None:
    """M175: con cuatro, la mediana es la media de las dos de en medio y los cuartiles, los de
    indice 75 // 100 = 0 y 225 // 100 = 2; con cinco, el 1 y el 3."""
    cuatro, cinco = [Fraction(x) for x in (4, 1, 3, 2)], [Fraction(x) for x in (5, 1, 4, 2, 3)]
    assert comando.mediana(cuatro) == Fraction("2.5") and comando.mediana(cinco) == 3
    assert (comando.cuartil(cuatro, 25), comando.cuartil(cuatro, 75)) == (1, 3)
    assert (comando.cuartil(cinco, 25), comando.cuartil(cinco, 75)) == (2, 4)


@pytest.mark.parametrize(
    ("x", "con_signo", "sin_signo"),
    [
        ("0", "+0.0000", "0.0000"),
        ("0.0996", "+0.0996", "0.0996"),
        ("1/3", "+0.3333", "0.3333"),
        ("0.00005", "+0.0000", "0.0000"),
        ("0.00015", "+0.0002", "0.0002"),
        ("1234567.5", "+1234567.5000", "1234567.5000"),
        ("-0.00001", "-0.0000", None),
        ("-2/3", "-0.6667", None),
    ],
)
def test_los_cuatro_decimales(
    comando: ModuleType, x: str, con_signo: str, sin_signo: str | None
) -> None:
    """La mitad, al par; y el signo, el del valor exacto."""
    assert comando.numero(Fraction(x), signo=True) == con_signo
    if sin_signo is not None:
        assert comando.numero(Fraction(x), signo=False) == sin_signo
    assert comando.numero(None, signo=True) == "sin definir"


# =========================================================================== 11. lo que no sale


def reconocibles(dias: Sequence[str], n: int, desde: int) -> list[Op]:
    """Operaciones distintas, con precios de cinco cifras y dos decimales, R de las que ganan entre
    5,1 y 5,2, R de las que pierden entre -1 y -1,15 y USD de tres cifras: ningun agregado de la
    salida (medias de unas y otras, hacia 2) puede coincidir con uno de esos valores."""
    salida = []
    for k in range(n):
        i = desde + k
        d = Decimal(100) + i * Decimal("0.17")
        p = Decimal(520) + i * Decimal("0.83") if i % 2 == 0 else -d - i * Decimal("0.11")
        usd = Decimal("777.01") + i
        salida.append(
            op(
                dias[k % len(dias)],
                f"{10 + k // len(dias)}:{17 + i % 40}",
                d=str(d),
                p=str(p),
                entrada=str(Decimal("20100.03") + i * Decimal("7.31")),
                usd=str(usd if p > 0 else -usd),
            )
        )
    return salida


def fugas(lineas: Sequence[str], ops: Sequence[Op]) -> list[str]:
    """Los precios, fechas, horas, R y USD de las operaciones que aparecen en la salida, enteros y
    escritos de cualquier forma razonable."""
    texto = "\n".join(lineas)
    valores: set[str] = set()
    for o in ops:
        assert o["stop"] is not None
        dia = date.fromisoformat(o["dia"])
        valores |= {str(o["entrada"]), str(o["stop"]), str(o["salida"]), str(abs(o["usd"]))}
        valores |= {o["dia"], f"{dia:%Y/%m/%d}", f"{dia:%d/%m/%Y}"}
        celdas = fila_de(o)
        valores |= {f"{o['inicio']:%H:%M}", celdas[0].split(" ")[1][:5], celdas[5].split(" ")[1]}
        p = (o["salida"] - o["entrada"]) * o["direccion"]
        for resta in (Decimal(0), Decimal("1.5")):
            r = abs((p - resta) / abs(o["entrada"] - o["stop"]))
            valores |= {f"{r:.2f}", f"{r:.3f}", f"{r:.4f}"}
    return sorted(v for v in valores if re.search(rf"(?<![\d.]){re.escape(v)}(?!\d)", texto))


def test_el_buscador_de_fugas_encuentra() -> None:
    """Que la busqueda de abajo no este vacia por no saber buscar: D = 100, P = 520."""
    [una] = reconocibles(["2024-07-05"], 1, 0)
    texto = ["el 2024/07/05 a 20100.03, +5.2000 R y -777.01 USD"]
    assert fugas(texto, [una]) == ["20100.03", "2024/07/05", "5.2000", "777.01"]


@pytest.mark.parametrize("que", ["calcula", "solo-n", "no-calcula", "celda", "horas", "recuento"])
def test_no_sale_nada_de_una_operacion(comando: ModuleType, repo: Repo, que: str) -> None:
    """M185, M186, M188, M189 y M191, en los tres codigos: ni precio, ni fecha, ni R, ni USD, ni
    una fecha cualquiera; y con el calculo completo, las mismas lineas que en el ejemplo, sin que
    ninguna mezcle un mes con una esperanza."""
    julio, abril = reconocibles(JULIO, 69, 0), reconocibles(ABRIL, 66, 69)
    c = caso({"2024-07": julio} if que == "solo-n" else {"2024-07": julio, "2024-04": abril})
    if que == "no-calcula":
        c = caso({"2024-07": julio, "2024-04": [*abril, abril[5]]})
    crudas = {mes: [fila_de(o) for o in ops] for mes, ops in c.filas.items()}
    if que == "celda":
        crudas["2024-04"][-1][6] += ",5"
    elif que == "horas":
        crudas["2024-04"][-1][5] = "2024/04/01 00:00:01"
    elif que == "recuento":
        crudas["2024-04"].pop()
    codigo, lineas = lanzar(comando, repo, c, crudas=crudas)
    codigos = {"calcula": 0, "solo-n": 0, "no-calcula": 3}
    assert codigo == codigos.get(que, 2)
    if que == "calcula":
        lineas = lineas[:-LINEAS_DE_SELLO]
        assert [x.split(":")[0].split(" ")[0] for x in lineas] == [
            x.split(":")[0].split(" ")[0] for x in EJEMPLO
        ]
        assert not [x for x in lineas if "esperanza" in x and re.search(r"\d{4}-\d{2}", x)]
    else:
        assert len(lineas) == (2 if que == "solo-n" else 1)
    assert fugas(lineas, [*julio, *abril]) == []
    assert not re.search(r"\d{4}[-/]\d{2}[-/]\d{2}", "\n".join(lineas))


# =========================================================================== el guion por dentro

PROHIBIDOS = (
    "1.5",
    "0.10",
    "0.03",
    "0.06",
    "100000",
    "dateStart",
    "dateEnd",
    "side",
    "entryPrice",
    "initialSL",
    "avgClosePrice",
    "buy",
    "sell",
    "rPnL",
    "US100",
    "PROVISIONAL",
    "EURUSD",
    "Europe",
    "comprobado",
    "no válida",
    "2024-07",
    "2024-04",
    "2024-08",
    *CAUSAS,
)


def test_el_guion_no_lleva_ninguna_cifra_ni_texto_del_criterio() -> None:
    """D1: fuera de los docstrings, de las claves con que se leen los yaml (`x["comprobado"]`) y de
    `ENERO` y `FRASES`, ningun decimal, ningun entero mas que los codigos, las mitades, el tanto
    por ciento y los dos cuartiles, y ningun literal del criterio."""
    arbol = ast.parse(COMANDO.read_text(encoding="utf-8"))
    aparte: set[int] = set()
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Subscript):
            aparte.add(id(nodo.slice))
        elif isinstance(nodo, ast.Module | ast.FunctionDef | ast.ClassDef):
            primero = nodo.body[0] if nodo.body else None
            if isinstance(primero, ast.Expr) and isinstance(primero.value, ast.Constant):
                aparte.add(id(primero.value))
        elif isinstance(nodo, ast.Assign | ast.AnnAssign) and nodo.value is not None:
            destinos = nodo.targets if isinstance(nodo, ast.Assign) else [nodo.target]
            if any(isinstance(d, ast.Name) and d.id in ("ENERO", "FRASES") for d in destinos):
                aparte |= {id(n) for n in ast.walk(nodo.value)}
    constantes = [
        n.value for n in ast.walk(arbol) if isinstance(n, ast.Constant) and id(n) not in aparte
    ]
    assert not [x for x in constantes if isinstance(x, float)]
    enteros = {x for x in constantes if isinstance(x, int) and not isinstance(x, bool)}
    assert enteros <= {0, 1, 2, 3, 25, 75, 100}, enteros
    textos = [x for x in constantes if isinstance(x, str)]
    for prohibido in PROHIBIDOS:
        patron = re.compile(rf"\b{re.escape(prohibido)}\b")
        assert not [t for t in textos if patron.search(t)], prohibido


# =========================================================================== 12. el oraculo

SEMILLAS = 42  # una vuelta entera a PERFILES; la tanda larga se corre subiendola
REPLICAS = 200  # en la copia del yaml; un test va con las 10.000 del criterio
SEMILLA_DEL_SORTEO = 20261107  # la de criterio_fidelidad.yaml, para poner un percentil en su borde

CERO, SPREAD = Decimal(0), Decimal("1.5")
APENAS = Decimal("1e-9")  # en puntos: lo justo para cruzar un umbral sin que se vea impreso
DISTANCIAS = ("10", "12.5", "20", "40")
GANAN = ("2", "1.5", "3", "2.25", "-1")
PIERDEN = ("-1", "-1", "-1", "0.8", "-0.5", "1.2")
MEDIANAS = ("0", "1.2", "1.5", "1.9", "2.1", "2.25")
HORARIOS: tuple[Doc, ...] = (
    horario("09:30", "12:00"),
    {
        "huso": "Europe/Madrid",
        "tramos": [{"desde": "08:00", "hasta": "10:30"}, {"desde": "15:30", "hasta": "24:00"}],
    },
    horario("04:00", "08:30", "America/New_York"),
    horario("12:00", "24:00", "UTC"),
)

Perfil = Callable[[random.Random], Caso]
Relleno = Callable[[random.Random], Doc]
Salida = tuple[int, list[str]]


# --------------------------------------------------------------------------- las operaciones


def una(azar: random.Random, dia: str, d: str, p: Decimal) -> Op:
    """Una operacion de ese dia con esa D y esa P; la hora, el lado, el precio y lo que dura, al
    azar. Siempre cierra el mismo dia. Una de cada diez lleva el stop al otro lado."""
    minuto, segundo = azar.choice(("00", "30", "07", "41")), azar.choice(("00", "00", "59"))
    otro_precio = Decimal(azar.randrange(1_500_000, 2_300_000)) / 100
    o = op(
        dia,
        f"{azar.randint(8, 19):02d}:{minuto}:{segundo}",
        d=d,
        p=str(p),
        lado=azar.choice((1, -1)),
        entrada=azar.choice(("20000", str(otro_precio), str(otro_precio), str(otro_precio))),
    )
    o["fin"] = o["inicio"] + timedelta(minutes=azar.choice((0, 5, 5, 30, 45, 90)))
    if azar.random() < 0.1:
        o["stop"] = o["entrada"] + o["direccion"] * Decimal(d)
    return o


def a_la_hora(azar: random.Random, dia: str, hora: str, minutos: int, r: str, d: str) -> Op:
    """Una operacion de `r` veces su D que abre a esa hora en punto y dura esos minutos."""
    o = una(azar, dia, d, Decimal(r) * Decimal(d))
    o["inicio"] = madrid(dia, hora)
    o["fin"] = o["inicio"] + timedelta(minutes=minutos)
    return o


def repartidas(
    azar: random.Random,
    dias: Sequence[str],
    rs: Sequence[Decimal],
    ds: Sequence[str] = DISTANCIAS,
    resta: Decimal = CERO,
) -> list[Op]:
    """Una operacion por cada R, por turno entre los dias. La R sale exacta al quitar `resta`: 0,
    tal cual, o el spread, menos el spread."""
    salida = []
    for i, r in enumerate(rs):
        d = azar.choice(ds)
        salida.append(una(azar, dias[i % len(dias)], d, r * Decimal(d) + resta))
    return salida


def un_mes(azar: random.Random, mes: str, n: int, rs: Sequence[str]) -> list[Op]:
    """`n` operaciones con sus R sacadas de `rs`, en todos los dias de mercado menos dos o menos."""
    dias = mercado(mes)
    dias = sorted(azar.sample(dias, len(dias) - azar.randint(0, 2)))
    return repartidas(azar, dias, [Decimal(azar.choice(rs)) for _ in range(n)])


def de_fuera(azar: random.Random, mes: str, n: int) -> list[Op]:
    """`n` filas que no se miden: sin stop inicial o con D igual a 0."""
    salida = []
    for _ in range(n):
        dia, p = azar.choice(mercado(mes)), Decimal(azar.choice((5, -400)))
        salida.append(
            una(azar, dia, "0", p) if azar.random() < 0.5 else sin_stop(una(azar, dia, "10", p))
        )
    return salida


def al_borde_del_limite(azar: random.Random, dia: str) -> list[Op]:
    """De tres a siete operaciones en horas en punto o y media, que se solapan, cierran a la vez,
    abren cuando otra cierra y pueden seguir abiertas a las 00:00 o varios dias."""
    salida = []
    for _ in range(azar.randint(3, 7)):
        hora = f"{azar.choice((0, *range(8, 24))):02d}:{azar.choice(('00', '30'))}"
        minutos = 30 * azar.choice((0, 1, 1, 2, 2, 4, 8, 24, 48, 144))
        r = azar.choice(("-1", "-1", "-1", "-2", "-0.5", "1", "1.5"))
        d = azar.choice(("10", "10", "7.5", "20"))
        salida.append(a_la_hora(azar, dia, hora, minutos, r, d))
    return salida


def las_que_cruzan(azar: random.Random, mes: str) -> list[Op]:
    """Una de viernes a sabado, otra de viernes a lunes, una que cruza el fin de mes, una que
    cierra justo a las 00:00 y otra que abre justo a las 00:00."""
    dias = mercado(mes)
    viernes = [d for d in dias if date.fromisoformat(d).weekday() == calendar.FRIDAY]
    cuando = [
        (azar.choice(viernes), "17:00", 17 * 60),
        (azar.choice(viernes), "17:00", 64 * 60),
        (dias[-1], "22:00", 60 * azar.choice((2, 30, 75))),
        (azar.choice(dias), "23:00", 60),
        (azar.choice(dias), "00:00", azar.choice((0, 30, 540))),
    ]
    return [
        a_la_hora(azar, dia, hora, minutos, azar.choice(("-1", "1.5")), azar.choice(("10", "7.5")))
        for dia, hora, minutos in cuando
    ]


# --------------------------------------------------------------------------- la declaracion


def inocente(azar: random.Random) -> Doc:
    """Un mes que no entro, y que no cuenta para «mas de uno»."""
    dias: int | str = azar.choice((0, 7, "sin comprobar"))
    return azar.choice((saltado(), no_valida("otra", dias=dias)))


def caido(azar: random.Random) -> Doc:
    """Un mes caido por algo que depende del trader: una causa o dos, y a veces tambien «otra»."""
    causas = azar.sample(CAUSAS, azar.randint(1, 2))
    if azar.random() < 0.5:
        causas.append("otra")
    dias: int | str = azar.choice((0, 12, "sin comprobar"))
    return no_valida(*causas, dias=dias)


def cualquiera(azar: random.Random) -> Doc:
    return azar.choice((inocente, caido))(azar)


def dos_meses(azar: random.Random) -> tuple[str, str]:
    """Los dos comprobados, en el orden de la lista; una de cada tres veces, los dos primeros."""
    julio, abril, agosto, enero = LISTA
    return azar.choice(
        (
            (julio, abril),
            (julio, abril),
            (julio, agosto),
            (abril, agosto),
            (abril, enero),
            (agosto, enero),
        )
    )


def armar(
    azar: random.Random,
    comprobados: Mapping[str, Sequence[Op]],
    relleno: Relleno = inocente,
    *,
    abierta: bool | None = None,
) -> Caso:
    """El caso: los comprobados, con sus filas barajadas; los que se saltan entre medias, con
    `relleno`; y detras, si los comprobados no bastan, los que toquen: `abierta` deja alguno de la
    lista sin declarar."""
    primero = max((LISTA.index(m) + 1 for m in comprobados), default=0)
    ns = [sum(o["stop"] not in (None, o["entrada"]) for o in ops) for ops in comprobados.values()]
    if sum(ns) >= 100 and sum(n > 0 for n in ns) >= 2:
        hasta = primero
    elif abierta is False:
        hasta = len(LISTA)
    else:
        hasta = azar.randint(primero, len(LISTA) - (1 if abierta else 0))
    meses: dict[str, Sequence[Op] | Doc] = {}
    for mes in LISTA[:hasta]:
        ops = comprobados.get(mes)
        meses[mes] = relleno(azar) if ops is None else azar.sample(ops, len(ops))
    return caso(meses)


def poner_fechas(azar: random.Random, c: Caso, mes: str) -> None:
    """Hasta dos dias sin velas, de los que no tienen filas, y un rango grabado que no corta: o
    llega al ultimo dia de mercado, o hay una fila ese dia."""
    bloque, con_fila = c.doc["meses"][mes], {o["dia"] for o in c.filas[mes]}
    libres = [d for d in mercado(mes) if d not in con_fila]
    sin_velas = azar.sample(libres, min(len(libres), azar.randint(0, 2)))
    bloque["dias_sin_velas"]["dias"] = sin_velas
    ultimo = [d for d in mercado(mes) if d not in sin_velas][-1]
    finales = [f"{mes}-{ultimo_dia(mes)}", ultimo] + ([f"{mes}-20"] if ultimo in con_fila else [])
    primero = f"{mes}-{azar.choice(('01', '01', '04', '10'))}"
    bloque["grabado"] = {"primero": primero, "ultimo": azar.choice(finales)}


def vestir(azar: random.Random, c: Caso, *, dias: bool = True, rebajan: bool = False) -> Caso:
    """Todo lo que varia sin decidir la lectura: la escala del precio de cada mes, algun USD que no
    casa, los avisos, el horario, el apalancamiento y, con `dias`, el rango grabado y los dias sin
    velas. Con `rebajan`, ademas, lo que rebaja un gana."""
    comun = azar.choice(HORARIOS)
    for mes, ops in c.filas.items():
        bloque = c.doc["meses"][mes]
        punto = Decimal(azar.choice(("1", "1", "10", "0.1", "0.01")))
        bloque["precio_por_punto"] = str(punto)
        bloque["unidad_minima"] = format(punto * Decimal("0.01"), "f")
        for o in ops:
            o["entrada"] *= punto
            o["salida"] *= punto
            o["stop"] = None if o["stop"] is None else o["stop"] * punto
            if azar.random() < 0.05:
                o["usd"] = Decimal(azar.choice(("0", "-3.5", "41.2")))
        trader = [del_trader(), del_trader(tarde=True)]
        if rebajan:
            trader.append(del_trader(visto=True, tarde=True))
        bloque["declaracion_del_trader"] = azar.choice(trader)
        suyo = azar.choice(HORARIOS) if azar.random() < 0.4 else comun
        bloque["horario"] = copy.deepcopy(suyo)
        if azar.random() < 0.3:
            bloque["filas_identicas"] = {"cita": CITA_IDENTICAS, "fuente": FUENTE}
        if dias:
            poner_fechas(azar, c, mes)
    c.doc["operativa"]["tarde"] = azar.random() < 0.3
    c.doc["apalancamiento"] = azar.choice(
        ("1:20", "1:10", "1:9.5", "1:1.5", "1:50", "sin comprobar")
    )
    if rebajan and azar.random() < 0.3:
        c.doc["caso_no_previsto_tarde"] = "zzz un caso inventado"
    return c


def con_costes(azar: random.Random, c: Caso, modo: str) -> Caso:
    """Los costes, leidos: `cubiertos`, todos; `a medias`, todos menos el primero, y otro mes que
    no se mide; `otro mes`, solo ese; `ninguno`. Con otro modo, se quedan sin leer."""
    if modo == "sin leer":
        return c
    meses = dict.fromkeys(c.filas, "no cubre")
    if modo in ("cubiertos", "a medias"):
        for mes in list(meses)[1 if modo == "a medias" else 0 :]:
            meses[mes] = azar.choice(MEDIANAS)
    meses["2026-10"] = azar.choice(MEDIANAS) if modo in ("a medias", "otro mes") else "no cubre"
    c.doc["costes_reales"] = costes(meses)
    return c


def con_los_costes_que_salgan(azar: random.Random, c: Caso) -> Caso:
    modos = ("sin leer", "cubiertos", "a medias", "otro mes", "ninguno")
    return con_costes(azar, c, azar.choice(modos))


# --------------------------------------------------------------------------- los perfiles


def dos_de(azar: random.Random, rs: Sequence[str], relleno: Relleno = inocente) -> Caso:
    """Dos meses de 52 a 60 medidas, tres al dia como mucho, y como mucho el 5 % de fuera."""
    filas = {}
    for mes in dos_meses(azar):
        n = azar.randint(52, 60)
        filas[mes] = [*un_mes(azar, mes, n, rs), *de_fuera(azar, mes, azar.randint(0, n // 19))]
    return armar(azar, filas, relleno)


def a_dos_aguas(azar: random.Random, media: str, salto: str, ds: Sequence[str]) -> Caso:
    """Tres al dia; los dias alternan `media` mas y menos `salto`, y la esperanza tal cual se queda
    en `media`. Con 45 dias, los percentiles se apartan de ella 1,6 x `salto` / 6,7."""
    filas = {}
    for mes in dos_meses(azar):
        dias = mercado(mes)
        rs = [
            Decimal(media)
            + (Decimal(salto) if i % len(dias) % 2 == 0 else -Decimal(salto))
            + Decimal(azar.randint(-20, 20)) / 100
            for i in range(3 * len(dias))
        ]
        filas[mes] = repartidas(azar, dias, rs, ds)
    return armar(azar, filas, cualquiera)


def borroso(azar: random.Random) -> Caso:
    """Una media y una dispersion cualesquiera: la lectura sale donde salga."""
    media = str(Decimal(azar.randint(-10, 50)) / 100)
    salto = str(Decimal(azar.randint(10, 150)) / 100)
    c = a_dos_aguas(azar, media, salto, azar.choice((("3", "5"), ("10", "12.5"), ("40", "100"))))
    return con_los_costes_que_salgan(azar, vestir(azar, c, rebajan=True))


def esperanza_justa(azar: random.Random, resta: Decimal, apenas: Decimal) -> Caso:
    """120 operaciones cuyas R suman 12 justas al quitar `resta`: la ultima pone lo que falta. Las
    D dan todas un decimal finito, asi que la suma es exacta. `apenas` se suma a esa ultima P."""
    ds = ("5", "8", "10", "12.5", "20", "40")
    filas: dict[str, list[Op]] = {}
    falta = Decimal(12)
    for mes in dos_meses(azar):
        rs = [Decimal(azar.randint(-20, 40)) / 100 for _ in range(59)]
        falta -= sum(rs, CERO)
        filas[mes] = repartidas(azar, mercado(mes), rs, ds, resta)
        ultimo = mercado(mes)[-1]
    otra = Decimal(azar.randint(-20, 40)) / 100
    filas[mes].append(una(azar, ultimo, "10", otra * 10 + resta))
    d = azar.choice(ds)
    filas[mes].append(una(azar, ultimo, d, (falta - otra) * Decimal(d) + resta + apenas))
    return vestir(azar, armar(azar, filas))


def percentil_cero(azar: random.Random, resta: Decimal, apenas: Decimal) -> Caso:
    """Cada dia, R de -1/3, -1/3 y 2/3 al quitar `resta`, que suman 0, salvo un dia de tres de 8 R:
    la esperanza pasa de 0,1 y una de cada tres replicas no coge ese dia y da 0 justo, asi que el
    percentil 5 es 0. `apenas` se suma a la primera P de cada dia."""
    meses = dos_meses(azar)
    bueno = azar.choice([d for m in meses for d in mercado(m)])
    filas: dict[str, list[Op]] = {m: [] for m in meses}
    for mes in meses:
        for dia in mercado(mes):
            for n, tercios in enumerate((-1, -1, 2)):
                d = azar.choice(("3", "6", "7.5", "30"))
                p = 8 * Decimal(d) if dia == bueno else tercios * Decimal(d) / 3
                filas[mes].append(una(azar, dia, d, p + resta + (apenas if n == 0 else CERO)))
    return vestir(azar, armar(azar, filas), dias=False)


def alto_justo(azar: random.Random, resta: Decimal, apenas: Decimal) -> Caso:
    """Cada dia suma 0,3 R en tres operaciones, salvo uno de -3 R: la esperanza son unos 0,075, y
    una de cada tres replicas no coge ese dia y da 0,1 justo, que es la mas alta: el percentil 95.
    `apenas` se suma a todas las P."""
    meses = dos_meses(azar)
    malo = azar.choice([d for m in meses for d in mercado(m)])
    decimo, menos_una = Decimal("0.1"), Decimal(-1)
    filas: dict[str, list[Op]] = {m: [] for m in meses}
    for mes in meses:
        for dia in mercado(mes):
            x = Decimal(azar.randint(0, 30)) / 100
            for r in [menos_una] * 3 if dia == malo else [decimo + x, decimo - x, decimo]:
                d = azar.choice(("12.5", "20", "40", "100"))
                filas[mes].append(una(azar, dia, d, r * Decimal(d) + resta + apenas))
    return vestir(azar, armar(azar, filas), dias=False)


def orden_de_dias(azar: random.Random) -> Caso:
    """Una lectura que cambia con el orden de los meses. Con D = 10 en todas, sumar lo mismo a cada
    R mueve igual el percentil: se corre todo hasta dejar el 0 entre el percentil 5 de los dos
    ordenes, que da `remuestreo_por_dias`, y se repite si estan demasiado cerca."""
    julio, abril = LISTA[:2]
    tres_vueltas = {mes: (mercado(mes) * 3)[:66] for mes in (julio, abril)}
    while True:
        rs = {
            mes: [(dia, Decimal(azar.choice(("-1", "-1", "1.5", "2")))) for dia in dias]
            for mes, dias in tres_vueltas.items()
        }
        quintos = []
        for orden in ((abril, julio), (julio, abril)):
            valor, _ = remuestreo_por_dias(
                [
                    PosicionCerrada(dia, r, Decimal(1), False, "", CERO, CERO)
                    for mes in orden
                    for dia, r in rs[mes]
                ],
                [dia for mes in orden for dia in mercado(mes)],
                replicas=REPLICAS,
                semilla=SEMILLA_DEL_SORTEO,
                percentil=5,
            )
            assert valor is not None
            quintos.append(valor)
        corre = -(sum(quintos, CERO) / 2).quantize(Decimal("0.001"))
        esperanza = sum((r for suyas in rs.values() for _, r in suyas), CERO) / 132 + corre
        if abs(quintos[0] - quintos[1]) > Decimal("0.004") and esperanza > Decimal("0.11"):
            break
    filas = {
        mes: [una(azar, dia, "10", (r + corre) * 10) for dia, r in suyas]
        for mes, suyas in rs.items()
    }
    return vestir(azar, armar(azar, filas), dias=False)


def concentrado(azar: random.Random, por_mes: tuple[int, int] = (3, 3)) -> Caso:
    """Todas las operaciones de cada mes en unos pocos dias: replicas que no cogen ninguna. Con uno
    o dos por mes, el percentil seria el de un dia solo."""
    filas = {}
    for mes in dos_meses(azar):
        dias = azar.sample(mercado(mes), azar.randint(*por_mes))
        rs = [Decimal(azar.choice(GANAN)) for _ in range(azar.randint(52, 60))]
        filas[mes] = repartidas(azar, dias, rs)
    return vestir(azar, armar(azar, filas))


def con_enero(azar: random.Random) -> Caso:
    """Enero comprobado, con otro mes o el ultimo de los cuatro, que entonces hacen falta."""
    if azar.random() < 0.5:
        filas = {m: un_mes(azar, m, 55, GANAN) for m in (azar.choice(LISTA[1:3]), LISTA[3])}
    else:
        rs = azar.choice((GANAN, PIERDEN))
        filas = {m: un_mes(azar, m, azar.randint(28, 33), rs) for m in LISTA}
    c = vestir(azar, armar(azar, filas, cualquiera), rebajan=True)
    return con_los_costes_que_salgan(azar, c)


def cuenta(azar: random.Random) -> Caso:
    """Dos meses que ganan de sobra, con uno o dos dias en el borde de los limites, las que cruzan
    dias y a veces una mala racha al empezar."""
    filas = {}
    for mes in dos_meses(azar):
        dias = mercado(mes)
        patron = {d: al_borde_del_limite(azar, d) for d in azar.sample(dias, azar.randint(1, 2))}
        if azar.random() < 0.3:
            patron |= {d: racha(d, 4) for d in dias[:3]}
        filas[mes] = [
            *que_gana(mes, patron),
            *las_que_cruzan(azar, mes),
            *de_fuera(azar, mes, azar.randint(0, 2)),
        ]
    return con_los_costes_que_salgan(azar, vestir(azar, armar(azar, filas, cualquiera)))


def borde_d(azar: random.Random, apenas: str) -> Caso:
    """Un dia de seis de -1 R con D = 10 (3.000 USD tal cual) o de cinco con D = 7,5 (de 1,2 R menos
    el spread: 3.000 tambien). `apenas` se suma a la salida de la primera."""
    d, n = azar.choice((("10", 6), ("7.5", 5)))
    meses = dos_meses(azar)
    malo = azar.choice(meses)
    dia = azar.choice(mercado(malo))
    mala = racha(dia, n, d=d)
    mala[0]["salida"] += Decimal(apenas)
    filas = {m: que_gana(m, {dia: mala} if m == malo else None) for m in meses}
    return vestir(azar, armar(azar, filas))


def borde_e(azar: random.Random, apenas: str) -> Caso:
    """Un mes que acaba en -12 R justas, 94.000 USD, a cuatro perdidas por dia: con D = 10, tal
    cual; con D = 7,5, menos el spread, donde una de +1 R deja 0,8 y una de -1 R quita 1,2. Despues
    no hay ninguna mas, que ya bajaria con su stop. El otro mes gana de sobra."""
    d, buenas, malas = azar.choice((("10", 0, 12), ("10", 2, 14), ("7.5", 0, 10), ("7.5", 3, 12)))
    meses = dos_meses(azar)
    malo = azar.choice(meses)
    dias = mercado(malo)
    perdidas = [
        o for k in range(0, malas, 4) for o in racha(dias[1 + k // 4], min(4, malas - k), d=d)
    ]
    perdidas[0]["salida"] += Decimal(apenas)
    ganadas = [mov(dias[0], f"{10 + i}:00", f"{10 + i}:05", "1", d) for i in range(buenas)]
    filas = {m: [*ganadas, *perdidas] if m == malo else que_gana(m, por_dia=5) for m in meses}
    return vestir(azar, armar(azar, filas))


def con_todas_las_rebajas(azar: random.Random) -> Caso:
    """Agosto empieza con trece de -1 R en un dia: d) y e) en las dos formas; y los dos primeros
    meses, caidos por el trader, un mes que ya habia visto y un caso no previsto."""
    agosto, enero = LISTA[2:]
    filas = {
        agosto: que_gana(agosto, {AGOSTO[0]: racha(AGOSTO[0], 13)}),
        enero: un_mes(azar, enero, 60, GANAN),
    }
    c = vestir(azar, armar(azar, filas, caido))
    visto = c.doc["meses"][azar.choice((agosto, enero))]
    visto["declaracion_del_trader"] = del_trader(visto=True, tarde=True)
    c.doc["caso_no_previsto_tarde"] = "zzz un caso inventado"
    return c


def n_justo(azar: random.Random, n: int, abierta: bool | None = None) -> Caso:
    """`n` medidas entre los dos primeros meses, y alguna fila de fuera, que no cuenta."""
    julio, abril = LISTA[:2]
    de_julio = azar.randint(45, 55)
    filas = {
        julio: [*un_mes(azar, julio, de_julio, GANAN), *de_fuera(azar, julio, 2)],
        abril: un_mes(azar, abril, n - de_julio, GANAN),
    }
    return vestir(azar, armar(azar, filas, cualquiera, abierta=abierta), rebajan=True)


def un_mes_solo(azar: random.Random, abierta: bool) -> Caso:
    """120 en julio y abril comprobado sin ninguna fila."""
    filas = {LISTA[0]: un_mes(azar, LISTA[0], 120, GANAN), LISTA[1]: list[Op]()}
    return vestir(azar, armar(azar, filas, cualquiera, abierta=abierta), rebajan=True)


def pocas(azar: random.Random, abierta: bool) -> Caso:
    """De ninguno a todos los meses comprobados, con 24 operaciones o menos cada uno."""
    posibles = LISTA[:3] if abierta else LISTA
    elegidos = azar.sample(posibles, azar.randint(0, len(posibles)))
    filas = {m: un_mes(azar, m, azar.choice((0, 1, 7, 24)), GANAN) for m in elegidos}
    c = vestir(azar, armar(azar, filas, cualquiera, abierta=abierta), rebajan=True)
    if not elegidos and azar.random() < 0.5:
        c.doc["operativa"] = "sin escribir"
    return c


def el_5_por_ciento(azar: random.Random, de_mas: int) -> Caso:
    """Un mes de 60, 80 o 100 filas con el 5 % justo de fuera, o `de_mas` por encima."""
    meses = dos_meses(azar)
    justo = azar.choice(meses)
    filas = {}
    for mes in meses:
        veintenas = azar.randint(3, 5)
        fuera = veintenas + de_mas if mes == justo else 0
        medidas = un_mes(azar, mes, 20 * veintenas - fuera, GANAN)
        filas[mes] = [*medidas, *de_fuera(azar, mes, fuera)]
    return vestir(azar, armar(azar, filas))


def repetir_una(azar: random.Random, c: Caso, mes: str, declarada: bool) -> None:
    """Repite una fila de las que se miden, con la entrada escrita con mas ceros."""
    ops = c.filas[mes]
    otra = azar.choice([o for o in ops if o["stop"] not in (None, o["entrada"])]).copy()
    otra["entrada"] += Decimal("0.000000")
    otra["orden"] = len(ops) + 1
    ops.append(otra)
    bloque = c.doc["meses"][mes]
    bloque["filas"] = len(ops)
    bloque["filas_identicas"] = (
        {"cita": CITA_IDENTICAS, "fuente": FUENTE} if declarada else "sin comprobar"
    )


def identicas(azar: random.Random, declarada: bool) -> Caso:
    c = vestir(azar, dos_de(azar, GANAN))
    repetir_una(azar, c, azar.choice(list(c.filas)), declarada)
    return c


def sin_terminar(azar: random.Random, varios: bool) -> Caso:
    """Un mes que se queda antes de su ultimo dia de mercado. Con `varios`, ese mes repite ademas
    una fila y el otro pasa del 5 %."""
    meses = dos_meses(azar)
    corto = azar.choice(meses)
    dias = mercado(corto)[: -azar.randint(1, 4)]
    filas = {}
    for mes in meses:
        if mes == corto:
            filas[mes] = repartidas(azar, dias, [Decimal(azar.choice(GANAN)) for _ in range(54)])
        else:
            filas[mes] = [
                *un_mes(azar, mes, 60, GANAN),
                *de_fuera(azar, mes, 8 if varios else 0),
            ]
    c = vestir(azar, armar(azar, filas), dias=False)
    c.doc["meses"][corto]["grabado"]["ultimo"] = dias[-1]
    if varios:
        repetir_una(azar, c, corto, declarada=False)
    return c


def de_mas(azar: random.Random) -> Caso:
    """Tres meses o los cuatro, cuando ya bastaban los dos primeros; los de mas, medidos o no."""
    meses: dict[str, Sequence[Op] | Doc] = {
        m: un_mes(azar, m, azar.randint(52, 60), GANAN) for m in LISTA[:2]
    }
    for m in LISTA[2 : azar.choice((3, 4))]:
        medido = azar.random() < 0.5
        meses[m] = un_mes(azar, m, azar.randint(0, 60), GANAN) if medido else cualquiera(azar)
    return vestir(azar, caso(meses))


def un_poco(azar: random.Random) -> Decimal:
    return azar.choice((APENAS, -APENAS))


PERFILES: dict[str, Perfil] = {
    # las lecturas
    "gana": lambda a: vestir(a, dos_de(a, GANAN)),
    "costes-cubiertos": lambda a: con_costes(a, vestir(a, dos_de(a, GANAN)), "cubiertos"),
    "costes-a-medias": lambda a: con_costes(a, vestir(a, dos_de(a, GANAN)), "a medias"),
    "costes-ninguno": lambda a: con_costes(a, vestir(a, dos_de(a, GANAN)), "ninguno"),
    "pierde": lambda a: vestir(a, dos_de(a, PIERDEN, cualquiera), rebajan=True),
    "ni-gana-ni-pierde": lambda a: vestir(
        a, a_dos_aguas(a, "0.1", "1", ("40", "50", "100")), rebajan=True
    ),
    "formas-distintas": lambda a: vestir(
        a, a_dos_aguas(a, "0.4", "0.5", ("3", "3.2")), rebajan=True
    ),
    "borroso-a": borroso,
    "borroso-b": borroso,
    "enero": con_enero,
    "concentrado": concentrado,
    # los umbrales de la lectura
    "esperanza-justa": lambda a: esperanza_justa(a, SPREAD, CERO),
    "esperanza-casi": lambda a: esperanza_justa(a, a.choice((CERO, SPREAD)), un_poco(a)),
    "percentil-0": lambda a: percentil_cero(a, SPREAD, CERO),
    "percentil-casi-0": lambda a: percentil_cero(a, a.choice((CERO, SPREAD)), un_poco(a)),
    "alto-justo": lambda a: alto_justo(a, a.choice((CERO, SPREAD)), CERO),
    "alto-casi": lambda a: alto_justo(a, a.choice((CERO, SPREAD)), un_poco(a)),
    "n-100": lambda a: n_justo(a, 100),
    "n-101": lambda a: n_justo(a, 101),
    # la cuenta y las rebajas
    "cuenta-a": cuenta,
    "cuenta-b": cuenta,
    "cuenta-c": cuenta,
    "d-justo": lambda a: borde_d(a, "0"),
    "d-por-poco": lambda a: borde_d(a, a.choice(("0.01", "-0.01"))),
    "e-justo": lambda a: borde_e(a, "0"),
    "e-por-poco": lambda a: borde_e(a, a.choice(("0.01", "-0.01"))),
    "rebajas": con_todas_las_rebajas,
    # solo N
    "n-99-abierta": lambda a: n_justo(a, 99, abierta=True),
    "n-99-agotada": lambda a: n_justo(a, 99, abierta=False),
    "un-mes-abierta": lambda a: un_mes_solo(a, abierta=True),
    "un-mes-agotada": lambda a: un_mes_solo(a, abierta=False),
    "pocas-abierta": lambda a: pocas(a, abierta=True),
    "pocas-agotada": lambda a: pocas(a, abierta=False),
    # lo que corta, y lo que esta a punto de cortar
    "fuera-justo": lambda a: el_5_por_ciento(a, 0),
    "fuera-maximo": lambda a: el_5_por_ciento(a, 1),
    "sin-terminar": lambda a: sin_terminar(a, varios=False),
    "varios-cortes": lambda a: sin_terminar(a, varios=True),
    "identicas": lambda a: identicas(a, declarada=False),
    "identicas-declaradas": lambda a: identicas(a, declarada=True),
    "de-mas": de_mas,
    "orden-de-dias": orden_de_dias,
    "pocos-dias": lambda a: concentrado(a, (1, 2)),
}


def perfil_de(semilla: int) -> str:
    return list(PERFILES)[semilla % len(PERFILES)]


def inventar(semilla: int) -> Caso:
    """El caso de una semilla: siempre el mismo."""
    return PERFILES[perfil_de(semilla)](random.Random(semilla))


# --------------------------------------------------------------------------- la comparacion


@pytest.fixture(scope="module")
def enfrentado(tmp_path_factory: pytest.TempPathFactory) -> Repo:
    """El repo temporal de esta seccion, con sus replicas."""
    return Repo(tmp_path_factory.mktemp("enfrentado") / "repo", replicas=REPLICAS)


@pytest.fixture(scope="module")
def vistas() -> dict[int, Salida]:
    """Lo que ha dado el guion con cada semilla, para no calcularlo dos veces."""
    return {}


def primera_distinta(guion: Salida, oraculo_: Salida) -> str:
    """Vacio si dan lo mismo; si no, la primera linea en la que se separan, o el codigo. En UNA
    linea, que es lo que ensena `--tb=line`."""
    pares = zip_longest(guion[1], oraculo_[1], fillvalue="(no hay mas lineas)")
    for n, (suya, otra) in enumerate(pares, start=1):
        if suya != otra:
            codigos = f"codigos {guion[0]} y {oraculo_[0]}"
            return f"{codigos}; linea {n}: guion «{suya}» | oraculo «{otra}»"
    return "" if guion[0] == oraculo_[0] else f"mismas lineas, codigos {guion[0]} y {oraculo_[0]}"


def del_guion(comando: ModuleType, repo: Repo, semilla: int, c: Caso) -> Salida:
    """El guion, con las filas en una lista desordenada: el orden del libro es su campo `orden`."""
    azar = random.Random(f"lista {semilla}")
    filas = {mes: azar.sample(ops, len(ops)) for mes, ops in c.filas.items()}
    return resolver(comando, comando.cargar_el_criterio(repo.raiz), Caso(c.doc, filas))


def del_oraculo(repo: Repo, c: Caso) -> Salida:
    codigo, lineas = oraculo(repo.raiz, c.doc, c.filas)
    return codigo, list(lineas)


@pytest.mark.parametrize(
    "semilla", [pytest.param(s, id=f"{s}-{perfil_de(s)}") for s in range(SEMILLAS)]
)
def test_el_guion_y_el_oraculo_dan_lo_mismo(
    comando: ModuleType, enfrentado: Repo, vistas: dict[int, Salida], semilla: int
) -> None:
    """Dos implementaciones escritas por separado, linea a linea. Una diferencia la resuelve el
    texto del yaml, con su clave; nunca se copia la respuesta de la otra."""
    c = inventar(semilla)
    vistas[semilla] = del_guion(comando, enfrentado, semilla, c)
    distinta = primera_distinta(vistas[semilla], del_oraculo(enfrentado, c))
    assert not distinta, f"semilla {semilla}, perfil {perfil_de(semilla)}: {distinta}"


@pytest.mark.parametrize("perfil", ["costes-a-medias", "concentrado"])
def test_una_semilla_con_las_replicas_del_criterio(
    comando: ModuleType, tmp_path: Path, perfil: str
) -> None:
    """Las 10.000, con un caso que se calcula entero; en el concentrado, unas pocas no cogen
    ninguna operacion y se descartan."""
    repo = Repo(tmp_path / "repo", replicas=10_000)
    semilla = list(PERFILES).index(perfil)
    c = inventar(semilla)
    guion = del_guion(comando, repo, semilla, c)
    assert guion[0] == 0 and guion[1][0] == "## La medida"
    descartadas = re.search(r"descartadas (\d+)", linea(guion[1], "tal_cual: esperanza"))
    assert descartadas is not None
    assert (int(descartadas[1]) > 0) is (perfil == "concentrado")
    distinta = primera_distinta(guion, del_oraculo(repo, c))
    assert not distinta, f"semilla {semilla}, perfil {perfil_de(semilla)}: {distinta}"


@pytest.mark.parametrize(
    ("perfil", "huso"),
    [
        ("costes-a-medias", "Europe/Madrid"),
        ("cuenta-a", "UTC"),
        ("enero", "UTC"),
        ("fuera-justo", "Europe/Madrid"),
        ("identicas", "Europe/Madrid"),
        ("n-99-agotada", "UTC"),
    ],
)
def test_el_guion_y_el_oraculo_de_punta_a_punta(
    comando: ModuleType, enfrentado: Repo, perfil: str, huso: str
) -> None:
    """Por `medir`, con el libro escrito desde las mismas operaciones. El sello se quita."""
    semilla = list(PERFILES).index(perfil)
    c = inventar(semilla)
    codigo, lineas = lanzar(comando, enfrentado, c, huso=huso)
    if lineas[0] == "## La medida":
        lineas = lineas[:-LINEAS_DE_SELLO]
    distinta = primera_distinta((codigo, lineas), del_oraculo(enfrentado, c))
    assert not distinta, f"semilla {semilla}, perfil {perfil}: {distinta}"


# --------------------------------------------------------------------------- que no sea vacia

DOS_FORMAS = ("tal_cual", "menos_spread")
UN_MES = r"\d{4}-\d{2}"
MESES = rf"{UN_MES}(, {UN_MES})*"
CIFRA = r"\d+\.\d{4}"
TRES_CIFRAS = (
    rf"esperanza [+-]{CIFRA}; percentil 5 [+-]{CIFRA}; percentil 95 [+-]{CIFRA}; "
    "réplicas descartadas"
)

# Cada linea que puede salir, sin el rotulo de enero: las fijas, tal cual, y las demas, su molde.
FIJAS = (
    "## La medida",
    "## Costes reales",
    "sin leer",
    "leídos, ningún mes cubierto",
    "## R por riesgo",
    "la lectura usa los valores sin redondear",
    "## Límites de cuenta",
    "no se comprueban: las dos formas no dan gana",
    "## Meses y avisos",
    "meses que no valieron: ninguno",
    "meses saltados: ninguno",
    "la operativa se escribió después de empezar a operar",
    "hubo un caso no previsto decidido con cifras de R ya leídas; cuál, en la declaración, "
    "caso_no_previsto_tarde",
    "## Lectura",
    "las dos formas: gana",
    "las dos formas: no_gana",
    "las dos formas: no_concluyente",
    "las dos formas: no_concluyente, por el spread sin determinar",
    *(f"rebaja: falla {letra}) en {forma}" for forma in DOS_FORMAS for letra in "de"),
    "rebaja: hubo un caso no previsto decidido con cifras de R ya leídas",
    "LECTURA: insuficiente",
    "LECTURA: gana",
    "LECTURA: gana, PROVISIONAL",
    "LECTURA: no_gana",
    "LECTURA: no_concluyente",
    "## Sin lectura",
    "no cabrían por margen: no se calcula, el apalancamiento está sin comprobar",
)
MOLDES = (
    r"N \d+",
    rf"toca pedir {UN_MES}",
    rf"N \d+; meses: {MESES}",
    r"fuera de la medida: sin stop inicial \d+; D igual a 0 \d+",
    r"control \(signo de P tal cual frente al del resultado en USD\): "
    r"casan \d+; no casan \d+; sin signo \d+",
    r"filas idénticas a otra de su mes, declaradas órdenes distintas: [1-9]\d*",
    rf"{UN_MES}: precio por punto [\d.]+; unidad mínima [\d.]+; días declarados sin velas \d+",
    rf"{UN_MES}: spread mediano {CIFRA}; se resta además {CIFRA}",
    rf"{UN_MES}: spread mediano {CIFRA}, el mayor de los que hay, porque el historial no lo cubre; "
    rf"se resta además {CIFRA}",
    *(
        rf"{forma}: {TRES_CIFRAS} \d+; lectura {lectura}"
        for forma in DOS_FORMAS
        for lectura in ("gana", "no_gana", "no_concluyente")
    ),
    *(rf"{forma}: d\) {falla}; e\) .+" for forma in DOS_FORMAS for falla in ("falla", "no falla")),
    *(rf"{forma}: d\) .+; e\) {falla}" for forma in DOS_FORMAS for falla in ("falla", "no falla")),
    r"operaciones que no entran en la cuenta \(sin stop inicial o con D igual a 0\): \d+",
    rf"mes que no valió: {UN_MES}; causa: .+; días operados: (\d+|sin comprobar); "
    rf"qué faltó, en la declaración, meses\.{UN_MES}\.que_falto",
    rf"mes saltado: {UN_MES}; motivo: ya operado o recorrido",
    rf"{UN_MES}: la declaración del trader llegó tarde",
    rf"{UN_MES}: el trader reconoció tarde que ya lo había visto",
    rf"rebaja: más de un mes cayó por algo que depende del trader: {MESES}",
    rf"rebaja: incluye un mes que el trader reconoció tarde haber visto: {MESES}",
    rf"D en puntos del índice: cuartil inferior {CIFRA}; mediana {CIFRA}; "
    rf"cuartil superior {CIFRA}",
    r"no cabrían por margen con apalancamiento 1:[\d.]+: \d+",
    *(rf"{forma}: {DESLIZAMIENTO} \+{CIFRA}" for forma in DOS_FORMAS),
    *(
        rf"{forma}: {DESLIZAMIENTO} -{CIFRA}; la esperanza ya está por debajo del mínimo"
        for forma in DOS_FORMAS
    ),
    rf"fuera del horario declarado de {UN_MES}: \d+",
    rf"declaran otro horario: {MESES}",
    *(rf"{forma} con lote fijo: {TRES_CIFRAS} \d+; sin lectura" for forma in DOS_FORMAS),
    *(
        rf"NO CALCULA \[{ident}\]: .+"
        for ident in (
            "fuera-maximo",
            "mes-sin-terminar",
            "filas-identicas",
            "mes-de-mas",
            "orden-de-dias",
            "pocos-dias",
        )
    ),
)


def test_las_semillas_llegan_a_todo_lo_que_se_puede_imprimir(
    comando: ModuleType, enfrentado: Repo, vistas: dict[int, Salida]
) -> None:
    """Las tres lecturas en cada forma, las cinco finales, los seis codigos 3 de `resolver`, todas
    las rebajas y cada linea de la salida; y ninguna linea que no este en la lista."""
    for semilla in range(SEMILLAS):
        if semilla not in vistas:
            vistas[semilla] = del_guion(comando, enfrentado, semilla, inventar(semilla))
    assert {codigo for codigo, _ in vistas.values()} == {0, 3}
    con_rotulo = [x for _, lineas in vistas.values() for x in lineas]
    lineas = {x.removesuffix(ROTULO) for x in con_rotulo}
    assert any(x.endswith(ROTULO) for x in con_rotulo)
    assert [x for x in FIJAS if x not in lineas] == []
    assert [m for m in MOLDES if not any(re.fullmatch(m, x) for x in lineas)] == []
    sin_molde = [x for x in lineas if x not in FIJAS]
    assert [x for x in sin_molde if not any(re.fullmatch(m, x) for m in MOLDES)] == []


def test_las_semillas_traen_los_casos_raros() -> None:
    """Lo que la salida no ensena: que los libros inventados traen de verdad cada situacion."""
    praga = ZoneInfo("Europe/Prague")
    hay: Counter[str] = Counter()
    for semilla in range(SEMILLAS):
        c = inventar(semilla)
        escalas = {c.doc["meses"][mes]["precio_por_punto"] for mes in c.filas}
        hay["escalas distintas"] += len(escalas) > 1
        for mes, ops in c.filas.items():
            assert all(o["fin"] >= o["inicio"] for o in ops)
            assert [o["orden"] for o in ops] == list(range(1, len(ops) + 1))
            assert {o["dia"] for o in ops} <= set(mercado(mes))
            hay["mes sin filas"] += not ops
            hay["dias sin velas"] += bool(c.doc["meses"][mes]["dias_sin_velas"]["dias"])
            abren = Counter(o["inicio"] for o in ops)
            cierran = Counter(o["fin"] for o in ops if o["fin"] > o["inicio"])
            hay["cierran a la vez"] += max(cierran.values(), default=0) > 1
            hay["una abre cuando otra cierra"] += bool(abren.keys() & cierran.keys())
            for o in ops:
                abre, cierra = o["inicio"].astimezone(praga), o["fin"].astimezone(praga)
                hay["abre a las 00:00"] += f"{abre:%H:%M:%S}" == "00:00:00"
                hay["cierra a las 00:00"] += f"{cierra:%H:%M:%S}" == "00:00:00"
                hay["cruza la medianoche"] += cierra.date() > abre.date()
                hay["cierra en fin de semana"] += cierra.weekday() >= calendar.SATURDAY
                hay["cruza el fin de semana"] += abre.weekday() > cierra.weekday()
                hay["cierra en el mes siguiente"] += f"{cierra:%Y-%m}" > mes
                hay["sin stop"] += o["stop"] is None
                hay["D igual a 0"] += o["stop"] == o["entrada"]
                hay["una venta"] += o["direccion"] == -1
    assert [que for que, veces in hay.items() if not veces] == []


# =========================================================================== 13. los ataques (W5)


@pytest.mark.parametrize(
    "sueltos",
    [
        pytest.param(["--libro", "2024-07=C:/inventado/Backtest", "zzz", "+31R.xlsx"], id="sobra"),
        pytest.param(["--zzz", "20123.45"], id="otra-opcion"),
        pytest.param(["--libro"], id="sin-valor"),
        pytest.param(None, id="sin-raiz"),
    ],
)
def test_los_argumentos_malos_no_se_repiten(
    comando: ModuleType, repo: Repo, capsys: pytest.CaptureFixture[str], sueltos: list[str] | None
) -> None:
    ruta = repo.escribir("declaracion.yaml", MINIMO)
    raiz = [] if sueltos is None else ["--raiz", str(repo.raiz)]
    capsys.readouterr()
    codigo = comando.main([*raiz, "--declaracion", str(ruta), *(sueltos or [])])
    visto = capsys.readouterr()
    comprobar_error((codigo, visto.out.splitlines()), "declaracion/argumento")
    assert visto.err == "" and "zzz" not in visto.out and "20123" not in visto.out


@pytest.mark.parametrize(("dias", "vale"), [(30, True), (31, False), (20240409, False)])
def test_los_dias_operados_caben_en_su_mes(
    comando: ModuleType, repo: Repo, dias: int, vale: bool
) -> None:
    """Es el unico numero de un mes caido que se imprime. Abril tiene 30 dias."""
    meses = {"2024-07": saltado(), "2024-04": no_valida("otra", dias=dias)}
    c = caso(meses, operativa="sin escribir")
    salida = medir(comando, repo, repo.declarar(c.doc), [])
    if vale:
        assert salida == (0, ["N 0", "toca pedir 2024-08"])
    else:
        comprobar_error(salida, FORMA, "dias_operados")


@pytest.mark.parametrize(
    "fuente",
    [
        ".git/COMMIT_EDITMSG",
        "docs/plan/nota.md",
        "docs/nota.md",
        "docs/validation/COPIA-INVENTADA.yaml",
        "docs/validation/HOLDOUT-EXPOSICIONES.md",
        "knowledge/cases/caso-inventado.yaml",
        "knowledge/corpus/transcripciones/inventada.md",
        "knowledge/feedback/fb-inventado.md",
    ],
)
def test_solo_valen_de_fuente_los_informes_y_los_encargos(
    comando: ModuleType, repo: Repo, fuente: str
) -> None:
    """La cita esta en el fichero: lo que no vale es el sitio. En los encargos, si."""
    c = caso({})
    buenas = ("docs/encargos/inventado.md", "docs/validation/anexos/inventado.md")
    for donde, vale in ((fuente, False), *((buena, True) for buena in buenas)):
        repo.escribir(donde, f"«{CITA_OPERATIVA}»\n")
        c.doc["operativa"]["fuente"] = donde
        salida = medir(comando, repo, repo.declarar(c.doc), [])
        if vale:
            assert salida == (0, ["N 0", "toca pedir 2024-07"])
        else:
            comprobar_error(salida, "declaracion/fuente", "operativa")


@pytest.mark.parametrize("copiado", [False, True])
def test_un_solo_libro_con_las_filas_de_dos_meses(
    comando: ModuleType, repo: Repo, copiado: bool
) -> None:
    """Una pestana con las 69 de julio y las 66 de abril, y cada mes declara las suyas: el lector
    aparta las del otro sin decirlo y el recuento cuadraria. Copiarlo con otro nombre es igual."""
    c = base()
    ruta = repo.libro("2024-07", [fila_de(o) for ops in c.filas.values() for o in ops])
    rutas = {"2024-07": ruta, "2024-04": ruta.with_name("otra.xlsx") if copiado else ruta}
    if copiado:
        rutas["2024-04"].write_bytes(ruta.read_bytes())
    for mes, suya in rutas.items():
        c.doc["meses"][mes]["libro"] = {"ruta": suya.as_posix(), "sha256": sha256_de(suya)}
    libros = [f"{mes}={suya.as_posix()}" for mes, suya in rutas.items()]
    salida = medir(comando, repo, repo.declarar(c.doc), libros)
    comprobar_error(salida, "declaracion/libro", "2024-04")


@pytest.mark.parametrize(
    ("mes", "dia", "vale"),
    [
        ("2026-12", "2027-01-10", True),
        ("2027-01", "2027-01-10", False),
        ("2027-02", "2027-01-10", False),
        ("2027-01", "2027-01-29", False),  # el ultimo viernes de enero
        ("2027-01", "2027-01-30", True),
    ],
)
def test_la_mediana_de_un_mes_que_no_ha_terminado(
    comando: ModuleType, repo: Repo, mes: str, dia: str, vale: bool
) -> None:
    """Con «no cubre» en los dos medidos, manda la de fuera y quita el PROVISIONAL. Que un mes que
    no ha llegado «no cubre» es verdad."""
    c = base(
        costes_reales=costes(
            {"2024-07": "no cubre", "2024-04": "no cubre", mes: "1.2", "2027-03": "no cubre"}
        )
    )
    c.doc["declarado_el"] = dia
    codigo, lineas = lanzar(comando, repo, c)
    if vale:
        assert codigo == 0 and "LECTURA: gana" in lineas
    else:
        comprobar_error((codigo, lineas), "declaracion/costes", "costes_reales.meses")


@pytest.mark.parametrize(
    ("viejo", "nuevo"),
    [
        pytest.param("n_minimo o hay menos", "n_minimo y hay menos", id="antes-de-leer"),
        pytest.param("remuestreo mayor que 0", "remuestreo mayor que 0.05", id="gana"),
        pytest.param("de esos saldos llega a", "de esos saldos pasa de", id="falla-d"),
        pytest.param("viernes, en registro", "sábado, en registro", id="dia-de-mercado"),
        pytest.param("la mayor de las medianas", "la menor de las medianas", id="medianas"),
        pytest.param("por el spread sin determinar", "salvo que una sea gana", id="distintas"),
    ],
)
def test_una_regla_en_prosa_cambiada_para(
    comando: ModuleType, tmp_path: Path, viejo: str, nuevo: str
) -> None:
    """Esas reglas estan programadas en el guion: con otro texto habria que releerlo entero."""
    otro = Repo(tmp_path / "repo")
    otro.cambiar(PREMISA_NASDAQ, viejo, nuevo)
    salida = medir(comando, otro, otro.escribir("declaracion.yaml", MINIMO), [])
    comprobar_error(salida, "criterio/frase", "PREMISA-NASDAQ.yaml")
    comprobar_error(lanzar(comando, otro, base()), "criterio/frase", "PREMISA-NASDAQ.yaml")


@pytest.mark.parametrize(
    ("entrada", "punto", "vale"),
    [
        pytest.param("200000", "10", True, id="buena"),
        pytest.param("20000", "10", False, id="mal-en-un-mes"),
        pytest.param("20000", "0.1", False, id="mal-hacia-el-otro-lado"),
        pytest.param("200000", "0.1", False, id="al-reves"),
        pytest.param("200000", "100", False, id="igual-de-lejos"),
        pytest.param("200000", "1", False, id="sin-declararla"),
        pytest.param("2000000", "10", False, id="un-cero-de-menos"),
        pytest.param("16500", "1", True, id="el-indice-se-mueve"),
        pytest.param("165000", "10", True, id="el-indice-se-mueve-en-otra-escala"),
    ],
)
def test_otra_escala_en_un_mes_tiene_que_juntar_los_precios(
    comando: ModuleType, repo: Repo, entrada: str, punto: str, vale: bool
) -> None:
    """Julio va a 20000 con 1 por punto. Si abril va mal, el spread pesaria lo que no es."""
    c = base()
    c.filas["2024-04"] = numerar(repartir(ABRIL, 66, entrada=entrada, d="100", p="50"))
    c.doc["meses"]["2024-04"]["precio_por_punto"] = punto
    codigo, lineas = lanzar(comando, repo, c)
    if vale:
        assert codigo == 0 and "LECTURA: gana, PROVISIONAL" in lineas
    else:
        comprobar_error((codigo, lineas), "libro/unidad", "2024-07, 2024-04")


@pytest.mark.parametrize(
    ("abril", "agosto"), [(("179000", "1"), ("190000", "10")), (("20000", "1"), ("20000", "10"))]
)
def test_con_tres_meses_basta_uno_en_otra_escala(
    comando: ModuleType, repo: Repo, abril: tuple[str, str], agosto: tuple[str, str]
) -> None:
    """En el primero, abril va a 10 y dice 1: de punta a punta, 9,42 veces en puntos y 9,5 en crudo.
    Con 90 operaciones no se calcula nada, y el error sale igual."""
    c = caso({"2024-07": repartir(JULIO, 30)})
    for mes, dias, (entrada, punto) in (("2024-04", ABRIL, abril), ("2024-08", AGOSTO, agosto)):
        otro = caso({mes: repartir(dias, 30, entrada=entrada)})
        c.filas[mes] = otro.filas[mes]
        c.doc["meses"][mes] = otro.doc["meses"][mes] | {"precio_por_punto": punto}
    comprobar_error(lanzar(comando, repo, c), "libro/unidad", "2024-07, 2024-04, 2024-08")


def test_un_mes_sin_filas_no_tiene_escala_que_comparar(comando: ModuleType, repo: Repo) -> None:
    c = caso({"2024-07": repartir(JULIO, 120), "2024-04": []})
    c.doc["meses"]["2024-04"]["precio_por_punto"] = "10"
    assert lanzar(comando, repo, c) == (0, ["N 120", "toca pedir 2024-08"])


def test_las_identicas_declaradas_se_cuentan(comando: ModuleType, crit: Any) -> None:
    """Tres veces la misma en julio y dos en abril: sobran 2 + 1. Sin repetidas no hay linea."""
    julio, abril = repartir(JULIO, 69), repartir(ABRIL, 66)
    c = caso({"2024-07": [*julio, julio[0], julio[0]], "2024-04": [*abril, abril[5]]})
    for bloque in c.doc["meses"].values():
        bloque["filas_identicas"] = {"cita": CITA_IDENTICAS, "fuente": FUENTE}
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert lineas[1] == "N 138; meses: 2024-07, 2024-04"
    assert lineas[3] == "filas idénticas a otra de su mes, declaradas órdenes distintas: 3"


@pytest.mark.parametrize("fin", ["9999/12/31 23:59:59", "9999/12/30 23:30:00"])
@pytest.mark.parametrize("p", ["5", "-5"], ids=["con-gana", "sin-gana"])
def test_el_ultimo_instante_del_calendario_es_ilegible(
    comando: ModuleType, repo: Repo, p: str, fin: str
) -> None:
    """No tiene medianoche siguiente, que la cuenta mira: las 23:30 del 30 en UTC son ya el 31 en
    Praga. El error no depende de la lectura."""
    c = base(p)
    filas = [fila_de(o, "UTC") for o in c.filas["2024-07"]]
    filas[0][5] = fin
    salida = lanzar(comando, repo, c, crudas={"2024-07": filas}, huso="UTC")
    comprobar_error(salida, "libro/celda", "2024-07: el instante de la salida: ilegible")


@pytest.mark.parametrize(
    ("columna", "valor"), [(0, "02-07-2024 zzz"), (0, "2024/08/02 10:00:00"), (6, "9" * 5000)]
)
def test_nadie_escribe_por_su_cuenta_al_leer_un_libro(
    comando: ModuleType, repo: Repo, capfd: pytest.CaptureFixture[str], columna: int, valor: str
) -> None:
    c, filas = tres_filas()
    filas[1][columna] = valor
    capfd.readouterr()
    _, lineas = lanzar(comando, repo, c, crudas={"2024-07": filas})
    visto = capfd.readouterr()
    assert (visto.out, visto.err) == ("", "")
    assert "zzz" not in "\n".join(lineas) and "9999" not in "\n".join(lineas)


# --------------------------------------------------------------------------- el libro por dentro

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_PAQUETE = "http://schemas.openxmlformats.org/package/2006/relationships"
HOJA = "xl/worksheets/sheet{}.xml"


def con_texto(ref: str, dentro: str) -> str:
    return f'<c r="{ref}" t="inlineStr"><is>{dentro}</is></c>'


def hoja(filas: Sequence[Sequence[str]], cambios: Mapping[str, str] | None = None) -> str:
    """El XML de una hoja con su cabecera. `cambios`: referencia («E2») a el XML de esa celda."""
    xml = [f'<worksheet xmlns="{NS}"><sheetData>']
    for n, valores in enumerate([CABECERAS, *filas], start=1):
        celdas = [(f"{'ABCDEFGH'[i]}{n}", valor) for i, valor in enumerate(valores)]
        escritas = [(cambios or {}).get(r) or con_texto(r, f"<t>{v}</t>") for r, v in celdas]
        xml.append(f'<row r="{n}">{"".join(escritas)}</row>')
    return "".join([*xml, "</sheetData></worksheet>"])


def paquete(
    ruta: Path,
    hojas: Sequence[tuple[str, int]],
    partes: Mapping[str, str],
    destino: str | None = "worksheets/sheet{}.xml",
) -> None:
    """Un xlsx. `hojas`: nombre y numero de su fichero, en el orden del libro. `destino`: como
    escribe cada relacion su hoja; None, sin fichero de relaciones."""
    lista = "".join(f'<sheet name="{x}" sheetId="{n}" r:id="rId{n}"/>' for x, n in hojas)
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        cabeza = f'<workbook xmlns="{NS}" xmlns:r="{NS_R}">'
        z.writestr("xl/workbook.xml", f"{cabeza}<sheets>{lista}</sheets></workbook>")
        if destino is not None:
            suyas = "".join(
                f'<Relationship Id="rId{n}" Type="{NS_R}/worksheet" Target="{destino.format(n)}"/>'
                for n in sorted({n for _, n in hojas})
            )
            z.writestr(
                "xl/_rels/workbook.xml.rels",
                f'<Relationships xmlns="{NS_PAQUETE}">{suyas}</Relationships>',
            )
        for miembro, texto in partes.items():
            z.writestr(miembro, texto)


def con_julio(comando: ModuleType, repo: Repo, c: Caso, escribe: Callable[[Path], None]) -> Salida:
    """De punta a punta, con el libro de julio escrito por `escribe` y declarado en libros.yaml."""
    libros = preparar(repo, c)
    ruta = Path(c.doc["meses"]["2024-07"]["libro"]["ruta"])
    entrada = repo.libros[sha256_de(ruta)]
    escribe(ruta)
    repo.libros[sha256_de(ruta)] = dict(entrada)
    repo.escribir_libros()
    c.doc["meses"]["2024-07"]["libro"]["sha256"] = sha256_de(ruta)
    return medir(comando, repo, repo.declarar(c.doc), libros)


BIEN = "bien"
TIPOS = {
    "numero": ("E2", '<c r="E2"><v>20005</v></c>', BIEN),
    "numero-con-tipo": ("E2", '<c r="E2" t="n"><v>20005</v></c>', BIEN),
    "formula-con-valor": ("E2", '<c r="E2" t="str"><f>D2+15</f><v>20005</v></c>', BIEN),
    "en-trozos": ("E2", con_texto("E2", "<r><t>200</t></r><r><t>05</t></r>"), BIEN),
    "compartido": ("E2", '<c r="E2" t="s"><v>1</v></c>', "libro/lector"),
    "booleano": ("E2", '<c r="E2" t="b"><v>1</v></c>', "libro/lector"),
    "stop-booleano": ("D2", '<c r="D2" t="b"><v>1</v></c>', "libro/lector"),
    "formula-sin-valor": ("E2", '<c r="E2"><f>D2+15</f></c>', "libro/lector"),
    "stop-formula-sin-valor": ("D2", '<c r="D2"><f>C2-10</f></c>', "libro/lector"),
    "stop-formula-vacia": ("D2", '<c r="D2"><f>C2-10</f><v></v></c>', "libro/lector"),
    "stop-sin-su-sitio": (
        "D2",
        '<c t="inlineStr"><is><t>19990</t></is></c>',
        "libro/lector",
    ),
    "stop-booleano-en-medio": ("D30", '<c r="D30" t="b"><v>1</v></c>', "libro/lector"),
    "compartido-en-la-ultima": ("E70", '<c r="E70" t="s"><v>1</v></c>', "libro/lector"),
    "usd-compartido": ("G2", '<c r="G2" t="s"><v>0</v></c>', "libro/lector"),
    "repetida": (
        "E2",
        con_texto("E2", "<t>20005</t>") + con_texto("E2", "<t>30000</t>"),
        "libro/lector",
    ),
    "fonetico": (
        "E2",
        con_texto("E2", '<t>20005</t><rPh sb="0" eb="1"><t>9</t></rPh>'),
        "libro/lector",
    ),
    "error-de-excel": ("E2", '<c r="E2" t="e"><v>#N/A</v></c>', "libro/celda"),
}


@pytest.mark.parametrize("nombre", TIPOS)
def test_una_celda_de_otro_tipo_se_lee_bien_o_para(
    comando: ModuleType, repo: Repo, nombre: str
) -> None:
    """La primera fila de julio, con una celda escrita como lo haria otro programa. El lector da el
    indice de un texto compartido, un 1 por VERDADERO y nada por una formula sin valor."""
    ref, xml, espera = TIPOS[nombre]
    c = base()
    filas = [fila_de(o) for o in c.filas["2024-07"]]
    partes = {HOJA.format(1): hoja(filas, {ref: xml})}
    salida = con_julio(comando, repo, c, lambda ruta: paquete(ruta, [(PESTANA, 1)], partes))
    if espera == BIEN:
        assert salida[0] == 0 and salida[1][:-LINEAS_DE_SELLO] == EJEMPLO
    else:
        comprobar_error(salida, espera, "2024-07")


@pytest.mark.parametrize(
    ("hojas", "destino", "vale"),
    [
        pytest.param([(PESTANA, 1)], None, True, id="una-sin-relaciones"),
        pytest.param([(PESTANA, 1)], "/xl/worksheets/sheet{}.xml", True, id="ruta-absoluta"),
        pytest.param([(PESTANA, 1)], "../xl/worksheets/sheet{}.xml", True, id="con-rodeo"),
        pytest.param([(PESTANA, 1), ("otra", 2)], "worksheets/sheet{}.xml", True, id="en-orden"),
        pytest.param([("otra", 2), (PESTANA, 1)], "worksheets/sheet{}.xml", False, id="cambiadas"),
        pytest.param([(PESTANA, 1), ("otra", 2)], None, False, id="dos-sin-relaciones"),
        pytest.param([(PESTANA, 1), (PESTANA, 2)], "worksheets/sheet{}.xml", False, id="repetida"),
    ],
)
def test_la_hoja_que_se_lee_es_la_declarada(
    comando: ModuleType,
    repo: Repo,
    hojas: list[tuple[str, int]],
    destino: str | None,
    vale: bool,
) -> None:
    """La buena esta siempre en sheet1.xml; la otra trae las mismas filas, perdiendo."""
    c = base()
    buenas = [fila_de(o) for o in c.filas["2024-07"]]
    malas = [[*fila[:4], "19995", fila[5], "-1"] for fila in buenas]
    partes = {HOJA.format(1): hoja(buenas), HOJA.format(2): hoja(malas)}
    salida = con_julio(comando, repo, c, lambda ruta: paquete(ruta, hojas, partes, destino))
    if vale:
        assert salida[0] == 0 and salida[1][:-LINEAS_DE_SELLO] == EJEMPLO
    else:
        comprobar_error(salida, "libro/lector", "2024-07")


@pytest.mark.parametrize(
    ("de_mas", "vale"), [("initialSL", False), ("dateEnd", False), ("otra", True)]
)
def test_una_columna_repetida_para(
    comando: ModuleType, repo: Repo, de_mas: str, vale: bool
) -> None:
    """El lector da la ultima sin decirlo, y el control no lo ve: no mira ni el stop ni la hora."""
    c = base()
    crudas = {mes: [[*fila_de(o), "19995"] for o in ops] for mes, ops in c.filas.items()}
    salida = lanzar(comando, repo, c, crudas=crudas, cabeceras=[*CABECERAS, de_mas])
    if vale:
        assert salida[0] == 0 and salida[1][:-LINEAS_DE_SELLO] == EJEMPLO
    else:
        comprobar_error(salida, "libro/lector", "2024-07")


EN_V = {
    f"{x}1": f'<c r="{x}1" t="str"><v>{texto}</v></c>'
    for x, texto in zip("ABCDEFG", CABECERAS, strict=True)
}
EN_TROZOS = {"D1": con_texto("D1", "<r><t>initial</t></r><r><t>SL</t></r>")}
STOP_BOOLEANO = {"D2": '<c r="D2" t="b"><v>1</v></c>'}
OTRO_STOP = {"G1": f'{EN_V["G1"]}<c r="H1" t="str"><v>initialSL</v></c>'}


@pytest.mark.parametrize(
    ("cambios", "vale"),
    [
        pytest.param(EN_V, True, id="en-v"),
        pytest.param(EN_V | STOP_BOOLEANO, False, id="en-v-y-un-booleano"),
        pytest.param(OTRO_STOP, False, id="en-v-y-repetida"),
        pytest.param(EN_TROZOS, True, id="en-trozos"),
        pytest.param(EN_TROZOS | STOP_BOOLEANO, False, id="en-trozos-y-un-booleano"),
        pytest.param({"D1": con_texto("D1", "<t>zzz</t>")}, False, id="otra-cabecera"),
        pytest.param(  # en lo que no se declara cabe todo, y repetido
            {
                "G1": EN_V["G1"] + "".join(con_texto(f"{x}1", "<t>otra</t>") for x in "HI"),
                "G2": con_texto("G2", "<t>1</t>")
                + '<c r="H2" t="b"><v>1</v></c><c r="I2"><f>A2</f></c>',
            },
            True,
            id="lo-que-no-se-declara",
        ),
    ],
)
def test_la_cabecera_se_encuentra_como_la_encuentra_el_lector(
    comando: ModuleType, repo: Repo, cambios: dict[str, str], vale: bool
) -> None:
    c = base()
    partes = {HOJA.format(1): hoja([fila_de(o) for o in c.filas["2024-07"]], cambios)}
    salida = con_julio(comando, repo, c, lambda ruta: paquete(ruta, [(PESTANA, 1)], partes))
    if vale:
        assert salida[0] == 0 and salida[1][:-LINEAS_DE_SELLO] == EJEMPLO
    else:
        comprobar_error(salida, "libro/lector", "2024-07")


def test_un_libro_con_un_mes_en_cada_pestana(comando: ModuleType, repo: Repo) -> None:
    """El mismo libro en los dos meses, con otra pestana: ninguna fila es de otro mes."""
    c = base()
    preparar(repo, c)
    entrada = dict(next(iter(repo.libros.values())))
    ruta = Path(c.doc["meses"]["2024-07"]["libro"]["ruta"])
    pestanas = {"2024-07": "de julio", "2024-04": "de abril"}
    partes = {
        HOJA.format(n): hoja([fila_de(o) for o in c.filas[mes]])
        for n, mes in enumerate(pestanas, start=1)
    }
    paquete(ruta, [("de julio", 1), ("de abril", 2)], partes)
    repo.libros[sha256_de(ruta)] = entrada
    repo.escribir_libros()
    for mes, pestana in pestanas.items():
        c.doc["meses"][mes]["libro"] = {"ruta": ruta.as_posix(), "sha256": sha256_de(ruta)}
        c.doc["meses"][mes]["pestana"] = pestana
    libros = [f"{mes}={ruta.as_posix()}" for mes in pestanas]
    codigo, lineas = medir(comando, repo, repo.declarar(c.doc), libros)
    assert codigo == 0 and lineas[:-LINEAS_DE_SELLO] == EJEMPLO


def _texto_plano(ruta: Path) -> None:
    ruta.write_text("dateStart,side,entryPrice\n", encoding="utf-8")


def _cortado(ruta: Path) -> None:
    datos = ruta.read_bytes()
    ruta.write_bytes(datos[: len(datos) // 2])


def _byte_cambiado(ruta: Path) -> None:
    datos = bytearray(ruta.read_bytes())
    datos[datos.index(b"20005")] ^= 1  # sin comprimir: el CRC deja de casar
    ruta.write_bytes(bytes(datos))


def _sin_la_hoja(ruta: Path) -> None:
    paquete(ruta, [(PESTANA, 1)], {})


def _xml_cortado(ruta: Path) -> None:
    paquete(ruta, [(PESTANA, 1)], {HOJA.format(1): hoja([])[:-20]})


@pytest.mark.parametrize(
    "rompe", [_texto_plano, _cortado, _byte_cambiado, _sin_la_hoja, _xml_cortado]
)
def test_un_fichero_roto_para(
    comando: ModuleType, repo: Repo, rompe: Callable[[Path], None]
) -> None:
    comprobar_error(con_julio(comando, repo, base(), rompe), "libro/lector", "2024-07")


# =========================================================================== 14. lo no visto


@pytest.mark.parametrize(
    ("cambios", "ident", "clave"),
    [
        pytest.param(
            [
                ("  comision: 0\n", "  comision: 2\n"),
                ("comision: 0, salvo lo de", "comision: 2, salvo lo de"),
            ],
            "criterio/frase",
            "medidas.comision",
            id="comision-del-criterio-no-nula",
        ),
        pytest.param(
            [("n_minimo o hay menos de dos meses", "n_minimo o hay menos de uno meses")],
            "criterio/frase",
            "lectura.antes_de_leer.cuando",
            id="minimos-de-meses-sin-cruzar",
        ),
        pytest.param(
            [
                (
                    "pasan del 5 % de las filas del mes, el mes es no válida",
                    "pasan del 5 % de las filas del mes, el mes es no válida salvo en julio",
                )
            ],
            "criterio/frase",
            "medidas.fuera_maximo",
            id="frase-con-cola",
        ),
        pytest.param(
            [("cuenta_usd: 100000", "cuenta_usd: 200000")],
            "criterio/capital",
            "",
            id="capital-solo-por-debajo",
        ),
    ],
)
def test_un_criterio_que_se_contradice_para(
    comando: ModuleType,
    tmp_path: Path,
    cambios: list[tuple[str, str]],
    ident: str,
    clave: str,
) -> None:
    otro = Repo(tmp_path / "repo")
    for viejo, nuevo in cambios:
        otro.cambiar(PREMISA_NASDAQ, viejo, nuevo)
    salida = medir(comando, otro, otro.escribir("declaracion.yaml", MINIMO), [])
    comprobar_error(salida, ident, clave)


ENTRADA_POR_SALIDA = [CABECERAS[i] for i in (0, 1, 4, 3, 2, 5, 6)]


@pytest.mark.parametrize(
    ("cambio", "ident"),
    [
        pytest.param(
            pon(f"{J}.declaracion_del_trader.cita", "zzz no esta"),
            "declaracion/cita",
            id="cita-del-comprobado-sin-mirar",
        ),
        pytest.param(
            pon("operativa.cita", CITA_OPERATIVA.upper()),
            "declaracion/cita",
            id="cita-sin-mayusculas",
        ),
        pytest.param(
            pon(f"{J}.cabeceras", ENTRADA_POR_SALIDA),
            "declaracion/cabeceras",
            id="cabeceras-sin-orden",
        ),
        pytest.param(
            pon(f"{J}.horario.tramos", [{"desde": "10:00", "hasta": "10:00"}]),
            "declaracion/horario",
            id="horario-vacio",
        ),
        pytest.param(
            pon(f"{E}.temporalidades.sesgo", "D1"),
            "declaracion/temporalidades",
            id="temporalidades-solo-la-caja-sesgo",
        ),
        pytest.param(
            pon(f"{E}.temporalidades.liquidez", "M5"),
            "declaracion/temporalidades",
            id="temporalidades-solo-la-caja-liquidez",
        ),
    ],
)
def test_mas_declaraciones_malas(
    comando: ModuleType, repo: Repo, cambio: Cambio, ident: str
) -> None:
    """Sobre `rica()`, cuyos libros no existen: si pasara la declaracion, saldria libro/lector."""
    doc = rica()
    cambio(doc)
    comprobar_error(medir(comando, repo, repo.declarar(doc), LIBROS_RICA), ident)


def test_el_dia_de_una_fila_no_es_el_del_huso_del_horario(comando: ModuleType, repo: Repo) -> None:
    """dias-en-el-huso-del-horario: las 00:30 del 11 en Madrid son las 18:30 del 10 en Nueva York,
    y el 10 se declara sin velas. El dia es el 11, y no es ningun error."""
    c = caso({"2024-07": [op("2024-07-11", "00:30")]})
    c.doc["meses"]["2024-07"]["horario"] = horario("04:00", "06:00", "America/New_York")
    c.doc["meses"]["2024-07"]["dias_sin_velas"]["dias"] = ["2024-07-10"]
    assert lanzar(comando, repo, c) == (0, ["N 1", "toca pedir 2024-04"])


def test_un_libro_que_no_existe_no_ensena_su_ruta(comando: ModuleType, repo: Repo) -> None:
    """lector-con-su-texto: de la excepcion, solo su tipo; su texto lleva la ruta del libro."""
    salida = medir(comando, repo, repo.declarar(rica()), LIBROS_RICA)
    comprobar_error(salida, "libro/lector", "2024-07")
    assert "inventado" not in salida[1][0]


def test_un_percentil_0_con_denominadores_enormes(comando: ModuleType) -> None:
    """percentil-a-28-cifras: a + a + b = 0 justo, con 41 cifras en cada uno. A 28 cifras, a baja a
    10^40 y b se va a -(2 x 10^40 + 10^13): la suma deja de ser 0."""
    a, comun = 10**40 + 4 * 10**12, 3**90
    rs = [Fraction(a, comun), Fraction(a, comun), Fraction(-2 * a, comun)]
    dado = comando.percentil_exacto(
        rs, ["a", "a", "a"], ["a"], replicas=50, semilla=20261107, percentil=5
    )
    assert dado == (0, 0)


def test_las_medianas_a_0_estan_leidas(comando: ModuleType, crit: Any) -> None:
    """medianas-0-no-son-leidas: los dos meses, cubiertos, asi que el gana no es PROVISIONAL."""
    c = base(costes_reales=costes({"2024-07": "0", "2024-04": "0"}))
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    assert seccion(lineas, "## Costes reales") == [
        f"{mes}: spread mediano 0.0000; se resta además 0.0000" for mes in ("2024-07", "2024-04")
    ]
    assert linea(lineas, "LECTURA: ") == "LECTURA: gana"


def test_el_stop_de_la_que_gana_lleva_el_spread(comando: ModuleType, crit: Any) -> None:
    """el-stop-siempre-1R: con D = 7,5 el spread son 0,2 R. Cuatro de -1 R y una que gana: antes de
    sumarla, menos el spread, 4 x 1,2 + 1,2 = 6 justos (con un stop de 1, 5,8); tal cual, 5."""
    patron = {X: [*racha(X, 4, d="7.5"), mov(X, "14:00", "14:05", "1.5", "7.5")]}
    c = caso({"2024-07": que_gana("2024-07", patron), "2024-04": que_gana("2024-04")})
    codigo, lineas = resolver(comando, crit, c)
    assert codigo == 0
    comprobar_cuenta(lineas, D_EN_LAS_DOS[1:])


def test_una_p_de_0_con_usd_0_no_tiene_signo(comando: ModuleType, crit: Any) -> None:
    """control-cuenta-las-de-p-0: no casa ni deja de casar; contada dos veces, «no casan -1»."""
    julio = [*repartir(JULIO, 69), op("2024-07-05", "18:00", p="0", usd="0")]
    codigo, lineas = resolver(
        comando, crit, caso({"2024-07": julio, "2024-04": repartir(ABRIL, 66)})
    )
    assert codigo == 0
    assert linea(lineas, "control ").endswith("casan 135; no casan 0; sin signo 1")


# =========================================================================== 15. las mutaciones

Prueba = Callable[[ModuleType, Repo], Any]


def con_declaracion(cambio: Cambio) -> Prueba:
    """Lo que dice de `rica()` con ese cambio; sus libros no existen."""

    def prueba(guion: ModuleType, repo: Repo) -> Any:
        doc = rica()
        cambio(doc)
        return medir(guion, repo, repo.declarar(doc), LIBROS_RICA)

    return prueba


def con_filas(hacer: Callable[[], Caso]) -> Prueba:
    """Lo que da `resolver` con ese caso."""

    def prueba(guion: ModuleType, repo: Repo) -> Any:
        return resolver(guion, guion.cargar_el_criterio(repo.raiz), hacer())

    return prueba


def _suma_cero(guion: ModuleType, _: Repo) -> Any:
    # cortados a 28 cifras, el tercio y el sexto no llegan al medio, y el 0 seria negativo
    rs = [Fraction(1, 3), Fraction(1, 6), Fraction(-1, 2)]
    return guion.percentil_exacto(rs, ["a"] * 3, ["a"], replicas=50, semilla=7, percentil=5)


def _revienta(guion: ModuleType, repo: Repo) -> Any:
    def resolver_roto(*_: Any) -> None:
        raise ValueError("zzz 20123.45")

    bueno = guion.__dict__["resolver"]
    guion.__dict__["resolver"] = resolver_roto
    try:
        return lanzar(guion, repo, tres_filas()[0])
    finally:
        guion.__dict__["resolver"] = bueno


def _en_julio(patron: Mapping[str, Sequence[Op]]) -> Caso:
    return caso({"2024-07": que_gana("2024-07", patron), "2024-04": que_gana("2024-04")})


# Las diez que mas protegen, de las 112 de W5: el texto, su cambio y con que se nota
MUTACIONES: dict[str, tuple[str, str, Prueba]] = {
    # la entrada por la salida: lo que pierde gana
    "cabeceras-sin-orden": (
        "or tuple(valor[:-1]) != crit.columnas",
        "or set(valor[:-1]) != set(crit.columnas)",
        con_declaracion(pon(f"{J}.cabeceras", ENTRADA_POR_SALIDA)),
    ),
    "cita-del-comprobado-sin-mirar": (
        "if isinstance(m, Comprobado | Saltado):",
        "if isinstance(m, Saltado):",
        con_declaracion(pon(f"{J}.declaracion_del_trader.cita", "zzz no esta")),
    ),
    "libro-antes-que-las-citas": (
        "        comprobar_citas(decl, raiz, declaracion)\n"
        "        rutas = emparejar_libros(libros, decl)\n",
        "        rutas = emparejar_libros(libros, decl)\n"
        "        for m in decl.comprobados():\n"
        "            leer_libro(m, rutas[m.mes], crit, raiz)\n"
        "        comprobar_citas(decl, raiz, declaracion)\n",
        con_declaracion(pon("operativa.cita", "zzz no esta")),
    ),
    # con un mes vacio al lado, saldria la cifra de un mes solo
    "basta-con-meses-vacios": (
        "sum(n > 0 for n in ns) >= crit.minimo_meses",
        "len(ns) >= crit.minimo_meses",
        con_filas(lambda: caso({"2024-07": repartir(JULIO, 115), "2024-04": []})),
    ),
    "dias-solo-con-operaciones": (
        "dias = [dia for mes in sorted(abarca) for dia in abarca[mes]]",
        "dias = sorted({o.dia for o in ops})",
        con_filas(
            lambda: caso(
                {"2024-07": repartir(JULIO[:6], 60), "2024-04": repartir(ABRIL[:4], 40, p="4")}
            )
        ),
    ),
    "percentil-sin-denominador-comun": (
        "comun = math.lcm(*(r.denominator for r in rs))",
        "comun = 10**28",
        _suma_cero,
    ),
    # menos el spread, el stop de la que gana cuesta 1,2 R
    "el-stop-siempre-1R": (
        "[max(Fraction(1), (o.d + resta[nombre]) / o.d) for o, _ in suyas],",
        "[Fraction(1) for _ in suyas],",
        con_filas(
            lambda: _en_julio({X: [*racha(X, 4, d="7.5"), mov(X, "14:00", "14:05", "1.5", "7.5")]})
        ),
    ),
    # seis de -1 R son 3.000 justos, y el saldo de corte ya va por encima del capital
    "diaria-sobre-el-corte": (
        "s.corte - s.valor >= diaria * capital",
        "s.corte - s.valor >= diaria * s.corte",
        con_filas(lambda: _en_julio({X: racha(X, 6)})),
    ),
    "provisional-solo-sin-leer": (
        'return "gana" if _medianas_leidas(decl.costes) else crit.provisional',
        'return "gana" if decl.costes is not None else crit.provisional',
        con_filas(
            lambda: base(costes_reales=costes({"2024-07": "no cubre", "2024-04": "no cubre"}))
        ),
    ),
    "excepcion-con-su-texto": (
        'f"un error no previsto ({type(exc).__name__})"',
        'f"un error no previsto ({exc})"',
        _revienta,
    ),
}


@pytest.mark.parametrize("nombre", MUTACIONES)
def test_una_mutacion_del_guion_se_nota(
    comando: ModuleType, repo: Repo, tmp_path: Path, nombre: str
) -> None:
    """El guion con un texto cambiado, en una copia: la misma prueba tiene que dar otra cosa."""
    viejo, nuevo, prueba = MUTACIONES[nombre]
    texto = COMANDO.read_text(encoding="utf-8")
    assert texto.count(viejo) == 1
    copia = tmp_path / "mutante.py"
    copia.write_text(texto.replace(viejo, nuevo), encoding="utf-8", newline="\n")
    spec = importlib.util.spec_from_file_location("mutante_de_la_premisa", copia)
    assert spec is not None and spec.loader is not None
    mutante = importlib.util.module_from_spec(spec)
    sys.modules["mutante_de_la_premisa"] = mutante
    try:
        spec.loader.exec_module(mutante)
        assert prueba(mutante, repo) != prueba(comando, repo)
    finally:
        del sys.modules["mutante_de_la_premisa"]
