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

## Estado

EN CURSO: respuesta del consultor a la PARADA 1 copiada; la rama espera a Aleks para los pasos 0.a a 0.c
(el valor de «Max bars in chart», el reinicio, apartar el intento 1 y relanzar abril).
