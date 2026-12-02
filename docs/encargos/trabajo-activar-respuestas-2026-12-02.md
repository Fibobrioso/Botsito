# Encargo · trabajo/activar-respuestas-2026-12-02

Dado por Aleks (consultor) el 2026-12-02, con su añadido de las 09:15 (hora de Lima) en el mismo mensaje. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DEL CONSULTOR (2026-12-02) · rama trabajo/activar-respuestas-2026-12-02 · tag al cerrar: stable/F39x-activar-respuestas · tramo R4 (la F de la Next Action), con pagos pequeños de G.2, Technical Debt y FTMO
>
> Antes de nada, revisa /model (Opus 5.5, alto) y arranca Claude Code con CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1. Ábrela HOY, 2026-12-02: la fila de HOLDOUT de 0.1 tiene que ser de este día (ADR-0100 §2: lo que el trader enseña por su cuenta se declara el mismo día). Si la abres otro día, esa fila va como escrita tarde y lo declaras como desviación.
>
> ÍNDICE
> 0. Base, apertura y contrato
> 1. Objetivo y qué no cambia
> 2. Fase 0 (0.0 afirmaciones; 0.1 a 0.5)
> 3. Bloque A · Ingesta del vídeo del trader → PARADA 1 (Aleks escucha)
> 4. Bloque B · Activación de A-35, A-43 y A-58 (con mi respuesta a la PARADA 1)
> 5. Bloque C · Pagos pequeños (mapa del Escritorio, FTMO, deuda, J)
> 6. Para la orden de cierre
> 7. Informe, CI, revisor y entrega
>
> ═══════════════════════════════════════
> 0. BASE, APERTURA Y CONTRATO
> ═══════════════════════════════════════
> - Base: main en c8347551 (commit de estado sobre el merge 522a2b96 del tag stable/F39w-respuestas-trader), sin ninguna otra rama. Aleks dio la CI de main sobre c8347551, run 46757239892, success: compruébalo con un gh run view suelto y copia al informe el que veas; si no está en verde, PARADA antes de abrir.
> - Abre con /abrir-rama trabajo/activar-respuestas-2026-12-02: el encargo tal cual en docs/encargos/trabajo-activar-respuestas-2026-12-02.md, contrato.yaml y el Archivo de PROJECT_STATE en HISTORIA.
> - PROJECT_STATE está en 24 723 bytes y el tope es 25 000: la cabecera de la rama lo deja a unos 10 bytes del tope. Ninguna línea nueva entra en PROJECT_STATE en la rama; si la tabla Known Ambiguities o Tests Currently Passing lo hacen crecer, propón antes el recorte con los criterios de docs/state/README.md.
> - Contrato, riesgo alto. Lista blanca, y lo protegido manda: cada ruta de aquí sale además de rutas_protegidas en el commit que la necesita, nunca antes.
>   - Lo que abrir-rama exige siempre: docs/encargos/, contrato.yaml, PROJECT_STATE.md (lo que cambia la apertura, la tabla Known Ambiguities y Tests Currently Passing), docs/state/HISTORIA.md, el artefacto docs/validation/ACTIVAR-RESPUESTAS-2026-12-02.md, docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/ y docs/validation/HOLDOUT-EXPOSICIONES.md.
>   - Bloque A: knowledge/corpus/fuentes.yaml y knowledge/corpus/manifest.yaml.
>   - Bloque B: knowledge/spec/, knowledge/feedback/2026-11-20-sesion-08/ (solo esa carpeta), docs/spec/ (lo que escribe spec docs --escribir), tests/, scripts/hoja_preguntas.py, docs/adr/ (solo 0045, 0054, 0062, 0084 y 0094, para recuadros fechados, y las filas de README.md que nombren su estado), docs/runbooks/ACTIVAR-A35-A44.md (solo una NOTA nueva en la cabecera; las que ya lleva no se editan) y src/botsito/domain/pivotes_m15.py y src/botsito/domain/sesgo.py (solo docstrings y comentarios, B.6).
>   - Bloque C: docs/validation/FTMO-REGLAS.md (solo un recuadro).
>   - Si una decisión pide otra ruta, PARADA de esa parte. Ningún ADR nuevo: no declares ninguno.
> - Lecciones que aplican:
>   - La fila de HOLDOUT-EXPOSICIONES de cada día va ANTES del primer make check o de la primera corrida de ese día.
>   - Toda frase del tipo «la herramienta X da Y» se mide antes de escribirla.
>   - Lo que escribas en el corpus se ensaya antes en un clon desechable.
>   - Si la guardia te niega algo legítimo, no la rodees: dale a Aleks la orden exacta para teclear con «!» (toda ruta de Windows entre comillas, también dentro de una opción).
>   - Nunca a la vez una corrida del arnés y un make check.
>   - Si un make check muere por memoria («system running low on memory»), espera a que acabe lo que corre y repite una sola vez.
>
> ═══════════════════════════════════════
> 1. OBJETIVO Y QUÉ NO CAMBIA
> ═══════════════════════════════════════
> Objetivo: que entre al repo la respuesta en vídeo del trader del 2026-12-02 a las tres preguntas cortas del consultor; que la spec diga lo que el trader haya dicho como regla general, con el método de ADR-0093 §4; y que entren el mapa del Escritorio, lo comprobado de FTMO, una deuda pequeña y la decisión de proceso sobre la J.
>
> Qué no cambia:
> - El motor: ninguna línea de código de src/botsito/engine ni de src/botsito/domain. En domain solo docstrings y comentarios (B.6). Si una respuesta pide cambiar el motor, es PARADA, y ese cambio va a otra rama.
> - A-13, A-48, A-53 y A-59: ni estado ni valor. Para A-48, solo la línea «RESPONDIDA EN PARTE» de B.5.
> - La preparación de la sesión siguiente (R4.6) NO es de esta rama: va en la suya, con la deuda de las láminas (PROJECT_STATE.md:158). Aquí no se generan láminas, no se toca scripts/transcribir_sesion.py y SESION_EN_CURSO sigue en "08".
> - Nada de la rama de julio de 2024 ni del recuadro de enero (ADR-0100 §2): va al D0 de la rama de julio. El literal de lo que el trader escribió sobre el aspa no entra en ningún fichero (RESPUESTAS-TRADER-2026-12-01.md, 0.1 c).
> - El vídeo de mapeo del trader (recibido el 2026-11-18) sigue sin abrir y fuera del repo.
> - docs/plan/PIVOTES-SESION-7.yaml, PREREGISTRO.md y criterio_fidelidad.yaml no se tocan. El Marcador no gana fila. Ninguna salida del arnés se commitea como línea base. El pivote no se lee aquí.
> - Ninguna cifra dentro de una forma ejecutable (ADR-0002). El delta de julio no elige nada (ADR-0093 §4).
> - La Next Action, la Technical Debt y la hoja de ruta no se tocan en la rama: sus líneas se preparan en el informe para el commit del contrato del cierre.
> - El Makefile, .claude/ y la guardia de Claude Code no se tocan. kit hoja, hoja_docx.py y knowledge/cases/kit/ tampoco (C.4).
>
> ═══════════════════════════════════════
> 2. FASE 0 (skill fase-cero, con el subagente auditor-encargo al empezar). No escribe en el repo salvo la apertura y la fila de HOLDOUT.
> ═══════════════════════════════════════
>
> 0.0 · AFIRMACIONES DEL CONSULTOR. Mide cada una en la laptop y márcala CIERTA, FALSA o MATIZ con su evidencia (fichero:línea o salida de comando), antes de nada más. Una FALSA que cambie lo que hay que hacer es PARADA de esa parte.
> Base y material
>  1. main está en c8347551, commit de estado sobre el merge 522a2b96 (stable/F39w-respuestas-trader), y ningún tag stable/F39x* existe ni en local ni en origin.
>  2. En C:\Users\USER\Desktop\respuestas-trader-2026-12-02\ hay un solo fichero, el vídeo del trader. Según Aleks dura 12:15, llegó por WhatsApp hacia las 08:33 (hora de Lima) del 2026-12-02 y sin texto ni capturas. Mide su nombre, sus bytes, su sha256 y su duración con ffprobe (solo metadatos).
>  3. scripts/transcribir_sesion.py tiene el modo --suelto (docstring hacia :42-61; excluyente con --video, hacia :680-694) y EXTENSIONES_AUDIO incluye .mp4 (hacia :97).
>  4. knowledge/corpus/fuentes.yaml describe «Mensajes del trader» en un párrafo dentro de «Material adicional de su operativa» (de :397 a :490), y manifest.yaml ya trae los ficheros de esa carpeta del 2026-12-01 (las notas hacia :176-204).
> Ambigüedades y parámetros
>  5. En knowledge/spec/ambiguedades.yaml, A-35, A-43 y A-58 están ABIERTA; A-35 es bloqueante y A-43 y A-58 no. tests/unit/test_kit.py:380 es `assert abiertas == {"A-35"}`.
>  6. En parametros.yaml: liquidez_m15_mecha_que_vuelve = solo_la_contraria (DEFAULT_AMBIGUOUS; opciones no_mueve, solo_la_contraria y cualquier_mecha); sesgo_h4_rango_nuevo = vela_que_rompe_con_su_color (DEFAULT_AMBIGUOUS; opciones vela_que_rompe_con_su_color y otra); toma_antes_de_la_ventana = cuenta (CONFIRMED, fuente fb-2026-10-04-sesion-04-c3d0c855); sesgo_h4_criterio_ruptura = mecha (CONFIRMED). Ninguno de los cuatro está en ENTRAN de src/botsito/mql5bridge/generar_capa.py.
>  7. docs/sesion-7/PREGUNTAS-7B.md, «Para Aleks»: S-1 (hacia :146-155): (a) → solo_la_contraria y, con «siempre», cierra A-35 con «un CORRECT que lo fija»; «otra» → sigue abierta. S-4 (hacia :270-277): (a) en los dos dibujos → vela_que_rompe_con_su_color y, con «siempre», cierra A-58; «a veces en otro gráfico» → sigue abierta; cualquier otra respuesta → `otra`, con un ADR que enmiende ADR-0094.
>  8. SESION-08-EXTRACCION.md: §3.4 da el dibujo 2 de S-4 por contestado (su fila de §6 dice «en parte»); «siempre … H4» es ev-v20-005723-f1eff54a; la ruptura por abajo ([57:42]–[57:50]) no tiene ítem. §3.1: lo citable de S-1 es ev-v20-000138-82b9ab6a y ev-v20-000251-9f6188aa. ev-v17-001847-4e7b7c0b (sesión 6, tema nivel_congelado_al_tomarse) dice, del bajo de M15, «es todo igual pero al revés».
>  9. ev-v19-012529-685ae24d y ev-v19-012650-4f9f20ec (sesión 7a) dicen que una mitigación antes de las 7 no es válida. ACTIVAR-SESION-07.md, hacia :643 y :657, mandaba llevarlas a la siguiente pregunta de A-43.
> 10. ev-v15-000553-9d95178a (A-35, caso ii) quedó sin CORRECT y en tensión (recuadro de ADR-0084, :58-77; parametros.yaml hacia :627).
> 11. docs/runbooks/SESION-DE-PREGUNTAS.md, hacia :259-261: una respuesta a medias, con un ejemplo o en dos sentidos no cierra nada, y una bloqueante no la cierra el consultor por decisión: solo el trader.
> 12. Para ratificar un valor por defecto hay dos precedentes: CONFIRM con valor (fb-2026-10-04-sesion-04-d2e84172) y RESOLVE_UNKNOWN sobre el parámetro (A-20, fb-2026-09-09-sesion-01-1b2203b0). El CORRECT de S-1 en la 7a (fb-2026-11-16-sesion-07-33fdaa6c) es sobre la regla RN-003, no sobre un parámetro.
> 13. src/botsito/feedback/modelo.py: un medio que no es escrito exige grabacion, t0 y t1 (hacia :324-330); trader_grabado solo prohíbe escrito (hacia :312-313); recibido_el anterior a fecha falla (hacia :303-307); la grabación tiene que estar inventariada (hacia :455-456), y vale cualquier ruta de `ficheros` del manifiesto, sin entrada vN (validation/knowledge.py hacia :77-89); t1 no se comprueba contra la duración de un fichero que no es de `videos`. knowledge/feedback/2026-11-20-sesion-08/ no existe.
> Lo que congela el estado de hoy
> 14. tests/unit/test_en_parte_no_se_cierra.py: EXTRACCIONES lee solo docs/validation/SESION-0*-EXTRACCION.md, ordenadas por nombre (:15); la última manda (:44-52); veredictos() lee la última sección con «Tabla» del fichero; solo_en_parte() devuelve hoy A-13, A-43 y A-53; :108 y :149-150 exigen A-35 y A-43 ABIERTAS.
> 15. También congelan A-35, A-43 o A-58: test_kit.py:332 (EN_PARTE_SESION_4) con :459-473; test_spec_fidelidad.py:468-473; test_mecha_que_vuelve.py:96-105; scripts/hoja_preguntas.py:59 y tests/unit/test_hoja_preguntas.py:31; y el comentario de tests/unit/test_sesgo_rango.py:116.
> 16. Las nombran como ABIERTA o LECTURA DEL CONSULTOR: los recuadros de §2 (:58-77) y de §5 (:123-126) de ADR-0084; ADR-0094 §2 b), c) y d); ADR-0045:24 y ADR-0054:40 (A-35); ADR-0062:30 (A-43, en el cuerpo); las filas de docs/adr/README.md; src/botsito/domain/pivotes_m15.py:2, :28 y :32; src/botsito/domain/sesgo.py:14, :18, :152 y :157; strategy_spec.yaml hacia :69, :194, :615, :625-631, :1129 y de :1307 a :1360; y la NOTA del 2026-11-05 de docs/runbooks/ACTIVAR-A35-A44.md (:37-38).
> 17. tests/unit/test_kit.py:705-707: el docstring de _autorizar dice que el PREREGISTRO del proyecto sigue vacío a propósito, que es viejo desde ADR-0096 (Technical Debt, PROJECT_STATE.md:157).
> La corrida de julio
> 18. Desde stable/F39l-recorrida-construccion-3 hasta main, de src/botsito/engine, src/botsito/domain, knowledge/spec, knowledge/cuentas y config solo cambió knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml, y sus datos nuevos son de 2025. La fila de 2026-07 de docs/validation/anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt da T0 10, P5 18 y P6 en sesión 2. El recuadro del 2026-11-18 de ADR-0093 §4 (:109-130) da como control «OK: 14 y 39», con las filas de RECORRIDA-2.
> Pagos pequeños
> 19. C:\Users\USER\Desktop\Bot v3 - archivo\_manifiesto\MAPA-ESCRITORIO-2026-12-01.csv tiene 8060 bytes y sha256 f64c5e6ae405e3ff5d02dc725576b7decfe5d797eafcd58a949ec8d4c005dd74. Está en UTF-8 con CRLF y sin BOM, con separador «;», cabecera ruta_vieja;ruta_nueva;ficheros;bytes;estado y 53 filas, todas «movido y verificado». Pasado a LF, su sha256 es 13be0b56b559d8f393067c518f5dd0c3060b9ebb9d8c918134cfc0e73d944e1d. .gitattributes tiene `* text=auto eol=lf`, y test_no_crlf_in_tracked_text_files incluye .csv.
> 20. docs/validation/FTMO-REGLAS.md:56 (R9) cita el apalancamiento de la FAQ «Account specifications» (Standard hasta 1:100 y Swing hasta 1:30), y :58 (R11) da `"maxTradeVolume": 100` de la API para EURUSD.
> 21. La J está en PROJECT_STATE.md:36, y G.2 en docs/plan/HOJA-DE-RUTA.md:809-812 con «Refs: NA:J». HISTORIA ya trae un registro «# Next Action HECHA · J» (hacia :6463; letra reutilizada). En src/botsito/cases/hoja_docx.py, bloque_pregunta (:373-380) exige para cada pregunta una entrada en knowledge/cases/kit/contexto_preguntas.yaml, que no trae ninguna de las ambigüedades abiertas de hoy (A-13, A-35, A-43, A-48, A-53, A-58 y A-59); y el `cierre` de ese yaml (hacia :488-489) lleva «(pregunta P-03)» y «Las tres preguntas bloqueantes» escritos a mano.
> 22. RESPUESTAS-TRADER-2026-12-01.md (hacia :581) manda a la activación «el fb- de cada respuesta» de A-35, A-43, A-48 y A-58.
>
> 0.1 · LA FILA DE HOLDOUT DEL DÍA, antes del primer make check. Lleva:
>   (a) que el consultor no ha visto ni oído el vídeo;
>   (b) que Aleks escuchó el primer minuto (si miró o no la pantalla, lo dice en la PARADA 1, pregunta 2) y que el trader dice ahí que enseña los primeros días de julio para ejemplificar en el gráfico; el año, lo dirá Aleks en la PARADA 1;
>   (c) lo que leas tú, paso a paso.
> 0.2 · Herencias: busca «A-35», «A-43», «A-58», «A-48», «kit hoja», «G.2», «G.9», «mapa del Escritorio», «FTMO-REGLAS» y «docstring» en PROJECT_STATE.md, el final de HISTORIA, docs/plan/, docs/runbooks/, RESPUESTAS-TRADER-2026-12-01.md, ACTIVAR-SESION-08.md y RECORRIDA-CONSTRUCCION-3.md. Todo lo que se deje a esta rama entra en ella o se dice por qué no. Dos que NO son de esta rama, y se dicen: lo que queda de G.9 (las guardias y el README de feedback) y la deuda de las láminas (PROJECT_STATE.md:158), que es de la rama de la preparación.
> 0.3 · Para A-43: qué hace hoy el motor cuando el precio toma una liquidez de M15 antes de la primera sesión y no la vuelve a tomar después de las 7, y qué hace cuando la toma a las 6:45, vuelve y la vuelve a tomar a las 7:20 (¿abre escenario y deja operar, o la da por gastada?). Léelo en el código (RN-004, ADR-0066, A-46) con su línea y compruébalo con un test sintético en el scratchpad, sin commitearlo.
> 0.4 · Para la guardia de «en parte»: dónde más se vigila que una «en parte» no se cierre o se leen las tablas finales de las extracciones (src/ y tests/: validation/knowledge.py y problemas_d de tests/unit/test_hoja_de_ruta.py, hacia :224, incluidos), y qué cambio mínimo le dejaría leer también la tabla de veredictos del informe de esta rama DESPUÉS de todas las extracciones de sesión, con un orden explícito y no el del nombre del fichero (por nombre, el informe quedaría antes que SESION-0* y SESION-06 seguiría mandando).
> 0.5 · El tiempo y la memoria: lo que tarda la corrida de julio y el PICO DE MEMORIA del último make check.
>
> ═══════════════════════════════════════
> 3. BLOQUE A · INGESTA DEL VÍDEO → PARADA 1
> ═══════════════════════════════════════
> Lo que llegó: el vídeo de 0.0.2. Lo que se le preguntó al trader: el WhatsApp del consultor del 2026-12-01 (su texto y su hora de envío los da Aleks en la PARADA 1, pregunta 4). En resumen:
>  (1) S-1: si su alto de M15 se queda donde estaba siempre, también con varias velas seguidas y en un bajo al revés;
>  (2) S-4: si el rango nuevo va siempre del alto al bajo de la vela que rompe y cierra de su color, y si por abajo es igual al revés;
>  (3) A-43, con la secuencia de las 6:45 y las 7:20 y lo que dijo en la 7a.
>
> A.1 · Medir: el nombre, los bytes, el sha256 y la duración del vídeo (0.0.2). No abras el vídeo ni ninguna imagen suya. NINGÚN FOTOGRAMA en esta rama: el trader dice que enseña los primeros días de julio y no sabemos de qué año. Julio de 2024 es el mes del backtest con costes que aún no ha llegado (ADR-0100), y octubre y noviembre de 2026 están reservados.
> A.2 · Transcribir: desde la raíz del repo, con `uv run python scripts/transcribir_sesion.py --audio "<ruta del vídeo en el Escritorio>" --suelto`, sobre el fichero del Escritorio (no sobre una copia del corpus). Si la guardia lo niega, la orden para Aleks con «!». Lees SOLO la .filtrada.md y el .registro.txt; la cruda y la carpeta -trabajo/ no se leen. En el informe: la duración del registro frente a la de A.1 (tolerancia de 0,5 s), los segmentos, los ocultos por motivo (solo recuentos) y el sha256 de la filtrada.
> A.3 · Resultados y meses en la voz: si un segmento visible dice el resultado de una operación (ganada, perdida, objetivo, stop, saldo, R, dinero o qué marca el aspa), no se copia a ningún fichero: se cuenta y se declara en la fila de HOLDOUT del día, sin su texto. Si la voz sitúa el ejemplo en un año que no es 2026, o en un mes que no es de construcción, ese intervalo no se cita y se declara.
> A.4 · El mapa (antes de la PARADA): por cada intervalo de la filtrada, a qué pregunta responde (1, 2, 3 o ninguna) y, por pregunta, qué dice en cada punto:
>   - (1): siempre; varias velas; el bajo;
>   - (2): siempre; al revés;
>   - (3): la de las 6:45; la de las 7:20; si no vuelve a tomarla; y si se refiere a lo que dijo en la 7a.
>   Marca cada punto CONTESTA, EN PARTE o NO LO DICE, sin interpretar. Señala las frases que dependen del gráfico («aquí», «esta vela») y los intervalos tapados, en mm:ss–mm:ss, para que Aleks los escuche.
> A.5 · El corpus (tras la PARADA 1, con el nombre que fije el consultor): `cp -n` del vídeo a corpus/Estrategia del trader/Material adicional de su operativa/Mensajes del trader/, con un nombre de la forma video-whatsapp-2026-12-02-<HHMM>-respuestas.mp4. Vuelve a calcular el sha256; si no casa, PARADA. Antes, `corpus inventory` en un clon desechable, por la vía de RESPUESTAS-TRADER-2026-12-01 (D2). En la rama, el diff de manifest.yaml es una entrada nueva más el bloque resumen, sin la línea raiz:; cualquier otra línea (también la de ffprobe, si cambió de versión), PARADA. Después, `uv run botsito corpus check --hashes`. Sin entrada vN en fuentes.yaml: es un mensaje del trader, no un vídeo de sesión. El párrafo «Mensajes del trader» de fuentes.yaml se amplía con la forma de la ampliación del 2026-12-01: qué entra, la fecha, a qué responde, que ningún fotograma se ha abierto y que la transcripción queda fuera del repo, nombrada por el sha256 de su filtrada.
>
> PARADA 1. Entrega 0.0 (con el recuento de FALSAS: esta rama es la tercera de la serie de la 0.0), 0.1 a 0.5, A.1 a A.4 y las frases que el informe citaría (minuto y texto de la filtrada). Y estas preguntas a Aleks, copiadas tal cual:
> 1. «Escucha el vídeo entero, solo el audio y con la pantalla tapada. ¿Cada frase dice lo que transcribe el ASR? Corrige lo que no. De los intervalos tapados, ¿qué dice? No me digas resultados de ninguna operación.»
> 2. «¿De qué año y de qué días de julio dice que son los gráficos que enseña? ¿Nombra algún otro mes o día? ¿Dice algún resultado? Solo sí o no. Y en el primer minuto de esta mañana, ¿miraste la pantalla? Si la miraste, ¿qué fecha o qué mes se veía, si se veía alguno?»
> 3. «Para cada pregunta, con sus palabras: S-1, ¿dice "siempre"? ¿Qué dice de varias velas seguidas y del bajo? S-4, ¿dice "siempre"? ¿Qué dice de la ruptura por abajo? A-43, ¿con cuál busca entrada: la de las 6:45, la de las 7:20 o ninguna? ¿Y si solo la toma a las 6:45? ¿Dice algo de lo que dijo en la 7a?»
> 4. «Pega el WhatsApp que le mandaste ayer tal como salió y dime a qué hora lo enviaste.»
> 5. «¿A qué hora escuchaste el vídeo?»
> Mientras esperas la PARADA 1, haz el bloque C: no depende de ella.
>
> ═══════════════════════════════════════
> 4. BLOQUE B · ACTIVACIÓN (con mi respuesta a la PARADA 1)
> ═══════════════════════════════════════
> El destino de cada ambigüedad (RESUELTA, CONFIRMED con la ambigüedad ABIERTA, o SIGUE ABIERTA) lo doy yo en la respuesta a la PARADA 1, con estas reglas, que ya quedan fijadas:
> - RESUELTA solo si el propio trader da la regla general: «siempre», o una regla dicha como regla. Nunca por lectura del consultor (0.0.11). Lo que diga a medias o con un ejemplo deja la ambigüedad ABIERTA, y el valor de su parámetro puede pasar a CONFIRMED si el trader dijo ese valor (el precedente de liquidez_m15_pivote_formado, sesión 5), con la desviación declarada.
> - Si una respuesta contradice algo ya fijado o algo que dijo antes (A-43 frente a ev-v19-012529 y ev-v19-012650, y frente a toma_antes_de_la_ventana = cuenta; A-35 frente a ev-v15-000553), no se pisa: va a mi respuesta con las dos fuentes.
> - Si una respuesta pide cambiar el motor, PARADA de esa parte.
>
> B.1 · Los registros de feedback: id de sesión 2026-11-20-sesion-08 y --fecha 2026-11-20. S-1 y S-4 son preguntas de la 7b; A-43 no se preguntó en ella (es la B-13 de «las que no caben», PREGUNTAS-7B.md §3) y se archiva ahí con el precedente de A-42, y el informe lo dice. Además: --recibido-el 2026-12-02, --procedencia trader_grabado, --medio video, --grabacion con la ruta del vídeo tal como la escribe manifest.yaml, y t0 y t1 del segmento de la filtrada que contiene el literal; como nada comprueba t1 contra la duración (0.0.13), compruébalo tú contra la de A.1 y ponlo en el informe. La --respuesta lleva el texto confirmado por Aleks (si lo corrigió, su versión), y --registrado-por "aleks (escuchado el 2026-12-02 a las <hora>; corrige el ASR donde hizo falta)". Sobre la ambigüedad, RESOLVE_UNKNOWN; sobre un parámetro que pase a CONFIRMED, CONFIRM con valor (0.0.12; desviación declarada del «un CORRECT que lo fija» de PREGUNTAS-7B.md, porque el valor no cambia), o lo que feedback apply acepte, y lo dices. Cada respuesta en su propio commit, con feedback apply --check primero, knowledge validate, spec_version, spec manifest --escribir, spec docs --escribir y el trailer Fuente: en el cuerpo con los fb- nuevos.
>   DESVIACIÓN DECLARADA de la herencia de 0.0.22: las notas del 2026-12-01 no llevan cada una su fb-. Se citan en las descripciones como antecedente (RESPUESTAS-TRADER-2026-12-01.md, «Los literales (D1)»), y solo llevan fb- las que yo diga en mi respuesta a la PARADA 1, porque marcaron «otra» sin «siempre» y la respuesta que decide es la del vídeo.
> B.2 · Los cinco sitios de AMBIGUEDADES.md para cada una que se cierre, más test_kit.py, más todo lo de 0.0.15 y 0.0.16 que la nombre. Los tests que exigen el estado viejo cambian de sentido A PROPÓSITO (el precedente es A-44, el 2026-11-05), y el commit y el informe lo dicen.
> B.3 · Los recuadros fechados de los ADR de 0.0.16 que cambien (el cuerpo no se toca; en ADR-0062, recuadro junto al pasaje) y sus filas de docs/adr/README.md. En ACTIVAR-A35-A44.md, una NOTA nueva en la cabecera si A-35 se cierra, sin editar la del 2026-11-05. Las líneas de strategy_spec.yaml de 0.0.16, con spec_version.
> B.4 · La guardia de «en parte», solo si A-43 se cierra: con el cambio mínimo de 0.4, en su propio commit y antes del de A-43, la guardia lee también la tabla de veredictos de este informe, después de todas las extracciones de sesión y con el orden escrito en el test. La tabla del informe lleva las columnas de una extracción (Código | Ambigüedad | … | Propuesta) y va en la ÚLTIMA sección del informe cuyo título contenga «Tabla»: ni el informe del revisor ni ninguna sección posterior llevan esa palabra en un título. Tests que rompen a propósito: una RESUELTA cuya última tabla dice «en parte» falla; con «resuelve», pasa; y el informe colocado antes de SESION-06 falla. EN_PARTE_SESION_4 de test_kit.py cambia a la vista. Si A-43 no se cierra, la guardia no se toca.
> B.5 · A-48: su texto gana una línea «RESPONDIDA EN PARTE por WhatsApp el 2026-12-01», con los dos literales de la nota de las 7:13 (00:00 y 00:27; RESPUESTAS-TRADER-2026-12-01.md hacia :503-504) y su nota. Sin fb- (no hay acción para una respuesta que no elige; es parte de la desviación de B.1).
> B.6 · Los docstrings y comentarios de domain (0.0.16) que no sean ciertos al acabar B.2 se corrigen, también los que ya eran viejos (pivotes_m15.py:32), y nada más: el diff de esos dos ficheros solo toca líneas de comentario o de docstring (compruébalo y pon la evidencia), y ningún test cambia por ellos. Lo mismo el comentario de test_sesgo_rango.py:116.
> B.7 · D0, LA CORRIDA DE JULIO (ADR-0093 §4, recuadro del 2026-11-18). Las tres órdenes, cada una suelta, desde la raíz y sobre código commiteado. Las salidas del arnés van a data/activar-respuestas-2026-12-02/, y a los anexos (con su README antes de correr) solo las de pivote_julio.py y delta_julio.py.
>   - CONTROL, en la fase 0 y antes de tocar nada (etiqueta base, código de main): tiene que reproducir la fila de 2026-07 de RECORRIDA-CONSTRUCCION-3 (0.0.18), fila por fila con delta_julio.py. Es una DESVIACIÓN DECLARADA del recuadro, que nombra RECORRIDA-2 («OK: 14 y 39»): la línea base vigente es la de RECORRIDA-3, porque desde ella el motor no ha cambiado (0.0.18). Si no reproduce, PARADA, y no corras más.
>   - FINAL (etiqueta final), sobre el último commit con spec del bloque B.
>   - FILAS DECLARADAS ANTES: las da mi respuesta a la PARADA 1. Si ningún valor cambia, son cero, y CASA si delta_julio.py da cero; si no, PARADA, y no se retoca nada.
>   - Lo que cada corrida lee para calentar va a la fila de HOLDOUT del día, antes de correr.
>
> ═══════════════════════════════════════
> 5. BLOQUE C · PAGOS PEQUEÑOS (cada uno en su commit)
> ═══════════════════════════════════════
> C.1 · El mapa del Escritorio. El 2026-12-01 Aleks movió 53 elementos del Escritorio a «Desktop\Bot v3 - archivo\» y «Desktop\2026-II UP\», con el guion del consultor ordenar-escritorio-2026-12-01.ps1, verificados por sha256: 10 330 ficheros y 0 distintos. Bot v3, Backtest-costes-2024 y TRADING no se movieron.
>   - `cp -n` de MAPA-ESCRITORIO-2026-12-01.csv (0.0.19) a docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/, sin abrir nada más de esa carpeta, y pásalo a LF.
>   - El README del anexo y una sección del informe, «Las rutas del Escritorio desde el 2026-12-01», dicen qué es, de dónde sale y los dos sha256, y que una ruta del Escritorio citada en un documento anterior se busca en su columna ruta_vieja.
>   - El MANIFIESTO por fichero no entra, ni ningún otro fichero de _manifiesto. Los documentos cerrados no se tocan. Si una guardia se queja del CSV, PARADA de esta parte, sin editarlo.
> C.2 · FTMO (leído por el consultor el 2026-12-01 en la web oficial; recuadro fechado en FTMO-REGLAS.md, junto a R9, parafraseado, con la URL de cada punto y el cuerpo intacto):
>   (a) la FAQ «What is the Swing account type…» (modificada el 2026-10-06): la base de Swing se reduce de 1:100 a 1:30; Swing solo existe en el 2-Step; de Swing a Standard solo se puede pasar en una cuenta sin operaciones (cuenta como tal la nueva tras pasar una fase o tras un Reward); de Standard a Swing, nunca: https://ftmo.com/faq/what-is-the-swing-account-type-and-how-does-it-work/
>   (b) la FAQ «Can I trade news?»: la restricción de noticias no rige en Swing ni en la evaluación; en la FTMO Account de tipo Standard, en los instrumentos afectados no se abre ni se cierra nada desde 2 minutos antes hasta 2 minutos después de una noticia seleccionada, y también cuenta la ejecución de un Stop Loss o de un Take Profit en esa ventana; lo abierto más de 2 minutos antes se puede mantener: https://ftmo.com/en/faq/can-i-trade-news/
>   (c) la FAQ de instrumentos y estrategias: en Forex, 50 lotes por orden según la configuración de MetaTrader; el servidor admite 200 órdenes a la vez y 2000 posiciones por día, y limita los mensajes: https://ftmo.com/au/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/
>   Vuelve a abrir cada URL con la herramienta web que tengas antes de escribir, y escribe lo que diga la página, con sus palabras si difieren de las mías (dilo). El recuadro señala que los 50 lotes de (c) no casan con el `maxTradeVolume: 100` de R11 y que lo medido en la demo manda. No cambia ningún parámetro ni la cuenta (Swing, ADR-0081): es insumo del ADR de C, y el recuadro lo dice.
> C.3 · La deuda de test_kit.py:705-707: el docstring pasa a lo que dice ADR-0096. Su línea sale de Technical Debt en el cierre.
> C.4 · La J, como decisión de proceso del consultor (2026-12-02), sin tocar código. Al informe, para el cierre: kit hoja y la hoja Word del kit quedan solo para el paquete congelado de la sesión 1. Las sesiones se preparan con PREGUNTAS-*.md, el PDF del consultor y las láminas (ADR-0093, y D1 de la preparación de la 7). Con la evidencia de 0.0.21, la J sale de la Next Action y G.2 pierde su texto «(J, …)» y su Ref NA:J. Antes, busca quién cita NA:J y la J, y comprueba sobre copias que test_hoja_de_ruta no se rompe (la J es una letra reutilizada: su registro nuevo va detrás del último Archivo en que estaba viva).
>
> ═══════════════════════════════════════
> 6. PARA LA ORDEN DE CIERRE (preparado en el informe, sin aplicar, con los bytes de PROJECT_STATE)
> ═══════════════════════════════════════
> - La F: lo que quedó de A-35, A-43 y A-58, y lo siguiente: la rama de la preparación de la sesión 9 (R4.6), que paga la deuda de las láminas (PROJECT_STATE.md:158) y no graba hasta R4.7.
> - La J sale a HISTORIA (bloque «# Next Action HECHA · J ·» con su texto literal y la decisión de C.4). G.2 sin J ni NA:J.
> - R4.6: las preguntas que salen de su lista y las que se quedan, con A-48 reformulada sobre una lámina con la zona de control completamente validada.
> - Technical Debt: salen la línea de A-35 (si se cierra) y la del docstring de test_kit.py. Las que cree esta rama, con su destino.
> - La línea del mapa del Escritorio, para el registro de HISTORIA.
> - Todo comprobado sobre copias con problemas_a a problemas_d de tests/unit/test_hoja_de_ruta.py, y sin pasar el tope de PROJECT_STATE.
>
> ═══════════════════════════════════════
> 7. INFORME, CI, REVISOR Y ENTREGA
> ═══════════════════════════════════════
> - docs/validation/ACTIVAR-RESPUESTAS-2026-12-02.md, con: la 0.0 y su recuento de FALSAS; la fase 0; la PARADA y mi respuesta copiada tal cual; el bloque A (material con sha256, mapa y literales confirmados); el bloque B (por ambigüedad: destino, commits, registros, tests y sitios); el D0 con su delta; el bloque C; las desviaciones; los comandos tal como se ejecutaron; «Para la orden de cierre»; y, la última con «Tabla» en el título, la tabla de veredictos de B.4 (va aunque A-43 no se cierre).
> - La CI de Linux por fix/activar-respuestas-2026-12-02 sobre el último commit, porque la rama toca tests de guardia (el único fallo aceptado es el de state check por el nombre fix/). Dame el número de run.
> - El subagente revisor, con estos alcances:
>   (1) el holdout: ningún fotograma abierto, ninguna fecha reservada ni resultado en lo commiteado, el literal del aspa en ningún fichero y las filas de HOLDOUT completas y de su día;
>   (2) cada literal contra la filtrada y la confirmación de Aleks;
>   (3) que ninguna ambigüedad se cierre sin la regla general dicha por el trader;
>   (4) los cinco sitios y los tests que cambian de sentido;
>   (5) que el diff de domain solo toque comentarios;
>   (6) la guardia de «en parte», si se tocó, y su orden;
>   (7) el recuadro de FTMO-REGLAS contra sus URL;
>   (8) el diff vacío fuera de la lista blanca.
>   Su informe va pegado al final del de la rama, sin la palabra «Tabla» en sus títulos.
> - Termina con la frase: «Rama lista para revisión, NO cerrada.»
>
> AÑADIDO DEL CONSULTOR AL ENCARGO (2026-12-02, 09:15 hora de Lima), en el mismo mensaje: cópialo al final del encargo, tal cual.
>
> Contrato, bloque C: añade docs/validation/RESPUESTAS-FTMO.md (solo un recuadro de remisión).
>
> C.5 · LOS CORREOS DE FTMO DEL TICKET MBL-WDWQW-823, PARAFRASEADOS (el pie de cada correo prohíbe compartirlos y el repo es público: ningún literal de FTMO, ningún nombre de su personal). Van a una sección del informe, «Correos de FTMO del 26-nov al 2-dic», y RESPUESTAS-FTMO.md gana al principio un recuadro fechado que remite a ella, con el cuerpo intacto. Lo que dicen, leído por el consultor en Gmail:
>   (1) 2026-11-26 (Aleks, hilo original): dos preguntas, si la prueba gratuita ejecuta igual que el Challenge y la FTMO Account (spread, comisión, deslizamiento de órdenes stop y de stops, márgenes), y si se puede correr en ella un guion MQL5 que mida la ejecución con unos cientos de órdenes stop en 14 días.
>   (2) 2026-11-27, respuesta de FTMO, parafraseada: todas sus cuentas tienen las mismas condiciones de ejecución de mercado; el guion quedaría muy por debajo del límite de hiperactividad de 2000 peticiones al servidor por día, pero poner órdenes repetitivas solo para medir la ejecución, y no para operar de verdad, puede marcarse como participación no genuina en el mercado o abuso de la infraestructura; las pruebas gratuitas no se revisan para el Challenge, pero un abuso automatizado puede acabar en restricciones; recomiendan que lo automatizado refleje una estrategia real.
>   (3) 2026-11-27, 16:15 hora de Lima (Aleks): no se corre el guion de medida; tres preguntas: (a) si es aceptable el EA real con dos herramientas de solo lectura (exportar el histórico de ticks y grabar los ticks en vivo); (b) si un lote que varía de unos 10 a unos 25 lotes con el riesgo fijo en el 0,5 % (porque el stop cambia de unos 1,5 a 3 pips) puede contar como «posiciones sustancialmente mayores» de sus reglas de riesgo (R17); (c) el horario del Forex en MT5 del 24-12-2024 al 2-01-2025, con el huso del servidor.
>   (4) 2026-11-30, acuse de FTMO en el hilo original: lo tienen y prometen respuesta en uno o dos días hábiles.
>   (5) 2026-12-02, 07:00 hora de Lima, respuesta de FTMO, parafraseada: a (a) y (b), que según sus Términos no dan indicaciones sobre cómo operar salvo las prácticas prohibidas y las reglas de gestión de riesgo; que no aprueban ni desaprueban estrategias, sistemas, métodos de tamaño ni patrones de ejecución, ni hacen valoraciones a pedido; que no hay límites numéricos de exposición ni de tamaño ni ningún multiplicador: «sustancialmente mayor» se juzga contra el historial del propio trader; y que hay que evitar aumentos bruscos o desproporcionados del tamaño o del número de operaciones. A (c), que no dan información más allá de la que está en su web y en la plataforma.
>   Lectura del consultor (2026-12-02), que va en la misma sección como suya: F17 (historial y grabador, de solo lectura) sigue, porque nada de lo dicho lo toca y no pone órdenes; la medida de órdenes stop sigue sin correrse (lo decidido el 27-nov); R17 no se cierra por correo: queda como riesgo declarado para el ADR de C; el horario de diciembre de 2024 se lee de la plataforma (las sesiones de MT5 en la prueba gratuita). No cambia ningún parámetro.
>   Para la orden de cierre: la línea de Next Action o de la hoja de ruta que diga que se espera a FTMO (búscala en PROJECT_STATE.md, en A.2 y A.5 de HOJA-DE-RUTA.md y en R4.7) pasa a decir que contestó, con la remisión a esta sección.

## Respuesta a la PARADA 1 (2026-12-02): las respuestas de Aleks y la del consultor

Copiadas tal cual, en el mismo mensaje y en este orden (los corchetes son del mensaje, sin
rellenar al recibirlo):

> RESPUESTAS DE ALEKS A LA PARADA 1 (2026-12-02):
> 1. Escuché el vídeo entero, solo el audio. Corrijo el ASR donde no dice lo que transcribe: [tus correcciones, o «ninguna»]. En 08:51-09:17 no dice nada relevante. En 08:11 solo lee la pregunta y dice que para responderla mirará el gráfico. En 11:05 dice: «tiene que ser la zona lineal de liquidez no mitigado, se puede usar y es una regla, con esa condicional». En 07:28 dice: «el rango de aquí se podría pasar aquí, porque esa zona es como un impulso que no ha roto por debajo para seguir buscando operaciones alcistas».
> 2. Los gráficos de julio son de 2026. No nombra ningún otro mes ni día y no dice ningún resultado. Esta mañana, en el primer minuto, [miré / no miré] la pantalla[; si la miraste: lo que se veía].
> 3. S-1: [lo que dice]. S-4: lo de 07:28. A-43: más allá de 11:05 no lo deja claro con sus palabras; se lo pregunté por escrito y contestó con audios (punto 6).
> 4. El WhatsApp que le mandé el 2026-12-01 a las [hora]: [pega el texto tal como salió].
> 5. Escuché el vídeo hacia las [hora] del 2026-12-02.
> 6. Hoy, a las [hora], le mandé este WhatsApp: «Hola, gracias por el vídeo, quedó muy claro. Una última cosa sobre la liquidez de M15 antes de las 7, para no equivocarnos. Si puedes, contéstame por escrito: 1. Si a las 6:45 el precio pasa tu alto de M15 y después de las 7 ya no lo vuelve a pasar, ¿buscas entrada después de las 7? Sí o no. 2. Si a las 6:45 lo pasa, vuelve a bajar y a las 7:20 lo vuelve a pasar, ¿buscas entrada con la de las 7:20? Sí o no. 3. ¿Lo haces siempre así? ¡Gracias!» [si lo cambiaste, pega el que salió]. Contestó con [n] audios, llegados hacia las [hora], que dejé en la misma carpeta del vídeo.
>
> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1 (2026-12-02) · trabajo/activar-respuestas-2026-12-02. Cópiala tal cual al final del encargo y al informe, con las respuestas de Aleks que van encima.
>
> 0 · Antes de nada: di en el informe cómo mediste 0.0.14 después de que la guardia negara el guion del scratchpad. Si lo mediste con el mismo código reescrito para que la guardia no lo viera, es rodearla: PARADA de ese punto, y el dato se vuelve a medir por una vía que la guardia permita.
>
> 1 · A-35: sigue ABIERTA y bloqueante, sin cambio de valor y sin fb-. Acepto tu recomendación: en el vídeo no dice «siempre», no nombra la vela contraria y lo de varias velas solo lo explica sobre el gráfico (SESION-DE-PREGUNTAS.md:259-261). Va a la sesión siguiente (R4.6), sobre una lámina.
>
> 2 · A-58: sigue ABIERTA y sesgo_h4_rango_nuevo sigue DEFAULT_AMBIGUOUS, sin fb-. Cambio respecto a tu recomendación: en 07:28 el trader da otro criterio (el rango se podría pasar a una zona de impulso que no ha roto por debajo), con un «podría» y señalando el gráfico. No confirma «alto y bajo de la vela que rompe» y no es una regla general. Va a R4.6 sobre una H4 real, con 07:28 como «Lo que nos has dicho».
>
> 3 · A-43, LOS AUDIOS NUEVOS (amplían el bloque A; misma mecánica, sin fotogramas):
>    A.1' Mide nombre, bytes, sha256 y duración (ffprobe, solo metadatos) de cada audio nuevo de la carpeta del Escritorio. Si la carpeta trae otra cosa además del vídeo y esos audios, PARADA.
>    A.2' Transcribe cada uno con --suelto, desde la raíz y sobre el fichero del Escritorio, y lee solo la .filtrada.md y el .registro.txt. Aplica las mismas reglas de A.3 (resultados y meses en la voz).
>    A.4' Mapa por audio de los tres puntos del WhatsApp de hoy (punto 6 de Aleks): (1) solo la toma de las 6:45: ¿busca entrada? sí / no / no lo dice; (2) la retoma de las 7:20: ¿busca entrada con ella? sí / no / no lo dice; (3) «siempre»: sí / no / no lo dice. Cada uno con su minuto y el texto de la filtrada, y marcando lo que dependa del gráfico.
>    A.5' Al corpus, con el vídeo: audio-whatsapp-2026-12-02-<HHMM>-a43.ogg (con -1, -2… si hay varios del mismo minuto), por la misma vía de A.5.
>    PARADA 1b, corta: el mapa A.4' y las frases que citarías. Aleks escucha los audios y confirma o corrige cada frase.
>    Con su confirmación, el destino ya queda fijado:
>    - (1) NO, (2) NO y «siempre» → A-43 RESUELTA con un CORRECT sobre toma_antes_de_la_ventana a no_cuenta (precedente de la acción: fb-2026-10-04-sesion-04-c3d0c855; el motor ya lo hace con no_cuenta, según tu 0.3). Es la corrección de su contradicción (sesión 4, S-15, ev-v10-014613-6cf002b2, y la nota de las 8:40 del 2026-12-01, frente a la 7a, ev-v19-012529-685ae24d y ev-v19-012650-4f9f20ec, la sesión 3 y 11:05 del vídeo), con las dos versiones delante y por escrito.
>    - (1) SÍ, (2) SÍ y «siempre» → A-43 RESUELTA con un RESOLVE_UNKNOWN de valor cuenta, sin cambio de valor, solo si tu 0.3 dice que con cuenta la retoma de las 7:20 también abre escenario. Si no lo dice, PARADA.
>    - (1) NO y (2) SÍ → la toma tiene que darse dentro de la sesión, y la retoma vale. Ninguno de los dos valores lo hace (con no_cuenta el nivel mitigado no vale en toda la sesión): es motor, PARADA de A-43, y va a su propia rama.
>    - Cualquier otra combinación, sin «siempre», con un «depende» o en dos sentidos → A-43 sigue ABIERTA, sin fb- ni cambio de valor, y va a R4.6 con dos láminas.
>    - Si A-43 se cierra: los cinco sitios, test_kit.py y los tests de 0.0.15 que la congelan, cambiando de sentido A PROPÓSITO; la guardia de «en parte» con B.4 tal cual; un recuadro en ADR-0062 junto a su §2; la descripción de toma_antes_de_la_ventana con la historia completa y sus fuentes; y, si el valor cambia, tests/unit/test_escenarios_por_sesion.py:52, que fija cuenta y cambia A PROPÓSITO. El fb- va con --medio audio, la grabación por su ruta del manifiesto y t0 y t1 de la filtrada, que compruebas tú contra la duración.
>    - Filas declaradas, solo si el valor cambia a no_cuenta: ANTES de cambiarlo, saca de la corrida base de julio, con `motor decisiones` sobre el código de main, la lista de las órdenes del bot cuyo escenario nace de una liquidez tomada antes de ventana_inicio. Solo (día, sesión, hora, dirección), sin R ni resultado, commiteada en los anexos. La declaración: esas órdenes deberían desaparecer en la corrida final, ninguna fila del bot debería aparecer y, si alguna era pareja del trader, se pierde y se dice. CASA si delta_julio.py da exactamente eso; si no, PARADA, y no se retoca nada.
>
> 4 · Lo demás de B:
>    - B.5 para A-48, como estaba.
>    - En ambiguedades.yaml, en el texto de A-35 y A-58 (y en el de A-43 si sigue abierta), una línea «RESPONDIDA EN PARTE el 2026-12-02 (vídeo del trader)» con el literal confirmado por Aleks y su minuto: para A-58, 07:28; para A-43, 11:05; para A-35, el que propongas de lo que Aleks confirmó, o ninguno si no hay ninguno dicho con palabras.
>    - spec docs --escribir y spec_version, con el trailer Fuente: que pida el repo (si un commit no tiene fb- ni ev-, el ADR de la pieza; verifícalo y dilo).
>    - B.6 solo para lo que el cambio de A-43 vuelva falso y para lo que ya lo era (pivotes_m15.py:32, si lo es), con la misma condición de solo comentarios.
>
> 5 · D0: si A-43 cambia de valor, hay corrida final con las filas declaradas del punto 3. Si no cambia ningún valor, no hay corrida final, y es desviación declarada del recuadro de ADR-0093 §4: no hay nada que medir, y el control de la fase 0 queda como única corrida.
>
> 6 · El año es 2026 y julio de 2026 es construcción: no hay exposición nueva. Lo que Aleks diga de la pantalla en el primer minuto se declara hoy, tal como lo diga.
>
> 7 · El nombre del vídeo en el corpus: video-whatsapp-2026-12-02-0833-respuestas.mp4. C.5: no toques F17-ORDENES.md. Aceptado.
>
> 8 · Para la fila de ERRORES-RECURRENTES del cierre, dos errores del consultor: (a) dar por bueno en el chat del 2026-12-01 «A-35 resuelve con matiz, A-43 resuelve» sin contrastarlo con lo pre-registrado, con SESION-DE-PREGUNTAS ni con la 7a; (b) «PROJECT_STATE a unos 10 bytes del tope», cuando eran 189.
>
> 9 · Para la orden de cierre, además de lo del encargo: la F y R4.6 llevan A-35, A-58 (con 07:28) y, si sigue abierta, A-43 a la sesión siguiente.
>
> Mientras tanto: el bloque C. Después de la PARADA 1b: lo que quede del B, la CI por fix/, el revisor y la entrega.

## Respuesta a la PARADA 1b (2026-12-02): las respuestas de Aleks y la del consultor

Copiadas tal cual, en el mismo mensaje y en este orden:

> RESPUESTAS DE ALEKS A LA PARADA 1b (2026-12-02), con lo que faltaba de la PARADA 1:
> 1. 10.11.15: confirmo tal cual, dice «Entonces no, y llega a tomar esa liquidez, pues no cuenta».
> 2. 10.11.00: dice «la única forma de que no sea válida esa liquidez sería si la vela que toma la zona de M1 está fuera. Si se supone que a las 6:45 se tiene trazada la zona de liquidez, entonces a partir de las 7, si hay alguna vela que toma, entonces válido». Habla de un nivel trazado a las 6:45 y tomado después de las 7, no de una retoma.
> 3. 10.10.06: «por lo general, a veces, no necesariamente» se refiere a que se apoya en zonas de liquidez marcadas fuera del horario; la toma tiene que ocurrir dentro del horario. No dice «siempre».
> Lo que faltaba de la PARADA 1:
> - Correcciones del ASR del vídeo: ninguna.
> - Esta mañana, en el primer minuto, no miré la pantalla.
> - S-1 en el vídeo (referido, no literal): dice que es importante tenerlo en cuenta y busca una operativa con la zona de liquidez por arriba para ejemplificarlo; hacia 1:53 dice que en esa zona traza su zona de liquidez y que, como no sabemos qué hizo el precio en esa zona en M15, en M1 para entrar se tiene que desarrollar una toma en M1 con cuerpo: para entrar tiene que existir una toma de liquidez de la zona lineal de M15.
> - Las horas de envío de los WhatsApp del 2026-12-01 y de hoy no las doy: no son relevantes. El de hoy es el texto que me pasó el consultor; los audios llegaron hacia las 10:10-10:11 (es la hora de su nombre).
>
> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1b (2026-12-02) · trabajo/activar-respuestas-2026-12-02. Cópiala tal cual al final del encargo y al informe, con las respuestas de Aleks que van encima.
>
> 0 · Punto 0: aceptado. Rehacer el guion con rutas literales, que es la forma que indica la propia guardia, y volver a medir con el código del test de main no es rodearla.
>
> 1 · A-43: la respuesta 3 de Aleks dice que la regla «la vela que toma esa liquidez tiene que estar en el horario, en la sesión» (10.10.06, junto con 10.11.15) está dicha como regla general: «por lo general, a veces» se refiere a que las zonas pueden marcarse fuera del horario, no a la toma. Por tanto:
>    - CORRECT sobre toma_antes_de_la_ventana a no_cuenta (precedente de la acción: fb-2026-10-04-sesion-04-c3d0c855). Contesta exactamente la pregunta del parámetro: una liquidez tomada antes de la primera sesión no vale para operar dentro de ella. Es la corrección de su contradicción (sesión 4, S-15, ev-v10-014613-6cf002b2, y la nota de las 8:40 del 2026-12-01, frente a la 7a, ev-v19-012529-685ae24d y ev-v19-012650-4f9f20ec, la sesión 3 y 11:05 del vídeo), con las dos versiones delante y por escrito.
>    - A-43 sigue ABIERTA, solo por la retoma de las 7:20, que los audios no contestan con esa secuencia (10.11.00 habla de un nivel trazado a las 6:45 y tomado después de las 7, que vale con los dos valores). DESVIACIÓN DECLARADA de mi respuesta a la PARADA 1, que para el CORRECT pedía también (2) NO y «siempre»: (1) contesta el parámetro entero, el «siempre» lo sustituye una regla dicha con «tiene que», y la retoma no es la pregunta del parámetro. Precedente: fb-…c3d0c855 se activó también con A-43 abierta, como desviación declarada.
>    - Lo que no_cuenta hace con la retoma (el nivel mitigado antes de las 7 no vale en toda la sesión) queda como LECTURA DEL CONSULTOR, apoyada en 11:05 del vídeo («tiene que ser la zona lineal de liquidez no mitigada»). Se escribe así en la descripción del parámetro y en el texto de A-43, y la retoma va a R4.6 con una lámina.
>    - Lo que se toca: la descripción de toma_antes_de_la_ventana (historia completa: PROVISIONAL no_cuenta, corregido a cuenta el 2026-10-04, corregido a no_cuenta el 2026-12-02, con todas las fuentes, la 7a y la sesión 3 incluidas); el texto de A-43 con «RESPONDIDA EN PARTE el 2026-12-02», los literales confirmados y la lectura de la retoma; tests/unit/test_escenarios_por_sesion.py:52, que fija cuenta y cambia A PROPÓSITO; un recuadro en ADR-0062 junto a su §2; y B.6 para lo que este cambio vuelva falso. Como A-43 sigue ABIERTA, no se tocan ni la guardia de «en parte», ni la tabla de PROJECT_STATE, ni test_kit.py, ni hoja_preguntas.py.
>    - El fb- va con --medio audio, la grabación por la ruta del manifiesto del audio de 10.10.06 y t0 y t1 de la filtrada, comprobados por ti contra la duración. El literal es el confirmado por Aleks; 10.11.15 va citado en la descripción.
>    - Filas declaradas antes, tal como las fijé en la PARADA 1, punto 3: ANTES de cambiar el valor, saca de la corrida base de julio, con `motor decisiones` sobre el código de main, la lista de las órdenes del bot cuyo escenario nace de una liquidez tomada antes de ventana_inicio. Solo (día, sesión, hora, dirección), sin R ni resultado, commiteada en los anexos. Esas órdenes deberían desaparecer, ninguna fila del bot debería aparecer y, si alguna era pareja del trader, se pierde y se dice. Corrida final de D0 sobre el commit del cambio. CASA si delta_julio.py da exactamente eso; si no, PARADA, y no se retoca nada.
>
> 2 · A-35: sigue ABIERTA y bloqueante, sin fb- ni cambio de valor. Lo que Aleks refiere de 1:53 trata de qué cuenta como toma (con cuerpo, en M1), no de si una mecha posterior mueve el alto: va al texto de A-35 como «RESPONDIDA EN PARTE el 2026-12-02 (vídeo, referido por Aleks, no literal)», con el minuto. A-58: sigue ABIERTA y sesgo_h4_rango_nuevo sigue DEFAULT_AMBIGUOUS, sin fb-, con su línea de 07:28.
>
> 3 · Los audios en el corpus: audio-whatsapp-2026-12-02-1010-a43.ogg, audio-whatsapp-2026-12-02-1011-a43.ogg y audio-whatsapp-2026-12-02-1011-2-a43.ogg (10.10.06, 10.11.00 y 10.11.15), y en la descripción del corpus a qué pregunta de hoy responden. El WhatsApp de hoy entra con el texto que dio el consultor, porque Aleks lo confirma; las horas de envío no se registran, y es una desviación declarada.
>
> 4 · Aleks no miró la pantalla en el primer minuto: se declara así hoy en HOLDOUT-EXPOSICIONES.
>
> 5 · Para la orden de cierre, además de lo ya dicho: la F y R4.6 dicen que toma_antes_de_la_ventana pasó a no_cuenta por palabras del trader y que A-43 queda abierta solo por la retoma; A-35 y A-58 van a la sesión siguiente.
>
> Después: el bloque C, lo que quede del B (con la corrida final de D0), la CI por fix/, el revisor y la entrega.

## Añadido del consultor (2026-12-02, 11:10)

Copiado tal cual:

> AÑADIDO DEL CONSULTOR (2026-12-02, 11:10), sobre el punto b:
> - El observador entra en los anexos como guion, junto a la lista, con la orden exacta con que se corrió. Así la lista se puede reproducir. No toca ni parchea el código de src/: si lo envuelve o lo instrumenta en tiempo de ejecución, dilo en el informe y explica por qué da lo mismo que `motor decisiones`.
> - La lista declarada son ÓRDENES del bot (día, sesión, hora y dirección) cuyo escenario nace de una toma anterior a ventana_inicio, no tomas sueltas. Al lado, el recuento de tomas sin orden, solo como dato.

## Añadido del consultor (2026-12-02, 11:35)

Copiado tal cual:

> AÑADIDO DEL CONSULTOR (2026-12-02, 11:35), a la declaración de filas de A-43, escrito ANTES de la corrida final:
> - Si en la corrida final aparece una orden nueva del bot en la misma sesión (2026-07-07, de 07 a 11), nacida de una toma dentro de la sesión, no es PARADA: se lista con día, sesión, hora y dirección, y se dice si es pareja. Cualquier otra fila nueva sigue siendo PARADA.
> - En «Para la orden de cierre» y en la lista de R4.6: la sesión 2026-07-07 de 07 a 11 es la candidata para la lámina de la retoma de A-43 (el trader entró a las 07:02 y la lectura del consultor sobre la retoma la deja sin pareja). En la preparación de la sesión 9 se mira su instante en el vídeo de julio, localizado por la voz.

## Respuesta del consultor a la PARADA 2 (2026-12-02, 14:50)

Copiada tal cual:

> RESPUESTA DEL CONSULTOR A LA PARADA 2 (2026-12-02, 14:50). Cópiala tal cual al encargo y al informe.
>
> 1 · Decisión 0: la (b), y con su resultado la (a). Antes de aceptar nada, aísla el efecto del parámetro:
>    - Fila de HOLDOUT del día antes de correr (lo que se lee para calentar).
>    - Dos corridas de julio con --diagnostico-cuenta-diaria (una cuenta por día), cada una suelta, desde la raíz y sobre código commiteado: «base-diaria» con el código de main y «final-diaria» sobre 130083c5. Sus salidas, en data/; a los anexos solo pivote y delta.
>    - CASA si delta_julio.py entre las dos da exactamente lo declarado: la compra del trader del 2026-07-07 de 07 a 11 pierde su pareja (T0 → P3) y no aparece ninguna fila del bot, salvo lo que permite el punto 6 del añadido de las 11:35. Si casa, se aplica la (a): no_cuenta se queda, y el D0 del informe dice las dos cosas: con cuenta diaria casa exactamente; con cuenta arrastrada, además, una operación del bot el 2026-07-10 de 07 a 11 (P5 de más) y el cambio de Δentrada de la fila de las 08:01, por RN-032 y el saldo (o9 a o12; o12 llenada), con tu lectura de motor decisiones como evidencia.
>    - Si no casa, PARADA, y no se retoca nada.
>    - Ni corrida ni decisión cambian el Marcador ni el pivote: las cifras de 9 parejas y 21 de más (cuenta arrastrada) son dato y no se leen aquí.
>
> 2 · El supersede del CORRECT nuevo sobre fb-2026-10-04-sesion-04-c3d0c855: aceptado. Era necesario (lo mediste), y es una desviación declarada.
>
> 3 · Para la fila de ERRORES-RECURRENTES del cierre, una lección del consultor: una declaración de filas de ADR-0093 §4 se escribe sobre la cuenta diaria, o nombra antes los efectos del saldo (RN-032 y lotes), porque con la cuenta arrastrada quitar una operación mueve las de días siguientes. Lo aplica la próxima activación.
>
> Después: lo que tenías (el repaso final del informe, la CI por fix/, el revisor y la entrega).

## Respuesta del consultor a la PARADA 3 (2026-12-02, 15:20)

Copiada tal cual:

> RESPUESTA DEL CONSULTOR A LA PARADA 3 (2026-12-02, 15:20). Cópiala tal cual al encargo y al informe.
>
> 1 · Decisión 0: la (a). no_cuenta se queda. Con cuenta diaria, el cambio quita exactamente las operaciones que nacen de las dos tomas anteriores a ventana_inicio que la lista de antes del cambio ya nombraba, y nada más: casa con la declaración por su regla, aunque no con su lista, que se sacó con la cuenta arrastrada (la lección del punto 3 de mi respuesta a la PARADA 2). El D0 del informe dice las tres cosas que propones, con los dos deltas en los anexos.
>
> 2 · Por qué no se deshace: las dos parejas que se pierden (2026-07-07 y 2026-07-13, de 07 a 11) son operaciones del trader, y eso es una contradicción entre su regla dicha y su práctica. Pero el delta no elige nada (ADR-0093 §4): la regla entró por sus palabras, y la contradicción se resuelve preguntándole a él, no con el resultado de julio.
>
> 3 · Las dos sesiones, 2026-07-07 y 2026-07-13 de 07 a 11, son las candidatas para la lámina de A-43 en la sesión 9, en «Para la orden de cierre» y en R4.6, con esta nota del consultor: la hipótesis es que, para el trader, lo de antes de las 7 fue una mecha y no una toma (S-1 del vídeo hacia 1:53, referido por Aleks: la toma en M1 tiene que ser con cuerpo), así que A-43 y A-35 pueden ser la misma duda y se preguntan juntas sobre esos dos días. En la preparación se mira en el vídeo de julio, por instantes localizados por la voz, qué hizo el precio antes de las 7 y qué tomó él.
>
> 4 · Para la orden de cierre: la F dice que toma_antes_de_la_ventana pasó a no_cuenta por palabras del trader y que eso le quita dos parejas en julio (con cuenta diaria), que van a la sesión 9 como contradicción entre lo dicho y lo hecho.
>
> Después: el repaso final del informe, la CI por fix/, el revisor y la entrega.
