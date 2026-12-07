# Encargo · trabajo/kappa-una-particion

Dado por Aleks (consultor) el 2026-12-07, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-07, 02:00 de Lima; pasado por auditor independiente). Rama nueva: trabajo/kappa-una-particion. Ábrela con la skill abrir-rama. Aleks duerme: trabaja sin él hasta «Rama lista para revisión, NO cerrada». Esta rama nunca cierra sola.
>
> BASE (verifícala con git antes de abrir)
> - main en 3da70faf, tag stable/F40f-recorte-estado-2026-12 (apunta al merge 392ad267), sin ninguna rama trabajo/, feature/ ni fix/ abierta. Si la CI de main de ese commit no está en verde, o la sesión que cerró F40f sigue trabajando en esta carpeta, PARADA.
> - Tag previsto al cerrar: stable/F40g-kappa-una-particion (no lo crees).
> - PROJECT_STATE.md pesa 24.335 bytes y el tope es 25.000: lo que abrir-rama escriba en Current Feature, corto. Si tras la apertura pasa de 24.800, PARADA.
>
> CONTRATO
> rama: trabajo/kappa-una-particion
> riesgo: medio  # cambia la puerta del holdout y su CLI (src/ y tests/); no toca la spec ni el motor y no abre nada
> artefacto: docs/validation/KAPPA-UNA-PARTICION.md
> tramo: R5
> rutas_permitidas:
>   - docs/encargos/trabajo-kappa-una-particion.md
>   - docs/validation/KAPPA-UNA-PARTICION.md
>   - docs/validation/HOLDOUT-EXPOSICIONES.md  # la fila de cada día
>   - docs/state/HISTORIA.md  # el Archivo de la apertura
>   - PROJECT_STATE.md  # solo lo que abrir-rama hace siempre y el recuento de tests
>   - src/botsito/cases/holdout.py
>   - src/botsito/cases/paquete.py
>   - src/botsito/cli.py
>   - tests/unit/test_puerta_holdout.py
>   - tests/unit/test_kit.py
>   - tests/unit/test_retirados.py
> rutas_protegidas:
>   - knowledge/
>   - docs/validation/PREREGISTRO.md
>   - docs/validation/AUTORIZACION-*
>   - docs/adr/
>   - docs/plan/
>   - docs/runbooks/
>   - .claude/
>   - mql5/
>   - src/botsito/engine/
>   - src/botsito/domain/
>   - CLAUDE.md
> comprobaciones:
>   - uv run botsito state check
>   - uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py -q
>   - make check > make-check.log 2>&1
> Si la fase 0 demuestra que hace falta otro fichero no protegido, lo añades al contrato en el commit de la fase 0 y lo dices; si es de rutas_protegidas, PARADA.
>
> OBJETIVO
> Que una pregunta del pre-registro abra UNA sola partición reservada, por dos caminos a la vez: quien llama a kappa nombra la partición, y la puerta comprueba que la línea de la pregunta en PREREGISTRO.md nombra esa misma partición.
>
> QUÉ NO CAMBIA
> - No se abre ningún holdout, no se escribe ninguna línea de pregunta ni ninguna autorización, no se toca PREREGISTRO.md ni nada de knowledge/.
> - No se construye el comando de medida de F26 ni se toca el fallback de leer_fichero: son de la rama siguiente.
> - Ninguna cifra, ningún umbral, ningún ADR.
> - La rama no lee material del trader. No ejecutes `kit kappa --incluir-holdout` sobre el repo real, ni para probar.
>
> UNA LÍNEA QUE NO SE LEE
> tests/unit/test_puerta_holdout.py no es solo sintético: sus líneas 36 a 114 trabajan sobre el repo real y la línea 114 lleva el id de un caso real reservado. Tú y todos tus subagentes (auditor-encargo y revisor incluidos, díselo en su encargo) leéis ese fichero por tramos con Read (offset y limit) que no toquen la línea 114, y no hacéis grep sobre él que pueda imprimirla. Esta rama no edita las líneas 36 a 114.
>
> DECISIONES DEL CONSULTOR, POR ADELANTADO
> D1. Los dos cambios van en esta rama. Base: ADR-0033, enmienda del 2026-09-21, «Lo que NO cierra» (el arreglo es que el llamante nombre la partición y el resto siga en `excluir`); ADR-0096 §4 (kappa, rama corta aparte, antes de cualquier autorización de kappa) y §5 (la primera pregunta se añade «ABIERTA y con su partición escrita»); hoja de ruta, R5.1, «Hecho cuando: la puerta abre una sola partición por pregunta». Atar la pregunta a su partición en la puerta, y no solo en kappa, es decisión del consultor: así el comando de F26 la hereda y ningún llamante futuro puede saltársela.
> D2. La forma de la línea: `- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | de qué va`. El campo va justo después del estado y su valor es el campo ENTERO: tras el nombre viene `|` o fin de línea (que `holdout-2.5` o `holdout-22` no se lean como `holdout-2`).
> D3. La puerta (`motivos_de_cierre`) añade tres motivos de cierre, cada uno con su texto: la pregunta citada no escribe qué partición abre; escribe un nombre que no está en `RESERVADAS`; escribe otra partición distinta de la que se intenta abrir. Niega por defecto. `preguntas_del_preregistro` sigue devolviendo `id -> estado`; la partición la da una función aparte. `gastar_pregunta` conserva el campo al reescribir la línea: compruébalo con un test.
> D4. `kappa_entre_sesiones` recibe `particion`. Con `incluir_holdout`: primero comprueba que venga y que esté en `RESERVADAS` (error propio si no); abre solo esa; las etiquetas de las demás particiones reservadas siguen en `excluir`, y los RETIRADOS de la partición abierta también (ADR-0041, el comentario junto a `retirados`). El aviso que hoy declara las excluidas por recuento se mantiene con su texto, pero su desglose ya no cuenta la partición abierta.
> D5. Si la partición nombrada no tiene ninguna etiqueta en las dos rondas, kappa se niega ANTES de gastar la pregunta. Hoy la gasta sin leer nada (PUERTA-POR-PREGUNTA.md, hacia las líneas 194-200).
> D6. El orden comprobar → gastar → leer no se toca.
> D7. La CLI: `kit kappa --incluir-holdout` exige `--pregunta` y `--particion`; sin cualquiera de los dos, error y salida 1, sin tocar nada.
> D8. Hay dos bocetos de parche de un diagnóstico sin rama en C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-07\H-MEDIDA-F26\ (02-pregunta-con-particion.patch y 03-kappa-una-particion.patch). Nunca se aplicaron ni se ejecutaron y son de antes de estas decisiones (el regex del 02 no cumple D2): léelos como propuesta sin revisar, no uses git apply, y escribe el cambio tú. De esa carpeta del Escritorio lee solo esos dos ficheros.
> D9. El docstring de `preguntas_del_preregistro` dice que las líneas van «dentro de `## Preguntas`» y el regex lee todo el fichero: corrige el docstring. No cambies ese comportamiento.
>
> APERTURA · el commit de abrir-rama, con su make check
> La fila de HOLDOUT-EXPOSICIONES del día (añádela al final de la tabla, sin abrir ni citar otras filas) declara, además de lo de siempre, esta exposición, sin ningún id, fecha ni cifra: el 2026-12-07, hacia las 01:50 de Lima, el auditor independiente del consultor (subagente de solo lectura, sobre un clon fuera de la carpeta de Aleks), al comprobar este encargo, vio en tests/unit/test_puerta_holdout.py, línea 114, el id de un caso real reservado de holdout-2, que el propio comentario del test da por ya quemado; y recuentos de casos por partición en ADR-0096 y en PROJECT_STATE.md, que ya son públicos en main. No copió nada, el consultor no lo ha visto y nada se usa. ¿Quema?: no; es un identificador, no una etiqueta ni una cifra, y de un día que ya salió del holdout. Es error del consultor: le mandó leer el fichero entero afirmando, sin medirlo, que era sintético.
>
> FASE 0 · un commit, con su make check
> La skill fase-cero lanza el subagente auditor-encargo: pásale la regla de la línea 114 y que de docs/adr lea solo 0033 (líneas 70-110 y 195-225) y 0096 («Decision» desde §4, y sus alternativas).
> 0.0 · Afirmaciones del consultor. Mide cada una en main: CIERTA, FALSA o MATIZ, con evidencia. Una FALSA que cambie una decisión es PARADA.
>  1. `src/botsito/cases/holdout.py`: el regex `_PREGUNTA` (hacia 88-91) captura `id` y `estado` y nada más, con re.MULTILINE.
>  2. `RESERVADAS` es `PARTICIONES_RESERVADAS + PARTICIONES_RESERVADAS_FIDELIDAD` (fidelidad-1 a 3).
>  3. `motivos_de_cierre` comprueba que la pregunta citada exista y esté ABIERTA (hacia 220-232) y no qué partición abre.
>  4. `gastar_pregunta` reescribe la línea sustituyendo solo «estado: ABIERTA» por «estado: GASTADA» (hacia 294-299), así que un campo añadido detrás se conserva.
>  5. `paquete.py`, `kappa_entre_sesiones` (hacia 1334): con `incluir_holdout` llama a `abrir` en un bucle sobre `sorted(por_particion)` y a `gastar_pregunta` una vez (1371-1373); existen `reservados`, `retirados`, `etiquetados` y `por_particion`.
>  6. Con cero etiquetas reservadas ese bucle no itera y la pregunta se gasta igual.
>  7. El único llamante de `kappa_entre_sesiones` en src/ y scripts/ es `cli.py` (hacia 1841); la CLI exige `--pregunta` (hacia 1834) y no tiene `--particion`.
>  8. El aviso de las excluidas se compone en paquete.py (hacia 1410-1416) y la CLI lo imprime como `AVISO:` en stderr; hoy, con `incluir_holdout`, no sale.
>  9. `test_puerta_holdout.py` tiene `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` (hacia 389), que fija el defecto; su pre-registro sintético `RELLENO` está hacia 161-164 y su ayuda `_repo` fija el nombre AUTORIZACION-holdout-2.md.
> 10. `test_kit.py`: `test_kappa_desde_registros_y_cli` (hacia 741) lee tres particiones con una P1 (816-820), y la ayuda `_autorizar` (hacia 705-738) escribe la línea de P1 fija.
> 11. `test_retirados.py` usa un `RELLENO` con una línea de pregunta sin partición (hacia 51).
> 12. No hay ninguna otra línea `- pregunta:` ni otro uso de `incluir_holdout` en tests/unit ni tests/contract fuera de esos tres ficheros (y cadenas de test_revisor.py para el hook, que no se afectan).
> 13. PREREGISTRO.md de main no tiene ninguna línea de pregunta y no existe ningún AUTORIZACION-*.md.
> 14. `.claude/hooks/solo_lectura.py` niega al revisor `--incluir-holdout`.
> 15. PROJECT_STATE.md lleva la deuda «UNA PREGUNTA ABRE N PARTICIONES…» (hacia 124) y la Next Action G nombra «la rama corta del arreglo de kappa_entre_sesiones».
> 0.1 · Inventario, sin tocar código:
>  a) Todos los llamantes de `abrir`, `gastar_pregunta`, `preguntas_del_preregistro`, `motivos_de_cierre`, `leer_fichero`, `abrir_caso` y `casos_medidos` en src/, scripts/ y tests/.
>  b) Los tests que esperan que la puerta ABRA con un pre-registro sintético: romperán con F2 y reciben su partición.
>  c) Los sitios que documentan la forma de la línea de pregunta o el uso de `kit kappa --incluir-holdout` (docstrings, ayuda de la CLI, runbooks, CLAUDE.md, PREREGISTRO.md líneas 22-24, skills) y quién cita por su nombre el test que se va a renombrar (ADR-0033 hacia 206-223, PUERTA-POR-PREGUNTA.md, PREREGISTRO-INVENTARIO.md). Lo que esté en rutas protegidas no se toca: va a «Para la orden de cierre».
>  d) Quién cita la deuda del punto 15 o la de «No existe el comando que mida F26…».
> PARADA al final de la fase 0 solo si: una FALSA cambia una decisión; aparece un llamante de producción que el cambio rompería y no es kappa; o hace falta tocar una ruta protegida para que make check salga verde. Si no, sigue.
>
> F1 · Kappa y la CLI (D4 a D7). Un commit, con su make check. Va PRIMERO: funciona con líneas de pregunta sin partición, y así el commit queda verde.
> Tests nuevos:
>  - T1: rondas con etiquetas en dos particiones; pregunta y autorización de una sola, nombrada → lee solo esa, la otra sigue excluida y contada en el aviso, la pregunta queda GASTADA.
>  - T2: partición nombrada sin ninguna etiqueta en las dos rondas, con su autorización válida → error, y la pregunta sigue ABIERTA.
>  - T3: un caso RETIRADO de la partición abierta sigue sin leerse con `incluir_holdout`.
>  - T4: por la función, `incluir_holdout` sin partición, y con una partición que no está en RESERVADAS → error propio, sin llamar a `abrir` y sin gastar.
>  - T5: CLI con `--incluir-holdout --pregunta P1` y sin `--particion`, en un kit donde main SÍ abriría (todas las particiones con etiqueta autorizadas) → salida 1 y P1 sigue ABIERTA.
> `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` se reescribe para afirmar lo contrario, con un nombre que diga lo que comprueba; `test_kappa_desde_registros_y_cli` se ajusta a una partición. En el informe, test por test: qué afirmaba y qué afirma.
>
> F2 · La puerta: la pregunta con su partición (D2, D3, D9). Un commit, con su make check.
> Tests nuevos:
>  - T6: P1 con `particion: holdout-1`, autorización válida de holdout-2 que cita P1 → holdout-2 cerrada, con un motivo que nombra las dos.
>  - T7: P1 sin campo `particion`, autorización válida → cerrada, con su motivo.
>  - T8: `particion:` con un nombre fuera de RESERVADAS, y con `holdout-2.5` → cerrada, con el motivo del nombre inválido.
>  - T9: P1 con `particion: fidelidad-2` y autorización de fidelidad-2 → abre. (Este no rompe en main: comprueba que las de fidelidad valen.)
>  - T10: tras gastar, la línea conserva `particion:`.
> Los tests de hoy que esperan apertura reciben su partición en la línea sintética (`RELLENO`, `_autorizar` con un parámetro); ninguno se borra ni se debilita. El test de la puerta real (cero preguntas) no se toca.
>
> Cada commit con tests nuevos sube el recuento de PROJECT_STATE.md, o state check falla.
>
> COMPROBACIÓN CONTRA MAIN (skill comparar-con-main, clones desechables)
> Demuestra que T2, T5, T6, T7 y T8 fallan con el código de main y pasan en la rama. T1, T3 y T4 fallan en main por la firma (TypeError), y eso no demuestra nada: para ellos, enseña aparte el comportamiento de main con el test viejo que fijaba el defecto. Pega la salida resumida en el informe.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/kappa-una-particion y CI de Linux; único fallo aceptado: test_state_check_ok_on_real_repo. Números de run en el informe.
> - Revisor (subagente `revisor`), con la regla de la línea 114 y este alcance expreso: que ningún test de la puerta quedó debilitado; que ningún camino abre una partición que la línea de la pregunta no nombra; que los retirados siguen excluidos; que el orden comprobar → gastar → leer sigue intacto; que nada de la rama lee material real. Su informe, pegado al final.
> - Informe docs/validation/KAPPA-UNA-PARTICION.md: la 0.0; el inventario; lo hecho por fase; la tabla de tests; desviaciones; «Lo que no se pudo medir o decidir»; y «Para la orden de cierre» con: el texto propuesto para la deuda del punto 15 (kappa deja de ser dueño; queda el comando de F26) y para la Next Action G; si R5.1 puede darse por hecha en lo de la puerta; el texto de una enmienda de ADR-0033 («Lo que NO cierra» deja de ser cierto y cita el test renombrado) y de PREREGISTRO.md 22-24; los demás textos de rutas protegidas de 0.1 c); y el recuento de tests.
> - La fila de HOLDOUT de cada día en que haya make check, antes del primero del día.
> - El uso del plan al abrir y al entregar: «no medido», Aleks duerme.
>
> REGLAS DE SIEMPRE
> Estadiar → make check a fichero → leer el log → commit. Nunca --no-verify. Una guardia no se rodea: si niega algo legítimo, sigue su forma alternativa si la da y decláralo; si no la da, PARADA. Nada escribe mientras corre make check.
>
> Termina con: «Rama lista para revisión, NO cerrada.»

## Orden de cierre del consultor (2026-12-07, 15:45 de Lima)

Dada por Aleks en la conversación de la sesión, tras la revisión del consultor de `0162cafe`.
Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ORDEN DE CIERRE de trabajo/kappa-una-particion (consultor, 2026-12-07, 15:45 de Lima; pasada por auditor independiente). Revisada en fix/kappa-una-particion (0162cafe): aprobada. Tag: stable/F40g-kappa-una-particion; comprueba antes que no existe en local ni en origin. Cópiala tal cual al final del encargo y a su sección del informe.
>
> DECISIONES DEL CONSULTOR
> 1. El hueco latente de gastar_pregunta no se arregla aquí: queda como deuda con dueño, la rama del comando de F26, antes de su primera pregunta.
> 2. Los tres documentos que la rama deja diciendo algo que ya no es cierto se corrigen en esta rama, en el PASO 1, ampliando el contrato por orden del consultor (precedentes en HISTORIA: el contrato ampliado tras una PARADA).
> 3. R5.1 de la hoja de ruta: opción (a) del informe, sigue abierta solo por febrero.
> 4. ADR-0036 (:51, :59, :159-160) y ADR-0037 (:277) siguen hablando del freno de kappa y NO se tocan aquí: los revisa la rama de F26. Va al registro del cierre.
> 5. Ojo con las líneas: en la rama, el tramo protegido de tests/unit/test_puerta_holdout.py es 39-119 y el id real está en la línea 117, no en la 114 (F1 y F2 añadieron tres líneas de import). Así queda en main tras el merge. Nadie lo lee ni lo imprime; va al registro del cierre.
>
> PASO 1 · un commit en la rama, con su make check, su push a fix/ y su CI (único fallo aceptado: test_state_check_ok_on_real_repo). Mensaje con el trailer «Fuente: ADR-0033» en el CUERPO.
> a) contrato.yaml: de rutas_protegidas salen las entradas `docs/adr/` y `knowledge/`; a rutas_permitidas entran exactamente docs/adr/0033-*.md (el nombre entero del fichero), docs/validation/PREREGISTRO.md (que además sale de protegidas), knowledge/cases/fidelidad/README.md, docs/validation/PUERTA-POR-PREGUNTA.md y docs/validation/PREREGISTRO-INVENTARIO.md. El motivo, en un comentario YAML (una clave nueva rompería el contrato). El resto de docs/adr/ y de knowledge/ sigue negado por no estar permitido.
> b) ADR-0033: una sección nueva `## Enmienda del 2026-12-07 (trabajo/kappa-una-particion): una pregunta abre UNA partición`, después de la enmienda del 2026-09-21 y antes de «Fecha / fase» (forma de ADR-0007 y ADR-0009). Su texto es el del punto 4 de «Para la orden de cierre» del informe, con dos cambios: donde dice «no tiene etiquetas en las dos rondas», di «no tiene etiqueta en ninguna de las dos rondas»; y añade al final: «Lo que esta enmienda NO cierra: `gastar_pregunta` no gasta una pregunta cuya línea lleve el estado mal espaciado, esté partida en dos líneas o repita su id, así que "leída y no gastada", que la enmienda del 2026-09-21 daba por cerrado, sigue abierto en esos casos. Hoy es latente, porque el pre-registro no declara ninguna pregunta; lo arregla la rama del comando de F26 antes de añadir la primera.» El cuerpo anterior del ADR no se edita. `## Estado` sigue empezando por ACTIVE.
> c) PREREGISTRO.md, líneas 22-26: el párrafo del punto 5 del informe. Ninguna línea puede empezar por `- pregunta:`; comprueba después que `preguntas_del_preregistro` sigue dando cero. Lee además las líneas 203-210 (mencionan kappa): si algo ha dejado de ser cierto, corrígelo en el mismo sentido y dilo; si dudas, PARADA.
> d) knowledge/cases/fidelidad/README.md:51-54, el recuadro: «**Antes de la PRIMERA autorización**, el agujero de las particiones en `kappa_entre_sesiones` queda cerrado (ADR-0033, enmiendas del 2026-09-21 y del 2026-12-07): todo caso reservado cuya etiqueta se lee pasó antes por la puerta, kappa lee solo la partición que nombra quien llama, y la puerta solo la abre si la línea de la pregunta en `PREREGISTRO.md` la escribe. Queda una deuda con dueño (`gastar_pregunta`, ADR-0033, enmienda del 2026-12-07). Hoy, además, `PREREGISTRO.md` no declara ninguna pregunta y no hay ninguna autorización.»
> e) PUERTA-POR-PREGUNTA.md (:191) y PREREGISTRO-INVENTARIO.md (:151 y :167): un RECUADRO DE CORRECCIÓN junto a cada pasaje, con fecha y rama, con el texto del punto 6 del informe; el cuerpo queda intacto.
> f) Informe: esta orden copiada; y en «Lo que no se pudo medir o decidir», una línea más: con etiquetas de la partición en una sola de las dos rondas, kappa abre y gasta igual (anterior a la rama; lo vio el auditor del consultor).
> g) Uso del plan al abrir y al entregar: «no medido».
> Si el PASO 1 o el cierre caen en otro día, primero la fila de HOLDOUT de ese día, como manda RITUAL.
>
> PASO 2 · chore(cierre), cuando Aleks escriba /cerrar-rama. Commits esperados en la rama: 8 (6 + PASO 1 + este).
> - Sale contrato.yaml. Registro del cierre en HISTORIA: commits, runs de fix/ (47875595617, 47884851355 y el del PASO 1), las filas de HOLDOUT de la rama, y las decisiones 4 y 5 de arriba.
> - HISTORIA, bajo `# Technical Debt PAGADA · sale de PROJECT_STATE.md en trabajo/kappa-una-particion (2026-12-07)`: la línea «UNA PREGUNTA ABRE N PARTICIONES…» (PROJECT_STATE.md:124), literal, con su condición (a) y su evidencia (243382d1, 7cb7c80d, T1 a T8). Y el texto viejo, literal, de la línea 152, que se reescribe como EXCEPCIÓN declarada a «lo que se queda no se reescribe» de docs/state/README.md, por decisión del consultor (precedente en HISTORIA).
> - PROJECT_STATE.md, Technical Debt:
>   · sale la línea 124;
>   · la 152 pasa a: «- No existe el comando que mida F26 sobre una partición: la puerta protege solo `kit kappa --incluir-holdout`, y el arnés y la ingesta excluyen lo oculto. Dueño: la rama del comando de medida, que hereda de la puerta una partición por pregunta (F40g) (ADR-0096 §4).»
>   · entra: «- `gastar_pregunta` no gasta una pregunta con el estado mal espaciado, partida en dos líneas o repetida: latente (KAPPA-UNA-PARTICION.md). Dueño: la rama de F26, antes de su primera pregunta.»
> - PROJECT_STATE.md, Next Action G: el texto del punto 2 del informe. G cambia y no sale: sin bloque «Next Action HECHA».
> - HOJA-DE-RUTA.md, R5.1, opción (a): el «Qué es» del punto 3 del informe y «Hecho cuando: febrero de 2026, con vídeo y voz, pedido al trader». Sin «Estado: HECHA».
> - wc -c PROJECT_STATE.md por debajo de 25.000 antes del commit (previsto: unos 24.445). Nada a Completed Features ni a Change Log.
> - ERRORES-RECURRENTES, fila de la rama. El revisor: nada que el consultor encontrara después que bloquee o importe. Errores del consultor:
>   a) (importa) mandó a su auditor leer entero tests/unit/test_puerta_holdout.py afirmando, sin medirlo, que era sintético; llevaba el id de un caso real. Tercera exposición en doce horas por el mismo patrón. Lección: antes de mandar leer un fichero a un subagente, el consultor mide qué lleva o nombra los tramos.
>   b) (importa) el contrato del encargo protegía los tres documentos que describen el mecanismo que la rama cambia, y hubo que ampliarlo en el cierre. Lección: si una rama cambia un mecanismo, su contrato permite desde el principio los documentos que lo describen.
>   c) (menor) en la auditoría del cierre dio el rango 36-116 y la línea 114 para la rama sin medir que F1 y F2 lo habían desplazado tres líneas; lo cazó el auditor sin imprimir nada.
>   d) (menor, no llegó a Claude Code) el borrador ordenaba F1 la puerta y F2 kappa, que dejaba un commit en rojo; lo corrigió el auditor antes de la entrega.
>   e) (importa, de los diagnósticos sin rama de la noche del 6 al 7) no entregó las reglas junto con la segunda y la tercera tanda, y la sesión buscó en transcripciones de otras sesiones antes de tenerlas; y un subagente de esos diagnósticos rodeó una negativa de la guardia para contar bytes. Sin exposición. Lección: las reglas de un diagnóstico van en cada mensaje que encargue trabajo.
>   Afirmaciones FALSAS de la 0.0: ninguna.
> - Al final se borran la rama local y fix/kappa-una-particion.
>
> Informe final: sha de main, tag, run de la CI de main, ramas que quedan y tamaño de PROJECT_STATE.
