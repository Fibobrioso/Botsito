# PREPARACION-SESION-9 · La fase 0 de la sesión 9 con el trader y las esperas en las láminas (R4.6)

> PLANTILLA: informe de la rama `trabajo/preparacion-sesion-9`. Estado: EN CURSO (el estado, también al final). La base,
> la apertura, la fase 0 (0.0 a 0.7), F1, las desviaciones, los comandos, «Lo que necesito que
> decidas» y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/preparacion-sesion-9`, abierta el 2026-12-02 desde `main` en e8d22ea0 (el commit de
estado sobre el merge 73b5e705 del tag `stable/F39x-activar-respuestas`). Encargo:
`docs/encargos/trabajo-preparacion-sesion-9.md`. Tramo: R4 (R4.6 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action). Riesgo: alto. Tag previsto al cerrar: F39y (no se crea en esta rama).

Sin R, sin PnL y sin ninguna fecha reservada en este informe ni en sus anexos, **salvo la salida del
diagnóstico de cuenta diaria de F2** (`anexos/PREPARACION-SESION-9/diaria.DIAGNOSTICO.cuenta=diaria.txt`),
que lleva, como toda salida del arnés, las posiciones con su R, la curva de equity y la rentabilidad
(desviación 6; revisor de 2026-12-03, a1). Todas las fechas que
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
| B-10 | ACTIVAR-SESION-08.md:737; `docs/sesion-7/PREGUNTAS-7B.md:366` | Lo de A-46 (RESUELTA) y S-23 de la 7b; la pregunta va solo por la toma, que no contestó (ACTIVAR-SESION-06.md:602-605) | **S-23 frente a A-46: ya estaba decidido y no hay REOPEN** (ACTIVAR-SESION-08.md:691-693). Queda solo la parte de la toma: si la toma de la mañana vale por la tarde con el mismo sesgo | Sin recuento por fila en PREGUNTAS-7B (`—`); en la línea base, las sesiones de 11 a 15 cuya liquidez se tomó en la de 07 a 11 no están contadas aquí | A-46 por la toma: `toma_antes_de_la_ventana` no aplica (es de antes de las 7); la toma de una sesión anterior del día no cuenta (`primitivas.py:320-324`, A-46) |
| A-59 | ACTIVAR-SESION-08.md:738-739 | `ev-v17-014103-8cf3e7fb`, `ev-v17-014235-f3375358`, `ev-v17-014350-ec133d13`, `ev-v20-010243-21636d5f`, `ev-v20-010354-ada60dca` | ABIERTA, `espera` DEFAULT_AMBIGUOUS (ADR-0097) | Las 21 sesiones con espera: **17 / 73** (julio: P2 3, P3 4, P4 1, P5 4, P7 1, T0 4). **2026-07-08 de 11 a 15**: el trader compra a las 13:43:35 y el bot esperaba, en ese mismo cierre, con el 0 de la caja del lado malo (zona:132). Es su fila P4 «sin orden». La lámina b de esa sesión cae justo en el cierre de la espera (0.7) | `orden_stop_lado_malo` |
| A-48 | ACTIVAR-SESION-08.md:740-745; RESPUESTAS-TRADER-2026-12-01.md:343 | `ev-v3-010818-010bd2b3`, `ev-v3-011540-5425b533`, `ev-v3-010648-0039e34d`, `ev-v7-002403-8344331d`; nota del 2026-12-01 [00:00]-[00:27] (S-3, sin `fb-`); CONTRASTE-TRADER §7 | ABIERTA, `ultimo_pivote_m1` DEFAULT_AMBIGUOUS | P2 entrada (dónde va el 0): **8 / 34** | `orden_stop_punto`, `caja_bloque` |
| B-15 | ACTIVAR-SESION-08.md:748 | — | Para el bloque | Su sesión, 2026-07-01 11-15: **NO PASA** la compuerta (§3 b)) | — |

**Ninguna repregunta lo decidido**: la de cuántas zonas de control sale (A-20 RESUELTA; H7), S-22
solo se comprueba sobre un día, y A-43 solo por la retoma.

**Cómo se citaría 07:28 de A-58.** No tiene `ev-` ni `fb-`: está en
`video-whatsapp-2026-12-02-0833-respuestas.mp4` (material del trader del 2026-12-02,
`fuentes.yaml:490-508`, sin entrada vN), y el literal [07:28]-[07:35] es de los que Aleks confirmó
escuchando (ACTIVAR-RESPUESTAS-2026-12-02.md:304, :337). **[Corregido el 2026-12-03, revisor b1: :304
es la columna «Lo que dice la filtrada», la del ASR; la frase que confirmó Aleks es la de :443, «el
rango de aquí se podría pasar aquí, porque esa zona es como un impulso que no ha roto por debajo para
seguir buscando operaciones alcistas», la que lleva `ambiguedades.yaml:2061`.]** En la hoja 09, como «Lo que nos has dicho»,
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
| 07-07 07-11 | Antes de las 7 en la voz: **ningún instante nuevo**. La voz más cercana, v12 0:10:10 («no se rompe el rango todavía, entonces, nos enfocamos en 3 alcistas»), es del **07-06 de 11 a 15** según VIDEO-JULIO.md:612, y 0:10:49 va pegada a ella; después no hay texto hasta 0:17:25, que ya es posterior al fotograma del 07-07 (0:14:00) | Transcripción filtrada (`corpus transcript show --video v12`, activa `tr-v12-…cb502503`, la única de v12); VIDEO-JULIO.md:612 | — | **NO LOCALIZABLE por la voz**: lo que hay que ver del 07-07 antes de las 7 se mira en `…/840000`, ya abierto, y nada más |
| 07-13 07-11 | v13 0:05:30 (`fr-v13-8c1e06fb/330000`) y 0:06:37 (`…/397000`) | VIDEO-JULIO.md:318, :517-518 (caja de Gann ~07:10-07:20; la venta de las 07:17:55) | El gráfico con la venta del trader y su caja | **Ya abiertos: se reutilizan** |
| 07-13 07-11 | Los precios de la toma previa: alto de M15 formado a las 06:45, cruzado por la M1 que cierra a las 06:53 | ACTIVAR-RESPUESTAS:688-690 | Lo que vio el bot antes de las 7 | **Ya medido: se reutiliza** |
| 07-13 07-11 | Antes de las 7 en la voz: **ningún instante nuevo**. La voz del arranque (0:00:06) cae en el tramo no citable 0:00:00-0:00:35; de 0:00:29 a 0:04:56 la activa (`tr-v13-…7f5333a0`) tiene un hueco, y la vieja (`…1aeb45d5`) no tiene texto hasta 0:05:03. Lo siguiente (0:04:56-0:05:32, el break even y la zona de control) es después de la entrada, junto a 0:05:30, ya abierto | Transcripciones filtradas, las dos versiones | — | **NO LOCALIZABLE** (tramo no citable + hueco del ASR): no se abre nada |

**(b) El instante de cada orden del trader en las sesiones de julio candidatas.** VIDEO-JULIO §3.3-3.5
(VIDEO-JULIO.md:432-560) da, para los 13 días del 1 al 17, cada operación del trader con su
fotograma ya abierto o NO LOCALIZABLE; esos se reutilizan. Para las candidatas que salen de 0.4:
- 2026-07-07 07-11: las operaciones 1-2 (07:02 y 07:17) en `…/840000` (APARECE, débil); la 3 en
  `…/840000` (COINCIDE); la 4 en `…/900000-915000` (VIDEO-JULIO.md:471-473). Ninguna nueva.
- 2026-07-13 07-11: la venta de las 07:17:55 en `…/330000` (APARECE; :517). Ninguna nueva.
- 2026-07-08 11-15 (A-59): la compra de las 13:43:35 en `fr-v12-3eeb8cf9/1442000` (APARECE: «Order
  Added · Stop loss added!» con el cursor en ~13:41; VIDEO-JULIO.md:477). Ya abierto. Ninguna nueva.
- 2026-07-06 07-11 (A-59, la espera enviada después): las operaciones 1-3 (08:22-08:34) son NO
  LOCALIZABLES (hueco del ASR de v12, 481-610 s; VIDEO-JULIO.md:468) y la 4 está en `…/615000` y
  `…/690000` (:469). Ninguna nueva.

**Resumen del mirador: ningún instante nuevo hace falta, ni es localizable sin muestrear.** Todo lo
que se puede mirar ya está abierto (`fr-v12-3eeb8cf9/840000`, `…/900000-915000`, `…/1442000`,
`…/615000`, `…/690000`; `fr-v13-8c1e06fb/330000` y `…/397000`) o medido
(ACTIVAR-RESPUESTAS-2026-12-02.md:687-695). Lo de antes de las 7 en v13 cae en el tramo no citable o
en el hueco del ASR, y en v12 no hay voz del 07-07 antes de 0:14:00.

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
reservados). Y una segunda fila del mismo día (23:53, tras el hallazgo a1 del revisor): las
lecturas de la transcripción FILTRADA de v12 y v13 por la CLI para el mirador (julio, material de
desarrollo), y la precisión de que `motor decisiones` corrió con los cuatro meses enteros. Ninguna
transcripción cruda, ningún fotograma, ninguna fecha reservada.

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
4. **0.2 no da, sesión a sesión, la frase de cada lámina** (revisor, b2): da lo que la bitácora tiene
   en la sesión (si coloca, sus esperas y qué freno dispara) y la frase solo donde importa para la
   pregunta fija (07-07 y 07-13, leídas de la bitácora) y para F1 (07-08 de 11 a 15, generada). Las
   láminas de todas las sesiones son trabajo de la rama que las genere, tras la PARADA final.
5. **Los hallazgos del revisor y la fila de HOLDOUT de las 23:53** (a1): la primera fila del día no
   nombraba las lecturas de la transcripción filtrada de v12 y v13; entra una segunda fila del mismo
   día, antes de medianoche.
6. **La salida de la corrida diaria (F2) se commitea con sus secciones de R y rentabilidad**, como
   la de RECORRIDA-3: la orden del consultor la manda al anexo, y eso choca con la regla del encargo
   de no commitear resultados de operación. Va a la PARADA final.
7. **`para_clasificar_9.py` lleva sus rutas literales** por una negativa de la guardia (F2), la misma
   salida que el punto 7 de la respuesta dio por válida.
8. **Las notas de voz del 2026-12-01 se citan por fichero e instante en S-1 y en S-3** (F3, tras el
   revisor del 2026-12-03, b2 y b3): el punto 6 de la respuesta da esa vía para A-58; en S-3 es A-58, y
   en S-1 (A-35) la uso para que la hoja no vuelva a preguntar lo que ya contestó. Son frases que Aleks
   escuchó (RESPUESTAS-TRADER-2026-12-01.md:501 y :506), sin `ev-` ni `fb-`.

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
pasa. Los recuentos de láminas, solo por terminal (encargo). 707,7 s; pico 637,1 MiB.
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

**Comandos de F1, tal como se ejecutaron:**
- `uv run pytest tests/unit/test_laminas.py tests/unit/test_laminas_svg.py tests/unit/test_laminas_registro.py -q -p no:cacheprovider`;
  `uv run ruff check …`, `uv run ruff format --check …` y `uv run mypy src/botsito/engine/laminas.py src/botsito/engine/laminas_svg.py`.
- La regresión: `git worktree add --detach C:/cm9/main main`; `cp` de los dos tests; en el clon,
  `uv run pytest tests/unit/test_laminas_svg.py tests/unit/test_laminas.py -q -p no:cacheprovider -k espera -rA`;
  `git worktree remove --force C:/cm9/main`; `git worktree prune`.
- `uv run botsito motor laminas --sesiones 2026-07-08:11-15 --salida <carpeta de trabajo>/laminas-f1`
  (log fuera del repo), y sobre su salida `grep` de las frases, de `class="espera"` y de las frases
  de RN-020 y RN-029 (conteo); `rm -r` de la carpeta.
- `uv run botsito state check` (pedía 2263); `make check > make-check.log 2>&1` (exit 0, 3859 passed,
  6 xfailed, `SELLO` sobre `c3b10293…`); commit `3e81d73a`.
- `git push origin trabajo/preparacion-sesion-9:refs/heads/fix/preparacion-sesion-9`.

## Lo que necesito que decidas

1. **La salida para la pregunta fija (0.3).** Opciones: (a) cuenta diaria en `motor laminas` y
   `motor decisiones` (rama propia o ampliación del contrato: `cli.py` y sus tests, unas 40-70
   líneas; el motor ya la admite); (b) preguntar sobre el 07-13 sin lámina; (c) el 07-07 como lámina
   de A-43 (la cuenta por mes lo enseña limpio, sin ningún freno) y el 07-13 con su lámina tal cual,
   con el freno de la cuenta dicho. Recomiendo (c): el 07-07 ya es la lámina limpia, con la cuenta de
   la corrida que cuenta, y no hace falta tocar `cli.py` antes de R4.7. Coste de (a): una rama de
   CLI y láminas con una cuenta que no es la pre-registrada (ADR-0092 §8), que la clave tendría que
   decir. La paga mejor G.2.
2. **Las técnicas y el bloque de días.** Propongo tres preguntas técnicas: **A-35 con A-43** (la
   retoma, sobre la lámina del 07-07 de 07 a 11 y la del 07-13 de 07 a 11); **A-59** (sobre la lámina
   del 2026-07-08 de 11 a 15, donde el bot esperó con el precio pasado el 0 en el mismo cierre en
   que el trader compró: la pregunta de ACTIVAR-SESION-08.md:738-739, sobre ese día real); y **A-58**
   sobre una H4 real con [07:28]-[07:35] como «Lo que nos has dicho». Y un bloque de 6 sesiones, todas
   PASA (0.5):

   | Sesión | Sirve a | Trader (sin pareja) / bot llenadas | Freno en la sesión | Día nuevo |
   |---|---|---|---|---|
   | 2026-07-07 07-11 | A-35 con A-43 | 4 (4) / 2 | ninguno | sí |
   | 2026-07-13 07-11 | A-35 con A-43 | 1 (1) / 0 | RN-032 | sí |
   | 2026-07-08 11-15 | A-59 | 1 (1) / 0 | ninguno | sí |
   | 2026-07-06 07-11 | A-59 (la espera que se envía después) y A-58 (P1, VIDEO-JULIO.md:611) | 4 (3) / 4 | ninguno | sí |
   | 2026-04-27 11-15 | «qué ves como zona de control» (la herencia; solo la lámina, no se opera) | 2 (2) / 1 | ninguno | no (7b) |
   | 2026-01-22 11-15 | reserva (la de la 7b que no se hizo; P1 por una ruptura de 2 puntos, toca A-16: PREPARACION-SESION-7.md:358) | 3 (3) / 3 | ninguno | sí |

   Filas de la línea base que tocan (RECORRIDA-3, cuenta por mes, 0.4): el 07-07, 6; el 07-13, 1;
   el 07-08 de 11 a 15, 1; el 07-06 de 07 a 11, 7; el 04-27 de 11 a 15, 3. B-15 (el 07-01 de 11 a
   15) NO PASA la compuerta (§3 b)): fuera del bloque, salvo que decidas otra cosa. A-48 (la zona de
   control completamente validada) no tiene aún una sesión medida: hace falta mirar una lámina, y
   eso es tuyo o de Aleks.
3. **¿Corrida sobre toda la construcción con la spec vigente?** Opciones: (a) una corrida de
   **diagnóstico** con `motor arnes --simular` y la spec 19.1.6, que no cuenta (ADR-0070 §3), para
   la lista para clasificar del punto 5, porque la línea base vigente (RECORRIDA-3) es anterior a
   A-43 = `no_cuenta` y a todo lo activado desde entonces; (b) ninguna: la lista se hace sobre
   RECORRIDA-3, diciendo que es de la spec anterior. Recomiendo (a): unos 12 minutos, y la lista de
   la sesión 9 saldría de la spec con la que se van a hacer las láminas. Coste de (b): la lista
   clasificaría filas que A-43 ya ha movido (las 63 de 0.4).
4. **El mirador (0.6).** Ningún instante nuevo hace falta ni es localizable sin muestrear: todo lo
   que sirve ya está abierto (v12 `…/840000`, `…/900000-915000`, `…/1442000`, `…/615000`,
   `…/690000`; v13 `…/330000`, `…/397000`) o medido (los precios de las dos tomas previas,
   ACTIVAR-RESPUESTAS-2026-12-02.md:687-695). Lo de antes de las 7 del 07-13 cae en el tramo no
   citable de v13 o en su hueco del ASR. Recomiendo no abrir nada nuevo.
5. **La lista para clasificar, sin R** (la herencia H5, que el encargo no pedía). Opciones: (a) la
   hace esta rama tras tu respuesta, con un guion propio que no imprima R; (b) la hace la rama de
   la hoja 09. Recomiendo (a), sobre la corrida del punto 3. ADR-0093 §1 hace salir las preguntas de
   esa clasificación, y es la rama que prepara.
6. **Cómo se cita 07:28 de A-58.** Opciones: (a) por el fichero y el instante, con la frase que Aleks
   confirmó (ACTIVAR-RESPUESTAS-2026-12-02.md:304 [:443: corregido, ver 0.4]); (b) un ítem de evidencia nuevo con ese fichero
   de fuente. Recomiendo (a) para la hoja 09: el literal ya está confirmado y escrito. Coste de (b):
   una rama que toca `knowledge/evidence/`.
7. **La desviación 1** (la ruta literal en `compuerta_9.py` por la negativa de la guardia):
   ¿válida, o prefieres que Aleks lance con «!» la forma de `main`?

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`, riesgo alto, encargo tal cual, contrato del encargo | Hecho | `eb9a93f3`; `docs/encargos/trabajo-preparacion-sesion-9.md`; `contrato.yaml` |
| 2 | La base comprobada con git; PARADA si no cuadra | Hecho, cuadra | §Base |
| 3 | Fila de HOLDOUT del día, estadiada antes de la primera corrida y el primer make check | Hecho | fila del 2026-12-02 de esta rama (21:45) |
| 4 | 0.0, las 14 afirmaciones | Hecho | §0.0; `auditor-encargo.md` |
| 5 | 0.1 herencias | Hecho | §0.1 (H1-H14) |
| 6 | 0.2 con `motor decisiones --bitacora`: si coloca, qué freno, y qué contaría su lámina | Parcial: por sesión, recuentos, esperas y frenos de la bitácora (una corrida de los cuatro meses por un guion que observa, desviación 2); la frase de la lámina, solo para el 07-07, el 07-13 y el 07-08 de 11 a 15 (en F1, generada). Las demás, sin generar: hacerlo son dos corridas sobre toda la construcción por llamada (desviación 4) | §0.2; `sesiones-9.txt`; «Lo que no pude medir» |
| 7 | 0.3 las tres salidas con su coste y una recomendación | Hecho | §0.3 |
| 8 | 0.4 las candidatas, con fuentes, ids, filas y parámetros; 07:28; sin repreguntar lo decidido | Hecho | §0.4; `filas-9.txt` |
| 9 | 0.5 la compuerta con guion propio y 60 H4 | Hecho | §0.5; `compuerta-9.txt` |
| 10 | 0.6 el mirador, solo la lista, con las reglas copiadas | Hecho | §0.6 |
| 11 | 0.7 las esperas: hoy, de dónde, propuesta | Hecho | §0.7 |
| 12 | Commit de la apertura, la fase 0 y los anexos | Hecho | `eb9a93f3` |
| 13 | PARADA condicional | No saltó | §0.0, §0.7 |
| 14 | F1: solo `laminas.py` y `laminas_svg.py` y sus tests; un test que rompe en main | Hecho | §F1; `git diff main --stat -- src` |
| 15 | F1: la comprobación interna sigue pasando | Hecho | «base con/sin el recolector» iguales |
| 16 | F1: el recuadro de ADR-0097, cuerpo intacto | Hecho | §F1 |
| 17 | F1: una prueba real fuera del repo, borrada; qué se ve; b1 y LaminaError | Hecho: 0 y 0 | §F1 |
| 18 | F1: commit propio | Hecho | `3e81d73a` |
| 19 | Informe con todo y «Lo que necesito que decidas» (1)-(4) | Hecho, con (5)-(7) añadidos | este informe |
| 20 | Push como `fix/` y CI de Linux | Ver §CI | §CI |
| 21 | Revisor con los tres alcances | Ver su informe | §Revisor |
| 22 | QUÉ NO CAMBIA: la spec, parametros, ambiguedades, feedback, evidencia, knowledge/, holdout, guardias, .claude/, Makefile, pyproject, uv.lock, HOJA-DE-RUTA, transcribir_sesion.py, informes cerrados y sus anexos; ninguna decisión del motor; ningún fotograma | Hecho | `git diff --stat main...HEAD`: solo rutas del contrato (abajo) |

`git diff --stat main...HEAD` (sin contar este commit): `PROJECT_STATE.md`, `contrato.yaml`, el
encargo, `docs/state/HISTORIA.md`, `HOLDOUT-EXPOSICIONES.md`, este informe y su carpeta de anexos,
ADR-0097, `laminas.py`, `laminas_svg.py`, `test_laminas.py` y `test_laminas_svg.py`.

## Para la orden de cierre (preparado, SIN aplicar)

> **Recuadro (2026-12-03, F6 de la respuesta del consultor a la PARADA final).** Lo de debajo de este
> recuadro, escrito antes de la respuesta, queda superado por esto. Las tres propuestas, simuladas
> sobre COPIAS de `PROJECT_STATE.md` y de `docs/plan/HOJA-DE-RUTA.md` con el guion
> `simular_cierre_9.py` (en la carpeta de trabajo de la sesión): PROJECT_STATE con la F nueva pesa
> 23.472 bytes (hoy 24.712; tope 25.000: OK) con las mismas secciones en el mismo orden
> (`test_project_state`); la hoja de ruta da **a 0, b 0, c 0 y d 0** (`problemas_a` a `problemas_d`
> de `tests/unit/test_hoja_de_ruta.py`), y las dos sustituciones de la hoja casan una vez cada una.
>
> - **Marcador** (`HOJA-DE-RUTA.md`, «## Marcador», tras la fila del 2026-11-22), la fila del punto 3:
>   `| 2026-12-03 | PREPARACION-SESION-9.md | — (solo diagnóstico) | 22.2 / 17.3 | — | — |`
> - **Next Action, F** (`PROJECT_STATE.md:28`, entera; 2.225 → 985 bytes): «F. La sesión 7 (7a y 7b,
>   R4.3), ingerida y ACTIVADA; A-35, A-43, A-48 y A-58, respondidas en parte el 2026-12-02
>   (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta; A-43, abierta solo
>   por la retoma. La sesión 9, preparada (PREPARACION-SESION-9.md y docs/sesion-9/PREGUNTAS.md: S-1
>   A-35 con A-43, S-2 A-59 y S-3 A-58, el bloque de días y sus láminas, fuera del repo), sin grabar
>   hasta R4.7; las láminas ya dibujan las esperas de ADR-0097. La corrida (3) de ADR-0070 §3 dio «no»
>   (RECORRIDA-CONSTRUCCION-3.md); la línea base vigente es
>   anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt; el pivote de ADR-0093 §6, «una sesión más».
>   La meta de ADR-0098 (salida C), ADR-0099 (F17, sin correr) y el backtest del trader con costes
>   (ADR-0100: enero y julio de 2024), en R4.7 y R4.10 de la hoja de ruta. El vídeo de mapeo (recibido
>   el 2026-11-18): SIN ABRIR y fuera del repo, no se ingiere; octubre y noviembre de 2026,
>   reservados. R6a, en los huecos.» Lo que sale de la F vive en la hoja de ruta (R4.6 `:436`, R4.7
>   `:444`, R4.8 `:456`, R4.10 `:472`, R4.3 `:408`) o en su informe (el recorte de 1.569 bytes del
>   diagnóstico de la noche, bloque C, partía de esta misma F).
> - **HOJA-DE-RUTA.md, R4.6, «Estado»** (`:440`): «- **Estado:** método acordado, sin rama; la sesión
>   siguiente a la 7b se prepara y no se graba hasta que cierre R4.7 (salida C de ADR-0098 §3). La lista
>   para clasificar, sin R, la hace la rama que la prepare.» → «- **Estado:** método acordado; la sesión
>   9, preparada en `trabajo/preparacion-sesion-9` (PREPARACION-SESION-9.md; docs/sesion-9/PREGUNTAS.md),
>   con la lista para clasificar sin R (anexos/PREPARACION-SESION-9/lista-para-clasificar-9.txt) y sus
>   láminas, fuera del repo; no se graba hasta que cierre R4.7 (salida C de ADR-0098 §3).»
> - Technical Debt: la línea de las esperas ya salió en F1 (`3e81d73a`).

- **Next Action, F**: «Lo siguiente: la rama que prepara la sesión 9 (R4.6), que paga la deuda de las
  láminas y no graba hasta R4.7.» → «La deuda de las láminas, pagada (las esperas se dibujan;
  PREPARACION-SESION-9.md, F1). Lo siguiente: la respuesta del consultor a la PARADA final de
  trabajo/preparacion-sesion-9 (salida de A-43, bloque de días, la lista para clasificar), y no se
  graba hasta R4.7.»
- **HOJA-DE-RUTA.md, R4.6, «Estado»**: añadir «la fase 0 de la sesión 9, medida
  (PREPARACION-SESION-9.md); las láminas dibujan las esperas de ADR-0097».
- Technical Debt: la línea de las esperas ya salió en F1 (`3e81d73a`).

## CI de Linux

Empujada sin tocar la local: `git push origin trabajo/preparacion-sesion-9:refs/heads/fix/preparacion-sesion-9`.
- **Run 47037570369** sobre `3e81d73a` (F1): `failure` con **un solo test**,
  `tests/unit/test_cli.py::test_state_check_ok_on_real_repo` (`assert 1 == 0`: la rama declarada no
  es `fix/…`), «1 failed, 3761 passed, 103 skipped in 489.85s». Es el único fallo aceptado
  (encargo; RITUAL.md). Ruff y el resto, en verde.
- El commit del informe completo se empuja igual y su run se anota en el mensaje final a Aleks (el
  informe no puede citar el run de su propio commit).
- **Run 47042970321** sobre `555cc9cc` (el informe de la primera PARADA final): el mismo fallo
  aceptado y nada más (1 failed, 3761 passed, 103 skipped).
- **Run 47059296751** sobre `311138be` (F3 a F5 de la respuesta a la PARADA final): `failure` con un
  solo test, `test_state_check_ok_on_real_repo` («1 failed, 3764 passed, 103 skipped in 388.89s»): el
  fallo aceptado.

## Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | bloquea | Arreglado: segunda fila del 2026-12-02 en HOLDOUT-EXPOSICIONES (23:53), con las lecturas de la transcripción filtrada de v12 y v13 por la CLI; §Exposiciones y desviación 5 |
| a2 | menor | Arreglado en la misma fila: `motor decisiones` corrió con los cuatro meses enteros |
| a3 | menor | Este commit lleva su `make check` sellado; «Estado» deja de decir EN CURSO |
| b1 | importa | Arreglado: el recuento de láminas de la prueba real sale del informe (solo por terminal) |
| b2 | importa | Arreglado en el informe: la fila 6 de «El encargo, punto por punto» pasa a Parcial con su motivo, y la desviación 4 lo declara |
| b3 | importa | Arreglado: la fila de B-10 de 0.4 dice lo decidido (S-23 frente a A-46, sin REOPEN; ACTIVAR-SESION-08.md:691-693), lo que queda (la toma) y dónde vive |
| b4 | menor | Arreglado: `docs/sesion-7/PREGUNTAS-7B.md:366` |

## Informe del revisor (subagente `revisor`, 2026-12-02), tal cual

> ## Informe del revisor · trabajo/preparacion-sesion-9 · 2026-12-02
>
> Rama revisada: eb9a93f3 y 3e81d73a sobre main e8d22ea0 (merge-base e8d22ea04272…). El informe lo leí del árbol de trabajo, con 122 líneas añadidas y 5 quitadas sin commitear.
>
> **Lo más urgente:** la fila de HOLDOUT-EXPOSICIONES de hoy no declara las lecturas de la transcripción filtrada de v12 y v13 (hallazgo a1). El último commit es de las 23:44 y la fila tiene que entrar hoy, o pasa a ser «escrita tarde».
>
> ### Eje (a) · Reglas de la casa
> Resumen: 1 bloquea, 0 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | bloquea | **Faltan en HOLDOUT-EXPOSICIONES las lecturas de la transcripción filtrada de v12 y v13** (julio de 2026, material de desarrollo). CLAUDE.md pide declarar también el material de desarrollo el mismo día («Material de DESARROLLO… se declara igual el mismo día»), y las filas anteriores lo hacen con `transcript show` de v11 y de v23. La fila de esta rama no las nombra. El informe dice «Nada más», cuando sí se leyeron. Se arregla con una fila (o un añadido) de hoy antes de las 00:00 | `PREPARACION-SESION-9.md:380`: `corpus transcript show --video v12 --t0 0:09:00 --t1 0:22:00`; `--video v13 --t0 0:00:36 --t1 0:06:40`, y la misma con `--transcripcion tr-v13-…1aeb45d5`. `PREPARACION-SESION-9.md:353-355`: «Nada más: ninguna transcripción cruda, ningún fotograma…». En `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md`, la fila nueva solo trae (1) make check, (2) motor decisiones, (3) la compuerta y (4) motor laminas. Antecedentes: `grep -c 'transcript show' HOLDOUT-EXPOSICIONES.md` → 7 |
> | a2 | menor | **La fila (2) se queda corta sobre lo que corrió `motor decisiones`.** Dice que corrió «sobre las sesiones de julio del 1 al 17 y las candidatas de abril, enero y agosto», pero corrió sobre los cuatro meses enteros. Los meses reservados que se leen al calentar son los mismos (marzo y junio, PS:101), así que no cambia la exposición | `sesiones-9.txt:1`: `--meses 2026-01,2026-04,2026-07,2026-08` |
> | a3 | menor | **El informe todavía no está terminado ni sellado.** Los cambios sin commitear del informe no tienen sello, y el commit que los lleve necesita su propio make check. «Estado» sigue en EN CURSO | `git diff --stat -- docs/validation/PREPARACION-SESION-9.md`: 127 líneas. El SELLO de `make-check.log` es del árbol c3b10293…, que es el `HEAD^{tree}` de 3e81d73a |
>
> Comprobado sin hallazgos:
> - **El contrato.** `uv run python scripts/contrato_rama.py` → «CONTRATO: 19 ficheros dentro del contrato de trabajo/preparacion-sesion-9 (riesgo alto, artefacto docs/validation/PREPARACION-SESION-9.md, tramo 'R4', 1 comprobaciones para el revisor)» / «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-02 para trabajo/preparacion-sesion-9, estadiada», exit 0.
> - **`make check`.** No lo ejecuté porque escribe. Su evidencia, `make-check.log`: «3859 passed, 6 xfailed», «SELLO: make check en verde sobre el arbol c3b102937e…» (igual al árbol de HEAD) y «PICO DE MEMORIA … 578 MiB».
> - **Fuente:, ambigüedades, tres guardias de `cita`, evidencia nueva.** La rama no toca `knowledge/`, así que no aplican: no hay trailers que comprobar ni regímenes que vigilar (evidence, feedback, manifests, corpus, libros.yaml), ni cambios en ambiguedades.yaml, ni sitios nuevos con `cita`, ni ítems de evidencia nuevos (`git diff --name-status main...HEAD`).
> - **Holdout.** Nada en `knowledge/cases/holdout/`. Ningún fotograma abierto: el mirador solo reutiliza los ya abiertos.
> - **ADR-0097.** Solo líneas añadidas: un recuadro `>` con fecha y rama, junto al pasaje de «Impacto». `## Estado` sigue empezando por `ACTIVE`. Pasan los tests de laminas y `test_adr.py`.
> - **Ficheros con régimen.** HISTORIA, 178 líneas añadidas y 0 quitadas: el Archivo 93 es el PS de main (175 líneas más la cabecera). PROJECT_STATE sustituye sin «Lo anterior:», saca la deuda pagada y pesa 24.712 bytes. HOLDOUT, una fila añadida.
> - **Ningún informe cerrado tocado.** Los únicos `docs/validation/*.md` que cambian son el informe nuevo y HOLDOUT.
> - **Citas comprobadas contra su fuente:**
>   - `cableado.py:289/334/917` (`cuenta_diaria`), `decisiones.py:125` y `cli.py:2465`, `:2769`;
>   - `primitivas_broker.py:180-181` y `:677-687`;
>   - en main, `laminas.py:1252` «sin orden y sin ninguna causa de la lista cerrada» y `:302-304`;
>   - VIDEO-JULIO.md:1171-1178 y :1387-1392, copiadas tal cual, y :936 para la regla de la PARADA final.
> - **Desviación 1** (la ruta literal en `compuerta_9.py`). Es la salida que ya se aceptó en `SELLO-RESPALDO-M1.md:385-386` («Las rutas, literales en la llamada: así corre»). Está declarada y va como decisión (7): no la cuento como rodear la guardia.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 3 importa, 1 menor. Requisitos: 20 hechos, 3 parciales, 1 no hecho (pendiente).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Abrir con abrir-rama, encargo tal cual, contrato | Hecho | eb9a93f3; `contrato.yaml` igual al del encargo:19-54 |
> | 2 | Base comprobada | Hecho | informe:17-24 (no repetí el `gh run view` de main) |
> | 3 | Fila de HOLDOUT estadiada antes de correr nada | Hecho, pero incompleta (a1) | G2 del contrato; la hora (21:45), según la propia fila |
> | 4 | 0.0, las 14 afirmaciones | Hecho | informe:44-59 |
> | 5 | 0.1 herencias | Hecho | informe:75-90 |
> | 6 | 0.2 «qué contaría hoy su lámina», sesión a sesión, sin R | Parcial | La tabla da recuentos y frenos (informe:109-143). La frase de la lámina solo está para 07-07 y 07-13 (informe:152-165), y «Lo que no pude medir» (:346-347) lo admite. En «El encargo, punto por punto» (:541) sale como «Hecho (otra forma)», por otra razón (b2) |
> | 7 | 0.3 tres salidas con coste y recomendación | Hecho | informe:169-178 |
> | 8 | 0.4 candidatas: origen, ids, decidido, filas julio/total, parámetro por opción, cita de 07:28 | Parcial | Falta casi todo en la fila de B-10 (b3) |
> | 9 | 0.5 compuerta con guion propio, ≥60 H4, contada | Hecho | `compuerta_9.py:103-116` imprime `casos_ocultos`/`casos_reservados` solo como `len()`. En `compuerta-9.txt:2-3`: «34; 34», «0; 0» |
> | 10 | 0.6 mirador, solo lista, reglas copiadas | Hecho | informe:241-293 |
> | 11 | 0.7 esperas: hoy, de dónde, propuesta | Hecho | informe:297-340 |
> | 12 | Commit de apertura y fase 0 | Hecho | eb9a93f3 |
> | 13 | PARADA condicional evaluada | Hecho (no salta) | informe:61, :339 |
> | 14 | F1: el diff de src solo toca los dos laminas*.py | Hecho | `git diff main --stat -- src`: laminas.py 88 y laminas_svg.py 17, «2 files changed, 101 insertions(+), 4 deletions(-)» |
> | 15 | F1: un test sintético que rompe en main | Hecho (según el informe) | Salida de la regresión pegada en informe:423-434: 5 FAILED y el control PASSED en main. En la rama pasan las 6 funciones nuevas (lo comprobé) |
> | 16 | F1: comprobación interna con y sin recolector | Hecho (según el informe) | informe:446-447 |
> | 17 | F1: recuadro de ADR-0097 con el cuerpo intacto | Hecho | diff: solo `+` |
> | 18 | F1: prueba real fuera del repo, qué se ve | Hecho, con los recuentos en el informe (b1) | informe:444-456 |
> | 19 | F1: b1 y LaminaError = 0 | Hecho (según el informe) | informe:457-460 |
> | 20 | F1: commit propio | Hecho | 3e81d73a |
> | 21 | Informe con «Lo que necesito que decidas» (1)-(4) | Hecho, y añade (5)-(7) | informe:478-530 |
> | 22 | Push como fix/ y CI de Linux | Parcial | `git ls-remote --heads origin`: `3e81d73a… refs/heads/fix/preparacion-sesion-9`. `gh run list`: run 47037570369, `in_progress`. El informe aún no tiene §CI |
> | 23 | QUÉ NO CAMBIA | Hecho | `--name-status`: solo rutas del contrato; la línea `base:` es igual con y sin observador |
> | 24 | Estado final «Rama lista para la respuesta del consultor a la PARADA final, NO cerrada.» | No hecho (pendiente de la CI y del revisor) | informe:576, EN CURSO |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | **El informe trae los recuentos de láminas, y el encargo los quería solo por terminal.** Dice: «en el informe di qué sesión era y qué se ve; los recuentos de láminas, solo por terminal» | encargo:90. Informe:448: «1 lámina (0 de tipo a, 1 de tipo b)» |
> | b2 | importa | **0.2 no da, sesión a sesión, lo que contaría cada lámina.** La tabla de «El encargo, punto por punto» lo pone como «Hecho (otra forma)», citando la desviación 2, que trata de otra cosa (una sola corrida). Lo que falta solo lo admite «Lo que no pude medir» | encargo:77. Informe:541 frente a :346-347 |
> | b3 | importa | **La fila de B-10 en 0.4 está casi vacía.** Sin ids, sin filas, sin parámetro, y «Lo decidido: Tal como está en PREGUNTAS-7B». No dice lo que trae ACTIVAR-SESION-08: que el fondo de B-10 (S-23 frente a A-46) «ya estaba decidido y no hay REOPEN». Eso pesa en «Ninguna repregunta lo decidido» | informe:199. ACTIVAR-SESION-08.md:691-692. encargo:79 |
> | b4 | menor | **«PREGUNTAS-7B.md» se cita sin ruta.** En `docs/validation/` no existe: está en `docs/sesion-7/PREGUNTAS-7B.md` | informe:199. Un `grep` sobre `docs/validation/PREGUNTAS-7B.md` da «No such file» |
>
> Los tres alcances que pediste:
> - **(1) Sin R y sin fechas reservadas: se cumple.**
>   - En el informe, los anexos, el ADR y los tests, las fechas de mercado son todas de 2026-01, -04, -07 (solo del 1 al 17) y -08. El resto son fechas de documento (2026-10/11/12) o sintéticas (2030-01-15).
>   - Ningún R, PnL ni lote: `grep` de patrones de R, PnL y lote en los .txt y el informe, solo texto que dice «sin R».
>   - La compuerta, solo contada (fila 9).
>   - Que esas fechas no estén en `casos_reservados` no lo pude cruzar directamente (abajo). Lo que lo sostiene: `compuerta-9.txt:3` da 0 días dev en reservados, y todas las fechas de mercado son de construcción.
> - **(2) F1: se cumple.** El test rompe en main según la regresión pegada; el diff de src está acotado; el ADR, intacto.
> - **(3) HOLDOUT-EXPOSICIONES: la fila cubre las cuatro cosas que nombras**, pero no las lecturas de la transcripción (a1).
>
> ### Lo que no pude comprobar
> - **El cruce de fechas contra `casos_reservados`/`casos_ocultos`, solo por recuento.** La guardia negó el `python -c` que lo hacía: «el codigo nombra la carpeta ., que contiene material protegido». No lo reescribí para rodearla. Lo sustituyen `compuerta-9.txt:1-3` y el reparto de fechas por mes descrito arriba.
> - **Volver a ejecutar la regresión contra main.** Necesita un worktree, y eso escribe. Me fío de la salida pegada (informe:423-434).
> - **`make check`.** Escribe. Evidencia: `make-check.log`, con su SELLO y su PICO.
> - **La prueba real de `motor laminas` y lo que se ve en su HTML.** La carpeta ya está borrada y correrla escribe. Solo tengo lo que dice el informe.
> - **Que `auditor-encargo.md` esté copiado tal cual,** y la hora de estadiado de la fila (21:45).
> - **La CI de `fix/preparacion-sesion-9`:** sigue en curso.
> - **Si enero calienta con diciembre de 2025.** `arnes.dias_de_mercado` (arnes.py:~206) intenta leer el mes anterior. Tomo como buena la práctica de PS:101 (marzo y junio).
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 2. Read: encargo, `contrato.yaml`, el informe (dos tramos), `compuerta_9.py`, `compuerta-9.txt`, `sesiones_9.py`, `sesiones-9.txt`, `filas-9.txt`, ACTIVAR-SESION-08.md:686-749, GUARDIA-G1.md:664-677
> 3. `uv run python scripts/contrato_rama.py`
> 4. `uv run python -c "…casos_ocultos/casos_reservados…"` → negado por la guardia
> 5. `grep -ohE '20[0-9]{2}-…'` (fechas por mes, luego las distintas de construcción, luego las demás con su línea) sobre el informe, los anexos, ADR-0097 y los tests de laminas
> 6. `grep -nE` de patrones de R, PnL y lote sobre los .txt de los anexos y el informe
> 7. `git diff main --stat -- src`; `git diff main...HEAD -- docs/adr/0097-…md`; `git diff main...HEAD --name-status`
> 8. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md PROJECT_STATE.md`; `--numstat` de HISTORIA y recuento de líneas quitadas
> 9. `grep` de «calienta con» y «transcript show» en HOLDOUT-EXPOSICIONES.md; `grep` de «calient» en PROJECT_STATE.md; `grep` de `def dias_de_mercado` en arnes.py
> 10. `ls -la make-check.log`; `grep` de SELLO, PICO, passed y failed; `git log -1`; `git rev-parse HEAD^{tree}`
> 11. `git ls-remote --heads origin`; `grep -n '^## '` del informe; `gh run list --branch fix/preparacion-sesion-9 --limit 3 --json …`
> 12. `sed`/`grep` de citas: cableado.py, decisiones.py, cli.py, primitivas_broker.py, `git show main:src/botsito/engine/laminas.py`
> 13. `git diff main...HEAD -- src/botsito/engine/laminas.py src/botsito/engine/laminas_svg.py`
> 14. `git diff main...HEAD -- tests/ | grep '^+def test_'` (antes, una forma combinada con pytest, negada por la guardia)
> 15. `uv run pytest tests/unit/test_laminas.py tests/unit/test_laminas_svg.py tests/unit/test_laminas_registro.py tests/unit/test_adr.py -q -p no:cacheprovider` → todo verde
> 16. `git diff … HISTORIA.md | grep '^+' | head`; `git show main:PROJECT_STATE.md | wc -l`; `wc -c PROJECT_STATE.md`; `git diff --stat` del informe; `grep Estado` de ADR-0097
> 17. `grep` de B-10 en ACTIVAR-SESION-08.md; Glob de `**/PREGUNTAS-7B.md`
> 18. `sed`/`grep` de VIDEO-JULIO.md:1171-1178, :1387-1392 y :929-936; `grep 'sitúen ese tramo'`; `grep` de la regla sobre rutas calculadas y `sed` de SELLO-RESPALDO-M1.md:380-395

## Estado al llegar a la PARADA final (2026-12-03, 00:35)

Rama lista para la respuesta del consultor a la PARADA final, NO cerrada (commit 555cc9cc; CI run 47042970321, solo el fallo aceptado de state check).

## Respuesta del consultor a la PARADA final (2026-12-03)

Copiada tal cual (también al final del encargo):

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA FINAL de trabajo/preparacion-sesion-9 (2026-12-03). Empieza SOLO cuando hayas terminado el diagnóstico sin rama de esta noche (su RESUMEN entregado). Copia esta respuesta tal cual en el informe, en una sección «Respuesta del consultor a la PARADA final», y aplícala punto por punto. La rama sigue sin cerrar.
>
> PASO 0. git status limpio; estás en trabajo/preparacion-sesion-9 con HEAD 555cc9cc; ningún make check ni pytest corriendo. Mira la CI del run 47042970321 (gh run view suelto): si tiene otro fallo además de test_state_check_ok_on_real_repo, PARADA. Fila de HOLDOUT-EXPOSICIONES de hoy (2026-12-03) para esta rama, estadiada antes de la primera corrida o del primer make check de hoy, nombrando todo lo que corre abajo (la corrida del arnés, motor laminas y los make check calientan con el M1 de marzo y de junio).
>
> DECISIONES (una por punto de «Lo que necesito que decidas»):
> 1. Salida (c): el 2026-07-07 07-11 es la lámina de A-43 y el 2026-07-13 07-11 lleva su lámina tal cual, con el freno de la cuenta dicho. Por qué: el 07-07 enseña la toma limpia con la cuenta que cuenta, y no hace falta tocar cli.py antes de R4.7. La cuenta diaria en motor laminas y motor decisiones queda para su rama de G.2. En «Para Aleks» del 07-13, una línea: en esa lámina el bot no abre por el límite de la cuenta simulada del mes, que no es una regla del trader; la pregunta es solo sobre lo de antes de las 7.
> 2. Las técnicas, tres: S-1 A-35 con A-43 (la retoma, sobre 07-07 y 07-13), S-2 A-59 (sobre 2026-07-08 11-15) y S-3 A-58 (sobre una H4 real, con [07:28]-[07:35]). Bloque de días, el que propones: 07-07 07-11, 07-13 07-11, 07-08 11-15 y 07-06 07-11, que opera el trader; 04-27 11-15, solo lámina, para «qué ves como zona de control» (no se opera); y 01-22 11-15 de reserva. B-15 fuera (no pasa §3 b)) y a «Las que no caben». A-48: no es técnica. Si una de las láminas del bloque enseña una zona de control completamente validada, va como pregunta sobre esa lámina en el bloque de días; si no, a «Las que no caben». Lo dices en la PARADA final con la sesión.
> 3. CORRECCIÓN A TU RECOMENDACIÓN. `motor arnes --simular` sobre toda la construcción y sin ningún --diagnostico-* ES la corrida que cuenta por ADR-0070 §3 (punto 3, y su NOTA del 2026-11-22): no es diagnóstico. No la lances. La corrida con la spec 19.1.6 va como diagnóstico de cuenta diaria, que no cuenta, no toca la línea base vigente (anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt) y no lleva NOTA en ADR-0070. Además no se frena en julio desde el 10, que es donde se lee el pivote (ADR-0093 §6, su contingencia):
>    `uv run botsito motor arnes --simular --diagnostico-cuenta-diaria --salida docs/validation/anexos/PREPARACION-SESION-9/diaria.txt`
>    (el nombre final lo pone diagnostico.nombre_etiquetado; la carpeta ya existe). Una sola vez, en segundo plano, nunca a la par de un make check. Prohibido correr pivote_julio.py, techo_parejas.py o cualquier medida de R o de la meta sobre ella. Su línea de veredicto dirá «no» por ser diagnóstico: cópiala tal cual. Para el Marcador, en «Para la orden de cierre»: una fila con «— (solo diagnóstico)» en la corrida que cuenta, la diaria con sus dos cifras, «—» en Esperanza y en Operaciones de más.
> 4. Mirador: no se abre ningún fotograma. Se reutiliza lo ya abierto y lo medido que listas en 0.6.
> 5. La lista para clasificar, sin R, la hace esta rama sobre la corrida del punto 3: un guion nuevo en anexos/PREPARACION-SESION-9/ (para_clasificar_9.py) que no imprima R, PnL, lotes ni precios. Por fila: día, sesión, lado, instante, clase P de la diaria y, donde la haya, la regla que la decide según la bitácora de motor decisiones (data/preparacion-sesion-9/decisiones). Las filas que la cuenta por mes frena por RN-032 o RN-036 se marcan así. Al repo, solo la lista y su guion.
> 6. A-58 se cita por el fichero y el instante, con la frase que Aleks confirmó (ACTIVAR-RESPUESTAS-2026-12-02.md:304), sin evidencia nueva. Comprueba antes que [07:28]-[07:35] no cae en ningún tramo no citable ni en cuarentena; si cae, esa cita no va y lo dices.
> 7. La desviación 1 (la ruta literal en compuerta_9.py) es válida: es la salida aceptada en SELLO-RESPALDO-M1.md:385-386, declarada y sin esconder nada.
>
> CONTRATO, ampliado por el consultor para lo que sigue: añade a rutas_permitidas docs/sesion-9/, scripts/transcribir_sesion.py y tests/unit/test_transcribir_sesion.py; en rutas_protegidas cambia «scripts/» por «scripts/git-hooks/», «scripts/contrato_rama.py», «scripts/pico_memoria.py» y «scripts/ficheros_con_ocultos.py». Nada más cambia.
>
> FASES:
> F2 · La corrida del punto 3 y la lista del punto 5. Commit propio.
> F3 · docs/sesion-9/PREGUNTAS.md, en la forma de docs/sesion-7/PREGUNTAS-7B.md: un recuadro arriba («Se prepara; no se graba hasta R4.7»); «Qué se abrió (exposición)»; el bloque de días (Para Aleks: no va al PDF), con la regla de R4.6 (Aleks presente de principio a fin; las láminas desde su pantalla, nunca la carpeta ni el ZIP al trader; en orden, y el trader corrige cada una antes de ver la siguiente, recuadro de ADR-0093 §2); las tres técnicas con sus títulos «**S-n. …**», «Lo que nos has dicho» (solo citable, con su id o, en A-58, con el fichero y el instante), «Lo que todavía no sabemos», la pregunta cerrada con opciones y «otra, ¿cuál?», «Para precisar», «Para confirmar al final» y «Para Aleks» (de dónde sale, qué hace hoy el bot con fichero:línea, en qué valor cae cada opción, qué filas de la lista toca y, en S-1, la hipótesis del consultor: lo de antes de las 7 pudo ser para él una mecha y no una toma; la hipótesis va solo ahí, nunca en la pregunta); las preguntas sobre láminas del bloque («qué ves como zona de control» sobre 04-27 y, si sale, A-48); y «Las que no caben en las tres» (A-13, S-22, A-53, la reentrada con RN-019, B-10, B-15 y A-48 si no entra), con sus filas. Ninguna repregunta lo decidido (A-20, S-23 frente a A-46). Sin días ni fechas fuera de «Para Aleks».
> F4 · La hoja 09 en scripts/transcribir_sesion.py: ORDEN_SESION_09 = ("S-1", "S-2", "S-3"), su entrada en HOJAS y en lo que case los códigos con el texto, y SESION_EN_CURSO = "09"; test_la_sesion_en_curso_es_la_09 sustituye a propósito a test_la_sesion_en_curso_es_la_08; un test que rompe a propósito (un código de la hoja que no está en PREGUNTAS.md). Las hojas 07 y 08 no cambian. Commit propio, junto con F3 si quieres ahorrar un make check.
> F5 · Las láminas: `uv run botsito motor laminas --sesiones <las seis del bloque, en un orden barajado que eliges tú y no escribes en el repo> --salida C:\Users\USER\Desktop\laminas-sesion-9`, una sola llamada buena, sin ensayo (es el mismo comando que ya corrió en F1). En el informe, el comando con la lista sustituida por «<las sesiones de la 9, en el orden de clave.txt>»; los recuentos de láminas, solo por terminal. Si da LaminaError, PARADA sin otra llamada. Repite sobre esta corrida la medida de b1 y del LaminaError (deben dar 0).
> F6 · Informe al día, «Para la orden de cierre» con la fila del Marcador del punto 3, la Next Action F y R4.6 (la sesión 9 preparada, sin grabar hasta R4.7), cada propuesta simulada contra test_project_state y test_hoja_de_ruta sobre copias. Push como fix/preparacion-sesion-9 y CI de Linux con su run (solo el fallo aceptado; si se cancela instalando ffmpeg, gh run rerun). Revisor con estos alcances: (1) que la corrida sea la del punto 3, con --diagnostico-cuenta-diaria, y que nada mida R sobre ella; (2) la lista sin R; (3) las preguntas: tres técnicas, ninguna sugiere la respuesta ni repregunta lo decidido, ninguna lleva días, cada cita literal y citable; (4) la hoja 09 casada con PREGUNTAS.md; (5) HOLDOUT-EXPOSICIONES de cada día.
>
> PARADA FINAL (no detiene la entrega): dónde están las láminas, para que Aleks me las suba en un ZIP sin clave.txt; si A-48 encontró su lámina; lo que no te convenza. «Rama lista para revisión, NO cerrada.»
>
> PARADAS DURANTE LA NOCHE (solo estas): la CI del paso 0 con otro fallo; un LaminaError; una corrida cortada por memoria (no se relanza); una negativa de la guardia a algo legítimo (el comando exacto en el informe para que lo lance Aleks con «!»; no se reescribe para que no lo vea); que algo pida tocar una ruta fuera del contrato ampliado.

## Aplicación de la respuesta a la PARADA final

**Paso 0** (2026-12-03, 01:25): `git status --short` vacío; rama `trabajo/preparacion-sesion-9`, HEAD
555cc9cc; nada corriendo. La CI del run 47042970321 (`gh run view` suelto): `completed` /
`failure` con un solo test, `test_state_check_ok_on_real_repo` (1 failed, 3761 passed): el fallo
aceptado, no hay PARADA. La respuesta, copiada tal cual al final del encargo y arriba. El contrato,
ampliado como dice el consultor (tres rutas permitidas más; `scripts/` cambiado por las cuatro rutas
protegidas). Fila de HOLDOUT-EXPOSICIONES del 2026-12-03 de las 01:27, estadiada antes de la primera
corrida: lo que corrió el diagnóstico sin rama de la noche (00:35 a 01:23) y lo de abajo.

**Punto por punto:**
1. Salida (c): hecho en F3 (`docs/sesion-9/PREGUNTAS.md`), con la línea de «Para Aleks» del 07-13.
2. Las tres técnicas y el bloque de días: F3.
3. La corrida: hecha (F2, abajo), la del diagnóstico de cuenta diaria, una vez; no se lanzó la que
   cuenta. Nada de R ni de la meta sobre ella.
4. Mirador: no se abre ningún fotograma (ninguno abierto en la rama).
5. La lista: F2.
6. La cita de A-58: F3.
7. La desviación 1, válida: queda como está.

### F2 · La corrida del punto 3 y la lista del punto 5

**La corrida**, con la orden exacta del consultor, una vez, en segundo plano y sin ningún `make
check` a la par:
`uv run botsito motor arnes --simular --diagnostico-cuenta-diaria --salida docs/validation/anexos/PREPARACION-SESION-9/diaria.txt`
→ «OK: informe del arnes en docs\validation\anexos\PREPARACION-SESION-9\diaria.DIAGNOSTICO.cuenta=diaria.txt»
(el nombre lo puso `diagnostico.nombre_etiquetado`); «TIEMPO: 299.8 s; MEMORIA: pico del proceso de
643.9 MiB». Conjunto: construcción (2026-01, 2026-04, 2026-07, 2026-08), 76 días, 104 sesiones con
operaciones del trader, 198 operaciones del trader y 255 del bot puntuables.

Su línea de veredicto, tal cual (línea 16 de la salida):

> [DIAGNOSTICO-CUENTA-diaria] habilita medir el conjunto de medida (2026-05) (ADR-0070): no (opción fuera de la lista: --diagnostico-cuenta-diaria; cobertura 22.2 % por debajo de 70.0 %; precision 17.3 % por debajo de 60.0 %)

Las dos cifras: **cobertura 44/198 (22,2 %)** y **precisión 44/255 (17,3 %)** (líneas 13-14). No se
corrió `pivote_julio.py`, `techo_parejas.py` ni ninguna medida de R o de la meta sobre ella. No toca
la línea base vigente (`anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt`, intacta) ni lleva NOTA
en ADR-0070.

**La salida se commitea en el anexo**, como la del mismo diagnóstico de RECORRIDA-3
(`anexos/RECORRIDA-CONSTRUCCION-3/diaria.DIAGNOSTICO.cuenta=diaria.txt`, en git): la orden del
consultor la manda ahí. **Lleva, como aquella, las secciones que el arnés escribe siempre**: las
posiciones con su R, la curva de equity y la rentabilidad de ADR-0092 (diagnóstico). Choca con la
regla del encargo «en lo que se commitea, ningún resultado de operación (ni R, ni PnL)»: lo declaro
(desviación 6) y va a «Lo que necesito que decidas» de la PARADA final, por si la quieres fuera del
repo en el cierre. Sin fechas reservadas: solo los cuatro meses de construcción.

**La lista para clasificar, sin R**: `anexos/PREPARACION-SESION-9/para_clasificar_9.py` →
`lista-para-clasificar-9.txt` (435 filas, 104 sesiones con rn003). Clasifica la salida diaria con
`patrones.py` de `anexos/RECORRIDA-CONSTRUCCION-2/` (cargado por su ruta, sin copiarlo: las reglas
literales del consultor, T0 y P1 a P7, y la marca «posible M») y, por fila, da día, sesión, quién,
lado, instante UTC, la clase de la diaria (con su detalle solo si no lleva cifras), si toca una hora
perdida y, donde hay bitácora de `motor decisiones` (`data/preparacion-sesion-9/decisiones/`, la
cuenta por mes con la spec 19.1.6, de 0.2: 20 días), las reglas que prohíben abrir en ese instante y
las que bloquean la colocación en ese cierre; con RN-032 o RN-036 entre ellas, la fila lleva
«FRENADA POR LA CUENTA POR MES». No imprime precios, entradas, R, PnL, lotes ni resultados.

| mes | P1 | P2 | P3 | P4 | P5 | P6 | P7 | T0 | frenadas por la cuenta por mes (días con bitácora) |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | 9 | 17 | 20 | 1 | 62 | 15 | 1 | 6 | 1 |
| 2026-04 | 5 | 5 | 11 | 4 | 27 | 28 | 0 | 10 | 0 |
| 2026-07 | 1 | 18 | 26 | 1 | 38 | 2 | 4 | 17 | 55 |
| 2026-08 | 8 | 7 | 11 | 4 | 42 | 23 | 1 | 11 | 0 |
| total | 23 | 47 | 68 | 10 | 169 | 68 | 6 | 44 | 56 |

Las sesiones del bloque, en la lista: 2026-07-07 07-11, 6 filas (el trader, 3 P3 y 1 P2; el bot, 2
P5); 2026-07-13 07-11, 2 (1 P3 del trader y 1 P5 del bot), **las dos frenadas por RN-032 con la
cuenta por mes**; 2026-07-08 11-15, 1 (el P4 del trader, la compra del cierre de la espera);
2026-07-06 07-11, 7 (el trader, 1 T0, 2 P2 y 1 P3; el bot, 3 P5); 2026-04-27 11-15, 3 (1 P2 y 1 P3
del trader, 1 P5 del bot); 2026-01-22 11-15, 6 (2 P2 y 1 P3 del trader, 3 P5 del bot).

**La guardia negó la primera versión de `para_clasificar_9.py`**: recorría con `glob` una carpeta que
le llegaba por argumento («el codigo nombra la carpeta ., que contiene material protegido, y no se
puede decidir que abrira dentro»). Su mensaje pide rutas literales; la versión commiteada lleva
literales la salida, la carpeta y los 20 días con bitácora, que es la salida que el consultor dio
por válida para `compuerta_9.py` (punto 7). Desviación 7. **El comando exacto que negó** (con la
primera versión del guion, que leía la salida y la carpeta de `sys.argv` y recorría la carpeta con
`carpeta.glob("bitacora.DIAGNOSTICO.*.txt")`), para que Aleks lo lance con «!» si prefiere esa forma:
`uv run python docs/validation/anexos/PREPARACION-SESION-9/para_clasificar_9.py "docs/validation/anexos/PREPARACION-SESION-9/diaria.DIAGNOSTICO.cuenta=diaria.txt" data/preparacion-sesion-9/decisiones`
(revisor de 2026-12-03, a2).

F2, commit `b91d356a` (make check: 3859 passed, 6 xfailed, `SELLO` sobre `e71de96e…`).

### F3 · docs/sesion-9/PREGUNTAS.md

En la forma de `docs/sesion-7/PREGUNTAS-7B.md`: el recuadro de arriba («Se prepara; no se graba
hasta R4.7»); «Qué se abrió (exposición)»; el bloque de días (§1, Para Aleks: no va al PDF), con la
regla de R4.6 (Aleks presente de principio a fin; las láminas desde su pantalla, nunca la carpeta ni
el ZIP; en su orden, y el trader corrige cada una antes de ver la siguiente); las tres técnicas
(**S-1** A-35 con A-43, **S-2** A-59, **S-3** A-58) con sus títulos «**S-n. …**», «Lo que nos has
dicho», «Lo que todavía no sabemos», la pregunta cerrada con «otra, ¿cuál?», «Para precisar», «Para
confirmar al final» y «Para Aleks» (de dónde sale, qué hace hoy el bot con `fichero:línea`, en qué
valor cae cada opción, qué filas de la lista toca y, en S-1, la hipótesis del consultor, solo ahí);
las preguntas sobre láminas del bloque (§2b: «qué ves como zona de control» sobre el 2026-04-27 de 11
a 15, y A-48 según F5); y «Las que no caben en las tres» (§3: A-13, S-22, A-53, la reentrada con
RN-019, B-10, B-15 y A-48 si no entra), con sus filas.

Lo que hay que decir de cómo quedó:
- **Las técnicas van dentro del bloque, no antes** (recuadro de PREGUNTAS.md): son sobre láminas de
  días del bloque, y ADR-0093 §2 exige que el trader opere cada sesión ANTES de ver sus láminas. Cada
  una se hace justo después de la sesión que la lleva. Choca con «Primero el bloque técnico, en
  abstracto» y con los «esquemas inventados» de ADR-0093 §1-§2; va a la PARADA final.
- **«Lo que nos has dicho», solo citable**: ítems de evidencia (`ev-*`) y el registro de feedback de
  A-43 (`fb-2026-11-20-sesion-08-08c80619`), con su literal; y, por el fichero y el instante, sin
  evidencia nueva (punto 6), las frases que Aleks escuchó: en S-3, la de [07:28] del vídeo **en su
  versión, la de ACTIVAR-RESPUESTAS-2026-12-02.md:443, y no la de :304 que cita el punto 6** (es la del
  ASR, «Lo que dice la filtrada»: gana la medida; revisor b1), y la nota de las 7:16 del 2026-12-01,
  [01:09] (RESPUESTAS-TRADER-2026-12-01.md:506; su respuesta (a) a A-58); y en S-1, la nota de las 7:12,
  [01:36] (RESPUESTAS-TRADER-2026-12-01.md:501; su respuesta a A-35), por la misma vía, aunque el punto
  6 solo la nombraba para A-58 (desviación 8). **Comprobado (punto 6)**: el vídeo
  `video-whatsapp-2026-12-02-0833-respuestas.mp4` no tiene entrada vN ni ningún tramo en
  `knowledge/corpus/tramos_no_citables.yaml` (`grep -c whatsapp` da 0), y su transcripción se hizo «con
  la cuarentena de siempre, sin tramos» (`knowledge/corpus/fuentes.yaml:503-508`): la cita va. Las
  demás citas, contra los tramos no citables de v17 a v20: ninguna cae dentro (la más cercana,
  `ev-v18-002511-eec0acec`, 0:25:11-0:25:16, acaba antes del tramo de v18 que empieza a las 0:25:18).
- **Los nombres de fichero y los ids de las citas llevan fechas** (la del mensaje en los de las notas y
  el vídeo; la de la sesión 8 en el id `fb-`), en «Lo que nos has dicho», que va al PDF: no son días de
  mercado; lo pide el punto 6 («por el fichero y el instante») y la regla de citar con su id. Las demás
  fechas, solo en §0, §1, §2b y «Para Aleks» (revisor b4).
- **Ninguna repregunta lo decidido**: ni cuántas zonas de control (A-20) ni S-23 frente a A-46.
- **Las filas**, de la lista de F2 (`filas_tecnicas.py`, en la carpeta de trabajo de la sesión): S-1,
  las dos sesiones, 8; A-43 en toda la construcción (las 17 sesiones con toma previa), 8 en julio / 46
  en total; A-35 (P2 a P5 y T0), 100 / 338; S-2 (las 24 sesiones con espera en la diaria), 30 / 85;
  S-3 (P1), 1 / 23.

### F4 · La hoja 09

`scripts/transcribir_sesion.py`: `ORDEN_SESION_09 = ("S-1", "S-2", "S-3")`,
`CODIGOS_DE_SESION_TEXTO["09"]` con los títulos de PREGUNTAS.md, `HOJAS["09"]` y `SESION_EN_CURSO =
"09"`. Las hojas 07 y 08 no cambian. Tests (`tests/unit/test_transcribir_sesion.py`):
`test_la_sesion_en_curso_es_la_09` sustituye A PROPÓSITO a `test_la_sesion_en_curso_es_la_08`;
`test_la_hoja_09_es_la_de_preguntas_09`; `test_un_codigo_de_la_hoja_09_que_no_esta_en_preguntas_rompe`
(rompe a propósito: un S-4 de más, «S-4: no esta en PREGUNTAS.md»); y `test_la_07_y_la_08_no_cambian_con_la_09`.
El fichero entero, en verde; `ruff check` y `ruff format --check`, limpios. `Tests Currently Passing`,
2266.

### F5 · Las láminas

Una sola llamada, sin ensayo (el mismo comando de F1), con las seis sesiones del bloque en un orden
barajado que no se escribe en el repositorio:
`uv run botsito motor laminas --sesiones <las sesiones de la 9, en el orden de clave.txt> --salida C:\Users\USER\Desktop\laminas-sesion-9`
(log fuera del repo). Exit 0: «base con el recolector: (31, 157, 26, 928, 0, 0, 0)» y «base sin el
recolector: (31, 157, 26, 928, 0, 0, 0)», la comprobación interna pasa; 545,7 s; pico 639,7 MiB. Los
recuentos de láminas, solo por terminal.

**Dónde están**: `C:\Users\USER\Desktop\laminas-sesion-9`, una carpeta por sesión, cada una con su
`indice.html` y sus `lamina-NN.html`, y `clave.txt` en la raíz. **Para el ZIP que Aleks sube al
consultor: sin `clave.txt`.**

**b1 y el LaminaError sobre esta corrida** (como en F1 y en LAMINAS-7B F2.2): (a) `LaminaError` =
**0** (la llamada escribió); (b) b1, cortes con `detenido_por_tope` encendido = **0** (ninguna lámina
lleva la frase de RN-020 ni la de RN-029; búsqueda con conteo en los HTML).

**Lo que se comprobó en los HTML, por conteo y sin abrir nada más**:
- la espera de ADR-0097 (F1) se dibuja en la lámina del 2026-07-08 de 11 a 15 (la de S-2), con sus dos
  marcas «espera»;
- la del 2026-07-13 de 07 a 11 lleva la frase del freno de la cuenta («el riesgo de la operación no cabe
  antes del límite de la cuenta»), como dice la salida (c) del punto 1;
- en las del 2026-07-06 de 07 a 11, la vela de 4 horas que fija el sesgo cae dentro de la ventana en
  todas (lo dice la clave): S-3 se puede hacer sobre cualquiera.

**A-48** (punto 2 de la respuesta): dos láminas del 2026-07-06 de 07 a 11, las de corte en el cierre
de las 07:10 y de las 08:04, dibujan **una** zona de control (dos marcas `zona-control`, una por panel
de M1) que el bot cuenta y admite: coloca la orden, y ninguna dice que el esquema tenga más zonas de
las que admite. Son las candidatas. **Que esa zona esté «completamente validada»**, como la pide el
trader (RESPUESTAS-TRADER-2026-12-01.md:343), **no lo dice ninguna medida del bot**: lo ve Aleks
mirándolas antes de la sesión. En PREGUNTAS.md, A-48 queda condicionada a eso: pregunta sobre esa
lámina en el bloque (§2b) si Aleks la ve validada, o B-7 de §3 si no. Va a la PARADA final.

### F6 · El informe, el cierre preparado, la CI y el revisor

«Para la orden de cierre», con su recuadro del 2026-12-03 (arriba, antes de «CI de Linux»): la fila
del Marcador del punto 3, la F de la Next Action y el Estado de R4.6, simulados sobre copias contra
`test_project_state` y `test_hoja_de_ruta` (todo en 0). La CI y el revisor, abajo.

## La respuesta a la PARADA final, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 0 | Paso 0: git limpio, HEAD 555cc9cc, nada corriendo; CI 47042970321 solo con el fallo aceptado | Hecho | §Aplicación, paso 0 |
| 0b | Fila de HOLDOUT del 2026-12-03, estadiada antes de correr, que nombre todo | Hecho | fila de las 01:27 |
| 1 | Salida (c), con la línea del 07-13 en «Para Aleks» | Hecho | PREGUNTAS.md §1 |
| 2 | Tres técnicas y el bloque de seis; B-15 fuera; A-48 según su lámina | Hecho; A-48, condicionada (declarado) | PREGUNTAS.md §1-§3; F5; PARADA, punto 1 |
| 3 | La corrida diaria exacta, una vez, sin la que cuenta, sin NOTA, sin medir R; veredicto tal cual; fila del Marcador | Hecho | F2; «Para la orden de cierre» |
| 4 | Ningún fotograma | Hecho | ninguno abierto en la rama |
| 5 | La lista sin R, con su guion; «al repo, solo la lista y su guion» | Hecho; la diaria también va al repo (declarado) | F2; desviación 6; PARADA, punto 3 |
| 6 | A-58 por fichero e instante, con la frase de Aleks; tramos y cuarentena | Hecho, con la frase de :443 y no la de :304 (revisor b1) | F3; PARADA, punto 7 |
| 7 | Desviación 1, válida | Hecho | sin cambios |
| C | Contrato ampliado | Hecho | `contrato.yaml` |
| F2 | La corrida y la lista, commit propio | Hecho | `b91d356a` |
| F3 | PREGUNTAS.md con todas sus partes; ninguna repregunta lo decidido; sin días fuera de «Para Aleks» | Hecho (tras el revisor: b1, b2, b3, b6, b7, b8, b9) | `docs/sesion-9/PREGUNTAS.md` |
| F4 | La hoja 09, con el test que sustituye al de la 08 y uno que rompe a propósito | Hecho | F4; `311138be` |
| F5 | Una llamada de `motor laminas`, recuentos solo por terminal, b1 y LaminaError en 0 | Hecho | F5 |
| F6 | «Para la orden de cierre» simulado; push y CI; revisor | Hecho | «Para la orden de cierre»; §CI; revisor, abajo |
| P | PARADA final: dónde están las láminas, A-48, lo que no convence; «Rama lista para revisión, NO cerrada.» | Hecho | abajo |

## Lo que necesito que decidas (PARADA final, tras tu respuesta)

0. **Las láminas**: en `C:\Users\USER\Desktop\laminas-sesion-9` (una carpeta por sesión y `clave.txt`
   en la raíz). Para el ZIP que te sube Aleks: **sin `clave.txt`**. No hay nada que decidir; es
   dónde están.
1. **A-48** (punto 2): encontró dos láminas candidatas, las del 2026-07-06 de 07 a 11 con corte en el
   cierre de las 07:10 y de las 08:04, que dibujan una zona de control que el bot cuenta y admite;
   «completamente validada» no lo mide el bot. Opciones: (a) Aleks las mira antes de la sesión y, si la
   ve validada, A-48 se pregunta sobre esa lámina en el bloque (§2b de PREGUNTAS.md); si no, B-7; (b)
   A-48 va a «Las que no caben» desde ya. Recomiendo (a): es tu regla del punto 2, y la decisión que
   falta es visual. Coste de (b): A-48 se queda otra sesión sin pregunta.
2. **Las técnicas, dentro del bloque y no antes** (lo que no me convence del todo): son sobre láminas
   de días del bloque, y ADR-0093 §2 exige que el trader opere cada sesión antes de ver sus láminas; por
   eso cada una va tras su sesión, y no «primero el bloque técnico, en abstracto», ni con «esquemas
   inventados» (§1). Opciones: (a) como está, con el recuadro de PREGUNTAS.md; (b) las técnicas antes
   del bloque sobre esquemas, como en la 7b, y las láminas solo para las correcciones. Recomiendo (a):
   es lo que pediste, y cumple lo que protege §2 (que la lámina no influya en cómo opera). Coste de
   (b): S-1 y S-2 pierden el día real, que era su razón.
3. **La salida de la corrida diaria se commitea con sus secciones de R y rentabilidad** (desviación
   6), como la de RECORRIDA-3, porque tu orden la manda al anexo; choca con la regla del encargo de no
   commitear resultados de operación. Opciones: (a) se queda; (b) sale del repo en el cierre y queda
   solo la lista (que entonces no se puede reproducir desde el repo). Recomiendo (a): es el precedente
   de RECORRIDA-3, y `para_clasificar_9.py` la necesita para reproducirse. Coste de (a): un fichero de
   726 KB con R de diagnóstico en git.
4. **La lista mezcla dos corridas, como pide el punto 5**: la clase P sale de la diaria y «la regla que
   la decide», de las bitácoras de la cuenta por mes (solo 20 días). En las sesiones que la cuenta por
   mes frena (55 filas de julio), la regla que sale es el freno, no lo que decidió la diaria. Opciones:
   (a) se queda, con la marca; (b) bitácoras de la diaria, que pide la cuenta diaria en `motor
   decisiones` (G.2). Recomiendo (a) para la sesión 9; (b) en su rama de G.2.
5. **Las fechas de los ids y de los nombres de fichero en «Lo que nos has dicho»** (revisor b4): van
   al PDF la del id `fb-2026-11-20-sesion-08-…` en S-1 y las de los nombres de las notas y del vídeo
   (2026-12-01 y 2026-12-02) en S-1 y S-3. Ninguna es un día de mercado: son la de la sesión 8 y las de
   los mensajes. Opciones: (a) se quedan, porque tu regla es citar con su id y, sin id, por fichero e
   instante (punto 6); (b) en el PDF, «tu nota de voz» o «tu vídeo de respuestas» con su instante, y los
   ids y nombres solo en «Para Aleks». Recomiendo (a): (b) quitaría los ids, que es lo que hace citable
   la frase; y lo que protege «sin fechas» (no nombrar días de mercado ni reservados) se cumple. Coste de
   (b): una hoja sin la fuente de cada frase a la vista. (Lo que decía aquí antes, que con (b) ninguna
   pregunta llevaría fecha, no era cierto: quedaba el id de S-1.)
7. **La frase de 07:28 en tu punto 6** (revisor b1, bloquea, arreglado): citabas
   ACTIVAR-RESPUESTAS-2026-12-02.md:304, que es la versión del ASR («Lo que dice la filtrada»); la que
   confirmó Aleks es la de :443, y es la que va en S-3, con la nota de las 7:16 en la que eligió la (a).
   El error nacía en mi 0.4 (corregido con su marca). Opciones: (a) la de :443, como está; (b) otra.
   Recomiendo (a): es la regla de `fuentes.yaml:505-506` («solo entran como literales las frases que
   Aleks confirmo escuchandolas»).
6. **`para_clasificar_9.py` con rutas literales** (desviación 7), por una negativa de la guardia: la
   misma salida que diste por válida en el punto 7. Opciones: (a) válida; (b) que Aleks lance con «!»
   la versión con argumentos. Recomiendo (a).

## Lo que se hizo con los hallazgos del revisor (2026-12-03)

| # | Gravedad | Qué se hizo |
|---|---|---|
| b1 | bloquea | Arreglado: S-3 cita la frase de 07:28 en la versión de Aleks (ACTIVAR-RESPUESTAS-2026-12-02.md:443, la de `ambiguedades.yaml:2061`), no la del ASR (:304); el 0.4 del informe, corregido con su marca; F3 y §0 de PREGUNTAS.md, al día; va a la PARADA (punto 7), porque el punto 6 de la respuesta citaba :304 |
| b2 | bloquea | Arreglado: en S-1 las dos citas de v18 van rotuladas «del alto que forma la vela roja con su mecha» (como en PREGUNTAS-7B); entra su respuesta del 2026-12-01 (nota de las 7:12, [01:36], la versión de Aleks); la pregunta 2 ya no pregunta dónde queda el alto, sino si es siempre así, también con varias velas (lo que dejó abierto el consultor, ACTIVAR-RESPUESTAS:456) |
| b3 | importa | Arreglado: S-3 cita su respuesta (a) del 2026-12-01 (nota de las 7:16, [01:09]) junto a la de 07:28, con «Lo que todavía no sabemos» sobre las dos lecturas; «Para Aleks» de S-1 y S-3 dice qué contestó y por qué siguen abiertas. Las notas, por fichero e instante (desviación 8) |
| b4 | importa | Arreglado: el punto 5 de la PARADA dice ahora qué fechas van al PDF (las de los ids y los nombres de fichero) y que la afirmación anterior no era cierta; PREGUNTAS.md lo explica junto a «qué va al PDF» |
| b5 | importa | Arreglado: «La respuesta a la PARADA final, punto por punto» |
| b6 | menor | Arreglado: «Lo que todavía no sabemos» de S-2, neutral («qué haces con la orden … y si lo haces siempre así») |
| b7 | menor | Arreglado: la pregunta 1 de S-1 dice «con nuestras velas, el precio ya había pasado el nivel de 15 minutos» |
| b8 | menor | Arreglado: A-48 en §2b con las opciones de la 7b (A, el último pivote de M1; B, el de la vela de la toma; otro sitio), rotuladas por Aleks en la lámina |
| b9 | menor | Arreglado: §2b, en la lista de lo que no va al PDF, y su título sin «como técnicas» |
| a1 | importa | Arreglado: la frase del principio del informe dice la excepción de la salida diaria |
| a2 | menor | Arreglado: el comando exacto que negó la guardia, en F2 |

Tras los arreglos: `uv run pytest tests/unit/test_transcribir_sesion.py` (los títulos de S-1 a S-3 no
cambiaron), el `make check` del commit final y su CI.

## Informe del revisor (subagente `revisor`, 2026-12-03), tal cual

> ## Informe del revisor · trabajo/preparacion-sesion-9 · 2026-12-03
>
> Rama revisada en su HEAD 311138be (merge-base e8d22ea0). Hoy entran dos commits sobre 555cc9cc: b91d356a (F2) y 311138be (F3 a F5). El árbol está limpio y `fix/preparacion-sesion-9` está en 311138be.
>
> **Lo más urgente** (los dos bloquea del eje (b), ambos en partes de PREGUNTAS.md que van al PDF del trader):
> - La cita de A-58 en S-3 es la versión del ASR, no la frase que confirmó Aleks.
> - S-1 presenta dos citas de la 7a como si respondieran a «la mecha que pasa tu nivel», y no responden a eso.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 1 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | **El informe sigue diciendo que ningún anexo trae R ni PnL, y ahora uno sí los trae.** La salida diaria commiteada lleva posiciones con R, curva de equity, esperanza en R y rentabilidad. La desviación 6 lo declara, pero la frase general no se ha corregido. | `PREPARACION-SESION-9.md:12`: «Sin R, sin PnL y sin ninguna fecha reservada en este informe ni en sus anexos». Frente a `anexos/PREPARACION-SESION-9/diaria.DIAGNOSTICO.cuenta=diaria.txt:1390` («### Curva de equity»), `:3398` («### Posiciones»), `:3698` y `:3703` («esperanza … (media del R neto)»). El README del anexo sí lo dice («R y rentabilidad incluidos») |
> | a2 | menor | **Falta en el informe el comando exacto que negó la guardia con la primera versión de `para_clasificar_9.py`.** Con la desviación 1 sí se dio, y la respuesta pide «el comando exacto en el informe» para cualquier negativa. La salida con rutas literales es la misma que el punto 7 dio por válida, y está declarada (desviación 7 y punto 6 de la nueva PARADA), así que no la cuento como rodear la guardia. | `PREPARACION-SESION-9.md:859-863` da solo el mensaje de la guardia. En cambio `:367-369` (desviación 1) trae el comando. Encargo:131 |
>
> Comprobado sin hallazgos:
> - **El contrato.** `uv run python scripts/contrato_rama.py` → «CONTRATO: 25 ficheros dentro del contrato de trabajo/preparacion-sesion-9 (riesgo alto, artefacto docs/validation/PREPARACION-SESION-9.md, tramo 'R4', 1 comprobaciones para el revisor)» / «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-03 para trabajo/preparacion-sesion-9, estadiada», exit 0. La ampliación es exactamente la que dio el consultor (`contrato.yaml:19-34`).
> - **`make check`.** No lo lancé porque escribe. En `make-check.log` (02:35): «3862 passed, 6 xfailed in 1244.52s», «SELLO: make check en verde sobre el arbol 05d0fecf…», que es igual a `HEAD^{tree}`, y «PICO DE MEMORIA … 580 MiB». El árbol de b91d356a (e71de96e…) coincide con el sello que cita el informe.
> - **Trailers `Fuente:`, ambigüedades, tres guardias de `cita`, evidencia nueva.** Ningún commit toca `knowledge/`, `docs/plan/`, `docs/spec/`, `.claude/`, las cuatro rutas de `scripts/` protegidas ni los anexos cerrados: `git diff --name-status main...HEAD -- <rutas protegidas>` sale vacío.
> - **Holdout y fechas.** Nada en `knowledge/cases/holdout/`. Las fechas de mercado que entran hoy (en la lista, la diaria, PREGUNTAS y el informe) son solo de enero, abril, julio del 1 al 17 y agosto. La única mención de 2025-06…11 está en `diaria…txt:3700`: es el texto fijo de ADR-0092 §6, sin cifras. Ningún fotograma.
> - **HOLDOUT-EXPOSICIONES.** Solo añade filas: 4 añadidas y 0 quitadas.
> - **Informes cerrados.** Ninguno tocado.
> - **PROJECT_STATE.** 24.712 bytes. «Tests Currently Passing», 2266: 2263 + 3 nuevos, con uno sustituido.
> - **CI.** Run 47059296751 sobre 311138be: «1 failed, 3764 passed, 103 skipped», y el único fallo es `test_state_check_ok_on_real_repo`, el aceptado. El run 47042970321 del paso 0 da lo mismo.
> - **Citas contra su fuente, todas casan** salvo la de A-58, que va en (b):
>   - `parametros.yaml:475`, `:597`, `:813` y `:912`, con sus opciones y estados;
>   - `primitivas.py:317-347` (`:338-341`, `:344-346`) y `primitivas_broker.py:665-682`;
>   - `ACTIVAR-RESPUESTAS-2026-12-02.md:687-690`, `HOJA-DE-RUTA.md:436` y `:440`, ADR-0093:59-64, `SESION-08-EXTRACCION.md:931`;
>   - los nueve ítems `ev-` y el `fb-` de PREGUNTAS: literales exactos o subcadenas exactas de su `cita_literal` o `respuesta_literal`, ninguno superado por otro, y ninguno dentro de un tramo no citable de v17 a v20 (el más justo, `ev-v18-002511`, acaba a las 0:25:16 y el tramo empieza a las 0:25:18).
>
> ### Eje (b) · Encargo (la respuesta del consultor a la PARADA final)
> Resumen: 2 bloquea, 3 importa, 4 menor. Requisitos: 24 hechos (y 2 hechos de otra forma, declarados), 5 parciales, 0 no hechos.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Paso 0: git limpio, HEAD 555cc9cc, CI 47042970321 | Hecho | informe:790-793; `gh run view 47042970321 --log-failed`: solo el fallo aceptado |
> | 2 | Fila de HOLDOUT del 2026-12-03 antes de correr, que nombre todo | Hecho | La fila de las 01:27 nombra la diaria, `patrones.py`, `para_clasificar_9.py`, `motor laminas` y los `make check`. El orden temporal no lo puedo comprobar |
> | 3 | Respuesta copiada tal cual en el informe y al final del encargo | Hecho | `diff` de encargo:103-131 contra informe:758-786 → IGUALES |
> | 4 | D1: salida (c) y la línea del 07-13 en «Para Aleks» | Hecho | PREGUNTAS:95-97 (en §1, que es «Para Aleks») |
> | 5 | D2: tres técnicas S-1/S-2/S-3 y el bloque de seis | Hecho | PREGUNTAS:60-80, :104, :160, :196. Las seis pasan la compuerta (`compuerta-9.txt`) |
> | 6 | D2: B-15 a «Las que no caben»; A-48 según su lámina | Hecho de otra forma, declarado | B-6 en :265. A-48 queda condicionada a que Aleks la mire (§2b y B-7), con la razón en el punto 1 de la nueva PARADA (informe:959-964) |
> | 7 | D3: la corrida exacta, una vez, sin NOTA y sin tocar la línea base | Hecho | informe:812-813. El fichero se llama `diaria.DIAGNOSTICO.cuenta=diaria.txt`. No cambian RECORRIDA-3 ni ADR-0070 |
> | 8 | D3: nada de R ni de la meta sobre ella | Hecho, según la evidencia que hay | En el anexo no hay ninguna salida de `pivote_julio`/`techo_parejas`. La fila de HOLDOUT solo nombra `patrones.py` y `para_clasificar_9.py`. El texto añadido hoy no lleva cifras de R |
> | 9 | D3: veredicto tal cual y fila del Marcador | Hecho | informe:820 igual a `diaria…txt:16`. Fila del Marcador en informe:589, con las columnas de `HOJA-DE-RUTA.md:950` |
> | 10 | D4: ningún fotograma | Hecho, según el informe | informe:803 |
> | 11 | D5: lista sin R/PnL/lotes/precios, columnas pedidas, marca RN-032/RN-036 | Hecho | `para_clasificar_9.py:127-143` descarta entrada y resultado, y el detalle con cifras. En `lista-para-clasificar-9.txt`: 0 decimales fuera de la cabecera, 0 precios, 56 «FRENADA POR LA CUENTA POR MES». El recuento por mes es igual a informe:845-851 |
> | 12 | D5: «Al repo, solo la lista y su guion» | Hecho de otra forma, declarado | La diaria con R también se commitea. La desviación 6 y el punto 3 de la nueva PARADA lo declaran. Es el `--salida` que dio el propio consultor, y hay precedente en RECORRIDA-3 |
> | 13 | D6: A-58 por fichero e instante, «con la frase que Aleks confirmó»; tramos y cuarentena | Parcial | La comprobación de tramos está hecha. La frase no es la de Aleks (b1) |
> | 14 | D7 | Hecho | — |
> | 15 | Contrato ampliado | Hecho | `contrato.yaml:19-34` |
> | 16 | F2, commit propio | Hecho | b91d356a |
> | 17 | F3: recuadro, «Qué se abrió», bloque de días con la regla de R4.6 | Hecho | PREGUNTAS:8-10, :35-45, :47-97 |
> | 18 | F3: tres técnicas con todas sus partes | Hecho | PREGUNTAS:104-234 |
> | 19 | F3: «Lo que nos has dicho», solo citable | Parcial | b1, b2 |
> | 20 | F3: «Para Aleks» completo; la hipótesis de S-1 solo ahí | Hecho, con la omisión de b3 | PREGUNTAS:149-151 |
> | 21 | F3: §2b y «Las que no caben», con sus filas | Hecho | :236-266. Reproduje las filas: A-43 da 8/46, S-2 da 30/85, A-35 da 100/338, P1 da 1/23, y las seis sesiones de §1 |
> | 22 | F3: ninguna repregunta lo decidido | Hecho | Zonas: solo «qué ves» (:238-240). B-5 coincide con A-46 (`ambiguedades.yaml:1551-1552`, «la sesion 7 pregunta por la toma») y con PREGUNTAS-7B:366 |
> | 23 | F3: sin días ni fechas fuera de «Para Aleks» | Parcial | b4 |
> | 24 | F4: `ORDEN_SESION_09`, `CODIGOS_DE_SESION_TEXTO["09"]`, `HOJAS["09"]`, `SESION_EN_CURSO = "09"` | Hecho | diff de `scripts/transcribir_sesion.py`. `codigos_validos` lee `CODIGOS_DE_SESION_TEXTO[sesion]` (:789-799) |
> | 25 | F4: el test que sustituye al de la 08, uno que rompe a propósito, 07/08 intactas, commit | Hecho | `pytest … -k "09 or la_07_y_la_08 or en_curso" -v` → «5 passed». El fichero entero, en verde. 311138be |
> | 26 | F5: una llamada, comando saneado, recuentos solo por terminal, b1 y LaminaError en 0 | Hecho, según el informe | informe:919-930 |
> | 27 | F6: «Para la orden de cierre», simulado | Hecho | informe:580-610 (el guion está fuera del repo) |
> | 28 | F6: push a `fix/` y CI | Hecho en el remoto, falta en el informe | `git ls-remote`: `311138be… refs/heads/fix/preparacion-sesion-9`. Run 47059296751: solo el fallo aceptado |
> | 29 | F6: informe al día | Parcial | Sigue «EN CURSO» (informe:994-995), y b5 |
> | 30 | PARADA final (dónde están las láminas, A-48, lo que no convence, línea final) | Parcial | Las secciones están (informe:954-990). Falta «Rama lista para revisión, NO cerrada.» |
> | 31 | Rutas protegidas y lo que no cambia | Hecho | diff de las rutas protegidas vacío |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | bloquea | **La cita de A-58 en S-3 es la del ASR, no la que confirmó Aleks.** PREGUNTAS dice dos veces que es «tal como la confirmó Aleks (…:304)». Pero :304 es la columna «Lo que dice la filtrada». La versión de Aleks es otra y es la que lleva `ambiguedades.yaml`. El error nace en el 0.4 del propio informe (:210, «de los que Aleks confirmó … :304, :337») y el punto 6 del consultor lo repitió. CLAUDE.md manda medir la afirmación y, si la medida la contradice, ganar la medida y decirlo. | PREGUNTAS:205-207: «El rango de aquí se podría pasar aquí, ¿vale? Porque esto sería como una… esta parte de este impulso. Pero no ha roto por debajo». En ACTIVAR-RESPUESTAS-2026-12-02.md, :299 es la cabecera «Lo que dice la filtrada», y Aleks dice en :443: «el rango de aquí se podría pasar aquí, porque esa zona es como un impulso que no ha roto por debajo para seguir buscando operaciones alcistas». Lo mismo en `ambiguedades.yaml:2061-2063` («version de Aleks») y en ACTIVAR-RESPUESTAS:1463. `fuentes.yaml:505-506`: «solo entran como literales las frases que Aleks confirmo escuchandolas». Lo afirman PREGUNTAS:39-40, :223-224 e informe:887-889 |
> | b2 | bloquea | **S-1 presenta dos citas de la 7a como respuesta a «la mecha que pasa tu nivel», y no lo son.** Las citas dicen dónde está el alto (la punta de la mecha de la propia roja), no qué pasa cuando una vela posterior pasa el nivel con la mecha. PREGUNTAS-7B las rotulaba bien. Así, la hoja le dice al trader que ya contestó «la punta de la mecha» a la pregunta 2, junto a la opción (b) «pasa a la punta de esa mecha». Pero su respuesta del 2026-12-01 a esta misma pregunta fue la contraria. Falla el alcance (3), «ninguna sugiere la respuesta», en A-35, que bloquea. | PREGUNTAS:114-116, «de la mecha que pasa tu nivel: «La respuesta es la punta de la mecha.»». `ev-v18-002511-eec0acec`, afirmación: «el alto de M15 es la punta de la mecha de la roja». `parametros.yaml` (descripción de `liquidez_m15_mecha_que_vuelve`): «¿tu alto es la punta de la mecha de la roja o el alto de las verdes?». PREGUNTAS-7B:123: «del alto que forma la vela roja con su mecha». RESPUESTAS-TRADER-2026-12-01.md:501, 7:12, 01:36 [corrige Aleks]: «no se actualizaría el alto, todavía seguiría quedando en el alto A marcado…» |
> | b3 | importa | **S-3 (y S-1 en «Para Aleks») no dicen lo que el trader contestó el 2026-12-01.** Para A-58, con un literal que corrigió Aleks, eligió la (a). S-3 no lo cita en «Lo que nos has dicho», aunque podría ir por fichero e instante, la misma vía que 07:28. Ni S-1 ni S-3 lo cuentan en «Para Aleks», ni dicen por qué siguen abiertas. Lo que queda en el PDF son citas que no dicen alto y bajo, más la del «impulso». El informe no lo declara. | RESPUESTAS-TRADER-2026-12-01.md:506, 7:16, 01:09: «va de esa misma vela verde, se traza el punto alto y el punto bajo» [corrige Aleks]; :344, «Elige la (a)». ACTIVAR-RESPUESTAS:302, :388-393 (proponía un CONFIRM con ese literal) y :458 (el consultor lo dejó abierto por 07:28). `ev-v18-000822-57145b90`, afirmación: «no dice que el rango nuevo sean el alto y el bajo de esa vela» |
> | b4 | importa | **Hay dos fechas en partes que van al PDF, y el punto 5 de la nueva PARADA dice algo que no es cierto.** La del nombre del vídeo en S-3 está declarada. La del id `fb-2026-11-20-…` en S-1 no. Según la PARADA, la opción (b) haría que «ninguna pregunta del PDF lleva una fecha», pero el id de S-1 seguiría llevándola. Y si (b) no cuesta nada y cumple «sin fechas», según el propio informe, la razón para dejar el nombre del fichero es débil. | PREGUNTAS:109 (`fb-2026-11-20-sesion-08-08c80619`) y :207 (`video-whatsapp-2026-12-02-0833-respuestas.mp4`), las dos en «Lo que nos has dicho». PREGUNTAS:20-23 (qué va al PDF). Informe:983-987: «así ninguna pregunta del PDF lleva una fecha. Coste de (b): ninguno» |
> | b5 | importa | **«El encargo, punto por punto» no cubre la respuesta.** La tabla se queda en las 22 filas del encargo del 2026-12-02. F2 a F6 y las decisiones 1-7 solo aparecen en prosa. | informe:547-576, frente a :788-952 |
> | b6 | menor | **S-2 da por supuesto que espera.** «Lo que todavía no sabemos» va al PDF, deja fuera la (a), la (c) y la (d) de su propia pregunta y parte de «espera», que es la (b) y lo que hace hoy el bot. | PREGUNTAS:169-170: «si … esperas siempre a que vuelva, o depende de algo». Frente a :174-178 |
> | b7 | menor | **La premisa de la pregunta 1 de S-1 llama «tu nivel» al nivel del bot**, que se dibuja con velas Dukascopy. El propio repo dice que con las velas del trader (Oanda) puede no estar cruzado. | PREGUNTAS:121-122 frente a :148-149 y ACTIVAR-RESPUESTAS:693-695: «con las suyas (Oanda) puede no estarlo» |
> | b8 | menor | **Las opciones de A-48 en §2b se solapan, y la (a) nombra la respuesta del bot.** | PREGUNTAS:248-250: (a) «donde lo pone el bot», (b) «en otro sitio: ¿dónde?», (c) «otra, ¿cuál?» |
> | b9 | menor | **La lista de lo que no va al PDF no nombra §2b**, que lleva días de mercado. Su título dice «no van al PDF como técnicas», que es ambiguo. | PREGUNTAS:22-23 frente a :236 y :239-243 |
>
> ### Lo que no pude comprobar
> - **Las láminas** (`C:\Users\USER\Desktop\laminas-sesion-9`): no las abrí ni abrí `clave.txt`, por tu instrucción.
>   - Que exista la lámina de las 07:02 del 07-07 en la que se apoya S-1. `elegir` no limita las láminas b (`laminas.py:1417-1420`), así que debería salir, pero no lo he visto.
>   - Que la tabla de §1 de PREGUNTAS no coincida con el orden barajado de las carpetas.
> - **Que la diaria corriera una sola vez, en segundo plano y sin ningún `make check` a la par, y que no se lanzara `pivote_julio.py` ni `techo_parejas.py`.** Solo tengo el informe, la fila de HOLDOUT y que en el anexo no hay esas salidas.
> - **Si F5 coincidió con un `make check`.** b91d356a es de las 01:59:25. El `make check` de HEAD duró 1244,5 s y terminó a las 02:35, así que empezó hacia las 02:14. F5 tardó 545,7 s según el informe. Las horas son justas, pero no prueban nada.
> - **Que la fila de las 01:27 se estadiara antes de la corrida.** G2 solo la mira al lanzar `make check`.
> - **`simular_cierre_9.py` y `filas_tecnicas.py`**, que están fuera del repo. Las filas de PREGUNTAS sí las reproduje sobre la lista. La simulación de PROJECT_STATE y de la hoja de ruta, no.
> - **`make check`**: escribe; me fío de `make-check.log`. Tampoco vi la transcripción del vídeo de WhatsApp, que está fuera del repo; para b1 me basta lo que hay en el repo.
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git rev-parse HEAD && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git status --short`; `git diff --stat main...HEAD`
> 2. Read: el encargo, `contrato.yaml` y el informe (cuatro tramos)
> 3. `uv run python scripts/contrato_rama.py`
> 4. `git diff --stat 555cc9cc HEAD && git diff --name-status main...HEAD`
> 5. `ls -la make-check.log`, `grep` de SELLO/PICO/passed/failed, `git rev-parse HEAD^{tree}`, `git log -1`
> 6. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD -- <rutas protegidas>`; `git log --format='--- %h%n%B' 555cc9cc..HEAD`
> 7. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md`
> 8. La diaria: Read de :1-40 y :3682-3709; `grep` de fechas por mes, de días de julio y de cabeceras; `git ls-files` de RECORRIDA-3 con `grep diaria`; `wc -c`
> 9. Read de `para_clasificar_9.py`; `grep` y Read de `RECORRIDA-CONSTRUCCION-2/patrones.py:60-179`
> 10. La lista: Read de :1-30; `grep` de precios, R/PnL/lote, decimales y meses; `tail`; `grep -c FRENADA`; `grep` de las seis sesiones
> 11. Read de `docs/sesion-9/PREGUNTAS.md`
> 12. Un bucle `for` sobre los ids (negado por la guardia); Glob de la evidencia; Read de los nueve `ev-` y del `fb-`; Grep y Read de SESION-08-EXTRACCION.md:501-525
> 13. Grep y Read de ACTIVAR-RESPUESTAS-2026-12-02.md (:290-344, :440-447, :950-965, :1458-1467, «07:28», «7:12|7:16») y de su encargo:207
> 14. Grep de `tramos_no_citables.yaml` (v17-v20 y whatsapp); Read de `fuentes.yaml:486-511`; Grep y Read de `ambiguedades.yaml` (A-46, A-58 en :2056-2067, «7:12»)
> 15. Read de ACTIVAR-SESION-08.md:686-751 y de PREGUNTAS-7B.md (:55-66, :121-156, :355-379); Grep de PREGUNTAS-7B (CORRECT, PDF, secciones)
> 16. Grep y Read de `knowledge/feedback/README.md`; Grep de `docs/runbooks`
> 17. `sed`/`awk` de `parametros.yaml`; `sed` de `primitivas.py:315-348` y de `primitivas_broker.py:660-690`
> 18. `git diff main...HEAD -- scripts/transcribir_sesion.py tests/unit/test_transcribir_sesion.py`; `grep` de los helpers del test
> 19. `uv run pytest tests/unit/test_transcribir_sesion.py -q -p no:cacheprovider`; `uv run pytest tests/unit/test_transcribir_sesion.py -p no:cacheprovider -k "09 or la_07_y_la_08 or en_curso" -v` → 5 passed
> 20. `git diff 555cc9cc HEAD -- PROJECT_STATE.md …/README.md contrato.yaml`; `wc -c PROJECT_STATE.md`; `sed -n '10,17p' PROJECT_STATE.md`
> 21. `diff <(sed -n '103,131p' encargo) <(sed -n '758,786p' informe)` → IGUALES
> 22. `grep -c`/`grep -E` de las filas de A-43 y S-2 sobre la lista; una forma con `<(...)` negada por la guardia, rehecha con los patrones escritos a mano
> 23. `sed` del Marcador y de R4.6 en HOJA-DE-RUTA.md; Grep de ADR-0093, SESION-08-EXTRACCION.md, SESION-DE-PREGUNTAS.md y «principio a fin»
> 24. `git ls-remote --heads origin`; `gh run list --branch fix/preparacion-sesion-9 --limit 3 --json …`; `gh run view 47059296751 --log-failed`; `gh run view 47042970321 --log-failed`
> 25. Grep de `supersede:` de los ids citados (en evidencia y feedback)
> 26. `grep` de fechas en PREGUNTAS.md y en el diff de hoy; `grep` de R/PnL en el diff de hoy
> 27. `grep` de `def elegir` en `laminas.py`; `head` y `grep` de `compuerta-9.txt`
> 28. Grep y `sed` de RESPUESTAS-TRADER-2026-12-01.md (:318-324, :341-345, :500-508)
> 29. `git rev-parse b91d356a^{tree} 555cc9cc^{tree}`; `git log -3 --date=iso`

**Sobre lo que el revisor no pudo comprobar**: las láminas en que se apoyan S-1 y S-2 existen: la clave
tiene una línea con «2026-07-07, sesion 07-11, corte en el cierre de M1 de las 07:02», otra con
«2026-07-13, sesion 07-11, … de las 07:17» y otra con «2026-07-08, sesion 11-15, … de las 13:43»
(`grep -c` sobre `clave.txt`, 1 cada una; sin escribir su carpeta); el orden de §1 de PREGUNTAS no
es el de las carpetas (el barajado se eligió distinto a propósito); y F5 no coincidió con ningún
`make check`: el de F2 acabó antes del commit `b91d356a` (01:59) y F5 corrió después, y el de F3-F5
se lanzó cuando F5 ya había terminado (lo dice el orden de los avisos de las tareas de fondo de la
sesión).

## Respuesta del consultor a la segunda PARADA final (2026-12-03)

Copiada tal cual (el mensaje entero, con la orden de cierre de Aleks, que se ejecuta aparte con
`cerrar-rama`):

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> RESPUESTA DEL CONSULTOR A LA SEGUNDA PARADA FINAL de trabajo/preparacion-sesion-9 (2026-12-03) Y ORDEN DE CIERRE DE ALEKS.
>
> PASO 0. git status limpio; rama trabajo/preparacion-sesion-9 en 3bfe00a; nada corriendo. La CI de 3bfe00a es el run 47066568695, con solo el fallo aceptado (lo comprobaste tú). Si hoy no es 2026-12-03, fila nueva de HOLDOUT-EXPOSICIONES para esta rama antes del primer make check del día.
>
> PARTE 1 · LA RESPUESTA. Cópiala tal cual en el informe, en una sección «Respuesta del consultor a la segunda PARADA final (2026-12-03)», y commitéala sola antes del cierre:
> 0. Las láminas: revisadas por el consultor a escala (ZIP sin clave.txt). La espera del 2026-07-08 11-15 se ve bien; la del 2026-07-07 07-11 enseña A-43 limpio; la del 2026-07-13 07-11, con el freno, como se decidió.
> 1. A-48: (b). En las dos láminas candidatas del 2026-07-06 07-11 (cortes de las 07:10 y 08:04), la zona de control aparece como un marcador pequeño sin rótulo, y así no se le puede enseñar al trader como «completamente validada». En docs/sesion-9/PREGUNTAS.md, A-48 sale de §2b y queda en B-7 de §3, sin condición, con esa razón en «Para Aleks». Los códigos S-1 a S-3 no cambian.
> 2. Las técnicas, dentro del bloque y cada una tras su sesión: (a), como está. Cumple ADR-0093 §2, y S-1 y S-2 existen por el día real.
> 3. La salida diaria se queda en el anexo, con sus secciones de R de diagnóstico: (a), por el precedente de anexos/RECORRIDA-CONSTRUCCION-3/ y porque para_clasificar_9.py la necesita. La regla «ni R ni PnL» del encargo chocaba con la salida que el propio encargo mandaba al anexo: error de redacción del consultor.
> 4. La lista mezcla las dos corridas, con la marca: (a). Las bitácoras de la diaria, en la rama de G.2.
> 5. Las fechas de ids y nombres de fichero: (a) en PREGUNTAS.md. El PDF lo hace el consultor, y allí la fuente de cada cita va en el idioma del trader, sin ids, como en la 7a y la 7b. Nada que cambiar.
> 6. para_clasificar_9.py con rutas literales: (a), válida.
> 7. La frase de 07:28: (a), la de ACTIVAR-RESPUESTAS-2026-12-02.md:443. Citar :304 (la del ASR) fue un error del consultor; va a ERRORES-RECURRENTES.
> Ese commit con su make check sellado; push a fix/preparacion-sesion-9; dime su run de CI (solo el fallo aceptado).
>
> PARTE 2 · ORDEN DE CIERRE. Aleks la da con este mensaje. La ejecutas con la skill cerrar-rama cuando escriba /cerrar-rama trabajo/preparacion-sesion-9 solo en una línea.
> - Tag: stable/F39y-preparacion-sesion-9.
> - La rama lleva 7 commits antes del chore(cierre): eb9a93f, 3e81d73, 555cc9c, b91d356, 311138b, 3bfe00a y el de la PARTE 1. Compruébalo con git log main..HEAD; si no son 7, dilo antes de seguir.
> - En el commit chore(cierre), que solo toca contrato, HISTORIA, ERRORES-RECURRENTES, PROJECT_STATE y HOJA-DE-RUTA:
>   · sale contrato.yaml;
>   · entra en HISTORIA el registro del cierre, con stable/F39y-preparacion-sesion-9^{commit} en lugar del sha, como el de activar-respuestas: los commits de la rama con su sha y de qué trata cada uno; todos los runs de CI (47037570369 sobre 3e81d73a, 47042970321 sobre 555cc9cc, 47059296751 sobre 311138be, 47066568695 sobre 3bfe00a y el de la PARTE 1, todos con solo el fallo aceptado); una línea «Next Action:» con el cambio de la F (su texto anterior queda literal en el Archivo 93); la hoja de ruta; las filas de HOLDOUT; y el revisor;
>   · Next Action F: se sustituye ENTERA por el texto del recuadro de F6 de «Para la orden de cierre» del informe, AÑADIENDO, detrás de «(ADR-0100: enero y julio de 2024)», esto: «; su D0, el recuadro de Aleks con las dos reglas de enero en ADR-0100 §2 (RESPUESTAS-TRADER-2026-12-01.md)». No sale ninguna entrada como HECHA: la F sigue viva. Comprueba que PROJECT_STATE queda por debajo de 25.000 bytes;
>   · HOJA-DE-RUTA.md: la fila del Marcador «| 2026-12-03 | PREPARACION-SESION-9.md | — (solo diagnóstico) | 22.2 / 17.3 | — | — |» tras la del 2026-11-22, y el Estado de R4.6, los dos tal cual el recuadro de F6;
>   · ERRORES-RECURRENTES.md, la fila de esta rama en las cuatro columnas de la tabla, como las últimas:
>     - Revisor (opus, dos pasadas): 2026-12-02, eje (a) 1 bloquea, 0 importa, 2 menor; eje (b) 0 bloquea, 3 importa, 1 menor. 2026-12-03, eje (a) 0 bloquea, 1 importa, 1 menor; eje (b) 2 bloquea, 3 importa, 4 menor. Todo arreglado.
>     - Lo que vio el consultor y no el revisor (importa): la recomendación 3 de la primera PARADA final llamaba «diagnóstico» a `motor arnes --simular` sobre toda la construcción sin --diagnostico-*, que es la corrida que cuenta por ADR-0070 §3. Lección para el revisor: toda propuesta de corrida del arnés se contrasta con la lista cerrada de ADR-0070 §3.
>     - Lista 0.0: 14 afirmaciones, 10 CIERTA, 4 MATIZ (7, 9, 10, 11), 0 FALSA. Es la cuarta y última rama de la serie decidida el 2026-11-29: las cuatro con 0 FALSAS.
>     - Errores del consultor que llegaron a Claude Code: 2. (1) En la respuesta a la primera PARADA final, punto 6, citó ACTIVAR-RESPUESTAS-2026-12-02.md:304 (la del ASR) en lugar de :443 (la confirmada por Aleks); lo cazó el revisor (b1). Lección: una cita de un audio del trader se toma de la versión confirmada por Aleks, nunca de «Lo que dice la filtrada». (2) El encargo prohibía commitear R o PnL y en la misma rama mandaba al anexo una salida del arnés que los lleva (desviación 6). Lección: una prohibición del encargo se contrasta con las salidas que el propio encargo pide. Al margen, dos imprecisiones del encargo declaradas como desviaciones 2 y 3: «ninguna corrida del arnés sobre toda la construcción», cuando motor laminas siempre la hace, y no pedir la lista para clasificar que R4.6 asigna a la rama que prepara.
>   · la fila de exposiciones ya está dentro de la rama (2026-12-02 y 2026-12-03); si los make check del cierre caen otro día, fila nueva antes del primero, que nombre la rama.
> - Después, el ritual de RITUAL.md: merge, tag, commit de estado que solo reemplaza Current Branch, Current Feature, Stable Main State y Last Stable Commit (la Next Action ya cambió en el chore), make check sellado, push atómico de main y el tag (Aleks confirma con «1. Yes»), CI de main en verde, y borrar la rama local y fix/preparacion-sesion-9.
> - Informe final: sha de main, tag, run de la CI de main y su resultado, ramas que quedan, tamaño de PROJECT_STATE y Tests Currently Passing.

**Aplicado (PARTE 1)**: A-48 sale de §2b de `docs/sesion-9/PREGUNTAS.md` y queda en B-7 de §3, sin
condición, con la razón del punto 1 en su columna; la fila 4 del bloque (§1) deja de nombrar A-48. Los
códigos S-1 a S-3 no cambian. Lo demás (puntos 0 y 2 a 7), sin cambios. Commit propio, con su make
check.

## Estado final

Rama lista para revisión, NO cerrada.
