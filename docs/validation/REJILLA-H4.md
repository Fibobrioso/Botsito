# REJILLA-H4 · la apertura de las velas H4 del servidor en el journal v3 (R6a.8)

> PLANTILLA: informe de la rama `trabajo/rejilla-h4-servidor`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0 y los datos verificados, el auditor, la línea base, cada fase con cómo se
> vio rojo cada test, el criterio, la compilación y las pruebas de la mañana, el .ex5 instalado, las
> primeras líneas del journal de la demo, las dos CI, el revisor, las desviaciones, lo que no se pudo
> medir o decidir y «Para la orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/rejilla-h4-servidor`, abierta el 2026-12-05 desde `main` en 4d759ccb (el commit de
estado sobre el merge 7102a7e6 del tag `stable/F40c-limpieza-tests-ci`). Encargo:
`docs/encargos/trabajo-rejilla-h4-servidor.md`. Tramo: R6a, «La capa de MT5 que no decide
operaciones (ADR-0082)», entrada R6a.8. Riesgo: medio. Tag previsto al cerrar: F40d (no se crea en
esta rama). Es una excepción al reparto de `docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks
del 2026-12-05.

## La base, comprobada con git al abrir (2026-12-05, 21:00 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `4d759ccb14a5…` dos veces | sí |
| `git rev-parse "stable/F40c-limpieza-tests-ci^{commit}" main^1` | `7102a7e650c0…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40c-limpieza-tests-ci` | `3c8e55a5…` (el objeto del tag anotado) | sí |
| `gh run view 47579353891 --json headSha,conclusion,status` | `4d759ccb…`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 23983 | sí |
| `Tests Currently Passing` | 2317 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

## Fase 0

### 0.0 · Las afirmaciones del consultor

| # | afirmación | veredicto | evidencia |
|---|---|---|---|
| 1 | La base | CIERTA | la tabla de arriba |
| 2 | En `mql5/` y `tools/mql5/` ningún fuente llama a `iTime` ni nombra `PERIOD_H4` | CIERTA | `grep -rn "iTime\|PERIOD_H4" mql5 tools/mql5 \| wc -l` da 0; tampoco hay ningún `Copy*` ni `PERIOD_` en `mql5/` (auditor) |
| 3 | `mql5/JOURNAL.md`: versión nueva con su lector; el validador rechaza claves de `datos` fuera de la tabla; la primera línea del fichero de un día nuevo es `cambio_de_dia` | CIERTA, con MATIZ en la tercera | `JOURNAL.md:9`, `:79-80`, `:107-108`. Matiz (auditor, 31): `JournalEscribir` abre el fichero por el día de `srv` (`Journal.mqh:238-253`), así que un día también lo pueden abrir `arranque`, `fin` o la tanda de `AlConectar` disparada desde `OnTick`; la frase solo vale con el EA corriendo seguido. D2 no lo empeora en `OnTimer` |
| 4 | `VERSIONES = (1, 2)` y la tabla de `datos`; el EA, `"1.10"` y `"1.1"`; `OnTimer` escribe `cambio_de_dia`, `sesiones` y `latido` y llama a `AlConectar` | CIERTA | `journal.py:45`, `:72-101` (una sola tabla para todas las versiones: hay que decir en cuál existe cada evento); `Botsito.mq5:16`, `:19`, `:79-91` |
| 5 | `compilar.py`: `compilar`, `herramienta` y `pruebas`; `pruebas` lanza `terminal64.exe` con un ini que lo cierra, compara con `--golden`, y su comprobación aparte exige `v` 2 | CIERTA | `compilar.py:426`, `:232-241` (`ShutdownTerminal=1`), `:358`, `:369`, `:275-276` |
| 6 | Los golden en `journal/` y `journal_v2/`, con `continua` (dos ficheros) y `rota` (uno); el v2 de `generar_golden_v2.py` | CIERTA | `ls tests/golden/journal_v2/*`; `docs/validation/anexos/CAPA-GENERADA/fase1/generar_golden_v2.py` |
| 7 | Los `datos` de `cambio_de_dia`, `latido` y `fin`, en `Reloj.mqh` | CIERTA | `Reloj.mqh:18`, `:43`, `:67` (y los de `arranque` y `reloj`, `:72`, `:23`) |
| 8 | El sha256 de `F17-HISTORIAL.yaml`, fijado por su test | CIERTA | `test_f17_historial_criterio.py:31`, `:72-74` |
| 9 | La rejilla H4 desde `anclaje_h4` la construye `agregacion.py` (`limites_entre`, `limites_del_dia`, `agregar`), que usan el arnés y las primitivas, y un guion puede importarla | MATIZ | Las tres existen (`agregacion.py:62`, `:76`, `:93`); el arnés usa `agregar` (`arnes.py:213`) y las primitivas `limites_entre`. import-linter solo mira el paquete `botsito`, así que `scripts/` puede importarla (precedente más cercano: `scripts/graficos_sesion.py`). Pero `agregar` necesita velas M1 y el journal no trae precios (y D6 deja fuera la M1 de F17): lo que se reutiliza son sus **límites**, `limites_entre` y `limites_del_dia`, los mismos que `agregar` usa por dentro, con `MINUTOS_H4` de `botsito.cases.ventanas` (el periodo H4 vive en código, no en el registro). El yaml lo dice así |
| 10 | El grabador rehace desde la hora siguiente a su último CSV entero; a más de 72 horas no rehace y empieza de cero; F17-ORDENES dice que no vuelve solo | CIERTA, con MATIZ | `GrabarTicksFTMO.mq5:18`, `:40`, `:282-292`; `F17-ORDENES.md:115-123`. Matices (auditor, 10): las 72 h se cuentan desde la hora siguiente al último CSV entero (su final), «de cero» es «como la primera vez» sin borrar nada, y la cabecera del `.mq5` dice que lo de no volver solo está por medir. El runbook lo dice «desde el final de su último CSV entero» |
| 11 | `JOURNAL.md` dice que copiar con el EA puesto no está medido | CIERTA | `JOURNAL.md:98-99` |
| 12 | `state check` comprueba el número de «Tests Currently Passing» | CIERTA | `cli.py:130-138`: cuenta las funciones `test_*` por AST (los casos parametrizados no suman) |
| 13 | La guardia niega lanzar `compilar.py` cambiado; no está medido `journal.py` cambiado sobre `data\` | CIERTA, con MATIZ | `CAPA-GENERADA.md:514-516`: la negativa fue porque el guion cambiado «nombra la carpeta /, que contiene material protegido»; no es «niega todo lo cambiado». Si `journal.py` cambiado pasa depende de lo que nombre: no está medido |

**Ninguna FALSA que cambie el encargo.** La única afirmación INCORRECTA del auditor (40) es de una
decisión, no de la 0.0, y va abajo.

### Los datos que pide el encargo

**Qué otros sitios dicen qué versión del journal o del EA hay** (búsqueda de «journal_v2», «formato
v2», «1.10» y «version_ea» en `tests/`, `src/botsito/`, `scripts/`, `docs/runbooks/`, `mql5/` y
`.github/`, del auditor y mía), y qué hace la rama con cada uno:

| sitio | qué dice | qué hace la rama |
|---|---|---|
| `journal.py` (docstring, `VERSIONES`, `NULAS`, la ayuda de argparse) | v1 y v2 | pasa a v1, v2 y v3 (F2) |
| `compilar.py:29`, `:31`, `:57`, `:258`, `:276`, `:390` | el golden v2 y «valida como v2» | los textos de la comprobación y la ayuda, a v3 (F2; ver «Desviaciones») |
| `Botsito.mq5:7`, `:16`, `:17`, `:19` | 1.10, 1.1, journal v2 | 1.20, 1.2, v3 (F2) |
| `BotsitoPruebasCapa.mq5` (cabecera, versión, golden, casos de rota) | v2 | v3 (F2) |
| `Journal.mqh:4`, `:13`, `:120`, `:155-158` | v2 | v3 (F2) |
| `mql5/JOURNAL.md` | v1 y v2 | v3 (F2) |
| `mql5/README.md:8`, `:14-15`; `mql5/Experts/README.md:6`; `mql5/Scripts/README.md:5` | «que es v2» | solo esas frases (F2), dichas en el commit |
| `tests/unit/test_journal_mql5.py:195-199` | `v` 3 como versión que el lector no conoce | pasa a 4 (F2) |
| `tests/unit/test_compilar_mql5.py:214-244` | «no v2» | «no v3» (F2) |
| `tests/golden/README.md` | `journal/` y `journal_v2/` | se añade `journal_v3/` (F2) |
| `docs/runbooks/DEMO-FTMO.md:297-330` | la sección de v2, «el EA es la versión 1.1» | solo la frase que deja la corrida para R6a.8 apunta a la sección nueva (D8: «No reescribas el resto»); «Desde R6a.2 … el EA es la versión 1.1» queda como dice, porque habla de R6a.2 |
| `PROJECT_STATE.md:78` (Technical Debt, «v1 y v2») y `HOJA-DE-RUTA.md:656` («Su journal en la demo es v2») | fuera del contrato | a «Para la orden de cierre» |
| `test_leer_demo_ftmo.py` («1.1»), `test_ingesta_rejilla.py` («1.10»), `DEMO-FTMO.md:137` («1.1») | otras cosas (MedirDemoFTMO, una ingesta) | nada |
| `scripts/`, `.github/` | nada | nada |

**«Cómo lo leerán F23 y F34»** (`JOURNAL.md:114-120`): F34 compara la demo con el backtest línea a
línea por `(día, ev, regla, condicion)`, y `vela_h4` solo existe en la demo. Pide una frase: el
evento es un hecho de la plataforma, no una decisión, y qué hacen con él F23 y F34 lo decide su
rama (F2).

**Un dato medido sobre el «reloj dudoso» (D4 b, D8).** En el journal de la corrida de cierre de
R6a.1 (`docs/validation/anexos/EA-CONEXION/demo-20261021-cierre/`, leído con `journal.py`), `desfase_s`
vale **exactamente 10800 en las 131 líneas**, aunque `srv` y `gmt` van al segundo (23:30:08…). Eso
sugiere, sin probarlo, que `TimeTradeServer()` y `TimeGMT()` salen del mismo reloj del ordenador: si
es así, una deriva del reloj de Windows **no** mueve `desfase_s`, el filtro de «reloj del ordenador
dudoso» no la detecta, y tampoco mueve el instante UTC de la apertura (que es `iTime` del servidor
menos un desfase que no deriva). No está medido (ADR-0082 D7), así que el runbook no dice que el
criterio detecte la deriva: dice lo que el criterio hace con `desfase_s` y manda sincronizar la hora
igual, como precaución (auditor, 50). Va a «Lo que no se pudo medir».

### El auditor (`auditor-encargo`)

60 afirmaciones: 47 correctas, 1 incorrecta y 12 con matiz; 10 cosas que el repo pide y el encargo
no recoge. Lo que cambia algo, y qué hice con ello:

| # del auditor | qué | qué hago |
|---|---|---|
| 40 (INCORRECTA) | D4 a «fichero a fichero» con D5 «reutiliza el validador»: validado solo, cada fichero de día que no abre su cadena falla («prev sin linea anterior», `journal.py:251-252`, fijado por `test_journal_mql5.py:215-216`), y «tras un `arranque`» necesita los ficheros anteriores. Al pie de la letra, una semana daría INSUFICIENTE siempre | **No lo tomo como PARADA de fase 0, y lo llevo a la PARADA DE LA MAÑANA como punto 0, antes de que exista ningún journal v3 de la demo.** La intención de D4 a es clara (un fichero roto no cuenta y los demás sí); lo que falta es el mecanismo. El yaml lo escribe en dos claves nuevas, `fichero_que_valida` y `arranque_que_manda`, y `journal.py` gana una opción, `sigue_de_fuera`, que solo deja que la primera línea siga una cadena que no se ve (todo lo demás se valida igual). Si el consultor lo quiere de otra forma, el yaml se cambia a la vista con su sha antes de poner el EA |
| 41 (MATIZ) | «la agregación de velas» no sirve sin velas | el yaml nombra sus límites (`limites_entre`, `limites_del_dia`) con `MINUTOS_H4` |
| 35 (MATIZ) | «lo que el golden lleve en `version_ea` sigue la forma del v2» admite dos lecturas: conservar `"1.0"` o la forma «X.Y» | conservo `"1.0"`, el valor del golden v2: es un valor de prueba, no la versión del EA (como en el v2, que llevaba `"1.0"` con el EA en 1.1) |
| 36 (MATIZ) y herencia 6 | «nada más de ese fichero» en `compilar.py` deja falsos cinco textos que describen la comprobación | cambian los textos de la comprobación y de la ayuda (sus mensajes salen de una constante) y nada más; declarado en «Desviaciones» |
| 37 (MATIZ) | «los lectores y los golden de v1 y v2 siguen como están, con sus tests»: `test_journal_mql5.py:195-199` usa `v` 3 como versión desconocida | pasa a 4; los dos tests están en el contrato |
| herencia 2 | `test_exportar_ticks_ftmo.py`, `test_grabar_ticks_ftmo.py` y `test_medir_ordenes_ftmo.py`, fuera del contrato, importan helpers de `test_capa_mt5.py` | el test nuevo de «no pide historia» es una función aparte; los helpers no cambian |
| herencia 7 | falta el caso «una última línea v2 da `rota` en v3» en el script | entra en el script de pruebas (F2) |
| herencia 8 | ningún test estático fija «solo `iTime` con índice 0, sin `Copy*`» | entra en `test_capa_mt5.py`, con las 32 funciones del grupo «Timeseries and Indicators Access» de la documentación de MQL5 (leída el 2026-12-05) |
| herencia 10 | las `comprobaciones` del contrato no traían `test_journal_demo_cierre.py` | añadido en el commit de apertura |
| herencias 3 y 4 | el «Qué es» de R6a.8 en la hoja dice que las aperturas «se pueden derivar de la M1 de F17» (D6 lo deja fuera sin ADR) y «el del repo en el tag vigente» (D7 se aparta) | a «Para la orden de cierre» |
| herencia 5 | `DEMO-FTMO.md:299` dice «el EA es la versión 1.1» | se queda (D8, «No reescribas el resto»): habla de R6a.2; la sección nueva dice 1.2 |
| 56 (MATIZ) | «una línea `vela_h4` detrás de `sesiones`» solo si `iTime` no da 0 en esa llamada | se dice en la PARADA DE LA MAÑANA y en el runbook: si da 0, la primera `vela_h4` llega con un `OnTimer`, detrás de un `latido` |
| 50 (MATIZ) | nada mide que una deriva del reloj del PC mueva `desfase_s` | el dato de arriba |
| herencia 1 | las roturas y los «visto en rojo», en clon desechable; el generador, con su raíz por argumento | el generador recibe origen y salida por argumento; los rojos, dentro de `tests/` o por construcción |
| herencia 9 | los guiones de los anexos no pasan por lint y `scripts/` no pasa por mypy | el generador y el lector se pasan a mano por ruff (dicho en F2 y F3) |

El informe entero del auditor está en `docs/validation/anexos/REJILLA-H4/fase0/auditor.md`.

### Exposiciones

Ninguna fuera de los `make check`: la fila del día (2026-12-05) declara lo que calienta cada uno, y
el journal de R6a.1 que leí para el dato del desfase no es material del trader (es de la demo, ya
congelado en los anexos, y lo lee `test_journal_demo_cierre.py` en cada `make check`).

### La línea base

El `make check` de la apertura (commit `23e0f282`): **3932 passed, 6 xfailed** (los seis `test_f1_*`
de `test_guardia_falsos_positivos.py`, aplazados desde `trabajo/guardia-falsos-positivos`), en
1447 s; pico de memoria 573 MiB; `SELLO` sobre el árbol `fe0d8434`. El primer intento salió en rojo
por un fallo mío: `Current Feature` citaba `docs/plan/REJILLA-H4.yaml`, que aún no existe, y
`test_project_state_rutas.py` lo cazó; se quitó la ruta y se repitió.

### Las fechas sintéticas de la rama, contra la asignación

El golden v3 hereda las fechas sintéticas del v2 (del 26 al 28 de octubre de 2026, un mes con días
reservados) y los tests del lector usan una semana inventada de enero de 2026. Contado con
`casos_reservados(repo)`, que es leer la asignación y no abrir (CLAUDE.md), sin imprimir ninguna
clave: de los 34 casos reservados (los 34 llevan su fecha `AAAA-MM-DD` en el id), **0** caen en
alguna de esas nueve fechas. Declarado en `HOLDOUT-EXPOSICIONES.md`, fila del día.

## F1 · El criterio, antes que nada

`docs/plan/REJILLA-H4.yaml`, en su propio commit, el primero tras la fase 0, cuando no existe ningún
journal v3 de la demo (el EA v3 ni siquiera está compilado). sha256
`6a8d1115d9a023fafdbb4de7deb1b9659cb9df994ad3c1f4cffae85c2c6e600a`, fijado por
`tests/unit/test_rejilla_h4_criterio.py` (seis tests, con el modelo de
`test_f17_historial_criterio.py`): el sha256, el LF, las cifras y las frases de D4, que la rejilla
que nombra es la de `anclaje_h4` del registro y la construyen los límites de la agregación, que el
veredicto tiene sus tres resultados excluyentes, y una cifra cambiada a propósito (los días mínimos a
4), que cambia el sha y la rechaza.

**Cómo se vio rojo:** con el test en `tests/` y sin el yaml, los seis fallan (`FileNotFoundError`);
con el yaml, pasan. El de la cifra cambiada es la rotura construida dentro del propio test.

**El criterio, tal como quedó.** Es D4 del encargo, copiado, con tres precisiones que son de la
sesión y van como punto 0 a la PARADA DE LA MAÑANA:

1. `fichero_que_valida` (auditor, 40): un fichero valida si `journal.py` lo valida entero por sí
   solo, admitiendo que su primera línea siga una cadena empezada en un fichero anterior; y, si el
   anterior de la lista validó y este no abre una cadena nueva, si además valida unido a él. Así un
   fichero roto no arrastra a los demás, y el enlace entre días se comprueba siempre que se puede.
2. `arranque_que_manda`: el último `arranque` de la misma cadena en lo que se lee; si entre los dos
   hay un fichero que no valida, o no hay ninguno, la línea no cuenta («sin arranque conocido»).
3. La rejilla, por los límites de la agregación (`limites_entre`, `limites_del_dia`, `MINUTOS_H4`)
   y no por `agregar`, que necesita velas (auditor, 41); y el inicio de un día de mercado, su primer
   límite con el día entero.

Además dos lecturas que el yaml deja escritas para que no haya dos: una apertura es el par
(`apertura`, instante UTC), y el veredicto se decide en el orden NO CASA, CASA, INSUFICIENTE.

## Estado

EN CURSO.
