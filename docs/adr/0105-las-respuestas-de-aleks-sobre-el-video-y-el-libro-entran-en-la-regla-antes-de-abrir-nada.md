---
status: ACTIVE
date: 2026-12-25
phase: post-F14 (rama `trabajo/enmienda-respuestas-nasdaq`, R4 de la hoja de ruta; antes de que nadie del proyecto abra ningún libro ni ningún vídeo del trader en NAS100)
---

# 0105 · Las respuestas de Aleks sobre el vídeo y el libro entran en la regla antes de abrir nada

> Decisión de Aleks del 2026-12-24 y del 2026-12-25, preguntada y propuesta por el consultor (encargo de
> `trabajo/enmienda-respuestas-nasdaq`). Enmienda ADR-0102, punto 5, y lo que ADR-0103 dice de las frases
> F1 a F16. La redacta la sesión con lo que da el encargo (D3 y sus ANEXOS A a D) y la respuesta a su
> PARADA 1 (sus apartados 1 a 3 y sus ANEXOS A, B, D y E), sin añadir ninguna
> regla: las reglas son el texto de `docs/plan/PREMISA-NASDAQ.yaml` y de
> `docs/plan/PREMISA-NASDAQ-FRASES.md`, y si este ADR y uno de los dos dicen cosas distintas, mandan
> ellos, y de los dos, el yaml. Entra en el mismo commit que la cuarta enmienda del yaml, su huella en el
> test y en el comando, las frases, el cuarto recuadro de ADR-0102 y la nota de ADR-0103.

## Decision

1. **Lo que contestó Aleks entra en la regla ahora**, antes de que nadie abra ningún libro ni ningún vídeo
   del trader en NAS100. Es la cuarta enmienda de `docs/plan/PREMISA-NASDAQ.yaml`, con cambios en las
   frases F3, F5, F10, F11, F13 y F14 y dos nuevas, F17 y F18. Las respuestas y su sitio, en la tabla de abajo.
2. **Lo que añade el consultor y nadie preguntó** son los puntos de la lista que va detrás, más los seis
   detalles que van al final de ella. Aleks aprobó los dieciocho primeros puntos al pegar el encargo; los
   demás, y los textos enteros, al pegar la respuesta a la PARADA 1.
3. **Lo que se sabía al decidir** queda escrito en su apartado, sin adornos.
4. **Lo que no cambia:** los meses, los porcentajes, las tolerancias, los costes mínimos, el remuestreo, el
   freno, la lectura y los límites de cuenta: ninguna cifra. Tampoco cambian `src/`, `knowledge/`,
   `config/` ni la lista `MESES_LEGIBLES_NAS100` de la guardia, y de `scripts/medir_premisa_nasdaq.py`
   cambia solo la huella de la regla.

### Lo que se preguntó, lo que contestó Aleks y dónde queda

Cada pregunta va con sus opciones, tal como las pasa el consultor; las catorce de la PARADA 1, con el texto que
llevan en `docs/validation/ENMIENDA-RESPUESTAS-NASDAQ.md`, aunque a Aleks el consultor se las reescribió en
lenguaje llano. En las dos hojas, algunas opciones llevaban a la vista la marca [enmienda] o [programa], que
solo decía que pedían cambiar la regla fija o el programa. En dos, los minutos en que FTMO está cerrado (G) y
F17 (H), el consultor recomendó que sí; en las demás no recomendó nada.

| La pregunta y sus opciones | Lo que contestó | Dónde queda |
|---|---|---|
| **HOJA 8 (2026-12-24, de 11:49 a 11:56; sin recomendación)** | | |
| salto. En su horario, el reloj avanza más de una hora y ese rato no se ve. ¿Cuenta como día sin vídeo? Se aplica · solo dentro de una misma grabación · no se aplica. | No se aplica. | F5; sale la nota PENDIENTE que iba detrás |
| vela. Si en «salto» la respuesta es «no se aplica», se escribe «no toca». Si no: el gráfico avanza más de una hora con una sola vela, ¿es un salto? Es un salto · no es un salto. | No toca, por la respuesta anterior. | sin regla que escribir |
| 1. Volvió atrás dentro de lo que grababa. ¿Esa vuelta forma parte de la única pasada? Es la única pasada · no lo es · solo la repetida (sí cuando vuelve solo para dibujar o solo para repetir la orden rechazada). | Solo la repetida. | `meses.condicion` |
| 2. Una operación se llenó, se borró al volver atrás, la repitió ese día del mismo lado y se llenó otra vez. ¿Cuántas son? Dos · una por día, solo al contar cuántas hubo ese día · una, para todo. | Dos. | F3 |
| 3. Al volver atrás quedó otra vez abierta una operación ya cerrada. ¿Se compara la salida del vídeo con la del libro? Se mira · no se mira. | Se mira. Y si no coinciden, preguntado en el chat a las 11:55 con tres opciones: solo se dice. | `cuando_vale.usa_solo` y `cuando_vale.reabiertas` |
| 4. Solo si en la 2 se contesta «una»: ¿cuál de los intentos vale? El primero · el último. Si no, «no toca». | No toca, porque en la 2 contestó «dos». | sin regla que escribir |
| 5. Volvió atrás, y no solo para dibujar, no tocó ninguna orden hasta que el replay alcanzó otra vez el punto donde estaba, y después puso, quitó o cambió una. ¿Cuenta como día sin vídeo? Todo el día · hasta alcanzar. | Hasta alcanzar. | F5 |
| 6. Un día con vídeo cuenta como sin vídeo por un salto o por volver atrás. ¿Sus operaciones se apuntan como sin grabar? Suman · no suman. | Suman. | F5 |
| 7. Al volver atrás se borró una entrada y no la repitió. ¿Entra en la cuenta de las que daba por válidas y no tomó, quitó o borró? (No es este caso si se sabe que se llenó, a qué hora y de qué lado.) Cuenta · no cuenta. | Cuenta. | `operativa.deja_entradas_sin_tomar` |
| repetida. La plataforma rechazó una orden, y ese día volvió atrás y puso la misma. ¿Cuenta como día sin vídeo? Sí cuenta · no cuenta; y, si quiere, un límite de minutos. | No cuenta, sin límite. | F5 y `meses.condicion` |
| **HOJA DE DECISIONES (2026-12-24, 14:19 y 14:20)** | | |
| G, con recomendación del consultor («sí»). ¿Dejan de contar los minutos en que FTMO tiene cerrado el Nasdaq? Sí · no. | Sí. | `costes_reales.cubrir` y F13 |
| H, con recomendación del consultor («firmarla»). La frase F17, con cuatro puntos. Firmo · no firmo. | La acepta y pide más matices; de ahí salen los siete. | F17 |
| **Las demás, sin recomendación** | | |
| lado. Se ve una compra y él dice «venta». Manda lo visto · manda lo dicho · ninguno. | Manda lo visto. | F3 |
| lectores. Cuántos leen cada operación. Uno · dos. | Dos. | F18 |
| escucha. Una hora, o que se llenó, sale solo de la voz. ¿Quién lo da por bueno? Aleks · la sesión. | La sesión. | F18 |
| buscar. Con el libro abierto, a qué momentos se vuelve. Solo la voz · la voz o una marca. | La voz o una marca. | F18 |
| volver. Quién y cuántas veces. Quien no conoce la fila, una sola vez · cualquiera, las veces que haga falta. | Cualquiera. | F18 |
| rato. De un día solo hay vídeo de un rato. Cuenta como grabado · no cuenta. | Cuenta. | F5 |
| otro-dia. El otro lector la lee en otro día. Es lo mismo · no es lo mismo. | No es lo mismo. | F11 |
| sin-hora. El otro lector lee la misma entrada y no la hora. Es lo mismo · no es lo mismo. | Es lo mismo. | F11 |
| cambio-de-lector. El otro lector lee mal alguna de relleno. Vale el primero · vale el primero que lea bien. | Lo dejó al consultor, que aplicó la letra de F11: vale el primero. | F11 |
| sin-llenar-sin-ver. Una orden sin llenar que ni se ve ni se dice. ¿Cuenta como fila sin comprobar en los porcentajes? Entran · no entran. | No entran. | `medidas.sin_llenar` |
| otro-lado. Cuántas del lado contrario casan con un grupo de filas idénticas. Una sola · tantas como filas. | Tantas como filas. | `medidas.misma_apuesta` y F3 |
| apuesta-a-medias. Un grupo de dos filas ya casó con una. ¿Queda sitio? Tiene una fila libre · no tiene. | Lo dejó al consultor, que aplicó la letra del yaml: tiene una fila libre. | `medidas.misma_apuesta` y F3 |
| medianoche. Se lee 23:59 y el libro pone 00:00:10 del día siguiente. Casa · no casa. | Casa. | `cuando_vale.una_a_una` y F3 |
| coincide-dudosa. Una operación dudosa que casa con su fila. Va a sin comprobar · no va. | «Va, pero comprobar», aclarado a las 14:20: antes la vuelve a mirar otro lector. | `cuando_vale.dudosas` y F11 |
| **EN EL CHAT, a las 18:11 del 2026-12-24, sin recomendación** | | |
| mezcla. Dos filas idénticas de compra; una compra casa y sobra una venta llenada. Contradice · manda la más segura. | Manda la más segura. | F3 y `medidas.misma_apuesta` |
| medianoche entre meses. Se ve a las 23:59 del último día y su fila es ya del mes siguiente. ¿Se da por buena? Sí · no. | Sí. | `cuando_vale.una_a_una` y `medidas.fila_de_otro_mes` |
| R4. La ficha no enseña ninguna línea de comisión. En las cuentas: «0» · «no aparece». | «0». | F14 |
| HC-6. No hay precios guardados y la plataforma enseña la comisión. Se resta · no se resta nada. | Se resta. | `costes_reales.cuando_se_leen` y F14 |
| HC-9. Qué horario se usa para los costes. El que esté escrito el día en que se leen · el del primer mes que se compruebe. | El del primer mes. | F13, que ya lo decía |
| **EN EL CHAT, a las 20:14 y a las 20:30 del 2026-12-24, sin recomendación** | | |
| empate, en una mezcla con las dos igual de seguras. La que casa · la que contradice · la primera del vídeo. | La primera del vídeo. | F3 |
| día gastado. El martes vuelve al lunes y pone una orden. ¿Qué día se gasta? El de la orden · aquel desde el que volvió · los dos. | Aquel desde el que volvió. | F5 |
| otra vuelta. ¿Importa si la vuelta atrás que no vale la dice él o la enseña el vídeo? Da igual · no da igual. | Da igual. Es la que contestó sabiendo qué le pasaría a julio con cada opción. | `meses.condicion` |
| **EN EL CHAT, a la 1:47 del 2026-12-25, sin recomendación** | | |
| mes de nuevo. Llega al día 10, vuelve al 1 y empieza otra vez. Una vuelta atrás más · un mes que ya había recorrido antes. | Una vuelta atrás más. | `meses.condicion` |
| **AL PARAR LA RAMA (PARADA 1), de 10:44 a 10:49 del 2026-12-25, sin recomendación; aquí, con el texto del informe** | | |
| 0. Vuelve atrás para dibujar, y en el trozo que se repite toca una orden. Tres situaciones, y cada una puede llevar su respuesta: (i) la plataforma le quitó una orden pendiente al volver y la pone otra vez igual; (ii) pone una nueva; (iii) cierra a mano, o le mueve el stop, a una operación que se reabrió. Opciones: (a) sigue siendo volver «solo para dibujar»; (b) ya no lo es. Y si vuelve por una orden rechazada y repone otra que la plataforma quitó: (a) eso es «tocar otra»; (b) no lo es. | (i) a, sigue siendo solo para dibujar · (ii) b, ya no lo es · (iii) b, ya no lo es · y la última pregunta, b: reponer la que la plataforma quitó no es «tocar otra». | `meses.condicion` y F5 |
| 1. «Ese mismo día», al repetir una orden rechazada. Se la rechazan el día 9 a las 17:00, sigue hasta el día 10 a las 10:00, vuelve al 9 a las 17:00 y la repite. Opciones: (a) es el mismo día, porque cuenta el día del gráfico en que la repite; (b) no lo es, porque volvió desde otro día. | a. Es el mismo día: cuenta el del gráfico en que la repite. | `meses.condicion` y F3 |
| 2. Empieza el mes de nuevo. Graba del 1 al 10 con seis operaciones llenadas, vuelve a empezar, hace el mes entero y entrega ese libro y todos los vídeos. Opciones: (a) con el libro se compara solo el vídeo de la pasada entregada; (b) se compara todo lo grabado, también la pasada que dejó. | b. Se compara todo lo grabado, también la pasada que dejó. | F10 |
| 3. «En su horario», en el día que se gasta. Su horario es de 15:30 a 18:00. A las 19:00 del gráfico vuelve a las 16:00 y pone una orden. Opciones: (a) cuenta la hora desde la que vuelve; (b) cuenta la hora en que pone la orden. | b. Cuenta la hora en que pone la orden. | F5 |
| 4. Varias entradas borradas al volver atrás y una sola repuesta. Tenía tres compras puestas, se borran las tres y ese día pone una compra con otra entrada. Opciones: (a) esa repite a las tres; (b) repite a una, y las otras dos siguen borradas. ¿Y si él dice que la nueva era otra idea? (a) la repite igual; (b) no la repite. | La primera, b: cada una repite a una sola. La segunda, a: la repite igual, aunque él diga que era otra idea. | `operativa.deja_entradas_sin_tomar` |
| 5. Una apuesta con dos operaciones del mismo lado, igual de seguras, y cada una daría un estado distinto. La regla de «la primera del vídeo» está escrita solo para las de lados distintos. Opciones: (a) también aquí manda la primera del vídeo; (b) otra regla, la que se diga. Y «la más segura»: (a) es solo sí o no, si se apuntó que se llenó; (b) también cuenta que sea dudosa por otra cosa. | La primera, b, otra regla: manda la que sale después en el vídeo. La segunda, b: también cuenta que sea dudosa por otra cosa. La de lados distintos se queda como estaba, la que sale antes. | F3 |
| 6. Queda una fila libre y dos operaciones que la quieren: una de su lado que no se sabe si se llenó, y una llenada del otro lado. Opciones: (a) casa primero la de su lado; (b) casa primero la llenada. | b. Casa primero la llenada. | `medidas.misma_apuesta` y F3 |
| 7. «Un CONTRADICE que decide el mes», cuando hay más de uno. Opciones: (a) los confirma todos otro lector; (b) solo se confirma cuando hay uno. | a. Los confirma todos otro lector. | F11 |
| 8. Confirmar un CONTRADICE en el que la entrada no se lee. El primer lector ve el otro lado y no puede leer la entrada; el segundo, igual. Opciones: (a) han visto lo mismo; (b) no, porque el segundo no leyó la entrada. | a. Han visto lo mismo. | F11 |
| 9. Cuántas operaciones trae el libro en un día, si dos filas son una misma apuesta. El vídeo da dos llenadas ese día y a una no se le lee la hora. Opciones: (a) el libro trae dos, una por fila; (b) trae una, porque la apuesta es una. | a. El libro trae dos, una por fila. | `medidas.misma_apuesta` |
| 10. Una fila en un trozo que el replay se saltó. El reloj salta de 14:25 a 14:45 y la fila es de las 14:30. Opciones: (a) es una fila sin grabar; (b) es una fila que no se localiza. | a. Es una fila sin grabar. | F5 |
| 11. Hay vídeo a la hora de la fila, pero en pantalla está otro gráfico y no el de la caja. Opciones: (a) el vídeo enseña su hora; (b) no la enseña. | a. El vídeo enseña su hora. | F5 |
| 12. Lo que se encuentra al volver al vídeo con el libro ya abierto. Una operación llenada que no estaba en la hoja y que casa con una fila sin pareja. Opciones: (a) la fila toma el estado que salga; (b) queda sin comprobar, porque no se apuntó antes. Y si en esa vuelta se ve una llenada que no tiene fila: (a) cuenta como operación sin fila; (b) solo se dice. | La primera, a: la fila toma el estado que salga. La segunda, b: solo se dice. | F18 y, la segunda, también `cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila` |
| 13. La medianoche y otro mes. (i) Una operación de las 23:59 que no se sabe si se llenó, y una fila de su lado a las 00:00 del día siguiente: (a) pueden casar; (b) no, la medianoche es solo para las seguras. (ii) El vídeo de julio sigue hasta el 1 de agosto y enseña ese día una llenada sin fila: (a) queda fuera de todo, como una fila de otro mes; (b) es una operación sin fila. (iii) El libro de julio trae dos filas de agosto: (a) agosto no está recorrido; (b) está recorrido en parte. | (i) a, pueden casar · (ii) b, es una operación sin fila · (iii) b, agosto está recorrido en parte. | (i) F3; (ii) F10; (iii) `meses.condicion` y F10 |
| **AL ESCRIBIR LA RESPUESTA A LA PARADA, a las 11:15 del 2026-12-25, sin recomendación** | | |
| cerrar. Cerrar a mano una operación que se reabrió al volver atrás, o moverle el stop, ¿es lo mismo que cambiar una orden, para saber si se gasta el día? Sí · no, una operación abierta no es una orden. | Sí. | `meses.condicion` y F5 |
| vídeo de otro mes. El libro de julio no trae filas de agosto, pero su vídeo sigue y enseña el 1 de agosto. ¿Está agosto recorrido en parte? Sí, igual · no, solo cuentan las filas del libro. | No, solo las filas del libro. | `meses.condicion` |
| fila de medianoche. Una operación del 31 de julio a las 23:59 queda en el libro a las 00:00:10 del 1 de agosto. ¿Hace esa fila que agosto esté recorrido en parte? Sí · no, porque es la operación de julio. | No. | `meses.condicion` |

### Lo que se sabía al decidir

- Julio está en marcha, y nadie del proyecto ha abierto su libro ni sus vídeos.
- El trader ya había dicho por escrito, el 2026-12-23, que en julio volvió atrás en el replay para repetir
  órdenes rechazadas con el lote corregido, sin decir cuántas ni qué días. Las respuestas sobre volver
  atrás se dieron sabiéndolo.
- Aleks contestó sin que se le dijera qué cambia con cada respuesta, salvo lo que sigue, y declaró que no
  había visto nada. Antes de contestar las tres últimas de las 18:11, las de la ficha, el historial y el
  horario de los costes, no había visto ninguna cifra de los costes.
- El 2026-12-23 el consultor ya le había hablado de los días sin vídeo y de la repetida, con su opinión,
  que retiró.
- El 2026-12-24 Aleks escribió «Soy partidario de aumentar e incrementar el mayor numero posible de
  muestras para construcción». El consultor le aclaró que estos meses miden y no construyen, le pidió que
  releyera, y contestó «mantengo todo».
- A una de las preguntas de las 20:14, la de «otra vuelta», contestó sabiendo qué le pasaría a julio con
  cada opción, porque el consultor se lo había dicho antes por error.
- Antes de contestar la de la mezcla con las dos igual de seguras, Aleks dijo que una de las dos ignoraría
  la estrategia. El consultor le aclaró que el contraste no juzga la estrategia, y a las 20:30 contestó.
- El consultor sí sabe hacia dónde mueve cada respuesta. Por eso las dos que Aleks le dejó
  (cambio-de-lector y apuesta-a-medias) no las eligió: aplicó la letra de la regla.
- Antes de contestar las catorce de la PARADA 1 no había visto nada, y no abrió el informe del lector que las
  encontró: lo pasó al consultor sin abrirlo.
- Las contestó en unas preguntas reescritas por el consultor en lenguaje llano, con los ejemplos y las opciones
  del informe, sin recomendación y sin decirle qué cambia con cada una.
- En la 5, cuando eligió «otra regla», el consultor le ofreció cuatro: la última, la más parecida, ninguna, u
  otra que dijera él. En la 9 preguntó si las dos filas son idénticas, y se le dijo que sí.
- En la 13 (iii) el consultor le avisó, antes de cerrarla, de que chocaba con la última línea de F10, que él
  había aprobado el 2026-12-22, y le preguntó cuál valía. Contestó que la de hoy. No se le dijo qué cambia.
- El consultor leyó el informe del lector después de recibir todas las respuestas, así que sabe qué le hace a un
  mes cada opción. No propuso cambiar ninguna.
- De lo que añade el consultor, los puntos 24 a 36, menos el 26 y el 34, los escribió o los cerró después de
  leerlo: donde el yaml ya decía algo, aplica su letra.

### Lo que añade el consultor y nadie preguntó

Entre corchetes, su sitio.

1. Repetir una orden rechazada es: el mismo día, del mismo lado, con la entrada y el stop a 1,5 puntos o
   menos, aunque cambie el tamaño, sin tocar ninguna otra y si se leen los tres datos de las dos. Donde dice
   «sin tocar ninguna otra», valen el 24 y el 25. [`meses.condicion`, que nombra la clave de la tolerancia y
   no la cifra]
2. La salida de una reabierta: se compara la última que se ve, con las mismas tolerancias que la entrada; la
   compara quien no es Aleks; se dice cuántas no casan y cuántas no se leyeron, y nunca cómo acabaron.
   [`cuando_vale.reabiertas`]
3. En la medianoche, la operación cuenta en el día de su fila, y eso se mira antes que las filas de su lado
   fuera del margen de hora y que las del otro lado. [`cuando_vale.una_a_una` y F3]
4. Las filas de un día gastado suman en el 10 % de filas sin grabar, pero no cambian de estado. [F5]
5. El otro lector no es ninguno de los que apuntaron el dato, y se dice cuántas de relleno leyó mal. [F11]
6. Cada vuelta al vídeo se apunta, también la que no encuentra nada, y lo ya apuntado no se cambia. [F18]
7. Una fila que no se localiza es NO APARECE si el vídeo enseña su hora, como hasta ahora; si no, sin
   comprobar. [F18]
8. El horario en que FTMO está cerrado es el que enseñe la plataforma el día en que se leen los costes, y
   esos minutos ni alargan ni cortan un hueco. [`costes_reales.cubrir`]
9. La comisión de cada fila entra también en la resta en dólares (falta programarla), y una operación que
   abre a las 00:00:00 en punto cuenta como abierta, que ya era así en el comando. [`medidas.en_dolares` y
   `limites_de_cuenta.abiertas_a_las_00_00`]
10. En F17, los puntos 5, 6 y 7: qué quiere decir «sigue», qué se escribe del freno, y que la cifra es del
    trader en un replay, sin deslizamiento ni swap, y no del bot. [F17]
11. Una ENTRADA DESVIADA dudosa la vuelve a mirar otro lector, igual que una COINCIDE. Si la lee claro y le
    sale un estado que no es ninguno de esos dos, la fila queda sin comprobar. [`cuando_vale.dudosas`]
12. Una entrada borrada al volver atrás y no repetida cuenta fuera cual fuera el motivo. Repetirla es
    hacerlo ese mismo día del gráfico y del mismo lado, aunque cambien la entrada o el stop.
    [`operativa.deja_entradas_sin_tomar` y F3]
13. A la medianoche se va solo si en su día no hay ninguna fila libre de su lado dentro del margen de hora.
    [`cuando_vale.una_a_una`]
14. El segundo lector ve lo mismo solo si lee también el mismo lado. Para el que mira las dudosas valen el
    relleno, el primero que lea y no haber apuntado el dato. [F11]
15. Si la comisión se conoce antes del freno, se resta también en él. Sin historial, se resta la que enseñe
    la plataforma el día en que Aleks escribe que no hay vía. [F14]
16. Sale del yaml «su resultado en USD la suma», que ninguna regla usaba. [`medidas.misma_apuesta`]
17. En una mezcla con las dos igual de seguras, «la primera del vídeo» es la que sale antes en la grabación,
    aunque su hora en el gráfico sea posterior. [F3]
18. Lo de empezar un mes de nuevo vale si ya lo estaba grabando. Recorrerlo antes de empezar a grabarlo
    sigue como hasta ahora: ya_operado_o_recorrido_en_nas100 o, si lo dice con el mes ya empezado,
    declaracion_tardia. [`meses.condicion`]
19. Volver atrás solo para dibujar sigue siendo la única pasada. Lo contestó Aleks en la 1 de la hoja 8, y
    faltaba decirlo aquí. [`meses.condicion`]
20. No cuenta como borrada la entrada que se sabe que se llenó, a qué hora y de qué lado.
    [`operativa.deja_entradas_sin_tomar`]
21. En una reabierta vale el aviso de cierre para saber cuándo se cerró. [`cuando_vale.reabiertas`]
22. Si los dos lectores no coinciden, miran la imagen de al lado; si siguen sin coincidir, en la hora se
    prueba la forma siguiente de leerla, y en otro dato, queda sin leer. [F18]
23. Si el que vuelve a mirar una dudosa no lee la hora, se usa la del primero. [F11]
24. Volver a poner «igual» una orden que la plataforma quitó es del mismo lado y con la entrada y el stop a
    1,5 puntos o menos. [`meses.condicion`]
25. Lo que vale al volver para dibujar vale también al volver para repetir una rechazada, y lo que no vale,
    tampoco. [`meses.condicion`]
26. Contestada por Aleks: es «cerrar», en la tabla.
27. «Más segura» se mira en este orden: primero, la que se apuntó que se llenó; después, la que no es dudosa
    por ninguna otra cosa. [F3]
28. «La última del vídeo» vale cuando todas las que empatan son del mismo lado. Si empatan de los dos lados,
    vale lo que Aleks contestó el 24-dic: la primera de todas ellas. [F3]
29. Una operación que no se sabe si se llenó casa la última, también a la medianoche. [F3 y
    `medidas.misma_apuesta`]
30. Al confirmar un CONTRADICE sin entrada legible, la hora se mira igual que en los demás: si el otro
    lector no la lee, basta el lado. [F11]
31. Si aparece al volver al vídeo una operación sin fila, no cuenta en sin_fila, pero se dice. [F18 y
    `sin_fila`]
32. medidas.misma_apuesta dice cómo se cuentan las filas iguales, y F3 dice si el mes vale: no se
    contradicen.
33. Solo para la cuenta de operaciones de un día, en sin_fila, una apuesta cuenta en el libro por sus filas
    llenadas, y en el vídeo por cada llenada; en todo lo demás sigue siendo una. [`medidas.misma_apuesta`]
34. Cuando las filas del libro de un mes dicen que otro está recorrido en parte, a ese otro se le aplica lo
    que ya dice el yaml: si no ha empezado, ya_operado_o_recorrido_en_nas100; si ya empezó,
    declaracion_tardia. [F10]
35. Lo del trozo saltado vale para una fila que no se localiza; la que sí se encuentra se queda con su
    estado. «Sin grabar» es la misma cuenta que la de una fila sin vídeo a su hora. [F5]
36. Para saber si volver atrás gasta el día, cuenta la hora del gráfico en que pone, quita o cambia la
    orden, en el horario que declaró. [F5]
37. Antes del freno se mira siempre si la plataforma enseña comisión, y se apunta con su día. [F14]
38. F14 la cumple también, sin historial o antes del freno, quien lance el comando. [«Quién las usa», en las
    frases]

Y seis detalles que están en los textos que aprobó Aleks y no en esa lista; los encontró el revisor de la rama:

- El otro lector que vuelve a mirar una dudosa no sabe por qué se le pide. [`cuando_vale.dudosas`]
- Los dos lectores leen por separado y solo con las imágenes. [F18]
- Lo que sale solo de la voz, la sesión lo lee en el trozo de la entrada y sin leer cómo acaba. [F18]
- Con el libro abierto se vuelve al vídeo solo para las filas sin pareja y para la segunda pasada de F6, aparte de
  lo que vuelve a mirar otro lector y de las reabiertas. [F18]
- La hora del gráfico por la que se vuelve tiene que estar apuntada antes de abrir el libro. [F18]
- Se dice cuántas filas quedan sin comprobar por no localizadas. [F18]

## Problema que resuelve

`docs/plan/PREMISA-NASDAQ.yaml` y sus frases no decían varias cosas que pasan al grabar un mes en un
replay: qué pasa si el trader vuelve atrás y repite una orden, borra una entrada o empieza el mes de
nuevo; ni quién lee el vídeo y cómo se vuelve a él; ni qué se hace con una operación de alrededor de la
medianoche, con una apuesta que casa a medias o con la comisión si no hay historial. F5 llevaba además una
parte sin firmar, la del salto de una hora.

Cada uno de esos casos se podía acabar decidiendo con el vídeo o el libro delante. `lectura.caso_no_previsto`
deja que Aleks los decida por escrito antes de que nadie lea ninguna cifra de R; aquí se deciden antes todavía.

## Alternativas consideradas

- **De cada pregunta, las otras opciones:** son las que la tabla lista y Aleks no eligió, una por una. No se
  repiten aquí.
- **De las dos que dejó al consultor** (cambio-de-lector y apuesta-a-medias), la que no sale de la letra de la
  regla.
- **No enmendar ahora** y decidir cada caso cuando salga, por `lectura.caso_no_previsto`.

## Por que elegimos esta opcion

Son las respuestas de Aleks, y las dos que dejó al consultor salen de aplicar la letra de la regla. Se
escriben antes de abrir nada, con lo que se sabía al decidir declarado al lado, para que ninguna se pueda
elegir por cómo quede un mes.

## Por que descartamos las demas

Porque Aleks eligió otra. El consultor no da aquí razones sobre lo que habría cambiado cada opción: sabe
hacia dónde mueve cada una, y escribirlo ahora serviría para releer las respuestas mirando el resultado.

No enmendar ahora dejaría esas decisiones para cuando el vídeo o el libro estén delante, que es lo que un
pre-registro quiere evitar.

## Impacto

- `docs/plan/PREMISA-NASDAQ.yaml`, cuarta enmienda, con su sha256 en `tests/unit/test_premisa_nasdaq.py` y
  en `REGLAS` de `scripts/medir_premisa_nasdaq.py`. Las versiones anteriores son las de 731a3ddf, 3dd0ff3a,
  6556d0e6 y 2f789e72.
- `docs/plan/PREMISA-NASDAQ-FRASES.md`: cambian F3, F5, F10, F11, F13 y F14, «Quién las usa» y la nota de F8;
  salen la nota PENDIENTE del salto y la línea que decía que el ADR del huso no existía; y entran F17 y F18. Si
  una frase y el yaml chocan, sigue mandando el yaml.
- El cuarto recuadro de ADR-0102, la nota de ADR-0103 y las filas del índice.
- Lo que el comando no hace todavía: restar la comisión sin historial, en el freno y en la lectura, y restar la
  de cada fila en `medidas.en_dolares`. Con «sin vía» y la comisión a la vista, ni la resta ni avisa: hasta
  programarlo, en ese caso no se lanza ni el freno ni la lectura. Está en `docs/state/DEUDA.md`, y lo programa
  la rama que lea los costes.
- El programa que compara el vídeo con el libro tiene que cumplir este ADR antes de entrar en el repo.
- Los casos que siguen sin decidir, si los hay, están en `docs/validation/ENMIENDA-RESPUESTAS-NASDAQ.md`: los
  contesta Aleks por `lectura.caso_no_previsto` y F1, antes de que se abra ningún vídeo.

## Fecha / fase

2026-12-25, rama `trabajo/enmienda-respuestas-nasdaq`, R4

## Estado

ACTIVE (decisión de Aleks del 2026-12-24 y del 2026-12-25, preguntada y propuesta por el consultor; enmienda
ADR-0102, punto 5, con recuadro, y lo que ADR-0103 dice de las frases F1 a F16, con nota; cuarta enmienda de
`docs/plan/PREMISA-NASDAQ.yaml`; declara lo que se sabía al decidir; no cambia ninguna cifra, ningún
parámetro ni ninguna regla de la spec)
