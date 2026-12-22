# Encargo · trabajo/comando-premisa-nasdaq

Dado por Aleks (consultor) el 2026-12-22, recibido hacia las 00:51 de Lima (`date`). Copiado tal cual.

> ultracode
>
> Modelo: Opus · Esfuerzo: xhigh, con workflows
>
> ENCARGO DE RAMA del consultor, pasado por su auditor independiente (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/comando-premisa-nasdaq. Tag previsto al cerrar: stable/F40q-comando-premisa-nasdaq (no se crea en esta rama). Corre de noche y sin nadie delante: Aleks se va a dormir. Nunca cierres.
>
> LO PRIMERO, ANTES DE ABRIR LA RAMA: comprueba la BASE y lanza ya el workflow W1, que solo lee. Así Aleks aprueba el permiso del workflow, si sale, y se va.
>
> OBJETIVO: escribir y probar, con datos inventados, el comando que medirá el backtest del trader en NAS100 con docs/plan/PREMISA-NASDAQ.yaml, antes de que llegue ningún libro (R4.11, F (1) de la Next Action).
>
> QUÉ NO CAMBIA: el yaml, ADR-0102, src/, knowledge/, config/, .claude/, y scripts/medir_premisa_costes.py con sus tests. No se abre ningún libro, vídeo ni captura; no se bajan velas; no se mide nada real. Si llega algo del trader, no lo abras y dilo.
>
> BASE (si no cuadra, para y dilo): main y origin/main en 6d9b2795, sobre el merge c2a54f05 del tag stable/F40p-adr-premisa-nasdaq; árbol limpio; ninguna otra rama. PREMISA-NASDAQ.yaml con sha256 a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9. PROJECT_STATE.md, 10.439 bytes; docs/state/DEUDA.md, 99 deudas.
>
> LECTURA: docs/runbooks/LECTURA.md, sin levantar ningún veto. Cada agente de cada workflow la lee antes que nada, y su prompt se lo manda con esas palabras. src/botsito/corpus/libro.py está vetado: lo que hace su lector se sabe por quien lo usa (scripts/medir_premisa_costes.py y sus tests).
>
> CONTRATO: riesgo medio, tramo R4. rutas_permitidas: scripts/medir_premisa_nasdaq.py, tests/unit/test_medir_premisa_nasdaq.py, tests/unit/oraculo_premisa_nasdaq.py, scripts/README.md, el encargo, el informe (docs/validation/COMANDO-PREMISA-NASDAQ.md), docs/validation/HOLDOUT-EXPOSICIONES.md (la fila del día), PROJECT_STATE.md y docs/state/HISTORIA.md (el Archivo de abrir-rama). Lo demás, protegido.
>
> ================ REGLAS DEL PROCESO LARGO ================
>
> 1. Solo la sesión principal escribe en el repo, usa git y lanza make check. Los agentes leen el repo y escriben únicamente en el scratchpad de la sesión; la sesión pasa al repo lo que valga.
> 2. La laptop tiene 16 GB: como mucho 4 agentes a la vez, y ningún agente trabajando mientras corre un make check. La sesión lanza solo los tests de esta rama, salvo en los make check.
> 3. Una guardia no se rodea, tampoco desde un agente (CLAUDE.md, «Una guardia no se rodea»). La negativa se apunta con su comando y se sigue solo la forma que proponga la propia guardia, CLAUDE.md o una skill. Si no la hay, se renuncia a esa pieza, se apunta como «no se pudo» y sigues con las demás.
> 4. Los agentes no ejecutan sus borradores: la sesión los pasa a la rama y lanza pytest, siempre con --tb=line, para que un fallo no imprima líneas de un fichero vetado.
> 5. Cada fase acaba en un commit sellado (W3 y W4, en uno solo: hasta que el guion, el oráculo y los tests estén en verde juntos, no se commitea, y lo escrito se guarda también en el scratchpad), para que un corte de luz, de límite o de Windows pierda como mucho una fase. El informe lleva al día una línea por fase: hecha, a medias o pendiente.
> 6. Las rondas tienen fin: como mucho tres en W4 y tres en W5, o antes si una ronda entera no encuentra nada nuevo.
> 7. Lo que diga un agente no se adopta sin que otro, que no vio su razonamiento, intente tumbarlo con el fichero y la línea delante.
> 8. No hay nadie para contestar. Solo paras del todo si la BASE no cuadra, si ha habido una exposición, si una afirmación de la 0.0 sale FALSA y cambia una decisión, o si el yaml no se puede cumplir. Con cualquier otra duda de las reglas, NO la inventes: si puede cambiar la lectura, el comando se niega a calcular en ese caso, con un mensaje que lo dice; si solo cambia algo que se imprime sin lectura, se elige lo más simple y se declara. Las dos van a la lista de dudas con tu propuesta.
> 9. Esa lista se titula «Dudas para el consultor» durante toda la noche. Solo en el commit de la entrega pasa a «Lo que necesito que decidas», porque el hook de arranque lee ese título como una espera.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. scripts/medir_premisa_costes.py tiene 699 líneas, sale con 0, 2 o 3 (CALCULO, ERROR, NO_CALCULA) y no abre ningún libro antes de que la declaración pase.
> 2. filas_de_los_dias se llama con la ruta, los días naturales del mes, la pestaña, las cabeceras, la declaración de libros.yaml y huso_de_los_dias, y cada fila trae _dia y _orden (medir_premisa_costes.py, leer_mes).
> 3. remuestreo_por_dias (src/botsito/cases/criterio_fidelidad.py) sortea entre todos los días que recibe, con o sin operaciones, y devuelve el percentil y las réplicas descartadas.
> 4. dateEnd ya se lee en scripts/viabilidad_trader.py, y los libros de 2026 la traen.
> 5. firma_huso_corte vive en knowledge/cuentas/ftmo-2step-swing-100k.yaml, y firma_base_perdida_diaria, en ese perfil y en parametros.yaml.
> 6. Los tests cargan los guiones con importlib.util.spec_from_file_location, y el libro inventado se escribe con zipfile (tests/unit/test_medir_premisa_costes.py).
> 7. La guardia no deja lanzar un guion cambiado en la rama, pero sí sus tests con pytest. MÍDELO; no lo des por hecho.
> 8. scripts/README.md (hacia la 135) dice que medir_premisa_costes.py «se ejecuta por primera vez en la rama de entrada de julio de 2024», y esa rama ya no se hace (ADR-0102, punto 3; DEUDA.md).
> Una FALSA que cambie una decisión es PARADA, como manda la skill fase-cero. Una que no la cambie se corrige a favor del repo, y se sigue.
>
> ================ DECISIONES DEL CONSULTOR ================
>
> D1. Guion nuevo, scripts/medir_premisa_nasdaq.py. El del EURUSD no se toca. Cómo se reutilizan sus funciones (importarlas o repetir las pocas que hagan falta) lo decide el panel de W2, sin tocar src/. Ninguna cifra ni texto del criterio dentro: todo sale de los yaml por su clave, como en el anterior. Lo que vive dentro de una frase del yaml (el 5 % de fuera_maximo, el «más de uno» y la lista de causas de meses_que_no_valieron) se extrae con un patrón estricto, y si la frase no casa, el comando para.
>
> D2. LA DECLARACIÓN, un yaml que escribirá la rama de entrada antes de leer filas. Trae todos los meses de la lista ya resueltos, en su orden y sin saltarse ninguno, y al menos:
> - declarado_el, rama y las citas del trader (la de no haber operado ni recorrido el mes, y la de su operativa), cada una con su fuente en el repo, y la cita tiene que estar en ella;
> - por mes, un estado: comprobado, «no válida» o saltado;
> - con «no válida»: qué faltó, los días que llevaba operados y su causa, de la lista cerrada de lectura.meses_que_no_valieron o «otra», que no depende del trader;
> - con saltado: el motivo;
> - con comprobado: libro (ruta absoluta y sha256), pestaña, cabeceras (las de medida_2024 columnas, dateEnd y la del control), número de filas, primer y último día que el trader dice que grabó, los días de lunes a viernes sin ninguna vela y el dataset del que salen, la unidad mínima del precio, el horario declarado con su huso, y si el trader reconoció tarde que ya había visto ese mes;
> - caso_no_previsto_tarde: si hubo que decidir un caso no previsto con cifras de R ya leídas, y cuál;
> - el apalancamiento de US100.cash, o «sin comprobar»;
> - costes_reales, o «sin leer»: por mes, si el historial lo cubre y su spread mediano en puntos del índice; y la comisión.
> La forma exacta la fija el panel y va en el docstring y en el informe, con un ejemplo inventado. La rama de entrada la puede ajustar: el yaml se la deja a ella.
>
> D3. ORDEN. Primero la declaración entera, sin abrir ningún libro. Después los libros. En un error se para sin imprimir ninguna fila, cifra ni recuento del total (en_un_error).
>
> D4. LO QUE CORTA ANTES DE CALCULAR (código 3, diciendo por qué y sin cifras): sin declaración; un mes que pasa de fuera_maximo (dice que hay que declararlo «no válida»); un mes sin terminar, es decir, cuando el último día de remuestreo.por no es el último día de mercado del mes.
>
> D5. LECTURA, en el orden del yaml. Con antes_de_leer, solo N y qué mes toca pedir: el primero de la lista que no esté en la declaración. Con insuficiente, solo N. Con ningún mes comprobado, N es 0 y se aplica lo mismo. Si se calcula, cada forma del spread tiene su esperanza, sus dos percentiles y su lectura; y la lectura final, después de estas rebajas, todas a la vista si coinciden varias:
> - formas distintas: no_concluyente;
> - un «gana» pasa a no_concluyente si falla d) o e) en una forma; si más de un mes cayó por una causa que depende del trader; si incluye un mes que el trader reconoció tarde haber visto; o si hubo un caso no previsto decidido tarde;
> - un «gana» que sobrevive, con costes_reales «sin leer» o sin ningún mes cubierto, es «gana, PROVISIONAL».
> Junto a toda lectura, los meses que no valieron y los saltados, con su causa.
>
> D6. COSTES REALES. Si vienen leídos, lo que el spread mediano pase de condiciones.spread_puntos_del_indice se resta además a las operaciones de ese mes, en las dos formas, con mes_que_el_historial_no_cubre para los que falten. Una comisión distinta de 0 hace que el comando se niegue: cómo se pasa a puntos lo decide la rama que lea ese historial.
>
> D7. LÍMITES DE CUENTA, clave por clave de limites_de_cuenta. Donde el yaml deja sitio, lo conservador:
> - una operación está abierta desde su dateStart hasta que se suma; dos con el mismo dateEnd se suman por el orden del libro, y la segunda cuenta como abierta al sumar la primera;
> - una que cierra justo a las 00:00 estaba abierta a las 00:00 y se suma al día siguiente;
> - las que salen fuera (sin stop o con D igual a 0) no entran en la cuenta, y se dice al lado cuántas son;
> - un dateEnd anterior a su dateStart es un error del libro.
>
> D8. LO QUE SE IMPRIME SIN LECTURA (imprime_sin_lectura), solo cuando se calcula todo:
> - cuántas no cabrían por margen: el riesgo en USD entre D y por la entrada, entre el apalancamiento, mayor que el capital inicial. Con «sin comprobar», se dice y no se calcula;
> - el deslizamiento por operación que dejaría la esperanza en esperanza_minima_r: la esperanza menos ese mínimo, entre la media de 1/D, en cada forma;
> - cuántas quedan fuera del horario declarado; entran igual en todo lo demás;
> - la mediana y los cuartiles de D: la mediana, como en el guion anterior; los cuartiles, por rango inferior, como el percentil de remuestreo_por_dias;
> - el lote fijo (P entre la mediana de D), en las dos formas, con su esperanza y sus percentiles y sin lectura.
>
> D9. NUNCA se imprime el R, el precio, la fecha ni el resultado de una operación o de un día, ni la esperanza o los percentiles de un mes solo; tampoco dentro de un mensaje de error.
>
> Donde D6 y D7 precisan algo que el yaml no dice, lo decide Aleks por escrito al pegar este encargo, antes de que exista ninguna cifra (lectura.caso_no_previsto).
>
> ================ LOS WORKFLOWS ================
>
> W1 · LEER (antes de abrir la rama, solo lectura). Agentes por bloques: la 0.0; el yaml clave por clave; el guion anterior y sus tests; las herencias (Next Action, DEUDA.md; de HISTORIA, solo lo que LECTURA.md permite, encabezados y tramos por línea; «Lo que hereda la rama de entrada» de PREPARACION-JULIO-2024.md, «La orden de cierre y el PASO 1» de ADR-PREMISA-NASDAQ.md). Sale una MATRIZ DE CASOS: una fila por cada situación que el comando puede encontrar, con la clave del yaml que la resuelve y la salida esperada. Cada regla pasa por seis casos: falta, llega tarde, está a medias, es dudosa, se repite, y alguien conoce ya el resultado. Otro agente busca los huecos de la matriz. Lo que ninguna clave resuelve va a «Lo que necesito que decidas».
> Después: abrir-rama, la fila de HOLDOUT del día, y la fase 0 en el informe, titulada «Decisiones de la sesión (sin parada)».
>
> W2 · DISEÑAR. Tres diseños independientes de la forma de la declaración y de la estructura del guion, cada uno sin ver los otros: el más simple, el que más se parece al guion anterior y el que mejor se prueba. Un juez los puntúa contra la matriz y la sesión escribe el elegido en el informe, con lo bueno de los otros dos. Los descartados, en una línea cada uno.
>
> W3 · ESCRIBIR, por separado y sin verse:
> - A escribe el guion, a partir del diseño y del yaml.
> - B escribe el ORÁCULO: una segunda implementación, lo más tonta y directa posible, SOLO a partir del yaml, de D5 a D8 y de la forma de la declaración. No lee el guion ni a A. Va en tests/unit/oraculo_premisa_nasdaq.py, sin funciones de test, y recibe las operaciones ya en memoria.
> - C escribe los tests con cifras calculadas a mano, una por fila de la matriz que se pueda, y con la cuenta a la vista en el test. No lee ni a A ni a B.
>
> W4 · ENFRENTAR. Libros inventados al azar con semilla fija: ganadores, perdedores, en el borde de cada umbral, solapados, en la medianoche, con pocas operaciones, con meses que caen. El guion y el oráculo tienen que dar lo mismo en todo lo que se imprime. Cada diferencia la resuelve el texto del yaml, con su clave; nunca se copia la respuesta del otro para que cuadre. Si el yaml admite las dos, es un caso para el consultor y el comando se niega. En la suite quedan los casos justos para que el fichero de tests tarde menos de 60 segundos; las tandas largas se corren subiendo la constante de semillas del fichero de tests y devolviéndola a su valor antes de estadiar, y su recuento va al informe.
>
> W5 · ATACAR. Agentes con encargos distintos, cada uno intentando romperlo:
> - mutaciones: cambia el texto del guion en una copia en tmp_path cargada con importlib (un signo, un ≥ por un >, un día de más, una rebaja que falta, un orden cambiado). Al menos 30; las que ningún test vea piden un test nuevo. Quedan en la suite las diez que más protegen;
> - fugas: que con cualquier entrada, error incluido, no salga nada de D9;
> - trampas: qué declaración haría pasar por «gana» algo que no lo es;
> - libro roto: columnas que faltan, celdas vacías, textos en lugar de números, comas decimales, filas repetidas, horas raras y el cambio de hora;
> - cifras metidas en el guion que tendrían que salir de un yaml.
> Cada hallazgo lo intenta tumbar otro agente antes de tocar nada.
>
> W6 · CONTRASTAR. Un agente que no participó recorre el yaml clave por clave y dice qué línea del guion y qué test la cumplen. Una clave sin línea o sin test es un hallazgo. Otro hace lo mismo con D1 a D9.
>
> ================ ENTREGA ================
>
> - scripts/README.md: la entrada del guion nuevo, y corregida la frase de medir_premisa_costes.py (0.0, punto 8), que paga su parte de la deuda; DEUDA.md no se toca, y se propone para la orden de cierre.
> - El recuento de funciones de test de PROJECT_STATE.md, en el mismo commit que las añade.
> - El revisor (.claude/agents/revisor.md), en su propia pasada al final y con todo ya commiteado o estadiado, con este alcance: que el guion cumpla el yaml y D1 a D9, que los tests puedan fallar, y que no haya fugas. Lo que bloquea o importa se arregla, y pasa otra vez.
> - make check sellado, push a fix/comando-premisa-nasdaq y la CI de fix/ ACEPTADA. Si pasa la medianoche con la rama abierta, su fila de HOLDOUT del día.
> - El informe: la 0.0, la matriz, el diseño, qué encontró cada workflow (cuántos agentes, rondas, diferencias, mutaciones vivas y muertas), lo que no se pudo, las negativas de la guardia, las desviaciones, «Lo que necesito que decidas» y «Para la orden de cierre».
> - El mensaje final, en menos de 40 líneas y DESPUÉS de la cola, porque cierra el turno: commits, CI, lo que tengo que decidir con tu propuesta y si llegó algo del trader.
>
> Rama lista para revisión, NO cerrada.
>
> ================ EN COLA, solo si lo anterior quedó entregado y sobra noche ================
>
> Diagnóstico SIN RAMA, de solo lectura, en la carpeta NOCHE-2026-12-22-ENTRADA del scratchpad: el terreno de la rama de entrada de julio de 2024 en NAS100. No escribe en el repo, no abre material y no descarga nada; tampoco abre tests/unit/test_guardia_claude.py, knowledge/cases/meses_reservados.yaml ni src/botsito/corpus/libro.py. Si ya existe un diagnóstico NOCHE-2026-12-21 en Desktop\diagnosticos o en el scratchpad, léelo primero y no lo repitas. Cinco terrenos, uno por agente, y otro que los contraste: (1) qué hay que cambiar para que el repo admita USATECHIDXUSD y su escala, con cada sitio y su test; (2) la guardia con 2024-07, 2024-04 y 2024-08, y enero, que hoy da por legible; (3) los pasos de la entrada, de ADR-0039, ADR-0100 §2 «Cómo entra», ADR-0072 y PREMISA-NASDAQ.yaml, en orden y con quién hace cada uno; (4) z1 a z5 de «El revisor del PASO 1», con una propuesta de una frase para que la firme Aleks; (5) cómo se contrasta el vídeo con el libro según cuando_vale, y qué herramienta falta. Un RESUMEN.md de una página al final.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-22 y recibida a las 09:03 de Lima, con la rama entregada en 0d1e8627. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/comando-premisa-nasdaq (2026-12-22), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40q-comando-premisa-nasdaq. Mensaje del merge: «merge trabajo/comando-premisa-nasdaq: el comando que mide el backtest del trader en NAS100 con PREMISA-NASDAQ.yaml, su oráculo y sus tests, con libros inventados».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader (libro, vídeo o capturas que no sean de la configuración), PARADA sin abrirlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega». Comprueba el run 51033061734 (sobre 0d1e8627) y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LAS DUDAS. El comando se cierra como está. DU1 a DU34 y z1 a z5 no se contestan aquí: las contesta el encargo de la rama siguiente, la enmienda única de PREMISA-NASDAQ.yaml, con el comando ajustado en el mismo commit. Hasta que esa rama cierre no se abre ningún libro ni se corre el comando sobre nada real. Dilo así en el informe, debajo de la orden.
>
> 1.3 LAS DOS NEGATIVAS. Apunta el juicio del consultor en el informe, sin cambiar la tabla:
> - 01:17: no fue rodear; `git ls-files --eol` pasó por la guardia.
> - 03:48: a la letra de a), sí es cambiar de herramienta por una que la guardia no mira. No tocó nada protegido; consta como desviación, y el consultor acepta el resultado. En adelante, los ficheros se editan con Edit desde el principio.
>
> 1.4 DOS LECTURAS INDEBIDAS, que se declaran hoy en docs/validation/HOLDOUT-EXPOSICIONES.md, cada una en su fila, y en «Exposiciones» del informe, que hoy dice «Ninguna». Se dice de qué tipo eran las líneas, quién las vio y a qué hora, sin copiarlas; no se vuelve a abrir el fichero para comprobarlo, y lo que no conste se dice.
> - La de tu cola: un agente buscó en docs/state/HISTORIA.md de una forma que LECTURA.md no permite e imprimió unas 17 líneas de pendientes.
> - La de otra sesión, la investigación sin rama NOCHE-2026-12-22-INVESTIGACION (sin escribir en el repo): un agente imprimió una línea de «Fechas fijas» de la hoja de ruta, no la copió y dejó de leer. Lo dice su mensaje final, que Aleks pasó al consultor; su RESUMEN.md está en C:\Users\USER\AppData\Local\Temp\claude\s\176776302473\scratchpad\NOCHE-2026-12-22-INVESTIGACION. Si no puedes leerlo, la fila dice que viene de ese mensaje.
> Si consta que alguna línea nombraba un día reservado o un resultado, primero se declara como exposición y después es PARADA.
>
> 1.5 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11, Estado: «ABIERTA; el comando de la medida, HECHO (`trabajo/comando-premisa-nasdaq`); ahora, la enmienda única del criterio, antes de abrir ningún libro; después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro».
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» solo cambian los puntos (1) y (2), que quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con scripts/medir_premisa_nasdaq.py ajustado en el mismo commit, que contesta DU1 a DU34 (COMANDO-PREMISA-NASDAQ.md) y z1 a z5 (ADR-PREMISA-NASDAQ.md) antes de abrir ningún libro; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR.» Lo demás de F no cambia. El comando pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA (docs/state/DEUDA.md, con el régimen de docs/state/README.md). Aceptadas tus propuestas 1 y 2 de «Para la orden de cierre», y entra una más:
> - No hay ningún programa que saque de un vídeo la lista de sus operaciones ni que la case con el libro según cuando_vale de docs/plan/PREMISA-NASDAQ.yaml; en los libros anteriores se comparó operación por operación, sin programa (VIDEO-JULIO.md y VOZ-ENERO-2024.md). Dueño: la rama de entrada de NAS100 o la de su vídeo.
>
> D. Tu propuesta 5, «Para la rama de entrada», va al registro de HISTORIA y la hereda esa rama.
>
> E. ERRORES-RECURRENTES. Los del revisor, más estos del consultor, que el revisor no vio:
> - importa: el criterio se fijó por sha256 sin el orden de los días en el sorteo, sin la conversión de una comisión y sin decir qué son dos filas iguales o una orden sin llenar; salieron al programarlo. Lección: antes de fijar un criterio, escribir o esbozar el programa que lo aplica.
> - menor: el encargo pidió tres estados por mes (D2) y el yaml admite dos (DU7), y dejó la comisión para después de leer, cuando ya contaría como caso no previsto tardío (DU2).
> De la sesión, menor: varias negativas sin hora ni letra, una edición por otra herramienta tras una negativa (03:48) y la lectura de HISTORIA de la cola.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.
