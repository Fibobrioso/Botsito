# LIMPIEZA-TESTS-CI · el test intermitente, la CI, el reloj y los documentos desfasados

> PLANTILLA: informe de la rama `trabajo/limpieza-tests-ci`. Estado: EN CURSO (el estado, también al
> final). La base, la 0.0, el auditor, la línea base, cada punto con lo que se hizo y cómo se vio rojo
> su test, las desviaciones respecto a P-G, los dos runs de la CI con la duración del paso de ffmpeg,
> lo que no se pudo medir o decidir, «Para la orden de cierre» y el informe del revisor se escriben
> aquí según avanza la rama.

Rama `trabajo/limpieza-tests-ci`, abierta el 2026-12-05 desde `main` en a32f9477 (el commit de estado
sobre el merge a39c4396 del tag `stable/F40b-validar-en-lote`). Encargo:
`docs/encargos/trabajo-limpieza-tests-ci.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio. Tag
previsto al cerrar: F40c (no se crea en esta rama). Es una excepción al reparto de
`docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks del 2026-12-05.

Esta rama no mira material: ningún fotograma, ninguna transcripción, ningún libro.

## La base, comprobada al abrir (2026-12-05, 10:08, reloj de la máquina)

- `git fetch origin`; `git status --short` vacío; `git rev-parse main origin/main` →
  `a32f94779cf227e134cbef2cd97bb62c4a2c65e6` dos veces.
- `git rev-parse main^1` y `git rev-parse "stable/F40b-validar-en-lote^{commit}"` →
  `a39c4396faf24ebc682f58ed09c142a5e1096be6` dos veces; la última línea `- Tag: ` de HISTORIA es
  `stable/F40b-validar-en-lote`; `git ls-remote --tags origin stable/F40b-validar-en-lote` → objeto
  tag `ce00a60b…`.
- La CI de `main`, con un `gh run view` suelto: run 47532587467, `headSha` a32f9477…, `completed`,
  `success`.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 24016.

## La apertura y la línea base

Commit `4bcd15f8` (`chore(rama): abre trabajo/limpieza-tests-ci …`). Antes del `make check`: `state
check` en verde, `CONTRATO:` y `G2:` en verde, y `knowledge validate` sin `ERROR` (log en la carpeta de
trabajo de la sesión). **La línea base**, del `make-check.log` de la apertura (lanzado después del
`date` de las 10:10; mientras corría trabajaba el subagente `auditor-encargo`, que solo lee):

    3923 passed, 6 xfailed in 1349.80s (0:22:29)
    SELLO: make check en verde sobre el arbol 0e9abb663b206e0cfb34d3363fe7e2013580dca3
    DURACION de make check: 1378 s en total; por paso (s): test 1351, knowledge 22, types 1, state 1, lint 1, contracts 0, contrato 0, sellar 0, config 0, desellar 0
    PICO DE MEMORIA de make check: 581 MiB en `test` (suma de sus procesos, memoria comprometida, Windows; el mayor proceso, 558 MiB)

## Fase 0

Los dos documentos de partida se leyeron enteros antes de empezar: P-G.md (507 líneas) y
2-VERIFICACION-LIMPIEZA.md (la verificación del 2026-12-05). Son propuesta: ningún parche se aplica a
ciegas ni se da por medida ninguna de sus cifras.

### 0.0 · Afirmaciones del consultor

| # | Afirmación | Veredicto | Evidencia (medida en esta sesión) |
|---|---|---|---|
| 1 | La base | CIERTA | «La base, comprobada al abrir», arriba. |
| 2 | Technical Debt lleva las dos líneas (el test intermitente y ffmpeg) y la del exportador de F17 que nombra el runbook | CIERTA | `PROJECT_STATE.md:149` «- test_guardia_falsos_positivos falla a veces por el nombre aleatorio de una carpeta temporal.»; `:152` «- La CI de Linux se cuelga a veces instalando ffmpeg …»; `:157` «- ExportarTicksFTMO.mq5 pide la M1 con CopyRates una vez, … el runbook F17-HISTORIAL.md no avisa de «Max bars in chart» …» (una línea antes que en P-G y en la verificación, que las ponían en :150, :153 y :158). |
| 3 | `test_registro_accessors.py` exige que HANDOFF exista, lleve «botsito spec status» y ninguna versión de manifiesto | CIERTA, con MATIZ | `tests/contract/test_registro_accessors.py:202-212`: `read_text` del fichero (`:204`; si falta, excepción), la cadena exacta «`` `botsito spec status` ``» CON sus comillas invertidas (`:205`) y ningún `manifiesto \d+\.\d+\.\d+` (`:208`). HANDOFF ya la lleva (`docs/HANDOFF.md:858`). |
| 4 | El hook de arranque tiene timeout 10 y el test le exige menos de 2 s | CIERTA | `.claude/settings.json:68-69` (`estado_sesion.py`, `"timeout": 10`); `tests/unit/test_estado_sesion.py:223` «assert segundos < 2, segundos». |
| 5 | `test_push_atomico.py` solo mira los `git push` de los bloques de código; `test_hooks_utf8.py` también fija texto de RITUAL; ningún otro test fija dónde entra el párrafo | CIERTA | `tests/unit/test_push_atomico.py:110-123` (`_lineas_de_codigo`, `_pushes`): exactamente un `git push` en bloque en RITUAL, el atómico (`:126-129`), y lo mismo para TODOS los runbooks, también `F17-HISTORIAL.md` (`:132-141`); `tests/unit/test_hooks_utf8.py:185-188`: RITUAL lleva «PYTHONUTF8» y no «PYTHONUTF8=1 git commit». El auditor buscó los demás: ningún otro test lee RITUAL.md (`test_guardia_claude.py:1108` y `test_guardia_ci.py:80` usan literales). |
| 6 | El paso de ffmpeg no tiene límite ni reintentos; el único límite es el del job, 20 min | CIERTA | `.github/workflows/ci.yml:16` «timeout-minutes: 20»; `:24` «- run: sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg». |
| 7 | `historial_real.py` no lo recoge la corrida normal | CIERTA | Medido en `trabajo/validar-en-lote` (VALIDAR-EN-LOTE.md, F3: `pytest --collect-only -q tests/contract` no lo lista); no empieza por `test_` y `pyproject.toml` no cambia `python_files`. |
| 8 | La verificación dice rehacer e.2, e.3 y borrar HANDOFF, y que las cifras de bytes de P-G son de un commit anterior: nada de eso entra | CIERTA, con MATIZ | `C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-05\2-VERIFICACION-LIMPIEZA.md`, «Por rehacer». Matiz: «Por rehacer» trae también «a.2, matiz» (un sufijo que acabe en «data»), que toca a A, que sí entra; el arreglo de solo cifras lo cubre. Y de las cifras de P-G solo fallan los totales; las de cada línea (95, 148, 61) siguen valiendo. |
| 9 | La línea del exportador mide 196 bytes y ACORTADA pide más de 200 | CIERTA | `sed -n 157p PROJECT_STATE.md \| wc -c` → 196; `docs/state/README.md:80` «una línea de Technical Debt de más de 200 bytes», medidos «con el salto de linea» (`:88-89`). |
| 10 | `state check` comprueba «Tests Currently Passing» | CIERTA | `src/botsito/cli.py:82-93` (`contar_tests`: funciones `test_*` de `tests/**/test_*.py`, por AST) y `:130-137`. |

### El auditor (`auditor-encargo`)

47 afirmaciones: 30 correctas, 2 incorrectas y 15 con matiz, y 13 cosas que el repo pide y el encargo
no recoge. Ninguna cambia el encargo ni es una FALSA de la 0.0.

**Las dos incorrectas, y qué hace la rama:**
- **A: «la línea de deuda no sale: se reescribe»** choca con `docs/state/README.md:71-72` («lo que se
  queda no se resume ni se reescribe») y con el propio punto F. Solo aplicaría si A no reprodujera el
  fallo; forzando el nombre se reproduce (A, abajo), así que no hace falta.
- **D: la lista de «otras menciones de HANDOFF» está incompleta**: falta `docs/README.md:11`
  («`HANDOFF.md`: resumen para retomar… Se actualiza DENTRO de la rama de cada funcionalidad antes del
  merge»), la misma regla que D retira. Está fuera del contrato: no se toca, y va a «Lo que no se pudo
  medir o decidir» y a «Para la orden de cierre».

**Los matices que cambian algo en la rama:** A no tiene por qué cazarlo una regla de la guardia: el
primer síntoma es el `assert` del propio fixture (`test_guardia_falsos_positivos.py:101`); la rama
mide las dos cosas (A, abajo). D y E no traen test nuevo (los sostienen `test_registro_accessors.py` y
`test_manifiestos_f17_ordenes.py`), y se dice en cada punto. La línea nueva del exportador tiene que
apuntar a su informe y declarar el pago parcial como excepción.

**Lo que el repo pide y el encargo no recoge** (H1-H13), con lo que hace la rama:

| # | Qué | Qué hace la rama |
|---|---|---|
| H1 | `docs/README.md:11` manda actualizar HANDOFF en cada rama | Fuera del contrato: declarado, para la orden de cierre |
| H2 | MASTER_PLAN §F (`:196-199`) conserva las falsedades que D corrige en HANDOFF, y `:203-204` dice que los comandos sobre `main` los ejecuta el usuario | Solo se toca la frase de HANDOFF (`:210-213`), como dice el encargo; lo demás, declarado |
| H3 | Los README de `mql5/Scripts`, `mql5/Include/Botsito` y `mql5/tester` (protegidos) dicen lo mismo de falso que `mql5/README.md`, más un «journal v1» | El `mql5/README.md` nuevo no remite a ellos como si fueran ciertos; declarados |
| H4 | `docs/runbooks/F17-HISTORIAL.md:66` repite «escrito a mano con `sha256sum`»; `:14`, el tiempo «no está medido»; `:3`, la prueba «que se active después» | E.4 solo añade los dos avisos; lo demás, declarado |
| H5 | El «Arranque» de README.md manda `make check` sin fichero de salida, contra CLAUDE.md | Se corrige al reescribir README.md (D) |
| H6 | Tres `skip` que ya no pueden saltar, para «una rama de limpieza» (AUDITORIA-2026-11-21.md, C3) | No entran (tests existentes fuera del contrato): declarados |
| H7 | Dos notas de XDIST-MAKE-CHECK.md para «la rama de limpieza» (`-n 2` por parejas; los 42 ficheros de test que lanzan git) | No entran: declaradas |
| H8 | ERRORES-RECURRENTES:82: «Si se repite, rama propia para el workflow» | El commit propio de B lo cumple en la práctica; declarado |
| H9 | La línea nueva de F17 apunta a su informe; el pago parcial, como excepción | En la propuesta del punto F |
| H10 | En `main` no se cancela por concurrencia; el merge no tiene run propio (el borrador de P-G habla de «el run del merge») | El párrafo de B no repite esa frase |
| H11 | Ningún test de la guardia cubre `gh run cancel`, y `test_guardia_claude.py` (existente) no se puede tocar | Medido con el JSON de la guardia (B); declarado |
| H12 | El grabador de F17 vence hacia el 2026-12-17 y su rama tiene que leerlo antes | Declarado para la orden de cierre |
| H13 | El cierre lleva el registro de HISTORIA y la fila de ERRORES-RECURRENTES | «Para la orden de cierre» |

**El cuelgue de la CI de `main` del 2026-12-03** (encargo, «De dónde viene») no está en el repo
(auditor, 8). Consulta suelta de esta sesión: `gh run view 47246608414` → `headSha` e18477df…,
`attempt` 2, `conclusion` `success`, de 01:48:36Z a 02:17:19Z del 2026-12-04 (el 2026-12-03 en hora de
Lima). Es un dato de GitHub, no del repo.

### Lo que la guardia deja, medido antes de B

Pasando el comando por JSON a `.claude/hooks/guardia.py` (el de `main`), sin ejecutarlo:
`gh run cancel 47532587467` → sale con 0 (lo deja); `gh run rerun 47532587467` → sale con 0. Lo que
no se puede medir así es el clasificador de permisos de Claude Code: si negara alguno, lo lanza Aleks
con «!», y el párrafo de RITUAL lo dice.

El `make check` del commit de la fase 0 (`e684f652`): `3923 passed, 6 xfailed`; `DURACION de make
check: 1241 s en total; por paso (s): test 1216, knowledge 22, …`; `PICO DE MEMORIA … 575 MiB`.

## A · El test intermitente

**El mecanismo, sin azar.** El fixture `base` de `tests/unit/test_guardia_falsos_positivos.py`, en
Windows (el temporal de pytest lleva `AppData\`, que casa con el fragmento `data\\`), creaba la carpeta
del repo inventado con `tempfile.mkdtemp(prefix="gfp-", dir=Path.home())`: 8 caracteres de
`[a-z0-9_]` al azar (`Python312\Lib\tempfile.py:135` y `:140`). Ensayo en el árbol de la rama, deshecho
después con `git checkout --`: con un nombre FORZADO, `gfp-forzadoxlsx`, el test
`test_f2_cmp_con_un_fichero_protegido_se_niega_por_la_lectura` sale con `AssertionError: la carpeta
limpia no lo es`, en el `assert` del propio fixture (`:101`), antes de llamar a la guardia; y la
carpeta se queda en la del usuario, porque ese `assert` va antes del `try` que la borra.
- **El fragmento** es «xlsx», de la lista `SENSIBLES` de la guardia (`.claude/hooks/guardia.py:4512`).
- **Qué regla de la guardia lo caza**: ninguna regla que decida un comando. Con el `assert` quitado y
  el mismo nombre forzado, el fichero entero da `48 passed, 6 xfailed`: los comandos de esos tests
  no se niegan por el fragmento. Lo único que falla es el `assert` del fixture, que comprueba la
  lista `SENSIBLES` de la guardia.
- **El fallo real fue este.** En la carpeta del usuario sigue `C:/Users/USER/gfp-bfdxlsx2`, vacía,
  con fecha del día del fallo que registra ACTIVAR-SESION-07.md: el sufijo aleatorio, «bfdxlsx2»,
  contiene «xlsx». No se borra en esta rama (está fuera del repo); se dice para Aleks.

**El arreglo** (P-G a.5, con dos cambios): `_carpeta_limpia()` crea `Path.home() /
f"gfp-{os.getpid()}-{next(_CARPETAS)}"`, sin azar y solo con cifras, y sale el `import tempfile`.
Primer cambio frente a P-G: si el nombre ya existe (una corrida cortada, un pid reutilizado), prueba
el número siguiente en vez de fallar, que habría sido otro fallo intermitente. Segundo: lo cubre ya
el «a.2, matiz» de la verificación (un sufijo que acabara en «data»), porque no queda ninguna letra.
El `assert` del fixture se queda.

**Los tests** (2 funciones nuevas en el mismo fichero):
`test_la_carpeta_limpia_no_lleva_azar_ni_fragmento_sensible` (dos carpetas distintas, en la del
usuario, con `gfp-\d+-\d+` y ningún fragmento) y `test_la_carpeta_limpia_salta_un_nombre_que_ya_existe`
(con el contador parcheado a 10⁶ y esa carpeta ya creada, da la siguiente).

**Cómo se vio rojo**: antes del arreglo, en el árbol de la rama, con `_carpeta_limpia` hecha con la
creación de antes (`mkdtemp`), los dos fallan: `AssertionError: gfp-_yefiadc` y `AssertionError:
gfp-vvn3r54v` (nombres con azar). Con el arreglo: el fichero entero, `50 passed, 6 xfailed`, y ninguna
carpeta `gfp-*` nueva en la del usuario. ruff y mypy, en verde.

El `make check` del commit de A (`1ab0fbf8`): `3925 passed, 6 xfailed`; `DURACION de make check: 1182
s en total; por paso (s): test 1156, knowledge 22, …`; `PICO DE MEMORIA … 576 MiB`.

## B · La CI: el paso de ffmpeg y qué hacer con un run colgado

**El paso de ffmpeg** (`.github/workflows/ci.yml`): pasa de una línea sin límite a un paso con nombre,
`timeout-minutes: 8` (el del job sigue en 20) y tres intentos de 120 s; antes de cada intento, `sudo
dpkg --configure -a || true` recompone lo que un intento matado deje a medias.
**Desviación de P-G b.2**: P-G ponía `timeout --kill-after=10 120 sudo sh -c '…'`, con `timeout` FUERA
de `sudo`. Así `timeout` corre sin ser root y no puede matar los procesos de root que lanza `sudo`
(`apt-get`): si `apt` se cuelga, la señal no llega. Aquí va dentro: `sudo timeout --kill-after=10 120
sh -c '…'`. Tres intentos de 120 + 10 s caben en los 8 minutos del paso. Que funcione en un runner de
verdad solo se ve en la CI de `fix/` (F6).

**El test** (nuevo, `tests/unit/test_ci_workflow.py`, 2 funciones): lee el workflow con `yaml.safe_load`;
`test_el_paso_de_ffmpeg_lleva_limite_propio_menor_que_el_del_job` (un solo paso con `apt-get install`,
con `timeout-minutes` entero y menor que el del job) y
`test_el_paso_de_ffmpeg_reintenta_con_timeout_y_recompone_dpkg` (un bucle de al menos dos intentos, un
`timeout` con sus segundos, `dpkg --configure -a`, y los segundos de todos los intentos, con su margen,
por debajo del límite del paso). **Cómo se vio rojo**: escrito antes del cambio, con el `ci.yml` de
`main`, los dos fallan (`AssertionError: {'run': 'sudo apt-get update -qq && sudo apt-get install -y -qq
ffmpeg'}`); con el cambio, `2 passed`.

**El párrafo de RITUAL.md**, en prosa y sin bloque de código, justo después de la puerta de la CI de
`main` («La CI que cuenta es la del `docs(state)`…»): si un run (de `main` o de `fix/<rama>`) no
registra ningún paso en diez minutos, no es un resultado ni se espera al límite del job: `gh run cancel
<run>` y, en otra llamada, `gh run rerun <run>`, con una consulta suelta cada vez; el criterio es el
mismo que el del pasaje de la CI de `fix/` («Antes del merge: la CI de Linux», que no se repite ni se
cambia), aplicado a `main` y sin esperar al límite; el veredicto que cuenta sigue siendo el del commit
de estado, y se anota qué run se canceló, a qué minuto y que se relanzó. **Lo que dice de un runner que
no arrancó**: el límite del paso de ffmpeg no lo arregla (no hay ningún paso que limitar); lo cubre
solo este párrafo. La guardia deja los dos comandos sueltos (fase 0, medido por JSON); si el
clasificador negara alguno, lo lanza Aleks con «!», y el párrafo lo dice. No repite la frase del
borrador de P-G sobre «el run del merge»: el merge no tiene run propio (auditor, H10).
`tests/unit/test_push_atomico.py` y `tests/unit/test_hooks_utf8.py`, sin tocar, pasan con el párrafo
(con el test nuevo, `11 passed`).

El `make check` del commit de B (`debde53d`): `3927 passed, 6 xfailed`; `DURACION de make check: 1407
s en total; por paso (s): test 1370, knowledge 34, …`; `PICO DE MEMORIA … 576 MiB`.

## C · El reloj: el tope del hook de arranque y el plazo de hypothesis

**El tope** (`tests/unit/test_estado_sesion.py`, uno de los dos tests existentes que el encargo deja
tocar): el `< 2` de `test_nunca_bloquea_y_es_rapido` pasa a `< TOPE_SEGUNDOS`, una constante del módulo
igual a 5 (decisión del consultor) con su porqué en un comentario. **El test nuevo**,
`test_el_tope_es_menor_que_el_timeout_del_hook` (mismo fichero), lee `.claude/settings.json` con
`json` (solo lo lee: `.claude/` no se toca), busca el único hook de `SessionStart` cuyo comando nombra
`estado_sesion.py` y exige que su `timeout` (hoy 10) sea mayor que el tope. **Cómo se vio rojo**: con
el tope de antes (2), el test nuevo habría pasado, así que se vio rojo por mutación, en el árbol de la
rama y deshecha con `sed` antes de seguir: con `TOPE_SEGUNDOS = 10`, `AssertionError: (10, 10)`.

**El perfil de hypothesis** (`tests/conftest.py`): `settings.register_profile("botsito",
deadline=None)` en el nivel del módulo y `settings.load_profile("botsito")` en `pytest_configure`,
antes de la guarda del holdout. **Afecta a todos los tests de hypothesis de la suite, no solo a los
que fallaban**: hoy hay 9 `@given` en `tests/`; 4 ya llevaban `@settings(… deadline=None)`
(`test_agregacion.py:305`, `test_laminas_registro.py:192` y `:270`, `test_valores.py:54`) y 5 no
(`test_audio.py:68`, `test_evidence.py:218`, `test_feedback.py:193`, `test_valores.py:45`,
`test_velas.py:174`). **Matiz frente al encargo** («los cinco que fallaban con la laptop cargada»):
esos cinco son los que no llevaban el parche, no cinco que fallaran. El repo solo registra un
`Flaky`/`DeadlineExceeded`, el de `test_valores.py` en el cierre de F38n (`test_valores.py:50-54`;
ACTIVAR-SESION-06-MOTOR.md:187), en un test que ya lleva su `@settings`. Ninguno de los cinco tiene
un fallo registrado: el perfil los cubre por prevención. (La verificación contaba «ocho tests con
hypothesis»; con el Grep de hoy son nueve `@given`.)

**Medido al escribirlo** (hypothesis 6.167.1, su `_settings.py`): en GitHub Actions
(`GITHUB_ACTIONS=true`), hypothesis carga sola su perfil `ci`, que ya no tiene plazo y además fija
`derandomize=True`, `database=None` y `suppress_health_check=[too_slow]`. Un perfil registrado sin
`parent` hereda del perfil activo cuando se registra, así que en la CI `botsito` es `ci` sin cambios,
y en local es `default` sin plazo. Si se hubiera fijado `parent=default`, la CI habría pasado a usar
azar; eso no se hace.

**El test nuevo** (`tests/unit/test_hypothesis_perfil.py`, 2 funciones):
`test_la_suite_corre_con_el_perfil_sin_plazo` (el perfil existe sin plazo y el activo no tiene plazo)
y `test_el_perfil_no_cambia_nada_mas_que_el_plazo` (ejemplos, azar, base de datos y comprobaciones de
salud iguales a los del perfil del que hereda: `ci` si `is_in_ci()`, `default` si no). **Cómo se vio
rojo**: escrito antes de tocar `conftest.py`, los dos fallan con `InvalidArgument: Profile 'botsito'
is not registered`; con el cambio, `2 passed`. **La rama de la CI no se pudo ejecutar en local**: la
guardia niega `GITHUB_ACTIONS=true` delante de `uv run` (no está en `NOMBRES_DE_ENTORNO`) y propone
«sin esa variable», que es lo que se hace. La ejecuta la CI de `fix/` (F6), donde GitHub pone esa
variable.

Con los cambios: `test_estado_sesion.py`, `test_hypothesis_perfil.py`, `test_valores.py` y
`test_agregacion.py`, `53 passed`; ruff y mypy, en verde.

El `make check` del commit de C (`091055d2`): `3930 passed, 6 xfailed`; `DURACION de make check: 1417
s en total; por paso (s): test 1383, knowledge 29, …`; `PICO DE MEMORIA … 577 MiB`.

## D · Los documentos desfasados

Sin test nuevo: no hay nada ejecutable que sujetar. Los sostienen los tests que ya leen estos
ficheros, que no se tocan: `test_registro_accessors.py`, `test_tree.py`, `test_ids_citados.py`,
`test_hoja_de_ruta.py`, `test_documentos_vivos.py` y `test_revisor.py`, que pasan con los cambios
(`115 passed`). Los dos README se escribieron en la carpeta de trabajo y se copiaron: 0 bytes CR en
los dos (medido con Python).

**`README.md`, reescrito.** «Cómo orientarse» empieza por `CLAUDE.md` y nombra `HOJA-DE-RUTA.md`;
quita «35 funcionalidades en 8 fases», cifra de la versión inicial de MASTER_PLAN que no se volvió a
contar, y no pone otra. Añade que HANDOFF es un archivo. «Flujo de trabajo» describe ramas `feature/`
o `trabajo/` con `abrir-rama`, el sello de `make check`, «Rama lista para revisión, NO cerrada» y el
cierre solo con orden de Aleks (`RITUAL.md`). «Arranque» manda `make check > make-check.log 2>&1`
(antes, `make check` sin fichero, contra CLAUDE.md: auditor, H5); `make sync` es `uv sync --locked
--group dev` más `make hooks` (`Makefile`). **La lista de la CLI se regeneró en la rama desde
`cli.py`**: un guion de la carpeta de trabajo (`ltc_arbol_cli.py`, que solo lee) recorre
`build_parser()` (`src/botsito/cli.py:3158`) y saca 13 grupos con sus órdenes; coincide con el Grep de
`add_parser(` en `cli.py:3167-3598`. No se ejecutó `--help`. Frente al README de antes entran
`fidelidad`, `motor`, `casos`, `kit anclar`, `evidence propose | accept | reject | list` y `data
download-ticks | check-ticks`, y sale el `feedback pending` que salía dos veces.

**`mql5/README.md`, reescrito** sobre el borrador de P-G d.2. Hoy solo hay la capa de R6a (EA, los
cinco `.mqh` de `Capa/`, script de pruebas, `JOURNAL.md` v2). `Generado.mqh` sale de
`knowledge/spec/parametros.yaml` y del perfil de `knowledge/cuentas/`
(`src/botsito/mql5bridge/generar_capa.py:1-25`); P-G decía solo `knowledge/cuentas/`. La lista de lo
que aún no existe (`Params.mqh`, F28; `RunCases.mq5`, F30; resultados del tester, F32) va aparte.
**Desviación de P-G**: su borrador remitía a «el README de su carpeta» como descripción, y esos README
(protegidos, fuera del contrato) tienen títulos del plan original y llaman v1 al journal (auditor,
H3). El nuevo dice que describen bien lo que hay desde R6a.1, pero que sus títulos nombran lo que
falta y el de `Include/Botsito/` llama v1 al journal.

**`docs/HANDOFF.md`, congelado.** Los tres pasajes falsos son los de la tabla de P-G (`:3-8`,
`:1011-1016` y `:1051-1053`):
- **`:1-6` → cabecera de archivo.** Título «(archivo, hasta el 2026-09-21)» y un recuadro: no se
  actualiza ni se borra; lo vigente está en PROJECT_STATE, HISTORIA, CLAUDE.md, RITUAL y las skills;
  la regla de MASTER_PLAN §F ya no se sigue; y dos hechos superados de «Estado» (`:8`), medidos: A-18
  hoy está RESUELTA (su `estado` en `knowledge/spec/ambiguedades.yaml`) y el reloj de FX Replay es
  Europe/Madrid con cambio de hora (ADR-0069). La cabecera de «Estado» (`:8`) se queda literal: con
  el recuadro ya no se presenta como el estado actual.
- **El paso 4 de «Metodo de trabajo».** El orden del ritual, medido en RITUAL.md: merge `:217`, tag
  `:254`, `make check` `:312`, `docs(state)` con `BOTSITO_ALLOW_MAIN=1` pegada `:328`, push atómico
  `:334`. `pre-merge-commit` existe y exige el sello (RITUAL.md:18-21). Una marca dice qué se corrigió
  y cuándo.
- **La lección de la CI**: `gh run view <run>` suelto o la API de check-runs, y `--log-failed` para el
  log de un fallo, con la misma marca.

Se conservan, a propósito, la cadena «`` `botsito spec status` ``» (ahora 4 veces) y ninguna versión
`manifiesto X.Y.Z` (0), que exige `test_registro_accessors.py:202-212`. No se corrigen, y se declaran:
`:1005-1010` (los pasos 1 y 3 del método, que P-G da como superados por las skills: la cabecera
remite al proceso vigente) y lo que P-G dejó sin verificar (`:1006`, `:1024-1041`, `:1049-1050`).

**`CLAUDE.md:15-17`**: HANDOFF pasa de «contexto humano de la ultima sesion» a «un archivo congelado
de las primeras semanas (hasta el 2026-09-21), que ya no se actualiza; se lee solo si la tarea
necesita ese contexto», y conserva que manda PROJECT_STATE. **`MASTER_PLAN.md:210-212`**: la frase
«se actualiza DENTRO de la rama, antes del merge (citando el tag…)» pasa a «es un archivo congelado
desde el 2026-09-21 y ya no se actualiza en cada rama». La regla de `main` que seguía detrás se queda
literal. Nada más de CLAUDE.md ni de `docs/plan/`. Se quedan como están, por el encargo: el mensaje
de `state check` en `cli.py`, el docstring de `test_registro_accessors.py` y el registro de cambios de
MASTER_PLAN. Por el contrato también se queda `docs/README.md:11` (auditor, H1; para la orden de
cierre).

El `make check` del commit de D (`a24afd81`): `3930 passed, 6 xfailed`; `DURACION de make check: 1295
s en total; por paso (s): test 1267, knowledge 24, …`; `PICO DE MEMORIA … 577 MiB`.

**Tres negativas de la guardia hasta aquí, y las tres con la forma que ella misma propone** (regla del
2026-10-21; ninguna es PARADA):
1. Un bucle `for` para leer los cuatro README de las subcarpetas de `mql5/` («el bucle `for` fija
   `f`…»): se leyeron con un solo `cat` de las cuatro rutas.
2. `GITHUB_ACTIONS=true` delante de `uv run pytest` («no esta en la lista cerrada
   (`NOMBRES_DE_ENTORNO`)… Como reescribirlo: sin esa variable»): no se ejecutó; la rama de la CI de
   `test_hypothesis_perfil.py` la ejecuta la CI de `fix/` (C).
3. `git diff --stat` y `uv run pytest` en la misma llamada («antes, en el mismo comando, va `git diff
   --stat`»): en dos llamadas.

## E · Cuatro retoques de documentación

Sin test nuevo (son documentación y un docstring). Los ficheros que los rodean pasan: `test_push_atomico.py`
(también mira los bloques de código de F17-HISTORIAL.md; E.4 no añade ninguno),
`test_manifiestos_f17_ordenes.py` (busca claves de esquema en `data/manifests/README.md`, `:128-139`),
`test_manifiestos_f17.py`, `test_tree.py` y `test_data_manifest_history.py`: `41 passed`.

- **E.1, `data/manifests/README.md`**, solo el pasaje del historial de F17. Antes decía «Se escribe a
  mano con `sha256sum`». Ahora dice las dos vías, con el lector delante: a mano con `sha256sum`, o con
  un guion que se revisa antes de usarlo, como `manifiesto_f17.py` de `trabajo/f17-corrida-historial`
  (revisado en su PARADA 2 y pegado con su sha256 en su anexo `manifiesto_f17.md`). Las otras dos
  frases iguales (demo de FTMO, `:62`, y órdenes y grabador, `:121`) se quedan: ahí sigue siendo cierto.
  **Antes de editar** se comprobó que el hook de inmutabilidad de `data/manifests/` solo mira los
  `.yaml` (`scripts/git-hooks/pre-commit:60-67`).
- **E.2, `tests/README.md`**: una línea tras «`make check` ejecuta todo». Dice que
  `tests/contract/historial_real.py` queda fuera a propósito (no empieza por `test_`), qué es, y que
  se lanza con `uv run pytest tests/contract/historial_real.py -s` (su docstring, `:1-6`).
- **E.3, el docstring de `modificaciones_preparadas`** (`src/botsito/comun/historial.py:519-521`; el
  diff es solo el docstring). Ahora dice que la llaman los tests de historial (los cinco
  `tests/contract/test_*_history.py`, por Grep) y que el hook `pre-commit` no la usa: comprueba lo
  estadiado con `git diff --cached` y `awk` (`scripts/git-hooks/pre-commit:62`).
- **E.4, `docs/runbooks/F17-HISTORIAL.md`, en «Cada vez: ejecutarlo»**, sin renumerar los pasos.
  - En el paso 2: «Max bars in chart» en «Unlimited» (Tools → Options → Charts), y si tenía otro
    valor, cerrar y reabrir MetaTrader y esperar la conexión en verde, porque el ajuste solo se aplica
    al reiniciar. Con 100000 no llegó la M1 de abril (F17-CORRIDA-HISTORIAL.md, PARADA 1 y 0.a:
    100000 antes, Unlimited después, `dia_*_m1` = -1 en los 30 días del intento 1).
  - En el paso 3: la ventana de entradas trae fechas ya puestas (la primera vez, las de abril, que
    son las del script: `ExportarTicksFTMO.mq5:42-43`). Hay que cambiarlas y comprobar las dos
    casillas antes de OK; por eso abril salió primero, y un enero con la fecha final mal puesta lo
    negó el propio exportador (F17-CORRIDA-HISTORIAL.md, F2).
  - El menú va en inglés porque así lo dijo Aleks en esa rama; su nombre en otro idioma no está medido.
  - Lo demás del runbook que el auditor marcó (H4: `:3`, `:14`, `:66`), sin tocar.

## Estado

EN CURSO: fase 0 y A a E hechas; siguen F (propuesta para la orden de cierre), F6 (CI de `fix/`) y el
revisor.
