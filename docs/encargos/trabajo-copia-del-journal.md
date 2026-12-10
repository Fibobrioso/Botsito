# Encargo · trabajo/copia-del-journal

Dado por Aleks (consultor) el 2026-12-09, en un solo mensaje, recibido a las 20:33 de Lima (`date`). Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-09), pasado por su auditor independiente, con un añadido del consultor en ENTREGA tras el diagnóstico sin rama de esa noche. La hora de recepción la pones tú con date. Rama: trabajo/copia-del-journal. Tag previsto al cerrar: stable/F40l-copia-del-journal (no se crea en esta rama). Ábrela con la skill abrir-rama y copia este encargo tal cual a docs/encargos/trabajo-copia-del-journal.md.
>
> BASE (compruébala con git antes del primer commit; si algo no cuadra, PARADA)
> - main y origin/main en el commit de estado del cierre de trabajo/cierre-escrito, con el tag stable/F40k-cierre-escrito sobre su merge, la CI de main de ese commit en verde y ninguna rama trabajo/, feature/ ni fix/ en local ni en origin. Si F40k no está cerrada, PARADA. Escribe en el informe los sha que midas, el tamaño de PROJECT_STATE.md y las viñetas de docs/state/DEUDA.md (se esperan 86).
> - Las skills fase-cero, entregar-rama y cerrar-rama son ya las de F40k: síguelas como están escritas hoy.
>
> CONTRATO
> - rama: trabajo/copia-del-journal · riesgo: medio (cambia un guion de lectura de scripts/ y un runbook; no toca src/, mql5/, el criterio pre-registrado ni el material) · artefacto: docs/validation/COPIA-DEL-JOURNAL.md · tramo: "R6a · La capa de MT5 que no decide operaciones (ADR-0082)" (el título exacto de la hoja, entre comillas).
> - rutas_permitidas: docs/encargos/trabajo-copia-del-journal.md; docs/validation/COPIA-DEL-JOURNAL.md; docs/validation/HOLDOUT-EXPOSICIONES.md (la fila de cada día); docs/state/HISTORIA.md (el Archivo de la apertura); PROJECT_STATE.md; scripts/leer_rejilla_h4.py; scripts/README.md; tests/unit/test_leer_rejilla_h4.py; docs/runbooks/DEMO-FTMO.md.
> - rutas_protegidas: knowledge/; docs/adr/; src/; mql5/; tools/; docs/plan/; .claude/; data/; docs/state/DEUDA.md; scripts/leer_ordenes_f17.py; tests/unit/test_rejilla_h4_criterio.py.
> - comprobaciones: uv run botsito state check; uv run pytest tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py -q; make check > make-check.log 2>&1.
> - El contrato se permite a sí mismo. Si hace falta otra ruta que describa lo mismo, amplíalo en un commit propio y dilo; si es una protegida, PARADA.
>
> OBJETIVO
> Dejar listo, antes de la copia del journal de mañana jueves por la tarde, el lector de la rejilla H4: que no pueda dar un veredicto falso por una copia mal hecha, y que tenga una pasada previa que diga si la copia sirve sin enseñar ninguna apertura. Todo con journals sintéticos: esta rama no lee ningún journal real.
>
> QUÉ NO CAMBIA
> - docs/plan/REJILLA-H4.yaml (su sha256 lo fija test_rejilla_h4_criterio.py) ni nada de docs/plan/: el criterio pre-registrado no se toca, ni lo que cuenta, ni el veredicto. Lo que esta rama añade solo RECHAZA entradas mal nombradas (un error, salida 2) o informa sin aplicar el criterio. Para unos mismos ficheros bien nombrados, el informe del lector sin la opción nueva es byte a byte el de main. Si un cambio pedido alterara eso, PARADA.
> - mql5/ entero (el EA y JOURNAL.md, con sus dos frases viejas, que son de la rama de la lectura), tools/, src/ (journal.py incluido), los ADR, la spec, el lector de órdenes de F17 y docs/state/DEUDA.md (ninguna deuda nombra lo que esta rama toca).
> - Ningún test de hoy se borra, se relaja ni se edita: test_el_lector_no_lleva_las_cifras_del_criterio_ni_del_registro sigue como está y en verde.
> - Esta rama NO ejecuta el lector sobre datos reales, no abre data/ ni la carpeta de MetaTrader ni D:\. La lectura es de otra rama, con su encargo.
>
> LECTURA (vale para ti, para el auditor-encargo y para el revisor; cópiala entera en lo que les pases)
> - No abras ni imprimas líneas de docs/validation/HOLDOUT-EXPOSICIONES.md: para tu fila, el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md.
> - No abras docs/adr/0021, 0036, 0037, 0041, 0043, 0092 ni 0099; ni src/botsito/corpus/libro.py; ni tests/unit/test_guardia_claude.py (tampoco con un grep sobre tests/unit entero: nombra los ficheros); ni las líneas 39 a 119 de tests/unit/test_puerta_holdout.py; ni knowledge/cases/meses_reservados.yaml; ni knowledge/spec/ambiguedades.yaml.
> - De docs/plan/HOJA-DE-RUTA.md, solo los títulos y la entrada R6a.8: no leas «Marcador» ni «Fechas fijas».
> - De docs/validation/REJILLA-H4.md y de docs/runbooks/DEMO-FTMO.md, solo los tramos que necesites, por número de línea: llevan fechas de octubre (de la demo y de goldens sintéticos), que no se copian a nada de esta rama. En tus tests, fechas sintéticas de enero de 2030, nunca de un mes reservado.
> - De docs/state/HISTORIA.md, solo tramos por número de línea o encabezados.
> - En C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-09\ puedes leer, como mapa y nada más de esa carpeta, T5-JOURNAL-REJILLA.md y T5-JOURNAL-REJILLA-nombres-estrictos.patch. Son de main en 7b407bb7, nunca se aplicaron ni se probaron. No uses git apply. Donde el boceto y este encargo no digan lo mismo, manda el encargo.
>
> DECISIONES DEL CONSULTOR
> D1 · Nombres estrictos. journals_de (scripts/leer_rejilla_h4.py) acepta solo ficheros cuyo nombre sea exactamente journal_AAAAMMDD.jsonl (ocho dígitos). Un nombre distinto, como las copias de Windows «journal_20300107 (2).jsonl» o «journal_20300107 - copia.jsonl», que el glob de hoy sí recoge, o un mismo nombre dos veces (en dos carpetas, o un fichero dado dos veces), es RejillaError, salida 2, con los nombres en el mensaje. Vale igual para un fichero dado suelto que para los de una carpeta. Un fichero suelto que no existe también es RejillaError (hoy da una traza). No se adivina cuál es el bueno.
>    Cuidado con el test de las cifras: solo admite en el lector los enteros 0, 1, 2 y 1000, y ningún texto (docstrings y mensajes incluidos) con «EURUSD», «17:00», «America/New_York», «1800», «120» ni «240». La expresión regular con «\d{8}» pasa; un 8 suelto o un ejemplo de nombre con «120» o «240» dentro, no.
> D2 · La pasada previa: una opción nueva, --solo-validar, en el mismo guion. Con ella el lector lee del yaml del criterio solo el símbolo; no usa su múltiplo, su tolerancia ni sus mínimos; no carga el registro, la rejilla ni el reloj; no calcula aperturas ni da veredicto; y no escribe --salida, que deja de ser obligatoria solo con esta opción (--commit sigue siéndolo). Solo imprime, por fichero y en el orden en que el lector los lee:
>    - su nombre; si valida o no y, si no, el motivo que da el validador; su enlace con el anterior (los textos que ya da validar_ficheros);
>    - si valida: cuántas líneas tiene y cuántas de cada evento, solo el recuento. De vela_h4, el número: NUNCA una apertura ni una hora de vela;
>    - si valida: por cada arranque, en orden, su cadena_anterior tal como la trae (ninguna, sigue o rota), si su símbolo es el del yaml (sí o no), si su capa_hash es el de --commit (sí o no), su version_ea y su build. Los nombres de los campos, de mql5/JOURNAL.md (capa_hash es clave de la línea, no de datos). De un fichero que no valida no se listan ni líneas ni arranques.
>    Y una última línea, que es lo que la rama de la lectura mirará, con uno de estos tres textos exactos:
>    - «COPIA: VALE» si todos validan y cada uno sigue al anterior o abre cadena nueva;
>    - «COPIA: VALE SALVO EL ULTIMO FICHERO» si el único que no valida es el último de la lista (el del día en curso, que el EA tiene abierto y puede salir con la última línea cortada);
>    - «COPIA: NO VALE» en cualquier otro caso.
>    Salida 0 en los dos primeros, 1 en el tercero, 2 para los errores de D1 o de argumentos. No uses otro entero.
>    Para qué sirve: que la rama de la lectura pare ANTES de aplicar el criterio si la copia no vale, sin haber visto ninguna apertura. Hoy la única forma de validar una copia es journal.py por la línea de órdenes, que imprime cada vela_h4.
> D3 · El runbook (docs/runbooks/DEMO-FTMO.md). El párrafo «Copiar el journal» pasa a decir:
>    - que cada copia va a una carpeta NUEVA y vacía, data/rejilla_h4/copia-AAAAMMDD-HHMM/ (fecha y hora de Lima de la copia), nunca sobre ficheros que ya estén: así ni «Omitir» deja el fichero viejo de un día ni «Mantener ambos» deja un duplicado. La copia del 2026-12-06 que ya está suelta en data/rejilla_h4/ no se toca ni se mezcla: al lector se le da la carpeta de la copia nueva, y su glob no baja a subcarpetas ni sube (compruébalo y dilo);
>    - que se copian TODOS los journal_*.jsonl de MQL5 → Files → Botsito, tal cual, con el EA puesto;
>    - que el fichero del día en curso del servidor está abierto y puede salir con la última línea cortada, y los de días ya cerrados, no: por eso la copia se hace unos diez minutos después del cambio de día del servidor, cuando el día que interesa ya cerró. Pon el ejemplo de diciembre solo si lo confirmas en REJILLA-H4.md (el arranque del 2026-12-06, hora del servidor frente a hora de Lima) y cítalo; si no, deja la regla sin el ejemplo;
>    - que «se repite una vez y se dice» sigue valiendo, ahora en otra carpeta nueva.
>    Y un párrafo nuevo detrás, «Lo que hace la sesión con una copia para la lectura»: primero la pasada de D2 sobre la carpeta; con «COPIA: VALE» o «VALE SALVO EL ULTIMO FICHERO» pasa el lector, y con «NO VALE» se para sin pasarlo; y que para una copia de lectura no se usa journal.py por la línea de órdenes, porque imprime las aperturas. El bloque «Lo que comprueba la sesión en la primera copia» se queda como está, con una frase delante que diga que fue la comprobación de la primera copia, la del 2026-12-06, y que las copias para la lectura siguen el párrafo nuevo. Nada más del runbook.
> D4 · scripts/README.md y el docstring de módulo del lector (su línea de uso): la opción nueva, sus tres textos y sus salidas.
> D5 · Lo que esta rama deja escrito para la rama de la lectura, en «Para la orden de cierre»: el orden exacto (carpeta nueva; --solo-validar; el lector solo con VALE); las herencias que no toca (las dos frases de mql5/JOURNAL.md, D7 del encargo de trabajo/rejilla-h4-servidor, las pruebas en el build del día, el hueco y el reinicio del 2026-12-07); y el cambio que propones para el «Estado» de R6a.8 en la hoja.
>
> FASE 0 (un commit, con su make check). No para, salvo: una afirmación FALSA de la 0.0 que cambie una decisión; que D1 o D2 obliguen a tocar una ruta protegida, a editar un test de hoy o a cambiar qué cuenta; o que el criterio diga algo que D1 o D2 contradigan. Como no para, su sección de decisiones lleva el título que manda la skill para ese caso.
> 0.0 · Afirmaciones del consultor, leídas por él y por su auditor en la rama de F40k (987811bd), que en estos ficheros es igual a main. Márcalas CIERTA, FALSA o MATIZ con evidencia:
>  1. En scripts/leer_rejilla_h4.py, journals_de (hacia las líneas 417-422) recoge de cada carpeta sorted(r.glob("journal_*.jsonl")) y de un fichero suelto, el fichero tal cual; el glob no es recursivo y sí casa nombres como «journal_X (2).jsonl».
>  2. validar_ficheros (hacia 173-204) ordena por (nombre del fichero, ruta) y pone anterior a None cuando un fichero no valida o no sigue al anterior; la clase Fichero guarda nombre, si valida, motivo, enlace y sus líneas, que van vacías si no valida.
>  3. main exige --commit y --salida, devuelve 2 ante un RejillaError y 0 si no; argparse sale con 2 ante un argumento mal dado; un fichero suelto inexistente da hoy una traza.
>  4. tests/unit/test_leer_rejilla_h4.py nombra sus journals sintéticos journal_AAAAMMDD.jsonl, y solo test_la_orden_con_el_commit_y_una_carpeta pasa por journals_de: D1 no cambia el resultado de ningún test de hoy. Verifícalo ejecutándolos tras D1.
>  5. test_el_lector_no_lleva_las_cifras_del_criterio_ni_del_registro (hacia 380-396) exige que todo entero constante del lector esté en {0, 1, 2, 1000} y que ningún texto constante contenga «EURUSD», «17:00», «America/New_York», «1800», «120» ni «240».
>  6. src/botsito/mql5bridge/journal.py, por la línea de órdenes, imprime cada vela_h4 con sus datos (hacia 298-301); el lector usa de él leer, GENESIS y JournalError.
>  7. Según mql5/JOURNAL.md, el evento arranque trae en datos version_ea, build, simbolo, conectado y cadena_anterior (ninguna, sigue o rota), y capa_hash es clave de primer nivel de la línea; existe un evento fin.
>  8. El lector compara hoy el símbolo y el capa_hash del arranque que manda (hacia 245-268), y la clase Criterio, que sale de cargar_criterio, trae el símbolo.
>  9. docs/plan/REJILLA-H4.yaml dice que los ficheros se leen «en el orden de su nombre (el día del servidor)» y que un fichero que no valida se lista y no cuenta; no fija el formato del nombre, no habla de duplicados ni de una pasada previa, y ni él, ni su test, ni REJILLA-H4.md, ni el encargo de trabajo/rejilla-h4-servidor dicen que el lector no se cambie o que el journal no se pueda validar antes de la lectura. Léelo entero y dilo.
>  10. docs/runbooks/DEMO-FTMO.md, «Copiar el journal» (hacia 397-403), manda copiar a data/rejilla_h4/ «tal cual», con el EA puesto, y repetir una vez si la última línea sale cortada; el bloque siguiente (hacia 405-415) manda validar la primera copia con journal.py. Ningún test fija texto de ese runbook, y no es un documento vivo de test_documentos_vivos.py.
>  11. Los goldens de tests/golden/journal, journal_v2 y journal_v3 y los anexos de journals tienen todos nombres journal_AAAAMMDD.jsonl: ningún uso de hoy da al lector otro nombre.
>  12. scripts/ no pasa por mypy en make check (REJILLA-H4.md lo dice hacia su línea 610): pásalo a mano sobre el guion, uv run mypy --strict scripts/leer_rejilla_h4.py, y pon el resultado en el informe; si mypy no admite ese fichero suelto, dilo.
>  13. Sin medir por el consultor: que la guardia deja ejecutar uv run pytest sobre el test cambiado y uv run python scripts/leer_rejilla_h4.py con ficheros sintéticos de una carpeta temporal, siendo un guion cambiado en la rama. Si niega algo, no se rodea: decláralo, y vale el make check.
> 0.1 · Lee el cuerpo de tests/unit/test_leer_rejilla_h4.py y di qué fija de la salida del guion.
> 0.2 · Las deudas de docs/state/DEUDA.md que nombran lo que esta rama toca (se espera ninguna).
> 0.3 · El auditor-encargo, en el orden de la skill, con la LECTURA copiada.
>
> F1 · El lector (D1, D2, D4). Un commit. Tests nuevos en tests/unit/test_leer_rejilla_h4.py:
> - Rojos de verdad antes del cambio (test primero, sin commitear el rojo): un nombre con « (2)», uno con « - copia» y uno cualquiera dado suelto dan RejillaError y salida 2 con el nombre en el mensaje; el mismo día en dos carpetas, también; un fichero suelto inexistente, también.
> - De la opción nueva (antes del cambio solo fallan porque la opción no existe, que no prueba nada): cada uno se demuestra con una MUTACIÓN tras escribir el código, vista en rojo y deshecha, y el informe dice cuál:
>   · una cadena buena de tres días da «COPIA: VALE», salida 0, y en lo impreso no aparece ninguna de las aperturas de sus vela_h4 (búscalas una a una en la salida) ni ninguno de los tres veredictos del criterio. Mutación: imprimir una apertura;
>   · el fichero de en medio cortado da «COPIA: NO VALE» y salida 1. Mutación: no mirar el enlace entre ficheros;
>   · solo el último cortado da «COPIA: VALE SALVO EL ULTIMO FICHERO» y salida 0. Mutación: tratarlo como NO VALE;
>   · un arranque de otro símbolo y otro con otro capa_hash se dicen con «no» cada uno. Mutación: no comparar uno de los dos;
>   · con --solo-validar no se escribe ningún fichero de salida aunque se dé --salida. Mutación: escribirlo.
> - De regresión, verdes antes y después, y dicho así en el informe: sin --solo-validar, --salida sigue siendo obligatoria; y para un caso sintético bien nombrado el informe del lector es byte a byte el de main (skill comparar-con-main, o un test que fije esa salida antes de tocar el guion).
>
> F2 · El runbook (D3). Un commit.
>
> Cada commit: estadiar → uv run botsito state check si añadió tests → make check > make-check.log 2>&1 → leer el log → commit. Las horas del informe, con date.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/copia-del-journal y CI de Linux del último commit (toca un guion que lee nombres de fichero). Único fallo aceptado: tests/unit/test_cli.py::test_state_check_ok_on_real_repo.
> - Revisor, con el informe terminado y la LECTURA copiada, con este alcance además del suyo: que para ficheros bien nombrados el lector da exactamente lo mismo que en main; que --solo-validar no imprime ninguna apertura, no aplica el criterio y no carga el registro; que ningún test de hoy se editó; y que el runbook dice lo que el código hace. Si arreglas algo tras su pasada, segunda pasada sobre ese diff.
> - Añadido del consultor para el revisor, que le pasas con estas mismas palabras: el punto 7 de .claude/agents/revisor.md (git diff main...HEAD -- <fichero> sobre cada informe de docs/validation que ya estaba en main y la rama cambia) NO se aplica a docs/validation/HOLDOUT-EXPOSICIONES.md. Para ese fichero vale solo su punto 3: git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md o el número de línea, nunca un diff sin -U0, ni un Read, ni un grep que imprima filas. Tampoco un git diff de docs/validation entero: los ficheros se nombran uno a uno. Si el revisor imprime aun así una fila ajena, se declara en el informe como desviación, sin copiarla. En «Para la orden de cierre», como hallazgo del consultor para la rama de guardias: los puntos 3 y 7 de revisor.md se contradicen para ese fichero. revisor.md no se edita en esta rama: .claude/ está protegido.
> - Informe docs/validation/COPIA-DEL-JOURNAL.md, con lo que pide la skill y además: los tests nuevos con su rojo o su mutación; el caso de regresión byte a byte; el resultado de mypy; y «Para la orden de cierre» con lo de D5 y el hallazgo de revisor.md.
> - Frase final del informe y del mensaje: «Rama lista para revisión, NO cerrada.» Esta rama no cierra ni crea el tag: espera la orden de cierre de Aleks.

## Orden de cierre (2026-12-10)

Pegada por Aleks en un solo mensaje, recibida a las 00:31 de Lima (`date`). Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/copia-del-journal, tras la revisión del consultor (2026-12-10; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40l-copia-del-journal. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 3a6ad482 en fix/copia-del-journal contra main e785ac01, en el clon del consultor y por su auditor. La rama toca solo las diez rutas de su contrato; el test del lector solo gana líneas (16 funciones nuevas, ninguna de las de antes editada); src/, mql5/, tools/, docs/plan/, docs/adr/, knowledge/, .claude/ y docs/state/DEUDA.md, sin diff. Leído el diff del lector entero: D1 rechaza antes de leer ningún fichero; --solo-validar no llama a nada que calcule aperturas ni cargue el registro; y los motivos que imprime de un fichero que no valida salen de journal.py, que en ninguno de sus mensajes copia srv, gmt ni un valor de datos (de una línea mal formada sí puede copiar sus claves o su v, seq, desfase_s o ev, que el EA no usa para una apertura). El runbook dice lo que el código hace, y dice también lo que la pasada previa no ve. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/copia-del-journal, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama.
> - git status --short vacío; HEAD empieza por 3a6ad482; git rev-parse main origin/main da e785ac01 las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40l-copia-del-journal no existe ni en local ni en origin.
> - La rama tiene fila de HOLDOUT del 2026-12-09 y hoy es otro día: la fila de hoy va en el PASO 1 (punto 2). Si el chore(cierre) cae en un día distinto del PASO 1, la fila de ese día va antes, en su commit propio, como manda RITUAL.
> - Vale la LECTURA del encargo para todo el cierre: de docs/validation/HOLDOUT-EXPOSICIONES.md, solo el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md; nada de lo que esa lista veta.
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas: el hook de arranque la leería como una sin respuesta. Usa solo la cabecera que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-copia-del-journal.md, bajo «## Orden de cierre (2026-12-10)», y TAL CUAL en docs/validation/COPIA-DEL-JOURNAL.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-10)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Los guiones que uses para insertar se ensayan ANTES en un clon desechable (el hallazgo A1 de tu revisor), o lo haces con Edit.
> 2. Una fila NUEVA en docs/validation/HOLDOUT-EXPOSICIONES.md, con la fecha de hoy y el nombre de esta rama, detrás de la tuya del 2026-12-09: el PASO 1 de la orden de cierre y el cierre; sus make check leen lo que leen todos, sin abrir particiones ni libros; la rama no lee material del trader ni ningún journal real. Exposición: ninguna. Columna de quema: No. Esta orden no declara ninguna exposición del consultor ni de sus auditores. Localiza el sitio por número de línea o con git diff -U0, con el guion que ya ensayaste en el clon.
> 3. En docs/validation/COPIA-DEL-JOURNAL.md, además:
>    a) en «La CI», el run del último commit: Aleks informa del 48475870852 sobre 3a6ad482; compruébalo con gh (commit, conclusión y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo). Si falla otro, te detienes;
>    b) «## Estado» conserva lo que dice (con su «lista para revisión») y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-10.»
> 4. git add de los tres ficheros → make check > make-check.log 2>&1 → lee el log → commit: docs(copia-del-journal): la revisión del consultor, la fila del día y la orden de cierre.
> 5. Dispensa de esta orden, que el registro dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos; la CI de main tras el push atómico es la puerta.
> 6. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor; lo vio el auditor-encargo en la fase 0 (sus puntos 32 y 33) y lo cerró la sesión con su decisión 1. D2, al pie de la letra («VALE SALVO si el único que no valida es el último»), dejaba pasar con salida 0 un hueco justo antes del último fichero, que es una de las copias mal hechas que la rama tenía que cazar. Lección para el consultor: una condición de un encargo se prueba, antes de escribirla, contra cada caso que la rama quiere cazar; y se escribe nombrando lo que vale y negando lo demás.
> C2 · menor · error del consultor. La 12 de la 0.0 decía que scripts/ no pasa por mypy en make check, sin la excepción de scripts/contrato_rama.py, que sí pasa.
> C3 · menor · del consultor, por el diseño de D2; el revisor no lo vio. Con un arranque de otro símbolo o de otro capa_hash, la pasada previa lo dice con «no» en su línea, pero su última línea sigue siendo «COPIA: VALE» y sale con 0. El runbook manda mirar las líneas de cada fichero y no nombra esos dos «no». No se cambia en esta rama: el encargo de la lectura mandará detenerse ante cualquier «no» de esas líneas antes de pasar el lector.
> C4 · de la sesión, vistas por su revisor o declaradas por ella (no cuentan como hallazgos del consultor): A1 (bloquea), tres guiones que escribieron en el repo sin ensayo previo en un clon, ensayados después; b1 (importa), las horas de cinco negativas estimadas sin date, corregidas desde el registro de la sesión; A2 (importa), un guion de medida reescrito tras una negativa en vez de seguir lo que proponía o detenerse, sin arreglo posible y con su dato sin usar; tres trampas ya escritas en CLAUDE.md o en REJILLA-H4.md (negativas 4, 6 y 8); y un Edit lanzado en la misma tanda que el git add y el make check de F1.
> Recuento de la 0.0 para la serie: 13 afirmaciones; 11 CIERTAS, 2 con MATIZ (la 10 y la 12) y ninguna FALSA; la 13, sin medir por diseño, quedó en MATIZ al medirla en F1.
>
> DECISIONES DEL CONSULTOR
> 1. La decisión 1 de la sesión («VALE SALVO» solo si el último fichero falla por su última línea cortada; el primer fichero tiene que abrir cadena) queda aprobada tal como está en el código. El caso de borde que declara (una lista de un solo fichero cortado da «VALE SALVO») se queda así: lo cubre la lectura de las líneas, que ya manda el runbook.
> 2. A2 del revisor: basta con la declaración. Va a la fila de ERRORES-RECURRENTES con su lección (si lo que se hace tras una negativa no es lo que la guardia propuso, la sesión se detiene).
> 3. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 4. Hoja de ruta: solo el «Estado» de R6a.8, con el texto que propones en «Para la orden de cierre», 3, tal cual: sigue EN MARCHA, entra la frase de trabajo/copia-del-journal detrás de «… y su lector, `scripts/leer_rejilla_h4.py`.», y la última frase pasa a ser la que propones. Ojo al editar: en la hoja, «y su lector,» cierra una línea y «`scripts/leer_rejilla_h4.py`.» abre la siguiente (hacia 671-672), así que la frase no está seguida. Nada más de la hoja.
> 5. Deuda: ninguna sale. Entran cuatro líneas nuevas al final de docs/state/DEUDA.md, en este orden y exactamente estas:
> - En make check, mypy no pasa por scripts/, salvo por scripts/contrato_rama.py (COPIA-DEL-JOURNAL.md, 0.0, afirmación 12); REJILLA-H4.md daba esta deuda por anotada y no lo estaba. Dueño: la próxima rama de infraestructura que toque el Makefile.
> - Los puntos 3 y 7 de .claude/agents/revisor.md se contradicen para docs/validation/HOLDOUT-EXPOSICIONES.md: el 3 solo lo deja mirar con git diff -U0 o por número de línea, y el 7 manda un git diff con contexto sobre todo informe de docs/validation que ya estaba en main y la rama cambia (COPIA-DEL-JOURNAL.md, «Para la orden de cierre», 4). Dueño: la próxima rama de guardias.
> - La guardia toma por la carpeta actual un literal «.» que no es argumento de nada que abra ficheros, y niega el guion que lo lleva (COPIA-DEL-JOURNAL.md, «Las negativas de la guardia», 3). Dueño: la próxima rama de guardias.
> - En docs/runbooks/RITUAL.md, lo que tiene que decir el mensaje final de un cierre está dentro del párrafo de la CI que no registra ningún paso, y solo lo encuentra quien lee ese párrafo (lo dijo la sesión al cerrar trabajo/cierre-escrito; COPIA-DEL-JOURNAL.md, «Revisión del consultor y orden de cierre»). Dueño: la próxima rama de guardias.
> 6. Las filas de HOLDOUT de la rama se quedan con «No».
> 7. Lo que «Para la orden de cierre» deja para la rama de la lectura (1 y 2: el orden exacto y las herencias) no cambia nada en este cierre: lo recoge su encargo.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el registro del cierre con la forma del de trabajo/cierre-escrito (la orden, el tag con stable/F40l-copia-del-journal^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ y la dispensa del PASO 1.5, las dos pasadas del revisor, las ocho desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C4 y las decisiones 1 a 7);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena», con el modelo del revisor leído de su fichero: las dos pasadas con sus recuentos, leídos del informe; lo que no vio y vio el consultor: C3; C1 lo vio el auditor-encargo; C2 es de la 0.0; C4 no cuenta; las lecciones de C1, de A1 y de A2;
> - docs/plan/HOJA-DE-RUTA.md: el «Estado» de R6a.8 (decisión 4);
> - docs/state/DEUDA.md: las cuatro líneas de la decisión 5.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py, test_project_state_rutas.py o test_hoja_de_ruta.py fallan por las líneas de las decisiones 4 y 5, te detienes con el mensaje del test: no las reescribas por tu cuenta.
> git log --oneline main..trabajo/copia-del-journal tiene que dar 7 commits (los 5 de la entrega, el PASO 1 y el chore(cierre)); 8 si hizo falta el commit de la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/copia-del-journal: el lector de la rejilla H4 rechaza los journals mal nombrados o repetidos y gana la pasada previa --solo-validar; el runbook de la copia, en carpeta nueva
> Tag anotado stable/F40l-copia-del-journal con este mensaje:
> F40l · la copia del journal, comprobada antes de leerla
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40k-cierre-escrito (fdd9e6d6)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing (ya dice 2442), ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/copia-del-journal, cerrada en main (stable/F40l-copia-del-journal).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/copia-del-journal en origin.
>
> MENSAJE FINAL
> El que manda Artefacto de cerrar-rama (sha final de main, tag, run de la CI de main y su conclusion, ramas que quedan, tamaño de PROJECT_STATE.md y viñetas de DEUDA.md, que tienen que ser 90), y dos cosas más que pide esta orden: el sha del merge, y si la guardia deja lanzar ya, con el guion igual al de main, uv run python scripts/leer_rejilla_h4.py C:/Users/USER/cdj-tmp/copia-20300110-1710 --commit HEAD --solo-validar (la copia sintética de fuera del repo): su última línea y su código de salida, o la negativa tal cual, sin rodearla.
