# Encargo · trabajo/enmienda-respuestas-nasdaq

Dado por Aleks (consultor) el 2026-12-25, recibido hacia las 01:57 de Lima (`date`, 01:58:37 en la
primera orden). Copiado tal cual, sacado por un guion del mensaje de la sesión. El ADR que
nombra lo creó el commit de la enmienda.

> Modelo: Opus · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor, pasado por cuatro auditorías independientes (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/enmienda-respuestas-nasdaq. Tag previsto al cerrar: stable/F40v-enmienda-respuestas-nasdaq (no se crea en esta rama). Nunca cierres.
>
> OBJETIVO: escribir en la regla fija de la premisa, antes de que nadie abra ningún libro ni ningún vídeo del trader en NAS100, lo que Aleks contestó el 2026-12-24 y el 2026-12-25. Es la cuarta enmienda de docs/plan/PREMISA-NASDAQ.yaml, con ADR-0105, y los cambios de las frases.
>
> QUÉ NO CAMBIA: los meses, los porcentajes, las tolerancias, los costes mínimos, el remuestreo, el freno, la lectura y los límites de cuenta: ninguna cifra. src/, knowledge/, config/ y MESES_LEGIBLES_NAS100, tampoco. scripts/medir_premisa_nasdaq.py cambia solo en la huella de la regla. Si llega algo del trader, no lo abras, no lo listes y dilo.
>
> BASE (si no cuadra, para y dilo): main y origin/main con dd396785 (stable/F40u-conectores-y-decimales, cuyo merge es c0b895eb), su CI en verde, árbol limpio y ninguna otra rama. PREMISA-NASDAQ.yaml, sha256 f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
>
> LECTURA: docs/runbooks/LECTURA.md, para ti y para cada agente. Ningún veto levantado. De docs/plan/HOJA-DE-RUTA.md, solo tramos por número de línea.
>
> AL LADO puede haber dos sesiones sin rama. El turno de ejecución (C:\Users\USER\Desktop\diagnosticos\TURNO-EJECUCION) se coge con mkdir antes de cada make check o tanda larga, y se suelta con rmdir. Si está cogido, se espera.
>
> CÓMO SE GUARDA: una fase no es un commit. En esta rama van la apertura, la fase 0, el commit de la enmienda y la entrega, y el que pida una PARADA.
>
> CONTRATO: riesgo alto, tramo R4. rutas_permitidas: docs/plan/PREMISA-NASDAQ.yaml, docs/plan/PREMISA-NASDAQ-FRASES.md, docs/plan/README.md, docs/plan/HOJA-DE-RUTA.md, docs/adr/0105-*.md, docs/adr/0102-*.md, docs/adr/0103-*.md, docs/adr/README.md, scripts/medir_premisa_nasdaq.py, scripts/README.md, tests/unit/test_premisa_nasdaq.py, docs/validation/ENMIENDA-PREMISA-NASDAQ.md, docs/validation/ENMIENDA-RESPUESTAS-NASDAQ.md, docs/validation/HOLDOUT-EXPOSICIONES.md, docs/state/DEUDA.md, docs/state/HISTORIA.md, PROJECT_STATE.md, docs/runbooks/ERRORES-RECURRENTES.md y el encargo.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. La huella de la regla está en dos sitios que se ejecutan: scripts/medir_premisa_nasdaq.py (REGLAS) y tests/unit/test_premisa_nasdaq.py (SHA256).
> 2. Aplicado el ANEXO A al yaml de main, su sha256 es f42848bc7a500395e8afa21fad63964ed88d4b2e01b517c8f94aa16e5b292885. Los finales de línea son LF.
> 3. Con esas dos huellas cambiadas y nada más, test_premisa_nasdaq.py y test_medir_premisa_nasdaq.py pasan enteros. El consultor los pasó en Linux, sobre dd396785. La matriz no la pasó.
> 4. Las tres enmiendas anteriores están en 3dd0ff3a, 6556d0e6 y 2f789e72; la primera versión, en 731a3ddf.
> 5. Ninguna frase del ANEXO A cambia una cifra ni una clave que lea el comando.
> 6. medidas.misma_apuesta decía «su resultado en USD la suma», que no usaba ninguna regla (DEUDA.md:142); el dueño de esa deuda es la rama que enmiende el yaml, o sea, esta.
> 7. No existe todavía ningún ADR-0105.
> Una FALSA que cambie una decisión es PARADA.
>
> ================ DECISIONES ================
>
> D1. EL YAML. Antes de cambiar la huella, relee scripts/medir_premisa_nasdaq.py entero con el yaml nuevo, como piden sus líneas 210 y 211 y scripts/README.md, y di en el informe qué regla no cumple todavía. Después, el ANEXO A tal cual, y las dos huellas, en un solo commit con ADR-0105, los recuadros y las frases. El sha tiene que ser el de la afirmación 2. Si no sale, busca el byte; no lo «arregles» cambiando la huella.
>
> D2. LAS FRASES, con el ANEXO B tal cual: sustituye el párrafo «Qué son», F3, F5, F11, F13 y F14; quita la nota PENDIENTE del salto, que está detrás de F5; y añade F18 delante de «## Sobre el libro» y F17 al final. Puedes repartir las líneas de otra forma, sin cambiar una palabra.
>
> D3. ADR-0105, «Las respuestas de Aleks sobre el vídeo y el libro entran en la regla antes de abrir nada». Lo redactas tú, sin añadir ninguna regla. Lleva:
> a) Qué se preguntó y qué contestó Aleks, en una tabla (ANEXO C), y dónde queda cada respuesta.
> b) LO QUE SE SABÍA AL DECIDIR, sin adornos:
>    - Julio está en marcha y nadie del proyecto ha abierto su libro ni sus vídeos.
>    - El trader ya había dicho por escrito, el 23-dic, que en julio volvió atrás en el replay para repetir órdenes rechazadas con el lote corregido, sin decir cuántas ni qué días. Las respuestas sobre volver atrás se dieron sabiéndolo.
>    - Aleks contestó sin que se le dijera qué cambia con cada respuesta, salvo lo que sigue, y declaró que no había visto nada. El 23-dic el consultor ya le había hablado de los días sin vídeo y de la repetida, con su opinión, que retiró. El 24-dic Aleks escribió «Soy partidario de aumentar e incrementar el mayor numero posible de muestras para construcción»; el consultor le aclaró que estos meses miden y no construyen, le pidió que releyera, y contestó «mantengo todo». A una de las preguntas de las 20:14, la de «otra vuelta», contestó sabiendo qué le pasaría a julio con cada opción, porque el consultor se lo había dicho antes por error.
>    - El consultor sí sabe hacia dónde mueve cada respuesta. Por eso las dos que Aleks le dejó (cambio-de-lector y apuesta-a-medias) no las eligió: aplicó la letra de la regla.
> c) LO QUE AÑADE EL CONSULTOR y nadie preguntó, que Aleks aprueba al pegar este encargo (ANEXO D).
> d) Qué alternativas se descartaron: las otras opciones de cada pregunta, sin decir qué habrían cambiado.
> e) Estado ACTIVE, y qué enmienda: ADR-0102, punto 5, y lo que ADR-0103 dice de F1 a F16.
>
> D4. LO QUE LO CITA. Cuarto recuadro en ADR-0102; nota en ADR-0103 donde nombra F1 a F16; filas 0102, 0103 y 0105 del índice; docs/plan/README.md y scripts/README.md, donde dicen «ADR-0102 y ADR-0103»; un recuadro en ENMIENDA-PREMISA-NASDAQ.md (la huella y la parte de F5 que quedó pendiente); y R4.11 de la hoja de ruta: solo sus Refs; el Estado va en «Para la orden de cierre». tests/unit/test_premisa_nasdaq.py: el docstring (cuatro veces) y REGLAS_NUEVAS, con una frase por cada cambio del ANEXO A.
>
> D5. DEUDA.md. Se paga la 142. La 140 se queda, puesta al día: el trader contestó el 24-dic que por ahora no cierra por partes y que solo tiene abierta una idea por sesión; falta si alguna vez tiene dos órdenes a la vez y qué riesgo lleva la que repite. A la 120 se le añade: restar la comisión sin historial (costes_reales.cuando_se_leen) hay que programarlo en el comando; hoy no lo hace, ni en el freno ni en la lectura, y tampoco resta la comisión de cada fila en en_dolares. Y a la 124 se le añade: ese programa tiene que cumplir ADR-0105 antes de entrar al repo; dueño, su rama.
>
> D6. LO QUE NO SE HACE AQUÍ: ningún programa. Ni el del vídeo, ni el de los costes, ni la comisión sin historial.
>
> ================ RECORRIDO ================
>
> 1. BASE, abrir-rama con este encargo copiado entero, y la fila de hoy en HOLDOUT-EXPOSICIONES.md, mirada solo con git diff -U0.
> 2. auditor-encargo y 0.0, al informe. Y un agente que no ha visto nada más lee el yaml nuevo entero y las frases, y busca dos sitios que se contradigan, o una frase que dos personas aplicarían distinto. Lo que encuentre es PARADA solo si cambia qué mes vale; si no, va al informe con tu propuesta. No corriges el texto por tu cuenta. Si hay PARADA, describe el caso y las opciones, sin decir qué mes salva o tumba cada una: Aleks las contesta sin saberlo.
> 3. D1 a D4, en un commit. Es un criterio antes que cualquier programa: make check con el turno cogido.
> 4. D5 y el informe, docs/validation/ENMIENDA-RESPUESTAS-NASDAQ.md: la 0.0, qué cambió línea a línea, qué tests se vieron fallar antes de cambiar las huellas, el agente del paso 2, las negativas con su hora, y «Lo que necesito que decidas», con tu propuesta. En «Exposiciones», además de lo tuyo: el diagnóstico sin rama DIA-2026-12-24-DEUDAS vio, al leer ficheros permitidos por LECTURA.md, fechas de un mes con días reservados y las dos frases que marcan un tramo no citable de v6; no copió nada, y el consultor decide que no es una exposición. En «Para la orden de cierre», el texto propuesto de la Next Action, F, y del Estado de R4.11: hechas las dos ramas cortas; después, el programa del vídeo contra el libro, los costes de US100.cash y la entrada de julio; y sale de F la salvedad «salvo si el trader cierra por partes», porque lo que queda de eso lo dice la deuda 140.
> 5. Todo estadiado, y el revisor, antes del commit de la entrega, sobre git diff --cached main, sin HOLDOUT-EXPOSICIONES.md. Alcances: que cada respuesta del ANEXO C diga lo mismo en el yaml o en las frases; que nada de lo añadido falte en el ANEXO D; que ninguna cifra haya cambiado; que ADR-0105 no diga hacia dónde mueve ninguna respuesta; y que no quede en docs/plan, docs/adr ni scripts ningún texto vivo con la regla vieja. Su informe se pega.
> 6. make check, el commit de la entrega, y la CI de Linux por fix/enmienda-respuestas-nasdaq. Vale solo con el fallo conocido test_state_check_ok_on_real_repo. El número del run va en el mensaje final.
> Este orden, del 4 al 6, manda sobre el de la skill entregar-rama, y se declara como desviación pedida por el consultor.
>
> Acaba con «Rama lista para revisión, NO cerrada» y, en cinco líneas, qué cambia para Aleks, sin decirle hacia dónde mueve cada respuesta.
>
> ================ ANEXO A · EL YAML ================
> Los números de línea son los de main. Cada bloque sustituye entero a lo que nombra.
>
> --- main, líneas 3 a 5, pasa a ser:
> # la rama trabajo/adr-premisa-nasdaq y al pegar las cuatro enmiendas del consultor, hechas antes de que
> # llegue ningún libro (las versiones anteriores son las de 731a3ddf, 3dd0ff3a, 6556d0e6 y 2f789e72; la
> # tercera enmienda es la de ADR-0103, con el tercer recuadro de ADR-0102, y la cuarta, la de ADR-0105). Lo ya pre-registrado no se
> --- main, línea 25, pasa a ser:
>   condicion: ninguno operado antes por el trader en NAS100, ni recorrido en el replay de NAS100, entero o en parte y para lo que sea, fuera de la única pasada en que hace el mes, que es la que graba; volver atrás en ella solo para dibujar, o solo para repetir ese mismo día, sin tocar ninguna otra, una orden que se ve rechazada, del mismo lado y con la entrada y el stop a cuando_vale tolerancia_entrada_puntos_del_indice o menos, aunque cambie el tamaño y si se leen los tres datos de las dos, sigue siendo esa única pasada, y cualquier otra vuelta atrás, también la de empezar de nuevo un mes que ya estaba grabando, no lo es, y se trata como una declaracion_tardia que lo reconoce y no como ya_operado_o_recorrido_en_nas100, la diga él, cuando sea, o la enseñe el vídeo; si lo enseña el vídeo y no lo dice él, se trata como una declaracion_tardia que lo reconoce; la orden de prueba rechazada del 2026-12-21 no cuenta
> --- main, línea 57, pasa a ser:
>   deja_entradas_sin_tomar: un mes en que, según él o según el vídeo, no tomó, quitó o borró más de una entrada que daba por válida, por cómo iba a acabar o para no afectar al muestreo, o no sabe cuántas, es no válida; una sola se dice y no anula; una entrada que se borró al volver atrás cuenta como borrada, fuera cual fuera el motivo, si no se volvió a poner ese mismo día y del mismo lado; volver a ponerla con otra entrada u otro stop es repetirla; no cuenta la que se sabe que se llenó, a qué hora y de qué lado
> --- main, línea 64, pasa a ser:
>   usa_solo: [la fecha, la dirección, la entrada, el stop inicial, y la salida solo en reabiertas]
>   reabiertas: a una operación cerrada que la plataforma dejó otra vez abierta al volver atrás se le compara además la salida del vídeo con la del libro, la última que se ve, y casa si el precio está a tolerancia_entrada_puntos_del_indice o menos y el instante dentro de margen_de_hora contado contra dateEnd, y aquí sí vale el aviso de cierre; la compara quien no es Aleks, solo se dice cuántas no casan y cuántas no se pudieron leer, sin decir cómo acabó ninguna, y la fila se queda como estaba
> --- main, línea 67, pasa a ser:
>   una_a_una: cada operación del vídeo casa con una sola fila de su día y su dirección, y cada fila con una sola operación; si caben varios repartos, el de menos distancia total en hora, decidido antes de mirar la entrada; la que en su día no tiene ninguna fila libre de su dirección dentro de margen_de_hora puede casar con una fila de su dirección del día de antes o del de después que esté dentro de margen_de_hora, y entonces cuenta en el día de esa fila, también en sin_fila; si esa fila es de otro mes, sigue fuera de todo y la operación no se queda sin fila
> --- main, línea 79, pasa a ser:
>   dudosas: una COINCIDE o una ENTRADA DESVIADA dudosa la vuelve a mirar antes otro lector, que no sabe por qué se le pide; si la lee sin duda y sale COINCIDE o ENTRADA DESVIADA, queda con ese estado, y si no, va a sin comprobar; una APARECE o una CONTRADICE dudosa va a sin comprobar, y la segunda se cuenta además aparte; una NO APARECE dudosa cuenta como NO APARECE; una operación que no se sabe si se llenó se cuenta aparte
> --- main, líneas 107 a 109, pasa a ser:
>   sin_llenar: una fila sin salida ni resultado en USD, vacíos o iguales a 0, es una orden que no se llenó, salvo que el vídeo, la voz o el propio libro la den por llenada; queda fuera de todo, también de la regla del día, y contada aparte, y la rama de entrada declara cuántas hay; las que ni el vídeo ni la voz den por canceladas, rechazadas o no llenadas se cuentan además como sin comprobar, solo para este límite y sin entrar en las filas del mes de cuando_vale, y si pasan del 10 % de las filas del mes, contando las sin llenar, el mes es no válida; la llenada y sin salida, también la que trae resultado, es una posición que sigue abierta, y el mes no está terminado hasta que el trader la cierra y vuelve a exportar (remuestreo.mes_sin_terminar); el libro da por llenada una fila sin salida si trae otra llenada con su mismo dateStart, dirección, entrada y stop inicial, salvo que se vea o se diga que esa orden se canceló o se rechazó; esas se declaran además aparte, y si el comando encuentra otra así, para; una fila con salida y sin su instante sigue siendo un error
>   fila_de_otro_mes: una fila cuyo día en registro huso_operativa no es de su mes, o que no trae dateStart, queda fuera de todo y contada aparte, y la rama de entrada declara cuántas hay; de ella solo se mira el día, salvo la hora y la dirección para lo que dice cuando_vale.una_a_una; una fila llenada de su mes en fin de semana o en un día sin velas sigue siendo un error
>   misma_apuesta: las filas de un mes, sin las de sin_llenar, con el mismo dateStart, dirección, entrada y stop inicial (dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar) son una sola operación para todo, salvo medidas.control y medidas.en_dolares, también en cuando_vale y en fuera_maximo, que cuentan operaciones donde dicen filas; en cuando_vale casa con hasta tantas operaciones de su lado como filas tiene, todas dentro de cuando_vale margen_de_hora, si las entradas y los stops que se lean de ellas no difieren entre sí en más de cuando_vale tolerancia_entrada_puntos_del_indice; si le quedan filas libres, casa después, sin pasar en total de ese número y dentro del mismo margen, con las que no se sabe si se llenaron y con las llenadas del otro lado que se quedaron sin fila; cuentan también como una, y manda la más segura; su salida es la peor de las de sus filas, la que da menor P, su instante el último y su sitio en el libro el de la primera
> --- main, línea 112, pasa a ser:
>   en_dolares: si las dos formas dan gana y la suma de los resultados en USD de todas las filas llenadas de los meses leídos, también las que salen fuera de la medida, no es mayor que 0, la lectura es no_concluyente; de esa suma se resta antes, en cada fila cuya P pasa de condiciones.spread_puntos_del_indice en valor absoluto, ese spread, más lo que costes_reales reste en ese mes, incluida la comisión de esa fila, por lo que vale un punto en ella, que es su resultado en USD entre su P, sin signo; solo quita un gana, nunca lo da, y de esa suma no se imprime nada más
> --- main, línea 127, pasa a ser:
>   cuando_se_leen: antes de la lectura; si no hay vía para leerlos, Aleks lo escribe antes de lanzarla, y solo entonces se lee sin ellos, restando la comisión, como dice comision, si la plataforma la enseña; si se leyeron y no cubren ningún mes, se lee también, como dice sin_ningun_mes_cubierto; una insuficiente no los necesita
> --- main, línea 129, pasa a ser:
>   cubrir: que el mes cumpla cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml, con sus cifras, sobre los minutos del horario declarado en operativa, en los días de remuestreo.dia_de_mercado y solo en los minutos en que Dukascopy tenga vela; no cuentan los minutos en que US100.cash está cerrado según el horario de cotización que enseñe la plataforma el día en que se leen los costes, y dentro de un hueco ni lo alargan ni lo cortan
> --- main, línea 175, pasa a ser:
>   abiertas_a_las_00_00: para el día que acaba se mira también el saldo tras su último cierre (o el de corte, si no hubo) menos lo que costaría el stop de todas ellas, contra el saldo de corte de ese día; el día siguiente empieza con ese saldo sin restar los stops; la que abre a las 00:00:00 en punto cuenta entre ellas
>
> ================ ANEXO B · LAS FRASES ================
>
> **Qué son.** Decisiones pequeñas de Aleks sobre cosas que `docs/plan/PREMISA-NASDAQ.yaml` no dice, por
> la vía que el propio yaml prevé: `lectura.caso_no_previsto` deja que Aleks decida por escrito lo que
> falte, si lo hace antes de que nadie lea ninguna cifra de R. Las aprobó el 2026-12-22, al pegar el
> encargo de `trabajo/enmienda-premisa-nasdaq` (D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23,
> al pegar la orden de cierre; F17, F18 y los cambios de F3, F5, F11, F13 y F14, el 2026-12-24, al contestar dos hojas y unas preguntas más, y su texto, al pegar el encargo de `trabajo/enmienda-respuestas-nasdaq` (ADR-0105). Los nombres en letra de código son claves del yaml.
>
> **F3. Qué es una operación segura, y los empates.**
>
> > Una operación es segura si, antes de ver el libro, se apuntó que se llenó; «con seguridad», en
> > `sin_fila`, es eso. Las que no se sabe si se llenaron no entran en el reparto de `una_a_una`: se casan
> > después, con las filas que queden y solo dentro de `margen_de_hora`; su fila queda sin comprobar, no
> > es encontrada, NO APARECE ni CONTRADICE, y sigue en el total. En el reparto valen primero los que
> > casan más operaciones; entre esos, el de menos distancia total en minutos; si empatan, el que deja
> > menos operaciones fuera de `margen_de_hora`; después, el que respeta el orden del reloj; y al final,
> > la fila más temprana. Un empate entre operaciones del mismo minuto nunca deja el mes sin decidir: las
> > filas que cambien de estado quedan sin comprobar. Si en todos los repartos empatados queda alguna
> > CONTRADICE que no sea dudosa, se cuenta una, en la más temprana de esas filas. Se nombran, con su
> > número de fila, las apuestas que casaron con más de una orden del vídeo, y las filas del mismo lado,
> > la misma entrada y el mismo stop que entran a un minuto o menos una de otra. Se mira lo que el trader
> > dejó en `operativa.escrito_del_trader`: si eran partes de un mismo riesgo, entran como están; si cada
> > una llevaba el riesgo entero, o a una le falta su fila, el mes es no válida; si el escrito no lo dice,
> > lo decide Aleks antes de leer nada, sin saber si ganaron. Una llenada que se queda sin fila de su lado
> > casa después con una fila libre del otro lado de ese día, solo dentro de `margen_de_hora`, y es
> > CONTRADICE. Una apuesta con más filas que operaciones tiene libres las que le sobran, también si ya
> > casó con alguna, y casa con tantas como le sobren. Lo de la medianoche de `una_a_una` se mira antes
> > que las filas de su lado fuera de `margen_de_hora` y que las del otro lado. Cada intento de una
> > operación borrada al volver atrás y repetida cuenta como una operación, sean dos o más. En
> > `deja_entradas_sin_tomar`, «ese mismo día» es el del gráfico en que estaba la entrada, no el de la
> > grabación ni aquel desde el que se vuelve. En una apuesta que acaba con operaciones de los dos lados
> > manda también la más segura y, si lo son igual, la que sale antes en el vídeo, sea del lado que sea;
> > la apuesta queda con el estado de esa. Si el lado que se ve y el que se dice no son el mismo, manda el
> > que se ve.
>
> **F5. Sobre qué filas se cuenta.**
>
> > Las filas cuya hora enseña el vídeo son las encontradas, las CONTRADICE y las NO APARECE. Las de
> > entrada legible son las COINCIDE, las APARECE con entrada legible y las ENTRADA DESVIADA. Una fila sin
> > comprobar no entra en ninguna de las dos cuentas, y sí en el total del mes. Una cuenta con cero filas
> > se da por cumplida. Si en el mes no se leyó ninguna entrada o ningún stop, se dice junto al resultado.
> > Una fila es de una sesión sin grabar o sin voz si a la hora de su entrada no hay vídeo, o si en ese
> > vídeo no se oye al trader en ningún momento. Un hueco del audio, un rato sin texto en un vídeo en el
> > que sí se le oye, no es eso: se cuenta aparte y no suma en el 10 %. Los ratos con vídeo, y si en ellos
> > se oye al trader, se apuntan en `grabacion`, en el fichero del vídeo; si la causa de una fila dice
> > otra cosa, la fila cuenta como sin grabar. Un día sin vídeo es uno de mercado que ningún vídeo enseña,
> > tenga filas o no; y un día cuenta además como sin vídeo si en su horario el trader vuelve atrás y
> > pone, quita o cambia una orden antes de que el replay alcance otra vez el punto del que volvió. Si
> > vuelve a otro día, el que se gasta es aquel desde el que vuelve, no aquel en que pone la orden. No lo
> > gasta volver atrás solo para dibujar, ni solo para repetir la orden rechazada que describe
> > `meses.condicion`, pase el tiempo que pase entre el rechazo y la vuelta. Las filas de un día gastado
> > así suman también en el 10 % de filas sin grabar, y no cambian de estado. Un salto del reloj hacia
> > delante no hace que un día cuente como sin vídeo. Un día del que solo hay vídeo de un rato es un día
> > con vídeo.
>
> **F11. Cómo se apunta y qué se publica.**
>
> > La hora, el lado, la entrada y el stop se apuntan parando el vídeo en la entrada, antes de ver cómo
> > acaba, y se cierran con su sha256 antes de abrir el libro. Un CONTRADICE que decide el mes lo confirma
> > otro lector que no sabe que lo decide; si no ve lo mismo, es dudosa, y va a sin comprobar. Ve lo mismo
> > si lee el mismo lado y la misma entrada, a la tolerancia o menos, y no consigue leer la hora; si la
> > lee, tiene que ser también la misma, dentro de `margen_de_hora`, y del mismo día. A ese lector se le
> > mezclan operaciones de relleno; vale el primero que lea, aunque lea mal alguna de relleno, y se dice
> > cuántas leyó mal. Ese lector no es ninguno de los que apuntaron el dato. El relleno, que valga el
> > primero que lea y que no sea ninguno de los que apuntaron valen también para el otro lector de
> > `cuando_vale.dudosas`; el estado lo da esa clave, y si no lee la hora, se usa la del primero. Si se ve
> > que una orden se canceló, manda lo que se ve. Una fila llenada cuya orden se ve sin llenar es NO
> > APARECE. Al repo va solo el número de fila, el estado y la causa. La declaración se commitea antes de
> > lanzar el comando, y la salida del freno va entera al informe, con sus sha256. Antes de la lectura, el
> > revisor compara con git que nada de un mes que entró en el freno cambió.
>
> **F13. El spread.**
>
> > El spread de un mes es la mediana, con un voto por minuto, del spread mediano de los ticks de cada
> > minuto, las dos por rango más cercano, como `mediana` de docs/plan/F17-HISTORIAL.yaml. La mediana y
> > `cubrir` usan los mismos minutos: los del horario declarado, en días de mercado, con vela de Dukascopy
> > y con US100.cash abierto, como dice `costes_reales.cubrir`. Un minuto sin vela de Dukascopy dentro de
> > un hueco ni lo alarga ni lo corta, y un hueco no pasa de un día a otro. Se leen siempre los cuatro
> > meses de `meses.lista`, se midan o no; si no cubre ninguno, los tres últimos meses completos antes de
> > leer el historial que el programa dé por no reservados, nombrados por escrito antes de pedir el primer
> > tick; ninguno más. El horario es el del primer mes comprobado, para todos. Los costes se leen antes de
> > la lectura, y el freno no espera por ellos; si no se puede, Aleks escribe que no hay vía antes de
> > lanzarla. Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes
> > desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.
>
> **F14. La comisión.**
>
> > La comisión de US100.cash es la que enseñe la plataforma el día en que se lean los costes, para todos
> > los meses, y se dice. Si la ficha no enseña ninguna línea de comisión, se apunta «no aparece» y en las
> > cuentas es 0. Si no hay vía para leer el historial y la plataforma sí enseña la comisión, se resta
> > igual, la que enseñe el día en que Aleks escribe que no hay vía. Si ya está apuntada antes del freno,
> > es un coste que se conoce: se programa antes y se resta también en él. Si no es 0, la fórmula de
> > `costes_reales.comision` se programa entonces, antes de la lectura o, si los costes llegan después de
> > un «gana, PROVISIONAL», como dice `mientras_no_este_leido`.
>
> ## Sobre cómo se lee el vídeo
>
> **F18. Quién lee, y cómo se vuelve al vídeo.**
>
> > La hora, el lado, la entrada y el stop los leen dos lectores por separado, solo con las imágenes. Si
> > no coinciden, miran la imagen de al lado. Si siguen sin coincidir en la hora, se prueba la forma
> > siguiente de `margen_de_hora`; en otro dato, ese dato queda sin leer en la imagen. Si la hora, o que
> > se llenó, sale solo de la voz, la sesión lo lee en la transcripción, solo el trozo de la entrada y sin
> > leer cómo acaba. Con el libro abierto, la hoja cerrada no se cambia. Aparte de lo que vuelve a mirar
> > otro lector y de `cuando_vale.reabiertas`, se vuelve al vídeo para dos cosas, las filas sin pareja y
> > la segunda pasada de F6, y solo a instantes que localice la voz o una hora del gráfico apuntada antes
> > de abrir el libro. Puede volver cualquiera y las veces que haga falta; cada vuelta se apunta, también
> > la que no encuentra nada, y lo ya apuntado no se cambia. Una fila que no se localiza es NO APARECE si
> > el vídeo enseña su hora, y si no, queda sin comprobar, como no localizada; se dice cuántas hay de
> > estas.
>
> ## Sobre lo que dice el resultado
>
> **F17. Qué dice cada palabra, y qué no dice.**
>
> > Vale salga lo que salga, y no cambia ninguna regla. (1) La cifra es la media por operación: cada una
> > pesa lo mismo, tenga el stop que tenga y caiga en el día que caiga. (2) El percentil sale de repetir
> > el cálculo muchas veces barajando los días, y es el resultado que solo ese tanto por ciento de las
> > veces queda por debajo. El 5 % es el margen que se pidió, no una garantía: baraja días y no meses,
> > habla de los meses de 2024 que se leyeron y no mide cuánto cambia la estrategia de un mes a otro. (3)
> > EURUSD fue la primera vez que se midió si el trader gana con costes, y no salió «gana». El NAS100 es
> > la segunda. El intento, si lo hay, será la tercera y la última. Se cuentan siempre juntas, y ninguna
> > borra a otra. La frase del ADR-0103 sobre las dos medidas se escribe igual, junto a la lectura del
> > intento. (4) «No concluyente» quiere decir que con estos meses no se sabe; no es «no gana» ni «casi
> > gana». Se dan los dos percentiles y la causa que imprime el comando. Lo cerca que quedó no se cita
> > como motivo. Si se gasta el intento con meses nuevos, es por ADR-0103, punto 4, y no porque quedara
> > cerca. No se escribe que con más meses saldría. (5) «Sigue» solo quiere decir que no se cumplió todo
> > lo que hace falta para parar. No se cita como señal ni adelanta ningún gasto. Si el freno para, se
> > escribe «no gana, por el freno, con dos meses». (6) Si el freno no se llegó a mirar, el informe dice
> > por qué, y un «gana» vale igual: el freno solo puede quitar, y el listón no se bajó por tenerlo. Si se
> > miró, junto a la media final se escribe que pasó por un freno y que no está corregida por eso. (7) La
> > cifra es del trader, operando a mano en un replay. No dice que el bot vaya a repetirla, y no trae ni
> > deslizamiento ni swap. Las tres cosas se escriben junto a un «gana».
>
> ================ ANEXO C · LO QUE CONTESTÓ ALEKS, el 2026-12-24 y el 2026-12-25 ================
>
> De 11:49 a 11:56 (volver atrás y el salto): salto, no se aplica · vela, no toca · 1 (la única pasada), solo la repetida · 2 (borrada y repetida), dos · 3 (la salida de una reabierta), se mira; si no coincide, solo se dice · 4, no toca · 5 (hasta cuándo gasta el día), hasta alcanzar · 6 (las filas de un día gastado), suman · 7 (una borrada y no repetida), cuenta · repetida, no gasta el día, sin límite de minutos.
> A las 14:19 y 14:20: lado, manda lo visto · lectores, dos · escucha, la sesión · buscar, la voz o una marca · volver, cualquiera y las veces que haga falta · rato, cuenta como día grabado · otro-dia, no es lo mismo · sin-hora, es lo mismo · cambio-de-lector, lo dejó al consultor: vale el primero · sin-llenar-sin-ver, no entran · otro-lado, tantas como filas · apuesta-a-medias, lo dejó al consultor: tiene una fila libre · medianoche, casa · coincide-dudosa, antes la vuelve a mirar otro lector, y si no la ve clara, sin comprobar · los minutos en que FTMO está cerrado, no cuentan · F17, sí, con más matices.
> A las 18:11: mezcla (una apuesta con operaciones de los dos lados), manda la más segura · medianoche entre meses, sí · la ficha no enseña comisión, es 0 · sin historial y con comisión a la vista, se resta · el horario de los costes, el del primer mes comprobado, que es lo que ya decía F13. Antes de contestar estas tres últimas no había visto ninguna cifra de los costes.
> A las 20:14: el día que se gasta al volver a otro día, aquel desde el que volvió · otra vuelta atrás, da igual que la diga él o que la enseñe el vídeo: en los dos casos el mes se mide y se dice · antes de contestar la de la mezcla con las dos igual de seguras dijo que una de las dos ignoraría la estrategia; el consultor le aclaró que el contraste no juzga la estrategia, y a las 20:30 contestó: la primera del vídeo.
> El 25-dic, a la 1:47: si recorre parte de un mes, vuelve al principio y lo empieza de nuevo, es una vuelta atrás, tratada como las otras, y no haberlo recorrido antes.
>
> ================ ANEXO D · LO QUE AÑADE EL CONSULTOR, y Aleks aprueba al pegar esto ================
>
> 1. Repetir una orden rechazada es: el mismo día, del mismo lado, con la entrada y el stop a 1,5 puntos o menos, aunque cambie el tamaño, sin tocar ninguna otra y si se leen los tres datos de las dos.
> 2. La salida de una reabierta: se compara la última que se ve, con las mismas tolerancias que la entrada; la compara quien no es Aleks; se dice cuántas no casan y cuántas no se leyeron, y nunca cómo acabaron.
> 3. En la medianoche, la operación cuenta en el día de su fila, y eso se mira antes que las filas de su lado fuera del margen de hora y que las del otro lado.
> 4. Las filas de un día gastado suman en el 10 % de filas sin grabar, pero no cambian de estado.
> 5. El otro lector no es ninguno de los que apuntaron el dato, y se dice cuántas de relleno leyó mal.
> 6. Cada vuelta al vídeo se apunta, también la que no encuentra nada, y lo ya apuntado no se cambia.
> 7. Una fila que no se localiza es NO APARECE si el vídeo enseña su hora, como hasta ahora; si no, sin comprobar.
> 8. El horario en que FTMO está cerrado es el que enseñe la plataforma el día en que se leen los costes, y esos minutos ni alargan ni cortan un hueco.
> 9. La comisión de cada fila entra también en la resta en dólares (falta programarla), y una operación que abre a las 00:00:00 en punto cuenta como abierta, que ya era así en el comando.
> 10. En F17, los puntos 5, 6 y 7: qué quiere decir «sigue», qué se escribe del freno, y que la cifra es del trader en un replay, sin deslizamiento ni swap, y no del bot.
> 11. Una ENTRADA DESVIADA dudosa la vuelve a mirar otro lector, igual que una COINCIDE. Si la lee claro y le sale un estado que no es ninguno de esos dos, la fila queda sin comprobar.
> 12. Una entrada borrada al volver atrás y no repetida cuenta fuera cual fuera el motivo. Repetirla es hacerlo ese mismo día del gráfico y del mismo lado, aunque cambien la entrada o el stop.
> 13. A la medianoche se va solo si en su día no hay ninguna fila libre de su lado dentro del margen de hora.
> 14. El segundo lector ve lo mismo solo si lee también el mismo lado. Para el que mira las dudosas valen el relleno, el primero que lea y no haber apuntado el dato.
> 15. Si la comisión se conoce antes del freno, se resta también en él. Sin historial, se resta la que enseñe la plataforma el día en que Aleks escribe que no hay vía.
> 16. Sale del yaml «su resultado en USD la suma», que ninguna regla usaba.
> 17. En una mezcla con las dos igual de seguras, «la primera del vídeo» es la que sale antes en la grabación, aunque su hora en el gráfico sea posterior.
> 18. Lo de empezar un mes de nuevo vale si ya lo estaba grabando. Recorrerlo antes de empezar a grabarlo sigue como hasta ahora: ya_operado_o_recorrido_en_nas100 o, si lo dice con el mes ya empezado, declaracion_tardia.

## Respuesta del consultor a la PARADA 1 (2026-12-25)

Recibida hacia las 11:18 de Lima (`date`, 11:19:02 en la primera orden). Copiada tal cual, sacada por un
guion del mensaje de la sesión.

> RESPUESTA A LA PARADA 1 de trabajo/enmienda-respuestas-nasdaq (2026-12-25), del consultor. Las respuestas 0 a 13 son de Aleks, dadas en el chat con el consultor; al pegar esto aprueba además los textos de los ANEXOS A y B y todo el ANEXO D.
>
> Bien parado. Aplica esto y sigue el recorrido del encargo desde su paso 3. Los ANEXOS A y B de aquí sustituyen enteros a los del encargo; el C y el D lo completan. Copia esta respuesta tal cual al final del encargo y en el informe.
>
> ================ 1. LO QUE CONTESTÓ ALEKS, el 2026-12-25 ================
>
> La letra es la opción del informe, «Lo que necesito que decidas». De 10:44 a 10:49, hora de Lima.
>
> 0. (i) a, sigue siendo solo para dibujar · (ii) b, ya no lo es · (iii) b, ya no lo es · y la última pregunta, b: reponer la que la plataforma quitó no es «tocar otra».
> 1. a. Es el mismo día: cuenta el del gráfico en que la repite.
> 2. b. Se compara todo lo grabado, también la pasada que dejó.
> 3. b. Cuenta la hora en que pone la orden.
> 4. La primera, b: cada una repite a una sola. La segunda, a: la repite igual, aunque él diga que era otra idea.
> 5. La primera, b, otra regla: manda la que sale después en el vídeo. La segunda, b: también cuenta que sea dudosa por otra cosa. La de lados distintos se queda como estaba, la que sale antes.
> 6. b. Casa primero la llenada.
> 7. a. Los confirma todos otro lector.
> 8. a. Han visto lo mismo.
> 9. a. El libro trae dos, una por fila.
> 10. a. Es una fila sin grabar.
> 11. a. El vídeo enseña su hora.
> 12. La primera, a: la fila toma el estado que salga. La segunda, b: solo se dice.
> 13. (i) a, pueden casar · (ii) b, es una operación sin fila · (iii) b, agosto está recorrido en parte.
>
> Y tres más que salieron al escribir esto, contestadas a las 11:15, sin recomendación y sin decirle qué cambia:
> - cerrar. Cerrar a mano una operación que se reabrió al volver atrás, o moverle el stop, ¿es lo mismo que cambiar una orden, para saber si se gasta el día? Sí · no, una operación abierta no es una orden. → Sí.
> - vídeo de otro mes. El libro de julio no trae filas de agosto, pero su vídeo sigue y enseña el 1 de agosto. ¿Está agosto recorrido en parte? Sí, igual · no, solo cuentan las filas del libro. → No, solo las filas del libro.
> - fila de medianoche. Una operación del 31 de julio a las 23:59 queda en el libro a las 00:00:10 del 1 de agosto. ¿Hace esa fila que agosto esté recorrido en parte? Sí · no, porque es la operación de julio. → No.
>
> LO QUE SE SABÍA AL CONTESTAR, para ADR-0105:
> - Antes de contestar no había visto nada, y no abrió el informe del lector: lo pasó al consultor sin abrirlo.
> - Contestó a unas preguntas reescritas por el consultor en lenguaje llano, con los ejemplos y las opciones del informe, sin recomendación y sin decirle qué cambia con cada una.
> - En la 5, cuando eligió «otra regla», el consultor le ofreció cuatro: la última, la más parecida, ninguna, u otra que dijera él. En la 9 preguntó si las dos filas son idénticas, y se le dijo que sí.
> - En la 13 (iii) el consultor le avisó, antes de cerrarla, de que chocaba con la última línea de F10, que él había aprobado el 22-dic, y le preguntó cuál valía. Contestó que la de hoy. No se le dijo qué cambia.
> - El consultor leyó el informe del lector después de recibir todas las respuestas, así que sabe qué le hace a un mes cada opción. No propuso cambiar ninguna. El ANEXO D, del 24 al 36 menos el 26 y el 34, lo escribió o lo cerró después de leerlo: donde el yaml ya decía algo, aplica su letra, y ADR-0105 lo dice así.
>
> ================ 2. LAS DEL CONSULTOR, 14 a 21: opción (a) en todas ================
>
> 14. Las cinco entran en el ANEXO D (19 a 23).
> 15 y 16. El ANEXO E trae las preguntas con sus opciones, y dice qué eran «vela» y «4».
> 17. El contrato se amplía con docs/validation/HUSO-LIBRO-NAS100.md, solo para un recuadro junto a su §9: la parte de F5 del salto está contestada desde el 2026-12-24 («no se aplica»), y manda F5. El cuerpo no se toca.
> 18. La deuda 120 dice además que el comando, sin vía y con comisión a la vista, ni la resta ni avisa; y que hasta programarlo no se lanza ni el freno ni la lectura en ese caso.
> 19 y 20. En el ANEXO B: «Quién las usa», la línea del ADR del huso, que sale, y la nota de F8.
> 21. En el ANEXO B, F14: antes del freno se mira y se apunta siempre.
>
> De tus hallazgos:
> - El 11 del lector (cómo se cuentan dos filas iguales, y si el mes vale): de acuerdo contigo, no se contradicen. Va dicho en el ANEXO D, 32.
> - El «lo» repetido de meses.condicion y el orden de misma_apuesta quedan corregidos en el ANEXO A, porque el yaml se toca igual.
> - Lo de DIA-2026-12-24-DEUDAS: queda como decisión del consultor, dicha así.
> - Las dos faltas (las ocho fechas impresas y el grep sobre la hoja de ruta entera): bien declaradas. Van también a tu fila de ERRORES-RECURRENTES.md, con la forma correcta de cada una.
> - El informe del lector no se pega en el repo: el consultor lo guarda. El informe de la rama dice que existe y por qué no está.
>
> ================ 3. CÓMO SIGUE ================
>
> a) La afirmación 2 de la 0.0 cambia: aplicado el ANEXO A de aquí al yaml de main, su sha256 es b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c, con LF. Compruébalo en una copia antes de tocar nada, con los dos ficheros de tests.
> b) Un lector nuevo, que no sea el de antes ni haya visto esta respuesta, lee el yaml y las frases nuevos enteros, ANTES del commit de la enmienda. Lo que encuentre se contrasta y se apunta. No es PARADA que quede otro caso sin decidir: va al informe, en «Casos que siguen sin decidir», con su ejemplo y sus opciones y sin decir qué le hacen a un mes, y Aleks los contesta por lectura.caso_no_previsto y F1 antes de que se abra ningún vídeo. Sí es PARADA una sola cosa: que dos textos digan lo contrario para el mismo caso y no se sepa cuál manda.
> c) ADR-0105, D3.a: la tabla lleva las preguntas y las opciones del ANEXO E, y las 0 a 13 del informe y las tres últimas del apartado 1, con su respuesta. D3.b, con el apartado 1 de aquí. D3.c, con el ANEXO D entero, del 1 al 38. Y dice que en dos, los minutos en que FTMO está cerrado y F17, el consultor recomendó que sí.
> d) REGLAS_NUEVAS de tests/unit/test_premisa_nasdaq.py, con una frase también por cada cambio nuevo del ANEXO A.
> e) DEUDA 124: ese programa tiene que cumplir ADR-0105, y lo que hoy tiene escrito fuera del repo sigue la regla de antes en el orden de las llenadas del otro lado, en cuál manda en una apuesta y en lo que se compara cuando el mes se empieza de nuevo.
> f) El revisor, con los alcances del encargo y uno más: que ninguna de las respuestas del apartado 1 falte ni diga otra cosa en el yaml o en las frases.
> Lo demás del encargo no cambia. Nunca cierres.
>
> ================ ANEXO A · EL YAML, entero (sustituye al del encargo) ================
> Los números de línea son los de main. Cada bloque sustituye entero a lo que nombra.
>
> --- main, líneas 3 a 5, pasa a ser:
> # la rama trabajo/adr-premisa-nasdaq y al pegar las cuatro enmiendas del consultor, hechas antes de que
> # llegue ningún libro (las versiones anteriores son las de 731a3ddf, 3dd0ff3a, 6556d0e6 y 2f789e72; la
> # tercera enmienda es la de ADR-0103, con el tercer recuadro de ADR-0102, y la cuarta, la de ADR-0105). Lo ya pre-registrado no se
> --- main, línea 25, pasa a ser:
>   condicion: ninguno operado antes por el trader en NAS100, ni recorrido en el replay de NAS100, entero o en parte y para lo que sea, fuera de la única pasada en que hace el mes, que es la que graba; volver atrás en ella solo para dibujar, o solo para repetir ese mismo día del gráfico, aunque se vuelva desde otro día, una orden que se ve rechazada, del mismo lado y con la entrada y el stop a cuando_vale tolerancia_entrada_puntos_del_indice o menos, aunque cambie el tamaño y si se leen los tres datos de las dos, sigue siendo esa única pasada; en las dos vale volver a poner igual, del mismo lado y con la entrada y el stop a esa misma tolerancia, una orden pendiente que la plataforma quitó al volver atrás, y ya no lo es si, antes de que el replay alcance otra vez el punto del que volvió, se pone cualquier otra, se quita o se cambia una, o se cierra o se le mueve el stop a una operación que se reabrió; cualquier otra vuelta atrás, también la de empezar de nuevo un mes que ya estaba grabando, no lo es, y se trata como una declaracion_tardia que lo reconoce y no como ya_operado_o_recorrido_en_nas100, la diga él, cuando sea, o la enseñe el vídeo; si el vídeo enseña que lo operó o lo recorrió fuera de ella y no lo dice él, se trata también como una declaracion_tardia que lo reconoce; las filas de este mes que trae el libro de otro mes de la lista dicen que está recorrido en parte, salvo la que casa a la medianoche, por cuando_vale una_a_una, con una operación de aquel mes; lo que de este mes enseñe solo el vídeo de otro no cuenta; la orden de prueba rechazada del 2026-12-21 no cuenta
> --- main, línea 57, pasa a ser:
>   deja_entradas_sin_tomar: un mes en que, según él o según el vídeo, no tomó, quitó o borró más de una entrada que daba por válida, por cómo iba a acabar o para no afectar al muestreo, o no sabe cuántas, es no válida; una sola se dice y no anula; una entrada que se borró al volver atrás cuenta como borrada, fuera cual fuera el motivo, si no se volvió a poner ese mismo día y del mismo lado; volver a ponerla con otra entrada u otro stop es repetirla, también si él dice que era otra idea, y cada una que se pone repite a una sola de las borradas; no cuenta la que se sabe que se llenó, a qué hora y de qué lado
> --- main, línea 64, pasa a ser:
>   usa_solo: [la fecha, la dirección, la entrada, el stop inicial, y la salida solo en reabiertas]
>   reabiertas: a una operación cerrada que la plataforma dejó otra vez abierta al volver atrás se le compara además la salida del vídeo con la del libro, la última que se ve, y casa si el precio está a tolerancia_entrada_puntos_del_indice o menos y el instante dentro de margen_de_hora contado contra dateEnd, y aquí sí vale el aviso de cierre; la compara quien no es Aleks, solo se dice cuántas no casan y cuántas no se pudieron leer, sin decir cómo acabó ninguna, y la fila se queda como estaba
> --- main, línea 67, pasa a ser:
>   una_a_una: cada operación del vídeo casa con una sola fila de su día y su dirección, y cada fila con una sola operación; si caben varios repartos, el de menos distancia total en hora, decidido antes de mirar la entrada; la que en su día no tiene ninguna fila libre de su dirección dentro de margen_de_hora puede casar con una fila de su dirección del día de antes o del de después que esté dentro de margen_de_hora, y entonces cuenta en el día de esa fila, también en sin_fila; si esa fila es de otro mes, sigue fuera de todo y la operación no se queda sin fila
> --- main, línea 79, pasa a ser:
>   dudosas: una COINCIDE o una ENTRADA DESVIADA dudosa la vuelve a mirar antes otro lector, que no sabe por qué se le pide; si la lee sin duda y sale COINCIDE o ENTRADA DESVIADA, queda con ese estado, y si no, va a sin comprobar; una APARECE o una CONTRADICE dudosa va a sin comprobar, y la segunda se cuenta además aparte; una NO APARECE dudosa cuenta como NO APARECE; una operación que no se sabe si se llenó se cuenta aparte
> --- main, línea 81, pasa a ser:
>     sin_fila: ninguna operación que la voz dé por llenada o que se vea llenada en el vídeo queda sin fila; una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte; una llenada que no se puede situar por hora o por dirección se cuenta aparte y no anula, mientras no pasen del 10 % de las filas del mes; la llenada que no se apuntó antes de abrir el libro y aparece al volver al vídeo, si no tiene fila, solo se dice y no cuenta aquí; si en un mismo día, el de dateStart en registro huso_operativa, el vídeo o la voz dan con seguridad más operaciones distintas y llenadas que las que trae el libro, faltan filas y el mes es no válida, aunque no se lea la hora de las que faltan; antes se pide otra exportación, si no se había pedido ya, con las reglas de si_el_comando_para.si_sigue_es_del_libro
> --- main, líneas 107 a 109, pasa a ser:
>   sin_llenar: una fila sin salida ni resultado en USD, vacíos o iguales a 0, es una orden que no se llenó, salvo que el vídeo, la voz o el propio libro la den por llenada; queda fuera de todo, también de la regla del día, y contada aparte, y la rama de entrada declara cuántas hay; las que ni el vídeo ni la voz den por canceladas, rechazadas o no llenadas se cuentan además como sin comprobar, solo para este límite y sin entrar en las filas del mes de cuando_vale, y si pasan del 10 % de las filas del mes, contando las sin llenar, el mes es no válida; la llenada y sin salida, también la que trae resultado, es una posición que sigue abierta, y el mes no está terminado hasta que el trader la cierra y vuelve a exportar (remuestreo.mes_sin_terminar); el libro da por llenada una fila sin salida si trae otra llenada con su mismo dateStart, dirección, entrada y stop inicial, salvo que se vea o se diga que esa orden se canceló o se rechazó; esas se declaran además aparte, y si el comando encuentra otra así, para; una fila con salida y sin su instante sigue siendo un error
>   fila_de_otro_mes: una fila cuyo día en registro huso_operativa no es de su mes, o que no trae dateStart, queda fuera de todo y contada aparte, y la rama de entrada declara cuántas hay; de ella solo se mira el día, salvo la hora y la dirección para lo que dice cuando_vale.una_a_una; una fila llenada de su mes en fin de semana o en un día sin velas sigue siendo un error
>   misma_apuesta: las filas de un mes, sin las de sin_llenar, con el mismo dateStart, dirección, entrada y stop inicial (dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar) son una sola operación para todo, salvo medidas.control y medidas.en_dolares, también en cuando_vale y en fuera_maximo, que cuentan operaciones donde dicen filas; en cuando_vale casa con hasta tantas operaciones de su lado como filas tiene, todas dentro de cuando_vale margen_de_hora, si las entradas y los stops que se lean de ellas no difieren entre sí en más de cuando_vale tolerancia_entrada_puntos_del_indice; si le quedan filas libres, casa después, sin pasar en total de ese número y dentro del mismo margen, primero con las llenadas del otro lado que se quedaron sin fila y después con las que no se sabe si se llenaron; cuentan también como una, y manda la más segura; solo al contar, para cuando_vale sin_fila, cuántas operaciones hay en un día, el libro cuenta una por fila llenada y el vídeo, una por cada llenada; su salida es la peor de las de sus filas, la que da menor P, su instante el último y su sitio en el libro el de la primera
> --- main, línea 112, pasa a ser:
>   en_dolares: si las dos formas dan gana y la suma de los resultados en USD de todas las filas llenadas de los meses leídos, también las que salen fuera de la medida, no es mayor que 0, la lectura es no_concluyente; de esa suma se resta antes, en cada fila cuya P pasa de condiciones.spread_puntos_del_indice en valor absoluto, ese spread, más lo que costes_reales reste en ese mes, incluida la comisión de esa fila, por lo que vale un punto en ella, que es su resultado en USD entre su P, sin signo; solo quita un gana, nunca lo da, y de esa suma no se imprime nada más
> --- main, línea 127, pasa a ser:
>   cuando_se_leen: antes de la lectura; si no hay vía para leerlos, Aleks lo escribe antes de lanzarla, y solo entonces se lee sin ellos, restando la comisión, como dice comision, si la plataforma la enseña; si se leyeron y no cubren ningún mes, se lee también, como dice sin_ningun_mes_cubierto; una insuficiente no los necesita
> --- main, línea 129, pasa a ser:
>   cubrir: que el mes cumpla cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml, con sus cifras, sobre los minutos del horario declarado en operativa, en los días de remuestreo.dia_de_mercado y solo en los minutos en que Dukascopy tenga vela; no cuentan los minutos en que US100.cash está cerrado según el horario de cotización que enseñe la plataforma el día en que se leen los costes, y dentro de un hueco ni lo alargan ni lo cortan
> --- main, línea 175, pasa a ser:
>   abiertas_a_las_00_00: para el día que acaba se mira también el saldo tras su último cierre (o el de corte, si no hubo) menos lo que costaría el stop de todas ellas, contra el saldo de corte de ese día; el día siguiente empieza con ese saldo sin restar los stops; la que abre a las 00:00:00 en punto cuenta entre ellas
>
> ================ ANEXO B · LAS FRASES, entero (sustituye al del encargo) ================
> Además, sale la línea «El ADR del huso que nombra F8 no existe todavía: es el de la rama siguiente.», y sale la nota PENDIENTE del salto, detrás de F5. F18 va delante de «## Sobre el libro» y F17 al final. Las líneas se pueden repartir de otra forma, sin cambiar una palabra.
>
> **Qué son.** Decisiones pequeñas de Aleks sobre cosas que `docs/plan/PREMISA-NASDAQ.yaml` no dice, por
> la vía que el propio yaml prevé: `lectura.caso_no_previsto` deja que Aleks decida por escrito lo que
> falte, si lo hace antes de que nadie lea ninguna cifra de R. Las aprobó el 2026-12-22, al pegar el
> encargo de `trabajo/enmienda-premisa-nasdaq` (D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23,
> al pegar la orden de cierre; F17, F18 y los cambios de F3, F5, F10, F11, F13 y F14, el 2026-12-24 y el 2026-12-25, al contestar dos hojas y
> unas preguntas más, y su texto, al pegar el encargo de `trabajo/enmienda-respuestas-nasdaq` y la respuesta a su
> PARADA 1 (ADR-0105). Los nombres en letra de código son claves del yaml.
>
> **Quién las usa.** La rama de entrada de cada mes las cumple y las cita por su número. F13 y F14 las
> cumple la rama que lea los costes de US100.cash; F14 la cumple además, sin historial o antes del freno, quien
> lance el comando.
>
> **F3. Qué es una operación segura, y los empates.**
>
> > Una operación es segura si, antes de ver el libro, se apuntó que se llenó; «con seguridad», en
> > `sin_fila`, es eso. Las que no se sabe si se llenaron no entran en el reparto de `una_a_una`: se casan
> > después, con las filas que queden y solo dentro de `margen_de_hora`, también a la medianoche, como en
> > `una_a_una`, y detrás de las llenadas del otro lado; su fila queda sin comprobar, no es encontrada, NO
> > APARECE ni CONTRADICE, y sigue en el total. En el reparto valen primero los que casan más operaciones;
> > entre esos, el de menos distancia total en minutos; si empatan, el que deja menos operaciones fuera de
> > `margen_de_hora`; después, el que respeta el orden del reloj; y al final, la fila más temprana. Un
> > empate entre operaciones del mismo minuto nunca deja el mes sin decidir: las filas que cambien de
> > estado quedan sin comprobar. Si en todos los repartos empatados queda alguna CONTRADICE que no sea
> > dudosa, se cuenta una, en la más temprana de esas filas. Se nombran, con su número de fila, las
> > apuestas que casaron con más de una orden del vídeo, y las filas del mismo lado, la misma entrada y el
> > mismo stop que entran a un minuto o menos una de otra. Se mira lo que el trader dejó en
> > `operativa.escrito_del_trader`: si eran partes de un mismo riesgo, entran como están; si cada una
> > llevaba el riesgo entero, o a una le falta su fila, el mes es no válida; si el escrito no lo dice, lo
> > decide Aleks antes de leer nada, sin saber si ganaron. Una llenada que se queda sin fila de su lado
> > casa después con una fila libre del otro lado de ese día, solo dentro de `margen_de_hora`, y es
> > CONTRADICE. Una apuesta con más filas que operaciones tiene libres las que le sobran, también si ya
> > casó con alguna, y casa con tantas como le sobren. Lo de la medianoche de `una_a_una` se mira antes
> > que las filas de su lado fuera de `margen_de_hora` y que las del otro lado. Cada intento de una
> > operación borrada al volver atrás y repetida cuenta como una operación, sean dos o más. En
> > `deja_entradas_sin_tomar`, «ese mismo día» es el del gráfico en que estaba la entrada, no el de la
> > grabación ni aquel desde el que se vuelve. En una apuesta que acaba con varias operaciones manda la
> > más segura: antes la que se apuntó que se llenó que la que no se sabe, y entre dos iguales en eso, la
> > que no es dudosa por ninguna otra cosa. Si varias empatan también en eso, se mira de qué lado son las
> > que empatan: si son todas del mismo, manda la que sale la última en el vídeo; si las hay de los dos,
> > la que sale la primera, sea del lado que sea; la apuesta queda con el estado de la que manda. Si el
> > lado que se ve y el que se dice no son el mismo, manda el que se ve.
>
> **F5. Sobre qué filas se cuenta.**
>
> > Las filas cuya hora enseña el vídeo son las encontradas, las CONTRADICE y las NO APARECE. Las de
> > entrada legible son las COINCIDE, las APARECE con entrada legible y las ENTRADA DESVIADA. Una fila sin
> > comprobar no entra en ninguna de las dos cuentas, y sí en el total del mes. Una cuenta con cero filas
> > se da por cumplida. Si en el mes no se leyó ninguna entrada o ningún stop, se dice junto al resultado.
> > Una fila es de una sesión sin grabar o sin voz si a la hora de su entrada no hay vídeo, o si en ese
> > vídeo no se oye al trader en ningún momento. Un hueco del audio, un rato sin texto en un vídeo en el
> > que sí se le oye, no es eso: se cuenta aparte y no suma en el 10 %. Los ratos con vídeo, y si en ellos
> > se oye al trader, se apuntan en `grabacion`, en el fichero del vídeo; si la causa de una fila dice
> > otra cosa, la fila cuenta como sin grabar. Un día sin vídeo es uno de mercado que ningún vídeo enseña,
> > tenga filas o no; y un día cuenta además como sin vídeo si el trader vuelve atrás y, a una hora del
> > gráfico que está en su horario, pone, quita o cambia una orden antes de que el replay alcance otra vez
> > el punto del que volvió; cerrar una operación que se reabrió, o moverle el stop, es cambiar una orden.
> > Si vuelve a otro día, el que se gasta es aquel desde el que vuelve, no aquel en que pone la orden. No
> > lo gasta volver atrás solo para dibujar, ni solo para repetir la orden rechazada, como describe
> > `meses.condicion` las dos cosas, pase el tiempo que pase entre el rechazo y la vuelta. Las filas de un
> > día gastado así suman también en el 10 % de filas sin grabar, y no cambian de estado. Un salto del
> > reloj hacia delante no hace que un día cuente como sin vídeo, pero una fila que no se localiza y cuya
> > hora cae en el trozo saltado es una fila sin grabar. Hay vídeo a la hora de una fila, y el vídeo
> > enseña su hora, aunque en ese momento esté en pantalla otro gráfico y no el de la caja. Un día del que
> > solo hay vídeo de un rato es un día con vídeo.
>
> **F10. Un libro por mes, y una sola exportación más.**
>
> > Cada mes va en su sesión y en su libro. Si empieza el mes de nuevo, con ese libro se compara todo lo
> > grabado de ese mes, también lo del intento que dejó. Vale el primero que entrega; otro que nadie pidió
> > no se abre y se apunta. Solo se pide otra exportación por mes, y antes se miran todas las causas. Una
> > llenada sin fila también es causa para pedirla. Volver a exportar porque quedaba una posición abierta
> > es terminar el mes, y no gasta esa. Unas filas sueltas de otro mes de la lista quieren decir que ese
> > otro mes está recorrido en parte, como dice `meses.condicion`, y se sigue el yaml: si ese mes no ha
> > empezado, `meses.ya_operado_o_recorrido_en_nas100`, y si ya empezó, `meses.declaracion_tardia`. Una
> > llenada que el vídeo de un mes enseña en un día de otro, y que no tiene fila en el libro, cuenta en
> > `sin_fila` como las demás.
>
> **F11. Cómo se apunta y qué se publica.**
>
> > La hora, el lado, la entrada y el stop se apuntan parando el vídeo en la entrada, antes de ver cómo
> > acaba, y se cierran con su sha256 antes de abrir el libro. Un CONTRADICE que decide el mes lo confirma
> > otro lector que no sabe que lo decide; si deciden entre varios, se confirman todos. Si no ve lo mismo,
> > es dudosa, y va a sin comprobar. Ve lo mismo si lee el mismo lado y la misma entrada, a la tolerancia
> > o menos, y no consigue leer la hora; si la lee, tiene que ser también la misma, dentro de
> > `margen_de_hora`, y del mismo día. Si ninguno de los dos puede leer la entrada, basta el lado, con esa
> > misma regla para la hora, también si el otro lector no la lee. A ese lector se le mezclan operaciones
> > de relleno; vale el primero que lea, aunque lea mal alguna de relleno, y se dice cuántas leyó mal. Ese
> > lector no es ninguno de los que apuntaron el dato. El relleno, que valga el primero que lea y que no
> > sea ninguno de los que apuntaron valen también para el otro lector de `cuando_vale.dudosas`; el estado
> > lo da esa clave, y si no lee la hora, se usa la del primero. Si se ve que una orden se canceló, manda
> > lo que se ve. Una fila llenada cuya orden se ve sin llenar es NO APARECE. Al repo va solo el número de
> > fila, el estado y la causa. La declaración se commitea antes de lanzar el comando, y la salida del
> > freno va entera al informe, con sus sha256. Antes de la lectura, el revisor compara con git que nada
> > de un mes que entró en el freno cambió.
>
> **F13. El spread.**
>
> > El spread de un mes es la mediana, con un voto por minuto, del spread mediano de los ticks de cada
> > minuto, las dos por rango más cercano, como `mediana` de docs/plan/F17-HISTORIAL.yaml. La mediana y
> > `cubrir` usan los mismos minutos: los del horario declarado, en días de mercado, con vela de Dukascopy
> > y con US100.cash abierto, como dice `costes_reales.cubrir`. Un minuto sin vela de Dukascopy dentro de
> > un hueco ni lo alarga ni lo corta, y un hueco no pasa de un día a otro. Se leen siempre los cuatro
> > meses de `meses.lista`, se midan o no; si no cubre ninguno, los tres últimos meses completos antes de
> > leer el historial que el programa dé por no reservados, nombrados por escrito antes de pedir el primer
> > tick; ninguno más. El horario es el del primer mes comprobado, para todos. Los costes se leen antes de
> > la lectura, y el freno no espera por ellos; si no se puede, Aleks escribe que no hay vía antes de
> > lanzarla. Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes
> > desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.
>
> **F14. La comisión.**
>
> > La comisión de US100.cash es la que enseñe la plataforma el día en que se lean los costes, para todos
> > los meses, y se dice. Si la ficha no enseña ninguna línea de comisión, se apunta «no aparece» y en las
> > cuentas es 0. Si no hay vía para leer el historial y la plataforma sí enseña la comisión, se resta
> > igual, la que enseñe el día en que Aleks escribe que no hay vía. Antes del freno se mira siempre si la
> > plataforma la enseña, y se apunta con su día; si no es 0, es un coste que se conoce: se programa antes
> > y se resta también en él. Si no es 0, la fórmula de `costes_reales.comision` se programa entonces,
> > antes de la lectura o, si los costes llegan después de un «gana, PROVISIONAL», como dice
> > `mientras_no_este_leido`.
>
> La nota de F8:
>
> NOTA del 2026-12-23 (`trabajo/huso-libro-nas100`; no cambia la frase): el ADR del huso ya existe: es
> ADR-0104. La comprobación la hace `scripts/velas_nas100.py precios`, que dice sí o no y, si es no, dice también qué regla falla
> (entrada, salida o stop) y en cuántas filas; eso lo aprobó Aleks en el encargo de esa rama. Las filas
> sin llenar no entran.
>
> ## Sobre cómo se lee el vídeo
>
> **F18. Quién lee, y cómo se vuelve al vídeo.**
>
> > La hora, el lado, la entrada y el stop los leen dos lectores por separado, solo con las imágenes. Si
> > no coinciden, miran la imagen de al lado. Si siguen sin coincidir en la hora, se prueba la forma
> > siguiente de `margen_de_hora`; en otro dato, ese dato queda sin leer en la imagen. Si la hora, o que
> > se llenó, sale solo de la voz, la sesión lo lee en la transcripción, solo el trozo de la entrada y sin
> > leer cómo acaba. Con el libro abierto, la hoja cerrada no se cambia. Aparte de lo que vuelve a mirar
> > otro lector y de `cuando_vale.reabiertas`, se vuelve al vídeo para dos cosas, las filas sin pareja y
> > la segunda pasada de F6, y solo a instantes que localice la voz o una hora del gráfico apuntada antes
> > de abrir el libro. Puede volver cualquiera y las veces que haga falta; cada vuelta se apunta, también
> > la que no encuentra nada, y lo ya apuntado no se cambia. Si al volver aparece una llenada que no
> > estaba apuntada y casa con una fila sin pareja, la fila toma el estado que salga; si no tiene fila,
> > solo se dice, y no cuenta en `sin_fila`. Una fila que no se localiza es NO APARECE si el vídeo enseña
> > su hora, y si no, queda sin comprobar, como no localizada; se dice cuántas hay de estas.
>
> ## Sobre lo que dice el resultado
>
> **F17. Qué dice cada palabra, y qué no dice.**
>
> > Vale salga lo que salga, y no cambia ninguna regla. (1) La cifra es la media por operación: cada una
> > pesa lo mismo, tenga el stop que tenga y caiga en el día que caiga. (2) El percentil sale de repetir
> > el cálculo muchas veces barajando los días, y es el resultado que solo ese tanto por ciento de las
> > veces queda por debajo. El 5 % es el margen que se pidió, no una garantía: baraja días y no meses,
> > habla de los meses de 2024 que se leyeron y no mide cuánto cambia la estrategia de un mes a otro. (3)
> > EURUSD fue la primera vez que se midió si el trader gana con costes, y no salió «gana». El NAS100 es
> > la segunda. El intento, si lo hay, será la tercera y la última. Se cuentan siempre juntas, y ninguna
> > borra a otra. La frase del ADR-0103 sobre las dos medidas se escribe igual, junto a la lectura del
> > intento. (4) «No concluyente» quiere decir que con estos meses no se sabe; no es «no gana» ni «casi
> > gana». Se dan los dos percentiles y la causa que imprime el comando. Lo cerca que quedó no se cita
> > como motivo. Si se gasta el intento con meses nuevos, es por ADR-0103, punto 4, y no porque quedara
> > cerca. No se escribe que con más meses saldría. (5) «Sigue» solo quiere decir que no se cumplió todo
> > lo que hace falta para parar. No se cita como señal ni adelanta ningún gasto. Si el freno para, se
> > escribe «no gana, por el freno, con dos meses». (6) Si el freno no se llegó a mirar, el informe dice
> > por qué, y un «gana» vale igual: el freno solo puede quitar, y el listón no se bajó por tenerlo. Si se
> > miró, junto a la media final se escribe que pasó por un freno y que no está corregida por eso. (7) La
> > cifra es del trader, operando a mano en un replay. No dice que el bot vaya a repetirla, y no trae ni
> > deslizamiento ni swap. Las tres cosas se escriben junto a un «gana».
>
> ================ ANEXO D · LO QUE AÑADE EL CONSULTOR (sigue al del encargo; Aleks lo aprueba al pegar esto) ================
>
> El punto 1 del encargo cambia: donde dice «sin tocar ninguna otra», valen el 24 y el 25.
>
> 19. Volver atrás solo para dibujar sigue siendo la única pasada. Lo contestó Aleks en la 1 de la hoja 8, y faltaba decirlo aquí.
> 20. No cuenta como borrada la entrada que se sabe que se llenó, a qué hora y de qué lado.
> 21. En una reabierta vale el aviso de cierre para saber cuándo se cerró.
> 22. Si los dos lectores no coinciden, miran la imagen de al lado; si siguen sin coincidir, en la hora se prueba la forma siguiente de leerla, y en otro dato, queda sin leer.
> 23. Si el que vuelve a mirar una dudosa no lee la hora, se usa la del primero.
> 24. Volver a poner «igual» una orden que la plataforma quitó es del mismo lado y con la entrada y el stop a 1,5 puntos o menos.
> 25. Lo que vale al volver para dibujar vale también al volver para repetir una rechazada, y lo que no vale, tampoco.
> 26. (Contestada por Aleks: «cerrar», apartado 1.)
> 27. «Más segura» se mira en este orden: primero, la que se apuntó que se llenó; después, la que no es dudosa por ninguna otra cosa.
> 28. «La última del vídeo» vale cuando todas las que empatan son del mismo lado. Si empatan de los dos lados, vale lo que Aleks contestó el 24-dic: la primera de todas ellas.
> 29. Una operación que no se sabe si se llenó casa la última, también a la medianoche.
> 30. Al confirmar un CONTRADICE sin entrada legible, la hora se mira igual que en los demás: si el otro lector no la lee, basta el lado.
> 31. Si aparece al volver al vídeo una operación sin fila, no cuenta en sin_fila, pero se dice.
> 32. medidas.misma_apuesta dice cómo se cuentan las filas iguales, y F3 dice si el mes vale: no se contradicen.
> 33. Solo para la cuenta de operaciones de un día, en sin_fila, una apuesta cuenta en el libro por sus filas llenadas, y en el vídeo por cada llenada; en todo lo demás sigue siendo una.
> 34. Cuando las filas del libro de un mes dicen que otro está recorrido en parte, a ese otro se le aplica lo que ya dice el yaml: si no ha empezado, ya_operado_o_recorrido_en_nas100; si ya empezó, declaracion_tardia.
> 35. Lo del trozo saltado vale para una fila que no se localiza; la que sí se encuentra se queda con su estado. «Sin grabar» es la misma cuenta que la de una fila sin vídeo a su hora.
> 36. Para saber si volver atrás gasta el día, cuenta la hora del gráfico en que pone, quita o cambia la orden, en el horario que declaró.
> 37. Antes del freno se mira siempre si la plataforma enseña comisión, y se apunta con su día.
> 38. F14 la cumple también, sin historial o antes del freno, quien lance el comando.
>
> ================ ANEXO E · LAS PREGUNTAS Y SUS OPCIONES, para la tabla de ADR-0105 ================
>
> En las dos hojas, algunas opciones llevaban a la vista la marca [enmienda] o [programa], que solo decía que pedían cambiar la regla fija o el programa.
>
> HOJA 8 (2026-12-24, de 11:49 a 11:56; sin recomendación):
> - salto. En su horario, el reloj avanza más de una hora y ese rato no se ve. ¿Cuenta como día sin vídeo? Se aplica · solo dentro de una misma grabación · no se aplica. → No se aplica.
> - vela. Si en «salto» la respuesta es «no se aplica», se escribe «no toca». Si no: el gráfico avanza más de una hora con una sola vela, ¿es un salto? Es un salto · no es un salto. → No toca, por la respuesta anterior.
> - 1. Volvió atrás dentro de lo que grababa. ¿Esa vuelta forma parte de la única pasada? Es la única pasada · no lo es · solo la repetida (sí cuando vuelve solo para dibujar o solo para repetir la orden rechazada). → Solo la repetida.
> - 2. Una operación se llenó, se borró al volver atrás, la repitió ese día del mismo lado y se llenó otra vez. ¿Cuántas son? Dos · una por día, solo al contar cuántas hubo ese día · una, para todo. → Dos.
> - 3. Al volver atrás quedó otra vez abierta una operación ya cerrada. ¿Se compara la salida del vídeo con la del libro? Se mira · no se mira. → Se mira. Y si no coinciden, preguntado en el chat a las 11:55 con tres opciones: solo se dice.
> - 4. Solo si en la 2 se contesta «una»: ¿cuál de los intentos vale? El primero · el último. Si no, «no toca». → No toca, porque en la 2 contestó «dos».
> - 5. Volvió atrás, y no solo para dibujar, no tocó ninguna orden hasta que el replay alcanzó otra vez el punto donde estaba, y después puso, quitó o cambió una. ¿Cuenta como día sin vídeo? Todo el día · hasta alcanzar. → Hasta alcanzar.
> - 6. Un día con vídeo cuenta como sin vídeo por un salto o por volver atrás. ¿Sus operaciones se apuntan como sin grabar? Suman · no suman. → Suman.
> - 7. Al volver atrás se borró una entrada y no la repitió. ¿Entra en la cuenta de las que daba por válidas y no tomó, quitó o borró? (No es este caso si se sabe que se llenó, a qué hora y de qué lado.) Cuenta · no cuenta. → Cuenta.
> - repetida. La plataforma rechazó una orden, y ese día volvió atrás y puso la misma. ¿Cuenta como día sin vídeo? Sí cuenta · no cuenta; y, si quiere, un límite de minutos. → No cuenta, sin límite.
>
> HOJA DE DECISIONES (2026-12-24, 14:19 y 14:20):
> - G, con recomendación del consultor («sí»). ¿Dejan de contar los minutos en que FTMO tiene cerrado el Nasdaq? Sí · no. → Sí.
> - H, con recomendación del consultor («firmarla»). La frase F17, con cuatro puntos. Firmo · no firmo. → La acepta y pide más matices; de ahí salen los siete.
> Las demás, sin recomendación:
> - lado. Se ve una compra y él dice «venta». Manda lo visto · manda lo dicho · ninguno. → Manda lo visto.
> - lectores. Cuántos leen cada operación. Uno · dos. → Dos.
> - escucha. Una hora, o que se llenó, sale solo de la voz. ¿Quién lo da por bueno? Aleks · la sesión. → La sesión.
> - buscar. Con el libro abierto, a qué momentos se vuelve. Solo la voz · la voz o una marca. → La voz o una marca.
> - volver. Quién y cuántas veces. Quien no conoce la fila, una sola vez · cualquiera, las veces que haga falta. → Cualquiera.
> - rato. De un día solo hay vídeo de un rato. Cuenta como grabado · no cuenta. → Cuenta.
> - otro-dia. El otro lector la lee en otro día. Es lo mismo · no es lo mismo. → No es lo mismo.
> - sin-hora. El otro lector lee la misma entrada y no la hora. Es lo mismo · no es lo mismo. → Es lo mismo.
> - cambio-de-lector. El otro lector lee mal alguna de relleno. Vale el primero · vale el primero que lea bien. → Lo dejó al consultor, que aplicó la letra de F11: vale el primero.
> - sin-llenar-sin-ver. Una orden sin llenar que ni se ve ni se dice. ¿Cuenta como fila sin comprobar en los porcentajes? Entran · no entran. → No entran.
> - otro-lado. Cuántas del lado contrario casan con un grupo de filas idénticas. Una sola · tantas como filas. → Tantas como filas.
> - apuesta-a-medias. Un grupo de dos filas ya casó con una. ¿Queda sitio? Tiene una fila libre · no tiene. → Lo dejó al consultor, que aplicó la letra del yaml: tiene una fila libre.
> - medianoche. Se lee 23:59 y el libro pone 00:00:10 del día siguiente. Casa · no casa. → Casa.
> - coincide-dudosa. Una operación dudosa que casa con su fila. Va a sin comprobar · no va. → «Va, pero comprobar», aclarado a las 14:20: antes la vuelve a mirar otro lector.
>
> EN EL CHAT, a las 18:11 del 2026-12-24, sin recomendación:
> - mezcla. Dos filas idénticas de compra; una compra casa y sobra una venta llenada. Contradice · manda la más segura. → Manda la más segura.
> - medianoche entre meses. Se ve a las 23:59 del último día y su fila es ya del mes siguiente. ¿Se da por buena? Sí · no. → Sí.
> - R4. La ficha no enseña ninguna línea de comisión. En las cuentas: «0» · «no aparece». → «0».
> - HC-6. No hay precios guardados y la plataforma enseña la comisión. Se resta · no se resta nada. → Se resta.
> - HC-9. Qué horario se usa para los costes. El que esté escrito el día en que se leen · el del primer mes que se compruebe. → El del primer mes.
>
> EN EL CHAT, a las 20:14 y a las 20:30 del 2026-12-24, sin recomendación:
> - empate, en una mezcla con las dos igual de seguras. La que casa · la que contradice · la primera del vídeo. → La primera del vídeo.
> - día gastado. El martes vuelve al lunes y pone una orden. ¿Qué día se gasta? El de la orden · aquel desde el que volvió · los dos. → Aquel desde el que volvió.
> - otra vuelta. ¿Importa si la vuelta atrás que no vale la dice él o la enseña el vídeo? Da igual · no da igual. → Da igual. Es la que contestó sabiendo qué le pasaría a julio con cada opción.
>
> EN EL CHAT, a la 1:47 del 2026-12-25, sin recomendación:
> - mes de nuevo. Llega al día 10, vuelve al 1 y empieza otra vez. Una vuelta atrás más · un mes que ya había recorrido antes. → Una vuelta atrás más.

## Respuesta del consultor a la entrega: la orden de cierre (2026-12-25)

Recibida hacia las 14:31 de Lima (`date`, 14:31:14 en la primera orden). Copiada tal cual, sacada por un guion del
mensaje de la sesión.

> ORDEN DE CIERRE de trabajo/enmienda-respuestas-nasdaq (2026-12-25), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40v-enmienda-respuestas-nasdaq. Mensaje del merge: «merge trabajo/enmienda-respuestas-nasdaq: la cuarta enmienda del criterio en NAS100, con las respuestas de Aleks y sus frases (ADR-0105)».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. De docs/plan/HOJA-DE-RUTA.md se lee y se edita solo, por número de línea, R4.11 (476 a 482). Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA. Al lado corren diagnósticos sin rama: no commitean; si ves en el árbol algo que no es tuyo, PARADA. Los make check, con el turno (TURNO-EJECUCION) cogido: cogerlo, ejecutar y soltarlo van en llamadas separadas, y solo se suelta si se vio que tu mkdir salió bien.
>
> NO CAMBIA NADA QUE SE EJECUTE NI NINGUNA REGLA: docs/plan/PREMISA-NASDAQ.yaml sigue con sha256 b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c, y docs/plan/PREMISA-NASDAQ-FRASES.md, con da510766ab62ecc5a2dd27363416f05035317480fc9f2c5067644f9bf07f20f0.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el run 51828675988 es de 458bfe8b y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si trae otro fallo que test_state_check_ok_on_real_repo, PARADA.
>
> 1.2 LO QUE PEDÍAS DECIDIR.
> 0. una_a_una y misma_apuesta: opción (a), no se contradicen. misma_apuesta es la regla particular. Lo que falta es el caso 16.
> 1. El lector limpio: lo lanzó el consultor desde su propia sesión el 2026-12-25, con los dos ficheros y nada más. Tampoco fue del todo en frío: también le llegó, sin pedirlo, el mensaje reciente de la conversación, con tu mensaje final. Ese mensaje dice que quedan dieciséis casos, sin decir cuáles, y recomienda confirmar que una_a_una y misma_apuesta no se contradicen; sobre ese punto, su lectura no cuenta como independiente. No se lanza otro: con este han leído el texto nuevo tres, y el primero leyó el borrador. El consultor no ve en lo que encontró nada que pida tocar el yaml. Lo que ya decide la letra se deja fuera, y lo demás es 1.3. Su informe no se pega, por lo mismo que los otros; lo guarda el consultor.
> 2. Los casos de §3.4: opción (a). El consultor se los pregunta a Aleks sin decirle qué le hace a un mes cada opción, y entran como frases nuevas, en su rama, sin tocar el yaml y antes de abrir ningún vídeo.
> 3. La redacción: opción (a), se deja.
>
> 1.3 LOS CASOS DE §3.4. Quedan veintiuno: quince de los tuyos y seis nuevos. La entrada de la sección lo dice así, con de dónde salen: los lectores, la lista de cambios del programa del vídeo (17 a 19) y el lector del consultor (20 a 22).
> a) El 7 sale y su número no se reutiliza, porque lo decide la letra: `cuando_vale.estados` remite a VOZ-ENERO-2024.md, §3.0, y allí NO APARECE es no tener «caja, marca ni voz a su hora»; aquí hay caja. Así que la fila queda sin comprobar (`las_demas_filas`), que era la (a); donde F18 diría otra cosa, manda el yaml. La sección lo dice en una línea.
> b) Tres opciones salen. En el 1 (i), la (c), porque `margen_de_hora` dice que, si la hora no se lee, la fila queda sin comprobar. En el 5, la (c), que es la (a) si el vídeo no lo enseña. En el 6, la (a), por F5 («una fila es de una sesión sin grabar […] si a la hora de su entrada no hay vídeo»), y las otras dos pasan a ser (a) y (b); lo más cercano: F5 y `las_demas_filas`. Y al 14 se le añade lo más cercano: F18, «en otro dato, ese dato queda sin leer en la imagen».
> c) El 11 gana otra parte: (ii) el vídeo enseña que quita una entrada y nadie dice por qué. Mismas opciones. Lo más cercano: F12, «y por qué».
> d) Los nuevos van detrás del 16 y delante de «Dos que señaló un lector…», tal cual:
> 17. **Dos operaciones junto a la medianoche y dos filas**, las cuatro del mismo lado. Las operaciones, a las 23:59 y a las 00:01; las filas, a las 00:00:50 y a las 00:02:30, ya del día siguiente. Sin contar los segundos, la de las 00:01 está a un minuto de cada fila. (a) La de las 00:01 casa con la primera fila, y la de las 23:59, con ninguna; (b) la de las 23:59 casa con la primera, y la de las 00:01, con la segunda. Lo más cercano: `una_a_una`, sobre la medianoche, y F3, «valen primero los que casan más operaciones».
> 18. **Los dos lectores leen la hora por formas distintas.** Uno, en el reloj de la plataforma, que admite un minuto; el otro, entre dos marcas del eje, que admite más. Para decir si vieron la misma hora: (a) vale el margen mayor; (b) el menor. Lo más cercano: F11, «dentro de `margen_de_hora`».
> 19. **Una operación de un día de otro mes, con filas de ese día en el libro.** (i) Solo encajaría con una fila de su mismo lado que está lejos en la hora. (ii) Solo encajaría con una fila cercana en la hora, pero del lado contrario. En cada una: (a) se empareja; (b) se queda sin fila. Lo más cercano: `una_a_una` y `medidas.fila_de_otro_mes`.
> 20. **Los dos lectores casi coinciden.** Uno lee la entrada en 19.850,2 y el otro en 19.851,4; o la hora con una vela de diferencia. (i) (a) Coinciden, si la diferencia es de la tolerancia de la entrada o menos, o cabe en `margen_de_hora`; (b) no coinciden. Si es (b), el 18 solo queda para el otro lector de F11. (ii) Si coinciden, se compara con el libro: (a) la del primero que leyó; (b) la que salga al mirar los dos juntos la imagen otra vez, sin el libro delante. Lo más cercano: F18, «Si no coinciden», y F11.
> 21. **Se ve otra condición de la sesión que no es la pedida.** (i) Velas suavizadas activadas; (ii) otro apalancamiento; (iii) otro capital. En cada una: (a) se dice y nada más; (b) se trata igual que el spread y la comisión. Lo más cercano: `comprobado_si_se_cumplen_las_siete.condiciones`, que no las nombra, y `lectura.meses_que_no_valieron`, «cualquier otra se declara como otra».
> 22. **La voz cuenta más operaciones de las que se encuentran.** Dice «ya van tres hoy», y se localizan dos. La tercera: (a) se apunta como llenada, sin hora; (b) se apunta como que no se sabe si se llenó; (c) no se apunta, y se dice. Lo más cercano: `sin_fila`, «el vídeo o la voz dan con seguridad más operaciones», y F18.
> e) Al final de la sección, tal cual: «Cinco más que salieron después tampoco están, porque los decide la letra: un día de mercado que ningún vídeo enseña, que es un día sin vídeo también si el reloj lo salta (`sin_grabar_o_sin_voz`, VOZ-ENERO-2024.md §3.0 y F5); algo que solo se dice (el lado vale, por `cuando_vale.estados` y VOZ-ENERO-2024.md §3.0; la entrada y el stop, no, por F18, que solo saca de la voz la hora y que se llenó); más operaciones que filas en un día de otro mes (F10); un total que se ve o que él dice (F1); y una sesión que se quedó sin grabar en la misma pasada (`las_demas_filas` y F2). Si Aleks quisiera otra cosa, sería un cambio y no un hueco. Y dos se le preguntan más adelante, antes del freno: qué pasa con un caso nuevo de un mes que ya lo pasó (F1 y `lectura.caso_no_previsto`), y cuánto se espera a la vía de los costes antes de escribir que no la hay.»
> f) La deuda de los «dieciséis casos» de docs/state/DEUDA.md pasa a decir veintiuno, y nombra los dos de antes del freno.
>
> 1.4 LA NEGATIVA QUE FALTA. La de hacia las 13:38, posterior a tu último commit, va ahora a «Negativas de la guardia» del informe, con su hora, el comando, lo que dijo y lo que hiciste.
>
> 1.5 DESVIACIONES: aceptadas las seis. Que los dos lectores no fueran en frío es culpa de la respuesta del consultor a la PARADA 1, que pidió desde dentro de la sesión algo que desde ahí no se puede conseguir. NEGATIVAS: ninguna rodeó un control.
>
> 1.6 LAS LÍNEAS 120, 124 y 140 DE DEUDA.md se quedan como las dejó la rama. Su texto de main va literal a HISTORIA, bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/enmienda-respuestas-nasdaq (<fecha>)», con D5 del encargo y esta orden como motivo (docs/state/README.md). La de los casos sin decidir nació en esta rama y no lo necesita.
>
> 1.7 Un solo commit sellado. No cambia nada que se ejecute, así que la orden no pide otro run. Si ya no es 2026-12-25, el commit lleva también la fila de HOLDOUT del día (RITUAL.md). Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA. R4.11, «Estado»: el texto que propones en «Para la orden de cierre», tal cual.
>
> B. NEXT ACTION. La fecha de «AHORA» pasa a la del cierre. F: el texto que propones, con un cambio: la frase «Antes de abrir ningún vídeo, Aleks contesta los casos de ENMIENDA-RESPUESTAS-NASDAQ.md, §3.4.» pasa a «Antes de abrir ningún vídeo, las respuestas de Aleks a los casos de ENMIENDA-RESPUESTAS-NASDAQ.md, §3.4, entran como frases nuevas en su propia rama, y el programa del punto (1) las cumple también.» Lo que sale va a HISTORIA con su texto literal, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA: nada más que lo que ya trae la rama con 1.3.
>
> D. ERRORES-RECURRENTES. En la fila de la rama, lo del revisor (sus dos pasadas: 0 bloquea, 4 importa, 4 menor) con las dos faltas de lectura que propones; la frase del lector acaba así: «se lanza desde una sesión nueva, sin mensajes antes». Y del consultor: 0 bloquea, 3 importa, 1 menor. Afirmaciones de la 0.0: 7; 6 CIERTAS, 1 MATIZ, ninguna FALSA. Los recuentos, C1 a C4 y las afirmaciones van en la tercera columna; las lecciones y lo que se le escapó al revisor, en la cuarta.
> - C1 (importa): el encargo traía un texto de reglas que había pasado cuatro auditorías, y un lector que no lo conocía encontró catorce casos que no decidía. Los auditores comprobaban si el texto era fiel a las respuestas, no si bastaba para aplicarlo. Lección (consultor): un texto de reglas lo lee en frío alguien que solo lo ve a él, antes de entregar el encargo. Y si tiene que ser del todo en frío, se lanza desde una sesión nueva: a cualquier agente de una sesión empezada le llega el mensaje reciente.
> - C2 (importa): la lista de lo que añadía el consultor y nadie había preguntado (ANEXO D) no estaba completa; faltaban once detalles: cinco los vio la sesión en la PARADA 1 y seis, el revisor. Lección (consultor): esa lista se saca comparando el texto nuevo con el de main, frase a frase, y no de memoria.
> - C3 (importa): tres deudas reescritas en la rama, sin su entrada REESCRITA ni la orden que pide docs/state/README.md.
> - C4 (menor): casos u opciones de §3.4 que ya decide la letra: el 7, la (c) del 1 (i) y la (a) del 6. Causa: el primer lector no podía abrir VOZ-ENERO-2024.md, §3.0, al que remite `cuando_vale.estados`. Lección: antes de preguntar un caso se contrasta también con los textos a los que remite la regla.
> - Al revisor se le escaparon C3 y C4.
>
> E. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.
