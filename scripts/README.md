# scripts/
Operaciones puntuales sin logica de negocio (llaman al paquete botsito o a git).

- `git-hooks/`: hooks versionados (ADR-0003). `pre-commit` rechaza commits en `main`, ediciones de
  `knowledge/evidence`, `knowledge/feedback`, `data/manifests`, `knowledge/corpus/transcripciones` y
  `knowledge/corpus/fotogramas`,
  `uv.lock` desactualizado y contratos de importacion rotos.
- `instalar_hooks.py`: copia los hooks al directorio de hooks del repositorio (`make hooks`).
  Portable (Python, sin `cp`/`chmod`); aborta si `core.hooksPath` esta configurado fuera del repo.
- `mover_sesion.py`: cambia la fecha de una sesion del kit sin cambiar nada mas (F10, ADR-0011). El
  seed no se teclea: se lee del paquete que ya existe, y si los casos o su reparto salen distintos
  restaura el original. Su uso lo explica `knowledge/cases/kit/README.md` («Si cambia la fecha de
  la sesion»).
- `sello_make_check.py`: el sello de `make check` (rama `trabajo/blindaje`). `borrar` al empezar y
  `sellar` al terminar en verde: escribe el hash del arbol estadiado dentro del directorio de git,
  salvo que haya cambios sin estadiar o ficheros sin seguir. Los hooks `pre-commit` y
  `pre-merge-commit` rechazan un arbol sin ese sello (`scripts/git-hooks/README.md`).
- `pico_memoria.py`: el pico de memoria de `make check` (rama `trabajo/memoria-suite`). Cada paso
  corre dentro de `medir`, que apunta su pico en un acumulador del directorio de git, y `informe`
  escribe una linea `PICO DE MEMORIA` al final del log. Windows: un Job Object, memoria
  comprometida de la suma de procesos; Linux: `ru_maxrss` del mayor hijo. `ejecutar -- <orden>`
  mide una orden suelta.
- `decodificar_png.py`: decodificador de PNG de biblioteca estandar (`zlib` y `struct`), HERRAMIENTA
  DE MEDIDA de fotogramas, fuera del paquete; su test fabrica sus propios PNG con los cinco filtros
  (`tests/unit/test_decodificar_png.py`). Next Action 4, 2026-09-23.
- `v5_criterio.py`: el criterio de lectura de los seis instantes de v5, CONGELADO antes de mirar
  (`docs/validation/V5-INSTANTES-CRITERIO.md`). `--calibrar` lee solo los cuatro fotogramas ya
  abiertos; `--medir` lee los 36 de la ventana fija y no se ejecuta sin luz verde del consultor.
- `a18_buscar.py`: la busqueda de A-18 en las transcripciones vigentes de v1 a v5, CONGELADA antes de ejecutarla
  (`docs/validation/A18-TRANSCRIPCIONES-CRITERIO.md`): 36 terminos, ventana de +-45 s, solo la cruda
  verificada contra su manifiesto. Se ejecuta una sola vez.
- `instante_llenado.py`: si el instante del xlsx es el LLENADO o la COLOCACION de la orden, con
  control a -30 y +30 min (`docs/validation/CRITERIO-FIDELIDAD.md` §1). Solo imprime tasas.
- `huso_por_velas.py`: el huso de un libro del trader MEDIDO POR VELAS, el procedimiento de
  ADR-0039 §5 hecho herramienta (2026-09-24, ADR-0046 §6c). Todas sus cifras y sus husos salen de
  `knowledge/corpus/criterio_huso.yaml`; los dias `dev`, de los repartos commiteados. Con un libro
  ya declarado es CONTROL, y si no coincide sale con codigo 3. Solo imprime recuentos y tasas
  (control de abril: `docs/validation/HUSO-POR-VELAS-CONTROL-ABRIL.txt`).
- `sesgo_h4_diagnostico.py`: DIAGNOSTICO del sesgo H4 sobre abril y agosto (construccion), sin
  umbral y sin tocar mayo (`docs/validation/MOTOR-SESGO-H4.md`). Solo imprime recuentos.
- `buscar_ambiguedades.py`: la busqueda de A-24, A-21, A-26 y A-34 en las transcripciones, CONGELADA
  antes de ejecutarla (`docs/validation/A24-A21-A26-A34-CRITERIO.md`): terminos por ambiguedad,
  ventana de +-45 s y pasajes de como mucho 180 s. Reutiliza `a18_buscar.py`. Con `--conjunto a35`,
  la de A-35 con su propia lista cerrada (`docs/validation/A35-PIVOTE-FORMADO-CRITERIO.md`).
  Con `--conjunto sesion02`, la de los candidatos C-01, C-02, C-04, C-05, C-06 y C-07 de la
  sesion 02 (`docs/validation/SESION-02-BUSQUEDA-CRITERIO.md`).
- `hoja_preguntas.py`: la hoja en Word de una sesion SOLO DE PREGUNTAS, desde
  `knowledge/spec/ambiguedades.yaml`, en el orden que fijo el consultor para la sesion 02
  (`ORDEN_SESION_02`). Escribe `hoja-sesion-02.docx` en la raiz, que no se versiona
  (`docs/runbooks/SESION-DE-PREGUNTAS.md`). Una pregunta ya cerrada hace fallar la hoja.
- `a35_fotogramas.py`: los fotogramas de A-35, CONGELADOS antes de abrir ninguno
  (`docs/validation/A35-FOTOGRAMAS-CRITERIO.md`): lista cerrada por ventana de segmento,
  verificacion contra la extraccion de F05 y pixeles distintos del anterior; no lee el grafico.
- `embudo_77.py`: el embudo de las 77 operaciones de construccion. Corre el motor cableado en
  diagnostico con la orden stop y la lectura de A-21 pedida, y anota para cada operacion del trader
  el PRIMER paso del pipeline en el que el bot deja de acompanarla (`clasificar`, pura). Lee el
  repositorio en `--raiz` y escribe solo en `--salida` (`docs/validation/EMBUDO-77.md`).
- `leer_demo_ftmo.py`: lee los CSV de `tools/mql5/MedirDemoFTMO.mq5` y escribe la tabla de ADR-0057,
  A-27 y las reglas de FTMO con su valor medido por fichero, y el desfase del servidor por fecha
  (A-28). Marca los retcodes inesperados sin ocultarlos. Desde la 1.2, una seccion aparte con las
  respuestas del paso 8 (el margen de una pendiente stop, ADR-0081 §4), solo si hay un fichero 1.2.
  Solo lee (`docs/runbooks/DEMO-FTMO.md`).
- `viabilidad_trader.py`: las 77 operaciones del trader en construccion frente a las reglas de FTMO
  2-Step Swing 100k, simuladas por el broker sobre ticks y con su salida anotada, con la esperanza en R
  y su intervalo por bootstrap. Solo lee; escribe en `--salida` (`docs/validation/VIABILIDAD-TRADER.md`).
  Sus resultados NO se ensenan al trader.
- `viabilidad_comision.py`: la viabilidad del trader con tres comisiones de ida y vuelta (3, 5 y 10 USD) y
  cuatro variantes del stop de A-18, sobre las mismas 77 operaciones de `viabilidad_trader.py` (cuyo
  `cargar` reutiliza). Solo lee; escribe en `--salida` (`docs/validation/VIABILIDAD-COMISION.md`).
  Sus resultados NO se ensenan al trader.
- `caja_77.py`: R1 a R6 de `BLOQUE-DE-LA-CAJA.md` §1.4 (las funciones de `bloque_de_la_caja.py`,
  importadas) frente a la caja del trader reconstruida desde el libro en las 77 operaciones de
  construccion, con el stop leido como el 0,8 y como el 1; el control sobre las cajas leidas en
  pantalla, el veredicto con el umbral pre-registrado y las sensibilidades. Solo lee; escribe en
  `--salida` (`docs/validation/CAJA-77.md`).
- `caja_77_exploratoria.py`: la parte EXPLORATORIA de CAJA-77 (§3), posterior al resultado: «solo el
  0» por direccion, el placebo del 0 con la entrada desplazada y el pivote de R5 frente a la
  referencia del breaker del productor. Importa `caja_77.py` sin tocarlo; solo lee y escribe en
  `--salida`.
- `f35_resultado_r.py`: el resultado por operacion en R del bot (los llenados del JSON de
  `embudo_77.py` en el modo de la vida de la orden stop) frente al trader (las dos series de
  `viabilidad_trader.py`), por mes y en los dias comunes, con las ganadoras y la proporcion de
  compras y ventas. DIAGNOSTICO; solo lee y escribe en `--salida`
  (`docs/validation/F35-ORDEN-STOP-PIVOTE.md` §5).
- `leer_historial_f17.py`: F17, primera parte (ADR-0099 §5; rama `trabajo/f17-historial`): lee
  el historial de ticks que exporta `tools/mql5/ExportarTicksFTMO.mq5`, pasa el reloj del servidor
  a UTC con `broker_offset_base` y `broker_dst`, y dice por mes de construccion si CUBRE con el
  criterio pre-registrado de `docs/plan/F17-HISTORIAL.yaml`; con `--control-dukascopy`, el control
  (d1) sobre los ticks de Dukascopy. Su `validar_manifiesto` comprueba el esquema de
  `data/manifests/f17/` en `tests/unit/test_manifiestos_f17.py` (la CLI no lo llama). Se niega
  a cualquier mes que no sea de construccion; imprime recuentos, sin precios. Runbook:
  `docs/runbooks/F17-HISTORIAL.md`.
- `leer_ordenes_f17.py`: F17, segunda parte (ADR-0099 §5; rama `trabajo/f17-ordenes`): con
  `medida`, lee lo que graba `tools/mql5/MedirOrdenesFTMO.mq5`, busca el tick que dispara cada
  llenado por el lado que ejecuta y da el deslizamiento por clase y estrato con el criterio
  pre-registrado de `docs/plan/F17-ORDENES.yaml`; con `grabador`, el spread de FTMO por hora de la
  ventana de lo que graba `tools/mql5/GrabarTicksFTMO.mq5`. Lee juntas todas las carpetas que se le
  den (los dias y las pruebas). Su `validar_manifiesto` comprueba los esquemas de
  `data/manifests/f17-ordenes/` y `data/manifests/f17-grabador/` en
  `tests/unit/test_manifiestos_f17_ordenes.py` (la CLI no lo llama). Importa `RelojServidor` de
  `leer_historial_f17.py` sin editarlo; imprime puntos y recuentos, sin precios. Runbook:
  `docs/runbooks/F17-ORDENES.md`.
- `leer_rejilla_h4.py`: R6a.8 (ADR-0027 §4 con su recuadro de ADR-0090 §2; rama
  `trabajo/rejilla-h4-servidor`): lee las lineas `vela_h4` de los journals v3 de la demo
  (`mql5/JOURNAL.md`) y dice si sus aperturas casan con la rejilla H4 del repo, con el criterio
  pre-registrado de `docs/plan/REJILLA-H4.yaml`: valida cada fichero con
  `botsito.mql5bridge.journal`, pasa cada apertura a UTC con su `desfase_s`, construye la rejilla
  desde `anclaje_h4` con los limites de `botsito.data.agregacion` y da CASA, NO CASA o
  INSUFICIENTE; el reloj del registro, al lado como dato, con el `RelojServidor` de
  `leer_historial_f17.py`, sin editarlo. `--commit` es el del EA instalado en la demo, de cuyo
  `Generado.mqh` sale el `capa_hash` que cuenta. Ninguna cifra de negocio dentro, ningun precio. En
  su rama solo lo ejercen sus tests (`tests/unit/test_leer_rejilla_h4.py`, con journals
  sinteticos); la lectura de la demo va en su propia rama. Runbook: `docs/runbooks/DEMO-FTMO.md`.
  Desde `trabajo/copia-del-journal`, solo nombres exactos `journal_AAAAMMDD.jsonl`, cada uno una
  vez (de una carpeta, sus `journal_*.jsonl`, sin bajar a sus subcarpetas): un fichero que no
  existe, otro nombre (una copia de Windows, «... (2)» o «... - copia») o el mismo nombre dos veces
  es un error con salida 2, y no se adivina cual es el bueno. Y `--solo-validar`, la pasada previa
  de una copia: del yaml solo lee el simbolo, no carga el registro, no calcula aperturas ni da
  veredicto y no escribe `--salida` (que con ella deja de ser obligatoria); imprime por fichero si
  valida, su enlace, sus lineas por evento y lo que trae cada `arranque`, y acaba en
  `COPIA: VALE` (salida 0), `COPIA: VALE SALVO EL ULTIMO FICHERO` (salida 0: solo el ultimo, con
  su ultima linea cortada) o `COPIA: NO VALE` (salida 1).
- `medir_premisa_costes.py`: R4.10 (ADR-0100 §3 y §4 con ADR-0101; rama
  `trabajo/preparacion-julio-2024`): las dos medidas del backtest del trader con costes (R por
  riesgo y R con lote fijo), cada una con P tal cual y con P menos el spread, su remuestreo por dias
  y su lectura, con el criterio pre-registrado de `docs/plan/MEDIDA-COSTES-2024.yaml`. La raiz, la
  declaracion (un yaml que escribe la rama de entrada antes de leer filas; su forma, en el docstring
  y en `docs/validation/PREPARACION-JULIO-2024.md`) y cada libro llegan por argumento; lee cada libro
  con `corpus.libro.filas_de_los_dias` y su declaracion de `libros.yaml`, pidiendo todos los dias
  naturales del mes, y comprueba el numero de filas. No calcula nada sin declaracion, con un solo
  mes, con julio o un mes de la extension «no válida» o con una fila no operada fuera de enero.
  Imprime por mes solo recuentos y del total lo de `imprime`; nunca un R, un precio ni una fecha por
  operacion. Ninguna cifra dentro. En su rama solo lo ejercen sus tests
  (`tests/unit/test_medir_premisa_costes.py`, con libros y declaraciones sinteticos). No se ha
  ejecutado nunca con un libro real y ya no se va a ejecutar: su rama, la de julio de 2024 en EURUSD,
  no se hace (ADR-0102, punto 3). La premisa se mide en NAS100, con `medir_premisa_nasdaq.py`.
- `medir_premisa_nasdaq.py`: R4.11 (ADR-0102, ADR-0103 y ADR-0105; ramas
  `trabajo/comando-premisa-nasdaq` y `trabajo/enmienda-premisa-nasdaq`): la
  medida del backtest del trader en NAS100 y su lectura, con el criterio pre-registrado de
  `docs/plan/PREMISA-NASDAQ.yaml`. Mide la R de cada operacion con P tal cual y con P menos el spread,
  su esperanza y dos percentiles por dias, la lectura de cada forma y la final con sus rebajas, y
  aparte, sin que cambien la lectura, los limites de cuenta d) y e) con dos riesgos. Tiene dos modos,
  y `--modo` es obligatorio: `freno`, que con los dos primeros meses dice solo «para» o «sigue» y N,
  y `lectura`, una sola vez y con los cuatro meses declarados. La raiz, la declaracion (un yaml que
  escribe la rama de entrada antes de leer filas; su forma, en el docstring) y cada
  `--libro MES=RUTA` llegan por argumento. Sale con
  0 (un resultado), 2 (el primer error) o 3 (no calcula, y dice por que); nunca imprime un R, un
  precio, una fecha ni un resultado por operacion o por dia, ni la esperanza de un mes solo. Lee la
  entrada, el stop inicial y la salida sin el ruido de sus decimales: el multiplo de `unidad_minima`
  mas cercano, si esta a una millonesima de ella o menos (`precio_sin_ruido`, desde
  `trabajo/conectores-y-decimales`); si lo habia, la lectura completa dice en cuantas celdas. Ninguna
  cifra del criterio dentro; y como las reglas del yaml son prosa y estan programadas, lleva su sha256
  (`REGLAS`) y no corre con otro texto: si se enmienda, se relee el guion y se cambia ese sha. El libro
  tiene que ser el que da la plataforma, sin volver a guardarlo en Excel. En su rama solo lo ejercen
  sus tests (`tests/unit/test_medir_premisa_nasdaq.py`), con libros inventados y una segunda
  implementacion que tiene que dar lo mismo (`tests/unit/oraculo_premisa_nasdaq.py`); se ejecuta por
  primera vez en la rama de entrada de NAS100.
- `huso_nas100.py`: el huso de un libro del trader en NAS100, medido por velas (ADR-0104; rama
  `trabajo/huso-libro-nas100`, 2026-12-23). La cuenta es la de `huso_por_velas.py`
  (`src/botsito/corpus/huso.py`), con las cifras de `knowledge/corpus/criterio_huso_nas100.yaml`.
  Usa todos los dias del mes, quita las filas sin llenar y las repetidas, se niega si dentro del mes
  cambia la distancia entre los dos husos y hace un control con las velas de ese mes. Sale con 0 (un
  huso), 3 (NO CONCLUYENTE, o no coincide con el declarado), 1 (no se pudo medir) o 2 (argumentos).
  Solo imprime recuentos y tasas, y no escribe en `libros.yaml`.
- `velas_nas100.py`: las comprobaciones con velas de la entrada de un mes de NAS100 (misma rama).
  `escala` dice la potencia de diez con que se congelan las velas, con el fichero de un dia;
  `dias-sin-velas`, la lista que pide la declaracion de `medir_premisa_nasdaq.py`; y `precios`, las
  reglas de F8 de `docs/plan/PREMISA-NASDAQ-FRASES.md`: si o no y, si es no, que regla falla y en
  cuantas filas. Los dos se prueban solo con libros inventados: el primero del trader lo leen en la
  rama de entrada, con las ordenes de `docs/validation/HUSO-LIBRO-NAS100.md`, §9.
- Futuro: exportacion de FXReplay (F26). La transcripcion de un video es un comando del
  paquete (`botsito corpus transcribe`, F04), no un script.
