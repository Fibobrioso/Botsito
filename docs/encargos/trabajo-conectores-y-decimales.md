# Encargo · trabajo/conectores-y-decimales

Dado por Aleks (consultor) el 2026-12-24, recibido a las 17:26 de Lima (`date`). Copiado tal cual.

> Modelo: Opus · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor, pasado por su auditor independiente (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/conectores-y-decimales. Tag previsto al cerrar: stable/F40u-conectores-y-decimales (no se crea en esta rama). Nunca cierres.
>
> OBJETIVO: dejar cerradas tres puertas antes de que llegue el libro de julio de 2024 en NAS100: que una sesión lo abra por Drive o Gmail, que nuestro comando lo rechace solo por cómo el fichero guarda los decimales, y las formas de comando que la guardia no sigue.
>
> QUÉ NO CAMBIA: src/, knowledge/, config/, docs/plan/PREMISA-NASDAQ.yaml, docs/plan/PREMISA-NASDAQ-FRASES.md, MESES_LEGIBLES_NAS100 (sigue vacía) y toda salida de los comandos con números sin ruido, byte a byte. Las frases que ha contestado Aleks y la enmienda del yaml van en la rama siguiente, no en esta: si algo de aquí las toca, para y dilo. Si llega algo del trader, no lo abras, no lo listes y dilo.
>
> BASE (si no cuadra, para y dilo): main y origin/main en 70b68285, tag stable/F40t-huso-libro-nas100 en el merge 71382454, árbol limpio, ninguna otra rama. DEUDA.md, 120 deudas.
>
> LECTURA: docs/runbooks/LECTURA.md, para ti y para cada agente. Ningún veto levantado. tests/unit/test_guardia_claude.py se ejecuta, pero no se abre: si una de sus funciones se pone en rojo, basta su nombre y el mensaje de pytest; si con eso no se entiende, PARADA de esa pieza.
>
> HAY DOS SESIONES SIN RAMA CORRIENDO AL LADO (el vídeo y los costes). Comparten el ordenador y también .claude/. Por eso:
> - Antes de cada make check o de una tanda larga de pytest se coge el turno: mkdir de C:\Users\USER\Desktop\diagnosticos\TURNO-EJECUCION. Si ya existe, lo tiene otra: se espera, no se borra. Al acabar se suelta con rmdir. Si lleva más de dos horas cogido, díselo a Aleks.
> - .claude/hooks/guardia.py lo usan también ellas, y un fallo a medias las bloquea. Todo cambio suyo se escribe y se prueba en un git worktree de un directorio temporal, y llega a esta carpeta de una vez, con sus tests ya en verde.
>
> CÓMO SE GUARDA. Una fase no es un commit (decisión de Aleks del 2026-12-24). Entre la fase 0 y la entrega solo hay commit: (1) antes de mirar material, y un criterio antes que su programa; (2) antes de una PARADA; (3) por cada respuesta del trader que se activa; (4) por un cambio que debe dar lo mismo, antes del que cambia algo; (5) antes de instalar o lanzar fuera del repositorio algo de la rama. En esta rama: el (1), con la tabla de D2, y el (4) si D2 obliga a mover código. Los demás no tocan. La apertura, la fase 0 y la entrega llevan los suyos, como siempre.
>
> CONTRATO: riesgo alto (toca la barrera del material), tramo «Carril: guardias y deuda». rutas_permitidas: .claude/settings.json, .claude/hooks/guardia.py, scripts/medir_premisa_nasdaq.py, tests/unit/test_conectores.py, tests/unit/test_decimales_nas100.py y tests/unit/test_guardia_formas.py (nuevos), tests/unit/test_guardia_ci.py, tests/unit/oraculo_premisa_nasdaq.py, CLAUDE.md, docs/runbooks/ERRORES-RECURRENTES.md, docs/validation/HUSO-LIBRO-NAS100.md y docs/validation/GUARDIA-BLOQUEA.md (solo un recuadro cada uno), docs/validation/HOLDOUT-EXPOSICIONES.md (las filas de la rama), docs/state/DEUDA.md, docs/state/HISTORIA.md, PROJECT_STATE.md, scripts/README.md, el encargo, la tabla cerrada de D2 (docs/validation/CONECTORES-Y-DECIMALES-CASOS.md) y el informe (docs/validation/CONECTORES-Y-DECIMALES.md). El tramo lleva «: », así que va entre comillas en el yaml.
>
> ================ PRIMER COMMIT: LO QUE HAY QUE DECLARAR HOY ================
>
> En HOLDOUT-EXPOSICIONES.md, la fila del día de esta rama, mirada solo con git diff -U0. Que diga además, sin copiar lo visto: el 2026-12-24, antes de leer LECTURA.md, el consultor lanzó un grep sobre knowledge/spec y docs/adr en su clon, y salieron impresas líneas de knowledge/spec/ambiguedades.yaml, vetado por LECTURA.md; eran del EURUSD y ninguna de julio de 2024; de los ADR vetados no salió nada; no se usó nada. Y su fila en ERRORES-RECURRENTES.md, con la lección: LECTURA.md se lee antes del primer grep, también en un clon.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. .claude/settings.json no nombra ningún conector de claude.ai, y su hook PreToolUse no mira herramientas mcp__ (DEUDA.md:142).
> 2. La documentación de Claude Code dice que "disableClaudeAiConnectors": true, en cualquier fichero de ajustes, apaga los conectores de claude.ai, y que un false de otro sitio no lo levanta (code.claude.com/docs/en/settings-reference y /mcp); y que "mcp__*" en permissions.deny casa con todas las herramientas MCP de todos los servidores y las quita del contexto (/permissions). Léelo en la web y mira desde qué versión; mide la tuya con claude --version.
> 3. DENEGADAS, en tests/unit/test_guardia_ci.py, pide cuatro nombres exactos de mcp__claude-in-chrome__. Con "mcp__*" sobran para bloquear, pero el test los exige: se quedan.
> 4. Ninguna skill, agente, runbook ni guion del repo necesita una herramienta mcp__. Mídelo con grep -l sobre ficheros nombrados.
> 5. En scripts/medir_premisa_nasdaq.py, _fila para con libro/unidad si la entrada menos el stop no es un número entero de unidad_minima, y _apuesta_de compara la entrada y el stop de la celda tal cual. Así, 18999.99 y 18999.990000000002 son dos apuestas distintas.
> 6. scripts/velas_nas100.py compara los precios con márgenes mucho mayores que ese ruido. scripts/huso_nas100.py, no del todo: limpiar quita las filas repetidas por igualdad exacta, así que dos iguales con distinto ruido cuentan como dos en el mínimo de filas de ADR-0104. Ninguno de los dos recibe unidad_minima.
> 7. HUSO-LIBRO-NAS100.md, «Respuesta del consultor a la entrega», 1.5, manda escribir aquí la regla de los decimales, y su §9 lleva una marca PROVISIONAL sobre lo mismo.
> 8. Las formas de los huecos 9 y 10 de GUARDIA-BLOQUEA.md §8 (DEUDA.md:133 y :134): medidas por el auditor en Linux con la guardia de main, pasan cp -t, { cat; } < f, $(<f), cd -, el cd que falla, ${S:-ruta}, S+=, grep -d recurse, el acento grave de PowerShell y git -C . grep --no-index; y ya se niegan, en las variantes que probó, git diff --no-index, find -L, $(git rev-parse --show-toplevel)/ruta y los métodos de PowerShell. Mídelas una a una en Windows, con pytest y rutas inventadas.
> 9. La guardia decide qué sesiones están en cuarentena por drive_id: null en knowledge/corpus/fuentes.yaml, menos v6, que solo tiene tramos bloqueados.
> Una FALSA que cambie una decisión es PARADA. Una que no la cambie se corrige a favor del repo y se sigue.
>
> ================ DECISIONES ================
>
> D1. LOS CONECTORES, CERRADOS (Aleks, 2026-12-24: «Acepto A»). En .claude/settings.json, "disableClaudeAiConnectors": true y "mcp__*" en permissions.deny. Y también en deny, "ListMcpResourcesTool" y "ReadMcpResourceTool", cuyo nombre no empieza por mcp__. Hacen falta todos, porque tapan cosas distintas: el ajuste no carga los conectores; el patrón cierra también cualquier otro servidor; y las otras dos leen recursos de un servidor. Solo afecta a las sesiones de esta carpeta: no se toca nada de ~/.claude ni de la cuenta de Aleks. tests/unit/test_conectores.py exige los cuatro y se pone rojo si falta uno, si el primero no es true o si el patrón está mal escrito.
>    La prueba en vivo la hace Aleks, porque los ajustes se ven de verdad en una sesión nueva. Escríbele los pasos exactos: abrir otra terminal en esta carpeta, arrancar claude, escribir /mcp y mandar una captura; y después pedirle a esa sesión que diga, sin usar ninguna, qué herramientas mcp__ tiene. Tiene que salir que ninguna. /mcp prueba el ajuste; la lista de herramientas, el deny. Aleks trabaja en la terminal; pregúntale en los pasos si alguna vez abre esta carpeta desde la app de escritorio, porque allí disableClaudeAiConnectors puede no valer: si es así, repite allí la pregunta de las herramientas. Si sale alguna, PARADA. Mientras no haga la prueba, el informe dice «sin comprobar en vivo».
>    En CLAUDE.md, una frase en «Las guardias de Claude Code»: los conectores están cerrados en esta carpeta, no se abren para un encargo, y lo que haga falta de una cuenta de Aleks lo baja él.
>
> D2. UN NÚMERO CON RUIDO EN LOS DECIMALES. La regla: el precio de una celda (entrada, stop inicial y salida) se lee como el múltiplo de unidad_minima más cercano, si está a una millonésima de unidad_minima o menos. Si está más lejos, se lee tal cual, y para donde hoy pare. El resultado en USD no se toca.
>    Por qué ese margen: un ordenador que guarda 18999,99 se equivoca en unas 0,000000000002, y la millonésima de 0,01 es 0,00000001: deja sitio a unas cuantas sumas y no llega, ni de lejos, a la cifra siguiente de un precio de verdad.
>    - Una sola función, usada en todo sitio de ese guion que lea uno de esos tres precios, también para decidir si dos filas son la misma apuesta. El ruido se quita antes de mirar si la salida es 0 y antes de mirar si el precio es positivo. Nadie la copia. La unidad es la declarada del mes, no un 0,01 escrito.
>    - El margen va como constante con nombre y escrito como texto, Fraction("0.000001"): test_medir_premisa_nasdaq.py no admite en el guion un número con decimales ni un entero nuevo. Si el test de cifras sueltas pide otro sitio, se dice.
>    - Si algún precio se leyó con ruido, el comando lo dice en una línea, con el mes y cuántas celdas; nunca los precios. Sale solo en la lectura completa (_informe). Nunca en el freno, ni antes de leer, ni en insuficiente, ni en un error, porque lo que se imprime ahí está cerrado por el yaml y por test_medir_premisa_nasdaq_matriz.py. Si no hay ninguno, no sale la línea.
>    - ANTES del programa, un agente que no ha escrito la regla se inventa la tabla de casos, con lo que tiene que dar cada uno, y se cierra con su sha256: ruido por arriba y por abajo, en la entrada, en el stop, en la salida y en varias; justo en el límite y un paso más allá; dos filas iguales, una con ruido y otra sin; una sin llenar con ruido; un precio con tres decimales de verdad; notación con exponente; un precio negativo o 0 con ruido; una unidad_minima distinta de 0,01; y una D que solo sale entera al quitar el ruido. Si la tabla enseña un caso que la regla no contesta, PARADA, salvo que la salida sea la estricta: leerlo tal cual.
>    - El oráculo de los tests se ajusta aparte, por quien no toque el guion.
>    - La prueba de que nada cambia: los libros inventados de los tests, sin ruido, dan la misma salida byte a byte con el guion de main y con el nuevo. main va en un git worktree --detach de un directorio temporal, contra esta carpeta tal como esté.
>    - huso_nas100.py y velas_nas100.py no se tocan: ninguno conoce unidad_minima. El informe y una línea de DEUDA dicen que dos filas repetidas con distinto ruido cuentan dos veces en el huso; dueño, la rama de entrada de julio, que lo mira si el huso sale con las filas justas.
>    - Un recuadro en HUSO-LIBRO-NAS100.md, junto a la marca PROVISIONAL de su §9: la regla ya está escrita y dónde. El cuerpo no se toca.
>    - La regla la usarán también el programa del vídeo y los dos guiones del libro, que aún no están en main: dilo en el informe, para sus ramas.
>
> D3. LAS FORMAS QUE LA GUARDIA NO SIGUE (huecos 9 y 10). No se enseña a la guardia a seguirlas: se niegan enteras, y el mensaje dice qué forma usar en su lugar. Bash: cp -t, un < detrás de un bloque o dentro de $(<f), cd -, un cd cuyo fallo no corta lo que sigue, ${VAR:-ruta} y las demás expansiones con valor por defecto, VAR+=, git diff --no-index, grep -d recurse, find -L y $(git rev-parse …) pegado a una ruta. PowerShell: el acento grave dentro de una ruta, una cadena montada con un método, y git -C con grep --no-index.
>    - Antes de escribir nada: qué comandos de las skills, los runbooks, el Makefile y los hooks usan alguna. Una que se use de forma legítima se niega solo cuando la ruta no se puede resolver o cae en material protegido.
>    - tests/unit/test_guardia_formas.py: cada forma, sobre una ruta protegida inventada, pasa con la guardia de main (rojo) y se niega con la nueva; y al lado, la forma correcta, que sigue pasando. La que ya se niegue en main se apunta con su comando y no se toca.
>    - Sigue pasando $(git rev-parse HEAD) dentro de una URL, que la usa RITUAL.md. Y un cd seguido de otra orden se niega solo si la carpeta no existe o no se puede resolver.
>    - LÍMITE: si una forma pide rehacer el analizador y no solo negarla, esa se queda fuera, con su línea de DEUDA, y se sigue. Esta pieza no puede retrasar D1 ni D2: si a las tres horas de empezarla no está en verde, se saca entera de la rama y se dice.
>    - Un ataque: dos agentes que no escribieron el código, dos rondas como mucho y con rutas inventadas. Uno busca formas parecidas que se escapen; el otro, comandos legítimos que ahora se nieguen.
>
> D4. LOS 12 VÍDEOS QUE ALEKS VA A COPIAR A SU DRIVE (v6 a v10 y v15 a v21). Los sube él, fuera de esta rama y después de la prueba en vivo de D1. drive_id de fuentes.yaml NO se rellena por eso: es lo que mantiene en cuarentena a once de los doce (afirmación 9). Se dice en la línea de las copias que ya está en DEUDA.md (la 77) y en A.4 de la hoja de ruta si la orden de cierre lo pide, que además pide los SHA256SUMS.
>
> D5. DEUDA.md. Se paga la 142 cuando la prueba en vivo salga bien, y no antes; la 133 y la 134, en lo que D3 cubra. Lo que quede, con su dueño. Con las condiciones de docs/state/README.md.
>
> ================ RECORRIDO ================
>
> 1. BASE, abrir-rama con este encargo copiado entero, y la declaración de hoy.
> 2. auditor-encargo y 0.0, al informe. Sin PARADA, sigues sin esperar respuesta.
> 3. D1, y le das a Aleks los pasos de la prueba en vivo en cuanto esté puesto. Mientras contesta, sigues.
> 4. D2: la tabla cerrada, su commit y después el programa.
> 5. D3, en el worktree.
> 6. D4 y D5. El informe, terminado: docs/validation/CONECTORES-Y-DECIMALES.md, con la 0.0, la prueba en vivo contada en palabras, la tabla de casos con lo que dio cada uno, las formas de D3 una a una, el ataque, las negativas con su hora, los make check que hubo y por qué cada uno, y «Lo que necesito que decidas», con tu propuesta. En «Para la orden de cierre», el texto propuesto de la Next Action, F, y del Estado de R4.11: hecha la primera de dos ramas cortas; ahora, la enmienda única del yaml con las respuestas de Aleks y sus frases; después, la entrada de julio.
> 7. Todo estadiado con git add, y el revisor, antes del commit, sobre git diff --cached main, fichero a fichero y sin HOLDOUT-EXPOSICIONES.md. Si el diff le sale vacío, no ha revisado nada. Alcances: que D1 no deje fuera ningún servidor; que la regla de D2 no pueda acercar un precio de verdad a otro; que ninguna salida sin ruido cambie; que los tests puedan fallar; y que D3 no niegue nada que use el ritual. Si trae un «bloquea» o un «importa» y el arreglo toca algo más que el relato, vuelve a pasar. Su informe se pega. Todo arreglo que nadie volvió a ver se lista en el informe y en el mensaje final.
> 8. Después, make check con el turno cogido, y el commit de la entrega.
> 9. CI de Linux de ese commit por fix/conectores-y-decimales (RITUAL.md). Vale solo con el fallo conocido test_state_check_ok_on_real_repo. El número del run va en el mensaje final.
> Este orden, del 6 al 9, manda sobre el de la skill entregar-rama, y se declara como desviación pedida por el consultor.
>
> Si hay una PARADA, deja hecho y commiteado todo lo que no dependa de ella. Acaba con «Rama lista para revisión, NO cerrada» y, en cinco líneas, qué cambia para Aleks.

## Añadido del consultor

Dado por Aleks (consultor) el 2026-12-24, recibido hacia las 18:02 de Lima, con el `make check` de la apertura en
marcha. Copiado tal cual.

> Añadido del consultor, 24-dic-2026. No cambia nada más del encargo.
>
> Cuando acabe el make check en marcha, y no antes, declara hoy en HOLDOUT-EXPOSICIONES.md, mirada solo con git diff -U0, otra exposición: el 2026-12-24, en el diagnóstico sin rama DIA-2026-12-24-COSTES, una búsqueda de la sesión enseñó una línea de una sección de docs/plan/HOJA-DE-RUTA.md que veta LECTURA.md. No digas qué línea ni la copies. No se usó nada. Nombra esta rama en la fila.
>
> Y en ERRORES-RECURRENTES.md, la lección: una búsqueda sobre HOJA-DE-RUTA.md se limita a tramos por número de línea, porque dos de sus secciones están vetadas.
>
> Va en el commit de la declaración, si aún no está hecho; si lo está, en uno propio de hoy, con su make check y el turno cogido.

## La prueba en vivo y las decisiones del consultor

Dado por Aleks el 2026-12-24, recibido hacia las 19:19 de Lima. Copiado tal cual.

> PRUEBA EN VIVO DE LOS CONECTORES, hecha por Aleks el 2026-12-24 a las 19:18 en una sesión nueva de esta carpeta. El consultor vio las capturas. Apúntala en el informe en palabras, sin las capturas:
>
> 1. /mcp enseña 27 servidores: github (de usuario), 25 de complementos (plugin:) y claude-in-chrome. No sale ningún conector de claude.ai, así que disableClaudeAiConnectors funciona.
> 2. Dos salen conectados: claude-in-chrome (20 herramientas) y plugin:claude-platform:docs (4). La sesión contesta que no tiene ninguna herramienta mcp__, ni cargada ni bajo demanda, y tampoco ListMcpResourcesTool, ReadMcpResourceTool ni ReadMcpResourceDirTool. Con esos dos, el deny de mcp__* funciona. No es PARADA.
> 3. Lo que la prueba no demuestra: github no conectó (HTTP 401), así que su ausencia no prueba nada. Dilo así en el informe; no se renueva esa credencial para probarlo.
> 4. La sesión ve también McpTaskCheck bajo demanda, que consulta el estado de tareas MCP en segundo plano. Apúntalo, sin cerrarlo en esta rama.
> 5. La app de escritorio sigue sin comprobar: Aleks todavía no ha dicho si abre ahí esta carpeta. El informe lo dice así hasta que conteste.
>
> Decisiones del consultor: ReadMcpResourceDirTool se queda prohibida. Que mcp__* cierre también la memoria y Chrome en esta carpeta se queda como está. Ninguna de las dos va a «Lo que necesito que decidas».
>
> Sigue con la rama.

## Segundo y tercer añadido del consultor

Dados por Aleks el 2026-12-24, recibidos hacia las 20:29 de Lima. Copiados tal cual.

> DOS AÑADIDOS DEL CONSULTOR, 2026-12-24.
>
> 1. EXPOSICIÓN DE HOY, de otra sesión. En el diagnóstico sin rama del programa del vídeo (DIA-2026-12-24-REMATE-V), un mensaje de error le enseñó a un agente tres líneas de src/botsito/corpus/libro.py, que está en la lista de docs/runbooks/LECTURA.md. Nadie lo abrió a propósito. No se sabe qué decían y no se averigua. Añade la fila en HOLDOUT-EXPOSICIONES.md con fecha de hoy y esta rama, mirándola solo con git diff -U0, y dilo en el informe. El mensaje de error como vía va también a ERRORES-RECURRENTES.md.
>
> 2. LA APP DE ESCRITORIO: Aleks contesta que siempre abre esta carpeta desde la terminal. La prueba en vivo de los conectores queda completa, salvo github. En el informe, la app va como «no se usa», no como probada.
>
> Sigue con la rama.

## Orden de cierre del consultor

Pegada por Aleks el 2026-12-24, recibida hacia las 22:10 de Lima, con la rama entregada en 17bd76aa. Copiada tal
cual.

> ORDEN DE CIERRE de trabajo/conectores-y-decimales (2026-12-24), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40u-conectores-y-decimales. Mensaje del merge: «merge trabajo/conectores-y-decimales: los conectores cerrados en esta carpeta, el precio con ruido en los decimales se lee en su unidad, y la guardia para las formas que no seguia».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. De docs/plan/HOJA-DE-RUTA.md se leen y se editan solo, por número de línea, estas entradas: R4.11 (476 a 482), A.4 (803 a 809), A.5 (813 a 822) y G.1 (824 a 841). Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA. Al lado corren diagnósticos sin rama en esta misma carpeta: no commitean; si ves en el árbol algo que no es tuyo, PARADA. Los make check, con el turno (TURNO-EJECUCION) cogido.
>
> NO CAMBIA NADA QUE SE EJECUTE: ni la guardia, ni los ajustes, ni guiones, ni src/, ni tests. docs/plan/PREMISA-NASDAQ.yaml sigue con sha256 f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el run 51710743920 es de 17bd76aa y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si trae otro fallo que test_state_check_ok_on_real_repo, PARADA.
>
> 1.2 LAS DOS DECISIONES.
> a) Leer una ruta recortada o cambiada al vuelo se queda negado, todas las formas: opción (a).
> b) Cómo sigue la guardia los cambios de carpeta se rehace en la próxima rama de guardias, no antes de julio: opción (a). Mientras tanto, el encargo de la entrada de julio prohíbe los cd y las búsquedas recursivas; lo pone el consultor.
>
> 1.3 LOS 43 MINUTOS CON LA GUARDIA DEFECTUOSA (20:23 a 21:06). Las dos sesiones de al lado miraron en sus registros lo que lanzaron en ese rato, y el consultor vio sus respuestas. Apúntalo en la sección de 1.1:
> - DIA-2026-12-24-BOT: LIMPIO. 153 llamadas, de dos agentes; todas apuntan a su carpeta de trabajo.
> - DIA-2026-12-24-REMATE-V: LIMPIO. 190 llamadas (171 comandos), de dos agentes; del repo, solo pyproject.toml y Makefile. Dos marcadas, que nombran libros .xlsx inventados.
> - Los guiones por dentro: en REMATE-V se miraron las líneas que abren ficheros de los que esos agentes escribieron o lanzaron, y todas las rutas son de su carpeta. En BOT, solo los escritos en ese rato.
> - Sin comprobar: en BOT, los guiones escritos antes; en REMATE-V, si una traza de error enseñó otra línea de libro.py (sus programas lo importan, y ya pasó antes, con su fila), y de quién son las salidas de tareas que leen seis comandos, que parecen suyas.
> Ninguna leyó ni listó nada protegido, que conste: no hace falta otra fila de HOLDOUT-EXPOSICIONES.md. Si antes de este commit Aleks trae algo que lo cambie, fila el mismo día y PARADA.
>
> 1.4 DESVIACIONES: aceptadas las seis. La del programa escrito antes del commit de su tabla se acepta porque la tabla tiene su sha256 de las 17:34 y no ha cambiado; queda dicho que las horas salen de los ficheros y no de git. NEGATIVAS: ninguna rodeó un control sobre material protegido.
>
> 1.5 LA LÍNEA 77 DE DEUDA.md (la copia de las crudas) se queda ampliada, como la dejó la rama.
>
> 1.6 docs/runbooks/DECISIONES-DE-PROCESO.md gana una entrada al final de la lista donde está la del 2026-12-11, con la fecha 2026-12-24 y con «Esta entrada NACE AQUI»: una fase no es un commit. Un encargo pide el make check y el commit que hacen falta, y dice por qué. Entre la fase 0 y la entrega solo hay commit en los cinco casos que enumera el encargo de esta rama: cópialos de ahí, sin cambiarlos. Decisión de Aleks del 2026-12-24, a propuesta del consultor. Lleva Origen, Problema, Alternativas y Estado: ACTIVE, como las demás. El contrato se amplía en este mismo commit con docs/runbooks/DECISIONES-DE-PROCESO.md, y nada más: la hoja de ruta se toca en el PASO 2, con el contrato ya fuera.
>
> 1.7 «Lo que nadie volvió a ver»: lo miró un auditor del consultor, sobre 17bd76aa. Y otro comparó las dos guardias en Linux, en memoria, con dos barridos suyos (159.166 comandos): ninguno que main niegue y la rama deje pasar. No lo ha probado en Windows. Una corrección: el recuadro de GUARDIA-BLOQUEA.md dice que los huecos 9 y 10 «están cerrados», y es de más. Añade a ese recuadro, sin tocar el cuerpo: «Del 9 siguen pasando dos variantes: `! cd` a una carpeta que no existe, y `find -L` cuando solo lista nombres (docs/state/DEUDA.md).»
>
> 1.8 Un solo commit sellado. No cambia nada que se ejecute, así que la orden no pide otro run. Si ya no es 2026-12-24, el commit lleva también la fila de HOLDOUT del día (RITUAL.md). Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA.
> - R4.11, «Estado»: a los HECHOS se añaden «los conectores cerrados a las sesiones y cómo se lee un precio con ruido en los decimales (`trabajo/conectores-y-decimales`)». Y «Ahora, una rama corta con lo que tiene que estar cerrado antes de abrir julio.» pasa a «Ahora, la enmienda única del yaml, con las respuestas de Aleks del 2026-12-24 y sus frases.». Lo demás no cambia.
> - A.4, «Estado», al final: «Desde el 2026-12-24, Aleks va a copiar a su Drive los doce vídeos v6 a v10 y v15 a v21; eso no la cierra, porque faltan lo demás de esta lista y los SHA256SUMS.»
> - A.5, «Estado»: «en la próxima, Aleks abre a mano una operación mínima el primer día y lee en el panel la fecha de fin» pasa a «en la próxima, Aleks solo lee la ficha de US100.cash, sin gráfico y sin abrir ninguna operación (decisión de Aleks del 2026-12-24); si se desactiva a los 7 días, se crea otra cuando haga falta; el grabador y las pruebas de la capa (docs/state/DEUDA.md) esperan a una prueba posterior». Lo demás no cambia.
> - G.1, «Qué es»: «los huecos 3 y 5 a 13» pasa a «los huecos 3, 5 a 8 y 11 a 13; y lo que dejó fuera `trabajo/conectores-y-decimales` (CONECTORES-Y-DECIMALES.md §6), empezando por rehacer cómo sigue la guardia los cambios de carpeta, y con el barrido contra la guardia de main convertido en un test; y McpTaskCheck (§3 del mismo informe)».
>
> B. NEXT ACTION. La fecha de «AHORA» pasa a la del cierre.
> - F: los puntos (1) y (2) quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con las respuestas de Aleks del 2026-12-24 y las frases que firma antes de abrir el libro, entre ellas la parte de F5 del salto de una hora; (2) la rama de entrada de julio de 2024 en NAS100, …», con el resto del punto (2) y de F igual. Lo hecho del punto (1) que sale va a HISTORIA con su texto literal, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva y que las frases de Aleks pasan al punto (1) nuevo.
> - D, al final: «Las formas de los huecos 9 y 10 de GUARDIA-BLOQUEA.md ya se niegan o se miran como a su forma corriente (`trabajo/conectores-y-decimales`); queda lo de las tres líneas que esa rama dejó en docs/state/DEUDA.md.»
>
> C. DEUDA: nada más que lo que ya trae la rama.
>
> D. ERRORES-RECURRENTES. En la fila de la rama, lo del revisor como está y, en lugar de los dos «Pendiente», esto, del consultor: 0 bloquea, 1 importa, 1 menor. Afirmaciones de la 0.0: 9; 4 CIERTAS, 5 con matiz o incompletas, ninguna FALSA. Los recuentos, C1, C2 y las afirmaciones van en la tercera columna; las lecciones y lo que se le escapó al revisor, en la cuarta.
> - C1 (importa): el encargo hacía llegar la guardia a la carpeta común con sus tests en verde y el ataque hecho, pero antes del revisor y sin pedir un barrido contra la de main. Por eso una versión con un fallo estuvo activa 43 minutos para tres sesiones. Lección (consultor): una guardia cambiada llega a la carpeta común solo después del barrido contra la de main y del revisor.
> - C2 (menor): el encargo no pidió un barrido contra la guardia de main ni que quedara en el repo. La regresión la encontró el revisor; el barrido, hecho después para comprobar el arreglo, no se commiteó. Lección (consultor): el programa que demuestra que no se ha abierto nada se commitea como test.
>
> E. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas. Y los worktrees C:\cyd y C:\cym, retirados: antes, mira si en C:\cyd sigue el guion del barrido (puede ser tests/unit/test_zz_dif.py) y cópialo a C:\Users\USER\Desktop\diagnosticos para la próxima rama de guardias. Si git no retira uno por cambios sin commitear, di cuáles son antes de forzarlo.
