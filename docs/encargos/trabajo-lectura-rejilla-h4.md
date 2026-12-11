# Encargo · trabajo/lectura-rejilla-h4

Dado por Aleks (consultor) el 2026-12-10, en un solo mensaje, recibido a las 10:20 de Lima (`date`). Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-10), pasado por su auditor independiente. La hora de recepción la pones tú con date. Rama: trabajo/lectura-rejilla-h4. Tag previsto al cerrar: stable/F40m-lectura-rejilla-h4 (no se crea en esta rama). Ábrela con la skill abrir-rama y copia este encargo tal cual a docs/encargos/trabajo-lectura-rejilla-h4.md.
>
> BASE (compruébala con git antes del primer commit; si algo no cuadra, PARADA)
> - main y origin/main en 396368b2, el commit de estado del cierre de trabajo/copia-del-journal; el tag stable/F40l-copia-del-journal sobre su merge, ad8f5de6; la CI de main de ese commit en verde (Aleks informa del run 48565824802: compruébalo con gh); ninguna rama trabajo/, feature/ ni fix/ en local ni en origin. Escribe en el informe los sha que midas, el tamaño de PROJECT_STATE.md (se esperan 10.107 bytes) y las viñetas de docs/state/DEUDA.md (se esperan 90).
>
> CONTRATO
> - rama: trabajo/lectura-rejilla-h4 · riesgo: medio (lee por primera vez el journal real de la demo con el lector y corrige dos frases de mql5/JOURNAL.md; no toca código, ni el criterio pre-registrado, ni la spec) · artefacto: docs/validation/LECTURA-REJILLA-H4.md · tramo: "R6a · La capa de MT5 que no decide operaciones (ADR-0082)" (el título exacto de la hoja, entre comillas).
> - rutas_permitidas: docs/encargos/trabajo-lectura-rejilla-h4.md; docs/validation/LECTURA-REJILLA-H4.md; docs/validation/anexos/LECTURA-REJILLA-H4/ (las dos salidas del lector y la lista de sha256 de la copia); docs/validation/HOLDOUT-EXPOSICIONES.md (la fila de cada día); docs/state/HISTORIA.md (el Archivo de la apertura); PROJECT_STATE.md; mql5/JOURNAL.md.
> - rutas_protegidas: knowledge/; docs/adr/; src/; scripts/; tests/; tools/; docs/plan/; docs/runbooks/; .claude/; data/; docs/state/DEUDA.md; mql5/Experts/; mql5/Include/; mql5/Scripts/; mql5/README.md.
> - comprobaciones: uv run botsito state check; uv run pytest tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py tests/contract/test_capa_mt5.py -q; make check > make-check.log 2>&1.
> - El contrato se permite a sí mismo. Si hace falta otra ruta, PARADA: esta rama no amplía su contrato por su cuenta.
>
> OBJETIVO
> Hacer la lectura de R6a.8: pasar el lector pre-registrado sobre la copia del journal v3 que el EA lleva escribiendo en la demo de FTMO desde el 2026-12-06, y decir su veredicto tal cual. Y, después, corregir las dos frases de mql5/JOURNAL.md que quedaron viejas.
>
> QUÉ NO CAMBIA
> - docs/plan/REJILLA-H4.yaml (su sha256 lo fija tests/unit/test_rejilla_h4_criterio.py), scripts/leer_rejilla_h4.py y sus tests: el criterio y el lector se aplican como están. Si para leer hiciera falta cambiar un byte de cualquiera de los dos, PARADA.
> - anclaje_h4 no cambia de valor ni de estado, salga lo que salga (ADR-0027 §4 con su recuadro de ADR-0090 §2, y la línea lo_que_sigue del yaml). Nada de knowledge/.
> - El EA, los .mqh, el script de pruebas y mql5/README.md. De mql5/ solo se toca JOURNAL.md, y solo en la fase F4.
> - docs/plan/HOJA-DE-RUTA.md y docs/state/DEUDA.md: lo que haya que cambiar en ellos lo propones en «Para la orden de cierre».
> - MetaTrader no se cierra, no se compila ni se instala nada, y no se toca el grabador de F17. Esta rama no abre la carpeta de MetaTrader ni D:\: la copia la hace Aleks.
>
> LECTURA (vale para ti, para el auditor-encargo y para el revisor; cópiala entera en lo que les pases)
> - No abras ni imprimas líneas de docs/validation/HOLDOUT-EXPOSICIONES.md: para tu fila, el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md. Para el revisor: el punto 7 de .claude/agents/revisor.md NO se aplica a ese fichero; vale solo su punto 3.
> - No abras docs/adr/0021, 0036, 0037, 0041, 0043, 0092 ni 0099; ni src/botsito/corpus/libro.py; ni tests/unit/test_guardia_claude.py (tampoco con un grep sobre tests/unit entero: nombra los ficheros); ni las líneas 39 a 119 de tests/unit/test_puerta_holdout.py; ni knowledge/cases/meses_reservados.yaml; ni knowledge/spec/ambiguedades.yaml.
> - De docs/plan/HOJA-DE-RUTA.md, solo la entrada R6a.8 (hacia 654-676): no leas «Marcador» ni «Fechas fijas».
> - De docs/validation/REJILLA-H4.md, docs/validation/COPIA-DEL-JOURNAL.md, docs/validation/GRABADOR-SIN-BUCLE.md y docs/runbooks/DEMO-FTMO.md, solo los tramos que este encargo nombra, por número de línea. De docs/state/HISTORIA.md, solo tramos por número de línea o encabezados.
> - De docs/adr/0027 y 0090, solo «Decision».
> - La copia del journal (data/rejilla_h4/copia-…/) no se abre con Read, cat, head ni grep, y no se valida con journal.py por la línea de órdenes, que imprime cada apertura: solo se le pasan sha256sum, wc -l y el lector, en el orden de F2 y F3.
> - En C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-09\ puedes leer, como mapa y nada más de esa carpeta, T5-JOURNAL-REJILLA.md. Es de un main anterior y sus números de línea están viejos. Donde el mapa y este encargo no digan lo mismo, manda el encargo.
>
> DECISIONES DEL CONSULTOR
> D1 · Cuándo y con qué. La copia la hace Aleks hoy, pasadas las 17:10 de Lima, cuando el día del servidor que interesa ya cerró, con el EA puesto, a una carpeta nueva y vacía, data/rejilla_h4/copia-AAAAMMDD-HHMM/, como manda docs/runbooks/DEMO-FTMO.md («Copiar el journal», hacia 397-416). La hace con Copy-Item en PowerShell, que copia todos los journal_*.jsonl sueltos tal cual: es la misma copia que describe el runbook, sin el Explorador. Se lee la copia entera, con todos sus ficheros. Hasta entonces la rama hace la fase 0 y F1 y espera.
> D2 · El criterio se aplica como está escrito y como lo aplica el lector, sin lecturas nuevas: qué días cuentan, qué es un inicio de día y qué arranque manda lo dicen el yaml y el código. En particular, no se excluye ninguna ventana por los huecos del EA (los del 2026-12-07 y el del 2026-12-10, que el relato de abajo enumera): el yaml no excluye ventanas. La frase de GRABADOR-SIN-BUCLE.md («esa ventana no se lee como comportamiento del EA») vale para lo que el informe diga del EA, no para el veredicto. Los huecos se declaran en el informe como contexto.
> D3 · El orden es el del runbook («Lo que hace la sesión con una copia para la lectura», hacia 418-432): primero la pasada previa, --solo-validar, y el lector solo si su última línea es «COPIA: VALE» o «COPIA: VALE SALVO EL ULTIMO FICHERO». Como manda el mismo tramo (hacia 425-430), antes de pasar el lector lees las líneas de cada fichero de la pasada previa, no solo la última. Lo que este encargo añade al runbook es solo esto: si algún arranque dice «no» en el símbolo o en el capa_hash, o trae una cadena_anterior que no sea «ninguna» en el primero y «sigue» en los demás, PARADA sin pasar el lector (el texto COPIA no mira ni el símbolo ni el capa_hash: hallazgo C3 del cierre de trabajo/copia-del-journal).
> D4 · --commit es 80b6072e, el commit cuyo mql5/ se compiló e instaló en la demo (D7 del encargo de trabajo/rejilla-h4-servidor).
> D5 · Qué se congela. La copia se queda fuera de git, en data/. Al repo van, en docs/validation/anexos/LECTURA-REJILLA-H4/: la salida de la pasada previa, tal cual; el informe que escribe el lector con --salida, tal cual; y una lista con el nombre, los bytes, las líneas (wc -l) y el sha256 de cada fichero de la copia. Las horas de apertura de las velas H4 del servidor que trae el informe del lector no son material del trader ni llevan precios: se commitean.
> D6 · El veredicto no se interpreta. CASA: sigues con F4 y la entrega. NO CASA o INSUFICIENTE: PARADA DEL VEREDICTO, con la salida del lector copiada y sin tocar nada más; no abres ninguna ambigüedad por tu cuenta (lo que sigue lo decide el consultor con ADR-0027 §4 delante). El yaml (lo_que_sigue) y D4 e) del encargo de trabajo/rejilla-h4-servidor decían que eso lo aplica la rama de la lectura: aquí lo aplica el consultor en su respuesta a la parada, y lo declaras como desviación decidida por él. El lector sale con 0 en los tres veredictos: el veredicto se lee en su línea «VEREDICTO:», nunca en el código de salida. Si sale INSUFICIENTE, di en la parada qué le falta (días, inicios de día, o líneas que no cuentan y por qué), con los recuentos del propio informe del lector.
> D7 · Las dos frases de mql5/JOURNAL.md (herencias 10 y 13 de REJILLA-H4.md, «Para la orden de cierre»). Se corrigen en F4, después de comprobar D7 en F1 y de pasar el lector. Decisión del consultor: corregirlas NO es una versión nueva del journal. La regla de mql5/JOURNAL.md:10 («Cambiar cualquier cosa de este documento es una versión nueva, con su lector») sale de la respuesta del consultor en EA-CONEXION.md (puntos 3 y 6), que hablaba de las constantes del formato; aquí no cambia ni el formato, ni ningún evento, ni el lector, ni un byte de lo que el EA escribe. Y no obliga a recompilar ni a reinstalar (la cláusula de D7 del encargo de trabajo/rejilla-h4-servidor): JOURNAL.md no se compila, y el informe lo demuestra con git diff --stat 80b6072e HEAD -- mql5/, que tiene que dar solo ese fichero. Si la fase 0 encuentra un test o un ADR que fije el texto de esas dos frases, o que sostenga la regla de la línea 10 al pie de la letra, PARADA antes de F4.
>    Los textos:
>    a) La frase de hacia 118-119 («… pero copiarlos con el EA puesto **no está medido**: las copias de la demo se hicieron con el EA quitado.») pasa a decir que copiarlos con el EA puesto está medido dos veces, el 2026-12-06 (REJILLA-H4.md) y el 2026-12-10 (LECTURA-REJILLA-H4.md), con lo que salió cada vez; y que el fichero del día en curso puede salir con la última línea cortada, por lo que la copia para una lectura se hace cuando el día que interesa ya cerró (docs/runbooks/DEMO-FTMO.md). Escribe solo lo que midas hoy: si la copia de hoy no validó a la primera, se dice.
>    b) La frase de hacia 129-130 («En v3, `vela_h4` va detrás de `cambio_de_dia` y `sesiones`, nunca delante.») pierde el «nunca delante» y gana el caso de borde que ya describe REJILLA-H4.md en su punto 13: si el EA arranca sin conexión antes del cambio de día y conecta ya en el día nuevo, escribe `cuenta`, `reloj`, `sesiones` y `vela_h4` antes del `cambio_de_dia`. Si la pasada previa permite decir, solo con sus recuentos por fichero, algo sobre el orden en la semana real, se dice; si no, no se afirma nada del journal real.
> D8 · Las pruebas del script en el build del día NO se repiten en esta rama. La ocasión que fijó REJILLA-H4.md («la primera en que MetaTrader tenga que cerrarse por otro motivo») se dio el 2026-12-07 y otra vez el 2026-12-10, y ninguna de las dos se aprovechó: la primera fue una omisión del consultor, que va a la fila de ERRORES-RECURRENTES del cierre; la segunda la decide aquí, porque repetirlas pide a Aleks delante del terminal y no aporta nada a la lectura. Quedan para el desmontaje de la demo, antes de que venza la prueba (hacia el 2026-12-17). En «Para la orden de cierre» propones la línea de deuda, con ese dueño. El informe sí apunta el build de cada arranque, que lo da la pasada previa.
> D9 · La deuda del EA v3 (docs/state/DEUDA.md:27: sin medir qué hace el EA tras un reinicio de MetaTrader) no se paga aquí. El informe recoge las dos observaciones, como relato de Aleks y con lo que la pasada previa enseñe de cada arranque, y no saca de ellas ninguna regla.
>
> LO QUE ALEKS CUENTA DE LA SEMANA (relato; no se puede medir en el repo; va al informe como relato, con lo que la pasada previa confirme o no)
> - 2026-12-06, 09:37:49 de Lima: primer arranque del EA 1.2 en la demo (REJILLA-H4.md).
> - 2026-12-07: MetaTrader se encontró cerrado; el EA estuvo sin escribir desde hacia las 11:34 hasta las 12:04:21 de Lima, y Aleks lo volvió a poner a mano (GRABADOR-SIN-BUCLE.md, hacia 36-37 y 774-776). Ese mismo día, antes, el mismo informe relata (hacia 33-34) una suspensión probable del equipo de hacia las 04:49 a las 08:49 de Lima, sin confirmar, y el disco C: lleno de las 08:49 a hacia las 09:53. Son, por tanto, tres ventanas del día 7 en las que el EA pudo no escribir, y cuadran con que su fichero tenga menos líneas que los del 8 y el 9. Qué hace el EA cuando una escritura falla con el disco lleno no está medido por el consultor: léelo en mql5/Experts/Botsito.mq5 y dilo en el informe (afirmación 12).
> - 2026-12-10: Windows Update reinició el equipo a las 02:00 de Lima. Aleks abrió MetaTrader a las 08:45; el EA ya estaba en su gráfico y volvió solo. El EA no escribió entre las 02:00 y las 08:45.
> - El 8 y el 9 no hubo reinicios ni suspensiones.
> - Comprobaciones de Aleks en PowerShell, solo con recuentos y sin recalcular la cadena: los ficheros del 6 al 9 del servidor, sin líneas mal formadas ni saltos de secuencia, con 447, 1062, 1448 y 1448 líneas, un arranque «ninguna» el 6 y uno «sigue» el 7; y el del 10, a las 08:47 de hoy, 555 líneas, sin líneas mal formadas, con un arranque «sigue» en su línea 547.
> - Se esperan, por tanto, tres arranques en toda la copia. El EA solo escribe «arranque» al cargarse (también al cambiar el símbolo o el marco del gráfico, sus parámetros o la cuenta), y «fin» solo si el terminal se cierra con orden: tras un corte brusco puede faltar. El informe apunta el recuento de «arranque» y de «fin» de cada fichero, que lo da la pasada previa.
>
> FASE 0 (un commit, con su make check). No para, salvo: una afirmación FALSA de la 0.0 que cambie una decisión; que F1 no salga vacía; o lo que D7 dice de un test o un ADR. Como no para, su sección de decisiones lleva el título que manda la skill para ese caso.
> 0.0 · Afirmaciones del consultor, leídas por él y por su auditor en main 396368b2. Márcalas CIERTA, FALSA o MATIZ con evidencia:
>  1. El sha256 de docs/plan/REJILLA-H4.yaml es 6a8d1115d9a023fafdbb4de7deb1b9659cb9df994ad3c1f4cffae85c2c6e600a, el que fija tests/unit/test_rejilla_h4_criterio.py; su veredicto pide dias_minimo 5 e inicios_de_dia_minimo 3, y su orden es NO CASA, CASA, INSUFICIENTE.
>  2. scripts/leer_rejilla_h4.py recibe ficheros o carpetas, exige --commit, y --salida salvo con --solo-validar; con --solo-validar acaba en «COPIA: VALE» (salida 0), «COPIA: VALE SALVO EL ULTIMO FICHERO» (0) o «COPIA: NO VALE» (1); un nombre que no sea journal_AAAAMMDD.jsonl o repetido es salida 2; de una carpeta no baja a sus subcarpetas.
>  3. docs/runbooks/DEMO-FTMO.md, «Copiar el journal» (hacia 397-416) y «Lo que hace la sesión con una copia para la lectura» (hacia 418-432), dicen lo que D1 y D3 resumen, y mandan no usar journal.py por la línea de órdenes sobre una copia de lectura.
>  4. mql5/JOURNAL.md: la línea 10 lleva la frase de la versión nueva; hacia 118-119 y 129-130 están las dos frases de D7, tal como D7 las cita.
>  5. Ningún test fija el texto de esas dos frases: de tests/unit y tests/contract solo nombran JOURNAL.md tests/unit/test_leer_rejilla_h4.py y tests/contract/test_capa_mt5.py, los dos en un docstring o un comentario. Mídelo nombrando los ficheros de test uno a uno, sin test_guardia_claude.py.
>  6. docs/validation/REJILLA-H4.md, «Para la orden de cierre»: el punto 10 (hacia 628) manda corregir la frase de la copia «después de comprobar D7»; el 11 (hacia 632), repetir las pruebas del script en la primera ocasión en que MetaTrader tenga que cerrarse; el 13 (hacia 646), el caso de borde del orden.
>  7. docs/state/DEUDA.md:27 es la línea del EA v3 de R6a.8.
>  8. En docs/plan/HOJA-DE-RUTA.md, R6a.8 dice «Hecho cuando: el journal trae las aperturas H4 de una semana con un cambio de día y caen a las 17:00 de Nueva York, o se abre una ambigüedad», y su Estado (hacia 668-676) es EN MARCHA y acaba en «La lectura, en su propia rama, cuando el journal tenga la semana: primero la pasada previa, y el lector solo con la copia que vale.»
>  9. Los anexos de un informe viven en docs/validation/anexos/<NOMBRE DEL INFORME>/ (por ejemplo docs/validation/anexos/REJILLA-H4/).
>  10. ADR-0027 §4, con su recuadro de ADR-0090 §2: anclaje_h4 se verifica contra la rejilla H4 real; si no coincide se abre una ambigüedad y el valor no se toca; y no cambia de valor ni de estado.
>  11. El lector entero (sin --solo-validar) sale con 0 con CASA, con NO CASA y con INSUFICIENTE, y con 2 si hay un error; su --salida lleva el mismo texto que imprime, con cada apertura en hora del servidor y en UTC y ningún precio.
>  12. Sin medir por el consultor (lo leyó su auditor; mídelo leyendo el código, sin ejecutar nada): en mql5/Experts/Botsito.mq5 (hacia 47-48) el EA da la vela por escrita aunque la escritura del journal falle, de modo que con el disco lleno puede faltar una apertura sin que quede rastro. Si es CIERTA, va al informe como límite de la lectura y a «Para la orden de cierre» como deuda propuesta; no cambia el criterio ni el veredicto.
>  13. Sin medir por el consultor: que la guardia deje a la sesión lanzar el lector con una carpeta de data/rejilla_h4/ como argumento. El cierre de trabajo/copia-del-journal midió que lo deja con una carpeta de fuera del repo y el guion igual al de main. Si lo niega, no se rodea: lo lanza Aleks con «!» (F2 y F3 dan la orden exacta).
> 0.1 · Las deudas de docs/state/DEUDA.md que nombran lo que esta rama toca (se esperan la :27, y la :26, la :31 y la :110 como «no aplica»; ninguna que la rama pague).
> 0.2 · El auditor-encargo, en el orden de la skill, con la LECTURA copiada.
>
> F1 · D7, antes de nada (va en el commit de la fase 0)
> Estas tres órdenes tienen que salir vacías, y las dos últimas, iguales:
> - git diff --stat 80b6072e stable/F40d-rejilla-h4-servidor -- mql5/
> - git diff --stat 80b6072e main -- mql5/
> - git log --oneline 80b6072e..main -- mql5/
> - git rev-parse main:mql5/Include/Botsito/Capa/Generado.mqh y git rev-parse 80b6072e:mql5/Include/Botsito/Capa/Generado.mqh (el consultor midió 801c53a6bf58281a13e118129c8f2e2d52faee1f en los dos).
> Si alguna no sale así, PARADA.
>
> PARADA DE LA COPIA (tras el commit de la fase 0; es una parada de verdad)
> Dices «Fase 0 y F1 hechas; espero la copia» y esperas. No corre ningún make check mientras Aleks copia. Aleks te dirá el nombre de la carpeta y lo que le imprimió PowerShell (nombres y bytes). Esta parada la responde Aleks, no el consultor: copia su mensaje tal cual al final del encargo y al informe, con la hora de date, bajo una cabecera que diga «Respuesta del consultor a la parada de la copia (la da Aleks)», porque el hook de arranque solo deja de decir que se espera al consultor cuando encuentra esas palabras. Va en el commit de F3.
>
> F2 · La pasada previa (sin commit propio)
> 1. De la carpeta de la copia, sin abrir ningún fichero: sha256sum y wc -l de cada journal_*.jsonl, y que no hay nada más en ella.
> 2. uv run python scripts/leer_rejilla_h4.py data/rejilla_h4/<la carpeta> --commit 80b6072e --solo-validar, con su salida a un fichero de la carpeta de trabajo. Si la guardia lo niega, lo lanza Aleks con «!» y te pega la salida.
> 3. Lees esa salida entera y aplicas D3. Con «COPIA: NO VALE», PARADA: Aleks repite la copia una vez, en otra carpeta nueva, y se dice. Con cualquier «no», o con una cadena_anterior que no sea la esperada, o con un número de arranques distinto de tres, PARADA con la salida copiada.
> 4. Con «COPIA: VALE SALVO EL ULTIMO FICHERO» sigues: el fichero del día en curso no cuenta, y lo dices.
>
> F3 · El lector (un commit, con F2)
> 1. uv run python scripts/leer_rejilla_h4.py data/rejilla_h4/<la misma carpeta> --commit 80b6072e --salida <un fichero de la carpeta de trabajo>. Una sola vez sobre esta copia. Si la guardia lo niega, lo lanza Aleks con «!».
> 2. Copias a docs/validation/anexos/LECTURA-REJILLA-H4/ las dos salidas, tal cual, y la lista de D5. Los ficheros se copian con cp, sin guiones que escriban en el repo; si usas un guion, se ensaya antes en un clon desechable.
> 3. El informe dice el veredicto con las palabras del lector, los recuentos que el propio lector da (días, inicios de día, líneas que no cuentan y por qué) y los huecos de D2 como contexto. Ninguna cuenta hecha a mano sobre el journal.
> 4. Aplicas D6.
>
> F4 · Las dos frases de mql5/JOURNAL.md (un commit; solo si el veredicto fue CASA)
> D7, con sus dos textos. Después: git diff --stat 80b6072e HEAD -- mql5/ da solo mql5/JOURNAL.md, y uv run pytest tests/contract/test_capa_mt5.py -q sigue en verde. Si el diff trae otro fichero, PARADA.
>
> Cada commit: estadiar → make check > make-check.log 2>&1 → leer el log → commit. Cada ejecución, en su propia llamada. Las horas del informe, con date. Las negativas de la guardia se apuntan en el informe en el momento, con su hora, lo que propuso y lo que se hizo; si lo que se hace no es lo que propuso, PARADA.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/lectura-rejilla-h4 y CI de Linux del último commit. Único fallo aceptado: tests/unit/test_cli.py::test_state_check_ok_on_real_repo.
> - Revisor, con el informe terminado y la LECTURA copiada, con este alcance además del suyo: que el veredicto del informe es el del lector, palabra por palabra; que la copia no se abrió ni se validó por otra vía; que no se excluyó ni se añadió ninguna línea a mano; que de mql5/ solo cambió JOURNAL.md y sus dos frases dicen lo medido; y que anclaje_h4 no se tocó. Si arreglas algo tras su pasada, segunda pasada sobre ese diff.
> - Informe docs/validation/LECTURA-REJILLA-H4.md, con lo que pide la skill y además: el relato de la semana frente a lo que enseña la pasada previa (arranques, cadena_anterior, version_ea y build de cada uno); el veredicto; y «Para la orden de cierre» con: el Estado de R6a.8 que propones para la hoja (HECHA, si el veredicto fue CASA, con su cita); si propones un recuadro en ADR-0027 §4 que diga que la verificación está hecha, con su texto (no lo escribas: docs/adr/ está protegido); la línea de deuda de D8 y la de la afirmación 12 si salió CIERTA (docs/state/DEUDA.md está protegido en esta rama: la orden de cierre lo abrirá); lo que la observación de los dos reinicios aporta a la deuda de DEUDA.md:27, sin sacarla; y lo que quede por hacer con la demo antes de que venza la prueba.
> - Frase final del informe y del mensaje: «Rama lista para revisión, NO cerrada.» Esta rama no cierra ni crea el tag: espera la orden de cierre de Aleks.

## Respuesta del consultor a la parada de la copia (la da Aleks)

Dos mensajes de Aleks, copiados tal cual. El primero llegó a las 11:16:47 de Lima (`date`), sin la
carpeta ni la salida de PowerShell y antes de la copia: la sesión no siguió y se los pidió. El
segundo, el que vale, llegó a las 17:30:09 de Lima (`date`).

Primer mensaje (11:16:47):

> Respuesta a la parada de la copia. La carpeta y lo que imprimió PowerShell van arriba. El consultor aprueba tus puntos 1 a 4 tal como los propones: el relato del disco como dice GRABADOR-SIN-BUCLE.md:34 (el error era del encargo, y va a la fila de ERRORES-RECURRENTES del cierre); la frase b) dice también que en ese caso de borde la primera línea del día es cuenta, sin tocar las líneas 127-128; si la pasada previa sale con CRLF, al anexo va el mismo texto con LF, con el sha256 de los dos y declarado como desviación; y lo de anclaje_h4 en parametros.yaml y lo de mql5/ en la hoja van a «Para la orden de cierre». Sigue con F2.

Segundo mensaje (17:30:09):

> C:\Users\USER\Desktop\Bot v3\data\rejilla_h4\copia-20261210-1729
>
> Name                     Length
> ----                     ------
> journal_20261206.jsonl   180180
> journal_20261207.jsonl   428197
> journal_20261208.jsonl   583716
> journal_20261209.jsonl   583716
> journal_20261210.jsonl   423918
> journal_20261211.jsonl    13168
>
> Respuesta a la parada de la copia. La carpeta y lo que imprimió PowerShell van arriba; la copia se hizo a las 17:29 de Lima, con MetaTrader abierto y el EA puesto. Son seis ficheros: el sexto es el del día del servidor que empezó a las 17:00 de Lima, el día en curso. El consultor aprueba tus puntos 1 a 4 tal como los propones: el relato del disco como dice GRABADOR-SIN-BUCLE.md:34 (el error era del encargo, y va a la fila de ERRORES-RECURRENTES del cierre); la frase b) dice también que en ese caso de borde la primera línea del día es cuenta, sin tocar las líneas 127-128; si la pasada previa sale con CRLF, al anexo va el mismo texto con LF, con el sha256 de los dos y declarado como desviación; y lo de anclaje_h4 en parametros.yaml y lo de mql5/ en la hoja van a «Para la orden de cierre». Sigue con F2.

## Orden de cierre (2026-12-10)

Dada por Aleks, recibida a las 20:22:07 de Lima (`date`). Copiada tal cual, como cita.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/lectura-rejilla-h4, tras la revisión del consultor (2026-12-10; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40m-lectura-rejilla-h4. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 92d11ff0 en fix/lectura-rejilla-h4 contra main 396368b2, en el clon del consultor y por su auditor. La rama toca solo rutas de su contrato: el encargo, el informe, sus tres anexos, la fila del día, el Archivo 107, PROJECT_STATE.md, contrato.yaml y mql5/JOURNAL.md; src/, scripts/, tests/, tools/, knowledge/, docs/adr/, docs/plan/, docs/runbooks/, .claude/ y docs/state/DEUDA.md, sin diff. De mql5/ solo cambia JOURNAL.md, en sus dos frases. Leídos los tres anexos enteros: la pasada previa da «COPIA: VALE» con seis ficheros en una sola cadena y tres arranques (ninguna, sigue, sigue), los tres con «si» en el símbolo y en el capa_hash, versión 1.2 y build 6380; el lector da 27 líneas vela_h4, 26 aperturas distintas, las 26 inicio de vela, 6 días de mercado y 5 inicios de día: VEREDICTO: CASA. El informe lo dice con las palabras del lector y no hace ninguna cuenta a mano. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/lectura-rejilla-h4, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama.
> - git status --short vacío; HEAD empieza por 92d11ff0; git rev-parse main origin/main da 396368b2 las dos veces; git log --oneline main..HEAD da 6 commits.
> - El tag stable/F40m-lectura-rejilla-h4 no existe ni en local ni en origin.
> - La rama ya tiene fila de HOLDOUT del 2026-12-10. Si el PASO 1 cae en otro día, la fila de ese día entra en el propio PASO 1; y si el chore(cierre) cae en un día distinto del PASO 1, la suya va antes, en su commit propio, como manda RITUAL.
> - Vale la LECTURA del encargo para todo el cierre: de docs/validation/HOLDOUT-EXPOSICIONES.md, solo el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md; nada de lo que esa lista veta. De docs/plan/HOJA-DE-RUTA.md, solo los tramos que esta orden nombra; de docs/adr/0027, solo «Decision».
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas: el hook de arranque la leería como una sin respuesta. Usa solo la cabecera que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-lectura-rejilla-h4.md, bajo «## Orden de cierre (2026-12-10)», y TAL CUAL en docs/validation/LECTURA-REJILLA-H4.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-10)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Hazlo con Edit; si usas un guion que escriba en el repo, se ensaya ANTES en un clon desechable.
> 2. En mql5/JOURNAL.md, la frase b) de F4 gana, detrás de «`OnTick` de `mql5/Experts/Botsito.mq5`», estas palabras, dentro del mismo paréntesis: «; leído en el código, sin medir en la demo». Nada más de ese fichero. Después, git diff --stat 80b6072e HEAD -- mql5/ tiene que seguir dando solo mql5/JOURNAL.md.
> 3. El recuadro de ADR-0027 (decisión 7) entra aquí, y no en el chore(cierre), porque RITUAL.md no admite un ADR en ese commit; según el auditor del consultor, es el camino que siguió trabajo/kappa-una-particion con ADR-0033 en su PASO 1 (commit 34dc03e7: compruébalo con git show --stat antes de seguirlo, y si no fue así, dímelo). Para eso amplías el contrato, con la autorización de esta orden: en contrato.yaml, «docs/adr/» sale de rutas_protegidas y «docs/adr/0027-los-relojes-con-ftmo-el-dia-de-riesgo-es-civil.md» entra en rutas_permitidas, con un comentario que cite esta orden. Nada más de docs/adr/ se toca. Si el contrato o tests/unit/test_adr.py no lo admiten, te detienes con su mensaje.
> 4. En docs/validation/LECTURA-REJILLA-H4.md, «## Estado» conserva lo que dice (con su «lista para revisión») y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-10.»
> 5. Comprueba con gh el run 48681843322: que es sobre 92d11ff0 y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo. Si falla otro, te detienes.
> 6. git add de los cinco ficheros (el encargo, el informe, mql5/JOURNAL.md, contrato.yaml y el ADR-0027) → make check > make-check.log 2>&1 → lee el log → commit: docs(lectura-rejilla-h4): la revisión del consultor, el recuadro de ADR-0027 §4 y la orden de cierre.
> 7. Dispensa de esta orden, que el registro dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos; la CI de main tras el push atómico es la puerta.
> 8. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · menor · error del consultor en el encargo; lo vio la sesión en la fase 0. El relato decía que el disco C: estuvo lleno «de las 08:49 a hacia las 09:53» del 2026-12-07; la fuente (GRABADOR-SIN-BUCLE.md:34) dice que un fichero creció en ese tramo y que el disco se llenó hacia las 09:53. Venía de adoptar la frase de un auditor sin releer la línea. Lección para el consultor: lo que trae un auditor se relee en la fuente antes de copiarlo a un encargo, también cuando es un relato y no un mecanismo.
> C2 · importa · omisión del consultor. REJILLA-H4.md, «Para la orden de cierre», 11, mandaba repetir las pruebas del script en la primera ocasión en que MetaTrader se cerrara. La ocasión se dio el 2026-12-07 y nadie la recogió, porque vivía solo en un informe cerrado. Lección: una herencia con condición («en la primera ocasión en que…») entra en DEUDA.md con su dueño el día en que se escribe, no se deja en un «Para la orden de cierre».
> C3 · importa · error del consultor; lo vio el revisor (b3). La frase b) de D7 y el punto 13 de REJILLA-H4.md describían el caso de borde del orden sin su condición: solo se da si lo primero que llega en el día nuevo es un tick y no un latido, porque OnTimer mira el cambio de día antes de llamar a AlConectar. Es el patrón 5: una afirmación sobre un mecanismo, escrita sin leer el código entero. El consultor lo ha comprobado ahora en mql5/Experts/Botsito.mq5 (OnTimer y OnTick).
> C4 · menor · error del consultor, fuera del encargo. Dijo a Aleks que la copia traería cinco ficheros; trae seis, porque a las 17:00 de Lima empieza el día siguiente del servidor y el EA abre su fichero. El encargo solo preveía el fichero del día en curso si salía cortado. Lección: al fijar la hora de una copia, se cuenta también el fichero que esa hora abre.
> C5 · de la sesión, declaradas por ella o vistas por su revisor (no cuentan como hallazgos del consultor): la entrega sin terminar en la primera pasada (bloquea, arreglado); dos guiones que escribieron fuera del repo sin ensayo en un clon (desviación 6); dos lecturas fuera de los tramos del encargo (desviación 5); un guion llamado «de solo lectura» que escribía (a1, corregido); y cuatro negativas de la guardia, las cuatro seguidas como proponía.
> Recuento de la 0.0 para la serie: 13 afirmaciones; 13 CIERTAS, cuatro de ellas con matiz (2, 10, 11 y 12) y la 13 medida sin lanzar el lector, y ninguna FALSA. Fuera de la 0.0 llegaron a la sesión dos errores del consultor (C1 y C3).
>
> DECISIONES DEL CONSULTOR
> 1. El veredicto es el del lector: CASA. No se abre ninguna ambigüedad y anclaje_h4 no cambia de valor ni de estado (ADR-0027 §4).
> 2. Desviación 4, aprobada: el sexto fichero, el del día en curso, valida y cuenta, porque el criterio se aplica como está escrito y D1 mandaba leer la copia entera. No se recalcula nada sin él.
> 3. Desviación 7, aprobada: la frase b) se queda con la condición del tick, y con las palabras del PASO 1.2.
> 4. Desviaciones 1, 2, 3, 5 y 6: bastan como están declaradas.
> 5. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 6. Hoja de ruta, tres cambios y nada más:
>    a) El «Estado» de R6a.8 (hacia 668-676) pasa a ser, entero, el texto que propones en «Para la orden de cierre», 1, con dos retoques: quita la frase final «Lo que queda de la demo, en DEUDA.md.» y pon en su lugar «Desde esta rama, `mql5/` de main difiere del commit instalado (`80b6072e`) solo en `mql5/JOURNAL.md`, documentación que no se compila. Lo que queda de la demo, en `docs/state/DEUDA.md`.» El «Qué es» no se toca.
>    b) En A.2 (hacia 772), al final de su «Estado», detrás de «… y R17 queda como riesgo para el ADR de C.», entra esta frase: «Enviado el 2026-12-10 (hilo nuevo, de Aleks a soporte): la pregunta 6 del ticket VDW-DPMWR-965 (A-55); si una petición rechazada cuenta para las 2.000 y qué hace el servidor al pasarse (A-54); el tope de volumen sumado en EURUSD (P-D1, punto 3); qué es la «maximum capital allocation rule» (heredado 27); y si una pendiente stop tampoco reserva margen en el Challenge y en la FTMO Account (ADR-0090 §4). Respuesta pendiente.»
>    c) En la fila F:F17 de la tabla de F01-F35 (hacia 975), «la medida de las órdenes stop, sin correr» pasa a «la medida de las órdenes stop no se corre (decisión del 2026-11-27, A.2)». Nada más de esa fila.
> 7. ADR-0027: entra, tal cual, el recuadro que propones en «Para la orden de cierre», 2, dentro de su punto 4 de «Decision», detrás del recuadro de la enmienda de ADR-0090 §2 (el que acaba en «`anclaje_h4` no cambia de valor ni de estado.»), separado de él por una línea en blanco, antes del punto 5 y con la misma sangría que ese recuadro. Es un recuadro que no reescribe el cuerpo. Va en el PASO 1 (punto 3), no en el chore(cierre). Nada más de docs/adr/.
> 8. Deuda: ninguna sale, y la línea 27 no se toca (es una línea acortada; lo que aportan los dos reinicios queda en tu informe, «Para la orden de cierre», 5). Entran cuatro líneas nuevas al final de docs/state/DEUDA.md, en este orden y exactamente estas:
> - Las pruebas del script de la capa (BotsitoPruebasCapa.mq5) siguen sin repetirse en el build 6380 en el que corre el EA (REJILLA-H4.md, «Para la orden de cierre», 11): las ocasiones del 2026-12-07 y del 2026-12-10 no se aprovecharon (LECTURA-REJILLA-H4.md, D8). Dueño: el desmontaje de la demo, antes de que venza la prueba (hacia el 2026-12-17), con el mismo .ex5, el golden v3 y el build del día apuntado.
> - El EA v3 da la vela H4 por escrita aunque JournalEscribir falle (mql5/Experts/Botsito.mq5, EscribirVelaH4, no mira lo que devuelve, y g_ultima_h4 impide reintentarla en esa sesión del EA): con el disco lleno puede faltar una apertura sin rastro en el journal. Solo resta aperturas. Qué hace MQL5 con el disco lleno no está medido (LECTURA-REJILLA-H4.md, 0.0, afirmación 12). Dueño: la próxima rama que toque el EA.
> - Las descripciones de anclaje_h4 y de broker_dst en knowledge/spec/parametros.yaml quedan viejas: la primera dice que la verificación contra la rejilla H4 real sigue sin hacer y la segunda, que la mide R6a.8; la hizo trabajo/lectura-rejilla-h4 (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 7). Dueño: la próxima rama con knowledge/spec/ en su contrato, sin tocar valor ni estado.
> - REJILLA-H4.md, «Para la orden de cierre», 13, describe el caso de borde del orden sin la condición del tick, y pide un recuadro de corrección; y mql5/JOURNAL.md:10 dice «cualquier cosa» donde la regla es la de las constantes del formato (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 11 y 12). Dueño: la próxima rama que toque mql5/JOURNAL.md.
> 9. Las filas de HOLDOUT de la rama se quedan con «No». Esta orden no declara ninguna exposición del consultor ni de sus auditores: los anexos traen horas de apertura de velas del servidor de la demo, sin precios, y no son material del trader.
> 10. Lo que «Para la orden de cierre» dice del desmontaje (punto 6) y de RUMBO §6 (punto 9) no cambia nada en este cierre: el desmontaje tiene su propio encargo.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el registro del cierre con la forma del de trabajo/copia-del-journal (la orden, el tag con stable/F40m-lectura-rejilla-h4^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ (los del informe, «La CI de Linux») y la dispensa del PASO 1.7, las dos pasadas del revisor, las siete desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C5 y las decisiones 1 a 10);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena», con el modelo del revisor leído de su fichero: las dos pasadas con sus recuentos, leídos del informe; lo que el revisor vio y era del consultor: C3; lo que vio la sesión en la fase 0: C1; C2 y C4, del consultor y fuera de la rama; C5 no cuenta; las lecciones de C1, C2, C3 y C4; y el recuento de la 0.0;
> - docs/plan/HOJA-DE-RUTA.md: los tres cambios de la decisión 6;
> - docs/state/DEUDA.md: las cuatro líneas de la decisión 8.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py, test_project_state_rutas.py, test_hoja_de_ruta.py o test_documentos_vivos.py fallan por lo que mandan las decisiones 6 y 8, te detienes con el mensaje del test: no reescribas nada por tu cuenta. Si lo que falla es que R6a.8 pasa a HECHA con una referencia que sigue viva, dime cuál.
> git log --oneline main..trabajo/lectura-rejilla-h4 tiene que dar 8 commits (los 6 de la entrega, el PASO 1 y el chore(cierre)); 9 si hizo falta un commit con la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/lectura-rejilla-h4: la lectura de R6a.8, VEREDICTO: CASA (26 aperturas H4 del servidor de la demo, todas en la rejilla de anclaje_h4; 6 días de mercado y 5 inicios de día)
> Tag anotado stable/F40m-lectura-rejilla-h4 con este mensaje:
> F40m · la rejilla H4 real del servidor casa con anclaje_h4
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40l-copia-del-journal (ad8f5de6)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing, ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/lectura-rejilla-h4, cerrada en main (stable/F40m-lectura-rejilla-h4).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/lectura-rejilla-h4 en origin.
>
> MENSAJE FINAL
> El que manda Artefacto de cerrar-rama (sha final de main, tag, run de la CI de main y su conclusion, ramas que quedan, tamaño de PROJECT_STATE.md y viñetas de DEUDA.md, que tienen que ser 94), y una cosa más que pide esta orden: el sha del merge.
