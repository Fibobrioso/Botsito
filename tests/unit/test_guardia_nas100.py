"""La guardia distingue los libros de NAS100 (ADR-0102), y enero de 2024 se lee solo en su carpeta.

Rama `trabajo/guardia-bloquea` (2026-12-22, docs/validation/GUARDIA-BLOQUEA.md; D5 y D6 de su
encargo, y la tabla del §2 de su anexo). `MESES_DE_DESARROLLO` no distingue el mercado y tiene
2024-01 por el EURUSD, asi que un libro de NAS100 de ese mes se leia al llegar; y lo que espera
fuera del repo se leia de cualquier mes. Lo que se prueba:

- A: la marca en el nombre (`Backtest NAS100 julio 2024`) manda, con su propia lista,
  `MESES_LEGIBLES_NAS100`, que empieza vacia;
- B, el ancla: enero de 2024 sin marca se lee solo en `Backtest enero 2024`;
- C: una carpeta `Backtest...` de 2024 o de NAS100, tambien fuera del repo o en otro sitio de el;
- D6: un libro o un video suelto con la marca en su nombre o en el de su carpeta.

Todo sobre un repo INVENTADO y ficheros falsos en una carpeta temporal: nada del material se abre.
El ultimo test pregunta por la RUTA de tres ficheros reales, sin abrirlos.
"""

from __future__ import annotations

from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml

from .test_guardia_enlaces import _decide, _escribir, _lecturas, _regla, _union
from .test_guardia_enlaces import g as g  # el mismo modulo que los otros tests de la guardia
from .test_guardia_enlaces import repo as repo

RAIZ = Path(__file__).resolve().parents[2]
MAT = "corpus/Estrategia del trader/Material adicional de su operativa"
CUATRO = ("enero", "abril", "julio", "agosto")
VARIANTES = (
    "BACKTEST NAS100 JULIO 2024",
    "backtest nas100 julio 2024",
    "Backtest NAS-100 julio 2024",
    "Backtest NAS_100 julio 2024",
    "Backtest NAS 100 julio 2024",
    "Backtest NASDAQ julio 2024",
    "Backtest US100 julio 2024",
    "Backtest-NAS100-julio-2024",
    "Backtest_NAS100_julio_2024",
    "Backtest julio 2024 NAS100",
    "BacktestNAS100 julio 2024",
    "Backtest USATECHIDXUSD julio 2024",
    "Backtest NDX julio 2024",
    "Backtest USTEC julio 2024",
    "Backtest US Tech 100 julio 2024",
    # Las del ataque (GUARDIA-BLOQUEA.md): el guion largo lo ponen solos Word y el movil.
    "NAS\u2013100 julio 2024",
    "NAS(100) julio 2024",
    "NAS\u200b100 julio 2024",
    "NASD100 julio 2024",
    "NQ julio 2024",
    "NQ1! julio 2024",
    "NDQ julio 2024",
    "NSDQ100 julio 2024",
    "Backte\u0301st NAS100 julio 2024",
    "Back test NAS100 julio 2024",
    "Bactest NAS100 julio 2024",
    "Copia de Backtest NAS100 julio 2024",
)


@pytest.fixture
def fuera(tmp_path: Path) -> Path:
    """El Escritorio inventado. Con su propia carpeta: la de pytest lleva el nombre del test."""
    return tmp_path / "disco" / "Escritorio"


def _abrir(g: ModuleType, monkeypatch: pytest.MonkeyPatch, *meses: str) -> None:
    monkeypatch.setattr(g, "MESES_LEGIBLES_NAS100", meses)


def _fallos(g: ModuleType, repo: Path, casos: list[tuple[Path, str]]) -> list[str]:
    """`(fichero, regla esperada o "pasa")`, por Read, Grep, `cat` y `Get-Content`. Lo crea."""
    fallos = []
    for ruta, esperada in casos:
        if not ruta.exists():
            _escribir(ruta.parent, ruta.name)
        for etiqueta, herramienta, entrada in _lecturas(str(ruta)):
            obtenida = _regla(g, _decide(g, repo, herramienta, entrada))
            if obtenida != esperada:
                fallos.append(f"{etiqueta} · {ruta}: {obtenida} (se esperaba {esperada})")
    return fallos


def _comprobar(g: ModuleType, repo: Path, casos: list[tuple[Path, str]]) -> None:
    fallos = _fallos(g, repo, casos)
    assert not fallos, "\n".join(fallos)


def _de_nas100(base: Path, mes: str, ano: str = "2024") -> list[Path]:
    """Lo que trae una carpeta de NAS100 que se lee cuando su mes esta abierto."""
    carpeta = base / f"Backtest NAS100 {mes} {ano}"
    return [
        carpeta / "grabacion.mp4",
        carpeta / "notas.txt",
        carpeta / f"backtesting-analytics_{mes.upper()}_{ano}.xlsx",
        carpeta / f"operaciones {mes} {ano}.csv",
    ]


# ---------------------------------------------------------------------------- A: la marca
def test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa(g: ModuleType) -> None:
    """1. Cada rama de entrada anade SOLO su mes, y cambia la igualdad en el mismo commit."""
    premisa = yaml.safe_load(
        (RAIZ / "docs" / "plan" / "PREMISA-NASDAQ.yaml").read_text(encoding="utf-8")
    )
    assert g.MESES_LEGIBLES_NAS100 == ()
    assert set(g.MESES_LEGIBLES_NAS100) <= set(premisa["meses"]["lista"])


def test_los_cuatro_meses_con_marca_sin_abrir(g: ModuleType, repo: Path) -> None:
    """2."""
    _comprobar(g, repo, [(p, "R_NAS100") for mes in CUATRO for p in _de_nas100(repo / MAT, mes)])


@pytest.mark.parametrize("carpeta", VARIANTES)
def test_las_variantes_de_la_marca(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch, carpeta: str
) -> None:
    """3. Cada una se reconoce (R_NAS100 y no otra regla), dentro y fuera, y se abre con su mes."""
    sitios = [base / carpeta / n for base in (repo / MAT, fuera) for n in ("video.mp4", "a.txt")]
    _comprobar(g, repo, [(p, "R_NAS100") for p in sitios])
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(p, "pasa") for p in sitios])


@pytest.mark.parametrize(
    "nombre",
    [
        "index.csv",
        "ventanas 100.csv",
        "columnas-100.csv",
        "menus 100.csv",
        "nas.csv",
        "AjusteCostes.csv",
        "status-tech.csv",
        "campus techo.mp4",
    ],
)
def test_lo_que_no_es_la_marca(g: ModuleType, repo: Path, fuera: Path, nombre: str) -> None:
    """3 bis. Un plural en «-nas» seguido de 100, o «index», no es NAS100."""
    _comprobar(g, repo, [(fuera / nombre, "pasa"), (repo / "tests" / nombre, "pasa")])


# ------------------------------------------------------------------------- B: el ancla
def test_enero_de_2024_sin_marca_se_lee_solo_en_su_carpeta(
    g: ModuleType, repo: Path, fuera: Path
) -> None:
    """4."""
    libro = "backtesting-analytics_ENERO_2024.xlsx"
    suya = repo / MAT / "Backtest enero 2024"
    _comprobar(
        g,
        repo,
        [
            (suya / libro, "pasa"),
            (suya / "grabacion.mkv", "pasa"),
            (repo / MAT / "BACKTEST ENERO 2024" / "grabacion.mkv", "pasa"),
            (suya / "captura.png", "R_CAPTURA"),
            (suya / "nasdaq.mp4", "R_NAS100"),  # la marca manda tambien ahi
            (repo / MAT / "Backtest enero 2024 (2)" / libro, "R_NAS100"),
            (repo / MAT / "Backtest enero 2024 nuevo" / "video.mp4", "R_NAS100"),
            (repo / MAT / libro, "R_NAS100"),
            (repo / MAT / "operaciones enero 2024.csv", "R_NAS100"),
            (repo / "para-revisar" / libro, "R_NAS100"),
            (fuera / libro, "R_NAS100"),
        ],
    )


def test_los_otros_meses_sin_marca_se_niegan_aunque_el_mes_este_abierto(
    g: ModuleType, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """5. Hay que renombrar la carpeta: es lo que se quiere."""
    casos = [
        (repo / MAT / f"Backtest {mes} 2024" / nombre, "R_SIN_ABRIR")
        for mes in ("julio", "abril", "agosto")
        for nombre in ("video.mp4", f"backtesting-analytics_{mes.upper()}_2024.xlsx")
    ]
    _comprobar(g, repo, casos)
    _abrir(g, monkeypatch, "2024-07", "2024-04", "2024-08")
    _comprobar(g, repo, casos)


def test_abierto_julio_solo_se_abre_julio(
    g: ModuleType, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """6."""
    _abrir(g, monkeypatch, "2024-07")
    julio = repo / MAT / "Backtest NAS100 julio 2024"
    _comprobar(
        g,
        repo,
        [(p, "pasa") for p in _de_nas100(repo / MAT, "julio")]
        + [(p, "R_NAS100") for m in ("enero", "abril", "agosto") for p in _de_nas100(repo / MAT, m)]
        + [
            (repo / MAT / "Backtest julio 2024" / "video.mp4", "R_SIN_ABRIR"),
            (julio / "backtesting-analytics_ABRIL_2024.xlsx", "R_NAS100"),
            (julio / "grabacion abril 2024.mp4", "R_NAS100"),
            (julio / "Backtest NAS100 abril 2024" / "video.mp4", "R_NAS100"),
            (julio / "libro sin mes.xlsx", "R_NAS100"),
            (julio / "captura.png", "R_CAPTURA"),
            (repo / MAT / "Backtest NAS100 julio de 2024" / "video.mp4", "R_NAS100"),
            (repo / MAT / "Backtest NAS100 July 2024" / "video.mp4", "R_NAS100"),
            (repo / MAT / "Backtest NAS100 2024-07" / "video.mp4", "R_NAS100"),
            (repo / MAT / "Backtest julio NAS100 2024" / "video.mp4", "R_NAS100"),
        ],
    )


def test_una_errata_en_la_marca_se_niega(g: ModuleType, repo: Path) -> None:
    """7. `NAS10` es «sin marca», y sin marca se niega."""
    _comprobar(
        g,
        repo,
        [
            (repo / MAT / "Backtest NAS10 julio 2024" / "video.mp4", "R_SIN_ABRIR"),
            (repo / MAT / "Backtest NAS10 enero 2024" / "video.mp4", "R_NAS100"),
        ],
    )


def test_un_mes_de_desarrollo_de_eurusd_no_abre_el_de_nas100(g: ModuleType, repo: Path) -> None:
    """8."""
    _comprobar(
        g,
        repo,
        [(p, "R_NAS100") for p in _de_nas100(repo / MAT, "enero", "2026")]
        + [(repo / MAT / "Backtest enero 2026" / "video.mp4", "pasa")],
    )


def test_una_carpeta_con_la_marca_que_no_empieza_por_backtest(
    g: ModuleType, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """9."""
    casos = [repo / MAT / "NAS100 julio 2024" / n for n in ("video.mp4", "notas.txt")]
    _comprobar(g, repo, [(p, "R_NAS100") for p in casos])
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(p, "pasa") for p in casos])


def test_una_copia_con_la_estructura_del_material_se_decide_como_dentro(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """10. Fuera del repo, y tambien en otra carpeta del repo."""
    copias = [fuera / "copia" / MAT, repo / "copia" / MAT]
    enero = "Backtest enero 2024"
    _comprobar(
        g,
        repo,
        [(p, "R_NAS100") for c in copias for m in CUATRO for p in _de_nas100(c, m)]
        + [(copias[0] / enero / "video.mp4", "pasa")]
        + [(copias[0] / f"{enero} (2)" / "video.mp4", "R_NAS100")],
    )
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(p, "pasa") for p in _de_nas100(copias[0], "julio")])


# ------------------------------------------------------------- C: fuera del material adicional
def test_una_carpeta_backtest_de_2024_o_de_nas100_fuera_del_material(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """11. En el Escritorio, y en otro sitio del repo."""
    libro = "backtesting-analytics_ENERO_2024.xlsx"
    for base in (fuera, repo / "para-revisar"):
        _comprobar(
            g,
            repo,
            [(p, "R_NAS100") for p in _de_nas100(base, "julio")]
            + [
                (base / "Backtest NAS100 julio 2024" / "foto.png", "R_CAPTURA"),
                (base / "Backtest NAS100 julio 2024" / "dia 1" / "voz.mp4", "R_NAS100"),
                (base / "Backtest julio 2024" / "video.mp4", "R_SIN_ABRIR"),
                (base / "Backtest enero 2024" / "video.mp4", "R_NAS100"),
                (base / "Backtest enero 2024" / libro, "R_NAS100"),
                (base / "backtest-costes-2024" / "video.mp4", "R_SIN_ABRIR"),
                (base / "backtest-costes-2024" / "notas.txt", "R_SIN_ABRIR"),
                (
                    base / "backtest-costes-2024" / "Backtest NAS100 julio 2024" / "v.mp4",
                    "R_NAS100",
                ),
            ],
        )
        with monkeypatch.context() as m:
            _abrir(g, m, "2024-07")
            _comprobar(
                g,
                repo,
                [(p, "pasa") for p in _de_nas100(base, "julio")]
                + [
                    (base / "Backtest NAS100 julio 2024" / "libro.xlsx", "pasa"),
                    (base / "Backtest NAS100 julio 2024" / "foto.png", "R_CAPTURA"),
                    (base / "Backtest NAS100 julio 2024" / "NAS100 abril 2024.mp4", "R_NAS100"),
                    (
                        base / "backtest-costes-2024" / "Backtest NAS100 julio 2024" / "v.mp4",
                        "pasa",
                    ),
                    (base / "Backtest julio 2024" / "video.mp4", "R_SIN_ABRIR"),
                    (base / "Backtest enero 2024" / "video.mp4", "R_NAS100"),
                ],
            )


@pytest.mark.parametrize("carpeta", ["Backtest NAS100 julio 2024", "Backtest julio 2024"])
def test_la_carpeta_misma_fuera_del_material_como_objetivo(
    g: ModuleType, repo: Path, fuera: Path, carpeta: str
) -> None:
    """11 bis (D5): el Grep recursivo sobre la carpeta, y darsela a un guion, aunque este vacia."""
    regla = "R_NAS100" if "NAS100" in carpeta else "R_SIN_ABRIR"
    for base in (fuera, repo / "para-revisar"):
        ruta = base / carpeta
        ruta.mkdir(parents=True)
        posix = ruta.as_posix()
        for herramienta, entrada in (
            ("Grep", {"pattern": "x", "path": str(ruta)}),
            ("Bash", {"command": f'grep -r x "{posix}"'}),
            ("Bash", {"command": f'python scripts/guion.py "{posix}"'}),
            ("PowerShell", {"command": f"Get-ChildItem '{ruta}' -Recurse | Get-Content"}),
        ):
            _escribir(repo, "scripts/guion.py", "x = 1\n")
            assert _regla(g, _decide(g, repo, herramienta, entrada)) == regla, entrada


def test_fuera_del_repo_lo_que_no_es_de_2024_ni_de_nas100_pasa(
    g: ModuleType, repo: Path, fuera: Path
) -> None:
    """12. No se pasa de frenada."""
    _comprobar(
        g,
        repo,
        [
            (fuera / "julio" / "video.mp4", "pasa"),  # hueco declarado: sin marca y sin «Backtest»
            (fuera / "julio" / "operaciones.xlsx", "pasa"),  # el mismo
            (fuera / "Backtest agosto 2026" / "video.mp4", "pasa"),
            (fuera / "Facturas 2024" / "enero 2024.xlsx", "pasa"),
            (repo / "docs" / "PREMISA-NASDAQ.yaml", "pasa"),
            (repo / "docs" / "NAS100 enero 2024.md", "pasa"),
        ],
    )


# --------------------------------------------------------------- D6: sueltos, con la marca
def test_un_libro_o_un_video_suelto_con_la_marca(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    de_julio = [
        fuera / "NAS100 julio 2024.xlsx",
        fuera / "nas100 julio 2024.mp4",
        fuera / "NAS100 julio 2024" / "grabacion.mkv",
        fuera / "NAS100 julio 2024" / "operaciones.csv",
        repo / "para-revisar" / "NAS100 julio 2024" / "video.mp4",
        repo / MAT / "nas100 julio 2024.mp4",
        repo / MAT / "Capturas" / "nas100 julio 2024.mp4",
    ]
    otros = [
        fuera / "nasdaq" / "video.mp4",  # sin mes: no se sabe cual es
        fuera / "NAS100.zip",  # el libro o el video, comprimidos
        fuera / "Backtest agosto 2026" / "NAS100 enero 2024.mp4",  # ahi no decide ningun bloque
        repo / MAT / "nas100 enero 2024.mp4",
        fuera / "NAS100 abril 2024.xlsx",
        fuera / "NAS100 julio 2024" / "abril 2024.mp4",
    ]
    _comprobar(g, repo, [(p, "R_NAS100") for p in (*de_julio, *otros)])
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(p, "pasa") for p in de_julio] + [(p, "R_NAS100") for p in otros])


def test_una_carpeta_con_la_marca_se_recorre_y_vale_para_sus_subcarpetas(
    g: ModuleType, repo: Path, fuera: Path
) -> None:
    """Lo que vio el auditor del encargo: en el Escritorio hay una carpeta `nasdaq`, y dentro del
    repo ninguna zona recorre una carpeta asi, de modo que un Grep sobre ella leia sus CSV."""
    for base in (fuera / "nasdaq", repo / "para-revisar" / "NAS100 julio 2024"):
        hondo = base / "julio" / "dia 1" / "operaciones.csv"
        _comprobar(g, repo, [(hondo, "R_NAS100")])
        for carpeta in (base, base / "julio"):
            for herramienta, entrada in (
                ("Grep", {"pattern": "x", "path": str(carpeta)}),
                ("Bash", {"command": f'grep -r x "{carpeta.as_posix()}"'}),
            ):
                assert _regla(g, _decide(g, repo, herramienta, entrada)) == "R_NAS100", entrada
        notas = base.parent / "NAS100 notas"
        _comprobar(g, repo, [(notas / "a.txt", "pasa")])
        assert _decide(g, repo, "Grep", {"pattern": "x", "path": str(notas)}) is None


def test_una_carpeta_de_la_premisa_se_llame_como_se_llame(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Del ataque: la carpeta solo contaba si EMPEZABA por «backtest», y con la marca y su mes pero
    sin «Backtest» se leian las notas, el audio y las capturas."""
    for base in (fuera, repo / "para-revisar"):
        con_marca = base / "NAS100 julio 2024"
        copia = base / "Copia de Backtest julio 2024"
        _comprobar(
            g,
            repo,
            [(con_marca / n, "R_NAS100") for n in ("notas.txt", "voz.m4a", "v.srt", "libro.pdf")]
            + [(copia / n, "R_SIN_ABRIR") for n in ("video.mp4", "notas.txt", "voz.m4a")]
            + [(con_marca / "foto.png", "R_CAPTURA"), (copia / "foto.png", "R_CAPTURA")]
            + [
                (base / "Copia de Backtest enero 2024" / "video.mp4", "R_NAS100"),
                (base / "Backtest julio 24" / "video.mp4", "R_SIN_ABRIR"),
                (base / "Backtest julio de 24" / "video.mp4", "R_SIN_ABRIR"),
                (base / "Backtest 2026-12-24" / "video.mp4", "pasa"),
                (base / "Backtest agosto 2026" / "24" / "video.mp4", "pasa"),
            ],
        )
    _comprobar(
        g,
        repo,
        [
            (repo / MAT / "Copia de Backtest julio 2024" / "video.mp4", "R_SIN_ABRIR"),
            (repo / MAT / "Copia de Backtest enero 2024" / "notas.txt", "R_NAS100"),
            (repo / MAT / "Backtest enero 2024" / "Backtest julio 2024" / "v.mp4", "R_SIN_ABRIR"),
        ],
    )
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(fuera / "NAS100 julio 2024" / "notas.txt", "pasa")])


def test_una_busqueda_desde_la_carpeta_de_encima_dentro_del_repo(
    g: ModuleType, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Del ataque, segunda ronda: fuera del repo la carpeta de encima se recorria; dentro, no."""
    for carpeta, dentro in (
        ("para-revisar", "NAS100 julio 2024/notas.txt"),
        ("nuevo/entrada", "Backtest NAS100 julio 2024/notas.txt"),
        ("sueltos", "nas100 julio 2024.csv"),
        ("mercados", "nasdaq/operaciones.csv"),
        ("data/nuevo", "Backtest NAS100 julio 2024/notas.txt"),
    ):
        encima = repo / carpeta
        _escribir(encima, "docs.md")
        ordenes = (
            ("Grep", {"pattern": "x", "path": str(encima)}),
            ("Bash", {"command": f"grep -r x {carpeta}"}),
            ("Bash", {"command": f"cd {carpeta} && grep -r x"}),
        )
        for herramienta, entrada in ordenes:
            assert _decide(g, repo, herramienta, entrada) is None, entrada
        _escribir(encima, dentro)
        for herramienta, entrada in ordenes:
            assert _regla(g, _decide(g, repo, herramienta, entrada)) == "R_NAS100", entrada
    # Desde la raiz, el repo inventado ya se niega por su holdout: se mira la pieza.
    raiz = g._canonica(str(repo))
    assert g.Politica(repo)._premisa_debajo(raiz, respeta_ignore=True) == g.R_NAS100
    _escribir(repo, "data/ohlc/NAS100/velas julio 2024.csv")
    assert _decide(g, repo, "Grep", {"pattern": "x", "path": str(repo / "data" / "ohlc")}) is None


def test_abierto_julio_ningun_otro_mes_se_diga_como_se_diga(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Del ataque, segunda ronda: solo contaba el primer mes, y solo con su año detras."""
    _abrir(g, monkeypatch, "2024-07")
    julio = "Backtest NAS100 julio 2024"
    for base in (repo / MAT, fuera, repo / "para-revisar"):
        otros = [
            base / julio / dentro
            for dentro in (
                "abril/video.mp4",
                "abril/notas.txt",
                "abril 24.mp4",
                "2024-04-10 09-00.mp4",
                "20240410.mp4",
                "2024-4-10.mp4",
                "2024 04 10 09-00.mp4",
                "20240410090000.mp4",
                "04-2024/video.mp4",
                "09-04-2024/video.mp4",
                "April 2024/video.mp4",
                "abril de 2024/video.mp4",
                "ago/video.mp4",
                "julio 2024 y abril 2024.mp4",
                "backtesting-analytics_ABRIL_2024.xlsx",
            )
        ]
        otros += [
            base / f"{julio} y abril 2024" / "video.mp4",
            base / f"{julio} - abril" / "video.mp4",
            base / "Backtest NAS100 abril 2024" / julio / "video.mp4",
            base / "NAS100 abril" / "NAS100 julio 2024" / "notas.txt",
            base / "NAS100 julio 2024 vs abril.xlsx",
        ]
        suyos = [
            base / julio / dentro
            for dentro in (
                "2026-12-22 16-14-37.mkv",
                "julio 2026-12-22 16-14-37.mkv",
                "julio 0930.mkv",
                "julio 2024 2.mkv",
                "2024-07-09 16-14-37.mkv",
                "dia 1/video.mp4",
                "semana 2 de julio/video.mp4",
                "09-07-2024/video.mp4",
                "NAS100 semana 2 julio/video.mp4",
                "NAS100 09-07-2024/video.mp4",
                "Backtest NAS100 dia 2/video.mp4",
                "Backtest semana 1 2024/video.mp4",
                "semana 1/backtesting-analytics_JULIO_2024.xlsx",
            )
        ]
        _comprobar(g, repo, [(p, "R_NAS100") for p in otros] + [(p, "pasa") for p in suyos])


def test_en_el_material_una_carpeta_de_un_mes_de_2024_se_niega_sin_marca_y_sin_backtest(
    g: ModuleType, repo: Path
) -> None:
    """Del revisor (A2): `Julio 2024/` dejaba leer el video y los textos. Y dentro de la de enero de
    EURUSD, una fecha de enero sigue siendo suya."""
    enero = repo / MAT / "Backtest enero 2024"
    agosto = repo / MAT / "Backtest agosto 2026"
    _comprobar(
        g,
        repo,
        [
            (repo / MAT / carpeta / n, "R_SIN_ABRIR")
            for carpeta in ("Julio 2024", "abril de 2024", "July 2024", "2024-08", "Varios/jul 24")
            for n in ("video.mp4", "notas.txt")
        ]
        + [
            (repo / MAT / "Enero 2024" / "video.mp4", "R_NAS100"),
            (enero / "julio 2024" / "video.mp4", "R_SIN_ABRIR"),
            (agosto / "julio 2024" / "notas.txt", "R_SIN_ABRIR"),
            (agosto / "Backtest July 2024" / "notas.txt", "R_SIN_ABRIR"),
        ]
        + [
            (p, "pasa")
            for p in (
                enero / "enero 2024" / "video.mp4",
                enero / "09-01-2024" / "video.mp4",
                enero / "2024-01-09 semana 2" / "notas.txt",
                enero / "semana 1 2024" / "video.mp4",
                agosto / "24" / "video.mp4",
                agosto / "agosto 24" / "video.mp4",
                agosto / "julio" / "video.mp4",
                repo / MAT / "Mensajes 2024" / "nota.txt",
            )
        ],
    )


def test_una_busqueda_en_esa_carpeta_del_material_tambien_se_niega(
    g: ModuleType, repo: Path
) -> None:
    for carpeta, regla in (("Julio 2024", "R_SIN_ABRIR"), ("Enero 2024", "R_NAS100")):
        ruta = repo / MAT / carpeta
        _escribir(ruta, "notas.txt")
        for herramienta, entrada in (
            ("Grep", {"pattern": "x", "path": str(ruta)}),
            ("Bash", {"command": f'grep -r x "{ruta.as_posix()}"'}),
        ):
            assert _regla(g, _decide(g, repo, herramienta, entrada)) == regla, entrada


def test_un_24_o_un_2024_por_casualidad_no_es_un_mes_de_la_premisa(
    g: ModuleType, repo: Path, fuera: Path
) -> None:
    """Del ataque, segunda ronda: un dia 24 cerraba material de desarrollo que `main` lee."""
    _comprobar(
        g,
        repo,
        [
            (repo / MAT / "Backtest agosto 2026" / "Backtest dia 24" / "v.mp4", "pasa"),
            (repo / MAT / "Backtest agosto 2026" / "Backtest 24 agosto" / "v.mp4", "pasa"),
            (repo / MAT / "Backtest enero 2024" / "Backtest semana 1 2024" / "v.mp4", "pasa"),
            (fuera / "Backtest 24 horas" / "a.py", "pasa"),
            (fuera / "backtest-v24" / "a.py", "pasa"),
            (fuera / "backtest_20261222024512" / "log.txt", "pasa"),
            (fuera / "Backtest 20240709" / "log.txt", "R_SIN_ABRIR"),
            (fuera / "Backtest 09072024" / "log.txt", "R_SIN_ABRIR"),
        ],
    )


def test_el_libro_de_enero_y_las_velas_como_argumento_con_igual(
    g: ModuleType, repo: Path, fuera: Path
) -> None:
    """Del ataque, segunda ronda: `2024-01=<ruta>`, la forma de `scripts/medir_premisa_costes.py`,
    se tomaba entero por una ruta y se negaba. `main` la deja."""
    _escribir(repo, "scripts/guion.py", "x = 1\n")
    enero = "Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"
    _escribir(repo / MAT, enero)
    _escribir(fuera, enero)
    velas = "data/ohlc/nas100_2024-07.csv"
    _escribir(repo, velas)
    for argumento, regla in (
        (f"--libro '2024-01={(repo / MAT / enero).as_posix()}'", "pasa"),
        (f"--libro '2024-01={MAT}/{enero}'", "pasa"),
        (f"--libro='{MAT}/{enero}'", "pasa"),
        (f"--libro='2024-01={MAT}/{enero}'", "pasa"),
        (f"--libro='2024-01={(fuera / enero).as_posix()}'", "R_NAS100"),
        (f"--velas={velas}", "pasa"),
        (f"--libro '2024-01={(fuera / enero).as_posix()}'", "R_NAS100"),
        (f"--libro='{(fuera / enero).as_posix()}'", "R_NAS100"),
    ):
        orden = {"command": f"python scripts/guion.py {argumento}"}
        assert _regla(g, _decide(g, repo, "Bash", orden)) == regla, argumento


def test_las_velas_del_repo_no_son_un_libro(g: ModuleType, repo: Path, fuera: Path) -> None:
    """D6 deja fuera `data/` del repo. Fuera de el, un CSV de velas se niega: es el precio. Y bajo
    `data/`, una carpeta `Backtest...` de la premisa se niega igual: no son velas."""
    velas = "data/ohlc/NAS100/velas julio 2024.csv"
    _comprobar(
        g,
        repo,
        [
            (repo / velas, "pasa"),
            (fuera / velas, "R_NAS100"),
            (repo / "data/ohlc/nas100-julio-2024/velas.parquet", "pasa"),
            (repo / "data/Backtest NAS100 julio 2024/libro.csv", "R_NAS100"),
        ],
    )


# ----------------------------------------------------------------------- lo que sigue igual
def test_listar_y_hashear_pasa(g: ModuleType, repo: Path, fuera: Path) -> None:
    """13."""
    for base in (repo / MAT, fuera):
        libro = _de_nas100(base, "julio")[2]
        _escribir(libro.parent, libro.name)
        for herramienta, entrada in (
            ("Glob", {"pattern": "*", "path": str(libro.parent)}),
            ("Bash", {"command": f'ls -la "{libro.parent.as_posix()}"'}),
            ("Bash", {"command": f'sha256sum "{libro.as_posix()}"'}),
            ("Bash", {"command": f'stat "{libro.as_posix()}"'}),
            ("PowerShell", {"command": f"Get-ChildItem '{libro.parent}'"}),
            ("PowerShell", {"command": f"Get-FileHash '{libro}'"}),
        ):
            assert _decide(g, repo, herramienta, entrada) is None, entrada


def test_el_argumento_de_un_guion(
    g: ModuleType, repo: Path, fuera: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """14. Como lo pide el comando de la premisa: `--libro 2024-07=<ruta>`."""
    _escribir(repo, "scripts/guion.py", "x = 1\n")
    for base in (repo / MAT, fuera):
        libro = _de_nas100(base, "julio")[2]
        _escribir(libro.parent, libro.name)
        orden = {"command": f'python scripts/guion.py --libro "2024-07={libro.as_posix()}"'}
        assert _regla(g, _decide(g, repo, "Bash", orden)) == "R_NAS100"
        with monkeypatch.context() as m:
            _abrir(g, m, "2024-07")
            assert _decide(g, repo, "Bash", orden) is None


def test_un_mes_reservado_no_se_abre_ni_estando_en_la_lista(
    g: ModuleType, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """15. La fecha es inventada: ningun dia de 2024 esta reservado."""
    _escribir(
        repo,
        "knowledge/cases/kit/s2/particiones.yaml",
        "asignacion:\n  caso-nas100-2024-07-09: holdout-1\ncupos:\n  dev: 0\n",
    )
    _abrir(g, monkeypatch, "2024-07")
    _comprobar(g, repo, [(p, "R_NAS100") for p in _de_nas100(repo / MAT, "julio")])


def test_un_enlace_no_quita_ni_esconde_la_marca(g: ModuleType, repo: Path, fuera: Path) -> None:
    """16. Decide cualquiera de las dos formas de la ruta."""
    sin_marca, con_marca = fuera / "otra", fuera / "Backtest NAS100 julio 2024"
    for destino in (sin_marca, con_marca):
        _escribir(destino, "video.mp4")
    _union(repo / MAT / "Backtest NAS100 julio 2024", sin_marca)
    _union(repo / "para-revisar" / "enlace", con_marca)
    _union(repo / MAT / "Backtest enero 2024", con_marca)
    _union(fuera / "Backtest NAS100 abril 2024", sin_marca)  # los dos extremos, fuera del repo
    _comprobar(
        g,
        repo,
        [
            (fuera / "Backtest NAS100 abril 2024" / "video.mp4", "R_NAS100"),
            (repo / MAT / "Backtest NAS100 julio 2024" / "video.mp4", "R_NAS100"),
            (repo / "para-revisar" / "enlace" / "video.mp4", "R_NAS100"),
            (repo / MAT / "Backtest enero 2024" / "video.mp4", "R_NAS100"),
        ],
    )


def test_enero_de_2024_en_eurusd_se_sigue_leyendo_en_el_repo_real(g: ModuleType) -> None:
    """17. Los tres ficheros del inventario, por su ruta: sin abrirlos, y vale en la CI."""
    texto = (RAIZ / "knowledge" / "corpus" / "manifest.yaml").read_text(encoding="utf-8")
    pares = [linea.strip().partition(": ") for linea in texto.splitlines()]
    suyos = [v for k, _, v in pares if k in ("ruta", "fichero") and "/Backtest enero 2024/" in v]
    assert len(suyos) == 3
    p = g.Politica(RAIZ)
    for rel in suyos:
        assert p.motivo_fichero(str(RAIZ / "corpus" / "Estrategia del trader" / rel)) is None, rel


def _reglas_que_faltan(g: ModuleType) -> list[Any]:
    return [n for n in ("R_NAS100", "MESES_LEGIBLES_NAS100") if not hasattr(g, n)]


def test_la_regla_dice_que_hacer(g: ModuleType) -> None:
    """El mensaje que ve Aleks cuando se le olvida la marca: el nombre que tiene que poner."""
    assert _reglas_que_faltan(g) == []
    assert "Backtest NAS100 <mes> <ano>" in g.R_NAS100
