# El informe del auditor del encargo (subagente `auditor-encargo`), tal cual

Rama `trabajo/rejilla-h4-servidor`, fase 0, 2026-12-05. Lanzado tras abrir la rama, con el
`make check` de la apertura corriendo; solo leyó.

## Auditoría del encargo · trabajo/rejilla-h4-servidor · 2026-12-05

Todas las rutas son relativas a `C:\Users\USER\Desktop\Bot v3\`. No he escrito nada, no he lanzado make ni pytest y no he abierto material protegido. No he impreso ninguna fecha de días reservados.

**Resumen:** 60 afirmaciones: 47 correctas, 1 incorrecta y 12 con matiz. Hay 10 cosas que el repo pide y el encargo no recoge.

### Afirmaciones

| # | Afirmación (literal o resumida del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | 0.0.1 «La base de arriba»: main = origin/main = 4d759ccb; es el commit de estado sobre 7102a7e6; tag F40c; run 47579353891 en success; ninguna otra rama; PS en 23.983 bytes; 2317 tests | CORRECTA | `git rev-parse main origin/main` da 4d759ccb…; el padre es 7102a7e6, que es también `stable/F40c-limpieza-tests-ci^{commit}`. `gh run view 47579353891 --json` da headSha 4d759ccb, conclusion success. `git branch -a` y `git ls-remote --heads` solo dan main. `git show main:PROJECT_STATE.md \| wc -c` da 23983 (en la rama son 24308 tras la apertura). El recuento AST de `cli.py:82-93` da 2317, igual que `PROJECT_STATE.md:19` |
| 2 | 0.0.2 En mql5/ y tools/mql5/ ningún fuente llama a iTime ni nombra PERIOD_H4 | CORRECTA | Grep de `iTime\|PERIOD_H4` sobre las dos carpetas: 0 resultados. En mql5/ tampoco aparece ningún `PERIOD_` ni `Copy*` |
| 3 | 0.0.3 JOURNAL.md: versión nueva con su lector, validador estricto con `datos`, y la primera línea del día nuevo es `cambio_de_dia` | CORRECTA | `mql5/JOURNAL.md:9`, `:79-80`, `:107-108` |
| 4 | 0.0.4 VERSIONES=(1,2) y tabla de `datos` por evento; EA "1.10" y "1.1"; OnTimer escribe cambio_de_dia, sesiones y latido y llama a AlConectar | CORRECTA | `journal.py:45`, `:72-101` (una sola tabla para todas las versiones; ver #28). `Botsito.mq5:16`, `:19`, `:79-91` |
| 5 | 0.0.5 compilar.py tiene compilar, herramienta y pruebas; pruebas lanza el terminal con un ini que lo cierra al acabar, compara con --golden, y la comprobación aparte exige v=2 | CORRECTA | `compilar.py:403-426`, `:232-241` (ShutdownTerminal=1), `:369`, `:275-276`. El ejecutable no va fijo en el código: llega por `--terminal` (`:358`) |
| 6 | 0.0.6 Goldens en journal/ y journal_v2/, cada uno con continua (2 ficheros) y rota (1); el v2 sale de generar_golden_v2.py | CORRECTA | `find tests/golden`; existe `docs/validation/anexos/CAPA-GENERADA/fase1/generar_golden_v2.py` |
| 7 | 0.0.7 Los `datos` de cambio_de_dia, latido y fin se arman en Reloj.mqh | CORRECTA | `Reloj.mqh:18`, `:43`, `:67`. También están ahí los de arranque (`:72`) y reloj (`:23`) |
| 8 | 0.0.8 El sha256 de F17-HISTORIAL.yaml lo fija test_f17_historial_criterio.py | CORRECTA | `test_f17_historial_criterio.py:31`, `:72-74` |
| 9 | 0.0.9 agregacion.py (limites_entre, limites_del_dia, agregar) construye la rejilla, la usan el arnés y las primitivas, y scripts/ puede importarla | MATIZ | Las tres funciones existen (`agregacion.py:62`, `:76`, `:93`). El arnés usa `agregar` (`arnes.py:49`) y las primitivas `limites_entre` (`primitivas.py:31`). import-linter solo mira el paquete `botsito` (`pyproject.toml:66`), así que importarla desde scripts/ no viola ningún contrato. Hay un precedente más cercano que leer_historial_f17: `scripts/graficos_sesion.py:55` ya importa agregacion. **Pero `agregar` necesita velas M1** (`:93-107`) y el journal no trae precios: la rejilla sin velas sale de `limites_del_dia`/`limites_entre` (ver #41) |
| 10 | 0.0.10 El grabador rehace desde la hora siguiente al último CSV; a más de 72 h empieza de cero; F17-ORDENES dice que no vuelve solo | MATIZ | `GrabarTicksFTMO.mq5:17-18`, `:40`, `:274-292`; `F17-ORDENES.md:115-123`. Tres precisiones: (a) las 72 h se cuentan desde la hora siguiente al último CSV hasta el inicio de la hora en curso (`:275-282`); (b) «de cero» quiere decir «como la primera vez» desde la hora en curso, sin borrar nada (`:288-289`); (c) la propia cabecera del .mq5 dice que «un script no vuelve solo tras reiniciar» está **POR MEDIR** (`:23-26`) |
| 11 | 0.0.11 JOURNAL.md dice que copiar con el EA puesto no está medido | CORRECTA | `JOURNAL.md:98-99` |
| 12 | 0.0.12 state check compara el recuento de tests; cada test nuevo lo cambia | CORRECTA | `cli.py:130-138` y `Makefile:54`, `:82`. Cuenta las funciones `test_*` por AST en `tests/**/test_*.py`, anidadas incluidas; los casos parametrizados no suman |
| 13 | 0.0.13 La guardia niega lanzar compilar.py cambiado; no está medido journal.py cambiado sobre data\ | MATIZ | Según `CAPA-GENERADA.md:514-516`, la negativa fue porque «el codigo nombra la carpeta /, que contiene material protegido»: la guardia lee el guion cambiado como código sin revisar y niega lo que nombra rutas protegidas. No es «niega todo lo cambiado». Si journal.py cambiado pasa depende de lo que nombre. Que no está medido es cierto: R6a.2 nunca lo corrió sobre la demo |
| 14 | Tag previsto F40d | CORRECTA | `git for-each-ref refs/tags/stable/F40d*`: vacío. El último tag es F40c |
| 15 | Es otra rama seguida que no es de fidelidad, tras xdist, validar-en-lote y limpieza, con f17-corrida-historial entre medias | CORRECTA | Orden de tags: F39z (12-03), F40a f17-corrida (12-04), F40b (12-05), F40c (12-05) |
| 16 | Es una excepción al reparto de RUMBO §6 | CORRECTA | `RUMBO-2026-11.md:49-51` («dos ramas de fidelidad por cada una de infraestructura»). La enmienda de `:39` supedita ese reparto al ADR de C |
| 17 | La Next Action F ya dice «R6a, en los huecos» | CORRECTA | `PROJECT_STATE.md:28` |
| 18 | Las citas de la guardia: CAPA-GENERADA.md «La compilación… con «!»» y F17-ORDENES «Una vez: compilarlos…» | CORRECTA | `CAPA-GENERADA.md:514`; `F17-ORDENES.md:99-103` |
| 19 | R6a.8: el «Qué es» y el «Hecho cuando» citados | CORRECTA | `HOJA-DE-RUTA.md:654-655`, `:662-663`. El encargo no cita el resto del «Qué es»: «v2… tag vigente» (`:656-657`) y la derivación desde la M1 de F17 (`:657-659`). Ver herencias 3 y 4 |
| 20 | anclaje_h4 hoy es una DERIVACIÓN, no la verificación de ADR-0027 §4; si no coincide, se abre ambigüedad | CORRECTA | `parametros.yaml:325-331`; ADR-0027 `:23-34`; ADR-0090 `:90-100` |
| 21 | El EA no lee anclaje_h4, que es de categoría estrategia | CORRECTA | `parametros.yaml:318`. No está en `ENTRAN` (`generar_capa.py:59-80`). `grep -c anclaje Generado.mqh` da 0 |
| 22 | La sección de DEMO-FTMO.md citada deja la corrida para R6a.8 | CORRECTA | `DEMO-FTMO.md:297`, `:303-305` |
| 23 | Un evento nuevo es, por tanto, el formato v3 | CORRECTA | `JOURNAL.md:9`, `:79-80`; el validador rechaza un ev desconocido (`journal.py:201-203`) |
| 24 | La prueba gratuita está viva y el grabador corre desde el 2026-12-04 | CORRECTA | `HOJA-DE-RUTA.md:789`; `F17-CORRIDA-HISTORIAL.md:503`, `:870`. Que dura 14 días está en `:256`. Que se abrió el 3 es dato de Aleks |
| 25 | ADR-0082 D7: nada de MT5 se supone | CORRECTA | ADR-0082 `:143-149` |
| 26 | Las deudas de las globales tras un cambio de símbolo y de UltimaLinea | CORRECTA | `PROJECT_STATE.md:83`, `:82` |
| 27 | D1: Generado.mqh no cambia, así que CAPA_HASH tampoco | CORRECTA | El hash es el del fichero sin su línea (`Generado.mqh:11`, `:1604`) y ningún D toca los yaml ni el generador |
| 28 | D1: el validador lee cada línea por su `v`; `vela_h4` solo existe en la 3 | MATIZ | Hoy `DATOS` es una sola tabla para todas las versiones (`journal.py:72-101`) y la exigencia de hash para capa_hash solo está para v2 (`:197`). Hay que partir la tabla por versión y extender NULAS (`:65`). Cabe en el contrato |
| 29 | D2: al final de AlConectar, detrás de `sesiones`, solo se llega con la cuenta leída y sin negativa | CORRECTA | `Botsito.mq5:34-53` |
| 30 | D2: en OnTimer, tras el bloque de cambio_de_dia y sesiones y antes del latido | CORRECTA | `Botsito.mq5:83-89`. AlConectar va detrás del latido (`:90`) |
| 31 | D2: «así cambio_de_dia sigue siendo la primera línea del fichero de cada día» | MATIZ | `JournalEscribir` abre el fichero por `Dia(srv)` (`Journal.mqh:238-253`), así que también pueden abrir un día `arranque` (OnInit), `fin` (OnDeinit) y la tanda de AlConectar disparada desde OnTick (`Botsito.mq5:93-96`) si la cuenta aún no estaba leída a medianoche. Ahora se suma `vela_h4` a esa tanda. Solo se cumple con el EA corriendo seguido |
| 32 | D2: la función que arma los datos va en Reloj.mqh para que la use el script | CORRECTA | El script incluye Reloj.mqh (`BotsitoPruebasCapa.mq5:31`); Reloj usa `Iso` de Journal.mqh, que se incluye antes |
| 33 | D2: la global nueva se pone a 0 en OnInit, con las demás | CORRECTA | `Botsito.mq5:66-67`. El test exige que la asignación esté en el tramo recto de OnInit (`test_capa_mt5.py:258-282`) |
| 34 | D3: "1.20" y "1.2", `v` 3 | CORRECTA | Hoy son "1.10" en los dos (`Botsito.mq5:16`, `BotsitoPruebasCapa.mq5:25`). Los decimales dentro de textos no los mira el test (`test_capa_mt5.py:287-293`). `v` sale de `JOURNAL_VERSION` (`Journal.mqh:13`) |
| 35 | D3: «lo que el golden lleve en version_ea sigue la forma del v2» | MATIZ | El golden v2 lleva `"1.0"`, no "1.1" (`BotsitoPruebasCapa.mq5:85`; los tres `arranque` del golden v2). La frase admite dos lecturas: conservar "1.0" o la forma "X.Y" |
| 36 | D3: en compilar.py, lo mínimo (aceptar 3 y que la ayuda nombre el golden v3) y «nada más de ese fichero» | MATIZ | La «ayuda» es el docstring (`:29`); `--golden` no tiene help en argparse (`:416`). Con «nada más» quedan falsos `:31`, `:57`, `:258`, el mensaje de `:276` y el texto que imprime `:390` («valida como v2»), que irá a los anexos de la mañana |
| 37 | D3: «los lectores y los golden de v1 y v2 siguen como están, con sus tests» | MATIZ | `test_journal_mql5.py:195-199` usa `v=3` como versión que el lector no conoce: tiene que cambiar. `test_compilar_mql5.py:230-252` («no v2») también; ese cambio lo pide D3. Los dos están en el contrato, así que no hay PARADA, pero la frase no es literal |
| 38 | D3: el generador va a los anexos, como generar_golden_v2.py, y el script escribe el golden byte a byte | CORRECTA | `generar_golden_v2.py:1-13` (recibe origen y salida por argumento); `BotsitoPruebasCapa.mq5:111-144` |
| 39 | D4: el modelo es F17-HISTORIAL.yaml con su test | CORRECTA | `test_f17_historial_criterio.py` entero |
| 40 | D4a «fichero a fichero… un fichero que no valide no cuenta» junto con D5 «reutiliza el validador de journal.py» | **INCORRECTA** | Validado solo, cada fichero que no es el primero de su cadena falla: su primera línea lleva el `prev` del día anterior (`JOURNAL.md:107-108`) y `leer` lanza «prev sin linea anterior» (`journal.py:251-252`). El propio test lo fija: «el segundo dia solo: su primer prev no tiene linea anterior» (`test_journal_mql5.py:215-216`). Además, «tras un `arranque`» necesita el contexto de los ficheros anteriores, porque el arranque está en el fichero del primer día. Escrito así, una semana da INSUFICIENTE siempre, o la sesión tiene que inventar un modo de validar |
| 41 | D4c y D5: «la agregación de velas que ya usa el motor» | MATIZ | `agregar` exige M1 (`agregacion.py:93-107`); el journal no las trae y D6 prohíbe la de F17. Lo que se puede reutilizar es `limites_del_dia`/`limites_entre` (`:62-90`): las usan `agregar` por dentro, las primitivas (`:31`) y `cases/relojes.py:41`, `:140`. El periodo H4 vive en código, no en el registro (`cases/relojes.py:60` MINUTOS_H4) |
| 42 | D4e: lo que sigue lo escribe ADR-0027 §4 con el recuadro de ADR-0090 | CORRECTA | ADR-0027 `:23-34` |
| 43 | D5: el lector lee el yaml y el registro y no lleva ninguna cifra de negocio | MATIZ | Ninguna guardia lo vigila en scripts/: `test_no_business_literals.py:146` y `test_registro_accessors.py:31` solo recorren src/botsito. Precedente: `leer_historial_f17.py:54-58` lleva "America/New_York", y `leer_ordenes_f17.py` importa su `RelojServidor` (`scripts/README.md`), que es el reloj del registro de D4b. "EURUSD" puede salir de `registro.texto("instrumento")` (`parametros.yaml:1808-1817`). En la demo el símbolo es literalmente `EURUSD` (journal congelado de EA-CONEXION) |
| 44 | D5: un journal v2 sin el evento da INSUFICIENTE, no error | CORRECTA | Es coherente con D4a: journal.py lee v2 (`:45`) y no trae `vela_h4` |
| 45 | D6: ADR-0099 §5 y el `no_autoriza` de F17-HISTORIAL.yaml | CORRECTA | ADR-0099 `:164-165`; `F17-HISTORIAL.yaml:51` |
| 46 | D7: el runbook pide «el compilado del tag vigente» | CORRECTA | `DEMO-FTMO.md:319-320`. La hoja dice lo mismo en R6a.8 (`:656-657`) |
| 47 | D7: compilar --instalar compila el índice e instala | CORRECTA | `compilar.py:98-114`, `:219-229`, `:323-324` |
| 48 | D8: relanzar el grabador según F17-ORDENES («Cada vez: el grabador») y la regla de las 72 h | CORRECTA | `F17-ORDENES.md:109-124`; con las precisiones de #10 |
| 49 | D8: R6a.1 no midió un reinicio del terminal | CORRECTA | Los reinicios de R6a.1 fueron quitar y volver a poner el EA (`DEMO-FTMO.md:270-274`; `EA-CONEXION.md:835-852`) |
| 50 | D8: «el criterio descarta líneas si el reloj del ordenador se va» | MATIZ | `desfase_s` es `TimeTradeServer − TimeGMT` (`JOURNAL.md:53-55`). ADR-0090 acotó el reloj comparando `time_current` con `time_gmt`, no con `desfase_s` (`:59-65`). Nada en el repo mide que una deriva del reloj del PC mueva `desfase_s`. Si no lo mueve, el filtro «reloj dudoso» de D4b no puede saltar |
| 51 | D9: las semanas de marzo y octubre en que Europa y EE. UU. no cambian la hora a la vez caen en meses reservados | CORRECTA | `parametros.yaml:332-334`; `PROJECT_STATE.md:28`; CLAUDE.md (marzo) |
| 52 | La línea de deuda de los README de mql5/ sigue abierta | CORRECTA | `PROJECT_STATE.md:157` |
| 53 | test_capa_mt5.py sigue fijando que no hay funciones de trading | CORRECTA | `test_capa_mt5.py:572-574`. Que no pide historia no lo fija ningún test (herencia 8) |
| 54 | F4: un solo fallo aceptado en la CI (test_state_check_ok_on_real_repo, por el nombre fix/) | CORRECTA | `test_cli.py:54-64`; `cli.py:123-128`; la CI se dispara con `fix/**` (`ci.yml:4`) |
| 55 | Domingo antes de las 17:00 de Lima, que es cuando abre el mercado | CORRECTA | El ancla es 17:00 America/New_York (`parametros.yaml:320`, `:340`); el PC está en Lima sin cambio de hora (ADR-0090 `:61-62`); en diciembre Lima y NY van ambas a −5 |
| 56 | La mañana: «una línea vela_h4 detrás de sesiones» | MATIZ | Solo si iTime no da 0 en esa llamada. Si da 0, D2 no escribe, y la primera `vela_h4` llegaría en OnTimer detrás de un `latido`. No está medido (ADR-0082 D7) |
| 57 | La prueba dura hasta el 17 y la semana del 7 al 11 cabe entera | CORRECTA | 14 días desde el 3 (`F17-CORRIDA-HISTORIAL.md:8`, `:256`) |
| 58 | R6a.8 no tiene línea de Estado, y su «Qué es» dice v2 | CORRECTA | `HOJA-DE-RUTA.md:652-663`, `:656` |
| 59 | La línea de Technical Debt del validador dice «v1 y v2» | CORRECTA | `PROJECT_STATE.md:78` |
| 60 | D1 a D5 caben en rutas_permitidas | CORRECTA | No he encontrado ningún test fuera del contrato que fije VERSIONES, "1.10"/"1.1" del EA, los eventos, la ayuda de compilar.py o que cuente ficheros de tests/golden/. Ningún test lee scripts/README.md ni JOURNAL.md ni DEMO-FTMO.md. Con un riesgo: herencia 2 |

### Lo que el repo pide y el encargo no recoge

| # | Qué | Dónde lo pide | Evidencia |
|---|---|---|---|
| 1 | Las roturas y los «visto en rojo» se hacen en un clon desechable, no en el árbol de trabajo. El generador del golden toma su raíz por argumento | ERRORES-RECURRENTES, fila de capa-generada (a3); CLAUDE.md, «Ensayos aislados» 1 y 2 | `ERRORES-RECURRENTES.md:120`; CLAUDE.md |
| 2 | `test_exportar_ticks_ftmo.py:20`, `test_grabar_ticks_ftmo.py:19` y `test_medir_ordenes_ftmo.py:43`, que están **fuera del contrato**, importan `llamadas_de_trading`, `sin_textos` y `sin_comentarios` de test_capa_mt5.py. ExportarTicksFTMO usa CopyRates (`:173`). Si para fijar «no pide historia» se amplía ese helper, se rompe un test de fuera, y eso es PARADA. El test tiene que ser una función aparte | La estructura de los tests | `grep "from tests.contract.test_capa_mt5"` |
| 3 | R6a.8 «Qué es» dice que las aperturas «se pueden derivar de la M1… de F17», y D6 dice que eso pide un ADR. «Para la orden de cierre» no lo toca | Hoja | `HOJA-DE-RUTA.md:657-659` |
| 4 | R6a.8 «Qué es»: «el del repo en el tag vigente», frente a D7. Tampoco está en «Para la orden de cierre» | Hoja | `HOJA-DE-RUTA.md:656-657` |
| 5 | Con «No reescribas el resto», `DEMO-FTMO.md:299` («el EA es la versión 1.1», en presente) queda falsa | CLAUDE.md: «Nada afirma más de lo que su cita sostiene» | `DEMO-FTMO.md:299` |
| 6 | Los textos de compilar.py que D3 deja falsos (#36) | La misma regla | `compilar.py:31`, `:57`, `:258`, `:276`, `:390` |
| 7 | El caso «una última línea v2 da rota en v3», que es lo que D8 evita apartando los journals. El script solo prueba v1 frente a la versión vigente | Precedente: CAPA-GENERADA.md:499-500 («en los dos sentidos») | `BotsitoPruebasCapa.mq5:164-177` |
| 8 | Ningún test estático fija «solo iTime con índice 0, sin Copy*»; solo lo mira el revisor a mano | QUÉ NO ENTRA y alcance del revisor | `test_capa_mt5.py` entero |
| 9 | Los guiones de los anexos no pasan por lint, y scripts/ no pasa por mypy (el lector y el generador) | Technical Debt; pyproject | `PROJECT_STATE.md:148`; `pyproject.toml:61` |
| 10 | Las `comprobaciones` del contrato no incluyen test_journal_demo_cierre.py, que sí está en rutas_permitidas | Contrato | `contrato.yaml:11-15`, `:45` |

Un dato que pide el encargo: la sección «Cómo lo leerán F23 y F34» (`JOURNAL.md:114-120`) dice que F34 compara línea a línea por `(día, ev, regla, condicion)`. `vela_h4` solo existe en la demo, así que hace falta una frase.

**Qué otros sitios dicen qué versión hay**

- **src/botsito:**
  - `journal.py:1-8`, `:22`, `:45`, `:63-65`, `:110`, `:198` y `:291` (el texto de ayuda de argparse dice «v1 o v2»).
  - `compilar.py:29`, `:31`, `:57`, `:258`, `:276`, `:390`.
- **mql5:**
  - `Botsito.mq5:7`, `:16`, `:17`, `:19`.
  - `BotsitoPruebasCapa.mq5:3`, `:9`, `:15`, `:25`, `:26`, `:65`, `:68`, `:164`, `:170`, `:177`, `:194`.
  - `Journal.mqh:4`, `:13`, `:120`, `:155-158`.
  - `JOURNAL.md:1`, `:7`, `:11-24`, `:49-64`, `:66`, `:85`.
  - `README.md:8`, `:14-15` («que es v2» queda falso).
  - `Experts/README.md:6`; `Scripts/README.md:5`.
  - `Include/Botsito/README.md` ya decía «v1»; es la deuda.
- **tests:**
  - `test_journal_mql5.py:2-3`, `:195-199`, `:272`, `:336` («formato v2»).
  - `test_compilar_mql5.py:214-244`.
  - `tests/golden/README.md`.
  - El "1.1" de `test_leer_demo_ftmo.py` y el "1.10" de `test_ingesta_rejilla.py` son de otras cosas.
- **docs/runbooks:** `DEMO-FTMO.md:297`, `:299`, `:302`, `:307-310`, `:330`. El "1.1" de `:137` es otra versión: la del script MedirDemoFTMO.
- **scripts/ y .github/:** ninguno.
- **Fuera de esa lista:** `PROJECT_STATE.md:78` y `HOJA-DE-RUTA.md:656`.

### Comandos del encargo

| # | Comando | Existe y se ejecuta así | Evidencia |
|---|---|---|---|
| 1 | `make check > make-check.log 2>&1` | Sí | `Makefile:82` |
| 2 | `uv run pytest <seis ficheros> -q` (contrato) | Sí; dos de los ficheros aún no existen; falta test_journal_demo_cierre | `contrato.yaml:45` |
| 3 | `uv run python src/botsito/mql5bridge/compilar.py compilar --repo . --metaeditor "<exe>" --salida <anexos> --instalar "<datos>" mql5/Experts/Botsito.mq5 mql5/Scripts/BotsitoPruebasCapa.mq5` | Sí. Existe `--etiqueta`, útil para que los logs de cada rotura no se pisen (`:316`). Con `--instalar`, una rotura que compila **se instala** (`:323-324`); la reinstalación limpia final es obligatoria antes de poner el EA | `compilar.py:404-411` |
| 4 | `… compilar.py pruebas --terminal "<exe>" --datos "<datos>" --simbolo EURUSD --golden tests/golden/journal_v3 --salida <anexos> --repo .` | Sí; las seis opciones son obligatorias | `compilar.py:412-418` |
| 5 | `--sustituir RUTA VIEJO NUEVO` para las dos roturas | Existe, y el texto viejo tiene que aparecer exactamente una vez (`:159-166`). La rotura «el script escribe la línea con `v` 2» no se puede hacer en el script con la arquitectura de hoy: `v` sale de `#define JOURNAL_VERSION` en Journal.mqh (`:13`, `:124`), salvo que el script arme esa línea a mano | `compilar.py:410` |
| 6 | `uv run python src/botsito/mql5bridge/journal.py <ficheros>` | Sí | `journal.py:289-306` |
| 7 | `uv run botsito state check` (implícito en 0.0.12) | Sí | `cli.py:3167-3169` |
| 8 | Un `gh run view` suelto | Sí; lo usé con el run de main | — |

### Lo que no pude comprobar

- La página de iTime de mql5.com: no tengo red.
- Que la prueba se abrió el 2026-12-03: es dato de Aleks, aunque coincide con F17-CORRIDA.
- Comportamientos de MT5 que el encargo no afirma pero de los que depende la mañana: si iTime da 0 al primer arranque (#56), si `desfase_s` se mueve con la deriva del PC (#50), y si el EA vuelve solo tras reiniciar el terminal.
- Si la guardia deja lanzar journal.py cambiado: no lo ejecuté.
- El estado de make check y de los tests: no lancé nada, por instrucción.
- Si hay ahora un Botsito v2 puesto en algún gráfico del terminal.
- Las fechas del golden: el v2 usa fechas sintéticas de finales de octubre de 2026, un mes declarado reservado (`PROJECT_STATE.md:28`). Las líneas `vela_h4` del golden v3 heredarían esas fechas. No comprobé si esos días están en alguna partición: para saberlo habría que listar reservados. Lo tiene que decidir el consultor frente al alcance del revisor («ninguna frase nueva con fechas de días reservados»).
- Dos negativas a comandos míos. El hook de solo lectura negó `git tag --points-at`; usé `git for-each-ref`. La guardia negó una asignación `f=$(…)`; seguí la forma que ella propone (sin variable, con Glob).

### Lo más grave

**1. D4a y D5 no encajan tal como están escritos.** El criterio valida «fichero a fichero» y la lectura reutiliza el validador de journal.py. Pero con ese validador cada fichero de día que no abre su cadena falla solo: su primera línea lleva el `prev` del día anterior (`journal.py:251-252`), y `test_journal_mql5.py:215-216` lo fija. Además, «las líneas escritas tras un `arranque`» exige leer los ficheros anteriores. Escrito así, una semana de varios días da INSUFICIENTE siempre, o la sesión tiene que inventar un modo de validar que el yaml no dice. Ese yaml es «decisión del consultor y no se cambia sin PARADA», así que es una PARADA de fase 0: «que D1 a D5 no se puedan cumplir tal cual». Hay que definir qué es «un fichero que valida» y de dónde sale su contexto.

**2. Al mismo yaml le falta precisar la rejilla (#41).** «La agregación de velas» no sirve sin velas. Lo que se puede reutilizar es `limites_del_dia`/`limites_entre`.

**3. Para el trabajo de la noche, el riesgo concreto es la herencia 2.** Si el test de «no pide historia» se hace ampliando `llamadas_de_trading`, rompe `test_exportar_ticks_ftmo.py`, que está fuera del contrato.

Lo demás son matices de redacción que no cambian lo que se pide: compilar.py «nada más», «con sus tests» y DEMO-FTMO.md:299.
