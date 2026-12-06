---
status: ACTIVE
date: 2026-12-06
phase: post-F14 (rama `trabajo/preparacion-julio-2024`, R4.10 de la hoja de ruta; antes de que llegue julio de 2024 y antes de calcular ninguna cifra de ADR-0100 §3)
---

# 0101 · El spread que no se ve en los precios se mide de las dos formas

> Decisión de Aleks del 2026-12-06, propuesta por el consultor (encargo de
> `trabajo/preparacion-julio-2024`, D2). La «Decision» es literal del encargo, salvo el final del
> punto 3, que corrigió Aleks en su respuesta a la PARADA de la fase 0 del mismo día (la captura de
> la configuración la vio el consultor; la grabación pausada, declarada tarde; y lo que las sesiones
> leyeron del libro, la voz de v23 y los fotogramas; PREPARACION-JULIO-2024.md). Las demás secciones
> las redacta la sesión con lo que el encargo da, sin añadir ninguna regla. Entra en el mismo commit que
> el recuadro del 2026-12-06 de ADR-0100 §2, que la cita, y que el recuadro de enmienda junto al
> pasaje de P de ADR-0100 §3. Enmienda ADR-0100 §3 en un solo caso: cuando no se puede saber si los
> precios del libro llevan el spread.

## Decision

1. El spread en los precios. ADR-0100 §3 prevé dos casos: que la plataforma aplique el spread en los precios, o que no y se reste. En este backtest hay un tercero: no se puede saber. En ese caso, que es el de enero y el de julio de 2024 salvo otro ADR, cada medida de §3 se calcula de las dos formas: con P tal cual, y con P menos `spread_pips` en cada operación. La lectura de §4 de una medida es la que dan las dos formas cuando dan la misma; cuando dan lecturas distintas, la lectura de esa medida es «no concluyente», y la salida dice que es por el spread sin determinar y enseña las dos. No se añade ninguna lectura a las de §4 ni cambia su tabla.
2. Julio de 2024. El "Cuándo vale" de ADR-0100 §2 se le aplica tal cual: si falta algo, el backtest se lee «no válida», se dice qué faltó y no se lee ninguna cifra. La excepción del recuadro del 2026-12-06 es solo de enero.
3. Lo visto antes de decidir, declarado (por analogía con ADR-0070, punto 4, como ADR-0100 §7; ADR-0021 §2). De enero de 2024, y todo ya declarado en HOLDOUT-EXPOSICIONES.md en las filas del 2026-11-28 al 2026-12-01 de las ramas trabajo/entrada-enero-2024, trabajo/video-enero-2024, trabajo/voz-enero-2024 y trabajo/respuestas-trader-2026-12-01: lo que Aleks leyó del libro, lo que vio al pasar por el vídeo y lo que contó del trader; que el vídeo de enero enseña resultados de operaciones; un agregado del mes en un fotograma, declarado el 2026-11-30 con sus cifras; las capturas de Analytics que llegaron con el libro, que no se abrieron; las diferencias de precio de cuatro avisos, lo que dice la voz del spread y la lectura que VOZ-ENERO-2024.md hizo de ello, que no lo separan de un deslizamiento; lo que el trader contestó el 2026-12-01 sobre la marca de seis filas, que da a conocer algo de ellas, y sobre una grabación pausada (esto último, declarado tarde en la fila del 2026-12-06 de trabajo/preparacion-julio-2024); la captura de la configuración, que vio el consultor (la sesión la copió sin abrirla), que trae el deslizamiento apagado y que no dice el riesgo ni si es la de enero; y lo que las sesiones leyeron del libro (dateStart, side, entryPrice e initialSL de todas las filas, de los que sale D, en ficheros de trabajo fuera del repo), la voz de v23, que cuenta sin cifras cómo acabó cada operación, y los fotogramas abiertos, con el importe del stop. De julio de 2024, nada: no ha llegado. Nadie ha calculado ninguna cifra de §3.
4. Lo que el consultor fija con esto ya visto y queda cubierto por esta misma declaración: docs/plan/MEDIDA-COSTES-2024.yaml, que escribe esta rama y fija por su sha256 (los días de mercado de cada mes, qué se hace con una distancia igual a 0, la forma del control, la salida cuando N no llega y qué se imprime).
5. Lo que no cambia: el cuerpo de ADR-0100, sus cifras, su tabla de §4 y docs/plan/PREMISA-COSTES.yaml, fijado por su sha256.

## Problema que resuelve

ADR-0100 §3 deja un caso sin regla: que no se pueda saber si los precios de entrada y de salida que
registra la plataforma llevan ya el spread. Es el caso de enero de 2024 (VOZ-ENERO-2024.md §4: el
spread «no se ve en los precios de llenado», y las diferencias de los avisos no lo separan de un
deslizamiento) y, salvo otro ADR, el de julio de 2024; la ayuda oficial de FX Replay, leída por el
consultor el 2026-12-06, dice que la plataforma aplica el spread y la comisión a cada operación, pero
no si el spread va dentro de los precios que registra. Sin una regla escrita antes, la rama de entrada
de julio tendría que decidirlo con el libro delante.

## Alternativas consideradas

1. Restar siempre el spread.
2. No restarlo nunca.
3. Decidirlo con una prueba del trader en la plataforma.
4. Decidirlo por las diferencias de precio de los avisos de enero de 2024.
5. Publicar además julio de 2024 solo, como dato sin lectura.
6. Lo elegido: calcular cada medida de las dos formas y leerla por las dos (punto 1).

## Por que elegimos esta opcion

No deja nada a criterio de quien mide, y queda escrita antes de que llegue julio de 2024.

## Por que descartamos las demas

- **La 1** puede contar el spread dos veces, y con stops tan cortos pesa mucho.
- **La 2**, lo contrario: puede no contarlo nunca.
- **La 3**: una operación de prueba no enseña cómo dispara una orden stop ni las ventas, y su
  criterio no está escrito. Puede entrar por otro ADR, que tendría que declarar que ya se conocen las
  dos formas.
- **La 4**: son cuatro avisos y no dan una regla, y la configuración con el deslizamiento apagado no
  consta que fuera la de enero (VOZ-ENERO-2024.md; RESPUESTAS-TRADER-2026-12-01.md).
- **La 5** es un dato sin decir qué se hace con él, el motivo por el que ADR-0100 descartó su
  alternativa 4, y con el conjunto daría enero solo por aritmética.

## Impacto

- `scripts/medir_premisa_costes.py`, el comando que calcula las dos medidas de ADR-0100 §3 y su
  lectura, con las dos formas del spread y la lectura de cada medida por el punto 1, y
  `docs/plan/MEDIDA-COSTES-2024.yaml` (punto 4), en la misma rama.
- La rama de entrada de julio de 2024: aplica el punto 2 a julio y mide con ese comando.
- En el commit de este ADR, el recuadro del 2026-12-06 al final de ADR-0100 §2, el recuadro de
  enmienda junto al pasaje de P de ADR-0100 §3 y la nota en la fila de ADR-0100 del índice.

## Fecha / fase

2026-12-06, rama trabajo/preparacion-julio-2024, R4.10

## Estado

ACTIVE (decisión de Aleks del 2026-12-06, propuesta por el consultor; enmienda ADR-0100 §3 en el caso
en que no se puede saber si los precios llevan el spread; declara lo visto antes de decidir; no cambia
ninguna cifra de ADR-0100 ni `docs/plan/PREMISA-COSTES.yaml`)
