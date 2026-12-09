# Encargo · trabajo/deuda-a-su-fichero

Dado por Aleks (consultor) el 2026-12-08, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-08, 21:30 de Lima; pasado por auditor independiente). Rama nueva: trabajo/deuda-a-su-fichero. Ábrela con la skill abrir-rama. Aleks duerme: trabaja sin él hasta «Rama lista para revisión, NO cerrada». La fase 0 NO para salvo en los casos que este encargo nombra. La rama nunca cierra sola.
>
> BASE (verifícala con git antes de abrir)
> - main en el commit de estado del cierre de trabajo/puerta-antes-de-f26, con el tag stable/F40i-puerta-antes-de-f26 sobre su merge, la CI de main de ese commit en verde y ninguna rama trabajo/, feature/ ni fix/. Si F40i no está cerrada, PARADA. Escribe en el informe el sha de main y el tamaño de PROJECT_STATE.md que encuentres.
> - Tag previsto al cerrar: stable/F40j-deuda-a-su-fichero (no lo crees).
>
> DECISIÓN DE ALEKS (2026-12-08, en el chat con el consultor; cópiala tal cual a docs/state/README.md)
> «La lista de deudas técnicas sale de PROJECT_STATE.md a un fichero propio, con sus tests. El tope de 25.000 bytes de PROJECT_STATE.md se mantiene.» Sustituye a su decisión del 2026-10-30 («solo se replantea subirlo cuando no quede nada que recortar con las condiciones (a) a (e)»): trabajo/recorte-estado-2026-12 demostró que ya no quedaba nada que recortar.
>
> CONTRATO
> rama: trabajo/deuda-a-su-fichero
> riesgo: medio  # cambia dónde vive la deuda, tests de guardia, RITUAL, cuatro skills, un agente y CLAUDE.md; no toca src/ ni el material
> artefacto: docs/validation/DEUDA-A-SU-FICHERO.md
> tramo: "Carril: guardias y deuda"
> rutas_permitidas:
>   - docs/encargos/trabajo-deuda-a-su-fichero.md
>   - docs/validation/DEUDA-A-SU-FICHERO.md
>   - docs/validation/HOLDOUT-EXPOSICIONES.md
>   - docs/state/HISTORIA.md
>   - docs/state/README.md
>   - docs/state/DEUDA.md
>   - PROJECT_STATE.md
>   - CLAUDE.md
>   - docs/runbooks/RITUAL.md
>   - docs/runbooks/CONTRATO-DE-RAMA.md
>   - docs/plan/HOJA-DE-RUTA.md
>   - .claude/skills/abrir-rama/SKILL.md
>   - .claude/skills/fase-cero/SKILL.md
>   - .claude/skills/entregar-rama/SKILL.md
>   - .claude/skills/cerrar-rama/SKILL.md
>   - .claude/agents/auditor-encargo.md
>   - tests/unit/test_project_state.py
>   - tests/unit/test_project_state_rutas.py
>   - tests/unit/test_deuda.py
>   - tests/contract/test_documentos_vivos.py
> rutas_protegidas:
>   - knowledge/
>   - docs/adr/
>   - src/
>   - scripts/
>   - mql5/
>   - tools/
>   - .claude/hooks/
>   - .claude/settings.json
> comprobaciones:
>   - uv run botsito state check
>   - uv run pytest tests/unit/test_project_state.py tests/unit/test_project_state_rutas.py tests/unit/test_deuda.py tests/contract/test_documentos_vivos.py tests/unit/test_hoja_de_ruta.py -q
>   - make check > make-check.log 2>&1
> Si hace falta otro fichero no protegido (un test que vigile el texto de una skill o de RITUAL, un runbook con una instrucción viva), lo añades al contrato en el commit de la fase 0 y lo dices; si es de rutas_protegidas, PARADA.
>
> OBJETIVO
> Que la deuda técnica viva en docs/state/DEUDA.md con sus guardias, que PROJECT_STATE.md deje de rozar su tope, y que ninguna deuda se pierda de vista por haber cambiado de sitio.
>
> QUÉ NO CAMBIA
> - Ninguna deuda se da por pagada, se reescribe, se resume ni se reordena: la mudanza de las viñetas es byte a byte.
> - El tope de 25.000 bytes, las secciones obligatorias de PROJECT_STATE.md y su orden, la Next Action (incluida la remisión «(Technical Debt)» de su letra I, que se deja), los Pendientes heredados y las Reglas vivas.
> - HISTORIA solo se amplía. Nada de src/, scripts/, knowledge/ ni de los ADR.
> - La rama no lee material del trader.
>
> DECISIONES DEL CONSULTOR, POR ADELANTADO
> D1. La mudanza. Todas las viñetas de «## Technical Debt» de PROJECT_STATE.md pasan, en el mismo orden y byte a byte, a docs/state/DEUDA.md. En PROJECT_STATE.md queda el encabezado `## Technical Debt` con UNA línea: «La deuda abierta vive en docs/state/DEUDA.md (una línea por deuda).» Así las secciones obligatorias y la exención de test_documentos_vivos no cambian. La línea de introducción que hoy tiene la sección no es una deuda: su contenido pasa a la cabecera de DEUDA.md si sigue siendo cierto. La línea en blanco que hay entre viñetas se descarta. Compruébalo por sha256 sobre las viñetas, en orden: las que salen y las que entran son las mismas; y di cuántas son.
> D2. La forma de docs/state/DEUDA.md: una cabecera (todo lo que va antes de la primera línea que empieza por «- »), que dice qué es el fichero y su régimen, y después solo viñetas de una línea, sin líneas en blanco entre ellas. Su régimen: solo la deuda ABIERTA, una línea por deuda, que apunte a su informe. Una deuda nueva entra con su línea; una pagada, repetida, sustituida o que no es deuda SALE a HISTORIA con las mismas condiciones (a) a (d) de hoy y los mismos encabezados, que pasan a decir «sale de docs/state/DEUDA.md». La condición (e) ACORTADA deja de aplicarse a deudas nuevas, porque existía solo por el tope; las ya acortadas (cuéntalas) se quedan como están, con su remisión a HISTORIA.
> D3. Cuándo se edita: en la rama, en el commit que paga o anota la deuda o en el chore(cierre); NUNCA en el commit de estado de main, porque la regla 5 de state check solo deja cambiar PROJECT_STATE.md después del tag. RITUAL.md (lo que admite el chore(cierre), su bloque de comandos, la puerta de git status y lo que se edita en el commit de estado), la skill cerrar-rama y la skill entregar-rama lo dicen igual.
> D4. Que no se pierda de vista:
>   a) CLAUDE.md, «Por donde se empieza»: un punto nuevo que diga que la deuda abierta vive en docs/state/DEUDA.md y que, antes de tocar una pieza, se buscan ahí las deudas que la nombran.
>   b) skill fase-cero: un paso que busque en docs/state/DEUDA.md las deudas que nombran los ficheros o piezas que el contrato permite tocar, y las liste en el informe, cada una con «se paga», «se deja» o «no aplica».
>   c) agente auditor-encargo: además de la Next Action y los Pendientes heredados, contrasta el encargo con docs/state/DEUDA.md.
>   d) skill abrir-rama: el Archivo N sigue copiando PROJECT_STATE.md entero y nada más (DEUDA.md no se archiva: su historia es git y las salidas a HISTORIA), y la lista de rutas de siempre del contrato recuerda que la rama que pague o anote una deuda permite docs/state/DEUDA.md. La misma nota, en CONTRATO-DE-RAMA.md.
>   Si editar cualquier fichero de .claude/ pide una confirmación que Aleks no puede dar, deja TODOS los cambios de .claude/ (los de D3 y los de D4) para el ÚLTIMO commit, haz todo lo demás, y entrega con ellos escritos en «Para Aleks» como parche pendiente; no es PARADA.
> D5. Las guardias, en tests/unit/test_deuda.py (nuevo) y en los tests de hoy:
>   - la sección «## Technical Debt» de PROJECT_STATE.md contiene exactamente la línea del puntero y ninguna viñeta;
>   - docs/state/DEUDA.md existe, tiene cabecera y, tras ella, solo viñetas de una línea;
>   - las rutas que cita DEUDA.md existen: la misma comprobación que test_project_state_rutas.py hace sobre PROJECT_STATE.md, extendida, sin debilitar la de hoy (ese test ya exigirá que exista docs/state/DEUDA.md, por citarlo el puntero);
>   - los ids que cita los vigila ya ids_citados por estar bajo docs/: compruébalo y dilo; si no fuera así, PARADA.
>   test_documentos_vivos.py: DEUDA.md NO entra en la lista de documentos vivos, porque una deuda lleva las cifras del día en que se anotó; déjalo escrito, y pon al día el motivo de la exención de «## Technical Debt». La hoja de ruta sí es un documento vivo: lo que D7 escriba en ella no lleva recuentos.
> D6. Los textos que describen la regla. En el commit de la mudanza (F1): docs/state/README.md (la lista de ficheros de docs/state, qué va en cada sitio, el criterio de salida y sus encabezados, la condición (e), la decisión de Aleks de arriba y la del 2026-10-30 como historia) y CLAUDE.md (el punto de D4a, el régimen de PROJECT_STATE.md, una línea nueva en «Regímenes de cambio» para docs/state/DEUDA.md con su guardia, y la mención «(Technical Debt)» del pasaje de docs/validation, que pasa a nombrar el fichero). En F2: RITUAL.md, CONTRATO-DE-RAMA.md, las skills y el agente.
> D7. La hoja de ruta: las remisiones en prosa «(Technical Debt)» de las entradas ABIERTAS (R5.6, R6a.4 y R6a.6, si la fase 0 lo confirma) pasan a nombrar docs/state/DEUDA.md; el Refs de A.4 se corrige para citar la línea de deuda tal como está hoy. Las entradas HECHAS no se tocan. El «Estado» de A.4 da un rango de vídeos distinto del de la deuda: no lo cambies; va a «Para la orden de cierre».
> D8. Las menciones de «Technical Debt» en comentarios de src/, scripts/, tests ajenos, otras skills y otros runbooks no se persiguen: se listan en el informe por nombre de fichero y recuento. La excepción: si un runbook lleva una INSTRUCCIÓN viva («se anota en Technical Debt de PROJECT_STATE»), se corrige en F2 y su fichero entra en el contrato.
> D9. Hay un análisis de terreno de un diagnóstico sin rama en C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-07b\T1-TECHNICAL-DEBT.md. Es anterior a cuatro cierres: sus números de línea, sus recuentos y sus tamaños están viejos. Léelo como mapa, no como medida. De esa carpeta lee solo ese fichero.
> PARADA solo si: una afirmación FALSA de la 0.0 cambia una decisión; hace falta tocar una ruta protegida; algún test o herramienta lee las viñetas de Technical Debt en PROJECT_STATE.md de un modo que la mudanza rompe y no se arregla sin debilitarlo; o la mudanza no puede hacerse byte a byte. En cualquier otro caso, decide lo menor, decláralo y sigue.
>
> FASE 0 · un commit, con su make check
> 0.0 · Afirmaciones del consultor, de un diagnóstico y de la auditoría del consultor (leídas en el árbol de trabajo/puerta-antes-de-f26, no ejecutadas). Mídelas en el main de la base: CIERTA, FALSA o MATIZ, con evidencia.
>  1. tests/unit/test_project_state.py exige las secciones en orden, entre ellas «Technical Debt», rechaza cualquier encabezado de más y fija un tope de 25.000 bytes; no lee las viñetas.
>  2. tests/contract/test_documentos_vivos.py exime «## Technical Debt» del control de recuentos y comprueba, por subcadena, que ese encabezado exista en PROJECT_STATE.md; su lista de documentos vivos tiene siete ficheros, ninguno de docs/state/.
>  3. tests/unit/test_project_state_rutas.py lee PROJECT_STATE.md entero y exige que existan las rutas que cita bajo src, docs, knowledge, tests, scripts y config; la sección de deuda cita unas diez, casi todas solo ahí.
>  4. ids_citados vigila CLAUDE.md, PROJECT_STATE.md y todo docs/: un fichero nuevo bajo docs/state/ queda cubierto sin cambios.
>  5. tests/unit/test_tree.py exige el README de docs/state, que existe, y no pide nada a un fichero nuevo ahí.
>  6. state check lee de PROJECT_STATE.md Current Branch, Current Feature, Tests Currently Passing, Last Stable Commit y Completed Features, no Technical Debt; su regla 5 impide, en main y tras el tag, cambiar otro fichero que PROJECT_STATE.md.
>  7. tests/unit/test_hoja_de_ruta.py lee la Next Action y los Pendientes heredados, no Technical Debt, y no valida la forma de un Refs en prosa.
>  8. El hook de arranque solo lee la Next Action; ninguna skill ni agente lee las viñetas de deuda.
>  9. Ningún script ni test lee las palabras PAGADA, RECLASIFICADA o ACORTADA.
> 10. docs/state/README.md fija: una línea por deuda que apunte a su informe; las condiciones (a) a (d) de salida y sus encabezados de HISTORIA; la condición (e), solo de Technical Debt; y la decisión de Aleks del 2026-10-30.
> 11. La sección «## Technical Debt» pesa unos 14.250 bytes y tiene 83 viñetas; con la mudanza PROJECT_STATE.md queda en unos 10.100 bytes.
> 12. Ningún fichero de .claude/skills ni de .claude/agents está bloqueado por la guardia ni por una regla de .claude/settings.json.
> 0.1 · Antes de tocar skills o RITUAL, lee tests/unit/test_skills.py, tests/unit/test_revisor.py y tests/unit/test_push_atomico.py: di qué texto de las skills, de los agentes o de los bloques de código de RITUAL fijan. Lo que la rama tenga que cambiar de ellos entra en el contrato; ninguno se debilita.
> 0.2 · Inventario, por nombre de fichero y recuento: todo lo que nombra «Technical Debt» en tests/, src/, scripts/, .claude/, docs/runbooks/, docs/plan/, CLAUDE.md y docs/state/README.md, y cuáles son instrucciones vivas; qué hace el make check con un fichero nuevo bajo docs/state/; y los pasajes exactos de README, CLAUDE.md, RITUAL y las cuatro skills que D2 a D6 obligan a cambiar.
>
> F1 · La mudanza, sus guardias y sus reglas (D1, D2, D5, D6 en lo de README y CLAUDE.md). Un commit, con su make check.
> Tests que rompen a propósito, cada uno con su caso: una viñeta de deuda dentro de la sección de PROJECT_STATE.md; el puntero ausente o cambiado; DEUDA.md ausente; una ruta inexistente citada en DEUDA.md; una línea de DEUDA.md, tras la cabecera, que no es viñeta. En la comparación con main (skill comparar-con-main, clones desechables en D:), los tests nuevos fallan sobre el árbol de main por lo que afirman.
> En el informe: el sha256 de las viñetas antes y después, cuántas son, cuántas acortadas, y los tamaños de PROJECT_STATE.md y de DEUDA.md.
>
> F2 · El cierre, las skills y la hoja (D3, D4b a D4d, D6 en lo de RITUAL y CONTRATO-DE-RAMA, D7, D8). Un commit, con su make check.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/deuda-a-su-fichero y CI de Linux; único fallo aceptado: test_state_check_ok_on_real_repo.
> - Revisor, con este alcance: que la mudanza es byte a byte y no falta ni sobra ninguna deuda; que ninguna guardia de hoy quedó debilitada; que RITUAL, cerrar-rama, entregar-rama, README y CLAUDE.md dicen lo mismo sobre dónde y cuándo se edita la deuda; que una sesión nueva que siga CLAUDE.md, abrir-rama y fase-cero acaba viendo las deudas que tocan su rama.
> - Informe docs/validation/DEUDA-A-SU-FICHERO.md: la 0.0; el inventario; lo hecho; la tabla de tests con su caso que rompe; desviaciones; «Lo que no se pudo medir o decidir»; «Para Aleks» (los cambios de .claude/ si quedaron pendientes); y «Para la orden de cierre» con: cómo se escribe ESTE cierre con la regla nueva (qué ficheros admite su chore(cierre), y que la sesión que cierre arranca con la rama puesta); una propuesta de entrada `###` para esta rama en el «Carril: guardias y deuda» de la hoja; las deudas que llevan fecha o «Dueño: la rama que…», para que el consultor decida si alguna sube a la Next Action (la del grabador F17 1.1 vence hacia el 2026-12-17); el rango de vídeos de A.4; las menciones de D8; y el tamaño final de PROJECT_STATE.md.
> - Cada commit con tests nuevos sube el recuento de PROJECT_STATE.md, o state check falla.
> - La fila de HOLDOUT de cada día, antes del primer make check: la rama no lee material; solo documentos de estado, runbooks, skills, tests y el fichero del diagnóstico. No abras ni cites otras filas de HOLDOUT-EXPOSICIONES.md: añade la tuya al final de su primera tabla. Si cruzas la medianoche, la fila del día nuevo antes de su primer make check.
> - El uso del plan: «no medido».
>
> REGLAS DE SIEMPRE
> Estadiar → make check a fichero → leer el log → commit. Nunca --no-verify. Una guardia no se rodea. Nada escribe mientras corre make check. Un guion que escriba en el repo se ensaya antes en un clon de git worktree, aunque sea corto.
>
> Termina con: «Rama lista para revisión, NO cerrada.»

## Orden de cierre (2026-12-09)

Pegada por Aleks en un solo mensaje, recibida a las 10:40 (reloj local). Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/deuda-a-su-fichero, tras la revisión del consultor (2026-12-09, 11:45 de Lima), pasada por su auditor independiente. Tag: stable/F40j-deuda-a-su-fichero. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 0951d537 en fix/deuda-a-su-fichero contra main 7b407bb7. La mudanza es byte a byte (83 viñetas, el mismo sha256 5836e695…f7efa en la sección de main y en DEUDA.md, medido por el consultor y por su auditor). Ninguna guardia se debilita: test_project_state.py solo gana un comentario, la exención de test_documentos_vivos.py cambia de motivo y no de alcance, y test_deuda.py y test_project_state_rutas.py son altas con sus casos rotos a propósito. RITUAL, cerrar-rama, entregar-rama, README y CLAUDE.md dicen lo mismo sobre dónde y cuándo se edita la deuda. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, PARADA y me lo dices)
> - La rama puesta es trabajo/deuda-a-su-fichero, no main, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama: los de main todavía no nombran docs/state/DEUDA.md.
> - git status --short vacío; git rev-parse HEAD empieza por 0951d537; git rev-parse main origin/main da 7b407bb7 las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40j-deuda-a-su-fichero no existe ni en local ni en origin.
> - Mira la fecha del reloj local. La rama ya tiene fila de HOLDOUT del 2026-12-09. Si el chore(cierre) cae en otro día, la fila de ese día va antes, en su commit propio, como manda RITUAL («Antes del merge: la fila de HOLDOUT del día»). En ese fichero, siempre por número de línea o con git diff -U0, sin imprimir filas ajenas.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-deuda-a-su-fichero.md, bajo «## Orden de cierre (2026-12-09)».
> 2. Una fila NUEVA en docs/validation/HOLDOUT-EXPOSICIONES.md, con la fecha de hoy y el nombre de esta rama, por el diagnóstico sin rama del consultor de esta madrugada (C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-09\RESUMEN.md, sección «Exposición, por partes», que es tu única fuente: no abras los ficheros que nombra). La fila dice, sin copiar ninguna fecha ni cifra: qué fichero y sección vio cada subagente y a qué hora; que el diagnóstico no abrió rama, no commiteó y no usa nada de lo visto; y el juicio del consultor, que es este:
>    - las fechas de meses_reservados.yaml (campo motivo), ENTRADA-MARZO.md, REJILLA-H4.md, DEMO-FTMO.md y PREREGISTRO.md son fechas de calendario o de proceso en documentos commiteados, sin etiqueta ni resultado: no queman;
>    - las cifras de meses de desarrollo ya están publicadas y declaradas por sus ADR: no son holdout;
>    - el agregado de la pregunta de A-56 en knowledge/spec/ambiguedades.yaml lo vio el autor del terreno 7; el consultor no lo ha leído ni ha comprobado su origen; no se usa; no quema ninguna partición, con la reserva de que su origen queda por comprobar (decisión 3, tercera línea);
>    - el consultor cruzó por recuento, sin abrirlas, las fechas de octubre y noviembre que quedaron en la carpeta de salida contra las de CLAUDE.md, PROJECT_STATE.md, la hoja de ruta, RITUAL, ERRORES-RECURRENTES, el README de docs/state y las fechas de commit de main: no queda ninguna sin explicar.
>    Columna de quema: No. Quién: subagentes de una sesión de Claude Code, por encargo del consultor.
>    Además, para el informe y sin imprimir el contenido: git blame -s -L 1966,1973 main -- knowledge/spec/ambiguedades.yaml | cut -c1-9 | sort -u, y de cada sha, git log -1 --format='%h %ad %s' --date=short. Solo eso: qué commit y qué rama escribieron esas líneas.
> 3. En docs/validation/DEUDA-A-SU-FICHERO.md:
>    a) en «La CI de Linux», el run del último commit. Aleks informa del 48239430757; compruébalo con gh (que es de 0951d537, su conclusión, y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo) y escribe lo que midas. Si falla otro test, PARADA.
>    b) antes de «## Estado», una sección «## Revisión del consultor y orden de cierre (2026-12-09)» con el veredicto, los hallazgos C1 a C6, las decisiones 1 a 6 y lo que dio el blame del punto 2.
>    c) «## Estado» conserva su frase y gana una: «Rama lista para revisión, NO cerrada. Revisada por el consultor; orden de cierre recibida el 2026-12-09.»
> 4. git add de los tres ficheros → make check > make-check.log 2>&1 → lee el log (exit 0, ningún failed, la línea SELLO) → commit: docs(deuda-a-su-fichero): la revisión del consultor, la fila del diagnóstico y la orden de cierre.
> 5. Dispensa de esta orden, que el registro del cierre dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos y una línea de DEUDA.md que el consultor ya pasó por los dos tests; la CI de main tras el push atómico es la puerta.
> 6. Dime: «PASO 1 terminado», el sha, el recuento de make check, el run de la CI comprobado y lo que dio el blame. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al informe, al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor; el revisor no lo vio. D3 del encargo nombraba RITUAL, cerrar-rama y entregar-rama en bloque, sin enumerar los pasajes que dicen qué admite el chore(cierre); los encontró el auditor del encargo en la fase 0 (informe, «El encargo frente al repo», punto 4, y desviación 3). Lección para el consultor: cuando un encargo cambia una regla del cierre, se buscan con grep TODAS las listas de «qué admite el commit» en RITUAL y en cerrar-rama antes de escribir la decisión.
> C2 · menor · error del consultor; el revisor no lo vio. D1 decía que la exención de «## Technical Debt» «no cambia» y D5 pedía cambiar su motivo (desviación 4). Bien resuelto: sigue la exención, cambia el texto.
> C3 · importa · de la sesión; el revisor lo vio (a1, b1). Dos veces se imprimieron filas ajenas de HOLDOUT-EXPOSICIONES.md: un grep de la sesión (líneas 269, 291 y 292 de main) y un git diff sin -U0 dado al revisor (290 a 292). Juicio del consultor: NO queman. Son filas del día de ramas del 6 al 8 de diciembre (trabajo/preparacion-julio-2024, trabajo/grabador-sin-bucle dos veces y la apertura de trabajo/puerta-antes-de-f26), identificadas con git blame por su commit, sin leer su texto. Las dos filas de la rama se quedan como están, con «No».
> C4 · menor · de la sesión. Los ocho menores del revisor se corrigieron en 0951d537 sin segunda pasada. Aceptado: el consultor leyó ese diff. Dos son de redacción y el de entregar-rama quita una contradicción con RITUAL (b4) sin crear regla nueva.
> C5 · menor · guardia; el revisor no lo vio. El hook de arranque leyó el título «¿PARADA?» como una PARADA sin respuesta. Va a la rama de guardias.
> C6 · importa · error del consultor, fuera de la rama. En el diagnóstico sin rama del 2026-12-09, dos listas de lectura del consultor incluían knowledge/cases/meses_reservados.yaml (su campo motivo lleva fechas de meses reservados) y knowledge/spec/ambiguedades.yaml (la pregunta de A-56). Lección para el consultor: de esos dos ficheros se dan claves y tramos, nunca el fichero entero, y nunca un grep con contexto.
> Informe que se contradice: la fase 0 y la desviación 3 no listan los mismos pasajes de D3 (paso 3 frente a paso 5 de cerrar-rama; entregar-rama solo en una). No se corrige ahora; queda dicho aquí.
> Recuento de la 0.0 para la serie: 12 afirmaciones, 0 FALSAS, 3 con MATIZ.
>
> DECISIONES DEL CONSULTOR
> 1. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 2. Hoja de ruta: entra G.10 tal como la propones en «Para la orden de cierre», 2, justo después de G.9, con su «Estado: HECHA». Nada más de la hoja. En este cierre, Edit de docs/plan/HOJA-DE-RUTA.md por esta orden, aunque Herramientas de cerrar-rama no lo nombre.
> 3. Deuda (primer uso de la regla nueva): entran TRES líneas al final de docs/state/DEUDA.md, exactamente estas y en este orden:
> - Restos de la mudanza de la deuda (DEUDA-A-SU-FICHERO.md, «Las menciones que no se persiguen», «Lo que no se pudo medir o decidir» y «Para la orden de cierre» 6): Herramientas y Artefacto de la skill cerrar-rama no nombran la hoja de ruta; docs/state/README.md no recoge el encabezado «Technical Debt REESCRITA» que HISTORIA ya usa; siguen las remisiones viejas a «PROJECT_STATE.md, Technical Debt» que el informe lista; y el agente auditor-encargo toma el orden de «la entrada F de la Next Action», que hoy trata de otra cosa. Dueño: la próxima rama de guardias.
> - Ni la skill entregar-rama ni el agente revisor llevan escrito el comando para ver las filas propias de HOLDOUT-EXPOSICIONES (git diff -U0, o el número de línea), y en trabajo/deuda-a-su-fichero se imprimieron filas ajenas dos veces (DEUDA-A-SU-FICHERO.md, desviaciones 1 y 7). Dueño: la próxima rama de guardias.
> - La pregunta de A-56 en knowledge/spec/ambiguedades.yaml lleva, según el diagnóstico sin rama del 2026-12-09 (terreno 7), un agregado por mes sobre un rango que incluye un mes con días reservados; el consultor no lo ha leído ni comprobado, y lo ve cualquiera que lea la spec. Falta saber de dónde sale, si su rama lo declaró y si tiene que salir del texto (docs/runbooks/AMBIGUEDADES.md). Dueño: la próxima rama que toque ambiguedades.yaml, por encargo del consultor.
>    Ninguna deuda sale.
> 4. La clase «Technical Debt REESCRITA» sigue siendo una excepción declarada, no una regla, hasta la rama de guardias.
> 5. A.4 (el rango de vídeos de la copia de seguridad) no se toca: depende de un dato que solo tiene Aleks, y el consultor se lo pregunta.
> 6. Las tres filas de HOLDOUT de la rama (8 y 9 de diciembre y la del diagnóstico) se quedan con «No».
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: el registro del cierre al final, con la forma del de trabajo/puerta-antes-de-f26 (la orden, el tag con stable/F40j-deuda-a-su-fichero^{commit}, lo hecho por fase con sus sha, la CI de Linux con sus dos runs y la dispensa del PASO 1.5, el revisor, las desviaciones, C1 a C6 y las decisiones 1 a 6);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, rellenada como dice «Como se rellena» (con el modelo del revisor, leído de su fichero): el revisor, 0 bloquea, 2 importa, 8 menor; lo que no vio y vio el consultor: C1, C2 y C5; C3 lo vio el revisor; C4 y C6 van en la columna de notas; las lecciones de C1, C3 y C6;
> - docs/plan/HOJA-DE-RUTA.md: G.10 (decisión 2);
> - docs/state/DEUDA.md: las tres líneas de la decisión 3.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py o test_project_state_rutas.py fallan por las líneas nuevas, PARADA con el mensaje del test: no las reescribas por tu cuenta.
> git log --oneline main..trabajo/deuda-a-su-fichero tiene que dar 7 commits (los 5 de hoy, el PASO 1 y el chore(cierre)); 8 si hizo falta el commit de la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/deuda-a-su-fichero: la deuda técnica sale de PROJECT_STATE.md a docs/state/DEUDA.md, con sus guardias, y el cierre y las skills dicen dónde vive
> Tag anotado stable/F40j-deuda-a-su-fichero con este mensaje:
> F40j · la deuda técnica, en su fichero
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40i-puerta-antes-de-f26 (1f5bf75f)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing (ya dice 2424), ni Change Log, ni Completed Features, ni docs/state/DEUDA.md. Mensaje: docs(state): trabajo/deuda-a-su-fichero, cerrada en main (stable/F40j-deuda-a-su-fichero).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/deuda-a-su-fichero en origin.
>
> INFORME FINAL
> sha de main y del merge; el tag y a qué commit apunta; run de la CI de main y su conclusión; ramas que quedan en local y en origin; tamaño de PROJECT_STATE.md en bytes; número de viñetas de docs/state/DEUDA.md (tienen que ser 86); y una línea sobre cómo fue el primer cierre con la regla nueva: qué paso de RITUAL o de cerrar-rama no casó con lo que hubo que hacer, si alguno.
