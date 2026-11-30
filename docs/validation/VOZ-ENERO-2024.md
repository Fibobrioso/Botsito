# VOZ-ENERO-2024 · El vídeo de voz del trader sobre enero de 2024 (v23) y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/voz-enero-2024`. Estado: EN CURSO. La base, la apertura,
> la fase 0, las decisiones tomadas, F1 a F5, lo que no cambia, las exposiciones de cada día, los
> make check de la rama, las propuestas para la orden de cierre y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/voz-enero-2024`, abierta el 2026-11-30 desde `main` en 9c3fae0e (el commit de
estado sobre el merge cb38150b del tag `stable/F39u-video-enero-2024`). Encargo:
`docs/encargos/trabajo-voz-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `9c3fae0e94cd66598bafd8c26eaed5179efb4d71`, dos veces.
- `git rev-parse "stable/F39u-video-enero-2024^{commit}"` = `git rev-parse main^1` =
  `cb38150b14510eab54bafef7835c1e1d2cedd7fd`. El tag está en origin (`git ls-remote --tags origin
  stable/F39u-video-enero-2024`: objeto `a0b9277a…`) y es el último `- Tag: ` de HISTORIA.
- CI de `main` sobre `9c3fae0e…`: check-run `python`, `completed` / `success`, run 46480843904
  (job 142067407744), el que informó Aleks.
- `git branch --list -a`: solo `main` (y `origin/main`); `git ls-remote --heads origin`: solo
  `refs/heads/main`.

## La apertura

- Skill `abrir-rama`: el encargo, copiado tal cual en `docs/encargos/trabajo-voz-enero-2024.md`;
  `contrato.yaml` (riesgo alto, artefacto este informe, tramo R4, en permitidas lo que el encargo
  dice que cambia y en protegidas lo que dice que no se toca); el Archivo 90 (PROJECT_STATE de
  `main` en 9c3fae0e) al final de `docs/state/HISTORIA.md`; `PROJECT_STATE.md` apunta a la rama
  (24 810 bytes); y la fila de HOLDOUT-EXPOSICIONES del 2026-11-30, escrita antes del primer
  `make check`.
- Antes del sello: `state check` OK; `scripts/contrato_rama.py` da «CONTRATO: 6 ficheros dentro
  del contrato…» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-11-30 para trabajo/voz-enero-2024,
  estadiada»; `knowledge validate`, exit 0 y 0 ERROR (log fuera del repo).
- `make check` de la apertura: exit 0, 3845 passed y 6 xfailed, SELLO sobre el árbol `0ce30969…`,
  PICO DE MEMORIA 578 MiB en `test`. Commit 13751081.
- Modelo: la sesión corre en Opus 5.5 (`claude-opus-5-5`); el esfuerzo no se lee desde la sesión y
  es el que puso Aleks al lanzarla.

## Las decisiones que ya están tomadas (copiadas del encargo ANTES de mirar nada de v23)

1. Respuesta del consultor del 2026-11-30 a la pregunta 2 de la PARADA 1 de
   trabajo/video-enero-2024, que no llegó a aplicarse allí:
   - DÍA SIN VÍDEO: las filas de un día que el vídeo no enseña cuentan como NO LOCALIZABLE, ni
     comprobadas ni fallidas. Esto sustituye, para enero de 2024, el «o el día no se ve» de NO
     APARECE de VIDEO-JULIO.md §3.2. Que no cuenten como fallidas no las da por comprobadas: la
     regla de lectura de F3 lo dice, y ADR-0100 §2 no prevé sacar días de §3 (prevé «no válida» si
     falta algo).
   - En v22, los fotogramas solo se abren por ADR-0038 §1, con un vecindario de ±10 s y sin
     encadenar fotogramas. Lo que localiza un instante de v22 es su contador, leído en un fotograma
     de v23 que se abrió por la voz de v23.
2. Decisión del consultor del 2026-11-30: una operación que cae en un tramo de v23 sin texto de la
   transcripción (un hueco) va como NO LOCALIZABLE (HUECO DEL ASR), separada de NO APARECE, como
   en la respuesta a la PARADA 4 de trabajo/video-julio. En los huecos no se abre ningún fotograma:
   muestrear está prohibido (ADR-0038). Esta rama NO fija ningún umbral sobre el audio: no hay
   regla de silencios ni PARADA por huecos (lección de trabajo/video-enero-2024,
   ERRORES-RECURRENTES (a)). Si los huecos dejan días sin situar, cuentan en el límite de F2.

Dos lecturas que el encargo no fija y que se escriben aquí, también ANTES de mirar (auditor, abajo):

- **Qué es «hueco»** (auditor, #33 y H2): cada tramo de la lista `huecos` del manifiesto de la
  transcripción de v23, es decir, los tramos sin texto de `hueco_transcripcion_s` o más (30 s por
  defecto; `transcripcion.py:233-243`). No es un umbral nuevo sobre el audio: es la lista que ya
  escribe la herramienta. La lista de F1 de 2 minutos o más es un dato aparte, como pide el
  encargo.
- **El saldo en un fotograma abierto** (auditor, #39): un saldo o un panel de cuenta es un
  agregado, y manda ADR-0038 §2: se cierra y se declara el mismo día en HOLDOUT-EXPOSICIONES con
  sus cifras, y ninguna se usa. El «sin cifras» de la fila de cada día vale para los resultados que
  no son un agregado (una posición cerrada, un aviso).

## 0. Fase 0 (2026-11-30)

### 0.0 Afirmaciones del consultor, medidas

| # | Afirmación (resumida) | Marca | Evidencia |
|---|---|---|---|
| 1 | main = origin/main = 9c3fae0e…; el tag da cb38150b… y es el último «- Tag: » de HISTORIA | CIERTA | `git rev-parse main origin/main`: `9c3fae0e94cd66598bafd8c26eaed5179efb4d71` dos veces; `git rev-parse "stable/F39u-video-enero-2024^{commit}" main^1`: `cb38150b14510eab54bafef7835c1e1d2cedd7fd` dos veces; `grep '^- Tag: ' docs/state/HISTORIA.md \| tail -1`: `stable/F39u-video-enero-2024` |
| 2 | La CI de main sobre 9c3fae0e, en verde (run 46480843904) | CIERTA | `gh api …/commits/9c3fae0e94cd66598bafd8c26eaed5179efb4d71/check-runs`: `python completed success …/runs/46480843904/job/142067407744` |
| 3 | Ninguna otra rama, ni local ni remota | CIERTA | `git branch --list -a`: `main`, `origin/HEAD`, `origin/main`; `git ls-remote --heads origin`: solo `refs/heads/main` |
| 4 | PROJECT_STATE.md mide 24 655 bytes | CIERTA | `wc -c PROJECT_STATE.md` en `main`, antes de la apertura: 24655. Tras la apertura, 24 810 (quedan 190 bytes hasta 25 000, no 345; auditor #4) |
| 5 | El último video_id de fuentes.yaml es v22 (hacia :324), con drive_id, y no hay v23 | CIERTA | `grep -n video_id`: el último, `:324: - video_id: v22`; `:326 drive_id: "1oIPpt3u…"`; `grep -n v23`: nada |
| 6 | test_inventario.py:171 espera range(1, 23) | CIERTA | `tests/unit/test_inventario.py:171` |
| 7 | SESIONES_EN_CUARENTENA (:44-53) y problemas_de_la_lista (:68-84) solo fallan por un drive_id null fuera de la lista o por uno de la lista con drive_id | MATIZ | La lista está en `cuarentena.py:51-53` (de :44 a :50 va su comentario) y la función en `:68-86`. Además falla si un vídeo de la lista no está en fuentes.yaml o está también en EXCEPCIONES (`:77-85`). La conclusión se sostiene: v23 con drive_id no rompe `test_la_lista_cuadra_con_fuentes` |
| 8 | meses_libres = {1, 4, 7, 8}; casos_reservados y casos_ocultos sin días de 2024 | CIERTA | Guion de la carpeta de trabajo, solo recuentos: `meses_libres: [1, 4, 7, 8]`; `casos_reservados total: 34 de 2024: 0`; `casos_ocultos total: 34 de 2024: 0` |
| 9 | guardia.py:357 lleva "2024-01"; un Read simulado sobre «Backtest enero 2024/» sale con exit 0 | CIERTA | `guardia.py:357: MESES_DE_DESARROLLO = (…, "2024-01")`. Read simulado por stdin (JSON en la carpeta de trabajo) sobre la carpeta de enero de 2024: exit 0 y sin salida; control, el mismo Read sobre «Backtest marzo 2026»: «GUARDIA … bloquea: Read de D:\BotsitoCorpus\corpus\…\Backtest marzo 2026» |
| 10 | El recuadro del 2026-11-30 de ADR-0100 §2 nombra la rama, y CLAUDE.md (hacia :165-168) ya nombra «la de la voz de enero de 2024…» | CIERTA | `docs/adr/0100-la-premisa-se-mide-con-costes.md:116`; `CLAUDE.md:167` |
| 11 | filas_enero_2024.py da 93 filas en 20 días del 2 al 29, y filas-enero-2024.txt no lleva precios | CIERTA | Ejecutado tal cual, con `--resumen` y `--privada` FUERA del repo: «filas: 93; dias con filas: 20»; el resumen sale idéntico al commiteado (`cmp`: iguales); cabecera `n dia hora sesion lado`; días del 2024-01-02 al 2024-01-29 |
| 12 | criterio_fidelidad.yaml:14 dice tolerancia_entrada_puntos: 3 | CIERTA | `knowledge/cases/criterio_fidelidad.yaml:14` |
| 13 | VIDEO-JULIO.md §3.2 (hacia :1354) y la respuesta a su PARADA 4 (hacia :1379), que define NO LOCALIZABLE (HUECO DEL ASR) | CIERTA | `VIDEO-JULIO.md:1354` («### 3.2 El criterio de F3…»), `:1379` («## Respuesta del consultor a la PARADA 4»), la definición en `:1392` |
| 14 | v22 = tr-v22-…-f5053a55 y fr-v22-a3e8745b, 10 980 fotogramas, coherentes, 3:02:59 | CIERTA | Los dos manifiestos existen; `fr-v22-a3e8745b.yaml:11 n_fotogramas: 10980`; `tr-v22-….yaml:14 duracion_video_s: 10979.967` (3:02:59,967); `corpus frames check` (F1, abajo) |
| 15 | Las opciones de transcript show, frames show, transcribe y frames extract (cli.py hacia :3194-3237) y los campos de VIDEO-ENERO-2024.md §0.2 | CIERTA | `src/botsito/cli.py:3185-3242`: `transcribe` (`--video`, `--motor`, `--modelo`, `--dispositivo`, `--compute-type`, `--objetivo-s`, `--min-s`, `--max-s`, `--reemplaza-a`, `--sin-vad`, seis `--vad-*`, `--ensayo`), `transcript show` (`--video`, `--t0`, `--t1`, `--margen-s`, `--capa`, `--transcripcion` y la opción que lo enseña todo, solo de Aleks), `frames extract` (`--video`, `--reemplaza-a`), `frames show` (`--video`, `--t`, `--n`, y la misma opción). El rango empieza en :3185, no en :3194 (auditor #15). Los campos, de VIDEO-ENERO-2024.md §0.2 (sobre v11); no se volvió a ejecutar sobre v11 |
| 16 | El vídeo de voz está en backtest-costes-2024\ y es el único .mp4 además del de v22 | CIERTA | `ls -l …/backtest-costes-2024/*.mp4`: `2026-11-27 17-43-40.mp4` (8 466 951 917 bytes, 2026-11-28 12:00) y `2026-11-30 16-14-37.mp4` (2 576 731 302 bytes, 2026-11-30 13:15). Nada más se listó |
| 17 | C: con unos 121 GB libres; corpus, unión a D:\BotsitoCorpus\corpus; corpus_viejo en D:\corpus_viejo; lo segundo y lo tercero contradicen a G.8 | MATIZ | `df -B1 /c`: 127 638 327 296 bytes libres (127,6 GB, 119 GiB), no 121. `ls -la`: `corpus -> /d/BotsitoCorpus/corpus`. `/d/corpus_viejo` existe y `C:\Users\USER\Desktop\corpus_viejo` (donde la dejó el acta, B3) no. Solo lo tercero contradice a G.8: `HOJA-DE-RUTA.md:904` ya dice que `Bot v3\corpus` es una unión, y dice «la carpeta vieja sigue en C:» |
| 18 | Cada make check lee el M1 de marzo y calienta con el de junio (Technical Debt), y por eso cada día lleva su fila | CIERTA | `PROJECT_STATE.md:103` («lee para calentar el M1 entero de marzo y de junio … en cada corrida del arnés y cada make check») y `:101`. La fila del día la exige además ADR-0021 §4 con la guardia G2 (auditor #18) |
| 19 | Technical Debt ya trae la línea de v22 y la de la copia de seguridad «… v21 y v22» | CIERTA | `PROJECT_STATE.md:133` y `:132` |
| 20 | Existen las skills abrir-rama y fase-cero y los agentes auditor-encargo y revisor | CIERTA | `ls .claude/skills/ .claude/agents/` |

**Recuento: 18 CIERTAS, 0 FALSAS y 2 MATIZ** (la 7 y la 17). Ninguna cambia el encargo: no hay
PARADA por 0.0.

### 0.1 El vídeo de voz, sin abrirlo

| | Escritorio (`backtest-costes-2024\`) | Corpus (`Backtest enero 2024\`, por la unión a D:) |
|---|---|---|
| Nombre | `2026-11-30 16-14-37.mp4` | `2026-11-30 16-14-37.mp4` |
| Bytes | 2 576 731 302 | 2 576 731 302 |
| sha256 | `28b7421256322a33ecb2c867880d0cb486a31f5fe72bff64be5da9d5d9d3151a` | el mismo |
| ffprobe | h264 1280×720, 30/1 fps, vídeo 3342,166667 s (0:55:42); una pista aac, 48 kHz, 2 canales, 3342,101 s; `creation_time=2026-11-30T15:14:37.000000Z`; `encoder=OBS Studio (33.0.3)` | idéntico |

**Coinciden**: no hay PARADA. La copia la hizo Aleks con «!» el 2026-11-30, después del commit de
la apertura:
`cp "C:/Users/USER/Desktop/backtest-costes-2024/2026-11-30 16-14-37.mp4" "C:/Users/USER/Desktop/Bot v3/corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/2026-11-30 16-14-37.mp4"`,
sin salida. Barras normales, para no repetir el `\"` del primer intento de v22.

**El minuto de escucha de Aleks**, tal cual (2026-11-30): «escucho su voz, sin fondo de música donde
dice "empezaré explicando el mes de enero, todo lo que digo es regla", me imagino que está
mostrando la gráfica, no la vi, solo abri el video y cambié de pestaña». El drive_id lo dio en el
mismo mensaje: `1YahjwEm1alaBD66ygsW8G5QthHA0Ftvz`.

Lo que dice el trader al empezar, «todo lo que digo es regla», choca con el recuadro del
2026-11-30 de ADR-0100 §2 («no es evidencia de reglas»). Esta rama aplica el ADR y el encargo: de
v23 no sale ningún ítem ni ningún fb-. La tensión va a la PARADA final.

### 0.2 Qué cambia al registrar v23 (medido)

- **`knowledge/corpus/fuentes.yaml`**: la entrada v23 detrás de v22 (`:324-342`) y una frase en el
  párrafo «Subcarpeta "Backtest enero 2024"» (`:368-373`).
- **`tests/unit/test_inventario.py:171`**: con v23 en `fuentes.yaml`, `range(1, 23)` rompe. Pasa a
  `range(1, 24)` en el commit de F1 (el contrato ya lo cubre).
- **`test_cuarentena.py::test_la_lista_cuadra_con_fuentes`** y su copia de la guardia
  (`test_guardia_claude.py:152-165`): v23 lleva drive_id, así que no es sesión y la lista no
  cambia (0.0, punto 7).
- **`test_transcripcion_vad.py`**: `test_i_las_huellas_de_main_no_cambian` fija las 28 huellas de
  `HUELLAS_MAIN` (`:50`, `:160-166`) y no enumera los demás manifiestos: uno nuevo no lo rompe.
- **`corpus inventory`**: regenera `manifest.yaml` con la entrada de v23 y el resumen de
  `video_original` (F1, abajo).
- **`ficheros_con_ocultos`**: lo recalcula `test_la_lista_de_la_guardia_es_la_que_se_calcula`
  (`test_guardia_claude.py:967`) en cada make check. Si un fichero de `docs/` copiara texto oculto,
  entraría en la lista y el test fallaría, y la lista vive en `.claude/` (protegida). Por eso este
  informe y sus anexos citan solo texto filtrado por la CLI, sin salidas de medición con líneas
  ocultas.

### 0.3 El espacio

- `df -B1 /c`: 127 638 327 296 bytes libres el 2026-11-30, antes de extraer.
- v23 es de 1280×720, como v22 y v11-v14. `du -sb data/fotogramas/v22`: 1 424 143 393 bytes en
  3,05 h (0,47 GB/h); v11 a v14, de 0,71 a 0,76 GB/h (VIDEO-ENERO-2024.md §0.4). Para v23 (0,93 h),
  entre 0,4 y 0,7 GB. Quedan unos 127 GB: **no hay PARADA** (umbral, 15 GB).

### 0.4 Herencias

Se buscaron «voz-enero», «vídeo de voz», «Cuándo vale», «v22» y «backtest-costes-2024» en
`PROJECT_STATE.md`, el final de HISTORIA, VIDEO-ENERO-2024.md, ENTRADA-ENERO-2024.md, ADR-0100 y
R4.10. Fuera de las que trae el encargo, no hay ninguna más en esos ficheros. Las del encargo
entran así:

| Herencia | Entra |
|---|---|
| F2 a F5 de trabajo/video-enero-2024 y la pregunta 2 de su PARADA 1 | F2 a F4 abajo; F5 sin objeto; la pregunta 2, contestada en «Las decisiones que ya están tomadas» |
| Lecciones (3) y (7) de video-julio (auditor H1) | Antes de abrir un fotograma localizado por un segmento, se lee si él o sus vecinos leen cifras; si la voz lee cifras del mes, no se abre nada hasta que vuelva a un día concreto. La ruta para «!», entre comillas y sin `\` antes de la comilla (hecho en 0.1) |
| Enero cuenta del 2 al 29 (D5); las siete capturas excluidas | F2 y F3; las capturas no se tocan |
| La captura «paró el 29» y la línea de D6 | No han llegado. Si llegan, entran a «Mensajes del trader» como en CONTRASTE-TRADER; si no, no paran nada |
| Si FX Replay aplica el spread en los precios de llenado (ADR-0100 §3) | F4 |
| La guardia no niega el Read de un PNG (auditor #27 de video-enero-2024) | El registro de fotogramas (`anexos/VOZ-ENERO-2024/fotogramas.txt`) |
| El tope de 25 000 bytes de PROJECT_STATE (unos 345 de margen en main; 190 con la apertura) | Las propuestas del cierre, sin pasar de 24 900 |
| HER:27 | F4, con el matiz del auditor (#49): HER:27 es la API de FTMO, y lo que enseñe FX Replay no la cierra |

### 0.5 El tiempo y la memoria

- v22 (3:02:59) se transcribió en menos de 50 minutos (VIDEO-ENERO-2024.md §1.2). A esa cota, v23
  (0:55:42) costaría menos de 16 minutos; con el factor de julio (0,06; VIDEO-JULIO.md §1), unos
  3,5 minutos de GPU.
- PICO DE MEMORIA del make check de la apertura: 578 MiB en `test`.

### 0.6 El auditor (subagente `auditor-encargo`, 2026-11-30)

Contrastó 59 afirmaciones: 38 correctas, 0 incorrectas, 20 con matiz y 1 que no pudo comprobar
(la 16, porque se le prohibió la carpeta del Escritorio; la midió la sesión, 0.0). Encontró 7
herencias que el encargo no recoge. El auditor hizo un Read real de la carpeta «Backtest enero
2024» (el hook lo dejó pasar y la herramienta respondió EISDIR): no leyó ningún contenido. Lo que
se hizo con cada cosa:

| # | Hallazgo | Gravedad | Qué se hizo |
|---|---|---|---|
| 36 | La prohibición de los 2 primeros minutos de v23 sale de una lección (ERRORES-RECURRENTES.md:115), no de un ADR, y cae justo donde el recuadro de ADR-0100 §2 pidió la configuración. Con F4 limitado a la voz, lo que no diga la voz es «no se ve», y ADR-0100 §2 lee «no válida» si falta algo | importa | Se aplica el encargo tal cual (es una decisión del consultor). F4 dirá qué no se ve, y la PARADA final lo lleva al consultor junto con la vía de la configuración exportada (H7) |
| 39 | «Declarar el agregado con sus cifras» (ADR-0038 §2) y «saldo… sin cifras» chocan si un fotograma abierto enseña el saldo | importa | Fijado antes de mirar: manda ADR-0038 §2 («Las decisiones que ya están tomadas») |
| 33 y H2 | «Hueco» no está definido | importa | Fijado antes de mirar: los `huecos` del manifiesto (30 s o más) |
| 49 | HER:27 es de FTMO; lo que enseñe FX Replay no la cierra | matiz | F4 no la da por cerrada |
| 24 | El encargo omite «día por día y sin saltarse ninguno» del recuadro: un día que falte en v23 es algo que el trader se comprometió a no hacer | matiz | Si falta un día, F2 lo dice como el encargo manda y la PARADA final lo señala frente al recuadro |
| 29 | El repo da la pregunta 2 de la PARADA 1 por no contestada (VIDEO-ENERO-2024.md:508-509), y la respuesta decide lo contrario de lo que propuso la sesión allí (NO APARECE) | matiz | La respuesta llega con este encargo y se aplica tal cual |
| 31 | Ya hay un precedente de recortar días de §3 (enero, del 2 al 29) | matiz | Anotado para la PARADA final |
| 32 | ±10 s es el ejemplo de ADR-0038 §1, no una cifra suya; el fotograma de v22 que localiza uno de v23 es un encadenamiento entre vídeos, que el encargo permite | matiz | Se aplica el encargo; cada línea del registro de fotogramas se escribe antes de abrir |
| 35 | La cuarentena tapa además «backtest con mes», «N de N», «mes N», y los rangos en cifras como «7-11» (`cuarentena.py:293-339`) | matiz | Se tendrá en cuenta al contar los ocultos |
| 45 | F3 cambia de §3.2 más que las dos decisiones (dónde buscar el aviso, el stop que casa, la lista aparte, la regla de lectura) | matiz | Se copia el criterio del encargo, que es el que manda |
| 50 y H7 | ADR-0100 §2 admite también «la configuración exportada», y Aleks pidió al trader no borrar la sesión de enero | menor | A la PARADA final, para lo que F4 no vea |
| 26 y H3 | El lector carga todas las celdas antes de filtrar; `--resumen` no puede volver a escribir en `anexos/VIDEO-ENERO-2024/` | menor | El guion se volvió a ejecutar con las dos salidas fuera del repo (0.0, punto 11) |
| 28 y H1 | `tramos_no_citables.yaml` está en `rutas_protegidas`: ampliar el contrato exige sacarlo de ahí; su commit lleva `Fuente:` | menor | Solo si una PARADA lo decide |
| H4 | El minuto de escucha, antes de la rama según la lección | menor | Lo hizo Aleks en la fase 0, antes de F1 (0.1) |
| H5 | Las capturas de «Mensajes del trader», si llegan, las renombra Aleks con «!» y se repite `corpus inventory` | menor | Si llegan |
| H6 | El «Qué es» de G.8 sigue diciendo que la copia de D: «es solo respaldo» | menor | En las propuestas del cierre |
| 4, 7, 15, 17, 18, 51 | Matices de la 0.0 | menor | En la tabla de 0.0 |

## 1. F1 · La entrada de v23 y su transcripción (2026-11-30)

### 1.1 La entrada v23 y el inventario

- **`fuentes.yaml`**: la entrada v23 detrás de v22, con la forma de v22: el `fichero` bajo
  «Material adicional de su operativa/Backtest enero 2024/», el `drive_id`
  `1YahjwEm1alaBD66ygsW8G5QthHA0Ftvz` (Aleks, 2026-11-30), `bytes: 2576731302`,
  `fecha_grabacion: "2026-11-30"` por el `creation_time` (15:14:37Z; el nombre local, 16-14-37, va
  una hora por delante, como en v22, y no cambia de día), un comentario de PROCEDENCIA y una
  `naturaleza` con hechos, sin «provisional», con lo que dijo Aleks de su minuto. En el párrafo
  «Subcarpeta "Backtest enero 2024"», una frase con v23.
- **`corpus inventory`**: exit 0, «`OK: manifiesto escrito · heredado_v2: 477 ficheros,
  117,626,282 bytes · material_adicional: 85 ficheros, 9,453,092 bytes · video_original: 23
  ficheros, 109,551,070,007 bytes`». El diff de `manifest.yaml` (13 líneas más y 2 menos) trae
  solo el resumen de `video_original` (de 22 a 23 ficheros y de 106 974 338 705 a 109 551 070 007
  bytes) y la entrada de v23 (1280×720, audio, `duracion_s: 3342.167`, `fps: 30/1`, sha256
  `28b74212…d9d3151a`).
- **`tests/unit/test_inventario.py:171`** pasa a `range(1, 24)`, porque el test enumera los
  vídeos de `fuentes.yaml` y con v23 rompería (0.2).
- **`corpus check --hashes`**: «`OK: el corpus coincide con el manifiesto (hashes)`».

### 1.2 La transcripción y los fotogramas

Uno a uno, en segundo plano, sin ningún make check a la vez. Claude Code iba arrancado con
`CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1` (`env`, una línea).

| Paso | Resultado |
|---|---|
| `corpus transcribe --video v23` | exit 0. `OK: tr-v23-large-v3-int8-float16-fc4f1cb6 (267 segmentos)`, en 6 fragmentos de 93, 53, 38, 36, 25 y 22 segmentos. Lanzado a las 14:40:14 (hora local); el manifiesto es de las 19:45:35 UTC (14:45:35 local): **unos 5 minutos y medio**, entre las dos estimaciones de 0.5. Va sin editar |
| `corpus frames extract --video v23` | exit 0. `OK: fr-v23-91dd217e (3343 fotogramas, 0 extra)`, 548 346 788 bytes en `data/fotogramas/v23` (0,59 GB/h). C: queda con 126 589 894 656 bytes libres. Va sin editar |
| `corpus transcript check` | `OK: 30 transcripciones coherentes con el disco y el glosario` |
| `corpus frames check` | `OK: 23 extracciones coherentes con el disco; 3 obligatorios presentes` (también cierra el punto 14 de 0.0 para v22) |

- **`SHA256SUMS-v23.txt`**, fuera de git: `C:\Users\USER\Desktop\SHA256SUMS-v23.txt` (y una copia en
  la carpeta de trabajo de la sesión), **20 líneas**, una por fichero de `data/transcripciones/v23`
  (`sha256sum` sobre los bytes, con su ruta relativa al repo).
- **Ocultos** (CLI filtrada, `transcript show` sobre el vídeo entero, salida fuera del repo): **6 de
  los 267 segmentos, los 6 por el motivo c** (material reservado o sin sortear). La CLI no da el
  submotivo. Por ventanas de `transcript show` (solo la línea `OCULTOS`, sin texto): ninguno entre
  0:00:00 y 0:48:00; 4 entre 0:48:00 y 0:50:14; 2 entre 0:50:14 y 0:53:41; ninguno después.
- **`kb find` devuelve segmentos de v23**: `kb find "entrada" --video v23` da 40 resultados (solo el
  recuento). Va a la línea de Technical Debt del cierre.

### 1.3 Los huecos sin texto (como dato, sin regla)

Por `anexos/VOZ-ENERO-2024/huecos_v23.py`, que lee solo los `huecos` del manifiesto (sin texto);
salida `anexos/VOZ-ENERO-2024/huecos-v23.txt`. El manifiesto (`hueco_transcripcion_s: 30.0`) trae
**3 huecos**, que suman 0:04:24; **1 de 2 minutos o más**:

| Desde | Hasta | Duración | 2 min o más |
|---|---|---|---|
| 0:14:36 | 0:15:42 | 0:01:06 | no |
| 0:39:37 | 0:42:10 | 0:02:33 | sí |
| 0:49:28 | 0:50:14 | 0:00:45 | no |

`volumedetect` sobre v23 entero: `mean_volume` −38,3 dB y `max_volume` −1,1 dB (v22 daba −20,1 dB
de media, con música; v11, −39,0 dB). Es un dato, no una regla: esta rama no fija ningún umbral
sobre el audio.

### 1.4 Lo que dice la voz, a grandes rasgos (texto filtrado, sin resultados)

- La configuración, **por voz citable**, en `tr-v23-…-fc4f1cb6` 0:03:45-0:04:01: «asumimos los
  siguientes costes como se puede ver allí vale de manera limpia un 0.2 y un 5 de comisión por lote
  por lote 5 de comisión». Va a F4.
- Los días que nombra la voz, en orden: el 2 (de 0:00:01; en 0:02:21-0:02:41, «en la segunda sesión
  vemos que no se ha obtenido el día 2 de enero … ningún trade»), el 3 (0:02:33, 0:04:25), el 4
  (0:05:28), el 5 (0:14:00, 0:17:22), «fecha 6» (0:19:08; el 6 de enero de 2024 fue sábado), el 8
  («el anterior era el día 8», 0:22:02), el 9 (0:21:58), el 10 (0:26:26), el 11 («no había comentado
  el del día 11», 0:39:02), el 12 (0:39:06-0:39:18) y el 26 («adelantaré hasta 26», 0:54:51; «fecha
  26», 0:55:03). **Del 15 al 25 y el 29 no los nombra.** En 0:38:50-0:39:16 dice que, si no nombra
  un día, «claramente tú te vas allí y puedes ver qué día se está desarrollando», por la fecha del
  replay. Eso es F2.
- Abre con «todo lo que digo es regla» (0:00:01). El recuadro del 2026-11-30 de ADR-0100 §2 dice lo
  contrario para este vídeo; va a la PARADA final.

## 3.0 El criterio de F3, copiado del encargo ANTES de comparar

> Antes de comparar, copia al informe este criterio. Es el de VIDEO-JULIO.md §3.2 con las dos decisiones de arriba. La unidad son las 93 filas del libro del 2 al 29.
> - COINCIDE: mismo día, misma dirección y la hora en el mismo minuto que dateStart, leída en el eje del gráfico junto a la caja o la marca del trader (el libro y el gráfico están en Europe/Madrid, UTC+1 en enero); y la entrada del aviso de FX Replay («Stop order executed», o la entrada de un «Closed») a 3 puntos o menos de entryPrice (tolerancia_entrada_puntos, usada aquí solo como tolerancia de lectura).
> - APARECE SIN ENTRADA LEGIBLE: día, dirección y hora por la marca del trader (caja de posición, «be», niveles) o por su voz, sin cifra de entrada. Antes, busca su aviso en los segundos en que el trader nombra la operación.
> - NO APARECE: la sesión del día se ve en el vídeo y la operación no tiene caja, marca ni voz a su hora.
> - NO LOCALIZABLE: el día no se ve en el vídeo (DÍA SIN VÍDEO), o no se puede situar (cuarentena), o la operación cae en un hueco (HUECO DEL ASR). Cada una con su causa.
> - CONTRADICE: aparece con otra dirección, en otro minuto o con la entrada a más de 3 puntos.
> - El stop: «no legible», salvo que un aviso lo traiga; si lo trae, se apunta solo si casa con initialSL, sin escribir ninguna de las dos cifras.
> - La hora a ojo: se lee al minuto solo si el eje tiene marcas cada pocos minutos; si no, es «hora compatible» y esa fila no puede ir a COINCIDE.
> - Aparte, sin resolverlas: las operaciones que el vídeo enseña llenadas y que no tienen fila en el libro, y las que el trader nombra en voz y no se ven.
>
> Regla de lectura, escrita antes de mirar:
> - Esta parte de «Cuándo vale» está COMPROBADA si se cumplen las cuatro: ninguna operación del vídeo queda sin fila; ninguna fila CONTRADICE; ninguna fila de un día que el vídeo enseña está en NO APARECE; y ninguna fila es NO LOCALIZABLE.
> - Si hay filas NO LOCALIZABLES y se cumplen las otras tres, la lectura es «sin fallos, con N filas sin comprobar»: se listan por día y causa, y la PARADA final lo lleva al consultor sin proponer sacar días de §3. Sacar días de §3, o leer «no válida», no lo decide esta rama: lo que proponga el consultor iría a Aleks y, si cambia ADR-0100, por un recuadro con su decisión.
> - Si hay operaciones del vídeo sin fila, o filas en CONTRADICE o en NO APARECE, se dice con su lista y la rama sigue. La lectura (comprobada, o qué falta; ADR-0100 §2 prevé «no válida») la decide el consultor en la PARADA final.

## 2. F2 · Qué días enseña el vídeo (parcial: solo la voz y el piloto)

Por la voz filtrada (§1.4) y los fotogramas del piloto (registro:
`anexos/VOZ-ENERO-2024/fotogramas.txt`, líneas 1 a 4). El contador de v22 lo da VLC, que en v23
reproduce `2026-11-27 17-43-40.mp4`, el fichero de v22.

| Día | Filas del libro | Instante de v23 | Instante de v22 (contador) | Cómo se sitúa |
|---|---|---|---|---|
| 2 | 3 | 0:00:01-0:02:10 | antes del principio de v22: la voz dice en 0:02:33-0:02:41 que «en el vídeo se me llegó a saltar … el día 2» | voz; en los 2 primeros minutos de v23 no se abre ningún fotograma |
| 3 | 2 | 0:02:21-0:05:13 | hasta 01:45 (fotogramas 1 y 2: «Wed 3 Jan '24») | voz y fotogramas; su mañana cae en los 2 primeros minutos de v22 |
| 4 | 5 | desde 0:05:28 | 04:20 (fotograma 3: H4, eje hasta el 8 de enero, velas hasta el 4) | voz y fotograma |
| 5, «6», 8, 9, 10, 11, 12 y 26 | — | 0:14:00, 0:19:08, 0:22:02, 0:21:58, 0:26:26, 0:39:02, 0:39:06 y 0:54:51 | sin leer | solo la voz, a falta de fotogramas (la rama paró en el piloto) |
| 15 a 25 y 29 | 51 (10 días de mercado) | la voz no los nombra; en 0:54:51 dice «adelantaré hasta 26 vale para que no sea muy extenso» | sin leer | sin situar: hacen falta fotogramas localizados por la voz de 0:42:10-0:54:46 para saber si se ven o se saltaron |

- El contador queda **comprobado** (piloto): el fotograma de v22 en 0:04:20 (línea 4) enseña el
  mismo gráfico H4 que v23 en 0:05:32 con el contador en 04:20 (línea 3). La duración total no se
  ve: la captura de v23 corta la barra de VLC.
- Lo que el encargo da por hecho y no se cumple: **v22 no empieza en el día 2**. La voz lo dice
  (0:02:33-0:02:41) y lo confirman los contadores: en 01:18 y 01:45 v22 ya está en la tarde del 3.
  El día 2 solo sale en los 2 primeros minutos de v23, que el trader comenta sin VLC a la vista o
  con otra cosa (no se ha mirado: no se abre ningún fotograma ahí).
- Que falten del 15 al 25 y el 29 en la voz **no está medido** como DÍA SIN VÍDEO. Solo es lo que
  dice la voz. Si se confirma, son 10 días y 51 filas NO LOCALIZABLES: más de tres, PARADA de F2.

## 3.1 El piloto (día 3, el primero que v23 enseña con v22 a la vista)

El día 2 no puede ser el piloto: su voz cae entera en los 2 primeros minutos de v23, que no se
miran, y no da horas ni direcciones.

| Fila | Día | Madrid | Libro | Categoría | En el vídeo |
|---|---|---|---|---|---|
| 4 | 01-03 | 09:31:45 | compra | **NO LOCALIZABLE (ARRANQUE DE v22)**: causa que el criterio no prevé | en v22 cae antes del contador 01:18, en sus 2 primeros minutos, que no se abren (tampoco desde v23 a ese contador); la voz no la nombra |
| 5 | 01-03 | 13:24:00 | venta | **CONTRADICE** (entrada a 10 puntos; hora compatible) | v23 0:04:30 (línea 1): caja vendedora desde hacia las 13:25 en un eje de 15 en 15 minutos, y aviso «Closed your open position» con la entrada media de una venta a **10 puntos** de `entryPrice`. v23 0:03:16 (línea 2): la misma herramienta de posición |

**Ninguna fila en COINCIDE ni en APARECE: el piloto no llega a dos, y la regla del encargo dice
PARADA** (abajo).

Lo que no se usa: el aviso trae también el precio de cierre, que no se lee ni se usa; la caja
enseña el desenlace. No se han copiado ni contado.

## PARADA 1 · El piloto (F3) y lo que ya se ve de F2

**Qué dice el encargo:** «Primero, un piloto con el primer día que sitúe v23. Si se localizan al
menos dos filas en COINCIDE o en APARECE, sigue con el mes entero; si no, PARADA con lo que viste y
una propuesta.»

**Lo que vi**, sin resultados ni precios:

1. v23 es lo que dice el recuadro: VLC reproduce v22 con su contador a la vista, y el contador es
   el de v22 (comprobado en 04:20).
2. **v22 no tiene el día 2** (lo dice la voz, y los contadores lo confirman). El día 2 se comenta en
   los 2 primeros minutos de v23, sin fotogramas, y la voz no da horas ni direcciones.
3. **Los 2 primeros minutos de v22 llevan la mañana del día 3** (la compra de las 09:31). Con la
   regla de no abrir el arranque de v22, esa fila no se puede mirar. El criterio no tiene causa
   para eso. La he llamado NO LOCALIZABLE (ARRANQUE DE v22).
4. **La venta de las 13:24 del día 3 sale en el vídeo con su caja y su aviso**, con la dirección y
   una hora compatibles, pero **la entrada media del aviso está a 10 puntos de `entryPrice`**. No es
   el spread de 0,2 pips (2 puntos). Con una sola fila no se sabe si es de esa operación o
   sistemático (FX Replay llenando la stop más lejos que el nivel que anota el libro). Eso también
   importa para F4 y para la P de ADR-0100 §3.
5. **La voz no nombra del 15 al 25 ni el 29** y dice «adelantaré hasta 26 vale para que no sea muy
   extenso» (0:54:51). Si de verdad se los salta, son 10 días y 51 filas, y el recuadro de ADR-0100
   §2 pedía «día por día y sin saltarse ninguno».

## Lo que necesito que decidas

0. **Seguir con el mes entero o no.** Opciones: (a) seguir con F2 y F3 para todo el mes con el
   criterio como está, apuntando el Δ de cada aviso, con la fila 4 en NO LOCALIZABLE (ARRANQUE DE
   v22) y el día 2 en NO LOCALIZABLE; (b) parar aquí y que Aleks le pida al trader lo que falta
   antes de seguir (abajo, punto 2). Recomiendo (a): el piloto no falla por el método (el contador
   funciona y la operación se ve), falla porque el día 3 solo tiene dos filas y una cae en el
   arranque. El mes entero dirá si el Δ de 10 puntos es sistemático y qué días se ven, y es lo que
   el consultor necesita para el punto 2. Coste de (b): una ronda más con el trader sin saber
   todavía qué pedirle exactamente.
1. **El arranque de v22 (sus 2 primeros minutos).** Opciones: (a) mantener la regla y contar sus
   filas como NO LOCALIZABLE (ARRANQUE DE v22), una causa nueva; (b) permitir abrir fotogramas de
   v22 en su arranque cuando el contador leído en v23 los sitúe en un día de enero de 2024.
   Recomiendo (a): la lección (6) nació de un arranque que enseñaba otro mes, y v22 tiene voz del
   trader en sus primeros segundos que no se ha leído. Coste de (a): una fila más sin comprobar (la
   4), además de las tres del día 2.
2. **Los días que la voz no nombra (15 al 25 y 29) y el día 2.** Opciones: (a) cuando el mes entero
   (decisión 0) diga cuáles no se ven, que Aleks le pida al trader un segundo vídeo de voz con esos
   días y con el día 2; (b) pedírselo ya, con lo que dice la voz. Recomiendo (a): «adelantaré» puede
   ser solo que pasa rápido, y los fotogramas de 0:42:10-0:54:46 dirán si los días se ven en
   pantalla. Coste de (a): esperar a la medida.
3. **El Δ de 10 puntos de la fila 5.** No pide decisión ahora: se apunta en cada fila del mes (si
   sigues con 0 (a)). Lo dejo dicho porque, si es sistemático, la regla de lectura de F3 daría
   CONTRADICE en casi todo el mes por un efecto de la plataforma, y entonces habría que decidir si
   la tolerancia de lectura de 3 puntos es la adecuada para un aviso de FX Replay.

Espero tu respuesta a la PARADA.

## Las exposiciones de cada día

- **2026-11-30**: tres filas en HOLDOUT-EXPOSICIONES, cada una antes de su `make check`: la
  apertura y la fase 0; F1 (el minuto de Aleks, el registro de v23 y su texto entero por la CLI
  filtrada); y el piloto (cuatro fotogramas de enero de 2024 que pueden enseñar el resultado de
  una operación, y una `entryPrice` comparada fuera del repo). Ningún agregado.

## Los make check de la rama

| Commit | exit | passed | SELLO | PICO DE MEMORIA |
|---|---|---|---|---|
| 13751081 apertura | 0 | 3845 (6 xfailed) | `0ce30969…` | 578 MiB |
| 2d6c164b F1 | 0 | 3845 (6 xfailed) | `13614287…` | 580 MiB |

## Estado

EN CURSO: PARADA 1 (el piloto de F3).
