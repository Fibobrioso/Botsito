# Encargo · trabajo/huso-libro-nas100

Dado por Aleks (consultor) el 2026-12-23, recibido a las 12:23 de Lima (`date`). Copiado tal cual.

> ultracode
>
> Modelo: Opus · Esfuerzo: alto, con un workflow
>
> ENCARGO DE RAMA del consultor, pasado por su auditor independiente (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/huso-libro-nas100. Tag previsto al cerrar: stable/F40t-huso-libro-nas100 (no se crea en esta rama). Nunca cierres. Nadie contesta mientras corre: lo que no esté aquí se resuelve con la opción más prudente, se marca «PROVISIONAL, lo contesta el consultor en la revisión» y se sigue. Solo paran la rama las PARADAS escritas abajo.
>
> OBJETIVO: que el día que llegue el libro de julio solo haya que lanzar programas ya probados. Tres cosas: el huso con que se lee un libro de NAS100, con su ADR y sus cifras fijadas antes de ver ninguno; el símbolo del Nasdaq, que hoy no cabe en el código; y las dos comprobaciones con velas que pide PREMISA-NASDAQ-FRASES.md, F8, y la declaración del comando (los precios del libro contra las velas del mes, y los días sin velas).
>
> QUÉ NO CAMBIA: docs/plan/PREMISA-NASDAQ.yaml, scripts/medir_premisa_nasdaq.py, su oráculo y sus tests; knowledge/corpus/criterio_huso.yaml y lo que scripts/huso_por_velas.py da para el EURUSD; ningún parámetro ni regla de la spec; la guardia. No se abre ni se busca nada del trader en NAS100, ni se baja ninguna vela de 2024: eso es de la rama de entrada. Si llega un libro o un vídeo, no lo abras, no lo listes y dilo.
>
> BASE (si no cuadra, PARADA): main y origin/main en el mismo sha, con stable/F40s-enmienda-premisa-nasdaq cerrado; árbol limpio; ninguna otra rama trabajo/* abierta.
>
> MATERIAL DE PARTIDA, en C:\Users\USER\Desktop\diagnosticos (la carpeta o su .zip, extraído en tu scratchpad). ENS es DIA-2026-12-22-ENSAYO: T5.md, borradores/T5-ADR-tolerancia-nas100-BORRADOR.md, ensayo/t5/huso/ (el guion y su criterio), ensayo/t5/ataque_t5.py y las velas públicas de marzo y julio de 2023 en ensayo/t5/salida/velas/. NOC es NOCHE-2026-12-22-ENTRADA: 1-SIMBOLO.md y 3-PASOS.md. Son diagnósticos: lo que uses se vuelve a mirar en su fuente. Si falta ENS, PARADA.
>
> LECTURA: docs/runbooks/LECTURA.md, para ti y para cada agente, sin vetos levantados. src/botsito/corpus/libro.py sigue cerrado: del lector se usa lo que ya usan scripts/huso_por_velas.py y scripts/medir_premisa_nasdaq.py, y cómo trata una celda vacía se comprueba con un libro inventado, sin leer su código.
>
> CONTRATO: riesgo alto. rutas_permitidas: docs/adr/0104-* (nuevo), docs/adr/0039-* (solo una NOTA), docs/adr/README.md, knowledge/corpus/criterio_huso_nas100.yaml (nuevo), src/botsito/data/dataset.py y src/botsito/data/ticks.py (solo el patrón del símbolo), src/botsito/corpus/huso.py (nuevo), scripts/huso_por_velas.py, scripts/huso_nas100.py (nuevo), scripts/velas_nas100.py (nuevo), scripts/README.md, los tests de todo eso (nuevos, y tests/unit/test_huso_por_velas.py, test_dataset.py, test_ticks.py), data/manifests/README.md, docs/plan/PREMISA-NASDAQ-FRASES.md (solo una nota debajo de F8), docs/state/DEUDA.md, docs/validation/HOLDOUT-EXPOSICIONES.md (la fila del día), el encargo, contrato.yaml, el informe y sus anexos (docs/validation/HUSO-LIBRO-NAS100*; ahí van la matriz de D6 y las tablas de D2), PROJECT_STATE.md y docs/state/HISTORIA.md (el Archivo de abrir-rama y la deuda pagada, literal). Si un test exige otra ruta, se añade y se declara.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. El patrón del símbolo de src/botsito/data/dataset.py y el de ticks.py admiten de 3 a 12 caracteres, y USATECHIDXUSD tiene 13.
> 2. scripts/huso_por_velas.py lee cinco claves exactas de criterio_huso.yaml, mide solo días dev de repartos commiteados y añade src/ a sys.path dentro de sus funciones.
> 3. La guardia deja importar huso_por_velas mientras sea idéntico al de main; lo niega, por eso último, en cuanto la rama lo cambia o si la copia está fuera del repo. MÍDELO sin tocar la guardia. Salga lo que salga, D3 no cambia y no es PARADA.
> 4. ADR-0104 está libre.
> 5. En ENS/T5.md, con 2 puntos de tolerancia, el huso equivocado mete en su vela del 9 al 23 % de las entradas de media, según la franja, y como mucho el 29 % en la peor hora.
> 6. En los libros del EURUSD ya medidos, el huso bueno metió el 100 %, el 95 % (36 de 38), el 100 % y, en el de enero de 2024, que lleva costes, el 93,5 % (87 de 93).
> 7. Con una tasa del 93,5 %, exigir el 90 % deja sin concluir cerca de 14 de cada 100 libros de 20 filas, 10 de 50 filas y 6 de 100 filas; exigir el 80 %, menos de 1 en los tres casos. Es la cuenta de una binomial.
> 8. docs/plan/PREMISA-NASDAQ.yaml, si_el_comando_para, admite una sola exportación más por mes, y si no arregla el error el mes es no válida.
> Una FALSA que deje sin sentido D1 o D4 es PARADA. Las demás se corrigen a favor del repo y se sigue.
>
> ================ DECISIONES ================
>
> D1. LA REGLA DEL HUSO, en ADR-0104 y en knowledge/corpus/criterio_huso_nas100.yaml. Se parte del borrador de ENS, punto por punto, con estos cambios:
>  a) *Decide el 80 %, y no el 90 %.* Un huso se declara si mete en su vela el 80 % o más de las entradas y el otro el 50 % o menos. El 90 % es de ADR-0039 §5 y sigue para el EURUSD. Aquí tumbaría meses buenos por ruido (0.0.7): con cuatro meses y una tasa del 93,5 %, se perdería al menos uno entre 22 y 45 de cada 100 veces, según las filas, y otra exportación no lo arregla. El huso equivocado se queda lejos del 80 %. Se decide ahora, sin ningún libro delante, y no se vuelve a mover.
>  b) *Una orden sin llenar* se reconoce por avgClosePrice vacía o igual a 0, y no por dateEnd. El yaml de la premisa mira la salida y además el resultado en USD, que aquí no se lee; por eso esta regla quita también una posición que siga abierta, a propósito, y el recuento puede no ser el de filas_sin_llenar de la declaración. De esa columna solo se mira eso, y no se imprime.
>  c) *El diagnóstico se imprime siempre*, también cuando se declara. Si el huso declarado queda entre el 80 y el 90 %, o si con un minuto de más o de menos su tasa sale más alta, se declara igual, pero el informe de la rama de entrada lo dice: puede ser un minuto movido, un spread distinto o velas que no casan, y eso hay que saberlo al comprobar el vídeo.
>  d) Lo demás del borrador se queda: 2 puntos del índice, solo UTC y Europe/Madrid, 20 filas como mínimo, negarse si la distancia entre los dos husos cambia dentro del mes, los dos controles, la tabla de qué se hace si no concluye y que solo se impriman recuentos y tasas. Donde el borrador dice 90 % como umbral de decisión (puntos 1 y 7, las dos filas de la tabla, el diagnóstico, el «Impacto» y los comentarios del yaml) va 80 %, y donde dice «sin tocar» se dice que el 90 % baja a 80 % y por qué; las medidas de ENS hechas con el 90 % se citan como tales. El tope de filas sin vela del control b) sigue siendo una de cada diez, con su propia clave en el yaml: el guion de ENS lo toma de umbral_decide, y eso se cambia.
>
> D2. LA SIMULACIÓN, antes de escribir el ADR. Con las velas de 2023 de ENS y libros inventados, en el scratchpad: la regla del 80 % y la del 90 %, con el huso bueno metiendo el 100, el 95, el 93,5 y el 90 % de las entradas; 20, 50 y 100 filas; de día, de noche y de noche en tres ratos; libros escritos en UTC, en Madrid, en Nueva York, en UTC+1 y en UTC+3 fijos; el instante movido un minuto; y los precios barajados. 1.000 libros por caso o más. Al ADR van las dos reglas, una al lado de la otra. Se simula sin el control b), que es el peor caso, y se dice. Es un falso todo libro que se declare en un huso en que no está escrito; los de Nueva York, UTC+1 y UTC+3 lo son siempre que se declaren. Un barajado que se declare en su propio huso se cuenta aparte. El caso que dé algún falso se repite con 10.000 libros. PARADA solo de D1 y D3 si con el 80 % los falsos de julio de 2023 pasan de 1 de cada 1.000 en el total, o de 5 de cada 1.000 en un caso repetido; D4 y D5 se terminan igual. En marzo, con el cambio de hora por dentro, solo se informa. No se prueba ningún otro umbral.
>
> D3. EL PROGRAMA, scripts/huso_nas100.py. Lo común con huso_por_velas.py (los tipos, comparables, medir, decidir, minuto) pasa a src/botsito/corpus/huso.py, que no importa data ni cases y no lleva ninguna cifra ni huso; dias_dev se queda en el guion. Los dos guiones lo importan arriba, y de huso_por_velas.py salen los cuatro sys.path.insert: con uno solo, la guardia lo niega. El test que vigila que el guion no lleve cifras se extiende al módulo. huso_por_velas.py tiene que dar lo mismo que antes: lo dicen sus tests, sin cambiar lo que comprueban, y un control de verdad, medir con él antes y después del cambio el libro del EURUSD de abril de 2026, ya declarado (su salida de entonces: docs/validation/HUSO-POR-VELAS-CONTROL-ABRIL.txt), con --salida fuera del repo. Antes del cambio pasa por la puerta que ya tiene en la guardia; después la guardia lee el guion entero y también debería pasar; y comparar las dos salidas byte a byte. Si la guardia lo niega, se renuncia y se dice. huso_nas100.py lee las cifras de su yaml, con sus claves exactas; pide el libro, el mes, el formato, el precio_por_punto y un solo dataset de velas, que tiene que empezar el día UTC anterior al mes (si no, para); usa todos los días del mes, porque en NAS100 no hay reparto; el spread del control b) lo lee de docs/plan/PREMISA-NASDAQ.yaml; y no escribe en libros.yaml.
>
> D4. EL SÍMBOLO. El patrón de dataset.py y el de ticks.py admiten hasta 16 caracteres. Tests del borde (16 sí, 17 no) y de congelar y cargar un manifiesto con USATECHIDXUSD, con datos inventados. Los manifiestos que hay siguen valiendo sin tocarlos. En data/manifests/README.md, una línea: el símbolo admite de 3 a 16 caracteres.
>
> D5. scripts/velas_nas100.py, con tres órdenes, cada una con su salida corta:
>  a) escala: con el .bi5 de un día y antes de congelar ningún manifiesto. Lee el de una carpeta que se le da y, si no está y se le pide con --bajar, lo baja con descarga_http y con_cache de src/botsito/data/dukascopy.py, sin escribir manifiesto. En esta rama la bajada se prueba con una descarga inventada, sin red. Dice qué potencia de diez pone la mediana del precio entre 10.000 y 40.000, el nivel del Nasdaq 100 en 2024. Si no hay una sola, para. La escala que salga la usa la rama de entrada: aquí no se fija.
>  b) dias-sin-velas: de un dataset, los días de lunes a viernes, en el huso_operativa del registro, que no tienen ninguna vela: es la lista que pide la declaración de medir_premisa_nasdaq.py, en AAAA-MM-DD y en orden. Marca aparte los que el manifiesto da por ausentes, que pueden ser de la descarga y no del mercado, y se comprueban antes de declararlos. Para si el dataset no cubre el mes entero.
>  c) precios: las reglas de F8, con el libro ya declarado en libros.yaml, su precio_por_punto y el dataset. Lee dateStart, entryPrice, initialSL, avgClosePrice y dateEnd (este, solo para saber si la salida es del mismo mes), y nunca el resultado en USD. Las velas del mes son las de sus días en huso_operativa, aunque el dataset empiece antes. Las filas sin llenar de D1b quedan fuera y contadas; una fila sin stop inicial no entra en la regla del stop. Dice sí o no; si es no, dice además cuál de las tres reglas falla (entrada, salida, stop) y en cuántas filas. Eso es más que el «solo sí o no» de F8, y lo aprueba Aleks al pegar este encargo. Nunca un precio, una fecha ni un número de fila.
>  Las tres se prueban con velas y libros inventados; a) y b), además, con las velas públicas de 2023.
>
> D6. LOS CASOS, ANTES QUE LOS PROGRAMAS. Un agente que no escribe código recorre D1, D3 y D5 y escribe la matriz con la salida que toca: cada causa de no concluir, los bordes (19 y 20 filas, 80 % y 50 % justos, la entrada justo en el límite de la vela), filas repetidas, sin llenar o de otro día según el huso, un mes sin alguna vela, un libro vacío, un precio en otra escala, un stop a cien veces su distancia. Los programas y los tests la cumplen; lo que las reglas no contesten es un hueco, se cierra con la frase más corta, PROVISIONAL, y va arriba del informe. Después, otro agente rompe a propósito cada regla nueva, una mutación por regla: la que sobreviva pide un test. Una ronda y su repaso.
>
> D7. TEXTOS. ADR-0104 con sus ocho secciones, la NOTA en ADR-0039 §5 («para los libros de NAS100, las cifras y los controles son los de ADR-0104») y la fila del índice. Una nota debajo de F8: el ADR del huso ya existe y es el 0104; velas_nas100.py precios dice también qué regla falla y en cuántas filas; y las sin llenar no entran. DEUDA.md: salen la del símbolo y la del huso, que esta rama paga. Y en el informe, EL RECORRIDO DE LA RAMA DE ENTRADA para todo lo que se hace con velas y con el libro, en orden, con la orden exacta de cada paso, quién la lanza y qué la para: en este orden: la escala con un día; congelar las velas desde el día anterior al mes (en julio, 2024-06-30), con un nombre que no empiece por eurusd-m1-; los días sin velas; añadir el mes a MESES_LEGIBLES_NAS100, con el libro en «Backtest NAS100 <mes> <año>»; el control a) con el libro de abril; el huso; la entrada en libros.yaml; y los precios. Se dice qué pasos se pueden repetir y cuáles no: una escala mal congelada no se corrige con el mismo nombre. Cada orden se ensaya con datos inventados, y se dice cuál no se pudo ensayar.
>
> ================ RECORRIDO ================
>
> 1. BASE, abrir-rama con este encargo entero y la fila de exposición del día.
> 2. 0.0 y el auditor del encargo, en una sola pasada.
> 3. D2 y D6 a la vez, con agentes distintos; después D3, D4 y D5; las mutaciones; D7.
> 4. make check y commits con sentido: el símbolo, el módulo común con el guion viejo, y lo nuevo con su ADR.
> 5. Informe, y el revisor: primero las reglas y el código, después los textos. Una pasada sobre los arreglos; otra más, solo si cambió una regla o el código.
> 6. Push de la rama como fix/huso-libro-nas100 para la CI de Linux. Solo se acepta el fallo de siempre, test_state_check_ok_on_real_repo.
> Como mucho 3 agentes a la vez, y ninguno trabajando mientras corre un make check.
>
> EL INFORME empieza por una página: qué queda decidido, los huecos PROVISIONALES con su alternativa, las desviaciones y qué tiene que decidir quién. Las negativas de la guardia, con su hora; ninguna se rodea.
>
> FRASE FINAL: «Rama lista para revisión, NO cerrada.», con el sha y el run de la CI. Si la rama se quedó en una PARADA, dilo en su lugar.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-23 y recibida a las 18:28 de Lima, con la rama entregada en 4ec06071. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/huso-libro-nas100 (2026-12-23), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40t-huso-libro-nas100. Mensaje del merge: «merge trabajo/huso-libro-nas100: el huso de un libro de NAS100 se mide por velas y decide el 80 % (ADR-0104), con sus programas probados con datos inventados».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA. No uses ninguna herramienta mcp__. Puede haber otra sesión con un diagnóstico sin rama en esta misma carpeta: no commitea ni lanza make check mientras corre el tuyo; si ves en el árbol algo que no es tuyo, PARADA.
>
> NO CAMBIA NADA QUE SE EJECUTE: ni guiones, ni src/, ni tests, ni knowledge/corpus/criterio_huso_nas100.yaml. docs/plan/PREMISA-NASDAQ.yaml sigue con sha256 f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el run 51446996280 es de 4ec06071 y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si trae otro fallo que test_state_check_ok_on_real_repo, PARADA.
>
> 1.2 LOS HUECOS, G1 a G19: aceptados los diecinueve, como quedaron. Dejan de ser PROVISIONALES. G1 se queda en lo estricto: si tumba un libro bueno de noche, lo decide Aleks, y eso es mejor que declarar un huso que la prueba no distingue. G14 se queda como límite dicho, sin frase nueva. En ADR-0104 se quita la palabra PROVISIONAL de sus dos sitios (el control b del punto 6 y la última fila de la tabla del punto 7), con el paréntesis que la acompaña, y en la cabecera «lo marcado PROVISIONAL lo cerró la sesión y lo contesta el consultor en la revisión» pasa a «la forma de inventar el libro del control b) y la última fila de la tabla del punto 7 las cerró la sesión, y el consultor las aceptó el 2026-12-23». La matriz y la primera página del informe no se tocan: lo dice esta sección.
>
> 1.3 EL ORDEN DEL RECORRIDO: se queda el de §9, con la guardia en el cuarto paso. Como ADR-0100 §2 la pone lo primero y un encargo no cambia un ADR, va un recuadro nuevo en ADR-0100, debajo del último de «Cómo entra» y antes de «### 3.»:
> > **RECUADRO de ADR-0104 (2026-12-23, `trabajo/huso-libro-nas100`; el cuerpo y los recuadros anteriores no se tocan).** Decisión de Aleks, propuesta por el consultor. En NAS100, la rama de entrada de cada mes abre su mes en la guardia justo antes de que Aleks copie el libro, y no lo primero: antes se bajan y se comprueban las velas, que no tocan ningún libro, y así el mes sigue cerrado hasta que hace falta. El recorrido es el de `docs/validation/HUSO-LIBRO-NAS100.md`, §9. Lo demás de «Cómo entra» no cambia.
> En ADR-0104, «Impacto», una línea: «Un recuadro en ADR-0100 §2, con el orden de la rama de entrada en NAS100.»
> El contrato se amplía en este mismo commit con docs/adr/0100-*, solo para ese recuadro. En docs/adr/README.md, la fila de ADR-0100 gana, antes del paréntesis final, «; recuadro en §2, por ADR-0104: en NAS100, la guardia se abre justo antes de copiar el libro»; el comentario de esa ruta en el contrato pasa a «las filas del 0104 y del 0100».
> Dos avisos para quien haga el paso 2 de §9, que quedan dichos aquí: el manifiesto se commitea con `Fuente: ADR-0005`, y antes de bajar velas nuevas se mira el heredado 9 de PROJECT_STATE.md (`kit build`).
>
> 1.4 precio_por_punto: sí, se lanza con 1, apuntado antes del paso 6, y no se prueban valores hasta que uno salga. Si sale `ninguno_llega`, se mira si está mal, como manda ADR-0104, punto 7: solo se cambia si la unidad del precio se comprueba por otra vía, y se dice en el informe. No se pide la comprobación de b3: con 1 y la escala del paso 1, sin retocar una para que case la otra, no hace falta.
>
> 1.5 LOS DECIMALES. Si el comando de la premisa para solo por cómo guarda el fichero los decimales, manda `si_el_comando_para.primero`: lo que está mal es nuestra lectura, se corrige a la vista y no gasta la otra exportación. Pero la regla para leer un número así no se inventa con el libro delante: se escribe y se prueba con números inventados en la rama corta que va antes de la de julio (B, abajo). En esta no se toca nada.
>
> 1.6 DESVIACIONES: aceptadas las siete. NEGATIVAS: ninguna rodeó un control sobre material protegido.
>
> 1.7 DOS COSAS DE FUERA, para que consten en esta sección y nada más: la línea de DEUDA de los costes de US100.cash, que amplió trabajo/enmienda-premisa-nasdaq y su cierre pidió dar por buena, vale como está. Y en un diagnóstico sin rama de hoy, un agente vio los títulos de las dos secciones vetadas de HOJA-DE-RUTA.md, sin su texto: no lleva fila, porque LECTURA.md ya nombra esos títulos.
>
> 1.8 Un solo commit sellado. No cambia nada que se ejecute, así que la orden no pide otro run. Si ya no es 2026-12-23, el commit lleva también la fila de HOLDOUT del día (RITUAL.md). Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11.
> - «Refs»: añade ID:ADR-0104.
> - «Estado»: a los HECHOS se añade «el huso con que se lee el libro y las comprobaciones con velas (`trabajo/huso-libro-nas100`)». Y «Ahora, el huso con que se lee el libro, con su ADR: sin él no se abre ninguno. Después, la rama de entrada de julio» pasa a «Ahora, una rama corta con lo que tiene que estar cerrado antes de abrir julio. Después, la rama de entrada de julio». «cuando estén la declaración del trader, su operativa y el libro» pasa a «cuando estén el libro, el vídeo y el escrito de la entrega». Lo demás no cambia.
>
> B. NEXT ACTION, F. Los puntos (1) y (2) quedan así: «(1) una rama corta antes de abrir julio: cerrar a las sesiones el Google Drive, el Gmail y los demás conectores, que la guardia no mira; las frases que firme Aleks antes de abrir el libro, entre ellas la parte de F5 del salto de una hora; y cómo se lee un número que el fichero guarda con ruido en los decimales, probado con números inventados; (2) la rama de entrada de julio de 2024 en NAS100, con el recorrido de HUSO-LIBRO-NAS100.md, §9, cuando Aleks tenga el libro y el vídeo, SIN ABRIR, y el escrito de la entrega; lo que se apunta del vídeo se cierra con su sha256 antes de abrir el libro (PREMISA-NASDAQ-FRASES.md, F11 y F15). La declaración de los cuatro meses y la operativa las tiene por escrito desde el 2026-12-23, salvo si el trader cierra por partes.» «Su primer commit abre solo julio…» sale, por 1.3. Lo demás de F no cambia. El huso pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA, dos líneas nuevas: (1) la guardia no mira las herramientas de los conectores (mcp__), y en las sesiones aparecen las que leen el Google Drive y el Gmail de Aleks: un libro que llegara por ahí se podría abrir sin que nada lo parase; no consta que haya pasado (HUSO-LIBRO-NAS100.md, «Respuesta del consultor a la entrega»). Dueño: la rama corta de antes de julio. (2) el comentario de scripts/contrato_rama.py sobre su sys.path.insert dice «lo mismo que huso_por_velas.py», que ya no lo tiene (HUSO-LIBRO-NAS100.md, §11). Dueño: la próxima rama que toque ese guion.
>
> D. El registro de HISTORIA dice que lo que hereda la rama de entrada está en HUSO-LIBRO-NAS100.md, §9 («Antes del paso 5 tienen que estar»), y en DEUDA.
>
> E. ERRORES-RECURRENTES. Los del revisor y el tuyo de §11, más estos, que son errores del consultor y los vio tu auditor:
> - importa: el encargo puso el recorrido de la rama de entrada en un orden distinto del de ADR-0100 §2 sin decirlo. Lección: el orden de pasos de un encargo también se contrasta con el ADR de la pieza.
> - menor: el encargo no dijo nada de la pestaña del libro, que ya había parado el lector dos veces en enero de 2024. Lección: antes de encargar un programa que lee algo, leer el informe de la última vez que se leyó.
> - menor: el recorrido del encargo se saltaba pasos que otros papeles piden antes de abrir el libro (las dos fechas que lee Aleks, `vistos.yaml`, F11, F12 y F15). Lección: un recorrido se contrasta con todo lo que dice «antes de abrir el libro».
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.
