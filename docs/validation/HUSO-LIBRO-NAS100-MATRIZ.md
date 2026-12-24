# HUSO-LIBRO-NAS100 · Anexo 1: la matriz de casos (D6)

> Anexo de `docs/validation/HUSO-LIBRO-NAS100.md`. La escribió el 2026-12-23 un agente que no
> escribe código, antes que los programas, y va tal como la entregó. El «borrador» que cita es el
> de ADR-0104, «ENS» es el diagnóstico del 2026-12-22, «DIS» son las notas de diseño de la sesión,
> que no entran en el repo, y «sí» sale en el programa sin tilde. Los tests llevan estos ids.
> P23 y la última frase de G8 las añadió la sesión tras el revisor.

Todo es INVENTADO, salvo S01 y E01, que usan las velas públicas de 2023. «Hueco Gn»: la salida es PROVISIONAL (lista al final).
Fuentes: «D1»…«D5», el encargo; «B n», el punto n de la «Decision» del borrador; «F8»; «DIS», el diseño de la sesión; «común», `medir`/`comparables`/`decidir` de `huso_por_velas.py`.

## H · scripts/huso_nas100.py

**Base de H** (lo que un caso no dice, es esto). Mes 2024-07; `precio_por_punto` 1; dataset USATECHIDXUSD, escala 1000, de 2024-06-30 a 2024-07-31, con vela en todos los minutos que se piden; el criterio real (2 puntos, 0,80, 0,50, aviso 0,90, 20 filas, control 1000 / 0,99 / 0,10); spread 1,5. Libro de 40 filas llenadas y distintas, a horas cuyo día sale igual con los dos husos, escrito en UTC: UTC 40/40, Madrid 4/40; a un minuto, tasas más bajas; control b) 1000 de 1000 en los dos. Salida de la base: UTC, código 0, sin avisos.
«a/n» es dentro/total. En cada caso con filas se imprimen además los recuentos, la cuenta de cada huso y el diagnóstico (D1c).

### H1 · No se puede medir (ERROR, código 1, sin veredicto) y argumentos (código 2)

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H01 | Mes 2024-10: la distancia entre UTC y Madrid cambia el día 27 | ERROR, 1; el libro no se abre | B5, D1d, DIS (G12) |
| H02 | Mes 2024-03, con el cambio el día 31, y un libro con filas solo hasta el 28 | ERROR, 1; se mira el calendario, no las filas | B5, DIS |
| H03 | Dataset desde 2024-07-01 (empieza tarde) | ERROR, 1, sin abrir el libro | D3 |
| H04 | Dataset desde 2024-06-29 (antes de la víspera) | ERROR, 1 | D3, al pie de la letra (G9) |
| H05 | Dataset hasta 2024-07-30 (acaba pronto). Y otro hasta 2024-08-05 | El primero, ERROR, 1. El segundo se mide igual que la base | DIS |
| H06 | Dataset de EURUSD con las fechas buenas | ERROR, 1 | DIS |
| H07 | Dataset con escala 1: 1,5 puntos de spread no son un entero de unidades | ERROR, 1 | DIS |
| H08 | Al yaml le falta `avisa_por_debajo_de`; y otro con una clave de más | ERROR, 1, los dos | D3 (claves exactas) |
| H09 | Una sola fecha de 40 en otro formato; y un libro sin la columna `avgClosePrice` | ERROR, 1, los dos; el mensaje no trae la fecha | lector (medido), ADR-0039 §1 |
| H10 | `--mes 2024-13`; `--precio-por-punto` 0, -1, abc o 3; formato fuera del vocabulario | Código 2 | DIS (G7) |

### H2 · Qué filas cuentan

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H11 | Libro vacío: solo la cabecera | NO CONCLUYENTE, `pocas_filas`, 3; 0 filas; sin tasas ni diagnóstico, y sin división por cero | B4, DIS |
| H12 | 19 filas, UTC 19/19 y Madrid 2/19 | NO CONCLUYENTE, `pocas_filas`, 3; con tasas y diagnóstico | B4, D1c |
| H13 | 20 filas, UTC 20/20 y Madrid 2/20 | UTC, 0 | B4 |
| H14 | 10 operaciones, cada una en tres filas iguales en `dateStart` y `entryPrice`, con salidas distintas | 10 comparables, 20 repetidas; `pocas_filas`, 3 | B4 |
| H15 | 40 buenas y 10 más con la entrada a 60 puntos de su vela, todas con `dateEnd` puesto. Su `avgClosePrice`: vacía, "0", "0.00", espacios o celda ausente, dos de cada | 40 comparables, 10 sin llenar; UTC, 0 | D1b |
| H16 | Una posición abierta: `avgClosePrice` vacía y, en el libro, un resultado en USD de 150 | Sin llenar 1; no se mira el USD | D1b |
| H17 | Una fila sin llenar con la misma hora y entrada que otra llenada | Sin llenar 1, repetidas 0; la llenada cuenta | D1b, B4 (primero se quitan las sin llenar) |
| H18 | 21 llenadas, dos de ellas con la entrada "" y "abc" | 19 comparables, sin entrada numérica 2; `pocas_filas`, 3 | común, DIS |
| H19 | Una fila "2024-07-10 22:30:00": con UTC es el día 11 en Madrid y con Madrid el 10. Más 20 buenas | 20 comparables, frontera sí; UTC, 0 | B4 |
| H20 | "2024-07-31 22:30:00" (solo sale con Madrid) y "2024-06-30 22:30:00" (solo sale con UTC). Y, aparte, una de 2024-08-05 10:00 (de otro mes con los dos) | Las dos primeras, fuera y frontera sí. La tercera no sale en ningún recuento, y ella sola deja frontera no | B4, común, lector |
| H21 | Dos filas en sábado, sin vela con ningún huso, entre 40 | Cuentan en el total y no dentro: 38/40, 2 sin vela; UTC, 0 | común |

### H3 · Dentro o fuera de la vela (mínima 20.000,000, máxima 20.010,000)

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H22 | Entradas 20.012,000 y 19.998,000 (justo en el límite); y 20.012,001 y 19.997,999 (a una unidad) | Dentro las dos primeras; fuera las otras dos | B2 |
| H23 | Entrada 20.012,0005: a media unidad | Dentro, porque `medir` corta los decimales | común (G16) |
| H24 | `dateStart` a las 10:15:59 | Se mira la vela de las 10:15, no la de las 10:16 | común |
| H25 | Precios por 10 con `precio_por_punto` 1. El mismo libro con 10. El de la base con el dataset congelado a escala 100 y velas en milésimas | 0/40, `ninguno_llega`, 3. UTC, 0. `ninguno_llega`, 3 | B7, D3 |

### H4 · Los umbrales y las causas

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H26 | UTC 16/20 (80 % justo) y Madrid 10/20 (50 % justo) | UTC, 0; AVISO de tasa por debajo del 90 % | D1a, D1c |
| H27 | UTC 79/99 (79,8 %) y Madrid 20/99; a un minuto, ninguno llega | NO CONCLUYENTE, `ninguno_llega`, 3 | D1a |
| H28 | UTC 100/100 y Madrid 49/100; 51/100; y 100/100 | El primero, UTC, 0. Los otros dos, `los_dos_altos`, 3 | D1a |
| H29 | Libro escrito en Madrid: Madrid 40/40, UTC 4/40 | Europe/Madrid, 0; el diagnóstico enseña UTC+2 y eso no es un aviso | D1a, B7 |
| H30 | Libro escrito en Nueva York; y otro en UTC+1 fijo | `ninguno_llega`, 3; el diagnóstico enseña UTC-4 y UTC+1 y no declara | B3, B7 |
| H31 | UTC 15/20 y Madrid 3/20. Con un minuto más, UTC 16/20; y en otro libro, 15/20 | `un_minuto_movido`, 3; y `ninguno_llega`, 3 | B7 |

### H5 · Los avisos de D1c (todos con código 0)

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H32 | UTC 18/20 (90 % justo); y UTC 89/99 (89,9 %) | UTC, 0, los dos: el primero sin aviso de tasa, el segundo con él | D1c, DIS (G5) |
| H33 | UTC 19/20; con un minuto menos, 19/20 | UTC, sin aviso de minuto | D1c (G5) |
| H34 | UTC 16/20; con un minuto menos, 20/20 | UTC, los dos avisos | D1c |
| H35 | UTC 19/20; a un minuto, UTC 12/20; Madrid 2/20, y a un minuto 6/20 | UTC, sin avisos: solo cuenta la tasa del huso declarado | D1c («su tasa») |

### H6 · Velas que faltan y control b)

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H36 | UTC 18/20, con 2 sin vela (10 % justo) | Se prueba; UTC, 0 | B6b, D1d |
| H37 | UTC 17/20, con 3 sin vela (15 %); Madrid 2/20 | NO CONCLUYENTE, `faltan_velas`, 3 | B6b, D1d (G2) |
| H38 | UTC 20/20; a Madrid le faltan 3 velas de 20 | UTC, 0; dice que Madrid no se prueba | B6b |
| H39 | Un día sin velas en el dataset se lleva 5 de 20 filas: UTC 15/20, 5 sin vela | `ninguno_llega`, 3, y se ve «5 sin vela» | D1a, común |
| H40 | El control acierta 990 de 1000 en el peor de los dos husos. Y 989 | UTC, 0. `el_control_falla`, 3 | B6b |
| H41 | Con el libro en UTC (el que saldría), 1000; en Madrid, 989 | `el_control_falla`, 3 | B6b («en cada uno de los dos») (G1) |
| H42 | El mismo libro, dos veces | La misma salida, byte a byte | semilla del yaml |

### H7 · Dos causas a la vez, libro ya declarado y salida

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| H43 | 19 filas, y los dos husos 19/19 | `pocas_filas` | DIS, orden 1 |
| H44 | UTC 17/20 con 3 sin vela, Madrid 11/20 y, con un minuto más, UTC 20/20 | `los_dos_altos` | DIS, orden 2 antes que 3 y 5 |
| H45 | UTC 17/20 con 3 sin vela, y el control en Madrid acierta 900 de 1000 | `faltan_velas` | DIS, orden 5 antes que 6 |
| H46 | Libro declarado UTC: sale UTC; sale Madrid; sale NO CONCLUYENTE | COINCIDE, 0; NO COINCIDE, 3; NO COINCIDE con su causa, 3 | B6a, DIS (G15) |
| H47 | Libro declarado con un formato y `--formato` con el otro | ERROR, 1 | común |
| H48 | Cualquier libro, con valores centinela en fecha, precio y salida | Ningún centinela en la salida ni en los errores; `libros.yaml` queda igual | B8, D1b, D3 |

## E · scripts/velas_nas100.py escala

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| E01 | Un día público de julio de 2023, mediana de unos 15.457.000 | Escala 1000, código 0 | D5a |
| E02 | Mediana 10.000.000; y 40.000.000 | 1000 en los dos (bordes dentro) | D5a (G6) |
| E03 | Mediana 9.999.999; y 40.000.001 | ERROR, 1: ninguna potencia sirve | D5a |
| E04 | Mediana 2.000, que pediría multiplicar por 10 | ERROR, 1: la escala es un entero de 1 o más | D5a, `congelar` (G6) |
| E05 | 60 velas de verdad a 20.000.000 y 600 planas sin volumen a 1 | 1000: las planas no entran en la mediana | DIS |
| E06 | Un sábado, solo con planas; un fichero de 0 bytes; uno que no es LZMA | ERROR, 1, los tres | DIS, `decodificar_bi5` |
| E07 | El .bi5 no está y no se pide `--bajar` | ERROR, 1, sin tocar la red | D5a |
| E08 | No está, con `--bajar` y una descarga inventada; y otra vez | 1000, 0; queda el .bi5 y ningún manifiesto; la segunda no descarga | D5a, `con_cache` |
| E09 | `--bajar` con un 404; y con un 503 tras los reintentos | ERROR, 1, los dos. El 404 deja una marca y no se vuelve a pedir; el 503 no deja nada | `con_cache` |

## S · scripts/velas_nas100.py dias-sin-velas

Base de S: mes 2024-07, dataset USATECHIDXUSD de 2024-06-30 a 2024-07-31.

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| S01 | Velas públicas de 2023-07, desde 2023-06-30, con el 25 y el 26 congelados como ausentes | Lista: 2023-07-04 y 2023-07-26. Aparte, ausentes: 25 y 26. El 25 no va en la lista: tiene 120 velas del día UTC 24. Código 0 | D5b |
| S02 | Todos los días de lunes a viernes con velas | Lista vacía, y lo dice; 0 | D5b |
| S03 | El miércoles 10, con una sola vela | No sale | D5b («ninguna») |
| S04 | Los sábados y domingos, sin velas | No salen | D5b |
| S05 | El jueves 4 solo tiene velas de 22:00 a 22:14 UTC, que en Madrid son del día 5 | Sale el 4, y no va como ausente | D5b (huso_operativa) |
| S06 | Ausente el domingo UTC 7; el lunes 8 tiene velas desde las 00:00 UTC | El 8 no va en la lista; el 7 se marca aparte | D5b (G10) |
| S07 | Desde 2024-07-01; y hasta 2024-07-30 | ERROR, 1, los dos | D5b |
| S08 | De 2024-06-01 a 2024-08-31, con el 5 de junio y el 5 de agosto sin velas | Solo julio: ninguno de los dos sale; 0 | D5b, DIS |
| S09 | Falta un CSV en disco, o su hash no es el del manifiesto | ERROR, 1 | `cargar_ventana` |
| S10 | Dataset de EURUSD | ERROR, 1 | (G9) |

## P · scripts/velas_nas100.py precios

**Base de P.** Mes 2024-07, `precio_por_punto` 1, libro declarado en UTC, 20 filas llenadas. Velas del mes: mínimo 18.000,000 y máximo 20.000,000; diferencia 2.000; margen 200. Vale de 17.800,000 a 20.200,000. Stops a 20 puntos. Salida: `PRECIOS: sí`, código 0.

| Id | Entrada | Salida | Regla |
|---|---|---|---|
| P01 | La base, y 1 sin llenar, 1 sin stop y 1 con la salida en agosto | Sí, 0; llenadas 22, sin llenar 1, sin stop 1, salidas de otro mes 1 | D5c |
| P02 | Entradas en 20.200,000 y 17.800,000; y en otro libro, en 20.200,001 y 17.799,999 | Sí, 0; y no, 3: entrada, 2 filas | F8, D5c |
| P03 | Las mismas cuatro cifras, en salidas de julio | Sí con las dos primeras; no, salida, 2 filas, con las otras | F8 |
| P04 | Una salida en 25.000 con `dateEnd` 2024-08-02 | No se comprueba; salidas de otro mes 1; sí, 0 | F8 |
| P05 | Libro en UTC, salida en 25.000 con `dateEnd` 2024-07-31 21:59; y con 22:00 | La primera es de julio: no, salida, 1. La segunda es de agosto en Madrid: sí | D5c (huso_operativa) |
| P06 | Un stop a 2.000,000 puntos; y otro a 2.000,001 | Sí; no, 3: stop, 1 fila | F8 (sin margen) |
| P07 | Un stop vacío, y otro con espacios | Fuera de la regla del stop; sin stop 2; sí, 0 | D5c |
| P08 | Un stop de 30 puntos puesto a cien veces: 3.000 | No, 3: stop, 1 | D6, F8 |
| P09 | Un stop de 15 puntos puesto a cien veces: 1.500 | Sí, 0: F8 no lo ve | F8 (G14) |
| P10 | Un stop a "0" | No, 3: stop, 1 | F8 (G13) |
| P11 | Tres filas con la entrada en 5.000 y el stop en 1: una con `avgClosePrice` vacía, otra a "0" y otra vacía con un USD de 150 (posición abierta) | Fuera de las tres reglas; sin llenar 3; sí, 0 | D1b, D5c |
| P12 | El libro entero por 10, con `precio_por_punto` 1; y con 10 | No, 3: entrada 20 y salida 20, y el stop no falla (200 puntos). Con 10, sí | F8, D6 |
| P13 | Una fila que falla las tres reglas y otra que falla solo la entrada | No, 3: entrada 2, salida 1, stop 1 | D5c |
| P14 | Tres filas iguales con la entrada fuera | No, 3: entrada, 3: aquí las repetidas no se quitan | D5c («en cuántas filas») (G11) |
| P15 | Mes 2024-08, velas desde 2024-07-31: una de las 15:00 UTC del 31 de julio llega a 30.000. Una entrada en 25.000 | No, 3: entrada, 1: esa vela es de la víspera | D5c |
| P16 | En julio, una vela de las 22:30 UTC del 31 baja a 10.000. Una entrada en 12.000 | No, 3: entrada, 1: esa vela ya es de agosto en Madrid | D5c |
| P17 | Libro sin declarar en `libros.yaml` | ERROR, 1, sin leer ninguna fila | D5c, ADR-0039 §1 |
| P18 | Dataset que no cubre el mes; y otro de EURUSD | ERROR, 1, los dos | (G9) |
| P19 | Libro vacío; y otro con todas sin llenar | ERROR, 1: no hay nada que comprobar. Nunca «sí» | (G8) |
| P20 | En tres filas llenadas: entrada "abc", salida "abc", stop "abc" | No, 3: entrada 1, salida 1, stop 1. Una entrada ilegible no cuenta además en el stop | (G8) |
| P21 | Una salida en 19.000 y otra en 25.000, las dos con `dateEnd` vacío | Se comprueban como de julio: no, salida, 1; sin instante de salida 2 | (G8) |
| P22 | Libro sin la columna del USD, con centinelas en fecha, precio y stop | Sale igual; ni un precio, ni una fecha, ni un número de fila en la salida ni en los errores | D5c, F8 |
| P23 | Una salida a 99.999 con `dateEnd` anterior a su entrada (1970-01-01, 0001-01-01, otro mes o un segundo antes), o en el último día del calendario; con el libro en UTC y en Madrid | Se comprueba como de julio: no, salida, 1; con AVISO | (G8) |

## Huecos (cierre PROVISIONAL, lo contesta el consultor)

| # | Pregunta | Cierre provisional | Alternativa | Qué cambiaría |
|---|---|---|---|---|
| G1 | ¿Cómo se inventa el libro del control b)? El encargo y el borrador no dicen dónde cae la entrada, a quién se suma el spread, si cuentan las filas sin vela ni cuándo se corre. El diseño tampoco | Como el guion de ENS: dos colocaciones (al azar en la vela; en el borde, con el spread en la mitad de las filas) y vale la peor. Tienen que pasar los dos husos que se prueban. Se corre solo si hay un huso que saldría. Una fila sin vela cuenta como fuera, igual que en la medida real | Una sola colocación. O quitar las filas sin vela, como hace ENS | H36, H40, H41. Sin el borde, el control pasa más |
| G2 | `faltan_velas` no está en la tabla de B7: ¿qué se hace? | Fila nueva: primero se miran las velas, que son nuestras. Si están bien, lo decide Aleks | Tratarla como «ninguno llega»: otra exportación | H37 y la tabla del ADR |
| G3 | `un_minuto_movido`: ¿basta el 80 % a un minuto, o el otro huso tiene que quedar además en el 50 % o menos? | Basta el 80 %, como dice la tabla | Pedir las dos cosas | H31. En una noche tranquila, un 79 % puede pasar a 80 % por azar, y entonces decide Aleks y no se pide otra exportación |
| G4 | El diagnóstico prueba un minuto y desfases fijos. ¿Cuáles, y van en el yaml? | Horas enteras de UTC-12 a UTC+14, escritas en el programa: no deciden nada. Cada tasa, con su recuento, para que un 79,96 % no parezca un 80 % | Llevarlos al yaml | El test que busca cifras en el programa |
| G5 | Con el 90 % justo, ¿hay aviso? ¿Y con la misma tasa a un minuto? | No y no: solo por debajo del 90 %, y solo si es más alta | Avisar también en el borde | H32, H33 |
| G6 | «Entre 10.000 y 40.000», ¿con los bordes? ¿Vale una potencia menor que 1? | Con los bordes. Solo 1, 10, 100…, porque la escala del manifiesto es un entero | Sin los bordes | E02, E04 |
| G7 | ¿Qué `precio_por_punto` vale? ¿Qué es argumento (2) y qué es ERROR (1)? | Una potencia de diez mayor que 0, como en el comando de la premisa. La forma de un argumento es 2; lo que está mal en un fichero es 1 | Cualquier decimal mayor que 0 | H10, y lo mismo en `precios` |
| G8 | En `precios`: ¿y si no hay ninguna llenada, si una celda es ilegible o si hay salida sin `dateEnd` legible? | Ninguna llenada: ERROR. Celda ilegible: esa fila falla su regla. Sin `dateEnd`: la salida se comprueba como si fuera del mes, y se cuenta aparte. El comando pararía en las dos últimas. Una salida fechada antes de su entrada, igual que sin `dateEnd` | ERROR en las tres | P19, P20, P21, P23 |
| G9 | ¿Qué dataset vale en cada orden? El encargo solo fija el de `huso` | `huso`: empieza justo en la víspera. `dias-sin-velas` y `precios`: en la víspera o antes, y hasta el último día. Las tres: solo USATECHIDXUSD | Lo mismo en las tres | H04, S08, S10, P18 |
| G10 | Un domingo UTC ausente deja sin sus dos primeras horas al lunes de Madrid. ¿Se marca? | Sí: todo día UTC ausente que toque un día de lunes a viernes del mes, también la víspera. 2024-06-30 es domingo | Solo de lunes a viernes en UTC, como el diseño | S06 |
| G11 | ¿Cuentan las repetidas en `precios`? Y en `huso`, ¿"20000" y "20000.0" son la misma entrada? | En `precios` cuentan todas. En `huso`, la misma si el número es igual | Comparar el texto | P14, H14 |
| G12 | Un mes con cambio de hora, ¿es ERROR o NO CONCLUYENTE? ENS lo daba como NO CONCLUYENTE | ERROR, 1, por el calendario: «se niega». En los cuatro meses no pasa | Causa de NO CONCLUYENTE, 3 | H01, H02 |
| G13 | ¿Un stop a "0" es «sin stop»? | No: solo el vacío. El 0 falla la regla, y el comando también pararía | Tratarlo como vacío | P10 |
| G14 | F8 no ve un stop a cien veces si su distancia buena es de 20 puntos o menos, con un mes de 2.000 | No se añade regla: F8 está firmada. Se dice en el ADR y en el informe como límite | Una frase nueva de Aleks, por ejemplo contra la mediana de las distancias | P09 |
| G15 | Un libro ya declarado que sale NO CONCLUYENTE, ¿coincide? | No: NO COINCIDE, código 3, como en `huso_por_velas.py` | Un código aparte | H46 |
| G16 | `medir` corta los decimales: media unidad por encima del límite cuenta dentro y por debajo, fuera | No se toca: es la función común y son milésimas de punto | Comparar sin cortar, y cambiar lo del EURUSD | H23 |
| G17 | ¿Quién comprueba que el control a) salió? El programa no lo puede saber | Cuando declara, imprime una línea fija: «vale solo si el control a) también salió» | Un argumento con su salida | La salida de los casos con código 0 |
| G18 | Los recuentos de sin llenar y repetidas, ¿con qué huso, si la fila solo sale con uno? | Cuenta si sale con cualquiera de los dos, una sola vez | Los de la primera lectura (UTC), como ENS | Filas de H20, si no se llenaron |
| G19 | Una `avgClosePrice` ilegible ("abc"), ¿es sin llenar? | No: cuenta como llenada en `huso` (en `precios` falla la salida: P20), como en el comando | ERROR | Una fila más en la cuenta de `huso` |
