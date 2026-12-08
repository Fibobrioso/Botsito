# Encargo · trabajo/puerta-antes-de-f26

Dado por Aleks (consultor) el 2026-12-08, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (2026-12-08; pasado por auditor independiente). Rama nueva: trabajo/puerta-antes-de-f26. Ábrela con la skill abrir-rama. Trabaja hasta «Rama lista para revisión, NO cerrada». La fase 0 NO para salvo en los casos que este encargo nombra. La rama nunca cierra sola.
>
> BASE (verifícala con git antes de abrir)
> - main en el commit de estado del cierre de trabajo/grabador-sin-bucle, con el tag stable/F40h-grabador-sin-bucle sobre su merge, la CI de main de ese commit en verde y ninguna rama trabajo/, feature/ ni fix/. Si F40h no está cerrada, PARADA. Escribe en el informe el sha de main que encuentres.
> - Tag previsto al cerrar: stable/F40i-puerta-antes-de-f26 (no lo crees).
> - PROJECT_STATE.md ronda los 24.580 bytes y el tope es 25.000: Current Feature, corto. Si tras la apertura pasa de 24.900, PARADA.
>
> CONTRATO
> rama: trabajo/puerta-antes-de-f26
> riesgo: medio  # cambia la puerta del holdout y kappa (src/ y tests/); no toca la spec ni el motor y no abre nada
> artefacto: docs/validation/PUERTA-ANTES-DE-F26.md
> tramo: R5
> rutas_permitidas:
>   - docs/encargos/trabajo-puerta-antes-de-f26.md
>   - docs/validation/PUERTA-ANTES-DE-F26.md
>   - docs/validation/HOLDOUT-EXPOSICIONES.md
>   - docs/validation/KAPPA-UNA-PARTICION.md
>   - docs/state/HISTORIA.md
>   - PROJECT_STATE.md
>   - src/botsito/cases/holdout.py
>   - src/botsito/cases/paquete.py
>   - src/botsito/cli.py
>   - tests/unit/test_puerta_holdout.py
>   - tests/unit/test_kit.py
>   - tests/unit/test_retirados.py
>   - tests/contract/test_import_contracts.py
>   - docs/adr/0033-la-guarda-y-la-puerta-del-holdout.md
>   - knowledge/cases/fidelidad/README.md
> rutas_protegidas:
>   - knowledge/cases/holdout/
>   - knowledge/spec/
>   - knowledge/evidence/
>   - knowledge/feedback/
>   - knowledge/corpus/
>   - docs/validation/PREREGISTRO.md
>   - docs/validation/AUTORIZACION-*
>   - docs/plan/
>   - docs/runbooks/
>   - .claude/
>   - mql5/
>   - tools/
>   - src/botsito/engine/
>   - src/botsito/domain/
>   - CLAUDE.md
> comprobaciones:
>   - uv run botsito state check
>   - uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py tests/contract/test_import_contracts.py -q
>   - make check > make-check.log 2>&1
> Si hace falta otro fichero no protegido (un guion de medida, un anexo), lo añades al contrato en el commit de la fase 0 y lo dices; si es de rutas_protegidas, PARADA.
>
> OBJETIVO
> Dejar la puerta del holdout sin los tres huecos que tiene pendientes antes de que exista la primera pregunta: una pregunta que se lee abierta y no se gasta, un kappa que gasta la pregunta y falla después por algo que podía saberse antes, y un lector que juzga lo desconocido con la autorización de holdout-1.
>
> QUÉ NO CAMBIA
> - No se abre ningún holdout, no se escribe ninguna línea de pregunta ni ninguna autorización, no se toca PREREGISTRO.md ni nada del material.
> - No se construye el comando de medida de F26. `abrir_caso` no se toca.
> - El orden comprobar → gastar → leer, y «una pregunta abre UNA partición» (F40g).
> - Ninguna cifra, ningún umbral.
> - La rama no lee material del trader: los tests nuevos usan kits y pre-registros sintéticos. No ejecutes `kit kappa --incluir-holdout` sobre el repo real.
> - Las frases de ADR-0036 y ADR-0037 sobre el freno de kappa siguen siendo de la rama de F26: aquí no se abren esos ADR.
>
> UNA LÍNEA QUE NO SE LEE
> En tests/unit/test_puerta_holdout.py de main, el tramo que trabaja sobre el repo real ocupa las líneas 39 a 119 y la 117 lleva el id de un caso real reservado. Tú y todos tus subagentes leéis ese fichero por tramos que no toquen la 117 y sin grep que pueda imprimirla, y la rama no edita ese tramo. Si añades líneas por encima, se desplaza: mide el desplazamiento por sha256, sin imprimir nada, y dilo. Para el inventario, los documentos que nombran una deuda se buscan con grep -l o -c (nombres y recuentos), no imprimiendo líneas: ADR-0021, ADR-0037 y HOLDOUT-EXPOSICIONES.md llevan fechas reservadas.
>
> DECISIONES DEL CONSULTOR, POR ADELANTADO
> D1. Los tres arreglos van en esta rama, antes de la del comando de F26. El consultor mueve aquí a los dueños de dos deudas de PROJECT_STATE.md que hoy nombran la rama de F26 (el fallback de `leer_fichero` y `gastar_pregunta`). Base: por analogía con ADR-0096 §4, que pidió el otro arreglo de kappa en rama corta antes de cualquier autorización de kappa y descartó «no hacer nada hasta la primera autorización»; nada en ADR-0096 §4 y §5 ni en ADR-0033 obliga a hacerlos dentro de la rama de F26, y §5 solo le reserva la primera línea de pregunta, que esta rama no escribe.
> D2. `gastar_pregunta` decide con el MISMO lector que la puerta. Tras preparar el texto nuevo, lo lee con `preguntas_del_preregistro`: si la pregunta no queda GASTADA, lanza `HoldoutCerradoError` SIN escribir nada, y el fichero queda byte a byte igual. Después de escribir, relee el fichero y lanza igual si no la lee GASTADA; en ese caso NO intenta deshacer (restaurar reabriría) y su mensaje dice que el fichero quedó escrito, que no se restaure y que no se ha leído nada. Un fallo de E/S al escribir se envuelve en el mismo error. No se «arreglan» líneas mal escritas: se niega.
> D3. Un id de pregunta repetido cierra la puerta: `motivos_de_cierre` añade un motivo si el id que cita la autorización aparece más de una vez, contado con el mismo `_PREGUNTA.finditer` sobre el fichero entero (para que cuenten las formas partidas). Solo el id citado: un duplicado de otra pregunta no cierra las demás particiones, y eso va a «Lo que esta enmienda NO cierra».
> D4. Kappa comprueba ANTES de `abrir` y de gastar todo lo que puede saberse sin leer ningún valor reservado, en este orden: primero, que el nombre de las dos rondas sea válido; después, `vistos.yaml`; que los casos de la partición abierta con etiqueta sean los mismos en las dos rondas y sin duplicados (se CUENTAN, no se nombran: nombrarlos antes de abrir escribiría un día reservado); y que la parte de desarrollo se lea y case, con los reservados excluidos. Si algo falla, error sin llamar a `abrir` y sin gastar. Consecuencia que se acepta y se escribe en el informe: un error de datos se anuncia antes que una puerta cerrada. Las llamadas nuevas a `etiquetas_de_registros` viven en paquete.py, y ese nombre seguido de paréntesis no aparece en ningún docstring ni mensaje de otro fichero de src/ (lo vigila `test_el_valor_de_una_etiqueta_solo_se_lee_con_los_reservados_excluidos`).
> D5. Los mensajes: el de «ningun caso suyo tiene etiqueta» dice «en ninguna de las dos rondas» y conserva esa subcadena, que buscan los tests de hoy; y con `incluir_holdout`, TODO error posterior a gastar (no solo el de una etiqueta) dice que la pregunta YA se gastó y que el fichero se commitea tal cual. Ese aviso no se pega a ninguna negativa anterior a escribir.
> D6. `leer_fichero`: lo que no es de una partición conocida se niega con `HoldoutCerradoError` SIN pasar por `abrir`: una carpeta desconocida, un fichero suelto en la raíz, la propia carpeta del holdout, y también el README.md de la raíz del holdout (hoy solo se lee con la autorización de holdout-1; el docstring solo promete libres los README de cada partición, que siguen libres). Lo de una partición conocida va a `abrir` con la partición de su carpeta, sin `RESERVADAS[0]`, y la comprobación de retirados sigue delante de `abrir`. No comprueba antes que el fichero exista.
> D7. ADR-0033 recibe, en el commit de F3, una sección nueva `## Enmienda del <fecha> (trabajo/puerta-antes-de-f26): …`, después de la del 2026-12-07 y antes de «Fecha / fase», que diga: lo que D2 y D3 cierran de «Lo que esta enmienda NO cierra» de la del 2026-12-07, y que sustituye la frase que daba ese arreglo a la rama de F26; lo que D4 y D5 cambian en kappa; que D6 sustituye la letra del punto 7 de la del 2026-09-21 por una negativa sin `abrir`, README de la raíz incluido; y lo que esta enmienda NO cierra, uno por uno (al menos: un id repetido no citado; una etiqueta mal formada de la partición abierta, que solo se sabe leyéndola). El cuerpo anterior no se edita; `## Estado` sigue empezando por ACTIVE.
> D8. knowledge/cases/fidelidad/README.md: su recuadro (hacia las líneas 51-56) nombra las enmiendas y dice que «queda una deuda con dueño (`gastar_pregunta`…)»; se pone al día con lo que la rama deja. Va en el commit de F3, que por tocar knowledge/cases/ lleva el trailer `Fuente: ADR-0033` en el cuerpo.
> D9. Hay tres bocetos de parche y su análisis en C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-08\ (B-PUERTA-HOLDOUT.md, B1-gastar-pregunta.patch, B2-kappa-antes-de-gastar.patch, B3-leer-fichero.patch). Son de un diagnóstico sin rama: nunca se aplicaron ni se ejecutaron, son anteriores a estas decisiones y sus líneas en blanco de contexto están mal formadas. Léelos como propuesta sin revisar, no uses git apply y escribe el cambio tú. De esa carpeta lee solo esos cuatro ficheros.
> PARADA solo si: una afirmación FALSA de la 0.0 cambia una decisión; un arreglo exige debilitar un test de hoy o tocar una ruta protegida; el test del repo real de test_puerta_holdout.py (hacia las líneas 62-71, que llama a `leer_fichero` y que la rama no puede editar) se rompe con D6; o D6 rompe a un llamador de producción. En cualquier otro caso, decide lo menor, decláralo y sigue.
>
> FASE 0 · un commit, con su make check
> El subagente auditor-encargo recibe la regla de la línea 117 y la del inventario por recuento, y lee, de docs/adr, solo 0033 (líneas 139 a 260) y 0096 («Decision» §4 y §5 y «Alternativas consideradas»).
> 0.0 · Afirmaciones del consultor. Salen de un diagnóstico sin rama y de la auditoría del consultor, que las leyó en main (83ac57f5) y midió la 2 con un guion suelto. Mídelas tú en el main de la base: CIERTA, FALSA o MATIZ, con evidencia.
>  1. `_PREGUNTA` se aplica con `finditer` sobre el fichero entero, sin re.ASCII, y de un id repetido gana la última línea; `gastar_pregunta` comprueba el estado con ese lector, pero para cambiarlo parte por líneas, toma la PRIMERA que casa y sustituye el literal `estado: ABIERTA` con un espacio, y escribe siempre, sin releer.
>  2. Hay 13 familias de línea que la puerta lee ABIERTAS y `gastar_pregunta` no gasta: estado sin espacio; con dos; con tabulador; con espacio duro; con otros blancos Unicode; pregunta partida tras el id; partida en otros puntos; separadores invisibles de línea; `\r` suelto; id repetido GASTADA y después ABIERTA; id repetido ABIERTA dos veces («a medias»); el literal más adelante en la línea; y las anteriores con CRLF o BOM. En algunas main sí cambia bytes y la puerta sigue leyendo ABIERTA. Mídelas todas con un guion sintético, sin git, en LF, CRLF y BOM.
>  3. `kappa_entre_sesiones` toma las etiquetas de la ronda a O de la b, la negativa de F40g solo mira que la unión no esté vacía, y con etiquetas en una sola ronda abre, gasta y falla después.
>  4. Después de gastar, kappa puede fallar además por un caso de desarrollo en una sola ronda, por una etiqueta de desarrollo mal formada, por duplicados, por el nombre de una ronda o por `vistos.yaml` (estos dos últimos se miran tras calcular).
>  5. El error de `calcular` nombra las unidades caso|sesión que difieren, también de la partición abierta, y sale por stderr.
>  6. `leer_fichero` manda una carpeta desconocida o un fichero suelto a `abrir` con `RESERVADAS[0]`, que es holdout-1; con la ruta de la propia carpeta del holdout da IndexError; y ni `leer_fichero` ni `abrir_caso` tienen llamador en src/ ni en scripts/ (el `leer_fichero` de data/ es otra función).
>  7. PROJECT_STATE.md lleva en Technical Debt «EL FALLBACK DE `leer_fichero` JUZGA UNA CARPETA DESCONOCIDA…» y «`gastar_pregunta` no gasta una pregunta con el estado mal espaciado…», las dos con dueño la rama de F26; el kappa de una sola ronda no tiene línea.
>  8. ADR-0033: el punto 7 de la enmienda del 2026-09-21 dice que lo que no sea el README.md de una partición conocida «pasa por `abrir`, incluida una `4/` que aparezca mañana»; y la del 2026-12-07 acaba con «Lo que esta enmienda NO cierra: `gastar_pregunta`…» y da el arreglo a la rama de F26.
>  9. `test_el_valor_de_una_etiqueta_solo_se_lee_con_los_reservados_excluidos` comprueba por regex qué ficheros de src/ contienen `parsear_etiqueta(` (solo kappa.py) y `etiquetas_de_registros(` (solo paquete.py); no mira `excluir` ni cuántas llamadas hay.
> 10. Desde la línea 120 de test_puerta_holdout.py ningún test de hoy rompe con D2, D3, D4 ni D6. SIN COMPROBAR por el consultor: el tramo 39-119 de ese fichero y los cuerpos de test_kit.py y test_retirados.py. Compruébalo ejecutando los tests con el borrador, y lee las líneas 60 a 75 (no tocan la 117) para ver qué pide el test del repo real a `leer_fichero`.
> 11. PREREGISTRO.md de main declara cero preguntas (mídelo con `preguntas_del_preregistro`), y sus líneas 22-28 no quedan desfasadas con esta rama.
> 0.1 · Inventario, por nombres de fichero y recuentos: llamadores de `gastar_pregunta`, `leer_fichero`, `abrir_caso`, `motivos_de_cierre` y `kappa_entre_sesiones`; documentos que nombran la deuda de `gastar_pregunta`, el fallback de `leer_fichero` o el kappa de una ronda. Lo de rutas protegidas (entre ello docs/runbooks/ERRORES-RECURRENTES.md) va a «Para la orden de cierre».
>
> F1 · `gastar_pregunta` y el id repetido (D2, D3). Un commit, con su make check.
> Tests nuevos que rompen en main por lo que afirman:
>  - un parametrizado con las 13 familias (escritas con write_bytes donde haga falta CR, CRLF o BOM): `gastar_pregunta` lanza y el fichero queda byte a byte igual. En main no lanza.
>  - con una escritura que no prende (simulada), `gastar_pregunta` lanza tras releer. En main no lanza. (Que tras un gasto correcto se lea GASTADA ya lo afirma un test de hoy y no cuenta como nuevo.)
>  - un id repetido cierra la puerta con su motivo aunque la autorización sea válida. En main, sin motivos.
> Los tests de hoy no se debilitan.
>
> F2 · Kappa antes de gastar (D4, D5). Un commit, con su make check.
> Tests nuevos. Como en main estos casos ya dan `KitError` después de gastar, cada uno afirma lo que cambia: que la pregunta sigue ABIERTA, que `abrir` no se llamó, y el mensaje.
>  - la partición con etiqueta en una sola ronda, en los dos sentidos;
>  - un duplicado de un caso de la partición abierta (si `escribir_registro` no admite dos activos del mismo caso, dilo y escribe el registro a mano);
>  - `vistos.yaml` ilegible;
>  - un nombre de ronda inválido, llamando a la función con el nombre malo;
>  - el mensaje «en ninguna de las dos rondas»;
>  - que un fallo posterior a gastar diga que la pregunta se gastó.
> Ningún mensaje de error anterior a `abrir` nombra un caso de la partición: un test lo afirma.
>
> F3 · `leer_fichero` y los documentos (D6, D7, D8). Un commit, con su make check y el trailer `Fuente: ADR-0033`.
> Tests nuevos que rompen en main por lo que afirman:
>  - con la pregunta y la autorización de holdout-1 válidas, una carpeta desconocida no se lee (en main se lee);
>  - con esa misma autorización, un fichero suelto en la raíz y el README.md de la raíz no se leen (en main se leen);
>  - la carpeta del holdout misma se niega con `HoldoutCerradoError` (en main, IndexError);
>  - los README de cada partición siguen leyéndose sin autorización, y un retirado de una partición conocida sigue negado antes de `abrir`.
> La enmienda de ADR-0033 y el recuadro del README de fidelidad. Recuadros de corrección en KAPPA-UNA-PARTICION.md donde un pasaje deje de ser cierto (cita el fallback en una línea de holdout.py que ya no es esa).
>
> COMPROBACIÓN CONTRA MAIN (skill comparar-con-main, clones desechables en D:, que tiene sitio): cada test nuevo falla con el código de main por lo que afirma, no por la firma. Si alguno pasa en main, no es un test de esta rama: reformúlalo o quítalo, y dilo. Salida resumida en el informe.
>
> ENTREGA (skill entregar-rama)
> - Push como fix/puerta-antes-de-f26 y CI de Linux; único fallo aceptado: test_state_check_ok_on_real_repo.
> - Revisor, con la regla de la línea 117 y este alcance: que ninguna forma de línea que la puerta lea ABIERTA pueda leerse dos veces; que ningún camino de kappa gaste sin poder leer por algo que se podía saber antes; que ningún mensaje anterior a `abrir` nombre un caso reservado; que `leer_fichero` no abra nada que no sea de una partición conocida; que ningún test quedó debilitado; que nada de la rama lee material real.
> - Informe docs/validation/PUERTA-ANTES-DE-F26.md: la 0.0 con la tabla de formas medida; el inventario; lo hecho por fase; la tabla de tests con lo que hace main en cada uno; desviaciones; «Lo que no se pudo medir o decidir»; y «Para la orden de cierre» con: las dos líneas de Technical Debt que SALEN (su texto literal y sus bytes); si la de «No existe el comando que mida F26…» o la Next Action G cambian; R5.1 de la hoja de ruta; los textos de rutas protegidas que queden desfasados; y el recuento de tests.
> - Cada commit con tests nuevos sube el recuento de PROJECT_STATE.md, o state check falla.
> - La fila de HOLDOUT de cada día, antes del primer make check: la rama no lee material; solo código, tests sintéticos, los cuatro ficheros del diagnóstico y los tramos de ADR nombrados.
> - El uso del plan al abrir y al entregar: pregúntaselo a Aleks al entregar; si no está, «no medido».
>
> REGLAS DE SIEMPRE
> Estadiar → make check a fichero → leer el log → commit. Nunca --no-verify. Una guardia no se rodea. Nada escribe mientras corre make check.
>
> Termina con: «Rama lista para revisión, NO cerrada.»
