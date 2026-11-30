# VIDEO-ENERO-2024 · El vídeo del backtest con costes de enero de 2024 y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/video-enero-2024`. Estado: Rama lista para revisión, NO cerrada. D0, la fase 0, F1 a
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
  «siguen diciendo dos ramas». No es así: dicen UNA, «su propia rama» («Impacto» de ADR-0100, su último punto, `:287` en la rama;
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
| Si la plataforma aplica el spread en los precios | ADR-0100 §3, la definición de P (`:128-129` en la rama) | F4 |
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
| 18 | D0: «Impacto» de ADR-0100 y el `entra` de `PREMISA-COSTES.yaml` no «siguen diciendo dos ramas»: dicen UNA, «su propia rama» («Impacto» de ADR-0100, `:287` en la rama; `PREMISA-COSTES.yaml:27`) | INCORRECTA, menor | Comprobado y corregido en la sección D0 de este informe. El mensaje de e0c2e32e no la lleva (`git log -1 --format=%B e0c2e32e`: 0 apariciones; revisor, a2). El ADR y el yaml no cambian |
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

### Cómo se aplica, punto por punto

| Punto | Hecho | Evidencia |
|---|---|---|
| 0 · Lo que oyó Aleks | Lo oído va aquí abajo y en la fila de HOLDOUT del 2026-11-30, con lo que Aleks dice de la pantalla. F2 a F5 quedan parados | **Fotogramas abiertos en esta rama: NINGUNO**, de ningún vídeo. Ni de v22 ni de v11: `frames show` de v11 en la fase 0.2 solo imprimió dos rutas, y no se abrió ningún PNG. De v22 solo se leyeron los instantes de `transcript show`, no su texto |
| 1 · El recuadro y CLAUDE.md | Hecho, en un commit propio con su make check | RECUADRO del 2026-11-30 al final de ADR-0100 §2: decisión de Aleks, el vídeo de voz de alrededor de una hora, `trabajo/voz-enero-2024`, para qué sirve y para qué no, y julio de 2024 con voz en directo. El cuerpo y los recuadros anteriores no se tocan. **El recuadro del 2026-11-29 no lleva la frase «siguen diciendo dos ramas»** (`grep -c` da 0 en el ADR y en CLAUDE.md): estaba solo en el encargo, y en este informe ya está corregida (D0). La frase de CLAUDE.md añade «y recuadro del 2026-11-30: y la de la voz de enero de 2024, que solo localiza y comprueba» |
| 2 · v22 en `fuentes.yaml` | Hecho | La `naturaleza` dice: sin voz, solo música de fondo y la voz del trader en los primeros segundos (escuchado por Aleks el 2026-11-30); la transcripción es texto del ASR sobre música y no se cita ni localiza; los días y las operaciones se comprueban con el vídeo de voz de `trabajo/voz-enero-2024`. El comentario de PROCEDENCIA decía «grabado en FX Replay con su voz» y pasa a «SIN VOZ». El párrafo de la subcarpeta dice «la grabacion v22 (arriba), sin voz». Ningún «provisional» |
| 2 · La línea de Technical Debt | Medido antes de proponerla | Solo recuentos, con un guion de la carpeta de trabajo que no imprime texto. `kb find que --video v22 --solo cruda --json` devuelve 63 resultados, los 63 segmentos de v22. Sin `--video`, `kb find que --solo cruda --json` devuelve 1882, de los que 63 son de v22. Las dos salidas terminan con la línea de ocultos. `transcript show` sobre v22 devuelve los 316 segmentos visibles (fase F1, §1.2). La línea se sostiene |
| 3 · La rama se cierra con lo que tiene | Hecho | F2 a F5 no se hacen y pasan a `trabajo/voz-enero-2024`. Las propuestas, abajo, simuladas en un clon |
| 4 · Revisor y estado | Al final | — |

**Lo que oyó Aleks, como lo oído por él** (2026-11-30, hacia las 09:15 hora de Lima): en v22 solo
suena música de fondo en todo el vídeo, y la voz del trader solo en los primeros segundos. Con eso,
la PARADA 1 queda sin objeto. Los ocho huecos de §1.3 no son voz que el ASR se saltó: no hay voz.
Los nueve `volumedetect` por hueco que se dieron a Aleks no hacen falta y no se lanzaron.

**Lo que vio Aleks al escucharlo, en sus palabras** (2026-11-30): «NO desactivé la imagen. Vi la
pantalla en pasadas rápidas, de pocos segundos cada una, por distintas partes del vídeo, incluidos
los primeros segundos y el minuto 56, solo para comprobar si en algún momento hablaba. No me fijé
en nada concreto y no recuerdo nada de lo que se veía: ni días, ni operaciones, ni resultados, ni
paneles, ni otros meses.» Está declarado así en la segunda fila del 2026-11-30 de
`HOLDOUT-EXPOSICIONES.md`: enero de 2024 es material de construcción, y si en esas pasadas apareció
algo de otro mes, Aleks no lo recuerda y no se usa.

## Para la orden de cierre

Una propuesta por línea. Las cuatro primeras se simularon en un clon desechable
(`git worktree add --detach` de 5bf7e309 en la carpeta temporal de la sesión) con
`anexos/VIDEO-ENERO-2024/simular_cierre.py`. Contra los once tests que leen `PROJECT_STATE.md` o
la hoja de ruta (`test_documentos_vivos`, `test_ids_citados`, `test_adr`, `test_estado_sesion`,
`test_historia`, `test_hoja_de_ruta`, `test_kit`, `test_project_state`,
`test_project_state_rutas`, `test_push_atomico` y `test_tree`) dio exit 0, con 123 tests en verde,
y `PROJECT_STATE.md` quedó en 24 816 bytes. Los dos ficheros del clon se restauraron y el clon se
quitó sin `--force`. **Repetida sobre la punta** (revisor, a5): en un clon de e4f5c831, que ya
trae el recuadro del 2026-11-30 que cita la propuesta de R4.10, dio «123 passed in 221.50s», con
exit 0 y los mismos 24 816 bytes. El clon se restauró y se quitó igual.

- **La F de la Next Action**: «enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md: libro en
  Europe/Madrid, pestaña Analytics; grabado del 2 al 29), julio de 2024 pendiente, y §3 y §4, en
  la rama de julio con los dos meses.» pasa a «enero de 2024 entrado sin medir
  (ENTRADA-ENERO-2024.md: libro en Europe/Madrid, pestaña Analytics; grabado del 2 al 29) y con su
  vídeo registrado sin voz (v22, VIDEO-ENERO-2024.md); el vídeo de voz (alrededor de una hora,
  sobre la grabación original) entra por trabajo/voz-enero-2024; julio de 2024 pendiente, con voz
  en directo, y §3 y §4, en la rama de julio con los dos meses.»
- **El `Estado` de R4.10**: detrás de su última frase («…excluyen las siete capturas de Analytics
  que mandó el trader.») se añade: «El vídeo de enero (v22) está registrado sin voz
  (`trabajo/video-enero-2024`, VIDEO-ENERO-2024.md); los días, las operaciones y las condiciones
  de enero se comprueban con el vídeo de voz del trader, de alrededor de una hora sobre la
  grabación original, que entra por `trabajo/voz-enero-2024` (ADR-0100 §2, recuadro del
  2026-11-30); julio de 2024 se graba con voz en directo.»
- **G.8 HECHA**: el `Quién` pasa a «el código, hecho (F39i); el traslado, Aleks (2026-11-29).», y
  detrás del `Hecho cuando` entra un `Estado`: «HECHA (`stable/F39i-guardia-enlaces` y el traslado
  del 2026-11-29: docs/validation/anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md, C4,
  las cuatro denegadas). `Bot v3\corpus` es una unión a `D:\BotsitoCorpus\corpus`; la carpeta vieja
  sigue en C: hasta que Aleks apruebe borrarla, después de la copia en Drive.» El `Qué es` de G.8
  dice además «Hasta corregirlo, el corpus no sale de Bot v3\corpus» y que la copia de D: «es solo
  respaldo y nadie la lee», y eso deja de ser cierto (auditor, H7). La propuesta no lo reescribe:
  una entrada HECHA cuenta su historia y su `Estado` dice lo de hoy. Si el consultor prefiere
  tocarlo, va en su orden.
- **Technical Debt**:
  - nueva línea: «La transcripción de v22 es texto del ASR sobre música; kb find y transcript show
    la devuelven; no se cita ni localiza (fuentes.yaml, v22).»;
  - la línea «Copia de seguridad de las crudas y los WAV … falta v18, v19, v20 y v21» pasa a «…
    falta v18, v19, v20, v21 y v22» (auditor, H6). El `SHA256SUMS-v22.txt`, con 44 líneas, está
    en el Escritorio.
- **La fila de esta rama en `ERRORES-RECURRENTES.md`** (las cuatro columnas; la segunda se completa
  con el informe del revisor):

  ```
  | `trabajo/video-enero-2024` | <revisor> | Error del consultor, apuntado también: (a) la regla de huecos de F1, sin la condición de volumen y sin medir el fondo; repite la lección (a) de VAD-JULIO (v22: 0 silencios a −50 dB, 8 huecos de 5 minutos o más, todos «voz que el ASR se saltó», y era música); (b) la frase de D0 «siguen diciendo dos ramas», contraria a lo que dijo el auditor del consultor (ENTRADA-ENERO-2024.md:782-783: dicen una); la sesión la copió en el informe (e0c2e32e), y la corrigió el auditor de esta rama; (c) ni el encargo de entrada-enero-2024 ni este pidieron que alguien escuchara un minuto del vídeo antes de transcribirlo, y una hora de GPU y un día de rama se fueron en un vídeo sin voz. De la sesión: (d) en el traslado del corpus, una ruta de Windows sin comillas dentro de `//LOG:` perdió las barras con «!» (Git Bash) y robocopy escribió su log en la raíz del repo (acta, A5); (e) un `cp` dado a Aleks con la carpeta de destino acabada en `\"` dejó la orden sin cerrar. | Lecciones: antes de fijar un umbral sobre el audio de un vídeo nuevo, se mide su fondo con un control del mismo vídeo (`volumedetect` del vídeo entero frente a un tramo con voz); lo que corrige un auditor se copia tal cual, y la sesión contrasta con el auditor anterior la frase de un encargo antes de copiarla; al recibir un vídeo de backtest, Aleks escucha un minuto, solo el audio, antes de su rama; con «!», toda ruta de Windows va entre comillas, también dentro de una opción (`"//LOG:C:\…"`), y nunca acaba en `\` antes de la comilla de cierre: se escribe el nombre del fichero de destino. |
  ```
- **La rama siguiente**: `trabajo/voz-enero-2024`, con el vídeo de voz del trader (ADR-0100 §2,
  recuadro del 2026-11-30). Hereda F2 a F5 de este encargo: los días grabados, el vídeo frente al
  libro, las condiciones y las candidatas, que ya no serán evidencia. Hereda también las dos
  categorías de F3 que faltaban (PARADA 1, pregunta 2) y las lecciones (3) y (7) de video-julio
  (auditor, H1). El contador de tiempo en pantalla localiza los instantes de v22. Antes de su rama,
  Aleks escucha un minuto del vídeo de voz.

## Lo que NO cambia, medido

`git diff main --stat` (con el commit de cierre del informe ya preparado) da 19 ficheros, todos
dentro del contrato: `CLAUDE.md` (solo la frase de las ramas de entrada), `PROJECT_STATE.md`
(Current Branch, Current Feature y la referencia al Archivo 89), `contrato.yaml`, el recuadro del
2026-11-29 y el del 2026-11-30 de ADR-0100, el encargo, HISTORIA (el Archivo 89), las tres filas de
`HOLDOUT-EXPOSICIONES.md`, este informe y sus anexos, los dos manifiestos nuevos de v22,
`fuentes.yaml`, `manifest.yaml` y `tests/unit/test_inventario.py` (una línea).

`git diff main --stat -- src/ knowledge/spec/ knowledge/evidence/ knowledge/feedback/
knowledge/cases/ knowledge/corpus/libros.yaml docs/plan/ scripts/ Makefile .claude/ tools/
data/manifests/` sale **vacío**. No se corrió el arnés, el motor, el visor ni nada de ADR-0100 §3:
no hay ninguna D, P, R, esperanza ni remuestreo. Del libro solo se leyeron `dateStart`, `side`,
`entryPrice` e `initialSL`, por el lector único, y no se leyó ninguna otra columna. Los precios
están solo en un fichero de trabajo fuera del repo.

## Las exposiciones de cada día

En `HOLDOUT-EXPOSICIONES.md`:

- **El 2026-11-29**, una fila, escrita antes del primer make check de la rama: el traslado del
  corpus de ese día, sin rama (acta), y la apertura, D0 y la fase 0 hasta la medianoche.
- **El 2026-11-30**, dos filas:
  - la primera, antes del primer make check del día: la fase 0 y F1 (el vídeo sin abrirlo, los
    recuentos, la salida de v11 para ver campos, las cuatro columnas del libro, la transcripción
    y la extracción de v22, `silencedetect` y `volumedetect`). Se escribió después de 0.1 y de
    los recuentos, el mismo día, y lo dice;
  - la segunda, antes del make check del commit del punto 1 de la respuesta: lo que Aleks oyó y
    vio de v22, que la sesión no abrió ningún fotograma y el recuento de `kb find`.

Ninguna fila lleva cifras de resultado: no se vio ningún agregado, porque no se abrió ningún
fotograma.

## Los make check de la rama

| Commit | Qué lleva | Exit | Passed | SELLO | PICO DE MEMORIA |
|---|---|---|---|---|---|
| 61137f3e | la apertura | 0 | 3845 (6 xfailed) | sí, árbol `3c233748` | 576 MiB |
| e0c2e32e | D0 | 0 | 3845 (6 xfailed) | sí, árbol `36d9ef67` | 577 MiB |
| 5bf7e309 | la fase 0, F1 y la PARADA 1 | 0 | 3845 (6 xfailed) | sí, árbol `2ea32ef7` | 575 MiB |
| e4f5c831 | el punto 1 de la respuesta (recuadro, CLAUDE.md y la fila) | 0 | 3845 (6 xfailed) | sí, árbol `26cad49c` | 577 MiB |
| (el último) | el punto 2, las propuestas para el cierre y el revisor | lo da el resumen final a Aleks (un commit no lleva el sello de su propio make check) | | | |

El único «failed» que sale en los logs es el de «6 xfailed».

## El encargo, punto por punto (revisor, b1)

| Punto del encargo | Estado | Dónde |
|---|---|---|
| BASE | Hecho | «La base, comprobada al abrir» |
| QUÉ NO CAMBIA | Cumplido | «Lo que NO cambia, medido»: el diff de las rutas protegidas sale vacío. El único test tocado es `test_inventario.py:171`, que enumera los vídeos (0.3) |
| D0 (recuadro, CLAUDE.md, commit propio) | Hecho | e0c2e32e. La frase falsa del encargo, corregida en el informe (0.7, #18) |
| LA APERTURA (fila del día y acta con sus dos comprobaciones) | Hecho | 61137f3e; «La apertura» |
| LO QUE SE PUEDE MIRAR (comprobaciones de la fase 0) | Hecho | 0.1 |
| LO QUE TIENE QUE HACER ALEKS | drive_id y copia del vídeo: hechos. Capturas de los mensajes del trader: no llegaron, y no paran nada. Guiones por «!»: no hizo falta, porque los guiones de anexo no cambian `sys.path` | 0.1, F1 y 0.5 |
| FASE 0 (0.1 a 0.6, auditor) | Hecho | 0.1 a 0.7 |
| F1 (entrada, inventario, transcripción, fotogramas, checks, SHA256SUMS, huecos) | Hecho | §1. Los huecos dieron la PARADA 1 |
| F2 a F5 | NO hechos: los paró el consultor | Respuesta del 2026-11-30, puntos 0 y 3. Pasan a `trabajo/voz-enero-2024` |
| INFORME | Hecho | Este documento. Las propuestas para el cierre, simuladas dos veces (5bf7e309 y e4f5c831) |
| Commits con el sello, `-F` y sin `--no-verify` | Hecho | «Los make check de la rama» |
| AL TERMINAR: revisor y PARADA final | Revisor: hecho, abajo. La PARADA final la sustituye el punto 4 de la respuesta: lo que queda por decidir, en «Lo que queda para el consultor» | — |

## Lo que queda para el consultor (revisor, b4)

La PARADA final del encargo pedía cinco cosas: las lecturas de F3 y F4, los días NO LOCALIZABLES,
las candidatas de F5, retranscribir y las desviaciones. La respuesta del 2026-11-30 la sustituye.
F2 a F5 pasan a `trabajo/voz-enero-2024`, así que no hay lectura de F3 ni de F4, ni días NO
LOCALIZABLES, ni candidatas, y no hay nada que retranscribir: v22 no tiene voz. Quedan:

1. **La pregunta 2 de la PARADA 1** (las dos categorías que le faltan a F3) no se contestó. La
   hereda `trabajo/voz-enero-2024`, que tendrá que fijarlas antes de comparar.
2. **Desviaciones de esta rama:**
   - el traslado del corpus del 2026-11-29 se hizo sin rama y se declaró en la fila de ese día,
     ya dentro de esta rama (encargo, «La apertura»);
   - la frase de CLAUDE.md de D0 y la del punto 1 llevan delante «y recuadro del 2026-11-29:» y
     «y recuadro del 2026-11-30:», para que digan de qué recuadro salen;
   - la primera fila de HOLDOUT del 2026-11-30 se escribió después de 0.1 y de los recuentos del
     mismo día (lo dice la fila);
   - esa misma fila declara los `volumedetect` de los huecos, «lanzados por Aleks», y no se
     lanzaron. La corrige una fila nueva del mismo día, sin editarla (revisor, a4);
   - los manifiestos nuevos de v22 van con la fase 0 en 5bf7e309, y no en un commit propio,
     porque make check no sella con ficheros sin estadiar (como VIDEO-JULIO);
   - para el commit propio del punto 1 se apartaron fuera del repo, durante su make check, el
     informe, `fuentes.yaml` y `simular_cierre.py`, y se devolvieron después;
   - el orden del informe no es el de la skill: §0.7 va detrás de §1.3, y la PARADA 1 numera
     desde 1 y no lleva el encabezado «Lo que necesito que decidas» (revisor, b3). Se deja así
     para no mover lo ya commiteado.
3. **Lo que dejó el traslado:** `corpus_viejo` sigue en `C:\Users\USER\Desktop\corpus_viejo`, sin
   borrar. El espacio de C: no se libera hasta que Aleks lo apruebe, después de la copia en Drive.

## Informe del revisor (subagente `revisor`, 2026-11-30), tal cual

### Informe del revisor · trabajo/video-enero-2024 · 2026-11-30

Lo que se revisó: los 4 commits sobre main (b59fd327): 61137f3e, e0c2e32e, 5bf7e309 y e4f5c831. También lo que está sin commitear en el árbol: `knowledge/corpus/fuentes.yaml` y `docs/validation/VIDEO-ENERO-2024.md`, ambos modificados, y `docs/validation/anexos/VIDEO-ENERO-2024/simular_cierre.py`, marcado con `git add -N`. Nada está estadiado.

#### Eje (a) · Reglas de la casa
Resumen: 1 bloquea, 1 importa, 3 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | bloquea (pendiente: es el último paso) | Al informe le falta su estado final y la frase «Rama lista para revisión, NO cerrada». Lo del punto 2 de la respuesta (fuentes.yaml, el informe y simular_cierre.py) no está ni estadiado ni sellado. Hoy la rama no está lista. Lo exige CLAUDE.md («Un informe por rama… con su estado al final»; el orden de commit). | `VIDEO-ENERO-2024.md:3` dice «Estado: EN CURSO». La última sección es `:470 ## Los make check de la rama`, con la fila `:478 \| (este) \| … \| abajo`. `make-check.log:131`: `SELLO: … sobre el arbol 26cad49c…`, que es el árbol de e4f5c831 (`git log --format='%h %t'`: `e4f5c831 26cad49c`). `git diff --cached --stat` sale vacío. |
| a2 | importa | El informe afirma que el mensaje de e0c2e32e repite la frase «siguen diciendo dos ramas», y no es así. La frase solo estaba en el informe. La propuesta para ERRORES-RECURRENTES copia el error («la copió en el informe y en el mensaje de e0c2e32e»). Una afirmación que su fuente no sostiene. | `git log -1 --format=%B e0c2e32e \| grep -c -i "dos ramas"` da `0`. `git show e0c2e32e:docs/validation/VIDEO-ENERO-2024.md`, línea 43: «…siguen diciendo dos ramas» (en el informe sí estaba). Lo dicen el informe `:276` («El mensaje de e0c2e32e lo repite y no se reescribe») y `:428` («la sesión la copió en el informe y en el mensaje de e0c2e32e»). |
| a3 | menor | Hay citas de línea de ADR-0100 que quedaron desfasadas con el recuadro del 2026-11-30 (+14 líneas): `ADR-0100:273`, que hoy es «Impacto» en :287, y `ADR-0100 §3:114-115`, que hoy cae dentro del recuadro del 2026-11-30 (el spread de §3 está en :128). | Informe `:45`, `:160` y `:276`. `grep -n "spread"` en el ADR da `115:> con su porqué; …` y `128:- **P**, … el spread`. `grep -n "^## "` da `278:## Impacto`. |
| a4 | menor | La primera fila del 2026-11-30 en HOLDOUT declara los `volumedetect` «sobre sus huecos (… lanzados por Aleks con «!»)», pero el informe dice que no se lanzaron. La segunda fila del día no lo corrige. Declara de más (lo prudente), pero los dos documentos se contradicen. | HOLDOUT, fila 2026-11-30 n.º 1, punto (5). Informe `:375`: «Los nueve `volumedetect` por hueco que se dieron a Aleks no hacen falta y no se lanzaron». |
| a5 | menor | La simulación del cierre se hizo en un clon de 5bf7e309, anterior a e4f5c831, que cambia ADR-0100 y CLAUDE.md. La propuesta de R4.10 cita ese recuadro del 2026-11-30, que en el clon no existía. Riesgo bajo: el make check de e4f5c831 pasó entero, pero conviene repetirla sobre la punta. | Informe `:387-388` («`git worktree add --detach` de 5bf7e309»). `simular_cierre.py:49` («recuadro del 2026-11-30»). |

Comprobado sin hallazgos:
- **Contrato.** `contrato_rama.py` dio exit 0: «CONTRATO: 18 ficheros dentro del contrato…» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-11-30 … estadiada».
  - `botsito state check`: OK.
  - `knowledge validate`: todo OK, con los AVISO de siempre (evidencia llm, configs congelados). Incluye «29 transcripciones registradas, historial intacto» y «22 extracciones … historial intacto».
  - `make check`: el último log es exit verde, «3845 passed, 6 xfailed», `SELLO` 26cad49c y `PICO DE MEMORIA` 577 MiB. Los árboles de los 4 commits coinciden con la tabla del informe (3c233748, 36d9ef67, 2ea32ef7, 26cad49c).
  - pytest de `test_inventario`, `test_adr`, `test_project_state` y `test_historia` sobre el árbol actual: 25 passed.
- **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`.
- **Holdout y material.** No se toca nada de holdout.
  - La lectura de las cuatro columnas del libro tiene su fila del 2026-11-30, punto (4).
  - No se abrió ningún fotograma, según el informe (`:365`) y la fila 2 del 2026-11-30.
  - Lo que Aleks vio está declarado en HOLDOUT, en sus palabras.
  - Las siete capturas solo se nombran.
- **Regímenes de cambio.** Las rutas inmutables solo tienen `A`: `fr-v22-a3e8745b.yaml` y `tr-v22-…f5053a55.yaml`, sin texto de segmentos (leídos enteros con Read).
  - No se tocan evidence, feedback, data/manifests ni libros.yaml.
  - HISTORIA, +178 −0: el Archivo 89 es idéntico al PROJECT_STATE de main (los dos dan sha256 16a7b064…).
  - ADR-0100, +23 −0: solo los dos recuadros. El cuerpo y el `## Estado` quedan intactos.
  - No se cambia ningún informe CERRADO. HOLDOUT solo recibe 3 filas nuevas.
- **Ambigüedades, cita y spec.** No se tocan ambigüedades, ni ningún sitio con `cita`, ni ningún parámetro.
- **Ni precios ni resultados.**
  - `filas-enero-2024.txt` lleva solo n, día, hora, sesión y lado: 93 filas en 20 días, sin precios.
  - `filas_enero_2024.py` se niega a escribir la tabla privada dentro del repo (:52-53).
  - `huecos-v22.txt` y el manifiesto de transcripción solo traen tiempos.
  - Un grep de patrones de precio, USD, R o win/loss sobre todo lo añadido frente a main, árbol incluido, solo encuentra el texto del encargo y las cifras de bytes del acta.
  - Ni la naturaleza de v22 ni el informe llevan texto de la transcripción.
- **El acta.** Es idéntica al original: los dos dan sha256 `fcb0ff07…`. Sus casos 1-4 de C4 dan exit 2.
- **Citas comprobadas contra su fuente:** `fuentes.yaml:122-130` (v11), `cuarentena.py:51-53` y `:68-76`, `VAD-JULIO.md:373`, `test_inventario.py:171` y `ENTRADA-ENERO-2024.md:782-783`. Todas correctas.
- **Huecos.** Cuadran contra el manifiesto: 27 de más de 30 s, 8 de 5 minutos o más, que suman 1:39:22. Los segmentos por fragmento suman 329.
- **Punto 2 de la respuesta.** `grep -i provisional fuentes.yaml` sale vacío. «siguen diciendo dos ramas» da 0 en el ADR y en CLAUDE.md. Las anclas de `simular_cierre.py` salen una sola vez cada una en `PROJECT_STATE.md` y `HOJA-DE-RUTA.md`.
- **Lo protegido sin cambios.** `git diff main --stat` sobre src/, spec, evidence, feedback, cases, libros.yaml, docs/plan/, scripts/, Makefile, .claude/, tools/, data/manifests/ y tramos_no_citables sale vacío. El total da 19 ficheros, como dice el informe (`:439`).

#### Eje (b) · Encargo
Resumen: 0 bloquea, 2 importa, 2 menor. Requisitos: 30 hechos, 2 parciales, 6 no hechos. De los no hechos, 4 los paró el consultor (F2-F5) y 2 son los pasos finales, pendientes.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Apertura con abrir-rama: encargo, contrato y Archivo 89 | Hecho | 61137f3e; Archivo 89 = PS de main (sha 16a7b064) |
| 2 | Base: main = origin = b59fd327, tag, CI y ninguna otra rama | Hecho | `git rev-parse main origin/main`: b59fd327 dos veces; `git branch -a`: solo main. La CI, según el informe `:18` (no la comprobé) |
| 3 | Recuadro D0 tal cual en ADR-0100 §2 | Hecho | ADR :99-106 = encargo :38, palabra por palabra |
| 4 | Frase de CLAUDE.md (D0) | Hecho (redacción declarada) | CLAUDE.md :166-168, con el prefijo «y recuadro del 2026-11-29:», declarado en el informe `:40-41` |
| 5 | D0 en un commit propio, el primero tras la apertura | Hecho | e0c2e32e |
| 6 | No se tocan «Impacto» ni PREMISA-COSTES.yaml | Hecho | diff de docs/plan vacío; ADR +23 −0 |
| 7 | Fila de HOLDOUT del 2026-11-29 antes del primer make check, con el texto del acta y sin «tarde» | Hecho | está en 61137f3e |
| 8 | Acta copiada tal cual, tras sus dos comprobaciones | Hecho | sha256 idéntico; acta :118-130 |
| 9 | meses_libres, casos de 2024 y guardia | Hecho | informe `:67-74` (no lo volví a ejecutar) |
| 10 | Pedido a Aleks: drive_id, copia y capturas de mensajes | Hecho | drive_id en fuentes.yaml; las capturas no llegaron y no paran nada (`:161`) |
| 11 | 0.1 bytes, sha256 y ffprobe | Hecho | manifest.yaml v22: sha b3d2df59…, 8466951917 bytes, 10979.967 s |
| 12 | 0.2 campos medidos | Hecho | `:76-115` |
| 13 | 0.3 qué cambia al registrar | Hecho | `:117-131`; test_inventario |
| 14 | 0.4 espacio | Hecho | `:133-147` |
| 15 | 0.5 herencias | Hecho | `:149-164` |
| 16 | 0.6 tiempo y PICO | Hecho | `:166-170` |
| 17 | auditor-encargo | Hecho | §0.7 `:269-291` |
| 18 | Entrada v22 y párrafo de la subcarpeta | Hecho | diff de fuentes.yaml (commit y árbol) |
| 19 | corpus inventory | Hecho | manifest.yaml: solo v22 y el resumen |
| 20 | transcribe, extract y checks, uno a uno | Hecho | `generado_el` de los manifiestos: 05:50:14Z y 05:55:37Z |
| 21 | Manifiestos sin editar, en su commit | Hecho | 5bf7e309, solo `A` |
| 22 | SHA256SUMS-v22.txt | Hecho | `wc -l` da 44 |
| 23 | Regla de huecos copiada antes de medir, control con v11 y PARADA | Hecho | `:174-181`, `:237-267`, `:293` |
| 24-27 | F2, F3, F4 y F5 | No hecho (parado por el consultor) | respuesta, puntos 0 y 3: pasan a `trabajo/voz-enero-2024` |
| 28 | Informe con las secciones pedidas | Hecho | falta solo la fila del último make check (a1) |
| 29 | Propuestas de cierre simuladas en un clon | Hecho | simular_cierre.py; ver a5 |
| 30 | Commits sellados, con -F y sin --no-verify | Hecho (4 de 5) | árboles = SELLO; el 5.º, pendiente |
| 31 | Informe del revisor pegado tal cual | No hecho (pendiente) | — |
| 32 | PARADA final con las desviaciones | Parcial | ver b4 |
| 33 | «Rama lista para revisión, NO cerrada» | No hecho (pendiente) | ver a1 |
| R0 | Lo oído y lo visto por Aleks; fotogramas abiertos: ninguno | Hecho | `:365`, `:372-383`; HOLDOUT, fila 2 del 2026-11-30 |
| R1 | Recuadro del 2026-11-30 («decisión de Aleks») y CLAUDE.md, en un commit propio | Hecho | e4f5c831; ADR :108-121; CLAUDE.md :167-168 |
| R2 | Naturaleza sin «provisional», línea de TD y recuento de kb find | Hecho (sin commitear) | `git diff` de fuentes.yaml; informe `:368` |
| R3 | Propuestas F, R4.10, G.8, TD y ERRORES (a)(b)(c) | Hecho | `:385-435`; el texto de (b) es falso en parte: ver a2 |
| R4 | Sello en cada commit, revisor y frase final | Parcial | a1 |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | Falta la tabla «El encargo, punto por punto» (E5 de `trabajo/entorno-code`, skill `entregar-rama`). | `grep -n "^#"` sobre el informe: no hay esa sección. Sí la tiene ENTRADA-ENERO-2024.md:833. |
| b2 | importa | La respuesta del consultor del 2026-11-30 no está copiada al final del encargo. Solo está en el informe. Lo pide la skill fase-cero, «Cuando llega la respuesta», paso 1: «Copiarla TAL CUAL al final de docs/encargos/… y en el informe». | `git diff --stat main -- docs/encargos/`: solo las 171 líneas de la apertura; `git status`: el encargo no tiene cambios. El encargo termina en `:171` con el texto original. |
| b3 | menor | §0.7 (el auditor) está después de §1.3. La PARADA 1 no lleva el encabezado `## Lo que necesito que decidas` y numera desde 1, cuando la skill numera desde 0. | Informe `:237`, `:269`, `:298-300`; fase-cero/SKILL.md :70-78. |
| b4 | menor | El informe no dice que la «PARADA final» del encargo (lecturas de F3 y F4, NO LOCALIZABLES, F5, retranscribir, desviaciones) la sustituye el punto 4 de la respuesta. Tampoco lista las desviaciones: el traslado sin rama del 29, la redacción de CLAUDE.md y la pregunta 2 de la PARADA 1, que nadie contestó y que hereda `voz-enero-2024`. | Encargo :165-170; informe `:430-435` (la pregunta 2 solo aparece como herencia). |

Lo que el encargo dice que NO se toca: el diff sobre las rutas protegidas sale vacío. Los tests solo cambian en `test_inventario.py:171`, que está declarado. Fuera del encargo, la rama solo añade (d) y (e) a la fila de ERRORES («De la sesión», del acta y de la copia), y lo dice.

#### Lo que no pude comprobar
- **Que la respuesta del consultor y el encargo estén copiados tal cual:** no tengo el original de ninguno de los dos.
- **La CI de main sobre b59fd327 (run 46332869529):** no consulté `gh`.
- **Los recuentos de `kb find` (63 de v22 y 1882 en total) y los 13 ocultos por motivo c:** comprobarlos imprime el texto filtrado de v22, y el alcance pide no traerlo.
- **La simulación del cierre en el clon** (exit 0, 123 tests, 24 816 bytes): repetirla escribe en un worktree. Solo comprobé que las anclas salen una vez cada una.
- **Si el make check de D0 pasó la medianoche.** e0c2e32e es de las 00:17:26 −0500 y la apertura de las 23:32:06; la fase test dura unos 28 min, así que es probable que ese make check corriera en parte el 2026-11-30. Lo cubre la fila del 29 («cada make check de la rama»), y G2 se comprueba al empezar (`make-check.log:5-7`), pero la primera fila del 30 no lo nombra. No tengo el log de ese make check.
- **Si la cabecera de v22 (ffprobe y sha) se leyó antes del commit de D0.** El encargo pone D0 «antes de leer nada de enero de 2024», y la fila del 29 exceptúa la cabecera.
- **Los make check de la apertura, de D0 y de 5bf7e309:** solo está el último log. Los árboles sí coinciden con la tabla.
- **El último commit:** no existe todavía, ni su make check.
- **Material:** no abrí nada protegido, ni data/transcripciones, ni fotogramas, ni el libro, ni corpus/.

#### Comandos ejecutados
1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
2. Read: `docs/encargos/trabajo-video-enero-2024.md`, `contrato.yaml` y `docs/validation/VIDEO-ENERO-2024.md`
3. `uv run python scripts/contrato_rama.py`
4. `git status --porcelain=v1 | cat -A; git diff --cached --stat; git diff --stat`
5. `git diff main...HEAD -- CLAUDE.md PROJECT_STATE.md docs/adr/ docs/validation/HOLDOUT-EXPOSICIONES.md tests/ knowledge/corpus/manifest.yaml`
6. `git diff main...HEAD -- knowledge/corpus/fuentes.yaml; git diff -- knowledge/corpus/fuentes.yaml`
7. Read: `filas-enero-2024.txt`, `filas_enero_2024.py`, `simular_cierre.py`, `huecos-v22.txt`, `huecos_v22.py`, `ACTA-TRASLADO-CORPUS-2026-11-29.md` y `tr-v22-…f5053a55.yaml` (desde la línea 60)
8. `head -60` del manifiesto de transcripción; `grep -n -i -E "texto|text:"` sobre él; `cat knowledge/corpus/fotogramas/fr-v22-a3e8745b.yaml`
9. `sha256sum` del ACTA.md del Escritorio y de su copia en el anexo
10. `git show --stat --format=… 61137f3e e0c2e32e 5bf7e309 e4f5c831` (un primer intento con `for` lo negó la guardia)
11. `git diff --numstat main...HEAD -- HISTORIA ADR CLAUDE.md HOLDOUT manifest`; `git diff --name-status main...HEAD` sobre evidence, feedback, data/manifests, transcripciones, fotogramas, libros.yaml, spec y cases
12. `git show main:PROJECT_STATE.md | wc -l | sha256sum`; `tail -n 175/176 docs/state/HISTORIA.md | sha256sum`
13. Grep en ADR-0100 («con su voz», «propia rama», «Cuándo vale», encabezados) y en PREMISA-COSTES.yaml («entra»); Read de ADR-0100 :70-99
14. `head -20 docs/validation/_template.md`; greps de «PLANTILLA», «punto por punto» y «Rama lista»
15. `grep -n -i encargo .claude/skills/fase-cero/SKILL.md`; Read de SKILL.md :55-111
16. `git log --format='--- %h%n%B' main..HEAD`
17. `git show e0c2e32e:docs/validation/VIDEO-ENERO-2024.md | grep -n "dos ramas"`; `git log -1 --format=%B e0c2e32e | grep -c "dos ramas"`; `grep -n` en el informe
18. Read de ENTRADA-ENERO-2024.md :776-787; Grep de «siete capturas» y «capturas de Analytics»
19. `git diff main -- … | grep` de patrones de precio y resultado en las líneas añadidas
20. `grep -n -i provisional knowledge/corpus/fuentes.yaml; grep -c "siguen diciendo dos ramas" ADR CLAUDE.md` (un primer intento encadenado con validate lo negó la guardia)
21. `uv run botsito knowledge validate`
22. `uv run botsito state check`
23. `grep -n -E "SELLO|PICO DE MEMORIA|passed|failed" make-check.log`; `git rev-parse HEAD^{tree}`
24. `git log --format='%h %t' main..HEAD`
25. `uv run pytest -p no:cacheprovider tests/unit/test_inventario.py tests/unit/test_adr.py tests/unit/test_project_state.py tests/unit/test_historia.py` (dos veces)
26. `grep -c -F` de las anclas de simular_cierre.py en HOJA-DE-RUTA.md y PROJECT_STATE.md; Read de HOJA-DE-RUTA.md :898-922
27. `git diff main --stat` sobre las rutas protegidas; `git diff main --stat | tail -1`
28. `wc -l` de SHA256SUMS-v22.txt; `git rev-parse main origin/main`; `git branch -a --list`
29. `sed -n` de las citas: fuentes.yaml :122-130, cuarentena.py :44-53 y :68-76, VAD-JULIO.md :371-374, ADR-0100 (main :112-116 y rama :135-139)
30. `grep -n "spread"` en el ADR de la rama y en el de main; `grep -n "^#"` sobre el informe

## Lo que se hizo con los hallazgos del revisor

| # | Qué se hizo |
|---|---|
| a1 | Es el último paso: este commit sella con make check lo del punto 2, el informe y `simular_cierre.py`, y el informe termina con su estado |
| a2 | Cierto, comprobado (`git log -1 --format=%B e0c2e32e`: 0 apariciones de «dos ramas»). Corregidos §0.7 (#18) y la fila propuesta para ERRORES-RECURRENTES: la frase estaba solo en el informe |
| a3 | Corregidas las citas: «Impacto» de ADR-0100 (`:287` en la rama) y la definición de P en §3 (`:128-129` en la rama), en D0, 0.5 y 0.7 |
| a4 | Una fila nueva del 2026-11-30 en HOLDOUT corrige la primera sin editarla: los `volumedetect` de los huecos no se lanzaron, y solo se midió v22 entero |
| a5 | Simulación repetida sobre e4f5c831: «123 passed», 24 816 bytes (en «Para la orden de cierre») |
| b1 | Añadida «El encargo, punto por punto» |
| b2 | La respuesta del consultor del 2026-11-30, copiada tal cual al final del encargo |
| b3 | Se deja como está, declarado en «Lo que queda para el consultor» |
| b4 | Añadida «Lo que queda para el consultor», con la PARADA final sustituida y las desviaciones |
| No pudo comprobar | Para la CI de main, véase «La base», donde se consultó con `gh` (run 46332869529, `completed` / `success`). Sobre si el make check de D0 pasó la medianoche: el log de D0 sacó «G2: fila de HOLDOUT-EXPOSICIONES del 2026-11-29», así que empezó el 29, y lo cubre la fila de ese día. Sobre la cabecera de v22: se leyó después del commit de D0 (e0c2e32e a las 00:17; `sha256sum` y `ffprobe`, después) |

## Estado

Rama lista para revisión, NO cerrada. Está hecho lo que la respuesta del consultor del 2026-11-30
deja a esta rama:
- la apertura y el acta del traslado;
- D0, la fase 0 y F1 (v22 registrado, su transcripción y sus 10 980 fotogramas);
- el recuadro del 2026-11-30 y la frase de CLAUDE.md;
- v22 sin voz en `fuentes.yaml`;
- las propuestas para la orden de cierre, simuladas sobre la punta.

F2 a F5 pasan a `trabajo/voz-enero-2024`. La orden de cierre es de Aleks.
