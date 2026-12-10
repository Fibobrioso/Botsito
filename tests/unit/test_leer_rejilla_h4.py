"""El lector de la rejilla H4 real del servidor (`scripts/leer_rejilla_h4.py`; rama
`trabajo/rejilla-h4-servidor`, D5 del encargo), sobre journals v3 SINTETICOS: en esta rama no lee
ningun journal de la demo.

Los journals se escriben aqui con el formato de `mql5/JOURNAL.md` (forma canonica y cadena de
hashes) en una semana inventada de enero de 2026, mes de desarrollo, en que el servidor va dos horas
por delante de UTC y su medianoche cae a las 17:00 de Nueva York: las velas H4 de la rejilla del
repo abren a las 00, 04, 08, 12, 16 y 20 del servidor. Cubren lo que pide D5: CASA, NO CASA,
INSUFICIENTE, el reloj dudoso, un fichero truncado, la cadena nueva tras un reinicio, la apertura
repetida tras un arranque, un arranque en otro simbolo y un journal v2; y ademas otro capa_hash, el
reloj del registro que difiere, un fichero que no sigue la cadena, la linea sin arranque conocido y
que el lector no lleva las cifras del criterio ni del registro.
"""

from __future__ import annotations

import ast
import importlib.util
import re
import sys
from collections.abc import Iterator
from datetime import datetime, timedelta
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from botsito.config.registro import cargar_registro
from botsito.mql5bridge.journal import CLAVES, GENESIS, canonica, hash_linea

RAIZ = Path(__file__).resolve().parents[2]
LECTOR = RAIZ / "scripts" / "leer_rejilla_h4.py"
CAPA = "ab" * 32
OTRA_CAPA = "cd" * 32
SRV = 7200  # el desfase servidor - GMT de la semana inventada (enero: 120 min y sin verano)
LUNES = datetime(2026, 1, 12)  # 00:00 del servidor = 17:00 del domingo en Nueva York


@pytest.fixture(scope="module")
def lector() -> Iterator[ModuleType]:
    spec = importlib.util.spec_from_file_location("leer_rejilla_h4", LECTOR)
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["leer_rejilla_h4"] = modulo  # lo pide @dataclass al crear la clase
    try:
        spec.loader.exec_module(modulo)
        yield modulo
    finally:
        sys.modules.pop("leer_rejilla_h4", None)


@pytest.fixture(scope="module")
def entorno(lector: ModuleType) -> dict[str, Any]:
    registro = cargar_registro(RAIZ / "knowledge" / "spec" / "parametros.yaml")
    return {
        "criterio": lector.cargar_criterio(RAIZ),
        "rejilla": lector.rejilla_del_registro(registro),
        "reloj": lector.reloj_del_registro(RAIZ, registro),
    }


def _iso(t: datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%S")


class Journal:
    """Escribe journals sinteticos: una cadena que sigue entre ficheros (como el EA)."""

    def __init__(self, v: int = 3) -> None:
        self.v = v
        self.ficheros: dict[str, list[bytes]] = {}
        self.actual = ""
        self.prev, self.seq = GENESIS, 0

    def fichero(self, dia: datetime) -> None:
        self.actual = f"journal_{dia:%Y%m%d}.jsonl"
        self.ficheros.setdefault(self.actual, [])

    def cadena_nueva(self) -> None:
        self.prev, self.seq = GENESIS, 0

    def linea(
        self, ev: str, datos: dict[str, Any], srv: datetime, desfase: int = SRV, capa: str = CAPA
    ) -> None:
        self.seq += 1
        o = {
            "v": self.v,
            "seq": self.seq,
            "srv": _iso(srv),
            "gmt": _iso(srv - timedelta(seconds=desfase)),
            "desfase_s": desfase,
            "ev": ev,
            "datos": datos,
            "regla": None,
            "condicion": None,
            "capa_hash": capa,
            "spec_hash": None,
            "risk_hash": None,
            "ambiguas": None,
            "prev": self.prev,
        }
        b = canonica({k: o[k] for k in CLAVES})
        self.prev = hash_linea(b)
        self.ficheros[self.actual].append(b)

    def arranque(
        self, srv: datetime, cadena: str, simbolo: str = "EURUSD", capa: str = CAPA
    ) -> None:
        datos = {
            "version_ea": "1.2",
            "build": 5000,
            "simbolo": simbolo,
            "conectado": True,
            "cadena_anterior": cadena,
        }
        self.linea("arranque", datos, srv, capa=capa)

    def vela(
        self, apertura: datetime, desfase: int = SRV, srv: datetime | None = None, capa: str = CAPA
    ) -> None:
        cuando = srv or apertura + timedelta(minutes=1)
        self.linea("vela_h4", {"apertura": _iso(apertura)}, cuando, desfase, capa)

    def bytes(self) -> list[tuple[str, bytes]]:
        return [(n, b"".join(x + b"\n" for x in ls)) for n, ls in self.ficheros.items()]


def _semana(dias: int = 5, horas: tuple[int, ...] = (0, 4, 8, 12, 16, 20)) -> Journal:
    """`dias` dias del servidor desde el lunes, un fichero por dia, con la vela de cada hora."""
    j = Journal()
    for d in range(dias):
        dia = LUNES + timedelta(days=d)
        j.fichero(dia)
        if d == 0:
            j.arranque(dia, "ninguna")
        else:
            antes = (dia - timedelta(days=1)).date().isoformat()
            j.linea(
                "cambio_de_dia", {"dia_anterior": antes, "dia_nuevo": dia.date().isoformat()}, dia
            )
        for h in horas:
            j.vela(dia + timedelta(hours=h))
    return j


def _leer(lector: ModuleType, entorno: dict[str, Any], ficheros: list[tuple[str, bytes]]) -> Any:
    validados = lector.validar_ficheros(ficheros)
    return lector.leer_aperturas(validados, CAPA, entorno["criterio"], entorno["reloj"])


def _veredicto(lector: ModuleType, entorno: dict[str, Any], lectura: Any) -> str:
    aperturas = lector.aperturas_distintas(lectura, entorno["rejilla"])
    return str(lector.veredicto(aperturas, entorno["criterio"]))


def _informe(lector: ModuleType, entorno: dict[str, Any], lectura: Any) -> str:
    return "\n".join(
        lector.informe(
            lectura, entorno["rejilla"], entorno["criterio"], entorno["reloj"], CAPA, "abc1234"
        )
    )


# --- los tres resultados -------------------------------------------------------------------------


def test_casa_cinco_dias_con_sus_inicios(lector: ModuleType, entorno: dict[str, Any]) -> None:
    lectura = _leer(lector, entorno, _semana().bytes())
    assert len(lectura.cuentan) == 30 and not lectura.no_cuentan
    aperturas = lector.aperturas_distintas(lectura, entorno["rejilla"])
    assert all(a.inicio_de_vela for a in aperturas)
    assert len({a.dia for a in aperturas}) == 5 and sum(a.inicio_de_dia for a in aperturas) == 5
    # el lunes 00:00 del servidor es el dia de mercado que empieza el domingo a las 17:00 de NY
    assert aperturas[0].dia.isoformat() == "2026-01-11" and aperturas[0].inicio_de_dia
    assert _veredicto(lector, entorno, lectura) == "CASA"
    texto = _informe(lector, entorno, lectura)
    assert "VEREDICTO: CASA" in texto
    assert "da el mismo instante en todas las lineas que cuentan" in texto


def test_no_casa_con_una_apertura_fuera_de_la_rejilla(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = _semana()
    j.vela(LUNES + timedelta(days=4, hours=21))  # el viernes a las 21:00 del servidor
    lectura = _leer(lector, entorno, j.bytes())
    assert _veredicto(lector, entorno, lectura) == "NO CASA"
    assert "inicio de vela NO" in _informe(lector, entorno, lectura)


def test_insuficiente_sin_los_minimos_o_sin_ninguna(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    # cuatro dias de mercado: falta uno
    assert _veredicto(lector, entorno, _leer(lector, entorno, _semana(4).bytes())) == "INSUFICIENTE"
    # cinco dias, pero solo dos inicios de dia: faltan uno
    j = _semana(5, (4, 8, 12, 16, 20))
    j.vela(LUNES, srv=LUNES + timedelta(days=4, hours=21))
    j.vela(LUNES + timedelta(days=1), srv=LUNES + timedelta(days=4, hours=21, minutes=1))
    lectura = _leer(lector, entorno, j.bytes())
    assert _veredicto(lector, entorno, lectura) == "INSUFICIENTE"
    # con el tercero, CASA: el minimo es «al menos tres»
    j.vela(LUNES + timedelta(days=2), srv=LUNES + timedelta(days=4, hours=21, minutes=2))
    assert _veredicto(lector, entorno, _leer(lector, entorno, j.bytes())) == "CASA"
    # ninguna linea vela_h4
    solo = Journal()
    solo.fichero(LUNES)
    solo.arranque(LUNES, "ninguna")
    lectura = _leer(lector, entorno, solo.bytes())
    assert lectura.total == 0
    texto = _informe(lector, entorno, lectura)
    assert "VEREDICTO: INSUFICIENTE (no es un veredicto" in texto


# --- lo que no cuenta ----------------------------------------------------------------------------


def test_reloj_dudoso_no_cuenta_y_se_lista(lector: ModuleType, entorno: dict[str, Any]) -> None:
    j = _semana()
    j.vela(
        LUNES + timedelta(days=4, hours=20),
        desfase=SRV + 121,
        srv=LUNES + timedelta(days=4, hours=22),
    )
    j.vela(
        LUNES + timedelta(days=4, hours=20),
        desfase=SRV + 120,
        srv=LUNES + timedelta(days=4, hours=23),
    )
    lectura = _leer(lector, entorno, j.bytes())
    # 121 s se aparta mas de 120: no cuenta; 120 s, no se aparta MAS: cuenta (y repite apertura)
    assert len(lectura.no_cuentan["reloj del ordenador dudoso"]) == 1
    assert len(lectura.cuentan) == 31
    assert len(lector.aperturas_distintas(lectura, entorno["rejilla"])) == 30
    assert "reloj del ordenador dudoso: 1" in _informe(lector, entorno, lectura)


def test_un_fichero_truncado_no_cuenta_y_los_demas_si(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    ficheros = _semana().bytes()
    nombre, contenido = ficheros[-1]
    ficheros[-1] = (nombre, contenido[:-1])  # la ultima linea, sin su LF
    validados = lector.validar_ficheros(ficheros)
    assert [f.valida for f in validados] == [True, True, True, True, False]
    assert "truncada" in validados[-1].motivo
    lectura = lector.leer_aperturas(validados, CAPA, entorno["criterio"], entorno["reloj"])
    assert len(lectura.cuentan) == 24
    assert "NO VALIDA, no cuenta" in _informe(lector, entorno, lectura)


def test_tras_un_fichero_que_no_valida_la_linea_no_tiene_arranque_conocido(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    ficheros = _semana(3).bytes()
    nombre, contenido = ficheros[1]
    ficheros[1] = (nombre, contenido[:-1])
    validados = lector.validar_ficheros(ficheros)
    assert [f.valida for f in validados] == [True, False, True]
    assert "sin comprobar: el anterior no valida" in validados[2].enlace
    lectura = lector.leer_aperturas(validados, CAPA, entorno["criterio"], entorno["reloj"])
    assert len(lectura.cuentan) == 6
    assert len(lectura.no_cuentan["sin arranque conocido"]) == 6


def test_un_fichero_que_no_sigue_la_cadena_del_anterior_no_cuenta(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    ficheros = _semana(3).bytes()
    del ficheros[1]  # falta el martes: el miercoles no sigue al lunes
    validados = lector.validar_ficheros(ficheros)
    assert [f.valida for f in validados] == [True, False]
    assert "no sigue la cadena de journal_20260112.jsonl" in validados[1].motivo


def test_la_cadena_nueva_tras_un_reinicio_no_descarta_lo_anterior(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = _semana(3)
    j.cadena_nueva()  # un reinicio que no pudo seguir la cadena: arranque rota, desde ceros
    for d in (3, 4):
        dia = LUNES + timedelta(days=d)
        j.fichero(dia)
        if d == 3:
            j.arranque(dia, "rota")
        else:
            j.linea("cambio_de_dia", {"dia_anterior": "2026-01-15", "dia_nuevo": "2026-01-16"}, dia)
        for h in (0, 4, 8, 12, 16, 20):
            j.vela(dia + timedelta(hours=h))
    validados = lector.validar_ficheros(j.bytes())
    assert all(f.valida for f in validados)
    assert validados[3].enlace == "abre una cadena nueva"
    lectura = lector.leer_aperturas(validados, CAPA, entorno["criterio"], entorno["reloj"])
    assert len(lectura.cuentan) == 30
    assert _veredicto(lector, entorno, lectura) == "CASA"


def test_la_apertura_repetida_tras_un_arranque_cuenta_una_vez(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = _semana()
    viernes = LUNES + timedelta(days=4)
    j.arranque(viernes + timedelta(hours=21), "sigue")
    j.vela(viernes + timedelta(hours=20), srv=viernes + timedelta(hours=21))
    lectura = _leer(lector, entorno, j.bytes())
    assert len(lectura.cuentan) == 31
    assert len(lector.aperturas_distintas(lectura, entorno["rejilla"])) == 30
    assert _veredicto(lector, entorno, lectura) == "CASA"


def test_un_arranque_en_otro_simbolo_o_con_otro_capa_hash_no_cuenta(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = _semana()
    viernes = LUNES + timedelta(days=4)
    j.arranque(viernes + timedelta(hours=21), "sigue", simbolo="GBPUSD")
    j.vela(viernes + timedelta(hours=21), srv=viernes + timedelta(hours=21))
    j.arranque(viernes + timedelta(hours=22), "sigue", capa=OTRA_CAPA)
    j.vela(viernes + timedelta(hours=21), srv=viernes + timedelta(hours=22), capa=OTRA_CAPA)
    j.arranque(viernes + timedelta(hours=23), "sigue")
    j.vela(viernes + timedelta(hours=20), srv=viernes + timedelta(hours=23))
    lectura = _leer(lector, entorno, j.bytes())
    assert len(lectura.no_cuentan["arranque en otro simbolo"]) == 1
    assert len(lectura.no_cuentan["arranque con otro capa_hash"]) == 1
    # las dos que no cuentan no son inicio de vela, y aun asi no hacen NO CASA
    assert _veredicto(lector, entorno, lectura) == "CASA"
    texto = _informe(lector, entorno, lectura)
    assert "arranque en otro simbolo: 1" in texto and "arranque con otro capa_hash: 1" in texto


def test_un_journal_v2_no_trae_el_evento_insuficiente_sin_error(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = Journal(v=2)
    for d in range(5):
        dia = LUNES + timedelta(days=d)
        j.fichero(dia)
        if d == 0:
            j.arranque(dia, "ninguna")
        else:
            antes = (dia - timedelta(days=1)).date().isoformat()
            j.linea(
                "cambio_de_dia", {"dia_anterior": antes, "dia_nuevo": dia.date().isoformat()}, dia
            )
        j.linea(
            "latido", {"conectado": True, "time_current": _iso(dia)}, dia + timedelta(minutes=1)
        )
    validados = lector.validar_ficheros(j.bytes())
    assert all(f.valida for f in validados)
    lectura = lector.leer_aperturas(validados, CAPA, entorno["criterio"], entorno["reloj"])
    assert lectura.total == 0
    assert _veredicto(lector, entorno, lectura) == "INSUFICIENTE"


def test_el_reloj_del_registro_va_al_lado_y_se_dice_si_difiere(
    lector: ModuleType, entorno: dict[str, Any]
) -> None:
    j = _semana()
    viernes = LUNES + timedelta(days=4)
    # un desfase medido de tres horas: el registro (dos horas en enero) da otro instante
    j.vela(viernes + timedelta(hours=20), desfase=SRV + 3600, srv=viernes + timedelta(hours=22))
    lectura = _leer(lector, entorno, j.bytes())
    texto = _informe(lector, entorno, lectura)
    assert "RELOJ DEL REGISTRO: DIFIERE en 1 lineas" in texto
    assert "sale con dos instantes UTC" in texto
    assert _veredicto(lector, entorno, lectura) == "NO CASA"


# --- las piezas ----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("desfase", "redondo"),
    [(7200, 7200), (7319, 7200), (7321, 7200), (8099, 7200), (8100, 9000), (-18060, -18000)],
)
def test_desfase_redondeado(lector: ModuleType, desfase: int, redondo: int) -> None:
    assert lector.desfase_redondeado(desfase, 1800) == redondo


def test_el_lector_no_lleva_las_cifras_del_criterio_ni_del_registro() -> None:
    """D5: las cifras de negocio salen del yaml y del registro. Ninguna constante del lector es una
    de ellas, ni el simbolo, el anclaje o su huso."""
    arbol = ast.parse(LECTOR.read_text(encoding="utf-8"))
    numeros = {
        n.value
        for n in ast.walk(arbol)
        if isinstance(n, ast.Constant)
        and isinstance(n.value, int)
        and not isinstance(n.value, bool)
    }
    assert numeros <= {0, 1, 2, 1000}, numeros
    textos = [
        n.value for n in ast.walk(arbol) if isinstance(n, ast.Constant) and isinstance(n.value, str)
    ]
    for prohibido in ("EURUSD", "17:00", "America/New_York", "1800", "120", "240"):
        assert not any(prohibido in t for t in textos), prohibido


def test_la_orden_con_el_commit_y_una_carpeta(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    capa = lector.capa_hash_del_commit(RAIZ, "HEAD")
    carpeta = tmp_path / "journals"
    carpeta.mkdir()
    j = Journal()
    j.fichero(LUNES)
    j.arranque(LUNES, "ninguna", capa=capa)
    j.vela(LUNES, capa=capa)
    for nombre, contenido in j.bytes():
        (carpeta / nombre).write_bytes(contenido)
    salida = tmp_path / "salida.txt"
    assert lector.main([str(carpeta), "--commit", "HEAD", "--salida", str(salida)], RAIZ) == 0
    texto = salida.read_text(encoding="utf-8")
    assert "FICHEROS: 1, validan 1" in texto and "cuentan 1" in texto
    assert "VEREDICTO: INSUFICIENTE" in texto and texto in capsys.readouterr().out + "\n"
    # sin ningun journal, o con un commit que no existe: ERROR y 2
    vacia = tmp_path / "vacia"
    vacia.mkdir()
    assert lector.main([str(vacia), "--commit", "HEAD", "--salida", str(salida)], RAIZ) == 2
    assert lector.main([str(carpeta), "--commit", "0" * 40, "--salida", str(salida)], RAIZ) == 2


# --- trabajo/copia-del-journal: nombres estrictos (D1), la pasada previa (D2) y la regresion ----
# Fechas sinteticas de enero de 2030 (LECTURA del encargo de la rama), con su propia constante: los
# ayudantes de arriba, de enero de 2026, no se tocan. El lunes 7 de enero de 2030 a las 00:00 del
# servidor son las 17:00 del domingo en Nueva York, como el LUNES de arriba.

LUNES_2030 = datetime(2030, 1, 7)
HORAS_H4 = (0, 4, 8, 12, 16, 20)


def _cadena_2030(dias: int = 3, capa: str = CAPA) -> Journal:
    """`dias` dias del servidor desde el lunes 7 de enero de 2030, un fichero por dia con la vela de
    cada hora de la rejilla, todo con el `capa_hash` que se da (como `_semana`)."""
    j = Journal()
    for d in range(dias):
        dia = LUNES_2030 + timedelta(days=d)
        j.fichero(dia)
        if d == 0:
            j.arranque(dia, "ninguna", capa=capa)
        else:
            antes = (dia - timedelta(days=1)).date().isoformat()
            datos = {"dia_anterior": antes, "dia_nuevo": dia.date().isoformat()}
            j.linea("cambio_de_dia", datos, dia, capa=capa)
        for h in HORAS_H4:
            j.vela(dia + timedelta(hours=h), capa=capa)
    return j


def _carpeta(tmp_path: Path, ficheros: list[tuple[str, bytes]], nombre: str = "copia") -> Path:
    carpeta = tmp_path / nombre
    carpeta.mkdir()
    for n, contenido in ficheros:
        (carpeta / n).write_bytes(contenido)
    return carpeta


def _orden(lector: ModuleType, rutas: list[Path], tmp_path: Path, *otras: str) -> tuple[int, Path]:
    """`main` con `--commit HEAD` y `--salida`; devuelve la salida y el fichero de `--salida`."""
    salida = tmp_path / "salida.txt"
    argumentos = [str(r) for r in rutas] + ["--commit", "HEAD", "--salida", str(salida), *otras]
    return lector.main(argumentos, RAIZ), salida


def _solo_validar(
    lector: ModuleType, carpeta: Path, capsys: pytest.CaptureFixture[str]
) -> tuple[int, list[str]]:
    codigo = lector.main([str(carpeta), "--commit", "HEAD", "--solo-validar"], RAIZ)
    return codigo, capsys.readouterr().out.splitlines()


# D1: rojos antes del cambio (el glob de hoy los lee y `main` da 0; el que no existe, una traza).


@pytest.mark.parametrize("copia", ["journal_20300107 (2).jsonl", "journal_20300107 - copia.jsonl"])
def test_una_copia_de_windows_en_la_carpeta_es_un_error(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], copia: str
) -> None:
    ficheros = _cadena_2030(1).bytes()
    carpeta = _carpeta(tmp_path, [*ficheros, (copia, ficheros[0][1])])
    codigo, salida = _orden(lector, [carpeta], tmp_path)
    assert codigo == 2 and not salida.exists()
    assert copia in capsys.readouterr().err


@pytest.mark.parametrize(
    "nombre",
    [
        "journal_20300107 (2).jsonl",
        "journal_20300107 - copia.jsonl",
        "lunes.jsonl",
        "journal_2030017.jsonl",
        "journal_20300107.jsonl.txt",
    ],
)
def test_un_fichero_suelto_con_otro_nombre_es_un_error(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], nombre: str
) -> None:
    ((_, contenido),) = _cadena_2030(1).bytes()
    suelto = tmp_path / nombre
    suelto.write_bytes(contenido)
    codigo, salida = _orden(lector, [suelto], tmp_path)
    assert codigo == 2 and not salida.exists()
    assert nombre in capsys.readouterr().err


def test_el_mismo_dia_dos_veces_es_un_error(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ficheros = _cadena_2030(1).bytes()
    a = _carpeta(tmp_path, ficheros, "a")
    b = _carpeta(tmp_path, ficheros, "b")
    # en dos carpetas
    codigo, salida = _orden(lector, [a, b], tmp_path)
    assert codigo == 2 and not salida.exists()
    assert "journal_20300107.jsonl" in capsys.readouterr().err
    # y un mismo fichero dado dos veces: suelto y en su carpeta
    codigo, salida = _orden(lector, [a, a / "journal_20300107.jsonl"], tmp_path)
    assert codigo == 2 and not salida.exists()
    assert "journal_20300107.jsonl" in capsys.readouterr().err


def test_un_fichero_suelto_que_no_existe_es_un_error(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    falta = tmp_path / "journal_20300107.jsonl"
    codigo, salida = _orden(lector, [falta], tmp_path)
    assert codigo == 2 and not salida.exists()
    assert "journal_20300107.jsonl" in capsys.readouterr().err


# Verdes antes y despues del cambio: lo que el lector de `main` ya hace y no cambia.


def test_la_carpeta_de_la_copia_no_baja_a_sus_subcarpetas_ni_sube(
    lector: ModuleType, tmp_path: Path
) -> None:
    """El glob mira solo las entradas directas de la carpeta que se da (D3 del encargo)."""
    ficheros = _cadena_2030(2).bytes()
    (tmp_path / ficheros[0][0]).write_bytes(b"una copia vieja, suelta en la carpeta de arriba\n")
    copia = _carpeta(tmp_path, ficheros, "copia-20300108-1710")
    (copia / "apartados").mkdir()
    (copia / "apartados" / ficheros[1][0]).write_bytes(b"otra, en una subcarpeta\n")
    assert lector.journals_de([copia]) == [(str(copia / n), c) for n, c in ficheros]


def test_sin_solo_validar_la_salida_sigue_siendo_obligatoria(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    carpeta = _carpeta(tmp_path, _cadena_2030(1).bytes())
    with pytest.raises(SystemExit) as salida:
        lector.main([str(carpeta), "--commit", "HEAD"], RAIZ)
    assert salida.value.code == 2
    assert "--salida" in capsys.readouterr().err


def test_el_informe_de_una_copia_bien_nombrada_es_el_de_main(
    lector: ModuleType,
    entorno: dict[str, Any],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Fijado con el guion de `main` antes de tocarlo (F1): para ficheros bien nombrados, que
    existen y no se repiten, el informe sin `--solo-validar` es byte a byte el de `main`. Lo que
    sale del yaml y del registro se toma de ellos; el resto, el formato del lector, va escrito."""
    capa = lector.capa_hash_del_commit(RAIZ, "HEAD")
    carpeta = _carpeta(tmp_path, _cadena_2030(5, capa).bytes())
    codigo, salida = _orden(lector, [carpeta], tmp_path)
    assert codigo == 0
    criterio, rejilla, reloj = entorno["criterio"], entorno["rejilla"], entorno["reloj"]
    aperturas = []
    for d in range(5):
        dia = LUNES_2030 + timedelta(days=d)
        mercado = (dia - timedelta(days=1)).date().isoformat()
        for h in HORAS_H4:
            servidor = dia + timedelta(hours=h)
            utc = servidor - timedelta(seconds=SRV)
            aperturas.append(
                f"  {_iso(servidor)} servidor -> {_iso(utc)} UTC: inicio de vela si; "
                f"dia de mercado del {mercado}; inicio de su dia {'si' if h == 0 else 'no'}"
            )
    nombres = [f"journal_{LUNES_2030 + timedelta(days=d):%Y%m%d}.jsonl" for d in range(5)]
    enlaces = ["abre una cadena nueva"] + [f"sigue la cadena de {n}" for n in nombres[:-1]]
    esperado = [
        f"CRITERIO: docs/plan/REJILLA-H4.yaml (pre-registrado; sha256 {criterio.sha256})",
        f"REJILLA: anclaje_h4 = {rejilla.anclaje}, velas de {rejilla.periodo_min} min "
        "(la agregacion del repo)",
        "RELOJ DEL REGISTRO, como dato y sin uso en el veredicto: servidor = UTC + "
        f"{reloj.base_minutos} min + verano de {reloj.huso or 'ninguno'} "
        "(broker_offset_base y broker_dst)",
        f"CAPA_HASH que cuenta: {capa} (Generado.mqh del commit HEAD)",
        f"SIMBOLO que cuenta: {criterio.simbolo}",
        "FICHEROS: 5, validan 5",
        *[f"  {n}: valida ({e})" for n, e in zip(nombres, enlaces, strict=True)],
        "LINEAS vela_h4 en los ficheros que validan: 30; cuentan 30",
        "APERTURAS DISTINTAS que cuentan: 30",
        *aperturas,
        "RELOJ DEL REGISTRO: da el mismo instante en todas las lineas que cuentan",
        "QUE NO SON INICIO DE VELA: 0",
        f"DIAS DE MERCADO distintos: 5 (minimo {criterio.dias_minimo})",
        f"INICIOS DE DIA: 5 (minimo {criterio.inicios_de_dia_minimo})",
        "VEREDICTO: CASA",
        f"LO QUE SIGUE (no lo decide el yaml): {criterio.lo_que_sigue}",
    ]
    texto = "\n".join(esperado) + "\n"
    assert salida.read_bytes() == texto.encode("utf-8")
    assert capsys.readouterr().out == texto


# D2, la pasada previa: cada test se demostro con una mutacion del guion vista en rojo y deshecha
# (docs/validation/COPIA-DEL-JOURNAL.md, F1).


def test_solo_validar_una_cadena_buena_vale_sin_ensenar_ninguna_apertura(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    capa = lector.capa_hash_del_commit(RAIZ, "HEAD")
    j = _cadena_2030(3, capa)
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, j.bytes()), capsys)
    assert codigo == 0
    assert lineas == [
        "journal_20300107.jsonl: valida (abre una cadena nueva)",
        "  lineas 7: arranque 1, vela_h4 6",
        "  arranque: cadena_anterior ninguna; simbolo el del criterio: si; "
        "capa_hash el de --commit: si; version_ea 1.2; build 5000",
        "journal_20300108.jsonl: valida (sigue la cadena de journal_20300107.jsonl)",
        "  lineas 7: cambio_de_dia 1, vela_h4 6",
        "journal_20300109.jsonl: valida (sigue la cadena de journal_20300108.jsonl)",
        "  lineas 7: cambio_de_dia 1, vela_h4 6",
        "COPIA: VALE",
    ]
    texto = "\n".join(lineas)
    for d in range(3):
        for h in HORAS_H4:
            assert _iso(LUNES_2030 + timedelta(days=d, hours=h)) not in texto
    assert re.search(r"\d{2}:\d{2}", texto) is None and "2030-01" not in texto
    for veredicto in ("CASA", "INSUFICIENTE", "VEREDICTO"):
        assert veredicto not in texto


@pytest.mark.parametrize("corte", ["a media linea", "entre dos lineas"])
def test_solo_validar_el_fichero_de_en_medio_cortado_no_vale(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str], corte: str
) -> None:
    ficheros = _cadena_2030(3).bytes()
    nombre, contenido = ficheros[1]
    if corte == "a media linea":
        ficheros[1] = (nombre, contenido[:-10])
    else:  # perdio sus dos ultimas lineas enteras: valida solo, y el siguiente no lo sigue
        ficheros[1] = (nombre, b"".join(x + b"\n" for x in contenido.splitlines()[:-2]))
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, ficheros), capsys)
    assert codigo == 1 and lineas[-1] == "COPIA: NO VALE"


def test_solo_validar_solo_el_ultimo_cortado_vale_salvo_el_ultimo(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ficheros = _cadena_2030(3).bytes()
    nombre, contenido = ficheros[-1]
    ficheros[-1] = (nombre, contenido[:-10])
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, ficheros), capsys)
    assert codigo == 0 and lineas[-1] == "COPIA: VALE SALVO EL ULTIMO FICHERO"
    assert lineas[-2].startswith("journal_20300109.jsonl: NO VALIDA: ")
    assert lineas[-2].endswith("(truncada)")


def test_solo_validar_un_hueco_antes_del_ultimo_no_vale(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Decision 1 de la sesion: si el ultimo no valida porque no sigue al anterior, no es un
    corte."""
    ficheros = _cadena_2030(3).bytes()
    del ficheros[1]  # falta el del martes: el del miercoles no sigue al del lunes
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, ficheros), capsys)
    assert codigo == 1 and lineas[-1] == "COPIA: NO VALE"
    assert "no sigue la cadena de journal_20300107.jsonl" in lineas[-2]


def test_solo_validar_una_copia_sin_sus_primeros_ficheros_no_vale(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Decision 1 de la sesion: el primero tiene que abrir una cadena nueva."""
    ficheros = _cadena_2030(3).bytes()[1:]
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, ficheros), capsys)
    assert codigo == 1 and lineas[-1] == "COPIA: NO VALE"
    assert lineas[0] == (
        "journal_20300108.jsonl: valida (su enlace con el anterior, sin comprobar: es el primero)"
    )


def test_solo_validar_dice_no_al_otro_simbolo_y_al_otro_capa_hash(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    capa = lector.capa_hash_del_commit(RAIZ, "HEAD")
    j = _cadena_2030(1, capa)
    tarde = LUNES_2030 + timedelta(hours=21)
    j.arranque(tarde, "sigue", simbolo="GBPUSD", capa=capa)
    j.arranque(tarde + timedelta(minutes=1), "sigue", capa=OTRA_CAPA)
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, j.bytes()), capsys)
    assert codigo == 0
    assert [x for x in lineas if x.startswith("  arranque:")] == [
        "  arranque: cadena_anterior ninguna; simbolo el del criterio: si; "
        "capa_hash el de --commit: si; version_ea 1.2; build 5000",
        "  arranque: cadena_anterior sigue; simbolo el del criterio: no; "
        "capa_hash el de --commit: si; version_ea 1.2; build 5000",
        "  arranque: cadena_anterior sigue; simbolo el del criterio: si; "
        "capa_hash el de --commit: no; version_ea 1.2; build 5000",
    ]


def test_solo_validar_no_escribe_la_salida_aunque_se_de(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    carpeta = _carpeta(tmp_path, _cadena_2030(1).bytes())
    codigo, salida = _orden(lector, [carpeta], tmp_path, "--solo-validar")
    assert codigo == 0 and not salida.exists()
    assert capsys.readouterr().out.splitlines()[-1] == "COPIA: VALE"


def test_solo_validar_no_carga_el_registro_ni_aplica_el_criterio(
    lector: ModuleType,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import botsito.config.registro as registro

    def prohibido(*_: object, **__: object) -> None:
        raise AssertionError("la pasada previa no lo usa")

    for nombre in (
        "cargar_criterio",
        "rejilla_del_registro",
        "reloj_del_registro",
        "leer_aperturas",
        "aperturas_distintas",
        "veredicto",
        "informe",
    ):
        monkeypatch.setattr(lector, nombre, prohibido)
    monkeypatch.setattr(registro, "cargar_registro", prohibido)
    codigo, lineas = _solo_validar(lector, _carpeta(tmp_path, _cadena_2030(2).bytes()), capsys)
    assert codigo == 0 and lineas[-1] == "COPIA: VALE"


def test_solo_validar_tambien_rechaza_los_nombres_raros(
    lector: ModuleType, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ficheros = _cadena_2030(1).bytes()
    carpeta = _carpeta(tmp_path, [*ficheros, ("journal_20300107 (2).jsonl", ficheros[0][1])])
    assert lector.main([str(carpeta), "--commit", "HEAD", "--solo-validar"], RAIZ) == 2
    impreso = capsys.readouterr()
    assert impreso.out == "" and "journal_20300107 (2).jsonl" in impreso.err
