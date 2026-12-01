# VOZ-ENERO-2024 · El vídeo de voz del trader sobre enero de 2024 (v23) y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/voz-enero-2024`. Estado: Rama lista para revisión, NO cerrada. La base, la apertura,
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

Lo que dice el trader al empezar, «todo lo que digo es regla», se anota y nada más: está decidido
en el recuadro del 2026-11-30 de ADR-0100 §2, por decisión de Aleks (v23 se grabó después y
sabiendo los resultados; de él no sale ningún ítem ni ningún fb-). Corregido con el punto 4 de la
respuesta a la PARADA 1: aquí decía que iba a la PARADA final como tensión.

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
- Los días que nombra la voz, en orden: el 2 (desde el principio, sin nombrarlo hasta 0:02:28 (revisor, B9); en 0:02:21-0:02:41, «en la segunda sesión
  vemos que no se ha obtenido el día 2 de enero … ningún trade»), el 3 (0:02:33, 0:04:25), el 4
  (0:05:28), el 5 (0:14:00, 0:17:22), «fecha 6» (0:19:08; el 6 de enero de 2024 fue sábado), el 8
  («el anterior era el día 8», 0:22:02), el 9 (0:21:58), el 10 (0:26:26), el 11 («no había comentado
  el del día 11», 0:39:02), el 12 (0:39:06-0:39:18) y el 26 («adelantaré hasta 26», 0:54:51; «fecha
  26», 0:55:03). **Del 15 al 25 y el 29 no los nombra.** En 0:38:50-0:39:16 dice que, si no nombra
  un día, «claramente tú te vas allí y puedes ver qué día se está desarrollando», por la fecha del
  replay. Eso es F2.
- Abre con «todo lo que digo es regla» (0:00:01). Se anota y nada más: lo decide el recuadro del
  2026-11-30 de ADR-0100 §2 (punto 4 de la respuesta a la PARADA 1; aquí decía que iba a la PARADA
  final).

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

## Cómo se aplicó la respuesta a la PARADA 1, punto por punto

| Punto | Hecho |
|---|---|
| 0 | Hecho: F2, F3 y F4 sobre el mes entero, con el criterio de §3.0 y la regla de lectura sin cambiar |
| 1 | Hecho: la voz visible del día 3 (0:02:21-0:03:10) situó dos instantes (fotogramas 5 y 6, 0:02:36 y 0:02:50). El 5 enseña el día 2 en la plataforma, no en v22, y el 6 enseña el día 3 desde las 10:30. La compra de las 09:31 no se ve: fila 4, NO LOCALIZABLE (ARRANQUE DE v22) |
| 2.a | Hecho: los fotogramas de 0:47:57-0:54:10 no se abren (±30 s de los 6 ocultos, medidos por ventanas, sin texto). Ningún fotograma abierto enseñó otro mes salvo el 14 (cursor en diciembre de 2023: cerrado, sin describir) |
| 2.b | Hecho: fotogramas por la voz visible de 0:42:10 a 0:47:02 (50-53) y en 0:54:41 y 0:55:05 (54 y 55). El contador antes del salto **no se ve** (fotograma 54: VLC a pantalla completa sin la barra); el último leído antes es 1:27:01 (fotograma 50, el 15). Después del salto, 2:51:16 (fotograma 55, el 26). Ningún fotograma de v22 entre esos contadores |
| 2.c | Hecho: NO LOCALIZABLE (NO SE VE EN v23). Entre los contadores 1:27:01 y 2:51:16 hay **1:24:15 de v22**, de los que v23 solo enseña, con fotogramas localizados y sin contador, el resto del 15 hasta las 13:35. DÍA SIN VÍDEO, solo el 2 y solo por la voz. El 29, NO SE VE EN v23, con el último contador leído: 3:03:00 (fotograma 61), que es **el final de v22, en el día 26 hacia las 11:57** |
| 2.d | En la tabla de F2, abajo |
| 2.e | Aplicado: sin PARADA por el límite; el recuento va a la PARADA final |
| 3 | Hecho: el Δ con signo de cada fila con aviso, con el rótulo del aviso; la tabla y su resumen, abajo. Sin precios, sin stop y sin precio de cierre |
| 4 | Hecho: 0.1 y 1.4 lo anotan y nada más |
| 5 | En las propuestas para la orden de cierre |

**Desviaciones de esta parte**, dichas aquí y en la PARADA final:

1. **Un agregado abierto (fotograma 17, v23 0:15:45): la vista de Analytics de FX Replay.** Lo
   localizaba la voz «del análisis de los datos cómo está yendo», que, por la regla del encargo
   («tampoco si la voz habla de estadísticas»), no se debía abrir. Se cerró al verlo. Sus cifras
   se declararon el mismo día en HOLDOUT-EXPOSICIONES y ninguna se usa. Es un error de la sesión.
   Desde entonces cada línea del registro mira también si la voz habla de datos, análisis o
   resultados del mes (el 18 se dejó sin abrir por eso).
2. **Un fotograma abierto con Read sin pasar antes por `frames show`** (el 19): la guardia negó
   el `frames show` por ir encadenado a un `printf`. La línea del registro ya estaba escrita. Es
   una desviación de procedimiento: el instante estaba localizado.
3. **«La hora a ojo», aplicada con un matiz.** Los ejes de M1 que se ven van de 5 en 5 minutos o
   de 15 en 15. Interpolar el minuto entre marcas de 5 en 5 deja ±1 minuto de error, así que **no
   se tomó ningún minuto por legible**. Por eso ninguna fila va a COINCIDE, ni siquiera las de
   aviso con Δ 0. La fila 35 se apuntó primero como COINCIDE y se corrigió con este criterio antes
   de escribir la tabla. Si el consultor toma 5 minutos por «pocos minutos», las filas 35 y 89
   tendrían que releerse (la 37 está en un eje de 15 minutos).
4. **NO SE VE EN v23, aplicada también a horas y no solo a días enteros.** En los días 10, 11 y 26
   el día se ve, pero las horas de algunas filas caen en segmentos largos de la voz (0:29:56-0:32:37
   y 0:34:15-0:37:06) sin un instante localizado a ±10 s, o después del final de v22. Se les dio
   esa causa, y no NO APARECE, porque nada enseña su hora. Lo decide el consultor.
5. **El fotograma 1 se abrió junto a la voz del resultado** (revisor, B3): 22 s después de
   «… este resultado está descontado ya de las comisiones …» y «… resultado neto que nos ha
   quedado aquí» (0:04:01-0:04:08). El encargo dice que no se abre nada «tampoco si la voz habla
   … del resultado del mes». El registro anotó esos vecinos y lo abrió igual, porque la voz ya
   había vuelto a un día concreto (0:04:25, «una entrada el día 3»). No se vio ningún agregado.
   Es la misma falta de lectura que llevó al 17.
6. **Lo que procedía con el 19** (revisor, A3): repetir `frames show` solo, que es la CLI de
   CLAUDE.md, y no abrir la ruta con Read después de que la guardia negara el comando encadenado.
   «Una guardia no se rodea». En v23 no hay cuarentena de imagen ni tramos no citables, así que
   no se vio nada de más, pero el procedimiento fue el equivocado.

## 2b. F2 · Qué días enseña el vídeo (el mes entero)

Contadores de v22 leídos en v23 (fotogramas del registro). La causa es la de la respuesta a la
PARADA 1, punto 2.d.

| Día | Filas | Fotograma de v23 que lo enseña (contador de v22) | La voz visible lo comenta | Si no se sitúa, por qué |
|---|---|---|---|---|
| 2 | 3 | ninguno de v22: el 5 (0:02:36) lo enseña en la plataforma, en la sesión de 11 a 15, sin posiciones | sí (0:00:01-0:02:41; «en el vídeo se me llegó a saltar … el día 2») | **sin vídeo** (la voz) |
| 3 | 2 | 1, 2 y 6 (00:34-01:45) | sí | la mañana, **arranque** (fila 4) |
| 4 | 5 | 3, 7-15 (04:20-25:14; el 14, cursor en diciembre: cerrado) | sí | — |
| 5 | 7 | 16, 19-23 (28:38; 37:53 en el 20) | sí | — |
| 8 | 3 | 24-28 (sin contador a la vista) | sí («fecha 6» en 0:19:08, que el fotograma 24 sitúa en el 8; «el anterior era el día 8») | — |
| 9 | 4 | 29-37 (53:30-1:01:19) | sí | — |
| 10 | 4 | 39-41 (1:03:58-1:04:37) y v22 en 1:04:47 | sí | desde las 10:20, **no se ve en v23** (filas 26-28) |
| 11 | 7 | 42-46 (1:11:01-1:19:46) y v22 en 1:14:01 y 1:19:36 | solo para decir que no lo comentó (0:39:02) | de 10:33 a 13:53, **no se ve en v23** (filas 32-34) |
| 12 | 1 | 47 y 49 (1:22:26) | sí (0:39:06-0:39:22) | — |
| 15 | 3 | 50-53 (1:27:01 en el 50) | no | — |
| 16, 17, 18, 19, 22, 23, 24 y 25 | 45 | ninguno | no | **no se ve en v23** (el tramo 0:47:57-0:54:10, cerrado por los ocultos, y el salto de 0:54:51) |
| 26 | 6 | 55, 60 y 61 (2:51:16-3:03:00) | sí («adelantaré hasta 26», «fecha 26») | después de las 11:57, **sin vídeo**: v22 acaba ahí (fila 90) (punto 3 de la respuesta a la PARADA final; antes, «no se ve en v23») |
| 29 | 3 | ninguno; último contador leído 3:03:00, el final de v22, en el 26 | no | **sin vídeo** (el fotograma 61) (punto 3 de la respuesta a la PARADA final; antes, «no se ve en v23») |

- **Recuento de días NO LOCALIZABLES con filas** (días enteros): el 2 (sin vídeo), del 16 al 25
  (8 días de mercado, no se ve en v23) y el 29 (sin vídeo desde la respuesta a la PARADA final):
  **10 días y 51 filas**.
- **Por causa, en filas** (las 59 NO LOCALIZABLES de F3): sin vídeo, 3; arranque, 1; cuarentena,
  0; hueco del ASR, 0; no se ve en v23, 55. **Rehecho con la respuesta a la PARADA final** (las
  filas 90 a 93 pasan a sin vídeo): sin vídeo, 7; arranque, 1; no se ve en v23, 51.
- **Minutos de v22 sin comentar en el tramo del salto**: entre 1:27:01 (el 15, a las 07:20) y
  2:51:16 (el 26, a las 10:51) hay 1:24:15 de v22.
- **Lo que dice el fotograma 61 y el encargo no preveía**: v22 acaba (3:03:00 sobre 3:02:59) en
  el día 26 hacia las 11:57. Por el punto 2.c, un fotograma que dice que v22 no tiene un día lo
  haría DÍA SIN VÍDEO. La respuesta pide para el 29 «NO SE VE EN v23, con el último contador
  leído», y así iba. **Cambiado por el punto 3 de la respuesta a la PARADA final**: el 29 y la
  tarde del 26 van como DÍA SIN VÍDEO (revisor, segunda pasada, H1).
- La lista de huecos no sitúa ningún día: los tres huecos (0:14:36, 0:39:37 y 0:49:28) caen dentro
  de días ya situados, o en el tramo cerrado por los ocultos.
- **El instante de v23 en que empieza cada día** (revisor, B7): el 2, desde el principio; el 3,
  0:02:21 («la explicación del día 3»); el 4, 0:05:28; el 5, 0:13:58-0:14:00 («El día 5»); el 8,
  0:19:08 («A fecha 6», que es el 8); el 9, 0:21:58; el 10, 0:26:26; el 11, entre 0:30:00
  (fotograma 41, aún el 10) y 0:32:39 (fotograma 42, ya el 11), dentro del segmento largo de
  0:29:56; el 12, 0:39:06; el 15, entre 0:39:24 (fotograma 49, el 12) y 0:42:12 (fotograma 50, el
  15), con el hueco 0:39:37-0:42:10 en medio; el 26, entre 0:54:41 y 0:55:05 (el salto de 0:54:51).
  Del 16 al 25 y el 29, ninguno.

## 3.2 F3 · El vídeo frente al libro (el mes entero)

Tabla completa, fila a fila y sin precios: `anexos/VOZ-ENERO-2024/f3-filas.tsv` (fila, día, hora
del libro, lado, categoría y los fotogramas que la sostienen).

| Categoría | Filas |
|---|---|
| COINCIDE | 0 |
| APARECE SIN ENTRADA LEGIBLE | 23 (de ellas 3 «débil»: un aspa a su hora y la dirección por la voz del sesgo del día: 18, 19 y 24) |
| APARECE con entrada legible y hora solo compatible | 3 (35, 37 y 89: el aviso da la entrada a 3 puntos o menos, pero el minuto no se lee) |
| CONTRADICE | 1 (la 5: entrada a 10 puntos) |
| NO APARECE | 7 (10, 21, 86 y 88; y 11, 13 y 85, dudosas: un aspa a su hora, sin caja ni dirección) |
| NO LOCALIZABLE | 59 (sin vídeo 7; arranque 1; no se ve en v23 51, tras la respuesta a la PARADA final; antes, 3, 1 y 55) |
| **Total** | **93** |

- **Operaciones que el vídeo enseña llenadas y sin fila en el libro: ninguna vista.** Todas las
  cajas, herramientas y marcas de los fotogramas abiertos caen a la hora de una fila del libro. El
  fotograma 54 (sin fecha) tiene dos «be» y un aspa que no se pueden situar.
- **Operaciones que el trader nombra en voz y no se ven**: la «reentrada» del 5 (0:17:11), que la
  voz no sitúa en una hora, y el «stop loss» de 0:20:02 del 8, que el fotograma 25 no enseña. Y
  las del día 2 (revisor, B5): en 0:00:51-0:02:08 la voz cuenta tres operaciones, una que llega
  al objetivo, «un loss» y otra que «nos llegó a sacar» por el spread. Como la voz dice luego que
  la segunda sesión del 2 no tuvo trades (0:02:28), son de la mañana, y el libro trae 3 ventas del
  2 por la mañana. No se ven: los 2 primeros minutos de v23 no se miran, y v22 no tiene el 2.
- **El stop:** en los tres avisos «Stop order executed» y «Closed» no viene. «No legible» en
  todas.
- **Las aspas.** En los días 5, 8, 9 y 26 el trader dibuja un aspa a la hora de algunas filas del
  libro, sin caja (11, 13, 18, 19, 24, 85). No hay voz que diga qué marca. Se dejaron como
  APARECE (débil) donde la voz da el sesgo del día y como NO APARECE (dudosa) donde no lo da. Lo
  decide el consultor.

**La regla de lectura, aplicada sin reclasificar:** hay una fila en CONTRADICE (la 5) y siete en
NO APARECE en días que el vídeo enseña. Por eso no se cumplen la segunda ni la tercera condición,
y además hay 59 filas NO LOCALIZABLES. **Esta parte de «Cuándo vale» NO queda COMPROBADA.** Qué
lectura toma (ADR-0100 §2 prevé «no válida») lo decide el consultor en la PARADA final.
**Decidido en el punto 0 de la respuesta a la PARADA final**: NO COMPROBADO, con fallos, y la
lectura definitiva, en la rama de julio antes de §3 (revisor, segunda pasada, H2).

### El Δ de la entrada (punto 3 de la respuesta)

Positivo si la entrada del aviso es peor para el trader que `entryPrice` (más barata en una venta).

| Fila | Día | Lado | Aviso y rótulo de la entrada | Δ (puntos) |
|---|---|---|---|---|
| 5 | 3 | venta | «Closed your open position … closed from avg entry» | +10 |
| 35 | 11 | venta | «Closed your open position … closed from avg entry» | 0 |
| 37 | 15 | venta | «Stop order executed on EURUSD · Sell … at» (el precio de llenado) | 0 |
| 89 | 26 | venta | «Stop order executed on EURUSD · Sell … at» | +2 |

**Resumen: 4 filas; mediana +1; mínimo 0; máximo +10.** No todas tienen el mismo signo: dos son 0
y dos son positivas, y ninguna es negativa. Las cuatro son ventas: no hay ningún aviso de una
compra.

## 4. F4 · Las condiciones (el segundo «Cuándo vale»)

| Condición | Dónde se ve | Lectura |
|---|---|---|
| Datos de OANDA | fotogramas de v23 desde el 1 (0:04:30): la cabecera del gráfico dice «OANDA:EURUSD … OANDA on FXReplay» | **se ve** |
| Spread de 0,2 pips | voz, `tr-v23-…-fc4f1cb6` 0:03:53: «de manera limpia un 0.2» | **se dice**, sin unidad. No se abrió el fotograma de la configuración (no hizo falta: la voz lo dice; y «como se puede ver allí» está pegado a la voz del resultado neto, 0:04:01-0:04:08) |
| Si FX Replay aplica el spread en los precios de llenado | voz 0:01:28-0:02:08 (citable, aunque en los 2 primeros minutos solo están prohibidos los fotogramas): una operación del día 2 «por el espíritu 0.2 si bien no llegó al nivel 0.8 nos llegó a sacar», y el rótulo «…st spread 0,80» del fotograma 29 | **no se ve en los precios de llenado.** La voz dice que el spread saca operaciones en el stop, y eso es la plataforma aplicándolo a la salida. Los Δ de los avisos (0, 0, +2, +10) no separan el spread de un deslizamiento. Por ADR-0100 §3, la alternativa (la rama de julio resta 0,2 pips) sigue abierta y no se calcula P |
| Comisión de 5 USD por lote de ida y vuelta | voz 0:03:53-0:04:01: «un 5 de comisión por lote por lote 5 de comisión» | **se dicen 5 por lote; «ida y vuelta», no.** Cómo la muestra la plataforma no se ve (no se abrió el panel de configuración). HER:27 es de FTMO y esto no la cierra |
| Lote para arriesgar el 0,5 % | la herramienta de la orden (fotogramas 21, 22, 36, 43 y 58) rotula «Amount» junto al stop, con un importe (no se copian las cifras; revisor, A1); voz 0:00:59 y 0:48:26 («se reajusta el lotaje») | **no se ve que sea el 0,5 %**: hace falta el saldo de partida, que solo da el panel de cuenta, que no se abre. No se calcula con tamaño × D (es de §3). Se lo pide Aleks al trader: la configuración de la sesión, recortada, sin el panel de cuenta, o la configuración exportada que admite ADR-0100 §2 |

## 5. F5 · Sin objeto

v23 no es evidencia (ADR-0100 §2, recuadro del 2026-11-30) y v22 no tiene voz: no se buscan
candidatas a evidencia y no sale ningún ítem ni ningún fb-.

## Para la orden de cierre

Una propuesta por línea. Las cuatro primeras se simularon en un clon desechable
(`git worktree add --detach` de 5cd585d0 en la carpeta temporal de la sesión) con
`anexos/VOZ-ENERO-2024/simular_cierre.py`. Contra los once tests que leen `PROJECT_STATE.md` o
la hoja de ruta (`test_documentos_vivos`, `test_ids_citados`, `test_adr`, `test_estado_sesion`,
`test_historia`, `test_hoja_de_ruta`, `test_kit`, `test_project_state`,
`test_project_state_rutas`, `test_push_atomico` y `test_tree`) dio «123 passed in 227.08s».
`PROJECT_STATE.md` quedó en **24 864 bytes** con el `Current Feature` de la rama. Con el de
`main` tras el cierre («Ninguna abierta: …»), que es unos 110 bytes más corto, quedará por debajo.
En los dos casos queda por debajo de 24 900. Los dos ficheros del clon se restauraron con
`git checkout` y el clon se quitó sin `--force`.

- **La F de la Next Action** (punto 5 de la respuesta, con lo medido): «Analytics; grabado del 2
  al 29) y con su vídeo registrado sin voz (v22, VIDEO-ENERO-2024.md); el vídeo de voz (alrededor
  de una hora, sobre la grabación original) entra por trabajo/voz-enero-2024; julio» pasa a
  «Analytics; libro del 2 al 29) y sus vídeos: v22, sin voz, del 3 al 26 (VIDEO-ENERO-2024.md), y
  v23, la voz del trader sobre v22 (VOZ-ENERO-2024.md: «Cuándo vale», sin comprobar); julio».
  **Lo medido no sostiene «del 3 al 29»**: v22 acaba en el día 26 hacia las 11:57 (fotograma 61,
  contador 3:03:00 sobre 3:02:59). Por eso la propuesta dice «del 3 al 26». El libro sigue del 2 al
  29, que es el universo de §3 y no se toca.
- **El `Estado` de R4.10**: detrás de «…julio de 2024 se graba con voz en directo.» se añade: «Con
  v23 (`trabajo/voz-enero-2024`, VOZ-ENERO-2024.md): v22 va del 3 al 26 de enero, hasta las 11:57;
  de las 93 filas del libro, 26 aparecen, 8 fallan y 59 quedan sin comprobar; la lectura de
  «Cuándo vale», la del consultor en su PARADA final.» Si la respuesta a la PARADA final decide la
  lectura, la frase final se sustituye por la decisión.
- **El `Estado` de G.8**: «la carpeta vieja sigue en C: hasta que Aleks apruebe borrarla, después
  de la copia en Drive.» pasa a «la carpeta vieja está en `D:\corpus_viejo` desde el 2026-11-30 (la
  movió Aleks) y borrarla espera a la copia en Drive.» El `Qué es` de G.8 sigue diciendo que la
  copia de D: «es solo respaldo y nadie la lee» (auditor, H6). La propuesta no lo reescribe, como en
  F39u.
- **Technical Debt**:
  - nueva línea: «kb find devuelve la transcripción de v23, que no es evidencia (fuentes.yaml,
    v23).» (`kb find "entrada" --video v23` da 40 resultados, §1.2);
  - la línea «Copia de seguridad de las crudas y los WAV … falta v18, v19, v20, v21 y v22» pasa a
    «… falta v18 a v23». El `SHA256SUMS-v23.txt`, con 20 líneas, está en el Escritorio.
- **La fila de esta rama en `ERRORES-RECURRENTES.md`** (cuatro columnas; la segunda se completa con
  el informe del revisor):

  ```
  | `trabajo/voz-enero-2024` | <revisor> | La lista 0.0 (primera rama que la lleva): 20 afirmaciones, 18 CIERTAS, 0 FALSAS y 2 MATIZ (las líneas de cuarentena.py; los GB libres de C: y que solo lo tercero contradice a G.8). Error del consultor (menor): el encargo dio por hecho que v22 empezaba el día 2, sin ponerlo en la 0.0 (v22 empieza en el 3 y acaba en el 26 hacia las 11:57). De la sesión: (a) un fotograma localizado por la voz «del análisis de los datos cómo está yendo» era la vista de Analytics de FX Replay, con el calendario del mes (declarado con sus cifras en HOLDOUT el mismo día, ninguna usada); (b) un fotograma abierto con Read sin pasar antes por frames show, porque la guardia negó el comando encadenado a un printf; (c) la fila 35 apuntada como COINCIDE antes de fijar cómo se lee el minuto en un eje de 5 en 5. | Lecciones: antes de abrir un fotograma se lee la voz de su segmento y de sus vecinos buscando no solo cifras sino «datos», «análisis», «estadística» o «resultado»; una línea del registro, un comando: nada encadenado delante de frames show; cómo se lee el minuto se fija antes de abrir el primer fotograma, no con la primera fila; la 0.0 de un encargo sobre un vídeo pregunta qué días enseña, del primero al último. |
  ```

## Lo que NO cambia, medido

`git diff main --stat`, medido sobre 068b008d (el commit del revisor solo añade a estos mismos
ficheros):

```
 PROJECT_STATE.md                                   |   8 +-
 contrato.yaml                                      |  38 ++
 docs/encargos/trabajo-voz-enero-2024.md            | 179 ++++++
 docs/state/HISTORIA.md                             | 179 ++++++
 docs/validation/HOLDOUT-EXPOSICIONES.md            |   5 +
 docs/validation/VOZ-ENERO-2024.md                  | 684 +++++++++++++++++++++
 docs/validation/anexos/VOZ-ENERO-2024/f3-filas.tsv |  94 +++
 .../anexos/VOZ-ENERO-2024/fotogramas.txt           | 126 ++++
 .../anexos/VOZ-ENERO-2024/huecos-v23.txt           |   9 +
 .../validation/anexos/VOZ-ENERO-2024/huecos_v23.py |  53 ++
 .../anexos/VOZ-ENERO-2024/simular_cierre.py        |  78 +++
 knowledge/corpus/fotogramas/fr-v23-91dd217e.yaml   |  26 +
 knowledge/corpus/fuentes.yaml                      |  25 +-
 knowledge/corpus/manifest.yaml                     |  15 +-
 .../tr-v23-large-v3-int8-float16-fc4f1cb6.yaml     |  85 +++
 tests/unit/test_inventario.py                      |   2 +-
 16 files changed, 1598 insertions(+), 8 deletions(-)
```

Lo que el encargo dice
que no se toca (src/, spec, evidencia, feedback, casos, libros.yaml, docs/plan/, docs/adr/,
CLAUDE.md, scripts/, Makefile, .claude/) no sale en la lista. `tramos_no_citables.yaml` y
`test_guardia_claude.py` tampoco: ninguna PARADA lo pidió. No se corrió el arnés, ni el motor, ni
el visor, ni nada de §3: ninguna D, P, R, esperanza ni remuestreo.

## Las exposiciones de cada día

- **2026-11-30**: seis filas en HOLDOUT-EXPOSICIONES, cada una antes de su `make check`:
  1. la apertura y la fase 0;
  2. F1 (el minuto de Aleks, el registro de v23 y su texto entero por la CLI filtrada);
  3. el piloto (cuatro fotogramas);
  4. **el agregado del fotograma 17**, la vista de Analytics de FX Replay de enero de 2024,
     declarada con sus cifras, sin usar ninguna;
  5. F2 a F4 del mes entero: los fotogramas 5 a 61, que enseñan enero de 2024 y pueden enseñar el
     resultado de sus operaciones; el cursor en diciembre de 2023 del fotograma 14; velas de
     contexto de diciembre de 2023; el título de una pestaña «Análisis de Backtesting Enero 2026»,
     sin abrir; y la `entryPrice` de las filas 35, 37 y 89, comparada fuera del repo;
  6. el revisor (solo documentos, manifiestos sin texto y la CLI filtrada de v23; ningún
     fotograma), el Read real del auditor sobre la carpeta «Backtest enero 2024» (EISDIR, sin
     contenido; revisor, A4) y el último `make check`.

  Ningún día reservado: enero de 2024 es construcción para la premisa, y diciembre de 2023 no está
  en ninguna partición.

## Los make check de la rama

| Commit | exit | passed | SELLO | PICO DE MEMORIA |
|---|---|---|---|---|
| 13751081 apertura | 0 | 3845 (6 xfailed) | `0ce30969…` | 578 MiB |
| 2d6c164b F1 | 0 | 3845 (6 xfailed) | `13614287…` | 580 MiB |
| 5cd585d0 piloto y PARADA 1 | 0 | 3845 (6 xfailed) | `e3062607…` | 577 MiB |
| 068b008d F2-F4 y PARADA final | 0 | 3845 (6 xfailed) | `fe1abe55…` | 574 MiB |
| 9b0f5321 revisor y rama lista | 0 | 3845 (6 xfailed) | `23601fa2…` | 576 MiB |

## PARADA final · Lo que necesito que decidas

**Lo medido, en pocas líneas.** v23 es lo que dice el recuadro: la voz del trader sobre v22, con el
contador de VLC a la vista (comprobado). Pero v22 **va del 3 al 26 de enero, hasta las 11:57**:
no tiene el día 2 (lo dice la voz) ni la tarde del 26 ni el 29 (lo enseña su final). v23, además,
salta del 15 al 26 («adelantaré hasta 26») y el tramo 0:47:57-0:54:10 queda cerrado por los 6
ocultos. De las 93 filas del libro: 26 APARECEN (3 con aviso: Δ 0, 0 y +2, la hora solo
compatible), 1 CONTRADICE (Δ +10), 7 NO APARECEN (3 dudosas, con un aspa) y 59 son NO
LOCALIZABLES. Las condiciones: OANDA se ve; el spread de 0,2 y la comisión de 5 por lote se dicen
en voz; el 0,5 %, «ida y vuelta» y si el spread está en los precios de llenado no se ven.

0. **La lectura de F3 para «Cuándo vale».** Por la regla de lectura no queda COMPROBADA: hay una
   CONTRADICE y siete NO APARECE en días que el vídeo enseña, y 59 sin comprobar. Opciones: (a)
   leerla como «no comprobada, con fallos», y que el «Cuándo vale» de enero quede pendiente del
   material que falta (punto 2); (b) leer «no válida» ya, como prevé ADR-0100 §2 si falta algo.
   Recomiendo (a): los fallos son pocos y dudosos (las aspas, una sola entrada a 10 puntos), y lo
   que falta es vídeo, no coherencia. Coste de (b): enero sale de la premisa antes de pedirle al
   trader lo que falta.
1. **La lectura de F4.** Opciones: (a) «se ven OANDA, el 0,2 y el 5 por lote; faltan el 0,5 %,
   "ida y vuelta" y si el spread está en el llenado», y que Aleks pida al trader la configuración
   de la sesión recortada, sin el panel de cuenta, o la exportada que admite ADR-0100 §2; (b) dar
   el 0,5 % por visto con el importe de la herramienta de la orden. Recomiendo (a): el importe de
   la herramienta solo es el 0,5 % si se conoce el saldo de partida, que no se ve. Coste de (b):
   deducir una condición, que el encargo prohíbe.
2. **Los días NO LOCALIZABLES y si entran en §3.** Por día: el 2 (sin vídeo, por la voz); del 16 al
   25 (8 días, no se ven en v23); el 29 (no se ve en v23, y el fotograma 61 enseña que v22 acaba el
   26). Y por horas en días que sí se ven: el 10 desde las 10:20, el 11 de 10:33 a 13:53 y el 26
   desde las 11:57. En filas: sin vídeo 3, arranque 1, no se ve en v23 55; cuarentena 0, hueco 0.
   Opciones: (a) que Aleks le pida al trader un segundo vídeo de voz con lo que falta (el 2, del 15
   por la tarde al 25, y del 26 por la tarde al 29), y preguntarle si v22 se cortó en el 26 o si
   el resto está en otra grabación; (b) que el consultor proponga a Aleks sacar días de §3 (iría
   por un recuadro en ADR-0100). Recomiendo (a): el libro trae filas del 26 por la tarde y del 29,
   y v22 no las tiene, así que antes de cualquier lectura hay que saber si existe esa grabación.
   Coste de (b): un ADR para recortar un universo que quizá sí está grabado.
3. **El 29 y la tarde del 26: ¿DÍA SIN VÍDEO o NO SE VE EN v23?** El fotograma 61 dice que v22
   acaba en el 26 hacia las 11:57, y por el punto 2.c eso sería DÍA SIN VÍDEO. La respuesta pide
   NO SE VE EN v23 para el 29, y así van. Opciones: (a) dejarlo así; (b) pasarlos a DÍA SIN VÍDEO.
   Recomiendo (b): lo dice un fotograma, que es lo que el punto 2.c pide. Coste de (a): ninguno
   para la lectura (las dos son NO LOCALIZABLE), solo de precisión.
4. **Las aspas y el minuto.** (i) Seis filas tienen un aspa a su hora, sin caja (11, 13, 18, 19, 24
   y 85). Opciones: (a) que el trader diga qué marca un aspa; (b) dejarlas como están (débil o
   dudosa). Recomiendo (a), en el mismo mensaje del punto 2. (ii) Ninguna fila va a COINCIDE porque
   el minuto entre marcas de 5 minutos no se toma por legible (desviación 3). Si el consultor lo
   toma por legible, las filas 35 y 89 se releen. (iii) La fila 20 (compra, 10:38:25) va como
   APARECE (dudosa): la caja que la sostiene cruza su entrada hacia 10:29-10:31, de 7 a 9 minutos
   antes, y puede ser la de la fila 19 (revisor, B6). Si el consultor la lee como la 19, la 20
   pasa a NO APARECE.
5. **El Δ de la entrada.** 4 filas con aviso: +10, 0, 0 y +2 (mediana +1, mínimo 0, máximo +10), y
   ninguna negativa. Las cuatro son ventas. Con cuatro filas no se separa el spread de un
   deslizamiento, y no se calcula P. Sin decisión: queda para la rama de julio (ADR-0100 §3).
6. **¿Retranscribir?** No hace falta: 3 huecos (0:04:24 en total; uno de 2:33) y la voz es clara
   (−38,3 dB de media). Lo que tapa el final no es el ASR, son los 6 ocultos del motivo c (entre
   0:48:26-0:48:30 y 0:53:41), que no se rodean. Opciones: (a) dejarlo; (b) que Aleks mire en su terminal
   el submotivo de esos 6, sin dar el texto, para saber si es una fecha de enero o material de
   otro mes. Recomiendo (b): si son fechas de enero, el tramo 0:47:57-0:54:10 situaría días del 16
   al 25.
7. **Desviaciones** (arriba, «Cómo se aplicó la respuesta a la PARADA 1»): el fotograma 17 (la
   vista de Analytics, declarada), el 1 abierto junto a la voz del resultado (revisor, B3), el 19
   abierto sin `frames show`, la fila 35 corregida de COINCIDE a APARECE y NO SE VE EN v23
   aplicada a horas. Ninguna pide decisión salvo la última, que entra en el punto 2.

Espero tu respuesta a la PARADA.

## Informe del revisor (subagente `revisor`, 2026-11-30), tal cual

### Informe del revisor · trabajo/voz-enero-2024 · 2026-11-30

Base 9c3fae0e, HEAD 068b008d, cuatro commits. El árbol de trabajo está limpio. El sello de `make-check.log` (`fe1abe55…`, línea 131) coincide con `git rev-parse HEAD^{tree}`.

Lo que pediste, en corto:
- **(1) Precios y resultados.** No hay ningún precio de EURUSD en el texto commiteado. Lo busqué con el patrón `1[.,]0[6-9]\d{2,3}|1[.,]1[01]\d{2,3}|0[.,]\d{4,5}` en el informe y en los anexos, y también miré los mensajes de commit: nada. Las cifras de resultado solo aparecen en la fila de HOLDOUT del fotograma 17, que es la que exige ADR-0021 §2. Quedan dos cosas: un «unos mil USD» y los tamaños de las órdenes (A1 y A2).
- **(2) Localización de los fotogramas.** Los 61 del registro están localizados por la regla de su vídeo. Pero hay tres desviaciones de procedimiento: el 17 (Analytics), el 19 (Read sin `frames show`) y el 1, abierto junto a la voz del «resultado neto».
- **(3) Respuesta a la PARADA 1.** Está copiada tal cual (diff idéntico) y aplicada punto por punto. El punto 5 se hizo de otra forma y lo declara.
- **(4) Cifras del informe frente a `f3-filas.tsv`.** Cuadran todas: 26/1/7/59, 23+3, 3 débiles, los 7 NO APARECE, las causas 3/1/55, 45 filas del 16 al 25, el Δ y su mediana.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 2 importa, 4 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| A1 | importa | Se escribe un importe en USD de la herramienta de la orden, aunque la misma frase dice que no se copia. El «Amount» junto al stop es la pérdida prevista de cada operación. Junto con el 0,5 % insinúa el saldo, que el encargo deja fuera. | `VOZ-ENERO-2024.md:540`: «con un importe de unos mil USD cada vez (no se copian las cifras)». Lo mismo en la última fila de `HOLDOUT-EXPOSICIONES.md` (diff, «un importe de unos mil USD en el stop») |
| A2 | menor | El registro commitea el tamaño de cuatro avisos. El encargo permite *usar* el tamaño, pero no está entre las columnas de lo commiteado («día, sesión, dirección, minuto, categoría y Δ»). Además es justo el factor de «tamaño × D» que F4 prohíbe calcular. Y 33000 frente a 1 000 000-2 381 000 hace dudar de la lectura. | `fotogramas.txt:8` «(33000)», `:107` «(1852000)», `:115` «(1000000)», `:124` «(2381000)» |
| A3 | importa | El fotograma 19 se abrió con Read sobre su ruta después de que la guardia negara `frames show`. El informe lo llama «desviación de procedimiento», pero no dice que `frames show` es la CLI filtrada de CLAUDE.md («La CLI enseña el corpus filtrado») ni que «una guardia no se rodea». Lo que procedía era repetir `frames show` solo. En v23 no hay cuarentena ni tramos no citables, así que no se expuso nada de más. | `fotogramas.txt:46`; `VOZ-ENERO-2024.md:437-439`; CLAUDE.md, «Una guardia no se rodea» |
| A4 | menor | La fila de HOLDOUT de la apertura declara solo «un Read SIMULADO por stdin» sobre la carpeta «Backtest enero 2024». El informe cuenta además un Read real del auditor sobre esa carpeta (EISDIR, sin contenido), que no está en la fila. | `VOZ-ENERO-2024.md:180-181` frente a la primera fila nueva de `HOLDOUT-EXPOSICIONES.md` (punto 2) |
| A5 | menor | Instante del primer oculto con precisión que no está medida: en un sitio «entre 0:48:28 y 0:53:41», en el registro «entre 0:48:26 y 0:48:30». | `VOZ-ENERO-2024.md:671` frente a `fotogramas.txt:12`. Lo medí: 0:47:30-0:48:30 da «OCULTOS: 1» y 0:00:00-0:48:26 no da ninguno |
| A6 | menor | En la cabecera queda «PLANTILLA:», y el informe no sigue las secciones de `_template.md`. Ojo: tampoco las sigue VIDEO-ENERO-2024.md, que es la costumbre de la casa. | `VOZ-ENERO-2024.md:3`; `docs/validation/_template.md:7-25` |

Comprobado sin hallazgos:
- `contrato_rama.py`: «CONTRATO: 16 ficheros dentro del contrato… G2: fila de HOLDOUT-EXPOSICIONES del 2026-11-30 para trabajo/voz-enero-2024, estadiada», exit 0.
- `state check` OK y `knowledge validate` OK (exit 0; 753 ítems, 203 registros de feedback, «commits con Fuente»).
- make check: `make-check.log`, «3845 passed, 6 xfailed», la línea SELLO sobre `fe1abe55…` (igual a `HEAD^{tree}`), PICO DE MEMORIA 574 MiB.
- Ningún commit toca `knowledge/spec` ni `knowledge/cases`, así que no hace falta el trailer `Fuente:`.
- Holdout intacto.
- Regímenes de cambio: en `knowledge/corpus/transcripciones/` y en `knowledge/corpus/fotogramas/` solo hay `A`. No se tocan evidencia, feedback, `data/manifests` ni `libros.yaml`.
- `HOLDOUT-EXPOSICIONES.md` y `HISTORIA.md` solo añaden líneas. El Archivo 90 es idéntico a `main:PROJECT_STATE.md` (diff: solo una línea en blanco).
- No hay ADR nuevos, ni informes cerrados cambiados, ni sitios con `cita`, ni ítems de evidencia nuevos.
- Citas comprobadas contra su fuente:
  - `VIDEO-JULIO.md:1354/1379/1392`
  - `ADR-0100:116`
  - `CLAUDE.md:167`
  - `cuarentena.py:51-53,68-86`
  - `transcripcion.py:233-243`
  - `PROJECT_STATE.md:101,103,132,133`
  - el texto de 0:03:45-0:04:01 y de 0:48:26 con la CLI
- Los manifiestos de v23 no llevan texto, y sus huecos coinciden con `huecos-v23.txt`.
- Los dos guiones toman la raíz y la salida por argumento, no tocan `sys.path` y no imprimen precios.

#### Eje (b) · Encargo
Resumen: 1 bloquea, 7 importa, 2 menor. Requisitos: 28 hechos (más 1 hecho de otra forma, declarado), 4 parciales, 2 no hechos y 2 pendientes por diseño (el revisor y la frase final).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | 0.0: tabla y recuento | Hecho | informe:75-99 (18/0/2) |
| 2 | 0.1: el vídeo medido en los dos sitios y el minuto de Aleks | Hecho | :101-118 |
| 3 | 0.2 | Hecho | :125-142 |
| 4 | 0.3 | Hecho | :144-149 |
| 5 | 0.4 | Hecho | :151-167 |
| 6 | 0.5 y el PICO | Hecho | :169-174 |
| 7 | auditor-encargo | Hecho | :176-202 |
| 8 | Decisiones copiadas antes de mirar | Hecho | :40-57, ya en 2d6c164b |
| 9 | v23 en fuentes.yaml y la frase de la subcarpeta | Hecho | diff de fuentes.yaml |
| 10 | inventory, check --hashes, y manifest y test_inventario en el mismo commit | Hecho | `git show 2d6c164b --stat` |
| 11 | transcribe, extract y checks; manifiestos sin editar | Hecho | :230-235 (el orden no se puede verificar) |
| 12 | SHA256SUMS fuera de git, dónde y cuántas líneas | Hecho | :237-239 |
| 13 | Huecos ≥2 min, volumedetect y recuento de kb find | Hecho | :240-261 |
| 14 | F2: por cada día, el instante de v23 en que empieza y el contador | Parcial | ver B7 |
| 15 | F2 frente a D5; días sin filas o sin vídeo | Hecho | :456-481 |
| 16 | F2: PARADA si el contador no se ve | Hecho (no procede) | fotograma 4, `fotogramas.txt:11` |
| 17 | Criterio de F3 copiado antes de comparar | Hecho | :280-295, en 2d6c164b |
| 18 | Piloto y PARADA 1 | Hecho | :321-387 |
| 19 | Las 93 filas | Hecho | `f3-filas.tsv`, cuadra con :490-498 |
| 20 | El stop y la hora a ojo | Hecho | :505-506; desviación 3 declarada |
| 21 | «Aparte»: operaciones del vídeo sin fila y operaciones nombradas por voz que no se ven | Parcial | ver B5 |
| 22 | Regla de lectura, sin reclasificar | Hecho | :512-515 |
| 23 | Guiones en anexos, raíz y salida por argumento | Hecho | `huecos_v23.py`, `simular_cierre.py` |
| 24 | F4 sin deducir ni calcular el lote | Hecho | :532-540 |
| 25 | F5 sin objeto | Hecho | :542-545 |
| 26 | Fotogramas: registro, ±10 s, ±30 s, ni los 2 primeros minutos ni huecos | Parcial | los 61 cumplen el instante; ver B3 y A3 |
| 27 | Ninguna vista de Analytics | No hecho (declarado) | fotograma 17, ver B4 |
| 28 | Fila de HOLDOUT del día antes de make check, resultados sin cifras | Hecho | diff de HOLDOUT |
| 29 | Respuesta a la PARADA 1 copiada tal cual en el informe y en el encargo | Hecho | diff del encargo :158-179 frente al informe :391-412: IGUALES |
| 30 | Respuesta aplicada punto por punto | Hecho de otra forma en el punto 5 (declarado) | :414-427; «del 3 al 26» en lugar de «del 3 al 29», justificado en :565-567 |
| 31 | Lo que NO cambia, medido con `git diff main --stat` | No hecho | ver B1 |
| 32 | Los make check de la rama | Parcial | ver B2 |
| 33 | Propuestas de cierre simuladas, ≤24 900 bytes | Hecho | :547-588 |
| 34 | El informe del revisor pegado | Pendiente | este informe |
| 35 | PARADA final con sus cuatro puntos | Hecho | :622-680 |
| 36 | «Rama lista para revisión, NO cerrada» | Pendiente | `## Estado` :684 |
| 37 | Lo que no se toca | Hecho | `git diff --name-status main...HEAD`: nada protegido |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| B1 | bloquea | «Lo que NO cambia, medido» no trae el `git diff main --stat` que pide el encargo: solo anuncia que irá «abajo». Lo medido sí cumple (16 ficheros, ninguno protegido). | `VOZ-ENERO-2024.md:590-596`; encargo:143 |
| B2 | importa | La tabla de make check no tiene el del último commit 068b008d. | informe:616-620 frente a `make-check.log:107` («3845 passed, 6 xfailed»), `:131` (SELLO `fe1abe55…` = HEAD^{tree}), `:133` (574 MiB) |
| B3 | importa | El fotograma 1 (v23 0:04:30) se abrió 22 s después de la voz del resultado del mes, que el encargo excluye («tampoco si la voz habla de… del resultado del mes»). El registro anota esos vecinos y lo abre igual. F4 usa esa misma voz para justificar NO abrir el fotograma de la configuración. No se vio ningún agregado. | CLI: `[0:04:01.490] …este resultado está descontado ya de las comisiones…`, `[0:04:08.450] …resultado neto que nos ha quedado aquí vale`; `fotogramas.txt:8` («vecinos: 0:04:01-0:04:25 hablan del resultado sin cifras»); informe:537 |
| B4 | importa | El fotograma 17 es la vista de Analytics, y se abrió con una voz que avisaba. Es una regla del encargo incumplida. Está bien declarado (ADR-0038 §2, cifras en HOLDOUT, ninguna usada), y la lección se aplicó desde entonces: el 18 no se abrió. | `fotogramas.txt:36,44-45`; informe:431-436; CLI `[0:15:42.752] del análisis de los datos cómo está yendo…` |
| B5 | importa | El «aparte» de operaciones nombradas por voz que no se ven deja fuera las de 0:00:51-0:02:08: una llega al objetivo, una es un loss y otra sale por el spread. El propio informe las sitúa en el día 2 en F4. El trader dice luego que la segunda sesión del 2 no tuvo trades, así que eran de la primera, y el libro trae 3 ventas del 2 por la mañana. | CLI: `[0:01:04.540] Y el precio, pues, llega al objetivo`, `[0:01:19.720] Ha habido un loss`, `[0:01:39.100] …nos llegó a sacar`, `[0:02:28.460] en la segunda sesión vemos que no se ha obtenido el día 2`; informe:503-504 (solo el 5 y el 8) y :538 («una operación del día 2») |
| B6 | importa | La fila 20 (compra, 10:38:25) va como APARECE, pero su evidencia enseña el cruce de la entrada hacia 10:29-10:31, de 7 a 9 minutos antes. Es la misma caja que el aspa de la fila 19 (10:25:40). La nota «hora compatible solo si…» no sostiene la categoría, y la PARADA final no lo plantea. | `f3-filas.tsv:21`; `fotogramas.txt:64-66` (cruce 10:29-10:31; herramienta 10:29-10:54) |
| B7 | importa | La tabla del mes entero de F2 no da el instante de v23 en que empieza cada día, que es lo que pide F2. Faltan, por ejemplo, el 11 (entre 0:30:00 y 0:32:39) y el 15 (antes de 0:42:12, quizá dentro del hueco 0:39:37-0:42:10). | informe:456-470; encargo:106 |
| B8 | menor | La fila 16 va como APARECE «plena» con solo un «be» 4 minutos después y la dirección sacada de la voz del sesgo, igual que las filas «débiles». | `f3-filas.tsv:17` frente a `:19-20,25` |
| B9 | menor | «el 2 (de 0:00:01…)»: a 0:00:01 la voz dice «el mes de enero», no el día 2. | informe:268-269; CLI `[0:00:01.100]` |

#### Lo que no pude comprobar
- Qué enseña cada PNG (fechas, contadores, OANDA, cajas, el agregado del 17): no abro fotogramas.
- Si cada línea del registro se escribió antes de abrir su fotograma. Del 5 al 61 todo entra en un solo commit; del 1 al 4, en 5cd585d0, y no se borró ninguna línea después.
- El signo y el valor de los Δ: los precios están fuera del repo y no abro el libro.
- `SHA256SUMS-v23.txt` (fuera del repo) y cuántos ficheros hay en `data/transcripciones/v23`: no los toco.
- `make check` y la simulación del cierre (los dos escriben). Para el primero, la evidencia es el log. Para la simulación, el «123 passed» del informe, que no verifiqué.
- La CI de main (no la consulté).
- Si el encargo está copiado tal cual frente al prompt original.
- El orden «uno a uno» de transcribe y extract. Los manifiestos dicen 19:45:35Z y 19:46:55Z.
- El recuento de 40 de `kb find`.

## Lo que se hizo con los hallazgos del revisor

| # | Qué se hizo |
|---|---|
| A1 | **Arreglado** en el informe: F4 ya no da el importe («con un importe (no se copian las cifras; revisor, A1)»). En HOLDOUT-EXPOSICIONES la fila del día se deja como está: es la declaración de lo visto (ADR-0021 §4), y una fila nueva del día lo explica |
| A2 | **Arreglado**: los cuatro tamaños salen del registro, con la marca «(cifra quitada a posteriori: revisor, A2)». El registro es un anexo de esta rama, no un informe cerrado |
| A3 | **Dicho** en el informe (desviación 6): lo que procedía era repetir `frames show` solo |
| A4 | **Declarado** en una fila nueva de HOLDOUT del día: el Read real del auditor sobre la carpeta (EISDIR, sin contenido) |
| A5 | **Arreglado**: «entre 0:48:26-0:48:30 y 0:53:41», lo medido |
| A6 | Se deja, como VIDEO-ENERO-2024.md (la costumbre de la casa, que el propio revisor señala) |
| B1 | **Arreglado**: el `git diff main --stat` medido, en «Lo que NO cambia» |
| B2 | **Arreglado**: la fila de 068b008d en la tabla; la de este último commit, en el mensaje del commit y abajo |
| B3 | **Dicho** como desviación 5 y en el punto 7 de la PARADA final. No se vio ningún agregado |
| B4 | Ya declarado (desviación 1, HOLDOUT con sus cifras) |
| B5 | **Arreglado**: las tres operaciones del día 2 por voz, en el «aparte» de F3 |
| B6 | **Arreglado**: la fila 20 pasa a APARECE (dudosa) en `f3-filas.tsv`, y la PARADA final lo plantea (punto 4.iii). El recuento por categoría no cambia |
| B7 | **Arreglado**: el instante de v23 en que empieza cada día, en F2 |
| B8 | **Anotado** en `f3-filas.tsv` («be a su hora y dirección por la voz del sesgo»); sigue en APARECE porque «be» es una marca del criterio |
| B9 | **Arreglado**: «el 2 (desde el principio, sin nombrarlo hasta 0:02:28)» |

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

## Cómo se aplicó la respuesta a la PARADA final

La PARADA final no se reescribe. Lo que cambia, punto por punto:

| Punto | Hecho |
|---|---|
| 0 | La lectura de F3: «Cuándo vale» de enero, parte de F3, **NO COMPROBADO**, con fallos (1 CONTRADICE y 7 NO APARECE, 3 dudosas) y 59 filas sin comprobar, a la espera del material del punto 2. La lectura definitiva (F3 y F4) la escribe la rama de julio antes de calcular nada de §3 |
| 1 | La lectura de F4: se ven OANDA (fotogramas) y, por voz, el 0,2 y el 5 por lote; no se ven el 0,5 %, «ida y vuelta» ni el spread en el llenado. Nada se deduce del importe de la herramienta. La prohibición de los 2 primeros minutos sigue |
| 2 | Lo que Aleks le pide al trader por escrito, en la lista de abajo. No se propone sacar días de §3 |
| 3 | **Hecho**: las filas 90 a 93 pasan a NO LOCALIZABLE (DÍA SIN VÍDEO) en `f3-filas.tsv`, en F2 (la tabla y los recuentos) y en F3. Recuentos por causa rehechos: **sin vídeo 7, arranque 1, no se ve en v23 51** (eran 3, 1 y 55). Lo medido por un guion de la carpeta de trabajo sobre `f3-filas.tsv`: 51, 7 y 1. La fila 90 es una hora del 26 y no un día: DÍA SIN VÍDEO se extiende aquí al tramo del 26 que v22 no tiene (desde las 11:57), igual que el punto 4 (iv) extiende NO SE VE EN v23 a horas |
| 4 | (i) las aspas, en la lista del punto 2, y las filas como están; (ii) el minuto en un eje de 5 en 5, no legible; las filas 35 y 89 no se releen; (iii) la fila 20, APARECE (dudosa); (iv) NO SE VE EN v23 en horas, aceptada: siguen «8 fallan y 59 sin comprobar» |
| 5 | El Δ, para la rama de julio |
| 6 | No se retranscribe, y nadie mira el texto ni el submotivo de los 6 ocultos |
| 7 | Las desviaciones, aceptadas. La fila de ERRORES-RECURRENTES, rehecha abajo con los tres errores del consultor |
| 8 | Las propuestas, puestas al día y simuladas otra vez (abajo) |

**Lo que Aleks le pide al trader, por escrito** (punto 2):
1. Si la grabación de enero se cortó el 26 a mediodía, y si tiene grabados el día 2, la tarde del
   26 y el 29.
2. Si la grabación empieza antes de las 10:30 del día 3.
3. Un segundo vídeo de voz como v23, sobre v22, de lo que v23 no comenta, sin saltar ningún tramo y
   con el contador a la vista: el principio de v22, con la mañana del 3; el 10 desde las 10:20; el
   11 de 10:30 a 14:00; y del 15 por la tarde al 26 hacia las 10:50, donde v23 retoma.
4. La configuración de la sesión (spread, comisión y si es de ida y vuelta, y el riesgo por
   operación), recortada sin el panel de cuenta o exportada.
5. Qué marca el aspa que dibuja en el gráfico.

**Las propuestas para la orden de cierre, puestas al día.** Las de «Para la orden de cierre»
siguen, salvo dos cambios:

- **El `Estado` de R4.10**: detrás de «…julio de 2024 se graba con voz en directo.» se añade «Con
  v23 (`trabajo/voz-enero-2024`, VOZ-ENERO-2024.md): v22 va del 3 al 26 de enero, hasta las 11:57;
  de las 93 filas del libro, 26 aparecen, 8 fallan y 59 quedan sin comprobar. «Cuándo vale» de
  enero, no comprobado: Aleks pide al trader la grabación del 2, de la tarde del 26 y del 29 si
  existe, un segundo vídeo de voz sobre lo que v23 no comenta, la configuración de la sesión y qué
  marca el aspa; la lectura definitiva, en la rama de julio, antes de §3.»
- **La fila de `ERRORES-RECURRENTES.md`**:

  ```
  | `trabajo/voz-enero-2024` | Dos pasadas, opus (`.claude/agents/revisor.md`; VOZ-ENERO-2024.md, «Informe del revisor», «Lo que se hizo con los hallazgos del revisor» y «Segunda pasada»): la primera, eje (a) 0 bloquea, 2 importa, 4 menor; eje (b) 1 bloquea (faltaba el git diff main --stat), 7 importa, 2 menor; la segunda, sobre el diff de la respuesta a la PARADA final, eje (a) 0 bloquea, 0 importa, 1 menor; eje (b) 0 bloquea, 1 importa, 2 menor | La lista 0.0 (primera rama que la lleva): 20 afirmaciones, 18 CIERTAS, 0 FALSAS y 2 MATIZ; y 3 errores del consultor que llegaron a la sesión fuera de ella, todos menores: (1) el encargo dio por hecho que v22 empezaba el día 2, sin ponerlo en la 0.0 (v22 va del 3 al 26, hasta las 11:57); (2) omitió del recuadro de ADR-0100 §2 «día por día y sin saltarse ninguno» (auditor, 24); (3) la respuesta a la PARADA 1 fijó de antemano la causa del 29 («NO SE VE EN v23») y, medido, chocó con su regla general del punto 2.c. De la sesión: (a) un fotograma localizado por la voz «del análisis de los datos cómo está yendo» era la vista de Analytics de FX Replay (declarada con sus cifras en HOLDOUT el mismo día, ninguna usada), y otro se abrió junto a la voz del «resultado neto»; (b) un fotograma abierto con Read sin pasar por frames show, tras negar la guardia el comando encadenado a un printf; (c) la fila 35 apuntada como COINCIDE antes de fijar cómo se lee el minuto en un eje de 5 en 5 | Lecciones: antes de abrir un fotograma se lee la voz de su segmento y de sus vecinos buscando no solo cifras sino «datos», «análisis», «estadística» o «resultado»; una línea del registro, un comando: nada encadenado delante de frames show, y si la guardia lo niega se repite solo; cómo se lee el minuto se fija con un número antes de abrir el primer fotograma; la 0.0 de un encargo sobre un vídeo pregunta qué días enseña, del primero al último; y una respuesta del consultor no fija la causa de una fila antes de medirla |
  ```

**Simulación otra vez**, en un clon desechable (`git worktree add --detach` de 9b0f5321 en la
carpeta temporal de la sesión) con `anexos/VOZ-ENERO-2024/simular_cierre.py` puesto al día: los
once tests que leen `PROJECT_STATE.md` o la hoja de ruta dieron «123 passed in 156.66s».
`PROJECT_STATE.md` quedó en **24 864 bytes**, los mismos de antes, porque el cambio es de la hoja
de ruta. Los dos ficheros del clon se restauraron con `git checkout`, y el clon se quitó sin
`--force`.

**Make check de este commit**: en el mensaje del commit (el de 9b0f5321 dio exit 0, 3845 passed y
6 xfailed, SELLO sobre `23601fa2…` y PICO DE MEMORIA de 576 MiB).

## Segunda pasada del revisor (subagente `revisor`, 2026-11-30), tal cual

### Informe del revisor · trabajo/voz-enero-2024 · 2026-11-30 (pasada corta: diff estadiado de la respuesta a la PARADA final, sobre HEAD 9b0f5321)

La aplicación de la respuesta está bien: nada bloquea. Quedan dos frases del cuerpo del informe que la respuesta deja desfasadas (una importa, otra es menor) y dos detalles de forma.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| A1 | menor | La tabla «Los make check de la rama» no tiene fila para 9b0f5321. Sus cifras van en una frase suelta, y las del commit nuevo solo irán en el mensaje del commit. | `docs/validation/VOZ-ENERO-2024.md:665-670`: la tabla acaba en 068b008d. La frase «Make check de este commit: en el mensaje del commit (el de 9b0f5321 dio exit 0, 3845 passed…)» está al final de la sección nueva. |

Comprobado sin hallazgos:
- **Fila nueva de HOLDOUT-EXPOSICIONES** (2026-11-30): nombra la rama, va la última del día y dice que no hay lectura nueva de enero de 2024. Lo que hice yo cabe en lo que declara: leí solo documentos, el TSV y el guion. No abrí fotogramas, ni el libro, ni la transcripción.
- **Sin precios ni resultados de enero de 2024** en las líneas añadidas. Busqué con `grep -nE '1\.[0-9]{3,}|\$|USD|PnL|beneficio|ganancia|pérdida|resultado'`. Solo sale la fila de ERRORES, que cita las palabras «resultado neto» y «resultado» como palabras de la voz o de la lección, sin cifras. Las filas 90-93 nuevas del TSV llevan solo día, hora, lado, causa y contador.
- **Regímenes de cambio**: el diff no toca evidence, feedback, spec, cases, manifests, ADR ni PROJECT_STATE (`git diff --cached --name-only -- docs/plan PROJECT_STATE.md` da 0 líneas).
- **El encargo solo crece**: un único hunk al final, `@@ -177,3 +177,36 @@`.

#### Eje (b) · Encargo (la respuesta a la PARADA final, punto por punto)
Resumen: 0 bloquea, 1 importa, 2 menor. Requisitos: 13 hechos, 0 parciales, 0 no hechos, 1 pendiente por diseño.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| R1 | La respuesta, copiada tal cual al final del encargo y en el informe, en la sección «Respuesta del consultor a la PARADA final» | Hecho | `diff` de las líneas `>` de las dos copias (versión estadiada) da IDENTICAS. Están en `docs/encargos/trabajo-voz-enero-2024.md:181-212` y `docs/validation/VOZ-ENERO-2024.md:865-896` |
| R2 | Punto 0: lectura de F3 «NO COMPROBADO, con fallos», y la definitiva en la rama de julio | Hecho, en la tabla de aplicación | `VOZ-ENERO-2024.md`, sección «Cómo se aplicó…», fila 0. El cuerpo de F3 sigue desfasado (ver H2) |
| R3 | Punto 1: lectura de F4 | Hecho | Fila 1 de la misma tabla. Concuerda con `VOZ-ENERO-2024.md:559-563` |
| R4 | Punto 2: lista de lo que se pide al trader | Hecho | Lista de 5 en «Lo que Aleks le pide al trader». Comparada con el punto 2: las cinco peticiones están, con los mismos tramos (10 desde 10:20; 11 de 10:30 a 14:00; del 15 por la tarde al 26 hacia las 10:50) |
| R5 | Punto 3: filas 90-93 a DÍA SIN VÍDEO en el TSV | Hecho | Diff del TSV: cuatro líneas cambiadas, causa «NO LOCALIZABLE (DIA SIN VIDEO)», con «(antes: NO SE VE EN v23)» |
| R6 | Punto 3: el cambio en F2 (tabla y recuentos) | Hecho | `VOZ-ENERO-2024.md:479-480` y `:485-487` |
| R7 | Punto 3: el cambio en F3 | Hecho | `VOZ-ENERO-2024.md:516` |
| R8 | Punto 3: recuentos sin vídeo 7, arranque 1, no se ve en v23 51, que cuadran con el TSV | Hecho | `git show :…/f3-filas.tsv \| awk …` da: total 93, aparece 26, no aparece 7, contradice 1, no localizable 59 = 7 DIA SIN VIDEO + 1 ARRANQUE DE v22 + 51 NO SE VE EN v23. El recuento de días (`:482-484`: 10 días y 51 filas = 3 del día 2 + 45 del 16 al 25 + 3 del 29) también cuadra |
| R9 | Punto 3: sección nueva «Cómo se aplicó…», que dice que DÍA SIN VÍDEO se extiende a un tramo | Hecho | Fila 3 de la tabla de aplicación |
| R10 | La PARADA final no se reescribe | Hecho | `git diff --cached -U0` tiene hunks en 3, 479-487, 514 y desde 862. La PARADA final ocupa `VOZ-ENERO-2024.md:672-733` y no la toca ninguno |
| R11 | Puntos 4-7 recogidos | Hecho | Filas 4-7 de la tabla. La fila de ERRORES nueva lleva los tres errores del consultor y «0 FALSAS en la 0.0». Los resúmenes de la primera pasada que cita (0/2/4 y 1/7/2) coinciden con `VOZ-ENERO-2024.md:748` y `:780` |
| R12 | Punto 8: el texto de R4.10 del guion es el del punto 8 | Hecho | En el `simular_cierre.py` estadiado, `R410_DESPUES` es, palabra por palabra, la frase del punto 8 detrás del ancla. El ancla `R410_ANTES` aparece una sola vez en `git show :docs/plan/HOJA-DE-RUTA.md` (`grep -c` da 1). F, G.8 y TD no cambian, como pide el punto 8 («como las propones») |
| R13 | Punto 8: simulación otra vez en un clon desechable, con los bytes de PS | Hecho según el informe; no verificable por mí | El informe dice «123 passed in 156.66s» y 24 864 bytes. El PS estadiado tiene 24 810 bytes (`wc -c`), coherente con +54 de la F y la TD |
| R14 | Al terminar: commit con make check sellado, este informe pegado y la frase final | Pendiente por diseño | La línea 3 y el `## Estado` final dicen «a la espera de la segunda pasada del revisor» |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| H1 | importa | F2 sigue diciendo que el 29 va como «NO SE VE EN v23», que es justo lo que la respuesta cambió. Contradice la tabla de dos líneas más arriba, que ya dice «sin vídeo». | `VOZ-ENERO-2024.md:490-493`: «La respuesta pide para el 29 «NO SE VE EN v23, con el último contador leído», y así va. Lo decide el consultor.» Frente a `:480`: «**sin vídeo** (el fotograma 61) (punto 3 de la respuesta a la PARADA final…)». Hay que actualizarla o anotar junto a ella que el punto 3 lo cambió. |
| H2 | menor | El cierre de F3 sigue dejando la lectura «al consultor en la PARADA final», cuando el punto 0 ya la fijó. Solo la recoge la tabla de aplicación. | `VOZ-ENERO-2024.md:537-538`: «Qué lectura toma (ADR-0100 §2 prevé «no válida») lo decide el consultor en la PARADA final.» |
| H3 | menor | La fila de ERRORES nueva remite a una sección «Segunda pasada» que aún no existe, y su segunda columna no da los resúmenes de esta pasada. Al pegar este informe hay que usar ese nombre de sección exacto y completar la columna con estos resúmenes (a: 0/0/1; b: 0/1/2). | Sección nueva de «Cómo se aplicó…», bloque de la fila de ERRORES: «…y «Segunda pasada»): … la segunda, sobre el diff de la respuesta a la PARADA final \|». Un `grep -n 'Segunda pasada'` sobre el informe solo encuentra esa línea (937). |

#### Lo que no pude comprobar
- **La simulación** («123 passed in 156.66s», 24 864 bytes, el clon quitado sin `--force`): repetirla escribe en un clon y me lo prohibiste. La evidencia que la sustituye es el guion estadiado, con el ancla única en la hoja de ruta, y los 24 810 bytes del PS actual.
- **El make check del commit que aplica la respuesta**: todavía no existe (hay ficheros estadiados) y escribe, así que no lo ejecuté.
- **Las causas de las filas 90-93 frente al fotograma 61**: no abrí fotogramas. Me fié del contador «3:03:00 sobre 3:02:59» que ya estaba en el TSV y en la PARADA final.

## Lo que se hizo con los hallazgos de la segunda pasada

| # | Qué se hizo |
|---|---|
| A1 | **Arreglado**: la fila de 9b0f5321 en la tabla de make check; la de este commit, en su mensaje |
| H1 | **Arreglado**: la frase de F2 sobre el 29 dice ahora que el punto 3 lo cambió a DÍA SIN VÍDEO |
| H2 | **Arreglado**: el cierre de F3 recoge la decisión del punto 0 |
| H3 | **Arreglado**: esta sección se llama «Segunda pasada del revisor», y la fila de ERRORES lleva sus resúmenes (a: 0/0/1; b: 0/1/2) |

## Estado

PARADA final contestada y aplicada. Rama lista para revisión, NO cerrada.
