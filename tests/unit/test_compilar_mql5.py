"""La ruta de compilacion y de pruebas de la capa de MT5 (`botsito.mql5bridge.compilar`;
trabajo/ea-conexion, respuesta a la PARADA, punto 2), sin MetaTrader: la CI es Linux. Lo que se
prueba aqui es lo que no necesita MetaEditor ni el terminal: leer su log, la puerta, exportar del
indice, sustituir a proposito, el fichero de arranque y la comparacion con el golden. Cada cosa en
los dos sentidos. La compilacion y el script de pruebas, de verdad, en los anexos de la rama.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from botsito.mql5bridge.compilar import (
    FICHERO_CAPA,
    Compilacion,
    CompilarError,
    comparar_con_golden,
    comprobar_capa_hash,
    exportar,
    exportar_herramienta,
    ini_de_pruebas,
    instalar,
    instalar_herramienta,
    leer_log,
    log_para_anexo,
    resumen_de_resultado,
    sustituir,
)
from botsito.mql5bridge.journal import CLAVES, GENESIS, canonica

RAIZ = Path(__file__).resolve().parents[2]
FASE0 = RAIZ / "docs" / "validation" / "anexos" / "EA-CONEXION" / "fase0"
GOLDEN = RAIZ / "tests" / "golden" / "journal"


def _como_metaeditor(texto: str) -> bytes:
    """Un log como lo escribe MetaEditor: UTF-16LE con BOM y CRLF (medido en la fase 0)."""
    return b"\xff\xfe" + ("\r\n".join(texto.splitlines()) + "\r\n").encode("utf-16-le")


def _log_de_fase0(nombre: str) -> bytes:
    return _como_metaeditor((FASE0 / nombre).read_text(encoding="utf-8"))


def _compilacion(errores: int, ex5: Path | None) -> Compilacion:
    return Compilacion("mql5/Experts/X.mq5", "0" * 64, b"", "", errores, (), 1, ex5)


def test_el_log_de_la_fase_0_se_lee_en_los_dos_sentidos() -> None:
    _, errores, avisos = leer_log(_log_de_fase0("compilar-medirdemoftmo-ok.log"))
    assert (errores, avisos) == (0, ())
    _, errores, _ = leer_log(_log_de_fase0("compilar-error-provocado.log"))
    assert errores == 1
    with pytest.raises(CompilarError, match="Result"):
        leer_log(_como_metaeditor("X.mq5 : information: compiling X.mq5\n"))


def test_los_avisos_se_listan_y_se_cuentan() -> None:
    texto = "X.mq5(3,1) : warning 43: possible loss of data\nResult: 0 errors, 1 warnings, 9 ms\n"
    _, errores, avisos = leer_log(_como_metaeditor(texto))
    assert (errores, len(avisos)) == (0, 1)
    with pytest.raises(CompilarError, match="avisos"):
        leer_log(_como_metaeditor(texto.replace("1 warnings", "2 warnings")))


def test_la_puerta_es_cero_errores_y_el_ex5_no_el_codigo_de_salida(tmp_path: Path) -> None:
    ex5 = tmp_path / "X.ex5"
    ex5.write_bytes(b"x")
    assert _compilacion(0, ex5).pasa
    assert not _compilacion(1, ex5).pasa
    assert not _compilacion(0, None).pasa
    assert not _compilacion(0, tmp_path / "no-existe.ex5").pasa


def test_el_log_del_anexo_va_en_utf8_y_lf_con_el_sha_del_original(tmp_path: Path) -> None:
    original = _log_de_fase0("compilar-medirdemoftmo-ok.log")
    texto, errores, avisos = leer_log(original)
    ex5 = tmp_path / "X.ex5"
    ex5.write_bytes(b"x")
    c = Compilacion("mql5/Experts/X.mq5", "a" * 64, original, texto, errores, avisos, 1, ex5)
    anexo = log_para_anexo(c, [("mql5/X.mqh", "!=", "==")])
    assert "\r" not in anexo and anexo.endswith("\n")
    assert "PASA" in anexo and "sustitucion a proposito" in anexo
    assert hashlib.sha256(original).hexdigest() in anexo


def _repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    (repo / "mql5" / "Experts").mkdir(parents=True)
    (repo / "otro").mkdir()
    (repo / "mql5" / "Experts" / "X.mq5").write_text("estadiado\n", encoding="utf-8")
    (repo / "otro" / "Y.txt").write_text("fuera\n", encoding="utf-8")
    for orden in (["init", "-q"], ["add", "-A"]):
        subprocess.run(["git", "-C", str(repo), *orden], check=True, capture_output=True)
    return repo


def test_exportar_copia_mql5_del_indice_y_nada_mas(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "mql5" / "Experts" / "X.mq5").write_text("sin estadiar\n", encoding="utf-8")
    destino = tmp_path / "copia"
    assert exportar(repo, destino) == ["mql5/Experts/X.mq5"]
    assert (destino / "mql5" / "Experts" / "X.mq5").read_text(encoding="utf-8") == "estadiado\n"
    assert not (destino / "otro").exists()


def test_exportar_sin_mql5_en_el_indice_falla(tmp_path: Path) -> None:
    repo = tmp_path / "vacio"
    repo.mkdir()
    subprocess.run(["git", "-C", str(repo), "init", "-q"], check=True, capture_output=True)
    with pytest.raises(CompilarError, match="indice"):
        exportar(repo, tmp_path / "copia")


def _repo_con_herramienta(tmp_path: Path) -> Path:
    """El repo de `_repo` con una herramienta estadiada en `tools/mql5/` (D6 de f17-historial)."""
    repo = _repo(tmp_path)
    (repo / "tools" / "mql5").mkdir(parents=True)
    (repo / "tools" / "mql5" / "H.mq5").write_text("herramienta\n", encoding="utf-8")
    (repo / "tools" / "mql5" / "Otra.mq5").write_text("otra\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True, capture_output=True)
    return repo


def test_exportar_herramienta_copia_esa_y_mql5_y_la_capa_no_cambia(tmp_path: Path) -> None:
    repo = _repo_con_herramienta(tmp_path)
    destino = tmp_path / "copia"
    assert exportar_herramienta(repo, destino, "tools/mql5/H.mq5") == [
        "mql5/Experts/X.mq5",
        "tools/mql5/H.mq5",
    ]
    assert (destino / "tools" / "mql5" / "H.mq5").read_text(encoding="utf-8") == "herramienta\n"
    assert not (destino / "tools" / "mql5" / "Otra.mq5").exists()
    # el camino de la capa sigue copiando solo mql5/, aunque haya herramientas en el indice
    capa = tmp_path / "capa"
    assert exportar(repo, capa) == ["mql5/Experts/X.mq5"]
    assert not (capa / "tools").exists()


@pytest.mark.parametrize(
    "fuente",
    ["mql5/Experts/X.mq5", "tools/mql5/sub/H.mq5", "tools/mql5/H.mqh", "../tools/mql5/H.mq5"],
)
def test_exportar_herramienta_rechaza_lo_que_no_es_una_herramienta(
    tmp_path: Path, fuente: str
) -> None:
    repo = _repo_con_herramienta(tmp_path)
    with pytest.raises(CompilarError, match="no es una herramienta"):
        exportar_herramienta(repo, tmp_path / "copia", fuente)


def test_exportar_herramienta_exige_que_este_en_el_indice(tmp_path: Path) -> None:
    repo = _repo_con_herramienta(tmp_path)
    (repo / "tools" / "mql5" / "Nueva.mq5").write_text("sin estadiar\n", encoding="utf-8")
    with pytest.raises(CompilarError, match="indice"):
        exportar_herramienta(repo, tmp_path / "copia", "tools/mql5/Nueva.mq5")


def test_una_herramienta_se_instala_en_scripts_y_la_capa_donde_iba(tmp_path: Path) -> None:
    ex5 = tmp_path / "H.ex5"
    ex5.write_bytes(b"ex5")
    datos = tmp_path / "terminal"
    h = Compilacion("tools/mql5/H.mq5", "0" * 64, b"", "", 0, (), 1, ex5)
    assert instalar_herramienta(h, datos) == datos / "MQL5" / "Scripts" / "Botsito" / "H.ex5"
    # la capa no se instala por el camino de las herramientas, ni una herramienta por el de la capa
    with pytest.raises(CompilarError, match="no es una herramienta"):
        instalar_herramienta(_compilacion(0, ex5), datos)
    with pytest.raises(CompilarError, match="solo se instalan"):
        instalar(h, datos)
    capa = Compilacion("mql5/Experts/X.mq5", "0" * 64, b"", "", 0, (), 1, ex5)
    assert instalar(capa, datos) == datos / "MQL5" / "Experts" / "Botsito" / "H.ex5"


def test_sustituir_exige_una_sola_aparicion(tmp_path: Path) -> None:
    f = tmp_path / "a.mqh"
    f.write_text("x != y;\n", encoding="utf-8")
    sustituir(tmp_path, "a.mqh", "!=", "==")
    assert f.read_text(encoding="utf-8") == "x == y;\n"
    with pytest.raises(CompilarError, match="0 veces"):
        sustituir(tmp_path, "a.mqh", "!=", "==")
    f.write_text("a; a;\n", encoding="utf-8")
    with pytest.raises(CompilarError, match="2 veces"):
        sustituir(tmp_path, "a.mqh", "a;", "b;")


def test_el_ini_lanza_el_script_y_cierra_el_terminal() -> None:
    ini = ini_de_pruebas("XYZ.prueba")
    assert ini.startswith("[StartUp]\r\n")
    assert "Script=Botsito\\BotsitoPruebasCapa\r\n" in ini
    assert "Symbol=XYZ.prueba\r\n" in ini and "ShutdownTerminal=1\r\n" in ini


def test_comparar_con_el_golden_en_los_dos_sentidos(tmp_path: Path) -> None:
    for g in GOLDEN.rglob("*.jsonl"):
        destino = tmp_path / g.relative_to(GOLDEN)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(g.read_bytes())
    assert comparar_con_golden(tmp_path, GOLDEN) == []
    roto = tmp_path / "rota" / "journal_20261028.jsonl"
    roto.write_bytes(roto.read_bytes().replace(b"REASON_REMOVE", b"REASON_REMOVF"))
    assert comparar_con_golden(tmp_path, GOLDEN) == [
        "rota/journal_20261028.jsonl: distinto del golden"
    ]
    roto.unlink()
    assert comparar_con_golden(tmp_path, GOLDEN) == [
        "rota/journal_20261028.jsonl: el script no lo escribio"
    ]


GOLDEN_V2 = RAIZ / "tests" / "golden" / "journal_v2"
GOLDEN_V3 = RAIZ / "tests" / "golden" / "journal_v3"


def _generado_de_ejemplo(cuerpo: bytes) -> tuple[bytes, str]:
    """Un Generado.mqh minimo con su linea de hash bien calculada, y ese hash."""
    h = hashlib.sha256(cuerpo).hexdigest()
    return cuerpo + f'const string CAPA_HASH = "{h}";\n'.encode(), h


def _journal_con(h: str, v: int = 3) -> bytes:
    """Una linea `arranque` del golden v2 con `capa_hash` = h (y la version `v`; desde R6a.8, la
    que escribe el script es la 3)."""
    o = json.loads((GOLDEN_V2 / "rota" / "journal_20261028.jsonl").read_bytes().split(b"\n")[0])
    o = {**o, "v": v, "seq": 1, "prev": GENESIS, "capa_hash": h if v >= 2 else None}
    return canonica({k: o[k] for k in CLAVES}) + b"\n"


def test_el_capa_hash_del_script_en_los_dos_sentidos(tmp_path: Path) -> None:
    """Respuesta del consultor a la PARADA de R6a.2, punto 6: el journal aparte que escribe el
    script con el CAPA_HASH real tiene que validar en la version que escribe hoy el script (la v3
    desde R6a.8, D3 de trabajo/rejilla-h4-servidor) y llevar el hash recalculado del
    Generado.mqh."""
    generado, h = _generado_de_ejemplo(b"// cuerpo\nconst int P_X = 1;\n")
    f = tmp_path / FICHERO_CAPA
    f.parent.mkdir(parents=True)
    f.write_bytes(_journal_con(h))
    assert comprobar_capa_hash(tmp_path, generado) == []
    # hash distinto: el del journal es de OTRO Generado.mqh
    otro, _ = _generado_de_ejemplo(b"// cuerpo\nconst int P_X = 2;\n")
    malos = comprobar_capa_hash(tmp_path, otro)
    assert len(malos) == 1 and "no es el del Generado.mqh del repo" in malos[0]
    # un journal v1 (capa_hash null) no sirve, ni uno v2 (la version de antes de R6a.8)
    for v in (1, 2):
        f.write_bytes(_journal_con(h, v=v))
        assert f"es v{v}, no v3" in comprobar_capa_hash(tmp_path, generado)[0]
    # un journal que no valida
    f.write_bytes(_journal_con(h)[:-1])
    assert "no valida" in comprobar_capa_hash(tmp_path, generado)[0]
    # fichero ausente
    f.unlink()
    assert comprobar_capa_hash(tmp_path, generado) == [
        f"{FICHERO_CAPA.as_posix()}: el script no lo escribio"
    ]
    # un Generado.mqh sin su linea de hash
    f.write_bytes(_journal_con(h))
    assert "lineas de CAPA_HASH" in comprobar_capa_hash(tmp_path, b"// sin hash\n")[0]


def test_el_capa_hash_del_script_no_esta_bajo_el_golden() -> None:
    """Si estuviera, `comparar_con_golden` exigiria un fichero que cambia con cada regeneracion."""
    for golden in (GOLDEN_V2, GOLDEN_V3):
        assert not (golden / FICHERO_CAPA).exists()
        assert not list(golden.rglob(FICHERO_CAPA.name))


def test_el_resumen_del_script() -> None:
    assert resumen_de_resultado("OK|a\nRESUMEN|ok=18|fallos=0\n") == (18, 0)
    assert resumen_de_resultado("FALLO|a\nRESUMEN|ok=17|fallos=1\n") == (17, 1)
    with pytest.raises(CompilarError, match="RESUMEN"):
        resumen_de_resultado("OK|a\n")
