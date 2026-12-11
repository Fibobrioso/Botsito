# El journal de la capa de MT5 · formatos v1, v2 y v3

El registro que escribe el EA de la capa que nunca decide una operación (ADR-0082; R6a.1, rama
`trabajo/ea-conexion`). **Un solo formato, versionado** (ADR-0082 D7), definido aquí una vez. Lo
escribe `mql5/Include/Botsito/Capa/Journal.mqh` y lo valida
`src/botsito/mql5bridge/journal.py`, que recalcula la cadena sobre los mismos bytes; el golden de
`tests/golden/journal/` (v1), el de `tests/golden/journal_v2/` (v2) y el de
`tests/golden/journal_v3/` (v3) los escriben los dos. Decidido
en la respuesta del consultor a la PARADA de la fase 0 (`docs/validation/EA-CONEXION.md`, puntos 3
y 6). Cambiar cualquier cosa de este documento es una **versión nueva**, con su lector.

## Las versiones

- **v1** (R6a.1, `trabajo/ea-conexion`): las seis claves reservadas valen `null`. La escribe el EA
  `1.0`; sus journals de la demo están congelados en `docs/validation/anexos/EA-CONEXION/`.
- **v2** (R6a.2, `trabajo/capa-generada`; `docs/validation/CAPA-GENERADA.md`): igual que la v1
  salvo `capa_hash`, que en **todas** las líneas es el hash de lo que la capa recibe generado
  (`CAPA_HASH` de `mql5/Include/Botsito/Capa/Generado.mqh`; cómo se calcula, en
  `src/botsito/mql5bridge/generar_capa.py`). La escribe el EA `1.1`.
- **v3** (R6a.8, `trabajo/rejilla-h4-servidor`; `docs/validation/REJILLA-H4.md`): la v2 más un
  evento, `vela_h4` (abajo), y nada más: las mismas claves, en el mismo orden, la misma cadena, las
  mismas dos cifras del formato y `capa_hash` en todas las líneas. `vela_h4` no existe en la v1 ni en
  la v2: una línea v2 con `vela_h4` no valida. La escribe el EA desde `1.2`.

El validador lee cada línea por la versión que declara su `v`. **No hay cadena mixta**: una llamada
que mezcle versiones (v1 con v2, v2 con v3...) no valida. Un EA que arranca sobre un journal de otra
versión no puede seguir su cadena (la última línea no empieza por su cabecera, «Los ficheros») y
empieza una nueva con `cadena_anterior: rota`; por eso el procedimiento de la demo aparta antes los
journals sueltos de la carpeta y la cadena nueva arranca con `ninguna` (`docs/runbooks/DEMO-FTMO.md`).

## Los bytes

- Un objeto JSON por línea, **UTF-8 sin BOM**, fin de línea **LF** (nunca CR), y la última línea
  con su LF: una última línea sin LF es una línea **truncada**.
- Cada línea es la **forma canónica** de su objeto: las claves de la tabla, en ese orden, sin
  espacios fuera de los textos, y sin escapar lo que no es ASCII. En los textos se escapan `"` y
  `\` (`\"`, `\\`), `\b`, `\f`, `\n`, `\r` y `\t` con su forma corta, y el resto de los caracteres
  por debajo de U+0020 como `\u00xx` en minúsculas. Es lo que da, en Python,
  `json.dumps(objeto, ensure_ascii=False, separators=(",", ":"))`.
- El EA lo escribe en modo binario (`FILE_BIN`), con los bytes UTF-8 de `StringToCharArray(…,
  CP_UTF8)` sin el 0 final, y `FileFlush` tras cada línea. No en modo texto: en modo texto MT5 pone
  CRLF (medido, `EA-CONEXION.md` §0.c).

## La cadena

`h(n) = SHA-256(b(n))`, donde `b(n)` son los bytes de la línea `n` **sin el LF**; la línea `n+1`
lleva `"prev": h(n)` en hexadecimal en minúsculas (64 caracteres). La primera línea de una cadena
lleva 64 ceros. `seq` empieza en 1 en cada cadena y sube de uno en uno, entre ficheros y entre
reinicios. Cambiar un byte de una línea cambia su hash y rompe el `prev` de la siguiente. Límite:
borrar las últimas líneas no se detecta (ninguna cadena sin sello lo detecta).

## Las claves (siempre todas, en este orden)

| clave | qué es | v1 | v2 | v3 |
|---|---|---|---|---|
| `v` | versión del formato | `1` | `2` | `3` |
| `seq` | número de secuencia | entero desde 1 | ídem | ídem |
| `srv` | hora del servidor, `TimeTradeServer()` | `"AAAA-MM-DDTHH:MM:SS"`, sin huso | ídem | ídem |
| `gmt` | hora GMT, `TimeGMT()`: **sale del reloj del ordenador**, que tiene que estar en hora | ídem | ídem | ídem |
| `desfase_s` | `srv − gmt`, en segundos (el «offset servidor» de MASTER_PLAN §H.2) | entero | ídem | ídem |
| `ev` | el evento | ver abajo | ídem | ídem, más `vela_h4` |
| `datos` | los datos del evento, exactamente las claves de su fila | objeto | ídem | ídem |
| `regla` | la regla que actuó (§H.2) | `null`: reservada (F23; R6a.4 en adelante) | ídem | ídem |
| `condicion` | la condición que falló (§H.2) | `null`: reservada | ídem | ídem |
| `capa_hash` | el hash de lo que la capa recibe generado (ADR-0082 D5) | `null`: reservada para R6a.2 | **64 hexadecimales en minúsculas, en todas las líneas**: el `CAPA_HASH` de `Generado.mqh` con que se compiló el EA | ídem que en v2 |
| `spec_hash` | el hash de la spec (§H.2, F28) | `null`: reservada (desde F29) | ídem | ídem |
| `risk_hash` | el hash del riesgo (§H.2, F28) | `null`: reservada (desde F29) | ídem | ídem |
| `ambiguas` | las lecturas ambiguas (§H.2) | `null`: reservada | ídem | ídem |
| `prev` | el hash de la línea anterior | 64 hexadecimales | ídem | ídem |

## Los eventos y sus datos (los mismos en v1 y v2; la v3 suma `vela_h4`)

| `ev` | cuándo | `datos` |
|---|---|---|
| `arranque` | al arrancar, tras la negativa de `OnInit` | `version_ea`, `build`, `simbolo` (el del gráfico), `conectado`, `cadena_anterior` (`ninguna`, `sigue` o `rota`) |
| `cuenta` | al estar conectado (`TERMINAL_CONNECTED`), la primera vez tras cada arranque | `trade_mode`, `margin_mode` (los nombres de sus enum), `servidor`, `conectado` |
| `negativa` | al conectar, si el modo leído no es DEMO; después, `ExpertRemove()` | `trade_mode`, `motivo` |
| `reloj` | junto a `cuenta` | `time_current`, `time_trade_server`, `time_gmt`, `time_local` (horas), `desfase_servidor_gmt_min`, `desfase_local_gmt_min` (`-TimeGMTOffset()/60`), `time_gmt_offset_seg`, `horario_verano_local_seg` (`TimeDaylightSavings()`) |
| `sesiones` | junto a `cuenta` y en cada cambio de día | `trade` y `quote`: los siete días, de `SUNDAY` a `SATURDAY`, cada uno con la lista de sus sesiones `[desde_s, hasta_s]` (segundos desde las 00:00 del día del servidor) de `SymbolInfoSessionTrade` y `SymbolInfoSessionQuote`; `tope_alcanzado` |
| `latido` | cada `LATIDO_SEG` segundos | `conectado`, `time_current` |
| `cambio_de_dia` | la primera vez que el día del servidor (`srv`) cambia | `dia_anterior`, `dia_nuevo` (`AAAA-MM-DD`) |
| `fin` | en `OnDeinit` | `motivo` (el `reason`) y `motivo_texto` (el nombre de su constante, `REASON_…`) |
| `vela_h4` (solo v3) | al final de la tanda de `cuenta` (detrás de `sesiones`) y en cada latido con la cuenta ya leída (detrás de `cambio_de_dia` y `sesiones`, si los hay, y antes de `latido`), **solo si la apertura es nueva** (abajo) | `apertura`: la hora de apertura de la vela H4 en curso del símbolo del gráfico, `iTime(_Symbol, PERIOD_H4, 0)`, en el reloj del servidor, `"AAAA-MM-DDTHH:MM:SS"` sin huso. Ningún precio, nunca |

Ni login, ni datos personales, ni saldo, ni ninguna cifra de dinero (D2f): el validador rechaza
cualquier clave de `datos` que no sea de esta tabla. `quote` se registra sin usarlo; R6a.5 decide si
sirve (respuesta a la PARADA, punto 7).

**`vela_h4`, en detalle** (D1 y D2 del encargo de `trabajo/rejilla-h4-servidor`). Sirve para medir
`anclaje_h4` contra la rejilla H4 real del servidor (ADR-0027 §4 con su recuadro de ADR-0090 §2; el
criterio de la lectura, `docs/plan/REJILLA-H4.yaml`). De `iTime`, la documentación de MQL5
(<https://www.mql5.com/en/docs/series/itime>, leída por el consultor y por la sesión el 2026-12-05)
dice que devuelve «the opening time of the bar (indicated by the 'shift' parameter) on the
corresponding chart or 0 in case of an error», y que cada llamada pide la serie al terminal, sin
caché, así que la primera puede tardar. El EA pide solo el índice 0, la vela en curso: ninguna
historia (`tests/contract/test_capa_mt5.py`). Si `iTime` da 0 o la misma apertura que la última
escrita, no escribe; si no, la escribe y la recuerda (`AperturaNueva`, en `Reloj.mqh`). **Esa
memoria vuelve a 0 en cada arranque: tras cada arranque se repite la apertura de la vela en curso**,
así que quien lea el journal cuenta aperturas distintas, no líneas. Lo que no se afirma, porque es
justo lo que mide el journal: que la vela H4 salga alineada con el reloj del servidor, o cuándo
aparece la primera del lunes.

## Las dos cifras del formato

Son parte del formato (respuesta a la PARADA de R6a.1, punto 6), las mismas en v1, v2 y v3: cambiarlas
es una versión nueva. No son de la firma, del bróker, del instrumento ni de la ejecución (D2g), y
**no se generan**: son cifras del formato del journal, no de la cuenta (encargo de R6a.2, D7).

- `LATIDO_SEG = 60`: el periodo del latido, en segundos (`EventSetTimer`).
- `TOPE_SESIONES = 32`: cuántos índices de sesión se piden como mucho por día. El bucle sube el
  índice hasta que la función devuelve `false` (error 4307, `ERR_MARKET_SESSION_INDEX`); el tope
  solo evita un bucle sin fin, y si se alcanza, `tope_alcanzado` es `true`.

## Los ficheros

`MQL5\Files\Botsito\journal_AAAAMMDD.jsonl`, uno por **día del servidor** (`srv`). Se abren con
`FILE_READ|FILE_WRITE|FILE_BIN|FILE_SHARE_READ` y se escribe al final (`FileSeek`): nunca se
truncan. `FILE_SHARE_READ` deja leerlos a otros mientras el EA los tiene abiertos, y copiarlos con
el EA puesto está medido dos veces en la demo: el 2026-12-06, con el Explorador, el fichero del día
validó entero, con su última línea completa (`docs/validation/REJILLA-H4.md`, «El EA en la demo y
la primera copia de su journal (2026-12-06)»); y el 2026-12-10, a una carpeta nueva, los seis
ficheros de la semana validaron a la primera, también el del día en curso
(`docs/validation/LECTURA-REJILLA-H4.md`, F2). Aun así, el fichero del día en curso lo tiene
abierto el EA y puede salir con la última línea cortada: la copia para una lectura se hace cuando
el día que interesa ya cerró (`docs/runbooks/DEMO-FTMO.md`, «Copiar el journal»).

- **La cadena sigue entre días y entre reinicios.** Al arrancar, el EA busca el journal más
  reciente de la carpeta y lee su última línea: si valida (acaba en LF, empieza por
  `{"v":<su versión>,"seq":` y acaba en `"prev":"<64 hex>"}`), sigue con su `seq + 1` y su hash
  (`cadena_anterior: sigue`); si
  no hay ninguno, empieza de cero (`ninguna`); si la última línea no valida, empieza una cadena
  nueva desde ceros (`rota`).
- El cambio de día abre el fichero del día nuevo; su primera línea (`cambio_de_dia`) lleva el `prev`
  de la última del día anterior. Con el EA corriendo seguido; si a medianoche no está puesto, el
  fichero del día lo abre lo primero que escriba (`arranque`, por ejemplo). En v3, `vela_h4` va
  detrás de `cambio_de_dia` y `sesiones` con el EA corriendo seguido. Tiene un caso de borde: si el
  EA arranca sin conexión antes del cambio de día, conecta ya en el día nuevo y lo primero que le
  llega en el día nuevo es un tick (`OnTick`) y no un latido (`OnTimer`, que mira el cambio de día
  antes de llamar a `AlConectar`), escribe `cuenta`, `reloj`, `sesiones` y `vela_h4` antes del
  `cambio_de_dia`, y la primera línea del fichero del día nuevo es entonces `cuenta`
  (`docs/validation/REJILLA-H4.md`, «Para la orden de cierre», 13; el orden, en `OnTimer` y
  `OnTick` de `mql5/Experts/Botsito.mq5`; leído en el código, sin medir en la demo).
- El validador lee uno o varios ficheros, en orden, como una sola cadena; una cadena nueva en medio
  solo es válida si la abre un `arranque` con `cadena_anterior: rota`:

      uv run python src/botsito/mql5bridge/journal.py <fichero> [<fichero>...]

## Cómo lo leerán F23 y F34

F23 (el journal del simulador en Python) escribe este mismo formato —los campos de §H.2 son las
claves de la tabla—, en la versión vigente cuando llegue, con el mismo validador; hoy el validador vive en `botsito.mql5bridge`, que `engine` no
puede importar (import-linter): cuando F23 lo necesite, el esquema baja a una capa que `engine` vea,
en su rama (Technical Debt). F34 compara la demo con el backtest línea a línea por `(día, ev, regla,
condicion)`, sin mirar `seq` ni `prev`, que solo prueban la integridad de cada lado. `vela_h4` (v3)
es un hecho de la plataforma, no una decisión, y solo lo escribe el EA: si F23 lo escribe y si F34
lo compara lo decide su rama.
