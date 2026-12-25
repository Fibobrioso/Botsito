"""La guardia de Claude Code: hook `PreToolUse` para Read, Grep, Glob, Bash, PowerShell y Monitor.

Rama `trabajo/guardias-claude` (2026-10-01, docs/validation/GUARDIAS-CLAUDE.md). Es DEFENSA EN
PROFUNDIDAD: la barrera principal sigue siendo el codigo (`botsito.cases.holdout`, la compuerta del
arnes, el lector de libros), que esta guardia no toca. Lo que vigila es lo que el codigo no ve: lo
que la SESION abre directamente con sus herramientas.

Dos familias de reglas:

1. EL CONTENIDO PROTEGIDO no se lee (CLAUDE.md, «Que se puede mirar y que no», punto 3). Se puede
   contar, medir y hashear -stat, tamano, sha256, `botsito corpus inventory`-, pero no abrir; y
   desde `trabajo/guardia-g1` (ADR-0088) los nombres de dentro de `knowledge/cases/holdout/{1,2,3}`
   tampoco se listan: un listado que llega dentro, directo, recursivo o por un comodin, se niega
   (`_lista_nombres_del_holdout`, `_patron_lista_el_holdout`); el recuento pasa:
   - `knowledge/cases/holdout/{1,2,3}/`, salvo su README;
   - los libros del trader (xlsx, csv...) de un mes que no sea de DESARROLLO legible -enero, abril,
     julio y agosto de 2026, y enero de 2024 por ADR-0100, y solo mientras ninguno tenga un dia
     reservado-; por mes, porque un agregado no se trocea por dia (ADR-0037);
   - los de NAS100 (ADR-0102), que se reconocen por la marca en el nombre y tienen su propia lista,
     `MESES_LEGIBLES_NAS100`; y enero de 2024 fuera de `Backtest enero 2024`, porque un libro de
     NAS100 sin marca se llama igual que el de EURUSD (`trabajo/guardia-bloquea`);
   - toda imagen del material adicional: puede ser una captura de Analytics (ADR-0038);
   - todo lo que haya en una carpeta `Backtest <mes> <ano>` de un mes no legible (marzo, recibido
     SIN ABRIR: docs/validation/REGISTRO-MARZO.md); si es de 2024 o de NAS100, tambien fuera del
     material y del repo; y un libro o un video suelto con la marca de NAS100 en su nombre o en
     una de sus carpetas;
   - las hojas de las sesiones (`Sesiones/`), que traen las etiquetas del trader;
   - las transcripciones crudas de las sesiones con el trader en cuarentena
     (`scripts/transcribir_sesion.py`: «ninguna persona ni ningun modelo lee la cruda») y todo
     `*cruda-NO-LEER*`, este donde este; y los comandos de la CLI que las imprimen;
   - un fichero de `knowledge/cases/` o `data/visor/` con el id de un caso reservado en el nombre,
     y un registro de feedback que etiquete un caso reservado.
   Los casos reservados se leen de los `particiones.yaml` commiteados con la misma regla que
   `casos_reservados` (`tests/unit/test_guardia_claude.py` compara las dos).
   Desde `trabajo/guardia-alias` (2026-10-24) toda ruta se compara en su forma CANONICA
   (`_canonica`, dentro de `_absoluta`): sin `\\\\?\\`, `//?/` ni UNC a la propia maquina, y con
   `realpath` (8.3, puntos y espacios finales, enlaces y uniones); lo que no se puede canonizar se
   niega (`R_ALIAS`); un lector recursivo sobre una carpeta que CONTIENE la raiz se decide como
   sobre la raiz; y PowerShell resuelve `$env:`, `$HOME` y `$PWD`.

2. LAS OPERACIONES PROHIBIDAS: `--no-verify`, `push --force`, borrar o mover tags, borrar una
   referencia remota que no sea una rama `trabajo/`, `feature/` o `fix/` (`trabajo/dieta-y-skills`:
   la `fix/<rama>` de la CI de Linux se borra al cerrar), `cherry-pick` y `rebase`, `rm -rf`
   sobre `data/`, `corpus/` o `knowledge/`, `make check` sin la salida a un fichero, un heredoc
   sin comillas con `\\` dentro y, en `main`, `git add -A`, `commit -a`, `revert` y
   `reset --hard`, y `branch -D` en cualquier rama.

3. LO QUE SE EJECUTA ES LO QUE SE LEYO (`trabajo/guion-mismo-comando`, 2026-10-07): toda ejecucion
   -un guion, codigo en linea, un heredoc, `make`, `pytest`, `botsito`, lo que lanza `find -exec`
   o un alias de git- pasa por UNA funcion, `exigir_ejecucion_verificable`, que niega por defecto:
   el guion tiene que existir y leerse al inspeccionar, y en el mismo comando solo puede ir antes
   o a la vez lo de una lista cerrada (`cd`, asignaciones literales, `export`, `set -e/-u/-o
   pipefail`, y detras, en la tuberia, filtros que no escriben). En PowerShell, ninguna ejecucion.
   EXCEPCION declarada (`trabajo/guardia-ffmpeg`, 2026-10-22): `ffprobe` y `ffmpeg` en Bash no
   pasan por esa funcion sino por `_analizar_ffmpeg`, con su regla `R_FFMPEG`: solo cuatro formas
   de LISTA CERRADA sobre un video que no se protege -ffprobe de metadatos, ffmpeg que mide
   silencios o volumen con la salida nula y ffmpeg que extrae el audio a un fichero FUERA del
   repositorio-, cada entrada por `motivo_fichero` (por su texto, resuelta y sin los puntos o
   espacios finales que Windows quita) y un contenedor de video por su extension y sus bytes
   magicos (una lista HLS o `ffconcat` nombra otros ficheros), sin sustituciones ni redirecciones
   de entrada, y todo lo demas negado. Lo que va antes y a la vez en el mismo comando se exige
   igual que en el resto de la familia 3 (`_exigir_lo_de_antes`, `_exigir_lo_de_a_la_vez`); lo que
   se deja es leer un guion.

4. NO SE ESPERA A LA CI CON UNA CONSULTA REPETIDA (`trabajo/guardia-ci`, 2026-10-23,
   docs/validation/GUARDIA-CI.md): una consulta de CI y una espera en el mismo comando, `gh run
   watch` y toda consulta desde codigo se niegan con `R_ESPERA_CI`; la consulta suelta pasa (la
   seccion «esperar a la CI»). Desde la misma rama `Monitor`, que ejecuta un comando de shell, se
   decide como Bash, y una entrada suya que no se reconoce se niega (`R_MONITOR`).

Un comando que no se puede decidir con seguridad -una ruta construida al ejecutarse, `eval`, un
`xargs` que lee contenido, una comilla ANSI-C `$'...'` con escapes- SE BLOQUEA si podria llegar a
material protegido, y el mensaje dice como reescribirlo. Un fallo interno de la guardia BLOQUEA
siempre, mencione o no material sensible, y un evento que no se entiende tambien
(`trabajo/guardia-bloquea`, docs/validation/GUARDIA-BLOQUEA.md); lo que ni siquiera llega a salir
con 2 -no arranca, muere o agota su plazo- lo bloquea `"onFailure": "block"` de
`.claude/settings.json`.

Sin dependencias: solo la biblioteca estandar, porque corre con el Python del sistema y no con el
entorno del proyecto. Contrato con Claude Code: lee el JSON del evento por stdin; sale con 0 para
dejar pasar y con 2, y el motivo por stderr, para bloquear.
"""

from __future__ import annotations

import ast
import contextlib
import glob as globmod
import io
import json
import os
import re
import socket
import subprocess
import sys
import tokenize
import unicodedata
import urllib.parse
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import NoReturn

RAIZ = Path(__file__).resolve().parents[2]

# ------------------------------------------------------------------------------------ las reglas
# Cada bloqueo cita la regla que lo manda. Las de material, CLAUDE.md punto 3 y su ADR.
R_HOLDOUT = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: `knowledge/cases/holdout/**` esta "
    "PROHIBIDO sin pasar por la puerta de ADR-0033 (`botsito.cases.holdout`)"
)
R_LIBRO = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: el detalle por operacion de los dias "
    "reservados y todo AGREGADO sobre un rango con un dia reservado no se leen (ADR-0021 §1, "
    "ADR-0037); solo enero, abril, julio y agosto de 2026, y enero de 2024 por ADR-0100, son "
    "material de DESARROLLO. Las filas `dev` se "
    "leen por el codigo (`botsito casos ingerir`, `scripts/huso_por_velas.py`), no abriendo el "
    "libro"
)
R_SIN_ABRIR = (
    "CLAUDE.md, «Lo minimo para fijar el universo»: la columna de fechas la lee Aleks (ADR-0072), "
    "una vez y antes del sorteo; un mes sin sortear no lo abre la sesion "
    "(docs/runbooks/ENTRADA-MARZO.md, PARADAS 0 y A; docs/validation/REGISTRO-MARZO.md). Si es del "
    "backtest en NAS100 (ADR-0102), su carpeta se llama `Backtest NAS100 <mes> <ano>`"
)
R_NAS100 = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: los meses del backtest en NAS100 "
    "(ADR-0102) se leen solo desde su rama de entrada, que los anade a `MESES_LEGIBLES_NAS100` "
    "(.claude/hooks/guardia.py). Su carpeta se llama `Backtest NAS100 <mes> <ano>`. Enero de 2024 "
    "sin esa marca se lee solo en `Backtest enero 2024`, la carpeta de EURUSD que ya entro "
    "(ADR-0100)"
)
R_CAPTURA = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: las capturas de Analytics de FX Replay, "
    "EN BLOQUE y de cualquier mes; una imagen del material adicional no se abre para ver que es "
    "(ADR-0038)"
)
R_HOJA = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: la hoja de una sesion trae las etiquetas "
    "del trader, tambien las de los casos reservados"
)
R_CUARENTENA = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3, y `scripts/transcribir_sesion.py`: la "
    "cruda de una sesion con el trader no la lee ninguna persona ni ningun modelo; solo la version "
    "FILTRADA"
)
R_TRAMO = (
    "CLAUDE.md, «Las guardias de Claude Code»: los tramos no citables "
    "(`knowledge/corpus/tramos_no_citables.yaml`) de un video que no esta en cuarentena no se "
    "leen; la cruda de v6 queda exenta de la cuarentena SOLO con sus tramos bloqueados (decision "
    "del consultor del 2026-10-01)"
)
R_CASO = (
    "CLAUDE.md, «Que se puede mirar y que no», punto 3: un caso de una particion reservada "
    "(`casos_reservados`, `casos_ocultos`) no se lee sin la puerta de ADR-0033"
)
R_NO_VERIFY = (
    "CLAUDE.md, «main no se toca»: «Ningun commit sin el sello de `make check`, y NUNCA "
    "`--no-verify`»"
)
R_CHERRY = (
    "CLAUDE.md, «main no se toca»: «`cherry-pick` y `rebase` no pasan por `pre-commit`: no se "
    "usan para meter trabajo»"
)
R_FORCE = (
    "encargo de `trabajo/guardias-claude` y CLAUDE.md, «main no se toca» (`main` y el tag en un "
    "push atomico): no se reescribe historia publicada"
)
R_TAG = (
    "encargo de `trabajo/guardias-claude`: un tag `stable/*` es el ancla de un estado citado en "
    "PROJECT_STATE y en la trazabilidad (`historial.ANCLA_FUENTE`); no se borra ni se mueve"
)
R_RM = (
    "CLAUDE.md, «Regimenes de cambio»: `data/`, `corpus/` y `knowledge/` guardan material "
    "inmutable o que no esta en git"
)
R_DEVNULL = (
    "CLAUDE.md, «Trampas medidas»: «`make check` con la salida a un FICHERO, nunca a `/dev/null`»; "
    "la forma es `make check > make-check.log 2>&1`"
)
R_HEREDOC = (
    "CLAUDE.md, «Trampas medidas»: «Los regex se escriben con Write, nunca dentro de un heredoc "
    "con delimitador sin comillas» (`\\b` se vuelve BACKSPACE)"
)
R_ADD_A = (
    "docs/runbooks/RITUAL.md, correccion 4: «`git add PROJECT_STATE.md`, NUNCA `git add -A`»; en "
    "`main` se estadia nombrando el fichero"
)
R_BRANCH_D = (
    "docs/runbooks/RITUAL.md: «`-d` y no `-D`: si git se niega, es que algo no esta fusionado»"
)
R_REVERT = "docs/runbooks/RITUAL.md, «Si la CI sale roja»: «No se revierte `main`»"
R_ALIAS = (
    "respuesta del consultor a la PARADA 1 de `trabajo/guardia-alias` (2026-10-24, "
    "docs/validation/GUARDIA-ALIAS.md): toda ruta se compara en su forma CANONICA (`_canonica`), "
    "lo que no se puede canonizar se niega, y en PowerShell una variable que no se resuelve "
    "delante de un lector se niega"
)
R_FICHERO_OCULTO = (
    "ordenes del consultor del 2026-10-01 (`trabajo/cuarentena-por-defecto`): un fichero del "
    "repositorio que copia texto que hoy se oculta (sesion en cuarentena, tramo no citable o "
    "material reservado o sin sortear) no se lee: las propuestas de `knowledge/_proposals/` con "
    "segmentos ocultos y las salidas de medicion que ya no se reproducen. La lista la calcula "
    "`botsito.corpus.cuarentena` (`.claude/hooks/ficheros_con_ocultos.txt`)"
)
R_CRUDO = (
    "encargo de `trabajo/cuarentena-por-defecto`: los comandos que ensenan el corpus lo filtran "
    "por defecto (cuarentena de sesiones, tramos no citables y material reservado o sin sortear), "
    "y `--crudo` -o `crudo=True` en Python- es SOLO para Aleks, en su propia terminal, nunca para "
    "Claude. Los unicos llamadores de `crudo=True` son los de `AUTORIZADOS` en "
    "`tests/unit/test_cuarentena.py`, cada uno con su motivo, y los tests"
)
# `--cr` es el prefijo mas corto que argparse aceptaria por `--crudo` (abrevia las opciones
# largas); `crudo=` con cualquier valor que no sea False, y la clave "crudo" de un dict.
CRUDO_OPCION = re.compile(r"(?<![\w-])--cr(?:u(?:d(?:o)?)?)?(?![\w-])")
CRUDO_PYTHON = re.compile(r"\bcrudo\s*=\s*(?!False\b)\S|[\"']crudo[\"']\s*:")
# Lo que la regla deja pasar sin mirar: `make check` y `pytest` sin argumentos (orden del
# consultor).
# `make check` solo con su redireccion a un fichero: con cualquier otro argumento se mira
# (revisor de esta rama, A2).
SIN_MIRAR_CRUDO = re.compile(
    r"\s*(?:uv\s+run\s+)?(?:make\s+check(?:\s*>\s*[\w./\\-]+(?:\s+2>&1)?)?|pytest)\s*"
)


def exigir_sin_crudo(texto: str, donde: str, es_python: bool | None = None) -> None:
    """Bloquea la opcion que pide el corpus sin filtrar: `--crudo` en cualquier texto, y su
    equivalente en Python por su FORMA (`_pide_la_opcion`).

    Por que (`trabajo/guardia-g1`, K1; respuesta del consultor a la PARADA, punto 2): el regex de
    la PALABRA (`CRUDO_PYTHON`) casaba con una variable local de ese nombre (`scripts/
    leer_demo_ftmo.py`, DEMO-EJECUCION-1.md §3.3) y con el patron de un `grep` (GUARDIA-G1.md §1.a).
    Ahora: en el texto de un comando de Bash o PowerShell (`es_python` None) solo cuenta la opcion
    de la CLI; el codigo que ese comando ejecute pasa por `analizar_codigo`, donde la forma de
    Python significa algo. En codigo Python que se parsea, el arbol; si no se parsea, o no es
    Python, el regex de antes (negar por defecto)."""
    if SIN_MIRAR_CRUDO.fullmatch(texto):
        return
    error = BloqueoError(f"{donde} pide el corpus SIN FILTRAR.\nRegla: {R_CRUDO}.")
    if _opcion_en_el_texto(texto):
        raise error
    if es_python is None:
        return
    if es_python:
        try:
            arbol = ast.parse(texto)
        except (SyntaxError, ValueError):
            arbol = None
        if arbol is not None:
            # El arbol para el codigo, y el regex de antes para cada CADENA literal: un dato con la
            # clave (`json.loads('{"<opcion>": true}')` que va a `**`) se negaba en `main` y se
            # sigue negando (revisor de esta rama, B4).
            cadenas = (
                c.value
                for c in ast.walk(arbol)
                if isinstance(c, ast.Constant) and isinstance(c.value, str)
            )
            if _pide_la_opcion(arbol) or any(CRUDO_PYTHON.search(c) for c in cadenas):
                raise error
            return
    if CRUDO_PYTHON.search(texto):
        raise error


NOMBRE_DE_LA_OPCION = "crudo"


def _opcion_en_el_texto(texto: str) -> bool:
    """La opcion de la CLI (o la abreviatura que argparse acepta), en cualquier texto."""
    return CRUDO_OPCION.search(texto) is not None


def _es_falso(nodo: ast.expr | None) -> bool:
    return isinstance(nodo, ast.Constant) and nodo.value is False


def _pide_la_opcion(arbol: ast.AST) -> bool:
    """La FORMA de la opcion en un arbol de Python, venga de la funcion que venga (no se sabe si
    llega a una de `cuarentena.py`): un argumento con nombre, una clave de un dict literal (que
    puede ir a `**`), un atributo o un subindice asignados, y `setattr` con ese nombre, con
    cualquier valor que no sea el literal `False`. Una variable suelta con ese nombre no es
    ninguna de estas formas y pasa (K1)."""
    nombre = NOMBRE_DE_LA_OPCION
    for n in ast.walk(arbol):
        if isinstance(n, ast.keyword) and n.arg == nombre and not _es_falso(n.value):
            return True
        if isinstance(n, ast.Dict) and any(
            isinstance(k, ast.Constant) and k.value == nombre and not _es_falso(v)
            for k, v in zip(n.keys, n.values, strict=False)
        ):
            return True
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)) and n.value is not None:
            objetivos = n.targets if isinstance(n, ast.Assign) else [n.target]
            planos = [x for t in objetivos for x in ast.walk(t)]
            for t in planos:
                atributo = isinstance(t, ast.Attribute) and t.attr == nombre
                subindice = (
                    isinstance(t, ast.Subscript)
                    and isinstance(t.slice, ast.Constant)
                    and t.slice.value == nombre
                )
                if (atributo or subindice) and not _es_falso(n.value):
                    return True
        if (
            isinstance(n, ast.Call)
            and isinstance(n.func, ast.Name)
            and n.func.id == "setattr"
            and len(n.args) >= 3
            and isinstance(n.args[1], ast.Constant)
            and n.args[1].value == nombre
            and not _es_falso(n.args[2])
        ):
            return True
    return False


R_LISTADO = (
    "ADR-0088 (`trabajo/guardia-g1`, respuesta del consultor a la PARADA de su fase 0, punto 0): "
    "listar los nombres de dentro de `knowledge/cases/holdout/{1,2,3}` no es abrir (ADR-0021 §1, "
    "ADR-0033 §1), pero es una exposicion de proceso que la sesion no hace: se cuenta, no se "
    "imprime"
)
COMO_LISTAR = (
    "Como reescribirlo: rutas LITERALES que no lo contengan (`git ls-files knowledge/cases/dev "
    "knowledge/cases/kit`, `find src tests -name ...`), o el recuento (la tuberia acabada en "
    "`wc -l` o en `grep -c`)."
)


R_BORRAR_REMOTO = (
    "docs/runbooks/RITUAL.md: la rama remota `fix/<rama>` de la CI de Linux se borra al final del "
    "ritual; un `git push` solo borra ramas `trabajo/`, `feature/` o `fix/` nombradas una a una, "
    "nunca `main` ni un tag (encargo de `trabajo/dieta-y-skills`)"
)

# `trabajo/guardia-enlaces` (revisor, B3): una carpeta de FUERA de la raiz se recorre para saber
# que alcanza un lector recursivo o si lleva debajo una copia del holdout; el hook tiene 30 s
# (`.claude/settings.json`). Pasado el tope de entradas, se niega: negar de mas no abre nada.
LIMITE_DEL_RECORRIDO = 20000
R_RECORRIDO = (
    "`trabajo/guardia-enlaces` (D1, por estructura): la carpeta de fuera del repositorio tiene mas "
    f"de {LIMITE_DEL_RECORRIDO} entradas y la guardia no puede saber a tiempo si lleva una copia "
    "del material protegido; dale una ruta mas estrecha"
)

COMO_REESCRIBIR = (
    "Como reescribirlo: rutas LITERALES, sin `$VAR`, `$(...)`, `eval` ni `xargs` delante de un "
    "lector; un fichero, con la herramienta Read; y para el material protegido solo medir o "
    "hashear un fichero NOMBRADO (`stat`, `wc -c`, `sha256sum`), contar (`| wc -l`) o "
    "`uv run botsito corpus inventory`: los nombres de dentro del holdout no se listan (ADR-0088)."
)

# ---------------------------------------------------------------------- lo que se lee del repo
# Las formas que la guardia no sigue se NIEGAN, no se siguen (`trabajo/conectores-y-decimales`, D3;
# huecos 9 y 10 de GUARDIA-BLOQUEA.md §8). Cada mensaje dice cual usar.
R_FORMAS = (
    "docs/validation/CONECTORES-Y-DECIMALES.md, D3: una forma de comando que la guardia no sabe "
    "seguir se niega, porque decidiria sobre una ruta que no es la que se abre"
)
COMO_CD = (
    "Como reescribirlo: sin `cd`, con la ruta entera (`git -C <carpeta>` para git); o `cd` a una "
    "carpeta literal que exista; o, si la crea el mismo comando, todo lo de detras unido con `&&`."
)

PARTICIONES_RESERVADAS = (
    "holdout-1",
    "holdout-2",
    "holdout-3",
    "fidelidad-1",
    "fidelidad-2",
    "fidelidad-3",
)
DIRECTORIOS_DE_REPARTO = (
    "knowledge/cases/kit",
    "knowledge/cases/fidelidad",
    "knowledge/cases/visto",
)
# Material de DESARROLLO (CLAUDE.md): legible solo mientras ninguno de sus dias este reservado:
# enero, abril, julio y agosto de 2026, y enero de 2024 por ADR-0100.
# Julio de 2026, desde `trabajo/entrada-julio` (decision del consultor del 2026-10-12): material de
# construccion, visto y sin ningun dia en una particion. Sus imagenes siguen sin abrirse
# (R_CAPTURA).
# Enero de 2024, desde `trabajo/entrada-enero-2024`: construcción para la premisa por ADR-0100 §2;
# no es `construccion` de criterio_fidelidad.yaml.
MESES_DE_DESARROLLO = ("2026-01", "2026-04", "2026-07", "2026-08", "2024-01")
# Los libros de NAS100 (ADR-0102) no usan la lista de arriba, que no distingue el mercado: la suya
# empieza VACIA y cada rama de entrada anade SOLO su mes (ADR-0100 §2, recuadro de
# `trabajo/guardia-bloquea`). La marca, con separador, solo si no es la cola de una palabra
# (`ventanas 100` no lo es); pegada, siempre: negar de mas no abre nada. `ustec`, solo si empieza o
# acaba palabra (`AjusteCostes` no lo es).
MESES_LEGIBLES_NAS100: tuple[str, ...] = ()
_NAS100 = re.compile(
    r"(?:(?<![a-z])|(?<=backtest))(?:nasd?|us)[^a-z0-9/]{1,3}100(?!\d)"
    r"|(?:(?<![a-z])|(?<=backtest))us[^a-z0-9/]{1,3}tech(?![a-z])"
    r"|nasd?100|us100(?!\d)|nasdaq|(?<![a-z])ustec|ustec(?![a-z])|usatech|ndx"
    r"|nsdq|(?<![a-z])ndq(?![a-z])|(?<![a-z0-9])m?nq(?:100|\d{4}|1!)?(?![a-z0-9])"
)
_BACKTEST = re.compile(r"back[\s_.-]?test")
# Los meses como los puede decir un nombre: en letras, tambien abreviados o en ingles los de la
# premisa, y en cifras solo si son de 2024. Sin año, cuentan como de 2024.
_MESES_DICHOS = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7,
    "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
    "ene": 1, "jan": 1, "january": 1, "abr": 4, "apr": 4, "april": 4, "jul": 7, "july": 7,
    "ago": 8, "aug": 8, "august": 8,
}  # fmt: skip
_MES_EN_LETRAS = r"(?<![a-z])(" + "|".join(_MESES_DICHOS) + r")(?![a-z])"
_MES_DICHO = re.compile(_MES_EN_LETRAS + r"(?:\D{0,6}(20\d\d)(?!\d))?")
_MES_EN_CIFRAS = re.compile(
    r"(?<!\d)2024[-_.]?(0[1-9]|1[0-2])(?:[-_.]?[0-3]\d(?:\d{4}(?:\d\d)?)?)?(?!\d)"
    r"|(?<!\d)2024[-_. ](0?[1-9]|1[0-2])[-_. ][0-3]?\d(?!\d)"  # `2024-4-10`, `2024 04 10`
    r"|(?<!\d)(?:[0-3]?\d[-_.])?(0?[1-9]|1[0-2])[-_.]2024(?!\d)"
    r"|(?<!\d)[0-3]\d(0[1-9]|1[0-2])2024(?!\d)"
)
# Una fecha entera de otro año no dice de que mes es el libro: es la de grabacion (OBS).
_FECHA_DE_OTRO_ANO = re.compile(
    r"(?<!\d)20(?!24)\d\d[-_. ]?[01]\d[-_. ]?[0-3]\d(?!\d)"
    r"|(?<!\d)[0-3]?\d[-_.][01]?\d[-_.]20(?!24)\d\d(?!\d)"
)
# 2024 en el nombre de una carpeta, o `24` detras de un mes si no hay otro año de 4 cifras. Dentro
# de un sello de fecha y hora (`20261222024512`) no es un año.
_DE_2024 = re.compile(
    r"(?<!\d)2024|(?<!\d)\d{4}2024(?!\d)"
    r"|^(?!.*\d{4}).*" + _MES_EN_LETRAS + r"(?:\s+de)?[^a-z0-9]{0,3}24(?![a-z0-9])"
)


def _llano(texto: str) -> str:
    """En minusculas, sin acentos ni caracteres invisibles, y con las formas anchas como las
    corrientes: `Backtést` (tambien en dos caracteres) o `NAS<ancho cero>100` se leen igual."""
    if texto.isascii():
        return texto.lower()
    partes = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in partes if unicodedata.category(c) not in {"Mn", "Cf"}).lower()


def _con_marca(texto: str) -> bool:
    return _NAS100.search(_llano(texto)) is not None


def _carpeta_de_la_premisa(tramo: str) -> bool:
    """Si una carpeta dice ser de un mes de la premisa: `backtest` en su nombre con 2024 o con la
    marca de NAS100 (tambien `Copia de Backtest julio 2024`), o la marca con un mes o con 2024."""
    llano = _llano(tramo)
    de_2024 = _DE_2024.search(llano) is not None
    if _BACKTEST.search(llano):
        return de_2024 or _con_marca(llano)
    return _con_marca(llano) and (de_2024 or _MES_DICHO.search(llano) is not None)


def _meses_dichos(texto: str) -> set[str]:
    """TODOS los meses que dice un nombre, no solo el primero ni solo los que llevan año: cada uno
    tiene que estar abierto para que lo de NAS100 se lea."""
    llano = _FECHA_DE_OTRO_ANO.sub(" ", _llano(texto))
    dichos = {f"{m[2] or 2024}-{_MESES_DICHOS[m[1]]:02d}" for m in _MES_DICHO.finditer(llano)}
    cifras = (next(filter(None, m.groups())) for m in _MES_EN_CIFRAS.finditer(llano))
    return dichos | {f"2024-{int(c):02d}" for c in cifras}


# Lo que un recorrido del repo por los nombres no mira.
_SIN_RECORRER = frozenset({
    ".git", ".venv", "node_modules", "__pycache__", ".mypy_cache", ".ruff_cache",
    ".pytest_cache", ".hypothesis", ".import_linter_cache",
})  # fmt: skip


# Enero de 2024 se lee solo en la carpeta de EURUSD que ya entro. Un libro de NAS100 del mismo mes
# guardado sin la marca se llama igual: fuera de esta carpeta se niega.
ENERO_2024 = "2024-01"
CARPETA_DE_ENERO_2024 = "backtest enero 2024"
# Sesiones con el trader (drive_id: null en fuentes.yaml) cuya cruda SI se lee: v6 se transcribio
# y se leyo antes de que existiera la cuarentena, y su dia reservado esta RETIRADO del holdout
# (ADR-0041, docs/validation/V6-FUERA-DEL-HOLDOUT.md). Desde v7 la cruda no se lee.
SESIONES_SIN_CUARENTENA = frozenset({"v6"})
TRAMOS_NO_CITABLES = "knowledge/corpus/tramos_no_citables.yaml"
FICHEROS_OCULTOS = ".claude/hooks/ficheros_con_ocultos.txt"
# Lo que hay en la carpeta de una transcripcion y no es texto: se puede abrir aunque tenga tramos.
SIN_TEXTO = (".wav", ".sha256", ".sha256_video", "huella.txt", "video.sha256")
# Ficheros de una transcripcion que van por segmentos, una linea cada uno: con tramos, se leen
# por trozos (Read con offset y limit) que no los toquen.
POR_LINEAS = ("cruda.jsonl", "corregida.jsonl", "cruda.txt")
ACCIONES_DE_CASO = ("LABEL_CASE", "MARK_FALSE_POSITIVE", "MARK_FALSE_NEGATIVE", "BORDERLINE")

MATERIAL = "corpus/estrategia del trader/material adicional de su operativa"
SESIONES = "corpus/estrategia del trader/sesiones"
TRANSCRIPCIONES = "data/transcripciones"
HOLDOUT = "knowledge/cases/holdout"
RAICES_IGNORADAS = ("corpus", "data")  # fuera de git: ripgrep no entra desde fuera
# Anclajes de estructura de las clases que protegen fichero a fichero (`trabajo/guardia-enlaces`,
# respuesta del consultor a la PARADA final, punto 1): una ruta de fuera que los lleva se decide
# como si estuvieran en la raiz, y las reglas de `_motivo_en_el_sitio` miran cada fichero.
ANCLAJES_POR_FICHERO = ("knowledge/cases/", "data/visor/", "knowledge/feedback/")

EXT_LIBRO = (".xlsx", ".xls", ".xlsm", ".xlsb", ".csv", ".ods", ".tsv")
# D6 de `trabajo/guardia-bloquea`: lo que puede llegar suelto. Los comprimidos, porque Drive y
# WhatsApp entregan asi una carpeta; el audio y los subtitulos, porque son la voz del video.
EXT_SUELTO = (
    *EXT_LIBRO, ".parquet",
    ".mp4", ".mkv", ".mov", ".webm", ".avi", ".m4v", ".wmv", ".mpg", ".mpeg", ".flv", ".3gp",
    ".m4a", ".mp3", ".wav", ".ogg", ".opus", ".aac", ".flac", ".srt", ".vtt",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".tgz",
)  # fmt: skip
EXT_IMAGEN = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".heic")
MESES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "setiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12,
}
_MES = re.compile(r"(?<![a-z])(" + "|".join(MESES) + r")(?![a-z])\D{0,3}(\d{4})?")
_INSTANTE = re.compile(r"^(\d+):(\d{1,2}):(\d{1,2})(?:[.,](\d+))?$")
_CASO = re.compile(r"caso-[a-z0-9]+-(\d{4}-\d{2})-\d{2}")
_ASIGNACION = re.compile(r"^\s+([A-Za-z0-9_.-]+)\s*:\s*['\"]?([A-Za-z0-9_-]+)['\"]?\s*$")


class BloqueoError(Exception):
    """Lo que la guardia rechaza, con el motivo y la regla."""


@dataclass
class Politica:
    """Lo protegido, calculado del repositorio en cada evento (los ficheros son pequenos)."""

    raiz: Path

    @cached_property
    def raiz_norm(self) -> str:
        return _normcase(_canonica(str(self.raiz)))  # canonica, como lo que se compara con ella

    @cached_property
    def reservados(self) -> dict[str, str]:
        """`caso -> particion` de las particiones reservadas, como `casos_reservados`."""
        salida: dict[str, str] = {}
        for directorio in DIRECTORIOS_DE_REPARTO:
            for fichero in sorted((self.raiz / directorio).glob("*/particiones.yaml")):
                dentro = False
                for linea in fichero.read_text(encoding="utf-8").splitlines():
                    if re.match(r"^asignacion\s*:", linea):
                        dentro = True
                        continue
                    if dentro and linea and not linea[0].isspace() and not linea.startswith("#"):
                        dentro = False
                    m = _ASIGNACION.match(linea) if dentro else None
                    if m and m.group(2) in PARTICIONES_RESERVADAS:
                        salida[m.group(1)] = m.group(2)
        return salida

    @cached_property
    def meses_reservados(self) -> frozenset[str]:
        return frozenset(m.group(1) for c in self.reservados if (m := _CASO.search(c.lower())))

    @cached_property
    def meses_legibles(self) -> frozenset[str]:
        return frozenset(m for m in MESES_DE_DESARROLLO if m not in self.meses_reservados)

    @cached_property
    def meses_legibles_nas100(self) -> frozenset[str]:
        return frozenset(m for m in MESES_LEGIBLES_NAS100 if m not in self.meses_reservados)

    @cached_property
    def sesiones_en_cuarentena(self) -> frozenset[str]:
        """Los videos de `fuentes.yaml` con `drive_id: null` (grabaciones de sesion), menos v6."""
        fuentes = self.raiz / "knowledge" / "corpus" / "fuentes.yaml"
        salida: set[str] = set()
        actual: str | None = None
        for linea in fuentes.read_text(encoding="utf-8").splitlines():
            if m := re.match(r"^\s*-\s*video_id:\s*['\"]?(\w+)", linea):
                actual = m.group(1)
            elif re.match(r"^\s*-\s", linea):
                actual = None
            elif actual and re.match(r"^\s*drive_id:\s*null\b", linea):
                salida.add(actual.lower())
        return frozenset(salida - SESIONES_SIN_CUARENTENA)

    @cached_property
    def tramos(self) -> dict[str, list[tuple[int, int]]]:
        """`video -> [(t0_ms, t1_ms)]` de `tramos_no_citables.yaml`."""
        salida: dict[str, list[tuple[int, int]]] = {}
        ruta = self.raiz / TRAMOS_NO_CITABLES
        if not ruta.is_file():
            return salida
        video: str | None = None
        t0: int | None = None
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if m := re.match(r"^\s*-\s*video_id:\s*['\"]?(\w+)", linea):
                video, t0 = m.group(1).lower(), None
            elif video and (m := re.match(r"^\s*t0:\s*['\"]?([\d:.]+)", linea)):
                t0 = a_ms(m.group(1))
            elif video and t0 is not None and (m := re.match(r"^\s*t1:\s*['\"]?([\d:.]+)", linea)):
                t1 = a_ms(m.group(1))
                if t1 is not None:
                    salida.setdefault(video, []).append((t0, t1))
                t0 = None
        return salida

    @cached_property
    def tramos_vigilados(self) -> dict[str, list[tuple[int, int]]]:
        """Los de los videos que no estan en cuarentena: los de una cuarentena ya no se leen."""
        return {v: t for v, t in self.tramos.items() if v not in self.sesiones_en_cuarentena}

    def tramo_que_solapa(self, video: str, a_ms: int, b_ms: int) -> tuple[int, int] | None:
        return next(
            (
                (t0, t1)
                for t0, t1 in self.tramos_vigilados.get(video.lower(), [])
                if a_ms <= t1 and t0 <= b_ms
            ),
            None,
        )

    def lineas_de_tramo(self, ruta: str) -> list[int] | None:
        """Las lineas (desde 1) de un fichero POR_LINEAS que caen en un tramo; None si no se
        pueden saber."""
        rel = next((r for r in self.relativas(ruta) if r.startswith(TRANSCRIPCIONES + "/")), "")
        partes = rel.split("/")
        nombre = os.path.basename(ruta).lower()
        if len(partes) < 4 or nombre not in POR_LINEAS:
            return None
        video = partes[2]
        try:
            lineas = Path(ruta).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            return None
        intervalos: list[tuple[int, int] | None] = []
        if nombre.endswith(".jsonl"):
            for linea in lineas:
                try:
                    d = json.loads(linea)
                    intervalos.append((int(d["t0_ms"]), int(d["t1_ms"])))
                except (ValueError, KeyError, TypeError):
                    intervalos.append(None)
        else:
            inicios = [
                a_ms(m.group(1)) if (m := re.match(r"^\[([\d:.]+)\]", linea)) else None
                for linea in lineas
            ]
            for i, t0 in enumerate(inicios):
                siguiente = next((t for t in inicios[i + 1 :] if t is not None), None)
                fin = siguiente if siguiente is not None else 10**12
                intervalos.append((t0, fin) if t0 is not None else None)
        prohibidas = []
        for n, iv in enumerate(intervalos, start=1):
            if iv is None or self.tramo_que_solapa(video, iv[0], iv[1]):
                prohibidas.append(n)
        return prohibidas

    @cached_property
    def ficheros_ocultos(self) -> frozenset[str]:
        """Las rutas (relativas al repo, en minusculas) de la lista CALCULADA por
        `botsito.corpus.cuarentena` (la guardia no importa `botsito`: lee el fichero que genera
        `scripts/ficheros_con_ocultos.py`, y un test comprueba que coincide). Sin fichero,
        ninguna."""
        try:
            texto = (self.raiz / FICHEROS_OCULTOS).read_text(encoding="utf-8")
        except OSError:
            return frozenset()
        return frozenset(
            ln.strip().lower() for ln in texto.splitlines() if ln.strip() and not ln.startswith("#")
        )

    def _motivo_propuesta(self, ruta: str, nombre: str) -> str | None:
        # Segunda capa, la de antes: lo que pisa un tramo, con la copia de la guardia.
        m = re.match(r"^pr-(v\d+)-", nombre)
        if not m or m.group(1) not in self.tramos_vigilados:
            return None
        try:
            texto = Path(ruta).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        t0s = [int(x) for x in re.findall(r"\bt0_ms:\s*(\d+)", texto)]
        t1s = [int(x) for x in re.findall(r"\bt1_ms:\s*(\d+)", texto)]
        for a, b in zip(t0s, t1s, strict=False):
            if self.tramo_que_solapa(m.group(1), a, b):
                return R_TRAMO
        return None

    # ---------------------------------------------------------------- decidir sobre una ruta
    def relativa(self, ruta: str) -> str | None:
        """La ruta relativa a la raiz, en minusculas y con `/`, o None si esta fuera."""
        n = _normcase(ruta)
        if n == self.raiz_norm:
            return ""
        if n.startswith(self.raiz_norm + "/"):
            return n[len(self.raiz_norm) + 1 :]
        return None

    # Los anclajes de las clases protegidas, para decidir por su ESTRUCTURA una ruta que cae fuera
    # de la raiz (D1 de `trabajo/guardia-enlaces`): las colas de MATERIAL y SESIONES sin `corpus/`
    # delante, HOLDOUT con 1, 2 o 3 detras (aqui); y en `por_estructura`, TRANSCRIPCIONES con un
    # video en cuarentena o con tramos no citables detras (solo lee `fuentes.yaml` si la ruta lo
    # lleva), `ANCLAJES_POR_FICHERO` y la lista de ficheros con ocultos (respuesta del consultor a
    # la PARADA final, punto 1).
    ANCLAJES = (
        (MATERIAL.split("/", 1)[1], MATERIAL),
        (SESIONES.split("/", 1)[1], SESIONES),
        *((f"{HOLDOUT}/{n}", f"{HOLDOUT}/{n}") for n in ("1", "2", "3")),
    )

    def por_estructura(self, ruta: str) -> list[str]:
        """La ruta FUERA de la raiz leida como si el anclaje que contiene, en cualquier tramo y
        comparado como siempre (minusculas, `/`), estuviera en la raiz: una copia del material
        (`D:\\BotsitoCorpus\\corpus`), un clon desechable o el destino de un enlace. Una por cada
        anclaje que contenga; ninguna si no contiene ninguno."""
        tramos = _normcase(ruta).split("/")
        salida: list[str] = []
        for i in range(1, len(tramos)):
            resto = "/".join(tramos[i:])
            for anclaje, en_la_raiz in self.ANCLAJES:
                if resto == anclaje or resto.startswith(anclaje + "/"):
                    salida.append(en_la_raiz + resto[len(anclaje) :])
            if resto.startswith(TRANSCRIPCIONES + "/"):
                video = resto[len(TRANSCRIPCIONES) + 1 :].split("/", 1)[0]
                # Respuesta del consultor a la PARADA final, punto 1: tambien un video con tramos
                # no citables (su cruda se lee por trozos que no los toquen: `lineas_de_tramo`).
                if video in self.sesiones_en_cuarentena or video in self.tramos_vigilados:
                    salida.append(resto)
            # Punto 1 de la misma respuesta: las clases que protegen por el nombre o el contenido de
            # cada fichero -el id de un caso reservado en `knowledge/cases/` y `data/visor/`, el
            # feedback que etiqueta un caso reservado- y la lista calculada de ficheros con ocultos.
            if resto.startswith(ANCLAJES_POR_FICHERO) or resto in self.ficheros_ocultos:
                salida.append(resto)
        return list(dict.fromkeys(salida))

    def relativas(self, ruta: str) -> list[str]:
        """TODAS las formas de `ruta` relativas a la raiz (D1 de `trabajo/guardia-enlaces`): la
        canonica, la TEXTUAL (sin resolver enlaces: la de una `RutaCanonica`) y, de cada una que
        caiga fuera de la raiz, su lectura por estructura (`por_estructura`). Se niega si
        CUALQUIERA niega. Vacia si ninguna forma cae en la raiz ni contiene un anclaje."""
        salida: list[str] = []
        for forma in dict.fromkeys((ruta, _textual(ruta))):
            rel = self.relativa(forma)
            for r in [rel] if rel is not None else self.por_estructura(forma):
                if r not in salida:
                    salida.append(r)
        return salida

    def contiene_la_raiz(self, ruta: str) -> bool:
        """Si `ruta` (canonica) es un directorio que CONTIENE la raiz: el Escritorio, `C:\\`."""
        return self.raiz_norm.startswith(_normcase(ruta).rstrip("/") + "/")

    def mes_de(self, texto: str) -> str | None:
        m = _MES.search(texto.lower())
        if not m or not m.group(2):
            return None
        return f"{m.group(2)}-{MESES[m.group(1)]:02d}"

    def _motivo_del_mes(
        self, nombre: str, del_material: Sequence[str], otros: Sequence[str] = ()
    ) -> str | None:
        """Por que no se lee lo que `nombre` (una carpeta `Backtest <mes>` o un libro) dice ser, o
        None. `del_material`: la ruta desde el material adicional, en cada forma que caiga en el;
        vacia si no cae ninguna. `otros`: los tramos que cuentan de una ruta de fuera. Con la marca
        de NAS100 en cualquiera de ellos decide SOLO su lista: el mes de `nombre`, y tambien
        cualquier otro mes que diga un tramo (uno de abril dentro de la carpeta de julio)."""
        mes = self.mes_de(nombre)
        tramos = [t for r in (nombre, *del_material, *otros) for t in r.split("/")]
        if any(_con_marca(t) for t in tramos):
            dichos = {m for t in tramos for m in _meses_dichos(t)}
            abierto = mes in self.meses_legibles_nas100 and dichos <= self.meses_legibles_nas100
            return None if abierto else R_NAS100
        if mes not in self.meses_legibles:
            return self.regla_del_mes(mes)
        en_su_carpeta = bool(del_material) and all(
            r.split("/", 1)[0] == CARPETA_DE_ENERO_2024 for r in del_material
        )
        return R_NAS100 if mes == ENERO_2024 and not en_su_carpeta else None

    def _la_que_dice_su_mes(self, carpetas: Sequence[str]) -> str:
        """De unas carpetas de la premisa, la mas interior que diga su mes entero; si ninguna lo
        dice, la mas interior: `NAS100 dia 2` dentro de la de julio es de julio."""
        return next((c for c in reversed(carpetas) if self.mes_de(c)), carpetas[-1])

    def _desde_la_premisa(self, forma: str) -> str:
        """Los tramos de `forma` que cuentan para un libro: desde la primera carpeta de la premisa
        o con la marca; sin ninguna, la carpeta y el nombre."""
        tramos = (self.relativa(forma) or _normcase(forma)).split("/")
        suyos = (i for i, t in enumerate(tramos) if _carpeta_de_la_premisa(t) or _con_marca(t))
        return "/".join(tramos[next(suyos, -2) :])

    def _tramos_de_fuera(self, forma: str) -> list[str] | None:
        """Los tramos de UNA forma de una ruta que no esta en el material adicional, ni en el del
        repo ni en una copia con su estructura (eso lo decide `_motivo_material`: None). Los de
        dentro del repo, desde la raiz: como se llame la carpeta del repo no cuenta."""
        rel = self.relativa(forma)
        lecturas = [rel] if rel is not None else self.por_estructura(forma)
        if any(r.startswith(MATERIAL + "/") for r in lecturas):
            return None
        return (rel if rel is not None else _normcase(forma)).split("/")

    def _motivo_fuera_del_material(self, ruta: str, es_carpeta: bool = False) -> str | None:
        """Lo recibido espera fuera del repo hasta su rama (ADR-0100 §2): una carpeta de la premisa
        (`_carpeta_de_la_premisa`: `Backtest...` de 2024 o de NAS100, o la marca con su mes) que NO
        esta en el material adicional, ella misma (`es_carpeta`) y todo lo de dentro; decide la mas
        interior que diga su mes, y ningun tramo puede decir otro sin abrir. Y, donde no decide
        ninguna, un libro o un video con la marca de NAS100 en su nombre o en una de sus carpetas,
        salvo bajo `data/` del repo (las velas): D5 y D6 de `trabajo/guardia-bloquea`. Bajo `data/`
        cuenta solo la que se llama `Backtest...`. Se mira forma a forma: un enlace del material
        puede llevar a una carpeta de fuera."""
        for forma in dict.fromkeys((ruta, _textual(ruta))):
            n = _llano(_normcase(forma))
            if not _BACKTEST.search(n) and not _NAS100.search(n):
                continue  # lo corriente: un lector recursivo pregunta por miles de ficheros
            tramos = self._tramos_de_fuera(forma)
            if tramos is None:
                continue
            nombre = "" if es_carpeta else tramos[-1]
            carpetas = tramos if es_carpeta else tramos[:-1]
            suyas = [c for c in carpetas if _carpeta_de_la_premisa(c)]
            if self._es_dato_del_repo(forma):
                suyas = [c for c in suyas if _BACKTEST.search(_llano(c))]
            motivo = None
            if suyas:
                if nombre.endswith(EXT_IMAGEN):
                    return R_CAPTURA
                desde = tramos.index(suyas[0])
                motivo = self._motivo_del_mes(self._la_que_dice_su_mes(suyas), [], tramos[desde:])
            elif nombre.endswith(EXT_SUELTO) and not self._es_dato_del_repo(forma):
                motivo = self._motivo_suelto(tramos)
            if motivo:
                return motivo
        return None

    def _es_dato_del_repo(self, forma: str) -> bool:
        return (self.relativa(forma) or "").startswith("data/")

    def _motivo_suelto(self, tramos: Sequence[str]) -> str | None:
        """D6: un libro o un video con la marca en su nombre o en una carpeta suya. Su mes es el
        que digan su nombre y sus carpetas desde la marcada (OBS nombra los videos por la fecha,
        sin el mes en letras); si no lo dice ninguno, no se sabe cual es y se niega."""
        marcados = [i for i, t in enumerate(tramos) if _con_marca(t)]
        if not marcados:
            return None
        suyos = tramos[marcados[0] :]
        dichos = {m for t in suyos for m in _meses_dichos(t)}
        abierto = any(map(self.mes_de, suyos)) and dichos <= self.meses_legibles_nas100
        return None if abierto else R_NAS100

    def _con_marca_fuera(self, ruta: str) -> bool:
        """Si `ruta`, una carpeta de dentro del repo y de fuera del material, lleva la marca: su
        contenido se mira fichero a fichero, porque ninguna zona la recorre."""
        for forma in dict.fromkeys((ruta, _textual(ruta))):
            tramos = self._tramos_de_fuera(forma)
            if tramos and not self._es_dato_del_repo(forma) and any(map(_con_marca, tramos)):
                return True
        return False

    def motivo_fichero(self, ruta: str) -> str | None:
        """Por que no se puede leer el contenido de ESTE fichero, o None si se puede. Por TODAS
        sus formas (D1 de `trabajo/guardia-enlaces`): el nombre y `cruda-no-leer`, en la canonica y
        en la textual; las reglas de cada sitio, en cada forma de `relativas`."""
        formas = tuple(dict.fromkeys((ruta, _textual(ruta))))
        if any("cruda-no-leer" in _normcase(f) for f in formas):
            return R_CUARENTENA
        relativas = self.relativas(ruta)
        del_material = [r[len(MATERIAL) + 1 :] for r in relativas if r.startswith(MATERIAL + "/")]
        ultimos = [self._desde_la_premisa(f) for f in formas]
        for nombre in dict.fromkeys(os.path.basename(f).lower() for f in formas):
            if nombre.endswith(EXT_LIBRO) and "backtesting-analytics" in nombre:
                motivo = self._motivo_del_mes(nombre, del_material, ultimos)
                if motivo:
                    return motivo
        for rel in relativas:
            motivo = self._motivo_en_el_sitio(ruta, rel)
            if motivo:
                return motivo
        return self._motivo_fuera_del_material(ruta)

    def _motivo_en_el_sitio(self, ruta: str, rel: str) -> str | None:
        """Las reglas de cada sitio sobre UNA forma relativa de `ruta` (`ruta` es el fichero en
        disco, por si hay que leer su contenido)."""
        nombre = rel.rsplit("/", 1)[-1]
        if rel in self.ficheros_ocultos:
            return R_FICHERO_OCULTO
        partes = rel.split("/")
        if rel.startswith(HOLDOUT + "/") and len(partes) > 4 and partes[3] in {"1", "2", "3"}:
            return None if nombre == "readme.md" and len(partes) == 5 else R_HOLDOUT
        if rel.startswith(MATERIAL + "/"):
            return self._motivo_material(rel)
        if rel.startswith(SESIONES + "/"):
            return R_HOJA
        en_transcripciones = rel.startswith(TRANSCRIPCIONES + "/") and len(partes) > 3
        if en_transcripciones and partes[2] in self.sesiones_en_cuarentena:
            return R_CUARENTENA
        if (
            en_transcripciones
            and partes[2] in self.tramos_vigilados
            and not nombre.endswith(SIN_TEXTO)
        ):
            return R_TRAMO
        if rel.startswith("knowledge/_proposals/") and nombre.endswith(".yaml"):
            return self._motivo_propuesta(ruta, nombre)
        if rel.startswith(("knowledge/cases/", "data/visor/")) and self._nombra_reservado(nombre):
            return R_CASO
        if rel.startswith("knowledge/feedback/") and nombre.endswith(".yaml"):
            return self._motivo_feedback(ruta)
        return None

    def _motivo_material(self, rel: str) -> str | None:
        resto = rel[len(MATERIAL) + 1 :]
        nombre = resto.rsplit("/", 1)[-1]
        if nombre.endswith(EXT_IMAGEN):
            return R_CAPTURA
        motivo = self._motivo_backtest(rel)
        if motivo:
            return motivo
        carpetas = resto.split("/")[:-1]
        if not any(map(_con_marca, resto.split("/"))) and (
            motivo := self._motivo_de_un_mes_de_2024(carpetas)
        ):
            return motivo
        # Una de la premisa que no es la primera, o que no empieza por «Backtest» (`Copia de ...`).
        suyas = [c for c in carpetas if _carpeta_de_la_premisa(c)]
        if suyas:
            suya = self._la_que_dice_su_mes(suyas)
            # Sin mes propio, dentro de una `Backtest <mes>`, es de ella, que ya ha decidido.
            if self.mes_de(suya) or not resto.startswith("backtest"):
                motivo = self._motivo_del_mes(suya, [resto])
                if motivo:
                    return motivo
        if nombre.endswith(EXT_LIBRO):
            return self._motivo_del_mes(nombre, [resto])
        if nombre.endswith(EXT_SUELTO) and not resto.startswith("backtest"):
            return self._motivo_suelto(resto.split("/"))  # D6; en `Backtest...` ya ha decidido
        return None

    def _motivo_de_un_mes_de_2024(self, carpetas: Sequence[str]) -> str | None:
        """Una carpeta del material que dice un mes de 2024, sin la marca y aunque no diga
        «Backtest» (`Julio 2024`): puede ser un libro de NAS100 mal guardado. Los de enero, solo
        dentro de la de EURUSD que ya entro. Dentro de una `Backtest...`, un `agosto 24` es un dia
        y no un año."""
        en_backtest = bool(carpetas) and carpetas[0].startswith("backtest")
        for c in carpetas:
            llano = _llano(c)
            if "2024" in llano or (not en_backtest and _DE_2024.search(llano)):
                de_2024 = {m for m in _meses_dichos(c) if m.startswith("2024-")}
                if de_2024 - {ENERO_2024} - self.meses_legibles:
                    return R_SIN_ABRIR
                if ENERO_2024 in de_2024 and carpetas[0] != CARPETA_DE_ENERO_2024:
                    return R_NAS100
        return None

    def _motivo_backtest(self, rel: str) -> str | None:
        """Una carpeta `Backtest <mes>` de un mes no legible del material adicional, ELLA MISMA y
        todo lo de dentro (D2 de `trabajo/guardia-enlaces`: hasta entonces solo lo de dentro)."""
        if not rel.startswith(MATERIAL + "/"):
            return None
        resto = rel[len(MATERIAL) + 1 :]
        carpeta = resto.split("/", 1)[0]
        # Lo de dentro, como siempre: cualquier carpeta `backtest*`. La carpeta misma, solo con
        # `backtest` como palabra (`Backtest marzo 2026`): un libro suelto `backtesting-analytics
        # ...` lo decide su propia regla.
        es_carpeta = "/" in resto or re.match(r"backtest(?![a-z])", carpeta)
        if es_carpeta and (carpeta.startswith("backtest") or _con_marca(carpeta)):
            return self._motivo_del_mes(carpeta, [resto])
        return None

    def motivo_carpeta_backtest(self, ruta: str) -> str | None:
        """D2: la carpeta `Backtest <mes>` de un mes no legible, o algo de dentro, por cualquiera
        de sus formas, como objetivo directo de Grep (Read pasa por `_motivo_material`); Glob la
        lista, como `ls` (respuesta del consultor a la PARADA final de `trabajo/guardia-enlaces`,
        punto 2)."""
        for rel in self.relativas(ruta):
            motivo = self._motivo_backtest(rel)
            if motivo:
                return motivo
        return self._motivo_fuera_del_material(ruta, es_carpeta=True)  # D5: y fuera del material

    def regla_del_mes(self, mes: str | None) -> str:
        """Un mes con dias reservados es un libro con holdout; uno sin sortear (o sin mes
        legible en el nombre), material recibido sin abrir."""
        return R_LIBRO if mes in self.meses_reservados else R_SIN_ABRIR

    def _nombra_reservado(self, nombre: str) -> bool:
        return any(c.lower() in nombre for c in self.reservados)

    def _motivo_feedback(self, ruta: str) -> str | None:
        try:
            texto = Path(ruta).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        if any(a in texto for a in ACCIONES_DE_CASO) and any(c in texto for c in self.reservados):
            return R_CASO
        return None

    def motivo_directorio(self, ruta: str, respeta_ignore: bool) -> str | None:
        """Por que no se puede leer RECURSIVAMENTE este directorio: el primer fichero protegido
        que alcanzaria. `respeta_ignore`: la herramienta no entra en lo que ignora git (ripgrep,
        `git grep`) salvo que se le de una ruta de dentro."""
        motivo = self.motivo_carpeta_backtest(ruta)  # D2: la carpeta misma, aunque este vacia
        if motivo:
            return motivo
        if self.relativa(ruta) is None and self.contiene_la_raiz(ruta):
            # Un ANCESTRO de la raiz se recorre como la raiz, con el mismo `respeta_ignore`
            # (respuesta del consultor a la PARADA 1 de `trabajo/guardia-alias`, punto 4).
            return self._motivo_directorio_en(str(self.raiz), "", respeta_ignore)
        if not self.alguna_forma_en_la_raiz(ruta):
            # Fuera de la raiz por todas sus formas, lleve o no un anclaje en su ruta: lo que
            # alcanzaria, fichero a fichero, con tope (revisor de la segunda pasada, A1: con un
            # anclaje en la ruta, recorrer solo sus zonas se saltaba el tope).
            return self.lo_que_alcanza_fuera(ruta)
        for rel in self.relativas(ruta):
            motivo = self._motivo_directorio_en(ruta, rel, respeta_ignore)
            if motivo:
                return motivo
        return self._premisa_debajo(ruta, respeta_ignore)

    def _premisa_debajo(self, ruta: str, respeta_ignore: bool) -> str | None:
        """Lo de la premisa que hay DEBAJO de una carpeta del repo, lo diga ella en su nombre o no
        (`para-revisar` con `Backtest NAS100 julio 2024` dentro): ninguna zona lo recorre. Por los
        nombres, sin abrir nada; bajo `data/`, solo las carpetas (`_motivo_fuera_del_material`)."""
        en_la_raiz = self.relativa(ruta) == ""
        vistas = 0
        for actual, carpetas, ficheros in os.walk(ruta):
            fuera = set(_SIN_RECORRER)
            if en_la_raiz and respeta_ignore and actual == ruta:
                fuera |= set(RAICES_IGNORADAS)  # ripgrep no entra en lo ignorado
            carpetas[:] = [c for c in carpetas if c.lower() not in fuera]
            vistas += len(carpetas) + len(ficheros)
            if vistas > 10 * LIMITE_DEL_RECORRIDO:
                return R_RECORRIDO
            marcada = self._con_marca_fuera(actual)
            for nombres, es_carpeta in ((carpetas, True), (ficheros, False)):
                for nombre in nombres:
                    llano = _llano(nombre)
                    if marcada or _BACKTEST.search(llano) or _NAS100.search(llano):
                        motivo = self._motivo_fuera_del_material(
                            os.path.join(actual, nombre), es_carpeta
                        )
                        if motivo:
                            return motivo
        return None

    def alguna_forma_en_la_raiz(self, ruta: str) -> bool:
        """Si la canonica o la textual de `ruta` cae en la raiz (D1, `trabajo/guardia-enlaces`)."""
        return any(self.relativa(f) is not None for f in (ruta, _textual(ruta)))

    def lo_que_alcanza_fuera(self, ruta: str) -> str | None:
        """Una carpeta FUERA de la raiz por todas sus formas, para un lector recursivo: lo que
        alcanzaria, fichero a fichero y por estructura (la carpeta que contiene una copia o un
        clon, o la copia misma; `trabajo/guardia-enlaces`, GUARDIA-ENLACES.md). Con tope: si pasa
        de `LIMITE_DEL_RECORRIDO` entradas, se niega (`R_RECORRIDO`) en vez de arriesgar el plazo
        del hook (revisor, B3)."""
        base = Path(ruta)
        if not base.is_dir():
            return self.motivo_fichero(ruta) if base.is_file() else None
        vistas = 0
        for actual, carpetas, ficheros in os.walk(base):
            vistas += len(carpetas) + len(ficheros)
            if vistas > LIMITE_DEL_RECORRIDO:
                return R_RECORRIDO
            for f in ficheros:
                motivo = self.motivo_fichero(os.path.join(actual, f))
                if motivo:
                    return motivo
        return None

    def _motivo_directorio_en(self, ruta: str, rel: str, respeta_ignore: bool) -> str | None:
        """`motivo_directorio` sobre UNA forma relativa `rel` de la carpeta `ruta` (en disco)."""
        dentro_ignorado = rel.split("/")[0] in RAICES_IGNORADAS
        if rel == "knowledge/_proposals" or rel.startswith("knowledge/_proposals/"):
            # Solo con una ruta de dentro: desde mas arriba bloquearia toda busqueda del repo
            # (limite declarado en docs/validation/GUARDIAS-CLAUDE.md §1.7).
            return self._primer_protegido(Path(ruta), rel)
        for zona in self._zonas():
            if rel.startswith(zona + "/"):  # el directorio esta DENTRO de una zona
                return self._primer_protegido(Path(ruta), rel)
            contiene = rel == "" or zona == rel or zona.startswith(rel + "/")
            if not contiene:
                continue
            ignorada = zona.split("/")[0] in RAICES_IGNORADAS
            if respeta_ignore and ignorada and not dentro_ignorado:
                continue  # ripgrep no entra en lo ignorado si no se le da una ruta de dentro
            # La zona en disco, bajando desde la carpeta misma (D1: la forma `rel` puede no ser la
            # canonica; para la canonica es lo de siempre, porque `ruta` es `<raiz>/<rel>`).
            en_disco = self._ruta_real(zona[len(rel) :], Path(ruta))
            motivo = self._primer_protegido(en_disco, zona) if en_disco else None
            if motivo:
                return motivo
        return None

    def _ruta_real(self, rel: str, desde: Path | None = None) -> Path | None:
        """La ruta de disco de `rel` (en minusculas) bajo `desde` (la raiz, si no se da), con la
        grafia de cada carpeta tal como esta.
        En Windows da igual; en Linux, `corpus/estrategia del trader` no existe y la segunda CI de
        la guardia (run 36891855700) lo midio: sin esto, la zona se daba por vacia."""
        actual = self.raiz if desde is None else desde
        for parte in rel.split("/"):
            if not parte:
                continue
            try:
                actual = next(h for h in actual.iterdir() if h.name.lower() == parte)
            except (OSError, StopIteration):
                return None
        return actual

    def _zonas(self) -> list[str]:
        zonas = [MATERIAL, SESIONES, f"{HOLDOUT}/1", f"{HOLDOUT}/2", f"{HOLDOUT}/3", "data/visor"]
        zonas += [f"{TRANSCRIPCIONES}/{v}" for v in sorted(self.sesiones_en_cuarentena)]
        zonas += [f"{TRANSCRIPCIONES}/{v}" for v in sorted(self.tramos_vigilados)]
        zonas += ["knowledge/feedback", "knowledge/cases"]
        return zonas

    def _primer_protegido(self, base: Path, rel: str | None = None) -> str | None:
        """El motivo del primer fichero protegido de `base`. `rel`: la forma relativa de `base`
        con que se decide (D1 de `trabajo/guardia-enlaces`); si no es la canonica -la carpeta es
        un enlace de dentro del repo hacia fuera-, cada fichero se decide TAMBIEN por esa forma,
        que su ruta en disco ya no lleva."""
        extra = rel is not None and self.relativa(str(base)) != rel
        if base.is_file():
            return self.motivo_fichero(str(base)) or (
                self._motivo_en_el_sitio(str(base), rel) if extra and rel is not None else None
            )
        if not base.is_dir():
            return None
        for actual, _dirs, ficheros in os.walk(base):
            for f in ficheros:
                ruta = os.path.join(actual, f)
                motivo = self.motivo_fichero(ruta)
                if not motivo and extra and rel is not None:
                    dentro = _normcase(os.path.relpath(ruta, base))
                    motivo = self._motivo_en_el_sitio(ruta, f"{rel}/{dentro}" if rel else dentro)
                if motivo:
                    return motivo
        return None

    def lista_dentro_del_holdout(self, ruta: str, recursivo: bool) -> bool:
        """Si un LISTADO de `ruta` (canonica) imprime nombres de dentro de
        `knowledge/cases/holdout/{1,2,3}` (ADR-0088): una de esas carpetas o lo que no sea un
        fichero dentro de ellas (un fichero NOMBRADO se puede medir y hashear: su nombre ya esta en
        el comando); y, si el listado es recursivo, cualquier carpeta que las CONTENGA, tambien
        un ancestro de la raiz. Niega por defecto: no mira si hoy hay algo dentro. Por todas las
        formas de `ruta` (D1 de `trabajo/guardia-enlaces`); y una carpeta de fuera de la raiz por
        todas sus formas, lleve o no un anclaje en su ruta, en recursivo, si tiene debajo una copia
        de esas carpetas (`holdout_debajo`; revisor de la segunda pasada, A1)."""
        if self.relativa(ruta) is None and recursivo and self.contiene_la_raiz(ruta):
            return True
        for rel in self.relativas(ruta):
            for zona in (f"{HOLDOUT}/1", f"{HOLDOUT}/2", f"{HOLDOUT}/3"):
                if rel == zona or rel.startswith(zona + "/"):
                    return not os.path.isfile(ruta)
                if recursivo and (rel == "" or zona.startswith(rel + "/")):
                    return True
        if not recursivo or self.alguna_forma_en_la_raiz(ruta):
            return False
        debajo = self.holdout_debajo(ruta)
        return debajo is None or bool(debajo)

    def holdout_debajo(self, ruta: str) -> list[str] | None:
        """Las carpetas `knowledge/cases/holdout/{1,2,3}` que hay DEBAJO de una carpeta de fuera de
        la raiz (una copia o un clon desechable), reconocidas por estructura (`por_estructura`).
        None si pasa de `LIMITE_DEL_RECORRIDO` entradas: no se sabe, y quien la llama niega."""
        salida: list[str] = []
        if not os.path.isdir(ruta):
            return salida
        vistas = 0
        for actual, carpetas, ficheros in os.walk(ruta):
            vistas += len(carpetas) + len(ficheros)
            if vistas > LIMITE_DEL_RECORRIDO:
                return None
            for rel in self.por_estructura(actual):
                if rel in (f"{HOLDOUT}/1", f"{HOLDOUT}/2", f"{HOLDOUT}/3"):
                    salida.append(actual)
        return salida

    def motivo_ruta(
        self, ruta: str, recursivo: bool = False, respeta_ignore: bool = False
    ) -> str | None:
        if not os.path.isdir(ruta):
            return self.motivo_fichero(ruta)
        if recursivo:
            return self.motivo_directorio(ruta, respeta_ignore)
        return self.motivo_dentro_de_zona(ruta)

    def motivo_dentro_de_zona(self, ruta: str) -> str | None:
        """Un directorio pasado a un lector no recursivo: protegido si ESTA dentro de una zona
        con algo protegido (un `cat` de una carpeta falla, pero un `python x.py <carpeta>` no).
        Por todas las formas de `ruta` (D1 de `trabajo/guardia-enlaces`). Y una carpeta
        `Backtest...` de 2024 o de NAS100 fuera del material, o con la marca (D5 y D6 de
        `trabajo/guardia-bloquea`)."""
        motivo = self._motivo_fuera_del_material(ruta, es_carpeta=True)
        if motivo:
            return motivo
        if self._con_marca_fuera(ruta) and (motivo := self.lo_que_alcanza_fuera(ruta)):
            return motivo
        for rel in self.relativas(ruta):
            if any(rel == z or rel.startswith(z + "/") for z in self._zonas()):
                if not self.alguna_forma_en_la_raiz(ruta):  # fuera: con tope (revisor, A1)
                    return self.lo_que_alcanza_fuera(ruta)
                motivo = self._primer_protegido(Path(ruta), rel)
                if motivo:
                    return motivo
        return None


def a_ms(texto: str) -> int | None:
    """`h:mm:ss[.d]` en milisegundos, o None."""
    m = _INSTANTE.match(texto.strip())
    if not m:
        return None
    fraccion = int((m.group(4) or "0").ljust(3, "0")[:3])
    return (int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))) * 1000 + fraccion


def _rangos(lineas: list[int]) -> str:
    trozos: list[str] = []
    for n in lineas:
        if trozos and int(trozos[-1].split("-")[-1]) == n - 1:
            trozos[-1] = f"{trozos[-1].split('-')[0]}-{n}"
        else:
            trozos.append(str(n))
    return ", ".join(trozos[:12]) + (" ..." if len(trozos) > 12 else "")


def _normcase(ruta: str) -> str:
    """La ruta normalizada, en minusculas y con `/`, en CUALQUIER sistema. `os.path.normcase` no
    vale: en Linux no toca nada, y la primera CI de esta guardia (run 36889215829) salio roja
    porque fuera de Windows ninguna ruta se reconocia dentro del repo."""
    normal = os.path.normpath(ruta)
    if os.altsep:
        normal = normal.replace(os.altsep, "/")
    return normal.replace(os.sep, "/").lower()


# ------------------------------------------------------------------------- el tokenizador bash
OPERADORES = (
    "&&", "||", ";;", "|&", "<<-", "<<<", "<<", ">>", ">&", "&>", ">|", "<&", "<>",
    ";", "|", "&", "(", ")", "<", ">", "\n",
)  # fmt: skip
SEPARADORES = {"&&", "||", ";;", "|&", ";", "|", "&", "(", ")", "\n"}
REDIRECCIONES = {">>", ">&", "&>", ">|", "<&", "<>", "<", ">", "<<<"}
_VAR = re.compile(r"\$(?:\{([^}]*)\}|([A-Za-z_][A-Za-z0-9_]*)|([0-9@*#?$!-]))")
VARIABLES_NO_RUTA = {"?", "#", "$", "!", "-"}


@dataclass
class Palabra:
    texto: str  # con marcas \x00S<n>\x00 (sustitucion) y \x00V<nombre>\x00 (variable)
    glob: bool = False
    op: bool = False
    pegada_a_siguiente: bool = False


@dataclass
class Heredoc:
    delimitador: str
    con_comillas: bool
    cuerpo: str = ""
    indice_palabra: int = 0  # la palabra del delimitador, para saber a que comando pertenece


@dataclass
class Lexico:
    palabras: list[Palabra] = field(default_factory=list)
    sustituciones: list[str] = field(default_factory=list)
    heredocs: list[Heredoc] = field(default_factory=list)


def _ansi_c_con_escapes(interior: str) -> bool:
    """Si el interior de una comilla `$'...'` lleva una barra invertida: entonces su valor es el
    que bash calcula con los escapes, y la guardia no lo calcula (`tokenizar`)."""
    return "\\" in interior


def _comilla_de_locale(texto: str, i: int) -> bool:
    """Si en `i` empieza una comilla de traduccion `$"..."`: bash la lee como `"..."` y solo la
    traduce con un catalogo de mensajes (`TEXTDOMAIN`, que la guardia no deja fijar); sin el, el
    texto es el mismo. Dejar el `$` en la palabra hacia que `cat $"<carpeta de marzo>/v.mp4"`
    pasara (segunda respuesta del consultor del 2026-10-22 a `trabajo/guardia-ffmpeg`, punto 1)."""
    return texto.startswith('$"', i)


def tokenizar(texto: str) -> Lexico:
    lex = Lexico()
    i, n = 0, len(texto)
    actual: list[str] = []
    en_palabra = False
    glob = False
    pendientes: list[Heredoc] = []
    esperando_delim: Heredoc | None = None

    def cerrar(pegada: bool = False) -> None:
        nonlocal actual, en_palabra, glob, esperando_delim
        if en_palabra:
            p = Palabra("".join(actual), glob=glob, pegada_a_siguiente=pegada)
            if esperando_delim is not None:
                esperando_delim.delimitador = p.texto
                esperando_delim.indice_palabra = len(lex.palabras)
                pendientes.append(esperando_delim)
                esperando_delim = None
            lex.palabras.append(p)
        actual, en_palabra, glob = [], False, False

    def sustitucion(inicio: int, abre: str, cierra: str) -> int:
        """Desde `inicio` (justo tras la apertura), hasta el cierre equilibrado."""
        nivel, j, comilla = 1, inicio, ""
        while j < n:
            c = texto[j]
            if comilla:
                if c == comilla[-1]:
                    comilla = ""
                elif c == "\\" and comilla != "'":  # en `"..."` y en `$'...'` escapa
                    j += 1
            elif texto.startswith("$'", j):
                comilla = "$'"
                j += 1
            elif c in "'\"":
                comilla = c
            elif c == "\\":
                j += 1
            elif abre and texto.startswith(abre, j):
                nivel += 1
            elif texto.startswith(cierra, j):
                nivel -= 1
                if nivel == 0:
                    return j
            j += 1
        raise BloqueoError("una sustitucion `$(...)` o con acentos graves sin cerrar")

    def expansion(j: int) -> int:
        """Un `$` sin comillas simples: devuelve el indice siguiente y anade la marca."""
        nonlocal en_palabra
        en_palabra = True
        if texto.startswith("$((", j):
            fin = sustitucion(j + 3, "((", "))")
            actual.append("0")
            return fin + 2
        if texto.startswith("$(", j):
            fin = sustitucion(j + 2, "(", ")")
            actual.append(f"\x00S{len(lex.sustituciones)}\x00")
            lex.sustituciones.append(texto[j + 2 : fin])
            return fin + 1
        m = _VAR.match(texto, j)
        if m:
            nombre = m.group(1) or m.group(2) or m.group(3)
            actual.append(f"\x00V{nombre}\x00")
            return m.end()
        actual.append("$")
        return j + 1

    while i < n:
        c = texto[i]
        # El delimitador suele ser la ultima palabra de la linea (`<<'EOF'` y salto): al llegar
        # al salto aun esta abierto, y sin cerrarlo aqui el cuerpo se leia como comandos de bash
        # y su primera linea se perdia (`trabajo/guion-mismo-comando`, medido en la fase 1).
        if c == "\n" and (pendientes or (esperando_delim is not None and en_palabra)):
            cerrar()
            lex.palabras.append(Palabra("\n", op=True))
            i += 1
            for h in pendientes:
                lineas: list[str] = []
                while i < n:
                    fin = texto.find("\n", i)
                    fin = n if fin < 0 else fin
                    linea = texto[i:fin]
                    i = fin + 1
                    if linea.lstrip("\t") == h.delimitador:
                        break
                    lineas.append(linea)
                h.cuerpo = "\n".join(lineas)
                lex.heredocs.append(h)
            pendientes = []
            continue
        if c in " \t\r":
            cerrar()
            i += 1
            continue
        if c == "#" and not en_palabra:
            fin = texto.find("\n", i)
            i = n if fin < 0 else fin
            continue
        op = next((o for o in OPERADORES if texto.startswith(o, i)), None)
        if op:
            pegada = en_palabra and op in REDIRECCIONES
            cerrar(pegada=pegada)
            lex.palabras.append(Palabra(op, op=True))
            if op in {"<<", "<<-"}:
                esperando_delim = Heredoc("", con_comillas=False)
            i += len(op)
            continue
        if c == "\\":
            en_palabra = True
            if i + 1 < n and texto[i + 1] == "\n":
                i += 2
                continue
            if i + 1 < n:
                actual.append(texto[i + 1])
            i += 2
            continue
        if c == "'":
            fin = texto.find("'", i + 1)
            if fin < 0:
                raise BloqueoError("una comilla simple sin cerrar")
            actual.append(texto[i + 1 : fin])
            en_palabra = True
            if esperando_delim is not None:
                esperando_delim.con_comillas = True
            i = fin + 1
            continue
        if c == "$" and texto.startswith("$'", i):
            # La comilla ANSI-C: bash interpreta sus escapes (`\x74`, `\164`, `\'`...). Con
            # una barra invertida dentro, su valor es DESCONOCIDO, como el de una sustitucion
            # (`resolver` lo niega), y sin ella es literal. Copiar el interior tal cual dejaba leer
            # la carpeta de marzo con `cat $'...Back\x74est...'` (respuesta del consultor del
            # 2026-10-22 a `trabajo/guardia-ffmpeg`, punto 2).
            j = i + 2
            while j < n and texto[j] != "'":
                j += 2 if texto[j] == "\\" else 1
            if j >= n:
                raise BloqueoError("una comilla $'...' sin cerrar")
            interior = texto[i + 2 : j]
            actual.append(f"\x00V'{interior}'\x00" if _ansi_c_con_escapes(interior) else interior)
            en_palabra = True
            i = j + 1
            continue
        if c == "$" and _comilla_de_locale(texto, i):
            i += 1  # `$"..."` es `"..."`: el `$` no llega a la palabra
            continue
        if c == '"':
            en_palabra = True
            if esperando_delim is not None:
                esperando_delim.con_comillas = True
            j = i + 1
            while j < n and texto[j] != '"':
                if texto[j] == "\\" and j + 1 < n and texto[j + 1] in '$`"\\\n':
                    actual.append(texto[j + 1])
                    j += 2
                elif texto[j] == "$":
                    j = expansion(j)
                elif texto[j] == "`":
                    fin = sustitucion(j + 1, "", "`")
                    actual.append(f"\x00S{len(lex.sustituciones)}\x00")
                    lex.sustituciones.append(texto[j + 1 : fin])
                    j = fin + 1
                else:
                    actual.append(texto[j])
                    j += 1
            if j >= n:
                raise BloqueoError("una comilla doble sin cerrar")
            i = j + 1
            continue
        if c == "$":
            i = expansion(i)
            continue
        if c == "`":
            fin = sustitucion(i + 1, "", "`")
            actual.append(f"\x00S{len(lex.sustituciones)}\x00")
            lex.sustituciones.append(texto[i + 1 : fin])
            en_palabra = True
            i = fin + 1
            continue
        if c in "*?[":
            glob = True
        actual.append(c)
        en_palabra = True
        i += 1
    cerrar()
    if pendientes:  # heredoc sin salto de linea final: cuerpo vacio
        lex.heredocs.extend(pendientes)
    return lex


# ----------------------------------------------------------------------- los comandos simples
@dataclass
class Comando:
    argv: list[Palabra]
    entradas: list[Palabra]  # destinos de `<`, `<<<`, `<&`, `<>`
    salidas: list[tuple[str, Palabra]]  # (operador, destino)
    asignaciones: dict[str, Palabra]
    heredocs: list[Heredoc]
    tras_tuberia: bool = False  # recibe por stdin la salida de otro comando
    separador: str = ""  # el que lo cierra: `&` lo deja en segundo plano
    textos: list[Palabra] = field(default_factory=list)  # los de `<<<`, que no son un fichero
    anexos: set[str] = field(default_factory=set)  # las asignaciones hechas con `+=`


PALABRAS_CLAVE = {"then", "do", "else", "elif", "if", "while", "until", "!", "{", "}", "time"}
FINALES = {"done", "fi", "esac"}


def comandos(lex: Lexico) -> list[Comando]:
    salida: list[Comando] = []
    actual = Comando([], [], [], {}, [])
    heredoc_de = {h.indice_palabra: h for h in lex.heredocs}
    palabras = lex.palabras
    i = 0
    tuberia = False

    def cerrar(sep: str) -> None:
        nonlocal actual, tuberia
        if actual.argv or actual.salidas or actual.entradas or actual.asignaciones:
            actual.tras_tuberia = tuberia
            actual.separador = sep
            salida.append(actual)
        tuberia = sep in {"|", "|&"}
        actual = Comando([], [], [], {}, [])

    while i < len(palabras):
        p = palabras[i]
        if p.op and p.texto in SEPARADORES:
            cerrar(p.texto)
            i += 1
            continue
        if p.op and p.texto in {"<<", "<<-"}:
            if i + 1 in heredoc_de:
                actual.heredocs.append(heredoc_de[i + 1])
            i += 2
            continue
        if p.op and p.texto in REDIRECCIONES:
            destino = palabras[i + 1] if i + 1 < len(palabras) else Palabra("")
            if (
                actual.argv
                and actual.argv[-1].pegada_a_siguiente
                and actual.argv[-1].texto.isdigit()
            ):
                actual.argv.pop()  # `2>`: el numero es el descriptor, no un argumento
            if p.texto in {"<", "<<<", "<&", "<>"}:
                actual.entradas.append(destino)
                if p.texto == "<<<":
                    actual.textos.append(destino)
            else:
                actual.salidas.append((p.texto, destino))
            i += 2
            continue
        if not actual.argv and re.match(r"^[A-Za-z_][A-Za-z0-9_]*\+?=", p.texto) and not p.op:
            # `NAME=` y tambien `NAME+=` (append): el nombre es el base, sin el `+` (revisor quinta
            # pasada, B3/B9). Asi `PATH+=:x` pasa por `_exigir_nombres_de_entorno`.
            nombre, valor = p.texto.split("=", 1)
            actual.asignaciones[nombre.rstrip("+")] = Palabra(valor, glob=False)
            if nombre.endswith("+"):
                actual.anexos.add(nombre[:-1])
            i += 1
            continue
        if not actual.argv and p.texto in PALABRAS_CLAVE:
            i += 1
            continue
        if not actual.argv and p.texto in FINALES:
            i += 1
            continue
        actual.argv.append(p)
        i += 1
    cerrar("")
    return salida


# ------------------------------------------------------------------------ el analisis de bash
LECTOR_DE_METADATOS = {
    "stat", "ls", "dir", "du", "df", "sha256sum", "sha1sum", "sha512sum", "md5sum", "b2sum",
    "cksum", "test", "[", "realpath", "readlink", "basename", "dirname", "mkdir", "touch",
    "echo", "printf", "true", "false", "pwd", "export", "unset", "sleep", "date", "which",
    "type", "command", "cd", "rmdir", "ln", "chmod", "tree", "local", "declare", "read",
    "set", "shift", "return", "exit", "wait", "kill", "jobs", "env", "uname", "whoami",
    "hostname", "nproc", "seq", "tty", "clear", "hash", "alias", "help", "history",
}  # fmt: skip
# No leen el contenido de sus argumentos de ruta (o el del proyecto, que es su puerta).
# (`ffprobe` salio en `trabajo/guardia-ffmpeg`: lo decide `_analizar_ffmpeg`, por lista cerrada.)
SIN_LECTURA_DE_RUTAS = {"make", "rm", "mv", "curl", "wget", "gh", "uv", "cmake"}
RECURSIVOS_CON_IGNORE = {"rg"}
ARCHIVADORES = {"tar", "zip", "7z", "7za"}
INTERPRETES = {"python", "python3", "py", "node", "perl", "ruby", "deno", "bun", "Rscript"}
SHELLS = {"bash", "sh", "zsh", "dash"}
SUSTITUCIONES_COMO_MAIN = re.compile(
    r"^\s*(git\s+(rev-parse(\s+[-\w./^{}~@]+)+|branch\s+--show-current"
    r"|merge-base(\s+[-\w./]+){2}|describe(\s+[-\w./=]+)*|log\s+-1(\s+--format=%\w+)?(\s+[-\w./]+)*"
    r"|symbolic-ref\s+--short\s+HEAD)|date(\s+[-+][^|;&]*)?|whoami|hostname|nproc)\s*$"
)  # las de antes de D3: solo para la primera pasada (`Contexto.como_main`)
# `$(...)` cuya salida no es una ruta: un sha, una rama, una fecha. De `git rev-parse`, solo sus
# formas que dan eso: con `--git-dir`, `--show-cdup`... da una ruta, y lo que no es una revision
# lo repite tal cual (D3, `trabajo/conectores-y-decimales`).
SUSTITUCIONES_SIN_RUTA = re.compile(
    r"^\s*(git\s+(rev-parse(\s+(--short(=\d+)?|--verify|--quiet|-q|--abbrev-ref|--is-[-\w]+"
    r"|--symbolic-full-name|((origin/)?main|(ORIG_|FETCH_|MERGE_)?HEAD|@|[0-9a-f]{7,40}"
    r"|(origin/)?(trabajo|feature|fix|stable)/\w[-\w.]*|@\{u(pstream)?\}"
    r"|refs/(heads|remotes|tags)(/\w[-\w]*(\.\w[-\w]*)*)+)([~^]\d*|\^\{\w*\}|@\{\w+\})*))+"
    r"|branch\s+--show-current"
    r"|merge-base(\s+[-\w./]+){2}|describe(\s+[-\w./=]+)*|log\s+-1(\s+--format=%\w+)?(\s+[-\w./]+)*"
    r"|symbolic-ref\s+--short\s+HEAD)|date(\s+[-+][^|;&]*)?|whoami|hostname|nproc)\s*$"
)
CODIGO_QUE_RECORRE = re.compile(r"\b(os\.walk|walk|glob|rglob|iterdir|listdir|scandir)\s*\(")
SCRIPTS_CON_PUERTA = {"scripts/huso_por_velas.py"}  # leen solo las filas `dev` (ADR-0039 §5)
CLI_QUE_IMPRIME_CRUDA = {
    ("corpus", "frames", "show"),
    ("corpus", "transcript", "show"),
    ("kb", "at"),
}


@dataclass
class Contexto:
    politica: Politica
    cwd: str
    variables: dict[str, list[str]] = field(default_factory=dict)
    rama: str | None = None
    rama_leida: bool = False
    profundidad: int = 0
    # Para `exigir_ejecucion_verificable`: los comandos de ESTE nivel (lo que va antes y a la vez
    # de una ejecucion), su lexico (sus sustituciones), si el nivel corre dentro de un `$(...)` y
    # si es PowerShell.
    secuencia: list[Comando] = field(default_factory=list)
    posicion: int = 0
    nivel: Lexico | None = None
    en_sustitucion: bool = False
    powershell: bool = False
    # Si el texto es CODIGO -un guion de shell, `bash -c`- y no la linea de la sesion: ahi toda
    # consulta de CI se niega, con espera o sin ella (`exigir_sin_espera_a_la_ci`).
    en_codigo: bool = False
    # El `cd` que la guardia no sigue: se niega al acabar el nivel, para que hable antes la regla
    # propia de lo que va detras (`_destino_del_cd`).
    cd_sin_seguir: BloqueoError | None = None
    # La primera de las dos pasadas de `decidir`: las variables valen lo que valian antes de D3
    # (`trabajo/conectores-y-decimales`). Lo que D3 deja de saber lo niega un lector; hay reglas
    # que con lo desconocido no dicen nada; con las dos pasadas, D3 solo puede anadir negativas.
    como_main: bool = False
    # La primera orden es el `cwd=` de un lanzador de Python: si esa carpeta no existe, la llamada
    # falla y no corre nada en otra.
    cwd_de_python: bool = False

    def olvidar(self, nombre: str) -> None:
        if not self.como_main:
            self.variables.pop(nombre, None)

    def rama_actual(self) -> str:
        if not self.rama_leida:
            self.rama_leida = True
            try:
                r = subprocess.run(
                    ["git", "symbolic-ref", "--short", "-q", "HEAD"],
                    cwd=self.politica.raiz,
                    capture_output=True,
                    encoding="utf-8",
                    timeout=10,
                    check=False,
                )
                self.rama = r.stdout.strip()
            except (OSError, subprocess.SubprocessError):
                self.rama = ""
        return self.rama or ""


class DinamicoError(Exception):
    """Una palabra cuyo valor solo se sabe al ejecutar."""


def resolver(p: Palabra, ctx: Contexto, lex: Lexico, max_valores: int = 256) -> list[str]:
    """Los valores posibles de una palabra (con globs expandidos), o `DinamicoError`."""
    valores = [""]
    for trozo in re.split(r"(\x00[SV][^\x00]*\x00)", p.texto):
        if not trozo:
            continue
        if trozo.startswith("\x00S"):
            interior = lex.sustituciones[int(trozo[2:-1])]
            if re.match(r"^\s*pwd\s*$", interior):
                opciones = [ctx.cwd]
            elif re.match(r"^\s*git\s+rev-parse\s+--show-toplevel\s*$", interior):
                opciones = [str(ctx.politica.raiz)]
            elif (SUSTITUCIONES_COMO_MAIN if ctx.como_main else SUSTITUCIONES_SIN_RUTA).match(
                interior
            ):
                opciones = ["x"]
            else:
                raise DinamicoError(f"$({interior.strip()})")
        elif trozo.startswith("\x00V"):
            nombre = trozo[2:-1]
            if nombre.startswith("'"):  # una comilla ANSI-C con escapes (`tokenizar`)
                raise DinamicoError(f"${nombre}")
            base = re.split(r"[:#%/^,@\[]", nombre, maxsplit=1)[0]
            # `${S:-ruta}`, `${S%x}`...: su valor no es el de `S`. Y `OLDPWD` cambia con cada `cd`.
            if not ctx.como_main and (base != nombre or base == "OLDPWD"):
                raise DinamicoError(f"${{{nombre}}}")
            if base in VARIABLES_NO_RUTA:
                opciones = ["0"]
            elif base in ctx.variables:
                opciones = ctx.variables[base]
            elif base == "PWD":
                opciones = [ctx.cwd]
            elif base == "CLAUDE_PROJECT_DIR":
                opciones = [str(ctx.politica.raiz)]
            elif base in os.environ and base == nombre:
                opciones = [os.environ[base]]
            else:
                raise DinamicoError(f"${nombre}")
        else:
            opciones = [trozo]
        valores = [v + o for v in valores for o in opciones]
        if len(valores) > max_valores:
            raise DinamicoError(p.texto)
    if valores and valores[0].startswith("~"):
        valores = [_tilde_de_bash(v, ctx.cwd) for v in valores]  # `~+`, `~-` (guardia-alias)
    # Las llaves (`'<raiz>/'{a,b}`) las expande bash ANTES de ejecutar: cada resultado es una ruta
    # mas (C, `trabajo/guardia-g1`; GUARDIA-ALIAS.md §9, b6). El tokenizador quita las comillas,
    # asi que unas llaves entre comillas tambien se expanden aqui: negar por defecto.
    if "{" in p.texto:
        valores = [x for v in valores for x in _llaves(v, max_valores)]
        if len(valores) > max_valores:
            raise DinamicoError(p.texto)
    if not p.glob:
        return valores
    expandidos: list[str] = []
    for v in valores:
        patron = _absoluta(v, ctx.cwd)
        encontrados = globmod.glob(patron, recursive=True)
        expandidos.extend(encontrados or [v])
        if len(expandidos) > 5000:
            raise DinamicoError(f"{v} (el glob abarca demasiados ficheros)")
    return expandidos


# Respuesta del consultor a la PARADA 2 de `trabajo/guardia-alias` (2026-10-24), punto 1: formas
# de la raiz que el revisor encontro abiertas (GUARDIA-ALIAS.md §9, b2 a b5), cada una con su
# linea: `/proc/cygdrive/c/` (el alias de unidad de MSYS, como `/c/` y `/cygdrive/c/`), `~+` y
# `~-` de bash (`$PWD` y `$OLDPWD`), la unidad sin barra `C:x` y `FileSystem::` de PowerShell.
_UNIDAD_MSYS = re.compile(r"^/(?:proc/cygdrive/|cygdrive/)?([a-zA-Z])(/.*)?$")
_TILDE_DE_PILA = re.compile(r"^~([+-])(\d*)(?=[\\/]|$)")
_PROVEEDOR_FS = re.compile(r"(?i)^(?:microsoft\.powershell\.core\\)?filesystem::")
# Pasada corta del revisor (GUARDIA-ALIAS.md §12): `/proc/self/cwd/` es el directorio de trabajo,
# como `~+`; el de otro proceso, o `root`, `fd`, `exe`..., no se sabe al inspeccionar. Solo esos
# ENLACES de `/proc`: `/proc/self/status` o `cmdline` no llevan a ningun fichero.
_PROCESO = re.compile(r"^(self|thread-self|\d+)$")
_ENLACES_DE_PROC = frozenset({"cwd", "root", "fd", "exe", "map_files", "task"})


def _sin_disfraz_posix(ruta: str, cwd: str) -> str:
    """Una ruta con UNA barra inicial, sin `//` ni `/./` ni `..` (los disfraces de `/proc/cygdrive/`
    que abren en Git Bash: revisor, pasada corta, b1), y `/proc/self/cwd/` como el directorio de
    trabajo (b2). Se recorre tramo a tramo y `..` se resuelve DESPUES de traducir `cwd`, como lo
    resuelve el sistema: `/proc/self/cwd/..` es el padre del directorio de trabajo (pasada minima,
    c1). Una con dos barras iniciales (`//?/`, `//servidor/`) no se toca aqui."""
    if not ruta.startswith("/") or ruta.startswith("//"):
        return ruta
    tramos = [t for t in ruta.split("/") if t not in ("", ".")]
    pila: list[str] = []
    for i, tramo in enumerate(tramos):
        if tramo == "..":
            if pila:
                pila.pop()
            continue
        pila.append(tramo)
        if len(pila) == 3 and pila[0] == "proc" and _PROCESO.match(pila[1]):
            if pila[2] not in _ENLACES_DE_PROC:
                return ruta
            if pila[1] in {"self", "thread-self"} and pila[2] == "cwd":
                return "/".join([cwd, *tramos[i + 1 :]])
            return _no_canonizable(ruta)
    r = "/" + "/".join(pila)
    return r if _UNIDAD_MSYS.match(r) else ruta


def _tilde_de_bash(ruta: str, cwd: str) -> str:
    """`~` y `~usuario` por `expanduser`; `~+` es el directorio de trabajo; `~-` (`$OLDPWD`) y
    `~+N`/`~-N` (la pila de `pushd`) no se saben al inspeccionar: `_no_canonizable`."""
    m = _TILDE_DE_PILA.match(ruta)
    if not m:
        return os.path.expanduser(ruta) if ruta.startswith("~") else ruta
    if m.group(1) == "+" and not m.group(2):
        return cwd + ruta[m.end() :]
    return _no_canonizable(ruta)


def _unidad_completa(ruta: str) -> str:
    """`D:x` absoluta, como la resuelve Windows (`GetFullPathNameW`, que es `os.path.abspath` en
    Windows): con el directorio de esa unidad. `realpath` (en `_canonica`) resuelve despues un
    `subst` o una unidad de red. Si no se puede, `_no_canonizable`."""
    try:
        return os.path.abspath(ruta)
    except (OSError, ValueError):
        return _no_canonizable(ruta)


def _relativa_a_unidad(ruta: str, cwd: str) -> str:
    """En Windows, `C:x` (la unidad sin barra) es relativa al directorio de ESA unidad: si es la
    del directorio de trabajo, cuelga de el; si es la del repositorio pero no la del trabajo, el
    directorio de esa unidad no se sabe: `_no_canonizable`; si es otra unidad, se canoniza como
    las demas (`_unidad_completa` y `realpath`) y se compara: con `subst` o una unidad de red,
    otra letra puede apuntar a una carpeta que contiene el repo (orden de cierre, punto 1)."""
    m = re.match(r"^([a-zA-Z]):(?![\\/])(.*)$", ruta, re.S)
    if os.name != "nt" or not m:
        return ruta
    unidad, resto = m.group(1).lower(), m.group(2)
    if cwd[1:2] == ":" and unidad == cwd[0].lower():
        return os.path.join(cwd, resto)
    if unidad != str(RAIZ)[0].lower():
        return _unidad_completa(ruta)
    return _no_canonizable(ruta)


def _sin_proveedor(ruta: str) -> str:
    """PowerShell: `FileSystem::C:\\x` y `Microsoft.PowerShell.Core\\FileSystem::C:\\x` son
    `C:\\x`."""
    return _PROVEEDOR_FS.sub("", ruta)


def _lecturas_de_la_herramienta(texto: str) -> list[str]:
    """El texto de un comando tal como llega y con un nivel de `\\` menos: la herramienta Bash de
    Claude Code vuelve `\\\\` una sola barra ANTES de bash, tambien entre comillas simples
    (revisor de `trabajo/guardia-alias`, a1 y b1; respuesta a la PARADA 2, punto 0)."""
    menos = texto.replace("\\\\", "\\")
    return [texto] if menos == texto else [texto, menos]


class RutaCanonica(str):
    """La forma canonica de una ruta (la que se compara, como siempre) que recuerda ademas su forma
    TEXTUAL: absoluta y sin prefijos, pero SIN resolver enlaces ni uniones. Decision D1 de
    `trabajo/guardia-enlaces` (docs/validation/GUARDIA-ENLACES.md): una ruta se decide por todas
    sus formas, porque un enlace de dentro del repo que apunta fuera saca la canonica de la raiz
    (GUARDIAS-HOLDOUT.md §17). Es un `str`: lo que se calcula de ella con `os.path` es un `str` sin
    la forma textual, y entonces deciden la canonica y la estructura (`Politica.relativas`)."""

    textual: str

    def __new__(cls, canonica: str, textual: str) -> RutaCanonica:
        nueva = super().__new__(cls, canonica)
        nueva.textual = textual
        return nueva


def _textual(ruta: str) -> str:
    """La forma textual de una ruta que puede ser una `RutaCanonica` (D1), o la ruta misma."""
    return getattr(ruta, "textual", ruta)


def _sin_resolver(ruta: str) -> str:
    """Lo que hace `_canonica` antes de `realpath`: sin prefijos, sin puntos ni espacios finales y
    normalizada, y en Windows con los nombres cortos 8.3 expandidos (`_nombres_largos`), pero sin
    resolver enlaces ni uniones. Se llama despues de `_canonica`, que ya habria negado lo no
    canonizable."""
    r = ruta
    if os.name == "nt":
        r = _nombres_largos(_FINALES.sub("", os.path.normpath(_sin_prefijos(r))))
    return os.path.normpath(r)


def _nombres_largos(ruta: str) -> str:
    """En Windows, `ruta` con sus tramos 8.3 (`KNOWLE~1`) expandidos por `GetLongPathNameW`, que
    cambia el NOMBRE de cada tramo y no sigue uniones ni enlaces (revisor de
    `trabajo/guardia-enlaces`, B1: sin esto, un enlace de dentro hacia un nombre sin anclaje,
    escrito con un tramo 8.3 por encima, no lo veia ninguna forma). Expande el prefijo mas largo
    que existe y deja la cola como esta; sin `~`, o si no se puede, la ruta tal cual."""
    if sys.platform != "win32":  # asi, y no con `os.name`, mypy en Linux no mira `windll`
        return ruta
    if "~" not in ruta or not os.path.isabs(ruta):
        return ruta
    import ctypes

    cabeza, cola = ruta, ""
    while True:
        buffer = ctypes.create_unicode_buffer(32768)
        if ctypes.windll.kernel32.GetLongPathNameW(cabeza, buffer, 32768):
            return os.path.join(buffer.value, cola) if cola else buffer.value
        padre, tramo = os.path.split(cabeza)
        if not tramo or padre == cabeza:
            return ruta
        cabeza, cola = padre, os.path.join(tramo, cola) if cola else tramo


def _absoluta(ruta: str, cwd: str) -> str:
    r = _sin_disfraz_posix(ruta.strip(), cwd)
    m = _UNIDAD_MSYS.match(r)
    if m:
        r = f"{m.group(1).upper()}:{m.group(2) or '/'}"
    elif r.startswith("~"):
        r = _tilde_de_bash(r, cwd)
    r = _relativa_a_unidad(r, cwd)
    textual = r
    relativa = not os.path.isabs(r) or re.match(r"^[\\/](?![\\/])", r)
    if relativa and not re.match(r"^[a-zA-Z]:", r):
        textual = os.path.join(_textual(cwd), r)  # D1: colgada del directorio de trabajo TEXTUAL
        r = os.path.join(cwd, r)
    canonica = _canonica(r)
    return RutaCanonica(canonica, _sin_resolver(textual))


# ------------------------------------------------------------------ la ruta canonica
# Por que: la fase 0 de `trabajo/guardia-alias` (docs/validation/GUARDIA-ALIAS.md §0) midio 123
# lecturas protegidas que pasaban porque la ruta se comparaba POR SU TEXTO: la raiz escrita con
# `\\?\`, `//?/`, un UNC a la propia maquina, `\\?\UNC\`, su nombre corto 8.3 o un punto final no
# empezaba por la raiz, y la politica la daba por «fuera». Respuesta del consultor a la PARADA 1,
# puntos 0-3 y 6: `_canonica` dentro de `_absoluta` (por donde pasan todas las herramientas),
# `os.path.realpath` (8.3, puntos y espacios finales, enlaces y uniones) mas los prefijos a mano,
# la propia maquina por lista cerrada con su nombre LEIDO en el hook, lo que no se puede
# canonizar se niega, y los prefijos y el 8.3 solo en Windows.
_PROPIA_MAQUINA = frozenset({"localhost", "127.0.0.1", "::1", "."})
_FINALES = re.compile(r"(?<=[^\\/ .])[ .]+(?=[\\/]|$)")  # Windows los quita al abrir


def _propia_maquina() -> frozenset[str]:
    equipo = socket.gethostname().lower()
    return _PROPIA_MAQUINA | {equipo, equipo.split(".", 1)[0]}


def _no_canonizable(ruta: str) -> str:
    raise BloqueoError(
        f"la ruta `{ruta}` no se puede canonizar (un recurso de otra maquina, un dispositivo o un "
        "volumen por su nombre): la guardia no sabe si cae bajo la raiz del repositorio.\n"
        f"Regla: {R_ALIAS}.\nComo reescribirlo: la ruta normal desde la raiz (`C:\\...`) o "
        "relativa al directorio de trabajo."
    )


def _sin_prefijos(ruta: str) -> str:
    """En Windows, la ruta sin el prefijo de dispositivo (`\\\\?\\`, `//?/`, `\\\\.\\` ante una
    unidad) ni el UNC a la propia maquina (`\\\\<equipo>\\C$\\...` -> `C:\\...`). Un prefijo sin
    nada detras, o un servidor sin recurso, no nombra ningun fichero y se deja como esta (un
    literal de un guion); lo demas que empieza por dos barras es `_no_canonizable`."""
    s = ruta.replace("/", "\\")
    m = re.match(r"^\\\\([?.])\\(.*)$", s, re.S)
    if m:
        clase, resto = m.groups()
        if not resto:
            return ruta
        if re.match(r"^[a-zA-Z]:(\\|$)", resto):
            return resto
        if clase == "?":
            if not resto.upper().startswith("UNC\\"):
                return _no_canonizable(ruta)  # GLOBALROOT, Volume{...}
            s = "\\\\" + resto[4:]
    m = re.match(r"^\\\\([^\\]+)\\([^\\]+)(\\.*)?$", s, re.S)
    if not m:
        return ruta
    equipo, recurso, cola = m.groups()
    if equipo.lower() in _propia_maquina() and re.fullmatch(r"[a-zA-Z]\$", recurso):
        return f"{recurso[0]}:{cola or chr(92)}"
    return _no_canonizable(ruta)


def _canonica(ruta: str) -> str:
    """La forma canonica de una ruta: la que se compara con la raiz. Absoluta, `realpath`
    (resuelve el nombre corto 8.3, los puntos y espacios finales, enlaces y uniones, y la cola que
    no existe tras el prefijo mas largo que si), y en Windows sin prefijos de dispositivo ni UNC a
    la propia maquina. Una ruta relativa (solo `C:x`, relativa a la unidad) no se toca."""
    r = ruta
    if os.name == "nt":
        r = _FINALES.sub("", os.path.normpath(_sin_prefijos(r)))
    if not os.path.isabs(r):
        return os.path.normpath(r)
    try:
        real = _realpath(r)
    except ValueError:  # un caracter nulo: no es una ruta que se pueda abrir
        return os.path.normpath(r)
    except OSError:  # riesgo residual declarado (GUARDIA-ALIAS.md): la forma sin prefijos
        return os.path.normpath(r)
    return _tras_realpath(real)


def _realpath(ruta: str) -> str:
    """`os.path.realpath`, aparte para que el test pueda simular una unidad (`subst`, de red)."""
    return os.path.realpath(ruta)


def _tras_realpath(real: str) -> str:
    """Lo que da `realpath`, otra vez sin prefijos: una unidad mapeada a la propia maquina sale
    como `\\\\equipo\\C$\\...`, que tiene que compararse como `C:\\...` (revisor, pasada minima
    previa al cierre, m1)."""
    if os.name == "nt":
        return os.path.normpath(_sin_prefijos(real))
    return os.path.normpath(real)


def candidatos_de_ruta(valor: str) -> Iterator[str]:
    """Las rutas que puede esconder un argumento: el mismo, `--x=ruta`, `rev:ruta` y `@ruta`."""
    yield valor
    # Lo de detras del `=` solo si no queda en blanco: `_absoluta` quita los espacios y un vacio es
    # el directorio de trabajo, asi que el patron `"HUSO_CORTE ="` de un `grep -r` recorria la raiz
    # entera (`trabajo/guardia-g1`, K4, GUARDIA-G1.md §1.d; respuesta del consultor a la PARADA,
    # punto 4). El argumento ENTERO en blanco sigue mirandose: ese si lo recibe el programa.
    if "=" in valor and valor.split("=", 1)[1].strip():
        yield valor.split("=", 1)[1]
    m = re.match(r"^[^:/\\]{2,}:(.+)$", valor)
    if m and not m.group(1).startswith("//"):  # `https://...` no es `rev:ruta` (guardia-alias)
        yield m.group(1)
    if valor.startswith("@"):
        yield valor[1:]


def analizar_bash(texto: str, ctx: Contexto) -> None:
    """Lanza `BloqueoError` si el comando lee algo protegido, hace algo prohibido o no se puede
    decidir y podria leer algo protegido."""
    if ctx.profundidad > 4:
        raise BloqueoError("demasiados niveles de `bash -c` o `$(...)` anidados para decidir")
    exigir_sin_crudo(texto, "el comando")
    lex = tokenizar(texto)
    exigir_sin_espera_a_la_ci(texto, ctx)  # antes que las demas: su motivo es el que cuenta
    # La comprobacion de `(( ... ))` mira el texto, pero el CUERPO de un heredoc es datos, no codigo
    # se le quita antes para no negar un heredoc que lleve `((` en una linea (revisor sexta pasada,
    # A3; cuarta pasada A5).
    sin_heredocs = texto
    for h in lex.heredocs:
        if h.cuerpo:
            sin_heredocs = sin_heredocs.replace(h.cuerpo, "")
    _exigir_sin_aritmetica(sin_heredocs)
    for h in lex.heredocs:
        if not h.con_comillas and "\\" in h.cuerpo:
            raise BloqueoError(
                f"un heredoc con delimitador sin comillas (`<<{h.delimitador}`) y `\\` dentro.\n"
                f"Regla: {R_HEREDOC}.\nComo reescribirlo: `<<'{h.delimitador}'`, o el fichero "
                "con la herramienta Write."
            )
    for interior in lex.sustituciones:
        analizar_bash(interior, _sub(ctx, en_sustitucion=True))
    bucle: str | None = None
    secuencia = comandos(lex)
    for posicion, cmd in enumerate(secuencia):
        ctx.secuencia, ctx.posicion, ctx.nivel = secuencia, posicion, lex
        _exigir_nombres_de_entorno(cmd)
        _exigir_expansiones_sin_orden_dentro(cmd, ctx)
        for nombre, valor in cmd.asignaciones.items():
            try:
                ctx.variables[nombre] = resolver(valor, ctx, lex)
            except DinamicoError:
                ctx.variables.pop(nombre, None)
            # `S+=x`: su valor ya no es ni el de antes ni `x`. Y en `S=x cat $S`, bash pone `$S`
            # antes de asignar: tampoco es `x`.
            if nombre in cmd.anexos or cmd.argv:
                ctx.olvidar(nombre)
        if not cmd.argv:
            # Un `<` sin programa a su lado: detras de un bloque (`{ ...; } < f`, `done < f`) o
            # solo, dentro de `$(<f)`. Lee el fichero igual (D3, `trabajo/conectores-y-decimales`).
            for destino in cmd.entradas:
                if not any(destino is texto_suelto for texto_suelto in cmd.textos):
                    _exigir_legible(destino, ctx, lex, "redireccion de entrada")
            continue
        cabeza = cmd.argv[0].texto
        if cabeza == "for" and len(cmd.argv) >= 3 and cmd.argv[2].texto == "in":
            bucle = cmd.argv[1].texto
            _exigir_for(bucle)
            valores: list[str] = []
            try:
                for p in cmd.argv[3:]:
                    valores.extend(resolver(p, ctx, lex))
                ctx.variables[bucle] = valores
            except DinamicoError:
                ctx.variables.pop(bucle, None)
            continue
        if cabeza == "for":
            # `for NAME; do ...` (sin `in`) itera los posicionales y fija NAME igual (revisor
            # quinta pasada, B3): su variable pasa por la lista cerrada como la del `for ... in`.
            if len(cmd.argv) >= 2 and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", cmd.argv[1].texto):
                _exigir_for(cmd.argv[1].texto)
            continue
        analizar_comando(cmd, ctx, lex)
        _olvidar_lo_que_fija(cmd, ctx)
    if ctx.cd_sin_seguir is not None:
        raise ctx.cd_sin_seguir


def _exigir_expansiones_sin_orden_dentro(cmd: Comando, ctx: Contexto) -> None:
    """`${S:-$(<f)}`: la orden de dentro corre y la guardia no la ve, asi que se niega. Y con
    `${S:=ruta}` la variable cambia de valor: deja de saberse."""
    redirigidas = [d for _, d in cmd.salidas]
    for p in [*cmd.argv, *cmd.asignaciones.values(), *cmd.entradas, *redirigidas]:
        for nombre in re.findall(r"\x00V([^\x00]*)", p.texto):
            if not nombre.startswith("'") and ("$(" in nombre or "`" in nombre):
                raise BloqueoError(
                    f"`${{{nombre}}}` lleva una orden dentro.\nRegla: {R_FORMAS}.\n"
                    "Como reescribirlo: la orden en su linea, sin valor por defecto."
                )
            m = re.match(r"(\w+)(?:\[[^\]]*\])?:?=", nombre)
            if m:
                ctx.olvidar(m.group(1))


def _olvidar_lo_que_fija(cmd: Comando, ctx: Contexto) -> None:
    """Tras `read S`, `printf -v S ...` o `mapfile S`, el valor de `S` no es el que se sabia."""
    palabras = [a.texto for a in cmd.argv if a.texto not in {"builtin", "command"}]
    if palabras[:1] == ["printf"]:
        if not any(x.startswith("-v") for x in palabras):
            return
    elif not {"read", "mapfile", "readarray", "getopts", "let"}.intersection(palabras[:1]):
        return
    for palabra in palabras[1:]:
        nombre = palabra.split("[")[0]  # `S[0]` es `S`
        for x in (nombre, re.sub(r"^-[a-zA-Z]", "", nombre)):  # `-vS`, `-aS`
            ctx.olvidar(x)


def _sub(
    ctx: Contexto, en_sustitucion: bool | None = None, powershell: bool | None = None
) -> Contexto:
    """Un contexto para analizar codigo anidado (`$(...)`, `bash -c`, un guion de shell)."""
    sub = Contexto(ctx.politica, ctx.cwd, dict(ctx.variables), ctx.rama, ctx.rama_leida)
    sub.profundidad = ctx.profundidad + 1
    sub.en_sustitucion = ctx.en_sustitucion if en_sustitucion is None else en_sustitucion
    sub.powershell = ctx.powershell if powershell is None else powershell
    sub.en_codigo = ctx.en_codigo
    sub.como_main = ctx.como_main
    return sub


def _valores(p: Palabra, ctx: Contexto, lex: Lexico) -> list[str] | None:
    try:
        return resolver(p, ctx, lex)
    except DinamicoError:
        return None


# Las opciones de `uv run` (uv 0.9): las que toman valor y las que no. Una que no esta en ninguna de
# las dos se niega: sin saber si toma valor, no se sabe que programa ejecuta (lista cerrada).
UV_RUN_CON_VALOR = frozenset({
    "--with", "-w", "--with-requirements", "--with-editable", "--python", "-p", "--group",
    "--only-group", "--no-group", "--extra", "--no-extra", "--directory", "--project",
    "--env-file", "--package", "--index", "--default-index", "--index-url", "--extra-index-url",
    "--find-links", "-f", "--config-file", "--cache-dir", "--exclude-newer", "--index-strategy",
    "--keyring-provider", "--resolution", "--prerelease", "--link-mode", "--python-platform",
    "--color", "--refresh-package", "--reinstall-package", "--upgrade-package", "-P",
    "--no-binary-package", "--no-build-package", "--config-setting", "-C",
    "--allow-insecure-host",
})  # fmt: skip
UV_RUN_SIN_VALOR = frozenset({
    "--no-sync", "--frozen", "--locked", "--isolated", "--no-project", "--script", "-s",
    "--gui-script", "--quiet", "-q", "--verbose", "-v", "--offline", "--active", "--no-active",
    "--all-extras", "--no-dev", "--dev", "--all-groups", "--no-default-groups",
    "--all-packages", "--no-env-file", "--no-editable", "--exact", "--inexact", "--no-cache",
    "-n", "--native-tls", "--no-progress", "--no-config", "--compile-bytecode", "--refresh",
    "--upgrade", "-U", "--reinstall", "--no-build-isolation", "--no-sources", "--no-build",
    "--no-binary", "--no-python-downloads", "--managed-python", "--no-managed-python",
    "--preview", "--no-preview", "--show-resolution",
})  # fmt: skip


def _saltar_opciones(argv: list[Palabra], con_valor: set[str]) -> list[Palabra]:
    while argv and argv[0].texto.startswith("-") and argv[0].texto != "-":
        if argv[0].texto == "--":
            return argv[1:]
        argv = argv[2:] if argv[0].texto in con_valor else argv[1:]
    return argv


class IndecidibleError(Exception):
    """Una via que no sabe que se ejecutara: lo decide `exigir_ejecucion_verificable`."""


# Las opciones de cada envoltorio, cerradas: (las que toman valor, las que no). Una que no esta se
# niega, porque sin saber si toma valor no se sabe que programa corre (revisor, A3).
OPCIONES_DE_ENVOLTORIO: dict[str, tuple[set[str], set[str]]] = {
    "timeout": (
        {"-s", "--signal", "-k", "--kill-after"},
        {"--preserve-status", "--foreground", "-v", "--verbose"},
    ),
    "nice": ({"-n", "--adjustment"}, set()),
    "stdbuf": ({"-i", "-o", "-e", "--input", "--output", "--error"}, set()),
    "exec": ({"-a"}, {"-c", "-l"}),
    "nohup": (set(), set()),
    "command": (set(), {"-p"}),
    "builtin": (set(), set()),
    "noglob": (set(), set()),
    "time": (set(), {"-p"}),
    "uv": (set(UV_RUN_CON_VALOR), set(UV_RUN_SIN_VALOR) | {"--version", "-V", "--help", "-h"}),
}


def _opciones_cerradas(argv: list[Palabra], nombre: str) -> list[Palabra]:
    con_valor, sin_valor = OPCIONES_DE_ENVOLTORIO[nombre]
    while argv and argv[0].texto.startswith("-") and argv[0].texto != "-":
        t = argv[0].texto
        if t == "--":
            return argv[1:]
        clave, igual, _valor = t.partition("=")
        corta = (nombre == "nice" and re.fullmatch(r"-n?\d+", t)) or (
            nombre == "stdbuf" and re.fullmatch(r"-[ioe]\S+", t)
        )
        if clave in con_valor:
            argv = argv[1:] if igual else argv[2:]
        elif t in sin_valor or corta:
            argv = argv[1:]
        else:
            raise IndecidibleError(
                f"`{nombre} {t}`: una opcion que la guardia no conoce; sin saber si toma valor, "
                "no sabe que programa ejecuta"
            )
    return argv


def _envoltorios(argv: list[Palabra]) -> list[Palabra]:
    """`timeout 5 x`, `nice -n 5 x`, `/usr/bin/env A=1 x`, `uv -q run [--opciones] x`, `uvx x` ->
    `x`, con sus opciones (por el NOMBRE del programa, no por su texto: revisor, B1). Lo que no se
    sabe quitar con seguridad lanza `IndecidibleError`, y lo decide `exigir_ejecucion_verificable`
    (encargo de `trabajo/guion-mismo-comando`)."""
    while argv:
        if "\x00" in argv[0].texto:
            break
        c = _nombre_de_programa(argv[0].texto)
        if c == "timeout":
            argv = _opciones_cerradas(argv[1:], "timeout")
            if not argv:
                return []
            if not re.fullmatch(r"\d+(\.\d+)?[smhd]?", argv[0].texto):
                raise IndecidibleError(f"`timeout {argv[0].texto}`: no es una duracion literal")
            argv = argv[1:]
        elif c == "command" and len(argv) > 1 and argv[1].texto in {"-v", "-V"}:
            return []  # `command -v x` busca `x`, no lo ejecuta
        elif c in {"nice", "stdbuf", "exec", "nohup", "command", "builtin", "noglob", "time"}:
            argv = _opciones_cerradas(argv[1:], c)
        elif c == "env":
            argv = argv[1:]
            while argv and (argv[0].texto.startswith("-") or "=" in argv[0].texto):
                t = argv[0].texto
                if t in {"-S", "--split-string"} or t.startswith(("-S", "--split-string=")):
                    raise IndecidibleError(f"`env {t}` parte una cadena en un comando que no ve")
                if "\x00" in t:
                    raise IndecidibleError("`env` con un valor que se construye al ejecutarse")
                nombre = t.split("=", 1)[0]
                if not t.startswith("-") and not _nombre_admitido(nombre):
                    raise IndecidibleError(
                        f"`env {nombre}=...`: `{nombre}` no esta en la lista cerrada de nombres "
                        "de entorno (`NOMBRES_DE_ENTORNO`)"
                    )
                if t.split("=", 1)[0] in {"-C", "--chdir"}:
                    raise IndecidibleError(
                        f"`env {t}`: cambia el directorio de lo que ejecuta, y la guardia leeria "
                        "otro fichero (revisor, B6)"
                    )
                argv = argv[2:] if t in {"-u", "--unset"} else argv[1:]
        elif c in {"uv", "uvx"}:
            resto = _opciones_cerradas(argv[1:], "uv")  # las globales de `uv`
            textos = [a.texto for a in resto[:2]]
            if c == "uvx":
                pass
            elif textos[:1] == ["run"]:
                resto = resto[1:]
            elif textos == ["tool", "run"]:
                resto = resto[2:]
            else:
                break  # `uv sync`, `uv pip ...`: no ejecuta un programa de la rama
            argv = resto
            while argv and argv[0].texto.startswith("-"):
                t = argv[0].texto
                clave, igual, valor = t.partition("=")
                if clave in {"-m", "--module"}:  # `uv run -m x` es `python -m x`
                    modulo = [Palabra(valor)] if igual else []
                    return [Palabra("python"), Palabra("-m"), *modulo, *argv[1:]]
                dato = valor if igual else (argv[1].texto if len(argv) > 1 else "")
                if clave in {"--directory", "--project", "--env-file"} or (
                    clave in {"--with", "-w", "--with-editable", "--with-requirements"}
                    and re.search(r"[\\/]|^\.", dato)
                ):
                    raise IndecidibleError(
                        f"`uv run {clave}`: cambia el directorio, el entorno o los paquetes de lo "
                        "que ejecuta (un paquete local se construye con su propio codigo): "
                        "revisor, B6"
                    )
                argv = _opciones_cerradas(argv, "uv")
        else:
            break
    return argv


def _quitar_envoltorios(argv: list[Palabra]) -> list[Palabra]:
    """Lo mismo que `_envoltorios`, sin lanzar: para `solo_lectura.py`, que lo importa (revisor,
    A4). Lo que no se sabe quitar se devuelve tal cual."""
    try:
        return _envoltorios(argv)
    except IndecidibleError:
        return argv


def analizar_comando(cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    try:
        argv = _envoltorios(cmd.argv)
    except IndecidibleError as exc:
        que = " ".join(p.texto for p in cmd.argv[:3])
        exigir_ejecucion_verificable(ctx, lex, cmd, que, indecidible=str(exc))
        return
    if not argv:  # `exec < f`: no lanza nada, y deja `f` en la entrada de lo que sigue
        for destino in cmd.entradas:
            if not any(destino is texto_suelto for texto_suelto in cmd.textos):
                _exigir_legible(destino, ctx, lex, "redireccion de entrada")
        return
    if "\x00" in argv[0].texto:  # `$PY x.py`: el programa, si se sabe, es su valor
        vals = _valores(argv[0], ctx, lex)
        if vals is None or len(vals) != 1:
            exigir_ejecucion_verificable(
                ctx, lex, cmd, argv[0].texto, indecidible="el programa se construye al ejecutarse"
            )
        argv = [Palabra((vals or [""])[0]), *argv[1:]]
    if (
        argv[0].glob or re.search(r"\{[^}]*(,|\.\.)[^}]*\}", argv[0].texto)
    ) and _nombre_de_programa(argv[0].texto) not in {"[", "[[", "test"}:
        # `[`/`[[` (test, condicional) llevan el comodin `[` en su nombre pero son lectores: no se
        # construyen al ejecutarse (revisor cuarta/sexta pasada, B10/A2). Un glob real no casa.
        exigir_ejecucion_verificable(
            ctx,
            lex,
            cmd,
            argv[0].texto,
            indecidible="el programa lleva un comodin o una expansion de llaves: se construye al "
            "ejecutarse",
        )
    prog = os.path.basename(argv[0].texto).lower()
    for ext in (".exe", ".cmd", ".bat"):
        prog = prog.removesuffix(ext)
    args = argv[1:]
    # Un FICHERO de la rama como programa se decide por su contenido, aunque se llame como un
    # programa que la guardia trata por su nombre (`./git`, `sub/python`: revisor, B5).
    if _es_fichero_de_la_rama(argv[0].texto, ctx):
        lenguaje = _lenguaje_del_fichero(_absoluta(argv[0].texto, ctx.cwd))
        _exigir_guion(argv[0], args, cmd, ctx, lex, lenguaje, argv[0].texto)
        return

    if prog != "find":  # `find` lo mira al final de `_analizar_find`, despues de su `-exec`
        _lista_nombres_del_holdout(prog, args, cmd, ctx, lex)  # ADR-0088 (guardia-g1, punto e)
    if prog not in PROGRAMAS_FFMPEG:  # ffmpeg decide sus protocolos en su lista cerrada
        _exigir_urls_de_fichero(prog, args, ctx, lex)  # C (guardia-g1): `file:` es su ruta

    for destino in cmd.entradas:  # `< fichero` lee su contenido
        _exigir_legible(destino, ctx, lex, "redireccion de entrada")

    if prog == "cd":
        # `cd -P`/`-L`/`-e`/`-@` son opciones, no el destino (revisor cuarta pasada, cd -P/-L); `--`
        # marca el fin de las opciones y tampoco es el destino (revisor sexta pasada, E4).
        destinos = [a for a in args if not re.fullmatch(r"-[PLe@]+|--", a.texto)]
        if not destinos:  # `cd` (o solo opciones) a secas va a HOME (revisor, B4)
            ctx.cwd = _absoluta("~", ctx.cwd)
        else:
            ctx.cwd = _destino_del_cd(destinos, ctx, lex)
        return
    if prog == "git":
        _analizar_git(args, cmd, ctx, lex)
        return
    if prog == "rm":
        _analizar_rm(args, ctx, lex)
        return
    if prog == "make":
        _analizar_make(args, cmd, ctx, lex)
        return
    if prog in {"eval", "source", "."}:
        exigir_ejecucion_verificable(
            ctx, lex, cmd, prog, indecidible=f"`{prog}` ejecuta texto que solo se conoce al correr"
        )
    if prog == "xargs":
        _analizar_xargs(args, cmd, ctx, lex)
        return
    if prog == "find":
        _analizar_find(args, cmd, ctx, lex)
        return
    if prog == "botsito":
        que = " ".join(["botsito", *(a.texto for a in args[:2])])
        exigir_ejecucion_verificable(ctx, lex, cmd, que)
        _analizar_cli(args, ctx, lex)
        return
    if prog in SHELLS:
        _analizar_shell(prog, args, cmd, ctx, lex)
        return
    if prog in {"pytest", "py.test"}:
        _analizar_pytest(args, cmd, ctx, lex)
        return
    if _es_interprete(prog):
        _analizar_interprete(prog, args, cmd, ctx, lex)
        return
    if prog in {"pwsh", "powershell"}:
        _analizar_pwsh(prog, args, cmd, ctx, lex)
        return
    if prog == "cmd":
        exigir_ejecucion_verificable(
            ctx, lex, cmd, "cmd", indecidible="`cmd /c` ejecuta un comando que no se puede analizar"
        )
    if _es_fichero_programa(argv[0].texto, ctx):  # `./x.py`, `uv run x.py`
        lenguaje = _lenguaje_del_fichero(_absoluta(argv[0].texto, ctx.cwd))
        _exigir_guion(argv[0], args, cmd, ctx, lex, lenguaje, argv[0].texto)
        return
    if prog == "trap" and any(a.texto not in {"-p", "-l"} for a in args):
        exigir_ejecucion_verificable(
            ctx,
            lex,
            cmd,
            "trap",
            indecidible="`trap` guarda codigo que se ejecuta al final del comando, despues de "
            "todo lo demas",
        )
    programa = _fichero_de_programa(prog, args)
    if programa is not None:  # `awk -f x`, `sed -f x`: un fichero de lenguaje desconocido
        guiones = [(programa, "desconocido")]
        exigir_ejecucion_verificable(ctx, lex, cmd, f"{prog} {programa.texto}", guiones=guiones)
    modo = _modo_que_ejecuta(prog, args, ctx, lex)
    if modo is not None:  # gh, sort, awk o sed en una forma que ejecuta codigo (§1.21)
        exigir_ejecucion_verificable(ctx, lex, cmd, f"{prog} ...", indecidible=modo)
    if prog in BUILTINS_QUE_FIJAN:  # read, declare, let... fijan una variable (§1.27 punto 3)
        _exigir_builtin_que_fija(prog, args, cmd)
    if prog == "printf":  # `printf -v NOMBRE` y `-vNOMBRE` pegado (revisor cuarta pasada, B3)
        for idx, a in enumerate(args):
            if a.texto == "-v" and idx + 1 < len(args):
                _exigir_builtin_que_fija("printf", [args[idx + 1]], cmd)
            elif a.texto.startswith("-v") and len(a.texto) > 2:
                _exigir_builtin_que_fija("printf", [Palabra(a.texto[2:])], cmd)
    if (
        prog in BUILTINS_NO_ADMITIDOS
    ):  # un builtin fuera de la lista cerrada (§1.27.3; revisor 5a B1)
        exigir_ejecucion_verificable(
            ctx,
            lex,
            cmd,
            prog,
            indecidible=f"`{prog}` es un comando interno del shell fuera de la lista cerrada "
            "(no esta en `NO_EJECUTAN`, ni es un lector, ni fija una variable de la lista, ni es "
            "sintaxis admitida): puede cambiar el estado del shell o cargar codigo (`enable -f`, "
            "`shopt`, `ulimit`, `bind`...)",
        )
    if prog in PROGRAMAS_FFMPEG and not ctx.powershell:  # lista cerrada propia (cabecera, 3)
        _analizar_ffmpeg(prog, args, cmd, ctx, lex)
        return
    if not _no_ejecuta(prog):  # todo programa fuera de `NO_EJECUTAN` es una ejecucion
        _ejecucion_de_un_programa_desconocido(prog, args, cmd, ctx, lex)
    if prog in LECTOR_DE_METADATOS:
        return
    if prog == "wc":
        flags = [a.texto for a in args if a.texto.startswith("-")]
        if flags and all(re.fullmatch(r"-c|--bytes", f) for f in flags) and not cmd.tras_tuberia:
            return
    if prog == "certutil" and any(a.texto.lower() == "-hashfile" for a in args):
        return
    if prog in {"mv", "cp"}:
        _exigir_destino_al_final(prog, args, ctx, lex)
    if prog in {"mv", "cp", "rsync", "scp"}:
        sueltas = [a for a in args if not a.texto.startswith("-")]
        fuentes = sueltas[:-1]
        # `cp ruta{,.bak}`: el ultimo argumento son varios, y el origen va dentro.
        if sueltas and "{" in sueltas[-1].texto:
            fuentes = sueltas
        recursivo = prog != "mv" and any(
            re.fullmatch(r"-[a-zA-Z]*[rRa][a-zA-Z]*|--(rec|ar)[-\w]*", v)
            for v in _opciones_resueltas(args, ctx, lex)
        )
        for f in fuentes:
            _exigir_legible(f, ctx, lex, f"origen de `{prog}`", recursivo=recursivo)
        return
    if prog in SIN_LECTURA_DE_RUTAS:
        if prog == "curl":
            for a in args:
                if a.texto.startswith("@"):
                    _exigir_legible(
                        Palabra(a.texto[1:], a.glob), ctx, lex, "fichero que envia curl"
                    )
        return
    # Lo que queda LEE el contenido de sus argumentos de ruta.
    textos = [a.texto for a in args]
    resueltas = _opciones_resueltas(args, ctx, lex)
    # `grep -e "$S" -r3`, con S vacia: el argumento cuenta si va entre comillas. Se miran los dos.
    con_vacias = [v for a in args for v in _opciones_resueltas([a], ctx, lex) or [""]]
    flag_r = prog in {"grep", "egrep", "fgrep"} and any(
        _grep_recorre(argv) for argv in (textos, resueltas, con_vacias)
    )
    recursivo = prog in RECURSIVOS_CON_IGNORE or prog in ARCHIVADORES or flag_r
    respeta = prog in RECURSIVOS_CON_IGNORE and not any(
        re.fullmatch(r"--no-ignore\S*|-[a-zA-Z]*u[a-zA-Z]*", t) for t in textos
    )
    con_rutas = _exigir_args_legibles(args, ctx, lex, recursivo=recursivo, respeta_ignore=respeta)
    if recursivo and not con_rutas and prog in {"grep", "egrep", "fgrep", "rg"}:
        motivo = ctx.politica.motivo_ruta(ctx.cwd, recursivo=True, respeta_ignore=respeta)
        if motivo:
            raise BloqueoError(
                f"`{prog}` recursivo sin ruta recorre {ctx.cwd}, que alcanza material protegido."
                f"\nRegla: {motivo}.\nComo reescribirlo: dale una ruta que no lo contenga "
                "(`src`, `docs`, `knowledge/spec`...) o usa la herramienta Grep."
            )


def _opciones_resueltas(args: list[Palabra], ctx: Contexto, lex: Lexico) -> list[str]:
    """Los argumentos tal como los ve el programa: `S='-d recurse'; grep $S` son dos, y
    `grep -{n,r}`, otros dos. Lo que no se sabe resolver queda como esta escrito."""
    vistos: list[str] = []
    for a in args:
        if "\x00V" not in a.texto and "{" not in a.texto:
            vistos.append(a.texto)
            continue
        for v in _valores(a, ctx, lex) or [a.texto]:
            vistos.extend(v.split() if "\x00V" in a.texto else [v])
    return vistos


_GREP_LARGAS_CON_VALOR = (
    "--regexp", "--file", "--include", "--exclude", "--exclude-from", "--exclude-dir",
    "--max-count", "--after-context", "--before-context", "--context", "--label", "--devices",
    "--binary-files", "--group-separator",
)  # fmt: skip


def _grep_recorre(argv: list[str]) -> bool:
    """Si `grep` recorre carpetas: `-r`, tambien con numeros en su grupo (`-rn5`, `-3r`),
    `-d recurse`, `--directories=recurse` y las largas abreviadas. El patron (tras `-e` o `--`) no
    es una opcion, y `-d skip` y `-d read` no recorren."""
    if any(
        re.fullmatch(r"-[a-zA-Z]*[rR][a-zA-Z]*|--(dereference-)?recursive|-.*\x00S.*", t, re.S)
        for t in argv
    ):
        return True
    i = 0
    while i < len(argv) and argv[i] != "--":
        t, siguiente = argv[i], argv[i + 1] if i + 1 < len(argv) else ""
        i += 1
        if re.fullmatch(r"--(rec|der)[-\w]*", t):
            return True
        como: str | None = None
        if largo := re.fullmatch(r"--di[a-z]*(?:=(.*))?", t, re.S):
            como = largo.group(1)
        elif corto := re.fullmatch(r"-(?!-)([^-efmABCDd]*)([efmABCDd]?)(.*)", t, re.S):
            sueltas, con_valor, como = corto.groups()
            if "r" in sueltas or "R" in sueltas:
                return True
            if con_valor != "d":
                i += bool(con_valor and not como)  # su valor es el siguiente
                continue
        else:
            i += t.startswith("--") and any(x.startswith(t) for x in _GREP_LARGAS_CON_VALOR)
            continue
        if not como:
            como, i = siguiente, i + 1
        if not como or not ("skip".startswith(como) or "read".startswith(como)):
            return True
    return False


def _exigir_destino_al_final(prog: str, args: list[Palabra], ctx: Contexto, lex: Lexico) -> None:
    """`cp -t <destino> <origen>...`: la guardia toma el ultimo por destino y no lo mira."""
    if any(re.match(r"-[a-zA-Z]*t|--t", v) for v in _opciones_resueltas(args, ctx, lex)):
        raise BloqueoError(
            f"`{prog} -t` (`--target-directory`) lleva el destino delante, y el ultimo "
            f"argumento es un origen.\nRegla: {R_FORMAS}.\nComo reescribirlo: "
            f"`{prog} <origen>... <destino>`, con el destino al final."
        )


def _destino_del_cd(destinos: list[Palabra], ctx: Contexto, lex: Lexico) -> str:
    """La carpeta en que queda lo que sigue. Con otra orden detras, se niega el `cd` que vuelve
    atras, el que no se sabe adonde va y el que puede fallar sin cortarla: si falla, ella corre
    donde estaba (D3, `trabajo/conectores-y-decimales`)."""
    sigue = ctx.secuencia[ctx.posicion + 1 :]
    vals = _valores(destinos[0], ctx, lex)
    # `env cd x`, `nice cd x`: es otro proceso, y este shell no se mueve.
    orden = [a.texto for a in ctx.secuencia[ctx.posicion].argv]
    propio = next((x for x in orden if x not in {"builtin", "command", "-p", "--"}), "") == "cd"
    if ctx.cwd_de_python and ctx.posicion == 0:
        return _absoluta(vals[0], ctx.cwd) if vals and len(vals) == 1 else ctx.cwd
    if vals is None or len(vals) != 1 or len(destinos) > 1 or vals[0] == "-" or not propio:
        if sigue:
            ctx.cd_sin_seguir = ctx.cd_sin_seguir or BloqueoError(
                "un `cd` cuya carpeta no se puede saber (`cd -`, una variable, varias), con otra "
                f"orden detras.\nRegla: {R_FORMAS}.\n{COMO_CD}"
            )
        return ctx.cwd
    carpeta = _absoluta(vals[0], ctx.cwd)
    # Solo `&&`, de aqui al final, corta lo que sigue si el `cd` falla (y con el, su tuberia).
    ultima = len(ctx.secuencia)
    while ultima > ctx.posicion + 1 and _solo_escribe(ctx.secuencia[ultima - 1]):
        ultima -= 1
    cierres = [c.separador for c in ctx.secuencia[ctx.posicion : ultima - 1]]
    corta = not cierres or (cierres[0] == "&&" and {"&&", "|", "|&"}.issuperset(cierres))
    if sigue and not corta and not _bash_entraria(vals[0], ctx.cwd):
        ctx.cd_sin_seguir = ctx.cd_sin_seguir or BloqueoError(
            f"`cd {vals[0]}`: esa carpeta no existe, y si el `cd` falla lo que sigue corre donde "
            f"estaba.\nRegla: {R_FORMAS}.\n{COMO_CD}"
        )
    return carpeta


def _solo_escribe(cmd: Comando) -> bool:
    """`echo` y compania, sin leer ni escribir ningun fichero: da igual donde corran."""
    return (
        bool(cmd.argv)
        and cmd.argv[0].texto in {"echo", "printf", "true", "false", ":", "exit"}
        and not (cmd.entradas or cmd.salidas or any(a.glob for a in cmd.argv))
        and not re.search(
            r"\x00S|\x00V[^?\x00]|[*?\[{](?!\x00)", " ".join(a.texto for a in cmd.argv)
        )
    )


def _bash_entraria(destino: str, cwd: str) -> bool:
    """Si `cd destino` entra. Windows perdona un espacio o un punto al final de un nombre y un tramo
    que no existe antes de `..`; Git Bash no, y se queda donde estaba."""
    tramos = re.split(r"[\\/]", destino)
    if any(x not in {".", ".."} and x != x.strip().rstrip(".") for x in tramos):
        return False
    return all(
        os.path.isdir(_absoluta("/".join(tramos[:n]) or "/", cwd))
        for n, x in enumerate([*tramos, ".."])
        if x == ".." and n
    )


def _tras_opcion(args: list[Palabra], opciones: set[str]) -> str | None:
    """El valor de la primera de `opciones` (`--video v7` o `--video=v7`), o None."""
    for i, a in enumerate(args):
        clave, igual, valor = a.texto.partition("=")
        if clave.lower() in opciones:
            if igual:
                return valor
            if i + 1 < len(args):
                return args[i + 1].texto
    return None


def _exigir_args_legibles(
    args: list[Palabra], ctx: Contexto, lex: Lexico, recursivo: bool, respeta_ignore: bool = False
) -> bool:
    """Comprueba cada argumento como posible ruta. Devuelve si alguno era una ruta existente."""
    alguna = False
    for a in args:
        if a.texto.startswith("-") and "=" not in a.texto:
            continue
        valores = _valores(a, ctx, lex)
        if valores is None:
            texto_visible = re.sub(r"\x00[SV]([^\x00]*)\x00", r"$\1", a.texto)
            raise BloqueoError(
                f"el argumento `{texto_visible}` se construye al ejecutarse y este comando lee "
                f"contenido: no se puede decidir si llega a material protegido. {COMO_REESCRIBIR}"
            )
        for v in valores:
            for cand in candidatos_de_ruta(v):
                ruta = _absoluta(cand, ctx.cwd)
                if os.path.exists(ruta) or ctx.politica.motivo_fichero(ruta):
                    alguna = alguna or os.path.exists(ruta)
                    motivo = ctx.politica.motivo_ruta(ruta, recursivo, respeta_ignore)
                    # `2024-01=<ruta>`, `--velas=<ruta>` o los dos juntos no son una ruta: decide
                    # lo de detras de cada `=`.
                    while (
                        motivo == R_NAS100
                        and (detras := cand.partition("=")[2]).strip()
                        and not os.path.exists(ruta)
                    ):
                        cand, ruta = detras, _absoluta(detras, ctx.cwd)
                        motivo = ctx.politica.motivo_ruta(ruta, recursivo, respeta_ignore)
                    if motivo:
                        raise BloqueoError(f"leer el contenido de {cand}.\nRegla: {motivo}.")
    return alguna


def _exigir_legible(
    p: Palabra, ctx: Contexto, lex: Lexico, que: str, recursivo: bool = False
) -> None:
    valores = _valores(p, ctx, lex)
    if valores is None:
        raise BloqueoError(f"el {que} se construye al ejecutarse. {COMO_REESCRIBIR}")
    for v in valores:
        ruta = _absoluta(v, ctx.cwd)
        motivo = ctx.politica.motivo_ruta(ruta, recursivo=recursivo)
        if motivo:
            raise BloqueoError(f"{que}: {v}.\nRegla: {motivo}.")


# ----------------------------------------------------- el listado del holdout (ADR-0088)
# Por que (`trabajo/guardia-g1`, punto e; respuesta del consultor a la PARADA, puntos 0 y 1): cuatro
# ramas seguidas listaron la carpeta madre del holdout con un filtro detras (ERRORES-RECURRENTES.md,
# filas de activacion-a42, cases-rejilla y entorno-code) y la guardia lo dejaba: `ls`, `find`,
# `git ls-files`... no leen contenido. La condicion es el ALCANCE, no el filtro: un listado que
# imprime nombres de dentro de `holdout/{1,2,3}` -directo, recursivo desde cualquier carpeta que las
# contenga, o por un comodin que llegue dentro- se niega; el recuento (`| wc -l`) pasa.
_COMODIN = re.compile(r"[*?\[]")
# Lo que guarda una particion son casos: un comodin que casaria con uno se niega aunque hoy la
# carpeta solo tenga su README (negar por defecto; GUARDIA-G1.md §1.e).
_SONDA_DEL_HOLDOUT = "caso-eurusd-2000-01-01.yaml"
LISTADORES = frozenset({"ls", "dir", "vdir", "tree", "du", "find"})
_LS_TREE_CON_VALOR = {"--format", "--abbrev"}
_LS_FILES_CON_VALOR = {
    "-x", "--exclude", "-X", "--exclude-from", "--exclude-per-directory", "--with-tree", "--format",
}  # fmt: skip
_TREE_CON_VALOR = {"-L", "-P", "-I", "-o", "-H", "-T", "--filelimit", "--charset", "--sort"}
_DU_CON_VALOR = {
    "-d", "--max-depth", "-B", "--block-size", "-t", "--threshold", "--exclude", "-X",
    "--exclude-from", "--time-style",
}  # fmt: skip


def _llaves(patron: str, limite: int = 256) -> list[str]:
    """Las llaves de un comodin (`{a,b}`), expandidas como las expande bash o un Glob."""
    m = re.search(r"\{([^{}]*,[^{}]*)\}", patron)
    if not m:
        return [patron]
    salida: list[str] = []
    for opcion in m.group(1).split(","):
        salida += _llaves(patron[: m.start()] + opcion + patron[m.end() :], limite)
        if len(salida) > limite:
            break
    return salida


def _patron_a_regex(patron: str) -> re.Pattern[str]:
    """Un comodin (`**`, `*`, `?`, `[...]`) como regex, sin distinguir mayusculas (negar por
    defecto: en Windows no se distinguen)."""
    partes: list[str] = []
    i = 0
    while i < len(patron):
        if patron.startswith("**/", i):
            partes.append("(?:.*/)?")
            i += 3
        elif patron.startswith("**", i):
            partes.append(".*")
            i += 2
        elif patron[i] == "*":
            partes.append("[^/]*")
            i += 1
        elif patron[i] == "?":
            partes.append("[^/]")
            i += 1
        elif patron[i] == "[" and (fin := patron.find("]", i + 2)) != -1:
            interior = patron[i + 1 : fin]
            interior = "^" + interior[1:] if interior.startswith("!") else interior
            partes.append("[" + interior.replace("\\", "\\\\") + "]")
            i = fin + 1
        else:
            partes.append(re.escape(patron[i]))
            i += 1
    return re.compile("".join(partes), re.IGNORECASE | re.S)


def _candidatos_del_holdout(politica: Politica, base: str | None = None) -> list[str] | None:
    """Las rutas (normalizadas) que un comodin podria nombrar dentro de `holdout/{1,2,3}`: sus
    ficheros salvo el README de cada una, y la sonda de un caso. Y, si `base` cae fuera de la raiz
    y no la contiene (D1 de `trabajo/guardia-enlaces`), lo mismo en la copia de esas carpetas que
    lleve: la que la contiene, por estructura, o las que tenga debajo. None si lo de debajo no se
    puede saber (`holdout_debajo`): quien la llama niega. Un ANCESTRO de la raiz se decide por las
    zonas de la raiz, como en `main`, sin recorrerlo (revisor, B3)."""
    del_holdout = {f"{HOLDOUT}/{n}" for n in ("1", "2", "3")}
    zonas = [politica.raiz / HOLDOUT / n for n in ("1", "2", "3")]
    fuera = base is not None and politica.relativa(base) is None
    if base is not None and fuera and not politica.contiene_la_raiz(base):
        for forma in dict.fromkeys((base, _textual(base))):
            tramos = Path(forma).parts
            for i in range(len(tramos), 0, -1):  # la copia de la zona que CONTIENE `base`
                ancestro = Path(*tramos[:i])
                if del_holdout & set(politica.por_estructura(str(ancestro))):
                    zonas.append(ancestro)
        debajo = politica.holdout_debajo(base)
        if debajo is None:
            return None
        zonas += [Path(z) for z in debajo]
    salida: list[str] = []
    for zona in zonas:
        salida.append(_normcase(str(zona / _SONDA_DEL_HOLDOUT)))
        try:
            for actual, _dirs, ficheros in os.walk(zona):
                for f in ficheros:
                    ruta = os.path.join(actual, f)
                    if not (f.lower() == "readme.md" and os.path.dirname(ruta) == str(zona)):
                        salida.append(_normcase(ruta))
        except OSError:
            continue
    return salida


def _patron_lista_el_holdout(patron: str, cwd: str, politica: Politica) -> bool:
    """Si un comodin -de la herramienta Glob, de bash o de PowerShell- imprime nombres de dentro de
    `holdout/{1,2,3}`: su parte literal es una carpeta cuyo listado los alcanza
    (`lista_dentro_del_holdout`) y el patron casa con un fichero de dentro, o con la sonda."""
    for uno in _llaves(patron):
        absoluta = _absoluta(uno, cwd)
        for forma in dict.fromkeys((absoluta, _textual(absoluta))):  # D1: la canonica y la textual
            normal = _normcase(forma)
            tramos = normal.split("/")
            k = next((i for i, t in enumerate(tramos) if _COMODIN.search(t)), None)
            if k is None:
                continue  # sin comodin es una ruta: la decide quien la use
            # La base con su grafia (en Linux, una carpeta de fuera en minusculas no existe).
            base = "/".join(os.path.normpath(forma).replace("\\", "/").split("/")[:k]) or "/"
            recursivo = k < len(tramos) - 1 or "**" in tramos[k]
            if not politica.lista_dentro_del_holdout(base, recursivo):
                continue
            regex = _patron_a_regex(normal)
            candidatos = _candidatos_del_holdout(politica, base)
            if candidatos is None or any(regex.fullmatch(c) for c in candidatos):
                return True
    return False


def _posicionales(args: list[Palabra], con_valor: set[str]) -> list[Palabra]:
    """Los argumentos que no son opciones ni el valor de una opcion (`--` cierra las opciones)."""
    salida: list[Palabra] = []
    i = 0
    while i < len(args):
        t = args[i].texto
        if t == "--":
            return salida + list(args[i + 1 :])
        if t.startswith("-") and t != "-":
            i += 2 if t in con_valor else 1
            continue
        salida.append(args[i])
        i += 1
    return salida


def _alcances_de_git(
    args: list[Palabra], ctx: Contexto, lex: Lexico
) -> list[tuple[Palabra, bool, str]]:
    """`git ls-files` (siempre recursivo) y `git ls-tree` (con `-r`), con su `-C`."""
    base, i = ctx.cwd, 0
    while i < len(args) and args[i].texto.startswith("-"):
        if args[i].texto == "-C" and i + 1 < len(args):
            vals = _valores(args[i + 1], ctx, lex)
            if vals and len(vals) == 1:
                base = _absoluta(vals[0], base)
        i += 2 if args[i].texto in GIT_CON_VALOR else 1
    if i >= len(args):
        return []
    sub, resto = args[i].texto, args[i + 1 :]
    textos = [a.texto for a in resto]
    if sub == "ls-files":
        rutas = _posicionales(resto, _LS_FILES_CON_VALOR)
        # Una ruta de git con comodin o con «magia» (`:(exclude)`) alcanza cualquier carpeta.
        alcances = [
            (Palabra(".") if r.texto.startswith(":") or _COMODIN.search(r.texto) else r, True, base)
            for r in rutas
        ]
        return alcances or [(Palabra("."), True, base)]
    if sub == "ls-tree":
        recursivo = any(re.fullmatch(r"-[a-zA-Z]*r[a-zA-Z]*", t) for t in textos)
        posicionales = _posicionales(resto, _LS_TREE_CON_VALOR)
        if not posicionales:
            return []
        arbol, rutas = posicionales[0].texto, posicionales[1:]
        raiz = str(ctx.politica.raiz)
        desde = raiz if "--full-tree" in textos or not rutas else base
        if ":" in arbol and not re.match(r"^[A-Za-z]:[\\/]", arbol):
            tras = arbol.split(":", 1)[1]
            desde = _absoluta(tras, base if tras.startswith(("./", "../")) else raiz)
        return [(r, recursivo, desde) for r in rutas] or [(Palabra("."), recursivo, desde)]
    return []


def _alcances_del_listado(
    prog: str, args: list[Palabra], ctx: Contexto, lex: Lexico
) -> list[tuple[Palabra, bool, str]]:
    """Lo que lista un programa: (ruta, recursivo, desde donde se resuelve)."""
    textos = [a.texto for a in args]
    punto = Palabra(".")
    if prog in {"ls", "dir", "vdir"}:
        rec = any(re.fullmatch(r"-[a-zA-Z]*R[a-zA-Z]*|--recursive", t) for t in textos)
        sin_dentro = any(re.fullmatch(r"-[a-zA-Z]*d[a-zA-Z]*|--directory", t) for t in textos)
        if sin_dentro and not rec:
            return []  # `ls -d` nombra las carpetas, no lo de dentro (revisor, m4)
        rutas = [a for a in args if not a.texto.startswith("-")]
        return [(r, rec, ctx.cwd) for r in rutas] or [(punto, rec, ctx.cwd)]
    if prog == "tree":
        rutas = _posicionales(args, _TREE_CON_VALOR)
        return [(r, True, ctx.cwd) for r in rutas] or [(punto, True, ctx.cwd)]
    if prog == "du":
        resumen = any(
            re.fullmatch(r"-[a-zA-Z]*s[a-zA-Z]*|--summarize|--max-depth=0|-d0", t) for t in textos
        ) or any(a == "-d" and b == "0" for a, b in zip(textos, textos[1:], strict=False))
        rutas = _posicionales(args, _DU_CON_VALOR)
        return [(r, not resumen, ctx.cwd) for r in rutas] or [(punto, not resumen, ctx.cwd)]
    if prog == "find":
        raices: list[Palabra] = []
        for a in args:
            if a.texto.startswith(("-", "(", "!")):
                break
            raices.append(a)
        return [(r, True, ctx.cwd) for r in raices] or [(punto, True, ctx.cwd)]
    if prog == "git":
        return _alcances_de_git(args, ctx, lex)
    return []


def _solo_sale_un_recuento(cmd: Comando, ctx: Contexto) -> bool:
    """Si lo unico que imprime el listado es un numero: su tuberia acaba en `wc` o en `grep -c`, y
    el listado no manda su salida a un fichero."""
    if any(d.texto not in DISPOSITIVOS_NULOS | {"&1", "&2", "1", "2"} for _op, d in cmd.salidas):
        return False
    secuencia = ctx.secuencia if ctx.secuencia else [cmd]
    i = ctx.posicion if ctx.secuencia else 0
    fin = i
    while fin + 1 < len(secuencia) and secuencia[fin + 1].tras_tuberia:
        fin += 1
    if fin == i or not secuencia[fin].argv:
        return False
    # Todo lo que va entre el listado y el recuento, un filtro que no escribe (`_es_filtro`): un
    # `tee` o un `sort -o` en medio dejaria los nombres en un fichero (revisor de esta rama, A1).
    if not all(_es_filtro(c) for c in secuencia[i + 1 : fin + 1]):
        return False
    ultimo = secuencia[fin].argv
    prog = _nombre_de_programa(ultimo[0].texto)
    if prog == "wc":
        return True
    return prog in {"grep", "egrep", "fgrep"} and any(
        re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*|--count", a.texto) for a in ultimo[1:]
    )


def _lista_nombres_del_holdout(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    """Niega el comando que imprime nombres de dentro de `holdout/{1,2,3}` (ADR-0088): un listador
    cuyo alcance llega dentro, o un comodin de cualquier argumento que se expande dentro."""
    alcances = _alcances_del_listado(prog, args, ctx, lex) if prog in LISTADORES | {"git"} else []
    comodines = [a for a in args if a.glob]
    if not alcances and not comodines:
        return
    if _solo_sale_un_recuento(cmd, ctx):
        return
    que = f"`{prog} {' '.join(a.texto for a in args[:3])}`".replace("\x00", "")
    error = BloqueoError(
        f"{que} lista los nombres de dentro de `{HOLDOUT}/{{1,2,3}}`.\nRegla: {R_LISTADO}.\n"
        f"{COMO_LISTAR}"
    )
    for palabra, recursivo, desde in alcances:
        valores = _valores(palabra, ctx, lex)
        if valores is None:
            raise error  # una ruta que se construye al ejecutarse: negar por defecto
        for v in valores:
            if ctx.politica.lista_dentro_del_holdout(_absoluta(v, desde), recursivo):
                raise error
    for palabra in comodines:
        for v in _valores(Palabra(palabra.texto, glob=False), ctx, lex) or []:
            if _patron_lista_el_holdout(v, ctx.cwd, ctx.politica):
                raise error


def _exigir_urls_de_fichero(prog: str, args: list[Palabra], ctx: Contexto, lex: Lexico) -> None:
    """Una URL `file:` en un argumento (`curl file:///...`, `--url=file:...`) nombra una ruta: se
    mira como una lectura (C, `trabajo/guardia-g1`; GUARDIA-ALIAS.md §9, b7)."""
    for a in args:
        if "file:" not in a.texto.lower():
            continue
        for v in _valores(a, ctx, lex) or []:
            for cand in candidatos_de_ruta(v):
                if not cand.lower().startswith("file:"):
                    continue
                ruta = _absoluta(_ruta_de_url(cand), ctx.cwd)
                motivo = ctx.politica.motivo_ruta(ruta, recursivo=os.path.isdir(ruta))
                if motivo:
                    raise BloqueoError(f"`{prog}` lee la URL {cand}.\nRegla: {motivo}.")


# ------------------------------------------------------------------------------- git, rm, make
GIT_CON_VALOR = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path"}
GIT_QUE_MUESTRA = {
    "show",
    "diff",
    "log",
    "blame",
    "grep",
    "cat-file",
    "archive",
    "annotate",
    "whatchanged",
}


def _analizar_git(args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    i = 0
    base = ctx.cwd  # `git -C <dir>`: las rutas de los argumentos son relativas a <dir>
    while i < len(args) and args[i].texto.startswith("-"):
        opcion = args[i].texto
        valor = args[i + 1].texto if opcion in GIT_CON_VALOR and i + 1 < len(args) else ""
        if opcion.startswith("--config-env"):
            exigir_ejecucion_verificable(
                ctx,
                lex,
                cmd,
                f"git {opcion}",
                indecidible="`--config-env` toma el valor de una variable de entorno: puede ser un "
                "alias con `!` que la guardia no ve",
            )
        if opcion == "-c" and re.match(r"(?is)alias\.[^=]+=\s*!", valor):
            # El alias ejecuta un shell, lanzado por el propio `git`.
            cuerpo = valor.split("=", 1)[1].strip()[1:]
            _ejecucion_lanzada(cmd, [Palabra("sh"), Palabra("-c"), Palabra(cuerpo)], ctx, lex)
        if opcion == "-C" and valor:
            vals = _valores(args[i + 1], ctx, lex)
            if vals is None or len(vals) != 1:
                raise BloqueoError(f"`git -C` con una ruta dinamica. {COMO_REESCRIBIR}")
            base = _absoluta(vals[0], base)
        if opcion == "-c" and "core.hookspath" in valor.lower():
            raise BloqueoError(
                f"`git -c core.hooksPath=...` salta los hooks.\nRegla: {R_NO_VERIFY}."
            )
        if opcion == "-c":
            clave = valor.split("=", 1)[0].lower()
            if clave not in GIT_C_CLAVES:  # lista cerrada, hoy vacia (ninguna en los 572)
                exigir_ejecucion_verificable(
                    ctx,
                    lex,
                    cmd,
                    f"git -c {clave}",
                    indecidible=f"`git -c {clave}=...`: clave fuera de la lista cerrada; muchas "
                    "ejecutan un programa (`core.sshCommand`, `core.pager`, `core.fsmonitor`...)",
                )
        i += 2 if opcion in GIT_CON_VALOR else 1
    if i >= len(args):
        return
    sub = args[i].texto
    resto = args[i + 1 :]
    textos = [a.texto for a in resto]
    # Las opciones de transporte que lanzan un programa, y las formas de config/remote/merge que
    # ejecutan: solo las medidas (§1.27 punto 1).
    modo_git = _git_transporte(sub, textos) or _modo_git(sub, textos)
    if modo_git is not None:
        exigir_ejecucion_verificable(ctx, lex, cmd, f"git {sub}", indecidible=modo_git)
    # Un subcomando fuera de la lista cerrada es una ejecucion (`git bisect run`, `submodule
    # foreach`...): respuesta del consultor a §1.21. Va DESPUES de lo que ya niega _analizar_git
    # (push, tag, borrados, --no-verify, cherry-pick, rebase), que no se toca; esos subcomandos
    # estan en la lista, asi que su decision especifica manda. `main` niega lo mismo o menos.
    if sub not in GIT_SUBCOMANDOS and sub not in {"cherry-pick", "rebase"}:
        exigir_ejecucion_verificable(
            ctx,
            lex,
            cmd,
            f"git {sub}",
            indecidible=f"`git {sub}`: subcomando fuera de la lista cerrada; puede ejecutar codigo "
            "(`bisect run`, `submodule foreach`...)",
        )
    if "--no-verify" in textos or (sub == "commit" and _flag_corta(textos, "n", "mFCct")):
        raise BloqueoError(f"`git {sub} --no-verify`.\nRegla: {R_NO_VERIFY}.")
    if sub == "config" and any("core.hookspath" in t.lower() for t in textos):
        valores = [t for t in textos if not t.startswith("-")]
        if len(valores) > 1 or any(t.startswith("--unset") or t == "--add" for t in textos):
            raise BloqueoError(
                f"`git config core.hooksPath` cambia donde git busca los hooks: es saltarlos."
                f"\nRegla: {R_NO_VERIFY}."
            )
    if sub in {"cherry-pick", "rebase"} and not {"--abort", "--quit"} & set(textos):
        raise BloqueoError(f"`git {sub}`.\nRegla: {R_CHERRY}.")
    if sub == "push":
        if any(
            t in {"--force", "--force-with-lease", "--force-if-includes", "--mirror"}
            or t.startswith("--force-with-lease=")
            or _flag_corta([t], "f", "")
            or (not t.startswith("-") and t.startswith("+"))
            for t in textos
        ):
            raise BloqueoError(f"`git push` forzado.\nRegla: {R_FORCE}.")
        decidir_borrado_remoto([_valor_unico(a, ctx, lex) for a in resto])
    if sub == "tag" and (
        {"-d", "--delete", "-f", "--force"} & set(textos) or _flag_corta(textos, "df", "mFu")
    ):
        raise BloqueoError(f"`git tag` que borra o mueve un tag.\nRegla: {R_TAG}.")
    if sub == "update-ref" and "-d" in textos:
        raise BloqueoError(f"`git update-ref -d`.\nRegla: {R_TAG}.")
    if sub == "branch" and (
        "-D" in textos or ({"-d", "--delete"} & set(textos) and {"-f", "--force"} & set(textos))
    ):
        raise BloqueoError(f"`git branch -D`.\nRegla: {R_BRANCH_D}.")
    if sub in {"checkout", "switch"}:
        destino = [t for t in textos if not t.startswith("-")]
        if destino and "--" not in textos and len(destino) == 1:
            ctx.rama, ctx.rama_leida = destino[0], True
        return
    if sub in {"add", "commit", "revert", "reset"} and ctx.rama_actual() == "main":
        if sub == "add" and ({"-A", "--all", ".", ":/", "-u", "--update"} & set(textos)):
            raise BloqueoError(f"`git add {' '.join(textos)}` en `main`.\nRegla: {R_ADD_A}.")
        if sub == "commit" and ("--all" in textos or _flag_corta(textos, "a", "mFCct")):
            raise BloqueoError(f"`git commit -a` en `main`.\nRegla: {R_ADD_A}.")
        if sub == "revert" or (sub == "reset" and "--hard" in textos):
            raise BloqueoError(f"`git {sub}` en `main`.\nRegla: {R_REVERT}.")
    if sub in GIT_QUE_MUESTRA:
        _analizar_git_que_muestra(sub, resto, ctx, lex, base)
    # `git push origin main` sin BOTSITO_ALLOW_MAIN NO se vigila: el ritual empuja `main` sin esa
    # variable (RITUAL.md, `git push --atomic origin main stable/<tag>` y el arreglo de una CI
    # roja), asi que la regla lo bloquearia (docs/validation/GUARDIAS-CLAUDE.md §1.4).


# El borrado remoto (encargo de `trabajo/dieta-y-skills`): RITUAL.md manda borrar la `fix/<rama>`
# que se empuja para la CI de Linux, asi que un `git push` puede borrar una rama de trabajo, y nada
# mas. Se NIEGA POR DEFECTO: lo que no casa con RAMA_BORRABLE -`main`, un tag, `refs/tags/`, un
# comodin, una referencia construida al ejecutarse- se bloquea, y un borrado de varias referencias
# se bloquea entero si una sola no casa.
_TRAMO_DE_RAMA = r"[A-Za-z0-9_-][A-Za-z0-9._-]*"
RAMA_BORRABLE = re.compile(
    rf"(?:refs/heads/)?(?:trabajo|feature|fix)/{_TRAMO_DE_RAMA}(?:/{_TRAMO_DE_RAMA})*"
)
PUSH_CON_VALOR = {"-o", "--push-option", "--receive-pack", "--exec", "--repo"}


def _valor_unico(p: Palabra, ctx: Contexto, lex: Lexico) -> str | None:
    """El valor de una palabra si se sabe ANTES de ejecutar y es uno solo; si no, None."""
    valores = _valores(p, ctx, lex)
    return valores[0] if valores is not None and len(valores) == 1 else None


def decidir_borrado_remoto(argumentos: list[str | None]) -> None:
    """Los argumentos de `git push` (None = se construye al ejecutarse): bloquea si borra algo que
    no sea una rama `trabajo/`, `feature/` o `fix/`, o si no se puede saber que borra."""
    flags = [a for a in argumentos if a is not None and a.startswith("-")]
    for flag in ("--prune", "--mirror"):
        if flag in flags:
            raise BloqueoError(
                f"`git push {flag}` borra ramas remotas sin nombrarlas.\nRegla: {R_BORRAR_REMOTO}."
            )
    borra = "--delete" in flags or _flag_corta(flags, "d", "")
    posicionales: list[str | None] = []
    saltar = False
    for a in argumentos:
        if saltar:
            saltar = False
        elif a is not None and a in PUSH_CON_VALOR:
            saltar = True
        elif a is None or not a.startswith("-"):
            # `+:main` borra igual que `:main` (el `+` solo fuerza): se mira sin el `+`, aunque
            # el push forzado ya lo bloquee antes (revisor de `trabajo/dieta-y-skills`, B1).
            posicionales.append(a if a is None else a.removeprefix("+"))
    if borra:
        borradas = posicionales[1:]
        if not borradas:
            raise BloqueoError(
                f"`git push --delete` sin una rama que se pueda nombrar.\nRegla: {R_BORRAR_REMOTO}."
            )
    else:
        # Sin `--delete`, borra cada refspec `:<ref>`; uno construido al ejecutarse podria serlo.
        borradas = [p if p is None else p[1:] for p in posicionales if p is None or p[:1] == ":"]
    for ref in borradas:
        if ref is None:
            raise BloqueoError(
                f"`git push` con una referencia que se construye al ejecutarse: no se sabe si "
                f"borra. {COMO_REESCRIBIR}"
            )
        if RAMA_BORRABLE.fullmatch(ref) and ".." not in ref and not ref.endswith(".lock"):
            continue
        regla = R_TAG if ref.startswith(("refs/tags/", "stable/")) else R_BORRAR_REMOTO
        raise BloqueoError(f"`git push` que borra la referencia remota `{ref}`.\nRegla: {regla}.")


def _flag_corta(textos: Iterable[str], letras: str, con_valor: str) -> bool:
    """Si alguna agrupacion de flags cortas (`-an`) lleva una de `letras` antes de una flag que
    toma valor (lo que sigue a `-m` es el mensaje, no flags)."""
    for t in textos:
        if re.fullmatch(r"-[a-zA-Z]+", t):
            for c in t[1:]:
                if c in letras:
                    return True
                if c in con_valor:
                    break
    return False


# `--no-index` (y sus abreviaturas) y `--no-exclude-standard` leen tambien lo que git ignora.
_GIT_SIN_IGNORE = re.compile(r"--no-i(?:n(?:d(?:ex?)?)?)?|--no-exc[-\w]*")


def _en_su_repo(base: str, ruta: str) -> bool:
    """Si `ruta` esta dentro del repositorio en que corre git (el que contiene `base`)."""
    aqui = Path(_canonica(base))
    for carpeta in (aqui, *aqui.parents):
        if (carpeta / ".git").exists():
            dentro, raiz = _normcase(_canonica(ruta)), _normcase(_canonica(str(carpeta)))
            return dentro == raiz or dentro.startswith(raiz.rstrip("/") + "/")
    return False


def _exigir_lo_suelto_de_git(
    sub: str, resto: list[Palabra], ctx: Contexto, lex: Lexico, base: str
) -> None:
    """Lo que git lee sin mirar su indice: con `--no-index` o `--no-exclude-standard`, lo que
    ignora; y en `git diff`, un fichero de fuera de su repo. Solo niega: lo demas lo decide quien
    la llama, como antes de `trabajo/conectores-y-decimales`."""
    valores = _opciones_resueltas(resto, ctx, lex)
    for a in resto:
        if a.glob:
            valores.extend(_valores(a, ctx, lex) or [])
    todo = any(_GIT_SIN_IGNORE.fullmatch(v) for v in valores)
    rutas: list[tuple[str, str]] = []
    for v in valores:
        m = re.match(r"^[^:]{2,}:(.+)$", v)
        ruta = _absoluta(m.group(1) if m else v, base)
        if not v.startswith("-") and os.path.exists(ruta):
            rutas.append((v, ruta))
    # En un clon, `git diff main -- knowledge` ensena lo que el clon sigue: se mira la ruta, no lo
    # que cuelga de ella. Con una sola de fuera del clon, git compara carpetas y ficheros sueltos.
    sueltas = todo or not all(_en_su_repo(base, ruta) for _, ruta in rutas)
    for v, ruta in rutas:
        if ctx.politica.relativa(ruta) is not None and not sueltas:
            continue
        motivo = ctx.politica.motivo_ruta(ruta, recursivo=sueltas, respeta_ignore=not todo)
        if motivo:
            raise BloqueoError(f"`git {sub}` sobre {v}.\nRegla: {motivo}.")
    if todo and sub == "grep":
        motivo = None if rutas else ctx.politica.motivo_ruta(base, recursivo=True)
        if motivo:
            raise BloqueoError(f"`git grep` sin indice y sin rutas, en {base}.\nRegla: {motivo}.")


def _analizar_git_que_muestra(
    sub: str, resto: list[Palabra], ctx: Contexto, lex: Lexico, base: str
) -> None:
    """`rev:ruta` es relativa a la raiz del repo, salvo `rev:./ruta`, que lo es al directorio de
    git (`-C`); una ruta suelta, siempre al directorio de git."""
    _exigir_lo_suelto_de_git(sub, resto, ctx, lex, base)
    rutas = False
    for a in resto:
        valores = _valores(a, ctx, lex)
        if valores is None:
            raise BloqueoError(
                f"`git {sub}` con un argumento que se construye al ejecutarse. {COMO_REESCRIBIR}"
            )
        for v in valores:
            if v.startswith("-"):
                continue
            m = re.match(r"^[^:]*:(.+)$", v) if not re.match(r"^[a-zA-Z]:[\\/]", v) else None
            candidata = m.group(1) if m else v
            relativa_al_repo = m is not None and not candidata.startswith(("./", "../"))
            ruta = _absoluta(candidata, str(ctx.politica.raiz) if relativa_al_repo else base)
            if ctx.politica.relativa(ruta) is not None and (os.path.exists(ruta) or m):
                rutas = True
                motivo = ctx.politica.motivo_ruta(ruta, recursivo=True, respeta_ignore=True)
                if motivo:
                    raise BloqueoError(f"`git {sub}` sobre {candidata}.\nRegla: {motivo}.")
    if not rutas and sub in {"diff", "log", "show", "grep", "whatchanged"}:
        motivo = ctx.politica.motivo_ruta(
            str(ctx.politica.raiz), recursivo=True, respeta_ignore=True
        )
        if motivo:
            raise BloqueoError(
                f"`git {sub}` sin rutas puede mostrar ficheros seguidos protegidos."
                f"\nRegla: {motivo}."
                "\nComo reescribirlo: nombra las rutas, o excluyelas con "
                "`-- . ':!knowledge/cases/holdout' ':!knowledge/feedback'`."
            )


RAICES_INTOCABLES = ("data", "corpus", "knowledge")


def _analizar_rm(args: list[Palabra], ctx: Contexto, lex: Lexico) -> None:
    textos = [a.texto for a in args]
    recursivo = any(re.fullmatch(r"-[a-zA-Z]*[rR][a-zA-Z]*|--recursive", t) for t in textos)
    forzado = any(re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*|--force", t) for t in textos)
    if not (recursivo and forzado):
        return
    for a in args:
        if a.texto.startswith("-"):
            continue
        valores = _valores(a, ctx, lex)
        if valores is None:
            raise BloqueoError(
                f"`rm -rf` con una ruta que se construye al ejecutarse. {COMO_REESCRIBIR}"
            )
        for v in valores:
            rel = ctx.politica.relativa(_absoluta(v, ctx.cwd))
            if rel is None:
                continue
            if rel == "" or rel.split("/")[0] in RAICES_INTOCABLES:
                raise BloqueoError(f"`rm -rf {v}`.\nRegla: {R_RM}.")


def _analizar_make(args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    objetivos = {a.texto for a in args}
    if objetivos & {"check", "regress"}:
        ficheros = [d for op, d in cmd.salidas if op in {">", ">>", "&>", ">|"}]
        nulos = [d for d in ficheros if d.texto.lower() in {"/dev/null", "nul", "nul:"}]
        if nulos or not ficheros:
            raise BloqueoError(f"`make check` sin la salida a un fichero.\nRegla: {R_DEVNULL}.")
    que = " ".join(["make", *(a.texto for a in args)])
    rara = next((a.texto for a in args if a.texto.startswith("-") or "=" in a.texto), None)
    # El `Makefile` es el guion de `make`: el que GNU make elige, con su grafia real.
    try:
        presentes = set(os.listdir(ctx.cwd))
    except OSError:
        presentes = set()
    candidatos = ("GNUmakefile", "makefile", "Makefile")
    nombre = next((n for n in candidatos if n in presentes), "Makefile")
    exigir_ejecucion_verificable(
        ctx,
        lex,
        cmd,
        que,
        guiones=[(Palabra(os.path.join(ctx.cwd, nombre)), "make")],
        indecidible=f"`make {rara}`: solo se admiten objetivos; una opcion o una variable cambia "
        "que recetas corren"
        if rara
        else None,
    )


def _analizar_xargs(args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    con_valor = {"-I", "-n", "-L", "-P", "-d", "-E", "-s", "-a", "--arg-file", "--delimiter"}
    sin_valor = {"-0", "--null", "-r", "--no-run-if-empty", "-t", "--verbose", "-x", "--exit"}
    i = 0
    while i < len(args) and args[i].texto.startswith("-"):
        t = args[i].texto
        clave = t.split("=", 1)[0]
        if clave in con_valor:
            i += 1 if "=" in t else 2
        elif t in sin_valor or re.fullmatch(r"-[InLPdEsa]\S+", t):
            i += 1
        else:  # una opcion que no conoce: no sabe cual es el programa (revisor, B3 e)
            exigir_ejecucion_verificable(
                ctx, lex, cmd, f"xargs {t}", indecidible=f"`xargs {t}`: una opcion que no conoce"
            )
            return  # la funcion niega; si no lo hiciera, el bucle no avanzaria
    if i >= len(args):
        return
    # Se quitan los envoltorios (`env`, `command`, `nice`...) para ver el programa real: `xargs env
    # python x.py` ejecuta python, no `env` (revisor cuarta pasada, find/xargs).
    lanzado = _quitar_envoltorios(args[i:])
    prog = _nombre_de_programa(lanzado[0].texto) if lanzado else ""
    if prog in LECTOR_DE_METADATOS or prog in {"sha256sum", "stat"}:
        return
    exigir_ejecucion_verificable(
        ctx,
        lex,
        cmd,
        f"xargs {prog}",
        indecidible=f"`xargs {prog}` lee o ejecuta ficheros cuyos nombres se saben al ejecutar",
    )


def _analizar_find(args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    raices: list[Palabra] = []
    i = 0
    while i < len(args) and re.fullmatch(r"-[HLP]+|-O\d*|-D.*|--", args[i].texto):
        i += 2 if args[i].texto == "-D" else 1
        raices = [Palabra(".")]  # con ellas sigue enlaces: ademas de sus raices, donde esta
    while i < len(args) and not args[i].texto.startswith(("-", "(", "!")):
        raices.append(args[i])
        i += 1
    textos = [a.texto for a in args]  # todos: `-D` se come lo que le sigue, aunque sea `-exec`
    acciones = [
        (m, accion)
        for m, accion in enumerate(textos)
        if accion in {"-exec", "-execdir", "-ok", "-okdir"}
    ]
    for m, accion in acciones:  # TODOS los `-exec` (revisor, segunda pasada, B3 d)
        j = m + 1
        k = next((f for f in range(j, len(textos)) if textos[f] in {";", "+"}), len(textos))
        # Se quitan los envoltorios (`env`, `command`...) para ver el programa real: `find ... -exec
        # env python x.py {} ;` ejecuta python, no `env` (revisor cuarta pasada, find/xargs).
        lanzado = _quitar_envoltorios(args[j:k])
        prog = _nombre_de_programa(lanzado[0].texto) if lanzado else ""
        if (
            prog in LECTOR_DE_METADATOS
            or prog in {"sha256sum", "stat"}
            or (prog == "wc" and "-c" in textos)
        ):
            continue
        # Lo que lanza `-exec`, con el propio `find` corriendo a la vez.
        _ejecucion_lanzada(cmd, args[j:k], ctx, lex)
        for r in raices or [Palabra(".")]:
            valores = _valores(r, ctx, lex)
            if valores is None:
                raise BloqueoError(
                    f"`find ... {accion}` sobre una ruta dinamica. {COMO_REESCRIBIR}"
                )
            for v in valores:
                motivo = ctx.politica.motivo_ruta(_absoluta(v, ctx.cwd), recursivo=True)
                if motivo:
                    raise BloqueoError(
                        f"`find {v} {accion} {prog}` lee el contenido de lo que encuentra."
                        f"\nRegla: {motivo}."
                    )
    # Despues de lo que lanza `-exec` (su regla habla primero): lo que `find` lista (ADR-0088).
    _lista_nombres_del_holdout("find", args, cmd, ctx, lex)


def _analizar_cli(args: list[Palabra], ctx: Contexto, lex: Lexico) -> None:
    """La CLI es la puerta del proyecto y se deja pasar, salvo lo que IMPRIME una cruda."""
    textos = [a.texto for a in args]
    sin_opciones = tuple(t for t in textos if not t.startswith("-"))
    video = _tras_opcion(args, {"--video"})
    cuarentena = ctx.politica.sesiones_en_cuarentena
    for clave in CLI_QUE_IMPRIME_CRUDA:
        if sin_opciones[: len(clave)] == clave and (video is None or video.lower() in cuarentena):
            raise BloqueoError(
                f"`botsito {' '.join(clave)} --video {video}` imprime la transcripcion cruda."
                f"\nRegla: {R_CUARENTENA}.\nComo reescribirlo: localiza el instante en la version"
                " filtrada y abre el PNG por su ruta (`data/fotogramas/<v>/png-1fps/<ms>.png`)."
            )
    _tramos_en_la_cli(sin_opciones, args, video, ctx)
    # `kb find` SIN `--video` pasa desde `trabajo/cuarentena-por-defecto`: el indice que consulta
    # se construye filtrado (`botsito.corpus.cuarentena`). Con `--video` de una sesion en
    # cuarentena sigue bloqueado: segunda capa, por decision del consultor del 2026-10-01.
    if sin_opciones[:2] == ("kb", "find") and video is not None and video.lower() in cuarentena:
        raise BloqueoError(
            f"`botsito kb find --video {video}` busca en una sesion en cuarentena."
            f"\nRegla: {R_CUARENTENA}.\nComo reescribirlo: `--video <v>` con un video que no sea "
            "una sesion en cuarentena, o sin `--video` (la busqueda sale filtrada)."
        )


PYTEST_CON_VALOR = frozenset({
    "-k", "-m", "-p", "-c", "-o", "-W", "-r", "-n", "--deselect", "--rootdir", "--basetemp",
    "--tb", "--maxfail", "--durations", "--ignore", "--ignore-glob", "--confcutdir",
    "--junitxml", "--junit-xml", "--cov", "--cov-report", "--import-mode", "--log-level",
    "--log-cli-level", "--color", "--capture", "--override-ini",
})  # fmt: skip


def _analizar_pytest(args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico) -> None:
    """La suite de `tests/` es codigo revisado y corre con la guarda del holdout
    (`tests/guarda_holdout.py`): no se lee. Un fichero de pruebas FUERA de `tests/` es codigo
    suelto: es un guion de la ejecucion, y pasa por `exigir_ejecucion_verificable`."""
    guiones: list[tuple[Palabra, str]] = []
    indecidible: str | None = None
    posicionales = 0
    i = 0
    while i < len(args):
        t = args[i].texto
        if t.startswith("-"):
            clave, igual, valor = t.partition("=")
            if clave == "--pyargs":
                indecidible = "`--pyargs`: las rutas son paquetes que la guardia no resuelve"
            if clave in {"-c", "-o", "--override-ini", "--config-file"} or (
                clave.startswith("-o") and not clave.startswith("--")
            ):
                indecidible = (
                    f"`pytest {clave}` cambia su configuracion, que puede cargar plugins o "
                    "ficheros que la guardia no lee (revisor, B3)"
                )
            valor_dinamico = i + 1 < len(args) and "\x00" in args[i + 1].texto
            if "\x00" in t or (clave in PYTEST_CON_VALOR and not igual and valor_dinamico):
                indecidible = f"`pytest {clave}` con un valor que se construye al ejecutarse"
            if clave == "-p" or (clave.startswith("-p") and not clave.startswith("--")):
                siguiente = args[i + 1].texto if i + 1 < len(args) else ""
                plugin = valor if igual else (t[2:] or siguiente)
                if not plugin.startswith("no:"):
                    indecidible = f"`-p {plugin}` carga un plugin que la guardia no lee"
            i += 2 if clave in PYTEST_CON_VALOR and not igual and len(clave) == len(t) else 1
            continue
        posicionales += 1
        valores = _valores(args[i], ctx, lex)
        if valores is None:
            indecidible = "`pytest` sobre una ruta que se construye al ejecutarse"
            valores = []
        for v in valores:
            fichero = v.split("::", 1)[0]
            absoluta = _absoluta(fichero, ctx.cwd)
            rel = ctx.politica.relativa(absoluta)
            if rel is not None and (rel == "tests" or rel.startswith("tests/")):
                continue
            # El de un clon de comparar-con-main, como el del repo (guardia-g1, K2).
            if rel is None and _test_de_un_clon(absoluta, ctx.politica.raiz, con_el_arbol=True):
                continue
            guiones.append((Palabra(fichero), "python"))
        i += 1
    if not posicionales and _normcase(ctx.cwd) != ctx.politica.raiz_norm:
        indecidible = indecidible or (
            "`pytest` sin rutas fuera de la raiz del repositorio recoge ficheros que la guardia "
            "no lee"
        )
    exigir_ejecucion_verificable(ctx, lex, cmd, "pytest", guiones=guiones, indecidible=indecidible)


def _tramos_en_la_cli(
    sin_opciones: tuple[str, ...], args: list[Palabra], video: str | None, ctx: Contexto
) -> None:
    """Un video con tramos vigilados: lo que la CLI imprimiria de dentro de un tramo, no."""
    if video is None or video.lower() not in ctx.politica.tramos_vigilados:
        return
    if sin_opciones[:3] in {("corpus", "frames", "show")} or sin_opciones[:2] == ("kb", "at"):
        desde = hasta = _tras_opcion(args, {"--t"})
    elif sin_opciones[:3] == ("corpus", "transcript", "show"):
        desde, hasta = _tras_opcion(args, {"--t0"}), _tras_opcion(args, {"--t1"})
    elif sin_opciones[:2] == ("kb", "find"):
        desde, hasta = _tras_opcion(args, {"--desde"}), _tras_opcion(args, {"--hasta"})
    else:
        return
    a = a_ms(desde) if desde else None
    b = a_ms(hasta) if hasta else None
    tramo = ctx.politica.tramo_que_solapa(video, a, b) if a is not None and b is not None else None
    if a is None or b is None or tramo:
        donde = f"{desde}-{hasta}" if desde and hasta else "un intervalo sin acotar"
        raise BloqueoError(
            f"`botsito {' '.join(sin_opciones[:3])} --video {video}` en {donde} puede imprimir un "
            f"tramo no citable de {video}.\nRegla: {R_TRAMO}.\nComo reescribirlo: un instante o un "
            "intervalo (`--desde`/`--hasta` en `kb find`) fuera de los tramos de "
            "`knowledge/corpus/tramos_no_citables.yaml`."
        )


SHELL_CON_VALOR = {"-o", "+o", "-O", "+O", "--rcfile", "--init-file"}
INTERPRETE_CON_VALOR = {"-X", "-W", "-r", "--require", "--import", "--loader"}
# Las opciones cuyo valor es CODIGO que se carga antes del guion (revisor, segunda pasada, B1): su
# valor es un guion mas de la ejecucion, y pasa por la condicion como tal. Si no es un fichero que
# exista (un modulo por su nombre), no se resuelve y se niega.
OPCIONES_QUE_CARGAN_CODIGO = {
    "-r", "--require", "--import", "--loader", "--experimental-loader", "--rcfile", "--init-file",
}  # fmt: skip


def _codigo_de_opciones(args: list[Palabra], lenguaje: str) -> list[tuple[Palabra, str]]:
    """El codigo que cargan las opciones (`node -r x`, `bash --rcfile x`), como guiones."""
    guiones: list[tuple[Palabra, str]] = []
    for i, a in enumerate(args):
        clave, igual, valor = a.texto.partition("=")
        if clave in OPCIONES_QUE_CARGAN_CODIGO:
            palabra = (
                Palabra(valor) if igual else (args[i + 1] if i + 1 < len(args) else Palabra(""))
            )
            guiones.append((palabra, lenguaje))
    return guiones


# Lo unico que se admite a un interprete o un shell sin guion ni codigo: no ejecuta nada.
SOLO_VERSION = frozenset({"--version", "-V", "-VV", "--help", "-h"})


def _analizar_shell(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    cargados = _codigo_de_opciones(args, "shell")
    codigo = _tras_opcion(args, {"-c", "-lc", "-ic"})
    if codigo is not None:
        exigir_ejecucion_verificable(
            ctx, lex, cmd, f"{prog} -c", guiones=cargados, codigo=(codigo, "shell")
        )
        return
    if cargados:
        exigir_ejecucion_verificable(ctx, lex, cmd, prog, guiones=cargados)
    resto = _saltar_opciones(args, SHELL_CON_VALOR)
    lee_stdin = any(a.texto == "-s" for a in args[: len(args) - len(resto)])
    if resto and resto[0].texto != "-" and not lee_stdin:
        _exigir_guion(resto[0], resto[1:], cmd, ctx, lex, "shell", f"{prog} {resto[0].texto}")
        return
    _sin_guion(prog, args, cmd, ctx, lex, "shell")


def _analizar_interprete(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    lenguaje = "python" if prog.startswith("py") else "otro"
    cargados = _codigo_de_opciones(args, lenguaje)
    if cargados:  # `node -r x.js`: lo que carga antes del guion, como un guion mas
        exigir_ejecucion_verificable(
            ctx, lex, cmd, f"{prog} {cargados[0][0].texto}", guiones=cargados
        )
    eval_ = {"-c", "-e", "--eval"} | (
        {"-p", "--print"} if prog in {"node", "bun", "deno"} else set()
    )
    i = 0
    while i < len(args) and args[i].texto.startswith("-") and args[i].texto != "-":
        t = args[i].texto
        if t in eval_:
            codigo = args[i + 1].texto if i + 1 < len(args) else ""
            exigir_ejecucion_verificable(ctx, lex, cmd, f"{prog} {t}", codigo=(codigo, lenguaje))
            _exigir_args_legibles(args[i + 2 :], ctx, lex, recursivo=False)
            return
        if t == "-m" or (lenguaje == "python" and t.startswith("-m")):
            modulo = t[2:] or (args[i + 1].texto if i + 1 < len(args) else "")
            resto = args[i + 1 :] if t[2:] else args[i + 2 :]
            if modulo == "pytest":
                _analizar_pytest(resto, cmd, ctx, lex)
                return
            exigir_ejecucion_verificable(
                ctx,
                lex,
                cmd,
                f"{prog} -m {modulo}",
                indecidible=f"`-m {modulo}`: la guardia no resuelve que fichero ejecuta un modulo "
                "(solo admite `-m pytest`); ejecuta el guion por su ruta",
            )
        i += 2 if t in INTERPRETE_CON_VALOR else 1
    resto = args[i:]
    if resto and resto[0].texto != "-":
        _exigir_guion(resto[0], resto[1:], cmd, ctx, lex, lenguaje, f"{prog} {resto[0].texto}")
        return
    _sin_guion(prog, args, cmd, ctx, lex, lenguaje)


def _sin_guion(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico, lenguaje: str
) -> None:
    """Un interprete o un shell sin guion: ejecuta su heredoc, lo que le llega por `<`, o lo que
    le llega por la entrada estandar."""
    if cmd.heredocs:
        h = cmd.heredocs[-1]
        expande = not h.con_comillas and re.search(r"[$`]", h.cuerpo)
        exigir_ejecucion_verificable(
            ctx,
            lex,
            cmd,
            f"{prog} <<{h.delimitador}",
            codigo=(h.cuerpo, lenguaje),
            indecidible="un heredoc sin comillas: el shell expande `$` y los acentos graves "
            "antes de ejecutar"
            if expande
            else None,
        )
        return
    if cmd.entradas:
        entrada = cmd.entradas[-1]
        que = f"{prog} < {entrada.texto}"
        exigir_ejecucion_verificable(ctx, lex, cmd, que, guiones=[(entrada, lenguaje)])
        return
    if args and not cmd.tras_tuberia and {a.texto for a in args} <= SOLO_VERSION:
        exigir_ejecucion_verificable(ctx, lex, cmd, f"{prog} {args[0].texto}")  # lo de antes
        return
    exigir_ejecucion_verificable(
        ctx,
        lex,
        cmd,
        prog,
        indecidible="no tiene guion ni codigo: ejecuta lo que le llegue por la entrada estandar, "
        "que la guardia no ve",
    )


def _exigir_guion(
    guion: Palabra,
    resto: list[Palabra],
    cmd: Comando,
    ctx: Contexto,
    lex: Lexico,
    lenguaje: str,
    que: str,
) -> None:
    """El guion pasa por la condicion; despues se miran sus argumentos, salvo los de un guion de
    `main` con su propia puerta (`SCRIPTS_CON_PUERTA`)."""
    revisado = exigir_ejecucion_verificable(ctx, lex, cmd, que, guiones=[(guion, lenguaje)])
    valores = _valores(guion, ctx, lex) or [guion.texto]
    rel = ctx.politica.relativa(_absoluta(valores[0], ctx.cwd))
    if revisado and rel in SCRIPTS_CON_PUERTA:
        return
    _exigir_args_legibles(resto, ctx, lex, recursivo=False)


def _analizar_pwsh(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    """`pwsh -c` desde Bash: su codigo se analiza como PowerShell, donde no se admite ninguna
    ejecucion; `pwsh x.ps1` es un guion de PowerShell, que la guardia no analiza."""
    codigo = _tras_opcion(args, {"-c", "-command", "-commandwithargs"})
    if codigo is not None:
        exigir_ejecucion_verificable(ctx, lex, cmd, f"{prog} -c", codigo=(codigo, "powershell"))
        return
    fichero = _tras_opcion(args, {"-file", "-f"})
    guion = (
        Palabra(fichero)
        if fichero is not None
        else next((a for a in args if not a.texto.startswith("-")), None)
    )
    if guion is not None:
        exigir_ejecucion_verificable(
            ctx, lex, cmd, f"{prog} {guion.texto}", guiones=[(guion, "powershell")]
        )
        return
    _sin_guion(prog, args, cmd, ctx, lex, "powershell")


# ------------------------------------------------------------- la ejecucion verificable
# Encargo de `trabajo/guion-mismo-comando` y respuesta del consultor a su fase 0 (2026-10-07). UNA
# condicion, con nombre propio, que todas las vias de ejecucion llaman y ninguna decide por su
# cuenta. Niega por defecto: lo que puede ir antes de una ejecucion, o a la vez, es una LISTA
# CERRADA (`_es_preparacion`, `_es_filtro`); todo lo demas se niega.
R_EJECUCION = (
    "encargo de `trabajo/guion-mismo-comando` (respuesta del consultor del 2026-10-07): la guardia "
    "solo deja ejecutar codigo si es SEGURO que lo que se ejecuta es lo que ella leyo al "
    "inspeccionar el comando; si no lo puede garantizar, NIEGA (RELOJ-INVIERNO.md §4.5)"
)
COMO_EJECUTAR = (
    "Como reescribirlo: el guion, con la herramienta Write, y su ejecucion en OTRA llamada; "
    "delante, solo `cd`, asignaciones con valor literal, `export X=valor` o `set -e`/`-u`/"
    "`-o pipefail`; detras, en la misma tuberia, solo `head`, `tail`, `grep`, `wc`, `sort`, "
    "`uniq` o `cut` sin redirigir su salida; y ningun `$(...)` ni acento grave en el comando."
)
FILTROS_TRAS_LA_EJECUCION = frozenset({"head", "tail", "grep", "wc", "sort", "uniq", "cut"})
EXT_GUION = (
    ".py", ".pyw", ".sh", ".bash", ".zsh", ".pl", ".rb", ".js", ".mjs", ".cjs", ".ts", ".r",
    ".ps1", ".psm1", ".bat", ".cmd",
)  # fmt: skip
EJECUTORES = frozenset({"pytest", "py.test", "make", "botsito", "pwsh", "powershell", "uv", "uvx"})
# QUE ACTIVA la condicion (respuesta del consultor a §1.12, 2026-10-07: revoca «un programa
# desconocido sigue siendo un lector», §0.d). Es una ejecucion TODO programa que no este en esta
# lista cerrada de los que NO ejecutan codigo. La lista sale de los programas de los 503 comandos
# reales de la sesion que la midio (anexo `programas_y_nombres-SALIDA.txt`) y de los que piden los
# tests de la guardia y el ritual; cada uno, con su porque.
NO_EJECUTAN: dict[str, str] = {
    # de los 503 comandos reales
    "cd": "cambia de directorio",
    "git": "control de versiones; sus alias con `!` y `--config-env` pasan por la condicion, y "
    "sus hooks son un limite declarado",
    "grep": "busca texto en ficheros",
    "sed": "transforma texto; su programa va en el comando (`-f`, un fichero de programa, se "
    "niega aparte); solo las formas de la lista admitida (`_sed_admitido`), el resto se niega",
    "awk": "transforma texto; su programa va en el comando (`-f`, se niega aparte); solo si no "
    "tiene system/getline/tuberia/redireccion (`_awk_admitido`), el resto se niega",
    "cut": "corta columnas de texto",
    "head": "lee el principio de un fichero",
    "tail": "lee el final de un fichero",
    "echo": "imprime sus argumentos",
    "printf": "imprime con formato",
    "cat": "lee ficheros",
    "wc": "cuenta lineas, palabras o bytes",
    "ls": "lista un directorio",
    "sort": "ordena lineas (`-o`, que escribe, no se admite detras de una ejecucion)",
    "uniq": "quita lineas repetidas",
    "tr": "cambia caracteres",
    "diff": "compara ficheros",
    "file": "dice el tipo de un fichero",
    "od": "vuelca bytes",
    "sha256sum": "calcula un hash",
    "tee": "copia la entrada a un fichero (detras de una ejecucion no se admite)",
    "sleep": "espera un tiempo, sin leer ni ejecutar nada",
    "mkdir": "crea directorios",
    "cp": "copia ficheros (su origen se mira como una lectura)",
    "mv": "mueve ficheros (su origen se mira como una lectura)",
    "rm": "borra ficheros (`rm -rf` sobre data/, corpus/ o knowledge/ se niega aparte)",
    "curl": "pide por red (un `@fichero` que envia se mira como una lectura)",
    "gh": "pide a la API de GitHub",
    "ruff": "analiza el codigo sin ejecutarlo",
    "mypy": "analiza los tipos sin ejecutar el codigo (un plugin de su configuracion seria "
    "codigo: limite declarado)",
    "lint-imports": "analiza los imports leyendo el codigo, sin ejecutarlo",
    "find": "recorre directorios; lo que lanza `-exec` pasa por la condicion",
    "xargs": "lanza otro programa: lo que no es un lector de metadatos pasa por la condicion",
    # de los tests de la guardia y del ritual (`tests/unit/test_guardia_claude.py`)
    "stat": "dice el tamano y las fechas de un fichero (test de stat, tamano y sha256)",
    "du": "mide el tamano de un directorio (idem)",
    "certutil": "calcula un hash en Windows con `-hashfile` (idem)",
    # Lectores que el revisor nombro (A5) o pide un comando real: entran con su porque (respuesta
    # del consultor a §1.21, punto 2). La lista solo crece en una rama cuando un comando la pida.
    "test": "evalua una condicion sobre un fichero (`-f`, `-d`); no lee su contenido ni ejecuta",
    "[": "lo mismo que `test`, en su forma con corchete",
    "[[": "el condicional del shell (`[[ -f x ]]`); evalua, no lee el contenido ni ejecuta",
    "md5sum": "calcula un hash, no ejecuta",
    "chmod": "cambia los permisos de un fichero, no lo lee ni lo ejecuta",
    "jq": "filtra JSON con su propio lenguaje, sin ejecutar programas del sistema",
    "tasklist": "lista los procesos de Windows, no lee ficheros ni ejecuta",
    # `trabajo/guardia-g1` (respuesta del consultor a la PARADA, punto 7), dos que pidio un
    # comando real (GUARDIA-G1.md §1.f, f15 y f16):
    "which": "busca un programa en el PATH y dice donde esta; no lo ejecuta ni lee su contenido",
    "rmdir": "borra un directorio VACIO; no lee ningun fichero ni ejecuta nada",
    # `trabajo/guardia-falsos-positivos` (G.6 de la hoja de ruta; D2 del encargo), uno que pidio
    # un comando real (CAPA-GENERADA.md, «La guardia»; ACTIVAR-SESION-06-MOTOR.md §b.3):
    "cmp": "compara dos ficheros byte a byte; no ejecuta ninguno (sus argumentos se miran como "
    "una lectura, como los de `diff`)",
}
# Los programas que leen un FICHERO DE PROGRAMA con una opcion: ese fichero es codigo de un
# lenguaje que la guardia no analiza (respuesta del consultor a §1.12: se niegan).
# Un subcomando de git es inocuo solo si esta aqui (respuesta del consultor a §1.21). La lista sale
# de los que aparecen en los 572 comandos reales, los 32 de RITUAL, los runbooks y los tests de la
# guardia (`formas-SALIDA.txt`). `cherry-pick` y `rebase` no estan (los niega _analizar_git con su
# mensaje); `revert` y `reset` tampoco, y caen en la condicion de subcomando fuera de la lista:
# `revert` abre un editor y `reset` cambia el arbol sin pasar por los hooks (revisor cuarta pasada,
# B5).
GIT_SUBCOMANDOS = {
    "status", "log", "add", "commit", "diff", "rev-parse", "branch", "show", "push", "checkout",
    "switch", "ls-remote", "tag", "grep", "worktree", "merge", "fetch", "rm", "config", "remote",
    "check-ignore", "symbolic-ref", "rev-list", "cat-file", "describe", "merge-base", "stash",
    "restore", "clean", "blame", "shortlog", "reflog", "name-rev", "whatchanged", "annotate",
    "archive", "update-ref", "for-each-ref",
    # Lectores y operaciones corrientes que `main` deja pasar; negarlos era una perdida frente a
    # main (revisor quinta pasada, B5). `pull` ejecuta un merge, como `merge`, y sus hooks son el
    # mismo limite declarado que los de cualquier git.
    "ls-files", "ls-tree", "show-ref", "hash-object", "pull", "show-branch", "verify-pack",
}  # fmt: skip
# Un subcomando de gh es inocuo solo si su primera palabra esta aqui (de los 503: `run`, `auth`;
# `gh alias set -s` ejecuta, revisor B3 c). `api` lee, pero su `--jq` no ejecuta codigo del repo.
# Las claves de `git -c` admitidas: lista cerrada, hoy vacia (ninguna en los 572, los 32 de RITUAL
# ni los runbooks). Con una clave, `git -c` se niega (§1.27 punto 1, opcion B).
GIT_C_CLAVES: set[str] = set()
# Las estrategias de `git merge -s` admitidas: lista cerrada, hoy vacia (el ritual usa `merge` sin
# `-s`). Con `-s`, se niega.
GIT_MERGE_ESTRATEGIAS: set[str] = set()
GH_SUBCOMANDOS = {
    "run",
    "auth",
    "api",
    "pr",
    "issue",
    "repo",
    "release",
    "search",
    "status",
    "browse",
}
# Las opciones de `sort` que EJECUTAN un programa (de los 503, ninguna): las demas ordenan texto.
SORT_OPCIONES_QUE_EJECUTAN = ("--compress-program", "--random-source")


def _opcion_abreviada(clave: str, largas: Sequence[str]) -> str | None:
    """La opcion larga de `largas` que `clave` abrevia (GNU admite prefijos: `--compress-pro` =
    `--compress-program`), o None. Niega por defecto: una abreviatura ambigua tambien casa, porque
    casa con la primera (revisor cuarta pasada, abreviaturas de `sort`)."""
    if not clave.startswith("--") or len(clave) < 3:
        return None
    return next((o for o in largas if o.startswith(clave)), None)


OPCIONES_DE_PROGRAMA: dict[str, set[str]] = {
    "awk": {"-f", "--file", "-E", "--exec", "-i", "--include", "-l", "--load"},
    "gawk": {"-f", "--file", "-E", "--exec", "-i", "--include", "-l", "--load"},
    "sed": {"-f", "--file"},
}
# LO QUE CONFIGURA la ejecucion: los nombres de entorno que se admiten en una asignacion que
# precede a un comando, en `export`, `declare -x` y `env`, y en una asignacion suelta a un nombre
# ya exportado. Lista cerrada: los nombres de los 503 comandos reales que no hacen cargar codigo.
NOMBRES_DE_ENTORNO: dict[str, str] = {
    "PYTHONUTF8": "pide a Python UTF-8 en la consola cp1252 de Windows; no carga codigo",
    "PYTHONIOENCODING": "elige la codificacion de la entrada y salida estandar de Python; no carga "
    "codigo (`trabajo/guardia-g1`, respuesta del consultor a la PARADA, punto 5)",
    "BOTSITO_ALLOW_MAIN": "la llave del ritual para el commit de estado en `main` "
    "(`RITUAL.md`); la lee el hook `pre-commit`, no carga codigo",
    # Variables del shell de los 503 (asignaciones sueltas), que guardan una ruta o un valor y no
    # hacen cargar codigo (respuesta del consultor a §1.21, punto 3).
    "S": "variable del shell con una ruta de trabajo (asignacion suelta de los 503)",
    "W": "variable del shell con una ruta de trabajo (asignacion suelta de los 503)",
    "R": "variable del shell con una ruta de trabajo (asignacion suelta de los 503)",
    "d": "variable de iteracion de un bucle `for` de los 572",
    "n": "variable de iteracion de un bucle `for` de los 572",
}
PS_LANZADORES = frozenset({
    "start-process", "saps", "start", "invoke-item", "ii", "invoke-command", "icm", "cmd",
})  # fmt: skip


def _es_interprete(prog: str) -> bool:
    """Un interprete, tambien con version (`python3.12`, `pythonw`)."""
    return (
        prog in {p.lower() for p in INTERPRETES}
        or re.fullmatch(r"pythonw?(\d+(\.\d+)*)?", prog) is not None
    )


def _nombre_de_programa(texto: str) -> str:
    nombre = os.path.basename(texto).lower()
    for ext in (".exe", ".cmd", ".bat"):
        nombre = nombre.removesuffix(ext)
    return nombre


def _lanza_una_ejecucion(texto: str) -> bool:
    """Un argumento que nombra un programa que ejecuta codigo: un interprete, un shell o uno de
    `EJECUTORES` (`make`, `pytest`, `botsito`, `uv`...)."""
    nombre = _nombre_de_programa(texto)
    return _es_interprete(nombre) or nombre in SHELLS or nombre in EJECUTORES


# Un programa de awk que ejecuta o escribe: `system(`, `getline`, una tuberia (`| "..."` o
# `"..." |`), o redirigir (`print > fichero`). Los programas de los 503 (`{print $1}`, `NR==66`) no
# casan.
def _awk_sin_cadenas_ni_regex(programa: str) -> str:
    """Devuelve el programa de `awk` con las cadenas y las `/regex/` en blanco (`""`, `//`),
    distinguiendo una `/regex/` de una division `$1/2`: una `/` abre regex solo cuando se espera un
    operando (al principio o tras un operador, `{`, `(`, `,`, `;`, `~`, `!`...), no tras un valor
    (identificador, numero, `$campo`, `)`, `]`). Asi `/a|b/` se vacia pero `$1 / 2 > $3 / 4` deja a
    la vista la redireccion (revisor quinta pasada, B2)."""
    salida: list[str] = []
    i, n, espera_operando = 0, len(programa), True
    while i < n:
        c = programa[i]
        if c in "\"'":
            j = i + 1
            while j < n and programa[j] != c:
                j += 2 if programa[j] == "\\" else 1
            salida.append('""')
            i, espera_operando = j + 1, False
        elif c == "/" and espera_operando:
            j = i + 1
            while j < n and programa[j] != "/":
                j += 2 if programa[j] == "\\" else 1
            salida.append("//")
            i, espera_operando = j + 1, False
        elif c.isspace():
            salida.append(c)
            i += 1
        elif c.isalnum() or c in "_$)]":
            salida.append(c)
            i, espera_operando = i + 1, False
        elif c in "+-" and i + 1 < n and programa[i + 1] == c:
            # `++`/`--`: no cambia si se espera un operando. Postfijo (`x++`) deja un valor, asi que
            # la `/` que sigue es division; sin esto, `print x++ / 2 > "z"` escondia la redireccion
            # (revisor sexta pasada, E1).
            salida.append(c * 2)
            i += 2
        else:  # un operador o puntuacion: lo que sigue es un operando (una `/` abriria regex)
            salida.append(c)
            i, espera_operando = i + 1, True
    return "".join(salida)


def _awk_admitido(programa: str) -> bool:
    """Un programa de `awk` se admite solo si se puede decidir que no tiene `system`, `getline`,
    una tuberia (`|`) ni una redireccion (`>`/`>>`): el `>` de comparacion si (§1.27 punto 2). Se
    quitan antes las cadenas y las `/regex/` para no confundir su contenido."""
    limpio = _awk_sin_cadenas_ni_regex(programa)
    if re.search(r"\bsystem\s*\(|\bgetline\b|\||>>", limpio):
        return False
    # Un `>` de redireccion va tras un `print`/`printf` en la sentencia; el de comparacion, no.
    for sentencia in re.split(r"[;{}\n]", limpio):
        m = re.search(r"\b(print|printf)\b", sentencia)
        if m and re.search(r"(?<![<>=!])>(?!=)", sentencia[m.end() :]):
            return False
    return True


def _sed_admitido(programa: str) -> bool:
    """Un programa de `sed` se admite solo si cada comando es una direccion con `p`, `d`, `=`, `q`
    o `n`, o un `s///`/`y///` sin las banderas `e` ni `w` (§1.27 punto 2). Cualquier otro comando
    -`e`, `r`, `R`, `w`, `W`, `a`, `i`, `c`, etiquetas...- se niega. Se recorre saltando los bloques
    `s<d>...<d>...<d>` y `y<d>...<d>...<d>` y las direcciones `/regex/`."""
    i, n = 0, len(programa)
    while i < n:
        ch = programa[i]
        if ch in " \t\n;{}!":
            i += 1
        elif ch.isdigit() or ch in "$,~+":
            i += 1  # una direccion numerica o de rango
        elif ch == "/":  # una direccion /regex/
            j = i + 1
            while j < n and programa[j] != "/":
                j += 2 if programa[j] == "\\" else 1
            if j >= n:
                return False
            i = j + 1
        elif (
            ch in "sy"
            and i + 1 < n
            and not programa[i + 1].isalnum()
            and programa[i + 1] not in " \t"
        ):
            d, j, partes = programa[i + 1], i + 2, 0
            while j < n and partes < 2:
                if programa[j] == "\\":
                    j += 2
                    continue
                if programa[j] == d:
                    partes += 1
                j += 1
            flags = ""
            while j < n and programa[j].isalpha():
                flags += programa[j]
                j += 1
            if partes < 2 or (ch == "s" and ("e" in flags or "w" in flags)):
                return False
            i = j
        elif ch in "pdq=n":
            i += 1
        else:
            return False  # cualquier otro comando (e, r, R, w, W, a, i, c, b, t, :, l...)
    return True


def _programa_awk_sed_ejecuta(prog: str, programa: str) -> bool:
    """True si el programa NO esta en la lista de lo admitido (§1.27 punto 2)."""
    if prog == "sed":
        return not _sed_admitido(programa)
    return not _awk_admitido(programa)


# Las opciones de awk/sed con VALOR que no es el programa (se saltan para hallar el operando).
_AWK_OPCION_VALOR = {"-F", "--field-separator", "-v", "--assign"}
_SED_OPCION_VALOR = {"-l", "--line-length"}
_INLINE = {"-e", "--expression", "--source"}  # su valor es un programa EN LINEA


def _modo_que_ejecuta(prog: str, args: list[Palabra], ctx: Contexto, lex: Lexico) -> str | None:
    """Por que `gh`, `sort`, `awk` o `sed` -en NO_EJECUTAN- ejecutan codigo en ESTA forma, o None.
    La forma admitida es una lista cerrada (§1.21, §1.27)."""
    textos = [a.texto for a in args]
    if prog == "gh":
        sub = next((t for t in textos if not t.startswith("-")), "")
        if sub and sub not in GH_SUBCOMANDOS:
            return f"`gh {sub}`: subcomando fuera de la lista cerrada (`gh alias set -s` ejecuta)"
    elif prog == "sort":
        mala = next(
            (
                t
                for t in textos
                if t.split("=", 1)[0] in SORT_OPCIONES_QUE_EJECUTAN
                or _opcion_abreviada(t.split("=", 1)[0], SORT_OPCIONES_QUE_EJECUTAN)
            ),
            None,
        )
        if mala is not None:
            return f"`sort {mala}`: ejecuta un programa externo"
    elif prog in {"awk", "gawk", "sed"}:
        for palabra in _piezas_de_programa(prog, args):
            valores = _valores(palabra, ctx, lex)
            if valores is None:
                return (
                    f"`{prog}` con un programa que se construye al ejecutarse: no se puede decidir"
                )
            for programa in valores:
                if _programa_awk_sed_ejecuta(prog, programa):
                    admitido = (
                        "direcciones con p/d/=/q/n y s///, y/// sin e ni w"
                        if prog == "sed"
                        else "sin system, getline, tuberia ni redireccion"
                    )
                    return f"`{prog}` con un programa fuera de la lista de lo admitido ({admitido})"
    return None


def _piezas_de_programa(prog: str, args: list[Palabra]) -> list[Palabra]:
    """Las piezas de programa de un `awk`/`sed`: el operando y cada `-e`/`--expression`/`--source`.
    Los `-f`/`--file` son ficheros, y los niega `_fichero_de_programa` aparte."""
    valor_opts = _AWK_OPCION_VALOR if prog != "sed" else _SED_OPCION_VALOR
    piezas: list[Palabra] = []
    visto_programa = False  # tras un `-e`/`-f` o el operando, lo que sigue es un fichero de entrada
    i = 0
    while i < len(args):
        tx = args[i].texto
        clave, igual, valor = tx.partition("=")
        if clave in _INLINE:
            piezas.append(
                Palabra(valor) if igual else (args[i + 1] if i + 1 < len(args) else Palabra(""))
            )
            visto_programa = True
            i += 1 if igual else 2
            continue
        if clave in {"-f", "--file"}:  # el programa viene del fichero (lo niega _fichero_de_prog.)
            visto_programa = True
            i += 1 if igual else 2
            continue
        if clave in valor_opts:  # `-F`/`-v`/`-l`: un valor que NO es el programa
            i += 1 if igual else 2
            continue
        if tx.startswith("-") and tx != "-":
            if prog == "sed" and re.fullmatch(r"-[A-Za-z]+", tx):  # cluster corto (`-ne`, `-nf`)
                letra = next((ch for ch in tx[1:] if ch in "ef"), None)
                if letra is not None:
                    pegado = tx[tx.index(letra) + 1 :]
                    if letra == "e":
                        piezas.append(
                            Palabra(pegado)
                            if pegado
                            else (args[i + 1] if i + 1 < len(args) else Palabra(""))
                        )
                    visto_programa = True
                    i += 1 if pegado else 2
                    continue
            i += 1
            continue
        if not visto_programa:
            piezas.append(args[i])
            visto_programa = True
        i += 1
    return piezas


def _git_transporte(sub: str, textos: list[str]) -> str | None:
    """`--upload-pack`/`--receive-pack`/`--exec` lanzan un programa en el otro extremo (§1.27)."""
    opt = next(
        (
            t.split("=", 1)[0]
            for t in textos
            if t.split("=", 1)[0] in {"--upload-pack", "--receive-pack", "--exec"}
        ),
        None,
    )
    return f"`git {sub} {opt}` lanza un programa en el otro extremo" if opt else None


def _git_ps_ejecuta(palabras: list[str]) -> str | None:
    """En PowerShell, un segmento con `git` cuyo subcomando o modo ejecuta codigo o esta fuera de la
    lista cerrada, o None. Reusa las mismas listas que Bash (revisor cuarta pasada, B1): `git`
    estaba en `PS_NO_EJECUTAN` y `reset`/`revert`/`bisect run`/`-c clave` pasaban en PowerShell."""
    if "git" not in palabras:
        return None
    resto = palabras[palabras.index("git") + 1 :]
    i = 0
    while i < len(resto) and resto[i].startswith("-"):
        if resto[i] == "-c":  # `git -c clave=...`: clave fuera de la lista cerrada (hoy vacia)
            clave = resto[i + 1].split("=", 1)[0].lower() if i + 1 < len(resto) else ""
            if "core.hookspath" in clave:
                return None  # lo niega el manejador de hooksPath con R_NO_VERIFY
            if clave and clave not in GIT_C_CLAVES:
                return f"git -c {clave}"
            i += 2
        elif resto[i] in GIT_CON_VALOR:
            i += 2
        else:
            i += 1
    if i >= len(resto):
        return None
    sub = resto[i]
    textos = resto[i + 1 :]
    modo = _git_transporte(sub, textos) or _modo_git(sub, textos)
    if modo is not None:
        return f"git {sub}"
    if sub not in GIT_SUBCOMANDOS and sub not in {"cherry-pick", "rebase"}:
        return f"git {sub}"
    return None


def _modo_git(sub: str, textos: list[str]) -> str | None:
    """Por que `git config`, `remote` o `merge` ejecutan en ESTA forma, o None. Solo se admiten las
    formas medidas en los 572 comandos reales, los 32 de RITUAL y los runbooks (§1.27 punto 1):
    `config` y `remote` de solo lectura, y `merge` sin `-s`."""
    posicionales = [x for x in textos if not x.startswith("-")]
    if sub == "config":
        if any("core.hookspath" in x.lower() for x in textos):
            return None  # lo niega el manejador especifico con R_NO_VERIFY
        lee = any(
            o in textos
            for o in ("--get", "--get-all", "--get-regexp", "--get-urlmatch", "--list", "-l")
        )
        # Una sola clave y sin valor es un `get` (la forma medida, `config core.autocrlf`); fijar
        # una clave (dos posicionales o `--add`/`--replace-all`/`--unset`) se niega.
        if lee or (len(posicionales) <= 1 and not (set(textos) & {"--add", "--replace-all"})):
            return None
        return "`git config` que fija un valor: solo se admite leer la configuracion"
    if sub == "remote":
        if not posicionales or posicionales[0] in {"show", "get-url", "-v", "--verbose"}:
            return None
        return f"`git remote {posicionales[0]}`: solo se admite leer los remotos (`-v`, `show`)"
    if sub in {"merge", "pull"}:
        # `pull` hace un merge (o un rebase): cierra `-s`/`--strategy` igual que `merge`, y el
        # `--rebase` ejecuta un rebase que `_analizar_git` niega como subcomando (revisor 6a, E2).
        estrategia = _tras_opcion([Palabra(x) for x in textos], {"-s", "--strategy"})
        if estrategia is not None and estrategia not in GIT_MERGE_ESTRATEGIAS:
            return f"`git {sub} -s {estrategia}`: estrategia fuera de la lista cerrada"
        if sub == "pull" and any(
            t == "--rebase" or t.startswith("--rebase=") or t == "-r" for t in textos
        ):
            return "`git pull --rebase` ejecuta un rebase, que se niega como subcomando"
    return None


# Los builtins del shell que FIJAN una variable (§1.27 punto 3): se niegan si fijan un nombre fuera
# de `NOMBRES_DE_ENTORNO`. `let`, `(( ))` y `getopts` se niegan enteros (fijan nombres que la
# guardia no puede atar a la lista con seguridad); ninguno aparece en los 572.
BUILTINS_QUE_FIJAN = {
    "read", "declare", "typeset", "local", "readonly", "mapfile", "readarray", "getopts", "let",
}  # fmt: skip
# Todos los comandos internos (builtins) y palabras clave del shell que la guardia conoce. La
# decision del consultor a §1.27 punto 3 es una CONDICION, no una enumeracion de los que se niegan:
# un builtin que no este admitido -en `NO_EJECUTAN`, en los lectores, en los que fijan una variable
# o en lo que ya maneja `analizar_comando` (`set`, `export`, `unset`, `eval`, `source`, `.`, `trap`,
# `command`, `builtin`, `exec`, `time`)- se NIEGA, porque puede cambiar el estado del shell o cargar
# codigo (revisor quinta pasada, B1). Las palabras clave de sintaxis (`for`, `if`...) las ve el
# tokenizador. Un builtin FUTURO que no este aqui parece un programa del entorno (limite de §1.16).
BUILTINS_SHELL = {
    "alias", "bg", "bind", "break", "builtin", "caller", "cd", "command", "compgen", "complete",
    "compopt", "continue", "declare", "dirs", "disown", "echo", "enable", "eval", "exec", "exit",
    "export", "false", "fc", "fg", "getopts", "hash", "help", "history", "jobs", "kill", "let",
    "local", "logout", "mapfile", "popd", "printf", "pushd", "pwd", "read", "readarray", "readonly",
    "return", "set", "shift", "shopt", "source", "suspend", "test", "times", "trap", "true", "type",
    "typeset", "ulimit", "umask", "unalias", "unset", "wait", ".", ":", "[", "[[",
}  # fmt: skip
_BUILTINS_MANEJADOS = {
    "set", "export", "unset", "eval", "source", ".", "trap", "command", "builtin", "exec", "time",
    "cd", "printf", "alias", "unalias", "true", "false", ":", "break", "continue", "return", "exit",
    "logout",
}  # fmt: skip
# Un builtin que NO esta admitido por ninguna via: se niega por defecto (la condicion de §1.27.3).
BUILTINS_NO_ADMITIDOS = (
    BUILTINS_SHELL
    - set(NO_EJECUTAN)
    - LECTOR_DE_METADATOS
    - BUILTINS_QUE_FIJAN
    - _BUILTINS_MANEJADOS
)


def _exigir_for(bucle: str) -> None:
    """La variable de un bucle `for` solo puede ser un nombre de la lista (§1.27 punto 3)."""
    if not _nombre_admitido(bucle):
        _niega(
            f"for {bucle}",
            f"el bucle `for` fija `{bucle}`, que no esta en la lista (`NOMBRES_DE_ENTORNO`)",
        )


def _exigir_sin_aritmetica(texto: str) -> None:
    """Toda via que fije o cambie una variable del shell solo admite nombres de `NOMBRES_DE_ENTORNO`
    (§1.27 punto 3): el comando aritmetico `(( ... ))` se niega entero; la expansion aritmetica
    `$(( NOMBRE = ... ))` y la expansion `${NOMBRE:=...}`/`${NOMBRE=...}`, si el nombre no esta en
    la lista (revisor sexta pasada, E3)."""
    if re.search(r"(?:^|[;&|\n]|\bdo\b|\bthen\b|\belse\b)\s*\(\(", texto):
        _niega(
            "(( ... ))",
            "un comando aritmetico `(( ... ))` fija una variable del shell que la guardia no puede "
            "atar a la lista cerrada (`NOMBRES_DE_ENTORNO`)",
        )
    # `${NOMBRE:=...}` / `${NOMBRE=...}`: asigna por defecto (no `:-`/`:?`/`:+`).
    for nombre in re.findall(r"\$\{\s*([A-Za-z_]\w*)\s*:?=", texto):
        if not _nombre_admitido(nombre):
            _niega(
                f"${{{nombre}:=...}}",
                f"la expansion `${{{nombre}:=...}}` fija `{nombre}`, fuera de la lista cerrada "
                "(`NOMBRES_DE_ENTORNO`)",
            )
    # `$(( ... NOMBRE = ... ))`: una asignacion (`=`, `+=`, `++`...) dentro de una expansion
    # aritmetica; no `==`/`>=`/`<=`/`!=`.
    for interior in re.findall(r"\$\(\((.*?)\)\)", texto, re.S):
        for nombre in re.findall(
            r"(?<![<>=!+\-*/%&|^])\b([A-Za-z_]\w*)\s*(?:\+\+|--|[+\-*/%&|^]?=(?!=))", interior
        ):
            if not _nombre_admitido(nombre):
                _niega(
                    f"$(( {nombre}=... ))",
                    f"la expansion aritmetica fija `{nombre}`, que no esta en la lista cerrada "
                    "(`NOMBRES_DE_ENTORNO`)",
                )


def _exigir_builtin_que_fija(prog: str, args: list[Palabra], cmd: Comando) -> None:
    textos = [a.texto for a in args]
    if prog in {"let", "getopts"} or prog == "mapfile" or prog == "readarray":
        # `let x=1`, `getopts o v`, `mapfile -t x`: el nombre puede no ser literal o venir de una
        # expresion; se niega salvo que TODOS los nombres que se vean esten en la lista.
        nombres = [
            x.split("=", 1)[0] for x in textos if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(=.*)?", x)
        ]
        if prog in {"let"} or any(not _nombre_admitido(n) for n in nombres) or not nombres:
            _niega(
                f"{prog} {' '.join(textos[:2])}",
                f"`{prog}` fija una variable del shell, y su nombre no se puede atar a la lista "
                "cerrada (`NOMBRES_DE_ENTORNO`)",
            )
        return
    if prog == "read":  # read lleva opciones con valor (`-n`, `-p`...) que no son nombres (B3/A1)
        _exigir_read_que_fija(args)
        return
    # declare / typeset / local / readonly: cada nombre que fijan, de la lista. El nombre base,
    # antes de `[indice]` (`read 'PATH[0]'`: revisor cuarta pasada, B3).
    for a in args:
        if a.texto.startswith("-"):
            if a.texto in {"-n", "--nameref"}:  # un nameref apunta a otra variable (revisor 5a, B3)
                _niega(
                    f"{prog} -n",
                    f"`{prog} -n` crea una referencia a otra variable, y lo que fija no se puede "
                    "atar a la lista cerrada (`NOMBRES_DE_ENTORNO`)",
                )
            continue
        _exigir_un_nombre_que_fija(prog, a)


def _exigir_un_nombre_que_fija(prog: str, a: Palabra) -> None:
    """Un nombre que un builtin fija: dinamico (`$S`) o fuera de la lista cerrada se niega."""
    if "\x00" in a.texto:  # un nombre que se construye al ejecutarse (`read $S`): revisor 5a, B3
        _niega(
            f"{prog} {_visible(Comando([a], [], [], {}, []))}",
            f"`{prog}` fija una variable cuyo nombre se construye al ejecutarse, fuera de la lista "
            "cerrada (`NOMBRES_DE_ENTORNO`)",
        )
    nombre = a.texto.split("=", 1)[0].split("[", 1)[0]
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", nombre) and not _nombre_admitido(nombre):
        _niega(
            f"{prog} {nombre}",
            f"`{prog}` fija `{nombre}`, que no esta en la lista cerrada (`NOMBRES_DE_ENTORNO`)",
        )


# Opciones de `read` con un VALOR que no es un nombre de variable (`-n` cuenta caracteres, `-p` es
# el prompt...); `-a NOMBRE` si es un nombre (el array). Las demas (`-r`, `-s`, `-e`) son banderas.
_READ_OPCION_VALOR = {"-d", "-i", "-n", "-N", "-p", "-t", "-u"}


def _exigir_read_que_fija(args: list[Palabra]) -> None:
    i = 0
    while i < len(args):
        t = args[i].texto
        if t == "-a" and i + 1 < len(args):  # `-a NOMBRE`: el array es un nombre de la lista
            _exigir_un_nombre_que_fija("read", args[i + 1])
            i += 2
        elif t in _READ_OPCION_VALOR:  # su valor (el siguiente) no es un nombre
            i += 2
        elif t.startswith("-"):  # una bandera o un cluster (`-rn1`, `-rs`): no es un nombre
            i += 1
        else:
            _exigir_un_nombre_que_fija("read", args[i])
            i += 1


def _no_ejecuta(prog: str) -> bool:
    """Si el programa esta en la lista cerrada de los que no ejecutan codigo."""
    return prog in NO_EJECUTAN


def _nombre_admitido(nombre: str) -> bool:
    """Si un nombre de entorno esta en la lista cerrada (`NOMBRES_DE_ENTORNO`)."""
    return nombre in NOMBRES_DE_ENTORNO


def _exigir_nombres_de_entorno(cmd: Comando) -> None:
    """Cada nombre de entorno que el comando fija, de la lista cerrada: el de una asignacion que
    precede a un comando, el de `export`, `declare -x`/`typeset -x`, y el de una asignacion suelta
    o un `declare` a un nombre YA exportado (cambia el entorno de lo que corre despues)."""
    por = (
        "el nombre de entorno `{}` no esta en la lista cerrada (`NOMBRES_DE_ENTORNO`): una "
        "variable de entorno puede cambiar que codigo se carga (`PYTHONPATH`, `BASH_ENV`, "
        "`LD_PRELOAD`...)"
    )
    como = (
        "Como reescribirlo: sin esa variable. Si hace falta, el consultor la anade a "
        "`NOMBRES_DE_ENTORNO` con su porque."
    )
    # TODA asignacion -suelta, la que precede a un comando, `export`, `env` y `declare`- solo admite
    # un nombre de la lista (respuesta del consultor a §1.21, punto 3): bash interpreta algunos
    # nombres aunque no se exporten (`CDPATH`, `IFS`, `PATH`...), asi que no se mira el entorno.
    for nombre in cmd.asignaciones:
        if not _nombre_admitido(nombre):
            _niega(f"{nombre}=...", por.format(nombre), como)
    if not cmd.argv:
        return
    cabeza = _nombre_de_programa(cmd.argv[0].texto)
    # `unset PATH` quita una variable del entorno de lo que corre despues (revisor cuarta pasada,
    # B2): solo se admite si el nombre esta en la lista cerrada (`unset -f`/`-v` son opciones).
    if cabeza == "unset":
        for a in cmd.argv[1:]:
            if a.texto.startswith("-"):
                continue
            nombre = a.texto.split("=", 1)[0].split("[", 1)[0]
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", nombre) and not _nombre_admitido(nombre):
                _niega(f"unset {nombre}", por.format(nombre), como)
        return
    if cabeza not in {"export", "declare", "typeset", "readonly", "local"}:
        return
    for a in cmd.argv[1:]:
        if a.texto.startswith("-"):
            continue
        nombre = a.texto.split("=", 1)[0]
        if not _nombre_admitido(nombre):
            _niega(f"{cabeza} {nombre}", por.format(nombre), como)


def _fichero_de_programa(prog: str, args: list[Palabra]) -> Palabra | None:
    """El fichero de programa de `awk -f x` o `sed -f x` (`--file=x`, `-fx`), o None."""
    opciones = OPCIONES_DE_PROGRAMA.get(prog)
    if not opciones:
        return None
    # Las letras cortas que toman valor (pegado o en la ficha siguiente): las de programa y las
    # demas, para saber donde acaba un grupo como `-nf x` o `-vx=1` (revisor, B7).
    con_valor = {"awk": "fEilvF", "gawk": "fEilvF", "sed": "fel"}[prog]
    de_programa = {o[1] for o in opciones if len(o) == 2}
    for i, a in enumerate(args):
        clave, igual, valor = a.texto.partition("=")
        if clave in opciones:
            if igual:
                return Palabra(valor)
            return args[i + 1] if i + 1 < len(args) else Palabra("")
        if not re.fullmatch(r"-[A-Za-z]\S*", a.texto):
            continue
        for k, letra in enumerate(a.texto[1:], start=1):
            if prog == "sed" and letra == "i":
                break  # `-i[SUFIJO]`: lo que sigue es el sufijo
            if letra in con_valor:
                pegado = a.texto[k + 1 :]
                if letra in de_programa:
                    if pegado:
                        return Palabra(pegado)
                    return args[i + 1] if i + 1 < len(args) else Palabra("")
                break
    return None


def _ficheros_de_un_programa_desconocido(
    args: list[Palabra], ctx: Contexto, lex: Lexico
) -> tuple[list[Palabra], bool]:
    """Los argumentos de un programa desconocido que son ficheros que existen (y si alguno se
    construye al ejecutarse): cualquiera puede ser el codigo que ejecuta."""
    ficheros: list[Palabra] = []
    dinamico = False
    for a in args:
        if a.texto.startswith("-") and "=" not in a.texto:
            continue
        valores = _valores(a, ctx, lex)
        if valores is None or re.search(r"\{[^}]*(,|\.\.)[^}]*\}", a.texto):
            dinamico = True  # tambien una expansion de llaves (`{a,b}.py`): revisor, B4
            continue
        for v in valores:
            # El argumento entero y cada trozo suyo: una cadena de comando (`watch "python x"`,
            # `-o ProxyCommand="python x"`, `exec=./x`) nombra lo que ejecutara (revisor, B4).
            for candidato in {v, *re.split(r"[\s=,;!'\"]+", v)}:
                if candidato and os.path.isfile(_absoluta(candidato, ctx.cwd)):
                    ficheros.append(Palabra(candidato))
    return ficheros, dinamico


def _ejecucion_de_un_programa_desconocido(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    """Un programa fuera de `NO_EJECUTAN` es una ejecucion: pasa por la condicion, y cada
    argumento suyo que sea un fichero que existe y no es el de `main` se niega, porque puede ser
    el codigo que ejecuta (`php x.php`, con `x.php` nuevo)."""
    ficheros, dinamico = _ficheros_de_un_programa_desconocido(args, ctx, lex)
    # Y si lanza otro programa que ejecuta (`sudo make check`, `winpty botsito ...`): lo que este
    # ejecute no se ve por sus argumentos (el `Makefile`, el codigo de `src/`).
    trozos = [
        trozo
        for a in args
        for trozo in re.split(r"[\s=,;!'\"]+", a.texto)
        if trozo and "\x00" not in trozo
    ]
    lanzada = next((x for x in trozos if _lanza_una_ejecucion(x)), None)
    indecidible = None
    if lanzada is not None:
        indecidible = f"`{prog}` lanza `{lanzada}`, y lo que ejecute no se ve por sus argumentos"
    elif dinamico:
        indecidible = (
            f"`{prog}` recibe un argumento que se construye al ejecutarse, y puede ser el "
            "fichero que ejecute"
        )
    exigir_ejecucion_verificable(
        ctx,
        lex,
        cmd,
        prog,
        guiones=[(f, "desconocido") for f in ficheros],
        indecidible=indecidible,
    )


# ------------------------------------------------------------- ffprobe y ffmpeg, lista cerrada
R_FFMPEG = (
    "encargo de `trabajo/guardia-ffmpeg` (decision del consultor del 2026-10-22): ffprobe y ffmpeg "
    "solo en cuatro formas de LISTA CERRADA sobre un video que no se protege -ffprobe de "
    "metadatos, ffmpeg que mide silencios o volumen con la salida nula y ffmpeg que extrae el "
    "audio a un fichero FUERA del repositorio-; todo lo demas se niega "
    "(docs/validation/GUARDIA-FFMPEG.md)"
)
COMO_FFMPEG = (
    "Como reescribirlo: una de las cuatro formas, con rutas literales y nada mas: "
    "`ffprobe [-v X] [-hide_banner] [-show_format] [-show_streams] [-show_entries X] [-of X] "
    "[-select_streams X] <video>`; `ffmpeg [-hide_banner] [-nostdin] [-nostats] [-v X] -i <video> "
    "-vn -sn -dn -af silencedetect=noise=<n>dB:d=<n> -f null -` (o `-af volumedetect`); y "
    "`ffmpeg [...] -i <video> -vn -sn -dn [-ac N] [-ar N] [-c:a X] <fuera del repo>.wav|.flac|.mp3|"
    ".m4a` (la skill ingerir-sesion, paso 2)."
)
PROGRAMAS_FFMPEG = frozenset({"ffmpeg", "ffprobe"})
# Las opciones de cada forma, cerradas: las que toman valor (con el patron de su valor) y las que
# no. Una que no esta se niega: ffmpeg y ffprobe tienen cientos que escriben o leen otros ficheros
# (-report, -vstats_file, -progress, -dump_attachment, -f concat, -filter_script...).
FFPROBE_CON_VALOR: dict[str, str] = {
    "-v": r"[A-Za-z0-9+_-]+",
    "-loglevel": r"[A-Za-z0-9+_-]+",
    "-show_entries": r"[A-Za-z0-9_=:,.-]+",
    "-of": r"[A-Za-z0-9_=:,.-]+",
    "-print_format": r"[A-Za-z0-9_=:,.-]+",
    "-select_streams": r"[A-Za-z0-9_:.#-]+",
}
FFPROBE_SIN_VALOR = frozenset({"-hide_banner", "-show_format", "-show_streams"})
FFMPEG_GENERALES_CON_VALOR: dict[str, str] = {
    "-v": r"[A-Za-z0-9+_-]+",
    "-loglevel": r"[A-Za-z0-9+_-]+",
}
FFMPEG_GENERALES_SIN_VALOR = frozenset({"-hide_banner", "-nostdin", "-nostats", "-y", "-n"})
FFMPEG_SIN_VIDEO = ("-vn", "-sn", "-dn")  # las tres, en las dos formas de ffmpeg
FFMPEG_MEDIDA_CON_VALOR: dict[str, str] = {
    "-af": r"silencedetect=noise=-?\d+(?:\.\d+)?dB:d=\d+(?:\.\d+)?|volumedetect",
    "-f": r"null",
}
FFMPEG_EXTRACCION_CON_VALOR: dict[str, str] = {
    "-ac": r"\d+",
    "-ar": r"\d+",
    "-c:a": r"[A-Za-z0-9_]+",
    "-acodec": r"[A-Za-z0-9_]+",
}
DISPOSITIVOS_NULOS = frozenset({"NUL", "nul", "/dev/null"})
SALIDAS_NULAS = DISPOSITIVOS_NULOS | {"-"}  # la de la medida: con `-f null` no escribe nada
# No se reutiliza `EXTENSIONES_AUDIO` de `scripts/transcribir_sesion.py`: lleva contenedores de
# video (encargo).
EXTENSIONES_DE_EXTRACCION = (".wav", ".flac", ".mp3", ".m4a")
# La entrada: un contenedor de video por su extension Y por sus bytes magicos -ISO BMFF, `ftyp` en
# el desplazamiento 4; Matroska/WebM, 1A 45 DF A3 al principio-. Una lista HLS con un byte nulo
# pasaba la comprobacion de «texto» y ffprobe la leia como `hls` con el video de marzo dentro
# (respuesta del consultor del 2026-10-22, punto 1). La extension se compara en minusculas.
EXTENSIONES_DE_VIDEO = (".mp4", ".mov", ".mkv", ".webm")
MAGIA_ISO_BMFF = (4, b"ftyp")
MAGIA_MATROSKA = (0, b"\x1a\x45\xdf\xa3")
# Un prefijo de protocolo (`concat:`, `file:`, `subfile,`...): lo que va antes de `:` o `,` son
# solo los caracteres de un esquema de ffmpeg. Una letra de unidad de Windows con su barra no lo
# es (`C:/x`, `C:\x`); `C:x`, si.
_PROTOCOLO = re.compile(r"^[A-Za-z0-9+.-]*[:,]")
_UNIDAD = re.compile(r"^[A-Za-z]:[\\/]")


class FfmpegNegadoError(Exception):
    """Una pieza del comando fuera de la lista cerrada de ffprobe y ffmpeg."""


def _ffmpeg_valor(args: list[str], i: int, patron: str) -> str:
    if i + 1 >= len(args):
        raise FfmpegNegadoError(f"`{args[i]}` sin su valor")
    valor = args[i + 1]
    if not re.fullmatch(patron, valor):
        raise FfmpegNegadoError(f"`{args[i]} {valor}`: un valor fuera de la lista cerrada")
    return valor


def _ffmpeg_ruta(valor: str, ctx: Contexto, que: str) -> str:
    """La ruta absoluta de una entrada o una salida, o `FfmpegNegadoError`."""
    if not valor or valor == "-":
        raise FfmpegNegadoError(f"{que} `{valor}`: la entrada o salida estandar no es un fichero")
    if _PROTOCOLO.match(valor) and not _UNIDAD.match(valor):
        raise FfmpegNegadoError(f"{que} `{valor}` lleva un prefijo de protocolo")
    if "%" in valor:
        raise FfmpegNegadoError(f"{que} `{valor}`: un patron (`%d`) son muchos ficheros")
    if valor.startswith(("\\\\", "//")):  # `\\?\C:\...`, `\\.\`, `\\servidor\` (revisor, b3)
        raise FfmpegNegadoError(f"{que} `{valor}` es una ruta de dispositivo o de red")
    return _absoluta(valor, ctx.cwd)


def _ffmpeg_formas(prog: str, args: list[str], ctx: Contexto) -> list[str]:
    """Las entradas de la forma admitida en la que encaja el comando, o `FfmpegNegadoError`."""
    vistas: set[str] = set()
    entradas: list[str] = []
    if prog == "ffprobe":
        i = 0
        while i < len(args):
            t = args[i]
            if t in vistas:
                raise FfmpegNegadoError(f"`{t}` repetida")
            vistas.add(t)
            if t in FFPROBE_SIN_VALOR:
                i += 1
            elif t in FFPROBE_CON_VALOR:
                _ffmpeg_valor(args, i, FFPROBE_CON_VALOR[t])
                i += 2
            elif t == "-i":
                entradas.append(_ffmpeg_valor(args, i, r"(?s).+"))
                i += 2
            elif t.startswith("-"):
                raise FfmpegNegadoError(f"`ffprobe {t}`: una opcion fuera de la lista cerrada")
            else:
                vistas.discard(t)
                entradas.append(t)
                i += 1
        if len(entradas) != 1:
            raise FfmpegNegadoError(f"{len(entradas)} ficheros de entrada: tiene que ser uno")
        return entradas
    # ffmpeg: [generales] -i <video> [generales y opciones de salida] <salida>, la salida al final.
    if not args or args[-1].startswith("-") and args[-1] != "-":
        raise FfmpegNegadoError("sin una salida al final")
    salida, resto = args[-1], args[:-1]
    if resto.count("-i") != 1:
        raise FfmpegNegadoError("tiene que llevar exactamente un `-i`")
    tras_la_entrada = False
    de_salida: dict[str, str | None] = {}
    i = 0
    while i < len(resto):
        t = resto[i]
        if t in vistas:
            raise FfmpegNegadoError(f"`{t}` repetida")
        vistas.add(t)
        if t in FFMPEG_GENERALES_SIN_VALOR:
            i += 1
        elif t in FFMPEG_GENERALES_CON_VALOR:
            _ffmpeg_valor(resto, i, FFMPEG_GENERALES_CON_VALOR[t])
            i += 2
        elif t == "-i":
            entradas.append(_ffmpeg_valor(resto, i, r"(?s).+"))
            tras_la_entrada = True
            i += 2
        elif not tras_la_entrada:
            # Antes de `-i`, una opcion de salida seria de ENTRADA (`-f concat -i lista`).
            raise FfmpegNegadoError(f"`ffmpeg {t}` antes de `-i`: solo las opciones generales")
        elif t in FFMPEG_SIN_VIDEO:
            de_salida[t] = None
            i += 1
        elif t in FFMPEG_MEDIDA_CON_VALOR:
            de_salida[t] = _ffmpeg_valor(resto, i, FFMPEG_MEDIDA_CON_VALOR[t])
            i += 2
        elif t in FFMPEG_EXTRACCION_CON_VALOR:
            de_salida[t] = _ffmpeg_valor(resto, i, FFMPEG_EXTRACCION_CON_VALOR[t])
            i += 2
        else:
            raise FfmpegNegadoError(f"`ffmpeg {t}`: opcion o fichero fuera de la lista cerrada")
    if any(o not in de_salida for o in FFMPEG_SIN_VIDEO):
        raise FfmpegNegadoError("le falta alguna de `-vn -sn -dn`")
    medida = set(de_salida) & set(FFMPEG_MEDIDA_CON_VALOR)
    extraccion = set(de_salida) & set(FFMPEG_EXTRACCION_CON_VALOR)
    if medida:
        if extraccion or medida != set(FFMPEG_MEDIDA_CON_VALOR):
            raise FfmpegNegadoError(
                "la medida es `-af <silencedetect|volumedetect> -f null` y nada mas"
            )
        if salida not in SALIDAS_NULAS:
            raise FfmpegNegadoError(f"la medida escribe en `{salida}`: solo `-`, NUL o /dev/null")
        return entradas
    if "-c:a" in extraccion and "-acodec" in extraccion:
        raise FfmpegNegadoError("`-c:a` y `-acodec` a la vez")
    destino = _ffmpeg_ruta(salida, ctx, "la salida")
    if not salida.lower().endswith(EXTENSIONES_DE_EXTRACCION):
        raise FfmpegNegadoError(f"la salida `{salida}` no es un fichero de audio de la lista")
    if _ffmpeg_dentro_del_repo(destino, ctx):
        raise FfmpegNegadoError(f"la salida `{salida}` esta dentro del repositorio")
    return entradas


def _ffmpeg_formas_de_la_ruta(ruta: str) -> tuple[str, ...]:
    """La ruta absoluta por su texto, RESUELTA (`realpath`: un enlace, `\\\\?\\C:\\...`, un nombre
    corto 8.3 de Windows; revisor de la rama, b3) y sin los puntos ni espacios del final de cada
    nombre, que Windows quita al abrir (`Bot v3.` y `Bot v3 ` son `Bot v3`: medido en la respuesta
    del consultor del 2026-10-22; en Linux son otro directorio, y negar de mas ahi no abre nada)."""
    sin_finales = os.path.normpath(re.sub(r"[ .]+(?=[\\/]|$)", "", ruta))
    return (ruta, os.path.realpath(ruta), sin_finales)


def _ffmpeg_dentro_del_repo(ruta: str, ctx: Contexto) -> bool:
    """En cualquiera de sus formas (`_ffmpeg_formas_de_la_ruta`), dentro de la raiz."""
    return any(ctx.politica.relativa(r) is not None for r in _ffmpeg_formas_de_la_ruta(ruta))


def _ffmpeg_es_video(ruta: str) -> bool:
    """Si es un contenedor de video por su extension y por sus bytes magicos. Uno que no se puede
    leer no lo es: no se sabe que es."""
    if not ruta.lower().endswith(EXTENSIONES_DE_VIDEO):
        return False
    try:
        with open(ruta, "rb") as f:
            principio = f.read(4096)
    except OSError:
        return False
    return any(principio[d : d + len(m)] == m for d, m in (MAGIA_ISO_BMFF, MAGIA_MATROSKA))


def _ffmpeg_es_texto(ruta: str) -> bool:
    """Segunda barrera, detras de los bytes magicos: si el principio del fichero no lleva ningun
    byte nulo. Sola no basta -un nulo la burla (respuesta del consultor del 2026-10-22, punto 1)-,
    pero no cuesta nada: los videos de sesion medidos llevan el primer nulo en el byte 0 (mp4) o
    en el 45 (mkv). Uno que no se puede leer cuenta como texto."""
    try:
        with open(ruta, "rb") as f:
            return b"\x00" not in f.read(4096)
    except OSError:
        return True


def _analizar_ffmpeg(
    prog: str, args: list[Palabra], cmd: Comando, ctx: Contexto, lex: Lexico
) -> None:
    """ffprobe y ffmpeg: pasan SOLO en una de las cuatro formas de la lista cerrada, con cada
    entrada legible; todo lo demas se niega con `R_FFMPEG`. Excepcion declarada a la familia 3
    (cabecera): estas formas no pasan por `exigir_ejecucion_verificable` -no hay guion que leer: lo
    que ejecutan es ffmpeg, y sus ficheros son datos de audio y video-, pero lo que va antes y a la
    vez en el mismo comando se exige igual (`_exigir_lo_de_antes`, `_exigir_lo_de_a_la_vez`:
    revisor de la rama, a1/b1/b2/b4)."""

    def niega(por: str) -> NoReturn:
        raise BloqueoError(f"`{prog}`: {por}.\nRegla: {R_FFMPEG}.\n{COMO_FFMPEG}")

    if ctx.en_sustitucion:
        niega("va dentro de una sustitucion `$(...)`")
    nivel = ctx.nivel if ctx.nivel is not None else lex
    if nivel.sustituciones or _hay_sustitucion_de_proceso(nivel):
        niega("el comando lleva una sustitucion (`$(...)`, acentos graves o `<(...)`)")
    # Antes, solo `cd` literal (no `cd -`), asignaciones literales, `export` o `set`; a la vez, en
    # la tuberia, solo filtros, y nada en segundo plano: `find ... -exec ffprobe {}`, `cd -`,
    # `| tee` y `&` pasaban sin esto (revisor, b1, b2 y b4).
    _exigir_lo_de_antes(ctx, cmd, prog)
    _exigir_lo_de_a_la_vez(ctx, cmd, prog)
    if cmd.entradas or cmd.heredocs:
        niega("lleva una redireccion de entrada (`<`, `<>`, `<<`): la medida no lee de la entrada")
    textos: list[str] = []
    for a in args:
        valores = _valores(a, ctx, lex)
        if (
            a.glob
            or re.search(r"\{[^}]*(,|\.\.)[^}]*\}", a.texto)
            or valores is None
            or len(valores) != 1
        ):
            visible = re.sub(r"\x00[SV]([^\x00]*)\x00", r"$\1", a.texto)
            niega(f"el argumento `{visible}` se construye al ejecutarse")
        textos.append(valores[0])
    try:
        entradas = _ffmpeg_formas(prog, textos, ctx)
        rutas = [(e, _ffmpeg_ruta(e, ctx, "la entrada")) for e in entradas]
    except FfmpegNegadoError as exc:
        niega(str(exc))
    for nombre, ruta in rutas:
        for r in _ffmpeg_formas_de_la_ruta(ruta):  # por su texto, resuelta y sin finales
            motivo = ctx.politica.motivo_fichero(r)
            if motivo:
                raise BloqueoError(f"ejecutar {nombre}.\nRegla: {motivo}.")
        if os.path.isdir(ruta):
            niega(f"la entrada {nombre} es un directorio")
        if not _ffmpeg_es_video(ruta):
            niega(
                f"la entrada {nombre} no es un contenedor de video reconocido (extension "
                f"{', '.join(EXTENSIONES_DE_VIDEO)} y sus bytes magicos), o no se puede leer: "
                "ffmpeg lee una lista (`#EXTM3U`, `ffconcat`) como los ficheros que nombra"
            )
        if _ffmpeg_es_texto(ruta):
            niega(f"la entrada {nombre} es texto: ffmpeg puede leerla como una lista")
    for op, destino in cmd.salidas:
        if op in {">&", "<&"} and re.fullmatch(r"\d+-?|-", destino.texto):
            continue  # `2>&1`: a otro descriptor, no a un fichero
        valores = _valores(destino, ctx, lex)
        if destino.glob or valores is None or len(valores) != 1:
            niega("redirige su salida a un fichero que se construye al ejecutarse")
        if valores[0] in DISPOSITIVOS_NULOS:
            continue
        if _ffmpeg_dentro_del_repo(_absoluta(valores[0], ctx.cwd), ctx):
            niega(f"redirige su salida a {valores[0]}, dentro del repositorio")


def _es_fichero_de_la_rama(texto: str, ctx: Contexto) -> bool:
    """`./x`, `../x` o una ruta con `/` dentro del repositorio (salvo `.venv/`, los programas del
    entorno virtual): es codigo de la rama, se llame como se llame."""
    if texto.startswith(("./", "../", ".\\", "..\\")):
        return True
    if "/" not in texto and "\\" not in texto:
        return False
    rel = ctx.politica.relativa(_absoluta(texto, ctx.cwd))
    return rel is not None and not rel.startswith(".venv/")


def _es_fichero_programa(texto: str, ctx: Contexto) -> bool:
    """El programa es un FICHERO (`./x`, `x.py`, una ruta del repositorio), no un programa del
    entorno: es codigo, y lo que se ejecuta es su contenido."""
    if texto.lower().endswith(EXT_GUION) or texto.startswith(("./", "../", ".\\", "..\\")):
        return True
    if "/" in texto or "\\" in texto:
        return ctx.politica.relativa(_absoluta(texto, ctx.cwd)) is not None
    return False


def _lenguaje_del_fichero(ruta: str) -> str:
    """Con que se lee un fichero que se ejecuta: por su extension o por su `#!`."""
    bajo = ruta.lower()
    if bajo.endswith((".py", ".pyw")):
        return "python"
    if bajo.endswith((".sh", ".bash", ".zsh")):
        return "shell"
    if bajo.endswith((".ps1", ".psm1")):
        return "powershell"
    try:
        with open(ruta, encoding="utf-8", errors="replace") as f:
            primera = f.readline()
    except OSError:
        return "desconocido"
    if primera.startswith("#!") and "python" in primera:
        return "python"
    if primera.startswith("#!") and re.search(r"\b(ba|z|da)?sh\b", primera):
        return "shell"
    return "desconocido"


def _ejecucion_lanzada(lanzador: Comando, argv: list[Palabra], ctx: Contexto, lex: Lexico) -> None:
    """Lo que ejecuta otro programa (`find -exec`, un alias de git con `!`): se analiza como un
    comando que corre A LA VEZ que su lanzador, que va delante en la secuencia."""
    if not argv:
        return
    lanzado = Comando(list(argv), [], [], {}, [])
    sub = _sub(ctx)
    sub.secuencia, sub.posicion, sub.nivel = [lanzador, lanzado], 1, ctx.nivel
    analizar_comando(lanzado, sub, lex)


def _literal(p: Palabra) -> bool:
    return "\x00" not in p.texto and not p.glob


def _set_admitido(opciones: list[str]) -> bool:
    """`set -e`, `set -u`, `set -o pipefail` y sus combinaciones (`set -euo pipefail`)."""
    if not opciones:
        return False
    i = 0
    while i < len(opciones):
        m = re.fullmatch(r"-([eu]*)(o?)", opciones[i])
        if not m or not (m.group(1) or m.group(2)):
            return False
        i += 1
        if m.group(2):
            if i >= len(opciones) or opciones[i] != "pipefail":
                return False
            i += 1
    return True


def _es_preparacion(cmd: Comando) -> bool:
    """Lo UNICO que puede ir antes de una ejecucion, o a la vez, en el mismo comando (lista cerrada
    aceptada por el consultor el 2026-10-07): `cd`, asignaciones con valor literal, `export X=valor`
    literal y `set -e`/`-u`/`-o pipefail`. Sin ninguna redireccion."""
    if cmd.salidas or cmd.entradas or cmd.heredocs:
        return False
    if not all(_literal(p) for p in [*cmd.asignaciones.values(), *cmd.argv]):
        return False
    if not cmd.argv:
        return bool(cmd.asignaciones)
    textos = [p.texto for p in cmd.argv]
    if textos[0] == "cd":
        return len(textos) == 2 and textos[1] != "-"  # `cd` a secas va a HOME; `cd -`, ?
    if textos[0] == "export":
        return len(textos) > 1 and all(
            re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", t, re.S) for t in textos[1:]
        )
    if textos[0] == "set":
        return _set_admitido(textos[1:])
    return False


def _es_filtro(cmd: Comando) -> bool:
    """Lo UNICO que puede ir detras de una ejecucion en su tuberia: un filtro que lee de la
    entrada estandar y no escribe ningun fichero."""
    if cmd.salidas or cmd.entradas or cmd.heredocs or cmd.asignaciones or not cmd.argv:
        return False
    if not all(_literal(p) for p in cmd.argv):
        return False
    textos = [p.texto for p in cmd.argv]
    if textos[0] not in FILTROS_TRAS_LA_EJECUCION:
        return False
    if textos[0] == "sort" and any(
        t.split("=", 1)[0] == "--output"
        or _opcion_abreviada(t.split("=", 1)[0], ("--output", *SORT_OPCIONES_QUE_EJECUTAN))
        or t.split("=", 1)[0] in SORT_OPCIONES_QUE_EJECUTAN
        or re.fullmatch(r"-[a-zA-Z]*o.*", t)
        for t in textos[1:]
    ):
        return False  # `sort -o f`/`--output`/`--compress-program` escribe o ejecuta
    return not (textos[0] == "uniq" and any(not t.startswith("-") for t in textos[1:]))


def _visible(cmd: Comando) -> str:
    partes = [f"{k}=..." for k in cmd.asignaciones]
    partes += [re.sub(r"\x00[SV]([^\x00]*)\x00", r"$\1", p.texto) for p in cmd.argv]
    texto = " ".join(partes) or "una redireccion"
    return texto if len(texto) <= 80 else texto[:77] + "..."


def _hay_sustitucion_de_proceso(lex: Lexico) -> bool:
    """`<(...)` o `>(...)`: el tokenizador los ve como `<` o `>` seguidos de `(`."""
    p = lex.palabras
    return any(
        a.op and a.texto in {"<", ">"} and b.op and b.texto == "("
        for a, b in zip(p, p[1:], strict=False)
    )


def _niega(que: str, por: str, como: str = COMO_EJECUTAR) -> NoReturn:
    que = re.sub(r"\x00[SV]([^\x00]*)\x00", r"$\1", que)  # las marcas, como se escribieron
    raise BloqueoError(f"ejecutar `{que}`: {por}.\nRegla: {R_EJECUCION}.\n{como}")


def _exigir_sin_expansiones(ctx: Contexto, lex: Lexico, cmd: Comando, que: str) -> None:
    """Nada que el shell expanda ANTES de ejecutar: sustituciones y asignaciones no literales."""
    if ctx.en_sustitucion:
        _niega(que, "va dentro de una sustitucion `$(...)`, que corre antes que el resto")
    nivel = ctx.nivel if ctx.nivel is not None else lex
    if nivel.sustituciones or _hay_sustitucion_de_proceso(nivel):
        _niega(
            que,
            "el comando lleva una sustitucion (`$(...)`, acentos graves o `<(...)`), que corre "
            "antes que la ejecucion o a la vez",
        )
    for nombre, valor in cmd.asignaciones.items():
        if not _literal(valor):
            _niega(que, f"la asignacion `{nombre}=...` delante de la ejecucion no es literal")


def _exigir_lo_de_antes(ctx: Contexto, cmd: Comando, que: str) -> None:
    """Todo lo que va antes en el mismo comando, de la lista cerrada (`_es_preparacion`)."""
    secuencia = ctx.secuencia if ctx.secuencia else [cmd]
    i = ctx.posicion if ctx.secuencia else 0
    for otro in secuencia[:i]:
        if not _es_preparacion(otro):
            _niega(que, f"antes, en el mismo comando, va `{_visible(otro)}`")


def _exigir_lo_de_a_la_vez(ctx: Contexto, cmd: Comando, que: str) -> None:
    """Lo que corre a la vez: detras en su tuberia, solo filtros; con un `&`, todo lo demas de la
    lista cerrada."""
    secuencia = ctx.secuencia if ctx.secuencia else [cmd]
    i = ctx.posicion if ctx.secuencia else 0
    fin = i
    while fin + 1 < len(secuencia) and secuencia[fin + 1].tras_tuberia:
        fin += 1
        if not _es_filtro(secuencia[fin]):
            _niega(
                que,
                f"detras, en la misma tuberia, va `{_visible(secuencia[fin])}`: solo filtros que "
                "leen de la entrada estandar y no escriben ningun fichero",
            )
    if any(c.separador == "&" for c in secuencia):
        for otro in secuencia[fin + 1 :]:
            if not _es_preparacion(otro):
                _niega(
                    que,
                    f"el comando lanza algo en segundo plano (`&`), y `{_visible(otro)}` puede "
                    "correr a la vez",
                )


def _exigir_salida_ajena(
    ctx: Contexto, lex: Lexico, cmd: Comando, que: str, guiones: list[Palabra]
) -> None:
    """La ejecucion no redirige su salida a su propio guion (el shell lo vaciaria antes)."""
    rutas: set[str] = set()
    for palabra in guiones:
        rutas.update(_normcase(_absoluta(v, ctx.cwd)) for v in _valores(palabra, ctx, lex) or [])
    for _op, destino in cmd.salidas:
        valores = _valores(destino, ctx, lex)
        if valores is None:
            _niega(que, "redirige su salida a un fichero que se construye al ejecutarse")
        if any(_normcase(_absoluta(v, ctx.cwd)) in rutas for v in valores):
            _niega(que, "redirige su salida a su propio guion, que el shell vacia antes")


def _exigir_comando_verificable(
    ctx: Contexto, lex: Lexico, cmd: Comando, que: str, guiones: list[Palabra]
) -> None:
    """Que nada del mismo comando pueda cambiar lo que se ejecuta entre la inspeccion y la
    ejecucion: cuatro piezas, cada una con su nombre (y su mutacion en el anexo)."""
    _exigir_sin_expansiones(ctx, lex, cmd, que)
    _exigir_lo_de_antes(ctx, cmd, que)
    _exigir_lo_de_a_la_vez(ctx, cmd, que)
    _exigir_salida_ajena(ctx, lex, cmd, que, guiones)


def _exigir_guion_legible(
    ctx: Contexto, lex: Lexico, que: str, palabra: Palabra, lenguaje: str
) -> bool:
    """El guion existe, se lee y se analiza; o es el de `main` (codigo revisado: devuelve True)."""
    valores = _valores(palabra, ctx, lex)
    if valores is None or len(valores) != 1:
        _niega(que, "el guion se construye al ejecutarse", COMO_REESCRIBIR)
    nombre = valores[0]
    ruta = _absoluta(nombre, ctx.cwd)
    motivo = ctx.politica.motivo_fichero(ruta)
    if motivo:
        raise BloqueoError(f"ejecutar {nombre}.\nRegla: {motivo}.")
    if os.path.isdir(ruta):
        _niega(que, f"{nombre} es un directorio: la guardia no sabe que ficheros ejecutara")
    if not os.path.isfile(ruta):
        _niega(que, f"{nombre} no existe al inspeccionar el comando: no se puede leer")
    rel = ctx.politica.relativa(ruta)
    if rel is not None and _igual_que_en_main(ctx.politica.raiz, ruta, rel):
        return True
    if rel is None and _test_de_un_clon(ruta, ctx.politica.raiz, con_el_arbol=False):
        return True  # el test de `main` en un clon de comparar-con-main (guardia-g1, K2)
    if lenguaje == "make":
        _niega(
            que,
            f"{nombre} no es el de `main`: sus recetas son codigo de la rama sin revisar",
            "Como reescribirlo: no se reescribe; lo lanza Aleks en su terminal con «!».",
        )
    if lenguaje == "powershell":
        _niega(que, f"{nombre} es un guion de PowerShell, que la guardia no analiza")
    if lenguaje == "desconocido":
        _niega(que, f"la guardia no sabe con que se ejecuta {nombre} (ni extension ni `#!`)")
    try:
        texto = Path(ruta).read_text(encoding="utf-8", errors="replace")
    except OSError:
        _niega(que, f"{nombre} no se puede leer")
    _analizar_codigo_de(texto, lenguaje, ctx, ruta)
    return False


def _analizar_codigo_de(texto: str, lenguaje: str, ctx: Contexto, guion: str | None = None) -> None:
    """`guion`: la ruta del fichero que se ejecuta (B: su carpeta es la primera de `sys.path`)."""
    if lenguaje == "shell":
        sub = _sub(ctx)
        sub.en_codigo = True
        analizar_bash(texto, sub)
    elif lenguaje == "powershell":
        analizar_powershell(texto, _sub(ctx, powershell=True))
    else:
        analizar_codigo(texto, ctx, lenguaje == "python", guion)


def exigir_ejecucion_verificable(
    ctx: Contexto,
    lex: Lexico,
    cmd: Comando,
    que: str,
    *,
    guiones: Sequence[tuple[Palabra, str]] = (),
    codigo: tuple[str, str] | None = None,
    indecidible: str | None = None,
) -> bool:
    """LA condicion de toda ejecucion -un guion, codigo en linea, un heredoc, `make`, `pytest`,
    `botsito`, lo que lanza `find -exec` o un alias de git-: pasa solo si es SEGURO que lo que se
    ejecuta es lo que la guardia lee ahora. Niega por defecto, en este orden: en PowerShell, toda
    ejecucion (su lista cerrada esta vacia); lo que la via no sabe decidir (`indecidible`); el
    comando, si algo de lo que va antes o a la vez no esta en la lista cerrada; cada guion que no
    exista, no se pueda leer o -si no es el de `main`- no se pueda analizar; y el codigo, que se
    analiza. Devuelve si todos los guiones son el de `main` (codigo revisado)."""
    if ctx.powershell:
        raise BloqueoError(
            f"`{que}` en PowerShell: no se admite ninguna ejecucion (su lista cerrada esta "
            f"vacia).\nRegla: {R_EJECUCION}.\nComo reescribirlo: la herramienta Bash."
        )
    if indecidible:
        _niega(que, indecidible)
    _exigir_comando_verificable(ctx, lex, cmd, que, [p for p, _ in guiones])
    revisado = True
    for palabra, lenguaje in guiones:
        revisado = _exigir_guion_legible(ctx, lex, que, palabra, lenguaje) and revisado
    if codigo is not None:
        texto, lenguaje = codigo
        if re.search(r"\x00[SV]", texto):
            _niega(que, "el codigo se construye al ejecutarse", COMO_REESCRIBIR)
        _analizar_codigo_de(texto, lenguaje, ctx)
    return revisado


def _igual_que_en_main(raiz: Path, ruta: str, rel: str) -> bool:
    """Un guion es codigo revisado solo si es EXACTAMENTE el de `main` (decision del consultor del
    2026-10-01): mismo blob. Uno nuevo o cambiado en la rama en curso se lee entero."""
    del rel  # en minusculas; git necesita la ruta con su grafia
    relativa = os.path.relpath(ruta, raiz).replace("\\", "/")

    def git(*args: str) -> str | None:
        try:
            r = subprocess.run(
                ["git", "-c", "core.quotepath=false", *args],
                cwd=raiz,
                capture_output=True,
                encoding="utf-8",
                timeout=10,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        return r.stdout.strip() if r.returncode == 0 else None

    en_main = git("rev-parse", "--verify", "-q", f"main:{relativa}") or git(
        "rev-parse", "--verify", "-q", f"origin/main:{relativa}"
    )
    return en_main is not None and git("hash-object", "--", relativa) == en_main


def _git_en(raiz: Path, *args: str) -> str | None:
    try:
        r = subprocess.run(
            ["git", "-c", "core.quotepath=false", *args],
            cwd=raiz,
            capture_output=True,
            encoding="utf-8",
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def _test_de_un_clon(ruta: str, raiz: Path, con_el_arbol: bool) -> bool:
    """Si un fichero de FUERA de la raiz es un test del repo: el de un clon de comparar-con-main
    (`git worktree add --detach`, en `C:/cm/` en el portatil de Aleks).

    Por que (`trabajo/guardia-g1`, K2 y K3; respuesta del consultor a la PARADA, punto 3): la
    exencion de `tests/` y `_igual_que_en_main` miran la ruta relativa a la raiz, y fuera de ella el
    test se leia como codigo sin revisar (ENTRADA-JULIO.md §8, ACTIVAR-SESION-05.md §0.f,
    CUARENTENA-POR-CONDICION-2.md §2.e). Niega por defecto: cuenta solo si (1) esta en un `git
    worktree` de ESTE repositorio (su `.git` apunta a `<git comun>/worktrees/`), (2) su ruta en ese
    worktree empieza por `tests/` y (3) sus bytes son el blob de esa ruta en `main` o, con
    `con_el_arbol` (la exencion de `pytest`), el fichero de esa ruta en el arbol de trabajo del repo
    real, que dentro del repo ya esta exento (el test de la rama copiado al clon). Lo que no se
    pueda comprobar, False. Riesgo declarado (GUARDIA-G1.md §1.b): como dentro del repo, no se lee
    el `conftest.py` ni el `src/` que carga el clon."""
    fichero = Path(ruta)
    if not fichero.is_file():
        return False
    comun = _git_en(raiz, "rev-parse", "--git-common-dir")
    if not comun:
        return False
    esperado = _normcase(_canonica(os.path.join(str(raiz), comun, "worktrees")))
    for padre in fichero.parents:
        marca = padre / ".git"
        if marca.is_dir():
            return False  # otro repositorio, no un worktree de este
        if not marca.is_file():
            continue
        try:
            m = re.match(r"gitdir:\s*(.+)", marca.read_text(encoding="utf-8").strip())
        except OSError:
            return False
        if not m:
            return False
        gitdir = _normcase(_canonica(os.path.join(str(padre), m.group(1).strip())))
        if not gitdir.startswith(esperado + "/"):
            return False
        rel = fichero.relative_to(padre).as_posix()
        if not rel.startswith("tests/"):
            return False
        blob = _git_en(raiz, "hash-object", "--", str(fichero))
        if not blob:
            return False
        en_main = _git_en(raiz, "rev-parse", "--verify", "-q", f"main:{rel}") or _git_en(
            raiz, "rev-parse", "--verify", "-q", f"origin/main:{rel}"
        )
        if blob == en_main:
            return True
        del_arbol = raiz.joinpath(*rel.split("/"))
        return (
            con_el_arbol
            and del_arbol.is_file()
            and _git_en(raiz, "hash-object", "--", str(del_arbol)) == blob
        )
    return False


SENSIBLES = (
    "corpus",
    "data/",
    "data\\",
    "xlsx",
    "holdout",
    "transcripciones",
    "cruda",
    "knowledge/cases",
    "knowledge/feedback",
    "material adicional",
    "backtest",
)


# ------------------------------------------------- C: las rutas compuestas (`trabajo/guardia-g1`)
# Por que (GUION-MISMO-COMANDO.md §1.5, hallazgo 5 del consultor; respuesta a la PARADA de la fase 0
# de `trabajo/guardia-g1`, punto 10): `analizar_codigo` solo miraba literales ENTEROS, y una ruta
# protegida montada a trozos (`joinpath`, `os.path.join`, `/`, `+`, f-cadenas) pasaba. Ahora cada
# composicion se CALCULA si sus partes son literales (o nombres asignados una sola vez a algo que se
# calcula, o `__file__`) y se mira como un literal mas; la que no se puede calcular se niega si lo
# que se sabe de ella nombra un fragmento sensible (`SENSIBLES`): la variante ESTRECHA de la fase 0.
_DESCONOCIDO = "\x00"
_CONSTRUCTORES_DE_RUTA = frozenset(
    {"Path", "PurePath", "PosixPath", "WindowsPath", "PurePosixPath"}
)
_UNIONES = frozenset({"os.path.join", "path.join", "posixpath.join", "ntpath.join"})


def _asignaciones_unicas(arbol: ast.AST) -> dict[str, ast.expr | None]:
    """Nombre -> valor de los nombres asignados UNA sola vez (tambien desempaquetando una tupla
    literal); None si se asignan mas de una vez o de otra forma (un `for`, un `with`, un
    parametro)."""
    salida: dict[str, ast.expr | None] = {}

    def poner(nombre: str, valor: ast.expr | None) -> None:
        salida[nombre] = None if nombre in salida else valor

    for n in ast.walk(arbol):
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    poner(t.id, n.value)
                elif isinstance(t, (ast.Tuple, ast.List)):
                    valores = n.value.elts if isinstance(n.value, (ast.Tuple, ast.List)) else None
                    for i, e in enumerate(t.elts):
                        if isinstance(e, ast.Name):
                            ok = valores is not None and len(valores) == len(t.elts)
                            poner(e.id, valores[i] if ok and valores is not None else None)
        elif isinstance(n, (ast.AnnAssign, ast.AugAssign)) and isinstance(n.target, ast.Name):
            poner(n.target.id, n.value if isinstance(n, ast.AnnAssign) else None)
        elif isinstance(n, (ast.For, ast.comprehension)) and isinstance(n.target, ast.Name):
            poner(n.target.id, None)
        elif isinstance(n, ast.arg):
            poner(n.arg, None)
    return salida


def _unir(base: str, parte: str) -> str:
    if not base or os.path.isabs(parte) or re.match(r"^[A-Za-z]:[\\/]", parte):
        return parte
    return base.rstrip("/\\") + "/" + parte


def _calcular(
    nodo: ast.AST | None,
    asignaciones: dict[str, ast.expr | None],
    guion: str | None,
    profundidad: int = 0,
) -> str:
    """El valor de una expresion que compone una ruta, con `_DESCONOCIDO` en lo que no se sabe."""
    if nodo is None or profundidad > 20:
        return _DESCONOCIDO

    def sub(x: ast.AST | None) -> str:
        return _calcular(x, asignaciones, guion, profundidad + 1)

    if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
        return nodo.value
    if isinstance(nodo, ast.Name):
        if nodo.id == "__file__" and guion:
            return guion
        asignado = asignaciones.get(nodo.id)
        return sub(asignado) if asignado is not None else _DESCONOCIDO
    if isinstance(nodo, ast.JoinedStr):
        partes = []
        for v in nodo.values:
            if isinstance(v, ast.FormattedValue):
                partes.append(_DESCONOCIDO if v.format_spec or v.conversion != -1 else sub(v.value))
            else:
                partes.append(sub(v))
        return "".join(partes)
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Add):
        return sub(nodo.left) + sub(nodo.right)
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Div):
        return _unir(sub(nodo.left), sub(nodo.right))
    if isinstance(nodo, ast.Attribute) and nodo.attr == "parent":
        base = sub(nodo.value)
        return _DESCONOCIDO if _DESCONOCIDO in base else os.path.dirname(base.rstrip("/\\"))
    if (
        isinstance(nodo, ast.Subscript)
        and isinstance(nodo.value, ast.Attribute)
        and nodo.value.attr == "parents"
        and isinstance(nodo.slice, ast.Constant)
        and isinstance(nodo.slice.value, int)
    ):
        base = sub(nodo.value.value)
        if _DESCONOCIDO in base:
            return _DESCONOCIDO
        for _ in range(nodo.slice.value + 1):
            base = os.path.dirname(base.rstrip("/\\"))
        return base
    if isinstance(nodo, ast.Call):
        nombre = _nombre_punteado(nodo.func) or ""
        corto = nombre.rsplit(".", 1)[-1]
        if corto in _CONSTRUCTORES_DE_RUTA or nombre in _UNIONES:
            if nodo.keywords or any(isinstance(a, ast.Starred) for a in nodo.args):
                return _DESCONOCIDO
            valor = ""
            for a in nodo.args:
                valor = _unir(valor, sub(a))
            return valor or "."
        if isinstance(nodo.func, ast.Attribute) and nodo.func.attr == "joinpath":
            if nodo.keywords or any(isinstance(a, ast.Starred) for a in nodo.args):
                return _DESCONOCIDO
            valor = sub(nodo.func.value)
            for a in nodo.args:
                valor = _unir(valor, sub(a))
            return valor
        sin_cambio = {"str", "os.fspath", "os.path.abspath", "os.path.realpath", "os.path.normpath"}
        if nombre in sin_cambio and len(nodo.args) == 1 and not nodo.keywords:
            return sub(nodo.args[0])
        if (
            isinstance(nodo.func, ast.Attribute)
            and nodo.func.attr in {"resolve", "absolute", "as_posix", "expanduser"}
            and not nodo.args
        ):
            return sub(nodo.func.value)
        if nombre == "os.path.dirname" and len(nodo.args) == 1:
            base = sub(nodo.args[0])
            return _DESCONOCIDO if _DESCONOCIDO in base else os.path.dirname(base.rstrip("/\\"))
    return _DESCONOCIDO


def _es_composicion(nodo: ast.AST) -> bool:
    """`joinpath`, `os.path.join`, un constructor de `Path` con partes, `/` con un texto; y `+` o
    una f-cadena con partes si alguno de sus textos lleva un separador de ruta (`/` o `\\`): sin
    el, es un mensaje, no una ruta (`"no se lee: " + x`)."""

    def textos(x: ast.AST) -> list[str]:
        return [
            c.value for c in ast.walk(x) if isinstance(c, ast.Constant) and isinstance(c.value, str)
        ]

    if isinstance(nodo, ast.Call):
        nombre = _nombre_punteado(nodo.func) or ""
        if isinstance(nodo.func, ast.Attribute) and nodo.func.attr == "joinpath":
            return True
        if nombre in _UNIONES:
            return True
        return nombre.rsplit(".", 1)[-1] in _CONSTRUCTORES_DE_RUTA and len(nodo.args) > 1
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Div):
        return bool(textos(nodo.left) or textos(nodo.right))
    con_separador = any("/" in t or "\\" in t for t in textos(nodo))
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Add):
        return con_separador and not _empieza_por_un_programa(nodo)
    return (
        isinstance(nodo, ast.JoinedStr)
        and any(isinstance(v, ast.FormattedValue) for v in nodo.values)
        and con_separador
        and not _empieza_por_un_programa(nodo)
    )


def _empieza_por_un_programa(nodo: ast.AST) -> bool:
    """Si la cadena empieza por el nombre de un programa y un espacio (`f"cat {a}/{b}/1"`): su
    primer tramo no es una ruta, es una ORDEN, y no es una composicion de C (PARADA 2 de
    `trabajo/guardia-g1`, punto 2). Si llega a ejecutarse (`subprocess`, `os.system`) la analiza B
    como un comando de Bash; C no la saca de ese analisis."""
    primero = nodo
    while isinstance(primero, ast.BinOp) and isinstance(primero.op, ast.Add):
        primero = primero.left
    if isinstance(primero, ast.JoinedStr):
        primero = primero.values[0] if primero.values else primero
    if not (isinstance(primero, ast.Constant) and isinstance(primero.value, str)):
        return False
    m = re.match(r"\s*([A-Za-z0-9_.+-]+)\s", primero.value)
    if not m:
        return False
    prog = _nombre_de_programa(m.group(1))
    return (
        prog in NO_EJECUTAN
        or prog in LECTOR_DE_METADATOS
        or prog in INTERPRETES
        or prog in SHELLS
        or prog in EJECUTORES
    )


def _compone_ruta_sensible(arbol: ast.AST, ctx: Contexto, recorre: bool, guion: str | None) -> None:
    """C: cada composicion de una ruta, calculada y mirada como un literal; la que no se puede
    calcular, negada si lo que se sabe de ella nombra un fragmento sensible (`SENSIBLES`)."""
    asignaciones = _asignaciones_unicas(arbol)
    padres = {id(h): p for p in ast.walk(arbol) for h in ast.iter_child_nodes(p)}
    for nodo in ast.walk(arbol):
        if not _es_composicion(nodo) or _es_composicion(padres.get(id(nodo), ast.Pass())):
            continue  # la composicion de fuera ya incluye esta
        valor = _calcular(nodo, asignaciones, guion)
        if _DESCONOCIDO not in valor:
            _exigir_ruta_del_codigo(valor, ctx, recorre, "compone")
            continue
        sabido = valor.replace(_DESCONOCIDO, "*").lower()
        fragmento = next((s for s in SENSIBLES if s in sabido), None)
        motivo = _tramos_protegidos(valor, ctx) if fragmento else None
        if motivo:
            raise BloqueoError(
                f"el codigo compone una ruta que no se puede calcular al inspeccionar (`{sabido}`) "
                f"y que nombra `{fragmento}`: comparada por tramos con lo protegido, puede "
                f"llegar a material protegido.\nRegla: {motivo}.\nPor que se mira (C): respuesta "
                "del consultor a las PARADAS de `trabajo/guardia-g1` (fase 0, punto 10; PARADA 2, "
                "punto 2; GUION-MISMO-COMANDO.md §1.5, hallazgo 5).\nComo reescribirlo: la ruta "
                "LITERAL entera, o partes literales (o nombres asignados una vez a un literal), o "
                "la CLI del proyecto."
            )


# PARADA 2 de `trabajo/guardia-g1`, punto 2 (respuesta del consultor del 2026-11-04): lo que se
# sabe de una ruta que no se calcula se compara POR TRAMOS DE RUTA desde su inicio conocido, no por
# un fragmento de texto: `corpus` dentro de `knowledge/corpus/`, `data/` en `data/fotogramas/` o
# `knowledge/cases` en `knowledge/cases/kit/config.yaml` negaban rutas legibles (GUARDIA-G1.md §5.5,
# 5 falsos positivos de `scripts/`). El fragmento sigue haciendo falta para mirar (no se niega mas
# que en la fase 2); lo que decide es si los tramos llegan a algo protegido.
_SONDA_DE_ZONA = "x.png"  # una imagen: protegida en el material, el holdout, las hojas y las crudas


def _zonas_estrictas(politica: Politica) -> list[str]:
    """Las zonas donde TODO lo de dentro se protege (las demas, `knowledge/cases`, `data/visor` y
    `knowledge/feedback`, protegen por el nombre o el contenido de cada fichero)."""
    por_nombre = {"knowledge/cases", "knowledge/feedback", "data/visor"}
    return [z for z in politica._zonas() if z not in por_nombre]


def _motivo_del_candidato(candidato: str, ctx: Contexto) -> str | None:
    """Por que una ruta a la que pueden llegar los tramos conocidos esta protegida, o None."""
    motivo = ctx.politica.motivo_fichero(candidato)
    if motivo:
        return motivo
    if os.path.isdir(candidato):
        return ctx.politica.motivo_ruta(candidato, recursivo=True)
    rel = ctx.politica.relativa(candidato)
    if rel is None or os.path.exists(candidato):
        return None
    for zona in _zonas_estrictas(ctx.politica):  # una carpeta de una zona que aqui no existe
        if rel == zona or rel.startswith(zona + "/") or zona.startswith(rel + "/"):
            return ctx.politica.motivo_fichero(os.path.join(candidato, _SONDA_DE_ZONA)) or (
                ctx.politica.motivo_fichero(str(ctx.politica.raiz / zona / _SONDA_DE_ZONA))
            )
    return None


def _tramos_protegidos(valor: str, ctx: Contexto) -> str | None:
    """Los tramos conocidos de una ruta que no se calcula, comparados con lo protegido: (1) el
    prefijo conocido, como una carpeta que se recorre; (2) la cola conocida, empezando en
    cualquier tramo de una zona protegida; (3) un tramo con una parte desconocida
    (`*.cruda-no-leer.jsonl`), con un nombre de relleno. Devuelve el primer motivo, o None si
    ningun tramo llega a nada protegido."""
    tramos = valor.replace("\\", "/").split("/")
    con = [i for i, t in enumerate(tramos) if _DESCONOCIDO in t]
    primero, ultimo = con[0], con[-1]
    raiz = str(ctx.politica.raiz)
    relleno = [t.replace(_DESCONOCIDO, "x") if _DESCONOCIDO in t else t for t in tramos]
    candidatos: list[str] = []
    if primero > 0:  # (1) el prefijo conocido
        prefijo = "/".join(tramos[:primero]) or "/"
        candidatos.append(_absoluta(prefijo, ctx.cwd))
        candidatos.append(_absoluta("/".join(relleno), ctx.cwd))  # (3) con el relleno
    cola = [t for t in tramos[ultimo + 1 :] if t]
    parcial = relleno[ultimo] if tramos[ultimo] != _DESCONOCIDO else ""
    if parcial:  # (3) un nombre con una parte desconocida, en cualquier sitio
        candidatos.append(os.path.join(raiz, "x", parcial, *cola))
        candidatos.append(os.path.join(raiz, "x", parcial))
    if cola:  # (2) la cola, empezando en cada tramo de cada zona protegida
        bajo = [t.lower() for t in cola]
        for zona in ctx.politica._zonas():
            partes = zona.split("/")
            for j in range(len(partes)):
                m = min(len(bajo), len(partes) - j)
                if bajo[:m] == partes[j : j + m]:
                    candidatos.append(os.path.join(raiz, *partes[:j], *cola))
    for candidato in candidatos:
        motivo = _motivo_del_candidato(_absoluta(candidato, ctx.cwd), ctx)
        if motivo:
            return motivo
    return None


def _exigir_ruta_del_codigo(texto: str, ctx: Contexto, recorre: bool, como: str) -> None:
    """Un literal -o una composicion calculada, o la ruta de una URL `file:`- que el codigo nombra:
    el fichero protegido se niega, y la carpeta, si contiene algo protegido (entera si el codigo
    recorre directorios)."""
    if not texto.strip() or len(texto) > 400 or "\n" in texto:
        return
    if texto.lower().startswith("file:"):
        texto = _ruta_de_url(texto)
    ruta = _absoluta(texto, ctx.cwd)
    motivo = ctx.politica.motivo_fichero(ruta)
    if motivo:
        raise BloqueoError(f"el codigo {como} {texto}.\nRegla: {motivo}.")
    if os.path.isdir(ruta):
        motivo = ctx.politica.motivo_ruta(ruta, recursivo=recorre)
        if motivo:
            raise BloqueoError(
                f"el codigo {como} la carpeta {texto}, que contiene material protegido, y no se "
                f"puede decidir que abrira dentro.\nRegla: {motivo}.\nComo reescribirlo: rutas "
                "LITERALES de ficheros que se puedan leer, o la CLI del proyecto."
            )


def _ruta_de_url(url: str) -> str:
    """La ruta que nombra una URL `file:` (`file:///C:/x`, `file://localhost/x`, `file:x`)."""
    partes = urllib.parse.urlparse(url)
    ruta = urllib.parse.unquote(partes.path or "")
    if partes.netloc and partes.netloc.lower() not in {"", "localhost"}:
        ruta = "//" + partes.netloc + ruta  # un recurso de otra maquina: `_absoluta` lo niega
    if re.match(r"^/[A-Za-z]:[\\/]", ruta):
        ruta = ruta[1:]
    return ruta


# -------------------------------------------- B: lo que el guion importa o ejecuta (`guardia-g1`)
# Por que (GUION-MISMO-COMANDO.md §0.c; respuesta del consultor a la PARADA de la fase 0 de
# `trabajo/guardia-g1`, punto 9): la guardia leia el guion pero no lo que este cargaba -un modulo
# local, `runpy`, `exec(open(...))`, `subprocess` con otro guion-. Solo Python, hasta 3 niveles: lo
# que se resuelve en la carpeta del guion, en una ruta literal de `sys.path` o en el repo se lee y
# se analiza como el guion; la biblioteca estandar, `botsito` y los paquetes del entorno, como
# hasta ahora; lo que no se puede resolver, se niega, y el mensaje nombra el modulo o la llamada.
# Cargar un fichero por su ruta (`importlib.util.spec_from_file_location`, `SourceFileLoader`) lo
# decidio la PARADA 2 de la rama, punto 1: `_exigir_carga_por_ruta`, como `runpy.run_path`.
PROFUNDIDAD_DE_CARGA = 3
R_CARGA = (
    "respuesta del consultor a la PARADA de la fase 0 de `trabajo/guardia-g1`, punto 9: lo que el "
    "guion importa o ejecuta se resuelve y se lee, hasta 3 niveles; lo que no se puede resolver se "
    "niega (GUION-MISMO-COMANDO.md §0.c)"
)
# Los nombres van CALIFICADOS por los imports del propio codigo (`_calificar`): `sp.run` con
# `import subprocess as sp` es `subprocess.run`, y una funcion propia llamada `run` no lo es.
_IMPORTADORES = frozenset({"importlib.import_module", "__import__", "builtins.__import__"})
_RUNPY_MODULO = frozenset({"runpy.run_module"})
_RUNPY_RUTA = frozenset({"runpy.run_path"})
_EJECUTA_TEXTO = frozenset({"exec", "eval", "compile", "builtins.exec", "builtins.eval"})
_LANZADORES = frozenset({
    "subprocess.run", "subprocess.call", "subprocess.check_call", "subprocess.check_output",
    "subprocess.Popen", "subprocess.getoutput", "subprocess.getstatusoutput", "os.system",
    "os.popen", "asyncio.create_subprocess_exec", "asyncio.create_subprocess_shell",
})  # fmt: skip
_LANZADORES_OS = re.compile(r"^os\.(?:exec[lv]p?e?|spawn[lv]p?e?|posix_spawnp?)$")
_SIN_SHELL = frozenset({
    "subprocess.getoutput", "subprocess.getstatusoutput", "os.system", "os.popen",
    "asyncio.create_subprocess_shell",
})  # fmt: skip


def _alias_de_imports(arbol: ast.AST) -> dict[str, str]:
    """Nombre local -> nombre calificado, por los `import` del codigo."""
    salida: dict[str, str] = {}
    for n in ast.walk(arbol):
        if isinstance(n, ast.Import):
            for a in n.names:
                salida[a.asname or a.name.split(".")[0]] = (
                    a.name if a.asname else a.name.split(".")[0]
                )
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            for a in n.names:
                salida[a.asname or a.name] = f"{n.module}.{a.name}"
    return salida


def _calificar(nombre: str, alias: dict[str, str]) -> str:
    cabeza, _, resto = nombre.partition(".")
    if cabeza in alias:
        return alias[cabeza] + ("." + resto if resto else "")
    return nombre


def _niega_carga(que: str, por: str) -> NoReturn:
    raise BloqueoError(
        f"el codigo carga o ejecuta {que}: {por}.\nRegla: {R_CARGA}.\nComo reescribirlo: el modulo "
        "o el guion por una ruta o un nombre LITERAL que exista al inspeccionar, o sin cargarlo."
    )


def _instalado(nombre: str, raiz: Path) -> bool:
    """Si un modulo de primer nivel es de la biblioteca estandar, `botsito` o un paquete del entorno
    del proyecto (`.venv`, el del repo o el de la guardia)."""
    if nombre in sys.stdlib_module_names or nombre in sys.builtin_module_names:
        return True
    if nombre == "botsito":
        return True
    for base in {raiz, RAIZ}:
        for sitio in [
            *globmod.glob(str(base / ".venv" / "lib" / "python*" / "site-packages")),
            str(base / ".venv" / "Lib" / "site-packages"),
        ]:
            s = Path(sitio)
            if (s / nombre).is_dir() or (s / f"{nombre}.py").is_file():
                return True
            if any(globmod.glob(str(s / f"{nombre}.*.so"))) or any(
                globmod.glob(str(s / f"{nombre}.*.pyd"))
            ):
                return True
    return False


def _rutas_de_busqueda(
    arbol: ast.AST, ctx: Contexto, guion: str | None, asignaciones: dict[str, ast.expr | None]
) -> list[str]:
    """Donde busca Python un import local: la carpeta del guion (con `-c`, el directorio de
    trabajo) y lo que el guion anade a `sys.path` con un valor que se calcula; con uno que no, se
    niega."""
    rutas = [os.path.dirname(guion) if guion else ctx.cwd]
    for n in ast.walk(arbol):
        nombre = _nombre_punteado(n.func) if isinstance(n, ast.Call) else None
        if nombre in {"sys.path.insert", "sys.path.append"} and isinstance(n, ast.Call):
            valor = _calcular(n.args[-1] if n.args else None, asignaciones, guion)
            if _DESCONOCIDO in valor:
                _niega_carga(
                    "`" + nombre + "(...)`", "cambia `sys.path` con un valor que no se calcula"
                )
            rutas.append(_absoluta(valor, ctx.cwd))
        elif nombre in {"sys.path.extend", "site.addsitedir"}:
            _niega_carga(f"`{nombre}(...)`", "cambia `sys.path` de una forma que no se resuelve")
        elif isinstance(n, (ast.Assign, ast.AugAssign)):
            objetivos = n.targets if isinstance(n, ast.Assign) else [n.target]
            if any(
                _nombre_punteado(t.value if isinstance(t, ast.Subscript) else t) == "sys.path"
                for t in objetivos
            ):
                _niega_carga(
                    "`sys.path = ...`", "cambia `sys.path` de una forma que no se resuelve"
                )
    return rutas


def _ficheros_del_modulo(nombre: str, rutas: list[str]) -> list[str] | None:
    """Los ficheros que carga `import <nombre>` si es LOCAL (en una de `rutas`), o None si no."""
    partes = nombre.split(".")
    for base in rutas:
        cabeza = os.path.join(base, partes[0])
        if not (os.path.isfile(cabeza + ".py") or os.path.isdir(cabeza)):
            continue
        ficheros: list[str] = []
        actual = base
        for p in partes:
            actual = os.path.join(actual, p)
            if os.path.isfile(actual + ".py"):
                ficheros.append(actual + ".py")
                break
            if not os.path.isdir(actual):
                break
            init = os.path.join(actual, "__init__.py")
            if os.path.isfile(init):
                ficheros.append(init)
        return ficheros
    return None


def _lanzado_como_bash(
    llamada: ast.Call, nombre: str, asignaciones: dict[str, ast.expr | None], guion: str | None
) -> str | None:
    """La orden de `subprocess`/`os.system`/`os.exec*` como un comando de Bash: sus partes
    literales entre comillas y las que no se calculan como `$__GUARDIA_DINAMICO__` (la guardia
    las trata como algo que se construye al ejecutarse); None si el PROGRAMA no se calcula."""
    if not llamada.args:
        return None
    primero = llamada.args[0]
    con_shell = any(
        k.arg == "shell" and not (isinstance(k.value, ast.Constant) and k.value.value is False)
        for k in llamada.keywords
    )
    dinamico = '"$__GUARDIA_DINAMICO__"'

    def parte(x: ast.AST) -> str:
        valor = _calcular(x, asignaciones, guion)
        return dinamico if _DESCONOCIDO in valor else _comillas(valor)

    if _LANZADORES_OS.match(nombre):
        piezas = (
            llamada.args[1:] if nombre.rsplit(".", 1)[-1].startswith("exec") else llamada.args[2:]
        )
        if piezas and isinstance(piezas[0], (ast.List, ast.Tuple)):
            piezas = list(piezas[0].elts)
        programa = _calcular(llamada.args[0 if "exec" in nombre else 1], asignaciones, guion)
        if _DESCONOCIDO in programa:
            return None
        return " ".join([_comillas(programa), *(parte(p) for p in piezas[1:])])
    if isinstance(primero, (ast.List, ast.Tuple)):
        if not primero.elts or isinstance(primero.elts[0], ast.Starred):
            return None
        programa = _calcular(primero.elts[0], asignaciones, guion)
        if _DESCONOCIDO in programa:
            return None
        resto = [dinamico if isinstance(e, ast.Starred) else parte(e) for e in primero.elts[1:]]
        orden = " ".join([_comillas(programa), *resto])
    else:
        texto = _calcular(primero, asignaciones, guion)
        if _DESCONOCIDO in texto:
            return None
        orden = texto if (con_shell or nombre in _SIN_SHELL) else _comillas(texto)
    directorio = next((k.value for k in llamada.keywords if k.arg == "cwd"), None)
    if directorio is not None:
        donde = _calcular(directorio, asignaciones, guion)
        prefijo = dinamico if _DESCONOCIDO in donde else _comillas(donde)
        orden = f"cd {prefijo} && {orden}"
    return orden


def _comillas(texto: str) -> str:
    return "'" + texto.replace("'", "'\\''") + "'"


def _exigir_lo_que_carga(
    arbol: ast.AST, ctx: Contexto, guion: str | None, vistos: frozenset[str]
) -> None:
    """B: lo que el codigo Python importa o ejecuta, resuelto y leido, o negado (`R_CARGA`)."""
    asignaciones = _asignaciones_unicas(arbol)
    alias = _alias_de_imports(arbol)
    rutas = _rutas_de_busqueda(arbol, ctx, guion, asignaciones)
    ficheros: list[tuple[str, str]] = []  # (fichero, por que se carga)

    def modulo(nombre: str, que: str, base: list[str]) -> None:
        locales = _ficheros_del_modulo(nombre, base)
        if locales is not None:
            ficheros.extend((f, que) for f in locales)
        elif not _instalado(nombre.split(".")[0], ctx.politica.raiz):
            _niega_carga(que, f"no se pudo resolver el modulo `{nombre}` (ni local ni del entorno)")

    for n in ast.walk(arbol):
        if isinstance(n, ast.Import):
            for importado in n.names:
                modulo(importado.name, f"`import {importado.name}`", rutas)
        elif isinstance(n, ast.ImportFrom):
            base = rutas if not n.level else [os.path.dirname(guion) if guion else ctx.cwd]
            nombre = n.module or ""
            if nombre:
                modulo(nombre, f"`from {'.' * n.level}{nombre} import ...`", base)
            for importado in n.names:  # `from paquete import submodulo`
                completo = f"{nombre}.{importado.name}" if nombre else importado.name
                submodulo = _ficheros_del_modulo(completo, base)
                if submodulo and submodulo[-1].endswith(importado.name + ".py"):
                    ficheros.append((submodulo[-1], f"`from {nombre} import {importado.name}`"))
        if not isinstance(n, ast.Call):
            continue
        nombre = _calificar(_nombre_punteado(n.func) or "", alias)
        primero = n.args[0] if n.args else None
        if nombre in _IMPORTADORES or nombre in _RUNPY_MODULO:
            valor = _calcular(primero, asignaciones, guion)
            if _DESCONOCIDO in valor:
                _niega_carga(f"`{nombre}(...)`", "el nombre del modulo no es literal")
            modulo(valor, f"`{nombre}({valor!r})`", rutas)
        elif nombre in _RUNPY_RUTA:
            valor = _calcular(primero, asignaciones, guion)
            if _DESCONOCIDO in valor:
                _niega_carga(f"`{nombre}(...)`", "la ruta del guion no se calcula")
            ficheros.append((_absoluta(valor, ctx.cwd), f"`{nombre}({valor!r})`"))
        elif nombre in _CARGA_POR_RUTA:
            _exigir_carga_por_ruta(n, nombre, asignaciones, ctx, guion, ficheros)
        elif nombre in _EJECUTA_TEXTO:
            _exigir_texto_que_se_ejecuta(n, nombre, asignaciones, ctx, guion, vistos, ficheros)
        elif nombre in _LANZADORES or _LANZADORES_OS.match(nombre):
            orden = _lanzado_como_bash(n, nombre, asignaciones, guion)
            if orden is None:
                _niega_carga(f"`{nombre}(...)`", "el programa que lanza no se calcula")
            sub = _sub(ctx)
            sub.en_codigo = True
            sub.cwd_de_python = any(k.arg == "cwd" for k in n.keywords)
            try:
                analizar_bash(orden, sub)
            except BloqueoError as exc:
                raise BloqueoError(
                    f"el codigo lanza `{orden[:120]}` (`{nombre}`), y la guardia lo niega como "
                    f"comando: {exc}"
                ) from exc
    for fichero, que in ficheros:
        _leer_lo_cargado(fichero, que, ctx, vistos)


# PARADA 2 de `trabajo/guardia-g1`, punto 1 (respuesta del consultor del 2026-11-04): cargar un
# fichero por su ruta es la misma carga que `runpy.run_path`: con una ruta que se calcula, el
# fichero se lee y se analiza; sin calcular, se niega. Con la excepcion cerrada de la regla de la CI
# (la propia guardia por su ruta, `_es_ruta_de_la_guardia`), ampliada a `solo_lectura.py`.
_CARGA_POR_RUTA = frozenset({
    "importlib.util.spec_from_file_location", "importlib.machinery.SourceFileLoader",
})  # fmt: skip


def _exigir_carga_por_ruta(
    llamada: ast.Call,
    nombre: str,
    asignaciones: dict[str, ast.expr | None],
    ctx: Contexto,
    guion: str | None,
    ficheros: list[tuple[str, str]],
) -> None:
    clave = "location" if nombre.endswith("spec_from_file_location") else "path"
    ruta_nodo = llamada.args[1] if len(llamada.args) > 1 else None
    ruta_nodo = ruta_nodo or next((k.value for k in llamada.keywords if k.arg == clave), None)
    if ruta_nodo is None:
        _niega_carga(f"`{nombre}(...)`", "no lleva la ruta del fichero que carga")
    if _es_ruta_de_la_guardia(ruta_nodo, dict(asignaciones)):
        return  # la excepcion cerrada: la guardia o `solo_lectura.py` por su ruta
    valor = _calcular(ruta_nodo, asignaciones, guion)
    if _DESCONOCIDO in valor:
        _niega_carga(f"`{nombre}(...)`", "la ruta del fichero que carga no se calcula")
    normal = valor.replace("\\", "/")
    if any(normal.endswith("/" + "/".join(r)) or normal == "/".join(r) for r in _RUTAS_DE_HOOK):
        return  # la misma excepcion, con la ruta calculada (`Path(__file__).parents[2] / ...`)
    ficheros.append((_absoluta(valor, ctx.cwd), f"`{nombre}(..., {valor!r})`"))


def _exigir_texto_que_se_ejecuta(
    llamada: ast.Call,
    nombre: str,
    asignaciones: dict[str, ast.expr | None],
    ctx: Contexto,
    guion: str | None,
    vistos: frozenset[str],
    ficheros: list[tuple[str, str]],
) -> None:
    """`exec`/`eval`/`compile`: un texto literal se analiza como codigo; `open(<ruta>).read()` o
    `Path(<ruta>).read_text()`, por su fichero; lo demas, se niega."""
    arg = llamada.args[0] if llamada.args else None
    texto = _calcular(arg, asignaciones, guion)
    if _DESCONOCIDO not in texto:
        if len(vistos) >= PROFUNDIDAD_DE_CARGA:
            _niega_carga(f"`{nombre}(...)`", f"mas de {PROFUNDIDAD_DE_CARGA} niveles de carga")
        analizar_codigo(texto, ctx, True, guion, vistos | {f"<{nombre}>"})
        return
    lectura = arg
    if isinstance(lectura, ast.Call) and isinstance(lectura.func, ast.Attribute):
        metodo, objeto = lectura.func.attr, lectura.func.value
        ruta: str | None = None
        if (
            metodo == "read"
            and isinstance(objeto, ast.Call)
            and _nombre_punteado(objeto.func) == "open"
        ):
            ruta = _calcular(objeto.args[0] if objeto.args else None, asignaciones, guion)
        elif metodo == "read_text":
            ruta = _calcular(objeto, asignaciones, guion)
        if ruta is not None and _DESCONOCIDO not in ruta:
            ficheros.append((_absoluta(ruta, ctx.cwd), f"`{nombre}(open({ruta!r}).read())`"))
            return
    _niega_carga(f"`{nombre}(...)`", "el codigo que ejecuta no es literal ni un fichero literal")


def _leer_lo_cargado(fichero: str, que: str, ctx: Contexto, vistos: frozenset[str]) -> None:
    """Un fichero que el codigo carga: protegido, se niega; el de `main`, revisado; otro, se lee y
    se analiza como un guion, con un nivel mas (hasta `PROFUNDIDAD_DE_CARGA`)."""
    ruta = _absoluta(fichero, ctx.cwd)
    clave = _normcase(ruta)
    if clave in vistos:
        return  # ya en la cadena: un import circular
    motivo = ctx.politica.motivo_fichero(ruta)
    if motivo:
        raise BloqueoError(f"el codigo carga {fichero} ({que}).\nRegla: {motivo}.")
    if not os.path.isfile(ruta):
        _niega_carga(que, f"{fichero} no existe al inspeccionar")
    rel = ctx.politica.relativa(ruta)
    if rel is not None and _igual_que_en_main(ctx.politica.raiz, ruta, rel):
        return
    if len(vistos) >= PROFUNDIDAD_DE_CARGA:
        _niega_carga(que, f"mas de {PROFUNDIDAD_DE_CARGA} niveles de carga")
    try:
        texto = Path(ruta).read_text(encoding="utf-8", errors="replace")
    except OSError:
        _niega_carga(que, f"{fichero} no se puede leer")
    analizar_codigo(texto, ctx, True, ruta, vistos | {clave})


def analizar_codigo(
    codigo: str,
    ctx: Contexto,
    es_python: bool,
    guion: str | None = None,
    vistos: frozenset[str] = frozenset(),
) -> None:
    """Codigo en linea (o un guion sin seguir). Cada literal de texto que sea una ruta se mira; y
    si el codigo recorre directorios o construye rutas con literales sensibles, no se decide.
    Desde `trabajo/guardia-g1`, en Python: las rutas compuestas (C, `_compone_ruta_sensible`) y lo
    que el codigo importa o ejecuta (B, `_exigir_lo_que_carga`). `guion` es la ruta del fichero (su
    carpeta es la primera de `sys.path`); sin ella, codigo en linea (el directorio de trabajo)."""
    exigir_sin_crudo(codigo, "el codigo que se ejecuta", es_python)
    _exigir_codigo_sin_ci(codigo, es_python)
    literales = _literales(codigo, es_python)
    recorre = CODIGO_QUE_RECORRE.search(codigo) is not None
    directorios = 0
    for lit in literales:
        # Un literal vacio o solo de espacios no es una ruta: `_absoluta` lo volvia el directorio
        # actual (falso positivo medido en `trabajo/guion-mismo-comando`, con un `" " * 7`).
        if not lit.strip() or len(lit) > 400 or "\n" in lit:
            continue
        if lit.lower().startswith("file:"):  # la ruta de una URL `file:` (C; GUARDIA-ALIAS b7)
            _exigir_ruta_del_codigo(lit, ctx, recorre, "nombra la URL de")
            continue
        ruta = _absoluta(lit, ctx.cwd)
        es_dir = os.path.isdir(ruta)
        directorios += es_dir
        motivo = ctx.politica.motivo_fichero(ruta)
        if motivo:
            raise BloqueoError(f"el codigo nombra {lit}.\nRegla: {motivo}.")
        if es_dir:
            # Un directorio que el codigo recorre se mira entero; uno que solo nombra, si esta
            # dentro de una zona con material protegido: lo que se abra bajo el no se sabe.
            motivo = ctx.politica.motivo_ruta(ruta, recursivo=recorre)
        if motivo:
            raise BloqueoError(
                f"el codigo nombra la carpeta {lit}, que contiene material protegido, y no se "
                f"puede decidir que abrira dentro.\nRegla: {motivo}.\nComo reescribirlo: rutas "
                "LITERALES de ficheros que se puedan leer, o la CLI del proyecto."
            )
    if recorre and not directorios and any(s in codigo.lower() for s in SENSIBLES):
        raise BloqueoError(
            "el codigo recorre directorios que construye al ejecutarse y nombra material "
            "sensible: no se puede decidir que ficheros abrira. Como reescribirlo: recorre una "
            "ruta LITERAL que no contenga material protegido, o usa la CLI del proyecto "
            "(`uv run botsito ...`), que es la puerta (casos_reservados, casos_ocultos)."
        )
    if not es_python:
        return
    try:
        arbol = ast.parse(codigo)
    except (SyntaxError, ValueError):
        return  # lo que no se parsea ya lo han mirado las reglas de texto de arriba
    _compone_ruta_sensible(arbol, ctx, recorre, guion)
    _exigir_lo_que_carga(arbol, ctx, guion, vistos)


def _literales(codigo: str, es_python: bool) -> list[str]:
    if es_python:
        try:
            arbol = ast.parse(codigo)
        except SyntaxError:
            pass
        else:
            return [
                n.value
                for n in ast.walk(arbol)
                if isinstance(n, ast.Constant) and isinstance(n.value, str)
            ]
    return [a or b for a, b in re.findall(r"'([^'\n]*)'|\"([^\"\n]*)\"", codigo)]


# ------------------------------------------- esperar a la CI (`trabajo/guardia-ci`, 2026-10-23)
# Por que: la sesion espero dos veces seguidas a la CI con un guion que la consultaba en bucle,
# contra la orden del encargo (`docs/validation/EA-CONEXION.md` §13, `esperar_run.py`; cierre de
# `trabajo/barrido-sesion-5`), y la regla escrita (`docs/runbooks/DECISIONES-DE-PROCESO.md`,
# entrada del 2026-10-21, punto 2) no la hacia cumplir nadie. UNA condicion, con su regla y su
# mensaje (docs/validation/GUARDIA-CI.md §0.f y las dos respuestas del consultor del 2026-10-23):
# - en Bash se niega un texto que tenga a la vez una CONSULTA de CI y una ESPERA, mirado ENTERO -el
#   nivel, sus `$(...)` y cada argumento con espacios, que se lee como Bash (`watch 'gh ...'`,
#   `alias c='gh ...'`)-; `gh run watch` y `gh pr checks --watch`, siempre; y lo que no se puede
#   decidir (un programa, o un argumento de `gh`/`curl`, que se construye al ejecutarse) junto a una
#   espera o a una consulta;
# - en codigo -un guion, `python -c`, `bash -c`, un heredoc a un interprete- toda consulta, con
#   espera o sin ella (respuesta a la fase 0, punto 3: «ninguna consulta de la CI con un guion»);
# - en PowerShell, una consulta y una espera en el mismo texto.
# La consulta suelta en Bash pasa (`gh run view <run>`, `gh run list`, `gh run rerun`, la de
# check-runs de RITUAL.md), y `timeout N` delante de una consulta no es una espera.
R_ESPERA_CI = (
    "docs/runbooks/DECISIONES-DE-PROCESO.md, entrada del 2026-10-21, punto (2): «Ninguna consulta "
    "de la CI con un guion ni con un bucle» (origen: el guion de espera de EA-CONEXION.md §13; "
    "encargo de `trabajo/guardia-ci`)"
)
COMO_ESPERAR_CI = (
    "Como reescribirlo: una consulta suelta con `gh run view <run>`; si hay que esperar, una "
    "espera sin consulta (`sleep` en segundo plano) y despues otra consulta suelta."
)
# Las rutas de la API que dicen si la CI ha terminado (respuesta a la fase 0, punto 1: las tres
# del encargo y `actions/jobs`, `commits/<sha>/status` y `statuses`). Se buscan tras deshacer los
# `%XX` de una URL y sin distinguir mayusculas.
RUTA_DE_CI = re.compile(
    r"actions/(?:runs|jobs)|check-(?:runs|suites)|commits/[^/\s'\"]+/status(?:es)?(?![\w-])", re.I
)
PALABRAS_DE_BUCLE = frozenset({"while", "until", "for", "select", "function"})
PROGRAMAS_QUE_ESPERAN = frozenset({"sleep", "watch"})
PROGRAMAS_DE_RED = frozenset({"curl", "wget"})
# Los programas cuyos argumentos son DATOS para esta regla: los de `NO_EJECUTAN` (no ejecutan
# codigo), salvo los que lanzan otro programa (`xargs`, `find -exec`) y los que consultan.
PROGRAMAS_DE_DATOS = frozenset(NO_EJECUTAN) - {"xargs", "find", "gh", "curl"} | {
    # Buscadores y visores de texto que no estan en `NO_EJECUTAN` (no son de los 503 comandos
    # reales) pero tampoco ejecutan su patron: `rg -n "gh run watch" docs` pasaba en `main` y la
    # primera version de la regla lo negaba (revisor de `trabajo/guardia-ci`, b5).
    "rg",
    "egrep",
    "fgrep",
    "ag",
    "ack",
    "less",
    "more",
}
# Los programas que lanzan otro y NO lo repiten: con la consulta detras, no son una espera. Los
# demas que lanzan una consulta (`xargs gh ...`, `find -exec gh ...`, `viddy gh ...`, uno que la
# guardia no conoce) pueden repetirla, y cuentan como espera (revisor, b3). Los envoltorios de
# `_quitar_envoltorios` ya se han quitado antes de mirar esto.
LANZADORES_SIN_REPETICION = frozenset({"gh", "curl", "wget"})
# Lo que puede ir justo antes de una palabra que abre un comando (`do while`, `then for`...).
_ABRE_COMANDO = frozenset({"do", "then", "else", "elif", "{", "!", "time"})
_GH_EN_TEXTO = re.compile(r"(?i)(?<![\w.-])gh(?:\.exe)?(?![\w.-])")
_ESPERA_EN_TEXTO = re.compile(r"(?i)\b(?:sleep|watch|while|until|for|select|function)\b")
# En codigo: la palabra `gh` (suelta, entre comillas o como ruta) seguida de un subcomando.
_GH_EN_CODIGO = re.compile(
    r"(?i)(?<![\w.-])gh(?:\.exe)?['\"]?\s*[,\s]\s*['\"]?(?:run|pr|api|workflow)(?![\w-])"
)
_ESPERA_EN_POWERSHELL = re.compile(
    r"(?i)\b(?:while|for|foreach|do|until|start-sleep|sleep|wait-event|timeout)\b"
)


def _programa(texto: str) -> str:
    """El nombre de un programa en cualquiera de sus formas: con su ruta (con `/` o `\\`, tambien
    en Linux), en mayusculas, con `.exe`/`.cmd`/`.bat` y con los espacios o puntos finales que
    Windows quita (la fila de `trabajo/guardia-ffmpeg` en ERRORES-RECURRENTES.md)."""
    nombre = re.split(r"[\\/]", texto.strip())[-1].lower().rstrip(" .")
    for ext in (".exe", ".cmd", ".bat"):
        nombre = nombre.removesuffix(ext)
    return nombre.rstrip(" .")


def _ruta_de_ci(texto: str) -> bool:
    return RUTA_DE_CI.search(urllib.parse.unquote(texto)) is not None


@dataclass
class HuellaCI:
    """Lo que un texto de Bash tiene de consulta a la CI y de espera."""

    consultas: list[str] = field(default_factory=list)
    esperas: list[str] = field(default_factory=list)
    # Lo que no se puede decidir: lo que puede ser una consulta (un `gh` o un `curl` con un
    # argumento que se construye al ejecutarse, o un programa que se construye) y lo que puede ser
    # una espera (un programa que se construye).
    posibles_consultas: list[str] = field(default_factory=list)
    posibles_esperas: list[str] = field(default_factory=list)
    siempre: str | None = None  # `gh run watch`, `gh pr checks --watch`


def _consulta_gh(palabras: list[str], i: int, huella: HuellaCI) -> None:
    """Un `gh` en `palabras[i]`: que consulta, por sus dos primeras palabras que no son opcion."""
    sub: list[str] = []
    j = i + 1
    while j < len(palabras) and len(sub) < 2:
        t = palabras[j]
        if t in {"-R", "--repo"}:
            j += 2
        elif t.startswith("-"):
            j += 1
        else:
            sub.append(t)
            j += 1
    que = " ".join(["gh", *sub])
    if any("\x00" in t for t in sub):
        huella.posibles_consultas.append("`gh` con un subcomando que se construye al ejecutarse")
    elif sub == ["run", "watch"] or (
        sub == ["pr", "checks"]
        and any(t == "--watch" or t.startswith("--watch=") for t in palabras[i:])
    ):  # `--watch=true` tambien (revisor, b1)
        huella.siempre = huella.siempre or que
    elif sub in (["run", "view"], ["run", "list"], ["pr", "checks"], ["pr", "status"]) or (
        sub == ["pr", "view"] and any("statuscheckrollup" in t.lower() for t in palabras[i:])
    ):  # `gh pr status` y `gh pr view --json statusCheckRollup` preguntan lo mismo (revisor, b4)
        huella.consultas.append(que)
    elif sub[:1] == ["api"] and any("\x00" in t for t in palabras[i + 1 :]):
        huella.posibles_consultas.append("`gh api` con un argumento que se construye al ejecutarse")


def huella_ci(texto: str, huella: HuellaCI | None = None, profundidad: int = 0) -> HuellaCI:
    """La consulta y la espera de un texto de Bash ENTERO: el nivel, sus `$(...)` y cada palabra
    con espacios, que se lee como Bash (sin su `NOMBRE=` delante: `alias c='gh ...'`)."""
    huella = huella if huella is not None else HuellaCI()
    if profundidad > 4:
        huella.posibles_consultas.append("demasiados niveles anidados")
        return huella
    try:
        lex = tokenizar(texto)
    except BloqueoError:  # no se sabe leer: cuenta lo que se ve en el texto
        if _GH_EN_TEXTO.search(texto) or _ruta_de_ci(texto):
            huella.consultas.append(texto[:60])
        if _ESPERA_EN_TEXTO.search(texto):
            huella.esperas.append(texto[:60])
        return huella
    p = lex.palabras
    for k, palabra in enumerate(p):
        if palabra.op:
            continue
        previa = p[k - 1] if k else None
        abre = (
            previa is None
            or (previa.op and previa.texto in SEPARADORES)
            or (not previa.op and previa.texto in _ABRE_COMANDO)
        )
        if abre and palabra.texto in PALABRAS_DE_BUCLE:
            huella.esperas.append(palabra.texto)
        siguientes = p[k + 1 : k + 3]
        if [(s.op, s.texto) for s in siguientes] == [(True, "("), (True, ")")]:
            huella.esperas.append(f"{palabra.texto}()")  # una funcion puede llamarse a si misma
    for cmd in comandos(lex):
        argv = _quitar_envoltorios(cmd.argv)
        if argv and ("\x00" in argv[0].texto or argv[0].glob):
            que = f"`{_visible(cmd)}`: el programa se construye al ejecutarse"
            huella.posibles_consultas.append(que)
            huella.posibles_esperas.append(que)
        elif argv and _programa(argv[0].texto) in PROGRAMAS_QUE_ESPERAN:
            huella.esperas.append(_programa(argv[0].texto))
        prog = _programa(argv[0].texto) if argv else ""
        if prog == "tail" and any(
            re.fullmatch(r"-[a-zA-Z]*[fF][a-zA-Z]*|--follow(=.*)?", a.texto) for a in argv[1:]
        ):
            huella.esperas.append("tail -f")  # sigue el fichero sin acabar (revisor, b3)
        if prog in PROGRAMAS_DE_DATOS or _es_interprete(prog):
            # Sus argumentos son datos (`grep "gh run watch" f`, `git commit -m "..."`); el codigo
            # de un `python -c` lo decide `_exigir_codigo_sin_ci` (respuesta a la PARADA 3).
            continue
        if prog not in LANZADORES_SIN_REPETICION and any(
            _programa(a.texto) in {"gh", "curl", "wget"} for a in argv[1:]
        ):
            huella.esperas.append(f"`{prog}` lanza la consulta y puede repetirla")
        palabras = [a.texto for a in cmd.argv]
        for i, t in enumerate(palabras):
            if _programa(t) == "gh":
                _consulta_gh(palabras, i, huella)
            if _programa(t) in PROGRAMAS_DE_RED and any("\x00" in x for x in palabras[i + 1 :]):
                huella.posibles_consultas.append(
                    f"`{_programa(t)}` con un argumento que se construye al ejecutarse"
                )
            if _ruta_de_ci(t):
                huella.consultas.append(re.sub(r"\x00[SV]([^\x00]*)\x00", r"$\1", t)[:80])
        for t in palabras:
            if "\x00" not in t and re.search(r"\s", t):
                # La palabra de un programa que puede ejecutarla (`watch 'gh ...'`, `alias c='gh
                # ...'`, `sh -c`) se lee como Bash: de ella cuenta lo que se VE de consulta o de
                # espera, no lo que no se puede decidir (un patron de `grep` leido como Bash parece
                # un programa con comodin: medido con el de RITUAL.md:317).
                anidado = t.split("=", 1)[1] if re.match(r"^[A-Za-z_][\w.-]*=", t) else t
                visto = huella_ci(anidado, None, profundidad + 1)
                huella.consultas += visto.consultas
                huella.esperas += visto.esperas
                huella.siempre = huella.siempre or visto.siempre
    for interior in lex.sustituciones:
        huella_ci(interior, huella, profundidad + 1)
    return huella


def _niega_ci(que: str, por: str) -> NoReturn:
    raise BloqueoError(f"esperar a la CI: {que}: {por}.\nRegla: {R_ESPERA_CI}.\n{COMO_ESPERAR_CI}")


def exigir_sin_espera_a_la_ci(texto: str, ctx: Contexto) -> None:
    """LA condicion en Bash (en codigo, `_exigir_codigo_sin_ci`; en PowerShell, al principio de
    `analizar_powershell`). Se llama al principio de `analizar_bash`, antes que ninguna otra regla
    del texto: asi su motivo gana al de `_exigir_for` y los tests lo pueden comprobar."""
    h = huella_ci(texto)
    if h.siempre:
        _niega_ci(f"`{h.siempre}`", "es una espera que consulta la CI en bucle")
    if h.consultas and ctx.en_codigo:
        _niega_ci(
            f"`{h.consultas[0]}`",
            "consulta la CI desde un guion o codigo en linea (`bash -c`, un `.sh`), con espera o "
            "sin ella",
        )
    if h.consultas and h.esperas:
        _niega_ci(
            f"`{h.consultas[0]}` y `{h.esperas[0]}`",
            "una consulta de CI y una espera (un bucle, `sleep`, `watch` o una funcion) en el "
            "mismo comando",
        )
    if h.posibles_consultas and h.esperas:
        _niega_ci(
            f"{h.posibles_consultas[0]} y `{h.esperas[0]}`",
            "junto a una espera, algo que puede ser una consulta de CI y no se puede decidir",
        )
    if h.consultas and h.posibles_esperas:
        _niega_ci(
            f"`{h.consultas[0]}` y {h.posibles_esperas[0]}",
            "junto a una consulta de CI, algo que puede ser una espera y no se puede decidir",
        )


# En codigo, la consulta cuenta solo si el codigo menciona la CI Y puede salir del proceso
# (respuesta del consultor a la PARADA 3 de `trabajo/guardia-ci`, punto 0): un guion que solo lleva
# `gh run view` como dato -el de la fase 0, que se lo pasa a `decidir`- no consulta nada.
_SALIDA_DEL_PROCESO = re.compile(
    r"\b(?:subprocess|pty|urllib\d?|requests|httpx|socket)\b"
    r"|\bhttp\.client\b|\bfrom\s+http\s+import\b[^\n]*\bclient\b"
    r"|\.(?:system|popen|exec[lv]\w*|spawn\w*|posix_spawn\w*)\s*\("
    r"|\bfrom\s+os\s+import\b[^\n]*\b(?:system|popen|exec[lv]\w*|spawn\w*|posix_spawn\w*)\b"
    r"|\bfrom\s+os\s+import\s*\*"  # trae `system` sin nombrarlo (revisor, b2)
    r"|\bcreate_subprocess_\w+"
)
# Con estas no se puede decidir que se importa o se ejecuta: cuentan como via de salida. Y
# `getattr(os, ...)`, que llega a `os.system` sin escribirlo (revisor, b2).
_NO_DECIDIBLE_EN_CODIGO = re.compile(
    r"(?<![\w.])(?:__import__|exec|eval|compile)\s*\(|\brunpy\b"
    r"|(?<![\w.])getattr\s*\(\s*(?:os|subprocess|sys|builtins|__builtins__)\b"
)
_IMPORTLIB = re.compile(r"\bimportlib\b")
# La excepcion, una y cerrada: cargar la propia guardia por su ruta literal, o con la forma exacta
# de `tests/unit/test_guardia_ci.py` y del anexo `tabla_fase0.py` (`RAIZ / ".claude" / "hooks" /
# "guardia.py"`, directa o en una variable asignada asi una sola vez).
_RUTA_DE_LA_GUARDIA = (".claude", "hooks", "guardia.py")
_IMPORTLIB_PERMITIDO = frozenset(
    {"importlib.util.spec_from_file_location", "importlib.util.module_from_spec"}
)


def _sin_cadenas(codigo: str, es_python: bool) -> str:
    """El codigo Python sin sus cadenas ni sus comentarios, para buscar en el una via de salida: una
    que solo aparece en un dato (`tabla_fase0.py` lleva `import subprocess` dentro de los comandos
    de su tabla) no sale del proceso. En otro lenguaje, o si no se puede tokenizar, el texto
    entero: lo que no se puede decidir cuenta."""
    if not es_python:
        return codigo
    try:
        fichas = list(tokenize.generate_tokens(io.StringIO(codigo).readline))
    except (tokenize.TokenError, SyntaxError):
        return codigo
    quitar = {tokenize.STRING, tokenize.COMMENT, getattr(tokenize, "FSTRING_MIDDLE", -1)}
    nombres = {tokenize.NAME, tokenize.NUMBER}
    partes: list[str] = []
    previa: int | None = None
    for f in fichas:
        if f.type in quitar:
            continue
        if previa in nombres and f.type in nombres:
            partes.append(" ")
        partes.append(f.string)
        previa = f.type
    return "".join(partes)


def _nombre_punteado(nodo: ast.AST) -> str | None:
    if isinstance(nodo, ast.Name):
        return nodo.id
    if isinstance(nodo, ast.Attribute):
        base = _nombre_punteado(nodo.value)
        return f"{base}.{nodo.attr}" if base else None
    return None


# Desde `trabajo/guardia-g1` (respuesta a su PARADA 2, punto 1) la excepcion vale tambien para
# `solo_lectura.py`, el hook de los agentes, que se carga igual: las dos rutas de hook admitidas.
_RUTAS_DE_HOOK = (_RUTA_DE_LA_GUARDIA, (".claude", "hooks", "solo_lectura.py"))


def _es_ruta_de_la_guardia(nodo: ast.expr, asignaciones: dict[str, ast.expr | None]) -> bool:
    """La ruta literal de la guardia o de `solo_lectura.py` (`".claude/hooks/guardia.py"`, o
    absoluta acabada asi), o `NOMBRE / ".claude" / "hooks" / "guardia.py"`, o una variable asignada
    UNA vez a una de las dos. Montada a trozos (`+`, f-cadenas, `join`) no lo es."""
    if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
        ruta = nodo.value.replace("\\", "/").strip()
        return any(ruta == "/".join(r) or ruta.endswith("/" + "/".join(r)) for r in _RUTAS_DE_HOOK)
    if isinstance(nodo, ast.Name):
        valor = asignaciones.pop(nodo.id, None)  # pop: una variable no puede apuntarse a si misma
        return valor is not None and _es_ruta_de_la_guardia(valor, asignaciones)
    piezas: list[ast.expr] = []
    while isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Div):
        piezas.insert(0, nodo.right)
        nodo = nodo.left
    return isinstance(nodo, ast.Name) and any(
        len(piezas) == len(r)
        and all(
            isinstance(p, ast.Constant) and p.value == v for p, v in zip(piezas, r, strict=True)
        )
        for r in _RUTAS_DE_HOOK
    )


def _carga_solo_la_guardia(codigo: str) -> bool:
    """Si TODO lo que el codigo hace con `importlib` es cargar la propia guardia por su ruta: sus
    imports son `import importlib` o `import importlib.util`, sin alias ni `from`, y cada aparicion
    del nombre es la raiz de una LLAMADA a `importlib.util.module_from_spec` o a
    `importlib.util.spec_from_file_location(_, <ruta de la guardia>)`."""
    try:
        arbol = ast.parse(codigo)
    except SyntaxError:
        return False
    padres = {id(h): p for p in ast.walk(arbol) for h in ast.iter_child_nodes(p)}
    asignaciones: dict[str, ast.expr | None] = {}
    for n in ast.walk(arbol):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            nombre = n.targets[0].id
            asignaciones[nombre] = None if nombre in asignaciones else n.value
    for n in ast.walk(arbol):
        if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] == "importlib":
            return False
        if isinstance(n, ast.Import) and any(
            a.name.split(".")[0] == "importlib"
            and (a.asname is not None or a.name not in {"importlib", "importlib.util"})
            for a in n.names
        ):
            return False
        if not (isinstance(n, ast.Name) and n.id == "importlib"):
            continue
        cima: ast.AST = n
        while isinstance(padres.get(id(cima)), ast.Attribute):
            cima = padres[id(cima)]
        llamada = padres.get(id(cima))
        if _nombre_punteado(cima) not in _IMPORTLIB_PERMITIDO or not (
            isinstance(llamada, ast.Call) and llamada.func is cima
        ):
            return False
        if _nombre_punteado(cima) == "importlib.util.spec_from_file_location" and not (
            len(llamada.args) >= 2 and _es_ruta_de_la_guardia(llamada.args[1], dict(asignaciones))
        ):
            return False
    return True


def _exigir_codigo_sin_ci(codigo: str, es_python: bool) -> None:
    """En codigo (un guion, `python -c`, un heredoc a un interprete): se niega si MENCIONA la CI (un
    literal que sea el programa `gh`, `gh run|pr|api|workflow` en el texto o una ruta de la API de
    la CI) y ademas puede salir del proceso (`_SALIDA_DEL_PROCESO`) o hace algo con lo que no se
    puede decidir que importa o ejecuta (`__import__`, `importlib`, `exec`, `eval`, `compile`,
    `runpy`), salvo cargar la propia guardia por su ruta (respuesta del consultor a la PARADA 3).
    Riesgo residual declarado: una mencion montada a trozos (`"g" + "h"`) no se ve."""
    gh = next((x for x in _literales(codigo, es_python) if _programa(x) == "gh"), None)
    m = _GH_EN_CODIGO.search(codigo)
    if gh is None and m is None and not _ruta_de_ci(codigo):
        return
    que = m.group(0) if m else ("gh" if gh is not None else "una ruta de la API de la CI")
    if not es_python:
        # Las vias de salida de la lista son de Python; en otro lenguaje (`node -e` con `fetch` o
        # `execSync`, revisor b2) no se puede decidir si sale del proceso: la mencion basta.
        _niega_ci(
            f"`{que}`",
            "el codigo menciona la CI en un lenguaje que la guardia no analiza: no se puede "
            "decidir si sale del proceso para consultarla",
        )
    sin_cadenas = _sin_cadenas(codigo, es_python)
    salida = _SALIDA_DEL_PROCESO.search(sin_cadenas)
    if salida:
        _niega_ci(
            f"`{que}` y `{salida.group(0).strip()}`",
            "el codigo menciona la CI y puede salir del proceso para consultarla (un guion o "
            "codigo en linea), con espera o sin ella",
        )
    dudosa = _NO_DECIDIBLE_EN_CODIGO.search(sin_cadenas)
    if dudosa is None and not (es_python and _carga_solo_la_guardia(codigo)):
        dudosa = _IMPORTLIB.search(sin_cadenas)
    if dudosa:
        _niega_ci(
            f"`{que}` y `{dudosa.group(0).strip()}`",
            "el codigo menciona la CI y usa algo con lo que no se puede decidir que importa o "
            "ejecuta (`__import__`, `importlib`, `exec`, `eval`, `compile`, `runpy`)",
        )


# ------------------------------------------------------------------------------- powershell
PS_LECTORES = re.compile(
    r"(?i)\b(get-content|gc|cat|type|select-string|sls|import-csv|import-excel|copy-item|cpi|"
    r"copy|expand-archive|compress-archive|readall\w*|openread|invoke-item|ii|start-process|"
    r"python\w*|py|uv|node|more|format-hex|fhx|get-filehash\s+-inputstream)\b"
)
PS_METADATOS = re.compile(
    r"(?i)^\s*(get-item|gi|get-childitem|gci|ls|dir|get-filehash|test-path|resolve-path|"
    r"split-path|measure-object|select-object|where-object|sort-object|format-\w+|ft|fl|"
    r"write-output|echo|write-host|out-string|join-path|get-location|pwd|set-location|cd|"
    r"foreach-object|%|\?)\b"
)


# En PowerShell, QUE ACTIVA la condicion tambien es una lista cerrada (respuesta del consultor a
# §1.12; revisor, B2): un comando que no esta aqui es una ejecucion, y en PowerShell ninguna se
# admite. Ningun comando real de la sesion ni de los runbooks usa PowerShell: la lista sale de lo
# que piden los tests de la guardia, cada uno con su porque.
PS_NO_EJECUTAN: dict[str, str] = {
    "get-content": "lee un fichero",
    "get-childitem": "lista un directorio",
    "get-item": "dice los datos de un fichero",
    "get-filehash": "calcula un hash",
    "select-string": "busca texto",
    "write-output": "imprime sus argumentos",
    "remove-item": "borra (el borrado recursivo de data/, corpus/ o knowledge/ se niega aparte)",
    "git": "control de versiones (lo prohibido de git se niega aparte)",
}


def _ejecucion_en_powershell(texto: str) -> str | None:
    """Cualquier ejecucion en un texto de PowerShell. Niega por defecto: un comando que no esta en
    `PS_NO_EJECUTAN`, al principio de un segmento o dentro de `(...)`, `$(...)` o `@(...)`; una
    llamada a .NET (`[Tipo]::Metodo`, puede lanzar un proceso); un bloque `{ ... }`; el operador de
    llamada `&` o `. x`; y, como antes, cualquier palabra SIN comillas que sea un interprete, un
    shell, pytest, make, botsito, `uv run`, un lanzador o un guion."""
    if re.search(r"\[[\w.`]+\]\s*::", texto):
        return "una llamada a .NET (`[Tipo]::Metodo`)"
    if "{" in texto:
        return "un bloque de codigo `{ ... }`"
    if re.search(
        r"(?i)\bgit\b[^;|\n]*(\s-c\s+['\"]?alias\.[^=\s]+=\s*['\"]?\s*!|--config-env)", texto
    ):
        return "un alias de git con `!` o `--config-env`"
    # Lo que va dentro de `(`, `$(` o `@(`, con o sin espacio, es un comando (revisor, B2).
    for m in re.finditer(r"[$@]?\(\s*([^\s'\"()]+)", texto):
        palabra = m.group(1).lower()
        if palabra[0] not in "$-0123456789" and palabra not in PS_NO_EJECUTAN:
            return m.group(0)[:80]
    for segmento in re.split(r"[;|\n]|&&|\|\|", texto):
        fichas = re.findall(r"'[^']*'|\"[^\"]*\"|[^\s'\"]+", segmento)
        # git, que esta en `PS_NO_EJECUTAN`, por la misma lista cerrada de subcomandos que Bash:
        # `reset`/`revert`/`bisect run`/`-c clave` pasaban en PowerShell (revisor 4a pasada, B1).
        motivo_git = _git_ps_ejecuta([f.strip("'\"") for f in fichas])
        if motivo_git is not None:
            return motivo_git
        for k, ficha in enumerate(fichas):
            abre = k == 0 or ficha.startswith(("(", "$(", "@("))
            limpia_cmd = ficha.lstrip("$@(").lower()
            es_comando = abre and limpia_cmd and limpia_cmd[0] not in "'\"$-0123456789"
            if es_comando and limpia_cmd not in PS_NO_EJECUTAN and limpia_cmd not in {"&", "."}:
                return segmento.strip()[:80]
            if ficha == "&" or (ficha == "." and k == 0):
                return " ".join(fichas[k : k + 2])
            if ficha[0] in "'\"":
                continue
            limpia = ficha.lstrip("$@({")
            nombre = _nombre_de_programa(limpia)
            siguiente = fichas[k + 1].lower() if k + 1 < len(fichas) else ""
            if (
                _es_interprete(nombre)
                or nombre in SHELLS
                or nombre in EJECUTORES - {"uv"}
                or nombre in PS_LANZADORES
                or (nombre == "uv" and siguiente == "run")
                or (k == 0 and limpia.lower().endswith(EXT_GUION))
            ):
                return segmento.strip()[:80]
    return None


_VARIABLE_PS = re.compile(
    r"\$\{env:([A-Za-z_]\w*)\}|\$env:([A-Za-z_]\w*)|\$\{([A-Za-z_]\w*)\}|\$([A-Za-z_]\w*)",
    re.IGNORECASE,
)
_PS_NO_RUTA = frozenset({"true", "false", "null", "_", "psitem"})


def _variables_powershell(texto: str, ctx: Contexto) -> tuple[str, list[str]]:
    """El texto con `$env:X`, `${env:X}`, `$HOME` y `$PWD` sustituidos como los veria PowerShell
    (el entorno del hook; `CLAUDE_PROJECT_DIR`, la raiz, como en Bash), y las variables que no se
    resuelven. Respuesta del consultor a la PARADA 1 de `trabajo/guardia-alias`, punto 5: la fase
    0 midio que PowerShell no resolvia ninguna y eximia `$env:` (GUARDIA-ALIAS.md §0.e). `~` ya la
    expande `_absoluta`."""
    sin_resolver: list[str] = []

    def valor(m: re.Match[str]) -> str:
        entorno = m.group(1) or m.group(2)
        nombre = entorno or m.group(3) or m.group(4) or ""
        bajo = nombre.lower()
        if entorno:
            if bajo == "claude_project_dir":
                return str(ctx.politica.raiz)
            if nombre in os.environ:  # en Windows, os.environ no distingue mayusculas
                return os.environ[nombre]
        elif bajo == "home":
            return os.path.expanduser("~")
        elif bajo == "pwd":
            return ctx.cwd
        elif bajo in _PS_NO_RUTA:
            return m.group(0)
        sin_resolver.append(m.group(0))
        return m.group(0)

    return _VARIABLE_PS.sub(valor, texto), sin_resolver


PS_LISTADORES = re.compile(r"(?i)(?:^|[\s;|&(])(get-childitem|gci|ls|dir|tree)(?=$|[\s;|&)])")
PS_RECURSIVO = re.compile(r"(?i)(?:^|\s)-(?:r|re|rec|recu|recur|recurs|recurse|depth)\b")
PS_RECUENTO = re.compile(r"(?i)\|\s*(?:measure-object|measure)\b")


def _powershell_lista_el_holdout(texto: str, trozos: list[str], ctx: Contexto) -> None:
    """`Get-ChildItem` (y sus alias) que imprime nombres de dentro de `holdout/{1,2,3}` (ADR-0088;
    `trabajo/guardia-g1`, punto e): con una ruta que llegue dentro, o recursivo desde una que las
    contenga; sin ruta, el directorio de trabajo. Lo que acaba en `Measure-Object` es un
    recuento."""
    if not PS_LISTADORES.search(texto) or PS_RECUENTO.search(texto):
        return
    recursivo = PS_RECURSIVO.search(texto) is not None
    error = BloqueoError(
        f"PowerShell lista los nombres de dentro de `{HOLDOUT}/{{1,2,3}}`.\nRegla: {R_LISTADO}."
        f"\n{COMO_LISTAR}"
    )
    rutas: list[str] = []
    for t in trozos:
        if not t or t.startswith(("-", "$")):
            continue
        limpio = _sin_proveedor(t)
        if _COMODIN.search(limpio):
            if _patron_lista_el_holdout(limpio, ctx.cwd, ctx.politica):
                raise error
            continue
        ruta = _absoluta(limpio, ctx.cwd)
        if os.path.exists(ruta) or ctx.politica.lista_dentro_del_holdout(ruta, False):
            rutas.append(ruta)
    for ruta in rutas or [ctx.cwd]:
        if ctx.politica.lista_dentro_del_holdout(ruta, recursivo):
            raise error


_PS_METODO_DE_UN_TEXTO = re.compile(
    r"(?:(?:'[^']*'|\"[^\"]*\")\s*|\(\s*(?:'[^']*'|\"[^\"]*\")[\s)]*\)\s*)"
    r"\.\s*['\"]?\w+['\"]?(?:\s*\.\s*\w+)*\s*\("
)
_PS_GIT_SIN_INDICE = re.compile(
    r"(?i)\bgit\b[^;|&\n]*[\s(,]--no-(?:i(?:n(?:d(?:ex?)?)?)?|exc[-\w]*)(?=[\s;|&),]|$)"
)


def _acento_grave_que_disfraza(texto: str) -> bool:
    """Si hay un acento grave que la guardia no lee como PowerShell. Se deja el que corta la linea
    y, entre comillas dobles, el de un escape conocido (`` `n ``, `` `t ``, `` `" ``...); entre
    comillas simples es un caracter mas."""
    comilla, i = "", 0
    while i < len(texto):
        c = texto[i]
        if c == "`" and comilla != "'":
            siguiente = texto[i + 1 : i + 2]
            if siguiente not in {"\n", "\r"} and not (
                comilla and siguiente in set("nrtabfv0\"$`'")
            ):
                return True
            i += 2
            continue
        if comilla:
            comilla = "" if c == comilla else comilla
        elif c in "'\"":
            comilla = c
        i += 1
    return False


def _exigir_formas_de_powershell(texto: str) -> None:
    """Lo que la guardia no sigue en PowerShell se niega (D3, `trabajo/conectores-y-decimales`)."""
    if _acento_grave_que_disfraza(texto):
        que = "un acento grave dentro de una palabra"
        como = "la ruta entera entre comillas simples, `'...'`, sin acento grave"
    elif PS_LECTORES.search(texto) and _PS_METODO_DE_UN_TEXTO.search(texto):
        que = "una cadena montada con un metodo (`'...'.Replace(...)`) en un comando que lee"
        como = "la ruta escrita entera entre comillas simples"
    elif _PS_GIT_SIN_INDICE.search(re.sub(r"['\"]", "", texto)):
        que = "`git ... --no-index` o `--no-exclude-standard`, que leen lo que git ignora"
        como = "la herramienta Grep o Read; o `git grep` y `git diff`, sin esa opcion"
    else:
        return
    raise BloqueoError(f"PowerShell: {que}.\nRegla: {R_FORMAS}.\nComo reescribirlo: {como}.")


def analizar_powershell(texto: str, ctx: Contexto) -> None:
    """Mas tosco que bash: rutas por las comillas y las palabras; si una es protegida, solo se
    deja pasar si TODOS los comandos del texto son de metadatos."""
    exigir_sin_crudo(texto, "PowerShell")
    if (_GH_EN_TEXTO.search(texto) or _ruta_de_ci(texto)) and _ESPERA_EN_POWERSHELL.search(texto):
        _niega_ci("PowerShell", "una consulta de CI y una espera (un bucle o `Start-Sleep`)")
    ctx.powershell = True
    bajo = texto.lower()
    if re.search(r"(?i)\b(invoke-expression|iex|-encodedcommand|-enc)\b", texto):
        raise BloqueoError(
            f"PowerShell con `Invoke-Expression` o `-EncodedCommand`. {COMO_REESCRIBIR}"
        )
    for patron, regla in (
        (r"--no-verify", R_NO_VERIFY),
        (r"(?i)core\.hookspath\s*[=\s]\s*\S", R_NO_VERIFY),
        (r"\bgit\b[^;|&\n]*\bpush\b[^;|&\n]*(--force|\s-f\b|\s\+)", R_FORCE),
        (r"\bgit\b[^;|&\n]*\btag\b[^;|&\n]*\s(-d|--delete|-f|--force)\b", R_TAG),
        (r"\bgit\b[^;|&\n]*\b(cherry-pick|rebase)\b(?![^;|&\n]*--abort)", R_CHERRY),
    ):
        if re.search(patron, texto):
            raise BloqueoError(f"PowerShell: {patron}.\nRegla: {regla}.")
    for segmento in re.split(r"[;|\n]|&&|\|\|", texto):
        palabras = [
            a or b or c for a, b, c in re.findall(r"'([^']*)'|\"([^\"]*)\"|([^\s'\"]+)", segmento)
        ]
        if "git" in palabras and "push" in palabras[palabras.index("git") :]:
            argumentos = palabras[palabras.index("push", palabras.index("git")) + 1 :]
            decidir_borrado_remoto([None if re.search(r"[$`(]", a) else a for a in argumentos])
    if re.search(r"(?i)\b(remove-item|rm|ri|del|erase|rd|rmdir)\b[^;|\n]*-r", texto):
        for raiz in RAICES_INTOCABLES:
            if re.search(rf"(?i)(^|[\s'\"\\/.]){raiz}([\\/'\"\s]|$)", texto):
                raise BloqueoError(f"PowerShell: borrado recursivo sobre {raiz}/.\nRegla: {R_RM}.")
    if re.search(r"(?i)\bmake\b[^;|\n]*\bcheck\b", texto) and not re.search(
        r">\s*['\"]?(?!\$null|nul\b)[\w.\\/-]+", texto
    ):
        raise BloqueoError(f"`make check` sin la salida a un fichero.\nRegla: {R_DEVNULL}.")
    _exigir_formas_de_powershell(texto)
    ejecucion = _ejecucion_en_powershell(texto)
    if ejecucion is not None:
        exigir_ejecucion_verificable(ctx, Lexico(), Comando([], [], [], {}, []), ejecucion)
    resuelto, sin_resolver = _variables_powershell(texto, ctx)
    trozos = [
        a or b or c
        for a, b, c in re.findall(r"'([^']*)'|\"([^\"]*)\"|([^\s'\";|&(){}]+)", resuelto)
    ]
    _powershell_lista_el_holdout(texto, trozos, ctx)
    protegido: str | None = None
    for t in trozos:
        if not t or t.startswith("-") or t.startswith("$"):
            continue
        ruta = _absoluta(_sin_proveedor(t), ctx.cwd)
        motivo = ctx.politica.motivo_fichero(ruta) or (
            ctx.politica.motivo_dentro_de_zona(ruta) if os.path.isdir(ruta) else None
        )
        if motivo:
            protegido = f"{t}.\nRegla: {motivo}."
            break
    lectora = PS_LECTORES.search(texto)
    if protegido:
        segmentos = [s for s in re.split(r"[;|\n]|&&|\|\|", texto) if s.strip()]
        if lectora or not all(PS_METADATOS.match(s) for s in segmentos):
            raise BloqueoError(f"PowerShell lee el contenido de {protegido}")
        return
    if lectora and sin_resolver:
        raise BloqueoError(
            f"PowerShell lee contenido con `{sin_resolver[0]}`, una variable que la guardia no "
            f"sabe resolver: no se puede decidir si llega a material protegido.\nRegla: {R_ALIAS}."
            f"\n{COMO_REESCRIBIR}"
        )
    # El `?` de un prefijo de dispositivo (`\\?\`, `//?/`) no es un comodin (GUARDIA-ALIAS.md
    # §0.g: negaba sin regla un fichero bueno escrito asi).
    sin_prefijos = re.sub(r"[\\/]{2}[?.][\\/]", "", bajo)
    dinamico = re.search(
        r"\$(?!env:|true\b|false\b|null\b|_\b|PSItem\b)\w|\$\(|-recurse|[*?]", sin_prefijos
    )
    if (
        lectora
        and dinamico
        and any(s in bajo for s in SENSIBLES + ("gci", "get-childitem", " ls ", "dir"))
    ):
        raise BloqueoError(
            "PowerShell lee contenido de rutas que solo se saben al ejecutar (variables, comodines "
            f"o -Recurse) y puede llegar a material protegido. {COMO_REESCRIBIR}"
        )
    if lectora and re.search(r"(?i)(get-childitem|gci|\bls\b|\bdir\b)[^;|\n]*-recurse", texto):
        motivo = ctx.politica.motivo_ruta(ctx.cwd, recursivo=True)
        if motivo:
            raise BloqueoError(
                f"PowerShell recorre {ctx.cwd} y lee su contenido.\nRegla: {motivo}."
            )


# ---------------------------------------------------------------------------- las herramientas
# Las herramientas que ejecutan un comando de shell. `Monitor` (respuesta del consultor a la fase 0
# de `trabajo/guardia-ci`, punto 0) ejecuta su `command` como Bash y estaba fuera del matcher:
# entra en `.claude/settings.json` y aqui se decide con las mismas reglas que Bash; una entrada que
# no sea un `command` de texto (`ws`, sin `command`, una clave que no se conoce) se niega.
HERRAMIENTAS_DE_COMANDO = frozenset({"Bash", "PowerShell", "Monitor"})
CLAVES_DE_MONITOR = frozenset({"command", "description", "timeout_ms"})
R_MONITOR = (
    "respuesta del consultor a la fase 0 de `trabajo/guardia-ci` (2026-10-23), punto 0: Monitor "
    "se decide con las mismas reglas que Bash, y «si el formato de su entrada no se reconoce, se "
    "niega»"
)


# Los que deciden: si uno no es texto, `str()` haria con el una ruta que no existe, y pasaria.
CAMPOS_DE_TEXTO = ("file_path", "path", "pattern", "glob", "command")
CAMPO_OBLIGATORIO = {"Read": "file_path", "Bash": "command", "PowerShell": "command"}


def _evento_que_no_se_entiende(evento: dict[str, object]) -> str | None:
    """Lo que no se entiende se bloquea (`trabajo/guardia-bloquea`, D1): un evento sin el nombre de
    la herramienta, una entrada que no es un objeto o un campo que no es texto."""
    herramienta, entrada = evento.get("tool_name"), evento.get("tool_input")
    if not isinstance(herramienta, str) or not herramienta:
        return "el evento no dice que herramienta es, y no se puede decidir"
    if entrada is None:
        entrada = {}
    if not isinstance(entrada, dict):
        return f"la entrada de {herramienta} no es un objeto JSON, y no se puede decidir"
    for campo in CAMPOS_DE_TEXTO if herramienta != "Monitor" else ():  # tiene su regla, R_MONITOR
        if not isinstance(entrada.get(campo), str | None):
            return f"`{campo}` de {herramienta} no es texto, y no se puede decidir"
    if (falta := CAMPO_OBLIGATORIO.get(herramienta)) and entrada.get(falta) is None:
        return f"{herramienta} no trae `{falta}`, y no se puede decidir"
    return None


def decidir(evento: dict[str, object], politica: Politica) -> str | None:
    """El motivo del bloqueo, o None si pasa."""
    if razon := _evento_que_no_se_entiende(evento):
        return razon
    herramienta = str(evento["tool_name"])
    entrada = evento.get("tool_input") or {}
    assert isinstance(entrada, dict)
    cwd = str(evento.get("cwd") or politica.raiz)
    try:
        cwd = _absoluta(cwd, str(politica.raiz))  # canonico, como todo lo que cuelga de el
        if herramienta == "Read":
            ruta = _absoluta(str(entrada.get("file_path", "")), cwd)
            motivo = politica.motivo_fichero(ruta)
            if motivo == R_TRAMO:
                prohibidas = politica.lineas_de_tramo(ruta)
                if prohibidas is not None:
                    desde = int(str(entrada.get("offset") or 1))
                    hasta = desde + int(str(entrada.get("limit") or 2000)) - 1
                    if not any(desde - 1 <= n <= hasta + 1 for n in prohibidas):
                        return None
                    motivo += (
                        f". Lineas en tramo no citable: {_rangos(prohibidas)}; lee con `offset` y "
                        "`limit` fuera de ellas, o `botsito corpus transcript show` fuera del tramo"
                    )
            return f"Read de {ruta}.\nRegla: {motivo}." if motivo else None
        if herramienta == "Grep":
            ruta = _absoluta(str(entrada.get("path") or cwd), cwd)
            motivo = politica.motivo_ruta(ruta, recursivo=True, respeta_ignore=True)
            return (
                f"Grep sobre {ruta} llega a material protegido.\nRegla: {motivo}.\nComo "
                "reescribirlo: una ruta que no lo contenga."
                if motivo
                else None
            )
        if herramienta == "Glob":
            # Listar nombres no es abrir (ADR-0021 §1), salvo los de dentro del holdout, que se
            # cuentan y no se imprimen (ADR-0088; `trabajo/guardia-g1`, punto e).
            patron = str(entrada.get("pattern", ""))
            base = _absoluta(str(entrada.get("path") or cwd), cwd)
            completo = patron if os.path.isabs(patron) else os.path.join(base, patron)
            # D1: el patron colgado tambien de la base TEXTUAL (un enlace de dentro hacia fuera).
            textual = patron if os.path.isabs(patron) else os.path.join(_textual(base), patron)
            patrones = dict.fromkeys((completo, textual))
            if any(_patron_lista_el_holdout(p, base, politica) for p in patrones):
                return (
                    f"Glob de `{patron}` lista los nombres de dentro de `{HOLDOUT}/{{1,2,3}}`."
                    f"\nRegla: {R_LISTADO}.\n{COMO_LISTAR}"
                )
            # La carpeta `Backtest <mes>` se puede listar con Glob, como con `ls` y `Get-ChildItem`:
            # listar nombres no es leer contenido (ADR-0021 §1). D2 queda para Read y Grep
            # (`trabajo/guardia-enlaces`, respuesta del consultor a la PARADA final, punto 2).
            return None
        if herramienta in HERRAMIENTAS_DE_COMANDO:
            if herramienta == "Monitor" and (
                not isinstance(entrada.get("command"), str) or not set(entrada) <= CLAVES_DE_MONITOR
            ):
                claves = ", ".join(sorted(str(k) for k in entrada)) or "ninguna"
                return (
                    f"Monitor con una entrada que la guardia no reconoce (claves: {claves}): solo "
                    f"decide un `command` de texto, como el de Bash.\nRegla: {R_MONITOR}."
                )
            comando = str(entrada.get("command", ""))
            if herramienta == "PowerShell":
                analizar_powershell(comando, Contexto(politica, cwd))
            else:  # las dos lecturas: se niega si cualquiera llega a algo protegido
                for lectura in _lecturas_de_la_herramienta(comando):
                    analizar_bash(lectura, Contexto(politica, cwd, como_main=True))
                    analizar_bash(lectura, Contexto(politica, cwd))
            return None
    except BloqueoError as exc:
        return str(exc) or "bloqueado sin motivo"
    return None


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        reconfigurar = getattr(flujo, "reconfigure", None)
        if reconfigurar:
            # `backslashreplace`: un motivo que no se pueda escribir (un sustituto suelto en una
            # ruta) no puede cambiar el 2 por un 1.
            reconfigurar(encoding="utf-8", errors="backslashreplace")
    try:
        evento = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        motivo = (
            decidir(evento, Politica(RAIZ))
            if isinstance(evento, dict)
            else "el evento no es un objeto JSON, y no se puede decidir"
        )
    except Exception as exc:  # noqa: BLE001  # la guardia no puede caerse en silencio
        motivo = (
            f"la guardia fallo ({type(exc).__name__}: {exc}) y no puede decidir: bloquea siempre "
            "(`trabajo/guardia-bloquea`, D1). Si lo bloquea todo, el rescate esta en CLAUDE.md, "
            "«Las guardias de Claude Code»"
        )
    if motivo is None:
        return 0
    with contextlib.suppress(OSError, ValueError):  # sin poder decirlo, se bloquea igual
        print(f"GUARDIA (.claude/hooks/guardia.py) bloquea: {motivo}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
