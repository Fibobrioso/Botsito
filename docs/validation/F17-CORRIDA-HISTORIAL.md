# F17-CORRIDA-HISTORIAL · la primera corrida del historial de F17 en una prueba gratuita de FTMO

> PLANTILLA: informe de la rama `trabajo/f17-corrida-historial`. Estado: lista para revisión, NO
> cerrada (el estado, también al final). La base, la fase 0 (0.0) con su evidencia, el auditor, cada fase con lo medido, el uso
> del plan, las desviaciones, «Lo visto», «Para la orden de cierre» y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/f17-corrida-historial`, abierta el 2026-12-03 desde `main` en e18477df (el commit de
estado sobre el merge 58c29738 del tag `stable/F39z-xdist-make-check`). Encargo:
`docs/encargos/trabajo-f17-corrida-historial.md`. Tramo: R4 (R4.7 de `docs/plan/HOJA-DE-RUTA.md`, que
depende de F17, A.5). Riesgo: alto (abierta en medio y subida a alto en el commit de la fase 0,
«El encargo frente al repo»; corregido aquí tras el revisor, hallazgo a1). Tag previsto al cerrar:
F40a (no se crea en esta rama).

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

     > **Corrección (2026-12-04, tras el revisor, hallazgo b1).** La frase «No es la PARADA del
     > encargo» lee mal el encargo: «La guardia niega un guion NUEVO del scratchpad (el de validar los
     > manifiestos): PARADA corta con el guion pegado» (encargo, PARADAS) no tiene la salvedad de la
     > forma que propone la guardia; esa salvedad la tiene solo «cualquier otra negativa». Con el
     > encargo a la letra, esta negativa de la fase 0 era PARADA y no la hubo: se siguió la forma de la
     > guardia, como en la regla del 2026-10-21. En F4 la sesión leyó la misma cláusula al revés (y
     > paró: PARADA 2). La respuesta a la PARADA 2 (punto 0) avala seguir la forma de la guardia para
     > el guion de los manifiestos, pero llegó después. Va entre las desviaciones.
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
   y `hasta`, un día de octubre de 2026 (mes reservado: su fecha no se copia aquí; corregido tras el
   revisor, hallazgo x2).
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
  (`knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml`:48-52, «1st January: Closed», desde la
  tarde del último día del año anterior hasta las 17:05 del 1 en Nueva York, que en el reloj del
  servidor, siete horas por delante en invierno, son el final de ese último día y las 00:05 del 2; el
  día de antes es de un mes reservado y su fecha no se escribe: corregido tras el revisor, hallazgo x1);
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

**Comprobado a las 10:14** (`ls -A` de `MQL5\Files`, solo nombres; ninguno se abrió):
`F17G_2026-12-04_16.csv`, la hora de las 16 del servidor, entera; `F17G_2026-12-04_17.part`, la hora
en curso; y `F17G_control_20261204_161358.csv`, el control del arranque (16:13:58 del servidor, 09:13:58
en Lima). El grabador graba.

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

Antes de F5 llegó la **decisión adelantada del consultor para la PARADA final**: va copiada tal cual
dentro de la sección de la PARADA final, como pide (movida allí tras el revisor, hallazgo b4).

## F5 · Leer (2026-12-04, de las 10:14 a las 10:17)

Después del commit de los manifiestos (`3c426093`) y con la fila de la lectura escrita a las 09:45,
la sesión lanzó el lector (código de `main`; la guardia lo deja, 0.0.4 b) un mes cada vez, con la
salida en la carpeta de trabajo:

    uv run python scripts/leer_historial_f17.py data/f17/<AAAA-MM> --salida <carpeta de trabajo>/lector_<AAAA-MM>.txt

Los cuatro salieron sin error ni traza. **Antes de estadiarlas**, cada salida se comprobó sin precios
(Grep de `\b[01]\.\d{3,}`, la forma de un precio de EURUSD: 0 en las cuatro) y sin la fecha de ningún
día que no sea de construcción (Grep de los meses 02, 03, 05, 06 y 09 a 12 y de 2025 en forma de día:
0; y la lista, con Python, de todas las fechas de día de cada salida: solo los fines de semana de su
mes y, en enero, el día 1). Copiadas tal cual a
`docs/validation/anexos/F17-CORRIDA-HISTORIAL/leer_historial_f17_<AAAA-MM>.txt` (LF; sha256
`521ea2e0…`, `54a4d674…`, `10e02d7d…` y `337bdf89…`).

**La línea del control, igual en los cuatro:** «RELOJ: servidor = UTC + 120 min + verano de
America/New_York (broker_offset_base y broker_dst del registro)» y «CONTROL: desfase servidor-GMT del
CSV 120 min; el registro da 120 min: cuadra». **Días sin ticks o con error al pedirlos**, todos con
`error` 0: enero 10 (los 9 de fin de semana y el 1), abril 8, julio 8, agosto 10 (los de fin de
semana).

Los mínimos del yaml (`docs/plan/F17-HISTORIAL.yaml`, `cubre_si`): (a) 0.99; (b) como mucho 3
huecos de más de 5 minutos en el mes y ninguno de más de 30; (c) 0.99, con 2 puntos de tolerancia;
(d1) 0.95 de horas con al menos 3 valores de spread distintos; (d2) la mediana de ticks por minuto
de FTMO, al menos 0.5 de la de Dukascopy en los mismos minutos.

**Enero de 2026**: 21 días, 10.080 minutos de ventana.

| Punto | El lector | Mínimo del yaml | Cumple |
|---|---|---|---|
| (a) minutos con tick | 10080/10080 (100.00 %) | 0.99 | sí |
| (b) huecos de más de 5 min | 0; el mayor, 0 min | ≤ 3, ninguno > 30 | sí |
| (c) M1 que cuadran | 10080/10080 (100.00 %) | 0.99 | sí |
| (d1) horas con spread variable | 168/168 (100.00 %) | 0.95 | sí |
| (d2) mediana de ticks por minuto, sobre 9780 minutos de horas que Dukascopy tiene | FTMO 51, Dukascopy 47 | FTMO ≥ 0.5 × Dukascopy | sí |
| **Veredicto** | **CUBRE** | | |

Descartadas sin usar: ninguna. Diferencia mediana del spread (FTMO − Dukascopy, por día-hora):
**-2 puntos**; la de las medianas globales, sin uso: -2 puntos.

**Abril de 2026**: 22 días, 10.560 minutos de ventana.

| Punto | El lector | Mínimo del yaml | Cumple |
|---|---|---|---|
| (a) minutos con tick | 10560/10560 (100.00 %) | 0.99 | sí |
| (b) huecos de más de 5 min | 0; el mayor, 0 min | ≤ 3, ninguno > 30 | sí |
| (c) M1 que cuadran | 10560/10560 (100.00 %) | 0.99 | sí |
| (d1) horas con spread variable | 176/176 (100.00 %) | 0.95 | sí |
| (d2) mediana de ticks por minuto, sobre 9720 minutos de horas que Dukascopy tiene | FTMO 71, Dukascopy 53 | FTMO ≥ 0.5 × Dukascopy | sí |
| **Veredicto** | **CUBRE** | | |

Descartadas sin usar: 175 filas de M1 y 5.113 de ticks de 2026-03 (por mes vecino, sin fechas de
día; declaradas en su fila de HOLDOUT). Diferencia mediana del spread: **0 puntos**; la de las
medianas globales, sin uso: -1 puntos.

**Julio de 2026**: 23 días, 11.040 minutos de ventana.

| Punto | El lector | Mínimo del yaml | Cumple |
|---|---|---|---|
| (a) minutos con tick | 11040/11040 (100.00 %) | 0.99 | sí |
| (b) huecos de más de 5 min | 0; el mayor, 0 min | ≤ 3, ninguno > 30 | sí |
| (c) M1 que cuadran | 11040/11040 (100.00 %) | 0.99 | sí |
| (d1) horas con spread variable | 184/184 (100.00 %) | 0.95 | sí |
| (d2) mediana de ticks por minuto, sobre 6060 minutos de horas que Dukascopy tiene | FTMO 68, Dukascopy 42 | FTMO ≥ 0.5 × Dukascopy | sí |
| **Veredicto** | **CUBRE** | | |

Descartadas sin usar: 161 filas de M1 y 2.801 de ticks de 2026-06. Diferencia mediana del spread:
**-2 puntos**; la de las medianas globales, sin uso: -2 puntos.

**Agosto de 2026**: 21 días, 10.080 minutos de ventana.

| Punto | El lector | Mínimo del yaml | Cumple |
|---|---|---|---|
| (a) minutos con tick | 10080/10080 (100.00 %) | 0.99 | sí |
| (b) huecos de más de 5 min | 0; el mayor, 0 min | ≤ 3, ninguno > 30 | sí |
| (c) M1 que cuadran | 10080/10080 (100.00 %) | 0.99 | sí |
| (d1) horas con spread variable | 168/168 (100.00 %) | 0.95 | sí |
| (d2) mediana de ticks por minuto, sobre 9900 minutos de horas que Dukascopy tiene | FTMO 67, Dukascopy 33 | FTMO ≥ 0.5 × Dukascopy | sí |
| **Veredicto** | **CUBRE** | | |

Descartadas sin usar: ninguna. Diferencia mediana del spread: **-2 puntos**; la de las medianas
globales, sin uso: -2 puntos.

**El spread de FTMO por hora nominal de la ventana**, en puntos, como lo da el lector para los meses
que cubren (n ticks, p50, p90, p99 y máximo; percentiles de `scripts/ticks_spread.py`):

| Hora | Enero: n · p50 · p90 · p99 · máx | Abril | Julio | Agosto |
|---|---|---|---|---|
| 07:00 | 53310 · 1 · 4 · 5 · 7 | 61392 · 3 · 5 · 6 · 10 | 69750 · 1 · 4 · 5 · 7 | 53914 · 1 · 4 · 5 · 7 |
| 08:00 | 78471 · 1 · 3 · 3 · 15 | 100978 · 2 · 4 · 5 · 7 | 101100 · 1 · 2 · 3 · 5 | 87450 · 1 · 2 · 3 · 6 |
| 09:00 | 89073 · 1 · 3 · 3 · 26 | 114293 · 2 · 4 · 5 · 38 | 107726 · 1 · 2 · 3 · 6 | 95589 · 1 · 2 · 3 · 7 |
| 10:00 | 76249 · 1 · 3 · 3 · 7 | 114219 · 2 · 4 · 5 · 26 | 109393 · 1 · 2 · 3 · 7 | 97518 · 1 · 2 · 3 · 9 |
| 11:00 | 68936 · 1 · 3 · 3 · 16 | 99938 · 2 · 4 · 5 · 37 | 92697 · 1 · 2 · 3 · 26 | 87311 · 1 · 2 · 3 · 6 |
| 12:00 | 63258 · 1 · 3 · 3 · 14 | 97553 · 2 · 4 · 5 · 21 | 84139 · 1 · 2 · 3 · 8 | 79746 · 1 · 2 · 3 · 10 |
| 13:00 | 65323 · 1 · 2 · 3 · 9 | 111298 · 2 · 4 · 4 · 8 | 97731 · 1 · 2 · 3 · 6 | 95027 · 1 · 2 · 3 · 7 |
| 14:00 | 93495 · 1 · 3 · 7 · 66 | 144731 · 2 · 4 · 6 · 118 | 126904 · 1 · 2 · 3 · 93 | 133960 · 1 · 2 · 3 · 62 |

Copiado de las salidas, sin promediar meses ni interpretar.

## F6 · Lo visto

Al estilo de ADR-0098 §5 y ADR-0099 §8: cada cifra de FTMO que esta rama ha puesto a la vista, para
que el ADR de Aleks que resuelva la salida C la declare (ADR-0070, punto 4). **Ninguna se usa aquí
para cambiar nada.** Todas son de los cuatro meses de construcción; ninguna es un precio.

1. **De los controles del exportador** (F4b), antes de congelar: de cada uno de los cinco controles
   (abril intento 1, apartado; abril relanzado; enero; julio; agosto), los relojes
   (`time_trade_server_s`, `time_gmt_s`, `time_local_s`, los dos desfases), `primera_m1_servidor_s`
   y `primera_m1_terminal_s`, y por día los recuentos de ticks y de M1, el error, los intentos y los
   instantes del primer y del último tick; en el informe, los rangos de ticks y de M1 por día de
   cada mes (F2) y las fechas de la primera M1 (0.e). Del intento 1 de abril, la M1 en -1 los 30
   días (lo único en que se apoyó la PARADA 1). Del control de enero, 0 ticks y M1 0 el día 1,
   error 0: lo visto al precisar la regla de 0.d (precisión del consultor de las 09:10).
2. **De los manifiestos** (F4): por fichero, bytes, sha256 y filas (las de ticks y M1 son los
   recuentos del control).
3. **Del lector** (F5), por mes: los cuatro veredictos (CUBRE los cuatro); los puntos (a), (b),
   (c), (d1) y (d2) con sus fracciones y las medianas de ticks por minuto de FTMO y de Dukascopy; la
   diferencia mediana del spread (enero -2, abril 0, julio -2, agosto -2) y la de las medianas
   globales (-2, -1, -2, -2); el spread por hora nominal (n, p50, p90, p99 y máximo, la tabla de
   F5); y el recuento de filas descartadas por mes vecino.
4. **Del grabador**: nada más que los nombres de sus ficheros (F3).
5. **Duraciones** de cada exportación (F2).

## PARADA FINAL (2026-12-04), escrita sin esperar al consultor

### La decisión adelantada del consultor para la PARADA final (fechada por el consultor el 2026-12-04, 09:20, hora de Lima)

Pegada por Aleks. Copiada tal cual (también al final del encargo), aquí, en la sección de la PARADA
final, como pide. La hora es la que escribe el consultor; llegó a la sesión después de la respuesta a
la PARADA 2 y antes de las 09:45 del reloj de la máquina, antes de F5: no se había leído ningún tick
ni ninguna vela. (Hasta el revisor estuvo en una sección propia antes de F5; hallazgo b4.)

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

### Lo que pide, escrito

Por el punto 3 de su decisión adelantada: F4, F5 y F6 salieron sin ninguna de sus PARADAS (el lector
sin error ni traza; los cuatro controles cuadran con el registro; ninguna salida lleva un precio ni
la fecha de un día que no sea de construcción; los cuatro manifiestos validan; la guardia dejó correr
el guion de los manifiestos con la forma que ella propuso y no negó nada más). La rama sigue con
«Después de la respuesta».

**La tabla de F5**, resumida (el detalle, arriba):

| Mes | Días | (a) | (b) | (c) | (d1) | (d2) FTMO / Dukascopy | Veredicto |
|---|---|---|---|---|---|---|---|
| 2026-01 | 21 | 100.00 % | 0 huecos | 100.00 % | 100.00 % | 51 / 47 | CUBRE |
| 2026-04 | 22 | 100.00 % | 0 huecos | 100.00 % | 100.00 % | 71 / 53 | CUBRE |
| 2026-07 | 23 | 100.00 % | 0 huecos | 100.00 % | 100.00 % | 68 / 42 | CUBRE |
| 2026-08 | 21 | 100.00 % | 0 huecos | 100.00 % | 100.00 % | 67 / 33 | CUBRE |

**La regla del puente, a la letra y por mes** (punto 1 de la decisión adelantada): para cada mes que
cubre, la diferencia mediana que da el lector y la regla de `docs/plan/F17-HISTORIAL.yaml`
(`solo_si_cubre.diferencia_mediana.lectura`): si es negativa, la fila `spread_menos_1` o
`spread_menos_2` de `docs/plan/PUENTE-TECHO.yaml` (`spread_menos_puntos: [1, 2]`) cuyo número sea el
mayor que no pase de su valor absoluto; si no es negativa, ninguna. Mecánica, sin juntar meses.

| Mes | Diferencia mediana (puntos) | Fila que da la regla | Sobre qué días sale |
|---|---|---|---|
| 2026-01 | -2 | `spread_menos_2` (\|-2\| = 2; el mayor de {1, 2} que no pasa de 2) | los 21 días del criterio, y Dukascopy los tiene los 21 (`seleccion.dias` de `eurusd-ticks-2026-01-1ce59681`, con 5 horas perdidas); (d2), sobre 9.780 de los 10.080 minutos |
| 2026-04 | 0 | ninguna (no es negativa) | **de menos días de Dukascopy**: de los 22 días del criterio, Dukascopy tiene 21 (le falta el 30; 7 horas perdidas; `eurusd-ticks-2026-04-1d189bdd`); (d2), sobre 9.720 de los 10.560 minutos |
| 2026-07 | -2 | `spread_menos_2` | **de menos días de Dukascopy**: de los 23 días del criterio, Dukascopy tiene 13, del 1 al 17 (3 horas perdidas; `eurusd-ticks-2026-07-6e7dc7cd`); (d2), sobre 6.060 de los 11.040 minutos |
| 2026-08 | -2 | `spread_menos_2` | los 21 días del criterio, y Dukascopy los tiene los 21 (3 horas perdidas; `eurusd-ticks-2026-08-75bd3a08`); (d2), sobre 9.900 de los 10.080 minutos |

La diferencia sale de los pares día-hora de la ventana con ticks de las dos fuentes; el lector no
imprime cuántos pares son, así que la columna da los días que Dukascopy tiene en su manifiesto y los
minutos de (d2), que es el conjunto más cercano que el lector sí imprime. **No se junta nada entre
meses**: cómo se combinan, si hace falta, lo decide el ADR de Aleks que resuelva la salida C,
declarando lo visto. Es diagnóstico: ninguna cifra cambia un valor.

**El grabador** sigue corriendo (punto 2); qué se le pide se decide en su propia rama.

**«Lo visto»**: la sección F6, arriba. **Las desviaciones** y **«Para la orden de cierre» con sus
bytes**: la sección «Para la orden de cierre».

## Exposiciones de F2 a F5

Todas en `docs/validation/HOLDOUT-EXPOSICIONES.md`, el mismo día y cada una antes de lo que declara,
salvo dos: la de los descartes, que solo existe después de leer y lo dice; y **la del control del
intento 1 de abril, escrita a las 23:59 del 2026-12-03, dos minutos después de leerlo** (ADR-0021 §4,
el mismo día, se cumple; «antes de leer» no: corregido tras el revisor, hallazgo x3, y entre las
desviaciones):

| Fecha | Qué | Fila escrita | Partición |
|---|---|---|---|
| 2026-12-03 | el control del intento 1 de abril | 23:59, tras leerlo a las 23:57 | ninguna |
| 2026-12-04 | los `make check` del día (el M1 de marzo y de junio para calentar, por recuento) | 2026-12-03, 23:27 | marzo y junio, por recuento |
| 2026-12-04 | el control de abril relanzado | 08:46, antes de abrirlo | ninguna |
| 2026-12-04 | el control de enero (y el lanzamiento rechazado, que no expone nada) | 09:02, antes de abrirlo | ninguna |
| 2026-12-04 | el control de julio | 09:08, antes de abrirlo | ninguna |
| 2026-12-04 | el control de agosto | 09:11, antes de abrirlo | ninguna |
| 2026-12-04 | la lectura de F5 (ticks y M1 de FTMO y ticks de Dukascopy de los cuatro meses) | 09:45, antes de leer | ninguna |
| 2026-12-04 | lo que la lectura descartó sin usar, por recuento | 10:17, después de leer | marzo y junio: solo el instante de las filas de borde, para descartarlas |

`casos_reservados(repo)`, contado por mes en la fase 0 y otra vez el 2026-12-04 a las 09:14: 0 de 34
en cada mes de construcción. `PROJECT_STATE.md` en la rama: 23.899 bytes (tope 25.000 de
`tests/unit/test_project_state.py`; `main`, 23.774).

## El encargo, punto por punto

| # | Requisito (encargo y respuestas del consultor) | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`, el encargo copiado tal cual; tramo R4 (R4.7); el tag F40a no se crea | Hecho | `c0b0516b`; `contrato.yaml` (`tramo: R4`); ningún tag |
| 2 | La base, comprobada con git; PARADA si no cuadra | Hecho | «La base, comprobada al abrir» |
| 3 | No cambian `src/`, `tests/`, `scripts/`, `tools/`, `mql5/`, `knowledge/`, `.claude/`, `.github/`, `CLAUDE.md`, el `Makefile` ni `docs/plan/`; `F17-HISTORIAL.yaml` no se edita; ningún parámetro; sin ADR | Hecho | `git diff --stat main...HEAD`: 17 ficheros en `0b0f08c8` (decía 13, contados antes de los cuatro anexos del lector; corregido tras el revisor, hallazgo a2), ninguno de esas rutas (informe, encargo, contrato, `PROJECT_STATE.md`, `HISTORIA.md`, `HOLDOUT-EXPOSICIONES.md`, los anexos y `data/manifests/f17/`) |
| 4 | El contrato deja caber `data/manifests/f17/` y los anexos | Hecho | `contrato.yaml`, `rutas_permitidas`; `contrato_rama.py` en verde |
| 5 | MedirOrdenesFTMO no se instala ni se lanza; ninguna orden | Hecho | F1 instaló solo el exportador y el grabador |
| 6 | El grabador no se lee: `F17G_*` ni se copian ni se abren | Hecho | F3: solo sus nombres, con `ls -A` |
| 7 | La regla del puente no la aplica la sesión | Hecho de otra forma | La decisión adelantada (punto 1) la mandó aplicar a la sesión, a la letra, por mes y sin juntar meses: «PARADA FINAL» |
| 8 | Festivos, R6a.8 y la corrida del EA, fuera | Hecho | nada de eso en el diff |
| 9 | No se arregla el lector ni el exportador; si fallan, PARADA | Hecho | PARADA 1 (la M1 en -1); 0.f, deuda para la orden de cierre |
| 10 | PARADAS del encargo | Hecho | PARADA 1 (exportador: M1 -1) y PARADA 2 (la guardia y el guion de los manifiestos), cada una con su respuesta copiada tal cual |
| 11 | 0.0: las doce afirmaciones medidas; la guardia, por JSON | Hecho | «0.0 · Afirmaciones del consultor»: 6 CIERTAS, 5 con MATIZ, la 4 medida forma a forma, 0 FALSAS |
| 12 | El auditor; la fila de HOLDOUT antes del primer `make check`; la fase 0 en su commit | Hecho | «El encargo frente al repo»; fila del 2026-12-03, 22:20; `ed720386` |
| 13 | Quién hace qué: los pasos de Aleks, copiados del runbook; los «!» en mensajes aparte | Hecho | ningún «!» hizo falta: la guardia dejó (a), (b) y (c) de 0.0.4 |
| 14 | El uso del plan, al abrir y al entregar, con la hora | Parcial | al abrir, 64 % a las 22:18; a las 09:16, 71 %; al entregar, «pendiente de Aleks» (decisión adelantada, punto 5) |
| 15 | F1: instalar; logs con «0 errors, 0 warnings» y el sha256 de la fuente; commit propio | Hecho | F1; `c329d4dc` |
| 16 | F2: los cuatro meses, uno cada vez, copiados con su control; la duración de cada uno | Hecho de otra forma | abril primero (desviación aceptada); abril relanzado por 0.c; un lanzamiento de enero rechazado por el exportador; las duraciones, en F2 |
| 17 | F3: el grabador tras el último mes; la hora de arranque y el primer `F17G_*.csv` entero, por el nombre | Hecho | F3: 09:14; `F17G_2026-12-04_16.csv` a las 10:14 |
| 18 | F4a: la fila de HOLDOUT antes de leer; los descartes en una fila nueva el mismo día | Hecho | filas de las 09:45 y de las 10:17 |
| 19 | F4b: cada control se abre antes de congelar; `desde` y `hasta`, los del mes | Hecho, con una excepción | F2 y 0.c: cuatro controles, cada uno después de escribir su fila; el del intento 1 de abril, leído a las 23:57 del 2026-12-03 y declarado a las 23:59, el mismo día pero después (hallazgo x3 del revisor; entre las desviaciones) |
| 20 | F4c: relanzar una vez si algún `dia_*_error` ≠ 0 | Hecho | ningún error en ningún mes: no hizo falta |
| 21 | F4d: un manifiesto por mes, validado, `cuadra` calculado; commit propio | Hecho de otra forma | preparados por el guion revisado (PARADA 2) y no a mano; `3c426093` |
| 22 | F5: el lector por mes; sin precios ni fechas que no sean de construcción; las tablas, la línea del control, los descartes, los spreads y la diferencia | Hecho | F5; las cuatro salidas en los anexos |
| 23 | F6: «Lo visto» | Hecho | F6 |
| 24 | PARADA final con la tabla de F5, «Lo visto», las desviaciones y las propuestas con sus bytes | Hecho de otra forma | escrita sin esperar al consultor (decisión adelantada, punto 3); las propuestas, en «Para la orden de cierre» |
| 25 | Después: push como `fix/`, la CI de Linux, el revisor con su alcance y su informe pegado | Hecho | «La CI de Linux» (run 47368862097, solo el fallo aceptado), «Informe del revisor» y «Lo que se hizo con los hallazgos del revisor», más abajo; el run del último commit, en el mensaje de entrega |
| 26 | Cada día con `make check`, su fila de HOLDOUT que nombre la rama | Hecho | filas del 2026-12-03 y del 2026-12-04 |
| 27 | Respuesta a la PARADA 1: 0.a a 0.f, el orden y el grabador | Hecho | «La respuesta a la PARADA 1, aplicada punto por punto»; 0.f en «Para la orden de cierre» |
| 28 | Precisión de 0.d: los días del criterio, aplicada con el calendario del repo | Hecho | la tabla de esa sección, los cuatro meses |
| 29 | Respuesta a la PARADA 2: (b) con los cuatro cambios, los tres recuentos, el sha256 final y el anexo; revisar, revalidar y comprobar a mano tres ficheros de abril; sin tercera forma | Hecho | «F4 · Congelar, con la respuesta a la PARADA 2 aplicada»; `manifiesto_f17.md` |
| 30 | Decisión adelantada: la regla del puente por mes; el grabador sigue; no esperar si no salta ninguna PARADA; el uso del plan; lo de «Para la orden de cierre» | Hecho | «PARADA FINAL»; «Para la orden de cierre» |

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
  al consultor tras F6 porque no saltó ninguna de sus PARADAS.

### Las desviaciones, todas

1. **H1, la instalación** (F1): `compilar.py herramienta` escribió sus dos logs en el repo sin ensayo
   en un clon; código de `main`, sin ningún `make check` en marcha.
2. **El orden de los meses** (F2): abril primero, porque la ventana de entradas traía sus fechas;
   aceptado (respuesta a la PARADA 1, punto 1).
3. **El intento 1 de abril, apartado y relanzado** (0.b y 0.c): por la M1 en -1, con el
   procedimiento del consultor; sus 23 ficheros, fuera del repo.
4. **Las carpetas del apartado, con espacios en el nombre** (0.b): Aleks las renombró a las de la
   respuesta antes de contarlas.
5. **El lanzamiento de enero de las 08:49:41**, rechazado por el propio exportador antes de pedir nada
   (`RangoDeConstruccion`): ningún fichero, ningún dato.
6. **El guion de los manifiestos** (F4): siguió la forma que propuso la guardia en vez de parar a
   Aleks, por la respuesta a la PARADA 2; revisado por el consultor y pegado entero en el anexo.
7. **Los manifiestos, preparados por un guion** y no a mano con `sha256sum` (el README dice «se
   escribe a mano con `sha256sum` y el lector delante»): los midió un guion revisado; la sesión los
   revisó, los volvió a validar y comprobó a mano tres ficheros de abril.
8. **En la fase 0 (0.0.4 d), la guardia negó el guion de validar los manifiestos y no hubo PARADA**,
   que el encargo fijaba para ese guion sin la salvedad de la forma de la guardia: se siguió la forma
   que ella propuso (rutas literales). En F4 la sesión leyó la misma cláusula al revés y paró
   (PARADA 2). Encontrado por el revisor (b1); recuadro de corrección en 0.0.4.
9. **El orden de F4**: los ficheros se hashearon y se contaron (para los manifiestos, F4d) entre las
   09:17 y las 09:27, antes de la fila de HOLDOUT de la lectura (F4a, 09:45). Hashear y contar no es
   abrir (CLAUDE.md, «Que se puede mirar y que no»), y la fila de las 09:45 lo dice; pero el encargo
   pone (a) antes de (d). Encontrado por el revisor (b5).
10. **La fila de HOLDOUT del control del intento 1 de abril, escrita después de leerlo** (23:57 la
    lectura, 23:59 la fila, el mismo día). Encontrado por el revisor (x3).
11. **El revisor, lanzado con la CI en marcha**: el encargo pone esperar la CI y después el revisor.
    La CI terminó (con el único fallo aceptado) mientras el revisor trabajaba, y él la consultó
    (hallazgo b2).

### Las propuestas para la orden de cierre, con sus bytes

Medidos con Python sobre el texto UTF-8 (`len(texto.encode("utf-8"))`).

1. **La F de `PROJECT_STATE.md`** (la línea que empieza «F. La sesión 7»): sustituir
   «ADR-0099 (F17, sin correr)» (26 bytes) por «ADR-0099 (F17: el historial CUBRE en los 4 meses,
   F17-CORRIDA-HISTORIAL.md)» (75 bytes): **entran 49**.
2. **La línea de Technical Debt de 0.f**, nueva: «- ExportarTicksFTMO.mq5 llama a CopyRates una vez,
   sin reintento, y no guarda en el control el error ni TERMINAL_MAXBARS; el runbook
   F17-HISTORIAL.md no avisa de «Max bars in chart» (F17-CORRIDA-HISTORIAL.md, PARADA 1).»
   (221 bytes más el salto de línea): **entran 222**.
3. **Lo que sale de `PROJECT_STATE.md`**: nada que esta rama deje sin objeto; Current Branch y
   Current Feature vuelven al texto de cierre que escriba el ritual. **`PROJECT_STATE.md` no puede
   crecer**, y con 1 y 2 crecería 271 bytes sobre los 23.774 de `main`. Recomiendo: la F con el
   texto corto «ADR-0099 (historial F17: CUBRE)» (31 bytes: **entran 5**), que dice solo lo que da el
   veredicto (el historial de ADR-0099 §5, no F17 entero: el grabador y la medida de las órdenes
   siguen sin hacer), y la línea de Technical Debt en la entrada A.5 de la hoja de ruta, que no tiene
   tope, en vez de en `PROJECT_STATE.md`. Aun así `PROJECT_STATE.md` crece 5 bytes sobre `main`, y la
   sesión no encuentra en él nada que esta rama deje sin objeto: qué sale a cambio lo decide el
   consultor. (La primera versión de esta propuesta, «ADR-0099 (F17 CUBRE)», de 20 bytes, decía de F17
   entero lo que solo da el historial: corregida tras el revisor, hallazgo b3.)
4. **La entrada A.5 de `docs/plan/HOJA-DE-RUTA.md`**: sustituir «Las tres partes, en código y sin
   correr: el historial (trabajo/f17-historial, F17-HISTORIAL.md), y el grabador y la medida de las
   órdenes stop (trabajo/f17-ordenes, F17-ORDENES.md).» (183 bytes) por «Las tres partes, en código:
   el historial (trabajo/f17-historial, F17-HISTORIAL.md), y el grabador y la medida de las órdenes
   stop (trabajo/f17-ordenes, F17-ORDENES.md). El historial, corrido y leído el 2026-12-04
   (trabajo/f17-corrida-historial, F17-CORRIDA-HISTORIAL.md): los cuatro meses de construcción
   CUBREN; el grabador, en marcha desde ese día en la prueba gratuita.» (377 bytes): entran 194. A.5
   sigue ABIERTA: falta lo del grabador (su rama) y la medida de las órdenes stop no se corre.
5. **El estado de R4.7**: sustituir «- **Estado:** ABIERTA.» (22 bytes) por «- **Estado:** ABIERTA; F17:
   el historial, corrido (F17-CORRIDA-HISTORIAL.md: los cuatro meses CUBREN; la regla del puente, por
   mes, en su PARADA final); el grabador, en marcha.» (176 bytes): entran 154. R4.7 sigue ABIERTA
   hasta el ADR de Aleks.
6. **La fila F:F17** de la tabla de la hoja de ruta: sustituir su estado y sus documentos (292 bytes
   la fila entera) por «| F:F17 | PARCIAL: el script de medición (tres ejecuciones, ADR-0071 y
   ADR-0090) y las tres partes de ADR-0099 §5 en código; el historial, corrido (los cuatro meses
   CUBREN); el grabador, en marcha; la medida de las órdenes stop, sin correr | `DEMO-EJECUCION-1.md`,
   `DEMO-EJECUCIONES-2-3.md`, `F17-HISTORIAL.md`, `F17-ORDENES.md`, `F17-CORRIDA-HISTORIAL.md` |»
   (362 bytes): entran 70.
7. **La fila de `docs/runbooks/ERRORES-RECURRENTES.md`** (cuatro columnas, 1.368 bytes con las dos
   marcas que se rellenan tras el revisor y el consultor):

   | `trabajo/f17-corrida-historial` | <tras el revisor: pasadas, modelo, hallazgos por eje y gravedad, y qué se hizo con cada uno> | La lista 0.0: 12 afirmaciones, 6 CIERTAS, 5 con MATIZ (3, 5, 6, 9 y 12), la 4 (la guardia) medida forma a forma, 0 FALSAS. Errores del consultor que llegaron a Claude Code: 2. (1) La regla de relanzamiento de 0.d (respuesta a la PARADA 1) hablaba de «laborables» sin copiar la definición de días pre-registrada en `docs/plan/F17-HISTORIAL.yaml`; el 1 de enero, cerrado, la habría disparado; la precisó a «los días que cuenta el criterio». Lección: una regla nueva sobre una pieza con criterio pre-registrado usa las definiciones de ese criterio, no otras parecidas. (2) El encargo mandaba PARADA con Aleks lanzando el guion nuevo de los manifiestos, sin prever que la guardia propondría una forma (rutas literales por argumento) que la sesión puede seguir sola. Lección: una PARADA por negativa de la guardia se escribe con la salvedad de la regla del 2026-10-21. | <tras el consultor>. De la sesión, lo que el informe ya recoge: la hora de un mensaje del consultor («09:10») escrita como hora de Lima medida, cuando es la que él escribe (llegó antes de las 09:08 del reloj); corregido en el informe y el encargo. Lección: la hora que trae un mensaje pegado se copia como suya, y la de llegada se mide con el reloj. |

   La lección de (2) es propuesta de la sesión; la de (1) es la del consultor. Para la cuarta
   columna, además de la hora del mensaje, lo que encontró el revisor y se le había escapado a la
   sesión: la PARADA de la fase 0 que no hubo (b1), la fila del intento 1 de abril escrita después de
   leer el control (x3) y dos fechas de meses reservados en el informe (x1 y x2).
8. **El grabador**: sigue corriendo en la prueba gratuita; sus `F17G_*` se quedan en `MQL5\Files`
   hasta su rama. Que Aleks no cierre MetaTrader sin relanzarlo (runbook F17-ORDENES.md, «Cada vez:
   el grabador», 3).

## La CI de Linux

`git push origin trabajo/f17-corrida-historial:refs/heads/fix/f17-corrida-historial` (`RITUAL.md`,
«Antes del merge: la CI de Linux»), la local sin tocar; la esperó una pausa en segundo plano y una
consulta suelta (`gh run view`).

| Run | Commit | Resultado | Detalle (`gh run view <run> --log-failed`) |
|---|---|---|---|
| 47368862097 | `0b0f08c8` | failure, solo por el fallo aceptado | «FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo» («ERROR: PROJECT_STATE declara la rama 'trabajo/f17-corrida-historial'; la rama actual es 'fix/f17-corrida-historial'»); «1 failed, 3764 passed, 103 skipped in 505.11s» |

El último commit de la rama (el que trae este informe terminado) se empuja igual a `fix/`, y su run
se da en el mensaje de entrega a Aleks: escribirlo aquí pediría otro commit y otro run.

## Informe del revisor (pasada 1, sobre `0b0f08c8`)

Pegado tal cual, salvo **tres fechas retiradas en dos sitios** (la evidencia de x1 y la de x2): son
las fechas de meses reservados que el propio hallazgo pide no escribir; van como «[fecha retirada]».

## Informe del revisor · trabajo/f17-corrida-historial · 2026-12-04

Revisé el commit 0b0f08c8, con el árbol limpio (`git status --short` vacío). Su árbol es bda58744, el mismo que sella `make-check.log`. En origin solo están `fix/f17-corrida-historial` en 0b0f08c8 y `main`.

**Veredicto:** no hay ningún bloquea. Hay **5 importa**: 3 del eje (b) y 2 del alcance extra. Antes de escribir «Rama lista para revisión, NO cerrada.» faltan además tres cosas: la sección de la CI, este informe pegado y lo que se hizo con cada hallazgo.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | menor | El informe dice riesgo medio. El contrato dice alto, y el propio informe cuenta que se cambió. | `docs/validation/F17-CORRIDA-HISTORIAL.md`:11 «Riesgo: medio.»; `contrato.yaml`:2 `riesgo: alto`; informe:143 «**Cambiado a alto**». |
| a2 | menor | Un recuento de ficheros equivocado en la tabla «El encargo, punto por punto». | informe:837 «`git diff --stat main...HEAD`: 13 ficheros»; el comando da «17 files changed». La conclusión (ninguno en rutas protegidas) sí es cierta. |

Comprobado sin hallazgos:
- **Contrato:** `uv run python scripts/contrato_rama.py` da «CONTRATO: 17 ficheros dentro del contrato … G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-04 para trabajo/f17-corrida-historial, estadiada», exit 0.
- **Estado:** `uv run botsito state check` da OK, exit 0.
- **knowledge validate:** `uv run botsito knowledge validate` da todas sus líneas OK (753 items, 204 registros, «commits con Fuente»), exit 0.
- **Tests:** `pytest -p no:cacheprovider` sobre `test_manifiestos_f17.py`, `test_f17_historial_criterio.py`, `test_historia.py` y `test_project_state.py` sale con exit 0 (25 tests).
- **make check** (no lo lancé):
  - `make-check.log`:131 «SELLO: make check en verde sobre el arbol bda58744…», que es `git rev-parse HEAD^{tree}`;
  - :107 «3862 passed, 6 xfailed»;
  - :133 «PICO DE MEMORIA … 577 MiB en `test`».
- **Trailers `Fuente:`:** no hacen falta. Ningún commit toca `knowledge/spec` ni `knowledge/cases`; `git log main..HEAD` sobre todas las rutas protegidas del encargo y del contrato da 0 commits.
- **Holdout:** nada en `knowledge/cases/holdout/**`. Ningún libro, imagen, fotograma ni transcripción.
- **Regímenes de cambio:**
  - `data/manifests/f17/`: solo `A` (4 ficheros);
  - HOLDOUT-EXPOSICIONES: +9 / −0;
  - HISTORIA: +179 / −0;
  - evidence, feedback y `libros.yaml`: sin tocar;
  - el encargo, después de la apertura, solo crece (`git diff --numstat c0b0516b HEAD` da 75 / 0).
- **Ambigüedades, ADR y guardias de `cita`:** no se tocan.
- **Informes cerrados:** el único `docs/validation` de main que cambia es HOLDOUT-EXPOSICIONES, y solo con filas nuevas.
- **Citas comprobadas contra su fuente:** todas dicen lo que dice el informe.
  - `ExportarTicksFTMO.mq5`:34, :113-129, :169-188 y :203-207;
  - `leer_historial_f17.py`:156-171, :459-503 y :587-624;
  - `F17-HISTORIAL.yaml`:10-13;
  - `compilar.py`:80-82, :153, :192, :330, :337, :342-343 y :424;
  - el calendario de cierres, :48-52;
  - `ticks.py`:622-625;
  - `test_manifiestos_f17.py`:126-128;
  - `.git/hooks/pre-commit`:60.
- **Evidencia:** no se añade ningún item.

### Eje (b) · Encargo
Resumen: 0 bloquea, 3 importa, 2 menor (los del alcance extra van en su sección: 2 importa y 1 menor). Requisitos: 25 hechos (de ellos 3 hechos de otra forma y declarados), 4 parciales y 1 no hecho.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`, el encargo copiado tal cual, tramo R4, sin crear el tag F40a | Hecho | c0b0516b; `contrato.yaml`:4; `git tag -l 'stable/F40a*'` vacío |
| 2 | Comprobar la base, con un `gh run view` suelto | Hecho | informe:13-24 |
| 3 | No cambian las rutas prohibidas; F17-HISTORIAL.yaml intacto; sin ADR; ningún parámetro | Hecho | `git log main..HEAD -- <rutas> \| wc -l` da 0 |
| 4 | El contrato deja caber `data/manifests/f17/` y los anexos | Hecho | `contrato.yaml`:8 y :10 |
| 5 | MedirOrdenesFTMO no se instala; ninguna orden | Hecho | solo los dos logs de F1 |
| 6 | Los `F17G_*` ni se copian ni se abren | Hecho | no están en el diff; informe:498-501 solo da nombres |
| 7 | La sesión no aplica la regla del puente | Hecho de otra forma | la decisión adelantada, punto 1, se lo manda; declarado en informe:841 |
| 8 | No arreglar el lector ni el exportador | Hecho | PARADA 1; 0.f queda como deuda |
| 9 | Las PARADAS del encargo | Parcial | b1 |
| 10 | Medir la 0.0, la guardia por JSON | Hecho | informe:34-121 |
| 11 | Pasar el auditor | Hecho | informe:123-143 |
| 12 | Fila de HOLDOUT antes del primer make check; la fase 0 en su commit | Hecho | fila de las 22:20 dentro de c0b0516b; ed720386 |
| 13 | Uso del plan al abrir y al entregar | Parcial | declarado: queda «pendiente de Aleks» (informe:32) |
| 14 | F1: logs con 0/0 y sha256 de la fuente iguales | Hecho | logs:43 «0 errors, 0 warnings»; `sha256sum` de los `.mq5` coincide con el de los logs |
| 15 | F2: los cuatro meses en el orden del encargo | Hecho de otra forma | abril primero, aceptado (PARADA 1, punto 1) |
| 16 | F2: duración de cada mes | Hecho | informe:485-488 |
| 17 | F3: hora de arranque del grabador y primer `F17G` entero | Hecho | informe:492-501 |
| 18 | F4a: fila antes de leer y fila de descartes | Hecho | filas de las 09:45 y de las 10:17 (ver b5) |
| 19 | F4b: cada control abierto, con `desde` y `hasta` del mes | Hecho | lo comprobé en los cuatro controles |
| 20 | F4c: relanzar si hay errores | Hecho | 0 filas `_error` distintas de 0 en los cuatro controles |
| 21 | F4d: manifiestos validados, `cuadra` calculado, commit propio | Hecho de otra forma | los preparó un guion (PARADA 2); 3c426093 |
| 22 | F5: lector, tablas, descartes, spreads, diferencia | Hecho | copia comprobada celda a celda contra los cuatro anexos |
| 23 | F6: «Lo visto» | Hecho | informe:746-768 |
| 24 | PARADA final con propuestas y sus bytes | Hecho | bytes comprobados (75, 22, 292, 1.368); ver b3 |
| 25 | Push como `fix/`, CI de Linux, número del run | Parcial | b2 |
| 26 | Revisor con el alcance extra, informe pegado | En curso | esta pasada |
| 27 | Secciones del informe | Hecho | |
| 28 | Una fila de HOLDOUT por cada día con make check | Hecho | |
| 29 | Termina con «Rama lista para revisión, NO cerrada.» | No hecho | informe:960 «EN CURSO»; se espera para la entrega |
| 30-33 | Respuesta a la PARADA 1, precisión de 0.d, respuesta a la PARADA 2 y decisión adelantada | Hecho | los cuatro bloques son idénticos en el encargo y en el informe (comparados línea a línea); hash del guion pegado comprobado |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | **En la 0.0.4 (d) la guardia negó el guion de validar los manifiestos y no hubo PARADA, que el encargo fijaba para este caso.** El informe dice que no era la PARADA, y en F4 lee la misma cláusula al revés. Tampoco está entre las desviaciones. La respuesta a la PARADA 2 cubre el fondo a posteriori, pero el informe tiene que decirlo. | encargo:36 «La guardia niega un guion NUEVO del scratchpad (el de validar los manifiestos): PARADA corta»; encargo:44 «(d), como dicen las PARADAS»; informe:69-75 «la primera versión **la negó** … Reescrito … **la deja**. No es la PARADA del encargo»; informe:529-531 «el encargo fija PARADA para este guion sin esa salvedad, y manda el encargo»; informe:894-910 no lo nombra. |
| b2 | importa | **No hay sección de la CI, aunque la tabla dice que está «más abajo»; y el revisor se lanzó con la CI en marcha.** El encargo pide esperar la CI antes del revisor. La CI ya acabó con el único fallo aceptado: falta escribirlo en el informe. | informe:859 «secciones de la CI y del revisor, más abajo»; la última sección es «## Estado» (:958). `gh run list --branch fix/f17-corrida-historial` dio el run 47368862097 `in_progress` al empezar; después `gh run view` da `completed` / `failure`, y `--log-failed` da «FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo» y «1 failed, 3764 passed, 103 skipped in 505.11s». encargo:81 y :158. |
| b3 | importa | **La F corta que se recomienda para PROJECT_STATE dice más de lo que da el veredicto.** «F17 CUBRE» lo dice de F17 entero, y el veredicto es solo del historial (ADR-0099 §5) en los cuatro meses de construcción. Las mismas propuestas dejan A.5 ABIERTA y F:F17 en PARCIAL. | informe:925-926 «la F con el texto corto «ADR-0099 (F17 CUBRE)»»; sustituye a «ADR-0099 (F17, sin correr)» de `PROJECT_STATE.md`:28; informe:936-937 y :942-947. |
| b4 | menor | La decisión adelantada pedía ir «en la sección de la PARADA final», y va en una sección propia antes de F5. El informe dice «aquí, en la sección de la PARADA final». | encargo:153; informe:625, :627 y :770. |
| b5 | menor | El orden de F4 era primero la fila (a) y después los manifiestos (d). Los ficheros se hashearon y se contaron antes de la fila de las 09:45. Hashear no es abrir (CLAUDE.md) y la fila lo dice, pero no está entre las desviaciones. | encargo:67-71; informe:578 «entre las 09:17 y las 09:27»; la fila de HOLDOUT de las 09:45: «Antes de esta fila solo se calcularon bytes, sha256, filas y fin de línea»; informe:894-910. |

Lo que la rama hace y el encargo no pide (riesgo alto, las medidas de más de la 0.0, contar `casos_reservados` a las 09:14, listar `MQL5\Files` por nombre): todo está justificado en el informe. Lo que el encargo dice que no se toca está sin tocar según el diff.

### Alcance extra del encargo (los cinco puntos)
Resumen: 0 bloquea, 2 importa, 1 menor.

**1. Que ningún manifiesto afirme algo que su control no dice: CUMPLE.**
- **Campo a campo, en los cuatro meses** (`uv run python -c` sobre cada par control/manifiesto, con rutas literales): «problemas []» en los cuatro. Cubre:
  - `dias.pedidos`, `con_ticks` y `sin_ticks`;
  - `primer_tick_msc_servidor`, igual a `mes_<AAAA-MM>_primer_msc` y al `primer_msc` del primer día;
  - `primera_m1_servidor_s`;
  - `control.time_trade_server_s`, `time_gmt_s` y `desfase_servidor_gmt_min`;
  - `script.version`;
  - `cuenta.servidor`, `empresa` y `build`;
  - y **todas** las `filas` de ticks y de M1 (178 ficheros, no una muestra) contra `dia_*_ticks` y `dia_*_m1`.
- **`cuadra`**, recalculado con `control_cuadra_con_registro` del lector de main: (120, 120) True en los cuatro.
- **sha256 contra el disco:** `sha256sum data/f17/<mes>/*.csv | cut -c1-64 | grep -c -F -f /dev/stdin <manifiesto>` da 43, 45, 47 y 43, lo mismo que `ls -A … | wc -l`.
- **Tamaños de abril:** coinciden los 45 (`stat`). Los tres ficheros que la sesión comprobó a mano coinciden.
- **`wc -l`:** en 6 ficheros de muestra da `filas` + 1.
- **Fin de línea:** en un M1 hay 1431 CR para 1431 LF.
- **`cuenta`:** solo lleva `build`, `empresa` y `servidor`.
- **`script`:** su `sha256` es el de `sha256sum` del `.mq5`, que también es el del log; `958ffec3` es el último commit que tocó el `.mq5`.
- **El guion pegado:** `sed -n '21,192p' manifiesto_f17.md | sha256sum` da 8bffd958…, el declarado, y lleva los cuatro cambios (a)-(d) de la PARADA 2.
- **Nota, sin gravedad (no es de esta rama):** en abril y en julio, `primer_tick_msc_servidor` (1775001905023 y 1782864300459) es las 00:05 del día 1 en el reloj del servidor. En UTC cae en el último día del mes anterior, y es una de las filas que el lector descarta. El manifiesto copia lo que pide el esquema de main (`data/manifests/README.md`:102). Es un entero, no una fecha escrita.

**2. Que ninguna salida commiteada lleve un precio o el número de la cuenta: CUMPLE, con un límite.**
- **Precios:** en las líneas añadidas solo casan con la forma de un precio 1.407…1.430, que son recuentos de M1 (informe:374, :413, :453 y :477), y 1.368, que son bytes. Los anexos del lector dan spreads en puntos.
- **Números largos:** todos los de 6 cifras o más tienen explicación:
  - n de ticks;
  - epochs del control;
  - 100000 (Max bars);
  - 20261204;
  - el run 47246608414.
- **Cuenta:** ningún `login`. Los logs solo traen rutas temporales y la línea `Result:`.
- **El límite:** no conozco el número de la cuenta, porque está en el control del grabador, que no abro. Así que no lo he podido buscar literalmente.

**3. Que ni el informe ni los anexos escriban la fecha de un día de un mes reservado ni de un día de borde: NO CUMPLE, por dos sitios.**

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| x1 | importa | Escribe dos veces el día de borde anterior al 1 de enero, que es de diciembre de 2025, un mes reservado. Es la misma clase de hallazgo que costó la pasada en `trabajo/f17-historial`, aunque el día venga del calendario de cierres. | informe:421-423 «de las 16:55 del [fecha retirada] a las 17:05 del 1 en Nueva York, … son las 23:55 del [fecha retirada] y las 00:05 del 2»; `knowledge/cases/meses_reservados.yaml`:42 `"2025-12":`; precedente en `F17-HISTORIAL.md`:1595 (se reescribió como «el último día de marzo»). |
| x2 | menor | Escribe una fecha de octubre de 2026, mes reservado. Es el límite del calendario de cierres, copiado de la 0.0.7 del encargo. | informe:100 `hasta: "[fecha retirada]"`; `meses_reservados.yaml`:49 `"2026-10":`; encargo:47. |

- **Fechas que no cuento:**
  - fechas de proceso: 2026-10-21 (cuatro veces) y 2026-11-26 (una), que son una regla y un commit;
  - días de construcción;
  - fechas de hoy;
  - 2000-03-29 y 2023-01-02, que pidió el consultor en 0.e;
  - 2025-01-09, el otro límite del calendario.

  Ninguna de las dos últimas es de un mes de `meses_reservados.yaml`; si tienen casos reservados, va en «Lo que no pude comprobar».
- **Anexos:** limpios. Solo traen días de su mes y «del 2026-03» / «del 2026-06» como mes.

**4. Que la fila de HOLDOUT de cada día sea anterior a la primera lectura de ese día: NO CUMPLE el 2026-12-03.**

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| x3 | importa | **El control del intento 1 de abril se leyó a las 23:57 y su fila se escribió a las 23:59.** La fila de las 22:20 no cubría ningún control. ADR-0021 §4 (el mismo día) se cumple, así que no bloquea. Pero dos frases del informe dicen lo contrario de su propia tabla, y no está ni entre las desviaciones ni en la fila de ERRORES. | La fila de HOLDOUT: «leído a las 23:57 … declarado en esta fila a las 23:59»; informe:818 «23:59, tras leerlo a las 23:57»; frente a informe:813-814 «cada una antes de lo que declara (salvo la de los descartes…)» e informe:853 «los cinco controles, cada uno tras su fila»; informe:894-910 y :951. |

- **El 2026-12-04 cumple**, y git lo respalda:
  - la fila de los make check del día va en c329d4dc, a las 23:53 del día 3;
  - las cuatro filas de controles van en ce7c9b6e, a las 09:44:57; sus horas de escritura (08:46, 09:02, 09:08 y 09:11) son las que dice la sesión;
  - la fila de la lectura va en 3c426093, commiteado a las 10:14:02, antes del lector (10:14-10:17);
  - la de descartes va en 0b0f08c8.

**5. Que el informe no diga de ningún mes más de lo que su veredicto sostiene: CUMPLE.**
- Las tablas de F5 (informe:675-728) y la de spreads por hora (:733-742) son copia exacta de los cuatro anexos, comprobada celda a celda.
- La tabla del puente (:795-798) cuadra con los manifiestos de Dukascopy:
  - días: 21, 21 (falta el 30 de abril), 13 (del 1 al 17 de julio) y 21;
  - horas perdidas: 5, 7, 3 y 3.
  - Julio y abril se señalan con menos días de Dukascopy.
- Un grep de frases que dirían de más (reales, guardados, generados, demuestra…) solo da informe:140, que habla de las rutas de Aleks.
- Lo único que dice de más es una propuesta sobre F17 entero, no sobre un mes: es b3.

### Lo que no pude comprobar
- **El número de la cuenta**, para buscarlo literalmente: está en el control `F17G_*` del grabador, que no abro.
- **Si 2000-03, 2023-01 o 2025-01 tienen días de alguna partición:** haría falta `casos_reservados`, y no lo ejecuté.
- **Las horas al minuto** de lectura y escritura del 2026-12-04 (08:46/08:47 y las demás): las da la sesión. Git solo prueba que esas filas se commitearon a las 09:44:57.
- **Si Aleks copió los ficheros de abril a `data/f17/2026-04/` con el make check de F1 en marcha.** Por su fila (23:27) y su commit (23:53:22), ese make check corrió más o menos entre las 23:28 y las 23:53, y la exportación entre las 23:46 y las 23:48. La hora de la copia no está registrada.
- **Los guiones de la carpeta de trabajo** (`validar_f17.py`, `dias_criterio_f17.py`, `contar_csv.py`, `reservados_por_mes.py` y la versión 87665b0e de `manifiesto_f17.py`): no los he visto. Tampoco las salidas originales del lector ni el control apartado del intento 1, que está fuera del repo.
- **Si el consultor dio una segunda precisión a la regla de relanzamiento:** el informe solo encuentra una (informe:889-890).
- **make check:** no lo lancé, porque escribe. La evidencia es `make-check.log`.
- **Mi propia exposición de hoy:** leí los cuatro controles (abril entero con Read; los otros tres con grep de filas) y calculé sha256, tamaños, recuentos de líneas y de CR de los ficheros de `data/f17/`, sin imprimir ningún tick ni ninguna vela. Es la misma clase que ya declaran las filas del día; si el consultor quiere que conste, va en su fila.

### Comandos ejecutados
1. `git branch --show-current`; `git rev-parse HEAD`; `git merge-base main HEAD`; `git log --format='%h %s' main..HEAD`; `git status --short`
2. `git diff --stat main...HEAD`; `git diff --name-status main...HEAD`
3. Read del encargo, de `contrato.yaml` y del informe (en cuatro trozos)
4. `uv run python scripts/contrato_rama.py`
5. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md`
6. Read del manifiesto de abril; Grep y Read de `ExportarTicksFTMO.mq5`:195-274
7. Grep «borde» en `F17-HISTORIAL.md`; Read :1440-1459; `sed -n '1462p'`
8. Read de `knowledge/cases/meses_reservados.yaml`; Read de los cuatro anexos del lector
9. `ls -A data/f17/…` dentro de un bucle: **NEGADO por la guardia** (variable del bucle). Lo rehíce con rutas literales: `ls -A data/f17/`, `… | wc -l` y `… | grep F17_control`
10. Read del control de abril
11. `uv run python -c` (manifiesto frente a control, los cuatro meses)
12. `uv run python -c` para rehacer los hashes: **NEGADO** (componía una ruta con `data/`). `sha256sum … | uv run python -c`: **NEGADO** (`python -c` detrás de otro comando). Seguí la forma que propone la guardia: una tubería que acaba en grep o wc
13. `sha256sum data/f17/2026-04/*.csv | cut | sort | uniq | wc -l`; `sha256sum data/f17/<mes>/*.csv | cut -c1-64 | grep -c -F -f /dev/stdin <manifiesto>` (los cuatro meses)
14. `stat -c '  bytes: %s' … | grep -c -x -F -f /dev/stdin`; `stat` y `sha256sum` de los tres ficheros de abril; `wc -l` de seis ficheros; `grep -n -A3` y `sed -n` en los manifiestos; `head` y `tail` de los manifiestos
15. Read de `manifiesto_f17.md`; `sed -n '21,192p' … | sha256sum`; `git log -- tools/mql5/ExportarTicksFTMO.mq5`; `sha256sum` de los dos `.mq5`
16. Grep de `PATRON_` en el lector; Read del log del exportador; `head` y `grep` del log del grabador
17. `git diff main...HEAD … | grep` (forma de precio, números largos, números agrupados, login)
18. `git diff --numstat` de los ficheros de estado; `git diff main...HEAD -- PROJECT_STATE.md`
19. `grep` de SELLO, PICO, passed y failed en `make-check.log`; `git rev-parse HEAD^{tree}`
20. `grep` de secciones y de la CI en el informe; `gh run list --branch fix/f17-corrida-historial`
21. Manifiestos de ticks de Dukascopy: un bucle `for` **NEGADO**; los rehíce con `sed`, `grep -c` y `sed -n '/^horas:/,$p'` con rutas literales
22. `git log` con horas; `git log -p` de las filas de HOLDOUT
23. `uv run python -c`: comparar las respuestas del consultor en el encargo y en el informe
24. `sed -n` de las líneas citadas del `.mq5`, del yaml, del lector y de `compilar.py`; `grep -n '^def '` del lector
25. `uv run botsito state check`
26. `uv run python -m pytest -p no:cacheprovider -q` sobre los cuatro tests (dos veces)
27. `uv run botsito knowledge validate`
28. `git status --short`; `git tag -l 'stable/F40a*'`; `git log` sobre las rutas protegidas `| wc -l`; `git log --name-status main..HEAD`
29. `git diff --numstat c0b0516b HEAD`; `git diff 40ae1162 ce7c9b6e` y `git diff ce7c9b6e 3c426093` del encargo
30. `grep` de `cubre_si`; `grep` de frases que dirían de más; `grep` y `sed` de PROJECT_STATE:28
31. Bytes de las propuestas: `sed … ; uv run python -c` **NEGADO** (`python -c` detrás de `sed`); lo repetí solo, en su propia llamada
32. `grep` de 2026-10-21 en DECISIONES-DE-PROCESO; `gh run view 47368862097 --json …`; `gh run view 47368862097 --log-failed | grep`
33. `sed` de `ticks.py`, de `test_manifiestos_f17.py` y de `pre-commit`; `git ls-remote --heads origin`
34. `file` de los CSV; `cat <m1> | tr -dc '\r' | wc -c`
35. Read del lector :579-626; Read de `data/manifests/README.md`:88-111; Read del calendario de cierres :20-59
36. `grep` de filas de los controles (el 1 de enero, errores, desde y hasta, recuentos de M1, mínimos y máximos de ticks)
37. `grep` de patrones de fecha en el informe y en los anexos (varias formas)
38. `uv run python -c`: `control_cuadra_con_registro` del lector de main sobre los cuatro controles

## Lo que se hizo con los hallazgos del revisor

Los números de línea que cita el revisor son los de `0b0f08c8`; con los arreglos se han movido.

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | menor | Arreglado: la cabecera dice riesgo alto y cuándo se subió. |
| a2 | menor | Arreglado: 17 ficheros en `0b0f08c8`, con el porqué del 13. |
| b1 | importa | Arreglado en el informe: recuadro de corrección junto a 0.0.4 (d), que dice que con el encargo a la letra era PARADA y no la hubo; desviación 8; y la cuarta columna de la fila de ERRORES lo recoge. El fondo lo avaló después la respuesta a la PARADA 2. |
| b2 | importa | Arreglado: sección «La CI de Linux» con el run 47368862097; desviación 11 (el revisor se lanzó con la CI en marcha). El run del último commit, en la entrega. |
| b3 | importa | Arreglado: la propuesta corta para la F de `PROJECT_STATE.md` pasa a «ADR-0099 (historial F17: CUBRE)», 31 bytes; dice que `PROJECT_STATE.md` crecería 5 bytes y que qué sale lo decide el consultor. |
| b4 | menor | Arreglado: la decisión adelantada, movida dentro de la sección de la PARADA final; comprobado con Python que el bloque es idéntico al del encargo y a lo pegado por Aleks. |
| b5 | menor | Arreglado: desviación 9 (los hashes antes de la fila de las 09:45). |
| x1 | importa | Arreglado: la frase del 1 de enero ya no escribe el día anterior («el último día del año anterior»). En este informe pegado, retirado de su evidencia. |
| x2 | menor | Arreglado: 0.0.7 ya no escribe el límite del calendario («un día de octubre de 2026»). La copia literal del encargo lo conserva, porque es copia tal cual del consultor y el encargo no se corrige. |
| x3 | importa | Arreglado: las dos frases (las exposiciones de F2 a F5 y la fila 19 del encargo punto por punto) dicen la excepción; desviación 10; y la cuarta columna de la fila de ERRORES lo recoge. |
| Alcance 2, el límite | — | Tampoco la sesión ha leído el número de la cuenta: los controles del exportador no tienen ningún campo `login` (sus claves, en F2), y el control del grabador no se abrió. No hay número que se pueda haber colado. |
| «Lo que no pude comprobar» | — | **Casos reservados de 2000-03, 2023-01 y 2025-01**: contados por la sesión el 2026-12-04, poco antes de las 11:11, con `casos_reservados(repo)` (`uv run python -c`, sin imprimir claves): 0 de 34 en cada uno. **La copia de abril y el `make check` de F1**: Aleks escribió «Aún no he copiado nada; avísame cuando pueda» y copió después del aviso de la sesión; la hora exacta de la copia no consta. **La exposición del revisor**: declarada en su fila de HOLDOUT de hoy, escrita a las 11:11. **La segunda precisión**: no está en el repo. |

## Estado

Hecha la corrida del historial de F17 en la prueba gratuita: los cuatro meses de construcción
CUBREN (enero, abril, julio y agosto de 2026); la regla del puente, a la letra y por mes, da
`spread_menos_2` en enero, julio y agosto y ninguna en abril (diferencia 0), sin juntar meses y sin
cambiar ningún valor. Los cuatro meses congelados en `data/manifests/f17/`; el grabador, en marcha
en la prueba gratuita. PARADA final escrita sin esperar al consultor, por su decisión adelantada;
la CI de Linux, con solo el fallo aceptado; el revisor, 0 bloquea y 5 importa, todos arreglados. El
uso del plan al entregar queda pendiente de Aleks. Las propuestas para la orden de cierre, con sus
bytes, en «Para la orden de cierre»; el consultor decide qué sale de `PROJECT_STATE.md` a cambio de
los 5 bytes de la F.

Rama lista para revisión, NO cerrada.
