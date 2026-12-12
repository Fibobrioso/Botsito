# Encargo · trabajo/restos-de-textos

Dado por Aleks (consultor) el 2026-12-11, en un solo mensaje, recibido a las 16:18 de Lima (`date`). Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ENCARGO DE RAMA del consultor (2026-12-11; la hora de recepción la pones tú con date), pasado por su auditor independiente. Rama: trabajo/restos-de-textos. Tag previsto al cerrar: stable/F40o-restos-de-textos (no se crea en esta rama). Ábrela con la skill abrir-rama y copia este encargo tal cual a docs/encargos/trabajo-restos-de-textos.md.
>
> POR QUÉ AHORA
> Es la última rama de infraestructura antes del ADR de la salida C (decisión del consultor del 2026-12-11, tras el balance del método). Rama corta: cierra los huecos que el revisor, el auditor y el propio cierre de trabajo/textos-de-infraestructura encontraron en los textos que esa rama escribió. Solo textos y un test de texto.
>
> BASE (compruébala con git antes del primer commit; si algo no cuadra, PARADA)
> - main y origin/main en 6db8914f, el commit de estado sobre el merge 87538a7e del tag stable/F40n-textos-de-infraestructura; árbol limpio; ninguna rama trabajo/, feature/ ni fix/ en local ni en origin. La CI de main de ese commit es el run 48826806482, success según el mensaje final del cierre: compruébalo.
> - PROJECT_STATE.md pesa 10.168 bytes y dice 2445 funciones de test; docs/state/DEUDA.md tiene 94 viñetas.
> - Es la primera rama que se abre con el paso 1 nuevo de abrir-rama (el último tag, de PROJECT_STATE.md cruzado con HISTORIA): di en el informe si casó tal como está escrito.
>
> CONTRATO
> - rama: trabajo/restos-de-textos · riesgo: bajo · artefacto: docs/validation/RESTOS-DE-TEXTOS.md · tramo: "Carril: guardias y deuda" (entre comillas en el YAML).
> - rutas_permitidas, cada una tal cual y sin nada detrás: docs/encargos/trabajo-restos-de-textos.md; docs/validation/RESTOS-DE-TEXTOS.md; docs/validation/HOLDOUT-EXPOSICIONES.md; docs/state/HISTORIA.md; PROJECT_STATE.md; CLAUDE.md; docs/runbooks/RITUAL.md; docs/runbooks/LECTURA.md; docs/runbooks/README.md; docs/runbooks/AMBIGUEDADES.md; docs/runbooks/ERRORES-RECURRENTES.md; .claude/skills/cerrar-rama/SKILL.md; .claude/skills/entregar-rama/SKILL.md; .claude/skills/fase-cero/SKILL.md; .claude/skills/activar-sesion/SKILL.md; .claude/agents/auditor-encargo.md; tests/unit/test_skills.py.
> - Lo que el contrato no puede acotar y vale igual: de HOLDOUT-EXPOSICIONES.md, solo la fila de cada día; de HISTORIA.md, solo el Archivo de la apertura; de ERRORES-RECURRENTES.md, solo la celda de su línea 30 que nombra RITUAL (D7), ninguna fila de rama. El revisor lo comprueba con el diff.
> - rutas_protegidas: knowledge/; docs/adr/; docs/plan/; docs/state/DEUDA.md; src/; scripts/; mql5/; tools/; .claude/hooks/; .claude/settings.json; .github/; Makefile; docs/runbooks/DECISIONES-DE-PROCESO.md.
> - comprobaciones: uv run botsito state check; uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_estado_sesion.py -q; make check > make-check.log 2>&1.
> - Si hace falta otro texto que describa el mismo mecanismo, amplía el contrato en un commit propio y dilo; si la ruta es una protegida, PARADA.
>
> OBJETIVO
> Que los textos de trabajo que escribió trabajo/textos-de-infraestructura queden sin los huecos que ya se les conocen.
>
> QUÉ NO CAMBIA
> - Ningún hook, ni .claude/settings.json, ni .github/, ni el Makefile, ni src/, scripts/, knowledge/, mql5/, ningún ADR, la hoja de ruta ni la Next Action.
> - Ningún bloque de código de RITUAL.md: todo lo nuevo va en prosa. Si un bloque tuviera que cambiar, PARADA.
> - Ningún test existente se borra ni se relaja.
> - docs/runbooks/DECISIONES-DE-PROCESO.md: no se toca; D2 precisa dos letras de la regla sin contradecir su entrada del 2026-12-11.
> - docs/state/DEUDA.md: ninguna línea sale ni cambia en esta rama. Qué queda pagado de la que empieza por «De trabajo/textos-de-infraestructura queda sin resolver…» lo dices en «Para la orden de cierre», y lo que se hace con ella lo dice la orden.
> - Qué se hace si un cierre se corta: NO entra. El consultor lo diseñó dos veces y su auditor encontró las dos veces estados sin fila y filas que las medidas no distinguen; además su ensayo pide git init y git clone, que según el auditor la guardia niega (leído en su lista de subcomandos, sin ejecutar). Sigue como deuda, con su línea.
> - Los pendientes de G.1 y G.4 de la hoja, el cierre preaprobado y las skills nuevas: no entran.
> - La pregunta de A-56 de knowledge/spec/ambiguedades.yaml: no se abre ni se corrige.
>
> LECTURA
> - Vale docs/runbooks/LECTURA.md, entero, para ti, para el auditor-encargo y para el revisor. Este encargo no levanta nada de su lista.
> - De docs/plan/HOJA-DE-RUTA.md, solo el «Carril: guardias y deuda» (desde su encabezado hasta el del carril siguiente).
> - De docs/state/HISTORIA.md, solo encabezados y tramos por número de línea. De docs/validation/, solo TEXTOS-DE-INFRAESTRUCTURA.md («14. Para la orden de cierre» y «Revisión del consultor y orden de cierre»).
> - La rama no lee material del trader ni nada de data/.
>
> DECISIONES DEL CONSULTOR
>
> D1 · Lo que no casó en el cierre de trabajo/textos-de-infraestructura (lo dijo su mensaje final, que no está en el repo; lo comprobó el auditor del consultor):
>    a) cerrar-rama, tabla de Entradas: el tag ya no se propone desde git tag -l con --sort=-creatordate, sino desde «Last Stable Commit» de PROJECT_STATE.md, como dice RITUAL en su párrafo «Antes del tag» y como hace abrir-rama.
>    b) RITUAL dice, donde lee el log del make check del chore(cierre) y del commit de estado, que sin contrato.yaml sale un test saltado más, test_el_contrato_de_la_rama_actual_si_lo_hay_es_valido de tests/unit/test_contrato_rama.py, y que es lo esperado. El recuento exacto no se escribe.
>    c) El commit de estado se queda como está en el bloque de RITUAL, con su mensaje literal y sin la línea de coautoría que llevan los commits de la rama: se dice en prosa junto al bloque, para que nadie lo tome por un olvido.
>    d) cerrar-rama, donde habla de cómo llega la orden: si el /cerrar-rama de Aleks llega mal tecleado (con un punto, con un espacio de más) y la skill no se carga como comando, pero la línea es inequívocamente la orden de cerrar esa rama, la sesión sigue cerrar-rama/SKILL.md de la rama leyéndolo y lo dice en el registro; con cualquier duda de qué rama o de si es la orden, pregunta. Así se hizo en los cierres de F40m y F40n.
>
> D2 · «Una guardia no se rodea» (CLAUDE.md), dos precisiones que no cambian la regla:
>    a) La letra a) dice quién: rodear es que la sesión, o un subagente suyo, consiga que se ejecute lo negado por otra vía. Que Aleks lance con «!» un comando legítimo no es rodear: es la decisión humana de la letra d).
>    b) La letra e) nombra su excepción, que RITUAL ya tiene: las negativas posteriores al chore(cierre) van al mensaje final del cierre, porque el informe ya está cerrado.
>    Y en entregar-rama, el caso del Makefile dice lo que ya manda la letra d) para un guion cambiado en la rama: antes de que Aleks lance el make check, el consultor ve el diff del Makefile.
>
> D3 · Los tres formatos que el paso 1 de abrir-rama da por hechos los fija RITUAL, en prosa y donde describe cada pieza: el registro de cierre nombra su tag antes que ningún otro «stable/»; «Stable Main State» nombra el tag nuevo tras «tag» y el anterior tras «sobre»; y «Last Stable Commit» acaba en «· tag stable/<tag>». Los cierres de F40m y F40n los cumplen.
>
> D4 · LECTURA.md y los textos que chocan con ella:
>    a) Junto a knowledge/spec/ambiguedades.yaml, LECTURA.md remite a la deuda abierta de docs/state/DEUDA.md que nombra ese fichero (la de la pregunta de A-56), sin decir qué lleva dentro, y dice que una rama de ambigüedades o de activación de una sesión necesita que su encargo levante ese veto nombrándolo, como manda su regla de precedencia. La skill activar-sesion, docs/runbooks/AMBIGUEDADES.md y la sección «Ambiguedades» de CLAUDE.md ganan una línea que remite a eso.
>    b) Cuando el ADR del que sale una regla está en la lista de LECTURA.md, no se abre: se anota «sin contrastar: ADR vetado por LECTURA.md» y lo decide el consultor. Lo dicen auditor-encargo.md (su punto 2), fase-cero (su paso 5) y, con una remisión, el párrafo de CLAUDE.md que empieza por «Una prohibicion escrita aqui que no salga de un ADR…».
>    c) auditor-encargo.md (su punto 5): si no puede saberse sin leer «Marcador» si la rama es la siguiente de la hoja, se dice así.
>
> D5 · El run de fix/ del commit de la entrega, que el informe no puede llevar: entregar-rama dice que va en el mensaje final a Aleks, y RITUAL («La orden de cierre, como llega») dice que el PASO 1 lo comprueba y lo añade al informe. Es lo que hizo la orden de cierre de F40n.
>
> D6 · docs/runbooks/README.md: lista los dos runbooks que le faltan (ACTIVAR-A35-A44.md y LAMINAS.md, cada uno con una línea sacada de su propio encabezado) y su segunda línea deja de decir «Vacio hasta F33», que ya no es cierto: dice lo que la carpeta tiene hoy.
>
> D7 · El test de las citas de RITUAL (tests/unit/test_skills.py) recorre también docs/runbooks/ERRORES-RECURRENTES.md, docs/runbooks/LECTURA.md y docs/runbooks/DECISIONES-DE-PROCESO.md. Se ve en rojo, sin commitearlo, por la cita de ERRORES-RECURRENTES.md:30, que sigue con el encabezado viejo («…, si la rama toca la plataforma»); después se corrige esa celda: la cita pasa a «Antes del merge: la CI de Linux», y donde pide la CI de Linux «en verde» pasa a pedir la CI de fix/ ACEPTADA. Nada más del test cambia. Ojo: cualquier cita nueva que escribas con la forma que el test mira tiene que resolverse; «Antes del tag» es un párrafo de RITUAL, no un encabezado.
>
> FASE 0 (un commit, con su make check). No para, salvo: una afirmación FALSA de la 0.0 que cambie una decisión; que un cambio obligue a tocar una ruta protegida, un bloque de código de RITUAL, un hook o a relajar un test; que Claude Code no deje editar un fichero del contrato; o una exposición. Su sección de decisiones se titula «## Decisiones de la sesión (sin parada)», y ninguna cabecera del informe lleva la palabra de la parada en mayúsculas.
> 0.0 · Afirmaciones del consultor, medidas en su clon de main 6db8914f por él y por su auditor. Márcalas CIERTA, FALSA o MATIZ con evidencia:
>  1. cerrar-rama/SKILL.md:35 propone el tag «siguiendo el ultimo git tag -l "stable/*" --sort=-creatordate»; sus líneas 20-22 ya dicen qué pasa si /cerrar-rama llega dentro de un texto pegado.
>  2. RITUAL.md: «Antes del tag» es un párrafo en negrita (hacia 327), no un encabezado; «### El mensaje final del cierre» está en la 488 y ya manda al mensaje final las negativas posteriores al chore(cierre) (hacia 499-501); «skipped» solo aparece en el recuento de la línea 150 y la coautoría no se nombra.
>  3. El commit de estado 6db8914f no lleva línea de coautoría; fc7a2625 y df210502, sí.
>  4. tests/unit/test_contrato_rama.py:243-246 es el test que se salta sin contrato.yaml.
>  5. CLAUDE.md:336 es la viñeta «Una guardia no se rodea», con sus letras a) a f) en 340-357.
>  6. docs/runbooks/LECTURA.md:26 lista knowledge/cases/meses_reservados.yaml y knowledge/spec/ambiguedades.yaml, y sus líneas 31-32 dicen que no se dice ahí qué lleva dentro cada uno. Nombran ambiguedades.yaml la skill activar-sesion (línea 99), docs/runbooks/AMBIGUEDADES.md (en tres líneas) y la sección «Ambiguedades» de CLAUDE.md.
>  7. docs/state/DEUDA.md:108 es la deuda de la pregunta de A-56 y la 117, la última, empieza por «De trabajo/textos-de-infraestructura queda sin resolver».
>  8. PROJECT_STATE.md:13 y :16 cumplen los formatos de D3 para F40n, y el primer «stable/» de los registros de cierre de F40m y F40n (encabezados en HISTORIA:27721 y 27998) es su propio tag.
>  9. docs/runbooks/README.md: su línea 2 acaba en «Vacio hasta F33.»; lista 15 runbooks de 17 y le faltan ACTIVAR-A35-A44.md y LAMINAS.md.
>  10. docs/runbooks/ERRORES-RECURRENTES.md tiene dos citas de RITUAL con la forma que mira el test: la de la línea 30, que hoy no se resuelve, y la de la 32 («Si la CI sale roja»), que sí. LECTURA.md y DECISIONES-DE-PROCESO.md no tienen ninguna. Ningún test fija la celda de la línea 30.
>  11. tests/unit/test_skills.py: textos_que_citan_ritual (líneas 201-208) recorre las skills, los agentes, CONTRATO-DE-RAMA.md, el README de docs/state y CLAUDE.md, y nada más; hoy hay 18 citas y las 18 se resuelven.
>  12. .claude/agents/auditor-encargo.md:46-47 manda buscar el ADR del que sale cada regla; entregar-rama:126-127 ya lista en el mensaje final los runs de fix/.
>  13. tests/unit/test_revisor.py (hacia 164-168) fija en CLAUDE.md la frase «Antes de declarar una rama lista para revisión…» y tests/unit/test_sello_make_check.py:307, «--no-verify»: esta rama no toca ninguna de las dos.
> 0.1 · Con git grep sobre los ficheros del contrato, nombrados uno a uno, lista las menciones de: «creatordate»; «Co-Authored» o coautoría; «skipped» o «saltado»; «rodea»; «Marcador»; «ambiguedades.yaml»; y «Vacio hasta». Cada una, con fichero y línea, y al lado: se cambia (por qué decisión) o no se toca (por qué).
> 0.2 · Las deudas de docs/state/DEUDA.md que nombran lo que esta rama toca (paso 4 de fase-cero).
> 0.3 · El auditor-encargo. La skill lo pone antes del inventario: sigue el orden de la skill.
>
> F1 · Todo lo demás (D1 a D7), en un commit. Primero el test de D7, visto en rojo; después los textos. Tras él, una tabla en el informe, pasaje por pasaje, de lo que RITUAL, cerrar-rama, entregar-rama, abrir-rama, LECTURA.md, auditor-encargo, fase-cero y CLAUDE.md dicen del último tag, de una negativa de la guardia y de un ADR vetado: tienen que decir lo mismo.
>
> Cada commit, con el orden de siempre: estadiar → uv run botsito state check si cambió el recuento de tests → make check > make-check.log 2>&1 → leer el log → commit, cada cosa en su llamada. La fila de HOLDOUT del día va antes del primer make check de cada día. Las horas del informe, con date, en el momento. Ningún guion escribe en el repo: los cambios, con Edit o Write. Cada fichero, en la ortografía que ya lleva.
>
> ENTREGA (skill entregar-rama, la de esta rama una vez cambiada)
> - Push como fix/restos-de-textos y la CI de fix/ ACEPTADA del último commit. Si el clasificador niega el push, no lo rodees: termina el informe y el revisor, deja el comando exacto para Aleks y dilo en el mensaje final.
> - Revisor, con el informe terminado y el run de fix/ ya visto, con este alcance: que ningún test se relajó y que ningún hook, ni settings.json, ni ningún bloque de código de RITUAL cambió (los bloques, comparados con los de main); que de ERRORES-RECURRENTES.md solo cambió la celda de la línea 30; que las menciones del inventario 0.1 quedaron todas tratadas; que los textos de la tabla de F1 no se contradicen; y que ningún texto afirma de la guardia nada que no esté medido. Si arreglas algo tras su pasada, segunda pasada sobre ese diff.
> - Informe docs/validation/RESTOS-DE-TEXTOS.md: la base (y si el paso 1 nuevo de abrir-rama casó); la 0.0; el inventario; las deudas; el informe del auditor-encargo; lo hecho, con sus sha; el test (su rojo, con la salida); la tabla de coherencia; «El encargo, punto por punto»; «Negativas de la guardia»; desviaciones; «Lo que no pude medir»; «Para Aleks»; «Para la orden de cierre» (la deuda «De trabajo/textos-de-infraestructura queda sin resolver…», parte por parte: qué queda pagado y qué no; la entrada G.13 propuesta para el «Carril: guardias y deuda», con la forma de G.12; el tamaño de PROJECT_STATE.md y las viñetas de DEUDA.md); la CI; el informe del revisor, tal cual; y el Estado.
> - Frase final del informe y del mensaje: «Rama lista para revisión, NO cerrada.» Esta rama no cierra ni crea el tag: espera la orden de cierre de Aleks.

## Orden de cierre (2026-12-11)

Recibida de Aleks el 2026-12-11 a las 20:39:13 (hora de Lima, con `date`). Tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/restos-de-textos, tras la revisión del consultor (la fecha y la hora de recepción las pones tú con date), pasada por su auditor independiente. Tag: stable/F40o-restos-de-textos. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 0124193b en fix/restos-de-textos contra main 6db8914f, en el clon del consultor. La rama toca solo rutas de su contrato: las skills cerrar-rama, entregar-rama, fase-cero y activar-sesion, el agente auditor-encargo, CLAUDE.md, RITUAL.md, LECTURA.md, AMBIGUEDADES.md, el README de docs/runbooks, una celda de la primera tabla de ERRORES-RECURRENTES.md, tests/unit/test_skills.py, el encargo, el informe, la fila del día, el Archivo 109, PROJECT_STATE.md y contrato.yaml. Ningún hook, ni settings.json, ni el Makefile, ni .github/, ni src/, scripts/, knowledge/, mql5/, docs/plan/, DEUDA.md ni ningún ADR. Leídos los textos nuevos enteros en el diff: dicen lo que pedían D1 a D7. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/restos-de-textos, y de ella lees docs/runbooks/RITUAL.md, docs/runbooks/LECTURA.md y la skill cerrar-rama: la rama cambió las tres cosas.
> - git status --short vacío; HEAD empieza por 0124193b; git rev-parse main origin/main da 6db8914f las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40o-restos-de-textos no existe ni en local ni en origin.
> - La fila de HOLDOUT del día: si la rama ya tiene la del día en que hagas el PASO 1, G2 no pide otra, y la única fila nueva es la de la declaración de la decisión 6 (PASO 1.4); si no la tiene, el PASO 1 escribe la fila del día y la declaración va en esa misma fila. Y si el chore(cierre) cae en un día distinto del PASO 1, la suya va antes, en su commit propio, como manda RITUAL.
> - Vale docs/runbooks/LECTURA.md de la rama para todo el cierre, y la LECTURA del encargo. De docs/plan/HOJA-DE-RUTA.md, solo el «Carril: guardias y deuda».
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas. Usa solo las cabeceras que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-restos-de-textos.md, bajo «## Orden de cierre (<fecha del día>)», y TAL CUAL en docs/validation/RESTOS-DE-TEXTOS.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (<fecha del día>)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Hazlo con Edit: ningún guion que escriba en el repo.
> 2. Comprueba con gh el run 48908042908: que es sobre 0124193b y que es la CI de fix/ ACEPTADA como la define el RITUAL de la rama (un solo FAILED, tests/unit/test_cli.py::test_state_check_ok_on_real_repo, contado en el log de fallos). Si falla otro, te detienes. En el informe, «## La CI» gana una viñeta con ese run y lo que mediste, marcada «(añadida en el PASO 1 de la orden de cierre)». Es D5 de esta misma rama, usado por primera vez.
> 3. En el informe, «## Estado» conserva lo que dice y gana dos frases: «Revisada por el consultor; orden de cierre recibida el <fecha del día>. Los hallazgos del revisor son quince (6, 5 y 4), no catorce (C9 de la orden).»
> 4. docs/validation/HOLDOUT-EXPOSICIONES.md: la declaración de la decisión 6. Si la rama ya tiene fila de hoy, en una fila nueva de la rama para hoy con solo esa declaración (no edites una fila commiteada); si no, en la fila del día que escribe este PASO 1. La fila lleva la fecha del día en que la escribes y dice que la lectura del consultor fue el 2026-12-11; si es otro día, dice además que se declara tarde.
> 5. git add de los ficheros tocados → make check > make-check.log 2>&1 → lee el log → commit: docs(restos-de-textos): la revisión del consultor y la orden de cierre.
> 6. No hay otro push a fix/: este PASO 1 no toca nada que se ejecute.
> 7. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor en el encargo; lo vieron la 0.0 (afirmación 6, con matiz) y el auditor-encargo (afirmación 6 y herencia 3). D4a daba por completa la lista de textos que nombran knowledge/spec/ambiguedades.yaml (tres) y hay más, en cinco ficheros fuera del contrato (la sesión y su auditor los cuentan como seis textos; son cinco ficheros y nueve menciones, una de ellas, la de ACTIVAR-A35-A44.md:46, sin listar). El consultor contó los que conocía y no los buscó con grep. La sesión no amplió el contrato y los dejó nombrados (su decisión 1). Lección para el consultor: cuando un encargo dice «los textos que nombran X son estos», la lista sale de un grep hecho ese día, con su comando en la 0.0.
> C2 · menor · error del consultor en el encargo; lo vio el auditor-encargo (33). D4b, escrito al pie de la letra, contradecía a LECTURA.md, «Quién manda» («se pregunta antes de abrirlo»). La sesión cambió también esa frase de LECTURA.md (desviación 2).
> C3 · menor · error del consultor en el encargo; lo vio el auditor-encargo (30). D1c explicaba la coautoría solo del commit de estado, y los bloques de RITUAL de la fila del día y del chore(cierre) tienen la misma diferencia con lo que de verdad se commitea. Entra en la deuda (decisión 4).
> C4 · menor, dos veces · imprecisiones del encargo que vio el auditor-encargo: el aviso de D7 sobre «Antes del tag» se podía leer como que esa cita saldría en rojo, y no (27); y «ninguna línea de DEUDA.md cambia en esta rama» quería decir antes de la orden (32).
> C5 · menor · error del consultor en el encargo; lo vio el auditor-encargo (herencias 1 y 2). El encargo no decía que dos partes de la deuda que venía a pagar quedaban fuera: la cita corta que el test da por buena y la remisión vieja de DECISIONES-DE-PROCESO.md:28, que es ruta protegida. La sesión las declaró sin pagar.
> C6 · menor · del consultor, fuera de la rama; lo vio el auditor-encargo (herencia 5). «Qué se hace si un cierre se corta» salió por segunda vez de un encargo tras la auditoría del consultor, y su línea de deuda seguía nombrando como dueña a esta rama. Decisión 4.
> C7 · menor · error del consultor al revisar (decisión 6).
> C8 · de la sesión, declaradas por ella o vistas por su revisor (no cuentan como hallazgos del consultor): cinco negativas de la guardia por descuido (desviación 4); recuentos con git grep sobre HISTORIA entera (desviación 3); los quince hallazgos de las tres pasadas del revisor (6, 5 y 4), todos arreglados; cuatro negativas del revisor, una de ellas un grep sobre el repo entero contra LECTURA.md que la guardia negó sin imprimir nada; y una negativa del auditor-encargo.
> C9 · menor · hallazgo del consultor (de su auditor) que el revisor no vio. «## Estado» del informe da los recuentos de las tres pasadas (6, 5 y 4) y los suma como «catorce»; son quince. Lo corrige el PASO 1.3. Lección para el revisor: un total escrito al lado de sus sumandos se suma.
> Recuento de la 0.0 para la serie: 13 afirmaciones; 12 CIERTAS y una con MATIZ (la 6); ninguna FALSA. Fuera de la 0.0 llegaron a la sesión seis errores del consultor (C2, C3, los dos de C4, C5 y C6); C1 es la afirmación 6 de la 0.0.
>
> DECISIONES DEL CONSULTOR
> 1. Desviaciones 1, 2, 5 y 6, aprobadas: el comentario del test; la frase de LECTURA.md, «Quién manda»; el paso 9 de entregar-rama; y la línea 2 del README de runbooks como está.
> 2. Desviaciones 3, 4 y 7: bastan como están declaradas. La 3 no es una exposición: fueron recuentos, sin imprimir texto. La 7, aprobada: no hace falta cuarta pasada.
> 3. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre). Hoja de ruta, un cambio y nada más: entra la entrada G.13 tal cual la propones en «Para la orden de cierre», 3, al final del «Carril: guardias y deuda», detrás de G.12 y antes del encabezado del carril siguiente.
> 4. Deuda, en el chore(cierre):
>    a) La línea que empieza por «De trabajo/textos-de-infraestructura queda sin resolver…» se REESCRIBE en su sitio, por esta orden (la excepción declarada de docs/state/README.md). Su texto de antes va literal a HISTORIA, con el motivo (esta rama pagó casi todo) y esta decisión, bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/restos-de-textos (<fecha del día>)», con la fecha del día del chore(cierre), la forma del bloque de trabajo/textos-de-infraestructura y, como él, al final de HISTORIA y delante del registro del cierre. La línea nueva es exactamente esta:
> - De trabajo/textos-de-infraestructura y trabajo/restos-de-textos queda sin resolver: la remisión vieja a «PROJECT_STATE.md, Technical Debt» de docs/runbooks/DECISIONES-DE-PROCESO.md:28 (también de la deuda de las remisiones viejas); que el test de las citas de RITUAL de tests/unit/test_skills.py da por buena una cita corta (cualquier prefijo de un encabezado); que cinco ficheros que D4a de trabajo/restos-de-textos no tocó nombran knowledge/spec/ambiguedades.yaml sin remitir al veto de docs/runbooks/LECTURA.md (RESTOS-DE-TEXTOS.md, «Para la orden de cierre», 1); y que los bloques de docs/runbooks/RITUAL.md de la fila de HOLDOUT del día y del chore(cierre) van sin la línea de coautoría, que el chore(cierre) de F40n sí llevó, y solo el del commit de estado dice que es a propósito (RESTOS-DE-TEXTOS.md, «Para Aleks», 1). Dueño: la próxima rama de textos de infraestructura.
>    b) La línea «Qué se hace si un cierre se corta…» NO cambia. Su dueño, «la próxima rama de textos de infraestructura», se lee desde hoy: es la siguiente a esta. Que salió también del encargo de esta rama queda dicho en C6 y en el registro del cierre, no en la línea.
>    DEUDA.md queda en 94 viñetas. Ninguna otra línea sale ni cambia.
> 5. «Para Aleks», 2 (todo ERRORES-RECURRENTES.md queda bajo el test de las citas): vale desde este mismo cierre. La fila de esta rama no cita RITUAL con la forma «RITUAL.md, «…»», salvo que la cita se resuelva; si make check sale en rojo por esa fila, se cambia la fila, no el test.
> 6. Una declaración del consultor, que entra en la fila de HOLDOUT del PASO 1 y en el registro, sin copiar nada más que esto: al revisar esta rama en su clon, el 2026-12-11, el consultor lanzó un git diff sin -U0 que incluía docs/validation/HOLDOUT-EXPOSICIONES.md e imprimió líneas de contexto de ese fichero (filas de ramas del proyecto del 2026-12-10). Va contra docs/runbooks/LECTURA.md. Lo que vio no lleva fechas de días de meses reservados ni cifras del trader. Exposición: no. Las filas de la rama se quedan con «No».
> 7. Lo que «Para la orden de cierre» dice del test de la cita corta y de los textos que nombran ambiguedades.yaml no cambia nada en este cierre: lo recoge la deuda de la decisión 4a.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el bloque REESCRITA de la decisión 4a y, detrás, el registro del cierre con la forma del de trabajo/textos-de-infraestructura, que nombra stable/F40o-restos-de-textos antes que cualquier otro «stable/» (lo pide ya el RITUAL de la rama, D3): la orden, el tag con stable/F40o-restos-de-textos^{commit}, lo hecho con sus sha, los dos runs de la CI de fix/ (48900172601 sobre 95413330, la CI de fix/ ACEPTADA según el informe, y 48908042908 sobre 0124193b, con lo que midió el PASO 1.2), las tres pasadas del revisor, las siete desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C9 y las decisiones 1 a 7;
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena»: con el modelo del revisor leído de su fichero; las tres pasadas con sus recuentos, leídos del informe; lo que vio el auditor-encargo y era del consultor (C1 a C6); C7, del consultor al revisar; C9, del consultor y no visto por el revisor; C8 no cuenta. En total, del consultor: 0 bloquea, 1 importa (C1) y 8 menor (C2, C3, los dos de C4, C5, C6, C7 y C9). Las lecciones de C1 y de C9; y el recuento de la 0.0. Con la decisión 5 a la vista;
> - docs/plan/HOJA-DE-RUTA.md: la entrada G.13 de la decisión 3;
> - docs/state/DEUDA.md: la decisión 4a.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. El consultor simuló en su clon la línea de la decisión 4a y la entrada G.13 contra test_deuda.py, test_project_state_rutas.py, test_hoja_de_ruta.py, test_skills.py y tests/contract/test_documentos_vivos.py, y pasan; test_historia.py no pudo medirlo (clon superficial). Si alguno falla por lo que mandan las decisiones 3 y 4, te detienes con el mensaje del test: no reescribas nada por tu cuenta.
> git log --oneline main..trabajo/restos-de-textos tiene que dar 7 commits (los 5 de la entrega, el PASO 1 y el chore(cierre)); 8 si hizo falta un commit con la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/restos-de-textos: los restos de los textos de trabajo (tag desde Last Stable Commit, formatos del cierre, quién rodea, LECTURA y los ADR vetados, el run de la entrega, las citas de RITUAL)
> Tag anotado stable/F40o-restos-de-textos con este mensaje:
> F40o · los restos de los textos de trabajo
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md, con las formas que fija el RITUAL de la rama (D3): Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre `stable/F40n-textos-de-infraestructura` (87538a7e)» y el informe; Last Stable Commit, que empieza por el sha del merge y acaba en «· tag stable/F40o-restos-de-textos». Ni la Next Action, ni Tests Currently Passing, ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/restos-de-textos, cerrada en main (stable/F40o-restos-de-textos).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/restos-de-textos en origin.
>
> MENSAJE FINAL
> El que manda RITUAL.md de la rama, «El mensaje final del cierre», entero (las viñetas de DEUDA.md tienen que ser 94), y tres cosas más que pide esta orden: el sha del merge; el tamaño de PROJECT_STATE.md y el recuento de funciones de test; y lo que no casó de RITUAL, cerrar-rama o entregar-rama al usar por primera vez lo que esta rama escribió (el test saltado sin contrato, los formatos de la cabecera, el run de la entrega en el PASO 1), aunque sea menor.
