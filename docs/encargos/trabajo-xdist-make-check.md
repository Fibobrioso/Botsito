# Encargo · trabajo/xdist-make-check

Dado por Aleks (consultor) el 2026-12-03. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-12-03): rama nueva trabajo/xdist-make-check. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-xdist-make-check.md. Tramo: «Carril: guardias y deuda» (G.4 de docs/plan/HOJA-DE-RUTA.md: «volver a medir pytest-xdist»). Toca una de infraestructura por el reparto de docs/plan/RUMBO-2026-11.md §6: las dos últimas cerradas (F39x y F39y) fueron de fidelidad. Tag previsto al cerrar: F39z (no lo crees). Este encargo sustituye al que escribí el 2026-12-02 sobre e8d22ea0, que nunca se pegó.
>
> BASE (compruébala con git al abrir): main y origin/main en 51f33d33, commit de estado sobre el merge ed4f45e2, tag stable/F39y-preparacion-sesion-9; CI de main sobre 51f33d33, run 47146842634, success (con un gh run view suelto); ninguna otra rama local ni remota; PROJECT_STATE.md en 23.485 bytes. Si algo no cuadra, PARADA antes del primer commit.
>
> OBJETIVO, en una frase
> Que el paso test de make check corra con pytest-xdist (-n 3, reparto por fichero), si cumple el criterio escrito abajo antes de medir. Nada más.
>
> QUÉ NO CAMBIA
> src/, tests/, knowledge/, scripts/, .claude/, .github/, CLAUDE.md, docs/plan/ (la hoja de ruta va en la orden de cierre), el sello y lo que significa, y el orden de los pasos de make check. No se comparte validacion_del_repo entre workers, no se perfila knowledge validate, no se arregla ningún test intermitente ni el paso de ffmpeg de la CI: lo que dejó el diagnóstico de la noche del 2026-12-03 va a una rama de limpieza posterior, para que la medida de esta rama sea solo la de xdist. Sin ADR.
>
> DE DÓNDE VIENE
> - Diagnóstico sin rama del 2026-12-02 (main e8d22ea0; DIAGNOSTICO-MAKE-CHECK-XDIST.md, en el scratchpad de aquella sesión; fuera del repo, lo cito como contexto y no como dato de esta rama): paso test en serie, 1.425 s en el repo real; en un clon con reparto por fichero, serie 1.473 s, -n 2 795 s, -n 3 710 s (pico 662 MiB) y -n 4 610 s (781 MiB), con 0 cambios por nombre frente a la serie. N = 3 queda decidido aquí y no se cambia sin el consultor.
> - Diagnóstico sin rama de la noche del 2026-12-03 (scratchpad NOCHE-2026-12-03; sin verificar por el consultor): dice que 19 ficheros de tests lanzan git y que solo test_no_unexpected_ignored_paths (tests/contract/test_repository_integrity.py) puede tomar .git/index.lock. Esta rama no lo da por cierto: lo mide (0.0, 16).
> - La base cambió desde aquellas medidas (hoy hay 2266 funciones de test): ninguna cifra de los diagnósticos vale como línea base. Las líneas base se miden en esta rama.
> - En octubre (docs/validation/ENTORNO-CODE.md §1, punto 1) xdist por defecto en make check fue la opción (c), descartada porque con -n auto el pico subía de unos 243 a unos 1.150 MiB; la respuesta del consultor (§2, punto 1) aceptó que no entrara «por ahora» y §6 dejó «volver a medir pytest-xdist». Esta rama es esa medida, con -n 3 y un tope escrito antes.
>
> CONDICIONES DE MEDIDA (decisión de Aleks del 2026-12-03)
> Todas las corridas, las líneas base incluidas, se hacen con Aleks usando la laptop con normalidad y sus aplicaciones abiertas: no se le pide cerrar nada. Antes de cada corrida se apunta la RAM libre. Es la condición real en la que se usa make check, y vale igual para la serie y para xdist.
>
> CRITERIO, ESCRITO ANTES DE MEDIR (no se mueve después de ver una cifra)
> (a) Duración: cada make check con xdist (el total de la línea «DURACION de make check» de make-check.log) ≤ 0,70 × el MENOR total de las líneas base. Líneas base son todos los make check en serie de la rama, con el Makefile de main: el de la apertura, el de la fase 0 si va en commit propio y el de C2. Tienen que ser al menos dos.
> (b) Mismos tests: tres corridas de pytest -n 3 --dist=loadfile con 0 diferencias por nombre (classname::name) y estado frente a la corrida en serie de F1, con los mismos recuentos.
> (c) Memoria: pico ≤ 1.000 MiB en cada una de las tres corridas y en cada make check con xdist (en Windows, suma del árbol de procesos), y ninguna corrida cortada.
> (d) La guarda del holdout salta en cada worker: después de cada corrida con xdist, «uv run pytest -n 3 --dist=each tests/unit/test_guarda_holdout.py» en verde, con los tests del fichero ejecutados una vez por worker (con loadfile caerían todos en uno solo y no probarían nada). Y git status --porcelain --ignored da lo mismo antes y después de cada corrida.
> (e) CI de Linux por fix/xdist-make-check con un solo fallo, el aceptado (test_state_check_ok_on_real_repo, por el nombre fix/). En Linux el pico no se suma (pico_memoria.py mide la RSS del mayor descendiente): la CI no decide (c).
> Si se cumple todo: rama lista para revisión. Si algo falla: PARADA con las cifras; no se ajusta N ni ninguna opción para pasar.
>
> PARADAS (no se relanza para ponerlo en verde)
> - Cualquier test que cambie de nombre o de estado frente a la serie, o que falle en un make check, aunque sea uno conocido como intermitente (test_guardia_falsos_positivos, PROJECT_STATE «Technical Debt») o sensible al reloj (tests/unit/test_estado_sesion.py pide menos de 2 s; test_feedback.py, test_evidence.py, test_audio.py, test_valores.py y test_velas.py llevan tests de hypothesis con el plazo por defecto); un MemoryError de lzma en tests/unit/test_ticks.py (hoja de ruta, G.2); un .git/index.lock; o una ruta demasiado larga de Windows bajo el tmp de un worker. En la PARADA, además del fallo, corre UNA vez en serie solo el fichero que falló («uv run pytest <fichero>») y di qué da: es diagnóstico para mi decisión, no un reintento.
> - Una corrida cortada por el recorte de procesos por memoria (CLAUDE.md, «Trampas medidas»).
> - Una FALSA en la 0.0 que cambie el encargo.
> - Cualquier negativa de la guardia que no proponga ella misma la forma alternativa (docs/runbooks/DECISIONES-DE-PROCESO.md, entrada del 2026-10-21).
> No es PARADA: una CI cancelada por tiempo instalando ffmpeg; se relanza con gh run rerun <run> (docs/runbooks/RITUAL.md) y se dice.
>
> FASE 0 (skill fase-cero y agente auditor-encargo)
> 0.0 · Afirmaciones del consultor. Mide cada una y márcala CIERTA, FALSA o MATIZ con su evidencia antes de hacer nada más. Las de la guardia se miden sin ejecutar el comando: el JSON de la llamada, escrito con Write en el scratchpad, se le pasa a .claude/hooks/guardia.py con «< fichero» (un printf con tubería lo niega la propia guardia).
>  1. La base de arriba, entera.
>  2. Makefile: la receta de test: es «$(MEDIR) test -- pytest»; check: es «desellar contrato lint types contracts test state config knowledge sellar»; .NOTPARALLEL: está y su comentario habla de -j y del sello.
>  3. pyproject.toml: addopts = "-q -ra" y el grupo dev no lleva pytest-xdist; uv.lock no nombra xdist ni execnet; pytest está en 9.1.1 en uv.lock.
>  4. tests/conftest.py tiene dos fixtures de sesión (repo y validacion_del_repo) y pytest_configure instala la guarda del holdout.
>  5. .github/workflows/ci.yml corre uv sync --locked --group dev y make check en ubuntu-latest, con timeout-minutes 20, en main, feature/** y fix/**.
>  6. La guardia deja pasar «uv run pytest -n 3 --dist=loadfile --junitxml=<ruta fuera del repo>» y «uv run pytest -n 3 --dist=each tests/unit/test_guarda_holdout.py», y niega la forma con espacio «uv run pytest -n 3 --dist loadfile»: -n y --junitxml están en PYTEST_CON_VALOR (guardia.py) y --dist no, así que «loadfile» suelto se lee como una ruta. Su mensaje no propone la forma con «=»: por eso este encargo no usa nunca la forma con espacio.
>  7. La guardia deja pasar «uv run python scripts/pico_memoria.py ejecutar -- pytest -n 3 --dist=loadfile --junitxml=<ruta fuera del repo>» y «uv add --group dev pytest-xdist».
>  8. Con el Makefile cambiado en la rama, la guardia no deja a la sesión ejecutar ningún make (skill entregar-rama: sus recetas son código sin revisar).
>  9. scripts/pico_memoria.py: el modo ejecutar imprime solo la línea PICO DE MEMORIA y el código de salida, sin segundos; en Windows apunta la suma de la memoria de todo el árbol de procesos (Job Object) y en Linux la RSS máxima del mayor descendiente; informe imprime UNA línea «DURACION de make check: N s en total; por paso (s): …».
>  10. tests/unit/test_guarda_holdout.py existe y es el único fichero de tests con la marca provoca_holdout.
>  11. Los tests que leen el Makefile no fijan la receta de test: tests/unit/test_memoria.py pide que cada orden de un paso empiece por «$(MEDIR) »; tests/unit/test_sello_make_check.py, que check: empiece por desellar, acabe en sellar y que exista la línea .NOTPARALLEL:; tests/unit/test_contrato_rama.py, que check: lleve contrato. Ningún test lee uv.lock ni la lista de dependencias. La receta nueva los cumple.
>  12. tests/unit/test_contrato_rama.py tiene un test que se salta si no hay contrato.yaml: por eso la corrida en serie de F1 va después de la apertura, sobre el mismo árbol que las de xdist.
>  13. docs/runbooks/DECISIONES-DE-PROCESO.md tiene «## Decisions and Rationale» con formato obligatorio (Problema, Alternativas, Estado: ACTIVE), y las entradas nuevas dicen «Esta entrada NACE AQUI, en `<rama>` (<fecha>)». Ningún test lee ese fichero; knowledge validate sí comprueba los ids que cite.
>  14. Un junit dentro del repo sería un fichero sin seguir y make check no sellaría (scripts/sello_make_check.py, el aviso de ficheros sin seguir y la huella): por eso los junit van fuera del repo.
>  15. CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1 está puesta en esta sesión (mídelo con echo).
>  16. Lo que afirma el diagnóstico de la noche: cuántos ficheros de tests lanzan git sobre el repo real y cuáles pueden tomar .git/index.lock. Cuéntalo tú; si no coincide con «19 y uno solo», MATIZ con tu cifra.
>  17. La RAM total y la libre de la máquina, con un guion de Python en el scratchpad (es la RAM que G.2 de la hoja de ruta dejó a cargo de Aleks; la mides tú).
>  18. Si faster-whisper (grupo asr) está instalado ahora en el entorno: apúntalo, porque F2 lo vuelve a mirar.
>  19. PROJECT_STATE.md pesa 23.485 bytes (tope 25.000 en tests/unit/test_project_state.py).
> Después, la fila de HOLDOUT-EXPOSICIONES del día, estadiada antes del primer make check. Cada día que corra cualquier suite (make check o pytest suelto) lleva su fila que nombre la rama entera: los pytest sueltos leen lo mismo que el paso test (el M1 de marzo en test_visor.py y test_preparar_a35.py, y lo que lee arnes.dias_de_mercado para calentar, marzo y junio; PROJECT_STATE «Technical Debt»), por recuento y sin fechas.
>
> QUIÉN LANZA QUÉ
> - La sesión: pytest suelto, uv add, los make check con el Makefile de main (apertura, fase 0 y C2), git y push.
> - Aleks, con «!» en el cuadro de Claude Code: todo make check desde C3 (Makefile cambiado), incluidos los de la rama durante el cierre. La sesión le da el comando exacto, «make check > make-check.log 2>&1», y espera.
> - Nada corre a la vez que otra cosa: ni dos corridas, ni una corrida con un make check.
> - La línea DURACION y la línea PICO DE MEMORIA de cada make check se copian al informe en cuanto salen, porque el log se sobrescribe.
>
> FASES
> F1 · Línea base, en serie y con el Makefile de main.
>   - C1: la apertura como manda la skill abrir-rama (encargo, contrato, Archivo, fila de HOLDOUT, informe con su cabecera), con make check lanzado por la sesión: primera línea base. La fase 0, en su commit, como manda la skill fase-cero: su make check es otra línea base.
>   - Después de la apertura, con contrato.yaml ya en el árbol, una corrida «uv run python scripts/pico_memoria.py ejecutar -- pytest --junitxml=<fuera del repo>/serie.xml», con sus segundos (los de la última línea de pytest), su pico, la RAM libre antes y los recuentos (passed, skipped, xfailed).
> F2 · xdist instalado, Makefile sin tocar.
>   - «uv add --group dev pytest-xdist»: anota la versión que entra y la de execnet. Vuelve a mirar si faster-whisper sigue instalado; si estaba (0.0, 18) y ya no está, repónlo con la orden del README («uv sync --locked --group dev --group asr») y dilo en el informe.
>   - Tres corridas «uv run python scripts/pico_memoria.py ejecutar -- pytest -n 3 --dist=loadfile --junitxml=<fuera del repo>/n3-<k>.xml», una detrás de otra, cada una con los segundos, el pico, la RAM libre antes y git status --porcelain --ignored antes y después.
>   - Después de cada una, «uv run pytest -n 3 --dist=each tests/unit/test_guarda_holdout.py» (criterio d), con el recuento por worker.
>   - La comparación por nombre y estado con serie.xml, con un guion del scratchpad: al repo van solo los recuentos y la lista de diferencias (esperada vacía), con los ids parametrizados que lleven una fecha solo contados. Ningún junit entra al repo.
>   - Si los junit dejan verlo sin otra corrida, cuántos workers calcularon validacion_del_repo y cuánto tardó: es un dato para la rama de limpieza. Si no sale de ahí, se dice «sin medir»; no se arregla aquí.
>   - C2: pyproject.toml y uv.lock, con make check lanzado por la sesión: línea base, todavía en serie.
> F3 · El Makefile. La receta, literal y sin variable: «$(MEDIR) test -- pytest -n 3 --dist=loadfile». El comentario de .NOTPARALLEL dice además que xdist reparte los tests dentro del paso test, que el sello se sigue escribiendo al final y que en serie se corre con «uv run pytest», sin -n. Nada más en el Makefile.
>   - C3: el Makefile, con make check lanzado por Aleks con «!». Su DURACION y su PICO, contra el criterio.
> F4 · Documentación.
>   - En docs/runbooks/DECISIONES-DE-PROCESO.md, «Decisions and Rationale», una entrada con su formato (Problema; Alternativas: serie, -n 2, -n 4, -n auto y la opción (c) de ENTORNO-CODE.md §1, descartada en octubre, con por qué se vuelve a ella; Estado: ACTIVE), con «Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (<fecha>)», las cifras de esta rama, cómo se corre en serie y el riesgo de index.lock. Sin ids de ADR, evidencia ni feedback que no existan.
>   - Informe docs/validation/XDIST-MAKE-CHECK.md: la 0.0; las condiciones de medida; la tabla de corridas (segundos, pico, RAM libre, recuentos, diferencias); la línea DURACION y la línea PICO de cada make check; el criterio punto por punto con CUMPLE o NO CUMPLE; lo que negó la guardia; las desviaciones; y su estado al final. En docs/validation/anexos/XDIST-MAKE-CHECK/, el resumen de la comparación.
>   - C4, con make check lanzado por Aleks con «!». También cuenta para (a) y (c).
> F5 · Push con «git push origin trabajo/xdist-make-check:refs/heads/fix/xdist-make-check» y CI de Linux (criterio e), con el número de run y la duración del job frente a la del run de main de la base. Revisor (.claude/agents/revisor.md), su informe pegado al final del informe de la rama y sus hallazgos atendidos.
>
> PARA LA ORDEN DE CIERRE (en el informe, sin tocarlo en la rama)
> - Hoja de ruta: G.4, xdist medido y adoptado, o no, con la cifra. G.1, tres notas de guardia para su rama: añadir --dist a PYTEST_CON_VALOR, que el mensaje de la negativa proponga la forma con «=», y que «pico_memoria.py ejecutar --» no analiza los argumentos de pytest; y que la skill cerrar-rama diga quién lanza los make check cuando la rama cambia el Makefile.
> - Propuestas de deuda para PROJECT_STATE, redactadas y con su recuento de bytes, sin escribirlas en la rama: compartir validacion_del_repo entre workers; el historial de git en knowledge validate; los tests sensibles al reloj con la suite en paralelo; la palanca de RUMBO §5 (los tests que leen el M1 de marzo), que esta rama no mide.
> - La fila de ERRORES-RECURRENTES, con las FALSAS de la 0.0.
>
> CONTRATO
> rama: trabajo/xdist-make-check
> riesgo: medio  # cambia el Makefile y las dependencias de desarrollo; no la spec ni el motor
> artefacto: docs/validation/XDIST-MAKE-CHECK.md
> tramo: "Carril: guardias y deuda"
> rutas_permitidas:
>   - contrato.yaml
>   - Makefile
>   - pyproject.toml
>   - uv.lock
>   - docs/encargos/trabajo-xdist-make-check.md
>   - docs/validation/XDIST-MAKE-CHECK.md
>   - docs/validation/anexos/XDIST-MAKE-CHECK/
>   - docs/validation/HOLDOUT-EXPOSICIONES.md
>   - docs/state/HISTORIA.md
>   - PROJECT_STATE.md
>   - docs/runbooks/DECISIONES-DE-PROCESO.md
> rutas_protegidas:
>   - src/
>   - tests/
>   - knowledge/
>   - scripts/
>   - .claude/
>   - .github/
>   - CLAUDE.md
>   - docs/plan/
> comprobaciones:
>   - make check > make-check.log 2>&1
> Si una medida pide otra ruta, PARADA; no se amplía el contrato sin mí. Si la apertura deja PROJECT_STATE por encima del tope, PARADA.
>
> REGLAS DE SIEMPRE
> Estadiar, make check a fichero, leer el exit, «failed» y SELLO, y commitear. Nunca --no-verify, push --force, cherry-pick ni rebase. Ninguna escritura en el repo mientras corre make check. Una guardia no se rodea. Ningún fotograma ni transcripción: esta rama no mira material.
>
> Al terminar: «Rama lista para revisión, NO cerrada.»

## Respuesta del consultor a la PARADA (2026-12-03, criterio (c))

Copiada tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Respuesta del consultor a la PARADA de trabajo/xdist-make-check (2026-12-03, criterio (c)). Cópiala tal cual al final del encargo y en el informe, y aplícala punto por punto (skill fase-cero).
>
> 0. LO QUE ACEPTO
> La fase 0 (0 FALSAS; los MATIZ 9, 11 y 16), las tres desviaciones del informe y lo que negó la guardia. La PARADA es correcta: paraste donde mandaba el criterio.
>
> 1. XDIST CON -n 3: NO CUMPLE, Y ES DEFINITIVO
> El pico de la corrida 1 (1.057 MiB) pasa del tope escrito antes de medir (1.000 MiB). El tope no se mueve después de ver la cifra, y no se corren la 2 ni la 3 con -n 3: el criterio pide cada corrida, así que no cambiarían el veredicto. El informe lo deja como NO CUMPLE, con sus cifras, en el commit del punto 6.
>
> 2. SEGUNDO Y ÚLTIMO INTENTO: -n 2, CON EL MISMO CRITERIO
> Lo decido yo, y esto enmienda el OBJETIVO del encargo y su «N = 3 queda decidido aquí». Declaro lo que ya he visto al decidirlo: la corrida 1 con -n 3 (727 s, 1.057 MiB, 0 diferencias, la guarda en los tres workers) y las cifras del diagnóstico del 2026-12-02 que cita el encargo (-n 2, 795 s en un clon, sin pico apuntado). Cambia el candidato y nada más: (a), (b), (c), (d) y (e) quedan como están escritos, con el tope de 1.000 MiB y el 0,70, leyendo «-n 2» donde (b) y (d) dicen «-n 3». No habrá tercer intento en esta rama: si -n 2 no cumple cualquiera de los cinco, PARADA con las cifras y xdist no entra en make check.
> Las PARADAS del encargo valen igual, con el diagnóstico en serie del fichero que falle.
>
> 3. LÍNEAS BASE
> Cuentan todos los make check en serie de la rama, los que ya hay (1.497 s en C1, 1.526 s en la fase 0 y 1.873 s en C2) y cualquier otro que se lance con el Makefile de main, empezando por el del punto 6. El criterio (a) se compara con el MENOR; hoy el tope sería 0,70 × 1.497 = 1.048 s, y baja si alguno sale más corto. La línea DURACION y la línea PICO de C2 entran en el informe en el commit del punto 6; las de cada make check posterior, en el commit que le siga. Lo que tardó de más C2 queda como «sin explicar, medido con la laptop en uso»; no se investiga aquí.
>
> 4. LAS DOS WHEELS DE grimp EN uv.lock
> Se quedan. Dilo en el informe como desviación, con las líneas del diff de uv.lock que no son de pytest-xdist ni de execnet. La CI de Linux, con uv sync --locked, es la que confirma que el lock es coherente.
>
> 5. LA EXPOSICIÓN SIN FILA DEL DIAGNÓSTICO DEL 2026-12-02, Y LA FILA DE HOY
> Va en esta rama, en una fila nueva de HOLDOUT-EXPOSICIONES.md, dentro de la tabla, con la fecha de HOY en la primera columna y la rama entera, sin editar ninguna fila anterior. Dos apartados:
> (1) «Escrita tarde para el 2026-12-02, desviación de ADR-0021 §4». La fila de las 01:27 del 2026-12-03 declara el diagnóstico de la noche (de 00:35 a 01:23), no este.
> - Qué declarar: lo que diga DIAGNOSTICO-MAKE-CHECK-XDIST.md si sigue en el scratchpad de aquella sesión: qué corrió en el repo real y qué en un clon, cuántas veces, y si el clon tenía data/. Léelo y decláralo por recuento, sin fechas.
> - Si el informe ya no está: declara lo que yo cité de él el 2026-12-02 y que no lo tienes a la vista: el paso test en serie, una vez, en el repo real (1.425 s), y corridas en serie y con -n 2, -n 3 y -n 4 en un clon. En el repo real, el paso test lee lo mismo que cualquier make check: el M1 de marzo en test_visor.py y test_preparar_a35.py, y el calentamiento de marzo y junio.
> - Quién: la sesión de Claude Code de aquel día, con el encargo de diagnóstico del consultor. No quema ninguna partición: solo velas para calentar.
> (2) Lo que corre hoy por esta respuesta, si la fila de hoy de la rama no lo nombra ya: el make check del punto 6, las tres corridas con -n 2, las tres comprobaciones de la guarda y los make check de C3 y C4, por recuento (marzo y junio, como velas para calentar).
> Si algo de esto pasa de la medianoche, antes de cualquier corrida o make check del día nuevo va su fila con esa fecha y la rama entera: los pytest sueltos no los vigila ninguna guardia, así que depende de ti.
> Es un error mío y va a la fila de ERRORES-RECURRENTES del cierre: encargué un diagnóstico sin rama que corre la suite y no pedí su fila del día. Lección: un diagnóstico sin rama que corra tests o el motor nombra en su propio encargo la fila de HOLDOUT que deja y la rama que la escribe.
>
> 6. EL COMMIT DE ESTA RESPUESTA
> Antes de correr nada: esta respuesta al final del encargo y en el informe, el NO CUMPLE de -n 3 del punto 1, la línea de C2, la desviación de grimp y la fila del punto 5, estadiados, con make check lanzado por la sesión (el Makefile sigue siendo el de main).
>
> 7. F2b · LAS TRES CORRIDAS CON -n 2 (Makefile sin tocar)
> - Antes de empezar, comprueba que serie.xml sigue fuera del repo, donde lo dejó F1. Si no está, PARADA.
> - Tres corridas «uv run python scripts/pico_memoria.py ejecutar -- pytest -n 2 --dist=loadfile --junitxml=<fuera del repo>/n2-<k>.xml», una detrás de otra, cada una con los segundos, el pico, la RAM libre antes y git status --porcelain --ignored antes y después. Con la laptop en uso normal, como todo.
> - Después de cada una, «uv run pytest -n 2 --dist=each tests/unit/test_guarda_holdout.py -v -p no:cacheprovider» (la forma que ya usaste; esperado, 36 = 18 × 2).
> - La comparación de cada una con serie.xml, por nombre y estado. La serie de F1 sigue valiendo: desde entonces la rama solo ha cambiado pyproject.toml, uv.lock y documentos, y la corrida 1 con -n 3, ya con xdist instalado, dio los mismos recuentos y 0 diferencias; dilo así en el informe.
> - Si una corrida no cumple (b), (c) o (d), PARADA en esa corrida, sin correr las siguientes.
> - Si la guardia negara alguna de estas formas con -n 2, PARADA.
>
> 8. SI LAS TRES CUMPLEN: F3, F4 Y F5 DEL ENCARGO, CON -n 2
> - F3: la receta, literal y sin variable: «$(MEDIR) test -- pytest -n 2 --dist=loadfile», y el comentario de .NOTPARALLEL como dice el encargo. C3 con make check lanzado por Aleks con «!».
> - F4: la entrada de DECISIONES-DE-PROCESO.md dice que N = 2 se eligió después de ver fallar -n 3 por el tope de memoria (1.057 MiB) y conociendo los 795 s del diagnóstico; las cifras de -n 4 y de -n auto se citan como del diagnóstico del 2026-12-02 y de ENTORNO-CODE.md, no como de esta rama. El informe lleva los dos intentos, cada uno con su tabla y su veredicto. C4, también lanzado por Aleks con «!».
> - F5, igual que en el encargo.
> - (a) y (c) se miran en cada make check con xdist (C3, C4 y los que haya).
>
> 9. PARA LA ORDEN DE CIERRE (añade a la sección del informe, sin tocarlo en la rama)
> - Lo que encontró tu auditor: la frase de G.2 sobre la RAM cambia junto a la de G.4; G.4 no se cierra con esta rama, solo su parte de xdist; X-05 de AUDITORIA-PROFUNDA-2026-11.md queda contestada con las cifras de esta rama (se cita, no se edita); la propuesta de deuda del M1 de marzo amplía la línea que ya existe.
> - El resumen del diagnóstico de la noche que me llegó decía 19 ficheros que lanzan git; son 42 (0.0, 16, y la propia fila de las 01:27 del 2026-12-03): la rama de limpieza parte de 42.
> - Mis dos imprecisiones que señaló tu auditor (RUMBO §6 sin su enmienda del 2026-11-24, y la regla del 2026-10-21 sin «o el clasificador»), a la fila de ERRORES-RECURRENTES.
>
> Al terminar: «Rama lista para revisión, NO cerrada», o PARADA con las cifras.

## Respuesta del consultor a la PARADA 2 (2026-12-03, criterio (a))

Copiada tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Respuesta del consultor a la PARADA 2 de trabajo/xdist-make-check (2026-12-03, criterio (a)). Cópiala tal cual al final del encargo y en el informe, y aplícala punto por punto (skill fase-cero).
>
> 0. LO QUE ACEPTO
> La PARADA 2 es correcta, y tu recomendación también. El aviso del mensaje de 628a97c9 sobre su estado «Rama lista para revisión», escrito antes de ver la cifra, queda aceptado: lo corrige el commit del punto 2.
>
> 1. XDIST CON -n 2: NO CUMPLE (a), Y NO ENTRA EN make check
> C3 cumple (989 s) y C4 no (1.220 s, tope 1.048 s); el criterio pide cada make check. Como escribí en la respuesta a la PARADA 1, no hay tercer intento en esta rama y el criterio no se mueve después de ver las cifras. Los dos intentos quedan en el informe con su veredicto por criterio: -n 3, NO CUMPLE (c); -n 2, NO CUMPLE (a), y cumple (b), (c), (d) y (e).
>
> 2. EL COMMIT QUE DEVUELVE EL MAKEFILE
> - El Makefile vuelve a ser el de main, byte a byte: «git diff main -- Makefile» tiene que salir vacío. Compruébalo antes de estadiar.
> - pytest-xdist y execnet se quedan en el grupo dev (pyproject.toml y uv.lock no se tocan): la suite se puede correr a mano con «uv run pytest -n 2 --dist=loadfile».
> - La entrada de DECISIONES-DE-PROCESO.md se reescribe como la decisión que queda: xdist NO se adopta en make check; se queda en dev para correr a mano. Con su formato (Problema; Alternativas: serie, -n 2 y -n 3 con las cifras de esta rama, y -n 4 y -n auto citadas como del diagnóstico del 2026-12-02 y de ENTORNO-CODE.md; Estado: ACTIVE), el veredicto de cada intento y la frase «Esta entrada NACE AQUI, en `trabajo/xdist-make-check` (2026-12-03)». Sin ids que no existan.
> - El informe: la PARADA 2 y esta respuesta; la tabla final de los dos intentos; el Estado corregido; y, como observaciones que no son criterio, la RAM libre de cada make check (C4 con 802 MiB), el paso test de C3 y de C4, y la duración del job de la CI con xdist frente a la del run de main de la base.
> - Quién lanza el make check de este commit: con el Makefile igual al de main, la sesión. Mídelo antes con el JSON de la guardia; si aun así lo niega, lo lanza Aleks con «!» y se dice en el informe. Es un make check en serie: su línea DURACION y su línea PICO se apuntan como una línea base más, en el commit siguiente o en el del revisor.
>
> 3. F5 OTRA VEZ, SOBRE LA PUNTA
> Push con «git push origin trabajo/xdist-make-check:refs/heads/fix/xdist-make-check», CI de Linux con un solo fallo, el aceptado, y su número de run. Revisor (.claude/agents/revisor.md) sobre la rama entera, con su informe pegado al final y sus hallazgos atendidos. Si algo pasa de la medianoche, la fila de HOLDOUT del día nuevo, con la rama entera, antes de cualquier corrida o make check.
>
> 4. PARA LA ORDEN DE CIERRE (añade a la sección del informe, sin tocarlo en la rama)
> - Hoja de ruta: G.4 y G.2, xdist medido y NO adoptado, con las cifras de los dos intentos; queda instalado en dev.
> - Error del consultor, para la fila de ERRORES-RECURRENTES: el criterio (a) comparaba cada make check con xdist, con la carga que tuviera la laptop en ese momento, contra la línea base MÁS CORTA del día; en serie hubo una de 1.873 s por carga, así que la comparación no era pareja. Lección: un criterio de duración medido en una máquina en uso se escribe por parejas (la serie y el candidato seguidos, en las mismas condiciones) o con la carga acotada.
> - Propuesta para la rama de limpieza, que solo se hace si Aleks lo decide, declarando lo ya visto en esta rama: volver a medir -n 2 por parejas, con el criterio escrito antes.
> - Deuda propuesta para PROJECT_STATE, con su recuento de bytes: «pytest-xdist está en dev y no en make check (XDIST-MAKE-CHECK.md)».
>
> Al terminar: «Rama lista para revisión, NO cerrada.»
