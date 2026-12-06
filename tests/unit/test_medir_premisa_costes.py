"""El comando de la medida de ADR-0100 §3 y §4 (`scripts/medir_premisa_costes.py`; rama
`trabajo/preparacion-julio-2024`, D4 y D5 del encargo), sobre libros y declaraciones SINTETICOS en
un repo temporal: en esta rama no lee ningun libro real.

El repo temporal lleva copias de los cinco ficheros del criterio (PREMISA-COSTES.yaml,
MEDIDA-COSTES-2024.yaml, META-TECHO-PAREJAS.yaml, criterio_fidelidad.yaml y parametros.yaml), un
`libros.yaml` con los libros inventados y una fuente inventada para la cita de `nunca_operados`.
Los libros se escriben aqui con `zipfile` y la pestana que se pida (el ayudante de
`tests/contract/test_ingesta.py` fija la de siempre y no se toca), con fechas `AAAA/MM/DD HH:MM:SS`
en Europe/Madrid y operaciones inventadas en los dias de mercado de enero de 2024 (del 2 al 29) y
de un julio de 2024 inventado (del 1 al 31). Un precio inventado parte de 1.10000 y se mueve en
puntos enteros; el resultado en USD lleva el signo de P - c salvo que el test diga otro.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import sys
import zipfile
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml

from botsito.comun.yaml_estricto import leer_yaml
from botsito.corpus.libros import sha256_de

RAIZ = Path(__file__).resolve().parents[2]
COMANDO = RAIZ / "scripts" / "medir_premisa_costes.py"
COPIAS = (
    "docs/plan/PREMISA-COSTES.yaml",
    "docs/plan/MEDIDA-COSTES-2024.yaml",
    "docs/plan/META-TECHO-PAREJAS.yaml",
    "knowledge/cases/criterio_fidelidad.yaml",
    "knowledge/spec/parametros.yaml",
)
FUENTE = "docs/validation/FUENTE-INVENTADA.md"
CITA = "una linea inventada: esos meses nunca los opere"
ENERO_ESTADO = "no comprobado, por el recuadro del 2026-12-06"
PESTANA = "Analytics"
CONTROL = "rPnL"
CABECERAS = ["dateStart", "side", "entryPrice", "initialSL", "avgClosePrice", CONTROL]
BASE = Decimal("1.10000")
PUNTO = Decimal("0.00001")
C_PUNTOS = 5  # la comision de PREMISA-COSTES.yaml en puntos, para inventar el signo del USD


@pytest.fixture(scope="module")
def comando() -> Iterator[ModuleType]:
    spec = importlib.util.spec_from_file_location("medir_premisa_costes", COMANDO)
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["medir_premisa_costes"] = modulo  # lo pide @dataclass al crear la clase
    try:
        spec.loader.exec_module(modulo)
        yield modulo
    finally:
        sys.modules.pop("medir_premisa_costes", None)


# --------------------------------------------------------------------------- lo inventado


def mercado(desde: str, hasta: str) -> list[str]:
    dia, fin, salida = date.fromisoformat(desde), date.fromisoformat(hasta), []
    while dia <= fin:
        if dia.weekday() < 5:
            salida.append(dia.isoformat())
        dia += timedelta(days=1)
    return salida


ENERO = mercado("2024-01-02", "2024-01-29")
JULIO = mercado("2024-07-01", "2024-07-31")


@dataclass(frozen=True)
class Op:
    """Una operacion inventada: su dia, su lado, D y P en puntos, y el resultado en USD."""

    dia: str
    lado: str = "buy"
    d: int = 50
    p: int = 100
    usd: str | None = None
    con_stop: bool = True


def precios(op: Op) -> tuple[str, str, str]:
    signo = 1 if op.lado == "buy" else -1
    stop = BASE - signo * op.d * PUNTO
    salida = BASE + signo * op.p * PUNTO
    return f"{BASE:.5f}", f"{stop:.5f}", f"{salida:.5f}"


def fila(op: Op) -> list[str]:
    entrada, stop, salida = precios(op)
    usd = op.usd if op.usd is not None else ("10" if op.p > C_PUNTOS else "-10")
    return [
        f"{op.dia.replace('-', '/')} 09:00:00",
        op.lado,
        entrada,
        stop if op.con_stop else "",
        salida,
        usd,
    ]


def escribir_libro(
    ruta: Path, filas: Sequence[Sequence[str]], pestana: str, cabeceras: Sequence[str]
) -> None:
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
            f'<sheets><sheet name="{pestana}" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        z.writestr("xl/worksheets/sheet1.xml", "".join(xml))


class Repo:
    """Un repo temporal con el criterio copiado, una fuente inventada y sus libros declarados."""

    def __init__(self, raiz: Path) -> None:
        self.raiz = raiz
        for rel in COPIAS:
            (raiz / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(RAIZ / rel, raiz / rel)
        (raiz / FUENTE).parent.mkdir(parents=True, exist_ok=True)
        (raiz / FUENTE).write_text(f"# Fuente inventada\n\n«{CITA}».\n", encoding="utf-8")
        self.libros: dict[str, Any] = {}

    def libro(
        self,
        mes: str,
        filas: Sequence[Sequence[str]],
        pestana: str = PESTANA,
        cabeceras: Sequence[str] = CABECERAS,
    ) -> Path:
        ruta = self.raiz / "libros" / f"libro_{mes}.xlsx"
        ruta.parent.mkdir(parents=True, exist_ok=True)
        escribir_libro(ruta, filas, pestana, cabeceras)
        self.libros[sha256_de(ruta)] = {
            "fichero": ruta.name,
            "lecturas": [{"formato": "AAAA/MM/DD HH:MM:SS", "huso": "Europe/Madrid"}],
            "medida": "inventada, para el test",
            "declarado_el": "2026-12-06",
            "fuente": ["ADR-0039"],
        }
        destino = self.raiz / "knowledge" / "corpus" / "libros.yaml"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(yaml.safe_dump({"libros": self.libros}), encoding="utf-8")
        return ruta


def bloque(
    ruta: Path,
    filas: int,
    primero: str,
    ultimo: str,
    estado: str,
    no_operadas: Sequence[int] = (),
    que_falto: str | None = None,
) -> dict[str, Any]:
    salida: dict[str, Any] = {
        "libro": {"ruta": ruta.as_posix(), "sha256": sha256_de(ruta)},
        "pestana": PESTANA,
        "cabeceras": list(CABECERAS),
        "filas": filas,
        "dias_de_mercado": {"primero": primero, "ultimo": ultimo},
        "cuando_vale": estado,
        "no_operadas": list(no_operadas),
        "columna_control": CONTROL,
    }
    if que_falto is not None:
        salida["que_falto"] = que_falto
    return salida


def declarar(repo: Repo, meses: dict[str, dict[str, Any]]) -> Path:
    doc = {
        "declarado_el": "2026-12-06",
        "rama": "trabajo/inventada",
        "nunca_operados": [{"cita": CITA, "fuente": FUENTE, "meses": list(meses)}],
        "meses": meses,
    }
    ruta = repo.raiz / "declaracion.yaml"
    ruta.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return ruta


def escenario(
    tmp_path: Path,
    enero: Sequence[Op],
    julio: Sequence[Op],
    *,
    estado_julio: str = "comprobado",
    no_operadas: Sequence[int] = (),
    no_operadas_julio: Sequence[int] = (),
) -> tuple[Repo, Path, list[str]]:
    repo = Repo(tmp_path)
    r1 = repo.libro("2024-01", [fila(o) for o in enero])
    r7 = repo.libro("2024-07", [fila(o) for o in julio])
    falta = "falto el vídeo de un día" if estado_julio == "no válida" else None
    decl = declarar(
        repo,
        {
            "2024-01": bloque(r1, len(enero), ENERO[0], ENERO[-1], ENERO_ESTADO, no_operadas),
            "2024-07": bloque(
                r7, len(julio), JULIO[0], JULIO[-1], estado_julio, no_operadas_julio, falta
            ),
        },
    )
    return repo, decl, [f"2024-01={r1.as_posix()}", f"2024-07={r7.as_posix()}"]


def medir(
    comando: ModuleType, repo: Repo, decl: Path | None, libros: Sequence[str]
) -> tuple[int, str]:
    codigo, lineas = comando.medir(repo.raiz, decl, list(libros))
    return codigo, "\n".join(lineas)


def cambiar(decl: Path, mes: str, clave: str, valor: Any) -> None:
    doc = leer_yaml(decl)
    doc["meses"][mes][clave] = valor
    decl.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")


def ops(dias: Sequence[str], n: int, **kw: Any) -> list[Op]:
    return [Op(dias[i % len(dias)], **kw) for i in range(n)]


# --------------------------------------------------------------------------- la lectura, de mano


def test_las_tres_lecturas_de_4_con_cifras_de_mano(comando: ModuleType) -> None:
    """gana, no_gana (por la esperanza y por el percentil alto) y no_concluyente, con las cifras
    del bloque rentabilidad y de META-TECHO-PAREJAS leidas del repo."""
    crit = comando.cargar_el_criterio(RAIZ)
    r = crit.rentabilidad

    def lee(n: int, esp: str, bajo: str, alto: str) -> str:
        return str(
            comando.lectura_de_4(
                n,
                Decimal(esp),
                Decimal(bajo),
                Decimal(alto),
                r.n_minimo,
                r.esperanza_minima_r,
                crit.alto_minimo,
                crit.orden_de_lectura,
            )
        )

    assert (r.n_minimo, r.esperanza_minima_r, crit.alto_minimo) == (
        100,
        Decimal("0.10"),
        Decimal("0.10"),
    )
    assert lee(100, "0.10", "0.01", "0.50") == "gana"
    assert lee(99, "0.10", "0.01", "0.50") == "no_concluyente"  # sin N no gana
    assert lee(100, "0.10", "0", "0.50") == "no_concluyente"  # el percentil bajo, > 0
    assert lee(100, "0.09", "0.01", "0.50") == "no_concluyente"  # la esperanza, al menos 0,10
    assert lee(100, "-0.01", "-0.30", "0.50") == "no_gana"
    assert lee(100, "0.05", "-0.10", "0.09") == "no_gana"  # el percentil alto bajo el umbral
    assert lee(100, "0.05", "-0.10", "0.10") == "no_concluyente"


def test_las_dos_formas_del_spread_por_adr_0101(comando: ModuleType) -> None:
    lee = comando.lectura_por_adr_0101
    assert lee({"tal_cual": "gana", "menos_spread": "gana"}, "no_concluyente") == ("gana", False)
    assert lee({"tal_cual": "no_gana", "menos_spread": "no_gana"}, "no_concluyente") == (
        "no_gana",
        False,
    )
    assert lee({"tal_cual": "gana", "menos_spread": "no_gana"}, "no_concluyente") == (
        "no_concluyente",
        True,
    )


def test_la_mediana_tiene_la_forma_de_la_de_premisa(comando: ModuleType) -> None:
    assert comando.mediana_de([30, 10, 20]) == Decimal(20)
    assert comando.mediana_de([10, 20, 30, 41]) == Decimal("25")
    with pytest.raises(ValueError):
        comando.mediana_de([])


# --------------------------------------------------------------------------- lo que no calcula


def test_sin_declaracion_no_calcula(comando: ModuleType, tmp_path: Path) -> None:
    codigo, salida = medir(comando, Repo(tmp_path), None, [])
    assert codigo == comando.NO_CALCULA and "sin declaracion" in salida


def test_un_solo_mes_declarado_no_calcula(comando: ModuleType, tmp_path: Path) -> None:
    repo = Repo(tmp_path)
    r1 = repo.libro("2024-01", [fila(o) for o in ops(ENERO, 3)])
    decl = declarar(repo, {"2024-01": bloque(r1, 3, ENERO[0], ENERO[-1], ENERO_ESTADO)})
    codigo, salida = medir(comando, repo, decl, [f"2024-01={r1.as_posix()}"])
    assert codigo == comando.NO_CALCULA and "un solo mes" in salida


def test_julio_no_valida_no_calcula_y_dice_que_falto(comando: ModuleType, tmp_path: Path) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3), estado_julio="no válida")
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.NO_CALCULA
    assert "no válida" in salida and "falto el vídeo de un día" in salida
    assert "N " not in salida and "filas" not in salida


def test_una_fila_de_julio_marcada_no_operada_no_calcula(
    comando: ModuleType, tmp_path: Path
) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3), no_operadas_julio=[2])
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.NO_CALCULA and "2024-07" in salida and "solo de" in salida


@pytest.mark.parametrize(
    ("mes", "estado"),
    [("2024-01", "comprobado"), ("2024-07", ENERO_ESTADO), ("2024-07", "no comprobado")],
)
def test_un_estado_fuera_de_los_admitidos_es_error(
    comando: ModuleType, tmp_path: Path, mes: str, estado: str
) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3))
    cambiar(decl, mes, "cuando_vale", estado)
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "Cuando vale" in salida


# --------------------------------------------------------------------------- las filas


def test_una_operacion_sin_stop_queda_fuera_y_contada(comando: ModuleType, tmp_path: Path) -> None:
    enero = [*ops(ENERO, 4), Op(ENERO[0], con_stop=False)]
    repo, decl, libros = escenario(tmp_path, enero, ops(JULIO, 4))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "2024-01: filas 5; medidas 4; fuera: sin stop inicial 1" in salida
    assert "N 8  [" in salida


def test_una_d_igual_a_0_es_error(comando: ModuleType, tmp_path: Path) -> None:
    repo, decl, libros = escenario(tmp_path, [*ops(ENERO, 3), Op(ENERO[1], d=0)], ops(JULIO, 3))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "D igual a 0" in salida
    assert "filas" not in salida and "N " not in salida


def test_una_fila_de_enero_sale_por_la_regla_1(comando: ModuleType, tmp_path: Path) -> None:
    """La fila 2 sale contada y sin mirar su resultado: ni su D igual a 0 da error."""
    enero = [Op(ENERO[0]), Op(ENERO[1], d=0), Op(ENERO[2])]
    repo, decl, libros = escenario(tmp_path, enero, ops(JULIO, 3), no_operadas=[2])
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "2024-01: filas 3; medidas 2; fuera: no operada (regla 1 del recuadro) 1" in salida
    assert "N 5  [" in salida


def test_un_dia_de_mercado_sin_operaciones_cuenta_en_el_remuestreo(
    comando: ModuleType, tmp_path: Path
) -> None:
    """El 29 de enero y el 31 de julio, sin operaciones, entran entre los dias del remuestreo."""
    repo, decl, libros = escenario(tmp_path, ops(ENERO[:-1], 60), ops(JULIO[:-1], 60))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert salida.count(f"({len(ENERO) + len(JULIO)} dias, replicas descartadas 0)") == 4


def test_una_fila_en_un_dia_que_no_es_de_mercado_es_error(
    comando: ModuleType, tmp_path: Path
) -> None:
    enero = [*ops(ENERO, 3), Op("2024-01-30")]  # martes, pero enero cuenta hasta el 29
    repo, decl, libros = escenario(tmp_path, enero, ops(JULIO, 3))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "no es de mercado" in salida
    assert "2024-01-30" not in salida and "filas" not in salida


def test_el_numero_de_filas_que_no_cuadra_es_error(comando: ModuleType, tmp_path: Path) -> None:
    """Una fila de otro mes no la devuelve el lector: la caza el recuento declarado."""
    enero = [*ops(ENERO, 3), Op("2023-12-29")]
    repo, decl, libros = escenario(tmp_path, enero, ops(JULIO, 3))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "numero de filas declarado" in salida
    assert "2023" not in salida


def test_otra_pestana_que_la_de_siempre(comando: ModuleType, tmp_path: Path) -> None:
    """Analytics se lee si es la declarada; backtesting-analytics, la de siempre, no."""
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3))
    assert medir(comando, repo, decl, libros)[0] == comando.CALCULO
    cambiar(decl, "2024-07", "pestana", "backtesting-analytics")
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "pestana esperada 'backtesting-analytics'" in salida


# --------------------------------------------------------------------------- el control


def test_el_control_que_casa_el_que_no_y_el_sin_signo(comando: ModuleType, tmp_path: Path) -> None:
    """Casan las del signo de P - c; no casan una de signo contrario y una con USD igual a 0; y
    una con P - c igual a 0 va sin signo, traiga el USD que traiga."""
    enero = [
        *ops(ENERO, 60),
        Op(ENERO[0], usd="-3"),
        Op(ENERO[1], usd="0"),
        Op(ENERO[2], p=C_PUNTOS, usd="7"),
    ]
    repo, decl, libros = escenario(tmp_path, enero, ops(JULIO, 60))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "casan 120, no casan 2, sin signo 1  [" in salida


def test_la_columna_del_control_que_falta_es_error(comando: ModuleType, tmp_path: Path) -> None:
    repo = Repo(tmp_path)
    r1 = repo.libro("2024-01", [fila(o)[:-1] for o in ops(ENERO, 3)], cabeceras=CABECERAS[:-1])
    r7 = repo.libro("2024-07", [fila(o) for o in ops(JULIO, 3)])
    decl = declarar(
        repo,
        {
            "2024-01": bloque(r1, 3, ENERO[0], ENERO[-1], ENERO_ESTADO),
            "2024-07": bloque(r7, 3, JULIO[0], JULIO[-1], "comprobado"),
        },
    )
    codigo, salida = medir(
        comando, repo, decl, [f"2024-01={r1.as_posix()}", f"2024-07={r7.as_posix()}"]
    )
    assert codigo == comando.ERROR and f"faltan las columnas ['{CONTROL}']" in salida


# ------------------------------------------ lo ilegible, la cita, la ruta y los meses (revisor, B2)

ABRIL = mercado("2024-04-01", "2024-04-30")
AGOSTO = mercado("2024-08-01", "2024-08-30")
FEBRERO = mercado("2024-02-01", "2024-02-29")


def varios(
    tmp_path: Path, por_mes: Mapping[str, tuple[list[str], Sequence[Op]]]
) -> tuple[Repo, Path, list[str]]:
    """Un escenario con los meses que se pidan: enero con su estado, los demas «comprobado»."""
    repo = Repo(tmp_path)
    meses: dict[str, dict[str, Any]] = {}
    libros: list[str] = []
    for mes, (dias, operaciones) in por_mes.items():
        ruta = repo.libro(mes, [fila(o) for o in operaciones])
        estado = ENERO_ESTADO if mes == "2024-01" else "comprobado"
        meses[mes] = bloque(ruta, len(operaciones), dias[0], dias[-1], estado)
        libros.append(f"{mes}={ruta.as_posix()}")
    return repo, declarar(repo, meses), libros


@pytest.mark.parametrize(
    ("columna", "valor", "mensaje"),
    [
        (1, "long", "la direccion ilegible"),
        (2, "abc", "la entrada ilegible"),
        (3, "x", "el stop inicial ilegible"),
        (3, "1.099995", "una D que no da un numero entero de puntos"),
        (4, "", "la salida ilegible"),
        (5, "n/a", "el resultado en USD ilegible"),
    ],
)
def test_lo_ilegible_es_error(
    comando: ModuleType, tmp_path: Path, columna: int, valor: str, mensaje: str
) -> None:
    """Respuesta 4 de Aleks: lo ilegible para, sin dar ni el valor ni la fila."""
    repo = Repo(tmp_path)
    mala = fila(Op(ENERO[1]))
    mala[columna] = valor
    r1 = repo.libro("2024-01", [fila(Op(ENERO[0])), mala])
    r7 = repo.libro("2024-07", [fila(o) for o in ops(JULIO, 3)])
    decl = declarar(
        repo,
        {
            "2024-01": bloque(r1, 2, ENERO[0], ENERO[-1], ENERO_ESTADO),
            "2024-07": bloque(r7, 3, JULIO[0], JULIO[-1], "comprobado"),
        },
    )
    codigo, salida = medir(
        comando, repo, decl, [f"2024-01={r1.as_posix()}", f"2024-07={r7.as_posix()}"]
    )
    assert codigo == comando.ERROR and mensaje in salida and "filas " not in salida


def test_la_cita_de_nunca_operados_tiene_que_estar_y_cubrir_cada_mes(
    comando: ModuleType, tmp_path: Path
) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3))
    doc = leer_yaml(decl)
    doc["nunca_operados"][0]["cita"] = "una linea que la fuente no trae"
    decl.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "no esta en" in salida
    doc["nunca_operados"][0]["cita"] = CITA
    doc["nunca_operados"][0]["meses"] = ["2024-01"]
    decl.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "una sola vez" in salida


def test_la_ruta_del_libro_es_absoluta_y_la_declarada(comando: ModuleType, tmp_path: Path) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 3))
    relativa = [libros[0], "2024-07=libros/libro_2024-07.xlsx"]
    codigo, salida = medir(comando, repo, decl, relativa)
    assert codigo == comando.ERROR and "absoluta y la misma que declara" in salida
    cambiar(decl, "2024-07", "libro", {"ruta": "C:/otra/ruta.xlsx", "sha256": "0" * 64})
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "absoluta y la misma que declara" in salida


def test_un_mes_de_la_extension_entra_y_otro_no(comando: ModuleType, tmp_path: Path) -> None:
    """Abril entra (número de mes de construcción que no es de un propuesto); febrero, no."""
    repo, decl, libros = varios(
        tmp_path / "abril",
        {
            "2024-01": (ENERO, ops(ENERO, 3)),
            "2024-07": (JULIO, ops(JULIO, 3)),
            "2024-04": (ABRIL, ops(ABRIL, 3)),
        },
    )
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO and "N 9  [" in salida
    repo, decl, libros = varios(
        tmp_path / "febrero",
        {
            "2024-01": (ENERO, ops(ENERO, 3)),
            "2024-07": (JULIO, ops(JULIO, 3)),
            "2024-02": (FEBRERO, ops(FEBRERO, 3)),
        },
    )
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "los de la extension" in salida


def test_mas_meses_que_maximo_de_meses_es_error(comando: ModuleType, tmp_path: Path) -> None:
    """Con un mes de construcción de más en la copia del criterio, cinco meses validos uno a uno
    pasan de maximo_de_meses de PREMISA-COSTES.yaml."""
    meses = {
        "2024-01": (ENERO, ops(ENERO, 2)),
        "2024-07": (JULIO, ops(JULIO, 2)),
        "2024-04": (ABRIL, ops(ABRIL, 2)),
        "2024-08": (AGOSTO, ops(AGOSTO, 2)),
        "2024-02": (FEBRERO, ops(FEBRERO, 2)),
    }
    repo, decl, libros = varios(tmp_path, meses)
    criterio = repo.raiz / "knowledge/cases/criterio_fidelidad.yaml"
    texto = criterio.read_text(encoding="utf-8")
    linea = 'construccion: ["2026-04", "2026-07", "2026-08", "2026-01"]'
    assert texto.count(linea) == 1
    otra = 'construccion: ["2026-04", "2026-07", "2026-08", "2026-01", "2026-02"]'
    criterio.write_text(texto.replace(linea, otra), encoding="utf-8")
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.ERROR and "mas meses que maximo_de_meses" in salida


def test_con_maximo_de_meses_y_n_por_debajo_es_insuficiente(
    comando: ModuleType, tmp_path: Path
) -> None:
    repo, decl, libros = varios(
        tmp_path,
        {
            "2024-01": (ENERO, ops(ENERO, 5)),
            "2024-07": (JULIO, ops(JULIO, 5)),
            "2024-04": (ABRIL, ops(ABRIL, 5)),
            "2024-08": (AGOSTO, ops(AGOSTO, 5)),
        },
    )
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "N 20  [" in salida and "insuficiente (ADR-0100 §2" in salida
    assert "aplica la extension" not in salida and "esperanza +" not in salida


def test_un_mes_solo_con_operaciones_medidas_no_da_ninguna_lectura(
    comando: ModuleType, tmp_path: Path
) -> None:
    """Revisor, B1: si la regla 1 saca todas las filas de enero, el total seria el de julio solo,
    que no_imprime prohibe: solo N."""
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 3), ops(JULIO, 120), no_operadas=[1, 2, 3])
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "N 120  [" in salida and "solo un mes aporta operaciones medidas" in salida
    for nada in ("esperanza +", "esperanza -", "percentil ", "lectura de", "mediana", "casan"):
        assert nada not in salida


# --------------------------------------------------------------------------- las lecturas, enteras


def test_n_por_debajo_de_n_minimo_da_solo_n_y_la_extension(
    comando: ModuleType, tmp_path: Path
) -> None:
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 40, p=300), ops(JULIO, 40, p=300))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "N 80  [" in salida and "aplica la extension de ADR-0100 §2" in salida
    assert "ni esperanza, ni percentiles, ni lectura" in salida
    for nada in ("esperanza +", "esperanza -", "percentil ", "lectura de", "mediana", "casan"):
        assert nada not in salida


def test_gana_y_no_gana_con_las_dos_formas_iguales(comando: ModuleType, tmp_path: Path) -> None:
    repo, decl, libros = escenario(tmp_path / "g", ops(ENERO, 60), ops(JULIO, 60))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert "mediana de D: 5 pips  [" in salida
    assert salida.count("lectura de §4: gana  [") == 4
    assert salida.count("lectura de la medida (ADR-0101, punto 1): gana  [") == 2
    repo, decl, libros = escenario(tmp_path / "n", ops(ENERO, 60, p=-60), ops(JULIO, 60, p=-60))
    codigo, salida = medir(comando, repo, decl, libros)
    assert salida.count("lectura de §4: no_gana  [") == 4
    assert salida.count("lectura de la medida (ADR-0101, punto 1): no_gana  [") == 2


def test_las_dos_formas_que_dan_lecturas_distintas(comando: ModuleType, tmp_path: Path) -> None:
    """P - c = 6 puntos sobre D = 50: tal cual, +0,12 R (gana); menos los 2 puntos del spread,
    +0,08 R, con el percentil alto por debajo del umbral (no_gana). La medida: no_concluyente."""
    repo, decl, libros = escenario(tmp_path, ops(ENERO, 60, p=11), ops(JULIO, 60, p=11))
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert salida.count("tal_cual: esperanza +0.120") == 2
    assert salida.count("menos_spread: esperanza +0.080") == 2
    assert salida.count("lectura de §4: gana  [") == 2
    assert salida.count("lectura de §4: no_gana  [") == 2
    assert (
        salida.count(
            "lectura de la medida (ADR-0101, punto 1): no_concluyente por el spread sin determinar"
        )
        == 2
    )


def test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion(
    comando: ModuleType, tmp_path: Path
) -> None:
    enero = [Op(ENERO[i % len(ENERO)], d=40 + i, p=90 + 3 * i) for i in range(60)]
    julio = [Op(JULIO[i % len(JULIO)], lado="sell", d=45 + i, p=-80 + 2 * i) for i in range(60)]
    repo, decl, libros = escenario(tmp_path, enero, julio)
    codigo, salida = medir(comando, repo, decl, libros)
    assert codigo == comando.CALCULO
    assert not re.search(r"2024[-/]\d\d[-/]\d\d", salida)  # ninguna fecha de una operacion
    assert not [p for o in [*enero, *julio] for p in precios(o) if p in salida]
    lineas = salida.splitlines()
    rotulo = f"[{comando.cargar_el_criterio(repo.raiz).rotulo}]"
    for linea in lineas:
        cifras = re.findall(r"[+-]\d+\.\d{3}", linea)
        assert len(cifras) in (0, 3)  # solo la esperanza y sus dos percentiles, nunca una lista
        if linea.startswith(("N ", "mediana", "control", "tal_cual", "menos_spread", "lectura")):
            assert linea.endswith(rotulo)
    assert sum(len(re.findall(r"[+-]\d+\.\d{3}", ln)) for ln in lineas) == 12
    # La forma entera de la salida, que no crece con N: ninguna linea de mas, con ningun formato.
    esperadas = [
        "## Por mes",
        "2024-01: ",
        "2024-07: ",
        "",
        "## Total",
        "N ",
        "mediana de D: ",
        "control ",
        "",
        "### R por riesgo",
        "tal_cual: ",
        "menos_spread: ",
        "lectura de la medida",
        "",
        "### R con lote fijo",
        "tal_cual: ",
        "menos_spread: ",
        "lectura de la medida",
    ]
    assert len(lineas) == len(esperadas)
    for linea, inicio in zip(lineas, esperadas, strict=True):
        assert linea.startswith(inicio) if inicio else linea == ""


def test_el_comando_no_lleva_ninguna_cifra_ni_ningun_literal_del_criterio() -> None:
    """D4: las cifras y los nombres salen de los yaml y del registro. Fuera de los docstrings y de
    las claves con que se leen los yaml (`cuando["comprobado"]` es una clave, no un estado), el
    guion no lleva mas enteros que 0 a 3 (los codigos de salida, la mitad de la mediana y la
    posicion de riesgo 1), ningun decimal, y ningun mes, columna, pestana, huso ni estado."""
    import ast

    arbol = ast.parse(COMANDO.read_text(encoding="utf-8"))
    docstrings = {
        id(nodo.body[0].value)
        for nodo in ast.walk(arbol)
        if isinstance(nodo, ast.Module | ast.FunctionDef | ast.ClassDef)
        and nodo.body
        and isinstance(nodo.body[0], ast.Expr)
        and isinstance(nodo.body[0].value, ast.Constant)
    }
    claves = {id(n.slice) for n in ast.walk(arbol) if isinstance(n, ast.Subscript)}
    constantes = [
        n.value
        for n in ast.walk(arbol)
        if isinstance(n, ast.Constant) and id(n) not in docstrings | claves
    ]
    numeros = {c for c in constantes if isinstance(c, int | float) and not isinstance(c, bool)}
    assert numeros <= {0, 1, 2, 3}, numeros
    textos = [c for c in constantes if isinstance(c, str)]
    prohibidos = (
        "2024-",
        "0.2",
        "0.5",
        "Analytics",
        "backtesting-analytics",
        "Europe/Madrid",
        "dateStart",
        "side",
        "entryPrice",
        "initialSL",
        "avgClosePrice",
        "buy",
        "sell",
        "rPnL",
        "no comprobado",
        "no válida",
        "comprobado",
    )
    for prohibido in prohibidos:
        assert not [t for t in textos if prohibido in t], prohibido
