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
compila, no instala ni toca MetaTrader, y no lee ningún dato grabado.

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

### Decisiones menores de la sesión (sin PARADA)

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
   (D5e): es la otra forma de «quedarse sin avanzar».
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

`tools/mql5/GrabarTicksFTMO.mq5` pasa a la 1.1 (de 337 a 662 líneas) y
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
| D5e | `if(n < LOTE_TICKS \|\| procesados == 0) Sleep(PAUSA_MS);`: una vuelta que no procesó ningún tick duerme siempre. Y un lote entero sin ningún tick nuevo para con `Fallar` (decisión menor 3) |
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

## Desviaciones

1. **El título de la sección de decisiones.** La skill `fase-cero` pide «Lo que necesito que decidas»;
   aquí no había PARADA y el hook de arranque (`.claude/hooks/estado_sesion.py:29`) lee ese título como
   una PARADA sin respuesta («ESPERANDO al consultor»). Se tituló «Decisiones menores de la sesión (sin
   PARADA)». Las ocho decisiones, con su porqué, están en la fase 0.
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
8. **Que compila con 0 errores y 0 avisos.** Lo dirá el log de `compilar.py` («Para Aleks»).
9. **Por qué falló `AbrirHora(20)` el 2026-12-04 y si había otra instancia** (0.1): la 1.0 no apuntaba el
   error de `FileOpen`; la 1.1 sí lo apunta, en el Alert y en la línea `fallo`.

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
   **`28b1f2b9e71b64360dd024c87dafe51bb8b45d488458fd01de7d5f4bc454b079`** (el `sha256sum` de `tools/mql5/GrabarTicksFTMO.mq5` en el último commit de la rama).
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

## Para la orden de cierre

1. **El log y el `.ex5`, en un commit previo, tras la instalación**:
   `docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log` (dentro del contrato) y, en este
   informe, el `Result:` del log, el sha256 de la fuente de su cabecera contra el `sha256sum` del fichero
   commiteado, y el sha256 del `.ex5` que dé Aleks.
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
   propuesto (`<fecha>` es la de la instalación de la 1.1):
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
   - un lunes, el control trae 48 `reverificada_` del fin de semana con 0 ticks.
6. **Herencia para la lectura del journal de la rejilla H4**: el 2026-12-07 el journal del EA tiene un
   hueco desde hacia las 11:34 hasta las 12:04:21 (Lima) y un reinicio de MetaTrader; el EA se volvió a
   cargar a mano a las 12:04:21 (no volvió solo). Esa ventana no se lee como comportamiento del EA.
7. **La línea de Technical Debt de los días reservados se queda corta** (añadido del consultor del
   2026-12-07, 20:00): hoy dice «- HOLDOUT-EXPOSICIONES.md, ADR-0021 y ADR-0037 llevan cifras y fechas
   de días reservados que cualquier sesión lee, y la guardia no lo cubre (RECORTE-ESTADO-2026-12.md,
   orden de cierre).» (`PROJECT_STATE.md:159`); también las llevan `src/botsito/corpus/libro.py:13-14` y
   tests (`tests/unit/test_guardia_claude.py`, `tests/unit/test_puerta_holdout.py:117`). El texto nuevo
   de esa línea lo fija la orden.

## Uso del plan

No medido.

## Estado

EN CURSO: la fase 0, F1 y F2, hechas; falta la entrega (push a `fix/grabador-sin-bucle`, CI de Linux y revisor).
