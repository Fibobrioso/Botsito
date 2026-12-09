# Encargo · trabajo/cierre-escrito

Dado por Aleks (consultor) el 2026-12-09, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-09, 13:45 de Lima), pasado por su auditor independiente. Rama: trabajo/cierre-escrito. Tag previsto al cerrar: stable/F40k-cierre-escrito (no se crea en esta rama). Ábrela con la skill abrir-rama y copia este encargo tal cual a docs/encargos/trabajo-cierre-escrito.md.
>
> BASE (compruébala con git antes del primer commit; si algo no cuadra, PARADA)
> - main y origin/main en 31f6b740, el commit de estado sobre el merge 9327f6fa del tag stable/F40j-deuda-a-su-fichero; árbol limpio; CI de main de ese commit en verde (run 48358358120, según el mensaje final del cierre: compruébalo); ninguna rama trabajo/, feature/ ni fix/ en local ni en origin.
> - PROJECT_STATE.md pesa 10.091 bytes y docs/state/DEUDA.md tiene 86 viñetas.
>
> CONTRATO
> - rama: trabajo/cierre-escrito · riesgo: medio (cambia tres skills, dos agentes, RITUAL, CLAUDE.md y el README de docs/state; no toca src/, ningún hook ni el material) · artefacto: docs/validation/CIERRE-ESCRITO.md · tramo: "Carril: guardias y deuda" (entre comillas en el YAML).
> - rutas_permitidas: docs/encargos/trabajo-cierre-escrito.md; docs/validation/CIERRE-ESCRITO.md; docs/validation/HOLDOUT-EXPOSICIONES.md (la fila de cada día); docs/state/HISTORIA.md (el Archivo de la apertura y la deuda que sale); PROJECT_STATE.md; docs/state/DEUDA.md; docs/state/README.md; CLAUDE.md; docs/runbooks/RITUAL.md; .claude/skills/fase-cero/SKILL.md; .claude/skills/entregar-rama/SKILL.md; .claude/skills/cerrar-rama/SKILL.md; .claude/skills/retomar-rama/SKILL.md; .claude/agents/revisor.md; .claude/agents/auditor-encargo.md; tests/unit/test_estado_sesion.py; tests/unit/test_revisor.py.
> - rutas_protegidas: knowledge/; docs/adr/; src/; scripts/; mql5/; tools/; .claude/hooks/; .claude/settings.json.
> - comprobaciones: uv run botsito state check; uv run pytest tests/unit/test_estado_sesion.py tests/unit/test_revisor.py tests/unit/test_skills.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_deuda.py -q; make check > make-check.log 2>&1.
> - El contrato se permite a sí mismo. Si a mitad de rama hace falta otra skill u otro runbook que describa el mismo mecanismo, amplíalo en un commit propio y dilo en el informe; si la ruta es una protegida, PARADA.
>
> OBJETIVO
> Que lo que los cinco últimos cierres hicieron a mano quede escrito donde la sesión lo lee: la fase 0 tiene un título para «no paro» que el hook de arranque no confunde con una PARADA, y trae escrita la 0.0; RITUAL y cerrar-rama describen la orden de cierre tal como llega; entregar-rama y el revisor llevan el comando para ver sus filas de HOLDOUT sin imprimir las ajenas. Con ello se paga una de las tres deudas que anotó F40j y parte de otra.
>
> QUÉ NO CAMBIA
> - Ningún hook: ni .claude/hooks/estado_sesion.py, ni la guardia, ni .claude/settings.json. La expresión con que el hook reconoce una PARADA se queda como está: avisa de más, nunca de menos, y eso se conserva.
> - Ningún test existente se borra ni se relaja; test_estado_sesion.py y test_revisor.py solo ganan casos.
> - Ningún bloque de código de RITUAL.md (test_push_atomico.py fija que haya un solo git push, el atómico; test_hooks_utf8.py, lo de PYTHONUTF8). Si alguno tuviera que cambiar, PARADA.
> - Cuándo se pide la CI de Linux de fix/ («si toca la plataforma»): no se toca en esta rama.
> - src/, scripts/, knowledge/, docs/adr/, mql5/, la hoja de ruta y la Next Action.
> - Los pendientes de G.1 y G.4 de la hoja que nombran cerrar-rama (los make check si cambia el Makefile, el ensayo del merge en un clon, las notas del consultor para la orden): no se recogen aquí; se quedan donde están.
>
> LECTURA (vale para ti, para el auditor-encargo y para el revisor; cópiala entera en lo que les pases)
> - No abras ni imprimas líneas de docs/validation/HOLDOUT-EXPOSICIONES.md: para tu fila, el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md.
> - No abras docs/adr/0021, 0036, 0037, 0041, 0043, 0092 ni 0099; ni src/botsito/corpus/libro.py; ni tests/unit/test_guardia_claude.py (tampoco con un grep sobre tests/unit entero: nombra los ficheros); ni las líneas 39 a 119 de tests/unit/test_puerta_holdout.py; ni knowledge/cases/meses_reservados.yaml; ni knowledge/spec/ambiguedades.yaml.
> - De docs/state/HISTORIA.md, solo tramos por número de línea o sus encabezados.
> - La rama no lee material del trader.
> - En C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-09\ puedes leer T8-LECCIONES-CIERRES.md y sus .patch como mapa, y nada más de esa carpeta. Son de main en 7b407bb7, anteriores a F40j: sus números de línea están viejos, nunca se aplicaron ni se probaron, y su boceto del hook queda DESCARTADO por D1. No uses git apply: escribe cada cambio a mano contra el main de hoy.
>
> DECISIONES DEL CONSULTOR
> D1 · El hook no se cambia. El aviso «ESPERANDO al consultor» sin PARADA salió en cuatro ramas porque la skill fase-cero no da título para una fase 0 que no para, y cada sesión improvisó uno con la palabra PARADA en mayúsculas («(sin PARADA)», «¿PARADA?»), que el hook lee como PARADA. Se arregla en la skill (D2). El auditor del consultor midió que estrechar la expresión del hook callaría cabeceras reales de informes antiguos (por ejemplo las de la forma «4.3 PARADA: …»): por eso se descarta.
> D2 · La fase 0 que no para. En la skill fase-cero, cuando el encargo dice cuándo seguir y no se da ninguna de sus condiciones, la sección de decisiones se titula exactamente «## Decisiones de la sesión (sin parada)», con «parada» en minúsculas y sin la palabra en mayúsculas en ninguna cabecera de la fase 0; la skill dice por qué (el hook). Cuando sí para, sigue siendo «## Lo que necesito que decidas», como hoy. Se ponen al día TODAS las menciones del título en fase-cero (hoy: el paso 6, «Cuando llega la respuesta», Artefacto y Verificación), el punto de revisor.md que lo exige y retomar-rama: aceptan los dos títulos y dicen cuál es cuál. El fragmento «Lo que necesito que decidas» que test_revisor.py fija en revisor.md se queda, y test_revisor.py gana el fragmento del título nuevo.
>    En tests/unit/test_estado_sesion.py, dos casos nuevos que documentan el porqué. Son de REGRESIÓN, verdes antes y después, porque el hook no cambia (no hay que verlos en rojo): con la cabecera «## Decisiones de la sesión (sin parada)» el hook NO dice ESPERANDO; con «## Decisiones (sin PARADA)» SÍ lo dice.
> D3 · La 0.0 escrita. La skill fase-cero gana, como primer punto de su paso 3 y sin renumerar los pasos, «0.0 · Afirmaciones del consultor»: cada hecho que el encargo da por cierto se mide en la máquina y se marca CIERTA, FALSA o MATIZ con su evidencia, antes del resto del inventario; una FALSA que cambia una decisión es PARADA (decisión de Aleks del 2026-11-29, que hasta hoy solo vive en ERRORES-RECURRENTES y en los encargos). El agente auditor-encargo la nombra como lo primero que contrasta.
> D4 · La orden de cierre, como llega. RITUAL.md y la skill cerrar-rama pasan a decir, en prosa:
>    a) que la orden de cierre puede traer un PASO 1: un commit de la rama, sellado, anterior al /cerrar-rama, que copia la orden TAL CUAL al final del encargo y en el informe y hace lo que la orden mande (así se hizo de F40f a F40j). Se hace con el contrato todavía en la rama, así que cabe en sus rutas_permitidas y lleva la fila de HOLDOUT del día. La frase de RITUAL «Es el único commit que el cierre añade a la rama, salvo el de la fila del día» se corrige para contarlo, y con ella las cuentas de commits del cierre que haya en RITUAL y en cerrar-rama (Entradas y Verificación);
>    b) que el registro de HISTORIA lleva además las filas de HOLDOUT de la rama (por fecha, sin copiarlas) y las decisiones de la orden;
>    c) que el mensaje final del cierre lleva, además de sha, tag, run y conclusion: las ramas que quedan en local y en origin, el tamaño de PROJECT_STATE.md y el número de viñetas de docs/state/DEUDA.md (en Artefacto de cerrar-rama, y una frase en RITUAL donde habla del mensaje final);
>    d) Herramientas y Artefacto de cerrar-rama nombran docs/plan/HOJA-DE-RUTA.md (y Artefacto, también docs/state/DEUDA.md), que el paso 3 ya edita;
>    e) que si la rama que se cierra cambia RITUAL.md o cerrar-rama, la sesión que cierra lee los de la rama, no los de main.
> D5 · HOLDOUT sin filas ajenas. entregar-rama y revisor.md llevan escrito que de docs/validation/HOLDOUT-EXPOSICIONES.md solo se mira la fila propia, con git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md o por número de línea, y que el comando que se le pasa a un subagente va entero y con -U0. Entra además en entregar-rama: las negativas de la guardia se declaran en una sección propia del informe; uv run botsito state check antes del make check cuando el commit añade tests; y las horas del informe salen de date, no de memoria. En revisor.md, el ensayo sobre copias sueltas se busca también en el diff, no solo «si el informe lo cuenta».
> D6 · CLAUDE.md, «Trampas medidas», una viñeta nueva sobre lo que puede ir delante de una ejecución en un mismo comando. Mídelo antes en la cabecera de .claude/hooks/guardia.py y en las funciones _es_preparacion y _exigir_lo_de_antes (solo eso de la guardia) y escribe lo que midas. Lo que leyó el auditor del consultor: delante de una ejecución (un guion, pytest, botsito, make, uv run) solo cabe preparación de una lista cerrada (cd con un argumento, asignaciones literales, export literal y set en sus formas admitidas) y detrás, en la tubería, filtros que no escriben; por eso git add seguido de uv run en el mismo comando se niega, y cada uno va en su llamada. Es documental: la guardia no se toca. No escribas «dos ejecutables»: la regla no es esa.
> D7 · docs/state/README.md recoge el tercer encabezado que HISTORIA ya usa una vez, con su forma: «# Technical Debt REESCRITA · excepción declarada en <rama> (<fecha>)». Es una excepción que solo abre una orden de cierre del consultor, que la nombra; no es una vía que la sesión elija.
> D8 · auditor-encargo.md: la frase que toma el orden de «la entrada F de la Next Action» pasa a decir que el orden lo da la hoja de ruta, sin nombrar ninguna letra.
> D9 · La deuda, con la regla de F40j (se edita en la rama, en el commit que la paga):
>    - la línea de DEUDA.md que empieza por «Ni la skill entregar-rama ni el agente revisor llevan escrito el comando…» SALE en el commit de D5, a HISTORIA, bajo «# Technical Debt PAGADA · sale de docs/state/DEUDA.md en trabajo/cierre-escrito (<fecha del día>)», con su texto literal, su condición y su evidencia, como dice el README;
>    - la que empieza por «Restos de la mudanza de la deuda…» NO se toca ni se reescribe: esta rama paga parte (D4d, D7, D8) y queda el resto. En «Para la orden de cierre» escribe qué partes quedan pagadas y cuáles no; qué se hace con la línea lo dice la orden;
>    - la de A-56 no se toca.
>    Una línea nueva entra solo si descubres una deuda que esta rama no paga; dila en el informe.
>
> FASE 0 (un commit, con su make check). No para, salvo: una afirmación FALSA de la 0.0 que cambie una decisión; que un cambio pedido obligue a tocar una ruta protegida, un bloque de código de RITUAL o a relajar un test; o que Claude Code no deje editar alguno de los ficheros del contrato. Como esta fase 0 no para, titula su sección de decisiones como manda D2, desde ya.
> 0.0 · Afirmaciones del consultor, medidas en su clon de main 31f6b740 por él y por su auditor. Márcalas CIERTA, FALSA o MATIZ con evidencia:
>  1. .claude/hooks/estado_sesion.py:29 es PARADA = re.compile(r"PARADA|Lo que necesito que decidas"), sin ancla y sin IGNORECASE: «(sin parada)» en minúsculas no casa y «(sin PARADA)» sí.
>  2. tests/unit/test_estado_sesion.py solo llama a estado(); sus casos usan las cabeceras «1. Lo que necesito que decidas» y «2. Respuesta del consultor a la PARADA», y test_rama_con_contrato exige que la salida tenga menos de 15 líneas.
>  3. .claude/skills/fase-cero/SKILL.md tiene ocho pasos (1 leer, 2 auditor, 3 inventario, 4 deudas, 5 ADR, 6 la sección de decisiones con la forma exacta «## Lo que necesito que decidas», 7 sellar, 8 PARAR salvo que el encargo diga cuándo seguir); el título aparece además en «Cuando llega la respuesta», en Artefacto y en Verificación; la única remisión a un número de paso es interna («formato del paso 6»).
>  4. tests/unit/test_revisor.py fija en revisor.md quince fragmentos, entre ellos «Lo que necesito que decidas», «El encargo, punto por punto» y «HOLDOUT-EXPOSICIONES», y de su frontmatter el nombre, el modelo, las herramientas y el hook; de auditor-encargo.md, el nombre, las herramientas y el hook. Tocar solo el cuerpo sin borrar fragmentos no rompe nada.
>  5. tests/unit/test_skills.py exige que exista toda ruta entre comillas invertidas cuyo primer término empiece por docs/, src/, scripts/, tests/, knowledge/ o .claude/, y todo nombre que siga a «skill», «agente» o «subagente». El comando git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md entre comillas invertidas no lo rompe, porque empieza por git. No escribas en una skill la ruta del informe de esta rama.
>  6. git grep -n -i "0\.0 ·\|afirmaciones del consultor" main -- .claude docs/runbooks/RITUAL.md no da nada.
>  7. docs/runbooks/RITUAL.md:146-148 dice «Es el único commit que el cierre añade a la rama, salvo el de la fila del día», y «PASO 1» no aparece en RITUAL, en .claude/skills ni en CLAUDE.md.
>  8. En cerrar-rama, Herramientas (líneas 53-58) da Edit para PROJECT_STATE.md, HISTORIA, ERRORES-RECURRENTES y DEUDA.md y termina en «Nada mas»; el paso 3 edita docs/plan/HOJA-DE-RUTA.md (línea 82); Artefacto (117-122) no nombra ni la hoja ni DEUDA.md; Verificación sí las nombra.
>  9. «-U0» no aparece en .claude/skills, .claude/agents, docs/runbooks/RITUAL.md ni CLAUDE.md.
>  10. docs/state/README.md no contiene «REESCRITA»; docs/state/HISTORIA.md tiene un solo encabezado «# Technical Debt REESCRITA», en la línea 26385, con la forma «· excepción declarada en <rama> (<fecha>)».
>  11. .claude/agents/auditor-encargo.md:57 dice que el orden lo dan «la propia hoja y la entrada F de la Next Action».
>  12. .claude/agents/revisor.md:95-96 mira los ensayos sobre copias sueltas «(si el informe lo cuenta)», y su línea 120 exige «Lo que necesito que decidas» (o su PARADA).
>  13. Las tres últimas viñetas de docs/state/DEUDA.md (líneas 107 a 109) empiezan por «Restos de la mudanza de la deuda», «Ni la skill entregar-rama ni el agente revisor» y «La pregunta de A-56».
>  14. docs/state/README.md (hacia las líneas 80-102) manda que una deuda pagada salga a HISTORIA con su texto literal, su condición (a) a (d) y su evidencia, bajo «# Technical Debt PAGADA» o «RECLASIFICADA» seguido de «· sale de docs/state/DEUDA.md en <rama> (<fecha>)», y que lo que se queda no se reescribe.
>  15. La hoja de ruta no tiene entrada para esta rama ni hay letra de la Next Action que la nombre: el tramo es el carril, y la entrada se propone para el cierre, como G.10.
>  16. Sin medir por el consultor, mídelo tú: que Claude Code deja editar con Edit los ficheros de .claude/skills y .claude/agents de este contrato (F40j lo hizo sin que nada lo pidiera); y que la guardia deja ejecutar uv run pytest tests/unit/test_estado_sesion.py una vez cambiado ese test en la rama. Si niega el pytest suelto, no es PARADA y no se rodea: decláralo en el informe y vale el make check, que lo ejecuta.
> 0.1 · Lee los cuerpos de tests/unit/test_estado_sesion.py, test_revisor.py, test_skills.py, test_push_atomico.py y test_hooks_utf8.py y di qué texto de lo que esta rama toca fijan.
> 0.2 · Con git grep sobre .claude/skills, .claude/agents, docs/runbooks y CLAUDE.md, lista TODAS las menciones de: «Lo que necesito que decidas»; «único commit»; las cuentas de commits del cierre; el contenido del mensaje final de un cierre. Cada una, con fichero y línea, y al lado: se cambia (qué decisión), o no se toca (por qué). Una mención viva fuera del contrato se añade al contrato o se declara; una de ERRORES-RECURRENTES es registro de su rama y no se edita.
> 0.3 · Las deudas de docs/state/DEUDA.md que nombran lo que esta rama toca (paso 4 de fase-cero).
> 0.4 · El auditor-encargo, con la LECTURA de arriba copiada. La skill lo pone antes del inventario: sigue el orden de la skill.
>
> F1 · La fase 0 escrita y lo documental (D2, D3, D6, D7, D8). Un commit: fase-cero, retomar-rama, revisor.md (lo de D2), auditor-encargo, CLAUDE.md, docs/state/README.md, y los casos nuevos de test_estado_sesion.py y test_revisor.py. El fragmento nuevo de test_revisor.py sí se ve en rojo antes de tocar revisor.md (test primero, sin commitear el rojo); los dos de test_estado_sesion.py son de regresión y se dice así en el informe.
>
> F2 · El cierre y la entrega (D4, D5, D9). Un commit: RITUAL, cerrar-rama, entregar-rama, revisor.md (lo de D5), DEUDA.md e HISTORIA. Tras él, una tabla en el informe, pasaje por pasaje, de lo que RITUAL, cerrar-rama y entregar-rama dicen sobre el PASO 1, las cuentas de commits y el mensaje final: tienen que decir lo mismo.
>
> Cada commit, con el orden de siempre: estadiar → uv run botsito state check si añadió tests → make check > make-check.log 2>&1 → leer el log → commit. Las horas del informe, con date.
>
> ENTREGA (skill entregar-rama, la de esta rama una vez cambiada)
> - Push como fix/cierre-escrito y CI de Linux del último commit. Único fallo aceptado: tests/unit/test_cli.py::test_state_check_ok_on_real_repo.
> - Revisor, con el informe terminado y la LECTURA copiada, con este alcance: que ningún test se relajó y ningún hook cambió; que las menciones del inventario 0.2 quedaron todas tratadas; que RITUAL, cerrar-rama y entregar-rama no se contradicen entre sí ni con CLAUDE.md y el README de docs/state; que la viñeta nueva de CLAUDE.md no afirma de la guardia nada que no esté medido. Para ver las filas de la rama, el comando con -U0, entero. Si arreglas algo tras su pasada, segunda pasada sobre ese diff.
> - Informe docs/validation/CIERRE-ESCRITO.md: la base; la 0.0; lo que fijan los tests; el inventario 0.2; lo hecho por fase con sus sha; los tests nuevos (cuál se vio en rojo y cuáles son de regresión); la tabla «El encargo, punto por punto»; las negativas de la guardia, si las hubo; desviaciones; «Lo que no se pudo medir o decidir»; «Para Aleks»; «Para la orden de cierre» (qué partes de la deuda «Restos de la mudanza…» quedan pagadas y cuáles no; la entrada propuesta para el «Carril: guardias y deuda» de la hoja; lo que quede de T8 sin hacer, incluida la CI de fix/ en toda rama, que esta rama no decide); la CI; el informe del revisor, tal cual; y el Estado.
> - Frase final del informe y del mensaje: «Rama lista para revisión, NO cerrada.» Esta rama no cierra ni crea el tag: espera la orden de cierre de Aleks.

## Orden de cierre (2026-12-09)

Pegada por Aleks en un solo mensaje, recibida a las 16:47 de Lima (`date`). Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/cierre-escrito, tras la revisión del consultor (2026-12-09; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40k-cierre-escrito. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 987811bd en fix/cierre-escrito contra main 31f6b740, en el clon del consultor y por su auditor. Ningún hook ni settings.json cambia; src/, scripts/, knowledge/, docs/adr/, mql5/, tools/ y la hoja, sin diff; los tests solo ganan líneas (dos casos de regresión del hook y un fragmento del revisor); los bloques de código de RITUAL son idénticos en main y en la rama. RITUAL, cerrar-rama, entregar-rama y CONTRATO-DE-RAMA dicen lo mismo del PASO 1, de las cuentas de commits y del mensaje final; fase-cero, revisor y retomar-rama, lo mismo de los dos títulos. La ampliación del contrato con CONTRATO-DE-RAMA.md en el commit de la fase 0 se acepta. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/cierre-escrito, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama (su propia regla nueva).
> - git status --short vacío; HEAD empieza por 987811bd; git rev-parse main origin/main da 31f6b740 las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40k-cierre-escrito no existe ni en local ni en origin.
> - La rama ya tiene fila de HOLDOUT del 2026-12-09. Si el chore(cierre) cae en otro día, la fila de ese día va antes, en su commit propio, como manda RITUAL, y el encabezado REESCRITA de la decisión 3 lleva la fecha de ese día.
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas: el hook de arranque la leería como una sin respuesta. Usa solo la cabecera que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-cierre-escrito.md, bajo «## Orden de cierre (2026-12-09)», y TAL CUAL en docs/validation/CIERRE-ESCRITO.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-09)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro.
> 2. Una fila NUEVA en docs/validation/HOLDOUT-EXPOSICIONES.md, de hoy y con el nombre de esta rama, por una exposición del auditor independiente del consultor al revisar el encargo de esta rama, antes de entregarlo (antes de las 12:46 de Lima, hora no medida): un git grep de la palabra «RITUAL» sobre tests/unit y tests/contract le imprimió siete líneas de tests/unit/test_guardia_claude.py (las 1028, 1108, 1147, 1149, 1158, 1183 y 1339 de main), fichero que tenía vetado. Según declara, son nombres de listas y un docstring, sin fechas ni resultados; no se citan ni se usan. Juicio del consultor: no quema. Columna de quema: No. No abras ese fichero para comprobarlo. Localiza el sitio de la fila por número de línea o con git diff -U0.
> 3. En docs/validation/CIERRE-ESCRITO.md, además:
>    a) en «La CI de Linux», el run del último commit: Aleks informa del 48404217984 sobre 987811bd; compruébalo con gh (commit, conclusión y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo). Si falla otro, te detienes;
>    b) «## Estado» conserva lo que dice (con su «lista para revisión») y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-09.»
> 4. git add de los tres ficheros → make check > make-check.log 2>&1 → lee el log → commit: docs(cierre-escrito): la revisión del consultor, la fila del auditor y la orden de cierre.
> 5. Dispensa de esta orden, que el registro dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos; la CI de main tras el push atómico es la puerta.
> 6. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor; el revisor no lo vio. D6 del encargo pedía medir, pero llevaba escrito como hecho «por eso git add seguido de uv run en el mismo comando se niega», tomado de lo que su auditor había leído en la guardia sin ejecutarlo. La medida de la sesión lo matizó: se niega con uv run botsito state check y con make check, y pasa con uv run ruff; la viñeta se escribió con lo medido. Lección para el consultor: lo que un auditor lee de un mecanismo va en el encargo solo como «mídelo», sin el «por eso».
> C2 · menor · error del consultor. La cabecera del encargo dice «13:45 de Lima» y la sesión lo tenía a las 12:46: una hora escrita sin reloj, otra vez. Lección: el consultor no pone hora en la cabecera; la pone la sesión con date al recibirlo.
> C3 · menor · error del consultor. La 15 de la 0.0 decía que la entrada de la hoja se propondría «como G.10», que ya existía.
> C4 · importa · de la sesión; lo vio el revisor (b1, bloquea). En F2, entregar-rama pasó a mandar lo preparado para la orden «al PASO 1 o al chore(cierre)», contra RITUAL, cerrar-rama y el README, y la tabla de coherencia lo daba por bueno. Arreglado en 987811bd. La tabla pasaje por pasaje no sustituye al revisor.
> C5 · menor · de la sesión, declaradas o vistas por el revisor (no cuentan como hallazgos del consultor): el auditor-encargo lanzado después de empezar a medir (desviación 1); la ampliación del contrato en el commit de la fase 0 (2); las lecturas de más en guardia.py, de la sesión y del revisor (3 y 5); el listado de nombres de la carpeta del diagnóstico (4); y la hora «12:46» de la fila de la rama, que es la de empezar a abrirla (la fila no se edita).
> Recuento de la 0.0 para la serie: 16 afirmaciones; al cerrar la fase 0, 11 CIERTAS y 5 con MATIZ; al final, 12 y 4, con una parte FALSA dentro de la 15 que no cambia ninguna decisión.
>
> DECISIONES DEL CONSULTOR
> 1. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 2. Hoja de ruta: entra G.11 tal como la propones en «Para la orden de cierre», 3, justo después de G.10, con su «Estado: HECHA». Nada más de la hoja.
> 3. Deuda, primera línea. La que empieza por «Restos de la mudanza de la deuda…» se REESCRIBE por esta orden, que la nombra (docs/state/README.md, la excepción que esta misma rama escribe): su texto de antes va literal a HISTORIA bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/cierre-escrito (2026-12-09)», con el motivo (tres de sus cuatro partes quedaron pagadas por D4d, D7 y D8 de esta rama, con sus commits) y esta orden; y en DEUDA.md, en su mismo sitio, queda exactamente esta línea:
> - Quedan remisiones viejas a «PROJECT_STATE.md, Technical Debt» en ficheros que la mudanza de la deuda no tocó (DEUDA-A-SU-FICHERO.md, «Las menciones que no se persiguen» y «Lo que no se pudo medir o decidir»): varios ADR, docs/runbooks/DECISIONES-DE-PROCESO.md y los demás que ese informe lista. Dueño: la próxima rama que toque cada fichero vivo (los registros y los congelados no se editan); en un ADR, solo con recuadro.
> 4. Deuda, una línea nueva al final de DEUDA.md, exactamente esta:
> - Del repaso de los cierres de F40f a F40j queda sin escribir en RITUAL, las skills, los agentes y el README de docs/state lo que lista CIERRE-ESCRITO.md, «Para la orden de cierre» 4, 5 y 7; entre ello, si la CI de fix/ se pide en toda rama y quién copia la orden cuando no trae PASO 1, que decide el consultor antes de esa rama. Dueño: la próxima rama de guardias.
>    La de A-56 no se toca. Ninguna deuda sale en el cierre (la de las filas de HOLDOUT ya salió en F2).
> 5. «Sin PASO 1 nadie copia la orden» (b2 del revisor): no se cambia nada más en el repo que la línea de la decisión 4. Las cinco últimas órdenes y esta traen PASO 1; si una llegara sin él, la sesión pregunta antes de seguir.
> 6. Las dos filas de HOLDOUT de la rama (la de la apertura y la del auditor) se quedan con «No».
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: el bloque REESCRITA de la decisión 3 y, al final, el registro del cierre con la forma del de trabajo/deuda-a-su-fichero (la orden, el tag con stable/F40k-cierre-escrito^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ y la dispensa del PASO 1.5, las tres pasadas del revisor, las desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C5 y las decisiones 1 a 6);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena», con el modelo del revisor leído de su fichero: las tres pasadas con sus recuentos, leídos del informe; lo que no vio y vio el consultor: C1, C2 y C3; C4 lo vio el revisor; C5 no cuenta; las lecciones de C1, C2 y C4;
> - docs/plan/HOJA-DE-RUTA.md: G.11 (decisión 2);
> - docs/state/DEUDA.md: las decisiones 3 y 4.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py o test_project_state_rutas.py fallan por las líneas de las decisiones 3 y 4, te detienes con el mensaje del test: no las reescribas por tu cuenta.
> git log --oneline main..trabajo/cierre-escrito tiene que dar 7 commits (los 5 de hoy, el PASO 1 y el chore(cierre)); 8 si hizo falta el commit de la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/cierre-escrito: la fase 0 que no para y la 0.0, escritas; RITUAL y cerrar-rama con el PASO 1 de la orden; HOLDOUT sin filas ajenas
> Tag anotado stable/F40k-cierre-escrito con este mensaje:
> F40k · el cierre, escrito como se hace
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40j-deuda-a-su-fichero (9327f6fa)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing (ya dice 2426), ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/cierre-escrito, cerrada en main (stable/F40k-cierre-escrito).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/cierre-escrito en origin.
>
> MENSAJE FINAL
> El que manda Artefacto de cerrar-rama de la rama (sha final de main, tag, run de la CI de main y su conclusion, ramas que quedan, tamaño de PROJECT_STATE.md y viñetas de DEUDA.md, que tienen que ser 86), y dos cosas más que pide esta orden: el sha del merge, y una línea sobre qué paso del RITUAL o de cerrar-rama recién escritos no casó con lo que hubo que hacer en este cierre, si alguno.
