# El informe del auditor del encargo · trabajo/preparacion-julio-2024 (2026-12-06)

El informe del subagente `auditor-encargo`, lanzado por la sesión hacia las 13:20 y de vuelta antes
de las 13:50 (hora de Lima), copiado tal cual. Nombra el ADR que la rama escribe en F1 antes de que
exista; va declarado aquí y sale en el commit que lo crea:

```ids-inexistentes
ADR-0101 — el encargo lo manda escribir en F1 (el spread que no se ve en los precios); aún no existe
```

---

## Auditoría del encargo · trabajo/preparacion-julio-2024 · 2026-12-06

Resumen: 71 afirmaciones: 49 correctas, 5 incorrectas y 17 con matiz. 7 herencias que el encargo no recoge.

Encargo auditado: `C:\Users\USER\Desktop\Bot v3\docs\encargos\trabajo-preparacion-julio-2024.md`. Solo he leído y no he escrito nada en el repo. No he ejecutado ningún `--help` ni `casos_reservados`.

### Afirmaciones
| # | Afirmación (literal del encargo, abreviada) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | 0.0-1 La base: main=origin 0f3a5ef0 sobre 01d42865, tag F40d, CI 47682275145 success, ninguna otra rama, PS 24.318 bytes, 2352 tests | CORRECTA | `git rev-parse`: main, origin/main, tag^{commit} y main^1 dan lo dicho. `gh run view` da success sobre 0f3a5ef0. `git ls-remote --heads` solo da main. `git show main:PROJECT_STATE.md \| wc -c` da 24318, y su línea 19 dice 2352 |
| 2 | 0.0-2 §2 acaba en el recuadro del 2026-11-30 (de Aleks); no hay recuadro de diciembre; 0100 es el último ADR | CORRECTA | ADR-0100:108-120, con §3 en :122. `grep -c 2026-12` da 0. `ls docs/adr` acaba en 0100 |
| 3 | 0.0-3 El encargo de respuestas-trader trae el recuadro con dos reglas, para el D0 de julio | CORRECTA | encargos/trabajo-respuestas-trader-2026-12-01.md:64 |
| 4 | 0.0-4 El sha de PREMISA está fijado; `p` no dice cómo se sabe; el orden de la lectura | CORRECTA | Mi `sha256sum` da 1294bdb1…, igual a test_premisa_costes.py:27. PREMISA:30, :37 y :41 |
| 5 | 0.0-5 Las cifras del remuestreo están en `rentabilidad`; el percentil alto y su umbral, en META | CORRECTA | criterio_fidelidad.yaml:70-76; META-TECHO-PAREJAS.yaml:20-21 |
| 6 | 0.0-6 Ningún comando calcula §3 y §4; premisa.py mide §5 y §6, trae lectura_de_4 y mediana_de(int) y remuestrea con riesgo 1 | CORRECTA | `grep` de ADR-0100, PREMISA y premisa en src/ y scripts/: vacío. premisa.py:1-2, :168, :190 y :687 |
| 7 | 0.0-7 filas_de_los_dias recibe pestaña y cabeceras, exige el sha y descarta sin avisar los días no pedidos | MATIZ | Es cierto (libro.py:92-100, :128 y :194-195). Pero además: `huso_de_los_dias` es obligatorio y keyword-only; `cabeceras[0]` es la columna del día; las filas con esa celda vacía también se saltan en silencio (:181-183); `_orden` no es el número de fila del libro (:196-199) |
| 8 | 0.0-8 libros.yaml: enero 2024 en AAAA/MM/DD y Europe/Madrid; la pestaña Analytics solo en la prosa de `medida` | CORRECTA | libros.yaml:84-104 |
| 9 | 0.0-9 ENTRADA-ENERO: del 2 al 29, el número de filas y las seis cabeceras; VOZ-ENERO: 26/8/59, el spread para julio, cuatro avisos | MATIZ | Lo dicho está: ENTRADA-ENERO:690, :692 y :911-913; VOZ-ENERO:564, :723-725 y :934. Pero el número de filas es «filas devueltas por el lector; las de dateStart vacío, saltadas sin contar» (ENTRADA-ENERO:692). Y 7 de las 8 que fallan quedaron después como HIZO por respuesta global (RESPUESTAS:520-530) |
| 10 | 0.0-10 RESPUESTAS: ninguna «no operada»; 0,2 y 5 coinciden, sin riesgo ni si es de enero; la línea escrita del trader; el aspa, a decidir en el recuadro | CORRECTA | RESPUESTAS:530, :536-545, :567-568 y :580 |
| 11 | 0.0-11 Filas de HOLDOUT del 28-11 al 01-12 de las cuatro ramas; un agregado declarado el 30-11 con sus cifras | CORRECTA | HOLDOUT:212-237 (10, 4, 7 y 5 filas por rama); el agregado, en :229 |
| 12 | 0.0-12 ADR-0070 p4; ADR-0100 descarta su alternativa 4 «por no decir qué se hace con el resultado»; el patrón 0081/0090 | MATIZ | ADR-0070:162-163 y ADR-0081:105 son ciertos. El motivo de la alternativa 4 es más largo: «elegiría la medida después de ver los totales, sin decir qué se hace con el resultado» (ADR-0100:269) |
| 13 | 0.0-13 test_adr y la guardia de ids citados | CORRECTA | test_adr.py:4-13, :25-35 y :57-73; ids_citados.py:39-40 y :118-148. Añade dos fallos: una declaración de un id que existe y un id declarado que no se cita fuera del bloque; y un bloque como mucho por documento |
| 14 | 0.0-14 state check comprueba «Tests Currently Passing» | CORRECTA | cli.py:130-138; contar_tests en cli.py:82-93 (funciones por AST) |
| 15 | El recuadro del 2026-11-28: julio aplica «Cómo entra» y §3 y §4 a los dos meses; ninguna cifra antes | CORRECTA | ADR-0100:93-97 |
| 16 | «PROJECT_STATE.md (Next Action F) y la hoja de ruta (R4.10) lo recogen» | INCORRECTA | Solo PS:28. HOJA-DE-RUTA.md no nombra el recuadro de enero ni las dos reglas (`grep -c` da 0; R4.10 en :466-472, R4.7 en :442-448). La F de PS dice «en R4.7 y R4.10 de la hoja de ruta», y no lo está |
| 17 | VOZ-ENERO: NO COMPROBADO; el consultor propone y Aleks decide; el spread, sin decisión para julio | CORRECTA | VOZ-ENERO:875, :889, :725 y :934 |
| 18 | ADR-0100 §3 solo prevé dos casos para el spread | CORRECTA | ADR-0100:128-129; PREMISA:30 |
| 19 | Fijar el tercer caso pide un ADR que declare lo visto (ADR-0070 p4) | CORRECTA | ADR-0070:162-163; ADR-0100 §7 en :205 |
| 20 | D1: del 30-11 son la medida de enero y sus dos reglas, dictadas en el encargo de respuestas-trader | CORRECTA | encargo de respuestas:64 |
| 21 | D1: enero se mide entero en §3 (del 2 al 29) aunque «Cuándo vale» quedó NO COMPROBADO (VOZ-ENERO) | CORRECTA | VOZ-ENERO:540-541 y :908; ENTRADA-ENERO:911-913 |
| 22 | D1: es una excepción a «no se lee ninguna cifra» | CORRECTA | ADR-0100:82-83; PREMISA:38 |
| 23 | D1: el texto de la regla (1) | MATIZ | El dictado del 30-11 no trae «de enero» ni «sale de N, de las dos medidas y del remuestreo» (encargo de respuestas:64). El recuadro tampoco cuenta ese añadido entre lo del 06-12 |
| 24 | D1: «El 2026-12-01 no declaró ninguna» | CORRECTA | RESPUESTAS:530 y :573-574 |
| 25 | D1: los costes, por la voz de v23 de 0:03:45 a 0:04:01 («0,2 y 5 por lote») | MATIZ | La cita existe (VOZ-ENERO:265; RESPUESTAS:238 y :532). Pero la voz dice 0.2 sin unidad y «por lote» sin «ida y vuelta» (VOZ-ENERO:563 y :565); lo de ida y vuelta es lo que refiere Aleks (RESPUESTAS:538), y c_pips 0,5 lo supone |
| 26 | D1: «La que entró el 2026-12-01 no la contradice» | CORRECTA | RESPUESTAS:542 |
| 27 | D1: nada mueve PREMISA-COSTES.yaml, fijado por su sha | CORRECTA | El sha coincide y `git diff main --stat -- docs/plan/` sale vacío |
| 28 | D2: el formato de la plantilla, status y Estado ACTIVE, la fila del índice | CORRECTA | 0000-template.md; test_adr.py:25-42 |
| 29 | D2: la enmienda se hace como ADR-0081 con ADR-0090 (recuadro y nota en el índice) | CORRECTA | ADR-0081:105-113; README:87. En el precedente, la fila de 0090 dice además «enmienda ADR-0081 §4» (README:95) |
| 30 | ADR-0101 p1: §3 prevé dos casos | CORRECTA | ADR-0100:128-129 |
| 31 | ADR-0101 p2: a julio se le aplica «Cuándo vale» tal cual | CORRECTA | ADR-0100:81-83 |
| 32 | p3: lo que Aleks leyó del libro, vio en el vídeo y contó del trader | CORRECTA | HOLDOUT:214(1), :217(1), :219(1), :224(1) y :220(1) |
| 33 | p3: el vídeo enseña resultados | CORRECTA | HOLDOUT:223(5), :228(1) y :230(1) |
| 34 | p3: el agregado del 30-11 con sus cifras | CORRECTA | HOLDOUT:229 |
| 35 | p3: las capturas de Analytics, sin abrir | CORRECTA | HOLDOUT:214(2) |
| 36 | p3: las diferencias de precio de cuatro avisos | CORRECTA | HOLDOUT:228(2) (una) y :230(2) (tres) |
| 37 | p3: «lo que dice la voz del spread y la lectura de VOZ-ENERO, que no lo separan de un deslizamiento» | MATIZ | VOZ-ENERO:564 lee la voz como «la plataforma aplicándolo a la salida». Solo los Δ de los avisos «no separan el spread de un deslizamiento» (:564 y :724-725) |
| 38 | p3: lo que el trader contestó sobre la marca de seis filas | CORRECTA | HOLDOUT:233(c) |
| 39 | p3: «y sobre una grabación pausada», «todo ya declarado en HOLDOUT» en esas filas | INCORRECTA | `grep -i paus` en HOLDOUT da 0. Las filas 233-237 no dicen nada de la grabación (`grep -c` de «grab» da 0). Solo está en RESPUESTAS:323, :530 y :572 |
| 40 | p3: «la captura de la configuración, que vieron la sesión y el consultor» | INCORRECTA | HOLDOUT:236(2): la vio el consultor. :236(3): la sesión «midió sus bytes y su sha256 y la copió con `cp -n`, sin abrirla». RESPUESTAS:59: «Ninguna captura abierta» |
| 41 | p3: «trae el deslizamiento apagado y no dice el riesgo ni si es la de enero» | MATIZ | Está en RESPUESTAS:539-544, no en la fila 236 de HOLDOUT |
| 42 | p3: «De julio de 2024, nada» | CORRECTA | HOLDOUT:238-239: el vídeo del 02-12, de julio de 2026 según Aleks |
| 43 | p3: «Nadie ha calculado ninguna cifra de §3» | MATIZ | No encuentro ningún cálculo (VOZ-ENERO:566 dice «No se calcula con tamaño × D»). Pero D era calculable con la tabla de trabajo fuera del repo, y eso no lo puedo comprobar |
| 44 | p3 como resumen de «lo visto» | MATIZ (importa) | No resume: (a) que la sesión leyó entryPrice e initialSL de todas las filas, con los precios en un fichero fuera del repo (HOLDOUT:223(4) y :226(3); VIDEO-ENERO:99-111), es decir, D; (b) que la voz de v23 cuenta el desenlace de las operaciones, sin cifras, leída entera (:227(3)); (c) los fotogramas 1-61 abiertos y el importe del stop (:228 y :230); (d) las salidas de D3 y D5 que lanzó Aleks (:219) |
| 45 | p4: lo que fija MEDIDA-COSTES-2024.yaml (la lista entre paréntesis) | MATIZ | D3 fija también la unidad de D («puntos enteros») y la clasificación por día, que no están en esa lista |
| 46 | Alternativa (d): cuatro avisos, y la configuración no consta que sea la de enero | CORRECTA | VOZ-ENERO:723-725; RESPUESTAS:543-544 |
| 47 | Alternativa (e): «el motivo por el que ADR-0100 descartó su alternativa 4» | MATIZ | Como en la #12: ADR-0100:269 da dos motivos |
| 48 | D3 toma por modelo PREMISA y su test | CORRECTA | test_premisa_costes.py |
| 49 | D3 remite a claves en lugar de copiar cifras | CORRECTA | Las claves existen: `rentabilidad.{n_minimo, esperanza_minima_r, percentil_remuestreo, replicas_remuestreo, semilla_remuestreo}`; `propios.{percentil_alto, techo_no_gana_si_percentil_alto_por_debajo_de_r}`; `backtest_del_trader.{meses.propuestos, meses.extension, meses.maximo_de_meses, condiciones.spread_pips, medidas.c_pips, lectura.*}` |
| 50 | D3 a) los meses y la extensión | CORRECTA | PREMISA:14 y :17-18 |
| 51 | D3 b) días de mercado, de lunes a viernes, en huso_operativa, entre el primer y el último día que cuentan | MATIZ | Para enero lo fijó ENTRADA-ENERO:911-913. Pero estrecha el «días de mercado de los meses medidos» de ADR-0100:138 y PREMISA:35. Y huso_operativa vive en knowledge/spec/parametros.yaml:212, que no está entre los yaml que D4 dice leer |
| 52 | D3 c) «pide al lector todos los días naturales del mes» | INCORRECTA | Contradice a D4: «pide todos los días de mercado del mes». Como libro.py:194-195 descarta lo no pedido, con la versión de D4 una fila de un día que no es de mercado acaba en el error de recuento, y el test de D5 «una fila en un día que no es de mercado» no se distingue del de «el número de filas que no cuadra» |
| 53 | D3 d) «sus valores no se han mirado» (entryPrice, initialSL, avgClosePrice) | INCORRECTA | Cierto para avgClosePrice. Los valores de entryPrice e initialSL los leyó la sesión (VIDEO-ENERO:99-111; HOLDOUT:223(4) y :226(3)); cuatro entryPrice se compararon con los avisos (:228(2) y :230(2)); ENTRADA-ENERO:703 da su recuento |
| 54 | D3 d) «D, en puntos enteros» | MATIZ | ADR-0100:126 y PREMISA:29 dicen «en pips»; c_pips y spread_pips van en pips. El factor de pip a punto no está en ningún yaml (solo como literal en scripts/viabilidad_comision.py:49). escala_puntos está en criterio_fidelidad.yaml:22, fuera del bloque `rentabilidad`. Y D4 prohíbe cifras dentro del guion |
| 55 | D3 d) sin stop, fuera y contada; D = 0 es un error | CORRECTA | ADR-0100:126-127; premisa.py:122-124 también trata D = 0 como error |
| 56 | D3 e) N y la mediana, con todos los meses juntos | CORRECTA | ADR-0100:133-134; PREMISA:33 |
| 57 | D3 f) el control | MATIZ | Es fiel a ADR-0100:136-137. Pero no da salida para un resultado en USD igual a 0 con P − c distinto de 0 |
| 58 | D3 g) remuestreo_por_dias | CORRECTA | criterio_fidelidad.py:611-646: un percentil por llamada, así que son dos (como premisa.py:691-692) |
| 59 | D3 h) N < n_minimo: solo N; con el máximo de meses, «insuficiente» | CORRECTA | ADR-0100:77-80; PREMISA:18 y :39 |
| 60 | D3 i) lo que imprime | CORRECTA | Compatible con PREMISA:83-85 |
| 61 | D4 las firmas de filas_de_los_dias y declaracion_de | CORRECTA | libro.py:92-100; libros.py:119-128 (el sha de los bytes contra repo/knowledge/corpus/libros.yaml) |
| 62 | D4 comprueba que el número de filas del libro es el de la declaración | MATIZ | El lector no da el total y salta en silencio las filas con la celda de fecha vacía (libro.py:181-183). Solo se puede contar filas con fecha legible en los días pedidos, y eso no se arregla sin tocar src/ |
| 63 | D4 la regla 1 sale «por su número de fila» | MATIZ | El lector da `_orden`, la posición entre las filas pedidas (libro.py:196-199). La numeración del repo (f3-filas.tsv, RESPUESTAS:520-526) es esa sobre los días 2-29. La declaración tiene que decir cuál usa |
| 64 | D4 «Lee PREMISA, el yaml nuevo, el bloque rentabilidad y META; ninguna cifra dentro» | MATIZ | Necesita además huso_operativa (parametros.yaml:212) y la escala o el factor de la #54. test_no_business_literals solo mira src/ (:146), así que ninguna guardia mecánica vigila scripts/ |
| 65 | D4 la línea escrita del trader | CORRECTA | RESPUESTAS:567-568. Pero RESPUESTAS:568 la registra «sin juzgar si cumple», y CONTRASTE-TRADER:523 deja ese juicio a la rama de entrada |
| 66 | D4 no importar las funciones de premisa.py porque carga por ruta relativa | CORRECTA | premisa.py:64-71 |
| 67 | D4 el remuestreo con posición de riesgo 1 | CORRECTA | premisa.py:686-692 |
| 68 | D5 los ayudantes de test_ingesta fijan la pestaña | CORRECTA | tests/contract/test_ingesta.py:50-65 |
| 69 | F4 el fallo aceptado, test_state_check_ok_on_real_repo | CORRECTA | tests/unit/test_cli.py:54; precedente en HISTORIA:23463-23465 |
| 70 | Contrato: tramo R4, las rutas, tag F40e | CORRECTA | contrato_rama.py:129-152 acepta el id. `git tag -l stable/F40*` acaba en F40d |
| 71 | La forma del bloque, como en 76f163c7 | CORRECTA | `git show 76f163c7 -- docs/encargos/` |

### Lo que el repo pide y el encargo no recoge
| # | Qué | Dónde lo pide | Evidencia |
|---|---|---|---|
| H1 | La lectura definitiva del «Cuándo vale» de enero (F3 y F4) está asignada a la rama de julio, que «la heredará de forma explícita». D4 deja enero solo en «no comprobado», pero el encargo no dice que el recuadro la sustituye, ni pide quitar esa frase del Estado de R4.10 en el cierre | VOZ-ENERO:875 y :908; HOJA:472; HISTORIA:23204-23207 | «la lectura definitiva, en la rama de julio, antes de §3» |
| H2 | Si el backtest cumple ADR-0100 §2 («uno de cada mitad», «que no haya operado nunca», «por escrito») y la secuencia de la petición de los meses se dejaron a la rama de entrada. D4 lo decide aceptando la línea del trader, sin citarlo | CONTRASTE-TRADER.md:523 y :624 | — |
| H3 | La NOTA de ADR-0039 §1: Aleks lee la mínima y la máxima de dateStart del libro de julio antes de declararlo. No está en la lista de herencias, aunque D3 b) usa «los días que el trader diga que grabó» | ADR-0039:39-44 | — |
| H4 | Un diagnóstico sin rama que corre tests o el motor nombra en su encargo la fila de HOLDOUT que deja. El encargo no dice qué hizo el de la noche del 06-12, y no hay fila suya (HOLDOUT:265-268) | ERRORES-RECURRENTES:146 | — |
| H5 | Si se acorta la F para ganar bytes, comprobar que no sale ninguna herencia. Viene al caso porque el encargo pide «textos cortos» y PS está en 24.481 bytes con un tope de 25.000 | ERRORES-RECURRENTES:143; test_project_state.py:21 | — |
| H6 | La fila de ERRORES-RECURRENTES del cierre no está en la lista de «Para la orden de cierre» | RITUAL.md:162 | — |
| H7 | Mis lecturas, que la fila 268 no cubre (libros.yaml, por ejemplo), se declaran como se hizo con el auditor en la fila 231 | ADR-0021 §4; HOLDOUT:231 | — |

### Comandos del encargo
| # | Comando | Existe y se ejecuta así | Evidencia |
|---|---|---|---|
| 1 | `git show 76f163c7` | Sí | Ejecutado |
| 2 | `gh run view 47682275145 --json headSha,status,conclusion,headBranch` | Sí | Ejecutado: success, main, 0f3a5ef0 |
| 3 | `make check > make-check.log 2>&1` | Sí | CLAUDE.md |
| 4 | `uv run botsito state check` (contrato) | Sí | cli.py:3167-3169 y :105 |
| 5 | `uv run pytest tests/unit/test_premisa_costes.py tests/unit/test_medida_costes_2024.py tests/unit/test_medir_premisa_costes.py tests/unit/test_adr.py -q` (contrato) | Sí, pero dos ficheros no existen hasta F2 y F3. No pasa nada: lo corre el revisor al final | CONTRATO-DE-RAMA.md:48-50 |
| 6 | `uv run botsito knowledge validate` (implícito) | Sí; incluye ids_citados | cli.py:3170-3172 y :179; validation/knowledge.py:897-899 |

### Lo que no pude comprobar
- La ayuda de FX Replay en la web: no tengo acceso a la red.
- El diagnóstico del Escritorio (2-JULIO-2024.md): qué contiene, si tiene 587 líneas y si corrió tests o el motor. No lo abrí.
- Que la Decision sea «de Aleks del 2026-12-06»: es del chat.
- Si alguien calculó D o alguna otra cifra de §3 con la tabla de trabajo que está fuera del repo.

### Lo más grave
El punto 3 de ADR-0101 no cuadra con HOLDOUT-EXPOSICIONES, y el propio encargo dice que eso es PARADA. Dice que la sesión vio la captura de la configuración, y la fila 236 dice que la copió sin abrirla. Dice que la grabación pausada está declarada en esas filas, y no aparece en ninguna. Además, D3 d) afirma que no se han mirado los valores de entryPrice e initialSL de enero, y la sesión los leyó todos: ahí está D. El punto 3 tampoco lo declara, ni que la voz de v23 cuenta cómo acabó cada operación. Con eso, la declaración de lo visto en la que se apoyan el punto 4 y MEDIDA-COSTES-2024.yaml queda incompleta, justo para las reglas sobre D (D = 0, la mediana). Hay además una contradicción interna: D3 c) pide al lector todos los días naturales y D4 solo los días de mercado; con lo segundo, una fila en un día que no es de mercado se pierde en silencio y solo la caza el recuento. Por último, la unidad de D (puntos, contra los pips de ADR-0100 §3 y PREMISA) pide un factor de conversión que no está en ningún yaml, cuando D4 prohíbe cifras dentro del guion.

### Mi exposición (lo que leí con cifras de enero de 2024)
- HOLDOUT-EXPOSICIONES.md, filas 212-237 enteras: la fecha mínima y la máxima de dateStart, las cifras del agregado del fotograma 17 (trades y PnL de cuatro días y sus medias), recuentos de filas y de días, el importe aproximado del stop, números de fila y fragmentos sin enero de las filas 193, 205, 206 y 238-242.
- knowledge/corpus/libros.yaml:84-104: los recuentos de la medida del huso de enero.
- VOZ-ENERO-2024.md, tramos :262-269, :558-597, :715-728 y :873-917 más las líneas de grep: los recuentos por causa, los Δ de los cuatro avisos, los números de las filas con aspa y frases de la voz sobre costes.
- RESPUESTAS-TRADER-2026-12-01.md:520-584: las 7 filas con día, hora y lado, y los literales de la configuración.
- ENTRADA-ENERO-2024.md, líneas de grep y :893-937: recuentos del huso, de filas y de laborables sin filas.
- VIDEO-ENERO-2024.md:98-111: filas y días.
- El encargo de respuestas-trader, :56-75 y :145-206.

Ningún libro, transcripción, fotograma, corpus/, data/, Escritorio ni holdout. No he copiado ninguna de esas cifras en este informe más allá de las 26/8/59 que ya trae el encargo.
