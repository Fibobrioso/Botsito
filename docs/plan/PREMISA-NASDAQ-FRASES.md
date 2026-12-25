# Las frases que firma Aleks para la premisa en el NAS100

**Qué son.** Decisiones pequeñas de Aleks sobre cosas que `docs/plan/PREMISA-NASDAQ.yaml` no dice, por
la vía que el propio yaml prevé: `lectura.caso_no_previsto` deja que Aleks decida por escrito lo que
falte, si lo hace antes de que nadie lea ninguna cifra de R. Las aprobó el 2026-12-22, al pegar el
encargo de `trabajo/enmienda-premisa-nasdaq` (D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23,
al pegar la orden de cierre; F17, F18 y los cambios de F3, F5, F10, F11, F13 y F14, el 2026-12-24 y el
2026-12-25, al contestar dos hojas y unas preguntas más, y su texto, al pegar el encargo de
`trabajo/enmienda-respuestas-nasdaq` y la respuesta a su PARADA 1 (ADR-0105). Los nombres en letra de
código son claves del yaml.

**Qué no pueden hacer.** Ninguna cambia el yaml: si una frase y el yaml dicen cosas distintas, manda el
yaml. No las fija ningún sha256.

**Quién las usa.** La rama de entrada de cada mes las cumple y las cita por su número. F13 y F14 las
cumple la rama que lea los costes de US100.cash; F14 la cumple además, sin historial o antes del freno,
quien lance el comando.

## Sobre quién decide y cuándo

**F1. Quién es «nadie».**

> En `caso_no_previsto`, nadie es nadie del proyecto (Aleks, el consultor, la sesión y sus agentes), y
> no el trader. Todo caso se le pregunta a Aleks sin decir si la operación o el mes ganó o perdió; si al
> decidir ya lo sabe, cuenta como leído. Ver cómo acaba una operación al comprobar el vídeo no es leer
> una cifra de R; ver un total, una media o la R de la medida, sí. La palabra del freno, la de la
> lectura y N no son una cifra de R. Un caso que salga después de ver el vídeo o el libro de un mes no
> quita ni cambia filas: o entran como están, o cae el mes. Un caso que toque un mes que ya entró en el
> freno o en la lectura es tardío; en otro mes, no. Si la lectura ya se dio, vale tal como se imprimió,
> un «gana» suyo pasa a «no concluyente» a mano, en el informe, y el comando no se relanza con menos
> meses, porque un mes solo saldría por resta.

**F2. Los plazos.**

> Un mes que Aleks pide y que el trader no dice por escrito haber empezado en 14 días es no válida, por
> no entregar en plazo y con 0 días operados. Ese plazo cuenta desde que se pide por escrito, o desde que
> el mes anterior se entrega, cae o se salta, lo que sea más tarde. En este y en los de `meses.plazo`, el
> día en que se pide es el 0, y vale hasta que acabe el 14, hora de Madrid; volver a pedir no lo
> reinicia. Lo que Aleks pide de palabra lo escribe ese mismo día. La captura de la configuración también
> tiene ese plazo. Si al acabar han llegado el libro y solo una parte del vídeo, se comprueba con lo que
> haya, y una sesión que falte cuenta como sin grabar. Si el trader escribe que no sigue, los meses sin
> entregar son no válida ese día, por no entregar en plazo.

## Sobre el vídeo contra el libro

**F3. Qué es una operación segura, y los empates.**

> Una operación es segura si, antes de ver el libro, se apuntó que se llenó; «con seguridad», en
> `sin_fila`, es eso. Las que no se sabe si se llenaron no entran en el reparto de `una_a_una`: se casan
> después, con las filas que queden y solo dentro de `margen_de_hora`, también a la medianoche, como en
> `una_a_una`, y detrás de las llenadas del otro lado; su fila queda sin comprobar, no es encontrada, NO
> APARECE ni CONTRADICE, y sigue en el total. En el reparto valen primero los que casan más operaciones;
> entre esos, el de menos distancia total en minutos; si empatan, el que deja menos operaciones fuera de
> `margen_de_hora`; después, el que respeta el orden del reloj; y al final, la fila más temprana. Un
> empate entre operaciones del mismo minuto nunca deja el mes sin decidir: las filas que cambien de
> estado quedan sin comprobar. Si en todos los repartos empatados queda alguna CONTRADICE que no sea
> dudosa, se cuenta una, en la más temprana de esas filas. Se nombran, con su número de fila, las
> apuestas que casaron con más de una orden del vídeo, y las filas del mismo lado, la misma entrada y el
> mismo stop que entran a un minuto o menos una de otra. Se mira lo que el trader dejó en
> `operativa.escrito_del_trader`: si eran partes de un mismo riesgo, entran como están; si cada una
> llevaba el riesgo entero, o a una le falta su fila, el mes es no válida; si el escrito no lo dice, lo
> decide Aleks antes de leer nada, sin saber si ganaron. Una llenada que se queda sin fila de su lado
> casa después con una fila libre del otro lado de ese día, solo dentro de `margen_de_hora`, y es
> CONTRADICE. Una apuesta con más filas que operaciones tiene libres las que le sobran, también si ya
> casó con alguna, y casa con tantas como le sobren. Lo de la medianoche de `una_a_una` se mira antes
> que las filas de su lado fuera de `margen_de_hora` y que las del otro lado. Cada intento de una
> operación borrada al volver atrás y repetida cuenta como una operación, sean dos o más. En
> `deja_entradas_sin_tomar`, «ese mismo día» es el del gráfico en que estaba la entrada, no el de la
> grabación ni aquel desde el que se vuelve. En una apuesta que acaba con varias operaciones manda la
> más segura: antes la que se apuntó que se llenó que la que no se sabe, y entre dos iguales en eso, la
> que no es dudosa por ninguna otra cosa. Si varias empatan también en eso, se mira de qué lado son las
> que empatan: si son todas del mismo, manda la que sale la última en el vídeo; si las hay de los dos,
> la que sale la primera, sea del lado que sea; la apuesta queda con el estado de la que manda. Si el
> lado que se ve y el que se dice no son el mismo, manda el que se ve.

**F4. Cómo se lee la hora.**

> Es hora redondeada la dicha con un minuto múltiplo de cinco, también en punto, y cuarto, y media o menos
> cuarto, o como aproximada. No sitúa la operación, ni cuando casa; se decide antes de mirar la fila. Un
> aviso o un reloj da la hora exacta solo si se ve el momento en que se llena la orden, y con su huso
> medido contra el eje; si no, se cuentan velas. El borde de la caja y el aviso de cierre no dan la hora.
> Con marcas, la distancia se cuenta en velas de la caja, desde la hora estimada entre las dos. El minuto
> se cuenta sin los segundos. El día de una operación es el de Madrid, aunque el eje vaya en otro huso.

**F5. Sobre qué filas se cuenta.**

> Las filas cuya hora enseña el vídeo son las encontradas, las CONTRADICE y las NO APARECE. Las de
> entrada legible son las COINCIDE, las APARECE con entrada legible y las ENTRADA DESVIADA. Una fila sin
> comprobar no entra en ninguna de las dos cuentas, y sí en el total del mes. Una cuenta con cero filas
> se da por cumplida. Si en el mes no se leyó ninguna entrada o ningún stop, se dice junto al resultado.
> Una fila es de una sesión sin grabar o sin voz si a la hora de su entrada no hay vídeo, o si en ese
> vídeo no se oye al trader en ningún momento. Un hueco del audio, un rato sin texto en un vídeo en el
> que sí se le oye, no es eso: se cuenta aparte y no suma en el 10 %. Los ratos con vídeo, y si en ellos
> se oye al trader, se apuntan en `grabacion`, en el fichero del vídeo; si la causa de una fila dice
> otra cosa, la fila cuenta como sin grabar. Un día sin vídeo es uno de mercado que ningún vídeo enseña,
> tenga filas o no; y un día cuenta además como sin vídeo si el trader vuelve atrás y, a una hora del
> gráfico que está en su horario, pone, quita o cambia una orden antes de que el replay alcance otra vez
> el punto del que volvió; cerrar una operación que se reabrió, o moverle el stop, es cambiar una orden.
> Si vuelve a otro día, el que se gasta es aquel desde el que vuelve, no aquel en que pone la orden. No
> lo gasta volver atrás solo para dibujar, ni solo para repetir la orden rechazada, como describe
> `meses.condicion` las dos cosas, pase el tiempo que pase entre el rechazo y la vuelta. Las filas de un
> día gastado así suman también en el 10 % de filas sin grabar, y no cambian de estado. Un salto del
> reloj hacia delante no hace que un día cuente como sin vídeo, pero una fila que no se localiza y cuya
> hora cae en el trozo saltado es una fila sin grabar. Hay vídeo a la hora de una fila, y el vídeo
> enseña su hora, aunque en ese momento esté en pantalla otro gráfico y no el de la caja. Un día del que
> solo hay vídeo de un rato es un día con vídeo.

**F6. El stop.**

> No se hace ninguna prueba pagada para saber si `initialSL` cambia al mover el stop. En su lugar,
> siempre, las cinco filas de menor D de cada mes se buscan en el vídeo, se lee su stop de apertura y se
> apunta aparte, como segunda pasada. Un stop leído que se aparta del de su fila en más de
> `cuando_vale.tolerancia_entrada_puntos_del_indice` lo decide Aleks antes de leer nada.

**F7. La captura de la configuración, y la unidad del spread.**

> La captura de la configuración la mira solo Aleks. Escribe que es la de esa sesión y copia solo el
> activo, el periodo, el spread, la comisión y el deslizamiento. Si detrás se ve un total, se declara el
> mismo día. Antes de abrir el primer libro se mira en la plataforma, sin operar y sin ver ninguna vela,
> si la casilla del spread del NAS100 dice su unidad. Si dice otra que puntos del índice, el libro no se
> abre hasta otra decisión de Aleks. Si no la dice, su cifra se toma por puntos del índice, y se dice
> junto a la lectura.

**F11. Cómo se apunta y qué se publica.**

> La hora, el lado, la entrada y el stop se apuntan parando el vídeo en la entrada, antes de ver cómo
> acaba, y se cierran con su sha256 antes de abrir el libro. Un CONTRADICE que decide el mes lo confirma
> otro lector que no sabe que lo decide; si deciden entre varios, se confirman todos. Si no ve lo mismo,
> es dudosa, y va a sin comprobar. Ve lo mismo si lee el mismo lado y la misma entrada, a la tolerancia
> o menos, y no consigue leer la hora; si la lee, tiene que ser también la misma, dentro de
> `margen_de_hora`, y del mismo día. Si ninguno de los dos puede leer la entrada, basta el lado, con esa
> misma regla para la hora, también si el otro lector no la lee. A ese lector se le mezclan operaciones
> de relleno; vale el primero que lea, aunque lea mal alguna de relleno, y se dice cuántas leyó mal. Ese
> lector no es ninguno de los que apuntaron el dato. El relleno, que valga el primero que lea y que no
> sea ninguno de los que apuntaron valen también para el otro lector de `cuando_vale.dudosas`; el estado
> lo da esa clave, y si no lee la hora, se usa la del primero. Si se ve que una orden se canceló, manda
> lo que se ve. Una fila llenada cuya orden se ve sin llenar es NO APARECE. Al repo va solo el número de
> fila, el estado y la causa. La declaración se commitea antes de lanzar el comando, y la salida del
> freno va entera al informe, con sus sha256. Antes de la lectura, el revisor compara con git que nada
> de un mes que entró en el freno cambió.

## Sobre cómo se lee el vídeo

**F18. Quién lee, y cómo se vuelve al vídeo.**

> La hora, el lado, la entrada y el stop los leen dos lectores por separado, solo con las imágenes. Si
> no coinciden, miran la imagen de al lado. Si siguen sin coincidir en la hora, se prueba la forma
> siguiente de `margen_de_hora`; en otro dato, ese dato queda sin leer en la imagen. Si la hora, o que
> se llenó, sale solo de la voz, la sesión lo lee en la transcripción, solo el trozo de la entrada y sin
> leer cómo acaba. Con el libro abierto, la hoja cerrada no se cambia. Aparte de lo que vuelve a mirar
> otro lector y de `cuando_vale.reabiertas`, se vuelve al vídeo para dos cosas, las filas sin pareja y
> la segunda pasada de F6, y solo a instantes que localice la voz o una hora del gráfico apuntada antes
> de abrir el libro. Puede volver cualquiera y las veces que haga falta; cada vuelta se apunta, también
> la que no encuentra nada, y lo ya apuntado no se cambia. Si al volver aparece una llenada que no
> estaba apuntada y casa con una fila sin pareja, la fila toma el estado que salga; si no tiene fila,
> solo se dice, y no cuenta en `sin_fila`. Una fila que no se localiza es NO APARECE si el vídeo enseña
> su hora, y si no, queda sin comprobar, como no localizada; se dice cuántas hay de estas.

## Sobre el libro

**F8. Los precios, contra las velas del mes, y el huso.**

> Antes de lanzar el comando, la rama de entrada comprueba que cada entrada, y cada salida del mismo mes,
> cae entre el mínimo y el máximo de las velas del mes, todo en puntos del índice y el libro con el
> `precio_por_punto` que se declara, con un margen de la décima parte de esa diferencia, y que ningún stop
> está más lejos de su entrada que esa diferencia. Dice solo sí o no. Si es no, el comando no se lanza y
> se sigue `si_el_comando_para`, como si hubiera parado. Antes que eso se mide el huso del libro, como
> diga su ADR (previsto, el 0104). Sin él no se abre ningún libro.

NOTA del 2026-12-23 (`trabajo/huso-libro-nas100`; no cambia la frase): el ADR del huso ya existe: es
ADR-0104. La comprobación la hace `scripts/velas_nas100.py precios`, que dice sí o no y, si es no, dice
también qué regla falla (entrada, salida o stop) y en cuántas filas; eso lo aprobó Aleks en el encargo
de esa rama. Las filas sin llenar no entran.

**F9. El formato, y los meses que caen.**

> Si el fichero es el original de la plataforma y el lector no lo admite, por textos compartidos o por ser
> un CSV, se arregla el lector, en su rama y antes de leer nada, y no es una parada del libro; el fichero
> no se abre en Excel ni se convierte. Si hace falta después del freno, no cuenta como cambiar el comando
> solo si el freno, relanzado con su misma declaración, sale igual byte a byte. Si un mes cae por cómo
> escribe la plataforma, no se pide otro hasta que Aleks decida. Un mes que cayó no vuelve. «Saltado» no
> es un estado de `cuando_vale`: es el de un mes que no se mide, por `ya_operado_o_recorrido_en_nas100`;
> con él, con comprobado y con no válida, un mes de la lista está declarado. Los días operados de un mes
> que cae son los que tienen fila en su libro; sin libro, los que diga el trader.

La pausa de F9 («no se pide otro hasta que Aleks decida») y el aviso de F16 retrasan el mes siguiente,
pero no lo quitan: según `meses.los_demas`, un mes solo deja de pedirse por el freno, por
`lectura.dos_que_faltan` o por la fecha.

**F10. Un libro por mes, y una sola exportación más.**

> Cada mes va en su sesión y en su libro. Si empieza el mes de nuevo, con ese libro se compara todo lo
> grabado de ese mes, también lo del intento que dejó. Vale el primero que entrega; otro que nadie pidió
> no se abre y se apunta. Solo se pide otra exportación por mes, y antes se miran todas las causas. Una
> llenada sin fila también es causa para pedirla. Volver a exportar porque quedaba una posición abierta
> es terminar el mes, y no gasta esa. Unas filas sueltas de otro mes de la lista quieren decir que ese
> otro mes está recorrido en parte, como dice `meses.condicion`, y se sigue el yaml: si ese mes no ha
> empezado, `meses.ya_operado_o_recorrido_en_nas100`, y si ya empezó, `meses.declaracion_tardia`. Una
> llenada que el vídeo de un mes enseña en un día de otro, y que no tiene fila en el libro, cuenta en
> `sin_fila` como las demás.

## Sobre el trader

**F12. Qué se le pide y qué se le dice.**

> Al entregar cada mes, el trader escribe que no lo ha visto, operado ni recorrido fuera de la grabación,
> ni antes ni mientras, y cuántas entradas que daba por válidas dejó sin tomar, quitó o borró, y por qué;
> sin ese escrito no se abre el libro, y se le pide con el plazo de `meses.plazo`. Exporta el libro con el
> filtro de zona horaria en UTC, ya la primera vez. Al acabar el mes, cierra lo que quede abierto, sin
> pasar al mes siguiente. No cuenta a nadie cómo le va. Del proyecto hacia él va solo qué mes toca,
> siempre de uno en uno, sin decir la causa ni cuántas operaciones hacen falta. Una sola vez, y antes de
> todo, se le pregunta por los cuatro meses, por la grabación de julio, por las entradas que en julio no
> tomó, quitó o borró, por su tiempo y por su operativa, con si cierra por partes o abre más de una orden
> para la misma idea, y se le dice cómo grabar; y se le pide después que las tome todas. Más tarde, solo
> lo que piden el yaml y estas frases, y qué pasó con una sesión que falte por grabar. Cualquier otra duda
> se guarda hasta la lectura.

Si el freno para no hay lectura, y las dudas guardadas se le preguntan entonces, igual que en F15.

**F16. La grabación de julio, antes de abril.**

> Antes de que el trader empiece abril, Aleks revisa la grabación de julio, fuera de Claude Code y sin
> abrir el libro. Mira si hay vídeo de todos los días de mercado; de cada vídeo, solo sus dos primeros
> minutos, si se oye al trader, si se lee la hora del gráfico y si es la sesión del NAS100; y si el spread
> y la comisión salen en alguno o hay captura de la configuración. Apunta cuántos días faltan y nada más.
> Si ve un resultado, lo dice ese día y no lo cuenta a nadie. Si falta más de un día, avisa al consultor
> antes de pedir abril: el mes de julio caería, y hay que arreglar cómo se graba. Al trader se le dice
> solo qué cambiar al grabar.

## Sobre la ficha del mes

**F15. La ficha.**

> La ficha del mes apunta dónde está cada cosa en el vídeo, sin decir cómo acaba nada. Se cierra con su
> sha256 antes de abrir el libro y no entra en el repo. Nadie la abre para otra cosa, ni cuenta nada con
> ella, hasta la lectura y sin un ADR. Si en el vídeo se ve que el trader vuelve atrás o que deja sin
> apuntar una operación, se le dice a Aleks ese día, sin decir cómo acabó.

F15 vale para los campos que sirven para comprobar el mes. Los cinco que solo sirven para después los
admite ADR-0103, punto 7, que dice además que la espera acaba también si el freno para.

## Sobre los costes de FTMO

**F13. El spread.**

> El spread de un mes es la mediana, con un voto por minuto, del spread mediano de los ticks de cada
> minuto, las dos por rango más cercano, como `mediana` de docs/plan/F17-HISTORIAL.yaml. La mediana y
> `cubrir` usan los mismos minutos: los del horario declarado, en días de mercado, con vela de Dukascopy
> y con US100.cash abierto, como dice `costes_reales.cubrir`. Un minuto sin vela de Dukascopy dentro de
> un hueco ni lo alarga ni lo corta, y un hueco no pasa de un día a otro. Se leen siempre los cuatro
> meses de `meses.lista`, se midan o no; si no cubre ninguno, los tres últimos meses completos antes de
> leer el historial que el programa dé por no reservados, nombrados por escrito antes de pedir el primer
> tick; ninguno más. El horario es el del primer mes comprobado, para todos. Los costes se leen antes de
> la lectura, y el freno no espera por ellos; si no se puede, Aleks escribe que no hay vía antes de
> lanzarla. Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes
> desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.

**F14. La comisión.**

> La comisión de US100.cash es la que enseñe la plataforma el día en que se lean los costes, para todos
> los meses, y se dice. Si la ficha no enseña ninguna línea de comisión, se apunta «no aparece» y en las
> cuentas es 0. Si no hay vía para leer el historial y la plataforma sí enseña la comisión, se resta
> igual, la que enseñe el día en que Aleks escribe que no hay vía. Antes del freno se mira siempre si la
> plataforma la enseña, y se apunta con su día; si no es 0, es un coste que se conoce: se programa antes
> y se resta también en él. Si no es 0, la fórmula de `costes_reales.comision` se programa entonces,
> antes de la lectura o, si los costes llegan después de un «gana, PROVISIONAL», como dice
> `mientras_no_este_leido`.

## Sobre lo que dice el resultado

**F17. Qué dice cada palabra, y qué no dice.**

> Vale salga lo que salga, y no cambia ninguna regla. (1) La cifra es la media por operación: cada una
> pesa lo mismo, tenga el stop que tenga y caiga en el día que caiga. (2) El percentil sale de repetir
> el cálculo muchas veces barajando los días, y es el resultado que solo ese tanto por ciento de las
> veces queda por debajo. El 5 % es el margen que se pidió, no una garantía: baraja días y no meses,
> habla de los meses de 2024 que se leyeron y no mide cuánto cambia la estrategia de un mes a otro. (3)
> EURUSD fue la primera vez que se midió si el trader gana con costes, y no salió «gana». El NAS100 es
> la segunda. El intento, si lo hay, será la tercera y la última. Se cuentan siempre juntas, y ninguna
> borra a otra. La frase del ADR-0103 sobre las dos medidas se escribe igual, junto a la lectura del
> intento. (4) «No concluyente» quiere decir que con estos meses no se sabe; no es «no gana» ni «casi
> gana». Se dan los dos percentiles y la causa que imprime el comando. Lo cerca que quedó no se cita
> como motivo. Si se gasta el intento con meses nuevos, es por ADR-0103, punto 4, y no porque quedara
> cerca. No se escribe que con más meses saldría. (5) «Sigue» solo quiere decir que no se cumplió todo
> lo que hace falta para parar. No se cita como señal ni adelanta ningún gasto. Si el freno para, se
> escribe «no gana, por el freno, con dos meses». (6) Si el freno no se llegó a mirar, el informe dice
> por qué, y un «gana» vale igual: el freno solo puede quitar, y el listón no se bajó por tenerlo. Si se
> miró, junto a la media final se escribe que pasó por un freno y que no está corregida por eso. (7) La
> cifra es del trader, operando a mano en un replay. No dice que el bot vaya a repetirla, y no trae ni
> deslizamiento ni swap. Las tres cosas se escriben junto a un «gana».
