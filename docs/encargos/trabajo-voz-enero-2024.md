# Encargo · trabajo/voz-enero-2024

Dado por Aleks (consultor) el 2026-11-30. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-11-30): rama trabajo/voz-enero-2024. Es la letra F de la Next Action y la R4.10 de docs/plan/HOJA-DE-RUTA.md (tramo del contrato: «R4 · La sesión 5 con el trader y su activación»): el vídeo de voz del trader sobre su grabación de enero de 2024 (ADR-0100 §2, recuadro del 2026-11-30). Hereda F2 a F5 de trabajo/video-enero-2024 (VIDEO-ENERO-2024.md, «Para la orden de cierre», «La rama siguiente») y la pregunta 2 de su PARADA 1, que aquí se contesta. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-voz-enero-2024.md. Trabaja en la laptop: hacen falta el corpus (en D: a través de la unión), los dos vídeos y la GPU. Antes de empezar, comprueba con /model que estás en Opus 5.5 con esfuerzo alto. Es la PRIMERA rama con la lista «0.0 · Afirmaciones del consultor» (ERRORES-RECURRENTES.md, fila de trabajo/video-enero-2024): sigue el orden de la fase 0 tal como va abajo.
>
> OBJETIVO, en una frase: ingerir el vídeo de voz como v23 y comprobar con él, para enero de 2024, el «Cuándo vale» de ADR-0100 §2 (qué días se grabaron, si el libro trae todas las operaciones de esos días y si se ven las condiciones), sin ninguna medida de §3.
>
> QUÉ ES ESTE VÍDEO Y QUÉ NO (ADR-0100 §2, recuadro del 2026-11-30, decisión de Aleks)
> - El trader lo grabó DESPUÉS de la sesión, comentando encima de v22 (su grabación original, sin voz), con v22 en pantalla y su contador de tiempo a la vista: día por día, cada operación con su día, su hora y su dirección, los descartes con su porqué, sin resultados y, al principio, la configuración (spread y comisión) sin el panel del saldo.
> - Solo sirve para dos cosas: localizar instantes de v22 y comprobar el «Cuándo vale» de enero. No es evidencia de reglas: ningún ítem de evidencia ni ningún fb- sale de él. Por eso F5 (candidatas a evidencia) queda SIN OBJETO en esta rama: v23 no es evidencia y v22 no tiene voz. El informe lo dice y no la hace.
>
> QUÉ NO CAMBIA
> - No se tocan src/, knowledge/spec/, knowledge/evidence/, knowledge/feedback/, knowledge/cases/ (ni vistos.yaml, ni repartos, ni criterio_fidelidad.yaml), knowledge/corpus/libros.yaml, docs/plan/ (ni PREMISA-COSTES.yaml ni la hoja de ruta), docs/adr/, CLAUDE.md, scripts/, Makefile, .claude/ ni ningún parámetro, umbral o tolerancia.
> - No se corren el arnés, el motor, el visor ni nada de §3 de ADR-0100: ninguna D, P, R, esperanza ni remuestreo, ni de una sola operación.
> - Del libro de enero de 2024 solo se leen dateStart, side, entryPrice e initialSL, por corpus/libro.py (filas_de_los_dias, pestaña «Analytics», huso Europe/Madrid), con el guion de main docs/validation/anexos/VIDEO-ENERO-2024/filas_enero_2024.py tal cual, sin copiarlo (solo un guion idéntico al de main es código revisado). Sus precios van a un fichero de trabajo FUERA del repo, como allí. Ninguna otra columna salvo lo que autorice el consultor en la PARADA de F4.
> - Los tests no cambian, salvo los que enumeran el corpus o las fuentes (tests/unit/test_inventario.py, que espera v1 a v22), que se ponen al día en el commit de F1 diciendo por qué.
> - Lo único que cambia:
>   · knowledge/corpus/fuentes.yaml: la entrada v23 y, en el párrafo «Subcarpeta "Backtest enero 2024"» de «Material adicional de su operativa», una frase con el vídeo de voz v23; si entran las capturas de los mensajes del trader, su línea en «Mensajes del trader»;
>   · knowledge/corpus/manifest.yaml (lo que regenere corpus inventory) y tests/unit/test_inventario.py (una línea);
>   · los manifiestos nuevos de transcripción y de fotogramas de v23, inmutables desde su commit;
>   · el informe, docs/validation/VOZ-ENERO-2024.md, y sus anexos en docs/validation/anexos/VOZ-ENERO-2024/;
>   · docs/validation/HOLDOUT-EXPOSICIONES.md (filas nuevas);
>   · el encargo, el contrato y lo que pide abrir-rama;
>   · solo si una PARADA lo decide: knowledge/corpus/tramos_no_citables.yaml y tests/unit/test_guardia_claude.py, ampliando el contrato en ese commit.
>   El contrato los cubre exactamente.
>
> LAS DECISIONES QUE YA ESTÁN TOMADAS (cópialas al informe, en su sección, antes de mirar nada de v23)
> 1. Respuesta del consultor del 2026-11-30 a la pregunta 2 de la PARADA 1 de trabajo/video-enero-2024, que no llegó a aplicarse allí:
>    · DÍA SIN VÍDEO: las filas de un día que el vídeo no enseña cuentan como NO LOCALIZABLE, ni comprobadas ni fallidas. Esto sustituye, para enero de 2024, el «o el día no se ve» de NO APARECE de VIDEO-JULIO.md §3.2. Que no cuenten como fallidas no las da por comprobadas: la regla de lectura de F3 lo dice, y ADR-0100 §2 no prevé sacar días de §3 (prevé «no válida» si falta algo).
>    · En v22, los fotogramas solo se abren por ADR-0038 §1, con un vecindario de ±10 s y sin encadenar fotogramas. Lo que localiza un instante de v22 es su contador, leído en un fotograma de v23 que se abrió por la voz de v23.
> 2. Decisión del consultor del 2026-11-30: una operación que cae en un tramo de v23 sin texto de la transcripción (un hueco) va como NO LOCALIZABLE (HUECO DEL ASR), separada de NO APARECE, como en la respuesta a la PARADA 4 de trabajo/video-julio. En los huecos no se abre ningún fotograma: muestrear está prohibido (ADR-0038). Esta rama NO fija ningún umbral sobre el audio: no hay regla de silencios ni PARADA por huecos (lección de trabajo/video-enero-2024, ERRORES-RECURRENTES (a)). Si los huecos dejan días sin situar, cuentan en el límite de F2.
>
> FASE 0 (skill fase-cero, con el agente auditor-encargo sobre este encargo; no se escribe en el repo salvo la apertura)
>
> 0.0 · AFIRMACIONES DEL CONSULTOR. Antes de nada más, mide cada una en la laptop y márcala CIERTA, FALSA o MATIZ, con su evidencia (comando y salida, o fichero:línea). Una FALSA que cambia el encargo es PARADA antes del primer commit. Las demás se dicen y la rama sigue. Al final de la tabla, el recuento: cuántas CIERTAS, FALSAS y MATIZ (es la medida de ERRORES-RECURRENTES para esta lista).
>   1. main y origin/main están en 9c3fae0e94cd66598bafd8c26eaed5179efb4d71, el commit de estado sobre el merge cb38150b; `git rev-parse "stable/F39u-video-enero-2024^{commit}"` da cb38150b14510eab54bafef7835c1e1d2cedd7fd y es el último «- Tag: » de HISTORIA.
>   2. La CI de main sobre 9c3fae0e está en verde (run 46480843904, el que informó Aleks; no está escrito en el repo): compruébalo con gh.
>   3. No hay ninguna otra rama, ni local ni remota.
>   4. PROJECT_STATE.md mide 24 655 bytes (wc -c).
>   5. El último video_id de knowledge/corpus/fuentes.yaml es v22 (hacia :324), con drive_id, y no hay ningún v23.
>   6. tests/unit/test_inventario.py:171 espera los vídeos con range(1, 23).
>   7. SESIONES_EN_CUARENTENA es una lista explícita (src/botsito/corpus/cuarentena.py:44-53) y problemas_de_la_lista (:68-84) solo falla por un vídeo con drive_id null fuera de ella o por uno de ella con drive_id, así que v23 con drive_id no rompe test_cuarentena.py::test_la_lista_cuadra_con_fuentes.
>   8. meses_libres(repo) de src/botsito/cases/holdout.py devuelve {1, 4, 7, 8}, y casos_reservados(repo) y casos_ocultos(repo) no tienen ningún día de 2024 (cuenta, sin imprimir ids).
>   9. .claude/hooks/guardia.py:357 lleva "2024-01" en MESES_DE_DESARROLLO, y la guardia deja leer «Backtest enero 2024/» (un Read simulado por stdin sobre la carpeta sale con exit 0).
>   10. El recuadro del 2026-11-30 de ADR-0100 §2 nombra trabajo/voz-enero-2024, y CLAUDE.md (hacia :165-168) ya nombra «la de la voz de enero de 2024, que solo localiza y comprueba»: por eso esta rama no toca ni el ADR ni CLAUDE.md.
>   11. docs/validation/anexos/VIDEO-ENERO-2024/filas_enero_2024.py, ejecutado como en VIDEO-ENERO-2024.md §0.2, da 93 filas en 20 días del 2 al 29 de enero de 2024, y filas-enero-2024.txt lleva solo n, día, hora, sesión y lado, sin precios.
>   12. knowledge/cases/criterio_fidelidad.yaml:14 dice tolerancia_entrada_puntos: 3.
>   13. VIDEO-JULIO.md §3.2 (hacia :1354) es el criterio que copia F3 de abajo, y la respuesta a su PARADA 4 (hacia :1379) define NO LOCALIZABLE (HUECO DEL ASR).
>   14. v22 está registrado como tr-v22-large-v3-int8-float16-f5053a55 y fr-v22-a3e8745b, con 10 980 fotogramas (corpus frames check los da coherentes), y dura 3:02:59.
>   15. corpus transcript show, corpus frames show, corpus transcribe y corpus frames extract tienen las opciones que define src/botsito/cli.py (hacia :3194-3237) y dan los campos que describe VIDEO-ENERO-2024.md §0.2 (las opciones, en cli.py como pide fase-cero; los campos, sobre una ejecución en v11, no en v23).
>   16. El vídeo de voz está en C:\Users\USER\Desktop\backtest-costes-2024\ y es el único .mp4 de esa carpeta además de «2026-11-27 17-43-40.mp4» (el de v22). Lista solo los nombres, los bytes y las fechas de los .mp4: no abras ni listes otra cosa (las siete capturas de Analytics de esa carpeta están EXCLUIDAS y no se tocan).
>   17. C: tiene unos 121 GB libres (df); Bot v3\corpus es una unión a D:\BotsitoCorpus\corpus; y la carpeta vieja del corpus ya no está en C:, porque Aleks la movió el 2026-11-30 a D:\corpus_viejo (sin borrarla). Lo segundo y lo tercero contradicen el Estado de G.8 de la hoja de ruta («la carpeta vieja sigue en C:»), que se corrige en la orden de cierre.
>   18. Cada make check lee el M1 de marzo y calienta con el de junio (Technical Debt de PROJECT_STATE), y por eso cada día de trabajo lleva su fila de HOLDOUT antes del primer make check.
>   19. PROJECT_STATE.md, en Technical Debt, ya trae «La transcripción de v22 es texto del ASR sobre música…» y la línea de la copia de seguridad «… falta v18, v19, v20, v21 y v22».
>   20. Existen la skill abrir-rama, la skill fase-cero y los agentes auditor-encargo y revisor (.claude/skills/, .claude/agents/).
>
> 0.1 El vídeo de voz, sin abrirlo: nombre exacto, bytes, sha256 y ffprobe (códec, resolución, fps, duración, pistas de audio y creation_time), primero en el Escritorio y, tras la copia de Aleks, dentro del corpus. Las dos medidas tienen que coincidir; si no, PARADA. Escribe también qué dijo Aleks de su minuto de escucha (abajo); si no lo ha hecho, PARADA antes de F1.
> 0.2 Qué cambia al registrar v23 (fuentes.yaml, test_inventario, manifest.yaml, ficheros_con_ocultos, test_transcripcion_vad), como VIDEO-ENERO-2024.md §0.3, medido otra vez y no copiado.
> 0.3 El espacio: estima los fotogramas de v23 en bytes por hora con du sobre data/fotogramas de un vídeo de su misma resolución, y el libre de C: con df. PARADA si quedarían menos de 15 GB.
> 0.4 Herencias. Busca «voz-enero», «vídeo de voz», «Cuándo vale», «v22» y «backtest-costes-2024» en PROJECT_STATE, el final de HISTORIA, VIDEO-ENERO-2024.md, ENTRADA-ENERO-2024.md, ADR-0100 y R4.10. Las conocidas, que entran:
>   · de trabajo/video-enero-2024: F2 a F5 de su encargo; la pregunta 2 de su PARADA 1 (contestada arriba); las lecciones (3) y (7) de trabajo/video-julio (auditor H1): antes de abrir un fotograma localizado por un segmento, se lee si el segmento o sus vecinos leen cifras, y si la voz lee cifras del mes, no se abre ningún fotograma hasta que la voz vuelva a un día concreto; la ruta de Windows entre comillas con «!», sin acabar en «\» antes de la comilla;
>   · de ENTRADA-ENERO-2024.md: enero cuenta del 2 al 29 (D5); las siete capturas excluidas; la captura del mensaje «paró el 29» y la línea escrita de que nunca hizo enero ni julio de 2024 en backtest (D6), que pide Aleks al trader y NO han llegado: si llegan durante la rama, entran a «Mensajes del trader» con su sha256 y el literal que dé Aleks, sin que la sesión las abra, como en CONTRASTE-TRADER; si no, no paran nada;
>   · de ADR-0100 §3, si FX Replay aplica el spread en los precios de llenado: F4;
>   · de trabajo/video-enero-2024 (auditor #27 y Technical Debt): la guardia no niega el Read de un PNG, así que los fotogramas son procedimiento sin barrera: por eso el registro de fotogramas de abajo;
>   · el tope de 25 000 bytes de PROJECT_STATE, con unos 345 bytes de margen hoy: las propuestas del cierre dan los bytes resultantes y compensan acortando, sin pasar de 24 900;
>   · HER:27 (leer «commission: 5» como ida y vuelta): F4.
> 0.5 El tiempo: con la cota de v22 (menos de 50 minutos para 3:02:59, VIDEO-ENERO-2024.md §1.2) y el factor de julio (0,06, VIDEO-JULIO.md §1), estima la transcripción de v23. Da el PICO DE MEMORIA del make check de la apertura.
> Si todo cuadra, NO pares: escribe la fase 0 en el informe y sigue. PARADA solo si algo no cuadra o por 0.0, 0.1 o 0.3, con la decisión que necesitas y tu recomendación.
>
> LO QUE TIENE QUE HACER ALEKS (pídeselo en la fase 0)
> - Su minuto de escucha de v23, solo audio, y lo que oyó, en sus palabras: va al informe y a la fila de HOLDOUT del día.
> - El drive_id de v23: lo sube a «botsito copia a4/Backtest enero 2024». Sin él, F1 espera (un vídeo con drive_id null se tiene por sesión, cuarentena.py).
> - Copiar el vídeo de voz, sin renombrarlo, a corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/, con el comando que le des para «!», cuando acabe el make check de la apertura. La ruta de destino lleva el nombre del fichero y va entre comillas.
>
> LO QUE SE PUEDE MIRAR (CLAUDE.md, «Que se puede mirar y que no»; ADR-0100 §2; ADR-0038)
> - Enero de 2024 es construcción para la premisa (0.0, puntos 8 y 9).
> - EL TEXTO SE LEE SOLO POR LA CLI FILTRADA: corpus transcript show --video v23 --t0 … --t1 …, kb find y kb at. Nunca Read, Grep, cat ni guiones propios sobre data/transcripciones/. Di cuántos segmentos ocultó la cuarentena y por qué motivo, sin el texto. La cuarentena tapa toda fecha numérica («2/1»), todo día de la semana con número («martes 2»), los meses no libres y el segmento anterior y el siguiente (cuarentena.py, motivos_cuarentena y en_cuarentena); «2 de enero» y «día 2» no se tapan, porque enero es libre. No se rodea. Si la voz de un día está tapada, el día se sitúa por la fecha del replay en un fotograma localizado por otra voz visible, fuera de los ±30 s del oculto; si no hay ninguna, es NO LOCALIZABLE (cuarentena).
> - La CLI no filtra los resultados que el trader diga en voz. Nada de lo que se cite lleva R, USD, pips de resultado ni «gané/perdí» con cifra.
> - FOTOGRAMAS DE v23: solo en un instante localizado por la transcripción de v23 (ADR-0038 §1) y su vecindario de ±10 s; nunca por muestreo, nunca en un hueco y nunca encadenando un fotograma de v23 desde otro. Antes de abrir uno, comprueba con transcript show que no hay ningún segmento oculto en ±30 s; si lo hay, ese instante no se abre y se apunta. NUNCA en los primeros 2 minutos de v23, tampoco para la configuración: es la lección (6) del consultor y la (5) de la sesión en trabajo/video-julio (ERRORES-RECURRENTES), que nació de un fotograma del arranque de v13 con un backtest de otro mes a la vista, y cerrar y declarar no deshace una exposición. La configuración del principio se lee solo por su voz citable; lo que no diga la voz es «no se ve» en F4 y se lo pide Aleks al trader recortado.
> - FOTOGRAMAS DE v22: solo en el instante que da su contador, leído en un fotograma de v23 ya abierto por la regla de arriba y ESCRITO en el registro de fotogramas antes de abrir el de v22 (así es una marca de tiempo registrada, ADR-0038 §1), y su vecindario de ±10 s. En el piloto, comprueba una vez que el contador es el de v22 registrado (su duración total, 3:02:59, si el reproductor la enseña, o que lo que se ve en v23 y en v22 al mismo contador es el mismo gráfico); si no casa, PARADA. Nunca uno de v22 desde otro de v22, nunca en su arranque (sus primeros 2 minutos) ni en su final si el contador no lo sitúa. Se abren solo si el fotograma de v23 no deja leer lo que hace falta (fecha, eje de horas, aviso de FX Replay). La comprobación de ±30 s de ocultos no se aplica a v22, porque su transcripción es texto del ASR sobre música (fuentes.yaml, v22); se aplica al instante de v23 que dio el contador.
> - Comandos: corpus frames show --video <v> --t h:mm:ss [--n N] y Read sobre la ruta que imprime.
> - REGISTRO DE FOTOGRAMAS: antes de abrir cada uno, una línea en docs/validation/anexos/VOZ-ENERO-2024/fotogramas.txt con el vídeo, el instante, qué lo localiza (el segmento de v23 por su instante, o el contador de v22 y la línea de v23 que lo dio) y el resultado de la comprobación de ±30 s; después, qué enseñaba, sin resultados ni precios. El revisor audita cada fotograma contra ese registro.
> - Ninguna vista de Analytics, ni panel de estadística, ni panel de cuenta o saldo, de ningún mes; tampoco si la voz habla de estadísticas, del resultado del mes o del saldo. Si, aun así, un fotograma trae un agregado, se cierra y se declara el mismo día con sus cifras en HOLDOUT-EXPOSICIONES (ADR-0021 §2 y ADR-0038 §2); ninguna se usa.
> - Las velas de contexto de otros meses a la izquierda de un gráfico de enero de 2024 se pueden ver: no se describen, no se usan y se declaran en la fila del día. Si el cursor del replay está en otro mes o año, o hay marcas sobre otro mes, se cierra, no se describe y se apunta el instante.
> - Si el trader opera o comenta en voz operaciones de otro mes, PARADA: el tramo puede ir a tramos_no_citables.yaml, y lo decide el consultor (si entra, recuerda test_guardia_claude.py::test_los_tramos_del_repo_real).
> - RESULTADOS: los dos vídeos los enseñan (saldo, posiciones cerradas, avisos). No se copian, no se cuentan y no se usan. De un aviso de FX Replay solo se usa la entrada y el tamaño, NUNCA el precio de cierre. Las tablas commiteadas llevan día, sesión, dirección, minuto, categoría y Δ de la entrada en puntos frente al libro, sin precios de entrada ni de stop. La fila de cada día declara que se abrieron fotogramas que pueden enseñar resultados de enero de 2024, sin cifras.
> - Las siete capturas de Analytics de backtest-costes-2024\ quedan EXCLUIDAS: no se abren, no se copian y no se tocan.
> - HOLDOUT-EXPOSICIONES lleva una fila por cada día de trabajo, escrita ANTES del primer make check de ese día, con lo de enero de 2024 que se leyó ese día.
>
> F1 · LA ENTRADA DE v23 Y SU TRANSCRIPCIÓN
> - La entrada v23 en fuentes.yaml, con la forma de v22: el fichero bajo «Material adicional de su operativa/Backtest enero 2024/», el drive_id de Aleks, los bytes, fecha_grabacion por el creation_time, un comentario de PROCEDENCIA (el vídeo de voz de ADR-0100 §2, recuadro del 2026-11-30, comentado sobre v22) y una naturaleza con hechos y sin «provisional»: comentario del trader grabado después de la sesión y sabiendo los resultados; solo localiza instantes de v22 y comprueba el «Cuándo vale» de enero; no es evidencia (ningún ítem ni fb-); y lo que dijo Aleks de su minuto. La frase de v23 entra en el párrafo de la subcarpeta. Después, corpus inventory y corpus check --hashes. La entrada y manifest.yaml van en el mismo commit, con test_inventario a range(1, 24).
> - Luego, uno a uno, nunca dos a la vez ni mientras corre un make check (en segundo plano, con CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1):
>   uv run botsito corpus transcribe --video v23
>   uv run botsito corpus frames extract --video v23
>   uv run botsito corpus transcript check
>   uv run botsito corpus frames check
> - Si la guardia niega algo legítimo, no se rodea: PARADA con el comando exacto, y lo lanza Aleks con «!».
> - Los manifiestos nuevos van en su commit, sin editar.
> - Fuera de git, en la carpeta de trabajo: SHA256SUMS-v23.txt, con cada fichero de data/transcripciones/v23, su ruta y su sha256. El informe dice dónde está y cuántas líneas tiene.
> - Los huecos: lista los huecos sin texto de 2 minutos o más del manifiesto de la transcripción (solo tiempos) y el volumedetect del vídeo entero, como dato y sin regla. Mide también, solo el recuento y sin texto, si kb find devuelve segmentos de v23, para la línea de Technical Debt del cierre.
>
> F2 · QUÉ DÍAS ENSEÑA EL VÍDEO
> Por instante de v23 y en orden, los días de enero de 2024 que el trader comenta, con el instante de v23 en que empieza cada uno y el instante de v22 que enseña su contador. Salen de la transcripción filtrada y, donde la voz no baste o esté tapada, de la fecha del replay en un fotograma localizado (de v23, o de v22 por su contador). Contrástalo con D5 de ENTRADA-ENERO-2024.md: el libro trae filas del 2 al 29; el 1 es festivo y el 30 y el 31 no se grabaron.
> - Un día del 2 al 29 con filas que no aparece en v23, o un día de v23 sin filas: se dice, y no es PARADA. Sus filas son NO LOCALIZABLE (decisión 1).
> - Un día que no se puede situar porque la cuarentena o un hueco lo tapan: NO LOCALIZABLE.
> - Si los días NO LOCALIZABLES con filas pasan de tres, PARADA con el recuento por causa (sin vídeo, cuarentena, hueco), sin rodear la cuarentena: lo decide el consultor.
> - Si el contador de v22 no se ve en v23, o v23 no enseña v22 sino otra cosa (por ejemplo, el trader repite el backtest en directo), PARADA con lo visto, sin resultados.
>
> F3 · EL VÍDEO FRENTE AL LIBRO (el primer «Cuándo vale»)
> Antes de comparar, copia al informe este criterio. Es el de VIDEO-JULIO.md §3.2 con las dos decisiones de arriba. La unidad son las 93 filas del libro del 2 al 29.
> - COINCIDE: mismo día, misma dirección y la hora en el mismo minuto que dateStart, leída en el eje del gráfico junto a la caja o la marca del trader (el libro y el gráfico están en Europe/Madrid, UTC+1 en enero); y la entrada del aviso de FX Replay («Stop order executed», o la entrada de un «Closed») a 3 puntos o menos de entryPrice (tolerancia_entrada_puntos, usada aquí solo como tolerancia de lectura).
> - APARECE SIN ENTRADA LEGIBLE: día, dirección y hora por la marca del trader (caja de posición, «be», niveles) o por su voz, sin cifra de entrada. Antes, busca su aviso en los segundos en que el trader nombra la operación.
> - NO APARECE: la sesión del día se ve en el vídeo y la operación no tiene caja, marca ni voz a su hora.
> - NO LOCALIZABLE: el día no se ve en el vídeo (DÍA SIN VÍDEO), o no se puede situar (cuarentena), o la operación cae en un hueco (HUECO DEL ASR). Cada una con su causa.
> - CONTRADICE: aparece con otra dirección, en otro minuto o con la entrada a más de 3 puntos.
> - El stop: «no legible», salvo que un aviso lo traiga; si lo trae, se apunta solo si casa con initialSL, sin escribir ninguna de las dos cifras.
> - La hora a ojo: se lee al minuto solo si el eje tiene marcas cada pocos minutos; si no, es «hora compatible» y esa fila no puede ir a COINCIDE.
> - Aparte, sin resolverlas: las operaciones que el vídeo enseña llenadas y que no tienen fila en el libro, y las que el trader nombra en voz y no se ven.
> Regla de lectura, escrita antes de mirar:
> - Esta parte de «Cuándo vale» está COMPROBADA si se cumplen las cuatro: ninguna operación del vídeo queda sin fila; ninguna fila CONTRADICE; ninguna fila de un día que el vídeo enseña está en NO APARECE; y ninguna fila es NO LOCALIZABLE.
> - Si hay filas NO LOCALIZABLES y se cumplen las otras tres, la lectura es «sin fallos, con N filas sin comprobar»: se listan por día y causa, y la PARADA final lo lleva al consultor sin proponer sacar días de §3. Sacar días de §3, o leer «no válida», no lo decide esta rama: lo que proponga el consultor iría a Aleks y, si cambia ADR-0100, por un recuadro con su decisión.
> - Si hay operaciones del vídeo sin fila, o filas en CONTRADICE o en NO APARECE, se dice con su lista y la rama sigue. La lectura (comprobada, o qué falta; ADR-0100 §2 prevé «no válida») la decide el consultor en la PARADA final.
> Primero, un piloto con el primer día que sitúe v23. Si se localizan al menos dos filas en COINCIDE o en APARECE, sigue con el mes entero; si no, PARADA con lo que viste y una propuesta.
> Los guiones van en docs/validation/anexos/VOZ-ENERO-2024/, con la raíz y la salida por argumento, sin cambiar sys.path (si alguno lo necesita, lo lanza Aleks con «!» y le das el comando exacto), y su salida sin precios; la tabla con precios, si hace falta, va FUERA del repo.
>
> F4 · LAS CONDICIONES (el segundo «Cuándo vale»)
> Para cada una, dónde se ve (fotograma con su vídeo e instante, o voz citable con su h:mm:ss) o que no se ve:
> - datos de OANDA;
> - spread de 0,2 pips, y si FX Replay lo aplica en los precios de llenado (ADR-0100 §3: si no, la rama de julio restará 0,2 pips);
> - comisión de 5 USD por lote de ida y vuelta (y cómo la muestra la plataforma: HER:27);
> - lote para arriesgar el 0,5 % en cada operación.
> Solo por voz o por un fotograma localizado de la configuración de la sesión o del ticket de la orden; nunca de un panel de cuenta, del saldo ni de Analytics. Si alguna no se ve, no se deduce: se dice. El lote no se calcula con tamaño × D, porque D es de §3: si crees que hace falta (o una columna del libro que no sea de las cuatro), PARADA ANTES de calcular o de pedir nada al lector, con qué y por qué. Lo que siga sin verse se lo pedirá Aleks al trader (la configuración de la sesión, recortada, sin el panel de cuenta).
>
> INFORME: docs/validation/VOZ-ENERO-2024.md (plantilla _template.md). Lleva:
> - la base, la apertura y la fase 0, con la tabla de 0.0 y su recuento;
> - las decisiones tomadas, copiadas antes de mirar;
> - la transcripción: id, segmentos, ocultos por motivo y huecos;
> - F2 a F4 con sus tablas, sin resultados ni precios, y F5 sin objeto;
> - lo que NO cambia, medido con git diff main --stat;
> - las exposiciones de cada día;
> - los make check de la rama: exit, passed, SELLO y PICO DE MEMORIA;
> - las propuestas para la orden de cierre, simuladas en un clon desechable (git worktree add en una carpeta temporal, como F39u) contra tests/unit/test_hoja_de_ruta.py y los tests que leen PROJECT_STATE.md, con los bytes de PROJECT_STATE resultantes (sin pasar de 24 900): el texto de F en la Next Action, el Estado de R4.10, el Estado de G.8 (la carpeta vieja ya está en D:\corpus_viejo desde el 2026-11-30, y borrarla espera a la copia en Drive), las líneas de Technical Debt (la de v23 si kb find la devuelve, y la de la copia de seguridad con v23), y la fila de ERRORES-RECURRENTES con el recuento de la 0.0.
> Commits en el orden de CLAUDE.md: estadiar → make check > make-check.log 2>&1 → leer exit 0, ningún failed y la línea SELLO → commit. Nunca --no-verify. Los mensajes, escritos con Write y git commit -F. Nada escribe mientras corre make check, y nada se aparta fuera del repo durante un make check.
>
> AL TERMINAR: el agente revisor (.claude/agents/revisor.md), con el alcance de este encargo. Sobre todo, que ningún texto commiteado lleve resultados ni precios de entrada, stop o cierre de enero de 2024 (salvo lo que obligue ADR-0021 §2 en HOLDOUT), ni nada de las capturas excluidas, y que cada fotograma abierto esté localizado por la regla de su vídeo. Su informe va tal cual al final del tuyo, con lo hecho con cada hallazgo.
> Después, PARADA final, con el formato de la skill fase-cero (y el informe en el orden de su plantilla), con lo que tiene que decidir el consultor:
> - la lectura de F3 y de F4 para «Cuándo vale» (comprobada, o qué falta);
> - los días NO LOCALIZABLES, por causa, y si entran en §3;
> - si hace falta retranscribir;
> - cualquier desviación.
> Termina con «Rama lista para revisión, NO cerrada». No se cierra nada sin la orden de Aleks.

## Respuesta del consultor a la PARADA 1 (2026-11-30), tal cual

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1 de trabajo/voz-enero-2024 (2026-11-30). Cópiala tal cual en el informe, en una sección «Respuesta del consultor a la PARADA 1», y al final del encargo, y aplícala punto por punto. Siguen vigentes todas las PARADAS del encargo (el trader opera o comenta otro mes; el contador de v22 no se ve o v23 enseña otra cosa; F4 antes de calcular el lote o de pedir otra columna; la cuarentena no se rodea) y todas sus reglas de fotogramas, salvo lo que cambian los puntos 1 y 2 de aquí.
>
> 0. SIGUE CON EL MES ENTERO: opción (a). F2 y F3 sobre todo enero y F4, con el criterio de §3.0. Los puntos 1 y 2 añaden causas dentro de NO LOCALIZABLE, así que la regla de lectura, escrita antes de mirar, no cambia. El piloto no falla por el método: el contador funciona y la operación se ve.
>
> 1. EL ARRANQUE DE v22: opción (a), con una precisión. No se abre ningún fotograma de v22 en sus 2 primeros minutos. Un fotograma de v23 abierto por su propia voz (fuera de los 2 primeros minutos de v23, ±10 s, sin ocultos en ±30 s) sí vale aunque VLC esté en ese tramo de v22, como los fotogramas 1 y 2. Para la fila 4 (la compra de las 09:31 del día 3), busca en la voz visible del día 3 (0:02:21-0:03:10) un segmento que la sitúe y abre v23 ahí. Si se ve, clasifícala por el criterio. Si no, va como NO LOCALIZABLE (ARRANQUE DE v22).
>
> 2. LOS DÍAS QUE LA VOZ NO NOMBRA (del 15 al 25 y el 29) Y EL DÍA 2: opción (a). No se le pide nada al trader hasta tener el mes medido.
>    a. Que la parte visible de la transcripción no los nombre no prueba que no se nombren: los 6 ocultos (motivo c) caen entre 0:48:00 y 0:53:41. El motivo c tapa fechas y días con número, pero también nombres de meses no libres y «backtest con mes», y la CLI no da el submotivo: puede haber material de otro mes. Los fotogramas de ese tramo siguen la regla de ±30 s, y si el cursor del replay está en otro mes o hay marcas sobre otro mes, se cierra, no se describe y se apunta el instante (encargo, «Lo que se puede mirar»).
>    b. Para situar los días, abre fotogramas de v23 localizados por su voz visible desde 0:42:10 hasta 0:54:46, con ±10 s y fuera de ±30 s de cada oculto, y lee la fecha del replay y el contador de v22. Lee también el contador en el vecindario de −10 s de 0:54:51 (antes del salto) y en el de «fecha 26» (0:55:03). Apunta cada uno en el registro antes de abrirlo. No se abre nada de v22 entre esos contadores: ningún instante de ese tramo está localizado.
>    c. Una causa más: NO LOCALIZABLE (NO SE VE EN v23), para las filas de un día que ningún fotograma localizado de v23 enseña y del que la voz no dice que falte en v22. Con el contador de antes y después del salto, el informe dice cuántos minutos de v22 quedan sin comentar en ese tramo, como dato del tramo y no por día. DÍA SIN VÍDEO queda solo para un día que la voz o un fotograma dicen que v22 no tiene: hoy, el día 2, y solo por la voz (0:02:33-0:02:41), porque el tramo 00:00-01:18 de v22 no se abre. El 29, si ningún fotograma de v23 lo enseña, va como NO SE VE EN v23, con el último contador leído.
>    d. Por cada día, en F2: si algún fotograma de v23 lo enseña (con el contador), si la voz visible lo comenta y, si no se puede situar, por qué: sin vídeo, cuarentena, hueco, arranque o no se ve en v23.
>    e. El límite de F2 («más de tres días NO LOCALIZABLES, PARADA») y la frase de la decisión 2 «cuentan en el límite de F2» quedan SUSTITUIDOS por esta respuesta: sigue hasta el final y lleva el recuento por día y por causa a la PARADA final.
>
> 3. EL Δ DE LA ENTRADA: la tolerancia de lectura de 3 puntos se escribió antes de mirar y no se mueve después de ver una fila. Aplica el criterio tal cual. En cada fila con aviso, apunta el Δ con signo, en puntos: positivo si la entrada del aviso es peor para el trader que entryPrice (más cara en una compra, más barata en una venta). Apunta también cómo rotula el aviso la entrada («entrada media» u otra). Sin precios, sin el stop y sin el precio de cierre. En la PARADA final, la tabla del Δ por fila y su resumen: cuántas filas, mediana, mínimo y máximo, y si todas tienen el mismo signo. Con eso la PARADA final decide la LECTURA de F3, sin reclasificar filas. En F4, el Δ solo informa la alternativa que ADR-0100 §3 ya prevé para P (el spread ya está en los precios, o la rama de julio resta 0,2 pips). Un deslizamiento no cambia la definición de P: PREMISA-COSTES.yaml está fijado por su sha, y cambiarlo pediría un ADR de Aleks. No se calcula P.
>
> 4. «TODO LO QUE DIGO ES REGLA» (0:00:01): no va a la PARADA final como pregunta, y esto cambia lo que decía el informe (0.1 y 1.4). Está decidido en el recuadro del 2026-11-30 de ADR-0100 §2, por decisión de Aleks: v23 se grabó después y sabiendo los resultados, y de él no sale ningún ítem ni ningún fb-. El informe lo anota y nada más.
>
> 5. EL DÍA 2 EN LO ESCRITO: la F de la Next Action dice «grabado del 2 al 29» (PROJECT_STATE.md); ENTRADA-ENERO-2024.md D5 dice que el libro cuenta para los días grabados, del 2 al 29; y el Estado de R4.10 dice «Enero cuenta del 2 al 29». «Enero cuenta del 2 al 29» es el universo de §3 y no se toca en esta rama. Para la orden de cierre, propón solo la corrección de lo que dice del vídeo, si la voz y lo medido la sostienen: en la F, que v22 va del 3 al 29 (el día 2 no está en v22, según la voz) y el libro, del 2 al 29. Simúlala con lo demás y cuenta los bytes de PROJECT_STATE. Para la fila de ERRORES-RECURRENTES, como error del consultor (menor): el encargo dio por hecho que v22 empezaba el día 2 sin ponerlo en la 0.0.
>
> Sigue con F2, F3 y F4 del mes entero, la fila de HOLDOUT de cada día antes de su primer make check, el registro de fotogramas antes de abrir cada uno, el informe, el revisor y la PARADA final. Termina con «Rama lista para revisión, NO cerrada».

## Respuesta del consultor a la PARADA final (2026-11-30), tal cual

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> RESPUESTA DEL CONSULTOR A LA PARADA FINAL de trabajo/voz-enero-2024 (2026-11-30). Cópiala tal cual en el informe, en una sección «Respuesta del consultor a la PARADA final», y al final del encargo, y aplícala punto por punto. No se pushea ni se cierra nada: la orden de cierre la dará Aleks después.
>
> 0. LA LECTURA DE F3: opción (a). «Cuándo vale» de enero, parte de F3: NO COMPROBADO, con fallos (1 CONTRADICE y 7 NO APARECE, 3 de ellas dudosas) y 59 filas sin comprobar, a la espera del material que se le pide al trader (punto 2). No se lee «no válida» todavía. Decisión del consultor: la lectura definitiva de «Cuándo vale» de enero (F3 y F4) la escribe la rama de julio con lo que haya llegado, antes de calcular ninguna cifra de §3, porque «no válida» se lee antes que las tres lecturas de §4 y entonces no se lee ninguna cifra (ADR-0100 §2 y §4; recuadro del 2026-11-28: §3 y §4 van en la rama de julio con los dos meses). El encargo de julio lo heredará de forma explícita. Si para entonces falta grabación o sigue sin verse alguna condición, el consultor propone y Aleks decide entre «no válida» y un recuadro suyo en ADR-0100 que lo acote; nunca esta rama.
>
> 1. LA LECTURA DE F4: opción (a). Se ven OANDA (fotogramas) y, por voz, el spread de 0,2 y la comisión de 5 por lote. No se ven el 0,5 %, «ida y vuelta» ni si el spread está en los precios de llenado. No se deduce nada del importe de la herramienta de la orden. La prohibición de los 2 primeros minutos (hallazgo 36 del auditor) sigue: es una decisión del consultor que sale de la lección (6) de trabajo/video-julio, nacida de un fotograma de arranque con otro mes a la vista, no de un ADR; por eso la configuración se pide al trader (punto 2) en vez de abrir ese tramo.
>
> 2. LOS DÍAS NO LOCALIZABLES: opción (a). Aleks le pide al trader, por escrito: si la grabación de enero se cortó el 26 a mediodía y si tiene grabados el día 2, la tarde del 26 y el 29; si la grabación empieza antes de las 10:30 del día 3; un segundo vídeo de voz como v23, sobre v22, de lo que v23 no comenta (el principio de v22, con la mañana del 3; el 10 desde las 10:20; el 11 de 10:30 a 14:00, que cubre lo medido de 10:33 a 13:53; y del 15 por la tarde al 26 hacia las 10:50, donde v23 retoma), sin saltar ningún tramo y con el contador a la vista; la configuración de la sesión (spread, comisión y si es de ida y vuelta, y el riesgo por operación), recortada sin el panel de cuenta o exportada; y qué marca el aspa que dibuja en el gráfico. No se propone sacar días de §3.
>
> 3. EL 29 Y LA TARDE DEL 26: opción (b). Pasan a NO LOCALIZABLE (DÍA SIN VÍDEO): el fotograma 61 de v23 enseña el contador de v22 en 3:03:00 sobre 3:02:59, el final de v22, en el 26 hacia las 11:57, y el punto 2.c de la respuesta a la PARADA 1 manda DÍA SIN VÍDEO cuando un fotograma dice que v22 no tiene un día. La fila 90 es una hora del 26, no un día: DÍA SIN VÍDEO se extiende aquí al tramo de un día que v22 no tiene (desde las 11:57), igual que el punto 4 de abajo extiende NO SE VE EN v23 a horas, y se dice. Las filas 90 a 93 cambian de causa en f3-filas.tsv, en F2 y en F3, con los recuentos por causa rehechos (sin vídeo 7, arranque 1, no se ve en v23 51), y en una sección nueva «Cómo se aplicó la respuesta a la PARADA final». La PARADA final no se reescribe. Error del consultor (menor), para la fila de ERRORES-RECURRENTES: la respuesta a la PARADA 1 fijó de antemano la causa del 29 («NO SE VE EN v23») antes de medir, y una vez medido chocó con su regla general del punto 2.c.
>
> 4. LAS ASPAS, EL MINUTO Y LA FILA 20:
>    (i) Opción (a): qué marca un aspa va en el mensaje del punto 2. Las filas quedan como están (débil o dudosa).
>    (ii) El minuto en un eje de 5 en 5 se queda como no legible: el criterio decía «cada pocos minutos», y el consultor hace suya esa lectura conservadora; la lectura de F3 no cambia. Las filas 35 y 89 no se releen. Para la rama de julio, el encargo fijará antes de mirar, con un número, cuándo se lee el minuto.
>    (iii) La fila 20 se queda como APARECE (dudosa), como la dejaste tras el revisor.
>    (iv) La desviación 4, NO SE VE EN v23 aplicada a horas en días que el vídeo enseña (el 10 desde las 10:20, filas 26-28; el 11 de 10:33 a 13:53, filas 32-34): ACEPTADA. NO APARECE pide que el vídeo enseñe la sesión a la hora de la operación, y ahí v23 no la enseña: son filas sin comprobar, no fallos. Decisión del consultor; por eso se quedan «8 fallan y 59 sin comprobar», y esas horas van en el segundo vídeo del punto 2.
>
> 5. EL Δ: sin decisión, como propones. Queda para la rama de julio (ADR-0100 §3).
>
> 6. RETRANSCRIBIR Y LOS 6 OCULTOS: opción (a). No se retranscribe, y Aleks no mira el texto ni el submotivo de los 6 ocultos: la opción de su terminal enseña el texto entero, y el motivo c puede ser material de otro mes. El segundo vídeo de voz del punto 2 puede situar esos días sin abrir nada tapado (si el trader vuelve a decir algo que tape el motivo c, se tapará igual, y no se rodea).
>
> 7. LAS DESVIACIONES: aceptadas tal como las declaras (el fotograma 17 con sus cifras en HOLDOUT, el 1, el 19, la fila 35 y, por el punto 4 (iv), NO SE VE EN v23 en horas). Para la fila de ERRORES-RECURRENTES, a las tuyas se suman tres errores del consultor de esta rama, todos menores: el encargo dio por hecho que v22 empezaba el día 2 sin ponerlo en la 0.0; omitió del recuadro de ADR-0100 §2 «día por día y sin saltarse ninguno» (hallazgo 24 del auditor); y la respuesta a la PARADA 1 fijó de antemano la causa del 29 (punto 3 de aquí). El hallazgo 36 no cuenta como error: es una decisión con su porqué. En la fila, la medida de la lista 0.0 de esta primera rama: 0 FALSAS en la 0.0 y 3 errores del consultor que llegaron a la sesión fuera de ella.
>
> 8. LAS PROPUESTAS PARA LA ORDEN DE CIERRE: ponlas al día con esta respuesta y vuelve a simularlas en un clon desechable, contando los bytes de PROJECT_STATE:
>    - la F, como la propones («libro del 2 al 29) y sus vídeos: v22, sin voz, del 3 al 26 …; v23 … «Cuándo vale», sin comprobar»);
>    - el Estado de R4.10: detrás de «…julio de 2024 se graba con voz en directo.» se añade «Con v23 (`trabajo/voz-enero-2024`, VOZ-ENERO-2024.md): v22 va del 3 al 26 de enero, hasta las 11:57; de las 93 filas del libro, 26 aparecen, 8 fallan y 59 quedan sin comprobar. «Cuándo vale» de enero, no comprobado: Aleks pide al trader la grabación del 2, de la tarde del 26 y del 29 si existe, un segundo vídeo de voz sobre lo que v23 no comenta, la configuración de la sesión y qué marca el aspa; la lectura definitiva, en la rama de julio, antes de §3.»;
>    - G.8, Technical Debt y la fila de ERRORES-RECURRENTES, como las propones, con el punto 7 de aquí.
>
> AL TERMINAR: si el trabajo pasa de la medianoche, la fila de HOLDOUT del día nuevo antes de su primer make check; un commit con su make check sellado; el revisor en pasada corta, solo sobre el diff de esta respuesta; su informe al final del tuyo. Termina con «Rama lista para revisión, NO cerrada».
