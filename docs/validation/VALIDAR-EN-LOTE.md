# VALIDAR-EN-LOTE · modificaciones_en_historial pide a git en lote

> PLANTILLA: informe de la rama `trabajo/validar-en-lote`. Estado: EN CURSO (el estado, también al
> final). La base, la 0.0, el auditor, la línea base, cada fase con lo medido, el criterio punto por
> punto, las tres mutaciones, las desviaciones respecto a P-C, lo que no se pudo medir o decidir, «Para
> la orden de cierre» y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/validar-en-lote`, abierta el 2026-12-04 desde `main` en 1c336557 (el commit de estado
sobre el merge 2d56826c del tag `stable/F40a-f17-corrida-historial`). Encargo:
`docs/encargos/trabajo-validar-en-lote.md`. Tramo: «Carril: guardias y deuda» (el de
`trabajo/xdist-make-check`). Riesgo: medio. Tag previsto al cerrar: F40b (no se crea en esta rama).
Es una excepción al reparto de `docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks del 2026-12-03.

Esta rama no mira material: ningún fotograma, ninguna transcripción, ningún libro.

## La base, comprobada al abrir (2026-12-04, 21:38, reloj de la máquina)

- `git fetch origin`; `git status --short` vacío; `git rev-parse main origin/main` →
  `1c336557f5bb839e827852b833d79b7e074b210e` dos veces.
- La última línea `- Tag: ` de HISTORIA es `stable/F40a-f17-corrida-historial`;
  `git rev-parse "stable/F40a-f17-corrida-historial^{commit}"` y `git rev-parse main^1` →
  `2d56826cc0717d60dc27442d7277e071f1eada0f` dos veces (el merge «merge trabajo/f17-corrida-historial: …»);
  `git ls-remote --tags origin stable/F40a-f17-corrida-historial` → objeto tag `50345822…`.
- La CI de `main` sobre su HEAD, por la API de check-runs con el sha literal
  (`…/commits/1c336557f5bb839e827852b833d79b7e074b210e/check-runs`): `python`, `completed`, `success`,
  terminada el 2026-12-05T02:27:12Z.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` en `main` → 24005.

## La apertura y la línea base

Commit `51c59c50` (`chore(rama): abre trabajo/validar-en-lote …`): el encargo, el contrato, el
Archivo 96, PROJECT_STATE apuntando a la rama, este informe y la fila de HOLDOUT-EXPOSICIONES del
2026-12-04. Antes del `make check`: `uv run botsito state check` en verde,
`uv run python scripts/contrato_rama.py` con `CONTRATO:` y `G2:` en verde, y
`uv run botsito knowledge validate` sin `ERROR` (log en la carpeta de trabajo de la sesión).

**La línea base** es el `make-check.log` de la apertura (lanzado a las 21:47, reloj de la máquina):

    3862 passed, 6 xfailed in 2138.53s (0:35:38)
    SELLO: make check en verde sobre el arbol 910ac2317b9c030bf1e34832f580b1b7175393e7
    DURACION de make check: 2374 s en total; por paso (s): test 2141, knowledge 222, types 2, state 2, lint 1, contracts 1, sellar 1, contrato 1, config 1, desellar 1
    PICO DE MEMORIA de make check: 580 MiB en `test` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 556 MiB)

Paso `knowledge` 222 s, paso `test` 2.141 s, total 2.374 s, pico 580 MiB. **No es una medida en
reposo**: mientras corría trabajaban a la vez el subagente `auditor-encargo` y las medidas de solo
lectura de la 0.0 (git de lectura y tres guiones pequeños). Por eso sale más larga que el último
desglose que cita el encargo (129 s, 1.399 s y 1.532 s, del `make check` del revisor de
`trabajo/xdist-make-check`, `docs/state/HISTORIA.md`). La comparación de F5 se hace contra esta línea
base y contra aquel desglose, y dice en qué condiciones corrió cada uno. No son puerta.

## Fase 0

P-C.md se leyó entero antes de empezar (935 líneas, en dos lecturas): sus §1 a §5 y «Lo que solo se
sabrá midiendo». Es una propuesta sin ejecutar: nada de lo que dice de git se da aquí por medido
hasta que esta rama lo mide.

### 0.0 · Afirmaciones del consultor

| # | Afirmación | Veredicto | Evidencia (medida en esta sesión) |
|---|---|---|---|
| 1 | La base | CIERTA | «La base, comprobada al abrir», arriba: `main` = `origin/main` = 1c336557; el tag F40a sobre 2d56826c = `main^1`, en origin; la CI de `main` `completed`/`success`; ninguna otra rama. |
| 2 | Cuatro procesos por protegido rastreado e intacto, más cuatro fijos por directorio | CIERTA (con el matiz del auditor) | Leído en `src/botsito/comun/historial.py:211-253` y MEDIDO con un espía de `subprocess.run` sobre la función de hoy en el repo real: `data/manifests` 84 = 4 + 4·20 (`rev-parse` 42, `log` 21, `ls-files` 1, `hash-object` 20); `knowledge/corpus/transcripciones` 124 = 4 + 4·30; `knowledge/corpus/fotogramas` 96 = 4 + 4·23. Matiz: son cuatro si el fichero además existe en el árbol de trabajo, y tres si falta o está modificado en HEAD. El bucle recorre lo que el log ve añadido y está rastreado. |
| 3 | Solo la llama `Historial.modificaciones`, cinco veces; `scripts/` no; ningún test parchea `_git`, cuenta procesos ni enumera las funciones públicas | CIERTA (matiz: cinco si las fases anteriores pasan) | Grep: en `src/` solo `src/botsito/validation/knowledge.py:276-278`; las cinco llamadas en `:757`, `:868`, `:920`, `:947` y `:976` (antes hay retornos tempranos, `:765-766`, si la evidencia no es evaluable). En `scripts/`, ninguna (tampoco en `scripts/git-hooks/`). En `tests/`, ningún `setattr` ni `mock.patch` sobre `historial`, ningún `call_count`, ningún `dir(historial)` ni `__all__` del módulo. |
| 4 | 1.030 protegidos (753, 204, 20, 30, 23) | CIERTA | `git ls-files -z` de las cinco rutas, literales, con el criterio de `_es_protegido`: `knowledge/evidence` 756 rastreados y 753 protegidos; `knowledge/feedback` 205 / 204; `data/manifests` 21 / 20; `knowledge/corpus/transcripciones` 30 / 30; `knowledge/corpus/fotogramas` 23 / 23. Total, 1.030. |
| 5 | La validación entera corre tres veces en un `make check`, y cinco tests de `tests/contract/` llaman a la función por su cuenta | CIERTA (matiz del auditor) | `Makefile:59-60` y `:82` (paso `knowledge`); `tests/conftest.py:58-74` (`validacion_del_repo`, de sesión); `tests/unit/test_citas_supersedidas.py:246-256` (`knowledge.validar(repo)` sin compartir: corta en G1, `knowledge.py:1073-1079`, pero después de las cinco llamadas de historial). Los cinco: `test_evidence_history.py:136-141`, `test_feedback_history.py:169-175`, `test_data_manifest_history.py:65-70`, `test_transcripcion_history.py:52-57` y `test_fotogramas_history.py:52-57`. |
| 6 | El hook `pre-commit` no usa `comun/historial.py`; `modificaciones_preparadas` solo la llaman los tests | CIERTA | `scripts/git-hooks/pre-commit:62` (`git diff --cached --name-status` y `awk`); ninguna mención a `historial` ni a `botsito` salvo el sello. `modificaciones_preparadas` solo aparece en los cinco `test_*_history.py`. El auditor anota que su docstring (`historial.py:259`) dice «para el hook pre-commit», y ya no es verdad; esta rama no lo toca (para el consultor, abajo). |
| 7 | `test_historial_sin_git.py` prohíbe importar en `validation/` funciones de `comun.historial` fuera de `Historial`; las constantes sí se importan | CIERTA | `tests/unit/test_historial_sin_git.py:215-249`: decide qué es constante por `name.isupper()` (`:230`), y prohíbe también el módulo entero y `subprocess`. |
| 8 | La CI clona con `fetch-depth: 0`; un clon superficial da «no evaluable» | CIERTA | `.github/workflows/ci.yml:22`; `historial.py:139-141` y `:211-212`; `test_feedback_history.py:132-152`. |
| 9 | `.gitattributes` con `* text=auto eol=lf`; el `core.autocrlf` de la máquina | CIERTA | `.gitattributes`, segunda línea. `git config --show-origin --get-all core.autocrlf` → `file:C:/Program Files/Git/etc/gitconfig true` (sistema) y `file:.git/config false` (local). `git --version` → 2.55.0.windows.5. La guardia no negó la consulta. |
| 10 | Ninguna ruta rastreada con espacios ni no ASCII en los cinco directorios | CIERTA | El mismo `git ls-files -z` de 0.0.4: en cada uno de los cinco, 0 rutas con espacio, con un carácter no ASCII, con `"` o con `\`. |
| 11 | La hoja de ruta, en «Carril: guardias y deuda», no nombra este arreglo | CIERTA | `docs/plan/HOJA-DE-RUTA.md`, desde `## Carril: guardias y deuda` hasta `## Carril: material reservado`: A.5 y G.1 a G.9. Ninguna nombra `knowledge validate`, el historial en lote ni `modificaciones_en_historial`. G.4 y G.2 hablan de la duración de `make check` y de `pytest-xdist`, no de esto. No hay nada que llevar a la orden de cierre. |
| 12 | La guardia admite solo una lista cerrada de variables de entorno, y `BOTSITO_EQUIVALENCIA_REAL` no está; deja `uv run pytest tests/contract/historial_real.py -s`; pytest recoge el fichero por su ruta y no en la corrida normal | CIERTA (la recogida por ruta, medida en F3) | `.claude/hooks/guardia.py:3217-3230` (`NOMBRES_DE_ENTORNO`: `PYTHONUTF8`, `PYTHONIOENCODING`, `BOTSITO_ALLOW_MAIN`, `S`, `W`, `R`, `d` y `n`). La decisión de la guardia se midió pasando el comando por JSON a `.claude/hooks/guardia.py` (el de `main`), sin ejecutarlo: con `uv run pytest tests/contract/historial_real.py -s` sale con 0 (lo deja); con el control `BOTSITO_EQUIVALENCIA_REAL=1 uv run pytest …` sale con 2 y «el nombre de entorno `BOTSITO_EQUIVALENCIA_REAL` no esta en la lista cerrada». `pyproject.toml` no define `python_files` (por defecto, `test_*.py` y `*_test.py`), y `guardia.py:2854-2859` no lee una ruta bajo `tests/`. Que pytest recoja el fichero por su ruta se mide en F3, cuando exista. |
| 13 | `git log -m` y la simplificación de historia, con una rama descartada por `merge -s ours` | MEDIDO: P-C se equivoca con este git | Abajo. |

#### 0.0.13 · `git log -m` NO simplifica la historia en este git

Medido con `tests/contract/test_historial_en_lote.py::test_0_0_13_log_m_no_poda_la_rama_descartada_por_merge_ours`,
lanzado con `-s`. El repo: main da de alta EV; una rama da de alta EV2; main avanza; `merge -s ours`
descarta la rama, y EV2 no llega nunca a HEAD (`ls-files` no lo tiene). Con git 2.55.0.windows.5:

- `git log -- EV2` → nada: sin `-m`, la simplificación poda la rama descartada.
- `git log -m -- EV2` → el merge y el alta de la rama; `git log -m --diff-filter=A --no-renames -- EV2`
  → el alta de la rama.
- `git log -m --name-only --diff-filter=A --no-renames -- knowledge/evidence` → EV2 y EV, y con
  `--full-history` la MISMA salida, línea a línea; `git log --full-history -- EV2` da lo mismo que
  `git log -m -- EV2`.
- La función de hoy: `['borrado o renombrado: <EV2>']`.

Con `-m`, este git recorre todos los padres de cada merge: el log de un fichero y el del directorio
recorren el MISMO grafo entero, en el mismo orden, y solo cambia lo que imprimen. Tres consecuencias:

1. **Lo que afirma el sintético.** El hallazgo de hoy es «borrado o renombrado» para un fichero que
   nunca estuvo en HEAD. El test lo afirma así cuando el git en el que corre no poda con `-m`, y
   afirma `[]` cuando poda. Las dos expectativas van escritas, porque la documentación instalada de
   git (`RelNotes`, `rev-list-options.adoc`) no dice nada de `-m` y la simplificación, y la CI de
   Linux corre otro git. Que la función de hoy dé ese hallazgo no se corrige aquí: va para el
   consultor en «Lo que no se pudo medir o decidir».
2. **P-C §3.1.2 no se sostiene.** Dice que no pone `--full-history` porque «añadiría ficheros que el
   `log` actual no ve (p. ej. añadidos en una rama descartada con `merge -s ours`)». En este git, el
   log actual ya los ve, y `--full-history` no añade nada.
3. **P-C §3.2, segunda duda, y §5, filas 3, 5 y 7** suponían que el log del fichero y el del
   directorio podían recorrer historias distintas. Con este git recorren la misma. Con otro git que
   sí podara con `-m`, podrían diferir. El lote de F2 se diseña para dar lo mismo en los dos casos
   (abajo, «Lo que la fase 0 decide para F2»).

**Por qué se mide en un test.** La guardia negó montar el repo temporal en un guion suelto. Primero
negó una variable (`BASE=...`, fuera de `NOMBRES_DE_ENTORNO`); propuso «sin esa variable» y se
siguió. Después negó `git init`, «subcomando fuera de la lista cerrada» (`GIT_SUBCOMANDOS`,
`guardia.py:3165-3175`), y el `merge -s ours` lo niega igual (`GIT_MERGE_ESTRATEGIAS`, vacía,
`guardia.py:3181-3183`). La forma que proponía («el guion, con la herramienta Write, y su ejecucion
en OTRA llamada») era la que ya se estaba usando, y no admite esos dos subcomandos. La única vía que
la guardia admite para un repo temporal es la suite de `tests/` (`guardia.py:2818-2859`: «La suite
de `tests/` es codigo revisado y corre con la guarda del holdout»), y es también donde el encargo
pone este sintético (F1). El test entra en el commit de la fase 0, y F1 lo amplía. Se declara como
negativa sin forma alternativa utilizable, para que el consultor juzgue si este uso de `tests/` vale
como medida de fase 0. No se reescribió ningún comando para que la guardia no lo viera.

### El auditor (`auditor-encargo`)

28 afirmaciones: 23 correctas, 0 incorrectas y 5 con matiz. Los cinco matices: 0.0.2 (tres
procesos si el fichero falta del árbol o está modificado en HEAD); 0.0.3 (cinco llamadas si las
fases anteriores pasan); 0.0.5 (`test_citas_supersedidas.py` corta en G1, después de las cinco
llamadas); el «None» sin git (sale del `git log` que falla, no de `historial_evaluable`: solo lo
distingue de `[]` el sintético «sin git» de F1); y la enmienda del 2026-11-24, que está en
RUMBO-2026-11.md §4 y desde allí supedita el reparto de §6. Ninguno cambia el encargo. Lo que el repo
pide y el encargo no dice, y lo que hace la rama con cada cosa:

| # | Qué | Qué hace la rama |
|---|---|---|
| 1 | Cada commit que añade tests a `test_historial_en_lote.py` cambia el recuento de `Tests Currently Passing` (`src/botsito/cli.py:82-93`); las funciones de `historial_real.py` no cuentan | Se actualiza en cada commit, con `state check` antes de cada `make check` |
| 2 | Ningún literal de `src/` puede contener «intacto» ni «commits con Fuente» fuera de un docstring o de `.ok(...)` (`tests/unit/test_historial_sin_git.py:123-160`) | El lote no lleva esas palabras en ningún literal |
| 3 | El contrato de literales (`tests/contract/test_no_business_literals.py`) prohíbe 2000, 0,5 y los demás valores de su lista en `src/` | El lote no usa ninguno |
| 4 | import-linter: `comun` no importa otra capa | El lote solo usa la biblioteca estándar |
| 5 | mypy strict y ruff cubren `tests/`, también `historial_real.py`; PLW1514 (`encoding=`) | Se pasan los dos antes de cada `make check`; los CRLF se escriben con `write_bytes` |
| 6 | `tests/README.md` dice «`make check` ejecuta todo», y con `historial_real.py` deja de ser cierto; ese README está fuera de alcance | Para la orden de cierre |
| 7 | La línea de Technical Debt solo sale si está PAGADA con evidencia (`docs/state/README.md`); las otras lecturas de git de la validación siguen | «Para la orden de cierre» propondrá la sustitución, con su texto |
| 8 | `knowledge validate` comprueba los ids citados en todo `docs/**`: los ids sintéticos de los tests no se citan en el informe | El informe nombra los ficheros sintéticos como EV, EV2 y EV3 |
| 9 | Una salida de `historial_real.py -s` no puede caer en el repo sin seguir | Las salidas se copian al informe a mano; nada escribe en el repo |
| 10 | F4: la instalación editable del venv apunta al `src` real, así que en el clon hay que usar su propio `.venv` y comprobar `botsito.comun.historial.__file__` | Se hará así en F4 |
| 11 | `_git` lo usan la puerta del holdout y otros | `_git` no se toca: el lote añade funciones privadas nuevas |
| 12 | El test intermitente conocido (`test_guardia_falsos_positivos`) choca con la PARADA «un test intermitente» | Si falla en un `make check` de la noche, se para (el encargo no lo exime) |
| 13 | En `fix/`, la CI no llega al paso `knowledge`: el lote solo se ejercita en el paso `test` | Así se dirá en F6 |
| 14 | Inspeccionar a mano un repo sintético con `knowledge/feedback/` o `knowledge/cases/` lo niega la guardia | Los sintéticos se miran solo por sus tests |
| 15 | Un mutante que solo para la última puerta no prueba la aserción | F4 apunta qué aserción cae con cada rotura |
| 16 | PROJECT_STATE: tope de 25.000 bytes, y una ruta citada en él tiene que existir | PROJECT_STATE no nombra `historial_real.py` |

Las dos sospechas sin medir del auditor se recogen en F5: la primera ronda de la referencia corre
con la caché de git en frío; y en Windows, `git` puede pasar por un lanzador y ser dos procesos del
sistema (el criterio (f) cuenta llamadas a `subprocess.run`, como el test de P-C).

### Lo que la guardia negó en la fase 0

Ninguna negativa fue una PARADA: en las cinco primeras, la guardia propuso la forma y se siguió.

1. `date; date -u` en una sola llamada → «una llamada por ejecutable»: se siguió.
2. `sys.path.insert(...)` en un guion de medida → «sin cargarlo» desde una ruta calculada: el guion
   importa `botsito` sin tocar `sys.path`.
3. `git ls-files` con la ruta en una variable → «rutas LITERALES»: el guion lleva las cinco rutas
   escritas.
4. `BASE=...` en un guion de bash → «sin esa variable»: rutas literales.
5. Un ayudante `git(*args)` de Python con los argumentos por parámetro → cada llamada a git, literal.
6. `git init` (y `merge -s`) en un guion suelto: sin forma alternativa utilizable; se midió en
   `tests/` (0.0.13, arriba).

### Lo que la fase 0 decide para F2

**P-C §3.1.5**, el primer commit tomado del log del directorio cuando hay una sola alta propia y es
la última entrada, es exacto con este git (los dos logs recorren el mismo grafo). Con un git que
podara con `-m` no lo sería: en un alta doble en dos ramas, con el árbol del directorio igual al del
padre 2 y el fichero igual en los dos padres, el log del fichero sigue el padre 1 y el del
directorio el 2, y cada uno ve un alta distinta. Tampoco lo sería con fechas de committer
desordenadas. El lote decide el primer commit de un fichero solo si el resultado es el mismo con los
dos comportamientos de git:

1. en el log del directorio con `--full-history` (que no poda en ningún git), el fichero se crea una
   sola vez, en un commit que no es merge (un merge que lo lista como añadido respecto a TODOS sus
   padres lo crea él);
2. el log del directorio de la referencia da esa misma alta como su única entrada no merge, y la
   última;
3. el fichero está en HEAD;
4. cada merge que lo lista, y todos sus descendientes, tienen fecha de committer posterior a la del
   alta. git imprime por fecha, así que el alta sale la última también en el log del fichero.

Si algo no cuadra, ese fichero se pregunta uno a uno, como hoy. Para seguir en siete procesos por
directorio con las dos consultas nuevas (el log con `--full-history` y el grafo con sus fechas,
`log --topo-order --format=%H %ct %P HEAD`), el lote hace dos cambios frente a P-C. Las dos
preguntas de `historial_evaluable` van en un solo `rev-parse`, y si la respuesta no es la esperada
se pregunta como siempre. Y el blob de HEAD sale del mismo `cat-file --batch-check` que el del alta
(`HEAD:<ruta>`), en vez de un `ls-tree`.

**Medido antes de escribirlo**, con un prototipo de solo lectura sobre el repo real (fuera del repo,
sin imprimir ningún sha ni contenido): con esa regla, el lote decide los 1.030 ficheros, 753 + 204 +
20 + 30 + 23, y ninguno cae al camino fichero a fichero. El grafo real tiene 1.743 commits, 192 merges
y 1.934 aristas; en ninguna el hijo tiene fecha anterior a la del padre, y en 22 la tienen igual.

### Exposiciones de la fase 0

La fila de HOLDOUT-EXPOSICIONES del 2026-12-04 (escrita a las 21:40, antes del primer `make check`)
declara cada `make check` (el M1 de marzo y de junio de 2026 para calentar, por recuento) y lo que la
rama ejecuta sobre el repo real: tests sueltos y las funciones de historial, que leen lo mismo que el
paso `knowledge`. La del 2026-12-05 se escribe antes del `make check` del commit de la fase 0, que
pasará de la medianoche. Ningún fotograma, transcripción ni libro; nada de
`knowledge/cases/holdout/**`.

**Sin PARADA de fase 0**: ninguna afirmación FALSA cambia el encargo, y P-C se pudo leer. La rama
sigue con F1.

El `make check` del commit de la fase 0 (`916c84f5`), en reposo (sin nada más corriendo), sirve de
segunda referencia «antes» para F5: `3863 passed, 6 xfailed`; `DURACION de make check: 1790 s en
total; por paso (s): test 1577, knowledge 207, …`; `PICO DE MEMORIA … 581 MiB`.

## F1 · La referencia y los sintéticos, antes que el lote

**El código.** En `src/botsito/comun/historial.py`, el cuerpo de `modificaciones_en_historial` pasa
sin cambios a `modificaciones_en_historial_por_fichero`, la referencia, que se queda como red. La
función pública la llama, así que este commit no cambia ningún comportamiento. La firma pública y sus
llamadores no cambian.

**Los sintéticos**, en `tests/contract/test_historial_en_lote.py`: 27 funciones de test y 36 casos
con los parámetros. Cada uno afirma dos cosas. `_ambas` comprueba que la referencia y la función
pública dan lo mismo, orden y `None` incluidos, y el test fija el hallazgo que da la función de hoy.
En F1 la pública todavía es la referencia; en F2 pasa a ser el lote y los hallazgos no se tocan.

| Caso del encargo | Test | Hallazgo de hoy |
|---|---|---|
| sin cambios | `test_sin_cambios` | `[]` |
| los no protegidos (README y `_*.yaml`) | `test_los_no_protegidos_readme_y_guion_bajo` (y un `.txt`; cambiados, regenerados, en el árbol y borrados) | `[]` |
| modificar | `test_modificar` | «modificado desde <alta>» |
| modificar y volver al contenido original | `test_modificar_y_volver_al_contenido_original` | `[]` |
| borrar | `test_borrar` | «borrado o renombrado» |
| renombrar | `test_renombrar` (y después editar el renombrado) | «borrado o renombrado» del viejo; después, además, «modificado desde <commit del renombre>» del nuevo |
| modificar solo en el árbol de trabajo | `test_modificar_solo_en_el_arbol_de_trabajo` (también estadiado) | «modificado en el arbol de trabajo» |
| un merge que trae el protegido | `test_merge_que_trae_el_protegido[padre 1 / padre 2]` | `[]` |
| un merge que lo cambia en una rama | `test_merge_que_cambia_el_protegido_en_una_rama[padre 1 / padre 2]` | «modificado desde <alta>» |
| una edición escondida en un merge | `test_edicion_escondida_en_un_merge` | «modificado desde <alta>» |
| un alta escondida en un merge | `test_alta_escondida_en_un_merge` (y después retocada y borrada) | `[]`; «modificado desde <el merge>»; «borrado o renombrado» |
| alta doble en la historia lineal | `test_alta_doble_en_la_historia_lineal[mismo contenido / distinto]` | `[]` / «modificado desde <la primera alta>» |
| alta doble en dos ramas, con los dos órdenes de padres | `test_alta_doble_en_dos_ramas[a padre 1 / b padre 1]` | `[]`, y tras retocar, «modificado desde <alta de a>» en los dos órdenes (este git no poda con `-m`; con uno que podara, la del padre 1: el test lleva las dos) |
| el `merge -s ours` de 0.0.13 | `test_0_0_13_log_m_no_poda_la_rama_descartada_por_merge_ours` | «borrado o renombrado» del fichero de la rama descartada (con un git que podara con `-m`, `[]`) |
| añadir y retocar en el mismo commit | `test_anadir_y_retocar_en_el_mismo_commit` | `[]` |
| añadir y retocar en el siguiente | `test_anadir_y_retocar_en_el_commit_siguiente` | «modificado desde <alta>» |
| un fichero en el índice que aún no está en HEAD | `test_un_fichero_en_el_indice_que_no_esta_en_head` (uno nuevo estadiado; y uno borrado en HEAD que vuelve al índice con otro contenido) | `[]`; «modificado en el arbol de trabajo» |
| fechas de committer desordenadas | `test_fechas_de_committer_desordenadas` (y `test_fechas_de_committer_iguales`) | «modificado desde <el merge 1>»: la referencia toma como primer commit un MERGE, porque git imprime el alta antes que él; con fechas iguales, «modificado desde <alta>» |
| clon superficial | `test_clon_superficial_no_es_evaluable` | `None` |
| sin git | `test_sin_git` | `None` |
| proyecto anidado en otro repo | `test_proyecto_anidado_en_otro_repo_no_es_evaluable` | `None` |
| CRLF en el árbol en los tres modos de P-C | `test_crlf_en_el_arbol_de_trabajo[gitattributes_lf / autocrlf_true / autocrlf_false]` | el mismo contenido con CRLF: `[]`, `[]` y «modificado en el arbol de trabajo»; un cambio de verdad con CRLF: «modificado en el arbol de trabajo» en los tres |
| una ruta con espacio y acento | `test_ruta_con_espacio_y_acento` | `[]`; «modificado en el arbol de trabajo»; «modificado desde <alta>» |
| una ruta que git entrecomilla | `test_ruta_que_git_entrecomilla` | `[]` (ver abajo) |
| muchas rutas | `test_muchas_rutas` | los tres hallazgos, uno de cada clase |
| los otros cuatro directorios | `test_los_otros_cuatro_directorios[feedback / manifiestos / transcripciones / fotogramas]` (con README, un `_*.yaml` y un fichero de otro directorio) | `[]`; «modificado en el arbol de trabajo»; «modificado desde <alta>» |

**Se montaron todos los casos.** Tres decisiones de cómo:

- **La ruta que git entrecomilla.** NTFS no admite una comilla doble en un nombre, así que el fichero
  entra solo en el índice (`update-index --cacheinfo`) y se commitea sin fichero en el árbol. git
  para Windows también lo negaba («Invalid path»: el primer intento se saltó con ese motivo) hasta
  poner `core.protectNTFS=false` en el repo temporal. Medido: la ruta sale entrecomillada en el log
  (empieza por `"`), y `_es_protegido` no la reconoce, porque no empieza por
  `knowledge/evidence/`. La función de hoy no mira ese fichero; va para el consultor, abajo.
- **Las fechas.** Cada llamada a git de estos tests lleva fecha de autor y de committer propia y
  creciente (`_RELOJ`, en formato `@<segundos> +0000`). git imprime el log por fecha, y con la hora
  real dos commits del mismo segundo podían cambiar de orden de una corrida a otra; habría sido un
  test intermitente. Los dos casos de fechas las ponen a mano y comprueban que se aplicaron.
- **Muchas rutas.** Con 200 ficheros, como P-C (600), el test tardó 116 s (medido con
  `--durations`): la referencia pregunta cuatro veces por fichero y en F1 corre dos veces por
  comprobación. Queda con 90 rutas de 170 caracteres y una sola comprobación: el `cat-file` del lote
  recibe dos líneas por fichero, 34.920 caracteres, por encima de los 32.767 de la línea de comandos
  de Windows, y el test lo afirma. Que ninguna ruta vaya por la línea de comandos lo afirma en F2 un
  espía de los procesos. Tarda 24 s en F1.

**Criterio (b) en F1:** los cinco tests de historial de `tests/contract/` y
`tests/unit/test_historial_sin_git.py`, sin editarlos, con los sintéticos: `66 passed in 353.09s`,
ninguno saltado (casi todo el tiempo es la validación entera del repo real que piden los que ya
existían). mypy (los 332 ficheros) y ruff, en verde.

El `make check` del commit de F1 (`8b6ea3aa`): `3898 passed, 6 xfailed`; `DURACION de make check:
2259 s en total; por paso (s): test 2074, knowledge 179, …`; `PICO DE MEMORIA … 576 MiB`. El paso
test tardó unos 500 s más que en la fase 0, y los sintéticos solo explican unos 100: la duración
de un `make check` en esta máquina varía cientos de segundos de una corrida a otra (F5).

## F2 · El lote

**El código** (`src/botsito/comun/historial.py`). La función pública pide a git en lote; sus
funciones nuevas son privadas: `_git_con_entrada`, `_no_evaluable`, `_rastreados`,
`_entradas_del_log`, `_grafo`, `_origen_o_motivo` y `_objetos`. `_git` no cambia, ni
`historial_evaluable`, ni ninguna otra función que usen la puerta del holdout u otros módulos. La
referencia solo cambia de forma: el cuerpo de su bucle pasa, sin cambios, a
`_violacion_de_un_fichero` (un `return` donde había un `continue`), que el lote usa para los ficheros
que no decide. Por directorio, siete procesos:

1. `rev-parse --is-shallow-repository --show-toplevel`: las dos preguntas de `historial_evaluable`
   en un proceso y con la misma comparación de la raíz. Si la respuesta no es dos líneas con la
   primera `true` o `false`, pregunta `historial_evaluable` (y sin git, eso es lo que pasa).
2. `log -m --format=%x01%H --name-only --diff-filter=A --no-renames -- <dir>`: el log de la
   referencia con una cabecera por commit. Las rutas de `anadidos` salen de las mismas líneas, con
   el mismo `strip` y el mismo `_es_protegido`. Si falla, `None`, como la referencia.
3. `ls-files -- <dir>`, como la referencia.
4. El mismo log con `--full-history`, que no poda ninguna rama en ningún git. Solo sirve para
   detectar: no añade ninguna ruta a `anadidos`.
5. `log --topo-order --format=%H %ct %P HEAD`: los padres y la fecha de committer de cada commit, y
   la fecha más antigua entre los descendientes de cada uno.
6. `cat-file --batch-check` por la entrada estándar, en bytes: `<alta>:<ruta>` y `HEAD:<ruta>` de
   cada fichero decidido. Sustituye a los dos `rev-parse` de `_blob`, y `missing` vale `None`. Una
   línea que no sea `<sha> <tipo> <tamaño>` ni `<nombre> missing`, o un número de líneas distinto,
   hace caer a la referencia entera.
7. `hash-object --stdin-paths` por la entrada estándar, en bytes, para los ficheros que hay que
   mirar en el árbol (los mismos que la referencia hashearía con un veredicto posible). Si falla o
   responde a medias, se hashea uno a uno, como la referencia.

Un fichero se decide en lote solo con las cuatro condiciones de la fase 0 («Lo que la fase 0 decide
para F2»): una sola creación en todo el historial, en un commit que no es merge; el log del
directorio da esa misma alta como única entrada no merge, y la última; el fichero está en HEAD; y
cada merge que lo lista, y todos sus descendientes, tienen fecha posterior a la del alta. Si no,
ese fichero se pregunta uno a uno. Si falla el log con `--full-history`, el grafo o `cat-file`, la
respuesta es la de la referencia entera.

**Los sintéticos de F1, ahora contra el lote**, sin tocar ningún hallazgo esperado: `36 passed`.
Ninguna diferencia entre la referencia y el lote.

**Los tests de F2** (9 funciones y 12 casos más), en el mismo fichero:

| Test | Qué afirma |
|---|---|
| `test_lote_siete_procesos_y_ninguna_ruta_por_la_linea_de_comandos` | con los tres hallazgos a la vez, el lote da lo de la referencia en 7 procesos, y ningún argumento de ninguno acaba en `.yaml` |
| `test_muchas_rutas_en_siete_procesos` | las 90 rutas largas en 7 procesos, y ninguna línea de comandos pasa de 200 caracteres |
| `test_un_fichero_dudoso_se_pregunta_uno_a_uno` | un alta doble se pregunta uno a uno (7 + 4 procesos) y da lo de la referencia |
| `test_no_evaluable_en_un_proceso_cae_a_historial_evaluable` | el `rev-parse` doble que falla → pregunta `historial_evaluable`, una vez |
| `test_log_completo_o_grafo_que_fallan_caen_a_la_referencia_entera[--full-history / --topo-order]` | → la referencia entera, una vez |
| `test_cat_file_con_otra_respuesta_cae_a_la_referencia_entera[una linea menos / una que no se entiende / falla]` | → la referencia entera, una vez |
| `test_hash_object_que_falla_a_medias_pregunta_uno_a_uno[a medias / falla]` | → `hash-object -- <ruta>` de los dos ficheros del árbol, en orden |
| `test_blob_de_origen_ausente_da_lo_mismo_que_la_referencia_sin_el` | sin el blob del alta (forzado en `cat-file` para el lote y en `_blob` para la referencia), ninguno de los dos afirma nada del fichero |
| `test_el_lote_y_la_referencia_coinciden_en_el_repo_real[manifiestos / transcripciones / fotogramas]` | F3, abajo |

El encargo pedía también la caída de «ls-tree que falla». El lote no usa `ls-tree` (punto 4 de P-C,
abajo), así que ese test no aplica; en su lugar está la caída de cada comando que sí usa. Dos tests
de F2 se corrigieron antes del primer commit, y en los dos el fallo estaba en el test. El de muchas
rutas pasaba de los 260 caracteres de ruta de Windows por el nombre de su carpeta temporal, y ahora
usa una corta. Al de un fichero dudoso le faltaba un proceso porque el alta repetida tenía otro
contenido y la referencia salía antes del `hash-object`; ahora el alta repetida es igual.

**El fichero entero**: `48 passed in 82.14s`; el más lento, `test_muchas_rutas` (12,9 s).

### Las decisiones de P-C, una por una

| P-C | Decisión | Aquí | Por qué |
|---|---|---|---|
| §3.1.1 | `historial_evaluable` (2 procesos) | Se sostiene lo que decide; CAMBIA la forma: un `rev-parse` con las dos preguntas, y `historial_evaluable` si la respuesta no es la esperada | Para dejar sitio a las dos consultas nuevas sin pasar de 7 |
| §3.1.2 | el log del directorio sin `--full-history`, porque este añadiría ficheros que el log actual no ve | El log de `anadidos` es el mismo (se sostiene); el PORQUÉ es falso en este git (0.0.13: con `-m` no poda, y `--full-history` no añade nada). El lote añade el log con `--full-history`, solo para detectar | 0.0.13 |
| §3.1.3 | `ls-files` | Se sostiene | — |
| §3.1.4 | `ls-tree -r -z HEAD` para el blob de HEAD | CAMBIA: el blob de HEAD sale del mismo `cat-file` (`HEAD:<ruta>`) | Un proceso menos, y un fichero que no está en HEAD (`missing`) se pregunta uno a uno |
| §3.1.5 | el primer commit del log del directorio, si hay una sola alta propia y es la última entrada | En este git es exacto: con `-m`, el log del fichero y el del directorio recorren el mismo grafo en el mismo orden. CAMBIA: se añaden las condiciones 1, 3 y 4 | Con un git que podara con `-m`, el alta doble en dos ramas y las fechas desordenadas darían otro primer commit (fase 0). La CI de Linux corre otro git |
| §3.1.6 | `cat-file --batch-check` por la entrada estándar en bytes | Se sostiene, con la lectura estricta de cada línea | — |
| §3.1.7 | `hash-object --stdin-paths`, uno a uno si falla a medias | Se sostiene | — |
| §3 (código) | `not ruta.startswith('"')` para mandar uno a uno las rutas entrecomilladas | NO se pone: es código muerto | Medido en F1: una ruta entrecomillada empieza por `"` y `_es_protegido` ya la descarta; nunca llega a `anadidos` |
| §3.2, 1 | ¿filtra `hash-object --stdin-paths` como `hash-object -- <ruta>`? | MEDIDO: sí, en los tres modos de CRLF (`test_crlf_en_el_arbol_de_trabajo`, el lote igual a la referencia) | — |
| §3.2, 2 | ¿cuántos ficheros reales caen uno a uno? | MEDIDO: ninguno (F3, criterio f) | — |
| §4 | el test de equivalencia con `BOTSITO_EQUIVALENCIA_REAL` | La variable no vale (0.0.12); lo largo va en `historial_real.py`, por su ruta | Encargo, F3 |
| §4 | muchas rutas: 600 | 90 (34.920 caracteres de entrada al `cat-file`) | 200 tardaban 116 s (F1) |
| §5, 1-10 | renombrados; rutas raras; orden y simplificación; `-m`; fechas sesgadas; CRLF; altas dobles; línea de comandos; `None`; `hash-object` a mitad | Cada fila tiene su sintético o su test de caída, en verde contra el lote. El «residual declarado» de la fila 3 lo cubre la condición 1 | Tablas de F1 y F2 |

Lo que P-C da por cifras sin medir (unos 4.250 procesos por validación, unos 16.900 por `make
check`, «≈ 490» después) no se da aquí por medido. Lo medido está en F2, F3 y F5.

## F3 · El historial real, sin variable de entorno

`tests/contract/historial_real.py` no empieza por `test_`. **Medido** (0.0.12): con la
configuración del repo, `uv run pytest --collect-only -q tests/contract` lista
`test_historial_en_lote.py` y no lista `historial_real.py`; lanzado por su ruta, pytest lo recoge y
lo ejecuta, y la guardia lo dejó lanzar (con `-s` y con `-k`). No hizo falta ningún marcador ni
tocar `pyproject.toml`. mypy y ruff lo cubren, como a todo `tests/`.

`uv run pytest tests/contract/historial_real.py -s -k "test_a_ or test_f_"` (161 s) y
`-k primer_commit` (56 s), en esta máquina:

    (a) knowledge/evidence: referencia 0 hallazgos, lote 0
    (a) knowledge/feedback: referencia 0 hallazgos, lote 0
    (a) data/manifests: referencia 0 hallazgos, lote 0
    (a) knowledge/corpus/transcripciones: referencia 0 hallazgos, lote 0
    (a) knowledge/corpus/fotogramas: referencia 0 hallazgos, lote 0
    (a) knowledge/evidence: 753 primeros commits decididos por el lote, 0 distintos de los de la referencia
    (a) knowledge/feedback: 204 primeros commits decididos por el lote, 0 distintos de los de la referencia
    (a) data/manifests: 20 primeros commits decididos por el lote, 0 distintos de los de la referencia
    (a) knowledge/corpus/transcripciones: 30 primeros commits decididos por el lote, 0 distintos de los de la referencia
    (a) knowledge/corpus/fotogramas: 23 primeros commits decididos por el lote, 0 distintos de los de la referencia
    (f) knowledge/evidence: 7 procesos; caen al camino fichero a fichero 0, por clase {}
    (f) knowledge/feedback: 7 procesos; caen al camino fichero a fichero 0, por clase {}
    (f) data/manifests: 7 procesos; caen al camino fichero a fichero 0, por clase {}
    (f) knowledge/corpus/transcripciones: 7 procesos; caen al camino fichero a fichero 0, por clase {}
    (f) knowledge/corpus/fotogramas: 7 procesos; caen al camino fichero a fichero 0, por clase {}

El historial real no tiene hoy ningún hallazgo, así que el criterio (a) compara dos listas vacías.
Por eso se añadió la segunda comprobación: para cada uno de los 1.030 ficheros, el primer commit
que elige el lote es el último del `log -m --diff-filter=A -- <ruta>` de la referencia, el que
saldría en un «modificado desde». Los 1.030 coinciden.

Y, para siempre, en `test_historial_en_lote.py`:
`test_el_lote_y_la_referencia_coinciden_en_el_repo_real`, con los tres directorios pequeños
(manifiestos, transcripciones y fotogramas: 4 + 4·73 + 3·4 = 304 procesos de la referencia y 21 del
lote en cada `make check`).

## F5 · El tiempo

`uv run pytest tests/contract/historial_real.py -s -k cronometro` (462 s): tres rondas seguidas, la
referencia y después el lote sobre los cinco directorios, sin nada más corriendo en la sesión:

    (e) ronda 1: referencia 145.47 s, lote 2.23 s, lote/referencia 0.015
    (e) ronda 2: referencia 158.95 s, lote 2.54 s, lote/referencia 0.016
    (e) ronda 3: referencia 149.92 s, lote 2.24 s, lote/referencia 0.015

Las nueve cifras: 145,47 / 2,23 / 0,015; 158,95 / 2,54 / 0,016; 149,92 / 2,24 / 0,015. La sospecha
del auditor (la primera ronda de la referencia con la caché de git en frío) no se ve: la ronda 1 de
la referencia es la más rápida de las tres.

## Estado

EN CURSO: fase 0, F1, F2, F3 y la medida de F5 hechas; falta el `make check` de este commit (la
medida «después»), F4 y F6.
