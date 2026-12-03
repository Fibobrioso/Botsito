# PREPARACION-SESION-9 · La fase 0 de la sesión 9 con el trader y las esperas en las láminas (R4.6)

> PLANTILLA: informe de la rama `trabajo/preparacion-sesion-9`. Estado: EN CURSO (el estado, también al final). La base,
> la apertura, la fase 0 (0.0 a 0.7), F1, las desviaciones, los comandos, «Lo que necesito que
> decidas» y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/preparacion-sesion-9`, abierta el 2026-12-02 desde `main` en e8d22ea0 (el commit de
estado sobre el merge 73b5e705 del tag `stable/F39x-activar-respuestas`). Encargo:
`docs/encargos/trabajo-preparacion-sesion-9.md`. Tramo: R4 (R4.6 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action). Riesgo: alto. Tag previsto al cerrar: F39y (no se crea en esta rama).

Sin R, sin PnL y sin ninguna fecha reservada en este informe ni en sus anexos: todas las fechas que
salen son de construcción (enero del 2 al 30, abril, julio del 1 al 17 y agosto de 2026), y los
días se leen por la compuerta (`casos_reservados` y `casos_ocultos`, contados: 34 y 34; 0 días dev
en cualquiera de los dos; `anexos/PREPARACION-SESION-9/compuerta-9.txt`, cabecera).

## Base (abrir-rama, paso 1), comprobada con git al abrir

- `git rev-parse main origin/main`: `e8d22ea04272181d8c4c1e0a0116aa85b625c2f8` dos veces; `git status --short` vacío.
- `git rev-parse "stable/F39x-activar-respuestas^{commit}"` y `git rev-parse main^1`: `73b5e7058ec42c19b8ccdf73c07312465794dba2` las dos; `git ls-remote --tags origin stable/F39x-activar-respuestas` no sale vacío (`3831fcc2…`, el objeto del tag anotado).
- CI de `main` sobre su HEAD: `gh run view 46996965839 --json status,conclusion,headSha,workflowName` → `completed` / `success`, `headSha` `e8d22ea0…`, flujo `ci`.
- `git branch --list -a`: `main` y `origin/main`; `git ls-remote --heads origin`: solo `main`.
- `PROJECT_STATE.md`: 24.764 bytes en `main`; 24.853 con la apertura (tope 25.000).
- `echo $CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP`: `1`.

## Apertura

Encargo copiado tal cual en `docs/encargos/trabajo-preparacion-sesion-9.md`; `contrato.yaml` con el
del encargo, sin ampliar (las mismas rutas permitidas y protegidas); el Archivo 93 (el
`PROJECT_STATE.md` de `main` en e8d22ea0) al final de `docs/state/HISTORIA.md`; `PROJECT_STATE.md`
apunta a la rama; y la fila del día de `HOLDOUT-EXPOSICIONES.md`, escrita a las 21:45 y estadiada
ANTES de la primera corrida y del primer `make check`. `uv run botsito state check` y
`scripts/contrato_rama.py` en verde (`CONTRATO: 6 ficheros…`, `G2: fila … estadiada`);
`knowledge validate`, 0 ERROR (log fuera del repo). Como pide el encargo, la apertura y la fase 0 van
en UN commit.

## 0. Fase 0

### 0.0 · Las afirmaciones del consultor

Las midió el subagente `auditor-encargo` (su informe entero, tal cual, en
`anexos/PREPARACION-SESION-9/auditor-encargo.md`) y las comprobé en esta sesión donde dice «medido».

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | La base | CIERTA | §Base de arriba (medido) |
| 2 | La deuda de las láminas en Technical Debt | CIERTA | `PROJECT_STATE.md:155`, literal (medido) |
| 3 | `orden_stop_lado_malo = espera` (DEFAULT_AMBIGUOUS); `toma_antes_de_la_ventana = no_cuenta` (CONFIRMED); spec 19.1.6 | CIERTA | `parametros.yaml:813`, `:838-839`, `:912`, `:954-955`; `spec_manifest.yaml:11` |
| 4 | `motor laminas` corre como `motor decisiones` (toda la construcción, cuenta por mes); ninguno admite la cuenta diaria; decisiones escribe en `--carpeta` de data/ y admite `--meses` y `--bitacora` | CIERTA | `cli.py:2732-2738` (docstring), `:2769` (`meses = list(criterio.construccion)`, sin `--meses`), `:2627-2633`, `:2670`, `:2676-2681` (medido); ningún parser lleva `--diagnostico-cuenta-diaria`; G.2 en `HOJA-DE-RUTA.md:841-844` |
| 5 | frenos-julio.txt: 2026-07-13 07-11 frenada por RN-032 | CIERTA, y sigue con la spec de hoy | `frenos-julio.txt:20` (spec anterior). Con la spec 19.1.6, medido en 0.2: 0 órdenes, RN-032 prohíbe abrir desde el cierre de las 07:00 |
| 6 | Las láminas leen los no envíos de ADR-0081 y no la lista de esperas | CIERTA | `laminas.py:301-304` lee `c.ctx.no_enviadas` y ningún `esperas` (medido); la lista está en el mismo `ctx` (`primitivas_broker.py:177-182`, `:677-687`; `cableado.py:158-161`) y `decisiones.py:504-509` ya la lee así |
| 7 | Ningún módulo del motor que decide importa `engine/laminas.py` | MATIZ | Los imports, ciertos: solo `cli.py:2748` y `laminas_svg.py:22`. Pero también nombran las láminas `primitivas.py:221` (un comentario sin «SOLO REGISTRO») y `domain/estructura_m1.py:158` (un docstring de registro). Son comentarios: no cambian lo de esta noche |
| 8 | ADR-0093 §3 a)-c); b) deja fuera 2026-01-02, 2026-04-01, 2026-07-01 y 2026-08-03 | CIERTA | ADR-0093:76-85; medido en 0.5: «condicion b) sobre los 76 dias dev: excluye ['2026-01-02', '2026-04-01', '2026-07-01', '2026-08-03']» |
| 9 | `dias_d3.py` lleva sus candidatas fijas y lee la «posible M» de RECORRIDA-2; `compuerta_7b.py` y `h4_cargadas.py` existen | MATIZ | Cierto lo dicho, pero la línea base vigente es RECORRIDA-3 (`PROJECT_STATE.md:28`) y sus «posible M» no son las de RECORRIDA-2 (24 filas en 11 sesiones frente a 18 en 7, medido). El guion de 0.5 lee las dos y decide por RECORRIDA-3 |
| 10 | Candidatas y herencias de ACTIVAR-SESION-08 :720-749 y ACTIVAR-RESPUESTAS :1321, con los días gastados 2026-04-24 y 2026-04-15 | MATIZ | Existen y lo dicen, pero ninguno llama gastado al 2026-04-15: lo es por LAMINAS-7B.md:50, :134 y :545 (fue la sesión 2 de la 7b). Y la lista de :720-749 trae en :724-725 la pregunta de cuántas zonas de control, que el encargo deja fuera sin decirlo (ver 11) |
| 11 | A-20 RESUELTA; LAMINAS-7B (respuesta, punto 4): no se vuelve a preguntar cuántas zonas | MATIZ | `ambiguedades.yaml` (A-20, `RESUELTA`, medido); LAMINAS-7B.md:543. Pero ACTIVAR-SESION-08.md:724-725, posterior, la vuelve a poner para R4.6; el trader se contradijo sobre las zonas en la 7b (:595-597). Por LAMINAS-7B:543 va a la extracción como contradicción con lo fijado, no como pregunta |
| 12 | VIDEO-JULIO: 65 fotogramas, tres declaraciones especiales, 07-07 en v12, v13 con 0:00:00-0:00:35 no citable, las reglas de sus PARADAS 1 y 4 | CIERTA | VIDEO-JULIO.md:1092, :1090-1091, :1117, :311; `tramos_no_citables.yaml:524-535` (medido); las reglas, en 0.6. Además, la regla de la respuesta a su PARADA **final**, punto 0 (VIDEO-JULIO.md:929-936), que el encargo no manda copiar y aplica: va también en 0.6 |
| 13 | `PROJECT_STATE.md` pesa 24.764 bytes | CIERTA | medido (`wc -c`) |
| 14 | `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1` | CIERTA | medido (`echo`) |

Ninguna FALSA en 2, 3, 4, 6 ni 7: la PARADA condicional no salta por 0.0. Otros matices del auditor
que tocan el encargo (su tabla, #15-#27): «lo mismo pasa con otras sesiones de julio desde el 10»
es MATIZ (el 07-10 de 7 a 11 el bot sí coloca; con 0 órdenes, el 07-10 de 11 a 15 y todas del 13 al
17, medido en 0.2); y «ninguna corrida del arnés sobre toda la construcción» choca a la letra con la
propia prueba de F1, porque `motor laminas` corre siempre el motor sobre toda la construcción, dos
veces (`cli.py:2769`, `laminas.py:1380-1392`). La leo como prohibición de `motor arnes`, la que nombra
ADR-0070 §3; la prueba de F1 y la corrida de 0.2 son diagnóstico (desviación 2).

### 0.1 · Herencias

Buscado en `PROJECT_STATE.md`, el final de `HISTORIA.md`, `docs/validation/` y `docs/plan/`
(«sesión 9», «sesion-09», «R4.6», «Para la sesión siguiente», «esperas», «07-07», «07-13», «B-15»).
Lo que se deja a esta rama, con dónde lo resolvería yo:

| # | Herencia | Dónde | Dónde lo resolvería |
|---|---|---|---|
| H1 | La lista de preguntas para la sesión siguiente, en el lenguaje del trader | ACTIVAR-SESION-08.md:720-749 | 0.4 (candidata a candidata) y la PARADA final |
| H2 | S-1 (A-35) y A-43 juntas sobre el 07-07 y el 07-13; S-4 (A-58) con 07:28; A-48 con la zona de control completamente validada | ACTIVAR-RESPUESTAS-2026-12-02.md:1321-1322; HOJA-DE-RUTA.md:436 | 0.2, 0.3, 0.4 |
| H3 | La sesión 2026-07-07 de 07 a 11, candidata a la lámina de la retoma de A-43; su instante se mira en el vídeo de julio | ACTIVAR-RESPUESTAS-2026-12-02.md:712; `filas-declaradas-a43.txt`, punto 7 | 0.6 |
| H4 | La deuda «`motor laminas` no dibuja las esperas de ADR-0097» | PROJECT_STATE.md:155 | F1 |
| H5 | **La lista para clasificar, sin R**, la hace la rama que prepare la sesión siguiente, con un guion que no imprima R (auditor, H1) | HISTORIA.md:20724-20725 (respuesta del consultor a la PARADA final de RECORRIDA-3, punto 0); HOJA-DE-RUTA.md:440 | **No la hace esta noche**: el encargo no la pide y `para_clasificar.py` imprime un R por clase (RECORRIDA-CONSTRUCCION-3.md:751-753). Va a «Lo que necesito que decidas», punto 5 |
| H6 | B-15, el 2026-07-01 de 11 a 15, para el bloque; la compuerta §3 b) excluye ese día (auditor, H2) | ACTIVAR-SESION-08.md:617-618 y :748 | 0.5 lo confirma (NO PASA por b)); decisión en la PARADA final, punto 2 |
| H7 | La pregunta de las zonas de control (:724-725) choca con A-20 RESUELTA (auditor, H3) | ACTIVAR-SESION-08.md:724-725; LAMINAS-7B.md:543 | Sale de la lista como pregunta; la contradicción de la 7b va a la extracción (0.4) |
| H8 | Una declaración de filas se escribe sobre la cuenta diaria, o nombra antes el efecto del saldo (lección (c) de la última rama; auditor, H4) | ERRORES-RECURRENTES.md:144; ACTIVAR-RESPUESTAS:1314-1317 | 0.4 cuenta sobre la cuenta por mes y lo dice; ninguna declaración de filas se escribe en esta rama |
| H9 | La regla de fotogramas de la PARADA final de VIDEO-JULIO, punto 0 (auditor, H6) | VIDEO-JULIO.md:929-936 | 0.6 |
| H10 | De las 25 esperas de RECORRIDA-3, 5 caen en una hora perdida (auditor, H7) | HISTORIA.md:20735-20739 | 0.7: la sesión de la prueba de F1 pasa §3 c) |
| H11 | Las etiquetas de nivel fuera de escala se pisan en la esquina de «M1 de cerca» (G.2, opcional y sin dueño; toca `laminas_svg.py`) | HOJA-DE-RUTA.md:838-840 | No es de esta noche: no lo pide el encargo. Queda en G.2 |
| H12 | Los guiones de la fase 0 no escriben fechas calculadas por calendario fuera de la compuerta (lección de preparacion-sesion-7) | ERRORES-RECURRENTES.md:118 | Aplicado: `compuerta_9.py` imprime el día anterior solo si es dev de construcción y no oculto |
| H13 | Tras activar la 7b: «S-22 y F4 no cambian el motor»; RN-019 no dispara nunca | ACTIVAR-SESION-08.md:702-713; PROJECT_STATE.md:92 | 0.4 (la reentrada con RN-019) |
| H14 | CONTRASTE-TRADER §7: cómo traza el bot la caja frente a los esquemas (audios de las 09:59, 10:07 y 10:13), material para A-48 y S-3 | CONTRASTE-TRADER.md:603-609 | 0.4 (A-48) |

### 0.2 · Lo que enseñaría la lámina, sesión por sesión (la cuenta por mes, spec 19.1.6)

**Cómo se midió.** Una corrida de `motor decisiones` sobre los cuatro meses de construcción con la
bitácora de las 13 sesiones-día de julio del 1 al 17 y de las candidatas de abril y enero, por el
guion de esta rama `anexos/PREPARACION-SESION-9/sesiones_9.py`. El guion llama a `botsito.cli.main`
con los mismos argumentos de la CLI y envuelve, solo observando, el predicado
`la_toma_es_de_la_sesion` (para 0.3 c)) y `decisiones.resumir` (para contar las del trader sin
pareja). No cambia ninguna decisión: la corrida da `base: (31, 157, 26, 928, 0, 0, 0)` y la base
repetida sin bitácora, lo mismo. 725,6 s; pico 642,1 MiB. Salida entera, sin precios, R ni lotes:
`anexos/PREPARACION-SESION-9/sesiones-9.txt`. Agosto no tiene candidata nombrada en las herencias:
entra en la corrida (por las tomas de 0.3 c)), sin bitácora.

**Lectura de la tabla.** «Láminas b» = operaciones del trader de la sesión sin pareja (lo que
`elegir` saca como tipo b, `laminas.py:1337-1344`); «láminas a» = operaciones del bot llenadas en
la sesión (tipo a). Las frases de la lámina en el corte son las de la bitácora en ese cierre; aquí
se dan los frenos que DISPARAN en la sesión, con cuántos cierres.

| Sesión | Trader (sin pareja = láminas b) | Bot llenadas (= láminas a), con pareja | Esperas (enviadas después) | Reglas que prohíben abrir, en cierres | Compuerta (0.5) |
|---|---|---|---|---|---|
| 2026-07-01 07-11 | 2 (2) | 1, 0 | 0 | RN-005 6, RN-009 10, RN-037 1 | NO (b) |
| 2026-07-01 11-15 | 1 (1) | 2, 0 | 0 | RN-001 1, RN-005 6, RN-009 16, RN-018 1, RN-037 1 | NO (b) |
| 2026-07-02 07-11 | 0 | 2, 0 | 0 | RN-005 4, RN-009 7, RN-018 5, RN-037 1 | PASA |
| 2026-07-02 11-15 | 6 (5) | 5, 1 | 0 | RN-001 5, RN-005 7, RN-009 17, RN-016 5, RN-018 3, RN-037 1 | PASA; 7a |
| 2026-07-03 07-11 | 2 (2) | 1, 0 | 0 | RN-005 5, RN-009 7, **RN-036 11**, RN-037 1 | PASA; 7a, gastada |
| 2026-07-03 11-15 | 1 (1) | 0 | 0 | RN-001 1, RN-005 6, RN-009 10, **RN-036 15**, RN-037 1 | PASA |
| 2026-07-06 07-11 | 4 (3) | 4, 1 | **1 (1)** | RN-005 8, RN-009 22, RN-018 5, RN-037 1 | PASA |
| 2026-07-06 11-15 | 1 (0) | 1, 1 | 0 | RN-001 1, RN-005 4, RN-009 10, RN-018 1, RN-037 1 | PASA |
| **2026-07-07 07-11** | 4 (4) | 2, 0 | 0 | RN-005 5, RN-009 12, RN-018 4, RN-037 1 | PASA |
| 2026-07-07 11-15 | 4 (2) | 2, 2 | 0 | RN-001 1, RN-005 8, RN-009 11, RN-018 4, RN-037 1 | PASA; 7a |
| 2026-07-08 07-11 | 1 (0) | 2, 1 | 0 | RN-005 3, RN-009 6, RN-018 5, RN-037 1 | PASA |
| **2026-07-08 11-15** | 1 (1) | 0 | **1 (0)** | RN-001 1, RN-005 3, RN-009 7, RN-037 1 | PASA |
| 2026-07-09 07-11 | 1 (1) | 2, 0 | 0 | RN-005 3, RN-009 10, RN-018 1, RN-037 1 | PASA |
| 2026-07-09 11-15 | 1 (1) | 1, 0 | 0 | RN-001 1, RN-005 3, RN-009 10, RN-018 1, RN-037 1 | PASA |
| 2026-07-10 07-11 | 8 (5) | 5, 3 | **4 (2)** | RN-005 10, RN-009 23, RN-018 5, **RN-032 6**, RN-037 1 | NO (c) |
| 2026-07-10 11-15 | 3 (3) | 0 | 0 | RN-001 1, RN-005 5, RN-009 6, **RN-032 9**, RN-037 1 | PASA |
| **2026-07-13 07-11** | 1 (1) | 0 | 0 | RN-009 2, **RN-032 3**, RN-037 1 | PASA |
| 2026-07-13 11-15 | 3 (3) | 0 | 0 | RN-001 1, RN-005 10, RN-009 16, **RN-032 26**, RN-037 1 | PASA |
| 2026-07-14 07-11 | 2 (2) | 0 | 0 | RN-005 5, RN-009 7, **RN-032 10**, RN-037 1 | PASA |
| 2026-07-14 11-15 | 6 (6) | 0 | 0 | RN-001 1, RN-005 5, RN-009 9, **RN-032 11**, RN-037 1 | NO (c) |
| 2026-07-15 07-11 | 2 (2) | 0 | 0 | RN-005 1, RN-009 5, **RN-032 8**, RN-037 1 | PASA |
| 2026-07-15 11-15 | 4 (4) | 0 | 0 | RN-001 1, RN-005 4, RN-009 5, **RN-032 9**, RN-037 1 | PASA; 7a |
| 2026-07-16 07-11 | 1 (1) | 0 | 0 | RN-005 4, RN-009 11, **RN-032 13**, RN-037 1 | PASA |
| 2026-07-16 11-15 | 3 (3) | 0 | 0 | RN-001 1, RN-005 8, RN-009 21, **RN-032 24**, RN-037 1 | NO (c) |
| 2026-07-17 07-11 | 4 (4) | 0 | 0 | RN-005 3, RN-009 6, **RN-032 8**, RN-037 1 | PASA |
| 2026-07-17 11-15 | 1 (1) | 0 | 0 | RN-001 1, RN-005 6, RN-009 7, **RN-032 9**, RN-037 1 | PASA |
| 2026-04-13 07-11 | 3 (3) | 2, 0 | 0 | RN-005 4, RN-009 9, RN-018 2, RN-037 1 | PASA; 7a, reserva |
| 2026-04-15 11-15 | 0 | 5, 0 | 0 | RN-001 1, RN-005 10, RN-009 18, RN-018 8, RN-037 1 | PASA; 7b |
| 2026-04-24 07-11 | 1 (0) | 4, 1 | 0 | RN-005 8, RN-009 12, RN-018 7, RN-037 1 | PASA; 7b, gastada |
| 2026-04-27 11-15 | 2 (2) | 1, 0 | 0 | RN-001 1, RN-005 8, RN-009 7, RN-018 2, RN-037 1 | PASA; 7b |
| 2026-01-19 11-15 | 3 (3) | 2, 0 | 0 | RN-001 1, RN-005 7, RN-009 9, RN-018 5, RN-037 1 | PASA; 7b |
| 2026-01-21 07-11 | 2 (2) | 1, 0 | 0 | RN-005 5, RN-009 6, RN-018 1, RN-037 1 | PASA; 7b, reserva |
| 2026-01-22 11-15 | 3 (3) | 3, 0 | 0 | RN-001 1, RN-005 3, RN-009 8, RN-018 4, RN-037 1 | PASA |

(Las otras sesiones de los días con bitácora, en el anexo.)

**Desde el 07-10 de 11 a 15 y hasta el 17, el bot no coloca nada**: RN-032 dispara en todas esas
sesiones (el riesgo de la operación no cabe antes del límite de la cuenta del mes). Sus láminas
serían todas de tipo b, y todas dirían también el freno de la cuenta. Lo mismo vale el 07-03 con
RN-036 (la racha).

**2026-07-07 de 07 a 11** (H3). Con la spec vigente la toma de antes de las 7 ya no vale (el
observador la ve en el cierre de las 07:00; la M1 previa que cruza cierra a las 06:59). La primera
toma de la sesión es la de las 08:10, y el bot llena 2 órdenes, ninguna en pareja. El trader, 4
operaciones, todas sin pareja. La lámina del trader de las 07:02 (corte en el cierre de las 07:02)
diría, por la bitácora de ese cierre: sesgo alcista, «Todavía no ha tomado la liquidez de M15 en
esta sesión.», y ningún freno. **Es la lámina de A-43 limpia, con la cuenta por mes.**

**2026-07-13 de 07 a 11.** El bot no coloca nada. RN-032 prohíbe abrir desde el cierre de las 07:00.
La toma de antes de las 7 (alto, M1 previa que cruza a las 06:53) ya no vale, y la primera toma de
la sesión es la de las 09:10. La lámina del trader de las 07:17 (corte en el cierre de las 07:17)
diría: sesgo bajista, «Todavía no ha tomado la liquidez de M15 en esta sesión.» **y** «No abre: el
riesgo de la operación no cabe antes del límite de la cuenta.». La lámina existe, pero enseña dos
causas: la de A-43 y el freno de la cuenta, que con una cuenta diaria no estaría. Es lectura de la
bitácora, no una lámina generada (`motor laminas` no se corrió sobre esa sesión).

### 0.3 · Las tres salidas para la pregunta fija (A-35 con A-43 sobre 07-07 y 07-13)

| Salida | Qué es | Coste medido | Riesgo |
|---|---|---|---|
| (a) Cuenta diaria en `motor laminas` y `motor decisiones` | Una opción `--diagnostico-cuenta-diaria` en los dos subcomandos, como la de `motor arnes` | **El motor ya lo admite**: `MotorCableado.cuenta_diaria` (`cableado.py:289`, `:334`, `:917`), y `decisiones.motor_nuevo` ya lo copia de la plantilla (`decisiones.py:125`). Falta solo la CLI: dos `add_argument` y una línea por subcomando para ponerlo en la plantilla, como `cli.py:2465` en el arnés (en torno a 10-20 líneas de `cli.py`). Además la etiqueta: hoy los ficheros de decisiones llevan `DIAGNOSTICO` en el nombre, y con la diaria necesitan la marca `cuenta=diaria`, como el arnés (`diagnostico.nombre_etiquetado`). Y los tests: `OPCIONES_DE_MAIN` de `test_laminas.py:781-784`, que fija las opciones de los tres subcomandos y cambiaría a propósito, más un test por subcomando de que la opción llega a la plantilla. En total 2-3 ficheros (`cli.py`, `tests/unit/test_laminas.py` y quizá `tests/unit/test_decisiones.py`) y unas 40-70 líneas. Paga la parte de G.2 de `motor decisiones` | Bajo en el motor, que no cambia. Pero `cli.py` está fuera del contrato de esta rama: sería una rama propia o una ampliación del contrato, y las láminas de la sesión saldrían con una cuenta que no es la de la corrida que cuenta (ADR-0092 §8), lo que tendría que decir la clave |
| (b) Preguntar sobre 07-13 sin lámina | El trader abre su replay del 07-13 y se le pregunta | Ningún fichero. La pregunta, en la hoja 09 | Sin la foto del bot, la contradicción entre lo dicho y lo hecho no se enseña: queda la voz del trader contra la nuestra. Y el replay lo prepara el trader (ADR-0093 §2) |
| (c) Solo 07-07, y otra sesión para A-35 con A-43 que la cuenta por mes no frene | El 07-07 ya enseña A-43 limpio (0.2). Para la segunda, las tomas de antes de las 7 de toda la construcción con la spec vigente | Ningún fichero de código. Medido: **17 tomas de antes de las 7 en 17 sesiones de 07 a 11** (`sesiones-9.txt`, al final): enero 5 (01-05, 01-06, 01-08, 01-23, 01-29), abril 5 (04-03, 04-10, 04-15, 04-23, 04-27), julio 2 (07-07, 07-13) y agosto 5 (08-05, 08-13, 08-17, 08-20, 08-24). En julio salen exactamente las dos de `filas-declaradas-a43.txt`, lo que comprueba el observador. Falta: que una de ellas tenga operación del trader y pase la compuerta. Las que tienen filas del trader en RECORRIDA-3 están en 0.4 (A-43) | Elegir «la que la cuenta no frene» es elegir por lo que hizo el bot, y R4.6 dice «nunca por cómo le fue al bot» (auditor, H8). El criterio defendible es otro: una sesión con toma previa y operación del trader después de las 7, por la compuerta. El freno cae o no cae, y se dice |

**Recomiendo (c) con el 07-07 como lámina principal y el 07-13 como pregunta sobre su lámina tal
cual (con el freno dicho)**: el 07-07 enseña A-43 sin ningún freno con la cuenta de la corrida que
cuenta, y no hace falta tocar `cli.py` antes de R4.7. La cuenta diaria (a) se paga mejor en su rama
de G.2.

### 0.4 · Las candidatas

Filas contadas sobre `anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt`: la línea base
vigente, **con la cuenta por mes y la spec anterior** a A-43 = `no_cuenta` (corría con `cuenta`) y
a nada más de lo activado desde entonces. Son las filas que PUEDE mover cada candidata (por sesión
o por patrón), no las que mueve: eso solo lo dice una corrida con el cambio. Con la cuenta por mes,
quitar o añadir una operación mueve el saldo y con él RN-032 y los lotes de días siguientes (H8):
cualquier cifra de abajo se lee con eso. Por guion: `anexos/PREPARACION-SESION-9/filas_9.py` →
`filas-9.txt`.

| Candidata | De dónde sale | Lo que ya dijo el trader (ids) | Lo decidido | Filas que puede mover (RECORRIDA-3, cuenta por mes): julio / total | Parámetro |
|---|---|---|---|---|---|
| A-35 con A-43 (S-1) | ACTIVAR-RESPUESTAS-2026-12-02.md:1321; HOJA-DE-RUTA.md:436 | A-35: `ev-v4-005053-885e2773`; vídeo del 2026-12-02 [01:15]-[05:10] (sin `fb-`, ACTIVAR-RESPUESTAS:1336). A-43: `ev-v3-000138-567dc5d7`, `ev-v3-000157-b26147c7`, `ev-v19-012529-685ae24d`, `fb-2026-11-20-sesion-08-08c80619` | A-43 = `no_cuenta` (CONFIRMED), ABIERTA solo por la retoma; A-35 ABIERTA y bloqueante | **A-43**, las 17 sesiones con toma previa: **7 / 63** (julio: P2 1, P3 2, P4 1, P5 2, T0 1; total: P1 3, P2 4, P3 17, P4 1, P5 27, P6 8, T0 3). Son las filas que `toma_antes_de_la_ventana` puede haber cambiado ya (la base es anterior). A-35: toda fila que dependa de qué pivote de M15 es la liquidez (P2-P5 y T0: julio 82 / total 315, RECORRIDA-3 §5) | `toma_antes_de_la_ventana`; `liquidez_m15_pivote_formado`, `liquidez_m15_mecha_que_vuelve` |
| A-58 (S-4) | ACTIVAR-RESPUESTAS:1321-1322; ACTIVAR-SESION-08.md:746-747 | `ev-v18-000822-57145b90`, `ev-v18-011054-fbf8e9ae`, `ev-v11-000038-fef9789d`; vídeo del 2026-12-02 [05:14]-[08:11], con [07:28]-[07:35] (sin id: abajo) | ABIERTA, `sesgo_h4_rango_nuevo` DEFAULT_AMBIGUOUS (ADR-0094) | P1 sesgo: **1 / 23** | `sesgo_h4_rango_nuevo` |
| A-13, el margen del break even | ACTIVAR-SESION-08.md:728-729 | 8 ítems de v6 y v9 (`ambiguedades.yaml`, A-13); CONTRASTE-TRADER §7 (audios de las 10:01 y 10:02, sin literal) | ABIERTA por el margen; el criterio, al cierre (7a) | Ninguna fila de patrón: el break even no cambia entradas, sino cómo se cierra (no lo mide el emparejamiento por entrada, `PROJECT_STATE.md:138`) | `break_even_criterio_ruptura` (y el margen, sin parámetro aún, E21) |
| «Qué ves como zona de control», sobre 2026-04-27 11-15 | ACTIVAR-SESION-08.md:726-727 | Las zonas: `ev-v4-001909-54ac2edd` (A-20) | A-20 RESUELTA (no se pregunta cuántas: H7) | La sesión: 3 filas en RECORRIDA-3 (P2 y P3 del trader, P5 del bot; contadas con `grep` en `patrones-cuenta-por-mes.txt`, porque `filas-9.txt` solo lista las sesiones de A-43 y A-59). Las de RN-009: el gate dispara en casi todas las sesiones (0.2) | `zonas_control_max_por_esquema` (decidido); la pregunta es de vocabulario |
| S-22 sobre un día real («¿cuál es tu punto?») | ACTIVAR-SESION-08.md:730 | S-22 en la 7b (SESION-08-EXTRACCION.md) | Activada en la 7b: «S-22 no cambia el motor» (ACTIVAR-SESION-08.md:702-704) | Ninguna fila que cambie hoy | — (comprueba lo activado) |
| A-53 | ACTIVAR-SESION-08.md:731-732 | `ev-v9-013205-85840dcc` | ABIERTA, `se_mueve` DEFAULT_AMBIGUOUS | P5 y P7 de julio (18 + 2) y total (143 + 3) como techo; la ablación no está medida | `orden_pendiente_al_abrir_escenario` |
| La reentrada (ADR-0083 D1, con RN-019) | ACTIVAR-SESION-08.md:733-734 | La 7b, S-4 («igual») | RN-019 no dispara nunca (`PROJECT_STATE.md:92`) | P7 entradas repetidas: **2 / 3** | ADR-0083 D1; RN-019 (sin parámetro) |
| B-10 | ACTIVAR-SESION-08.md:737; PREGUNTAS-7B.md | — | Tal como está en PREGUNTAS-7B | Las suyas, en PREGUNTAS-7B.md | — |
| A-59 | ACTIVAR-SESION-08.md:738-739 | `ev-v17-014103-8cf3e7fb`, `ev-v17-014235-f3375358`, `ev-v17-014350-ec133d13`, `ev-v20-010243-21636d5f`, `ev-v20-010354-ada60dca` | ABIERTA, `espera` DEFAULT_AMBIGUOUS (ADR-0097) | Las 21 sesiones con espera: **17 / 73** (julio: P2 3, P3 4, P4 1, P5 4, P7 1, T0 4). **2026-07-08 de 11 a 15**: el trader compra a las 13:43:35 y el bot esperaba, en ese mismo cierre, con el 0 de la caja del lado malo (zona:132). Es su fila P4 «sin orden». La lámina b de esa sesión cae justo en el cierre de la espera (0.7) | `orden_stop_lado_malo` |
| A-48 | ACTIVAR-SESION-08.md:740-745; RESPUESTAS-TRADER-2026-12-01.md:343 | `ev-v3-010818-010bd2b3`, `ev-v3-011540-5425b533`, `ev-v3-010648-0039e34d`, `ev-v7-002403-8344331d`; nota del 2026-12-01 [00:00]-[00:27] (S-3, sin `fb-`); CONTRASTE-TRADER §7 | ABIERTA, `ultimo_pivote_m1` DEFAULT_AMBIGUOUS | P2 entrada (dónde va el 0): **8 / 34** | `orden_stop_punto`, `caja_bloque` |
| B-15 | ACTIVAR-SESION-08.md:748 | — | Para el bloque | Su sesión, 2026-07-01 11-15: **NO PASA** la compuerta (§3 b)) | — |

**Ninguna repregunta lo decidido**: la de cuántas zonas de control sale (A-20 RESUELTA; H7), S-22
solo se comprueba sobre un día, y A-43 solo por la retoma.

**Cómo se citaría 07:28 de A-58.** No tiene `ev-` ni `fb-`: está en
`video-whatsapp-2026-12-02-0833-respuestas.mp4` (material del trader del 2026-12-02,
`fuentes.yaml:490-508`, sin entrada vN), y el literal [07:28]-[07:35] es de los que Aleks confirmó
escuchando (ACTIVAR-RESPUESTAS-2026-12-02.md:304, :337). En la hoja 09, como «Lo que nos has dicho»,
se citaría por el fichero y el instante, con la frase confirmada tal cual y la remisión a esa línea
del informe. Si hace falta un id, la vía es un ítem de evidencia nuevo con fuente ese fichero, en la
rama de la hoja (decisión en la PARADA final, punto 6).

### 0.5 · Los días: la compuerta de ADR-0093 §3 a) a c) y las H4 cargadas

Guion de la rama: `anexos/PREPARACION-SESION-9/compuerta_9.py`, sobre el patrón de
`anexos/LAMINAS-7B/compuerta_7b.py` con `h4_cargadas.py` dentro (mínimo 60 H4 cerradas al abrir), y
la «posible M» de RECORRIDA-3 (la vigente; RECORRIDA-2 al lado). Marca las sesiones ya operadas en
la 7a (las sesiones 1 a 4 y la reserva del 2026-04-13; SESION-07-EXTRACCION.md:87, :96) y en la 7b
(las 1 a 4 y la reserva del 2026-01-21; SESION-08-EXTRACCION.md §4). Salida:
`anexos/PREPARACION-SESION-9/compuerta-9.txt`.

- Construcción: 76 días dev; casos_ocultos 34, casos_reservados 34; días dev en cualquiera: 0.
- §3 b) excluye 2026-01-02, 2026-04-01, 2026-07-01 y 2026-08-03.
- «posible M»: 24 filas en 11 sesiones (RECORRIDA-3); 18 en 7 (RECORRIDA-2).
- **Julio del 1 al 17: pasan 21 de 26 sesiones; de ellas, 17 son día nuevo.** No pasan: 07-01 de 7
  a 11 y de 11 a 15 (b)), 07-10 de 7 a 11 (c): hora perdida 05Z y 2 «posible M»), 07-14 de 11 a 15
  (c): 12Z) y 07-16 de 11 a 15 (c): 11Z y 2 «posible M»). Todas con 134 a 207 H4 cargadas.
- **Abril y enero: pasan las 7**; día nuevo, solo 2026-01-22 de 11 a 15 (87 H4). 2026-01-19 de 11 a
  15 abre con 69 H4, la más justa.
- **2026-07-07 07-11 PASA (158 H4), día nuevo**; **2026-07-13 07-11 PASA (182 H4), día nuevo**;
  **2026-07-08 11-15 PASA (165 H4), día nuevo**.

Con 0.2 al lado: de las 17 sesiones de julio que pasan y son día nuevo, en 9 el bot no coloca nada
por RN-032 (07-10 11-15, 07-13 las dos, 07-14 07-11, 07-15 07-11, 07-16 07-11 y 07-17 las dos) o por
RN-036 (07-03 11-15). Su lámina sería de tipo b y diría el freno.

### 0.6 · El mirador (solo la lista; nada se ha abierto)

**Las reglas, copiadas tal cual** (VIDEO-JULIO.md):

> 0. Qué cuenta como «un gráfico de un mes que no sea julio». Opción (a), precisada:
>    - Las velas de contexto de otros meses, a la izquierda de un gráfico de julio, se pueden ver. Las velas no son holdout (ADR-0021 §1; CLAUDE.md, «Que se puede mirar y que no», punto 2). No se describen, no se comparan con nada y no se usan. Se declaran una vez en la fila del día de HOLDOUT-EXPOSICIONES («fotogramas de v11-v14 con velas de contexto de meses anteriores a julio, sin marcas del trader»).
>    - Lo que NO se mira de otro mes:
>      · el cursor del replay situado fuera de julio de 2026;
>      · las marcas del trader (cajas, niveles, líneas, órdenes o posiciones) sobre velas de un día que no sea de julio de 2026;
>      · cualquier panel de operaciones o de estadística.
>      Si un fotograma lo trae, se cierra, no se describe, se apunta vídeo e instante y se declara el mismo día. No es PARADA: sigue con el siguiente instante localizado.
>    - PARADA solo si el trader opera o comenta en voz operaciones de otro mes. Es un tramo que podría tener que ir a tramos_no_citables.yaml, y eso lo decide el consultor.

(Respuesta a la PARADA 1, punto 0; VIDEO-JULIO.md:1171-1178.)

> 1. Versión activa: opción (a).
>    - La nueva queda activa.
>    - Donde solo la vieja tiene texto, se cita la vieja por su id (transcript show --transcripcion <id>), y cada cita del informe dice de qué id sale.
>    - Para localizar fotogramas vale el texto de cualquiera de las dos versiones: las dos transcriben el mismo vídeo, y lo que localiza una cuenta como localizado (ADR-0038 §1).
>
> 2. Una operación que cae en un hueco sin texto en ninguna de las dos versiones va como NO LOCALIZABLE (HUECO DEL ASR), separada de NO APARECE. En los huecos no se abre ningún fotograma: muestrear está prohibido (ADR-0038). Las 3 «sin ver» del 10 de julio se cuentan igual que NO LOCALIZABLE en F5: no están comprobadas.

(Respuesta a la PARADA 4, puntos 1 y 2; VIDEO-JULIO.md:1387-1392.) Y la de la PARADA final, punto 0
(VIDEO-JULIO.md, el hallazgo del consultor): «un fotograma de un backtest solo se abre después de que
la voz o un fotograma ya abierto sitúen ese tramo en el mes permitido, y nunca en el arranque de una
grabación».

**(a) Qué hizo el precio antes de las 7 y qué tomó el trader**

| Sesión | Instante | De dónde | Qué sirve | Estado |
|---|---|---|---|---|
| 07-07 07-11 | v12 0:14:00 (`fr-v12-3eeb8cf9/840000`) | VIDEO-JULIO.md:311 y :471-472 (trazos del trader sobre ~07:00-07:21; la compra de las 07:50 con «Stop order executed») | El gráfico de la sesión con lo que trazó el trader al empezar | **Ya abierto: se reutiliza** |
| 07-07 07-11 | Los precios de la toma previa: bajo de M15 formado a las 06:45, cruzado con cuerpo por la M1 que cierra a las 06:59 (Dukascopy) | ACTIVAR-RESPUESTAS-2026-12-02.md:687-695 | Lo que vio el bot antes de las 7 | **Ya medido: se reutiliza** |
| 07-07 07-11 | v12 0:10:10 y 0:10:49 (voz activa `tr-v12-…cb502503`: «no se rompe el rango todavía, entonces, nos enfocamos en 3 alcistas»; «tres días, dos días creo que lo…») | Transcripción filtrada (`corpus transcript show --video v12`) | Puede ser el arranque del 07-07 (o el final del 06): el fotograma decide el día. Entre 0:10:49 y 0:17:25 no hay más texto | **Nuevo**, fuera de huecos (v12 tiene huecos en 481-610 s y desde 1661 s: VAD-JULIO.md:99) y fuera de tramos no citables (v12 no tiene ninguno) |
| 07-13 07-11 | v13 0:05:30 (`fr-v13-8c1e06fb/330000`) y 0:06:37 (`…/397000`) | VIDEO-JULIO.md:318, :517-518 (caja de Gann ~07:10-07:20; la venta de las 07:17:55) | El gráfico con la venta del trader y su caja | **Ya abiertos: se reutilizan** |
| 07-13 07-11 | Los precios de la toma previa: alto de M15 formado a las 06:45, cruzado por la M1 que cierra a las 06:53 | ACTIVAR-RESPUESTAS:688-690 | Lo que vio el bot antes de las 7 | **Ya medido: se reutiliza** |
| 07-13 07-11 | Antes de las 7 en la voz: **ningún instante nuevo**. La voz del arranque (0:00:06) cae en el tramo no citable 0:00:00-0:00:35; de 0:00:29 a 0:04:56 la activa (`tr-v13-…7f5333a0`) tiene un hueco, y la vieja (`…1aeb45d5`) no tiene texto hasta 0:05:03. Lo siguiente (0:04:56-0:05:32, el break even y la zona de control) es después de la entrada, junto a 0:05:30, ya abierto | Transcripciones filtradas, las dos versiones | — | **NO LOCALIZABLE** (tramo no citable + hueco del ASR): no se abre nada |

**(b) El instante de cada orden del trader en las sesiones de julio candidatas.** VIDEO-JULIO §3.3-3.5
(VIDEO-JULIO.md:432-560) da, para los 13 días del 1 al 17, cada operación del trader con su
fotograma ya abierto o NO LOCALIZABLE; esos se reutilizan. Para las candidatas que salen de 0.4:
- 2026-07-07 07-11: las operaciones 1-2 (07:02 y 07:17) en `…/840000` (APARECE, débil); la 3 en
  `…/840000` (COINCIDE); la 4 en `…/900000-915000` (VIDEO-JULIO.md:471-473). Ninguna nueva.
- 2026-07-13 07-11: la venta de las 07:17:55 en `…/330000` (APARECE; :517). Ninguna nueva.
- 2026-07-08 11-15 (A-59): su operación, por VIDEO-JULIO §3.3; si su fotograma no está abierto, se
  localiza por la voz de v12 en torno a «continuamos con la siguiente sesión» (0:20:05, día 8; :313)
  antes de la del día 9 (0:24:52). No se ha buscado esta noche: va a la lista de la PARADA final.

### 0.7 · Las esperas en las láminas

**Cómo dibuja hoy `motor laminas` los no envíos.** El recolector copia en cada cierre los nuevos
`c.ctx.no_enviadas` (`laminas.py:301-304`) y los guarda en la foto (`Foto.no_enviadas`,
`laminas.py:206`), solo si ese cierre es una foto. En una lámina de tipo b sin orden viva,
`_sin_orden` los convierte en «Iba a colocar la orden y no la envía: no cabe en la cuenta (…)»
(`laminas.py:1236-1242`, `FRASE_NO_ENVIADA`, `:669`). No hay marca en el dibujo.

**De dónde sale la espera.** `ContextoDia.esperas` (`primitivas_broker.py:180-181`): por espera,
(instante ms del primer cierre sin enviar, zona, orden enviada después o None); se abre en
`primitivas_broker.py:677-682` y se cierra con la orden en `:684-687`. Está en el mismo `c.ctx` que
ya lee el recolector (`decisiones.py:504-509` la lee igual).

**Qué pasa hoy (medido en el código).** En un cierre de espera, RN-011 y RN-015 disparan, no nace
ninguna orden, no hay bloqueo ni no envío. En una lámina de tipo b cuyo corte cae ahí, `_sin_orden`
no tiene causa y, con RN-011 entre las disparadas, **lanza `LaminaError` («sin orden y sin ninguna
causa de la lista cerrada», `laminas.py:1250-1252`)**: la llamada entera no escribe nada. No es
teórico. El trader del **2026-07-08 de 11 a 15** compra a las 13:43:35, y el corte de su lámina b
es el cierre de las 13:43. Es el cierre en que el bot espera con zona:132 (bitácora de 0.2, en
`data/`; `cuenta-por-mes.txt` de RECORRIDA-3, `### Esperas`). Que `main` da ese error en esa
sesión se deduce del código y de la bitácora; no lo medí con `motor laminas` sobre `main`. Y en
una de tipo a, la orden que se envió tras esperar sale como «Coloca la orden…», sin decir que esperó.

**La propuesta** (solo `laminas.py` y `laminas_svg.py`):
1. La foto copia la lista (`Foto.esperas`, tuplas de enteros y cadenas, con valor por defecto vacío)
   en cada cierre que fotografía, como copia los no envíos.
2. **Tipo b, en el cierre de la espera** (RN-011 o RN-015 disparan, la zona de la caja tiene una
   espera abierta y no hay orden viva): una causa nueva en la sustentación, en vez del `LaminaError`:
   «Iba a colocar la orden de compra y no la envía todavía: desde el cierre de la vela de las 13:42,
   el precio está por encima del 0 de la caja. La enviará cuando un cierre de M1 deje el precio por
   debajo del 0, y la caja sigue valiendo.» (en venta, «por debajo» / «por encima»).
3. **Tipo a** (y la orden viva de una b), si su orden se envió tras esperar: «Antes esperó: desde el
   cierre de la vela de las 09:08, el precio estaba por encima del 0 de la caja, y la envía cuando un
   cierre de M1 lo deja por debajo.»
4. **En el dibujo**: en el M1 y en el M1 de cerca, una línea vertical discontinua en la vela de M1
   cuyo cierre empezó la espera, rotulada «espera», si cae dentro de la ventana del panel.
5. En el idioma del trader y sin ids de reglas, fechas, lote ni dinero: pasa `comprobar_texto`.

**La sesión de la prueba real de F1: 2026-07-08 de 11 a 15.** Tiene una espera, pasa la compuerta
y es día nuevo (0.5), y su lámina b cae en el cierre de la espera. Sin F1 daría `LaminaError`; con
F1 tiene que enseñar la frase y la marca. La otra candidata, 2026-07-10 de 07 a 11 (o6 se envió
tras esperar y se llenó: lámina a), no pasa la compuerta c), y la descarto para lo que se enseña
(H10).

**La PARADA condicional no salta**: ninguna FALSA en 2, 3, 4, 6 o 7, y la espera no exige tocar otro
fichero. Sigo con F1.

### Lo que no pude medir

- Que `motor laminas` sobre `main` dé `LaminaError` en 2026-07-08 de 11 a 15: deducido del código y
  de la bitácora; correrlo son dos corridas sobre toda la construcción que el encargo no pide.
- Qué diría cada lámina de 0.2 frase a frase: la tabla da lo que la bitácora tiene en la sesión;
  las láminas solo se generan en F1 para una sesión.
- Las filas que mueve de verdad cada candidata: hace falta una corrida con cada cambio (0.4 da las
  que puede mover).

### Exposiciones declaradas

La fila del día de `HOLDOUT-EXPOSICIONES.md` (21:45): cada `make check`, la corrida de 0.2, el guion
de la compuerta y la prueba de F1 calientan con el M1 de marzo y de junio (meses con días
reservados). Nada más: ninguna transcripción cruda, ningún fotograma, ninguna fecha reservada.

## Desviaciones

1. **El guion de 0.5 carga `horas_perdidas.py` por una ruta literal**, no calculada como
   `compuerta_7b.py`: la guardia negó la forma calculada («la ruta del fichero que carga no se
   calcula»; regla de la PARADA de la fase 0 de `trabajo/guardia-g1`, punto 9) y su mensaje dice cómo
   escribirla, con la ruta literal, para que pueda leer lo que se carga. Así la guardia ve y lee el
   módulo; no se esconde nada. Lo declaro por si se lee como «reescribir para que no la vea»; el
   comando exacto que negó, para que lo lance Aleks con «!» si prefiere la forma de `main`:
   `uv run python docs/validation/anexos/PREPARACION-SESION-9/compuerta_9.py` con la línea
   `ruta = REPO / "docs/validation/anexos/RESPALDO-M1/horas_perdidas.py"`.
2. **La corrida de 0.2 es `motor decisiones` sobre los cuatro meses de construcción** (una sola, con
   un guion que observa), no una por mes, y la prueba de F1 corre el motor sobre toda la
   construcción (siempre lo hace `motor laminas`). Leo la prohibición del encargo como de `motor
   arnes` (ADR-0070 §3); ninguna de las dos escribe el informe del arnés ni da veredicto.
3. **0.4 no hace la lista para clasificar** que el repo deja a esta rama (H5): el encargo no la pide.

## Comandos, tal como se ejecutaron (fase 0)

- `git fetch origin`, `git rev-parse main origin/main`, `git rev-parse "stable/F39x-activar-respuestas^{commit}" main^1`, `git ls-remote --tags origin stable/F39x-activar-respuestas`, `git ls-remote --heads origin`, `gh run view 46996965839 --json status,conclusion,headSha,workflowName`.
- `uv run botsito state check`; `uv run python scripts/contrato_rama.py`; `uv run botsito knowledge validate > <carpeta de trabajo>/kv.log 2>&1` (0 ERROR).
- `uv run python docs/validation/anexos/PREPARACION-SESION-9/sesiones_9.py data/preparacion-sesion-9/decisiones 2026-01,2026-04,2026-07,2026-08 2026-07-01,2026-07-02,2026-07-03,2026-07-06,2026-07-07,2026-07-08,2026-07-09,2026-07-10,2026-07-13,2026-07-14,2026-07-15,2026-07-16,2026-07-17,2026-04-13,2026-04-15,2026-04-24,2026-04-27,2026-01-19,2026-01-21,2026-01-22` (salida a la carpeta de trabajo; al anexo sin las líneas `OK:` y sin CR).
- `uv run python docs/validation/anexos/PREPARACION-SESION-9/compuerta_9.py` (el primer intento, negado por la guardia: desviación 1).
- `uv run python docs/validation/anexos/PREPARACION-SESION-9/filas_9.py > docs/validation/anexos/PREPARACION-SESION-9/filas-9.txt`.
- `uv run botsito corpus transcript show --video v12 --t0 0:09:00 --t1 0:22:00`; `--video v13 --t0 0:00:36 --t1 0:06:40`, y la misma con `--transcripcion tr-v13-large-v3-int8-float16-1aeb45d5`.
- Lecturas de las bitácoras de `data/preparacion-sesion-9/decisiones/` con `grep` y los precios tapados.

## F1 · Las esperas en las láminas

Con la propuesta de 0.7, sin esperar al consultor (el encargo lo manda así). Commit de la fase 0:
`eb9a93f3`.

**El cambio**, solo en `src/botsito/engine/laminas.py` y `src/botsito/engine/laminas_svg.py`
(`git diff main --stat -- src`: esos dos ficheros, 101 líneas añadidas y 4 quitadas):
- `Foto.esperas`: copia de `c.ctx.esperas` en cada foto, en tuplas, con valor por defecto vacío;
  el recolector la llena en `_foto`.
- `_espera_del_cierre`: la espera en curso EN ESE cierre (RN-011 o RN-015 disparan, la caja que se
  enseña tiene una espera abierta y no nace ninguna orden). Una espera abierta de un cierre
  anterior en que la orden ya no se prepara no se dice: la lista solo guarda el primero, y en julio
  la caja cambia de id en el cierre siguiente (bitácora del 07-08, zona:132 → 133).
- En la lámina b sin orden viva, esa espera es una causa de la lista cerrada (`FRASE_ESPERA`, o
  `FRASE_ESPERA_FUERA` si la vela nace antes de la ventana), en vez del `LaminaError`. En la orden
  de una lámina (a, o la viva de una b) que se envió tras esperar, `FRASE_TRAS_ESPERA`. El lado:
  `LADO_MALO` (en la compra, el precio por encima del 0; en la venta, por debajo).
- `Dibujo.espera` y, en `laminas_svg._m1`, una vertical discontinua con el rótulo «espera» en la
  vela cuyo cierre empezó la espera, en el M1 y en el M1 de cerca, si cae dentro del panel.
- `comprobar_texto` no cambia: las frases nuevas no llevan fechas, ids, lote ni dinero (lo comprueba
  el test de la lámina b).

**Los tests** (6 funciones nuevas; `Tests Currently Passing` 2257 → 2263):
`tests/unit/test_laminas_svg.py`: `test_la_lamina_b_en_el_cierre_de_la_espera_la_dice_y_la_marca`,
`test_sin_la_espera_ese_mismo_cierre_sigue_siendo_un_error` (el control: el cierre de antes),
`test_una_espera_de_otra_caja_o_sin_preparar_la_orden_no_se_dice`,
`test_la_orden_enviada_tras_esperar_lo_dice` y `test_la_espera_dice_su_lado`;
`tests/unit/test_laminas.py`: `test_la_foto_copia_las_esperas_del_cierre` (un recolector que mete
una espera antes de la colocación de o1 y otra después: la foto lleva la primera y no la segunda).
Los 82 tests de `test_laminas.py`, `test_laminas_svg.py` y `test_laminas_registro.py` pasan; `ruff
check`, `ruff format --check` y `mypy` de los dos módulos, limpios.

**Regresión contra main (skill `comparar-con-main`, «probar un test con el código de main»).**
Antes: `git status --short` con los 4 ficheros de F1 sin estadiar, ramas `main` y la de trabajo, 184
tags, un solo worktree. Clon `git worktree add --detach C:/cm9/main main` (una carpeta nueva de un
nivel: `C:\cm` ya tenía restos de otras sesiones y no se tocó), con su `config/settings.local.toml`
apuntando al `data/` real; los dos ficheros de test de la rama copiados dentro; los tests de las
láminas son sintéticos y no escriben en `data/`. `uv run pytest tests/unit/test_laminas_svg.py
tests/unit/test_laminas.py -q -p no:cacheprovider -k espera -rA` en el clon de `main`:

```
PASSED tests/unit/test_laminas_svg.py::test_sin_la_espera_ese_mismo_cierre_sigue_siendo_un_error
FAILED tests/unit/test_laminas_svg.py::test_la_lamina_b_en_el_cierre_de_la_espera_la_dice_y_la_marca
FAILED tests/unit/test_laminas_svg.py::test_una_espera_de_otra_caja_o_sin_preparar_la_orden_no_se_dice
FAILED tests/unit/test_laminas_svg.py::test_la_orden_enviada_tras_esperar_lo_dice
FAILED tests/unit/test_laminas_svg.py::test_la_espera_dice_su_lado - Attribut...
FAILED tests/unit/test_laminas.py::test_la_foto_copia_las_esperas_del_cierre
```

(`TypeError: Foto.__init__() got an unexpected keyword argument 'esperas'`, `module
'botsito.engine.laminas' has no attribute 'LADO_MALO'`, `'Foto' object has no attribute
'esperas'`.) El control pasa en `main`: **en `main`, el cierre de la espera es `LaminaError`**. Después:
`git worktree remove --force C:/cm9/main` (`--force` porque quedaban los dos tests copiados y el
`settings.local.toml`, sin seguir), `git worktree prune`; `git worktree list`, `git status --short`,
`git branch --list` y los 184 tags, como antes. La carpeta vacía `C:\cm9` se queda: la comprobación
de seguridad de Claude Code no dejó borrarla con `rmdir` (para Aleks).

**El recuadro de ADR-0097**, junto al pasaje de «Impacto» que corrige, con fecha y rama; el cuerpo,
intacto (`git diff main -- docs/adr/0097-la-orden-cuyo-0-queda-del-lado-malo-espera.md`: solo líneas
añadidas).

**La prueba real**, una:
`uv run botsito motor laminas --sesiones 2026-07-08:11-15 --salida <carpeta de trabajo de la sesión>/laminas-f1`
(fuera del repo, borrada después). Exit 0. Por terminal: «base con el recolector: (31, 157, 26,
928, 0, 0, 0)» y «base sin el recolector: (31, 157, 26, 928, 0, 0, 0)»: la comprobación interna
pasa. 1 lámina (0 de tipo a, 1 de tipo b); 707,7 s; pico 637,1 MiB.
- **Qué se ve** (abierto el HTML): el corte, a las 13:43 (la vela de las 13:42), con el sesgo, la
  toma de M15, la caja y su punto, y en la sustentación: «Iba a colocar la orden de compra y no la
  envía todavía: desde el cierre de la vela de las 13:42, el precio está por encima del 0 de la
  caja. La enviará cuando un cierre de M1 deje el precio por debajo del 0, y la caja sigue
  valiendo.». En el dibujo, dos verticales discontinuas rotuladas «espera», una en el M1 y otra en
  el M1 de cerca, en la vela de las 13:42. Es justo el cierre en que el trader compra (13:43:35):
  la lámina enseña al trader que el bot quería entrar donde él entró y esperó porque el precio ya
  había pasado el 0 (A-59).
- **b1 y el LaminaError de la Technical Debt, sobre esta corrida**: (a) `LaminaError` = **0** (la
  llamada escribió; sin F1 esta sesión era el `LaminaError` de 0.7); (b) b1, cortes con
  `detenido_por_tope` encendido = **0** (ni la frase de RN-020 ni la de RN-029 en el HTML, por
  conteo). Como en LAMINAS-7B F2.2.

**PROJECT_STATE.md**: sale de Technical Debt la línea «`motor laminas` no dibuja las esperas de
ADR-0097…», que deja de ser verdad (solo presente), y `Tests Currently Passing` dice 2263.

## Estado

EN CURSO: fase 0 y F1 hechas; falta la PARADA final (informe, CI de Linux y revisor).
