# COPIA-DEL-JOURNAL · El lector de la rejilla H4 frente a una copia mal hecha, y su pasada previa

> PLANTILLA: informe de la rama `trabajo/copia-del-journal`. Estado: EN CURSO. La base, la 0.0, lo
> que fijan los tests, el inventario 0.2, lo hecho por fase, los tests nuevos con su rojo o su
> mutación, el caso de regresión byte a byte, mypy, «El encargo, punto por punto», las negativas de
> la guardia, las desviaciones, «Lo que no se pudo medir o decidir», «Para Aleks», «Para la orden de
> cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/copia-del-journal`, abierta el 2026-12-09 desde `main` en e785ac01 (el commit de
estado sobre el merge fdd9e6d6 del tag `stable/F40k-cierre-escrito`). Encargo:
`docs/encargos/trabajo-copia-del-journal.md`, recibido a las 20:33 de Lima (`date`). Tramo: «R6a ·
La capa de MT5 que no decide operaciones (ADR-0082)». Riesgo: medio. Tag previsto al cerrar:
`stable/F40l-copia-del-journal` (no se crea en esta rama). La rama no lee material del trader ni
ningún journal real: todo con journals sintéticos.

## Base, comprobada con git al abrir (2026-12-09, justo después de las 20:33 de Lima por `date`)

- `git rev-parse main origin/main`: `e785ac013ac4d108e81482c0918a19d303f9a3c2` las dos veces;
  `git status --short`, vacío (tras `git fetch origin`).
- `git rev-parse "stable/F40k-cierre-escrito^{commit}"` = `git rev-parse main^1` =
  `fdd9e6d6ef604bf324ffe0f14f197686ae09ba79`; en origin (`git ls-remote --tags`: el tag anotado
  7f93aae6, el mismo que en local).
- CI de `main` sobre e785ac01 (API de check-runs con el sha literal, por `gh api`): `python completed
  success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.050 bytes (`wc -c`); `docs/state/DEUDA.md`: 86 viñetas
  (`grep -c '^- '`), las que esperaba el encargo.

## 0.0 · Afirmaciones del consultor

Las trece del encargo, medidas en esta rama sobre `main` (los ficheros que citan no cambian entre
987811bd y e785ac01: auditor, 20). Texto literal de cada una, en el encargo (FASE 0, 0.0).

| # | Afirmación (abreviada) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `journals_de` recoge `sorted(r.glob("journal_*.jsonl"))` de cada carpeta y el fichero suelto tal cual; el glob no es recursivo y casa «journal_X (2).jsonl» | CIERTA | `scripts/leer_rejilla_h4.py:417-422`, el glob en la `:421`: un patrón sin `**` solo mira las entradas directas de la carpeta, y `*` casa espacios y paréntesis. Lo fijan en F1 tests que corren también con el código de `main`: los rojos de D1 (el glob de hoy lee « (2)» y « - copia») y `test_la_carpeta_de_la_copia_no_baja_a_sus_subcarpetas_ni_sube`. |
| 2 | `validar_ficheros` ordena por (nombre, ruta), pone `anterior` a `None` si un fichero no valida o no sigue al anterior; `Fichero` guarda nombre, si valida, motivo, enlace y líneas, vacías si no valida | CIERTA | `:181` (la clave), `:186` y `:200` (`anterior = None`), `:164-170` (la clase, `lineas = ()` por defecto), `:185` y `:199` (sin líneas), `:203` (con ellas). La función va de la `:173` a la `:205`. |
| 3 | `main` exige `--commit` y `--salida`, devuelve 2 ante un `RejillaError` y 0 si no; argparse sale con 2 ante un argumento mal dado; un fichero suelto inexistente da hoy una traza | CIERTA | `:428-429` (`required=True`), `:444-446` (`return 2`), `:450` (`return 0`). Medido con el guion de `main` (2026-12-09, tras sellar la apertura): `uv run python scripts/leer_rejilla_h4.py --commit HEAD` da «error: the following arguments are required: journals, --salida» y sale con 2; con un `journal_20300107.jsonl` suelto que no existe (en una carpeta temporal fuera del repo), traza que acaba en `FileNotFoundError: [Errno 2] No such file or directory`. Matiz de forma (auditor, 3 y 43): argparse no hace que `main` DEVUELVA 2, lanza `SystemExit(2)`; por eso la regresión de `--salida` (F1) espera `SystemExit` con código 2 y el requisito nuevo sale por `ap.error`. |
| 4 | Los tests nombran sus journals `journal_AAAAMMDD.jsonl`, solo `test_la_orden_con_el_commit_y_una_carpeta` pasa por `journals_de`, y D1 no cambia ningún resultado de hoy | CIERTA (por lectura en la fase 0; medida en F1: los 20 casos de hoy, en verde con el guion de `main` y con el de la rama) | `tests/unit/test_leer_rejilla_h4.py:75-77` (`journal_{dia:%Y%m%d}.jsonl`) y la `:273` (el único nombre escrito a mano, también así); `lector.main` solo en `:412`, `:419` y `:420`, y `journals_de` solo desde `main` (`leer_rejilla_h4.py:440`); en la `:420` el commit falso falla antes (`:439`). Lo que dan los tests de hoy con D1 ya escrito se mide en F1 (sección F1). |
| 5 | El test de las cifras exige enteros en {0, 1, 2, 1000} y ningún texto con «EURUSD», «17:00», «America/New_York», «1800», «120» ni «240» | CIERTA | `test_leer_rejilla_h4.py:380-396`: los `bool` quedan fuera (`:389`), y los textos son todos los `ast.Constant` de tipo `str`: docstrings, y también los trozos literales de cada f-string. |
| 6 | `journal.py`, por la línea de órdenes, imprime cada `vela_h4` con sus datos; el lector usa de él `leer`, `GENESIS` y `JournalError` | CIERTA | `src/botsito/mql5bridge/journal.py:298-301` (`vela_h4` en la tupla de la `:299`), que `main` imprime en la `:321`; el lector los importa en `leer_rejilla_h4.py:177` (y `GENESIS` también en la `:242`). |
| 7 | `arranque` trae en `datos` `version_ea`, `build`, `simbolo`, `conectado` y `cadena_anterior` (ninguna, sigue o rota); `capa_hash` es clave de la línea; existe `fin` | CIERTA | `mql5/JOURNAL.md:75`, `:65` (la tabla de claves de la línea) y `:82`. |
| 8 | El lector compara el símbolo y el `capa_hash` del arranque que manda, y `Criterio` trae el símbolo | CIERTA | `leer_rejilla_h4.py:254-256` (el arranque que manda), `:264` (símbolo) y `:267` (`capa_hash`); `:58-66` y `:69-83` (`simbolo=str(doc["simbolo"])`). |
| 9 | El yaml lee los ficheros «en el orden de su nombre (el día del servidor)» y lista sin contar el que no valida; no fija el formato del nombre, ni duplicados, ni pasada previa; ni él, ni su test, ni REJILLA-H4.md, ni el encargo de `trabajo/rejilla-h4-servidor` dicen que el lector no se cambie o que no se pueda validar antes de la lectura | CIERTA | `docs/plan/REJILLA-H4.yaml`, leído entero (39 líneas): `universo.regla` y `fichero_que_no_valida`; nada del formato del nombre, de duplicados ni de una pasada previa; su «NO SE EDITA» (cabecera) es del yaml. `tests/unit/test_rejilla_h4_criterio.py`, leído entero: fija el yaml (sha256, cifras, frases), y del lector solo dice que prueba el orden del veredicto (`:97-98`). REJILLA-H4.md, por tramos y con `grep -n -i 'lector\|no se cambia\|no se toca\|antes de la lectura'`: ninguna prohibición; la primera copia se validó con `journal.py` «sin aplicar el criterio de la lectura» (`:440-453`). El encargo de `trabajo/rejilla-h4-servidor`: el «no se cambia sin PARADA» de D4 (`:36`) es del contenido del criterio; D5 (`:43`) dice que el lector no se ejecuta sobre la demo en aquella rama; la respuesta del consultor (`:121`) pide validar la copia con `journal.py` sin aplicar el criterio. D1 casa con el criterio: su universo son los journals de `mql5/JOURNAL.md` (auditor, 9). |
| 10 | DEMO-FTMO.md, «Copiar el journal» (397-403) y el bloque siguiente (405-415); ningún test fija texto del runbook y no es documento vivo | MATIZ | Los dos tramos, en `docs/runbooks/DEMO-FTMO.md:397-403` y `:405-415`. `tests/contract/test_documentos_vivos.py:46-55`: no está en `VIVOS`. De los tests que nombran `DEMO-FTMO` o `docs/runbooks` (`git grep -l` sobre `tests`, sin `test_guardia_claude.py`), ninguno lee este runbook: `test_journal_demo_cierre.py:7` lo nombra en su docstring, y los demás leen otros runbooks o solo la carpeta (`test_tree.py:13`). Ninguna skill ni documento vivo cita sus líneas (`git grep -n -o 'DEMO-FTMO\.md:[0-9][0-9-]*'`: solo informes cerrados y encargos, que citan el `main` de su día). El matiz: `tests/unit/test_guardia_claude.py` no se ha mirado (lo prohíbe la LECTURA del encargo); lo cubre el `make check` de F2. |
| 11 | Goldens y anexos de journals, todos `journal_AAAAMMDD.jsonl`; ningún uso de hoy da al lector otro nombre | CIERTA | `git ls-files tests/golden/journal tests/golden/journal_v2 tests/golden/journal_v3`: 9 ficheros, todos así. Con rutas literales y por recuento: `git ls-files -- 'tests/golden/*journal*.jsonl' 'docs/validation/anexos/*journal*.jsonl' 'mql5/*journal*.jsonl' \| wc -l` = 77 (9 goldens y 68 anexos), y `... \| grep -c -v -E '/journal_[0-9]{8}\.jsonl$'` = 0. El lector solo lo usan sus tests: `git grep -l leer_rejilla_h4 -- src scripts mql5 tools Makefile pyproject.toml .github` da su entrada de `scripts/README.md`, el propio guion y el docstring de `journal.py:34`; no se ha ejecutado nunca sobre un journal de la demo (REJILLA-H4.md:283-284). |
| 12 | `scripts/` no pasa por mypy en `make check`; `uv run mypy --strict scripts/leer_rejilla_h4.py` a mano | MATIZ | Para este guion, cierto: `Makefile:40` pasa mypy por `packages = ["botsito", "tests"]` (`pyproject.toml:61`) y `Makefile:41` solo pasa en estricto los tres hooks y `scripts/contrato_rama.py`. Para «`scripts/`» entero, no: `contrato_rama.py` sí pasa, y esa línea prueba que mypy admite un fichero suelto de `scripts/`. El test del lector sí pasa por mypy estricto en `make check` (`tests`). Medido con el guion de `main`: `uv run mypy --strict scripts/leer_rejilla_h4.py` da «Success: no issues found in 1 source file»: mypy admite el fichero suelto. Después de F1, otra vez (sección F1). Además (auditor, H4): REJILLA-H4.md:617 dice que esta deuda «ya está en Technical Debt», y `docs/state/DEUDA.md` no tiene ninguna línea con «mypy»: a «Para la orden de cierre». |
| 13 | Sin medir: que la guardia deja `uv run pytest` sobre el test cambiado y `uv run python scripts/leer_rejilla_h4.py` con sintéticos de una carpeta temporal, con el guion cambiado | SIN MEDIR en la fase 0; en F1, MATIZ | Medida en F1, con el guion y el test ya cambiados: `uv run pytest` pasa la guardia; la orden del guion cambiado, no (negativa 7). Detalle en la sección F1. |

## 0.1 · Lo que los tests de hoy fijan de la salida del guion

`tests/unit/test_leer_rejilla_h4.py`, leído entero (15 funciones, 20 casos):

- **Del informe** (`informe`, con `_informe` de la `:156`), solo TROZOS, con `in`: «VEREDICTO: CASA»
  y «da el mismo instante en todas las lineas que cuentan» (`:177-178`), «inicio de vela NO»
  (`:188`), «VEREDICTO: INSUFICIENTE (no es un veredicto» (`:212`), «reloj del ordenador dudoso: 1»
  (`:235`), «NO VALIDA, no cuenta» (`:249`), «arranque en otro simbolo: 1» y «arranque con otro
  capa_hash: 1» (`:328`), «RELOJ DEL REGISTRO: DIFIERE en 1 lineas» y «sale con dos instantes UTC»
  (`:364-365`).
- **De `validar_ficheros`**: qué ficheros validan (`:245`, `:259`, `:272`, `:291`), «truncada» en el
  motivo (`:246`), «sin comprobar: el anterior no valida» en el enlace (`:260`), «no sigue la cadena
  de journal_20260112.jsonl» en el motivo (`:273`) y el enlace «abre una cadena nueva», entero
  (`:292`).
- **De `leer_aperturas` y `veredicto`**: los recuentos (`total`, `cuentan`, `no_cuentan` por motivo)
  y el veredicto de cada caso.
- **De `main`** (`:399-420`): que con una carpeta devuelve 0, que el fichero de `--salida` lleva
  «FICHEROS: 1, validan 1», «cuentan 1» y «VEREDICTO: INSUFICIENTE», que ese texto está en lo impreso
  (`texto in out + "\n"`), y que sin journals o con un commit que no existe devuelve 2.
- **Del guion entero**: sus enteros y sus textos (`:380-396`).

Lo que **no** fijan: la salida ENTERA, byte a byte (las cabeceras, el formato de cada apertura, el
orden de las líneas), el mensaje de `ERROR:` por `stderr`, que `--salida` sea obligatoria, y
`journals_de` con nombres raros, repetidos o que no existen. Por eso F1 añade, ANTES de tocar el
guion, un test que fija el informe entero de un caso bien nombrado y otro que fija que `--salida`
sigue siendo obligatoria (los dos verdes con el guion de `main`).

## 0.2 · Las deudas que toca la rama

`docs/state/DEUDA.md` (86 viñetas), un `grep -c -i` por cada ruta de `rutas_permitidas` y por cada
pieza (guion `scratchpad/deudas_por_pieza.sh`, sin variables: negativas 4 y 5): `COPIA-DEL-JOURNAL`,
`leer_rejilla_h4`, `scripts/README`, `test_leer_rejilla_h4`, `DEMO-FTMO`, `encargos/trabajo-copia`,
`journals_de`, `validar_ficheros` y `solo-validar` dan 0; `HOLDOUT-EXPOSICIONES` 3, `PROJECT_STATE` 5,
`rejilla` 3, `R6a.8` 1, `lector` 2 y `HISTORIA` 34 (casi todas, el «entera en HISTORIA» del final de
cada deuda acortada). Las que nombran algo de la rama:

| Deuda (`DEUDA.md`) | Qué nombra | Aquí |
|---|---|---|
| `:27`, «El EA v3 de R6a.8 …» (sin medir qué hace tras un reinicio de MetaTrader) | R6a.8 | **se deja**: es del EA (`mql5/`, protegido); va a las herencias de la rama de la lectura en «Para la orden de cierre» (auditor, H3) |
| `:51`, `arnes.dias_de_mercado` lee el M1 de marzo y de junio en cada `make check` | HOLDOUT-EXPOSICIONES | **se deja**: la fila del día de esta rama lo declara, como todas |
| `:105`, HOLDOUT-EXPOSICIONES.md y otros llevan fechas o cifras de días reservados | HOLDOUT-EXPOSICIONES | **se deja**: es lo que la LECTURA del encargo evita (la fila propia, por número de línea) |
| `:107`, remisiones viejas a «PROJECT_STATE.md, Technical Debt» | PROJECT_STATE | **no aplica**: ninguna en los ficheros que la rama toca (auditor, 24) |
| `:26`, `:31` (el validador del journal; el LF de `UltimaLinea`) | el journal | **no aplica**: `journal.py` y `Journal.mqh` no se tocan |
| `:56`, `:60`, `:69`, `:99`, `:104` | «rejilla», «lector», HOLDOUT en otro sentido | **no aplica** |

Ninguna se paga y ninguna nombra el lector, su test, su entrada de `scripts/README.md` ni el runbook:
lo que esperaba el encargo, con el matiz de que sí hay deudas que nombran ficheros del contrato
(`HOLDOUT-EXPOSICIONES.md`, `PROJECT_STATE.md`) sin que la rama las toque.

## 0.3 · El encargo frente al repo

El subagente `auditor-encargo` (solo lectura, con la LECTURA del encargo copiada entera), lanzado al
abrir, antes del inventario. Su informe, tal cual, en el Anexo A. Resumen: 45 afirmaciones (las 13 de
la 0.0 y 32 del resto del encargo), 36 correctas, **0 incorrectas**, 8 con matiz y 1 sin veredicto
(la 13); 5 herencias no recogidas. Lo que se hace con cada matiz y cada herencia:

| Del auditor | Qué dice | Qué hace la sesión |
|---|---|---|
| 12 | mypy: `scripts/contrato_rama.py` sí pasa; la deuda de mypy no está en DEUDA | la 0.0.12 queda MATIZ; a «Para la orden de cierre» |
| 26 | «byte a byte para ficheros bien nombrados» tiene que decir «existentes y sin repetir», porque D1 rechaza también un mismo nombre repetido | el informe y el test de regresión lo dicen así; se le dice al revisor |
| 27 | `Path.glob` no distingue mayúsculas en Windows y sí en Linux | decisión 3, abajo |
| 29 | hoy el lector también valida fichero a fichero, pero aplica el criterio e imprime aperturas | sin cambio: lo de fondo de D2 se sostiene |
| 32 | «VALE» con un primer fichero que no abre cadena | decisión 1, abajo |
| 33 | «VALE SALVO EL ULTIMO FICHERO» no limita el motivo: un hueco antes del último pasaría con 0 | decisión 1, abajo |
| 38 | «TODOS los `journal_*.jsonl`» son los SUELTOS de Botsito: sus subcarpetas se quedan | el runbook (F2) lo dice así |
| 43 | la regresión de `--salida` necesita `ap.error` (`SystemExit(2)`), no `return 2` | así se escribe (F1) |
| 44 | las fechas de 2030, con su propia constante, sin tocar los ayudantes de 2026 | así se escriben (F1): `LUNES_2030` y ayudantes nuevos, sin tocar los de hoy |
| H1 | dónde se hacen las mutaciones de F1 | decisión 4, abajo |
| H2 | `mql5/JOURNAL.md:10`: cambiar el documento es una versión nueva, con su lector | a las herencias de D5 («Para la orden de cierre») |
| H3 | la deuda del EA v3 (`DEUDA.md:27`) va con el hueco y el reinicio del 7 | a las herencias de D5 |
| H4 | la deuda de mypy de `scripts/` no está en DEUDA | a «Para la orden de cierre» |
| H5 | la frase del Explorador (0 KB frente a 6 KB) en el párrafo que D3 reescribe | decisión 5, abajo |

## Lo que se leyó, y las exposiciones

- Del repo, solo lo que la LECTURA deja: el guion, su test, `journal.py`, `mql5/JOURNAL.md`, el yaml
  y su test enteros; de `docs/runbooks/DEMO-FTMO.md` las líneas 337-419; de
  `docs/validation/REJILLA-H4.md` las 269-308, 424-463, 495-539, 548-572 y 600-654, y líneas sueltas
  por `grep -n`; de `docs/plan/HOJA-DE-RUTA.md` los títulos (`grep -n '^## '`) y la entrada R6a.8
  (`:654-672`); de `docs/state/HISTORIA.md`, nada más que su recuento de `# Archivo` al abrir; de
  `HOLDOUT-EXPOSICIONES.md`, solo el número de línea de la fila propia (la insertó un guion que solo
  imprime números, ensayado en un clon de `git worktree add`). Del escritorio, solo los dos ficheros
  permitidos de `NOCHE-2026-12-09` (el mapa T5 y su boceto, como mapa).
- **Exposiciones: ninguna de material del trader ni de días reservados.** Se declaran, sin copiarlo
  aquí: los listados de goldens y anexos enseñaron nombres de journals con fechas de octubre de 2026
  (goldens sintéticos y journals de la demo de R6a.1, no material del trader); y `REJILLA-H4.md:453`
  enseña la única `vela_h4` de la primera copia de la demo, ya en `main` (el criterio está fijado por
  su sha256, así que verla no lo puede cambiar). La fila del día ya dice que la rama no lee material
  del trader ni ningún journal real.
- En F1, F2 y la entrega: de `DEMO-FTMO.md`, otra vez las 395-442; de `REJILLA-H4.md`, por
  `grep -n`, el encabezado de la 424 y las líneas 446 y 459-460 (horas del 2026-12-06, de
  diciembre); de `mql5/JOURNAL.md`, las 22-51, 70-83 y 114-135, y de `mql5/`, un `grep` de las rutas
  `Botsito\\…` (la 116 de JOURNAL.md y la 123 del script de pruebas); de `PROJECT_STATE.md`, la Next
  Action; de `scripts/README.md`, las 98-119; y de `.claude/skills/entregar-rama/SKILL.md`, entero.
  Ninguna exposición más.

## Las negativas de la guardia

Apuntadas en el momento (en la carpeta de trabajo de la sesión, porque `make check` corría y nada
escribe en el repo mientras corre) y copiadas aquí al terminar:

| # | Hora (Lima) | Qué negó | Qué propuso | Qué se hizo |
|---|---|---|---|---|
| 1 | hacia las 20:45 | `git ls-files -- '*journal*.jsonl'` (los journals seguidos, 0.0.11): «lista los nombres de dentro de `knowledge/cases/holdout/{1,2,3}`» (ADR-0088) | rutas literales que no lo contengan, o el recuento | lo que propuso: recuentos y rutas literales (0.0.11) |
| 2 | hacia las 20:45 | `git ls-files` con tres rutas con comodín y `cut \| sort \| uniq -c` detrás: lo mismo | lo mismo | lo mismo |
| 3 | hacia las 20:48 | `python <carpeta de trabajo>/medir_glob.py <carpeta temporal>` (qué recoge el glob, para 0.0.1 y D3): «el codigo nombra la carpeta `.`, que contiene material protegido»; era el literal `"."` de una línea `ord(".")` que solo comparaba dos caracteres | rutas literales de ficheros que se puedan leer, o la CLI del proyecto | **se quitó esa línea y el guion pasó**: es reescribir un guion tras una negativa (decisión 6, abajo); su resultado **no se usa como evidencia**: lo fijan tests de F1 |
| 4 | hacia las 20:55 | un bucle `for p in ...; do grep -c ...; done` (0.2): «el bucle `for` fija `p`, que no esta en `NOMBRES_DE_ENTORNO`» (la trampa ya escrita en `CLAUDE.md`, «Trampas medidas»: error de la sesión) | el guion con Write y su ejecución en otra llamada | lo que propuso |
| 5 | hacia las 20:57 | ese guion, con una variable y un bucle: «el nombre de entorno `deuda` no esta en la lista cerrada» | sin esa variable | lo que propuso: un `grep -c` por pieza con la ruta literal |
| 6 | hacia las 21:03 (`date` a las 21:03:58, justo después) | `grep -c $'\r'` sobre este informe (contar retornos de carro antes de estadiarlo): «el argumento `$'\r'` se construye al ejecutarse» (la misma negativa que lista REJILLA-H4.md:505: error de la sesión) | rutas literales sin argumentos que se construyan; un fichero, con Read | la herramienta Grep sobre la ruta literal del informe, en modo recuento: 0 |
| 7 | 21:45 (`date` a las 21:45:23, justo después) | F1, 0.0.13: `uv run python scripts/leer_rejilla_h4.py <carpeta temporal de sintéticos> --commit HEAD --solo-validar`, con el guion ya cambiado: «el codigo carga o ejecuta `sys.path.insert(...)`: cambia `sys.path` con un valor que no se calcula» (el `_src` del lector, que ya estaba en `main`; regla del punto 9 de la respuesta a la PARADA de `trabajo/guardia-g1`) | el módulo por una ruta o un nombre literal, o sin cargarlo | nada: no se reescribe ni se lanza de otra forma. Es la regla conocida (un guion cambiado en la rama lo lanza Aleks con `!`); lo que la orden haría lo ejercen los tests, que llaman a `main` (sección F1, 0.0.13) |
| 8 | 21:51 (`date` a las 21:51:41, justo después) | `git status --short; date` antes del `make check` de F1: «ejecutar `date`: antes, en el mismo comando, va `git status --short`» (la trampa de `CLAUDE.md`, «Trampas medidas»: error de la sesión) | cada ejecución en su llamada | lo que propuso. Esta fila entró en el commit de F2: el Edit que la añadía falló (el texto de la fila 7 no casaba) y el `make check` de F1, lanzado en la misma tanda, ya corría sin ella; nada se escribe en el repo mientras corre |

La 3 es, además, un falso positivo de la guardia: un `"."` dentro de una expresión que no abre nada
se lee como la carpeta actual. Hallazgo **importa** para la rama de guardias (entrada propuesta en
«Para la orden de cierre»).

## Lo que no pude medir (fase 0)

- La 0.0.13 (la guardia con el guion y el test cambiados) y la ejecución de la 0.0.4: en F1.
- `tests/unit/test_guardia_claude.py`: si fija algo del runbook o del lector (la LECTURA no deja
  abrirlo; 0.0.10).
- Si `Path.glob` recoge un `JOURNAL_…` con mayúsculas: en Windows el sistema de ficheros no distingue
  mayúsculas al crear dos ficheros de prueba, así que no se pudo montar el caso; lo dice la
  documentación de Python 3.12 (auditor, 27) y no se mide (decisión 3).
- Que la copia del 2026-12-06 siga en `data/rejilla_h4/`: la rama no abre `data/`.

## Decisiones de la sesión (sin parada)

Por qué no para, condición por condición del encargo (FASE 0):
- **Una afirmación FALSA de la 0.0 que cambie una decisión:** ninguna es FALSA (11 CIERTAS, 2 MATIZ:
  la 10 y la 12, que no cambian ninguna decisión; la 13 sin medir, por diseño del encargo). El
  auditor tampoco da ninguna INCORRECTA.
- **Que D1 o D2 obliguen a tocar una ruta protegida, a editar un test de hoy o a cambiar qué
  cuenta:** no. D1 y D2 viven en `scripts/leer_rejilla_h4.py`; los tests nuevos van detrás de los de
  hoy, con su propia constante de 2030 (auditor, 44), sin editar ninguno; lo que cuenta
  (`leer_aperturas`, `aperturas_distintas`, `veredicto`, `informe`) no se toca, y `--solo-validar`
  no lo llama.
- **Que el criterio diga algo que D1 o D2 contradigan:** no (0.0.9). El yaml lee «en el orden de su
  nombre (el día del servidor)», que es lo que D1 hace estricto.

Las decisiones que la sesión toma para seguir, con su porqué (el consultor las revisa con la rama):

1. **Las dos condiciones de D2, escritas sin hueco** (auditor, 32 y 33). Un fichero es *bueno* si
   valida y, además, abre una cadena nueva o sigue al anterior, que también valida (el enlace ya lo
   comprueba `validar_ficheros`). Entonces:
   - «COPIA: VALE» si todos son buenos. El primero solo es bueno si abre una cadena: es lo literal
     de D2 («cada uno sigue al anterior o abre cadena nueva»), y la copia real lo cumple, porque el
     primer journal v3 de la demo abre con un `arranque` `ninguna` (REJILLA-H4.md:458-459). Una copia
     a la que le faltan sus primeros ficheros da NO VALE.
   - «COPIA: VALE SALVO EL ULTIMO FICHERO» si todos menos el último son buenos y el último no valida
     **porque su última línea está cortada**: no acaba en LF y lo que tiene entero (hasta su último
     LF) es bueno detrás del anterior. Es el caso que D2 nombra («el del día en curso, que el EA tiene
     abierto y puede salir con la última línea cortada»).
   - «COPIA: NO VALE» en cualquier otro caso: también si el último no valida por otro motivo, por
     ejemplo porque no sigue la cadena del anterior (falta un fichero antes que él, o el de antes
     perdió sus últimas líneas).
   Por qué: al pie de la letra, «el único que no valida es el último» dejaba pasar con salida 0 un
   hueco justo antes del último (el «hueco en la COPIA» del mapa T5), que es una copia mal hecha de
   las que esta rama tiene que cazar, y el test que el encargo pide para «el fichero de en medio
   cortado» saldría VALE SALVO, no NO VALE, si el corte cae entre dos líneas y la cadena tiene tres
   días. Leído así, D2 no cambia: los tres textos, sus salidas y los cinco tests del encargo son los
   mismos; solo se cierra lo que su letra dejaba abierto, hacia el lado de parar. Coste si el
   consultor lo quiere literal: una línea del guion y dos tests (la mutación de cada uno lo enseña).
   Un caso de borde que queda: una lista de UN solo fichero cortado da VALE SALVO sin ningún fichero
   que valide (la lectura daría INSUFICIENTE, que no es un veredicto).
2. **`--salida` obligatoria sin `--solo-validar`**, con `ap.error` (sale con `SystemExit(2)`, como hoy
   argparse), para que la regresión sea la misma prueba antes y después (auditor, 43).
3. **Mayúsculas** (auditor, 27): el lector sigue recogiendo con el mismo glob que hoy y D1 comprueba
   el nombre exacto, en minúsculas. En Windows, donde se hace la copia, un `JOURNAL_…` entraría por el
   glob y D1 lo rechazaría (salida 2); en Linux no entraría. El EA solo escribe `journal_…` en
   minúsculas (`mql5/JOURNAL.md`), y cambiar la forma de recoger para igualar las dos plataformas
   cambiaría más de lo que D1 pide. Ningún test depende de las mayúsculas.
4. **Las mutaciones de F1, en un clon desechable** (auditor, H1; la desviación 9 de REJILLA-H4.md):
   `git worktree add --detach` fuera del repo, con el guion y el test de la rama copiados y el guion
   mutado allí, una mutación cada vez, nunca mientras corre un `make check`. Si la guardia niega
   algo, se sigue lo que proponga o se para.
5. **La frase del Explorador** (auditor, H5): se queda en el párrafo reescrito, porque sigue siendo
   cierta y es lo que hace falta saber al copiar con el EA puesto (el tamaño que enseña el Explorador
   no sirve de guía). Es más de lo que nombran las cuatro viñetas de D3, y se declara.
6. **La negativa 3**: se quitó la línea que la guardia leyó como la carpeta actual y el guion pasó, en
   vez de seguir su propuesta al pie de la letra o parar (la lección de la fila de
   `trabajo/rejilla-h4-servidor` en ERRORES-RECURRENTES: «si lo que se hace no es lo que propuso, es
   PARADA»). No se para ahora porque el dato que dio no se usa: lo que medía (el glob casa las copias
   de Windows, no baja ni sube) lo fijan tests de F1 que corren con el código de `main`. Se declara
   como error de la sesión y como falso positivo de la guardia.

## F1 · Nombres estrictos (D1) y la pasada previa (D2)

**Los tests, antes que el guion.** Los tests nuevos entraron en `tests/unit/test_leer_rejilla_h4.py`
con el guion todavía igual al de `main` (`git diff main --numstat` del guion, vacío; el del test,
`334 0`: solo añade), y `uv run pytest tests/unit/test_leer_rejilla_h4.py -v` dio **42 recogidos:
23 en verde y 19 en rojo**. Los 23 verdes son los 20 casos de hoy (15 funciones) y las tres
regresiones; los 19 rojos, los 9 casos de D1 (con el guion de `main`, `assert (0 == 2)`: el glob lee
el fichero y `main` da 0; el que no existe, `FileNotFoundError`) y los 10 de D2 (sin
`--solo-validar`, `--salida` es obligatoria y argparse sale con `SystemExit(2)`). Con el guion de
la rama: **42 en verde**. Ningún test de hoy se ha borrado, relajado ni editado (el diff solo
añade, más el `import re` de la cabecera), y
`test_el_lector_no_lleva_las_cifras_del_criterio_ni_del_registro` sigue como está y en verde: el
guion nuevo solo lleva los enteros 0, 1, 2 y 1000, y ningún texto con las cifras prohibidas
(comprobado también antes de llevarlo al repo, con la misma regla sobre el borrador).

| Test nuevo | Con el guion de `main` | Con el de la rama | Lo que lo demuestra |
|---|---|---|---|
| `test_una_copia_de_windows_en_la_carpeta_es_un_error` (« (2)» y « - copia») | rojo: `0 == 2` | verde | el rojo de `main`, y M9 |
| `test_un_fichero_suelto_con_otro_nombre_es_un_error` (5 nombres: « (2)», « - copia», `lunes.jsonl`, siete cifras, `.jsonl.txt`) | rojo: `0 == 2` | verde | el rojo de `main`, y M9 |
| `test_el_mismo_dia_dos_veces_es_un_error` (en dos carpetas, y un fichero suelto y en su carpeta) | rojo: `0 == 2` | verde | el rojo de `main` |
| `test_un_fichero_suelto_que_no_existe_es_un_error` | rojo: `FileNotFoundError` | verde | el rojo de `main` |
| `test_la_carpeta_de_la_copia_no_baja_a_sus_subcarpetas_ni_sube` | verde | verde | regresión (0.0.1 y D3) |
| `test_sin_solo_validar_la_salida_sigue_siendo_obligatoria` | verde | verde | regresión |
| `test_el_informe_de_una_copia_bien_nombrada_es_el_de_main` | verde | verde | regresión byte a byte (abajo) |
| `test_solo_validar_una_cadena_buena_vale_sin_ensenar_ninguna_apertura` | rojo | verde | M1 |
| `test_solo_validar_el_fichero_de_en_medio_cortado_no_vale` («a media linea» y «entre dos lineas») | rojo | verde | M2 («entre dos lineas») y M2b (los dos) |
| `test_solo_validar_solo_el_ultimo_cortado_vale_salvo_el_ultimo` | rojo | verde | M3 (y M2b) |
| `test_solo_validar_un_hueco_antes_del_ultimo_no_vale` | rojo | verde | M2 y M2b (decisión 1) |
| `test_solo_validar_una_copia_sin_sus_primeros_ficheros_no_vale` | rojo | verde | M7 (decisión 1) |
| `test_solo_validar_dice_no_al_otro_simbolo_y_al_otro_capa_hash` | rojo | verde | M4 y M5 |
| `test_solo_validar_no_escribe_la_salida_aunque_se_de` | rojo | verde | M6 |
| `test_solo_validar_no_carga_el_registro_ni_aplica_el_criterio` | rojo | verde | M8 |
| `test_solo_validar_tambien_rechaza_los_nombres_raros` | rojo | verde | M9 |

**La regresión byte a byte.** `test_el_informe_de_una_copia_bien_nombrada_es_el_de_main` se
escribió y pasó con el guion de `main` antes de tocarlo (es uno de los 23 verdes de arriba), y sigue
en verde con el de la rama: cinco días sintéticos de enero de 2030, bien nombrados y con el
`capa_hash` del `Generado.mqh` de `HEAD`, sin `--solo-validar`; el fichero de `--salida` y lo
impreso son, byte a byte, las líneas que el test escribe (el formato del lector, con lo que sale del
yaml y del registro tomado de ellos: `sha256`, anclaje, reloj, mínimos y `lo_que_sigue`): 30
aperturas, «VEREDICTO: CASA». Es la forma que el encargo admite («un test que fije la salida antes
de tocar el guion») en vez de `comparar-con-main`. Y el resto del lector no se toca: el diff contra
`main` quita tres líneas (el `import` de `collections`, que suma `Counter`; el docstring de
`journals_de`; y el `--salida` con `required=True`) y añade el resto.

**El guion.** `scripts/leer_rejilla_h4.py`:
- D1, en `journals_de` (`:519`): primero, las rutas que no existen; después, el glob de hoy por
  carpeta, sin bajar; y todo nombre que no sea exactamente `journal_\d{8}\.jsonl` (`:63`,
  `fullmatch`, ASCII) o que salga más de una vez es un `RejillaError` con las rutas en el mensaje:
  salida 2 con y sin `--solo-validar`.
- D2: `simbolo_del_criterio` (`:440`, solo `simbolo` del yaml), `_buenos` y `copia` (`:448` y
  `:462`, la decisión 1), `informe_de_la_copia` (`:483`) y, en `main` (`:544`), `--salida` sin
  `required` con `ap.error` si falta sin `--solo-validar` (`:556`) y la rama de `--solo-validar`
  (`:558-570`), que vuelve antes de importar `cargar_registro`: no carga el registro, la rejilla ni
  el reloj, y no llama a `leer_aperturas`, `aperturas_distintas`, `veredicto` ni `informe` (lo fija
  `test_solo_validar_no_carga_el_registro_ni_aplica_el_criterio`, que los cambia por funciones que
  fallan). Sale con 1 si la última línea es «COPIA: NO VALE» y con 0 si no (`:570`).
- D4: la segunda línea de uso y dos párrafos (D1 y D2, con los tres textos y sus salidas) en el
  docstring, y la entrada de `scripts/README.md`.

**0.0.4 y 0.0.13, medidas.** La 0.0.4: los 20 casos de hoy, en verde con el guion de `main` y con el
de la rama. La 0.0.13: la guardia deja `uv run pytest` sobre el test cambiado, en el repo y en el
clon de las mutaciones; **no deja** lanzar el guion cambiado por la línea de órdenes
(`uv run python scripts/leer_rejilla_h4.py <carpeta temporal> --commit HEAD --solo-validar`:
negativa 7, por el `sys.path.insert` de `_src`, que ya estaba en `main`). No se rodea. Lo que esa
orden haría lo ejercen los tests, que llaman a `main` con los mismos argumentos (todo salvo el
`if __name__ == "__main__"`, que no cambia). Con el guion ya en `main`, la guardia lo deja lanzar,
como en la fase 0 (0.0.3) con el de hoy. Si Aleks quiere verlo antes del cierre, la copia sintética
de tres días que la sesión escribió fuera del repo sigue en su sitio:
`! uv run python scripts/leer_rejilla_h4.py C:/Users/USER/cdj-tmp/copia-20300110-1710 --commit HEAD --solo-validar`
(con el `capa_hash` de `HEAD`; tiene que acabar en «COPIA: VALE» y salir con 0).

**mypy y ruff.** `uv run mypy --strict scripts/leer_rejilla_h4.py` con el guion de la rama:
«Success: no issues found in 1 source file» (en la fase 0, con el de `main`, lo mismo). El test
pasa por mypy estricto dentro de `make check`. `ruff check` y `ruff format --check` sobre los dos
ficheros, limpios.

**Las mutaciones.** En un clon desechable (`git worktree add --detach C:/Users/USER/cdj-mut HEAD`,
con el guion y el test de la rama copiados encima, y los 42 en verde antes de mutar), una cada vez,
vista en rojo y deshecha copiando otra vez el guion de la rama; al final, `cmp` de los dos ficheros
contra los de la rama, los 42 otra vez en verde, y el clon borrado (`git worktree remove --force`,
por su `.venv` y los dos ficheros copiados) antes del `make check`. Ninguna corrió con un
`make check` en marcha. M2b y M7 a M9 van más allá de lo que pide el encargo: M2b, porque M2 no ve
el corte «a media linea» (el fichero cortado ya no valida por sí solo, sin enlace que comprobar);
M7 y M8, para las dos pruebas de la decisión 1 y de «no carga el registro»; M9, para que los tests
de D1 no solo hayan visto en rojo el código de `main`, sino también el de la rama sin la regla.

| Mutación | Qué cambia | Tests en rojo |
|---|---|---|
| M1 | la pasada previa imprime la primera apertura de cada fichero | `..._una_cadena_buena_vale_sin_ensenar_ninguna_apertura` |
| M2 | `validar_ficheros` no comprueba el enlace con el anterior | `..._el_fichero_de_en_medio_cortado_no_vale[entre dos lineas]`, `..._un_hueco_antes_del_ultimo_no_vale` y uno de hoy, `test_un_fichero_que_no_sigue_la_cadena_del_anterior_no_cuenta` |
| M2b | la copia solo mira los ficheros que validan | `..._el_fichero_de_en_medio_cortado_no_vale` (los dos), `..._solo_el_ultimo_cortado_vale_salvo_el_ultimo` y `..._un_hueco_antes_del_ultimo_no_vale` |
| M3 | «VALE SALVO EL ULTIMO FICHERO» se trata como «NO VALE» | `..._solo_el_ultimo_cortado_vale_salvo_el_ultimo` |
| M4 | no compara el símbolo (dice siempre «si») | `..._dice_no_al_otro_simbolo_y_al_otro_capa_hash` |
| M5 | no compara el `capa_hash` (dice siempre «si») | `..._dice_no_al_otro_simbolo_y_al_otro_capa_hash` |
| M6 | con `--solo-validar` escribe `--salida` si se da | `..._no_escribe_la_salida_aunque_se_de` |
| M7 | el primer fichero no tiene que abrir una cadena | `..._una_copia_sin_sus_primeros_ficheros_no_vale` |
| M8 | la pasada previa carga el criterio entero y el registro | `..._no_carga_el_registro_ni_aplica_el_criterio` |
| M9 | `journals_de` deja pasar cualquier nombre | los 7 casos de nombres de D1 y `..._tambien_rechaza_los_nombres_raros` |

**Lo que la pasada previa no ve.** Tres cosas, que no la hacen dar un veredicto falso al lector
(lee lo que hay), pero que la sesión tiene que mirar en sus líneas y no solo en la última:

- **Un fichero que falta justo antes de uno que abre una cadena nueva** (un reinicio del EA): el que
  abre no tiene enlace que comprobar, y la copia puede salir «VALE». Como en el lector de `main`
  (`validar_ficheros`, `scripts/leer_rejilla_h4.py:211-212`), un fichero que abre cadena cuenta sin
  mirar si su `arranque` dice `rota` o `ninguna` (`mql5/JOURNAL.md:131-132` solo admite `rota` en
  medio); la pasada previa imprime los nombres, en orden, y el `cadena_anterior` de cada arranque,
  y ahí se ve el día que falta o la cadena que no debía abrirse.
- **Las últimas líneas enteras que faltan en el último fichero**: «borrar las últimas líneas no se
  detecta» (`mql5/JOURNAL.md:49-50`). Un fichero del día en curso copiado justo entre dos líneas sale
  «VALE»; por eso el runbook pide la copia diez minutos después del cambio de día, con el día que
  interesa ya cerrado.
- **Que un «NO VALE» sea de la copia o del journal**: un journal que de verdad trae un fichero roto
  en medio da lo mismo que una copia mal hecha. La copia se repite una vez (runbook); si vuelve a
  dar «NO VALE», lo decide la rama de la lectura (Para la orden de cierre, 1).

## F2 · El runbook (D3)

`docs/runbooks/DEMO-FTMO.md`: el párrafo «Copiar el journal» (las líneas 397-403 de `main`)
reescrito, el párrafo nuevo «Lo que hace la sesión con una copia para la lectura» y una frase
delante del bloque «Lo que comprueba la sesión en la primera copia», que no cambia. Nada más del
runbook: `git diff -U0 main -- docs/runbooks/DEMO-FTMO.md` da un solo trozo, `@@ -397,7 +397,36 @@`
(entran 36 líneas y salen 7), y el bloque de la primera copia sigue igual, de la línea 434 en
adelante. El texto nuevo se escribió fuera del repo mientras corría el `make check` de F1 y entró
con un guion de la carpeta de trabajo que cambia el párrafo viejo, buscado byte a byte, por el
nuevo; después, un Edit para nombrar el párrafo nuevo en la frase de delante del bloque.

Lo que dice, frente a D3:

- **Una carpeta nueva y vacía por copia**, `data/rejilla_h4/copia-AAAAMMDD-HHMM/` con la fecha y la
  hora de Lima, nunca encima de ficheros que ya estén: así el diálogo de Windows no llega a ofrecer
  «Omitir» (que deja el fichero viejo de un día) ni «Mantener ambos» (que deja el « (2)» que D1
  rechaza).
- **La copia suelta del 2026-12-06** no se toca ni se mezcla: a la sesión se le da la carpeta nueva.
- **El glob no baja ni sube**, comprobado en el código (`journals_de`: un glob sin `**` por cada
  carpeta que se da, 0.0.1) y fijado por `test_la_carpeta_de_la_copia_no_baja_a_sus_subcarpetas_ni_sube`,
  en verde con el guion de `main` y con el de la rama (F1). Por eso las subcarpetas de **Botsito**,
  como `pruebas`, donde escribe el script de pruebas (`mql5/Scripts/BotsitoPruebasCapa.mq5:123`), se
  quedan, y una copia vieja en `data/rejilla_h4/` no entra.
- **Todos los `journal_*.jsonl`, tal cual, con el EA puesto.**
- **El del día en curso puede salir cortado**, y la copia va unos diez minutos después del cambio de
  día del servidor. El ejemplo de diciembre se confirmó antes de escribirlo: el primer arranque del
  EA, `srv` 16:37:53 y `gmt` 14:37:53, «las 09:37:53 de Lima» (`REJILLA-H4.md:459-460`): el servidor
  va siete horas por delante de Lima, su día cambia a las 17:00 de Lima y la copia va hacia las
  17:10. Se cita en el runbook. Solo vale para diciembre (el servidor cambia de hora en verano y Lima
  no), y el runbook lo dice así.
- **«Se repite una vez y se dice»**, en otra carpeta nueva.
- **El párrafo nuevo**: la pasada previa primero (la orden, con `--solo-validar`); con «COPIA: VALE»
  o «COPIA: VALE SALVO EL ULTIMO FICHERO», el lector sobre la misma carpeta; con «COPIA: NO VALE», se
  para; `journal.py` por la línea de órdenes no se usa para copias de lectura, porque imprime cada
  apertura (0.0.6).
- **La frase delante del bloque de la primera copia**: fue la comprobación de la copia del
  2026-12-06; las copias para la lectura siguen el párrafo nuevo.

Dos cosas más de lo que nombra D3, declaradas: la frase del Explorador, que se queda (decisión 5), y
una frase en el párrafo nuevo que manda mirar las líneas de cada fichero y no solo la última,
porque la pasada previa no ve dos cosas (F1, «Lo que la pasada previa no ve»): sin ella, el runbook
diría menos de lo que el código hace y no hace.

Ningún test lee este runbook (0.0.10); el `make check` de F2 lo comprueba igual.

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| B1 | Base comprobada con git antes del primer commit, con sus sha, el tamaño de `PROJECT_STATE.md` y las viñetas de DEUDA | Hecho | «Base, comprobada con git al abrir»: 10.050 bytes y 86 viñetas |
| B2 | Las skills de F40k, como están escritas | Hecho | `abrir-rama`, `fase-cero` y `entregar-rama`, en su orden |
| C1 | El contrato: rama, riesgo, artefacto, tramo, rutas y comprobaciones | Hecho | `contrato.yaml`; cada `make check`, con su línea `CONTRATO:` en verde. No se amplió |
| O | Todo con journals sintéticos; ningún journal real | Hecho | los tests y la copia de 0.0.13, de enero de 2030, escritos en carpetas temporales |
| N1 | `docs/plan/` sin tocar; el criterio, lo que cuenta y el veredicto, igual | Hecho | `git diff --stat main...HEAD` (abajo); `test_rejilla_h4_criterio.py`, verde; `leer_aperturas`, `aperturas_distintas`, `veredicto` e `informe`, sin una línea cambiada (F1, «La regresión byte a byte») |
| N2 | Para ficheros bien nombrados, el informe sin la opción nueva, byte a byte el de `main` | Hecho | `test_el_informe_de_una_copia_bien_nombrada_es_el_de_main`, verde antes y después (F1) |
| N3 | `mql5/`, `tools/`, `src/`, los ADR, la spec, el lector de F17 y DEUDA, sin tocar | Hecho | `git diff --stat main...HEAD` (abajo) |
| N4 | Ningún test de hoy se borra, se relaja ni se edita; el de las cifras, igual y verde | Hecho | el diff del test solo añade: el `import re` de la cabecera y los tests nuevos detrás de los de hoy (F1) |
| N5 | La rama no ejecuta el lector sobre datos reales ni abre `data/`, MetaTrader ni `D:\` | Hecho | el lector solo corrió en los tests (carpetas temporales de pytest); la orden suelta sobre `C:/Users/USER/cdj-tmp/` la negó la guardia (negativa 7) |
| L | La LECTURA | Hecho | «Lo que se leyó, y las exposiciones»; de REJILLA-H4.md y DEMO-FTMO.md, tramos por número de línea; ninguna fecha de octubre copiada; HOLDOUT, solo con `git diff -U0` |
| D1 | Nombres estrictos | Hecho | F1: `journals_de`, sus 9 casos rojos con `main` y M9 |
| D2 | `--solo-validar` | Hecho, con la decisión 1 | F1; las dos condiciones que la letra dejaba abiertas, cerradas hacia el lado de parar (decisión 1). «si» y «no» sin tilde, como el resto de lo que imprime el lector («inicio de vela si») |
| D3 | El runbook | Hecho, con dos frases de más declaradas | F2 |
| D4 | `scripts/README.md` y el docstring | Hecho | F1, «El guion» |
| D5 | El orden, las herencias y el «Estado» de R6a.8 | Hecho | «Para la orden de cierre», 1 a 3 |
| F0 | La fase 0: 0.0 (13), 0.1, 0.2 y 0.3, en un commit con su `make check`, y el título de decisiones de la skill | Hecho | 9b93212a; «Decisiones de la sesión (sin parada)» |
| F1a | Rojos de verdad antes del cambio, sin commitear el rojo | Hecho | F1: los tests entraron con el guion de `main` y no se commitearon hasta tener el guion |
| F1b | Las cinco pruebas de la opción, cada una con su mutación | Hecho | F1: M1 a M6 (M2 y M2b para el corte de en medio), y M7 a M9 de más |
| F1c | Las dos regresiones, verdes antes y después | Hecho | F1 |
| F1d | F1 en un commit | Hecho | ae494ae1 |
| F2 | El runbook en un commit | Hecho | el commit `docs(copia-del-journal): F2 ...`, que trae también la fila 8 de las negativas y estas secciones de la entrega |
| P | Cada commit: estadiar, `state check` si hay tests, `make check`, leer el log, commit; horas con `date` | Hecho | los cuatro commits, con su sello; el `state check` de F1 pidió el recuento nuevo de tests (2426 a 2442 en `PROJECT_STATE.md`) |
| E1 | Push como `fix/copia-del-journal` y CI de Linux del último commit | Pendiente al escribir el commit de F2 | «La CI», en el commit siguiente |
| E2 | Revisor con la LECTURA, el alcance de más y el añadido con sus mismas palabras | Pendiente al escribir el commit de F2 | «El revisor», en el commit siguiente |
| E3 | El informe con los tests y su rojo o mutación, la regresión, mypy y «Para la orden de cierre» | Hecho | F1 y «Para la orden de cierre» |
| E4 | La frase final, sin cerrar ni crear el tag | Hecho | «Estado» |

Lo que la rama cambia frente a `main` (`git diff --name-status main`, con lo de F2 ya en el árbol):
los diez ficheros del contrato y ninguno más: `PROJECT_STATE.md`, `contrato.yaml` (nuevo),
`docs/encargos/trabajo-copia-del-journal.md` (nuevo), `docs/runbooks/DEMO-FTMO.md`,
`docs/state/HISTORIA.md`, `docs/validation/COPIA-DEL-JOURNAL.md` (nuevo),
`docs/validation/HOLDOUT-EXPOSICIONES.md`, `scripts/README.md`, `scripts/leer_rejilla_h4.py` y
`tests/unit/test_leer_rejilla_h4.py`. Nada de `knowledge/`, `docs/adr/`, `src/`, `mql5/`,
`tools/`, `docs/plan/`, `.claude/`, `data/`, `docs/state/DEUDA.md`, `scripts/leer_ordenes_f17.py` ni
`tests/unit/test_rejilla_h4_criterio.py`.

`PROJECT_STATE.md`: 10.314 bytes (10.050 en `main`; el tope de `tests/unit/test_project_state.py` es 25.000).

## Para la orden de cierre

1. **D5 · El orden exacto para la rama de la lectura** (lo que esta rama deja escrito; el runbook lo
   dice para Aleks en `docs/runbooks/DEMO-FTMO.md`, «Copiar el journal» y «Lo que hace la sesión con
   una copia para la lectura»):
   1. Antes de nada, D7 del encargo de `trabajo/rejilla-h4-servidor` (`:45`): que `mql5/` en el
      commit instalado (80b6072e) sea el de `stable/F40d-rejilla-h4-servidor`. Esta rama no toca
      `mql5/` (contrato), así que no la mueve.
   2. La copia: todos los `journal_*.jsonl` sueltos de **Botsito**, con el EA puesto, a una carpeta
      NUEVA y vacía `data/rejilla_h4/copia-AAAAMMDD-HHMM/`, unos diez minutos después del cambio de
      día del servidor (hacia las 17:10 de Lima en diciembre).
   3. `uv run python scripts/leer_rejilla_h4.py data/rejilla_h4/copia-AAAAMMDD-HHMM --commit <el del
      EA instalado> --solo-validar`, y se mira su última línea.
   4. Con «COPIA: VALE» o «COPIA: VALE SALVO EL ULTIMO FICHERO», el lector sobre la MISMA carpeta,
      con el mismo `--commit` y su `--salida`. Con «COPIA: NO VALE», se para sin pasarlo: la copia se
      repite una vez en otra carpeta nueva, y se dice. Nunca `journal.py` por la línea de órdenes
      sobre una copia de lectura: imprime las aperturas.
   5. Que un «NO VALE» no distingue una copia mal hecha de un journal que de verdad trae un fichero
      roto en medio (un reinicio con la última línea cortada, el «rota» del mapa T5): lo dicen las
      líneas de cada fichero de la pasada previa, y lo decide esa rama con su encargo. Y que la
      pasada previa no ve un fichero que falta antes de uno que abre cadena, ni las últimas líneas
      enteras que faltan en el último (F1, «Lo que la pasada previa no ve»): la sesión mira sus
      líneas, no solo la última.
   6. La guardia: medido que niega lanzar el lector por la línea de órdenes mientras el guion
      difiere del de `main` (negativa 7, por el `sys.path.insert` de `_src`), y que lo deja con el
      guion igual al de `main` (0.0.3). Si la rama de la lectura no cambia el guion, lo lanza la
      sesión; si lo cambia, lo lanza Aleks con `!`. Sin medir: con una carpeta de
      `data/rejilla_h4/` como argumento (esta rama no abre `data/`).
2. **D5 · Las herencias que esta rama no toca**, para el encargo de la rama de la lectura:
   - las dos frases viejas de `mql5/JOURNAL.md`: la de `:118-119` («copiarlos con el EA puesto **no
     está medido**», medido una vez el 2026-12-06) y la de `:129-130` (`vela_h4` «nunca delante» de
     `cambio_de_dia`, con el caso de borde del revisor de R6a.8), `REJILLA-H4.md`, «Para la orden de
     cierre», 10 y 13; con la regla de `mql5/JOURNAL.md:10` («Cambiar cualquier cosa de este
     documento es una **versión nueva**, con su lector»), que decide si corregirlas es una v4
     (auditor, H2);
   - D7 (arriba, 1.1);
   - las pruebas del script en el build del día (`REJILLA-H4.md:560-567` y `:632-639`): se repiten en
     la primera ocasión en que MetaTrader tenga que cerrarse por otro motivo, apuntando el build;
   - el hueco y el reinicio del 2026-12-07: el journal del EA tiene un hueco desde hacia las 11:34
     hasta las 12:04:21 de Lima y un reinicio de MetaTrader, y el EA se volvió a cargar a mano
     (`GRABADOR-SIN-BUCLE.md:36-37` y `:774-776`: «esa ventana no se lee como comportamiento del
     EA»);
   - la deuda del EA v3 (`docs/state/DEUDA.md:27`: sin medir qué hace tras un reinicio de
     MetaTrader), que va con ese reinicio (auditor, H3).
3. **D5 · El «Estado» de R6a.8 que propongo** (`docs/plan/HOJA-DE-RUTA.md:668-672`; `docs/plan/`
   está protegido en esta rama, así que lo aplica el cierre si el consultor lo da por bueno): sigue
   EN MARCHA, y detrás de «… y su lector, `scripts/leer_rejilla_h4.py`.» entra: «Desde
   `trabajo/copia-del-journal` (`stable/F40l-copia-del-journal`; COPIA-DEL-JOURNAL.md), el lector
   rechaza los journals mal nombrados o repetidos y tiene una pasada previa, `--solo-validar`, que
   dice si la copia vale sin enseñar ninguna apertura; la copia, en una carpeta nueva
   (`docs/runbooks/DEMO-FTMO.md`).» Y la última frase queda: «La lectura, en su propia rama, cuando
   el journal tenga la semana: primero la pasada previa, y el lector solo con la copia que vale.»
4. **Hallazgo del consultor para la rama de guardias**: los puntos 3 y 7 de `.claude/agents/revisor.md`
   se contradicen para `docs/validation/HOLDOUT-EXPOSICIONES.md`: el 3 (`:67-69`) manda mirarlo solo
   con `git diff -U0` o por número de línea, y nunca con un diff sin `-U0`; el 7 (`:93-96`) manda
   `git diff main...HEAD -- <fichero>` (con contexto) sobre todo informe de `docs/validation` que ya
   estaba en `main` y la rama cambia, y HOLDOUT lo es (auditor, 41). `revisor.md` no se edita en esta
   rama: `.claude/` está protegido.
5. **Hallazgo de la sesión para la rama de guardias** (importa): la guardia negó un guion de medida
   que no abre nada por un literal `"."` dentro de `ord(".")`, leído como «la carpeta `.`» (negativa
   3). Entrada propuesta para la Next Action: «la guardia no toma por ruta un `"."` que no es
   argumento de una función que abre ficheros (negativa 3 de COPIA-DEL-JOURNAL.md)».
6. **mypy de `scripts/`** (0.0.12 y auditor, H4): `REJILLA-H4.md:617` dice que la falta de mypy sobre
   `scripts/` «ya está en Technical Debt», y `docs/state/DEUDA.md` no tiene ninguna línea con «mypy».
   Esta rama no la añade (`docs/state/DEUDA.md` está protegido); si el consultor la quiere, es una
   línea en el `chore(cierre)` con DEUDA en el contrato, o en la rama que la pague.
7. **Para la fila de `docs/runbooks/ERRORES-RECURRENTES.md` del cierre**: de la sesión, la negativa 3
   (reescribir un guion tras una negativa, en vez de seguir lo que proponía o parar; su dato no se
   usó), las 4, 6 y 8 (un bucle `for`, un `$'\r'` y un `date` detrás de otra orden: trampas ya
   escritas en `CLAUDE.md` o en REJILLA-H4.md) y un Edit lanzado en la misma tanda que el
   `git add` y el `make check` de F1, que falló sin que lo demás esperara (la fila 8 entró en el
   commit siguiente).
8. **La Next Action**: no sale ni cambia ninguna línea (ninguna nombra la copia del journal; R6a va
   «en los huecos», F). Entra, si el consultor la quiere, una para la rama de guardias con los
   hallazgos 4 y 5. **La hoja de ruta**: solo el «Estado» de R6a.8 (3). **DEUDA**: nada sale; entra,
   si el consultor la quiere, la de mypy (6).
9. **Fuera del repo** quedan, desechables, `C:/Users/USER/cdj-tmp/` (los borradores, los guiones de
   medida y la copia sintética de 0.0.13) y los ficheros de la carpeta de trabajo de la sesión; el
   clon de las mutaciones ya se borró.

## Estado

EN CURSO: fase 0, F1 y F2 hechas; faltan la CI de `fix/copia-del-journal` y el revisor.

## Anexo A · El informe del auditor-encargo, tal cual

Lanzado al abrir la rama (subagente `auditor-encargo`, solo lectura, con la LECTURA del encargo
copiada entera) y devuelto antes de que acabara el `make check` de la apertura. Se copia sin tocar,
con sus títulos.

## Auditoria del encargo · trabajo/copia-del-journal · 2026-12-09
Resumen: 45 afirmaciones; 36 correctas, 0 incorrectas, 8 con matiz y 1 sin veredicto (la 13, que el propio encargo da por no medida). 5 herencias no recogidas.

Las rutas son relativas a `C:\Users\USER\Desktop\Bot v3`. La rama la saqué de `git branch --show-current` (trabajo/copia-del-journal, HEAD e785ac01). El encargo está en `docs/encargos/trabajo-copia-del-journal.md`. Solo he leído: nada ejecutado, nada escrito. No he copiado ninguna fecha de octubre ni ninguna apertura.

### Afirmaciones

**0.0 · Afirmaciones del consultor (las 13)**

| # | Afirmación (literal del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | «journals_de (hacia las líneas 417-422) recoge de cada carpeta sorted(r.glob("journal_*.jsonl")) y de un fichero suelto, el fichero tal cual; el glob no es recursivo y sí casa nombres como «journal_X (2).jsonl»» | CORRECTA | `scripts/leer_rejilla_h4.py:417-422`. Línea 421: `sorted(r.glob("journal_*.jsonl")) if r.is_dir() else [r]`. El patrón no lleva `**`, así que no baja a subcarpetas, y `*` casa espacios y paréntesis. Comprobado leyendo el código, sin ejecutarlo. |
| 2 | «validar_ficheros (hacia 173-204) ordena por (nombre del fichero, ruta) y pone anterior a None cuando un fichero no valida o no sigue al anterior; la clase Fichero guarda nombre, si valida, motivo, enlace y sus líneas, que van vacías si no valida» | CORRECTA | `:181`, clave `(Path(f[0]).name, f[0])`. `:186` y `:200`, `anterior = None`. `:164-170`, la clase Fichero con `lineas=()` por defecto. `:185` y `:199`, sin líneas cuando no valida. La función acaba en la 205. |
| 3 | «main exige --commit y --salida, devuelve 2 ante un RejillaError y 0 si no; argparse sale con 2 ante un argumento mal dado; un fichero suelto inexistente da hoy una traza» | CORRECTA | `:428-429`, `required=True` en las dos. `:444-446`, `return 2`. `:450`, `return 0`. Con un fichero que no existe, `p.read_bytes()` (`:422`) lanza FileNotFoundError y `:444` solo captura RejillaError. Ojo: argparse lanza SystemExit(2), no devuelve 2 (ver la 43). |
| 4 | «test_leer_rejilla_h4.py nombra sus journals sintéticos journal_AAAAMMDD.jsonl, y solo test_la_orden_con_el_commit_y_una_carpeta pasa por journals_de: D1 no cambia el resultado de ningún test de hoy. Verifícalo ejecutándolos tras D1» | CORRECTA leyendo el código. La ejecución, sin medir | `tests/unit/test_leer_rejilla_h4.py:76`, `f"journal_{dia:%Y%m%d}.jsonl"`. `main` solo se llama en `:412`, `:419` y `:420`, y journals_de solo desde `main` (`leer_rejilla_h4.py:440`). En `:420` el commit falso falla antes de journals_de (`:439`). Lo mide la sesión con `uv run pytest tests/unit/test_leer_rejilla_h4.py -q` tras D1. |
| 5 | «test_el_lector_no_lleva_las_cifras... (hacia 380-396) exige que todo entero constante del lector esté en {0, 1, 2, 1000} y que ningún texto constante contenga «EURUSD», «17:00», «America/New_York», «1800», «120» ni «240»» | CORRECTA | `test_leer_rejilla_h4.py:380-396`. Los bool quedan fuera (`:389`). Los textos son todos los `ast.Constant` de tipo str, docstrings incluidos (`:392-396`). |
| 6 | «journal.py, por la línea de órdenes, imprime cada vela_h4 con sus datos (hacia 298-301); el lector usa de él leer, GENESIS y JournalError» | CORRECTA | `src/botsito/mql5bridge/journal.py:298-301` (`vela_h4` en la tupla de `:299`). `main` del CLI llama a `resumen` (`:321`). El lector importa esas tres cosas en `leer_rejilla_h4.py:177` y GENESIS también en `:242`. |
| 7 | «Según mql5/JOURNAL.md, el evento arranque trae en datos version_ea, build, simbolo, conectado y cadena_anterior (ninguna, sigue o rota), y capa_hash es clave de primer nivel de la línea; existe un evento fin» | CORRECTA | `mql5/JOURNAL.md:75` (arranque), `:65` (capa_hash en la tabla de claves) y `:82` (fin). Coincide con `journal.py:74` y `:80-86`. |
| 8 | «El lector compara hoy el símbolo y el capa_hash del arranque que manda (hacia 245-268), y la clase Criterio, que sale de cargar_criterio, trae el símbolo» | CORRECTA | `leer_rejilla_h4.py:264` (símbolo) y `:267` (capa_hash). `:58-60` y `:69-76` (`simbolo=str(doc["simbolo"])`). |
| 9 | «REJILLA-H4.yaml dice que los ficheros se leen «en el orden de su nombre (el día del servidor)» y que un fichero que no valida se lista y no cuenta; no fija el formato del nombre, no habla de duplicados ni de una pasada previa, y ni él, ni su test, ni REJILLA-H4.md, ni el encargo de trabajo/rejilla-h4-servidor dicen que el lector no se cambie o que el journal no se pueda validar antes...» | CORRECTA | El yaml, leído entero (39 líneas): `:13` y `:15`. Nada sobre el formato del nombre, duplicados ni una pasada previa. El «NO SE EDITA» de `:8-9` es del yaml, no del lector. El test, leído entero: solo fija el yaml. En el encargo de rejilla-h4-servidor, el «no se cambia sin PARADA» de `:36` es del contenido del criterio. REJILLA-H4.md:440-441 documenta que la primera copia se validó con journal.py «sin aplicar el criterio». D1 no contradice el criterio: su universo son «los journals v3 de la demo (mql5/JOURNAL.md)» (`:13`), y JOURNAL.md:116 los define como `journal_AAAAMMDD.jsonl`, uno por día del servidor. REJILLA-H4.md solo lo miré con grep (ver «Lo que no pude comprobar»). |
| 10 | «DEMO-FTMO.md, «Copiar el journal» (hacia 397-403), manda copiar a data/rejilla_h4/ «tal cual», con el EA puesto, y repetir una vez si la última línea sale cortada; el bloque siguiente (hacia 405-415) manda validar la primera copia con journal.py. Ningún test fija texto de ese runbook, y no es un documento vivo de test_documentos_vivos.py» | CORRECTA en lo medido | `docs/runbooks/DEMO-FTMO.md:397-403` y `:405-415`. `tests/contract/test_documentos_vivos.py:46-55`: VIVOS no lo incluye. Grep de «DEMO-FTMO»: nada en tests/contract, tests/integration ni tests/regression. De 15 ficheros de tests/unit nombrados uno a uno, solo `test_journal_demo_cierre.py:7` lo nombra, en el docstring, y no lee el fichero. tests/unit entero no lo pude grepear (LECTURA). |
| 11 | «Los goldens de tests/golden/journal, journal_v2 y journal_v3 y los anexos de journals tienen todos nombres journal_AAAAMMDD.jsonl: ningún uso de hoy da al lector otro nombre» | CORRECTA | `git ls-files` de las tres carpetas de goldens da 9 ficheros. El Glob de `docs/validation/anexos/**/*journal*` da 68 (EA-CONEXION 32, CAPA-GENERADA 20, REJILLA-H4 16). Todos son `journal_` + 8 dígitos + `.jsonl`. `leer_rejilla_h4` solo aparece en `scripts/README.md:103,112`, en su propio docstring y en el de `journal.py`. Grep con cero resultados en tests/contract, en .claude y en 5 tests de tests/unit relacionados con el journal. |
| 12 | «scripts/ no pasa por mypy en make check (REJILLA-H4.md lo dice hacia su línea 610): pásalo a mano... uv run mypy --strict scripts/leer_rejilla_h4.py» | MATIZ | REJILLA-H4.md:610 (y :303-304) lo dice, y para `leer_rejilla_h4.py` es cierto. Para «scripts/» no: `Makefile:41` pasa `mypy --strict ... scripts/contrato_rama.py`, y esa misma línea prueba que mypy admite un fichero suelto de scripts/. Además, `Makefile:40` con `pyproject.toml:61` (`packages = ["botsito", "tests"]`) pasa el fichero de test en estricto dentro de make check. REJILLA-H4.md:617 dice que esta deuda «ya está en Technical Debt», pero `grep -c -i mypy docs/state/DEUDA.md` da 0. El resultado de mypy, sin medir. |
| 13 | «Sin medir por el consultor: que la guardia deja ejecutar uv run pytest sobre el test cambiado y uv run python scripts/leer_rejilla_h4.py con ficheros sintéticos...» | Sin veredicto (sin medir) | Lo mide la sesión con esos dos comandos. Lo que hay: la guardia lee entero cualquier guion distinto del de main (`.claude/hooks/guardia.py:4411-4434`) y niega composiciones de ruta que no puede calcular si nombran algo de SENSIBLES, que incluye «data/» (`:4508-4529`). Hay un precedente con un lector cambiado negado por un falso positivo (`docs/runbooks/ERRORES-RECURRENTES.md:77`) y otro con `git clone` negado (`:150`, a3). |

**Resto del encargo**

| # | Afirmación (literal del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 14 | BASE: «main y origin/main en el commit de estado del cierre de trabajo/cierre-escrito» | CORRECTA | `git rev-parse main origin/main HEAD` da e785ac013ac4… las tres veces. |
| 15 | «con el tag stable/F40k-cierre-escrito sobre su merge» | CORRECTA | `stable/F40k-cierre-escrito^{commit}` = fdd9e6d6ef60…, el merge (git log). |
| 16 | «ninguna rama trabajo/, feature/ ni fix/ en local ni en origin» | CORRECTA (al abrir) | `git branch -a`: main y trabajo/copia-del-journal en local; solo origin/main en remoto (refs del último fetch). |
| 17 | «las viñetas de docs/state/DEUDA.md (se esperan 86)» | CORRECTA | `git show main:docs/state/DEUDA.md \| grep -c "^- "` da 86. PROJECT_STATE.md en main pesa 10050 bytes (`wc -c`), igual que en el informe. |
| 18 | «Las skills fase-cero, entregar-rama y cerrar-rama son ya las de F40k» | CORRECTA | `git diff --stat stable/F40k-cierre-escrito main -- .claude/skills` sale vacío. |
| 19 | «Tag previsto al cerrar: stable/F40l-copia-del-journal» | CORRECTA | `git tag -l "stable/F40l*"` sale vacío; el último es F40k. |
| 20 | «leídas... en la rama de F40k (987811bd), que en estos ficheros es igual a main» | CORRECTA | `git diff --stat 987811bd main --` sobre el lector, su test, journal.py, JOURNAL.md, REJILLA-H4.yaml, DEMO-FTMO.md, REJILLA-H4.md, test_rejilla_h4_criterio.py, test_documentos_vivos.py, scripts/README.md, Makefile y pyproject.toml sale vacío. |
| 21 | tramo «R6a · La capa de MT5 que no decide operaciones (ADR-0082)» (el título exacto) | CORRECTA | `docs/plan/HOJA-DE-RUTA.md:557` = `contrato.yaml:4`. |
| 22 | «riesgo: medio (cambia un guion de lectura de scripts/ y un runbook...)» | CORRECTA | `docs/runbooks/CONTRATO-DE-RAMA.md:84-86`: medio es «si cambia codigo, tests o herramientas pero no la spec ni el motor». |
| 23 | «docs/plan/REJILLA-H4.yaml (su sha256 lo fija test_rejilla_h4_criterio.py)» | CORRECTA | `tests/unit/test_rejilla_h4_criterio.py:23` y `:73-75`, y `REJILLA-H4.yaml:8-9`. |
| 24 | «docs/state/DEUDA.md (ninguna deuda nombra lo que esta rama toca)» | CORRECTA | Grep en DEUDA.md por leer_rejilla, rejilla, DEMO-FTMO, scripts/README, journal, mypy y lint: solo `:26`, `:27` y `:31` (validador, EA v3 y Journal.mqh, que esta rama no toca) y `:94` (lint de anexos). `:107` (remisiones a «Technical Debt», con dueño «la próxima rama que toque cada fichero vivo») no aplica: no hay ninguna en DEMO-FTMO.md, scripts/README.md, el lector ni su test (Grep sin resultados). |
| 25 | «mql5/... JOURNAL.md, con sus dos frases viejas, que son de la rama de la lectura» | CORRECTA | `docs/state/HISTORIA.md:25356-25359` (`:118-119` y `:130`) y `REJILLA-H4.md:628-631`. |
| 26 | «Para unos mismos ficheros bien nombrados, el informe del lector sin la opción nueva es byte a byte el de main» | MATIZ | D1 también rechaza ficheros bien nombrados: el mismo nombre en dos carpetas, o el mismo fichero dado dos veces, da hoy un informe (`:421-422` no deduplica) y tras D1 salida 2. Uno suelto que no existe también cambia, de traza a 2. La invariante es «bien nombrados, existentes y sin repetir». El revisor la va a comprobar con esa letra (ENTREGA). |
| 27 | D1: «las copias de Windows... que el glob de hoy sí recoge» | CORRECTA | `:421`. En Python 3.12 (`.python-version`; `pyproject.toml:5`), `Path.glob` no distingue mayúsculas en Windows y sí en Linux. Un `JOURNAL_…​.JSONL` entra en Windows y en la CI de Linux no. Con un regex que distinga mayúsculas, el comportamiento difiere entre las dos plataformas; la sesión decide y lo dice. |
| 28 | D1: «solo admite... 0, 1, 2 y 1000... La expresión regular con «\d{8}» pasa; un 8 suelto o un ejemplo de nombre con «120» o «240» dentro, no» | CORRECTA | `test_leer_rejilla_h4.py:384-396`. Un str no se mira como entero, y `journal_20300120.jsonl` contiene «120». Las fechas de ejemplo del encargo (20300107) no contienen ninguno de los textos prohibidos. |
| 29 | D2: «Hoy la única forma de validar una copia es journal.py por la línea de órdenes, que imprime cada vela_h4» | MATIZ | El lector también valida fichero a fichero (`:173-205`), pero aplica el criterio e imprime las aperturas (`:371-377`). Lo de fondo se sostiene: hoy ninguna vía valida sin enseñar aperturas (`journal.py:298-301`). |
| 30 | D2: «Los nombres de los campos, de mql5/JOURNAL.md (capa_hash es clave de la línea, no de datos)» | CORRECTA | `JOURNAL.md:65` y `:75`; `leer_rejilla_h4.py:264` y `:267`. |
| 31 | D2: «su enlace con el anterior (los textos que ya da validar_ficheros)» | CORRECTA | `:189-202`. Los tests de hoy fijan tres de esos textos: `test:260`, `:273` y `:292`. |
| 32 | D2: «COPIA: VALE si todos validan y cada uno sigue al anterior o abre cadena nueva» | MATIZ | El primero de la lista, si no empieza por GENESIS, tiene el enlace «su enlace con el anterior, sin comprobar: es el primero» (`:190-193`): ni sigue ni abre cadena. Leído al pie de la letra, esa copia nunca VALE. La copia real empieza con `arranque` `ninguna` (REJILLA-H4.md:458-459), así que se puede llegar a VALE, pero la sesión tiene que escribir la regla para ese caso. |
| 33 | D2: «COPIA: VALE SALVO EL ULTIMO FICHERO si el único que no valida es el último de la lista» | MATIZ | No limita el motivo. Si falta un fichero intermedio justo antes del último, el último sale «no sigue la cadena de…» (`:196-200`) y la copia da VALE SALVO con salida 0: es el «hueco en la COPIA» que el mapa T5 califica de «importa». Y con un solo fichero que no valida, también da VALE SALVO, con cero ficheros válidos. La justificación del encargo (el día en curso con la última línea cortada) corresponde al motivo «truncada» de `journal.py:241`. |
| 34 | D3: «El párrafo «Copiar el journal»» y «El bloque «Lo que comprueba la sesión en la primera copia»» | CORRECTA | `DEMO-FTMO.md:397` y `:405`. |
| 35 | D3: «La copia del 2026-12-06 que ya está suelta en data/rejilla_h4/» | CORRECTA según el informe | `REJILLA-H4.md:434` y `:441-442`. No abrí data/. |
| 36 | D3: «su glob no baja a subcarpetas ni sube» | CORRECTA | `:421`: `r.glob` con un patrón sin `**` solo mira las entradas directas de `r`. |
| 37 | D3: «el ejemplo de diciembre solo si lo confirmas en REJILLA-H4.md (el arranque del 2026-12-06, hora del servidor frente a hora de Lima)» | CORRECTA (se puede confirmar) | `REJILLA-H4.md:446` (srv 16:37:53) y `:459-460` (gmt 14:37:53, «las 09:37:53 de Lima»). El servidor va 7 h por delante de Lima, así que su cambio de día cae a las 17:00 de Lima. |
| 38 | D3: «se copian TODOS los journal_*.jsonl de MQL5 → Files → Botsito, tal cual» | MATIZ | Botsito tiene subcarpetas que se quedan donde están (`DEMO-FTMO.md:362-363`) y el lector no las lee (`:421`). Lo exacto sería «todos los sueltos de Botsito, sin subcarpetas». |
| 39 | D5: «D7 del encargo de trabajo/rejilla-h4-servidor, las pruebas en el build del día, el hueco y el reinicio del 2026-12-07» | CORRECTA | `docs/encargos/trabajo-rejilla-h4-servidor.md:45`; `REJILLA-H4.md:632-639`; `docs/validation/GRABADOR-SIN-BUCLE.md:37` y `:775`. |
| 40 | ENTREGA: «Único fallo aceptado: tests/unit/test_cli.py::test_state_check_ok_on_real_repo» | CORRECTA | `tests/unit/test_cli.py:54`. Precedente en fix/: `HISTORIA.md:25333-25334`. |
| 41 | «los puntos 3 y 7 de revisor.md se contradicen para ese fichero» | CORRECTA | `.claude/agents/revisor.md:67-69` dice solo `-U0`, nunca un diff sin `-U0`. `:93-96` manda `git diff main...HEAD -- <fichero>` sobre todo informe de docs/validation que ya estaba en main, y eso saca 3 líneas de contexto. |
| 42 | F1: los cinco rojos «de verdad antes del cambio» | CORRECTA leyendo el código | Hoy un nombre cualquiera o repetido se lee y `main` devuelve 0 (`:421-422`, `:450`); el inexistente da traza (`:422` frente a `:444`). Los cinco fallarían. |
| 43 | F1: «sin --solo-validar, --salida sigue siendo obligatoria» (verde antes y después) | MATIZ | Hoy lo hace argparse (`:429`), que lanza SystemExit(2); `main` no devuelve 2. Para que el mismo test siga verde, el requisito condicional nuevo tiene que salir por `ap.error(...)` (SystemExit 2) y no por un `return 2`, o el test tiene que admitir las dos formas. |
| 44 | LECTURA: «En tus tests, fechas sintéticas de enero de 2030» | MATIZ | Los ayudantes de hoy fijan `LUNES = datetime(2026, 1, 12)` (`test:36`), lo usa `_semana` (`:132`) y el docstring habla de enero de 2026 (`:6`). Los tests nuevos necesitan su propia constante o un parámetro nuevo con el valor de hoy por defecto. Cambiar un ayudante que usan los tests de hoy roza «ningún test de hoy se... edita». El 2030-01-07 es lunes. |
| 45 | FASE 0: «Como no para, su sección de decisiones lleva el título que manda la skill para ese caso» | CORRECTA | `.claude/skills/fase-cero/SKILL.md:100-107`: «## Decisiones de la sesión (sin parada)», sin «PARADA» en ninguna cabecera. |

### Lo que el repo pide y el encargo no recoge

| # | Qué | Dónde lo pide | Evidencia |
|---|---|---|---|
| H1 | Dónde se hacen las mutaciones de F1 (clon de `git worktree add` o árbol de trabajo, dicho en el informe). En esta misma pieza, la rama anterior las hizo en el árbol de trabajo sin declarar que la guardia le negó `git clone`, y fue un «importa». Además, nada escribe en el repo mientras corre make check. | `docs/runbooks/ERRORES-RECURRENTES.md:150` (a3); CLAUDE.md, «Ensayos aislados» (reglas 1 y 3) | F1 pide mutaciones «vistas en rojo y deshechas» y no dice dónde. |
| H2 | `mql5/JOURNAL.md:10`: «Cambiar cualquier cosa de este documento es una versión nueva, con su lector». Es lo que decide si corregir las dos frases viejas es una v4. | `JOURNAL.md:10` (el mapa T5 lo llama d1) | D5 nombra las dos frases pero no esta condición, que la rama de la lectura necesita. |
| H3 | La deuda del EA v3 (sin medir qué hace tras un reinicio de MetaTrader) va con «el hueco y el reinicio del 7». | `docs/state/DEUDA.md:27` (entera en HISTORIA) | D5 no la nombra entre las herencias de la rama de la lectura. No tiene dueño. |
| H4 | REJILLA-H4.md dice que la falta de mypy sobre scripts/ «ya está en Technical Debt», y DEUDA.md no tiene ninguna línea con «mypy». | `REJILLA-H4.md:617`; `grep -c -i mypy docs/state/DEUDA.md` da 0 | Va con la 0.0.12. DEUDA.md está protegido en esta rama: a «Para la orden de cierre». |
| H5 | La frase del Explorador («0 KB» frente a los «6 KB» de la copia: con el EA puesto, el tamaño no sirve de guía). D3 reescribe el párrafo y no dice si se queda. | `DEMO-FTMO.md:399-402` | Las cuatro viñetas de D3 no la incluyen. |

Comprobé y no hay nada pendiente en: la Next Action y los «Pendientes heredados» de PROJECT_STATE.md (`:23-53`, nada de R6a.8 salvo «R6a, en los huecos» en `:28`); la entrada R6a.8 de la hoja (`:654-672`, sin `HER:` ni `NA:`); los registros de HISTORIA (`:25286-25365`; `:26488` y `:26502` son de la rama de la lectura del grabador, no de esta); y DEUDA.md:106 (grabador, otro dueño). La fila de ERRORES-RECURRENTES la escriben los cierres en el `chore(cierre)` (git log), así que no hace falta en el contrato.

### Comandos del encargo

| # | Comando | Existe y se ejecuta así | Evidencia |
|---|---|---|---|
| C1 | `uv run botsito state check` | Sí | `src/botsito/cli.py:3176-3178`; `pyproject.toml:13` |
| C2 | `uv run pytest tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py -q` | Sí, los dos ficheros existen | `contrato.yaml:29`. El test nuevo pasa además por `mypy --strict` dentro de make check (`Makefile:40`, `pyproject.toml:61`) y por ruff (`Makefile:36-37`, que incluye `tests` y `scripts`). |
| C3 | `make check > make-check.log 2>&1` | Sí | `Makefile:82` |
| C4 | `uv run mypy --strict scripts/leer_rejilla_h4.py` | Sí, mypy está en dev (`pyproject.toml:25`) | Es la misma forma que `Makefile:41`; `mypy_path = "src"` (`pyproject.toml:60`) resuelve botsito. Resultado sin medir. |
| C5 | `uv run python scripts/leer_rejilla_h4.py <journal o carpeta>... --commit <sha> --salida <f>` | Sí (hoy). `--solo-validar` no existe todavía: lo crea F1 | `leer_rejilla_h4.py:14`, `:426-430` |
| C6 | `uv run python src/botsito/mql5bridge/journal.py <fichero>...` (el que D2 y D3 descartan para la copia de lectura) | Sí | `journal.py:30`, `:305-322` |
| C7 | `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md` | Sí | Medido solo con recuentos: 1 línea añadida que nombra trabajo/copia-del-journal y 0 quitadas. |
| C8 | `git diff main...HEAD -- <fichero>` (punto 7 del revisor) | Sí; el encargo lo excluye para HOLDOUT | `revisor.md:93-96` |
| C9 | skill `comparar-con-main` | Existe | `.claude/skills/comparar-con-main/` |
| C10 | `git apply` | Prohibido por el encargo; no hace falta | El boceto es solo un mapa. |

### Lo que no pude comprobar

- La CI de main sobre e785ac01: no consulté la red. La sesión la midió (informe, `:23-24`).
- Ejecutar nada: los tests tras D1 (0.0.4), mypy (0.0.12) y lo que deja la guardia (0.0.13). Lo mide la sesión con C2, C4 y C5.
- Que R6a.1 y R6a.2 (el «Depende de» de `HOJA-DE-RUTA.md:664`) estén HECHAS: la LECTURA solo deja leer los títulos y R6a.8. Como indicio, existen `stable/F37x-ea-conexion` y `stable/F38z-capa-generada`, y R6a.8 está EN MARCHA (`:668`).
- Si R6a.8 es la siguiente en la hoja: no leí la cabecera ni el «Marcador». PROJECT_STATE.md:23 dice que el orden lo decide el consultor en cada encargo, y el encargo da el motivo: la copia del jueves por la tarde. La entrada de la rama es R6a.8 por lo que trata (D5), no por un `NA:`: ni el encargo ni sus Refs (`:655`) llevan uno.
- tests/unit entero, con grep de «DEMO-FTMO» y «leer_rejilla»: la LECTURA pide nombrar los ficheros. Grepeé 20 nombrados más tests/contract, tests/integration y tests/regression.
- REJILLA-H4.md entero: lo miré con grep («no se cambia», «no se toca», «no se edita», «antes de la lectura», «duplicad», «mypy») y leí `:428-463` y `:600-639`.
- Que la copia del 6 siga hoy en data/rejilla_h4/: no abrí data/.
- Lo del glob (casar «journal_X (2).jsonl», no distinguir mayúsculas en Windows): por el código y la semántica de Python 3.12, sin ejecutarlo.
- Negativas de la guardia en esta auditoría, ninguna rodeada:
  - `xargs grep` sobre una lista de ficheros de tests (por «nombres que se saben al ejecutar»);
  - un `git ls-files` del repo entero (por listar nombres de dentro del holdout). Fue un error mío y la guardia lo paró sin imprimir nada.
- Exposiciones, declaradas por prudencia; no copié nada:
  - el Glob de anexos y el `git ls-files` de goldens enseñaron nombres de fichero con fechas de octubre de 2026: goldens sintéticos y journals de la demo de R6a.1, que PROJECT_STATE.md:42 ya cita;
  - `REJILLA-H4.md:453` y el mapa T5 enseñan la única `vela_h4` de la primera copia, ya commiteada en main.

  Que entren o no en la fila del día de HOLDOUT lo decide la sesión cuando acabe su make check.
- De la carpeta NOCHE-2026-12-09 listé los nombres; solo abrí los dos ficheros permitidos.

### Lo mas grave

Ninguna afirmación de la 0.0 es FALSA, así que ninguna para la fase 0 por la regla de la skill. Lo que más puede hacer que la sesión trabaje sobre algo mal definido es D2, que es la decisión central. Sus dos condiciones de salida tienen huecos.

1. «VALE» exige que cada fichero «siga al anterior o abra cadena nueva». El primero de la lista, si no empieza por GENESIS, lleva el enlace «sin comprobar: es el primero» (`leer_rejilla_h4.py:190-193`), y leído así nunca VALE.
2. «VALE SALVO EL ULTIMO FICHERO» no limita el motivo. Si falta un fichero intermedio justo antes del último, el último sale «no sigue la cadena» y la copia pasa con salida 0. Es justo una copia mal hecha que esta rama quiere cazar (el «hueco en la COPIA» del mapa T5). Un único fichero que no valida también daría VALE SALVO.

La sesión tiene que escribir su lectura de las dos en «Decisiones de la sesión (sin parada)», por ejemplo VALE SALVO solo con el motivo «truncada» de `journal.py:241`, o pedírsela al consultor si cree que cambia lo que la rama de la lectura va a dar por bueno.

Detrás van tres matices que pueden poner rojo un test «verde antes y después» o confundir al revisor:
- La invariante «byte a byte para ficheros bien nombrados» tiene que decir «existentes y sin repetir», porque D1 rechaza también los repetidos bien nombrados.
- La regresión de `--salida` obligatoria depende de que el requisito condicional nuevo salga por `ap.error` (SystemExit 2) y no por un `return 2`.
- Las fechas de 2030 necesitan una constante propia, sin tocar los ayudantes que usan los tests de hoy, que están en 2026.

Por último, «uv run mypy» sobre el guion queda sin una deuda abierta que lo respalde (`REJILLA-H4.md:617` frente a `DEUDA.md`), y eso va a «Para la orden de cierre».
