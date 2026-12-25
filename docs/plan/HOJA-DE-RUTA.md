# Hoja de ruta · de hoy a operar en vivo

El ORDEN y el ESTADO vivos de todo lo pendiente (desde `trabajo/hoja-de-ruta`, 2026-10-10;
inventario y fuentes en `docs/validation/HOJA-DE-RUTA.md` §0). `docs/plan/MASTER_PLAN.md` define
las funcionalidades (§A); su §E queda como historia.

Metas (Aleks): firme, el bot testeado y funcional para marzo de 2027, que no cabe con ninguna vía (ADR-0098 §6); optimista, diciembre de 2026, que ya no cabe por los 3 meses de sombra de F34; y, desde el 2026-10-22, el bot operativo y generando dinero antes de agosto de 2027, cuando Aleks empieza sus prácticas.

**Cómo se lee.** Cada entrada lleva sus referencias: `NA:X` (letra viva de la Next Action de
`PROJECT_STATE.md`), `HER:n` (pendiente heredado), `ID:` (una ambigüedad `A-nn`, un `ADR-nnnn` o una
regla `RN-nnn`) y `F:Fnn` (funcionalidad de MASTER_PLAN §A). Y cuatro campos: qué es, de qué
depende, quién la hace y cuándo está hecha. Se nombran ids, nunca recuentos que caducan.

**Cómo se mantiene.** `tests/unit/test_hoja_de_ruta.py` falla si una letra viva o un heredado vivo
no está aquí, si una referencia no existe, si una entrada HECHA sigue viva, si una entrada de la
Next Action depende de una letra que no está viva, o si una ambigüedad que una sesión dio por
respondida sigue ABIERTA y no está en R1 o R4. En el cierre de cada rama, en el commit del
contrato, se actualiza junto a la Next Action (`docs/runbooks/RITUAL.md`). Cada rama nombra en su
`contrato.yaml` el tramo al que pertenece (`tramo:`, el título de un `## ` de aquí).

## R0 · Lo que ordena el trabajo

### R0.1 · Esta hoja de ruta y sus guardias
- **Refs:** NA:P · ID:ADR-0072
- **Qué es:** este fichero, `tests/unit/test_hoja_de_ruta.py`, el campo `tramo` del contrato y la
  regla de quién lee la columna de fechas (ADR-0072).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor (`trabajo/hoja-de-ruta`).
- **Hecho cuando:** la rama se cierra en `main` con la hoja, el test y ADR-0072.
- **Estado:** HECHA (`stable/F37k-hoja-de-ruta`; docs/validation/HOJA-DE-RUTA.md).

### R0.2 · El entorno de trabajo del consultor y de la sesión
- **Refs:** —
- **Qué es:** `trabajo/entorno-code`: skills y agente del consultor (entre ellos el auditor del
  encargo y las skills fase-cero y comparar-con-main, ERRORES-RECURRENTES), hook de arranque y la
  medida de `make check`.
- **Depende de:** R0.1.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** la rama se cierra en `main`.
- **Estado:** HECHA (`stable/F37l-entorno-code`; docs/validation/ENTORNO-CODE.md).

### R0.3 · El rumbo desde la re-corrida (2026-11-08)
- **Refs:** ID:ADR-0092 · ID:ADR-0070 · ID:ADR-0093
- **Qué es:** docs/plan/RUMBO-2026-11.md manda sobre el orden de F y define el método de las
  sesiones y de las activaciones hasta que un ADR lo recoja.
- **Depende de:** R3.9.
- **Quién:** el consultor y Aleks.
- **Hecho cuando:** el ADR de RUMBO §1 existe (el de §4 es ADR-0082, confirmado por Aleks el
  2026-11-09).
- **Estado:** HECHA (trabajo/preparacion-sesion-7, ADR-0093).

## R1 · Activar la sesión 4

### R1.1 · Las respuestas de la sesión 4 entran en la spec
- **Refs:** ID:A-13 · ID:A-18 · ID:A-21 · ID:A-25 · ID:A-30 · ID:A-32 · ID:A-33 ·
  ID:A-35 · ID:A-36 · ID:A-39 · ID:A-43 · ID:A-44 · ID:A-49 · ID:A-50 · ID:A-51 · ID:A-52 ·
  ID:A-53 · ID:RN-007 · ID:ADR-0073 · ID:ADR-0074 · ID:ADR-0075 · ID:ADR-0076 · ID:ADR-0077
- **Qué es:** las ambigüedades que SESION-04-EXTRACCION.md §5 (y SESION-03-EXTRACCION.md §5) dan
  como «resuelve» o «en parte» y siguen ABIERTA. Se activan las «resuelve»; las «en parte» van a la
  sesión 5 (R4.1). La parte de spec (A-18, A-25, A-30, A-33, A-36, A-39 y A-52 RESUELTAS; ADR-0073
  y ADR-0074) y la de motor (S-13 con ADR-0075; A-21 con ADR-0076; A-51 con ADR-0077 y RN-036; la
  rama `ventana_fin` de RN-035; el CONFIRM de S-4). RN-007 espera el umbral de «casi plana» (S-14,
  en parte), que pasa a R4.1.
- **Depende de:** R0.2.
- **Quién:** la sesión, con el encargo del consultor; cada cierre toca los cinco sitios de
  `docs/runbooks/AMBIGUEDADES.md`.
- **Hecho cuando:** cada «resuelve» está RESUELTA y cada «en parte» está escrita en la lista de la
  sesión 5 de ACTIVAR-SESION-04.md §5 y ACTIVAR-SESION-04-MOTOR.md §5.
- **Estado:** HECHA. La parte de spec en `trabajo/activar-sesion-04` (`stable/F37m-activar-sesion-04`;
  ACTIVAR-SESION-04.md) y la de motor en `trabajo/activar-sesion-04-motor`
  (`stable/F37n-activar-sesion-04-motor`; ACTIVAR-SESION-04-MOTOR.md). Las «en parte» (A-13, A-32,
  A-35, la segunda parte de A-43, A-44, A-49, A-50, A-53 y S-14) quedan escritas en el §5 de esos
  dos informes y pasan a R4.1.

### R1.2 · El sesgo de H4 que el trader respondió por WhatsApp
- **Refs:** NA:W · ID:ADR-0060 · ID:RN-003 · ID:ADR-0080
- **Qué es:** activar la regla que el trader respondió el 2026-10-14 a la pregunta P1 de R3.1
  (CORRIDA-CONSTRUCCION.md §4.4): el sesgo cambia solo si la H4 rompe el extremo de la anterior
  (con mecha o con cuerpo) y cierra del color de esa ruptura. Amplía ADR-0060 y sustituye la
  re-expresión `sesgo_h4_criterio_ruptura = mecha` por su feedback nuevo. Las capturas y los
  gráficos están fuera de git (`corpus/whatsapp-sesgo-h4-2026-10-14/`).
- **Depende de:** R3.1 (HECHA).
- **Quién:** la sesión, en rama de motor propia con ADR; la entrada del material, como decida la
  rama.
- **Hecho cuando:** la regla está en la spec y en el motor, con su feedback y su ADR, y el arnés
  se ha vuelto a correr con los tres comandos de R3.1.
- **Estado:** HECHA (`trabajo/sesgo-h4-color`, `stable/F37r-sesgo-h4-color`; SESGO-H4-COLOR.md,
  ADR-0080): la regla del color en la spec y en el motor, dos registros de feedback, el arnés
  vuelto a correr con los tres comandos de R3.1 (§4). La contradicción con la sesión 1 y la
  ruptura simple sin cuerpo van a la sesión 5 (R4.1).

## R2 · Material de construcción

### R2.1 · Julio
- **Refs:** NA:S
- **Qué es:** el backtest de julio (xlsx, vídeo y fotos), sin abrir; el consultor decide antes si es
  construcción o reservado, y se baja con sus ticks (ADR-0051 §8: sin ticks no cuenta).
- **Depende de:** R1.1.
- **Quién:** la decisión, el consultor; la columna de fechas, Aleks (ADR-0072); la rama, la sesión.
- **Hecho cuando:** julio está ingerido o declarado reservado, con sus ticks si cuenta.
- **Estado:** HECHA (`trabajo/entrada-julio`, `stable/F37o-entrada-julio`; ENTRADA-JULIO.md,
  ADR-0078): julio es construcción del 1 al 17, con sus ticks; del 20 al 31 no hay libro: va a
  R2.4.

### R2.2 · Enero cuenta: los ticks de invierno por la rejilla
- **Refs:** NA:X · ID:ADR-0069 · ID:ADR-0051 · ID:ADR-0079
- **Qué es:** `scripts/ticks_spread.py` cuenta la ventana de ticks por la rejilla (ADR-0069 §5), y
  la rama que baje ticks de un mes de invierno los baja así (heredado 34, parte a). Las partes b
  (deslizamiento) y c (swap) las miden las ejecuciones de la demo (carril de Aleks, R7.1).
- **Depende de:** nada.
- **Quién:** la sesión, en la rama que baje ticks de un mes de invierno.
- **Hecho cuando:** la ventana de ticks sale de la rejilla, con su test.
- **Estado:** HECHA (`trabajo/entrada-enero`, `stable/F37p-entrada-enero`; ENTRADA-ENERO.md,
  ADR-0079): la ventana de ticks sale de la rejilla, con su test; enero es construcción del 2 al
  30, con sus ticks. Las partes b y c del heredado 34 siguen en R7.1.

### R2.3 · Agosto: el backtest grabado en vídeo
- **Refs:** NA:Q · ID:A-56
- **Qué es:** en S-16 el trader da por bueno el backtest de agosto grabado en vídeo y no el xlsx
  del que salen hoy los casos dev de agosto. Aleks le pide su exportación; al llegar, entra por su
  propia rama (libros.yaml solo se amplía) y se revisan ADR-0040 y A-56.
- **Depende de:** la exportación del trader; Aleks se la vuelve a pedir (NA:Q).
- **Quién:** Aleks la pide; la rama, la sesión con encargo del consultor.
- **Hecho cuando:** la exportación está declarada en libros.yaml y los casos dev de agosto dicen de
  qué libro salen.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1): no se le vuelve a pedir al trader la exportación de agosto (NA:Q).

### R2.4 · Julio en vídeo
- **Refs:** NA:T · NA:U · ID:ADR-0078
- **Qué es:** transcribir v11 a v14 (el backtest de julio en vídeo), comprobar qué días cubre cada
  uno y compararlos con el xlsx en los días 1 a 17 y con las horas del libro (NA:T); y, tras eso,
  decidir si se extraen casos del vídeo para los días 20 a 31, que solo están en v14 (NA:U;
  ADR-0078 §3).
- **Depende de:** R2.1 (HECHA).
- **Quién:** la transcripción y la comparación, la sesión con encargo del consultor; la decisión
  de los días 20 a 31, el consultor.
- **Hecho cuando:** v11 a v14 están transcritos y comparados con el xlsx, y los días 20 a 31 tienen
  decisión escrita.
- **Estado:** HECHA (`trabajo/video-julio`, `stable/F38u-video-julio`; VIDEO-JULIO.md): v11 a v14
  transcritos; v11 a v13, comparados con el libro de los días 1 a 17, operación por operación: de
  67, 40 aparecen en el vídeo (5 coinciden en lo que se lee), ninguna lo contradice, 3 no aparecen
  (las ventas de la tarde del 10, que no se grabó) y 24 no se pudieron comprobar (huecos del ASR o
  sin ver). Julio sigue provisional en `material_sin_video`. De los días 20 a 31 (v14, sin libro)
  no se sacan casos del vídeo (decisión del consultor del 2026-11-09). Los huecos del ASR, en R2.5.
  Las 24 sin comprobar son un límite declarado (ADR-0102, punto 8).

### R2.5 · La voz que el ASR se salta (v12 a v14)
- **Refs:** NA:C · ID:ADR-0078 · ID:ADR-0007
- **Qué es:** el VAD de `corpus transcribe` se salta frases cortas del trader (VIDEO-JULIO.md §1.7
  y el minuto de escucha de Aleks). Exponer su configuración, retranscribir v12 a v14 y volver a
  medir en los huecos F2, F3, F4 y F6; con eso se vuelve a decidir F5 (`material_sin_video` de
  julio).
- **Depende de:** R2.4 (HECHA).
- **Quién:** la sesión, con encargo del consultor.
- **Hecho cuando:** los huecos están retranscritos y medidos, y F5 tiene decisión con ellos.
- **Estado:** HECHA sin cumplir su «Hecho cuando» original (`trabajo/vad-julio`,
  `stable/F39s-vad-julio`; VAD-JULIO.md):
  el VAD es configurable por transcripción y hay `--ensayo` (ADR-0007, enmienda 2026-11-27), pero
  ninguna candidata cumplió el criterio escrito antes de medir (solo se midió en v14). El consultor
  la cierra sin retranscribir y sin tocar el criterio (respuesta a la PARADA (b), punto 1): v12 a
  v14 siguen con sus activas y F5 no cambia (julio sigue provisional); las 24 operaciones sin
  comprobar pasan al ADR de la salida C (S-14, R4.7).

## R3 · Una corrida del arnés sobre toda la construcción

### R3.1 · La corrida de ADR-0070 y las diferencias clasificadas
- **Refs:** ID:ADR-0070 · ID:ADR-0043 · ID:ADR-0074 · ID:ADR-0067 · ID:A-35 · ID:A-44 ·
  ID:RN-004 · ID:RN-020
- **Qué es:** una corrida del arnés sobre la construcción simulada, con las opciones de la lista
  cerrada de ADR-0070, y la clasificación de las diferencias por el consultor; y la medida de
  peticiones por día con la caja recalculada (ADR-0074 §3) frente al freno de ADR-0067. RN-004 está
  bloqueada por A-35 y RN-020 por A-44 (los heredados de los dos siguen vivos en R4.1).
- **Depende de:** R1.1 y R2.1 y R2.2 (HECHAS); R2.3 y R2.4 la amplían cuando lleguen, sin
  bloquearla; y, para que la corrida CUENTE (ADR-0070 §3), que el motor corra sin
  ningún `--diagnostico-*`: hoy lo necesita para A-35 y A-44, y sus valores van a R1.1 o, si
  la sesión 4 no basta, a R4.1. Hasta entonces la corrida es diagnóstico y no habilita R5.2.
- **Quién:** la corrida, la sesión; la clasificación, el consultor.
- **Hecho cuando:** la corrida está en un informe y cada diferencia tiene su clase.
- **Estado:** HECHA (`trabajo/corrida-construccion`, `stable/F37q-corrida-construccion`;
  CORRIDA-CONSTRUCCION.md): la corrida sobre los 76 días dev de construcción en diagnóstico (A-35 y
  A-44), su tabla por operación con la vida de la orden, y la clasificación del consultor (§4.5).
  No habilita R5.2 (ADR-0070 §3). De ella salen R1.2, R3.2 y R3.3.

### R3.2 · Comprobaciones en el visor de R3.1
- **Refs:** NA:O · ID:ADR-0057 · ID:RN-005 · ID:RN-009 · ID:RN-011
- **Qué es:** las comprobaciones E de la clasificación de R3.1, con sus días
  (CORRIDA-CONSTRUCCION.md §4.5, «Ramas candidatas»): el 0 de la caja en tres días de P2; RN-005,
  RN-009 y el minuto de `ventana_fin` de RN-001 en las sesiones sin orden; por qué RN-011 no
  dimensionó en dos sesiones; y dónde colocó el bot la orden en los rechazos por `precio_invalido`.
- **Depende de:** R3.1 (HECHA); los tres días de P2 los elige el consultor.
- **Quién:** la sesión, con el visor y el encargo del consultor.
- **Hecho cuando:** cada comprobación tiene su gráfico y su conclusión (E o R) en un informe.
- **Estado:** HECHA (`trabajo/visor-construccion`; VISOR-CONSTRUCCION.md): los gráficos son
  las páginas del visor, regenerables con los comandos del informe (§2.c), fuera de git; 19
  días con «no» de `contexto_h4.py`, que se pueden enseñar a V (si el visor o la spec cambian
  lo que pintan, se vuelven a comprobar antes), y 2026-07-01 sin página (su contexto pinta un
  día oculto). Una E (la reentrada en un punto ya llenado: R3.4, que ADR-0083 rehízo en el
  sentido contrario: el llenado no gasta el punto) y el resto «correcto», que
  aquí quiere decir que la regla se aplica como está escrita y la diferencia con el trader es
  de regla: va a V con sus preguntas (§3.2).

### R3.3 · La rama del margen
- **Refs:** NA:E · HER:37 · ID:A-18
- **Qué es:** la decisión, por ADR, de qué hace el bot cuando el lote del 0,5 % no cabe en los 50
  lotes de la firma (limitar el lote o no operar), con el margen a 1:30, que corta antes, y el
  simulador que lo compruebe; con las dos medidas de la orden de cierre de R3.1 (stops de menos
  de unos 2 pips y noticias; rechazos por volumen y por margen en la corrida de R3.1).
- **Depende de:** R3.1 (HECHA).
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el ADR está escrito y el simulador rechaza lo que FTMO rechazaría.
- **Estado:** HECHA (`trabajo/margen-lote`, `stable/F37s-margen-lote`; MARGEN-LOTE.md): ADR-0081
  (el bot limita el lote al menor de tres; el bróker simulado rechaza por `margen_libre` al colocar
  y al llenar), A-57 abierta para la sesión 5, y las dos medidas de E (§2.b y §2.c). La re-corrida
  en diagnóstico, §4.

### R3.4 · Qué gasta un punto: el rechazo y el no envío, no el llenado
- **Refs:** NA:Y · ID:ADR-0083 · ID:ADR-0064 · ID:ADR-0074
- **Qué es:** fijar por ADR qué gasta un punto (ADR-0083, que enmienda la decisión 1 de
  ADR-0064): el rechazo del bróker -al colocar o al llenar- y el no envío lo gastan; el
  llenado no, y tras una pérdida o un break even el mismo punto se vuelve a colocar, con la
  misma caja o con otra; el código lo cumple, con tests que rompen en `main`, y la corrida 2
  repetida.
- **Depende de:** R3.2 (HECHA).
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** un test lo rompe en `main` y pasa en la rama, y la corrida 2 está repetida
  con los tres comandos de R3.1.
- **Estado:** HECHA (`trabajo/punto-usado`; PUNTO-USADO.md): ADR-0083; `liberar_usada` y el
  rechazo al llenar gasta el punto, por el cableado; 13 tests por el cableado real (4 rompen
  en `main` por D1); la corrida 2 repetida con los tres comandos de R3.1 (§4). PROVISIONAL en
  D1 hasta la pregunta 3 de la sesión 5 (R4.1).

### R3.5 · El respaldo M1 no llena con la vela que colocó la orden
- **Refs:** ID:ADR-0051
- **Qué es:** en todo minuto sin ticks (el borde de la ventana y las horas perdidas) el bróker
  simulado llena una orden con la vela M1 cuyo cierre la colocó, con precios anteriores a la
  orden, contra ADR-0051 §2 (RECORRIDA-CONSTRUCCION.md §2.8: 2 llenadas en la corrida que
  cuenta, 10 en la diaria); se corrige con su test, una NOTA en ADR-0051 §5 y las corridas
  repetidas.
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** un test que llena con la vela que colocó la orden rompe en `main` y pasa en
  la rama, y las dos corridas de `trabajo/recorrida-construccion` están repetidas en la suya.
- **Estado:** HECHA (`trabajo/respaldo-m1`, `stable/F38j-respaldo-m1`; RESPALDO-M1.md): una vela del
  respaldo solo evalúa lo decidido antes de que empezara (ADR-0051 §5, NOTA); 8 tests rompen en
  `main` y pasan en la rama; las dos corridas repetidas dan cero eventos con la vela de su
  decisión, y la que cuenta sigue en «no».

### R3.6 · El respaldo M1 sella en el cierre, después de que el motor decida
- **Refs:** ID:ADR-0091 · ID:ADR-0051 · ID:ADR-0057
- **Qué es:** el evento de una vela del respaldo se sella en su cierre, un milisegundo después
  de que el motor decida: la vela no se evalúa para lo que vivía en ella cuando el motor actúa
  en su cierre, y `_peor_del_minuto` marca entera la vela siguiente al avanzar hasta un instante
  redondo (RESPALDO-M1.md §0.a y §0.l). Rama propia con un ADR que enmiende ADR-0051 §5 y
  ADR-0057 §1.
- **Depende de:** R3.5, y la activación de la sesión 6 (R4.2), rama de motor incluida.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el ADR está aceptado, los tests que rompen en `main` pasan en la rama y los
  once días del censo, verificados con el visor por caso, dan lo que dio el prototipo. Las dos
  corridas que pedía pasan a R3.7 y a la re-corrida que cuenta (ADR-0070 §3).
- **Estado:** HECHA (`trabajo/sello-respaldo-m1`; SELLO-RESPALDO-M1.md): ADR-0091 sella el
  evento del respaldo en el último milisegundo de su vela, con los lectores del minuto de
  apertura neutros, y (e2) corrige la marca de `_peor_del_minuto`; en once días de desarrollo,
  2 operaciones nuevas del bot y las demás idénticas.

### R3.7 · Método: rentabilidad como puerta, fidelidad por criterios y los sesgos de la cifra
- **Refs:** ID:ADR-0092 · ID:ADR-0043 · ID:ADR-0070 · ID:A-16 · F:F27
- **Qué es:** Decisión de Aleks del 2026-10-29. La fidelidad se mide por CRITERIOS (la misma
  liquidez de M15, la misma caja, el mismo punto y la misma entrada, pieza a pieza) además de por
  operación entera, y la RENTABILIDAD pasa a ser la puerta para operar en vivo, con su criterio
  pre-registrado: esperanza después de comisión y deslizamiento, drawdown dentro de los límites
  de FTMO, diario y total, medida una sola vez sobre meses que el bot no ha visto. La fidelidad
  sigue siendo la herramienta de construcción. Una rama de método con su ADR, que enmienda
  ADR-0043 y ADR-0070 y declara lo ya visto (las corridas de RECORRIDA-CONSTRUCCION y
  RESPALDO-M1); su fase 0 revisa también la NOTA de MASTER_PLAN §0 (F26 antes de todo lo que
  opera en vivo) y F35. Y una medida de los sesgos de la cifra: (1) Oanda frente a Dukascopy
  contra la tolerancia de 3 puntos (A-16, adelantada desde F26: R5.1 lo dice); (2) el camino de
  la cuenta: la corrida que cuenta no puntúa ninguna operación del bot en abril, julio ni agosto
  porque RN-032 congela la cuenta desde el 2026-01-20 (RESPALDO-M1.md §4.5); (3) el material
  sin vídeo, donde el trader se saltaba las sesiones que iban a break even (S-14 de la sesión
  5); (4) las tolerancias de entrada e instante. Los umbrales los fija el consultor en la PARADA
  de esa rama, antes de ver ninguna corrida nueva. Después, la re-corrida que cuenta (ADR-0070
  §3) repite las dos corridas que pedía R3.6, ya con el sello de ADR-0091.
- **Depende de:** la activación de la sesión 6 (R4.2), rama de motor incluida.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el ADR está aceptado con los umbrales pre-registrados y la medida de los
  cuatro sesgos tiene su informe.
- **Estado:** HECHA (`trabajo/metodo-fidelidad-rentabilidad`; METODO-FIDELIDAD-RENTABILIDAD.md):
  ADR-0092 fija la fidelidad por criterios para construir y la rentabilidad como puerta para
  operar en vivo, con sus umbrales; A-16 medida (mediana 0 puntos, 92,4 % dentro de la M1).

### R3.8 · Una cuenta por mes en la corrida que cuenta
- **Refs:** ID:ADR-0092 · ID:ADR-0053 · ID:ADR-0070
- **Qué es:** en construcción (y en mayo cuando se mida) la cuenta es una por mes, no
  arrastrada entre meses no contiguos (ADR-0092 §8, que enmienda ADR-0053 §6 y la condición
  de la corrida que cuenta de ADR-0070); una condición del recorrido, no una opción:
  `OPCIONES_QUE_NO_CAMBIAN_LA_CORRIDA` no cambia. Rama de motor corta, `trabajo/cuenta-por-mes`,
  ANTES de la re-corrida que cuenta, con un test que rompe en `main`.
- **Depende de:** R3.7.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** la cuenta empieza de nuevo en cada mes de construcción, con su test, y la
  re-corrida que cuenta puede correr.
- **Estado:** HECHA (`trabajo/cuenta-por-mes`; CUENTA-POR-MES.md): en `MotorCableado.correr_dia`,
  al cambiar de mes empiezan de nuevo la cuenta, el seguidor del tope, la racha y el primer
  toque (NOTA de ADR-0092 §8), con sus tests sintéticos; la diaria, intacta.

### R3.9 · La re-corrida que cuenta: comisión medida, sello, sesión 6, método y cuenta por mes
- **Refs:** ID:ADR-0070 · ID:ADR-0090 · ID:ADR-0091 · ID:ADR-0092
- **Qué es:** la corrida del arnés que cuenta por ADR-0070 §3 sobre toda la construcción, la
  primera con la comisión medida (ADR-0090 §3), el sello del respaldo M1 (ADR-0091), el motor
  de la sesión 6, la salida del método de ADR-0092 y una cuenta por mes (ADR-0092 §8), con su
  diagnóstico de cuenta diaria y los dos `diff` contra la línea base anterior; la materia que
  el consultor clasifica (error nuestro o regla desconocida).
- **Depende de:** R3.7 y R3.8 (HECHAS).
- **Quién:** la sesión, con el encargo del consultor; la clasificación, el consultor.
- **Hecho cuando:** el veredicto literal está en el informe y en ADR-0070 §3, la línea base
  vigente es la suya y cada diferencia tiene su clase o su destino (§8).
- **Estado:** HECHA (`trabajo/recorrida-construccion-2`; RECORRIDA-CONSTRUCCION-2.md): «no»
  (cobertura 15,7 %, precisión 13,9 %); línea base vigente
  `anexos/RECORRIDA-CONSTRUCCION-2/cuenta-por-mes.txt`. §8, por clase, sobre las 414 filas de
  los patrones: 31 pareja, 19 efecto de la cuenta, 4 error nuestro conocido (RN-019), 81 sin
  clase hasta T y 279 sin clase; la caja, dispersa.

### R3.10 · La corrida (3): la 7b activada, sobre toda la construcción
- **Refs:** ID:ADR-0070 · ID:ADR-0092 · ID:ADR-0097 · ID:ADR-0098
- **Qué es:** la corrida del arnés que cuenta por ADR-0070 §3 sobre toda la construcción con el
  motor de la 7b (F39k) y una cuenta por mes (ADR-0092 §8), con su diagnóstico de cuenta diaria,
  los dos `diff` contra la línea base anterior, la lectura del pivote de ADR-0093 §6 y la medida
  de la meta de ADR-0098, pre-registrada antes de correr.
- **Depende de:** R3.9 y R4.3 (HECHAS).
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el veredicto literal está en el informe y en ADR-0070 §3 y la línea base
  vigente es la suya.
- **Estado:** HECHA (`trabajo/recorrida-construccion-3`; RECORRIDA-CONSTRUCCION-3.md): «no»
  (cobertura 15,2 %, precisión 14,4 %); línea base vigente
  `anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt`.

## R4 · La sesión 5 con el trader y su activación

### R4.1 · Preparar, celebrar y activar la sesión 5
- **Refs:** ID:A-13 · ID:A-32 · ID:A-35 · ID:A-43 · ID:A-44 · ID:A-48 · ID:A-49 · ID:A-50 ·
  ID:A-53 · ID:A-57 · ID:RN-007 · ID:RN-004 · ID:RN-020 ·
  ID:ADR-0076 · ID:ADR-0077
- **Qué es:** RN-004 tras A-35 y RN-020 tras A-44, con su medida (`docs/runbooks/ACTIVAR-A35-A44.md`
  §5.1); las «en parte» de la sesión 4 (con la segunda parte de A-43 y S-14, que es RN-007 y
  la casi plana, la antigua H), escritas en ACTIVAR-SESION-04.md §5 y ACTIVAR-SESION-04-MOTOR.md §5; las
  preguntas de ACTIVAR-SESION-04-MOTOR.md §5: el último minuto (cuándo se retira una orden
  pendiente a la hora de cerrar), la vela sin cuerpo en medio del retroceso y el breaker contrario
  que rompe con mecha (ADR-0076 §4), la racha tras la novena pérdida (ADR-0077 §5) y la
  confirmación del caso bajista de S-13; y lo que salga de R3, con la hoja de preguntas: la lista
  «Para el cuestionario de la sesión 5» de CORRIDA-CONSTRUCCION.md §4.5, con su pregunta 1
  sustituida por las dos de SESGO-H4-COLOR.md §4.4 (la ruptura simple sin cuerpo y la
  contradicción con la sesión 1; R1.2); A-57 (el lote que no cabe, MARGEN-LOTE.md §5); y las
  preguntas de VISOR-CONSTRUCCION.md §3.2 (las dos nuevas y los días que ganan la 5, la 8 y la
  9; R3.2); y lo que V añade: las «en parte» de ACTIVAR-SESION-04.md §0.e, las líneas de
  ACTIVAR-SESION-04-MOTOR.md §6, si el xlsx de julio es la exportación de v11 a v13
  (ENTRADA-JULIO.md §8) y la pregunta 3 con el ejemplo del 29 de abril y la caja de la
  reentrada (PUNTO-USADO.md §5). Hoja de preguntas: docs/sesion-5/PREGUNTAS.md
  (trabajo/barrido-sesion-5).
- **Depende de:** R1.1 (HECHA), R3.1 (HECHA), R1.2 (HECHA), R3.2 (HECHA), R3.3 (HECHA),
  R3.4 (HECHA) y la copia de seguridad del carril de Aleks (A.4, HECHA el 2026-10-22).
- **Quién:** la sesión prepara y activa; Aleks celebra la sesión con el trader.
- **Hecho cuando:** la sesión 5 está ingerida y activada.
- **Estado:** HECHA (`trabajo/activar-sesion-05`, `stable/F38e-activar-sesion-05`;
  `trabajo/activar-sesion-05-motor`, `stable/F38f-activar-sesion-05-motor`;
  `trabajo/recorrida-construccion`, `stable/F38g-recorrida-construccion`: la corrida que cuenta por ADR-0070 §3
  dio «no» -cobertura 3,5 %, precisión 13,2 %- y las dos listas para la sesión 6 están en
  RECORRIDA-CONSTRUCCION.md §3 y §4).

### R4.2 · Preparar y celebrar la sesión 6
- **Refs:** NA:F · ID:A-35 · ID:A-44 · ID:A-13 · ID:A-43 · ID:A-46 · ID:A-48 · ID:A-49 ·
  ID:A-50 · ID:A-53 · ID:ADR-0083 · ID:ADR-0084 · ID:RN-007
- **Qué es:** la lista de ACTIVAR-SESION-05.md §3: la magnitud de A-44 primero y su reloj; la
  mecha de A-35; A-13; A-53; A-43; A-49/A-48; A-50; ADR-0083; S-16; S-19 frente a S-24; S-20;
  S-14 con las 34 sesiones de P6 de la re-corrida (RECORRIDA-CONSTRUCCION.md §4; 77 llenadas) y
  el dibujo 3 de S-15 con las 259 entradas llenadas con menos de dos zonas de control (§3; 149
  con cero, 110 con una), sin las marcadas E; y S-11 «en parte» (la toma de la mañana
  con el MISMO sesgo en la tarde; A-46 sigue RESUELTA). Y lo que deja
  `trabajo/activar-sesion-05-motor` (ACTIVAR-SESION-05-MOTOR.md §2): A-35, si la mecha que mueve
  el nivel es solo la de la contraria o también la de una vela posterior, y lo mismo en un bajo
  (hoy `cualquier_mecha`, lectura del consultor, ADR-0084); las mechas de una vela sin cuerpo en
  M1 (ADR-0085 §3); en M15, si una vela sin cuerpo entre la racha y la contraria corta la racha;
  la condición de `ev-v15-004037-a2ab3980` (romper cerrando por debajo, flujo bajista; no
  aplicada); S-15 con dos dibujos en M1, cada uno con el marco escrito: el dibujo 2 («Después de
  la toma, el primer retroceso tiene alternancia; aparece un punto nuevo y su retroceso está
  limpio. ¿Entras en este segundo? (a) sí; (b) no; (c) otra, ¿cuál?») y el dibujo 3 («La orden
  ya está puesta en el primer punto tras la toma y se llena con la primera vela verde del
  retroceso, antes de que haya alternancia. ¿Esa entrada vale? (a) sí; (b) no, había que esperar
  al punto siguiente; (c) otra, ¿cuál?»); S-19 frente a S-24 (la vela de 1 o 2 puntos sigue
  siendo de su color); y A-50 con sus dos dibujos (hoy `caja_entera`, lectura del consultor).
  Y lo que añade `trabajo/barrido-sesion-6` (BARRIDO-SESION-6.md §1): «el nivel se congela al
  tomarse» (ADR-0084:41-48, decisión del consultor con efecto visible), dentro de la pregunta de
  A-35; de las 34 sesiones de S-14 salen las 3 marcadas E y la del 1 de abril (quedan 30; se
  enseñan 6, con 2 de reserva). Hoja de preguntas: docs/sesion-6/PREGUNTAS.md
  (trabajo/barrido-sesion-6); los gráficos de S-14, con `scripts/graficos_sesion.py`, fuera del
  repo. Los gráficos de S-14 siguen valiendo con el bróker corregido (RESPALDO-M1.md §4.3).
- **Depende de:** nada (la re-corrida está hecha, R4.1).
- **Quién:** la sesión prepara la hoja con el consultor; Aleks celebra la sesión con el trader.
- **Hecho cuando:** la sesión 6 está ingerida y activada.
- **Estado:** la sesión 6 se celebró el 2026-11-04 (v17) y está ingerida (SESION-06-EXTRACCION.md, stable/F38m-sesion-06);
  de los gráficos 1 a 6 solo se contestó el 1; el 2 quedó a medias y del 3 al 6 no se hicieron. Activada en spec (`stable/F38n-activar-sesion-06`) y en el motor en lo que cuadró
  (`stable/F38o-activar-sesion-06-motor`, ACTIVAR-SESION-06-MOTOR.md): S-2 y S-4 en el motor y
  A-44 RESUELTA; S-22 y S-19 van a la sesión 7 (R4.3).

### R4.3 · Preparar, celebrar y activar la sesión 7 (en dos días, 7a y 7b)
- **Refs:** ID:A-13 · ID:A-35 · ID:A-43 · ID:A-44 · ID:A-46 · ID:A-48 · ID:A-53 · ID:A-20 · ID:ADR-0083 · ID:ADR-0064 · ID:RN-009 · ID:A-58 · ID:ADR-0098
- **Qué es:** con el método de ADR-0093 (RUMBO §1): como mucho seis preguntas técnicas por día y un bloque de días con las láminas de R4.5. Preparada en `trabajo/preparacion-sesion-7` (PREPARACION-SESION-7.md), con el reparto que aprobó el consultor el 2026-11-11: 7a (sesion-07), el rango de H4, el break even (A-13), las zonas de control del esquema (RN-009), A-35, cuándo se coloca la orden (ADR-0064) y las entradas válidas que deja sin tomar (F7 #10), más el bloque de días (docs/sesion-7/PREGUNTAS-7A.md); 7b (sesion-08), revisada el 2026-11-18 con lo que dejó la 7a (LAMINAS-7B.md): la mecha que vuelve en M15 (A-35), las zonas de control y el margen del break even (RN-009 y A-13), dónde pone el 0 de la caja (A-48), el rango de 4 horas después de una ruptura (A-58), S-22 y S-19, más el bloque de días y, al final, la tarde del 10 de julio (docs/sesion-7/PREGUNTAS-7B.md; la reentrada, A-53 y A-43, entre las que no caben). Las láminas de la 7b las generó trabajo/laminas-sesion-7b, con el motor de la activación de la 7a. El pivote, pre-registrado en docs/plan/PIVOTES-SESION-7.yaml (ADR-0093 §6). El pivote (decisión de Aleks del 2026-11-19): si en la corrida de (3) la cuenta por mes de julio acaba SUSPENDIDA o deja de llenar por un freno de la cuenta antes del 17, se aplica la contingencia de ADR-0093 §6 sin retocarla: se lee la corrida diaria de contexto, contra los mismos mínimos, y no se mezclan parejas de las dos corridas. El informe da las dos corridas y, como dato sin umbral, en qué sesión se frena la cuenta por mes y con qué saldo. La sesión siguiente a la 7b sigue R4.6.
- **Depende de:** R4.4 y R4.5.
- **Quién:** la sesión prepara con el consultor; Aleks celebra los dos días con el trader; el consultor propone los números del pivote y Aleks los aprueba.
- **Hecho cuando:** 7a y 7b ingeridas y activadas, y el pivote leído en la re-corrida siguiente. La deuda del panel de FTMO la paga la activación de 7b; A-16 sigue ABIERTA con la regla de ADR-0092 §9 (ADR-0096).
- **Estado:** HECHA (la 7a, ACTIVAR-SESION-07.md; la 7b, ACTIVAR-SESION-08.md; el pivote, leído en la corrida (3), RECORRIDA-CONSTRUCCION-3.md §3: la cuenta por mes de julio deja de llenar por RN-032 desde el 2026-07-10, así que se lee la diaria por la contingencia, con 19 parejas de julio y 40 de más: «una sesión más»; la meta de ADR-0098, en la misma corrida: salida C, que manda sobre el pivote).

### R4.4 · Trazas del motor y ablación por regla
- **Refs:** ID:ADR-0092 · ID:ADR-0064 · ID:ADR-0066
- **Qué es:** lo de RUMBO-2026-11.md §2: el registro por día y sesión de las tomas de M15, los
  escenarios (ADR-0066), las zonas y los puntos, la orden de cada uno y la regla que fija cada
  prohibición, y un diagnóstico etiquetado del arnés que apaga una regla a la vez. Primeros días:
  04-13, 07-14 y 07-02 (RECORRIDA-CONSTRUCCION-2.md §8, pendiente con dueño).
- **Depende de:** R3.9.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el diagnóstico etiquetado da, por regla, qué parejas y qué operaciones de más
  cambian al apagarla, y el registro por día trae tomas, escenarios, zonas y la regla de cada
  prohibición.
- **Estado:** HECHA (`trabajo/trazas-ablacion`; TRAZAS-ABLACION.md): `motor decisiones` da la
  bitácora por día y sesión (con el gate de cada prohibición apuntado en el intérprete, solo como
  registro) y la ablación de las 32 VIGENTE; la base repite la línea base con un diff de 0 bytes y
  el control da delta cero. Las clases de 04-13, 07-02, 07-03 y 07-14, las de la PARADA final.

### R4.5 · Las láminas del bot
- **Refs:** ID:ADR-0092
- **Qué es:** lo de RUMBO §3: por cada día del bloque de la sesión, la lámina de lo que hizo el bot con su sustentación (la bitácora de `motor decisiones`: toma de M15, escenario, zona, punto y orden), recortada al instante de decidir y sin resultados, con las líneas de M15 de la sesión (lo pide la clase de 07-03 de TRAZAS-ABLACION.md). La clave lámina-día no entra al repo.
- **Depende de:** R4.4.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** la herramienta y las láminas de las sesiones candidatas de la 7a, revisadas por el consultor; las de los días que elija la preparación se generan allí con la herramienta.
- **Estado:** HECHA (trabajo/laminas, LAMINAS.md). Sus frases de causa, corregidas antes de grabar la 7a: la de cada gate sale de la rama que dispara (trabajo/laminas-motivos, LAMINAS-MOTIVOS.md).

### R4.6 · El ciclo de afinado por días
- **Refs:** NA:F · ID:ADR-0093 · ID:ADR-0098
- **Qué es:** acuerdo de Aleks y el consultor (2026-11-19) para las sesiones siguientes a la 7b. Cada vuelta: (1) correr julio y clasificar las diferencias; (2) elegir de seis a ocho sesiones para el bloque de días por la compuerta de ADR-0093 §3 y por la pregunta a la que sirven, nunca por cómo le fue al bot, con dos o tres preguntas técnicas como mucho; (3) el trader opera la sesión entera, ve las láminas y corrige, y a cada corrección se le pregunta «¿siempre, solo aquí o de qué depende?»; (4) la extracción clasifica cada corrección en regla general, ejemplo o contradicción con lo fijado; (5) solo se activan las reglas generales, cada una con su test que rompe y su efecto medido en julio; (6) una fila en el Marcador. El material de construcción no es el límite: casi todos sus días dev pasan la compuerta (PREPARACION-SESION-7.md, la compuerta contada). Una sesión del bloque de días solo cuenta como vuelta si Aleks está presente de principio a fin y hace la pregunta de cada corrección; si no puede estar, se cambia el día. Las láminas las enseña Aleks desde su pantalla; nunca se le pasa al trader la carpeta ni el ZIP (SESION-08-EXTRACCION.md §13). Las preguntas técnicas que dejó la 7b: A-53, A-43, la reentrada de ADR-0083 D1 (con RN-019), B-10 y A-59 (ACTIVAR-SESION-08.md, "Para la sesión siguiente"); y, como adición, A-48 y A-58 (vienen de R4.3). A-35, A-43, A-48 y A-58, activadas en lo que contestó el trader el 2026-12-01 y el 2026-12-02 (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta por sus palabras, y ninguna sale de la lista. A-43, solo por la retoma, junto con A-35 (hipótesis del consultor: lo de antes de las 7 fue una mecha y no una toma, así que pueden ser la misma duda), sobre las sesiones 2026-07-07 y 2026-07-13 de 07 a 11, que con no_cuenta pierden su pareja (contradicción entre lo dicho y lo hecho); en la preparación se mira en el vídeo de julio, por instantes localizados por la voz, qué hizo el precio antes de las 7 y qué tomó él. A-58, sobre una H4 real, con 07:28 del vídeo como «Lo que nos has dicho». A-48, reformulada sobre una lámina con la zona de control completamente validada.
- **Depende de:** R4.3 (la 7b activada y el pivote leído); para grabar, un ADR que reabra el EURUSD (ADR-0102, punto 3).
- **Quién:** el consultor prepara cada sesión; Aleks la dirige; la sesión ingiere y activa.
- **Hecho cuando:** julio cumple los dos mínimos del pivote (ADR-0093 §6), o la lectura del pivote cambia el objetivo, o la lectura de ADR-0098 cambia el objetivo.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1): la sesión 9 no se graba, y reabrirla pide un ADR. Hasta el 2026-12-21: método acordado; la sesión 9, preparada en `trabajo/preparacion-sesion-9` (PREPARACION-SESION-9.md; docs/sesion-9/PREGUNTAS.md), con la lista para clasificar sin R (anexos/PREPARACION-SESION-9/lista-para-clasificar-9.txt) y sus láminas, fuera del repo; no se graba hasta que cierre R4.7 (salida C de ADR-0098 §3).

### R4.7 · La salida C de ADR-0098: los costes y la premisa, antes de seguir
- **Refs:** ID:ADR-0098 · ID:ADR-0099 · ID:ADR-0100 · ID:ADR-0102 · ID:A-16 · F:F17
- **Qué es:** lo que ADR-0098 §3 C pide antes de seguir, porque el techo del trader no gana con nuestros costes (RECORRIDA-CONSTRUCCION-3.md §4): F17 en una prueba gratuita nueva de FTMO (deslizamiento y spread reales; A.5); revisar el sesgo del material sin vídeo (S-14; la parte de julio no la resuelve el ASR, VAD-JULIO.md, y la decide este ADR) y la otra serie de precios (A-16); y que Aleks contraste la premisa con el trader, con sus resultados reales, sin enseñarle ninguna cifra de la medida. La auditoría profunda (solo lectura, sin rama; AUDITORIA-PROFUNDA-2026-11.md, que partió de AUDITORIA-2026-11-21.md) se centró en la premisa: de dónde sale la diferencia entre el techo y lo que el trader dice ganar. ADR-0099 decide medir primero tres cosas: el puente del techo pieza a pieza (R4.8, HECHA), F17 rediseñado (ADR-0099 §5; A.5) y el contraste de la premisa con el trader (ADR-0099 §6) (hecho, CONTRASTE-TRADER.md: lo dicho y lo pedido entran sin `fb-`; lo que se le enseñó, sin determinar). ADR-0100: la premisa se mide con el backtest del trader con costes y dos diagnósticos, con la lectura escrita antes (R4.9, HECHA; R4.10). Hasta el ADR no se graba ninguna sesión de fidelidad.
- **Depende de:** una prueba gratuita de FTMO viva para F17 (A.5).
- **Quién:** Aleks (la prueba, el contraste con el trader y el ADR); el consultor (la auditoría y la propuesta del ADR); la sesión (F17, con el encargo del consultor).
- **Hecho cuando:** el ADR de Aleks que acota ADR-0099 §7 decide, con lo que salga, si se sigue y cómo (ADR-0098 §3 C).
- **Estado:** HECHA (`trabajo/adr-premisa-nasdaq`, `stable/F40p-adr-premisa-nasdaq`; ADR-PREMISA-NASDAQ.md): ADR-0102 elige cambiar de objetivo y poner a prueba la premisa en NAS100 (R4.11). Se cierra sin el deslizamiento de F17, que queda sin vía decidida (ADR-0102, punto 8), y sin la lectura del backtest en EURUSD, que no llegará (punto 3). Hasta el 2026-12-11, F17: el historial, corrido (F17-CORRIDA-HISTORIAL.md: los cuatro meses CUBREN; la regla del puente, por mes, en su PARADA final); el grabador, en marcha (la 1.1, sin el bucle del 2026-12-07, desde el 2026-12-08: GRABADOR-SIN-BUCLE.md).

### R4.8 · El puente del techo pieza a pieza (ADR-0099)
- **Refs:** ID:ADR-0099 · ID:ADR-0098
- **Qué es:** el techo de ADR-0098 §1 con una pieza cambiada cada vez, sobre los días dev de construcción, con la lista cerrada de dieciséis variantes y las lecturas pre-registradas en docs/plan/PUENTE-TECHO.yaml (ADR-0099 §2-§3). Diagnóstico de construcción: ninguna cifra cambia un valor (ADR-0092 §6, recuadro de ADR-0099).
- **Depende de:** nada (el pre-registro de ADR-0099).
- **Quién:** la sesión, con el encargo del consultor; lee el consultor.
- **Hecho cuando:** las dieciséis variantes medidas, con su lectura y el cierre del puente.
- **Estado:** HECHA (trabajo/puente-techo, PUENTE-TECHO.md): lectura del puente «solo_juntas» (ninguna suelta deja de dar no_gana; todo_junto, no_concluyente); el cierre cierra con V1 y V2.

### R4.9 · El diagnóstico de la premisa (ADR-0100 §5-§6)
- **Refs:** ID:ADR-0100 · ID:ADR-0099
- **Qué es:** sobre los días dev de construcción, el registro del trader frente a la réplica (la variante todo_junto del puente), mes por mes, con el retroceso de sus ganadoras, y el techo con lote fijo (base y todo_junto), con las lecturas pre-registradas en docs/plan/PREMISA-COSTES.yaml. Diagnóstico de construcción: ninguna cifra cambia un valor (ADR-0092 §6, recuadro de ADR-0100).
- **Depende de:** nada (el pre-registro de ADR-0100).
- **Quién:** la sesión, con el encargo del consultor; lee el consultor.
- **Hecho cuando:** las dos medidas, con sus lecturas.
- **Estado:** HECHA (trabajo/diagnostico-premisa, DIAGNOSTICO-PREMISA.md): la lectura de §5, «enero_y_julio_peores_tambien_para_el»; todo_junto con lote fijo sobre los cuatro meses, «no_concluyente».

### R4.10 · El backtest del trader con costes (ADR-0100 §2-§4)
- **Refs:** ID:ADR-0100 · NA:F
- **Qué es:** dos meses de 2024 que el trader no haya operado nunca en backtest, en su plataforma con spread de 0,2 pips y comisión de 5 USD por lote de ida y vuelta, grabados y con el libro completo; medido por riesgo y con lote fijo, con la lectura de ADR-0100 §4 escrita antes (docs/plan/PREMISA-COSTES.yaml). Material de construcción para la premisa (ADR-0100 §2); entra SIN ABRIR y fuera del repo hasta su rama.
- **Depende de:** que el trader lo haga y Aleks lo traiga.
- **Quién:** el trader lo hace, Aleks lo trae SIN ABRIR y la sesión lo mide en su propia rama, con el encargo del consultor.
- **Hecho cuando:** su lectura de ADR-0100 §4, escrita.
- **Estado:** CERRADA SIN MEDIR por ADR-0102, punto 3: julio de 2024 en EURUSD no se hace, enero de 2024 no se mide solo y ya no se le pide al trader la grabación de enero; su «Hecho cuando» no llegará. Hasta el 2026-12-21: enero de 2024 entrado sin medir (`trabajo/entrada-enero-2024`, ENTRADA-ENERO-2024.md: guardia, velas, huso Europe/Madrid, declaración en libros.yaml y vistos.yaml, y lo de «Cuándo vale» que sale del libro); julio de 2024, pendiente, y con él §3 y §4 sobre los dos meses (ADR-0100 §2, recuadro del 2026-11-28), que tiene que pasar la pestaña de cada libro desde lo declarado. Enero cuenta del 2 al 29 (el trader paró el 29; no se le piden el 30 ni el 31), y la rama del vídeo de enero y la de julio excluyen las siete capturas de Analytics que mandó el trader. El vídeo de enero (v22) está registrado sin voz (`trabajo/video-enero-2024`, VIDEO-ENERO-2024.md); los días, las operaciones y las condiciones de enero se comprueban con el vídeo de voz del trader, de alrededor de una hora sobre la grabación original, que entra por `trabajo/voz-enero-2024` (ADR-0100 §2, recuadro del 2026-11-30); julio de 2024 se graba con voz en directo. Con v23 (`trabajo/voz-enero-2024`, VOZ-ENERO-2024.md): v22 va del 3 al 26 de enero, hasta las 11:57; de las 93 filas del libro, 26 aparecen, 8 fallan y 59 quedan sin comprobar. «Cuándo vale» de enero, no comprobado: Aleks pide al trader la grabación del 2, de la tarde del 26 y del 29 si existe, un segundo vídeo de voz sobre lo que v23 no comenta, la configuración de la sesión y qué marca el aspa; la lectura definitiva, en la rama de julio, antes de §3. El 2026-12-01 (`trabajo/respuestas-trader-2026-12-01`, RESPUESTAS-TRADER-2026-12-01.md) el trader contestó lo pedido: confirmó por escrito que nunca operó enero ni julio de 2024; dio por hechas las 7 filas preguntadas; mandó la configuración (OANDA, 0,2 y 5, sin el riesgo) y contestó qué marca el aspa. El segundo vídeo de voz, retirado (Aleks, 2026-11-30); una grabación nueva de enero entra sin abrir, no es evidencia ni cambia el libro ni el «Cuándo vale», y si es una sesión nueva sobre días ya operados no se mide; julio de 2024, con voz en directo. El recuadro de enero, escrito (`trabajo/preparacion-julio-2024`, PREPARACION-JULIO-2024.md): enero se mide entero con sus dos reglas y su «Cuándo vale» queda NO COMPROBADO por el recuadro del 2026-12-06 de ADR-0100 §2, que sustituye a «la lectura definitiva, en la rama de julio»; el spread que no se ve, de las dos formas (ADR-0101); el criterio, MEDIDA-COSTES-2024.yaml, y el comando, scripts/medir_premisa_costes.py, sin ejecutar sobre ningún libro. Falta la rama de entrada de julio.

### R4.11 · El backtest del trader en NAS100 (ADR-0102)
- **Refs:** NA:F · ID:ADR-0102 · ID:ADR-0103 · ID:ADR-0104 · ID:ADR-0105
- **Qué es:** cuatro meses de 2024 en NAS100, julio, abril, agosto y enero, que se piden siempre y en ese orden (ADR-0103), operados por el trader en su plataforma con costes; se leen juntos, una sola vez, con docs/plan/PREMISA-NASDAQ.yaml, y a los dos meses un freno dice solo «para» o «sigue». El trader va a trazar la caja en M3 (dato de Aleks, 2026-12-21). Entra SIN ABRIR y fuera del repo hasta su rama.
- **Depende de:** por escrito, que no operó ni recorrió antes el mes, y su operativa (temporalidades, horario y si cierra en el día); y que Aleks traiga el libro y el vídeo.
- **Quién:** el trader lo hace, Aleks lo trae sin abrir, la sesión lo mide con el encargo del consultor.
- **Hecho cuando:** su lectura, escrita.
- **Estado:** ABIERTA; HECHOS el comando de la medida (`trabajo/comando-premisa-nasdaq`), la guardia, que bloquea si falla y distingue los libros de NAS100 (`trabajo/guardia-bloquea`), la enmienda del criterio (`trabajo/enmienda-premisa-nasdaq`), el huso con que se lee el libro y las comprobaciones con velas (`trabajo/huso-libro-nas100`), y los conectores cerrados a las sesiones y cómo se lee un precio con ruido en los decimales (`trabajo/conectores-y-decimales`). HECHA también la cuarta enmienda del criterio, con las respuestas de Aleks y sus frases (`trabajo/enmienda-respuestas-nasdaq`, ADR-0105). Después, el programa que compara el vídeo con el libro, los costes de US100.cash y la rama de entrada de julio, cuando estén el libro, el vídeo y el escrito de la entrega. Esa rama añade 2024-07 a `MESES_LEGIBLES_NAS100`, no a `MESES_DE_DESARROLLO`, y cambia en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`.

## R5 · Fidelidad

### R5.1 · Las condiciones previas de F26
- **Refs:** NA:G · F:F26 · ID:A-16 · ID:A-56 · ID:ADR-0021 · ID:ADR-0033 · ID:ADR-0096
- **Qué es:** PREREGISTRO.md relleno (HECHO en `trabajo/preregistro`, ADR-0096: la rentabilidad
  fijada, el procedimiento del hash, F26 diagnóstico sobre el mes limpio con la regla de las 36
  unidades; el conjunto medido por tramo; los dos días de la sesión 1 fuera; A-56 no puntúa; A-16
  ABIERTA con la regla de ADR-0092 §9). La puerta abre una sola partición por pregunta (HECHO en
  `trabajo/kappa-una-particion`: la línea de la pregunta la escribe, y quien llama la nombra).
  Sin sus tres huecos (HECHO en `trabajo/puerta-antes-de-f26`: `gastar_pregunta` y el id
  repetido, kappa antes de gastar, `leer_fichero` sin fallback).
  Queda: pedir febrero de 2026 con vídeo y voz.
- **Depende de:** nada para lo que queda; F26 depende además de febrero y de R5.2.
- **Quién:** el consultor decide; Aleks pide febrero y autoriza la apertura (ADR-0021 §3); la
  sesión ejecuta.
- **Hecho cuando:** febrero de 2026, con vídeo y voz, pedido al trader.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.2 · Mayo
- **Refs:** ID:ADR-0070 · ID:ADR-0043
- **Qué es:** medir mayo, el conjunto de medida de ADR-0043, cuando la corrida de R3 llegue al
  umbral (ADR-0070).
- **Depende de:** la corrida que cuenta (R3.10; ADR-0070 §3) con un "sí", y el ADR propio de la
  rama de medida (ADR-0070 §6). El sello del respaldo M1 (R3.6), el método (R3.7, ADR-0092)
  y la cuenta por mes (R3.8) están HECHOS.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** la medida de mayo está en su informe.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.3 · Marzo
- **Refs:** ID:ADR-0046 · ID:ADR-0072
- **Qué es:** la entrada de marzo por el camino de fidelidad (`docs/runbooks/ENTRADA-MARZO.md`):
  marzo en `vistos.yaml` (lo que queda del paso 0 de `docs/runbooks/ENTRADA-MARZO.md`; la
  confirmación escrita del trader llegó el 2026-10-25, A.3); la columna de fechas por Aleks (paso a); sorteo; huso por velas;
  `libros.yaml` (paso 0 y paso d); ingesta de los `fidelidad-dev`.
- **Depende de:** la lectura de Aleks (la confirmación del trader ya está: A.3, HECHA).
- **Quién:** Aleks (fechas, confirmación); la sesión (cada paso, con sus PARADAS).
- **Hecho cuando:** marzo está sorteado, declarado e ingerido en sus días `dev`.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.4 · Diciembre de 2025
- **Refs:** NA:I · NA:N
- **Qué es:** el backtest de diciembre (sin vídeo), sin abrir; antes, renovar hacia atrás el
  calendario de cierres (hecho en `trabajo/renovar-cierres-2026-11-26`: cubre desde el 2025-01-09,
  RENOVAR-CIERRES-2025.md) y que el consultor decida si es
  construcción o reservado; si diciembre va a construcción, antes la salida de
  meses_reservados.yaml con su ADR (hoy no existe).
- **Depende de:** R2.2 (HECHA) y R2.1 (HECHA) y R1.1.
- **Quién:** el consultor decide; Aleks lee la columna de fechas (ADR-0072); la sesión ejecuta.
- **Hecho cuando:** diciembre está ingerido o declarado reservado.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.5 · Medir fidelidad, y la ventaja
- **Refs:** F:F26 · F:F27
- **Qué es:** F26 (fidelidad contra el trader sobre lo reservado) y F27 (sensibilidad y ventaja).
- **Depende de:** R5.1, R5.2 y R5.3.
- **Quién:** la sesión; la autorización de abrir, Aleks.
- **Hecho cuando:** F26 y F27 tienen informe con su cifra contra el umbral pre-registrado.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.6 · La rentabilidad, la puerta para operar en vivo
- **Refs:** NA:G · NA:N · HER:7 · HER:9 · F:F17 · ID:ADR-0092 · F:F27
- **Qué es:** la medida de rentabilidad de ADR-0092 §3, UNA vez, sobre junio a noviembre de
  2025 (y su extensión, de uno en uno y solo si N no llega), en la fase fondeada y con la cuenta
  arrastrada, por su propia rama con su ADR y su comando (ADR-0070 punto 6: hoy no existe).
  Antes: la spec sellada en PREREGISTRO (G); el calendario de cierres renovado hacia atrás hasta
  enero de 2025 (hecho hasta el 2025-01-09 en `trabajo/renovar-cierres-2026-11-26`: del 1 al 8
  de enero, sin fuente de FTMO en lo buscado, que se le pregunta antes de correr esta medida; NA:N,
  condición 1, leída como NA:I por ADR-0092 §5); las velas M1 y los ticks de esos meses, bajados y declarados
  según los heredados 7 y 9; el riesgo del spread supuesto por la hora de pared (docs/state/DEUDA.md)
  en noviembre y en la extensión de invierno; y la construcción en el umbral de ADR-0070. La
  puerta no da «pasa» antes de F17 (el deslizamiento, heredado 10).
- **Depende de:** R5.1 (G) y la re-corrida que cuenta, con su línea «habilita medir» en sí (ADR-0070 punto 5; ADR-0092 §5).
- **Quién:** la sesión, con el encargo del consultor; la decisión de operar, Aleks (F35).
- **Hecho cuando:** la medida está en su informe con el veredicto de ADR-0092 §3 y §4.
- **Estado:** CONGELADA por ADR-0102, punto 3 (EURUSD en M1); los meses reservados siguen reservados.

### R5.7 · El techo del trader y el R de las parejas (ADR-0098)
- **Refs:** ID:ADR-0092 · ID:ADR-0098
- **Qué es:** lo de RUMBO §5, sustituido por la medida de ADR-0098, que la pre-registra con
  cuatro salidas antes de correr: el techo del trader (sus operaciones repetidas con el bróker,
  la cuenta y la gestión del bot) y el R de las parejas de la corrida (3), sin abrir la columna de
  resultado del libro. Decide el método y el objetivo, nunca un parámetro (recuadro de ADR-0092 §6).
- **Depende de:** R3.10 (HECHA).
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** la salida de ADR-0098 está en un informe.
- **Estado:** HECHA (`trabajo/recorrida-construccion-3`; RECORRIDA-CONSTRUCCION-3.md §4): el
  control reproduce 235 de 235 posiciones; el techo no gana (esperanza -0,239 R en 191, percentil
  95 -0,026); las parejas, ni una cosa ni otra (29); **salida C**.
## R6a · La capa de MT5 que no decide operaciones (ADR-0082)

Va en paralelo a R2-R5, en los huecos de espera (del trader, de FTMO, de la demo), sin quitarle
turno a F. La capa vive en el EA de MQL5, solo en DEMO hasta F35, y nunca decide una operación: si
una pieza lee un hecho o un parámetro de la estrategia, espera a F26 (ADR-0082 D3). Cada pieza que
porta código de Python se prueba contra los mismos casos que sus tests.

### R6a.1 · Conexión, reloj del servidor, sesiones del símbolo y journal
- **Refs:** ID:ADR-0082 · F:F31 · F:F33 · F:F17 · ID:A-28
- **Qué es:** el EA que se conecta y se niega fuera de una cuenta DEMO (como
  `tools/mql5/MedirDemoFTMO.mq5`); lee el desfase del reloj del servidor (no decide A-28); lee las
  sesiones del símbolo con `SymbolInfoSessionTrade` (condición 2 de `RENOVAR-CIERRES.md`);
  lee y registra `ACCOUNT_MARGIN_MODE` al arrancar, sin abortar, y lo compara R6a.7 (MASTER_PLAN
  §H; ADR-0082 §10, recuadro del 2026-10-19); y fija el formato del journal, uno
  solo y versionado, pensando en F34. Su fase 0 mide cómo se compila y se prueba en MT5, con
  PARADA (ADR-0082 D7).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor: compila y ejecuta las pruebas en la máquina
  de Aleks (`src/botsito/mql5bridge/compilar.py`); Aleks pone el EA en la demo.
- **Hecho cuando:** el EA conecta en la demo, escribe el journal con el desfase y las sesiones del
  símbolo, y se niega fuera de una demo; esto último lo prueban las pruebas estáticas de la CI y
  las dinámicas del script de pruebas, porque no se ejecuta en una cuenta real.
- **Estado:** HECHA (`trabajo/ea-conexion`, `stable/F37x-ea-conexion`; EA-CONEXION.md): el EA
  `mql5/Experts/Botsito.mq5`, el journal v1 (`mql5/JOURNAL.md`) con su validador y su golden, y
  la corrida del 2026-10-21 en la demo con el journal congelado en los anexos.

### R6a.2 · Parámetros, perfil y calendario generados
- **Refs:** ID:ADR-0082 · F:F28 · ID:ADR-0068
- **Qué es:** los parámetros de firma, bróker, instrumento y ejecución, el perfil de cuenta y el
  calendario de cierres, generados desde el repo para el EA, con su propio hash en el journal; ni
  una cifra a mano (ADR-0082 D5). La parte de estrategia de F28 espera a F26.
  `LATIDO_SEG` y `TOPE_SESIONES` no se generan: son cifras del formato del journal, no de la
  cuenta, y cambiarlas es una versión nueva del formato (`mql5/JOURNAL.md`).
- **Depende de:** R6a.1.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** regenerar no da diff y el hash está en el journal.
- **Estado:** HECHA (`trabajo/capa-generada`, `stable/F38z-capa-generada`; CAPA-GENERADA.md):
  `mql5/Include/Botsito/Capa/Generado.mqh`, que da `src/botsito/mql5bridge/generar_capa.py`, y
  el journal v2 con su `capa_hash` en cada línea. El hash en el journal se comprobó con el script
  de pruebas, sin demo (decisión del consultor del 2026-11-12); la corrida en la demo queda para
  R6a.8.

### R6a.3 · Órdenes stop idempotentes y reconstrucción del estado
- **Refs:** ID:ADR-0082 · F:F31 · ID:ADR-0057
- **Qué es:** colocar, modificar y cancelar órdenes stop sin duplicarlas nunca, con sus códigos de
  retorno; y, al arrancar, reconstruir órdenes, posiciones y journal contra la cuenta, con el test
  «reinicio a media jornada» (MASTER_PLAN §H.2; ADR-0082 §5). La reconciliación demo-backtest
  sigue en F34. Su journal registra, con la cotización del instante, qué hace el servidor con una
  pendiente colocada en el nivel exacto (ADR-0057 §2, PROVISIONAL tras las tres ejecuciones de la
  demo; ADR-0090 §5).
- **Depende de:** R6a.1 y R6a.2.
- **Quién:** la sesión, con el encargo del consultor; Aleks ejecuta en la demo.
- **Hecho cuando:** el reinicio a media jornada no duplica nada en la demo.

### R6a.4 · Freno de peticiones y veto de la firma
- **Refs:** ID:ADR-0082 · ID:ADR-0067 · ID:A-54 · ID:RN-029 · ID:RN-030 · ID:RN-031 · F:F31
- **Qué es:** el freno de ADR-0067 portado al EA y el veto de la firma de RN-029, RN-030 y RN-031;
  RN-032 lee parámetros de la estrategia y espera a F26 (ADR-0082 D3). Arregla el docstring de
  `engine/freno.py` (docs/state/DEUDA.md) y nombra la deuda de las citas de relleno de RN-029 a RN-032.
  reloj_dia_riesgo se resuelve con firma_huso_corte, comprobado contra huso_operativa al generar
  (ADR-0053 §4); cómo pasa MQL5 un nombre IANA a instantes lo decide esta rama.
- **Depende de:** R6a.2 y R6a.3.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el freno y el veto portados pasan los mismos casos que sus tests de Python.

### R6a.5 · Veto antes de los cierres de mercado
- **Refs:** ID:ADR-0082 · ID:ADR-0068 · ID:A-55 · NA:N · F:F31
- **Qué es:** el veto de ADR-0068 en el EA, con `cierres_desde_sesiones` y `unir_cierres` portados
  y las sesiones del símbolo que lee R6a.1 unidas al calendario generado.
- **Depende de:** R6a.1 y R6a.2.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** lo portado pasa los mismos casos que sus tests de Python y la demo veta antes de
  un cierre largo.

### R6a.6 · Tope por margen y volumen
- **Refs:** ID:ADR-0082 · ID:ADR-0081 · ID:A-57 · F:F31
- **Qué es:** el EA recibe un lote y lo limita por margen libre y por volumen, o no lo envía,
  según `lote_si_no_cabe` (las dos opciones, con el valor que deje A-57); y el rechazo por margen.
  Con la ejecución 3 de la demo, que mide cuándo comprueba MT5 el margen de una pendiente stop
  (A.1).
- **Depende de:** R6a.2, R6a.3, el script 1.2 de MedirDemoFTMO (HECHO, trabajo/margen-pendiente), la ejecución 3 de la demo (HECHA, ADR-0090 §4: M1-M3 no, M4 sin medir) y la decisión sobre la reserva de margen del bróker simulado (docs/state/DEUDA.md).
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el límite portado pasa los mismos casos que sus tests de Python.

### R6a.7 · Pre-vuelo
- **Refs:** ID:ADR-0082 · F:F33 · ID:A-28
- **Qué es:** antes de operar, el EA compara el hash de lo que recibe (ADR-0082 D5) con el del repo
  en el tag stable vigente, y el hash de la spec solo cuando el EA la lleve (desde F29); el desfase
  del reloj con la tabla, `ACCOUNT_MARGIN_MODE`, y `SymbolInfo`/`AccountInfo` con el perfil; y aborta
  si algo no cuadra (MASTER_PLAN §H y §H.2). Antes de comparar `ACCOUNT_MARGIN_MODE`, el parámetro
  del modo de margen se crea con su fuente, la respuesta de FTMO sobre la cuenta Swing (A.2). El
  desfase se compara con 120 y `us` (ADR-0090 §1), y lee la tasa de margen de las pendientes stop
  (`SymbolInfoMarginRate`), que en la prueba es 0 y la cuenta Swing no garantiza (ADR-0090 §4).
- **Depende de:** R6a.1 a R6a.6 y R6a.8.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** el pre-vuelo aborta en la demo ante cada discrepancia provocada.

### R6a.8 · La rejilla H4 real en el journal
- **Refs:** ID:ADR-0090 · ID:ADR-0027 · F:F33
- **Qué es:** el EA de R6a.1 escribe en el journal de la demo la hora de apertura de las velas H4
  (`iTime`), para medir `anclaje_h4` contra la rejilla real del servidor (ADR-0027 §4; ADR-0090 §2).
  Su journal en la demo es v3: la sesión comprueba que su `capa_hash` es el del `Generado.mqh` del
  commit instalado, y la rama de la lectura, que `mql5/` en ese commit es el del tag
  `stable/F40d-rejilla-h4-servidor` (D7 de `trabajo/rejilla-h4-servidor`; procedimiento en
  `docs/runbooks/DEMO-FTMO.md`). Las aperturas H4 del servidor (V02 de la auditoría «cazador») se
  pueden derivar de la M1 del servidor que exporta F17 (el historial, F17-HISTORIAL.md), pero usar ese
  historial como fuente de una medida pide un ADR que enmiende ADR-0005 y ADR-0024 §4 (ADR-0099 §5).
- **Depende de:** R6a.1 y R6a.2.
- **Quién:** la sesión, con el encargo del consultor; Aleks pone el EA en la demo.
- **Hecho cuando:** el journal trae las aperturas H4 de una semana con un cambio de día y caen a las
  17:00 de Nueva York, o se abre una ambigüedad.
- **Estado:** HECHA (`trabajo/lectura-rejilla-h4`, `stable/F40m-lectura-rejilla-h4`;
  LECTURA-REJILLA-H4.md): la copia de la semana del 2026-12-06 al 2026-12-10 más el día en curso
  (`data/rejilla_h4/copia-20261210-1729/`, fuera de git; sha256 de cada fichero en
  `anexos/LECTURA-REJILLA-H4/lista-de-la-copia.txt`), «COPIA: VALE» a la primera, y el lector
  pre-registrado con `--commit 80b6072e`: VEREDICTO: CASA (26 aperturas, todas inicio de vela; 6 días
  de mercado y 5 inicios de día). `anclaje_h4` no cambia de valor ni de estado. Desde esta rama,
  `mql5/` de main difiere del commit instalado (`80b6072e`) solo en `mql5/JOURNAL.md`, documentación
  que no se compila. Lo que queda de la demo, en `docs/state/DEUDA.md`.

## R6 · Plataforma

### R6.0 · Decisión de arquitectura en vivo
- **Refs:** ID:ADR-0082 · F:F29 · F:F30 · F:F32
- **Qué es:** lo de RUMBO-2026-11.md §4. La decisión la tomó ADR-0082 §4: la capa y el bot final
  son un EA de MQL5; se descarta que Python decida en vivo, por el tope de peticiones (razón retirada por el recuadro del 2026-11-22 de ADR-0082; la decisión sigue). Aleks la
  confirmó el 2026-11-09. Si la revisión de los ingenieros reabre algo, será con un ADR nuevo.
- **Depende de:** nada.
- **Quién:** el consultor escribe el ADR con la medida; Aleks decide.
- **Hecho cuando:** ADR-0082 ACTIVE.
- **Estado:** HECHA (ADR-0082 §4; confirmado por Aleks el 2026-11-09).

### R6.1 · Del modelo a MQL5
- **Refs:** F:F28 · F:F29 · F:F30 · F:F31 · F:F32
- **Qué es:** parámetros y fixtures generados, dominio en MQL5, el harness Python-MQL5, el EA con
  órdenes idempotentes, y la paridad con el Strategy Tester. En F28, lo de prop_firm viajará
  también en risk_hash, y esa rama dice si capa_hash sigue (CAPA-GENERADA.md, B8).
- **Depende de:** F29, F30 y lo de F31-F32 que decide operaciones dependen de la rentabilidad
  pre-registrada de R5.6 (ADR-0092 §7, que movió la puerta de la fidelidad a la rentabilidad;
  ADR-0082, que enmienda MASTER_PLAN §0); lo demás de F31 vive en R6a.
- **Quién:** la sesión, con los encargos del consultor.
- **Hecho cuando:** F32 cerrada con su paridad medida.

## R7 · Demo y sombra

### R7.1 · Demo, reconciliación y decisión
- **Refs:** F:F33 · F:F34 · F:F35 · NA:N
- **Qué es:** el despliegue en la demo, la reconciliación demo-backtest y el memorando de
  decisión; el pre-vuelo va en R6a.7. De F33 ya existen el entorno de la demo, el calendario de
  cierres y el freno.
- **Depende de:** R6.1 y R6a (la lectura de SymbolInfoSessionTrade de la condición 2 de NA:N llega
  en R6a.1 y R6a.5).
- **Quién:** la sesión; el despliegue y la decisión, Aleks.
- **Hecho cuando:** F35 tiene su memorando.

### R7.2 · Otros activos, después de que el bot sea funcional
- **Refs:** F:F35 · ID:ADR-0092
- **Qué es:** idea de Aleks (2026-11-07): con el bot de EURUSD validado y operando, añadir otros
  activos, oro y NASDAQ, en los que el trader ya está entrando. Cada activo con su propia
  fidelidad, su holdout y su puerta de rentabilidad (ADR-0092): no hereda la validación de
  EURUSD. El material del trader de esos mercados, si llega antes, se guarda SIN ABRIR y fuera
  del repo hasta su rama.
- **Depende de:** R7.1 (F35).
- **Quién:** el consultor la planifica cuando F35 esté decidida; Claude Code, por ramas.
- **Hecho cuando:** el primer activo nuevo pasa su propia puerta de rentabilidad.
- **Estado:** idea, sin rama. El NASDAQ se adelanta solo para medir la premisa (ADR-0102, punto 4; R4.11); el oro y todo
  lo demás de esta entrada quedan como están.

### R7.3 · Sombra en diferido (idea, con condición de entrada)
- **Refs:** F:F34 · ID:ADR-0093
- **Qué es:** idea de Aleks (2026-11-19): auditar al bot sobre días recientes. El consultor la deja así: cada pocos días se corre el motor de Python sobre días ya cerrados que nadie ha tocado y se sacan sus láminas y trazas; el trader marca antes el día por su cuenta y después corrige. No es la demo ni sustituye a F34. Hoy no se puede sin una rama propia de riesgo alto y con su ADR: `motor laminas` niega todo día que no sea dev de construcción, `meses_reservados.yaml` reserva los meses por su número, los ticks solo se descargan de construcción y un manifiesto nuevo con el prefijo del kit cambia el universo (heredado 9). Cada día enseñado así queda gastado como material ciego y se declara.
- **Depende de:** que julio cumpla los dos mínimos del pivote (ADR-0093 §6); antes, R4.6 sobre construcción.
- **Quién:** el consultor la planifica cuando se cumpla la condición; Claude Code, por su rama.
- **Hecho cuando:** existe la vía, con su ADR, y se ha hecho la primera vuelta con el trader.
- **Estado:** idea, sin rama; CONGELADA por ADR-0102, punto 3 (EURUSD en M1), y su punto 1 no elige la sombra en diferido.

## Carril: lo de Aleks

### A.1 · Las ejecuciones 2 y 3 de la demo de FTMO
- **Refs:** ID:A-28 · ID:ADR-0090 · F:F17
- **Qué es:** las ejecuciones 2 y 3 de MedirDemoFTMO (A-28, el nivel exacto de ADR-0057, los
  deslizamientos y los swaps); el BE de una venta que salta por el ASK; y, del heredado 10, lo
  que queda: A-28 y F17 (PARCIAL; desde ADR-0099 §5, el historial, el grabador y la medida de las órdenes stop).
  La ejecución 2 está hecha (2026-10-29, script 1.1): desfase del servidor 180 minutos; comisión
  2,50 por lado con 1,00 lote; margen 3720,77 con el ask de la apertura, que cuadra con
  FTMO-P-D1 §3. El script 1.2 (trabajo/margen-pendiente) mide en la 3 el instante en que MT5
  comprueba el margen de una pendiente stop (ADR-0081 §4).
- **Depende de:** la prueba nueva de FTMO del 2026-10-29.
- **Quién:** Aleks ejecuta; los dos CSV los congela una sola rama, tras la ejecución 3, que es la
  que decide A-28 con los dos (EA-CONEXION.md, D6).
- **Hecho cuando:** los dos CSV están congelados y A-28 decidida.
- **Estado:** HECHA (`trabajo/demo-ejecuciones-2-3`, ADR-0090; DEMO-EJECUCIONES-2-3.md): los tres
  CSV congelados, A-28 DECIDIDA, la comisión a 2,50 por lado y ADR-0081 §4 enmendado. Lo que queda
  (el panel, el BE por el ASK y F17) pasa a A.5.

### A.2 · Las preguntas a FTMO
- **Refs:** HER:27 · ID:A-54 · ID:A-55 · ID:ADR-0068 · ID:ADR-0071
- **Qué es:** P-D1 (hedging, volumen máximo, tope sumado; el heredado 37 quedó decidido en
  ADR-0081); lo que queda del
  heredado 27: la «maximum capital allocation rule» y el asterisco de «USD/LOT*»; y lo que FTMO
  no contestó del ticket: la pregunta 6 (A-55, sin respuesta) y las respondidas solo en parte
  (A-54 y A-55; FTMO-REGLAS.md, recuadro del 2026-10-05). La comisión por lado ya está confirmada
  (ADR-0071 §3). Enviado el 2026-11-19 (correo nuevo de Aleks a soporte, que cita el ticket): si
  para las 2.000 peticiones diarias cuentan también las lecturas de datos (cotizaciones, ticks,
  historial, consultas de cuenta, órdenes y posiciones) o solo las peticiones de trading; el caso
  de un programa propio que lee el terminal con la integración oficial de Python una vez por vela
  de M1 cerrada; si se permite que las decisiones las calcule un programa externo en Python que
  envía las órdenes por el terminal; y si los topes de 200 órdenes simultáneas y 2.000 posiciones
  al día valen para Swing en MT5. Respuesta pendiente; si reabre ADR-0082 §4, será con un ADR
  nuevo. FTMO contestó el 2026-11-20 (ticket MVT-CQNXT-065). La respuesta se registra
  parafraseada, nunca literal, en la rama de la activación de la 7b (FTMO-REGLAS.md), con lo que
  decide sobre A-54 y sobre ADR-0082 §4.
- **Depende de:** la respuesta de FTMO.
- **Quién:** Aleks pregunta; la sesión registra la respuesta parafraseada (RESPUESTAS-FTMO).
- **Hecho cuando:** las respuestas están registradas.
- **Estado:** Registrada la respuesta del 2026-11-20 (ticket MVT-CQNXT-065), parafraseada (ACTIVAR-SESION-08.md, FTMO-REGLAS.md): las lecturas no cuentan para las 2.000 peticiones; se permite un programa propio en Python que decide; los límites valen para Swing. Hasta el 2026-12-11, sin respuesta: P-D1, lo del heredado 27 y la pregunta 6 de A-55; de A-54, las rechazadas, las cancelaciones por separado y qué hace el servidor al pasarse. No paga lo que R6a.7 espera sobre el modo de margen. Reabrir ADR-0082 §4 es un ADR nuevo de Aleks. Enviado el 2026-11-26 (hilo nuevo): si la prueba gratuita ejecuta como el Challenge y la cuenta real (P4-08), y si medir con un guion propio, con dos tamaños de lote, es práctica prohibida, hiperactividad o afecta a un Challenge futuro (R13, R16 y R17); FTMO contestó el 2026-11-27 y el 2026-12-02 (ticket MBL-WDWQW-823; parafraseado en ACTIVAR-RESPUESTAS-2026-12-02.md, «Correos de FTMO del 26-nov al 2-dic»): la medida de las órdenes stop no se corre (decisión del 2026-11-27), F17 de solo lectura sigue y R17 queda como riesgo para el ADR de C. Enviado el 2026-12-10 (hilo nuevo, de Aleks a soporte): la pregunta 6 del ticket VDW-DPMWR-965 (A-55); si una petición rechazada cuenta para las 2.000 y qué hace el servidor al pasarse (A-54); el tope de volumen sumado en EURUSD (P-D1, punto 3); qué es la «maximum capital allocation rule» (heredado 27); y si una pendiente stop tampoco reserva margen en el Challenge y en la FTMO Account (ADR-0090 §4). FTMO contestó el 2026-12-11 (ticket BVX-HTJKK-955; parafraseado, leído por el consultor): (1) en Swing se pueden mantener posiciones y pendientes en fin de semana, y una pendiente que se llena en un cierre de mercado no infringe ni hay que cancelarla; lo prohibido es buscar a propósito el beneficio del hueco; (2) las peticiones rechazadas cuentan para las 2.000, y al pasarse el servidor bloquea las siguientes ese día y la cuenta puede quedar pausada; (3) no hay tope de volumen sumado en EURUSD más allá de los 50 lotes por orden; (4) la asignación máxima es de 400.000 USD por trader o por estrategia entre todas las cuentas, antes de escalar; (5) las pendientes stop y limit no reservan margen hasta dispararse, en todas las fases en MT5. Falta llevarlo a A-54, A-55 y FTMO-REGLAS.md en la rama que las toque.

### A.3 · La agenda con el trader
- **Refs:** (la confirmación escrita del paso 0 de `docs/runbooks/ENTRADA-MARZO.md`; lo que queda del paso 0 vive en R5.3)
- **Qué es:** la confirmación escrita del trader sobre marzo (`docs/runbooks/ENTRADA-MARZO.md`, paso 0) y la fecha de la sesión 5.
- **Depende de:** nada.
- **Quién:** Aleks.
- **Hecho cuando:** la confirmación está registrada y la sesión 5 tiene fecha.
- **Estado:** HECHA (2026-10-25). La sesión 5 se grabó en dos días, el 2026-10-23 (v15) y el
  2026-10-25 (v16), con un solo id, `2026-10-23-sesion-05` (SESION-05-EXTRACCION.md). La
  confirmación escrita del trader sobre marzo llegó por WhatsApp el 2026-10-25 a las 13:58 (hora
  de Lima), «Confirmado backtest de marzo», registrada en `fuentes.yaml` («Mensajes del trader») y
  en SESION-05-EXTRACCION.md §3.5. Lo que queda del paso 0 de marzo, marzo en `vistos.yaml`, es de
  R5.3.

### A.4 · La copia de seguridad
- **Refs:** (docs/state/DEUDA.md, «Copia de seguridad de las crudas y los WAV … falta v18 a v23 (entera en HISTORIA, Technical Debt ACORTADA)»)
- **Qué es:** las crudas y los WAV fuera de la máquina: cada sesión nueva se añade tras su ingesta.
- **Depende de:** nada. **Fecha límite: antes de grabar la próxima sesión con el trader.**
- **Quién:** Aleks (el consultor no tiene acceso a su máquina ni a su Drive).
- **Hecho cuando:** v6 a v21 están en Drive con su SHA256SUMS.
- **Estado:** ABIERTA: falta la copia de v18 a v21 (vídeos, audios, crudas, filtradas regeneradas, transcripciones y fotogramas; lista en SESION-08-EXTRACCION.md §9). La fecha límite de antes de la 7b venció sin la de v18 y v19 (auditoría del consultor del 2026-11-21). Desde el 2026-12-24, Aleks va a copiar a su Drive los doce vídeos v6 a v10 y v15 a v21; eso no la cierra, porque faltan lo demás de esta lista y los SHA256SUMS.

## Carril: guardias y deuda

### A.5 · Lo que queda de la demo de FTMO
- **Refs:** NA:A · NA:M · F:F17 · ID:ADR-0099
- **Qué es:** el panel del límite diario, HECHO el 2026-11-07 (medianoche de España; NA:A queda con
  lo opcional de las noticias); el BE de una venta que salta por el ASK (NA:M,
  ADR-0065 §6); y F17 rediseñado (heredado 10; ADR-0099 §5): el historial de ticks del servidor
  de la demo, el grabador de ticks y spread y la medida de las órdenes stop. Las tres partes, en código: el historial (trabajo/f17-historial, F17-HISTORIAL.md), y el grabador y la medida de las órdenes stop (trabajo/f17-ordenes, F17-ORDENES.md). El historial, corrido y leído el 2026-12-04 (trabajo/f17-corrida-historial, F17-CORRIDA-HISTORIAL.md): los cuatro meses de construcción CUBREN; el grabador, en marcha desde ese día en la prueba gratuita, y con la 1.1 desde el 2026-12-08 (trabajo/grabador-sin-bucle, GRABADOR-SIN-BUCLE.md: el 2026-12-07 llenó el disco con un bucle). Las corridas, en pruebas gratuitas y en su rama; la medida pide varias (cuántas, en F17-ORDENES.md) y no se corre: FTMO contestó (A.2) y la medida se dejó el 2026-11-27; el historial y el grabador, de solo lectura, siguen. La salida C de ADR-0098 lo pide antes de seguir (R4.7).
- **Depende de:** una prueba gratuita de FTMO viva. Se puede repetir cuantas veces haga falta, con una sola activa a la vez (ftmo.com/es/ftmo-free-trial, leído por el consultor el 2026-11-09).
- **Quién:** Aleks mira el panel; la sesión, con el encargo del consultor, lo demás.
- **Hecho cuando:** el panel declarado (HECHO el 2026-11-07) y las tres partes de F17 de ADR-0099 §5 hechas (el historial, corrido y leído; el grabador, para lo que no cubra; y la medida de las órdenes stop); M, sin objeto mientras break_even_condicion sea cierre (NA:M).
- **Estado:** ABIERTA. La prueba gratuita en la que corría el grabador terminó el 2026-12-11 (dato de Aleks y del consultor), así que el grabador ya no está en marcha. El deslizamiento de F17 queda sin vía decidida (ADR-0102, punto 8). Una prueba gratuita se desactiva sola si no se abre ninguna operación en 7 días (correo de FTMO del 2026-12-03, leído por el consultor): en la próxima, Aleks solo lee la ficha de US100.cash, sin gráfico y sin abrir ninguna operación (decisión de Aleks del 2026-12-24); si se desactiva a los 7 días, se crea otra cuando haga falta; el grabador y las pruebas de la capa (docs/state/DEUDA.md) esperan a una prueba posterior. En esa prueba se leen también, en la plataforma, el apalancamiento, la comisión y el horario de US100.cash; a FTMO no se le preguntan. NA:A y NA:M, CONGELADAS por ADR-0102, punto 3.

### G.1 · La guardia de Claude Code
- **Refs:** NA:D
- **Qué es:** Las formas raras (D). Y lo que queda de `trabajo/guardia-g1` (GUARDIA-G1.md): que
  `cerrar-rama` diga que, si la rama cambia el `Makefile`, los `make check` en la rama los lanza Aleks
  con «!»; los candidatos en blanco tras `:` y `@` en `candidatos_de_ruta` (§4.5); y que cerrar-rama
  ensaye make check sobre el merge en un clon independiente desechable (git clone, no git worktree:
  este comparte main) antes del merge real. Y los residuos de la guardia con enlaces, que ya pasaban
  en main: un enlace que aparece al recorrer una carpeta del repo fuera de las zonas
  (`grep -R x docs` con `docs/u` como enlace a una copia o a `holdout/1`), un enlace duro
  (`mklink /H`: una copia sin anclaje en su nombre) y un ancestro de la raíz (`C:\`) con un clon
  fuera del repo; residuo aceptado por ahora (GUARDIA-ENLACES.md §8 y §10). Y, desde
  `trabajo/xdist-make-check` (XDIST-MAKE-CHECK.md): añadir `--dist` a `PYTEST_CON_VALOR`; que la
  negativa de un valor suelto proponga la forma con «=»; y que `pico_memoria.py ejecutar --` no deja a
  la guardia analizar los argumentos de pytest. Y, desde `trabajo/guardia-bloquea`
  (GUARDIA-BLOQUEA.md §8), los huecos 3, 5 a 8 y 11 a 13; y lo que dejó fuera
  `trabajo/conectores-y-decimales` (CONECTORES-Y-DECIMALES.md §6), empezando por rehacer cómo sigue la
  guardia los cambios de carpeta, y con el barrido contra la guardia de main convertido en un test; y
  McpTaskCheck (§3 del mismo informe).
- **Depende de:** nada.
- **Quién:** la sesión, en ramas propias.
- **Hecho cuando:** cada una con su test que la rompe a propósito.

### G.2 · Pendientes del consultor y del kit
- **Refs:** NA:N · HER:6 · HER:7 · HER:8 · HER:9
- **Qué es:** la revisión de `ev-v7-001550-82e5cffc` (L); el calendario de cierres por condición (N); y, del Next Action viejo: febrero no
  se toca (6), junio y la guardia (7), el brief de los `dev` de septiembre (8) y re-descargar un mes
  rompe `kit build` (9). Y, desde `trabajo/activar-sesion-04`: `--diagnostico-a47` (A-47 RESUELTA)
  y `--diagnostico-a27` (A-27 DECIDIDA) siguen en la CLI sin deuda que los recoja (`--diagnostico-a21`
  ya salió, ADR-0076), y se retiran en G.1 o en rama propia; dos `make check` de esa rama dieron
  `MemoryError` de `lzma` en `tests/unit/test_ticks.py`, ajenos a la rama: la RAM de la máquina la
  midió `trabajo/xdist-make-check` (16.147 MiB en total; libres, entre 0,8 y 5,0 GiB con la laptop en
  uso), y `pytest-xdist` se midió y NO se adoptó en `make check` (`-n 3` por el pico, 1.057 MiB frente
  a un tope de 1.000; `-n 2` por la duración de C4, 1.220 s frente a un tope de 1.048 s); queda en
  `dev` (G.4). Y, desde
  `trabajo/activar-sesion-04-motor` (ACTIVAR-SESION-04-MOTOR.md §6): el token `ambiguo` del sesgo
  sin productor (ADR-0075); `feedback pending` no admite dos CORRECT vivos sobre una regla (RN-003
  cita `fb-2026-10-04-sesion-04-6e7da456` desde ADR-0080, y salen pendientes los dos
  CORRECT anteriores, `fb-2026-09-29-sesion-03-31fb311f` y `fb-2026-10-04-sesion-04-ca0afae6`,
  BARRIDO-SESION-5.md §1.f); el recuadro que le falta a
  ADR-0044 §1 («doble ruptura = AMBIGUO», enmendado por ADR-0060 §1 y ADR-0075) y su fila del
  índice; y el anexo `docs/validation/anexos/ESCENARIOS-POR-SESION/dia_del_bot.py`, que no corre
  con el código de hoy (`Diagnostico` por posición): no se edita, se reproduce con el código de su
  commit. Y, desde `trabajo/corrida-construccion` (CORRIDA-CONSTRUCCION.md §1.c): que
  `arnes.dias_de_mercado` imprima una línea `LECTURA:` por recuento de los días reservados cuyas
  velas lee para calentar, como `kit check` (ADR-0033 §4); hoy lo cubre HOLDOUT-EXPOSICIONES.
  Y, desde `trabajo/barrido-sesion-5` (BARRIDO-SESION-5.md §1.d y §4): `scripts/hoja_preguntas.py`
  sigue con el encabezado y la regla 2 de la sesión 2, lleva A-24 (DECIDIDA) en su orden, no
  lleva A-50, A-53 ni A-57 y no puede llevar la B de VISOR-CONSTRUCCION.md §3.2 (toca A-46,
  RESUELTA). El paso 6 de «Antes» de `docs/runbooks/SESION-DE-PREGUNTAS.md`, que decía todavía
  «abril o agosto», remite a su regla 2 desde `trabajo/previa-sesion-5` (PREVIA-SESION-5.md §3).
  Y, desde `trabajo/activar-sesion-05-motor` (orden de cierre del 2026-10-27): una comprobación
  que compare las notas de cada registro de feedback con el ítem que cita (segunda rama seguida
  con notas que traen contenido de otros ítems: `trabajo/activar-sesion-05` y
  `trabajo/activar-sesion-05-motor`; ERRORES-RECURRENTES.md, «Patrones que ya se conocen»).
  Y, de la revisión del consultor del 2026-11-19 y de trabajo/recorrida-construccion-3: en las
  láminas, las etiquetas de nivel fuera de escala se pisan en la esquina de «M1 de cerca»; y
  antes_del_dia.py (anexos/RECORRIDA-CONSTRUCCION-2) se rompe al leer como fecha el id de un
  manifiesto (RECORRIDA-CONSTRUCCION-3.md, revisor a4). Y, desde trabajo/activar-respuestas-2026-12-02
  (ACTIVAR-RESPUESTAS-2026-12-02.md §10 y §17): `motor decisiones` no admite
  `--diagnostico-cuenta-diaria`, así que una fila de la corrida de julio con cuenta diaria se
  explica sin bitácora.
- **Depende de:** nada.
- **Quién:** el consultor (L, 6 y la decisión de 7 y 8); la sesión, en ramas propias.
- **Hecho cuando:** cada una sale de PROJECT_STATE con su evidencia.

### G.3 · El perfil de FTMO dice algo que ya no es verdad
- **Refs:** —
- **Qué es:** la descripción de `firma_tamano_posicion_ratio_aviso`
  (`knowledge/cuentas/ftmo-2step-swing-100k.yaml`) dice todavía «PENDIENTE PARA ALEKS con FTMO»;
  FTMO respondió sin cifra (`docs/validation/FTMO-REGLAS.md`, respuesta 10).
- **Depende de:** nada.
- **Quién:** la próxima rama que toque el perfil de FTMO.
- **Hecho cuando:** la descripción dice lo que respondió FTMO.
- **Estado:** HECHA (`trabajo/margen-lote`, `stable/F37s-margen-lote`): la descripción de
  `firma_tamano_posicion_ratio_aviso` dice lo que respondió FTMO (respuesta 10).

### G.4 · Las tareas repetidas que ninguna skill cubre
- **Refs:** —
- **Qué es:** los huecos de ENTORNO-CODE.md §0.c: escribir un ADR nuevo; sacar líneas de
  PROJECT_STATE a HISTORIA con saldo ≤ 0; material escrito del trader al corpus; registrar
  respuestas de FTMO o de Aleks; congelar un CSV de la demo; demostrar un test por mutación;
  comparar reglas con main caso a caso; recuadros de corrección; las notas del consultor para la
  orden de cierre. `pytest-xdist`, medido y NO adoptado en `trabajo/xdist-make-check`
  (XDIST-MAKE-CHECK.md): `-n 3` NO CUMPLE (c) (pico 1.057 MiB, tope 1.000); `-n 2` NO CUMPLE (a)
  (`make check` C3, 989 s, y C4, 1.220 s, tope 1.048 s; picos 902 y 909 MiB), y cumple (b), (c), (d)
  y (e). Queda instalado en `dev` para correr la suite a mano con `uv run pytest -n 2 --dist=loadfile`.
- **Depende de:** R0.2.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** cada hueco tiene skill o se decide que no la necesita.

### G.5 · La cuarentena por condición
- **Refs:** —
- **Qué es:** la línea PRIORITARIA de Technical Debt: diciembre cuenta como libre en `meses_libres`
  con la I sin decidir, y la fecha numérica seguida de coma no se tapa (SESION-05-EXTRACCION.md
  §2.7 y §11, a4).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** los dos casos tienen su test que rompe en main y pasa en la rama, antes de
  ingerir la sesión 6.
- **Estado:** HECHA (`stable/F38h-cuarentena-por-condicion-2`;
  docs/validation/CUARENTENA-POR-CONDICION-2.md: la coma y el punto, por la sonda sobre el código de
  main en un clon, §2.b y §2.e).

### G.6 · `cmp` y `diff` de dos ficheros que no son guiones
- **Refs:** —
- **Qué es:** cmp y diff de dos ficheros que no son guiones se leen como ejecutar
  (ACTIVAR-SESION-06-MOTOR.md §b.3): corregir en la próxima rama de guardia.
- **Depende de:** nada.
- **Quién:** la sesión, en la próxima rama de guardia.
- **Hecho cuando:** su test que la rompe a propósito.
- **Estado:** HECHA (`trabajo/guardia-falsos-positivos`, `stable/F39a-guardia-falsos-positivos`; GUARDIA-FALSOS-POSITIVOS.md): cmp está en NO_EJECUTAN y sus argumentos se miran como una lectura, como los de diff (test_roto_sin_cmp_en_no_ejecutan).

### G.7 · Ids de casos ocultos fuera de su sitio y la guardia de fechas
- **Refs:** —
- **Qué es:** en main hay 32 ids exactos de casos ocultos fuera de knowledge/cases (tests/unit, tests/contract y docs/validation), y uno lo añadió una rama de F39a a F39g (GUARDIAS-HOLDOUT.md §4 y §15). Primero, una rama que los sustituya en los tests sin abrirlos: ids sintéticos o calculados desde la puerta al ejecutarse; los informes cerrados no se reescriben (recuadro o declarados); si alguno quema, lo propone su fase 0 con ADR-0021 §5 y ADR-0041 y lo decide el consultor; con la pregunta del AVISO de knowledge validate (§6). Después, la variante estrecha V2 en su propia rama (§4.3).
- **Depende de:** la ingesta y la activación de la sesión 7b; no adelanta el camino crítico.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** ningún id exacto de un caso oculto fuera de los repartos en tests (medido con la puerta, sin imprimir), y V2 con su test que la rompe a propósito.

### G.8 · La guardia con un corpus enlazado fuera del repo
- **Refs:** —
- **Qué es:** con corpus/ como enlace de unión a otro disco, la guardia resuelve por realpath y deja de aplicar las reglas del material adicional que dependen de la ruta relativa (las imágenes y lo de dentro de las carpetas Backtest de meses sin sortear); y un Read de la carpeta Backtest <mes> en sí no se niega, con o sin enlace (GUARDIAS-HOLDOUT.md §17). Hasta corregirlo, el corpus no sale de Bot v3\corpus. La copia D:\BotsitoCorpus\corpus (550 ficheros del manifiesto, hashes iguales el 2026-11-20) es solo respaldo y nadie la lee. El código está hecho (stable/F39i-guardia-enlaces; GUARDIA-ENLACES.md): la guardia niega el material protegido por la forma textual, la canónica y la estructura, también en copias y clones fuera del repo. Falta que Aleks repita el traslado a D: con la guardia simulada negando las cuatro rutas; entonces la entrada pasa a HECHA en la orden de cierre siguiente.
- **Depende de:** nada. Va antes de volver a mover el corpus al disco D, porque Aleks necesita espacio en C.
- **Quién:** el código, hecho (F39i); el traslado, Aleks (2026-11-29).
- **Hecho cuando:** un test que la rompe a propósito con las dos rutas (la del repo a través del enlace y la resuelta) y la carpeta en sí; y Aleks repite el traslado con la guardia simulada denegando las cuatro.
- **Estado:** HECHA (`stable/F39i-guardia-enlaces` y el traslado del 2026-11-29: docs/validation/anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md, C4, las cuatro denegadas). `Bot v3\corpus` es una unión a `D:\BotsitoCorpus\corpus`; la carpeta vieja está en `D:\corpus_viejo` desde el 2026-11-30 (la movió Aleks) y borrarla espera a la copia en Drive.

### G.9 · Lo que esta rama no pudo hacer con las herramientas de main
- **Refs:** —
- **Qué es:** cuatro cosas de trabajo/contraste-trader (CONTRASTE-TRADER.md §0.2, §0.4 y §6.8). La guardia negó tres medidas legítimas: `ffprobe` sobre un `.ogg` (solo admite contenedores de vídeo), un guion de recuento ciego de la carpeta de trabajo sobre unas transcripciones de fuera del repo, y el `mv` que renombra una captura de «Mensajes del trader» sin abrirla (lo hizo Aleks). En `main` no hay nada que transcriba un audio suelto (`transcribir_sesion.py` exige el vídeo de una sesión): la transcripción de los audios del 2026-11-23 queda fuera del repo, nombrada por su sha256. Y el paso 4 de `knowledge/feedback/README.md` dice «Si trae una respuesta, registro de feedback», cuando debería decir «si trae una respuesta a un objetivo del esquema».
- **Depende de:** nada; no adelanta el camino crítico.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** las tres formas admitidas por la guardia con su test que las rompe a propósito (o descartadas por escrito), un camino de `main` que transcribe un audio suelto con cuarentena, y el README precisado.
- **Estado:** el modo de audio suelto, HECHO (`scripts/transcribir_sesion.py --suelto`, `trabajo/respuestas-trader-2026-12-01`); quedan las tres guardias (`ffprobe` sobre un `.ogg`, el guion de recuento ciego y el `mv` de las capturas), el README de feedback y una cuarta guardia (la D de la PARADA de RESPUESTAS-TRADER-2026-12-01.md, decidida por Aleks): `pdftotext` sobre un PDF que no es código.

### G.10 · La deuda técnica en su fichero
- **Refs:** —
- **Qué es:** la deuda técnica abierta sale de PROJECT_STATE.md a docs/state/DEUDA.md, byte a byte, con sus guardias (tests/unit/test_deuda.py y las rutas de test_project_state_rutas.py), y el cierre, las skills y el auditor dicen dónde vive y cuándo se edita (decisión de Aleks del 2026-12-08, docs/state/README.md).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** PROJECT_STATE.md lleva solo el puntero; DEUDA.md tiene su forma y sus rutas vigiladas; RITUAL, cerrar-rama, entregar-rama, README y CLAUDE.md dicen lo mismo, y fase-cero y el auditor buscan en DEUDA.md.
- **Estado:** HECHA (`trabajo/deuda-a-su-fichero`, `stable/F40j-deuda-a-su-fichero`; DEUDA-A-SU-FICHERO.md).

### G.11 · El cierre escrito
- **Refs:** —
- **Qué es:** lo que los cierres de F40f a F40j hacían sin que estuviera escrito, y la fase 0 que no para: fase-cero da título a la fase 0 que no para y escribe la 0.0; RITUAL y cerrar-rama escriben el PASO 1 de la orden de cierre, el registro y el mensaje final; entregar-rama y el revisor miran de HOLDOUT-EXPOSICIONES solo la fila propia (git diff -U0); CLAUDE.md dice qué puede ir delante de una ejecución; el README de docs/state recoge REESCRITA (encargo de trabajo/cierre-escrito, D1 a D9).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** RITUAL, cerrar-rama y entregar-rama dicen lo mismo del PASO 1, las cuentas y el mensaje final; una fase 0 que no para no dispara el hook; la deuda de las filas de HOLDOUT sale de DEUDA.md.
- **Estado:** HECHA (`trabajo/cierre-escrito`, `stable/F40k-cierre-escrito`; CIERRE-ESCRITO.md).

### G.12 · Los textos de trabajo, una sola cosa
- **Refs:** —
- **Qué es:** los textos con los que trabaja cada sesión dicen una sola cosa y lo que de verdad se hace: abrir-rama saca el último tag de PROJECT_STATE.md; el revisor mira HOLDOUT-EXPOSICIONES solo por su punto 3; la regla ante una negativa vive entera en CLAUDE.md; docs/runbooks/LECTURA.md fija lo que no se abre; toda rama trabajo/* pide la CI de fix/ ACEPTADA, definida en RITUAL; la orden de cierre trae siempre PASO 1; el mensaje final del cierre tiene sección propia (encargo de trabajo/textos-de-infraestructura, D1 a D12).
- **Depende de:** nada.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** RITUAL, cerrar-rama, entregar-rama, CONTRATO-DE-RAMA.md, DECISIONES-DE-PROCESO.md y CLAUDE.md dicen lo mismo de la CI de fix/, el PASO 1, el mensaje final y la negativa; test_skills.py vigila las citas de RITUAL; salen de DEUDA.md las deudas de los puntos 3 y 7 del revisor y del mensaje final.
- **Estado:** HECHA (`trabajo/textos-de-infraestructura`, `stable/F40n-textos-de-infraestructura`; TEXTOS-DE-INFRAESTRUCTURA.md).

### G.13 · Los restos de los textos de trabajo
- **Refs:** —
- **Qué es:** los huecos conocidos de los textos de trabajo/textos-de-infraestructura, cerrados: cerrar-rama propone el tag desde «Last Stable Commit» y dice qué hacer con un /cerrar-rama mal tecleado; RITUAL dice el test saltado sin contrato, el commit de estado sin coautoría, los formatos del registro y de las cabeceras de PROJECT_STATE.md, y dónde queda el run de fix/ de la entrega; CLAUDE.md dice quién rodea y la excepción de la letra e); LECTURA.md, CLAUDE.md, el auditor-encargo y fase-cero dicen lo mismo de un ADR vetado y de ambiguedades.yaml; el README de runbooks, completo; test_skills.py mira también ERRORES-RECURRENTES.md, LECTURA.md y DECISIONES-DE-PROCESO.md (encargo de trabajo/restos-de-textos, D1 a D7).
- **Depende de:** G.12.
- **Quién:** la sesión, con el encargo del consultor.
- **Hecho cuando:** RITUAL, cerrar-rama, entregar-rama, abrir-rama, LECTURA.md, el auditor-encargo, fase-cero y CLAUDE.md dicen lo mismo del último tag, de una negativa de la guardia y de un ADR vetado (RESTOS-DE-TEXTOS.md, §5); test_las_citas_de_ritual_existen recorre los tres textos nuevos y pasa.
- **Estado:** HECHA (`trabajo/restos-de-textos`, `stable/F40o-restos-de-textos`; RESTOS-DE-TEXTOS.md).

## Carril: material reservado que no se toca

- Febrero de 2026 (heredado 6): no se toca ni se descarga.
- Lo reservado de cada reparto (`knowledge/cases/holdout/`, los días de las particiones
  reservadas): solo por la puerta de ADR-0033, con PREREGISTRO relleno (R5.1).
- Las capturas de Analytics, de cualquier mes: no se abren nunca.
- Marzo, julio y diciembre: sin abrir hasta su rama (R5.3, R2.1, R5.4); de cada uno, antes del
  sorteo, solo la columna de fechas, y la lee Aleks (ADR-0072).

## F01-F35 · Estado medido (MASTER_PLAN §A)

Medido por el contenido, no por el número del tag (inventario en `docs/validation/HOJA-DE-RUTA.md`
§0.d). Reserva de esa medida: F14, F22 y F23 se clasifican PARCIAL por sus módulos, sus fichas y
sus ambigüedades, sin revisar cada informe a fondo.

| Funcionalidad | Estado | Prueba |
|---|---|---|
| F:F01 a F:F13, F:F15 | HECHA | tags `stable/F01`..`stable/F13`, `stable/F15` y sus informes |
| F:F18, F:F19, F:F20, F:F21 | HECHA, con ambigüedades abiertas | `MOTOR-SESGO-H4.md`, `LIQUIDEZ-M15.md`, `BREAKER-M1.md`, `BE-AL-TICK.md` |
| F:F14 | PARCIAL: casos y particiones, sin cierre formal | `CASOS-AGOSTO-ABRIL.md`, `GUARDA-DE-HOLDOUT.md` |
| F:F16 | PARCIAL: ticks congelados en CSV, no Parquet | `TICKS-LLENADO.md` |
| F:F17 | PARCIAL: el script de medición (tres ejecuciones, ADR-0071 y ADR-0090) y las tres partes de ADR-0099 §5 en código; el historial, corrido (los cuatro meses CUBREN); el grabador, en marcha (1.1); la medida de las órdenes stop no se corre (decisión del 2026-11-27, A.2) | `DEMO-EJECUCION-1.md`, `DEMO-EJECUCIONES-2-3.md`, `F17-HISTORIAL.md`, `F17-ORDENES.md`, `F17-CORRIDA-HISTORIAL.md`, `GRABADOR-SIN-BUCLE.md` |
| F:F22 | PARCIAL: el motor es un intérprete de la spec | `ARNES-MOTOR.md` |
| F:F23 | PARCIAL: bucle y reloj, sin journal | `ARNES-MOTOR.md` |
| F:F24 | PARCIAL: broker, llenado y cuenta, sin contador de N | `CABLEADO-SIMULADOR.md` |
| F:F25 | PARCIAL: el visor de días, no el de tres marcos | `docs/runbooks/VISOR-DIAS.md` |
| F:F33 | PARCIAL: entorno de la demo, cierres y freno | `DEMO-EJECUCION-1.md`, `RENOVAR-CIERRES.md` |
| F:F26 | SIN EMPEZAR (preparada) | `PREREGISTRO.md` relleno con ADR-0096; faltan el comando de medida y febrero |
| F:F27, F:F28, F:F29, F:F30, F:F31, F:F32, F:F34, F:F35 | SIN EMPEZAR | sin código ni informe |

## Marcador

Una fila por corrida del arnés sobre toda la construcción (cobertura y precisión en %).

| Fecha | Informe | Corrida que cuenta (cobertura / precisión) | Diaria (cobertura / precisión) | Esperanza del bot (diagnóstico) | Operaciones de más |
|---|---|---|---|---|---|
| 2026-10-14 | CORRIDA-CONSTRUCCION.md | 0.5 / 2.6 (con diagnóstico de A-35 y A-44: no contaba) | 6.1 / 12.8 | — | — |
| 2026-10-27 | RECORRIDA-CONSTRUCCION.md | 3.5 / 13.2 | 20.7 / 15.6 | — | — |
| 2026-10-29 | RESPALDO-M1.md | 3.5 / 13.2 | 20.2 / 15.4 | — | — |
| 2026-11-08 | RECORRIDA-CONSTRUCCION-2.md | 15.7 / 13.9 | 20.2 / 14.6 | -0.533 | 425 |
| 2026-11-22 | RECORRIDA-CONSTRUCCION-3.md | 15.2 / 14.4 | 22.7 / 16.3 | -0.429 | 321 |
| 2026-12-03 | PREPARACION-SESION-9.md | — (solo diagnóstico) | 22.2 / 17.3 | — | — |

Cada rama que corra el arnés sobre toda la construcción añade su fila en su orden de cierre.
Diagnóstico de construcción (ADR-0092 §6): ninguna cifra de aquí justifica una rama.

2026-11-09, TRAZAS-ABLACION.md: sin fila, por excepción a la regla de arriba decidida por el consultor: la corrida base repite la línea base con un diff de 0 bytes y las ablaciones son diagnóstico.

## Fechas fijas

- Una prueba gratuita de FTMO viva. Se puede repetir cuantas veces haga falta, con una sola activa a la vez (ftmo.com/es/ftmo-free-trial, leído por el consultor el 2026-11-09).
