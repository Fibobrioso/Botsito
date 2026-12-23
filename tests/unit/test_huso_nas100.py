"""El huso de un libro de NAS100 (`scripts/huso_nas100.py`; ADR-0104; rama
`trabajo/huso-libro-nas100`), sobre libros y velas INVENTADOS: ningun test lee un libro real.

El id de cada caso (H01 a H48) es el de su fila en `docs/validation/HUSO-LIBRO-NAS100-MATRIZ.md`,
escrita antes que el programa. Los casos de la cuenta llaman a `medir_filas`, que es pura; los del
lector, el dataset y los codigos de salida llaman a `main` con un repo temporal.
"""

from __future__ import annotations

import importlib.util
import lzma
import shutil
import struct
import sys
import zipfile
from collections.abc import Callable, Mapping, Sequence
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from types import ModuleType
from typing import Any
from zoneinfo import ZoneInfo

import pytest
import yaml

from botsito.data.dataset import congelar
from tests.contract.test_ingesta import _declarar

RAIZ = Path(__file__).resolve().parents[2]
CRITERIO = "knowledge/corpus/criterio_huso_nas100.yaml"
PREMISA = "docs/plan/PREMISA-NASDAQ.yaml"
REGISTRO = "knowledge/spec/parametros.yaml"
LIBROS = "knowledge/corpus/libros.yaml"
FORMATO = "AAAA-MM-DD HH:MM:SS"
MADRID = "Europe/Madrid"
MES = "2024-07"
REG = struct.Struct(">iiiiif")
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
Celdas = Sequence[str | None]


def cargar(nombre: str) -> ModuleType:
    """Un guion de `scripts/` como modulo. Los que importa van antes, porque `scripts/` no esta en
    la ruta de los tests."""
    if nombre in sys.modules:
        return sys.modules[nombre]
    spec = importlib.util.spec_from_file_location(nombre, RAIZ / "scripts" / f"{nombre}.py")
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = modulo
    spec.loader.exec_module(modulo)
    return modulo


@pytest.fixture(scope="module")
def m() -> ModuleType:
    cargar("medir_premisa_nasdaq")
    return cargar("huso_nas100")


# ------------------------------------------------------------- libros y velas inventados
def escribir_libro(ruta: Path, filas: Sequence[Celdas], pestana: str) -> None:
    """None: la celda no esta. "": la celda esta y vacia."""
    xml = [f'<worksheet xmlns="{NS}"><sheetData>']
    for n, fila in enumerate(filas, start=1):
        celdas = "".join(
            f'<c r="{letra}{n}" t="inlineStr"><is><t>{valor}</t></is></c>'
            for letra, valor in zip("ABCDEFGH", fila, strict=False)
            if valor is not None
        )
        xml.append(f'<row r="{n}">{celdas}</row>')
    xml.append("</sheetData></worksheet>")
    with zipfile.ZipFile(ruta, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("_rels/.rels", "<Relationships/>")
        z.writestr(
            "xl/workbook.xml",
            f'<workbook xmlns="{NS}" xmlns:r="{NS_R}"><sheets><sheet name="{pestana}" sheetId="1" '
            'r:id="rId1"/></sheets></workbook>',
        )
        z.writestr("xl/worksheets/sheet1.xml", "".join(xml))


def descarga_de(velas: Callable[[date], Sequence[tuple[int, int, int]] | None]) -> Any:
    """La descarga inventada: por dia UTC, `(minuto del dia, minima, maxima)`, o None si 404."""

    def descarga(url: str) -> bytes | None:
        anio, mes0, dia = (int(p) for p in url.split("/")[-4:-1])
        del_dia = velas(date(anio, mes0 + 1, dia))
        if del_dia is None:
            return None
        return lzma.compress(b"".join(REG.pack(t * 60, b, b, a, b, 1.0) for t, a, b in del_dia))

    return descarga


def congelar_en(
    repo: Path,
    velas: Callable[[date], Sequence[tuple[int, int, int]] | None],
    desde: str = "2024-06-30",
    hasta: str = "2024-07-31",
    escala: int = 1000,
    simbolo: str = "USATECHIDXUSD",
    nombre: str = "nas100-inventado",
) -> str:
    c = congelar(
        repo=repo,
        carpeta_datos=repo / "data",
        nombre=nombre,
        simbolo=simbolo,
        escala=escala,
        desde=date.fromisoformat(desde),
        hasta=date.fromisoformat(hasta),
        descarga=descarga_de(velas),
        hoy=date(2026, 12, 23),
    )
    return str(c.manifiesto["dataset_id"])


def repo_en(carpeta: Path) -> Path:
    repo = carpeta / "repo"
    for fichero in (CRITERIO, PREMISA, REGISTRO):
        (repo / fichero).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(RAIZ / fichero, repo / fichero)
    (repo / LIBROS).write_text("libros: {}\n", encoding="utf-8")
    return repo


def nivel(t: datetime) -> int:
    """El precio inventado de un minuto, en milesimas. Dos minutos separados por menos de 1.009
    estan siempre a 10 puntos o mas: solo el huso bueno mete la entrada en su vela."""
    return 20_000_000 + (int(t.timestamp()) // 60 * 7919 % 1009) * 10_000


def dia_inventado(dia: date) -> list[tuple[int, int, int]]:
    inicio = datetime(dia.year, dia.month, dia.day, tzinfo=UTC)
    return [
        (
            t,
            nivel(inicio + timedelta(minutes=t)) - 1000,
            nivel(inicio + timedelta(minutes=t)) + 1000,
        )
        for t in range(4 * 60, 20 * 60)
    ]


@pytest.fixture(scope="module")
def base(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, str]:
    """Un repo con el mes entero congelado, para los casos que no cambian ni el criterio ni las
    velas."""
    repo = repo_en(tmp_path_factory.mktemp("base"))
    return repo, congelar_en(repo, dia_inventado)


CAB = ["dateStart", "entryPrice", "avgClosePrice"]


def filas_en(huso: Any, n: int = 40, por: int = 1) -> list[Celdas]:
    """n operaciones, una por minuto de las 10:00 UTC, un dia de mercado cada una, escritas con la
    hora de `huso` y con sus precios por `por`."""
    dias = [d for d in range(1, 32) if date(2024, 7, d).weekday() < 5]
    filas: list[Celdas] = []
    for i in range(n):
        t = datetime(2024, 7, dias[i % len(dias)], 10, i, 30, tzinfo=UTC)
        entrada = Decimal(nivel(t.replace(second=0)) * por) / 1000
        texto = f"{t.astimezone(huso):%Y-%m-%d %H:%M:%S}"
        filas.append([texto, str(entrada), str(entrada + 7)])
    return filas


def lanzar(
    m: ModuleType,
    repo: Path,
    dataset: str,
    libro: Path,
    *mas: str,
    mes: str = MES,
    por: str = "1",
    formato: str = FORMATO,
) -> int:
    argv = ["--libro", str(libro), "--mes", mes, "--formato", formato, "--precio-por-punto", por]
    salida = libro.with_suffix(".txt")
    salida.unlink(missing_ok=True)
    argv += ["--dataset", dataset, "--salida", str(salida), "--raiz", str(repo)]
    codigo = m.main([*argv, *mas])
    assert isinstance(codigo, int)
    return codigo


def libro_de(m: ModuleType, ruta: Path, filas: Sequence[Celdas], cab: Celdas = tuple(CAB)) -> Path:
    escribir_libro(ruta, [cab, *filas], m.PESTANA_OPERACIONES)
    return ruta


# ------------------------------------------------------------------------- el criterio real
def criterio(m: ModuleType, **cambio: Any) -> Any:
    doc = yaml.safe_load((RAIZ / CRITERIO).read_text(encoding="utf-8"))
    return m.criterio_desde_doc({**doc, **cambio}, "1.5", 1000)


def test_el_criterio_real_son_las_cifras_de_adr_0104(m: ModuleType) -> None:
    c = m.cargar_criterio(RAIZ, 1000)
    assert c.instrumento == "USATECHIDXUSD"
    assert (c.comun.margen_puntos, c.comun.husos) == (2000, ("UTC", MADRID))
    assert (c.comun.umbral_decide, c.comun.umbral_otro) == (Decimal("0.80"), Decimal("0.50"))
    assert (c.avisa_por_debajo_de, c.filas_minimas) == (Decimal("0.90"), 20)
    assert (c.libros, c.aciertos_minimo) == (1000, Decimal("0.99"))
    assert (c.filas_sin_vela_maximo, c.semilla, c.spread) == (Decimal("0.10"), 20261222, 1500)


@pytest.mark.parametrize(
    ("cambio", "mensaje"),
    [
        ({"sobra": 1}, "exactamente"),
        ({"control": {"libros": 1000}}, "control"),
        ({"filas_minimas": 0}, "filas_minimas"),
        ({"filas_minimas": True}, "filas_minimas"),
        ({"tolerancia_puntos_del_indice": 2}, "texto decimal"),
        ({"tolerancia_puntos_del_indice": "0.0005"}, "numero entero de unidades"),
        ({"avisa_por_debajo_de": 0.9}, "texto decimal"),
        ({"husos": ["Europe/Madrid", "Europe/London"]}, "uno de los dos"),
        ({"umbral_otro": "0.80"}, "por debajo"),
    ],
)
def test_un_criterio_mal_formado_no_carga(
    m: ModuleType, cambio: dict[str, Any], mensaje: str
) -> None:
    with pytest.raises(m.HusoError, match=mensaje):
        criterio(m, **cambio)


# ------------------------------------------------------------------------ la cuenta, pura
Movido = tuple[str, int]  # (huso, minutos)


class Escenario:
    """n filas llenadas y distintas de julio, con cuantas entran por huso y por minuto movido.

    Las filas van separadas 3 minutos y, cada 20, dos dias: ni un minuto movido ni un desfase fijo
    hace que una caiga en la vela de otra. Toda vela que no es la buena esta en otro nivel, y cada
    una en el suyo."""

    def __init__(
        self,
        n: int,
        dentro: Mapping[Movido, int],
        sin_vela: Mapping[str, int] | None = None,
    ) -> None:
        self.velas: dict[datetime, tuple[int, int] | None] = {}
        self.filas: dict[str, list[dict[str, str | None]]] = {"UTC": [], MADRID: []}
        for i in range(n):
            pared = datetime(2024, 7, 2 + 2 * (i // 20), 12, 3 * (i % 20) + 1, 30)
            entrada = 20_000_000 + 50_000 * i
            for huso in self.filas:
                t = pared.replace(tzinfo=ZoneInfo(huso)).astimezone(UTC)
                self.filas[huso].append(self.fila(t, pared, str(Decimal(entrada) / 1000)))
                for minutos in (-1, 0, 1):
                    if i < dentro.get((huso, minutos), 0):
                        clave = (t + timedelta(minutes=minutos)).replace(second=0)
                        self.velas[clave] = (entrada - 5000, entrada + 5000)
                if i >= n - (sin_vela or {}).get(huso, 0):
                    self.velas[t.replace(second=0)] = None

    @staticmethod
    def fila(t: datetime, pared: datetime, entrada: str, salida: str = "1") -> dict[str, Any]:
        return {
            "_dia": f"{t.astimezone(ZoneInfo(MADRID)):%Y-%m-%d}",
            "_instante_utc": t.isoformat(),
            "dateStart": f"{pared:%Y-%m-%d %H:%M:%S}",
            "entryPrice": entrada,
            "avgClosePrice": salida,
        }

    def medir(self, m: ModuleType, c: Any = None, por: str = "1") -> Any:
        def vela_de(t: datetime) -> Any:
            lejos = 100_000_000 + int(t.timestamp()) // 60 % 100_000 * 10_000
            v = self.velas.get(t, (lejos, lejos))
            return None if v is None else m.Rango(*v, 1000)

        return m.medir_filas(self.filas, vela_de, c or criterio(m), Decimal(por))


def medida_y_avisos(m: ModuleType, e: Escenario) -> tuple[str, str, int]:
    r = e.medir(m)
    return r.veredicto, r.causa, len(m.avisos(r, criterio(m)))


NO = "NO CONCLUYENTE"


@pytest.mark.parametrize(
    ("n", "dentro", "sin_vela", "sale"),
    [
        pytest.param(19, {("UTC", 0): 19}, {}, (NO, "pocas_filas", 0), id="H12"),
        pytest.param(20, {("UTC", 0): 20}, {}, ("UTC", "", 0), id="H13"),
        pytest.param(20, {("UTC", 0): 16, (MADRID, 0): 10}, {}, ("UTC", "", 1), id="H26"),
        pytest.param(99, {("UTC", 0): 79, (MADRID, 0): 20}, {}, (NO, "ninguno_llega", 0), id="H27"),
        pytest.param(100, {("UTC", 0): 100, (MADRID, 0): 49}, {}, ("UTC", "", 0), id="H28-49"),
        pytest.param(
            100, {("UTC", 0): 100, (MADRID, 0): 51}, {}, (NO, "los_dos_altos", 0), id="H28-51"
        ),
        pytest.param(
            100, {("UTC", 0): 100, (MADRID, 0): 100}, {}, (NO, "los_dos_altos", 0), id="H28-100"
        ),
        pytest.param(
            20, {("UTC", 0): 16, (MADRID, 0): 11}, {}, (NO, "los_dos_altos", 0), id="H28-80"
        ),
        pytest.param(40, {(MADRID, 0): 40}, {}, (MADRID, "", 0), id="H29"),
        pytest.param(
            20, {("UTC", 0): 15, ("UTC", 1): 16}, {}, (NO, "un_minuto_movido", 0), id="H31-16"
        ),
        pytest.param(
            20, {("UTC", 0): 15, (MADRID, -1): 16}, {}, (NO, "un_minuto_movido", 0), id="H31-otro"
        ),
        pytest.param(
            20, {("UTC", 0): 15, ("UTC", 1): 15}, {}, (NO, "ninguno_llega", 0), id="H31-15"
        ),
        pytest.param(20, {("UTC", 0): 18}, {}, ("UTC", "", 0), id="H32-90"),
        pytest.param(99, {("UTC", 0): 89}, {}, ("UTC", "", 1), id="H32-89"),
        pytest.param(20, {("UTC", 0): 19, ("UTC", -1): 19}, {}, ("UTC", "", 0), id="H33"),
        pytest.param(20, {("UTC", 0): 16, ("UTC", -1): 20}, {}, ("UTC", "", 2), id="H34-menos"),
        pytest.param(20, {("UTC", 0): 19, ("UTC", 1): 20}, {}, ("UTC", "", 1), id="H34-mas"),
        pytest.param(
            20,
            {("UTC", 0): 19, ("UTC", 1): 12, (MADRID, 0): 2, (MADRID, 1): 20},
            {},
            ("UTC", "", 0),
            id="H35",
        ),
        pytest.param(20, {("UTC", 0): 20}, {"UTC": 2}, ("UTC", "", 0), id="H36"),
        pytest.param(20, {("UTC", 0): 20}, {"UTC": 3}, (NO, "faltan_velas", 0), id="H37"),
        pytest.param(20, {("UTC", 0): 20}, {MADRID: 3}, ("UTC", "", 0), id="H38"),
        pytest.param(20, {("UTC", 0): 20}, {"UTC": 5}, (NO, "ninguno_llega", 0), id="H39"),
        pytest.param(19, {("UTC", 0): 19, (MADRID, 0): 19}, {}, (NO, "pocas_filas", 0), id="H43"),
        pytest.param(
            20,
            {("UTC", 0): 20, (MADRID, 0): 11, ("UTC", 1): 20},
            {"UTC": 3},
            (NO, "los_dos_altos", 0),
            id="H44",
        ),
    ],
)
def test_el_veredicto_su_causa_y_sus_avisos(
    m: ModuleType,
    n: int,
    dentro: dict[Movido, int],
    sin_vela: dict[str, int],
    sale: tuple[str, str, int],
) -> None:
    assert medida_y_avisos(m, Escenario(n, dentro, sin_vela)) == sale


def test_h12_con_pocas_filas_salen_las_tasas_y_el_diagnostico(m: ModuleType) -> None:
    r = Escenario(19, {("UTC", 0): 19, (MADRID, 0): 2, ("UTC", -1): 3}).medir(m)
    assert r.cuenta == {"UTC": (19, 19, 0), MADRID: (2, 19, 0)}
    assert r.a_un_minuto == {
        ("UTC", -1): (3, 19),
        ("UTC", 1): (0, 19),
        (MADRID, -1): (0, 19),
        (MADRID, 1): (0, 19),
    }
    assert r.fijos == ("UTC+0 19/19",)
    assert r.control == {}


def test_h29_el_diagnostico_ensena_el_desfase_y_no_declara(m: ModuleType) -> None:
    r = Escenario(40, {(MADRID, 0): 40, ("UTC", 0): 4}).medir(m)
    assert (r.veredicto, r.fijos) == (MADRID, ("UTC+2 40/40",))


def test_el_desfase_fijo_en_el_80_justo_y_los_dos_extremos(m: ModuleType) -> None:
    assert Escenario(20, {("UTC", 0): 16}).medir(m).fijos == ("UTC+0 16/20",)
    assert Escenario(20, {("UTC", 0): 15}).medir(m).fijos == ()
    for horas in (-12, 14):
        e = Escenario(20, {("UTC", 0): 20})
        e.velas = {t - timedelta(hours=horas): v for t, v in e.velas.items()}
        assert e.medir(m).fijos == (f"UTC{horas:+d} 20/20",)


def test_h38_al_huso_que_no_sale_le_faltan_velas_y_no_se_prueba(m: ModuleType) -> None:
    r = Escenario(20, {("UTC", 0): 20}, {MADRID: 3}).medir(m)
    assert r.control == {"UTC": 1000, MADRID: None}
    assert (
        "control del mes con el libro en Europe/Madrid: no se prueba, le faltan velas"
        in m.lineas(m.Informe("a" * 64, FORMATO, "x", None, criterio(m), r))
    )


def test_h34_los_avisos_salen_impresos(m: ModuleType) -> None:
    r = Escenario(20, {("UTC", 0): 16, ("UTC", -1): 20}).medir(m)
    impresas = m.lineas(m.Informe("a" * 64, FORMATO, "x", None, criterio(m), r))
    assert [x for x in impresas if x.startswith("AVISO")] == [
        "AVISO, va al informe de la rama de entrada: la tasa del huso que sale queda por debajo "
        "de 0.90",
        "AVISO, va al informe de la rama de entrada: con un minuto de mas o de menos, la tasa del "
        "huso que sale es mas alta",
    ]


@pytest.mark.parametrize(
    ("aciertos", "sin_vela", "sale"),
    [
        pytest.param({"UTC": 990, MADRID: 990}, {}, ("UTC", ""), id="H40-990"),
        pytest.param({"UTC": 989, MADRID: 1000}, {}, (NO, "el_control_falla"), id="H40-989"),
        pytest.param({"UTC": 1000, MADRID: 989}, {}, (NO, "el_control_falla"), id="H41"),
        pytest.param({"UTC": 1000, MADRID: 900}, {"UTC": 3}, (NO, "faltan_velas"), id="H45"),
    ],
)
def test_el_control_b_en_su_borde(
    m: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    aciertos: dict[str, int],
    sin_vela: dict[str, int],
    sale: tuple[str, str],
) -> None:
    monkeypatch.setattr(m, "controlar", lambda filas, vela_de, c, huso: aciertos[huso])
    r = Escenario(20, {("UTC", 0): 20}, sin_vela).medir(m)
    assert (r.veredicto, r.causa) == sale


# ------------------------------------------------------------------- el control b), por dentro
def _para_controlar(
    m: ModuleType, buenas: tuple[int, int], otras: tuple[int, int], sin_vela: int = 0
) -> tuple[list[Any], Any]:
    """20 filas; la vela de cada una con UTC es `buenas` y con Madrid, `otras`."""
    filas, velas = [], {}
    for i in range(20):
        t = datetime(2024, 7, 2, 12, i, tzinfo=UTC)
        u = t - timedelta(hours=2)
        filas.append(m.Fila({"UTC": t, MADRID: u}, Decimal(1)))
        if i >= sin_vela:
            velas[t] = m.Rango(*buenas, 1000)
        velas[u] = m.Rango(*otras, 1000)
    return filas, velas.get


def test_el_control_acierta_si_las_velas_distinguen_los_dos_husos(m: ModuleType) -> None:
    filas, vela_de = _para_controlar(m, (20_000_000, 20_010_000), (21_000_000, 21_010_000))
    assert m.controlar(filas, vela_de, criterio(m), "UTC") == 1000
    assert m.controlar(filas, vela_de, criterio(m), MADRID) == 1000


def test_el_control_falla_si_las_velas_de_las_dos_horas_se_pisan(m: ModuleType) -> None:
    filas, vela_de = _para_controlar(m, (20_000_000, 20_010_000), (20_000_000, 20_010_000))
    assert m.controlar(filas, vela_de, criterio(m), "UTC") == 0


def test_el_control_pone_el_spread_y_vale_el_peor_de_los_dos_modos(m: ModuleType) -> None:
    """Con un spread mayor que la tolerancia, las compras del borde quedan fuera: la mitad de las
    filas, y la regla no acierta casi nunca, aunque con la entrada dentro de la vela acierte
    siempre."""
    filas, vela_de = _para_controlar(m, (20_000_000, 20_010_000), (21_000_000, 21_010_000))
    ancho = replace(criterio(m), spread=2001)
    assert m.controlar(filas, vela_de, ancho, "UTC") < 100
    assert m.controlar(filas, vela_de, replace(ancho, spread=2000), "UTC") == 1000


def test_el_control_mira_tambien_el_borde_de_abajo(m: ModuleType) -> None:
    """La vela de la otra hora toca solo el borde de abajo: con la entrada repartida por la vela
    entra 1 de cada 5 filas, y en el borde, la mitad, que ya pasa del 50 % muchas veces."""
    filas, vela_de = _para_controlar(m, (20_000_000, 20_010_000), (19_990_000, 19_998_000))
    aciertos = m.controlar(filas, vela_de, criterio(m), "UTC")
    assert 200 < aciertos < 800
    # H42: con la semilla del yaml sale siempre lo mismo, y con otra no
    assert m.controlar(filas, vela_de, criterio(m), "UTC") == aciertos
    otra = replace(criterio(m), semilla=1)
    assert m.controlar(filas, vela_de, otra, "UTC") != aciertos


def test_el_control_mira_tambien_la_entrada_dentro_de_la_vela(m: ModuleType) -> None:
    """La vela de la otra hora cae en medio de la buena: en los bordes no se pisan, y dentro si."""
    filas, vela_de = _para_controlar(m, (20_000_000, 20_010_000), (20_003_000, 20_007_000))
    assert m.controlar(filas, vela_de, criterio(m), "UTC") < 100


def test_en_el_control_una_fila_sin_vela_cuenta_como_fuera(m: ModuleType) -> None:
    buenas, otras = (20_000_000, 20_010_000), (21_000_000, 21_010_000)
    filas, vela_de = _para_controlar(m, buenas, otras, sin_vela=4)
    assert m.controlar(filas, vela_de, criterio(m), "UTC") == 1000  # 16 de 20, el 80 % justo
    filas, vela_de = _para_controlar(m, buenas, otras, sin_vela=5)
    assert m.controlar(filas, vela_de, criterio(m), "UTC") == 0


# --------------------------------------------------------------------------- que filas cuentan
def test_h14_una_operacion_en_varias_filas_cuenta_una_vez(m: ModuleType) -> None:
    e = Escenario(10, {("UTC", 0): 10})
    for huso, filas in e.filas.items():
        # la misma entrada, escrita con otro numero de ceros (G11)
        otras = [{**f, "entryPrice": f"{f['entryPrice']}.00", "avgClosePrice": "2"} for f in filas]
        e.filas[huso] = [*filas, *otras, *filas]
    r = e.medir(m)
    assert (r.causa, r.filas, r.repetidas, r.sin_llenar) == ("pocas_filas", 10, 20, 0)


def test_dos_operaciones_del_mismo_minuto_no_son_una_repetida(m: ModuleType) -> None:
    e = Escenario(20, {("UTC", 0): 20})
    for filas in e.filas.values():
        filas.append({**filas[0], "entryPrice": "20000.5"})
    r = e.medir(m)
    assert (r.veredicto, r.filas, r.repetidas) == ("UTC", 21, 0)


@pytest.mark.parametrize("vacia", ["", "0", "0.00", "  ", None])
def test_h15_h16_h17_las_sin_llenar_no_cuentan(m: ModuleType, vacia: str | None) -> None:
    e = Escenario(40, {("UTC", 0): 40})
    for huso, filas in e.filas.items():
        fuera = [
            {**f, "entryPrice": "90000", "avgClosePrice": vacia, "pnl": "150"} for f in filas[:9]
        ]
        # H17: una sin llenar con la hora y la entrada de otra llenada, delante de ella
        e.filas[huso] = [{**filas[0], "avgClosePrice": vacia}, *fuera, *filas]
    r = e.medir(m)
    assert (r.veredicto, r.filas, r.sin_llenar, r.repetidas) == ("UTC", 40, 10, 0)


def test_g19_una_salida_ilegible_no_es_una_sin_llenar(m: ModuleType) -> None:
    e = Escenario(20, {("UTC", 0): 20})
    for filas in e.filas.values():
        filas[0]["avgClosePrice"] = "abc"
    r = e.medir(m)
    assert (r.veredicto, r.filas, r.sin_llenar) == ("UTC", 20, 0)


def test_h18_sin_entrada_numerica(m: ModuleType) -> None:
    e = Escenario(22, {("UTC", 0): 22})
    for filas in e.filas.values():
        for f, entrada in zip(filas, ("", "abc", "NaN"), strict=False):
            f["entryPrice"] = entrada
    r = e.medir(m)
    assert (r.causa, r.filas, r.sin_entrada) == ("pocas_filas", 19, 3)


@pytest.mark.parametrize("rara", ["2_0000", "1e999999999", "Infinity"])
def test_un_numero_que_el_comando_de_la_premisa_no_lee_tampoco_se_mide(
    m: ModuleType, rara: str
) -> None:
    e = Escenario(21, {("UTC", 0): 21})
    for filas in e.filas.values():
        filas[0]["entryPrice"] = rara
    r = e.medir(m)
    assert (r.veredicto, r.filas, r.sin_entrada) == ("UTC", 20, 1)
    assert m.numero_de("1.94E+04") == 19400


def test_comparables_no_mide_lo_que_no_es_finito(m: ModuleType) -> None:
    t = datetime(2024, 7, 10, 10, 15, tzinfo=UTC)
    fila = Escenario.fila(t, t, "NaN")
    c = m.comparables({"UTC": [fila], MADRID: [fila]}, ("UTC", MADRID))
    assert (c.filas, c.sin_entrada) == ([], 1)


def test_h21_un_sabado_sin_vela_cuenta_en_el_total(m: ModuleType) -> None:
    r = Escenario(40, {("UTC", 0): 40}, {"UTC": 2, MADRID: 2}).medir(m)
    assert (r.veredicto, r.cuenta["UTC"]) == ("UTC", (38, 40, 2))


def test_h21_las_filas_del_sabado_se_piden_al_lector(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A las 2:00 no hay ninguna vela inventada, ni con un huso ni con el otro."""
    sabado: list[Celdas] = [[f"2024-07-06 02:0{n}:30", "20000", "1"] for n in range(2)]
    libro = libro_de(m, tmp_path / "libro.xlsx", [*filas_en(UTC), *sabado])
    assert lanzar(m, *base, libro) == 0
    assert "UTC: 40/42 = 95.2 % (2 sin vela)" in capsys.readouterr().out.splitlines()


def test_h22_h23_h24_el_limite_de_la_vela(m: ModuleType) -> None:
    def dentro(entrada: str) -> int:
        t = datetime(2024, 7, 10, 10, 15, 59, tzinfo=UTC)
        fila = Escenario.fila(t, t, entrada)
        velas = {t.replace(second=0): m.Rango(20_000_000, 20_010_000, 1000)}
        r = m.medir_filas({"UTC": [fila], MADRID: [fila]}, velas.get, criterio(m), Decimal(1))
        return int(r.cuenta["UTC"][0])

    assert [dentro(e) for e in ("20012.000", "19998.000")] == [1, 1]
    assert [dentro(e) for e in ("20012.001", "19997.999")] == [0, 0]
    # G16: `medir` corta los decimales, y media unidad cuenta por arriba y no por abajo
    assert [dentro(e) for e in ("20012.0005", "19997.9995")] == [1, 0]


def test_h25_la_escala_de_los_precios(m: ModuleType) -> None:
    e = Escenario(40, {("UTC", 0): 40})
    for filas in e.filas.values():
        for f in filas:
            f["entryPrice"] = str(Decimal(str(f["entryPrice"])) * 10)
    assert e.medir(m).causa == "ninguno_llega"
    assert e.medir(m, por="10").veredicto == "UTC"


# --------------------------------------------------------------------- de punta a punta
def test_la_base_y_h42_h48(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, dataset = base
    antes = (repo / LIBROS).read_bytes()
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC))
    assert lanzar(m, repo, dataset, libro) == 0
    salida = capsys.readouterr().out
    assert salida.splitlines() == [
        f"LIBRO: {m.sha256_de(libro)[:12]}... formato {FORMATO!r}",
        "CRITERIO: knowledge/corpus/criterio_huso_nas100.yaml (margen 2000 unidades; decide >= "
        "0.80 y el otro <= 0.50; minimo 20 filas)",
        f"DATASET: {dataset}",
        "FILAS comparables: 40; sin llenar: 0; repetidas: 0; sin entrada numerica: 0; descartadas "
        "por frontera de dia: no",
        "UTC: 40/40 = 100.0 % (0 sin vela)",
        "Europe/Madrid: 0/40 = 0.0 % (0 sin vela)",
        "diagnostico, no declara: UTC con un minuto de menos: 0/40 = 0.0 %",
        "diagnostico, no declara: UTC con un minuto de mas: 0/40 = 0.0 %",
        "diagnostico, no declara: Europe/Madrid con un minuto de menos: 0/40 = 0.0 %",
        "diagnostico, no declara: Europe/Madrid con un minuto de mas: 0/40 = 0.0 %",
        "diagnostico, no declara: desfases fijos que llegan a 0.80: UTC+0 40/40",
        "control del mes con el libro en UTC: acierta 1000/1000 = 100.0 %",
        "control del mes con el libro en Europe/Madrid: acierta 1000/1000 = 100.0 %",
        "== VEREDICTO (ADR-0104): UTC",
        "== Vale solo si el control a) tambien ha salido: el libro de EURUSD ya declarado, con "
        "scripts/huso_por_velas.py (ADR-0104, punto 6)",
    ]
    assert libro.with_suffix(".txt").read_bytes() == salida.encode("utf-8")
    assert lanzar(m, repo, dataset, libro) == 0  # H42: la misma salida
    assert capsys.readouterr().out == salida
    # H48: ni una fecha, ni una hora, ni un precio; y libros.yaml no se toca
    for fila in filas_en(UTC):
        for celda in fila:
            assert celda is not None and celda not in salida
    assert "2024" not in salida.replace(dataset, "") and (repo / LIBROS).read_bytes() == antes


@pytest.mark.parametrize(
    ("huso", "codigo", "veredicto", "fijos"),
    [
        pytest.param(ZoneInfo(MADRID), 0, "Europe/Madrid", "UTC+2 40/40", id="H29"),
        pytest.param(
            ZoneInfo("America/New_York"),
            3,
            "NO CONCLUYENTE (ninguno_llega: ningun huso llega al umbral)",
            "UTC-4 40/40",
            id="H30-NY",
        ),
        pytest.param(
            ZoneInfo("Etc/GMT-1"),
            3,
            "NO CONCLUYENTE (ninguno_llega: ningun huso llega al umbral)",
            "UTC+1 40/40",
            id="H30-UTC+1",
        ),
    ],
)
def test_un_libro_en_otro_huso(
    m: ModuleType,
    base: tuple[Path, str],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    huso: ZoneInfo,
    codigo: int,
    veredicto: str,
    fijos: str,
) -> None:
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(huso))
    assert lanzar(m, *base, libro) == codigo
    salida = capsys.readouterr().out
    assert f"== VEREDICTO (ADR-0104): {veredicto}\n" in salida
    assert f"desfases fijos que llegan a 0.80: {fijos}\n" in salida
    assert ("== Vale solo si" in salida) == (codigo == 0)


def test_h11_un_libro_vacio(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    libro = libro_de(m, tmp_path / "libro.xlsx", [])
    assert lanzar(m, *base, libro) == 3
    salida = capsys.readouterr().out
    assert "FILAS comparables: 0;" in salida and "%" not in salida and "diagnostico" not in salida
    assert "NO CONCLUYENTE (pocas_filas" in salida and "== Vale solo si" not in salida


def test_cada_causa_se_explica_con_su_texto(m: ModuleType) -> None:
    for causa, trozo in {
        "pocas_filas": "menos filas comparables",
        "los_dos_altos": "no distingue",
        "un_minuto_movido": "con un minuto de mas o de menos si",
        "ninguno_llega": "ningun huso llega",
        "faltan_velas": "le falta la vela",
        "el_control_falla": "entradas inventadas",
    }.items():
        assert [c for c, texto in m.CAUSAS.items() if trozo in texto] == [causa]


def test_h19_h20_la_frontera_de_dia(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    buenas = filas_en(UTC, 20)

    def recuento(*fechas: str) -> str:
        filas = [*buenas, *([f, "20000", "1"] for f in fechas)]
        assert lanzar(m, *base, libro_de(m, tmp_path / "libro.xlsx", filas)) == 0
        return capsys.readouterr().out.splitlines()[3]

    si = "FILAS comparables: 20; sin llenar: 0; repetidas: 0; sin entrada numerica: 0; "
    si += "descartadas por frontera de dia: si"
    assert recuento("2024-07-10 22:30:00") == si
    assert recuento("2024-07-31 22:30:00") == si
    assert recuento("2024-06-30 22:30:00") == si
    assert recuento("2024-08-05 10:00:00") == si[:-2] + "no"


def test_g18_una_sin_llenar_que_solo_sale_con_un_huso_se_cuenta_una_vez(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mas: list[Celdas] = [["2024-07-31 22:30:00", "20000", ""], ["2024-06-30 22:30:00", "20000", ""]]
    libro = libro_de(m, tmp_path / "libro.xlsx", [*filas_en(UTC, 20), *mas])
    assert lanzar(m, *base, libro) == 0
    assert "sin llenar: 2; repetidas: 0" in capsys.readouterr().out


def test_h25_precios_por_diez(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC, por=10))
    assert lanzar(m, *base, libro) == 3
    assert "(ninguno_llega" in capsys.readouterr().out
    assert lanzar(m, *base, libro, por="10") == 0
    capsys.readouterr()
    # las mismas velas, congeladas con una escala diez veces menor
    repo = repo_en(tmp_path)
    libro = libro_de(m, tmp_path / "bueno.xlsx", filas_en(UTC))
    assert lanzar(m, repo, congelar_en(repo, dia_inventado, escala=100), libro) == 3
    assert "(ninguno_llega" in capsys.readouterr().out


def test_h46_h47_un_libro_ya_declarado(
    m: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, dia_inventado)
    bueno = libro_de(m, tmp_path / "bueno.xlsx", filas_en(UTC))
    otro = libro_de(m, tmp_path / "otro.xlsx", filas_en(ZoneInfo(MADRID)))
    corto = libro_de(m, tmp_path / "corto.xlsx", filas_en(UTC, 19))
    _declarar(repo, bueno, otro, corto, formato=FORMATO, huso="UTC")
    for libro, codigo, veredicto, ultima in (
        (bueno, 0, "UTC", "== YA DECLARADO: UTC -> COINCIDE"),
        (otro, 3, MADRID, "== YA DECLARADO: UTC -> NO COINCIDE: se para"),
        (corto, 3, f"{NO} (pocas_filas", "== YA DECLARADO: UTC -> NO COINCIDE: se para"),
    ):
        assert lanzar(m, repo, dataset, libro) == codigo
        salida = capsys.readouterr().out
        assert f"== VEREDICTO (ADR-0104): {veredicto}" in salida
        assert salida.splitlines()[-1] == ultima
    assert lanzar(m, repo, dataset, bueno, formato="AAAA/MM/DD HH:MM:SS") == 1
    assert "no es el declarado" in capsys.readouterr().err


def test_un_libro_declarado_con_dos_lecturas_no_se_mide(
    m: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, dia_inventado)
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC))
    _declarar(repo, libro, formato=FORMATO, huso="UTC")
    doc = yaml.safe_load((repo / LIBROS).read_text(encoding="utf-8"))
    (entrada,) = doc["libros"].values()
    entrada["lecturas"].append({"formato": "AAAA/MM/DD HH:MM:SS", "huso": "UTC"})
    (repo / LIBROS).write_text(yaml.safe_dump(doc), encoding="utf-8")
    assert "mas de una lectura" in _error(m, capsys, repo, dataset, libro)


def test_la_salida_es_un_fichero_nuevo_en_una_carpeta_que_existe(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """La ultima `--salida` manda: ni se pisa el libro ni otra salida, y se dice sin medir."""
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC))
    antes, vieja = libro.read_bytes(), tmp_path / "vieja.txt"
    vieja.write_text("otra corrida", encoding="utf-8")
    for salida in (libro, vieja, tmp_path / "no-esta" / "s.txt"):
        assert lanzar(m, *base, libro, "--salida", str(salida)) == 1
        impreso = capsys.readouterr()
        assert impreso.out == "" and "fichero nuevo" in impreso.err
    assert libro.read_bytes() == antes and vieja.read_text(encoding="utf-8") == "otra corrida"


def test_un_fallo_al_escribir_la_salida_se_dice(
    m: ModuleType,
    base: tuple[Path, str],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC))

    def lleno(*_: Any, **__: Any) -> int:
        raise OSError("disco lleno")

    monkeypatch.setattr(Path, "write_text", lleno)
    assert "disco lleno" in _error(m, capsys, *base, libro)


def test_h16_h48_el_resultado_en_usd_no_sale(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """El libro si trae la columna, y una posicion abierta con resultado queda fuera."""
    filas = [[*f, "616.61"] for f in filas_en(UTC)]
    filas[0][2] = ""
    libro = libro_de(m, tmp_path / "libro.xlsx", filas, [*CAB, "resultado"])
    assert lanzar(m, *base, libro) == 0
    salida = capsys.readouterr().out
    assert "FILAS comparables: 39; sin llenar: 1;" in salida and "616" not in salida


def test_la_pestana_se_puede_decir(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    libro = tmp_path / "libro.xlsx"
    escribir_libro(libro, [CAB, *filas_en(UTC)], "Analytics")
    assert lanzar(m, *base, libro) == 1
    assert "== VEREDICTO" not in capsys.readouterr().out
    assert lanzar(m, *base, libro, "--pestana", "Analytics") == 0


# ------------------------------------------------------------------ lo que no se puede medir
def _error(m: ModuleType, capsys: pytest.CaptureFixture[str], *args: Any, **kw: Any) -> str:
    assert lanzar(m, *args, **kw) == 1
    salida = capsys.readouterr()
    assert salida.out == "" and salida.err.startswith("ERROR: ")
    assert not args[2].with_suffix(".txt").exists(), "con un error no se escribe la salida"
    return salida.err


@pytest.mark.parametrize(
    ("mes", "desde", "hasta"),
    [
        pytest.param("2024-10", "2024-09-30", "2024-10-31", id="H01"),
        pytest.param("2024-03", "2024-02-29", "2024-03-31", id="H02"),
    ],
)
def test_un_mes_con_cambio_de_hora_no_se_mide(
    m: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    mes: str,
    desde: str,
    hasta: str,
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)], desde, hasta)
    # el libro no existe: si se abriera, el error seria otro
    err = _error(m, capsys, repo, dataset, tmp_path / "no-esta.xlsx", mes=mes)
    assert "cambia la distancia entre los dos husos" in err


@pytest.mark.parametrize(
    ("desde", "hasta", "simbolo", "escala", "mensaje"),
    [
        pytest.param("2024-07-01", "2024-07-31", "USATECHIDXUSD", 1000, "no empieza", id="H03"),
        pytest.param("2024-06-29", "2024-07-31", "USATECHIDXUSD", 1000, "no empieza", id="H04"),
        pytest.param("2024-06-30", "2024-07-30", "USATECHIDXUSD", 1000, "no cubre", id="H05"),
        pytest.param("2024-06-30", "2024-07-31", "EURUSD", 1000, "no es de USATECH", id="H06"),
        pytest.param(
            "2024-06-30", "2024-07-31", "USATECHIDXUSD", 1, "numero entero de unidades", id="H07"
        ),
    ],
)
def test_un_dataset_que_no_vale(
    m: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    desde: str,
    hasta: str,
    simbolo: str,
    escala: int,
    mensaje: str,
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)], desde, hasta, escala, simbolo)
    assert mensaje in _error(m, capsys, repo, dataset, tmp_path / "no-esta.xlsx")


def test_h05_un_dataset_que_acaba_despues_vale(m: ModuleType, tmp_path: Path) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, dia_inventado, hasta="2024-08-05")
    libro = libro_de(m, tmp_path / "libro.xlsx", filas_en(UTC))
    assert lanzar(m, repo, dataset, libro) == 0


def test_un_libros_yaml_roto_se_dice_sin_abrir_el_libro(
    m: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)])
    (repo / LIBROS).write_text("libros: [", encoding="utf-8")
    err = _error(m, capsys, repo, dataset, tmp_path / "no-esta.xlsx")
    assert "no se puede abrir" not in err


@pytest.mark.parametrize("cambio", [{"avisa_por_debajo_de": None}, {"sobra": 1}])
def test_h08_el_yaml_con_sus_claves_exactas(
    m: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], cambio: dict[str, Any]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)])
    doc = yaml.safe_load((repo / CRITERIO).read_text(encoding="utf-8")) | cambio
    doc = {k: v for k, v in doc.items() if v is not None}
    (repo / CRITERIO).write_text(yaml.safe_dump(doc), encoding="utf-8")
    assert "exactamente" in _error(m, capsys, repo, dataset, tmp_path / "no-esta.xlsx")


def test_h09_lo_que_el_lector_no_lee(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    filas = filas_en(UTC)
    filas[3] = ["2024/07/04 10:03:30", *filas[3][1:]]
    err = _error(m, capsys, *base, libro_de(m, tmp_path / "a.xlsx", filas))
    assert "2024/07/04" not in err and "10:03" not in err
    sin_salida = [f[:2] for f in filas_en(UTC)]
    err = _error(m, capsys, *base, libro_de(m, tmp_path / "b.xlsx", sin_salida, CAB[:2]))
    assert "avgClosePrice" in err


@pytest.mark.parametrize("extrema", ["0001-01-01 00:00:00", "9999-12-31 23:59:59"])
def test_una_fecha_que_no_cabe_en_el_calendario(
    m: ModuleType,
    base: tuple[Path, str],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    extrema: str,
) -> None:
    libro = libro_de(m, tmp_path / "a.xlsx", [*filas_en(UTC), [extrema, "20000", "1"]])
    err = _error(m, capsys, *base, libro)
    assert "no cabe en el calendario" in err and extrema[:4] not in err


def test_un_fichero_que_el_lector_leeria_mal_no_se_mide(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Una columna repetida: el lector coge una sin decirlo. No se gasta otra exportacion."""
    cab = [*CAB, "entryPrice"]
    libro = libro_de(m, tmp_path / "a.xlsx", [[*f, "1"] for f in filas_en(UTC)], cab)
    err = _error(m, capsys, *base, libro)
    assert "Se arregla el lector" in err and "repetida" in err
    roto = tmp_path / "b.xlsx"
    roto.write_bytes(b"esto no es un xlsx")
    assert "no es un xlsx" in _error(m, capsys, *base, roto)
    assert "no se puede abrir" in _error(m, capsys, *base, tmp_path / "no-esta.xlsx")


@pytest.mark.parametrize(
    "mal",
    [
        {"mes": "2024-13"},
        {"mes": "2024-7"},
        {"mes": "0001-01"},
        {"por": "0"},
        {"por": "-1"},
        {"por": "abc"},
        {"por": "3"},
        {"por": "20"},
        {"formato": "DD/MM/AAAA"},
    ],
)
def test_h10_un_argumento_mal_escrito(
    m: ModuleType, base: tuple[Path, str], tmp_path: Path, mal: dict[str, str]
) -> None:
    with pytest.raises(SystemExit) as exc:
        lanzar(m, *base, tmp_path / "no-esta.xlsx", **mal)  # type: ignore[arg-type]
    assert exc.value.code == 2


@pytest.mark.parametrize("texto", ["1", "10", "100", "0.1", "0.01", "1.0"])
def test_g7_las_potencias_de_diez(m: ModuleType, texto: str) -> None:
    assert m.potencia_de_diez(texto) == Decimal(texto)
