# LIMPIEZA-TESTS-CI · el test intermitente, la CI, el reloj y los documentos desfasados

> PLANTILLA: informe de la rama `trabajo/limpieza-tests-ci`. Estado: lista para revisión, NO cerrada
> (el estado, también al final). La base, la 0.0, el auditor, la línea base, cada punto con lo que se hizo y cómo se vio rojo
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
| 5 | `test_push_atomico.py` solo mira los `git push` de los bloques de código; `test_hooks_utf8.py` también fija texto de RITUAL; ningún otro test fija dónde entra el párrafo | CIERTA | `tests/unit/test_push_atomico.py:110-123` (`_lineas_de_codigo`, `_pushes`): exactamente un `git push` en bloque en RITUAL, el atómico (`:126-129`); en todos los runbooks, también `F17-HISTORIAL.md`, que un push en bloque con `main` o con un tag sea `--atomic` y lleve los dos (`:132-141`; precisado tras el revisor, a2: «exactamente uno» vale solo para RITUAL); `tests/unit/test_hooks_utf8.py:185-188`: RITUAL lleva «PYTHONUTF8» y no «PYTHONUTF8=1 git commit». El auditor buscó los demás: ningún otro test lee RITUAL.md (`test_guardia_claude.py:1108` y `test_guardia_ci.py:80` usan literales). |
| 6 | El paso de ffmpeg no tiene límite ni reintentos; el único límite es el del job, 20 min | CIERTA | `.github/workflows/ci.yml:16` «timeout-minutes: 20»; `:24` «- run: sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg». |
| 7 | `historial_real.py` no lo recoge la corrida normal | CIERTA | Medido en `trabajo/validar-en-lote` (VALIDAR-EN-LOTE.md, F3: `pytest --collect-only -q tests/contract` no lo lista); no empieza por `test_` y `pyproject.toml` no cambia `python_files`. |
| 8 | La verificación dice rehacer e.2, e.3 y borrar HANDOFF, y que las cifras de bytes de P-G son de un commit anterior: nada de eso entra | CIERTA, con MATIZ | `C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-05\2-VERIFICACION-LIMPIEZA.md`, «Por rehacer». Matiz: «Por rehacer» trae también «a.2, matiz» (un sufijo que acabe en «data»), que toca a A, que sí entra; el arreglo de solo cifras lo cubre. Y de las cifras de P-G solo fallan los totales; las de cada línea (95, 148, 61) siguen valiendo. |
| 9 | La línea del exportador mide 196 bytes y ACORTADA pide más de 200 | CIERTA | `sed -n 157p PROJECT_STATE.md \| wc -c` → 196; `docs/state/README.md:81` «una línea de Technical Debt de más de 200 bytes», medidos «con el salto de linea» (`:89-90`; números de línea corregidos tras el revisor, a2). |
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
de `sudo`; aquí va dentro: `sudo timeout --kill-after=10 120 sh -c '…'`. **Por qué** (corregido tras
el revisor, a1: la primera redacción decía «la señal no llega», sin medir). No está medido: en esta
máquina no hay `sudo`, y los dos intentos de F6 pasaron a la primera, así que no se ejercitó ninguna
de las dos formas. Según la documentación, fuera de `sudo` el SIGTERM de `timeout` sí llegaría a
`apt-get`, porque `sudo` reenvía al comando las señales que recibe (sudo(8)). El SIGKILL de
`--kill-after`, en cambio, no se puede capturar ni reenviar: mataría a `sudo` y dejaría vivo a
`apt-get`, quizá con el candado de `dpkg` puesto. Dentro de `sudo`, `timeout` corre como root y, sin
`--foreground`, manda la señal también a los hijos del comando (timeout(1)), así que el SIGKILL llega
a `apt-get`. Tres intentos de 120 + 10 s caben en los 8 minutos del paso.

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
MASTER_PLAN. Por el contrato también se quedó `docs/README.md:11` (auditor, H1), hasta la revisión
del consultor.

**`docs/README.md:11`, tras la revisión del consultor (2026-12-05).** El consultor decidió corregirla
en un commit más de la rama, antes del cierre, y la ausencia en el contrato la da como error suyo
(encargo, «Revisión del consultor y orden de cierre»). Antes, ningún test fija su texto: un Grep de
`docs/README|docs" / "README|"docs", "README` en `tests/` no da ninguna coincidencia, y el de la frase
«Se actualiza DENTRO de la rama» en todo el repo (sin HISTORIA) solo da esa línea y la cita de este
informe. En el commit: `docs/README.md` entra en `rutas_permitidas` («solo la línea que presenta
HANDOFF»), y la línea pasa de «resumen para retomar el proyecto desde otra terminal. Se actualiza
DENTRO de la rama de cada funcionalidad antes del merge, nunca en `main` tras el tag (…)» a «un
archivo congelado de las primeras semanas (hasta el 2026-09-21), que ya no se actualiza; si contradice
PROJECT_STATE.md, manda PROJECT_STATE.md». Nada más de `docs/README.md`.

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

## En qué me aparté de P-G, y por qué

| Punto | P-G decía | Lo hecho | Por qué |
|---|---|---|---|
| A (a.5) | El nombre con el pid y un contador; si ya existe, falla | Si ya existe, prueba el número siguiente | Una carpeta de una corrida cortada, o un pid reutilizado, habría vuelto a dar un fallo intermitente |
| A | Que una regla de la guardia caza el fragmento | Ninguna regla que decida un comando lo caza: falla el `assert` del fixture | Medido: con el `assert` quitado y el nombre forzado, `48 passed, 6 xfailed` |
| B (b.2) | `timeout --kill-after=10 120 sudo sh -c '…'` | `sudo timeout --kill-after=10 120 sh -c '…'` | Documentado, no medido: fuera, el SIGKILL de `--kill-after` mata a `sudo` y no llega a `apt-get`; dentro, `timeout` es root y lo manda también a los hijos del comando (B, corregido tras el revisor, a1). Lo fija `test_el_timeout_corre_dentro_de_sudo` |
| A y C | Ver rojo cada test antes del arreglo, o con el arreglo deshecho en un clon desechable | El mecanismo de A, en el árbol con un nombre forzado (deshecho con `git checkout --`); el tope de C, por mutación en el árbol (deshecha con `sed`); y el test de `base` del revisor, por construcción | Declarado tras el revisor (b5). Los dos primeros se hicieron así sin decirlo. El tercero: la guardia niega ejecutar en un clon el fichero con el arreglo deshecho (medido por JSON, exit 2), y no se rodea («Lo que se hizo con los hallazgos del revisor», b3) |
| B (b.6) | La frase de «el run del merge» | No se escribe | El merge no tiene run propio (auditor, H10) |
| C (c.2) | `register_profile("botsito", deadline=None)` | Igual, más el test de que hereda del perfil activo | Medido: en GitHub Actions hypothesis carga `ci` (con `derandomize=True`); un perfil con `parent=default` habría cambiado el azar de la CI |
| D (d.2) | «cada uno descrito en el README de su carpeta» | Dice que esos README tienen títulos del plan original y el journal v1 | Los README de las subcarpetas no se pueden tocar (auditor, H3) |
| D (d.2) | `Generado.mqh` desde `knowledge/cuentas/` | Desde `parametros.yaml` y el perfil de `knowledge/cuentas/` | `generar_capa.py:1-25` |
| D (d.3) | Paso 4: commit `docs(state)` y después «`make check` sellado» | `make check` sobre el `docs(state)` estadiado y después su commit | El orden de RITUAL.md: `make check` (`:312`) antes del commit (`:328`); el sello va antes del commit (corrección 2) |

## F6 · La CI de `fix/limpieza-tests-ci`

Empujado `d594d854` (el commit de E, con todo el código de la rama) como `fix/limpieza-tests-ci` a
las 13:04:50 (hora de Lima).

| | Run `47551543909`, intento 1 | Run `47551543909`, intento 2 (`gh run rerun`) |
|---|---|---|
| Commit | `d594d854` | `d594d854` |
| Paso de ffmpeg | **40 s** (18:05:00Z a 18:05:40Z), en el primer intento: ninguna línea «ffmpeg: el intento … no acabo» en el log (la única coincidencia del Grep es el guion que GitHub imprime al empezar el paso) | **12 s** (18:21:23Z a 18:21:35Z), en el primer intento: el mismo Grep, con la misma única coincidencia (el guion impreso). Relanzado a las 13:21:15 (hora de Lima); `run_attempt` 2 en la API del job `145777325306` |
| `make check` | `1 failed, 3832 passed, 103 skipped in 272.75s`; el único fallo, `test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama 'trabajo/limpieza-tests-ci'; la rama actual es 'fix/limpieza-tests-ci'»), el aceptado | `1 failed, 3832 passed, 103 skipped in 325.39s`; el mismo único fallo, el aceptado |
| Job | `failure` en 5 min 40 s, solo por ese fallo | `failure` en 5 min 58 s, solo por ese fallo |

En este run corrieron en la CI los tests nuevos, también la rama `ci` de
`test_hypothesis_perfil.py`: entran en los `3832 passed`, porque el log de un fallo solo nombra los
que fallan.

## Lo que no se pudo medir o decidir

- **La rama de la CI de `test_hypothesis_perfil.py`, en local**: la guardia niega `GITHUB_ACTIONS=true`
  delante de `uv run` y propone «sin esa variable». La ejecuta la CI de `fix/`.
- **Que el paso de ffmpeg nuevo aguante un `apt` colgado de verdad**: los dos runs de F6 lo ven pasar,
  no colgarse; un cuelgue raro no se demuestra ausente con dos runs (el encargo, punto F). El límite y
  los reintentos los fija el test, no los runs.
- **Un run que no registra ningún paso** (un runner que no arrancó) no lo arregla el límite del paso:
  lo cubre solo el párrafo de RITUAL.md (B).
- **Qué hace `timeout` dentro o fuera de `sudo` en un runner real** (B, a1): está documentado
  (sudo(8), timeout(1)), pero no se ha medido: aquí no hay `sudo`, y F6 no ejercitó ningún reintento.
  Tampoco se ha medido si el límite de un paso deja el job en `failure` o en `cancelled`, ni si el
  límite del job cancela un run `queued` (revisor, «Lo que no pude comprobar»): RITUAL.md trata los
  dos casos igual, se relanza una vez.
- **El test de `base`, rojo con el arreglo deshecho**: la guardia niega ejecutar en un clon el fichero
  con el arreglo deshecho (medido por JSON, exit 2), y lo que propone no sirve aquí. Se vio rojo por
  construcción (respuesta a b3).
- **Lo que el perfil de hypothesis quita** (revisor, punto 2): hoy no esconde ningún test lento. Los
  cinco `@given` que pierden el plazo tardan entre 0,04 y 0,10 s por 100 ejemplos (`--durations`,
  medido por el revisor). Lo que se pierde es la señal POR EJEMPLO de un ejemplo lento: en local
  queda el `HealthCheck.too_slow` de la generación, que en la CI suprime el perfil `ci`, y en los dos
  sitios la duración de cada test y la del paso `test` de `make check` (`DURACION`).
- **`docs/README.md:11`** mandaba actualizar HANDOFF en cada rama, la misma regla que D retira (auditor,
  H1). Ya no está pendiente: la corrige el commit de la revisión del consultor (D).
- **MASTER_PLAN §F** (`:196-199` y `:203-204`) conserva cosas que D corrige en HANDOFF; el encargo solo
  deja tocar la frase de HANDOFF (auditor, H2).
- **Los README de `mql5/Scripts`, `mql5/Include/Botsito` y `mql5/tester`**: títulos del plan original y
  el journal v1 (auditor, H3); protegidos.
- **F17-HISTORIAL.md** `:3`, `:14` y `:66` (auditor, H4); E.4 solo añade los dos avisos.
- **Los tres `skip` que ya no pueden saltar** (AUDITORIA-2026-11-21.md, C3) y **las dos notas de
  XDIST-MAKE-CHECK.md** para «la rama de limpieza» (auditor, H6 y H7): tests existentes fuera del
  contrato.
- **El nombre del menú «Max bars in chart» en otro idioma**: E.4 lo da en inglés, como lo dijo Aleks.
- **`C:/Users/USER/gfp-bfdxlsx2`**, la carpeta vacía del fallo real (A), sigue en la carpeta del
  usuario: está fuera del repo y no la borra la sesión.
- **El uso del plan** al abrir y al entregar: pendiente de Aleks. Preguntado otra vez tras la revisión
  del consultor (2026-12-05), Aleks contestó «No lo tengo».

## Para la orden de cierre

**F · La deuda** (no se toca en la rama). Bytes con su salto de línea, medidos con `sed -n <n>p
PROJECT_STATE.md | wc -c` sobre el PROJECT_STATE de la rama.

Salen tres líneas de «Technical Debt», con su bloque en HISTORIA (`docs/state/README.md`, condición
(a)):

| Línea de PROJECT_STATE (rama) | Bytes | Condición y evidencia |
|---|---|---|
| `:149` «- test_guardia_falsos_positivos falla a veces por el nombre aleatorio de una carpeta temporal.» | 95 | (a) PAGADA: A reprodujo el mecanismo forzando el nombre; el commit `1ab0fbf8` quita el azar y lo sujetan sus dos tests y el de `base` que pidió el revisor (b3) (LIMPIEZA-TESTS-CI.md, A) |
| `:152` «- La CI de Linux se cuelga a veces instalando ffmpeg (dos veces: trabajo/laminas y trabajo/laminas-sesion-7b): cachearlo o ponerle límite al paso.» | 148 | (a) PAGADA: el commit `debde53d` pone límite propio y reintentos al paso y lo sujeta `tests/unit/test_ci_workflow.py`; los dos runs de F6 son comprobación, no la condición |
| `:157` «- ExportarTicksFTMO.mq5 pide la M1 con CopyRates una vez, sin reintento ni error en el control; el runbook F17-HISTORIAL.md no avisa de «Max bars in chart» (F17-CORRIDA-HISTORIAL.md, PARADA 1).» | 196 | (a) PAGADA en lo del runbook, con E.4 de evidencia (`d594d854`); sale entera por decisión del consultor del 2026-12-05, y lo que sigue debiéndose entra como línea nueva |

Entra una línea en «Technical Debt», en el sitio de la del exportador (133 bytes):

    - ExportarTicksFTMO.mq5 pide la M1 con CopyRates una vez, sin reintento ni error en el control (F17-CORRIDA-HISTORIAL.md, PARADA 1).

Es el arranque literal de la que sale, hasta su «; », con la cita de su informe. Es una **excepción
declarada** a «lo que se queda no se resume ni se reescribe» (`docs/state/README.md:71-72`): la línea
no se queda, se paga en parte, y la parte que se debe vuelve con su texto literal (auditor, H9).

**Saldo de PROJECT_STATE**: −95 − 148 − 196 + 133 = **−306 bytes**. Hoy, en la rama, 24.288 bytes:
queda en 23.982 antes de lo demás del cierre (tope 25.000).

Los bloques de HISTORIA, preparados (van tras el registro del cierre, como los de
`trabajo/validar-en-lote`):

    # Technical Debt PAGADA · sale de PROJECT_STATE.md en trabajo/limpieza-tests-ci (<fecha del cierre>)

    Las paga trabajo/limpieza-tests-ci (LIMPIEZA-TESTS-CI.md). La del test intermitente: A reprodujo
    el mecanismo con un nombre forzado que lleva «xlsx», y el commit `1ab0fbf8` quita el azar del
    nombre de la carpeta (`_carpeta_limpia`, pid y contador), con
    `test_la_carpeta_limpia_no_lleva_azar_ni_fragmento_sensible`,
    `test_la_carpeta_limpia_salta_un_nombre_que_ya_existe` y, desde la revisión,
    `test_base_usa_la_carpeta_limpia_si_el_temporal_lleva_un_fragmento`. La de ffmpeg: el commit
    `debde53d` pone al paso límite propio (8 minutos) y tres intentos con `timeout` dentro de `sudo` y
    `dpkg --configure -a`, con `tests/unit/test_ci_workflow.py`; los dos runs de la CI de `fix/` son
    comprobación, no la condición. Condición (a), PAGADA. Su texto literal en «Technical Debt»:

    - test_guardia_falsos_positivos falla a veces por el nombre aleatorio de una carpeta temporal.
    - La CI de Linux se cuelga a veces instalando ffmpeg (dos veces: trabajo/laminas y trabajo/laminas-sesion-7b): cachearlo o ponerle límite al paso.

    # Technical Debt PAGADA · sale de PROJECT_STATE.md en trabajo/limpieza-tests-ci (<fecha del cierre>), la del exportador de F17, pagada en lo del runbook

    PAGADA en lo del runbook: E.4 de trabajo/limpieza-tests-ci (`d594d854`) añade a
    `docs/runbooks/F17-HISTORIAL.md`, en «Cada vez: ejecutarlo», el aviso de «Max bars in chart»
    (Unlimited y reiniciar el terminal) y el de las fechas de la ventana de entradas. Condición (a), en
    parte: por decisión del consultor del 2026-12-05 sale entera y lo que sigue debiéndose (el
    exportador pide la M1 con CopyRates una vez, sin reintento ni error en el control) entra como
    línea nueva, excepción declarada a «lo que se queda no se resume ni se reescribe». Su texto
    literal en «Technical Debt»:

    - ExportarTicksFTMO.mq5 pide la M1 con CopyRates una vez, sin reintento ni error en el control; el runbook F17-HISTORIAL.md no avisa de «Max bars in chart» (F17-CORRIDA-HISTORIAL.md, PARADA 1).


**La excepción a RUMBO-2026-11.md §6**: esta es la tercera rama de infraestructura seguida (con
`trabajo/xdist-make-check` y `trabajo/validar-en-lote`, y `trabajo/f17-corrida-historial` entre
medias), por decisión de Aleks del 2026-12-05, mientras la fidelidad espera al ADR de la salida C y al
backtest de julio de 2024. Mientras la rama estuvo abierta no llegó a la sesión ningún material de ese
backtest.

**La hoja de ruta**: no cambia ninguna entrada. Las tres notas de G.1 de `trabajo/xdist-make-check`
(`HOJA-DE-RUTA.md:804-807`: `--dist` en `PYTEST_CON_VALOR`, la negativa con «=», y `pico_memoria.py
ejecutar --`) siguen abiertas y van a su propia rama (P-G e.1, e.2 y e.3; el encargo, «Qué no entra»).

**Lo que el cierre tiene que llevar además** (auditor, H13): el registro de HISTORIA del cierre y la
fila de ERRORES-RECURRENTES de la rama. Y para el consultor:
- `docs/README.md:11` (H1): decidido en la revisión del consultor del 2026-12-05; la corrige el commit
  de la revisión, antes del cierre (D), y ya no queda para el cierre;
- el grabador de F17 vence hacia el 2026-12-17, y su rama tiene que leerlo antes (H12);
- `C:/Users/USER/gfp-bfdxlsx2`, para que Aleks la borre si quiere (A).

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`, el encargo tal cual, tramo «Carril: guardias y deuda»; no crear el tag F40c | Hecho | `4bcd15f8`; `docs/encargos/trabajo-limpieza-tests-ci.md`; `contrato.yaml` (`tramo`); ningún tag creado |
| 2 | La base comprobada con git antes del primer commit | Hecho | «La base, comprobada al abrir» |
| 3 | Contrato de riesgo medio con las rutas del encargo; protegido lo demás | Hecho | `contrato.yaml`; `CONTRATO: 22 ficheros dentro del contrato` |
| 4 | Leer enteros P-G.md y 2-VERIFICACION-LIMPIEZA.md antes de la fase 0 | Hecho | «Fase 0» |
| 5 | 0.0, diez afirmaciones con veredicto y evidencia | Hecho | Tabla 0.0: diez CIERTAS (3 y 8 con matiz); ninguna FALSA |
| 6 | El auditor | Hecho | «El auditor»: H1-H13, cada una con lo que hace la rama |
| 7 | Fila de HOLDOUT del día antes del primer `make check`, con la hora | Hecho | La fila del 2026-12-05, escrita a las 10:10 |
| 8 | Línea base del `make-check.log` de la apertura | Hecho | «La apertura y la línea base» |
| 9 | Fase 0 en su commit | Hecho | `e684f652` |
| 10 | A: el mecanismo sin azar, el fragmento y qué regla lo caza; el arreglo; su test | Hecho | `1ab0fbf8`; A: «xlsx», el `assert` del fixture y ninguna regla de comando |
| 11 | B: paso de ffmpeg con límite y reintentos; su test; el párrafo de RITUAL en prosa; medir `gh run cancel`/`rerun` | Hecho de otra forma en b.2 | `debde53d`; B (`timeout` dentro de `sudo`, declarado) |
| 12 | C: tope de 2 a 5 s con el test que lee el `timeout`; perfil de hypothesis con su test; decir que afecta a todos | Hecho | `091055d2`; C (con el matiz de «los cinco») |
| 13 | D: README y `mql5/README` reescritos (la CLI desde `cli.py`); HANDOFF congelado; la línea de CLAUDE.md y la de MASTER_PLAN | Hecho | `a24afd81`; D |
| 14 | E.1 a E.4 | Hecho | `d594d854`; E |
| 15 | F: las dos líneas PAGADAS, la del exportador entera a HISTORIA y la línea nueva propuesta, con sus bytes; sin tocar en la rama | Hecho (propuesta) | «Para la orden de cierre»; PROJECT_STATE sin tocar en Technical Debt |
| 16 | Un commit por punto, cada uno con su `make check` | Hecho | `1ab0fbf8`, `debde53d`, `091055d2`, `a24afd81`, `d594d854`, cada uno con su SELLO |
| 17 | Cada test nuevo, visto rojo antes del arreglo (o deshecho en un clon), y cómo | Hecho de otra forma en tres casos | A, B y C (perfil): rojo en el árbol antes del arreglo. El tope de C, por mutación en el árbol, deshecha; el test de `timeout` dentro de `sudo`, en un clon desechable; el de `base`, por construcción (la guardia niega el clon). Declarado en «En qué me aparté de P-G» (revisor, b5) |
| 18 | «Tests Currently Passing» al día en cada commit que trae tests | Hecho | 2308 → 2310 (A) → 2312 (B) → 2315 (C); `state check` en verde |
| 19 | F6: push a `fix/`, la CI dos veces sobre el último commit, la duración del paso de ffmpeg en cada una; un fallo aceptado | Hecho, y un run más tras el revisor | «F6 · La CI de `fix/limpieza-tests-ci`»: dos intentos sobre `d594d854` (40 s y 12 s, un solo fallo, el aceptado); el commit de la revisión lleva su propio run |
| 20 | El revisor, tras la CI, con el alcance del encargo; su informe y lo hecho con cada hallazgo | Hecho | «El informe del revisor» y «Lo que se hizo con los hallazgos del revisor» |
| 21 | Qué no entra: `.claude/`, P-B, `src/` salvo el docstring, tests existentes salvo los dos, `scripts/`, `tools/`, `mql5/` salvo su README, `knowledge/`, Makefile, `pyproject.toml`, `docs/plan/` salvo la línea, informes cerrados; sin ADR, sin MetaTrader ni `data\f17\`; no borrar HANDOFF | Hecho | `git diff --stat main...HEAD`: 22 ficheros, todos del contrato; `historial.py`, solo el docstring |
| 22 | PARADAS | Ninguna | Las negativas de la guardia llevaban su forma propuesta (D, y tras el revisor), salvo la del clon del test de `base`, medida por JSON y no ejecutada: no se lanzó por ninguna otra vía (respuesta a b3); ningún test existente fuera de los dos necesitó cambio |
| 23 | El uso del plan al abrir y al entregar | Pendiente de Aleks | Pedido al abrir; sin respuesta |
| 24 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | Al final |

## El informe del revisor

Subagente `revisor`, lanzado tras el segundo intento de la CI de `fix/` y de vuelta antes de las 13:49 (hora
de Lima). Pegado tal cual; no cita ningún tramo no citable, así que no se retira nada.

> ## Informe del revisor · trabajo/limpieza-tests-ci · 2026-12-05
>
> Base: `main` en a32f9477 (= merge-base). 7 commits (4bcd15f8, e684f652, 1ab0fbf8, debde53d, 091055d2, a24afd81, d594d854), 22 ficheros. Sin commitear solo está ` M docs/validation/LIMPIEZA-TESTS-CI.md`. El informe lo leí del disco.
>
> En corto: la rama no está lista todavía. Hay **1 bloquea**: el párrafo nuevo de RITUAL.md manda apuntar el run cancelado de la CI de `main` en el registro del cierre, y ese registro ya está commiteado antes del merge. Hay además 6 importa y 5 menor.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 4 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | Una afirmación sobre un mecanismo que no se midió, presentada como hecho. Es la base de la desviación de P-G b.2. CLAUDE.md pide contestar midiendo. Puede que solo sea verdad a medias: sudo(8) documenta que reenvía las señales que recibe al comando (no lo pude comprobar aquí: en esta máquina no hay sudo). Lo que seguro no llega a `apt-get` es el SIGKILL de `--kill-after`. Poner `timeout` dentro de `sudo` está bien. Lo que sobra es la frase «la señal no llega», sin medida. | `C:\Users\USER\Desktop\Bot v3\docs\validation\LIMPIEZA-TESTS-CI.md:160-163`: «Así `timeout` corre sin ser root y no puede matar los procesos de root que lanza `sudo` (`apt-get`): si `apt` se cuelga, la señal no llega». La tabla de desviaciones (`:352`) lo repite. El propio informe admite en `:163-164` que «solo se ve en la CI de `fix/`», pero en F6 los dos intentos pasaron a la primera (`:367`, ninguna línea «no acabo»): no se ejercitó ninguna de las dos formas. |
> | a2 | menor | Dos citas de la 0.0 no dicen exactamente lo que el informe les atribuye. (1) Dos números de línea desplazados en uno. (2) «lo mismo para TODOS los runbooks» exagera: para los demás runbooks el test solo exige que un push con `main` o con un tag sea `--atomic` y lleve los dos; lo de «exactamente un push» vale solo para RITUAL. | (1) `LIMPIEZA-TESTS-CI.md:60` cita `docs/state/README.md:80` y `:88-89`; `grep -n` da `81:` («más de 200 bytes») y `89:` («con el salto de», que sigue en la 90). (2) `LIMPIEZA-TESTS-CI.md:56` frente a `tests/unit/test_push_atomico.py:132-141`. |
> | a3 | menor | `mql5/README.md` dice que los README de las subcarpetas «describen bien lo que hay desde R6a.1». El de `Include/Botsito/` no nombra `Generado.mqh`, que existe, y el de `tester/` es solo un título. | `C:\Users\USER\Desktop\Bot v3\mql5\README.md:13-14`; `mql5/Include/Botsito/README.md` enumera solo Journal, Cuenta, Reloj y Sesiones; `find mql5 -type f` → `mql5/Include/Botsito/Capa/Generado.mqh`; `mql5/tester/README.md` = 1 línea. |
> | a4 | menor | E.1 dice que el guion fue «revisado en su PARADA 2», pero el anexo distingue dos versiones: la que revisó el consultor y la final, la que preparó los cuatro manifiestos, con los cambios (a) a (d). | `C:\Users\USER\Desktop\Bot v3\data\manifests\README.md:93`; `docs/validation/anexos/F17-CORRIDA-HISTORIAL/manifiesto_f17.md:8-12` (sha 87665b0e… la revisada; 8bffd958… la final). |
> | a5 | menor | El docstring del test nuevo cita una línea de Technical Debt que la propia propuesta F saca al cerrar. Después del cierre apuntará a un sitio donde ya no está. | `C:\Users\USER\Desktop\Bot v3\tests\unit\test_ci_workflow.py:5` «PROJECT_STATE, Technical Debt»; `LIMPIEZA-TESTS-CI.md:410` (sale). |
>
> Comprobado sin hallazgos:
> - **El contrato.** `uv run python scripts/contrato_rama.py` → «CONTRATO: 22 ficheros dentro del contrato de trabajo/limpieza-tests-ci (riesgo medio, artefacto docs/validation/LIMPIEZA-TESTS-CI.md, tramo 'Carril: guardias y deuda', 1 comprobaciones para el revisor)» / «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-05 para trabajo/limpieza-tests-ci, estadiada», exit 0.
> - **`make check`.** No lo ejecuté (escribe). Su evidencia, `make-check.log` (13:04): `3930 passed, 6 xfailed`; `SELLO: … b0dd959bb92b24e7d6fdc062fe0b423d7891b102`, que es igual a `git rev-parse d594d854^{tree}`; `PICO DE MEMORIA … 575 MiB`.
> - **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`.
> - **Holdout y material.** Nada de `knowledge/`. Ningún libro, fotograma ni transcripción. La fila de HOLDOUT del 2026-12-05 solo añade líneas, nombra la rama y lleva la hora al final.
> - **Regímenes.** Ninguna ruta de evidence, feedback, corpus ni `libros.yaml`. `data/manifests/README.md` sale con M: tiene 9 commits previos en `main`, el hook solo mira los `.yaml` (`scripts/git-hooks/pre-commit:61-62`) y el encargo lo pide (E.1).
> - **Lo que la rama no trae.** Ni ambigüedades, ni ADR, ni ningún sitio con `cita`. No cambia ningún informe cerrado.
> - **HISTORIA.** Solo añade: 180 líneas, 0 borradas.
> - **PROJECT_STATE.** 2308 → 2315, que son las 7 funciones `test_` nuevas.
> - **Citas del informe.** Comprobadas contra su fuente, todas bien: `tempfile.py:135/:140`, `settings.json:69`, `test_estado_sesion.py:223` (en `main`), `test_registro_accessors.py:202-212`, `test_hooks_utf8.py:185-188`, `HANDOFF.md:858` (en `main`), `cli.py:80-91`, `ExportarTicksFTMO.mq5:42-43`, RITUAL `:217/:254/:312/:328/:334`, `generar_capa.py:1-25`, y F17-CORRIDA-HISTORIAL (F2, 0.a y PARADA 1).
> - **El docstring de E.3.** Correcto: los únicos que llaman a `modificaciones_preparadas` son los cinco `tests/contract/test_*_history.py`.
> - **`tests/README.md`.** Cuadra con el docstring de `historial_real.py:1-6`.
>
> ### Eje (b) · Encargo
> Resumen: 1 bloquea, 5 importa, 1 menor. Requisitos: 32 hechos, 5 parciales, 1 hecho de otra forma sin declarar, 1 no hecho.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Abrir con abrir-rama, el encargo, el tramo, sin crear el tag F40c | Hecho | 4bcd15f8; `git tag --list "stable/F40c*"` vacío |
> | 2 | Base comprobada antes del primer commit | Hecho | informe :17-28 |
> | 3 | Contrato con las rutas del encargo | Hecho | `contrato.yaml:5-46`, todas las del encargo |
> | 4 | Leer P-G y la verificación; donde discrepen, manda la segunda; nada a ciegas | Hecho | informe :44-46; contrastado con P-G d.3 (:330-385) y con la verificación (:162-235) |
> | 5 | 0.0, las diez afirmaciones | Hecho | :50-61 (ver a2) |
> | 6 | Auditor | Hecho | :63-99 |
> | 7 | Fila de HOLDOUT antes del primer `make check`, por recuento, con la hora | Hecho | diff de HOLDOUT-EXPOSICIONES, «escrita a las 10:10» |
> | 8 | Línea base | Hecho | :37-40 |
> | 9 | Fase 0 en su commit | Hecho | e684f652 |
> | 10 | A: el mecanismo con el nombre forzado, el fragmento, la regla | Hecho | :118-133; «xlsx» en `guardia.py:4512` |
> | 11 | A: el arreglo y el test que lo sujeta | Parcial | b3 |
> | 12 | B: el paso de ffmpeg con límite, reintentos y dpkg | Hecho | `.github/workflows/ci.yml:29-38` |
> | 13 | B: el test que lee el workflow y fija el límite | Hecho | rojo con el `ci.yml` de `main`, comprobado en memoria (ver b3) |
> | 14 | B: el párrafo de RITUAL (cancelar, relanzar, consulta suelta, decirlo en el informe) | Parcial | b1, b2 |
> | 15 | B: casar con el pasaje de `fix/` sin repetirlo ni contradecirlo | Parcial | b4 |
> | 16 | B: el informe dice que un runner que no arrancó solo lo cubre el párrafo | Hecho | :181-183, :382-383 |
> | 17 | B: medir la guardia con `gh run cancel` y `rerun`; «!» en el párrafo | Hecho | informe :108-111 (no lo pude volver a medir: abajo); `guardia.py:5273` |
> | 18 | B: leer los dos tests; prosa, sin bloque de código | Hecho | RITUAL :363-376 sin ``` |
> | 19 | C: el tope de 2 a 5 s, con el test del `timeout` | Hecho | `test_estado_sesion.py:24,227,235-247` |
> | 20 | C: el perfil sin plazo, su test, decir que afecta a todos | Hecho (nota) | No esconde ningún test lento hoy (detalle abajo) |
> | 21 | D: los dos README; la CLI desde `cli.py` | Hecho | Los 13 grupos y sus órdenes coinciden con los `add_parser` de `cli.py:3166-3598`; `make sync` = `Makefile:12-14` (ver a3) |
> | 22 | D: HANDOFF congelado, la cabecera y los tres pasajes | Hecho | A-18 RESUELTA (`ambiguedades.yaml`, entre :371 y :416); ADR-0069 «2026-10-06»; orden = RITUAL :18-21, :217-334; `--log-failed` existe en `gh run view --help`; «`botsito spec status`» se conserva |
> | 23 | D: las líneas de CLAUDE.md y MASTER_PLAN en el mismo commit; nada más | Hecho | a24afd81 (CLAUDE.md 5 líneas, MASTER_PLAN 6); `cli.py` sin tocar |
> | 24-27 | E.1 a E.4 | Hecho | d594d854 (ver a4); E.4 dentro de «Cada vez: ejecutarlo» (`F17-HISTORIAL.md:43`) |
> | 28 | F: la propuesta con sus bytes, sin tocar PROJECT_STATE | Hecho | Medido: 95, 148, 196 y 133 bytes; 24.288 → 23.982; condición (a); ACORTADA no aplica (196 ≤ 200); la línea nueva apunta a su informe (`docs/state/README.md:21-22`) (ver b6) |
> | 29 | Un commit por punto con su `make check` | Hecho | El sello de E, comprobado; A a D, según el informe |
> | 30 | Cada test nuevo visto rojo antes del arreglo, o con el arreglo deshecho en un clon | Hecho de otra forma, sin declarar | b5 |
> | 31 | «Tests Currently Passing» al día | Hecho | 2308 → 2315 |
> | 32 | F6: la CI dos veces, ffmpeg en cada intento, un solo fallo | Hecho | `gh run view 47551543909`: intento 1, ffmpeg 18:05:00-18:05:40Z; intento 2, 18:21:23-18:21:35Z; `--log-failed` → solo `test_state_check_ok_on_real_repo`, `1 failed, 3832 passed, 103 skipped` en los dos; ningún SKIPPED en los tests nuevos |
> | 33 | El revisor tras la CI; pegar su informe y lo hecho con cada hallazgo | Parcial | Es este informe; falta pegarlo |
> | 34 | El informe completo, con su estado | Parcial | b6 |
> | 35 | El uso del plan | Hecho | «pendiente de Aleks» |
> | 36 | El backtest de julio de 2024 no se toca; va a la orden de cierre | Hecho | :454-458 |
> | 37 | «Qué no entra» | Hecho | `git diff --name-status`: nada de `.claude/`, `scripts/`, `tools/`, `knowledge/`, Makefile ni pyproject; `historial.py` cambia solo el docstring |
> | 38 | «El encargo, punto por punto» | Hecho | :470-497 |
> | 39 | Terminar con «Rama lista para revisión, NO cerrada.» | No hecho | b6 |
>
> **Hallazgos del eje (b):**
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | **bloquea** | El párrafo nuevo choca con una puerta del ritual. Manda apuntar el run cancelado de la CI de `main` «en el registro del cierre». Pero ese registro entra en el commit del contrato, en la rama, antes del merge. La CI de `main` corre después del push, y tras el tag en `main` solo puede cambiar `PROJECT_STATE.md` (`state check`, regla 5). Seguir la frase para `main` deja la CI en rojo. El encargo pedía «decirlo en el informe». Encaja con el ritual decirlo en el mensaje final del cierre (cerrar-rama, «Artefacto»). | `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md:375-376` frente a RITUAL.md:150-161 («Van aquí porque en `main`, tras el tag, solo puede cambiar `PROJECT_STATE.md`») y :397-401; `.claude/skills/cerrar-rama/SKILL.md:113-116`. |
> | b2 | importa | El criterio del párrafo no se puede leer con el comando que da: `gh run view <run>` no enseña los pasos sin `-v`. | RITUAL.md:364-365 «cuando `gh run view <run>` lo enseña … sin ningún paso del job empezado»; `gh run view --help` → «-v, --verbose  Show job steps». |
> | b3 | importa | Los tests nuevos pueden fallar, pero no sujetan la decisión clave. (1) En A, los dos tests llaman a `_carpeta_limpia()` directamente. Si `base` volviera a `mkdtemp`, seguirían verdes y el test intermitente volvería. Esto pesa porque la propuesta F dice que «lo sujetan sus dos tests». (2) `test_ci_workflow.py` pasa con la forma de P-G que el informe rechaza: `timeout` fuera de `sudo`. | (1) `C:\Users\USER\Desktop\Bot v3\tests\unit\test_guardia_falsos_positivos.py:100` frente a :127-158; `LIMPIEZA-TESTS-CI.md:409`. (2) Mutantes en memoria (`uv run python -c`, sin escribir): con el `ci.yml` de `main`, los dos FALLAN; con «timeout --kill-after=10 120 sudo sh -c», los dos «pasa»; sin dpkg, falla el segundo; con 3×(200+10) > 480, falla el segundo. |
> | b4 | importa | El párrafo no casa con el nuevo modo de fallo. Ahora un `apt` colgado no cancela el job: lo hace fallar, por el `exit 1` tras tres intentos o por el límite de 8 minutos del paso. El pasaje de `fix/` solo manda relanzar si la CI «se cancela por tiempo» y para el merge con «cualquier otro fallo»; en `main`, una CI roja manda arreglar con un commit encima. Nadie dice que un fallo en el paso de ffmpeg no es un resultado y se relanza. El propio encargo prevé ese fallo (PARADA, :48). | `ci.yml:29,31-38`; RITUAL.md:105-110, :370-372 y :390-395. |
> | b5 | importa | El tope de C se vio rojo mutando el árbol real (y deshaciéndolo con `sed`), no en un clon desechable como pide el encargo. No está declarado como desviación, y la fila 17 dice «Hecho». El ensayo del mecanismo de A también se hizo editando el árbol real (`git checkout --`). | `docs/encargos/trabajo-limpieza-tests-ci.md:67`; `LIMPIEZA-TESTS-CI.md:199-201`, :121-122, :490; la tabla de desviaciones :348-357 no lo trae. |
> | b6 | importa | El estado y la tabla no cuadran con el cuerpo. La fila 24 dice «Hecho · Al final», pero el fichero acaba en «EN CURSO … siguen F6 (CI de `fix/`, en marcha) y el revisor», y F6 ya está hecho en `:359-373`. La fila 20 remite a «El revisor», una sección que no existe. La cabecera sigue diciendo «PLANTILLA … Estado: EN CURSO». | `LIMPIEZA-TESTS-CI.md:3`, :493, :497, :499-501. |
> | b7 | menor | Los dos bloques de HISTORIA propuestos llevan el mismo encabezado. El precedente distingue el segundo con un sufijo. | `LIMPIEZA-TESTS-CI.md:427` y `:441`; `docs/state/HISTORIA.md:16659` y `:16693` (trazas-ablacion). |
>
> **Lo que el encargo me pide comprobar expresamente:**
> 1. **Cada test nuevo puede fallar, y el rojo que describe el informe cuadra con el código.** En A, el mensaje es `carpeta.name` / `nueva.name`. En B, rojo con el `ci.yml` de `main`. En el tope, `(10, 10)` con `TOPE_SEGUNDOS = 10`. En el perfil, `InvalidArgument` sin registrar. Lo que no sujetan está en b3.
> 2. **El perfil de hypothesis no esconde ningún test lento hoy.** Los cinco `@given` que pierden el plazo de 200 ms tardan entre 0,04 y 0,10 s por 100 ejemplos (`--durations`). Los otros cuatro ya llevaban `deadline=None`. En la CI, el perfil `ci` ya no tenía plazo (`hypothesis/_settings.py:1227-1239`). Que hereda del perfil activo está medido (`:694`, `:1120-1163`). Lo que queda: ya no hay señal por test de un ejemplo lento. Solo quedan el `HealthCheck.too_slow` de generación en local (en la CI lo suprime `ci`) y la duración total del paso `test`. El informe no lo dice.
> 3. **README, mql5/README y HANDOFF, frase a frase:** cuadran salvo a3 y a4.
> 4. **El párrafo de RITUAL:** b1, b2 y b4. No toca lo que fija `test_push_atomico.py`: no hay bloque de código y se queda un solo push en bloque.
> 5. **Fechas reservadas.** Conté las fechas de las líneas añadidas, sin imprimir ninguna reservada, contra `casos_reservados` (34 casos):
>    - fuera del Archivo 97: 11 fechas ISO distintas y 1 coincidencia;
>    - Archivo 97 (copia literal de `main`): 26 fechas, 0 coincidencias;
>    - lo que el informe tiene sin commitear: 3 fechas, 0 coincidencias;
>    - fechas escritas en palabras: 0 coincidencias.
>
>    La coincidencia no la escribe la rama: es un texto que ya estaba en `main`, igual, y que la rama solo cambia de línea al reescribir un documento. No la localizo más para no señalar qué día está reservado. Ninguna frase nueva lleva una fecha reservada.
>
> ### Lo que no pude comprobar
> - **Volver a medir la guardia con `gh run cancel` / `gh run rerun`.** Me negó pasarle el JSON por tubería; la forma que propone, un guion con Write, escribe. Lo sustituye: el informe :108-111 y la lectura de `guardia.py:5273`. El clasificador tampoco.
> - **Si el límite del job (20 min) cancela un run `queued`**, que es lo que el párrafo da por hecho, y **si el límite de un paso deja el job en `failure` o en `cancelled`.** Son comportamientos de GitHub y no tengo evidencia en local. La rama del `exit 1` es fallo seguro.
> - **Qué hace `timeout` fuera o dentro de `sudo` en un runner real.** F6 no lo ejercitó.
> - **`make check`**, que escribe. Lo sustituyen el log (sello sobre el árbol de d594d854) y lo que cuenta el informe de A a D.
> - **Dos ficheros de tests que no ejecuté:** `test_guardia_falsos_positivos.py`, que crea carpetas en la del usuario, y `test_estado_sesion.py::test_nunca_bloquea_y_es_rapido`, que lanza el hook. Los sustituyen el log (3930 passed) y la CI. Fuera del repo solo queda `gfp-bfdxlsx2`: ningún `gfp-<pid>-<n>` suelto.
> - **Que el encargo esté copiado tal cual:** no tengo el prompt original.
> - **P-G y la verificación:** solo leí las partes que tocan a cada hallazgo.
> - **Mi exposición de hoy.** No abrí material. Llamé a `casos_reservados` (es la asignación, «no es abrir») y solo imprimí recuentos. Los pytest que ejecuté no leen `data/`. Escribieron, como mucho, en `.hypothesis/`, que está ignorado. Si se sigue el precedente del revisor del 2026-12-04, esto lleva su fila en HOLDOUT; lo decide la sesión.
> - **Dos negativas de la guardia:** pasarle el JSON por tubería y un `for` sobre los commits. El listado lo saqué con `git log --stat`.
>
> ### Comandos ejecutados
> 1. `git branch --show-current`; `git merge-base main HEAD`; `git log --format='%h %s' main..HEAD`; `git diff --stat main...HEAD`; `git status --short`
> 2. Read: el encargo, `contrato.yaml` y el informe (del disco)
> 3. `uv run python scripts/contrato_rama.py`
> 4. `ls -la make-check.log`; `grep` de SELLO, PICO, DURACION y passed en el log; `git rev-parse <7 commits>^{tree}`
> 5. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD` (de los regímenes y entero)
> 6. `git log main -- data/manifests/README.md`; `sed -n 55,70p scripts/git-hooks/pre-commit`
> 7. `git diff main...HEAD --` de HOLDOUT-EXPOSICIONES, los tests, `ci.yml`, `conftest`, RITUAL, F17-HISTORIAL, `data/manifests/README`, `tests/README`, `historial.py`, CLAUDE.md, MASTER_PLAN, HANDOFF, README, `mql5/README` y PROJECT_STATE; `--numstat` de HISTORIA
> 8. `grep` de pyproject y del Makefile; Grep de SENSIBLES y de `gh run` en `guardia.py`; `sed` de `settings.json`
> 9. Read: `test_ci_workflow.py` y `test_hypothesis_perfil.py`; `sed` de `hypothesis/_settings.py` (perfiles y `_CI_VARS`)
> 10. Grep de `@given`, `@settings`, `deadline` y `from hypothesis` en `tests/`; `sed` de los cinco tests
> 11. `uv run pytest -p no:cacheprovider --durations=0 --durations-min=0`, de los 3 ficheros nuevos y los 5 `@given` (dos veces)
> 12. `uv run python -c`: mutantes en memoria de `test_ci_workflow`
> 13. Read y Grep de RITUAL.md (1-40, 88-177, 200-409); `sed` de las skills abrir-rama y cerrar-rama
> 14. `ExportarTicksFTMO.mq5:42-43`; `ls` de `data/manifests/f17` y del anexo F17; Grep y Read de F17-CORRIDA-HISTORIAL.md; `head` del anexo `manifiesto_f17.md`
> 15. `head historial_real.py`; `grep modificaciones_preparadas`; `git log main -- docs/HANDOFF.md`
> 16. Grep y `sed` de `add_parser` en `cli.py`; `grep` del Makefile (sync/hooks); `ls` de research y de la hoja de ruta
> 17. `find mql5`; `cat` de los README de las subcarpetas; `sed generar_capa.py`; `grep` de MASTER_PLAN (F28-F32)
> 18. Grep del estado de A-18; fecha de ADR-0069; `grep log-failed`; `grep pegada` en RITUAL
> 19. `printf … | python .claude/hooks/guardia.py` (negado por la guardia)
> 20. `gh run view --help`
> 21. `sed -n 149p/152p/157p PROJECT_STATE.md | wc -c`; `wc -c`; Read de `docs/state/README.md`; `grep`/`sed` de HISTORIA
> 22. `uv run python -c` con `casos_reservados` (tres veces: fechas ISO, localización tapada y fechas en palabras)
> 23. Grep y Read de P-G.md (d.3) y Grep de 2-VERIFICACION-LIMPIEZA.md
> 24. `gh run view 47551543909 --json …` (intentos 2 y 1); `--log-failed | grep` (x2); `--log | grep SKIPPED` (x2)
> 25. `for … git show --stat` (negado por la guardia); `git log --stat main..HEAD`
> 26. `grep` de los encabezados de F17-HISTORIAL; Grep y Read de ACTIVAR-SESION-07.md:1008-1015; `ls` de `gfp-` en la carpeta del usuario
> 27. `uv run python -c` (líneas de `tempfile.py`); Grep de Flaky en `docs/`; Read de XDIST-MAKE-CHECK.md:522-537
> 28. `git tag --list "stable/F40c*"`; `git branch --list`; `git ls-remote --heads origin`; `sed` de HOJA-DE-RUTA:802-808, de `cli.py` (`contar_tests`) y de los tests citados; `grep -n` final de líneas

## Lo que se hizo con los hallazgos del revisor

Todos en un commit propio, el de la revisión, con su `make check` y su run en la CI de `fix/`.

| # | Gravedad | Qué se hizo |
|---|---|---|
| b1 | bloquea | **Arreglado.** El párrafo de RITUAL.md ya no manda apuntar el run de `main` en el registro del cierre, que entra con el merge. Ahora: «en el informe de la rama si era el de `fix/<rama>`, y en el mensaje final del cierre si era el de `main`», con el porqué (tras el tag, en `main` solo cambia `PROJECT_STATE.md`). El mensaje final del cierre ya lleva el run de la CI y su `conclusion` (`cerrar-rama`, «Artefacto»). |
| b2 | importa | **Arreglado y medido.** El criterio se lee con `gh run view <run> -v`. Medido: el run `47551543909` en marcha, consultado sin `-v` justo después de empujarlo (13:04:50), enseñaba solo «JOBS * python (ID 145772152784)», sin pasos. La guardia dejó `gh run view 47551543909 -v` (ejecutado al volver el revisor, antes del `date` de las 13:49), y el párrafo lo dice. |
| b3 | importa | **(1) Arreglado.** Test nuevo `test_base_usa_la_carpeta_limpia_si_el_temporal_lleva_un_fragmento`: si el temporal lleva un fragmento de `SENSIBLES`, `base` es `gfp-<cifras>-<cifras>` en la del usuario; si no, el propio temporal. En la CI de Linux el temporal no lleva fragmento y toma la segunda rama; la primera es la de Windows, donde vivía el fallo y donde se sella cada `make check`. **Cómo se vio rojo: por construcción.** La guardia niega ejecutar en un clon desechable el fichero con `base` devuelto a `mkdtemp` (medido por JSON antes de lanzarlo: exit 2, «el codigo nombra la carpeta \…»). Lo que propone (rutas literales o la CLI) no sirve aquí, y no se lanzó por ninguna otra vía, ni en el clon ni en el árbol. En su lugar, un guion de la carpeta de trabajo que solo lee (`ltc_mkdtemp_patron.py`) pasó 200.000 nombres de la secuencia de `mkdtemp` por el patrón del test: `0 de 200000 nombres de mkdtemp casan`. El alfabeto de `mkdtemp`, `abcdefghijklmnopqrstuvwxyz0123456789_`, no tiene «-», así que con `mkdtemp` el `fullmatch` falla siempre. **(2) Arreglado.** Test nuevo `test_el_timeout_corre_dentro_de_sudo` en `test_ci_workflow.py`. **Cómo se vio rojo: en un clon desechable** (`git worktree add --detach C:/Users/USER/ltc-rojo HEAD`, en la carpeta del usuario porque la ruta de la carpeta de trabajo lleva `AppData\`), con el `ci.yml` del clon en la forma de P-G y el test idéntico al del árbol (la guardia lo dejó: JSON, exit 0). Resultado: `1 failed, 2 passed`, y el que falla es el nuevo. Clon borrado (`git worktree remove --force`; `git worktree list`, solo el repo). La propuesta F nombra ya los tres tests de A. |
| b4 | importa | **Arreglado.** El párrafo cubre el modo de fallo nuevo: con el límite del paso, un `apt` colgado hace FALLAR el paso de ffmpeg, antes de `make check`. Ese fallo no es un resultado: se relanza una vez con `gh run rerun`, y si vuelve a fallar en ese paso se para y se lleva su log al consultor. No es «cualquier otro fallo» de la puerta de `fix/` ni una CI roja de «Si la CI sale roja», que son las de `make check`. |
| b5 | importa | **Declarado.** Fila nueva en «En qué me aparté de P-G»: el mecanismo de A, con un nombre forzado en el árbol (deshecho con `git checkout --`); el tope de C, por mutación en el árbol (deshecha con `sed`); y el test de `base`, por construcción. La fila 17 de «El encargo, punto por punto» dice ahora «Hecho de otra forma en tres casos». |
| b6 | importa | **Arreglado.** Cabecera y `## Estado` al día, filas 19, 20, 22 y 24 corregidas; las dos secciones del revisor existen. |
| b7 | menor | **Arreglado.** El segundo bloque de HISTORIA lleva sufijo, como el precedente de `trabajo/trazas-ablacion`: «…, la del exportador de F17, pagada en lo del runbook». |
| a1 | importa | **Arreglado.** B ya no afirma «la señal no llega». Dice lo documentado y que no está medido. La tabla de desviaciones lo repite. Lo no medido va también a «Lo que no se pudo medir o decidir». |
| a2 | menor | **Arreglado.** `docs/state/README.md:81` y `:89-90`, y la precisión de `test_push_atomico.py:132-141`: «exactamente uno», solo para RITUAL. |
| a3 | menor | **Arreglado.** `mql5/README.md`: los README de las subcarpetas «van por detrás». Sus títulos nombran lo que falta; el de `Include/Botsito/` no nombra `Generado.mqh` y llama v1 al journal; el de `tester/` es solo un título. |
| a4 | menor | **Arreglado.** `data/manifests/README.md`: el consultor revisó la versión de su PARADA 2, y la final lleva los cambios de su respuesta; las dos, con su sha256, y la final entera, en el anexo. |
| a5 | menor | **Arreglado.** El docstring de `test_ci_workflow.py` cita ya LIMPIEZA-TESTS-CI.md, B, en vez de la línea de Technical Debt que saldrá al cerrar. |
| Punto 2 | (nota) | A «Lo que no se pudo medir o decidir»: el perfil quita la señal por ejemplo. Quedan, en local, `HealthCheck.too_slow` y, en los dos sitios, las duraciones. |
| Su exposición | — | Fila nueva en HOLDOUT-EXPOSICIONES del 2026-12-05, escrita a las 13:49, como el precedente del revisor del 2026-12-04: tres llamadas a `casos_reservados` con solo recuentos, y `pytest` que no lee `data/`. Ninguna exposición. |

Tras los arreglos: los tests que leen RITUAL, los manifiestos y los README, y el de la CI, `40 passed`;
el fichero de la guardia entero, `51 passed, 6 xfailed`; ruff y mypy en verde; recuento de tests
2315 → 2317 (las dos funciones nuevas).

**Negativas de la guardia desde D** (todas por juntar dos ejecutables en una llamada, descuido de la
sesión; las tres con su forma propuesta, separarlas, y separadas): `git diff --stat` + `uv run python
-c`; `grep` + `date`; `sed` + `rev`. Y la del clon del test de `base`, medida por JSON y no lanzada
(b3).

**El run del commit de la revisión.** Ese commit se empuja también a `fix/limpieza-tests-ci`. Su run
(el del último commit) no puede ir dentro del propio commit: se da en el mensaje final a Aleks.
Fue el `47560352491` sobre `08e52750`: paso de ffmpeg 13 s (19:34:25Z a 19:34:38Z), `1 failed, 3834
passed, 103 skipped in 414.29s`, con el único fallo aceptado (`test_state_check_ok_on_real_repo`).

**El commit de la revisión del consultor** (2026-12-05) trae `docs/README.md:11` (D), el mensaje del
consultor al final del encargo y el uso del plan («No lo tengo»: pendiente de Aleks). Su run, el del
último commit de la rama, va en el registro del cierre.

## Estado

Lista para revisión, NO cerrada. Hechos la fase 0 y A a E, cada uno con su commit y su `make check`
sellado. Hecha la propuesta de F para la orden de cierre, sin tocar «Technical Debt» en la rama. F6
corrió dos veces sobre `d594d854`, con un solo fallo, el aceptado. El revisor dio 1 bloquea, 6 importa
y 5 menor: todos arreglados o declarados en el commit de la revisión, que lleva su propio run. Sin
PARADAS. El uso del plan, al abrir y al entregar: pendiente de Aleks. El consultor la revisó el
2026-12-05 y la da por buena; antes del cierre, un commit más corrige `docs/README.md:11` (D).

Rama lista para revisión, NO cerrada.
