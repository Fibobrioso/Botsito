# Sesión 9 (sesion-09) con el trader: las preguntas y el bloque de días

Rama `trabajo/preparacion-sesion-9`, 2026-12-03, con la respuesta del consultor a la PARADA final
(`docs/validation/PREPARACION-SESION-9.md`, «Respuesta del consultor a la PARADA final»). El método es
el de ADR-0093 y el de R4.6 de `docs/plan/HOJA-DE-RUTA.md`; los días, las filas y las candidatas, de
la fase 0 del mismo informe (0.2 a 0.5) y de su F2 (la lista para clasificar).

> **Recuadro (2026-12-03, `trabajo/preparacion-sesion-9`). Se prepara; no se graba hasta R4.7.**
> La sesión 9 no se graba hasta que el ADR de Aleks resuelva la salida C de ADR-0098 (R4.7 de la
> hoja de ruta): este documento la deja lista, sin fecha de grabación.

> **Recuadro (2026-12-03): las tres técnicas van sobre láminas del bloque de días, no sobre esquemas.**
> Lo decidió el consultor en su respuesta a la PARADA final (punto 2): S-1 sobre las láminas de dos
> sesiones del bloque, S-2 sobre la de otra y S-3 sobre el panel de 4 horas de otra. ADR-0093 pide
> esquemas inventados (§1) y el bloque técnico «en abstracto» antes de los días (§2), y también que
> el trader opere cada sesión ANTES de ver sus láminas (§2, pasos 2 y 3). Para cumplir lo segundo,
> **cada técnica se hace en el bloque de días, justo después de que el trader opere su sesión y vea
> sus láminas** (§1, «el orden de la sesión»). Lo dice el informe de la rama, en la PARADA final.

**La hoja es el PDF del consultor**, hecho con este documento, como en las sesiones 4 a 7. Al PDF van,
de cada pregunta: el título, «Lo que nos has dicho», «Lo que todavía no sabemos», la pregunta con sus
opciones, «Para precisar» y «Para confirmar al final». **No van al PDF**: las líneas «Para Aleks», el
§1 (el bloque de días), el §2b (las preguntas sobre láminas del bloque, que hace Aleks en el bloque)
y el §3. En «Lo que nos has dicho» van los ids de las citas y, donde no hay id, el nombre del fichero
de la nota o del vídeo con su instante: los ids y esos nombres llevan la fecha de la sesión o del
mensaje, no la de ningún día de mercado.

**Los códigos S-1 a S-3 son de la sesión 9 (sesion-09)**, no los de la 7a ni la 7b. Cada pregunta se
abre diciendo en voz «pregunta» y su código («pregunta ese uno» … «pregunta ese tres») y se cierra con
«fin de pregunta». Sus textos están en `scripts/transcribir_sesion.py` (`CODIGOS_DE_SESION_TEXTO["09"]`).

**Cómo se leen:** cerradas, con «otra, ¿cuál?» en todas; el 0 de la caja es el punto de la orden y el 1
el extremo del lado del stop; nada en dinero; las horas, en el reloj de Madrid; ninguna pregunta lleva
días ni fechas (los días van solo en «Para Aleks»). **Ninguna repregunta lo decidido**: ni cuántas
zonas de control (A-20, RESUELTA; LAMINAS-7B.md, respuesta del consultor, punto 4) ni S-23 frente a
A-46 (decidido, sin REOPEN; ACTIVAR-SESION-08.md:691-693).

## 0. Qué se abrió (exposición)

- Evidencia y feedback de `knowledge/evidence/` y `knowledge/feedback/` citados abajo; los anexos
  commiteados de RECORRIDA-CONSTRUCCION-3 y de PREPARACION-SESION-9 (la lista para clasificar, sin R);
  y, en las versiones que escuchó Aleks, la frase de [07:28] del vídeo del trader del 2026-12-02
  (ACTIVAR-RESPUESTAS-2026-12-02.md:443) y las de las notas de voz del 2026-12-01 de las 7:12, [01:36], y
  de las 7:16, [01:09] (RESPUESTAS-TRADER-2026-12-01.md:501 y :506). Ninguna transcripción cruda, ningún fotograma, ningún libro,
  ningún caso. Declarado en `docs/validation/HOLDOUT-EXPOSICIONES.md`, filas del 2026-12-02 y del
  2026-12-03 de esta rama.
- Las láminas de las seis sesiones del bloque las generó esta rama (F5), fuera del repositorio, en
  `C:\Users\USER\Desktop\laminas-sesion-9`; la clave (`clave.txt`) la guarda Aleks y no se describen
  aquí.

## 1. El bloque de días (Para Aleks: no va al PDF)

**La regla de R4.6** (`docs/plan/HOJA-DE-RUTA.md:436`): la sesión del bloque solo cuenta como vuelta
si **Aleks está presente de principio a fin** y hace la pregunta de cada corrección; si no puede
estar, se cambia el día. **Las láminas las enseña Aleks desde su pantalla; nunca se le pasa al trader
la carpeta ni el ZIP** (SESION-08-EXTRACCION.md §13). Las de una sesión se enseñan **en su orden, y
el trader corrige cada una antes de ver la siguiente** (recuadro del 2026-11-12 de ADR-0093 §2).

Las seis pasan la compuerta de ADR-0093 §3 y abren con 60 o más velas de 4 horas cargadas, medido el
2026-12-02 (`docs/validation/PREPARACION-SESION-9.md`, 0.5; `anexos/PREPARACION-SESION-9/compuerta-9.txt`).
Las filas, de la lista para clasificar de esta rama sobre el diagnóstico de cuenta diaria
(`anexos/PREPARACION-SESION-9/lista-para-clasificar-9.txt`).

| Orden | Sesión | Qué hace el trader | Sirve a | Filas de la lista (trader / bot) | Nueva |
|---|---|---|---|---|---|
| 1 | 2026-07-07, 07-11 | opera | S-1 | 6 (4 / 2) | sí |
| 2 | 2026-07-13, 07-11 | opera | S-1 | 2 (1 / 1), las dos frenadas por la cuenta por mes | sí |
| 3 | 2026-07-08, 11-15 | opera | S-2 | 1 (1 / 0) | sí |
| 4 | 2026-07-06, 07-11 | opera | S-3 (su panel de 4 horas) y, si Aleks la ve validada, A-48 (§2b) | 7 (4 / 3) | sí |
| 5 | 2026-04-27, 11-15 | **no opera: solo la lámina** | «qué ves como zona de control» (§2b) | 3 (2 / 1) | no (la operó en la 7b) |
| reserva | 2026-01-22, 11-15 | opera, si falta una | — | 6 (3 / 3) | sí |

**El orden de la sesión**, con las técnicas dentro (recuadro de arriba):
1. **2026-07-07, de 07 a 11**: pasos de abajo; tras sus láminas, **S-1** sobre la lámina del trader de
   las 07:02 (Aleks la reconoce en la clave por su corte, el cierre de las 07:02).
2. **2026-07-13, de 07 a 11**: pasos de abajo; tras su lámina, **S-1** otra vez, sobre ella (la del
   trader de las 07:17; corte en el cierre de las 07:17).
3. **2026-07-08, de 11 a 15**: pasos de abajo; tras su lámina, **S-2** sobre ella (corte en el cierre de
   las 13:43: la que dice que el bot esperaba con el precio pasado el 0).
4. **2026-07-06, de 07 a 11**: pasos de abajo; tras sus láminas, **S-3** sobre el panel de 4 horas de una
   de ellas en la que la vela que fija el sesgo caiga dentro de la ventana (la clave lo dice: «la H4 que
   fija el sesgo, dentro»).
5. **2026-04-27, de 11 a 15**: no se opera. Aleks enseña sus láminas y hace la pregunta de §2b.
6. **Reserva**, 2026-01-22 de 11 a 15, si una de las cuatro no se puede hacer.

**Por cada sesión que opera** (ADR-0093 §2, con lo aprendido en la 7a y la 7b):
1. Aleks comprueba el día ANTES de grabar, con la línea de SESION-DE-PREGUNTAS.md («Antes», paso 1),
   y se lo dice.
2. El trader abre él mismo el replay, antes de compartir pantalla, en una sesión de replay nueva, sin
   marcas, backtests ni Analytics, y borra cualquier marca anterior.
3. Dice la fecha en voz alta al abrir cada gráfico, y otra vez después de abrir cada replay.
4. Opera la sesión entera, con voz, ANTES de ver ninguna lámina.
5. Después ve las láminas del bot de esa sesión, en su orden, sin fecha, sin nada posterior al corte y
   sin ningún resultado; corrige cada una antes de ver la siguiente.
6. En CADA corrección, Aleks pregunta «¿siempre, solo en este caso, o de qué depende?».
7. Si aparece otro backtest, Analytics o un mes reservado, se reconduce y el tramo es no citable el
   mismo día.

**Del 2026-07-13 (salida (c), respuesta del consultor, punto 1)**: en esa lámina el bot no abre por el
límite de la cuenta simulada del mes, que no es una regla del trader; la pregunta es solo sobre lo de
antes de las 7.

## 2. Las preguntas (tres técnicas)

Ordenadas como manda ADR-0093 §1: primero las que tocan el dinero y las que más filas mueven. S-1 toca
qué liquidez de M15 vale para entrar; S-2, si la orden se pone o espera; S-3, el sesgo de 4 horas.

**S-1. Tu liquidez de M15 pasada antes de las 7 y otra vez después** · en parte · A-43 y A-35
- **Lo que nos has dicho:**
  - de la toma y el horario: «lo que importa es que se pueda apoyar de zonas lineales de liquidez, o
    sea, marcadas fuera del horario, pero la toma, la toma en M1, tiene que estar, la vela que toma esa
    liquidez, esa liquidez tiene que estar en el horario, en la sesión.» (tu nota de voz,
    `fb-2026-11-20-sesion-08-08c80619`); «se llega a mitigar con velas de m1 pero de la sesión del 7 en
    adelante si es una vez la mitigación antes de las 7 que antes del inicio de la sesión o de cada
    sesión no es válido» (v19 1:25:29, `ev-v19-012529-685ae24d`); «la toma de liquidez tiene que ser la
    liquidez está marcada antes de la sesión vale pero tiene la toma tiene que ser con las velas de
    menos después de 7» (v19 1:26:50, `ev-v19-012650-4f9f20ec`);
  - del alto que forma la vela roja con su mecha: «La respuesta es la punta de la mecha.» (v18 0:25:11,
    `ev-v18-002511-eec0acec`) y «pero bueno, mi alto de M15 es la punta de la mecha en el esquema
    planteado» (v18 0:27:29, `ev-v18-002729-38609240`);
  - de una vela de un minuto que pasa ese alto solo con la mecha y vuelve: «que en este caso lo hace con
    mecha, no se actualizaría el alto, todavía seguiría quedando en el alto A marcado porque ahí es
    donde ha cerrado la vela» (tu nota de voz, `audio-whatsapp-2026-12-01-0712-s1-mecha-alto-m15.ogg`,
    [01:36]).
- **Lo que todavía no sabemos:** (1) si, cuando una vela pasa tu nivel de 15 minutos antes de las 7 y
  otra lo vuelve a pasar después de las 7, la de después te vale para entrar; (2) si lo de la mecha
  que pasa tu alto y vuelve es siempre así, también cuando son varias velas seguidas.
- **Sobre la lámina** (no es un esquema: es la que acabas de corregir).
- **Pregunta 1:** «En esta lámina, con nuestras velas, el precio ya había pasado el nivel de 15 minutos
  antes de las 7, y tú entras después de las 7. Cuando una vela pasa tu nivel antes de las 7 y otra lo
  vuelve a pasar después de las 7, ¿la de después te vale para entrar?
  - (a) sí, me vale la de después de las 7;
  - (b) no: ese nivel ya está tomado y busco otro;
  - (c) otra, ¿cuál?»
- **Pregunta 2:** «Cuando una vela de un minuto pasa tu alto de 15 minutos solo con la mecha y vuelve,
  nos dijiste que tu alto no se actualiza. ¿Es así siempre?
  - (a) sí, siempre, también si son varias velas seguidas las que lo pasan con la mecha;
  - (b) depende: ¿de qué?;
  - (c) otra, ¿cuál?»
- **Para precisar:**
  - ¿Lo haces igual en una venta, al revés?
  - ¿Y si la vela de antes de las 7 y la de después son la misma liquidez de 15 minutos o son dos
    distintas?
- **Para confirmar al final:** «Cuando mi nivel de 15 minutos se pasa antes de las 7 y otra vez
  después, ______; y cuando una vela de un minuto pasa mi alto solo con la mecha y vuelve, ______».
- *Para Aleks (no va a la hoja): se hace dos veces, en el bloque, tras las láminas del 2026-07-07 de
  07 a 11 (la del trader de las 07:02) y del 2026-07-13 de 07 a 11 (la del trader de las 07:17).
  Salida (c) de la respuesta del consultor a la PARADA final, punto 1. De dónde sale:
  ACTIVAR-RESPUESTAS-2026-12-02.md:1321 y HOJA-DE-RUTA.md:436 (A-43 abierta solo por la retoma, con
  A-35). Qué hace hoy el bot: `toma_antes_de_la_ventana` = `no_cuenta` (CONFIRMED,
  `knowledge/spec/parametros.yaml:912`); el predicado `la_toma_es_de_la_sesion`
  (`src/botsito/engine/primitivas.py:317-347`) mira la PRIMERA M1 que cruza el nivel desde que se
  formó el pivote (`:338-341`) y, si cerró antes de la ventana, da NO (`:344-346`): una vuelta a
  pasarlo después de las 7 no cuenta. En el 2026-07-07 la toma previa fue un bajo de M15 formado a las
  06:45 y cruzado con cuerpo por la M1 que cierra a las 06:59; en el 2026-07-13, un alto formado a las
  06:45 cruzado por la M1 que cierra a las 06:53 (ACTIVAR-RESPUESTAS-2026-12-02.md:687-690; nuestras
  velas son Dukascopy y las suyas Oanda, A-16). **Hipótesis del consultor, solo para Aleks y nunca en
  la pregunta: lo de antes de las 7 pudo ser para él una mecha y no una toma**, así que la pregunta 2
  puede ser la misma duda que la 1. **Lo que ya contestó de A-35** (el 2026-12-01, nota de las 7:12,
  [01:36], en la versión de Aleks, RESPUESTAS-TRADER-2026-12-01.md:501): el alto no se actualiza con una
  mecha que lo pasa y vuelve; el consultor lo dejó ABIERTO porque no dice «siempre», no nombra la vela
  contraria y lo de varias velas solo lo explica sobre el gráfico (ACTIVAR-RESPUESTAS-2026-12-02.md:456).
  Por eso la pregunta 2 pregunta solo eso, y no otra vez dónde queda el alto. La nota se cita por su
  fichero y su instante, como el vídeo de A-58 en S-3 (punto 6 de la respuesta del consultor), con la
  frase que Aleks escuchó; no tiene `ev-` ni `fb-`. En qué valor cae: pregunta 1, (a) → la retoma vale:
  una opción nueva de `toma_antes_de_la_ventana` (o un parámetro de la retoma), con ADR y motor; (b) →
  lo de hoy (`no_cuenta`), y con «siempre» A-43 se cierra por sus sitios (`docs/runbooks/AMBIGUEDADES.md`);
  pregunta 2, (a) → `liquidez_m15_mecha_que_vuelve` = `solo_la_contraria` (lo de hoy, DEFAULT_AMBIGUOUS,
  `parametros.yaml:597`), un CORRECT con su «siempre» y A-35 se cierra por sus sitios; (b) → A-35 sigue
  abierta con la condición que diga; «otra» → A-35 sigue abierta. Filas de la lista: las dos sesiones, 8 (julio); A-43 en toda la construcción, las 17
  sesiones con una toma de antes de las 7 (`sesiones-9.txt`), 8 en julio / 46 en total; A-35, toda fila
  que dependa de qué nivel de M15 es la liquidez (P2 a P5 y T0), 100 en julio / 338 en total.*

**S-2. El precio ya está más allá del 0 cuando iba a ponerse la orden** · en parte · A-59
- **Lo que nos has dicho:**
  - «inclinaría más que nada que espero que el cero quede al lado bueno y entonces la pongo bueno»
    (v20 1:02:43, `ev-v20-010243-21636d5f`);
  - «a nivel, o sea, la orden tiene que estar a nivel entonces, si sube o retrocede solo toca esperar,
    o sea, la activaría» (v20 1:03:54, `ev-v20-010354-ada60dca`);
  - antes, en la sesión 6: «si, o sea, se pone la orden igual, aquí ya se activaría la orden, es más, o
    sea, al ocurrir este rompimiento de aquí, ya a mí me habilita» (v17 1:41:03,
    `ev-v17-014103-8cf3e7fb`).
- **Lo que todavía no sabemos:** en un día real, qué haces con la orden cuando se forma la caja y el
  precio ya está más allá del 0, y si lo haces siempre así.
- **Sobre la lámina** (la que acabas de corregir).
- **Pregunta:** «En esta lámina, cuando se forma la caja el precio ya está más allá del 0. ¿Qué haces
  con la orden?
  - (a) la pongo igual;
  - (b) espero a que el precio vuelva del otro lado del 0 y entonces la pongo;
  - (c) la descarto;
  - (d) muevo el 0 y pongo la orden ahí;
  - (e) otra, ¿cuál?»
- **Para precisar:**
  - ¿Hasta cuándo esperas? ¿Y si mientras tanto se forma otra caja?
  - ¿Lo haces igual en una venta, al revés?
- **Para confirmar al final:** «Si cuando se forma la caja el precio ya está más allá del 0, ______».
- *Para Aleks (no va a la hoja): se hace en el bloque, tras la lámina del 2026-07-08 de 11 a 15 (corte
  en el cierre de las 13:43): el bot iba a poner una compra y esperó porque el precio ya estaba por
  encima del 0, en el mismo cierre en que el trader compró (13:43:35; su operación es la fila P4 de esa
  sesión). De dónde sale: ACTIVAR-SESION-08.md:738-739 (A-59) y PREPARACION-SESION-9.md, 0.4 y F1. Qué
  hace hoy el bot: `orden_stop_lado_malo` = `espera` (DEFAULT_AMBIGUOUS,
  `knowledge/spec/parametros.yaml:813`), ADR-0097: no envía la stop del lado malo, la caja y el punto
  siguen valiendo, y la envía en el primer cierre con el 0 del lado bueno
  (`src/botsito/engine/primitivas_broker.py:665-682`). En qué valor cae: (a) → entrar aunque el precio
  esté pasado el 0 (opción nueva, con ADR y motor); (b) → `espera` (lo de hoy), un CORRECT y, con
  «siempre», A-59 se cierra por sus sitios; (c) → `se_gasta_el_punto`; (d) → otra regla de dónde va el
  0, que es A-48 (`orden_stop_punto`); «otra» → A-59 sigue abierta. Filas de la lista: las 24 sesiones
  con una espera en la diaria, 30 en julio / 85 en total.*

**S-3. Tu rango de 4 horas después de una ruptura, en un gráfico real** · en parte · A-58
- **Lo que nos has dicho:**
  - «Ahora actualizamos nuestro bias, nos vamos a 4H, o sea, cuando ya finaliza la sesión nos vamos a 4H
    y pues actualizamos. rompió la vela por encima terminó alcista hizo una ruptura con cuerpo entonces
    este bias de aquí pues ya, este rango ya ha sido mitigado entonces lo actualizamos a ese nivel» (v18
    1:10:54, `ev-v18-011054-fbf8e9ae`);
  - «pues como se ha comentado para nosotros poder definir nuestro nuevo rango tenemos que ver qué vela
    o sea si es alcista o bajista y rompe o por encima o por debajo» (v18 0:08:22,
    `ev-v18-000822-57145b90`);
  - del rango nuevo cuando una vela verde rompe el alto: «va de esa misma vela verde, se traza el punto
    alto y el punto bajo» (tu nota de voz, `audio-whatsapp-2026-12-01-0716-s4-rango-h4.ogg`, [01:09]);
  - y después, en tu vídeo de respuestas, sobre un gráfico: «el rango de aquí se podría pasar aquí,
    porque esa zona es como un impulso que no ha roto por debajo para seguir buscando operaciones
    alcistas» (`video-whatsapp-2026-12-02-0833-respuestas.mp4`, [07:28]).
- **Lo que todavía no sabemos:** cuando una vela de 4 horas rompe tu rango y cierra de su color, si tu
  rango nuevo va siempre del alto al bajo de esa vela, o puede pasar a una zona de impulso, y de qué
  depende.
- **Sobre el panel de 4 horas de la lámina** (la que acabas de corregir).
- **Pregunta:** «En este gráfico de 4 horas, esta vela rompe tu rango y cierra de su color. ¿De dónde a
  dónde va tu rango nuevo?
  - (a) del alto al bajo de esa vela;
  - (b) del alto al bajo de todo el impulso que la lleva, aunque sean varias velas;
  - (c) otra, ¿cuál?»
- **Para precisar:**
  - ¿Lo haces igual cuando rompe por abajo, al revés?
  - ¿Y si la vela rompe por arriba y por abajo?
- **Para confirmar al final:** «Cuando una vela de 4 horas rompe mi rango y cierra de su color, mi rango
  nuevo va ______».
- *Para Aleks (no va a la hoja): se hace en el bloque, tras las láminas del 2026-07-06 de 07 a 11, sobre
  el panel de 4 horas de una en la que la vela que fija el sesgo esté dentro de la ventana (lo dice la
  clave); Aleks señala la vela. La cita del vídeo va por fichero e instante, con la frase que Aleks
  confirmó escuchando, sin evidencia nueva (respuesta del consultor, punto 6). **Esa frase es la de
  ACTIVAR-RESPUESTAS-2026-12-02.md:443** (las respuestas de Aleks a la PARADA 1: «En 07:28 dice: …»),
  la misma que lleva `ambiguedades.yaml` como «version de Aleks»; la de :304, que cita el punto 6, es
  la columna «Lo que dice la filtrada», la del ASR: gana la medida (revisor de esta rama, b1). El vídeo
  no tiene entrada vN ni ningún tramo en `knowledge/corpus/tramos_no_citables.yaml`, y su
  transcripción va «con la cuarentena de siempre, sin tramos» (`knowledge/corpus/fuentes.yaml:503-508`).
  **Lo que ya contestó** (el 2026-12-01, nota de las 7:16, [01:09], en la versión de Aleks,
  RESPUESTAS-TRADER-2026-12-01.md:506; eligió la (a), :344): el rango nuevo va del alto al bajo de la
  vela verde que rompe. El consultor lo dejó ABIERTO por 07:28, que da otro criterio con un «podría»
  (ACTIVAR-RESPUESTAS-2026-12-02.md:458): por eso la pregunta es la de las dos lecturas sobre un gráfico
  real. La nota va también por fichero e instante (la misma vía del punto 6, en A-58). De dónde sale:
  ACTIVAR-SESION-08.md:746-747 y ACTIVAR-RESPUESTAS-2026-12-02.md:1321-1322 (S-4, con 07:28). Qué hace
  hoy el bot:
  `sesgo_h4_rango_nuevo` = `vela_que_rompe_con_su_color` (DEFAULT_AMBIGUOUS,
  `knowledge/spec/parametros.yaml:475`), ADR-0094: el rango nuevo es la vela que rompe y cierra de su
  color, con su alto y su bajo (`src/botsito/domain/sesgo.py`). En qué valor cae: (a) → lo de hoy, un
  CORRECT y, con «siempre», A-58 se cierra; (b) → `otra` (la única otra opción del parámetro), con ADR
  que diga qué es el impulso; «otra» → A-58 sigue abierta. Filas de la lista: las P1 (sesgo), 1 en
  julio / 23 en total.*

### 2b. Sobre las láminas del bloque (Para Aleks: no van al PDF)

- **Qué ves como zona de control** (ACTIVAR-SESION-08.md:726-727; F4 de esa rama, punto 7): sobre las
  láminas del 2026-04-27 de 11 a 15, que el trader no opera, «En esta lámina, ¿qué ves como zona de
  control?». No pregunta cuántas puede haber (A-20, RESUELTA).
- **A-48** (`orden_stop_punto`, `caja_bloque`; la zona de control completamente validada que pidió el
  trader, RESPUESTAS-TRADER-2026-12-01.md:343). Medido en F5 (informe de la rama): en el bloque, dos
  láminas del 2026-07-06 de 07 a 11, las de corte en el cierre de las 07:10 y de las 08:04 (Aleks las
  encuentra en la clave por su corte), dibujan **una** zona de control que el bot cuenta y admite
  (coloca la orden). Son las candidatas. Que esté «completamente validada» como la pide el trader no
  lo dice ninguna medida: **Aleks la mira antes de la sesión**. Si la ve así, tras corregir esas
  láminas, con dos posibles 0 rotulados en la lámina por Aleks, A (el último pivote de M1 antes de la
  orden) y B (el de la vela de la toma), como en la 7b (PREGUNTAS-7B.md, S-3): «En esta lámina, ¿dónde
  pones tu 0?
  - (a) en A;
  - (b) en B;
  - (c) en otro sitio, ¿cuál?»
  (a) → `orden_stop_punto` = `ultimo_pivote_m1` (lo de hoy); (b) → `referencia_de_la_toma`
  (`parametros.yaml:762`). Si no, A-48 va a §3 (B-7). No pregunta cuántas zonas de control puede haber
  (A-20, RESUELTA).

## 3. Las que no caben en las tres (Para Aleks: no van al PDF)

Filas: de la línea base vigente (`anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt`) o de la
lista de esta rama, según se diga. Ninguna repregunta lo decidido.

| Cód. | Pregunta | De dónde sale | Filas (julio / total) |
|---|---|---|---|
| B-1 | A-13, el margen del break even: «Cuando pones el break even, ¿cuánto tiene que pasar la vela el alto de tu zona de control?» | ACTIVAR-SESION-08.md:728-729 | ninguna fila de patrón (el break even no cambia la entrada) |
| B-2 | S-22 sobre un día real: «Aquí, ¿cuál es tu punto?» (solo comprueba lo activado en la 7b: S-22 no cambió el motor) | ACTIVAR-SESION-08.md:730, :702-704 | — |
| B-3 | A-53: «Si tienes una orden puesta y el precio toma otra liquidez de 15 minutos, ¿qué haces con la orden?» | ACTIVAR-SESION-08.md:731-732 | P5 y P7 de la línea base como techo: 20 / 146 |
| B-4 | La reentrada (ADR-0083 D1, con RN-019, que no dispara nunca): «Después de un stop, ¿vuelves a entrar en el mismo punto? ¿Cuántas veces, y con qué caja?» | ACTIVAR-SESION-08.md:733-734; PROJECT_STATE.md (Technical Debt, RN-019) | P7 de la línea base: 2 / 3 |
| B-5 | B-10 de la 7b: si la toma de la mañana vale por la tarde con el mismo sesgo (solo la toma; S-23 frente a A-46 ya está decidido, sin REOPEN) | `docs/sesion-7/PREGUNTAS-7B.md:366`; ACTIVAR-SESION-08.md:691-693 | — |
| B-6 | B-15: en la sesión de las 11 del 2026-07-01, por qué vende con el rango alcista. Fuera: su día no pasa la compuerta (§3 b), el día anterior no es de construcción) | ACTIVAR-SESION-08.md:748; PREPARACION-SESION-9.md, 0.5 | 3 / — (PREGUNTAS-7B.md:371) |
| B-7 | A-48, si Aleks no ve completamente validada la zona de control de las dos láminas candidatas del 2026-07-06 (§2b): «¿dónde pones aquí tu 0?» | ACTIVAR-SESION-08.md:740-745; RESPUESTAS-TRADER-2026-12-01.md:343 | P2 de la línea base: 8 / 34 |
