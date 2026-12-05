"""`modificaciones_en_historial` en lote frente a su referencia fichero a fichero.

Rama `trabajo/validar-en-lote` (docs/validation/VALIDAR-EN-LOTE.md). La referencia,
`modificaciones_en_historial_por_fichero`, es el cuerpo de la funcion de antes del lote (cuatro
procesos de git por fichero) y se queda en el codigo como red. Cada caso sintetico afirma DOS cosas
(criterio (c) del encargo): que la referencia y la funcion publica dan lo mismo (`_ambas`) y que el
hallazgo es el que daba la funcion de hoy, fijado en F1, antes de que existiera el lote.

Los repositorios temporales se montan aqui y no en un guion suelto: la guardia de Claude Code niega
`git init` y `git merge -s` fuera de `tests/` (GIT_SUBCOMANDOS y GIT_MERGE_ESTRATEGIAS de
`.claude/hooks/guardia.py`), y la suite de `tests/` es la forma que admite (fase 0, 0.0.13).

Cada llamada a git de estos tests lleva una fecha de autor y de committer propia y creciente
(`_RELOJ`): el orden en que git imprime el log depende de esas fechas, y con la hora de verdad dos
commits del mismo segundo podian cambiar de orden de una corrida a otra. Los casos de fechas
desordenadas o iguales las ponen a mano.

Las medidas largas sobre el historial real (los cinco directorios, los procesos y el cronometro)
viven en `tests/contract/historial_real.py`, que la corrida normal no recoge.
"""

from __future__ import annotations

import itertools
import os
import subprocess
from collections.abc import Callable
from pathlib import Path
from unittest import mock

import pytest

from botsito.comun import historial
from botsito.comun.historial import (
    DIRECTORIO_EVIDENCIA,
    DIRECTORIO_FEEDBACK,
    DIRECTORIO_FOTOGRAMAS,
    DIRECTORIO_MANIFIESTOS,
    DIRECTORIO_TRANSCRIPCIONES,
    modificaciones_en_historial,
    modificaciones_en_historial_por_fichero,
)

D = DIRECTORIO_EVIDENCIA
EV = f"{D}/v1/ev-v1-000001-aaaaaaaa.yaml"
EV2 = f"{D}/v1/ev-v1-000002-bbbbbbbb.yaml"
EV3 = f"{D}/v1/ev-v1-000003-cccccccc.yaml"
EV4 = f"{D}/v1/ev-v1-000004-dddddddd.yaml"
# Segundos Unix: cada llamada a `_git` avanza un minuto, en todos los tests.
_RELOJ = itertools.count(1_700_000_000, 60)
# Muchas rutas: el `cat-file --batch-check` del lote recibe dos lineas por fichero
# (`<sha>:<ruta>` y `HEAD:<ruta>`), y con 90 rutas de 170 caracteres pasan de 32.767, el limite de
# la linea de comandos de Windows. Con 200 ficheros el test tardaba 116 s (medido en F1): la
# referencia pregunta cuatro veces por fichero.
N_MUCHAS = 90
RELLENO_MUCHAS = 130
LIMITE_LINEA_DE_COMANDOS = 32_767


# ---------------------------------------------------------------------------------- ayudantes


def _git(repo: Path, *args: str, fecha: int | None = None) -> str:
    instante = next(_RELOJ) if fecha is None else fecha
    entorno = {
        **os.environ,
        "GIT_AUTHOR_DATE": f"@{instante} +0000",
        "GIT_COMMITTER_DATE": f"@{instante} +0000",
    }
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, encoding="utf-8", env=entorno
    ).stdout.strip()


def _repo(carpeta: Path, autocrlf: str = "false") -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    _git(carpeta, "init", "-q", "-b", "main")
    _git(carpeta, "config", "user.email", "t@t")
    _git(carpeta, "config", "user.name", "t")
    _git(carpeta, "config", "core.autocrlf", autocrlf)
    return carpeta


def _escribir(repo: Path, ruta: str, texto: str) -> None:
    (repo / ruta).parent.mkdir(parents=True, exist_ok=True)
    (repo / ruta).write_bytes(texto.encode("utf-8"))


def _commit(repo: Path, mensaje: str = "c", fecha: int | None = None) -> str:
    """Commit de todo el arbol; devuelve su sha."""
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", mensaje, fecha=fecha)
    return _git(repo, "rev-parse", "HEAD")


def _con_un_fichero(carpeta: Path, ruta: str = EV, texto: str = "id: x\n") -> tuple[Path, str]:
    repo = _repo(carpeta)
    _escribir(repo, ruta, texto)
    return repo, _commit(repo, "alta")


def _ambas(repo: Path, directorio: str = D) -> list[str] | None:
    """La referencia y la funcion publica dan LO MISMO (orden y None incluidos)."""
    referencia = modificaciones_en_historial_por_fichero(repo, directorio)
    publica = modificaciones_en_historial(repo, directorio)
    assert publica == referencia, {"referencia": referencia, "publica": publica}
    return publica


def _altas_con_m(repo: Path, ruta: str) -> list[str]:
    """Los commits que `git log -m --diff-filter=A` da para `ruta` (la consulta por fichero de la
    referencia), para saber si el git en el que corre el test poda con `-m` (0.0.13)."""
    return _git(
        repo, "log", "-m", "--format=%H", "--diff-filter=A", "--no-renames", "--", ruta
    ).split()


# --------------------------------------------------------------------- los casos sinteticos


def test_sin_cambios(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    assert _ambas(repo) == []


def test_los_no_protegidos_readme_y_guion_bajo(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    no_protegidos = (f"{D}/README.md", f"{D}/_contradicciones.yaml", f"{D}/v1/_temas.yaml")
    for ruta in no_protegidos:
        _escribir(repo, ruta, "a\n")
    _escribir(repo, f"{D}/v1/notas.txt", "a\n")
    _commit(repo, "no protegidos")
    for ruta in no_protegidos:
        _escribir(repo, ruta, "b\n")
    _escribir(repo, f"{D}/v1/notas.txt", "b\n")
    _commit(repo, "se regeneran")
    _escribir(repo, f"{D}/_contradicciones.yaml", "c\n")  # y en el arbol de trabajo
    _git(repo, "rm", "-q", f"{D}/v1/_temas.yaml")
    assert _ambas(repo) == []


def test_modificar(tmp_path: Path) -> None:
    repo, alta = _con_un_fichero(tmp_path)
    _escribir(repo, EV, "id: y\n")
    _commit(repo, "edita")
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {EV}"]


def test_modificar_y_volver_al_contenido_original(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _escribir(repo, EV, "id: y\n")
    _commit(repo, "edita")
    _escribir(repo, EV, "id: x\n")
    _commit(repo, "vuelve")
    assert _ambas(repo) == []


def test_borrar(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _git(repo, "rm", "-q", EV)
    _git(repo, "commit", "-q", "-m", "borra")
    assert _ambas(repo) == [f"borrado o renombrado: {EV}"]


def test_renombrar(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    nuevo = EV.replace("aaaaaaaa", "dddddddd")
    _git(repo, "mv", EV, nuevo)
    renombre = _commit(repo, "renombra")
    assert _ambas(repo) == [f"borrado o renombrado: {EV}"]
    _escribir(repo, nuevo, "id: y\n")
    _commit(repo, "edita el renombrado")
    assert _ambas(repo) == [
        f"borrado o renombrado: {EV}",
        f"modificado desde {renombre[:7]}: {nuevo}",
    ]


def test_modificar_solo_en_el_arbol_de_trabajo(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _escribir(repo, EV, "id: y\n")
    assert _ambas(repo) == [f"modificado en el arbol de trabajo: {EV}"]
    _git(repo, "add", EV)  # estadiado da lo mismo: se mira el arbol de trabajo
    assert _ambas(repo) == [f"modificado en el arbol de trabajo: {EV}"]


@pytest.mark.parametrize("rama_es_el_padre_1", [False, True])
def test_merge_que_trae_el_protegido(tmp_path: Path, rama_es_el_padre_1: bool) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _git(repo, "checkout", "-q", "-b", "rama")
    _escribir(repo, EV2, "id: r\n")
    _commit(repo, "alta en la rama")
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "m.txt", "m\n")
    _commit(repo, "main avanza")
    if rama_es_el_padre_1:
        _git(repo, "checkout", "-q", "rama")
        _git(repo, "merge", "--no-ff", "-q", "-m", "merge de main en la rama", "main")
    else:
        _git(repo, "merge", "--no-ff", "-q", "-m", "merge de la rama en main", "rama")
    assert _ambas(repo) == []


@pytest.mark.parametrize("rama_es_el_padre_1", [False, True])
def test_merge_que_cambia_el_protegido_en_una_rama(
    tmp_path: Path, rama_es_el_padre_1: bool
) -> None:
    repo, alta = _con_un_fichero(tmp_path)
    _git(repo, "checkout", "-q", "-b", "rama")
    _escribir(repo, EV, "id: cambiado\n")
    _commit(repo, "edita en la rama")
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "m.txt", "m\n")
    _commit(repo, "main avanza")
    if rama_es_el_padre_1:
        _git(repo, "checkout", "-q", "rama")
        _git(repo, "merge", "--no-ff", "-q", "-m", "merge", "main")
    else:
        _git(repo, "merge", "--no-ff", "-q", "-m", "merge", "rama")
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {EV}"]


def _merge_sin_commit(repo: Path, rama: str) -> None:
    """Prepara un merge de `rama` en main y lo deja sin commitear, para esconder algo en el."""
    _git(repo, "checkout", "-q", "-b", rama)
    _escribir(repo, "o.txt", "o\n")
    _commit(repo, "otro")
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "m.txt", "m\n")
    _commit(repo, "main avanza")
    _git(repo, "merge", "--no-ff", "--no-commit", rama)


def test_edicion_escondida_en_un_merge(tmp_path: Path) -> None:
    repo, alta = _con_un_fichero(tmp_path)
    _merge_sin_commit(repo, "feature/y")
    _escribir(repo, EV, "id: EDITADO\n")
    _commit(repo, "merge con edicion")
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {EV}"]


def test_alta_escondida_en_un_merge(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _merge_sin_commit(repo, "feature/z")
    _escribir(repo, EV3, "id: nuevo\n")
    merge = _commit(repo, "merge con alta")
    assert _ambas(repo) == []
    _escribir(repo, EV3, "id: editado\n")
    _commit(repo, "edita lo dado de alta en el merge")
    assert _ambas(repo) == [f"modificado desde {merge[:7]}: {EV3}"]
    _git(repo, "rm", "-q", EV3)
    _git(repo, "commit", "-q", "-m", "borra")
    assert _ambas(repo) == [f"borrado o renombrado: {EV3}"]


@pytest.mark.parametrize("mismo_contenido", [True, False])
def test_alta_doble_en_la_historia_lineal(tmp_path: Path, mismo_contenido: bool) -> None:
    """Alta, baja y otra alta: la referencia toma la PRIMERA alta (la ultima del log)."""
    repo, primera = _con_un_fichero(tmp_path, EV, "id: x\n")
    _git(repo, "rm", "-q", EV)
    _git(repo, "commit", "-q", "-m", "baja")
    _escribir(repo, EV, "id: x\n" if mismo_contenido else "id: z\n")
    _commit(repo, "otra alta")
    esperado = [] if mismo_contenido else [f"modificado desde {primera[:7]}: {EV}"]
    assert _ambas(repo) == esperado


@pytest.mark.parametrize("a_es_el_padre_1", [True, False])
def test_alta_doble_en_dos_ramas(tmp_path: Path, a_es_el_padre_1: bool) -> None:
    """EV2 dado de alta igual en dos ramas, `a` (que da de alta tambien EV3) y `b`, y un merge.

    En el merge, el arbol del directorio es el de `a` y el de EV2 es igual en los dos padres. Un git
    que podara con `-m` seguiria en el log de EV2 el padre 1 (y veria solo su alta) y en el del
    directorio el padre igual a `a`. El git de la fase 0 no poda con `-m`: el log de EV2 ve las dos
    altas y la ultima que imprime es la de `a`, la mas antigua. Con `b` de padre 1 es el caso que
    el lote no puede decidir mirando solo el log del directorio."""
    repo, _ = _con_un_fichero(tmp_path)
    _git(repo, "checkout", "-q", "-b", "a")
    _escribir(repo, EV2, "id: dos\n")
    _escribir(repo, EV3, "id: solo-a\n")
    alta_a = _commit(repo, "a da de alta EV2 y EV3")
    _git(repo, "checkout", "-q", "main")
    _git(repo, "checkout", "-q", "-b", "b")
    _escribir(repo, EV2, "id: dos\n")
    alta_b = _commit(repo, "b da de alta EV2, igual")
    primera, segunda = ("a", "b") if a_es_el_padre_1 else ("b", "a")
    _git(repo, "checkout", "-q", primera)
    _git(repo, "merge", "--no-ff", "-q", "-m", "merge", segunda)
    assert _ambas(repo) == []
    _escribir(repo, EV2, "id: retocado\n")
    _commit(repo, "retoca EV2")
    if {alta_a, alta_b} <= set(_altas_con_m(repo, EV2)):  # no poda con -m
        origen = alta_a
    else:  # poda con -m: el log de EV2 sigue el padre 1
        origen = alta_a if a_es_el_padre_1 else alta_b
    assert _ambas(repo) == [f"modificado desde {origen[:7]}: {EV2}"]


def test_0_0_13_log_m_no_poda_la_rama_descartada_por_merge_ours(tmp_path: Path) -> None:
    """main da de alta EV; una rama da de alta EV2; main avanza; `merge -s ours` descarta la rama,
    y EV2 nunca llega a HEAD. Medido en la fase 0 con git 2.55.0.windows.5: sin `-m`, el log de
    EV2 poda la rama (no ve nada); con `-m`, la recorre y ve el alta, y el log del directorio
    tambien. Por eso la funcion de hoy da «borrado o renombrado» para EV2. Si otro git podara con
    `-m`, la funcion de hoy no veria EV2 y daria []: el test lo dice, en vez de fallar."""
    repo, _ = _con_un_fichero(tmp_path)
    _git(repo, "checkout", "-q", "-b", "rama")
    _escribir(repo, EV2, "id: descartado\n")
    alta_en_rama = _commit(repo, "alta de EV2 en la rama")
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "m.txt", "m\n")
    _commit(repo, "main avanza")
    _git(repo, "merge", "-s", "ours", "--no-ff", "-q", "-m", "descarta la rama", "rama")

    assert _git(repo, "log", "--format=%H", "--", EV2) == ""
    del_directorio = _git(
        repo, "log", "-m", "--format=", "--name-only", "--diff-filter=A", "--no-renames", "--", D
    )
    hoy = _ambas(repo)
    print(f"\ncon -m: {_altas_con_m(repo, EV2)}; directorio: {del_directorio.split()}; hoy: {hoy}")
    if alta_en_rama in _altas_con_m(repo, EV2):
        assert EV2 in del_directorio.split()
        assert hoy == [f"borrado o renombrado: {EV2}"]
    else:
        assert hoy == []


def test_anadir_y_retocar_en_el_mismo_commit(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    _escribir(repo, EV, "id: borrador\n")
    _git(repo, "add", EV)
    _escribir(repo, EV, "id: final\n")
    _commit(repo, "alta")  # `add -A` estadia la version final
    assert _ambas(repo) == []


def test_anadir_y_retocar_en_el_commit_siguiente(tmp_path: Path) -> None:
    repo, alta = _con_un_fichero(tmp_path, EV, "id: v1\n")
    _escribir(repo, EV2, "id: otro\n")
    _commit(repo, "otro fichero")
    _escribir(repo, EV, "id: v2\n")
    _commit(repo, "retoca")
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {EV}"]


def test_un_fichero_en_el_indice_que_no_esta_en_head(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    _escribir(repo, EV2, "id: nuevo\n")
    _git(repo, "add", EV2)  # en el indice, nunca commiteado: el log no lo ve
    assert _ambas(repo) == []
    # y uno que se borro en HEAD y vuelve al indice con otro contenido
    _git(repo, "commit", "-q", "-m", "alta de EV2")
    _git(repo, "rm", "-q", EV)
    _git(repo, "commit", "-q", "-m", "baja de EV")
    _escribir(repo, EV, "id: vuelve distinto\n")
    _git(repo, "add", EV)
    assert _ambas(repo) == [f"modificado en el arbol de trabajo: {EV}"]


def test_fechas_de_committer_desordenadas(tmp_path: Path) -> None:
    """El merge 1 lleva EV a main con fecha ANTERIOR al alta de EV, y el merge 2 vuelve a traer la
    rama. Con la edicion escondida en los dos merges, el log de EV imprime el alta antes que el
    merge 1, y la referencia toma el merge 1 como primer commit (la ultima entrada del log)."""
    repo = _repo(tmp_path)
    _escribir(repo, "base.txt", "b\n")
    _commit(repo, "base", fecha=1_000_000)
    _git(repo, "checkout", "-q", "-b", "r")
    _escribir(repo, EV, "id: x\n")
    _commit(repo, "alta de EV en r", fecha=2_000_000)
    _escribir(repo, "d.txt", "d\n")
    _commit(repo, "r sigue", fecha=2_100_000)
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "b1.txt", "b1\n")
    _commit(repo, "main avanza", fecha=1_100_000)
    _git(repo, "merge", "--no-ff", "--no-commit", "r~1")
    _escribir(repo, EV, "id: editado en el merge 1\n")
    merge1 = _commit(repo, "merge 1 con edicion", fecha=1_200_000)
    _git(repo, "merge", "--no-ff", "--no-commit", "r")
    _escribir(repo, EV, "id: editado en el merge 2\n")
    _commit(repo, "merge 2 con edicion", fecha=3_000_000)
    assert _git(repo, "log", "-1", "--format=%ct", merge1) == "1200000"  # la fecha se aplico
    assert _ambas(repo) == [f"modificado desde {merge1[:7]}: {EV}"]


def test_fechas_de_committer_iguales(tmp_path: Path) -> None:
    """Todo en el mismo segundo: alta en una rama, merge en main y un retoque."""
    repo = _repo(tmp_path)
    mismo = 1_500_000
    _escribir(repo, "base.txt", "b\n")
    _commit(repo, "base", fecha=mismo)
    _git(repo, "checkout", "-q", "-b", "r")
    _escribir(repo, EV, "id: x\n")
    alta = _commit(repo, "alta de EV en r", fecha=mismo)
    _git(repo, "checkout", "-q", "main")
    _escribir(repo, "b1.txt", "b1\n")
    _commit(repo, "main avanza", fecha=mismo)
    _git(repo, "merge", "--no-ff", "-q", "-m", "merge", "r", fecha=mismo)
    _escribir(repo, EV, "id: retocado\n")
    _commit(repo, "retoca", fecha=mismo)
    assert set(_git(repo, "log", "--format=%ct").split()) == {str(mismo)}
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {EV}"]


def test_clon_superficial_no_es_evaluable(tmp_path: Path) -> None:
    origen, _ = _con_un_fichero(tmp_path / "origen")
    _escribir(origen, EV, "id: y\n")
    _commit(origen, "edita")
    _escribir(origen, "k.txt", "k\n")
    _commit(origen, "otro")
    assert _ambas(origen)  # en el origen se ve la edicion
    clon = tmp_path / "clon"
    subprocess.run(
        ["git", "clone", "-q", "--depth", "1", f"file://{origen.as_posix()}", str(clon)],
        check=True,
        capture_output=True,
    )
    assert historial.historial_evaluable(clon) is not None
    assert _ambas(clon) is None


def test_sin_git(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    sin = tmp_path / "sin"
    _escribir(sin, EV, "id: x\n")
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))  # que no suba a otro repo
    assert _ambas(sin) is None


def test_proyecto_anidado_en_otro_repo_no_es_evaluable(tmp_path: Path) -> None:
    exterior = _repo(tmp_path)
    interior = exterior / "proyecto"
    _escribir(interior, EV, "id: x\n")
    _commit(exterior, "anidado")
    assert _ambas(interior) is None


@pytest.mark.parametrize("modo", ["gitattributes_lf", "autocrlf_true", "autocrlf_false"])
def test_crlf_en_el_arbol_de_trabajo(tmp_path: Path, modo: str) -> None:
    """El repo real lleva `* text=auto eol=lf`. El fichero reescrito con CRLF y el mismo contenido
    logico: lo que diga `hash-object` en cada modo; y despues un cambio de verdad, con CRLF."""
    repo = _repo(tmp_path, autocrlf="true" if modo == "autocrlf_true" else "false")
    if modo == "gitattributes_lf":
        _escribir(repo, ".gitattributes", "* text=auto eol=lf\n")
    _escribir(repo, EV, "id: x\nuno: 1\n")
    _commit(repo, "alta")
    (repo / EV).write_bytes(b"id: x\r\nuno: 1\r\n")
    esperado = [f"modificado en el arbol de trabajo: {EV}"] if modo == "autocrlf_false" else []
    assert _ambas(repo) == esperado
    (repo / EV).write_bytes(b"id: y\r\nuno: 1\r\n")
    assert _ambas(repo) == [f"modificado en el arbol de trabajo: {EV}"]


def test_ruta_con_espacio_y_acento(tmp_path: Path) -> None:
    repo, _ = _con_un_fichero(tmp_path)
    raro = f"{D}/vídeo 1/ev-x ñ.yaml"
    _escribir(repo, raro, "id: a\n")
    alta = _commit(repo, "añade una ruta rara")
    assert _ambas(repo) == []
    _escribir(repo, raro, "id: b\n")
    assert _ambas(repo) == [f"modificado en el arbol de trabajo: {raro}"]
    _git(repo, "commit", "-q", "-am", "edita")
    assert _ambas(repo) == [f"modificado desde {alta[:7]}: {raro}"]


def test_ruta_que_git_entrecomilla(tmp_path: Path) -> None:
    """Una comilla doble en el nombre: git la entrecomilla aun con core.quotepath=false. NTFS no
    admite ese nombre en disco, asi que entra solo en el indice (`update-index --cacheinfo`) y se
    commitea sin fichero en el arbol de trabajo. Entrecomillada, la ruta del log empieza por `"` y
    `_es_protegido` no la reconoce: la funcion de hoy no la mira."""
    repo, _ = _con_un_fichero(tmp_path)
    blob = (
        subprocess.run(
            ["git", "hash-object", "-w", "--stdin"],
            cwd=repo,
            input=b"id: comillas\n",
            capture_output=True,
            check=True,
        )
        .stdout.decode("ascii")
        .strip()
    )
    raro = f'{D}/v1/ev-"comillas".yaml'
    _git(repo, "config", "core.protectNTFS", "false")  # git para Windows niega el nombre si no
    puesto = subprocess.run(
        ["git", "update-index", "--add", "--cacheinfo", f"100644,{blob},{raro}"],
        cwd=repo,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    if puesto.returncode != 0:
        pytest.skip(f"git no admite la ruta en el indice: {puesto.stderr.strip()}")
    _git(repo, "commit", "-q", "-m", "alta con comillas")
    assert any(linea.startswith('"') for linea in _git(repo, "ls-files").splitlines())
    assert _ambas(repo) == []


def test_muchas_rutas(tmp_path: Path) -> None:
    """Mas de 32.767 caracteres de entrada para el `cat-file` del lote (`N_MUCHAS`)."""
    repo = _repo(tmp_path)
    nombres = [f"{D}/v1/ev-v1-{n:06d}-" + "a" * RELLENO_MUCHAS + ".yaml" for n in range(N_MUCHAS)]
    sha = "0" * 40
    assert sum(len(f"{sha}:{n}\nHEAD:{n}\n") for n in nombres) > LIMITE_LINEA_DE_COMANDOS
    for nombre in nombres:
        _escribir(repo, nombre, f"id: {nombre[-12:]}\n")
    alta = _commit(repo, "muchas de una vez")
    _escribir(repo, nombres[3], "id: cambiado\n")
    _git(repo, "commit", "-q", "-am", "retoca")
    _escribir(repo, nombres[10], "id: sin commitear\n")
    _git(repo, "rm", "-q", nombres[20])
    _git(repo, "commit", "-q", "-m", "borra")
    assert _ambas(repo) == [
        f"modificado desde {alta[:7]}: {nombres[3]}",
        f"modificado en el arbol de trabajo: {nombres[10]}",
        f"borrado o renombrado: {nombres[20]}",
    ]


@pytest.mark.parametrize(
    "directorio",
    [
        DIRECTORIO_FEEDBACK,
        DIRECTORIO_MANIFIESTOS,
        DIRECTORIO_TRANSCRIPCIONES,
        DIRECTORIO_FOTOGRAMAS,
    ],
)
def test_los_otros_cuatro_directorios(tmp_path: Path, directorio: str) -> None:
    ruta = f"{directorio}/x/obj-1.yaml"
    repo, alta = _con_un_fichero(tmp_path, ruta)
    _escribir(repo, f"{directorio}/README.md", "r\n")
    _escribir(repo, f"{directorio}/_indice.yaml", "i\n")
    _escribir(repo, EV, "id: de otro directorio\n")
    _commit(repo, "no cuentan")
    assert _ambas(repo, directorio) == []
    _escribir(repo, ruta, "id: y\n")
    assert _ambas(repo, directorio) == [f"modificado en el arbol de trabajo: {ruta}"]
    _commit(repo, "edita")
    assert _ambas(repo, directorio) == [f"modificado desde {alta[:7]}: {ruta}"]


# ------------------------------------------------- F2: los procesos del lote y sus caidas a la red


def _procesos(repo: Path, directorio: str = D) -> tuple[list[str] | None, list[list[str]]]:
    """El resultado de la funcion publica y los argumentos de cada proceso que lanzo."""
    with mock.patch.object(subprocess, "run", wraps=subprocess.run) as espia:
        resultado = modificaciones_en_historial(repo, directorio)
    return resultado, [[str(a) for a in llamada.args[0]] for llamada in espia.call_args_list]


def _repo_con_hallazgos(carpeta: Path) -> tuple[Path, list[str]]:
    """Un repo con los tres hallazgos a la vez y un fichero sin cambios (EV4); y la lista que da
    la referencia. Lo que el lote hashea del arbol: EV3 y EV4."""
    repo, alta = _con_un_fichero(carpeta, EV)
    for ruta in (EV2, EV3, EV4):
        _escribir(repo, ruta, f"id: {ruta[-13:-5]}\n")
    _commit(repo, "tres altas mas")
    _escribir(repo, EV, "id: editado\n")
    _commit(repo, "edita EV")
    _git(repo, "rm", "-q", EV2)
    _git(repo, "commit", "-q", "-m", "borra EV2")
    _escribir(repo, EV3, "id: sin commitear\n")
    esperado = [
        f"modificado desde {alta[:7]}: {EV}",
        f"borrado o renombrado: {EV2}",
        f"modificado en el arbol de trabajo: {EV3}",
    ]
    assert modificaciones_en_historial_por_fichero(repo, D) == esperado
    return repo, esperado


class _Contador:
    """Envuelve una funcion de `historial` y apunta con que directorio se la llamo."""

    def __init__(self, funcion: Callable[[Path, str], list[str] | None]) -> None:
        self.funcion = funcion
        self.llamadas: list[str] = []

    def __call__(self, repo: Path, directorio: str = D) -> list[str] | None:
        self.llamadas.append(directorio)
        return self.funcion(repo, directorio)


def _contar_la_referencia(monkeypatch: pytest.MonkeyPatch) -> _Contador:
    contador = _Contador(historial.modificaciones_en_historial_por_fichero)
    monkeypatch.setattr(historial, "modificaciones_en_historial_por_fichero", contador)
    return contador


def test_lote_siete_procesos_y_ninguna_ruta_por_la_linea_de_comandos(tmp_path: Path) -> None:
    repo, esperado = _repo_con_hallazgos(tmp_path)
    resultado, procesos = _procesos(repo)
    assert resultado == esperado
    assert len(procesos) == 7, procesos
    for args in procesos:  # el directorio si; ningun fichero
        assert not any(a.endswith(".yaml") for a in args), args


def test_muchas_rutas_en_siete_procesos(tmp_path_factory: pytest.TempPathFactory) -> None:
    repo = _repo(tmp_path_factory.mktemp("m"))  # carpeta corta: la ruta entera, bajo 260
    for n in range(N_MUCHAS):
        _escribir(repo, f"{D}/v1/ev-v1-{n:06d}-" + "a" * RELLENO_MUCHAS + ".yaml", f"id: {n}\n")
    _commit(repo, "muchas")
    resultado, procesos = _procesos(repo)
    assert resultado == []
    assert len(procesos) == 7
    assert max(len(" ".join(args)) for args in procesos) < 200


def test_un_fichero_dudoso_se_pregunta_uno_a_uno(tmp_path: Path) -> None:
    """EV2 se da de alta dos veces, igual (alta, baja y otra alta): el lote no decide su primer
    commit y lo pregunta como la referencia, con sus cuatro procesos; EV sigue en el lote."""
    repo, _ = _con_un_fichero(tmp_path, EV)
    _escribir(repo, EV2, "id: x\n")
    _commit(repo, "alta de EV2")
    _git(repo, "rm", "-q", EV2)
    _git(repo, "commit", "-q", "-m", "baja de EV2")
    _escribir(repo, EV2, "id: x\n")
    _commit(repo, "otra alta de EV2")
    resultado, procesos = _procesos(repo)
    assert resultado == modificaciones_en_historial_por_fichero(repo, D)
    assert len(procesos) == 7 + 4
    assert sum(1 for args in procesos if args[-1] == EV2) == 2  # su log y su hash-object


def test_no_evaluable_en_un_proceso_cae_a_historial_evaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Si el `rev-parse` de las dos preguntas falla, se pregunta como `historial_evaluable`."""
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git

    def sin_el_rev_parse_doble(r: Path, *args: str) -> str | None:
        if args[:3] == ("rev-parse", "--is-shallow-repository", "--show-toplevel"):
            return None
        return original(r, *args)

    monkeypatch.setattr(historial, "_git", sin_el_rev_parse_doble)
    llamadas: list[Path] = []
    evaluable = historial.historial_evaluable

    def contar(r: Path) -> str | None:
        llamadas.append(r)
        return evaluable(r)

    monkeypatch.setattr(historial, "historial_evaluable", contar)
    assert modificaciones_en_historial(repo, D) == esperado
    assert llamadas == [repo]


@pytest.mark.parametrize("que_falla", ["--full-history", "--topo-order"])
def test_log_completo_o_grafo_que_fallan_caen_a_la_referencia_entera(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, que_falla: str
) -> None:
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git

    def falla(r: Path, *args: str) -> str | None:
        return None if que_falla in args else original(r, *args)

    monkeypatch.setattr(historial, "_git", falla)
    referencia = _contar_la_referencia(monkeypatch)
    assert modificaciones_en_historial(repo, D) == esperado
    assert referencia.llamadas == [D]


@pytest.mark.parametrize("respuesta", ["una linea menos", "una linea que no se entiende", "falla"])
def test_cat_file_con_otra_respuesta_cae_a_la_referencia_entera(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, respuesta: str
) -> None:
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git_con_entrada

    def cat_file_raro(r: Path, entrada: bytes, *args: str) -> str | None:
        salida = original(r, entrada, *args)
        if args[0] != "cat-file" or salida is None:
            return salida
        lineas = salida.splitlines()
        if respuesta == "una linea menos":
            return "".join(f"{x}\n" for x in lineas[:-1])
        if respuesta == "una linea que no se entiende":
            return "".join(f"{x}\n" for x in ["?", *lineas[1:]])
        return None

    monkeypatch.setattr(historial, "_git_con_entrada", cat_file_raro)
    referencia = _contar_la_referencia(monkeypatch)
    assert modificaciones_en_historial(repo, D) == esperado
    assert referencia.llamadas == [D]


@pytest.mark.parametrize("respuesta", ["a medias", "falla"])
def test_hash_object_que_falla_a_medias_pregunta_uno_a_uno(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, respuesta: str
) -> None:
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git_con_entrada

    def hash_object_roto(r: Path, entrada: bytes, *args: str) -> str | None:
        salida = original(r, entrada, *args)
        if args[0] != "hash-object" or salida is None:
            return salida
        return salida.splitlines()[0] + "\n" if respuesta == "a medias" else None

    monkeypatch.setattr(historial, "_git_con_entrada", hash_object_roto)
    resultado, procesos = _procesos(repo)
    assert resultado == esperado
    uno_a_uno = [args[-1] for args in procesos if "hash-object" in args and args[-2] == "--"]
    assert uno_a_uno == [EV3, EV4]


def _cat_file_sin(prefijo: str, original: Callable[..., str | None]) -> Callable[..., str | None]:
    """Un `_git_con_entrada` cuyo `cat-file` responde `missing` a cada nombre que empieza por
    `prefijo`, como cuando el objeto no esta en el repositorio (un clon parcial, un objeto
    perdido). `cat-file` comprueba que el objeto exista; el `rev-parse <rev>:<ruta>` de la
    referencia lee el sha de la entrada del arbol y no lo comprueba (revisor, B1)."""

    def falso(r: Path, entrada: bytes, *args: str) -> str | None:
        salida = original(r, entrada, *args)
        if args[0] != "cat-file" or salida is None:
            return salida
        nombres = entrada.decode("utf-8").splitlines()
        return "".join(
            f"{n} missing\n" if n.startswith(prefijo) else f"{linea}\n"
            for n, linea in zip(nombres, salida.splitlines(), strict=True)
        )

    return falso


@pytest.mark.parametrize("cual", ["el del alta", "el de HEAD"])
def test_un_blob_que_cat_file_no_encuentra_pregunta_ese_fichero_uno_a_uno(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, cual: str
) -> None:
    """Si `cat-file` no encuentra el objeto del alta o el de HEAD, el lote no decide nada de ese
    fichero: lo pregunta uno a uno y da lo que da la referencia (nunca menos)."""
    repo, alta = _con_un_fichero(tmp_path, EV)
    _escribir(repo, EV, "id: editado\n")
    _commit(repo, "edita")
    _escribir(repo, EV, "id: y en el arbol\n")
    esperado = [f"modificado desde {alta[:7]}: {EV}"]
    assert modificaciones_en_historial_por_fichero(repo, D) == esperado
    prefijo = f"{alta}:" if cual == "el del alta" else "HEAD:"
    monkeypatch.setattr(
        historial, "_git_con_entrada", _cat_file_sin(prefijo, historial._git_con_entrada)
    )
    resultado, procesos = _procesos(repo)
    assert resultado == esperado
    assert any("log" in args and args[-1] == EV for args in procesos)  # su log, uno a uno


def test_una_linea_del_grafo_que_no_se_entiende_cae_a_la_referencia_entera(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git

    def grafo_roto(r: Path, *args: str) -> str | None:
        salida = original(r, *args)
        return "esto no es un grafo\n" + (salida or "") if "--topo-order" in args else salida

    monkeypatch.setattr(historial, "_git", grafo_roto)
    referencia = _contar_la_referencia(monkeypatch)
    assert modificaciones_en_historial(repo, D) == esperado
    assert referencia.llamadas == [D]


def test_un_commit_fuera_del_grafo_pregunta_el_fichero_uno_a_uno(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Si el log del directorio nombra un commit que el grafo no trae (`KeyError` en
    `_origen_o_motivo`), los ficheros de ese commit se preguntan uno a uno."""
    repo, alta = _con_un_fichero(tmp_path, EV)
    _escribir(repo, EV, "id: editado\n")
    _commit(repo, "edita")
    original = historial._git

    def grafo_sin_el_alta(r: Path, *args: str) -> str | None:
        salida = original(r, *args)
        if "--topo-order" not in args or salida is None:
            return salida
        return "".join(f"{x}\n" for x in salida.splitlines() if not x.startswith(alta))

    monkeypatch.setattr(historial, "_git", grafo_sin_el_alta)
    resultado, procesos = _procesos(repo)
    assert resultado == [f"modificado desde {alta[:7]}: {EV}"]
    assert any("log" in args and args[-1] == EV for args in procesos)


def test_una_respuesta_rara_del_rev_parse_doble_pregunta_historial_evaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Dos lineas, pero la primera no es `true` ni `false`: se pregunta `historial_evaluable`."""
    repo, esperado = _repo_con_hallazgos(tmp_path)
    original = historial._git

    def rev_parse_raro(r: Path, *args: str) -> str | None:
        if args[:3] == ("rev-parse", "--is-shallow-repository", "--show-toplevel"):
            return f"quizas\n{r}\n"
        return original(r, *args)

    monkeypatch.setattr(historial, "_git", rev_parse_raro)
    llamadas: list[Path] = []
    evaluable = historial.historial_evaluable

    def contar(r: Path) -> str | None:
        llamadas.append(r)
        return evaluable(r)

    monkeypatch.setattr(historial, "historial_evaluable", contar)
    assert modificaciones_en_historial(repo, D) == esperado
    assert llamadas == [repo]


def test_rutas_con_acento_y_crlf_van_en_lote(tmp_path: Path) -> None:
    """La ruta con acento y espacio y el CRLF del arbol pasan por el `cat-file` y el
    `hash-object --stdin-paths` del lote, sin caer uno a uno (siete procesos; revisor, B7)."""
    repo = _repo(tmp_path)
    _escribir(repo, ".gitattributes", "* text=auto eol=lf\n")
    raro = f"{D}/vídeo 1/ev-x ñ.yaml"
    _escribir(repo, raro, "id: a\nuno: 1\n")
    _escribir(repo, EV, "id: x\nuno: 1\n")
    _commit(repo, "añade")
    (repo / EV).write_bytes(b"id: x\r\nuno: 1\r\n")  # el mismo contenido, con CRLF
    _escribir(repo, raro, "id: b\nuno: 1\n")  # cambiado en el arbol
    esperado = modificaciones_en_historial_por_fichero(repo, D)
    assert esperado == [f"modificado en el arbol de trabajo: {raro}"]
    resultado, procesos = _procesos(repo)
    assert resultado == esperado
    assert len(procesos) == 7, procesos


def test_ruta_con_comodin_de_pathspec(tmp_path: Path) -> None:
    """`[a]` en el nombre: la consulta por fichero de la referencia lee la ruta como patron y casa
    tambien con `ev-a.yaml`, dado de alta antes; toma ese commit como primero, su blob no existe
    para la ruta literal, y no afirma nada. El lote pregunta esa ruta uno a uno y da lo mismo
    (revisor, B3). Hoy no hay ninguna ruta asi en los cinco directorios."""
    repo, _ = _con_un_fichero(tmp_path, f"{D}/v1/ev-a.yaml", "id: a\n")
    con_comodin = f"{D}/v1/ev-[a].yaml"
    _escribir(repo, con_comodin, "id: corchetes\n")
    _commit(repo, "alta con corchetes")
    _escribir(repo, con_comodin, "id: editado\n")
    _commit(repo, "edita")
    resultado, procesos = _procesos(repo)
    assert resultado == modificaciones_en_historial_por_fichero(repo, D)
    assert resultado == []  # lo que da hoy la referencia
    assert any("log" in args and args[-1] == con_comodin for args in procesos)


@pytest.mark.parametrize(
    ("del_recorrido", "de_todo", "fecha_del_merge", "esperado"),
    [
        # un git que poda con -m: el directorio ve una sola alta (b), --full-history ve dos
        (["b"], ["b", "a"], 300, None),
        # una sola creacion, y el merge que la lista es posterior: se decide
        (["m", "a"], ["m", "a"], 300, "a"),
        # el merge que la lista es anterior al alta (fechas desordenadas): no se decide
        (["m", "a"], ["m", "a"], 100, None),
        # el merge la crea (la lista respecto a sus dos padres): no se decide
        (["m", "m"], ["m", "m"], 300, None),
    ],
)
def test_origen_o_motivo_con_lo_que_daria_un_git_que_poda(
    del_recorrido: list[str], de_todo: list[str], fecha_del_merge: int, esperado: str | None
) -> None:
    """Las condiciones 1 y 4 de `_origen_o_motivo` no cambian nada con el git de la fase 0, que no
    poda con `-m` (el log del directorio ya ve todo); este test las fija con las entradas que
    daria un git que poda (revisor, lo que no pudo comprobar). Grafo: `a` y `b` dan de alta el
    fichero sobre `r`; `m` es un merge de `a` y de `x`."""
    padres: dict[str, list[str]] = {"r": [], "a": ["r"], "b": ["r"], "x": ["r"], "m": ["x", "a"]}
    fechas = {"r": 100, "a": 200, "b": 210, "x": 150, "m": fecha_del_merge}
    min_descendiente: dict[str, int] = {}  # `m` es HEAD: sin descendientes
    alta, motivo = historial._origen_o_motivo(
        del_recorrido, de_todo, padres, fechas, min_descendiente
    )
    assert alta == esperado, motivo
    assert (motivo == "") == (esperado is not None)


# ------------------------------------------ F3: el lote frente a la referencia en el repo real

DIRECTORIOS_PEQUENOS = (DIRECTORIO_MANIFIESTOS, DIRECTORIO_TRANSCRIPCIONES, DIRECTORIO_FOTOGRAMAS)


@pytest.mark.parametrize("directorio", DIRECTORIOS_PEQUENOS)
def test_el_lote_y_la_referencia_coinciden_en_el_repo_real(repo: Path, directorio: str) -> None:
    """Cada `make check`, para siempre: la referencia y el lote sobre los tres directorios
    pequenos del repo real (unos 325 procesos). Los cinco, con la evidencia y el feedback, en
    `tests/contract/historial_real.py`."""
    referencia = modificaciones_en_historial_por_fichero(repo, directorio)
    if referencia is None:
        assert not historial.hay_git(repo), "hay git pero la referencia no se pudo evaluar"
        pytest.skip("sin git")
    assert modificaciones_en_historial(repo, directorio) == referencia
