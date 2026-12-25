# Encargo · trabajo/enmienda-respuestas-nasdaq

Dado por Aleks (consultor) el 2026-12-25, recibido hacia las 01:57 de Lima (`date`, 01:58:37 en la
primera orden). Copiado tal cual, sacado por un guion del mensaje de la sesión. El ADR que nombra y aún
no existe va declarado en este bloque, como exige `knowledge validate`; sale en el commit que lo crea:

```ids-inexistentes
ADR-0105 — el que manda escribir este encargo; aún no existe
```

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
