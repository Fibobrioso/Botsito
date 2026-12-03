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

El de C2 (este commit) no puede citarse en su propio informe: va en el mensaje a Aleks y en el
informe del commit siguiente.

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

## Estado

PARADA tras la corrida 1 de F2 (criterio (c)): espero tu respuesta. Rama NO lista para revisión.
