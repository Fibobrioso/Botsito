# Encargo · trabajo/video-enero-2024

Dado por Aleks (consultor) el 2026-11-29. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-11-29): rama trabajo/video-enero-2024. Es la letra F de la Next Action y la R4.10 de docs/plan/HOJA-DE-RUTA.md: el vídeo del backtest de enero de 2024 con costes (ADR-0100 §2). Es «la rama siguiente» que nombra ENTRADA-ENERO-2024.md en «Para la orden de cierre». Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-video-enero-2024.md. Trabaja en la laptop, porque hacen falta el corpus (ahora en D: a través de la unión), el vídeo y la GPU. Antes de empezar, comprueba con /model que estás en Opus 5.5 con esfuerzo alto.
>
> BASE (compruébala con git al abrir, como manda abrir-rama)
> - main y origin/main en b59fd327, el commit de estado sobre el merge 9d89563f.
> - El tag es stable/F39t-entrada-enero-2024.
> - La CI de main sobre b59fd327 tiene que estar en verde: compruébala con gh. Aleks informó del run 46332869529, que no está escrito en el repo.
> - Ninguna otra rama, ni local ni remota.
> Si algo no cuadra, PARADA antes del primer commit.
>
> OBJETIVO, en una frase: ingerir el vídeo de enero de 2024 y comprobar con él, para enero, el «Cuándo vale» de ADR-0100 §2. Eso es: qué días graba, si el libro trae todas las operaciones de esos días y si se ven las condiciones (OANDA, spread de 0,2 pips, comisión de 5 USD por lote de ida y vuelta y lote para arriesgar el 0,5 %). Sin ninguna medida de §3.
>
> QUÉ NO CAMBIA
> - No se tocan src/, knowledge/spec/, knowledge/evidence/, knowledge/feedback/, knowledge/cases/ (ni vistos.yaml, ni repartos, ni criterio_fidelidad.yaml), libros.yaml, docs/plan/PREMISA-COSTES.yaml, ni ningún parámetro, umbral o tolerancia.
> - No se corren el arnés, el motor, el visor ni nada de §3 de ADR-0100: ninguna D, P, R, esperanza ni remuestreo, ni de una sola operación.
> - Del libro de enero de 2024 solo se leen dateStart, side, entryPrice e initialSL, por corpus/libro.py (filas_de_los_dias, con dateStart la primera cabecera, la pestaña «Analytics» y huso_de_los_dias Europe/Madrid). Ninguna otra columna salvo lo que autorice el consultor en la PARADA de F4.
> - Los tests no cambian, salvo los que enumeran el corpus o las fuentes (0.3), que se ponen al día en el mismo commit diciendo por qué.
> - Lo único de knowledge/ que cambia:
>   · la entrada v22 de knowledge/corpus/fuentes.yaml y, en la descripción de «Material adicional de su operativa», un párrafo «Subcarpeta "Backtest enero 2024"» como el de julio (fuentes.yaml:343-347): el libro, el vídeo v22 y las siete capturas de Analytics, que no están allí y no se abren;
>   · si entran las capturas de los mensajes del trader, su línea en la descripción de «Mensajes del trader»;
>   · lo que regenere corpus inventory (manifest.yaml);
>   · los manifiestos nuevos de transcripción y de fotogramas de v22, inmutables desde su commit.
> - Fuera de knowledge/ cambian:
>   · el informe, docs/validation/VIDEO-ENERO-2024.md, y sus anexos;
>   · HOLDOUT-EXPOSICIONES.md;
>   · el recuadro de D0 en ADR-0100 §2;
>   · la frase de CLAUDE.md:163-166.
>   El contrato los cubre exactamente, con las rutas obligatorias de abrir-rama. Como en F39t, el ADR va en rutas_permitidas y sale de rutas_protegidas, y lo mismo CLAUDE.md si está protegido.
>
> D0 · LA RAMA SE DICE EN EL ADR (un commit propio, el primero después de la apertura y antes de leer nada de enero de 2024)
> CLAUDE.md:163-166 dice que los meses de 2024 «se leen solo desde sus ramas de entrada», y el recuadro del 2026-11-28 de ADR-0100 §2 dice que el backtest «entra en dos ramas». ENTRADA-ENERO-2024.md deja a esta rama, por decisión del consultor del 2026-11-29, comprobar que el libro trae todas las operaciones de los días grabados. Para que lo escrito y lo hecho coincidan:
> - Al final de ADR-0100 §2, un RECUADRO nuevo con fecha y rama, sin tocar el cuerpo ni el recuadro anterior:
>   «El vídeo de enero de 2024 entra por su propia rama, trabajo/video-enero-2024: ingesta, transcripción y el "Cuándo vale" de enero (los días grabados frente al libro, con dateStart, side, entryPrice e initialSL, y las condiciones), sin ninguna cifra de §3. El vídeo enseña resultados de operaciones de enero de 2024; esta rama los ve, no los copia ni los usa, y nada de lo commiteado los lleva, salvo lo que ADR-0021 §2 obligue a declarar en HOLDOUT-EXPOSICIONES. Como PREMISA-COSTES.yaml está fijado por su sha256, verlos no mueve ninguna cifra ni ninguna lectura de §4. Decisión del consultor del 2026-11-29, con la de Aleks de ordenar la rama.»
> - La frase de CLAUDE.md que nombra las ramas de entrada añade «y la del vídeo de enero de 2024, sin medidas».
> - «Impacto» de ADR-0100 y el `entra` de PREMISA-COSTES.yaml, que está fijado por su sha, siguen diciendo dos ramas: no se tocan, y el recuadro manda (como en F39t).
>
> LA APERTURA (además de lo de abrir-rama; todo ANTES del primer make check)
> - La fila de HOLDOUT del día. Si la rama no abre el 2026-11-29, su punto (1) es la declaración «escrita tarde para el 2026-11-29», con el texto del final de C:\Users\USER\Desktop\traslado-corpus-2026-11-29\ACTA.md (aquel día no había rama abierta: desviación de ADR-0021 §4, con el precedente de la fila del 2026-11-25). Si abre el 2026-11-29, ese texto va en la fila de hoy, sin «tarde».
> - El acta se copia tal cual a docs/validation/anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md. Solo ACTA.md, sin la subcarpeta trabajo\. Antes de copiarla, comprueba dos cosas:
>   · que no trae nombres de ficheros del corpus, ni fechas de días, ni resultados;
>   · que su C4 da los cuatro Read de G.8 negados (la carpeta «Backtest marzo 2026» y la imagen inventada, por la ruta del repo y por la de D:).
>   Si alguna no se cumple, PARADA. Es la fuente con la que la orden de cierre dará G.8 por HECHA; en esta rama, G.8 y la hoja de ruta no se tocan.
>
> LO QUE SE PUEDE MIRAR (CLAUDE.md, «Que se puede mirar y que no»; ADR-0100 §2)
> - Enero de 2024 es construcción para la premisa. En la fase 0 se comprueba:
>   · que 1 está en cases.holdout.meses_libres (se espera [1, 4, 7, 8]);
>   · que casos_reservados(repo) y casos_ocultos(repo) no tienen ningún día de 2024, contando y sin imprimir ids;
>   · que la guardia deja leer «Backtest enero 2024/» (2024-01 está en MESES_DE_DESARROLLO desde F39t).
> - EL TEXTO SE LEE SOLO POR LA CLI FILTRADA: uv run botsito corpus transcript show --video v22 --t0 … --t1 …, kb find y kb at. Nunca Read, Grep, cat ni guiones propios sobre data/transcripciones/ (la regla de trabajo/video-julio). Di cuántos segmentos ocultó la cuarentena y por qué motivo, sin el texto. La cuarentena por condición no tapa «2024», pero sí toda fecha numérica, todo día de la semana con número («martes 9»), los meses no libres y el segmento anterior y el siguiente (cuarentena.py:288-325). Si eso deja sin situar los días, no se rodea: lo dice F2.
> - La CLI no filtra los resultados que el trader dice en voz. Lo que se cite de la transcripción va sin ellos: ni R, ni USD, ni «gané/perdí» con cifra.
> - FOTOGRAMAS (lección de F38u y de v13): solo por un instante localizado antes, por la voz o por un fotograma ya abierto que sitúe el replay en enero de 2024. Nunca en el arranque de la grabación (la lista de sesiones de FX Replay puede enseñar otros backtests), ni en el final si la voz no lo sitúa (puede haber una vista de Analytics), ni por muestreo (ADR-0038).
>   · Se abren con uv run botsito corpus frames show --video v22 --t h:mm:ss [--n N] y Read sobre la ruta que imprime.
>   · Antes de abrir uno, comprueba con transcript show que no hay ningún segmento oculto en ±30 s. Si lo hay, ese instante no se abre y se apunta.
>   · Ninguna vista de Analytics, ni panel de estadística, ni panel de cuenta o saldo, de ningún mes; tampoco si la voz habla de estadísticas, del resultado del mes o del saldo.
>   · Si, aun así, un fotograma trae un agregado, se cierra y se declara el mismo día con sus cifras en HOLDOUT-EXPOSICIONES (ADR-0021 §2 y ADR-0038 §2); ninguna se usa. Es el único sitio donde una cifra de resultado puede quedar escrita.
>   · Las velas de contexto de otros meses, a la izquierda de un gráfico de enero de 2024, se pueden ver: no se describen, no se usan y se declaran en la fila del día (respuesta del consultor a la PARADA 1 de video-julio, punto 0).
>   · Si el cursor del replay está en otro mes o año, o hay marcas del trader sobre otro mes, se cierra, no se describe y se apunta el instante.
>   · Si el trader opera o comenta en voz operaciones de otro mes, PARADA: el tramo puede tener que ir a tramos_no_citables.yaml, y lo decide el consultor. Si entra un tramo, recuerda test_guardia_claude.py::test_los_tramos_del_repo_real.
> - RESULTADOS: el vídeo los enseña en el saldo, en las posiciones cerradas y en los avisos de cierre. No se copian, no se cuentan y no se usan, ni en el informe ni en este cuadro.
>   · De un aviso de FX Replay solo se usa la entrada y el tamaño; NUNCA el precio de cierre, que es P de §3.
>   · Las tablas commiteadas llevan día, sesión, dirección, minuto, categoría y Δ de la entrada en puntos frente al libro, pero no los precios de entrada ni de stop: entre los dos darían D de §3.
>   · La fila de cada día declara que se abrieron fotogramas que pueden enseñar el resultado de operaciones de enero de 2024, sin cifras.
> - Las siete capturas de Analytics de C:\Users\USER\Desktop\backtest-costes-2024\ quedan EXCLUIDAS: no se abren, no se copian y no se tocan, y el informe lo dice (herencia de F39t).
> - HOLDOUT-EXPOSICIONES lleva una fila por cada día de trabajo de la rama, escrita ANTES del primer make check de ese día. Cada make check lee el M1 de marzo y calienta con el de junio (Technical Debt). Cada fila dice lo de enero de 2024 que se leyó ese día.
>
> LO QUE TIENE QUE HACER ALEKS (pídeselo en la fase 0, que no para por esto; lo que falte para en su punto)
> - Darte el drive_id del vídeo. Lo está subiendo a «botsito copia a4/Backtest enero 2024». Hace falta porque un vídeo con drive_id null se tiene por sesión, y test_cuarentena.py rompe si no está en SESIONES_EN_CUARENTENA (cuarentena.py:44-53 y :68-76; v11 es un backtest con drive_id).
> - Copiar el vídeo C:\Users\USER\Desktop\backtest-costes-2024\2026-11-27 17-43-40.mp4, sin renombrarlo, a corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/. Lo hace con el comando que le des para «!», cuando acabe el make check de la apertura, y solo el vídeo.
> - Si ya tiene las capturas de los mensajes del trader («paró el 29», y la línea de que nunca hizo enero ni julio de 2024 en backtest, D6), entran a «Mensajes del trader» con su sha256 y el literal que dé Aleks, sin que la sesión las abra, como en CONTRASTE-TRADER. Si no las tiene, no para nada.
> - Lanzar con «!» los guiones de tus anexos. Desde F39t, la guardia niega a la sesión todo guion que cambie sys.path con la raíz por argumento. Escríbelos así desde el principio, con la raíz y la salida por argumento, y dale el comando exacto.
>
> FASE 0 (skill fase-cero, con el agente auditor-encargo sobre este encargo; no se escribe en el repo salvo la apertura y D0)
> 0.1 La base y lo de enero de arriba. El vídeo, sin abrirlo: bytes, sha256 y ffprobe (resolución, fps y duración). Tienen que coincidir con ENTRADA-ENERO-2024.md §0.3: 8 466 951 917 bytes, sha256 b3d2df593e93ec084ebdd7f52b9f239be9af9a5237a3e0e9fb5e75c79eb4f842 y 10 979,97 s. Se miran primero en el Escritorio y, tras la copia de Aleks, dentro del corpus. Si no coinciden, PARADA.
> 0.2 Antes de usar cada herramienta o salida, escribe qué campos da, medido sobre una ejecución (lección de F38t):
>   · transcript show y frames show, sobre un vídeo ya registrado y legible (v11), no sobre v22;
>   · corpus transcribe y frames extract (sus opciones, incluidas --ensayo y las de VAD de VAD-JULIO.md, «D1 y D2 · El código»);
>   · corpus/libro.py filas_de_los_dias con las cuatro cabeceras, después del commit de D0;
>   · el esquema de una entrada de fuentes.yaml, copiando la forma de v11.
> 0.3 Qué cambia al registrar un vídeo, una transcripción y una extracción: qué tests o guardias cuentan o listan vídeos, transcripciones o fotogramas; qué regenera corpus inventory; y si cambia ficheros_con_ocultos.
> 0.4 El espacio. Los fotogramas van a data/fotogramas/, en C:, que tiene unos 33 GB libres. Estima los de v22 con du sobre data/fotogramas/<v> de un vídeo con la misma resolución que v22 (v11-v14 son 1280×720; de v15 en adelante, 1920×1080), en bytes por hora, y mide el libre de C: con df. Si al extraer quedarían menos de 15 GB libres, PARADA con la cifra antes de F1.
> 0.5 Herencias: busca «rama del vídeo», «vídeo de enero», «video-enero», «Cuándo vale» y «backtest-costes-2024» en PROJECT_STATE, el final de HISTORIA, docs/validation/ENTRADA-ENERO-2024.md, docs/adr/0100-*.md, docs/plan/HOJA-DE-RUTA.md (R4.10) y knowledge/corpus/fuentes.yaml. Todo lo que se deje a esta rama entra, o se dice por qué no. Las conocidas:
>   · ENTRADA-ENERO-2024.md, «Para la orden de cierre», y el añadido del consultor del 2026-11-29 en D5 (el libro cuenta del 2 al 29; esta rama comprueba que trae todas las operaciones de esos días);
>   · las siete capturas excluidas;
>   · el acta del traslado y su declaración;
>   · en ADR-0100 §3, si la plataforma aplica el spread en los precios: lo pide F4.
> 0.6 El tiempo. En los vídeos de backtest de julio, el factor medido fue 0,06 (VIDEO-JULIO.md, §1), no el 0,20-0,32 de las sesiones: estima v22, que dura 3 h 3 min. Da también el PICO DE MEMORIA del make check de la apertura.
> Si todo cuadra, NO pares: escribe la fase 0 en el informe y sigue. PARADA solo si algo no cuadra, o por 0.1 o 0.4, con la decisión que necesitas y tu recomendación.
>
> F1 · LA ENTRADA DEL VÍDEO Y SU TRANSCRIPCIÓN
> - La entrada v22 en fuentes.yaml lleva:
>   · el fichero bajo «Material adicional de su operativa/Backtest enero 2024/»;
>   · el drive_id de Aleks, los bytes y fecha_grabacion "2026-11-27", por el creation_time;
>   · un comentario de PROCEDENCIA: backtest de enero de 2024 con costes (ADR-0100 §2), que llegó con el libro y siete capturas de Analytics, excluidas;
>   · una naturaleza provisional, que F2 pone al día con lo comprobado.
>   Con ella entra el párrafo de la subcarpeta, y después se corre corpus inventory.
> - Luego, uno a uno, nunca dos a la vez ni mientras corre un make check (si los lanzas en segundo plano, arranca Claude Code con CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1):
>   uv run botsito corpus transcribe --video v22
>   uv run botsito corpus frames extract --video v22
>   uv run botsito corpus transcript check
>   uv run botsito corpus frames check
> - Si la guardia niega algo legítimo, no se rodea: PARADA con el comando exacto, y lo lanza Aleks con «!».
> - Los manifiestos nuevos van en su commit, sin editar.
> - Fuera de git, para Aleks, en la carpeta de trabajo: SHA256SUMS-v22.txt, con cada fichero de data/transcripciones/v22, su ruta y su sha256. El informe dice dónde está y cuántas líneas tiene.
> - LOS HUECOS SIN TEXTO. Copia esta regla al informe antes de medir: con silencedetect=noise=-50dB:d=30 sobre el vídeo entero (GUARDIA-FFMPEG.md), cada hueco de 5 minutos o más sin texto es «silencio» si al menos la mitad de su duración cae en silencios; si no, «voz que el ASR se saltó». Como control, la misma medida sobre v11. Si la guardia niega el comando, lo lanza Aleks con «!». Si sale «voz que el ASR se saltó» en algún hueco, PARADA: retranscribir lo decide el consultor (con --reemplaza-a, como VAD-JULIO). Si no, el informe dice dónde no habla el trader.
>
> F2 · QUÉ DÍAS GRABA EL VÍDEO
> Por instante y en orden, los días de enero de 2024 que el trader opera o comenta, con el instante en que empieza cada uno. Salen de la transcripción filtrada y, donde la voz no baste, de fotogramas localizados con la fecha del replay en pantalla. Contrástalo con D5: el libro trae filas del 2 al 29; el 1 es festivo y el 30 y el 31 no se grabaron, según Aleks.
> - Un día del 2 al 29 con filas que no aparece en el vídeo, o un día del vídeo sin filas: se dice, y no es PARADA.
> - Un día que no se puede situar porque la cuarentena lo tapa: es NO LOCALIZABLE. Si los NO LOCALIZABLES pasan de tres días, PARADA con el recuento, sin rodear la cuarentena: lo decide el consultor.
>
> F3 · EL VÍDEO FRENTE AL LIBRO (el primer «Cuándo vale»)
> Antes de comparar, copia al informe este criterio, que fija el consultor. Es el de VIDEO-JULIO §3.2, el que sirvió en julio después de la PARADA 3; no el de su F3 original, que pedía leer el stop. La unidad son las filas del libro del 2 al 29 (93).
> - COINCIDE: mismo día, misma dirección y la hora en el mismo minuto que dateStart, leída en el eje del gráfico junto a la caja o la marca del trader. El libro y el gráfico están los dos en Europe/Madrid, UTC+1 en enero (D3 y ADR-0069). Además, la entrada del aviso de FX Replay («Stop order executed», o la entrada de un «Closed») a 3 puntos o menos de entryPrice: es tolerancia_entrada_puntos de criterio_fidelidad.yaml, usada aquí solo como tolerancia de lectura.
> - APARECE SIN ENTRADA LEGIBLE: día, dirección y hora por la marca del trader (caja de posición, «be», niveles) o por su voz, sin cifra de entrada. Antes, busca su aviso en los segundos en que el trader dice «loss», «win», «B» o «break even».
> - NO APARECE: la sesión del día se ve en el vídeo y la operación no tiene caja, marca ni voz a su hora.
> - NO LOCALIZABLE: el día no se puede situar (F2).
> - CONTRADICE: aparece con otra dirección, en otro minuto o con la entrada a más de 3 puntos.
> - El stop: «no legible», salvo que un aviso lo traiga. Si lo trae, se apunta solo si casa con initialSL, sin escribir ninguna de las dos cifras.
> - La hora a ojo: se lee al minuto solo si el eje tiene marcas cada pocos minutos. Si no, es «hora compatible», y esa operación no puede ir a COINCIDE.
> - Aparte, sin resolverlas: las operaciones que el vídeo enseña llenadas y que no tienen fila en el libro.
> Regla de lectura, escrita antes de mirar:
> - Esta parte de «Cuándo vale» está COMPROBADA si se cumplen las tres:
>   · ninguna operación del vídeo queda sin fila;
>   · ninguna fila CONTRADICE;
>   · ninguna fila de un día que el vídeo enseña está en NO APARECE.
> - Las filas de los días NO LOCALIZABLES no cuentan como comprobadas ni como fallidas: se listan por día, y en la PARADA final el consultor decide si esos días entran en §3. Lo decide solo por la cobertura: no hay ningún resultado a la vista.
> - Si hay operaciones del vídeo sin fila, o filas en CONTRADICE o en NO APARECE, se dice con su lista y la rama sigue. La lectura (comprobada, o qué falta; ADR-0100 §2 prevé «no válida») la decide el consultor en la PARADA final.
> Primero, un piloto con el primer día que sitúe la voz. Si se localizan al menos dos filas en COINCIDE o en APARECE, sigue con el mes entero; si no, PARADA con lo que viste y una propuesta.
> Los guiones van en docs/validation/anexos/VIDEO-ENERO-2024/, con su salida y sin precios.
>
> F4 · LAS CONDICIONES (el segundo «Cuándo vale»)
> Para cada una, dónde se ve (fotograma con su instante, o voz citable con su h:mm:ss) o que no se ve:
> - datos de OANDA;
> - spread de 0,2 pips, y si FX Replay lo aplica en los precios de llenado (ADR-0100 §3: si no lo aplica, la rama de julio restará 0,2 pips);
> - comisión de 5 USD por lote de ida y vuelta;
> - lote para arriesgar el 0,5 % en cada operación.
> Solo por voz o por un fotograma localizado de la configuración de la sesión de replay o del ticket de la orden; nunca de un panel de cuenta, del saldo ni de Analytics.
> - Si alguna no se ve, no se deduce: se dice.
> - El lote no se calcula con tamaño × D, porque D es de §3. Si crees que hace falta (o una columna del libro que no sea de resultado), PARADA ANTES de calcular o de pedir nada al lector, con qué y por qué. Lo decide el consultor.
> - Lo que siga sin verse se lo pedirá Aleks al trader: la configuración de la sesión, recortada, sin el panel de cuenta.
>
> F5 · CANDIDATAS A EVIDENCIA
> Los tramos de v22 que sostendrían una regla o una respuesta (por ejemplo, el porqué de un descarte o de no operar un día), con su h:mm:ss. No se crea ningún ítem: el consultor decide en la PARADA final. Recuerda que, por ADR-0100 §2, estos meses no entran en el arnés ni en la fidelidad salvo por otro ADR.
>
> INFORME: docs/validation/VIDEO-ENERO-2024.md (plantilla _template.md). Lleva:
> - la base, D0, la apertura y la fase 0;
> - la transcripción: id, segmentos y ocultos por motivo;
> - F1 a F5 con sus tablas, sin resultados ni precios;
> - lo que NO cambia, medido con git diff main --stat;
> - las exposiciones de cada día;
> - los make check de la rama: exit, passed, SELLO y PICO DE MEMORIA;
> - las propuestas para la orden de cierre, comprobadas en un clon contra tests/unit/test_hoja_de_ruta.py y los tests que leen PROJECT_STATE.md (como F39t):
>   · el texto de F en la Next Action (enero de 2024, ingerido y comprobado con el vídeo);
>   · el Estado de R4.10;
>   · G.8 HECHA, con el acta del anexo como fuente;
>   · las líneas de Technical Debt que salgan.
> Commits en el orden de CLAUDE.md: estadiar → make check > make-check.log 2>&1 → leer exit 0, ningún failed y la línea SELLO → commit. Nunca --no-verify. Los mensajes, escritos con Write y git commit -F. Nada escribe mientras corre make check.
>
> AL TERMINAR: el agente revisor (.claude/agents/revisor.md), con el alcance de este encargo. Sobre todo, que ningún texto commiteado lleve resultados ni precios de entrada, stop o cierre de enero de 2024, salvo lo que obligue ADR-0021 §2 en HOLDOUT, ni nada de las capturas excluidas más allá de lo ya publicado. Su informe va tal cual al final del tuyo, con lo hecho con cada hallazgo.
> Después, PARADA final con lo que tiene que decidir el consultor:
> - la lectura de F3 y de F4 para «Cuándo vale» (comprobada, o qué falta);
> - los días NO LOCALIZABLES;
> - las candidatas de F5;
> - si hace falta retranscribir;
> - cualquier desviación.
> Termina con «Rama lista para revisión, NO cerrada». No se cierra nada sin la orden de Aleks.

## Respuesta del consultor: v22 sin voz (2026-11-30), tal cual

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR (2026-11-30): v22 NO TIENE VOZ. Sustituye a la respuesta a la PARADA 1 si te llegó, y a la orden de parar F2 y F3. Cópiala tal cual al informe, en una sección «Respuesta del consultor: v22 sin voz», y aplícala punto por punto.
>
> 0. LO QUE OYÓ ALEKS (2026-11-30, hacia las 09:15 de Lima): en v22 solo suena música de fondo en todo el vídeo; la voz del trader, solo en los primeros segundos. Va al informe con esa fecha y hora, como lo oído por Aleks. Aleks te dirá si miró la pantalla mientras escuchaba; lo que diga va también a la fila de HOLDOUT de hoy.
>    - La transcripción registrada de v22 es texto del ASR sobre música, no palabras del trader. No localiza nada (ADR-0038) y no es evidencia.
>    - F2, F3, F4 y F5 quedan parados en esta rama. No abras ningún fotograma más. Dime cuántos abriste, en qué instantes, con qué los localizaste y qué viste, sin resultados ni precios, y decláralos en la fila de HOLDOUT de hoy.
>
> 1. LA DECISIÓN DE ALEKS (2026-11-30). ADR-0100 §2 pone entre las condiciones «graba en vídeo y con su voz las sesiones enteras», y «Cuándo vale» pide que se vean. Para enero de 2024 se cumple así:
>    - El trader grabará un vídeo aparte, de alrededor de una hora, que comenta encima de su grabación original:
>      · v22 en pantalla, con el contador de tiempo a la vista;
>      · día por día y sin saltarse ninguno;
>      · cada operación con su día, su hora y su dirección, y los descartes con su porqué;
>      · sin decir resultados;
>      · al principio, la configuración de la sesión (spread y comisión), sin el panel del saldo.
>    - Ese vídeo entra por su propia rama, trabajo/voz-enero-2024, y solo sirve para dos cosas: localizar instantes de v22 (con su voz y el contador a la vista) y comprobar el «Cuándo vale» de enero (el libro completo y las condiciones).
>    - Se graba después de la sesión y sabiendo los resultados, así que no es evidencia de reglas: ningún ítem de evidencia ni ningún fb- sale de él.
>    - Julio de 2024 se grabará con voz en directo, como pide el ADR.
>    Escríbelo en un RECUADRO nuevo al final de ADR-0100 §2, con fecha 2026-11-30, que diga que es decisión de Aleks. No toques el cuerpo ni los recuadros anteriores. Si el recuadro del 2026-11-29 lleva la frase «siguen diciendo dos ramas», corrígela allí mismo, porque aún no está en main: «Impacto» y el `entra` de PREMISA-COSTES.yaml dicen una sola rama. La frase de CLAUDE.md que nombra las ramas de entrada añade «y la de la voz de enero de 2024, que solo localiza y comprueba». Todo en un commit propio, con su make check.
>
> 2. v22 EN fuentes.yaml. La naturaleza de v22 dice, con hechos y sin «provisional»:
>    - es el backtest de enero de 2024 con costes, sin voz: solo música de fondo, y la voz del trader solo en los primeros segundos (escuchado por Aleks el 2026-11-30);
>    - su transcripción es del ASR sobre música y no se cita ni localiza;
>    - los días y las operaciones se comprueban con el vídeo de voz de trabajo/voz-enero-2024.
>    Y una línea de Technical Debt para PROJECT_STATE en el cierre: «la transcripción de v22 es texto del ASR sobre música; kb find y transcript show la devuelven; no se cita ni localiza (fuentes.yaml, v22)». Antes de proponerla, mide si kb find devuelve segmentos de v22, solo el recuento y sin texto.
>
> 3. LA RAMA SE CIERRA CON LO QUE TIENE: la apertura, el acta del traslado, D0, la fase 0, F1 (v22 registrado, su transcripción y sus 10 980 fotogramas) y lo de los puntos 1 y 2. F2 a F5 pasan a trabajo/voz-enero-2024.
>    En el informe, las propuestas para la orden de cierre, comprobadas en un clon contra tests/unit/test_hoja_de_ruta.py y los tests de PROJECT_STATE (como F39t):
>    - El texto de F: enero de 2024 entrado y con su vídeo registrado sin voz; el vídeo de voz (alrededor de una hora, sobre la grabación original) entra por trabajo/voz-enero-2024; julio de 2024, pendiente, con voz en directo.
>    - El Estado de R4.10, con lo mismo.
>    - G.8 HECHA, con el acta del anexo como fuente.
>    - La línea de Technical Debt del punto 2 y las que salgan.
>    - Para ERRORES-RECURRENTES, como «Error del consultor, apuntado también»:
>      (a) la regla de huecos de F1, sin la condición de volumen y sin medir el fondo; repite la lección (a) de VAD-JULIO. Lección: antes de fijar un umbral sobre el audio de un vídeo nuevo, se mide su fondo con un control del mismo vídeo;
>      (b) la frase de D0 «siguen diciendo dos ramas», contraria a lo que dijo el auditor del consultor. Lección: lo que corrige un auditor se copia tal cual;
>      (c) ni el encargo de entrada-enero-2024 ni este pidieron que alguien escuchara un minuto del vídeo antes de transcribirlo, y una hora de GPU y un día de rama se fueron en un vídeo sin voz. Lección: al recibir un vídeo de backtest, Aleks escucha un minuto, solo el audio, antes de su rama.
>
> 4. AL TERMINAR: make check sellado en cada commit; el revisor con el alcance de esta respuesta y del encargo, sobre todo que nada commiteado lleve resultados, precios ni texto de la transcripción de v22; su informe tal cual al final del tuyo. Termina con «Rama lista para revisión, NO cerrada».
