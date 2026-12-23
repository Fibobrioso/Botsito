# Encargo · trabajo/enmienda-premisa-nasdaq

Dado por Aleks (consultor) el 2026-12-22, recibido a las 23:06 de Lima (`date`). Copiado tal cual,
anexos incluidos. Los dos ADR que nombra y aún no existen van declarados en este bloque, como exige
`knowledge validate`; cada uno sale de él en el commit que lo crea:

```ids-inexistentes
ADR-0104 — el del huso del libro, previsto por el encargo para la rama siguiente; aún no existe
```

> ultracode
>
> Modelo: Opus · Esfuerzo: alto, con un workflow
>
> ENCARGO DE RAMA del consultor, pasado por su auditor independiente (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/enmienda-premisa-nasdaq. Tag previsto al cerrar: stable/F40s-enmienda-premisa-nasdaq (no se crea en esta rama). Nunca cierres. Nadie contesta mientras corre: lo que no esté aquí se resuelve con la opción más prudente, se marca «PROVISIONAL, lo contesta el consultor en la revisión» y se sigue. Solo paran la rama las PARADAS escritas abajo.
>
> OBJETIVO: dejar escritas, programadas y probadas con datos inventados las reglas con que se lee el backtest del trader en NAS100, antes de que nadie abra un libro. En un solo commit: docs/plan/PREMISA-NASDAQ.yaml, su test, el comando, su oráculo, sus tests, ADR-0103, los recuadros y el índice.
>
> LO QUE APROBÓ ALEKS. El 2026-12-22 a las 17:09 («si, me cuadra perfecto»), la ruta que el consultor le explicó a las 17:06: cuatro meses y una sola lectura; si cae un mes se lee con tres y si caen dos no hay «gana»; los límites de cuenta se contestan aparte, con el 0,5 % y el 0,25 % fijados ya; a los dos meses, un freno que solo dice para o sigue; y revisar la grabación de julio antes de que empiece abril. Ese mismo día a las 09:11 («me parece genial lo que piensas implementar ahora»), qué se hace con cada resultado. El literal de los anexos lo aprueba al pegar este encargo. Sustituye a «dos lecturas» y a «dos listones», que no llegaron a entrar en el repo.
>
> QUÉ NO CAMBIA: src/, knowledge/, config/, la guardia, ninguna cifra de criterio_fidelidad.yaml, META-TECHO-PAREJAS.yaml, PREMISA-COSTES.yaml, MEDIDA-COSTES-2024.yaml ni F17-HISTORIAL.yaml, la lista de meses y su orden, ni el riesgo del 0,5 %. No se abre ni se busca nada del trader, y el comando no se corre sobre nada real: solo datos inventados. Si llega un libro o un vídeo, no lo abras, no lo listes y dilo.
>
> BASE (si no cuadra, PARADA): main y origin/main en el mismo sha, con stable/F40r-guardia-bloquea cerrado; árbol limpio; ninguna otra rama trabajo/* abierta (las origin/fix/* de ramas ya cerradas no cuentan). El yaml de main tiene el sha256 a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9.
>
> MATERIAL DE PARTIDA, fuera del repo, en C:\Users\USER\Desktop\diagnosticos\DIA-2026-12-22-ENSAYO (si solo está el .zip, extráelo en el scratchpad). Lo llamo ENS. Son borradores probados con datos inventados, escritos para «dos lecturas»; aquí se adaptan, no se copian:
> - ENS/borradores/PREMISA-NASDAQ-enmendada-BORRADOR.yaml, RECUADROS-BORRADOR.md, ADR-N-dos-lecturas-BORRADOR.md, FRASES-F1-F14-BORRADOR.md, RESPUESTAS-34-DUDAS-BORRADOR.md, COMANDO-cambios-BORRADOR.md y TESTS-NUEVOS-BORRADOR.md;
> - ENS/ensayo/t1/medir_premisa_nasdaq_enmendado.py (el código) y ENS/ensayo/t3/simular.py (la simulación);
> - ENS/T1.md y ENS/T3.md, para entender por qué.
> Si falta la carpeta, PARADA.
>
> LECTURA: docs/runbooks/LECTURA.md, para ti y para cada agente, sin vetos levantados. ADR-0092 y ADR-0099 siguen cerrados: lo que ADR-0103 dice de ellos sale de su fila del índice, y no los cambia.
>
> CONTRATO: riesgo alto. rutas_permitidas: docs/plan/PREMISA-NASDAQ.yaml, docs/plan/PREMISA-NASDAQ-FRASES.md (nuevo) y docs/plan/README.md, tests/unit/test_premisa_nasdaq.py, scripts/medir_premisa_nasdaq.py, tests/unit/oraculo_premisa_nasdaq.py, tests/unit/test_medir_premisa_nasdaq.py, docs/adr/0103-* (nuevo), docs/adr/0102-*, 0100-*, 0005-* y 0024-* (solo su recuadro o su nota), docs/adr/README.md, docs/validation/COMANDO-PREMISA-NASDAQ.md y docs/validation/FTMO-REGLAS.md (solo un recuadro cada uno), docs/state/DEUDA.md, docs/validation/HOLDOUT-EXPOSICIONES.md (la fila del día), el encargo, el informe (docs/validation/ENMIENDA-PREMISA-NASDAQ.md), PROJECT_STATE.md y docs/state/HISTORIA.md (el Archivo de abrir-rama y la deuda pagada, literal). Si un test exige otra ruta, se añade y se declara.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. El comando lleva el sha256 del yaml en REGLAS y no corre con otro.
> 2. El último ADR es el 0102 y el 0103 está libre.
> 3. limites_de_cuenta, en el yaml de main, se mira «con gana», y un fallo baja la lectura a no_concluyente.
> 4. meses_de_mas, en el comando, trata como sobrante un mes que entra cuando los anteriores ya bastaban. Con cuatro meses siempre, esa función y su corte ya no valen.
> 5. COMANDO-cambios-BORRADOR.md explica en su §2, «Cómo quitar la capa 2 y dejar solo la 1», qué quitar del código de ENS para volver a una sola lectura.
> 6. En el código de ENS no se pasaron ruff, mypy, los tests del repo ni el oráculo.
> 7. ENS/ensayo/t3/simular.py usa el remuestreo de las reglas y sabe simular «siempre cuatro meses» con el percentil 5 y sin límites. MÍDELO: si no sabe, se amplía en el scratchpad.
> Una FALSA que cambie una decisión es PARADA. Una que no la cambie se corrige a favor del repo y se sigue.
>
> ================ DECISIONES ================
>
> D1. EL YAML. Se parte del borrador de ENS sin su primera línea. Sobre él, las claves del ANEXO A sustituyen a las del mismo nombre; el bloque lectura se sustituye entero; «SE BORRA» quita la clave; las demás se quedan como en el borrador. El comentario de cabecera dice que esta es la tercera enmienda, la de ADR-0103, y dónde están las versiones anteriores. No puede quedar en el fichero ninguna mención a una segunda lectura, al percentil 3 ni a reponer un mes, salvo el «no se repone» de cuando_vale.si_algo_falla; la cabecera puede nombrar los commits de las versiones anteriores. En hereda_de_medida_2024.errores_en_su_orden, «los estados admitidos son comprobado y no válida» pasa a «los estados admitidos son comprobado, no válida y, por meses.ya_operado_o_recorrido_en_nas100, saltado». El sha se saca al final, y es lo último que se rellena.
>
> D2. LOS CASOS, ANTES QUE EL PROGRAMA. Un agente que no escribe el comando ni el oráculo recorre el yaml terminado y escribe la matriz: los casos del ANEXO C y todos los bordes que encuentre (cada orden en que pueden caer o saltarse los meses, N justo en el mínimo, un mes comprobado sin operaciones medidas, costes que llegan antes, después o nunca, un caso tardío antes y después del freno), con la salida que toca según el texto. Donde el texto no conteste o conteste dos cosas, es un hueco: se propone la frase más corta que lo cierra, se aplica como PROVISIONAL y se lista en el informe, arriba del todo. Un hueco que obligue a cambiar algo de lo que aprobó Aleks es PARADA. Esa matriz es la que cumplen el comando, el oráculo y los tests.
>
> D3. EL COMANDO. Se parte del código de ENS sin su capa 2. Se quita todo lo de la segunda lectura y meses_de_mas; entran el freno, «cuatro meses declarados», «dos que faltan», «al menos tres comprobados para gana», los límites aparte con sus dos riesgos y la suma en dólares con los costes. El freno y la lectura son dos modos distintos que se piden por su nombre; el freno calcula en memoria solo lo que pide su palabra; no calcula límites, suma en dólares ni diagnósticos, no escribe ninguna cifra en disco ni en un registro, y ningún mensaje de error suyo la enseña. La lectura no se lanza sin los costes de US100.cash salvo que la declaración lleve el escrito de Aleks de que no hay vía, o que se leyeron y no cubren ningún mes (si no, código 3 y su motivo). La declaración gana las claves que hagan falta y su ejemplo se actualiza. La comisión distinta de 0 sigue parando con 3: su fórmula está en el yaml y se programa cuando se lea. Se contestan DU1 a DU34 como en RESPUESTAS-34-DUDAS-BORRADOR.md, adaptadas a una sola lectura.
>
> D4. EL ORÁCULO lo escribe otro agente desde el yaml y la matriz, sin ver el comando ni el código de ENS. Se comparan con libros inventados al azar, miles, con todos los estados de los meses, los dos modos y costes de los tres tipos. Una diferencia se resuelve leyendo el yaml, nunca copiando de un lado al otro.
>
> D5. LOS TESTS: los de TESTS-NUEVOS-BORRADOR.md que no son de la segunda lectura, los de main que cambian (cada uno con su motivo en el informe) y los de la matriz. Después, un agente que no escribió los tests rompe a propósito cada regla nueva del yaml, una mutación por regla: la que sobreviva pide un test. Una ronda y su repaso. Y un test que busque en la salida del freno, y en la de antes de leer, cualquier cifra o palabra que no sea de las permitidas.
>
> D6. LA SIMULACIÓN, antes de escribir una cifra en ADR-0103. Las del consultor (ANEXO D) salen de un programa suyo que no está en el repo. Se repiten con simular.py, en el scratchpad: 50 operaciones al mes, sin y con un 30 % en break even, ventaja 0, 0,3 y 0,5 R, julio y abril mejores que los otros dos en 0,6 R, y al revés; la regla de main, la nueva sin freno y la nueva con freno; 4.000 repeticiones o más por caso. Al ADR van las tuyas, con las del consultor al lado si se apartan más de 3 puntos, y por qué. PARADA si la regla nueva da más de un 6 % de «gana» sin ventaja y con meses iguales (ventaja 0 tras restar el spread, NETA-0 en simular.py), o si con 0,3 R y meses iguales da menos «gana» que la de main, las dos sin límites de cuenta. Con meses distintos solo se informa. No se prueba ninguna otra regla ni se toca ninguna cifra para que salga mejor.
>
> D7. ADR-0103, con el literal del ANEXO B en su «Decision», y las demás secciones escritas desde el borrador de ENS: el problema, las alternativas (una lectura a los dos meses, que era la de main; dos lecturas con percentil 3; dos listones; tres meses; dejar el veto de los límites; sin freno; no fijar qué se hace con cada resultado), por qué se elige y por qué se descartan, el impacto y el estado.
>
> D8. RECUADROS Y NOTAS, sin tocar ningún cuerpo:
>  a) ADR-0102, tercer recuadro, desde RECUADROS-BORRADOR.md §1: su primer párrafo se reescribe para la regla nueva (punto 5: los cuatro meses se piden siempre, y ya no «solo por N o para reponer»; punto 6: lo precisa ADR-0103; punto 7: el 0,25 % entra solo como riesgo que se prueba, y el riesgo sigue en el 0,5 %); en el segundo, los puntos (3), (6) y (7) se reescriben con lo que dice el yaml nuevo, y se añade que un mes caído ya no se repone, contra lo que dice el punto 6 de ADR-0102.
>  b) ADR-0100, en §2 y en §4, una frase cada uno: en NAS100, los meses y los límites de cuenta los fija ADR-0103. Lo que §4 pide para cambiar el riesgo sigue en pie.
>  c) ADR-0005 §1 y ADR-0024 §4: las notas del borrador.
>  d) COMANDO-PREMISA-NASDAQ.md: un recuadro con dónde se contestó cada duda y que el comando cambió.
>  e) FTMO-REGLAS.md: un recuadro con lo que Aleks vio en el formulario de compra el 2026-12-22, parafraseado: la 2-Step con cuenta Swing de 100.000 USD enseña un 5 % de pérdida diaria y un 10 % total; la web de FTMO anuncia un 3 % diario para compras desde el 2026-12-17 de traders de países que no nombra, y el formulario no se lo aplica. Se vuelve a mirar el día de la compra.
>  f) El índice de ADR: la fila de 0103 y una frase en 0005, 0024, 0100, 0101 y 0102.
>
> D9. LAS FRASES, en docs/plan/PREMISA-NASDAQ-FRASES.md: F1 a F15 del borrador con los cambios del ANEXO E, y F16. Son decisiones de Aleks por la vía de lectura.caso_no_previsto; si una y el yaml chocan, manda el yaml. No las fija ningún sha.
>
> D10. LO QUE SE DEJA PARA DESPUÉS, dicho en el informe y en DEUDA.md con su dueño: el huso del libro (ADR-0104, rama siguiente); el guion que compara el vídeo con el libro; leer los costes de US100.cash; mirar cinco stops en el vídeo (F6) y la unidad de la casilla del spread (F7); y si el trader cierra por partes, que cambiaría medidas.misma_apuesta con otra enmienda antes de abrir nada.
>
> ================ RECORRIDO ================
>
> 1. BASE, abrir-rama con este encargo entero, anexos incluidos, y la fila de exposición del día.
> 2. 0.0 y el auditor del encargo, en una sola pasada. Sus huecos se contestan como en D2.
> 3. D1, y D2 sobre el yaml. D6 puede correr a la vez.
> 4. D3 y D4, con agentes distintos; D5; D7 a D9.
> 5. make check y el commit único de la enmienda. Lo que salga después va en commits nuevos: el sha puede cambiar dentro de la rama las veces que haga falta, porque no hay ningún libro abierto, y cada cambio se dice en el informe con lo que cambió y por qué.
> 6. Informe, y el revisor: primero solo sobre el yaml, la matriz y el comando; después sobre los textos. Una segunda pasada sobre los arreglos; una tercera, solo si cambió una regla o el código.
> 7. Push de la rama como fix/enmienda-premisa-nasdaq para la CI de Linux. Solo se acepta el fallo de siempre, test_state_check_ok_on_real_repo.
> Como mucho 3 agentes a la vez, y ninguno trabajando mientras corre un make check.
>
> EL INFORME empieza por una página: el sha final del yaml, los huecos cerrados como PROVISIONAL con la frase que se puso y la alternativa, las desviaciones, y qué tiene que decidir quién. Las negativas de la guardia, con su hora; ninguna se rodea.
>
> FRASE FINAL: «Rama lista para revisión, NO cerrada.», con el sha, el run de la CI y el sha256 del yaml. Si la rama se quedó en una PARADA, dilo en su lugar.
>
> ================ ANEXO A · CLAVES DEL YAML ================
>
> ```yaml
> meses:
>   propuestos: SE BORRA
>   los_demas: se piden siempre los cuatro, uno detrás de otro y en el orden de la lista, sin contar los que se saltan; ninguna cifra ni ninguna lectura decide que entre un mes, y lo único que puede hacer que no se pida es lectura.freno, lectura.dos_que_faltan o lectura.fecha
>   ya_operado_o_recorrido_en_nas100: se salta, no se sustituye por otro y cuenta para lectura.dos_que_faltan
>   plazo: 14 días naturales desde que Aleks pide por escrito la declaración, el escrito de la operativa, que termine un mes a medias, el libro o el vídeo de un mes terminado, u otra exportación; si no llega en ese plazo, el mes es no válida
> operativa:
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; el primero, en el orden de meses.lista; un mes hecho con otras temporalidades es no válida en esta medida; medir la operativa nueva pide otra medida con su ADR, que nombra los meses de esta y su lectura, si la hay
> cuando_vale:
>   si_algo_falla: el mes es no válida, se dice qué faltó y no se lee ninguna cifra de él; no cuenta para N y no se repone
> medidas:
>   en_dolares: si las dos formas dan gana y la suma de los resultados en USD de todas las filas llenadas de los meses leídos, también las que salen fuera de la medida, no es mayor que 0, la lectura es no_concluyente; de esa suma se resta antes, en cada fila cuya P pasa de condiciones.spread_puntos_del_indice en valor absoluto, ese spread, más lo que costes_reales reste en ese mes, por lo que vale un punto en ella, que es su resultado en USD entre su P, sin signo; solo quita un gana, nunca lo da, y de esa suma no se imprime nada más
> formas_del_spread:
>   regla: ADR-0101, punto 1, aplicada a NAS100 por ADR-0102; el freno no enseña ninguna de las dos formas
> costes_reales:
>   cuando_se_leen: antes de la lectura; si no hay vía para leerlos, Aleks lo escribe antes de lanzarla, y solo entonces se lee sin ellos; si se leyeron y no cubren ningún mes, se lee también, como dice sin_ningun_mes_cubierto
>   mientras_no_este_leido: una lectura gana es «gana, PROVISIONAL»; si los costes llegan después, esa lectura se vuelve a sacar una sola vez, con ellos y con nada más cambiado; una que no es gana no se vuelve a sacar
> lectura:
>   sobre: todos los meses comprobados juntos, y nunca con menos de dos
>   de: una sola medida con lectura, la de R por riesgo
>   cuando: una sola vez, cuando los cuatro meses de la lista están declarados (comprobado, no válida o saltado), o antes si se cumple dos_que_faltan
>   antes_de_leer: solo N, los meses declarados con su causa y qué mes toca pedir; ni esperanza, ni percentiles, ni lectura, ni límites
>   freno:
>     cuando: una sola vez, con los dos primeros meses comprobados de la lista que aporten operaciones medidas, después de comprobar el vídeo de los dos y antes de declarar comprobado o no válida un mes posterior a ellos; uno posterior que se salta no lo impide; si ya hay uno declarado así, o ya se cumple dos_que_faltan, no se mira
>     para: si N es al menos rentabilidad n_minimo, los días no son pocos (pocos_dias) y las dos formas dan no_gana, con los costes reales que se conozcan
>     da: solo la palabra para o la palabra sigue, N, la frase fija de si_sigue y los sha256 de lo leído; ninguna cifra de R, ni la de cada forma, ni los límites, ni la causa
>     si_para: no se piden más meses, los ya empezados o entregados no se abren, y la medida termina ahí como no_gana, sin imprimir nunca sus cifras
>     si_sigue: no quiere decir nada bueno ni malo, y se dice así; el mes siguiente se pide igual, y el trader no espera a esta palabra para empezarlo
>     nunca: da gana, ni hace que entre un mes
>   dos_que_faltan: en cuanto dos meses de la lista han caído o se han saltado ya no puede salir gana y no se piden más; uno que el trader ya había entregado se termina de comprobar, y se lee con los que haya comprobados; si son menos de dos, es insuficiente
>   fecha: la de ADR-0103, punto 4; un mes que ese punto da por caído se declara no válida, por no entregar en plazo, aunque no hayan pasado los días de meses.plazo
>   pocos_dias: si las operaciones medidas caen en tan pocos días que un percentil podría ser el resultado de uno solo, es como si N no llegara a rentabilidad n_minimo; lo es cuando la probabilidad de que una réplica con alguna operación las traiga todas de un mismo día llega al menor de los dos extremos, lo que queda por debajo de rentabilidad percentil_remuestreo y lo que queda por encima de meta propios.percentil_alto
>   despues_de_leer: un mes que entró en la lectura o en el freno no sale de ella, aunque lo pida cuando_vale, ni cambian sus datos, este criterio o el comando; solo se añaden los costes reales, antes de la lectura o como dice costes_reales.mientras_no_este_leido, y el apalancamiento; entre el freno y la lectura, el comando y el lector solo cambian para programar costes_reales.comision o para leer el formato de un libro nuevo, y solo si el freno, relanzado con su misma declaración, sale igual byte a byte, que no es mirarlo otra vez; si cambia otra cosa, o se sabe algo que habría tumbado o saltado un mes ya leído, se declara como un caso no previsto tardío y una lectura gana pasa a no_concluyente
>   orden: [insuficiente, gana, no_gana, no_concluyente]
>   insuficiente: no quedan meses por pedir y, además, o hay menos de dos comprobados que aporten operaciones medidas o N es menor que rentabilidad n_minimo; solo se da N
>   gana: al menos tres meses comprobados que aporten operaciones medidas, N al menos rentabilidad n_minimo, esperanza al menos rentabilidad esperanza_minima_r y percentil rentabilidad percentil_remuestreo mayor que 0
>   no_gana: esperanza menor que 0, o el percentil meta propios.percentil_alto por debajo de meta propios.techo_no_gana_si_percentil_alto_por_debajo_de_r
>   no_concluyente: el resto
>   un_mes_solo: nunca se da una cifra de un mes solo
>   meses_que_no_valieron: junto a la lectura se listan los que cayeron, con su causa y los días que llevaban operados (se nombran así, cambiar de temporalidades, no terminar el mes o no entregar en plazo lo pedido, un libro que cambia al volver a exportarlo o que no se puede volver a exportar, sesiones sin grabar o sin voz, pasar de fuera_maximo, y otro spread, comisión o deslizamiento, o que no se vean ni se digan; cualquier otra se declara como otra), y los saltados por ya operados o recorridos; los dos cuentan igual para dos_que_faltan
>   caso_no_previsto: lo que estas reglas no digan lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, una lectura gana pasa a no_concluyente
>   que_se_hace_con_cada_una: ADR-0103, punto 4
> limites_de_cuenta:
>   cuando: en toda lectura que no sea insuficiente, y nunca en el freno
>   no_cambian_la_lectura: se contestan aparte; que fallen no convierte un gana en otra cosa, y que se cumplan no da nada
>   riesgos_que_se_prueban_pct: [premisa backtest_del_trader.condiciones.riesgo_por_operacion_pct, "0.25"]
>   contesta: para cada riesgo de esa lista, cabe o no cabe, con las letras que fallan y en qué forma; cabe si no falla ninguna de las dos letras en ninguna de las dos formas y en ningún mes
>   si_no_cabe_en_ninguno: no se migra, aunque la lectura sea gana
>   si_solo_cabe_con_el_menor: el riesgo no baja por esta cifra; lo decide un ADR propio que cite cómo dimensiona el trader, como pide ADR-0100 §4
>   cuales: d) y e) del bloque rentabilidad, por esta cuenta y ninguna otra
>   mueve: cada operación mueve el riesgo que se prueba, en porcentaje del capital inicial, por su R, en el orden de dateEnd; los empates, por el orden del libro
>   basta: SE BORRA
> remuestreo:
>   con: rentabilidad replicas_remuestreo y semilla_remuestreo, y los percentiles rentabilidad percentil_remuestreo y meta propios.percentil_alto
> hereda_de_medida_2024:
>   remuestreo: medida_2024 remuestreo
> ```
>
> ================ ANEXO B · ADR-0103, «Decision» ================
>
> Título: «La premisa en el NAS100 se lee una sola vez, con los cuatro meses; los límites de cuenta se contestan aparte y lo que sigue a cada resultado queda escrito antes». Decisión de Aleks del 2026-12-22, propuesta por el consultor. Enmienda ADR-0102, puntos 5 a 7, y, solo para el spread de US100.cash, ADR-0005 §1 y ADR-0024 §4. En NAS100, fija lo que ADR-0100 §2 y §4 decían de los meses y de los límites.
>
> 1. **Cuatro meses y una sola lectura.** Julio, abril, agosto y enero de 2024 se piden siempre, en ese orden, y se leen juntos una vez, con el percentil de siempre. Ninguna cifra decide que entre un mes. Si falta uno, porque cae o porque el trader ya lo había operado, se lee con tres. Si faltan dos, ya no puede salir «gana».
> 2. **El freno.** Con los dos primeros meses comprobados que aporten operaciones, y sus vídeos ya revisados, el comando dice una sola palabra. «Para», si hay muestra suficiente (el N mínimo, y no en muy pocos días) y las dos formas del spread dan «no gana»: no se piden más meses y la medida termina como «no gana». «Sigue», en cualquier otro caso, y no quiere decir nada bueno ni malo. No enseña ninguna cifra, salvo N, ni puede dar «gana». Tampoco dice qué da cada forma: es una excepción a cómo ADR-0102, punto 5, aplica al NAS100 el punto 1 de ADR-0101, que no cambia. Esa palabra no es una cifra de R para `lectura.caso_no_previsto`.
> 3. **Los límites de cuenta se contestan aparte.** Que la estrategia gane y que quepa en la cuenta son dos preguntas. Los límites de `criterio_fidelidad.yaml` (3 % en un día y 6 % en total) no cambian, pero dejan de convertir un «gana» en «no concluyente»: junto a la lectura se dice si cabe con el 0,5 % y con el 0,25 % de riesgo. Si no cabe con ninguno, no se migra, y Aleks decide con un ADR, sin releer estos meses. Si solo cabe con el 0,25 %, el riesgo no baja por esta cifra: hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4). La puerta para operar en vivo es otra y no cambia.
> 4. **Qué se hace con cada resultado.** Precisa ADR-0102, punto 6.
>    - *gana*: con los costes de US100.cash leídos y si cabe en la cuenta, un ADR planea el paso al Nasdaq. No se opera ni se sube el riesgo por esta lectura. Sin costes leídos es «gana, PROVISIONAL», y no se migra.
>    - *no gana*, también si lo dice el freno: esta operativa se descarta en el NAS100. Queda como mucho un intento más, con otra temporalidad u otro mercado que el trader ya opere o haya practicado, o parar. Lo eligen Aleks y el trader con un ADR, y nadie mira dentro de los libros del NAS100 para elegirlo. Si es el EURUSD, ese ADR lo reabre (ADR-0102, punto 3).
>    - *no concluyente*: la misma operativa con meses nuevos, que es ese mismo intento, o parar. Antes se arregla la causa, si la hay. Los meses ya leídos no se releen.
>    - *insuficiente*: si faltaron dos meses o más, se para o se gasta el intento. Si no, un ADR nombra hasta dos meses más, antes de recibirlos y una sola vez; se juntan con los comprobados y hay una sola lectura. Levanta para eso el máximo de cuatro meses de ADR-0100 §2. No gasta el intento.
>    - *El intento es uno en total*, venga de donde venga, con su medida y sus meses escritos antes, sin juntar sus operaciones con las de esta. Si no gana, se para. Una medida que se abandona después de que el trader haya operado algún día cuenta como hecha. Dos medidas dan a una estrategia sin ventaja cerca del doble de ocasiones de salir «gana» por suerte, y se dice junto a la lectura del intento.
>    - *La fecha.* Si el 2027-01-31 no hay lectura, hay una prórroga única hasta el 2027-02-28 si ese día hay un mes entregado que no ha caído y el siguiente está entregado. Si no, Aleks decide entre parar y el intento. El 2027-02-28 se lee con lo que haya, y un mes sin entregar ese día cuenta como caído. En las dos fechas, si los meses están entregados y solo queda trabajo del proyecto, se termina y se lee.
> 5. **Los ticks de US100.cash.** [El punto 4 del borrador de ENS, tal cual.]
> 6. **Lo visto antes de decidir, declarado.** De NAS100, lo de ADR-0102, punto 9, y su primer recuadro: ningún resultado y ninguna operación. <Confirmarlo el día del commit; si ha llegado algo, decir qué y quién lo vio.> Las simulaciones con operaciones inventadas (D6). Y sin disimularlo: que los límites dejen de anular el «gana» se decidió después de ver, en esas simulaciones, que con ellos una ventaja real salía «gana» muchas menos veces; ningún dato del trader entró en esa decisión, y ningún libro estaba abierto. También se declara lo que la regla no arregla: el trader conoce sus resultados; el repositorio es público; enero de 2024 ya lo operó en EURUSD; si borra perdedoras sueltas en ratos sin grabar no se ve; y el freno para de más si la ventaja estuviera solo en agosto y enero.
> 7. **La ficha del mes.** [El punto 6 del borrador de ENS, con «la lectura, o hasta que el freno pare» en lugar de «la última lectura».]
> 8. **Lo que no cambia.** El cuerpo de ADR-0102 y sus dos recuadros; ADR-0092, ADR-0098, ADR-0099 y ADR-0101; ninguna cifra pre-registrada fuera de `docs/plan/PREMISA-NASDAQ.yaml`; la lista de meses y su orden; el riesgo del 0,5 %; ningún parámetro ni regla de la spec.
>
> ================ ANEXO C · CASOS QUE TIENEN QUE SALIR ASÍ ================
>
> J, A, G y E son julio, abril, agosto y enero. «Vale» es comprobado; «cae», no válida; «salta», ya operado. Datos inventados.
>
> | # | Meses y datos | Modo | Salida |
> |---|---|---|---|
> | 1 | J vale | lectura | N y «toca pedir abril»; ninguna cifra |
> | 2 | J y A valen, N basta, las dos formas ganarían | lectura | N y «toca pedir agosto»; ni la palabra gana ni ninguna cifra |
> | 3 | J y A valen, N basta, las dos formas dan no_gana | freno | para, y N |
> | 4 | Como 3, pero una forma da no_gana y la otra no | freno | sigue, y N |
> | 5 | Como 2 | freno | sigue, y N; idéntico al 4 salvo N |
> | 6 | J y A valen con 99 operaciones y todo pérdidas | freno | sigue, y N |
> | 7 | J cae, A y G valen | freno | se mira con A y G |
> | 8 | J, A y G declarados | freno | se niega: ya es tarde |
> | 9 | Los cuatro valen y las dos formas ganan | lectura | gana entera, con los costes; y aparte, cabe o no cabe con 0,5 y con 0,25 |
> | 10 | Como 9, y falla la letra d) con 0,5 en una sola forma, y no con 0,25 | lectura | gana; no cabe con 0,5 por d); cabe con 0,25 |
> | 11 | Como 9, y falla con los dos riesgos | lectura | gana; no cabe con ninguno: no se migra |
> | 12 | Uno cae, tres valen y ganan | lectura | gana, con el mes caído y su causa |
> | 13 | Uno cae y otro salta; los dos que valen ganarían | lectura | no_concluyente: faltan dos |
> | 14 | Como 13, y los dos que valen dan no_gana | lectura | no_gana |
> | 15 | J y A caen; G y E sin declarar | lectura | no se pide ninguno más; insuficiente |
> | 16 | Los cuatro valen, uno sin operaciones medidas; los otros tres ganan | lectura | gana |
> | 17 | Los cuatro valen y dos no aportan operaciones | lectura | no puede salir gana |
> | 18 | Los cuatro valen y N es 99 | lectura | insuficiente, solo N |
> | 19 | Como 9, sin costes y sin el escrito de Aleks | lectura | no se lanza, y dice por qué |
> | 20 | Como 9, sin costes y con el escrito | lectura | gana, PROVISIONAL |
> | 21 | Como 20, y después llegan los costes y deja de ganar | lectura | sale con ellos; la anterior queda en el informe |
> | 22 | Mediana real de 2,5 puntos | lectura | se resta 1 punto más en las dos formas y también en la suma en dólares |
> | 23 | Mediana real de 1,0 | lectura | no se devuelve nada |
> | 24 | El freno dijo para y alguien declara agosto | lectura | se niega: la medida terminó |
> | 25 | Una forma gana y la otra no | lectura | no_concluyente, por el spread sin determinar |
> | 26 | J y A valen, G salta desde el principio | freno | se mira con J y A |
> | 27 | J y A valen, G y E faltan | freno | se niega: toca la lectura |
>
> En el 8 y el 24, si el comando no puede saberlo solo, la declaración lo lleva escrito y el test lo cubre.
>
> ================ ANEXO D · LAS CIFRAS DEL CONSULTOR, para contrastar ================
>
> Remuestreo por días, 2.000 réplicas, 50 operaciones al mes, ganadoras de 3,75 R, 4.000 repeticiones. «Gana» de cada 100. La ventaja es antes de restar 0,05 R de spread en una de las dos formas. «De main» no lleva aquí los límites de cuenta; con ellos salía menos.
>
> | Caso | De main, a los dos meses | Nueva | Nueva con freno | El freno para |
> |---|---|---|---|---|
> | Sin ventaja tras el spread, sin break even / con 30 % | 5,0 / 4,3 | 4,4 / 4,7 | 4,4 / 4,6 | 45 / 38 |
> | 0,3 R | 31,0 / 39,3 | 51,4 / 62,8 | 51,1 / 62,6 | 9,5 / 4,0 |
> | 0,5 R | 66,3 / 77,4 | 91,2 / 96,4 | 90,7 / 96,3 | 1,5 / 0,4 |
> | Sin ventaja en total, julio y abril 0,3 R mejores y los otros 0,3 R peores | 40,8 | 3,8 | 3,8 | 6,1 |
> | 0,3 R de media, toda en agosto y enero | 2,4 | 50,8 | 34,9 | 54,9 |
> | Pierde 0,2 R | 0,1 | 0,0 | 0,0 | 89,1 |
>
> ================ ANEXO E · CAMBIOS EN LAS FRASES ================
>
> - En todas: donde dice «primera», «segunda» o «última lectura», «la lectura»; se borra lo que solo servía entre las dos.
> - F1: la palabra del freno, la de la lectura y N no son una cifra de R. Un caso que toque un mes que ya entró en el freno o en la lectura es tardío; en otro mes, no.
> - F5: el final queda «…si en su horario el reloj del gráfico salta hacia delante más de una hora sin que se vea, o vuelve atrás y el trader pone, quita o cambia una orden. Volver atrás solo para dibujar no gasta el día.» La parte del salto de una hora se marca «PENDIENTE de la respuesta del trader: la firma Aleks en la rama de julio, antes de abrir el libro».
> - F6: no se hace ninguna prueba pagada. En su lugar, siempre, las cinco filas de menor D de cada mes se buscan en el vídeo.
> - F8: el huso, como diga su ADR (previsto, el 0104). Sin él no se abre ningún libro.
> - F9: donde dice «la primera lectura» y «la primera, relanzada», «el freno» y «el freno, relanzado»; la condición del byte a byte se queda.
> - F11: sale lo que comparaba las dos lecturas. En su lugar: el revisor compara con git que nada de un mes que entró en el freno cambió antes de la lectura.
> - F13: los costes se leen antes de la lectura; el freno no espera por ellos.
> - F16, nueva: «Antes de que el trader empiece abril, Aleks revisa la grabación de julio, fuera de Claude Code y sin abrir el libro. Mira si hay vídeo de todos los días de mercado; de cada vídeo, solo sus dos primeros minutos, si se oye al trader, si se lee la hora del gráfico y si es la sesión del NAS100; y si el spread y la comisión salen en alguno o hay captura de la configuración. Apunta cuántos días faltan y nada más. Si ve un resultado, lo dice ese día y no lo cuenta a nadie. Si falta más de un día, avisa al consultor antes de pedir abril: el mes de julio caería, y hay que arreglar cómo se graba. Al trader se le dice solo qué cambiar al grabar.»

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-23 y recibida a las 09:48 de Lima, con la rama entregada en a0e24c66. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/enmienda-premisa-nasdaq (2026-12-23), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40s-enmienda-premisa-nasdaq. Mensaje del merge: «merge trabajo/enmienda-premisa-nasdaq: el backtest en NAS100 se lee una sola vez con los cuatro meses, con un freno a los dos y los límites de cuenta aparte (ADR-0103)».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> EL YAML NO CAMBIA: su sha256 sigue siendo f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3. Tampoco el comando, el oráculo ni los tests.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el último run de fix/enmienda-premisa-nasdaq es de a0e24c66 y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si no ha terminado, espera; si trae otro fallo que el conocido, PARADA.
>
> 1.2 LOS SIETE HUECOS: aceptados los siete, H1 a H7, con la frase que pusiste. Dejan de ser PROVISIONALES. H3 y H7 conservan un «gana» solo si lo anterior sale igual byte a byte, y eso basta; H5 no cuenta dos veces la misma apuesta.
>
> 1.3 LO DEMÁS QUE PEDÍAS DECIDIR, por tu número:
> - 2, un «gana» que solo cabe con el 0,25 %: el ADR del riesgo va antes que el que planea el paso. En ADR-0103, punto 3, «hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4)» pasa a «hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4), y va antes que el que planea el paso del punto 4». Es literal de Aleks al pegar esta orden.
> - 3, los costes que llegan más de un mes después de un «gana, PROVISIONAL»: el plazo es de un mes. Pasado, la lectura no se vuelve a sacar si no lo dice el ADR de Aleks que pide `sin_ningun_mes_cubierto`. Se añade al final de F13: «Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.»
> - 4, «insuficiente» con meses nuevos: sí, ese ADR enmienda también el yaml.
> - 5, F14: su última frase pasa a «Si no es 0, la fórmula de `costes_reales.comision` se programa entonces, antes de la lectura o, si los costes llegan después de un «gana, PROVISIONAL», como dice `mientras_no_este_leido`.»
> - 6, las velas de 2023: se queda como está, en «Impacto».
> - 7, un dato mal declarado que se descubre tras el freno: se queda lo estricto. La rama de entrada de cada mes hace F8 antes de lanzar nada.
> - 8, F9 y F12: valen tus dos notas. Se quita de ellas «PROVISIONAL, lo contesta el consultor en la revisión.»
> - a4 del revisor: el trozo que ya no usa nadie se quita la próxima vez que se toque el yaml, no ahora.
> - En la cabecera de ADR-0103, «y la frase del punto 6 sobre el día del commit la pone la sesión» pasa a «la frase del punto 6 sobre el día del commit la pone la sesión, y el final del punto 3 sale de la orden de cierre del 2026-12-23».
> - En PREMISA-NASDAQ-FRASES.md, «(D9 y ANEXO E)» pasa a «(D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23, al pegar la orden de cierre».
> Quita también la palabra PROVISIONALES, y di que el consultor los aceptó el 2026-12-23, en «Impacto» de ADR-0103 y en la última línea del recuadro de COMANDO-PREMISA-NASDAQ.md. En el informe no se toca la primera página: lo dice esta sección.
>
> 1.4 DESVIACIONES: aceptadas las cuatro. NEGATIVAS: ninguna rodeó un control sobre material protegido. Dos ediciones negadas con sed (23:19 y 00:48) se hicieron por otra vía; la segunda, con Edit, es la que toca; la primera, dentro de un guion, no está entre las cuatro y queda aceptada aquí como quinta desviación. El grep del auditor sobre tests/unit/, sin -l ni -c, ya está declarado.
>
> 1.5 DOS TEXTOS VIEJOS. El contrato se amplía en este mismo commit: CLAUDE.md sale de `rutas_protegidas`, que manda sobre las permitidas, y entra en `rutas_permitidas`, junto con docs/validation/ADR-PREMISA-NASDAQ.md; los dos, solo para esto:
> - CLAUDE.md, en la frase de los meses de 2024 del backtest en NAS100: «(julio y abril; si hacen falta, agosto y enero)» pasa a «(julio, abril, agosto y enero, que se piden siempre: ADR-0103)».
> - ADR-PREMISA-NASDAQ.md: un recuadro debajo del inicial, «informe cerrado: el cuerpo no se toca; la regla de los meses, qué se hace con cada lectura y los límites de cuenta los cambia ADR-0103 (trabajo/enmienda-premisa-nasdaq, 2026-12-23)».
>
> 1.6 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11.
> - «Refs»: añade ID:ADR-0103.
> - «Qué es»: su primera frase pasa a «cuatro meses de 2024 en NAS100, julio, abril, agosto y enero, que se piden siempre y en ese orden (ADR-0103), operados por el trader en su plataforma con costes; se leen juntos, una sola vez, con docs/plan/PREMISA-NASDAQ.yaml, y a los dos meses un freno dice solo «para» o «sigue».» Lo demás no cambia.
> - «Estado»: «ABIERTA; HECHOS el comando de la medida (`trabajo/comando-premisa-nasdaq`), la guardia, que bloquea si falla y distingue los libros de NAS100 (`trabajo/guardia-bloquea`), y la enmienda del criterio (`trabajo/enmienda-premisa-nasdaq`). Ahora, el huso con que se lee el libro, con su ADR: sin él no se abre ninguno. Después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro. Esa rama añade 2024-07 a `MESES_LEGIBLES_NAS100`, no a `MESES_DE_DESARROLLO`, y cambia en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`.»
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» cambian los puntos (1) y (2), que quedan así: «(1) el huso con que se lee el libro de NAS100, con su ADR y su programa probado con datos inventados, sin el que no se abre ningún libro (PREMISA-NASDAQ-FRASES.md, F8); (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR; su primer commit abre solo julio en `MESES_LEGIBLES_NAS100`. Aparte: el programa que compara el vídeo con el libro, antes de declarar comprobado el primer mes, y la vía para leer los costes de US100.cash, antes de la lectura (docs/state/DEUDA.md).» Lo demás de F no cambia. La enmienda pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA. Además de lo que la rama ya hizo, dos líneas nuevas: (1) lo que el comando de la premisa no ve y tiene que hacer quien lo lance está en ENMIENDA-PREMISA-NASDAQ.md, anexo, M10; sobre todo X4 (un mes ya entregado se comprueba antes de lanzar la lectura), X7 (si no se miró el freno, lo dice el informe) y X9 (cómo se relanza el freno). Dueño: la rama de entrada de cada mes de NAS100. (2) En docs/plan/PREMISA-NASDAQ.yaml, medidas.misma_apuesta, «su resultado en USD la suma» no lo usa ninguna regla (a4 del revisor). Dueño: la próxima rama que enmiende ese yaml.
>
> D. El registro de HISTORIA dice que lo que hereda la rama de entrada está en DEUDA (C y las filas de §7 de tu informe que son suyas).
>
> E. ERRORES-RECURRENTES. Los del revisor y los dos tuyos de «Para la orden de cierre», más estos, que son errores del consultor; los vieron la sesión, su auditor o el revisor, salvo el orden entre los dos ADR:
> - importa: el ANEXO A cerró una lista con «solo cambian para…» en `lectura.despues_de_leer` mientras `si_el_comando_para` mandaba otra cosa, y dejó sin prever una comisión que llega tarde (H7 y H3); por ahí se perdía un «gana» honesto. Lección: antes de escribir «solo» en una regla, buscar todas las claves que tocan lo mismo.
> - menor: dos frases de Aleks redactadas por el consultor chocaban con el yaml de la misma rama (F9 y F12), y ADR-0103 no decía si el ADR del riesgo va antes que el del paso. Lección: las frases se leen contra el yaml terminado, no contra su borrador.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.
