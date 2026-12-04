# F17-CORRIDA-HISTORIAL · la primera corrida del historial de F17 en una prueba gratuita de FTMO

> PLANTILLA: informe de la rama `trabajo/f17-corrida-historial`. Estado: EN CURSO (el estado, también
> al final). La base, la fase 0 (0.0) con su evidencia, el auditor, cada fase con lo medido, el uso
> del plan, las desviaciones, «Lo visto», «Para la orden de cierre» y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/f17-corrida-historial`, abierta el 2026-12-03 desde `main` en e18477df (el commit de
estado sobre el merge 58c29738 del tag `stable/F39z-xdist-make-check`). Encargo:
`docs/encargos/trabajo-f17-corrida-historial.md`. Tramo: R4 (R4.7 de `docs/plan/HOJA-DE-RUTA.md`, que
depende de F17, A.5). Riesgo: medio. Tag previsto al cerrar: F40a (no se crea en esta rama).

## La base, comprobada al abrir (2026-12-03)

- `git rev-parse main origin/main` → `e18477dff56cbf6ca92835c9acfa3b225f9bb6ef` dos veces; `git status
  --short` vacío.
- `git rev-parse "stable/F39z-xdist-make-check^{commit}" main^1` → `58c2973834f8…` dos veces; la
  última línea `- Tag: ` de HISTORIA es `stable/F39z-xdist-make-check`, y `git ls-remote --tags
  origin` lo da (objeto tag `ff4c7b0b…`).
- `gh run view 47246608414 --json status,conclusion,headSha,headBranch` → `e18477df…`, `main`,
  `completed`, `success`.
- `git branch --list -a` → solo `main` (y `origin/main`); `git ls-remote --heads origin` → solo
  `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 23774.

## El uso del plan

| Momento | Hora (Lima) | Uso semanal (todos los modelos) | Sesión | Fable | Fuente |
|---|---|---|---|---|---|
| Al abrir | 22:18 del 2026-12-03, antes de pegar el encargo | 64 % | 33 % | 41 % | `/usage`, dicho por Aleks |
| Con la exportación hecha | 09:16 del 2026-12-04 | 71 % | — | — | la decisión adelantada del consultor, punto 5 (no dice sesión ni Fable) |
| Al entregar | — | pendiente de Aleks | — | — | lo apunta él al volver (decisión adelantada, punto 5) |

## 0.0 · Afirmaciones del consultor

Medidas el 2026-12-03 entre las 22:20 y las 22:50, antes de instalar nada. Las de la guardia, sin
ejecutar el comando: el JSON de la llamada, escrito con Write en la carpeta de trabajo de la sesión,
por la entrada estándar de `.claude/hooks/guardia.py` (salida 0 y nada impreso = la deja; salida 2
con su mensaje = la niega).

1. **CIERTA.** La base, en «La base, comprobada al abrir». El registro de cierre de xdist en
   HISTORIA dice 24.048 bytes; `wc -c PROJECT_STATE.md` en e18477df da 23774, como dice el encargo.
2. **CIERTA.** `tools/mql5/ExportarTicksFTMO.mq5:34` `#define VERSION_SCRIPT "1.01"`;
   `tools/mql5/GrabarTicksFTMO.mq5:32` `"1.0"`. `sha256sum` da
   `eb9ccdb99043932c82362cd0fba8a880daf1f9f721348d8ec563a7151ad79b6c` y
   `46b229dc8e4e20f69fe2bdb8ea94ea15def6dde088e3acddb8667b48eb1548a9`, los mismos que la línea
   `# fuente:` de `anexos/F17-HISTORIAL/ExportarTicksFTMO.log` y de `anexos/F17-ORDENES/GrabarTicksFTMO.log`
   (los dos con «0 errors, 0 warnings»). `git diff main --stat` sobre los dos `.mq5`, `compilar.py`
   y el lector: vacío.
3. **CIERTA, con un MATIZ que no cambia el encargo.** `src/botsito/mql5bridge/compilar.py`:
   el subcomando `herramienta` toma `fuentes` con `nargs="+"` (:424), crea `--salida` con
   `mkdir(parents=True, exist_ok=True)` (:330), exige cada fuente en el índice con `git ls-files`
   y compila la copia del índice (`exportar_herramienta`, :124-144; el sha256 del log es el de esa
   copia, :192), escribe `<nombre>.log` por fuente en `--salida` (:337) e instala solo si la puerta
   pasa (:343; `instalar_herramienta` copia a `MQL5/Scripts/Botsito/`, :153). MATIZ: la puerta
   (`Compilacion.pasa`, :80-82) es 0 errores y `.ex5`; los avisos no la cierran, así que con un
   aviso el `.ex5` se instala igual y el comando sale con 1 (:342). Por eso el encargo pide leer
   «0 errors, 0 warnings» en el log y no basta el código de salida.
4. **La guardia, medida con las cuatro formas (y dos más para el fin de línea):**
   - (a) el comando de 0.0.3, con las dos rutas que dio Aleks: **la deja**.
   - (b) el lector sobre `data/f17/2026-04` con `--salida` en la carpeta de trabajo: **la deja**.
   - (c) `sha256sum data/f17/2026-04/*.csv` y `wc -l data/f17/2026-04/*.csv`: **los deja**.
     `grep -U -c $'\r$' data/f17/2026-04/*.csv`, el recuento del fin de línea: **lo niega** («el
     argumento `$'\r$'` se construye al ejecutarse…»), y propone ella la forma: rutas literales. El
     fin de línea se mide entonces con un guion de la carpeta de trabajo, `contar_csv.py` (bytes,
     sha256, filas y cuántas líneas acaban en CRLF y cuántas en LF; no imprime contenido), que la
     guardia **deja** con rutas literales y con `data/f17/2026-04/*.csv`. El README de los
     manifiestos admite medirlo con Python.
   - (d) el guion nuevo de la carpeta de trabajo que importa `validar_manifiesto` y
     `control_cuadra_con_registro`: la primera versión **la negó** («el código carga o ejecuta
     `sys.path.insert(...)`: cambia `sys.path` con un valor que no se calcula») y propuso ella la
     forma: «el módulo o el guion por una ruta o un nombre LITERAL». Reescrito con rutas literales
     (sin `sys.path`, la ruta del lector y la del registro escritas tal cual), **la deja**. No es la
     PARADA del encargo: no se rodeó, se siguió la forma que da su propio mensaje. Se dice aquí
     para que el consultor lo vea; el guion es `validar_f17.py` de la carpeta de trabajo.
   - Medido con `data/f17/` todavía sin crear; se mide otra vez sobre los ficheros de verdad, y si
     algo cambia, lo lanza Aleks con «!» o es PARADA según el encargo.
   - **Para Aleks: nada que lanzar con «!» por ahora.**
5. **CIERTA, con un MATIZ.** `scripts/leer_historial_f17.py`: dos formas (:23-24), `--salida`
   obligatoria (:655); `comprobar_meses` decide por el nombre antes de abrir nada (:421-430, llamado
   en :668) y sale con 2 ante un fichero de un mes que no es de construcción o que no es suyo
   (:669-675); no nombra `data/manifests` ni el puente (`grep -n -i 'puente\|manifests'` solo da el
   docstring de `validar_manifiesto`, :588). MATIZ: «exactamente un control por carpeta» no sale
   con 2: es una `HistorialError` (:756-758) que termina en traza, que el encargo ya pone entre las
   PARADAS. Y la línea `DIAS sin ticks o con error` (:768-769) imprime las fechas de los días
   incompletos del control: son días del mes de la carpeta, de construcción.
6. **CIERTA, con un MATIZ.** `knowledge/cases/criterio_fidelidad.yaml:47`
   `construccion: ["2026-04", "2026-07", "2026-08", "2026-01"]`; los cuatro manifiestos en
   `data/manifests/ticks/` (`eurusd-ticks-2026-01-1ce59681`, `-04-1d189bdd`, `-07-6e7dc7cd`,
   `-08-75bd3a08`). El lector los abre en `_dukascopy_del_mes` (:698-715) con `carpeta_datos(raiz)`
   (sin `config/settings.local.toml`, la de `settings.example.toml`: `data`). En disco y enteros:
   `uv run botsito data check-ticks --dataset <id> --hashes` → «OK: … coincide con el disco
   (hashes)» los cuatro. (Un guion propio para contarlos lo negó la guardia por nombrar la carpeta
   `data`; propuso la CLI, y es lo que se usó.) MATIZ: el de julio trae 13 ficheros, del 1 al 17;
   enero, abril y agosto, 21. `cargar_ticks` no falla por un día sin fichero (lo salta,
   `src/botsito/data/ticks.py:622-625`); (d2) cuenta solo los minutos de las horas que Dukascopy
   tiene descargadas (`horas_descargadas`), así que en julio (d2) sale sobre menos minutos. Ya lo
   midió `F17-HISTORIAL.md` (114 horas presentes en julio). No cambia el encargo.
7. **CIERTA.** `knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml:25-26` `desde: "2025-01-09"`,
   `hasta: "2026-10-07"`.
8. **CIERTA.** `ls data/f17 data/manifests/f17` → «No such file or directory» los dos.
9. **CIERTA, con un MATIZ.** `tests/unit/test_manifiestos_f17.py:126-128` recorre
   `data/manifests/f17/*.yaml` con `validar_manifiesto`; este (`scripts/leer_historial_f17.py:587-624`)
   solo mira el esquema: no abre el disco ni recalcula `cuadra` (solo exige que esté). Inmutabilidad:
   `.git/hooks/pre-commit:60` recorre `data/manifests` y `src/botsito/comun/historial.py:30,42-49,256-275`
   rechaza `M`, `D`, `R`, `C` y `T` de un `.yaml` de ahí. MATIZ: «no admite campos de más» es solo
   en el primer nivel (:592); dentro de `ficheros[]`, `dias`, `control`, `script` y `cuenta` no
   rechaza claves de más. Se escriben exactamente las del README.
10. **CIERTA.** `git check-ignore -v` no ignora `docs/validation/anexos/F17-CORRIDA-HISTORIAL/*.log`
    ni `*.txt`, e ignora `data/f17/…` (`.gitignore:3`, `/data/*`); `data/manifests/f17/` no se
    ignora. CLAUDE.md: «Si quedan cambios sin estadiar o ficheros sin seguir, `make check` lo avisa y
    no sella».
11. **CIERTA.** Las dos carpetas van en `rutas_protegidas` del contrato.
12. **CIERTA, con el MATIZ de la apertura.** 23774 en e18477df; con la apertura (Current Branch y
    Current Feature) pesa 23899.

**Y lo que manda CLAUDE.md antes de abrir material de desarrollo**: `casos_reservados(repo)`, contado
por mes con un guion de la carpeta de trabajo que no imprime claves: 34 casos reservados; 0 en
2026-01, 0 en 2026-04, 0 en 2026-07 y 0 en 2026-08.

No hay ninguna FALSA, y ningún MATIZ cambia el encargo: no hay PARADA de fase 0 (encargo, FASE 0).

## El encargo frente al repo (agente `auditor-encargo`, 2026-12-03)

44 afirmaciones: 36 correctas, 0 incorrectas, 8 con matiz; 5 herencias que el encargo no recoge.
Ninguna cambia lo que se pide. Lo que entra en la rama, con lo que se hace:

| # | Del auditor | Lo que hago |
|---|---|---|
| 1 | R4.7 «depende de una prueba gratuita de FTMO viva para F17 (A.5)» (`HOJA-DE-RUTA.md`:445), no de F17 a secas | Nada: el tramo R4 es el mismo |
| 20 | La puerta de `compilar.py` no mira los avisos: con un aviso el `.ex5` se instala y el comando sale con 1; un error en la segunda fuente corta después de instalar la primera | Se leen los dos logs antes de dar F1 por buena; con un aviso, PARADA con el `.ex5` ya en el terminal, y se dice |
| 22 | El control único, los ticks de Dukascopy que faltan y el calendario salen con traza (salida 1), no con 2; y el lector no rechaza un CSV de OTRO mes de construcción en la carpeta: lee los dos | Las trazas son PARADA (encargo). Cada carpeta lleva solo su mes: se comprueba por nombre antes de congelar |
| 25 | Los cuatro datasets de Dukascopy son una selección: julio 13 días (del 1 al 17), abril 21 de 22, enero y agosto 21. (a)-(d1) y el spread por hora de FTMO cubren el mes entero; (d2) y la diferencia mediana, solo los días-hora que Dukascopy tiene | La tabla de F5 dice, junto a cada cifra, sobre cuántos días se apoya |
| 29 | `validar_manifiesto` no rechaza claves de más dentro de `ficheros[]`, `control`, `script`, `cuenta` ni `dias`: un `login` en `cuenta` pasaría | Se escriben exactamente las claves del README; el `login` no va a ningún sitio, y se comprueba con `grep` antes de commitear |
| 32 | Lo estadiado pesa 23.899, no 23.774 | 0.0.12 |
| 34 | El runbook solo nombra `F17G_*` y `F17M_*`; `F17_*` lo añade el encargo | Aleks lo confirmó para los tres |
| 39 | El control trae una fila `dia_*` de cada día natural, fines de semana incluidos; «DIAS sin ticks o con error» no saldrá a 0, y qué error da `CopyTicksRange` en un día sin ticks no está en el repo: si fuera ≠ 0, F4c mandaría relanzar los cuatro meses | F4c se aplica tal cual: un relanzamiento como mucho por mes, decidido solo por las filas de error; si sigue, se congela como está y se dice. En la PARADA final, qué días traen error y si son laborables |
| H1 | `compilar.py herramienta` escribe sus logs en el repo sin ensayo en clon (CLAUDE.md, «Ensayos aislados»); ya fue desviación en trabajo/f17-historial | Es código de main, leído en 0.0.3: solo escribe en `--salida` y en el terminal. Se lanza sin ningún `make check` en marcha. **Desviación declarada** |
| H2 | Si pedir ticks y M1 de enero hace que el terminal baje a su caché otros meses, febrero incluido (heredado 6), nunca se resolvió | No se mira la caché del terminal (no es del repo); se dice en «Lo que no pude medir» |
| H3 | La guardia puede tratar `AppData\` como `data\` | Medido con las rutas reales de Aleks: (a) y (b) los deja |
| H4 | Si la guardia niega código idéntico al de main, es falso positivo y va a G.1 | No ha pasado; si pasa, se apunta |
| H5 | `casos_reservados` se enseña contando, sin ids | Así se hizo (0.0, al final) |
| — | `riesgo: medio` frente a CONTRATO-DE-RAMA.md:82-85, que reserva «alto» para la rama que «abre material» | **Cambiado a alto** en el contrato, en el commit de la fase 0: se abren por primera vez los ticks de FTMO |

## Lo que no pude medir

- Qué error devuelve `CopyTicksRange` en un día sin ticks (fin de semana, el 1 de enero): se verá en
  el control.
- Si el terminal baja a su caché historial de otros meses al pedir estos (H2): la caché del terminal
  está fuera del repo y no se mira.
- Hasta dónde guarda ticks el servidor de FTMO: es justo lo que mide la corrida.

## Exposiciones de la fase 0

Ninguna de material reservado. Los `make check` de hoy, por la fila del día. Los ticks de Dukascopy de
construcción se hashearon con `data check-ticks --hashes` (los lee para el sha256; no imprime nada de
ellos).

## F1 · Instalar (2026-12-03, 23:25)

Antes: Aleks confirmó que en `MQL5\Files` del terminal no había ningún `F17_*`, `F17G_*` ni `F17M_*`.
Las dos rutas, dadas por Aleks: MetaEditor en `C:\Program Files\MetaTrader 5\MetaEditor64.exe` y la
carpeta de datos del terminal bajo `C:\Users\USER\AppData\Roaming\MetaQuotes\Terminal\`. La lanzó la
sesión (la guardia la deja, 0.0.4 a), sin ningún `make check` en marcha, después del commit de la
fase 0:

    uv run python src/botsito/mql5bridge/compilar.py herramienta --repo . --metaeditor "C:\Program Files\MetaTrader 5\MetaEditor64.exe" --salida docs/validation/anexos/F17-CORRIDA-HISTORIAL --instalar "C:\Users\USER\AppData\Roaming\MetaQuotes\Terminal\<id del terminal>" tools/mql5/ExportarTicksFTMO.mq5 tools/mql5/GrabarTicksFTMO.mq5

Salida: `PASA (0 errores, 0 avisos)` los dos, cada uno «instalado en …\MQL5\Scripts\Botsito\<nombre>.ex5»;
salida 0.

| Log (en `anexos/F17-CORRIDA-HISTORIAL/`) | `Result:` | sha256 de la fuente en el log | `sha256sum` del fichero commiteado |
|---|---|---|---|
| `ExportarTicksFTMO.log` | `0 errors, 0 warnings, 803 ms` | `eb9ccdb99043932c82362cd0fba8a880daf1f9f721348d8ec563a7151ad79b6c` | igual |
| `GrabarTicksFTMO.log` | `0 errors, 0 warnings, 685 ms` | `46b229dc8e4e20f69fe2bdb8ea94ea15def6dde088e3acddb8667b48eb1548a9` | igual |

Desviación declarada (auditor, H1): la instalación escribe sus dos logs en el repo sin ensayo previo
en un clon (CLAUDE.md, «Ensayos aislados», 1). Es código de `main`, leído en 0.0.3, que solo escribe
en `--salida` y en el terminal; se lanzó sin ningún `make check` en marcha.

## F2 · Exportar: la primera ejecución, y la PARADA 1

**La primera ejecución fue de ABRIL, no de enero.** La sesión le dio a Aleks los pasos de enero
(`InpDesde` 2026.01.01, `InpHasta` 2026.01.31); la ventana de entradas traía las fechas de abril y
no se cambiaron. Lo dijo Aleks al copiar. Lanzada a las 23:46 del 2026-12-03 y «ExportarTicksFTMO:
terminado» a las 23:48:08 (hora de Lima): **algo más de 2 minutos** para un mes. Aleks copió a
`data/f17/2026-04/` los ficheros de abril y el control `F17_control_20261204_064619.csv` (el nombre
va en la hora del servidor), sin ningún `make check` en marcha. En `data/f17/2026-01/` no hay nada.
**Desviación**: el orden del encargo era enero, abril, julio y agosto.

**Lo que hay en la carpeta, por nombre** (`ls data/f17/2026-04`): 23 ficheros: 22
`F17_2026-04-<día>_ticks.csv`, uno por laborable del mes, **ningún `_m1.csv`**, y el control.

**Lo que dice el control** (F4b: lo único que se abre antes de congelar; sin precios):

- `version_script` 1.01, `cuenta_demo` si, `servidor` FTMO-Demo, `empresa` FTMO Global Markets Ltd,
  `build` 6230, `digits` 5; `desde` 2026.04.01 y `hasta` 2026.04.30: las de su carpeta.
- `desfase_servidor_gmt_min` 120. En ese instante (diciembre, horario estándar) el registro da
  `broker_offset_base` 120 y `broker_dst` us sin verano: cuadra a ojo; el cálculo con
  `control_cuadra_con_registro` va con el manifiesto.
- `primera_m1_terminal_s` 1672617600 (el terminal tiene M1 desde el 2023-01-02) y
  `primera_m1_servidor_s` 954288000 (el servidor, desde marzo de 2000).
- **Ticks**: los 22 laborables con ticks (entre 39.939 y 169.546 por día), `error` 0 e `intentos` 1;
  los 8 días de sábado y domingo con 0 ticks y también `error` 0. Esto contesta a la duda del
  auditor (fila 39): un día sin ticks no trae error. **Ningún `dia_*_error` distinto de 0: F4c no
  manda relanzar.**
- **M1: `dia_*_m1` vale -1 en los 30 días, laborables incluidos.** `ExportarM1`
  (`tools/mql5/ExportarTicksFTMO.mq5`:169-188) llama a `CopyRates` una sola vez, sin reintento, no
  guarda `GetLastError()` y, con un resultado ≤ 0, no escribe fichero. El control no dice por qué.

**Por qué es PARADA.** Sin ninguna M1 del servidor, el punto (c) del criterio («M1 que cuadran»)
sale 0 sobre los minutos con tick (`scripts/leer_historial_f17.py`:354-379 y :294), y el mes sale NO
CUBRE por un fallo del exportador, no por lo que guarda el servidor. Es el caso «si alguno falla o da
algo incoherente, PARADA con lo medido» del encargo, y relanzar para que pase está prohibido («no se
relanza ni se ajusta nada para pasar»). No se ha lanzado ningún otro mes, ni el grabador, ni el
lector, ni ningún manifiesto; no se ha leído ningún tick.

**Lo que no sé, dicho como hipótesis sin medir.** El terminal tiene M1 desde 2023 y aun así
`CopyRates` falla en todos los días de abril. Una causa conocida de MetaTrader 5 es el ajuste
**Herramientas → Opciones → Gráficos → «Máx. barras en la ventana»**: la serie que un programa
puede pedir no pasa de ese número de barras, y con 100.000 barras M1 (unos 70 días) abril ya queda
fuera. Otra, que `CopyRates` devuelva -1 mientras el terminal sincroniza la serie, y que sin
reintento nunca llegue a darla. Ninguna de las dos está medida; las dos se distinguen con lo que
Aleks puede mirar sin lanzar nada (el valor de ese ajuste).

## Lo que necesito que decidas (PARADA 1)

0. **La M1 que no sale.** Opciones: (a) Aleks mira y dice el valor de «Máx. barras en la ventana»,
   sin tocarlo, y con ese dato decides: si es el tope, ponerlo en «Ilimitado», reiniciar el terminal
   y relanzar abril una vez con la versión 1.01 (no hay manifiesto, así que la regla de F4c no lo
   impide); si no lo es, (b). (b) Una rama aparte arregla el exportador (reintentos en `CopyRates`
   como los de los ticks y su `GetLastError()` en el control, versión 1.02), con su revisión, y esta
   rama sigue después con la versión nueva. (c) Seguir con la 1.01 tal cual, exportar los otros
   tres meses y leerlos sin M1: los cuatro saldrán NO CUBRE por (c) y no dirán nada del historial
   de ticks. Recomiendo (a): cuesta un dato y un reinicio, y separa la configuración del terminal
   de un defecto del script antes de pagar una rama; es un relanzamiento por un fallo de la
   herramienta medido en el control, no por nada que se haya visto de los ticks. Coste de (b): una
   rama y su revisión, días de los 14 de la prueba. Coste de (c): una corrida que no contesta a la
   pregunta del encargo.
1. **El orden.** Abril ya está exportado (y, si sale de 0, relanzado). Opciones: (a) seguir con
   enero, julio y agosto en ese orden y declarar la desviación; (b) volver a empezar por enero.
   Recomiendo (a): el orden del encargo no lo pide ningún runbook ni el criterio, que lee cada mes
   por separado. Coste de (b): exportar abril otra vez.
2. **El grabador mientras tanto.** La prueba corre (14 días) y el grabador no depende del
   exportador. Opciones: (a) arrancarlo ya, antes de terminar el historial; (b) esperar al último mes,
   como dice el encargo y recomienda el runbook (exportar sin otros scripts corriendo). Recomiendo
   (b) si la respuesta llega pronto; (a) si (b) de 0 se elige, porque una rama aparte tarda días y
   el grabador pierde horas de la prueba.

## Respuesta del consultor a la PARADA 1 (2026-12-04, 00:10, hora de Lima)

Pegada por Aleks. Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1 de trabajo/f17-corrida-historial (2026-12-04, 00:10, hora de Lima). Cópiala tal cual al informe, en su sección de la PARADA 1. Esta noche solo se copia y se commitea con su make check: Aleks se va a dormir y los pasos 0.a a 0.c los hace mañana. Cuando el commit esté sellado, la rama queda esperando a Aleks, y ese es el punto en el que puede arrancar el diagnóstico sin rama NOCHE-2026-12-04 que viene en el mensaje siguiente.
>
> 0. La M1 que no sale: opción (a), con este procedimiento y esta regla, escritos antes de volver a exportar nada.
>    Por qué: la documentación de MQL5 de CopyRates (mql5.com/en/docs/series/copyrates, leída por el consultor el 2026-12-04) dice que la función devuelve -1 si se piden datos fuera de TERMINAL_MAXBARS, el máximo de barras del gráfico; y el ajuste solo se aplica al reiniciar el terminal. Con 100.000 barras de M1, abril queda fuera. No es relanzar para pasar el criterio: no se ha leído ningún tick ni ninguna vela, no se ha calculado ningún punto, y la decisión sale solo del control (dia_*_m1 = -1 en los 30 días) y de un ajuste del terminal. docs/plan/F17-HISTORIAL.yaml no se toca.
>    Lo visto antes de decidir, para «Lo visto»: solo el control de la primera exportación de abril (recuentos de ticks por día, errores, el desfase del servidor y la duración). Ningún precio.
>    a) Mañana, Aleks mira primero el valor de «Max bars in chart» (Tools → Options → Charts) y te lo dice; después lo pone en «Unlimited», cierra MetaTrader, lo vuelve a abrir, espera la conexión en verde y abre un gráfico de EURUSD en M1. Apunta en el informe el valor de antes y el de después, dichos por Aleks: el control no los guarda. Si el valor ya era «Unlimited», no es PARADA: se sigue con (b) y (c), y decide la regla de (d).
>    b) Antes de relanzar, lo de la primera exportación sale de en medio y se conserva: Aleks mueve todo el contenido de data\f17\2026-04\ a una carpeta fuera del repo (Desktop\f17-descartado\2026-04-intento-1\) y, en MQL5\Files, mueve los F17_* que haya a MQL5\Files\intento-1\. La carpeta data\f17\2026-04\ queda vacía. En el informe se cuenta por recuento qué se apartó y por qué; ese control no va a ningún manifiesto.
>    c) Aleks relanza abril una vez (InpDesde 2026.04.01, InpHasta 2026.04.30), comprobando las dos casillas antes de pulsar OK, y copia los ficheros y el control nuevo como en F2.
>    d) La regla de la M1, para abril y para los otros tres meses, decidida solo con las filas dia_*_m1 y dia_*_error del control en los días laborables (los fines de semana con 0 ticks y sin M1 son lo esperado y no cuentan): si algún laborable trae M1 menor o igual que 0, ese mes se relanza UNA vez más por este motivo, porque la primera petición puede haber servido solo para que el terminal baje la serie; lo anterior se aparta igual que en (b). Si tras ese segundo intento sigue faltando, no hay tercero: PARADA, y entonces se elige (b), el exportador 1.02 en su propia rama. Este relanzamiento por la M1 es aparte del de F4c por errores de descarga de ticks, que sigue como estaba.
>    e) De cada control (también del apartado), apunta en el informe primera_m1_servidor_s y primera_m1_terminal_s pasadas a fecha: dicen hasta dónde llega la serie en el servidor y en el terminal, y son metadatos, no precios.
>    f) Para «Para la orden de cierre», una línea de Technical Debt: el exportador llama a CopyRates una sola vez, sin reintento, y no guarda en el control ni el código de error ni TERMINAL_MAXBARS; y el runbook F17-HISTORIAL.md no avisa del ajuste «Max bars in chart». No se arregla en esta rama.
>
> 1. El orden: de acuerdo. Abril queda primero; siguen enero, julio y agosto. Decláralo como desviación (la ventana de entradas traía las fechas de abril y se aceptaron).
>
> 2. El grabador: como dice el encargo, después del último mes. Solo si se llega a (b) por el punto 0.d se arranca en ese momento, para no perder días de la prueba.
>
> Mañana, cuando Aleks escriba, dale los pasos de 0.a a 0.c uno por uno y espera en cada uno.

## Precisión del consultor a la regla de 0.d, sobre el 1 de enero (fechada por el consultor el 2026-12-04, 09:10)

Pegada por Aleks. Copiada tal cual (también al final del encargo). La hora es la que escribe el
consultor; llegó a la sesión antes de las 09:08 del reloj de la máquina (hora de Lima), después de
la duda del 1 de enero que la sesión dejó en «F2 · Enero».

> Del consultor, sobre el 1 de enero (2026-12-04, 09:10). Sustituye a cualquier mensaje anterior mío sobre relanzar enero. Cópialo al informe junto a la regla de 0.d.
>
> Enero NO se relanza. La regla de 0.d estaba mal escrita por el consultor: decía «días laborables» y tenía que decir «los días que cuenta el criterio», que es lo que ya fija docs/plan/F17-HISTORIAL.yaml (dias.regla: los laborables de cada mes menos los días con algún cierre del calendario de cierres de FTMO que toque la ventana de ese día). Con esa definición, que es anterior a cualquier dato de FTMO, el 1 de enero no entra: el calendario commiteado lo da cerrado entero.
>
> La regla queda así, para los cuatro meses: se relanza un mes una vez más si algún día de los que cuenta el criterio trae M1 menor o igual que 0 o un error de descarga distinto de 0. Los fines de semana y los días con cierre en el calendario no cuentan. No cambia nada más de 0.d ni de F4c.
>
> Lo visto al precisarla, para «Lo visto»: el control de enero (0 ticks y M1 0 el día 1, error 0; ningún precio). La precisión no sale de ese dato: alinea la regla con la definición de días del yaml y con el calendario de cierres, los dos commiteados antes. Aplícala con el calendario del repo, no a ojo: si algún otro día de enero que el criterio sí cuenta trae M1 ≤ 0 o error, entonces sí se relanza.
>
> Para la fila de ERRORES-RECURRENTES del cierre, error del consultor: escribió una regla de relanzamiento sobre «laborables» sin copiar la definición de días ya pre-registrada en el yaml. Lección: una regla nueva sobre una pieza con criterio pre-registrado usa las definiciones de ese criterio, no otras parecidas.

**Medido antes de aplicarla.** `docs/plan/F17-HISTORIAL.yaml`:10-13 dice `dias.regla` «los laborables,
de lunes a viernes, de cada mes, menos los días con algún cierre del calendario de cierres de FTMO
que toque la ventana de ese día», con el calendario `knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml`:
lo que la precisión cita es cierto.

**Cómo se aplica, con el calendario del repo y no a ojo.** Un guion de la carpeta de trabajo
(`dias_criterio_f17.py`, fuera del repo) toma los días con `dias_del_mes` de
`scripts/leer_historial_f17.py` (código de `main`) y el calendario, la ventana y el reloj de las
sesiones como los carga su `main`, y mira en el control `dia_*_m1` y `dia_*_error` de esos días:

    uv run python <carpeta de trabajo>/dias_criterio_f17.py <AAAA-MM> <F17_control_*.csv>

| Mes | Control | De lunes a viernes | Los que cuenta el criterio | Fuera por un cierre | Con M1 ≤ 0 o error ≠ 0 | Regla |
|---|---|---|---|---|---|---|
| 2026-01 | `F17_control_20261204_155027.csv` | 22 | 21 | 2026-01-01 | ninguno | no se relanza |
| 2026-04 | `F17_control_20261204_154318.csv` | 22 | 22 | ninguno | ninguno | no se relanza |
| 2026-07 | `F17_control_20261204_160629.csv` | 23 | 23 | ninguno | ninguno | no se relanza |
| 2026-08 | `F17_control_20261204_161026.csv` | 21 | 21 | ninguno | ninguno | no se relanza |

## La respuesta a la PARADA 1, aplicada punto por punto (2026-12-04)

El procedimiento (0.a a 0.c) y la regla de la M1 (0.d) son los de la respuesta copiada arriba, que
quedó commiteada (`40ae1162`) antes de volver a exportar nada. La sesión le dio a Aleks los pasos de
uno en uno y esperó en cada uno.

**0.a · «Max bars in chart»** (dicho por Aleks a las 08:32 del 2026-12-04, hora de Lima; el control no
lo guarda):

| | Valor |
|---|---|
| Antes | 100000 |
| Después | Unlimited |

Aleks cerró MetaTrader, lo volvió a abrir, esperó la conexión en verde y abrió un gráfico de EURUSD
en M1. Como el valor no era «Unlimited», la hipótesis de la PARADA 1 (100.000 barras de M1 dejan abril
fuera de `TERMINAL_MAXBARS`) sigue en pie; la contesta el relanzamiento (0.c) con la regla de 0.d.

**0.b · El intento 1 de abril, apartado** (Aleks lo movió; la sesión contó por nombre con `ls -A`
a las 08:39 del 2026-12-04). **Por qué**: es la exportación de la PARADA 1, con `dia_*_m1` = -1 en
los 30 días; se conserva, y su control no va a ningún manifiesto.

| Carpeta | Ficheros |
|---|---|
| `data\f17\2026-04\` (en el repo, fuera de git) | 0: vacía |
| `Desktop\f17-descartado\2026-04-intento-1\` (fuera del repo) | 23: los 22 `F17_2026-04-<día>_ticks.csv` y `F17_control_20261204_064619.csv` |
| `MQL5\Files\intento-1\` (del terminal) | 23: los mismos nombres |
| `MQL5\Files\` | ningún `F17_*` |

Aleks creó las dos carpetas primero con espacios en el nombre (`f17 -descartado\2026-04-descartado`
e `intento - 1`); la sesión le pidió renombrarlas a las de la respuesta, y se contaron ya con su
nombre. No se abrió ningún fichero.

**0.e · Hasta dónde llega la M1, por control** (metadatos de la serie, no precios; la fecha es la
del instante en segundos, convertida con `datetime.fromtimestamp(…, timezone.utc)`):

| Control | `primera_m1_servidor_s` | `primera_m1_terminal_s` |
|---|---|---|
| `F17_control_20261204_064619.csv` (abril, intento 1, apartado) | 954288000 = 2000-03-29 | 1672617600 = 2023-01-02 |
| `F17_control_20261204_154318.csv` (abril, relanzamiento de 0.c) | 954288000 = 2000-03-29 | 1672617600 = 2023-01-02 |
| `F17_control_20261204_155027.csv` (enero) | 954288000 = 2000-03-29 | 1672617600 = 2023-01-02 |
| `F17_control_20261204_160629.csv` (julio) | 954288000 = 2000-03-29 | 1672617600 = 2023-01-02 |
| `F17_control_20261204_161026.csv` (agosto) | 954288000 = 2000-03-29 | 1672617600 = 2023-01-02 |

**0.c · Abril, relanzado una vez.** Aleks lo lanzó a las 08:43 del 2026-12-04 (hora de Lima) con
`InpDesde` 2026.04.01 e `InpHasta` 2026.04.30, comprobadas las dos casillas antes de OK, y salió
«terminado» a las 08:43:26: **26 segundos** (el intento 1 tardó algo más de 2 minutos). Copió a
`data/f17/2026-04/` los `F17_*` nuevos de `MQL5\Files`, sin ningún `make check` en marcha.

**Lo que hay en la carpeta, por nombre** (`ls -A data/f17/2026-04`): 45 ficheros: 22
`F17_2026-04-<día>_ticks.csv`, **22 `F17_2026-04-<día>_m1.csv`**, uno de cada por laborable, y el
control `F17_control_20261204_154318.csv` (el nombre va en la hora del servidor: 15:43:18 = 08:43:18
en Lima).

**Lo que dice el control** (F4b; leído a las 08:47, después de escribir su fila en
`HOLDOUT-EXPOSICIONES.md` a las 08:46; sin precios):

- `version_script` 1.01, `cuenta_demo` si, `servidor` FTMO-Demo, `empresa` FTMO Global Markets Ltd,
  `build` 6230, `digits` 5; `desde` 2026.04.01 y `hasta` 2026.04.30; `terminado` si.
- `desfase_servidor_gmt_min` 120 (`time_trade_server_s` − `time_gmt_s` = 7.200 s);
  `desfase_local_gmt_min` -300 (Lima). El cálculo con `control_cuadra_con_registro` va con el
  manifiesto (F4d).
- **Ticks**: los 22 laborables con ticks, entre 39.939 y 169.546 por día (los mismos extremos que el
  intento 1), `error` 0 e `intentos` 1; los 8 días de sábado y domingo con 0 ticks, `error` 0.
  **Ningún `dia_*_error` distinto de 0: F4c no manda relanzar.**
- **M1**: los 22 laborables con M1 > 0: 1.430 en 18 días, 1.428 en dos, 1.421 en uno y 1.412 en
  uno. Los 8 días de fin de semana, `dia_*_m1` 0 (en el intento 1 era -1 en los 30). Cuántos de esos
  minutos cuadran con los ticks lo dice el lector (F5), no el control.

**0.d · La regla de la M1, aplicada a abril: ningún laborable con M1 ≤ 0, así que abril no se
relanza otra vez.** Con «Max bars in chart» en Unlimited y el terminal reiniciado (0.a), la misma
versión del exportador devuelve la M1 que antes daba -1: la hipótesis de la PARADA 1
(`TERMINAL_MAXBARS`) queda sostenida por este par de intentos, no demostrada (entre los dos también
cambió que el terminal ya había pedido la serie una vez). No se ha abierto ningún fichero de ticks ni
de M1.

## F2 · Enero (2026-12-04)

**Un primer lanzamiento, negado por el propio exportador.** A las 08:49:41 (hora de Lima), con la
fecha final mal puesta (Aleks la escribió hacia las 08:48 y no la recuerda), el script salió con el
aviso «ExportarTicksFTMO: el dia <fecha> no es de un mes de construccion: no se pide nada» (literal
salvo la fecha, que no se copia porque es de un mes que no es de construcción). Es la guarda
`RangoDeConstruccion` (`tools/mql5/ExportarTicksFTMO.mq5`:113-129), que en `OnStart` (:203-207) corre
ANTES de pedir nada al servidor y antes de crear el control: no se pidió ningún dato y no se escribió
ningún fichero (`ls -A` de `MQL5\Files`: solo los `F17_*` de abril y de enero y sus dos controles).
No es una exposición.

**El lanzamiento que vale.** A las 08:50 con `InpDesde` 2026.01.01 e `InpHasta` 2026.01.31;
«terminado» a las 08:54:07: unos **4 minutos**. Aleks copió a `data/f17/2026-01/` solo los `F17_*`
de enero y su control, sin ningún `make check` en marcha.

**Lo que hay en la carpeta, por nombre** (`ls -A data/f17/2026-01`): 43 ficheros: 21
`F17_2026-01-<día>_ticks.csv`, 21 `F17_2026-01-<día>_m1.csv` y el control
`F17_control_20261204_155027.csv`. De los 22 días de lunes a viernes, falta el 1 de enero.

**Lo que dice el control** (F4b; leído a las 09:03, después de escribir su fila en
`HOLDOUT-EXPOSICIONES.md` a las 09:02; sin precios):

- Lo mismo que abril en `version_script` (1.01), `cuenta_demo`, `servidor`, `empresa`, `build` y
  `digits`; `desde` 2026.01.01 y `hasta` 2026.01.31; `terminado` si. `desfase_servidor_gmt_min` 120
  (`time_trade_server_s` − `time_gmt_s` = 7.200 s).
- **Ticks**: 21 días con ticks, entre 45.954 y 154.724 por día, `error` 0 e `intentos` 1. Los 9 de
  sábado y domingo y **el 1 de enero (jueves)** con 0 ticks y `error` 0; el 1 de enero con
  `intentos` 2. **Ningún `dia_*_error` distinto de 0: F4c no manda relanzar.**
- **M1**: los 21 días con ticks tienen M1 > 0: 1.430 en 15, y 1.414, 1.419 (dos), 1.425, 1.427 y
  1.428 en los otros seis. Los 9 de fin de semana y el 1 de enero, `dia_*_m1` 0 (no -1).

**0.d en enero, y la duda del 1 de enero.** El 1 de enero es de lunes a viernes y trae M1 0. Leída al
pie de la letra («si algún laborable trae M1 menor o igual que 0»), la regla manda relanzar enero.
Pero lo medido dice que es un día sin mercado, no un fallo de la M1:

- el calendario de cierres de FTMO lo tiene cerrado entero
  (`knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml`:48-52, «1st January: Closed», de las 16:55
  del 31 a las 17:05 del 1 en Nueva York, que en el reloj del servidor, siete horas por delante en
  invierno, son las 23:55 del 31 y las 00:05 del 2);
- el control da 0 ticks ese día, y su M1 es 0, no el -1 del fallo de la PARADA 1;
- el lector no lo cuenta: sus días son «los laborables del mes menos los que tienen un cierre que
  toca su ventana» (`scripts/leer_historial_f17.py`:156-171).

La sesión no relanzó enero por este motivo y lo dejó dicho para el consultor. **Lo resolvió su
precisión de las 09:10** (copiada arriba, tras la respuesta a la PARADA 1): la regla de 0.d cuenta
los días del criterio, no los de lunes a viernes; aplicada con el calendario del repo, enero no se
relanza (tabla de esa sección).

## F2 · Julio (2026-12-04)

Lanzado a las 09:06 (hora de Lima) con `InpDesde` 2026.07.01 e `InpHasta` 2026.07.31; «terminado» a
las 09:06:31: **31 segundos**. Aleks copió a `data/f17/2026-07/` solo los `F17_*` de julio y su
control, sin ningún `make check` en marcha.

**Lo que hay en la carpeta, por nombre** (`ls -A data/f17/2026-07`): 47 ficheros: 23
`F17_2026-07-<día>_ticks.csv`, 23 `F17_2026-07-<día>_m1.csv`, uno de cada por día de lunes a
viernes, y el control `F17_control_20261204_160629.csv`.

**Lo que dice el control** (F4b; leído a las 09:08, después de escribir su fila en
`HOLDOUT-EXPOSICIONES.md` a las 09:08; sin precios):

- Lo mismo que abril y enero en `version_script` (1.01), `cuenta_demo`, `servidor`, `empresa`,
  `build` y `digits`; `desde` 2026.07.01 y `hasta` 2026.07.31; `terminado` si.
  `desfase_servidor_gmt_min` 120 (`time_trade_server_s` − `time_gmt_s` = 7.200 s, el desfase de
  hoy, en invierno; el de julio, con horario de verano, lo pone el registro al leer).
- **Ticks**: los 23 días de lunes a viernes con ticks, entre 70.802 y 125.385 por día, `error` 0 e
  `intentos` 1; los 8 de sábado y domingo con 0 ticks y `error` 0. **Ningún `dia_*_error` distinto
  de 0: F4c no manda relanzar.**
- **M1**: los 23 con M1 > 0, entre 1.408 y 1.430 por día; los 8 de fin de semana, 0.

**0.d en julio** (con el calendario del repo, tabla de la precisión del consultor): el criterio
cuenta los 23 días; ninguno con M1 ≤ 0 ni error: **julio no se relanza**.

## F2 · Agosto (2026-12-04)

Lanzado a las 09:10 (hora de Lima) con `InpDesde` 2026.08.01 e `InpHasta` 2026.08.31; «terminado» a
las 09:10:27: **27 segundos**. Aleks copió a `data/f17/2026-08/` solo los `F17_*` de agosto y su
control, sin ningún `make check` en marcha.

**Lo que hay en la carpeta, por nombre** (`ls -A data/f17/2026-08`): 43 ficheros: 21
`F17_2026-08-<día>_ticks.csv`, 21 `F17_2026-08-<día>_m1.csv`, uno de cada por día de lunes a
viernes, y el control `F17_control_20261204_161026.csv`.

**Lo que dice el control** (F4b; leído a las 09:11, después de escribir su fila en
`HOLDOUT-EXPOSICIONES.md` a las 09:11; sin precios):

- Lo mismo que los otros tres en `version_script` (1.01), `cuenta_demo`, `servidor`, `empresa`,
  `build` y `digits`; `desde` 2026.08.01 y `hasta` 2026.08.31; `terminado` si.
  `desfase_servidor_gmt_min` 120 (`time_trade_server_s` − `time_gmt_s` = 7.200 s).
- **Ticks**: los 21 días de lunes a viernes con ticks, entre 75.344 y 116.945 por día, `error` 0 e
  `intentos` 1; los 10 de sábado y domingo con 0 ticks y `error` 0. **Ningún `dia_*_error` distinto
  de 0: F4c no manda relanzar.**
- **M1**: los 21 con M1 > 0, entre 1.407 y 1.427 por día; los 10 de fin de semana, 0.

**0.d en agosto** (con el calendario del repo): el criterio cuenta los 21 días; ninguno con M1 ≤ 0
ni error: **agosto no se relanza**.

**F2, cerrada.** Los cuatro meses de construcción exportados, cada uno con su control y en su
carpeta; ninguno pide relanzar ni por F4c ni por 0.d. Ningún fichero de ticks ni de M1 abierto.

**Cuánto tarda cada mes** (el runbook dice que no está medido): enero, unos 4 minutos; abril, algo
más de 2 minutos el intento 1 y 26 s el relanzamiento; julio, 31 s; agosto, 27 s. Medido por Aleks
entre el OK y «terminado»; la diferencia entre el primer mes pedido y los siguientes no está
explicada (puede ser que el terminal ya tuviera bajada parte de la serie).

## F3 · El grabador (2026-12-04)

Aleks arrastró **GrabarTicksFTMO** al gráfico de EURUSD M1 a las **09:14** (hora de Lima; 16:14 del
servidor), después del último mes, como dice el encargo y el punto 2 de la respuesta a la PARADA 1.
Su nombre aparece en el gráfico y no salió ningún aviso. Sus `F17G_*` se quedan en `MQL5\Files`: no
se copian al repo ni se abren. Que aparece el primer `F17G_*.csv` entero al cerrar la hora se
comprueba por el nombre, después de las 17:00 del servidor (10:00 en Lima).

## F4 · Congelar: el guion de los manifiestos, negado por la guardia (PARADA 2)

**Antes**, el 2026-12-04 a las 09:14, `casos_reservados(repo)` contado otra vez por mes con el guion
de la fase 0 (`reservados_por_mes.py`, sin imprimir claves): 34 casos reservados; 0 en 2026-01, 0 en
2026-04, 0 en 2026-07 y 0 en 2026-08.

**El guion.** Para no copiar a mano 178 entradas de fichero, la sesión escribió en la carpeta de
trabajo `manifiesto_f17.py` (sha256 `87665b0efa3a125f9d539fc054a8027420f11b293dd0a652e2dc1f343237d023`),
con dos cabeceras de comentario (`cabecera_f17.txt`, `65e826a4…`, y `cabecera_f17_abril.txt`,
`1a5db083…`, la de abril, que dice que el intento 1 no entra). Para un mes: recorre la carpeta del
mes, mide de cada fichero bytes, sha256, filas sin la cabecera y fin de línea (sin imprimir ninguna
fila), lee el control con `leer_control`, calcula `cuadra` con `control_cuadra_con_registro` y el
sufijo con `sufijo_de`, rellena los campos del README, valida con `validar_manifiesto` (todo de
`scripts/leer_historial_f17.py`, código de `main`) y escribe el YAML **en la carpeta de trabajo**, no
en el repo. Para si la carpeta trae otra cosa que ticks, M1 y un solo control.

**La negativa** (09:16, al lanzarlo para enero):

    GUARDIA (.claude/hooks/guardia.py) bloquea: el codigo nombra la carpeta C:/Users/USER/Desktop/Bot v3,
    que contiene material protegido, y no se puede decidir que abrira dentro.
    Regla: CLAUDE.md, «Que se puede mirar y que no», punto 3: las capturas de Analytics de FX Replay,
    EN BLOQUE y de cualquier mes; una imagen del material adicional no se abre para ver que es (ADR-0038).
    Como reescribirlo: rutas LITERALES de ficheros que se puedan leer, o la CLI del proyecto.

Es el caso que el encargo nombra: «La guardia niega un guion NUEVO del scratchpad (el de validar los
manifiestos): PARADA corta con el guion pegado, para que el consultor lo revise y lo lance Aleks».
La sesión no lo reescribió ni probó variantes contra la guardia. (La guardia propone una forma, y
`docs/runbooks/DECISIONES-DE-PROCESO.md`, entrada del 2026-10-21, deja seguirla declarándolo; pero
el encargo fija PARADA para este guion sin esa salvedad, y manda el encargo.)

## Lo que necesito que decidas (PARADA 2)

0. El guion de los manifiestos. Opciones: (a) el consultor lo revisa y Aleks lo lanza con «!», un
   mensaje por mes (cuatro), escribiendo cada YAML en la carpeta de trabajo; la sesión revisa cada
   uno, lo vuelve a validar con `validar_f17.py` (el de la fase 0, que la guardia deja correr) y lo
   copia a `data/manifests/f17/<dataset_id>.yaml`; después, `make check` y commit propio (F4d).
   (b) La sesión sigue la forma que propone la guardia: el mismo guion, pero con cada fichero del mes
   pasado por argumento (rutas que el shell expande en el comando) en vez de recorrer la carpeta, y
   lo declara. Recomiendo (a): es lo que el encargo fija para este caso, y lo que escribe unos
   manifiestos inmutables lo revisa alguien que no lo escribió. Coste de (b): apartarse del encargo
   en el guion que congela los datos; ahorra la revisión y cuatro mensajes.

## Respuesta del consultor a la PARADA 2 (fechada por el consultor el 2026-12-04, 09:30, hora de Lima)

Pegada por Aleks. Copiada tal cual (también al final del encargo). La hora es la que escribe el
consultor; llegó a la sesión antes de las 09:27 del reloj de la máquina, con el `make check` del
commit `ce7c9b6e` en marcha.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 2 de trabajo/f17-corrida-historial (2026-12-04, 09:30, hora de Lima). Cópiala tal cual al informe y aplícala. Aleks está fuera unas seis horas.
>
> 0. El guion de los manifiestos: opción (b), la forma que propone la guardia (rutas literales de ficheros por argumento), declarada en el informe. La regla del consultor del 2026-10-21 permite seguir la forma que la propia guardia propone, declarándolo; y lo que pedía el encargo, que el guion lo revise alguien que no lo escribió, queda hecho: el consultor ha leído manifiesto_f17.py entero (sha256 87665b0e…d023, el pegado en la PARADA). Revisión: mide bytes, sha256, filas y fin de línea sin imprimir contenido; usa leer_control, control_cuadra, control_cuadra_con_registro, sufijo_de y validar_manifiesto del lector de main; exige un solo control; escribe fuera del repo. Aprobado con estos cuatro cambios, y ninguno más:
>    a) Cada fichero de ticks y de M1 tiene que llamarse F17_<mes>-…, con <mes> el del argumento; y las filas desde y hasta del control tienen que caer dentro de ese mes. Si no, PARA con código 2 y no escribe nada.
>    b) Un fichero vacío (0 bytes) es PARA con código 2, no una fila con filas = -1.
>    c) Si cuadra es False o validar_manifiesto devuelve algún problema, imprime el motivo, sale con código 2 y NO escribe el YAML.
>    d) Al recibir los ficheros por argumento se pierde la comprobación de que en la carpeta no hay nada más. Se repone así: el guion recibe además el número de ficheros esperado y se niega si no coincide con los argumentos; y tú, antes de lanzarlo, listas la carpeta del mes por nombres y apuntas en el informe que el recuento del listado, el de los argumentos y el de la tabla de F2 son el mismo (enero 43, abril 45, julio 47, agosto 43).
>    Apunta en el informe el sha256 del guion final y pégalo entero en un anexo del informe, para que el revisor y el consultor lo vean.
> 1. Después, como proponías: revisas cada YAML, lo vuelves a validar con el guion de la fase 0, lo copias a data/manifests/f17/ y haces el commit propio con su make check. Antes de commitear, comprueba a mano en un mes (abril) tres ficheros elegidos por posición (el primero, el del medio y el último de la lista): que el sha256 y los bytes del manifiesto son los que da sha256sum y el tamaño del fichero. Los manifiestos son inmutables tras el commit.
> 2. Si la guardia niega también la forma con rutas literales, entonces sí es PARADA y esperas a Aleks: no pruebes una tercera forma.
> 3. Para la fila de ERRORES-RECURRENTES del cierre: el encargo mandaba PARADA con Aleks lanzando el guion, sin prever que la guardia propondría una forma que la sesión puede seguir sola.

## F4 · Congelar, con la respuesta a la PARADA 2 aplicada (2026-12-04)

**0 · El guion, con los cuatro cambios y ninguno más.** Además de recibir los ficheros por argumento
(la opción (b)), `manifiesto_f17.py` lleva: (a) un fichero de ticks o de M1 cuyo nombre no es del
mes del argumento, o un control con `desde` o `hasta` fuera de ese mes, para con código 2; (b) un
fichero de 0 bytes para con código 2; (c) `cuadra` False o un problema de `validar_manifiesto` para
con código 2 antes de escribir; (d) recibe el número de ficheros esperado y para si no coincide con
los argumentos. Todas las paradas pasan por una función `para`, que imprime el motivo y sale con
código 2 sin escribir; la línea final del resumen dice «ESQUEMA: OK» porque solo se llega a ella sin
problemas. **sha256 del guion final: `8bffd9587fd3052af007988b746e9021bc6536b132446334916bc686f3f8f89f`**;
el guion entero y sus dos cabeceras, en el anexo
`docs/validation/anexos/F17-CORRIDA-HISTORIAL/manifiesto_f17.md`.

**(d) · Los tres recuentos**, tomados entre las 09:17 y las 09:27 (sin hora exacta), justo antes de lanzarlo (`ls -A
data/f17/<mes> | wc -l`; los nombres, los de F2), los argumentos de cada comando y la tabla de F2:

| Mes | Listado | Argumentos | Tabla de F2 |
|---|---|---|---|
| 2026-01 | 43 | 43 | 43 |
| 2026-04 | 45 | 45 | 45 |
| 2026-07 | 47 | 47 | 47 |
| 2026-08 | 43 | 43 | 43 |

**La guardia lo dejó correr** con cada fichero escrito literal en el comando (la forma que ella
propuso; regla del consultor del 2026-10-21, declarada aquí):

    uv run python <carpeta de trabajo>/manifiesto_f17.py <AAAA-MM> <carpeta de trabajo>/cabecera_f17.txt 958ffec35791da1c2c578f9c4bed4f4e14c94eb3 <carpeta de trabajo>/m_<AAAA-MM>.yaml <n> data/f17/<AAAA-MM>/F17_… (los n ficheros, uno a uno)

(en abril, con `cabecera_f17_abril.txt`). El commit del `.mq5` es el último que tocó
`tools/mql5/ExportarTicksFTMO.mq5` (`git log -- tools/mql5/ExportarTicksFTMO.mq5`: `958ffec3`, del
2026-11-26); su sha256 (`eb9ccdb9…6c`) es el del log de compilación de F1.

| Mes | `dataset_id` | Ticks | M1 | Control | Fin de línea | `pedidos` / `con_ticks` | `cuadra` | Esquema |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | `f17-historial-2026-01-7540fa98` | 21 | 21 | 1 | CRLF | 31 / 21 | True (120 = 120) | OK |
| 2026-04 | `f17-historial-2026-04-8f1cff53` | 22 | 22 | 1 | CRLF | 30 / 22 | True (120 = 120) | OK |
| 2026-07 | `f17-historial-2026-07-81de72dd` | 23 | 23 | 1 | CRLF | 31 / 23 | True (120 = 120) | OK |
| 2026-08 | `f17-historial-2026-08-a0430266` | 21 | 21 | 1 | CRLF | 31 / 21 | True (120 = 120) | OK |

**1 · Revisados, vueltos a validar y comprobados a mano.**

- La sesión leyó cada YAML: los `sin_ticks` son los fines de semana de cada mes y, en enero, el día
  1; `primer_tick_msc_servidor` y `primera_m1_servidor_s` son las filas del control; las `filas` de
  ticks y de M1 de los días mirados son los recuentos `dia_*_ticks` y `dia_*_m1` del control (en
  abril, por ejemplo, el 1, el 8 y el 30 de ticks y el 6 de M1); `script` y `cuenta`, los de F1 y del
  control; ningún número de cuenta.
- `validar_f17.py` (el de la fase 0) sobre cada uno con su control: «ESQUEMA: OK», desfase del CSV
  120 y del registro 120, `cuadra` escrito True e igual al calculado, y `time_trade_server_s`,
  `time_gmt_s` y `desfase_servidor_gmt_min` iguales a los del control, en los cuatro.
- **A mano, en abril, tres ficheros por su posición en la lista de 45** (el primero, el 23.º y el
  último), con `sha256sum` y `stat -c %s`:

| Posición | Fichero | sha256 (`sha256sum`) | Bytes (`stat`) | El manifiesto |
|---|---|---|---|---|
| 1.ª | `F17_2026-04-01_m1.csv` | `aaa984fb…6d79` | 73.270 | igual |
| 23.ª | `F17_2026-04-16_m1.csv` | `a62390b1…2510` | 72.999 | igual |
| 45.ª | `F17_control_20261204_154318.csv` | `623bde54…00b3` | 7.267 | igual |

Después se copiaron los cuatro a `data/manifests/f17/<dataset_id>.yaml`. Son inmutables tras el commit.

## Decisión adelantada del consultor para la PARADA FINAL (fechada por el consultor el 2026-12-04, 09:20, hora de Lima)

Pegada por Aleks. Copiada tal cual (también al final del encargo), aquí, en la sección de la PARADA
final, como pide. La hora es la que escribe el consultor; llegó a la sesión después de la respuesta a
la PARADA 2 y antes de las 09:45 del reloj de la máquina, antes de F5: no se había leído ningún tick
ni ninguna vela.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> DECISIÓN ADELANTADA DEL CONSULTOR PARA LA PARADA FINAL de trabajo/f17-corrida-historial (2026-12-04, 09:20, hora de Lima; escrita antes de F5, sin haber visto ningún tick, ninguna vela ni ningún punto del criterio). Cópiala tal cual al informe, en la sección de la PARADA final. Aleks estará fuera unas seis horas: con esto la rama no espera al consultor si todo sale limpio.
>
> 1. La regla del puente se aplica A LA LETRA y POR MES, y la aplicas tú, de forma mecánica: para cada mes que CUBRA, con la diferencia mediana que da el lector para ese mes, la regla de docs/plan/F17-HISTORIAL.yaml (solo_si_cubre.diferencia_mediana.lectura): si la diferencia es negativa, vale la fila spread_menos_1 o spread_menos_2 de docs/plan/PUENTE-TECHO.yaml cuyo número sea el mayor que no pase de su valor absoluto; si no es negativa, ninguna. Una tabla, un mes por fila: la diferencia, la fila que da la regla (o «ninguna») y los días sobre los que sale (julio y abril salen de menos días de Dukascopy: dilo en la fila).
>    No se junta nada: ni media, ni mediana, ni «lo más frecuente» entre meses. ADR-0099 §5 habla de una sola diferencia y no dice cómo se combinan los meses; cómo se combinan, si hace falta, lo decide el ADR de Aleks que resuelva la salida C, declarando lo visto. Es diagnóstico: ninguna cifra cambia un valor.
> 2. El grabador sigue corriendo. Qué se le pide y cómo se compara su spread con el de Dukascopy se decide en su propia rama, con este informe delante. Esta rama no lo decide.
> 3. Si F4, F5 y F6 salen sin ninguna de las PARADAS del encargo, NO esperes al consultor: escribe la sección de la PARADA final con lo que el encargo pide (la tabla de F5, la del punto 1, «Lo visto», las desviaciones y «Para la orden de cierre» con sus bytes), y sigue con «Después de la respuesta»: push como fix/f17-corrida-historial, la CI de Linux, el revisor con su alcance, y la entrega. Termina con «Rama lista para revisión, NO cerrada.» y no cierres.
> 4. Siguen siendo PARADA, y ahí sí esperas: que el lector salga con error o con traza; que el control de un mes no cuadre con el registro; que una salida lleve un precio o la fecha de un día que no es de construcción; que un manifiesto no valide; y cualquier negativa de la guardia o del clasificador que no proponga la forma alternativa. Que un mes salga NO CUBRE no es PARADA: es un resultado, se apunta y se sigue.
> 5. El uso del plan al entregar queda «pendiente de Aleks»; lo apunta él al volver. El de la apertura fue 64 % semanal a las 22:18 del 2026-12-03; a las 09:16 del 2026-12-04, con la exportación hecha, 71 %.
> 6. Para «Para la orden de cierre», además de lo ya apuntado: la desviación del orden de los meses, el intento rechazado de las 08:49 (el exportador se negó sin pedir nada), las dos precisiones del consultor a la regla de relanzamiento con sus errores, y esta decisión adelantada.

La sección de la PARADA final, con lo que pide el punto 3, se escribe después de F5 y F6.

## Para la orden de cierre

- **Technical Debt (0.f de la respuesta a la PARADA 1)**: `ExportarTicksFTMO.mq5` llama a
  `CopyRates` una sola vez, sin reintento, y no guarda en el control ni el código de error ni
  `TERMINAL_MAXBARS`; y el runbook `docs/runbooks/F17-HISTORIAL.md` no avisa del ajuste «Max bars in
  chart». No se arregla en esta rama.
- **Fila de `docs/runbooks/ERRORES-RECURRENTES.md` (precisión del consultor del 2026-12-04, 09:10)**:
  error del consultor: escribió una regla de relanzamiento sobre «laborables» sin copiar la definición
  de días ya pre-registrada en `docs/plan/F17-HISTORIAL.yaml` (`dias.regla`). Lección: una regla
  nueva sobre una pieza con criterio pre-registrado usa las definiciones de ese criterio, no otras
  parecidas.
- **Fila de `docs/runbooks/ERRORES-RECURRENTES.md` (respuesta del consultor a la PARADA 2, punto 3)**:
  el encargo mandaba PARADA con Aleks lanzando el guion de los manifiestos, sin prever que la guardia
  propondría una forma (rutas literales por argumento) que la sesión puede seguir sola.
- **Desviaciones** (decisión adelantada, punto 6): el orden de los meses (abril primero, porque la
  ventana de entradas traía sus fechas; aceptado en la respuesta a la PARADA 1, punto 1); el
  lanzamiento de enero de las 08:49:41, rechazado por el propio exportador antes de pedir nada
  (`RangoDeConstruccion`), sin ningún fichero; y el guion de los manifiestos, que siguió la forma de
  la guardia en vez de pararse (respuesta a la PARADA 2).
- **Los errores del consultor de hoy** (decisión adelantada, punto 6, «las dos precisiones del
  consultor a la regla de relanzamiento con sus errores»): la regla de 0.d, escrita sobre
  «laborables» y precisada a las 09:10 a «los días que cuenta el criterio»; y el encargo, que mandaba
  PARADA para el guion de los manifiestos sin prever la forma de la guardia (PARADA 2, punto 3). La
  sesión solo encuentra una precisión escrita a la regla de relanzamiento (la de las 09:10); si el
  consultor cuenta otra, no está en el repo.
- **La decisión adelantada del consultor para la PARADA final** (copiada arriba): la rama no esperó
  al consultor tras F6 si no saltó ninguna de sus PARADAS.

## Estado

EN CURSO: F4 hecha (la respuesta a la PARADA 2 aplicada: los cuatro manifiestos congelados en
`data/manifests/f17/`, validados y comprobados a mano). Sigue F5 (leer), con la fila de la lectura ya
escrita; después F6 y la PARADA final según la decisión adelantada del consultor. Ningún tick ni
ninguna vela de FTMO leídos hasta aquí.
