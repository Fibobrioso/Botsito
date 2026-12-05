"""Guardias contra el historial de git (F06 evidencia, F09 feedback; seccion H del plan).

Los hooks se saltan con --no-verify; el historial no. Dos guardias:

1. Inmutabilidad por contenido: para cada fichero protegido que alguna vez se anadio bajo un
   directorio (evidencia, feedback), su blob en HEAD debe ser identico al del commit que lo anadio y
   el fichero debe seguir existiendo. Cubre ediciones y adiciones escondidas en commits de merge
   (`git log -m`), que sin `-m` no se muestran.
2. Trazabilidad: todo commit posterior a un punto dado que toque la especificacion o los casos debe
   llevar un trailer `Fuente:` con ids de evidencia, de feedback o de ADR.

Toda salida de git se decodifica como UTF-8 con `core.quotepath=false`: en Windows la consola es
cp1252 y un mensaje de commit con una mayuscula acentuada dejaba la salida en `None`, que se leia
como "sin problemas". `None` significa ahora una sola cosa: no hay git o la referencia no existe;
quien llama decide si eso es un error.
"""

from __future__ import annotations

import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from botsito.comun import ids

DIRECTORIO_EVIDENCIA = "knowledge/evidence"
DIRECTORIO_FEEDBACK = "knowledge/feedback"
DIRECTORIO_MANIFIESTOS = "data/manifests"
DIRECTORIO_TRANSCRIPCIONES = "knowledge/corpus/transcripciones"
DIRECTORIO_FOTOGRAMAS = "knowledge/corpus/fotogramas"
DIRECTORIOS_CON_FUENTE = ("knowledge/spec/", "knowledge/cases/")
# README y todo `_*.yaml` (p. ej. `_contradicciones.yaml`, GENERADO) quedan fuera de la guardia.
EXENTOS = ("README.md",)
# Ancla de la trazabilidad: el tag es legible; el SHA sobrevive a un clon sin tags.
ANCLA_FUENTE = ("stable/F06", "b6b82f2f164c5ca48bde692467b55f1267cf992b")
_ID_FUENTE = ids.FUENTE
_TRAILER = re.compile(r"^Fuente:\s*(.+?)\s*$", re.M)


def _es_protegido(ruta: str, directorio: str) -> bool:
    return (
        ruta.startswith(directorio + "/")
        and ruta.endswith(".yaml")
        and Path(ruta).name not in EXENTOS
        and not Path(ruta).name.startswith("_")
    )


def _git(repo: Path, *args: str) -> str | None:
    resultado = subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        cwd=repo,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return resultado.stdout if resultado.returncode == 0 else None


def _git_con_entrada(repo: Path, entrada: bytes, *args: str) -> str | None:
    """Como `_git`, con `entrada` por la entrada estandar: para pedir a git muchas cosas en UN
    proceso (`cat-file --batch-check`, `hash-object --stdin-paths`) sin que las rutas pasen por la
    linea de comandos, que en Windows admite 32.767 caracteres como mucho. La entrada va en BYTES:
    en modo texto, en Windows, Python escribiria cada salto de linea como CRLF, y asi no se depende
    de como trate git ese retorno de carro. None si git falla, como `_git`."""
    resultado = subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        cwd=repo,
        input=entrada,
        capture_output=True,
        check=False,
    )
    if resultado.returncode != 0:
        return None
    return resultado.stdout.decode("utf-8", errors="replace")


def contenido_en_head(repo: Path, ruta: str) -> str | None:
    """El contenido de un fichero tal como esta commiteado en HEAD, o None si no se puede leer.

    None cuando no hay git, no hay commits todavia o el fichero es nuevo: quien pregunte decide
    si eso es un problema. Aqui no se inventa un contenido vacio, que se confundiria con "cambio".
    """
    return _git(repo, "show", f"HEAD:{ruta}")


def contenido_en(repo: Path, revision: str, ruta: str) -> str | None:
    """El contenido de `ruta` en `revision`, o None si ahi no existe."""
    return _git(repo, "show", f"{revision}:{ruta}")


def versiones_del_fichero(repo: Path, ruta: str) -> list[tuple[str, str]] | None:
    """`(commit, padre)` por cada commit que toco `ruta` y cada uno de sus padres, merges
    incluidos. Es lo que necesita una guardia de SOLO ANADIR sobre UN fichero: comparar cada
    version con la anterior. None si no hay git."""
    salida = _git(repo, "log", "--format=%H %P", "--full-history", "--", ruta)
    if salida is None:
        return None
    pares: list[tuple[str, str]] = []
    for linea in salida.splitlines():
        commit, *padres = linea.split()
        pares += [(commit, p) for p in padres]
    return pares


def commit_que_anadio(repo: Path, ruta: str) -> tuple[str, str] | None:
    """(sha, fecha de committer en UTC ISO) del commit MAS ANTIGUO que anadio `ruta`; None si no
    esta commiteado o no hay git. La fecha es informativa (falsificable, cambia con rebase): la
    guardia real es `es_ancestro`."""
    salida = _git(
        repo, "log", "-m", "--format=%H %cI", "--diff-filter=A", "--no-renames", "--", ruta
    )
    if not salida:
        return None
    lineas = [ln for ln in salida.splitlines() if ln.strip()]
    if not lineas:
        return None
    sha, fecha = lineas[-1].split()
    try:
        instante = datetime.fromisoformat(fecha).astimezone(UTC)
    except ValueError:
        return sha, fecha
    return sha, instante.strftime("%Y-%m-%dT%H:%M:%SZ")


def es_ancestro(repo: Path, a: str, b: str) -> bool | None:
    """True si el commit `a` es ancestro de `b` (git merge-base --is-ancestor); None si git
    falla o algun sha no existe."""
    resultado = subprocess.run(
        ["git", "merge-base", "--is-ancestor", a, b],
        cwd=repo,
        capture_output=True,
        check=False,
    )
    if resultado.returncode == 0:
        return True
    if resultado.returncode == 1:
        return False
    return None


def hay_git(repo: Path) -> bool:
    """True si `repo` esta dentro de un repositorio git con al menos un commit."""
    return _git(repo, "rev-parse", "--verify", "-q", "HEAD") is not None


def historial_evaluable(repo: Path) -> str | None:
    """Motivo por el que las guardias de historial NO se pueden evaluar, o None si se puede.

    Un clon superficial no tiene el commit que anadio cada fichero (todo pareceria intacto) y un
    proyecto que no es la raiz del repositorio git recibe rutas con otro prefijo (nada pareceria
    protegido). En ambos casos la respuesta correcta es "no evaluable", no "sin violaciones".
    """
    superficial = _git(repo, "rev-parse", "--is-shallow-repository")
    if superficial is not None and superficial.strip() == "true":
        return "clon superficial: haz git fetch --unshallow"
    raiz = _git(repo, "rev-parse", "--show-toplevel")
    if raiz is not None and os.path.normcase(str(Path(raiz.strip()).resolve())) != os.path.normcase(
        str(repo.resolve())
    ):
        return f"el proyecto no es la raiz del repositorio git ({raiz.strip()})"
    return None


def ancla_desviada(repo: Path, tag: str, sha: str) -> str | None:
    """Si el tag existe y no apunta al SHA del ancla, alguien lo movio: eso es un error."""
    real = _git(repo, "rev-parse", "--verify", "-q", f"{tag}^{{commit}}")
    if real is None or real.strip() == sha:
        return None
    return f"el tag {tag} apunta a {real.strip()[:7]}, no al ancla {sha[:7]}: alguien lo movio"


def resolver(repo: Path, *candidatos: str) -> str | None:
    """Primera referencia (tag, rama o SHA) que existe en este clon."""
    for ref in candidatos:
        if _git(repo, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}") is not None:
            return ref
    return None


def _blob(repo: Path, revision: str, ruta: str) -> str | None:
    salida = _git(repo, "rev-parse", "--verify", "-q", f"{revision}:{ruta}")
    return salida.strip() if salida else None


def blob_en_head(repo: Path, ruta: str) -> str | None:
    """El sha del blob de `ruta` en HEAD (el mismo que `git hash-object` da de su contenido), o
    None si no hay git, no hay commits o el fichero no esta en HEAD."""
    return _blob(repo, "HEAD", ruta)


def blob_en_arbol(repo: Path, ruta: str) -> str | None:
    """El sha del blob del fichero tal como esta AHORA en el arbol de trabajo, o None si no
    existe o git no puede decirlo. Es el otro extremo de `blob_en_head`: un ancla que solo mire
    HEAD no ve una edicion sin commitear, que es justo como se prueba un mutante."""
    if not (repo / ruta).exists():
        return None
    salida = _git(repo, "hash-object", "--", ruta)
    return salida.strip() if salida else None


def intacto_desde(repo: Path, sha: str, ruta: str) -> bool | None:
    """True si el blob de `ruta` en `sha`, en HEAD y en el arbol de trabajo es el mismo (el
    fichero no cambio desde ese commit); False si difiere; None si git no puede decirlo."""
    origen = _blob(repo, sha, ruta)
    cabeza = _blob(repo, "HEAD", ruta)
    if origen is None or cabeza is None:
        return None
    if origen != cabeza:
        return False
    if (repo / ruta).exists():
        actual = _git(repo, "hash-object", "--", ruta)
        if actual is None:
            return None
        return actual.strip() == origen
    return False


def _no_evaluable(repo: Path) -> bool:
    """`historial_evaluable(repo) is not None` con UN proceso en vez de dos: sus dos preguntas en
    un solo `rev-parse`, y la misma comparacion de la raiz. Si la respuesta no es exactamente la
    esperada (dos lineas, la primera `true` o `false`), se pregunta como siempre."""
    salida = _git(repo, "rev-parse", "--is-shallow-repository", "--show-toplevel")
    lineas = salida.splitlines() if salida is not None else []
    if len(lineas) != 2 or lineas[0].strip() not in ("true", "false"):
        return historial_evaluable(repo) is not None
    if lineas[0].strip() == "true":
        return True
    raiz = lineas[1].strip()
    return os.path.normcase(str(Path(raiz).resolve())) != os.path.normcase(str(repo.resolve()))


def _rastreados(repo: Path, directorio: str) -> set[str]:
    """Lo que `ls-files` da bajo `directorio`, con el mismo `strip` que la referencia."""
    texto = _git(repo, "ls-files", "--", directorio) or ""
    return {linea.strip() for linea in texto.splitlines() if linea.strip()}


def _entradas_del_log(salida: str, directorio: str) -> dict[str, list[str]]:
    """De un `log --format=%x01%H --name-only` del directorio: cada ruta protegida, con el commit
    de cada vez que el log la lista, en el orden del log (un merge, una vez por cada padre respecto
    al que la anade). Las rutas son las de `anadidos` en la referencia: las mismas lineas, con el
    mismo `strip` y el mismo `_es_protegido`."""
    entradas: dict[str, list[str]] = {}
    actual: str | None = None
    for linea in salida.splitlines():
        if linea.startswith("\x01"):
            actual = linea[1:].strip()
        elif actual is not None and _es_protegido(linea.strip(), directorio):
            entradas.setdefault(linea.strip(), []).append(actual)
    return entradas


def _grafo(salida: str) -> tuple[dict[str, list[str]], dict[str, int], dict[str, int]] | None:
    """De un `log --topo-order --format=%H %ct %P HEAD`: los padres y la fecha de committer de cada
    commit, y la fecha mas antigua entre todos sus descendientes. None si una linea no se
    entiende."""
    padres: dict[str, list[str]] = {}
    fechas: dict[str, int] = {}
    orden: list[str] = []
    for linea in salida.splitlines():
        campos = linea.split()
        if len(campos) < 2 or not campos[1].isdigit():
            return None
        padres[campos[0]], fechas[campos[0]] = campos[2:], int(campos[1])
        orden.append(campos[0])
    min_descendiente: dict[str, int] = {}
    for sha in orden:  # hijos antes que padres
        tope = min(fechas[sha], min_descendiente.get(sha, fechas[sha]))
        for padre in padres[sha]:
            min_descendiente[padre] = min(min_descendiente.get(padre, tope), tope)
    return padres, fechas, min_descendiente


def _origen_o_motivo(
    del_recorrido: list[str],
    de_todo: list[str],
    padres: dict[str, list[str]],
    fechas: dict[str, int],
    min_descendiente: dict[str, int],
) -> tuple[str | None, str]:
    """El commit que la referencia tomaria como primero de un fichero (`commits[-1]` de su
    `log -m --diff-filter=A -- <ruta>`) si se puede saber SIN preguntarlo; si no, None y el motivo.

    `del_recorrido` son las entradas del fichero en el log del directorio de la referencia, y
    `de_todo` en el mismo log con `--full-history`, que no poda ninguna rama en ningun git. Se
    decide solo si (VALIDAR-EN-LOTE.md, fase 0 y F2):
    1. en todo el historial el fichero se crea UNA vez, en un commit que no es merge (un merge que
       lo lista como anadido respecto a TODOS sus padres lo crea el): el log del fichero, que sigue
       desde HEAD la existencia del fichero, llega a esa alta y a ninguna otra, pode o no git con
       `-m`;
    2. el log del directorio da esa misma alta como su unica entrada que no es merge, y la ultima;
    3. cada merge que lo lista, y todos sus descendientes, tienen fecha de committer POSTERIOR a la
       del alta: git imprime el log por fecha, y asi el alta sale la ultima tambien en el log del
       fichero, aunque haya fechas desordenadas en otra parte del historial.
    """
    try:
        veces: dict[str, int] = {}
        for sha in de_todo:
            veces[sha] = veces.get(sha, 0) + 1
        creaciones = [s for s, n in veces.items() if len(padres[s]) < 2 or n >= len(padres[s])]
        if len(creaciones) != 1:
            return None, f"{len(creaciones)} creaciones en todo el historial"
        alta = creaciones[0]
        if len(padres[alta]) >= 2:
            return None, "creado en un merge"
        propias = [s for s in del_recorrido if len(padres[s]) < 2]
        if propias != [alta] or del_recorrido[-1] != alta:
            return None, "el log del directorio no da el alta unica y ultima"
        for sha in veces:
            if (
                sha != alta
                and min(fechas[sha], min_descendiente.get(sha, fechas[sha])) <= fechas[alta]
            ):
                return None, "un merge que lo lista no es posterior al alta"
    except KeyError:
        return None, "un commit fuera del grafo"
    return alta, ""


_OBJETO = re.compile(r"([0-9a-f]{40}|[0-9a-f]{64}) \S+ \d+")
# Lo que la consulta por fichero de la referencia (`log -- <ruta>`) lee como comodin de pathspec:
# una ruta que los lleve casa tambien con otras, y el lote no la decide.
_COMODINES = ("*", "?", "[")


def _objetos(repo: Path, nombres: list[str]) -> list[str | None] | None:
    """El objeto de cada `<revision>:<ruta>` de `nombres` con UN `cat-file --batch-check` (lo que
    daba `_blob`, un `rev-parse` por nombre): su sha, o None si no existe. None si git falla o no
    responde exactamente una linea que se entienda por cada nombre."""
    respuesta = _git_con_entrada(
        repo, "".join(f"{n}\n" for n in nombres).encode("utf-8"), "cat-file", "--batch-check"
    )
    lineas = respuesta.splitlines() if respuesta is not None else []
    if len(lineas) != len(nombres):
        return None
    objetos: list[str | None] = []
    for nombre, linea in zip(nombres, lineas, strict=True):
        if linea == f"{nombre} missing":
            objetos.append(None)
        elif (encontrado := _OBJETO.fullmatch(linea)) is not None:
            objetos.append(encontrado.group(1))
        else:
            return None
    return objetos


def modificaciones_en_historial(
    repo: Path, directorio: str = DIRECTORIO_EVIDENCIA
) -> list[str] | None:
    """Ficheros protegidos modificados, borrados o renombrados respecto a su primer commit.

    None si no hay git. Incluye el arbol de trabajo: una edicion sin commitear tambien cuenta.

    Pide a git EN LOTE (`trabajo/validar-en-lote`, docs/validation/VALIDAR-EN-LOTE.md): siete
    procesos por directorio en vez de cuatro por fichero, con los mismos hallazgos, y en el mismo
    orden, que la referencia, `modificaciones_en_historial_por_fichero`. Los siete: un `rev-parse`
    (las dos preguntas de `historial_evaluable`), el `log -m` del directorio de la referencia (de
    el salen las mismas rutas que alli), `ls-files`, el mismo `log` con `--full-history`, el grafo
    con sus fechas, un `cat-file --batch-check` (el blob de cada fichero en su primer commit y en
    HEAD) y un `hash-object --stdin-paths` (el arbol de trabajo). Las rutas viajan por la entrada
    estandar, no por la linea de comandos.

    El primer commit de un fichero se decide sin preguntarlo solo cuando es inequivoco
    (`_origen_o_motivo`); si no, si su ruta lleva un comodin de pathspec, si el fichero no esta en
    HEAD o si falta el objeto de su alta, ese fichero se pregunta uno a uno, como en la referencia.
    Y si un comando del lote falla o responde algo que no se entiende, la respuesta es la de la
    referencia entera.
    """
    if _no_evaluable(repo):
        return None
    log = _git(
        repo,
        "log",
        "-m",
        "--format=%x01%H",
        "--name-only",
        "--diff-filter=A",
        "--no-renames",
        "--",
        directorio,
    )
    if log is None:
        return None
    rastreados = _rastreados(repo, directorio)
    del_recorrido = _entradas_del_log(log, directorio)
    anadidos = sorted(del_recorrido)
    vivos = [r for r in anadidos if r in rastreados]
    origenes: dict[str, str] = {}
    if vivos:
        todo = _git(
            repo,
            "log",
            "-m",
            "--full-history",
            "--format=%x01%H",
            "--name-only",
            "--diff-filter=A",
            "--no-renames",
            "--",
            directorio,
        )
        grafo_txt = _git(repo, "log", "--topo-order", "--format=%H %ct %P", "HEAD")
        grafo = _grafo(grafo_txt) if grafo_txt is not None else None
        if todo is None or grafo is None:
            return modificaciones_en_historial_por_fichero(repo, directorio)
        de_todo = _entradas_del_log(todo, directorio)
        for ruta in vivos:
            if any(c in ruta for c in _COMODINES):
                continue  # la consulta por fichero de la referencia la lee como patron: uno a uno
            alta, _ = _origen_o_motivo(del_recorrido[ruta], de_todo.get(ruta, []), *grafo)
            if alta is not None:
                origenes[ruta] = alta
    blobs: dict[str, tuple[str | None, str | None]] = {}
    if origenes:
        orden = list(origenes)
        nombres = [n for r in orden for n in (f"{origenes[r]}:{r}", f"HEAD:{r}")]
        objetos = _objetos(repo, nombres)
        if objetos is None:
            return modificaciones_en_historial_por_fichero(repo, directorio)
        for i, ruta in enumerate(orden):
            blobs[ruta] = (objetos[2 * i], objetos[2 * i + 1])
    veredictos: dict[str, str | None] = {}
    a_hashear: list[str] = []
    for ruta in anadidos:
        if ruta not in rastreados:
            veredictos[ruta] = f"borrado o renombrado: {ruta}"
            continue
        blob_origen, blob_head = blobs.get(ruta, (None, None))
        if ruta not in blobs or blob_head is None or blob_origen is None:
            # sin primer commit inequivoco, fuera de HEAD, o sin el objeto del alta (`cat-file`
            # mira que exista; el `rev-parse` de la referencia, no): uno a uno, como la referencia
            veredictos[ruta] = _violacion_de_un_fichero(repo, ruta)
        elif blob_origen and blob_origen != blob_head:
            veredictos[ruta] = f"modificado desde {origenes[ruta][:7]}: {ruta}"
        else:
            veredictos[ruta] = None
            if blob_origen and (repo / ruta).exists():
                a_hashear.append(ruta)
    if a_hashear:
        entrada = "".join(f"{r}\n" for r in a_hashear).encode("utf-8")
        salida = _git_con_entrada(repo, entrada, "hash-object", "--stdin-paths")
        actuales = salida.split() if salida is not None else []
        if len(actuales) != len(a_hashear):  # fallo o respuesta a medias: uno a uno
            actuales = [(_git(repo, "hash-object", "--", r) or "").strip() for r in a_hashear]
        for ruta, actual in zip(a_hashear, actuales, strict=True):
            if actual and actual != blobs[ruta][0]:
                veredictos[ruta] = f"modificado en el arbol de trabajo: {ruta}"
    return [v for ruta in anadidos if (v := veredictos[ruta]) is not None]


def modificaciones_en_historial_por_fichero(
    repo: Path, directorio: str = DIRECTORIO_EVIDENCIA
) -> list[str] | None:
    """REFERENCIA de `modificaciones_en_historial`: su cuerpo de antes del lote, sin cambios
    (`trabajo/validar-en-lote`, docs/validation/VALIDAR-EN-LOTE.md). Pregunta a git cuatro veces
    por fichero (el `log` de su primer commit, los dos blobs y el `hash-object` del arbol de
    trabajo). Se queda en el codigo como red: los tests comparan con ella la funcion publica.
    """
    if historial_evaluable(repo) is not None:
        return None
    historico = _git(
        repo,
        "log",
        "-m",
        "--format=",
        "--name-only",
        "--diff-filter=A",
        "--no-renames",
        "--",
        directorio,
    )
    if historico is None:
        return None
    rastreados_txt = _git(repo, "ls-files", "--", directorio) or ""
    rastreados = {linea.strip() for linea in rastreados_txt.splitlines() if linea.strip()}
    anadidos = sorted(
        {r.strip() for r in historico.splitlines() if _es_protegido(r.strip(), directorio)}
    )
    violaciones: list[str] = []
    for ruta in anadidos:
        if ruta not in rastreados:
            violaciones.append(f"borrado o renombrado: {ruta}")
            continue
        violacion = _violacion_de_un_fichero(repo, ruta)
        if violacion is not None:
            violaciones.append(violacion)
    return violaciones


def _violacion_de_un_fichero(repo: Path, ruta: str) -> str | None:
    """El hallazgo de UN fichero protegido y rastreado, preguntando a git por el (cuatro
    procesos): el cuerpo del bucle de la referencia, sin cambios, con un `return` donde habia un
    `continue`. La referencia lo usa para cada fichero y el lote para los que no puede decidir."""
    primero = (
        _git(repo, "log", "-m", "--format=%H", "--diff-filter=A", "--no-renames", "--", ruta) or ""
    )
    commits = primero.split()
    if not commits:
        return None
    origen = commits[-1]  # el mas antiguo
    blob_origen = _blob(repo, origen, ruta)
    blob_head = _blob(repo, "HEAD", ruta)
    if blob_origen and blob_head and blob_origen != blob_head:
        return f"modificado desde {origen[:7]}: {ruta}"
    if (repo / ruta).exists():
        actual = _git(repo, "hash-object", "--", ruta)
        if actual and blob_origen and actual.strip() != blob_origen:
            return f"modificado en el arbol de trabajo: {ruta}"
    return None


def modificaciones_preparadas(
    repo: Path, directorio: str = DIRECTORIO_EVIDENCIA
) -> list[str] | None:
    """Cambios en el indice que tocan ficheros protegidos. La llaman los tests de historial
    (`tests/contract/test_*_history.py`); el hook pre-commit no la usa: comprueba lo estadiado con
    `git diff --cached` y `awk` (`scripts/git-hooks/pre-commit`)."""
    salida = _git(repo, "diff", "--cached", "--name-status", "--", directorio)
    if salida is None:
        return None
    out: list[str] = []
    for linea in salida.splitlines():
        partes = linea.split("\t")
        if len(partes) < 2:
            continue
        estado, rutas = partes[0], partes[1:]
        if estado[0] in ("M", "D", "R", "C", "T") and any(
            _es_protegido(r, directorio) for r in rutas
        ):
            out.append(f"indice: {estado} {' -> '.join(rutas)}")
    return out


def fuentes_de_mensaje(mensaje: str) -> list[str]:
    """Ids declarados en trailers `Fuente:` (separados por comas o espacios).

    Solo cuenta el cuerpo: un asunto `Fuente: ADR-0001` no es un trailer.
    """
    ids: list[str] = []
    cuerpo = mensaje.split("\n", 1)[1] if "\n" in mensaje else ""
    for m in _TRAILER.finditer(cuerpo):
        ids.extend(x for x in re.split(r"[,\s]+", m.group(1)) if x)
    return ids


def commits_sin_fuente(
    repo: Path,
    desde: str | None,
    rutas: tuple[str, ...] = DIRECTORIOS_CON_FUENTE,
    ids_validos: set[str] | None = None,
    que: str = "spec/cases",
) -> list[str] | None:
    """Commits (desde `desde`, exclusivo) que tocan `rutas` sin un trailer `Fuente:` valido.

    `ids_validos`, si se da, exige ademas que cada id exista: evidencia, feedback y ADR por igual
    (un `ADR-9999` que no existe no es una fuente). None si no hay git, `desde` no existe o el
    historial no es evaluable (clon superficial).

    `que` solo nombra las rutas en el mensaje de un commit sin trailer; no cambia ninguna
    comprobacion. Con el valor por defecto el mensaje es el de siempre, byte a byte (los tramos no
    citables lo usan desde `trabajo/guardias-citas`, `tests/contract/test_tramos_fuente.py`).
    """
    rango = f"{desde}..HEAD" if desde else "HEAD"
    if desde and _git(repo, "rev-parse", "--verify", "-q", f"{desde}^{{commit}}") is None:
        return None
    if historial_evaluable(repo) is not None:
        return None
    salida = _git(repo, "log", "--format=%H%x1f%B%x1e", rango, "--", *rutas)
    if salida is None:
        return None
    problemas: list[str] = []
    for bloque in salida.split("\x1e"):
        if "\x1f" not in bloque:
            continue
        sha, mensaje = bloque.split("\x1f", 1)
        sha = sha.strip()
        if not sha:
            continue
        ids = fuentes_de_mensaje(mensaje)
        if not ids:
            problemas.append(f"{sha[:7]}: toca {que} sin trailer 'Fuente:'")
            continue
        for i in ids:
            if not _ID_FUENTE.match(i):
                problemas.append(f"{sha[:7]}: fuente con formato invalido {i!r}")
            elif ids_validos is not None and i not in ids_validos:
                problemas.append(f"{sha[:7]}: fuente inexistente {i}")
    return problemas
