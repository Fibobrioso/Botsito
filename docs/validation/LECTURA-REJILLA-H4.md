# LECTURA-REJILLA-H4 · La lectura de R6a.8: el lector pre-registrado sobre el journal real de la demo

> PLANTILLA: informe de la rama `trabajo/lectura-rejilla-h4`. Estado: EN CURSO («Estado», al
> final). La base, la 0.0, el inventario 0.1, el auditor 0.2, F1, la parada de la copia, la pasada
> previa, el veredicto del lector, las dos frases de `mql5/JOURNAL.md`, «El encargo, punto por
> punto», las negativas de la guardia, las desviaciones, «Lo que no se pudo medir o decidir», «Para
> la orden de cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/lectura-rejilla-h4`, abierta el 2026-12-10 desde `main` en 396368b2 (el commit de
estado sobre el merge ad8f5de6 del tag `stable/F40l-copia-del-journal`). Encargo:
`docs/encargos/trabajo-lectura-rejilla-h4.md`, recibido a las 10:20 de Lima (`date`). Tramo: «R6a ·
La capa de MT5 que no decide operaciones (ADR-0082)». Riesgo: medio. Tag previsto al cerrar:
`stable/F40m-lectura-rejilla-h4` (no se crea en esta rama).

## Base, comprobada con git al abrir (2026-12-10, a las 10:20 de Lima por `date`)

- `git rev-parse main origin/main`: `396368b2cec47d0ac5dedd2c14b9ae9b0ad10367` las dos veces;
  `git status --short`, vacío (tras `git fetch origin`).
- `git rev-parse "stable/F40l-copia-del-journal^{commit}"` = `git rev-parse main^1` =
  `ad8f5de6dd9e0057c17879c775573c0fa458fcc1`; en origin (`git ls-remote --tags`: el tag anotado
  02e57d3d, el mismo que en local).
- CI de `main` sobre 396368b2: `gh run view 48565824802` da `ci`, `main`, headSha
  `396368b2cec47d0ac5dedd2c14b9ae9b0ad10367`, `completed` / `success`; la API de check-runs con el
  sha literal, `python completed success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.107 bytes (`wc -c`); `docs/state/DEUDA.md`: 90 viñetas
  (`grep -c '^- '`), las que esperaba el encargo.
- La apertura: commit `34fcc0ec` (encargo, contrato, Archivo 107, este informe y la fila del día),
  con su `make check` en verde y sellado (4270 passed, 6 xfailed, 22 min).

## 0.0 · Afirmaciones del consultor

Medidas en la rama recién abierta sobre `main` 396368b2 (los ficheros que miden no cambian en la
apertura), el 2026-12-10 entre las 10:21 y las 10:28 de Lima (`date`).

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | sha256 del yaml, el que fija el test; mínimos 5 y 3; orden NO CASA, CASA, INSUFICIENTE | CIERTA | `sha256sum docs/plan/REJILLA-H4.yaml` = `6a8d1115d9a023fafdbb4de7deb1b9659cb9df994ad3c1f4cffae85c2c6e600a`, el de `tests/unit/test_rejilla_h4_criterio.py:23`; `docs/plan/REJILLA-H4.yaml:31` `dias_minimo: 5`, `:32` `inicios_de_dia_minimo: 3`, `:35` «primero NO CASA; si no, CASA; si no, INSUFICIENTE». |
| 2 | El lector: ficheros o carpetas, `--commit` obligatorio, `--salida` salvo con `--solo-validar`; las tres salidas de la pasada previa; nombre raro o repetido, 2; no baja a subcarpetas | CIERTA, con un matiz | `scripts/leer_rejilla_h4.py:546-556` (los argumentos; sin `--salida` ni `--solo-validar`, `ap.error`, que sale con 2); `:568-570` (1 solo con «COPIA: NO VALE»); `:530-540` y `:565-567` (nombre que no es `journal_AAAAMMDD.jsonl`, o repetido, es `RejillaError` y salida 2, solo con `ERROR:` por stderr y ninguna línea COPIA); `:529` (`r.glob("journal_*.jsonl")`, sin bajar). Matiz: de una carpeta solo mira lo que casa con `journal_*.jsonl`; un fichero con otro nombre (un `.txt`, un `desktop.ini`) se ignora sin error. Por eso F2.1 comprueba que en la carpeta no hay nada más. |
| 3 | El runbook, «Copiar el journal» y «Lo que hace la sesión con una copia para la lectura», y no usar `journal.py` por la línea de órdenes | CIERTA | `docs/runbooks/DEMO-FTMO.md:397-416` (todos los `journal_*.jsonl` sueltos, con el EA puesto, a una carpeta nueva y vacía `data/rejilla_h4/copia-AAAAMMDD-HHMM/`, unos diez minutos después del cambio de día del servidor, hacia las 17:10 de Lima; si no vale, se repite una vez en otra carpeta nueva); `:418-431` (primero `--solo-validar`, el lector solo con «COPIA: VALE» o «COPIA: VALE SALVO EL ULTIMO FICHERO»; mirar las líneas de cada fichero, no solo la última; «Para una copia de lectura no se usa `journal.py` por la línea de órdenes, porque imprime cada apertura»). El runbook no nombra la herramienta de la copia; `Copy-Item` es de D1. |
| 4 | `mql5/JOURNAL.md`: la línea 10 y las dos frases, en 118-119 y 129-130 | CIERTA | `grep -n`: `:10` «Cambiar cualquier cosa de este documento es una **versión nueva**, con su lector.»; `:118-119` «… copiarlos con / el EA puesto **no está medido**: las copias de la demo se hicieron con el EA quitado.»; `:129-130` «En v3, `vela_h4` va / detrás de `cambio_de_dia` y `sesiones`, nunca delante.» |
| 5 | Ningún test fija el texto de las dos frases; solo nombran JOURNAL.md `test_leer_rejilla_h4.py` y `test_capa_mt5.py`, en docstring o comentario | CIERTA | Un guion de solo lectura de la carpeta de trabajo, con la lista de los 209 `tests/unit/*.py` y `tests/contract/*.py` sin `test_guardia_claude.py` (lo comprueba con un `assert`): `tests/contract/test_capa_mt5.py:16` (docstring) y `tests/unit/test_leer_rejilla_h4.py:5` (docstring) y `:612` (comentario, que nombra `COPIA-DEL-JOURNAL.md`: casa por la subcadena). El mismo guion sobre los 6 `.py` de `tests/integration`, `tests/regression`, `tests/differential`, `tests/golden` y la raíz de `tests/`: ninguno. Y sobre los 94 ADR que no prohíbe la LECTURA (`docs/adr/*.md` sin 0021, 0036, 0037, 0041, 0043, 0092 ni 0099): ninguno nombra `JOURNAL` ni dice «versión nueva», «no está medido» ni «nunca delante» (el auditor añade que ADR-0082:148-149 solo dice «un solo formato, versionado»). Ni test ni ADR fija las frases ni sostiene la regla de la línea 10: D7 no para. |
| 6 | REJILLA-H4.md, «Para la orden de cierre», puntos 10, 11 y 13 | CIERTA | `docs/validation/REJILLA-H4.md:628-631` (10: lo corrige la rama de la lectura «después de comprobar D7»); `:632-639` (11: se repiten «en la primera ocasión en que MetaTrader tenga que cerrarse por otro motivo… va al encargo de la rama de la lectura»); `:646-650` (13: el caso de borde, `AlConectar` antes de `OnTimer`). |
| 7 | `docs/state/DEUDA.md:27` es la del EA v3 de R6a.8 | CIERTA | `:27` «El EA v3 de R6a.8 … (REJILLA-H4.md, «Para la orden de cierre», 5; entera en HISTORIA, Technical Debt ACORTADA)»; entera en `docs/state/HISTORIA.md:25461`: «la lógica de cuándo escribe vela_h4 no tiene prueba dinámica propia, y no está medido qué hace tras un reinicio de MetaTrader ni si una deriva del reloj del ordenador mueve desfase_s». |
| 8 | R6a.8 en la hoja: «Hecho cuando» y su Estado | CIERTA | `docs/plan/HOJA-DE-RUTA.md:666-667` (el «Hecho cuando», literal) y `:668-676` (EN MARCHA, y acaba en «La lectura, en su propia rama, cuando el journal tenga la semana: primero la pasada previa, y el lector solo con la copia que vale.»). |
| 9 | Los anexos, en `docs/validation/anexos/<NOMBRE>/` | CIERTA | `ls docs/validation/anexos/`: `REJILLA-H4/`, `COPIA-DEL-JOURNAL`… (una carpeta por informe); `docs/validation/anexos/LECTURA-REJILLA-H4/` no existe aún. |
| 10 | ADR-0027 §4 con el recuadro de ADR-0090 §2 | CIERTA, con un matiz | `docs/adr/0027-…:23-26` (se verifica contra la rejilla H4 real; si no coincide, se abre una ambigüedad y el valor no se toca por su cuenta); `:28-35` (el recuadro: «`anclaje_h4` no cambia de valor ni de estado»); `docs/adr/0090-…:90-100` (§2, lo mismo). Matiz (del auditor): «no cambia de valor ni de estado» se dice allí de la DERIVACIÓN de A-28; ningún ADR dice qué pasa si la verificación CASA. Que no cambie salga lo que salga lo manda este encargo («Qué no cambia»). |
| 11 | El lector entero sale con 0 en los tres veredictos y 2 con un error; `--salida` lleva el mismo texto, con hora del servidor y UTC, sin precios | CIERTA, con un matiz | `scripts/leer_rejilla_h4.py:583-589` (`RejillaError` → 2; si no, escribe y sale con 0, sea cual sea el veredicto); `:587-588` (escribe en `--salida` y luego imprime las mismas líneas); `:396-400` (cada apertura, «servidor -> … UTC»); el journal no trae precios (`:12`). Matiz: un error que no sea `RejillaError` (un fichero ilegible, un `OSError` al escribir `--salida`) sale con la traza de Python y 1, no con 2. |
| 12 | `Botsito.mq5:47-48`: el EA da la vela por escrita aunque la escritura falle; con el disco lleno puede faltar una apertura sin rastro | CIERTA, con dos matices | `mql5/Experts/Botsito.mq5:42-49`: `JournalEscribir(srv, gmt, "vela_h4", …)` en la 47 y `g_ultima_h4 = apertura;` en la 48, sin mirar lo que devuelve; `JournalEscribir` devuelve `false` si no puede abrir o escribir (`mql5/Include/Botsito/Capa/Journal.mqh:246-250` y `:261-265`). Con `g_ultima_h4` ya puesta, `AperturaNueva` (`mql5/Include/Botsito/Capa/Reloj.mqh:76-79`: «distinta de 0 y de la última») no la deja repetir en los latidos siguientes de esa misma vela: la apertura no se reintenta en esa sesión del EA (solo un `arranque` nuevo, que pone `g_ultima_h4 = 0`, `Botsito.mq5:89`, la vuelve a escribir si la vela sigue en curso). Matiz 1: «sin rastro» vale para el journal, no para MetaTrader: el fallo se imprime en el registro de Expertos («no se pudo escribir en el journal», `Journal.mqh:263`), que esta rama no lee. Matiz 2: en el journal el fallo no deja salto de `seq` (`seq` y `prev` solo avanzan si escribe, `:266-268`), pero sí un hueco en el tiempo de los latidos; y una escritura a medias (`FileWriteArray` que escribe menos de lo pedido) no se borra: deja bytes sin LF en el fichero, que entonces no valida (eso lo ve la pasada previa). Si es así, solo puede restar aperturas, nunca dar un NO CASA. Qué hace MQL5 con el disco lleno no está medido. Va al informe como límite de la lectura y a «Para la orden de cierre» como deuda propuesta. |
| 13 | La guardia deja lanzar el lector con una carpeta de `data/rejilla_h4/` | CIERTA (medida sin lanzarlo) | El comando de F2 y el de F3, con una carpeta `data/rejilla_h4/copia-20261210-1710` aún inexistente y la salida a la carpeta de trabajo, pasados a `.claude/hooks/guardia.py` como JSON por la entrada estándar (sin ejecutarlos): los dos, salida 0 y sin texto (los deja). Control: el `xargs grep` que la guardia negó de verdad a las 10:25 (abajo), por la misma vía, sale con 2 y su negativa. El auditor llega a lo mismo por el código (`data/rejilla_h4` no es zona de la guardia, `.claude/hooks/guardia.py:819-824`). El guion es el de `main` (la rama no toca `scripts/`). Se verá con la carpeta real al lanzarlo. |

## 0.2 · El encargo frente al repo (auditor-encargo)

Lanzado justo después de abrir la rama, con su nombre y la LECTURA copiada entera; duró 10 min
36 s (lo que da su notificación). Su resumen: 41 afirmaciones, 29 correctas, 1 incorrecta y 11 con
matiz; 6 herencias no recogidas. Declaró dos lecturas fuera de lo que la LECTURA deja: el final de
R6a.7 (`HOJA-DE-RUTA.md:650-653`), que entró en un Read que empezaba en la 650, y los primeros 45
caracteres de las líneas «Estado:» de R6a (entre la 557 y la 677), para comprobar el «Depende de».
Ninguna es «Marcador» ni «Fechas fijas». De `tests/unit/test_puerta_holdout.py` solo sacó un número
de línea (la 56) con `cut`, sin leerla. La sesión leyó también `HOJA-DE-RUTA.md:650-653` al leer
R6a.8 (de la 650 a la 680) y lo declara igual.

Lo que cambia algo respecto al encargo (medido por la sesión donde se dice):

| # | Qué | Veredicto | Evidencia y qué se hace |
|---|---|---|---|
| a | El relato del 2026-12-07: «el disco C: lleno de las 08:49 a hacia las 09:53» | **FALSA** (es del relato, no de la 0.0, y no cambia ninguna decisión) | `docs/validation/GRABADOR-SIN-BUCLE.md:34`, leído por la sesión: «De las 08:49 a las 09:53 el control … creció hasta 68,8 GB … y se detuvo con el disco C: lleno»; `:35`: hacia las 10:00 `make check` seguía fallando por «No space left on device». El disco se llenó **hacia las 09:53** y seguía lleno a las 10:00; cuándo se liberó no lo dice (MetaTrader se encontró cerrado hacia las 11:34, `:36`). Este informe lo escribe así, y la ventana del disco lleno que encuadra la afirmación 12 es «desde hacia las 09:53», no «hasta». |
| b | La afirmación 12, «sin que quede rastro» | MATIZ (el de la 0.0) | Sin rastro en la cadena; con un `Print` en el registro de Expertos; y una escritura a medias deja el fichero sin validar. Si eso pasó el 7, la pasada previa dará NO VALE y repetir la copia no lo arregla: los bytes rotos estarían en el original. Las comprobaciones de Aleks en PowerShell (relato) dicen que el fichero del 7 no tiene líneas mal formadas. |
| c | D1, «Copy-Item … es la misma copia que describe el runbook» | MATIZ | El runbook no nombra herramienta (`DEMO-FTMO.md:397-405`); la copia del 2026-12-06 se hizo con el Explorador (`:414`). Que `Copy-Item` lea el fichero que el EA tiene abierto con `FILE_SHARE_READ` (`mql5/Include/Botsito/Capa/Journal.mqh:244-245`) no está medido: lo mide la copia de hoy. La frase a) de D7 dirá con qué herramienta se hizo cada copia. |
| d | El primer arranque, «09:37:49 de Lima» | MATIZ | 09:37:49 es la hora en que se puso el EA (`docs/state/HISTORIA.md:25322-25323`; `HOJA-DE-RUTA.md:669`); el runbook da el primer `arranque` a las 09:37:53 de Lima, 16:37:53 del servidor (`DEMO-FTMO.md:410-412`). El informe usa las dos, cada una con su fuente. |
| e | «fin» solo si el terminal se cierra con orden | MATIZ | `fin` se escribe en todo `OnDeinit` (`mql5/Experts/Botsito.mq5:123-127`): también al quitar el EA, cambiar el gráfico o los parámetros, recompilar o cambiar de cuenta. Que tras un corte brusco pueda faltar es razonable y no está medido. |
| f | D6, «el lector sale con 0 en los tres veredictos» | MATIZ | Sale con 0 (`scripts/leer_rejilla_h4.py:589`), pero INSUFICIENTE «no es un veredicto» (`docs/plan/REJILLA-H4.yaml:34`), y el lector lo imprime así (`:431`). |
| g | D7, «no obliga a recompilar ni a reinstalar» | MATIZ | La letra de la cláusula es «Si un commit posterior vuelve a tocar mql5/, hay que recompilar y reinstalar con Aleks» (`docs/encargos/trabajo-rejilla-h4-servidor.md:45`), y `JOURNAL.md` está en `mql5/`. Lo decide el consultor en D7: se declara como desviación decidida por él. Y tras F4 `git diff 80b6072e main -- mql5/` ya no saldrá vacío, mientras el «Qué es» de R6a.8 manda a la rama de la lectura comprobar que `mql5/` del commit es el del tag (`HOJA-DE-RUTA.md:658-660`): a «Para la orden de cierre». |
| h | La afirmación 13, «el cierre de copia-del-journal midió…» | MATIZ | Esa medida no está en el repo (se pidió para el mensaje final, `docs/encargos/trabajo-copia-del-journal.md:167`). La de esta rama sí (0.0, 13). |

Herencias que el encargo no recoge (H1 a H6 del auditor):

- **H1.** Si sale CASA, la `descripcion` de `anclaje_h4` en `knowledge/spec/parametros.yaml:323-330`
  (y su doc generado, `docs/spec/parametros.md`) dice que la verificación «sigue SIN HACER: la mide
  R6a.8», y queda vieja; también la de `broker_dst` («la rejilla real la mide R6a.8», `:172-174`).
  Es `knowledge/`, protegido: a «Para la orden de cierre», sin tocar valor ni estado (el de
  `anclaje_h4`, `estado: CONFIRMED`, `:339`). Medido por la sesión.
- **H2.** En el caso de borde de D7 b) también es falsa la frase de `mql5/JOURNAL.md:127-128`
  («su primera línea (`cambio_de_dia`) lleva el `prev` de la última del día anterior»): ahí la
  primera línea del fichero del día nuevo es `cuenta`, porque `JournalEscribir` abre el fichero por
  `Dia(srv)` (`Journal.mqh:239-253`) y `AlConectar` escribe `cuenta` primero (`Botsito.mq5:61`,
  frente a `cambio_de_dia` en la `:107`, dentro de `OnTimer`). Medido por la sesión. Decisión de la
  sesión, abajo (2).
- **H3.** La de la fila g: el «Qué es» de R6a.8 y la cláusula de D7, a «Para la orden de cierre».
- **H4.** La salida de la pasada previa sale por stdout; redirigida en Windows puede llevar CRLF, y
  `tests/contract/test_repository_integrity.py` rechaza un fichero de texto seguido con CRLF.
  Decisión de la sesión, abajo (3).
- **H5.** Más deudas que nombran piezas que la rama usa: van a la 0.1.
- **H6.** La excepción a RUMBO §6 (`docs/plan/RUMBO-2026-11.md:51`, «dos ramas de fidelidad (§1-§3)
  por cada una de infraestructura»): `trabajo/rejilla-h4-servidor` la llevó como decisión de Aleks y
  las ramas de F40e a F40l no la declararon. Esta rama no es de fidelidad y lo declara aquí, sin
  decidir nada (peso menor: la enmienda del 2026-11-24, `:39`, supedita §6 a ADR-0098 y ADR-0099).

Lo que el auditor no pudo comprobar, y la sesión tampoco: el relato entero de Aleks (el reinicio del
10, los recuentos 447/1062/1448/1448/555, que el 8 y el 9 no hubo cortes); si `Copy-Item` copia un
fichero abierto con `FILE_SHARE_READ`; si `FileWriteArray` escribe a medias con el disco lleno; si
`FileFlush` devuelve algo; y «Para la orden de cierre» de `COPIA-DEL-JOURNAL.md`, que la LECTURA no
deja leer entera (usó la D5 de su encargo y el registro de HISTORIA).

## 0.1 · Las deudas que toca la rama

`grep -n` en `docs/state/DEUDA.md` por `JOURNAL`, `rejilla`, `leer_rejilla`, `R6a.8`, `demo` y
`anclaje_h4`, más las que señaló el auditor por las piezas que la rama usa (H5). Ninguna se paga.

| Línea | Deuda (resumida) | Qué hace la rama |
|---|---|---|
| `:27` | El EA v3 de R6a.8: sin prueba dinámica de cuándo escribe `vela_h4`; sin medir qué hace tras un reinicio de MetaTrader ni si la deriva del reloj mueve `desfase_s` | **se deja** (D9): el informe recoge las dos observaciones de reinicio, como relato y con lo que enseñe la pasada previa; lo que aportan, a «Para la orden de cierre» |
| `:26` | El validador del journal vive en `botsito.mql5bridge`, que `engine` no importa | no aplica: la rama usa el validador a través del lector, no desde `engine` |
| `:31` | La comprobación del LF final en `UltimaLinea` (`Journal.mqh`) es redundante | no aplica: no se toca `mql5/Include/` |
| `:110` | mypy no pasa por `scripts/` | no aplica: la rama no toca `scripts/` |
| `:32` | Que el EA reinicie sus globales tras un cambio de símbolo | no aplica: un cambio de símbolo daría un `arranque` más, que la pasada previa enseñaría; nada que pagar |
| `:105` | HOLDOUT-EXPOSICIONES y otros llevan fechas de días reservados que cualquier sesión lee | se deja: es el origen de la LECTURA del encargo, que esta rama sigue (la fila se escribe y se mide solo por número de línea o `git diff -U0`) |
| `:106` | Grabador F17 1.1, sin prueba dinámica; dueño, la rama de la lectura del grabador, antes de que venza la prueba | no aplica: otra rama; comparte MetaTrader con el EA, y esta rama no lo toca |
| `:111` | Los puntos 3 y 7 de `revisor.md` se contradicen para HOLDOUT-EXPOSICIONES | se deja: la LECTURA del encargo lo resuelve para esta rama (solo el punto 3) |

## F1 · D7, comprobado antes de nada (2026-12-10, hacia las 10:27 de Lima)

    git diff --stat 80b6072e stable/F40d-rejilla-h4-servidor -- mql5/      (vacío)
    git diff --stat 80b6072e main -- mql5/                                 (vacío)
    git log --oneline 80b6072e..main -- mql5/                              (vacío)
    git rev-parse main:mql5/Include/Botsito/Capa/Generado.mqh             801c53a6bf58281a13e118129c8f2e2d52faee1f
    git rev-parse 80b6072e:mql5/Include/Botsito/Capa/Generado.mqh         801c53a6bf58281a13e118129c8f2e2d52faee1f

Además, `git rev-parse 80b6072e` = `80b6072e9f78eb662aa8da899e865257f085f833`, ancestro de `main`
(`git merge-base --is-ancestor`); el tag `stable/F40d-rejilla-h4-servidor` apunta al merge
`01d42865c90e8bd55f6d8a6d5fb516e544a801a2`. F1 sale como pide el encargo: `mql5/` de `main` es el
del commit instalado.

`data/rejilla_h4/` hoy (`ls -la`, solo nombres y bytes): `journal_20261206.jsonl` (5.798 bytes, la
copia del 2026-12-06), suelto; ninguna carpeta `copia-*` todavía.

## Las negativas de la guardia

| Hora (`date`, Lima) | Lo que se pidió | Lo que propuso | Lo que se hizo |
|---|---|---|---|
| 10:25:21 | `xargs grep -l -F 'JOURNAL.md' < lista` (afirmación 5, test a test) | «el guion, con la herramienta Write, y su ejecucion en OTRA llamada» | eso: un guion de solo lectura en la carpeta de trabajo (`buscar_journal_md.py`), lanzado en otra llamada |
| 10:26:41 | `export CLAUDE_PROJECT_DIR=…` delante de pasar un JSON a la guardia (afirmación 13) | «sin esa variable» | eso: la misma orden sin la variable |
| 10:27:04 | `ls -la data/rejilla_h4/ && git check-ignore … \|\| true` | delante de una ejecución, solo preparación; cada una en su llamada | eso: el `ls` solo; el `git check-ignore` no se repitió (no hacía falta) |

La hora es la de un `date` lanzado justo después de cada negativa.

## Lo que no pude medir

- El relato de la semana (lo cuenta Aleks): lo confirma o no la pasada previa, en F2.
- Si `Copy-Item` copia bien un fichero que el EA tiene abierto: lo mide la copia de hoy.
- Qué hace MQL5 con el disco lleno (`FileWriteArray` a medias, `FileFlush`): ni la sesión ni el
  auditor lo midieron; se lee el código y se dice (afirmación 12).
- La afirmación 13 con la carpeta real: medida con una carpeta que aún no existe; se verá al lanzar.

Exposiciones: ninguna más allá de la fila del día (las velas M1 de los `make check`).

## Decisiones de la sesión (sin parada)

No para, porque no se da ninguna de las tres condiciones del encargo:
- Ninguna afirmación de la 0.0 sale FALSA. La única FALSA, la del disco lleno, es del relato y no
  cambia ninguna decisión: el veredicto no depende de ella y D2 ya dice que no se excluye ninguna
  ventana.
- F1 sale vacía, y `Generado.mqh` es el mismo en los dos.
- Ningún test ni ADR fija el texto de las dos frases ni sostiene la regla de `mql5/JOURNAL.md:10`
  al pie de la letra (afirmación 5).

Las decisiones de la sesión para seguir:

1. **El relato del disco lleno se escribe como lo dice su fuente** (fila a): lleno desde hacia las
   09:53 del 7, sin hora medida de cuándo se liberó. Porque nada afirma más de lo que su cita
   sostiene.
2. **H2, sin tocar más líneas de las que D7 deja.** La frase b) nueva, la de `:129-130`, dirá
   también que en ese caso la primera línea del fichero del día nuevo es `cuenta`, no
   `cambio_de_dia`: así el párrafo no se contradice y la `:127-128` no se toca. Si Aleks o el
   consultor prefieren otra cosa, lo dicen al responder a la parada de la copia; si no, se hace así.
3. **H4, la salida de la pasada previa «tal cual».** Se captura redirigida a la carpeta de trabajo y
   se cuentan sus CR con Python antes de llevarla al repo. Sin CR, se copia con `cp`. Con CRLF, al
   anexo va la misma salida con CRLF cambiado por LF y nada más, hecho en la carpeta de trabajo
   (fuera del repo) y copiado con `cp`; el informe da el sha256 de las dos y lo declara como
   desviación. Porque «tal cual» es el texto, y el repositorio no admite CRLF.
4. **Lo que pide el auditor para el cierre** (H1, H3 y las filas a y g) va a «Para la orden de
   cierre» si el veredicto es CASA; con NO CASA o INSUFICIENTE, a la parada del veredicto.

## PARADA DE LA COPIA

Fase 0 y F1 hechas; espero la copia. Ningún `make check` corre mientras Aleks copia. Aleks dice el
nombre de la carpeta (`data/rejilla_h4/copia-AAAAMMDD-HHMM/`, nueva y vacía, hecha con `Copy-Item`
pasadas las 17:10 de Lima, con el EA puesto) y lo que le imprimió PowerShell (nombres y bytes). Su
mensaje se copia tal cual aquí y al final del encargo, con la hora de `date`, bajo «Respuesta del
consultor a la parada de la copia (la da Aleks)», en el commit de F3.
