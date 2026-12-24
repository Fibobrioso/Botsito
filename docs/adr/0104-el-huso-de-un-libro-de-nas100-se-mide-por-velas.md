---
status: ACTIVE
date: 2026-12-23
phase: post-F14 (rama `trabajo/huso-libro-nas100`, R4 de la hoja de ruta; antes de que el libro del trader en NAS100 llegue a nadie del proyecto)
---

# 0104 · El huso de un libro de NAS100 se mide por velas con 2 puntos del índice, y decide el 80 %

> Decisión de Aleks del 2026-12-23, propuesta por el consultor (encargo de `trabajo/huso-libro-nas100`,
> D1). Aplica ADR-0039 §5 a los libros del backtest en NAS100 (ADR-0102, punto 5), con otra cifra en el
> umbral que decide. El §5 sigue igual para el EURUSD. Parte del borrador del diagnóstico del 2026-12-22;
> la forma de inventar el libro del control b) y la última fila de la tabla del punto 7 las cerró la
> sesión, y el consultor las aceptó el 2026-12-23.

## Decision

1. **El procedimiento es el de ADR-0039 §5, con el umbral que decide en el 80 %.** Un huso se declara si
   mete en su vela M1 el 80 % o más de las entradas y el otro mete el 50 % o menos. Lo demás es NO
   CONCLUYENTE, y el libro no se declara ni se lee. El 90 % de ADR-0039 §5 sigue para el EURUSD. Aquí
   baja al 80 % porque el 90 % tumbaría meses buenos por ruido, y otra exportación no lo arregla. Se
   decide sin ningún libro delante, y no se vuelve a mover.
2. **La tolerancia es de 2 puntos del índice**, y se escribe en puntos, no en unidades mínimas. El
   «2» de `knowledge/corpus/criterio_huso.yaml` va en unidades y es del EURUSD: con 1000 unidades por
   punto, la escala de USATECHIDXUSD medida en 2023, aquí serían 0,002 puntos.
3. **Se comparan los dos husos que se pueden declarar, UTC y Europe/Madrid.** No se prueban más hasta
   que uno salga. Un libro escrito en otro huso da NO CONCLUYENTE casi siempre (abajo, los
   falsos), que es lo que tiene que dar.
4. **Cuentan las filas llenadas, una vez cada pareja de hora y entrada, y cuyo día sale igual con los
   dos husos y es del mes.** Tienen que ser 20 como mínimo. Una orden sin llenar no cuenta, porque el
   precio no pasó por su entrada. Se reconoce porque `avgClosePrice` está vacía o es 0; de esa columna
   solo se mira eso, y no se imprime. El resultado en USD no se lee, y por eso esta regla quita también,
   a propósito, una posición que siga abierta: el recuento puede no ser el de `filas_sin_llenar` de la
   declaración de la medida.
5. **Si dentro del mes cambia la distancia entre los dos husos, la medida se niega**, y se mira en el
   calendario, no en las filas del libro. En los cuatro meses de `meses.lista` no pasa.
6. **Dos controles, y los dos tienen que salir.**
   a) *El lector y la cuenta*: un libro de EURUSD ya declarado, con `scripts/huso_por_velas.py` y su
      criterio de siempre, da su huso. Se aparta de ADR-0039 §5, que pide el control «con el mismo método
      y el mismo umbral»: el método es el mismo, y el umbral y la tolerancia son los del EURUSD.
   b) *El mes*: con las horas del libro nuevo y sin sus precios, se inventan entradas en las velas de ese
      mes, con el libro escrito en cada uno de los dos husos. La regla tiene que acertar en 99 de cada 100
      libros inventados. Un huso en el que a más de una fila de cada diez le falta la vela no se prueba:
      ese no se puede declarar.
      La entrada se inventa de dos maneras, repartida por la vela y en
      su borde con el spread sumado en la mitad de las filas, y vale la que acierta menos; una fila sin
      vela cuenta como fuera, igual que en la medida; y tienen que pasar los dos husos que se prueben.
   El primer libro de NAS100 declarado sirve además de control a los siguientes.
7. **Si sale NO CONCLUYENTE**, se dice la causa y se sigue lo de abajo. En ningún caso se sube la
   tolerancia, se tocan los umbrales, se quitan filas ni se prueba otro huso hasta que salga.

   | Causa | Qué quiere decir | Qué se hace |
   |---|---|---|
   | ninguno llega al 80 % | otro huso, otra escala, otro spread, o la hora de la orden y no la del llenado | primero se miran la escala, el `precio_por_punto`, las velas y cómo lee el lector el fichero (`PREMISA-NASDAQ-FRASES.md`, F9), que son nuestros. Si sigue, `si_el_comando_para` de `docs/plan/PREMISA-NASDAQ.yaml`: otra exportación de la misma sesión, una sola vez, con la zona horaria en UTC. Si vuelve a salir así, el mes es no válida |
   | pocas filas | menos de 20 | otra exportación no lo arregla: lo decide Aleks por escrito (`lectura.caso_no_previsto`), antes de que nadie lea una cifra de R |
   | los dos altos, o falla el control del mes | en esas horas el precio se mueve poco y la prueba no distingue | igual que la anterior |
   | ninguno llega, y el diagnóstico llega al 80 % con un minuto de más o de menos | la plataforma apunta la hora movida | igual que la anterior: otra exportación traería la misma hora |
   | al huso que saldría le falta la vela en más de una fila de cada diez | faltan velas, o el libro trae filas de horas sin mercado | primero se miran las velas, que son nuestras. Si están bien, lo decide Aleks igual que en la segunda |

8. **El diagnóstico se imprime siempre, también cuando se declara**: las tasas con un minuto de error y
   los desfases fijos que llegan al 80 %. No declara nada: si apunta a otro huso, declararlo pide otro
   ADR. Si el huso declarado queda por debajo del 90 %, o si con un minuto de más o de menos su tasa sale
   más alta, se declara igual, pero el informe de la rama de entrada lo dice: puede ser un minuto movido,
   un spread distinto o velas que no casan, y eso hay que saberlo al comprobar el vídeo.
9. **Lo que se imprime**: recuentos y tasas. Ni fechas, ni horas, ni precios, ni resultados.
10. **Las cifras viven en `knowledge/corpus/criterio_huso_nas100.yaml`**, y las lee de ahí
    `scripts/huso_nas100.py`. El spread del control b) no se copia: es el de
    `docs/plan/PREMISA-NASDAQ.yaml`.

## Problema que resuelve

Ningún libro se lee sin su huso medido (ADR-0039 §1), y la medida solo tenía cifras para el EURUSD. Su
guion exige cinco claves exactas en su criterio y solo usa días `dev` de repartos commiteados, que en
NAS100 no hay. Sin este ADR, la rama de entrada tendría que elegir la tolerancia con el libro delante.

**Por qué el 80 %.** El huso bueno no siempre mete todas las entradas en su vela. En los libros del EURUSD
ya medidos metió el 100, el 95 (36 de 38) y el 100 % (el «Impacto» de ADR-0039), el 100 (58 de 58, enero de
2026) y el 98,6 % (71 de 72, julio de 2026; los dos en `knowledge/corpus/libros.yaml`) y, en el de enero de
2024, que lleva costes, el 93,5 % (87 de 93: `docs/validation/ENTRADA-ENERO-2024.md`, D3). Con esa última tasa,
la cuenta de una binomial da los libros que se quedarían sin concluir teniendo el huso bueno:

| Filas | con el 90 % | con el 80 % | al menos uno de cuatro meses, con el 90 % | con el 80 % |
|---|---|---|---|---|
| 20 | 13,7 % | 0,8 % | 44,6 % | 3,1 % |
| 50 | 10,4 % | 0,03 % | 35,6 % | 0,1 % |
| 100 | 6,0 % | 0,00 % | 22,0 % | 0,0 % |

**Lo que se midió antes, con libros inventados.** Velas públicas de Dukascopy de julio y marzo de 2023
(faltan el 25 y el 26 de julio), sin ninguna operación del trader.

- *La tolerancia* (diagnóstico del 2026-12-22, `T5.md`, con el 90 %). Con 1 punto o menos, si el libro
  lleva el spread de 1,5, el huso bueno falla a menudo. Con 1,5 llega siempre, porque la entrada se inventa
  dentro de la vela. Con 2 queda medio punto de colchón, que es una elección y no una medida. Con 2 puntos,
  y a una hora de distancia, el huso equivocado mete de media en el mes del 9 al 23 % de las entradas según
  la franja, y como mucho el 29 % en la peor hora de España. En julio los dos husos están a dos horas, y
  mete del 7 al 18 %. Por días sube: a una hora de distancia, en la peor noche de julio llegó al 61 % (a
  dos horas no se midió por días), y por eso está el control b).
- *Los falsos, con las dos reglas* (simulación de la rama, sin el control b), que para esto es el peor
  caso). Falso es todo libro que se declara en un huso en que no está escrito. La hizo la sesión, y otro agente la repitió
  con su propio guion sin ver el primero: salen 3 y 3 falsos con el 80 %, y 0 y 1 con el 90 %. La tabla es
  la de la sesión; el peor caso del agente fue de 8 de 10.000. Con los 240 casos de 20 filas, 10.000 libros
  por caso y seis maneras de poner la entrada fuera de su vela, el peor fue de 9 de 10.000 con el 80 % y de
  1 con el 90 %; repetida con cinco maneras y sin las filas del 25 y el 26 de julio, de 8 y de 2. Casi todos los falsos salen de noche en tres ratos, y todos de libros escritos en UTC+1,
  UTC+3 o Nueva York; ninguno, de un libro en UTC o en Madrid ni de precios barajados.

  | Julio de 2023 | con el 80 % | con el 90 % |
  |---|---|---|
  | 720 casos de 1.000 libros (720.000) | 3 | 0 |
  | los 3 casos que dieron alguno, con 10.000 (30.000) | 2 | 0 |
  | el peor de esos casos (escrito en UTC+1, de noche en tres ratos, 20 filas) | 2 de 10.000 | 0 de 10.000 |
  | precios barajados que salen en su propio huso, aparte (72.000) | 0 | 0 |

- *Los libros que concluyen con el huso bueno* (julio; el peor de UTC y Madrid; con el 80 % / con el 90 %).
  La tabla es sin el control b), y con él concluyen menos de noche. Lo pasan todos los libros de día; de
  noche con 20 filas sueltas, de 97 a 100 de cada 100; y de noche en tres ratos, de 86 a 99. Lo midieron
  la sesión y el revisor, cada uno con su cuenta y 400 libros por caso:

  | Franja y filas | mete el 100 % | el 95 % | el 93,5 % | el 90 % |
  |---|---|---|---|---|
  | de día, 20 | 100 / 100 | 99,7 / 93,2 | 99,2 / 83,8 | 95,0 / 65,6 |
  | de día, 50 | 100 / 100 | 100 / 95,4 | 100 / 88,9 | 99,0 / 61,0 |
  | de día, 100 | 100 / 100 | 100 / 99,0 | 100 / 94,5 | 99,9 / 57,2 |
  | de noche, 20 | 99,9 / 99,9 | 99,6 / 90,9 | 99,2 / 85,7 | 95,0 / 67,4 |
  | de noche, 50 | 100 / 100 | 100 / 96,1 | 99,8 / 89,5 | 98,9 / 62,0 |
  | de noche, 100 | 100 / 100 | 100 / 97,7 | 100 / 93,3 | 99,6 / 58,0 |
  | de noche en tres ratos, 20 | 97,9 / 97,9 | 97,9 / 90,6 | 98,5 / 84,1 | 94,3 / 65,3 |
  | de noche en tres ratos, 50 | 98,8 / 98,8 | 98,7 / 94,8 | 99,3 / 88,3 | 98,1 / 59,8 |
  | de noche en tres ratos, 100 | 98,8 / 98,8 | 99,5 / 98,0 | 99,2 / 94,1 | 99,2 / 56,8 |

- *Un minuto movido*. Con el 80 %, un libro con la hora un minuto tarde y todas las entradas en su vela
  concluye en el 84 % de los libros de día con 20 filas, y en el 95 % con 100; con el 90 %, en el 42 y en
  el 12 %. De noche concluye casi siempre con el 80 %, y del 82 al 94 % con el 90 %. El huso que sale es el bueno, y el punto 8
  obliga a decirlo. Si además hay entradas fuera de su vela concluyen menos, y cuántas depende de lo
  lejos que se pongan, que es una elección; los falsos apenas cambian (de 3 a 5 de 720.000).
- *Marzo, con el cambio de hora por dentro* (solo informa). De 720.000 libros, con el 80 % salen 32.870
  falsos y con el 90 %, 11.956. Los peores casos son de libros escritos en UTC+1 fijo, que se
  declaran «Madrid»: con el 80 %, 85 de cada 100 (de noche, 100 filas); con el 90 %, 53 de cada 100 (de
  noche en tres ratos, 20 filas). Por eso está el punto 5.

## Alternativas consideradas

1. Dejar el 90 % de ADR-0039 §5.
2. Usar el `margen_puntos: 2` de `criterio_huso.yaml` tal cual.
3. Una tolerancia de 1,5 puntos, justo el spread; o una de 5 o más.
4. Un mínimo de filas distinto según la franja.
5. Comparar cada libro con todos los husos a una y dos horas, y con Nueva York.
6. Dar el huso por sabido: UTC, como los libros del EURUSD, o el que diga la plataforma.

## Por que elegimos esta opcion

El huso equivocado se queda lejos del 80 % y el bueno, con el ruido ya visto en un libro con costes, casi
nunca baja de él. La tolerancia es la menor que admite el spread y deja medio punto de más: la cifra sale
del spread, y las velas podían tumbarla y no la tumbaron. El control en el propio mes responde a lo que
2023 no puede decir: si en 2024, a las horas de ese libro, la prueba distingue.

## Por que descartamos las demas

- **(1)** Con cuatro meses y una tasa del 93,5 %, perdería al menos uno entre 22 y 45 de cada 100 veces.
- **(2)** Son 0,002 puntos: cualquier libro que lleve el spread en el precio saldría NO CONCLUYENTE.
- **(3)** Con 1,5 no queda nada para una diferencia de redondeo. Con 5, de noche hacen falta 100 filas o más.
- **(4)** La franja de una fila depende del huso que se está midiendo. Un solo mínimo evita esa vuelta.
- **(5)** No protege más: con dos husos, y en un mes sin cambio de hora, los falsos son 3 de 720.000.
- **(6)** La ayuda de FX Replay dice que las fechas del libro siguen el filtro de zona horaria con el que
  se exporta (`T5.md`, «Para Aleks»). Es una pista, no una medida.

## Impacto

- `knowledge/corpus/criterio_huso_nas100.yaml` y `scripts/huso_nas100.py`, con sus tests. Lo común con
  `scripts/huso_por_velas.py` pasa a `src/botsito/corpus/huso.py`, sin cambiar lo que ese guion da. No
  cambian `criterio_huso.yaml` ni `docs/plan/PREMISA-NASDAQ.yaml`.
- Una NOTA en ADR-0039 §5: «para los libros de NAS100, las cifras y los controles son los de ADR-0104».
- Un recuadro en ADR-0100 §2, con el orden de la rama de entrada en NAS100.
- La medida va antes de la declaración del libro en `libros.yaml` y antes de comprobar los precios
  (`docs/plan/PREMISA-NASDAQ-FRASES.md`, F8).
- Lo que queda abierto: si FX Replay redondea o mueve los precios de Dukascopy más de medio punto, el
  huso bueno puede no llegar al 80 %. No se puede saber sin un libro.
- **Esta medida no comprueba el spread ni el minuto.** El huso que sale es el bueno, pero puede salir con
  los dos mal. De cada 100 libros inventados de julio de 2023, con todo lo demás en su sitio y sin el control b), concluyen:

  | Qué está mal | con el 80 % | con el 90 % |
  |---|---|---|
  | spread doble (3 puntos en la mitad de las filas), de 15 a 21 h, la sesión de EE. UU. | 98 a 100 | 80 a 83 |
  | lo mismo, de 8 a 14 h | 69 a 71 | 1 a 26 |
  | lo mismo, de noche | 2 a 27 | 0 a 4 |
  | un minuto movido, de día | 81 a 95 | 8 a 42 |
  | un minuto movido, de noche | 95 a 100 | 82 a 94 |

  El aviso del punto 8 no los caza todos: con el spread doble en horas de EE. UU. la tasa suele pasar del
  90 %, y sale sin aviso. Por eso el spread se mira en la configuración y en el vídeo, haya aviso o no.
- **Lo que tampoco ve F8**, que comprueba los precios después: un stop puesto a cien veces que siga
  dentro de lo que recorrió el mes. Con un mes de 2.000 puntos, uno de 20 puntos o menos. Aquí no se añade
  regla, porque la frase de F8 está firmada.
- Las dos simulaciones suponen el precio repartido por igual dentro de la vela y las filas independientes.
  Julio está a dos horas de UTC y enero a una: en las tres semanas de marzo que están a una hora, ningún
  libro escrito en UTC o en Madrid salió mal.
- La cabecera de `knowledge/corpus/libros.yaml` sigue diciendo que decide el 90 %, sin distinguir: queda
  anotado en `docs/state/DEUDA.md`.

## Fecha / fase

2026-12-23, rama `trabajo/huso-libro-nas100`.

## Estado

ACTIVE (decisión de Aleks del 2026-12-23, propuesta por el consultor; aplica ADR-0039 §5 a los libros de
NAS100 con el 80 % en el umbral que decide; no cambia el procedimiento del EURUSD, ninguna cifra
pre-registrada ni ningún parámetro)
