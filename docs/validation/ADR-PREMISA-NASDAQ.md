# ADR-PREMISA-NASDAQ · La salida C, resuelta, y el criterio con que se leerá el backtest en NAS100

> Informe de la rama `trabajo/adr-premisa-nasdaq`. Primero la base, los datos de Aleks y la fase 0;
> después lo hecho, las desviaciones y las negativas; y al final «Para la orden de cierre», el
> revisor y `## Estado`.

> **RECUADRO (2026-12-23, `trabajo/enmienda-premisa-nasdaq`).** Informe cerrado: el cuerpo no se toca; la
> regla de los meses, qué se hace con cada lectura y los límites de cuenta los cambia ADR-0103
> (`trabajo/enmienda-premisa-nasdaq`, 2026-12-23).

Rama `trabajo/adr-premisa-nasdaq`, abierta el 2026-12-21 desde `main` en 8ab8e8e9 (el commit de
estado sobre el merge 969cfa21 del tag `stable/F40o-restos-de-textos`). Encargo:
`docs/encargos/trabajo-adr-premisa-nasdaq.md`, recibido a las 17:30 de Lima (`date`). Tramo: R4.

## 1. La base

Comprobada con git antes del primer commit (skill `abrir-rama`, paso 1), a las 17:30 de Lima:

- `git rev-parse main origin/main` da `8ab8e8e9979a545a65b0d11c12fe1429665642e4` las dos veces;
  `git status --short`, vacío.
- `git rev-parse main^1 "stable/F40o-restos-de-textos^{commit}"` da `969cfa21b42a…` las dos veces; el
  tag está en origin. «Stable Main State», «Last Stable Commit» y el último `# Registro de cierre` de
  HISTORIA nombran ese mismo tag. No hay ningún `stable/F40p*` en origin.
- La CI de `main` sobre 8ab8e8e9, por la API de check-runs con el sha literal:
  `python completed success`, run 48925357031.
- `git branch --list -a`: solo `main`; `git ls-remote --heads origin`: solo `main`.
- `PROJECT_STATE.md`, 10.128 bytes y 2445 funciones de test; `docs/state/DEUDA.md`, 94 viñetas.
- El modelo es Opus 5.6 con esfuerzo alto, como pide el encargo.

La apertura, 8a2992c1 (`make check`: 4278 passed, 6 xfailed; `CONTRATO:` y `G2:` en verde; SELLO sobre el árbol 16206a51; pico 577 MiB).

## 2. Los datos de Aleks, copiados tal cual (ninguno es una medida de la sesión)

> - A1. Decisión con el trader (hablado, 2026-12-20): la barrera de costes es demasiada en la temporalidad de hoy; quieren evaluar un cambio que dé fidelidad y supere los costes. El mismo día eligió el Nasdaq en el CFD de FTMO (US100) frente al EURUSD en M5 y a los futuros, tras la comparación de costes del consultor, hecha con estimaciones.
> - A2. Lo que se le enseñó al trader (Aleks, 2026-12-05): en la reunión del 2026-11-23 le contó lo que pasaba, sin darle números. Si el 2026-12-20 o el 21 le dio alguna cifra nuestra: SIN RESPUESTA a la hora de este encargo.
> - A3. La configuración del trader en FX Replay (capturas del 2026-12-21, vistas por el consultor): activo NAS100 de Dukascopy (USATECHIDXUSD), cuenta de 100.000 USD, spread 1,5, comisión 0, apalancamiento 1:10, deslizamiento sin activar, velas suavizadas desactivadas, periodo del 2024-07-01 00:00 al 2024-07-31 23:59.
> - A4. El trader hizo en esa sesión una orden de prueba con el 0,5 % de riesgo, y la plataforma la rechazó por margen, por llevar un stop muy corto (captura del 2026-12-21, vista por el consultor). Sus cifras no se copian.
> - A5. La operativa del trader en el Nasdaq por escrito (temporalidades, horario, stop típico): SIN RESPUESTA a la hora de este encargo.
> - A6. Las reglas de «Cuándo vale» de D2 d) (el 50 % y el 10 %), la cuenta de D2 i) y la fecha tope del 2027-01-31 de D1.6 las propuso el consultor el 2026-12-12 y el 2026-12-21. Aleks las aprueba al ordenar esta rama, sabiendo que relajan la regla de tolerancia cero de VOZ-ENERO-2024.md y que se eligieron después de ver los recuentos de julio de 2026 y de enero de 2024.

El añadido del consultor, entero:

> AÑADIDO del consultor al encargo de trabajo/adr-premisa-nasdaq. Cópialo tal cual al encargo y al informe. No cambia ninguna regla de D2.
> - A7 (dato de Aleks, 2026-12-21, 17:26, con un guion del consultor fuera del repo, sin revisar por la sesión): stop estimado en el NAS100 en julio de 2024, trasladando la proporción entre el stop y las velas de M1 de 186 operaciones de EURUSD de construcción. Con la caja en M1: de 4 a 8 puntos de 07 a 15 hora de España, y de 14 a 24 de 16 a 22. Con la caja en M5: de 8 a 19 y de 33 a 52. Es una estimación del tamaño, no de resultados.
> - En D1, punto 9, detrás de «con stops del Nasdaq supuestos y no medidos», añade: «; el 2026-12-21, antes de escribir este ADR, se estimó además el tamaño del stop por horas con las velas de julio de 2024, sin ninguna operación ni resultado de NAS100».
> - Si el commit de D1 a D4 ya está hecho, no lo toques: déjalo escrito en el informe y en «Para la orden de cierre».

El añadido llegó en el mismo mensaje que el encargo, antes de escribir el ADR: su frase va en el punto
9 de la «Decision».

Y un dato más de Aleks, del 2026-12-21 a las 17:27, que llegó con la respuesta del consultor a la
revisión: el trader va a trazar la caja en M3. El consultor lo tenía desde esa hora y no lo puso en el
encargo; lo dice el recuadro de ADR-0102. No es una medida de la sesión.

El añadido A8, entero, a la vista de la sesión a las 18:17 (`date`), con la fase 0 ya escrita y su
`make check` en marcha, y antes del commit de D1 a D4:

> AÑADIDO A8 del consultor (2026-12-21), para trabajo/adr-premisa-nasdaq. Cópialo tal cual al final del encargo.
>
> Verifica primero que ADR-0039 §1 solo admite leer la columna de fechas antes de declarar un libro con una excepción por libro (sus NOTAS de ADR-0046, ADR-0078 y ADR-0100). Si no es así, para y dilo.
>
> Si es así:
> 1. La «Decision» de ADR-0102 gana un punto 11, literal: «La excepción de ADR-0039 §1 se extiende a los libros de NAS100 de este backtest (julio, abril, agosto y enero de 2024): Aleks lee solo su columna de fechas, la mínima y la máxima de dateStart, una vez y antes de declarar cada libro, para comprobar que no trae días de otros meses, y se declara el mismo día en HOLDOUT-EXPOSICIONES.md. Estos meses no se sortean.»
> 2. docs/adr/0039-ningun-libro-se-lee-sin-su-formato-y-su-huso.md gana una NOTA fechada con lo mismo, con la forma de las anteriores y sin tocar el cuerpo. Va en el mismo commit que D1, D2 y D3. Si ese commit ya está hecho, en uno nuevo, sellado.
> 3. El contrato añade ese fichero a rutas_permitidas en ese mismo commit.
>
> Nada más cambia.

Lo que pide verificar primero se cumple: ADR-0039 §1 no deja leer ningún libro sin declarar, y las
únicas tres excepciones son sus NOTAS, cada una para unos libros nombrados y solo para la columna de
fechas: la de ADR-0046 (marzo), la de ADR-0078 (julio de 2026) y la de ADR-0100 (enero y julio de
2024, del backtest con costes). Ninguna cubre los libros de NAS100. Se sigue, y va en el commit de
D1 a D4: el punto 11 de la «Decision», la NOTA y el fichero en `rutas_permitidas`.

## 3. 0.0 · Afirmaciones del consultor

Medidas por la sesión y, por separado, por el auditor-encargo (§5). Ninguna FALSA.

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | ADR-0101 es el último ADR y 0102 está libre | CIERTA | `ls docs/adr`: el último es 0101 |
| 2 | ADR-0099 §7: tres opciones, el plazo «hacia el 2026-12-03» y declarar lo visto | CIERTA | ADR-0099, líneas 192 a 200 |
| 3 | ADR-0098 §3: C manda sobre cualquier salida del pivote, y la sesión siguiente no se graba hasta un ADR de Aleks | CIERTA | ADR-0098 §3, la salida C y «Con el pivote de ADR-0093 §6» |
| 4 | `fb-2026-09-09-sesion-01-4418c127` existe, nadie lo supersede y lleva la frase; supersede a 6eceb844, al que todavía remite `instrumento` | CIERTA | su yaml; ningún registro lo nombra en `supersede`; `knowledge/spec/parametros.yaml:1815` |
| 5 | R7.2 pone oro y NASDAQ después de que el bot sea funcional | CIERTA | `docs/plan/HOJA-DE-RUTA.md:712` |
| 6 | Las claves del bloque rentabilidad y de META-TECHO-PAREJAS.yaml | CIERTA | las siete del bloque y las dos de `propios`, con ese nombre exacto |
| 7 | Las claves de MEDIDA-COSTES-2024.yaml | CIERTA | las ocho; `al_lector` cuelga de `dias_de_mercado` |
| 8 | −0,239 R en 191; todo_junto, +0,022 R, «no concluyente» por el R y «no gana» por ADR-0098 §2 | CIERTA | PUENTE-TECHO.md:464 y :473 |
| 9 | La respuesta de FTMO del 2026-11-27 sobre las órdenes solo para medir | CIERTA | ACTIVAR-RESPUESTAS-2026-12-02.md:761-765, parafraseada |
| 10 | VAD-JULIO.md: 24 operaciones de julio de 2026 sin comprobar | CIERTA | VAD-JULIO.md:371 y :380 |
| 11 | CLAUDE.md nombra los meses de 2024 en un párrafo, y MIRAR-EL-MATERIAL.md, en dos sitios | CIERTA | CLAUDE.md:180; MIRAR-EL-MATERIAL.md:124 y :137-138 |
| 12 | `test_adr.py` exige el índice exacto y las secciones de la plantilla | CIERTA | sus tests `test_el_readme_indexa_exactamente_los_adr_que_existen` y `test_every_adr_has_status_and_sections` |
| 13 | La regla de VOZ-ENERO-2024.md (hacia la 293) es de tolerancia cero, VIDEO-JULIO.md tiene una equivalente y ningún mes la ha cumplido | MATIZ | VOZ-ENERO-2024.md:293, exacta. La de VIDEO-JULIO.md (:1333 y :1376) no pide «ninguna operación del vídeo sin fila» y tiene una segunda vía por días. Que ninguno la cumplió es cierto |
| 14 | CONTRASTE-TRADER.md §6.6 deja lo enseñado SIN DETERMINAR y la consecuencia a este ADR; §6.3 trae la respuesta sobre los costes | CIERTA | :548-559 y :467-477 |

## 4. Las deudas que toca la rama

`grep` en `docs/state/DEUDA.md` por cada ruta permitida y cada pieza. El fichero está protegido en
esta rama: ninguna se paga aquí.

- Línea 24, el texto de julio provisional, que espera lo que el ADR de la salida C decida de S-14: el
  punto 8 de la «Decision» lo decide. Se deja; va en «Para la orden de cierre».
- Líneas 106 y 112, la prueba de FTMO: se dejan; van en «Para la orden de cierre».
- Líneas 80 (A-35, «a la sesión 9») y 66 (que cita S-14), añadidas tras el revisor (b4): lo mismo.
- Línea 104, el lector de libros salta sin contar una fila con la fecha vacía: no se paga; la hereda
  la rama de entrada del libro de NAS100, que contará filas.
- Línea 105, los documentos con fechas de días reservados que la guardia no cubre: no aplica; la
  rama los trata según LECTURA.md.
- `CLAUDE.md`, `MIRAR-EL-MATERIAL.md`, ADR-0100 y el índice de ADR: ninguna deuda abierta los nombra
  por lo que esta rama cambia.

## 5. El encargo frente al repo (auditor-encargo)

El auditor recibió la LECTURA del encargo copiada entera. Su informe, tal cual:

> ## Auditoría del encargo · trabajo/adr-premisa-nasdaq · 2026-12-21 (17:36 de Lima, `date`)
>
> Resumen: 42 afirmaciones; 30 correctas, 1 incorrecta, 11 con matiz. 9 herencias no recogidas. La única INCORRECTA es una atribución y no cambia ninguna decisión. Ninguna afirmación de la lista 0.0 es FALSA. Los problemas de fondo están en D2: siete casos sin salida o reglas que chocan, y tres pueden cambiar la lectura (H1, H2 y H3).
>
> Leído bajo `docs/runbooks/LECTURA.md` y la LECTURA del encargo: de ADR-0099, solo el §7; de ADR-0100, todo menos el §7; de ADR-0098, los §3 y §4. De HOLDOUT-EXPOSICIONES, solo la fila propia con `git diff -U0`. No abrí ADR-0092, ADR-0021, `libro.py` ni `ambiguedades.yaml`. De `test_guardia_claude.py`, solo recuentos.
>
> ### Afirmaciones
>
> **Lista 0.0 del encargo**
>
> | # | Afirmación | Veredicto | Evidencia |
> |---|---|---|---|
> | 1 | ADR-0101 es el último y 0102 está libre | CORRECTA | `ls docs/adr`; no existe `0102*` |
> | 2 | ADR-0099 §7: tres opciones, plazo «hacia el 2026-12-03», declarar lo visto | CORRECTA | 0099:192-200 |
> | 3 | ADR-0098 §3: C manda sobre el pivote y la sesión siguiente no se graba hasta un ADR de Aleks | CORRECTA | 0098, tramo 126-173: salida C y «Con el pivote de ADR-0093 §6» |
> | 4 | `fb-…-4418c127` existe, nadie lo supersede, lleva la frase y supersede a `…6eceb844`, al que aún remite `instrumento` | CORRECTA | `knowledge/feedback/2026-09-09-sesion-01/`: solo dos ficheros nombran 4418c127 o 6eceb844; `parametros.yaml:1815`. El propio registro dice que NO fija el instrumento |
> | 5 | R7.2 pone oro y NASDAQ después del bot funcional | CORRECTA | HOJA-DE-RUTA:712-722 |
> | 6 | Claves de `rentabilidad` y de META-TECHO-PAREJAS | CORRECTA | Existen con ese nombre exacto (`criterio_fidelidad.yaml`, bloque final; META, `propios`) |
> | 7 | Claves de MEDIDA-COSTES-2024 | CORRECTA | Existen las ocho; `al_lector` cuelga de `dias_de_mercado` |
> | 8 | Cifras del techo y de todo_junto, y sus dos lecturas | CORRECTA | PUENTE-TECHO:464 y :473 (incumple d), cumple e)) |
> | 9 | Respuesta de FTMO del 2026-11-27 | CORRECTA | ACTIVAR-RESPUESTAS-2026-12-02:761-765, parafraseada |
> | 10 | 24 operaciones de julio de 2026 sin comprobar | CORRECTA | VAD-JULIO:371 y :380 |
> | 11 | CLAUDE.md, un párrafo; MIRAR-EL-MATERIAL, dos sitios | CORRECTA | CLAUDE.md:180-185; MIRAR:124 y :137-138 |
> | 12 | `test_adr.py`: índice exacto y secciones | CORRECTA | También exige `status:` y que el `## Estado` empiece por ACTIVE o SUPERSEDED |
> | 13 | Tolerancia cero en VOZ-ENERO (hacia :293), equivalente en VIDEO-JULIO, y ninguno la cumple | MATIZ | VOZ:292-293, exacta. La de VIDEO-JULIO (§3.2, «F5») no pide «ninguna operación del vídeo sin fila» y tiene una segunda vía por días. Que ninguno la cumple, sí |
> | 14 | CONTRASTE-TRADER §6.6 y §6.3 | CORRECTA | :550-558 y :473-477 |
>
> **Base y contrato**
>
> | # | Afirmación | Veredicto | Evidencia |
> |---|---|---|---|
> | 15 | main y origin/main en 8ab8e8e9 sobre 969cfa21; ninguna otra rama | CORRECTA | `rev-parse`, `branch -a`, `ls-remote --heads` |
> | 16 | PROJECT_STATE 10.128 bytes y 2445; DEUDA 94 | CORRECTA | Sobre `main`; el estadiado de la rama pesa ya 10.314 |
> | 17 | Ninguna ruta protegida tapa una permitida | CORRECTA | `contrato.yaml` |
> | 18 | DEUDA, líneas 106 y 112, sobre la prueba de FTMO | CORRECTA | 106, el grabador; 112, las pruebas de la capa; las dos esperan «hacia el 2026-12-17», ya pasado |
>
> **D1, frase por frase**
>
> | # | Punto | Veredicto | Evidencia |
> |---|---|---|---|
> | 19 | 1 · «cambiar de objetivo y no parar», de la tercera opción | CORRECTA | 0099 §7 |
> | 20 | 1 · la segunda opción «compara al bot con el trader sobre días recientes» | MATIZ | §7 la define como «probar el bot sobre precios de FTMO grabados (la sombra en diferido de R7.3, con su condición de entrada reescrita)». Lo de los días recientes es de R7.3, no de §7 |
> | 21 | 1 · ADR-0098 §3 pide que el trader gane con nuestros costes | CORRECTA | 0098 §3, «C manda sobre cualquier salida del pivote» |
> | 22 | 2 · el plazo | CORRECTA | 0099 §7 |
> | 23 | 2 · «el 2026-12-05 se decidió esperar a julio de 2024» | MATIZ | El repo solo registra una decisión de Aleks de ese día sobre el reparto de ramas «mientras la fidelidad espera al ADR de la salida C y al backtest de julio» (LIMPIEZA-TESTS-CI:488). La decisión de esperar es dato de Aleks y conviene rotularla así |
> | 24 | 3 · la medida de ADR-0100 §3-§4 no se completa y enero no se mide solo | CORRECTA | Recuadros de 0100 §2; MEDIDA, `no_calcula` y `un_mes_solo` |
> | 25 | 4 · la frase del trader y R7.2 | CORRECTA | Filas 4 y 5 |
> | 26 | 5 · régimen de los meses y regla del material recibido | CORRECTA | 0100 §2; MIRAR:121-138 |
> | 27 | 5 · «relaja, a sabiendas, la tolerancia cero» | MATIZ | Relaja el recuento, pero sigue en cero para CONTRADICE y ENDURECE la tolerancia de entrada en proporción al spread (H1) |
> | 28 | 7 · 0,5 % y los dos límites | CORRECTA | `riesgo_por_operacion`; `perdida_diaria_max`, `perdida_total_max` |
> | 29 | 8 · deslizamiento, F17-ORDENES, S-14, A-16 y diferencias de spread sin combinar | CORRECTA | `deslizamiento: pendiente_F17`; F17-CORRIDA-HISTORIAL:779 y :819 dejaba la combinación a este ADR |
> | 30 | 8 · FundedNext «en ese mismo mensaje… las dos cosas siguen sin conciliar» | MATIZ | Cierto (:474), pero lo que la fuente deja sin conciliar es «1-c» frente al AUDIO de las 10:13 (:613-615) |
> | 31 | 8 · R17: «un stop más ancho lo reduce» | MATIZ | Sin fuente. R17 es la VARIACIÓN del tamaño frente al historial propio (FTMO-REGLAS:64), no el tamaño. A7 estima stops que cambian más del doble entre franjas, así que el lote variaría más, no menos, que los «10 a 25 lotes» consultados (ACTIVAR-RESPUESTAS, C.5, 3.b) |
> | 32 | 9 · «en un audio de ese día el trader menciona 191 operaciones» | MATIZ | Solo lo dice el ASR: nadie ha comprobado el audio escuchándolo y ninguna frase suya entra como literal (:530, :551) |
> | 33 | 9 · la lista de lo visto | MATIZ | Le faltan tres cosas: (a) los totales de los libros del trader vistos el 2026-11-24 (0100:34, que remite a su §7); (b) F17-CORRIDA-HISTORIAL §F6, que pide declarar CADA cifra de FTMO vista, no solo las diferencias de spread; (c) con el añadido, la frase «De NAS100: la configuración… y unas velas alrededor de la apertura» ya no es completa, porque A7 usó las velas de julio de 2024 |
> | 34 | 10 · lo que no cambia | CORRECTA | No nombra PUENTE-TECHO.yaml ni PREREGISTRO.md, que ADR-0100 sí nombraba |
>
> **D2, D3 y D4**
>
> | # | Afirmación | Veredicto | Evidencia |
> |---|---|---|---|
> | 35 | i) «La f) de ADR-0098» | INCORRECTA | La f) (cuenta SUSPENDIDA) es de ADR-0092 §3: META-TECHO:30 «a) a f) de ADR-0092 §3»; `cases/criterio_fidelidad.py:699` y :807. ADR-0098 solo la aplica |
> | 36 | i) d) y e) son más estrictas que la firma | CORRECTA | 0,03 y 0,06 frente a 5 % y 10 % |
> | 37 | i) `firma_huso_corte`, `firma_base_perdida_diaria`; j) `huso_operativa` | MATIZ | `firma_huso_corte` NO está en `parametros.yaml`: vive en `knowledge/cuentas/ftmo-2step-swing-100k.yaml:63`. Las otras dos sí están en el registro. El yaml debe decir el fichero |
> | 38 | b) `backtest_del_trader.condiciones.riesgo_por_operacion_pct` | CORRECTA | PREMISA-COSTES.yaml |
> | 39 | m) se hereda `control` tal cual | MATIZ | `control` se define con «p tal_cual menos c» (MEDIDA:58-62) y `c` es `c_pips`, la comisión del EURUSD (:54). Aquí c es 0: hay que decirlo o se hereda una cifra ajena |
> | 40 | l) apalancamiento de US100.cash sin comprobar | CORRECTA | El repo solo tiene 1:30 de forex (`firma_apalancamiento`) y ninguna cifra de índices |
> | 41 | D3: los tres sitios de los recuadros | CORRECTA | 0099 §7 y 0098 §3 acaban en su recuadro previo; 0100 §4 acaba en 187 |
> | 42 | D4: ningún test cita las frases que cambian | CORRECTA | `grep` de «backtest con costes» y «meses de 2024»: solo el docstring de `test_libros.py:168` y 1 coincidencia, por recuento, en `test_guardia_claude.py` (vetado, sin abrir). Los tests que leen CLAUDE.md (`test_revisor`, `test_sello_make_check`, `test_skills`, `test_ids_citados`) miran otras frases. No espero rotura; no lo ejecuté |
>
> ### D2: casos sin salida, ambigüedades y choques
>
> **Pueden cambiar la lectura**
>
> - **H1 · Una sola fila a más de 1,5 puntos invalida el mes.** La tolerancia nueva es igual al spread configurado (1,5). En enero era de 3 puntos de EURUSD contra un spread de 2, y aun así 1 de los 4 avisos leídos dio CONTRADICE, sin poder separar spread de deslizamiento (VOZ-ENERO-2024, «El Δ de la entrada» y PARADA final, 5). Con «ninguna fila en CONTRADICE», un efecto de la plataforma puede dejar los cuatro meses en «no válida».
> - **H2 · c) deja descartar un mes ya operado.** «Cuentan solo los meses hechos con la operativa del último escrito»: el trader conoce el resultado de julio, y si cambia de temporalidades en abril, julio sale sin leerse. Choca con a) y D1.5 («nunca por el resultado»). Salida posible, si el consultor quiere: manda el primer escrito, o el cambio abre otra medida.
> - **H3 · «Ninguna operación nombrada por la voz… queda sin fila».** No dice «llenada». Una orden cancelada, o rechazada por margen como la de A4, se nombra en voz y no tiene fila: invalidaría el mes.
>
> **Sin salida escrita**
>
> - **H4 · g), si el historial de US100.cash no cubre NINGÚN mes.** «La mayor de las medianas que sí haya» no existe, y «gana, PROVISIONAL» no se resuelve nunca. Tampoco se dice qué es «cubrir» (el criterio de `F17-HISTORIAL.yaml` es de EURUSD), ni con qué cuenta se lee, porque la prueba gratuita terminó.
> - **H5 · d) frente a j) y m).** d) deja «sin comprobar» las filas de una sesión sin grabar, pero j) acota los días a lo grabado, y el error heredado «una fila cuyo día no está entre los de mercado de su mes» (MEDIDA:78) pararía el comando. Hay que decir si ese error aplica.
> - **H6 · Un error (D igual a 0, por ejemplo) para el comando** y no dice qué pasa con el mes: ni «no válida» ni «insuficiente».
> - **H7 · Faltan definiciones.** Las filas «dudosas» de VOZ (hay APARECE y NO APARECE dudosas; d) solo nombra las débiles). Y m) no dice qué pasa con `manda`, `meses`, `cuando_vale`, `medidas`, `lectura`, `no_calcula` e `imprime`.
>
> **Solo matices**
>
> - Fallar d) o e) da «no concluyente», como en la tabla de ADR-0100 §4, y no «no gana» como en META-TECHO:31. No es contradicción si el yaml no remite a `lecturas` de META.
> - La cuenta de i) va sobre el capital inicial, y el registro dimensiona sobre `saldo_actual` (`base_calculo_riesgo`). Conviene llamarla aproximación.
> - El fallo de i) no debe imprimirse por mes: `no_imprime` prohíbe cifras de un mes solo.
> - No encontré ninguna cifra pre-registrada fijada con otro valor. La cascada de h) y k) cubre todos los casos de N y de número de meses.
>
> ### Lo que el repo pide y el encargo no recoge
>
> | # | Qué | Dónde lo pide |
> |---|---|---|
> | 1 | Fijar CON UN NÚMERO, antes de mirar, cuándo se lee el minuto. D2 d) usa «en otro minuto» sin fijarlo | VOZ-ENERO-2024:885; PREPARACION-JULIO-2024, «Lo que hereda…», 4 |
> | 2 | El resto de esa lista vale para la rama de entrada de NAS100: columna del control, minuto de escucha, `drive_id`, Analytics fuera, una rama o dos. Con julio de EURUSD congelado se queda sin dueño | PREPARACION-JULIO-2024, final (11 puntos) |
> | 3 | Decir QUÉ FALTA al escribir el ADR, y LEER los dos diagnósticos de ADR-0100 §5-§6. D1.9 los nombra como vistos, sin su lectura (DIAGNOSTICO-PREMISA:427-428). Cabe en las secciones que redacta la sesión | 0099 §7 y su recuadro |
> | 4 | `docs/sesion-9/PREGUNTAS.md`:9 y R4.6 dicen que la sesión 9 no se graba «hasta que el ADR resuelva la salida C». Con ADR-0102 esa condición se lee como CUMPLIDA, al revés de D1.3. PREGUNTAS.md no está en el contrato: a «Para la orden de cierre» | PREGUNTAS.md:8-10; HOJA, R4.6 «Depende de» y «Estado» |
> | 5 | El recuento de tests: `test_premisa_nasdaq.py` cambia las 2445 y `state check` lo exige en el MISMO commit de D1-D4 | `cli.py:109` y :137 |
> | 6 | La guardia ya da enero de 2024 por legible (`guardia.py:357`): un libro de NAS100 de ese mes no quedaría protegido al llegar. Julio, abril y agosto de 2024 no están en la lista | 0100 §2, «Cómo entra» |
> | 7 | ADR-0101 punto 2 (julio de 2024 en EURUSD) queda sin objeto y D3 no le pone recuadro ni nota en el índice; `scripts/README.md:135` también lo da por venidero | ADR-0101 |
> | 8 | Lo congelado va más allá de la lista del encargo: la A opcional de noticias, HER:27, R4.10 «Hecho cuando» y R5.1 a R5.6 | PROJECT_STATE, Next Action; HOJA |
> | 9 | La dependencia de R4.7 («una prueba gratuita viva para F17») no está cumplida. No bloquea, porque ADR-0099 §7 permite escribir «con lo que haya, diciendo qué falta», pero hay que decirlo | HOJA:445 |
>
> **El tramo.** R4 existe y su entrada es R4.7 (Refs `NA:F`), ABIERTA. Es lo que la Next Action F espera, y el encargo dice por qué ahora. Si es «la siguiente» según «Marcador» no puede saberse sin leerlo, y no lo leí.
>
> ### Comandos del encargo
>
> | # | Comando | ¿Existe y se ejecuta así? | Evidencia |
> |---|---|---|---|
> | 1 | `uv run botsito state check` | Sí | `cli.py` |
> | 2 | `uv run pytest …test_premisa_nasdaq.py …test_premisa_costes.py …test_adr.py -q` | Sí, cuando exista el primero | `tests/unit/` |
> | 3 | `make check > make-check.log 2>&1` | Sí, solo y en su llamada | CLAUDE.md, «Trampas medidas» |
> | 4 | `grep -n "^### "`, `grep -n "backtest con costes"`, `grep -n "Además, por ADR-0100"` | Sí; localizan lo que dicen | Ejecutados los equivalentes |
> | 5 | `git log --format="%h %cI"` | Sí | Ejecutado |
> | 6 | El push a `refs/heads/fix/adr-premisa-nasdaq` | Sin comprobar | No se ejecuta |
>
> ### Lo que no pude comprobar
>
> - A1 a A7 son datos de Aleks o del consultor. Las 186 operaciones de A7 no las encontré en los tres informes de la corrida, el puente y el diagnóstico, y el guion está fuera del repo.
> - El contenido de ADR-0092: sin contrastar, ADR vetado por LECTURA.md. Lo dicho de su §3 sale de `criterio_fidelidad.yaml`, META-TECHO y el código.
> - ADR-0100 §7, vetado: no sé si lo que falta en D1.9 está allí con más detalle.
> - Si los tests pasan con D4: no lancé ninguno, por el `make check` en marcha.
> - Negativas de la guardia a este auditor: dos, por la forma del comando, y ninguna rodeada. (1) Una asignación `F=$(…)` delante de un bucle: se renunció a esa forma y se leyó el fichero por su ruta. (2) `date` detrás de `sed`: se lanzó suelto, como la guardia indica.
>
> ### Lo más grave
>
> Ninguna cita de D1 obliga a parar, pero D2 no debería fijarse por sha256 sin que el consultor vea H1, H2 y H3. Con H1, una sola entrada desviada más que el propio spread anula un mes, y eso ya pasó en 1 de los 4 avisos de enero. Con H2, el trader, que conoce sus resultados, puede sacar un mes de la medida cambiando de temporalidades. Con H3, una orden rechazada y nombrada en voz invalida el mes. Además, H4 deja «gana, PROVISIONAL» sin salida si FTMO no tiene historial de esos meses, y «en otro minuto» sigue sin el número que VOZ-ENERO-2024:885 mandó fijar antes de mirar. H1 a H7 entran en el punto de decisión del encargo «que D2… deje un caso sin salida». Por la letra de D1 («si una no cuadra, punto de decisión»), también conviene llevarle las filas 31 (R17) y 33 (lo visto, incompleto), porque «Decision» es literal y la sesión no puede retocarla. Lo demás son matices de redacción.

Lo que se hace con cada hallazgo:

| Hallazgo | Qué se hace |
|---|---|
| Fila 35, «La f) de ADR-0098» es la f) de ADR-0092 §3 | El yaml la nombra por su origen. Es una atribución: la regla no cambia |
| Fila 37, `firma_huso_corte` vive en el perfil de la cuenta | El yaml dice el fichero |
| Fila 39, el control heredado lleva la comisión del EURUSD | El yaml dice que la c es la de aquí, 0 |
| Filas 20, 23, 27, 30, 31, 32 y 33 (matices de la «Decision») | La «Decision» es literal y no se retoca. Van al consultor en «Para la orden de cierre» |
| Herencia 3 (0099 §7: leer los dos diagnósticos y decir qué falta) | En «Problema que resuelve» del ADR |
| Herencia 5 (el recuento de tests) | En el commit de D1 a D4 |
| H1 a H7 y las demás herencias | «Decisiones de la sesión (sin parada)» y «Para la orden de cierre» |

## Decisiones de la sesión (sin parada)

De los puntos de decisión del encargo se da uno, en parte: H4, un caso de D2 sin salida escrita. La
sesión siguió, y abajo dice por qué. Uno por uno:

1. **Una cita de D1 que no cuadre con su fuente.** Todas existen y dicen lo que el punto les
   atribuye. Lo que el auditor señala son glosas o cosas que faltan, no citas falsas.
2. **Que D2 fije algo ya pre-registrado con otro valor.** No: ni la sesión ni el auditor encuentran
   ninguno.
3. **Que D2 deje un caso sin salida.** Se da en H4:
   - H1 (una fila a más de 1,5 puntos anula el mes), H2 (cambiar de temporalidades descarta un mes ya
     operado) y H3 (una orden nombrada en voz y no llenada, sin fila) tienen salida escrita: el mes es
     «no válida» y se repone. Son reglas del consultor que Aleks aprobó (A6) y que pueden salir
     caras, no huecos.
   - H4 (que el historial de US100.cash no cubra ningún mes) **no tiene salida escrita**: la lectura se
     queda en «gana, PROVISIONAL», el punto 6 de la «Decision» manda esperar a leer los costes, y aquí no
     se podrían leer nunca. La fecha tope tampoco lo cubre con claridad, porque «gana, PROVISIONAL» es
     una lectura. La fase 0 lo dio por cubierto, y estaba mal: lo cazó el revisor (b1), con el commit
     de D1 a D4 ya empujado.
   - H8 (las condiciones se ven, pero no son las pre-registradas) lo añade el revisor (b2): el mes
     saldría «comprobado» y se mediría con costes que no son los suyos. Es la regla literal de D2 d).
   - H5 y H6 (una fila fuera de los días grabados, o una D igual a 0): el encargo deja a la sesión
     decir, error por error, cuál aplica. Aplican los siete, como en MEDIDA-COSTES-2024.yaml: el
     comando para sin imprimir nada. Sin lectura, la salida es la del punto 6: decide Aleks, como
     tarde el 2027-01-31. Es una salida tosca, y se dice.
   - H7 (las «dudosas» y las claves que m) no nombra): una fila dudosa cuenta en el estado en que está,
     como en los recuentos de VOZ-ENERO-2024.md; y solo se hereda lo que m) nombra.
4. **Tocar una ruta protegida o un test que ya existe.** No hace falta.
5. **Que el libro llegue antes del commit de D1 a D4.** No ha llegado nada a la sesión.

Por qué se sigue en lugar de parar, también con H4: el pre-registro vale por su hora, y mientras nadie
abra el libro el consultor todavía puede enmendar el yaml a la vista, cambiando su sha256 en el
mismo commit. Parar dejaría el libro sin ninguna regla escrita antes. H4 solo muerde si la lectura es
«gana», y H8 se arregla con una línea: los dos van los primeros en «Para la orden de cierre».

Otras dos decisiones de la sesión: las rutas del yaml llevan el nombre corto de su fichero (premisa,
medida_2024, rentabilidad, meta, registro y perfil, definidos en su cabecera); y el test comprueba
que ninguna cifra pre-registrada esté copiada como valor.

## Lo hecho

| Commit | Hora de Lima | Qué |
|---|---|---|
| 8a2992c1 | 18:01:34 | la apertura, con la fila del día |
| 870a34f9 | 18:28:04 | la fase 0, con los datos de Aleks |
| 731a3ddf | 18:50:25 | D1, D2, D3, D4 y el añadido A8, en uno solo |
| 062eabe6 | 19:20:49 | el informe final de la primera entrega |
| 3dd0ff3a | 20:43:09 | la enmienda del pre-registro (E1, E2, E3) y la respuesta copiada al encargo |
| 3ce451ad | 21:05:28 | el informe con la respuesta del consultor: la entrega |
| el que lleva este texto | en el mensaje final | el PASO 1 de la orden de cierre, con la segunda enmienda |

`make check` del tercero: 4289 passed, 6 xfailed; `CONTRATO:` (16 ficheros) y `G2:` en verde; SELLO sobre el árbol
662bd80e; pico 584 MiB. Los dos anteriores: 4278 passed, 6 xfailed cada uno, con SELLO.

**El pre-registro que vale es el de la segunda enmienda**, la del PASO 1 de la orden de cierre, con el
yaml en sha256 `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`; su sha y su hora, en
el mensaje final y en git, porque este informe va dentro de ese commit.

**El de la primera enmienda**: 3dd0ff3a, 2026-12-21T20:43:09-05:00, empujado a
`refs/heads/fix/adr-premisa-nasdaq` antes de las 20:43:13 (`date`), con el yaml en sha256
`31929d85be36318e0ec0a9c793a1538dfafb12cc1db5e677b0995a9f63b8b331`. Lo que sigue en esta sección es de
la primera versión.

**La hora del primer pre-registro**: 731a3ddf, 2026-12-21T18:50:25-05:00 (`git log -1 --format="%h %cI"`),
empujado a `refs/heads/fix/adr-premisa-nasdaq` antes de las 18:50:37 (`date`); `git ls-remote` da en
origin ese mismo commit. A esa hora no había llegado a la sesión ningún libro del trader.

Cómo quedó cada decisión:

- **D1**: `docs/adr/0102-la-salida-c-cambia-de-objetivo-y-la-premisa-se-mide-en-el-nasdaq.md`. Los
  puntos 1 a 10 los sacó un guion del texto del encargo, sin teclearlos; la frase del añadido va en el
  punto 9 y el punto 11 es el del A8. Las secciones de fuera de la «Decision» dicen que las cifras de
  (a), (b) y (c) son estimaciones del consultor sin medir, y no copian ninguna; y dicen qué falta, como
  pide ADR-0099 §7.
- **D2**: `docs/plan/PREMISA-NASDAQ.yaml`, sha256
  `86627e16b3cee354bad7a25087ed289f4661d44bb8b2dc19c89fdba055b8b179`, fijado por
  `tests/unit/test_premisa_nasdaq.py` (siete funciones, once casos). Lo pre-registrado se nombra por su
  clave; las únicas cifras propias son las del encargo.
- **D3**: los tres recuadros, con el texto del encargo, detrás de los que ya había; y el índice, con la
  fila de 0102 y la nota en las de 0098, 0099 y 0100.
- **D4**: la frase de `CLAUDE.md` y las dos de `docs/runbooks/MIRAR-EL-MATERIAL.md`. Ningún test cita
  las frases que cambian, y ninguno rompió.
- **A8**: el punto 11 de la «Decision», la NOTA del 2026-12-21 en ADR-0039 §1 y el fichero en
  `rutas_permitidas`. No cambió nada más; el sha256 del yaml es el de antes del A8.
- `PROJECT_STATE.md`: de 2445 a 2452 funciones de test.

Los tests, vistos en rojo antes de entrar, en una copia fuera del repositorio con estos cambios a la
vez: el mínimo de encontradas de 50 a 40, `registro huso_operativa` con otro nombre, el error de la D
igual a 0 quitado, saltos CRLF en el yaml, y los meses de la extensión en otro orden en el ADR. Once en
rojo (91,72 s); con los ficheros buenos, once en verde (2,54 s).

| Test | Por qué se puso en rojo |
|---|---|
| `test_el_yaml_es_el_pre_registrado` | otro sha256. También con el yaml bueno y el hueco del sha sin rellenar en el test: solo él en rojo |
| `test_el_yaml_va_con_saltos_lf` | los CRLF |
| `test_las_reglas_son_las_de_la_decision` | el 40 en lugar del 50 |
| `test_las_claves_a_las_que_remite_existen` | la clave que no existe |
| `test_cada_error_de_la_medida_de_2024_tiene_su_veredicto` | falta un error |
| `test_el_yaml_y_el_adr_no_se_separan` | el orden de los meses en el ADR |
| `test_una_regla_cambiada_rompe`, sus cinco casos | con CRLF no encuentran la línea que cambian. Lo que prueban de verdad es lo contrario: en verde, cada uno cambia una regla del yaml bueno (el porcentaje, los meses, el orden, una cifra copiada, lo heredado) y exige que la comprobación la nombre |

En `main` no hay con qué compararlos: el yaml, el ADR y el test son nuevos.

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | `/model`, `abrir-rama`, encargo tal cual, tag sin crear | Hecho | §1; `docs/encargos/trabajo-adr-premisa-nasdaq.md`; ningún `stable/F40p*` |
| 2 | ADR-0102 en bloques `ids-inexistentes`, y fuera todos en el commit que crea el ADR; ni PROJECT_STATE ni la fila lo nombran antes | Hecho | dos bloques, encargo e informe, que salen en 731a3ddf |
| 3 | La base, con git | Hecho | §1 |
| 4 | Los datos de Aleks, tal cual | Hecho | §2 |
| 5 | El contrato, con sus rutas y comprobaciones | Hecho | `contrato.yaml`; ninguna protegida tapa una permitida (§5, fila 17) |
| 6 | La LECTURA, y copiada entera al auditor y al revisor | Hecho | §5; «El informe del revisor» |
| 7 | Qué no cambia | Hecho | `git diff --stat main...HEAD`: solo rutas permitidas; de ADR-0039, 0098, 0099 y 0100, solo líneas añadidas |
| 8 | D1, con la «Decision» literal y las citas comprobadas antes | Hecho | §3, §5 y «Lo hecho» |
| 9 | D2, con su test que rompe, sin copiar lo pre-registrado | Hecho | «Lo hecho» |
| 10 | D3 y D4, en el mismo commit | Hecho | 731a3ddf |
| 11 | Antes de D4, `grep -l` de quién cita esas frases en tests | Hecho | §5, fila 42 |
| 12 | Fase 0: 0.0 en tabla, fila del día, deudas por `grep`, auditor | Hecho | §3, §4 y §5; la fila, en la apertura |
| 13 | Los puntos de decisión | Hecho de otra forma | H4 era uno y no se paró: desviación 6 |
| 14 | Los commits, cada uno sellado, en su orden | Hecho | «Lo hecho»; el del informe final es el siguiente |
| 15 | El push a `fix/` en cuanto estuvo D1 a D4, con sha y hora | Hecho | «Lo hecho» |
| 16 | El informe, con todas sus secciones, y «Para la orden de cierre» sin tocar nada | Hecho | este documento |
| 17 | El revisor, con lo que tiene que mirar sobre todo | Hecho | «El informe del revisor» |
| 18 | El añadido (A7 y la frase del punto 9) | Hecho | §2; ADR-0102, punto 9 |
| 19 | El A8: verificar ADR-0039 §1, punto 11, NOTA y contrato | Hecho | §2; 731a3ddf |

## Desviaciones

1. **La f) de los límites de cuenta.** D2 i) la llama «la f) de ADR-0098»; es de ADR-0092 §3 y
   ADR-0098 solo la aplica (§5, fila 35). El yaml la nombra por ADR-0092 §3. La regla es la misma.
2. **`firma_huso_corte` no está en el registro de parámetros**, sino en el perfil de la cuenta. El yaml
   lo dice («perfil»).
3. **El control heredado lleva c = 0.** `control` de MEDIDA-COSTES-2024.yaml resta la comisión del
   EURUSD; heredarlo sin decirlo traería una cifra de otro mercado.
4. **Nombres cortos en el yaml** (premisa, medida_2024, rentabilidad, meta, registro y perfil) en lugar
   de la ruta en cada clave; su cabecera los define.
5. **La fase 0 es de antes del A8.** El informe de la fase 0 ya estaba en su `make check` cuando llegó;
   por eso entra en el commit siguiente, que es el que el propio A8 pide.
6. **H4 era un punto de decisión y la sesión no se detuvo.** La fase 0 creyó que tenía salida; no la
   tiene. «Decisiones de la sesión», punto 3.
7. **Tres errores heredados van abreviados en el yaml** (el quinto, el sexto y el séptimo): llevan el
   principio de su texto. En el quinto queda fuera «o una D que no da un número entero de puntos». El
   veredicto, «sí», es del error entero, como los otros, pero el yaml no lo deja claro (b3). No se
   corrige aquí para no mover el pre-registro por una aclaración: va en «Para la orden de cierre».
   (Corregido después: Y12 e Y13 de la respuesta del consultor.)
8. **Una frase de ADR-0102, fuera de la «Decision», cambió después de 731a3ddf** (a1): decía que el
   trader calca mejor en el Nasdaq, y solo dijo que ampliaría ahí si la operativa se puede calcar.

## Negativas de la guardia

| Hora (`date`) | Comando | Lo que dijo | Lo que se hizo |
|---|---|---|---|
| 17:30:56 | `git checkout -b …` seguido de un `grep -c` cuya ruta salía de `$(ls -t …)` | el argumento se construye al ejecutarse | rutas literales, cada orden en su llamada (lo que propone) |
| 17:31:49 | `cp`, `sed -i '304r …'` sobre HOLDOUT-EXPOSICIONES.md y dos órdenes más | un programa de `sed` fuera de lo admitido | la forma que propone: un guion escrito con Write y lanzado en otra llamada, que deja su salida fuera del repo sin imprimir ninguna línea; luego `cp` |
| 17:36:00 | un `grep` seguido de `date` | `date` es una ejecución y llevaba otra orden delante | `date`, en su llamada |
| 17:40:23 | `uv run pytest` del test nuevo, en una copia fuera del repo | el código nombra la carpeta «.», que contiene material protegido (el test buscaba el ADR con `glob`) | la forma que propone: rutas literales; el test nombra el ADR por su ruta entera |

El auditor tuvo dos más, por la forma del comando, y el revisor cuatro (tres en la primera pasada y una
en la segunda); cada uno las cuenta en su informe, y ninguno las rodeó. En la enmienda, el revisor tuvo
dos más, también de forma y contadas en el suyo; la sesión, ninguna.

## Lo que no pude medir

- A1 a A7 son datos de Aleks: ni las capturas ni el guion de A7 están en el repo.
- ADR-0092, ADR-0021 y el §7 de ADR-0100: sin contrastar, vetados por LECTURA.md o por el encargo.
- La decisión del 2026-12-05 de esperar a julio de 2024 (punto 2 de la «Decision»): el repo solo
  recoge ese día que la fidelidad «espera al ADR de la salida C y al backtest de julio de 2024»
  (LIMPIEZA-TESTS-CI.md, «La excepción a RUMBO-2026-11.md §6»). Es dato de Aleks.

## Para la orden de cierre

Son propuestas: nada de esto está tocado. Cada línea es una.

**Lo que el consultor decide antes de que alguien abra el libro** (el yaml todavía se puede enmendar a la
vista, con su sha256 y en su commit):

> **DECIDIDAS las seis (1 a 6) por la respuesta del consultor del 2026-12-21**, aplicadas en
> 3dd0ff3a: «Respuesta del consultor y cómo se aplicó». El texto de abajo es el de la primera entrega.

1. H4, un caso sin salida: si el historial de US100.cash no cubre ningún mes, «gana, PROVISIONAL» no se
   resuelve nunca. Falta decir qué es «cubrir», con qué cuenta se lee (la prueba gratuita terminó) y
   qué pasa si no hay historial. Propuesta: sin ningún mes cubierto, decide Aleks con un ADR.
2. H8, que tiene salida pero mide mal: la quinta condición pide que el spread, la comisión y el riesgo se vean, no que sean los
   pre-registrados. Un mes con otro spread saldría «comprobado» y se mediría como si fuera 1,5. Para
   enero de 2024 había salida (ADR-0100 §2, recuadro del 2026-12-06). Propuesta: si dicen otra cosa, el
   mes es «no válida».
3. H1: una sola fila con la entrada a más de 1,5 puntos anula el mes, y la tolerancia es igual al spread
   configurado. En enero de 2024, con tolerancia de 3 puntos de EURUSD y spread de 2, los cuatro avisos
   leídos se desviaron 0, 0, 2 y 10 puntos: el CONTRADICE no fue un roce, sino cinco veces el spread.
   Un efecto así de la plataforma podría anular los cuatro meses. Propuesta: que CONTRADICE por precio
   tenga un máximo, como NO APARECE; una tolerancia algo mayor no habría salvado ese caso.
4. H2: si el trader cambia de temporalidades entre julio y abril, julio sale sin leerse, con su
   resultado ya conocido por el trader. Choca con «nunca por el resultado». Propuesta: que mande el
   primer escrito, o que el cambio abra otra medida.
5. H3: «ninguna operación nombrada por la voz queda sin fila» incluye una orden nombrada y no llenada, o
   rechazada por margen como la de A4. Propuesta: «nombrada como llenada».
6. H5, H6 y H7: una fila de un día sin grabar, o una D igual a 0, para el comando y no dice qué pasa con
   el mes (propuesta: «no válida» y se repone); las filas «dudosas» no se nombran; y «en otro minuto» no
   dice con qué número se lee el minuto, que VOZ-ENERO-2024.md:885 mandaba fijar antes de mirar
   (propuesta: lo fija el encargo de la rama de entrada). Y, si se enmienda el yaml, de paso: el quinto
   error entero (desviación 7) y su cabecera, que da por propuestas el 2026-12-12 y el 2026-12-21 todas
   las reglas, cuando A6 solo lo dice de tres (a2).

**La hoja de ruta:**

7. R4.6, Estado: CONGELADA por ADR-0102, punto 3; la sesión 9 no se graba y reabrirla pide un ADR. Su
   «Depende de: para grabar, R4.7» sobra: con R4.7 hecha se leería como cumplida.
8. R4.7, Estado: HECHA (`trabajo/adr-premisa-nasdaq`; ADR-0102). Tiene que perder `NA:F` de sus Refs en
   el mismo commit: `tests/unit/test_hoja_de_ruta.py` no deja una entrada HECHA con una letra viva. Y
   decir que se cerró sin F17 (deslizamiento, sin vía) ni la lectura de EURUSD.
9. R4.10, Estado: CERRADA SIN MEDIR por ADR-0102, punto 3; julio de 2024 en EURUSD no se hace, enero no
   se mide solo, y ya no se le pide al trader la grabación de enero. Su «Hecho cuando» no llegará.
10. Entrada nueva, R4.11 · El backtest del trader en NAS100 (Refs `NA:F · ID:ADR-0102`): depende del
    escrito de su operativa, de la declaración de que no operó el mes y del libro, que entra SIN ABRIR.
11. R7.2: el NASDAQ se adelanta solo para medir la premisa (ADR-0102, punto 4); el oro y todo lo demás de
    la entrada quedan como están.
12. A.5: el deslizamiento de F17 queda sin vía decidida (ADR-0102, punto 8); la prueba gratuita terminó
    el 2026-12-11 (dato de Aleks y del consultor), y era donde corría el grabador.
13. R2.3: congelada; no se vuelve a pedir la exportación de agosto en EURUSD (con NA:Q).
14. R2.4: ya está HECHA; solo se le añade que las 24 sin comprobar son límite declarado (punto 8).
15. R5 (R5.1 a R5.6): congelado, las seis entradas; los meses reservados siguen reservados. R5.7 está HECHA.
16. R7.3: congelada; ADR-0102, punto 1, no elige la sombra en diferido.
17. A.2: entran las respuestas de FTMO del 2026-12-11, que traerá la orden; y la pregunta nueva, si se
    quiere: apalancamiento, comisión y horario de US100.cash.
18. A.3: ya está HECHA; la agenda pasa a ser la del NAS100 (el escrito de la operativa y la declaración).

**La Next Action:**

19. F: sale lo de grabar la sesión 9 y la rama de julio de 2024 en EURUSD; entra «el backtest del trader
    en NAS100 (ADR-0102, PREMISA-NASDAQ.yaml): falta el escrito de su operativa, la declaración y el libro
    de julio de 2024, SIN ABRIR». La línea base y el pivote se quedan como la foto en que se congeló.
20. G: congelada; no se le pide febrero al trader ni se abre la rama del comando de F26. El PREREGISTRO y
    la puerta no cambian.
21. I: congelada; diciembre de 2025 sigue SIN ABRIR y fuera del repo.
22. M: sin objeto, como estaba; congelada con el EURUSD.
23. N: el calendario de cierres cubre hasta el 2026-10-07; congelada mientras no corra nada nuevo. Si vale
    para US100.cash lo mira la rama que lo use.
24. Q: congelada; no se vuelve a pedir la exportación de agosto.
25. A (las noticias), que el encargo no nombraba: congelada, porque sirve a los meses de EURUSD.
26. D no se congela: es de la guardia.
27. Heredado 6 (febrero no se toca): sigue vigente tal cual; congelar no lo libera.
28. Heredado 7 (junio, la guardia y los once días): congelado, sin cambio en lo reservado.
29. Heredado 8 (los 4 `dev` de septiembre): congelado; no se escribe ese encargo.
30. Heredado 9 (volver a descargar un mes rompe `kit build`): sigue vigente, y la rama de entrada de
    NAS100 lo mira antes de bajar velas nuevas.
31. Heredado 27 (dos preguntas a FTMO): no se congela; valen para la cuenta, no para el mercado.

**La deuda** (números de línea de `docs/state/DEUDA.md` de hoy):

32. Línea 24, julio provisional: ADR-0102 ya decidió S-14 (límite declarado, sin rama), pero el texto que
    cita a T sigue sin reescribir, en `knowledge/`. Propuesta: no sale; pasa a decir eso, con dueño.
33. Línea 106, el grabador: la prueba terminó el 2026-12-11, desactivada por no abrir ninguna operación
    en 7 días (dato de Aleks y del consultor). Su plazo ya pasó: espera a otra prueba, si la hay.
34. Línea 112, las pruebas de la capa: lo mismo.
35. Entra: la lista «Lo que hereda la rama de entrada de julio de 2024» (PREPARACION-JULIO-2024.md) se
    queda sin dueño; la hereda la rama de entrada de NAS100, con el número del minuto.
36. Entra: la guardia ya da enero de 2024 por legible, así que un libro de NAS100 de ese mes no estaría
    protegido al llegar; julio, abril y agosto de 2024 no están en su lista. Dueño: la rama de entrada.
37. Entra: textos que ADR-0102 deja viejos y esta rama no podía tocar: `docs/sesion-9/PREGUNTAS.md`:8-10
    («no se graba hasta que el ADR resuelva la salida C», que ahora se lee como permiso), ADR-0101 punto 2
    y `scripts/README.md`:135.
38. Línea 80, A-35 «a la sesión 9 (R4.6)»: esa sesión ya no se graba. Propuesta: «congelada por
    ADR-0102, punto 3»; A-35 sigue ABIERTA y bloqueante.
39. Línea 66: el `no_trade` por ausencia se queda, porque ADR-0102 no lo decide; su mitad de S-14 pasa a
    límite declarado (ADR-0102, punto 8).

**ERRORES-RECURRENTES.md, la fila** (la escribe `cerrar-rama`, con los hallazgos del revisor y los del
consultor después). Errores del consultor, los del encargo: supuso stops de unos 20 puntos en el Nasdaq
sin preguntarlos ni medirlos; leyó mal una captura y dijo a Aleks que el trader arriesgaba el 1 % cuando
era el 0,5 %; propuso un límite diario del 3,5 % para subir el riesgo sin ver que el repo ya tenía otro
pre-registrado; y en el borrador citó un registro supersedido y negó que hubiera una regla de
«comprobado», los dos cazados por su auditor. De la sesión: la negativa de `date` detrás de otra orden, un
descuido ya conocido.

**Matices de la «Decision»**, que es literal y no se retocó: «días recientes» es de R7.3 y no de ADR-0099
§7 (punto 1); la decisión del 2026-12-05 de esperar a julio es dato de Aleks, no del repo (punto 2); la
tolerancia cero se relaja en el recuento, pero sigue en cero para CONTRADICE (punto 5); «un stop más ancho
lo reduce», de R17, no tiene fuente, y A7 apunta a tamaños que varían más (punto 8); las 191 operaciones
del audio solo las dice la transcripción automática (punto 9); y la lista de lo visto no nombra los totales
de los libros vistos el 2026-11-24 ni las demás cifras de FTMO de F17-CORRIDA-HISTORIAL.md §F6 (punto 9).

## Respuesta del consultor y cómo se aplicó

Pegada por Aleks el 2026-12-21 y vista por la sesión a las 20:18 (`date`). Tal cual:

> Modelo: Opus · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA REVISIÓN de trabajo/adr-premisa-nasdaq (2026-12-21), aprobada por Aleks al pegarla. La rama NO se cierra todavía: primero se enmienda el pre-registro, antes de que llegue ningún libro. Copia esta respuesta TAL CUAL al final del encargo y en el informe, antes de «## El informe del revisor».
>
> ANTES DE NADA: si a esta sesión o a la carpeta de Aleks ha llegado algo del backtest del trader en NAS100 (libro, vídeo o capturas nuevas que no sean de la configuración), PARADA: no lo abras y dilo. Si algo de esta respuesta no cuadra con el repo, PARADA.
>
> LECTURA: la de siempre (docs/runbooks/LECTURA.md) y la del encargo. No se levanta ningún veto nuevo.
>
> DECISIONES SOBRE LAS PROPUESTAS 1 A 6
> 1. Costes reales sin historial (H4): aceptada. Sin ningún mes cubierto, o sin vía para leer el historial un mes después de un «gana», la lectura se queda en PROVISIONAL, no se migra y decide Aleks con un ADR. «Cubrir» queda definido ya, con las cifras de F17-HISTORIAL.yaml. (Y7)
> 2. Condiciones distintas (H8): aceptada para el spread, la comisión y el deslizamiento, porque cambian la medida. Lo que se ve manda sobre lo que se dice, y un lapsus de voz no anula. El riesgo se anota y nunca anula, porque R sale de los precios. (Y6)
> 3. Tolerancia de la entrada (H1): la tolerancia sigue en 1,5 puntos. Una fila que casa en dirección y hora, y cuya entrada se desvía más de eso pero no más de su propia D, es ENTRADA DESVIADA: cuenta como encontrada y se admite hasta el 10 % de las filas con entrada legible, y una siempre. Más allá de la D es CONTRADICE, que sigue en cero. (Y5)
> 4. Cambio de temporalidades (H2): manda la operativa del primer mes comprobado, no la del último escrito. Eso protege el primer mes frente a un cambio posterior. No protege los siguientes: por eso junto a toda lectura se listan los meses que no valieron, y si más de uno cae por algo que depende del trader (lista cerrada en Y16), un «gana» pasa a «no concluyente». (Y4 e Y16)
> 5. Órdenes no llenadas (H3): aceptada. (Y5)
> 6. Definiciones (H5, H6 y H7):
>    - Los días van del primero al último que el trader diga que grabó o que tenga fila, lo que abarque más. Un mes a medias no se lee hasta que se termine. (Y8 e Y9)
>    - Una D igual a 0 sale contada, como las que no llevan stop inicial; si entre las dos pasan del 5 % del mes, no vale. (Y10 e Y11)
>    - Si el comando para, primero se miran la declaración y la escala. Si es del libro, se pide una sola exportación más, y no puede cambiar nada salvo el error. (Y14)
>    - APARECE dudosa va a sin comprobar; NO APARECE dudosa cuenta como NO APARECE. (Y5)
>    - La hora se fija ahora y no en la rama de entrada, por un dato de Aleks del 2026-12-21, 17:27: el trader va a trazar la caja en M3. En M3 no se lee el minuto, y «en otro minuto» anularía meses buenos. (Y5)
>    - El quinto error entero (Y12 e Y13) y la cabecera (Y15).
> 7. Una del consultor, que no estaba en la lista: un mes que el trader recorrió para elegir la operativa se salta, como uno ya operado. Lo declara antes de empezar cada mes; en julio, antes de terminarlo. Una declaración tardía no lo salta, pero si reconoce que lo operó o lo recorrió antes, un «gana» que lo incluya pasa a «no concluyente». Sin declaración no se abre el libro. (Y1 a Y3)
>
> LO VISTO AL DECIDIRLO: los recuentos de julio de 2026 y de enero de 2024, y los cuatro avisos de enero (VOZ-ENERO-2024.md, «El Δ de la entrada»). De NAS100, lo que ya dice el punto 9 de la «Decision» y la caja en M3. Los porcentajes, los márgenes y los topes nuevos son propuestas del consultor, no medidas. Va al informe tal cual.
>
> E1 · docs/plan/PREMISA-NASDAQ.yaml. 16 sustituciones literales; cada texto viejo aparece una sola vez. Aplicadas todas sobre el yaml de 731a3ddf, al consultor le da este sha256: 31929d85be36318e0ec0a9c793a1538dfafb12cc1db5e677b0995a9f63b8b331. Compruébalo. Si te da otro, PARADA y dime en qué difiere.
>
> Y1 · SUSTITUYE
>   condicion: ninguno operado antes por el trader en NAS100, declarado por él por escrito antes de que se abra el libro
> POR
>   condicion: ninguno operado antes por el trader en NAS100, ni recorrido en el replay, entero o en parte, para elegir la operativa o las temporalidades; la orden de prueba rechazada del 2026-12-21 no cuenta
>   la_declara: el trader, por escrito, antes de empezar cada mes; en julio, que ya está en marcha, en respuesta a la pregunta de Aleks y antes de terminar el mes y de entregar nada
>   declaracion_tardia: la que llega con el mes ya empezado (en julio, ya terminado) no lo salta; el mes se mide y se dice, y si reconoce que lo operó o lo recorrió antes, una lectura gana que lo incluya pasa a no_concluyente
>   sin_declaracion: en un sentido o en otro, no se abre el libro
>
> Y2 · SUSTITUYE
>   relaja: ADR-0100 §2, que pedía esa declaración antes de empezar; julio ya está en marcha
> POR
>   relaja: ADR-0100 §2, que pedía esa declaración antes de empezar, y solo para julio
>
> Y3 · SUSTITUYE
>   ya_operado_en_nas100: se salta y entra el siguiente de la lista
> POR
>   ya_operado_o_recorrido_en_nas100: se salta y entra el siguiente de la lista
>
> Y4 · SUSTITUYE
>   cambia_entre_un_mes_y_otro: lo dice en un escrito nuevo; cuentan juntos solo los meses hechos con la operativa del último escrito, y los demás se tratan como no válidos y se reponen
> POR
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; un mes hecho con otras temporalidades es no válida en esta medida y se repone; medir la operativa nueva pide otra medida con su ADR, que nombra los meses de esta y su lectura, si la hay
>
> Y5 · SUSTITUYE
>   estados: los de VOZ-ENERO-2024.md (su §3.0), con la tolerancia de aquí en lugar de la de 3 puntos en todos ellos
>   tolerancia_entrada_puntos_del_indice: "1.5"
>   contradice: aparece con otra dirección, en otro minuto o con la entrada a más de tolerancia_entrada_puntos_del_indice
>   encontradas: COINCIDE y APARECE, con o sin entrada legible, también las débiles, que además se cuentan aparte
>   comprobado_si_se_cumplen_las_cinco:
>     sin_fila: ninguna operación nombrada por la voz o vista llenada en el vídeo queda sin fila
>     contradice: ninguna fila en CONTRADICE
> POR
>   estados: los de VOZ-ENERO-2024.md (su §3.0), con la tolerancia de aquí en lugar de la de 3 puntos y margen_de_hora en lugar del mismo minuto y de «la hora a ojo»; CONTRADICE es la de aquí
>   una_a_una: cada operación del vídeo casa con una sola fila, la más cercana en hora de su día y su dirección, y cada fila con una sola operación
>   tolerancia_entrada_puntos_del_indice: "1.5"
>   margen_de_hora:
>     se_lee: en el gráfico donde traza la caja, nunca en el de la liquidez ni en el del sesgo; de la vela de la entrada a la vela que contiene dateStart
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma o la dice la voz
>     en_el_eje_contando_velas: una vela, si las velas se distinguen y se cuentan desde la marca más cercana
>     en_el_eje_sin_contar_velas: la distancia entre dos marcas, si es de 15 minutos o menos; si es mayor, la hora no se lee y la fila queda sin comprobar
>   contradice: aparece con otra dirección, a más de margen_de_hora, o con la entrada legible más allá de entrada_desviada
>   entrada_desviada: la dirección y la hora casan y la entrada legible está a más de tolerancia_entrada_puntos_del_indice, pero a no más de la D de esa fila; no es CONTRADICE, cuenta como encontrada y se cuenta además aparte; una fila sin stop inicial o con D igual a 0 que pase de la tolerancia queda sin comprobar
>   encontradas: COINCIDE, APARECE, con o sin entrada legible, y ENTRADA DESVIADA, también las débiles, que además se cuentan aparte
>   dudosas: una APARECE dudosa va a sin comprobar; una NO APARECE dudosa cuenta como NO APARECE
>   comprobado_si_se_cumplen_las_seis:
>     sin_fila: ninguna operación que la voz dé por llenada o que se vea llenada en el vídeo queda sin fila; una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte
>     contradice: ninguna fila en CONTRADICE
>     entrada_desviada: {maximo_pct_de_las_filas_con_entrada_legible: 10, se_admite_siempre: una sola aunque pase de ese porcentaje}
>
> Y6 · SUSTITUYE
>     condiciones: el spread, la comisión y el riesgo se ven o se dicen al menos una vez en el mes
> POR
>     condiciones: el spread y la comisión de la sesión se ven o se dicen al menos una vez en el mes, en el vídeo, en la voz o en la captura de su configuración, y son los de condiciones, también el deslizamiento si se ve; lo que se ve manda sobre lo que se dice, y una mención suelta o sin unidad se anota y no anula; el riesgo se anota, y ni otro riesgo ni que falte anulan, porque R sale de los precios
>
> Y7 · SUSTITUYE
>   mientras_no_este_leido: una lectura gana es «gana, PROVISIONAL»
> POR
>   mientras_no_este_leido: una lectura gana es «gana, PROVISIONAL»
>   cubrir: que el mes cumpla cubre_si a_minutos_con_tick y b_huecos de docs/plan/F17-HISTORIAL.yaml, con sus cifras, sobre los minutos del horario declarado en operativa, en los días de remuestreo.dia_de_mercado y solo en los minutos en que Dukascopy tenga vela
>   sin_ningun_mes_cubierto: ni de los medidos ni de otros, o sin vía para leer el historial un mes después de una lectura gana; se queda en «gana, PROVISIONAL», no se migra y Aleks decide con un ADR
>
> Y8 · SUSTITUYE
>   por: días de mercado, con o sin operaciones, del primer al último día que el trader diga que grabó
> POR
>   por: días de mercado, con o sin operaciones, del primer al último día del mes que el trader diga que grabó o que tenga fila en el libro, lo que abarque más
>   mes_sin_terminar: si el trader no llega al último día de mercado del mes, no se lee nada de él hasta que lo termine; si no lo termina, es no válida
>
> Y9 · SUSTITUYE
> como: "los días de mercado son los de remuestreo; una fila fuera de ellos para el comando"}
> POR
> como: "los días de mercado son los de remuestreo; queda una fila en fin de semana, en un día sin velas o de otro mes"}
>
> Y10 · SUSTITUYE
>   d_igual_a_0: error
> POR
>   d_igual_a_0: fuera y contada
>   fuera_maximo: si entre las de sin stop inicial y las de D igual a 0 pasan del 5 % de las filas del mes, el mes es no válida
>
> Y11 · SUSTITUYE
>     - {error: "una D igual a 0", aplica: "sí", como: tal cual}
> POR
>     - {error: "una D igual a 0", aplica: "no", como: "sale contada, como dice medidas.d_igual_a_0"}
>
> Y12 · SUSTITUYE
>     - {error: "una dirección, una entrada, un stop inicial, una salida o un resultado en USD ilegibles", aplica
> POR
>     - {error: "una dirección, una entrada, un stop inicial, una salida o un resultado en USD ilegibles, o una D que no da un número entero de puntos", aplica
>
> Y13 · SUSTITUYE
> como: "la unidad es la de unidades.calculo, y también un dateEnd ilegible"}
> POR
> como: "la D, en un número entero de las unidades de unidades.calculo; y también un dateEnd ilegible"}
>
> Y14 · SUSTITUYE
>   no_hereda: [unidades, regla_1_de_enero, con_la_excepcion, rotulo]
> POR
>   si_el_comando_para:
>     primero: se comprueban la declaración y la escala de los precios; lo que esté mal en ellas o en el código se corrige a la vista y se vuelve a lanzar, porque el comando no ha impreso ninguna cifra
>     si_sigue_es_del_libro: se pide una sola vez otra exportación completa de la misma sesión; si cambia algo más que lo que daba el error, o si el error sigue, el mes es no válida; con la nueva se repite cuando_vale
>   no_hereda: [unidades, regla_1_de_enero, con_la_excepcion, rotulo]
>
> Y15 · SUSTITUYE
> # proyecto (ADR-0102, punto 5). Reglas propuestas por el consultor el 2026-12-12 y el 2026-12-21 y
> # aprobadas por Aleks al ordenar la rama trabajo/adr-premisa-nasdaq. Lo ya pre-registrado no se
> POR
> # proyecto (ADR-0102, punto 5). Reglas propuestas por el consultor y aprobadas por Aleks al ordenar
> # la rama trabajo/adr-premisa-nasdaq y al pegar la respuesta del consultor a la revisión, que lo
> # enmienda antes de que llegue ningún libro (la versión anterior es la de 731a3ddf). Lo ya pre-registrado no se
>
> Y16 · SUSTITUYE
>   un_mes_solo: nunca se da una cifra de un mes solo
> POR
>   un_mes_solo: nunca se da una cifra de un mes solo
>   meses_que_no_valieron: junto a toda lectura se listan, con su causa y los días que llevaban operados; si más de uno cayó por algo que depende del trader (solo estas causas, cambiar de temporalidades, no terminar el mes, un libro que cambia al volver a exportarlo, sesiones sin grabar o sin voz, y otro spread, comisión o deslizamiento), una lectura gana pasa a no_concluyente
>
> E2 · tests/unit/test_premisa_nasdaq.py, en el mismo commit:
> - El SHA256 nuevo.
> - CINCO pasa a SEIS, con la clave comprobado_si_se_cumplen_las_seis y sus seis condiciones. Comprueba el 10 de entrada_desviada.
> - El docstring, que habla de cinco condiciones y de cinco mutaciones.
> - El quinto error se compara entero y no con startswith.
> - HEREDA gana si_el_comando_para.
> - a_minutos_con_tick y b_huecos existen en cubre_si de F17-HISTORIAL.yaml.
> - Tres casos nuevos en test_una_regla_cambiada_rompe: el 10 de entrada_desviada a 20; «la operativa del primer mes comprobado» a «la operativa del último escrito»; y «en_el_eje_contando_velas: una vela» a «dos velas». Para los dos últimos, problemas() tiene que comprobar esas reglas. Vistos en rojo antes de entrar.
> - Si añades alguna función de test, su recuento en PROJECT_STATE.md va en ese mismo commit.
>
> E3 · ADR-0102, en el mismo commit. La «Decision» no se toca. Detrás del punto 11 entra este recuadro, literal:
> > **RECUADRO (2026-12-21, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml se enmienda tras la revisión de la rama; su sha256 lo fija su test. (1) Punto 5, «Cuándo vale»: la hora se compara con un margen, porque el trader traza la caja en M3, y una entrada que se desvía se admite hasta un máximo; siguen sin admitir ningún fallo la dirección, la hora fuera de margen, las operaciones llenadas sin fila y un spread, una comisión o un deslizamiento distintos de los fijados. (2) Punto 5, los meses: uno que el trader recorrió para elegir su operativa se salta, como uno ya operado; si cambia de temporalidades entre meses, manda la operativa del primero comprobado; un mes a medias no se lee; los meses que no valieron se listan junto a toda lectura; y un «gana» pasa a «no concluyente» si más de uno cayó por algo que depende del trader, o si incluye un mes que el trader reconoce tarde haber operado o recorrido antes. (3) Punto 6: sin ningún mes de US100.cash cubierto, o sin vía para leerlo, la lectura se queda en «gana, PROVISIONAL», no se migra y Aleks decide con un ADR. (4) Punto 8: «un stop más ancho lo reduce», sobre R17, no tiene fuente y no se usa. (5) Punto 9: a lo visto se añaden los totales de los libros del trader vistos el 2026-11-24, las demás cifras de FTMO de F17-CORRIDA-HISTORIAL.md §F6 y que el trader trazará la caja en M3, dato que el consultor tenía desde las 17:27 y no puso en el encargo; y la cifra de operaciones del audio es de la transcripción automática, sin comprobar.
>
> E4 · El informe. Una sección «Respuesta del consultor y cómo se aplicó», punto por punto, y las propuestas 1 a 6 marcadas como decididas sin reescribirlas. El dato de la caja en M3, en «Los datos de Aleks». El «## Estado», al día.
>
> LO DEMÁS
> - La desviación 6 (no parar en H4) queda aceptada, porque el pre-registro valía por su hora. La próxima vez, empuja y para.
> - Las propuestas 7 a 39 no se aplican ahora: las contesto en la orden de cierre.
>
> COMMITS Y ENTREGA
> 1. Un commit sellado con E1, E2, E3 y la copia de esta respuesta en el encargo. Si pasa la medianoche, antes va la fila de HOLDOUT del día nuevo.
> 2. Empújalo a fix/adr-premisa-nasdaq en cuanto esté y apunta su sha y su hora: es la hora del pre-registro enmendado. No esperes a la CI para empujar.
> 3. El revisor, una pasada corta sobre ese diff. Que mire sobre todo dos cosas: que el yaml sea el de las 16 sustituciones y nada más, y que ningún caso quede sin salida con las reglas nuevas.
> 4. El commit del informe, su push y la CI de fix/ ACEPTADA.
> 5. El mensaje final: sha y hora del pre-registro enmendado, el sha256 del yaml, el run de la CI, los hallazgos del revisor y si ha llegado algo del trader.
>
> Rama lista para revisión, NO cerrada.

### Punto por punto

| Punto | Estado | Cómo quedó |
|---|---|---|
| Antes de nada: si ha llegado algo del trader | Comprobado, a las 20:18 | No. Mirados solo nombres y fechas de las carpetas del trader en el corpus, del Escritorio, de Descargas y de la raíz de D:. La única carpeta nueva, `nasdaq` en el Escritorio, trae el guion del consultor de A7, su salida y velas; no se abrió |
| 1, H4 | Hecho | Y7 |
| 2, H8 | Hecho | Y6 |
| 3, H1 | Hecho | Y5 |
| 4, H2 | Hecho | Y4 e Y16 |
| 5, H3 | Hecho | Y5 |
| 6, H5, H6 y H7 | Hecho | Y5, Y8 a Y15 |
| 7, el mes recorrido | Hecho | Y1 a Y3 |
| E1 | Hecho | un guion saca las 16 sustituciones del mensaje y las aplica; cada texto viejo aparece una vez, y el sha256 es el que da el consultor, `31929d85be36318e0ec0a9c793a1538dfafb12cc1db5e677b0995a9f63b8b331` |
| E2 | Hecho | todos sus puntos. Ninguna función nueva: siguen siendo siete, con catorce casos, y `PROJECT_STATE.md` no cambia |
| E3 | Hecho | el recuadro, literal, detrás del punto 11; la «Decision» no se toca |
| E4 | Hecho | esta sección, el dato de la caja en M3 (§2), las propuestas 1 a 6 marcadas y el Estado |
| Las propuestas 7 a 39 | Sin aplicar | las contesta la orden de cierre |
| Commits y entrega | Hecho | 3dd0ff3a, 2026-12-21T20:43:09-05:00; make check, 4292 passed, 6 xfailed, SELLO sobre el árbol 169cc0ad, pico 582 MiB |

Los tests, en rojo antes de entrar. Los tres casos nuevos, con las tres comprobaciones quitadas de
`problemas()` en una copia fuera del repositorio: 3 failed, 11 passed, cada uno porque la regla cambiada
no se nombraba. Y el test nuevo contra el yaml de 731a3ddf: doce de los catorce casos en rojo; los dos en
verde son los que no miran ninguna regla cambiada (los saltos LF, y que el yaml y el ADR no se separen).

Una desviación: el revisor se lanzó sobre la enmienda ya estadiada, a la vez que su `make check`, y no
después del push. El árbol es el mismo que se commiteó.

### El informe del revisor sobre la enmienda

Una pasada corta, con la LECTURA del encargo entera. Tal cual:

> ## Informe del revisor · trabajo/adr-premisa-nasdaq · 2026-12-21 (pasada corta: la enmienda estadiada sobre 062eabe6; de 20:22 a 20:24 en `date`, más la redacción)
>
> **Recuento: 0 bloquea, 5 importa, 4 menor.** E1, E2 y E3 están aplicadas. Los nueve hallazgos son de las reglas que dicta la orden, no de cómo se aplicaron. Corregirlos cambia el yaml y su sha256, así que son del consultor. Las líneas son de `C:\Users\USER\Desktop\Bot v3\docs\plan\PREMISA-NASDAQ.yaml`, salvo que se diga otra cosa.
>
> ### Casos sin salida escrita
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | r1 | importa | **Una operación llenada que no se puede situar, por hora o por dirección.** La línea 71 deja «la fila» sin comprobar. Pero la operación del vídeo casa «con la más cercana en hora de su día y su dirección» (línea 65), y sin hora o sin dirección no casa con ninguna. No está escrito si eso es «queda sin fila» (línea 77, que anula el mes) o si se cuenta aparte. Ya pasó: en enero la voz nombró una «reentrada» que «la voz no sitúa en una hora». Entonces fue a una lista aparte. | Líneas 65, 71 y 77; `docs/validation/VOZ-ENERO-2024.md`:290 y §3.2, «Operaciones que el trader nombra en voz y no se ven» |
> | r2 | importa | **La exportación nueva cura el error y aparece otro.** El comando se para en un error, y los errores van «en su orden», así que uno puede tapar a otro. La línea 186 solo prevé dos fallos: que cambie algo más, o que «el error» siga. Un segundo error distinto, que ya estaba en el primer libro, no es ninguno de los dos, y la única petición ya está gastada. Bastaría decir «si el comando vuelve a parar por el libro, no válida». Tampoco se dice qué pasa si el trader no puede volver a exportar. | Líneas 173, 176 y 184-186; `MEDIDA-COSTES-2024.yaml`, `en_un_error` |
> | r3 | importa | **Tres esperas sin plazo:** el mes a medias («hasta que lo termine; si no lo termina, es no válida», sin decir cuándo se da por no terminado), el libro sin declaración y el libro sin el escrito de la operativa. Mientras duran, el mes no es «no válida» ni se salta. El siguiente no puede entrar «para reponer un mes que no vale», y la lista no se agota. La única salida es el 2027-01-31 del punto 6 de ADR-0102, que solo obliga a decidir. La primera espera pesa más, porque el trader ya conoce su resultado cuando deja el mes a medias. | Líneas 24, 28, 53, 125 y 156; ADR-0102:28 |
>
> ### Reglas con salida, pero discutibles
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | r4 | importa | **El margen de hora y el emparejamiento pueden anular un mes bueno.** (a) «Un minuto, si (…) la dice la voz»: si el trader redondea («a las diez y media») y la fila es de las 10:33, sale CONTRADICE, que está en cero. Solo el nombre de la clave dice «exacta». (b) No hay orden entre las tres formas de leer la hora cuando dos dan resultados distintos. (c) Con dos operaciones cercanas de la misma dirección no hay regla de empate ni de reparto. Con el margen de hasta 15 minutos, las dos caben en las dos filas. Un cruce puede llevar la entrada más allá de la D y dar CONTRADICE, aunque el otro reparto case. | Líneas 65, 69-73 y 78 |
> | r5 | importa | **«Cubrir» deja fuera el control del spread constante.** Y7 toma solo a y b. En `F17-HISTORIAL.yaml` un mes CUBRE con a, b, c, d1 y d2, y d1 mira que el spread varíe dentro de cada hora. Un historial con ticks generados y spread fijo cumpliría a y b. Su mediana quitaría el PROVISIONAL, y esa mediana es justo el dato que se usa. No es un choque de cifras. Si es a propósito, conviene decirlo. Además, el exportador y el lector de F17 se niegan a cualquier mes que no sea de construcción, así que la «vía» para 2024 no existe todavía. | Líneas 113 y 117; `F17-HISTORIAL.yaml`, `meses`, `d1_spread_variable` y `veredicto` |
> | r6 | menor | **«Dudosa» solo está definida para APARECE y NO APARECE.** Una CONTRADICE dudosa, leída a la letra, anula el mes. Una caja que no se sabe si se llenó no es «llenada» ni «no llenada». A la letra no incumple `sin_fila`. | Líneas 75, 77 y 78 |
> | r7 | menor | **Una D muy pequeña se trata peor que una D igual a 0.** Con D por debajo de 1,5 puntos, el tramo de ENTRADA DESVIADA queda vacío: una desviación de 2 puntos es CONTRADICE y anula el mes. Con D igual a 0, la misma desviación deja la fila sin comprobar. | Líneas 72-73 |
> | r8 | menor | **«El primer mes comprobado»** no dice si es el primero de la lista o el primero en comprobarse. Importa si dos meses con operativas distintas se comprueban en la misma rama, o si abril se comprueba antes que julio. | Líneas 22 y 56 |
> | r9 | menor | **La lista cerrada de causas del trader tiene bordes.** No entran el mes que cae por `fuera_maximo` (stops sin poner), ni el que cae porque el spread o la comisión no se ven ni se dicen («otro spread» no es «sin ver»). Tampoco se dice si un mes saltado por ya operado se lista entre los que «no valieron». | Líneas 30, 82, 101 y 133 |
>
> ### Los casos recorridos que sí tienen salida
>
> - **Filas**
>   - Sin stop o con D igual a 0: fuera y contadas; si pasan del 5 %, el mes es no válida.
>   - Dato ilegible en el libro: error, nueva exportación y, si sigue, no válida.
>   - Entrada ilegible en el vídeo: APARECE, cuenta como encontrada.
>   - Entrada desviada: se admite hasta el 10 %, y una siempre; más allá de la D, CONTRADICE.
>   - Fuera de margen de hora: CONTRADICE. Hora ilegible de una fila: sin comprobar.
>   - Otra dirección: acabe en CONTRADICE o en «sin fila», el mes es no válida.
> - **Meses**
>   - Ya operado o recorrido, y declarado a tiempo: se salta. Declarado tarde: se mide, y un «gana» pasa a no concluyente.
>   - Otras temporalidades u otros costes: no válida y se repone. Si caen todos menos uno, la lista se agota y la lectura es «insuficiente».
> - **Lectura**
>   - `antes_de_leer`, `insuficiente` y las otras tres cubren todas las combinaciones de N, meses comprobados y lista agotada, sin solaparse.
>   - Todo lo que rebaja un «gana» lleva a «no concluyente», así que el orden no cambia el resultado.
> - **Historial de US100.cash**
>   - Mes cubierto: su mediana. Mes sin cubrir con otro cubierto: la mayor de las medianas.
>   - Ninguno cubierto, o sin vía al mes de un «gana»: PROVISIONAL, no se migra y decide Aleks.
>
> ### Comprobado sin hallazgos
>
> - **E1.** Apliqué las 16 sustituciones de la orden, leídas de la copia del encargo, sobre el yaml de 731a3ddf. Cada texto viejo aparece una sola vez. El resultado es idéntico byte a byte al estadiado, y su sha256 es `31929d85be36318e0ec0a9c793a1538dfafb12cc1db5e677b0995a9f63b8b331`, el del consultor.
> - **E2, por lectura del código, sin ejecutar pytest.** Están todos sus puntos:
>   - el SHA256 nuevo, las seis condiciones con su clave y el 10 de `entrada_desviada`;
>   - el docstring (seis condiciones, ocho mutaciones), el quinto error entero y `si_el_comando_para` en HEREDA;
>   - `a_minutos_con_tick` y `b_huecos`, que existen en `cubre_si`;
>   - los tres casos nuevos, con sus comprobaciones en `problemas()`.
>   - Hay 7 funciones de test, las mismas que en 062eabe6, así que el recuento de `PROJECT_STATE.md` no cambia por esto.
> - **E3.** El recuadro es idéntico, línea entera, al de la orden y va detrás del punto 11. El diff del ADR son 2 líneas añadidas y ninguna quitada: la «Decision» no se toca.
> - **Choques.** No veo contradicción del yaml con la «Decision» ni con el recuadro. Con `MEDIDA-COSTES-2024.yaml`, lo que cambia (la D igual a 0 y los días de mercado) está dicho en el yaml.
> - **La copia en el encargo.** Solo añade líneas (175), sin cortes ni cambios a la vista.
> - **Alcance.** Los cuatro ficheros están en `rutas_permitidas`, no hay nada sin estadiar y `git diff --cached --check` sale limpio.
>
> ### Lo que no pude comprobar
>
> - La copia de la respuesta contra el mensaje original entero: el que me llegó como contexto trae un tramo recortado en medio. Lo que se ve de él coincide, y el sha256 respalda las 16 sustituciones.
> - Que los tres casos nuevos se vieran en rojo antes de entrar, y que `make check` acabe en verde: seguía corriendo. El informe de la rama tiene que decirlo (E4).
>
> ### Negativas de la guardia (dos, entre las 20:22 y poco antes; no apunté la hora exacta de cada una)
>
> 1. Python en línea que lanzaba `git show` con un argumento construido al ejecutarse. La guardia pidió rutas literales. Lo repetí con las rutas literales y pasó.
> 2. `date` detrás de `ls` y `grep` en el mismo comando, un descuido mío. Lancé `date` en su propia llamada, como pide la guardia.
>
> No escribí nada ni abrí ningún fichero vetado. No necesité ADR-0099 §7, ADR-0098 ni la fila de HOLDOUT.

## Lo que necesito que decidas

> **DECIDIDAS las nueve por la orden de cierre, 1.2**, y aplicadas en el PASO 1: «La orden de cierre y el
> PASO 1». El texto de abajo es el que se entregó.

El yaml no se ha tocado por estos hallazgos: son reglas del consultor, y cada cambio mueve su sha256.
Las propuestas son de la sesión y ninguna cifra suya es una medida.

**Tres casos sin salida escrita (importa):**

1. r1, una operación llenada que el vídeo o la voz no dejan situar por hora o por dirección. ¿Es «sin
   fila» y anula el mes, o se cuenta aparte? Propuesta: se cuenta aparte y no anula, como en enero.
2. r2, la exportación nueva quita el error y el comando para en otro, o el trader no puede volver a
   exportar. Propuesta: en los dos casos, el mes es «no válida».
3. r3, tres esperas sin plazo: el mes a medias, la declaración y el escrito de la operativa. Mientras
   duran, no entra el mes siguiente. Propuesta: un plazo desde que Aleks lo pide, y pasado ese plazo el
   mes es «no válida» y se repone. El plazo lo ponéis Aleks y tú.

**Dos reglas que pueden salir caras (importa):**

4. r4, la hora: una hora dicha en voz y redondeada tiene un minuto de margen y puede dar CONTRADICE; no
   hay orden entre las formas de leerla, ni reparto entre dos operaciones cercanas. Propuesta: manda el
   aviso o el reloj, luego contar velas, y la voz solo si dice el minuto; y el reparto es el que deja
   menos distancia total en hora, decidido antes de mirar la entrada.
5. r5, «cubrir» pide a y b de F17-HISTORIAL.yaml y no d1, que es el que mira que el spread varíe. Un
   historial con el spread fijo quitaría el PROVISIONAL. Propuesta: añadir d1. Y falta la vía: el
   exportador y el lector de F17 se niegan a los meses de 2024.

**Cuatro menores:**

6. r6, una CONTRADICE dudosa anula el mes. Propuesta: a sin comprobar, contada aparte.
7. r7, con una D menor que la tolerancia, una desviación pequeña es CONTRADICE, y con D igual a 0 no.
   Propuesta: la misma salida para las dos, sin comprobar.
8. r8, «el primer mes comprobado»: ¿el primero de la lista o el primero en comprobarse? Propuesta: el
   primero de la lista.
9. r9, la lista de causas del trader no nombra los stops sin poner, las condiciones que no se ven ni el
   mes saltado. Propuesta: decir si entran.

## La orden de cierre y el PASO 1

Pegada por Aleks el 2026-12-21 y vista por la sesión a las 21:47 (`date`). Tal cual:

> Modelo: Opus · Esfuerzo: alto
>
> ORDEN DE CIERRE de trabajo/adr-premisa-nasdaq (2026-12-21), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40p-adr-premisa-nasdaq. Mensaje del merge: «merge trabajo/adr-premisa-nasdaq: ADR-0102, la salida C cambia de objetivo y la premisa se mide en NAS100, con PREMISA-NASDAQ.yaml pre-registrado».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md y la del encargo. Ningún veto nuevo. Si ha llegado algo de NAS100 del trader (libro, vídeo o capturas que no sean de la configuración), PARADA sin abrirlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe. Comprueba el run 50950645483 (sobre 3ce451ad) y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LAS NUEVE DECISIONES. Tus propuestas, aceptadas, con estos matices:
> - r1: aparte y sin anular, mientras no pasen del 10 % de las filas del mes. (Z8)
> - r2: aceptada. (Z12)
> - r3: el plazo es de 14 días naturales desde que Aleks lo pide por escrito, y vale también para el libro, el vídeo y otra exportación. (Z2 y Z11)
> - r4: manda el aviso o el reloj; si no hay, contar velas; si no se puede, la voz que dice el minuto, con una vela de margen; y al final, la distancia entre marcas. El reparto, como propones. (Z4 y Z5)
> - r5: entra d1. Que el exportador y el lector de F17 no admitan 2024 va a la deuda. (Z9)
> - r6 y r7: aceptadas. (Z6 y Z7)
> - r8: el primero, en el orden de la lista. (Z3)
> - r9: entran pasar del máximo de filas fuera, las condiciones que no se ven ni se dicen y no entregar en plazo. El mes saltado se lista y no cuenta. (Z10)
> - Y una del consultor, para no seguir enmendando: lo que las reglas no digan lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, un «gana» pasa a «no concluyente». (Z10)
> Es la última enmienda de esta rama. Si el revisor encuentra otro caso sin salida, va al informe y lo cubre esa regla: no para el cierre.
>
> 1.3 docs/plan/PREMISA-NASDAQ.yaml. 12 sustituciones literales sobre el de 3dd0ff3a; cada texto viejo aparece una sola vez. Al consultor le da este sha256: a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9. Si te da otro, PARADA.
>
> Z1 · SUSTITUYE
> # la rama trabajo/adr-premisa-nasdaq y al pegar la respuesta del consultor a la revisión, que lo
> # enmienda antes de que llegue ningún libro (la versión anterior es la de 731a3ddf). Lo ya pre-registrado no se
> POR
> # la rama trabajo/adr-premisa-nasdaq y al pegar las dos enmiendas del consultor, hechas antes de que
> # llegue ningún libro (las versiones anteriores son las de 731a3ddf y 3dd0ff3a). Lo ya pre-registrado no se
>
> Z2 · SUSTITUYE
>   sin_declaracion: en un sentido o en otro, no se abre el libro
> POR
>   sin_declaracion: en un sentido o en otro, no se abre el libro
>   plazo: 14 días naturales desde que Aleks pide por escrito la declaración, el escrito de la operativa, que termine un mes a medias, el libro o el vídeo de un mes terminado, u otra exportación; si no llega en ese plazo, el mes es no válida y se repone
>
> Z3 · SUSTITUYE
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; un mes
> POR
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; el primero, en el orden de meses.lista; un mes
>
> Z4 · SUSTITUYE
>   una_a_una: cada operación del vídeo casa con una sola fila, la más cercana en hora de su día y su dirección, y cada fila con una sola operación
> POR
>   una_a_una: cada operación del vídeo casa con una sola fila de su día y su dirección, y cada fila con una sola operación; si caben varios repartos, el de menos distancia total en hora, decidido antes de mirar la entrada
>
> Z5 · SUSTITUYE
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma o la dice la voz
> POR
>     manda: el aviso o el reloj; si no hay, contar velas; si no se puede, la voz; y al final, la distancia entre marcas
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma
>     por_la_voz: una vela, solo si dice el minuto; una hora redondeada no sitúa la operación
>
> Z6 · SUSTITUYE
> una fila sin stop inicial o con D igual a 0 que pase de la tolerancia queda sin comprobar
> POR
> una fila sin stop inicial, o con D menor que la tolerancia, que se desvíe más que la tolerancia queda sin comprobar
>
> Z7 · SUSTITUYE
>   dudosas: una APARECE dudosa va a sin comprobar; una NO APARECE dudosa cuenta como NO APARECE
> POR
>   dudosas: una APARECE o una CONTRADICE dudosa va a sin comprobar, y la segunda se cuenta además aparte; una NO APARECE dudosa cuenta como NO APARECE; una operación que no se sabe si se llenó se cuenta aparte
>
> Z8 · SUSTITUYE
> una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte
> POR
> una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte; una llenada que no se puede situar por hora o por dirección se cuenta aparte y no anula, mientras no pasen del 10 % de las filas del mes
>
> Z9 · SUSTITUYE
> cubre_si a_minutos_con_tick y b_huecos de docs/plan/F17-HISTORIAL.yaml
> POR
> cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml
>
> Z10 · SUSTITUYE
> (solo estas causas, cambiar de temporalidades, no terminar el mes, un libro que cambia al volver a exportarlo, sesiones sin grabar o sin voz, y otro spread, comisión o deslizamiento), una lectura gana pasa a no_concluyente
> POR
> (solo estas causas, cambiar de temporalidades, no terminar el mes o no entregar en plazo lo pedido, un libro que cambia al volver a exportarlo o que no se puede volver a exportar, sesiones sin grabar o sin voz, pasar de fuera_maximo, y otro spread, comisión o deslizamiento, o que no se vean ni se digan), una lectura gana pasa a no_concluyente; un mes saltado por ya operado o recorrido también se lista, y no cuenta para eso
>   caso_no_previsto: lo que estas reglas no digan lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, una lectura gana pasa a no_concluyente
>
> Z11 · SUSTITUYE
> no se lee nada de él hasta que lo termine; si no lo termina, es no válida
> POR
> no se lee nada de él hasta que lo termine; si no lo termina en meses.plazo, es no válida
>
> Z12 · SUSTITUYE
> si cambia algo más que lo que daba el error, o si el error sigue, el mes es no válida;
> POR
> si cambia algo más que lo que daba el error, si el comando vuelve a parar por el libro o si no se puede volver a exportar, el mes es no válida;
>
> 1.4 tests/unit/test_premisa_nasdaq.py: el SHA256 nuevo; d1_spread_variable, con los otros dos, en la comprobación de cubre_si; y un caso más en test_una_regla_cambiada_rompe, «plazo: 14 días» a «plazo: 30 días», con su comprobación en problemas(), visto en rojo antes. El docstring pasa a nueve mutaciones.
>
> 1.5 ADR-0102, detrás del recuadro que ya hay, literal:
> > **RECUADRO (2026-12-21, segunda enmienda, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml gana un plazo de 14 días para lo que se le pide al trader, el orden con que se lee la hora, la salida de las operaciones llenadas que no se pueden situar (se cuentan aparte y no anulan hasta el 10 % de las filas, lo que matiza el punto (1) del recuadro anterior), el control de que el spread de FTMO varía (d1 de F17-HISTORIAL.yaml) y una regla para lo no previsto: lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, un «gana» pasa a «no concluyente».
>
> 1.6 Un solo commit sellado con todo lo del PASO 1. Antes de commitear, el revisor hace una pasada corta sobre el diff estadiado, y su informe va pegado en el informe. Empújalo a fix/adr-premisa-nasdaq y espera su CI: esta orden pide el run porque cambia un test. Tiene que ser la CI de fix/ ACEPTADA. Si pasa la medianoche, antes va la fila de HOLDOUT del día nuevo, en su commit.
>
> 1.7 Termina con «PASO 1 terminado», el sha y la hora del commit, el sha256 del yaml, el run de la CI y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA. Aceptadas tus propuestas 7 a 17, con estos cambios:
> - 9 (R4.10): «CERRADA SIN MEDIR» y no HECHA.
> - 10: entra R4.11 con este contenido, en la forma de las demás:
>   «### R4.11 · El backtest del trader en NAS100 (ADR-0102)». Refs: NA:F · ID:ADR-0102. Qué es: dos meses de 2024 en NAS100, julio y abril, con agosto y enero de reserva, operados por el trader en su plataforma con costes; se leen con docs/plan/PREMISA-NASDAQ.yaml. El trader va a trazar la caja en M3 (dato de Aleks, 2026-12-21). Entra SIN ABRIR y fuera del repo hasta su rama. Depende de: por escrito, que no operó ni recorrió antes el mes, y su operativa (temporalidades, horario y si cierra en el día); y que Aleks traiga el libro y el vídeo. Quién: el trader lo hace, Aleks lo trae sin abrir, la sesión lo mide con el encargo del consultor. Hecho cuando: su lectura, escrita. Estado: ABIERTA; antes del libro, la rama del comando de la medida, con datos sintéticos; después, la de entrada de julio.
> - 12 (A.5): añade que una prueba gratuita se desactiva sola si no se abre ninguna operación en 7 días (correo de FTMO del 2026-12-03, leído por el consultor). En la próxima, Aleks abre a mano una operación mínima el primer día y lee en el panel la fecha de fin.
> - 17 (A.2): cambia el «Respuesta pendiente» con que acaba el **Estado**, y no el de «Qué es», por el texto que sigue; y a su «Sin respuesta: P-D1…» se le antepone «Hasta el 2026-12-11,». El texto: «FTMO contestó el 2026-12-11 (ticket BVX-HTJKK-955; parafraseado, leído por el consultor): (1) en Swing se pueden mantener posiciones y pendientes en fin de semana, y una pendiente que se llena en un cierre de mercado no infringe ni hay que cancelarla; lo prohibido es buscar a propósito el beneficio del hueco; (2) las peticiones rechazadas cuentan para las 2.000, y al pasarse el servidor bloquea las siguientes ese día y la cuenta puede quedar pausada; (3) no hay tope de volumen sumado en EURUSD más allá de los 50 lotes por orden; (4) la asignación máxima es de 400.000 USD por trader o por estrategia entre todas las cuentas, antes de escalar; (5) las pendientes stop y limit no reservan margen hasta dispararse, en todas las fases en MT5. Falta llevarlo a A-54, A-55 y FTMO-REGLAS.md en la rama que las toque». La pregunta nueva sobre US100.cash no se manda: apalancamiento, comisión y horario se leen en la plataforma en la próxima prueba.
> - 18 (A.3): no se toca. La agenda del NAS100 vive en R4.11.
>
> B. NEXT ACTION. Aceptadas tus propuestas 19 a 31. Cada letra congelada empieza por «CONGELADA por ADR-0102, punto 3 (EURUSD en M1).» y conserva su texto, salvo N, que empieza por «CONGELADA mientras no corra nada nuevo; si vale para US100.cash lo mira la rama que lo use.». «AHORA» pasa a 2026-12-21. F queda así:
> «F. La salida C, resuelta por ADR-0102: EURUSD en M1 queda congelado y la premisa se mide en NAS100 con docs/plan/PREMISA-NASDAQ.yaml, pre-registrado antes de que llegue ningún libro (R4.11 de la hoja de ruta). Lo siguiente, en este orden: (1) la rama del comando de la medida, con datos sintéticos, sin esperar al libro; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR. Si no hay lectura el 2027-01-31, decide Aleks. Se congela con esto la sesión 9 (PREPARACION-SESION-9.md), que no se graba sin otro ADR; la línea base sigue siendo anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt, y A-35, A-43, A-48 y A-58 siguen respondidas en parte. El vídeo de mapeo (recibido el 2026-11-18): SIN ABRIR y fuera del repo, no se ingiere; octubre y noviembre de 2026, reservados. R6a, solo lo que sirva para cualquier instrumento.»
> El heredado 27 gana «la primera, contestada el 2026-12-11 (A.2)».
>
> C. DEUDA (docs/state/DEUDA.md, con el régimen de docs/state/README.md). Aceptadas tus propuestas 32 a 39. En las líneas 106 y 112 el plazo pasa a «la próxima prueba gratuita». Entran además dos:
> - USATECHIDXUSD tiene 13 caracteres y _SIMBOLO admite 12 (src/botsito/data/dataset.py:59 y ticks.py:67). Dueño: la rama de entrada de NAS100.
> - El exportador y el lector de F17 no admiten meses fuera de construccion, así que hoy no hay vía para leer el historial de US100.cash de 2024 (PREMISA-NASDAQ.yaml, costes_reales). Dueño: la rama que lea ese historial.
> Si quieres apuntar que instrumento, en parametros.yaml, cita un registro supersedido (6eceb844), júntalo con la línea de la propuesta 37.
>
> D. ERRORES-RECURRENTES. Los de tu propuesta y los del revisor, más estos del consultor, que el revisor no vio:
> - importa: fijó por sha256 unas reglas sin recorrer sus casos, y el pre-registro necesitó tres versiones en una noche. Lección: antes de fijar un criterio, pasar cada regla por seis casos: falta, llega tarde, está a medias, es dudoso, se repite, y alguien conoce ya el resultado.
> - importa: sabía desde las 17:27 que la caja va en M3 y no lo puso en el encargo, con una regla que exigía leer el minuto. Lección: un dato nuevo se contrasta con el criterio antes de entregarlo.
> - menor: el encargo no extendía ADR-0039 §1 a los libros de NAS100; lo arregló el A8.
> De la sesión, menor: lanzó el revisor a la vez que el make check y no después del push. Queda aceptado, porque el contenido era el mismo.
>
> E. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de líneas de DEUDA.md.

### El PASO 1, punto por punto

- **Material del trader**: nada a las 21:47. Mirados solo nombres y fechas de sus carpetas en el corpus,
  del Escritorio, de Descargas y de la raíz de D:.
- **1.1, la CI de la entrega**: el run 50950645483, sobre 3ce451ad, terminó en `failure` con un solo
  fallo, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo` (1 failed, 4194 passed, 103
  skipped): es la CI de fix/ ACEPTADA de la entrega. La orden, copiada aquí y al final del encargo.
- **1.2 y 1.3**: las doce sustituciones, sacadas del mensaje por un guion; cada texto viejo aparece una
  sola vez en el yaml de 3dd0ff3a, y el sha256 es el del consultor,
  `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`.
- **1.4**: el sha256, `d1_spread_variable` con los otros dos, el caso `plazo` y el docstring. El caso
  nuevo, en rojo antes de entrar, con su comprobación quitada en una copia fuera del repositorio:
  1 failed, 14 passed. Siguen siendo siete funciones, ahora con quince casos.
- **1.5**: el segundo recuadro, literal, detrás del primero; la «Decision» no se toca.
- **1.6**: el revisor, abajo, sobre el diff estadiado y antes del commit. La CI de este commit va en el
  mensaje final.
- **Lo que el PASO 2 da por cierto**, mirado ya: `_SIMBOLO` admite de 3 a 12 caracteres en
  `src/botsito/data/dataset.py:59` y `src/botsito/data/ticks.py:67`; el Estado de A.2 acaba en
  «Respuesta pendiente.» y lleva «Sin respuesta: P-D1»; y `instrumento` cita 6eceb844
  (`knowledge/spec/parametros.yaml:1815`). El PASO 2 no está hecho.

### El revisor del PASO 1

Tal cual:

> ## Informe del revisor · PASO 1 del cierre de trabajo/adr-premisa-nasdaq · 2026-12-21
>
> Pasada corta sobre lo estadiado encima de 3ce451ad (`date` a mitad de la revisión: 21:51:37). El PASO 2 no se revisa.
>
> **Recuento: 0 bloquea, 2 importa, 4 menor.** El PASO 1 está bien aplicado. Los seis hallazgos son de las reglas que dicta la orden, no de cómo se aplicaron. Según su 1.2, van al informe y no paran el cierre.
>
> Las líneas son de `C:\Users\USER\Desktop\Bot v3\docs\plan\PREMISA-NASDAQ.yaml`, salvo que se diga otra cosa.
>
> ### Hallazgos
>
> | # | Gravedad | Hallazgo | Evidencia | ¿Lo cubre `caso_no_previsto`? |
> |---|---|---|---|---|
> | z1 | importa | **La regla que cubre todo lo demás no dice bien cuándo se cierra.** Su límite es «antes de que nadie lea ninguna cifra de R». (a) «Nadie», a la letra, incluye al trader, que ve sus resultados al operar. Así, todo caso no previsto llegaría tarde. Se entiende «nadie del proyecto», como dice la cabecera, pero no está escrito. (b) Los casos dudosos saldrán sobre todo en «Cuándo vale», con el vídeo y la voz delante. Ahí se puede saber qué operaciones ganaron sin haber leído ninguna «cifra de R». A la letra, Aleks podría decidir con el resultado a la vista. | Líneas 137, 1-2 y 62-63 | Es la propia regla. Conviene que Aleks escriba cómo se lee en el encargo de la rama de entrada, antes de abrir nada |
> | z2 | importa | **Z8 puede dejar pasar una operación que falta en el libro.** Una llenada sin hora legible «se cuenta aparte y no anula», también si ese día el libro no tiene ninguna fila, o tiene menos filas que operaciones el vídeo. Ahí se sabe que falta sin necesidad de la hora. La primera frase de `sin_fila` anularía el mes; la última lo salva hasta el 10 % de las filas. ADR-0102, punto 9, cuenta «el libro completo» entre lo que protege la medida. | Línea 80; ADR-0102:31 | No del todo: las reglas sí dicen algo, y es que no anula. Como mínimo, la rama de entrada debería listar aparte las de un día sin filas suficientes |
> | z3 | menor | **El plazo no nombra el mes que no se empieza.** Cubre «que termine un mes a medias» y el libro o el vídeo «de un mes terminado». Si Aleks pide abril y el trader no lo empieza, el mes no es «no válida» ni entra el siguiente. Tampoco dice si pedirlo otra vez reinicia los 14 días. | Líneas 29 y 160 | Sí: con menos de dos meses no se ha leído ninguna cifra (líneas 127-129). Además está la fecha tope del 2027-01-31 |
> | z4 | menor | **La fila de una operación que no se sabe si se llenó.** Z7 cuenta aparte la operación, pero no dice qué pasa con la fila del libro que casa con ella: encontrada o sin comprobar. Mueve el 50 % de encontradas. | Líneas 66, 77, 78 y 83 | Sí |
> | z5 | menor | **«Una hora redondeada» no está definida.** «A las diez y media» dice un minuto y a la vez suele ser un redondeo. Según se tome, la fila de las 10:36 con la caja en M3 es CONTRADICE o no se sitúa. | Líneas 72 y 75 | No hace falta: una CONTRADICE dudosa va a sin comprobar (línea 78). Conviene decidirlo sin mirar la fila |
> | z6 | menor | **El segundo recuadro no dice todo lo que matiza del primero.** El primero afirma que la dirección y la hora fuera de margen «siguen sin admitir ningún fallo». Desde Z7, una CONTRADICE dudosa por dirección o por hora no anula. El segundo solo declara el matiz de las llenadas que no se pueden situar. El texto es literal de la orden, así que no es un error de copia. | ADR-0102:35 y :37; línea 78 | No aplica: manda el yaml |
>
> ### Comprobado sin hallazgos
>
> 1. **El yaml.**
>    - Apliqué Z1 a Z12, leídas de la copia del encargo, sobre el de 3dd0ff3a. Cada texto viejo aparece una sola vez.
>    - El resultado es idéntico byte a byte al estadiado. Su sha256 es `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`.
> 2. **1.4, el test.**
>    - Están el SHA256 nuevo, `d1_spread_variable` con los otros dos, el caso `plazo` con su comprobación en `problemas()` y el docstring con nueve mutaciones.
>    - Son siete funciones y quince casos, como dice el informe.
>    - `uv run pytest tests/unit/test_premisa_nasdaq.py tests/unit/test_adr.py -q`: 20 en verde.
> 3. **1.5, el recuadro.** Es idéntico al de la orden y va detrás del primero (línea 37 del ADR). El diff del ADR son 2 líneas añadidas y ninguna quitada: la «Decision» no se toca.
> 4. **Choques entre reglas.** Aparte de z1, z2 y z6, no veo ninguno.
>    - El plazo y la declaración tardía conviven: tarde pero en plazo, se mide; fuera de plazo, no válida.
>    - El orden para leer la hora tiene salida en cada paso.
>    - «El primero, en el orden de la lista» no puede cambiar una lectura ya hecha.
>    - Con una D menor que la tolerancia, la regla propia manda sobre CONTRADICE.
> 5. **`F17-HISTORIAL.yaml`.**
>    - `d1_spread_variable` existe en `cubre_si`, y su regla se puede aplicar al horario declarado.
>    - El yaml pide a, b y d1, no c ni d2, y lo dice.
>    - Un spread de FTMO de verdad fijo no pasaría d1. Tiene salida: «gana, PROVISIONAL», y decide Aleks.
>    - F17 sigue negándose a los meses de 2024, que la orden manda a la deuda.
> 6. **Las copias de la orden.** Son iguales entre sí en el encargo y en el informe: 129 líneas cada una.
> 7. **Lo que afirma la sección nueva del informe.**
>    - El run 50950645483 es de 3ce451ad y acabó en `failure`, con un solo fallo: `test_state_check_ok_on_real_repo` (1 failed, 4194 passed, 103 skipped).
>    - `_SIMBOLO` admite de 3 a 12 caracteres en `dataset.py:59` y `ticks.py:67`.
>    - El Estado de A.2 acaba en «Respuesta pendiente.» y lleva «Sin respuesta: P-D1».
>    - `parametros.yaml:1815` cita 6eceb844.
>    - Las horas de 3dd0ff3a y 3ce451ad son las de git.
> 8. **El Estado.** Es cierto si se entiende que el push y la CI de este commit van después, como dice su 1.6.
> 9. **Alcance.** `contrato_rama.py`: 16 ficheros dentro del contrato, y la fila G2 del día estadiada. Solo cambian cinco ficheros, sin nada sin estadiar, y `git diff --cached --check` sale limpio.
>
> ### Lo que no pude comprobar
>
> - La copia de la orden contra el mensaje original entero: el que me llegó como contexto trae un tramo recortado en medio. El sha256 respalda las doce sustituciones.
> - El caso `plazo` visto en rojo y lo mirado a las 21:47: solo lo sostiene la sesión. El «1 failed, 14 passed» cuadra con el código.
> - `make check` y su sello sobre este árbol: no lo ejecuto, porque escribe.
>
> ### Negativas de la guardia
>
> Ninguna. No escribí nada en el repositorio ni abrí ningún fichero vetado, ni la carpeta `nasdaq` del Escritorio. No necesité ADR-0099 §7 ni la fila de HOLDOUT.

Qué se hizo: nada en el yaml ni en ADR-0102, como manda la orden (1.2). Los seis quedan aquí, y cinco
piden una frase de Aleks en el encargo de la rama de entrada de julio, antes de abrir el libro:

- z1: que «nadie» es nadie del proyecto, y que un caso no previsto de «Cuándo vale» se decide sin mirar
  si la operación ganó o perdió.
- z2: que una operación llenada de un día sin filas suficientes en el libro se lista aparte, y si anula.
- z3: qué pasa con un mes pedido y sin empezar, y si pedirlo otra vez reinicia el plazo.
- z4: en qué estado queda la fila de una operación que no se sabe si se llenó.
- z5: qué es una hora redondeada.

z6 no pide nada: si el recuadro y el yaml difieren, manda el yaml.

## El informe del revisor

Una pasada sobre 731a3ddf y este informe estadiado, con la LECTURA del encargo entera. Tal cual:

> ## Informe del revisor · trabajo/adr-premisa-nasdaq · 2026-12-21
>
> Revisado el árbol a las 18:53 de Lima (`date`): 8a2992c1, 870a34f9, 731a3ddf y el informe final estadiado.
> Total: **0 bloquea, 5 importa, 3 menor.**
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 1 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | Una frase de la sesión en ADR-0102, fuera de la «Decision», dice más que su cita. El trader habló en condicional sobre por dónde ampliar; no dijo que en el Nasdaq se calque mejor. El punto 4 de la «Decision» sí lo cuenta bien. La fórmula «calca mejor» viene de la alternativa (a) del encargo, así que la de la línea 76 es del consultor; la de la línea 69 es de la sesión. Arreglo posible: «donde el trader dijo que ampliaría si la operativa se puede calcar tal cual». | `docs/adr/0102-…nasdaq.md:69-70`: «Pone a prueba la premisa donde el trader dijo que su operativa se calca mejor (punto 4)». `fb-2026-09-09-sesion-01-4418c127`, `respuesta_literal`: «si la operativa se puede calcar tal cual, sería el NASDAQ [...]»; `notas`: «el trader responde por donde ampliar» |
> | a2 | menor | La cabecera del yaml atribuye TODAS las reglas a propuestas del 2026-12-12 y el 2026-12-21. A6 solo lo dice de «Cuándo vale», la cuenta de i) y la fecha tope. Cambiarlo cambia el sha256: solo si se enmienda el yaml por otra cosa. | `docs/plan/PREMISA-NASDAQ.yaml:2-3` frente a `docs/encargos/trabajo-adr-premisa-nasdaq.md:30` |
>
> Comprobado sin hallazgos:
> - **Contrato**: `CONTRATO: 16 ficheros dentro del contrato…` y `G2: fila … del 2026-12-21 …, estadiada`. `state check`: OK. Pytest de `test_premisa_nasdaq.py` y `test_adr.py`: 16 casos en verde.
> - **make check de 731a3ddf** (`make-check.log`): 4289 passed, 6 xfailed; SELLO sobre 662bd80e…, que es el árbol de ese commit (`git log %T`); pico 584 MiB.
> - **Trailer `Fuente:`**: no aplica, nada de `knowledge/` cambia. Tampoco evidencia, feedback, manifiestos ni ambigüedades.
> - **HOLDOUT**: una sola fila añadida. Declara el §7 de ADR-0099 (también las dos lecturas del consultor sin veto levantado), las capturas de A3 y A4 y el guion de A7.
> - **Fechas y resultados**: no vi en lo que leí del diff ninguna fecha de un día reservado. Las cifras de R son las de construcción que el encargo manda declarar. Las cifras de la orden de prueba no están copiadas.
> - **Solo añaden**: los tres recuadros (ADR-0098 §3, 0099 §7, 0100 §4), con el texto de D3 y en su sitio, y la NOTA de ADR-0039 §1. En el índice, la fila 0102 y texto añadido al final de las filas 0098, 0099 y 0100.
> - **CLAUDE.md y MIRAR-EL-MATERIAL.md**: solo lo de D4, literal.
> - **ADR-0102**: Estado `ACTIVE` y las ocho secciones de la plantilla.
> - **Estimaciones del consultor**: ninguna escrita como medida. ADR-0102:53-54, 75-80 y el punto 9 las rotulan, y A7 va como estimación.
> - **Citas del informe contrastadas con su fuente**: PUENTE-TECHO:464 y :473; ACTIVAR-RESPUESTAS:761-765; CONTRASTE-TRADER §6.3 y §6.6; VAD-JULIO:371 y :380; VOZ-ENERO:293 y :885; LIMPIEZA-TESTS-CI; DEUDA 24, 104, 105, 106 y 112; `guardia.py` (2024-01 legible); PREGUNTAS.md:8-10; `scripts/README.md`:135.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 4 importa, 2 menor. Requisitos: 18 hechos, 2 parciales, 0 no hechos, 2 pendientes por su orden.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Encargo tal cual, con sus dos añadidos | Hecho | A1-A6, A7 y A8, iguales en encargo e informe (`diff` vacío). El original pegado no lo tengo |
> | 2 | Bloques `ids-inexistentes` y su salida | Hecho | uno en 8a2992c1 (encargo) y otro en 870a34f9 (informe); ninguno en 731a3ddf |
> | 3 | Base y tag sin crear | Hecho | merge-base 8ab8e8e9; en origin, solo `main` y `fix/adr-premisa-nasdaq`. El tag, según el informe |
> | 4 | Contrato, con el fichero del A8 | Hecho | `contrato.yaml:13` |
> | 5 | «Decision», puntos 1 a 10 | Hecho | `diff` de las líneas 53-66 del encargo con ADR-0102:19-32: solo difiere el punto 9, y con la frase del añadido puesta es idéntico |
> | 6 | Punto 11 (A8) | Hecho | `diff` vacío |
> | 7 | NOTA de ADR-0039 §1, con la verificación previa | Hecho | ADR-0039, tras la NOTA del 2026-11-28; las tres excepciones anteriores existen |
> | 8 | Demás secciones del ADR, con las alternativas (a) a (e) | Hecho | salvo la frase de a1 |
> | 9 | D2 a) a l) y n), regla por regla | Hecho | cotejadas con el yaml; ninguna cambiada ni omitida |
> | 10 | D2 m), «error por error» | Parcial | b3 |
> | 11 | El yaml no copia cifras pre-registradas | Hecho | remite por clave; las cifras propias son las de A3 y D2 |
> | 12 | sha256 fijado y tests que rompen a propósito | Hecho | `sha256sum` da 86627e16…; siete funciones, once casos |
> | 13 | D3 | Hecho | eje (a) |
> | 14 | D4 y el `grep -l` previo | Hecho | informe §5, fila 42 |
> | 15 | D1 a D4 en un solo commit | Hecho | 731a3ddf |
> | 16 | 0.0 y auditor | Hecho | informe §3 y §5 |
> | 17 | Deudas que toca, por `grep` | Parcial | b4 |
> | 18 | Fase 0 sin parada: título y cabeceras | Hecho | «Decisiones de la sesión (sin parada)» dice por qué no paró; ninguna cabecera con PARADA |
> | 19 | Push a `fix/` con sha y hora | Hecho | 731a3ddf, 18:50:25; el run de CI es de las 23:50:38Z, trece segundos después |
> | 20 | «Para la orden de cierre», con todas las letras, heredados y entradas pedidos | Hecho | están F, G, I, M, N y Q, los heredados 6 a 9 y R2.3, R2.4, R4.6, R4.7, R4.10, R5, R7.2, R7.3, A.2, A.3 y A.5 |
> | 21 | Revisor y Estado definitivo | Pendiente | van después de mí; las filas 6 y 17 de «punto por punto» ya dicen «Hecho» y apuntan a una sección que aún no existe |
> | 22 | CI de `fix/` del último commit | Pendiente | el run 50929116823, de 731a3ddf, estaba `in_progress` |
>
> Lo que no se toca: comprobado con `git diff --name-status main`. Ninguna ruta protegida cambia.
> Fuera del encargo: nada sin declarar.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | **H4 está mal contado en «Decisiones de la sesión»: no tiene salida escrita.** El informe dice que «el punto 6 de la «Decision» dice qué se hace con ella». El punto 6 manda esperar a leer los costes, y H4 es el caso en que no se pueden leer nunca. La fecha tope tampoco lo cubre con claridad: vale si «todavía no hay lectura», y «gana, PROVISIONAL» es una lectura. El propio informe lo admite en la propuesta 4 («no se resuelve nunca»). Por la letra del encargo es un punto de decisión («que D2… deje un caso sin salida»). Hay que corregir la frase, decir que H4 sí lo era y que se siguió, y ponerlo el primero de lo que decide el consultor. | Informe:263-264 frente a :405-406; ADR-0102:25 y :28; yaml:101-102 |
> | b2 | importa | **Falta un caso, H8: las condiciones se ven, pero no son las pre-registradas.** La quinta condición solo pide que spread, comisión y riesgo «se ven o se dicen al menos una vez». Un mes grabado con otro spread o con comisión distinta de 0 saldría «comprobado», y la medida restaría 1,5 puntos y comisión 0 igual. Para enero de 2024 sí había salida: «si la configuración… dice otra cosa, PARADA». La regla es literal de D2 d), así que no es un error de copia: va al consultor con H1 a H7, antes de abrir el libro. | yaml:69, :84 y :93; ADR-0100 §2, recuadro del 2026-12-06, regla (2). Ni el auditor ni el informe lo nombran |
> | b3 | importa | **El quinto error heredado está recortado sin decirlo.** En MEDIDA-COSTES-2024.yaml acaba en «…ilegibles, **o una D que no da un número entero de puntos**». El yaml deja fuera esa mitad y no dice si aplica, aunque D se calcula en unidades mínimas y la escala está sin medir (n). D2 m) pide decirlo error por error. El test no lo ve, porque compara con `startswith`. Los errores 6 y 7 también van recortados, pero su «como» los cubre. «Desviaciones» no lo menciona. | yaml:163; MEDIDA-COSTES-2024.yaml, `errores`, quinto; `test_premisa_nasdaq.py:217` |
> | b4 | importa | **A «La deuda» y al §4 les falta una línea que ADR-0102 deja sin vía.** La 80 de DEUDA.md manda A-35, abierta y bloqueante, «a la sesión 9 (R4.6)», que ya no se graba. Tampoco se nombra la 66, que cita S-14; el informe solo asocia S-14 a la 24. Propuesta: que la 80 diga «congelada por ADR-0102, punto 3», y que se diga si la 66 cambia. | `docs/state/DEUDA.md:80` y `:66`; en el informe, `grep` de «A-35» no da nada y «sesión 9» solo sale en :206, :415, :438 y :468 |
> | b5 | menor | La propuesta 1 (H1) no dice que el CONTRADICE de enero fue de 10 puntos, unas cinco veces el spread, y no un roce con la tolerancia. Tampoco que, de los otros tres avisos, uno se desvió 2 puntos y dos, 0. El consultor necesita ese dato para elegir entre un máximo y otra tolerancia. | Informe:396-399; VOZ-ENERO-2024.md §3.2 (la fila 5) y §4: «Los Δ de los avisos (0, 0, +2, +10)» |
> | b6 | menor | La propuesta 12 (A.5) da la fecha de fin de la prueba de FTMO como un hecho. Es dato de Aleks y del consultor, como sí dice la 33. | Informe:426-427 frente a :461-462 |
>
> **H1 a H7, uno por uno.** H1, H2, H3, H5, H6 y H7 están bien contados. H4, no en «Decisiones» (b1), aunque sí en la propuesta 4. Falta H8 (b2). No encontré ningún otro caso sin lectura: h) y k) cubren todas las combinaciones de N, meses comprobados y lista agotada.
>
> **Hoja de ruta y Next Action.** Las propuestas 7 a 31 describen bien el estado actual de cada entrada. Lo que dicen de `test_hoja_de_ruta.py` es cierto: una entrada HECHA con una letra viva falla (`problemas_b`), y R4.7 tiene `NA:F` en sus Refs.
>
> ### Lo que no pude comprobar
> - ADR-0092, ADR-0021 y ADR-0100 §7: sin contrastar, vetados por LECTURA.md o por el encargo.
> - A1 a A7, las capturas y el guion de A7: no están en el repo.
> - Los `make check` de 8a2992c1 y 870a34f9 (4278 passed): `make-check.log` solo guarda el último. El árbol 16206a51 sí es el de 8a2992c1.
> - Los tests vistos en rojo, y dónde escribió el guion que sacó la «Decision»: solo lo dice el informe.
> - La hora exacta del push (18:50:37): `git reflog` está negado; la sostiene el run de CI.
> - `test_premisa_costes.py`: no lo lancé aparte; va dentro del `make check` sellado. `make check` no lo ejecuté, porque escribe.
>
> ### Negativas de la guardia (tres, ninguna rodeada)
> Solo miré `date` dos veces, a las 18:53:35 y a las 18:54:19, así que las horas son aproximadas.
> 1. Antes de las 18:53:35: un bucle `for r in …` para leer tramos de la hoja de ruta («fija `r`, que no está en la lista»). Lo leí con `sed -n` y los tramos escritos a mano, sin «Marcador» ni «Fechas fijas».
> 2. Antes de las 18:53:35: `git reflog show`, negado por `solo_lectura.py`. Renuncié a él; el resto de ese comando, que solo leía, lo lancé después sin él.
> 3. Entre las 18:53:35 y las 18:54:19: un `grep -rn` encadenado («recursivo sin ruta»). Renuncié a esa búsqueda y lancé las otras con `grep -n` sobre ficheros concretos.
>
> ### Comandos ejecutados
> En orden, agrupados:
> 1. Read de LECTURA.md, el encargo, `contrato.yaml`, el informe, ADR-0102, el yaml y su test.
> 2. `git branch --show-current`, `git merge-base main HEAD`, `git log main..HEAD`, `git diff main --stat`, `git diff --name-status main`, `git status --short`, `wc -c`.
> 3. `git diff main --` de CLAUDE.md, PROJECT_STATE.md, ADR-0039, 0098 y 0100, el índice y MIRAR-EL-MATERIAL.md; `git diff -U0` de ADR-0099; y `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`.
> 4. `cat` de MEDIDA-COSTES-2024.yaml, PREMISA-COSTES.yaml y META-TECHO-PAREJAS.yaml; `sed` del bloque rentabilidad; `grep -n "^### "` de ADR-0098, 0099 y 0100.
> 5. `diff` de la «Decision» contra el encargo (puntos 1 a 10, el 9 con el añadido, y el 11) y de los datos de Aleks y los añadidos entre encargo e informe.
> 6. `sed` por tramos de ADR-0099 (192-205), 0098 (126-176), 0039 (1-60) y 0100 (1-190); ADR-0101.
> 7. `sed` y `grep` de PROJECT_STATE.md, HOJA-DE-RUTA.md, DEUDA.md, VOZ-ENERO-2024.md, CONTRASTE-TRADER.md, PUENTE-TECHO.md, ACTIVAR-RESPUESTAS-2026-12-02.md, LIMPIEZA-TESTS-CI.md, VAD-JULIO.md, VIDEO-JULIO.md, DIAGNOSTICO-PREMISA.md, PREPARACION-JULIO-2024.md, RESPUESTAS-TRADER-2026-12-01.md, F17-CORRIDA-HISTORIAL.md, ERRORES-RECURRENTES.md, la skill `entregar-rama`, PREGUNTAS.md, `scripts/README.md`, `guardia.py`, `test_hoja_de_ruta.py`, `parametros.yaml`, `criterio_fidelidad.yaml`, el perfil de FTMO y el registro 4418c127.
> 8. `tail` y `grep` de `make-check.log`; `git log --format='%h %cI %T'`; `git ls-remote --heads origin`; `git show` de versiones anteriores del encargo y del informe; `sha256sum` del yaml.
> 9. `uv run pytest tests/unit/test_premisa_nasdaq.py tests/unit/test_adr.py -q`; `uv run python scripts/contrato_rama.py`; `uv run botsito state check`; `gh run list --branch fix/adr-premisa-nasdaq --limit 5`; `date`, dos veces.

### Lo que se hizo con los hallazgos del revisor

| # | Qué se hizo |
|---|---|
| a1 | Arreglado en ADR-0102, «Por que elegimos esta opcion» (desviación 8). La (a) de las descartadas es del encargo y se queda |
| a2 | No se toca el yaml por esto; va con la propuesta 6 |
| b1 | Arreglado: H4 era un punto de decisión («Decisiones de la sesión», desviación 6), y va el primero para el consultor |
| b2 | Añadido como H8, el segundo para el consultor |
| b3 | Declarado (desviación 7) y en la propuesta 6; el yaml no se toca |
| b4 | Arreglado: §4 y propuestas 38 y 39 |
| b5 | Arreglado: los cuatro avisos, en la propuesta 3, que cambia de recomendación |
| b6 | Arreglado: la propuesta 12 dice de quién es el dato |

La numeración de las propuestas 1 a 6 que cita el informe del revisor es la de antes de estos arreglos.

Segunda pasada, solo sobre esos arreglos. Tal cual:

> ## Segunda pasada del revisor · trabajo/adr-premisa-nasdaq · 2026-12-21
>
> Árbol estadiado, revisado a las 18:56 de Lima (`date`). Recuento: **0 bloquea, 1 importa, 3 menor.**
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | s1 | importa | **La propuesta 39 es cierta solo a medias y choca con la 32.** Dice que la línea 66 «se queda; ADR-0102 no lo decide». Eso vale para el `no_trade` por ausencia. La otra mitad de esa deuda es S-14: en los backtests sin vídeo faltan las sesiones que el trader se saltó por ir a break even. Eso sí lo decide el punto 8 de la «Decision», y la 32 lo dice: «ADR-0102 ya decidió S-14 (límite declarado, sin rama)». Texto posible: «Línea 66: el `no_trade` por ausencia se queda, ADR-0102 no lo decide; su mitad de S-14 pasa a límite declarado (punto 8)». | Informe:496 frente a :482; ADR-0102:30; `docs/state/DEUDA.md:66`; ACTIVAR-SESION-05.md:1112-1115, el texto entero de esa deuda |
> | s2 | menor | **H8 se cuenta de dos maneras.** «Decisiones» dice que de los puntos de decisión «se da uno, en parte: H4», y la propuesta 2 abre con «H8, otro», detrás de «H4, un caso sin salida». Hay que elegir: o H8 es otro caso sin salida, y son dos (también en la fila 13 y la desviación 6), o es una regla que mide un mes con costes que no son los suyos, y la propuesta 2 no lo llama «otro». | Informe:253, :260 y :270-271 frente a :412 y :415; :357 y :377 |
> | s3 | menor | La tabla del auditor remite a un «§6» que no existe: H1 a H7 están en «Decisiones de la sesión (sin parada)». Ya estaba en la primera pasada y no lo vi. | Informe:249; la búsqueda de una cabecera `## 6` o `## §6` no da nada |
> | s4 | menor | «Negativas de la guardia» solo remite a las dos del auditor. Faltan las del revisor: tres de la primera pasada, que ya están en el informe pegado, y una de esta. Basta una línea que remita a ellas (`CLAUDE.md`, «Una guardia no se rodea», letra e). | Informe:395 |
>
> **Arreglos, uno por uno:**
> - **a1**: responde. La frase nueva de ADR-0102:69-70 se ajusta al literal de `4418c127`.
> - **a2**: en la propuesta 6, con el yaml sin tocar.
> - **b1**: responde. Que H4 «solo muerde si la lectura es «gana»» es cierto (yaml, `mientras_no_este_leido`).
> - **b2**: responde, salvo s2. El recuadro del 2026-12-06 de ADR-0100 §2 dice lo que se le atribuye.
> - **b3**: responde. El trozo citado del quinto error es literal de MEDIDA-COSTES-2024.yaml.
> - **b4**: la línea 80, bien; la 66, s1.
> - **b5**: responde. Los avisos son 0, 0, +2 y +10 puntos (VOZ-ENERO-2024.md, «El Δ de la entrada»). También es cierto que una tolerancia algo mayor no habría salvado el de 10.
> - **b6**: responde.
>
> **Comprobado además:**
> - `git diff 731a3ddf --stat`: solo ADR-0102 (6 líneas) y el informe.
> - La «Decision» no cambia: el único trozo del diff del ADR está en «Por que elegimos esta opcion».
> - El yaml no cambia: su sha256 sigue siendo 86627e16….
> - Mi primer informe está pegado sin cambios que yo vea, comparado por lectura y no con `diff`.
> - `git diff --cached --check`: limpio.
>
> **Negativas de la guardia: una, no rodeada.** Poco antes de las 18:56:36: un `grep` seguido de `date` en el mismo comando. Fue un descuido mío. Lancé `date` en su llamada, como propone la guardia, y las lecturas aparte.

s1 a s4, arreglados: la propuesta 39; la 2, que ya no llama a H8 caso sin salida; la referencia a un
§6 que no existía; y las negativas del auditor y del revisor. Sin tercera pasada: los cuatro son de
redacción y no tocan ni el ADR ni el yaml.

## Estado

TERMINADA, con el PASO 1 de la orden de cierre hecho y el pre-registro en su segunda enmienda, antes de
que llegue ningún libro. Las versiones anteriores del yaml, 731a3ddf y 3dd0ff3a, ya no son las que
valen. Falta el PASO 2, el cierre, que empieza cuando Aleks escriba `/cerrar-rama`.

Rama lista para revisión, NO cerrada.
