# GRABADOR-SIN-BUCLE · El grabador de ticks no escribe sin límite ni se queda sin avanzar

> PLANTILLA: informe de la rama `trabajo/grabador-sin-bucle`. Estado: EN CURSO (el estado, también
> al final). El incidente, la base, la 0.0, la 0.1, el inventario, lo hecho por fase, la tabla de
> reglas del contrato con su mutación, la comparación con `main`, las desviaciones, «Lo que no se
> pudo medir o decidir», la CI, el revisor, «Para Aleks» y «Para la orden de cierre» se escriben
> aquí según avanza la rama.

Rama `trabajo/grabador-sin-bucle`, abierta el 2026-12-07 desde `main` en 83ac57f5 (el commit de
estado sobre el merge 9180f393 del tag `stable/F40g-kappa-una-particion`). Encargo:
`docs/encargos/trabajo-grabador-sin-bucle.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio.
Tag previsto al cerrar: `stable/F40h-grabador-sin-bucle` (no se crea en esta rama). La rama no
compila, no instala ni toca MetaTrader, y no lee ningún dato grabado. La 1.1 la compiló e instaló Aleks
el 2026-12-08 («La instalación de la 1.1»).

## Base, comprobada con git al abrir (2026-12-07, 18:13 de la máquina)

- `git rev-parse --short main` = `83ac57f5`; `git rev-parse main origin/main` da dos veces
  `83ac57f5a9b5c81bba96f0b0bffc3ac6efd1dcac`.
- `git rev-parse "stable/F40g-kappa-una-particion^{commit}"` = `git rev-parse main^1` =
  `9180f3937a2b686b404975ada33ca28c5c22722e`; en origin, `refs/tags/stable/F40g-kappa-una-particion^{}`
  apunta al mismo commit.
- CI de `main` sobre su HEAD: check-run `python` en `completed` / `success`; la ejecución
  47933730029 tiene `headSha` 83ac57f5a9b5c81bba96f0b0bffc3ac6efd1dcac, `completed` / `success`.
- `git branch --list` solo daba `main`; `git ls-remote --heads origin "fix/*"`, vacío.
- `PROJECT_STATE.md` pesaba 24.302 bytes en `main`.

## El incidente (RELATADO por el consultor a partir de las capturas y salidas de Aleks; no medido por la sesión)

Copiado del encargo tal cual:

- El grabador 1.0 se relanzó el 2026-12-06 a las 09:36 de Lima, con el mercado cerrado. Grabó con normalidad desde la apertura hasta la hora 10 del servidor del día 7 (cerrada a las 04:00 de Lima).
- El .csv de la hora 11 del servidor se cerró a las 08:49 de Lima, no a las 05:00, con 110 KB; a esa hora el registro del terminal muestra una reconexión. Lo más probable es que el equipo se suspendiera hacia las 04:49 y despertara a las 08:49 (sin confirmar).
- De las 08:49 a las 09:53 el control F17G_control_20261204_235459.csv creció hasta 68,8 GB con líneas "tick_tarde" de ticks de las 11:49 del servidor, y se detuvo con el disco C: lleno. Otro control, F17G_control_20261204_161358.csv, pesaba 17,8 GB, con última escritura el 2026-12-04 a las 20:02 de Lima, horas después del cierre del mercado: pasó sin verse y su causa no está demostrada.
- El make check de trabajo/kappa-una-particion falló 44 tests por «No space left on device» hacia las 10:00.
- MetaTrader estuvo abierto hasta hacia las 11:34 y se encontró cerrado. Por orden del consultor, Aleks movió a D:\f17-incidente-2026-12-07\ los dos controles y F17G_2026-12-07_11.csv (para que la hora 11 se rehiciera), abrió MetaTrader a las 12:03:25, cargó el EA Botsito en EURUSD,H1 a las 12:04:21 (a mano; no volvió solo) y el grabador en EURUSD,M1 a las 12:04:35. El grabador rehízo del servidor las horas 11 a 18 (la 11 pasó de 110 a 210 KB) y siguió; las horas 19 a 21 cerraron a su hora. Control nuevo: F17G_control_20261207_190434.csv.
- El journal del EA tiene un hueco entre hacia las 11:34 y las 12:04:21 del 2026-12-07 y un reinicio de MetaTrader.
- De los dos controles grandes quedan en D:\f17-incidente-2026-12-07\ sus primeras 2.000 líneas (.inicio.csv), sus últimas 2.000 (.final.csv) y un resumen (.resumen.txt); los originales se borraron.
- La suspensión del equipo quedó en «Nunca» el 2026-12-07.

Lo que la sesión sí midió de ese relato está en la 0.1 (la evidencia de `D:`), con dos matices: el lote
del bucle empieza a las 11:29:35 del servidor, no a las 11:49, y los «GB» son GiB.

## FASE 0

La fase 0 no para salvo en los casos del encargo (una afirmación FALSA que cambie una decisión; D1 a
D5 que no arreglen el mecanismo o rompan el contrato de solo lectura; o una ruta protegida). No se dio
ninguno: la rama sigue a F1 sin PARADA. Lo que la sesión decide por su cuenta, por ser lo menor, va
en «Decisiones menores de la sesión», y al terminar en «Desviaciones», con su porqué.

### 0.0 · Las afirmaciones del consultor

Contrastadas por la sesión y por el subagente `auditor-encargo` (lanzado hacia las 18:17 y de
vuelta hacia las 18:28, por su duración de 11 minutos; lo que leyó, en la fila del día de HOLDOUT). Líneas de `tools/mql5/GrabarTicksFTMO.mq5`
de `main` salvo que se diga otra cosa.

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Es la 1.0; cierre por reloj hacia 322-323; tick tarde hacia 146-151; el cursor solo avanza hacia 161-167, tras escribir | CIERTA | `:29` `#property version   "1.00"` y `:32` `VERSION_SCRIPT "1.0"`; `:322-323` `if(g_part != INVALID_HANDLE && TimeCurrent() >= g_hora + HORA_S + 60) CerrarHora();`; `:146-151` el `Control("tick_tarde", …); return;`; `:159` escribe y `:161-167` mueve `g_ultimo`/`g_repetidos`. Además `:157-158` vuelve sin avanzar si `g_part == INVALID_HANDLE` |
| 2 | `AbrirHora` asigna g_hora antes del FileOpen (134-138) y sus dos llamadores ignoran lo que devuelve (155, 196) | CIERTA | `:134` `g_hora = hora;`, `:136` FileOpen, `:137-138` `return false`; las dos únicas llamadas, `:155` y `:196`, son `AbrirHora(hora);` sueltas |
| 3 | `Control` hace FileWriteString y FileFlush en cada llamada (60-64) y los cuatro FileWriteString descartan lo que devuelven | CIERTA | `:62-63`; hay exactamente cuatro (`:62`, `:139`, `:159`, `:259`) y ninguno mira lo que devuelve |
| 4 | `RehacerHora` comparte g_hora, g_part y g_en_hora con el bucle por `AbrirHora`, `Escribir` y `CerrarHora`, y con n <= 0 vuelve sin tocar el .csv | MATIZ | Cierto (`:194-199`), y además, por `Escribir`, mueve `g_ultimo` y `g_repetidos` (`:161-167`), que `OnStart` reinicia en `:297-298`. Con n <= 0 no toca el .csv pero sí escribe tres líneas de control (`:191-193`) |
| 5 | El nombre del control sale de TimeCurrent() (250-252), y `ahora` también (275) | CIERTA | `:250-252` y `:275`. Medido además en `D:` (0.1): el control del relanzado del domingo 2026-12-06 lleva `time_current_s` del viernes a las 23:54:59 del servidor y `time_trade_server_s` del domingo a las 16:36:26: su nombre, `…_20261204_235459`, es el del último tick del viernes |
| 6 | Relanzado con el mercado cerrado, escribe la última hora del viernes en .part y no produce ticks tarde por sí solo | MATIZ | Por el código, sí: `g_hora = 0` (`:299`), el primer tick abre la hora `ahora` y el cierre por reloj (`:322`) no salta mientras TimeCurrent no pase de `g_hora + 3660`. Y en `D:` (0.1) el relanzado del domingo no rehízo ninguna hora (no hay líneas `rehecha_`), escribió la hora 23 del viernes en vivo y la cerró «grabada» con 1.890 ticks sin un solo `tick_tarde` en medio. El matiz: el propio fuente dice (`:320-321`) que TimeCurrent puede ser de otro símbolo; si avanza con el mercado cerrado, la hora se cierra por reloj y un tick suyo que llegue después entra en el camino 1 |
| 7 | El test exige que varios literales aparezcan exactamente una vez (el FileMove de `CerrarHora`, el FileOpen de `AbrirHora`, `while(!IsStopped())`, `g_ultimo = (long)ahora * 1000;`) y `cuerpo_de` cuenta llaves también dentro de cadenas | MATIZ | El «una vez» no lo exige `problemas` sino `assert src.count(viejo) == 1` (`tests/contract/test_grabar_ticks_ftmo.py:196`) para cada `viejo` de las mutaciones: son **16 literales**, no 4 (la lista, abajo), y el del `while` es un bloque de tres líneas con su sangrado. Lo de `cuerpo_de`, CIERTO: `tests/contract/test_exportar_ticks_ftmo.py:43-57` quita comentarios y cuenta cada `{` y `}` sin saltar cadenas |
| 8 | `controles_del_grabador` (hacia 486-509) suma una unidad por `tick_tarde` sin mirar `valor`; mira la nota de las `rehecha_*_ticks` con `startswith("HUECO")` y `== "mercado_cerrado"`; e ignora las claves que no conoce | CIERTA | `scripts/leer_ordenes_f17.py:486-502` (`:505-510` es `linea_controles`): `:494` `startswith("rehecha_") and endswith("_ticks")`, `:496` y `:498` las dos notas, `:500-501` `elif clave in ("hueco_largo", "tick_tarde"): cuenta[clave] += 1`; no hay `else`. `ticks_tarde_…` y `reverificada_…` no casan con nada hoy: saldrían a 0 en silencio (por eso D8) |
| 9 | `compilar.py herramienta --instalar` no cierra el terminal (solo `pruebas` lo hace) y compila el índice de la rama sacada | MATIZ | Cierto, con tres matices del auditor: `compilar.py` vive en `src/botsito/mql5bridge/compilar.py` (no en `tools/mql5/`); `herramienta` (`:336-353`) no lanza ni cierra ningún terminal (solo `pruebas`, con `ShutdownTerminal=1`, `:243` y `:366`) y compila lo ESTADIADO del índice (`:134-147`), no HEAD; con `--salida` escribe `<salida>/GrabarTicksFTMO.log` con la cabecera `# fuente: … (copia del indice de git; sha256 <sha>)` (`:212`), pero **no da el sha256 del `.ex5`** (la carpeta temporal se borra, `:341`) e **instala aunque haya avisos y sale con 1** (`:350-352`) |
| 10 | `docs/plan/F17-ORDENES.yaml` no fija la versión del grabador ni las claves de su control; `schema_f17_grabador` fija `script.version` y tres relojes del control | MATIZ | El yaml solo nombra el grabador en `:65` (`spread_del_grabador`): CIERTO. El esquema vive en `data/manifests/README.md:113-141` y en `scripts/leer_ordenes_f17.py:535-587`: `control` pide **cuatro** campos, los tres relojes y `cuadra`; `script.version` solo lo pide el README (`:138`), el código mira que exista `script` pero no su contenido. Esta rama no toca nada de eso |
| 11 | Una línea de tick tarde pesa unos 70 bytes: 68,8 GB en 64 minutos son unos 983 millones de líneas, coherente con lotes de 2.000 sin dormir | MATIZ | La línea pesa **70 bytes exactos** (`"tick_tarde",` 13 + el time_msc entre comillas y coma 16 + la nota entre comillas 39 + CRLF 2). Pero el resumen de `D:` da 73.836.855.287 bytes: los 68,8 «GB» son GiB, y son **1.054,8 millones de líneas**, no 983; unas 274.700 por segundo en 3.840 s. Durmiendo 1 s por lote el máximo serían 2.000 × 3.840 × 70 B = 0,54 GB: el crecimiento solo se explica sin dormir, como dice el consultor |

**El mecanismo**, contrastado:

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| M1 | Cierre por reloj; los ticks de esa hora que llegan después se anotan uno a uno sin avanzar el cursor; el mismo lote vuelve, y con LOTE_TICKS no se duerme; solo escapa con un tick de una hora posterior | CIERTA | En el código: `:120-123` (g_part a INVALID_HANDLE, g_hora igual), `:146-150`, `:304-306` (desde el mismo `g_ultimo`), `:324-325`, `:152-156`. Y en `D:` (0.1): el control del domingo repite el mismo lote de 2.000 ticks de la hora 11 |
| M2 | El mismo estado si `AbrirHora` falla (g_hora antes del FileOpen, nadie mira); con disco lleno, un .part bloqueado o dos instancias; sobrevive al cambio de hora | MATIZ | Cierto el estado (`:134-138`, `:155`, `:157-158`, `:146`). Pero solo sobrevive al cambio de hora si `AbrirHora` vuelve a fallar con la hora nueva (`:152-155` la reintenta); y con el disco lleno tampoco crece el control: gira sin escribir. En `D:` (0.1), el control del viernes enseña este camino en la hora 20 |
| M3 | El nombre del control de TimeCurrent(): dos relanzados en el mismo fin de semana llevan el mismo nombre y el segundo trunca al primero | MATIZ | El nombre repetido, MEDIDO en `D:` (fila 5). Que `FileOpen` con `FILE_WRITE` trunque un fichero que ya existe no lo dice la documentación de MQL5 (consultada, abajo); el propio fuente lo da por hecho (`:148`, «lo truncaria») |

**Los 16 literales que el test exige exactamente una vez** (`test_grabar_ticks_ftmo.py:196`; medidos por
el auditor: hoy 1 vez cada uno), con su línea en el fuente de `main`: `bool Comprobaciones(` (`:99`);
`!= ACCOUNT_TRADE_MODE_DEMO)` (`:101`); `   string motivo = "";\n   if(!Comprobaciones(motivo))`
(`:242-243`); `#define SIMBOLO        "EURUSD"` (`:33`); `#define PREFIJO        "F17G_"` (`:34`);
`   g_part = FileOpen(NombreDeLaHora(hora) + ".part",` (`:136`);
`FileMove(base + ".part", 0, base + ".csv", FILE_REWRITE)` (`:125`);
`   while(!IsStopped())\n     {\n      MqlTick ticks[];` (`:300-302`);
`      desde = ahora; // la primera vez` (`:279`); `   g_ultimo = (long)ahora * 1000;\n` (`:297`);
`#define MAX_HORAS_REHACER 72` (`:40`); `   else if(desde < ahora - MAX_HORAS_REHACER * HORA_S)`
(`:282`); el `desde = ahora;` con su `Control("inicio", "primera_vez", … (tras un hueco largo)")`
(`:288-289`); la línea `Control("login", …)` (`:264`); `   bool fin_de_semana = (s.day_of_week == 0 || s.day_of_week == 6);`
(`:189`); y `int n = CopyTicks(SIMBOLO, ticks, COPY_TICKS_ALL, (ulong)desde_msc, LOTE_TICKS);` (`:306`).
La 1.1 los conserva todos en su sitio: ninguna regla de hoy se reancla.

**La documentación oficial de MQL5** (once páginas de `mql5.com/en/docs`, leídas el 2026-12-07 por un
subagente de lectura web; citas literales cortas):

| Función | Lo que dice | Página |
|---|---|---|
| `FileMove` | devuelve bool; «If the file already exists and the FILE_REWRITE flag isn't specified, the file will not be rewritten, and the function will return false», y «If the new file already exists, the copy will be made depending on the availability of the FILE_REWRITE flag». Que con FILE_REWRITE pisa el destino se lee por contraposición, no en una frase propia | `/files/filemove` |
| `FileWriteString` | «If successful the function returns the number of bytes written»; con FILE_ANSI, «the number of bytes written will coincide with the number of string characters written». No dice qué devuelve con error | `/files/filewritestring` |
| `FileFlush` | `void`, «No value returned» | `/files/fileflush` |
| `FileClose` | `void`, «No value returned» | `/files/fileclose` |
| `FileDelete` | bool, «In case of failure the function returns false» | `/files/filedelete` |
| `TERMINAL_DISK_SPACE` | «Free disk space for the MQL5\Files folder of the terminal (agent), MB», int | `/constants/environment_state/terminalstatus` |
| `TimeTradeServer` | «Returns the calculated current time of the trade server», calculado en el terminal y dependiente del reloj del ordenador, a diferencia de TimeCurrent; no dice nada del fin de semana | `/dateandtime/timetradeserver` |
| `TimeCurrent` | «the last known server time, time of the last quote receipt for one of the symbols selected in the "Market Watch" window» | `/dateandtime/timecurrent` |
| `FileOpen` | nombra FILE_SHARE_READ y FILE_SHARE_WRITE, pero no dice si falla sin ellos con el fichero abierto por otro programa, ni si FILE_WRITE trunca | `/files/fileopen` |
| `CopyTicks` | -1 con error; la primera llamada arranca la sincronización y «will return available ticks by timeout and will continue synchronization» | `/series/copyticks` |
| `CopyTicksRange` | los dos bordes dentro (`>= from_msc`, `<= to_msc`); -1 con error | `/series/copyticksrange` |

### 0.1 · El control del 2026-12-04, con la evidencia de `D:`

La guardia dejó leer la carpeta. La sesión leyó los dos `.resumen.txt` enteros (una línea cada uno);
de cada `.inicio.csv` y `.final.csv`, las líneas que no son `tick_tarde` quitando la del `login`
(`grep -v`), y de las `tick_tarde`, por recuento, cuántas hay, cuántos `time_msc` distintos, el menor,
el mayor, el primero y el último, y en qué línea vuelve a salir el primero; y de `F17G_2026-12-07_11.csv`,
su tamaño (112.776 bytes, escrito a las 08:49), no su contenido. El login no se imprimió. Las horas son
del servidor (UTC+2; Lima es el servidor menos 7 h), convertidas con `datetime.fromtimestamp` en UTC.

**`F17G_control_20261204_161358` (el del viernes)**: 19.153.794.733 bytes, última escritura 04/12 a las
20:02. Arranque «primera_vez» a las 16:13:58 del servidor con el build 6230; las horas 16 a 19,
«grabada» (13.540, 10.820, 7.510 y 3.834 ticks). Justo después de la de la 19, **1.977 líneas
`tick_tarde`, de 1.976 `time_msc` distintos, de las 19:51:03 a las 20:49:26**: ticks de la hora 19 y
también de la **hora 20, sin ninguna línea de la hora 20**. Las últimas 2.000 líneas: **1.999
`tick_tarde` distintos, todos de la hora 21 (21:00:05 a 21:40:13)**, y `terminado` (una parada
normal, por IsStopped).

- **El principio muestra el camino 2.** En la 1.0, un tick de la hora 20 solo se anota como tarde si
  `g_hora` es 20 con `g_part` inválido sin línea de la hora 20 (o mayor, que exigiría haber abierto y
  escrito una hora posterior, y entonces el cursor ya habría dejado atrás las 19:51). Eso solo lo deja
  `AbrirHora(20)` fallando (`:134-138`). Si la hora 19 se cerró antes por reloj (camino 1) o al
  llegar un tick de la 20 antes que los de las 19:51 no se puede saber: las dos escriben la misma línea
  «grabada». Por qué falló el FileOpen no queda en ninguna línea: la 1.0 no apunta su error.
- **El final no lo distingue.** Ticks solo de la hora 21 desde las 21:00:05 los produce el camino 1
  (la 21 cerrada por reloj con el cursor en las 21:00:05) y también el 2 (`AbrirHora(22)` fallando).
  Entre el principio y el final el cursor avanzó, así que el bucle salió al menos una vez en la parte
  que ya no existe.
- **Un indicio, no demostrado, de otra instancia.** El relanzado del domingo (abajo) borró
  `F17G_2026-12-04_23.part` y no rehízo ninguna hora, así que el `.csv` de la hora 22 del viernes ya
  existía. El control del viernes acabaría anotando ticks de la hora 21 como tarde a las 03:02 del
  sábado (20:02 de Lima); con un cursor que solo avanza no pudo haber escrito antes la 22 y la 23.
  Algo más escribía esas horas el viernes por la tarde, que es lo que haría fallar `AbrirHora(20)` por
  un `.part` abierto por otro (M2). Y el build pasó de 6230 a 6380 entre el viernes y el domingo: el
  terminal se actualizó, lo que casa con un `terminado` a las 20:02 de Lima. Nada de esto está medido:
  queda para la rama de la lectura.

**`F17G_control_20261204_235459` (el del domingo)**: 73.836.855.287 bytes, última escritura 07/12 a las
09:53. Arranque «relanzado» con el build 6380: `time_current_s` del viernes a las 23:54:59,
`time_trade_server_s` del domingo a las 16:36:26 (09:36 de Lima); `parte_borrada` de la hora 23 del
viernes; ninguna `rehecha_`; las horas 23 del viernes y 00 a 11 del lunes, «grabada» (la 11 con 3.132
ticks, que casa con los 112.776 bytes del `.csv` movido: 24 de cabecera y 36 por línea). Después,
**1.960 `tick_tarde` distintos de las 11:29:35 a las 11:50:16**; en las últimas 2.000 líneas, `tick_tarde`
de las 11:29:35 a las 11:50:48 y **el primero del lote vuelve a salir en la línea 143**: el mismo lote
de 2.000, repetido sin fin y sin `terminado` (el disco lleno). Es el **camino 1**: la hora 11 cerrada
(por reloj, a las 08:49 de Lima, que es cuando se escribió su `.csv`) con el cursor en las 11:29:35, y
un lote de 2.000 que no llega a la hora 12. El cursor estaba en las **11:29:35 del servidor (04:29 de
Lima)**, no en las 11:49: el directo de EURUSD se paró hacia las 04:29 de Lima.

**Respuesta a la 0.1:** el control del 2026-12-04 muestra el **camino 2** en sus primeras 2.000 líneas
(con o sin el 1 antes, en la hora 19); sus últimas 2.000 no distinguen entre los dos. El del
2026-12-07, el **camino 1**.

### 0.2 · Inventario

`git grep` de `tick_tarde`, `ticks_tarde`, «grabador, en marcha», «grabador en marcha», `F17G_control`
y la versión 1.0 del grabador sobre `docs`, `scripts`, `tests`, `tools`, `src`, `PROJECT_STATE.md` y
`data/manifests/README.md`:

| Dónde | Qué dice | Qué hace la rama |
|---|---|---|
| `tools/mql5/GrabarTicksFTMO.mq5:29`, `:32`, `:149` | la versión 1.0 y la línea `tick_tarde` por tick | F1: 1.10/1.1 y `ticks_tarde_<hora>` por hora |
| `tests/contract/test_grabar_ticks_ftmo.py` | el contrato de la 1.0 | F1: reglas nuevas, las de hoy intactas |
| `scripts/leer_ordenes_f17.py:487-509` | cuenta `tick_tarde` una por línea; el docstring y `linea_controles` | F2: D8 |
| `tests/unit/test_leer_ordenes_f17.py:330`, `:382-402` | un control con `tick_tarde`; el diccionario entero con `==` | F2: los tests de D8 |
| `docs/runbooks/F17-ORDENES.md:6`, `:34`, `:105-107`, `:109-126`, `:145` | «(versión 1.0)»; «el grabador en marcha todo el tiempo»; el comando de compilar los dos guiones; «Cada vez: el grabador»; el nombre del control | F2: la 1.1, sus claves, la comprobación diaria, la suspensión y cómo se instala; `:34` se queda (habla de la primera prueba) |
| `tools/mql5/README.md:2-3`, `:21-24` | «se copian a `MQL5/Scripts` y se compilan alli» (ya no es así: `compilar.py` compila una copia del índice e instala el `.ex5`); la entrada del grabador, sin versión ni claves | F2: una línea de la 1.1 y la frase de cómo se compila (punto 8 de «Decisiones menores de la sesión») |
| `data/manifests/README.md:119` | el patrón del nombre del control | no cambia: no nombra la versión ni las claves |
| `tests/unit/test_manifiestos_f17_ordenes.py:63` | un nombre de control sintético | no cambia (el patrón no cambia) |
| `docs/plan/HOJA-DE-RUTA.md:448`, `:796`, `:953` | «el grabador, en marcha» (R4.7, A.5 y F:F17) | RUTA PROTEGIDA: a «Para la orden de cierre» con su texto propuesto |
| `PROJECT_STATE.md` | solo la rama abierta (nada del grabador) | la línea de Technical Debt, en la orden de cierre |
| informes cerrados (`F17-ORDENES.md:327`, `:720`, `:756`, `:780`, `:1034`; `F17-CORRIDA-HISTORIAL.md:513`, `:971-980`, `:1249`) y `docs/encargos/` | la 1.0, `tick_tarde`, «en marcha» | no se tocan: describen su momento (CLAUDE.md, regímenes de `docs/validation/`) |
| `docs/runbooks/DEMO-FTMO.md:127`, `:308`; `DEMO-EJECUCION-1.md` | la versión 1.0 de OTROS guiones | nada que ver con el grabador |

Otros `FileWriteString` sin comprobar (D10 nombra el exportador): `ExportarTicksFTMO.mq5` (`:60`, `:159`,
`:161`, `:180`, `:182`, `:219`), y también `MedirOrdenesFTMO.mq5` (`:168`, `:182`, `:782`, `:784`) y
`MedirDemoFTMO.mq5` (`:126`, `:138`): a «Para la orden de cierre».

### El encargo frente al repo (auditor)

Resumen del auditor: 30 afirmaciones, 19 CIERTAS, 0 FALSAS, 11 con MATIZ; 14 herencias no recogidas.
Ninguna cambia una decisión. Lo que la rama hace con cada herencia:

1. Los 16 literales «una vez» (no 4): la 1.1 los deja todos en su sitio (la reverificación usa su
   propia variable `nombre` en el FileMove y `NombreDeLaHora(hora)` en su FileOpen, que la regla de
   `:52-54` exige).
2. El FileOpen de la reverificación con `NombreDeLaHora(` en su primer argumento: hecho.
3. Ningún texto nuevo de 6 mayúsculas solas («solo EURUSD»): comprobado por la propia regla.
4. La CopyTicksRange de la reverificación sin argumento `0`: es la misma de `RehacerHora`, en una
   función común (`PedirHora`).
5. El fuente sin CR: lo exige su test; comprobado tras escribirlo.
6. El test del lector compara el diccionario entero: los tests nuevos de D8 también.
7. `RehacerHora` al arrancar no tiene bucle del que salir: un fallo ahí deja `g_fallo` y el bucle no
   empieza (punto 2 de «Decisiones menores de la sesión»).
8. Los comentarios de la 1.0 (`:3`, `:20-26`, `:46-47`, `:148`): reescritos en F1.
9. El runbook: la versión, el comando (ya pide `!` siempre: la guardia no deja a la sesión lanzar
   MetaEditor, `:101-103`) y «0 errors, 0 warnings»: F2.
10. `tools/mql5/README.md:2-3`, desfasado: F2 (punto 8 de «Decisiones menores de la sesión»).
11. El sha256 del `.ex5` lo calcula Aleks; `herramienta` instala con avisos y sale con 1: «Para Aleks».
12. MedirOrdenesFTMO y MedirDemoFTMO tampoco comprueban FileWriteString: «Para la orden de cierre».
13. Para la rama de la lectura: `_filas` carga el control entero en memoria (un control de GB no se
    lee) y que el manifiesto pida una sola versión solo lo dice el README: «Para la orden de cierre».
14. El supuesto de FileMove (F17-ORDENES.md §0.3): la documentación, consultada (tabla de arriba).

El auditor leyó, además de su lista, `src/botsito/mql5bridge/compilar.py` (lo pide el punto 9), la
línea 63 de `tests/unit/test_manifiestos_f17_ordenes.py` y, al acotar el punto 5 de ADR-0099, las
líneas 136-150 (el final del §4: una frase cualitativa, sin cifras) y 181-184 (el principio del §6);
el §8 no lo leyó. La guardia le negó `git check-attr`, y no la rodeó. Declarado en HOLDOUT.

### Decisiones menores de la sesión (sin parada)

Nada antes de seguir: el encargo no para en la fase 0 salvo en sus tres casos, y no se dio ninguno
(ninguna afirmación es FALSA; D1 a D5 arreglan los dos caminos del mecanismo sin tocar el contrato de
solo lectura; ninguna ruta protegida hace falta). Lo que la sesión decide por ser lo menor, previsto
desde la fase 0 y con su porqué en «Desviaciones» al terminar:

1. `FileMove` con `FILE_REWRITE` también en la reverificación, sin `FileDelete` delante: la
   documentación lo dice por contraposición (tabla de arriba), y borrar antes abre un hueco en el que
   la hora no tiene `.csv`; si `FILE_REWRITE` no pisara, `FileMove` devuelve false (documentado) y el
   bucle para con Alert, con el `.csv` de en vivo intacto.
2. Un fallo al rehacer las horas del arranque (antes del bucle) deja el fallo apuntado y el bucle no
   empieza: D5b aplicado donde no hay bucle del que hacer `break` (herencia 7 del auditor).
3. Un lote entero (`LOTE_TICKS`) sin ningún tick nuevo para el bucle con Alert, además de dormir
   (D5e): es la otra forma de «quedarse sin avanzar». *(En F1 paraba ANTES de dormir y esta frase no
   era cierta: hallazgo a1 del revisor. Desde la entrega duerme y después para.)*
4. `FileClose` es `void`: su fallo se mira con `ResetLastError` y `GetLastError`, como `FileFlush`.
5. `FileFlush` solo en el control, como en la 1.0; las líneas de ticks del `.part`, sin vaciar cada
   una.
6. Claves de control nuevas además de las de D3 y D4: `sin_reverificar_<hora>` (al terminar, las
   pendientes que no dio tiempo a reverificar), `fallo` (el motivo de D5b), `disco_libre_mb` (al
   arrancar), y la nota `grabada, cerrada por reloj` en `hora_*_ticks`. Ninguna empieza por
   `rehecha_` ni es `tick_tarde` o `hueco_largo`.
7. Una regla de contrato general además de la de `AbrirHora`: lo que devuelven las funciones que
   pueden fallar se mira en todos sus llamadores.
8. `tools/mql5/README.md:2-3` dice que los guiones «se compilan alli», y ya no es así: se corrige esa
   frase al poner la 1.1.

### Lo que no pude medir (fase 0)

- Por qué falló `AbrirHora(20)` el viernes y si había otra instancia: la 1.0 no apunta el error y lo
  que queda son 2.000 líneas de cada extremo.
- Qué devuelve FileWriteString con error, si FileClose o FileFlush dejan un error en GetLastError al
  fallar, si FILE_WRITE trunca, y si FileOpen falla con el fichero abierto por otra instancia: la
  documentación no lo dice, y la rama no ejecuta MetaTrader.

## F1 · El script y su contrato

`tools/mql5/GrabarTicksFTMO.mq5` pasa a la 1.1 (de 337 a 662 líneas; 679 tras los hallazgos del revisor, en la entrega) y
`tests/contract/test_grabar_ticks_ftmo.py` gana `problemas_11` (las reglas de D1 a D7, y una de D9) y
33 mutaciones nuevas. Las reglas y las 18 entradas de `main` (17 mutaciones y un control) **no cambian**: el diff
del test contra `main` solo añade líneas (más el import de `compacto`, de `test_capa_mt5.py`). Los 16
literales que el test exige una vez siguen una vez cada uno.

### Lo que cambia en el fuente, por decisión

| Decisión | En el fuente |
|---|---|
| D1 | `ProcesarTick(const MqlTick &t)`: lo PRIMERO es el avance del cursor (`g_ultimo`/`g_repetidos`), sin condición; después decide si el tick va a su hora o es tarde. `Escribir` ya no toca el cursor: solo escribe y cuenta. El bucle pasa a `ProcesarTick` cada tick que supera sus dos filtros (los del mismo milisegundo ya procesados y los anteriores al cursor) y cuenta `procesados`. El literal `g_ultimo = (long)ahora * 1000;` sigue en `OnStart` |
| D2 | `enum EstadoDeLaHora` con `HORA_NINGUNA`, `HORA_ABIERTA`, `HORA_CERRADA`, `HORA_CERRADA_POR_RELOJ` y `HORA_SIN_ABRIR`, en `g_estado`. Un tick es tarde si su hora es anterior a `g_hora` o es `g_hora` con `HORA_CERRADA_POR_RELOJ`; ya no se deduce de `g_part == INVALID_HANDLE`. `AbrirHora` deja `HORA_SIN_ABRIR` antes de abrir y `HORA_ABIERTA` solo si abrió y escribió la cabecera; `CerrarHora(por_reloj)` deja `HORA_CERRADA_POR_RELOJ` o `HORA_CERRADA` |
| D3 | `ProcesarTick` solo CUENTA los tarde (`g_tarde_hora`, `g_tarde_n`, primero y último); `AnotarTarde` escribe UNA línea `ticks_tarde_<AAAA-MM-DD_HH>` con cuántos en `valor` y `primero <msc>, ultimo <msc>` en `nota`, cuando el cursor sale de esa hora y al terminar. `Control(` no aparece en `ProcesarTick`, `Escribir` ni `Linea` |
| D4 | `Reverificar(hora, vivos)`, autónoma: su `MqlTick ticks[]`, su handle `h`, su `.part` y su `FileMove(nombre + ".part", 0, nombre + ".csv", FILE_REWRITE)`; no toca `g_part`, `g_hora` ni `g_en_hora`, ni llama a `AbrirHora`, `Escribir` o `CerrarHora`. Pide la hora entera (`PedirHora`, la misma `CopyTicksRange` con `INTENTOS` de `RehacerHora`) y solo pisa si el servidor da MÁS ticks que los escritos en vivo; siempre deja `reverificada_<AAAA-MM-DD_HH>` con `n` en `valor` y `en vivo K, error E, intentos I` y `pisada`, `no se pisa` o `NO SE PUDO PISAR: …` en `nota`. Sin claves `rehecha_` ni las palabras HUECO o mercado_cerrado. Quedan pendientes (`g_pend_hora[]`, `g_pend_vivos[]`): cada hora cerrada por reloj (con sus ticks en vivo) y cada hora que el cursor salta sin `.csv` (`Saltadas`, con 0). `ReverificarPendientes`, al final de cada vuelta, reverifica las que el cursor ya dejó atrás (`g_pend_hora[0] < cursor`), sacando cada una de la lista ANTES de reverificarla: una vez cada hora, salga bien o no. Al terminar, las que queden salen como `sin_reverificar_<hora>`. FILE_REWRITE: la documentación de `FileMove` (0.0, la tabla de MQL5), sin `FileDelete` delante (decisión menor 1) |
| D5a | `EscribirTexto(handle, texto, vaciar)`: el ÚNICO `FileWriteString` del fuente; `true` solo si los bytes escritos son `StringLen(texto)` (con `FILE_ANSI`, uno por carácter) y `GetLastError()` es 0 tras el `FileFlush` opcional |
| D5b | `Fallar(motivo)` guarda el primer fallo en `g_fallo` y devuelve `false`. `AbrirHora`, `Escribir`, `CerrarHora`, `ProcesarTick`, `RehacerHora`, `Reverificar`, `ReverificarPendientes`, `Saltadas`, `Pendiente`, `QuitarPendiente` y `EscribirTexto` devuelven `bool`, y todos sus llamadores lo miran. El bucle sigue siendo `while(!IsStopped())` (literal) y hace `break` en cada fallo y al empezar cada vuelta si `g_fallo` no está vacío; al salir, `Alert("GrabarTicksFTMO se detiene: ", g_fallo)`, `Print` y la línea `fallo` del control. `FileClose` y `FileFlush` son `void`: se miran con `ResetLastError` y `GetLastError` (decisión menor 4) |
| D5c | `#define MAX_LINEAS_CONTROL 20000`; `Control` no escribe la línea 20.001: falla, y el bucle termina |
| D5d | `#define MIN_DISCO_MB   2000`; `DiscoSuficiente()` compara `TerminalInfoInteger(TERMINAL_DISK_SPACE)` (MB libres del disco de `MQL5\Files`) antes de cada `FileOpen` de una hora, en `AbrirHora` y en `Reverificar`. El arranque apunta `disco_libre_mb` |
| D5e | `if(n < LOTE_TICKS \|\| procesados == 0) Sleep(PAUSA_MS);`: una vuelta que no procesó ningún tick duerme siempre. Y un lote entero sin ningún tick nuevo para con `Fallar` (decisión menor 3). *En F1 la parada iba antes que el `Sleep` y la vuelta del lote lleno no dormía (hallazgo a1 del revisor); desde la entrega va después* |
| D6 | `TimeToStruct(TimeTradeServer(), s);` para el nombre del control. `ahora` sigue saliendo de `TimeCurrent()` (no lo pide el encargo, y es el reloj de los ticks) |
| D7 | `#property version   "1.10"` y `#define VERSION_SCRIPT "1.1"` |

Lo que hace con el incidente del 2026-12-07: la hora 11 se cierra por reloj al despertar (nota
`grabada, cerrada por reloj`, con los ticks que hubiera) y queda pendiente; los ticks atrasados de la
hora 11 se cuentan sin escribir nada, y el cursor avanza con cada uno; el primer tick de la hora 12
deja UNA línea `ticks_tarde_2026-12-07_11` y abre la 12; al final de esa vuelta, con el cursor ya en
la 12, `Reverificar` pide la 11 entera al servidor y la pisa si da más. Con el camino 2 (un `FileOpen`
que falla), `AbrirHora` devuelve `false`, el bucle termina y sale el Alert con el error del `FileOpen`.

**Lo que cuesta**: un lunes, el primer tick deja como saltadas las 48 horas del fin de semana, y
`Reverificar` escribe 48 líneas `reverificada_…` con 0 ticks y `no se pisa`. Una semana normal escribe
del orden de 300 líneas en el control (dos por hora cerrada y las del fin de semana), lejos del tope de
20.000.

### Las reglas nuevas, cada una con su mutación

Cada fila es una comprobación de `problemas_11`; la mutación cambia el fuente de la rama y el test
exige que su texto salga en la lista (`test_cada_regla_rompe_a_proposito`).

| # | Decisión | Lo que exige la regla | La mutación que la rompe |
|---|---|---|---|
| 0 | D9 | existen las doce funciones cuyo cuerpo miran las reglas (`MIRADAS`), para que ninguna regla de ausencia se cumpla en vacío | `bool Reverificar(` renombrada a `bool Reverificar2(` |
| 1 | D1 | `ProcesarTick` empieza moviendo el cursor, sin condición | el avance dentro de `if(g_part != INVALID_HANDLE)` |
| 2 | D1 | `Escribir` no toca el cursor | `g_ultimo = t.time_msc;` en `Escribir` tras escribir, como la 1.0 |
| 3 | D1 | el cursor solo se mueve en `OnStart` y `ProcesarTick` | la misma (sale por las dos reglas) |
| 4 | D1 | el bucle pasa a `ProcesarTick` cada tick que supera los dos filtros, y cuenta `procesados` | `if(g_part != INVALID_HANDLE && !ProcesarTick(...))` |
| 5 | D2 | los tarde se deciden por `HORA_CERRADA_POR_RELOJ` y `ProcesarTick` no mira `g_part` | `g_part == INVALID_HANDLE` en lugar del estado |
| 6 | D2 | `AbrirHora` deja `HORA_SIN_ABRIR` antes del `FileOpen` | sin esa línea |
| 7 | D3 | `ProcesarTick`, `Escribir` y `Linea` no escriben en el control | la línea `Control("tick_tarde", …)` de la 1.0, repuesta en `ProcesarTick` |
| 8 | D3 | `g_control` solo se usa en `Control` y `OnStart` | un `FileFlush(g_control)` en `Fallar` |
| 9 | D3 | `AnotarTarde` escribe `ticks_tarde_` y el bucle la llama al cambiar de hora y al terminar | sin la llamada del final |
| 10 | D4 | la hora sale de la lista antes de `Reverificar`, y `ReverificarPendientes` se llama en el bucle | sin la llamada a `Reverificar`; y `QuitarPendiente` después de `Reverificar` |
| 11 | D4 | solo se reverifica una hora que el cursor ya dejó atrás | `g_pend_hora[0] <= cursor` |
| 12 | D4 | `Reverificar` no toca la hora en curso del bucle | un `CerrarHora(false)` dentro de `Reverificar` |
| 13 | D4 | `Reverificar` no pisa sin tener más ticks que los escritos, y pisa con `FILE_REWRITE` | `if(n < vivos)` en lugar de `<=` |
| 14 | D4 | una hora cerrada por reloj o saltada queda pendiente | sin el `Pendiente` de `CerrarHora(true)`; y sin la llamada a `Saltadas` |
| 15 | D5a | un solo `FileWriteString`, en `EscribirTexto`, que compara los bytes y mira `GetLastError` | un `FileWriteString` suelto en `Escribir`; y sin la comparación de bytes |
| 16 | D5b | lo que devuelven las funciones que pueden fallar se mira en todos sus llamadores | `EscribirTexto(…);` sin mirar; y `AbrirHora(hora);` suelta, como la 1.0 |
| 17 | D5b | un fallo termina el bucle (`break`) y sale con `Alert` | sin el `Alert` |
| 18 | D5c | `MAX_LINEAS_CONTROL` es 20000 | 200000 |
| 19 | D5c | `Control` mira el tope antes de escribir | `if(false)` en su lugar |
| 20 | D5d | `MIN_DISCO_MB` es 2000 | 20 |
| 21 | D5d | `DiscoSuficiente` compara `TERMINAL_DISK_SPACE` con `MIN_DISCO_MB` | `long libre = MIN_DISCO_MB;` |
| 22 | D5d | `AbrirHora` y `Reverificar` miran el disco antes de su `FileOpen` | sin el `DiscoSuficiente()` de `AbrirHora`; y `if(false)` en el de `Reverificar` |
| 23 | D5e | una vuelta sin ticks procesados duerme | `if(n < LOTE_TICKS)` solo, como la 1.0 |
| 24 | D5e | un lote entero sin ningún tick nuevo para el bucle | `if(false)` en su lugar |
| 25 | D6 | el nombre del control sale de `TimeTradeServer` | `TimeToStruct(TimeCurrent(), s);` |
| 26 | D7 | `"1.10"` y `"1.1"` | `"1.00"`; y `"1.0"` |

Son 33 mutaciones para 27 reglas (seis reglas tienen dos). Ensayo en el árbol, antes del commit:
`uv run pytest tests/contract/test_grabar_ticks_ftmo.py` da **53 passed** (los dos tests y las 51
entradas de mutación, 18 de `main` y 33 nuevas), y `tests/unit/test_leer_ordenes_f17.py`, todavía sin
tocar, 22 passed. El fuente y el test, sin CR ni BOM (contado con Python: 0 bytes `\r`); el test, con
`ruff check` y `ruff format --check` en verde.

La regla 0 nació con la comparación con `main` (abajo): sin ella, la regla 12 pasaba sobre el fuente de
`main` solo porque allí no hay ninguna `Reverificar`, y D9 pide reglas que no puedan cumplirse en vacío.

### Comparación con `main`: las reglas nuevas, sobre el fuente de `main`

Con la skill `comparar-con-main`, en su variante «probar un test con el código de `main`»: un
`git worktree add --detach C:/cm/gsb-main main` (83ac57f5), el test de la rama copiado dentro y, allí,

    uv run pytest tests/contract/test_grabar_ticks_ftmo.py -k test_el_grabador_cumple_el_contrato -vvv -p no:cacheprovider

Sale con 1 (`1 failed, 52 deselected`), y la lista de `problemas` sobre el fuente 1.0 de `main` tiene
**31 líneas, todas de `problemas_11`**, ninguna de las reglas de hoy (que el fuente de `main` sigue
cumpliendo):

- `no existe la funcion` ProcesarTick, AnotarTarde, Reverificar, ReverificarPendientes, EscribirTexto y
  DiscoSuficiente;
- `Escribir toca el cursor (g_ultimo o g_repetidos)`; `ProcesarTick no empieza moviendo el cursor sin
  condicion`; `el cursor se mueve fuera de OnStart y ProcesarTick`; `el bucle no pasa cada tick nuevo a
  ProcesarTick tras los dos filtros`;
- `ProcesarTick no decide los ticks tarde por el estado HORA_CERRADA_POR_RELOJ`; `AbrirHora no deja el
  estado HORA_SIN_ABRIR antes de abrir`;
- `Escribir escribe en el control` (la línea `tick_tarde` de la 1.0); `los ticks tarde no salen en una
  linea ticks_tarde_ por hora y al terminar`;
- `Reverificar puede pisar un .csv sin tener mas ticks que los escritos`; `la hora pendiente no sale de
  la lista antes de reverificarla`; `se reverifica una hora que el cursor no ha dejado atras`; `una hora
  cerrada por reloj o saltada no queda pendiente de reverificar`;
- `FileWriteString no esta en una sola funcion que diga si escribio entero`; `no se mira lo que devuelve:
  ['AbrirHora', 'CerrarHora', 'Escribir', 'RehacerHora']`; `un fallo no termina el bucle con Alert`;
- `MAX_LINEAS_CONTROL no es 20000`; `Control no mira el tope de lineas`; `MIN_DISCO_MB no es 2000`;
  `DiscoSuficiente no mira TERMINAL_DISK_SPACE contra MIN_DISCO_MB`; `AbrirHora abre una hora sin mirar
  el disco`; `Reverificar abre una hora sin mirar el disco`;
- `una vuelta sin ticks nuevos no duerme`; `un lote entero sin ningun tick nuevo no para el bucle`;
- `el nombre del control no sale de TimeTradeServer`; `la version no es "1.10" y "1.1"`.

De las 27 reglas, la única que no señala el fuente de `main` es la 8 («`g_control` solo en `Control` y
`OnStart`»), que la 1.0 ya cumplía; la 12 la cubre allí la 0. El repositorio antes y después: el mismo
`git status --short` (los dos ficheros de F1 sin estadiar), las mismas ramas (`main` y la de trabajo),
193 tags, y en origin solo `refs/heads/main`. El worktree se quitó con `git worktree remove --force` (el
test copiado y el log de la comparación lo dejaban con cambios) y `git worktree prune`; `git worktree
list` ya no lo muestra. Nada de lo hecho allí se commitea.

**No hay prueba dinámica (D9)**: todo lo anterior se comprueba en el texto. Que el script compila con 0
errores y 0 avisos lo dirá el log de `compilar.py` que lance Aleks («Para Aleks»).

## F2 · El lector y los documentos

**D8**, en `scripts/leer_ordenes_f17.py` (`controles_del_grabador`): además de una unidad por línea
`tick_tarde` (la 1.0), suma `int(valor)` de cada `ticks_tarde_<hora>` (la 1.1) en el mismo recuento
`tick_tarde`; un valor que `int()` no acepta lanza `OrdenesError` con el fichero, la clave y el valor.
`reverificada_`, `sin_reverificar_`, `fallo` y `disco_libre_mb` siguen sin contarse (caen en el «ignora
las claves que no conoce»). Nada más del lector cambia: ni `linea_controles`, ni la medida, ni el spread.

Los tests sintéticos de `tests/unit/test_leer_ordenes_f17.py`, sobre controles escritos en `tmp_path`:

| Test | Lo que pide el encargo |
|---|---|
| `test_un_control_10_cuenta_una_por_linea_tick_tarde` | un control 1.0 con tres `tick_tarde` cuenta 3 |
| `test_un_control_11_suma_el_valor_de_ticks_tarde` | uno 1.1 con `ticks_tarde_<hora>` de valor 3 cuenta 3 |
| `test_controles_10_y_11_mezclados_suman` | mezclados (dos ficheros, y una línea 1.0 dentro de un control 1.1), suman |
| `test_un_valor_de_ticks_tarde_que_no_es_entero_no_se_adivina` | `3.5`, `tres`, vacío y `1e3` lanzan `OrdenesError` |
| `test_las_lineas_nuevas_que_no_son_tarde_no_cuentan` | una `reverificada_` (y `sin_reverificar_`, `fallo`, `disco_libre_mb`) no altera ningún recuento |

Ensayo: `uv run pytest tests/unit/test_leer_ordenes_f17.py` da **30 passed** (los 22 de antes y 8
nuevos: el parametrizado cuenta cuatro), con `ruff check` y `ruff format` en verde. **Con el lector de
`main`** (otro `git worktree add --detach C:/cm/gsb-main main`, con el test de la rama copiado dentro,
ya quitado): de esos 8, **fallan 7** (`{'tick_tarde': 0} != {'tick_tarde': 3}`, `4 == 3 + 3 + 4 + 1` y
cuatro `DID NOT RAISE OrdenesError`) y **pasa 1**, el del control 1.0, que `main` ya contaba bien.

**Los documentos**:

- `docs/runbooks/F17-ORDENES.md`: la versión 1.1; lo que hace con las horas cerradas por reloj, los
  ticks tarde y la reverificación; que se para a la vista con Alert y cuándo; las claves nuevas del
  control; una sección «Una versión nueva del grabador, con el grabador en marcha» (quitar el script,
  compilar e instalar con `--salida docs/validation/anexos/GRABADOR-SIN-BUCLE`, relanzar, comprobar
  `version_script` 1.1); la comprobación diaria (un control de más de 1 MB es alarma) y que el equipo
  no se suspenda; y que el lector suma los ticks tarde de las dos versiones.
- `tools/mql5/README.md`: la frase de cabecera, que decía que los guiones «se copian a `MQL5/Scripts`
  y se compilan alli» (decisión menor 8), y una línea de la 1.1 en la entrada del grabador.
- `data/manifests/README.md`: **no cambia**. No nombra la versión del grabador ni las claves de su
  control: solo pide `script.version`, «la de su CSV» (`:138`), y el patrón del nombre del control
  (`:119`), que no cambia.

## Añadido del consultor (2026-12-07, 20:00 de Lima)

Llegó hacia las 20:00 de la máquina, mientras corría el `make check` de F2; copiado tal cual también al
final del encargo.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Añadido del consultor (2026-12-07, 20:00 de Lima) a trabajo/grabador-sin-bucle. Cópialo tal cual al final del encargo y a su sección del informe. No interrumpe lo que estés haciendo: entra en tu siguiente commit de hoy, con su make check; si ya no hubiera más commits hoy, en uno propio antes de medianoche.
>
> Una fila nueva en HOLDOUT-EXPOSICIONES.md, con fecha de hoy, que nombre esta rama y diga, sin ninguna fecha de día reservado, ningún id de caso y ninguna cifra:
> - Qué pasó: hoy, antes de las 19:15 de Lima, un subagente de solo lectura de un diagnóstico sin rama del consultor (sesión paralela de Claude Code; carpeta NOCHE-2026-12-08, terreno A, fuera del repo) vio dos fechas de días de meses reservados en ficheros de main: una en el texto de presentación de src/botsito/corpus/libro.py (líneas 13-14), que el propio texto da por día ya quemado, de mayo de 2026; y otra dentro de un id de caso en tests/unit/test_guardia_claude.py (contexto del diff de f30c8e08), de septiembre de 2026, que puede ser inventado para el test (sin comprobar).
> - Quién lo vio: ese subagente. No copió nada a ningún fichero; el consultor no lo ha visto.
> - Qué se usa: nada.
> - ¿Quema?: no. Son identificadores de día en código y tests ya públicos en main, sin etiqueta ni resultado, y el primero es de un día que ya salió del holdout. Lo decide el consultor (ADR-0072 §1) y lo ratifica Aleks al dar la orden de cierre.
> - Por qué se declara desde esta rama: el diagnóstico no tiene rama y su encargo nombraba esta para la fila.
> No abras esas líneas de libro.py ni ese test para escribir la fila: no hace falta.
>
> Para la orden de cierre, una línea más: la deuda «HOLDOUT-EXPOSICIONES.md, ADR-0021 y ADR-0037 llevan cifras y fechas de días reservados que cualquier sesión lee…» se queda corta: también las llevan src/botsito/corpus/libro.py:13-14 y tests (test_guardia_claude.py, test_puerta_holdout.py:117). El texto nuevo de esa línea lo fija la orden.

**Lo que se hizo**, punto por punto:

1. **La fila**: la cuarta del 2026-12-07 de esta rama en `docs/validation/HOLDOUT-EXPOSICIONES.md`,
   escrita a las 20:22, con lo que pide el añadido y sin ninguna fecha de día reservado, ningún id de
   caso ni ninguna cifra de resultados. Entra en el commit siguiente de hoy, el de F2, con su `make
   check`: el primero de F2 cayó por el recuento de tests de `PROJECT_STATE.md` (Desviaciones, 6) y se
   repitió con el añadido dentro.
2. **No se abrieron** las líneas 13-14 de `src/botsito/corpus/libro.py` ni `tests/unit/test_guardia_claude.py`:
   la fila se escribió solo con el texto del añadido.
3. **La línea para la orden de cierre**: «Para la orden de cierre», 7.

## Añadido del consultor (2026-12-08, 03:55 de Lima): el paso 1 del cierre, adelantado

Llegó hacia las 03:55 de la máquina, después de que Aleks compilara e instalara la 1.1; copiado tal cual también al final del encargo.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Añadido del consultor (2026-12-08, 03:55 de Lima) a trabajo/grabador-sin-bucle: el PASO 1 del cierre, adelantado. Cópialo tal cual al final del encargo y a su sección del informe. NO cierres la rama: la orden de cierre completa llega después, y el cierre solo con /cerrar-rama de Aleks.
>
> El consultor revisó en fix/grabador-sin-bucle (2069be61) el fuente 1.1 entero y lo aprobó para instalar.
>
> 1. La fila de HOLDOUT del 2026-12-08, antes del primer make check del día.
>
> 2. Segunda pasada del revisor (subagente `revisor`, solo lectura), sobre tools/mql5/GrabarTicksFTMO.mq5 de 2069be61, con este alcance: los arreglos a1, b3, b5 y b6 que hiciste después de su primer informe y que él no ha visto; que con el lote lleno el bucle no cierra por reloj y aun así ninguna hora se queda abierta para siempre; que `ReverificarPendientes` no puede tocar la hora en curso ni bloquear el bucle más de lo que tarda en pedir las horas pendientes (di cuánto puede tardar un lunes con 48 horas de fin de semana y tres intentos por hora); y que todo camino que apunta un fallo termina el bucle. Su informe, pegado en el informe de la rama. Si encuentra algo que bloquea, NO toques el fuente (ya está instalado y corriendo): escríbelo arriba del todo del informe y para ahí, para el consultor.
>
> 3. El registro de la instalación, en el informe, como «relatado por el consultor a partir de las capturas de Aleks» salvo lo que mediste tú:
> - El script 1.0 se quitó del gráfico EURUSD,M1 el 2026-12-08; su control F17G_control_20261207_190434.csv quedó cerrado a las 03:47:44 de Lima, con 4 KB.
> - Compilación de 2069be61 hacia las 03:48: Result 0 errors, 0 warnings; sha256 del fuente en la cabecera del log, el que mediste (bcd5c65c…87c3bb), igual al del fichero commiteado. Instalado en MQL5\Scripts\Botsito\GrabarTicksFTMO.ex5.
> - sha256 del .ex5 instalado: 7347f2138a0ad226e4fbd3202ac3da70a07a67be62b4cfbb02ad7fa33459d08b (compruébalo contra lo que guardaste).
> - Relanzado a las 03:49:59 de Lima en EURUSD,M1, sin ningún Alert. Control nuevo: F17G_control_20261208_104959.csv; el nombre lleva la hora del servidor de ese momento. Las horas 06 a 09 del servidor del día 8 las había cerrado la 1.0 a su hora; la hora 10 quedó en .part desde las 03:49.
> - SIN CONFIRMAR: la línea `version_script` 1.1 del control nuevo no se pudo leer, porque el terminal tiene el fichero abierto en exclusiva. Se confirma la próxima vez que el script se detenga, o en la rama de la lectura.
> - El EA de EURUSD,H1 no se tocó y MetaTrader no se cerró.
>
> 4. docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log entra en este commit.
>
> 5. Un commit con todo lo anterior, su make check, push a fix/grabador-sin-bucle y CI de Linux (único fallo aceptado: test_state_check_ok_on_real_repo). No leas nada de la carpeta de MetaTrader ni de D:.
>
> Termina con el sha del commit, el run de la CI y «PASO 1 hecho; la rama espera la orden de cierre del consultor y el /cerrar-rama de Aleks».

**Lo que se hizo**, punto por punto:

1. **La fila del 2026-12-08** en `docs/validation/HOLDOUT-EXPOSICIONES.md`: escrita a las 03:56 y
   estadiada antes del `make check` de este paso, el primero del día. Declara lo que leen los
   `make check`, el registro relatado, el log y lo que leyó el revisor.
2. **La segunda pasada del revisor**: «Segunda pasada del revisor (2026-12-08)», pegada tal cual, y «Lo
   que se hizo con los hallazgos de la segunda pasada». Da 0 bloquea, 0 importa y 3 menor, así que no
   hubo nada que parar, y el fuente no se tocó.
3. **El registro de la instalación**: «La instalación de la 1.1». Lo medido es el log, sus dos sha256
   frente al fuente y la hora del log. El sha256 del `.ex5`, comprobado contra el que la sesión guardó al
   recibirlo, es igual carácter a carácter. Que el control nuevo dice `version_script` 1.1 queda SIN
   CONFIRMAR, y va a la herencia de la rama de la lectura («Para la orden de cierre», 5).
4. **El log** entra en el commit de este paso.
5. **El commit, su `make check`, el push a `fix/grabador-sin-bucle` y la CI**: el sha y el run, en el
   mensaje del paso 1, porque un commit no puede llevar su propio sha. El commit toca cuatro ficheros
   (el encargo, este informe, `HOLDOUT-EXPOSICIONES.md` y el log) y no toca el fuente. La sesión no leyó
   la carpeta de MetaTrader ni `D:`.
6. **La rama no se cierra**: sin merge ni tag. El cierre espera la orden del consultor y el
   `/cerrar-rama` de Aleks.

## Orden de cierre del consultor (2026-12-08, 11:00 de Lima)

Llegó hacia las 10:47 de la máquina; copiada tal cual también al final del encargo. El tag `stable/F40h-grabador-sin-bucle` no existía ni en local (`git tag -l "stable/F40h*"`, vacío) ni en origin (`git ls-remote --tags origin "stable/F40h*"`, vacío) a las 10:47.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de trabajo/grabador-sin-bucle (consultor, 2026-12-08, 11:00 de Lima; pasada por auditor independiente). Revisada en fix/grabador-sin-bucle (fc15008c): aprobada. Tag: stable/F40h-grabador-sin-bucle; comprueba antes que no existe en local ni en origin. Cópiala tal cual al final del encargo y a su sección del informe.
>
> DECISIONES DEL CONSULTOR
> 1. El fuente 1.1 de 2069be61 queda como está: el consultor lo leyó entero antes de instalarlo, el revisor lo pasó en su segunda pasada (0 bloquea, 0 importa) y el auditor independiente del consultor lo repasó para esta orden sin hallazgos que bloqueen o importen. La primera noche en la demo, de las 03:49 a las 10:00 de Lima del 2026-12-08, cerró siete horas seguidas a su hora y el control pesaba 1 KB (relatado por el consultor a partir de la salida de Aleks).
> 2. La reverificación del lunes (48 o 49 horas de fin de semana, hasta tres intentos cada una) no se arregla aquí: mientras dura, el bucle no pierde ticks ni cierra mal ninguna hora; lo que tarda está sin medir y se verá en la primera apertura (domingo 13 hacia las 17:00 de Lima). Queda en la línea de Technical Debt de abajo, con dueño.
> 3. Desviaciones aceptadas: el borrador probado en el árbol porque la guardia negó hacerlo fuera; los tres time_msc de la carpeta del incidente que quedaron en el historial de 234601cd y entrarán en el de main con el merge (según el informe son instantes de ticks de la demo de FTMO, sin precios ni login; no es material del trader y el historial no se reescribe); y el revisor lanzado antes de la tabla.
> 4. La expresión del hook de arranque que leyó «(sin PARADA)» como una PARADA no se toca aquí (.claude/ está protegida): va al registro del cierre, para la próxima rama de guardias.
> 5. Que el control nuevo diga `version_script` 1.1 sigue SIN CONFIRMAR por lectura; se confirma la próxima vez que el script se detenga o en la rama de la lectura. Va al registro.
> 6. Menores que se quedan como están y van al registro: tras el tope del control tampoco se escriben `terminado` ni `sin_reverificar_`; un .part huérfano de una reverificación cortada se borra al relanzar con una nota que para esa hora no es cierta.
>
> PASO 1b · un commit más en la rama, con su make check, su push a fix/ y su CI (único fallo aceptado: test_state_check_ok_on_real_repo)
> - docs/runbooks/F17-ORDENES.md: las dos frases del punto 8 de «Para la orden de cierre» del informe. m1, con el texto que allí se propone. m3, con este: «- **Cada control de una ejecución ya terminada acaba en `terminado`**. Si no acaba así, o el terminal cortó el script antes de cerrarlo, o el control llegó a su tope de líneas, o ya no se pudo escribir en él; las horas que tuviera pendientes de reverificar pueden no estar anotadas: díselo a la sesión.»
> - Informe y encargo: esta orden, copiada. El uso del plan: «no medido».
> - La fila de HOLDOUT del día, si el commit cae en un día sin fila de la rama.
>
> PASO 2 · chore(cierre), cuando Aleks escriba /cerrar-rama
> - Commits esperados en la rama: 8 (los 6 que tiene, el PASO 1b y este). Si el chore(cierre) cae en un día distinto del PASO 1b, antes va el commit propio de la fila de HOLDOUT de ese día (RITUAL.md) y son 9.
> - Mensaje del merge: «merge trabajo/grabador-sin-bucle: GrabarTicksFTMO 1.1, sin el bucle que llenó el disco el 2026-12-07, y el lector que suma los ticks tarde de la 1.0 y la 1.1». Mensaje del tag: «F40h · el grabador de F17 no escribe sin límite ni se queda sin avanzar». No pares a confirmarlos.
> - Sale contrato.yaml. Registro del cierre en HISTORIA: los commits; los runs de fix/ con su commit (47965508903 sobre 234601cd; 47972692005 sobre 2069be61; 48031104462 sobre fc15008c; y el del PASO 1b), todos solo con el fallo aceptado; las filas de HOLDOUT de la rama; la instalación (commit 2069be61, sha256 del .ex5, las horas, y que el EA no se tocó); y las decisiones 2, 4, 5 y 6.
> - HISTORIA, bajo `# Technical Debt REESCRITA · excepción declarada en trabajo/grabador-sin-bucle (<fecha del cierre>)`: el texto viejo, literal, de la línea «- HOLDOUT-EXPOSICIONES.md, ADR-0021 y ADR-0037 llevan cifras y fechas de días reservados…» (PROJECT_STATE.md:159), con una frase que diga que se reescribe por decisión del consultor, como excepción a «lo que se queda no se reescribe» de docs/state/README.md (precedente: el cierre de trabajo/kappa-una-particion).
> - PROJECT_STATE.md, Technical Debt:
>   · esa línea pasa a: «- HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037, src/botsito/corpus/libro.py y varios tests llevan fechas o cifras de días reservados que cualquier sesión lee, y la guardia no lo cubre (GRABADOR-SIN-BUCLE.md).»
>   · entra, literal: «- Grabador F17 1.1: sin prueba dinámica (D9), la reverificación del lunes sin medir y lo que quedó fuera (D10): GRABADOR-SIN-BUCLE.md, «Para la orden de cierre». Dueño: la rama de la lectura del grabador, antes de que la prueba venza (hacia el 2026-12-17).»
> - PROJECT_STATE.md, Next Action: no cambia.
> - docs/plan/HOJA-DE-RUTA.md: las tres líneas del punto 3 de «Para la orden de cierre» del informe (:448, :796 y :953), con el texto propuesto allí y <fecha> = 2026-12-08.
> - wc -c PROJECT_STATE.md por debajo de 25.000 antes del commit (previsto: unos 24.580). Nada a Completed Features ni a Change Log.
> - ERRORES-RECURRENTES, fila de la rama. El revisor: nada que el consultor encontrara después que bloquee o importe. Errores del consultor:
>   a) (importa) el grabador 1.0 nació en trabajo/f17-ordenes con dos arreglos pedidos por el consultor en su revisión, y esa revisión no vio que el camino de tick tarde no avanzaba el cursor ni que nadie miraba lo que devuelve AbrirHora. Costó un disco lleno, un make check en rojo y un hueco en el journal del EA. Lección: en la revisión de un bucle que escribe, el consultor comprueba, camino por camino, que cada vuelta avanza o duerme y que nada escribe sin tope.
>   b) (importa, no llegó a Claude Code) el primer borrador del encargo curaba un camino al bucle y dejaba el otro (AbrirHora que falla) convertido en una hora perdida en silencio, y rehacía la hora con una función que compartía estado con la hora en curso. Lo corrigió el auditor independiente antes de la entrega.
>   c) (importa) dos exposiciones más por subagentes del consultor: el auditor leyó el punto 8 de «Decision» de ADR-0099 porque el consultor le dio la sección entera; y un subagente del diagnóstico de la noche del 7 vio fechas de días reservados en el texto de un módulo de src/ y en un test. Lección: las fechas reservadas no están solo en documentos; un encargo de lectura nombra ficheros y tramos, no carpetas.
>   d) (menor) el consultor calculó dos horas y media de rama; de la apertura a la entrega fueron más de tres y media, y hasta el paso 1, más de diez.
>   Afirmaciones FALSAS de la 0.0: ninguna.
> - Al final se borran la rama local y fix/grabador-sin-bucle.
>
> Informe final: sha de main, tag, run de la CI de main, ramas que quedan y tamaño de PROJECT_STATE.

**Lo que se hizo en el PASO 1b**, punto por punto:

1. **El tag**: no existe, ni en local ni en origin (arriba).
2. **`docs/runbooks/F17-ORDENES.md`**:
   - m1, con el texto propuesto en «Para la orden de cierre», 8, en «si algo falla, se para a la vista»;
   - m3, con el texto de la orden, en la comprobación diaria, detrás de la línea de `sin_reverificar_` y
     `NO SE PUDO PISAR`.
3. **La orden**, copiada tal cual al final del encargo y aquí. El uso del plan sigue en «No medido».
4. **La fila de HOLDOUT**: no hace falta otra. El commit del PASO 1b cae el 2026-12-08, que ya tiene la
   fila de la rama de las 03:56, y su punto (1) cubre los `make check` del día. El PASO 1b no lee nada
   más: el runbook y este informe.
5. **El commit, su `make check`, el push a `fix/grabador-sin-bucle` y la CI**: el sha y el run, en el
   mensaje del PASO 1b.
6. **El PASO 2** (el `chore(cierre)`, el merge, el tag y lo demás) espera el `/cerrar-rama` de Aleks.

## Desviaciones

1. **El título de la sección de decisiones.** La skill `fase-cero` pide «Lo que necesito que decidas»;
   aquí no había PARADA y el hook de arranque (`.claude/hooks/estado_sesion.py:29`) lee ese título como
   una PARADA sin respuesta («ESPERANDO al consultor»). Se tituló «Decisiones menores de la sesión (sin
   PARADA)». Las ocho decisiones, con su porqué, están en la fase 0. **Y ese título tampoco sirvió**: la
   expresión del hook (`PARADA|Lo que necesito que decidas`, `estado_sesion.py:29`) distingue mayúsculas
   y casa con «PARADA» en cualquier título, así que tras la compactación de la conversación el hook siguió
   diciendo «ESPERANDO al consultor: la ultima PARADA no tiene respuesta». En la entrega el título pasa
   a «(sin parada)», en minúsculas. Cualquier informe sin PARADA que escriba la palabra en un título da el
   mismo aviso falso: para la orden de cierre, por si se quiere afinar el hook.
2. **Las ocho decisiones menores de la fase 0**, que el encargo manda declarar como desviación: FILE_REWRITE
   sin `FileDelete`; un fallo al rehacer las horas del arranque no deja empezar el bucle; un lote entero
   sin ningún tick nuevo para el bucle; `FileClose` mirado con `GetLastError`; `FileFlush` solo en el
   control; las claves `sin_reverificar_`, `fallo` y `disco_libre_mb` y la nota `grabada, cerrada por
   reloj`; la regla general de «lo que devuelve se mira», más allá de `AbrirHora`; y la frase de
   `tools/mql5/README.md`.
3. **El ensayo del borrador del fuente y del test, en el árbol y no en un clon.** La guardia negó
   ejecutarlo desde la carpeta de trabajo (no resuelve `tests.contract.test_capa_mt5` desde allí) y negó
   `git clone`. Se copiaron los dos ficheros al árbol entre el commit de apertura y la fase 0, sin ningún
   `make check` en marcha, se corrió `uv run pytest tests/contract/test_grabar_ticks_ftmo.py -p
   no:cacheprovider` (48 passed entonces) y se devolvieron con `git checkout --` antes de estadiar la fase
   0. El test no escribe ficheros; las dos negativas no se rodearon. La comparación con `main` sí fue en
   un worktree desechable (abajo).
4. **Una regla más de las que enumera el encargo: la 0 (D9)**, que exige que existan las funciones cuyo
   cuerpo miran las reglas, con su mutación. Nació de la comparación con `main` (F1): sin ella, «Reverificar
   no toca la hora en curso» se cumplía sobre un fuente sin `Reverificar`.
5. **Un `Control` sin mirar dentro de `Reverificar`**, en los tres caminos de «NO SE PUDO PISAR»: el
   fallo ya está apuntado (`Fallar`) y la función devuelve `false`; la línea es «si se puede» (D5b).
   `Control` no está en la lista de funciones cuyo resultado se exige mirar: su fallo ya queda en
   `g_fallo`.
6. **El primer `make check` de F2 salió en rojo** (`1 failed, 4085 passed`): `test_state_check_ok_on_real_repo`,
   porque «Tests Currently Passing» de `PROJECT_STATE.md` decía 2400 y F2 trae cinco funciones de test
   nuevas (2405). Es la trampa conocida de `state check` (el recuento se mira al final de `make check`):
   tras añadir tests no se repitió `uv run botsito state check` antes de sellar. Se corrigió la línea a
   2405 y el `make check` se repitió, ya con el añadido del consultor dentro.
7. **Valores de la carpeta del incidente en los tests del lector, en 234601cd** (hallazgo b1 del
   revisor). Los tests de D8 llevaban tres `time_msc` con milisegundos que casan con los extremos medidos
   en `D:`, y dos recuentos de una línea `reverificada_` de ejemplo de origen no comprobado; el encargo
   dice que de esa carpeta no se copia nada al repositorio. Son tiempos y recuentos, sin precios ni
   login. En la entrega se cambian por valores sintéticos; en el historial de la rama quedan, porque
   no se reescribe. Lo declara también la fila de HOLDOUT de la entrega.
8. **El revisor, antes de la tabla punto por punto y en paralelo con la CI** (hallazgo b4). La skill
   `entregar-rama` lo pone con el informe terminado; se lanzó antes para ganar tiempo. Revisó 234601cd,
   el mismo árbol que la CI, sin la tabla ni estos arreglos: los arreglos de sus hallazgos no los ha
   revisado nadie más que la sesión (sus tests y la comparación con `main`).

## Lo que no se pudo medir o decidir

Lo que depende de MQL5 sin medirlo en vivo (D9: esta rama no ejecuta MetaTrader), uno por uno, con lo
que hace la 1.1 si el supuesto falla:

1. **Que `FileMove` con `FILE_REWRITE` pisa un `.csv` que ya existe.** La documentación lo dice por
   contraposición (0.0). Si no pisara, `FileMove` devuelve `false` (eso sí está documentado): la hora
   sale «NO SE PUDO RENOMBRAR» o «NO SE PUDO PISAR» y el grabador para con Alert. En `CerrarHora` el
   destino casi nunca existe; importa en `Reverificar`.
2. **Qué devuelve `FileWriteString` cuando falla.** Se da por fallo todo lo que no sea `StringLen(texto)`;
   si devolviera la longitud entera fallando, lo cogería solo `GetLastError`.
3. **Que `FileFlush` y `FileClose` dejan un error en `GetLastError` cuando fallan.** Son `void` y la
   documentación no lo dice. Si no lo dejan, un cierre fallido pasa como bueno y el `FileMove` que sigue
   es la red.
4. **Que `TERMINAL_DISK_SPACE` da los MB libres del disco de `MQL5\Files`** del terminal, como dice la
   documentación; con 2.000 MB de margen.
5. **Que `TimeTradeServer` sigue andando con el mercado cerrado.** La documentación dice que se calcula
   con el reloj del ordenador; del fin de semana no dice nada. Si se parara, dos relanzados en el mismo
   fin de semana volverían a compartir nombre (el mecanismo 3).
6. **Si `FileOpen` falla con el `.part` abierto por otra instancia, y si `FILE_WRITE` trunca.** La
   documentación no lo dice; la 1.1 no se protege de dos instancias (D10): si `FileOpen` falla, para con
   Alert; si no falla, las dos escribirían el mismo fichero.
7. **Cuánto tarda `CopyTicksRange` en una hora sin ticks.** Un lunes se reverifican las 48 horas del fin
   de semana; si cada una devolviera -1 tras sus tres intentos con una pausa de 1 s, el bucle estaría
   unos 2,4 minutos sin pedir ticks nuevos (no se pierde ninguno: el cursor sigue donde estaba).
   **Corregido el 2026-12-08** (hallazgo m2 de la segunda pasada del revisor): esos 2 min 24 s son solo
   las 144 pausas del fuente, y les falta la espera de cada una de las 144 llamadas a `CopyTicksRange`,
   que la documentación no da y nadie ha medido. Si se toman como hipótesis los 45 s que la documentación
   da para `CopyTicks`, serían 1 h 50 min 24 s en el peor caso y 36 min en el mejor (un intento por hora).
   Con 49 horas, si la del viernes se cerró por reloj, 147 s más esas esperas. Lo que dé una hora sin
   ticks (0 o -1, y qué error) lo dirán las líneas `reverificada_` del primer lunes, con sus `intentos`
   y su `error`; el tiempo, no.
8. **Que compila con 0 errores y 0 avisos.** Lo dirá el log de `compilar.py` («Para Aleks»). Medido el
   2026-12-08: `Result: 0 errors, 0 warnings` en el log de la compilación que lanzó Aleks («La instalación
   de la 1.1»).
   Y queda **sin confirmar** que el control nuevo dice `version_script` 1.1, porque el terminal lo tiene
   abierto en exclusiva (misma sección).
9. **Por qué falló `AbrirHora(20)` el 2026-12-04 y si había otra instancia** (0.1): la 1.0 no apuntaba el
   error de `FileOpen`; la 1.1 sí lo apunta, en el Alert y en la línea `fallo`.
10. **Que el terminal tiene los ticks de las horas perdidas poco después de reconectar** (hallazgo b3).
    Desde la entrega, una hora que se recupera con el lote lleno la cierra el primer tick de la
    siguiente, entera, y no pasa por la reverificación. Pero si tras reconectar `CopyTicks` da un lote a
    medias porque el terminal aún no tiene la historia, esa hora se cierra por reloj con lo que haya, el
    resto llega como tarde, y la reverificación, que es UNA por hora, decide con lo que el servidor dé en
    ese momento. Si también llega pronto, la hora queda «no se pisa» con menos ticks de los que tiene el
    servidor: lo dice su línea `reverificada_`, y el runbook dice cómo leerla.
11. **Lo que la segunda pasada del revisor (2026-12-08) no pudo comprobar y no estaba arriba.** Nada de
    esto cambia que el grabador se pare ante un fallo:
    - si `Sleep` vuelve antes cuando se pide parar el script. Si no vuelve, quitarlo a mano durante una
      reverificación lenta puede pasar de los 3 s que da el terminal, y entonces no se escriben
      `sin_reverificar_`, `fallo` ni `terminado` (hallazgo m3);
    - que leer `GetLastError()` no lo pone a cero (b6). Si lo pusiera, solo el número del aviso saldría 0;
    - si `CopyTicks`, tras reconectar, puede dar los ticks nuevos sin los del hueco. En ese caso, la hora
      abierta al desconectarse la cerraría el primer tick de la siguiente, incompleta y sin reverificar
      (D4 solo reverifica las horas cerradas por reloj);
    - qué símbolos tiene Aleks en Observación del mercado. De eso depende si la última hora del viernes la
      cierra el reloj (49 reverificadas el lunes) o el primer tick del lunes (48).

## Para Aleks

Lo lanzas tú: el encargo no deja a la sesión ejecutar `compilar.py` ni tocar MetaTrader, y la guardia
no deja a la sesión lanzar MetaEditor con un guion cambiado en la rama. Con la rama
`trabajo/grabador-sin-bucle` sacada y nada estadiado (`compilar.py` compila el índice de git, que
entonces es el último commit de la rama):

1. **Quita GrabarTicksFTMO del gráfico de EURUSD M1** (la cruz junto a su nombre, arriba a la derecha
   del gráfico). El EA Botsito de EURUSD H1 no se toca. La hora en curso queda en `.part` y se rehace al
   relanzarlo; el grabador puede estar parado sin perder nada mientras el servidor guarde esas horas
   (el 2026-12-07 rehízo ocho horas atrás, según el relato del encargo).
2. **Compila e instala** desde la raíz del repositorio:

       ! uv run python src/botsito/mql5bridge/compilar.py herramienta --repo . --metaeditor "C:/Program Files/MetaTrader 5/MetaEditor64.exe" --salida docs/validation/anexos/GRABADOR-SIN-BUCLE --instalar "C:/Users/USER/AppData/Roaming/MetaQuotes/Terminal/D0E8209F77C8CF37AD8BF550E51FF075" tools/mql5/GrabarTicksFTMO.mq5

   La carpeta de datos es la de `docs/validation/EA-CONEXION.md:40`; si la tuya (Archivo → Abrir carpeta
   de datos) tiene otro nombre, cámbiala en el comando.
3. **Lee el log** `docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log`: tiene que decir
   **0 errors, 0 warnings**, y su cabecera `# fuente: … sha256 <sha>` tiene que ser
   **`bcd5c65cfcee685ff34db9c6dd008002b5a4deea2ca493ee848a22cc4387c3bb`** (el `sha256sum` de `tools/mql5/GrabarTicksFTMO.mq5` en el último commit de la rama, con los arreglos de los hallazgos del revisor; el de F1 era otro).
   `compilar.py` instala aunque haya avisos (y sale con 1): si el log no dice eso, no lo relances y
   díselo a la sesión.
4. **El sha256 del `.ex5`** (`compilar.py` no lo da):

       ! sha256sum "C:/Users/USER/AppData/Roaming/MetaQuotes/Terminal/D0E8209F77C8CF37AD8BF550E51FF075/MQL5/Scripts/Botsito/GrabarTicksFTMO.ex5"

   Si la guardia lo niega, `Get-FileHash` en PowerShell da lo mismo. Va al informe con el log (orden de
   cierre, 1).
5. **Relánzalo**: Ver → Navegador → Scripts → Botsito, arrastra **GrabarTicksFTMO** al gráfico de
   EURUSD M1, como siempre. Sin entradas.
6. **Lo que tienes que ver**: ningún Alert; en **MQL5 → Files**, un control nuevo
   `F17G_control_<AAAAMMDD_HHMMSS>.csv` con la hora del servidor de ese momento (ya no la del último tick)
   cuya segunda línea es **`"version_script","1.1",""`** y con una línea `disco_libre_mb` de más de 2000;
   y a la hora siguiente del servidor, el `.csv` de la hora en curso. Desde entonces, la comprobación de
   cada día del runbook (`F17-ORDENES.md`, «Cada vez: comprobar el grabador»).

## La instalación de la 1.1 (2026-12-08)

RELATADA por el consultor a partir de las capturas de Aleks (añadido del 2026-12-08, punto 3), salvo lo
que dice **medido** (por la sesión, en el repositorio) o **dado por Aleks** (la salida de un comando
que Aleks lanzó con `!` en la conversación de la rama). La sesión no leyó la carpeta de MetaTrader,
`D:` ni ningún dato grabado.

| Paso | Qué | De dónde |
|---|---|---|
| Quitar la 1.0 | el script 1.0 se quitó del gráfico EURUSD,M1 el 2026-12-08; su control `F17G_control_20261207_190434.csv` quedó cerrado a las 03:47:44 de Lima, con 4 KB | relatado |
| Compilar e instalar | el comando de «Para Aleks», paso 2, sobre la rama en 2069be61 sin nada estadiado; `compilar.py` respondió `tools/mql5/GrabarTicksFTMO.mq5: PASA (0 errores, 0 avisos)` e `instalado en C:\Users\USER\AppData\Roaming\MetaQuotes\Terminal\D0E8209F77C8CF37AD8BF550E51FF075\MQL5\Scripts\Botsito\GrabarTicksFTMO.ex5` | dado por Aleks |
| El log | `docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log`, que entra en el commit de este paso: `Result: 0 errors, 0 warnings, 1367 ms elapsed, cpu='X64 Regular'`; la cabecera, `# puerta: PASA (0 errores, 0 avisos, .ex5 si)` y `# codigo de salida de MetaEditor: 1 (1 con exito, 0 con error: no es la puerta)`. El fichero se modificó a las 03:47:59 de la máquina (`stat`), lo que casa con el «hacia las 03:48» del relato y queda 15 s después del cierre del control 1.0: se compiló con la 1.0 ya quitada, en el orden de «Para Aleks» | medido |
| sha256 del fuente | la cabecera del log da `bcd5c65cfcee685ff34db9c6dd008002b5a4deea2ca493ee848a22cc4387c3bb`. Es el mismo que dan `git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 \| sha256sum` y `sha256sum` del fichero del árbol | medido |
| sha256 del `.ex5` | `7347f2138a0ad226e4fbd3202ac3da70a07a67be62b4cfbb02ad7fa33459d08b`, salida del `sha256sum` de «Para Aleks», paso 4. La sesión lo guardó en su memoria al recibirlo, y es igual, carácter a carácter, al que da el añadido | dado por Aleks; la comparación, medida |
| Relanzar | a las 03:49:59 de Lima, en EURUSD,M1, sin ningún Alert. Control nuevo `F17G_control_20261208_104959.csv`, cuyo nombre lleva la hora del servidor de ese momento (D6) | relatado |
| Las horas | las horas 06 a 09 del servidor del día 8 las había cerrado la 1.0 a su hora; la hora 10 quedó en `.part` desde las 03:49 | relatado |
| **SIN CONFIRMAR** | la línea `version_script` 1.1 del control nuevo: no se pudo leer, porque el terminal tiene el fichero abierto en exclusiva. Se confirma la próxima vez que el script se detenga, o en la rama de la lectura («Para la orden de cierre», 5) | relatado |
| El EA | el EA de EURUSD,H1 no se tocó y MetaTrader no se cerró | relatado |

## Para la orden de cierre

1. **El log y el `.ex5`, en un commit previo, tras la instalación**:
   `docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log` (dentro del contrato) y, en este
   informe, el `Result:` del log, el sha256 de la fuente de su cabecera contra el `sha256sum` del fichero
   commiteado, y el sha256 del `.ex5` que dé Aleks. **HECHO el 2026-12-08**, adelantado por el consultor
   como paso 1 del cierre: «La instalación de la 1.1» y el añadido del 2026-12-08.
2. **UNA línea de Technical Debt en `PROJECT_STATE.md`**, propuesta:
   `- Grabador F17 1.1: sin prueba dinámica (D9) y lo que quedó fuera (D10, más dos guiones): docs/validation/GRABADOR-SIN-BUCLE.md, «Para la orden de cierre».`
   Lo que remite:
   - **D9**: el contrato del grabador se comprueba solo en el texto; ninguna prueba ejecuta el bucle.
   - **D10**: (a) ninguna guardia expresa contra dos instancias del grabador; (b) el cambio de hora del
     servidor no se trata aparte; (c) `ExportarTicksFTMO.mq5` no mira lo que devuelve `FileWriteString`
     (`:60`, `:159`, `:161`, `:180`, `:182`, `:219`), y tampoco `MedirOrdenesFTMO.mq5` (`:168`, `:182`,
     `:782`, `:784`) ni `MedirDemoFTMO.mq5` (`:126`, `:138`), que el encargo no nombraba (auditor); (d) un
     `n < 0` de `CopyTicks` no se apunta.
3. **Las tres líneas de `docs/plan/HOJA-DE-RUTA.md`** (ruta protegida), con su texto de hoy y el
   propuesto (`<fecha>` es la de la instalación de la 1.1: el 2026-12-08, relanzada a las 03:49:59 de
   Lima):
   - `:448` (R4.7, Estado). Hoy: «…; el grabador, en marcha.». Propuesto: «…; el grabador, en marcha (la
     1.1, sin el bucle del 2026-12-07, desde el `<fecha>`: GRABADOR-SIN-BUCLE.md).».
   - `:796` (A.5). Hoy: «…; el grabador, en marcha desde ese día en la prueba gratuita. …». Propuesto:
     «…; el grabador, en marcha desde ese día en la prueba gratuita, y con la 1.1 desde el `<fecha>`
     (trabajo/grabador-sin-bucle, GRABADOR-SIN-BUCLE.md: el 2026-12-07 llenó el disco con un bucle). …».
   - `:953` (fila F:F17). Hoy: «…; el grabador, en marcha; …», con los informes `DEMO-EJECUCION-1.md`,
     `DEMO-EJECUCIONES-2-3.md`, `F17-HISTORIAL.md`, `F17-ORDENES.md`, `F17-CORRIDA-HISTORIAL.md`.
     Propuesto: «…; el grabador, en marcha (1.1); …», y `GRABADOR-SIN-BUCLE.md` al final de los informes.
4. **La prueba gratuita de FTMO vence hacia el 2026-12-17**: abierta el 2026-12-03 según Aleks
   (`docs/encargos/trabajo-rejilla-h4-servidor.md:28`; `docs/state/HISTORIA.md`, el registro de
   `trabajo/f17-corrida-historial`). El repositorio no da el 18: lo que haya que grabar con la 1.1 cabe en
   unos diez días.
5. **Herencia para la rama de la lectura del grabador**:
   - en la misma carpeta habrá controles 1.0 y 1.1, y el manifiesto pide una sola `script.version`, «la
     de su CSV» (`data/manifests/README.md:138`; el código solo mira que exista `script`): o un
     manifiesto por versión, o el esquema admite las dos;
   - los dos controles grandes ya no existen enteros: de cada uno quedan sus primeras y últimas 2.000
     líneas y un resumen en `D:\f17-incidente-2026-12-07\`, fuera del repo; sus `tick_tarde` no se
     pueden contar y el lector no debe verlos (con `_filas`, que carga el fichero entero en memoria, un
     control de GB tampoco se podría leer);
   - las horas del 2026-12-04 grabadas con la 1.0 pueden estar incompletas: el control del viernes
     enseña el camino 2 en la hora 20, y hay un indicio, sin demostrar, de que las horas 22 y 23 de ese
     día las escribió otra ejecución (0.1); conviene reverificarlas contra el servidor antes de usarlas,
     o descartarlas;
   - la hora 11 del 2026-12-07 se rehízo del servidor el mismo día, según el relato del encargo (Aleks
     movió su `.csv` de 110 KB y el relanzado la rehízo con 210 KB);
   - las líneas `reverificada_` no las cuenta el lector (D8): la rama de la lectura decide si una hora
     pisada o «no se pisa» con menos ticks del servidor dice algo;
   - un lunes, el control trae 48 `reverificada_` del fin de semana con 0 ticks;
   - una hora con `sin_reverificar_` (el script paró antes de reverificarla) o con «NO SE PUDO PISAR»
     se queda con su `.csv` de en vivo, que puede estar incompleto, y el relanzado no la rehace: empieza
     en la hora siguiente al último `.csv` (hallazgo b2 del revisor). Se lee como posiblemente
     incompleta, se reverifica a mano contra el servidor o se descarta;
   - tras una desconexión, las horas recuperadas con el lote lleno ya no se cierran por reloj (hallazgo
     b3); las que sí (un lote a medias tras reconectar) traen `ticks_tarde_` y `reverificada_`, y eso es
     lo esperado, no un fallo;
   - una hora que estaba abierta al desconectarse y la cierra el primer tick de la siguiente no se
     reverifica nunca (D4 solo reverifica las cerradas por reloj): si al reconectar `CopyTicks` diera los
     ticks nuevos sin los del hueco, quedaría «grabada» e incompleta (observación de la segunda pasada del
     revisor, sin medir). Antes de usar una hora con una desconexión dentro, se compara con el servidor;
   - **que el control `F17G_control_20261208_104959.csv` dice `version_script` 1.1 está SIN
     CONFIRMAR** («La instalación de la 1.1»): el terminal lo tenía abierto en exclusiva. Se confirma la
     próxima vez que el script se detenga, o al leerlo en esa rama. Hasta entonces, que es la 1.1 lo
     sostiene solo el `.ex5` que `compilar.py` acababa de instalar desde 2069be61, con su sha256 tomado
     justo después. El nombre del control
     no lo distingue: en horas de mercado, la hora del último tick (1.0) y la del servidor (1.1, D6) casi
     coinciden.
6. **Herencia para la lectura del journal de la rejilla H4**: el 2026-12-07 el journal del EA tiene un
   hueco desde hacia las 11:34 hasta las 12:04:21 (Lima) y un reinicio de MetaTrader; el EA se volvió a
   cargar a mano a las 12:04:21 (no volvió solo). Esa ventana no se lee como comportamiento del EA.
7. **La línea de Technical Debt de los días reservados se queda corta** (añadido del consultor del
   2026-12-07, 20:00): hoy dice «- HOLDOUT-EXPOSICIONES.md, ADR-0021 y ADR-0037 llevan cifras y fechas
   de días reservados que cualquier sesión lee, y la guardia no lo cubre (RECORTE-ESTADO-2026-12.md,
   orden de cierre).» (`PROJECT_STATE.md:159`); también las llevan `src/botsito/corpus/libro.py:13-14` y
   tests (`tests/unit/test_guardia_claude.py`, `tests/unit/test_puerta_holdout.py:117`). El texto nuevo
   de esa línea lo fija la orden.
8. **Dos frases del runbook, de la segunda pasada del revisor (2026-12-08)**. El paso 1 no las toca,
   porque el añadido fija qué entra en su commit; las dos están dentro del contrato
   (`docs/runbooks/F17-ORDENES.md`). **HECHO en el PASO 1b de la orden de cierre**: m1 con este texto, y
   m3 con el de la orden, que amplía el propuesto aquí con el tope del control y la escritura que falla.
   Lo propuesto, tal como estaba:
   - **m1**, `:99-100`. Hoy dice: «… Sale una ventana **«GrabarTicksFTMO se detiene: …»** con el motivo,
     el control lo apunta en `fallo` y el script sale del gráfico.» Propuesto: «… Sale una ventana
     **«GrabarTicksFTMO se detiene: …»** con el motivo, el control lo apunta en `fallo` si aún puede
     escribir en él (con el tope de 20.000 líneas ya no: el motivo queda solo en la ventana y en la
     pestaña Expertos) y el script sale del gráfico.»
   - **m3**, una línea más en la comprobación diaria, tras `:179-180`. Propuesta: «- **Cada control de
     una ejecución ya terminada acaba en `terminado`**. Si no acaba así, el terminal cortó el script
     antes de cerrarlo, y las horas que tuviera pendientes de reverificar no están anotadas: díselo a la
     sesión.»

## Uso del plan

No medido.

## El encargo, punto por punto

| # | Requisito del encargo | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir `trabajo/grabador-sin-bucle` con `abrir-rama` | Hecho | 5e2083a2; la base, comprobada con git al abrir (arriba) |
| 2 | La fase 0 no para salvo en sus tres casos | Hecho | ninguno se dio: «FASE 0», primer párrafo |
| 3 | FASE 0, un commit con su `make check` | Hecho | 139ef803 (4045 passed, SELLO) |
| 4 | El auditor, con su alcance de lectura | Hecho de otra forma | leyó además `compilar.py`, `test_manifiestos_f17_ordenes.py:63` y ADR-0099 en 136-150 y 181-184 (sin el §8); declarado en el informe y en la segunda fila de HOLDOUT del día |
| 5 | 0.0, las once afirmaciones: CIERTA, FALSA o MATIZ | Hecho | 5 CIERTAS, 6 MATIZ, ninguna FALSA |
| 6 | 0.0, el mecanismo | Hecho | M1 CIERTO, M2 y M3 MATIZ |
| 7 | 0.1, camino 1 o 2 en el control del 2026-12-04 | Hecho | camino 2 en sus primeras 2.000 líneas; el final no distingue |
| 8 | 0.2, el inventario, con lo protegido a la orden de cierre | Hecho | tabla de 0.2; la hoja de ruta, en «Para la orden de cierre», 3 |
| 9 | La excepción de lectura de `D:`: seis ficheros; del CSV de la hora 11, solo el tamaño; el login no se escribe; nada de la carpeta al repo; declarada | Hecho, con una desviación | 0.1 y la segunda fila del día; ningún login en el repo. 234601cd metió en los tests del lector tres `time_msc` de esa carpeta (hallazgo b1 del revisor): sustituidos en la entrega, quedan en el historial; «Desviaciones», 7, y la quinta fila del día |
| 10 | D1, el cursor avanza siempre, en `ProcesarTick`; `Escribir` no lo toca; el literal de `g_ultimo` | Hecho | F1, tabla por decisión; reglas 1-4 |
| 11 | D2, estados explícitos | Hecho | `EstadoDeLaHora`; reglas 5 y 6 |
| 12 | D3, una línea `ticks_tarde_` por hora; `Control(` fuera de la función por tick, `Escribir` y `Linea` | Hecho | `AnotarTarde`; reglas 7-9 |
| 13 | D4, la reverificación autónoma, que solo pisa con más ticks; `reverificada_` sin `rehecha_` ni HUECO ni mercado_cerrado; FILE_REWRITE comprobado en la documentación | Hecho | `Reverificar` y `ReverificarPendientes`; reglas 10-14; FILE_REWRITE por contraposición en la página de `FileMove` (decisión menor 1) |
| 14 | D5 a-e | Hecho | `EscribirTexto`, `Fallar`, los dos `#define`, `DiscoSuficiente` y la vuelta que duerme; reglas 15-24; decisiones menores 2-5; D5e, con el `Sleep` antes de la parada desde la entrega (hallazgo a1) |
| 15 | D6, el nombre del control desde `TimeTradeServer` | Hecho | regla 25 |
| 16 | D7, `"1.10"` y `"1.1"` | Hecho | regla 26 |
| 17 | D8, el lector suma `int(valor)` con `OrdenesError`; `reverificada_` no cuenta; nada más cambia | Hecho | F2; `linea_controles`, la medida y el spread, sin tocar |
| 18 | D9, sin prueba dinámica, como deuda; reglas que no se cumplan en vacío | Hecho | regla 0; deuda en «Para la orden de cierre», 2 |
| 19 | D10, a «Para la orden de cierre» | Hecho | «Para la orden de cierre», 2, más los dos guiones del auditor |
| 20 | F1: `Escribir` sin cursor; solo `OnStart` y la función por tick lo asignan; avance incondicional (mutaciones: el `if(g_part != INVALID_HANDLE)`; devolverlo a `Escribir`) | Hecho | reglas 1-4 con esas dos mutaciones |
| 21 | F1: `Control(` fuera de la función por tick, `Escribir` y `Linea`; `g_control` solo en `Control` y `OnStart` (mutación: la línea de tick tarde de hoy) | Hecho | reglas 7 y 8 |
| 22 | F1: la reverificación sin `g_part`, `g_hora`, `g_en_hora`, `AbrirHora(`, `Escribir(` ni `CerrarHora(`; el pendiente fuera antes de llamarla (mutaciones: quitar la llamada; invertir el orden) | Hecho | reglas 10 y 12 |
| 23 | F1: un solo `FileWriteString`, en una función `bool`, con toda llamada comprobada; el tope, `#define` con su valor, comparado en `Control` (mutaciones: un `FileWriteString` suelto; otro número; quitar la comparación) | Hecho | reglas 15, 16, 18 y 19 |
| 24 | F1: lo que devuelve `AbrirHora` se mira en todos sus llamadores | Hecho | regla 16 (mutación: `AbrirHora(hora);` suelta) |
| 25 | F1: `TimeTradeServer`; `"1.10"` y `"1.1"` | Hecho | reglas 25 y 26 |
| 26 | F1: las reglas de hoy no se debilitan; un literal movido se reancla y se dice | Hecho | el diff del test contra `main` solo añade; ningún literal se movió |
| 27 | F1: la comparación con `main` (las reglas nuevas sobre su fuente) | Hecho | F1, «Comparación con `main`»: 31 líneas |
| 28 | F1, un commit con su `make check` | Hecho | a67828eb (4078 passed, SELLO) |
| 29 | F2: los cinco tests sintéticos de D8 | Hecho | F2, tabla; 7 de los 8 fallan con el lector de `main` |
| 30 | F2: el runbook (1.1 y horas cerradas por reloj; claves; comprobación diaria con 1 MB; sin suspensión; instalar con el grabador en marcha, con `--salida docs/validation/anexos/GRABADOR-SIN-BUCLE`) | Hecho | `docs/runbooks/F17-ORDENES.md` |
| 31 | F2: `tools/mql5/README.md` y `data/manifests/README.md`, si nombran la versión o las claves | Hecho | el primero cambia (y su frase de cabecera, decisión menor 8); el segundo no las nombra y no cambia |
| 32 | F2, un commit con su `make check` | Hecho | 234601cd (4086 passed, SELLO), tras un primer `make check` en rojo (Desviaciones, 6) |
| 33 | Entrega: push como `fix/grabador-sin-bucle` y CI de Linux; único fallo aceptado `test_state_check_ok_on_real_repo` | Hecho | run 47965508903 sobre 234601cd: `1 failed, 3988 passed, 103 skipped`, y el fallo es el aceptado (`PROJECT_STATE declara la rama 'trabajo/grabador-sin-bucle'; la rama actual es 'fix/grabador-sin-bucle'`); el run del último commit, en el mensaje de entrega |
| 34 | Revisor con el alcance del encargo | Hecho, en otro orden | su informe, abajo, y «Lo que se hizo con los hallazgos del revisor»; se lanzó antes de esta tabla, en paralelo con la CI («Desviaciones», 8) |
| 35 | El informe con el incidente, la 0.0, el inventario, lo hecho, la tabla de reglas, desviaciones y lo no medido | Hecho | este informe |
| 36 | «Para Aleks»: comando, sha256 del fuente, pasos en orden y la comprobación de `version_script` 1.1 | Hecho | «Para Aleks» |
| 37 | «Para la orden de cierre», con todas sus piezas | Hecho | «Para la orden de cierre», 1-7; el 8, de la segunda pasada del revisor (2026-12-08) |
| 38 | La fila de HOLDOUT de cada día antes de su primer `make check`; la de hoy, con la exposición del auditor del consultor y la excepción de `D:` | Hecho | cinco filas del 2026-12-07 (18:15, 18:55, 19:56, 20:22 y 21:15; la primera, antes del primer `make check`); ningún `make check` cruzó la medianoche; y la del 2026-12-08 (03:56), antes del primer `make check` de ese día (fila 50) |
| 39 | El uso del plan: «no medido» | Hecho | «Uso del plan» |
| 40 | No se toca el EA, `mql5/`, `src/`, ningún ADR ni `docs/plan/F17-ORDENES.yaml` | Hecho | `git diff --stat main...HEAD`, abajo |
| 41 | No se ejecuta `compilar.py` ni se toca MetaTrader; no se lee ningún dato grabado ni la carpeta de MetaTrader | Hecho | ninguna llamada; la compilación, en «Para Aleks», y la lanzó Aleks con `!` el 2026-12-08 («La instalación de la 1.1») |
| 42 | Estadiar, `make check` a fichero, leer el log, commit; nunca `--no-verify`; una guardia no se rodea; nada escribe durante `make check` | Hecho | cinco commits sellados; las negativas de la guardia, en «Desviaciones», 3 |
| 43 | La rama no cierra ni crea el tag | Hecho | `git tag -l` sigue en 193; sin merge |
| 44 | Añadido del 2026-12-07 (20:00): copiado tal cual al final del encargo y en su sección del informe | Hecho | «Añadido del consultor (2026-12-07, 20:00 de Lima)» en los dos |
| 45 | Añadido: la fila de HOLDOUT de hoy, que nombre la rama, sin fecha de día reservado, id de caso ni cifra, en el siguiente commit de hoy con su `make check` | Hecho | la cuarta fila del 2026-12-07 (20:22), en 234601cd (F2), con su `make check` |
| 46 | Añadido: no abrir las líneas de `libro.py` ni el test para escribir la fila | Hecho | escrita solo con el texto del añadido |
| 47 | Añadido: una línea más para la orden de cierre (la deuda de los días reservados se queda corta) | Hecho | «Para la orden de cierre», 7 |
| 48 | Los hallazgos del revisor, cada uno arreglado o declarado | Hecho | «Lo que se hizo con los hallazgos del revisor»: a1, b1, b3, b5 y b6 arreglados; b2 documentado; b4 hecho y declarado; b7 en parte, con el porqué |
| 49 | Añadido del 2026-12-08 (03:55): copiado tal cual al final del encargo y en su sección del informe; la rama no se cierra | Hecho | «Añadido del consultor (2026-12-08, 03:55 de Lima)» en los dos; sin merge ni tag |
| 50 | Añadido: la fila de HOLDOUT del 2026-12-08, antes del primer `make check` del día | Hecho | escrita a las 03:56, estadiada antes del `make check` del paso 1 |
| 51 | Añadido: segunda pasada del revisor sobre el fuente de 2069be61, con su alcance; su informe pegado; si algo bloquea, arriba del todo y parar sin tocar el fuente | Hecho | «Segunda pasada del revisor (2026-12-08)», pegada tal cual: 0 bloquea, 0 importa, 3 menor; los cuatro puntos se cumplen. Nada que parar; el fuente no cambia |
| 52 | Añadido: el registro de la instalación, relatado salvo lo medido; `version_script` 1.1, sin confirmar | Hecho | «La instalación de la 1.1» |
| 53 | Añadido: el sha256 del `.ex5`, comprobado contra lo guardado | Hecho | igual carácter a carácter («La instalación de la 1.1») |
| 54 | Añadido: el log de compilación entra en este commit | Hecho | `docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log`, estadiado con el resto |
| 55 | Añadido: un commit con su `make check`, push a `fix/grabador-sin-bucle` y CI de Linux con el único fallo aceptado; no leer la carpeta de MetaTrader ni `D:` | Hecho | el sha del commit y el run de la CI, en el mensaje del paso 1 (no pueden ir en el propio commit); ninguna lectura de MetaTrader ni de `D:` |
| 56 | Orden de cierre: comprobar antes que el tag no existe en local ni en origin | Hecho | los dos comandos, vacíos («Orden de cierre del consultor») |
| 57 | PASO 1b: las dos frases del runbook (m1 con el texto propuesto; m3 con el de la orden) | Hecho | `docs/runbooks/F17-ORDENES.md`, «si algo falla» y la comprobación diaria |
| 58 | PASO 1b: la orden, copiada en el informe y en el encargo; el uso del plan, «no medido» | Hecho | «Orden de cierre del consultor (2026-12-08, 11:00 de Lima)» en los dos; «Uso del plan» |
| 59 | PASO 1b: la fila de HOLDOUT del día, si el día no tiene fila de la rama | No hace falta | el 2026-12-08 tiene la de las 03:56 |
| 60 | PASO 1b: un commit con su `make check`, push a `fix/` y CI con el único fallo aceptado | Hecho | el sha y el run, en el mensaje del PASO 1b |

## Lo que cambia contra `main`

`git diff --cached --stat main` del árbol de la entrega (los cuatro commits más lo estadiado), dentro del contrato (12 ficheros); ninguno de los que el encargo dice que no se tocan:

     PROJECT_STATE.md                            |  10 +-
     contrato.yaml                               |  30 +
     docs/encargos/trabajo-grabador-sin-bucle.md | 154 +++++
     docs/runbooks/F17-ORDENES.md                |  65 +-
     docs/state/HISTORIA.md                      | 182 ++++++
     docs/validation/GRABADOR-SIN-BUCLE.md       | 934 ++++++++++++++++++++++++++++
     docs/validation/HOLDOUT-EXPOSICIONES.md     |   5 +
     scripts/leer_ordenes_f17.py                 |  13 +-
     tests/contract/test_grabar_ticks_ftmo.py    | 410 +++++++++++-
     tests/unit/test_leer_ordenes_f17.py         |  87 +++
     tools/mql5/GrabarTicksFTMO.mq5              | 470 ++++++++++++--
     tools/mql5/README.md                        |  13 +-
     12 files changed, 2295 insertions(+), 78 deletions(-)

## Informe del revisor

El subagente `revisor` (`.claude/agents/revisor.md`), lanzado sobre 234601cd con el alcance del
encargo, el 2026-12-07 hacia las 20:50. Pegado tal cual, salvo **cuatro valores retirados**: los tres
`time_msc` de su hallazgo b1 (con la hora que les pone) y el número del `git grep` de su comando 11,
que podían salir de la carpeta del incidente; copiarlos aquí habría sido repetir lo que b1 señala. Cada
uno va como `[retirado: b1]`.

> ## Informe del revisor · trabajo/grabador-sin-bucle · 2026-12-07
>
> Base `83ac57f5`. Commits revisados: 5e2083a2, 139ef803, a67828eb y 234601cd. El árbol está limpio (`git status --short` sale vacío).
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 0 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | **El informe describe D5e de una forma que el código no sostiene.** El informe dice que una vuelta sin ticks procesados «duerme siempre». También dice que un lote entero sin ticks nuevos para el bucle «además de dormir». En el código, si `n >= LOTE_TICKS` y `procesados == 0`, el bucle hace `Fallar` y `break` antes de llegar al `Sleep`, así que ese caso no duerme: para. Por eso el `\|\| procesados == 0` de la condición del `Sleep` solo se evalúa cuando `n < LOTE_TICKS`, que ya duerme por la primera mitad, y no cambia nada. La mutación «no duerme» (quitar `\|\| procesados == 0`) deja un programa que se comporta igual: la regla comprueba texto sin efecto. D5e pedía dormir «aunque n llegue a LOTE_TICKS»; lo hecho es parar. Eso es defendible y está declarado como decisión menor 3, pero con palabras falsas. | `docs/validation/GRABADOR-SIN-BUCLE.md:230-231` («para el bucle con Alert, además de dormir») y `:272` («una vuelta que no procesó ningún tick duerme siempre»). `tools/mql5/GrabarTicksFTMO.mq5:631-635` (`if(n >= LOTE_TICKS && procesados == 0) { Fallar(...); break; }`) antes de `:637-638` (`if(n < LOTE_TICKS \|\| procesados == 0) Sleep(PAUSA_MS);`). `tests/contract/test_grabar_ticks_ftmo.py:264` y la mutación de `:518-519` |
>
> Comprobado sin hallazgos:
> - **Contrato.** `uv run python scripts/contrato_rama.py` sale con 0 y dice: «CONTRATO: 12 ficheros dentro del contrato de trabajo/grabador-sin-bucle (riesgo medio, artefacto docs/validation/GRABADOR-SIN-BUCLE.md, tramo 'Carril: guardias y deuda', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-07 para trabajo/grabador-sin-bucle, estadiada».
> - **Las tres comprobaciones del contrato:**
>   - `uv run botsito state check` da «OK: rama 'trabajo/grabador-sin-bucle' …» y sale con 0.
>   - `uv run pytest tests/contract/test_grabar_ticks_ftmo.py tests/unit/test_leer_ordenes_f17.py -q` sale con 0. Pasan 83 tests (72 + 11 puntos): 53 de contrato y 30 del lector, como dice el informe.
>   - `make check` no lo ejecuté (escribe). Su evidencia está en `make-check.log`, del 7 dic a las 20:47: `4086 passed, 6 xfailed in 1322.06s`, la línea `SELLO: make check en verde sobre el arbol de997eb4d09fd16f9f59a7ae81e1e831428df138` y `PICO DE MEMORIA de make check: 580 MiB`. Ese árbol es el de HEAD: `git rev-parse HEAD^{tree}` da `de997eb4…`. No ejecuté `git write-tree`.
> - **Trailers `Fuente:`.** No aplican: ningún commit toca `knowledge/spec` ni `knowledge/cases`.
> - **Rutas protegidas.** `git diff --name-status main...HEAD -- knowledge/ data/manifests/ docs/adr/ docs/plan/ .claude/ mql5/ src/ CLAUDE.md` sale vacío. Por tanto el holdout no se toca, ni hay regímenes de cambio, ambigüedades, ADR ni sitios con `cita` afectados. Tampoco hay items de evidencia nuevos (eje a, punto 10).
> - **Lectura de `D:`.** Está declarada en la segunda fila del 2026-12-07 de `HOLDOUT-EXPOSICIONES.md`. No hay lecturas de fotogramas, libros ni transcripciones.
> - **Ficheros que solo crecen.** `HOLDOUT-EXPOSICIONES.md` solo gana filas (4+/0−) y `docs/state/HISTORIA.md` también (182+/0−, el `# Archivo 102` en la línea 26203).
> - **Tamaño de `PROJECT_STATE.md`.** Pesa 24.307 bytes tras la apertura (`git cat-file -s 5e2083a2:PROJECT_STATE.md`), por debajo del límite de 24.800.
> - **Cifras.** Ninguna cifra de negocio en `src`. Los `#define` del `.mq5` son los que manda el encargo.
> - **Informe.** Existe y acaba en `## Estado` (EN CURSO).
> - **Ensayos.** El ensayo del borrador (desviación 3) solo corrió un test que lee texto; ningún script que escribe se ensayó sobre copias.
> - **Citas del informe contrastadas con su fuente (todas correctas):**
>   - `scripts/leer_ordenes_f17.py:486-502`, `:494`, `:496`, `:498`, `:500-501` de `main`;
>   - `PROJECT_STATE.md:159`, el texto de la línea de Technical Debt;
>   - `docs/encargos/trabajo-rejilla-h4-servidor.md:28` («vence hacia el 2026-12-17»);
>   - `docs/validation/EA-CONEXION.md:40`, la carpeta `D0E8209F…`;
>   - `compilar.py:134-147`, `:212`, `:243`, `:341`, `:350-352` e `instalar_herramienta`, que instala en `MQL5/Scripts/Botsito`;
>   - las líneas de `main` del fuente 1.0 que cita la 0.0 (`:29`, `:32`, `:62`, `:134-141`, `:139`, `:146-151`, `:155`, `:157-167`, `:196`, `:250-252`, `:259`, `:275`, `:322-323`);
>   - las cuentas de la 0.0 #11 (70 bytes; 1.054,8 millones de líneas; 0,54 GB) y de la 0.1 (24 + 3.132 × 36 = 112.776);
>   - el sha256 de «Para Aleks» (`28b1f2b9…b079`), igual con `git show HEAD:… | sha256sum` y con `sha256sum` del fichero.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 4 importa, 3 menor. Requisitos: 41 hechos, 2 hechos de otra forma (declarados), 2 parciales, 3 no hechos (pendientes de la entrega).
>
> **El alcance que fija el encargo para el revisor (los cinco puntos):**
> 1. **El cursor avanza siempre, o el bucle duerme.** No queda ningún camino del bucle que procese un tick sin mover el cursor, ni que gire sin dormir.
>    - `ProcesarTick` mueve `g_ultimo` y `g_repetidos` lo primero y sin condición (`:309-315`). Los ticks tarde también lo mueven, antes del `return true` (`:317-327`).
>    - Una vuelta con `n < LOTE_TICKS` o con `n == -1` duerme (`:637-638`). Una vuelta con un lote lleno y nada procesado termina (`:631-635`).
>    - Cada fallo de `AnotarTarde` o de `ProcesarTick` hace `break` (`:609-621`).
>    - `ReverificarPendientes` siempre termina: cada vuelta quita una hora (`:464-472`).
> 2. **Nada escribe por tick en el control.**
>    - `Control(` no aparece en `ProcesarTick`, `Escribir` ni `Linea`.
>    - `ProcesarTick` solo llega al control a través de `CerrarHora`, una vez por cambio de hora (`:329-337`).
>    - `AnotarTarde` escribe una línea y pone el contador a 0 (`:343-352`). El bucle solo la llama cuando el tick es de otra hora (`:609`).
>    - `g_control` solo aparece en `Control` y `OnStart` (líneas 124, 129, 530-536, 659-660).
> 3. **La reverificación no toca la hora en curso.**
>    - `Reverificar` (`:408-457`) y `ReverificarPendientes` (`:461-474`) no tocan `g_part`, `g_hora` ni `g_en_hora`, ni llaman a `AbrirHora`, `Escribir` o `CerrarHora`. Lo que llaman (`PedirHora`, `QuitarPendiente`, `DiscoSuficiente`, `Control`, `EscribirTexto`, `Linea`, `Fallar`) tampoco.
>    - La hora que se reverifica es siempre anterior a `g_hora`. Está pendiente y es menor que la hora del cursor, y la del cursor nunca pasa de `g_hora`: si `AbrirHora` falla, se sale antes de `ReverificarPendientes`.
>    - Nunca pisa con menos ticks: `if(n <= vivos) return Control(..., "no se pisa")` va antes del `FileOpen` (`:417-418`).
> 4. **Todo fallo de escritura o de apertura para el bucle con Alert.**
>    - Fallan con `Fallar` y devuelven false: `EscribirTexto` (`:109-118`), el tope de líneas de `Control` (`:126-127`), el disco (`:165-171`) y el `FileOpen` y la cabecera de `AbrirHora` (`:283-288`).
>    - También `FileClose` y `FileMove` en `CerrarHora` (`:241-267`) y en `Reverificar` (`:439-455`), y `ArrayResize` (`:197`, `:213`).
>    - Los `Control` cuyo resultado no se mira (cabecera, `BorrarPartes`, ramas de error de `Reverificar`) dejan `g_fallo` puesto, y el bucle lo mira al empezar cada vuelta (`:588-589`).
>    - Al salir: `Alert`, `Print` y la línea `fallo` (`:651-657`).
> 5. **Sin trading.** El grep de `Order|Position|Trade|Deal|History|CTrade|#include` solo encuentra lecturas: `AccountInfo*`, `SymbolSelect`, `SymbolInfoInteger` y `TimeTradeServer`. `llamadas_de_trading` sale vacío (el test pasa).
>
> **Las reglas nuevas del test:**
> - Las 27 reglas de `problemas_11` tienen cada una al menos una mutación: hay 33 entradas nuevas y las conté una por una.
> - Ninguna regla de `main` se debilita. `git diff main...HEAD` del test solo quita tres líneas: dos de docstring y una de import, que se amplía con `compacto`. Las 18 entradas de `main` siguen; los 16 literales se exigen una vez (`assert src.count(viejo) == 1`, `:540`).
>
> **El lector (D8).** Solo cambia `controles_del_grabador` (`scripts/leer_ordenes_f17.py:506-512`). Los cinco tests sintéticos cubren los cinco casos del encargo. Nada más del lector lee claves del control salvo `digits`, que la 1.1 conserva (`_digitos`, `:648-652`).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Abrir con `abrir-rama`: encargo, contrato y Archivo de PROJECT_STATE | Hecho | 5e2083a2; `HISTORIA.md:26203` |
> | 2 | Base comprobada con git | Hecho | informe:15-25 |
> | 3 | PROJECT_STATE ≤ 24.800 bytes tras abrir | Hecho | 24.307 bytes |
> | 4 | El contrato del encargo | Hecho | `contrato.yaml:1-30` frente a encargo:15-44 |
> | 5 | QUÉ NO CAMBIA: solo lee, DEMO, EURUSD, F17G_, `.part` y renombrado, 72 h, `ahora` de TimeCurrent | Hecho | mq5:178, :45-46, :283/:252/:447, :52, :556 |
> | 6 | Formato del CSV y patrón del nombre del control | Hecho | mq5:286, :434, :528 |
> | 7 | No se tocan el EA, `mql5/`, `src/`, ADR ni `docs/plan` | Hecho | name-status vacío |
> | 8 | No se lee dato grabado ni MetaTrader; no se ejecuta `compilar.py` | Hecho (declarado) | informe:13, :504-505 |
> | 9 | El incidente, copiado como relatado | Hecho | `diff` encargo:58-65 frente a informe:31-38: iguales |
> | 10 | Excepción de lectura de `D:`: nada copiado al repo; fila de HOLDOUT | Parcial | b1 |
> | 11 | El auditor lee solo su lista | Hecho de otra forma, declarado | informe:212-215, HOLDOUT (fila 2) |
> | 12 | 0.0: las once afirmaciones | Hecho | informe:56-68 |
> | 13 | 0.0: el mecanismo M1-M3 | Hecho | informe:72-76 |
> | 14 | 0.1 | Hecho | informe:109-159 |
> | 15 | 0.2: inventario | Hecho | informe:161-184; mi `git grep` en `main` no encuentra nada más |
> | 16 | Fase 0: un commit con make check, sin PARADA | Hecho | 139ef803 |
> | 17 | D1 | Hecho | mq5:293-315, :579 |
> | 18 | D2 | Hecho | mq5:58-66, :277-289, :317 |
> | 19 | D3 | Hecho | mq5:316-327, :343-352, :609, :647 |
> | 20 | D4; FILE_REWRITE confirmado en la documentación, o FileDelete | Hecho. FILE_REWRITE sin FileDelete: de otra forma, declarado (decisión 1) | mq5:220-229, :268-269, :408-474, :627 |
> | 21 | D5a | Hecho | mq5:109-118; un solo FileWriteString |
> | 22 | D5b | Hecho | mq5:98-104, :588-589, :609-635, :651-657 |
> | 23 | D5c | Hecho | mq5:54, :126-127 |
> | 24 | D5d | Hecho | mq5:56, :165-171, :280, :419 |
> | 25 | D5e | Hecho de otra forma (declarado, mal descrito) | ver a1 |
> | 26 | D6 | Hecho | mq5:527 |
> | 27 | D7 | Hecho | mq5:41, :44 |
> | 28 | F1: reglas nuevas, cada una con su mutación (seis viñetas) | Hecho | test:169-278, :379-536 |
> | 29 | F1: las reglas de hoy, sin debilitar | Hecho | diff (solo añade) |
> | 30 | F1: las reglas nuevas, sobre el fuente de `main` | Hecho | informe:332-368 |
> | 31 | F1: un commit con make check | Hecho | a67828eb |
> | 32 | F2: D8 y sus cinco tests | Hecho | `test_leer_ordenes_f17.py:408-493` |
> | 33 | F2: el runbook (1.1, claves, comprobación diaria, suspensión, instalación con `--salida`) | Hecho | diff de `F17-ORDENES.md` |
> | 34 | F2: `tools/mql5/README.md` y `data/manifests/README.md` | Hecho; manifests sin cambio, justificado | informe:405-409 |
> | 35 | F2: un commit con make check | Hecho | 234601cd; SELLO = HEAD^{tree} |
> | 36 | D9 y D10 a «Para la orden de cierre» | Hecho | informe:544-552 |
> | 37 | Informe: incidente, 0.0, inventario, lo hecho, tabla de reglas, desviaciones, lo no medido | Hecho | informe:27-500 |
> | 38 | «Para Aleks» | Hecho | informe:502-536 |
> | 39 | «Para la orden de cierre» | Hecho (herencia incompleta: b2, b3) | informe:538-592 |
> | 40 | Filas de HOLDOUT del día (auditor ADR-0099 §8 y excepción) | Hecho | fila de las 18:15 |
> | 41 | Uso del plan: «no medido» | Hecho | informe:594-596 |
> | 42 | Añadido: copiado tal cual en el encargo y en el informe | Hecho | `diff` encargo:142-154 frente a informe:416-428: iguales |
> | 43 | Añadido: fila de HOLDOUT sin fechas, ids ni cifras, en el commit siguiente de hoy | Hecho | fila de las 20:22; 234601cd |
> | 44 | Añadido: una línea más para la orden de cierre | Hecho | informe:587-592 |
> | 45 | Entrega: push a `fix/` y CI de Linux | No hecho (pendiente) | informe:600 |
> | 46 | «El encargo, punto por punto» | No hecho | b4 |
> | 47 | Revisor con su alcance, y su informe pegado | Parcial (este informe) | — |
> | 48 | Frase final | No hecho (pendiente) | — |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | **Los tests del lector llevan tres `time_msc` que muy probablemente salen de la carpeta del incidente.** El encargo dice que de esa carpeta «no se copia nada al repo». Los tres valores casan al segundo con los extremos medidos en `D:`: [retirado: b1]; [retirado: b1]; [retirado: b1]. Además traen milisegundos que no están ni en el informe ni en el encargo. La segunda fila de HOLDOUT del día dice que al repo solo van «recuentos, horas del servidor y el build». Son tiempos, sin precios ni login. El arreglo es trivial: cambiarlos por valores sintéticos, o declarar de dónde salen. | `tests/unit/test_leer_ordenes_f17.py:421`, `:431`, `:440`, `:447`; informe:121, :150-151 (solo segundos); encargo:67; `git grep` de esos números: solo están en ese test |
> | b2 | importa | **Una hora `sin_reverificar_` se queda como esté al relanzar, y ni el informe ni el runbook lo dicen.** Si el script para con una hora cerrada por reloj aún pendiente, su `.csv` (quizá incompleto) se queda así. Al relanzar se rehace desde la hora siguiente al último `.csv`, y esa hora ya tiene `.csv`. Pasa lo mismo con una hora cuya reverificación falló («NO SE PUDO PISAR»). La línea existe en el control, pero la herencia para la rama de la lectura y el runbook solo nombran la clave. | mq5:477-493, :557-576, :648-650; informe:235-236, :567-583; runbook, punto 6 nuevo de «Cada vez: el grabador» |
> | b3 | importa | **Tras una desconexión larga, todas las horas recuperadas pasan por la reverificación, y el informe solo cuenta la hora 11.** Al ponerse al día, cada hora se abre con su primer lote de 2.000 ticks. Al final de ese lote, `TimeCurrent` va horas por delante, y la hora se cierra por reloj. El resto de sus ticks se cuentan como tarde, y la hora se reverifica y se pisa en la vuelta siguiente. Así que la recuperación de cada hora depende de FILE_REWRITE (supuesto 1, sin medir) y de que `CopyTicksRange` dé ya la hora entera segundos después de reconectar, y la reverificación es una sola. Esto último no está en «Lo que no se pudo medir». El informe (incidente de 1.1) solo describe la hora 11. El runbook no dice que tras una reconexión las líneas `ticks_tarde_` y «pisada» de cada hora son lo esperado. | mq5:624-625 (cierre por reloj tras cada lote), :317, :627, :631-638 (lote lleno con procesados > 0: no duerme); informe:276-281, :478-481 |
> | b4 | importa | **Falta «El encargo, punto por punto»**, que pide la skill `entregar-rama`. Además, el revisor se lanzó antes de la tabla y de la CI: la skill lo pone «con el informe ya terminado», tras el paso 7. Ya lo sabías; queda anotado. | informe sin esa sección (`## Estado`, :598-600); `.claude/skills/entregar-rama/SKILL.md:46-50` y `:86` |
> | b5 | menor | **Un fallo en la cabecera del control no impide `BorrarPartes` ni rehacer hasta 72 horas antes de parar.** El bucle no empieza, pero lo de antes sí corre. | mq5:536-576 (ninguna mirada a `g_fallo` antes de `:588`) |
> | b6 | menor | **`Reverificar` pierde el código de error de una escritura fallida.** El `ResetLastError()` de `:439` va antes de `FileClose`, así que el motivo de `:451-452` puede decir «error 0». | mq5:434-452 |
> | b7 | menor | **La regla «Reverificar no toca la hora en curso» solo mira el cuerpo de `Reverificar`.** No mira `ReverificarPendientes`, que nombra el alcance, ni `PedirHora`, que comparte con `RehacerHora`. Y `Control`, `AnotarTarde` y `DiscoSuficiente` no están en `QUE_FALLAN`. Hoy el código cumple, pero el contrato no lo garantiza para esas funciones. | `test_grabar_ticks_ftmo.py:38-50`, `:212-217` |
>
> ### Lo que no pude comprobar
> - **La carpeta `D:\f17-incidente-2026-12-07\`** (prohibida). No puedo confirmar de dónde salen los `time_msc` de b1, ni los recuentos y horas de la 0.1.
> - **Las citas de la documentación de MQL5** (informe:95-107): no tengo acceso web.
> - **Que la 1.1 compila con 0 errores y 0 avisos.** Está prohibido ejecutar MetaEditor, y D9 lo deja para Aleks.
> - **`make check`**: escribe, así que solo vale la evidencia de `make-check.log`. `git write-tree` no lo ejecuté; usé `HEAD^{tree}`, que sirve porque el árbol está limpio.
> - **Lo que solo está declarado:** que la sesión no abrió `libro.py:13-14` ni `test_guardia_claude.py`; las negativas de la guardia de la desviación 3; y que el encargo sea el prompt tal cual.
> - **La CI de `fix/grabador-sin-bucle`**: todavía no existe.
> - **Si la sesión pasa de medianoche**, hace falta la fila de HOLDOUT del 2026-12-08 antes del siguiente `make check`.
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 2. `uv run python scripts/contrato_rama.py`
> 3. `uv run pytest tests/contract/test_grabar_ticks_ftmo.py tests/unit/test_leer_ordenes_f17.py -q` (con `| tail -15`, y otra vez con `-p no:cacheprovider | grep`)
> 4. `uv run botsito state check`
> 5. `ls -la make-check.log`; `grep -nE "SELLO|PICO DE MEMORIA|passed|failed" make-check.log | tail -8`; `head -5 make-check.log`
> 6. `git rev-parse HEAD^{tree} 234601cd^{tree} a67828eb^{tree} 139ef803^{tree} 5e2083a2^{tree}`; `git log -1 --format='%ci' HEAD`
> 7. `git show main:tools/mql5/GrabarTicksFTMO.mq5 | cat -n`
> 8. `git diff main...HEAD --` del test de contrato; del lector y su test; de HOLDOUT, PROJECT_STATE y README; del runbook
> 9. `grep -nE` sobre el `.mq5`: trading, llaves dentro de textos, llamadas de fichero y cursor
> 10. `grep` de `compacto`, `sin_textos`, `sin_comentarios` y `llamadas_de_trading` en `test_capa_mt5.py`, y de `cuerpo_de` en `test_exportar_ticks_ftmo.py`
> 11. `git grep -n -e [retirado: b1] -e [retirado: b1] -e [retirado: b1] -e "[retirado: b1]"`; `git grep -n "1796" -- tests/unit/test_leer_ordenes_f17.py`
> 12. `git diff ... | grep -E '^-[^-]'`; `git diff --numstat main...HEAD`
> 13. `git show HEAD:tools/mql5/GrabarTicksFTMO.mq5 | sha256sum`; `sha256sum tools/mql5/GrabarTicksFTMO.mq5`; `git diff --name-status main...HEAD --` sobre las rutas protegidas; `git show main:scripts/leer_ordenes_f17.py | sed -n '484,512p'`
> 14. `grep` de las claves del control en `leer_ordenes_f17.py` y `leer_historial_f17.py`
> 15. `sed -n` de `PROJECT_STATE.md:159`, `trabajo-rejilla-h4-servidor.md:28` y `EA-CONEXION.md:40`, con dos `grep` de fechas (12-17/18)
> 16. `sed -n` de `compilar.py` (134-147, 210-214, 241-244, 336-353, 364-367); `grep` de su argparse y de `instalar_herramienta`; `git grep MetaEditor64.exe`
> 17. `git grep` del inventario en `main`
> 18. `diff` del añadido y del incidente entre el encargo y el informe
> 19. `git cat-file -s` de `PROJECT_STATE.md` (5e2083a2 y HEAD); `grep "^# Archivo 10[12]"` de HISTORIA
> 20. `git log --format='--- %h %s%n%b' main..HEAD`
> 21. `grep` y Read de `.claude/skills/entregar-rama/SKILL.md`; `grep -n` de líneas del test de contrato
>
> **Lo que leí fuera del diff de la rama:**
> - **Ficheros del proyecto:**
>   - `CLAUDE.md`, que venía en el contexto;
>   - el fuente 1.0 de `main` (`git show`);
>   - funciones de ayuda de `tests/contract/test_capa_mt5.py` (86-151) y de `tests/contract/test_exportar_ticks_ftmo.py` (43-68);
>   - partes sin cambios de `scripts/leer_ordenes_f17.py` (40-89, 635-658, y 484-512 de `main`);
>   - las líneas citadas de `src/botsito/mql5bridge/compilar.py` (134-160, 210-214, 241-244, 336-353, 364-367, 412-432);
>   - `PROJECT_STATE.md:159`;
>   - líneas sueltas de `docs/encargos/trabajo-rejilla-h4-servidor.md` (9, 28, 40, 44, 46, 77, 98) y de `docs/validation/EA-CONEXION.md` (38, 40, 79, 656);
>   - de `docs/state/HISTORIA.md`, la 24482 y dos cabeceras;
>   - `.claude/skills/entregar-rama/SKILL.md` (44-93);
>   - unas líneas de `make-check.log`;
>   - y, como contexto del diff de HOLDOUT, las tres filas del 2026-12-07 de `trabajo/kappa-una-particion`.
> - **Por un `git grep` demasiado ancho (el patrón «[retirado: b1]»), salieron por pantalla líneas de anexos commiteados en `main`.** La sesión debe declararlo en la fila de HOLDOUT del revisor:
>   - `docs/validation/anexos/F07-previos/v5_hotwords_cruda.jsonl`, líneas 5, 13, 15, 20 y 21: transcripción cruda de v5, que no está en cuarentena;
>   - una línea de `v5_hotwords_manifiesto_descartado.yaml.txt` (un sha);
>   - líneas de diagnóstico con precios y saldos de `docs/validation/anexos/MARGEN-LOTE/…` (2026-01-06), `PUNTO-USADO/…` (2026-04-27) y `RECORRIDA-CONSTRUCCION-2/cuenta-por-mes.txt` (2026-04-27, 2026-07-13 y 2026-07-14).
>
>   Son meses de desarrollo según `CLAUDE.md`; no lo comprobé con `casos_reservados`. No usé nada de eso.
> - **Lo que no abrí:** `D:\`, la carpeta de MetaTrader, datos grabados, `src/botsito/corpus/libro.py`, `tests/unit/test_guardia_claude.py`, `tests/unit/test_puerta_holdout.py`, `knowledge/cases/holdout/**`, `corpus/` y `data/`.
> - **El pytest de las comprobaciones.** Según la tercera fila de HOLDOUT del día, no lee velas.

## Lo que se hizo con los hallazgos del revisor

Todos se arreglan en el commit de la entrega, sin PARADA: ninguno cambia una decisión del encargo, y
los arreglos caben en sus rutas (el fuente del grabador y su test, el test del lector, el runbook y
este informe). Lo que se cambia en el fuente, sin compilar (D9: lo compila Aleks, «Para Aleks»).

| # | Gravedad | Qué se hizo | Dónde |
|---|---|---|---|
| a1 | importa | **Arreglado en el código, y el informe ya dice la verdad.** El `Sleep` va ahora ANTES de la parada del lote lleno: la vuelta que no procesó ningún tick duerme siempre, también la del lote lleno, que después para con `Fallar` (D5e al pie de la letra). Así el `\|\| procesados == 0` tiene efecto: sin él, esa vuelta para sin dormir. La regla de D5e mira también el orden (el `Sleep` antes que la parada), con una mutación más que devuelve el orden de F1. Las dos frases que señala el revisor llevan una nota: en F1 no eran ciertas | fuente, final del bucle de `OnStart`; test, regla de D5e y su mutación; «Decisiones menores» 3 y la tabla de F1 (D5e) |
| b1 | importa | **Arreglado.** Los tres `time_msc` y los dos recuentos de una línea `reverificada_` de ejemplo (de origen no comprobado) de los tests de D8 se cambian por valores sintéticos (`1000`…`1005`, `7` y `3`); los nombres de los controles se quedan, porque los da el encargo. Los valores que ya entraron en 234601cd siguen en el historial de la rama: no se reescribe (ni `rebase` ni `--amend`). Al pegar el informe del revisor, esos valores se retiran (arriba). Va también como desviación 7 | `tests/unit/test_leer_ordenes_f17.py` |
| b2 | importa | **Documentado; el código no cambia.** Una hora que acaba en `sin_reverificar_` o en «NO SE PUDO PISAR» se queda con su `.csv` de en vivo, que puede estar incompleto: al relanzar se rehace desde la hora siguiente al último `.csv`, y esa hora lo tiene. Lo dicen ahora el runbook (qué hacer si el control trae esas líneas) y la herencia para la rama de la lectura. Rehacerlas al relanzar pediría guardar la lista de pendientes entre ejecuciones: es más de lo que pide el encargo | runbook, «Cada vez: comprobar el grabador»; «Para la orden de cierre», 5 |
| b3 | importa | **Arreglado en el código.** El cierre por reloj se hace solo si el lote NO vino lleno: con el lote lleno el bucle se está poniendo al día tras una desconexión, y cada hora recuperada la cierra el primer tick de la siguiente, entera, sin ticks tarde ni reverificación. Queda por reloj la hora que se queda sin ticks con el cursor al día, o la que se cierra con un lote a medias tras reconectar si el terminal aún no tiene los ticks (eso sí se reverifica, y una sola vez: «Lo que no se pudo medir», 10). Regla nueva con su mutación | fuente, la condición de `CerrarHora(true)` del bucle; test, regla «una hora se cierra por reloj con el lote lleno» |
| b4 | importa | **Hecho y declarado.** «El encargo, punto por punto» va abajo. El revisor se lanzó antes de la tabla y de la CI, en paralelo con ella, al contrario del orden de la skill (`entregar-rama`, que lo pone con el informe ya terminado): desviación 8 | abajo; «Desviaciones», 8 |
| b5 | menor | **Arreglado.** Con un fallo en la cabecera del control ya no se borran partes ni se rehace ninguna hora: `if(g_fallo == "") BorrarPartes();` y el `for` de las horas atrasadas con `g_fallo == ""` en su condición. Regla nueva con dos mutaciones | fuente, `OnStart` antes del bucle; test |
| b6 | menor | **Arreglado.** `Reverificar` guarda el código de error al fallar (`fallo = GetLastError()` en cada escritura fallida, en `FileClose` y en `FileMove`) y el motivo lo usa; el `ResetLastError` de antes de `FileClose` ya no lo borra. Sin regla nueva: es el texto de un aviso | fuente, `Reverificar` |
| b7 | menor | **Arreglado en parte.** La regla «no toca la hora en curso» mira ahora `Reverificar`, `ReverificarPendientes` y `PedirHora` (`REVERIFICACION`), con una mutación para cada una nueva, y `PedirHora` entra en `MIRADAS` (D9), con su mutación. `DiscoSuficiente` entra en `QUE_FALLAN`, con su mutación. `Control` y `AnotarTarde` se quedan fuera A PROPÓSITO, con un comentario en el test: las líneas de la cabecera, las de «NO SE PUDO PISAR» y el `AnotarTarde()` de al terminar no miran lo que devuelven, y su fallo queda en `g_fallo` y sale con el aviso (desviación 5) | test, `QUE_FALLAN`, `MIRADAS`, `REVERIFICACION` |

**El fuente y el contrato, tras los arreglos.** El fuente pasa de 662 a 679 líneas, y su sha256 es
`bcd5c65cfcee685ff34db9c6dd008002b5a4deea2ca493ee848a22cc4387c3bb` («Para Aleks»). El test gana dos
reglas, amplía cuatro y suma ocho mutaciones: 29 reglas de la 1.1 y 41 mutaciones nuevas, que con las
18 entradas de `main` son 59 casos de `test_cada_regla_rompe_a_proposito`. Sobre la tabla de F1:

| # | Decisión | Lo que cambia en la regla | La mutación que la rompe |
|---|---|---|---|
| 0 | D9 | `MIRADAS` lleva también `PedirHora` (trece funciones) | `int PedirHora2(` |
| 12 | D4 | «no toca la hora en curso» mira `Reverificar`, `ReverificarPendientes` y `PedirHora` (b7) | además de la de F1: el cursor de `ReverificarPendientes` sacado de `g_hora + HORA_S`; y un `g_hora = hora;` en `PedirHora` |
| 16 | D5b | `QUE_FALLAN` lleva también `DiscoSuficiente` (b7) | además de las de F1: `DiscoSuficiente();` suelta en `AbrirHora` |
| 23 | D5e | además, el `Sleep` va antes que la parada del lote lleno (a1) | además de la de F1: la parada movida delante del `Sleep`, como en F1 |
| 27 | — (b3) | el cierre por reloj del bucle lleva `n < LOTE_TICKS` | sin `n < LOTE_TICKS &&` |
| 28 | D5b (b5) | `BorrarPartes()` y el `for` de las horas atrasadas, solo sin fallo | `BorrarPartes();` sin su `if`; y el `for` sin `g_fallo == "" &&` | `uv run pytest tests/contract/test_grabar_ticks_ftmo.py
tests/unit/test_leer_ordenes_f17.py -p no:cacheprovider`: **91 passed** (61 y 30). No hay funciones de
test nuevas: «Tests Currently Passing» sigue en 2405.

**La comparación con `main`, repetida** con el mismo método que en F1 (`git worktree add --detach
C:/cm/gsb-main main`, el test de la rama copiado dentro, `test_el_grabador_cumple_el_contrato` con
`-vvv`, y el worktree quitado con `git worktree remove --force` y `git worktree prune`): **34 líneas,
todas de `problemas_11`**, tres más que en F1: `no existe la funcion PedirHora`, `una hora se cierra por
reloj con el lote lleno` y `un fallo en la cabecera no impide borrar partes o rehacer horas`. Las reglas
de la reverificación sobre `ReverificarPendientes` y `PedirHora` no salen aparte porque en `main` esas
funciones no existen (lo dice la regla de D9). Ninguna regla de `main` falla allí. Después:
`git worktree list`, solo el repositorio; `git branch --list`, `main` y la rama; `git tag -l`, 193.

## Segunda pasada del revisor (2026-12-08)

El subagente `revisor`, con el alcance del añadido del 2026-12-08 (punto 2), sobre el fuente de 2069be61; lanzado hacia las 03:54 de la máquina, tardó unos 14 minutos. Pegado tal cual: no hubo que retirar nada (ningún valor de `D:`, ninguna fecha de día reservado, ningún login). Sus `mq5:N` son líneas del fuente de 2069be61, que no cambia; sus `informe:N`, líneas de este informe en 2069be61 (este paso las desplaza); sus `encargo:N`, del encargo.

> ## Informe del revisor · trabajo/grabador-sin-bucle · 2026-12-08 · segunda pasada (alcance acotado del consultor)
>
> Revisé `tools/mql5/GrabarTicksFTMO.mq5` de `2069be61`. Su sha256 es `bcd5c65c…c3bb` en el commit y en el árbol: lo comprobé con `sha256sum` de los dos. Las referencias `mq5:N` son líneas de ese fuente. No ejecuté ni compilé nada, y no abrí `D:`, la carpeta de MetaTrader ni datos grabados.
>
> **Resumen: 0 bloquea, 0 importa, 3 menor.** Dos de los menores están fuera del fuente (uno en el runbook y otro en el informe). Los cuatro puntos se cumplen.
>
> ### 1 · Los arreglos a1, b3, b5 y b6
>
> **a1. Veredicto: arregla su hallazgo y no introduce nada nuevo.**
> - El `Sleep` va ahora antes de la parada por lote lleno. Primero `if(n < LOTE_TICKS || procesados == 0) Sleep(PAUSA_MS);` (mq5:647-648) y después `if(n >= LOTE_TICKS && procesados == 0) { Fallar(...); break; }` (mq5:651-655).
> - La vuelta con lote lleno y nada procesado duerme por la segunda mitad de la condición, y después termina. El `|| procesados == 0` ya tiene efecto justo en ese caso: sin él, esa vuelta terminaría sin dormir.
> - Un lote lleno con `procesados > 0` sigue sin dormir, porque se está poniendo al día. Es lo que pide D5e: «una iteración que no procesa ningún tick siempre duerme» (encargo:84).
> - Antes del `Sleep` corren el cierre por reloj, que con `n == LOTE_TICKS` no actúa (mq5:641), y `ReverificarPendientes` (mq5:644). Lo único que cambia es que la parada llega 1 s más tarde.
>
> **b3. Veredicto: arregla su hallazgo y no deja ninguna hora abierta (punto 2).**
> - El único `CerrarHora(true)` del fuente está en mq5:641, y ahora lleva `n < LOTE_TICKS`.
> - Con el lote lleno, cada hora recuperada la cierra `ProcesarTick` al llegar el primer tick de la hora siguiente, con `CerrarHora(false)` (mq5:329-331). Ese cierre no la deja pendiente: solo el cierre por reloj llama a `Pendiente` (mq5:268-270). Así que no hay ticks tarde ni reverificación.
> - Sigue habiendo cierre por reloj cuando el lote viene a medias, también con `n = -1`. Son dos casos:
>   - la hora callada con el cursor al día;
>   - el lote a medias tras reconectar. Es el caso 10 de «Lo que no se pudo medir» (informe:517-523), declarado.
> - Las horas sin ticks que el cursor salta mientras se pone al día (`Saltadas`, mq5:220-229) se reverifican al final de esa misma vuelta (mq5:644), como pide D4.
>
> **b5. Veredicto: arregla su hallazgo y no introduce nada nuevo.**
> - `if(g_fallo == "") BorrarPartes();` (mq5:569-570), y `g_fallo == "" &&` en la condición del `for` de las horas atrasadas (mq5:589).
> - Un fallo anterior impide rehacer y el bucle no empieza (mq5:603-604). Vale para un fallo en cualquiera de estos sitios:
>   - la cabecera del control (mq5:549-550);
>   - las líneas de cabecera (mq5:553-566);
>   - el `Control` de `BorrarPartes` (mq5:518);
>   - las líneas `inicio` y `hueco_largo` (mq5:576-588).
> - Tras un fallo solo siguen dos cosas:
>   - `SiguienteAlUltimo` (mq5:572), que solo lista;
>   - los `Control` de mq5:576-588, que intentan escribir. No cambian el motivo, porque `Fallar` guarda el primero (mq5:101-102).
>
>   No se borra, abre ni renombra ningún fichero.
> - No es hallazgo: si falla el propio `Control` de `BorrarPartes` (mq5:518), el bucle de mq5:515-520 sigue borrando los demás `.part` sin anotarlos. Son los mismos que borraría el siguiente relanzado.
>
> **b6. Veredicto: arregla su hallazgo y no introduce nada nuevo.**
> - `int fallo = 0;` (mq5:435) guarda el código de error al fallar, en cuatro sitios:
>   - la cabecera (mq5:439);
>   - un tick (mq5:445);
>   - `FileClose`, solo si todo se había escrito entero (mq5:449-453);
>   - `FileMove` (mq5:459-460).
> - El motivo usa ese código (mq5:464-465), y el `ResetLastError` de mq5:447 ya no lo borra. El `entero &&` de mq5:449 conserva el primer error (el de la escritura) frente al de `FileClose`.
> - El nombre local `fallo` no choca ni con `g_fallo` ni con la clave `"fallo"` del control.
> - Hay dos supuestos. Los dos solo afectan al número del aviso, no a que el grabador se pare:
>   - mq5:449 y mq5:452 leen `GetLastError()` dos veces, así que dan por hecho que leerlo no lo pone a cero (va en «Lo que no pude comprobar»).
>   - Si `FileWriteString` escribe de menos sin dejar error, el aviso dirá «error 0». Pasa igual en `AbrirHora` (mq5:287-288) y en `Escribir` (mq5:297-298).
>
> ### 2 · Con el lote lleno no se cierra por reloj, y ninguna hora queda abierta para siempre
>
> **Veredicto: se cumple.** Una hora `HORA_ABIERTA` solo sale de ese estado por tres caminos:
> - **(i)** Llega un tick de una hora posterior, y `CerrarHora(false)` la cierra (mq5:329-331).
> - **(ii)** Se cierra por reloj: el lote no vino lleno y `TimeCurrent() >= g_hora + HORA_S + 60` (mq5:641).
> - **(iii)** Termina el bucle, por un `break` o por `IsStopped`. El `.part` se cierra sin renombrar (mq5:658-662). Al relanzar, `BorrarPartes` lo borra (mq5:509-522) y la hora se rehace del servidor desde la siguiente al último `.csv` (mq5:490-506 y 589-591), dentro de `MAX_HORAS_REHACER` (mq5:578-586).
>
> Para que una hora quedara abierta para siempre tendrían que fallar los tres caminos a la vez, y no pueden:
> - **Lote lleno en todas las vueltas.**
>   - Con `procesados > 0`, cada tick procesado mueve `g_ultimo` o `g_repetidos` (mq5:309-315). Los ticks hasta ahora son finitos, así que acaba llegando un lote a medias.
>   - Con `procesados == 0`, la vuelta duerme y llama a `Fallar` (mq5:647-655), y se pasa a (iii).
>   - No hay un tercer caso.
> - **Lote a medias, sin tick de una hora posterior y con `TimeCurrent` quieto.**
>   - `TimeCurrent` es «the last known server time, time of the last quote receipt for one of the symbols selected in the "Market Watch" window» (informe:104).
>   - Solo se queda quieto si no llega ninguna cotización de ningún símbolo de Observación del mercado: con el mercado cerrado o con el terminal desconectado.
>   - Eso termina con la primera cotización, que lleva a (ii), o a (i) si es un tick de EURUSD de una hora posterior. O termina al parar el script, que es (iii).
>
> **Fin de semana.**
> - La última hora del viernes queda abierta. El lote viene a medias, pero `TimeCurrent` se para en la última cotización, que es anterior a `g_hora + HORA_S + 60`.
> - Si otro símbolo de Observación del mercado cotiza en el fin de semana, esa hora se cierra por reloj y queda pendiente con sus ticks en vivo (mq5:268-269). No se reverifica hasta el lunes, porque no es anterior al cursor (mq5:477).
> - Durante el fin de semana, cada vuelta recibe solo los `ya` del cursor y los salta (mq5:615-618). Después duerme 1 s (mq5:647-648) y no escribe nada.
> - Con el primer tick del lunes pasa esto:
>   - `CerrarHora(false)` cierra la hora del viernes, o no hace nada si ya se cerró por reloj (mq5:239-240);
>   - `Saltadas` apunta como pendientes las 48 horas de sábado y domingo, con 0 ticks;
>   - se abre la hora del lunes;
>   - al final de la vuelta se reverifican 48 horas, o 49 si la del viernes se cerró por reloj.
>
> **Desconexión.**
> - Es como el fin de semana: `TimeCurrent` se queda quieto. `CopyTicks` da los `ya`, 0 o -1. Con -1 el `for` no gira (mq5:612) y la vuelta duerme (mq5:647-648).
> - La hora sigue abierta mientras dura la desconexión, que es lo que busca b3.
> - Al reconectar hay dos posibilidades:
>   - Llegan lotes llenos. El bucle se pone al día sin cerrar por reloj (mq5:641), y cada hora la cierra el primer tick de la siguiente (mq5:329-331).
>   - Llega un lote a medias con `TimeCurrent` ya adelantado. La hora se cierra por reloj con lo que haya y los ticks tarde se cuentan (mq5:317-327). Se reverifica una vez cuando el cursor la deja atrás (mq5:477). Es el caso 10, declarado.
>
> **Mercado parado con el lote lleno en la última vuelta.**
> - Esa vuelta (`n == LOTE_TICKS` y `procesados > 0`) ni cierra por reloj ni duerme (mq5:641 y 647).
> - La siguiente pide desde el cursor y solo recibe los `ya`, que ya estaban procesados (mq5:615-618). Así que `n = ya < LOTE_TICKS` y `procesados = 0`: duerme, y el cierre por reloj vuelve a estar permitido. Desde ahí es el caso del fin de semana o el de la desconexión.
> - Solo con `ya >= LOTE_TICKS` (2.000 ticks del mismo milisegundo) seguiría el lote lleno sin avance, y eso termina en `Fallar` (mq5:651-655).
>
> **Una observación, que no es hallazgo del fuente porque es el perímetro de D4 (encargo:78).**
> - Una hora cerrada por tick, el camino (i), no se reverifica nunca (mq5:268-270).
> - La documentación permite que, al reconectar, `CopyTicks` devuelva «available ticks by timeout» y siga sincronizando (informe:106).
> - Si eso significa que da los ticks nuevos sin los del hueco, la hora que estaba abierta al desconectarse se cerraría como «grabada», incompleta y sin reverificar.
> - Los arreglos no lo introducen: b3 solo toca el cierre por reloj. Va en «Lo que no pude comprobar».
>
> ### 3 · `ReverificarPendientes`
>
> **a) No puede tocar la hora en curso. Veredicto: se cumple.**
> - `Reverificar` (mq5:408-470), `ReverificarPendientes` (mq5:474-487) y `PedirHora` (mq5:356-372) no escriben ninguna de estas variables: `g_part`, `g_hora`, `g_en_hora`, `g_estado`, `g_ultimo`, `g_repetidos` ni `g_tarde_*`.
>   - Del estado del bucle solo leen `g_ultimo` (mq5:476).
>   - Lo comprobé con un `grep` sobre mq5:354-487. Los `AbrirHora`, `Escribir` y `CerrarHora` que aparecen en ese tramo son de `RehacerHora` (mq5:396-401), y ninguna de las tres funciones la llama.
> - Escriben en su handle local `h` y en el `.part` y el `.csv` de la hora que reverifican (mq5:413 y 426-458). `Control` y `Fallar` solo tocan `g_control`, `g_lineas` y `g_fallo`.
> - **Nunca reverifica la hora abierta.** Solo reverifica `g_pend_hora[0] < cursor` (mq5:477), donde el cursor es la hora de `g_ultimo` (mq5:476). El cursor no pasa nunca de `g_hora`:
>   - un tick que no es tarde abre `g_hora` o cae en ella (mq5:329-338);
>   - un tick tarde es de `g_hora` o de una hora anterior (mq5:317).
> - El cursor solo va por delante de `g_hora` antes del primer tick (mq5:594-597). En ese momento la lista está vacía: solo la llenan `CerrarHora(true)` (mq5:269) y `Saltadas` (mq5:226), y las dos corren dentro del bucle.
> - Si `ProcesarTick` mueve el cursor a una hora nueva y después falla, la vuelta hace `break` antes de llegar a mq5:644 (mq5:629-636).
> - Por tanto, la hora reverificada es anterior al cursor, y el cursor no pasa de `g_hora`.
> - La lista va en orden. mq5:269 añade `g_hora`, y `Saltadas` empieza en `g_hora + HORA_S` (mq5:222-225). Cada hora sale de la lista antes de reverificarla (mq5:479-484), así que se reverifica una sola vez.
>
> **b) Solo tarda lo que tarda en pedir las horas. Veredicto: se cumple, con un matiz.**
> - Por cada hora pendiente hace esto:
>   - `QuitarPendiente`, que solo mueve memoria (mq5:205-216);
>   - `PedirHora`: como mucho `INTENTOS` llamadas a `CopyTicksRange` y otras tantas pausas de `PAUSA_MS` (mq5:360-368);
>   - una línea del control (mq5:417-418). Si pisa, antes escribe los `n` ticks, cierra el fichero y lo renombra (mq5:425-469).
> - No hay ningún otro `Sleep`, ni reintentos más allá de `INTENTOS`, ni vuelta atrás.
> - El matiz: cuando pisa, además de pedir la hora la escribe. Es escritura local y proporcional a sus ticks. Una hora de fin de semana nunca pisa, porque `n ≤ 0 = vivos`.
> - El `while` procesa de una vez todas las pendientes anteriores al cursor. `IsStopped` se mira solo entre una hora y la siguiente (mq5:477); `PedirHora` no lo mira.
>
> **c) Cuánto tarda un lunes.**
> - Las 48 horas tienen `vivos = 0` (mq5:226) y todas acaban en «no se pisa» (mq5:417-418).
> - Todo el coste es el de `PedirHora`, con `INTENTOS = 3` (mq5:48) y `PAUSA_MS = 1000` (mq5:47).
> - En el peor caso también hay pausa después del tercer intento (mq5:367).
>
> | | Por hora | Las 48 horas |
> |---|---|---|
> | Del fuente, mejor caso (el primer intento da `n >= 0` y error 0, mq5:365-366) | 1 llamada, 0 s de pausa | 48 llamadas, 0 s |
> | Del fuente, peor caso (tres intentos fallidos) | 3 llamadas, 3 s | 144 llamadas, **144 s = 2 min 24 s** |
> | Con una espera W de la plataforma por llamada | peor caso: 3 × (W + 1 s) | peor caso: 144 × (W + 1 s); mejor caso: 48 × W |
> | Con W = 45 s (hipótesis) | peor caso: 138 s | peor caso: **6.624 s = 1 h 50 min 24 s**; mejor caso: 2.160 s = 36 min |
>
> - **De dónde salen los 45 s.**
>   - Es lo que la documentación dice de `CopyTicks`: «can wait for the result for 45 seconds in Expert Advisors and scripts» (docs/validation/F17-ORDENES.md:161).
>   - De `CopyTicksRange`, la documentación leída no dice cuánto espera ni si un script espera (docs/validation/F17-ORDENES.md:160, columna «lo que no dice»), y sigue sin medir (docs/runbooks/F17-ORDENES.md:106-107).
>   - Los 45 s son, por tanto, una analogía. El repositorio no da ningún techo para W.
> - **Variante de 49 horas.** Si la última hora del viernes se cerró por reloj, son 147 s según el fuente, y 6.762 s (1 h 52 min 42 s) con W = 45 s.
> - **Si cada hora cuesta 1 intento o 3** depende de lo que dé `CopyTicksRange` para una hora sin ticks: 0 con error 0, o -1 o un error. Tampoco está medido. Lo dirán las líneas `reverificada_` del primer lunes, cuya nota lleva `intentos` y `error` (mq5:415-416).
> - **Qué pasa durante la espera:**
>   - El bucle no pide ticks nuevos. La vuelta siguiente pide desde el mismo cursor (mq5:606-608).
>   - La hora del lunes sigue abierta, porque el cierre por reloj de esa vuelta ya se comprobó antes (mq5:641, antes de mq5:644).
>   - Después, los lotes llenos no la cierran por reloj (b3), y los lotes a medias traen el tick de la hora siguiente y la cierran por tick.
>   - No se pierde nada mientras el terminal tenga esos ticks. Es el mismo supuesto que tras una desconexión.
> - **Si se para el script durante una `PedirHora` que falla.** Responde después de las pausas que queden: 3 s si `Sleep` no se corta al pedir parar, algo que el repositorio no dice. Hay que sumar hasta tres esperas W. La documentación da 3 s antes de terminarlo desde fuera (docs/validation/F17-ORDENES.md:172). Es el hallazgo m3.
>
> ### 4 · Todo fallo termina el bucle
>
> **Veredicto: se cumple.** `Fallar` es la única función que escribe `g_fallo` (mq5:99-104): guarda el primer motivo y devuelve `false`. Dos cosas lo garantizan:
> 1. Todos los llamadores miran lo que devuelve cada función que puede fallar.
>    - Los sitios de llamada son mq5:129, 226, 269, 280, 286, 296, 331, 333, 335, 338, 396, 399, 401, 419, 436, 442, 481, 483, 549, 590, 624, 629, 641 y 644.
>    - La única llamada que no se mira, mq5:664, va después del bucle.
>    - Dentro del bucle, el `false` sube hasta un `break` (mq5:627, 632, 636, 642, 645 o 654).
> 2. El bucle mira `g_fallo` al empezar cada vuelta (mq5:603-604), y el rehacer del arranque lo mira en su condición (mq5:589). Así, un fallo cuyo resultado no se mira tampoco deja pasar otra vuelta.
>
> | Dónde se apunta el fallo | Línea del `Fallar` | Cómo termina |
> |---|---|---|
> | Cabecera del control | 549-550 | No borra partes (569), no rehace (589) y el bucle no empieza (603-604) |
> | Líneas de cabecera, `BorrarPartes`, `inicio` y `hueco_largo` | dentro de `Control`: 125, 127 y 130 | No se miran; lo paran 589 y 603-604 |
> | `RehacerHora`: sus `Control` (388-393), `AbrirHora` (disco 170, `FileOpen` 285, cabecera 287), `Escribir` (297) y `CerrarHora` (261-267) | las citadas | `break` en 590-591; después, 603-604 |
> | `AnotarTarde` (349) | dentro de `Control` | 624-627 y 635-636 |
> | `ProcesarTick`: `CerrarHora(false)` (261-267), `Saltadas` y `Pendiente` (198), `AbrirHora` (170, 285, 287) y `Escribir` (297) | las citadas | 629-632 y 635-636 |
> | Cierre por reloj: `CerrarHora(true)` (261-267, y `Pendiente` en 198) | las citadas | 641-642 |
> | `ReverificarPendientes`: `QuitarPendiente` (214); y en `Reverificar`, `Control` (418, 469), poco disco (419-423 → 170), `FileOpen` (427-431) y escritura, cierre o renombrado (462-467) | las citadas | 644-645 |
> | Lote lleno sin avance | 653 | 654 |
> | Después del bucle: `AnotarTarde` (664), `sin_reverificar_` (665-667), `fallo` (673) y `terminado` (675) | dentro de `Control` | Ya no hay bucle; el motivo no cambia (101) |
>
> - **La línea `fallo`** se escribe una sola vez, después del bucle, junto con `Alert` y `Print` (mq5:668-674). Se escribe solo si se puede, como pide D5b (encargo:81: «línea de control si se puede»).
>   - Si la causa es el tope del control, `Control` la rechaza (mq5:126-127), y con ella `sin_reverificar_` y `terminado`. Solo quedan `Alert` y `Print`. Es el hallazgo m1, en el runbook.
> - **Lo que también se apunta pero no es un fallo**, y por diseño no para el bucle:
>   - `HUECO` y `mercado_cerrado` de `RehacerHora` (mq5:387-395);
>   - el error y los intentos de `PedirHora` en las líneas `reverificada_` (mq5:415-418);
>   - un `CopyTicks` que devuelve -1 en el bucle no se apunta ni para: la vuelta duerme (mq5:608 y 647-648).
>
> ### Hallazgos
>
> | id | Gravedad | Qué pasa | Evidencia |
> |---|---|---|---|
> | — | bloquea | Ninguno. | — |
> | — | importa | Ninguno. | — |
> | m1 | menor | **En el runbook, no en el fuente.** El runbook incluye «el control con 20.000 líneas» entre los fallos y dice que «el control lo apunta en `fallo`». Pero con el tope alcanzado `Control` no escribe ninguna línea más: ni `fallo`, ni `sin_reverificar_`, ni `terminado`, y el motivo solo sale en `Alert` y `Print`. El fuente cumple D5b («si se puede»); es la frase del runbook la que promete de más. | docs/runbooks/F17-ORDENES.md:97-100; mq5:126-127 y 665-675; encargo:81 |
> | m2 | menor | **En el informe, no en el fuente.** El caso 7 da para el lunes «unos 2,4 minutos». Esa cifra cuenta solo las 144 pausas de 1 s. Faltan las 144 llamadas a `CopyTicksRange`, cuya espera no está documentada ni medida: con los 45 s de `CopyTicks` como hipótesis serían 1 h 50 min 24 s (punto 3c). El título del caso nombra la incógnita, pero la cifra se lee como el total. | informe:511-513; docs/validation/F17-ORDENES.md:160-161; docs/runbooks/F17-ORDENES.md:106-107 |
> | m3 | menor | **Parar el script a mano mientras corre una `PedirHora` que falla puede pasar de los 3 s de gracia.** `IsStopped` solo se mira entre una hora y la siguiente, y `PedirHora` hace hasta 3 pausas de 1 s más hasta 3 esperas de la plataforma. Si el terminal lo termina desde fuera, no se escriben las `sin_reverificar_` que quedaban, ni `fallo`, ni `terminado`, y la comprobación diaria del runbook («ninguna línea `sin_reverificar_`») no ve esas horas. Depende de si `Sleep` se corta al pedir parar, algo que el repositorio no dice. Pesa poco: las horas saltadas sin `.csv` se rehacen al relanzar, y solo se pierde la señal de una hora cerrada por reloj que estuviera pendiente en ese momento. Al rehacer las horas del arranque ya pasaba en la 1.0, pero dentro del bucle es nuevo en la 1.1. | mq5:360-368, 477 y 658-676; docs/validation/F17-ORDENES.md:172; docs/runbooks/F17-ORDENES.md:145 y 179 |
>
> ### Lo que no pude comprobar
> - **La espera W de `CopyTicksRange` en un script**, y qué devuelve para una hora sin ticks (0 o -1, y con qué error). Son los dos datos que deciden la cifra del punto 3c. No los mide nada del repositorio. Las líneas `reverificada_` del primer lunes darán los intentos y el error, no el tiempo.
> - **Si `Sleep` vuelve antes al pedir parar el script** (m3). La documentación de MQL5 recogida en el repositorio no lo cita.
> - **Que `GetLastError()` no pone el error a cero al leerlo** (b6, mq5:449 y 452). Si lo pusiera a cero, solo el número del aviso saldría 0.
> - **Si `CopyTicks`, tras reconectar, puede dar los ticks nuevos sin los del hueco** (la observación del punto 2).
> - **Qué símbolos tiene Aleks en Observación del mercado.** De eso depende que la última hora del viernes se cierre por reloj (49 reverificadas el lunes) o con el primer tick del lunes (48).
> - **La compilación, la instalación y el comportamiento en la demo.** No ejecuté `compilar.py` ni MetaEditor, y no abrí la carpeta de MetaTrader, `D:` ni datos grabados.
> - **El test de contrato.** No lo ejecuté: el alcance es el fuente y solo leo.
>
> ### Lo que leí
> - `CLAUDE.md`, que venía en el contexto.
> - `tools/mql5/GrabarTicksFTMO.mq5` de `2069be61`, entero. La salida del comando 1 era demasiado larga: la herramienta la guardó en su fichero de resultados y la leí con Read.
> - `git diff 234601cd 2069be61` del mismo fuente.
> - De `docs/validation/GRABADOR-SIN-BUCLE.md` en `2069be61`:
>   - los títulos;
>   - las líneas 86-108, la tabla de MQL5;
>   - las líneas 217-333, las decisiones menores y F1;
>   - las líneas 442-525, «Desviaciones» y «Lo que no se pudo medir»;
>   - las líneas 699-960: el informe anterior, lo hecho con sus hallazgos y el estado.
> - De `docs/validation/F17-ORDENES.md`: las líneas 140-180, las 1040-1060 y las que salieron en los `grep`.
> - De `docs/runbooks/F17-ORDENES.md`: las líneas 80-115, las 155-182 y las que salieron en los `grep`.
> - De `docs/encargos/trabajo-grabador-sin-bucle.md`: las líneas 70-84, y las que salieron en los `grep` (76, 78, 79, 81, 84, 147, 156, 162, 166, 168 y 171). De ellas solo cito D4, D5b y D5e.
> - Del fuente de `main`: solo las líneas que dio un `grep`.
> - No abrí `docs/validation/anexos/GRABADOR-SIN-BUCLE/`, que está sin seguir.
>
> ### Comandos ejecutados
> 1. `git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 | cat -n`
> 2. `git diff 234601cd 2069be61 -- tools/mql5/GrabarTicksFTMO.mq5`
> 3. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | grep -n "^#"`
> 4. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | sed -n '699,960p'`
> 5. `git rev-parse HEAD && git status --short && git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 | sha256sum && sha256sum tools/mql5/GrabarTicksFTMO.mq5`. Dio HEAD `2069be61…`, solo la carpeta de anexos sin seguir, y `bcd5c65c…c3bb` en los dos sha256.
> 6. `sed -n '150,170p' docs/validation/F17-ORDENES.md && sed -n '95,115p' docs/runbooks/F17-ORDENES.md`
> 7. `grep -n "CopyTicksRange\|45 seconds\|ERR_HISTORY_TIMEOUT\|bloquea en un script" docs/runbooks/F17-ORDENES.md docs/validation/F17-ORDENES.md && git diff --quiet main 2069be61 -- docs/validation/F17-ORDENES.md`. El fichero es igual en `main`.
> 8. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | sed -n '217,333p'`
> 9. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | sed -n '442,525p'`
> 10. Grep (herramienta) de `3 s que siguen|tres segundos|3 segundos|no se resetea|not reset|_LastError` en `docs/`
> 11. `sed -n '1040,1060p' docs/validation/F17-ORDENES.md && grep -n "isstopped\|IsStopped\|3 s\b\|Sleep" docs/validation/F17-ORDENES.md | head -30`
> 12. `sed -n '140,149p;166,180p' docs/validation/F17-ORDENES.md`
> 13. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | sed -n '86,108p'`
> 14. `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | grep -n` de las filas de `TimeCurrent`, `CopyTicks` y `CopyTicksRange`, de «Lo que cuesta» y de los casos 7 y 10
> 15. `git diff --stat 2069be61 -- docs/runbooks/F17-ORDENES.md tools/mql5/` (salida vacía), `sed -n '80,102p' docs/runbooks/F17-ORDENES.md` y `grep -n "lunes\|sin_reverificar\|reverificada_\|2,4\|NO SE PUDO PISAR" docs/runbooks/F17-ORDENES.md`
> 16. `grep -n "D4\|D2\|D5e\|desconex\|reconect" docs/encargos/trabajo-grabador-sin-bucle.md | head -40`
> 17. `sed -n '70,84p' docs/encargos/trabajo-grabador-sin-bucle.md && grep -n "2026-12-08\|a1, b3, b5 y b6" docs/encargos/trabajo-grabador-sin-bucle.md`
> 18. `git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 | awk 'NR>=354 && NR<=487' | grep -nE` de las variables globales del bucle y de las llamadas `AbrirHora|CerrarHora|Escribir(|ProcesarTick|Saltadas|Sleep|IsStopped|CopyTicks`
> 19. `git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 | grep -nE "Fallar\(|g_fallo|break;|^\s+Control\(|^\s+AnotarTarde\(\)|^\s+BorrarPartes\(\)"`
> 20. `git show 2069be61:tools/mql5/GrabarTicksFTMO.mq5 | grep -nE` de los sitios de llamada de las catorce funciones `bool`/`int` (sin sus definiciones)
> 21. `git show main:tools/mql5/GrabarTicksFTMO.mq5 | grep -nE "INTENTOS|Sleep|IsStopped|CopyTicksRange|TimeCurrent\(\) >="`
> 22. `grep -n "terminado\|quitar el script\|Quitar\|se para a mano\|lo paras\|pararlo" docs/runbooks/F17-ORDENES.md | head -20 && sed -n '155,182p' docs/runbooks/F17-ORDENES.md`
> 23. `grep -n "si algo falla\|20.000 líneas, o un lote\|el control lo apunta en\|Para pararlo, quítalo" docs/runbooks/F17-ORDENES.md`, `git show 2069be61:docs/validation/GRABADOR-SIN-BUCLE.md | sed -n '517,524p' | cut -c1-60` y `grep -n "^> D5\|^>   b)\|^>   e)" docs/encargos/trabajo-grabador-sin-bucle.md`

## Lo que se hizo con los hallazgos de la segunda pasada

- **Nada bloquea ni importa**: el fuente no se toca, como pide el añadido (está instalado y corriendo).
- **m1, el runbook promete de más con el tope del control**: comprobado en el fuente (`Control`,
  mq5:126-127, rechaza toda línea con el tope alcanzado, también la `fallo` de mq5:673). El runbook no se
  toca en este paso, porque el añadido dice qué entra en su commit. Va a «Para la orden de cierre», 8, con
  el texto propuesto.
- **m2, la cifra del lunes en «Lo que no se pudo medir o decidir», 7**: corregida en ese punto con la
  cuenta del revisor. Los 2 min 24 s son solo las pausas del fuente; falta la espera de cada llamada, que
  nadie ha medido.
- **m3, parar el script a mano durante una reverificación lenta**: declarado en «Lo que no se pudo medir
  o decidir», 11, y a «Para la orden de cierre», 8, con una línea propuesta para la comprobación del
  runbook. El fuente no se toca.
- **Lo que el revisor no pudo comprobar**: lo que no estaba ya en «Lo que no se pudo medir o decidir»
  entra en su punto 11. La espera de `CopyTicksRange` ya era el 7, y la compilación ya está medida (8).
  Su observación del punto 2 (una hora cerrada por tick tras reconectar no se reverifica) va a la
  herencia de la rama de la lectura («Para la orden de cierre», 5).

## Estado

LISTA PARA REVISIÓN, NO CERRADA. Están hechos la fase 0, F1, F2, el añadido del consultor y los hallazgos del revisor. El 2026-12-08 se hizo también el paso 1 del cierre, adelantado por el consultor: la 1.1 compilada, instalada y relanzada por Aleks («La instalación de la 1.1»), la segunda pasada del revisor (0 bloquea, 0 importa, 3 menor) y el log commiteado. La CI de Linux de cada commit va en su mensaje. Queda sin confirmar `version_script` 1.1 en el control nuevo. La orden de cierre del consultor llegó el 2026-12-08 (aprobada sobre fc15008c), y su PASO 1b está hecho: las dos frases del runbook y la orden copiada. La rama espera el `/cerrar-rama` de Aleks para el PASO 2.

Rama lista para revisión, NO cerrada.
