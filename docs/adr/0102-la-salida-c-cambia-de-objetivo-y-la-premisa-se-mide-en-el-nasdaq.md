---
status: ACTIVE
date: 2026-12-21
phase: post-F14 (rama `trabajo/adr-premisa-nasdaq`, R4.7 de la hoja de ruta; antes de que el libro del trader en NAS100 llegue a nadie del proyecto)
---

# 0102 · La salida C cambia de objetivo, con condición, y la premisa se mide en el Nasdaq

> Decisión de Aleks con el trader del 2026-12-20, propuesta y redactada por el consultor (encargo de
> `trabajo/adr-premisa-nasdaq`, D1, recibido el 2026-12-21). Es el ADR que piden ADR-0098 §3 C y
> ADR-0099 §7. La «Decision» es literal del encargo, con la frase que su añadido del mismo día suma
> al punto 9 y con el punto 11, que es del añadido A8, también del 2026-12-21; las demás secciones
> las redacta la sesión con lo que el encargo da, sin añadir ninguna regla. Entra en el mismo commit
> que `docs/plan/PREMISA-NASDAQ.yaml` y su test, que los recuadros de ADR-0098 §3, ADR-0099 §7 y
> ADR-0100 §4, y que la NOTA de ADR-0039 §1.

## Decision

1. **La salida C.** De las tres opciones de ADR-0099 §7 se elige, de la tercera, cambiar de objetivo y no parar, con condición: el objetivo que se pone a prueba es la misma estrategia del trader en el NAS100, que en FTMO es el CFD US100.cash de la cuenta 2-Step Swing. No es todavía una migración: lo que se hace depende de la lectura del punto 6. La primera opción (seguir con las sesiones de fidelidad en EURUSD) no se elige, porque ADR-0098 §3 pide que el trader gane con nuestros costes antes de seguir afinando, y lo medido no lo dice. La segunda (la sombra en diferido de R7.3) tampoco: compara al bot con el trader sobre días recientes, y la premisa que los dos comparten sigue sin demostrar.
2. **El plazo.** ADR-0099 §7 ponía este ADR, como tarde, en la semana en que llegaran los ingenieros (hacia el 2026-12-03). Se escribe después, y el retraso se declara: el 2026-12-05 se decidió esperar a julio de 2024 en EURUSD, que no llegó.
3. **El EURUSD en M1 queda congelado, no borrado.** No se graba la sesión 9, no se piden más meses de EURUSD y no se corre ninguna medida nueva de fidelidad. Julio de 2024 en EURUSD no se hace, así que la medida de ADR-0100 §3 y §4 no se completa: su lectura no llegará, y enero de 2024 no se mide solo. Las particiones reservadas siguen reservadas. Reabrirlo pide un ADR.
4. **De dónde sale el Nasdaq.** De la palabra del trader, no de una cifra: en la sesión 1, preguntado por dónde ampliar, contestó que si la operativa se puede calcar tal cual, sería el NASDAQ (`fb-2026-09-09-sesion-01-4418c127`). La hoja de ruta (R7.2) ponía los otros activos después de tener el bot de EURUSD funcionando; este ADR adelanta el NASDAQ, solo para medir la premisa. Sigue en pie lo demás de R7.2: cada activo con su fidelidad, su holdout y su puerta de rentabilidad, sin heredar nada de EURUSD.
5. **La medida.** El backtest del trader en NAS100, con las condiciones, la regla de «Cuándo vale», las medidas y la lectura de docs/plan/PREMISA-NASDAQ.yaml, fijado por su sha256. Su «Cuándo vale» relaja, a sabiendas, la regla de tolerancia cero con que se leyó enero de 2024 (VOZ-ENERO-2024.md) y lo que pide ADR-0100 §2. Con la de tolerancia cero no quedó comprobado ninguno de los dos meses comparados con su vídeo, julio de 2026 y enero de 2024. La regla del spread que no se ve (ADR-0101, punto 1) se aplica a NAS100 por este ADR. Los meses son julio y abril de 2024, y la extensión, agosto y enero de 2024, en ese orden, solo por N o para reponer un mes que no vale, nunca por el resultado. En NAS100 son material de construcción por este ADR, para la premisa y nada más, con el régimen de ADR-0100 §2: entran SIN ABRIR y fuera del repo hasta su rama, no van a meses_reservados.yaml y no son construccion de criterio_fidelidad.yaml. A cualquier otro mes de NAS100 que llegue se le aplica la regla de docs/runbooks/MIRAR-EL-MATERIAL.md para el material recibido, y no se abre hasta el ADR que lo reparta.
6. **Qué se hace con cada lectura.**
   - *gana*: un ADR nuevo decide la migración, con el instrumento, el reparto de meses de NAS100 en construcción y examen, y la fidelidad desde cero. El bot no opera en NAS100 por esta lectura: le falta su puerta de rentabilidad. Si la lectura es «gana, PROVISIONAL», porque falta leer los costes reales de US100.cash, ese ADR no se escribe hasta leerlos y volver a sacar la lectura con ellos.
   - *no concluyente*: no se migra con esto solo. Aleks decide con un ADR.
   - *no gana*: el NAS100 con esa operativa se descarta. Aleks y el trader eligen con un ADR entre otra temporalidad, otro mercado o parar.
   - *insuficiente*: se dice qué faltó, no se lee ninguna cifra y decide Aleks. Un mes «no válida» no es una lectura: no cuenta y se repone con el siguiente de la lista. Si el 2027-01-31 todavía no hay lectura, decide Aleks: esa fecha no da ninguna, solo obliga a decidir.
7. **El riesgo por operación.** Sigue en el 0,5 %. Subirlo pide un ADR posterior a una lectura «gana», y que con el riesgo propuesto se sigan cumpliendo los dos límites de cuenta que ya están pre-registrados en el bloque rentabilidad de criterio_fidelidad.yaml (`perdida_diaria_max` y `perdida_total_max`). Los costes menores no son un motivo: el coste en R no depende del riesgo.
8. **Lo que ADR-0098 §3 C mandó revisar y queda como está.** El deslizamiento: la medida de órdenes de F17 no se corre en una prueba gratuita (FTMO contestó el 2026-11-27 que las órdenes repetidas solo para medir pueden tratarse como participación no genuina); queda sin vía decidida, `docs/plan/F17-ORDENES.yaml` no cambia, y la fija el ADR de la migración si la lectura es «gana», porque la puerta de rentabilidad lo pide antes de operar. El material sin vídeo y las 24 operaciones de julio de 2026 sin comprobar (S-14): límite declarado de las cifras de EURUSD, sin rama; julio de 2026 sigue «provisional». El contraste de la premisa con el trader: no se pudo hacer con resultados reales, porque contestó que hoy opera la estrategia solo en backtest, y que en sus backtests no usó spread ni comisión (CONTRASTE-TRADER.md §6.3); en ese mismo mensaje nombró FundedNext, y las dos cosas siguen sin conciliar. Este backtest, con costes, ocupa su lugar. A-16: abierta para EURUSD; en NAS100 el trader y el simulador usarían el mismo proveedor, Dukascopy, pero el bot decidiría con los precios de FTMO, así que habrá que medirla otra vez. Las cuatro diferencias de spread de F17: no se combinan. R17 (el tamaño de las órdenes frente al historial del trader): riesgo aceptado y declarado; un stop más ancho lo reduce.
9. **Lo visto antes de decidir, declarado.** De EURUSD: el techo de la corrida (3), −0,239 R en 191 operaciones; la tabla del puente, con todo_junto en +0,022 R, «no concluyente» por el R y «no gana» por la lectura de ADR-0098 §2, porque incumple el límite diario; los dos diagnósticos de ADR-0100 §5 y §6; las cifras de julio frente al pivote en la corrida (3) y tras la activación del 2026-12-02; las diferencias de spread de F17; y lo declarado de enero de 2024 en ADR-0101, punto 3. Con ellas el consultor comparó costes entre mercados el 2026-12-20 y el 2026-12-21, con stops del Nasdaq supuestos y no medidos; el 2026-12-21, antes de escribir este ADR, se estimó además el tamaño del stop por horas con las velas de julio de 2024, sin ninguna operación ni resultado de NAS100. De NAS100: la configuración del trader y una orden de prueba rechazada, con unas velas del gráfico alrededor de la apertura del 2024-07-01; ningún resultado ni ninguna operación. Lo que se le enseñó al trader sigue SIN DETERMINAR (CONTRASTE-TRADER.md §6.6): Aleks dijo el 2026-12-05 que en la reunión del 2026-11-23 le contó lo que pasaba, sin darle números, y en un audio de ese día el trader menciona 191 operaciones, el número de la corrida (3). Es una posible desviación de ADR-0098 §3 C que no se puede confirmar ni descartar. La consecuencia: este backtest no es una prueba ciega, porque el trader sabe que el proyecto duda de los costes; lo protegen la voz en directo, el libro completo y que esta lectura está escrita antes de que llegue.
10. **Lo que no cambia.** Ninguna cifra de criterio_fidelidad.yaml, META-TECHO-PAREJAS.yaml, PREMISA-COSTES.yaml, MEDIDA-COSTES-2024.yaml ni PIVOTES-SESION-7.yaml; ningún parámetro ni regla de la spec; la firma y el tipo de cuenta (ADR-0026).
11. La excepción de ADR-0039 §1 se extiende a los libros de NAS100 de este backtest (julio, abril, agosto y enero de 2024): Aleks lee solo su columna de fechas, la mínima y la máxima de dateStart, una vez y antes de declarar cada libro, para comprobar que no trae días de otros meses, y se declara el mismo día en HOLDOUT-EXPOSICIONES.md. Estos meses no se sortean.

> **RECUADRO (2026-12-21, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml se enmienda tras la revisión de la rama; su sha256 lo fija su test. (1) Punto 5, «Cuándo vale»: la hora se compara con un margen, porque el trader traza la caja en M3, y una entrada que se desvía se admite hasta un máximo; siguen sin admitir ningún fallo la dirección, la hora fuera de margen, las operaciones llenadas sin fila y un spread, una comisión o un deslizamiento distintos de los fijados. (2) Punto 5, los meses: uno que el trader recorrió para elegir su operativa se salta, como uno ya operado; si cambia de temporalidades entre meses, manda la operativa del primero comprobado; un mes a medias no se lee; los meses que no valieron se listan junto a toda lectura; y un «gana» pasa a «no concluyente» si más de uno cayó por algo que depende del trader, o si incluye un mes que el trader reconoce tarde haber operado o recorrido antes. (3) Punto 6: sin ningún mes de US100.cash cubierto, o sin vía para leerlo, la lectura se queda en «gana, PROVISIONAL», no se migra y Aleks decide con un ADR. (4) Punto 8: «un stop más ancho lo reduce», sobre R17, no tiene fuente y no se usa. (5) Punto 9: a lo visto se añaden los totales de los libros del trader vistos el 2026-11-24, las demás cifras de FTMO de F17-CORRIDA-HISTORIAL.md §F6 y que el trader trazará la caja en M3, dato que el consultor tenía desde las 17:27 y no puso en el encargo; y la cifra de operaciones del audio es de la transcripción automática, sin comprobar.

> **RECUADRO (2026-12-21, segunda enmienda, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml gana un plazo de 14 días para lo que se le pide al trader, el orden con que se lee la hora, la salida de las operaciones llenadas que no se pueden situar (se cuentan aparte y no anulan hasta el 10 % de las filas, lo que matiza el punto (1) del recuadro anterior), el control de que el spread de FTMO varía (d1 de F17-HISTORIAL.yaml) y una regla para lo no previsto: lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, un «gana» pasa a «no concluyente».

> **ENMENDADO POR ADR-0103 (2026-12-23, `trabajo/enmienda-premisa-nasdaq`, tercera enmienda, antes de que llegue ningún libro; el cuerpo y los recuadros anteriores no se tocan). Decisión de Aleks, a propuesta del consultor.** Tres puntos de la «Decision» ya no rigen como están escritos. Punto 5: los cuatro meses, julio, abril, agosto y enero de 2024, se piden siempre y en ese orden, y ya no «solo por N o para reponer un mes que no vale»; se leen juntos una sola vez, y a los dos meses un freno dice solo «para» o «sigue». Punto 6: qué se hace con cada lectura, y con el 2027-01-31, lo precisa ADR-0103, punto 4; y un mes caído ya no se repone con el siguiente de la lista, contra lo que dice ese punto: con uno menos se lee con tres, y con dos menos no puede salir «gana». Punto 7: el 0,25 % entra solo como un riesgo que se prueba contra los límites de cuenta; el riesgo por operación sigue en el 0,5 %. Las razones y lo visto antes de decidir están en ADR-0103.
>
> Además, PREMISA-NASDAQ.yaml cambia estas reglas, y manda su texto. (1) *Los meses:* uno que el trader recorrió para lo que fuera, y no solo para elegir su operativa, fuera de la pasada que graba, cuenta como ya recorrido. (2) *«Cuándo vale»:* las condiciones pasan de seis a siete, porque las filas de sesiones sin grabar o sin voz no pueden pasar del 10 %, ni los días de mercado sin vídeo del 5 %, que es uno al mes; un día con más operaciones llenadas que las del libro tumba el mes, lo que acota el 10 % del segundo recuadro; y también lo tumba haber dejado sin tomar más de una entrada que daba por válida; la cifra que enseñe la casilla del spread o la de la comisión se compara tal cual, aunque no lleve unidad, y lo que el trader solo dice puede cumplir la condición, pero no la tumba; y su escrito dice también si cierra por partes o abre más de una orden para la misma idea, y con qué riesgo. (3) *Los meses que faltan:* «gana» pide al menos tres meses comprobados con operaciones medidas; en cuanto dos han caído o se han saltado, por la causa que sea y no solo por algo que depende del trader, como decía el primer recuadro, ya no puede salir y no se piden más. (4) *Qué se mide:* las filas de una misma apuesta son una operación; una orden sin llenar y una fila de otro mes quedan fuera y contadas, sin tumbar el mes, salvo que las sin llenar que ni el vídeo ni la voz confirman pasen del 10 % de las filas; una posición abierta es un mes sin terminar; una D que no pasa del spread sale como la D igual a 0; el sorteo usa los días en orden cronológico; muy pocos días con operaciones cuentan como falta de muestra; y la comisión real, si no es 0, ya tiene su fórmula. (5) *Un control que para antes de imprimir:* el signo de cada fila contra su resultado en USD, que ADR-0100 §3 solo contaba; y un «gana» baja si la suma del resultado en USD de los meses leídos, menos el spread y los costes reales de cada fila, no es mayor que 0. (6) *Los límites de cuenta* se miran en toda lectura que no sea «insuficiente», con el 0,5 % y con el 0,25 % de riesgo, y se contestan aparte: que fallen ya no baja un «gana»; si no cabe con ninguno, no se migra. (7) *Lo ya leído no se toca:* un mes que entró en el freno o en la lectura no sale de ella, y cambiar algo de lo leído cuesta el «gana». Los costes de US100.cash se leen antes de la lectura, y sin ellos no se lanza, salvo que Aleks escriba que no hay vía. (8) *Punto 11:* si las fechas del libro traen días de otro mes, Aleks lo dice y decide `medidas.fila_de_otro_mes`; un fichero vuelto a exportar es otro libro, y también se le leen solo sus dos fechas.

> **ENMENDADO POR ADR-0105 (2026-12-25, `trabajo/enmienda-respuestas-nasdaq`, cuarta enmienda, antes de que nadie del proyecto abra ningún libro ni ningún vídeo del trader en NAS100; el cuerpo y los recuadros anteriores no se tocan). Decisión de Aleks, con sus respuestas del 2026-12-24 y del 2026-12-25, preguntadas y propuestas por el consultor.** Punto 5: PREMISA-NASDAQ.yaml dice ahora lo que no decía, y manda su texto. (1) *Los meses:* qué vuelta atrás en el replay sigue siendo la única pasada, y que cualquier otra, también empezar de nuevo un mes que ya se estaba grabando, se trata como una declaración tardía que lo reconoce; y cuándo las filas del libro de un mes dicen que otro está recorrido en parte. (2) *«Cuándo vale»:* cuándo cuenta una entrada borrada al volver atrás; la salida de una operación reabierta se compara, y solo se dice; una operación de alrededor de la medianoche puede casar con una fila del día de al lado; una COINCIDE o una ENTRADA DESVIADA dudosa la vuelve a mirar antes otro lector; y una llenada que solo aparece al volver al vídeo, sin fila, se dice y no cuenta en `sin_fila`. (3) *Qué se mide:* las filas sin llenar que nadie confirma cuentan solo para su propio límite; una apuesta con filas libres casa también con lo que quedó sin fila, primero con las llenadas del otro lado; en la cuenta de operaciones de un día, el libro cuenta una por fila; y sale «su resultado en USD la suma», que ninguna regla usaba. (4) *Los costes:* la comisión que se ve se resta aunque no haya historial, y entra en la suma en dólares; y los minutos en que US100.cash está cerrado no cuentan. (5) *Los límites de cuenta:* una operación que abre a las 00:00:00 en punto cuenta como abierta, como ya hacía el comando. Ninguna cifra cambia. Las respuestas una a una, lo que añadió el consultor y lo que se sabía al decidir están en ADR-0105.

## Problema que resuelve

La salida C de ADR-0098 §3 deja parada la fidelidad hasta que un ADR de Aleks decida si se sigue y
cómo, y ADR-0099 §7 acota ese ADR: entre qué opciones elige, para cuándo y que declare lo visto. La
medida que tenía que alimentarlo, la de ADR-0100, esperaba un segundo mes en EURUSD que no llegó. El
2026-12-20 Aleks y el trader decidieron dejar de perseguir los costes del EURUSD en M1 y probar la
estrategia en el Nasdaq, y el trader ya está haciendo el backtest de julio de 2024. Sin este ADR, el
libro llegaría sin objetivo decidido y sin una lectura escrita antes de verlo.

ADR-0099 §7 pide además leer los dos diagnósticos de ADR-0100 y decir qué falta. Los diagnósticos
(DIAGNOSTICO-PREMISA.md): enero y julio son peores también para el trader, y el techo con lote fijo de
`todo_junto` es «no concluyente»; ninguno dice que la premisa se cumpla en EURUSD. Lo que falta al
escribir este ADR: la lectura del backtest en EURUSD, que ya no llegará (punto 3), y el deslizamiento
de F17 (punto 8). Los costes reales de US100.cash y la operativa del trader en el Nasdaq por escrito
tampoco están (puntos 5 y 6).

## Alternativas consideradas

Las cifras de costes que hay detrás de (a), (b) y (c) son estimaciones del consultor sin medir, y por
eso no se copian.

- (a) El EURUSD con la entrada en M5.
- (b) Futuros del Nasdaq (NQ o MNQ) en otra firma.
- (c) El S&P 500.
- (d) Completar antes julio de 2024 en EURUSD.
- (e) Migrar el motor al Nasdaq antes de medir la premisa.
- Lo elegido: medir la premisa en el NAS100 con un backtest del trader con costes, y decidir la
  migración después, según la lectura (puntos 1, 5 y 6).

Las dos primeras opciones de ADR-0099 §7, seguir con las sesiones de fidelidad en EURUSD y la sombra
en diferido, se descartan en el punto 1.

## Por que elegimos esta opcion

Pone a prueba la premisa donde el trader dijo que ampliaría si la operativa se puede calcar tal cual
(punto 4), con costes puestos en su plataforma y antes de tocar el motor. La lectura y lo que se hace
con cada resultado quedan escritos antes de que llegue el libro.

## Por que descartamos las demas

- **(a)** Baja el coste, pero sobre el papel, según la estimación del consultor sin medir, queda más
  caro que el Nasdaq con un stop de la misma proporción, y no es lo que el trader dijo que calca
  mejor. Sigue siendo la salida natural si el NAS100 no gana.
- **(b)** Menos coste por operación, según la misma estimación sin medir, pero otra plataforma, otra
  firma y rehacer la capa de MT5. Puede entrar por otro ADR.
- **(c)** Más coste en proporción al movimiento, según la estimación del consultor, sin medir.
- **(d)** Gasta al trader en un objetivo que ya no se persigue.
- **(e)** Repetiría el orden que llevó a la salida C.

## Impacto

- `docs/plan/PREMISA-NASDAQ.yaml`, el criterio de la medida, fijado por su sha256 en
  `tests/unit/test_premisa_nasdaq.py`.
- Recuadros en ADR-0098 §3, ADR-0099 §7 y ADR-0100 §4, y las notas de sus filas en el índice.
- Una NOTA en ADR-0039 §1, con la excepción del punto 11.
- `CLAUDE.md` y `docs/runbooks/MIRAR-EL-MATERIAL.md`, que listan los meses de construcción, nombran
  los del backtest en NAS100.
- La rama de entrada de cada mes: amplía la guardia, baja las velas de NAS100, mide la escala de los
  precios y el huso del libro, y lee su «Cuándo vale». El comando de la medida no existe todavía.
- La hoja de ruta, la Next Action y la deuda cambian en el cierre de la rama, con la orden de Aleks.

## Fecha / fase

2026-12-21, rama trabajo/adr-premisa-nasdaq, R4.7

## Estado

ACTIVE (decisión de Aleks con el trader del 2026-12-20, propuesta por el consultor; resuelve la salida
C de ADR-0098 §3 y cumple ADR-0099 §7; congela el EURUSD en M1; pre-registra la medida en NAS100 en
`docs/plan/PREMISA-NASDAQ.yaml`; declara lo visto; no cambia ninguna cifra pre-registrada, ningún
parámetro ni ninguna regla de la spec)
