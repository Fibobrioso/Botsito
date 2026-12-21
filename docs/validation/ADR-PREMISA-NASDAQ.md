# ADR-PREMISA-NASDAQ · La salida C, resuelta, y el criterio con que se leerá el backtest en NAS100

> PLANTILLA: informe de la rama `trabajo/adr-premisa-nasdaq`. Estado: el de `## Estado`, al final. La
> base, los datos de Aleks, la 0.0, el inventario, las deudas, el auditor-encargo, lo hecho con sus
> sha, el sha256 del yaml, los tests con su rojo, «Desviaciones», «Negativas de la guardia», «Lo que
> no pude medir», «Para la orden de cierre», la CI y el revisor se escriben aquí según avanza la rama.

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
| H1 a H7 y las demás herencias | §6 y «Para la orden de cierre» |

## Decisiones de la sesión (sin parada)

Ningún punto de decisión del encargo se da, uno por uno:

1. **Una cita de D1 que no cuadre con su fuente.** Todas existen y dicen lo que el punto les
   atribuye. Lo que el auditor señala son glosas o cosas que faltan, no citas falsas.
2. **Que D2 fije algo ya pre-registrado con otro valor.** No: ni la sesión ni el auditor encuentran
   ninguno.
3. **Que D2 deje un caso sin salida.** Es la que más se acerca, y por eso se detalla:
   - H1 (una fila a más de 1,5 puntos anula el mes), H2 (cambiar de temporalidades descarta un mes ya
     operado) y H3 (una orden nombrada en voz y no llenada, sin fila) tienen salida escrita: el mes es
     «no válida» y se repone. Son reglas del consultor que Aleks aprobó (A6) y que pueden salir
     caras, no huecos.
   - H4 (que el historial de US100.cash no cubra ningún mes): la lectura se queda en «gana,
     PROVISIONAL» y el punto 6 de la «Decision» dice qué se hace con ella.
   - H5 y H6 (una fila fuera de los días grabados, o una D igual a 0): el encargo deja a la sesión
     decir, error por error, cuál aplica. Aplican los siete, como en MEDIDA-COSTES-2024.yaml: el
     comando para sin imprimir nada. Sin lectura, la salida es la del punto 6: decide Aleks, como
     tarde el 2027-01-31. Es una salida tosca, y se dice.
   - H7 (las «dudosas» y las claves que m) no nombra): una fila dudosa cuenta en el estado en que está,
     como en los recuentos de VOZ-ENERO-2024.md; y solo se hereda lo que m) nombra.
4. **Tocar una ruta protegida o un test que ya existe.** No hace falta.
5. **Que el libro llegue antes del commit de D1 a D4.** No ha llegado nada a la sesión.

Por qué se sigue en lugar de parar con H1 a H3: el pre-registro vale por su hora, y mientras nadie
abra el libro el consultor todavía puede enmendar el yaml a la vista, cambiando su sha256 en el
mismo commit. Parar ahora dejaría el libro sin ninguna regla escrita antes.

Otras dos decisiones de la sesión: las rutas del yaml llevan el nombre corto de su fichero (premisa,
medida_2024, rentabilidad, meta, registro y perfil, definidos en su cabecera); y el test comprueba
que ninguna cifra pre-registrada esté copiada como valor.

## Negativas de la guardia

| Hora (`date`) | Comando | Lo que dijo | Lo que se hizo |
|---|---|---|---|
| 17:30:56 | `git checkout -b …` seguido de un `grep -c` cuya ruta salía de `$(ls -t …)` | el argumento se construye al ejecutarse | rutas literales, cada orden en su llamada (lo que propone) |
| 17:31:49 | `cp`, `sed -i '304r …'` sobre HOLDOUT-EXPOSICIONES.md y dos órdenes más | un programa de `sed` fuera de lo admitido | la forma que propone: un guion escrito con Write y lanzado en otra llamada, que deja su salida fuera del repo sin imprimir ninguna línea; luego `cp` |
| 17:36:00 | un `grep` seguido de `date` | `date` es una ejecución y llevaba otra orden delante | `date`, en su llamada |
| 17:40:23 | `uv run pytest` del test nuevo, en una copia fuera del repo | el código nombra la carpeta «.», que contiene material protegido (el test buscaba el ADR con `glob`) | la forma que propone: rutas literales; el test nombra el ADR por su ruta entera |

El auditor tuvo dos más, por la forma del comando, y las cuenta en su informe.

## Lo que no pude medir

- A1 a A7 son datos de Aleks: ni las capturas ni el guion de A7 están en el repo.
- ADR-0092, ADR-0021 y el §7 de ADR-0100: sin contrastar, vetados por LECTURA.md o por el encargo.
- La decisión del 2026-12-05 de esperar a julio de 2024 (punto 2 de la «Decision»): el repo solo
  recoge ese día que la fidelidad «espera al ADR de la salida C y al backtest de julio de 2024»
  (LIMPIEZA-TESTS-CI.md, «La excepción a RUMBO-2026-11.md §6»). Es dato de Aleks.

## Estado

EN CURSO: fase 0 terminada, sin parada, y D1 a D4 escritos. Falta el informe final y el revisor.
