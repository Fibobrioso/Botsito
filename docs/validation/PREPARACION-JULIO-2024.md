# PREPARACION-JULIO-2024 · lo que la rama de entrada de julio de 2024 necesita escrito antes de leer una fila (R4.10, R4.7)

> PLANTILLA: informe de la rama `trabajo/preparacion-julio-2024`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el auditor, la línea base, el recuadro y el ADR tal como quedaron, el
> criterio, el comando y su declaración con el ejemplo, cada test y cómo se vio rojo, en qué se apartó
> del diagnóstico, la CI, el revisor, lo que no se pudo medir o decidir y «Para la orden de cierre» se
> escriben aquí según avanza la rama.

Rama `trabajo/preparacion-julio-2024`, abierta el 2026-12-06 desde `main` en 0f3a5ef0 (el commit de
estado sobre el merge 01d42865 del tag `stable/F40d-rejilla-h4-servidor`). Encargo:
`docs/encargos/trabajo-preparacion-julio-2024.md`. Tramo: R4, entradas R4.10 y R4.7. Riesgo: alto.
Tag previsto al cerrar: F40e (no se crea en esta rama). La rama no abre material: ni el de julio de
2024, que no ha llegado, ni el de enero de 2024.

Desde la fase 0 hasta F1 este informe nombró ADR-0101 antes de que existiera, declarado en un bloque
`ids-inexistentes`; F1, el commit que lo crea, sacó el bloque.

## La base, comprobada con git al abrir (2026-12-06, 13:10 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `0f3a5ef0d73e…` dos veces | sí |
| `git rev-parse "stable/F40d-rejilla-h4-servidor^{commit}" main^1` | `01d42865c90e…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40d-rejilla-h4-servidor` | `0fc67500…` (el objeto del tag anotado) | sí |
| `gh run view 47682275145 --json headSha,status,conclusion,headBranch` | `0f3a5ef0…`, `main`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 24318 | sí |
| `Tests Currently Passing` | 2352 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

El diagnóstico sin rama (`C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-06\TERRENO\2-JULIO-2024.md`,
587 líneas) se leyó entero antes de la fase 0, con Read en dos tramos (1-487 y 488-587).

## La línea base

El `make check` de la apertura (commit `chore(rama): abre …`): **3980 passed, 6 xfailed** en
1357 s (22:37), `CONTRATO:` en verde con 6 ficheros, `G2:` con la fila del día, `SELLO` sobre el
árbol `146c5ade…`, y `PICO DE MEMORIA` 581 MiB en `test`. Es la línea base de la rama.

## Fase 0 (2026-12-06)

### 0.0 · Afirmaciones del consultor, medidas

| # | Afirmación (resumida) | Marca | Evidencia |
|---|---|---|---|
| 1 | La base: main = origin/main = 0f3a5ef0, sobre el merge 01d42865, tag F40d; CI 47682275145 success; ninguna otra rama; PROJECT_STATE 24.318 bytes; 2352 funciones de test | CIERTA | La tabla de la base, arriba (cada comprobación con su salida) |
| 2 | ADR-0100 §2 acaba en el recuadro del 2026-11-30, decisión de Aleks; no hay recuadro de diciembre; ADR-0100 es el último ADR | CIERTA | `docs/adr/0100-la-premisa-se-mide-con-costes.md:108-120` («Decisión de Aleks.»), y §3 empieza en :122; `ls docs/adr`: el último es `0100-…` |
| 3 | El encargo de `trabajo/respuestas-trader-2026-12-01` trae el recuadro de enero dictado, con sus dos reglas, para el D0 de la rama de julio, antes de leer nada de julio y de calcular §3 | CIERTA | `docs/encargos/trabajo-respuestas-trader-2026-12-01.md:64` |
| 4 | PREMISA-COSTES.yaml, fijado por su sha256; su `p` no dice cómo se sabe si los precios llevan el spread; su lectura pone no_valida e insuficiente antes que gana, no_gana y no_concluyente | CIERTA | `tests/unit/test_premisa_costes.py:27` (`SHA256 = "1294bdb1…"`); `docs/plan/PREMISA-COSTES.yaml:30` («si los precios no llevan el spread, se resta spread_pips»), `:37` (`antes: [no_valida, insuficiente]`) y `:41` (`orden: [gana, no_gana, no_concluyente]`) |
| 5 | Las cifras del remuestreo, en el bloque rentabilidad; el percentil alto con su umbral, en META-TECHO-PAREJAS.yaml | CIERTA | `knowledge/cases/criterio_fidelidad.yaml:66-76` (`n_minimo`, `esperanza_minima_r`, `percentil_remuestreo`, `replicas_remuestreo`, `semilla_remuestreo`); `docs/plan/META-TECHO-PAREJAS.yaml:20-21` (`propios.percentil_alto`, `propios.techo_no_gana_si_percentil_alto_por_debajo_de_r`) |
| 6 | Ningún comando de src/ ni de scripts/ calcula §3 y §4; premisa.py mide §5 y §6, trae lectura_de_4 y mediana_de (para enteros) y llama a remuestreo_por_dias con posiciones de riesgo 1 | CIERTA | `grep -rln "PREMISA-COSTES\|r_con_lote_fijo\|lectura_de_4" src/ scripts/`: nada (solo `tests/unit/test_premisa_costes.py`); `docs/validation/anexos/DIAGNOSTICO-PREMISA/premisa.py:1-2` (§5 y §6), `:168` (`mediana_de(distancias: Sequence[int])`), `:190` (`lectura_de_4`), `:687` (`PosicionCerrada(f.dia, x, Decimal(1), …)`) |
| 7 | filas_de_los_dias recibe pestaña y cabeceras por argumento, exige el sha declarado y descarta sin avisar las filas de los días no pedidos | CIERTA, con matiz | `src/botsito/corpus/libro.py:92-99` (firma), `:128` (sha), `:194-195` (`continue  # NO se cuenta`). Matiz: `huso_de_los_dias` es obligatorio; `cabeceras[0]` es la columna del día; una fila con esa celda vacía también se salta sin avisar (`:181-183`), y `_orden` es la posición entre las filas pedidas, no en el libro (`:196-199`) |
| 8 | libros.yaml declara el libro de enero de 2024 con `AAAA/MM/DD HH:MM:SS` y Europe/Madrid; su pestaña, Analytics, solo en la prosa de `medida` | CIERTA | `knowledge/corpus/libros.yaml:84-104` («Pestaña: Analytics (unica hoja…)» dentro de `medida`) |
| 9 | ENTRADA-ENERO-2024.md: enero del 2 al 29, el número de filas, las seis cabeceras; VOZ-ENERO-2024.md: 26, 8 y 59, el spread sin decisión para la rama de julio, y los avisos que no lo separan de un deslizamiento | CIERTA, con matiz | `docs/validation/ENTRADA-ENERO-2024.md:716-717`, `:703`, `:690`; `docs/validation/VOZ-ENERO-2024.md:596` (26, 8 y 59), `:725` y `:889` («Sin decisión: queda para la rama de julio»), `:564`. Matiz: el número de filas es el de las que devuelve el lector (las de `dateStart` vacío no las cuenta, ENTRADA-ENERO:703-704); y 7 de las 8 que fallan quedaron después «HIZO, por respuesta global» (RESPUESTAS-TRADER-2026-12-01.md:520-530) |
| 10 | RESPUESTAS-TRADER-2026-12-01.md: ninguna fila «no operada»; la configuración coincide en 0,2 y 5, sin el riesgo ni si es la de enero; la línea escrita de «nunca»; la consecuencia del aspa la decide Aleks en el recuadro | CIERTA | `docs/validation/RESPUESTAS-TRADER-2026-12-01.md:530`, `:534-544`, `:567-568`, `:580` |
| 11 | HOLDOUT-EXPOSICIONES.md tiene filas del 2026-11-28 al 2026-12-01 de las cuatro ramas, y una del 2026-11-30 declara un agregado de enero en un fotograma, con sus cifras | CIERTA | Las líneas 212-237 de `docs/validation/HOLDOUT-EXPOSICIONES.md` (entrada-enero 212-221, video-enero 222-225, voz-enero 226-232, respuestas-trader 233-237); el agregado, línea 229 |
| 12 | ADR-0070 punto 4 pide un ADR nuevo que declare lo visto; ADR-0100 descarta su alternativa 4 por no decir qué se hace con el resultado; el patrón de enmienda ADR-0081/ADR-0090 | CIERTA, con matiz | `docs/adr/0070-…md:162-163`; `docs/adr/0081-…md:105` («ENMENDADO POR ADR-0090 §4 …; recuadro que no reescribe el cuerpo») y `docs/adr/README.md:87` y `:95`. Matiz: el motivo de la alternativa 4 es más largo, «elegiría la medida después de ver los totales, sin decir qué se hace con el resultado» (`docs/adr/0100-…md:269`) |
| 13 | test_adr.py: el índice lista exactamente los ADR y cada ADR tiene `status`, Estado y ocho secciones; la guardia de ids citados recorre docs/, CLAUDE.md y PROJECT_STATE.md | CIERTA | `tests/unit/test_adr.py:25-42` y `:69`; `docs/adr/0000-template.md` (las ocho secciones); `src/botsito/validation/ids_citados.py:39-40` y `:66-67`. Además (auditor): un id declarado que ya existe, o que no se cita fuera del bloque, también falla, y va un bloque como mucho por documento |
| 14 | state check comprueba «Tests Currently Passing» | CIERTA | `src/botsito/cli.py:109` y `:130-137` |

Ninguna FALSA en la 0.0.

### El encargo frente al repo (el auditor y lo medido)

El subagente `auditor-encargo` (lanzado hacia las 13:20, de vuelta antes de las 13:50) contrastó
71 afirmaciones: 49 correctas, 5 incorrectas y 17 con matiz, y 7 herencias que el encargo no
recoge. Su informe, entero, en `anexos/PREPARACION-JULIO-2024/auditor-encargo.md`. Lo que cambia
algo, con lo que se hizo:

| Hallazgo | Qué dice el repo | Qué se hizo |
|---|---|---|
| **El final de D2: la captura de la configuración** | El punto 3 decía que la vieron «la sesión y el consultor»; la fila del 2026-12-01 de `HOLDOUT-EXPOSICIONES.md` (línea 236, (2) y (3)) dice que la sesión la copió sin abrirla y que solo la vio el consultor | **PARADA** (abajo); Aleks corrige el texto |
| **El final de D2: la grabación pausada** | El punto 3 la daba por declarada en las filas del 2026-11-28 al 2026-12-01; no está en ninguna (`grep -i paus`: 0), solo en `RESPUESTAS-TRADER-2026-12-01.md:323`, `:530` y `:572` | **PARADA**; Aleks la manda declarar hoy en una fila «escrita tarde» y el punto 3 la cita |
| **Lo que el punto 3 no nombraba** | Las sesiones leyeron `entryPrice` e `initialSL` de todas las filas de enero (de ahí sale D) y la entrada de cuatro filas frente a sus avisos (filas 223 (4), 226 (3), 228 (2) y 230 (2)); la voz de v23 cuenta sin cifras cómo acabó cada operación (227 (3)); los fotogramas abiertos, con el importe de la orden (228 y 230) | **PARADA**; Aleks lo añade al punto 3 |
| **El recuadro, regla 1** | Trae «de enero» y «sale de N, de las dos medidas y del remuestreo», que no estaban en el dictado del 2026-11-30 (`docs/encargos/trabajo-respuestas-trader-2026-12-01.md:64`) | **PARADA**; Aleks añade «la precisión de la regla 1» a lo del 2026-12-06 |
| **D3 d), «sus valores no se han mirado»** | Cierto para `avgClosePrice`; falso para `entryPrice` e `initialSL` (las filas del punto anterior) | El criterio no lo afirma; lo recoge el punto 3 corregido |
| **D3 d), la unidad de D** | ADR-0100 §3 y `PREMISA-COSTES.yaml:29` dicen «en pips»; el factor de pip a punto no está en ningún yaml (solo como literal en `scripts/viabilidad_comision.py:49`) | **PARADA**; Aleks: puntos, con el factor en el yaml, y la mediana impresa en pips |
| **D3 c) frente a D4** | D3 c) pide al lector los días naturales del mes; D4, los de mercado. Con la de D4, una fila en un día que no es de mercado acaba en el error de recuento y los dos tests de D5 no se distinguen | **PARADA**; Aleks: los naturales (que incluyen los de mercado) |
| **D3 f), el control** | No da salida a un resultado en USD igual a 0 con P − c distinto de 0 | **PARADA**; Aleks: cuenta como «no casa» |
| **Lo ilegible** | Ni D3 ni D4 dicen qué pasa con una dirección, entrada, salida o resultado ilegibles, o una D que no da puntos enteros | **PARADA**; Aleks: error, que para sin imprimir filas |
| **D4 y la cuenta de filas** | El lector no da el total de filas del libro y salta sin contar las de fecha vacía (`libro.py:181-183`) | Sin tocar `src/`: el comando cuenta las filas con fecha que el lector devuelve para todos los días naturales del mes; una fila de otro mes sale como error de recuento. La de fecha vacía no la ve nadie, como en ENTRADA-ENERO-2024.md:703-704; queda en «Lo que no se pudo medir» |
| **D4, el número de fila de la regla 1** | El lector da `_orden`, la posición entre las filas pedidas (`libro.py:196-199`) | Con todos los días naturales pedidos, `_orden` es la posición entre las filas del mes en el orden del libro; la forma de la declaración lo dice |
| **D4, lo que lee** | Hace falta además `huso_operativa` (`knowledge/spec/parametros.yaml:212`) y `escala_puntos` (`criterio_fidelidad.yaml:22`, fuera del bloque `rentabilidad`) | El comando los lee del repo; ninguna cifra dentro |
| «PROJECT_STATE.md (Next Action F) y la hoja de ruta (R4.10) lo recogen» | Solo PROJECT_STATE.md:28; la hoja de ruta no nombra el recuadro ni sus reglas | Sin efecto en la rama; va a «Para la orden de cierre» |
| H1, H2, H3 y H6 del auditor | La lectura definitiva del «Cuándo vale» de enero estaba asignada a la rama de julio (VOZ-ENERO-2024.md:875; HOJA-DE-RUTA.md:472); el juicio de si el backtest cumple ADR-0100 §2 se dejó a la rama de entrada (CONTRASTE-TRADER.md:523); la NOTA de ADR-0039 §1 (Aleks lee la mínima y la máxima de `dateStart` de julio); la fila de ERRORES-RECURRENTES del cierre | A «Para la orden de cierre» y a la lista de lo que hereda la rama de entrada |
| H7 del auditor | Sus lecturas, como en la fila del 2026-11-30 del auditor de `trabajo/voz-enero-2024` | Declaradas en una fila del día |

## Lo que necesito que decidas (PARADA de la fase 0, 2026-12-06)

El final de D2 manda parar si una fila de `HOLDOUT-EXPOSICIONES.md` dice algo distinto de lo que el
punto 3 de la «Decision» resume, y la «Decision» y el recuadro no se cambian sin Aleks. Se le
preguntó en el diálogo de Claude Code, con estas cuatro decisiones y una recomendación en cada una:

0. El punto 3 de ADR-0101. Opciones: (a) el texto corregido (la captura la vio el consultor; la
   grabación pausada, declarada tarde hoy; y lo que las sesiones leyeron del libro, la voz de v23 y
   los fotogramas); (b) solo la captura y la grabación pausada; (c) sin cambios. Recomiendo (a):
   es lo que dicen las filas, y D3 fija reglas sobre D, que sale de lo que las sesiones leyeron.
1. La regla 1 del recuadro. Opciones: (a) tal cual; (b) añadir «la precisión de la regla 1» a lo
   del 2026-12-06. Recomiendo (a): solo explicita «sale contada y sin mirar su resultado».
2. La unidad de D. Opciones: (a) puntos, con `puntos_por_pip` en el yaml y la mediana en puntos;
   (b) lo mismo con la mediana en pips. Recomiendo (a).
3. Los huecos de D3 y D4. Opciones: (a) días naturales al lector, USD igual a 0 como «no casa», lo
   ilegible como error; (b) otra cosa. Recomiendo (a).

## Respuesta de Aleks a la PARADA de la fase 0 (2026-12-06, hacia las 13:50, hora de Lima)

Dada en el diálogo de preguntas de Claude Code, copiada tal cual: cada pregunta de la sesión y la
opción que eligió Aleks (con su vista previa o su descripción, que es el texto que eligió).

> **Pregunta 1 (Punto 3).** «PARADA (final de D2, rama trabajo/preparacion-julio-2024). El punto 3 de la «Decision» de ADR-0101 no cuadra con HOLDOUT-EXPOSICIONES.md: (1) dice que la captura de configuración «la vieron la sesión y el consultor», y la fila del 2026-12-01 (línea 236) dice que la sesión la copió SIN ABRIRLA y que solo la vio el consultor; (2) dice que «una grabación pausada» está declarada en las filas del 28-11 al 01-12, y no aparece en ninguna (solo en RESPUESTAS-TRADER); (3) no menciona que las sesiones leyeron entryPrice e initialSL de todas las filas de enero (de ahí sale D; HOLDOUT 223, 226, 228 y 230), ni la voz de v23 que cuenta sin cifras cómo acabó cada operación (227), ni los fotogramas con el importe del stop (230). ¿Cómo queda el punto 3?»
>
> **Respuesta: «Texto corregido (Recomendado)»**: «Corrijo (1) y (2), añado (3) con el texto de la vista previa, y hoy escribo una fila de HOLDOUT «escrita tarde» para la grabación pausada. El resto de la Decision, literal.» Vista previa elegida:
>
> «…; lo que el trader contestó el 2026-12-01 sobre la marca de seis filas, que da a conocer algo de ellas, y sobre una grabación pausada (esto último, declarado tarde en la fila del 2026-12-06 de trabajo/preparacion-julio-2024); la captura de la configuración, que vio el consultor (la sesión la copió sin abrirla), que trae el deslizamiento apagado y que no dice el riesgo ni si es la de enero; y lo que las sesiones leyeron del libro (dateStart, side, entryPrice e initialSL de todas las filas, de los que sale D, en ficheros de trabajo fuera del repo), la voz de v23, que cuenta sin cifras cómo acabó cada operación, y los fotogramas abiertos, con el importe del stop. De julio de 2024, nada: no ha llegado. Nadie ha calculado ninguna cifra de §3.»
>
> **Pregunta 2 (Recuadro D1).** «El recuadro de D1 atribuye al 2026-11-30 «la medida de enero y sus dos reglas», pero su regla 1 trae dos precisiones que no estaban en el dictado del 30-11 (docs/encargos/trabajo-respuestas-trader-2026-12-01.md:64): «de enero» y «sale de N, de las dos medidas y del remuestreo». ¿Lo dejo?»
>
> **Respuesta: «Añadirlo a lo del 06-12»**: «En la frase «del 2026-12-06, …» se añade «la precisión de la regla 1»; lo demás, literal.»
>
> **Pregunta 3 (Unidades).** «D3 d) pide D «en puntos enteros», mientras ADR-0100 §3 y PREMISA-COSTES.yaml la dan en pips, y el factor pip→punto no está en ningún yaml (el comando no puede llevar cifras). ¿Cómo lo aplico?»
>
> **Respuesta: «Igual, mediana en pips»**: «Lo mismo, pero la mediana de D se imprime en pips, la unidad de ADR-0100 §3.» (Lo mismo que la opción recomendada: «MEDIDA-COSTES-2024.yaml lleva puntos_por_pip: 10, con su fuente (instrumento_digitos en parametros.yaml: «un pip son 10 puntos»); D, P, c y el spread se calculan en puntos; los R no cambian».)
>
> **Pregunta 4 (Huecos D3/D4).** «Tres huecos de D3/D4 que resolvería así: (a) al lector se le piden todos los días NATURALES del mes (D3 c), que incluyen los de mercado de D4; así «fila en día no de mercado» y «filas que no cuadran» son errores distintos, como piden los tests de D5; (b) en el control, un resultado en USD igual a 0 con P−c distinto de 0 cuenta como «no casa»; (c) una dirección, entrada, salida o USD ilegibles, o una D que no dé puntos enteros, son error (para sin imprimir filas). ¿De acuerdo?»
>
> **Respuesta: «Así (Recomendado)»**: «Van al yaml (errores y control) y al comando tal cual, declarados en el informe.»

### Cómo se aplica, punto por punto

| Punto | Dónde | Estado |
|---|---|---|
| 1 | La fila «escrita tarde para el 2026-12-01» de la grabación pausada, hoy, en este commit; el punto 3 de ADR-0101 con el texto elegido, en F1 | la fila, hecha; el ADR, en F1 |
| 2 | En el recuadro de D1, «…, la consecuencia de lo ya visto, la precisión de la regla 1 y que julio no hereda la excepción»; lo demás, literal | en F1 |
| 3 | `puntos_por_pip` en MEDIDA-COSTES-2024.yaml con su fuente; D, P, c y el spread en puntos; la mediana de D impresa en pips | en F2 y F3 |
| 4 | Al yaml (los errores y el control) y al comando | en F2 y F3 |

## Lo que no se pudo medir (fase 0)

- La ayuda de FX Replay que cita el encargo: ni la sesión ni el auditor la leyeron (no hace falta
  para escribir lo de Aleks, que la cita como lectura del consultor).
- Si alguien calculó D o alguna cifra de §3 con las tablas de trabajo de fuera del repo de las ramas
  de enero: ningún informe lo dice y ninguna fila lo declara; no se puede comprobar desde el repo.
- Una fila del libro con la fecha vacía: el lector la salta sin contarla (`libro.py:181-183`) y el
  recuento de la declaración tampoco la ve. Arreglarlo es tocar `src/`, que esta rama no toca.

## Exposiciones del día

Tres filas de `HOLDOUT-EXPOSICIONES.md` del 2026-12-06 que nombran la rama: la de los `make check` y
lo que relee la rama (escrita a las 13:16, antes del primer `make check`); la de la grabación pausada,
escrita tarde para el 2026-12-01 por la respuesta de Aleks; y la de lo que leyeron la fase 0 y el
auditor. Ninguna nombra el ADR nuevo.

## F1 · El recuadro y el ADR, tal como quedaron

En un solo commit, como pide D2: `docs/adr/0101-el-spread-que-no-se-ve-en-los-precios-se-mide-de-las-dos-formas.md`
(nuevo, ACTIVE), su fila en `docs/adr/README.md`, el recuadro del 2026-12-06 al final de ADR-0100
§2, el recuadro de enmienda junto al pasaje de P de ADR-0100 §3 y la nota de enmienda en la fila de
ADR-0100 del índice. ADR-0101 sale de los tres bloques `ids-inexistentes` (el encargo, este informe y
el anexo del auditor).

- **El recuadro de D1**: el texto literal del encargo con un solo cambio, el de la respuesta 2 de
  Aleks: «…, la consecuencia de lo ya visto, la precisión de la regla 1 y que julio no hereda la
  excepción». Cada cita, comprobada antes de escribirlo: el encargo de
  `trabajo/respuestas-trader-2026-12-01` (:64); «del 2 al 29» (ENTRADA-ENERO-2024.md:716-717); NO
  COMPROBADO (VOZ-ENERO-2024.md:540-541); ninguna fila declarada «no operada»
  (RESPUESTAS-TRADER-2026-12-01.md:530); la voz de v23 de 0:03:45 a 0:04:01
  (RESPUESTAS-TRADER-2026-12-01.md:532; VOZ-ENERO-2024.md:563-565); «no la contradice»
  (RESPUESTAS-TRADER-2026-12-01.md:542); el sha256 de PREMISA-COSTES.yaml, el de
  `tests/unit/test_premisa_costes.py:27`, sin cambiar.
- **La «Decision» de ADR-0101**: literal del encargo, con el final del punto 3 que eligió Aleks
  (respuesta 1); la cabecera del ADR lo dice. Las demás secciones las redacté con lo que da el
  encargo, sin añadir ninguna regla.
- **El recuadro de enmienda de §3**: «ENMENDADO POR ADR-0101 (2026-12-06): el caso en que no se
  puede saber si los precios llevan el spread; el cuerpo no se toca», dentro del punto de P, como el
  de ADR-0081 §4 con ADR-0090.
- **El índice**: la fila de 0101 detrás de la de 0100 (que dice que enmienda ADR-0100 §3, como la de
  0090 dice que enmienda ADR-0081 §4), y en la de 0100 la nota de la enmienda y del recuadro.

## F2 · El criterio de la medida

`docs/plan/MEDIDA-COSTES-2024.yaml`, decisión del consultor cubierta por ADR-0101, punto 4, con la
respuesta de Aleks a la PARADA, en su commit, detrás del de F1. Lo fija por su sha256
`tests/unit/test_medida_costes_2024.py`, con el modelo de `tests/unit/test_premisa_costes.py`.

Lo que fija, por el orden de D3:

| D3 | Clave del yaml | Lo que dice |
|---|---|---|
| (cuál manda) | `manda` | enero: el recuadro del 2026-12-06 sobre `lectura.no_valida` de PREMISA-COSTES.yaml; el spread: ADR-0101; el resto: ADR-0100 y PREMISA-COSTES.yaml tal cual |
| a) | `meses` | los propuestos de PREMISA-COSTES.yaml (`meses.propuestos`); el de la excepción, `"2024-01"`; la extensión, por `meses.extension` y `maximo_de_meses`, con las reglas de julio; los meses de la extensión se reconocen por el número de mes de `construccion` de criterio_fidelidad.yaml que no es de un propuesto, en su año (el test comprueba que salen 4 y 8, los de la prosa de PREMISA-COSTES.yaml) |
| j) y D4 | `cuando_vale` | lo lee la rama de entrada; los estados admitidos, uno por clave (`con_la_excepcion`, `comprobado`, `no_valida`); con «no válida», nada calculado y lo que faltó |
| b) y c) | `dias_de_mercado` | de lunes a viernes en `huso_operativa`, del primer al último día que cuentan; enero, del 2 al 29 (ENTRADA-ENERO-2024.md); julio y la extensión, los días que diga el trader; al lector, todos los días naturales del mes (respuesta 4 de Aleks); al remuestreo, los de todos los meses juntos |
| d) | `columnas`, `unidades`, `medidas` | `dateStart`, `side` (`buy`/`sell`), `entryPrice`, `initialSL`, `avgClosePrice` y el control, que declara la rama de entrada; D en puntos enteros y en valor absoluto, P y c y el spread en puntos con `puntos_por_pip: 10` (respuesta 3 de Aleks; su fuente, `instrumento_digitos` de parametros.yaml, y el test comprueba que casa con él y con `escala_puntos`); la mediana de D, impresa en pips; sin stop, fuera y contada; D igual a 0, error |
| e) | `medidas.n`, `medidas.mediana_de_d` | todos los meses juntos |
| ADR-0101 | `medidas.formas_del_spread`, `medidas.menos_spread` | `tal_cual` y `menos_spread` (P menos `condiciones.spread_pips`) |
| f) | `control` | contra P tal cual menos c, solo el signo; casan, no casan y sin signo (P − c igual a 0); un USD igual a 0 con P − c distinto de 0, no casa (respuesta 4 de Aleks); sin la columna, error |
| g) | `remuestreo` | `remuestreo_por_dias`, una posición de riesgo 1 por operación, con las réplicas, la semilla y los percentiles de sus yaml |
| h) | `lectura` | la de PREMISA-COSTES.yaml en cada forma; la de la medida, por ADR-0101; con N por debajo de `n_minimo` y menos meses que `maximo_de_meses`, solo N y la extensión; con `maximo_de_meses`, «insuficiente» |
| regla 1 | `regla_1_de_enero` | por su número entre las filas del mes en el orden del libro; sale de N, de las dos medidas, de la mediana de D, del control y del remuestreo |
| D4 | `no_calcula` | los cuatro casos de D4 |
| c), d), f) y respuesta 4 | `errores`, `en_un_error` | los seis errores (día que no es de mercado, recuento de filas, D igual a 0, sin la columna del control, lo ilegible y una declaración mal formada), y que un error para sin imprimir ninguna fila, cifra ni recuento del total |
| i) | `imprime`, `no_imprime` | por mes, solo recuentos; del total, lo de D3 i), con las réplicas descartadas de ADR-0092 §3 c; el rótulo, junto a toda cifra del total |

**Nada pre-registrado se copia**: el test junta las cifras de PREMISA-COSTES.yaml, del bloque
rentabilidad y de META-TECHO-PAREJAS.yaml y comprueba que ninguna es un valor del yaml, y que las
claves a las que remite existen. Lo que el yaml añade a lo que D3 enumera, y por qué: `puntos_por_pip`
(D3 d) da D en puntos y PREMISA-COSTES.yaml da c y el spread en pips: respuesta 3 de Aleks); el modo
de reconocer los meses de la extensión (sin él, el comando no puede rechazar un mes que no sea abril
ni agosto, y no puede llevar el 4 ni el 8 dentro); las réplicas descartadas (ADR-0092 §3 c, que
ADR-0100 §3 aplica, dice que se informan); y lo ilegible como error (respuesta 4 de Aleks). D3 d)
dice además que los valores de `entryPrice`, `initialSL` y `avgClosePrice` de enero «no se han
mirado»; el yaml no lo afirma, porque las dos primeras las leyeron las sesiones de enero (el punto 3
de ADR-0101, corregido).

**Cómo se vieron rojos sus tests.** `test_el_yaml_es_el_pre_registrado`, antes de fijar el sha256
(con el marcador en su lugar: `AssertionError: assert 'f4f0e30675cd...' == '<se escribe al
fijarlo>'`); los otros siete, verdes en esa misma pasada. `test_un_estado_cambiado_rompe` y
`test_una_cifra_copiada_rompe` rompen a propósito por construcción (cada uno muta el yaml en una
carpeta temporal y comprueba el sha256 distinto y el problema exacto). Los demás, con el yaml
mutado en un clon desechable, en «F3», junto a los del comando.

## F3 · El comando y sus tests

`scripts/medir_premisa_costes.py`, con su entrada en `scripts/README.md`. **En esta rama no se
ejecutó sobre ningún libro real**: solo lo ejercen sus tests, con libros y declaraciones sintéticos
en un repo temporal (D5).

- **Lo que lee**, todo bajo la raíz que llega por `--raiz` (nada sale de `__file__` ni del
  directorio de trabajo): PREMISA-COSTES.yaml, MEDIDA-COSTES-2024.yaml, `criterio_fidelidad.yaml`
  por `cargar_criterio` (el bloque `rentabilidad`, `escala_puntos` y `construccion`),
  META-TECHO-PAREJAS.yaml y `huso_operativa` del registro. Ninguna cifra dentro: un test lo comprueba
  sobre su árbol sintáctico (fuera de los docstrings y de las claves con que lee los yaml, ningún
  entero salvo 0 a 3 y ningún mes, columna, pestaña, huso ni estado).
- **La orden**: `--raiz <repo> --declaracion <yaml> --libro 2024-01=<ruta> --libro 2024-07=<ruta>`.
  Sale con 0 si calcula, con 3 si no calcula (y dice por qué) y con 2 ante un error (sin imprimir
  ninguna fila, cifra ni recuento del total). Un error nombra el mes y la regla, nunca un valor ni
  una fecha.
- **El orden de lo que hace**: sin declaración, no calcula. Lee el criterio y la declaración y la
  comprueba antes de abrir ningún libro (los estados; un solo mes, no calcula; los meses, los
  propuestos y los de la extensión, hasta `maximo_de_meses`; «no válida» en julio o la extensión, no
  calcula y dice qué faltó; filas no operadas fuera de enero, no calcula; la cita de
  `nunca_operados`, que tiene que estar en su fuente, y que cubre cada mes una vez). Después, por
  mes: las cabeceras, la ruta (absoluta y la declarada), el sha256 de los bytes y su declaración de
  `libros.yaml` (`declaracion_de`), y `filas_de_los_dias` con todos los días naturales del mes, la
  pestaña declarada y `huso_operativa`; el recuento de filas y el día de cada una; la regla 1, sin
  stop, lo ilegible y D igual a 0; y del total, lo de `imprime`.
- **La lectura y la mediana**: `lectura_de_4` y `mediana_de`, escritas en el guion con la forma de
  las de `anexos/DIAGNOSTICO-PREMISA/premisa.py`, sin importarlas; el remuestreo, por
  `remuestreo_por_dias` con una posición de riesgo 1 por operación y su R como resultado, como
  premisa.py, dos veces por forma (un percentil por llamada).

### La declaración

Un yaml que escribe la rama de entrada antes de leer filas y que vive en sus anexos. Su forma, con
un ejemplo **inventado** (ninguna ruta, ningún sha256 ni ningún número de filas es de un libro real;
la pestaña de enero es la declarada en `libros.yaml`, y los días de enero son los de
MEDIDA-COSTES-2024.yaml):

```yaml
declarado_el: "2026-12-20"
rama: trabajo/entrada-julio-2024
nunca_operados:
  - cita: Enero y julio 2024 nunca los hice
    fuente: docs/validation/RESPUESTAS-TRADER-2026-12-01.md
    meses: ["2024-01", "2024-07"]
meses:
  "2024-01":
    libro:
      ruta: "C:/ejemplo/inventado/libro-de-enero.xlsx"
      sha256: "1111111111111111111111111111111111111111111111111111111111111111"
    pestana: Analytics
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, resultadoInventadoUSD]
    filas: 50
    dias_de_mercado: {primero: "2024-01-02", ultimo: "2024-01-29"}
    cuando_vale: no comprobado, por el recuadro del 2026-12-06
    no_operadas: []
    columna_control: resultadoInventadoUSD
  "2024-07":
    libro:
      ruta: "C:/ejemplo/inventado/libro-de-julio.xlsx"
      sha256: "2222222222222222222222222222222222222222222222222222222222222222"
    pestana: PestanaInventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, resultadoInventadoUSD]
    filas: 60
    dias_de_mercado: {primero: "2024-07-01", ultimo: "2024-07-31"}
    cuando_vale: comprobado
    no_operadas: []
    columna_control: resultadoInventadoUSD
```

- `cabeceras` son exactamente, y en este orden, las cinco de `columnas` del criterio y la del
  control; el comando las pide al lector y no otras.
- `filas` es el número de filas del mes en el libro, con fecha: el comando las cuenta pidiendo todos
  los días naturales del mes, así que una fila de otro mes sale como error de recuento.
- `no_operadas`: números de fila (la posición entre las filas del mes, en el orden del libro), solo
  en enero.
- `que_falto`: solo, y siempre, con `cuando_vale: no válida`.
- La cita de `nunca_operados` es la línea escrita del trader que el consultor acepta para enero y
  julio (RESPUESTAS-TRADER-2026-12-01.md:567-568); el comando comprueba que está en su fuente. Un mes
  de la extensión necesitaría su propia cita.

### Cada test y cómo se vio rojo

`tests/unit/test_medir_premisa_costes.py`, 22 funciones (24 casos; unos 16 s en total). **Rojo,
primero, antes del arreglo**: con el test escrito y el comando todavía sin copiar al árbol, los 24
casos fallan (errores de la fixture y del test del árbol sintáctico, `FileNotFoundError`). **Después,
uno por uno, con su arreglo deshecho** en un clon desechable (`git worktree add --detach` en
`C:/Users/USER/mut-preparacion-julio-2024`, fuera de AppData por la lección de
`trabajo/limpieza-tests-ci`; los ficheros de tests del clon, idénticos a los del árbol): 33
mutaciones, cada una del comando o de un yaml, y las 33 cazadas; con todo intacto, los dos
ficheros de tests en verde. El registro, `anexos/PREPARACION-JULIO-2024/mutaciones.txt`; las
mutaciones, `anexos/PREPARACION-JULIO-2024/mutaciones_datos.py`, y el guion que escribe cada paso
literal, `anexos/PREPARACION-JULIO-2024/generar_runner.py`. Una de ellas se lanzó antes a mano, por
Bash y con pytest directo, para comprobar que la guardia lo deja (lo deja: `assert 0 == 2`).

| Test (lo que pide D5) | La mutación que lo pone rojo |
|---|---|
| `test_las_tres_lecturas_de_4_con_cifras_de_mano` (las tres lecturas, con cifras de mano) | «esperanza >= mínima» pasa a «>»; el percentil alto bajo el umbral ya no da no_gana |
| `test_las_dos_formas_del_spread_por_adr_0101` | la lectura de la medida es la de `tal_cual` |
| `test_la_mediana_tiene_la_forma_de_la_de_premisa` | la mediana de un número par, sin la media de los dos centrales |
| `test_sin_declaracion_no_calcula` | sin declaración, calcula igual |
| `test_un_solo_mes_declarado_no_calcula` | un solo mes, no se dice |
| `test_julio_no_valida_no_calcula_y_dice_que_falto` | con julio «no válida», calcula |
| `test_una_fila_de_julio_marcada_no_operada_no_calcula` | con una fila de julio no operada, calcula |
| `test_un_estado_fuera_de_los_admitidos_es_error` (enero «comprobado»; julio con el estado de enero; julio «no comprobado») | no se comprueba el estado de enero; no se comprueba el de julio |
| `test_una_operacion_sin_stop_queda_fuera_y_contada` | una fila sin stop se mide |
| `test_una_d_igual_a_0_es_error` | una D igual a 0 se mide |
| `test_una_fila_de_enero_sale_por_la_regla_1` | la fila de la regla 1 no sale |
| `test_un_dia_de_mercado_sin_operaciones_cuenta_en_el_remuestreo` | el remuestreo, solo con los días que tienen operaciones |
| `test_una_fila_en_un_dia_que_no_es_de_mercado_es_error` | no se comprueba el día; al lector, solo los días de mercado (la letra de D4) |
| `test_el_numero_de_filas_que_no_cuadra_es_error` | no se comprueba el recuento |
| `test_otra_pestana_que_la_de_siempre` | la pestaña de siempre en lugar de la declarada |
| `test_el_control_que_casa_el_que_no_y_el_sin_signo` | un P − c igual a 0 casa; un USD igual a 0 casa |
| `test_la_columna_del_control_que_falta_es_error` | la columna del control no se pide al lector |
| `test_n_por_debajo_de_n_minimo_da_solo_n_y_la_extension` | con N por debajo, se lee igual |
| `test_gana_y_no_gana_con_las_dos_formas_iguales` | la mediana de D impresa en puntos; sin el rótulo |
| `test_las_dos_formas_que_dan_lecturas_distintas` | la lectura de la medida es la de `tal_cual`; no se resta el spread |
| `test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion` | cada R por operación a la salida; sin el rótulo |
| `test_el_comando_no_lleva_ninguna_cifra_ni_ningun_literal_del_criterio` | el sábado escrito como 5; la pestaña «Analytics» dentro del guion |

Y los de F2, en el mismo clon: el factor de pip a punto cambiado (`test_el_yaml_es_el_pre_registrado`
y `test_el_factor_de_pip_a_punto_es_el_del_registro`), el mes de la excepción cambiado
(`test_el_mes_de_la_excepcion_es_un_propuesto_y_la_extension_sale_de_construccion`), una forma del
spread de menos (`test_es_la_decision_y_no_copia_ninguna_cifra_pre_registrada`), un salto CRLF
(`test_el_yaml_va_con_saltos_lf`) y una clave de META-TECHO-PAREJAS.yaml que falta
(`test_las_claves_a_las_que_remite_existen`).

Dos tests salieron rojos en la primera pasada con el comando ya copiado, y era el test el que
estaba mal: el del árbol sintáctico prohibía «2024» y cazaba el nombre del propio criterio
(`MEDIDA-COSTES-2024.yaml`), y prohíbe ahora «2024-», que es lo que delata un mes o un día; además
no distinguía la clave `cuando["comprobado"]` de un estado escrito, y ahora no cuenta las claves con
que se leen los yaml. El de N por debajo buscaba la palabra «esperanza», que el propio mensaje usa
(«ni esperanza, ni percentiles, ni lectura»), y ahora busca las cifras. Un docstring decía que con
+0,08 R la forma `menos_spread` daba «no concluyente»: medido, da «no gana» (el percentil alto queda
por debajo del umbral); el docstring y el test lo dicen así.

## Las negativas de la guardia, y la forma que propuso cada una

Ninguna fue PARADA: en todas la guardia propuso la forma, que se siguió. (1) `git checkout -b` y
`date` en la misma llamada: una llamada por ejecutable. (2) `cat >>` y `python -c` juntos: igual,
y los CR se contaron con un guion de Python con rutas literales (`grep -c $'\r'` lo niega: el
argumento se construye al ejecutarse). (3) `git add` con `state check`, y `head` con un guion: una
llamada por ejecutable. (4) El guion de mutaciones: primero lo negó por un `subprocess.run` cuyo
programa no se calculaba, y luego por un pytest sobre rutas construidas al ejecutarse; la forma que
pide, lo que se ejecuta legible al inspeccionar, es `generar_runner.py`, que escribe un guion con
cada fichero, cada cambio y cada orden de pytest literales.

## En qué me aparté del diagnóstico, y por qué

El diagnóstico de la noche (fuera del repo) es la propuesta de partida, y el encargo lo sustituye en
lo que decide: (a) proponía el criterio en un `ENTRADA-JULIO-2024-CRITERIO.md`; va en
MEDIDA-COSTES-2024.yaml fijado por su sha256, como manda D3; (b) proponía pasar la pestaña como una
constante en un anexo de §3; el comando la recibe de la declaración y la verifica el lector, sin
tocar `src/`; (c) proponía no empezar §3 hasta una PARADA sobre el «Cuándo vale» de los dos meses;
el recuadro de Aleks y ADR-0101, punto 2, ya dicen qué se lee en cada mes, y el comando lo recibe
declarado; (d) su lista de lo que no estaba pre-registrado (B.2) queda, en lo que toca a esta rama,
en el yaml: la regla del spread (ADR-0101), la columna del control (declarada por la rama de
entrada), los días de mercado, la regla 1, la mediana de todos los meses juntos y lo que se imprime;
el minuto con un número, el riesgo a la vista y una rama o dos van a la lista de lo que hereda la
rama de entrada. Donde el diagnóstico y el repo difieren (por ejemplo, `main` estaba en otro commit
cuando se escribió), manda el repo.

## Lo que no se pudo medir o decidir

- Lo de la fase 0 (la ayuda de FX Replay, que nadie de la rama leyó; si alguien calculó alguna
  cifra de §3 con las tablas de trabajo de enero; la fila con la fecha vacía, que el lector no
  cuenta).
- El comando no se ha ejecutado sobre un libro real, por D5: si la pestaña, las cabeceras y la
  columna del control del libro de julio son las que declare la rama de entrada se sabrá allí.
- El uso del plan al abrir y al entregar: pendiente de Aleks.

## Para la orden de cierre

PROJECT_STATE.md tiene hoy 24481 bytes (el tope es 25000); con el `Current Feature` de vuelta a
«Ninguna abierta…» del cierre queda en torno a los 24318 de `main`. Los textos que propongo, con sus
bytes:

- **Next Action F**: sustituir «su D0, el recuadro de Aleks con las dos reglas de enero en ADR-0100
  §2 (RESPUESTAS-TRADER-2026-12-01.md), en R4.7 y R4.10 de la hoja de ruta.» (142 bytes) por «el
  recuadro de enero, ADR-0101 y el criterio y el comando de la medida, escritos
  (PREPARACION-JULIO-2024.md); falta la rama de entrada de julio, en R4.7 y R4.10 de la hoja de
  ruta.» (180 bytes): +38.
- **Technical Debt**, una línea (158 bytes): «- El lector de libros salta sin contar una fila con la fecha
  vacía, y el recuento declarado de medir_premisa_costes.py no la ve (PREPARACION-JULIO-2024.md).»
- Con las dos, sobre el estado de hoy, 24677 bytes: quedan 323. Ninguna herencia sale de la F (la
  frase sustituida solo nombra el recuadro, que ya está escrito).
- **El Estado de R4.10** en la hoja de ruta: añadir al final «El recuadro de enero, escrito
  (`trabajo/preparacion-julio-2024`, PREPARACION-JULIO-2024.md): enero se mide entero con sus dos
  reglas y su «Cuándo vale» queda NO COMPROBADO por el recuadro del 2026-12-06 de ADR-0100 §2, que
  sustituye a «la lectura definitiva, en la rama de julio»; el spread que no se ve, de las dos formas
  (ADR-0101); el criterio, MEDIDA-COSTES-2024.yaml, y el comando, scripts/medir_premisa_costes.py,
  sin ejecutar sobre ningún libro. Falta la rama de entrada de julio.» Y en R4.7, nada nuevo: R4.10
  sigue siendo una de sus entradas.
- **La fila de ERRORES-RECURRENTES** del cierre (RITUAL.md): la PARADA del final de D2 (un resumen
  de lo visto escrito sin cotejar con HOLDOUT-EXPOSICIONES, con un «la vieron la sesión y el
  consultor» que la fila desmiente), los dos tests que nacieron demasiado estrictos y el docstring
  medido mal, y las negativas de la guardia con su forma.

**Lo que hereda la rama de entrada de julio de 2024**, en una lista:

1. **La declaración** de `scripts/medir_premisa_costes.py`, escrita en sus anexos ANTES de leer
   ninguna fila, con la forma de arriba.
2. **Los días que grabó el trader** en julio, que trae Aleks, como `dias_de_mercado` de julio; y,
   por la NOTA de ADR-0039 §1, la mínima y la máxima de `dateStart` que Aleks lee del libro antes de
   declararlo.
3. **La columna del control** (el resultado en USD), declarada antes de abrir; sin ella en el libro,
   el comando para.
4. **Qué es «falta algo»** en el «Cuándo vale» de julio (en enero fueron las condiciones de
   VOZ-ENERO-2024.md), y **con qué número se lee el minuto** (VOZ-ENERO-2024.md:885), escritos antes
   de mirar; con «no válida», el comando no calcula y dice qué faltó (ADR-0101, punto 2).
5. **El riesgo del 0,5 %** a la vista en la configuración (en enero no se vio).
6. **El minuto de escucha de Aleks** antes de abrir la rama, solo el audio.
7. **El `drive_id` del vídeo** al registrarlo (sin él, la guardia lo trata como sesión en
   cuarentena).
8. **Las capturas de Analytics** que lleguen, excluidas y sin abrir.
9. **Una grabación nueva de enero**, si llega, entra sin abrir; no es evidencia, no cambia el libro
   ni el «Cuándo vale», y si es una sesión nueva sobre días ya operados no se mide.
10. **Una rama o dos** para julio (entrada y vídeo): lo decide el consultor; enero necesitó cuatro.
11. **El juicio de si el backtest cumple ADR-0100 §2** (uno de cada mitad, nunca operado, por
    escrito), que CONTRASTE-TRADER.md:523 deja a la rama de entrada: D4 acepta la línea escrita del
    trader para enero y julio; un mes de la extensión necesitaría la suya.

## Estado

EN CURSO: fase 0, PARADA contestada, F1, F2 y F3 hechas; falta F4 (la CI de Linux y el revisor).
