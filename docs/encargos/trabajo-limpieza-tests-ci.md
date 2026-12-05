# Encargo · trabajo/limpieza-tests-ci

Dado por Aleks (consultor) el 2026-12-05. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-12-05): rama nueva trabajo/limpieza-tests-ci. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-limpieza-tests-ci.md. Tramo: «Carril: guardias y deuda». Tag previsto al cerrar: F40c (no lo crees).
>
> Es otra rama de infraestructura seguida (la tercera con trabajo/xdist-make-check y trabajo/validar-en-lote, con trabajo/f17-corrida-historial entre medias): excepción al reparto de docs/plan/RUMBO-2026-11.md §6 (que la enmienda del 2026-11-24, escrita bajo §4, dejó supeditado a ADR-0098 y ADR-0099), por decisión de Aleks del 2026-12-05, mientras la fidelidad espera al ADR de la salida C y al backtest de julio de 2024, que llega en días. Si ese material llega con esta rama abierta, no se toca: esta rama se termina primero. Llévalo a «Para la orden de cierre».
>
> Las decisiones van por adelantado y solo paras en las PARADAS de abajo. Nunca cierras.
>
> BASE (compruébala con git al abrir): main y origin/main en a32f9477, commit de estado sobre el merge a39c4396, tag stable/F40b-validar-en-lote; CI de main sobre a32f9477, run 47532587467, success (con un gh run view suelto); ninguna otra rama local ni remota; PROJECT_STATE.md en 24.016 bytes. Si algo no cuadra, PARADA antes del primer commit.
>
> CONTRATO: riesgo medio. rutas_permitidas: tests/unit/test_guardia_falsos_positivos.py, tests/unit/test_estado_sesion.py, tests/conftest.py, tests/unit/test_ci_workflow.py (nuevo), tests/unit/test_hypothesis_perfil.py (nuevo), tests/README.md, .github/workflows/ci.yml, docs/runbooks/RITUAL.md, docs/runbooks/F17-HISTORIAL.md, README.md, mql5/README.md, docs/HANDOFF.md, data/manifests/README.md, CLAUDE.md (solo la línea que presenta HANDOFF), docs/plan/MASTER_PLAN.md (solo la línea que manda actualizar HANDOFF), src/botsito/comun/historial.py (solo el docstring de modificaciones_preparadas), el informe y sus anexos, el encargo, HOLDOUT-EXPOSICIONES.md, HISTORIA.md y PROJECT_STATE.md. Protegido todo lo demás.
>
> OBJETIVO, en una frase
> Pagar un paquete de deuda pequeña ya inventariada (un test intermitente, el paso de ffmpeg de la CI y qué hacer con una CI colgada, los tests sensibles al reloj y los README y HANDOFF desfasados), cada arreglo con su test, sin tocar el motor, la spec, la guardia ni ninguna regla del holdout.
>
> DE DÓNDE VIENE
> - Technical Debt de PROJECT_STATE.md: «test_guardia_falsos_positivos falla a veces por el nombre aleatorio de una carpeta temporal» y «La CI de Linux se cuelga a veces instalando ffmpeg». El 2026-12-03 la CI de main se colgó 22 minutos sin registrar pasos. RITUAL.md ya dice, para la CI de fix/, que un run cancelado por tiempo instalando ffmpeg no es un resultado y se relanza; no dice nada de la CI de main ni de cancelar antes de que venza el límite del job.
> - Dos documentos de diagnóstico sin rama, fuera del repo, que son la PROPUESTA de partida y hay que leer enteros antes de la fase 0: C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-04\PASADA-2\P-G.md (cada punto con su parche y su test, sin aplicar) y C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-05\2-VERIFICACION-LIMPIEZA.md (su verificación afirmación por afirmación, con lo que es falso y lo que hay que rehacer). Donde los dos discrepen, manda el segundo; donde el repo de hoy discrepe de los dos, manda el repo. Ningún parche se aplica a ciegas ni se da por medida ninguna de sus cifras. Si no puedes leerlos, PARADA.
> - Los cierres de trabajo/f17-corrida-historial y trabajo/validar-en-lote dejaron cuatro retoques de documentación para esta rama (punto E).
>
> QUÉ ENTRA (las letras son las de P-G)
> A · El test intermitente (P-G a). Primero demuestra el mecanismo sin azar: con un nombre temporal forzado que contenga el fragmento sensible, el test falla; apunta cuál es el fragmento y qué regla de la guardia lo caza. Después el arreglo de P-G (un nombre sin azar) con las correcciones de la verificación, y el test que lo sujeta. Si NO consigues reproducir el fallo forzando el nombre, aplica el arreglo igualmente, dilo, y la línea de deuda no sale: se reescribe (punto F).
> B · La CI (P-G b.2, b.3 y b.6). En .github/workflows/ci.yml, el paso de ffmpeg con límite de tiempo y reintentos, de forma que un apt colgado no deje el job veinte minutos parado ni un dpkg a medias rompa el reintento; el test nuevo que lee el workflow y fija ese límite; y en RITUAL.md, tras el paso de la CI de main, un párrafo en prosa: qué hacer si un run lleva más de diez minutos sin registrar ningún paso (cancelarlo y relanzarlo, una consulta suelta cada vez, y decirlo en el informe). Tiene que casar con el pasaje que ya habla del cuelgue en la CI de fix/, sin repetirlo ni contradecirlo. Un run que no registra ningún paso puede ser un runner que no arrancó, y eso no lo arregla el límite del paso: lo cubre solo este párrafo, y el informe lo dice así. Mide antes si la guardia deja «gh run cancel <run>» y «gh run rerun <run>» sueltos; lo que niegue lo lanza Aleks con «!», y el párrafo lo dice así. Dos tests leen RITUAL.md (tests/unit/test_push_atomico.py, los git push dentro de bloques de código, y tests/unit/test_hooks_utf8.py): léelos antes de escribir, y el párrafo va en prosa, sin bloque de código.
> C · El reloj (P-G c.1 y c.2). En tests/unit/test_estado_sesion.py el tope pasa de 2 a 5 segundos (decisión del consultor: el hook real tiene 10), con un test que lea el timeout del hook en .claude/settings.json y compruebe que el tope del test es menor. Y en tests/conftest.py, un perfil de hypothesis sin plazo por ejemplo, registrado y cargado para toda la suite, con el test que lo fija en tests/unit/test_hypothesis_perfil.py. Dilo en el informe: afecta a todos los tests de hypothesis, no solo a los cinco que fallaban con la laptop cargada.
> D · Los documentos desfasados (P-G d.1, d.2 y d.3 opción 1). README.md y mql5/README.md, reescritos con lo que es cierto hoy; la lista de comandos de la CLI se regenera en la rama desde cli.py, no se copia del borrador. docs/HANDOFF.md se CONGELA, no se borra: cabecera de archivo y los tres pasajes falsos corregidos, conservando lo que exige tests/contract/test_registro_accessors.py. Y, en el mismo commit, la línea de CLAUDE.md que lo presenta como «contexto humano de la ultima sesion» y la de MASTER_PLAN.md que manda actualizarlo en cada rama, para que digan lo que es. Nada más de CLAUDE.md ni de docs/plan/. Se quedan como están, a propósito, las otras menciones de HANDOFF: el mensaje de state check en src/botsito/cli.py, el docstring de test_registro_accessors.py y el registro de cambios de MASTER_PLAN.md.
> E · Cuatro retoques que dejaron los dos cierres anteriores:
>  1. data/manifests/README.md dice que el manifiesto de F17 «se escribe a mano con sha256sum»; trabajo/f17-corrida-historial lo preparó con un guion revisado (su anexo manifiesto_f17.md). Que diga las dos vías y que el guion se revisa antes de usarlo. Solo el pasaje del historial de F17: la misma frase aparece para otros dos manifiestos y ahí sigue siendo cierta.
>  2. tests/README.md dice que make check lo ejecuta todo; tests/contract/historial_real.py queda fuera a propósito. Una línea que lo nombre y diga cómo se lanza.
>  3. El docstring de modificaciones_preparadas dice «para el hook pre-commit» y el hook no la usa. Solo el docstring.
>  4. docs/runbooks/F17-HISTORIAL.md no avisa del ajuste «Max bars in chart» de MetaTrader (Unlimited y reiniciar el terminal antes de exportar) ni de que la ventana de entradas trae fechas por defecto que hay que cambiar. Añade los dos avisos en «Cada vez: ejecutarlo».
> F · La deuda (P-G f, con las cifras de hoy, no las suyas). Salen de PROJECT_STATE.md, cada una con su bloque en HISTORIA como manda docs/state/README.md (texto literal, condición y evidencia): la del test intermitente, si A reprodujo el mecanismo; y la de ffmpeg, pagada por el límite del paso y su test (los dos runs de F6 son comprobación, no la condición: un cuelgue raro no se demuestra ausente con dos runs). La línea del exportador de F17 mide 196 bytes, así que la condición ACORTADA no le aplica, y una línea que se queda no se reescribe. Decisión del consultor del 2026-12-05: sale entera a HISTORIA como PAGADA en lo del runbook, con E.4 de evidencia, y entra una línea nueva solo con lo que sigue debiéndose (el exportador pide la M1 con CopyRates una vez, sin reintento ni error en el control). Propón su texto. Todo esto es «Para la orden de cierre», con sus bytes: no lo toques en la rama.
>
> QUÉ NO ENTRA
> - La guardia: .claude/ no se toca. Las tres notas de G.1 de la hoja de ruta (P-G e.1, e.2 y e.3) van a su propia rama.
> - Los tests que calientan con meses reservados (P-B): rama propia.
> - src/ salvo ese docstring; tests que ya existen salvo los dos que el arreglo corrige; scripts/, tools/, mql5/ salvo su README, knowledge/, Makefile, pyproject.toml, docs/plan/ salvo esa línea, los informes cerrados. Sin ADR. No se toca MetaTrader ni data\f17\.
> - Borrar HANDOFF.
>
> PARADAS
> - Una FALSA en la 0.0 que cambie el encargo, o no poder leer los dos documentos.
> - Que un arreglo pida tocar algo de «QUÉ NO ENTRA».
> - Que un test que ya existe y no es de los dos nombrados necesite un cambio.
> - Un test intermitente nuevo.
> - Que la CI de fix/ se cuelgue o falle en el paso de ffmpeg con el arreglo puesto: no se ajusta a ciegas una tercera vez; tras el segundo intento, PARADA con los logs.
> - Una negativa de la guardia o del clasificador, salvo que la propia guardia proponga la forma alternativa: esa se sigue y se declara (regla del 2026-10-21). Antes de dar por necesario un comando que cree repos de git o lance procesos desde un guion suelto, comprueba si cabe como test en tests/: es la vía que ya se usó en trabajo/validar-en-lote.
> No hay PARADA de fase 0 ni PARADA final si todo sale limpio.
>
> FASE 0 (skill fase-cero y agente auditor-encargo)
> 0.0 · Afirmaciones del consultor. CIERTA, FALSA o MATIZ con su evidencia.
>  1. La base de arriba.
>  2. PROJECT_STATE.md lleva en Technical Debt las dos líneas citadas (el test intermitente y ffmpeg) y la del exportador de F17 que nombra el runbook F17-HISTORIAL.md.
>  3. tests/contract/test_registro_accessors.py exige que docs/HANDOFF.md exista, contenga «botsito spec status» y no lleve ninguna versión de manifiesto; borrar HANDOFF lo rompería.
>  4. El hook de arranque de sesión tiene timeout 10 en .claude/settings.json y tests/unit/test_estado_sesion.py le exige menos de 2 segundos.
>  5. tests/unit/test_push_atomico.py solo mira los git push que van dentro de bloques de código de los runbooks; tests/unit/test_hooks_utf8.py también fija texto de RITUAL.md. Ningún otro test fija el sitio donde entra el párrafo.
>  6. El paso de ffmpeg de .github/workflows/ci.yml no tiene hoy límite de tiempo ni reintentos; el único límite es el del job, 20 minutos.
>  7. tests/contract/historial_real.py no lo recoge la corrida normal de pytest.
>  8. La verificación del 2026-12-05 dice que hay que rehacer P-G e.2 y e.3 y la opción de borrar HANDOFF, y que las cifras de bytes de P-G son de un commit anterior: nada de eso entra aquí.
>  9. La línea del exportador de F17 mide 196 bytes con su salto de línea y docs/state/README.md pide más de 200 para ACORTADA.
>  10. state check comprueba el número de «Tests Currently Passing» de PROJECT_STATE.md: cada test nuevo lo cambia y se actualiza en el commit que lo trae.
> Después: la fila de HOLDOUT-EXPOSICIONES del día antes del primer make check (lo que calienta cada make check, por recuento y sin fechas; esta rama no abre material), con la hora escrita al final mirando el reloj; y la línea base del make-check.log de la apertura (duración por pasos y pico de memoria). La fase 0, en su commit.
>
> FASES
> Un commit por punto (A, B, C, D y E), cada uno con su make check: así cada arreglo se puede revisar y deshacer solo. En cada uno, el test nuevo se ve fallar antes del arreglo o con el arreglo deshecho en un clon desechable (CLAUDE.md, «Ensayos aislados»): apunta cómo lo viste rojo.
> F6 · Entrega. Push como fix/limpieza-tests-ci y la CI de Linux DOS veces sobre el último commit (el segundo, con gh run rerun cuando acabe el primero; apunta la duración del paso de ffmpeg del primer intento antes de relanzar), para ver el paso de ffmpeg pasar dos veces con el arreglo; en los dos, un solo fallo aceptado (test_state_check_ok_on_real_repo, por el nombre fix/). Apunta cuánto tarda el paso de ffmpeg en cada uno. Espera a que terminen antes de lanzar el revisor (agente revisor), con este alcance además del suyo: que cada test nuevo pueda fallar; que el perfil de hypothesis no esconda un test lento de verdad; que los README y HANDOFF no afirmen nada que el repo no sostenga (cada frase, contra su fuente); que el párrafo de RITUAL.md no contradiga ninguna puerta del ritual ni lo que fija test_push_atomico.py; y que ninguna frase nueva lleve fechas de días reservados. Pega su informe y lo que hiciste con cada hallazgo.
>
> INFORME
> docs/validation/LIMPIEZA-TESTS-CI.md: la base, la 0.0, el auditor, la línea base, cada punto con lo que se hizo y cómo se vio rojo su test, en qué te apartaste de P-G y por qué, los dos runs de la CI con la duración del paso de ffmpeg, lo que no se pudo medir o decidir, «Para la orden de cierre» con sus bytes (el punto F, la excepción a RUMBO §6 y lo que haya de la hoja de ruta: las tres notas de G.1 siguen abiertas) y el estado. El uso del plan al abrir y al entregar es un dato de Aleks: pídeselo y, si no está, «pendiente de Aleks». Cada día con make check lleva su fila de HOLDOUT que nombre la rama.
>
> Termina con: «Rama lista para revisión, NO cerrada.»
