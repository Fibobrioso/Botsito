"""Las comprobaciones con velas de NAS100 (`scripts/velas_nas100.py`; PREMISA-NASDAQ-FRASES.md, F8;
rama `trabajo/huso-libro-nas100`), sobre libros y velas INVENTADOS.

El id de cada caso (E, S y P) es el de su fila en `docs/validation/HUSO-LIBRO-NAS100-MATRIZ.md`.
E01 y S01, con las velas publicas de 2023, se corrieron a mano: su salida esta en el informe.
"""

from __future__ import annotations

import lzma
from collections.abc import Callable, Sequence
from datetime import date
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from botsito.data.dataset import buscar_manifiesto, cargar_manifiesto
from botsito.data.dukascopy import DescargaError
from tests.contract.test_ingesta import _declarar
from tests.unit.test_huso_nas100 import (
    FORMATO,
    LIBROS,
    MES,
    RAIZ,
    REG,
    Celdas,
    cargar,
    congelar_en,
    escribir_libro,
    repo_en,
)

Velas = Callable[[date], Sequence[tuple[int, int, int]] | None]


@pytest.fixture(scope="module")
def v() -> ModuleType:
    for nombre in ("medir_premisa_nasdaq", "huso_nas100"):
        cargar(nombre)
    return cargar("velas_nas100")


# --------------------------------------------------------------------------------- escala
def _bi5(*precios: int, planas: int = 0) -> bytes:
    """Una vela por precio, y detras las planas sin volumen a 1."""
    regs = [REG.pack(60 * i, p, p, p, p, 1.0) for i, p in enumerate(precios)]
    regs += [REG.pack(60 * (len(precios) + i), 1, 1, 1, 1, 0.0) for i in range(planas)]
    return lzma.compress(b"".join(regs))


def _escala(
    v: ModuleType,
    carpeta: Path,
    cuerpo: bytes | None,
    *mas: str,
    descarga: Callable[[str], bytes | None] | None = None,
    raiz: Path = RAIZ,
) -> int:
    def nunca(url: str) -> bytes | None:
        raise AssertionError("no se pide nada a la red")

    if cuerpo is not None:
        (carpeta / "USATECHIDXUSD").mkdir(exist_ok=True)
        (carpeta / "USATECHIDXUSD" / "2024-07-10.bi5").write_bytes(cuerpo)
    argv = ["escala", "--carpeta", str(carpeta), "--dia", "2024-07-10", "--raiz", str(raiz), *mas]
    codigo = v.main(argv, descarga or nunca)
    assert isinstance(codigo, int)
    return codigo


@pytest.mark.parametrize(
    ("cuerpo", "escala"),
    [
        pytest.param(_bi5(15_457_000), 1000, id="E01"),
        pytest.param(_bi5(10_000_000), 1000, id="E02-abajo"),
        pytest.param(_bi5(40_000_000), 1000, id="E02-arriba"),
        pytest.param(_bi5(20_000), 1, id="escala-1"),
        pytest.param(_bi5(200_000), 10, id="escala-10"),
        pytest.param(_bi5(*[20_000_000] * 60, planas=600), 1000, id="E05"),
        pytest.param(_bi5(1, 20_000_000, 200_000_000), 1000, id="la-mediana"),
    ],
)
def test_la_escala(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], cuerpo: bytes, escala: int
) -> None:
    assert _escala(v, tmp_path, cuerpo) == 0
    assert capsys.readouterr().out.splitlines()[-1] == f"ESCALA: {escala}"


@pytest.mark.parametrize(
    ("cuerpo", "mensaje"),
    [
        pytest.param(_bi5(9_999_999), "ninguna potencia", id="E03-abajo"),
        pytest.param(_bi5(40_000_001), "ninguna potencia", id="E03-arriba"),
        pytest.param(_bi5(2_000), "ninguna potencia", id="E04"),
        pytest.param(_bi5(planas=600), "ninguna vela con mercado", id="E06-planas"),
        pytest.param(b"", "ninguna vela con mercado", id="E06-vacio"),
        pytest.param(b"esto no es LZMA", "LZMA", id="E06-roto"),
        pytest.param(None, "--bajar", id="E07"),
    ],
)
def test_sin_escala_se_para(
    v: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    cuerpo: bytes | None,
    mensaje: str,
) -> None:
    assert _escala(v, tmp_path, cuerpo) == 1
    salida = capsys.readouterr()
    assert salida.out == "" and mensaje in salida.err


def test_e08_bajar_una_vez(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    pedidas = []
    repo = repo_en(tmp_path)

    def descarga(url: str) -> bytes | None:
        pedidas.append(url)
        return _bi5(20_000_000)

    for _ in range(2):
        assert _escala(v, tmp_path, None, "--bajar", descarga=descarga, raiz=repo) == 0
        assert capsys.readouterr().out.splitlines()[-1] == "ESCALA: 1000"
    assert len(pedidas) == 1 and "USATECHIDXUSD/2024/06/10/" in pedidas[0]
    assert (tmp_path / "USATECHIDXUSD" / "2024-07-10.bi5").is_file()
    assert not (repo / "data").exists()  # ni un manifiesto


def test_e09_bajar_lo_que_no_esta(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def falla(url: str) -> bytes | None:
        raise DescargaError("503 tras los reintentos")

    assert _escala(v, tmp_path, None, "--bajar", descarga=falla) == 1
    marca = tmp_path / "USATECHIDXUSD" / "2024-07-10.404"
    assert not marca.exists() and not marca.with_suffix(".bi5").exists()
    assert _escala(v, tmp_path, None, "--bajar", descarga=lambda url: None) == 1
    assert "no tiene ese dia" in capsys.readouterr().err
    assert marca.is_file()
    assert _escala(v, tmp_path, None, "--bajar") == 1  # la marca: no se vuelve a pedir


# ------------------------------------------------------------------------- dias-sin-velas
def _sin_velas(v: ModuleType, repo: Path, dataset: str, mes: str = MES) -> int:
    codigo = v.main(["dias-sin-velas", "--dataset", dataset, "--mes", mes, "--raiz", str(repo)])
    assert isinstance(codigo, int)
    return codigo


def _dias(salida: str) -> tuple[list[str], list[str], list[str]]:
    """Las tres listas de la salida: sin velas, ausentes y con el cuerpo vacio."""
    listas: list[list[str]] = []
    for linea in salida.splitlines():
        if linea.startswith(("DIAS", "APARTE")):
            listas.append([])
            assert linea.rsplit(": ", 1)[1].isdigit()
        elif linea.startswith("- "):
            listas[-1].append(linea[2:])
    sin, ausentes, vacios = listas
    return sin, ausentes, vacios


def test_s02_s03_s04_s05_s06_los_dias_sin_velas(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def velas(dia: date) -> list[tuple[int, int, int]] | None:
        if dia in {date(2024, 7, 7), date(2024, 7, 12), date(2024, 7, 13)}:
            return None  # el domingo toca el lunes 8 de Madrid; el sabado 13, ningun laborable
        if dia == date(2024, 7, 16):
            return []
        if dia.weekday() > 4 or dia == date(2024, 7, 17):
            return [(1, 1, 1)] if dia == date(2024, 7, 17) else []
        if dia == date(2024, 7, 4):
            return [(22 * 60 + t, 1, 2) for t in range(15)]  # en Madrid ya es el 5
        return [(600, 1, 2)]

    repo = repo_en(tmp_path)
    assert _sin_velas(v, repo, congelar_en(repo, velas)) == 0
    sin, ausentes, vacios = _dias(capsys.readouterr().out)
    assert sin == ["2024-07-04", "2024-07-12", "2024-07-16"]
    assert ausentes == ["2024-07-07", "2024-07-12"]
    # el domingo 30 de junio y los del mes tocan un lunes en Madrid; los sabados, ninguno
    assert vacios == ["2024-06-30", "2024-07-14", "2024-07-16", "2024-07-21", "2024-07-28"]


def test_s02_ninguno(v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    repo = repo_en(tmp_path)
    assert _sin_velas(v, repo, congelar_en(repo, lambda d: [(600, 1, 2)])) == 0
    salida = capsys.readouterr().out
    assert _dias(salida) == ([], [], [])
    assert "DIAS de lunes a viernes sin ninguna vela, en Europe/Madrid: 0" in salida


def test_s08_solo_el_mes_pedido(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def velas(dia: date) -> list[tuple[int, int, int]] | None:
        return None if dia in {date(2024, 6, 5), date(2024, 8, 5)} else [(600, 1, 2)]

    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, velas, "2024-06-01", "2024-08-31")
    assert _sin_velas(v, repo, dataset) == 0
    assert _dias(capsys.readouterr().out) == ([], [], [])


@pytest.mark.parametrize(
    ("cambio", "mensaje"),
    [
        pytest.param({"desde": "2024-07-01"}, "no cubre", id="S07-desde"),
        pytest.param({"hasta": "2024-07-30"}, "no cubre", id="S07-hasta"),
        pytest.param({"simbolo": "EURUSD"}, "no es de USATECH", id="S10"),
    ],
)
def test_un_dataset_que_no_vale(
    v: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    cambio: dict[str, Any],
    mensaje: str,
) -> None:
    repo = repo_en(tmp_path)
    assert _sin_velas(v, repo, congelar_en(repo, lambda d: [(600, 1, 2)], **cambio)) == 1
    assert mensaje in capsys.readouterr().err


def test_s09_un_csv_que_falta_o_que_cambio(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)])
    manifiesto = cargar_manifiesto(buscar_manifiesto(repo, dataset))
    fichero = repo / "data" / manifiesto["ficheros"][-1]["ruta"]
    fichero.write_bytes(fichero.read_bytes() + b"\n")
    assert _sin_velas(v, repo, dataset) == 1
    fichero.unlink()
    assert _sin_velas(v, repo, dataset) == 1
    assert capsys.readouterr().out == ""


# --------------------------------------------------------------------------------- precios
CAB = ["dateStart", "entryPrice", "initialSL", "avgClosePrice", "dateEnd"]


def _mercado(dia: date) -> list[tuple[int, int, int]]:
    """El mes va de 18.000 a 20.000 puntos."""
    if dia == date(2024, 7, 10):
        return [(600, 18_000_000, 18_001_000), (601, 19_999_000, 20_000_000)]
    return [(600, 19_000_000, 19_010_000)]


@pytest.fixture(scope="module")
def base(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, str]:
    repo = repo_en(tmp_path_factory.mktemp("precios"))
    return repo, congelar_en(repo, _mercado)


def fila(
    n: int,
    entrada: str = "19000",
    stop: str | None = "18980",
    salida: str | None = "19060",
    fin: str | None = "2024-07-15 12:00:00",
) -> Celdas:
    return [f"2024-07-15 10:{n:02d}:30", entrada, stop, salida, fin]


def _precios(
    v: ModuleType,
    base: tuple[Path, str],
    libro: Path,
    filas: Sequence[Celdas],
    *mas: str,
    por: str = "1",
    declarar: bool = True,
    cab: Celdas = tuple(CAB),
    pestana: str | None = None,
    mes: str = MES,
    huso: str = "UTC",
) -> int:
    repo, dataset = base
    escribir_libro(libro, [cab, *filas], pestana or v.PESTANA_OPERACIONES)
    if declarar:
        _declarar(repo, libro, formato=FORMATO, huso=huso)
    argv = ["precios", "--libro", str(libro), "--mes", mes, "--precio-por-punto", por]
    codigo = v.main([*argv, "--dataset", dataset, "--raiz", str(repo), *mas])
    assert isinstance(codigo, int)
    return codigo


def _veinte(*mas: Celdas) -> list[Celdas]:
    return [*(fila(n) for n in range(20)), *mas]


SI: list[str] = []


@pytest.mark.parametrize(
    ("mas", "falla"),
    [
        pytest.param([], SI, id="P01"),
        pytest.param([fila(30, "20200", "20190"), fila(31, "17800", "17790")], SI, id="P02-si"),
        pytest.param(
            [fila(30, "20200.001", "20190"), fila(31, "17799.999", "17790")],
            ["entrada: 2"],
            id="P02-no",
        ),
        pytest.param([fila(30, salida="20200"), fila(31, salida="17800")], SI, id="P03-si"),
        pytest.param(
            [fila(30, salida="20200.001"), fila(31, salida="17799.999")],
            ["salida: 2"],
            id="P03-no",
        ),
        pytest.param([fila(30, salida="25000", fin="2024-08-02 10:00:00")], SI, id="P04"),
        pytest.param(
            [fila(30, salida="25000", fin="2024-07-31 21:59:00")], ["salida: 1"], id="P05-julio"
        ),
        pytest.param([fila(30, salida="25000", fin="2024-07-31 22:00:00")], SI, id="P05-agosto"),
        pytest.param([fila(30, stop="17000")], SI, id="P06-si"),
        pytest.param([fila(30, stop="21000")], SI, id="P06-arriba"),
        pytest.param([fila(30, stop="16999.999")], ["stop: 1"], id="P06-no"),
        pytest.param([fila(30, stop="21000.001")], ["stop: 1"], id="P06-venta"),
        pytest.param([fila(30, stop=""), fila(31, stop="  "), fila(32, stop=None)], SI, id="P07"),
        pytest.param([fila(30, stop="16000")], ["stop: 1"], id="P08"),
        pytest.param([fila(30, stop="17500")], SI, id="P09"),
        pytest.param([fila(30, stop="0")], ["stop: 1"], id="P10"),
        pytest.param([fila(n, "5000", "1", s) for n, s in ((30, ""), (31, "0"))], SI, id="P11"),
        pytest.param(
            [fila(30, "25000", "19000", "25000"), fila(31, "25000", "24990")],
            ["entrada: 2", "salida: 1", "stop: 1"],
            id="P13",
        ),
        pytest.param([fila(30, "25000", "24990")] * 3, ["entrada: 3"], id="P14"),
        pytest.param(
            [fila(30, "abc"), fila(31, salida="abc"), fila(32, stop="abc")],
            ["entrada: 1", "salida: 1", "stop: 1"],
            id="P20",
        ),
        pytest.param(
            [fila(30, salida="19000", fin=""), fila(31, salida="25000", fin=None)],
            ["salida: 1"],
            id="P21",
        ),
    ],
)
def test_las_tres_reglas_de_f8(
    v: ModuleType,
    base: tuple[Path, str],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    mas: list[Celdas],
    falla: list[str],
) -> None:
    assert _precios(v, base, tmp_path / "libro.xlsx", _veinte(*mas)) == (3 if falla else 0)
    _, precios, *resto = capsys.readouterr().out.splitlines()
    resto = [x for x in resto if not x.startswith("AVISO")]
    assert precios == f"PRECIOS: {'no' if falla else 'si'}"
    assert resto == [f"- falla {f} filas" for f in falla]


def test_p01_p21_los_recuentos(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    filas = _veinte(
        fila(30, salida=""),
        fila(31, stop=""),
        fila(32, fin="2024-08-01 10:00:00"),
        fila(33, fin="hoy"),
        fila(34, fin=None),
        fila(35, fin="0001-01-01 00:00:00"),
        fila(36, fin="9999-12-31 23:59:59"),
    )
    assert _precios(v, base, tmp_path / "libro.xlsx", filas) == 0
    assert capsys.readouterr().out.splitlines() == [
        "FILAS llenadas: 26; sin llenar, fuera: 1; sin stop inicial, fuera de la regla del stop: 1;"
        " con la salida en otro mes, fuera de la regla de la salida: 1; sin instante de salida "
        "que valga, miradas como del mes: 4",
        "PRECIOS: si",
        "AVISO: 4 filas llenadas no traen cuando salieron, no se lee o es antes de entrar: el "
        "comando de la premisa para en la primera",
    ]


@pytest.mark.parametrize("huso", ["UTC", "Europe/Madrid"])
@pytest.mark.parametrize(
    "fin",
    [
        "1970-01-01 00:00:00",  # la fecha vacia de otros programas
        "0001-01-01 00:00:00",
        "9999-12-31 23:59:59",
        "2024-06-15 10:00:00",
        "2024-07-15 10:29:59",  # un segundo antes de entrar
    ],
)
def test_una_salida_que_no_dice_su_mes_se_mira(
    v: ModuleType,
    base: tuple[Path, str],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    fin: str,
    huso: str,
) -> None:
    """P23. Una salida fechada antes de su entrada no es de otro mes: su precio se mira igual."""
    mala: Celdas = ["2024-07-15 10:30:00", "19000", "18980", "99999", fin]
    assert _precios(v, base, tmp_path / "libro.xlsx", _veinte(mala), huso=huso) == 3
    lineas = capsys.readouterr().out.splitlines()
    assert "con la salida en otro mes, fuera de la regla de la salida: 0;" in lineas[0]
    assert lineas[2] == "- falla salida: 1 filas" and lineas[3].startswith("AVISO: 1 filas")


def test_salir_en_el_mismo_segundo_vale(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    justa: Celdas = ["2024-07-15 10:30:00", "19000", "18980", "19060", "2024-07-15 10:30:00"]
    assert _precios(v, base, tmp_path / "libro.xlsx", _veinte(justa)) == 0
    assert "AVISO" not in capsys.readouterr().out


def test_las_filas_del_sabado_tambien_se_miran(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    sabado: Celdas = ["2024-07-06 10:00:30", "25000", "24990", "19000", "2024-07-08 10:00:00"]
    assert _precios(v, base, tmp_path / "libro.xlsx", _veinte(sabado)) == 3
    assert capsys.readouterr().out.splitlines()[2:] == ["- falla entrada: 1 filas"]


def test_una_fecha_de_entrada_que_no_cabe_en_el_calendario(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    mala: Celdas = ["0001-01-01 00:00:00", *fila(0)[1:]]
    codigo = _precios(v, base, tmp_path / "libro.xlsx", _veinte(mala))
    assert "no cabe en el calendario" in _error(capsys, codigo)


def test_las_filas_del_mes_son_las_de_huso_operativa(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A las 22:30 UTC del 31 de julio, en Madrid ya es agosto: esa fila no es del mes."""
    de_agosto: Celdas = ["2024-07-31 22:30:00", "25000", "1", "25000", "2024-08-01 10:00:00"]
    assert _precios(v, base, tmp_path / "libro.xlsx", _veinte(de_agosto)) == 0
    assert "FILAS llenadas: 20;" in capsys.readouterr().out


def test_p12_el_libro_entero_por_diez(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    filas = [fila(n, "190000", "189800", "190600") for n in range(20)]
    assert _precios(v, base, tmp_path / "libro.xlsx", filas) == 3
    assert capsys.readouterr().out.splitlines()[2:] == [
        "- falla entrada: 20 filas",
        "- falla salida: 20 filas",
    ]
    assert _precios(v, base, tmp_path / "libro.xlsx", filas, por="10") == 0


@pytest.mark.parametrize(
    ("mes", "desde", "hasta", "la_de_fuera", "entrada"),
    [
        pytest.param(
            "2024-08",
            "2024-07-31",
            "2024-08-31",
            (date(2024, 7, 31), (900, 29_000_000, 30_000_000)),
            "25000",
            id="P15",
        ),
        pytest.param(
            "2024-07",
            "2024-06-30",
            "2024-07-31",
            (date(2024, 7, 31), (1350, 10_000_000, 19_000_000)),
            "12000",
            id="P16",
        ),
    ],
)
def test_las_velas_del_mes_son_las_de_huso_operativa(
    v: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    mes: str,
    desde: str,
    hasta: str,
    la_de_fuera: tuple[date, tuple[int, int, int]],
    entrada: str,
) -> None:
    dia_de_fuera, vela = la_de_fuera

    def velas(dia: date) -> list[tuple[int, int, int]]:
        return [*_mercado(dia), *([vela] if dia == dia_de_fuera else [])]

    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, velas, desde, hasta)
    filas: list[Celdas] = [[f"{mes}-15 10:00:30", entrada, entrada, "19000", f"{mes}-15 12:00:00"]]
    assert _precios(v, (repo, dataset), tmp_path / "libro.xlsx", filas, mes=mes) == 3
    assert capsys.readouterr().out.splitlines()[2:] == ["- falla entrada: 1 filas"]


def _error(capsys: pytest.CaptureFixture[str], codigo: int) -> str:
    salida = capsys.readouterr()
    assert codigo == 1 and salida.out == "" and salida.err.startswith("ERROR: ")
    return salida.err


def test_un_mes_sin_ninguna_vela(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, lambda d: [(600, 1, 2)] if d.month == 6 else [])
    codigo = _precios(v, (repo, dataset), tmp_path / "a.xlsx", [fila(0)])
    assert "ninguna vela" in _error(capsys, codigo)


def test_p17_p19_lo_que_no_se_comprueba(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    codigo = _precios(v, base, tmp_path / "a.xlsx", [fila(0)], declarar=False)
    assert "no esta declarado" in _error(capsys, codigo)
    # y eso se dice antes de mirar el libro por dentro
    cab, libro = [*CAB, "initialSL"], tmp_path / "d.xlsx"
    codigo = _precios(v, base, libro, [[*fila(0), "1"]], declarar=False, cab=cab)
    assert "no esta declarado" in _error(capsys, codigo)
    codigo = _precios(v, base, tmp_path / "b.xlsx", [])
    assert "ninguna fila llenada" in _error(capsys, codigo)
    codigo = _precios(v, base, tmp_path / "c.xlsx", [fila(0, salida=""), fila(1, salida="0")])
    assert "ninguna fila llenada" in _error(capsys, codigo)


@pytest.mark.parametrize("cambio", [{"hasta": "2024-07-30"}, {"simbolo": "EURUSD"}])
def test_p18_un_dataset_que_no_vale(
    v: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], cambio: dict[str, str]
) -> None:
    repo = repo_en(tmp_path)
    dataset = congelar_en(repo, _mercado, **cambio)  # type: ignore[arg-type]
    _error(capsys, _precios(v, (repo, dataset), tmp_path / "a.xlsx", [fila(0)]))


def test_p22_ni_un_precio_ni_una_fecha(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Las centinelas fallan las tres reglas, y P11: una posicion abierta con su resultado en USD,
    que no se lee, queda fuera."""
    libro = tmp_path / "a.xlsx"
    mala = fila(37, "71717.17", "3434.34", "82828.28", "2024-07-15 12:34:56")
    filas = [[*f, "616.61"] for f in _veinte(mala, fila(38, "5000", "1", ""))]
    assert _precios(v, base, libro, filas, cab=[*CAB, "resultado"]) == 3
    antes = (base[0] / LIBROS).read_bytes()
    argv = ["precios", "--libro", str(libro), "--mes", MES, "--precio-por-punto", "1"]
    assert v.main([*argv, "--dataset", base[1], "--raiz", str(base[0])]) == 3
    assert (base[0] / LIBROS).read_bytes() == antes
    salida = capsys.readouterr().out
    assert "FILAS llenadas: 21; sin llenar, fuera: 1;" in salida
    for centinela in ("71717", "3434", "82828", "616", "2024", "10:37", "12:34", "18", "20000"):
        assert centinela not in salida
    fecha_rara: Celdas = ["2024/07/15 10:39:30", *fila(0)[1:]]
    err = _error(capsys, _precios(v, base, tmp_path / "b.xlsx", _veinte(fecha_rara)))
    assert "2024/07" not in err and "10:39" not in err


def test_la_pestana_y_el_fichero_por_dentro(
    v: ModuleType, base: tuple[Path, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    filas = _veinte()
    codigo = _precios(v, base, tmp_path / "a.xlsx", filas, pestana="Analytics")
    _error(capsys, codigo)
    mas = ("--pestana", "Analytics")
    assert _precios(v, base, tmp_path / "a.xlsx", filas, *mas, pestana="Analytics") == 0
    capsys.readouterr()
    repetida = [[*f, "1"] for f in filas]
    codigo = _precios(v, base, tmp_path / "b.xlsx", repetida, cab=[*CAB, "initialSL"])
    assert "Se arregla el lector" in _error(capsys, codigo)


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["escala", "--carpeta", "x", "--dia", "10/07/2024"],
        ["dias-sin-velas", "--dataset", "x", "--mes", "2024-13"],
        ["precios", "--libro", "x", "--mes", MES, "--precio-por-punto", "3", "--dataset", "x"],
    ],
)
def test_un_argumento_mal_escrito(v: ModuleType, argv: list[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        v.main(argv)
    assert exc.value.code == 2
