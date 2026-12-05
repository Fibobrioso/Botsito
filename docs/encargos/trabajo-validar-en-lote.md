# Encargo · trabajo/validar-en-lote

Dado por Aleks (consultor) el 2026-12-04. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-12-04): rama nueva trabajo/validar-en-lote. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-validar-en-lote.md. Tramo: «Carril: guardias y deuda» (el título de la hoja de ruta, el mismo de trabajo/xdist-make-check). Tag previsto al cerrar: F40b (no lo crees).
>
> Es una EXCEPCIÓN al reparto de docs/plan/RUMBO-2026-11.md §6 (dos ramas de fidelidad por cada una de infraestructura, con su enmienda del 2026-11-24): va una rama de infraestructura detrás de trabajo/f17-corrida-historial sin que hayan pasado dos de fidelidad, por decisión de Aleks del 2026-12-03, mientras la fidelidad espera a R4.7. Llévala a «Para la orden de cierre».
>
> Va de noche y sin nadie mirando: las decisiones van por adelantado y solo paras en las PARADAS de abajo. Nunca cierras.
>
> BASE (compruébala con git al abrir): main en el commit de estado del cierre de trabajo/f17-corrida-historial, con el tag stable/F40a-f17-corrida-historial sobre su merge y la CI de main en verde; ninguna otra rama local ni remota. Los sha los da el informe final de ese cierre: apúntalos. Si F40a no está cerrada así, no abras y dilo.
>
> CONTRATO: riesgo medio (cambia código y tests; no toca spec ni motor). rutas_permitidas: src/botsito/comun/historial.py, tests/contract/test_historial_en_lote.py, tests/contract/historial_real.py, docs/validation/VALIDAR-EN-LOTE.md y sus anexos, el encargo, HOLDOUT-EXPOSICIONES.md, HISTORIA.md y PROJECT_STATE.md. rutas_protegidas: todo lo de «QUÉ NO CAMBIA».
>
> OBJETIVO, en una frase
> Que modificaciones_en_historial (src/botsito/comun/historial.py), la función que sostiene la inmutabilidad de la evidencia, el feedback, los manifiestos, las transcripciones y los fotogramas, pida a git en lote en vez de cuatro procesos por fichero, dando EXACTAMENTE los mismos hallazgos, y medir cuánto acorta el make check.
>
> DE DÓNDE VIENE
> - Technical Debt de PROJECT_STATE.md, la línea que empieza por «`knowledge validate` recorre el historial de git en cada llamada» (XDIST-MAKE-CHECK.md). El último make check desglosado da 129 s al paso knowledge y 1.399 s al paso test, de 1.532 s.
> - Dos diagnósticos sin rama del 2026-12-04, de solo lectura, cuyo resultado está fuera del repo, en C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-04\PASADA-2\P-C.md: la cuenta de procesos (unos 4.250 por validación y unos 16.900 por make check, por fórmula, sin medir), un parche propuesto (§3) y un test de equivalencia (§4), escritos enteros y sin aplicar. Léelo entero antes de la fase 0. Es una PROPUESTA sin verificar, escrita sin ejecutar el proyecto (solo git de lectura): es el punto de partida, no la solución. Cada decisión de su §3.1 la compruebas tú, y lo que no se sostenga lo cambias y lo dices. Su test usa una variable de entorno que aquí no vale (ver F3). Si no puedes leer ese fichero, PARADA.
>
> QUÉ NO CAMBIA
> - Ningún hallazgo: ni los tres textos («borrado o renombrado: », «modificado desde <7>: », «modificado en el arbol de trabajo: »), ni su orden, ni el None de «no evaluable» (sin git, clon superficial, proyecto anidado).
> - La firma pública de modificaciones_en_historial y quién la llama. src/botsito/validation/ no se toca, ni knowledge.py, ni cli.py.
> - Los hooks: scripts/git-hooks/ sigue como está.
> - Los tests que ya existen: los cinco de historial de tests/contract/ (evidence, feedback, data_manifest, transcripcion y fotogramas) y tests/unit/test_historial_sin_git.py pasan SIN EDITARLOS. En tests/ esta rama solo añade.
> - pyproject.toml, Makefile, .claude/, .github/, scripts/, knowledge/, docs/plan/, CLAUDE.md, los runbooks y los informes cerrados (HISTORIAL-SIN-GIT.md no se edita). Sin ADR: no cambia ninguna regla. No se toca MetaTrader ni data\f17\.
> - Fuera de alcance, para otra rama: las otras lecturas de git de la validación (libros, retirados, meses reservados, anclas), la validación que test_citas_supersedidas.py lanza por su cuenta, los tests que calientan con meses reservados, xdist, el sello y el paquete de limpieza (el test intermitente, ffmpeg, los README, HANDOFF, la guardia).
>
> EL CRITERIO, ESCRITO ANTES DE MEDIR (no se mueve después de ver una cifra)
> (a) Equivalencia sobre el historial real, en esta máquina: para los cinco directorios protegidos, la función de antes y el lote devuelven la misma lista, elemento a elemento. Una sola diferencia es PARADA.
> (b) Los tests que ya existen pasan sin editarlos.
> (c) Los sintéticos: cada caso se afirma dos veces, que la referencia y el lote coinciden y que el hallazgo es el esperado. El hallazgo esperado de cada caso se fija en F1 con la función de hoy, antes de que exista el lote.
> (d) Mutación: tres roturas hechas a propósito en el lote, cada una pone en rojo al menos un test.
> (e) Tiempo: en tres rondas seguidas, la referencia y después el lote sobre los cinco directorios, el lote tarda como mucho la mitad que la referencia en las tres. Si no llega, no se ajusta nada: PARADA con las cifras.
> (f) Procesos por directorio en el historial real: 7 si ningún fichero cae al camino fichero a fichero, y como mucho 12. Cuántos ficheros caen, y cuáles por su clase (no por contenido), se informa. Más de 12 es PARADA.
> Se informan y no son puerta: la duración del paso knowledge y del paso test y la del make check entero, antes y después, y el PICO DE MEMORIA.
>
> PARADAS (no se relanza, no se ajusta y no se edita un test para pasar)
> - Una FALSA en la 0.0 que cambie el encargo, o no poder leer P-C.md.
> - Una diferencia entre la referencia y el lote, en el historial real o en un sintético, que no sea un defecto evidente del lote que arreglas y cuentas.
> - Que un test que ya existe necesite un cambio.
> - El criterio (e) o el (f) sin cumplir.
> - Un test intermitente: uno que pase y falle sin cambiar el código.
> - Una negativa de la guardia o del clasificador, salvo que la propia guardia proponga la forma alternativa: esa se sigue y se declara en el informe (docs/runbooks/DECISIONES-DE-PROCESO.md, regla del 2026-10-21). Una guardia no se rodea.
> No es PARADA: que la función de hoy dé, en algún sintético, un resultado que te parezca indebido. No se corrige el comportamiento vigente en esta rama: el lote lo reproduce, lo apuntas para el consultor en «Lo que no se pudo medir o decidir» y sigues.
> No hay PARADA de fase 0 ni PARADA final si todo sale limpio: la rama sigue hasta «Rama lista para revisión, NO cerrada.».
>
> FASE 0 (skill fase-cero y agente auditor-encargo)
> 0.0 · Afirmaciones del consultor. Mide cada una y márcala CIERTA, FALSA o MATIZ con su evidencia antes de nada más.
>  1. La base de arriba.
>  2. modificaciones_en_historial lanza, por cada fichero protegido rastreado e intacto, cuatro procesos (un git log, dos rev-parse por _blob y un hash-object), más cuatro fijos por directorio (dos de historial_evaluable, un log y un ls-files).
>  3. En src/ solo la llama Historial.modificaciones (src/botsito/validation/knowledge.py), cinco veces por validación; scripts/ no la llama; ningún test parchea _git ni cuenta procesos ni enumera las funciones públicas de comun/historial.py.
>  4. Los protegidos son 1.030 con los cuatro manifiestos de F17 ya en main (753, 204, 20, 30 y 23): cuéntalos con git ls-files.
>  5. En un make check la validación entera sobre el repo real corre tres veces: el paso knowledge, la fixture de sesión validacion_del_repo de tests/conftest.py y tests/unit/test_citas_supersedidas.py, que no la comparte; y cinco tests de tests/contract/ llaman a la función sobre el repo real por su cuenta.
>  6. El hook pre-commit no usa ninguna función de comun/historial.py: comprueba lo estadiado con git diff --cached y awk. modificaciones_preparadas solo la llaman los tests.
>  7. tests/unit/test_historial_sin_git.py prohíbe importar en validation/ las funciones de comun.historial fuera de la clase Historial; las constantes sí se importan fuera.
>  8. La CI clona con fetch-depth: 0; un clon superficial da «no evaluable».
>  9. El repo lleva .gitattributes con «* text=auto eol=lf». Mide el core.autocrlf de esta máquina (sistema y local); si la guardia niega la consulta, apúntalo y sigue.
>  10. En los cinco directorios no hay hoy ninguna ruta rastreada con espacios ni caracteres no ASCII.
>  11. La hoja de ruta, en «Carril: guardias y deuda», no tiene ninguna entrada que nombre este arreglo (si la tiene, dila: va a la orden de cierre).
>  12. La guardia (.claude/hooks/guardia.py, NOMBRES_DE_ENTORNO) solo admite una lista cerrada de variables de entorno delante de un comando, y BOTSITO_EQUIVALENCIA_REAL no está: por eso los tests largos NO se activan con una variable. Mide que la guardia deja «uv run pytest tests/contract/historial_real.py -s» y que pytest recoge ese fichero cuando se le pasa por su ruta y no lo recoge en la corrida normal (no empieza por test_).
>  13. Qué hace «git log -m» con la simplificación de historia en el git de esta máquina: en un repo temporal con una rama descartada por merge -s ours que añadió un fichero, compara «git log -- <ruta>» con «git log -m -- <ruta>». P-C supone que sin --full-history el log ve un subconjunto; puede no ser cierto con -m. Apunta lo que dé: decide lo que afirma ese sintético.
> Después: la fila de HOLDOUT-EXPOSICIONES del día, estadiada antes del primer make check, con la hora escrita al final mirando el reloj. Declara, por recuento y sin fechas, lo que calienta cada make check y que esta rama ejecuta además tests sueltos y las funciones de historial sobre el repo real, que leen lo mismo que el paso knowledge de cada make check y no imprimen contenido. La noche cruza de día: la fila del 2026-12-05 va antes del primer make check de ese día.
> Y la línea base, del make-check.log de la apertura: la duración del paso knowledge, la del paso test, la total y el PICO DE MEMORIA. La fase 0, en su commit.
>
> FASES
> F1 · La referencia y los tests, antes que el lote. Un commit que no cambia ningún comportamiento: el cuerpo actual pasa a modificaciones_en_historial_por_fichero (la referencia, que se queda en el código como red) y la función pública la llama. Con él entra tests/contract/test_historial_en_lote.py con los sintéticos, cada uno afirmando el hallazgo que da la función de hoy: sin cambios; los no protegidos (README y los _*.yaml); modificar; modificar y volver al contenido original; borrar; renombrar; modificar solo en el árbol de trabajo; un merge que trae el protegido y otro que lo cambia en una rama; una edición y un alta escondidas en un merge; alta doble, en la historia lineal y en dos ramas, con los dos órdenes de padres; el merge -s ours de 0.0.13; añadir y retocar en el mismo commit y en el siguiente; un fichero en el índice que aún no está en HEAD; fechas de committer desordenadas; clon superficial; sin git; proyecto anidado en otro repo; CRLF en el árbol de trabajo en los tres modos de P-C; una ruta con espacio y acento; una ruta que git entrecomilla, si NTFS deja montarla; muchas rutas (que no dependa del límite de la línea de comandos de Windows); y los otros cuatro directorios. Si algún caso no se puede montar, dilo y por qué.
> F2 · El lote. La función pública pide a git en lote y cae a la referencia, entera o fichero a fichero, en cuanto algo no es inequívoco. Las rutas viajan por la entrada estándar en bytes, no por la línea de comandos. Los sintéticos de F1 afirman ahora, además, que el lote coincide con la referencia. Y entran los tests de cada caída a la referencia, forzada con monkeypatch: ls-tree que falla; cat-file que devuelve otro número de líneas; hash-object --stdin-paths que falla a medias; y el blob de origen ausente. Comprueba una por una las decisiones de P-C §3.1 y sus dudas de §3.2 y §5.
> F3 · El historial real, sin variable de entorno. Los tests largos van en tests/contract/historial_real.py, que la corrida normal no recoge, y se lanzan por su ruta con -s: la equivalencia de los cinco directorios (criterio a) y los procesos por directorio (criterio f). Si pytest no lo recoge por ruta o un test del árbol prohíbe ese nombre, PARADA: no añadas un marcador ni toques pyproject.toml. Y, en test_historial_en_lote.py y para siempre, la equivalencia de los tres directorios pequeños (manifiestos, transcripciones y fotogramas: unos 325 procesos por make check), para que el lote siga comparado con la referencia cada vez.
> F4 · Mutación, en un clon desechable con git worktree (CLAUDE.md, «Ensayos aislados»; skill comparar-con-main), nunca en el árbol de la rama. Tres roturas del lote: que no compare el blob de HEAD con el del primer commit; que no hashee el árbol de trabajo; y que acepte un fichero con más de un alta propia en vez de mandarlo al camino fichero a fichero. Apunta qué tests se ponen en rojo con cada una. Si alguna no rompe nada, falta un test: escríbelo en la rama y vuelve a probar. Si tras un intento sigue sin romper, apúntalo como hueco para el consultor y sigue.
> F5 · El tiempo. En historial_real.py, un test que cronometra en tres rondas seguidas la referencia y después el lote sobre los cinco directorios y lo imprime (se lanza con -s): es la medida del criterio (e), por parejas y en la misma máquina con su uso normal. Copia las nueve cifras al informe. Y un make check completo al final: sus duraciones por paso frente a la línea base de la fase 0.
> F6 · Entrega. Push como fix/validar-en-lote y la CI de Linux, con un solo fallo aceptado (test_state_check_ok_on_real_repo, por el nombre fix/); una sola consulta suelta por run y dame los números. Espera a que termine antes de lanzar el revisor (agente revisor), con este alcance además del suyo: que en ningún camino el lote pueda devolver MENOS hallazgos que la referencia; que cada caída a la referencia tenga su test; que el diff de tests/ solo añada; que validation/ no gane ningún import; que nada dependa de la codificación o del fin de línea de Windows sin su test; que mypy y el contrato de literales pasen sin excepciones nuevas; y que el informe no dé por medida ninguna cifra de los diagnósticos. Pega su informe y lo que hiciste con cada hallazgo.
>
> INFORME
> docs/validation/VALIDAR-EN-LOTE.md: la base, la 0.0, el auditor, la línea base, cada fase con lo medido, el criterio punto por punto con su resultado, las tres mutaciones, las desviaciones respecto a P-C y por qué, lo que no se pudo medir o decidir, «Para la orden de cierre» con sus bytes (la línea de Technical Debt que sale de PROJECT_STATE.md, la excepción a RUMBO §6 y lo que haya de la hoja de ruta) y el estado al final. El uso del plan al abrir y al entregar es un dato de Aleks: 78 % semanal a las 19:52 del 2026-12-04, antes del cierre de F40a; si no está para decirlo, «pendiente de Aleks». Cada día con make check lleva su fila de HOLDOUT que nombre la rama.
>
> Termina con: «Rama lista para revisión, NO cerrada.»
