"""La matriz de casos de la premisa en NAS100 contra `scripts/medir_premisa_nasdaq.py`.

Rama `trabajo/enmienda-premisa-nasdaq`; el criterio es `docs/plan/PREMISA-NASDAQ.yaml`. Todo es
INVENTADO: ningún test lee un libro real. El nombre o el id de cada test lleva el de su fila en la
matriz (C1 a C27, E, R, N, P, Z, K, T, F, L, D, M, Y), que está en el anexo de
docs/validation/ENMIENDA-PREMISA-NASDAQ.md, y lo esperado está escrito a mano.

Los estados de un mes, en el orden de la lista (J 2024-07, A 2024-04, G 2024-08, E 2024-01): V
comprobado con operaciones, Z comprobado sin ninguna, C no válida, S saltado, U sin declarar.

Salvo que se diga, D son 30 puntos y las operaciones van una detrás de otra, desde las 15:30 de
Madrid, repartidas entre los 22 primeros días de mercado: una ganadora son +90 puntos (3 R) y una
perdedora, -30 (-1 R). Con el riesgo de 0,5 %, d) falla al perder 6 R en un día y e) al bajar de
-12 R. Las 10.000 réplicas son las del criterio; solo los 625 estados van con menos.
"""

from __future__ import annotations

import calendar
import copy
import importlib.util
import random
import re
import shutil
import sys
import zipfile
from collections import Counter
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal, getcontext
from functools import cache
from itertools import product
from pathlib import Path
from types import ModuleType
from typing import Any
from zoneinfo import ZoneInfo

import pytest
import yaml

from botsito.cases.criterio_fidelidad import PosicionCerrada, remuestreo_por_dias
from botsito.corpus.libros import sha256_de

RAIZ = Path(__file__).resolve().parents[2]
COMANDO = RAIZ / "scripts" / "medir_premisa_nasdaq.py"
PARAMETROS = "knowledge/spec/parametros.yaml"
CRITERIO = (
    "docs/plan/PREMISA-NASDAQ.yaml",
    "docs/plan/PREMISA-COSTES.yaml",
    "docs/plan/MEDIDA-COSTES-2024.yaml",
    "docs/plan/META-TECHO-PAREJAS.yaml",
    "knowledge/cases/criterio_fidelidad.yaml",
    PARAMETROS,
    "knowledge/cuentas/ftmo-2step-swing-100k.yaml",
)

LISTA = ("2024-07", "2024-04", "2024-08", "2024-01")
J, A, G, E = LISTA
MES = dict(zip("JAGE", LISTA, strict=True))
MADRID = "Europe/Madrid"
FIN_J = "2024-07-31"  # el último día de mercado de julio, sin operaciones en los datos de siempre
CAUSAS = (
    "cambiar de temporalidades",
    "no terminar el mes o no entregar en plazo lo pedido",
    "un libro que cambia al volver a exportarlo o que no se puede volver a exportar",
    "sesiones sin grabar o sin voz",
    "pasar de fuera_maximo",
    "otro spread, comisión o deslizamiento, o que no se vean ni se digan",
    "otra",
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
CITA = "una frase inventada"

# Los textos de la salida, uno a uno.
ROTULO = " [2024-01: lo operó en EURUSD]"
FRASE_DEL_SIGUE = (
    "sigue no quiere decir nada bueno ni malo; el mes siguiente se pide igual, y el trader no "
    "espera a esta palabra para empezarlo"
)
FALTAN_DOS = (
    "NO CALCULA [freno-no-toca]: faltan dos meses de la lista: el freno ya no se mira, toca la "
    "lectura"
)
LOS_CUATRO = (
    "NO CALCULA [freno-no-toca]: los cuatro meses están declarados: el freno ya no se mira, toca "
    "la lectura"
)
SIN_DOS = "NO CALCULA [freno-no-toca]: todavía no hay dos meses comprobados"
SIN_DOS_QUE_APORTEN = SIN_DOS + " que aporten operaciones medidas"
TARDE = "NO CALCULA [freno-tarde]: ya hay un mes posterior declarado: el freno ya no se mira"
YA_MIRADO = "NO CALCULA [freno-ya-mirado]: el freno ya se miró, y se mira una sola vez"
TERMINADA = (
    "NO CALCULA [medida-terminada]: el freno dijo para: la medida terminó como no_gana y no se lee "
    "ni se declara nada más"
)
COSTES_SIN_LEER = (
    "NO CALCULA [costes-sin-leer]: los costes de US100.cash están sin leer y no hay escrito de "
    "Aleks de que no hay vía: la lectura no se lanza"
)
POR_EL_SPREAD = "no_concluyente, por el spread sin determinar"
NO_PUEDE = "no puede salir gana: menos de tres meses comprobados que aporten operaciones medidas"
REBAJA_VISTO = "rebaja: incluye un mes que el trader reconoció tarde haber visto: "
REBAJA_CASO = "rebaja: hubo un caso no previsto decidido con cifras de R ya leídas"
REBAJA_USD = "rebaja: la suma de los resultados en USD, menos el spread, no es mayor que 0"
AVISO_VISTO = ": el trader reconoció tarde que ya lo había visto"
AVISO_TARDE = ": la declaración del trader llegó tarde"
AVISO_OPERATIVA = "la operativa se escribió después de empezar a operar"
AVISO_CASO = (
    "hubo un caso no previsto decidido con cifras de R ya leídas; cuál, en la declaración, "
    "caso_no_previsto_tarde"
)
NINGUNO = "no cabe con ninguno: no se migra, aunque la lectura sea gana"
EL_MENOR = "solo cabe con el menor: el riesgo no baja por esta cifra; lo decide un ADR propio"
CABE = "cabe"
D_MENOS = "no cabe; falla d) en menos_spread"
D_LAS_DOS = "no cabe; falla d) en tal_cual; falla d) en menos_spread"
E_MENOS = "no cabe; falla e) en menos_spread"
E_LAS_DOS = "no cabe; falla e) en tal_cual; falla e) en menos_spread"

GANA, PROVISIONAL, NO_GANA, NO_CONCLUYENTE = (
    "gana",
    "gana, PROVISIONAL",
    "no_gana",
    "no_concluyente",
)

Doc = dict[str, Any]
Salida = tuple[int, list[str]]


# =========================================================================== los datos


@dataclass(frozen=True)
class Op:
    inicio: datetime
    fin: datetime
    lado: int
    entrada: Decimal
    stop: Decimal | None
    salida: Decimal
    usd: Decimal


Ops = tuple[Op, ...]


def madrid(dia: str, hora: str) -> datetime:
    local = datetime.fromisoformat(f"{dia}T{hora}").replace(tzinfo=ZoneInfo(MADRID))
    return local.astimezone(UTC)


def op(
    dia: str,
    hora: str,
    fin: str | None = None,
    *,
    d: str = "30",
    p: str = "-30",
    usd: str | None = None,
    entrada: str = "20000",
) -> Op:
    """Una compra. `fin`: «HH:MM», «AAAA-MM-DD HH:MM», o 5 minutos después. El USD, si no se dice,
    es R por 500."""
    inicio = madrid(dia, hora)
    if fin is None:
        cierre = inicio + timedelta(minutes=5)
    else:
        *otro, a_las = fin.split(" ")
        cierre = madrid(otro[0] if otro else dia, a_las)
    precio, avance, riesgo = Decimal(entrada), Decimal(p), Decimal(d)
    importe = avance * 500 / riesgo if usd is None else Decimal(usd)
    return Op(
        inicio,
        cierre,
        1,
        precio,
        precio - riesgo,
        precio + avance,
        importe.quantize(Decimal("0.01")),
    )


def sin_stop(o: Op) -> Op:
    return replace(o, stop=None)


def al_reves(ops: Ops, cuantas: int) -> Ops:
    """Las primeras, con el signo del resultado en USD cambiado."""
    return tuple(replace(o, usd=-o.usd) if i < cuantas else o for i, o in enumerate(ops))


def mercado(mes: str) -> list[str]:
    ultimo = calendar.monthrange(int(mes[:4]), int(mes[5:]))[1]
    dias = [date.fromisoformat(f"{mes}-{n:02d}") for n in range(1, ultimo + 1)]
    return [d.isoformat() for d in dias if d.weekday() < 5]


def hora_mas(hora: str, minutos: int) -> str:
    total = int(hora[:2]) * 60 + int(hora[3:]) + minutos
    return f"{total // 60:02d}:{total % 60:02d}"


@cache
def ops(
    letra: str,
    patron: str,
    n: int = 50,
    *,
    d: str = "30",
    gana: str = "90",
    dias: tuple[int, int] = (0, 22),
    usd: tuple[str, str] | None = None,
) -> Ops:
    """`n` seguidas, repartidas entre los días de mercado `dias` (desde, hasta) de su mes; si no
    caben iguales, una más en los primeros. El patrón, de L y W, se repite. `usd`: el de una
    ganadora y el de una perdedora."""
    suyos = mercado(MES[letra])[slice(*dias)]
    salida: list[Op] = []
    for i, dia in enumerate(suyos):
        for h in range(n // len(suyos) + (i < n % len(suyos))):
            w = patron[len(salida) % len(patron)] == "W"
            importe = None if usd is None else usd[0 if w else 1]
            p = gana if w else f"-{d}"
            salida.append(op(dia, hora_mas("15:30", 6 * h), d=d, p=p, usd=importe))
    assert len(salida) == n
    return tuple(salida)


def seguidas(dia: str, ps: Sequence[str], d: str = "30", hora: str = "17:00") -> Ops:
    return tuple(op(dia, hora_mas(hora, 6 * i), d=d, p=p) for i, p in enumerate(ps))


Datos = dict[str, Ops]


def todo(patron: str, n: int = 50, **kw: Any) -> Datos:
    return {letra: ops(letra, patron, n, **kw) for letra in "JAGE"}


# Los patrones de la matriz: R media tal cual +0,60, -0,20, 0 y +0,20 (menos spread, 0,05 menos).
G50, P50, Q, M50 = "LLWLW", "LLLLW", "LLLW", "LLWLLWLLWL"
C25 = "LLWLLWLLWLLWLLWLLWLW"


def los_q() -> Datos:
    return {x: ops(x, Q, n) for x, n in zip("JAGE", (52, 48, 52, 48), strict=True)}


def los_t3() -> Datos:
    """Todas +3 puntos: +0,10 R justo, y +0,05 menos el spread."""
    return todo("W", gana="3")


def los_c25() -> Datos:
    return todo(C25, 40, d="5", gana="15")


def con_mas(letra: str, *otras: Op, datos: Datos | None = None) -> Datos:
    base = todo(G50) if datos is None else datos
    return {**base, letra: (*base[letra], *otras)}


def en_usd(g: str) -> Datos:
    """La base de la suma en dólares: cada ganadora g USD y cada perdedora -236."""
    return todo(G50, usd=(g, "-236"))


# =========================================================================== la declaración


@dataclass
class Caso:
    estados: str
    doc: Doc
    filas: dict[str, Ops]


def cita() -> Doc:
    return {"cita": CITA, "fuente": FUENTE}


def del_trader(*, visto: bool, tarde: bool) -> Doc:
    return {**cita(), "lo_habia_visto": visto, "tarde": tarde}


def costes(j: str, a: str, g: str, e: str, comision: str = "0", **fuera: str) -> Doc:
    """Las medianas de los cuatro; las de fuera, como m2025_03="1.9"."""
    meses = dict(zip(LISTA, (j, a, g, e), strict=True))
    meses |= {clave[1:].replace("_", "-"): valor for clave, valor in fuera.items()}
    return {**cita(), "comision": comision, "meses": meses}


K0 = costes("1.2", "1.3", "1.4", "1.0")
A_2_5 = costes("2.5", "2.5", "2.5", "2.5")
NO_CUBRE = ("no cubre",) * 4
SIN_VIA: Doc = {"sin_via": {"cita": CITA, "fuente": FUENTE}}
SIGUIO: Doc = {"salida": "sigue", "cita": CITA, "fuente": FUENTE}
PARO: Doc = {"salida": "para", "cita": CITA, "fuente": FUENTE}


def comprobado(mes: str, filas: int) -> Doc:
    ultimo = calendar.monthrange(int(mes[:4]), int(mes[5:]))[1]
    return {
        "estado": "comprobado",
        "declaracion_del_trader": del_trader(visto=False, tarde=False),
        "libro": {"ruta": f"C:/no-existe/{mes}.xlsx", "sha256": mes[-1] * 64},
        "pestana": PESTANA,
        "cabeceras": list(CABECERAS),
        "filas": filas,
        "filas_de_otro_mes": 0,
        "filas_sin_llenar": 0,
        "filas_sin_llenar_repetidas": 0,
        "grabado": {"primero": f"{mes}-01", "ultimo": f"{mes}-{ultimo}"},
        "dias_sin_velas": {"dataset": "inventado", "dias": []},
        "unidad_minima": "0.01",
        "precio_por_punto": "1",
        "horario": {"huso": MADRID, "tramos": [{"desde": "15:30", "hasta": "17:00"}]},
        "temporalidades": {"sesgo": "H4", "liquidez": "M15", "caja": "M1"},
    }


def caso(
    estados: str,
    datos: Datos | None = None,
    costes_reales: Doc | str | None = None,
    *,
    causa: str = "otra",
    pon: Mapping[str, Any] | None = None,
    **raiz: Any,
) -> Caso:
    """Los cuatro estados y las operaciones de cada V (sin decirlas, G50). Sin `costes_reales`, K0
    en la lectura y sin leer en el freno. `pon`: rutas como «meses.2024-07.filas» y su valor."""
    datos = todo(G50) if datos is None else datos
    meses: Doc = {}
    filas: dict[str, Ops] = {}
    for letra, estado in zip("JAGE", estados, strict=True):
        mes = MES[letra]
        if estado in "VZ":
            filas[mes] = datos[letra] if estado == "V" else ()
            meses[mes] = comprobado(mes, len(filas[mes]))
        elif estado == "C":
            meses[mes] = {
                "estado": "no válida",
                "que_falto": "zzz, 20123.45",
                "dias_operados": 9,
                "causas": [causa],
            }
        elif estado == "S":
            meses[mes] = {
                "estado": "saltado",
                "motivo": "ya operado o recorrido",
                "declaracion_del_trader": del_trader(visto=True, tarde=False),
            }
    doc: Doc = {
        "declarado_el": "2027-01-10",
        "rama": "trabajo/entrada-inventada",
        "operativa": {**cita(), "tarde": False},
        "meses": meses,
        "freno": "sin mirar",
        "caso_no_previsto_tarde": False,
        "apalancamiento": "1:20",
        "costes_reales": costes_reales,
    }
    doc = copy.deepcopy(doc | raiz)
    for ruta, valor in (pon or {}).items():
        *camino, clave = ruta.split(".")
        nodo = doc
        for paso in camino:
            nodo = nodo[paso]
        nodo[clave] = copy.deepcopy(valor)
    return Caso(estados, doc, filas)


# =========================================================================== el banco


@cache
def _sorteos(semilla: int, replicas: int, dias: int) -> list[tuple[int, ...]]:
    azar = random.Random(semilla)
    return [tuple(azar.randrange(dias) for _ in range(dias)) for _ in range(replicas)]


@cache
def _medias(
    sumas: tuple[int, ...], cuantas: tuple[int, ...], replicas: int, semilla: int, precision: int
) -> list[Decimal]:
    medias = []
    for sorteo in _sorteos(semilla, replicas, len(sumas)):
        n = sum(map(cuantas.__getitem__, sorteo))
        if n:
            medias.append(Decimal(sum(map(sumas.__getitem__, sorteo))) / n)
    return sorted(medias)


def remuestreo_con_memoria(
    posiciones: Sequence[PosicionCerrada],
    dias: Sequence[str],
    *,
    replicas: int,
    semilla: int,
    percentil: int,
) -> tuple[Decimal | None, int]:
    """El de `criterio_fidelidad`, con los sorteos guardados: con el suyo, 10.000 réplicas por caso
    tardarían minutos. Que da lo mismo lo dice `test_el_remuestreo_con_memoria_es_el_de_siempre`."""
    sitio = {dia: i for i, dia in enumerate(dias)}
    sumas, cuantas = [0] * len(dias), [0] * len(dias)
    for x in posiciones:
        assert x.riesgo == 1 and x.pnl_neto == int(x.pnl_neto)
        sumas[sitio[x.dia]] += int(x.pnl_neto)
        cuantas[sitio[x.dia]] += 1
    medias = _medias(tuple(sumas), tuple(cuantas), replicas, semilla, getcontext().prec)
    if not medias:
        return None, replicas
    return medias[percentil * (len(medias) - 1) // 100], replicas - len(medias)


def escribir_libro(ruta: Path, filas: Sequence[Sequence[str]]) -> None:
    """Un xlsx mínimo. Una celda vacía no se escribe."""

    def celda(ref: str, valor: str) -> str:
        return f'<c r="{ref}" t="inlineStr"><is><t>{valor}</t></is></c>'

    ns = "http://schemas.openxmlformats.org"
    xml = [f'<worksheet xmlns="{ns}/spreadsheetml/2006/main"><sheetData>']
    for n, fila in enumerate([CABECERAS, *filas], start=1):
        celdas = (celda(f"{'ABCDEFG'[i]}{n}", v) for i, v in enumerate(fila) if v)
        xml.append(f'<row r="{n}">{"".join(celdas)}</row>')
    xml.append("</sheetData></worksheet>")
    with zipfile.ZipFile(ruta, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr(
            "xl/workbook.xml",
            f'<workbook xmlns="{ns}/spreadsheetml/2006/main" '
            f'xmlns:r="{ns}/officeDocument/2006/relationships">'
            f'<sheets><sheet name="{PESTANA}" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        z.writestr("xl/worksheets/sheet1.xml", "".join(xml))


def fila_de(o: Op, huso: str = MADRID) -> list[str]:
    def reloj(x: datetime) -> str:
        return x.astimezone(ZoneInfo(huso)).strftime("%Y/%m/%d %H:%M:%S")

    return [
        reloj(o.inicio),
        "buy" if o.lado == 1 else "sell",
        str(o.entrada),
        "" if o.stop is None else str(o.stop),
        str(o.salida),
        reloj(o.fin),
        str(o.usd),
    ]


class Banco:
    """El guion, un repo temporal con los siete yaml y las dos maneras de lanzarlo."""

    def __init__(self, guion: ModuleType, raiz: Path) -> None:
        self.guion = guion
        self.raiz = raiz
        for rel in CRITERIO:
            (raiz / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(RAIZ / rel, raiz / rel)
        # de parametros.yaml, solo los dos que se leen, para no tardar
        bloques = re.split(r"(?m)^(?=  - nombre: )", (raiz / PARAMETROS).read_text("utf-8"))
        suyos = [
            b
            for b in bloques
            if b.startswith(
                ("  - nombre: huso_operativa\n", "  - nombre: firma_base_perdida_diaria\n")
            )
        ]
        assert len(suyos) == 2
        self.escribir(PARAMETROS, "parametros:\n" + "".join(suyos))
        self.escribir(FUENTE, f"# Inventada\n\n- «{CITA}»\n")
        self.crit = guion.cargar_el_criterio(raiz)
        guion.__dict__["cargar_el_criterio"] = lambda _raiz: self.crit

    def escribir(self, rel: str, texto: str) -> Path:
        ruta = self.raiz / rel
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto, encoding="utf-8", newline="\n")
        return ruta

    def _doc(self, c: Caso, modo: str) -> Doc:
        por_defecto = K0 if modo == "lectura" else "sin leer"
        return c.doc if c.doc["costes_reales"] else {**c.doc, "costes_reales": por_defecto}

    def nucleo(self, c: Caso, modo: str, crit: Any = None) -> Salida:
        """Sin libros ni disco, por los mismos pasos que `medir`."""
        crit = self.crit if crit is None else crit
        g = self.guion
        try:
            decl = g.interpretar(self._doc(c, modo), crit)
            negativa = g.no_toca(crit, decl, modo)
            if negativa is not None:
                return 3, [f"NO CALCULA [{negativa[0]}]: {negativa[1]}"]
            filas = {
                mes: [
                    g.Fila(
                        orden=n,
                        dia=o.inicio.astimezone(ZoneInfo(MADRID)).date().isoformat(),
                        inicio=o.inicio,
                        fin=o.fin,
                        direccion=o.lado,
                        entrada=o.entrada,
                        stop=o.stop,
                        salida=o.salida,
                        usd=o.usd,
                    )
                    for n, o in enumerate(suyas, start=1)
                ]
                for mes, suyas in c.filas.items()
            }
            g.comprobar_control(decl.comprobados(), filas, crit)
            codigo, lineas, con_sellos = g.resolver(crit, decl, filas, modo)
        except g.Parada as exc:
            return 2, [f"ERROR [{exc.ident}]: {exc.texto}"]
        assert con_sellos == (codigo == 0 and (modo == "freno" or lineas[0] == "## La medida"))
        return int(codigo), list(lineas)

    def medir(
        self,
        c: Caso,
        modo: str,
        *,
        crudas: Mapping[str, Sequence[Sequence[str]]] | None = None,
        huso: str = MADRID,
    ) -> Salida:
        """De punta a punta, con sus libros. `crudas`: filas de más de un mes, como texto."""
        doc = copy.deepcopy(self._doc(c, modo))
        libros: Doc = {}
        pares = []
        for mes, suyas in c.filas.items():
            filas = [fila_de(o, huso) for o in suyas]
            filas += [list(x) for x in (crudas or {}).get(mes, ())]
            ruta = self.raiz / "inventados" / f"libro_{mes}.xlsx"
            ruta.parent.mkdir(exist_ok=True)
            escribir_libro(ruta, filas)
            sha = sha256_de(ruta)
            libros[sha] = {
                "fichero": ruta.name,
                "lecturas": [{"formato": "AAAA/MM/DD HH:MM:SS", "huso": huso}],
                "medida": "inventada, para el test",
                "declarado_el": "2026-12-22",
                "fuente": ["ADR-0039"],
            }
            doc["meses"][mes] |= {
                "libro": {"ruta": ruta.as_posix(), "sha256": sha},
                "filas": len(filas),
            }
            pares.append(f"{mes}={ruta.as_posix()}")
        self.escribir("knowledge/corpus/libros.yaml", yaml.safe_dump({"libros": libros}))
        return self._medir(doc, pares, modo)

    def sin_libros(self, c: Caso, modo: str) -> Salida:
        """Lo mismo con libros que no existen: si se intentara abrir uno, saldría un 2."""
        doc = self._doc(c, modo)
        pares = [f"{mes}={doc['meses'][mes]['libro']['ruta']}" for mes in c.filas]
        return self._medir(doc, pares, modo)

    def _medir(self, doc: Doc, pares: Sequence[str], modo: str) -> Salida:
        texto = yaml.safe_dump(doc, allow_unicode=True, sort_keys=False)
        ruta = self.escribir("declaracion.yaml", texto)
        codigo, lineas = self.guion.medir(self.raiz, ruta, list(pares), modo)
        return int(codigo), list(lineas)


@pytest.fixture(scope="module")
def banco(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Banco]:
    nombre = "medir_premisa_nasdaq_matriz"
    spec = importlib.util.spec_from_file_location(nombre, COMANDO)
    assert spec is not None and spec.loader is not None
    guion = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = guion  # lo pide @dataclass al crear la clase
    try:
        spec.loader.exec_module(guion)
        guion.__dict__["remuestreo_por_dias"] = remuestreo_con_memoria
        yield Banco(guion, tmp_path_factory.mktemp("matriz") / "repo")
    finally:
        sys.modules.pop(nombre, None)
        _sorteos.cache_clear()
        _medias.cache_clear()


# =========================================================================== lo esperado


def para(n: int) -> Salida:
    return 0, [f"N {n}", "FRENO: para"]


def sigue(n: int) -> Salida:
    return 0, [f"N {n}", "FRENO: sigue", FRASE_DEL_SIGUE]


def los(estados: str, cuales: str) -> list[str]:
    return [mes for mes, x in zip(LISTA, estados, strict=True) if x in cuales]


def lineas_de_meses(estados: str, cola: str, causa: str = "otra") -> list[str]:
    caidos = [f"mes que no valió: {m}; causa: {causa}" + cola.format(m) for m in los(estados, "C")]
    saltados = [f"mes saltado: {m}; motivo: ya operado o recorrido" for m in los(estados, "S")]
    return [
        *(caidos or ["meses que no valieron: ninguno"]),
        *(saltados or ["meses saltados: ninguno"]),
    ]


CON_LOS_DIAS = "; días operados: 9; qué faltó, en la declaración, meses.{}.que_falto"


def antes(estados: str, n: int, causa: str = "otra") -> Salida:
    return 0, [
        f"N {n}",
        "meses comprobados: " + (", ".join(los(estados, "VZ")) or "ninguno"),
        *lineas_de_meses(estados, "", causa),
        f"toca pedir {los(estados, 'U')[0]}",
    ]


def insuficiente(estados: str, n: int) -> Salida:
    lineas = [f"N {n}", "LECTURA: insuficiente", *lineas_de_meses(estados, CON_LOS_DIAS)]
    if "U" in estados:
        lineas.append("meses que ya no se piden: " + ", ".join(los(estados, "U")))
    return 0, [x + ROTULO for x in lineas] if estados[3] in "VZ" else lineas


def seccion(lineas: Sequence[str], titulo: str) -> list[str]:
    resto = list(lineas[lineas.index(titulo) + 1 :])
    return resto[: next((i for i, x in enumerate(resto) if x.startswith("## ")), len(resto))]


def sin_rotulo(lineas: Sequence[str], estados: str) -> list[str]:
    """El rótulo va en toda línea que no es título si enero está comprobado, y si no, en ninguna."""
    if estados[3] not in "VZ":
        assert not any("EURUSD" in x for x in lineas)
        return list(lineas)
    assert all(x.endswith(ROTULO) != x.startswith("## ") for x in lineas)
    return [x.removesuffix(ROTULO) for x in lineas]


Cifras = tuple[str, str, str, str]  # esperanza, percentiles 5 y 95 («?» si no se fija), lectura


@dataclass(frozen=True)
class Informe:
    """Lo que tiene que decir un informe. `limites`: con 0,5 y con 0,25; None si no se mira."""

    n: int
    tal: Cifras
    menos: Cifras
    lectura: str
    limites: tuple[str, str] | None = None
    rebajas: tuple[str, ...] = ()
    avisos: tuple[str, ...] = ()
    costes: tuple[str, ...] | None = None


TITULOS = [
    "## La medida",
    "## Costes reales",
    "## R por riesgo",
    "## Límites de cuenta",
    "## Meses y avisos",
    "## Lectura",
    "## Sin lectura",
]


def comprobar_informe(salida: Salida, estados: str, x: Informe) -> list[str]:
    codigo, con_rotulo = salida
    assert codigo == 0, con_rotulo
    lineas = sin_rotulo(con_rotulo, estados)
    assert [y for y in lineas if y.startswith("## ")] == TITULOS
    assert lineas[1] == f"N {x.n}; meses: " + ", ".join(los(estados, "VZ"))

    *formas, ultima = seccion(lineas, "## R por riesgo")
    assert ultima == "la lectura usa los valores sin redondear"
    for linea, nombre, (e, bajo, alto, lectura) in zip(
        formas, ("tal_cual", "menos_spread"), (x.tal, x.menos), strict=True
    ):
        patron = (
            re.escape(f"{nombre}: esperanza {e}; percentil 5 {bajo}; percentil 95 {alto}")
            + r"; réplicas descartadas \d+"
            + re.escape(f"; lectura {lectura}")
        )
        assert re.fullmatch(patron.replace(r"\?", r"[+-]\d+\.\d{4}"), linea), (linea, patron)

    if x.limites is not None:
        con_05, con_025 = x.limites
        pie = [] if con_05 == CABE else [EL_MENOR if con_025 == CABE else NINGUNO]
        *limites, cuenta = seccion(lineas, "## Límites de cuenta")
        assert limites == [f"riesgo 0.5 %: {con_05}", f"riesgo 0.25 %: {con_025}", *pie]
        assert cuenta.startswith("operaciones que no entran en la cuenta (sin stop inicial o con D")
    if x.costes is not None:
        assert tuple(seccion(lineas, "## Costes reales")) == x.costes
    avisos = seccion(lineas, "## Meses y avisos")
    quedan = max(1, estados.count("C")) + max(1, estados.count("S"))
    assert tuple(avisos[quedan:]) == x.avisos

    juntas = x.tal[3] if x.tal[3] == x.menos[3] else POR_EL_SPREAD
    assert seccion(lineas, "## Lectura") == [
        *([NO_PUEDE] if estados.count("V") < 3 else []),
        f"las dos formas: {juntas}",
        *x.rebajas,
        f"LECTURA: {x.lectura}",
    ]
    return lineas


def comprobar_error(salida: Salida, ident: str, contiene: str = "") -> None:
    codigo, lineas = salida
    assert codigo == 2 and len(lineas) == 1, lineas
    assert lineas[0].startswith(f"ERROR [{ident}]: "), lineas
    assert contiene in lineas[0]


def comprobar_corte(salida: Salida, ident: str, contiene: str = "") -> None:
    codigo, lineas = salida
    assert codigo == 3 and len(lineas) == 1, lineas
    assert lineas[0].startswith(f"NO CALCULA [{ident}]: "), lineas
    assert contiene in lineas[0]


# Las cifras de los datos de siempre. Con D 30 en todas, menos el spread es tal cual menos 0,05,
# también en los percentiles.
G_TAL: Cifras = ("+0.6000", "+0.4800", "+0.7171", GANA)
G_MENOS: Cifras = ("+0.5500", "+0.4300", "+0.6671", GANA)
EL_C9 = Informe(200, G_TAL, G_MENOS, GANA, (CABE, CABE))
P_TAL: Cifras = ("-0.2000", "-0.3568", "-0.0466", NO_GANA)
P_MENOS: Cifras = ("-0.2500", "-0.4068", "-0.0966", NO_GANA)
EL_P50 = Informe(200, P_TAL, P_MENOS, NO_GANA, (E_LAS_DOS, CABE))
NC, NG = NO_CONCLUYENTE, NO_GANA
# Con dos meses que aportan.
P2_TAL: Cifras = ("-0.2000", "?", "?", NG)
P2_MENOS: Cifras = ("-0.2500", "?", "?", NG)
G2_TAL: Cifras = ("+0.6000", "?", "?", NC)
G2_MENOS: Cifras = ("+0.5500", "?", "?", NC)


# =========================================================================== C9, entero


def test_el_remuestreo_con_memoria_es_el_de_siempre() -> None:
    dias = [dia for mes in (J, A) for dia in mercado(mes)]
    datos = [*ops("J", Q, 52), *ops("A", Q, 48)]
    puestas = [
        PosicionCerrada(
            o.inicio.date().isoformat(),
            Decimal(o.salida - o.entrada),
            Decimal(1),
            False,
            "",
            Decimal(0),
            Decimal(0),
        )
        for o in datos
    ]
    for replicas, percentil in ((10000, 5), (300, 95)):
        kw = {"replicas": replicas, "semilla": 20261107, "percentil": percentil}
        assert remuestreo_con_memoria(puestas, dias, **kw) == remuestreo_por_dias(
            puestas, dias, **kw
        )


C9_ENTERO = [
    "## La medida",
    "N 200; meses: 2024-07, 2024-04, 2024-08, 2024-01",
    "fuera de la medida: sin stop inicial 0; D que no pasa del spread 0; "
    "filas de órdenes sin llenar 0; filas de otro mes 0",
    "control, fila a fila (signo de P tal cual frente al del resultado en USD): "
    "casan 200; no casan 0; sin signo 0",
    "2024-07: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "2024-04: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "2024-08: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "2024-01: precio por punto 1; unidad mínima 0.01; días declarados sin velas 0",
    "## Costes reales",
    "2024-07: spread mediano 1.2000; se resta además 0.0000",
    "2024-04: spread mediano 1.3000; se resta además 0.0000",
    "2024-08: spread mediano 1.4000; se resta además 0.0000",
    "2024-01: spread mediano 1.0000; se resta además 0.0000",
    "## R por riesgo",
    "tal_cual: esperanza +0.6000; percentil 5 +0.4800; percentil 95 +0.7171; "
    "réplicas descartadas 0; lectura gana",
    "menos_spread: esperanza +0.5500; percentil 5 +0.4300; percentil 95 +0.6671; "
    "réplicas descartadas 0; lectura gana",
    "la lectura usa los valores sin redondear",
    "## Límites de cuenta",
    "riesgo 0.5 %: cabe",
    "riesgo 0.25 %: cabe",
    "operaciones que no entran en la cuenta (sin stop inicial o con D que no pasa del spread): 0",
    "## Meses y avisos",
    "meses que no valieron: ninguno",
    "meses saltados: ninguno",
    "## Lectura",
    "las dos formas: gana",
    "LECTURA: gana",
    "## Sin lectura",
    "D en puntos del índice: cuartil inferior 30.0000; mediana 30.0000; cuartil superior 30.0000",
    "no cabrían por margen con apalancamiento 1:20: 0",
    "tal_cual: deslizamiento por operación hasta la esperanza mínima, en puntos del índice: "
    "+15.0000",
    "menos_spread: deslizamiento por operación hasta la esperanza mínima, en puntos del índice: "
    "+13.5000",
    "fuera del horario declarado de 2024-07: 0",
    "tal_cual con lote fijo: esperanza +0.6000; percentil 5 +0.4800; percentil 95 +0.7171; "
    "réplicas descartadas 0; sin lectura",
    "menos_spread con lote fijo: esperanza +0.5500; percentil 5 +0.4300; percentil 95 +0.6671; "
    "réplicas descartadas 0; sin lectura",
]


def test_c9_y1_entero_y_de_punta_a_punta(banco: Banco) -> None:
    """Cada línea a mano, y por los dos caminos: con libros y sin ellos."""
    esperado = [x if x.startswith("## ") else x + ROTULO for x in C9_ENTERO]
    assert banco.nucleo(caso("VVVV"), "lectura") == (0, esperado)
    codigo, lineas = banco.medir(caso("VVVV"), "lectura")
    assert (codigo, lineas[:-8]) == (0, esperado)
    nombres = [Path(rel).name for rel in CRITERIO]
    for linea, nombre in zip(lineas[-8:], ["la declaración", *nombres], strict=True):
        assert re.fullmatch(rf"sha256 de {re.escape(nombre)}: [0-9a-f]{{64}}", linea), linea


# =========================================================================== sin informe


def _pocos(letra: str, dias: int, patron: str = "L", n: int = 50) -> Ops:
    return ops(letra, patron, n, dias=(0, dias))


def _veinticinco(e: int = 25) -> Datos:
    return {x: ops(x, G50, n) for x, n in zip("JAGE", (25, 25, 25, e), strict=True)}


def _uno_sin_stop() -> Datos:
    datos = _veinticinco()
    return {**datos, "J": (sin_stop(datos["J"][0]), *datos["J"][1:])}


def _cinco_dias_y_uno_sin_stop() -> Datos:
    """Cinco días de operaciones medidas, y otro con una sola fila, sin stop inicial."""
    datos = {
        "J": _pocos("J", 2, G50, 40),
        **{x: _pocos(x, 1, G50, 40) for x in "AGE"},
    }
    return con_mas("J", sin_stop(op(FIN_J, "15:30")), datos=datos)


DEL_5 = costes("1.2", "1.3", "1.4", "1.0", comision="5")

SOLO_N: list[Any] = [
    pytest.param(lambda: caso("VUUU"), antes("VUUU", 50), id="C1"),
    pytest.param(lambda: caso("VVUU"), antes("VVUU", 100), id="C2"),
    pytest.param(lambda: caso("CCUU"), insuficiente("CCUU", 0), id="C15"),
    pytest.param(lambda: caso("VVVV", _veinticinco(24)), insuficiente("VVVV", 99), id="C18-E4-Y2"),
    pytest.param(lambda: caso("VVVU"), antes("VVVU", 150), id="R11"),
    pytest.param(
        lambda: caso("VVCS", {"J": ops("J", P50), "A": ops("A", P50, 49)}),
        insuficiente("VVCS", 99),
        id="N3",
    ),
    pytest.param(lambda: caso("VVVU", todo(G50, 20)), antes("VVVU", 60), id="N4"),
    pytest.param(lambda: caso("VVVV", _uno_sin_stop()), insuficiente("VVVV", 99), id="N5"),
    pytest.param(
        lambda: caso("VVVC", {x: _pocos(x, k, G50) for x, k in zip("JAG", (2, 2, 1), strict=True)}),
        insuficiente("VVVC", 150),
        id="P2",
    ),
    pytest.param(
        lambda: caso("VVCS", {"J": _pocos("J", 3, P50), "A": _pocos("A", 2, P50)}),
        insuficiente("VVCS", 100),
        id="P4",
    ),
    pytest.param(
        lambda: caso("VVUU", {"J": _pocos("J", 3), "A": _pocos("A", 2)}),
        antes("VVUU", 100),
        id="P5",
    ),
    pytest.param(
        lambda: caso("VVVV", _cinco_dias_y_uno_sin_stop()), insuficiente("VVVV", 160), id="P6"
    ),
    pytest.param(lambda: caso("VZZZ"), insuficiente("VZZZ", 50), id="Z5-N50"),
    pytest.param(lambda: caso("ZZZZ"), insuficiente("ZZZZ", 0), id="Z5-N0"),
    pytest.param(lambda: caso("VZZU"), antes("VZZU", 50), id="E1-VZZU"),
    pytest.param(
        lambda: caso("VVVV", _veinticinco(24), "sin leer"), insuficiente("VVVV", 99), id="K1-C18"
    ),
    pytest.param(lambda: caso("CCUU", None, "sin leer"), insuficiente("CCUU", 0), id="K1-C15"),
    pytest.param(lambda: caso("VCCC", None, "sin leer"), insuficiente("VCCC", 50), id="K1-VCCC"),
    pytest.param(
        lambda: caso(
            "VVVC",
            {x: _pocos(x, k, G50) for x, k in zip("JAG", (2, 2, 1), strict=True)},
            "sin leer",
        ),
        insuficiente("VVVC", 150),
        id="K1-P2",
    ),
    pytest.param(lambda: caso("VVUU", None, "sin leer"), antes("VVUU", 100), id="K2"),
    pytest.param(lambda: caso("VUUU", None, DEL_5), antes("VUUU", 50), id="K14-antes"),
    pytest.param(lambda: caso("CCUU", None, DEL_5), insuficiente("CCUU", 0), id="K14-C15"),
    pytest.param(
        lambda: caso("VVVV", _veinticinco(24), DEL_5), insuficiente("VVVV", 99), id="K14-C18"
    ),
    pytest.param(lambda: caso("UUSS"), insuficiente("UUSS", 0), id="T16-UUSS"),
    pytest.param(lambda: caso("USUS"), insuficiente("USUS", 0), id="T16-USUS"),
    pytest.param(lambda: caso("USSU"), insuficiente("USSU", 0), id="T16-USSU"),
    pytest.param(
        lambda: caso("CCVV", {"G": ops("G", G50, 50), "E": ops("E", G50, 49)}),
        insuficiente("CCVV", 99),
        id="Y2-CCVV",
    ),
    pytest.param(lambda: caso("CCSZ"), insuficiente("CCSZ", 0), id="Y2-CCSZ"),
    pytest.param(lambda: caso("VCCS"), insuficiente("VCCS", 50), id="Y3-VCCS"),
]


@pytest.mark.parametrize(("de", "esperado"), SOLO_N)
def test_la_lectura_que_solo_da_n(banco: Banco, de: Callable[[], Caso], esperado: Salida) -> None:
    """Antes de leer, o insuficiente: la salida entera, sin ninguna otra línea (también L12)."""
    assert banco.nucleo(de(), "lectura") == esperado


def test_c1_c15_escritas_del_todo_a_mano(banco: Banco) -> None:
    """Las dos salidas cortas, sin ningún ayudante y de punta a punta."""
    assert banco.medir(caso("VUUU"), "lectura") == (
        0,
        [
            "N 50",
            "meses comprobados: 2024-07",
            "meses que no valieron: ninguno",
            "meses saltados: ninguno",
            "toca pedir 2024-04",
        ],
    )
    assert banco.medir(caso("SCUU", causa="pasar de fuera_maximo"), "lectura") == (
        0,
        [
            "N 0",
            "LECTURA: insuficiente",
            "mes que no valió: 2024-04; causa: pasar de fuera_maximo; días operados: 9; "
            "qué faltó, en la declaración, meses.2024-04.que_falto",
            "mes saltado: 2024-07; motivo: ya operado o recorrido",
            "meses que ya no se piden: 2024-08, 2024-01",
        ],
    )


# =========================================================================== el freno


def _pierde_seis() -> Datos:
    """D de 30, +14,38 las que ganan y -6 las que pierden."""
    return {
        x: tuple(
            replace(o, salida=o.entrada - 6, usd=Decimal("-100")) if o.usd < 0 else o
            for o in ops(x, G50, gana="14.38")
        )
        for x in "JA"
    }


def _j_y_g_en_cinco_dias() -> Caso:
    """100 perdedoras en 5 días y 35 días de mercado: julio, grabado del 15 al 31."""
    datos = {"J": ops("J", "L", 50, dias=(10, 13)), "G": _pocos("G", 2)}
    grabado = {"primero": "2024-07-15", "ultimo": FIN_J}
    return caso("VZVU", datos, pon={f"meses.{J}.grabado": grabado})


Q_CON_COSTES = costes("2.5", "2.5", "1.0", "1.0")
VISTO_TARDE = del_trader(visto=True, tarde=True)

FRENO: list[Any] = [
    pytest.param(lambda: caso("VVUU", todo(P50)), para(100), id="C3-F6"),
    pytest.param(lambda: caso("VVUU", los_q()), sigue(100), id="C4-F4"),
    pytest.param(lambda: caso("VVUU"), sigue(100), id="C5-F1"),
    pytest.param(
        lambda: caso("VVUU", {"J": ops("J", "L"), "A": ops("A", "L", 49)}), sigue(99), id="C6-N2"
    ),
    pytest.param(lambda: caso("VVUU", todo("L")), para(100), id="N2-justo"),
    pytest.param(lambda: caso("CVVU", todo(P50)), para(100), id="C7"),
    pytest.param(lambda: caso("VVVU", todo(P50)), (3, [TARDE]), id="C8-R5"),
    pytest.param(lambda: caso("VVCU", todo(P50)), (3, [TARDE]), id="R5-VVCU"),
    pytest.param(lambda: caso("VVSU", todo(P50)), para(100), id="C26-para"),
    pytest.param(lambda: caso("VVSU"), sigue(100), id="C26-sigue"),
    pytest.param(lambda: caso("VZUU"), (3, [SIN_DOS_QUE_APORTEN]), id="R4"),
    pytest.param(lambda: caso("VZVU", todo(P50)), para(100), id="R7-Z2"),
    pytest.param(lambda: caso("ZVVU", todo(P50)), para(100), id="Z2-ZVVU"),
    pytest.param(lambda: caso("VVZU", todo(P50)), (3, [TARDE]), id="Z2-VVZU"),
    pytest.param(lambda: caso("VCVU", todo(P50)), para(100), id="R8-C"),
    pytest.param(lambda: caso("VSVU", todo(P50)), para(100), id="R8-S"),
    pytest.param(lambda: caso("VVUS", todo(P50)), para(100), id="R9"),
    pytest.param(lambda: caso("VVUU", todo("W", gana="2.97")), para(100), id="R14"),
    # el percentil 95 queda por debajo de 0,10 con los días de abril delante, y no con los
    # de julio delante
    pytest.param(lambda: caso("VVUU", _pierde_seis()), para(100), id="orden"),
    pytest.param(lambda: caso("VVUU", los_t3()), sigue(100), id="R15-F3"),
    pytest.param(lambda: caso("VVUU", los_q(), Q_CON_COSTES), para(100), id="R16-K10a"),
    pytest.param(lambda: caso("VVUU", los_q(), "sin leer"), sigue(100), id="R17-K10b"),
    pytest.param(lambda: caso("VVUU", los_q(), SIN_VIA), sigue(100), id="R17-sin-via"),
    pytest.param(
        lambda: caso("VVUU", los_q(), costes("no cubre", "no cubre", "2.5", "1.0")),
        para(100),
        id="R18",
    ),
    pytest.param(lambda: caso("VVUU", los_q(), costes(*NO_CUBRE)), sigue(100), id="R19"),
    pytest.param(_j_y_g_en_cinco_dias, para(100), id="R23"),
    pytest.param(
        lambda: caso("VVUU", {"J": _pocos("J", 3), "A": _pocos("A", 2)}), sigue(100), id="P1-cinco"
    ),
    pytest.param(
        lambda: caso("VVUU", {"J": _pocos("J", 3), "A": _pocos("A", 3)}), para(100), id="P1-seis"
    ),
    pytest.param(lambda: caso("VVUU", los_c25()), sigue(80), id="F2"),
    pytest.param(
        lambda: caso("VVUU", todo("L" * 29 + "W" * 11, 40, dias=(0, 20))), sigue(80), id="F5"
    ),
    pytest.param(
        lambda: caso("VVUU", todo(P50), pon={f"meses.{J}.declaracion_del_trader": VISTO_TARDE}),
        para(100),
        id="T4-para",
    ),
    pytest.param(
        lambda: caso("VVUU", pon={f"meses.{J}.declaracion_del_trader": VISTO_TARDE}),
        sigue(100),
        id="T4-sigue",
    ),
    pytest.param(
        lambda: caso("VVUU", todo(P50), caso_no_previsto_tarde="zzz"), para(100), id="T12-para"
    ),
    pytest.param(lambda: caso("VVUU", caso_no_previsto_tarde="zzz"), sigue(100), id="T12-sigue"),
]


@pytest.mark.parametrize(("de", "esperado"), FRENO)
def test_el_freno(banco: Banco, de: Callable[[], Caso], esperado: Salida) -> None:
    """La salida entera: ni una línea más, ni aviso, ni causa (R20, L12)."""
    assert banco.nucleo(de(), "freno") == esperado


def test_r21_un_mes_que_pasa_de_fuera_maximo_corta_el_freno(banco: Banco) -> None:
    abril = ops("A", P50)
    datos = {"J": ops("J", P50), "A": (*map(sin_stop, abril[:3]), *abril[3:])}
    salida = banco.nucleo(caso("VVUU", datos), "freno")
    comprobar_corte(salida, "fuera-maximo", "2024-04")
    assert "FRENO" not in salida[1][0] and "sigue" not in salida[1][0]


def test_r22_el_control_para_el_freno_sin_ninguna_cifra(banco: Banco) -> None:
    datos = {"J": ops("J", P50), "A": al_reves(ops("A", P50), 4)}
    salida = banco.medir(caso("VVUU", datos), "freno")
    comprobar_error(salida, "libro/control", "2024-04")
    assert re.findall(r"\d+", salida[1][0].replace("2024-04", "")) == []


def test_k13_una_comision_no_deja_mirar_el_freno(banco: Banco) -> None:
    comprobar_corte(banco.sin_libros(caso("VVUU", todo(P50), DEL_5), "freno"), "comision")


# =========================================================================== sin abrir libros

SIN_ABRIR: list[Any] = [
    *(
        pytest.param(estados, {"freno": PARO}, modo, TERMINADA, id=f"C24-T13-{estados}-{modo}")
        for estados in ("VVVU", "VVUU", "VVVV", "VVCC")
        for modo in ("lectura", "freno")
    ),
    *(
        pytest.param(estados, {}, "freno", FALTAN_DOS, id=f"C27-{estados}")
        for estados in ("VVCC", "VVCS", "VVSC", "VVSS")
    ),
    pytest.param("VVUU", {"freno": SIGUIO}, "freno", YA_MIRADO, id="R12"),
    # que ya se miró va antes que los demás motivos
    pytest.param("VVCC", {"freno": SIGUIO}, "freno", YA_MIRADO, id="R12-VVCC"),
    pytest.param("VVVV", {"freno": SIGUIO}, "freno", YA_MIRADO, id="R12-VVVV"),
    pytest.param("CCUU", {}, "freno", FALTAN_DOS, id="R1"),
    pytest.param("VVVV", {}, "freno", LOS_CUATRO, id="R2"),
    pytest.param("VCUU", {}, "freno", SIN_DOS, id="R3"),
]


@pytest.mark.parametrize(("estados", "raiz", "modo", "linea"), SIN_ABRIR)
def test_lo_que_se_sabe_sin_abrir_ningun_libro(
    banco: Banco, estados: str, raiz: Doc, modo: str, linea: str
) -> None:
    assert banco.sin_libros(caso(estados, **raiz), modo) == (3, [linea])


def test_un_libro_que_no_existe_es_un_error_si_se_llega_a_abrir(banco: Banco) -> None:
    """Lo que da valor al test de arriba."""
    comprobar_error(banco.sin_libros(caso("VVUU"), "freno"), "libro/lector", "2024-07")


MALAS: list[Any] = [
    pytest.param(
        "VVVV",
        {f"meses.{A}.declaracion_del_trader": del_trader(visto=True, tarde=False)},
        "declaracion/trader",
        id="T5",
    ),
    pytest.param(
        "VSVV",
        {f"meses.{A}.declaracion_del_trader": VISTO_TARDE},
        "declaracion/trader",
        id="T6-tarde",
    ),
    pytest.param(
        "VSVV",
        {f"meses.{A}.declaracion_del_trader": del_trader(visto=False, tarde=False)},
        "declaracion/trader",
        id="T6-sin-reconocerlo",
    ),
    pytest.param(
        "VVVV", {f"meses.{G}.temporalidades.caja": "M5"}, "declaracion/temporalidades", id="T17"
    ),
    pytest.param("VCUU", {"freno": SIGUIO}, "declaracion/freno", id="freno-sin-dos"),
]


@pytest.mark.parametrize("modo", ["lectura", "freno"])
@pytest.mark.parametrize(("estados", "pon", "ident"), MALAS)
def test_una_declaracion_que_no_puede_ser(
    banco: Banco, estados: str, pon: Doc, ident: str, modo: str
) -> None:
    comprobar_error(banco.sin_libros(caso(estados, pon=pon), modo), ident)


# =========================================================================== los informes


def _limpio() -> Datos:
    """Los de siempre, con julio en sus 20 primeros días: el 30 y el 31 quedan libres."""
    return {**todo(G50), "J": ops("J", G50, dias=(0, 20))}


def _de_la_l2() -> Datos:
    julio = ops("J", "L" * 11 + "W", 12, dias=(0, 3)) + ops("J", "LW", 38, dias=(3, 22))
    return {**todo(G50), "J": julio}


def _las_seis_abiertas() -> Ops:
    return tuple(
        op(FIN_J, "17:00", f"17:{10 + i}", p="90", entrada=str(20000 + i)) for i in range(6)
    )


def _la_que_pasa_la_noche() -> Datos:
    otra = op("2024-07-30", "17:00", f"{FIN_J} 11:00", p="90")
    return con_mas("J", *seguidas("2024-07-30", ["-30"] * 5, hora="15:30"), otra, datos=_limpio())


def _la_que_abre_a_las_doce() -> Datos:
    otra = op(FIN_J, "00:00", "01:00", p="90")
    return con_mas("J", *seguidas("2024-07-30", ["-30"] * 5), otra, datos=_limpio())


PIERDE_2_2 = op(FIN_J, "18:00", "18:30", p="-66")
GANA_A_LA_VEZ = op(FIN_J, "18:00", "18:30", p="90", entrada="20001")


def _el_empate(*las_dos: Op) -> Datos:
    return con_mas("J", *seguidas(FIN_J, ["-30"] * 3), *las_dos)


def _la_que_abre_al_cerrar_otra() -> Datos:
    quinta = op(FIN_J, "18:00", "18:10", p="90")
    sexta = op(FIN_J, "18:10", "18:20", p="90")
    return con_mas("J", *seguidas(FIN_J, ["-30"] * 4), quinta, sexta)


def _menos_cuatro_por_ciento() -> Datos:
    """-8 R en julio y -8 R en abril (-10,6 menos el spread); ninguno baja de -12 por sí solo."""
    patron = "LLLW" * 11 + "L" * 8
    return {**todo(G50), "J": ops("J", patron, 52), "A": ops("A", patron, 52)}


def _cinco_de_d5(cuantas: int, letra: str = "J") -> Datos:
    """Las perdedoras, solas en el último día de mercado de su mes."""
    malas = seguidas(mercado(MES[letra])[-1], ["-5"] * cuantas, d="5")
    return con_mas(letra, *malas, datos={**todo(G50), letra: ops(letra, G50, dias=(0, 21))})


def _de_la_d9() -> Datos:
    """La base de 378, con una ganadora de 398 y, en julio, dos filas de la misma apuesta."""
    datos = en_usd("378")
    julio = list(datos["J"])
    julio[2] = replace(julio[2], usd=Decimal(398))
    assert datos["J"][2].usd == 378
    return {
        **datos,
        "J": (
            *julio,
            op(FIN_J, "18:00", p="30", usd="300"),
            op(FIN_J, "18:00", "18:30", p="-30", usd="-300"),
        ),
    }


def _de_uno_y_medio(usd: str) -> Datos:
    return con_mas("J", op(FIN_J, "18:00", p="1.5", usd=usd), datos=en_usd("379"))


def _lineas_de_costes(*pares: tuple[str, str], sin_cubrir: str = "") -> tuple[str, ...]:
    """Por mes, su mediana y lo que se resta además."""
    peor = ", el mayor de los que hay, porque el historial no lo cubre"
    return tuple(
        f"{mes}: spread mediano {v}{peor if mes in sin_cubrir else ''}; se resta además {resta}"
        for mes, (v, resta) in zip(LISTA, pares, strict=True)
    )


def _tarde(letra: str, *, visto: bool) -> Doc:
    return {f"meses.{MES[letra]}.declaracion_del_trader": del_trader(visto=visto, tarde=True)}


M_MEDIDA_1: Cifras = ("+0.2000", "+0.0570", "+0.3333", GANA)
M_MENOS_1: Cifras = ("+0.1500", "+0.0070", "+0.2833", GANA)
Q_TAL: Cifras = ("+0.0000", "-0.1515", "+0.1483", NC)
Q_MENOS: Cifras = ("-0.0500", "-0.2015", "+0.0983", NG)
T_TAL: Cifras = ("+0.1000", "+0.1000", "+0.1000", GANA)
T_MENOS: Cifras = ("+0.0500", "+0.0500", "+0.0500", NG)
C25_TAL: Cifras = ("+0.4000", "+0.2129", "+0.5849", GANA)
C25_MENOS: Cifras = ("+0.1000", "-0.0871", "+0.2849", NC)
CON_205_TAL: Cifras = ("+0.5610", "?", "?", GANA)  # (120 - 5) / 205
CON_205_MENOS: Cifras = ("+0.5049", "?", "?", GANA)  # (110 - 5 x 1,3) / 205


def _g(e: str) -> Cifras:
    return (e, "?", "?", GANA)


def _con(x: Informe, **cambios: Any) -> Informe:
    return replace(x, **cambios)


INFORMES: list[Any] = [
    # ---------------------------------------------------------------- los del anexo C
    pytest.param(
        lambda: caso("VVVV", _cinco_de_d5(5)),
        Informe(205, CON_205_TAL, CON_205_MENOS, GANA, (D_MENOS, CABE)),
        id="C10",
    ),
    pytest.param(
        lambda: caso("VVVV", _cinco_de_d5(12)),
        # (120 - 12) / 212 y (110 - 12 x 1,3) / 212
        Informe(212, _g("+0.5094"), _g("+0.4453"), GANA, (D_LAS_DOS, D_LAS_DOS)),
        id="C11",
    ),
    pytest.param(
        lambda: caso("VVCV"),
        Informe(
            150,
            ("+0.6000", "+0.4591", "+0.7368", GANA),
            ("+0.5500", "+0.4091", "+0.6868", GANA),
            GANA,
            (CABE, CABE),
        ),
        id="C12",
    ),
    pytest.param(
        lambda: caso("VVCS"),
        Informe(100, G2_TAL, G2_MENOS, NC, (CABE, CABE)),
        id="C13-L11",
    ),
    pytest.param(
        lambda: caso("VVCS", todo(P50)),
        Informe(100, P2_TAL, P2_MENOS, NG),
        id="C14",
    ),
    pytest.param(
        lambda: caso("VVVZ"),
        Informe(
            150,
            ("+0.6000", "+0.4611", "+0.7349", GANA),
            ("+0.5500", "+0.4111", "+0.6849", GANA),
            GANA,
        ),
        id="C16-Z1",
    ),
    *(
        pytest.param(
            lambda estados=estados: caso(estados),
            Informe(150, _g("+0.6000"), _g("+0.5500"), GANA),
            id=f"Z1-{estados}",
        )
        for estados in ("ZVVV", "VZVV", "VVZV")
    ),
    pytest.param(
        lambda: caso("VVZZ"),
        Informe(100, G2_TAL, G2_MENOS, NC),
        id="C17-gana",
    ),
    pytest.param(
        lambda: caso("VVZZ", todo(P50)),
        Informe(100, P2_TAL, P2_MENOS, NG),
        id="C17-no-gana",
    ),
    pytest.param(
        lambda: caso("VVZZ", los_q()),
        Informe(100, ("+0.0000", "?", "?", NC), ("-0.0500", "?", "?", NG), NC),
        id="C17-spread",
    ),
    pytest.param(
        lambda: caso("VVVV", None, SIN_VIA),
        _con(EL_C9, lectura=PROVISIONAL, costes=("sin vía para leerlos",)),
        id="C20-K10d",
    ),
    pytest.param(
        lambda: caso("VVVV", todo(M50), SIN_VIA),
        Informe(200, M_MEDIDA_1, M_MENOS_1, PROVISIONAL),
        id="C21-a",
    ),
    pytest.param(
        lambda: caso("VVVV", todo(M50), A_2_5),
        Informe(200, ("+0.1667", "+0.0237", "?", GANA), ("+0.1167", "-0.0263", "?", NC), NC),
        id="C21-b-K10c",
    ),
    pytest.param(
        lambda: caso("VVVV", None, A_2_5),
        Informe(
            200,
            _g("+0.5667"),
            _g("+0.5167"),
            GANA,
            costes=_lineas_de_costes(*[("2.5000", "1.0000")] * 4),
        ),
        id="C22",
    ),
    pytest.param(
        lambda: caso("VVVV", los_c25()), Informe(160, C25_TAL, C25_MENOS, NC), id="C25-F2"
    ),
    # ---------------------------------------------------------------- freno, N y días
    pytest.param(lambda: caso("VVVV", todo(P50)), EL_P50, id="R10-F6-L3"),
    pytest.param(
        lambda: caso("VVVV", _veinticinco()),
        Informe(100, ("+0.6000", "+0.2929", "?", GANA), ("+0.5500", "+0.2429", "?", GANA), GANA),
        id="N1",
    ),
    pytest.param(
        lambda: caso("VVVC", {x: _pocos(x, 2, G50) for x in "JAG"}),
        Informe(150, _g("+0.6000"), _g("+0.5500"), GANA),
        id="P3",
    ),
    *(
        pytest.param(
            lambda estados=estados: caso(estados),
            Informe(100, G2_TAL, G2_MENOS, NC),
            id=f"Z3-{estados}",
        )
        for estados in ("VZCV", "VZSV")
    ),
    pytest.param(
        lambda: caso("VZZV", todo(P50)),
        Informe(100, P2_TAL, P2_MENOS, NG),
        id="Z4",
    ),
    pytest.param(
        lambda: caso("VVVZ", pon=_tarde("E", visto=True)),
        Informe(
            150,
            _g("+0.6000"),
            _g("+0.5500"),
            NC,
            rebajas=(REBAJA_VISTO + E,),
            avisos=(E + AVISO_VISTO,),
        ),
        id="Z8",
    ),
    # ---------------------------------------------------------------- los costes
    pytest.param(lambda: caso("VVVV", todo(P50), SIN_VIA), EL_P50, id="K4-no-gana"),
    pytest.param(
        lambda: caso("VVVV", los_q(), SIN_VIA), Informe(200, Q_TAL, Q_MENOS, NC), id="K4-spread"
    ),
    pytest.param(
        lambda: caso("VVVV", None, costes(*NO_CUBRE)),
        _con(EL_C9, lectura=PROVISIONAL, costes=("leídos, ningún mes cubierto",)),
        id="K5",
    ),
    pytest.param(
        lambda: caso("VVVV", None, costes("1.2", "no cubre", "2.0", "1.0")),
        Informe(
            200,
            _g("+0.5917"),  # 0,6 - (100 de 200) x 0,5 / 30
            _g("+0.5417"),
            GANA,
            costes=_lineas_de_costes(
                ("1.2000", "0.0000"),
                ("2.0000", "0.5000"),
                ("2.0000", "0.5000"),
                ("1.0000", "0.0000"),
                sin_cubrir=A,
            ),
        ),
        id="K6",
    ),
    pytest.param(
        lambda: caso("VVVV", None, costes(*NO_CUBRE, m2025_03="1.9")),
        Informe(
            200,
            _g("+0.5867"),  # 0,6 - 0,4 / 30
            _g("+0.5367"),
            GANA,
            costes=_lineas_de_costes(*[("1.9000", "0.4000")] * 4, sin_cubrir=" ".join(LISTA)),
        ),
        id="K7",
    ),
    pytest.param(
        lambda: caso("VVCV", None, costes("1.0", "1.0", "2.5", "no cubre")),
        Informe(
            150,
            _g("+0.5889"),  # 0,6 - (50 de 150) x 1 / 30
            _g("+0.5389"),
            GANA,
            costes=(
                "2024-07: spread mediano 1.0000; se resta además 0.0000",
                "2024-04: spread mediano 1.0000; se resta además 0.0000",
                "2024-01: spread mediano 2.5000, el mayor de los que hay, porque el historial no "
                "lo cubre; se resta además 1.0000",
            ),
        ),
        id="K8",
    ),
    pytest.param(
        lambda: caso("VVVV", None, costes("1.5", "1.6", "1.5", "1.6")),
        Informe(
            200,
            _g("+0.5983"),  # 0,6 - (100 de 200) x 0,1 / 30
            _g("+0.5483"),
            GANA,
            costes=_lineas_de_costes(*[("1.5000", "0.0000"), ("1.6000", "0.1000")] * 2),
        ),
        id="K9",
    ),
    pytest.param(
        lambda: caso("VVVV", los_q(), A_2_5, freno=SIGUIO),
        Informe(200, ("-0.0333", "?", "?", NG), ("-0.0833", "?", "?", NG), NG),
        id="K11-K10b",
    ),
    # ---------------------------------------------------------------- lo tardío
    *(
        pytest.param(
            lambda: caso("VVVV", pon=_tarde("A", visto=True)),
            _con(EL_C9, lectura=NC, rebajas=(REBAJA_VISTO + A,), avisos=(A + AVISO_VISTO,)),
            id=fila,
        )
        for fila in ("T1", "T19")
    ),
    pytest.param(
        lambda: caso("VVVV", pon=_tarde("A", visto=False)),
        _con(EL_C9, avisos=(A + AVISO_TARDE,)),
        id="T2",
    ),
    pytest.param(
        lambda: caso("VVVV", todo(P50), pon=_tarde("A", visto=True)),
        _con(EL_P50, avisos=(A + AVISO_VISTO,)),
        id="T3b",
    ),
    pytest.param(
        lambda: caso("VVVV", caso_no_previsto_tarde="zzz"),
        _con(EL_C9, lectura=NC, rebajas=(REBAJA_CASO,), avisos=(AVISO_CASO,)),
        id="T7",
    ),
    pytest.param(
        lambda: caso("VVVV", freno=SIGUIO, caso_no_previsto_tarde="zzz"),
        _con(EL_C9, lectura=NC, rebajas=(REBAJA_CASO,), avisos=(AVISO_CASO,)),
        id="T10-T21-no-sale-igual",
    ),
    pytest.param(
        lambda: caso("VVVV", todo(P50), caso_no_previsto_tarde="zzz"),
        _con(EL_P50, avisos=(AVISO_CASO,)),
        id="T8-no-gana",
    ),
    pytest.param(
        lambda: caso("VVVV", los_q(), caso_no_previsto_tarde="zzz"),
        Informe(200, Q_TAL, Q_MENOS, NC, avisos=(AVISO_CASO,)),
        id="T8-spread",
    ),
    pytest.param(
        lambda: caso("VVVV", None, SIN_VIA, pon=_tarde("A", visto=True)),
        _con(EL_C9, lectura=NC, rebajas=(REBAJA_VISTO + A,), avisos=(A + AVISO_VISTO,)),
        id="T14",
    ),
    pytest.param(
        lambda: caso("VVVV", pon={"operativa.tarde": True}),
        _con(EL_C9, avisos=(AVISO_OPERATIVA,)),
        id="T15",
    ),
    pytest.param(
        lambda: caso("CVVV", pon={f"meses.{m}.temporalidades.caja": "M5" for m in (A, G, E)}),
        Informe(150, _g("+0.6000"), _g("+0.5500"), GANA),
        id="T18",
    ),
    pytest.param(
        lambda: caso(
            "VVVV", en_usd("378"), pon=_tarde("A", visto=True), caso_no_previsto_tarde="zzz"
        ),
        _con(
            EL_C9,
            lectura=NC,
            rebajas=(REBAJA_VISTO + A, REBAJA_CASO, REBAJA_USD),
            avisos=(A + AVISO_VISTO, AVISO_CASO),
        ),
        id="T20",
    ),
    # ---------------------------------------------------------------- las formas
    pytest.param(lambda: caso("VVVV", los_t3()), Informe(200, T_TAL, T_MENOS, NC), id="F3"),
    pytest.param(lambda: caso("VVVV", los_q()), Informe(200, Q_TAL, Q_MENOS, NC), id="F4"),
    pytest.param(
        lambda: caso("VVVV", todo("L" * 29 + "W" * 11, 40, dias=(0, 20))),
        Informe(
            160,
            ("+0.1000", "-0.2099", "+0.4250", NC),
            ("+0.0500", "-0.2599", "+0.3750", NC),
            NC,
        ),
        id="F5",
    ),
    pytest.param(
        lambda: caso("VVCS", los_t3()), Informe(100, (*T_TAL[:3], NC), T_MENOS, NC), id="F7"
    ),
    pytest.param(
        lambda: caso(
            "VVVV",
            {"J": ops("J", G50), "A": ops("A", P50), "G": ops("G", G50, 30), "E": ops("E", Q, 40)},
        ),
        Informe(
            170,
            ("+0.2235", "+0.0405", "+0.4061", GANA),
            ("+0.1735", "-0.0095", "+0.3561", NC),
            NC,
        ),
        id="F8",
    ),
    # ---------------------------------------------------------------- la suma en dólares
    pytest.param(
        lambda: caso("VVVV", en_usd("378")), _con(EL_C9, lectura=NC, rebajas=(REBAJA_USD,)), id="D1"
    ),
    pytest.param(lambda: caso("VVVV", en_usd("379")), EL_C9, id="D2"),
    pytest.param(
        lambda: caso("VVVV", _de_uno_y_medio("-79")),
        # (120 + 0,05) / 201 y (110 + 0) / 201
        Informe(201, _g("+0.5973"), _g("+0.5473"), NC, rebajas=(REBAJA_USD,)),
        id="D3-79",
    ),
    pytest.param(
        lambda: caso("VVVV", _de_uno_y_medio("-78")),
        Informe(201, _g("+0.5973"), _g("+0.5473"), GANA),
        id="D3-78",
    ),
    pytest.param(
        lambda: caso("VVVV", en_usd("379"), A_2_5),
        Informe(200, _g("+0.5667"), _g("+0.5167"), NC, rebajas=(REBAJA_USD,)),
        id="D4",
    ),
    pytest.param(
        lambda: caso("VVVV", con_mas("J", sin_stop(op(FIN_J, "18:00", p="-480", usd="-60000")))),
        _con(EL_C9, lectura=NC, rebajas=(REBAJA_USD,)),
        id="D5",
    ),
    pytest.param(
        lambda: caso("VVVV", todo(C25, 40, d="5", gana="15", usd=("1", "-500"))),
        Informe(160, C25_TAL, C25_MENOS, NC),
        id="D7-C25",
    ),
    pytest.param(
        lambda: caso("VVCS", todo(G50, usd=("1", "-500"))),
        Informe(100, G2_TAL, G2_MENOS, NC),
        id="D7-dos-meses",
    ),
    pytest.param(lambda: caso("VVVV", todo(P50, usd=("1", "-500"))), EL_P50, id="D7-P50"),
    pytest.param(
        lambda: caso("VVVV", _de_la_d9()),
        # la apuesta de dos filas cuenta como una de -1 R: (120 - 1) / 201 y (110 - 1,05) / 201
        Informe(201, _g("+0.5920"), _g("+0.5420"), NC, rebajas=(REBAJA_USD,)),
        id="D9-M1",
    ),
    pytest.param(
        lambda: caso("VVVV", en_usd("384"), costes("1.0", "2.5", "1.0", "1.0")),
        Informe(200, _g("+0.5917"), _g("+0.5417"), GANA),  # 0,6 - (50 de 200) x 1 / 30
        id="D10-abril",
    ),
    pytest.param(
        lambda: caso("VVVV", en_usd("384"), A_2_5),
        Informe(200, _g("+0.5667"), _g("+0.5167"), NC, rebajas=(REBAJA_USD,)),
        id="D10-los-cuatro",
    ),
    # ---------------------------------------------------------------- los límites
    *(
        pytest.param(
            lambda letra=letra: caso("VVVV", _cinco_de_d5(10, letra)),
            # (120 - 10) / 210 y (110 - 13) / 210
            Informe(210, _g("+0.5238"), _g("+0.4619"), GANA, (D_LAS_DOS, D_MENOS)),
            id=fila,
        )
        for fila, letra in (("L1", "J"), ("L9", "A"))
    ),
    pytest.param(
        lambda: caso("VVVV", _de_la_l2()),
        # julio, 20 ganadoras: 30 R, como siempre
        Informe(200, _g("+0.6000"), _g("+0.5500"), GANA, (E_MENOS, CABE)),
        id="L2",
    ),
    pytest.param(
        lambda: caso("VVVV", con_mas("J", *seguidas(FIN_J, ["-30"] * 5 + ["90"]))),
        Informe(206, _g("+0.5728"), _g("+0.5228"), GANA, (D_LAS_DOS, CABE)),  # 118 / 206
        id="L4",
    ),
    pytest.param(
        lambda: caso("VVVV", con_mas("J", *seguidas(FIN_J, ["-30"] * 5))),
        Informe(205, _g("+0.5610"), _g("+0.5110"), GANA, (CABE, CABE)),  # 115 / 205
        id="L5",
    ),
    pytest.param(
        lambda: caso("VVVV", con_mas("J", *_las_seis_abiertas())),
        Informe(206, _g("+0.6699"), _g("+0.6199"), GANA, (D_LAS_DOS, CABE)),  # 138 / 206
        id="L6",
    ),
    pytest.param(
        lambda: caso("VVVV", _la_que_pasa_la_noche()),
        Informe(206, _g("+0.5728"), _g("+0.5228"), GANA, (D_LAS_DOS, CABE)),
        id="L7",
    ),
    pytest.param(
        lambda: caso("VVVV", _el_empate(PIERDE_2_2, GANA_A_LA_VEZ)),
        Informe(205, _g("+0.5746"), _g("+0.5246"), GANA, (D_LAS_DOS, CABE)),  # 117,8 / 205
        id="L8",
    ),
    pytest.param(
        lambda: caso("VVVV", _el_empate(GANA_A_LA_VEZ, PIERDE_2_2)),
        Informe(205, _g("+0.5746"), _g("+0.5246"), GANA, (CABE, CABE)),
        id="L8-al-reves",
    ),
    pytest.param(
        # sin enero, que iría primero y taparía la suma: en una sola cuenta bajaría a 92 %
        lambda: caso("VVVS", _menos_cuatro_por_ciento()),
        # (-8 - 8 + 30) / 154, y 0,05 menos: no llega a 0,10
        Informe(
            154,
            ("+0.0909", "?", "?", NC),
            ("+0.0409", "?", "?", NC),
            NC,
            (CABE, CABE),
        ),
        id="L10",
    ),
    pytest.param(
        lambda: caso("VVVC", _cinco_de_d5(10)),
        Informe(160, _g("+0.5000"), _g("+0.4344"), GANA, (D_LAS_DOS, D_MENOS)),  # 80 y 69,5 / 160
        id="L11",
    ),
    pytest.param(
        lambda: caso("VVVV", _cinco_de_d5(5), A_2_5),
        # (200 x 0,56667 - 5 x 1,2) / 205 y (200 x 0,51667 - 5 x 1,5) / 205
        Informe(205, _g("+0.5236"), _g("+0.4675"), GANA, (D_LAS_DOS, CABE)),
        id="L13",
    ),
    pytest.param(
        lambda: caso("VVVV", con_mas("J", sin_stop(op(FIN_J, "18:00", p="-540", usd="-9000")))),
        EL_C9,
        id="L14",
    ),
    pytest.param(
        lambda: caso("VVVV", _la_que_abre_al_cerrar_otra()),
        Informe(206, _g("+0.5922"), _g("+0.5422"), GANA, (D_LAS_DOS, CABE)),  # 122 / 206
        id="L15",
    ),
    pytest.param(
        lambda: caso("VVVV", _la_que_abre_a_las_doce()),
        Informe(206, _g("+0.5728"), _g("+0.5228"), GANA, (D_LAS_DOS, CABE)),
        id="L16",
    ),
    pytest.param(
        lambda: caso("VVVV", _cinco_de_d5(10), SIN_VIA),
        Informe(210, _g("+0.5238"), _g("+0.4619"), PROVISIONAL, (D_LAS_DOS, D_MENOS)),
        id="L17",
    ),
]


@pytest.mark.parametrize(("de", "esperado"), INFORMES)
def test_el_informe(banco: Banco, de: Callable[[], Caso], esperado: Informe) -> None:
    c = de()
    codigo, lineas = banco.nucleo(c, "lectura")
    comprobar_informe((codigo, lineas), c.estados, esperado)
    assert "zzz" not in "\n".join(lineas)  # ningún texto libre de la declaración


def test_c12_c13_las_lineas_de_los_meses_que_no_valieron(banco: Banco) -> None:
    c = caso("VVCS", causa="sesiones sin grabar o sin voz")
    assert seccion(banco.nucleo(c, "lectura")[1], "## Meses y avisos") == [
        "mes que no valió: 2024-08; causa: sesiones sin grabar o sin voz; días operados: 9; "
        "qué faltó, en la declaración, meses.2024-08.que_falto",
        "mes saltado: 2024-01; motivo: ya operado o recorrido",
    ]


@pytest.mark.parametrize("fila", ["R13", "T9", "T11", "T21-sale-igual"])
def test_un_sigue_sin_caso_tardio_no_entra_en_la_lectura(banco: Banco, fila: str) -> None:
    """Las cuatro filas se declaran igual: `sigue` y el caso tardío a false."""
    assert banco.nucleo(caso("VVVV", freno=SIGUIO), "lectura") == banco.nucleo(
        caso("VVVV"), "lectura"
    )


def test_c23_una_mediana_menor_no_devuelve_nada(banco: Banco) -> None:
    con_1 = banco.nucleo(caso("VVVV", None, costes("1.0", "1.0", "1.0", "1.0")), "lectura")[1]
    c9 = banco.nucleo(caso("VVVV"), "lectura")[1]
    distintas = [x for x, y in zip(con_1, c9, strict=True) if x != y]
    assert distintas == [
        f"{mes}: spread mediano 1.0000; se resta además 0.0000{ROTULO}" for mes in (J, A, G)
    ]


@pytest.mark.parametrize(
    ("estados", "patron"),
    [
        pytest.param("VVVV", G50, id="C19"),
        pytest.param("VVCS", P50, id="K3-VVCS"),
        pytest.param("VVVV", P50, id="K3-VVVV"),
    ],
)
def test_sin_costes_ni_escrito_no_se_lee(banco: Banco, estados: str, patron: str) -> None:
    salida = banco.nucleo(caso(estados, todo(patron), "sin leer"), "lectura")
    assert salida == (3, [COSTES_SIN_LEER])


@pytest.mark.parametrize("fila", ["K12", "K15"])
def test_una_comision_no_deja_leer(banco: Banco, fila: str) -> None:
    comprobar_corte(banco.nucleo(caso("VVVV", None, DEL_5), "lectura"), "comision")


def test_d8_no_sale_la_suma_ni_ningun_importe(banco: Banco) -> None:
    """Con otros importes, la salida no cambia; y con la rebaja, solo la rebaja y la lectura."""
    c9 = banco.nucleo(caso("VVVV"), "lectura")
    assert banco.nucleo(caso("VVVV", en_usd("379")), "lectura") == c9
    d1 = banco.nucleo(caso("VVVV", en_usd("378")), "lectura")[1]
    corte = c9[1].index("LECTURA: gana" + ROTULO)
    assert d1 == [
        *c9[1][:corte],
        REBAJA_USD + ROTULO,
        "LECTURA: no_concluyente" + ROTULO,
        *c9[1][corte + 1 :],
    ]


def test_l9_no_se_dice_en_que_mes_falla(banco: Banco) -> None:
    en_julio, en_abril = (
        seccion(
            banco.nucleo(caso("VVVV", _cinco_de_d5(10, x)), "lectura")[1], "## Límites de cuenta"
        )
        for x in "JA"
    )
    assert en_julio == en_abril
    assert not any(mes in x.removesuffix(ROTULO) for x in en_julio for mes in LISTA)


# =========================================================================== los 625 estados

TODOS = ["".join(e) for e in product("VZCSU", repeat=4)]
LOS_13 = {"VVVV"} | {"VVVZ", "VVZV", "VZVV", "ZVVV"}
LOS_13 |= {"VVVC", "VVCV", "VCVV", "CVVV"} | {"VVVS", "VVSV", "VSVV", "SVVV"}
LOS_9 = ("VVUU", "VVSU", "VVUS", "VZVU", "VCVU", "VSVU", "ZVVU", "CVVU", "SVVU")
LOS_17 = {"VZVS", "VZZV", "VZCV", "VZSV", "VCZV", "VSZV"}
LOS_17 |= {"ZVVS", "ZVZV", "ZVCV", "ZVSV", "ZZVV", "ZCVV", "ZSVV"}
LOS_17 |= {"CVZV", "CZVV", "SVZV", "SZVV"}


def _admisible(estados: str) -> bool:
    """Un comprobado o un no válida, solo con todos los anteriores declarados."""
    return all(x in "SU" or "U" not in estados[:i] for i, x in enumerate(estados))


def _faltan(estados: str) -> int:
    return estados.count("C") + estados.count("S")


def _fila_de_la_lectura(estados: str) -> str:
    if not _admisible(estados):
        return "no admisible"
    if "U" in estados:
        return "E1" if _faltan(estados) < 2 else "E2"
    aportan = estados.count("V")
    return "E3" if aportan < 2 else "E6" if aportan == 2 else "E5"


def _fila_del_freno(estados: str) -> str:
    if not _admisible(estados):
        return "no admisible"
    if _faltan(estados) >= 2:
        return "R1"
    if "U" not in estados:
        return "R2"
    if estados.count("V") + estados.count("Z") < 2:
        return "R3"
    if estados.count("V") < 2:
        return "R4"
    segundo = estados.index("V", estados.index("V") + 1)
    return "R5" if set(estados[segundo + 1 :]) & set("VZC") else "R6"


def test_e1_a_e6_los_625_estados_en_la_lectura(banco: Banco) -> None:
    filas = {e: _fila_de_la_lectura(e) for e in TODOS}
    assert Counter(filas.values()) == {
        "no admisible": 249,
        "E1": 60,
        "E2": 60,
        "E3": 189,
        "E5": 13,
        "E6": 54,
    }
    assert {e for e, fila in filas.items() if fila == "E5"} == LOS_13
    toca = Counter(los(e, "U")[0] for e, fila in filas.items() if fila == "E1")
    assert toca == {J: 4, A: 8, G: 16, E: 32}
    assert not [e for e in filas if filas[e] == "E2" and sum(x in "VZ" for x in e) > 1]

    crit = replace(banco.crit, replicas=50)
    g50, p50, pocas = todo(G50), todo(P50), todo(G50, 10)
    for estados, fila in filas.items():
        salida = banco.nucleo(caso(estados, g50), "lectura", crit)
        n = 50 * estados.count("V")
        if fila == "no admisible":
            comprobar_error(salida, "declaracion/meses")
        elif fila == "E1":
            assert salida == antes(estados, n), estados
        elif fila in ("E2", "E3"):
            assert salida == insuficiente(estados, n), estados
        else:
            lectura = GANA if fila == "E5" else NC
            comprobar_informe(
                salida,
                estados,
                Informe(n, ("+0.6000", "?", "?", lectura), ("+0.5500", "?", "?", lectura), lectura),
            )
            comprobar_informe(
                banco.nucleo(caso(estados, p50), "lectura", crit),
                estados,
                Informe(n, P2_TAL, P2_MENOS, NG),
            )
            assert banco.nucleo(caso(estados, pocas), "lectura", crit) == insuficiente(
                estados, n // 5
            )  # E4


def test_r1_a_r6_y5_los_625_estados_en_el_freno(banco: Banco) -> None:
    filas = {e: _fila_del_freno(e) for e in TODOS}
    assert Counter(filas.values()) == {
        "no admisible": 249,
        "R1": 236,
        "R2": 80,
        "R3": 20,
        "R4": 28,
        "R5": 3,
        "R6": 9,
    }
    assert {e for e, fila in filas.items() if fila == "R6"} == set(LOS_9)
    assert {e for e, fila in filas.items() if fila == "R5"} == {"VVVU", "VVZU", "VVCU"}
    assert len(LOS_17) == 17 and {filas[e] for e in LOS_17} == {"R2"}

    crit = replace(banco.crit, replicas=50)
    g50, p50 = todo(G50), todo(P50)
    lineas = {
        "R1": FALTAN_DOS,
        "R2": LOS_CUATRO,
        "R3": SIN_DOS,
        "R4": SIN_DOS_QUE_APORTEN,
        "R5": TARDE,
    }
    for estados, fila in filas.items():
        salida = banco.nucleo(caso(estados, p50), "freno", crit)
        assert "EURUSD" not in "\n".join(salida[1])  # Y5
        if fila == "no admisible":
            comprobar_error(salida, "declaracion/meses")
        elif fila == "R6":
            assert salida == para(100), estados
            assert banco.nucleo(caso(estados, g50), "freno", crit) == sigue(100), estados
        else:
            assert salida == (3, [lineas[fila]]), estados


# =========================================================================== D5: lo que no se dice

UN_MES = "(?:" + "|".join(LISTA) + ")"
UNA_CAUSA = "(?:" + "|".join(map(re.escape, CAUSAS)) + ")"
UN_SHA = "[0-9a-f]{64}"
PERMITIDAS_EN_EL_FRENO = [
    r"N \d+",
    "FRENO: (?:para|sigue)",
    re.escape(FRASE_DEL_SIGUE),
    *(
        f"sha256 de {re.escape(nombre)}: {UN_SHA}"
        for nombre in ("la declaración", *(Path(rel).name for rel in CRITERIO))
    ),
]
PERMITIDAS_ANTES_DE_LEER = [
    r"N \d+",
    f"meses comprobados: (?:ninguno|{UN_MES}(?:, {UN_MES})*)",
    f"mes que no valió: {UN_MES}; causa: {UNA_CAUSA}(?: \\| {UNA_CAUSA})*",
    "meses que no valieron: ninguno",
    f"mes saltado: {UN_MES}; motivo: ya operado o recorrido",
    "meses saltados: ninguno",
    f"toca pedir {UN_MES}",
]


def _solo_lo_permitido(lineas: Sequence[str], permitidas: Sequence[str], n: int) -> None:
    """Cada línea casa entera con una de la lista cerrada, y cada número es N, un mes o un sha."""
    for linea in lineas:
        casan = [x for x in permitidas if re.fullmatch(x, linea)]
        assert len(casan) == 1, linea
        if not linea.startswith("sha256 de "):
            assert set(re.findall(r"\d+", re.sub(UN_MES, "", linea))) <= {str(n)}, linea


def _los_tres_datos() -> dict[str, Datos]:
    """Con los cuatro meses darían gana, no_gana y no_concluyente (F1, F6 y F3)."""
    return {GANA: todo(G50), NO_GANA: todo(P50), NO_CONCLUYENTE: los_t3()}


def test_d5_del_encargo_el_freno_solo_dice_lo_permitido(banco: Banco) -> None:
    for lectura, datos in _los_tres_datos().items():
        final = sin_rotulo(banco.nucleo(caso("VVVV", datos), "lectura")[1], "VVVV")
        assert f"LECTURA: {lectura}" in final
        for estados in LOS_9:
            codigo, lineas = banco.medir(caso(estados, datos, causa="otra"), "freno")
            assert codigo == 0
            _solo_lo_permitido(lineas, PERMITIDAS_EN_EL_FRENO, 100)
            del_freno = lineas[: -len(CRITERIO) - 1]
            assert (0, del_freno) == (para(100) if lectura == NO_GANA else sigue(100))


def test_d5_del_encargo_antes_de_leer_solo_se_dice_lo_permitido(banco: Banco) -> None:
    estados_e1 = [e for e in TODOS if _fila_de_la_lectura(e) == "E1"]
    assert len(estados_e1) == 60
    tres = _los_tres_datos()
    for i, estados in enumerate(estados_e1):
        causa = CAUSAS[i % len(CAUSAS)]
        n = 50 * estados.count("V")
        for datos in tres.values():
            salida = banco.nucleo(caso(estados, datos, causa=causa), "lectura")
            assert salida == antes(estados, n, causa), estados
            _solo_lo_permitido(salida[1], PERMITIDAS_ANTES_DE_LEER, n)
    for estados in ("VVUU", "VVVU", "VCUU"):  # de punta a punta: tampoco lleva los sha256
        for datos in tres.values():
            codigo, lineas = banco.medir(caso(estados, datos), "lectura")
            assert codigo == 0
            _solo_lo_permitido(lineas, PERMITIDAS_ANTES_DE_LEER, 50 * estados.count("V"))


@pytest.mark.parametrize(
    "linea",
    [
        "N 100; esperanza +0.6000",
        "FRENO: gana",
        "FRENO: para, por no_gana",
        "sigue",
        "toca pedir 2024-04 [2024-01: lo operó en EURUSD]",
        "mes que no valió: 2024-04; causa: otra; días operados: 9",
        "LECTURA: insuficiente",
        "N 101",
    ],
)
def test_d5_del_encargo_la_lista_cerrada_ve_lo_que_sobra(linea: str) -> None:
    for permitidas in (PERMITIDAS_EN_EL_FRENO, PERMITIDAS_ANTES_DE_LEER):
        with pytest.raises(AssertionError):
            _solo_lo_permitido([linea], permitidas, 100)


def test_d5_del_encargo_c5_el_freno_dice_lo_mismo_si_no_para(banco: Banco) -> None:
    """Con datos que darían gana y con otros que darían no_concluyente, con los mismos N, línea a
    línea; solo cambia el sha de la declaración, que lleva el del libro."""

    def comunes(estados: str, datos: Datos) -> list[str]:
        codigo, lineas = banco.medir(caso(estados, datos), "freno")
        assert codigo == 0
        return [x for x in lineas if not x.startswith("sha256 de la declaración: ")]

    for estados in LOS_9:
        con_gana = comunes(estados, todo(G50))
        assert con_gana == comunes(estados, los_t3())
        assert len(con_gana) == 3 + len(CRITERIO)
    assert comunes("VVUU", todo(G50)) == comunes("VVUU", los_q())  # C4 y C5


# =========================================================================== las medidas


def _fuera(sin_stop_inicial: int, d_corta: int, sin_llenar: int = 0, otro_mes: int = 0) -> str:
    return (
        f"fuera de la medida: sin stop inicial {sin_stop_inicial}; D que no pasa del spread "
        f"{d_corta}; filas de órdenes sin llenar {sin_llenar}; filas de otro mes {otro_mes}"
    )


def _control(casan: int, no_casan: int, sin_signo: int = 0) -> str:
    return (
        "control, fila a fila (signo de P tal cual frente al del resultado en USD): "
        f"casan {casan}; no casan {no_casan}; sin signo {sin_signo}"
    )


def _g_mas(*otras: Op, n: int = 50) -> Ops:
    return (*ops("J", G50, n), *otras)


def _sin_stop_y_d_corta(medidas: int) -> Ops:
    """Tres sin stop inicial y dos con D de 1,5, además de las medidas."""
    otras = [sin_stop(op(FIN_J, f"1{i}:00")) for i in range(3)]
    cortas = [op(FIN_J, f"1{i}:30", d="1.5", p="-1.5") for i in range(2)]
    return _g_mas(*otras, *cortas, n=medidas)


def _seis_sin_stop() -> Ops:
    """96 medidas y seis sin stop inicial, dos de ellas de la misma apuesta."""
    sueltas = [sin_stop(op(FIN_J, f"1{i}:00")) for i in range(4)]
    juntas = [sin_stop(op(FIN_J, "15:00", p=p)) for p in ("5", "-7")]
    return _g_mas(*sueltas, *juntas, n=96)


def _una_al_reves_y(otra: Op) -> Ops:
    """30, una de ellas con el signo al revés, y otra más: si contara, serían 2 de 31."""
    return (*al_reves(ops("J", G50, 30), 1), otra)


# De julio: sus operaciones, las medidas, y las líneas «fuera» y «control» con los otros tres G50.
VALEN: list[Any] = [
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", p="30"), op(FIN_J, "18:00", "18:30")),
        51,
        _fuera(0, 0),
        _control(202, 0),
        id="M1",
    ),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00"), op(FIN_J, "18:00", d="31", p="-31")),
        52,
        _fuera(0, 0),
        _control(202, 0),
        id="M2-otro-stop",
    ),
    pytest.param(_seis_sin_stop, 96, _fuera(5, 0), _control(246, 0), id="M3"),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", d="1.5", p="-1.5")),
        50,
        _fuera(0, 1),
        _control(200, 0),
        id="M4-1.5",
    ),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", d="1.6", p="-1.6")),
        51,
        _fuera(0, 0),
        _control(201, 0),
        id="M4-1.6",
    ),
    pytest.param(
        lambda: _sin_stop_y_d_corta(95), 95, _fuera(3, 2), _control(245, 0), id="M5-justo"
    ),
    pytest.param(
        lambda: al_reves(ops("J", G50, 40), 2), 40, _fuera(0, 0), _control(188, 2), id="M10-justo"
    ),
    pytest.param(
        lambda: al_reves(ops("J", G50, 10), 1), 10, _fuera(0, 0), _control(159, 1), id="M10-una"
    ),
    pytest.param(
        lambda: _una_al_reves_y(op(FIN_J, "18:00", p="1.5", usd="-5")),
        31,
        _fuera(0, 0),
        _control(179, 2),
        id="M11-P-1.5",
    ),
    pytest.param(
        lambda: _una_al_reves_y(op(FIN_J, "18:00", d="1.5", p="9", usd="-5")),
        30,
        _fuera(0, 1),
        _control(179, 1),
        id="M11-D-1.5",
    ),
    pytest.param(
        lambda: _una_al_reves_y(sin_stop(op(FIN_J, "18:00", p="9", usd="-5"))),
        30,
        _fuera(1, 0),
        _control(179, 1),
        id="M11-sin-stop",
    ),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", p="10", usd="0")),
        51,
        _fuera(0, 0),
        _control(200, 1),
        id="M12-una",
    ),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", p="0")),
        51,
        _fuera(0, 0),
        _control(200, 0, 1),
        id="sin-signo",
    ),
    pytest.param(
        lambda: _g_mas(op(FIN_J, "18:00", "18:00")),
        51,
        _fuera(0, 0),
        _control(201, 0),
        id="M17-igual",
    ),
]


@pytest.mark.parametrize(("de", "medidas", "fuera", "control"), VALEN)
def test_una_fila_que_se_mide_o_sale_contada(
    banco: Banco, de: Callable[[], Ops], medidas: int, fuera: str, control: str
) -> None:
    """En los dos modos."""
    datos = {**todo(G50), "J": de()}
    codigo, lineas = banco.nucleo(caso("VVVV", datos), "lectura")
    assert codigo == 0
    lineas = sin_rotulo(lineas, "VVVV")
    assert lineas[1].startswith(f"N {medidas + 150}; ")
    assert lineas[2:4] == [fuera, control]
    assert banco.nucleo(caso("VVUU", datos), "freno") == sigue(medidas + 50)


@pytest.mark.parametrize("modo", ["lectura", "freno"])
@pytest.mark.parametrize(
    ("de", "codigo", "ident"),
    [
        pytest.param(lambda: _sin_stop_y_d_corta(94), 3, "fuera-maximo", id="M5-99"),
        pytest.param(lambda: al_reves(ops("J", G50, 39), 2), 2, "libro/control", id="M10-39"),
        pytest.param(
            lambda: _una_al_reves_y(op(FIN_J, "18:00", p="10", usd="0")),
            2,
            "libro/control",
            id="M12-dos",
        ),
        pytest.param(
            lambda: (sin_stop(op(J + "-02", "10:00")), sin_stop(op(J + "-03", "10:00"))),
            3,
            "fuera-maximo",
            id="Z7",
        ),
    ],
)
def test_un_mes_que_no_deja_calcular(
    banco: Banco, de: Callable[[], Ops], codigo: int, ident: str, modo: str
) -> None:
    c = caso("VVVV" if modo == "lectura" else "VVUU", {**todo(G50), "J": de()})
    comprobar = comprobar_corte if codigo == 3 else comprobar_error
    comprobar(banco.nucleo(c, modo), ident, "2024-07")


def test_m1_una_apuesta_acaba_con_su_ultimo_cierre(banco: Banco) -> None:
    """Dos filas de la misma apuesta que ganan: una cierra antes de cinco perdedoras y la otra al
    día siguiente. Con el último cierre, la quinta la encuentra abierta: 2,0 + 0,5 + 0,5 = 3,0 %.
    Con solo la primera fila, lo que ganó va por delante y no falla nada."""
    dia = "2024-07-30"
    apuesta = (op(dia, "15:30", "15:40", p="90"), op(dia, "15:30", f"{FIN_J} 11:00", p="90"))
    perdedoras = seguidas(dia, ["-30"] * 5)
    for juntas, limites in ((apuesta, (D_LAS_DOS, CABE)), (apuesta[:1], (CABE, CABE))):
        datos = con_mas("J", *juntas, *perdedoras, datos=_limpio())
        comprobar_informe(
            banco.nucleo(caso("VVVV", datos), "lectura"),
            "VVVV",
            Informe(206, _g("+0.5728"), _g("+0.5228"), GANA, limites),
        )


def test_m1_una_apuesta_va_en_el_sitio_de_su_primera_fila(banco: Banco) -> None:
    """El empate de L8, con una de las dos partida en dos filas separadas en el libro."""
    for filas, limites in (
        ((PIERDE_2_2, GANA_A_LA_VEZ, PIERDE_2_2), (D_LAS_DOS, CABE)),
        ((GANA_A_LA_VEZ, PIERDE_2_2, GANA_A_LA_VEZ), (CABE, CABE)),
    ):
        comprobar_informe(
            banco.nucleo(caso("VVVV", _el_empate(*filas)), "lectura"),
            "VVVV",
            Informe(205, _g("+0.5746"), _g("+0.5246"), GANA, limites),
        )


def test_m2_la_misma_hora_en_dos_meses_son_dos(banco: Banco) -> None:
    datos = con_mas("J", op(FIN_J, "18:00"))
    datos = con_mas("A", op("2024-04-30", "18:00"), datos=datos)
    assert banco.nucleo(caso("VVUU", datos), "freno") == sigue(102)


def test_m13_m14_un_mes_sin_terminar(banco: Banco) -> None:
    hasta_el_30 = {f"meses.{J}.grabado.ultimo": "2024-07-30"}
    con_el_31 = con_mas("J", op(FIN_J, "15:30"))
    for modo, estados in (("lectura", "VVVV"), ("freno", "VVUU")):
        comprobar_corte(
            banco.nucleo(caso(estados, pon=hasta_el_30), modo), "mes-sin-terminar", "2024-07"
        )
        codigo, lineas = banco.nucleo(caso(estados, con_el_31, pon=hasta_el_30), modo)
        assert codigo == 0
        assert lineas[0 if modo == "freno" else 1].startswith(f"N {50 * estados.count('V') + 1}")
    # el 31 de agosto es sábado
    hasta_el_viernes = {f"meses.{G}.grabado.ultimo": "2024-08-30"}
    c9 = banco.nucleo(caso("VVVV"), "lectura")
    assert banco.nucleo(caso("VVVV", pon=hasta_el_viernes), "lectura") == c9
    datos = todo(P50)
    assert banco.nucleo(caso("VZVU", datos, pon=hasta_el_viernes), "freno") == para(100)


def test_m15_los_dias_van_desde_lo_que_abarque_mas(banco: Banco) -> None:
    """Grabado desde el 3 y con la primera fila el 2: los días van del 2 al 31."""
    datos = {**todo(G50), "J": ops("J", G50, dias=(1, 22))}

    def desde(dia: str) -> Salida:
        return banco.nucleo(caso("VVVV", datos, pon={f"meses.{J}.grabado.primero": dia}), "lectura")

    assert desde("2024-07-03") == desde("2024-07-02")
    assert desde("2024-07-03") != desde("2024-07-01")


def test_los_cortes_salen_todos_juntos_mes_a_mes(banco: Banco) -> None:
    abril = ops("A", G50)
    datos = {**todo(G50), "A": (*map(sin_stop, abril[:3]), *abril[3:])}
    c = caso("VVVV", datos, pon={f"meses.{J}.grabado.ultimo": "2024-07-30"})
    codigo, lineas = banco.nucleo(c, "lectura")
    assert codigo == 3
    assert [x.split(": ")[:2] for x in lineas] == [
        ["NO CALCULA [mes-sin-terminar]", "2024-07"],
        ["NO CALCULA [fuera-maximo]", "2024-04"],
    ]


# =========================================================================== con sus libros


def _vacia(hora: str) -> list[str]:
    return [f"2024/07/10 {hora}:00", "buy", "20000", "19970", "", "", ""]


UNA_DE_AGOSTO = op("2024-08-01", "00:30", p="90")
EN_SABADO = op("2024-07-06", "10:30", p="90")
SIN_STOP_EL_31 = fila_de(sin_stop(op(FIN_J, "15:00")))
LA_PRIMERA = fila_de(ops("J", G50)[0])

CON_LIBRO: list[Any] = [
    pytest.param(
        [_vacia(f"0{i}:00") for i in range(4)],
        {"filas_sin_llenar": 4},
        _fuera(0, 0, 4),
        id="M6",
    ),
    pytest.param([_vacia("08:00")], {}, "libro/recuento", id="M7-una-de-mas"),
    pytest.param(
        [[*LA_PRIMERA[:4], "", "", ""]],
        {"filas_sin_llenar": 1},
        "libro/recuento",
        id="M7-repetida-sin-declarar",
    ),
    pytest.param(
        [[*LA_PRIMERA[:4], "", "", ""]],
        {"filas_sin_llenar": 1, "filas_sin_llenar_repetidas": 1},
        _fuera(0, 0, 1),
        id="M7-repetida-declarada",
    ),
    pytest.param(
        [SIN_STOP_EL_31, [*SIN_STOP_EL_31[:4], "", "", ""]],
        {"filas_sin_llenar": 1},
        "libro/recuento",
        id="M3b",
    ),
    pytest.param(
        [fila_de(UNA_DE_AGOSTO)], {"filas_de_otro_mes": 1}, _fuera(0, 0, 0, 1), id="M8-declarada"
    ),
    pytest.param([fila_de(UNA_DE_AGOSTO)], {}, "libro/recuento", id="M8-sin-declarar"),
    pytest.param(
        [["", "buy", "20000", "19970", "", "", ""]],
        {"filas_de_otro_mes": 1},
        _fuera(0, 0, 0, 1),
        id="M8-sin-dateStart",
    ),
    pytest.param([fila_de(EN_SABADO)], {}, "libro/dia", id="M9-sabado"),
    pytest.param(
        [],
        {"dias_sin_velas": {"dataset": "inventado", "dias": ["2024-07-04"]}},
        "libro/dia",
        id="M9-sin-velas",
    ),
    pytest.param([fila_de(op(FIN_J, "18:00", "17:59"))], {}, "libro/horas", id="M17-anterior"),
]


@pytest.mark.parametrize("modo", ["lectura", "freno"])
@pytest.mark.parametrize(("crudas", "cuentas", "esperado"), CON_LIBRO)
def test_una_fila_del_libro_de_julio(
    banco: Banco, crudas: list[list[str]], cuentas: Doc, esperado: str, modo: str
) -> None:
    pon = {f"meses.{J}.{clave}": valor for clave, valor in cuentas.items()}
    c = caso("VVVV" if modo == "lectura" else "VVUU", pon=pon)
    codigo, lineas = banco.medir(c, modo, crudas={J: crudas})
    if esperado.startswith("libro/"):
        comprobar_error((codigo, lineas), esperado, "2024-07")
    elif modo == "freno":
        assert (codigo, lineas[:3]) == sigue(100)
    else:
        esperadas = [x + ROTULO for x in C9_ENTERO]
        esperadas[2] = esperado + ROTULO
        assert codigo == 0
        assert [x for x in lineas[:-8] if not x.startswith("## ")] == [
            x for x in esperadas if not x.startswith("## ")
        ]


def test_m8_el_dia_es_el_de_madrid(banco: Banco) -> None:
    """El libro, en UTC: el 31 de julio a las 22:30 ya es agosto en Madrid."""
    cruda = fila_de(UNA_DE_AGOSTO, "UTC")
    assert cruda[0] == "2024/07/31 22:30:00"
    pon = {f"meses.{J}.filas_de_otro_mes": 1}
    declarada = banco.medir(caso("VVUU", pon=pon), "freno", crudas={J: [cruda]}, huso="UTC")
    assert (declarada[0], declarada[1][:3]) == sigue(100)
    comprobar_error(
        banco.medir(caso("VVUU"), "freno", crudas={J: [cruda]}, huso="UTC"), "libro/recuento", J
    )


def test_d6_una_de_otro_mes_y_una_sin_llenar_no_entran_en_la_suma(banco: Banco) -> None:
    ajena = [*fila_de(UNA_DE_AGOSTO)[:-1], "-900000"]
    pon = {f"meses.{J}.filas_de_otro_mes": 1, f"meses.{J}.filas_sin_llenar": 1}
    codigo, lineas = banco.medir(
        caso("VVVV", pon=pon), "lectura", crudas={J: [ajena, _vacia("08:00")]}
    )
    comprobar_informe((codigo, lineas[:-8]), "VVVV", EL_C9)
    assert lineas[2] == _fuera(0, 0, 1, 1) + ROTULO


@pytest.mark.parametrize(
    ("estados", "modo"), [pytest.param("VZVV", "lectura"), pytest.param("VZVU", "freno")]
)
def test_z6_un_mes_sin_ninguna_llenada_suya(banco: Banco, estados: str, modo: str) -> None:
    """Abril trae tres filas: dos sin llenar y una de otro mes."""
    vacias = [[f"2024/04/1{i} 10:00:00", "buy", "20000", "19970", "", "", ""] for i in (0, 1)]
    pon = {f"meses.{A}.filas_de_otro_mes": 1, f"meses.{A}.filas_sin_llenar": 2}
    # antes de escribir el libro, la declaración cuenta las tres
    pon[f"meses.{A}.filas"] = 3
    c = caso(estados, todo(P50) if modo == "freno" else None, pon=pon)
    codigo, lineas = banco.medir(c, modo, crudas={A: [*vacias, fila_de(UNA_DE_AGOSTO)]})
    if modo == "freno":
        assert (codigo, lineas[:2]) == para(100)
    else:
        comprobar_informe(
            (codigo, lineas[:-8]), estados, Informe(150, _g("+0.6000"), _g("+0.5500"), GANA)
        )
        assert lineas[2] == _fuera(0, 0, 2, 1) + ROTULO


@pytest.mark.parametrize("modo", ["lectura", "freno"])
def test_m16_un_error_de_un_libro_manda_sobre_un_corte(banco: Banco, modo: str) -> None:
    julio = ops("J", G50)
    datos = {**todo(G50), "J": (*map(sin_stop, julio[:3]), *julio[3:])}
    ilegible = ["2024/04/30 10:00:00", "buy", "zzz", "19970", "20090", "2024/04/30 10:05:00", "5"]
    c = caso("VVVV" if modo == "lectura" else "VVUU", datos)
    comprobar_error(banco.medir(c, modo, crudas={A: [ilegible]}), "libro/celda", "2024-04")
    comprobar_corte(banco.medir(c, modo), "fuera-maximo", "2024-07")


# =========================================================================== el rótulo


@pytest.mark.parametrize("estados", ["VVVV", "VVVZ", "CSVV"])
def test_y1_en_el_informe_con_enero(banco: Banco, estados: str) -> None:
    codigo, lineas = banco.nucleo(caso(estados), "lectura")
    assert codigo == 0 and lineas[0] == "## La medida"
    for linea in lineas:
        assert linea in TITULOS or linea.endswith(" [2024-01: lo operó en EURUSD]")


@pytest.mark.parametrize("estados", ["VVVC", "VVVS", "VVVU", "CCVU"])
def test_y3_y4_sin_enero_no_hay_rotulo(banco: Banco, estados: str) -> None:
    codigo, lineas = banco.nucleo(caso(estados), "lectura")
    assert (codigo, "EURUSD" in "\n".join(lineas)) == (0, False)
