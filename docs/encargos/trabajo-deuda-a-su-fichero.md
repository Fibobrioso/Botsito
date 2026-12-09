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
