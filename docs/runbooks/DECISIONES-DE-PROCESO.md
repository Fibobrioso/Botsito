# Decisiones de proceso: las reglas vivas que salieron de PROJECT_STATE

Las «Reglas vivas» de `PROJECT_STATE.md` que hasta el 2026-10-21 solo vivían allí, mudadas TAL CUAL,
con su título de entonces y en el mismo orden, en `trabajo/previa-sesion-5` (respuesta del consultor
a la PARADA de su fase 0, punto 3; `docs/validation/PREVIA-SESION-5.md` §5 y §6). Siguen vigentes: lo que
cambia es dónde se leen. En `PROJECT_STATE.md`, «Reglas vivas», queda una línea que apunta aquí, y
el texto literal de cada una, con su condición, en `docs/state/HISTORIA.md`
(«# Regla viva SUSTITUIDA · sale de PROJECT_STATE.md en trabajo/previa-sesion-5 (2026-10-21)»).
Las reglas de `PROJECT_STATE.md` que no se mudaron (el régimen del holdout y las tres primeras de
«Things That Must Not Be Changed») siguen allí. Desde el 2026-10-22 (`trabajo/hoja-sesion-05`)
también lleva entradas que nacen aquí y no vienen de esa mudanza: cada una lo dice en su texto.

## Change Regimes (must be respected), lo que CLAUDE.md no dice

- data/manifests/, knowledge/corpus/transcripciones/ y knowledge/corpus/fotogramas/ → INMUTABLES tras commit (hook + historial de git; ADR-0005, ADR-0007 y ADR-0008). Corrección = manifiesto nuevo con `reemplaza_a`; exactamente una extracción de fotogramas activa por vídeo.

## Things That Must Not Be Changed

- Ficheros de texto siempre con LF y UTF-8 (escribir con `newline="\n"`); toda salida de git se
  decodifica como UTF-8 con `core.quotepath=false` (la consola Windows es cp1252).

## Decisions and Rationale

Formato obligatorio por decision (ver docs/adr/0000-template.md). Decisiones de proceso vigentes:
- 2026-09-04 · Tres particiones reservadas (holdout-1/2/3) y pre-registro de umbrales antes de F26. Problema: holdout unico se quema al abrirlo; umbral ajustable a posteriori. Alternativas: holdout unico (descartada), validacion cruzada temporal (insuficiente con pocos casos). Estado: ACTIVE.
- 2026-09-04 · La garantia de inmutabilidad/solo-anadir es un test en CI contra el historial de git; los hooks son comodidad. Estado: ACTIVE.
- 2026-09-04 · Sin inferencias en evidence/; todo lo importado de Bot v2 se re-cita o entra como UNKNOWN. Estado: ACTIVE.
- 2026-10-21 · Para los encargos, dos reglas del consultor. Esta entrada NACE AQUI, en `trabajo/hoja-sesion-05` (2026-10-22): no viene de la mudanza de PROJECT_STATE de `trabajo/previa-sesion-5`. (1) «Si la guardia o el clasificador niegan un comando, PARADA, salvo seguir la forma que la propia guardia propone en su mensaje, declarándolo en el informe.» Origen: el encargo de `trabajo/previa-sesion-5` (`docs/encargos/trabajo-previa-sesion-5.md`, «0. Apertura», «Regla del consultor desde el 2026-10-21») y `docs/validation/PREVIA-SESION-5.md` §0, que la aplicó; antecedente, `docs/validation/EA-CONEXION.md` §12, fila 3g («PARADA, sin cambiar de vía ni reescribirlo»), que la orden de cierre de esa rama corrigió a la forma de hoy (registro de cierre de `trabajo/ea-conexion` en `docs/state/HISTORIA.md`, punto 3). (2) «Ninguna consulta de la CI con un guion ni con un bucle.» Origen: el guion de espera de la CI de `docs/validation/EA-CONEXION.md` §13 (§12, fila 0/7) y su fila en `docs/runbooks/ERRORES-RECURRENTES.md`; la orden de cierre de `trabajo/sesgo-h4-color`, copiada en `docs/validation/SESGO-H4-COLOR.md` §10 (`:1301`, un hallazgo sobre el cierre de `trabajo/corrida-construccion`: «cambiar de vía tras una negativa es rodearla»); y la línea de Technical Debt de `PROJECT_STATE.md` sobre el guion que espera a la CI en bucle, que sigue abierta para el carril de guardias. Problema: tras una negativa, rodear la guardia por otra vía, y esperar a la CI con un guion que la consulta en bucle. Alternativas: «PARADA, sin reescribir» (la de EA-CONEXION, descartada: no contemplaba la vía que propone la propia guardia). Estado: ACTIVE.
- 2026-10-27 · La letra de una entrada nueva de la Next Action. Esta entrada NACE AQUI, en `trabajo/cuarentena-por-condicion-2` (2026-10-28): no viene de la mudanza de PROJECT_STATE de `trabajo/previa-sesion-5`. «Una letra de la Next Action se reutiliza solo si su registro "# Next Action HECHA" es anterior y la hoja de ruta no la nombra; el registro HECHA nuevo lleva su fecha. Las entradas de dos letras, solo si se vuelven a agotar.» Origen: decisión del consultor en `docs/validation/RECORRIDA-CONSTRUCCION.md`, «PARADA 4 · No queda ninguna letra que cumpla el punto 1 c)» y «Respuesta del consultor a la PARADA 4 y orden de cierre (2026-10-27)», punto 1 (que dice la segunda oración como «Las dos letras solo si se vuelven a agotar.»); la primera aplicación es la Z de esa rama, cuyo registro HECHA anterior es «# Next Action HECHA · Z · sale de PROJECT_STATE.md en trabajo/cases-rejilla (2026-10-10)» en `docs/state/HISTORIA.md`. Problema: las 26 letras se agotaron el 2026-10-27 (vivas, nombradas como `NA:` en la hoja de ruta o con registro HECHA en HISTORIA) y `test_hoja_de_ruta` lee entradas de una sola letra. Alternativas: entradas de dos letras, que piden cambiar `tests/unit/test_hoja_de_ruta.py` en su propia rama (descartada hoy; el consultor la dejó para cuando las letras se vuelvan a agotar). Estado: ACTIVE.
- 2026-12-03 · El paso `test` de `make check` corre con `pytest -n 2 --dist=loadfile` (pytest-xdist, dos workers, reparto por fichero). Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03). Problema: el paso `test` en serie se llevaba unos 1.400 s de los 1.500-1.900 de cada `make check` (las cuatro líneas base de la rama, con la laptop en uso normal: 1.497, 1.526, 1.873 y 1.545 s; pico 576-581 MiB). Criterio escrito por el consultor ANTES de medir: duración de cada `make check` con xdist ≤ 0,70 × la menor línea base; tres corridas con 0 diferencias por nombre y estado frente a la serie; pico ≤ 1.000 MiB (suma del árbol de procesos en Windows); la guarda del holdout en cada worker y `git status --ignored` igual antes y después; y la CI de Linux. Cifras de esta rama (`docs/validation/XDIST-MAKE-CHECK.md`): con `-n 3`, la corrida 1 dio 727 s y 0 diferencias pero un pico de 1.057 MiB, y el criterio la dio por NO CUMPLE; con `-n 2`, las tres corridas dieron 915, 864 y 809 s, picos de 908, 912 y 910 MiB y 0 diferencias, y el `make check` de C3, 989 s (tope 1.048) y 902 MiB. N = 2 lo eligió el consultor DESPUÉS de ver fallar `-n 3` por el tope de memoria, y conociendo los 795 s de `-n 2` de un diagnóstico sin rama del 2026-12-02 en un clon. Alternativas: la serie (descartada: casi el doble de tiempo); `-n 3` (descartada por el pico, 1.057 MiB); `-n 4` (descartada sin medir aquí: en el diagnóstico del 2026-12-02, en un clon, 610 s y 781 MiB; sus picos no se comparan con los de esta rama, porque allí `-n 3` dio 662 MiB y la serie 332, frente a 1.057 y 592 aquí, y `-n 4` quedó por encima de su `-n 3`); `-n auto` y la opción (c) de `docs/validation/ENTORNO-CODE.md` §1, punto 1 («por defecto en `make check`»), descartada en octubre porque el pico subía de unos 243 a unos 1.150 MiB (`-n auto`, todos los núcleos): se vuelve a ella con una N fija y un tope de memoria escrito antes de medir, que es lo que aquella medida no tenía. En serie, la suite se corre con `uv run pytest`, sin `-n` (lo dice el comentario de `.NOTPARALLEL:` del Makefile). Riesgo conocido: `git status` puede escribir el índice y toma entonces `.git/index.lock` de forma oportunista; según la documentación de git, ese cerrojo puede hacer fallar a OTRO proceso de git que escriba a la vez, no al propio `status`. El único test que lanza `git status` sobre el repo real es `test_no_unexpected_ignored_paths` (`tests/contract/test_repository_integrity.py`), así que dentro de la suite no hay dos a la vez; el riesgo es otra escritura de git sobre el repo (de Aleks o de otra herramienta) mientras corre ese test. No apareció en ninguna corrida; si apareciera, el test o la otra orden fallaría y `make check` saldría en rojo, sin sello, y se repite. Las fixtures de sesión van por worker: `validacion_del_repo` (knowledge validate) se calcula una vez en cada worker que la pide. Estado: ACTIVE.

## Known Issues

- El trailer `Fuente:` se exige por commit, no por linea: un commit que mezcle esquema y valor
  cita ambas fuentes.
- El hash de 8 hex en los ids de evidencia/feedback (32 bits) se considera suficiente para
  cientos de items; desde F07 `escribir_item` distingue "mismo contenido" (idempotente) de una
  colision real (error). 353 items sin colision.

## Limitacion declarada de F07 (de «Technical Debt»)

No es una regla viva: es una entrada de «Technical Debt» de `PROJECT_STATE.md` que no era deuda
abierta y sale en la misma rama (conjunto A de PREVIA-SESION-5.md §4). Su texto entero, el del
Archivo 1 de `docs/state/HISTORIA.md` (`:589`), porque el de `PROJECT_STATE.md` lo recortaba y el
informe de F07 (`docs/validation/F07-evidence-extraction.md:168-170` y `:188`) no trae literal ni
el recall ni el dueño:

- F07, limitacion declarada: el proponente de las 20 propuestas, el autor de la lista de referencia (golden) y el primer filtro fueron la misma sesion (`claude-fable-5-1`); no hay cliente de API de LLM (sin clave). El control independiente es el usuario (acepto los 341 sin cambios; recall humano de V4 0:05-0:15 sin faltas). Dueno: si llega una clave, otro proponente rellena una propuesta del mismo tramo y se compara; mientras tanto no bloquea.
