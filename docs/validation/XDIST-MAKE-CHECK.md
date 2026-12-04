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
| el de la respuesta a la PARADA 2 (añadido después; lo lanzó la sesión, con el Makefile de `main`) | `f40d534a` | 1.168 MiB (92 % en uso), 17:50 | 3862 passed, 6 xfailed in 1896.91s | `DURACION de make check: 2032 s en total; por paso (s): test 1900, knowledge 124, types 3, lint 1, state 1, contracts 1, contrato 0, config 0, desellar 0, sellar 0` | PICO DE MEMORIA de make check: 580 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 558 MiB) |

El de `f40d534a`: exit 0, ningún `failed` (solo «6 xfailed»), `SELLO: make check en verde sobre el arbol
a01b4569…`, `CONTRATO:` y `G2:` en verde. Es la línea base más lenta de la rama, y más lenta que C4 con
xdist (1.220 s); no cambia el tope de (a), que se fijó con la menor (1.497 s).

Un primer lanzamiento del `make check` de `d857dfc9`, a las 14:17, se paró a los pocos segundos (sin llegar al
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

> **Superada por la respuesta a la PARADA 2** (2026-12-03, `f40d534a`): el Makefile volvió a ser el de
> `main` byte a byte. Las líneas que cita esta sección (`Makefile:7-13` y `:54`) son las de `a9bc9528`;
> en la punta, la receta de test es `Makefile:50-51`, `pytest` sin `-n`, y el comentario de
> `.NOTPARALLEL` es el de `main`.

La receta, literal y sin variable: `$(MEDIR) test -- pytest -n 2 --dist=loadfile` (`Makefile:54`). El
comentario de `.NOTPARALLEL:` dice además que xdist reparte los tests dentro del paso test, que el
sello se sigue escribiendo al final, en `sellar`, y que en serie se corre con `uv run pytest`, sin
`-n` (`Makefile:7-13`). Nada más en el Makefile (`git diff Makefile`: esas dos cosas).

**La 0.0, punto 8, medida con el Makefile cambiado** (el JSON g8, `make check > make-check.log 2>&1`):
exit 2, «ejecutar `make check`: …Makefile no es el de `main`: sus recetas son codigo de la rama sin
revisar», «Como reescribirlo: no se reescribe; lo lanza Aleks en su terminal con «!»». CIERTA.

**C3**: el `make check` de este commit lo lanza Aleks con «!». Su DURACION y su PICO, contra (a) y (c),
van en el commit siguiente.

## Los make check con xdist (Makefile con `-n 2`), lanzados por Aleks con «!»

| make check | Commit | RAM libre antes | Tests | DURACION (línea entera) | PICO DE MEMORIA (línea entera) | (a) ≤ 1.048 s | (c) ≤ 1.000 MiB |
|---|---|---|---|---|---|---|---|
| C3, el Makefile | `a9bc9528` | 4.478 MiB (72 % en uso), 15:33, medida por la sesión justo antes de pedirlo | 3862 passed, 6 xfailed in 854.34s | `DURACION de make check: 989 s en total; por paso (s): test 855, knowledge 129, types 1, state 1, lint 1, sellar 1, contracts 0, config 0, contrato 0, desellar 0` | PICO DE MEMORIA de make check: 902 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 671 MiB) | CUMPLE (989 s = 0,66 × 1.497) | CUMPLE (902 MiB) |

C3: exit 0, ningún `failed`, `SELLO: make check en verde sobre el arbol 804fb921…`, `CONTRATO:` y
`G2:` en verde. El de C4 (este commit) no puede citarse en su propio informe: va en el mensaje a Aleks
y, si la rama sigue, en el commit siguiente; si se cierra, en el registro de HISTORIA del cierre.

> **Superada**: las cifras de C4 (`628a97c9`, 1.220 s, (a) NO CUMPLE) están en «PARADA 2», más abajo.

## F4 · La documentación

> **Superada por la respuesta a la PARADA 2** (2026-12-03, `f40d534a`): la entrada de
> DECISIONES-DE-PROCESO que describe esta sección (la de `628a97c9`) se reescribió como «`pytest-xdist`
> NO se adopta en `make check`…»; lo que dice la de la punta, en «Aplicación, punto por punto (PARADA
> 2)».

- **`docs/runbooks/DECISIONES-DE-PROCESO.md`, «Decisions and Rationale»**: la entrada del 2026-12-03,
  «El paso `test` de `make check` corre con `pytest -n 2 --dist=loadfile`», con su formato (Problema,
  el criterio escrito antes de medir, las cifras de esta rama, Alternativas, Estado: ACTIVE), «Esta
  entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03)», que N = 2 se eligió después de ver
  fallar `-n 3` por el tope de memoria (1.057 MiB) y conociendo los 795 s del diagnóstico; las cifras de
  `-n 4` y `-n auto`, citadas como del diagnóstico del 2026-12-02 y de ENTORNO-CODE.md, no de esta rama;
  cómo se corre en serie; y el riesgo de `index.lock`. Sin ids de ADR, evidencia ni feedback.
- Este informe, con los dos intentos, cada uno con su tabla y su veredicto (abajo).
- **C4**: el `make check` de este commit también lo lanza Aleks con «!», y cuenta para (a) y (c).

## Los dos intentos y su veredicto

> **Superada por la PARADA 2** (2026-12-03): C4 dio 1.220 s y `-n 2` NO CUMPLE (a). El veredicto final, en «Tabla final de los dos intentos», tras la respuesta a la PARADA 2.

**Primer intento, `-n 3`: NO CUMPLE** (definitivo; respuesta a la PARADA, punto 1).

| Corrida | RAM libre antes | Segundos | Pico | Diferencias | (d) |
|---|---|---|---|---|---|
| `-n 3` · 1 | 3.927 MiB | 726,60 | **1.057 MiB** | 0 | 54 = 18 × 3 |

**Segundo y último intento, `-n 2`: CUMPLE** (a falta de C4 y de la CI de Linux, que se dicen en el
mensaje a Aleks y en la sección de la CI).

| Criterio | Estado | Cifra |
|---|---|---|
| (a) cada `make check` con xdist ≤ 0,70 × la menor línea base (1.497 s → 1.048 s) | CUMPLE en C3 | C3: 989 s (0,66). C4: en el mensaje a Aleks |
| (b) tres corridas con 0 diferencias y los mismos recuentos que la serie | CUMPLE | 3.862 passed y 6 xfailed en las tres; 0 diferencias (`anexos/XDIST-MAKE-CHECK/comparacion.txt`) |
| (c) pico ≤ 1.000 MiB en cada corrida y cada `make check` con xdist; ninguna cortada | CUMPLE en las tres corridas y en C3 | 908, 912 y 910 MiB; C3, 902 MiB; ninguna cortada. C4: en el mensaje a Aleks |
| (d) la guarda en cada worker y `git status --ignored` igual | CUMPLE | 36 = 18 × 2 tras cada corrida; `cmp` → 0 antes, después y tras (d) |
| (e) CI de Linux con un solo fallo, el aceptado | ver «CI de Linux» | — |

## CI de Linux

Empujada sin tocar la local: `git push origin trabajo/xdist-make-check:refs/heads/fix/xdist-make-check`.
El run de `a9bc9528` (C3) y el de este commit se anotan en el mensaje a Aleks y en la sección del
revisor (un informe no puede citar el run de su propio commit). La referencia: el run de `main` de la
base, 47146842634, job `python` de 16:07:36Z a 16:14:51Z (7 min 15 s).

## El encargo, punto por punto (con la respuesta a la PARADA)

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con abrir-rama: encargo tal cual, contrato, Archivo 94, fila de HOLDOUT, informe con cabecera | Hecho | `8379ff0d` |
| 2 | La base, comprobada; PARADA si no cuadra | Hecho, cuadra | «La base, comprobada al abrir» |
| 3 | 0.0: las 19 afirmaciones, CIERTA / FALSA / MATIZ; la guardia por JSON con «< fichero» | Hecho: 0 FALSAS; MATIZ 9, 11 y 16 | «0.0»; `bd073350` |
| 4 | El auditor | Hecho | «El encargo frente al repo» |
| 5 | La fila de HOLDOUT del día antes del primer make check; una por cada día con suites | Hecho (todo el 2026-12-03; la hora de la primera fila, revisor a5) | `HOLDOUT-EXPOSICIONES.md`, filas de las 11:50 y de hacia las 14:15 |
| 6 | Condiciones de medida: laptop en uso, la RAM libre antes de cada corrida | Hecho | todas las tablas |
| 7 | El criterio (a)-(e) escrito antes, sin moverlo | Hecho | el tope y el 0,70 intactos |
| 8 | Las líneas base: los make check en serie de la rama, al menos dos | Hecho: cuatro (1.497, 1.526, 1.873 y 1.545 s) | las dos tablas de make check en serie |
| 9 | F1: la corrida en serie con su junit fuera del repo, segundos, pico, RAM y recuentos | Hecho | «F1» |
| 10 | F2: `uv add`, versiones de xdist y execnet; faster-whisper | Hecho (3.8.0, 2.1.2; faster-whisper sigue) | «F2» |
| 11 | F2: tres corridas con `-n 3` | Hecho de otra forma: PARADA tras la 1.ª por (c); NO CUMPLE definitivo (respuesta, punto 1) | «La corrida 1 con `-n 3`» |
| 12 | (d) tras cada corrida, con el recuento por worker | Hecho (54 y tres veces 36) | desviación 1 (`-v -p no:cacheprovider`) |
| 13 | La comparación por nombre y estado; al repo solo recuentos; ids con fecha contados | Hecho: 0 diferencias en las cuatro corridas | `anexos/XDIST-MAKE-CHECK/comparacion.txt` |
| 14 | `validacion_del_repo` por worker, o «sin medir» | Hecho: sin medir | «F2» |
| 15 | C2: `pyproject.toml` y `uv.lock`, make check de la sesión | Hecho (con la PARADA; desviación 3) | `544f0f77` |
| 16 | La respuesta, tal cual en el encargo y en el informe; aplicada punto por punto | Hecho | «Respuesta del consultor a la PARADA» y «Aplicación» |
| 17 | La fila de HOLDOUT de lo escrito tarde del 2026-12-02 y de lo de hoy | Hecho | fila de hacia las 14:15 |
| 18 | El commit de la respuesta con make check de la sesión | Hecho | `d857dfc9` |
| 19 | F2b: `serie.xml` presente; tres corridas `-n 2` con segundos, pico, RAM y `git status` | Hecho, las tres cumplen (b), (c) y (d) | «F2b» |
| 20 | F3: la receta literal; el comentario de `.NOTPARALLEL`; nada más | Hecho en `a9bc9528`; deshecho en `f40d534a` por la PARADA 2 (fila 31) | `a9bc9528:Makefile`, líneas 7-13 y 54 |
| 21 | C3 lanzado por Aleks con «!»; (a) y (c) | Hecho: 989 s ≤ 1.048 y 902 MiB ≤ 1.000 | `a9bc9528` |
| 22 | F4: la entrada de DECISIONES-DE-PROCESO | Hecho en `628a97c9`; reescrita en `f40d534a` por la PARADA 2 (fila 33) | `DECISIONES-DE-PROCESO.md`, entrada del 2026-12-03 |
| 23 | F4: el informe con los dos intentos, cada uno con tabla y veredicto | Hecho | «Los dos intentos y su veredicto» |
| 24 | C4 lanzado por Aleks con «!»; (a) y (c) | Hecho: 1.220 s, (a) NO CUMPLE → PARADA 2; 909 MiB, (c) cumple | «PARADA 2»; `628a97c9` |
| 25 | F5: push a `fix/` y CI de Linux, con la duración del job frente a la base | Hecho para C3 y C4 (runs 47201597434 y 47208706536); el de la punta, tras la respuesta a la PARADA 2 | «CI de Linux, resultado» y «PARADA 2» |
| 26 | F5: el revisor, su informe pegado y sus hallazgos atendidos | Hecho sobre `628a97c9`; la pasada sobre la punta, fila 37 | «Informe del revisor», abajo |
| 27 | Para la orden de cierre: G.4, G.1, G.2, deuda con bytes, fila de ERRORES | Hecho | «Para la orden de cierre» |
| 28 | Lo que no cambia (src/, tests/, knowledge/, scripts/, .claude/, .github/, CLAUDE.md, docs/plan/) | Hecho | `git diff --name-status main...HEAD` |
| 29 | PARADA 2: la respuesta, tal cual en el encargo y en el informe; aplicada punto por punto | Hecho | «Respuesta del consultor a la PARADA 2» y su «Aplicación» |
| 30 | P2-1: los dos intentos con su veredicto por criterio | Hecho: `-n 3` NO CUMPLE (c); `-n 2` NO CUMPLE (a), cumple (b)-(e) | «Tabla final de los dos intentos» |
| 31 | P2-2: el Makefile, el de `main` byte a byte, comprobado antes de estadiar | Hecho | `git diff main -- Makefile` vacío; blob `0cb536c0` en `main` y en la punta |
| 32 | P2-2: `pytest-xdist` y `execnet` en `dev`; `pyproject.toml` y `uv.lock` sin tocar | Hecho | `f40d534a` no los toca |
| 33 | P2-2: la entrada de DECISIONES, reescrita (formato, alternativas atribuidas, NACE AQUI, ACTIVE, sin ids que no existan) | Hecho | `DECISIONES-DE-PROCESO.md:30` |
| 34 | P2-2: en el informe, la PARADA 2, la respuesta, la tabla final, el Estado y las observaciones | Hecho | «PARADA 2» a «Observaciones que no son criterio»; «Estado» |
| 35 | P2-2: el `make check` del commit, de la sesión, medido antes con el JSON de la guardia; su DURACION y su PICO como línea base | Hecho: g10, exit 0; 2.032 s y 580 MiB | «Los make check en serie posteriores a C2» |
| 36 | P2-3: push a `fix/` y CI de Linux con un solo fallo, el aceptado | Hecho | «CI de Linux, resultado» |
| 37 | P2-3: el revisor sobre la rama entera, su informe pegado y sus hallazgos atendidos | Hecho | «Informe del revisor (segunda pasada)» y lo hecho con sus hallazgos |
| 38 | P2-3: la fila de HOLDOUT del día nuevo si algo pasa de la medianoche | No aplica: todo el 2026-12-03 | — |
| 39 | P2-4: para la orden de cierre (G.4, G.2, el error del consultor, la propuesta, la deuda con bytes), sin aplicarlo en la rama | Hecho | «Para la orden de cierre»; `docs/plan/` y ERRORES-RECURRENTES sin diff frente a `main` |

## CI de Linux, resultado

- **Run 47201597434** sobre `a9bc9528` (C3, con el Makefile con `-n 2`): `failure` con un solo test,
  `tests/unit/test_cli.py::test_state_check_ok_on_real_repo` (`assert 1 == 0`, por el nombre `fix/`): «1
  failed, 3764 passed, 103 skipped in 186.92s (0:03:06)». Es el fallo aceptado: **(e) CUMPLE en C3**.
  El paso `uv sync --locked --group dev`, en verde: el lock es coherente (desviación 4). El job `python`,
  de 20:58:18Z a 21:02:14Z: **3 min 56 s**, frente a **7 min 15 s** del run de `main` de la base
  (47146842634).
- El run del último commit (C4), en el mensaje a Aleks. (Añadido tras la PARADA 2: run 47208706536,
  en «PARADA 2».)
- **Run 47227101652** sobre `f40d534a` (la respuesta a la PARADA 2, con el Makefile de `main`, en
  serie): `failure` con un solo test, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`
  (`assert 1 == 0`), «1 failed, 3764 passed, 103 skipped in 327.14s (0:05:27)». Es el fallo aceptado.
  El job `python`, de 23:25:01Z a 23:31:31Z: 6 min 30 s (base: 7 min 15 s). El run del commit del
  revisor, en el mensaje a Aleks.

## Lo que se hizo con los hallazgos del revisor (2026-12-03)

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | bloquea | Arreglado: Current Feature de `PROJECT_STATE.md` dice ahora `-n 2` y que `-n 3` no cumplió el tope (23.682 bytes) |
| a2 | importa | Arreglado: la frase del `index.lock` de la entrada de DECISIONES-DE-PROCESO dice lo que dice la documentación de git (el cerrojo puede hacer fallar a OTRO proceso que escriba; dentro de la suite no hay dos `git status`) y que un fallo deja `make check` en rojo, sin sello |
| a3 | menor | Arreglado: «entre 1,7 y 5,0 GiB» |
| a4 | menor | Arreglado: la entrada dice que los picos del diagnóstico no se comparan con los de esta rama |
| a5 | menor | A la fila de ERRORES-RECURRENTES (en «Para la orden de cierre»): la hora de la primera fila de HOLDOUT; la fila no se edita |
| b1 | importa | Arreglado: «El encargo, punto por punto», arriba |

## Para la orden de cierre (preparado, SIN aplicar)

- **Hoja de ruta, G.4** (`HOJA-DE-RUTA.md:860-869`; reescrito tras la respuesta a la PARADA 2, punto
  4): en «Qué es», «Y volver a medir `pytest-xdist` con la cifra nueva de E3 (respuesta 1).» →
  «`pytest-xdist`, medido y NO adoptado en `trabajo/xdist-make-check` (XDIST-MAKE-CHECK.md): `-n 3`
  NO CUMPLE (c) (pico 1.057 MiB, tope 1.000); `-n 2` NO CUMPLE (a) (`make check` C3, 989 s, y C4,
  1.220 s, tope 1.048 s; picos 902 y 909 MiB), y cumple (b), (c), (d) y (e). Queda instalado en
  `dev` para correr la suite a mano con `uv run pytest -n 2 --dist=loadfile`.» **G.4 no se cierra con
  esta rama**: su «Hecho cuando» abarca los demás huecos de ENTORNO-CODE §0.c.
- **Hoja de ruta, G.2** (`HOJA-DE-RUTA.md:815-817`, dentro de lo que viene de
  `trabajo/activar-sesion-04`): la frase «la decisión de `pytest-xdist` (G.4) necesita la RAM de la
  máquina, que dará Aleks» → «la RAM de la máquina la midió `trabajo/xdist-make-check` (16.147 MiB en
  total; libres, entre 0,8 y 5,0 GiB con la laptop en uso), y `pytest-xdist` se midió y NO se adoptó
  en `make check` (`-n 3` por el pico, 1.057 MiB frente a un tope de 1.000; `-n 2` por la duración de
  C4, 1.220 s frente a un tope de 1.048 s); queda en `dev` (G.4)».
- **Hoja de ruta, G.1** (`HOJA-DE-RUTA.md:794-808`): tres notas de guardia nuevas:
  añadir `--dist` a `PYTEST_CON_VALOR`; que el mensaje de la negativa de un valor suelto proponga la
  forma con «=»; y que «`pico_memoria.py ejecutar --`» no analiza los argumentos de pytest. La de
  `cerrar-rama` (quién lanza los `make check` cuando la rama cambia el Makefile) **ya está en G.1**
  (`HOJA-DE-RUTA.md:796-798`): queda como pendiente que ya existe.
- **X-05 de `docs/validation/AUDITORIA-PROFUNDA-2026-11.md`** (`:1279`, «Que a 16 GB el pico o el reaper
  lo hagan inviable») queda contestada con las cifras de esta rama; se cita, no se edita.
- **El recuento de la noche:** el resumen del diagnóstico de la noche que llegó al consultor decía 19
  ficheros que lanzan git; son 42 (0.0, 16, y la fila de las 01:27 del 2026-12-03): la rama de limpieza
  parte de 42.
- **Propuestas de deuda para PROJECT_STATE** (Technical Debt), sin escribirlas en la rama, con sus
  bytes. **Tras la respuesta a la PARADA 2:** la 3 se retira (`make check` no corre en paralelo) y
  entra la 5, la del consultor; las cuatro que quedan (1, 2, 4 y 5) suman +498 bytes sobre los 23.710
  de `PROJECT_STATE.md` de la rama en `f40d534a` (el commit de la respuesta a la PARADA 2), hasta 24.208, bajo el tope de 25.000
  (antes: 23.682 bytes y +660 con las cuatro primeras):
  1. «- Con xdist, `validacion_del_repo` (knowledge validate, ~120 s) se calcula una vez en cada worker
     que la pide: compartirla entre workers (XDIST-MAKE-CHECK.md).» (160 bytes)
  2. «- `knowledge validate` recorre el historial de git en cada llamada (el paso `knowledge` y la
     fixture): perfilarlo, sin medir en esta rama (XDIST-MAKE-CHECK.md).» (161 bytes)
  3. **RETIRADA tras la PARADA 2** (`make check` sigue en serie): «- Con `make check` en paralelo, los tests con plazo (test_estado_sesion.py, < 2 s, y los de
     hypothesis con el plazo por defecto) corren con más contención: si uno falla por tiempo, se mira
     antes de relanzar (XDIST-MAKE-CHECK.md).» (232 bytes)
  4. La palanca de RUMBO-2026-11.md §5 **amplía la línea que ya existe** (`PROJECT_STATE.md:99`, 183
     bytes) en vez de añadir otra: «- `test_visor.py` y `test_preparar_a35.py` hacen leer el M1 de marzo
     (calienta abril) en cada make check (HOLDOUT-EXPOSICIONES, 2026-10-18 y 2026-10-26;
     VISOR-CONSTRUCCION.md §4.3); cuánto tiempo pesan en el paso test, la palanca de RUMBO-2026-11.md
     §5, sin medir (XDIST-MAKE-CHECK.md).» (290 bytes, +107)
  5. La del consultor (respuesta a la PARADA 2, punto 4): «- pytest-xdist está en dev y no en make
     check (XDIST-MAKE-CHECK.md).» (70 bytes)
- **La fila de ERRORES-RECURRENTES** (cuatro columnas): el revisor, con sus hallazgos; lo que vio el
  consultor: la 0.0, 19 afirmaciones, **0 FALSAS** (MATIZ 9, 11 y 16); errores del consultor: (1)
  encargó un diagnóstico sin rama que corre la suite y no pidió su fila de HOLDOUT del día (lección: un
  diagnóstico sin rama que corra tests o el motor nombra en su propio encargo la fila de HOLDOUT que
  deja y la rama que la escribe); (2) RUMBO §6 citado sin su enmienda del 2026-11-24; (3) la regla del
  2026-10-21 citada sin «o el clasificador»; y el «19» del resumen de la noche, que eran 42. De la
  sesión: la hora de una fila de HOLDOUT escrita por adelantado («14:20» antes de las 14:17),
  corregida parando el `make check` a los segundos de lanzarlo; y la primera fila de la rama dice
  «escrita a las 11:50 ANTES del primer `make check`», cuando C1 se lanzó a las 11:49 (la fila sí
  estaba estadiada antes, como prueba la línea G2 de C1; lo que falla es la hora, y una fila no se
  edita: revisor, a5). Lección: la hora de una fila se escribe al final, mirando el reloj.
  **Y, de la respuesta a la PARADA 2, otro error del consultor:** el criterio (a) comparaba cada
  `make check` con xdist, con la carga que tuviera la laptop en ese momento, contra la línea base MÁS
  CORTA del día; en serie hubo una de 1.873 s por carga, así que la comparación no era pareja.
  Lección: un criterio de duración medido en una máquina en uso se escribe por parejas (la serie y el
  candidato seguidos, en las mismas condiciones) o con la carga acotada. Y, de la sesión: el estado
  «Rama lista para revisión» de `628a97c9` se escribió antes de ver la cifra de su propio `make
  check`; lo avisó su mensaje y lo corrige el commit siguiente.
- **Propuesta para la rama de limpieza**, que solo se hace si Aleks lo decide, declarando lo ya visto
  en esta rama (las cifras de este informe): volver a medir `-n 2` por parejas, con el criterio escrito
  antes.
- **Las cifras de C4 y de su CI** ya están en este informe («PARADA 2»); al registro de HISTORIA del
  cierre van, además, la línea base del `make check` del commit que devuelve el Makefile y el run de
  la CI de la punta.

## Informe del revisor (subagente `revisor`, 2026-12-03), tal cual

> ## Informe del revisor · trabajo/xdist-make-check · 2026-12-03
>
> Revisé los commits 8379ff0d..a9bc9528 sobre main 51f33d33 y lo estadiado de C4 (`docs/runbooks/DECISIONES-DE-PROCESO.md` y `docs/validation/XDIST-MAKE-CHECK.md`). Hay 1 bloquea, 1 importa y 3 menores en el eje (a), y 1 importa en el eje (b). Faltan C4, la CI y la tabla punto por punto.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 1 bloquea, 1 importa, 3 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | **bloquea** | `PROJECT_STATE.md` debe contar solo el presente (CLAUDE.md, «Regimenes de cambio»: «lo que deja de ser verdad se SUSTITUYE»), y su Current Feature sigue diciendo `-n 3`. Desde la respuesta del consultor (punto 1), `-n 3` es NO CUMPLE definitivo y el objetivo es `-n 2`. Ni C3 ni lo estadiado de C4 lo cambian. Se arregla con una línea, en C4. | `PROJECT_STATE.md:10` (diff de la rama): «trabajo/xdist-make-check EN CURSO (…): pytest-xdist (-n 3, por fichero) en el paso test de make check…». El `make-check.log` de C3, línea 104, lo vuelve a imprimir: «funcionalidad actual: … pytest-xdist (-n 3, por fichero)…». |
> | a2 | importa | Lo que dice del index.lock la entrada nueva de DECISIONES-DE-PROCESO no lo sostiene su fuente. Afirma «dos `git status` a la vez fallarían con «Unable to create index.lock»». Pero la misma frase dice que `git status` toma el lock «de forma oportunista», y la documentación de git dice que quien puede fallar es OTRO proceso que escriba a la vez, no `status`. Además, según la propia 0.0, 16, solo un test lanza `git status` sobre el repo real, así que dos a la vez dentro de la suite no pueden darse. El riesgo real es otra escritura de git (de otro worker o de Aleks) mientras corre ese test. La frase viene copiada del diagnóstico del 2026-12-02 sin medirla. Además, «un fallo intermitente que no rompe el sello» es ambiguo: un test que falla deja `make check` en rojo y sin sello. | Entrada estadiada en `DECISIONES-DE-PROCESO.md:30`: «Riesgo conocido: `git status` toma `.git/index.lock` de forma oportunista, … dos `git status` a la vez fallarían con «Unable to create index.lock»». La documentación de git, `C:\Program Files\Git\mingw64\share\doc\git-doc\git-status.html:1334-1336`: «When status is run in the background, the lock held during the write may conflict with other simultaneous processes, causing them to fail». El origen: `DIAGNOSTICO-MAKE-CHECK-XDIST.md:126-127` (en el scratchpad 7ea76277…). |
> | a3 | menor | La cifra de RAM libre que se propone para G.2 está mal convertida. Lo medido va de 1.731 a 5.093 MiB, que son 1,69 y 4,97 GiB: el tope es «5,0», no «5,1». | `XDIST-MAKE-CHECK.md:416` («libres, entre 1,7 y 5,1 GiB»); las medidas, en `:315` (1.731 MiB) y `:336` (5.093 MiB). |
> | a4 | menor | La entrada de DECISIONES da los 781 MiB de `-n 4` del diagnóstico sin avisar de que sus picos no se comparan con los de esta rama. En el diagnóstico, `-n 3` dio 662 MiB y aquí 1.057; la serie, 332 MiB frente a 592. Al lado de un tope de 1.000 MiB, «781» parece cumplir. | `DECISIONES-DE-PROCESO.md:30` (estadiada); `DIAGNOSTICO-MAKE-CHECK-XDIST.md:90-93`; `XDIST-MAKE-CHECK.md:128`, `:151`. |
> | a5 | menor | La primera fila de HOLDOUT de la rama dice que se escribió «a las 11:50 ANTES del primer `make check`», pero la libreta da C1 «lanzado 11:49», con la RAM medida a las 11:49:27. La fila sí estaba estadiada a tiempo, porque C1 selló con la línea G2. Lo que falla es la hora, y una fila no se edita: basta decirlo en la fila de ERRORES. | `docs/validation/HOLDOUT-EXPOSICIONES.md:247`; `scratchpad\xdist-medidas.md:3-4`. |
>
> Comprobado sin hallazgos:
> - **Contrato.** `contrato_rama.py`: «CONTRATO: 11 ficheros dentro del contrato… / G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-03 para trabajo/xdist-make-check, estadiada», exit 0. La única comprobación del contrato es `make check`, que no ejecuto. Lo que la sustituye:
>   - El `make-check.log` de C3 da «3862 passed, 6 xfailed», «SELLO: … 804fb921c7d1…», DURACION 989 s y PICO 902 MiB.
>   - Cada SELLO de la libreta coincide con el árbol de su commit (`git rev-parse <c>^{tree}`): 8379ff0d→2e46164a, bd073350→f52e8122, 544f0f77→66ffc073, d857dfc9→e51eab30, a9bc9528→804fb921.
> - **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`.
> - **Holdout y regímenes.** Nada en `knowledge/`, `data/manifests`, el corpus ni los ADR. HOLDOUT-EXPOSICIONES solo gana 2 líneas, sin borrar ninguna (numstat 2 0); las filas están dentro de la tabla, con la fecha de hoy y la rama entera.
> - **Lo escrito tarde del 2026-12-02** se contrastó con `DIAGNOSTICO-MAKE-CHECK-XDIST.md`:
>   - una corrida en el repo real, con `--durations` (§2);
>   - cuatro en un clon con el `data/` real y sin `corpus/` (§3, `:82`, `:96`);
>   - ningún `make check` (`:9`).
>   Todo coincide con la fila.
> - **Fechas reservadas y junit.** No entra ninguna fecha reservada (grep de fechas en `git diff main`: solo upload-time de uv.lock, 2026-10-18/26 y 2026-11/12). Ningún junit en el repo (`git status --porcelain --ignored`). El anexo `comparacion.txt` lleva solo recuentos.
> - **Archivo 94.** Igual byte a byte que `main:PROJECT_STATE.md` (`diff`: «ARCHIVO_IGUAL»).
> - No aplican: ambigüedades, ADR, citas de la spec ni items de evidencia nuevos. HOLDOUT-EXPOSICIONES es el único fichero preexistente de `docs/validation/` que se toca, y solo crece.
> - **Citas del informe** comprobadas contra su fuente:
>   - `Makefile:50-51/:82/:7-10` en main;
>   - `guardia.py:2810-2815` (sin `--dist`);
>   - `pico_memoria.py:163-171`, `:184-187`;
>   - `HOJA-DE-RUTA.md:796-798`, `:815-817`, `:860-869`;
>   - `AUDITORIA-PROFUNDA-2026-11.md:1279`;
>   - `ENTORNO-CODE.md:156`, `:172`, `:223` (243 → ~1.150);
>   - `PROJECT_STATE.md:99`.
> - **Las cifras de las corridas** coinciden con las colas de `serie.log`, `n3-1.log` y `n2-{1,2,3}.log`.
> - **`git status --ignored`**: los `cmp` antes, después y tras (d) son idénticos en las cinco corridas («TODOS_IGUALES»).
> - **Bytes de la deuda:** 160 + 161 + 232 + 107 = 660, al ejecutar `deuda_bytes.py`. PROJECT_STATE pesa 23.645 bytes.
> - **uv.lock:** solo `execnet`, `pytest-xdist`, sus dos referencias y las dos wheels de grimp cp314, como declara la desviación 4.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 1 importa, 0 menor. Requisitos: 30 hechos (uno de otra forma, aceptado por el consultor), 3 parciales, 2 no hechos (pendientes).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Apertura con abrir-rama; encargo copiado; contrato; Archivo | Hecho | `docs/encargos/trabajo-xdist-make-check.md`, `contrato.yaml`; Archivo 94 idéntico |
> | 2 | Base comprobada (main, tag, CI de la base, ramas, 23.485 bytes) | Hecho | informe `:15-24`; `gh run view 47146842634` → 51f33d33, success, 16:07:36Z–16:14:51Z |
> | 3 | 0.0: las 19 afirmaciones medidas | Hecho | informe `:44-64` (0 FALSAS; MATIZ 9, 11 y 16); 16 da 42 (mi grep también da 42) |
> | 4 | La guardia medida por JSON con «< fichero» | Hecho | `scratchpad\guardia-json\g6a…g9b.json` |
> | 5 | Fila de HOLDOUT del día, antes del primer make check | Hecho (hora: a5) | `HOLDOUT-EXPOSICIONES.md:247`; G2 en C1 |
> | 6 | Condiciones de medida y RAM libre antes de cada corrida | Hecho | informe `:26-32` y tablas |
> | 7 | El criterio (a)-(e) no se mueve | Hecho | el tope de 1.000 MiB y el 0,70 intactos; `:174-185`, `:391-397` |
> | 8 | Líneas base: C1 y fase 0 con make check | Hecho | `:110-111`; los sellos coinciden con su árbol |
> | 9 | F1, serie con junit fuera del repo | Hecho | `:120-132`; `serie.log` |
> | 10 | `uv add`: xdist 3.8.0 y execnet 2.1.2 | Hecho | `:136-140`; diff de uv.lock |
> | 11 | faster-whisper, volver a mirar | Hecho | `:141-142` |
> | 12 | Tres corridas con `-n 3` | Hecho de otra forma | PARADA tras la 1.ª (1.057 MiB); declarado y aceptado (respuesta, punto 1) |
> | 13 | (d) tras cada corrida | Hecho | 54 = 18 × 3; 36 = 18 × 2 tres veces (desviación 1, `-v -p no:cacheprovider`) |
> | 14 | Comparación por nombre; al repo solo recuentos, sin fechas | Hecho | `anexos/XDIST-MAKE-CHECK/comparacion.txt` |
> | 15 | `validacion_del_repo` por worker, o «sin medir» | Hecho | `:164-165` |
> | 16 | C2 con make check en serie | Hecho | 544f0f77, sello 66ffc073 |
> | 17 | La respuesta, copiada tal cual en el encargo y en el informe | Hecho | `diff` de encargo `:133-185` contra informe `:242-294`: IGUALES |
> | 18 | `-n 3` NO CUMPLE, en el commit del punto 6 | Hecho | d857dfc9; `:174-177` |
> | 19 | Líneas base; la línea de C2 en el commit del punto 6 | Hecho | «1873 s»: 0 en 544f0f77, 1 en d857dfc9 |
> | 20 | Las wheels de grimp, como desviación con sus líneas | Hecho | `:196-205` |
> | 21 | Fila de HOLDOUT (1) escrita tarde por recuento, (2) lo de hoy | Hecho | `HOLDOUT-EXPOSICIONES.md:248`, contrastada con el DIAGNOSTICO |
> | 22 | Commit de la respuesta con make check de la sesión | Hecho | d857dfc9, sello e51eab30; `:315` |
> | 23 | F2b: serie.xml presente; tres corridas `-n 2` con segundos, pico, RAM y `git status` | Hecho | `:325-342`; logs y `cmp` comprobados |
> | 24 | F3: receta literal; comentario de `.NOTPARALLEL`; nada más | Hecho | diff del Makefile: solo el comentario y `pytest -n 2 --dist=loadfile` |
> | 25 | C3 lanzado por Aleks; (a) y (c) | Hecho | `make-check.log`: 989 s ≤ 1.048; 902 MiB ≤ 1.000; sello = árbol de a9bc9528 |
> | 26 | F4, DECISIONES: formato, NACE AQUI, alternativas, N=2 tras `-n 3`, `-n 4`/`-n auto` atribuidas, cómo en serie, index.lock, sin ids | Hecho (el index.lock, mal: a2) | `DECISIONES-DE-PROCESO.md:30` (estadiada) |
> | 27 | Informe con los dos intentos, cada uno con tabla y veredicto | Hecho | `:380-397` |
> | 28 | C4 lanzado por Aleks; (a) y (c) | No hecho (pendiente) | `make-check.log` es todavía el de C3 |
> | 29 | F5: push a `fix/` | Hecho | run 47201597434, headBranch fix/xdist-make-check, sha a9bc9528 |
> | 30 | (e): CI de Linux con un solo fallo, el aceptado | Parcial | el run sigue `in_progress` (paso «Run make check»); `uv sync --locked` ya en success |
> | 31 | Duración del job frente a la de la base | Parcial | la base, 7 min 15 s (`:404`); la de la rama, pendiente |
> | 32 | Para la orden de cierre: G.4, G.2, G.1, X-05, el 42, deuda con bytes, fila de ERRORES | Hecho | `:406-450` |
> | 33 | El informe del revisor pegado | No hecho (es este) | — |
> | 34 | El informe acaba en su estado | Parcial | `:452-454`, EN CURSO |
> | 35 | «El encargo, punto por punto» (skill entregar-rama) | Hecho de otra forma, sin declarar (b1) | solo hay «Aplicación, punto por punto» de la respuesta (`:296`) |
> | 36 | Lo que no se toca: src/, tests/, knowledge/, scripts/, .claude/, .github/, CLAUDE.md, docs/plan/ | Hecho | `git diff --name-status main...HEAD` y `--cached` |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | El encargo pedía FASE 0 y el informe no tiene la tabla «El encargo, punto por punto» de la skill entregar-rama (E5 de `trabajo/entorno-code`). Solo trae la aplicación de la respuesta del consultor. Hace falta antes de declarar la rama lista. | `grep -n "punto por punto" docs/validation/XDIST-MAKE-CHECK.md` → solo `:5`, `:244` y `:296` («### Aplicación, punto por punto») |
>
> ### Lo que no pude comprobar
> - **El make check de C4.** No lo ejecuto (escribe). El sello del árbol estadiado tampoco, porque calcularlo exigiría `git write-tree`. Sus líneas DURACION y PICO, contra (a) y (c), faltan.
> - **El criterio (e).** El run 47201597434 estaba `in_progress` en el paso «Run make check» cuando lo consulté, con una sola llamada suelta a `gh run view`. Lo que sí se ve: `uv sync --locked --group dev` terminó en success, lo que confirma el lock (desviación 4).
> - **Que C3 lo lanzara Aleks con «!».** El log no dice quién lo lanzó.
> - **El N de cada corrida en sus logs.** Los logs de `n2-*` y `n3-1` no imprimen el número de workers, solo «bringing up nodes…». Lo dan el JSON g9a, con la orden `-n 2`, y la libreta.
> - **La salida de (d).** Los recuentos 36 y 54 solo están en la libreta (`xdist-medidas.md:47`, `:54`, `:61`, `:80`). No hay un log guardado de esas corridas.
> - **Si la entrada de DECISIONES queda en ACTIVE si la CI falla.** Entra en C4 antes de conocer (e). No es hallazgo mientras la rama no se cierre.
>
> (La lista de 28 comandos que ejecutó el revisor —git de lectura, `contrato_rama.py`, `diff`, `gh run view` sueltos, `grep`, `cmp`, `tail` y Read; ningún `make check` ni pytest de la suite— va en el mensaje a Aleks; dos formas le fueron negadas por la guardia: un `python -c` en el mismo comando que `git show` y un bucle `for`; y una por `solo_lectura`: un `ls` de la documentación de git.)

## PARADA 2 · El make check de C4 no cumple (a)

| make check | Commit | RAM libre antes | Tests | DURACION (línea entera) | PICO DE MEMORIA (línea entera) | (a) ≤ 1.048 s | (c) ≤ 1.000 MiB |
|---|---|---|---|---|---|---|---|
| C4, F4 y el revisor (Makefile con `-n 2`; lo lanzó Aleks con «!») | `628a97c9` | **802 MiB (95 % en uso)**, 16:12, medida por la sesión justo antes de pedirlo | 3862 passed, 6 xfailed in 1091.94s | `DURACION de make check: 1220 s en total; por paso (s): test 1094, knowledge 119, types 2, lint 1, state 1, contracts 1, contrato 1, desellar 0, sellar 0, config 0` | PICO DE MEMORIA de make check: 909 MiB en \`test\` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 673 MiB) | **NO CUMPLE** (1.220 s = 0,81 × 1.497) | CUMPLE (909 MiB) |

Exit 0, ningún `failed`, `SELLO: make check en verde sobre el arbol e1e75a5d…`: el `make check` está
verde; lo que falla es el criterio (a), que pide **cada** `make check` con xdist ≤ 1.048 s. El commit
`628a97c9` entró con el estado «Rama lista para revisión», escrito antes de ver esta cifra: queda
superado por esta PARADA (lo dice su mensaje de commit). Por la respuesta a la PARADA, punto 2 («si
-n 2 no cumple cualquiera de los cinco, PARADA con las cifras y xdist no entra en make check»), la
rama para aquí. No se ha deshecho nada (el Makefile sigue con `-n 2`, y la entrada de
DECISIONES-DE-PROCESO en ACTIVE): eso lo decides tú.

Lo que se ve, sin investigarlo: C4 corrió con la máquina más cargada de toda la rama (802 MiB libres,
frente a 1.731-5.093 MiB del resto). El paso test pasó de 855 s en C3 a 1.094 s en C4 (+28 %); la serie
también se movió así con la carga (C2, 1.661 s de test, frente a 1.376-1.427 en las demás). Sin
diagnóstico en serie de ningún fichero: no falló ningún test.

**Todas las cifras de `-n 2`**: corridas 915, 864 y 809 s (picos 908, 912 y 910 MiB); `make check` C3
989 s (902 MiB) y C4 1.220 s (909 MiB). La CI de C3 (run 47201597434): solo el fallo aceptado; la de C4 (run
47208706536, sobre `628a97c9`): también solo `test_state_check_ok_on_real_repo` («1 failed, 3764
passed, 103 skipped in 203.29s»), job de 4 min 9 s frente a 7 min 15 s de la base. **(e) CUMPLE.**

### Lo que necesito que decidas (PARADA 2)

0. **xdist con `-n 2` y el criterio (a).** Opciones: (a) no entra en `make check`, como dice tu punto 2:
   un commit deshace el Makefile (la receta vuelve a `$(MEDIR) test -- pytest` y el comentario de
   `.NOTPARALLEL`, al de `main`) y la entrada de DECISIONES-DE-PROCESO (que pasaría a decir que no se
   adoptó, con las cifras, o sale), y `pytest-xdist` queda o sale de `dev` según digas; (b) otra cosa
   que solo puedes decidir tú (por ejemplo, que (a) se mida con otra regla de carga), con su nueva
   medida. Recomiendo (a): el criterio era de cada `make check`, la condición de medida era la laptop en
   uso normal, y C4 es una de esas condiciones; el caso de 802 MiB libres es justo el que el tope debía
   cubrir. Coste de (a): el sello sigue en unos 25 minutos; `pytest-xdist` en `dev` (si se queda)
   permite correr la suite a mano con `-n 2` en unos 14.
1. **Quién lanza el `make check` del commit siguiente.** Si (a) deshace el Makefile, el árbol vuelve a
   tener el Makefile de `main` y lo lanza la sesión; si no, Aleks con «!».

## Respuesta del consultor a la PARADA 2 (2026-12-03, criterio (a))

Copiada tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Respuesta del consultor a la PARADA 2 de trabajo/xdist-make-check (2026-12-03, criterio (a)). Cópiala tal cual al final del encargo y en el informe, y aplícala punto por punto (skill fase-cero).
>
> 0. LO QUE ACEPTO
> La PARADA 2 es correcta, y tu recomendación también. El aviso del mensaje de 628a97c9 sobre su estado «Rama lista para revisión», escrito antes de ver la cifra, queda aceptado: lo corrige el commit del punto 2.
>
> 1. XDIST CON -n 2: NO CUMPLE (a), Y NO ENTRA EN make check
> C3 cumple (989 s) y C4 no (1.220 s, tope 1.048 s); el criterio pide cada make check. Como escribí en la respuesta a la PARADA 1, no hay tercer intento en esta rama y el criterio no se mueve después de ver las cifras. Los dos intentos quedan en el informe con su veredicto por criterio: -n 3, NO CUMPLE (c); -n 2, NO CUMPLE (a), y cumple (b), (c), (d) y (e).
>
> 2. EL COMMIT QUE DEVUELVE EL MAKEFILE
> - El Makefile vuelve a ser el de main, byte a byte: «git diff main -- Makefile» tiene que salir vacío. Compruébalo antes de estadiar.
> - pytest-xdist y execnet se quedan en el grupo dev (pyproject.toml y uv.lock no se tocan): la suite se puede correr a mano con «uv run pytest -n 2 --dist=loadfile».
> - La entrada de DECISIONES-DE-PROCESO.md se reescribe como la decisión que queda: xdist NO se adopta en make check; se queda en dev para correr a mano. Con su formato (Problema; Alternativas: serie, -n 2 y -n 3 con las cifras de esta rama, y -n 4 y -n auto citadas como del diagnóstico del 2026-12-02 y de ENTORNO-CODE.md; Estado: ACTIVE), el veredicto de cada intento y la frase «Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03)». Sin ids que no existan.
> - El informe: la PARADA 2 y esta respuesta; la tabla final de los dos intentos; el Estado corregido; y, como observaciones que no son criterio, la RAM libre de cada make check (C4 con 802 MiB), el paso test de C3 y de C4, y la duración del job de la CI con xdist frente a la del run de main de la base.
> - Quién lanza el make check de este commit: con el Makefile igual al de main, la sesión. Mídelo antes con el JSON de la guardia; si aun así lo niega, lo lanza Aleks con «!» y se dice en el informe. Es un make check en serie: su línea DURACION y su línea PICO se apuntan como una línea base más, en el commit siguiente o en el del revisor.
>
> 3. F5 OTRA VEZ, SOBRE LA PUNTA
> Push con «git push origin trabajo/xdist-make-check:refs/heads/fix/xdist-make-check», CI de Linux con un solo fallo, el aceptado, y su número de run. Revisor (.claude/agents/revisor.md) sobre la rama entera, con su informe pegado al final y sus hallazgos atendidos. Si algo pasa de la medianoche, la fila de HOLDOUT del día nuevo, con la rama entera, antes de cualquier corrida o make check.
>
> 4. PARA LA ORDEN DE CIERRE (añade a la sección del informe, sin tocarlo en la rama)
> - Hoja de ruta: G.4 y G.2, xdist medido y NO adoptado, con las cifras de los dos intentos; queda instalado en dev.
> - Error del consultor, para la fila de ERRORES-RECURRENTES: el criterio (a) comparaba cada make check con xdist, con la carga que tuviera la laptop en ese momento, contra la línea base MÁS CORTA del día; en serie hubo una de 1.873 s por carga, así que la comparación no era pareja. Lección: un criterio de duración medido en una máquina en uso se escribe por parejas (la serie y el candidato seguidos, en las mismas condiciones) o con la carga acotada.
> - Propuesta para la rama de limpieza, que solo se hace si Aleks lo decide, declarando lo ya visto en esta rama: volver a medir -n 2 por parejas, con el criterio escrito antes.
> - Deuda propuesta para PROJECT_STATE, con su recuento de bytes: «pytest-xdist está en dev y no en make check (XDIST-MAKE-CHECK.md)».
>
> Al terminar: «Rama lista para revisión, NO cerrada.»

### Aplicación, punto por punto (PARADA 2)

| # | Punto | Estado |
|---|---|---|
| 0 | Lo aceptado; el aviso de `628a97c9` lo corrige el commit del punto 2 | Hecho: este commit |
| 1 | `-n 2` NO CUMPLE (a) y no entra en `make check`; sin tercer intento | Hecho: «Tabla final de los dos intentos», abajo |
| 2 | El Makefile, el de `main` byte a byte | Hecho: `git restore --source=main --worktree Makefile`; `git diff main -- Makefile`, vacío; `git hash-object Makefile` = `git rev-parse main:Makefile` = `0cb536c0be4ce57d08e009248214773910863384`, comprobado antes de estadiar |
| 2 | `pytest-xdist` y `execnet` se quedan en `dev` | Hecho: `pyproject.toml` y `uv.lock` sin tocar en este commit |
| 2 | La entrada de DECISIONES-DE-PROCESO, reescrita como la decisión que queda | Hecho: «`pytest-xdist` NO se adopta en `make check`…», con Problema, el criterio, Alternativas (la serie, `-n 3` y `-n 2` con las cifras de esta rama y su veredicto; `-n 4` del diagnóstico del 2026-12-02 y `-n auto` de ENTORNO-CODE.md), «Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03)» y Estado: ACTIVE. Sin ids de ADR, evidencia ni feedback. Sale de ella lo que solo valía con xdist en `make check` (el comentario de `.NOTPARALLEL` y el riesgo del `index.lock`) |
| 2 | El informe: la PARADA 2, esta respuesta, la tabla final, el Estado, las observaciones | Hecho: aquí y abajo. Y la Current Feature de `PROJECT_STATE.md` dice «medido … y NO adoptado» (23.710 bytes) |
| 2 | Quién lanza el `make check` de este commit | La sesión: el JSON g10 (`make check > make-check.log 2>&1`, con el Makefile de `main`) da exit 0 en la guardia. Su DURACION y su PICO, como línea base en serie, en el commit siguiente |
| 3 | F5 sobre la punta: push a `fix/`, CI, revisor | Tras este commit |
| 4 | Para la orden de cierre | Hecho: G.4 y G.2 reescritos, el error del consultor en la fila de ERRORES, la propuesta para la rama de limpieza y la deuda nueva con sus bytes (+498 en total; sale la 3) |

## Tabla final de los dos intentos

| Intento | (a) cada `make check` ≤ 1.048 s | (b) 0 diferencias | (c) pico ≤ 1.000 MiB | (d) la guarda por worker y `git status` igual | (e) CI de Linux | Veredicto |
|---|---|---|---|---|---|---|
| `-n 3` | sin `make check` (paró antes) | 0 diferencias en la corrida 1 | **NO CUMPLE**: 1.057 MiB | 54 = 18 × 3; `cmp` → 0 | sin CI | **NO CUMPLE (c)** |
| `-n 2` | **NO CUMPLE**: C3, 989 s; C4, 1.220 s | CUMPLE: 0 en las tres corridas | CUMPLE: 908, 912 y 910 MiB; C3, 902; C4, 909 | CUMPLE: 36 = 18 × 2 en las tres; `cmp` → 0 | CUMPLE: runs 47201597434 (C3) y 47208706536 (C4), solo el fallo aceptado | **NO CUMPLE (a)** |

`pytest-xdist` no entra en `make check`; queda en `dev` (3.8.0, con `execnet` 2.1.2) para correr la
suite a mano con `uv run pytest -n 2 --dist=loadfile`. La sección «Los dos intentos y su veredicto»,
más arriba, se escribió antes de C4 y queda superada por esta tabla.

## Observaciones que no son criterio

**La RAM libre antes de cada `make check`** (medida por la sesión con `GlobalMemoryStatusEx`; 16.147 MiB
en total):

| `make check` | Commit | Pasos | RAM libre antes | Paso `test` | Total |
|---|---|---|---|---|---|
| C1 | `8379ff0d` | serie | 2.883 MiB (82 % en uso) | 1.376 s | 1.497 s |
| fase 0 | `bd073350` | serie | 2.984 MiB (81 %) | 1.402 s | 1.526 s |
| C2 | `544f0f77` | serie | 2.931 MiB (81 %) | 1.661 s | 1.873 s |
| la respuesta | `d857dfc9` | serie | 1.731 MiB (89 %) | 1.427 s | 1.545 s |
| C3 | `a9bc9528` | `-n 2` | 4.478 MiB (72 %) | **855 s** | 989 s |
| C4 | `628a97c9` | `-n 2` | **802 MiB (95 %)** | **1.094 s** | 1.220 s |
| la respuesta a la PARADA 2 | `f40d534a` | serie | 1.168 MiB (92 %) | 1.900 s | 2.032 s |

- **El paso `test`** pasó de 855 s en C3 a 1.094 s en C4 (+28 %), con 3.676 MiB menos libres. En
  serie, C2 (1.661 s de `test`) también salió por encima de las demás (1.376-1.427 s), con 2.931 MiB
  libres: queda sin explicar (respuesta a la PARADA, punto 3). El de `f40d534a` (1.900 s de `test`,
  con 1.168 MiB libres), añadido después, es el más lento de la rama. De la carga de la laptop solo se
  midió la RAM libre.
- **La duración del job `python` de la CI** con xdist en `make check`: 3 min 56 s (run 47201597434,
  C3) y 4 min 9 s (run 47208706536, C4), frente a 7 min 15 s del run de `main` de la base
  (47146842634).

## Lo que se hizo con los hallazgos del revisor, segunda pasada (2026-12-03)

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado: recuadros de «Superada» en «F3 · El Makefile» (las líneas citadas son las de `a9bc9528`; en la punta, la receta de test es `Makefile:50-51`, sin `-n`), tras la tabla de C3 (las cifras de C4, en «PARADA 2») y en «F4 · La documentación» (la entrada de DECISIONES se reescribió en `f40d534a`). El cuerpo de esas secciones queda intacto |
| a2 | menor | Arreglado: la entrada de DECISIONES-DE-PROCESO cita las cinco líneas base en serie de la rama (1.497, 1.526, 1.873, 1.545 y 2.032 s) y el paso `test` en serie, 1.376-1.900 s de 1.497-2.032 s |
| a3 | menor | Arreglado: «los 23.710 de `PROJECT_STATE.md` de la rama en `f40d534a` (el commit de la respuesta a la PARADA 2)» |
| b1 | importa | Arreglado: «El encargo, punto por punto» marca las filas 20, 22 y 26 como hechas en su commit y deshechas o repetidas tras la PARADA 2, y gana las filas 29-39, una por punto de la respuesta a la PARADA 2 |
| b2 | menor | Arreglado: la propuesta para G.2 lleva las cifras de los dos intentos (1.057 MiB frente a 1.000; 1.220 s frente a 1.048 s) |
| (sin hallazgo) | — | La línea base de `f40d534a` (2.032 s, 580 MiB, con 1.168 MiB libres) entra en «Los make check en serie posteriores a C2» y en «Observaciones que no son criterio» (fila 35 del punto por punto) |

## Informe del revisor, segunda pasada (subagente `revisor`, sobre `f40d534a`, 2026-12-03), tal cual

> ## Informe del revisor · trabajo/xdist-make-check · 2026-12-03
>
> He revisado la rama entera: `main` en 51f33d33 frente a la punta f40d534a, siete commits, con el árbol limpio. La punta deja bien lo que importa: el Makefile es el de `main` byte a byte y el `make check` de la punta está sellado sobre el árbol de HEAD. Hay que arreglar una cosa de cada eje antes de entregar: el informe aún cita líneas del Makefile de C3 y describe la entrada de DECISIONES antigua, y su tabla «El encargo, punto por punto» no recoge la PARADA 2. Además hay cuatro menores.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | El informe sigue citando el Makefile de C3 como si fuera el actual, y en la punta esas citas ya no se sostienen. También describe en presente la entrada antigua de DECISIONES («corre con `-n 2`»), que ya no existe. Ninguna de esas secciones lleva aviso de superada; solo lo lleva «Los dos intentos y su veredicto». Es lo único que queda en el repo que dice que xdist está en `make check`. | `XDIST-MAKE-CHECK.md:346`: «`$(MEDIR) test -- pytest -n 2 --dist=loadfile` (`Makefile:54`)». En la punta, `sed -n 53,54p Makefile` da `state:` / `$(MEDIR) state -- botsito state check`, y la receta de test es `Makefile:50-51`, `pytest` sin `-n`. `:349` («`Makefile:7-13`»): en la punta el comentario de `.NOTPARALLEL` es el de `main` (líneas 7-10, sin xdist). `:431`, fila 20: «`Makefile:7-13`, `:54`». `:370-371`, F4: la entrada «El paso `test` de `make check` corre con `pytest -n 2 --dist=loadfile`», cuando `DECISIONES-DE-PROCESO.md` dice ahora «`pytest-xdist` NO se adopta en `make check`». `:365-366`: «El de C4 (este commit) no puede citarse…». Se arregla con un recuadro de «superada» o con «en `a9bc9528`» junto a cada cita. |
> | a2 | menor | La entrada de DECISIONES dice «las cuatro líneas base de la rama antes de los intentos», y dos de ellas son posteriores a la corrida de `-n 3`. Además, «1.500-1.900 s de cada `make check`» ya no cubre la línea base en serie de la punta (2.032 s, test 1.900). | `DECISIONES-DE-PROCESO.md:30`. C2 se lanzó a las 13:26 y la corrida de `-n 3` fue a las 13:09 (`XDIST-MAKE-CHECK.md:112`, `:146`); el de la respuesta, a las 14:17 (`:315`). `make-check.log:132`: «DURACION de make check: 2032 s en total; por paso (s): test 1900…». |
> | a3 | menor | «Sobre los 23.710 de `PROJECT_STATE.md` de la rama tras el commit de la respuesta» es ambiguo: en el informe, «la respuesta» a secas es la de la PARADA 1 (d857dfc9), donde PROJECT_STATE pesaba 23.645 bytes. Los 23.710 son de f40d534a. | `XDIST-MAKE-CHECK.md:488-489`. `git cat-file -s` da 23645 en d857dfc9, 23682 en 628a97c9 y 23710 en f40d534a. |
>
> Comprobado sin hallazgos:
> - **Contrato.** `uv run python scripts/contrato_rama.py` → «CONTRATO: 10 ficheros dentro del contrato de trabajo/xdist-make-check (…1 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-03 para trabajo/xdist-make-check, estadiada», exit 0.
>   - La comprobación `make check` no la ejecuto (escribe). En su lugar leí `make-check.log` (18:24):
>     - «3862 passed, 6 xfailed in 1896.91s»;
>     - «SELLO: make check en verde sobre el arbol a01b4569fdcd92a4733ab527d5d105b92b727a25», que es `git rev-parse HEAD^{tree}`;
>     - «DURACION de make check: 2032 s en total; por paso (s): test 1900, knowledge 124, …» y «PICO DE MEMORIA de make check: 580 MiB en `test`…».
>   - Coincide con los datos que me diste. Ningún `failed` salvo el texto de los XFAIL.
> - **El Makefile.** `git diff main -- Makefile | wc -c` → 0; `git diff HEAD -- Makefile | wc -c` → 0; `git rev-parse main:Makefile HEAD:Makefile` → `0cb536c0…` las dos veces.
> - **pytest-xdist en dev.** `pyproject.toml` lleva `"pytest-xdist>=3.8.0"` en dev. `uv.lock` trae `execnet` 2.1.2, `pytest-xdist` 3.8.0, sus dos referencias y las dos wheels de grimp cp314 (desviación 4). f40d534a no toca ninguno de los dos (`git diff --numstat 628a97c9 f40d534a`: solo Makefile, PROJECT_STATE, encargo, DECISIONES e informe).
> - **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`.
> - **Holdout y material.** Nada en `knowledge/` ni en los ADR. `HOLDOUT-EXPOSICIONES.md` solo crece: +2 líneas frente a `main`, +1 desde la apertura y 0 borradas. Las dos filas tienen la fecha de hoy y la rama entera. El `make check` de f40d534a lo cubre la fila de las 11:50 («todas las suites del día», «los de la sesión con el Makefile de `main`»).
> - **Regímenes de cambio.** Ningún fichero en `knowledge/evidence`, `knowledge/feedback`, `data/manifests` ni el corpus. HISTORIA y `contrato.yaml` no cambian desde 8379ff0d. El encargo, desde la apertura, solo gana líneas (90 0).
> - **No aplican:** ambigüedades, ADR, las tres guardias de una `cita`, ítems de evidencia nuevos e informes cerrados (solo cambia HOLDOUT-EXPOSICIONES, que es un registro y solo crece).
> - **La entrada de DECISIONES (punto 2 de la PARADA 2).**
>   - Formato: Problema; Alternativas con la serie, `-n 3` y `-n 2` con las cifras de la rama y su veredicto; `-n 4` atribuida al diagnóstico del 2026-12-02 y `-n auto` a ENTORNO-CODE.md §1, punto 1.
>   - Lleva «Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03)» y «Estado: ACTIVE».
>   - No cita ningún id de ADR, ev ni fb. Las dos rutas que cita existen. `knowledge validate` en el log: «1340 documentos: todo id citado existe».
>   - Las cifras cuadran con el informe: 727, 915/864/809 s; 1.057, 908/912/910, 902 y 909 MiB; 989 y 1.220 s; 802 MiB.
>   - «243 a unos 1.150»: `ENTORNO-CODE.md:223`, «(243 → ~1.150 MiB)»; «por defecto en `make check`»: `:227`.
> - **Cifras entre secciones.**
>   - «Observaciones», fila a fila, contra las tablas de los make check: 2.883/1.376/1.497, 2.984/1.402/1.526, 2.931/1.661/1.873, 1.731/1.427/1.545, 4.478/855/989 y 802/1.094/1.220. +28 % = 1.094/855; 3.676 = 4.478 − 802.
>   - «Tabla final» contra F2b, C3, C4 y la CI.
>   - «Para la orden de cierre» contra lo anterior. RAM libre «entre 0,8 y 5,0 GiB»: 802 MiB son 0,78 GiB y 5.093 MiB son 4,97 GiB.
> - **Bytes de la deuda.** Con `printf … | wc -c`, línea a línea: 1 → 160, 2 → 161, 4 → 290 (frente a los 183 de `PROJECT_STATE.md:99`, +107), 5 → 70. Suman +498 y 23.710 + 498 = 24.208, como dice el informe.
> - **CI.**
>   - Run 47208706536 (C4): job `python` de 21:38:10Z a 21:42:19Z = 4 min 9 s, «1 failed, 3764 passed, 103 skipped in 203.29s», y el único FAILED es `test_state_check_ok_on_real_repo`.
>   - Run 47201597434 (C3): 20:58:18Z a 21:02:14Z = 3 min 56 s (informe `:447`).
>   - Base: 16:07:36Z a 16:14:51Z = 7 min 15 s (`:406`).
> - **Citas contrastadas con su fuente.** `HOJA-DE-RUTA.md:860-869`, con «Y volver a medir `pytest-xdist` con la cifra nueva de E3 (respuesta 1).» en `:866`; `:815-817`; `AUDITORIA-PROFUNDA-2026-11.md:1279` (X-05); `PROJECT_STATE.md:99` (183 bytes). Todas se sostienen. Las de `Makefile:54` y `:7-13` no (a1).
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 1 importa, 1 menor. Requisitos: 19 hechos, 3 parciales, 2 no hechos (pendientes de F5), 1 no aplica.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Las dos respuestas del consultor, tal cual en el encargo y en el informe | Hecho | `diff` de encargo `:191-217` contra informe `:672-698` → IGUALES2; de `:133-185` contra `:242-294` → IGUALES1 |
> | 2 | Lo que no cambia: src/, tests/, knowledge/, scripts/, .claude/, .github/, CLAUDE.md, docs/plan/; y el sello y el orden de los pasos | Hecho | `git diff main...HEAD --stat -- docs/plan … CLAUDE.md Makefile` → vacío; Makefile igual al de `main` |
> | 3 | El encargo y la PARADA 1 hasta C4: apertura, 0.0, F1, F2, F2b, C1-C4, filas de HOLDOUT | Hecho | Lo revisé en la pasada anterior; en esta recomprobé las cifras, el anexo `comparacion.txt` (0 diferencias en n3-1 y n2-1/2/3) y el run de C4 |
> | 4 | P2-0: el aviso de 628a97c9 lo corrige el commit del punto 2 | Hecho | Mensaje de f40d534a: «Corrige el estado «Rama lista para revision» con que entro 628a97c9»; Estado en `:749` |
> | 5 | P2-1: los dos intentos con su veredicto por criterio | Hecho | `:716-719`: `-n 3` NO CUMPLE (c); `-n 2` NO CUMPLE (a) y CUMPLE (b), (c), (d) y (e) |
> | 6 | P2-2: el Makefile, el de `main` byte a byte | Hecho | `git diff main -- Makefile` vacío; blob 0cb536c0 igual en `main` y en HEAD |
> | 7 | P2-2: xdist y execnet se quedan en dev; pyproject.toml y uv.lock sin tocar | Hecho | numstat 628a97c9..f40d534a sin esos ficheros; diff frente a `main` con xdist en dev |
> | 8 | P2-2: la entrada de DECISIONES, reescrita, con su formato, las alternativas atribuidas, NACE AQUI y ACTIVE, sin ids que no existan | Hecho (a2) | `DECISIONES-DE-PROCESO.md:30` |
> | 9 | P2-2: en el informe, la PARADA 2 y esta respuesta | Hecho | `:630-698` |
> | 10 | P2-2: la tabla final de los dos intentos | Hecho | `:714-723` |
> | 11 | P2-2: el Estado corregido | Hecho | `:749`, «Rama NO lista para revisión» mientras falta F5; PROJECT_STATE `:10`, «NO adoptado», y `state check` OK en el log |
> | 12 | P2-2: las observaciones (la RAM de cada make check, el paso test de C3 y C4, el job de la CI frente a la base) | Hecho | `:725-745` |
> | 13 | P2-2: el make check del commit lo lanza la sesión, medido antes con el JSON de la guardia | Hecho (el JSON no lo vi) | `:710` (g10, exit 0); el log sella el árbol de HEAD |
> | 14 | P2-2: la DURACION y el PICO de ese make check, como línea base más | Parcial (permitido: «en el commit siguiente o en el del revisor») | Aún no están en el informe: «2032 s», 0 coincidencias en `XDIST-MAKE-CHECK.md` |
> | 15 | P2-3: push a `fix/` | Hecho | `gh run list --branch fix/xdist-make-check`: run 47227101652, headSha f40d534a |
> | 16 | P2-3: CI de Linux con un solo fallo, el aceptado, y su número de run | Parcial | El run 47227101652 está `in_progress` |
> | 17 | P2-3: el revisor, con su informe pegado y sus hallazgos atendidos | No hecho (es este) | — |
> | 18 | P2-3: la fila del día nuevo si algo pasa de la medianoche | No aplica por ahora | El log es de las 18:24 del 2026-12-03 |
> | 19 | P2-4: G.4 y G.2, medido y NO adoptado, con las cifras, y queda en dev | Hecho (b2) | `:464-475` |
> | 20 | P2-4: el error del consultor para ERRORES-RECURRENTES | Hecho | `:516-520`, con su lección |
> | 21 | P2-4: la propuesta para la rama de limpieza | Hecho | `:523-525` |
> | 22 | P2-4: la deuda nueva con sus bytes | Hecho | `:503-504` (70 bytes, medido); total +498 |
> | 23 | P2-4: nada de eso aplicado en la rama | Hecho | `docs/plan/` y `ERRORES-RECURRENTES.md` sin diff frente a `main` |
> | 24 | «El encargo, punto por punto» al día | Parcial (b1) | `:408-439` |
> | 25 | «Rama lista para revisión, NO cerrada» | No hecho (pendiente de 14, 16 y 17) | `:749` |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | La tabla «El encargo, punto por punto» no recoge la PARADA 2: da por hechas cosas que la punta ya deshizo, y por hecha la revisión de la punta, que aún falta. No tiene filas propias para el punto 2 de la PARADA 2. Esos puntos están en «Aplicación, punto por punto (PARADA 2)» (`:700-712`), pero la tabla de la skill `entregar-rama` es la que lee el consultor. | `:431`, fila 20: «F3: la receta literal… \| Hecho \| `Makefile:7-13`, `:54`», y el Makefile ya es el de `main`. `:433`, fila 22: «F4: la entrada de DECISIONES-DE-PROCESO \| Hecho», y la entrada se reescribió. `:437`, fila 26: «F5: el revisor, su informe pegado y sus hallazgos atendidos \| Hecho», y la pasada sobre la punta es esta. |
> | b2 | menor | El punto 4 pide «G.4 y G.2, xdist medido y NO adoptado, con las cifras de los dos intentos». La propuesta para G.2 da el motivo de cada intento («`-n 3` por el pico, `-n 2` por la duración de C4») pero no sus cifras, y remite a G.4, que sí las lleva. | `:473-475` |
>
> ### Lo que no pude comprobar
> - **El JSON g10 de la guardia** y que el make check de f40d534a lo lanzara la sesión: está en el scratchpad de la sesión y el log no dice quién lo lanzó. Lo que sí se ve: el sello es el árbol de HEAD (a01b4569…) y el Makefile es el de `main`.
> - **La RAM libre de 1.168 MiB a las 17:50:** no está en ningún fichero que yo pueda leer. Cuadra con el reloj: 17:50 + 2.032 s ≈ 18:24, la hora del log.
> - **La CI de la punta (run 47227101652):** `in_progress` en la única consulta suelta. El criterio (e) de la punta queda abierto, aunque con el Makefile de `main` la CI corre en serie y ya no decide nada de xdist.
> - **Las cifras del diagnóstico del 2026-12-02** (610 s, 781 MiB, 662 y 332 MiB): están fuera del repo, en el scratchpad de otra sesión. No lo abrí; lo había contrastado la pasada anterior.
> - **El `make check` mismo:** no lo ejecuto (escribe). Tampoco la suite ni `git hash-object`, que `solo_lectura` niega; en su lugar, `git rev-parse main:Makefile HEAD:Makefile` y `git diff`.
> - Para el commit siguiente, sin ser hallazgo: la línea base de la punta, 2.032 s en serie con 1.168 MiB libres, es la más lenta de la rama y más lenta que C4 con xdist (1.220 s). No cambia el tope de (a), porque la menor sigue siendo 1.497 s, pero entra en «Los make check en serie posteriores a C2» y en «Observaciones que no son criterio», y deja corto el «1.500-1.900» de DECISIONES (a2).
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 2. Read `docs/encargos/trabajo-xdist-make-check.md`
> 3. `git diff main -- Makefile | wc -c; git diff main...HEAD -- pyproject.toml uv.lock; cat contrato.yaml; git diff --name-status main...HEAD`
> 4. `uv run python scripts/contrato_rama.py`
> 5. Read `docs/validation/XDIST-MAKE-CHECK.md` (1-443 y 443-750)
> 6. `git diff main...HEAD -- docs/runbooks/DECISIONES-DE-PROCESO.md PROJECT_STATE.md docs/validation/HOLDOUT-EXPOSICIONES.md`
> 7. Grep (recuento) de `xdist|-n 2 --dist|-n 3 --dist` en el repo, sin corpus, data ni knowledge
> 8. `grep -n xdist` en PROJECT_STATE, contrato, HISTORIA, ERRORES-RECURRENTES y HOJA-DE-RUTA; `git diff main...HEAD --stat -- docs/plan docs/runbooks/ERRORES-RECURRENTES.md src tests knowledge scripts .claude .github CLAUDE.md Makefile`
> 9. `git hash-object Makefile …`: negado por `solo_lectura`; lo sustituye el 10
> 10. `git rev-parse main:Makefile HEAD:Makefile && git rev-parse HEAD^{tree} && git diff HEAD -- Makefile | wc -c && git log -1 --format=%B f40d534a`
> 11. `ls -la make-check.log && grep -nE "SELLO|PICO DE MEMORIA|DURACION|passed|failed|CONTRATO|G2:" make-check.log`
> 12. `sed -n 95,130p make-check.log`
> 13. Read `docs/runbooks/DECISIONES-DE-PROCESO.md` (1-27)
> 14. `sed -n 1,16p Makefile && sed -n 48,56p Makefile && wc -c PROJECT_STATE.md && sed -n 99p PROJECT_STATE.md | wc -c`
> 15. `printf '%s\n' '<cada línea de deuda>' | wc -c` (cuatro veces)
> 16. `diff` de las dos respuestas, encargo contra informe
> 17. `git diff --numstat 8379ff0d HEAD -- encargo HOLDOUT`; `git diff --numstat 628a97c9 f40d534a`; las líneas borradas del informe en f40d534a
> 18. `gh run list --branch fix/xdist-make-check --limit 5 --json …` (una consulta)
> 19. `gh run view 47208706536 --json jobs --jq …`
> 20. `gh run view 47208706536 --log-failed | grep -E "FAILED|passed|failed"`
> 21. Grep en `docs/validation/ENTORNO-CODE.md` (243, 1.150, «por defecto en `make check`»)
> 22. Read `docs/validation/anexos/XDIST-MAKE-CHECK/comparacion.txt`
> 23. `git show a9bc9528:Makefile | sed …; sed -n 53,54p Makefile; grep -n "Makefile:" docs/validation/XDIST-MAKE-CHECK.md`
> 24. Un bucle `for` con `git cat-file -s`: negado por la guardia (`for c` no está en `NOMBRES_DE_ENTORNO`); lo sustituye el 25
> 25. `git cat-file -s d857dfc9:PROJECT_STATE.md && … 628a97c9 … && … f40d534a … && git diff --numstat 8379ff0d HEAD -- docs/state/HISTORIA.md contrato.yaml`
> 26. `sed -n 1279p AUDITORIA-PROFUNDA-2026-11.md | cut -c1-400; sed -n 860,869p HOJA-DE-RUTA.md; sed -n 813,818p HOJA-DE-RUTA.md`

## Estado

xdist medido y NO adoptado en `make check` (`-n 3` NO CUMPLE (c); `-n 2` NO CUMPLE (a)); queda en `dev` para correr a mano. El Makefile, el de `main`.

Rama lista para revisión, NO cerrada.
