# VIDEO-ENERO-2024 · El vídeo del backtest con costes de enero de 2024 y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/video-enero-2024`. Estado: EN CURSO. D0, la fase 0, F1 a
> F5, lo que no cambia, las exposiciones de cada día, los make check de la rama, las propuestas
> para la orden de cierre y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/video-enero-2024`, abierta el 2026-11-29 desde `main` en b59fd327 (el commit de
estado sobre el merge 9d89563f del tag `stable/F39t-entrada-enero-2024`). Encargo:
`docs/encargos/trabajo-video-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `b59fd3275d76e3b14b6dac30acad43a0a2914533`, dos veces.
- `git rev-parse "stable/F39t-entrada-enero-2024^{commit}"` = `git rev-parse main^1` =
  `9d89563fb44b6ee74b07fc6278552653fe10a283`. El tag está en origin (`git ls-remote --tags origin
  stable/F39t-entrada-enero-2024`: objeto `fe06a684…`) y es el último `- Tag: ` de HISTORIA.
- CI de `main` sobre `b59fd327…`: check-run `python`, `completed` / `success`, run 46332869529
  (job 141566483842), el que informó Aleks.
- `git branch --list -a`: solo `main` (y `origin/main`); `git ls-remote --heads origin`: solo
  `refs/heads/main`.

## La apertura

- El acta del traslado del corpus, copiada tal cual a
  `anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md` (solo `ACTA.md`, sin la subcarpeta
  `trabajo\`). Antes de copiarla se comprobaron las dos cosas del encargo:
  - no trae nombres de ficheros del corpus, fechas de días ni resultados. Lo que tiene de `.png`
    es «imagen inventada (`.png`)», y sus fechas son de trabajo: 2026-11-20, 2026-11-25 y
    2026-11-29;
  - su C4 da los cuatro Read de G.8 negados (exit 2): la carpeta «Backtest marzo 2026», con
    R_SIN_ABRIR, y la imagen inventada, con R_CAPTURA, por la ruta del repo y por la de D:.
- La rama abre el 2026-11-29, así que la declaración del traslado va en la fila de hoy de
  `HOLDOUT-EXPOSICIONES.md`, sin «tarde».

## D0. La rama, dicha en el ADR (commit propio, antes de leer nada de enero de 2024)

- **ADR-0100 §2**: un RECUADRO nuevo del 2026-11-29 al final de §2, después del recuadro del
  2026-11-28, con el texto del encargo tal cual. El cuerpo y el recuadro anterior no se tocan.
- **`CLAUDE.md`**: la frase que nombra las ramas de entrada de los meses de 2024 (`:163-167`)
  añade «y recuadro del 2026-11-29: y la del vídeo de enero de 2024, sin medidas».
- **Lo que no se toca**: «Impacto» de ADR-0100 y el `entra` de `docs/plan/PREMISA-COSTES.yaml`,
  que está fijado por su sha256. Manda el recuadro, como en F39t. **Corrección del 2026-11-30**
  (auditor, fase 0.7, #18): el encargo dice, y este punto copió en e0c2e32e, que esos dos sitios
  «siguen diciendo dos ramas». No es así: dicen UNA, «su propia rama» (`ADR-0100:273`;
  `PREMISA-COSTES.yaml:27`), como ya escribió ENTRADA-ENERO-2024.md:782-783. El ADR y el yaml no
  cambian. Lo único que se corrige es esta frase del informe.

## 0. Fase 0 (2026-11-29 y 2026-11-30)

### 0.1 La base y lo de enero de 2024

- La base: arriba, comprobada al abrir.
- **El vídeo, sin abrirlo**:

| | Escritorio (`backtest-costes-2024\`) | Corpus (`Backtest enero 2024\`, a través de la unión a D:) | ENTRADA-ENERO-2024.md §0.3 |
|---|---|---|---|
| Bytes | 8 466 951 917 | 8 466 951 917 | 8 466 951 917 |
| sha256 | `b3d2df59…f842` | `b3d2df59…f842` | `b3d2df593e93ec084ebdd7f52b9f239be9af9a5237a3e0e9fb5e75c79eb4f842` |
| Duración (ffprobe) | — | 10 979,966667 s (vídeo) y 10 979,904 s (audio) | 10 979,97 s |

  Otros datos de `ffprobe`: h264 de 1280×720 a 30/1 fps y una pista aac;
  `creation_time=2026-11-27T16:43:40.000000Z`; `encoder=OBS Studio (33.0.3)`. **Coincide**: no
  hay PARADA. La copia la hizo Aleks con «!» el 2026-11-29, después del make check de la apertura
  (`cp … "…\Backtest enero 2024\2026-11-27 17-43-40.mp4"`, exit 0). El primer intento falló por la
  barra final antes de la comilla (`\"`), y no copió nada.
- **Enero de 2024 es construcción para la premisa.** Lo comprueba un guion de la carpeta de
  trabajo, fuera del repo, que solo imprime recuentos:
  - `meses_libres(repo)` = `[1, 4, 7, 8]`;
  - `casos_reservados(repo)`: 34 en total, los 34 con la forma `caso-<par>-AAAA-MM-DD`, y 0 de
    2024;
  - `casos_ocultos(repo)`: lo mismo, 34 y 0.
- **La guardia** deja leer «Backtest enero 2024/». Tres Read simulados por stdin (la carpeta, el
  vídeo y el libro) salen con exit 0.

### 0.2 Qué da cada herramienta (medido)

- **`corpus transcript show --video v11 --t0 0:05:00 --t1 0:05:30`**: una cabecera
  `# <transcripcion_id> · capa corregida · t0-t1 (margen 0 s)` y, debajo, cada segmento que toca la
  ventana como `[h:mm:ss.mmm] <texto>`, FILTRADO. El instante es el de inicio del segmento, que
  puede caer antes de t0: el de esa ventana empieza en 0:03:06.510. Si hay ocultos, al final sale
  el resumen con los motivos a, b o c (VIDEO-JULIO.md §0.2). La CLI no da el submotivo de c. Esta
  ventana no tenía ninguno.
- **`corpus transcript show` sin `--video`** (para ver `--help`): la guardia lo niega como «imprime
  la transcripcion cruda». Las opciones salen de VIDEO-JULIO.md §0.2 y de la ejecución de arriba.
- **`corpus frames show --video v11 --t 0:05:10 --n 2`**: una cabecera
  `# <fotogramas_id> · h:mm:ss (ms)` y, por fotograma, `fr-<id>/<t_ms>` TAB `h:mm:ss.000` TAB
  origen (`regular`) TAB la ruta del PNG (`data/fotogramas/<v>/png-1fps/<ms con 9 cifras>.png`).
  Después, el segmento de la transcripción que cubre el instante. La etiqueta dice «(cruda)», pero
  es el texto filtrado por la CLI (`cuarentena.py`, la única fuente). No se abrió ningún PNG.
- **`corpus transcribe --help`**: `--video`, `--motor {faster-whisper,falso}`, `--modelo`,
  `--dispositivo {cuda,cpu}`, `--compute-type`, `--objetivo-s`, `--min-s`, `--max-s`,
  `--reemplaza-a`, `--sin-vad`, las seis `--vad-*` de VAD-JULIO.md (D1: `threshold`,
  `neg-threshold`, `min-speech-duration-ms`, `max-speech-duration-s`, `min-silence-duration-ms`
  y `speech-pad-ms`) y `--ensayo` (D2: la cruda en `data/transcripciones/<video>/ensayo-*`, sin
  registrar). Por defecto: `large-v3`, `cuda`, `int8_float16` y `vad_filter` con los valores de
  faster-whisper.
- **`corpus frames extract --help`**: `--video` y `--reemplaza-a`.
- **`corpus/libro.py`, `filas_de_los_dias`**, después del commit de D0, por
  `anexos/VIDEO-ENERO-2024/filas_enero_2024.py`. La raíz y las dos salidas van por argumento, y
  como no cambia `sys.path` lo ejecutó la sesión. Pide la pestaña `Analytics`, las cuatro
  cabeceras (`dateStart`, `side`, `entryPrice`, `initialSL`) y los días del 2 al 29 en
  `huso_operativa` (Europe/Madrid). Lo que dio:
  - 93 filas en 20 días, como D5;
  - cada fila devuelta trae las claves `_dia`, `_instante_utc`, `_orden`, `dateStart`,
    `entryPrice`, `initialSL` y `side`;
  - `dateStart` tiene la forma `AAAA/MM/DD HH:MM:SS`.

  El resumen commiteado (`anexos/VIDEO-ENERO-2024/filas-enero-2024.txt`) lleva por fila el día,
  la hora, la sesión por la hora y el lado. Ningún precio. La tabla con entrada y stop va a un
  fichero de trabajo FUERA del repo: el guion se niega a escribirla dentro, y no se commitea.
- **El esquema de una entrada de `fuentes.yaml`**, copiado de v11 (`fuentes.yaml:122-130`):
  `video_id`, `fichero` (relativo a `raiz: corpus/Estrategia del trader`), `drive_id`, `bytes`,
  `fecha_grabacion` y `naturaleza`. Lo que no cabe en el esquema va en un comentario de
  PROCEDENCIA (v21, `:308-315`).

### 0.3 Qué cambia al registrar un vídeo, una transcripción y una extracción

- **`tests/unit/test_inventario.py:171`** espera los vídeos v1 a v21 (`range(1, 22)`). Con v22 en
  `fuentes.yaml` rompe, así que se pone al día (`range(1, 23)`) en el commit de F1, y el contrato
  se amplía a ese test en el mismo commit.
- **`test_cuarentena.py::test_la_lista_cuadra_con_fuentes`**: v22 lleva `drive_id`, así que no
  es una sesión y no va a `SESIONES_EN_CUARENTENA` (`cuarentena.py:51-53`, `:68-76`). La lista no
  cambia. Lo mismo vale para la copia de la guardia (`test_guardia_claude.py:152-165`).
- **`test_transcripcion_vad.py`**: compara las huellas de los 28 manifiestos de `HUELLAS_MAIN` y
  no enumera los demás (`:160-179`), así que un manifiesto nuevo no lo rompe.
- **`corpus inventory`**: regenera `manifest.yaml` con el vídeo nuevo (su sha256, duración, audio
  y dimensiones) y el resumen de `material_adicional`. Su diff va en F1.
- **`ficheros_con_ocultos`**: lo recalcula `test_la_lista_de_la_guardia_es_la_que_se_calcula` en
  cada make check (VIDEO-JULIO.md §0.3). El informe cita solo texto filtrado, sin formato de
  salida de medición. El auditor lo contrasta (0.7).

### 0.4 El espacio

- `df -B1 /c`: 33 278 840 832 bytes libres el 2026-11-30, antes de extraer.
- v22 es de 1280×720, como v11-v14, que ocupan en `data/fotogramas/` (por `du -sb`):

  | Vídeo | Bytes por hora |
  |---|---|
  | v11 | 0,71 GB/h |
  | v12 | 0,76 GB/h |
  | v13 | 0,76 GB/h |
  | v14 | 0,73 GB/h |

  Para v22 (3,05 h) salen unos 2,3 GB. Con el peor caso de 1920×1080 (v18, 2,24 GB/h) serían unos
  6,8 GB. En los dos casos quedan más de 26 GB libres, por encima de los 15 GB del umbral: **no hay
  PARADA**.

### 0.5 Herencias

Se buscaron «rama del vídeo», «vídeo de enero», «video-enero», «Cuándo vale» y
«backtest-costes-2024» en `PROJECT_STATE.md`, el final de HISTORIA, `ENTRADA-ENERO-2024.md`,
ADR-0100, R4.10 y `fuentes.yaml`.

| Herencia | Dónde | Entra |
|---|---|---|
| El libro cuenta del 2 al 29, y esta rama comprueba que trae todas las operaciones de esos días | `ENTRADA-ENERO-2024.md` D5, añadido del consultor del 2026-11-29; «Para la orden de cierre» | F2 y F3 |
| Las siete capturas de Analytics de `backtest-costes-2024\`, excluidas | `ENTRADA-ENERO-2024.md` §R, añadido del 2026-11-28; «Para la orden de cierre»; R4.10 | No se abren, no se copian y no se tocan. Esta rama solo las nombra (`fuentes.yaml`, la entrada v22 y el párrafo de la subcarpeta) |
| El acta del traslado y su declaración | encargo | En la apertura: el anexo y la fila del 2026-11-29 |
| Si la plataforma aplica el spread en los precios | ADR-0100 §3:114-115 | F4 |
| La captura del mensaje del trader de que paró el 29, y la línea de que nunca hizo enero ni julio de 2024 | D5 y D6 de ENTRADA-ENERO-2024.md | Pedidas a Aleks en la fase 0. Si no llegan, no paran nada |

En `PROJECT_STATE.md` (solo la rama abierta), al final de HISTORIA y en `fuentes.yaml` no había
ninguna más.

### 0.6 El tiempo y la memoria

- Con el factor medido en los backtests de julio (0,06; VIDEO-JULIO.md §1), la transcripción de
  v22 (3 h 3 min) costaría unos 11 minutos de GPU. La extracción, unos minutos.
- PICO DE MEMORIA del make check de la apertura: 576 MiB en `test`, y 577 MiB el de D0.

## 1. F1 · La entrada del vídeo y su transcripción (2026-11-30)

### 1.0 La regla de los huecos sin texto, copiada del encargo ANTES de medir

> Con silencedetect=noise=-50dB:d=30 sobre el vídeo entero (GUARDIA-FFMPEG.md), cada hueco de 5
> minutos o más sin texto es «silencio» si al menos la mitad de su duración cae en silencios; si
> no, «voz que el ASR se saltó». Como control, la misma medida sobre v11. Si la guardia niega el
> comando, lo lanza Aleks con «!». Si sale «voz que el ASR se saltó» en algún hueco, PARADA:
> retranscribir lo decide el consultor (con --reemplaza-a, como VAD-JULIO). Si no, el informe dice
> dónde no habla el trader.

### 1.1 La entrada v22 y el inventario

- **`fuentes.yaml`** recibe la entrada v22:
  - `fichero`: «Material adicional de su operativa/Backtest enero 2024/2026-11-27 17-43-40.mp4»;
  - `drive_id`: `1oIPpt3uyiJtuNRmyKwvOW9B-s-iY_EKj`, el que dio Aleks el 2026-11-29 desde
    «botsito copia a4/Backtest enero 2024»;
  - `bytes`: 8466951917;
  - `fecha_grabacion`: "2026-11-27", por el `creation_time`;
  - un comentario de PROCEDENCIA: el backtest con costes de ADR-0100 §2, que llegó con el libro y
    con siete capturas de Analytics, excluidas;
  - una `naturaleza` PROVISIONAL, que F2 pone al día.

  En la descripción de «Material adicional de su operativa» entra además el párrafo «Subcarpeta
  "Backtest enero 2024"», como el de julio: el libro, el vídeo v22 y las siete capturas, que no
  están allí y no se abren.
- **`corpus inventory`**: exit 0. Termina con «`OK: manifiesto escrito · heredado_v2: 477
  ficheros, 117,626,282 bytes · material_adicional: 85 ficheros, 9,453,092 bytes · video_original:
  22 ficheros, 106,974,338,705 bytes`». El diff de `manifest.yaml` (13 líneas más y 2 menos) trae
  solo dos cambios:
  - el resumen de `video_original`, que pasa de 21 a 22 ficheros y de 98 507 386 788 a
    106 974 338 705 bytes;
  - la entrada de v22: 1280×720, audio, sus bytes, su `drive_id`, `duracion_s: 10979.967`,
    `fps: 30/1` y su sha256 `b3d2df59…f842`.

  Ningún otro fichero cambia.
- **`tests/unit/test_inventario.py:171`** pasa a `range(1, 23)` (fase 0.3), y el contrato se
  amplía a ese test.
- **`uv run botsito corpus check --hashes`**, después del inventario (auditor, H3; `make check`
  no lo corre): exit 0. Su salida es «`OK: el corpus coincide con el manifiesto (hashes)`», sin
  ninguna línea con ERROR.

### 1.2 La transcripción y los fotogramas

Uno a uno, en segundo plano, sin ningún make check a la vez. Claude Code iba arrancado con
`CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1`, comprobado con `env`.

| Paso | Resultado |
|---|---|
| `corpus transcribe --video v22` | exit 0. `OK: tr-v22-large-v3-int8-float16-f5053a55 (329 segmentos)`, en 18 fragmentos. Los segmentos por fragmento son 121, 83, 33, 22, 21, 0, 14, 1, 2, 0, 1, 7, 21, 1, 1, 1, 0 y 0. El manifiesto (`generado_el: 2026-11-30T05:50:14Z`) va sin editar |
| `corpus frames extract --video v22` | exit 0. `OK: fr-v22-a3e8745b (10980 fotogramas, 0 extra)`, que ocupan 1 424 143 393 bytes en `data/fotogramas/v22`. C: queda con 31 111 565 312 bytes libres. El manifiesto va sin editar |
| `corpus transcript check` | `OK: 29 transcripciones coherentes con el disco y el glosario` |
| `corpus frames check` | `OK: 22 extracciones coherentes con el disco; 3 obligatorios presentes` |

- **Tiempo:** no se midió el arranque, así que solo hay una cota: el manifiesto de la
  transcripción es de las 05:50:14 UTC (00:50 hora local), y la transcripción se lanzó después
  del commit de D0 y del inventario, ya pasada la medianoche. Costó menos de 50 minutos.
- **Ocultos (CLI filtrada, `transcript show` sobre el vídeo entero, salida fuera del repo):** 13 de
  los 329 segmentos, los 13 por el motivo c (material reservado o sin sortear: la cuarentena por
  condición). La CLI no da el submotivo (mes, fecha numérica, día de la semana con número,
  «backtest con mes» o vecino). Se leyeron los instantes, no el texto.
- **`SHA256SUMS-v22.txt`**, fuera de git, para Aleks: `C:\Users\USER\Desktop\SHA256SUMS-v22.txt`,
  con 44 líneas, una por fichero de `data/transcripciones/v22` (sha256 y ruta relativa al repo).
  Lo escribe un guion de la carpeta de trabajo, que hashea los bytes sin leerlos como texto.

### 1.3 Los huecos sin texto, con la regla de §1.0

- **Control, v11** (`silencedetect=noise=-50dB:d=30`, el `.mkv` entero, 21:00): **0 silencios**.
- **v22** (lo mismo, 3:02:59): **0 silencios**. `volumedetect` sobre el vídeo entero da
  `mean_volume` −20,1 dB y `max_volume` 0,0 dB. En VIDEO-JULIO §1.6, v11 daba −39,0 dB.
- **Los huecos**, por `anexos/VIDEO-ENERO-2024/huecos_v22.py`. El guion lee solo los `huecos` del
  manifiesto de la transcripción (sin texto) y los tiempos de `silencedetect`, y su salida es
  `anexos/VIDEO-ENERO-2024/huecos-v22.txt`. El manifiesto trae 27 huecos sin texto de más de 30 s,
  y 8 de ellos duran 5 minutos o más. Entre los 8 suman 1:39:22, más de la mitad del vídeo:

| Hueco | Desde | Hasta | Duración | En silencio | Etiqueta (regla §1.0) |
|---|---|---|---|---|---|
| 1 | 0:51:43 | 1:00:51 | 0:09:07 | 0 | voz que el ASR se saltó |
| 2 | 1:09:53 | 1:15:51 | 0:05:58 | 0 | voz que el ASR se saltó |
| 3 | 1:16:04 | 1:23:55 | 0:07:51 | 0 | voz que el ASR se saltó |
| 4 | 1:26:21 | 1:49:14 | 0:22:53 | 0 | voz que el ASR se saltó |
| 5 | 1:57:17 | 2:02:38 | 0:05:20 | 0 | voz que el ASR se saltó |
| 6 | 2:14:02 | 2:23:44 | 0:09:42 | 0 | voz que el ASR se saltó |
| 7 | 2:23:49 | 2:35:53 | 0:12:04 | 0 | voz que el ASR se saltó |
| 8 | 2:36:34 | 3:02:59 | 0:26:24 | 0 | voz que el ASR se saltó |

- **Por la regla, PARADA** (abajo): «Si sale «voz que el ASR se saltó» en algún hueco, PARADA».
- **Lo que la regla no puede distinguir aquí** (auditor, #48). Es la regla de VIDEO-JULIO §1.5 sin
  su segunda condición, la del volumen del hueco frente a una referencia. Con 0 silencios en el
  vídeo entero, igual que en v11, v13 y v14, cualquier hueco sale «voz que el ASR se saltó». El
  control sobre v11 da «ninguno» y no calibra nada.
- **Lo que mediría el volumen de cada hueco** necesita `-ss`/`-t`, y la guardia se lo niega a la
  sesión (GUARDIA-FFMPEG.md §1, punto 2). Por eso los nueve comandos se le dieron a Aleks para
  «!». Son los 8 huecos y una referencia de voz de v22, de 0:00 a 14:30, el fragmento con 121
  segmentos. Su salida va fuera del repo y, si llega antes de la respuesta, se añade aquí.
- **No se abrió ningún fotograma ni se leyó ningún texto de v22**: F2 espera a la respuesta.

### 0.7 El auditor (subagente `auditor-encargo`, 2026-11-30)

Contrastó 52 afirmaciones: 38 correctas, 2 incorrectas y 12 con matiz. Encontró además 9
herencias que el encargo no recoge. Lo que se hizo con cada cosa:

| # | Hallazgo | Gravedad | Qué se hizo |
|---|---|---|---|
| 18 | D0: «Impacto» de ADR-0100 y el `entra` de `PREMISA-COSTES.yaml` no «siguen diciendo dos ramas»: dicen UNA, «su propia rama» (`ADR-0100:273`; `PREMISA-COSTES.yaml:27`) | INCORRECTA, menor | Comprobado y corregido en la sección D0 de este informe. El mensaje de e0c2e32e lo repite y no se reescribe. El ADR y el yaml no cambian |
| 48 | La regla de los huecos es la de VIDEO-JULIO §1.5 sin la condición del volumen. Con 0 silencios, cualquier hueco sale «voz que el ASR se saltó», y el control sobre v11 no calibra | importa | Aplicada tal cual (lección 4 de ERRORES-RECURRENTES): da PARADA (§1.3). Es la pregunta 1 de abajo |
| 51 y H2 | F3 deja sin categoría las filas de un día que no se ve y no tapa la cuarentena (el §3.2 de julio las tenía en NO APARECE, «o el día no se ve»), y las operaciones que caen en un hueco sin voz (en julio, NO LOCALIZABLE (HUECO DEL ASR), respuesta a la PARADA 4) | importa | Es la pregunta 2 de abajo |
| 49 | VAD-JULIO no retranscribió nada: probó candidatas con `--ensayo`, ninguna cumplió y v12 a v14 siguen con sus activas (`VAD-JULIO.md:373`). `--reemplaza-a` se usó en VIDEO-JULIO §1.7 | matiz, menor | En la recomendación de la pregunta 1 |
| 14 | La lista de lo que cambia no incluye `tests/unit/test_inventario.py` | matiz, importa | El contrato se amplía en el commit de F1 (fase 0.3) |
| 34 | Antes que `test_cuarentena`, con `drive_id` vacío y una naturaleza que no empiece por «sesion» falla `cargar_fuentes` (`inventario.py:99-105`), y la guardia tendría a v22 por sesión | matiz, menor | v22 lleva `drive_id` y nada de eso se da |
| 27 | `frames show` no filtra la imagen, y la guardia no niega el Read de un PNG de v22: lo de los fotogramas es procedimiento, sin barrera | matiz, importa | Se aplica el procedimiento del encargo. Ningún PNG abierto todavía |
| H1 | Lecciones (3) y (7) de video-julio: antes de abrir un fotograma, mirar si el segmento o sus vecinos leen cifras; si la voz lee cifras del mes, no se abre nada hasta que vuelva a un día | importa | Se aplicarán en F2 y F3 |
| H3 | `corpus check --hashes` después de inventory, que `make check` no corre | menor | Hecho (§1.1) |
| H4 | La entrada v22 y `manifest.yaml`, en el MISMO commit | menor | Van en el commit de F1 |
| H5 | Si entra un tramo no citable: el trailer `Fuente:` y el contrato ampliado a `tramos_no_citables.yaml` y a `test_guardia_claude.py` | menor | Solo si una PARADA lo decide |
| H6 | La deuda «Copia de seguridad de las crudas y los WAV» suma v22 | menor | Propuesta para la orden de cierre |
| H7 | El texto de G.8 deja de ser cierto al pasar a HECHA, y `corpus_viejo` sigue en C: | menor | Propuesta para la orden de cierre |
| H8 | El punto 5 del acta (`//LOG:` sin comillas) | menor | Propuesta para ERRORES-RECURRENTES en el cierre |
| H9 | HER:27 (leer «commission: 5» como ida y vuelta) es la pregunta de F4 sobre FX Replay | menor | En F4 |
| 7, 12, 25, 29, 33, 37, 40, 42, 52 | Matices menores: V01, «Mensajes del trader» es un párrafo y no una carpeta, la regla de vecinos y el motivo «backtest con mes» (`cuarentena.py:301`, :328-339), declarar también el cursor en otro mes, las dos líneas de deuda del M1, que la regla del `sys.path` es de guardia-g1, v17 y v19 no son 1920×1080, el factor puede salir corto, y «2,5 por lado» cuenta como vista | menor | Anotados. Se aplican donde toquen |

## PARADA 1 · Los huecos sin texto (F1)

**Lo que dice el encargo:** «Si sale «voz que el ASR se saltó» en algún hueco, PARADA:
retranscribir lo decide el consultor (con --reemplaza-a, como VAD-JULIO)». Salen los 8 (§1.3).

Lo que necesito que decidas:

1. **¿Qué se hace con los 8 huecos?** Recomiendo (b).
   - (a) Retranscribir v22 con `--reemplaza-a`.
   - (b) Medir antes el volumen de cada hueco frente a la referencia de voz de v22, con la segunda
     condición de VIDEO-JULIO §1.5 (|volumen del hueco − referencia| < 10 dB). Los nueve
     comandos ya están dados a Aleks para «!». Solo se probaría una candidata `--ensayo` (VAD-JULIO,
     D2) si algún hueco sale voz.
   - (c) Tomar los huecos como están y seguir con F2.

   Por qué (b): retranscribir sin saber si hay voz es repetir lo de VAD-JULIO, donde ninguna
   candidata cumplió y nada se reemplazó. Y el volumen alto de v22 (−20,1 dB, frente a −39,0 de
   v11) apunta a un sonido continuo que no es necesariamente la voz del trader.
2. **F3, las dos categorías que faltan** (auditor, #51 y H2). Propongo las de julio:
   - las filas de un día cuya sesión no se ve en el vídeo y que la cuarentena no tapa: ¿NO APARECE
     («o el día no se ve», VIDEO-JULIO §3.2), u otra?
   - una operación que cae en un hueco sin voz: ¿NO LOCALIZABLE (HUECO DEL ASR), con la regla de
     la PARADA 4 de julio de que en un hueco no se abre ningún fotograma? ¿O se puede abrir un
     fotograma en un hueco si la voz de antes ya situó el replay en un día de enero de 2024?

   Sin la segunda, más de la mitad del vídeo (1:39:22) quedaría sin poder mirarse.
