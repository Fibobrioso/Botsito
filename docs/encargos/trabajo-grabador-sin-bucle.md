# Encargo · trabajo/grabador-sin-bucle

Dado por Aleks (consultor) el 2026-12-07, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-07, 18:45 de Lima; pasado por auditor independiente). Rama nueva: trabajo/grabador-sin-bucle. Ábrela con la skill abrir-rama. Aleks duerme: trabaja sin él hasta «Rama lista para revisión, NO cerrada». La fase 0 NO para salvo en los casos que este encargo nombra. La rama nunca cierra sola, y no compila ni instala.
>
> BASE (verifícala con git antes de abrir)
> - main en 83ac57f5, tag stable/F40g-kappa-una-particion (apunta al merge 9180f393), CI de main 47933730029 en verde, ninguna rama trabajo/, feature/ ni fix/.
> - Tag previsto al cerrar: stable/F40h-grabador-sin-bucle (no lo crees).
> - PROJECT_STATE.md pesa 24.302 bytes y el tope es 25.000: Current Feature, corto. Si tras la apertura pasa de 24.800, PARADA.
>
> CONTRATO
> rama: trabajo/grabador-sin-bucle
> riesgo: medio  # cambia un script de solo lectura que corre en la demo de FTMO y su lector; no toca el motor, la spec ni el EA
> artefacto: docs/validation/GRABADOR-SIN-BUCLE.md
> tramo: "Carril: guardias y deuda"
> rutas_permitidas:
>   - docs/encargos/trabajo-grabador-sin-bucle.md
>   - docs/validation/GRABADOR-SIN-BUCLE.md
>   - docs/validation/anexos/GRABADOR-SIN-BUCLE/
>   - docs/validation/HOLDOUT-EXPOSICIONES.md
>   - docs/state/HISTORIA.md
>   - PROJECT_STATE.md
>   - tools/mql5/GrabarTicksFTMO.mq5
>   - tools/mql5/README.md
>   - tests/contract/test_grabar_ticks_ftmo.py
>   - scripts/leer_ordenes_f17.py
>   - tests/unit/test_leer_ordenes_f17.py
>   - docs/runbooks/F17-ORDENES.md
>   - data/manifests/README.md
> rutas_protegidas:
>   - knowledge/
>   - docs/adr/
>   - docs/plan/
>   - .claude/
>   - mql5/
>   - src/
>   - CLAUDE.md
> comprobaciones:
>   - uv run botsito state check
>   - uv run pytest tests/contract/test_grabar_ticks_ftmo.py tests/unit/test_leer_ordenes_f17.py -q
>   - make check > make-check.log 2>&1
> Si hace falta otro fichero no protegido que describa el script, lo añades al contrato en el commit de la fase 0 y lo dices; si es de rutas_protegidas, PARADA.
>
> OBJETIVO
> Que GrabarTicksFTMO no pueda escribir sin límite ni quedarse sin avanzar, que ninguna hora se pierda o quede incompleta en silencio, y que cuando no pueda grabar lo diga a la vista y se detenga.
>
> QUÉ NO CAMBIA
> - Sigue siendo un script que SOLO LEE: ninguna función de trading, la condición DEMO, solo EURUSD, el prefijo F17G_, un CSV por hora del servidor escrito en .part y renombrado, el tope de 72 h al rehacer al arrancar, `ahora` saliendo de TimeCurrent().
> - El formato de los CSV de hora (time_msc,bid,ask,flags) y el patrón del nombre del control.
> - No se toca el EA, mql5/, src/, ningún ADR ni docs/plan/F17-ORDENES.yaml.
> - No se lee ningún dato grabado ni nada de la carpeta de MetaTrader. La lectura del grabador es otra rama, con su fila y su manifiesto.
> - No ejecutes compilar.py (ni `herramienta` ni `pruebas`) ni toques MetaTrader: el grabador y el EA están corriendo.
>
> EL INCIDENTE (relatado por el consultor a partir de las capturas y salidas de Aleks; cópialo al informe como relatado, no como medido por ti)
> - El grabador 1.0 se relanzó el 2026-12-06 a las 09:36 de Lima, con el mercado cerrado. Grabó con normalidad desde la apertura hasta la hora 10 del servidor del día 7 (cerrada a las 04:00 de Lima).
> - El .csv de la hora 11 del servidor se cerró a las 08:49 de Lima, no a las 05:00, con 110 KB; a esa hora el registro del terminal muestra una reconexión. Lo más probable es que el equipo se suspendiera hacia las 04:49 y despertara a las 08:49 (sin confirmar).
> - De las 08:49 a las 09:53 el control F17G_control_20261204_235459.csv creció hasta 68,8 GB con líneas "tick_tarde" de ticks de las 11:49 del servidor, y se detuvo con el disco C: lleno. Otro control, F17G_control_20261204_161358.csv, pesaba 17,8 GB, con última escritura el 2026-12-04 a las 20:02 de Lima, horas después del cierre del mercado: pasó sin verse y su causa no está demostrada.
> - El make check de trabajo/kappa-una-particion falló 44 tests por «No space left on device» hacia las 10:00.
> - MetaTrader estuvo abierto hasta hacia las 11:34 y se encontró cerrado. Por orden del consultor, Aleks movió a D:\f17-incidente-2026-12-07\ los dos controles y F17G_2026-12-07_11.csv (para que la hora 11 se rehiciera), abrió MetaTrader a las 12:03:25, cargó el EA Botsito en EURUSD,H1 a las 12:04:21 (a mano; no volvió solo) y el grabador en EURUSD,M1 a las 12:04:35. El grabador rehízo del servidor las horas 11 a 18 (la 11 pasó de 110 a 210 KB) y siguió; las horas 19 a 21 cerraron a su hora. Control nuevo: F17G_control_20261207_190434.csv.
> - El journal del EA tiene un hueco entre hacia las 11:34 y las 12:04:21 del 2026-12-07 y un reinicio de MetaTrader.
> - De los dos controles grandes quedan en D:\f17-incidente-2026-12-07\ sus primeras 2.000 líneas (.inicio.csv), sus últimas 2.000 (.final.csv) y un resumen (.resumen.txt); los originales se borraron.
> - La suspensión del equipo quedó en «Nunca» el 2026-12-07.
>
> EXCEPCIÓN DE LECTURA, acotada: puedes leer los seis ficheros .inicio.csv, .final.csv y .resumen.txt de esa carpeta para confirmar el mecanismo; son trozos de controles, sin precios. De F17G_2026-12-07_11.csv, solo su tamaño, no su contenido. La cabecera de un control lleva el login de la cuenta: no se escribe en ningún sitio ni se copia nada de esa carpeta al repo. Se declara en la fila de HOLDOUT del día. Si la guardia lo niega, no la rodees: dilo y sigue sin ellos.
>
> EL MECANISMO, según el consultor (mídelo en la 0.0)
> 1. La hora en curso se cierra por reloj (`TimeCurrent() >= g_hora + HORA_S + 60`): g_part queda INVALID_HANDLE y g_hora no cambia. Si después llegan ticks de esa misma hora, `Escribir` los trata como tarde, escribe una línea de control por tick y vuelve SIN avanzar g_ultimo. La iteración siguiente recibe el mismo lote, y si llega a LOTE_TICKS ni siquiera duerme. Solo escapa si en el lote entra un tick de una hora posterior.
> 2. El mismo estado se alcanza si `AbrirHora` falla: asigna g_hora antes del FileOpen y nadie mira lo que devuelve. Con el disco lleno, un .part bloqueado o dos instancias, cae en el mismo bucle, y ese sobrevive al cambio de hora.
> 3. El nombre del control sale de TimeCurrent(), que con el mercado cerrado se queda en el último tick: dos relanzados en el mismo fin de semana llevan el mismo nombre y el segundo trunca al primero.
>
> DECISIONES DEL CONSULTOR, POR ADELANTADO
> D1. El proceso por tick vive en una función con nombre, y el cursor avanza siempre: todo tick que el bucle procesa (no saltado por «ya escrito» ni anterior al cursor) mueve g_ultimo y g_repetidos una vez, se escriba o no. `Escribir` deja de tocar el cursor. g_repetidos pasa a significar «procesados». El literal `g_ultimo = (long)ahora * 1000;` se conserva.
> D2. «Cerrada por reloj» y «no se pudo abrir» son estados explícitos, no la coincidencia `hora == g_hora && g_part == INVALID_HANDLE`.
> D3. Los ticks tarde no se anotan uno a uno: se cuentan por hora y se escribe UNA línea de control por hora afectada, `ticks_tarde_<AAAA-MM-DD_HH>`, con el recuento en `valor` y el primer y el último time_msc en `nota`, cuando el cursor sale de esa hora y al terminar. `Control(` no aparece en la función por tick, en `Escribir` ni en `Linea`.
> D4. Toda hora cerrada por reloj, y toda hora que el cursor salte sin dejar .csv, se REVERIFICA contra el servidor una vez, después de procesar el lote y cuando el cursor ya está en una hora posterior; el pendiente se borra antes de llamar. La función que lo hace es AUTÓNOMA: handle local, CopyTicksRange, .part y renombrado propios, sin tocar g_hora, g_part ni g_en_hora y sin llamar a `AbrirHora`, `Escribir` ni `CerrarHora`. Si el servidor da más ticks que los escritos en vivo, pisa el .csv; si da los mismos o menos, o n <= 0, NO lo pisa. En todos los casos deja una línea propia `reverificada_<AAAA-MM-DD_HH>` con los ticks del servidor en `valor` y en `nota` los escritos en vivo y si se pisó. No usa las claves `rehecha_` (el lector las cuenta como rehechas y lee su nota) ni las palabras HUECO o mercado_cerrado. Que FileMove con FILE_REWRITE pisa el destino es un supuesto de la documentación: compruébalo en la documentación oficial de MQL5 y, si no puedes, hazlo con FileDelete del destino y FileMove, y dilo.
> D5. Fallar a la vista, y nunca escribir sin límite:
>   a) Una sola función escribe en fichero y devuelve si escribió entero (compara lo que devuelve FileWriteString con lo esperado; confírmalo en la documentación oficial de MQL5; FileFlush no devuelve nada: usa ResetLastError y GetLastError). Toda escritura pasa por ella.
>   b) Si falla una escritura de un tick o del control, si `AbrirHora` no abre, o si FileClose o FileMove fallan: Alert con el motivo, línea de control si se puede, y el bucle termina con `break` (la condición `while(!IsStopped())` queda literal). La hora en curso queda en .part y se rehace al relanzar.
>   c) Tope duro de líneas del control por ejecución, con `#define` (20.000): al alcanzarlo, Alert y `break`. En uso normal un relanzado de 72 h son unas 375 líneas.
>   d) Antes de abrir cada hora, el espacio libre del disco (`TerminalInfoInteger(TERMINAL_DISK_SPACE)`, a confirmar en la documentación): por debajo de un `#define` de 2.000 MB, Alert y `break`.
>   e) Una iteración que no procesa ningún tick siempre duerme PAUSA_MS, aunque n llegue a LOTE_TICKS.
> D6. El nombre del control sale de TimeTradeServer().
> D7. La versión: `#property version "1.10"` y `#define VERSION_SCRIPT "1.1"`.
> D8. El lector (`controles_del_grabador`): además de las líneas `tick_tarde` de la 1.0 (una unidad por línea), suma `int(valor)` de las `ticks_tarde_<hora>` de la 1.1, con OrdenesError si el valor no es entero. Las `reverificada_` no las cuenta todavía: lo decide la rama de la lectura. Nada más del lector cambia, ni ninguna cifra de la medida.
> D9. No hay prueba dinámica en esta rama: el contrato se comprueba en el texto, con reglas que no puedan cumplirse en vacío. Va a «Para la orden de cierre» como deuda.
> D10. Fuera de alcance, a «Para la orden de cierre»: una guardia expresa contra dos instancias; el cambio de hora del servidor; ExportarTicksFTMO con el mismo FileWriteString sin comprobar; n < 0 de CopyTicks sin anotar.
> PARADA solo si: una afirmación FALSA cambia una decisión; D1 a D5 no arreglan el mecanismo o no pueden cumplirse sin romper el contrato de solo lectura; o hace falta tocar una ruta protegida. En cualquier otro caso, decide lo menor, decláralo como desviación y sigue.
>
> FASE 0 · un commit, con su make check
> El subagente auditor-encargo lee solo: tools/mql5/, scripts/leer_ordenes_f17.py, scripts/leer_historial_f17.py, los tests de contrato del grabador y del exportador, tests/unit/test_leer_ordenes_f17.py, docs/runbooks/F17-ORDENES.md, data/manifests/README.md, docs/plan/F17-ORDENES.yaml y, de docs/adr/0099, solo el punto 5 de «Decision» (hacia las líneas 138-166), no el 8.
> 0.0 · Afirmaciones del consultor: CIERTA, FALSA o MATIZ, con evidencia.
>  1. GrabarTicksFTMO.mq5 es la versión 1.0; el cierre por reloj está hacia 322-323, el camino de tick tarde hacia 146-151 y el cursor solo avanza hacia 161-167, después de escribir.
>  2. `AbrirHora` asigna g_hora antes del FileOpen (134-138) y sus dos llamadores ignoran lo que devuelve (155, 196).
>  3. `Control` hace FileWriteString y FileFlush en cada llamada (60-64) y los cuatro FileWriteString del script descartan lo que devuelven.
>  4. `RehacerHora` comparte g_hora, g_part y g_en_hora con el bucle a través de `AbrirHora`, `Escribir` y `CerrarHora`, y con n <= 0 vuelve sin tocar el .csv.
>  5. El nombre del control sale de TimeCurrent() (250-252), y `ahora` también (275).
>  6. Relanzado con el mercado cerrado, el script escribe la última hora del viernes en .part y no produce ticks tarde por sí solo.
>  7. El test de contrato exige que varios literales aparezcan exactamente una vez (entre ellos el FileMove de `CerrarHora`, el FileOpen de `AbrirHora`, `while(!IsStopped())` y `g_ultimo = (long)ahora * 1000;`), y `cuerpo_de` cuenta llaves también dentro de cadenas: los textos nuevos de Alert y Control no llevan `{` ni `}`.
>  8. `controles_del_grabador` (leer_ordenes_f17.py, hacia 486-509) suma una unidad por fila de clave `tick_tarde`, sin mirar `valor`; mira la `nota` de las `rehecha_*_ticks` con `startswith("HUECO")` y `== "mercado_cerrado"`; e ignora las claves que no conoce (compruébalo).
>  9. `compilar.py herramienta --instalar` no cierra el terminal (solo `pruebas` lo hace) y compila el índice de la rama que esté sacada.
> 10. docs/plan/F17-ORDENES.yaml no fija la versión del grabador ni las claves de su control; el esquema `schema_f17_grabador` fija `script.version` y tres relojes del control, que esta rama no toca.
> 11. Una línea de tick tarde pesa unos 70 bytes: 68,8 GB en 64 minutos son unos 983 millones de líneas, coherente con lotes de 2.000 sin dormir.
> 0.1 · Con la evidencia de D: (si se puede leer): di si el control del 2026-12-04 muestra el camino 1 o el 2 del mecanismo, o si no se puede saber con 2.000 líneas de cada extremo.
> 0.2 · Inventario: todo lo que nombra `tick_tarde`, la versión 1.0, «el grabador, en marcha» o el nombre del control (código, tests, runbooks, hoja de ruta, PROJECT_STATE, informes). Lo de rutas protegidas no se toca: va a «Para la orden de cierre» con su texto actual y el propuesto (ya vistas: HOJA-DE-RUTA.md hacia 448, 796 y 953).
>
> F1 · El script y su contrato. Un commit, con su make check.
> D1 a D7, y en test_grabar_ticks_ftmo.py reglas nuevas en `problemas`, cada una con al menos una mutación que la rompe a propósito:
>  - `Escribir` no contiene g_ultimo ni g_repetidos; solo OnStart y la función por tick los asignan; el avance es incondicional tras los dos filtros (mutaciones: envolverlo en un `if(g_part != INVALID_HANDLE)`; devolverlo a `Escribir`).
>  - `Control(` no aparece en la función por tick, en `Escribir` ni en `Linea`, y g_control solo se usa en `Control` y OnStart (mutación: reponer la línea de tick tarde de hoy).
>  - la función que reverifica no contiene g_part, g_hora, g_en_hora, `AbrirHora(`, `Escribir(` ni `CerrarHora(`, y el pendiente se pone a cero antes de llamarla (mutaciones: quitar la llamada; invertir el orden).
>  - FileWriteString aparece en una sola función, que devuelve bool, y toda llamada a ella va dentro de una comprobación; el tope de líneas es un `#define` con su valor y se compara dentro de `Control` (mutaciones: un FileWriteString suelto; otro número; quitar la comparación).
>  - lo que devuelve `AbrirHora` se mira en todos sus llamadores.
>  - el nombre del control sale de TimeTradeServer; la versión es "1.10" y "1.1".
> Las reglas de hoy no se debilitan; si un literal que hoy se exige una vez tiene que moverse a una función común, la regla se reancla ahí y se dice. En la comparación con main (skill comparar-con-main), aplica las reglas nuevas al fuente de main y enseña que lo señalan.
>
> F2 · El lector y los documentos. Un commit, con su make check.
>  - D8, con tests sintéticos: un control 1.0 con tres `tick_tarde` cuenta 3; uno 1.1 con `ticks_tarde_<hora>` de valor 3 cuenta 3; mezclados, suman; un valor no entero lanza; una `reverificada_` no altera ningún recuento.
>  - docs/runbooks/F17-ORDENES.md: la versión 1.1 y qué hace con las horas cerradas por reloj; las claves nuevas del control; una comprobación diaria (un control de más de 1 MB es alarma); que el equipo no se suspenda; y cómo se instala una versión nueva con el grabador en marcha: quitar el script del gráfico, compilar e instalar, relanzar. El comando de compilación lleva `--salida docs/validation/anexos/GRABADOR-SIN-BUCLE`.
>  - tools/mql5/README.md y data/manifests/README.md, si nombran la versión o las claves.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/grabador-sin-bucle y CI de Linux; único fallo aceptado: test_state_check_ok_on_real_repo.
> - Revisor, con este alcance: que no queda ningún camino del bucle que no avance el cursor o que no duerma; que nada escribe por tick en el control; que la reverificación no puede tocar la hora en curso ni pisar un .csv con menos ticks; que todo fallo de escritura o de apertura termina el bucle con aviso; que el script sigue sin llamar a nada de trading.
> - Informe docs/validation/GRABADOR-SIN-BUCLE.md: el incidente; la 0.0; el inventario; lo hecho; la tabla de reglas del contrato con su mutación; desviaciones; «Lo que no se pudo medir o decidir» (lo que depende de MQL5 sin medir en vivo, uno por uno); y:
>   · «Para Aleks»: el comando exacto de compilar e instalar, con «!» delante si la guardia lo niega, estando sacada la rama; que compruebe en la cabecera del log el sha256 del fuente; los pasos en MetaTrader en orden (quitar el script, instalar, arrastrarlo, qué tiene que ver); y la comprobación final: el control nuevo dice `version_script` 1.1.
>   · «Para la orden de cierre»: el log de compilación y el sha256 del .ex5 entran en un commit previo tras la instalación; UNA línea corta de Technical Debt que remita a este informe para todo lo de D9 y D10 (PROJECT_STATE no tiene sitio para cinco); las tres líneas de la hoja de ruta; que la prueba de FTMO caduca hacia el 2026-12-17 o 18 (comprueba la fecha en el repo); la herencia para la lectura del grabador (habrá controles 1.0 y 1.1 en la misma carpeta y el manifiesto pide una sola versión; los dos controles grandes ya no existen enteros; las horas del 2026-12-04 grabadas con la 1.0 pueden estar incompletas; la hora 11 del 2026-12-07 se rehízo); y la herencia para la lectura del journal de la rejilla H4 (el hueco y el reinicio del 2026-12-07).
> - La fila de HOLDOUT de cada día, antes del primer make check del día. La de hoy declara además, sin cifras: que el auditor independiente del consultor, al comprobar este encargo hacia las 18:30 de Lima, leyó el punto 8 de «Decision» de ADR-0099, con cifras agregadas sobre meses de construcción; no son días reservados, no copió nada y nada se usa; y la excepción de lectura de la evidencia de D:. Si cruzas la medianoche, la fila del día 8 antes de su primer make check.
> - El uso del plan: «no medido».
>
> REGLAS DE SIEMPRE
> Estadiar → make check a fichero → leer el log → commit. Nunca --no-verify. Una guardia no se rodea. Nada escribe mientras corre make check.
>
> Termina con: «Rama lista para revisión, NO cerrada.»

## Añadido del consultor (2026-12-07, 20:00 de Lima)

Dado por Aleks en la conversación de la rama, hacia las 20:00 de la máquina, mientras corría el `make check` de F2. Copiado tal cual.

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

## Añadido del consultor (2026-12-08, 03:55 de Lima)

Dado por Aleks en la conversación de la rama, hacia las 03:55 de la máquina, después de compilar e instalar la 1.1. Copiado tal cual.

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
