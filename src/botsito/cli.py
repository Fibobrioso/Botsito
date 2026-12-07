"""Linea de comandos minima. Cada funcionalidad anade su subcomando aqui."""

from __future__ import annotations

import argparse
import ast
import math
import re
import subprocess
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import TYPE_CHECKING, Any

from botsito import __version__
from botsito.domain.valores import HoraLocal

if TYPE_CHECKING:
    from botsito.corpus.fotogramas import Obligatorio
    from botsito.corpus.glosario import Glosario
    from botsito.evidence.modelo import EvidenceItem

STATE_FILE = "PROJECT_STATE.md"
# La historia de PROJECT_STATE (rama `trabajo/dieta-y-skills`, 2026-10-01): solo se amplia, y cada
# archivo copia tal cual un PROJECT_STATE.md entero, con sus secciones `##` (docs/state/README.md).
HISTORY_FILE = "docs/state/HISTORIA.md"
# `--crudo` (`trabajo/cuarentena-por-defecto`): la CLI ensena el corpus FILTRADO por defecto.
AYUDA_CRUDO = (
    "sin filtrar la cuarentena: SOLO Aleks, en su propia terminal (la guardia de Claude Code "
    "lo bloquea)"
)


def _read_section(text: str, title: str) -> str:
    """Devuelve el cuerpo de la seccion `## title` sin lineas vacias, o cadena vacia."""
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip() == title
            continue
        if inside and line.strip():
            out.append(line.strip())
    return "\n".join(out)


def _read_sections(text: str, title: str) -> str:
    """Como `_read_section`, pero junta TODAS las secciones `## title` (una por archivo de la
    historia); una linea `# ` cierra la seccion, porque abre el archivo siguiente."""
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        if line.startswith("# ") or line.startswith("## "):
            inside = line.startswith("## ") and line[3:].strip() == title
            continue
        if inside and line.strip():
            out.append(line.strip())
    return "\n".join(out)


def _git(repo: Path, *args: str) -> str | None:
    result = subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        cwd=repo,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def _current_branch(repo: Path) -> str:
    # symbolic-ref funciona tambien en una rama sin commits; rev-parse no.
    return _git(repo, "symbolic-ref", "--short", "HEAD") or ""


def contar_tests(repo: Path) -> int:
    """Funciones `test_*` bajo tests/, contadas por AST (sin ejecutar nada)."""
    total = 0
    for py in (repo / "tests").rglob("test_*.py"):
        tree = ast.parse(py.read_text(encoding="utf-8"))
        total += sum(
            1
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
            and node.name.startswith("test_")
        )
    return total


def _ultimo_tag_estable(repo: Path) -> tuple[str, str] | None:
    tags = _git(repo, "tag", "-l", "stable/*", "--sort=-creatordate")
    if not tags:
        return None
    tag = tags.splitlines()[0].strip()
    commit = _git(repo, "rev-parse", "--short", f"{tag}^{{commit}}")
    return (tag, commit) if commit else None


def state_check(repo: Path) -> int:
    """Comprueba que PROJECT_STATE.md dice la verdad sobre el repositorio.

    1. `Current Branch` coincide con la rama real (se omite con HEAD separado).
    2. `Tests Currently Passing` empieza por el recuento real de funciones de test.
    3. `Last Stable Commit` empieza por el commit del ultimo tag `stable/*` (si hay tags).
    4. Toda funcionalidad en `Completed Features` tiene su informe en docs/validation/: las de
       PROJECT_STATE.md y las de cada archivo de docs/state/HISTORIA.md.
    5. En `main`, lo commiteado despues del ultimo tag estable solo puede tocar PROJECT_STATE.md
       (el ritual de merge deja un commit docs(state) tras el tag; nada mas entra sin tag).
    """
    state_path = repo / STATE_FILE
    if not state_path.exists():
        print(f"ERROR: falta {STATE_FILE}")
        return 2
    text = state_path.read_text(encoding="utf-8")
    errores: list[str] = []

    declared = _read_section(text, "Current Branch")
    actual = _current_branch(repo)
    if not actual:
        print("AVISO: sin rama activa (HEAD separado o sin git); se omite la comprobacion de rama")
    elif declared != actual:
        errores.append(f"PROJECT_STATE declara la rama '{declared}'; la rama actual es '{actual}'")

    tests_line = _read_section(text, "Tests Currently Passing").splitlines()[:1]
    m = re.match(r"\s*(\d+)", tests_line[0]) if tests_line else None
    reales = contar_tests(repo)
    if m is None:
        errores.append("'Tests Currently Passing' debe empezar por el numero de tests")
    elif int(m.group(1)) != reales:
        errores.append(
            f"'Tests Currently Passing' dice {m.group(1)}; hay {reales} funciones de test"
        )

    estable = _ultimo_tag_estable(repo)
    if estable is not None:
        tag, commit = estable
        declarado = _read_section(text, "Last Stable Commit").split("·")[0].strip()
        if not declarado or not (declarado.startswith(commit) or commit.startswith(declarado)):
            errores.append(
                f"'Last Stable Commit' dice '{declarado}'; el tag {tag} apunta a {commit}"
            )

        if actual == "main":
            tocados = _git(repo, "diff", "--name-only", f"{tag}..HEAD") or ""
            ajenos = sorted(f for f in tocados.splitlines() if f.strip() and f != STATE_FILE)
            if ajenos:
                errores.append(
                    f"main tiene cambios sin tag estable desde {tag}: {', '.join(ajenos)} "
                    "(en main, tras el tag, solo puede cambiar PROJECT_STATE.md; el HANDOFF y "
                    "cualquier otro fichero entran por una rama con su tag: MASTER_PLAN §F)"
                )

    historia = repo / HISTORY_FILE
    completadas = _read_section(text, "Completed Features")
    if historia.exists():
        completadas += "\n" + _read_sections(
            historia.read_text(encoding="utf-8"), "Completed Features"
        )
    for line in completadas.splitlines():
        mm = re.match(r"-\s*(F\d{2})\b", line)
        if mm and not list((repo / "docs" / "validation").glob(f"{mm.group(1)}-*.md")):
            errores.append(f"{mm.group(1)} figura como completada sin informe en docs/validation/")

    if errores:
        for e in errores:
            print(f"ERROR: {e}")
        return 1
    feature = _read_section(text, "Current Feature")
    print(f"OK: rama '{actual or '(sin rama)'}' - funcionalidad actual: {feature or '-'}")
    return 0


def knowledge_validate(repo: Path) -> int:
    """Imprime `validation.knowledge.validar` (el orquestador vive alli, ADR-0006)."""
    from botsito.validation.knowledge import validar

    codigo, lineas = validar(repo)
    for linea in lineas:
        print(linea)
    return codigo


def corpus_inventory(repo: Path, sin_hash: bool) -> int:
    """Genera knowledge/corpus/manifest.yaml desde fuentes.yaml y el disco."""
    from botsito.corpus.inventario import (
        InventarioError,
        cargar_fuentes,
        escribir_manifiesto,
        inventariar,
        validar_manifiesto,
    )

    try:
        fuentes = cargar_fuentes(repo / "knowledge" / "corpus" / "fuentes.yaml")
        manifiesto = inventariar(repo, fuentes, hashear=not sin_hash)
    except InventarioError as exc:
        print(f"ERROR: {exc}")
        return 1
    problemas = validar_manifiesto(manifiesto, fuentes)
    escribir_manifiesto(manifiesto, repo / "knowledge" / "corpus" / "manifest.yaml")
    for p in problemas:
        print(f"AVISO: {p}")
    r = manifiesto["resumen"]
    print(
        "OK: manifiesto escrito · "
        + " · ".join(f"{k}: {v['ficheros']} ficheros, {v['bytes']:,} bytes" for k, v in r.items())
    )
    for i in manifiesto["indices_heredados"]:
        print(f"  {i['ruta']}: {i['fotogramas']} fotogramas, {len(i['huecos'])} huecos > umbral")
    return 1 if problemas else 0


def corpus_check(repo: Path, hashes: bool) -> int:
    """Compara el manifiesto con el disco (tamanos; con --hashes tambien SHA-256)."""
    from botsito.corpus.inventario import (
        InventarioError,
        cargar_fuentes,
        cargar_manifiesto,
        comprobar_contra_disco,
        validar_manifiesto,
    )

    try:
        fuentes = cargar_fuentes(repo / "knowledge" / "corpus" / "fuentes.yaml")
        manifiesto = cargar_manifiesto(repo / "knowledge" / "corpus" / "manifest.yaml")
    except InventarioError as exc:
        print(f"ERROR: {exc}")
        return 1
    problemas = validar_manifiesto(manifiesto, fuentes)
    if not problemas:
        problemas = comprobar_contra_disco(manifiesto, repo, hashes=hashes)
    for p in problemas:
        print(f"ERROR: {p}")
    if not problemas:
        print(f"OK: el corpus coincide con el manifiesto ({'hashes' if hashes else 'tamanos'})")
    return 1 if problemas else 0


def _video_del_corpus(repo: Path, video_id: str) -> tuple[Path, str, str, float]:
    """(raiz del corpus, fichero, sha256, duracion) del video segun fuentes y manifiesto."""
    from botsito.corpus.inventario import cargar_fuentes, cargar_manifiesto

    fuentes = cargar_fuentes(repo / "knowledge" / "corpus" / "fuentes.yaml")
    manifiesto = cargar_manifiesto(repo / "knowledge" / "corpus" / "manifest.yaml")
    videos = {v["video_id"]: v for v in manifiesto.get("videos") or []}
    if video_id not in videos:
        from botsito.corpus.inventario import InventarioError

        raise InventarioError(f"video {video_id!r} no esta en el manifiesto del corpus")
    v = videos[video_id]
    return repo / fuentes.raiz, str(v["fichero"]), str(v["sha256"]), float(v["duracion_s"])


def _glosario(repo: Path) -> Glosario:
    from botsito.corpus.glosario import cargar_glosario

    return cargar_glosario(repo / "knowledge" / "corpus" / "glosario_asr.yaml")


def corpus_transcribe(repo: Path, args: argparse.Namespace) -> int:
    """Transcribe un video del corpus por fragmentos con desfase absoluto (F04, ADR-0007)."""
    from botsito.corpus.audio import AudioError, ParametrosCorte
    from botsito.corpus.glosario import GlosarioError
    from botsito.corpus.inventario import InventarioError
    from botsito.corpus.pipeline_transcripcion import transcribir_video
    from botsito.corpus.transcripcion import MotorAsr, MotorFalso, TranscripcionError

    try:
        raiz, fichero, sha, duracion = _video_del_corpus(repo, args.video)
        glosario = _glosario(repo)
    except (InventarioError, GlosarioError) as exc:
        print(f"ERROR: {exc}")
        return 1
    # El VAD (ADR-0007, enmienda 2026-11-27): se valida ANTES de gastar GPU, y la descripcion
    # pura no carga el modelo.
    from botsito.corpus.motor_whisper import ConfiguracionVad, describir_vad

    try:
        if args.ensayo and args.reemplaza_a:
            raise TranscripcionError(
                "un ensayo no registra nada: --ensayo no va con --reemplaza-a (la ganadora se "
                "registra despues, sin --ensayo)"
            )
        vad = ConfiguracionVad.desde(
            activo=not args.sin_vad,
            threshold=args.vad_threshold,
            neg_threshold=args.vad_neg_threshold,
            min_speech_duration_ms=args.vad_min_speech_duration_ms,
            max_speech_duration_s=args.vad_max_speech_duration_s,
            min_silence_duration_ms=args.vad_min_silence_duration_ms,
            speech_pad_ms=args.vad_speech_pad_ms,
        )
    except TranscripcionError as exc:
        print(f"ERROR: {exc}")
        return 1
    motor: MotorAsr
    if args.motor == "falso":
        motor = MotorFalso(vad=None if vad.por_defecto else describir_vad(vad))
    else:
        from botsito.corpus.motor_whisper import ConfiguracionWhisper, MotorWhisper

        motor = MotorWhisper(
            ConfiguracionWhisper(
                args.modelo, args.dispositivo, args.compute_type, glosario.prompt_inicial, vad
            )
        )
    try:
        parametros = ParametrosCorte(objetivo_s=args.objetivo_s, min_s=args.min_s, max_s=args.max_s)
        if args.reemplaza_a:
            _comprobar_reemplaza_a(repo, args.video, args.reemplaza_a)
    except (AudioError, TranscripcionError) as exc:
        print(f"ERROR: {exc}")
        return 1

    def progreso(fragmento: object, n: int) -> None:
        print(f"  fragmento {getattr(fragmento, 'indice', '?')}: {n} segmentos", flush=True)

    try:
        r = transcribir_video(
            repo,
            _carpeta_datos(repo),
            raiz,
            args.video,
            fichero,
            sha,
            duracion,
            motor,
            glosario,
            parametros,
            progreso,
            reemplaza_a=args.reemplaza_a,
            ensayo=args.ensayo,
        )
    except (AudioError, TranscripcionError, ImportError, OSError, RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}")  # RuntimeError/ValueError: faster-whisper, ctranslate2 y CUDA
        return 1
    if not r.registrado:
        print(f"ENSAYO: {r.transcripcion_id} ({len(r.segmentos)} segmentos), sin manifiesto")
        print(f"  carpeta: {r.carpeta} (no es la activa; nada registrado)")
        return 0
    print(f"OK: {r.transcripcion_id} ({len(r.segmentos)} segmentos)")
    print(f"  cruda: {r.cruda}")
    print(
        f"  manifiesto: {r.manifiesto.relative_to(repo).as_posix()} (INMUTABLE; commit sin editar)"
    )
    return 0


def _comprobar_reemplaza_a(repo: Path, video_id: str, tid: str) -> None:
    """Antes de gastar GPU: la transcripcion reemplazada existe y es del mismo video."""
    from botsito.corpus.manifiestos_transcripcion import (
        ManifiestoTranscripcionError,
        cargar_todos,
    )
    from botsito.corpus.transcripcion import TranscripcionError

    try:
        previas = {t.id: t for t in cargar_todos(repo)}
    except ManifiestoTranscripcionError as exc:
        raise TranscripcionError(str(exc)) from exc
    if tid not in previas:
        raise TranscripcionError(f"--reemplaza-a {tid}: no existe ese manifiesto")
    if previas[tid].video_id != video_id:
        raise TranscripcionError(
            f"--reemplaza-a {tid}: es de {previas[tid].video_id}, no de {video_id}"
        )


def corpus_glossary_apply(repo: Path, args: argparse.Namespace) -> int:
    """Regenera corregida.jsonl y correcciones.jsonl de una o todas las transcripciones."""
    from botsito.corpus.glosario import GlosarioError
    from botsito.corpus.manifiestos_transcripcion import (
        ManifiestoTranscripcionError,
        cargar_todos,
        carpeta_de,
    )
    from botsito.corpus.pipeline_transcripcion import cargar_cruda, corregir
    from botsito.corpus.transcripcion import TranscripcionError

    try:
        glosario = _glosario(repo)
        items = cargar_todos(repo)
    except (GlosarioError, ManifiestoTranscripcionError) as exc:
        print(f"ERROR: {exc}")
        return 1
    datos = _carpeta_datos(repo)
    if args.video and not any(t.video_id == args.video for t in items):
        print(f"ERROR: no hay ninguna transcripcion registrada del video {args.video!r}")
        return 1
    n = 0
    for t in items:
        if args.video and t.video_id != args.video:
            continue
        carpeta = carpeta_de(datos, t)
        if not (carpeta / "cruda.jsonl").is_file():
            print(f"AVISO: {t.id}: cruda no esta en esta maquina")
            continue
        try:
            # LLAMADOR AUTORIZADO de `crudo=True` (orden del consultor del 2026-10-01): la
            # corregida se recalcula desde la cruda ENTERA (ADR-0007), y no se imprime nada.
            cambios = corregir(carpeta, cargar_cruda(carpeta, crudo=True), glosario, t.id)
        except TranscripcionError as exc:
            print(f"ERROR: {t.id}: {exc}")
            return 1
        print(f"OK: {t.id}: {cambios} sustituciones (glosario {glosario.version})")
        n += 1
    print(f"{n} transcripciones corregidas")
    return 0


def corpus_transcript_check(repo: Path) -> int:
    from botsito.corpus.glosario import GlosarioError
    from botsito.corpus.manifiestos_transcripcion import (
        ManifiestoTranscripcionError,
        cargar_todos,
        comprobar,
    )

    try:
        items = cargar_todos(repo)
        glosario = _glosario(repo)
    except (GlosarioError, ManifiestoTranscripcionError) as exc:
        print(f"ERROR: {exc}")
        return 1
    errores, avisos = comprobar(items, _carpeta_datos(repo), glosario)
    for a in avisos:
        print(f"AVISO: {a}")
    for e in errores:
        print(f"ERROR: {e}")
    if not errores:
        print(f"OK: {len(items)} transcripciones coherentes con el disco y el glosario")
    return 1 if errores else 0


def corpus_transcript_show(repo: Path, args: argparse.Namespace) -> int:
    """Cita literal con marcas: lo que F07 copia en `cita_literal`. FILTRADA por defecto
    (`botsito.corpus.cuarentena`); al final dice cuantos segmentos oculto y por que."""
    from botsito.corpus.cuarentena import TramosNoCitablesError, filtro_de, resumen
    from botsito.corpus.manifiestos_transcripcion import (
        ManifiestoTranscripcionError,
        activa_de,
        cargar_todos,
        carpeta_de,
    )
    from botsito.corpus.pipeline_transcripcion import cargar_corregida, cargar_cruda
    from botsito.corpus.transcripcion import (
        TranscripcionError,
        a_texto_legible,
        parse_ms,
        texto_entre,
    )

    try:
        t = activa_de(cargar_todos(repo), args.video, args.transcripcion)
        carpeta = carpeta_de(_carpeta_datos(repo), t)
        filtro = filtro_de(repo, t.video_id, _meses_libres(repo))
        cargar = cargar_cruda if args.capa == "cruda" else cargar_corregida
        segmentos = cargar(carpeta, filtro, crudo=args.crudo)
        t0, t1 = parse_ms(args.t0), parse_ms(args.t1)
        if t1 < t0:
            raise TranscripcionError("--t1 no puede ser anterior a --t0")
        if args.margen_s < 0:
            raise TranscripcionError("--margen-s no puede ser negativo")
        margen = round(args.margen_s * 1000)
        trozo = texto_entre(segmentos, t0, t1, margen, filtro=filtro, crudo=args.crudo)
    except (
        ManifiestoTranscripcionError,
        TranscripcionError,
        TramosNoCitablesError,
        OSError,
    ) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"# {t.id} · capa {args.capa} · {args.t0}-{args.t1} (margen {args.margen_s:g} s)")
    sys.stdout.write(a_texto_legible(trozo))
    if aviso := resumen(filtro.ocultos_entre(max(t0 - margen, 0), t1 + margen)):
        print(aviso)
    return 0


def _obligatorios(repo: Path) -> list[Obligatorio]:
    from botsito.corpus.fotogramas import FICHERO_OBLIGATORIOS, cargar_obligatorios

    return cargar_obligatorios(repo / FICHERO_OBLIGATORIOS)


def corpus_frames_extract(repo: Path, args: argparse.Namespace) -> int:
    """Cobertura completa a 1 fps sin perdida mas los obligatorios (F05, ADR-0008)."""
    from botsito.corpus.fotogramas import FotogramasError, extraer_video
    from botsito.corpus.inventario import InventarioError
    from botsito.corpus.manifiestos_fotogramas import ManifiestoFotogramasError, cargar_todos

    try:
        raiz, fichero, sha, duracion = _video_del_corpus(repo, args.video)
        obligatorios = [o.t_ms for o in _obligatorios(repo) if o.video_id == args.video]
        if args.reemplaza_a:
            previas = {t.id: t for t in cargar_todos(repo)}
            if args.reemplaza_a not in previas:
                raise FotogramasError(f"--reemplaza-a {args.reemplaza_a}: no existe ese manifiesto")
            if previas[args.reemplaza_a].video_id != args.video:
                raise FotogramasError(
                    f"--reemplaza-a {args.reemplaza_a}: es de "
                    f"{previas[args.reemplaza_a].video_id}, no de {args.video}"
                )
        r = extraer_video(
            repo,
            _carpeta_datos(repo),
            raiz,
            args.video,
            fichero,
            sha,
            duracion,
            obligatorios,
            reemplaza_a=args.reemplaza_a,
            progreso=lambda msg: print(f"  {msg}", flush=True),
        )
    except (InventarioError, FotogramasError, ManifiestoFotogramasError, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1
    extra = sum(1 for f in r.fotogramas if f.origen == "obligatorio")
    print(f"OK: {r.fotogramas_id} ({len(r.fotogramas)} fotogramas, {extra} extra)")
    print(f"  indice: {r.indice}")
    print(
        f"  manifiesto: {r.manifiesto.relative_to(repo).as_posix()} (INMUTABLE; commit sin editar)"
    )
    return 0


def corpus_frames_check(repo: Path) -> int:
    from botsito.corpus.fotogramas import FotogramasError
    from botsito.corpus.manifiestos_fotogramas import (
        ManifiestoFotogramasError,
        cargar_todos,
        comprobar,
        comprobar_obligatorios,
    )

    try:
        items = cargar_todos(repo)
        obligatorios = _obligatorios(repo)
    except (FotogramasError, ManifiestoFotogramasError) as exc:
        print(f"ERROR: {exc}")
        return 1
    errores, avisos = comprobar(items, _carpeta_datos(repo))
    errores += comprobar_obligatorios(items, obligatorios)
    for a in avisos:
        print(f"AVISO: {a}")
    for e in errores:
        print(f"ERROR: {e}")
    if not errores:
        print(
            f"OK: {len(items)} extracciones coherentes con el disco; "
            f"{len(obligatorios)} obligatorios presentes"
        )
    return 1 if errores else 0


def corpus_frames_show(repo: Path, args: argparse.Namespace) -> int:
    """Fotogramas mas cercanos a un instante, con la referencia citable `fr-<id>/<t_ms>` y el
    segmento de la transcripcion activa que cubre ese instante (si la hay)."""
    from botsito.corpus.fotogramas import FotogramasError, cargar_indice, mas_cercanos, referencia
    from botsito.corpus.manifiestos_fotogramas import (
        ManifiestoFotogramasError,
        activa_de,
        cargar_todos,
        carpeta_de,
    )
    from botsito.corpus.transcripcion import TranscripcionError, formato_ms, parse_ms

    try:
        t_ms = parse_ms(args.t)
        fr = activa_de(cargar_todos(repo), args.video)
        carpeta = carpeta_de(_carpeta_datos(repo), fr)
        if not (carpeta / "index.jsonl").is_file():
            raise FotogramasError(f"{fr.id}: los fotogramas no estan en esta maquina ({carpeta})")
        fin_ms = round(float(fr.doc["duracion_video_s"]) * 1000)
        elegidos = mas_cercanos(cargar_indice(carpeta), t_ms, args.n, fin_ms)
    except (ManifiestoFotogramasError, FotogramasError, TranscripcionError, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"# {fr.id} · {args.t} ({t_ms} ms)")
    for f in elegidos:
        print(
            f"{referencia(fr.id, f.t_ms)}\t{formato_ms(f.pts_ms)}\t{f.origen}\t"
            f"{(carpeta / f.fichero).as_posix()}"
        )
    print(_segmento_en(repo, args.video, t_ms, args.crudo))
    return 0


def _segmento_en(repo: Path, video_id: str, t_ms: int, crudo: bool = False) -> str:
    """El segmento que cubre el instante, FILTRADO salvo con `crudo` (Aleks, en su terminal)."""
    from botsito.corpus.cuarentena import TramosNoCitablesError, filtro_de, resumen
    from botsito.corpus.manifiestos_transcripcion import (
        ManifiestoTranscripcionError,
        activa_de,
        cargar_todos,
        carpeta_de,
    )
    from botsito.corpus.pipeline_transcripcion import cargar_cruda
    from botsito.corpus.transcripcion import a_texto_legible, texto_entre

    try:
        tr = activa_de(cargar_todos(repo), video_id)
        carpeta = carpeta_de(_carpeta_datos(repo), tr)
        if not (carpeta / "cruda.jsonl").is_file():
            return f"# transcripcion {tr.id}: cruda no esta en esta maquina"
        filtro = filtro_de(repo, video_id, _meses_libres(repo))
        segmentos = cargar_cruda(carpeta, filtro, crudo=crudo)
        trozo = texto_entre(segmentos, t_ms, t_ms, 0, filtro=filtro, crudo=crudo)
    except TramosNoCitablesError as exc:
        return f"# ERROR: {exc}"
    except (ManifiestoTranscripcionError, OSError, ValueError):
        return "# sin transcripcion activa para este video"
    if not trozo:
        if aviso := resumen(filtro.ocultos_entre(t_ms, t_ms)):
            return f"# transcripcion {tr.id}: {aviso}"
        return f"# transcripcion {tr.id}: ningun segmento cubre este instante"
    return f"# transcripcion {tr.id} (cruda):\n" + a_texto_legible(trozo).rstrip()


class _EntornoEvidencia:
    """Lo que `evidence new|accept|propose` necesitan: fuentes, manifiesto, evidencia existente
    y el contexto de verificacion (crudas, referencias, transcripciones)."""

    def __init__(self, repo: Path) -> None:
        from botsito.corpus.inventario import cargar_fuentes, cargar_manifiesto
        from botsito.evidence.modelo import cargar_evidencia
        from botsito.validation.contexto_evidencia import construir_contexto

        self.repo = repo
        self.videos = {
            v.video_id
            for v in cargar_fuentes(repo / "knowledge" / "corpus" / "fuentes.yaml").videos
        }
        ruta_manifiesto = repo / "knowledge" / "corpus" / "manifest.yaml"
        self.manifiesto = cargar_manifiesto(ruta_manifiesto) if ruta_manifiesto.exists() else None
        self.directorio = repo / "knowledge" / "evidence"
        self.existentes = cargar_evidencia(self.directorio)
        self.contexto, self.temas = construir_contexto(repo, _carpeta_datos(repo), self.manifiesto)

    def comprobar(self, item: EvidenceItem) -> list[str]:
        """Problemas del item nuevo en el contexto real: manifiesto, referencias y cita."""
        from botsito.evidence.modelo import validar_contra_manifiesto, verificar_citas
        from botsito.evidence.verificacion import comprobar_referencias, ventana_no_citable

        todos = [*self.existentes, item]
        problemas: list[str] = []
        # La ventana no pisa un tramo no citable ni un segmento que lo solape (VENTANA-EV-V9.md).
        # Sin la cruda solo se mira el tramo; ese caso ya es un problema mas abajo para el audio.
        # El mismo criterio que `knowledge validate` y `evidence propose --check`: solo una cita de
        # audio con su transcripcion mira los segmentos (revisor de la rama, B1).
        segmentos = (
            self.contexto.crudas(item.transcripcion)
            if item.cita_de_audio and item.transcripcion and self.contexto.crudas
            else None
        )
        fuera = ventana_no_citable(self.contexto, item.video_id, item.t0_ms, item.t1_ms, segmentos)
        if fuera is not None:
            problemas.append(f"{item.id}: {fuera}")
        if self.manifiesto is not None:
            problemas += validar_contra_manifiesto(todos, self.manifiesto, self.contexto)
        elif item.modalidad in ("pantalla", "ambas") or item.fotogramas:
            # Sin manifiesto del corpus, las referencias se comprueban igual.
            if self.contexto.referencias is None:
                problemas.append(f"{item.id}: faltan referencias conocidas para validar fotogramas")
            else:
                problemas += [
                    f"{item.id}: {p}"
                    for p in comprobar_referencias(
                        item.video_id,
                        item.t0_ms,
                        item.t1_ms,
                        item.modalidad,
                        list(item.fotogramas),
                        self.contexto.referencias,
                    )
                ]
        if item.cita_de_audio and item.transcripcion:
            if self.contexto.activas.get(item.video_id) != item.transcripcion:
                problemas.append(
                    f"{item.id}: transcripcion {item.transcripcion} no es la activa de "
                    f"{item.video_id} ({self.contexto.activas.get(item.video_id)})"
                )
            if self.contexto.crudas and self.contexto.crudas(item.transcripcion) is None:
                problemas.append(
                    f"{item.id}: la cruda de {item.transcripcion} no esta en data/: la cita no "
                    "se puede verificar aqui"
                )
        p_citas, _avisos, _loc = verificar_citas([item], self.contexto)
        problemas += p_citas
        return [p for p in problemas if p.startswith(item.id)]


def _errores_evidencia() -> tuple[type[Exception], ...]:
    from botsito.corpus.inventario import InventarioError
    from botsito.corpus.manifiestos_fotogramas import ManifiestoFotogramasError
    from botsito.corpus.manifiestos_transcripcion import ManifiestoTranscripcionError
    from botsito.evidence.modelo import EvidenciaError
    from botsito.evidence.propuestas import PropuestaError

    return (
        InventarioError,
        ManifiestoFotogramasError,
        ManifiestoTranscripcionError,
        EvidenciaError,
        PropuestaError,
    )


def spec_status(repo: Path) -> int:
    """Con que esta corriendo el bot y que sigue en revision (F11).

    La sesion 1 dejo valores que el trader dijo con su voz y ambiguedades abiertas sobre esos
    mismos valores. Las dos cosas son ciertas a la vez: el valor es CONFIRMED porque lo dijo el, y
    la ambiguedad sigue abierta porque hay algo que medir. Esto lo ensena junto en vez de
    degradar el estado del parametro.
    """
    from botsito.cases.ambiguedades import (
        FICHERO_AMBIGUEDADES,
        AmbiguedadError,
        cargar_ambiguedades,
    )
    from botsito.config.registro import Estado, RegistroError, cargar_registro
    from botsito.spec.manifiesto import (
        FICHERO_MANIFIESTO,
        ManifiestoSpecError,
    )
    from botsito.spec.manifiesto import (
        cargar_manifiesto as cargar_manifiesto_spec,
    )
    from botsito.spec.modelo import FICHERO_SPEC, SpecError, cargar_reglas, es_ejecutable

    try:
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        reglas = cargar_reglas(repo / FICHERO_SPEC)
        manifiesto = cargar_manifiesto_spec(repo / FICHERO_MANIFIESTO)
        ambiguedades = cargar_ambiguedades(repo / FICHERO_AMBIGUEDADES)
    except (RegistroError, SpecError, ManifiestoSpecError, AmbiguedadError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"spec {manifiesto['spec_version']} · hash {str(manifiesto['hash'])[:12]}…")

    # Una regla con `pendiente_definicion` TIENE `forma` y NO se puede ejecutar: es el mecanismo
    # que F12 creo para una regla vigente cuya condicion nadie ha definido. Contarla entre las
    # ejecutables hacia que `spec status` dijera "0 todavia en prosa" mientras el documento
    # generado decia de RN-028 "No es ejecutable todavia", y RN-028 es un `gate`: la maxima
    # precedencia. Quien leyera el recuento concluia que la spec esta lista para F22 (F13,
    # auditoria de cierre).
    ejecutables = [r for r in reglas if es_ejecutable(r)]
    a_medias = [r for r in reglas if r.forma is not None and not es_ejecutable(r)]
    linea_reglas = (
        f"  {sum(1 for r in reglas if r.vigente)} reglas vigentes, "
        f"{sum(1 for r in reglas if not r.vigente)} descartadas; "
        f"{len(ejecutables)} con forma ejecutable y "
        f"{sum(1 for r in reglas if r.vigente and r.forma is None)} todavia en prosa"
    )
    if a_medias:
        ids = ", ".join(
            f"{r.id} ({(r.forma or {}).get('pendiente_definicion')})"
            for r in sorted(a_medias, key=lambda x: x.id)
        )
        linea_reglas += f"; {len(a_medias)} vigente(s) SIN CONDICION definida todavia: {ids}"
    print(linea_reglas)
    confirmados = [n for n, p in registro.parametros.items() if p.estado is Estado.CONFIRMED]
    unknown = [n for n, p in registro.parametros.items() if p.estado is Estado.UNKNOWN]
    # Las tres cuentas, y no dos: mientras no hubo ningun DEFAULT_AMBIGUOUS, "con valor" y "sin
    # el" parecian cubrir el registro y sumaban el total. En cuanto aparecio el primero dejaron de
    # sumar, y ademas "sin valor" era falso -un default TIENE valor; lo que no tiene es respaldo-.
    defaults = [n for n, p in registro.parametros.items() if p.estado is Estado.DEFAULT_AMBIGUOUS]
    linea = f"  {len(confirmados)} parametros confirmados"
    if defaults:
        linea += f", {len(defaults)} con un default nuestro"
    print(f"{linea}, {len(unknown)} sin valor a proposito ({len(registro.parametros)} en total)")

    abiertas = [a for a in ambiguedades if a.estado == "ABIERTA"]
    # Separadas por lo que hace falta para cerrarlas: preguntar al trader o medir. Hasta el
    # 2026-09-16 salian juntas, y los parametros de A-28 -una medicion en el terminal de FTMO-
    # aparecian abajo como "falta preguntarlo".
    en_revision: dict[str, list[str]] = {}
    por_medir: set[str] = set()
    for a in abiertas:
        for nombre in a.parametros:
            en_revision.setdefault(nombre, []).append(a.id)
            if a.clase == "medicion":
                por_medir.add(nombre)
    for titulo, grupo in (
        ("Corriendo con un valor que sigue en revision (falta preguntarlo):", False),
        ("Corriendo con un valor que sigue en revision (falta MEDIRLO, no se pregunta):", True),
    ):
        nombres = sorted(n for n in en_revision if (n in por_medir) is grupo)
        if not nombres:
            continue
        print(f"\n{titulo}")
        for nombre in nombres:
            p = registro.parametros.get(nombre)
            valor = "(sin valor)" if p is None or p.valor is None else str(p.valor)
            print(f"  {nombre:32} {valor:24} {', '.join(sorted(en_revision[nombre]))}")
    # Sin esta linea, DECIDIDA seria invisible: `spec status` solo miraba las ABIERTAS, asi que
    # una ambiguedad cerrada por decision del consultor desapareceria del informe entero.
    decididas = [a for a in ambiguedades if a.estado == "DECIDIDA"]
    if decididas:
        print("\nCerradas por decision del consultor (no las respondio el trader):")
        for a in sorted(decididas, key=lambda x: int(x.id[2:])):
            print(f"  {a.id:6} {a.decision}  {a.decidida_el}  {a.titulo}")
    sin_parametro = [a.id for a in abiertas if not a.parametros]
    if sin_parametro:
        print("\nAmbiguedades abiertas sin parametro asociado: " + ", ".join(sorted(sin_parametro)))
    if unknown:
        # "A proposito" no es una etiqueta que se pueda dar por buena: un parametro sin valor
        # lo esta porque el trader lo RECHAZO -y entonces hay un registro REJECT que lo dice-
        # o porque todavia no se le ha preguntado, que es como nacieron los 24 de F10.
        # Llamar "a proposito" a los dos era afirmar algo que nadie habia comprobado (F12).
        from botsito.feedback.modelo import cargar_feedback

        try:
            rechazados = {
                r.objetivo.id
                for r in cargar_feedback(repo / "knowledge" / "feedback")
                if str(r.accion) == "REJECT" and str(r.objetivo.tipo) == "parametro"
            }
        except (OSError, ValueError):
            rechazados = set()
        a_proposito = sorted(x for x in unknown if x in rechazados)
        sin_medir = sorted(x for x in unknown if x not in rechazados and x in por_medir)
        sin_justificar = sorted(x for x in unknown if x not in rechazados and x not in por_medir)
        if a_proposito:
            print("\nSin valor A PROPOSITO, con su registro REJECT (leerlos falla):")
            for nombre in a_proposito:
                print(f"  {nombre}")
        if sin_medir:
            print("\nSin valor a la espera de una MEDICION (no se le pregunta al trader):")
            for nombre in sin_medir:
                print(f"  {nombre}")
        if sin_justificar:
            print("\nSin valor y SIN registro que lo justifique (falta preguntarlo):")
            for nombre in sin_justificar:
                print(f"  {nombre}")
    return 0


def spec_check(repo: Path) -> int:
    """Solo la capa semantica de la spec, y sale con 1 si algo no cuadra (F12).

    `knowledge validate` la corre tambien, pero entre otras nueve capas y DESPUES de ellas: si el
    corpus o la evidencia fallan, devuelve antes de llegar aqui y quien esta escribiendo reglas no
    ve sus fallos. Esto es la misma puerta (`problemas_de_spec`), sin lo demas delante.
    """
    from botsito.config.registro import RegistroError, cargar_registro
    from botsito.evidence.modelo import EvidenciaError, cargar_evidencia
    from botsito.feedback.modelo import FeedbackError, cargar_feedback
    from botsito.validation.knowledge import problemas_de_spec

    try:
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        items = cargar_evidencia(repo / "knowledge" / "evidence")
        registros_fb = cargar_feedback(repo / "knowledge" / "feedback")
    except (RegistroError, EvidenciaError, FeedbackError) as exc:
        print(f"ERROR: {exc}")
        return 1
    problemas, resumen = problemas_de_spec(repo, registro, items, registros_fb)
    for f in problemas:
        print(f"ERROR: spec: {f}")
    if problemas:
        print(f"{len(problemas)} problemas; la spec no es coherente consigo misma")
        return 1
    print(f"OK: {resumen}" if resumen else "OK: no hay spec que comprobar")
    return 0


def spec_docs(repo: Path, escribir_docs: bool) -> int:
    """Genera `docs/spec/` desde `knowledge/spec/`, o comprueba que lo commiteado cuadra (F13)."""
    from botsito.cases.spec_docs import DIRECTORIO, comprobar
    from botsito.cases.spec_docs import escribir as escribir_docs_fn

    if escribir_docs:
        for ruta in escribir_docs_fn(repo):
            print(f"OK: {ruta.relative_to(repo).as_posix()}")
        return 0
    problemas = comprobar(repo)
    for p in problemas:
        print(f"ERROR: {p}")
    if problemas:
        return 1
    print(f"OK: {DIRECTORIO} coincide con knowledge/spec/")
    return 0


def spec_manifest(repo: Path, escribir: bool) -> int:
    """Comprueba el hash de la spec, o lo regenera con --escribir."""
    from botsito.spec.manifiesto import (
        FICHERO_MANIFIESTO,
        ManifiestoSpecError,
        hash_de,
    )
    from botsito.spec.manifiesto import (
        cargar_manifiesto as cargar_manifiesto_spec,
    )
    from botsito.spec.manifiesto import (
        comprobar as comprobar_manifiesto_spec,
    )

    ruta = repo / FICHERO_MANIFIESTO
    try:
        actual = hash_de(repo)
        if not escribir:
            problemas = comprobar_manifiesto_spec(repo, ruta)
            for p in problemas:
                print(f"ERROR: {p}", file=sys.stderr)
            if problemas:
                return 1
            print(f"OK: hash al dia ({actual[:12]}…)")
            return 0
        doc = cargar_manifiesto_spec(ruta)
    except (ManifiestoSpecError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if doc["hash"] == actual:
        print(f"OK: el hash ya estaba al dia ({actual[:12]}…)")
        return 0
    texto = ruta.read_text(encoding="utf-8")
    # Por la CLAVE, no por la primera aparicion del hash: si ese hash sale antes en un
    # comentario, se actualizaba el comentario y `hash:` se quedaba viejo, con un OK enganoso.
    nuevo_texto, sustituciones = re.subn(r"(?m)^hash: .*$", f"hash: {actual}", texto, count=1)
    if sustituciones != 1:
        print("ERROR: no se encontro la clave 'hash:' en el manifiesto", file=sys.stderr)
        return 1
    from datetime import UTC, datetime

    # `generado_el` acompana al hash o miente: se validaba su formato y no lo actualizaba
    # nadie, asi que a partir de la segunda regeneracion databa una version anterior de la
    # spec. Si falta la clave no se inventa el fichero: se dice y se sale.
    sello = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    nuevo_texto, sellos = re.subn(
        r"(?m)^generado_el: .*$", f'generado_el: "{sello}"', nuevo_texto, count=1
    )
    if sellos != 1:
        print("ERROR: no se encontro la clave 'generado_el:' en el manifiesto", file=sys.stderr)
        return 1
    ruta.write_text(nuevo_texto, encoding="utf-8", newline="\n")
    print(f"OK: hash actualizado a {actual[:12]}…")
    print("Recuerda subir spec_version si la spec cambio de verdad")
    return 0


def feedback_apply(repo: Path, sesion: str, solo_check: bool) -> int:
    """Lleva al registro los valores que el trader dio en una sesion (F11).

    Con `--check` no escribe: lista lo que haria. Sin el, reescribe `parametros.yaml`
    preservando comentarios y deja cada valor con la fuente `feedback` que lo respalda.
    """
    import yaml

    from botsito.config.registro import RegistroError, cargar_registro
    from botsito.feedback.aplicar import AplicarError, cambios_de_sesion, escribir_cambios
    from botsito.feedback.modelo import FeedbackError, cargar_feedback

    ruta = repo / "knowledge" / "spec" / "parametros.yaml"
    try:
        registro = cargar_registro(ruta)
        feedback = cargar_feedback(repo / "knowledge" / "feedback")
        crudo = yaml.safe_load(ruta.read_text(encoding="utf-8"))
        husos = {
            str(p["nombre"]): str(p["huso"])
            for p in crudo.get("parametros", [])
            if isinstance(p, dict) and p.get("huso")
        }
        cambios = cambios_de_sesion(registro, feedback, sesion, husos)
    except (RegistroError, FeedbackError, AplicarError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if not cambios:
        # Un typo en --sesion no puede parecer un exito: antes decia AVISO y salia con 0, asi que
        # `apply --sesion 2026-09-09-sesion-99` "funcionaba".
        sesiones = sorted({r.sesion for r in feedback})
        if sesion not in sesiones:
            print(
                f"ERROR: no hay ningun registro de la sesion {sesion} (las que hay: "
                f"{', '.join(sesiones) or 'ninguna'})",
                file=sys.stderr,
            )
            return 1
        print(f"AVISO: la sesion {sesion} no propone ningun valor de parametro")
        return 0

    nuevos = [c for c in cambios if not c.es_no_op]
    for c in sorted(cambios, key=lambda c: c.parametro):
        marca = "=" if c.es_no_op else ("+" if c.estado_anterior.value == "UNKNOWN" else "~")
        canon = " (canonico)" if c.canonico else ""
        print(f"  {marca} {c.parametro:28} {c.valor_escrito!r}{canon}  <- {c.registro_id}")
    print(
        f"{len(cambios)} parametros; {len(nuevos)} cambian, {len(cambios) - len(nuevos)} ya estaban"
    )
    if solo_check:
        print("--check: no se ha escrito nada")
        return 0
    # Solo los que cambian de verdad. Pasando `cambios` entero, un parametro corregido
    # reescribia el `valor:` de los otros veintinueve -el serializador elige otras comillas-
    # y producia un diff de 42 lineas para un cambio de una, que es justo el diff ilegible
    # que `escribir_cambios` existe para evitar.
    texto = escribir_cambios(ruta, nuevos)
    tmp = ruta.with_suffix(".yaml.tmp")
    tmp.write_text(texto, encoding="utf-8", newline="\n")
    try:
        cargar_registro(tmp)  # no se pisa el fichero bueno si el resultado no carga
    except RegistroError as exc:
        tmp.unlink(missing_ok=True)
        print(f"ERROR: el resultado no seria valido: {exc}", file=sys.stderr)
        return 1
    tmp.replace(ruta)
    print(f"OK: {ruta} escrito")
    print("Trailer para el commit:")
    print("Fuente: " + ", ".join(sorted({c.registro_id for c in cambios})))
    return 0


def evidence_new(repo: Path, args: argparse.Namespace) -> int:
    """Crea un item de evidencia con su id calculado (nunca sobreescribe).

    Antes de escribir se comprueba contra el manifiesto y el contexto (duracion, referencias de
    fotogramas, transcripcion activa, cita localizada en la cruda): un item es inmutable, asi que
    un error no se corrige, se evita.
    """
    from botsito.evidence.modelo import EvidenciaError, escribir_item

    if not (repo / "knowledge").is_dir():
        print("ERROR: falta knowledge/ (¿--repo apunta a la raiz del proyecto?)")
        return 2
    try:
        entorno = _EntornoEvidencia(repo)
    except _errores_evidencia() as exc:
        print(f"ERROR: {exc}")
        return 1
    if args.video not in entorno.videos:
        print(f"ERROR: video {args.video!r} no esta en fuentes.yaml ({sorted(entorno.videos)})")
        return 1
    transcripcion = args.transcripcion
    if transcripcion is None and args.modalidad in ("audio", "ambas"):
        transcripcion = entorno.contexto.activas.get(args.video)
        if transcripcion is None:
            print(f"ERROR: {args.video} no tiene transcripcion activa; indica --transcripcion")
            return 1
    campos = {
        "video_id": args.video,
        "t0": args.t0,
        "t1": args.t1,
        "modalidad": args.modalidad,
        "tipo": args.tipo,
        "cita_literal": args.cita,
        "afirmacion": args.afirmacion,
        "tema": args.tema,
        "valor": args.valor,
        "confianza": args.confianza,
        "extractor": args.extractor,
        "revisado_por": args.revisado_por,
        "provenance": args.provenance,
        "fotogramas": args.fotograma or [],
        "supersede": args.supersede,
        "notas": args.notas,
        "transcripcion": transcripcion,
    }
    try:
        ruta = escribir_item(entorno.directorio, campos, entorno.comprobar)
    except EvidenciaError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"OK: {ruta.relative_to(repo).as_posix()}")
    print("Regenera las contradicciones: botsito evidence contradictions")
    return 0


def _ahora() -> str:
    from datetime import UTC, datetime

    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _prompt_canonico(repo: Path) -> str:
    from botsito.evidence.propuestas import DIRECTORIO_PROPUESTAS, FICHERO_PROMPT

    ruta = repo / DIRECTORIO_PROPUESTAS / FICHERO_PROMPT
    return ruta.read_text(encoding="utf-8").replace("\r\n", "\n")


def evidence_propose(repo: Path, args: argparse.Namespace) -> int:
    """Esqueleto de una propuesta (`--video --t0 --t1`) o comprobacion de una rellena
    (`--check <fichero>`). Nunca escribe en knowledge/evidence/."""
    from botsito.corpus.transcripcion import TranscripcionError, parse_ms
    from botsito.evidence.propuestas import (
        DIRECTORIO_PROPUESTAS,
        PropuestaError,
        cargar_propuesta,
        cargar_propuestas,
        comprobar,
        escribir_propuesta,
        esqueleto,
        sellar,
    )
    from botsito.evidence.verificacion import t_ms_de_referencia, video_de_referencia

    try:
        entorno = _EntornoEvidencia(repo)
    except _errores_evidencia() as exc:
        print(f"ERROR: {exc}")
        return 1
    if args.check:
        ruta = Path(args.check)
        try:
            doc = cargar_propuesta(ruta)
            otras = cargar_propuestas(repo / DIRECTORIO_PROPUESTAS)
            r = comprobar(doc, entorno.contexto, entorno.temas, entorno.existentes, otras)
        except (PropuestaError, OSError) as exc:
            print(f"ERROR: {exc}")
            return 1
        for a in r.avisos:
            print(f"AVISO: {a}")
        for p in r.problemas:
            print(f"ERROR: {p}")
        for n, loc in sorted(r.localizaciones.items()):
            print(
                f"  item {n}: localizado en {_fmt_ms(loc.t0_ms)}-{_fmt_ms(loc.t1_ms)} "
                f"(segmentos {list(loc.segmentos)})"
            )
        if r.problemas:
            return 1
        sellar(doc, _ahora())
        escribir_propuesta(ruta, doc)
        print(f"OK: {len(doc['items'])} items, {len(doc['no_consta'])} no_consta; salida sellada")
        return 0
    if not (args.video and args.t0 and args.t1):
        print("ERROR: indica --video, --t0 y --t1 (o --check <fichero>)")
        return 2
    if args.video not in entorno.videos:
        print(f"ERROR: video {args.video!r} no esta en fuentes.yaml")
        return 1
    tid = entorno.contexto.activas.get(args.video)
    if tid is None:
        print(f"ERROR: {args.video} no tiene transcripcion activa")
        return 1
    segmentos = entorno.contexto.crudas(tid) if entorno.contexto.crudas else None
    if segmentos is None:
        print(f"ERROR: la cruda de {tid} no esta en data/")
        return 1
    try:
        t0, t1 = parse_ms(args.t0), parse_ms(args.t1)
    except TranscripcionError as exc:
        print(f"ERROR: {exc}")
        return 1
    # La propuesta copia los segmentos del tramo en un fichero del repositorio: van SIEMPRE
    # filtrados, sin opcion de crudo (`trabajo/cuarentena-por-defecto`).
    from botsito.corpus.cuarentena import TramosNoCitablesError, filtro_de, resumen

    try:
        filtro = filtro_de(repo, args.video, _meses_libres(repo))
    except TramosNoCitablesError as exc:
        print(f"ERROR: {exc}")
        return 1
    # El filtro va sobre la cruda ENTERA y despues se recorta: la regla (c) arrastra al vecino de
    # un segmento que dispara, y ese vecino puede caer en el borde del intervalo con el que lo
    # dispara fuera (revisor de esta rama, B1). Asi oculta lo mismo que `cargar_cruda`.
    tramo = [s for s in filtro.aplicar(segmentos) if s.t1_ms > t0 and s.t0_ms < t1]
    # Referencias del tramo, compactas: la cobertura es 1 fps (ADR-0008), asi que se anota el
    # manifiesto y el recuento por segundo, y solo los instantes con fraccion (obligatorios).
    en_tramo = [
        ref
        for ref in (entorno.contexto.referencias or set())
        if video_de_referencia(ref) == args.video and t0 <= t_ms_de_referencia(ref) <= t1
    ]
    por_manifiesto: dict[str, list[int]] = {}
    for ref in en_tramo:
        por_manifiesto.setdefault(ref.rsplit("/", 1)[0], []).append(t_ms_de_referencia(ref))
    referencias: list[str] = []
    for fid, instantes in sorted(por_manifiesto.items()):
        regulares = sorted(t for t in instantes if t % 1000 == 0)
        extras = sorted(t for t in instantes if t % 1000 != 0)
        if regulares:
            referencias.append(
                f"{fid}/<t_ms>: {len(regulares)} fotogramas regulares, uno por segundo, "
                f"de {regulares[0]} a {regulares[-1]} ms"
            )
        referencias += [f"{fid}/{t} (obligatorio)" for t in extras]
    try:
        doc = esqueleto(
            args.video,
            tid,
            args.t0,
            args.t1,
            tramo,
            referencias,
            _prompt_canonico(repo),
            args.modelo,
            args.proponente,
            args.tema_buscado or [],
            _ahora(),
        )
    except (PropuestaError, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1
    salida = (
        Path(args.salida)
        if args.salida
        else repo / DIRECTORIO_PROPUESTAS / (doc["propuesta_id"] + ".yaml")
    )
    if salida.exists():
        print(f"ERROR: ya existe {salida}")
        return 1
    escribir_propuesta(salida, doc)
    print(f"OK: {salida.relative_to(repo).as_posix() if salida.is_relative_to(repo) else salida}")
    print(f"  {len(tramo)} segmentos de {tid}, {len(referencias)} referencias de fotogramas")
    if aviso := resumen(o for o in filtro.ocultos.values() if o.t1_ms > t0 and o.t0_ms < t1):
        print(aviso)
    return 0


def _fmt_ms(ms: int) -> str:
    from botsito.evidence.verificacion import formato_ms

    return formato_ms(ms)


def evidence_accept(repo: Path, args: argparse.Namespace) -> int:
    """Acepta un item propuesto: crea la evidencia (con todas las comprobaciones de `new`) y
    anota la decision en la propuesta."""
    from botsito.evidence.modelo import escribir_item
    from botsito.evidence.propuestas import (
        DIRECTORIO_PROPUESTAS,
        anotar_decision,
        campos_de_item,
        cargar_propuesta,
        cargar_propuestas,
        comprobar,
        comprobar_sello,
        escribir_propuesta,
    )

    errores: tuple[type[Exception], ...] = (*_errores_evidencia(), OSError)
    try:
        entorno = _EntornoEvidencia(repo)
        ruta = Path(args.propuesta)
        doc = cargar_propuesta(ruta)
        sello = comprobar_sello(doc)
        if sello:
            print(f"ERROR: {sello}")
            return 1
        otras = cargar_propuestas(repo / DIRECTORIO_PROPUESTAS)
        r = comprobar(doc, entorno.contexto, entorno.temas, entorno.existentes, otras)
        patron = re.compile(rf"\bitem {args.item}\b")
        mios = [p for p in r.problemas if patron.search(p)]
        globales = [p for p in r.problemas if not p.startswith("item ")]
        if mios or globales:
            for p in mios + globales:
                print(f"ERROR: {p}")
            return 1
        campos = campos_de_item(doc, args.item, args.revisado_por, args.metodo)
        if args.notas:
            previas = str(campos.get("notas") or "").strip()
            campos["notas"] = f"{previas} {args.notas}".strip()
        ruta_item = escribir_item(entorno.directorio, campos, entorno.comprobar)
        from botsito.evidence.modelo import cargar_item

        item = cargar_item(ruta_item)
        anotar_decision(
            doc, args.item, "aceptado", args.revisado_por, _ahora(), args.metodo, None, item.id
        )
        try:
            escribir_propuesta(ruta, doc)
        except OSError:
            # Sin decision anotada el item recien creado quedaria huerfano: se retira.
            ruta_item.unlink(missing_ok=True)
            raise
    except errores as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"OK: {ruta_item.relative_to(repo).as_posix()} (item {args.item} aceptado)")
    return 0


def evidence_reject(repo: Path, args: argparse.Namespace) -> int:
    from botsito.evidence.propuestas import (
        PropuestaError,
        anotar_decision,
        cargar_propuesta,
        comprobar_sello,
        escribir_propuesta,
    )

    try:
        ruta = Path(args.propuesta)
        doc = cargar_propuesta(ruta)
        sello = comprobar_sello(doc)
        if sello:
            print(f"ERROR: {sello}")
            return 1
        it = next((i for i in doc["items"] if i["n"] == args.item), None)
        if it is None:
            print(f"ERROR: la propuesta no tiene el item {args.item}")
            return 1
        if it.get("decision", "pendiente") != "pendiente":
            print(f"ERROR: el item {args.item} ya esta {it['decision']}")
            return 1
        anotar_decision(doc, args.item, "rechazado", args.decidido_por, _ahora(), None, args.motivo)
        escribir_propuesta(ruta, doc)
    except (PropuestaError, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"OK: item {args.item} rechazado")
    return 0


def evidence_list(repo: Path, args: argparse.Namespace) -> int:
    from botsito.evidence.modelo import EvidenciaError, cargar_evidencia

    try:
        items = cargar_evidencia(repo / "knowledge" / "evidence")
    except EvidenciaError as exc:
        print(f"ERROR: {exc}")
        return 1
    filas = sorted(items, key=lambda i: (i.video_id, i.t0_s, i.id))
    if args.video:
        filas = [i for i in filas if i.video_id == args.video]
    if args.tema:
        filas = [i for i in filas if i.tema == args.tema or i.tema.startswith(args.tema + ".")]
    for i in filas:
        print(f"{i.id}  {i.video_id}  {i.t0}-{i.t1}  {i.modalidad:8s}  {i.tipo:14s}  {i.tema}")
    print(f"{len(filas)} items")
    return 0


def _dias_ocultos(repo: Path) -> frozenset[tuple[int, int]]:
    """Los (mes, dia) de `casos_ocultos`: la evidencia que trae uno no se ensena en `kb` (sexta
    orden del consultor, 2026-10-01). Solo los cruza el indice; nunca se imprimen."""
    from botsito.cases.holdout import casos_ocultos
    from botsito.corpus.cuarentena import dias_de_casos

    return dias_de_casos(casos_ocultos(repo))


def _meses_libres(repo: Path) -> frozenset[int] | None:
    """Los meses DEMOSTRADOS libres para la regla del mes de la cuarentena (rama
    `trabajo/cuarentena-por-condicion`): sin dias en `casos_ocultos` ni en `casos_reservados`, y
    fuera de `meses_reservados.yaml`. None si no se puede demostrar, y entonces se tapan los doce.
    Nunca se imprimen."""
    from botsito.cases.holdout import meses_libres

    return meses_libres(repo)


def _kb_indice(repo: Path, crudo: bool = False) -> Any:
    from botsito.retrieval.indice import construir_indice

    dias = frozenset() if crudo else _dias_ocultos(repo)
    libres = None if crudo else _meses_libres(repo)
    return construir_indice(repo, _carpeta_datos(repo), crudo=crudo, dias=dias, libres=libres)


def _kb_errores() -> tuple[type[Exception], ...]:
    from botsito.corpus.inventario import InventarioError
    from botsito.corpus.manifiestos_fotogramas import ManifiestoFotogramasError
    from botsito.corpus.manifiestos_transcripcion import ManifiestoTranscripcionError
    from botsito.corpus.transcripcion import TranscripcionError
    from botsito.evidence.modelo import EvidenciaError
    from botsito.retrieval.indice import RetrievalError

    return (
        RetrievalError,
        InventarioError,
        ManifiestoFotogramasError,
        ManifiestoTranscripcionError,
        TranscripcionError,
        EvidenciaError,
        OSError,
    )


def _kb_imprimir(respuesta: Any, como_json: bool, contexto: bool) -> int:
    from botsito.corpus.cuarentena import resumen
    from botsito.retrieval.salida import json_, tabla

    for a in respuesta.avisos:
        print(f"AVISO: {a}", file=sys.stderr)
    sys.stdout.write(
        json_(respuesta.resultados) if como_json else tabla(respuesta.resultados, contexto)
    )
    # Lo oculto, al final; con --json va a stderr para no romper el JSON.
    if aviso := resumen(respuesta.ocultos):
        print(aviso, file=sys.stderr if como_json else sys.stdout)
    return 0


def kb_find(repo: Path, args: argparse.Namespace) -> int:
    """Busqueda lexica por texto sobre evidencia y crudas activas (F08, ADR-0010)."""
    from botsito.corpus.transcripcion import parse_ms
    from botsito.retrieval.consultas import Opciones, buscar

    try:
        opciones = Opciones(
            video=args.video,
            tema=args.tema,
            desde_ms=parse_ms(args.desde) if args.desde else None,
            hasta_ms=parse_ms(args.hasta) if args.hasta else None,
            solo=args.solo,
            frase=args.frase,
            prefijo=args.prefijo,
            top=args.top,
        )
        respuesta = buscar(_kb_indice(repo, args.crudo), args.texto, opciones, crudo=args.crudo)
    except _kb_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return _kb_imprimir(respuesta, args.json, args.contexto)


def kb_at(repo: Path, args: argparse.Namespace) -> int:
    """Todo lo que ocurre en un instante: evidencia, cruda, fotograma y contradicciones."""
    from botsito.corpus.transcripcion import parse_ms
    from botsito.retrieval.consultas import en_instante

    errores: tuple[type[Exception], ...] = (*_kb_errores(), ValueError)
    try:
        if not math.isfinite(args.margen_s):
            raise ValueError("el margen debe ser un numero finito")
        respuesta = en_instante(
            _kb_indice(repo, args.crudo),
            args.video,
            parse_ms(args.t),
            round(args.margen_s * 1000),
            crudo=args.crudo,
        )
    except errores as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return _kb_imprimir(respuesta, args.json, args.contexto)


def _kit_errores() -> tuple[type[Exception], ...]:
    from botsito.cases.biblioteca import BibliotecaError
    from botsito.cases.fidelidad import FidelidadError
    from botsito.cases.holdout import RepartoIlegibleError
    from botsito.cases.ingesta import IngestaError
    from botsito.cases.paquete import KitError
    from botsito.config.ajustes import AjustesError
    from botsito.config.registro import RegistroError
    from botsito.corpus.inventario import InventarioError
    from botsito.data.dataset import DatasetError
    from botsito.domain.velas import VelaInvalidaError
    from botsito.evidence.modelo import EvidenciaError
    from botsito.feedback.modelo import FeedbackError
    from botsito.retrieval.indice import RetrievalError

    return (
        KitError,
        FidelidadError,
        BibliotecaError,
        IngestaError,
        RepartoIlegibleError,
        AjustesError,
        RegistroError,
        InventarioError,
        DatasetError,
        VelaInvalidaError,
        EvidenciaError,
        FeedbackError,
        RetrievalError,
        OSError,
    )


def kit_build(repo: Path, args: argparse.Namespace) -> int:
    """Genera el paquete de una sesion (F10, ADR-0011). Exige los datos en data/."""
    from botsito.cases.paquete import construir, escribir, lectura_de_velas

    try:
        paquete = construir(repo, _carpeta_datos(repo), args.sesion, args.seed)
        carpeta = escribir(repo, paquete)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    # Construir ya leyo las velas: que dias eran reservados solo se sabe despues (ADR-0033).
    for linea in lectura_de_velas(repo, _carpeta_datos(repo), paquete.asignacion):
        print(linea)
    dev = sum(1 for v in paquete.asignacion.values() if v == "dev")
    print(
        f"OK: {carpeta.relative_to(repo).as_posix()}: {len(paquete.preguntas)} preguntas, "
        f"{len(paquete.casos)} casos ({dev} dev) de un universo de {paquete.universo} "
        f"(+ {len(paquete.excluidos)} dias excluidos), seed {paquete.seed}"
    )
    return 0


def kit_check(repo: Path, args: argparse.Namespace) -> int:
    from botsito.cases.paquete import comprobar, esquema_paquete, lectura_de_velas
    from botsito.feedback.modelo import cargar_feedback

    try:
        # ANTES de comprobar, que es lo que lee las velas: la asignacion ya esta escrita y leerla
        # no lee ninguna vela (ADR-0033). Si algo falla despues, la lectura ya quedo declarada.
        _, ventanas, particiones = esquema_paquete(repo, args.sesion)
        # La lista CONGELADA del paquete, no el disco (ADR-0035): comprobar va a leer esos
        # datasets y no los que haya hoy, asi que es lo que hay que declarar.
        congelados = ventanas.get("datasets")
        for linea in lectura_de_velas(
            repo, _carpeta_datos(repo), particiones["asignacion"], congelados
        ):
            print(linea)
        # Si la sesion ya se celebro, su paquete es historico y no tiene que reproducirse: el
        # registro tiene ya las respuestas y el cuestionario de hoy preguntaria otra cosa.
        directorio = repo / "knowledge" / "feedback"
        celebrada = any(
            r.sesion == args.sesion
            for r in (cargar_feedback(directorio) if directorio.is_dir() else [])
        )
        problemas, avisos = comprobar(repo, _carpeta_datos(repo), args.sesion, celebrada)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for a in avisos:
        print(f"AVISO: {a}", file=sys.stderr)
    for p in problemas:
        print(f"ERROR: {p}", file=sys.stderr)
    if problemas:
        return 1
    if avisos:
        print(f"OK: {args.sesion} sin diferencias que no explique la sesion celebrada")
    else:
        print(f"OK: {args.sesion} se recompone igual desde el repo y data/")
    return 0


def kit_anclar(repo: Path, args: argparse.Namespace) -> int:
    """Declara el ancla de un paquete (ADR-0035, enmienda del 2026-09-21).

    Anclar un paquete nuevo es rutina y va en el commit que lo mete. RE-anclar uno que cambio es
    otra cosa: exige `--reanclar`, para que no se cuele como efecto colateral.
    """
    from botsito.cases.paquete import anclas_del_arbol, cargar_anclas, escribir_anclas

    try:
        anclas = cargar_anclas(repo)
        nuevas = anclas_del_arbol(repo, args.sesion)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    viejas = anclas.get(args.sesion)
    if viejas == nuevas:
        print(f"OK: {args.sesion} ya esta anclada con estos blobs; no se toca nada.")
        return 0
    if viejas is not None and not args.reanclar:
        cambian = sorted(n for n, s in nuevas.items() if viejas.get(n) != s)
        print(
            f"ERROR: {args.sesion} ya tiene ancla y cambia en {', '.join(cambian)}. Re-anclar es "
            f"un acto explicito: si el cambio del paquete es legitimo, repite con --reanclar y "
            f"que se vea en el diff.",
            file=sys.stderr,
        )
        return 1
    anclas[args.sesion] = nuevas
    ruta = escribir_anclas(repo, anclas)
    que = "re-anclada" if viejas is not None else "anclada"
    detalle = ", ".join(f"{n} {s[:12]}…" for n, s in sorted(nuevas.items()))
    print(f"OK: {args.sesion} {que} en {ruta.relative_to(repo).as_posix()}: {detalle}")
    return 0


def fidelidad_build(repo: Path, args: argparse.Namespace) -> int:
    """Construye un artefacto de fidelidad (ADR-0036). Exige los datos en data/."""
    from botsito.cases.fidelidad import construir, escribir, lectura

    try:
        artefacto = construir(repo, _carpeta_datos(repo), args.artefacto, args.seed)
        carpeta = escribir(repo, artefacto)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for linea in lectura(repo, _carpeta_datos(repo), artefacto.asignacion):
        print(linea)
    print(
        f"OK: {carpeta.relative_to(repo).as_posix()}: {len(artefacto.casos)} casos de un universo "
        f"de {artefacto.universo} (+ {len(artefacto.excluidos)} dias excluidos), seed "
        f"{artefacto.seed}. ANCLALO en este mismo commit: "
        f"`botsito fidelidad anclar --artefacto {artefacto.id}`"
    )
    return 0


def fidelidad_check(repo: Path, args: argparse.Namespace) -> int:
    from botsito.cases.fidelidad import comprobar, esquema_artefacto, lectura

    try:
        ventanas, particiones = esquema_artefacto(repo, args.artefacto)
        for linea in lectura(
            repo, _carpeta_datos(repo), particiones["asignacion"], ventanas.get("datasets")
        ):
            print(linea)
        problemas, avisos = comprobar(repo, _carpeta_datos(repo), args.artefacto)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for a in avisos:
        print(f"AVISO: {a}", file=sys.stderr)
    for p in problemas:
        print(f"ERROR: {p}", file=sys.stderr)
    if problemas:
        return 1
    print(f"OK: {args.artefacto} se recompone igual desde el repo y data/")
    return 0


def fidelidad_anclar(repo: Path, args: argparse.Namespace) -> int:
    """El ancla de un artefacto. Va en el MISMO commit que lo crea."""
    from botsito.cases.fidelidad import ARTEFACTO, DIRECTORIO_FIDELIDAD
    from botsito.cases.paquete import anclas_del_arbol, cargar_anclas, escribir_anclas

    try:
        anclas = cargar_anclas(repo, DIRECTORIO_FIDELIDAD, ARTEFACTO)
        nuevas = anclas_del_arbol(repo, args.artefacto, DIRECTORIO_FIDELIDAD)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    viejas = anclas.get(args.artefacto)
    if viejas == nuevas:
        print(f"OK: {args.artefacto} ya esta anclado con estos blobs; no se toca nada.")
        return 0
    if viejas is not None and not args.reanclar:
        cambian = sorted(n for n, s in nuevas.items() if viejas.get(n) != s)
        print(
            f"ERROR: {args.artefacto} ya tiene ancla y cambia en {', '.join(cambian)}. Re-anclar "
            f"es un acto explicito: si el cambio es legitimo, repite con --reanclar y que se vea "
            f"en el diff.",
            file=sys.stderr,
        )
        return 1
    anclas[args.artefacto] = nuevas
    ruta = escribir_anclas(repo, anclas, DIRECTORIO_FIDELIDAD)
    que = "re-anclado" if viejas is not None else "anclado"
    detalle = ", ".join(f"{n} {s[:12]}…" for n, s in sorted(nuevas.items()))
    print(f"OK: {args.artefacto} {que} en {ruta.relative_to(repo).as_posix()}: {detalle}")
    return 0


DIRECTORIO_DEV_TXT = "knowledge/cases/dev"


def casos_ingerir(repo: Path, args: argparse.Namespace) -> int:
    """Ingiere el detalle por operacion de los dias INGERIBLES (F14a, ADR-0037).

    No hay `--dias`: el conjunto se deriva de los repartos commiteados DEL KIT y DEL REPARTO
    DEV-VISTO (ADR-0042; `cases.ingesta.dias_ingeribles`) menos los ocultos, y de ahi SOLO los del
    mes que el libro declara ser por su sha (2026-09-22). Un humano no puede ampliarlo.

    Con `--artefacto <id>` (ADR-0046 §7) el conjunto son los `fidelidad-dev` de ese artefacto
    -sorteado, anclado y commiteado- menos los ocultos, con el config del camino de fidelidad.
    """
    from botsito.cases import fidelidad
    from botsito.cases.biblioteca import como_documento, escribir
    from botsito.cases.ingesta import (
        Ingeribles,
        IngestaError,
        aviso_de_meses_sin_libro,
        aviso_de_otro_camino,
        dias_de_fidelidad,
        dias_del_material,
        dias_ingeribles,
        ingerir,
        meses_sin_libro,
    )
    from botsito.cases.paquete import cargar_config
    from botsito.cases.relojes import RelojError, reloj_de_las_sesiones
    from botsito.comun.documentos import sha256_hex
    from botsito.config.registro import cargar_registro

    material = Path(args.material)
    artefacto: str | None = getattr(args, "artefacto", None)
    errores: tuple[type[Exception], ...] = (OSError, *_kit_errores())
    ingeribles = Ingeribles({}, {})
    try:
        sha = sha256_hex(material.read_bytes())
        if artefacto is None:
            config = cargar_config(repo / "knowledge" / "cases" / "kit" / "config.yaml")
        else:
            config = fidelidad.cargar_config(repo)
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        huso = registro.texto("huso_operativa")
        sesiones = [(s.nombre, s.desde, s.hasta) for s in config.sesiones]
        # La SESION de cada operacion, por la puerta del reloj de las sesiones (ADR-0069); el
        # DIA de cada fila sigue en `huso_operativa` (`trabajo/cases-rejilla`).
        try:
            reloj = reloj_de_las_sesiones(registro)
        except (RelojError, LookupError, TypeError) as exc:
            raise IngestaError(f"el reloj de las sesiones: {exc}") from exc
        if artefacto is None:
            ingeribles = dias_ingeribles(repo, config.cobertura)
            if ingeribles.de_otro_camino:
                # ANTES de cualquier error: que no entran se dice aunque el comando falle despues.
                print(aviso_de_otro_camino(ingeribles.de_otro_camino), file=sys.stderr)
            sin_libro = meses_sin_libro(config.cobertura, config.materiales)
            if sin_libro:
                print(aviso_de_meses_sin_libro(sin_libro), file=sys.stderr)
            pedidos = dias_del_material(repo, ingeribles.dias, config.materiales, sha)
        else:
            pedidos = dias_del_material(
                repo,
                dias_de_fidelidad(repo, artefacto),
                config.materiales,
                sha,
                camino=f"de fidelidad ({artefacto})",
            )
        resultado = ingerir(repo, material, huso, sesiones, dias=list(pedidos), reloj=reloj)
    except errores as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    fuente = {
        "tipo": "backtest_xlsx",
        "fichero": material.as_posix(),
        "sha256": sha,
        "ingerido_el": args.fecha,
    }
    docs = [
        como_documento(pedidos[dia], dia, config.simbolo, ops, fuente)
        for dia, ops in sorted(resultado.casos.items())
        if ops
    ]
    escritos = escribir(repo, docs)
    # RECUENTO y no fechas, como las lineas `LECTURA:` de ADR-0033: esta salida puede acabar
    # delante de cualquiera, y el conjunto de dias del libro no sale de aqui.
    print(
        f"INGESTA: {len(escritos)} casos escritos de {len(pedidos)} dias ingeribles; "
        f"{resultado.filas_leidas} filas leidas; 0 pestanas de agregado abiertas"
    )
    # LA PUERTA GRITA, por MES y nunca por dia. Si esto se cayera en silencio seria el mismo
    # defecto que a la sesion 1 le costo dos dias, un escalon mas arriba.
    for mes, (cuantos, motivo) in sorted(ingeribles.negados.items()):
        print(
            f"INGESTA: {cuantos} dias de {mes} NO son ingeribles: {motivo}. No se han leido ni "
            f"escrito, y no se nombran uno a uno: un dia laborable que no aparece es su etiqueta",
            file=sys.stderr,
        )
    if resultado.sin_stop:
        print(
            f"INGESTA: {resultado.sin_stop} filas SIN `initialSL` no produjeron caso: una fila sin "
            f"stop no es una decision completa. Se cuentan aqui para que no desaparezcan en "
            f"silencio",
            file=sys.stderr,
        )
    if resultado.sin_operaciones:
        # DESPUES de la puerta y de la regla por mes, este cero significa UNA sola cosa.
        print(
            f"INGESTA: {resultado.sin_operaciones} dias ingeribles sin ninguna operacion en el "
            f"material: lo cubre y no hay ninguna fila. NO producen caso. Leer esa ausencia como "
            f"`no_trade` seria una inferencia NUESTRA sobre lo que hizo el trader, y ADR-0016 "
            f"exige que una decision asi declare el ADR que la toma; hoy no hay ninguno",
            file=sys.stderr,
        )
    print(f"OK: {DIRECTORIO_DEV_TXT}/ con {len(escritos)} casos. Commitealos con `Fuente:`")
    return 0


def casos_visto(repo: Path, args: argparse.Namespace) -> int:
    """Construye y ANCLA el reparto dev-visto de un mes (ADR-0042). No sobreescribe.

    Solo si el mes cumple las condiciones: visto, con su libro leido entero y declarado, y con su
    tramo en `cobertura_material`. Imprime un RECUENTO de dias, nunca las fechas.
    """
    from botsito.cases import visto as camino_visto

    errores: tuple[type[Exception], ...] = (camino_visto.VistoError, *_kit_errores())
    try:
        texto = camino_visto.construir(repo, args.mes)
        ruta = camino_visto.escribir(repo, args.mes, texto)
        n = len(camino_visto.asignacion(repo, args.mes))
    except errores as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(
        f"OK: {ruta.relative_to(repo).as_posix()}: {n} dias laborables, todos `dev`, sin sorteo; "
        f"anclado en {camino_visto.DIRECTORIO_VISTO}/{camino_visto.FICHERO_ANCLAS}"
    )
    return 0


def casos_check(repo: Path, args: argparse.Namespace) -> int:
    from botsito.cases.biblioteca import problemas_de_biblioteca

    try:
        problemas = problemas_de_biblioteca(repo)
    except _kit_errores() as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for p in problemas:
        print(f"ERROR: {p}", file=sys.stderr)
    if problemas:
        return 1
    print("OK: los casos de la biblioteca tienen la forma declarada y ninguno esta reservado")
    return 0


def kit_hoja(repo: Path, args: argparse.Namespace) -> int:
    """Compone la hoja de respuestas de la sesion en Word (F10; entra en el CLI en F13).

    Vivia en `scripts/hoja_sesion_docx.py`, fuera de `mypy --strict` y de los contratos de
    importacion: era el unico codigo que se ejecuta DELANTE DEL TRADER y el unico sin red.
    """
    from botsito.cases.hoja_docx import HojaError, componer, escribir_docx

    try:
        destino, xml = componer(repo, args.sesion, Path(args.salida) if args.salida else None)
        escribir_docx(destino, xml)
    except HojaError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"OK: {destino}")
    print(
        "Recuerda: si vuelves a ejecutar `kit build`, esta hoja se queda vieja. Regenerala "
        "siempre como ultimo paso antes de imprimir."
    )
    return 0


def kit_kappa(repo: Path, args: argparse.Namespace) -> int:
    from botsito.cases.holdout import HoldoutCerradoError
    from botsito.cases.paquete import kappa_entre_sesiones
    from botsito.feedback.modelo import cargar_feedback

    errores: tuple[type[Exception], ...] = (*_kit_errores(), HoldoutCerradoError)
    # Abrir exige decir que pregunta se gasta (ADR-0033, enmienda del 2026-09-21) y que UNICA
    # particion se abre (ADR-0096 §4): sin cualquiera de los dos, salida 1 antes de cargar nada.
    if args.incluir_holdout and not (args.pregunta and args.particion):
        faltan = " y ".join(
            opcion
            for opcion, valor in (("--pregunta", args.pregunta), ("--particion", args.particion))
            if not valor
        )
        print(
            "ERROR: --incluir-holdout abre material reservado: exige --pregunta con el id de "
            "la pregunta pre-registrada que se esta gastando (ADR-0033, enmienda) y --particion "
            f"con la UNICA particion reservada que se abre (ADR-0096 §4); falta {faltan}",
            file=sys.stderr,
        )
        return 1
    try:
        registros = cargar_feedback(repo / "knowledge" / "feedback")
        r = kappa_entre_sesiones(
            repo,
            registros,
            args.sesion_a,
            args.sesion_b,
            incluir_holdout=args.incluir_holdout,
            pregunta=args.pregunta or "",
            particion=args.particion or "",
        )
    except errores as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for a in r.avisos:
        print(f"AVISO: {a}", file=sys.stderr)
    kappa = "indefinida" if r.kappa is None else f"{float(r.kappa):.3f}"
    print(f"unidades: {r.unidades}  po: {float(r.po):.3f}  pe: {float(r.pe):.3f}  kappa: {kappa}")
    # Sobre cuanto se calculo, junto al kappa y no solo en la cabecera: un kappa alto sobre pocos
    # casos no significa nada (decision del consultor, 2026-09-17).
    print(f"kappa {kappa} calculado sobre {r.unidades} unidades de {r.casos} casos")
    for x, fila in r.matriz.items():
        print(f"  {x:10s} " + " ".join(f"{fila[y]:4d}" for y in fila))
    for x, v in r.acuerdo_por_categoria.items():
        print(f"  acuerdo {x}: {float(v):.3f}")
    return 0


def evidence_contradictions(repo: Path) -> int:
    from botsito.evidence import contradicciones
    from botsito.evidence.modelo import EvidenciaError, cargar_evidencia

    directorio = repo / "knowledge" / "evidence"
    try:
        items = cargar_evidencia(directorio)
    except EvidenciaError as exc:
        print(f"ERROR: {exc}")
        return 1
    ruta = contradicciones.escribir(directorio, items)
    n = len(contradicciones.detectar(items))
    print(f"OK: {ruta.relative_to(repo).as_posix()} con {n} contradicciones abiertas")
    return 0


def _abiertas_ahora(repo: Path) -> set[str]:
    """Temas con una contradiccion ABIERTA hoy, derivados de los items vivos."""
    from botsito.evidence import contradicciones
    from botsito.evidence.modelo import cargar_evidencia

    items = cargar_evidencia(repo / "knowledge" / "evidence")
    return {str(c["tema"]) for c in contradicciones.detectar(list(items))}


def feedback_new(repo: Path, args: argparse.Namespace) -> int:
    """Crea un registro de feedback. Se valida contra el contexto (evidencia, registro,
    contradicciones, corpus) ANTES de escribir: un registro es inmutable."""
    from botsito.cases.ambiguedades import AmbiguedadError
    from botsito.config.registro import RegistroError
    from botsito.corpus.inventario import InventarioError
    from botsito.evidence.modelo import EvidenciaError
    from botsito.feedback.modelo import (
        CORTE_PROCEDENCIA,
        FeedbackError,
        FeedbackRecord,
        cargar_feedback,
        escribir_registro,
        validar_contra_contexto,
    )
    from botsito.validation.knowledge import contexto_feedback

    if not (repo / "knowledge").is_dir():
        print("ERROR: falta knowledge/ (¿--repo apunta a la raiz del proyecto?)")
        return 2
    directorio = repo / "knowledge" / "feedback"
    try:
        existentes = cargar_feedback(directorio)
        ids_ev, nombres, temas, rutas_corpus, duraciones = contexto_feedback(repo)
        from botsito.validation.knowledge import ids_ambiguedades

        ids_amb = ids_ambiguedades(repo)
    except (FeedbackError, EvidenciaError, RegistroError, InventarioError, AmbiguedadError) as exc:
        print(f"ERROR: contexto de knowledge/: {exc}")
        return 1

    def comprobar(r: FeedbackRecord) -> list[str]:
        todos = [*existentes, r]
        problemas = validar_contra_contexto(
            todos, ids_ev, nombres, temas, rutas_corpus, ids_amb, duraciones
        )
        propios = [p for p in problemas if p.startswith(r.id) or p.startswith("ciclo")]
        # Lo que la carga NO puede exigir y la creacion SI: resolver una contradiccion solo tiene
        # sentido mientras siga ABIERTA. Al cargar, ese mismo requisito impediria cerrarla nunca.
        if r.objetivo.tipo == "contradiccion" and r.objetivo.id not in _abiertas_ahora(repo):
            propios.append(
                f"{r.id}: {r.objetivo.id} no es una contradiccion ABIERTA; no hay nada que resolver"
            )
        return propios

    campos = {
        "sesion": args.sesion,
        "fecha": args.fecha,
        "medio": args.medio,
        "grabacion": args.grabacion,
        "t0": args.t0,
        "t1": args.t1,
        "objetivo": {"tipo": args.objetivo_tipo, "id": args.objetivo_id},
        "accion": args.accion,
        "respuesta_literal": args.respuesta,
        "valor_resultante": args.valor,
        "valor_canonico": getattr(args, "valor_canonico", None),
        "registrado_por": args.registrado_por,
        "recibido_el": getattr(args, "recibido_el", None),
        "procedencia": getattr(args, "procedencia", None),
        "supersede": args.supersede,
        "notas": args.notas,
    }
    try:
        ruta = escribir_registro(directorio, campos, comprobar)
    except FeedbackError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"OK: {ruta.relative_to(repo).as_posix()}")
    # Un registro de una sesion ANTERIOR al corte no esta obligado a declarar cuando llego, y eso
    # es correcto -no se puede inventar la fecha de llegada de 117 respuestas de hace dias-. Pero
    # si se esta escribiendo HOY, si se sabe, y omitirlo vuelve a meter el dato en la prosa: paso
    # con el cierre de A-14, escrito el 2026-09-12 y fechado el 9 (F13, auditoria de cierre).
    if not campos["recibido_el"] and args.fecha < CORTE_PROCEDENCIA:
        print(
            f"AVISO: sesion anterior al {CORTE_PROCEDENCIA}, asi que `--recibido-el` no es "
            f"obligatorio; pero si esta respuesta no llego el {args.fecha}, declaralo: es lo unico "
            f"que F26 puede citar para ordenar los valores frente al holdout (ADR-0023)",
            file=sys.stderr,
        )
    return 0


def feedback_trace(repo: Path, identificador: str) -> int:
    """Cadena de un objeto: el item de evidencia (si lo es) y los registros de feedback."""
    from botsito.evidence.modelo import EvidenciaError, cargar_evidencia
    from botsito.feedback.modelo import FeedbackError, cargar_feedback, trazar

    try:
        registros = cargar_feedback(repo / "knowledge" / "feedback")
        items = cargar_evidencia(repo / "knowledge" / "evidence")
    except (FeedbackError, EvidenciaError) as exc:
        print(f"ERROR: {exc}")
        return 1
    for it in items:
        if it.id == identificador:
            print(f"evidencia {it.id} [{it.video_id} {it.t0}-{it.t1}] {it.tema}: {it.cita_literal}")
    from botsito.cases.holdout import RepartoIlegibleError, casos_ocultos

    try:
        ocultar = set(casos_ocultos(repo))
    except RepartoIlegibleError as exc:
        # Ocultar de MENOS es imprimir el valor de una etiqueta reservada. Antes del 2026-09-21
        # esto salia con exit 0 y sin una palabra sobre el fichero ilegible.
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for linea in trazar(identificador, registros, ocultar=ocultar):
        print(linea)
    return 0


@dataclass(frozen=True, slots=True)
class ContextoPendiente:
    """Todo lo que hace falta para juzgar un registro, cargado una vez."""

    parametros: Mapping[str, Any]
    estados: Mapping[str, str] | None
    reglas: Mapping[str, Any]
    contradicciones_abiertas: frozenset[str]
    citados_por_vistos: str


# Los tres estados de `feedback pending`. SIN_MECANISMO no es un tercer color decorativo: es
# la unica forma de no mentir sobre lo que no se puede comprobar (auditoria de cierre de F13).
_PENDIENTE, _REFLEJADO, _SIN_MECANISMO = "pendiente", "reflejado", "sin mecanismo"
# Un CONFIRM que repite el valor ya fijado no deja trabajo, pero tampoco cabe en la cita, que
# ocupa el registro que FIJO el valor (rama feature/reflejar-feedback-s3, opcion (b) del
# consultor). Se lista aparte para que se vea, no se esconde entre los reflejados.
_CONFIRMACION = "confirmacion"


def situacion_de(ctx: ContextoPendiente, r: Any) -> tuple[str, str]:
    """(estado, por que) de UN registro. Estado en {_PENDIENTE, _REFLEJADO, _SIN_MECANISMO}.

    Funcion de modulo y no un cierre dentro de `feedback_pending` para que se pueda probar un
    registro suelto: hoy no existe ni un solo registro con objetivo `regla`, y los once REJECT
    sobre parametro estan todos aplicados, asi que dos de los criterios no tendrian NINGUNA
    prueba si solo se pudieran ejercitar a traves del repositorio real.
    """
    tipo, oid = r.objetivo.tipo, r.objetivo.id
    if tipo == "parametro":
        p = ctx.parametros.get(oid)
        if p is None:
            return _PENDIENTE, "el parametro no esta en el registro"
        if p.categoria != "estrategia":
            return _REFLEJADO, f"categoria {p.categoria}: no se pregunta (ADR-0004)"
        cita = p.fuente.id if p.fuente is not None else None
        if r.accion == "REJECT":
            if not r.supersede:
                return _PENDIENTE, "un REJECT sin `supersede` no dice que registro retira"
            if cita == r.supersede:
                return _PENDIENTE, f"{oid} sigue citando {r.supersede}, que esto rechaza"
            donde = "sin valor a proposito" if p.valor is None else f"cita {cita}"
            return _REFLEJADO, f"aplicado: el parametro ya no cita lo rechazado ({donde})"
        if cita == r.id:
            return _REFLEJADO, "aplicado: el parametro lo cita"
        if r.accion == "CONFIRM" and p.estado == "CONFIRMED":
            from botsito.feedback.aplicar import confirma_el_vigente

            if confirma_el_vigente(r, p):
                return _CONFIRMACION, (
                    f"confirma el valor vigente de {oid} ({p.valor}), que cita {cita}"
                )
            return _PENDIENTE, f"su valor no coincide con el vigente de {oid} ({p.valor})"
        return _PENDIENTE, f"{oid} no lo cita todavia (`botsito feedback apply`)"
    if tipo == "ambiguedad":
        if ctx.estados is None:
            return _SIN_MECANISMO, "no hay ambiguedades.yaml en este repositorio"
        estado = ctx.estados.get(oid)
        if estado is None:
            return _PENDIENTE, "la ambiguedad no existe"
        if r.accion == "REOPEN":
            # Un REOPEN no es una respuesta pendiente: la reabre, y esta reflejado cuando el YAML
            # dice ABIERTA (rama trabajo/reabrir-y-fuente-documental).
            if estado == "ABIERTA":
                return _REFLEJADO, f"{oid} esta ABIERTA: reabierta, espera respuesta"
            return _PENDIENTE, f"el REOPEN la reabre y {oid} esta {estado}"
        return (_PENDIENTE if estado == "ABIERTA" else _REFLEJADO), f"{oid} esta {estado}"
    if tipo == "contradiccion":
        if oid in ctx.contradicciones_abiertas:
            return _PENDIENTE, (
                f"{oid} sigue ABIERTA: los items que la sostienen siguen vivos, y "
                f"_contradicciones.yaml se DERIVA de ellos"
            )
        return _REFLEJADO, f"aplicado: {oid} ya no es una contradiccion abierta"
    if tipo == "evidence":
        if r.accion == "CONFIRM":
            return _REFLEJADO, "un CONFIRM confirma un item que ya vive: no deja trabajo"
        return _SIN_MECANISMO, (
            f"un {r.accion} sobre evidencia no supersede el item -{oid} cita bien lo que se "
            f"dijo- y su efecto entra por el parametro, sin forma mecanica de cruzarlo"
        )
    if tipo == "regla":
        regla = ctx.reglas.get(oid)
        if regla is None:
            return _PENDIENTE, f"la regla {oid} no esta en la spec"
        if r.accion == "REJECT":
            if regla.vigente:
                return _PENDIENTE, f"{oid} sigue VIGENTE y el trader la rechazo"
            return _REFLEJADO, f"aplicado: {oid} esta {regla.estado}"
        if regla.cita == r.id:
            return _REFLEJADO, "aplicado: la regla lo cita"
        # Una regla no tiene un valor con que comparar: solo confirma la regla VIGENTE un CONFIRM
        # que no trae valor propio.
        if (
            r.accion == "CONFIRM"
            and regla.vigente
            and r.valor_canonico is None
            and r.valor_resultante is None
        ):
            return _CONFIRMACION, f"confirma la regla vigente {oid}, que cita {regla.cita}"
        return _PENDIENTE, f"{oid} no lo cita todavia (cita {regla.cita})"
    if tipo == "paquete":
        if r.accion == "CONFIRM":
            return _REFLEJADO, "precondicion de ceguera: no deja nada que aplicar"
        if r.id in ctx.citados_por_vistos:
            return _REFLEJADO, "aplicado: vistos.yaml lo cita"
        return _PENDIENTE, "el mes visto entra en vistos.yaml citando este registro"
    if tipo == "caso":
        return _PENDIENTE, "espera la biblioteca de casos (F14)"
    return _SIN_MECANISMO, f"no hay criterio para un {r.accion} sobre {tipo}: declaralo"


def feedback_pending(repo: Path, todos: bool = False) -> int:
    """Lo que el trader dijo y TODAVIA no esta reflejado. Y por que, uno a uno (F13).

    Hasta F13 listaba los registros activos SIN MIRAR si su valor ya habia llegado: 70 de 117, casi
    todos aplicados hace dias. Una lista que siempre esta llena no la mira nadie, que es la forma
    mas silenciosa de que una guardia deje de servir.

    NUNCA AFIRMA MAS DE LO QUE PUEDE COMPROBAR, que es por lo que hay TRES estados y no dos. La
    primera version de F13 cerraba con un `return False` -"el resto no se aplica a la spec"- y la
    auditoria de cierre demostro que ese catch-all escondia casos, uno VIVO en el repositorio: el
    `RESOLVE_CONTRADICTION` con el que el trader cerro el 0,75 vs 0,8 el 2026-09-09 salia como
    reflejado mientras `_contradicciones.yaml` seguia -y sigue- diciendo que `stop.nivel` esta
    ABIERTA. Pero negarlo todo por defecto habria mentido en el otro sentido: los ocho CORRECT y
    REJECT sobre evidencia NO dejan trabajo pendiente, porque el item cita bien el video -v4 SI
    contiene la propuesta de un tercer esquema; lo que el trader hace es no adoptarla- y su efecto
    vive en el parametro. Asi que:
      - PENDIENTE: se puede comprobar que falta.
      - reflejado: se puede comprobar que esta.
      - SIN MECANISMO: no hay forma mecanica de saberlo, y se dice en voz alta con su recuento en
        vez de colarlo en una de las otras dos.

    Que cuenta como reflejado, por tipo de objetivo:
      - `parametro` (CONFIRM/CORRECT/RESOLVE_UNKNOWN): el parametro lo CITA en su `fuente`. Es la
        definicion exacta y no una aproximacion: `feedback apply` escribe ahi el id.
      - `parametro` + REJECT: no se refleja citandolo -pedirle que cite al que lo rechaza seria lo
        contrario de lo que el registro dice- sino RETIRANDO lo que rechaza. Los once REJECT reales
        llevan `supersede`, asi que el criterio es exacto: el parametro ya no cita al registro
        SUPERSEDIDO. Sin `supersede` no se sabe que retira, y entonces es pendiente.
      - `ambiguedad`: cuando deja de estar ABIERTA (RESUELTA por el trader o DECIDIDA por el
        consultor, ADR-0022). Un REOPEN, al reves: cuando esta ABIERTA.
      - `contradiccion`: cuando el tema ya no figura entre las abiertas. `_contradicciones.yaml` se
        DERIVA de los items vivos: un RESOLVE_CONTRADICTION no cierra nada por si mismo.
      - `evidence`: un CONFIRM confirma un item que ya vive y no deja trabajo. Un CORRECT o un
        REJECT quedan SIN MECANISMO: el item no se supersede -cita bien lo que se dijo en el
        video- y su efecto entra por el parametro, sin forma mecanica de cruzarlo.
      - `regla`: un REJECT esta reflejado cuando la regla deja de estar VIGENTE; un CONFIRM o un
        CORRECT, cuando la regla lo CITA.
      - `paquete`: un CONFIRM es la precondicion de ceguera y no deja trabajo; un REJECT obliga a
        meter el mes en `vistos.yaml` citando el registro.
      - `caso`: no se refleja en la spec sino en la biblioteca de casos, que es F14.

    Y un CUARTO cajon, que no es reflejado ni pendiente (opcion (b) del consultor, rama
    feature/reflejar-feedback-s3): un CONFIRM sobre un parametro CONFIRMED cuyo valor coincide con
    el vigente -o que no trae valor propio, y entonces no puede discrepar-, o un CONFIRM sin valor
    sobre una regla VIGENTE, es una CONFIRMACION DE UN VALOR YA FIJADO. La cita la ocupa el
    registro que fijo el valor, y moverla lo pondria a el en pendiente (medido). Se listan aparte y
    siempre a la vista. Si el valor no coincide, sigue pendiente.

    Un parametro que no sea de categoria `estrategia` no se le pregunta al trader (ADR-0004).
    """
    from botsito.cases.ambiguedades import (
        FICHERO_AMBIGUEDADES,
        AmbiguedadError,
        cargar_ambiguedades,
    )
    from botsito.config.registro import RegistroError, cargar_registro
    from botsito.evidence.contradicciones import detectar
    from botsito.evidence.modelo import EvidenciaError, cargar_evidencia
    from botsito.feedback.modelo import FeedbackError, activos, cargar_feedback
    from botsito.spec.modelo import FICHERO_SPEC, SpecError, cargar_reglas

    try:
        registros = activos(cargar_feedback(repo / "knowledge" / "feedback"))
        parametros = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml").parametros
        # Ausente = repo anterior a F10, que es como lo trata `knowledge validate`
        # (`validation/knowledge.py:83`). Roto es otra cosa y sigue siendo un error.
        ruta_amb = repo / FICHERO_AMBIGUEDADES
        estados: dict[str, str] | None = (
            {a.id: a.estado for a in cargar_ambiguedades(ruta_amb)} if ruta_amb.is_file() else None
        )
        ruta_spec = repo / FICHERO_SPEC
        reglas = {r.id: r for r in cargar_reglas(ruta_spec)} if ruta_spec.is_file() else {}
        carpeta_ev = repo / "knowledge" / "evidence"
        items = list(cargar_evidencia(carpeta_ev)) if carpeta_ev.is_dir() else []
        # DERIVADAS y no leidas del fichero: `_contradicciones.yaml` es generado y `knowledge
        # validate` exige que coincida, asi que derivar no puede decir otra cosa; y si alguien lo
        # edita a mano, esto sigue diciendo la verdad.
        abiertas_contra = {str(c["tema"]) for c in detectar(items)}
    except (FeedbackError, RegistroError, AmbiguedadError, EvidenciaError, SpecError) as exc:
        print(f"ERROR: {exc}")
        return 1

    ctx = ContextoPendiente(
        parametros, estados, reglas, frozenset(abiertas_contra), _texto_de_vistos(repo)
    )

    def situacion(r: Any) -> tuple[str, str]:
        return situacion_de(ctx, r)

    cajones: dict[str, list[tuple[Any, str]]] = {
        _PENDIENTE: [],
        _REFLEJADO: [],
        _SIN_MECANISMO: [],
        _CONFIRMACION: [],
    }
    for r in registros:
        estado, motivo = situacion(r)
        cajones[estado].append((r, motivo))

    def por_fecha(caja: list[tuple[Any, str]]) -> list[tuple[Any, str]]:
        return sorted(caja, key=lambda x: (x[0].fecha, x[0].id))

    for r, motivo in por_fecha(cajones[_PENDIENTE]):
        print(f"{r.fecha} {r.id} {r.accion} {r.objetivo.tipo}:{r.objetivo.id} - {motivo}")
    # Los sin mecanismo se ENSENAN siempre, aunque no sean pendientes: esconderlos en `--todos`
    # seria la misma mentira por omision que la auditoria encontro, con otra forma.
    for r, motivo in por_fecha(cajones[_SIN_MECANISMO]):
        print(f"  (?) {r.id} {r.accion} {r.objetivo.tipo}:{r.objetivo.id} - {motivo}")
    # Tambien SIEMPRE a la vista: no son pendientes, pero no los cita nadie.
    if cajones[_CONFIRMACION]:
        print("confirmaciones de valores ya fijados:")
        for r, motivo in por_fecha(cajones[_CONFIRMACION]):
            print(f"  (=) {r.id} {r.objetivo.tipo}:{r.objetivo.id} - {motivo}")
    if todos:
        for r, motivo in por_fecha(cajones[_REFLEJADO]):
            print(f"  (ok) {r.id} {r.objetivo.tipo}:{r.objetivo.id} - {motivo}")
    print(
        f"{len(cajones[_PENDIENTE])} pendientes de {len(registros)} activos; "
        f"{len(cajones[_REFLEJADO])} reflejados (--todos para verlos); "
        f"{len(cajones[_CONFIRMACION])} confirmaciones de valores ya fijados; "
        f"{len(cajones[_SIN_MECANISMO])} sin forma mecanica de comprobarlo"
    )
    return 0


def _texto_de_vistos(repo: Path) -> str:
    """`vistos.yaml` entero: un REJECT sobre `paquete` se refleja citandose ahi (F10)."""
    ruta = repo / "knowledge" / "cases" / "kit" / "vistos.yaml"
    return ruta.read_text(encoding="utf-8") if ruta.is_file() else ""


def opciones_de_la_corrida(
    parsers: Sequence[argparse.ArgumentParser], args: argparse.Namespace
) -> tuple[str, ...]:
    """Las opciones de `parsers` -el raiz y el del subcomando- que la corrida uso: las que tienen
    un valor distinto del que su parser pone por defecto, con su nombre largo. Se leen de los
    parsers, no de una lista: una opcion que se anada manana, al subcomando o a la raiz (como
    `--repo`), sale aqui sin tocar nada (ADR-0070, enmienda del 2026-10-07)."""
    salida: set[str] = set()
    for parser in parsers:
        for accion in parser._actions:
            if not accion.option_strings or accion.dest in _DESTINOS_SIN_OPCION:
                continue
            if getattr(args, accion.dest, accion.default) != accion.default:
                salida.add(max(accion.option_strings, key=len))
    return tuple(sorted(salida))


# Lo que no es una opcion de la corrida: la ayuda, la version (las dos salen antes de correr) y los
# propios parsers que el comando guarda para leerse.
_DESTINOS_SIN_OPCION = frozenset({"help", "version", "parser_raiz", "parser_de_la_corrida"})


def _diagnostico_de(args: argparse.Namespace) -> Any:
    """Lo pedido con --diagnostico-a35 / --diagnostico-a44 (rama trabajo/preparar-a35-a44), y
    desde la rama trabajo/broker-ordenes-stop --diagnostico-a27, que solo tiene sentido con el
    broker simulado."""
    from botsito.engine.diagnostico import Diagnostico

    if getattr(args, "diagnostico_a47", None) is not None and not getattr(args, "simular", False):
        raise ValueError(
            "--diagnostico-a47 es el tipo de la orden en el broker simulado: va con --simular"
        )
    if getattr(args, "diagnostico_cuenta_diaria", False) and not getattr(args, "simular", False):
        raise ValueError("--diagnostico-cuenta-diaria es la cuenta simulada: va con --simular")
    if getattr(args, "diagnostico_a27", None) is not None and not getattr(args, "simular", False):
        raise ValueError(
            "--diagnostico-a27 es el stops level del broker simulado: va con --simular"
        )
    return Diagnostico(
        a35=getattr(args, "diagnostico_a35", None),
        a44=getattr(args, "diagnostico_a44", None),
        a27=getattr(args, "diagnostico_a27", None),
        a47=getattr(args, "diagnostico_a47", None),
        cuenta_diaria=bool(getattr(args, "diagnostico_cuenta_diaria", False)),
    )


def _cabecera_diagnostico(diag: Any, lectura: str, tope: Any) -> str:
    """Las primeras lineas de un informe en diagnostico: que hipotesis corre y que NO vale."""
    lineas = [
        "# DIAGNOSTICO: corrida en HIPOTESIS, sin valor para ninguna medida de fidelidad ni",
        "# conjunto de medicion. La lectura la elige el trader, no el ajuste.",
    ]
    if diag.a35 is not None:
        lineas.append(f"# A-35 en hipotesis: liquidez_m15_pivote_formado = {lectura}")
    if diag.a44 is not None:
        lineas.append(f"# A-44 en hipotesis: {tope.descripcion()}")
    if diag.a47 is not None:
        lineas.append(f"# A-47 en hipotesis: entrada_tipo_orden = {diag.a47}")
    if diag.a27 is not None:
        lineas.append(f"# A-27 en hipotesis: firma_stops_level_puntos = {diag.a27}")
    return "\n".join(lineas) + "\n\n"


def _opciones_diagnostico(parser: argparse.ArgumentParser) -> None:
    """El modo diagnostico de A-35 y A-44: correr con un valor hipotetico, todo etiquetado."""
    from botsito.domain.pivotes_m15 import LECTURAS
    from botsito.engine.diagnostico import MODOS_A44
    from botsito.engine.entrada import LECTURAS_A47

    parser.add_argument(
        "--diagnostico-a35",
        choices=LECTURAS,
        default=None,
        help="A-35 sin fijar: corre con esta lectura de «formado» EN HIPOTESIS; cada linea, "
        "fichero y pagina lleva la etiqueta DIAGNOSTICO-A35-<lectura> y no cuenta para nada",
    )
    # --diagnostico-a21 existio desde ADR-0055 hasta que el trader respondio A-21 en la sesion 4
    # (ADR-0076, 2026-10-12): zona_control_limpia esta fijado y el motor corre con el
    parser.add_argument(
        "--diagnostico-a44",
        choices=MODOS_A44,
        default=None,
        help="A-44 sin fijar: corre con este tope del trader EN HIPOTESIS (sin_tope, o un "
        "marcador que no es un valor plausible); etiquetado DIAGNOSTICO-A44-<modo>",
    )
    parser.add_argument(
        "--diagnostico-a47",
        choices=LECTURAS_A47,
        default=None,
        help="con --simular, A-47 sin fijar: la entrada va al broker como este tipo de orden EN "
        "HIPOTESIS (stop_en_ruptura o limite_en_retroceso); etiquetado DIAGNOSTICO-A47-<lectura>; "
        "no cuenta para nada",
    )
    parser.add_argument(
        "--diagnostico-a27",
        type=int,
        default=None,
        metavar="PUNTOS",
        help="con --simular, A-27 sin medir: el broker corre con este stops level EN HIPOTESIS "
        "(la distancia minima al precio de una pendiente, su stop y su objetivo); etiquetado "
        "DIAGNOSTICO-A27-<puntos>; no cuenta para nada",
    )
    parser.add_argument(
        "--diagnostico-cuenta-diaria",
        action="store_true",
        help="con --simular, la cuenta simulada empieza de cero cada dia en vez de arrastrarse "
        "dentro de cada mes (una cuenta por mes, ADR-0092 §8), para medir el bot sin que los "
        "frenos de la firma corten el tramo; etiquetado DIAGNOSTICO-CUENTA-diaria; no cuenta para "
        "nada",
    )


def _opciones_simulacion(parser: argparse.ArgumentParser) -> None:
    """Las opciones del modo simulacion (ADR-0053), iguales en el arnes y en el visor."""
    parser.add_argument(
        "--simular",
        action="store_true",
        help="el motor cableado al broker simulado y a la capa de cuenta (ADR-0053); solo "
        "CONSTRUCCION, con ticks obligatorios",
    )
    parser.add_argument(
        "--depuracion",
        action="store_true",
        help="con --simular: admite dias sin ticks sobre el respaldo M1; la salida lo marca y "
        "NO cuenta (ADR-0051 §8)",
    )
    parser.add_argument(
        "--perfil",
        default=None,
        help="con --simular: perfil de cuenta de knowledge/cuentas (por defecto, el unico)",
    )
    parser.add_argument(
        "--fase",
        default=None,
        help="con --simular: fase del perfil (por defecto, la primera que declara)",
    )


def motor_arnes(repo: Path, args: argparse.Namespace) -> int:
    """El arnes del motor sobre CONSTRUCCION (ADR-0048).

    El informe va al fichero y es determinista; el tiempo y la memoria, por pantalla, fuera de el.
    La memoria es el pico del PROCESO, que lleva el sistema y no cuesta nada; `tracemalloc`, que
    instrumenta cada asignacion y multiplicaba tiempo y memoria, solo con `--tracemalloc` (rama
    `trabajo/memoria-suite`).
    """
    import time
    import tracemalloc

    from botsito.cases.criterio_fidelidad import CriterioError, Simulacion, cargar_criterio
    from botsito.cases.holdout import HoldoutCerradoError
    from botsito.cases.paquete import cargar_config
    from botsito.comun.memoria import pico_del_proceso
    from botsito.config.registro import cargar_registro
    from botsito.data.dataset import DatasetError
    from botsito.engine import arnes, cableado, diagnostico, entrada, tope_trader, zonas
    from botsito.engine.interprete import Interprete, reglas_ejecutables
    from botsito.engine.motor import Motor, MotorSpec
    from botsito.engine.primitivas import primitivas_escritas
    from botsito.engine.relojes import reloj_de_las_sesiones
    from botsito.spec.modelo import cargar_reglas, cargar_vocabulario

    inicio = time.perf_counter()
    if args.tracemalloc:
        tracemalloc.start()
    try:
        criterio = cargar_criterio(repo)
        meses = args.meses.split(",") if args.meses else list(criterio.construccion)
        arnes.validar_meses(criterio, meses)
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        config = cargar_config(repo / "knowledge" / "cases" / "kit" / "config.yaml")
        spec = repo / "knowledge" / "spec" / "strategy_spec.yaml"
        vocabulario = cargar_vocabulario(spec)
        dias = arnes.dias_de_construccion(repo, criterio, meses)
        # A-35: sin la lectura de «formado» fijada por el trader, el motor se niega (salvo en
        # diagnostico, etiquetado); la compuerta de construccion va ANTES, y manda
        diag = _diagnostico_de(args)
        lectura = diagnostico.lectura_pivote(registro, diag)
        # A-44: el tope propio del trader, fijado o en diagnostico; si no, se niega
        perfil_cuenta = cableado.perfil_del_repo(repo, args.perfil)
        tope = tope_trader.tope_del_registro(registro, perfil_cuenta.huso_corte(), diag)
        # A-21: la lectura de «limpia» de la zona de entrada, fijada por el trader (ADR-0076)
        limpia = zonas.lectura_limpia(registro)
        # A-47: el tipo de la orden de entrada, solo con el broker simulado (ADR-0056 §1)
        tipo_orden = entrada.lectura_tipo_orden(registro, diag.a47) if args.simular else None
        # la ruta de salida, con su rotulo, cabe en Windows: se comprueba ANTES de leer velas
        salida = diagnostico.comprobar_ruta(
            diagnostico.nombre_etiquetado(Path(args.salida), diag.etiquetas)
        )
        mercado = arnes.dias_de_mercado(
            repo,
            _carpeta_datos(repo),
            config,
            registro,
            dias,
            reloj_de_las_sesiones(registro),
            lectura,
        )
        reglas = reglas_ejecutables(cargar_reglas(spec))
        motor: Motor
        if args.simular:
            # ADR-0053: el motor cableado al broker simulado y a la capa de cuenta
            motor = cableado.construir_motor_cableado(
                repo,
                _carpeta_datos(repo),
                criterio,
                config,
                registro,
                vocabulario,
                reglas,
                dias,
                perfil_cuenta,
                args.fase,
                args.depuracion,
                tope,
                limpia,
                stops_level_diagnostico=diag.a27,
                tipo_orden=tipo_orden,
            )
            motor.cuenta_diaria = diag.cuenta_diaria
            nombre = cableado.NOMBRE_MOTOR
            # ADR-0070: el perfil y la fase EFECTIVOS, y la primera fase de ese perfil
            simulacion = Simulacion(motor.perfil, motor.fase, perfil_cuenta.fases()[0])
        else:
            motor = MotorSpec(
                Interprete(vocabulario, primitivas_escritas(registro, tope, limpia)), reglas
            )
            nombre = "spec vigente"
            simulacion = None
        corrida = arnes.correr(nombre, tuple(sorted(set(meses))), dias, mercado, motor)
        # ADR-0070: el veredicto dice «no» a toda corrida con una opcion fuera de su lista
        opciones = opciones_de_la_corrida((args.parser_raiz, args.parser_de_la_corrida), args)
        texto = arnes.informe(
            corrida, criterio, vocabulario, opciones=opciones, simulacion=simulacion
        )
        if args.simular:
            texto += cableado.informe_simulacion(motor)  # type: ignore[arg-type]
        if diag.activo:
            texto = diagnostico.etiquetar(
                _cabecera_diagnostico(diag, lectura, tope) + texto, diag.etiquetas
            )
    except (arnes.ConjuntoError, CriterioError, DatasetError, ValueError) as exc:
        tracemalloc.stop()
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except HoldoutCerradoError as exc:
        tracemalloc.stop()
        print(f"ERROR: {exc}", file=sys.stderr)
        return 3
    memoria = f"pico del proceso de {pico_del_proceso() / 2**20:.1f} MiB"
    if args.tracemalloc:
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        memoria += f"; tracemalloc: {pico / 2**20:.1f} MiB, solo lo que asigna Python"
    salida.write_text(texto, encoding="utf-8", newline="\n")
    print(f"OK: informe del arnes en {salida}")
    print(f"TIEMPO: {time.perf_counter() - inicio:.1f} s; MEMORIA: {memoria}")
    return 0


def motor_visor(repo: Path, args: argparse.Namespace) -> int:
    """El visor de dias de construccion: una pagina por dia, y el indice con `--todos`.

    Misma compuerta y mismos codigos que el arnes: 2 si el conjunto no es de construccion, 3 si un
    dia esta oculto; en los dos casos no se escribe nada. La salida va a una carpeta ignorada por
    git y el tiempo se imprime fuera de las paginas, que son deterministas.
    """
    import time
    from datetime import date

    from botsito.cases.criterio_fidelidad import CriterioError, cargar_criterio
    from botsito.cases.holdout import HoldoutCerradoError
    from botsito.cases.paquete import cargar_config
    from botsito.config.registro import cargar_registro
    from botsito.data.dataset import DatasetError
    from botsito.engine import arnes, cableado, diagnostico, entrada, tope_trader, visor, zonas
    from botsito.engine.arnes import ConjuntoError
    from botsito.engine.interprete import Interprete, reglas_ejecutables
    from botsito.engine.motor import Motor, MotorSpec
    from botsito.engine.primitivas import primitivas_escritas
    from botsito.spec.modelo import cargar_reglas, cargar_vocabulario

    inicio = time.perf_counter()
    salida = Path(args.salida) if args.salida else repo / visor.CARPETA_SALIDA
    try:
        criterio = cargar_criterio(repo)
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        config = cargar_config(repo / "knowledge" / "cases" / "kit" / "config.yaml")
        spec = repo / "knowledge" / "spec" / "strategy_spec.yaml"
        vocabulario = cargar_vocabulario(spec)
        reglas = reglas_ejecutables(cargar_reglas(spec))
        # LA COMPUERTA DE CONSTRUCCION VA PRIMERO: un mes de medida o un caso oculto se niegan con
        # su mensaje antes de mirar A-35 o A-44
        if args.todos:
            meses = args.meses.split(",") if args.meses else list(criterio.construccion)
            casos = arnes.dias_de_construccion(repo, criterio, meses)
        else:
            casos = (visor.caso_de_construccion(repo, criterio, args.caso),)
        # A-35 y A-44: sin la lectura y el tope fijados, se niega (salvo diagnostico, etiquetado en
        # cada pagina y en cada nombre)
        diag = _diagnostico_de(args)
        lectura = diagnostico.lectura_pivote(registro, diag)
        perfil_cuenta = cableado.perfil_del_repo(repo, args.perfil)
        tope = tope_trader.tope_del_registro(registro, perfil_cuenta.huso_corte(), diag)
        limpia = zonas.lectura_limpia(registro)
        # A-47: el tipo de la orden de entrada, solo con el broker simulado (ADR-0056 §1)
        tipo_orden = entrada.lectura_tipo_orden(registro, diag.a47) if args.simular else None
        # cada ruta que se va a escribir, con su rotulo, cabe en Windows: ANTES de leer velas
        candidatas = [salida / f"{c.id}.html" for c in casos] + [salida / visor.INDICE]
        if args.hasta:
            candidatas.append(salida / f"{casos[0].id}.hasta-{args.hasta.replace(':', '')}.html")
        for candidata in candidatas:
            diagnostico.comprobar_ruta(diagnostico.nombre_etiquetado(candidata, diag.etiquetas))
        motor: Motor = MotorSpec(
            Interprete(vocabulario, primitivas_escritas(registro, tope, limpia)), reglas
        )
        preparador = visor.Preparador(
            repo, _carpeta_datos(repo), criterio, registro, config, vocabulario, motor
        )
        preparador.lectura_pivote = lectura
        if args.simular:
            # ADR-0053: el mismo visor sobre el motor cableado; la pagina ensena ordenes y llenados
            cableado_motor = cableado.construir_motor_cableado(
                repo,
                _carpeta_datos(repo),
                criterio,
                config,
                registro,
                vocabulario,
                reglas,
                casos,
                perfil_cuenta,
                args.fase,
                args.depuracion,
                tope,
                limpia,
                stops_level_diagnostico=diag.a27,
                tipo_orden=tipo_orden,
            )
            preparador.motor = cableado_motor
            preparador.nombre_motor = cableado.NOMBRE_MOTOR
            preparador.detalle_broker = lambda dia: cableado.detalle_para_visor(cableado_motor, dia)
        hasta = None
        if args.hasta:
            if args.todos:
                raise ConjuntoError("--hasta solo tiene sentido con --caso")
            hasta = visor._minuto_local(
                date.fromisoformat(casos[0].dia), args.hasta, preparador.huso
            )
        dias = [preparador.preparar(c) for c in casos]
        if hasta is None:
            escritos = visor.generar(
                dias,
                salida,
                preparador.nombre_motor,
                con_indice=args.todos,
                etiquetas=diag.etiquetas,
            )
        else:
            salida.mkdir(parents=True, exist_ok=True)
            ruta = diagnostico.nombre_etiquetado(
                salida / f"{dias[0].caso}.hasta-{args.hasta.replace(':', '')}.html", diag.etiquetas
            )
            ruta.write_text(
                diagnostico.etiquetar_html(visor.render_dia(dias[0], hasta), diag.etiquetas),
                encoding="utf-8",
                newline="\n",
            )
            escritos = [ruta]
    except (ConjuntoError, CriterioError, DatasetError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except HoldoutCerradoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 3
    for ruta in escritos:
        print(f"OK: {ruta}")
    print(f"TIEMPO: {time.perf_counter() - inicio:.1f} s para {len(dias)} dias")
    return 0


def motor_decisiones(repo: Path, args: argparse.Namespace) -> int:
    """DIAGNOSTICO de construccion (`engine/decisiones.py`): la bitacora de decisiones de los dias
    pedidos y la ablacion de reglas VIGENTE, sobre la misma corrida que `motor arnes --simular` (la
    cuenta por mes, el perfil y la fase por defecto, sin depuracion). No escribe el informe del
    arnes, no da veredicto y no puede habilitar medir; solo escribe en `--carpeta`, dentro de
    data/, ficheros con DIAGNOSTICO en el nombre y en cada linea. Sus recuentos no justifican
    ninguna rama de spec ni de motor (NOTA de ADR-0092 §6)."""
    import time

    from botsito.cases.criterio_fidelidad import CriterioError, cargar_criterio
    from botsito.cases.holdout import HoldoutCerradoError
    from botsito.cases.paquete import cargar_config
    from botsito.comun.memoria import pico_del_proceso
    from botsito.config.registro import cargar_registro
    from botsito.data.dataset import DatasetError
    from botsito.engine import arnes, cableado, decisiones, diagnostico, entrada, tope_trader, zonas
    from botsito.engine.interprete import reglas_ejecutables
    from botsito.engine.relojes import reloj_de_las_sesiones
    from botsito.spec.modelo import cargar_reglas, cargar_vocabulario

    inicio = time.perf_counter()

    def avisar(texto: str) -> None:
        print(
            f"{decisiones.PREFIJO_LINEA}{texto} ({time.perf_counter() - inicio:.1f} s; pico "
            f"{pico_del_proceso() / 2**20:.1f} MiB)",
            flush=True,
        )

    try:
        # la carpeta y los ids, ANTES de leer una sola vela
        carpeta = decisiones.comprobar_carpeta(repo, Path(args.carpeta))
        spec = repo / "knowledge" / "spec" / "strategy_spec.yaml"
        reglas_spec = cargar_reglas(spec)
        reglas = reglas_ejecutables(reglas_spec)
        vigentes = decisiones.ids_vigentes(reglas_spec)
        if args.ablacion_vigentes:
            ablaciones: list[str] = list(vigentes)
        else:
            ablaciones = [x.strip() for x in (args.ablacion or "").split(",") if x.strip()]
        for quitar in ablaciones:
            decisiones.sin_regla(reglas, quitar, vigentes)
        criterio = cargar_criterio(repo)
        meses = args.meses.split(",") if args.meses else list(criterio.construccion)
        arnes.validar_meses(criterio, meses)
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        config = cargar_config(repo / "knowledge" / "cases" / "kit" / "config.yaml")
        vocabulario = cargar_vocabulario(spec)
        dias = arnes.dias_de_construccion(repo, criterio, meses)
        detalle = [x.strip() for x in (args.bitacora or "").split(",") if x.strip()]
        fuera = sorted(set(detalle) - {d.dia for d in dias})
        if fuera:
            raise decisiones.DecisionesError(
                f"--bitacora {', '.join(fuera)}: no es un dia de los meses pedidos de construccion"
            )
        # lo mismo que `motor arnes --simular` sin ninguna opcion de diagnostico
        diag = diagnostico.Diagnostico()
        lectura = diagnostico.lectura_pivote(registro, diag)
        perfil_cuenta = cableado.perfil_del_repo(repo, None)
        tope = tope_trader.tope_del_registro(registro, perfil_cuenta.huso_corte(), diag)
        limpia = zonas.lectura_limpia(registro)
        tipo_orden = entrada.lectura_tipo_orden(registro, None)
        mercado = arnes.dias_de_mercado(
            repo, _carpeta_datos(repo), config, registro, dias,
            reloj_de_las_sesiones(registro), lectura,
        )  # fmt: skip
        plantilla = cableado.construir_motor_cableado(
            repo, _carpeta_datos(repo), criterio, config, registro, vocabulario, reglas, dias,
            perfil_cuenta, None, False, tope, limpia, stops_level_diagnostico=None,
            tipo_orden=tipo_orden,
        )  # fmt: skip
        avisar("datos cargados")
        en_orden = tuple(sorted(set(meses)))

        def correr(motor: Any) -> list[Any]:
            corrida = arnes.correr(cableado.NOMBRE_MOTOR, en_orden, dias, mercado, motor)
            return [op for r in corrida.resultados for op in r.operaciones]

        try:
            salida = decisiones.correr_diagnostico(
                plantilla, reglas, vigentes, correr,
                [op for d in dias for op in d.operaciones], criterio.tolerancias,
                detalle, ablaciones, avisar,
            )  # fmt: skip
            codigo = 0
        except decisiones.ParadaError as exc:
            salida, codigo = exc.salida, 4
            print(f"PARADA: {exc}", file=sys.stderr)
    except (arnes.ConjuntoError, CriterioError, DatasetError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except HoldoutCerradoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 3
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, texto in sorted(salida.items()):
        (carpeta / nombre).write_text(texto, encoding="utf-8", newline="\n")
        print(f"OK: {carpeta / nombre}")
    print(
        f"TIEMPO: {time.perf_counter() - inicio:.1f} s; MEMORIA: pico del proceso de "
        f"{pico_del_proceso() / 2**20:.1f} MiB"
    )
    return codigo


def motor_laminas(repo: Path, args: argparse.Namespace) -> int:
    """DIAGNOSTICO de construccion (`engine/laminas.py`, rama trabajo/laminas): las laminas del bot
    de las sesiones pedidas, sobre la misma corrida que `motor decisiones` (toda la construccion, la
    cuenta por mes, el perfil y la fase por defecto, sin depuracion). La salida va SOLO a
    `--salida`, fuera del repositorio y vacia, y todo se calcula antes de escribir el primer
    fichero. Desde ADR-0093 las laminas se ensenan al trader en el bloque de dias de la sesion
    (regla 2 de SESION-DE-PREGUNTAS.md; docs/runbooks/LAMINAS.md)."""
    import time

    from botsito.cases.criterio_fidelidad import CriterioError, cargar_criterio
    from botsito.cases.holdout import HoldoutCerradoError, casos_ocultos
    from botsito.cases.paquete import cargar_config
    from botsito.comun.memoria import pico_del_proceso
    from botsito.config.registro import cargar_registro
    from botsito.corpus.cuarentena import dias_de_casos
    from botsito.data.dataset import DatasetError
    from botsito.engine import arnes, cableado, diagnostico, entrada, laminas, tope_trader, zonas
    from botsito.engine.interprete import reglas_ejecutables
    from botsito.engine.relojes import reloj_de_las_sesiones
    from botsito.spec.modelo import cargar_reglas, cargar_vocabulario

    inicio = time.perf_counter()

    def avisar(texto: str) -> None:
        print(
            f"LAMINAS | {texto} ({time.perf_counter() - inicio:.1f} s; pico "
            f"{pico_del_proceso() / 2**20:.1f} MiB)",
            flush=True,
        )

    try:
        # la salida y las sesiones, ANTES de leer una sola vela
        destino = laminas.comprobar_salida(Path(args.salida), repo)
        pedidas = laminas.pedidas_de(args.sesiones)
        spec = repo / "knowledge" / "spec" / "strategy_spec.yaml"
        reglas = reglas_ejecutables(cargar_reglas(spec))
        criterio = cargar_criterio(repo)
        meses = list(criterio.construccion)
        registro = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml")
        config = cargar_config(repo / "knowledge" / "cases" / "kit" / "config.yaml")
        vocabulario = cargar_vocabulario(spec)
        reloj = reloj_de_las_sesiones(registro)
        puerta = laminas.puerta_de(
            config.cobertura, meses, dias_de_casos(casos_ocultos(repo)), reloj.huso_visible
        )
        dias = arnes.dias_de_construccion(repo, criterio, meses)
        dev = {d.dia for d in dias}
        fuera = [p.n for p in pedidas if p.dia not in dev]
        if fuera:
            raise laminas.LaminaError(
                f"sesiones {fuera}: el dia no es dev de los meses de construccion"
            )
        # lo mismo que `motor arnes --simular` sin ninguna opcion de diagnostico
        diag = diagnostico.Diagnostico()
        lectura_pivote = diagnostico.lectura_pivote(registro, diag)
        perfil_cuenta = cableado.perfil_del_repo(repo, None)
        tope = tope_trader.tope_del_registro(registro, perfil_cuenta.huso_corte(), diag)
        limpia = zonas.lectura_limpia(registro)
        tipo_orden = entrada.lectura_tipo_orden(registro, None)
        mercado = arnes.dias_de_mercado(
            repo, _carpeta_datos(repo), config, registro, dias, reloj, lectura_pivote
        )
        limites = {
            p.dia: tuple((n, int(a), int(b)) for n, a, b in mercado[p.dia].limites())
            for p in pedidas
        }
        plantilla = cableado.construir_motor_cableado(
            repo, _carpeta_datos(repo), criterio, config, registro, vocabulario, reglas, dias,
            perfil_cuenta, None, False, tope, limpia, stops_level_diagnostico=None,
            tipo_orden=tipo_orden,
        )  # fmt: skip
        laminas.comprobar_pedidas(
            pedidas, dev, puerta, limites,
            {p.dia: plantilla.mercados[p.dia].horas_perdidas for p in pedidas},
        )  # fmt: skip
        lectura = laminas.Lectura(
            registro.opcion("liquidez_m15_criterio_toma"),
            registro.fraccion("stop_fraccion_caja").valor,
            registro.entero("zonas_control_max_por_esquema"),
            registro.hora("anclaje_h4"),
            registro.opcion("perdida_trader_reinicio"),
            registro.opcion("perdida_trader_alcance"),
        )
        avisar("datos cargados")
        en_orden = tuple(sorted(set(meses)))

        def correr(motor: Any) -> list[Any]:
            corrida = arnes.correr(cableado.NOMBRE_MOTOR, en_orden, dias, mercado, motor)
            return [op for r in corrida.resultados for op in r.operaciones]

        ficheros, resumen = laminas.generar(
            plantilla, reglas, correr, pedidas, limites,
            [op for d in dias for op in d.operaciones], criterio.tolerancias, puerta, lectura,
            avisar,
        )  # fmt: skip
    except (arnes.ConjuntoError, CriterioError, DatasetError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except HoldoutCerradoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 3
    escritos = laminas.escribir(ficheros, destino)
    for linea in resumen:
        print(f"LAMINAS | {linea}")
    print(f"OK: {len(escritos)} ficheros en {destino}")
    print(
        f"TIEMPO: {time.perf_counter() - inicio:.1f} s; MEMORIA: pico del proceso de "
        f"{pico_del_proceso() / 2**20:.1f} MiB"
    )
    return 0


def _carpeta_datos(repo: Path) -> Path:
    """`[rutas].data` (config/ajustes.carpeta_datos); un TOML roto aborta con ERROR."""
    from botsito.config.ajustes import AjustesError, carpeta_datos

    try:
        return carpeta_datos(repo)
    except AjustesError as exc:
        raise SystemExit(f"ERROR: {exc}") from exc


def _parse_anclaje(texto: str) -> HoraLocal:
    """`HH:MM Zona/IANA` -> HoraLocal. La zona la valida la agregacion."""
    m = re.fullmatch(r"\s*([01]\d|2[0-3]):([0-5]\d)\s+(\S+)\s*", texto, re.ASCII)
    if not m:
        raise SystemExit(f"ERROR: --anclaje debe ser 'HH:MM Zona/IANA', no {texto!r}")
    return HoraLocal(f"{m.group(1)}:{m.group(2)}", m.group(3))


def data_download(repo: Path, args: argparse.Namespace) -> int:
    """Congela un dataset M1 (descarga por dias, CSV por mes, manifiesto inmutable)."""
    from datetime import UTC, date, datetime

    from botsito.data.dataset import DatasetError, congelar
    from botsito.data.dukascopy import DescargaError, FormatoBi5Error, con_cache, descarga_http

    if not (repo / "knowledge").is_dir():
        print("ERROR: falta knowledge/ (¿--repo apunta a la raiz del proyecto?)")
        return 2
    try:
        desde, hasta = date.fromisoformat(args.desde), date.fromisoformat(args.hasta)
    except ValueError as exc:
        print(f"ERROR: fechas AAAA-MM-DD: {exc}")
        return 1
    commit = _git(repo, "rev-parse", "--short", "HEAD")
    carpeta_datos = _carpeta_datos(repo)
    try:
        congelado = congelar(
            repo,
            carpeta_datos,
            args.dataset,
            args.simbolo,
            args.escala,
            desde,
            hasta,
            con_cache(carpeta_datos / "raw", descarga_http),
            hoy=datetime.now(UTC).date(),
            reemplaza_a=args.reemplaza_a,
            generado_por=commit,
        )
    except (DatasetError, DescargaError, FormatoBi5Error) as exc:
        print(f"ERROR: {exc}")
        return 1
    m = congelado.manifiesto
    print(f"OK: {congelado.ruta_manifiesto.relative_to(repo).as_posix()} ({m['dataset_id']})")
    d = m["dias"]
    print(
        f"  {d['velas']} velas M1 en {len(m['ficheros'])} ficheros; dias presentes "
        f"{d['presentes']}, ausentes {len(d['ausentes'])}, sin datos {len(d['sin_datos'])}; "
        f"planas descartadas "
        f"{d['descartadas_planas_sin_volumen']} ({d['descartadas_dentro_de_sesion']} dentro de "
        f"sesion); "
        f"huecos >= 60 min: {len(m['huecos']['mayores'])}"
    )
    print("Commit del manifiesto con Fuente: ADR-0005 (es inmutable: no se edita)")
    return 0


def meses_fuera_de_construccion(repo: Path, desde: date, hasta: date) -> list[str]:
    """Los meses del rango que NO son de construccion (criterio_fidelidad.yaml): los ticks solo se
    descargan de construccion (rama `trabajo/ticks-llenado`). Vacio = todo el rango vale."""
    from botsito.cases.criterio_fidelidad import cargar_criterio

    criterio = cargar_criterio(repo)
    meses: list[str] = []
    d = desde
    while d <= hasta:
        mes = d.strftime("%Y-%m")
        if mes not in meses:
            meses.append(mes)
        d += timedelta(days=1)
    return [m for m in meses if m not in criterio.construccion]


def data_download_ticks(repo: Path, args: argparse.Namespace) -> int:
    """Congela un dataset de ticks (CSV por dia, manifiesto inmutable en data/manifests/ticks/).

    Se niega a cualquier mes que no sea de construccion: mayo, marzo, febrero o septiembre ni se
    descargan. La descarga es en streaming y las horas perdidas tras los reintentos quedan
    listadas en el manifiesto, no abortan.
    """
    import time

    from botsito.cases.criterio_fidelidad import CriterioError
    from botsito.cases.criterio_fidelidad import cargar_criterio as cargar_criterio_local
    from botsito.data.dukascopy import DescargaError, FormatoBi5Error, descarga_http
    from botsito.data.ticks import (
        ESPERA_BASE_S,
        MAX_INTENTOS_POR_TRAMO,
        TicksError,
        con_cache_horas,
        congelar_ticks,
    )

    if not (repo / "knowledge").is_dir():
        print("ERROR: falta knowledge/ (¿--repo apunta a la raiz del proyecto?)")
        return 2
    try:
        desde, hasta = date.fromisoformat(args.desde), date.fromisoformat(args.hasta)
    except ValueError as exc:
        print(f"ERROR: fechas AAAA-MM-DD: {exc}")
        return 1
    try:
        fuera = meses_fuera_de_construccion(repo, desde, hasta)
    except CriterioError as exc:
        print(f"ERROR: {exc}")
        return 1
    if fuera:
        print(
            f"ERROR: {', '.join(fuera)} no es de construccion (criterio_fidelidad.yaml): los ticks "
            "solo se descargan de construccion; ese mes ni se descarga"
        )
        return 2
    commit = _git(repo, "rev-parse", "--short", "HEAD")
    carpeta_datos = _carpeta_datos(repo)
    dias: list[date] | None = None
    if args.solo_dias_dev:
        from botsito.engine.arnes import ConjuntoError, dias_de_construccion

        try:
            meses = sorted({d.strftime("%Y-%m") for d in (desde, hasta)})
            dias = [
                date.fromisoformat(d.dia)
                for d in dias_de_construccion(repo, cargar_criterio_local(repo), meses)
                if desde <= date.fromisoformat(d.dia) <= hasta
            ]
        except (ConjuntoError, CriterioError) as exc:
            print(f"ERROR: {exc}")
            return 2
        if not dias:
            print("ERROR: ningun dia dev de construccion en el rango")
            return 2
    horas: list[int] | None = None
    if args.horas:
        mh = re.fullmatch(r"(\d{2})-(\d{2})", args.horas)
        if mh is None or not 0 <= int(mh.group(1)) <= int(mh.group(2)) <= 23:
            print(f"ERROR: --horas debe ser HH-HH entre 00 y 23, no {args.horas!r}")
            return 1
        horas = list(range(int(mh.group(1)), int(mh.group(2)) + 1))

    def descarga(url: str) -> bytes | None:
        # espera creciente (ESPERA_BASE_S) entre intentos: el servidor devuelve 503 cuando se
        # satura; y una pausa entre peticiones reales para no provocarlo
        cuerpo = descarga_http(url, intentos=MAX_INTENTOS_POR_TRAMO, espera_s=ESPERA_BASE_S)
        if args.pausa > 0:
            time.sleep(args.pausa)
        return cuerpo

    try:
        congelado = congelar_ticks(
            repo,
            carpeta_datos,
            args.dataset,
            args.simbolo,
            args.escala,
            desde,
            hasta,
            con_cache_horas(carpeta_datos / "raw", descarga),
            hoy=datetime.now(UTC).date(),
            generado_por=commit,
            avisar=lambda linea: print(linea, flush=True),
            dias=dias,
            horas=horas,
        )
    except (TicksError, DescargaError, FormatoBi5Error) as exc:
        print(f"ERROR: {exc}")
        return 1
    m = congelado.manifiesto
    h = m["horas"]
    print(f"OK: {congelado.ruta_manifiesto.relative_to(repo).as_posix()} ({m['dataset_id']})")
    print(
        f"  {m['ticks']['total']} ticks en {len(m['ficheros'])} ficheros; horas presentes "
        f"{h['presentes']}, ausentes (404) {h['ausentes_404']}, vacias {h['vacias']}, PERDIDAS "
        f"{len(h['perdidas'])}; cotizaciones cruzadas {m['ticks']['cruzados_ask_menor_que_bid']}"
    )
    sel = m["seleccion"]
    if not sel["completa"]:
        print(
            f"  SELECCION: {len(sel['dias'])} dias y horas UTC {sel['horas_utc'][0]:02d}-"
            f"{sel['horas_utc'][-1]:02d}; el resto del rango no esta en este dataset"
        )
    print("Commit del manifiesto con Fuente: ADR-0051 (es inmutable: no se edita)")
    return 0


def data_check_ticks(repo: Path, args: argparse.Namespace) -> int:
    from botsito.data.ticks import (
        TicksError,
        buscar_manifiesto_ticks,
        cargar_manifiesto_ticks,
        comprobar_ticks,
    )

    try:
        manifiesto = cargar_manifiesto_ticks(buscar_manifiesto_ticks(repo, args.dataset))
    except TicksError as exc:
        print(f"ERROR: {exc}")
        return 1
    carpeta = _carpeta_datos(repo)
    problemas = comprobar_ticks(manifiesto, carpeta, hashes=args.hashes)
    for p in problemas:
        print(f"ERROR: {p} (carpeta de datos: {carpeta})")
    if not problemas:
        modo = "hashes" if args.hashes else "tamanos"
        print(f"OK: {manifiesto['dataset_id']} coincide con el disco ({modo})")
    return 1 if problemas else 0


def data_check(repo: Path, args: argparse.Namespace) -> int:
    from botsito.data.dataset import DatasetError, buscar_manifiesto, cargar_manifiesto, comprobar

    try:
        manifiesto = cargar_manifiesto(buscar_manifiesto(repo, args.dataset))
    except DatasetError as exc:
        print(f"ERROR: {exc}")
        return 1
    carpeta = _carpeta_datos(repo)
    problemas = comprobar(manifiesto, carpeta, hashes=args.hashes)
    for p in problemas:
        print(f"ERROR: {p} (carpeta de datos: {carpeta})")
    if not problemas:
        modo = "hashes" if args.hashes else "tamanos"
        print(f"OK: {manifiesto['dataset_id']} coincide con el disco ({modo})")
    return 1 if problemas else 0


def data_aggregate(repo: Path, args: argparse.Namespace) -> int:
    """Agrega M1 de un dataset a `--periodo` minutos con `--anclaje` explicito.

    El anclaje va por argumento y no del registro: `anclaje_h4` sigue UNKNOWN (A-9). Las velas
    de borde no cerradas se omiten salvo `--incluir-incompletas`.
    """
    from datetime import date

    from botsito.data.agregacion import AnclajeError, agregar
    from botsito.data.dataset import (
        DatasetError,
        buscar_manifiesto,
        cargar_manifiesto,
        cargar_serie,
    )
    from botsito.data.velas import VelasCsvError, escribir_csv

    anclaje = _parse_anclaje(args.anclaje)
    try:
        desde = date.fromisoformat(args.desde) if args.desde else None
        hasta = date.fromisoformat(args.hasta) if args.hasta else None
        if desde and hasta and hasta < desde:
            raise ValueError(f"--hasta {hasta} anterior a --desde {desde}")
        manifiesto = cargar_manifiesto(buscar_manifiesto(repo, args.dataset))
        serie = cargar_serie(manifiesto, _carpeta_datos(repo), desde, hasta)
        velas = agregar(list(serie.velas), args.periodo, anclaje)
    except (DatasetError, VelasCsvError, AnclajeError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1
    if not serie.velas:
        print("AVISO: la ventana no contiene ninguna M1 del dataset", file=sys.stderr)
    omitidas = [v for v in velas if not v.completa]
    if not args.incluir_incompletas:
        velas = [v for v in velas if v.completa]
    comentario = (
        f"dataset={manifiesto['dataset_id']} periodo_min={args.periodo} "
        f"anclaje={anclaje.hora} {anclaje.huso} escala={manifiesto['escala']}"
    )
    texto = escribir_csv(velas, agregadas=True, comentario=comentario)
    if args.salida:
        try:
            destino = Path(args.salida)
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto, encoding="utf-8", newline="\n")
        except OSError as exc:
            print(f"ERROR: no se pudo escribir {args.salida}: {exc}")
            return 1
        print(f"OK: {len(velas)} velas de {args.periodo} min en {args.salida}")
    else:
        sys.stdout.write(texto)
    if omitidas and not args.incluir_incompletas:
        print(f"AVISO: {len(omitidas)} velas de borde sin cerrar omitidas", file=sys.stderr)
    return 0


def config_validate(repo: Path) -> int:
    """Los ficheros de ajustes reales no contienen claves del registro ni secciones ajenas."""
    from botsito.config.ajustes import AjustesError, cargar_ajustes
    from botsito.config.registro import RegistroError, cargar_registro

    try:
        nombres = cargar_registro(repo / "knowledge" / "spec" / "parametros.yaml").nombres()
    except RegistroError as exc:
        print(f"ERROR: registro de parametros: {exc}")
        return 1
    ficheros = [repo / "config" / "settings.example.toml"]
    ficheros += sorted((repo / "config").glob("settings*.local.toml"))
    errores = 0
    for fichero in ficheros:
        try:
            ajustes = cargar_ajustes(fichero, nombres)
        except AjustesError as exc:
            print(f"ERROR: {fichero.name}: {exc}")
            errores += 1
            continue
        print(f"OK: {fichero.name} (entorno {ajustes.entorno})")
    return 1 if errores else 0


def build_parser() -> argparse.ArgumentParser:
    from botsito.feedback.modelo import PROCEDENCIAS

    parser = argparse.ArgumentParser(prog="botsito")
    parser.add_argument("--version", action="version", version=f"botsito {__version__}")
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="raiz del repositorio")
    # ADR-0070: `motor arnes` lee tambien las opciones del parser raiz (`opciones_de_la_corrida`)
    parser.set_defaults(parser_raiz=parser)
    sub = parser.add_subparsers(dest="cmd")
    state = sub.add_parser("state", help="memoria operativa del proyecto")
    state_sub = state.add_subparsers(dest="state_cmd", required=True)
    state_sub.add_parser("check", help="comprueba PROJECT_STATE.md contra el repositorio")
    know = sub.add_parser("knowledge", help="base de conocimiento")
    know_sub = know.add_subparsers(dest="knowledge_cmd", required=True)
    know_sub.add_parser(
        "validate", help="valida knowledge/: registro, manifiesto, evidencia, feedback, historial"
    )
    corpus = sub.add_parser("corpus", help="inventario del corpus")
    corpus_sub = corpus.add_subparsers(dest="corpus_cmd", required=True)
    inv = corpus_sub.add_parser("inventory", help="genera knowledge/corpus/manifest.yaml")
    inv.add_argument(
        "--sin-hash",
        action="store_true",
        help="no calcular SHA-256 (rapido; el manifiesto resultante NO pasa knowledge validate)",
    )
    chk = corpus_sub.add_parser("check", help="compara el manifiesto con el disco")
    chk.add_argument("--hashes", action="store_true", help="verificar tambien SHA-256")
    tr = corpus_sub.add_parser("transcribe", help="transcribe un video por fragmentos (F04)")
    tr.add_argument("--video", required=True, help="video_id de fuentes.yaml (v1..v5)")
    tr.add_argument("--motor", choices=["faster-whisper", "falso"], default="faster-whisper")
    tr.add_argument("--modelo", default="large-v3")
    tr.add_argument("--dispositivo", default="cuda", choices=["cuda", "cpu"])
    tr.add_argument("--compute-type", dest="compute_type", default="int8_float16")
    tr.add_argument("--objetivo-s", dest="objetivo_s", type=float, default=600.0)
    tr.add_argument("--min-s", dest="min_s", type=float, default=420.0)
    tr.add_argument("--max-s", dest="max_s", type=float, default=780.0)
    tr.add_argument("--reemplaza-a", dest="reemplaza_a", help="transcripcion_id que sustituye")
    # El VAD de Silero de faster-whisper (ADR-0007, enmienda 2026-11-27): por defecto, el de
    # siempre; cada opcion lleva el nombre del parametro de `VadOptions`.
    tr.add_argument("--sin-vad", dest="sin_vad", action="store_true", help="vad_filter=False")
    tr.add_argument("--vad-threshold", dest="vad_threshold", type=float)
    tr.add_argument("--vad-neg-threshold", dest="vad_neg_threshold", type=float)
    tr.add_argument("--vad-min-speech-duration-ms", dest="vad_min_speech_duration_ms", type=int)
    tr.add_argument("--vad-max-speech-duration-s", dest="vad_max_speech_duration_s", type=float)
    tr.add_argument("--vad-min-silence-duration-ms", dest="vad_min_silence_duration_ms", type=int)
    tr.add_argument("--vad-speech-pad-ms", dest="vad_speech_pad_ms", type=int)
    tr.add_argument(
        "--ensayo",
        action="store_true",
        help="corre una candidata sin registrarla: cruda en data/transcripciones/<video>/ensayo-*",
    )
    ga = corpus_sub.add_parser("glossary", help="glosario de correcciones del ASR")
    ga_sub = ga.add_subparsers(dest="glossary_cmd", required=True)
    gap = ga_sub.add_parser("apply", help="regenera corregida.jsonl = cruda + glosario")
    gap.add_argument("--video", help="solo este video_id")
    ts = corpus_sub.add_parser("transcript", help="transcripciones registradas")
    ts_sub = ts.add_subparsers(dest="transcript_cmd", required=True)
    ts_sub.add_parser("check", help="manifiestos frente al disco y al glosario")
    tss = ts_sub.add_parser("show", help="cita literal con marcas h:mm:ss.mmm")
    tss.add_argument("--video", required=True)
    tss.add_argument("--t0", required=True, help="h:mm:ss[.mmm]")
    tss.add_argument("--t1", required=True, help="h:mm:ss[.mmm]")
    tss.add_argument("--margen-s", dest="margen_s", type=float, default=0.0)
    tss.add_argument("--capa", choices=["cruda", "corregida"], default="corregida")
    tss.add_argument("--transcripcion", help="transcripcion_id (por defecto, la activa)")
    tss.add_argument(
        "--crudo",
        action="store_true",
        help=AYUDA_CRUDO,
    )
    fr = corpus_sub.add_parser("frames", help="fotogramas del corpus (F05)")
    fr_sub = fr.add_subparsers(dest="frames_cmd", required=True)
    fre = fr_sub.add_parser("extract", help="cobertura completa a 1 fps sin perdida + obligatorios")
    fre.add_argument("--video", required=True, help="video_id de fuentes.yaml (v1..v5)")
    fre.add_argument("--reemplaza-a", dest="reemplaza_a", help="fotogramas_id que sustituye")
    fr_sub.add_parser("check", help="manifiestos frente al disco y a los obligatorios")
    frs = fr_sub.add_parser("show", help="fotogramas mas cercanos a un instante")
    frs.add_argument("--video", required=True)
    frs.add_argument("--t", required=True, help="h:mm:ss[.mmm]")
    frs.add_argument("--n", type=int, default=1, help="cuantos fotogramas (por cercania)")
    frs.add_argument(
        "--crudo",
        action="store_true",
        help=AYUDA_CRUDO,
    )
    ev = sub.add_parser("evidence", help="evidencia del corpus")
    ev_sub = ev.add_subparsers(dest="evidence_cmd", required=True)
    nuevo = ev_sub.add_parser("new", help="crea un item de evidencia con id calculado")
    nuevo.add_argument("--video", required=True)
    nuevo.add_argument("--t0", required=True, help="h:mm:ss[.d]")
    nuevo.add_argument("--t1", required=True, help="h:mm:ss[.d]")
    nuevo.add_argument("--modalidad", required=True, choices=["audio", "pantalla", "ambas"])
    nuevo.add_argument(
        "--tipo",
        required=True,
        choices=[
            "RULE_STATEMENT",
            "PARAMETER",
            "EXAMPLE_TRADE",
            "NO_TRADE",
            "MANAGEMENT",
            "UNKNOWN",
        ],
    )
    nuevo.add_argument("--cita", required=True, help="cita literal")
    nuevo.add_argument("--afirmacion", required=True)
    nuevo.add_argument("--tema", required=True, help="p. ej. stop.nivel")
    nuevo.add_argument("--valor")
    nuevo.add_argument("--confianza", required=True, choices=["alta", "media", "baja"])
    nuevo.add_argument("--extractor", required=True, choices=["humano", "llm"])
    nuevo.add_argument("--revisado-por", required=True, dest="revisado_por")
    nuevo.add_argument("--provenance", default="botsito", choices=["botsito", "bot-v2"])
    nuevo.add_argument("--fotograma", action="append", help="ruta del manifiesto; repetible")
    nuevo.add_argument("--supersede")
    nuevo.add_argument("--notas")
    nuevo.add_argument(
        "--transcripcion", help="id tr-* de la cruda citada (por defecto la activa del video)"
    )
    ev_sub.add_parser("contradictions", help="regenera knowledge/evidence/_contradicciones.yaml")
    kit = sub.add_parser(
        "kit", help="kit de elicitacion: paquete de una sesion con el trader (F10)"
    )
    kit_sub = kit.add_subparsers(dest="kit_cmd", required=True)
    kb_build = kit_sub.add_parser(
        "build", help="genera knowledge/cases/kit/<sesion>/ (no sobreescribe)"
    )
    kb_build.add_argument("--sesion", required=True, help="AAAA-MM-DD-sesion-NN")
    kb_build.add_argument("--seed", required=True, type=int)
    kb_check = kit_sub.add_parser("check", help="recompone el paquete y compara byte a byte")
    kb_check.add_argument("--sesion", required=True)
    kb_anclar = kit_sub.add_parser(
        "anclar", help="declara el ancla (sha de blob) de un paquete en anclas.yaml"
    )
    kb_anclar.add_argument("--sesion", required=True)
    kb_anclar.add_argument(
        "--reanclar",
        action="store_true",
        help="el paquete cambio a proposito y se vuelve a anclar (acto explicito)",
    )
    kb_kappa = kit_sub.add_parser(
        "kappa", help="kappa de Cohen entre los LABEL_CASE de dos sesiones"
    )
    kb_kappa.add_argument("--sesion-a", dest="sesion_a", required=True)
    kb_kappa.add_argument("--sesion-b", dest="sesion_b", required=True)
    kb_kappa.add_argument(
        "--pregunta",
        help="id de la pregunta pre-registrada que se abre y se gasta (con --incluir-holdout)",
    )
    # Sin `required` ni `choices` a proposito: argparse saldria con 2, y la falta se dice en
    # `kit_kappa` con salida 1; el nombre lo comprueba `kappa_entre_sesiones` contra RESERVADAS.
    kb_kappa.add_argument(
        "--particion",
        help=(
            "la UNICA particion reservada que se abre (con --incluir-holdout): las etiquetas de "
            "las demas siguen sin leerse (ADR-0096 §4)"
        ),
    )
    kb_kappa.add_argument(
        "--incluir-holdout",
        dest="incluir_holdout",
        action="store_true",
        help=(
            "lee tambien las etiquetas de los dias reservados de --particion, y solo de esa: ABRE "
            "esa particion y exige --pregunta, autorizacion commiteada y PREREGISTRO relleno "
            "(ADR-0021 §3, ADR-0033)"
        ),
    )
    kb_hoja = kit_sub.add_parser("hoja", help="compone la hoja de respuestas en Word (.docx)")
    kb_hoja.add_argument("--sesion", help="AAAA-MM-DD-sesion-NN (por defecto, la ultima del kit)")
    kb_hoja.add_argument("--salida", help="ruta del .docx (por defecto, en la raiz del repo)")
    fid = sub.add_parser(
        "fidelidad", help="camino de fidelidad: material ETIQUETADO de un mes ya visto (ADR-0036)"
    )
    fid_sub = fid.add_subparsers(dest="fidelidad_cmd", required=True)
    fd_build = fid_sub.add_parser(
        "build", help="genera knowledge/cases/fidelidad/<artefacto>/ (no sobreescribe)"
    )
    fd_build.add_argument("--artefacto", required=True, help="id sin fecha, p. ej. eurusd-2026-09")
    fd_build.add_argument("--seed", required=True, type=int)
    fd_check = fid_sub.add_parser("check", help="recompone el artefacto y compara byte a byte")
    fd_check.add_argument("--artefacto", required=True)
    fd_anclar = fid_sub.add_parser("anclar", help="declara el ancla (sha de blob) del artefacto")
    fd_anclar.add_argument("--artefacto", required=True)
    fd_anclar.add_argument(
        "--reanclar",
        action="store_true",
        help="el artefacto cambio a proposito y se vuelve a anclar (acto explicito)",
    )
    motor = sub.add_parser("motor", help="el motor y su arnes (ADR-0030, ADR-0048)")
    motor_sub = motor.add_subparsers(dest="motor_cmd", required=True)
    mt_arnes = motor_sub.add_parser(
        "arnes", help="corre el motor sobre CONSTRUCCION y escribe el informe del arnes"
    )
    mt_arnes.add_argument("--salida", required=True, help="fichero del informe")
    mt_arnes.add_argument(
        "--meses", help="AAAA-MM separados por comas; por defecto, los de construccion"
    )
    mt_arnes.add_argument(
        "--tracemalloc",
        action="store_true",
        help="mide ademas con tracemalloc lo que asigna Python; CARO en tiempo y en memoria: por "
        "defecto solo se da el pico del proceso",
    )
    _opciones_simulacion(mt_arnes)
    _opciones_diagnostico(mt_arnes)
    # ADR-0070: el comando lee del propio parser que opciones uso la corrida
    mt_arnes.set_defaults(parser_de_la_corrida=mt_arnes)
    mt_visor = motor_sub.add_parser(
        "visor",
        help="una pagina HTML por dia de CONSTRUCCION para depurar reglas: trader, bot y por que",
    )
    que = mt_visor.add_mutually_exclusive_group(required=True)
    que.add_argument("--caso", help="id del caso dev (caso-...-AAAA-MM-DD)")
    que.add_argument(
        "--todos", action="store_true", help="todos los dias de construccion, con indice"
    )
    mt_visor.add_argument(
        "--meses", help="con --todos: AAAA-MM separados por comas; por defecto, construccion"
    )
    mt_visor.add_argument(
        "--salida",
        default=None,
        help="carpeta de salida; por defecto data/visor (ignorada por git, no se comitea)",
    )
    mt_visor.add_argument(
        "--hasta",
        default=None,
        help="con --caso: HH:MM local; la vista se recorta a ese instante (sin mirar al futuro)",
    )
    _opciones_simulacion(mt_visor)
    _opciones_diagnostico(mt_visor)
    mt_dec = motor_sub.add_parser(
        "decisiones",
        help="DIAGNOSTICO de construccion: la bitacora de decisiones del motor y la ablacion de "
        "reglas VIGENTE; no da veredicto ni habilita medir",
    )
    mt_dec.add_argument(
        "--carpeta",
        required=True,
        help="carpeta de salida, dentro de data/ (ignorada por git); los ficheros llevan "
        "DIAGNOSTICO en el nombre y en cada linea",
    )
    mt_dec.add_argument(
        "--meses", help="AAAA-MM separados por comas; por defecto, los de construccion"
    )
    mt_dec.add_argument(
        "--bitacora", help="dias AAAA-MM-DD separados por comas: su bitacora de decisiones"
    )
    abl = mt_dec.add_mutually_exclusive_group()
    abl.add_argument("--ablacion", help="ids de reglas VIGENTE separados por comas, una a una")
    abl.add_argument(
        "--ablacion-vigentes", action="store_true", help="todas las VIGENTE, una a una"
    )
    mt_lam = motor_sub.add_parser(
        "laminas",
        help="DIAGNOSTICO de construccion: las laminas del bot (H4, M15 y M1 con la sustentacion) "
        "de las sesiones pedidas, fuera del repositorio; para el bloque de dias de la sesion "
        "(ADR-0093)",
    )
    mt_lam.add_argument(
        "--sesiones",
        required=True,
        help="dia:sesion separados por comas (AAAA-MM-DD:nombre de la sesion de los datos)",
    )
    mt_lam.add_argument(
        "--salida",
        required=True,
        help="carpeta de salida FUERA del repositorio, inexistente o vacia (no se pisa)",
    )
    casos = sub.add_parser(
        "casos", help="la biblioteca de casos: el detalle por operacion del trader (F14a)"
    )
    casos_sub = casos.add_subparsers(dest="casos_cmd", required=True)
    cs_ing = casos_sub.add_parser(
        "ingerir", help="escribe los casos de los dias INGERIBLES (derivados, no elegidos)"
    )
    cs_ing.add_argument("--material", required=True, help="el xlsx del backtest del trader")
    cs_ing.add_argument("--fecha", required=True, help="AAAA-MM-DD en que se ingiere")
    cs_ing.add_argument(
        "--artefacto",
        help="los `fidelidad-dev` de un artefacto de fidelidad sorteado y anclado (ADR-0046 §7)",
    )
    casos_sub.add_parser(
        "check", help="comprueba la forma de los casos y que ninguno este reservado"
    )
    cs_visto = casos_sub.add_parser(
        "visto", help="construye y ancla el reparto dev-visto de un mes ya visto (ADR-0042)"
    )
    cs_visto.add_argument("--mes", required=True, help="AAAA-MM")
    kb = sub.add_parser("kb", help="busqueda de desarrollo sobre la base de conocimiento (F08)")
    kb_sub = kb.add_subparsers(dest="kb_cmd", required=True)
    find = kb_sub.add_parser("find", help="por texto: AND de tokens, --frase o --prefijo")
    find.add_argument("texto")
    find.add_argument("--video")
    find.add_argument("--tema", help="raiz o tema completo; implica --solo evidencia")
    find.add_argument("--desde", help="h:mm:ss[.d] (exige --video)")
    find.add_argument("--hasta", help="h:mm:ss[.d] (exige --video)")
    find.add_argument("--solo", choices=["evidencia", "cruda"])
    find.add_argument("--frase", action="store_true", help="secuencia exacta con comodin [...]")
    find.add_argument("--prefijo", action="store_true", help="cada termino casa por inicio")
    find.add_argument(
        "--top", type=int, help="corta por el orden temporal (sin limite por defecto)"
    )
    find.add_argument(
        "--contexto", action="store_true", help="texto completo y afirmacion/corregida"
    )
    find.add_argument("--json", action="store_true")
    find.add_argument(
        "--crudo",
        action="store_true",
        help=AYUDA_CRUDO,
    )
    at = kb_sub.add_parser("at", help="todo lo que ocurre en un instante de un video")
    at.add_argument("--video", required=True)
    at.add_argument("--t", required=True, help="h:mm:ss[.d]")
    at.add_argument("--margen-s", dest="margen_s", type=float, default=10.0, help="0-120")
    at.add_argument("--contexto", action="store_true")
    at.add_argument("--json", action="store_true")
    at.add_argument(
        "--crudo",
        action="store_true",
        help=AYUDA_CRUDO,
    )
    prop = ev_sub.add_parser("propose", help="esqueleto de propuesta o --check de una rellena")
    prop.add_argument("--video")
    prop.add_argument("--t0")
    prop.add_argument("--t1")
    prop.add_argument("--modelo", default="pendiente", help="quien rellena la propuesta")
    prop.add_argument("--proponente", default="llm", choices=["llm", "humano"])
    prop.add_argument("--tema-buscado", dest="tema_buscado", action="append")
    prop.add_argument("--salida", help="ruta del fichero (por defecto knowledge/_proposals/)")
    prop.add_argument("--check", help="fichero de propuesta rellena a comprobar y sellar")
    acc = ev_sub.add_parser("accept", help="crea la evidencia de un item propuesto")
    acc.add_argument("--propuesta", required=True)
    acc.add_argument("--item", required=True, type=int)
    acc.add_argument("--revisado-por", required=True, dest="revisado_por")
    acc.add_argument(
        "--metodo",
        required=True,
        choices=["cruda_leida", "audio_oido", "fotograma_visto"],
        help="como reviso la persona",
    )
    acc.add_argument("--notas")
    rej = ev_sub.add_parser("reject", help="anota el rechazo de un item propuesto")
    rej.add_argument("--propuesta", required=True)
    rej.add_argument("--item", required=True, type=int)
    rej.add_argument("--motivo", required=True)
    rej.add_argument("--decidido-por", required=True, dest="decidido_por")
    lst = ev_sub.add_parser("list", help="tabla estable de items (id, video, t0, tipo, tema)")
    lst.add_argument("--video")
    lst.add_argument("--tema")
    fb = sub.add_parser("feedback", help="registros del trader")
    sp = sub.add_parser("spec", help="la especificacion ejecutable (F11)")
    sp_sub = sp.add_subparsers(dest="spec_cmd", required=True)
    sp_sub.add_parser("status", help="con que corre el bot y que sigue en revision")
    sp_sub.add_parser("check", help="comprueba que la spec no se contradice (F12)")
    spd = sp_sub.add_parser("docs", help="la spec legible, generada desde knowledge/spec/ (F13)")
    spd.add_argument("--escribir", action="store_true", help="regenera los documentos")
    spm = sp_sub.add_parser("manifest", help="comprueba el hash de la spec")
    spm.add_argument("--escribir", action="store_true", help="regenera el hash")
    fb_sub = fb.add_subparsers(dest="feedback_cmd", required=True)
    fbn = fb_sub.add_parser("new", help="crea un registro de feedback con id calculado")
    fbn.add_argument("--sesion", required=True, help="AAAA-MM-DD-sesion-NN")
    fbn.add_argument("--fecha", required=True)
    fbn.add_argument("--medio", required=True, choices=["replay", "audio", "video", "escrito"])
    fbn.add_argument("--grabacion", help="ruta en el corpus (obligatoria salvo escrito)")
    fbn.add_argument("--t0")
    fbn.add_argument("--t1")
    fbn.add_argument("--objetivo-tipo", required=True, dest="objetivo_tipo")
    fbn.add_argument("--objetivo-id", required=True, dest="objetivo_id")
    fbn.add_argument("--accion", required=True)
    fbn.add_argument("--respuesta", required=True, help="respuesta literal del trader")
    fbn.add_argument("--valor", help="valor resultante")
    fbn.add_argument(
        "--valor-canonico",
        dest="valor_canonico",
        help="el mismo valor en el tipo que espera el registro (F11): '0,8' -> '0.8'",
    )
    fbn.add_argument("--registrado-por", required=True, dest="registrado_por")
    fbn.add_argument(
        "--recibido-el",
        dest="recibido_el",
        help=(
            "AAAA-MM-DD en que llego la RESPUESTA (`fecha` es la de la sesion, o sea la de la "
            "pregunta). Obligatorio desde la sesion del 2026-09-13"
        ),
    )
    fbn.add_argument(
        "--procedencia",
        choices=PROCEDENCIAS,
        help="por donde llego la respuesta. Obligatorio desde la sesion del 2026-09-13",
    )
    fbn.add_argument("--supersede")
    fbn.add_argument("--notas")
    fbt = fb_sub.add_parser("trace", help="cadena de feedback de un objeto")
    fbt.add_argument("identificador")
    fbp = fb_sub.add_parser("pending", help="lo que el trader dijo y todavia no esta reflejado")
    fbp.add_argument("--todos", action="store_true", help="ensena tambien los ya reflejados")
    fba = fb_sub.add_parser("apply", help="lleva los valores de una sesion al registro (F11)")
    fba.add_argument("--sesion", required=True, help="AAAA-MM-DD-sesion-NN")
    fba.add_argument("--check", action="store_true", help="solo lista lo que haria; no escribe")
    datos = sub.add_parser("data", help="datasets de velas congelados (F15)")
    datos_sub = datos.add_subparsers(dest="data_cmd", required=True)
    dl = datos_sub.add_parser("download", help="descarga M1 por dias y congela un dataset")
    dl.add_argument("--dataset", required=True, help="nombre (el id anade -hash8)")
    dl.add_argument("--simbolo", required=True, help="simbolo del proveedor (mayusculas)")
    dl.add_argument("--escala", required=True, type=int, help="puntos por unidad de precio")
    dl.add_argument("--desde", required=True, help="AAAA-MM-DD")
    dl.add_argument("--hasta", required=True, help="AAAA-MM-DD (anterior a hoy)")
    dl.add_argument("--reemplaza-a", dest="reemplaza_a", help="dataset_id que este sustituye")
    dc = datos_sub.add_parser("check", help="compara un dataset con el disco")
    dc.add_argument("--dataset", required=True, help="dataset_id o nombre")
    dc.add_argument("--hashes", action="store_true", help="verificar tambien SHA-256")
    dt = datos_sub.add_parser(
        "download-ticks",
        help="descarga ticks por horas (streaming) y congela un dataset; solo construccion",
    )
    dt.add_argument("--dataset", required=True, help="nombre (el id anade -hash8)")
    dt.add_argument("--simbolo", required=True, help="simbolo del proveedor (mayusculas)")
    dt.add_argument("--escala", required=True, type=int, help="puntos por unidad de precio")
    dt.add_argument("--desde", required=True, help="AAAA-MM-DD")
    dt.add_argument("--hasta", required=True, help="AAAA-MM-DD (anterior a hoy)")
    dt.add_argument(
        "--solo-dias-dev",
        dest="solo_dias_dev",
        action="store_true",
        help="solo los dias dev de construccion del rango (por la compuerta del arnes)",
    )
    dt.add_argument("--horas", help="HH-HH, horas UTC inclusivas de cada dia (por defecto 00-23)")
    dt.add_argument(
        "--pausa", type=float, default=2.0, help="segundos entre peticiones reales al servidor"
    )
    dtc = datos_sub.add_parser("check-ticks", help="compara un dataset de ticks con el disco")
    dtc.add_argument("--dataset", required=True, help="dataset_id o nombre")
    dtc.add_argument("--hashes", action="store_true", help="verificar tambien SHA-256")
    da = datos_sub.add_parser("aggregate", help="agrega M1 con anclaje de reloj de pared")
    da.add_argument("--dataset", required=True, help="dataset_id o nombre")
    da.add_argument("--periodo", required=True, type=int, help="minutos (divisor de 1440)")
    da.add_argument("--anclaje", required=True, help="'HH:MM Zona/IANA' (A-9 sigue abierta)")
    da.add_argument("--desde", help="AAAA-MM-DD (dia UTC inclusive)")
    da.add_argument("--hasta", help="AAAA-MM-DD (dia UTC inclusive)")
    da.add_argument("--salida", help="fichero CSV; sin el, escribe en la salida estandar")
    da.add_argument(
        "--incluir-incompletas",
        dest="incluir_incompletas",
        action="store_true",
        help="no omitir las velas de borde sin cerrar",
    )
    conf = sub.add_parser("config", help="ajustes de entorno")
    conf_sub = conf.add_subparsers(dest="config_cmd", required=True)
    conf_sub.add_parser("validate", help="comprueba config/settings*.toml contra el registro")
    return parser


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):  # consolas Windows en cp1252 y con CRLF
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", newline="\n")
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cmd == "state" and args.state_cmd == "check":
        return state_check(args.repo)
    if args.cmd == "knowledge" and args.knowledge_cmd == "validate":
        return knowledge_validate(args.repo)
    if args.cmd == "config" and args.config_cmd == "validate":
        return config_validate(args.repo)
    if args.cmd == "feedback" and args.feedback_cmd == "new":
        return feedback_new(args.repo, args)
    if args.cmd == "feedback" and args.feedback_cmd == "trace":
        return feedback_trace(args.repo, args.identificador)
    if args.cmd == "feedback" and args.feedback_cmd == "pending":
        return feedback_pending(args.repo, args.todos)
    if args.cmd == "spec" and args.spec_cmd == "status":
        return spec_status(args.repo)
    if args.cmd == "spec" and args.spec_cmd == "docs":
        return spec_docs(args.repo, args.escribir)
    if args.cmd == "spec" and args.spec_cmd == "check":
        return spec_check(args.repo)
    if args.cmd == "spec" and args.spec_cmd == "manifest":
        return spec_manifest(args.repo, args.escribir)
    if args.cmd == "feedback" and args.feedback_cmd == "apply":
        return feedback_apply(args.repo, args.sesion, args.check)
    if args.cmd == "evidence" and args.evidence_cmd == "new":
        return evidence_new(args.repo, args)
    if args.cmd == "evidence" and args.evidence_cmd == "contradictions":
        return evidence_contradictions(args.repo)
    if args.cmd == "evidence" and args.evidence_cmd == "propose":
        return evidence_propose(args.repo, args)
    if args.cmd == "evidence" and args.evidence_cmd == "accept":
        return evidence_accept(args.repo, args)
    if args.cmd == "evidence" and args.evidence_cmd == "reject":
        return evidence_reject(args.repo, args)
    if args.cmd == "evidence" and args.evidence_cmd == "list":
        return evidence_list(args.repo, args)
    if args.cmd == "motor" and args.motor_cmd == "arnes":
        return motor_arnes(args.repo, args)
    if args.cmd == "motor" and args.motor_cmd == "visor":
        return motor_visor(args.repo, args)
    if args.cmd == "motor" and args.motor_cmd == "decisiones":
        return motor_decisiones(args.repo, args)
    if args.cmd == "motor" and args.motor_cmd == "laminas":
        return motor_laminas(args.repo, args)
    if args.cmd == "casos" and args.casos_cmd == "ingerir":
        return casos_ingerir(args.repo, args)
    if args.cmd == "casos" and args.casos_cmd == "check":
        return casos_check(args.repo, args)
    if args.cmd == "casos" and args.casos_cmd == "visto":
        return casos_visto(args.repo, args)
    if args.cmd == "fidelidad" and args.fidelidad_cmd == "build":
        return fidelidad_build(args.repo, args)
    if args.cmd == "fidelidad" and args.fidelidad_cmd == "check":
        return fidelidad_check(args.repo, args)
    if args.cmd == "fidelidad" and args.fidelidad_cmd == "anclar":
        return fidelidad_anclar(args.repo, args)
    if args.cmd == "kit" and args.kit_cmd == "build":
        return kit_build(args.repo, args)
    if args.cmd == "kit" and args.kit_cmd == "anclar":
        return kit_anclar(args.repo, args)
    if args.cmd == "kit" and args.kit_cmd == "check":
        return kit_check(args.repo, args)
    if args.cmd == "kit" and args.kit_cmd == "hoja":
        return kit_hoja(args.repo, args)
    if args.cmd == "kit" and args.kit_cmd == "kappa":
        return kit_kappa(args.repo, args)
    if args.cmd == "kb" and args.kb_cmd == "find":
        return kb_find(args.repo, args)
    if args.cmd == "kb" and args.kb_cmd == "at":
        return kb_at(args.repo, args)
    if args.cmd == "corpus" and args.corpus_cmd == "inventory":
        return corpus_inventory(args.repo, args.sin_hash)
    if args.cmd == "corpus" and args.corpus_cmd == "check":
        return corpus_check(args.repo, args.hashes)
    if args.cmd == "corpus" and args.corpus_cmd == "transcribe":
        return corpus_transcribe(args.repo, args)
    if args.cmd == "corpus" and args.corpus_cmd == "glossary" and args.glossary_cmd == "apply":
        return corpus_glossary_apply(args.repo, args)
    if args.cmd == "corpus" and args.corpus_cmd == "transcript" and args.transcript_cmd == "check":
        return corpus_transcript_check(args.repo)
    if args.cmd == "corpus" and args.corpus_cmd == "transcript" and args.transcript_cmd == "show":
        return corpus_transcript_show(args.repo, args)
    if args.cmd == "corpus" and args.corpus_cmd == "frames" and args.frames_cmd == "extract":
        return corpus_frames_extract(args.repo, args)
    if args.cmd == "corpus" and args.corpus_cmd == "frames" and args.frames_cmd == "check":
        return corpus_frames_check(args.repo)
    if args.cmd == "corpus" and args.corpus_cmd == "frames" and args.frames_cmd == "show":
        return corpus_frames_show(args.repo, args)
    if args.cmd == "data" and args.data_cmd == "download":
        return data_download(args.repo, args)
    if args.cmd == "data" and args.data_cmd == "check":
        return data_check(args.repo, args)
    if args.cmd == "data" and args.data_cmd == "download-ticks":
        return data_download_ticks(args.repo, args)
    if args.cmd == "data" and args.data_cmd == "check-ticks":
        return data_check_ticks(args.repo, args)
    if args.cmd == "data" and args.data_cmd == "aggregate":
        return data_aggregate(args.repo, args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
