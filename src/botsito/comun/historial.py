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


def modificaciones_en_historial(
    repo: Path, directorio: str = DIRECTORIO_EVIDENCIA
) -> list[str] | None:
    """Ficheros protegidos modificados, borrados o renombrados respecto a su primer commit.

    None si no hay git. Incluye el arbol de trabajo: una edicion sin commitear tambien cuenta.
    """
    return modificaciones_en_historial_por_fichero(repo, directorio)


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
        primero = (
            _git(repo, "log", "-m", "--format=%H", "--diff-filter=A", "--no-renames", "--", ruta)
            or ""
        )
        commits = primero.split()
        if not commits:
            continue
        origen = commits[-1]  # el mas antiguo
        blob_origen = _blob(repo, origen, ruta)
        blob_head = _blob(repo, "HEAD", ruta)
        if blob_origen and blob_head and blob_origen != blob_head:
            violaciones.append(f"modificado desde {origen[:7]}: {ruta}")
            continue
        if (repo / ruta).exists():
            actual = _git(repo, "hash-object", "--", ruta)
            if actual and blob_origen and actual.strip() != blob_origen:
                violaciones.append(f"modificado en el arbol de trabajo: {ruta}")
    return violaciones


def modificaciones_preparadas(
    repo: Path, directorio: str = DIRECTORIO_EVIDENCIA
) -> list[str] | None:
    """Cambios en el indice que tocan ficheros protegidos (para el hook pre-commit)."""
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
