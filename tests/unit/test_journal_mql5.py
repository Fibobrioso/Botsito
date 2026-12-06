"""El journal de la capa de MT5: la v1 (trabajo/ea-conexion, R6a.1) contra el golden de
`tests/golden/journal/`, la v2 (trabajo/capa-generada, R6a.2: `capa_hash` lleno en todas las
lineas) contra el de `tests/golden/journal_v2/`, y la v3 (trabajo/rejilla-h4-servidor, R6a.8: el
evento `vela_h4`) contra el de `tests/golden/journal_v3/`; cada regla del formato rota a proposito
en los dos sentidos (lo bueno pasa, lo roto no). El lector lee cada fichero por la version que
declara.

El golden lo escribe en MQL5 el script de pruebas (`mql5/Scripts/BotsitoPruebasCapa.mq5`) con el
mismo escritor que el EA, byte a byte (la prueba cruzada; la salida del script, en los anexos de la
rama). La CI no tiene MetaTrader: aqui se valida el golden, que esta en git.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import pytest

from botsito.mql5bridge.journal import (
    CLAVES,
    GENESIS,
    JournalError,
    canonica,
    hash_linea,
    leer,
    main,
)

GOLDEN = Path(__file__).resolve().parents[1] / "golden" / "journal"
CONTINUA = ("continua/journal_20261026.jsonl", "continua/journal_20261027.jsonl")
ROTA = "rota/journal_20261028.jsonl"
# El hash de la ultima linea de cada cadena del golden. La ultima linea no la encadena ninguna otra:
# fijar su hash aqui hace que cambiar CUALQUIER byte del golden rompa un test (README de golden/).
FINAL_CONTINUA = "e493bc768389a9c7199ca71a894230f0434340f2d1b29c404d2b3c2c5ece43e3"
FINAL_ROTA = "0d2df27139c2ef79ce126ee1f4309fa9a6546a17fe707245e450fcf231a9154b"


def _golden(*nombres: str) -> list[tuple[str, bytes]]:
    return [(n, (GOLDEN / n).read_bytes()) for n in nombres]


def _lineas(contenido: bytes) -> list[bytes]:
    return contenido[:-1].split(b"\n")


def _rehacer(lineas: list[bytes]) -> bytes:
    return b"".join(x + b"\n" for x in lineas)


def _reencadenar(objetos: list[dict[str, Any]]) -> bytes:
    """Escribe objetos como un journal valido: seq y prev recalculados (para romper UNA cosa)."""
    prev, salida = GENESIS, []
    for i, o in enumerate(objetos, start=1):
        o = {**o, "seq": i, "prev": prev}
        b = canonica({k: o[k] for k in CLAVES})
        salida.append(b)
        prev = hash_linea(b)
    return _rehacer(salida)


def _objetos(nombre: str) -> list[dict[str, Any]]:
    return [json.loads(x) for x in _lineas((GOLDEN / nombre).read_bytes())]


# --- el golden ------------------------------------------------------------------------------


def test_el_golden_continuo_es_una_sola_cadena_entre_dias_y_reinicios() -> None:
    lineas = leer(_golden(*CONTINUA))
    assert [x.objeto["seq"] for x in lineas] == list(range(1, len(lineas) + 1))
    assert [x.objeto["prev"] for x in lineas].count(GENESIS) == 1
    arranques = [
        x.objeto["datos"]["cadena_anterior"] for x in lineas if x.objeto["ev"] == "arranque"
    ]
    assert arranques == ["ninguna", "sigue"]
    assert {x.fichero for x in lineas} == set(CONTINUA)
    assert lineas[-1].hash == FINAL_CONTINUA


def test_el_golden_de_la_cadena_rota_empieza_desde_ceros_con_su_arranque() -> None:
    lineas = leer(_golden(ROTA))
    primera = lineas[0].objeto
    assert (primera["ev"], primera["seq"], primera["prev"]) == ("arranque", 1, GENESIS)
    assert primera["datos"]["cadena_anterior"] == "rota"
    assert lineas[-1].hash == FINAL_ROTA


def test_el_hash_es_sha256_de_los_bytes_de_la_linea_sin_el_lf() -> None:
    contenido = (GOLDEN / CONTINUA[0]).read_bytes()
    a, b = _lineas(contenido)[:2]
    assert json.loads(b)["prev"] == hash_linea(a)
    assert json.loads(b)["prev"] != hash_linea(a + b"\n")


def _un_segundo_mas(linea: bytes) -> bytes:
    """La misma linea con srv y gmt un segundo despues: sigue siendo valida por si sola (canonica,
    con su desfase y su prev), asi que solo la caza la cadena."""
    o = json.loads(linea)
    for k in ("srv", "gmt"):
        o[k] = (datetime.fromisoformat(o[k]) + timedelta(seconds=1)).isoformat()
    return canonica(o)


def test_cambiar_una_linea_rompe_la_cadena_o_el_hash_final() -> None:
    for cadena, final in ((CONTINUA, FINAL_CONTINUA), ((ROTA,), FINAL_ROTA)):
        ficheros = _golden(*cadena)
        posiciones = [(f, i) for f, (_, c) in enumerate(ficheros) for i in range(len(_lineas(c)))]
        for f, i in posiciones:
            lineas = _lineas(ficheros[f][1])
            lineas[i] = _un_segundo_mas(lineas[i])
            cambiado = [*ficheros[:f], (ficheros[f][0], _rehacer(lineas)), *ficheros[f + 1 :]]
            if (f, i) != posiciones[-1]:
                with pytest.raises(JournalError, match="prev"):
                    leer(cambiado)
            else:  # la ultima no la encadena ninguna: la caza el hash final fijado
                assert leer(cambiado)[-1].hash != final


# --- cada regla, en los dos sentidos ----------------------------------------------------------


def test_bom_cr_y_ultima_linea_truncada_se_rechazan() -> None:
    bueno = (GOLDEN / ROTA).read_bytes()
    assert leer([("x", bueno)])
    with pytest.raises(JournalError, match="BOM"):
        leer([("x", b"\xef\xbb\xbf" + bueno)])
    with pytest.raises(JournalError, match="CR"):
        leer([("x", bueno.replace(b"\n", b"\r\n"))])
    with pytest.raises(JournalError, match="truncada"):
        leer([("x", bueno[:-1])])
    with pytest.raises(JournalError, match="truncada"):
        leer([("x", bueno[:-20])])


def test_la_forma_canonica_es_obligatoria() -> None:
    # en la ULTIMA linea, que no encadena ninguna otra: si fallara, solo podria ser por la forma
    lineas = _lineas(_reencadenar(_objetos(ROTA)[:2]))
    assert leer([("x", _rehacer(lineas))])
    con_espacio = [lineas[0], lineas[1].replace(b'"v":1,', b'"v": 1,', 1)]
    with pytest.raises(JournalError, match="canonica"):
        leer([("x", _rehacer(con_espacio))])
    escapado = [lineas[0], lineas[1].replace("ñ".encode(), b"\\u00f1")]
    assert escapado[1] != lineas[1]
    with pytest.raises(JournalError, match="canonica"):
        leer([("x", _rehacer(escapado))])


def test_las_claves_y_su_orden() -> None:
    objetos = _objetos(ROTA)
    assert leer([("x", _reencadenar(objetos))])
    desordenado = [{"seq": o["seq"], **{k: v for k, v in o.items() if k != "seq"}} for o in objetos]
    with pytest.raises(JournalError, match="claves"):
        leer(
            [
                (
                    "x",
                    _rehacer(
                        [
                            json.dumps(o, ensure_ascii=False, separators=(",", ":")).encode()
                            for o in desordenado
                        ]
                    ),
                )
            ]
        )
    with pytest.raises(JournalError, match="claves"):
        sobra = [{**o, "login": 1} for o in objetos]
        leer(
            [
                (
                    "x",
                    _rehacer(
                        [
                            json.dumps(o, ensure_ascii=False, separators=(",", ":")).encode()
                            for o in sobra
                        ]
                    ),
                )
            ]
        )


def test_las_reservadas_valen_null_en_v1() -> None:
    objetos = _objetos(ROTA)
    assert leer([("x", _reencadenar(objetos))])
    for clave in ("regla", "condicion", "capa_hash", "spec_hash", "risk_hash", "ambiguas"):
        with pytest.raises(JournalError, match=clave):
            leer([("x", _reencadenar([{**objetos[0], clave: "algo"}, *objetos[1:]]))])


def test_version_seq_y_desfase() -> None:
    objetos = _objetos(ROTA)
    assert leer([("x", _reencadenar(objetos))])
    # una version que el lector no conoce (hasta trabajo/capa-generada era la 2 y hasta
    # trabajo/rejilla-h4-servidor la 3; desde alli son la v2 y la v3 del formato, y sus reglas las
    # prueban los tests del final)
    for v in (4, 0, "1", True):
        with pytest.raises(JournalError, match="version"):
            leer([("x", _reencadenar([{**o, "v": v} for o in objetos]))])
    with pytest.raises(JournalError, match="desfase"):
        leer([("x", _reencadenar([{**objetos[0], "desfase_s": 7199}, *objetos[1:]]))])
    with pytest.raises(JournalError, match="hora"):
        leer([("x", _reencadenar([{**objetos[0], "srv": "2026.10.28 09:00:00"}, *objetos[1:]]))])
    lineas = _lineas(_reencadenar(objetos))
    hueco = [json.loads(x) for x in lineas]
    hueco[2]["seq"] = 4
    with pytest.raises(JournalError):
        leer([("x", _rehacer([canonica(o) for o in hueco]))])


def test_el_prev_encadena_y_solo_una_cadena_rota_empieza_de_cero() -> None:
    a = (GOLDEN / CONTINUA[0]).read_bytes()
    b = (GOLDEN / CONTINUA[1]).read_bytes()
    assert leer([("a", a), ("b", b)])
    with pytest.raises(JournalError, match="prev"):
        leer([("b", b)])  # el segundo dia solo: su primer prev no tiene linea anterior
    with pytest.raises(JournalError, match="prev"):
        leer([("b", b), ("a", a)])
    # una cadena nueva en medio: valida si la abre un arranque con cadena rota, y no si no
    rota = (GOLDEN / ROTA).read_bytes()
    assert leer([("a", a), ("b", b), ("r", rota)])
    sin_rota = _reencadenar(
        [
            {
                **_objetos(ROTA)[0],
                "datos": {**_objetos(ROTA)[0]["datos"], "cadena_anterior": "ninguna"},
            }
        ]
    )
    with pytest.raises(JournalError, match="cadena nueva"):
        leer([("a", a), ("b", b), ("r", sin_rota)])


def test_los_datos_de_cada_evento_sin_login_ni_dinero() -> None:
    objetos = _objetos(ROTA)
    assert leer([("x", _reencadenar(objetos))])
    cuenta = next(o for o in objetos if o["ev"] == "cuenta")
    for extra in ({"login": 1}, {"saldo": 0}, {"balance": 0}):
        roto = [o if o is not cuenta else {**o, "datos": {**o["datos"], **extra}} for o in objetos]
        with pytest.raises(JournalError, match="datos"):
            leer([("x", _reencadenar(roto))])
    with pytest.raises(JournalError, match="evento"):
        leer([("x", _reencadenar([*objetos[:1], {**objetos[1], "ev": "orden"}]))])
    sesiones = next(o for o in _objetos(CONTINUA[0]) if o["ev"] == "sesiones")
    assert leer([("x", _reencadenar([sesiones]))])
    sin_domingo = {**sesiones["datos"]["trade"]}
    del sin_domingo["SUNDAY"]
    with pytest.raises(JournalError, match="trade"):
        leer(
            [
                (
                    "x",
                    _reencadenar(
                        [{**sesiones, "datos": {**sesiones["datos"], "trade": sin_domingo}}]
                    ),
                )
            ]
        )


def test_la_cli_valida_y_dice_no_valido(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(GOLDEN / n) for n in CONTINUA]) == 0
    assert FINAL_CONTINUA in capsys.readouterr().out
    roto = tmp_path / "j.jsonl"
    roto.write_bytes((GOLDEN / ROTA).read_bytes()[:-1])
    assert main([str(roto)]) == 1
    assert "NO VALIDO" in capsys.readouterr().out


# --- la v2 (trabajo/capa-generada, R6a.2) -----------------------------------------------------

GOLDEN_V2 = Path(__file__).resolve().parents[1] / "golden" / "journal_v2"
# El hash fijo de prueba del golden v2: no depende de lo generado (respuesta del consultor a la
# PARADA de la fase 0, punto 6); el script de pruebas de MQL5 escribe este mismo valor.
CAPA_HASH_PRUEBA = "0123456789abcdef" * 4
FINAL_CONTINUA_V2 = "828b6d6f96c2f349ac2d112ec1f45dab2ef7fd8d5acc42611db706e678754aee"
FINAL_ROTA_V2 = "54f31263429ab050359074debef88c6abdd79fa47cf2ccac86839dc65464a31f"


def _golden_v2(*nombres: str) -> list[tuple[str, bytes]]:
    return [(n, (GOLDEN_V2 / n).read_bytes()) for n in nombres]


def test_el_golden_v2_valida_con_capa_hash_en_todas_las_lineas() -> None:
    for cadena, final in ((CONTINUA, FINAL_CONTINUA_V2), ((ROTA,), FINAL_ROTA_V2)):
        lineas = leer(_golden_v2(*cadena))
        assert {x.objeto["v"] for x in lineas} == {2}
        assert {x.objeto["capa_hash"] for x in lineas} == {CAPA_HASH_PRUEBA}
        assert lineas[-1].hash == final


def test_el_golden_v2_son_los_casos_del_v1_linea_a_linea() -> None:
    """Mismos eventos y datos; cambian solo `v`, `capa_hash` y la cadena (`prev`)."""
    iguales = [k for k in CLAVES if k not in ("v", "capa_hash", "prev")]
    for nombre in (*CONTINUA, ROTA):
        v1 = _objetos(nombre)
        v2 = [json.loads(x) for x in _lineas((GOLDEN_V2 / nombre).read_bytes())]
        assert len(v1) == len(v2), nombre
        for a, b in zip(v1, v2, strict=True):
            assert {k: a[k] for k in iguales} == {k: b[k] for k in iguales}, nombre


def test_en_v2_capa_hash_es_un_hash_y_las_demas_reservadas_null() -> None:
    objetos = [json.loads(x) for x in _lineas((GOLDEN_V2 / ROTA).read_bytes())]
    assert leer([("x", _reencadenar(objetos))])
    for malo in (None, "", CAPA_HASH_PRUEBA.upper(), CAPA_HASH_PRUEBA[:-1], 7):
        with pytest.raises(JournalError, match="capa_hash"):
            leer([("x", _reencadenar([{**objetos[0], "capa_hash": malo}, *objetos[1:]]))])
    # en una linea que no es la primera, tambien
    with pytest.raises(JournalError, match="capa_hash"):
        leer([("x", _reencadenar([*objetos[:-1], {**objetos[-1], "capa_hash": None}]))])
    for clave in ("regla", "condicion", "spec_hash", "risk_hash", "ambiguas"):
        with pytest.raises(JournalError, match=clave):
            leer([("x", _reencadenar([{**objetos[0], clave: "algo"}, *objetos[1:]]))])


def test_cada_fichero_se_lee_por_su_version_y_no_hay_cadena_mixta() -> None:
    # los dos golden validan, cada uno con su version
    assert leer(_golden(*CONTINUA))
    assert leer(_golden_v2(*CONTINUA))
    # una v2 detras de una v1 (o al reves) en la misma llamada, no: ni siquiera con un arranque
    # con la cadena rota, que es lo que escribe un EA v2 sobre un journal v1
    for a, b in ((_golden(*CONTINUA), _golden_v2(ROTA)), (_golden_v2(*CONTINUA), _golden(ROTA))):
        with pytest.raises(JournalError, match="mixta"):
            leer([*a, *b])
    # y dentro de un mismo fichero
    objetos = _objetos(ROTA)
    mezcla = [objetos[0], *({**o, "v": 2, "capa_hash": CAPA_HASH_PRUEBA} for o in objetos[1:])]
    with pytest.raises(JournalError, match="mixta"):
        leer([("x", _reencadenar(mezcla))])


def test_la_cli_dice_la_version_y_el_capa_hash(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(GOLDEN_V2 / n) for n in CONTINUA]) == 0
    salida = capsys.readouterr().out
    assert "formato v2" in salida and f"capa_hash: {CAPA_HASH_PRUEBA}" in salida
    assert FINAL_CONTINUA_V2 in salida
    assert main([str(GOLDEN / n) for n in CONTINUA]) == 0
    salida = capsys.readouterr().out
    assert "formato v1" in salida and "capa_hash:" not in salida


# --- la v3 (trabajo/rejilla-h4-servidor, R6a.8) ----------------------------------------------

GOLDEN_V3 = Path(__file__).resolve().parents[1] / "golden" / "journal_v3"
FINAL_CONTINUA_V3 = "09de984cf3833b89d64232a8e8e0fa56d8fb370266bde993f82e496bd9a14170"
FINAL_ROTA_V3 = "54c4db678dd91ab83b965d93c8d5117e2ac217fa99aea5e095b6fbc86aaba44e"


def _golden_v3(*nombres: str) -> list[tuple[str, bytes]]:
    return [(n, (GOLDEN_V3 / n).read_bytes()) for n in nombres]


def _objetos_v3(nombre: str) -> list[dict[str, Any]]:
    return [json.loads(x) for x in _lineas((GOLDEN_V3 / nombre).read_bytes())]


def _vela_v3() -> dict[str, Any]:
    return next(o for o in _objetos_v3(ROTA) if o["ev"] == "vela_h4")


def test_el_golden_v3_valida_con_una_vela_h4_en_cada_cadena() -> None:
    for cadena, final in ((CONTINUA, FINAL_CONTINUA_V3), ((ROTA,), FINAL_ROTA_V3)):
        lineas = leer(_golden_v3(*cadena))
        assert {x.objeto["v"] for x in lineas} == {3}
        assert {x.objeto["capa_hash"] for x in lineas} == {CAPA_HASH_PRUEBA}
        assert any(x.objeto["ev"] == "vela_h4" for x in lineas)
        assert lineas[-1].hash == final


def test_el_golden_v3_es_el_v2_mas_las_lineas_vela_h4() -> None:
    """Sin las `vela_h4`, los mismos eventos y datos que el v2; cambian `v`, `seq` y `prev`. La
    apertura se repite tras el reinicio de `continua` (D2: tras cada arranque se repite)."""
    iguales = [k for k in CLAVES if k not in ("v", "seq", "prev")]
    for nombre in (*CONTINUA, ROTA):
        v2 = [json.loads(x) for x in _lineas((GOLDEN_V2 / nombre).read_bytes())]
        v3 = [o for o in _objetos_v3(nombre) if o["ev"] != "vela_h4"]
        assert [{k: o[k] for k in iguales} for o in v2] == [{k: o[k] for k in iguales} for o in v3]
    aperturas = [
        o["datos"]["apertura"] for n in CONTINUA for o in _objetos_v3(n) if o["ev"] == "vela_h4"
    ]
    assert aperturas == ["2026-10-26T20:00:00", "2026-10-26T20:00:00", "2026-10-27T00:00:00"]


def test_una_linea_vela_h4_valida_en_v3_y_no_en_v2() -> None:
    vela = _vela_v3()
    assert leer([("x", _reencadenar([vela]))])
    with pytest.raises(JournalError, match="vela_h4"):
        leer([("x", _reencadenar([{**vela, "v": 2}]))])
    # y en v1 tampoco (con capa_hash null, como pide la v1)
    with pytest.raises(JournalError, match="vela_h4"):
        leer([("x", _reencadenar([{**vela, "v": 1, "capa_hash": None}]))])


@pytest.mark.parametrize(
    "apertura",
    [
        "2026.10.26 20:00:00",
        "2026-10-26 20:00:00",
        "2026-10-26T20:00",
        "2026-10-26T20:00:00Z",
        "2026-10-26T20:00:00+02:00",
        "2026-13-26T20:00:00",
        "",
        0,
        None,
    ],
)
def test_apertura_con_otra_forma_no_valida(apertura: object) -> None:
    vela = _vela_v3()
    with pytest.raises(JournalError, match="apertura"):
        leer([("x", _reencadenar([{**vela, "datos": {"apertura": apertura}}]))])


def test_los_datos_de_vela_h4_son_solo_la_apertura() -> None:
    vela = _vela_v3()
    for datos in (
        {**vela["datos"], "precio": 1},
        {**vela["datos"], "cierre": "2026-10-26T23:59:59"},
        {},
        {"hora": vela["datos"]["apertura"]},
    ):
        with pytest.raises(JournalError, match="datos"):
            leer([("x", _reencadenar([{**vela, "datos": datos}]))])


def test_en_v3_capa_hash_es_un_hash_y_las_demas_reservadas_null() -> None:
    objetos = _objetos_v3(ROTA)
    assert leer([("x", _reencadenar(objetos))])
    for malo in (None, "", CAPA_HASH_PRUEBA.upper(), 7):
        with pytest.raises(JournalError, match="capa_hash"):
            leer([("x", _reencadenar([{**objetos[0], "capa_hash": malo}, *objetos[1:]]))])
    for clave in ("regla", "condicion", "spec_hash", "risk_hash", "ambiguas"):
        with pytest.raises(JournalError, match=clave):
            leer([("x", _reencadenar([{**objetos[0], clave: "algo"}, *objetos[1:]]))])


def test_no_hay_cadena_mixta_de_v2_y_v3() -> None:
    assert leer(_golden_v3(*CONTINUA))
    # entre ficheros: una v3 tras una v2, o al reves, ni con un arranque con la cadena rota
    for a, b in (
        (_golden_v2(*CONTINUA), _golden_v3(ROTA)),
        (_golden_v3(*CONTINUA), _golden_v2(ROTA)),
    ):
        with pytest.raises(JournalError, match="mixta"):
            leer([*a, *b])
    # dentro de un fichero: la cadena v2 del golden con sus ultimas lineas en v3
    objetos = [json.loads(x) for x in _lineas((GOLDEN_V2 / ROTA).read_bytes())]
    mezcla = [*objetos[:2], *({**o, "v": 3} for o in objetos[2:])]
    with pytest.raises(JournalError, match="mixta"):
        leer([("x", _reencadenar(mezcla))])


def test_sigue_de_fuera_solo_deja_que_la_primera_linea_siga_otra_cadena() -> None:
    """Para el lector de la rejilla (D4 a, `fichero_que_valida` de docs/plan/REJILLA-H4.yaml): el
    segundo dia, solo, no valida; con `sigue_de_fuera`, si. Todo lo demas se valida igual."""
    a, b = (GOLDEN_V3 / CONTINUA[0]).read_bytes(), (GOLDEN_V3 / CONTINUA[1]).read_bytes()
    with pytest.raises(JournalError, match="prev sin linea anterior"):
        leer([("b", b)])
    lineas = leer([("b", b)], sigue_de_fuera=True)
    assert lineas[0].objeto["seq"] > 1 and lineas[0].objeto["prev"] != GENESIS
    assert leer([("a", a), ("b", b)], sigue_de_fuera=True)
    # una linea cambiada dentro del fichero rompe igual
    partes = _lineas(b)
    partes[1] = _un_segundo_mas(partes[1])
    with pytest.raises(JournalError, match="prev"):
        leer([("b", _rehacer(partes))], sigue_de_fuera=True)
    # un hueco de seq dentro del fichero, igual
    objetos = [json.loads(x) for x in _lineas(b)]
    objetos[2]["seq"] += 1
    with pytest.raises(JournalError, match="seq"):
        leer([("b", _rehacer([canonica(o) for o in objetos]))], sigue_de_fuera=True)
    # y el enlace con el fichero anterior se sigue comprobando si se da el anterior
    rota = (GOLDEN_V3 / ROTA).read_bytes()
    with pytest.raises(JournalError, match="prev no es el hash"):
        leer([("r", rota), ("b", b)], sigue_de_fuera=True)
    # una cadena nueva en medio sin arranque rota, igual
    sin_rota = _reencadenar(
        [
            {
                **_objetos_v3(ROTA)[0],
                "datos": {**_objetos_v3(ROTA)[0]["datos"], "cadena_anterior": "ninguna"},
            }
        ]
    )
    assert leer([("b", b), ("r", rota)], sigue_de_fuera=True)
    with pytest.raises(JournalError, match="cadena nueva"):
        leer([("b", b), ("r", sin_rota)], sigue_de_fuera=True)


def test_la_cli_dice_formato_v3_y_lista_las_vela_h4(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(GOLDEN_V3 / n) for n in CONTINUA]) == 0
    salida = capsys.readouterr().out
    assert "formato v3" in salida and f"capa_hash: {CAPA_HASH_PRUEBA}" in salida
    assert FINAL_CONTINUA_V3 in salida
    assert 'vela_h4 {"apertura": "2026-10-27T00:00:00"}' in salida
