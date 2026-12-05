# VALIDAR-EN-LOTE · modificaciones_en_historial pide a git en lote

> PLANTILLA: informe de la rama `trabajo/validar-en-lote`. Estado: LISTA PARA REVISIÓN, NO CERRADA
> (el estado, también al final). La base, la 0.0, el auditor, la línea base, cada fase con lo
> medido, el criterio punto por punto, las tres mutaciones, las desviaciones respecto a P-C, lo que
> no se pudo medir o decidir, «Para la orden de cierre», el encargo punto por punto y el informe del
> revisor con lo que se hizo con cada hallazgo.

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

**Los tests de F2** (9 funciones y 15 casos más, con los tres de F3; después del revisor entraron
6 funciones y 10 casos más, abajo), en el mismo fichero:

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

**El fichero entero**, antes de añadir los tres casos de F3: `48 passed in 82.14s`; el más lento,
`test_muchas_rutas` (12,9 s). Con F3, `51 passed in 92.27s`.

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
(manifiestos, transcripciones y fotogramas: 4·73 + 3·4 = 304 procesos de la referencia, los 84 +
124 + 96 de 0.0.2, y 21 del lote en cada `make check`).

## F5 · El tiempo

`uv run pytest tests/contract/historial_real.py -s -k cronometro` (462 s): tres rondas seguidas, la
referencia y después el lote sobre los cinco directorios, sin nada más corriendo en la sesión:

    (e) ronda 1: referencia 145.47 s, lote 2.23 s, lote/referencia 0.015
    (e) ronda 2: referencia 158.95 s, lote 2.54 s, lote/referencia 0.016
    (e) ronda 3: referencia 149.92 s, lote 2.24 s, lote/referencia 0.015

Las nueve cifras: 145,47 / 2,23 / 0,015; 158,95 / 2,54 / 0,016; 149,92 / 2,24 / 0,015. La sospecha
del auditor (la primera ronda de la referencia con la caché de git en frío) no se ve: la ronda 1 de
la referencia es la más rápida de las tres.

**El `make check` del commit de F2, F3 y F5** (`b3d532a8`), lanzado sin nada más corriendo en la
sesión, es la medida «después»:

    3913 passed, 6 xfailed in 1365.23s (0:22:45)
    SELLO: make check en verde sobre el arbol e8f90932886abfa91f7a38f00bc693144ad1ff4e
    DURACION de make check: 1394 s en total; por paso (s): test 1367, knowledge 22, types 1, state 1, contracts 1, contrato 1, desellar 0, sellar 0, config 0, lint 0
    PICO DE MEMORIA de make check: 575 MiB en `test` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 552 MiB)

| `make check` | Condiciones | knowledge (s) | test (s) | total (s) | pico (MiB) |
|---|---|---|---|---|---|
| último desglose antes de la rama (revisor de `trabajo/xdist-make-check`, HISTORIA) | otra rama, otro día | 129 | 1.399 | 1.532 | — |
| apertura (`51c59c50`), la línea base | con el auditor y la 0.0 corriendo a la vez | 222 | 2.141 | 2.374 | 580 |
| fase 0 (`916c84f5`) | en reposo | 207 | 1.577 | 1.790 | 581 |
| F1 (`8b6ea3aa`), todavía con la referencia | en reposo | 179 | 2.074 | 2.259 | 576 |
| F2-F5 (`b3d532a8`), con el lote | en reposo | **22** | **1.367** | **1.394** | 575 |

El paso `knowledge` baja de 179-222 s a 22 s: es casi todo el historial de los cinco directorios, que
el lote hace en unos 2,3 s. El paso test baja aunque lleva unos 90 s de tests nuevos (51 casos), por
dos cosas: la validación entera que corre dos veces dentro (la fixture de sesión y
`test_citas_supersedidas.py`) y los cinco tests de historial sobre el repo real ya van en lote. Las
cifras del paso test varían cientos de segundos de una corrida a otra en esta máquina (1.577 frente
a 2.074 entre la fase 0 y F1, con 90 s de tests de diferencia). No son puerta, y no se atribuye al
lote ninguna cifra concreta del paso test. El pico de memoria no cambia.

## F4 · Mutación, en un clon desechable

`git worktree add --detach C:/cm/lote HEAD` (en `b3d532a8`, ruta corta). Antes, en el repo real:
`git status --short` vacío, ramas `main` y `trabajo/validar-en-lote`, 187 tags y un solo worktree.
En el clon, `uv run` creó su propio `.venv` (instaló 27 paquetes de la caché, sin red), y un guion de
la carpeta de trabajo lanzado desde el clon imprimió
`C:\cm\lote\src\botsito\comun\historial.py`: los tests importaban el código del clon, no el del
repo real (aviso 10 del auditor). La guardia dejó lanzar pytest en el clon, porque los tests son los
mismos que en el árbol de la rama. En cada corrida, `test_historial_en_lote.py` y los cinco tests de
historial de `tests/contract/`. Sin mutar: `74 passed`. Cada rotura se hizo con Edit sobre el
`historial.py` del clon y se deshizo con `git checkout -- src/botsito/comun/historial.py` en el clon.
Un Edit falló una vez, porque el fichero había cambiado con la restauración; esa corrida fue sobre el
código sin mutar y dio `74 passed`, lo que confirmó la restauración.

| Rotura | Cómo | En rojo | La aserción que cae |
|---|---|---|---|
| 1. No compara el blob de HEAD con el del primer commit | se quita la rama `elif blob_origen and blob_origen != blob_head` | **23** (18 de los sintéticos y 5 de los que ya existían: `test_evidence_history.py` ×3, `test_feedback_history.py` ×1, `test_data_manifest_history.py` ×1) | `_ambas` en `test_modificar`: la referencia da «modificado desde <alta>», el lote «modificado en el arbol de trabajo» |
| 2. No hashea el árbol de trabajo | `a_hashear` nunca se llena | **17** (16 de los sintéticos y `test_evidence_history.py::test_modificar_se_detecta_en_indice_e_historial`) | `_ambas` en `test_modificar_solo_en_el_arbol_de_trabajo`: la referencia da «modificado en el arbol de trabajo», el lote `[]` |
| 3. Acepta un fichero con más de una creación en vez de mandarlo uno a uno | en `_origen_o_motivo`, con más de una creación devuelve la primera que lista | **4** (`test_alta_doble_en_la_historia_lineal[distinto]`, `test_alta_doble_en_dos_ramas[a padre 1]` y `[b padre 1]`, `test_un_fichero_dudoso_se_pregunta_uno_a_uno`) | `_ambas`: en la lineal, la referencia da «modificado desde <primera alta>» y el lote `[]`; en las dos ramas, el «modificado desde» lleva otro commit |

Las tres rompen al menos un test, y en las tres cae la comparación con la referencia, no solo un
recuento de procesos. No hizo falta escribir ningún test. Al terminar: `git worktree remove --force
C:/cm/lote` (el `--force`, por el `.venv` que el clon generó y no está en git) y `git worktree
prune`. Después, `git worktree list` da solo el repo real; `git status --short` sigue vacío, con las
mismas dos ramas y 187 tags. En `C:/cm` quedan solo los ficheros de ramas anteriores, sin tocar.

## El criterio, punto por punto

| | Criterio (escrito antes de medir) | Resultado | Dónde |
|---|---|---|---|
| (a) | equivalencia en el historial real, los cinco directorios, elemento a elemento | **CUMPLE**: la misma lista en los cinco (hoy, vacía), y los 1.030 primeros commits del lote iguales a los de la referencia | F3 |
| (b) | los tests que ya existen pasan sin editarlos | **CUMPLE**: los cinco de historial de `tests/contract/` y `tests/unit/test_historial_sin_git.py`, sin tocar, en verde con la referencia (F1: `66 passed`) y con el lote (`make check` de `b3d532a8`: `3913 passed`; y `74 passed` en el clon) | F1, F2, F4 |
| (c) | los sintéticos, cada caso dos veces, con el hallazgo fijado en F1 | **CUMPLE**: los 36 casos de F1, fijados con la función de hoy, pasan contra el lote sin cambiar ningún hallazgo | F1, F2 |
| (d) | tres roturas del lote, cada una con un test en rojo | **CUMPLE**: 23, 17 y 4 | F4 |
| (e) | tres rondas, el lote como mucho la mitad que la referencia en las tres | **CUMPLE**: 0,015, 0,016 y 0,015 | F5 |
| (f) | procesos por directorio en el historial real: 7 si ninguno cae; como mucho 12 | **CUMPLE**: 7 en los cinco; ningún fichero cae | F3 |

Lo que se informa y no es puerta (duraciones y pico): en la tabla de F5.

## Lo que la guardia negó después de la fase 0

Todas con la forma que proponía la guardia, o quitando lo que nombraba; ninguna fue una PARADA:

1. Dos veces, `date` o `botsito state check` detrás de otro ejecutable en la misma llamada → «una
   llamada por ejecutable»: se siguió.
2. `git add …` y `botsito state check` en la misma llamada → lo mismo.
3. `pytest -o addopts=""` («`pytest -o` cambia su configuracion») → la misma corrida sin `-o`, con
   la línea del recuento filtrada con `grep`.

## Lo que no se pudo medir o decidir

Para el consultor. Nada de esto se corrigió en la rama: el lote reproduce la función de hoy.

1. **Un alta en una rama descartada con `merge -s ours` da «borrado o renombrado»** (0.0.13). Con
   este git, `log -m` no poda la rama descartada y la función de hoy da ese hallazgo para un fichero
   que nunca estuvo en HEAD. ¿Es lo que se quiere? Hoy ninguna rama se descarta así, pero un
   `merge -s ours` en el ritual dispararía la guardia.
2. **Depende del git.** Con un git que podara con `-m`, la función de hoy daría `[]` en ese caso y
   otro primer commit en el alta doble en dos ramas. Los dos sintéticos llevan las dos
   expectativas, pero la CI de Linux corre con `-q` y no imprime cuál se tomó: no se sabe cómo se
   comporta su git, solo que el lote y la referencia coinciden también allí (F6).
3. **Un fichero protegido con una comilla doble, una barra invertida o un carácter de control en el
   nombre no se vigila**: git lo entrecomilla, y la ruta entrecomillada no pasa `_es_protegido`.
   NTFS no admite esos nombres en disco, pero un índice sí (F1, con `core.protectNTFS=false`), y en
   Linux sí se pueden crear.
4. **Un fichero borrado en HEAD que vuelve al índice con otro contenido** da «modificado en el arbol
   de trabajo», no «borrado o renombrado».
5. **Con fechas de committer desordenadas, la referencia toma un MERGE como primer commit**, y el
   mensaje nombra ese merge (F1). El lote lo reproduce, preguntando ese fichero uno a uno.
6. **0.0.13 se midió en `tests/`**, porque la guardia niega `git init` y `merge -s` en un guion
   suelto y la forma que propone no los admite (fase 0). Si el consultor no da por buena esa vía
   para una medida de fase 0, el test sigue siendo el sintético que el encargo pide en F1.
7. **El docstring de `modificaciones_preparadas`** (`historial.py`) dice «para el hook pre-commit»,
   y el hook no la usa (0.0.6, auditor). No se tocó.
8. **`tests/README.md` dice que `make check` ejecuta todo**, y `historial_real.py` queda fuera a
   propósito. Los README están fuera de alcance; va a la orden de cierre.
9. **Las duraciones del paso test** varían cientos de segundos entre corridas (F5): la ganancia del
   paso test no se puede fijar con un solo `make check` por lado.
10. **El criterio (f) cuenta llamadas a `subprocess.run`**, como el encargo y P-C. Si en Windows
    `git` pasa por un lanzador, el sistema ve más procesos; no se midió (sospecha del auditor).
11. **El uso del plan** al abrir: 78 % semanal a las 19:52 del 2026-12-04, antes del cierre de F40a
    (dato de Aleks, en el encargo); al entregar: pendiente de Aleks.
12. **Un fichero protegido con `*`, `?` o `[` en el nombre** (revisor, B3): la consulta por fichero
    de la referencia lee la ruta como patrón. Si otro fichero que casa se dio de alta antes, toma
    ese commit como primero; el blob de la ruta literal no existe allí, y la referencia no afirma
    nada del fichero aunque se modifique (`test_ruta_con_comodin_de_pathspec`). El lote lo reproduce,
    preguntando esas rutas uno a uno. Hoy no hay ninguna en los cinco directorios (el revisor contó
    0 con `[][*?]`). ¿Es lo que se quiere?
13. **La configuración de git cambia la referencia, no el lote**: con `log.follow=true`, el log por
    fichero de la referencia seguiría los renombres. Medido en esta máquina:
    `git config --show-origin --get-all log.follow` y `log.diffMerges` salen con 1 (sin valor). La
    CI corre sin configuración propia. Al revisor se lo negó `solo_lectura.py`; la sesión lo midió
    con el mismo comando que 0.0.9.
14. **Un objeto que falta** (un clon parcial, un objeto perdido; revisor, B1): `cat-file` comprueba
    que el objeto exista y el `rev-parse <rev>:<ruta>` de la referencia no. Desde el arreglo, el
    lote pregunta ese fichero uno a uno. En el repo real no falta ninguno de los 2.060 que pide (el
    alta y HEAD de 1.030 ficheros): la corrida de (f) después del arreglo da 7 procesos en cada
    directorio, así que ningún fichero cayó uno a uno («Lo que se hizo con los hallazgos del
    revisor»).

## Para la orden de cierre

1. **Technical Debt.** La línea que sale de PROJECT_STATE.md (161 bytes con su salto):

       - `knowledge validate` recorre el historial de git en cada llamada (el paso `knowledge` y la fixture): perfilarlo, sin medir en esta rama (XDIST-MAKE-CHECK.md).

   Está pagada en lo que pesaba: el historial de los cinco directorios, medido en F3 y F5. Las otras
   lecturas de git de la validación siguen, y el encargo las deja para otra rama, así que, según
   `docs/state/README.md`, la línea no sale sin más: se SUSTITUYE por esta (174 bytes, saldo +13):

       - `knowledge validate` lee aún git fuera del lote (libros, retirados, meses, anclas, trailers) y corre entera otra vez en `test_citas_supersedidas.py` (VALIDAR-EN-LOTE.md).

   Si el consultor prefiere que no quede deuda escrita para eso, la línea sale entera (saldo −161).
2. **La excepción a RUMBO-2026-11.md §6**: esta rama de infraestructura va detrás de
   `trabajo/f17-corrida-historial` sin dos de fidelidad de por medio, por decisión de Aleks del
   2026-12-03 (encargo). El registro del cierre lo dice, para que la cuenta de §6 empiece de nuevo
   después.
3. **La hoja de ruta**: ninguna entrada nombra este arreglo (0.0.11). No hay nada que marcar.
4. **`tests/README.md`** («`make check` ejecuta todo»): para la rama que toque los README, con una
   línea que nombre `tests/contract/historial_real.py` y cómo se lanza.
5. **Lo de «Lo que no se pudo medir o decidir»**, puntos 1 a 3, para que el consultor decida si
   abre deuda o ambigüedad de proceso.

## F6 · La CI de Linux

`git push origin trabajo/validar-en-lote:refs/heads/fix/validar-en-lote` (sin negativa). Run
`47487754990`, sobre `b3d532a8`. La espera fue un `sleep` en segundo plano, y después una sola
consulta (`gh run view 47487754990 --json …`): `completed`, `failure`. Del log del fallo:

    FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo - AssertionError: assert 1 == 0
    ERROR: PROJECT_STATE declara la rama 'trabajo/validar-en-lote'; la rama actual es 'fix/validar-en-lote'
    1 failed, 3815 passed, 103 skipped in 326.15s (0:05:26)

Un solo fallo, el aceptado (por el nombre `fix/`). Como `make` para en el paso `test`, en Linux no
corrió el paso `knowledge` (aviso 13 del auditor): allí el lote se ejercitó en el paso test (los
sintéticos, el repo real en tres directorios, los cinco tests de historial y las dos validaciones
enteras), no en `botsito knowledge validate`. Como referencia, la última CI de `main` (run
`47466824901`, sobre 1c336557): `3764 passed, 104 skipped in 391.38s` y `DURACION de make check: 432
s en total; por paso (s): test 392, knowledge 30, …`. En la rama hay 51 casos más (los de
`test_historial_en_lote.py`) y el paso test tardó 65 s menos. El skipped de menos es
`tests/unit/test_contrato_rama.py:245`, que en `main` se salta porque allí no hay `contrato.yaml`
(medido comparando las líneas `SKIPPED` de los dos logs).

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama` y copiar el encargo tal cual | Hecho | `51c59c50`; `docs/encargos/trabajo-validar-en-lote.md` |
| 2 | Tramo «Carril: guardias y deuda»; tag F40b sin crear | Hecho | `contrato.yaml`; `git tag -l` sin cambios (187) |
| 3 | La excepción a RUMBO §6, hasta «Para la orden de cierre» | Hecho | «Para la orden de cierre», punto 2 |
| 4 | De noche: solo las PARADAS de abajo; nunca cerrar | Hecho | Ninguna PARADA; la rama no se cierra |
| 5 | La base comprobada con git y sus sha apuntados | Hecho | «La base, comprobada al abrir» |
| 6 | Contrato de riesgo medio con sus rutas | Hecho de otra forma | `contrato.yaml`. `rutas_protegidas` es MÁS amplio que la lista literal de «QUÉ NO CAMBIA»: añade `tests/conftest.py`, `uv.lock`, `data/`, `docs/adr/`, `mql5/`, `tools/` y `XDIST-MAKE-CHECK.md`, que el encargo protege por «sin ADR», «MetaTrader», «data\f17\» e «informes cerrados». `contrato.yaml` va también en las permitidas: se permite a sí mismo |
| 7 | El objetivo: el lote con exactamente los mismos hallazgos, y medir cuánto acorta `make check` | Hecho | Criterio (a) a (f); F5 |
| 8 | Leer P-C entero antes de la fase 0 | Hecho | «Fase 0», primer párrafo |
| 9 | Comprobar cada decisión de P-C §3.1 y cambiar lo que no se sostenga, diciéndolo | Hecho | «Las decisiones de P-C, una por una» |
| 10 | Ningún hallazgo cambia: textos, orden y `None` | Hecho | Los sintéticos de F1 contra el lote; F3; y, tras el revisor, los dos caminos que divergían (B1 y B3), cerrados |
| 11 | La firma pública y quién la llama; `validation/`, `knowledge.py` y `cli.py` sin tocar | Hecho | `git diff --stat main...HEAD`: no aparecen |
| 12 | `scripts/git-hooks/` sin tocar | Hecho | El mismo diff |
| 13 | Los tests que ya existen, sin editarlos; en `tests/` solo se añade | Hecho | El diff de `tests/`: dos ficheros nuevos y nada más |
| 14 | `pyproject.toml`, `Makefile`, `.claude/`, `.github/`, `scripts/`, `knowledge/`, `docs/plan/`, `CLAUDE.md`, runbooks e informes cerrados sin tocar; sin ADR; ni MetaTrader ni `data\f17\` | Hecho | El mismo diff |
| 15 | Lo de fuera de alcance, sin tocar | Hecho | El mismo diff; las otras lecturas de git, para la orden de cierre (punto 1) |
| 16 | El criterio (a) a (f) | Hecho: los seis CUMPLEN | «El criterio, punto por punto» |
| 17 | Las PARADAS | Ninguna | Las negativas de la guardia, con la forma que proponía; la de `git init`, declarada (fase 0, y «Lo que no se pudo», punto 6) |
| 18 | Fase 0 con `fase-cero` y `auditor-encargo` | Hecho | «Fase 0»; «El auditor» |
| 19 | 0.0.1 a 0.0.13, CIERTA, FALSA o MATIZ con evidencia | Hecho | La tabla de la 0.0 y «0.0.13» |
| 20 | La fila de HOLDOUT del día antes del primer `make check`, y la del 2026-12-05 antes del primero de ese día | Hecho | Las dos filas de la rama, escritas a las 21:40 y a las 22:34 del 2026-12-04 |
| 21 | La línea base del `make check` de la apertura | Hecho | «La apertura y la línea base» |
| 22 | La fase 0 en su commit | Hecho | `916c84f5` |
| 23 | F1: un commit sin cambio de comportamiento, con los sintéticos de la lista | Hecho | `8b6ea3aa`; se montaron todos los casos |
| 24 | F2: el lote, las rutas por la entrada estándar en bytes y los tests de cada caída | Hecho de otra forma | Sin `ls-tree`: su caída no aplica, y la sustituye la de cada comando que sí usa el lote. Las que faltaban (revisor, B2), añadidas |
| 25 | F3: `historial_real.py` por su ruta (a y f) y los tres directorios pequeños en `test_historial_en_lote.py` | Hecho, y algo más | Más la comprobación de los 1.030 primeros commits |
| 26 | F4: tres mutaciones en un clon de `git worktree` | Hecho | F4: 23, 17 y 4 tests en rojo, sobre `b3d532a8` |
| 27 | F5: el cronómetro, sus nueve cifras, y un `make check` al final frente a la línea base | Hecho | F5; el `make check` de `b3d532a8` y el del commit final |
| 28 | F6: push como `fix/`, la CI con un solo fallo aceptado, sus números; el revisor después, con su alcance; su informe pegado | Hecho | F6; «Informe del revisor» y lo que se hizo con cada hallazgo |
| 29 | El informe con todas sus partes | Hecho | Este informe |
| 30 | El uso del plan, al abrir y al entregar | Parcial | Al abrir, 78 % (dato de Aleks en el encargo); al entregar, pendiente de Aleks |
| 31 | La frase final | Hecho | Al final |

**Desviaciones declaradas** (cada una con su porqué, en su sección):
- El lote no tiene la composición de procesos de P-C: un `rev-parse` doble, sin `ls-tree`, y con el
  log con `--full-history` y el grafo (F2; «Las decisiones de P-C»).
- Muchas rutas con 90 ficheros y no 600 (F1).
- 0.0.13 se midió en `tests/` (fase 0).
- F2, F3 y F5 van en un solo commit: el encargo pide commit propio solo para la fase 0 y F1, y así la
  medida «después» es el `make check` de ese commit.
- `historial_real.py` lleva una comprobación más de las que pedía el encargo, la de los primeros
  commits (F3).
- El test de 0.0.13 entró con la fase 0, y F1 lo amplió.
- `rutas_protegidas` es más amplio que la lista literal (punto 6).
- Los arreglos del revisor (B1, B2, B3, B4 y B7) van en el commit final, con el informe. La CI de ese
  commit se lanza después de commitearlo, y su número y resultado van en el mensaje de entrega a
  Aleks: no pueden ir dentro del propio commit.

## Informe del revisor (subagente `revisor`, 2026-12-05), tal cual

Lanzado tras la CI de `b3d532a8`, con el informe estadiado. Pegado entero; no cita ningún tramo no
citable.

> ## Informe del revisor · trabajo/validar-en-lote · 2026-12-05
>
> Revisado: los commits hasta b3d532a8 y el árbol estadiado (solo cambia `docs/validation/VALIDAR-EN-LOTE.md`). Base: `git merge-base main HEAD` = 1c336557.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 0 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | A1 | menor | Una errata de cuenta. La expresión «4 + 4·73 + 3·4» da 308, no 304. Los 304 medidos (84 + 124 + 96, en 0.0.2) son 4·73 + 3·4: sobra el «4 +» del principio. | `VALIDAR-EN-LOTE.md:400`; `:63` |
> | A2 | menor | Mal contados los casos. El informe dice «9 funciones y 12 casos más» en F2 y «(48 casos)» en F5. El fichero tiene 36 funciones y 51 casos: 27 funciones y 36 casos de F1, más 9 funciones y 15 casos de F2. Los dos `make check` lo confirman: 3898 → 3913, o sea +15. F6 ya dice 51. | `VALIDAR-EN-LOTE.md:322`, `:433`, `:278`, `:419`, `:561`; `grep -c '^def test_'` da 36 en la rama y 27 en 8b6ea3aa |
>
> Comprobado sin hallazgos:
> - **Contrato.** `uv run python scripts/contrato_rama.py` (exit 0) dice: «CONTRATO: 9 ficheros dentro del contrato de trabajo/validar-en-lote (riesgo medio, artefacto docs/validation/VALIDAR-EN-LOTE.md, tramo 'Carril: guardias y deuda', 2 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-05 para trabajo/validar-en-lote, estadiada».
> - **`make check`.** No lo lancé porque escribe. La evidencia es `make-check.log`:
>   - `:13`: mypy sin problemas en 333 ficheros.
>   - `:108`: `3913 passed, 6 xfailed`.
>   - `:132`: SELLO sobre el árbol e8f90932…, que es `git rev-parse b3d532a8^{tree}`.
>   - `:134`: PICO DE MEMORIA 575 MiB.
> - **`uv run pytest tests/contract/historial_real.py -s`.** Lo lancé yo: `16 passed in 427.58s`.
>   - (a): 0 hallazgos en la referencia y en el lote en los cinco directorios; los primeros commits que decide el lote (753, 204, 20, 30 y 23) coinciden todos con los de la referencia (0 distintos).
>   - (f): 7 procesos en cada directorio, ninguno cae al camino fichero a fichero.
>   - (e): referencia y lote en tres rondas, 92,43 / 1,50 s (0,016), 91,02 / 1,52 s (0,017) y 89,84 / 1,53 s (0,017).
>   - Después, `git status --short` sigue igual. Solo escribió en `.pytest_cache/`, que está ignorado.
> - **Trailers `Fuente:`.** No aplican: ningún commit de la rama toca `knowledge/spec` ni `knowledge/cases` (el `git log` sale vacío).
> - **Holdout y material.** No toca `knowledge/cases/holdout/**`. Hay filas de 2026-12-04 (21:40) y de 2026-12-05 (escrita el 12-04 a las 22:34, antes del `make check` que pasó de la medianoche); las dos nombran la rama y declaran por recuento. No se leyó ningún libro, fotograma ni transcripción.
> - **Regímenes de cambio.** El diff no toca nada en `knowledge/evidence/`, `knowledge/feedback/`, `data/manifests/`, `knowledge/corpus/transcripciones/`, `knowledge/corpus/fotogramas/` ni `libros.yaml`. No hay feedback nuevo.
> - **Ambigüedades, ADR, las tres guardias de una `cita`, items de evidencia nuevos:** no aplica ninguno.
> - **Informes cerrados.** Ninguno tocado. `HOLDOUT-EXPOSICIONES.md` solo gana dos filas.
> - **Literales.** Ninguna línea añadida en `src/` lleva `# no-negocio:`, `type: ignore` ni `noqa`; el test de literales pasa en el `make check`.
> - **Estado y archivo.** PROJECT_STATE pesa 24.264 bytes; 2302 − 2266 = 36 funciones de test, las del fichero nuevo. HISTORIA solo añade (180/0, «# Archivo 96 … en 1c336557»).
> - **Citas comprobadas contra su fuente:**
>   - HISTORIA:24177-24178: 1532 / 1399 / 129.
>   - `guardia.py:3217-3230`: `NOMBRES_DE_ENTORNO`.
>   - `test_historial_sin_git.py:215-249` y `:230` (`isupper`).
>   - `ci.yml:22` (`fetch-depth: 0`).
>   - `knowledge.py:276-278` y las llamadas en `:757`, `:868`, `:920`, `:947` y `:976`.
>   - `Makefile:60` y `:82`.
> - **Cifras recontadas, todas coinciden:**
>   - 0.0.4: 756/753, 205/204, 20, 30 y 23.
>   - El grafo en 1c336557: 1.743 commits y 192 merges, sin ninguno de 3 padres, luego 1.934 aristas.
>   - PROJECT_STATE en `main`: 24005 bytes.
>   - La línea de Technical Debt que sale: 161 bytes; la que la sustituye: 174.
>   - 187 tags; el worktree de F4 ya no existe.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 5 importa, 2 menor. Requisitos: 38 hechos (más 1 hecho de otra forma, declarado), 2 parciales, 3 no hechos (dos de ellos van después del revisor: pegar este informe y la frase final).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Copiar el encargo en `docs/encargos/` | Hecho | El fichero existe (80 líneas). Si es copia literal del prompt no se puede comprobar. |
> | 2 | Contrato: riesgo medio, tramo, rutas | Hecho | `contrato.yaml:2-41`; `contrato_rama.py` en verde |
> | 3 | Base comprobada y sus sha apuntados | Hecho | `informe:16-28`; `git rev-list` |
> | 4 | Tag F40b no creado | Hecho | `git tag --list 'stable/F40b*'` vacío |
> | 5 | Nunca cierra | Hecho | `ls-remote`: main = 1c336557 |
> | 6 | Excepción a RUMBO §6, llevada a la orden de cierre | Hecho | `informe:12`, `:536-539` |
> | 7 | Mismos textos, mismo orden y el mismo None | Hecho | `historial.py:424`, `:431`, `:444`, `:445` |
> | 8 | Firma pública y llamadores; `validation/`, `knowledge.py` y `cli.py` sin tocar | Hecho | `git diff main --stat` de esas rutas sale vacío |
> | 9 | `scripts/git-hooks` sin tocar | Hecho | Mismo diff |
> | 10 | Tests existentes sin editar; en `tests/` la rama solo añade | Hecho | `git diff main --name-status -- tests/`: dos `A` (153/0 y 756/0); con `--diff-filter=MDRT`, nada |
> | 11 | pyproject, Makefile, `.claude/`, `.github/`, `scripts/`, `knowledge/`, `docs/plan/`, CLAUDE.md, runbooks y ADR sin tocar; ni `mql5/` ni `data/` | Hecho | Diff vacío |
> | 12 | Lo fuera de alcance, sin tocar | Hecho | En `src/` solo cambia `historial.py` |
> | 13 | Leer P-C entero | Hecho | `informe:54`; P-C tiene 935 líneas |
> | 14 | La 0.0, trece puntos | Hecho | `informe:60-74` |
> | 15 | El auditor | Hecho | `informe:119-150` |
> | 16 | Filas de HOLDOUT antes de cada primer `make check` del día, con la hora | Hecho | Diff de `HOLDOUT-EXPOSICIONES.md` |
> | 17 | Línea base de la apertura | Hecho | `informe:38-45`; aquel log ya está sobrescrito |
> | 18 | La fase 0 en su commit | Hecho | 916c84f5 |
> | 19 | F1 sin cambio de comportamiento | Hecho | `git diff 916c84f5 8b6ea3aa -- historial.py`: la pública devuelve la referencia |
> | 20 | F1: los sintéticos de la lista | Hecho | `tests:121-537`; todos montados |
> | 21 | F2: el lote, con rutas por stdin en bytes | Hecho, con el hallazgo B1 | `historial.py:63-78`, `:348-445` |
> | 22 | Los sintéticos de F1 afirman ahora lote = referencia | Hecho | `_ambas` (`tests:102-107`); de F1 a F2 el fichero solo añade (222/0) |
> | 23 | Caída «ls-tree que falla» | Hecho de otra forma, declarado | `informe:336-337` |
> | 24 | Caída «cat-file con otro número de líneas» | Hecho | `tests:666-687` |
> | 25 | Caída «hash-object a medias» | Hecho | `tests:690-707` |
> | 26 | Caída «blob de origen ausente» | Parcial | `tests:710-739`: fuerza la ausencia en las dos funciones a la vez (hallazgo B1) |
> | 27 | Comprobar P-C §3.1, §3.2 y §5 | Hecho | `informe:347-361` |
> | 28 | F3: `historial_real.py` por su ruta, con (a) y (f) | Hecho | Mi corrida: `16 passed`; `pyproject.toml:39` solo fija `testpaths` |
> | 29 | F3: los tres directorios pequeños, para siempre | Hecho | `tests:747-756` |
> | 30 | F4: tres mutaciones en un worktree | Hecho | `informe:440-464`; no se puede reproducir sin escribir |
> | 31 | F5: cronómetro y sus nueve cifras | Hecho | `informe:405-414`; mi corrida da lo mismo en orden de magnitud |
> | 32 | F5: `make check` final frente a la línea base | Hecho | `informe:416-438`; `make-check.log:133-134` |
> | 33 | F6: push a `fix/` y la CI | Hecho | `informe:546-564`; `fix/validar-en-lote` = b3d532a8 en origin |
> | 34 | F6: el revisor después de la CI | Hecho | Este informe |
> | 35 | F6: pegar este informe y qué se hizo con cada hallazgo | No hecho | Va después de este informe |
> | 36 | El criterio, punto por punto | Hecho | `informe:466-477` |
> | 37 | Las desviaciones respecto a P-C | Hecho | `informe:345-364` |
> | 38 | «Lo que no se pudo medir o decidir» | Hecho | `informe:489-521` (no recoge B1 ni B3) |
> | 39 | «Para la orden de cierre», con sus bytes | Hecho | 161 y 174, medidos |
> | 40 | Uso del plan | Hecho | `informe:520-521` |
> | 41 | Una fila de HOLDOUT por cada día con `make check` | Hecho | Filas de 12-04 y 12-05 |
> | 42 | El estado al final | Parcial | `informe:566-568` dice EN CURSO |
> | 43 | Termina con «Rama lista para revisión, NO cerrada.» | No hecho | Va después del revisor |
> | 44 | «El encargo, punto por punto» (E5) | No hecho | Hallazgo B5 |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | B1 | importa | **Hay un camino en el que el lote da MENOS hallazgos que la referencia.** Si `cat-file` responde `missing` para `<alta>:<ruta>`, el lote pone `blob_origen = None`, no da veredicto y no hashea el árbol. Un `missing` en HEAD sí manda el fichero al camino uno a uno; uno en el origen no. La referencia lee ese blob con `rev-parse --verify -q`, que no comprueba que el objeto exista: devuelve el sha de la entrada del árbol. Así, si al repositorio le falta el blob del alta (un clon parcial sin red, o un objeto perdido), la referencia sigue comparando y puede dar «modificado desde» o «modificado en el arbol de trabajo», y el lote no dice nada de ese fichero. El test del blob ausente fuerza la ausencia en las dos funciones a la vez, y git no se comporta así; su docstring dice que la referencia «no afirma nada» cuando git no encuentra el blob, y no es lo que hace `rev-parse`. En un clon completo no pasa: mi corrida da 1.030 decididos y 0 distintos. Lo cerraría tratar un origen `missing` como un HEAD `missing`: preguntar ese fichero uno a uno. | `historial.py:339-340`, `:430-435`; la referencia en `:184-186` y `:498-505`. `git rev-parse --verify -q 0123456789abcdef0123456789abcdef01234567` imprime el sha con exit 0; `echo 0123…4567 \| git cat-file --batch-check` responde `0123…4567 missing`. `git-rev-parse.html:585-595`: «If you want to make sure that the output actually names an object in your object database … add the ^{type} peeling operator». `tests/contract/test_historial_en_lote.py:710-739` (docstring en `:713-714`). |
> | B2 | importa | **Tres caídas sin su test.** (1) `_grafo` devuelve None ante una línea que no entiende, y eso cae a la referencia entera, pero ningún test le da una línea así: el test del grafo solo hace que `_git` devuelva None. (2) El `KeyError` («un commit fuera del grafo») manda el fichero al camino uno a uno, y ningún test lo provoca. (3) De `_no_evaluable` solo se prueba que el `rev-parse` doble falle; no la respuesta de dos líneas con la primera distinta de `true`/`false`. El commit de F2 dice que los tests cubren «cada caida a la referencia». | `historial.py:266-267` → `:403-405`; `:319-320` → `:427-429`; `:228-229`. `tests:650-663` (`falla` devuelve None); `tests:632-635`. Grep de `_grafo\|fuera del grafo` en `tests/`: ninguna coincidencia. Cuerpo de b3d532a8. |
> | B3 | importa | **Una divergencia que el informe no declara.** La consulta por fichero de la referencia (`log … -- <ruta>`) lee la ruta como patrón de pathspec; el lote decide con las rutas literales del log del directorio. Si un fichero protegido lleva `[`, `*` o `?` en el nombre y otro fichero que casa con el patrón se dio de alta antes, la referencia toma como origen el alta de ese otro fichero. Como `rev-parse <origen>:<ruta>` es literal, sale None y la referencia calla; el lote, con su alta correcta, sí puede informar. Es el lote quien da MÁS, no menos, pero no son «EXACTAMENTE los mismos hallazgos», y ningún sintético lo cubre. Hoy hay 0 rutas así. La 0.0.10 contó espacios, no ASCII, `"` y `\`, no comodines. Va para el consultor, como la ruta entrecomillada. | `git log -m --format=%h --diff-filter=A --no-renames -- 'PROJECT_STAT[E].md'` da `0b432445` (el corchete casa con PROJECT_STATE.md); `git rev-parse --verify -q 'HEAD:PROJECT_STAT[E].md'` sale con exit 1. `historial.py:491-497` frente a `:385-386` y `:408`. `git ls-files` de los cinco directorios con `grep -c '[][*?]'` da 0. `informe:71`, `:501-504`. |
> | B4 | importa | **Una excepción nueva de mypy, sin declarar.** El encargo pide que mypy pase «sin excepciones nuevas», sin limitarlo a `src/`. Entra un `# type: ignore[arg-type]` en un fichero que mypy strict cubre, y el informe no lo dice. En `src/` no entra ninguna, y en `tests/` ya hay otras 44 (es práctica de la casa). | `tests/contract/historial_real.py:119`; encargo `:75`; grep de «type: ignore» en el informe: ninguna coincidencia; `make-check.log:13` |
> | B5 | importa | **Falta la tabla «El encargo, punto por punto».** La pide la skill `entregar-rama` antes del revisor. Lo único con ese nombre en el informe es «El criterio, punto por punto». | Grep: solo `informe:466`; `.claude/skills/entregar-rama/SKILL.md:46-50`, `:107` |
> | B6 | menor | El informe llegó al revisor sin terminar: la cabecera sigue con «PLANTILLA … Estado: EN CURSO» y `## Estado` dice EN CURSO. La skill pide lanzar el revisor «con el informe ya terminado» y un `## Estado` sin «EN CURSO». | `informe:3-6`, `:566-568`; `SKILL.md:63-65`, `:86` |
> | B7 | menor | Los tests de la ruta con acento y de CRLF solo comparan resultados (`_ambas`), no cuentan procesos. Si `cat-file` o `hash-object --stdin-paths` fallaran con esas rutas, el lote caería al camino uno a uno y los tests seguirían en verde. El resultado seguiría siendo correcto; lo que no está probado es el «MEDIDO: sí» de §3.2.1, que solo vale si `--stdin-paths` llegó a responder. Los dos tests de los siete procesos usan rutas ASCII. | `tests:435-460`, `:589-606`; `informe:357` |
>
> Lo que el encargo pide que mire el revisor, punto por punto:
> 1. **¿Puede el lote dar menos hallazgos?** He recorrido cada camino:
>    - el `rev-parse` doble aplica la misma regla que `historial_evaluable` y cae a ella si responde algo raro;
>    - `log is None` devuelve None, igual que la referencia;
>    - las rutas salen de las mismas líneas, con el mismo `strip` y el mismo `_es_protegido`;
>    - lo no rastreado da «borrado o renombrado» en los dos;
>    - un fichero sin decidir, o fuera de HEAD, va al camino uno a uno;
>    - con las condiciones de `_origen_o_motivo`, el alta elegida es `commits[-1]` tanto en un git que poda con `-m` como en uno que no, y medido sale 1.030 de 1.030;
>    - el `hash-object` cae a uno por fichero;
>    - el orden es `sorted`.
>
>    El único camino con menos hallazgos es **B1**; **B3** da más.
> 2. **Una caída con su test cada una:** **B2**.
> 3. **Que `tests/` solo añada:** sin hallazgos.
> 4. **Que `validation/` no gane imports:** sin hallazgos (diff vacío; los imports de `historial.py` no cambian).
> 5. **Windows:** que la entrada vaya en bytes queda fijado por el tipo (mypy strict) y por `tests:732`, que hace `entrada.decode`; CRLF y acento tienen su test. Queda **B7**.
> 6. **mypy y literales:** en `src/`, limpio; en `tests/`, **B4**.
> 7. **Cifras de P-C:** sin hallazgos. Las de P-C se le atribuyen a P-C (`informe:266`, `:360`, `:363-364`) y las demás salen de medidas de la rama. El «unos 4.140» de `historial_real.py:8` es la fórmula reconstruida con recuentos medidos, y no está en el informe.
>
> ### Lo que no pude comprobar
> - **B1 de punta a punta.** Habría que quitar un objeto de un repositorio, y eso escribe. Lo demostrado es que `rev-parse` y `cat-file` no comprueban lo mismo (con un sha entero) y lo que dice la documentación.
> - **B3 en un repositorio sintético.** Exige `git init`. Lo demostrado es la mitad: la consulta por fichero lee la ruta como patrón y `rev-parse` la lee literal.
> - **Si alguna prueba hace necesarias las condiciones 1 (el recuento de creaciones) y 4 (las fechas) de `_origen_o_motivo`.** En este git `log -m` da lo mismo que `--full-history` (0.0.13), así que la condición 2 (`historial.py:310-312`), que mira el log real, parece decidir lo mismo y quitar esas dos probablemente no pone nada en rojo aquí. Lo diría una mutación, que escribe. Lo fijaría un test unitario de `_origen_o_motivo` (es una función pura) con entradas de un git que poda.
> - **Las tres mutaciones de F4:** escriben.
> - **`make check`.** No lo lancé porque escribe. El árbol estadiado de ahora (el informe) no está sellado: el commit final necesita su propio `make check`.
> - **Los `make-check.log` de la apertura, de la fase 0 y de F1:** están sobrescritos.
> - **El run de CI 47487754990:** no lo consulté, porque el encargo pide una sola consulta por run y ya está hecha.
> - **Si el encargo es copia literal del prompt original.**
> - **`git config --get log.follow` y `log.diffMerges`:** los niega `solo_lectura.py` («`git config` cambia el repositorio»). No lo rodeé. Con `log.follow=true`, la consulta por fichero de la referencia seguiría los renombres y el lote no.
> - **El docstring de `_git_con_entrada` (`historial.py:66-68`).** Dice que en modo texto la ruta llegaría a git «con un retorno de carro pegado»; es afirmación de P-C, sin medir. Las notas de git 2.8.0 (`RelNotes/2.8.0.adoc:56-61`, `:166-169`) dicen que muchos comandos toleran CRLF, sin nombrar `cat-file` ni `hash-object`.
> - **Las «22 aristas con fecha igual» de la fase 0.**
> - **Mi exposición:** `historial_real.py` lee lo mismo que el paso `knowledge`, y ya lo declara la fila del 2026-12-05; no imprime contenido.
>
> ### Comandos ejecutados
> 1. `git branch --show-current; git merge-base main HEAD; git log --format='%h %s' main..HEAD; git diff --stat main...HEAD; git status --short`
> 2. `git diff main...HEAD -- src/botsito/comun/historial.py`
> 3. `uv run python scripts/contrato_rama.py`
> 4. `git diff main --name-status|--numstat|--diff-filter=MDRT -- tests/`; `git diff main --stat` de las rutas protegidas
> 5. `git diff main...HEAD -- src/ | grep '^\+.*(no-negocio|type: ?ignore|noqa)'` (y lo mismo para `tests/` y para `git diff main -- src/`)
> 6. `git diff main -- src/ | grep '^[+-]\s*(import|from) '`; `git status --short`; `git worktree list`; `git tag --list 'stable/F40b*'`
> 7. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD` de los regímenes y de `docs/validation/`
> 8. `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
> 9. `git diff main...HEAD -- PROJECT_STATE.md`; `wc -c PROJECT_STATE.md`; `git diff --numstat` de HISTORIA
> 10. Intento de `grep … && uv run python -c …`, negado por `guardia.py` (`python -c` detrás de otro comando); no lo reescribí. Lo sustituí por: `grep -n` de la línea de Technical Debt; `grep … | wc -c` (161); `grep 'lee aún git fuera del lote' … | sed 's/^ *//' | wc -c` (174)
> 11. Grep y Read de las citas (HISTORIA, `guardia.py`, `test_historial_sin_git.py`, `ci.yml`, `knowledge.py`, `Makefile`, `pre-commit`, `pyproject.toml`, `docs/state/README.md`, la skill `entregar-rama`)
> 12. `git rev-list --count [--merges|--min-parents=3|--max-parents=0]` sobre 51c59c50, 916c84f5 y 1c336557; `git rev-parse 'b3d532a8^{tree}'`; `git cat-file -s 1c336557:PROJECT_STATE.md`
> 13. `grep -nE 'SELLO|PICO|DURACION|passed|failed|error' make-check.log`; Read de `make-check.log`
> 14. `git diff --numstat 8b6ea3aa b3d532a8 -- tests/contract/test_historial_en_lote.py` (y `grep '^-'`); `git diff 916c84f5 8b6ea3aa -- tests/…` y `-- src/botsito/comun/historial.py`
> 15. `git rev-parse --verify -q 0123456789abcdef0123456789abcdef01234567`; `echo … | git cat-file --batch-check`; Grep en `git-rev-parse.html` y en `RelNotes/2.8.0.adoc`
> 16. `uv run pytest tests/contract/historial_real.py -s`, en segundo plano: `16 passed in 427.58s`
> 17. `git ls-files` de los cinco directorios con `wc -l` y `grep` (protegidos; `[][*?]` da 0); `git tag | wc -l`; `git branch --list`; `git ls-remote --heads origin`
> 18. `git log -m --format=%h --diff-filter=A --no-renames -- 'PROJECT_STAT[E].md'`; `git rev-parse --verify -q 'HEAD:PROJECT_STAT[E].md'`
> 19. `grep -c '^def test_'` en los dos ficheros de tests (y en `8b6ea3aa:`); `git log --format='--- %h%n%B' main..HEAD`
> 20. `git config --get log.follow` y `log.diffMerges`: negado por `solo_lectura.py`
> 21. `git status --short` y `git status --short --ignored -- .pytest_cache`, después de la corrida
>
> Ficheros que cito, en absoluto: `C:\Users\USER\Desktop\Bot v3\src\botsito\comun\historial.py`, `C:\Users\USER\Desktop\Bot v3\tests\contract\test_historial_en_lote.py`, `C:\Users\USER\Desktop\Bot v3\tests\contract\historial_real.py`, `C:\Users\USER\Desktop\Bot v3\docs\validation\VALIDAR-EN-LOTE.md`, `C:\Users\USER\Desktop\Bot v3\.claude\skills\entregar-rama\SKILL.md`, `C:\Program Files\Git\mingw64\share\doc\git-doc\git-rev-parse.html`.

## Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| A1 | menor | Corregido: «4·73 + 3·4 = 304» (F3). |
| A2 | menor | Corregido: F2 dice «9 funciones y 15 casos más», con los tres de F3, y F5 «51 casos»; el `48 passed` de F2 se aclara como anterior a F3. |
| B1 | importa | **Arreglado en el código**: un `missing` del objeto del alta se trata como uno de HEAD, y el fichero se pregunta uno a uno (`historial.py`, la condición `ruta not in blobs or blob_head is None or blob_origen is None`). El test del blob ausente se rehizo: `test_un_blob_que_cat_file_no_encuentra_pregunta_ese_fichero_uno_a_uno[el del alta / el de HEAD]` fuerza el `missing` solo en el `cat-file` del lote, sin tocar la referencia, y afirma que el lote da lo que la referencia («modificado desde») y que ese fichero se preguntó uno a uno. Sin el arreglo, el caso «el del alta» daría `[]`. Va también en «Lo que no se pudo», punto 14. |
| B2 | importa | Añadidos los tres tests: `test_una_linea_del_grafo_que_no_se_entiende_cae_a_la_referencia_entera`, `test_un_commit_fuera_del_grafo_pregunta_el_fichero_uno_a_uno` y `test_una_respuesta_rara_del_rev_parse_doble_pregunta_historial_evaluable`. |
| B3 | importa | **Arreglado en el código**: una ruta con `*`, `?` o `[` (`_COMODINES`) se pregunta uno a uno, como hace la referencia. El sintético `test_ruta_con_comodin_de_pathspec` monta el caso del revisor (`ev-a.yaml` y, después, `ev-[a].yaml` editado): la referencia da `[]`, el lote lo mismo, y esa ruta se pregunta uno a uno. Sin el arreglo, el lote daría «modificado desde <alta de ev-[a]>». El comportamiento de la referencia va al consultor («Lo que no se pudo», punto 12). |
| B4 | importa | Quitado: el envoltorio de `historial_real.py` lleva la firma de `_origen_o_motivo`, sin `type: ignore`. mypy en verde (333 ficheros). La rama no añade ninguna excepción de mypy ni del contrato de literales. |
| B5 | importa | Añadida la tabla «El encargo, punto por punto». Estaba preparada fuera del repo para después del revisor; la skill la pide antes, y llegó tarde. |
| B6 | menor | La cabecera y `## Estado` dicen ya el estado final. Se lanzó el revisor con el informe a falta de su propia sección, de la tabla del encargo y del estado; la skill lo pide terminado. |
| B7 | menor | Añadido `test_rutas_con_acento_y_crlf_van_en_lote`: la ruta con acento y espacio cambiada en el árbol y un fichero con CRLF y el mismo contenido, bajo `* text=auto eol=lf`; el lote da lo de la referencia en 7 procesos, así que `cat-file` y `hash-object --stdin-paths` respondieron sin caer uno a uno. |
| (no pudo) | — | Las condiciones 1 y 4 de `_origen_o_motivo`, que con este git no cambian nada: `test_origen_o_motivo_con_lo_que_daria_un_git_que_poda`, un test unitario de la función pura con cuatro casos (un git que poda: una alta en el directorio y dos en todo el historial; una sola creación con un merge posterior; el merge anterior al alta; el merge que crea el fichero). |
| (no pudo) | — | `log.follow` y `log.diffMerges`: medidos por la sesión, sin valor en esta máquina («Lo que no se pudo», punto 13). |
| (no pudo) | — | El docstring de `_git_con_entrada` ya no afirma lo que haría git con el retorno de carro: dice que en modo texto Python escribiría CRLF, y que en bytes no se depende de cómo lo trate git. |

**Después de los arreglos** (sin volver a lanzar el revisor, como permite la skill): el fichero de
sintéticos, `61 passed in 65.17s` (42 funciones). `historial_real.py -s -k "test_a_ or test_f_ or
primer_commit"`, `15 passed`: la misma lista en los cinco directorios, los 1.030 primeros commits
iguales y 7 procesos por directorio, sin ninguna caída. mypy y ruff en verde. Las mutaciones de F4
se hicieron sobre `b3d532a8`: el arreglo añade dos condiciones de caída y no toca ninguna de las
tres líneas mutadas. El cronómetro no se volvió a lanzar; la corrida del revisor, sobre `b3d532a8`,
da 0,016, 0,017 y 0,017.

## Estado

LISTA PARA REVISIÓN, NO CERRADA. Fase 0 y F1 a F6 hechas; los seis criterios CUMPLEN; ninguna
PARADA. El commit final trae los arreglos del revisor y este informe; su `make check` y su CI van
en el mensaje de entrega.

Rama lista para revisión, NO cerrada.
