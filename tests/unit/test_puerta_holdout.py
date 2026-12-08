"""La puerta del holdout se niega, y se ve negar (ADR-0021 §3, ADR-0033).

Todo lo que abre de verdad se prueba en repositorios temporales. El `PREREGISTRO.md` del proyecto
esta RELLENO desde ADR-0096 (2026-11-19), sin ninguna pregunta declarada, y en el repositorio no
hay ninguna autorizacion: este fichero comprueba que, tal como esta, la puerta no deja pasar nada,
y lo comprueba sin depender de la marca de vacio ni de si el fichero esta commiteado o solo
estadiado (lo que tumbaba en `make check` cualquier edicion del fichero: PARADA 2 de
`METODO-FIDELIDAD-RENTABILIDAD.md`).
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path
from typing import Any

import pytest

from botsito.cases.holdout import (
    FICHERO_PREREGISTRO,
    FICHERO_RETIRADOS,
    MARCA_SIN_RELLENAR,
    PARTICIONES_RESERVADAS,
    RESERVADAS,
    HoldoutCerradoError,
    RepartoIlegibleError,
    abrir,
    casos_reservados,
    gastar_pregunta,
    huella_de_caso,
    leer_fichero,
    motivos_de_cierre,
    preguntas_del_preregistro,
    repartos_commiteables,
)
from botsito.comun.yaml_estricto import leer_yaml

REPO = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("particion", RESERVADAS)
def test_con_el_preregistro_relleno_la_puerta_sigue_cerrada(particion: str) -> None:
    """Sustituye, desde ADR-0096, al test que exigia la marca de vacio (`MARCA_SIN_RELLENAR`).

    Cuatro afirmaciones, y ninguna depende de si `PREREGISTRO.md` esta commiteado o solo estadiado:
    la puerta se niega nombrando ADR-0021 §3 y la autorizacion de la particion; no existe ninguna
    autorizacion en el repositorio real; el fichero real ya no lleva la marca (con el de antes de
    ADR-0096, este test ROMPE); y el fichero real no declara hoy ninguna pregunta. La rama que
    anada la primera -la del comando de medida de F26, ABIERTA y con su particion- cambia esta
    ultima afirmacion a la vista.
    """
    with pytest.raises(HoldoutCerradoError, match="ADR-0021 §3") as exc:
        abrir(REPO, particion, "P1")
    assert f"AUTORIZACION-{particion}.md" in str(exc.value)
    assert not list((REPO / "docs" / "validation").glob("AUTORIZACION-*.md"))
    texto = (REPO / FICHERO_PREREGISTRO).read_text(encoding="utf-8")
    assert MARCA_SIN_RELLENAR not in texto
    assert preguntas_del_preregistro(texto) == {}


def test_leer_material_del_holdout_real_pasa_por_la_puerta_y_se_niega() -> None:
    # la ruta no existe, y da igual: la puerta decide antes de abrir nada
    with pytest.raises(HoldoutCerradoError, match="holdout-2"):
        leer_fichero(REPO, "knowledge/cases/holdout/2/caso-xxxyyy-2026-05-07.yaml")
    # el README es libre
    assert leer_fichero(REPO, "knowledge/cases/holdout/1/README.md")
    with pytest.raises(ValueError, match="no esta en"):
        leer_fichero(REPO, "knowledge/cases/kit/config.yaml")


def test_los_casos_reservados_salen_de_la_asignacion_sin_abrir_nada() -> None:
    """Leer `particiones.yaml` no es abrir: es lo que dice que no se puede leer.

    La afirmacion es LA UNION EXACTA de todos los repartos commiteados, de los dos caminos, y no
    una cifra pegada. Hasta el 2026-09-21 esto decia `== dict.fromkeys(PARTICIONES_RESERVADAS, 8)`
    y se habria roto con el primer reparto nuevo; relajarlo a `>= 8` habria perdido la unica
    afirmacion mecanica que existe sobre el reparto. Esta version no se rompe al anadir un camino.

    Lo que NO hace, y aqui decia que si hasta el 2026-09-21: cazar un camino que quede FUERA del
    glob. La union no puede: sus dos lados pasan por `repartos_commiteables`. Quien lo caza es la
    enumeracion del final, que sale del disco. La afirmacion vive alli, junto a lo que la sostiene.
    """
    reservados = casos_reservados(REPO)
    esperado: dict[str, str] = {}
    for fichero in repartos_commiteables(REPO):
        doc = leer_yaml(fichero)
        for caso, particion in (doc.get("asignacion") or {}).items():
            if particion in RESERVADAS:
                esperado[str(caso)] = str(particion)
    assert reservados == esperado, "la puerta no ve todos los repartos, o ve de mas"
    assert esperado, "sin un solo reparto, esta prueba no afirma nada"
    # LA AFIRMACION SOBRE EL GLOB, y esta vez de verdad. Hasta el 2026-09-21 aqui habia un par
    # `{"kit", "fidelidad"}` pegado a mano, y el docstring decia que cazaba "un camino nuevo que
    # quede FUERA del glob". Era FALSO y esta medido: con un tercer camino
    # `knowledge/cases/marzo/eurusd-2026-03/particiones.yaml` con un `holdout-2` dentro, los DOS
    # lados de la igualdad de arriba usan `repartos_commiteables`, asi que el caso es invisible
    # para ambos y la igualdad se cumple igual. La enumeracion de abajo NO pasa por el glob: sale
    # del disco, y por eso si se rompe.
    cases = REPO / "knowledge" / "cases"
    del_disco = {
        f.parent.parent.relative_to(cases).as_posix() for f in cases.glob("*/*/particiones.yaml")
    }
    del_glob = {f.parent.parent.name for f in repartos_commiteables(REPO)}
    assert del_disco == del_glob, (
        f"hay repartos en el disco que la puerta no globea: {sorted(del_disco - del_glob)}. "
        f"Casos reservados invisibles para la puerta"
    )
    # Y el reparto concreto de la sesion 1, que sigue siendo el de ADR-0025: 8 por reservada.
    sesion_1 = leer_yaml(
        REPO / "knowledge" / "cases" / "kit" / "2026-09-09-sesion-01" / "particiones.yaml"
    )
    suyos = [p for p in sesion_1["asignacion"].values() if p in PARTICIONES_RESERVADAS]
    assert {p: suyos.count(p) for p in PARTICIONES_RESERVADAS} == dict.fromkeys(
        PARTICIONES_RESERVADAS, 8
    )
    assert "caso-eurusd-2026-05-14" in reservados  # el dia quemado sigue asignado a holdout-2


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        check=True,
        capture_output=True,
    )


def _repo(tmp_path: Path, preregistro: str, autorizacion: str | None) -> Path:
    (tmp_path / "docs" / "validation").mkdir(parents=True)
    (tmp_path / "docs" / "adr").mkdir(parents=True)
    (tmp_path / "docs" / "adr" / "0099-apertura.md").write_text("# 99\n", encoding="utf-8")
    (tmp_path / FICHERO_PREREGISTRO).write_text(preregistro, encoding="utf-8")
    if autorizacion is not None:
        (tmp_path / "docs" / "validation" / "AUTORIZACION-holdout-2.md").write_text(
            autorizacion, encoding="utf-8"
        )
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "x")
    return tmp_path


def blob_de(texto: str) -> str:
    """El sha que git da al blob de este contenido (`git hash-object`)."""
    datos = texto.encode("utf-8")
    return hashlib.sha1(b"blob %d\x00" % len(datos) + datos).hexdigest()  # noqa: S324


# El umbral y la pregunta van con numeros DISTINTOS a proposito: hay un test que hace
# `RELLENO.replace("0.8", "0.6")` y si la linea de la pregunta llevara 0.8 cambiaria dos sitios.
CONFIG_KAPPA = """simbolo: XXXYYY
dataset_prefijo: prueba-
ventana_local: {desde: "00:00", hasta: "15:00"}
sesiones:
  - {nombre: "07-11", desde: "07:00", hasta: "11:00"}
  - {nombre: "11-15", desde: "11:00", hasta: "15:00"}
anclajes_candidatos:
  - {etiqueta: madrid-00, hora: "00:00", huso: Europe/Madrid, coincide_con_sesiones: false}
  - {etiqueta: ny-17, hora: "17:00", huso: America/New_York, coincide_con_sesiones: true}
min_velas_ventana: 850
etiquetas: [compra, venta, no_trade]
particiones: {dev: 0, holdout-1: 1, holdout-2: 1, holdout-3: 0}
"""
RELLENO = (
    "# PREREGISTRO\n\numbral: 0.8\n\n## Preguntas\n\n"
    "- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | fidelidad de F26 sobre la "
    "particion\n"
)
BUENA = (
    "particion: holdout-2\nautorizado_por: el usuario\nfecha: 2026-10-01\nadr: ADR-0099\n"
    f"pregunta: P1\npreregistro_blob: {blob_de(RELLENO)}\n"
)


def test_con_todo_en_orden_se_abre(tmp_path: Path) -> None:
    repo = _repo(tmp_path, RELLENO, BUENA)
    assert motivos_de_cierre(repo, "holdout-2") == []
    abrir(repo, "holdout-2", "P1")  # no lanza
    # y la autorizacion es POR PARTICION: la de holdout-2 no abre holdout-1
    assert any("AUTORIZACION-holdout-1.md" in m for m in motivos_de_cierre(repo, "holdout-1"))


@pytest.mark.parametrize(
    ("preregistro", "autorizacion", "aguja"),
    [
        (f"# PREREGISTRO\n{MARCA_SIN_RELLENAR}\n", BUENA, "sigue vacio"),
        (RELLENO, None, "no hay autorizacion"),
        (RELLENO, BUENA.replace("holdout-2", "holdout-1"), "autoriza 'holdout-1'"),
        (RELLENO, BUENA.replace("ADR-0099", "ADR-0777"), "no es un ADR que exista"),
        (RELLENO, BUENA.replace("2026-10-01", "ayer"), "no es AAAA-MM-DD"),
        (RELLENO, "particion: holdout-2\n", "faltan"),
        (RELLENO, BUENA.replace(f"preregistro_blob: {blob_de(RELLENO)}\n", ""), "faltan"),
        (RELLENO, BUENA.replace(blob_de(RELLENO), "HEAD"), "no es un sha de blob"),
        (RELLENO, BUENA.replace(blob_de(RELLENO), "A" * 40), "no es un sha de blob"),
        (RELLENO, BUENA.replace(blob_de(RELLENO), "0" * 40), "cambio despues de autorizar"),
        (RELLENO, BUENA.replace("pregunta: P1", "pregunta: P9"), "no la tiene"),
        (
            RELLENO.replace("estado: ABIERTA", "estado: GASTADA"),
            BUENA.replace(
                blob_de(RELLENO),
                blob_de(RELLENO.replace("estado: ABIERTA", "estado: GASTADA")),
            ),
            "ya se gasto",
        ),
        (RELLENO, BUENA.replace("pregunta: P1\n", ""), "faltan"),
        (RELLENO, "particion: holdout-1\n" + BUENA, "claves repetidas"),
        (RELLENO, BUENA + "particion: holdout-1\n", "claves repetidas"),
    ],
)
def test_cada_motivo_de_cierre_salta_por_su_cuenta(
    tmp_path: Path, preregistro: str, autorizacion: str | None, aguja: str
) -> None:
    repo = _repo(tmp_path, preregistro, autorizacion)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert any(aguja in m for m in motivos), motivos
    with pytest.raises(HoldoutCerradoError):
        abrir(repo, "holdout-2", "P1")


def test_una_autorizacion_sin_commitear_no_autoriza(tmp_path: Path) -> None:
    """Dificil de activar sin querer y trivial de auditar: lo que no esta en git no cuenta, y
    tampoco un fichero commiteado y cambiado despues en el arbol."""
    repo = _repo(tmp_path, RELLENO, None)
    auto = repo / "docs" / "validation" / "AUTORIZACION-holdout-2.md"
    auto.write_text(BUENA, encoding="utf-8")
    assert any("no hay autorizacion" in m for m in motivos_de_cierre(repo, "holdout-2"))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "autoriza")
    assert motivos_de_cierre(repo, "holdout-2") == []
    (repo / FICHERO_PREREGISTRO).write_text(RELLENO + "umbral: 0.5\n", encoding="utf-8")
    assert any("no esta commiteado" in m for m in motivos_de_cierre(repo, "holdout-2"))


def test_cambiar_el_preregistro_despues_de_autorizar_cierra_la_puerta(tmp_path: Path) -> None:
    """El hueco que cierra `preregistro_blob`: rellenar, autorizar, abrir y despues mover un umbral.
    La autorizacion seguia valiendo y el fichero seguia commiteado y relleno."""
    repo = _repo(tmp_path, RELLENO, BUENA)
    assert motivos_de_cierre(repo, "holdout-2") == []  # la autorizacion valida abre
    cambiado = RELLENO.replace("0.8", "0.6")
    (repo / FICHERO_PREREGISTRO).write_text(cambiado, encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "baja el umbral despues de abrir")
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert any("cambio despues de autorizar" in m for m in motivos), motivos
    with pytest.raises(HoldoutCerradoError, match="autorizacion nueva"):
        abrir(repo, "holdout-2", "P1")
    # una autorizacion NUEVA sobre el pre-registro cambiado vuelve a abrir
    nueva = BUENA.replace(blob_de(RELLENO), blob_de(cambiado))
    (repo / "docs" / "validation" / "AUTORIZACION-holdout-2.md").write_text(nueva, encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "autoriza el pre-registro nuevo")
    assert motivos_de_cierre(repo, "holdout-2") == []


def test_el_blob_de_la_prueba_es_el_de_git(tmp_path: Path) -> None:
    repo = _repo(tmp_path, RELLENO, BUENA)
    salida = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", f"HEAD:{FICHERO_PREREGISTRO}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    assert salida == blob_de(RELLENO)


def test_un_bom_no_rompe_una_autorizacion_buena(tmp_path: Path) -> None:
    repo = _repo(tmp_path, RELLENO, "\ufeff" + BUENA)
    assert motivos_de_cierre(repo, "holdout-2") == []


def test_sin_el_ejecutable_de_git_se_cierra_con_un_motivo(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import botsito.cases.holdout as puerta

    repo = _repo(tmp_path, RELLENO, BUENA)

    def sin_git(_repo: Path, _ruta: str) -> str | None:
        raise FileNotFoundError("git")

    monkeypatch.setattr(puerta, "contenido_en_head", sin_git)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert any("no esta commiteado" in m for m in motivos), motivos


def test_sin_git_no_se_abre_nada(tmp_path: Path) -> None:
    (tmp_path / "docs" / "validation").mkdir(parents=True)
    (tmp_path / FICHERO_PREREGISTRO).write_text(RELLENO, encoding="utf-8")
    assert motivos_de_cierre(tmp_path, "holdout-1")
    assert motivos_de_cierre(tmp_path, "dev") == [
        f"'dev' no es una particion reservada {RESERVADAS}"
    ]


def test_una_pregunta_gastada_no_se_vuelve_a_abrir(tmp_path: Path) -> None:
    """El defecto que cierra la enmienda de ADR-0033 (2026-09-21), en sus cuatro pasos.

    Hasta hoy una autorizacion era de un solo uso POR VERSION DEL PRE-REGISTRO, no por pregunta:
    medido, cincuenta aperturas seguidas con el repositorio sin tocar y `git status` vacio. No se
    podia detectar sin que algo cambiara entre una y otra, porque `abrir` es pura -y sigue
    siendolo-. Lo que cambia es que ahora el COMANDO gasta la pregunta antes de leer.

    El paso 4 es el que se vio fallar antes del arreglo: re-firmar citando una pregunta ya gastada
    daba `motivos == []` y la puerta abria.
    """
    repo = _repo(tmp_path, RELLENO, BUENA)
    assert motivos_de_cierre(repo, "holdout-2") == []  # 1. la primera apertura pasa
    abrir(repo, "holdout-2", "P1")

    gastar_pregunta(repo, "P1")  # 2. lo que hace el comando, antes de leer
    # Y ya esta cerrada ANTES de commitear: el arbol deja de coincidir con HEAD.
    assert any("no esta commiteado" in m for m in motivos_de_cierre(repo, "holdout-2"))
    _git(repo, "commit", "-q", "-am", "gasta P1")

    with pytest.raises(HoldoutCerradoError, match="cambio despues de autorizar"):
        abrir(repo, "holdout-2", "P1")  # 3. la segunda apertura se niega

    # 4. Y la re-firma sobre el pre-registro con P1 ya gastada TAMPOCO abre, que es lo que hoy si
    #    hacia: el blob vuelve a cuadrar, y lo unico que queda en pie es el estado de la pregunta.
    gastado = (repo / FICHERO_PREREGISTRO).read_text(encoding="utf-8")
    (repo / "docs" / "validation" / "AUTORIZACION-holdout-2.md").write_text(
        BUENA.replace(blob_de(RELLENO), blob_de(gastado)), encoding="utf-8"
    )
    _git(repo, "commit", "-q", "-am", "re-firma citando P1 ya gastada")
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert any("ya se gasto" in m for m in motivos), motivos


def test_abrir_exige_la_pregunta_que_la_autorizacion_cita(tmp_path: Path) -> None:
    """`pregunta` es load-bearing: el acto de abrir DECLARA para que se abre, y se compara."""
    repo = _repo(tmp_path, RELLENO, BUENA)
    abrir(repo, "holdout-2", "P1")  # no lanza
    with pytest.raises(HoldoutCerradoError, match="autoriza la pregunta 'P1'"):
        abrir(repo, "holdout-2", "P2")


def test_gastar_una_pregunta_que_no_esta_o_ya_gastada(tmp_path: Path) -> None:
    repo = _repo(tmp_path, RELLENO, BUENA)
    with pytest.raises(HoldoutCerradoError, match="no declara la pregunta"):
        gastar_pregunta(repo, "P9")
    gastar_pregunta(repo, "P1")
    with pytest.raises(HoldoutCerradoError, match="no se gasta dos veces"):
        gastar_pregunta(repo, "P1")


# ---------------------------------------------------------------------------------------------
# UNA PREGUNTA, UNA PARTICION: la linea de la pregunta escribe la particion que abre, y la puerta
# cierra cualquier otra (rama `trabajo/kappa-una-particion`, D2 y D3). T6 a T8 usan solo
# `motivos_de_cierre` y `abrir`, que existen en `main`: alli fallan por lo que afirman, porque la
# puerta abre.
# ---------------------------------------------------------------------------------------------


def _con_pregunta(linea: str) -> tuple[str, str]:
    """El pre-registro de RELLENO con otra linea de P1, y la autorizacion BUENA (holdout-2, P1)
    anclada a ESE pre-registro: todo lo demas en orden, para que el unico motivo sea la linea."""
    preregistro = RELLENO.replace(RELLENO.splitlines()[-1], linea)
    return preregistro, BUENA.replace(blob_de(RELLENO), blob_de(preregistro))


def test_la_pregunta_de_otra_particion_no_abre_esta(tmp_path: Path) -> None:
    """T6: P1 escribe `holdout-1` y la autorizacion de `holdout-2`, valida en todo lo demas, cita
    P1: `holdout-2` sigue cerrada, con un motivo que nombra las dos. Hasta esta rama abria: una
    pregunta abria tantas particiones como autorizaciones la citaran."""
    preregistro, autorizacion = _con_pregunta(
        "- pregunta: P1 | estado: ABIERTA | particion: holdout-1 | de que va"
    )
    repo = _repo(tmp_path, preregistro, autorizacion)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert len(motivos) == 1, motivos
    assert "'holdout-1'" in motivos[0] and "'holdout-2'" in motivos[0]
    assert "una pregunta abre UNA particion" in motivos[0]
    with pytest.raises(HoldoutCerradoError, match="abre 'holdout-1', no 'holdout-2'"):
        abrir(repo, "holdout-2", "P1")


@pytest.mark.parametrize(
    "linea",
    [
        # la forma de hasta esta rama: sin el campo
        "- pregunta: P1 | estado: ABIERTA | de que va",
        "- pregunta: P1 | estado: ABIERTA",
        # el campo, vacio
        "- pregunta: P1 | estado: ABIERTA | particion: | de que va",
        "- pregunta: P1 | estado: ABIERTA | particion:",
        # el campo, pero no JUSTO despues del estado: no cuenta
        "- pregunta: P1 | estado: ABIERTA | de que va | particion: holdout-2",
        "- pregunta: P1 | estado: ABIERTA | de que va, particion: holdout-2",
    ],
)
def test_la_pregunta_sin_particion_no_abre(tmp_path: Path, linea: str) -> None:
    """T7: P1 no escribe su particion -sin el campo, vacio o fuera de su sitio- y la autorizacion
    es valida: cerrada, con su motivo. Niega por defecto (D3)."""
    preregistro, autorizacion = _con_pregunta(linea)
    repo = _repo(tmp_path, preregistro, autorizacion)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert len(motivos) == 1, motivos
    assert "no escribe que particion abre" in motivos[0]
    with pytest.raises(HoldoutCerradoError, match="no escribe que particion abre"):
        abrir(repo, "holdout-2", "P1")


@pytest.mark.parametrize(
    "nombre", ["holdout-2.5", "holdout-22", "holdout-2 bis", "HOLDOUT-2", "holdout-4", "dev"]
)
def test_la_pregunta_con_un_nombre_que_no_es_reservado_no_abre(tmp_path: Path, nombre: str) -> None:
    """T8: `particion:` con un nombre fuera de RESERVADAS -los que empiezan por `holdout-2`
    incluidos: el valor es el campo ENTERO (D2)- y la autorizacion de `holdout-2` valida: cerrada,
    con el motivo del nombre invalido."""
    preregistro, autorizacion = _con_pregunta(
        f"- pregunta: P1 | estado: ABIERTA | particion: {nombre} | de que va"
    )
    repo = _repo(tmp_path, preregistro, autorizacion)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert len(motivos) == 1, motivos
    assert f"escribe la particion {nombre!r}, que no es una particion reservada" in motivos[0]
    with pytest.raises(HoldoutCerradoError, match="no es una particion reservada"):
        abrir(repo, "holdout-2", "P1")


def test_una_pregunta_de_fidelidad_abre_su_particion(tmp_path: Path) -> None:
    """T9: P1 escribe `fidelidad-2` y la autorizacion es de `fidelidad-2`: abre. Las particiones
    de fidelidad valen igual que las del kit (RESERVADAS). Pasa tambien en `main`, que no miraba
    la linea: comprueba que la regla nueva no las deja fuera. Los blancos alrededor del valor no
    cuentan."""
    preregistro = RELLENO.replace("particion: holdout-2 |", "particion:  fidelidad-2  |")
    repo = _repo(tmp_path, preregistro, None)
    (repo / "docs" / "validation" / "AUTORIZACION-fidelidad-2.md").write_text(
        BUENA.replace("holdout-2", "fidelidad-2").replace(blob_de(RELLENO), blob_de(preregistro)),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "autoriza fidelidad-2")
    assert motivos_de_cierre(repo, "fidelidad-2") == []
    abrir(repo, "fidelidad-2", "P1")  # no lanza


def test_gastar_conserva_la_particion_de_la_linea(tmp_path: Path) -> None:
    """T10: gastar solo cambia el estado; la particion y el resto de la linea se quedan."""
    from botsito.cases.holdout import particiones_del_preregistro

    repo = _repo(tmp_path, RELLENO, BUENA)
    gastar_pregunta(repo, "P1")
    texto = (repo / FICHERO_PREREGISTRO).read_text(encoding="utf-8")
    assert texto == RELLENO.replace("estado: ABIERTA", "estado: GASTADA")
    assert preguntas_del_preregistro(texto) == {"P1": "GASTADA"}
    assert particiones_del_preregistro(texto) == {"P1": "holdout-2"}


def test_una_linea_de_pregunta_cuenta_en_todo_el_fichero() -> None:
    """D9: `preguntas_del_preregistro` lee TODO el fichero, no solo `## Preguntas` como decia su
    docstring hasta esta rama. Fija lo que hace -no se cambia-: una linea con la forma de una
    pregunta es una pregunta viva este donde este, y por eso ADR-0096 §5 prohibe escribir una de
    ejemplo en el pre-registro."""
    texto = (
        "# PREREGISTRO\n\n## Notas\n\n- pregunta: P7 | estado: ABIERTA | particion: holdout-3\n"
        "\n## Preguntas\n\n- pregunta: P1 | estado: ABIERTA | particion: holdout-2\n"
    )
    assert preguntas_del_preregistro(texto) == {"P7": "ABIERTA", "P1": "ABIERTA"}


def test_el_lector_decide_sobre_la_ruta_resuelta(tmp_path: Path) -> None:
    """Tres puntos y una barra saltaban la puerta (medido el 2026-09-21).

    `knowledge/cases/holdout/../holdout/2/<fichero>` hacia que `resto[0]` no fuera `1|2|3`, asi
    que NO se llamaba a `abrir`, mientras que `read_text` si resolvia el `..` y leia el fichero
    reservado. Ahora se decide sobre la ruta resuelta.
    """
    repo = _repo(tmp_path, RELLENO, None)
    reservado = repo / "knowledge" / "cases" / "holdout" / "2"
    reservado.mkdir(parents=True)
    (reservado / "caso-secreto.yaml").write_text("valor: SECRETO\n", encoding="utf-8")
    for ruta in (
        "knowledge/cases/holdout/2/caso-secreto.yaml",
        "knowledge/cases/holdout/./2/caso-secreto.yaml",
        "knowledge/cases/holdout/../holdout/2/caso-secreto.yaml",
    ):
        with pytest.raises(HoldoutCerradoError):
            leer_fichero(repo, ruta, "P1")
    # Y niega por defecto: una particion que no existe hoy cae del lado seguro, no del abierto.
    cuatro = repo / "knowledge" / "cases" / "holdout" / "4"
    cuatro.mkdir()
    (cuatro / "caso.yaml").write_text("valor: SECRETO\n", encoding="utf-8")
    with pytest.raises(HoldoutCerradoError):
        leer_fichero(repo, "knowledge/cases/holdout/4/caso.yaml", "P1")


def test_un_reparto_ilegible_no_se_salta_en_silencio(tmp_path: Path) -> None:
    """La puerta no puede responder a medias: un mapa incompleto es indistinguible de uno completo.

    Hasta el 2026-09-21 esto era un `continue` con un comentario que delegaba en
    `knowledge validate`, y el comentario era FALSO para toda carpeta que el glob ve y el validador
    de su camino no reconoce. Medido: un `particiones.yaml` roto bajaba los reservados del repo
    real de 34 a 24, y `feedback trace` y `kit kappa` seguian con exit 0 sin mencionarlo.
    """
    repo = tmp_path
    sano = repo / "knowledge" / "cases" / "kit" / "2026-09-09-sesion-01"
    sano.mkdir(parents=True)
    (sano / "particiones.yaml").write_text(
        "asignacion:\n  caso-xxxyyy-2026-05-04: holdout-1\n", encoding="utf-8"
    )
    assert casos_reservados(repo) == {"caso-xxxyyy-2026-05-04": "holdout-1"}

    roto = repo / "knowledge" / "cases" / "fidelidad" / "eurusd-2026-09"
    roto.mkdir(parents=True)
    (roto / "particiones.yaml").write_text("asignacion:\n  a: : :\n", encoding="utf-8")
    with pytest.raises(RepartoIlegibleError, match="particiones.yaml"):
        casos_reservados(repo)


# ---------------------------------------------------------------------------------------------
# KAPPA ABRE UNA SOLA PARTICION, la que nombra quien llama (rama `trabajo/kappa-una-particion`;
# ADR-0033, enmienda del 2026-09-21, «Lo que NO cierra»; ADR-0096 §4). Rondas sinteticas: un kit
# con su reparto y los LABEL_CASE de dos sesiones, en un repositorio temporal. Las clases nuevas de
# `paquete.py` se importan DENTRO de cada test, para que este fichero se pueda ejecutar entero con
# el codigo de `main` y se vea fallar cada test por lo que afirma.
# ---------------------------------------------------------------------------------------------

S1, S2 = "2026-09-15-sesion-01", "2026-09-16-sesion-02"
UNO, DOS, TRES = "caso-xxxyyy-2026-05-04", "caso-xxxyyy-2026-05-05", "caso-xxxyyy-2026-05-06"
DEV = "caso-xxxyyy-2026-05-07"
VENTA = "07-11: venta; 11-15: no_trade"
COMPRA = "07-11: compra; 11-15: no_trade"
# Una etiqueta que no sigue la gramatica del kit: si el kappa la leyera, fallaria al parsearla.
# Es la prueba de que un caso excluido NI SE PARSEA (`kappa.etiquetas_de_registros`, `excluir`).
ILEGIBLE = "si esto se parsea, se ha leido una etiqueta que nadie abrio"


def _rondas(raiz: Path, asignacion: dict[str, str], etiquetas: dict[str, tuple[str, str]]) -> None:
    """El kit, su reparto y los `LABEL_CASE` de las rondas S1 y S2 (`caso -> (valor en S1, valor
    en S2)`), sin git: `_repo` lo commitea despues con el pre-registro y la autorizacion."""
    from botsito.feedback.modelo import escribir_registro

    kit = raiz / "knowledge" / "cases" / "kit"
    (kit / S1).mkdir(parents=True)
    (kit / "config.yaml").write_text(CONFIG_KAPPA, encoding="utf-8")
    (kit / "vistos.yaml").write_text("meses: []\ndias: []\n", encoding="utf-8")
    reparto = "".join(f"  {caso}: {particion}\n" for caso, particion in asignacion.items())
    (kit / S1 / "particiones.yaml").write_text(
        f"sesion: {S1}\nseed: 1\nasignacion:\n{reparto}", encoding="utf-8"
    )
    for caso, valores in etiquetas.items():
        for sesion, valor in zip((S1, S2), valores, strict=True):
            escribir_registro(
                raiz / "knowledge" / "feedback",
                {
                    "sesion": sesion,
                    "fecha": sesion[:10],
                    "recibido_el": sesion[:10],
                    "procedencia": "trader_hoja",
                    "medio": "escrito",
                    "objetivo": {"tipo": "caso", "id": caso},
                    "accion": "LABEL_CASE",
                    "respuesta_literal": "lo que dijo",
                    "valor_resultante": valor,
                    "registrado_por": "aleks",
                },
            )


def _kappa(repo: Path, **kwargs: Any) -> Any:
    from botsito.cases.paquete import kappa_entre_sesiones
    from botsito.feedback.modelo import cargar_feedback

    registros = cargar_feedback(repo / "knowledge" / "feedback")
    return kappa_entre_sesiones(repo, registros, S1, S2, **kwargs)


def _estado_p1(repo: Path) -> str:
    texto = (repo / FICHERO_PREREGISTRO).read_text(encoding="utf-8")
    return preguntas_del_preregistro(texto)["P1"]


def test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """El defecto ESPEJO, cerrado.

    Hasta la rama `trabajo/kappa-una-particion` este test se llamaba
    `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` y FIJABA el defecto: UNA pregunta
    se gastaba UNA vez y abria N particiones, y N lo decidia el DATO, no el humano. Con etiqueta en
    `holdout-1` y en `holdout-2` y firmada solo `holdout-2`, el comando fallaba entero nombrando
    `AUTORIZACION-holdout-1.md`: para contestar una pregunta sobre `holdout-2` habia que firmar
    toda particion reservada con etiqueta en esas dos rondas.

    Ahora afirma lo contrario: quien llama nombra la particion, la puerta se llama UNA vez y solo
    para esa, y la otra se queda en `excluir` -ni se firma ni se parsea: su etiqueta es ilegible a
    proposito-. Y conserva lo que el test viejo tenia de bueno: no hay fuga, y nombrar una
    particion que nadie firmo falla del lado seguro, ANTES de gastar la pregunta.
    """
    from botsito.cases import holdout

    _rondas(
        tmp_path,
        {UNO: "holdout-1", DOS: "holdout-2"},
        {UNO: (ILEGIBLE, ILEGIBLE), DOS: (COMPRA, COMPRA)},
    )
    repo = _repo(tmp_path, RELLENO, BUENA)  # se firma SOLO holdout-2, citando P1
    abiertas: list[str] = []
    abrir_de_verdad = holdout.abrir

    def abrir_y_apuntar(repo_: Path, particion: str, pregunta: str) -> None:
        abiertas.append(particion)
        abrir_de_verdad(repo_, particion, pregunta)

    monkeypatch.setattr(holdout, "abrir", abrir_y_apuntar)

    # Nombrar la que nadie firmo falla nombrando su autorizacion, y la pregunta NO se gasta.
    with pytest.raises(HoldoutCerradoError, match="AUTORIZACION-holdout-1.md"):
        _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-1")
    assert _estado_p1(repo) == "ABIERTA"

    # Nombrar la firmada abre SOLO esa: holdout-1 no necesita firma, porque no se lee.
    abiertas.clear()
    r = _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert abiertas == ["holdout-2"]
    assert (r.unidades, r.casos) == (2, 1)
    assert _estado_p1(repo) == "GASTADA"


def test_kappa_lee_solo_la_particion_abierta_y_cuenta_las_demas_en_el_aviso(
    tmp_path: Path,
) -> None:
    """T1 (D4): etiquetas en dos particiones reservadas y en un dia de desarrollo; la pregunta y la
    autorizacion son de una sola, nombrada. Se leen las etiquetas de esa y las de desarrollo, y
    solo esas; la otra sigue excluida -su etiqueta es ilegible y no rompe nada- y contada en el
    aviso de siempre, con su particion; y la pregunta queda GASTADA."""
    _rondas(
        tmp_path,
        {DEV: "dev", UNO: "holdout-1", DOS: "holdout-2"},
        {DEV: (VENTA, VENTA), UNO: (ILEGIBLE, ILEGIBLE), DOS: (COMPRA, VENTA)},
    )
    repo = _repo(tmp_path, RELLENO, BUENA)  # se firma SOLO holdout-2, citando P1
    r = _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    # DEV y DOS, con dos sesiones H4 cada uno: 4 unidades, y las rondas coinciden en 3
    assert (r.unidades, r.casos, float(r.po)) == (4, 2, 0.75)
    assert (
        "1 casos reservados excluidos sin leer su etiqueta (holdout-1: 1); abrirlos exige "
        "autorizacion y PREREGISTRO (ADR-0021 §3)"
    ) in r.avisos
    assert _estado_p1(repo) == "GASTADA"


def test_kappa_sin_etiquetas_de_la_particion_nombrada_se_niega_sin_gastar(
    tmp_path: Path,
) -> None:
    """T2 (D5): la particion nombrada no tiene ninguna etiqueta en las dos rondas -su caso no se
    etiqueto- y su autorizacion es valida. Hasta esta rama la pregunta se gastaba sin leer nada:
    con cero etiquetas reservadas el bucle de `abrir` no iteraba y `gastar_pregunta` corria igual
    (PUERTA-POR-PREGUNTA.md). Ahora se niega ANTES de gastar, y por SU motivo -no por la puerta
    cerrada-: lo afirma el mensaje, y el tipo (`KitError`, no `HoldoutCerradoError`)."""
    from botsito.cases.paquete import KitError

    _rondas(tmp_path, {DEV: "dev", DOS: "holdout-2"}, {DEV: (VENTA, VENTA)})
    repo = _repo(tmp_path, RELLENO, BUENA)
    with pytest.raises(KitError, match="ningun caso suyo tiene etiqueta"):
        _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert _estado_p1(repo) == "ABIERTA"


def test_kappa_no_lee_los_retirados_de_la_particion_abierta(tmp_path: Path) -> None:
    """T3 (ADR-0041): un dia RETIRADO de la particion que se abre sigue sin leerse con
    `incluir_holdout` -su etiqueta es ilegible y no rompe nada- y se cuenta en su aviso. Y si los
    unicos casos etiquetados de la particion son retirados, no hay nada que leer: se niega antes
    de gastar, como sin etiquetas (D5, decidido en la fase 0)."""
    from botsito.cases.paquete import KitError

    retirada = (
        f'retirados:\n  "{huella_de_caso(TRES)}":\n    motivo: expuesto\n'
        "    exposicion: HOLDOUT-EXPOSICIONES, la entrada del dia\n    adr: ADR-0099\n"
        "    retirado_el: '2026-10-01'\n"
    )
    reparto = {DOS: "holdout-2", TRES: "holdout-2"}

    con_medido = tmp_path / "con-medido"
    _rondas(con_medido, reparto, {DOS: (VENTA, VENTA), TRES: (ILEGIBLE, ILEGIBLE)})
    (con_medido / FICHERO_RETIRADOS).write_text(retirada, encoding="utf-8")
    repo = _repo(con_medido, RELLENO, BUENA)
    r = _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert (r.unidades, r.casos) == (2, 1)
    assert (
        "1 casos retirados del holdout excluidos sin leer su etiqueta: no se abren nunca (ADR-0041)"
    ) in r.avisos
    assert not any("casos reservados excluidos" in a for a in r.avisos)
    assert _estado_p1(repo) == "GASTADA"

    solo_retirados = tmp_path / "solo-retirados"
    _rondas(solo_retirados, reparto, {TRES: (ILEGIBLE, ILEGIBLE)})
    (solo_retirados / FICHERO_RETIRADOS).write_text(retirada, encoding="utf-8")
    repo = _repo(solo_retirados, RELLENO, BUENA)
    with pytest.raises(KitError, match="ningun caso suyo tiene etiqueta"):
        _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert _estado_p1(repo) == "ABIERTA"


def test_kappa_con_holdout_exige_nombrar_una_particion_reservada_antes_de_tocar_nada(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T4 (D4): `incluir_holdout` sin particion, o con un nombre que no es de `RESERVADAS`, es un
    error propio -`ParticionDeKappaError`, un `KitError` para que la CLI salga con 1- que salta
    ANTES de la puerta y de gastar: ni `abrir` ni `gastar_pregunta` se llaman. Las dos particiones
    con etiqueta estan firmadas a proposito: con el codigo de antes, la llamada sin particion las
    abria las dos y leia."""
    from botsito.cases import holdout
    from botsito.cases.paquete import KitError

    _rondas(
        tmp_path,
        {UNO: "holdout-1", DOS: "holdout-2"},
        {UNO: (VENTA, VENTA), DOS: (COMPRA, COMPRA)},
    )
    repo = _repo(tmp_path, RELLENO, BUENA)
    (repo / "docs" / "validation" / "AUTORIZACION-holdout-1.md").write_text(
        BUENA.replace("holdout-2", "holdout-1"), encoding="utf-8"
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "autoriza tambien holdout-1")
    tocadas: list[str] = []
    monkeypatch.setattr(holdout, "abrir", lambda *_: tocadas.append("abrir"))
    monkeypatch.setattr(holdout, "gastar_pregunta", lambda *_: tocadas.append("gastar"))

    with pytest.raises(KitError, match="exige nombrar la UNICA particion") as exc:
        _kappa(repo, incluir_holdout=True, pregunta="P1")
    assert exc.type.__name__ == "ParticionDeKappaError"
    for nombre in ("dev", "holdout-4", "holdout-2.5", "HOLDOUT-2", " holdout-2"):
        with pytest.raises(KitError, match="no es una particion reservada") as exc:
            _kappa(repo, incluir_holdout=True, pregunta="P1", particion=nombre)
        assert exc.type.__name__ == "ParticionDeKappaError"
    assert tocadas == []
    assert _estado_p1(repo) == "ABIERTA"


# ---------------------------------------------------------------------------------------------
# `gastar_pregunta` DECIDE CON EL LECTOR DE LA PUERTA, y un id repetido cierra la puerta (rama
# `trabajo/puerta-antes-de-f26`, D2 y D3). Cada forma de abajo la lee ABIERTA la puerta -la lectura
# de `_commiteado_y_sin_cambios`-, y con el codigo de `main` `gastar_pregunta` no la gastaba: dejaba
# el fichero igual, lo cambiaba sin gastarla o la gastaba a medias (PUERTA-ANTES-DE-F26.md, 0.0.2):
# «leida y no gastada». Ahora lanza sin escribir ni un byte. Los imports nuevos van dentro de cada
# test, para no mover las lineas de arriba.
# ---------------------------------------------------------------------------------------------

_COLA = " | particion: holdout-2 | de que va\n"


def _linea_p1(separador: str) -> str:
    """La linea de P1 con `separador` entre `estado:` y `ABIERTA` (bien formada: un espacio)."""
    return f"- pregunta: P1 | estado:{separador}ABIERTA{_COLA}"


# Los blancos que `\s` salta sin `re.ASCII` y `str.splitlines` NO corta, y los separadores que
# corta (una linea partida que muchos editores no ensenan).
_BLANCOS = tuple(map(chr, (0x202F, 0x3000, *range(0x2000, 0x200B), 0x205F, 0x1680, 0x1F)))
_SEPARADORES = tuple(map(chr, (0x2028, 0x2029, 0x85, 0x0B, 0x0C, 0x1C, 0x1D, 0x1E)))
FORMAS_QUE_NO_SE_GASTAN: dict[str, str] = {
    "1 sin espacio": _linea_p1(""),
    "2 dos espacios": _linea_p1("  "),
    "3 tabulador": _linea_p1("\t"),
    "4 espacio duro U+00A0": _linea_p1(chr(0xA0)),
    **{f"5 blanco U+{ord(c):04X}": _linea_p1(c) for c in _BLANCOS},
    "6 partida tras el id": f"- pregunta: P1\n| estado: ABIERTA{_COLA}",
    "7 partida tras el guion": f"-\npregunta: P1 | estado: ABIERTA{_COLA}",
    "7 partida tras pregunta:": f"- pregunta:\nP1 | estado: ABIERTA{_COLA}",
    "7 partida tras estado:": _linea_p1("\n"),
    **{f"8 separador U+{ord(c):04X}": _linea_p1(c) for c in _SEPARADORES},
    "9 retorno suelto": _linea_p1("\r"),
    "10 repetida, GASTADA y despues ABIERTA": f"- pregunta: P1 | estado: GASTADA{_COLA}"
    + _linea_p1(" "),
    "11 repetida, ABIERTA dos veces": _linea_p1(" ") * 2,
    "12 el literal mas adelante en la linea": (
        "- pregunta: P1 | estado:ABIERTA | particion: holdout-2 | nota: estado: ABIERTA\n"
    ),
}


def _codificar(texto: str, codificacion: str) -> bytes:
    """Los bytes del fichero: LF tal cual, CRLF, o LF con BOM (la familia 13 de la 0.0.2)."""
    if codificacion == "CRLF":
        texto = texto.replace("\n", "\r\n")
    datos = texto.encode("utf-8")
    return b"\xef\xbb\xbf" + datos if codificacion == "BOM" else datos


def _como_la_lee_la_puerta(ruta: Path) -> dict[str, str]:
    """La lectura de `_commiteado_y_sin_cambios` despues de su comprobacion de git."""
    return preguntas_del_preregistro(ruta.read_text(encoding="utf-8-sig").replace("\r\n", "\n"))


def _preregistro_en_bytes(raiz: Path, datos: bytes) -> Path:
    ruta = raiz / FICHERO_PREREGISTRO
    ruta.parent.mkdir(parents=True)
    ruta.write_bytes(datos)
    return ruta


@pytest.mark.parametrize("codificacion", ["LF", "CRLF", "BOM"])
@pytest.mark.parametrize("forma", sorted(FORMAS_QUE_NO_SE_GASTAN))
def test_gastar_niega_sin_escribir_una_pregunta_que_no_quedaria_gastada(
    tmp_path: Path, forma: str, codificacion: str
) -> None:
    """D2: la puerta la lee ABIERTA y, cambiada, no se leeria GASTADA: lanza y no escribe nada. En
    `main` no lanzaba (y en CRLF o con BOM reescribia el fichero en LF sin BOM, sin gastarla)."""
    datos = _codificar(
        "# PREREGISTRO\n\n## Preguntas\n\n" + FORMAS_QUE_NO_SE_GASTAN[forma], codificacion
    )
    ruta = _preregistro_en_bytes(tmp_path, datos)
    assert _como_la_lee_la_puerta(ruta)["P1"] == "ABIERTA"
    with pytest.raises(HoldoutCerradoError, match="no queda GASTADA"):
        gastar_pregunta(tmp_path, "P1")
    assert ruta.read_bytes() == datos


def test_gastar_relee_lo_escrito_y_lanza_si_no_se_lee_gastada(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D2: una escritura que no prende (simulada: `write_text` no hace nada). Tras escribir se
    relee con el mismo lector, y si la pregunta no se lee GASTADA se lanza, sin deshacer nada. En
    `main` volvia sin releer, y quien llama leia."""
    import pathlib

    _preregistro_en_bytes(tmp_path, RELLENO.encode("utf-8"))
    monkeypatch.setattr(pathlib.Path, "write_text", lambda *_a, **_k: 0)
    with pytest.raises(HoldoutCerradoError, match="no se lee GASTADA") as exc:
        gastar_pregunta(tmp_path, "P1")
    assert "no se restaura" in str(exc.value) and "no se ha leido nada" in str(exc.value)


def test_gastar_envuelve_un_fallo_al_escribir_en_el_error_de_la_puerta(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D2: un fallo de E/S al escribir sale como `HoldoutCerradoError`, que la CLI trata, y dice que
    no se restaure y que no se ha leido nada. En `main` salia el `OSError` crudo."""
    import pathlib

    def falla(*_a: Any, **_k: Any) -> int:
        raise OSError("disco lleno, simulado")

    _preregistro_en_bytes(tmp_path, RELLENO.encode("utf-8"))
    monkeypatch.setattr(pathlib.Path, "write_text", falla)
    with pytest.raises(HoldoutCerradoError, match="disco lleno, simulado") as exc:
        gastar_pregunta(tmp_path, "P1")
    assert "no se restaura" in str(exc.value) and "no se ha leido nada" in str(exc.value)


@pytest.mark.parametrize(
    "antes",
    [
        "- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | la misma, otra vez\n",
        "- pregunta: P1 | estado: GASTADA | particion: holdout-2 | gastada antes\n",
        "- pregunta: P1 | estado: ABIERTA | particion: holdout-1 | otra particion\n",
        "- pregunta: P1\n| estado: ABIERTA | particion: holdout-2 | partida en dos lineas\n",
    ],
)
def test_un_id_repetido_cierra_la_puerta_aunque_la_autorizacion_sea_buena(
    tmp_path: Path, antes: str
) -> None:
    """D3: P1 declarada dos veces -la ultima, bien formada y de `holdout-2`- y la autorizacion de
    `holdout-2` anclada a ese pre-registro: cerrada, con su motivo. Cuentan tambien las formas
    partidas: se cuenta con el mismo `_PREGUNTA` sobre el fichero entero. En `main` abria: de un id
    repetido decidia la ultima linea."""
    preregistro = RELLENO.replace("## Preguntas\n\n", "## Preguntas\n\n" + antes)
    autorizacion = BUENA.replace(blob_de(RELLENO), blob_de(preregistro))
    repo = _repo(tmp_path, preregistro, autorizacion)
    motivos = motivos_de_cierre(repo, "holdout-2")
    assert any("declarada 2 veces" in m for m in motivos), motivos
    with pytest.raises(HoldoutCerradoError, match="declarada 2 veces"):
        abrir(repo, "holdout-2", "P1")


def test_el_id_repetido_cierra_solo_su_pregunta(tmp_path: Path) -> None:
    """D3, y su limite: el motivo es del id que cita la autorizacion. Con P1 repetida, la
    autorizacion de P1 no abre (en `main`, si); con P2 repetida y P1 una vez, la de P1 sigue
    abriendo: eso no lo cierra esta rama, y lo dice su enmienda de ADR-0033 («Lo que esta enmienda
    NO cierra»)."""
    dos_veces = RELLENO + RELLENO.splitlines(keepends=True)[-1]
    repo = _repo(tmp_path / "p1", dos_veces, BUENA.replace(blob_de(RELLENO), blob_de(dos_veces)))
    assert any("declarada 2 veces" in m for m in motivos_de_cierre(repo, "holdout-2"))

    otra = "- pregunta: P2 | estado: ABIERTA | particion: holdout-3 | otra\n"
    con_p2 = RELLENO + otra + otra
    repo = _repo(tmp_path / "p2", con_p2, BUENA.replace(blob_de(RELLENO), blob_de(con_p2)))
    assert motivos_de_cierre(repo, "holdout-2") == []


# ---------------------------------------------------------------------------------------------
# KAPPA COMPRUEBA ANTES DE ABRIR Y DE GASTAR todo lo que se sabe sin leer ningun valor reservado
# (rama `trabajo/puerta-antes-de-f26`, D4 y D5). Con el codigo de `main` cada escenario de abajo
# abria, gastaba P1 y fallaba DESPUES: la pregunta se perdia sin resultado (PUERTA-ANTES-DE-F26.md,
# 0.0.3 y 0.0.4). Las etiquetas reservadas son ILEGIBLES: si se leyeran, el error seria otro.
# ---------------------------------------------------------------------------------------------


def _etiqueta(raiz: Path, sesion: str, caso: str, valor: str) -> None:
    """Un `LABEL_CASE` suelto, en una sola ronda (`_rondas` las escribe en las dos)."""
    from botsito.feedback.modelo import escribir_registro

    escribir_registro(
        raiz / "knowledge" / "feedback",
        {
            "sesion": sesion,
            "fecha": sesion[:10],
            "recibido_el": sesion[:10],
            "procedencia": "trader_hoja",
            "medio": "escrito",
            "objetivo": {"tipo": "caso", "id": caso},
            "accion": "LABEL_CASE",
            "respuesta_literal": "lo que dijo",
            "valor_resultante": valor,
            "registrado_por": "aleks",
        },
    )


def _registrar_la_puerta(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """`abrir` y `gastar_pregunta` de verdad, apuntando cada llamada (kappa las importa dentro de
    la funcion, asi que ve el parche)."""
    from botsito.cases import holdout

    llamadas: list[str] = []
    abrir_de_verdad, gastar_de_verdad = holdout.abrir, holdout.gastar_pregunta

    def abrir_y_apuntar(repo_: Path, particion: str, pregunta: str) -> None:
        llamadas.append(f"abrir {particion}")
        abrir_de_verdad(repo_, particion, pregunta)

    def gastar_y_apuntar(repo_: Path, pregunta: str) -> Path:
        llamadas.append(f"gastar {pregunta}")
        return gastar_de_verdad(repo_, pregunta)

    monkeypatch.setattr(holdout, "abrir", abrir_y_apuntar)
    monkeypatch.setattr(holdout, "gastar_pregunta", gastar_y_apuntar)
    return llamadas


_AMBAS = {DEV: (VENTA, VENTA), UNO: (ILEGIBLE, ILEGIBLE), DOS: (ILEGIBLE, ILEGIBLE)}
# nombre -> (etiquetas en las dos rondas, etiquetas sueltas (sesion, caso, valor), vistos.yaml o
# None, nombre de la ronda b, lo que dice el mensaje)
_Escenario = tuple[dict[str, tuple[str, str]], list[tuple[str, str, str]], str | None, str, str]
ANTES_DE_ABRIR: dict[str, _Escenario] = {
    "la abierta, solo en la ronda a": (
        {DEV: (VENTA, VENTA), UNO: (ILEGIBLE, ILEGIBLE)},
        [(S1, DOS, ILEGIBLE)],
        None,
        S2,
        f"1 casos suyos tienen etiqueta solo en {S1} y 0 solo en {S2}",
    ),
    "la abierta, solo en la ronda b": (
        {DEV: (VENTA, VENTA), UNO: (ILEGIBLE, ILEGIBLE)},
        [(S2, DOS, ILEGIBLE)],
        None,
        S2,
        f"0 casos suyos tienen etiqueta solo en {S1} y 1 solo en {S2}",
    ),
    "la abierta, dos veces en una ronda": (
        _AMBAS,
        [(S1, DOS, ILEGIBLE + " bis")],
        None,
        S2,
        "1 casos suyos tienen mas de un LABEL_CASE activo",
    ),
    "vistos.yaml ilegible": (_AMBAS, [], "meses: []\n", S2, "vistos.yaml: claves meses y dias"),
    "nombre de ronda invalido": (_AMBAS, [], None, "ronda-b", "sesion invalida 'ronda-b'"),
    "desarrollo en una sola ronda": (
        {UNO: (ILEGIBLE, ILEGIBLE), DOS: (ILEGIBLE, ILEGIBLE)},
        [(S1, DEV, VENTA)],
        None,
        S2,
        "casos de desarrollo: las rondas no tienen las mismas unidades",
    ),
    "desarrollo mal formado": (
        {DEV: (ILEGIBLE, ILEGIBLE), UNO: (ILEGIBLE, ILEGIBLE), DOS: (ILEGIBLE, ILEGIBLE)},
        [],
        None,
        S2,
        "casos de desarrollo:",
    ),
}


@pytest.mark.parametrize("escenario", list(ANTES_DE_ABRIR))
def test_kappa_niega_antes_de_abrir_y_de_gastar_sin_nombrar_ningun_caso_reservado(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, escenario: str
) -> None:
    """D4: lo que haria fallar el kappa DESPUES de gastar y se sabe sin leer ningun valor reservado
    -la abierta en una sola ronda o dos veces en una, `vistos.yaml`, el nombre de una ronda, la
    parte de desarrollo- se niega ANTES: ni `abrir` ni `gastar_pregunta` se llaman y P1 sigue
    ABIERTA. Y el mensaje no nombra ningun caso reservado, ni su dia: los CUENTA (nombrarlos antes
    de abrir escribiria un dia reservado). En `main`: abria, gastaba y fallaba despues."""
    from botsito.cases.paquete import KitError, kappa_entre_sesiones
    from botsito.feedback.modelo import cargar_feedback

    ambas, sueltas, vistos, ronda_b, aguja = ANTES_DE_ABRIR[escenario]
    _rondas(tmp_path, {DEV: "dev", UNO: "holdout-1", DOS: "holdout-2"}, ambas)
    for sesion, caso, valor in sueltas:
        _etiqueta(tmp_path, sesion, caso, valor)
    if vistos is not None:
        (tmp_path / "knowledge" / "cases" / "kit" / "vistos.yaml").write_text(
            vistos, encoding="utf-8"
        )
    repo = _repo(tmp_path, RELLENO, BUENA)  # firmada holdout-2, citando P1
    llamadas = _registrar_la_puerta(monkeypatch)
    registros = cargar_feedback(repo / "knowledge" / "feedback")
    with pytest.raises(KitError) as exc:
        kappa_entre_sesiones(
            repo, registros, S1, ronda_b, incluir_holdout=True, pregunta="P1", particion="holdout-2"
        )
    assert llamadas == []
    assert _estado_p1(repo) == "ABIERTA"
    mensaje = str(exc.value)
    assert aguja in mensaje and "ni se abre ni se gasta" in mensaje, mensaje
    for caso in (UNO, DOS):
        assert caso not in mensaje and caso[-10:] not in mensaje, mensaje
    assert "YA SE GASTO" not in mensaje


def test_kappa_sin_etiquetas_de_la_abierta_lo_dice_de_las_dos_rondas(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D5: el mensaje de F40g dice lo que comprueba -ninguna etiqueta en NINGUNA de las dos rondas,
    como la enmienda de ADR-0033 del 2026-12-07- y conserva «ningun caso suyo tiene etiqueta», que
    buscan T2 y T3. En `main` decia «en <a> y <b>», que se lee como «no la tiene en las dos»."""
    from botsito.cases.paquete import KitError

    _rondas(tmp_path, {DEV: "dev", DOS: "holdout-2"}, {DEV: (VENTA, VENTA)})
    repo = _repo(tmp_path, RELLENO, BUENA)
    llamadas = _registrar_la_puerta(monkeypatch)
    with pytest.raises(
        KitError, match="ningun caso suyo tiene etiqueta en ninguna de las dos rondas"
    ) as exc:
        _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert llamadas == [] and _estado_p1(repo) == "ABIERTA"
    assert DOS not in str(exc.value) and "YA SE GASTO" not in str(exc.value)


@pytest.mark.parametrize("fallo", ["etiqueta de la abierta mal formada", "otro error cualquiera"])
def test_kappa_un_fallo_despues_de_gastar_dice_que_la_pregunta_ya_se_gasto(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fallo: str
) -> None:
    """D5: tras gastar solo puede fallar ya lo que se sabe leyendo -una etiqueta de la abierta mal
    formada- o algo imprevisto, y TODO error de ahi en adelante dice que P1 YA se gasto y que el
    pre-registro se commitea tal cual: restaurarlo reabriria la pregunta. En `main` el primero
    salia sin decirlo (con una pista que invita a pensar que no paso nada) y el segundo, crudo."""
    import botsito.cases.kappa as kp
    from botsito.cases.paquete import KitError

    mal_formada = fallo == "etiqueta de la abierta mal formada"
    _rondas(
        tmp_path,
        {DEV: "dev", DOS: "holdout-2"},
        {DEV: (VENTA, VENTA), DOS: (ILEGIBLE, ILEGIBLE) if mal_formada else (COMPRA, COMPRA)},
    )
    repo = _repo(tmp_path, RELLENO, BUENA)
    llamadas = _registrar_la_puerta(monkeypatch)
    if not mal_formada:

        def revienta(*_a: Any, **_k: Any) -> Any:
            raise RuntimeError("fallo simulado despues de gastar")

        monkeypatch.setattr(kp, "calcular", revienta)
    with pytest.raises(KitError) as exc:
        _kappa(repo, incluir_holdout=True, pregunta="P1", particion="holdout-2")
    assert llamadas == ["abrir holdout-2", "gastar P1"]
    assert _estado_p1(repo) == "GASTADA"
    mensaje = str(exc.value)
    assert "YA SE GASTO" in mensaje and "se commitea tal cual" in mensaje, mensaje


# ---------------------------------------------------------------------------------------------
# `leer_fichero` NIEGA SIN `abrir` LO QUE NO ES DE UNA PARTICION CONOCIDA (rama
# `trabajo/puerta-antes-de-f26`, D6). Con el codigo de `main`, una carpeta desconocida, un fichero
# suelto en la raiz del holdout y su README.md se juzgaban con la autorizacion de `RESERVADAS[0]`
# -holdout-1, por el orden de una tupla-, y la carpeta misma salia por un IndexError
# (PUERTA-ANTES-DE-F26.md, 0.0.6).
# ---------------------------------------------------------------------------------------------


def _firmado_holdout_1(raiz: Path) -> Path:
    """Pregunta P1 de `holdout-1` y su autorizacion, validas y commiteadas."""
    preregistro = RELLENO.replace("particion: holdout-2", "particion: holdout-1")
    repo = _repo(raiz, preregistro, None)
    (repo / "docs" / "validation" / "AUTORIZACION-holdout-1.md").write_text(
        BUENA.replace("holdout-2", "holdout-1").replace(blob_de(RELLENO), blob_de(preregistro)),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "autoriza holdout-1")
    assert motivos_de_cierre(repo, "holdout-1") == []
    return repo


def _apuntar_abrir(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """`abrir` de verdad, apuntando con que particion se llama (`leer_fichero` la busca en el
    modulo en cada llamada)."""
    from botsito.cases import holdout

    llamadas: list[str] = []
    abrir_de_verdad = holdout.abrir

    def abrir_y_apuntar(repo_: Path, particion: str, pregunta: str) -> None:
        llamadas.append(particion)
        abrir_de_verdad(repo_, particion, pregunta)

    monkeypatch.setattr(holdout, "abrir", abrir_y_apuntar)
    return llamadas


@pytest.mark.parametrize(
    "dentro", ["4/caso.yaml", "fidelidad-1/caso.yaml", "01/caso.yaml", "suelto.yaml", "README.md"]
)
def test_lo_que_no_es_de_una_particion_conocida_no_lo_abre_la_autorizacion_de_holdout_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, dentro: str
) -> None:
    """D6: con la pregunta y la autorizacion de `holdout-1` validas, una carpeta desconocida, un
    fichero suelto en la raiz y el README.md de la raiz se niegan SIN pasar por `abrir`: no los
    abre ninguna autorizacion. En `main` los leia."""
    repo = _firmado_holdout_1(tmp_path)
    fichero = repo / "knowledge" / "cases" / "holdout" / dentro
    fichero.parent.mkdir(parents=True, exist_ok=True)
    fichero.write_text("valor: SECRETO\n", encoding="utf-8")
    llamadas = _apuntar_abrir(monkeypatch)
    with pytest.raises(HoldoutCerradoError, match="ninguna particion conocida"):
        leer_fichero(repo, f"knowledge/cases/holdout/{dentro}", "P1")
    assert llamadas == []


@pytest.mark.parametrize(
    "ruta", ["knowledge/cases/holdout", "knowledge/cases/holdout/.", "knowledge/cases/holdout/2/.."]
)
def test_la_carpeta_del_holdout_misma_se_niega_con_el_error_de_la_puerta(
    tmp_path: Path, ruta: str
) -> None:
    """D6: la ruta de la propia carpeta del holdout se niega con `HoldoutCerradoError`, que los
    llamadores tratan. En `main`, con `resto` vacio, salia por un IndexError."""
    repo = _repo(tmp_path, RELLENO, BUENA)
    (repo / "knowledge" / "cases" / "holdout" / "2").mkdir(parents=True)
    with pytest.raises(HoldoutCerradoError, match="ninguna particion conocida"):
        leer_fichero(repo, ruta, "P1")


def test_solo_son_libres_los_readme_de_cada_particion_y_un_retirado_sigue_negado(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D6: sin ninguna autorizacion, el README.md de cada particion se lee sin `abrir`, y el de la
    raiz del holdout se niega sin `abrir` (en `main` se juzgaba con la autorizacion de holdout-1).
    Y lo de una particion conocida sigue yendo a `abrir` con SU particion, despues de los
    retirados: un retirado se niega antes de `abrir`. Lo de los README de cada particion y lo del
    retirado ya era asi en `main`; lo que falla alli es el README de la raiz."""
    repo = _repo(tmp_path, RELLENO, None)
    guardado = repo / "knowledge" / "cases" / "holdout"
    for particion in ("1", "2", "3"):
        (guardado / particion).mkdir(parents=True)
        (guardado / particion / "README.md").write_text(f"# {particion}\n", encoding="utf-8")
    (guardado / "README.md").write_text("# raiz\n", encoding="utf-8")
    (guardado / "2" / "caso-retirado.yaml").write_text("valor: SECRETO\n", encoding="utf-8")
    (repo / FICHERO_RETIRADOS).parent.mkdir(parents=True, exist_ok=True)
    (repo / FICHERO_RETIRADOS).write_text(
        f'retirados:\n  "{huella_de_caso("caso-retirado")}":\n    motivo: expuesto\n'
        "    exposicion: HOLDOUT-EXPOSICIONES, la entrada del dia\n    adr: ADR-0099\n"
        "    retirado_el: '2026-10-01'\n",
        encoding="utf-8",
    )
    llamadas = _apuntar_abrir(monkeypatch)
    with pytest.raises(HoldoutCerradoError, match="ninguna particion conocida"):
        leer_fichero(repo, "knowledge/cases/holdout/README.md", "P1")
    for particion in ("1", "2", "3"):
        assert leer_fichero(repo, f"knowledge/cases/holdout/{particion}/README.md") == (
            f"# {particion}\n"
        )
    with pytest.raises(HoldoutCerradoError, match="no se abre nunca"):
        leer_fichero(repo, "knowledge/cases/holdout/2/caso-retirado.yaml", "P1")
    assert llamadas == []
    # y lo demas de una particion conocida va a `abrir` con SU particion, no con holdout-1
    with pytest.raises(HoldoutCerradoError, match="no se abre holdout-3"):
        leer_fichero(repo, "knowledge/cases/holdout/3/otro.yaml", "P1")
    assert llamadas == ["holdout-3"]
