---
status: ACTIVE
date: 2026-12-22
phase: post-F14 (rama `trabajo/enmienda-premisa-nasdaq`, R4 de la hoja de ruta; antes de que el libro del trader en NAS100 llegue a nadie del proyecto)
---

# 0103 · La premisa en el NAS100 se lee una sola vez, con los cuatro meses; los límites de cuenta se contestan aparte y lo que sigue a cada resultado queda escrito antes

> Decisión de Aleks del 2026-12-22, propuesta por el consultor (encargo de
> `trabajo/enmienda-premisa-nasdaq`). Enmienda ADR-0102, puntos 5 a 7, y, solo para el spread de
> US100.cash, ADR-0005 §1 y ADR-0024 §4. En NAS100, fija lo que ADR-0100 §2 y §4 decían de los meses y
> de los límites. La «Decision» es literal del encargo; sus puntos 5 y 7 salen, como pide él, del
> borrador del diagnóstico del 2026-12-22, la frase del punto 6 sobre el día del commit la pone la
> sesión, y el final del punto 3 sale de la orden de cierre del 2026-12-23. Las demás secciones las
> redacta la sesión, sin añadir ninguna regla. Entra en el mismo commit que la tercera enmienda de
> `docs/plan/PREMISA-NASDAQ.yaml`, su test, el comando con su oráculo y sus tests, el tercer recuadro de
> ADR-0102 y las notas de ADR-0100, ADR-0005 y ADR-0024.

## Decision

1. **Cuatro meses y una sola lectura.** Julio, abril, agosto y enero de 2024 se piden siempre, en ese orden, y se leen juntos una vez, con el percentil de siempre. Ninguna cifra decide que entre un mes. Si falta uno, porque cae o porque el trader ya lo había operado, se lee con tres. Si faltan dos, ya no puede salir «gana».
2. **El freno.** Con los dos primeros meses comprobados que aporten operaciones, y sus vídeos ya revisados, el comando dice una sola palabra. «Para», si hay muestra suficiente (el N mínimo, y no en muy pocos días) y las dos formas del spread dan «no gana»: no se piden más meses y la medida termina como «no gana». «Sigue», en cualquier otro caso, y no quiere decir nada bueno ni malo. No enseña ninguna cifra, salvo N, ni puede dar «gana». Tampoco dice qué da cada forma: es una excepción a cómo ADR-0102, punto 5, aplica al NAS100 el punto 1 de ADR-0101, que no cambia. Esa palabra no es una cifra de R para `lectura.caso_no_previsto`.
3. **Los límites de cuenta se contestan aparte.** Que la estrategia gane y que quepa en la cuenta son dos preguntas. Los límites de `criterio_fidelidad.yaml` (3 % en un día y 6 % en total) no cambian, pero dejan de convertir un «gana» en «no concluyente»: junto a la lectura se dice si cabe con el 0,5 % y con el 0,25 % de riesgo. Si no cabe con ninguno, no se migra, y Aleks decide con un ADR, sin releer estos meses. Si solo cabe con el 0,25 %, el riesgo no baja por esta cifra: hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4), y va antes que el que planea el paso del punto 4. La puerta para operar en vivo es otra y no cambia.
4. **Qué se hace con cada resultado.** Precisa ADR-0102, punto 6.
   - *gana*: con los costes de US100.cash leídos y si cabe en la cuenta, un ADR planea el paso al Nasdaq. No se opera ni se sube el riesgo por esta lectura. Sin costes leídos es «gana, PROVISIONAL», y no se migra.
   - *no gana*, también si lo dice el freno: esta operativa se descarta en el NAS100. Queda como mucho un intento más, con otra temporalidad u otro mercado que el trader ya opere o haya practicado, o parar. Lo eligen Aleks y el trader con un ADR, y nadie mira dentro de los libros del NAS100 para elegirlo. Si es el EURUSD, ese ADR lo reabre (ADR-0102, punto 3).
   - *no concluyente*: la misma operativa con meses nuevos, que es ese mismo intento, o parar. Antes se arregla la causa, si la hay. Los meses ya leídos no se releen.
   - *insuficiente*: si faltaron dos meses o más, se para o se gasta el intento. Si no, un ADR nombra hasta dos meses más, antes de recibirlos y una sola vez; se juntan con los comprobados y hay una sola lectura. Levanta para eso el máximo de cuatro meses de ADR-0100 §2. No gasta el intento.
   - *El intento es uno en total*, venga de donde venga, con su medida y sus meses escritos antes, sin juntar sus operaciones con las de esta. Si no gana, se para. Una medida que se abandona después de que el trader haya operado algún día cuenta como hecha. Dos medidas dan a una estrategia sin ventaja cerca del doble de ocasiones de salir «gana» por suerte, y se dice junto a la lectura del intento.
   - *La fecha.* Si el 2027-01-31 no hay lectura, hay una prórroga única hasta el 2027-02-28 si ese día hay un mes entregado que no ha caído y el siguiente está entregado. Si no, Aleks decide entre parar y el intento. El 2027-02-28 se lee con lo que haya, y un mes sin entregar ese día cuenta como caído. En las dos fechas, si los meses están entregados y solo queda trabajo del proyecto, se termina y se lee.
5. **Los ticks de US100.cash.** Los del servidor de FTMO se usan en esta medida solo para sacar su spread; la comisión es la que enseñe la plataforma. Es la enmienda de ADR-0005 §1 y ADR-0024 §4 que pide `docs/plan/F17-HISTORIAL.yaml` en `no_autoriza`, y solo para eso. Los precios, las velas y los días de mercado siguen saliendo de Dukascopy, y los ticks de EURUSD de F17 siguen sin poder usarse en una medida.
6. **Lo visto antes de decidir, declarado.** De NAS100, lo de ADR-0102, punto 9, y su primer recuadro: ningún resultado y ninguna operación. El día del commit no le consta a la sesión que haya llegado nada más; no lo ha buscado, porque el encargo lo prohíbe. Las simulaciones con operaciones inventadas (D6). Y sin disimularlo: que los límites dejen de anular el «gana» se decidió después de ver, en esas simulaciones, que con ellos una ventaja real salía «gana» muchas menos veces; ningún dato del trader entró en esa decisión, y ningún libro estaba abierto. También se declara lo que la regla no arregla: el trader conoce sus resultados; el repositorio es público; enero de 2024 ya lo operó en EURUSD; si borra perdedoras sueltas en ratos sin grabar no se ve; y el freno para de más si la ventaja estuviera solo en agosto y enero.
7. **La ficha del mes.** Mientras se comprueba el vídeo se pueden rellenar también cinco campos que solo sirven para después: `reglas_dichas`, `descartes`, `porque`, `tipo` y `esquema`. La ficha apunta dónde está cada cosa en el vídeo, sin decir cómo acaba nada. Se cierra con su sha256 antes de abrir el libro y no entra en el repo. Nadie la abre para otra cosa, ni cuenta nada con ella, hasta la lectura, o hasta que el freno pare, y sin un ADR. Es una excepción a «para la premisa y nada más» (ADR-0102, punto 5) solo para apuntar, no para usar.
8. **Lo que no cambia.** El cuerpo de ADR-0102 y sus dos recuadros; ADR-0092, ADR-0098, ADR-0099 y ADR-0101; ninguna cifra pre-registrada fuera de `docs/plan/PREMISA-NASDAQ.yaml`; la lista de meses y su orden; el riesgo del 0,5 %; ningún parámetro ni regla de la spec.

## Problema que resuelve

ADR-0102 leía a los dos meses, y agosto y enero solo entraban por N o para reponer un mes caído, «nunca
por el resultado». Con unas 100 operaciones, una estrategia con una ventaja real saldría «no
concluyente» o frenada por un límite de cuenta muchas veces, y el punto 6 solo decía «Aleks decide con
un ADR»: se habría decidido con la cifra delante. Tampoco decía cuántos intentos más caben tras un «no
gana», qué hacer con cada causa de «no concluyente», ni entre qué se elige si llega el 2027-01-31 sin
lectura.

Además, un límite de cuenta que fallaba convertía un «gana» en «no concluyente», y así dos preguntas
distintas, si la estrategia gana y si cabe en la cuenta, daban una sola respuesta. Y `costes_reales`
manda restar el spread de US100.cash, mientras `docs/plan/F17-HISTORIAL.yaml` dice, en `no_autoriza`,
que usar esos ticks en una medida pide un ADR.

### Lo que hace cada regla, con operaciones inventadas

Simulado el 2026-12-22 con la función de remuestreo de las reglas, 10.000 repeticiones por caso, 50
operaciones al mes, ganadoras de 3,75 R y perdedoras de 1 R, y **sin los límites de cuenta en ninguna de
las tres reglas**. «Gana» de cada 100. En cada celda, el primer número es sin operaciones en break even
y el segundo, con un 30 %. La ventaja va antes de restar 0,05 R de spread en una de las dos formas,
salvo en «sin ventaja», que es cero después de restarlo.

| Ventaja, y cómo se reparte entre los meses | La de ADR-0102, a los dos meses | Cuatro meses, sin freno | **Cuatro meses, con freno** | El freno para |
|---|---|---|---|---|
| Sin ventaja, meses iguales | 4,3 / 4,4 | 4,3 / 4,4 | **4,2 / 4,4** | 44,5 / 38,4 |
| 0,3 R, meses iguales | 31,8 / 39,9 | 51,1 / 63,7 | **50,5 / 63,4** | 9,4 / 4,8 |
| 0,5 R, meses iguales | 66,5 / 78,1 | 90,9 / 96,6 | **90,6 / 96,5** | 1,2 / 0,3 |
| Pierde 0,2 R, meses iguales | 0,1 / 0,0 | 0,0 / 0,0 | **0,0 / 0,0** | 89,1 / 91,1 |
| Sin ventaja; julio y abril, 0,6 R mejores que los otros dos | 40,2 / 50,5 | 3,8 / 3,5 | **3,8 / 3,5** | 6,1 / 2,7 |
| 0,3 R; julio y abril, 0,6 R mejores | 80,5 / 90,0 | 50,2 / 62,4 | **50,2 / 62,4** | 0,4 / 0,1 |
| 0,5 R; julio y abril, 0,6 R mejores | 95,7 / 98,7 | 91,1 / 96,3 | **91,1 / 96,3** | 0,0 / 0,0 |
| Sin ventaja; julio y abril, 0,6 R peores | 0,0 / 0,0 | 4,0 / 3,3 | **1,9 / 1,2** | 93,7 / 95,8 |
| 0,3 R; julio y abril, 0,6 R peores | 2,5 / 2,1 | 50,4 / 61,4 | **34,4 / 41,5** | 54,9 / 50,1 |
| 0,5 R; julio y abril, 0,6 R peores | 16,8 / 20,5 | 90,7 / 96,3 | **77,0 / 86,5** | 20,0 / 12,4 |

Las cifras que el consultor había sacado con otro programa se apartan de estas en menos de un punto, y
por eso no van al lado. La tabla no simula los meses que caen, ni la suma en dólares, ni los días sin
grabar. Dice tres cosas: con meses iguales, los cuatro meses ven más ventajas de verdad sin dar más
«gana» falso; si julio y abril son los buenos, dejan de engañar; y si la ventaja está solo en agosto y
enero, el freno para de más, que es lo que declara el punto 6 de la «Decision».

## Alternativas consideradas

1. Una lectura a los dos meses, la que tenía ADR-0102, con «no concluyente» en manos de Aleks.
2. Dos lecturas como mucho, a los dos meses y al final, las dos con el percentil 3.
3. Dos listones: dos lecturas como mucho, la primera con el percentil 1 y la segunda con el 5.
4. Una sola lectura con tres meses.
5. Dejar el veto de los límites: que un fallo siga convirtiendo un «gana» en «no concluyente».
6. Los cuatro meses sin freno.
7. No fijar ahora qué se hace con cada resultado.
8. Lo elegido: los cuatro meses, una lectura, un freno que solo dice «para» o «sigue», los límites
   aparte y los resultados decididos antes.

## Por que elegimos esta opcion

Los cuatro meses se piden siempre, así que ningún resultado decide que entre un mes, y se lee una sola
vez, así que no hace falta corregir el percentil por mirar varias. Si julio y abril fueran los meses
buenos, es la regla que menos se deja engañar de las que se simularon. El freno evita gastar al trader
en dos meses más cuando los dos primeros ya dicen que no, y no puede fabricar un «gana»: solo quita.

Que la estrategia gane y que quepa en la cuenta se contestan por separado porque la segunda depende del
riesgo por operación y la primera no. Decidir ahora qué sigue a cada resultado es lo que hace que sea un
pre-registro (ADR-0098, sobre su alternativa 3).

## Por que descartamos las demas

- **La 1** deja sin salida un resultado muy probable, con la cifra ya vista, y ve bastantes menos
  ventajas reales: con 0,3 R y meses iguales, un 32-40 % de «gana» contra un 51-63 % (la tabla de arriba).
- **La 2** usa menos meses, pero la primera lectura, que es un resultado, decide si entran agosto y
  enero, y supone que julio y abril son meses normales, algo que nadie puede comprobar. Si son los
  buenos, sale mucho más «gana» falso: un 31 % contra un 4 % con siempre cuatro meses, sin los límites
  de cuenta, que es como queda la regla elegida; con ellos puestos, un 26 % contra un 0,7 % (T3.md del
  diagnóstico, con datos inventados; de ahí salen también las cifras de la 3 y la 4).
- **La 3** es la 2 con un seguro: en ese mismo caso, y con los límites puestos, baja al 15 %, que sigue
  lejos del 0,7 %.
- **La 4** se deja engañar menos que la 2 y la 3 si julio y abril son los buenos, pero más que los
  cuatro meses: un 13 % contra un 4 % sin los límites, y un 4,8 % contra un 0,7 % con ellos. Y si el
  malo es enero, el mes que no miraría, da un 7,8 % contra un 1,3 % con los límites puestos. Además ve
  menos ventajas reales: con 0,3 R y meses iguales, y sin los límites, un 42-52 % de «gana» contra un
  51-63 % (`ensayo/t3/salida/tabla.md` del diagnóstico). Con los límites puestos no era así.
- **La 5** hace que cada mes añadido sea otra ocasión de tocar un límite y de perder un «gana» de
  verdad, y mezcla las dos preguntas. Que se descartó después de ver las simulaciones está declarado en
  el punto 6 de la «Decision».
- **La 6** ahorra una mirada, pero hace trabajar al trader dos meses más aunque los dos primeros ya
  den «no gana» con muestra suficiente. El precio del freno es que se equivoca si la ventaja estuviera
  solo en agosto y enero (la tabla de arriba y el punto 6 de la «Decision»).
- **La 7** permite elegir mirando la cifra.

De lo que ADR-0100 descartó: su alternativa 3, repetir meses ya operados, no se reabre, pero enero de
2024 se le parece y por eso se declara en el punto 6 de la «Decision».

## Impacto

- `docs/plan/PREMISA-NASDAQ.yaml`, tercera enmienda, con su sha256 en
  `tests/unit/test_premisa_nasdaq.py` y en `scripts/medir_premisa_nasdaq.py`.
- `scripts/medir_premisa_nasdaq.py`, `tests/unit/oraculo_premisa_nasdaq.py`,
  `tests/unit/test_medir_premisa_nasdaq.py` y `tests/unit/test_medir_premisa_nasdaq_matriz.py`, con la
  entrada del comando en `scripts/README.md`, en el mismo commit: el comando se niega a correr con un
  yaml que no es el suyo. Tiene dos modos, el freno y la lectura.
- El tercer recuadro de ADR-0102, que cuenta además las otras reglas que cambia la enmienda; los
  recuadros de ADR-0100 §2 y §4; las notas de ADR-0005 §1 y ADR-0024 §4; y las filas del índice.
- La declaración que escribe la rama de entrada cambia de forma.
- `docs/plan/PREMISA-NASDAQ-FRASES.md`, con las frases F1 a F16, que son de Aleks por la vía de
  `lectura.caso_no_previsto`; si una y el yaml chocan, manda el yaml.
  > **NOTA del 2026-12-25 (ADR-0105, `trabajo/enmienda-respuestas-nasdaq`; no reescribe el cuerpo).** Las
  > frases ya no son solo F1 a F16: cambian F3, F5, F10, F11, F13 y F14, sale la nota que dejaba pendiente la
  > parte de F5 del salto de una hora, y entran F17 y F18. Sigue mandando el yaml, que tiene una cuarta
  > enmienda.
- Siete huecos del yaml, que salieron al escribir la matriz de casos antes que el comando, se
  cerraron con la frase más corta; el consultor los aceptó el 2026-12-23
  (`docs/validation/ENMIENDA-PREMISA-NASDAQ.md`, al principio y en «Respuesta del consultor a la
  entrega»).
- Lo visto, además de lo que nombra el punto 6: el diagnóstico del 2026-12-22 bajó velas públicas de
  NAS100 de marzo y julio de 2023, sin ninguna operación del trader, para la tolerancia del huso y la
  escala de los precios. Lo añade la sesión.
- Aparte, en sus ramas: el huso del libro, con su ADR; el programa que compara el vídeo con el libro; y
  la lectura de los costes de US100.cash.
- La hoja de ruta, la Next Action y la deuda cambian en el cierre de la rama, con la orden de Aleks.

## Fecha / fase

2026-12-22, rama trabajo/enmienda-premisa-nasdaq, R4

## Estado

ACTIVE (decisión de Aleks del 2026-12-22, propuesta por el consultor; enmienda ADR-0102, puntos 5 a 7,
con recuadro, y dentro del 5 exceptúa cómo aplica al NAS100 el punto 1 de ADR-0101, que no cambia, solo
para la palabra del freno; enmienda ADR-0005 §1 y ADR-0024 §4 solo para el spread de US100.cash, con
notas; fija en NAS100 los meses y los límites de ADR-0100 §2 y §4, con recuadros; declara lo visto antes
de decidir; no cambia ninguna cifra ya pre-registrada fuera de `docs/plan/PREMISA-NASDAQ.yaml`, ningún
parámetro ni ninguna regla de la spec)
