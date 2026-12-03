# XDIST-MAKE-CHECK · pytest-xdist en el paso test de make check (G.4)

> PLANTILLA: informe de la rama `trabajo/xdist-make-check`. Estado: EN CURSO (el estado, también al
> final). La base, la apertura, la fase 0 (0.0), las condiciones de medida, la tabla de corridas, las
> líneas DURACION y PICO de cada make check, el criterio punto por punto, lo que negó la guardia, las
> desviaciones y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/xdist-make-check`, abierta el 2026-12-03 desde `main` en 51f33d33 (el commit de estado
sobre el merge ed4f45e2 del tag `stable/F39y-preparacion-sesion-9`). Encargo:
`docs/encargos/trabajo-xdist-make-check.md`. Tramo: «Carril: guardias y deuda» (G.4 de
`docs/plan/HOJA-DE-RUTA.md`). Riesgo: medio. Tag previsto al cerrar: F39z (no se crea en esta rama).

Esta rama no mira material: ningún fotograma ni transcripción.

## La base, comprobada al abrir (2026-12-03)

- `git rev-parse main origin/main` → `51f33d337f44370e3872d722d434f3795992336a` dos veces; `git status
  --short` vacío.
- `git rev-parse "stable/F39y-preparacion-sesion-9^{commit}" main^1` → `ed4f45e2c1bd…` dos veces; la
  última línea `- Tag: ` de HISTORIA es `stable/F39y-preparacion-sesion-9`, y `git ls-remote --tags
  origin` lo da (objeto tag `e51dc7d8…`).
- `gh run view 47146842634 --json headSha,status,conclusion` → `51f33d33…`, `completed`, `success`.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 23485.

## Condiciones de medida

Por decisión de Aleks del 2026-12-03 (encargo, «CONDICIONES DE MEDIDA»): todas las corridas, las
líneas base incluidas, con la laptop en uso normal y sus aplicaciones abiertas. Antes de cada corrida
se apunta la RAM libre con un guion del scratchpad (`ram.py`, `GlobalMemoryStatusEx`): total, libre
(física) y el «commit libre» (memoria comprometida que el sistema aún admite). Nada corre a la vez
que otra cosa.

## Fase 0

### 0.0 · Afirmaciones del consultor

Medidas antes de nada más. Las de la guardia (6, 7 y 8), sin ejecutar el comando: el JSON de la
llamada, escrito con Write en el scratchpad, pasado a `.claude/hooks/guardia.py` con «< fichero»
(`PYTHONUTF8=1 python .claude/hooks/guardia.py < guardia-json/<n>.json`; exit 0 = pasa, exit 2 =
niega). El auditor (`auditor-encargo`) contrastó además el encargo entero: su resumen, en «El encargo
frente al repo».

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | La base | CIERTA | «La base, comprobada al abrir», arriba |
| 2 | Makefile: `$(MEDIR) test -- pytest`; `check:`; `.NOTPARALLEL:` con -j y el sello | CIERTA | `Makefile:50-51`, `:82`, `:7-10` |
| 3 | `addopts = "-q -ra"`; dev sin xdist; uv.lock sin xdist ni execnet; pytest 9.1.1 | CIERTA | `pyproject.toml:21-28`, `:39`; `grep -c "xdist\|execnet" uv.lock` → 0; `uv.lock:899-900` |
| 4 | Dos fixtures de sesión (`repo`, `validacion_del_repo`) y `pytest_configure` instala la guarda | CIERTA | `tests/conftest.py:20-22`, `:58-59`, `:25-26` |
| 5 | ci.yml: `uv sync --locked --group dev`, `make check`, ubuntu-latest, 20 min, main/feature/**/fix/** | CIERTA | `.github/workflows/ci.yml:4`, `:15-16`, `:27-28` |
| 6 | La guardia deja pasar `-n 3 --dist=loadfile --junitxml=<fuera>` y `--dist=each tests/unit/test_guarda_holdout.py`, y niega `--dist loadfile` sin proponer «=» | CIERTA | g6a y g6b: exit 0 (con el junit en la ruta del scratchpad que usará la rama, bajo `AppData\Local\Temp`); g6c: exit 2, «ejecutar `pytest`: loadfile no existe al inspeccionar el comando: no se puede leer», y el «Como reescribirlo» genérico (un guion con Write), sin la forma con «=». `PYTEST_CON_VALOR` lleva `-n` y `--junitxml`, no `--dist` (`guardia.py:2810-2815`) |
| 7 | Pasan `pico_memoria.py ejecutar -- pytest -n 3 --dist=loadfile --junitxml=<fuera>` y `uv add --group dev pytest-xdist` | CIERTA | g7a y g7b: exit 0; también la de la serie, g7c (`ejecutar -- pytest --junitxml=<fuera>/serie.xml`): exit 0 |
| 8 | Con el Makefile cambiado, la guardia no deja ejecutar ningún make | CIERTA (leída; se mide en F3) | `guardia.py:2679-2705` y `:4345-4350` comparan el `hash-object` del Makefile del árbol con el de `main` y niegan con «lo lanza Aleks en su terminal con «!»». Hoy, con el de `main`, g8 (`make check > make-check.log 2>&1`): exit 0. La medida con el Makefile cambiado va en F3, con el mismo JSON |
| 9 | `pico_memoria.py`: `ejecutar` imprime solo PICO y el código, sin segundos; Job Object en Windows y RSS del mayor descendiente en Linux; `informe` imprime UNA línea DURACION | MATIZ | Lo primero, cierto (`scripts/pico_memoria.py:184-187`, `:93-112`, `:11-16`). Pero `informe` imprime DOS líneas: la de DURACION y la de PICO DE MEMORIA (`:163-171`; `tests/unit/test_memoria.py:98-99`). Una línea DURACION, sí |
| 10 | `test_guarda_holdout.py` existe y es el único con `provoca_holdout` | CIERTA | `grep -rln provoca_holdout tests/ --include=*.py` → `tests/conftest.py` (la definición) y `tests/unit/test_guarda_holdout.py` |
| 11 | Los tests que leen el Makefile no fijan la receta de test (test_memoria, test_sello_make_check, test_contrato_rama); nadie lee uv.lock ni las dependencias; la receta nueva los cumple | MATIZ | Las tres comprobaciones, como dice: `test_memoria.py:131-141`, `test_sello_make_check.py:184-192`, `test_contrato_rama.py:249-252`. Pero también leen el Makefile real `test_make_rapido.py:102-113` (el objetivo `rapido` no llega a `sellar` y `types` pasa `--strict` al hook) y `test_guardia_claude.py:1160-1194` (`_makefile_es_el_de_main`, que adapta sus casos si el Makefile cambia). Ninguno fija la receta de `test`. `test_import_contracts.py:111` lee `pyproject.toml`, solo `tool.importlinter`. Nadie lee `uv.lock`. La conclusión se mantiene |
| 12 | `test_contrato_rama.py` tiene un test que se salta sin `contrato.yaml` | CIERTA | `tests/unit/test_contrato_rama.py:243-246`. Nota: las corridas con xdist llevarán además `pyproject.toml` y `uv.lock` cambiados; ningún test depende de eso (punto 11) |
| 13 | DECISIONES-DE-PROCESO: «## Decisions and Rationale» con formato; «NACE AQUI»; ningún test lo lee; knowledge validate comprueba sus ids | CIERTA | `docs/runbooks/DECISIONES-DE-PROCESO.md:22-29`; solo lo nombran dos docstrings (`test_hoja_de_ruta.py:73`, `test_tramos_fuente.py:5`) |
| 14 | Un junit dentro del repo impediría el sello | CIERTA | `scripts/sello_make_check.py:9`, `:100-104`; `.gitignore` no ignora `*.xml` |
| 15 | `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1` | CIERTA | `echo` → `REAP=1` |
| 16 | La noche: «19 ficheros lanzan git y solo `test_no_unexpected_ignored_paths` puede tomar `.git/index.lock`» | MATIZ | **42**, no 19: `grep -rlE` de llamadas directas a git en `tests/` da 42 ficheros (la misma cifra que la fila de HOLDOUT del 2026-12-03, 01:27). Sus `add`, `commit`, `checkout`, `merge` y `reset` van todos contra repos de `tmp_path` (fixtures `repo` propios en 11 ficheros). Contra el repo real, con el objetivo a la vista: el `git status --ignored --porcelain` de `tests/contract/test_repository_integrity.py:126` (fixture `repo` de `conftest.py`) y lecturas en 5 ficheros (`rev-parse`, `show`, `check-ignore`: `test_guardia_claude.py:1166`, `:1347-1351`, `test_guardia_falsos_positivos.py:540`, `test_guardia_ffmpeg.py:462`, `test_guardia_g1.py:923`, `test_visor.py:350`), más lo que lanzan a través de `src/` o de la guardia, que no conté. Lo segundo, CIERTO en las llamadas directas: el único subcomando que toma el `index.lock` sobre el repo real es ese `git status` (en `src/`, `scripts/` y la guardia no hay `status`, `add`, `commit` ni `checkout` sobre el repo; `sello_make_check.py:191` hace `write-tree`, en `sellar`, fuera del paso test) |
| 17 | La RAM total y la libre | DATO | `ram.py`, 2026-12-03 11:49:27: total 16.147 MiB; libre 2.883 MiB (82 % en uso); commit libre 19.341 de 42.771 MiB |
| 18 | faster-whisper (grupo asr), ¿instalado? | DATO | Sí: `uv pip list` → `faster-whisper 1.2.1`, `ctranslate2 4.8.2`; ni `pytest-xdist` ni `execnet` |
| 19 | PROJECT_STATE.md pesa 23.485 bytes (tope 25.000) | CIERTA en `main` | `git cat-file -s main:PROJECT_STATE.md` → 23485; `TOPE_BYTES = 25_000` (`tests/unit/test_project_state.py:21`). Tras la apertura, en la rama: 23.645 (la Current Feature de la rama) |

**Ninguna FALSA**: la fase 0 no cambia el encargo y la rama sigue a F1 sin PARADA (el encargo solo
para tras la 0.0 ante una FALSA que lo cambie; la skill fase-cero para por defecto salvo que el
encargo diga cuándo seguir, y este lo dice con sus PARADAS; declarado).

### El encargo frente al repo (auditor, resumen)

44 afirmaciones comprobadas por el auditor leyendo (sin ejecutar pytest, make, uv ni la guardia): 36
ciertas, 0 falsas, 7 con matiz, 1 dato. Sus matices que no están ya en la tabla de arriba:

- **RUMBO §6** (`docs/plan/RUMBO-2026-11.md:51`, «dos de fidelidad por una de infraestructura»): la
  enmienda del 2026-11-24 (`:39`) lo deja «supeditado» a ADR-0098 y ADR-0099. El encargo cita §6 sin
  ella; no cambia nada de esta rama.
- **La regla del 2026-10-21** (`DECISIONES-DE-PROCESO.md:28`) dice «Si la guardia **o el
  clasificador** niegan…»: el encargo nombra solo la guardia. Se aplica entera.
- **La nota de G.1 sobre cerrar-rama** ya está en la hoja de ruta (`docs/plan/HOJA-DE-RUTA.md:796-798`,
  «que `cerrar-rama` diga que, si la rama cambia el `Makefile`, los `make check` en la rama los lanza
  Aleks con «!»»): en «Para la orden de cierre» va como pendiente que ya existe, no como nota nueva.

Lo que el repo pide y el encargo no recoge (para «Para la orden de cierre» o para el consultor):

1. **G.2 también nombra xdist y la RAM** (`HOJA-DE-RUTA.md:815-817`: «la decisión de `pytest-xdist`
   (G.4) necesita la RAM de la máquina, que dará Aleks»). Esta rama mide la RAM (0.0, 17): la frase de
   G.2 cambia en el cierre junto a la de G.4.
2. **G.4 no se cierra con esta rama**: su «Hecho cuando» abarca todos los huecos de ENTORNO-CODE §0.c
   (`HOJA-DE-RUTA.md:860-869`); el cierre solo toca la parte de xdist.
3. **X-05 de la auditoría profunda** (`docs/validation/AUDITORIA-PROFUNDA-2026-11.md:1279`, «PREGUNTA
   PENDIENTE (Aleks)», «Que a 16 GB el pico o el reaper lo hagan inviable»): esta rama la contesta con
   sus cifras; el informe cerrado se cita, no se edita.
4. **La deuda de los tests que leen el M1 de marzo** ya tiene línea viva (`PROJECT_STATE.md`, Technical
   Debt): la propuesta de «Para la orden de cierre» la amplía en vez de añadir otra.
5. **Una exposición posible sin fila**: el diagnóstico sin rama del 2026-12-02 (el que cita el encargo
   en «De dónde viene») corrió «el paso test en serie, 1.425 s en el repo real», que lee el M1 de marzo y
   calienta con marzo y junio (Technical Debt); en las filas del 2026-12-02 de
   `HOLDOUT-EXPOSICIONES.md` no hay ninguna que lo declare (grep de «xdist», «clon», «en serie»,
   «1.425» y «loadfile»: nada). No es de esta rama ni de esta sesión (su informe está fuera del repo);
   va a la PARADA final para que el consultor decida si entra una fila «escrita tarde» y en qué rama.

## Los make check, con su DURACION y su PICO (copiados al salir)

Todos lanzados por la sesión, con el Makefile de `main` (en serie), con la fila de HOLDOUT del día
estadiada. La RAM libre, la de antes de lanzarlo.

| make check | Commit | RAM libre antes | Tests | DURACION (línea entera) | PICO DE MEMORIA (línea entera) |
|---|---|---|---|---|---|
| C1, la apertura | `8379ff0d` | 2.883 MiB (82 % en uso), 11:49 | 3862 passed, 6 xfailed in 1374.90s | `DURACION de make check: 1497 s en total; por paso (s): test 1376, knowledge 116, state 1, types 1, lint 1, contracts 0, contrato 0, sellar 0, config 0, desellar 0` | PICO DE MEMORIA de make check: 579 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 556 MiB) |
| la fase 0 | `bd073350` | 2.984 MiB (81 %), 12:18 | 3862 passed, 6 xfailed in 1400.08s | `DURACION de make check: 1526 s en total; por paso (s): test 1402, knowledge 119, types 2, state 1, lint 1, contracts 0, contrato 0, sellar 0, config 0, desellar 0` | PICO DE MEMORIA de make check: 581 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 559 MiB) |
| C2 (`pyproject.toml` y `uv.lock` con xdist; Makefile de `main`) | `544f0f77` | 2.931 MiB (81 %), 13:26 | 3862 passed, 6 xfailed in 1659.23s | `DURACION de make check: 1873 s en total; por paso (s): test 1661, knowledge 204, state 2, types 2, lint 1, contracts 1, sellar 1, config 1, contrato 0, desellar 0` | PICO DE MEMORIA de make check: 576 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 554 MiB) |

La de C2 entra en el commit siguiente (no podía citarse en el suyo). Lo que tardó de más C2 (test
1.661 s y knowledge 204 s, frente a 1.376-1.402 y 116-119) queda **sin explicar, medido con la laptop
en uso** (respuesta a la PARADA, punto 3); no se investiga aquí. El make check del commit de la
respuesta (punto 6) y los que sigan con el Makefile de `main` se añaden a esta tabla en el commit que
les siga.

## F1 · La corrida en serie

Sobre `bd073350` (con `contrato.yaml` en el árbol), a las 12:44, RAM libre antes 3.345 MiB (79 % en
uso):

```
uv run python scripts/pico_memoria.py ejecutar -- pytest --junitxml=<scratchpad>/xdist/serie.xml
3862 passed, 6 xfailed in 1404.14s (0:23:24)
PICO DE MEMORIA: 592 MiB (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 569 MiB); codigo de salida 0
```

`git status --porcelain --ignored` antes y después: idénticos (`cmp` → 0). El junit: 3.868 casos,
3.862 passed y 6 xfailed.

## F2 · xdist instalado, Makefile sin tocar

`uv add --group dev pytest-xdist` → «Resolved 49 packages», `+ execnet==2.1.2`, `+ pytest-xdist==3.8.0`
y `~ botsito` (reinstalado). En `pyproject.toml`, una línea en `dev`: `"pytest-xdist>=3.8.0"`. En
`uv.lock`, 26 líneas añadidas: los paquetes `execnet` y `pytest-xdist`, las dos referencias en
`botsito`, y **dos wheels de `grimp` 3.16 para cp314 en macOS** que `uv` añadió al volver a resolver
(no las pidió nada de la rama; no cambian lo que se instala en Windows ni en la CI, que es cp312).
`faster-whisper` 1.2.1 y `ctranslate2` 4.8.2 siguen instalados (0.0, 18): no hubo que reponer el
grupo `asr`.

### La corrida 1 con `-n 3 --dist=loadfile`

A las 13:09, RAM libre antes 3.927 MiB (75 % en uso):

```
uv run python scripts/pico_memoria.py ejecutar -- pytest -n 3 --dist=loadfile --junitxml=<scratchpad>/xdist/n3-1.xml
3862 passed, 6 xfailed in 726.60s (0:12:06)
PICO DE MEMORIA: 1057 MiB (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 574 MiB); codigo de salida 0
```

- `git status --porcelain --ignored` antes y después: idénticos (`cmp` → 0); y también después de la
  corrida de (d).
- **Comparación con la serie** (`comparar_junit.py`, en el scratchpad; resumen en
  `anexos/XDIST-MAKE-CHECK/comparacion.txt`): 3.868 casos en los dos, los mismos recuentos (3.862
  passed, 6 xfailed) y **0 diferencias** por nombre y estado (faltan 0, sobran 0, cambian 0).
- **(d)** `uv run pytest -n 3 --dist=each tests/unit/test_guarda_holdout.py -v -p no:cacheprovider` →
  «created: 3/3 workers», «3 workers [18 items]», «54 passed in 60.49s»: los 18 tests del fichero, una
  vez en cada uno de los 3 workers. (Con `-v` y `-p no:cacheprovider` de más sobre la orden del
  encargo: el primero para ver los workers, que `-q` de `addopts` anula; el segundo para no escribir la
  caché de pytest. Desviación 1.)
- `validacion_del_repo` por worker: **sin medir** (el junit no dice qué worker corrió cada test, ni
  cuánto tardó la fixture).

**La corrida 1 no cumple (c)**: 1.057 MiB > 1.000 MiB. Por el criterio («Si algo falla: PARADA con las
cifras; no se ajusta N ni ninguna opción para pasar»), la rama para aquí: no corre la 2 ni la 3, no
toca el Makefile (F3) y no lanza nada más. Este commit es C2 (`pyproject.toml` y `uv.lock`, con su
`make check` en serie, tercera línea base) y el informe con la PARADA.

## El criterio, a la PARADA

> **Veredicto del primer intento, `-n 3` (respuesta del consultor a la PARADA, punto 1): NO CUMPLE,
> y es definitivo.** El pico de la corrida 1 (1.057 MiB) pasa del tope escrito antes de medir (1.000
> MiB); no se corren la 2 ni la 3 con `-n 3`, porque el criterio pide cada corrida y no cambiarían el
> veredicto. El segundo y último intento, con `-n 2` y el mismo criterio, va en F2b.

| Criterio | Estado | Cifra |
|---|---|---|
| (a) duración ≤ 0,70 × el menor total de las líneas base | SIN MEDIR (no hubo `make check` con xdist) | líneas base: 1.497 s y 1.526 s (C2 aparte); el tope sería 0,70 × 1.497 = 1.048 s. Para orientar, no como medida: el paso test de la corrida 1 duró 727 s, frente a 1.376-1.404 s en serie (0,52), y `knowledge` tarda unos 116-119 s |
| (b) tres corridas con 0 diferencias y los mismos recuentos | PARCIAL: 1 de 3 | la corrida 1: 0 diferencias, 3.862 passed y 6 xfailed como la serie |
| (c) pico ≤ 1.000 MiB en cada corrida y cada `make check` con xdist; ninguna cortada | **NO CUMPLE** | la corrida 1: **1.057 MiB** (suma del árbol, Windows; el mayor proceso, 574 MiB). Ninguna cortada |
| (d) la guarda en cada worker y `git status --ignored` igual | CUMPLE en la corrida 1 | 54 = 18 × 3; `cmp` → 0 |
| (e) CI de Linux | SIN MEDIR | — |

## Desviaciones

1. En la corrida de (d), `-v -p no:cacheprovider` de más (arriba).
2. La rama no sigue a la 0.0 con una PARADA aunque la skill fase-cero pare por defecto: el encargo solo
   para tras la 0.0 ante una FALSA (declarado en la 0.0).
3. El commit C2 entra con la PARADA: el encargo lo pone en F2 tras las tres corridas; aquí va tras la
   primera, porque el criterio manda parar y `make check` no sella con `pyproject.toml` y `uv.lock`
   cambiados sin estadiar. Su `make check` sigue en serie (el Makefile no cambia): es la tercera línea
   base.
4. **Las dos wheels de `grimp` en `uv.lock`** se quedan (respuesta a la PARADA, punto 4). Son las dos
   líneas del diff de `uv.lock` frente a `main` que no son de `pytest-xdist` ni de `execnet`, dentro de
   la lista `wheels` del paquete `grimp` 3.16:
   ```
   +    { url = "https://files.pythonhosted.org/packages/02/ed/a610e125d26dd4009a07d0926f597a7d2a7910ec376e1af63b8132aedf63/grimp-3.16-cp314-cp314-macosx_10_12_x86_64.whl", hash = "sha256:effd08231942…", … },
   +    { url = "https://files.pythonhosted.org/packages/71/13/7a6474d44b6815f30d6aa7862c464976ebf2c40b88f6abc1ecd65f5bd87c/grimp-3.16-cp314-cp314-macosx_11_0_arm64.whl", hash = "sha256:c98876370f8d88…", … },
   ```
   (`git diff main -- uv.lock`, recortadas en el hash). Las demás líneas añadidas son los paquetes
   `execnet` 2.1.2 y `pytest-xdist` 3.8.0 y sus dos referencias en `botsito`. La CI de Linux, con `uv sync
   --locked`, es la que confirma que el lock es coherente (F5).
5. **N = 2 en vez de N = 3** (respuesta a la PARADA, punto 2): lo decide el consultor, y enmienda el
   OBJETIVO del encargo y su «N = 3 queda decidido aquí». El criterio no cambia.

## Lo que negó la guardia

- Varias órdenes compuestas (`git status` o `grep` seguidos de `date`, `uv`, `python`): la guardia
  propone su forma («una llamada por ejecutable»), y se siguió.
- Un guion del scratchpad que recorría `tests/` desde la raíz del repo con `rglob` (para el recuento
  de 0.0, 16): «el codigo nombra la carpeta C:\Users\USER\Desktop\Bot v3, que contiene material
  protegido»; propone rutas literales o la CLI. Se hizo con `grep` sobre `tests/`.
- g6c (medida, no ejecutada): `--dist loadfile` con espacio, como dice la 0.0, 6.

## Lo que necesito que decidas (PARADA, criterio (c))

0. **xdist con `-n 3` se queda fuera de `make check`.** El pico de la corrida 1 pasa del tope escrito
   antes de medir (1.057 frente a 1.000 MiB), con la duración del paso test a la mitad (727 frente a
   1.404 s) y 0 diferencias. Opciones: (a) no se adopta: la rama se entrega como medida, sin F3, y C2
   se deshace en un commit (sale `pytest-xdist` de `dev`), o se queda como dependencia de desarrollo
   para correr la suite a mano con `-n 3`; (b) completar las corridas 2 y 3 tal cual, sin cambiar nada,
   para tener la dispersión del pico antes de decidir (no cambian el NO CUMPLE de (c), que pide cada
   corrida); (c) otro tope o otra N, que solo puedes fijar tú, con su nueva medida desde la línea base.
   Recomiendo (b) y después (a) o (c) con las tres cifras: una sola corrida a 57 MiB del tope, con la
   RAM libre subiendo de 2,9 a 3,9 GB entre corridas, no dice si 1.057 es lo normal o un extremo. Coste
   de (b): unos 30 minutos más de corridas y otra fila de HOLDOUT si cae en otro día.
1. **Si se adopta más adelante con otra N o tope**, qué hacer con las dos wheels de `grimp` cp314 que
   `uv` añadió a `uv.lock` (F2): (a) dejarlas (son inocuas en Windows y en la CI); (b) quitarlas. Recomiendo
   (a): `uv` las volvería a escribir en la siguiente resolución.
2. **La exposición posible del diagnóstico del 2026-12-02** («El encargo frente al repo», punto 5):
   (a) una fila «escrita tarde» en esta rama, si me das lo que leyó; (b) en la rama de limpieza. Recomiendo
   (a) si el diagnóstico corrió en el repo real: es la regla de ADR-0021 §4, y esta rama ya toca el
   fichero.

## Respuesta del consultor a la PARADA (2026-12-03, criterio (c))

Copiada tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Respuesta del consultor a la PARADA de trabajo/xdist-make-check (2026-12-03, criterio (c)). Cópiala tal cual al final del encargo y en el informe, y aplícala punto por punto (skill fase-cero).
>
> 0. LO QUE ACEPTO
> La fase 0 (0 FALSAS; los MATIZ 9, 11 y 16), las tres desviaciones del informe y lo que negó la guardia. La PARADA es correcta: paraste donde mandaba el criterio.
>
> 1. XDIST CON -n 3: NO CUMPLE, Y ES DEFINITIVO
> El pico de la corrida 1 (1.057 MiB) pasa del tope escrito antes de medir (1.000 MiB). El tope no se mueve después de ver la cifra, y no se corren la 2 ni la 3 con -n 3: el criterio pide cada corrida, así que no cambiarían el veredicto. El informe lo deja como NO CUMPLE, con sus cifras, en el commit del punto 6.
>
> 2. SEGUNDO Y ÚLTIMO INTENTO: -n 2, CON EL MISMO CRITERIO
> Lo decido yo, y esto enmienda el OBJETIVO del encargo y su «N = 3 queda decidido aquí». Declaro lo que ya he visto al decidirlo: la corrida 1 con -n 3 (727 s, 1.057 MiB, 0 diferencias, la guarda en los tres workers) y las cifras del diagnóstico del 2026-12-02 que cita el encargo (-n 2, 795 s en un clon, sin pico apuntado). Cambia el candidato y nada más: (a), (b), (c), (d) y (e) quedan como están escritos, con el tope de 1.000 MiB y el 0,70, leyendo «-n 2» donde (b) y (d) dicen «-n 3». No habrá tercer intento en esta rama: si -n 2 no cumple cualquiera de los cinco, PARADA con las cifras y xdist no entra en make check.
> Las PARADAS del encargo valen igual, con el diagnóstico en serie del fichero que falle.
>
> 3. LÍNEAS BASE
> Cuentan todos los make check en serie de la rama, los que ya hay (1.497 s en C1, 1.526 s en la fase 0 y 1.873 s en C2) y cualquier otro que se lance con el Makefile de main, empezando por el del punto 6. El criterio (a) se compara con el MENOR; hoy el tope sería 0,70 × 1.497 = 1.048 s, y baja si alguno sale más corto. La línea DURACION y la línea PICO de C2 entran en el informe en el commit del punto 6; las de cada make check posterior, en el commit que le siga. Lo que tardó de más C2 queda como «sin explicar, medido con la laptop en uso»; no se investiga aquí.
>
> 4. LAS DOS WHEELS DE grimp EN uv.lock
> Se quedan. Dilo en el informe como desviación, con las líneas del diff de uv.lock que no son de pytest-xdist ni de execnet. La CI de Linux, con uv sync --locked, es la que confirma que el lock es coherente.
>
> 5. LA EXPOSICIÓN SIN FILA DEL DIAGNÓSTICO DEL 2026-12-02, Y LA FILA DE HOY
> Va en esta rama, en una fila nueva de HOLDOUT-EXPOSICIONES.md, dentro de la tabla, con la fecha de HOY en la primera columna y la rama entera, sin editar ninguna fila anterior. Dos apartados:
> (1) «Escrita tarde para el 2026-12-02, desviación de ADR-0021 §4». La fila de las 01:27 del 2026-12-03 declara el diagnóstico de la noche (de 00:35 a 01:23), no este.
> - Qué declarar: lo que diga DIAGNOSTICO-MAKE-CHECK-XDIST.md si sigue en el scratchpad de aquella sesión: qué corrió en el repo real y qué en un clon, cuántas veces, y si el clon tenía data/. Léelo y decláralo por recuento, sin fechas.
> - Si el informe ya no está: declara lo que yo cité de él el 2026-12-02 y que no lo tienes a la vista: el paso test en serie, una vez, en el repo real (1.425 s), y corridas en serie y con -n 2, -n 3 y -n 4 en un clon. En el repo real, el paso test lee lo mismo que cualquier make check: el M1 de marzo en test_visor.py y test_preparar_a35.py, y el calentamiento de marzo y junio.
> - Quién: la sesión de Claude Code de aquel día, con el encargo de diagnóstico del consultor. No quema ninguna partición: solo velas para calentar.
> (2) Lo que corre hoy por esta respuesta, si la fila de hoy de la rama no lo nombra ya: el make check del punto 6, las tres corridas con -n 2, las tres comprobaciones de la guarda y los make check de C3 y C4, por recuento (marzo y junio, como velas para calentar).
> Si algo de esto pasa de la medianoche, antes de cualquier corrida o make check del día nuevo va su fila con esa fecha y la rama entera: los pytest sueltos no los vigila ninguna guardia, así que depende de ti.
> Es un error mío y va a la fila de ERRORES-RECURRENTES del cierre: encargué un diagnóstico sin rama que corre la suite y no pedí su fila del día. Lección: un diagnóstico sin rama que corra tests o el motor nombra en su propio encargo la fila de HOLDOUT que deja y la rama que la escribe.
>
> 6. EL COMMIT DE ESTA RESPUESTA
> Antes de correr nada: esta respuesta al final del encargo y en el informe, el NO CUMPLE de -n 3 del punto 1, la línea de C2, la desviación de grimp y la fila del punto 5, estadiados, con make check lanzado por la sesión (el Makefile sigue siendo el de main).
>
> 7. F2b · LAS TRES CORRIDAS CON -n 2 (Makefile sin tocar)
> - Antes de empezar, comprueba que serie.xml sigue fuera del repo, donde lo dejó F1. Si no está, PARADA.
> - Tres corridas «uv run python scripts/pico_memoria.py ejecutar -- pytest -n 2 --dist=loadfile --junitxml=<fuera del repo>/n2-<k>.xml», una detrás de otra, cada una con los segundos, el pico, la RAM libre antes y git status --porcelain --ignored antes y después. Con la laptop en uso normal, como todo.
> - Después de cada una, «uv run pytest -n 2 --dist=each tests/unit/test_guarda_holdout.py -v -p no:cacheprovider» (la forma que ya usaste; esperado, 36 = 18 × 2).
> - La comparación de cada una con serie.xml, por nombre y estado. La serie de F1 sigue valiendo: desde entonces la rama solo ha cambiado pyproject.toml, uv.lock y documentos, y la corrida 1 con -n 3, ya con xdist instalado, dio los mismos recuentos y 0 diferencias; dilo así en el informe.
> - Si una corrida no cumple (b), (c) o (d), PARADA en esa corrida, sin correr las siguientes.
> - Si la guardia negara alguna de estas formas con -n 2, PARADA.
>
> 8. SI LAS TRES CUMPLEN: F3, F4 Y F5 DEL ENCARGO, CON -n 2
> - F3: la receta, literal y sin variable: «$(MEDIR) test -- pytest -n 2 --dist=loadfile», y el comentario de .NOTPARALLEL como dice el encargo. C3 con make check lanzado por Aleks con «!».
> - F4: la entrada de DECISIONES-DE-PROCESO.md dice que N = 2 se eligió después de ver fallar -n 3 por el tope de memoria (1.057 MiB) y conociendo los 795 s del diagnóstico; las cifras de -n 4 y de -n auto se citan como del diagnóstico del 2026-12-02 y de ENTORNO-CODE.md, no como de esta rama. El informe lleva los dos intentos, cada uno con su tabla y su veredicto. C4, también lanzado por Aleks con «!».
> - F5, igual que en el encargo.
> - (a) y (c) se miran en cada make check con xdist (C3, C4 y los que haya).
>
> 9. PARA LA ORDEN DE CIERRE (añade a la sección del informe, sin tocarlo en la rama)
> - Lo que encontró tu auditor: la frase de G.2 sobre la RAM cambia junto a la de G.4; G.4 no se cierra con esta rama, solo su parte de xdist; X-05 de AUDITORIA-PROFUNDA-2026-11.md queda contestada con las cifras de esta rama (se cita, no se edita); la propuesta de deuda del M1 de marzo amplía la línea que ya existe.
> - El resumen del diagnóstico de la noche que me llegó decía 19 ficheros que lanzan git; son 42 (0.0, 16, y la propia fila de las 01:27 del 2026-12-03): la rama de limpieza parte de 42.
> - Mis dos imprecisiones que señaló tu auditor (RUMBO §6 sin su enmienda del 2026-11-24, y la regla del 2026-10-21 sin «o el clasificador»), a la fila de ERRORES-RECURRENTES.
>
> Al terminar: «Rama lista para revisión, NO cerrada», o PARADA con las cifras.

### Aplicación, punto por punto

| # | Punto | Estado |
|---|---|---|
| 0 | Lo aceptado | Sin cambios |
| 1 | `-n 3`: NO CUMPLE, definitivo | Hecho: recuadro en «El criterio, a la PARADA» |
| 2 | Segundo y último intento con `-n 2`, mismo criterio | En F2b, abajo; desviación 5 |
| 3 | Líneas base: todas las de la rama en serie; C2 sin explicar | Hecho: la fila de C2 en la tabla de make check, con su nota |
| 4 | Las wheels de `grimp` se quedan, como desviación con sus líneas | Hecho: desviación 4 |
| 5 | La fila de HOLDOUT de hoy, con lo escrito tarde del 2026-12-02 y lo de hoy | Hecho: fila nueva del 2026-12-03 en `HOLDOUT-EXPOSICIONES.md`, sin tocar ninguna anterior. `DIAGNOSTICO-MAKE-CHECK-XDIST.md` sigue en el scratchpad de aquella sesión y se declara lo que dice |
| 6 | Este commit, con su `make check` en serie | Este commit |
| 7 | F2b, tres corridas con `-n 2` | Tras este commit |
| 8 | F3, F4 y F5 con `-n 2`, si las tres cumplen | Pendiente |
| 9 | Para la orden de cierre | Hecho: «Para la orden de cierre», abajo |

## Los make check en serie posteriores a C2

| make check | Commit | RAM libre antes | Tests | DURACION (línea entera) | PICO DE MEMORIA (línea entera) |
|---|---|---|---|---|---|
| el de la respuesta (punto 6) | `d857dfc9` | 1.731 MiB (89 % en uso), 14:17 | 3862 passed, 6 xfailed in 1424.62s | `DURACION de make check: 1545 s en total; por paso (s): test 1427, knowledge 113, types 1, state 1, contracts 1, contrato 0, desellar 0, sellar 0, config 0, lint 0` | PICO DE MEMORIA de make check: 581 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 557 MiB) |

Un primer lanzamiento de este `make check`, a las 14:17, se paró a los pocos segundos (sin llegar al
paso test) para corregir la hora de la fila de HOLDOUT, que decía 14:20 cuando se escribió antes; se
relanzó con la fila corregida y estadiada.

**Las líneas base, todas en serie y con el Makefile de `main`:** 1.497 s (C1), 1.526 s (fase 0),
1.873 s (C2) y 1.545 s (la respuesta). La menor es **1.497 s**, y el tope de (a) es **0,70 × 1.497 =
1.048 s**.

## F2b · Las tres corridas con `-n 2 --dist=loadfile` (Makefile sin tocar)

Antes de empezar, `serie.xml` seguía fuera del repo, donde lo dejó F1 (`ls -la` → 559.852 bytes, de
las 13:06). **La serie de F1 sigue valiendo como referencia**: desde entonces la rama solo ha cambiado
`pyproject.toml`, `uv.lock` y documentos, y la corrida 1 con `-n 3`, ya con xdist instalado, dio los
mismos recuentos y 0 diferencias. Las dos formas con `-n 2` pasan la guardia (el JSON de cada una,
antes de correr: exit 0).

| Corrida | Hora | RAM libre antes | Tests | Segundos (pytest) | PICO DE MEMORIA (suma del árbol, Windows) | Mayor proceso | Diferencias con la serie | (d): `--dist=each` | `git status --ignored` antes / después / tras (d) |
|---|---|---|---|---|---|---|---|---|---|
| `-n 2` · 1 | 14:44 | 4.484 MiB (72 %) | 3862 passed, 6 xfailed | 914,85 | **908 MiB** | 680 MiB | 0 | 2/2 workers, 18 items, 36 passed | iguales (`cmp` → 0) |
| `-n 2` · 2 | 15:00 | 5.093 MiB (68 %) | 3862 passed, 6 xfailed | 863,93 | **912 MiB** | 675 MiB | 0 | 2/2 workers, 18 items, 36 passed | iguales |
| `-n 2` · 3 | 15:16 | 4.326 MiB (73 %) | 3862 passed, 6 xfailed | 808,62 | **910 MiB** | 675 MiB | 0 | 2/2 workers, 18 items, 36 passed | iguales |

Las tres cumplen (b), (c) y (d): los mismos recuentos que la serie y 0 diferencias por nombre y estado
(`anexos/XDIST-MAKE-CHECK/comparacion.txt`), el pico por debajo de 1.000 MiB en las tres, ninguna
cortada, y la guarda del holdout en los dos workers (36 = 18 × 2). Por la respuesta a la PARADA,
punto 8, sigue F3.

## F3 · El Makefile

La receta, literal y sin variable: `$(MEDIR) test -- pytest -n 2 --dist=loadfile` (`Makefile:54`). El
comentario de `.NOTPARALLEL:` dice además que xdist reparte los tests dentro del paso test, que el
sello se sigue escribiendo al final, en `sellar`, y que en serie se corre con `uv run pytest`, sin
`-n` (`Makefile:7-13`). Nada más en el Makefile (`git diff Makefile`: esas dos cosas).

**La 0.0, punto 8, medida con el Makefile cambiado** (el JSON g8, `make check > make-check.log 2>&1`):
exit 2, «ejecutar `make check`: …Makefile no es el de `main`: sus recetas son codigo de la rama sin
revisar», «Como reescribirlo: no se reescribe; lo lanza Aleks en su terminal con «!»». CIERTA.

**C3**: el `make check` de este commit lo lanza Aleks con «!». Su DURACION y su PICO, contra (a) y (c),
van en el commit siguiente.

## Para la orden de cierre (preparado, SIN aplicar)

Se completa al terminar la rama (con el veredicto de `-n 2`). Lo que ya se sabe:

- **Hoja de ruta.** G.4: xdist medido, con la cifra y el veredicto de cada intento; **G.4 no se cierra
  con esta rama**, solo su parte de xdist (su «Hecho cuando» abarca los huecos de ENTORNO-CODE §0.c,
  `HOJA-DE-RUTA.md:860-869`). **La frase de G.2 sobre la RAM** (`HOJA-DE-RUTA.md:815-817`, «la decisión
  de `pytest-xdist` (G.4) necesita la RAM de la máquina, que dará Aleks») cambia junto a la de G.4: la
  RAM la midió esta rama (0.0, 17). G.1, tres notas de guardia para su rama: añadir `--dist` a
  `PYTEST_CON_VALOR`; que el mensaje de la negativa proponga la forma con «=»; y que
  «`pico_memoria.py ejecutar --`» no analiza los argumentos de pytest. La de `cerrar-rama` (quién lanza
  los `make check` cuando la rama cambia el Makefile) **ya está en G.1** (`HOJA-DE-RUTA.md:796-798`):
  va como pendiente que ya existe, no como nota nueva.
- **X-05 de `docs/validation/AUDITORIA-PROFUNDA-2026-11.md`** (`:1279`, «Que a 16 GB el pico o el reaper
  lo hagan inviable») queda contestada con las cifras de esta rama; se cita, no se edita.
- **El recuento de la noche:** el resumen del diagnóstico de la noche que llegó al consultor decía 19
  ficheros que lanzan git; son 42 (0.0, 16, y la fila de las 01:27 del 2026-12-03): la rama de limpieza
  parte de 42.
- **Propuestas de deuda para PROJECT_STATE** (redactadas al terminar, con su recuento de bytes): la del
  M1 de marzo **amplía la línea que ya existe** en Technical Debt, no añade otra.
- **ERRORES-RECURRENTES**, errores del consultor: (1) encargó un diagnóstico sin rama que corre la
  suite y no pidió su fila de HOLDOUT del día (respuesta a la PARADA, punto 5; lección: un diagnóstico
  sin rama que corra tests o el motor nombra en su propio encargo la fila de HOLDOUT que deja y la rama
  que la escribe); (2) RUMBO §6 citado sin su enmienda del 2026-11-24; (3) la regla del 2026-10-21 citada
  sin «o el clasificador». La 0.0: 19 afirmaciones, 0 FALSAS.

## Estado

EN CURSO: F2b cumple (tres corridas con `-n 2`); F3 escrita, a la espera del `make check` de C3, que
lanza Aleks con «!». Siguen F4 y F5.
