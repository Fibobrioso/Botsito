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
