# PREPARACION-JULIO-2024 · lo que la rama de entrada de julio de 2024 necesita escrito antes de leer una fila (R4.10, R4.7)

> PLANTILLA: informe de la rama `trabajo/preparacion-julio-2024`. Estado: lista para revisión, NO cerrada (el estado, también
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

Cinco filas de `HOLDOUT-EXPOSICIONES.md` del 2026-12-06 que nombran la rama: la de los `make check` y
lo que relee la rama (escrita a las 13:16, antes del primer `make check`); la de la grabación pausada,
escrita tarde para el 2026-12-01 por la respuesta de Aleks; la de lo que leyeron la fase 0 y el
auditor; y, tras el revisor, la que corrige sin editarlas la primera y la tercera (revisor, A1: el
encargo, el informe y el anexo del auditor copian recuentos de enero de 2024 ya declarados) y la de
lo que leyó el revisor. Ninguna nombra el ADR nuevo.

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
| h) | `lectura` | la de PREMISA-COSTES.yaml en cada forma; la de la medida, por ADR-0101; con N por debajo de `n_minimo` y menos meses que `maximo_de_meses`, solo N y la extensión; con `maximo_de_meses`, «insuficiente»; y (`un_mes_solo`, tras el revisor, B1) si un solo mes aporta operaciones medidas, solo N, porque el total sería el de un mes solo, que `no_imprime` prohíbe |
| regla 1 | `regla_1_de_enero` | por su número entre las filas del mes en el orden del libro; sale de N, de las dos medidas, de la mediana de D, del control y del remuestreo |
| D4 | `no_calcula` | los cuatro casos de D4 |
| c), d), f) y respuesta 4 | `errores`, `en_un_error` | los siete errores (día que no es de mercado, recuento de filas, D igual a 0, sin la columna del control, lo ilegible, una declaración mal formada y, tras el revisor, B5, lo que el lector no acepta), y que un error para sin imprimir ninguna fila, cifra ni recuento del total |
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

`tests/unit/test_medir_premisa_costes.py`: 22 funciones en F3 (24 casos) y 7 más tras el revisor
(B1 y B2), 29 en total (36 casos; unos 20 s). **Rojo, primero, antes del arreglo**: con el test
escrito y el comando todavía sin copiar al árbol, los 24 casos de F3 fallan (errores de la fixture
y del test del árbol sintáctico, `FileNotFoundError`). **Después, uno por uno, con su arreglo
deshecho** en un clon desechable (`git worktree add --detach` en
`C:/Users/USER/mut-preparacion-julio-2024`, fuera de AppData por la lección de
`trabajo/limpieza-tests-ci`; los ficheros de tests del clon, idénticos a los del árbol; creado,
usado y retirado dos veces: tras F3 y tras los arreglos del revisor): 44 mutaciones, cada una del
comando o de un yaml, y las 44 cazadas; con todo intacto, los dos ficheros de tests en verde. El
registro, `anexos/PREPARACION-JULIO-2024/mutaciones.txt` (el de la segunda pasada, que repite las
33 de la primera); las mutaciones, `anexos/PREPARACION-JULIO-2024/mutaciones_datos.py`, y el guion
que escribe cada paso literal, `anexos/PREPARACION-JULIO-2024/generar_runner.py`. Una de ellas se
lanzó antes a mano, por Bash y con pytest directo, para comprobar que la guardia lo deja (lo deja:
`assert 0 == 2`).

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
| `test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion` (desde el revisor, B4, también la forma entera de la salida, 18 líneas que no crecen con N) | cada R por operación a la salida; sin el rótulo |
| `test_el_comando_no_lleva_ninguna_cifra_ni_ningun_literal_del_criterio` | el sábado escrito como 5; la pestaña «Analytics» dentro del guion |
| `test_lo_ilegible_es_error` (dirección, entrada, stop inicial, D que no da puntos enteros, salida y USD; revisor, B2) | lo ilegible pasa; la dirección ilegible pasa; una D que no da puntos enteros pasa |
| `test_la_cita_de_nunca_operados_tiene_que_estar_y_cubrir_cada_mes` (revisor, B2) | la cita no se busca en su fuente; no se comprueba que cubra cada mes |
| `test_la_ruta_del_libro_es_absoluta_y_la_declarada` (revisor, B2) | la ruta no se comprueba |
| `test_un_mes_de_la_extension_entra_y_otro_no` (revisor, B2) | un mes que no es de la extensión entra |
| `test_mas_meses_que_maximo_de_meses_es_error` (revisor, B2; con un mes de construcción de más en la copia del criterio, porque con los de hoy no se puede pasar de cuatro meses válidos) | más meses que `maximo_de_meses` entran |
| `test_con_maximo_de_meses_y_n_por_debajo_es_insuficiente` (revisor, B2) | con `maximo_de_meses`, la extensión en lugar de «insuficiente» |
| `test_un_mes_solo_con_operaciones_medidas_no_da_ninguna_lectura` (revisor, B1) | con un mes solo, se lee igual |

Y los de F2, en el mismo clon: el factor de pip a punto cambiado (`test_el_yaml_es_el_pre_registrado`
y `test_el_factor_de_pip_a_punto_es_el_del_registro`), el mes de la excepción cambiado
(`test_el_mes_de_la_excepcion_es_un_propuesto_y_la_extension_sale_de_construccion`), una forma del
spread de menos y un error de menos en la lista cerrada
(`test_es_la_decision_y_no_copia_ninguna_cifra_pre_registrada`), un salto CRLF
(`test_el_yaml_va_con_saltos_lf`) y una clave de META-TECHO-PAREJAS.yaml que falta
(`test_las_claves_a_las_que_remite_existen`). Tras el revisor, el criterio cambió (B1 y B5) y su
sha256 en `test_medida_costes_2024.py` con él, a la vista; `test_el_yaml_es_el_pre_registrado` se
vio rojo con el sha256 anterior antes de fijar el nuevo.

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
- El uso del plan al abrir y al entregar: dato de Aleks, en «La revisión del consultor», c).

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
  medido mal, las negativas de la guardia con su forma, y lo que cazó el revisor: las declaraciones
  de «no copia ninguna cifra» que copiaban recuentos (A1), el total de un mes solo que el criterio
  no cerraba (B1) y las ramas del criterio sin test (B2).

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

## El encargo, punto por punto

| # | Requisito del encargo | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`; el encargo tal cual en `docs/encargos/trabajo-preparacion-julio-2024.md`, con ADR-0101 en un bloque `ids-inexistentes` con la forma de la apertura de `trabajo/activar-sesion-07` | Hecho | commit de apertura; el bloque, como en 76f163c7 |
| 2 | Todo otro documento que nombre ADR-0101 antes de que exista, con su bloque; la fila de HOLDOUT no lo nombra; los bloques salen en el commit que crea el ADR | Hecho | el informe y el anexo del auditor llevaron su bloque desde la fase 0; las filas del día no nombran el ADR; F1 sacó los tres |
| 3 | Tramo R4 (R4.10 y R4.7); tag F40e previsto, sin crearlo | Hecho | `contrato.yaml`; ningún tag creado |
| 4 | No abrir ningún material (ni julio ni enero de 2024) | Hecho | las filas del día de HOLDOUT-EXPOSICIONES; los libros de los tests, sintéticos |
| 5 | La BASE, comprobada con git; PARADA si algo no cuadra | Hecho | «La base», arriba; todo cuadró |
| 6 | El CONTRATO: riesgo alto, sus rutas permitidas y protegidas, sin `docs/plan/` entero protegido | Hecho | `contrato.yaml` (PREMISA-COSTES.yaml protegido por su ruta) |
| 7 | Leer el diagnóstico entero antes de la fase 0 | Hecho | «La base», arriba (587 líneas, en dos tramos) |
| 8 | D1: el recuadro literal al final de ADR-0100 §2, comprobadas sus citas, en el commit de ADR-0101 | Hecho de otra forma | literal salvo «la precisión de la regla 1» entre lo del 2026-12-06, por la respuesta 2 de Aleks a la PARADA; citas en «F1» |
| 9 | D2: ADR-0101 con la plantilla, `status` y Estado ACTIVE, su Fecha / fase, su fila, en el mismo commit; el recuadro de enmienda de §3 y la nota en la fila de 0100; «Decision» literal; las demás secciones sin añadir reglas | Hecho de otra forma | literal salvo el final del punto 3, por la respuesta 1 de Aleks; un guion de la sesión comparó los textos con el encargo (F1) |
| 10 | El final de D2: PARADA si el punto 3 no cuadra con HOLDOUT-EXPOSICIONES | Hecho | la PARADA de la fase 0 y la respuesta de Aleks, tal cual |
| 11 | D3: el yaml, con su sha256 fijado por su test, detrás de F1; remite sin copiar; dice cuál manda; a) a j) | Hecho | «F2»; lo que añade, declarado allí (`puntos_por_pip`, los meses de la extensión, las réplicas descartadas, lo ilegible como error) |
| 12 | D4: el comando, con la raíz, la declaración y los libros por argumento, sin cifras, con el lector y `declaracion_de` sin tocar `src/`, el recuento de filas, la declaración documentada, los estados, los cuatro casos sin cálculo, `lectura_de_4` y `mediana_de` con la forma de premisa.py, el remuestreo con riesgo 1 | Hecho, con matiz | «F3». Matiz: lee además `huso_operativa`, `escala_puntos` y `construccion`; pide al lector los días naturales (D3 c), que incluyen los de mercado de D4 (respuesta 4 de Aleks) |
| 13 | D5: sin ejecutarlo sobre ningún libro real; tests con libros y declaración sintéticos en un repo temporal, con un ayudante propio; los casos mínimos; cada test visto rojo | Hecho | «F3», la tabla de los tests y el anexo de las mutaciones (44 de 44) |
| 14 | QUÉ NO ENTRA: nada de «Cómo entra» para julio; nada del Escritorio ni de enero; ni CLAUDE.md, ni MIRAR-EL-MATERIAL.md, ni la hoja de ruta, ni la Next Action; ningún cambio de texto en el recuadro ni en la «Decision» sin Aleks | Hecho | «Lo que no cambia», abajo; los dos cambios de texto, por Aleks |
| 15 | Las PARADAS | Hecho | una, la del final de D2, contestada; las negativas de la guardia, con la forma que propuso cada una, seguidas y declaradas |
| 16 | FASE 0: la 0.0 (14), el auditor, la fila de HOLDOUT antes del primer make check con su hora, la línea base, la fase 0 en su commit | Hecho | «Fase 0» y «La línea base» |
| 17 | F1, F2 y F3, un commit por fase con su make check | Hecho | los tres commits sellados |
| 18 | F4: push como `fix/preparacion-julio-2024`, la CI sobre el último commit (un fallo aceptado), el revisor después, con su alcance; su informe y lo hecho con cada hallazgo | Hecho | «La CI» y «El revisor», abajo |
| 19 | El informe, con sus secciones y «Para la orden de cierre» con sus bytes y la lista de herencias | Hecho | este informe; el uso del plan, dato de Aleks (revisión del consultor, c) |
| 20 | Cada día con make check, su fila de HOLDOUT que nombre la rama | Hecho | tres filas del 2026-12-06 |
| 21 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | el final de este informe |

## Lo que no cambia

`git diff --stat main...HEAD` tras F3: 18 ficheros, todos dentro de `rutas_permitidas`
(`scripts/contrato_rama.py`: «CONTRATO: 18 ficheros dentro del contrato»), y ninguno de los
protegidos: ni `src/`, ni `knowledge/`, ni `.claude/`, ni `config/`, ni `CLAUDE.md`, ni
`docs/plan/HOJA-DE-RUTA.md`, ni `docs/plan/PREMISA-COSTES.yaml` (su sha256 sigue siendo el de
`tests/unit/test_premisa_costes.py:27`, en verde en cada `make check`). De ADR-0100 solo cambian
los dos recuadros (21 líneas añadidas, ninguna quitada) y del índice, la fila de 0100 (su nota) y
la de 0101.

## La CI de Linux

`git push origin trabajo/preparacion-julio-2024:refs/heads/fix/preparacion-julio-2024` (sin tocar la
local):

| Run | Commit | Resultado |
|---|---|---|
| 47701755032 | 4c81bc28 (F3) | `failure` solo por el fallo aceptado: `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo` (por el nombre `fix/`); «1 failed, 3914 passed, 103 skipped in 335.42s» (`gh run view 47701755032 --log-failed`) |

El run del último commit (el de la entrega, con los arreglos del revisor) se lanza al empujarlo y va
en el mensaje de entrega a Aleks: el informe no puede llevar el número del run de su propio commit.

## El revisor

Subagente `revisor`, lanzado después de que terminara la CI de 4c81bc28, con el alcance del
encargo. Su informe, tal cual (no cita ningún tramo no citable: ninguna retirada):

> ## Informe del revisor · trabajo/preparacion-julio-2024 · 2026-12-06
>
> Revisado sobre HEAD 4c81bc28 (5 commits sobre main 0f3a5ef0), más lo que hay sin commitear en `docs/validation/PREPARACION-JULIO-2024.md`: 36 líneas añadidas con «El encargo, punto por punto» y «Lo que no cambia».
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 1 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | A1 | importa | Las declaraciones dicen que no se copió ninguna cifra de enero de 2024, y el informe y el anexo del auditor copian recuentos de enero. Uno de ellos no está en el encargo: «7 de las 8 que fallan quedaron después HIZO», que sale de RESPUESTAS-TRADER-2026-12-01.md. Lo mismo pasa con «26, 8 y 59», que sí trae el encargo. No son precios ni resultados, pero cada una de las tres declaraciones afirma más de lo que es verdad. | `docs/validation/PREPARACION-JULIO-2024.md:55` («y 7 de las 8 que fallan quedaron después «HIZO, por respuesta global»»; también «(26, 8 y 59)»). `anexos/PREPARACION-JULIO-2024/auditor-encargo.md:26` («Y 7 de las 8 que fallan quedaron después como HIZO») frente a `:129` del mismo anexo («No he copiado ninguna de esas cifras en este informe más allá de las 26/8/59»). `docs/validation/HOLDOUT-EXPOSICIONES.md:268` («No copia ninguna de esas cifras a ningún sitio») y `:270` («no copian ninguna cifra de enero de 2024 a ningún sitio»). |
> | A2 | menor | Los anexos del ensayo de mutaciones no se pueden volver a ejecutar tal como están commiteados. `generar_runner.py` dice que lee `mutaciones_datos.py` «en la misma carpeta», pero lo lee de la ruta del scratchpad de la sesión. El docstring de `mutaciones_datos.py` habla de un runner y de «el clon que llega por argumento», y la ruta del clon está escrita como literal. | `generar_runner.py:4` frente a `:12` (`AQUI = Path("C:/Users/USER/AppData/Local/Temp/claude/s/596325508623/scratchpad")`). `mutaciones_datos.py:4-6` frente a `:18` (`clon = Path("C:/Users/USER/mut-preparacion-julio-2024")`). |
>
> Comprobado sin hallazgos:
> - **Contrato.** `uv run python scripts/contrato_rama.py`, salida tal cual:
>   `CONTRATO: 18 ficheros dentro del contrato de trabajo/preparacion-julio-2024 (riesgo alto, artefacto docs/validation/PREPARACION-JULIO-2024.md, tramo 'R4', 3 comprobaciones para el revisor)` / `G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-06 para trabajo/preparacion-julio-2024, estadiada` / exit=0.
>   Sus tres comprobaciones:
>   - `uv run botsito state check` → `OK: rama 'trabajo/preparacion-julio-2024' - funcionalidad actual: …`, exit=0.
>   - El pytest de los cuatro ficheros → exit=0; `--co` da 5 + 8 + 24 + 6 = 43 tests.
>   - `make check`: no lo ejecuté porque escribe. Evidencia en `make-check.log` (16:05): `4012 passed, 6 xfailed in 1375.29s`, `SELLO: make check en verde sobre el arbol 78f633a038e4…` (igual a `git rev-parse HEAD^{tree}`), `PICO DE MEMORIA de make check: 580 MiB en test`. Lo que hay sin commitear en el informe todavía no está sellado.
> - **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`: el `git log` sale vacío.
> - **Holdout y material.** No se toca nada de `knowledge/`, `data/` ni del holdout. Hay tres filas de HOLDOUT del 2026-12-06 que nombran la rama, entre ellas la fila escrita tarde de la grabación pausada, y ninguna nombra ADR-0101. Ninguna ruta a un libro real aparece en el código, los tests ni los anexos: el único `.xlsx` es `libros/libro_{mes}.xlsx` en el repo temporal de los tests.
> - **Regímenes de cambio.** No hay ningún fichero en evidence, feedback, manifests, transcripciones, fotogramas ni `libros.yaml`. `HISTORIA.md` solo crece (0 líneas quitadas) y su Archivo 99 contiene el PROJECT_STATE.md de main entero.
> - **Ambigüedades.** No se tocan.
> - **ADR.** ADR-0101 lleva `status: ACTIVE` y su `## Estado` empieza por «ACTIVE (», así que `test_adr` pasa. El Estado de ADR-0100 no cambia.
> - **Informes cerrados.** Ninguno cambia; HOLDOUT-EXPOSICIONES.md solo recibe filas añadidas.
> - **Las tres guardias de una `cita`.** No aplica: no hay cambios en la spec.
> - **Cifras.** El comando no lleva ninguna dentro: el test del árbol sintáctico pasa y lo leí entero. Se ensayó en un clon de `git worktree add` y no queda ningún worktree registrado. Está en `C:/Users/USER/` y no en un directorio temporal, cosa que el informe declara con su motivo (:308-310).
> - **Citas del informe y del recuadro, contrastadas con su fuente:**
>   - `ENTRADA-ENERO-2024.md:716-717` («del 2 al 29»)
>   - `VOZ-ENERO-2024.md:540-541` (NO COMPROBADO)
>   - `RESPUESTAS-TRADER-2026-12-01.md:530` (ninguna «no operada»), `:532` y `:542` («Nada CONTRADICE»)
>   - `VOZ-ENERO-2024.md:563-565` (0,2 y 5, en 0:03:53-0:04:01)
>   - `VOZ-ENERO-2024.md:564`, el «no se ve en los precios de llenado» que cita ADR-0101
>   - `libro.py:181-183`, `:194-195` y `:196-199`
>   - `parametros.yaml:67` («un pip son 10 puntos»)
>   - `criterio_fidelidad.yaml:22` y `:66-76`
>   - `META-TECHO-PAREJAS.yaml:20-21`
>   - Las funciones `lectura_de_4` y `mediana_de` de premisa.py (:168-213) tienen el mismo cuerpo que las del guion.
> - **Punto 7 del alcance, días reservados.** Con `casos_reservados(repo)`, solo por recuento y sin imprimir claves: 34 casos reservados, 37 fechas distintas en las 2976 líneas añadidas (rama más árbol), 0 coincidencias. Las fechas «día de mes» sin año son 4, con 0 coincidencias.
> - **PROJECT_STATE.md.** 24481 bytes. «Tests Currently Passing» pasa de 2352 a 2382, que son las 30 funciones nuevas. Los bytes de «Para la orden de cierre» cuadran: 142, 180 y 157 más el salto de línea.
> - **CI.** `gh run view 47701755032`: `fix/preparacion-julio-2024`, headSha 4c81bc28, `completed`/`failure`, con `1 failed, 3914 passed, 103 skipped`. El único FAILED es `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 2 importa, 3 menor. Requisitos: 31 hechos (4 de ellos «de otra forma», todos declarados), 2 parciales, 2 no hechos todavía (la parte final de F4, que espera a este informe).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Encargo tal cual, con ADR-0101 en un bloque `ids-inexistentes` | Hecho | `git show ff150deb`: el bloque en el encargo. `git diff ff150deb HEAD` sobre el encargo: solo cambian el bloque y la respuesta de Aleks añadida. |
> | 2 | Bloques en los demás documentos, que salen en F1; la fila de HOLDOUT no nombra el ADR | Hecho | `8d366f58` cambia el encargo, el informe y el anexo del auditor; `grep -c ADR-0101` en las filas nuevas de HOLDOUT da 0. |
> | 3 | Tramo R4; F40e sin crear | Hecho | `contrato.yaml:4`; `for-each-ref refs/tags/stable/F40e*`: 0. |
> | 4 | La BASE, con PARADA si no cuadra | Hecho | Informe :18-30. |
> | 5 | CONTRATO: riesgo, rutas, `docs/plan/` no protegido entero | Hecho | `contrato.yaml:2-27`. |
> | 6 | Leer el diagnóstico entero antes de la fase 0 | Hecho (según el informe) | Informe :32-33; no lo pude comprobar. |
> | 7 | D1: recuadro literal, al final de §2 y en el commit de ADR-0101 | Hecho de otra forma (declarado) | Comparación en memoria: idéntico al encargo con «, la precisión de la regla 1» añadido. Va detrás del recuadro del 2026-11-30, en 8d366f58. |
> | 8 | D1: citas comprobadas antes de escribir | Hecho | Informe :162-170; contrasté seis de ellas. |
> | 9 | D2: fichero, plantilla, `status`/Estado ACTIVE, «Fecha / fase» literal, fila del índice, mismo commit | Hecho | ADR-0101:1-5 y :71-79; README:105. |
> | 10 | D2: recuadro de enmienda junto a P y nota en la fila de 0100 | Hecho | Diff de ADR-0100 (+4 líneas dentro del punto de P); README:104. |
> | 11 | D2: «Decision» literal | Hecho de otra forma (declarado) | Comparación en memoria: los puntos 1, 2, 4 y 5 son idénticos al encargo. El 3 es el original hasta «; lo que el trader contestó…» más la vista previa que eligió Aleks, también idéntico. |
> | 12 | D2: demás secciones sin añadir reglas | Hecho | ADR-0101:27-69. |
> | 13 | El final de D2: PARADA si el punto 3 no cuadra con HOLDOUT | Hecho | Hubo PARADA y está la respuesta. Contrasté «importe del stop» con HOLDOUT:230 («un importe de unos mil USD en el stop»), y «paus» en las líneas 212-237 sale 0, como dice el informe. |
> | 14 | D3: yaml fijado por el sha de su test, en su commit detrás de F1 | Hecho | 678bde96; `test_medida_costes_2024.py:29`. |
> | 15 | D3: remite sin copiar cifras pre-registradas | Hecho | `_pre_registradas` (test:86-100) y lectura del yaml. Ningún valor ya pre-registrado aparece con otro valor. La única copia literal es `con_la_excepcion: "2024-01"`, que es un valor de `meses.propuestos` y no una cifra, y la vigila el test :179. |
> | 16 | D3: cuál manda | Hecho | MEDIDA:13-16. |
> | 17 | D3 a) a j) | Hecho | MEDIDA:17-90. La extensión sale de `construccion`, y `test_…_extension_sale_de_construccion` (:174-183) la ata al «4 u 8» de PREMISA, así que se rompe si `construccion` cambia. Lo que el yaml añade va declarado en el informe :205-214. |
> | 18 | D4: raíz, declaración y libros por argumento; ningún `__file__` | Hecho | `medir_premisa_costes.py:665-674`; no aparece `__file__`. |
> | 19 | D4: lee los cuatro ficheros, sin cifras | Hecho | `cargar_el_criterio` :155-202; test del árbol sintáctico (:524-569). |
> | 20 | D4: `filas_de_los_dias` y `declaracion_de`, sin tocar src/ | Hecho | :449-452; `src/` fuera del diff. |
> | 21 | D4: todos los días de mercado al lector, y el recuento de filas | Hecho de otra forma (declarado) | Se le piden los días naturales (:450), por la respuesta 4 de Aleks; el recuento está en :455. |
> | 22 | D4: forma de la declaración, estados y combinaciones | Hecho | Docstring :13-35; :323-334. |
> | 23 | D4: no calcula en los cuatro casos | Hecho | :643-644, :335-338, :347-361. |
> | 24 | D4: `lectura_de_4` y `mediana_de` con la forma de premisa.py; remuestreo con riesgo 1 | Hecho | :491-527 frente a premisa.py:168-213; :554-560. |
> | 25 | D4: que el comando no pueda imprimir un R, un precio, una fecha por operación, ni la esperanza o los percentiles de un mes solo | Parcial | Por R, precio o fecha: hecho (`informe` solo agrega, y los errores no llevan valores; `libro.py` tampoco los lleva). Por el mes solo: ver B1. |
> | 26 | D5: ningún libro real; libros sintéticos con un ayudante propio | Hecho | `escribir_libro` (test:117-138); `test_ingesta.py` fuera del diff. |
> | 27 | D5: los 15 casos mínimos | Hecho | Las 22 funciones del test, contrastadas una a una con la lista de D5. |
> | 28 | D5: cada test visto rojo, apuntando cómo | Hecho | `mutaciones.txt`: 33 de 33 cazadas, y cada una de las 22 funciones aparece en alguna. Los 8 tests de F2 están cubiertos: el sha antes de fijarlo, cinco mutaciones de yaml y dos que rompen por construcción. |
> | 29 | QUÉ NO ENTRA: «Cómo entra», CLAUDE.md, MIRAR-EL-MATERIAL, la hoja de ruta, la Next Action, el texto de Aleks | Hecho | `git diff --name-status`: nada de knowledge/, .claude/, src/, CLAUDE.md ni HOJA-DE-RUTA; la Next Action no cambia. |
> | 30 | FASE 0: la 0.0 con 14, el auditor, la fila de HOLDOUT con hora antes del primer make check, la línea base, su commit | Hecho | Informe :35-87; HOLDOUT:268 (13:16); fc392f54. |
> | 31 | «Lo que necesito que decidas» y la respuesta copiada tal cual en el informe y en el encargo | Hecho | Comparación en memoria: las dos copias son idénticas (21 líneas). |
> | 32 | F1, F2 y F3, un commit cada una con su make check | Hecho | 8d366f58, 678bde96 y 4c81bc28; el sello de HEAD es el del log. |
> | 33 | F4: push como fix/, CI con un fallo aceptado, revisor después de la CI | Hecho | Lo de «CI» del eje (a); la CI acabó a las 21:12 UTC. |
> | 34 | F4: pegar el informe del revisor y lo hecho con cada hallazgo; terminar con «Rama lista para revisión, NO cerrada.» | No hecho todavía | El informe acaba en «EN CURSO … falta F4» (:480-482). |
> | 35 | INFORME: todas sus secciones, «Para la orden de cierre» con bytes, la lista de herencias y el uso del plan | Parcial | Faltan «La CI» y «El revisor». Lo demás está: :393-442, las 11 herencias y «pendiente de Aleks». |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | B1 | importa | El comando puede imprimir la esperanza y los percentiles de un mes solo. Pasa cuando los demás meses aportan 0 medidas: por ejemplo, si el trader declara no operadas todas las filas de enero (la regla 1 no pone límite), o si todas las filas de julio o de un mes de la extensión van sin stop. Entonces el «total» es julio solo, que es lo que prohíben `no_imprime` y D3 i), y lo que ADR-0101 descarta en su alternativa 5. Ni el yaml ni el comando dan salida a ese caso. Con enero sola no se llega a `n_minimo` según el recuento del encargo, así que el riesgo real es julio solo, o un mes de la extensión solo. | `medir_premisa_costes.py:580-583` (`ops` junta todos los meses sin mirar cuántos aportan) y :592-625 (calcula y escribe la esperanza y los percentiles). `MEDIDA-COSTES-2024.yaml:89` («ni la esperanza ni los percentiles de un mes solo»). En `comprobar_declaracion` (:319-374) y en `leer_mes` (:437-485) no hay ninguna comprobación de meses con 0 medidas. |
> | B2 | importa | Hay ramas del criterio que fija la rama sin ningún test que pueda caer: «insuficiente» con `maximo_de_meses` (D3 h); aceptar o rechazar un mes de la extensión y pasar de `maximo_de_meses` (D3 a); lo ilegible y la D que no da puntos enteros (respuesta 4 c de Aleks); la cita de `nunca_operados` ausente o con un mes repetido. D5 decía «como mínimo», así que no es un requisito incumplido, pero un fallo en estas ramas no lo vería nadie. | `grep -c "ilegible\|insuficiente\|2024-04\|2024-08\|maximo_de_meses\|no esta en\|una sola vez\|entero de puntos\|absoluta" tests/unit/test_medir_premisa_costes.py` → `0`. Las ramas: `medir_premisa_costes.py:589-590`, :339-346, :470-480 y :362-374. |
> | B3 | menor | La tabla «El encargo, punto por punto», todavía sin commitear, marca como Hecho cosas que aún no están: la fila 18 cita las secciones «La CI» y «El revisor, abajo», que no existen; la 19 da el informe por completo; la 21 dice que el informe acaba en «Rama lista…», y acaba en EN CURSO. | `PREPARACION-JULIO-2024.md:465`, :466, :468 frente a :480-482. |
> | B4 | menor | `test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion` construye `r_de_una`, el R de cada operación, pero solo comprueba cuántos hay: nunca los busca en la salida. Un R por operación escrito en otro formato (sin signo, o con otro número de decimales) pasaría. La mutación del registro lo escribe justo en `{x:+.3f}`, que es el formato que caza la expresión regular. | Test :514 y :520 (`assert len(r_de_una) == 120`), frente a :516-517. `mutaciones_datos.py:166-168`. |
> | B5 | menor | El comando tiene errores que la lista cerrada `errores` del criterio no recoge: «el stop inicial ilegible» y «el primer y el último día que cuentan son de mercado». El test exige que esa lista tenga exactamente 6 entradas. | `medir_premisa_costes.py:475` y :394-395 frente a `MEDIDA-COSTES-2024.yaml:76-82` (el 5.º error nombra dirección, entrada, salida y USD, pero no el stop); `test_medida_costes_2024.py:52`. |
>
> ### Lo que no pude comprobar
> - **El diagnóstico del Escritorio** (`…\NOCHE-2026-12-06\TERRENO\2-JULIO-2024.md`): está prohibido abrir el Escritorio, así que no sé si se leyó entero ni en qué se apartó de él la rama.
> - **Que la sesión no leyera un libro real.** Solo tengo los documentos (las filas de HOLDOUT y el informe) y que no aparece ninguna ruta real en el código, los tests ni los anexos. Lo que hizo la sesión fuera del repo no se ve desde aquí.
> - **El rojo de cada test.** No repetí ninguna mutación, porque eso escribe. Me apoyo en `mutaciones.txt` y en el código de las mutaciones (`mutaciones_datos.py`), y comprobé que las 22 funciones y los 8 tests de F2 tienen la suya. El rojo «antes del arreglo» (los 24 casos en `FileNotFoundError`) no deja rastro en el repo.
> - **`make check`.** No lo ejecuté, porque escribe. La evidencia es el log sellado sobre el árbol de HEAD. Lo que hay sin commitear necesita su propio `make check`.
> - **El caso B1 con un repo sintético.** Crearlo escribe ficheros. La evidencia es la lectura del código (:580-625).
> - **El punto 3 de ADR-0101 contra las filas 212-237 de HOLDOUT, completo.** Solo leí extractos cortos para no tocar más cifras de las necesarias: el importe del stop, la grabación pausada y la captura sin abrir. El resto lo dio por bueno la PARADA que contestó Aleks.
> - **La ayuda de FX Replay** que cita ADR-0101: es una lectura del consultor, fuera del repo.
>
> ### Comandos ejecutados
> 1. `git branch --show-current`; `git merge-base main HEAD`; `git log --format='%h %s' main..HEAD`; `git diff --stat main...HEAD`; `git status --short`
> 2. Read: el encargo, `contrato.yaml` y `PREPARACION-JULIO-2024.md`
> 3. `uv run python scripts/contrato_rama.py`
> 4. `uv run botsito state check`
> 5. `uv run pytest tests/unit/test_premisa_costes.py tests/unit/test_medida_costes_2024.py tests/unit/test_medir_premisa_costes.py tests/unit/test_adr.py -q`, y lo mismo con `--co -q`
> 6. `ls -la make-check.log`; `grep -n "SELLO\|PICO DE MEMORIA\|passed\|failed\|CONTRATO\|G2:" make-check.log`
> 7. `git rev-parse HEAD^{tree} 4c81bc28^{tree}`; `git log -1 --format='%ci' 4c81bc28`; `git diff --stat`
> 8. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD`
> 9. `git diff main...HEAD -- docs/adr/0100-… docs/adr/README.md`
> 10. `uv run python -` (heredoc entre comillas, en memoria): el recuadro frente al encargo
> 11. Read ADR-0101; `uv run python -`: la «Decision» frente al encargo y a la vista previa de Aleks
> 12. Grep «no se ve en los precios» en docs/; `grep -n "^## \|^### "` en VOZ-ENERO-2024.md; Read de VOZ-ENERO-2024.md 538-542 y 558-569; Read de RESPUESTAS-TRADER-2026-12-01.md 526-581; Read de ENTRADA-ENERO-2024.md 714-718
> 13. Read: `MEDIDA-COSTES-2024.yaml`, `PREMISA-COSTES.yaml`, `knowledge/cases/criterio_fidelidad.yaml`, `META-TECHO-PAREJAS.yaml`, `test_medida_costes_2024.py`; Grep en `parametros.yaml`
> 14. Read: `scripts/medir_premisa_costes.py`; `src/botsito/corpus/libro.py` 85-214
> 15. `grep -rn "nunca los hice" …` junto con un `python <<EOF` en la misma llamada: **lo negó la guardia** («el guion … en OTRA llamada»). Seguí su forma: el `grep` suelto y después `uv run python -` (la cita, como subcadena de su fuente)
> 16. Read: `test_medir_premisa_costes.py`, `mutaciones.txt`, `mutaciones_datos.py`, `generar_runner.py`
> 17. `git worktree list`; `git branch -a`; `git stash list`
> 18. Grep en docs/runbooks; `sed -n '147,148p' docs/runbooks/ERRORES-RECURRENTES.md | cut -c1-900`
> 19. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md`
> 20. `sed -n '212,237p' HOLDOUT-EXPOSICIONES.md | grep -n -o` (importe/Amount); lo mismo con `grep -c -i "paus"` y con `grep -o` (sin abrir)
> 21. Grep `def casos_reservados` en src; dos `uv run python -` con `casos_reservados(repo)` y `git diff` por subprocess, que imprimen solo recuentos
> 22. `git diff main...HEAD -- scripts tests docs/validation/anexos | grep` (rutas de material)
> 23. `gh run view 47701755032 --json … --jq '…select…'`: **lo negó la guardia** («una consulta suelta»). Seguí su forma: `gh run view 47701755032 --json headSha,status,conclusion,headBranch` y `gh run view 47701755032 --log-failed | grep -E "FAILED|passed|failed"`
> 24. `git diff main...HEAD -- PROJECT_STATE.md scripts/README.md | cut -c1-400`; `wc -c PROJECT_STATE.md`
> 25. `git show ff150deb --stat` y su encargo con `grep ids-inexistentes`; `git show 8d366f58 --stat`; `git diff ff150deb HEAD -- docs/encargos/…`
> 26. Tres `uv run python -`: las dos copias de la respuesta de Aleks; los bytes de «Para la orden de cierre»; el Archivo 99 de HISTORIA
> 27. Read: `premisa.py` 165-214 y 670-709; Read de ENTRADA-ENERO-2024.md 698-713; `grep -o` de «buy» en ENTRADA-ENERO-2024.md; Grep `"buy"` en src
> 28. `grep -n -o` de recuentos copiados en el informe y en el anexo del auditor. La llamada llevaba delante un `git diff … > /dev/null` sin efecto.
> 29. `git tag --list …`: **lo negó solo_lectura**. Lo sustituí por `git for-each-ref refs/tags/stable/F40e* | wc -l` y `grep -c ADR-0101` en las filas nuevas de HOLDOUT
>
> ### Mi exposición, para HOLDOUT-EXPOSICIONES.md (2026-12-06, subagente `revisor`)
> - **Cifras y recuentos de enero de 2024 leídos, todos ya declarados en informes de main y ninguno copiado aquí salvo los que el encargo ya trae:**
>   - `VOZ-ENERO-2024.md` 538-542 (los recuentos de «Cuándo vale») y 558-569 (la tabla de §4, con las Δ de los cuatro avisos, la voz de v23 con sus marcas de tiempo, 0,2 y 5, y los números de fotograma).
>   - `RESPUESTAS-TRADER-2026-12-01.md` 526-581 (una fila de la tabla de las 7 operaciones, con su número, día, hora y lado; los literales de la captura de la configuración; las respuestas sobre A-35, A-43, A-48 y A-58; la línea del «nunca») y, por grep, sus líneas 212 y 479.
>   - `ENTRADA-ENERO-2024.md` 698-718 (los días sin filas, el número de filas, que todas llevan `initialSL`, la fecha máxima leída por Aleks y el añadido del consultor) y, por grep, sus líneas 694 y 734 (un recuento de `side`).
>   - En `HOLDOUT-EXPOSICIONES.md`, extractos cortos de las filas 212-237: el importe aproximado de la orden en el stop, y menciones de material sin abrir.
>   - El informe de la rama entero (26, 8, 59 y «7 de las 8») y el encargo entero.
> - **`casos_reservados(repo)`**, contado sin imprimir ninguna clave ni fecha: 34 casos, 0 coincidencias con las fechas nuevas (y 0 con las de «día de mes» sin año).
> - **Otras lecturas:** `knowledge/cases/criterio_fidelidad.yaml` entero (el criterio, sin enero de 2024), el pytest de los cuatro ficheros del contrato (libros sintéticos) y `gh run view` de la CI.
> - **Nada abierto ni listado de** `corpus/`, `data/`, el Escritorio, `knowledge/cases/holdout/**`, ningún libro, ninguna transcripción ni ningún fotograma.

## Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Lo que se hizo |
|---|---|---|
| A1 | importa | Una fila nueva de HOLDOUT-EXPOSICIONES del día corrige, sin editarlas, la primera y la tercera de la rama: el encargo copiado tal cual trae el número de filas del libro y los tres recuentos de VOZ-ENERO-2024.md, y el informe y el anexo del auditor repiten esos recuentos y «7 de las 8» de RESPUESTAS-TRADER-2026-12-01.md; ningún precio ni resultado. El anexo del auditor no se edita (es su informe, copiado tal cual); la 0.0 del informe queda como está, con la cita de su fuente |
| A2 | menor | Los docstrings de los dos anexos dicen ahora lo que hacen: `mutaciones_datos.py` es solo datos, y `generar_runner.py` lee de su carpeta de trabajo con rutas literales (la guardia no deja argumentos ni rutas calculadas) y dice cómo repetirlo |
| B1 | importa | Si un solo mes aporta operaciones medidas, el comando da solo N y dice que el total sería el de un mes solo, que `no_imprime` prohíbe; ni esperanza, ni percentiles, ni lectura. Es D3 i) aplicado tal cual, con la forma de la salida de D3 h); va escrito en el criterio (`lectura.un_mes_solo`), que cambió con su sha256 a la vista; test nuevo `test_un_mes_solo_con_operaciones_medidas_no_da_ninguna_lectura`, visto rojo con el arreglo deshecho |
| B2 | importa | Seis tests nuevos para las ramas sin test: lo ilegible (seis casos, también la D que no da puntos enteros y el stop), la cita de `nunca_operados` (ausente en su fuente, y sin cubrir un mes), la ruta del libro (relativa, y distinta de la declarada), un mes de la extensión que entra y otro que no, más meses que `maximo_de_meses` (con un mes de construcción de más en la copia del criterio, porque con los de hoy no se puede pasar de cuatro válidos) e «insuficiente» con `maximo_de_meses`; cada uno, visto rojo con su arreglo deshecho (44 de 44 en el registro) |
| B3 | menor | Al cerrar este informe con «La CI», «El revisor» y su Estado, la tabla dice lo que hay; el run del último commit va en el mensaje de entrega, porque el informe no puede llevar el de su propio commit |
| B4 | menor | El test de la salida comprueba ahora la forma entera de la salida, 18 líneas fijas que no crecen con N, así que un R por operación en cualquier formato añade líneas y lo pone rojo; se quitó el `r_de_una` que no se buscaba |
| B5 | menor | La lista cerrada de errores del criterio nombra el stop inicial entre lo ilegible y añade «lo que el lector no acepta» (la pestaña, las cabeceras, el sha256 o su declaración, una fecha fuera de su formato); los errores de la declaración que detecta el comando (los días, las cabeceras, la ruta, las no operadas) llevan el prefijo «la declaracion:» del sexto error; el test pide ahora siete errores |

Tras los arreglos: los tres ficheros de tests de la rama en verde, `ruff`, `ruff format` y
`mypy --strict` limpios, y el `make check` del commit de entrega (247c3425: 4024 passed, 6 xfailed,
sellado). Su CI de Linux: run 47708111374 sobre 247c3425, `failure` solo por el fallo aceptado
(`test_state_check_ok_on_real_repo`, por el nombre `fix/`; 3926 passed, 103 skipped).

## La revisión del consultor (2026-12-06)

Sobre 247c3425, leída en `fix/preparacion-julio-2024`: la rama está bien y se cierra, con un commit
más antes (este) y la orden de cierre después. El mensaje entero, al final del encargo. Lo que pide
apuntar aquí:

a) **El cambio del criterio tras su commit** (`lectura.un_mes_solo` y la lista de errores, hallazgos
   B1 y B5 del revisor): APROBADO por el consultor. Aplica D3 i) del encargo (nunca la esperanza ni
   los percentiles de un mes solo), no se había leído ningún dato entre los dos commits, y el sha256
   cambió a la vista en su test (de `f4f0e306…` en 678bde96 a `a9fe1839…` en 247c3425).
b) **Los tres cambios que no estaban en la PARADA** (los meses de la extensión reconocidos desde
   `construccion`, las réplicas descartadas impresas y las negativas de la guardia seguidas por la
   forma que propuso cada una): aceptados.
c) **El uso del plan**, dato de Aleks. Al abrir no hay captura: la más cercana es la de las 10:54
   del 2026-12-06 (semana 18 %, sesión 38 %, Fable 24 %), dos horas antes y con el cierre de F40d en
   medio. Al entregar, captura de Aleks de las 17:44 del 2026-12-06: semana 25 %, sesión 26 %, Fable
   30 % (los huecos del mensaje del consultor, rellenados por Aleks en el diálogo de Claude Code).

## Estado

Hechas la fase 0 (con su PARADA contestada por Aleks), F1, F2 y F3, y F4: la CI de Linux sobre F3 y
sobre la entrega (solo el fallo aceptado), el revisor y sus siete hallazgos atendidos; revisada por
el consultor el 2026-12-06, con el commit previo al cierre. El cierre, solo con la orden de Aleks.

Rama lista para revisión, NO cerrada.
