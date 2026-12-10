# LECTURA-REJILLA-H4 · La lectura de R6a.8: el lector pre-registrado sobre el journal real de la demo

> PLANTILLA: informe de la rama `trabajo/lectura-rejilla-h4`. Estado: LISTA PARA REVISIÓN, NO
> cerrada («Estado», al final). La base, la 0.0, el inventario 0.1, el auditor 0.2, F1, la parada de la copia, la pasada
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
| 17:31:41 | `sha256sum docs/validation/anexos/LECTURA-REJILLA-H4/* && uv run python -c …` (contar los CR del anexo) | «el guion … y su ejecucion en OTRA llamada»; delante, solo preparación | eso: el `sha256sum` en una llamada y el `uv run python -c` en otra |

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

## Respuesta del consultor a la parada de la copia (la da Aleks)

Dos mensajes de Aleks, copiados tal cual (los mismos, con su hora, al final del encargo). El primero
llegó a las 11:16:47 de Lima (`date`) sin la carpeta ni la salida de PowerShell, y antes de la
copia: `data/rejilla_h4/` solo tenía el `journal_20261206.jsonl` suelto. La sesión no siguió y se
los pidió. El segundo, el que vale, llegó a las 17:30:09 de Lima (`date`).

Primer mensaje (11:16:47):

> Respuesta a la parada de la copia. La carpeta y lo que imprimió PowerShell van arriba. El consultor aprueba tus puntos 1 a 4 tal como los propones: el relato del disco como dice GRABADOR-SIN-BUCLE.md:34 (el error era del encargo, y va a la fila de ERRORES-RECURRENTES del cierre); la frase b) dice también que en ese caso de borde la primera línea del día es cuenta, sin tocar las líneas 127-128; si la pasada previa sale con CRLF, al anexo va el mismo texto con LF, con el sha256 de los dos y declarado como desviación; y lo de anclaje_h4 en parametros.yaml y lo de mql5/ en la hoja van a «Para la orden de cierre». Sigue con F2.

Segundo mensaje (17:30:09):

> C:\Users\USER\Desktop\Bot v3\data\rejilla_h4\copia-20261210-1729
>
> Name                     Length
> ----                     ------
> journal_20261206.jsonl   180180
> journal_20261207.jsonl   428197
> journal_20261208.jsonl   583716
> journal_20261209.jsonl   583716
> journal_20261210.jsonl   423918
> journal_20261211.jsonl    13168
>
> Respuesta a la parada de la copia. La carpeta y lo que imprimió PowerShell van arriba; la copia se hizo a las 17:29 de Lima, con MetaTrader abierto y el EA puesto. Son seis ficheros: el sexto es el del día del servidor que empezó a las 17:00 de Lima, el día en curso. El consultor aprueba tus puntos 1 a 4 tal como los propones: el relato del disco como dice GRABADOR-SIN-BUCLE.md:34 (el error era del encargo, y va a la fila de ERRORES-RECURRENTES del cierre); la frase b) dice también que en ese caso de borde la primera línea del día es cuenta, sin tocar las líneas 127-128; si la pasada previa sale con CRLF, al anexo va el mismo texto con LF, con el sha256 de los dos y declarado como desviación; y lo de anclaje_h4 en parametros.yaml y lo de mql5/ en la hoja van a «Para la orden de cierre». Sigue con F2.

Cómo se aplica, punto por punto:
1. El relato del disco, como dice `GRABADOR-SIN-BUCLE.md:34`: es lo que ya hace este informe (0.2,
   fila a, y «Los huecos», abajo). La fila de ERRORES-RECURRENTES, a «Para la orden de cierre».
2. La frase b) de D7 dirá también que en el caso de borde la primera línea del día es `cuenta`, sin
   tocar `mql5/JOURNAL.md:127-128`: en F4.
3. La pasada previa salió con CRLF: al anexo va el mismo texto con LF, con los dos sha256 (F2, abajo),
   y se declara como desviación.
4. Lo de `anclaje_h4` en `parametros.yaml` (H1) y lo de `mql5/` en la hoja (H3, fila g), a «Para la
   orden de cierre».

La copia: no dice con qué orden se hizo. D1 manda `Copy-Item`; el mensaje dice «PowerShell» y trae
un listado con nombre y bytes. Se hizo a las 17:29 de Lima, pasadas las 17:10 de D1, con el EA
puesto, en una carpeta nueva. Trae seis ficheros, uno más de los que esperaba el relato: el sexto,
`journal_20261211.jsonl`, es el del día del servidor en curso. D1 manda leer la copia entera, y se
lee entera.

## F2 · La pasada previa (2026-12-10, de las 17:30 a las 17:31 de Lima)

**1. La carpeta, sin abrir ningún fichero** (`ls -la`, `sha256sum` y `wc -l`). En la carpeta están
los seis `journal_*.jsonl` y nada más. Sus bytes son los mismos que imprimió PowerShell, uno a uno.
La lista entera está en el anexo (`lista-de-la-copia.txt`):

| Fichero | Bytes | Líneas | sha256 |
|---|---|---|---|
| `journal_20261206.jsonl` | 180180 | 447 | `ff8ad2a3…93fcf7` |
| `journal_20261207.jsonl` | 428197 | 1062 | `e27c4554…eb9a8a` |
| `journal_20261208.jsonl` | 583716 | 1448 | `612ab9bb…dfd223` |
| `journal_20261209.jsonl` | 583716 | 1448 | `032f7b25…d82ac5` |
| `journal_20261210.jsonl` | 423918 | 1050 | `bc72ee3b…7bc3c7` |
| `journal_20261211.jsonl` | 13168 | 32 | `36f68d65…c6e854` |

**2. La orden**, en su propia llamada, con la salida a la carpeta de trabajo. La guardia la dejó
pasar, y así la afirmación 13 queda medida con la carpeta real:

    uv run python scripts/leer_rejilla_h4.py data/rejilla_h4/copia-20261210-1729 --commit 80b6072e --solo-validar > <carpeta de trabajo>/previa.txt 2>&1

**3. La salida, tal cual** (copiada con LF; la desviación, en el punto 5):

    journal_20261206.jsonl: valida (abre una cadena nueva)
      lineas 447: arranque 1, cuenta 1, latido 442, reloj 1, sesiones 1, vela_h4 1
      arranque: cadena_anterior ninguna; simbolo el del criterio: si; capa_hash el de --commit: si; version_ea 1.2; build 6380
    journal_20261207.jsonl: valida (sigue la cadena de journal_20261206.jsonl)
      lineas 1062: arranque 1, cambio_de_dia 1, cuenta 1, latido 1049, reloj 1, sesiones 2, vela_h4 7
      arranque: cadena_anterior sigue; simbolo el del criterio: si; capa_hash el de --commit: si; version_ea 1.2; build 6380
    journal_20261208.jsonl: valida (sigue la cadena de journal_20261207.jsonl)
      lineas 1448: cambio_de_dia 1, latido 1440, sesiones 1, vela_h4 6
    journal_20261209.jsonl: valida (sigue la cadena de journal_20261208.jsonl)
      lineas 1448: cambio_de_dia 1, latido 1440, sesiones 1, vela_h4 6
    journal_20261210.jsonl: valida (sigue la cadena de journal_20261209.jsonl)
      lineas 1050: arranque 1, cambio_de_dia 1, cuenta 1, fin 1, latido 1037, reloj 1, sesiones 2, vela_h4 6
      arranque: cadena_anterior sigue; simbolo el del criterio: si; capa_hash el de --commit: si; version_ea 1.2; build 6380
    journal_20261211.jsonl: valida (sigue la cadena de journal_20261210.jsonl)
      lineas 32: cambio_de_dia 1, latido 29, sesiones 1, vela_h4 1
    COPIA: VALE

**4. D3, línea a línea.** La copia vale a la primera: «COPIA: VALE», no «VALE SALVO EL ULTIMO
FICHERO». Los seis ficheros validan, también el del día en curso, que sale con su última línea
completa. Hay tres arranques, los que esperaba el relato. Los tres dicen «si» en el símbolo y en el
capa_hash. La `cadena_anterior` es `ninguna` en el primero y `sigue` en los otros dos. Los tres
llevan `version_ea` 1.2 y `build` 6380, el build de cada arranque que pide D8. Ningún fichero abre
una cadena nueva salvo el primero, así que la pasada previa vería un día que faltara en medio. No se
da ninguna condición de PARADA y se pasa el lector.

**5. La desviación del CRLF** (punto 3 de la respuesta). Redirigida en Windows, la salida lleva CRLF:
1302 bytes, 16 CR en 16 líneas, sha256
`72cdda862b68ac5be4c26ee91bf8188ba0c9ef568b7120a2f8f1b3a415323d9d`. Al anexo
(`pasada-previa.txt`) va el mismo texto con cada CRLF cambiado por LF y nada más: 1286 bytes, 0 CR,
sha256 `36d17f8df265980b318b747f618c7861bde8cdeb6adb98ed01f0a4838a8d0fdc`. El cambio lo hizo un
guion de la carpeta de trabajo, fuera del repo (`a_lf.py`, que lee bytes, cambia `\r\n` por `\n` y
escribe bytes), y el fichero se llevó al anexo con `cp`.

**El relato de la semana frente a la pasada previa** (D9: como relato, sin sacar ninguna regla):

| Fichero (día del servidor) | Relato de Aleks | Lo que da la pasada previa |
|---|---|---|
| `journal_20261206` | primer arranque, 09:37:49 de Lima (09:37:53 por el runbook, 0.2 fila d); 447 líneas; arranque «ninguna» | 447 líneas; `arranque` 1 (`ninguna`, 1.2, build 6380); `fin` 0 |
| `journal_20261207` | suspensión probable de hacia las 04:49 a las 08:49 de Lima, sin confirmar; disco C: lleno desde hacia las 09:53 (0.2 fila a); MetaTrader cerrado de hacia las 11:34 a las 12:04:21, con el EA puesto a mano; 1062 líneas; arranque «sigue» | 1062 líneas; `arranque` 1 (`sigue`, 1.2, build 6380); `fin` 0 |
| `journal_20261208` | sin cortes; 1448 líneas | 1448 líneas; `arranque` 0; `fin` 0 |
| `journal_20261209` | sin cortes; 1448 líneas | 1448 líneas; `arranque` 0; `fin` 0 |
| `journal_20261210` | Windows Update reinició el equipo a las 02:00 de Lima; MetaTrader se abrió a las 08:45 y el EA volvió solo; a las 08:47, 555 líneas con un arranque «sigue» en la línea 547 | 1050 líneas (copiado a las 17:29); `arranque` 1 (`sigue`, 1.2, build 6380); `fin` 1 |
| `journal_20261211` | (no estaba en el relato: es el día en curso, empezado a las 17:00 de Lima) | 32 líneas; `arranque` 0; `fin` 0 |

En toda la copia hay 3 `arranque` y 1 `fin`. La pasada previa no da números de línea, así que la
línea 547 del relato no se puede comprobar con ella. El `fin` del 10 y la falta de un `fin` el 7 son
recuentos de la pasada previa. Qué cierre los produjo no lo mide esta rama, y no se saca ninguna
regla (D9; 0.2, fila e: `fin` se escribe en todo `OnDeinit`).

**El orden, para la frase b) de D7.** Los dos ficheros que tienen `arranque` y `cambio_de_dia` (el
del 7 y el del 10) no dicen, solo con sus recuentos, cuál de los dos va primero. La pasada previa no
permite afirmar nada del orden en el journal real, y no se afirma.

## F3 · El lector (2026-12-10, a las 17:31 de Lima)

**1. La orden, una sola vez**, en su propia llamada (la guardia la dejó pasar):

    uv run python scripts/leer_rejilla_h4.py data/rejilla_h4/copia-20261210-1729 --commit 80b6072e --salida <carpeta de trabajo>/lectura.txt > <carpeta de trabajo>/lectura-stdout.txt 2>&1

El `--salida` (`lectura.txt`) tiene 4924 bytes, 46 líneas, LF y sha256
`9874a1b7bbc8a7960ff24884c39b72b7475216ef43e5e91f2d889db80a8225ee`. Es lo que va al anexo, con `cp`,
como `lectura.txt`. Lo que se imprimió por pantalla, redirigido, es el mismo texto: medido con
Python, es igual al `--salida` si se lee en cp1252 y se le quitan los CR. Tiene 4966 bytes porque
lleva CRLF y sus cuatro caracteres no ASCII ocupan un byte cada uno. No va al repo.

**2. El anexo**, `docs/validation/anexos/LECTURA-REJILLA-H4/`. Tres ficheros, copiados con `cp`
desde la carpeta de trabajo, sin CR (medido) y con los mismos sha256 que sus originales:
`pasada-previa.txt` (`36d17f8d…`), `lectura.txt` (`9874a1b7…`) y `lista-de-la-copia.txt`
(`910d64b7…`). La lista se escribió a mano con lo que dieron `ls -la`, `wc -l` y `sha256sum`. A la
copia no se le pasó nada más.

**3. El veredicto, con las palabras del lector.** Las líneas de su informe, tal cual (las 26
aperturas, una por línea, están en el anexo, líneas 15 a 40):

    CRITERIO: docs/plan/REJILLA-H4.yaml (pre-registrado; sha256 6a8d1115d9a023fafdbb4de7deb1b9659cb9df994ad3c1f4cffae85c2c6e600a)
    REJILLA: anclaje_h4 = 17:00 America/New_York, velas de 240 min (la agregacion del repo)
    RELOJ DEL REGISTRO, como dato y sin uso en el veredicto: servidor = UTC + 120 min + verano de America/New_York (broker_offset_base y broker_dst)
    CAPA_HASH que cuenta: 6c846ba79456a1457e2b9e3b93cf56c0df140030730617fdee29cbe1ad059fda (Generado.mqh del commit 80b6072e)
    SIMBOLO que cuenta: EURUSD
    FICHEROS: 6, validan 6
    …
    LINEAS vela_h4 en los ficheros que validan: 27; cuentan 27
    APERTURAS DISTINTAS que cuentan: 26
    …
    RELOJ DEL REGISTRO: da el mismo instante en todas las lineas que cuentan
    QUE NO SON INICIO DE VELA: 0
    DIAS DE MERCADO distintos: 6 (minimo 5)
    INICIOS DE DIA: 5 (minimo 3)
    VEREDICTO: CASA
    LO QUE SIGUE (no lo decide el yaml): no lo decide este yaml; lo tiene escrito ADR-0027 §4 con su recuadro de ADR-0090 §2 -si no coincide, se abre una ambigüedad y el valor no se toca por su cuenta; anclaje_h4 no cambia de valor ni de estado-, y lo aplica la rama de la lectura. Este yaml no cambia ningún valor

**VEREDICTO: CASA.** Los recuentos son los del propio lector: 6 ficheros y los 6 validan; 27 líneas
`vela_h4` y cuentan las 27, así que no hay ninguna línea que no cuente ni ningún motivo que dar; 26
aperturas distintas, de las que 0 no son inicio de vela; 6 días de mercado distintos, con un mínimo
de 5; 5 inicios de día, con un mínimo de 3. El reloj del registro da el mismo instante en todas las
líneas que cuentan. El veredicto se lee en la línea «VEREDICTO:»; el código de salida no se usó.

En la lista de aperturas del lector, la última (línea 40 del anexo:
`2026-12-11T00:00:00 servidor -> 2026-12-10T22:00:00 UTC`, día de mercado del 2026-12-10, «inicio
de su dia si») sale del sexto fichero, el del día en curso. Cuenta porque el fichero valida y D1
manda leer la copia entera. No se excluyó ni se añadió ninguna línea.

**Los huecos (D2), como contexto y sin excluir ninguna ventana.** El 2026-12-07 de Lima, tres
ventanas en las que el EA pudo no escribir:
- la suspensión probable, de hacia las 04:49 a las 08:49 (`GRABADOR-SIN-BUCLE.md:33`, sin confirmar);
- el disco C: lleno, desde hacia las 09:53 (`:34`), y seguía lleno a las 10:00 (`:35`);
- MetaTrader cerrado, de hacia las 11:34 a las 12:04:21 (`:36-37`).

El 2026-12-10 de Lima, de las 02:00 a las 08:45, el reinicio de Windows Update (relato). El yaml
no excluye ventanas, y el lector las ha leído todas. Lo que digan esos huecos del EA no se lee del
veredicto. Límite de la lectura (afirmación 12): si una escritura de `vela_h4` falló en alguno de
ellos, la apertura falta sin rastro en el journal. Eso solo podría restar aperturas, y el lector no
da por falta ninguna.

**4. D6.** El veredicto es CASA, así que se sigue con F4 y la entrega. No se abre ninguna
ambigüedad, y `anclaje_h4` no se toca ni de valor ni de estado.

Lecturas declaradas en esta fase: `docs/validation/REJILLA-H4.md:424-473`, la sección «El EA en la
demo y la primera copia de su journal (2026-12-06)». La sesión la leyó para la frase a) de D7, que
manda decir lo que salió en la copia del 2026-12-06 citando REJILLA-H4.md, y la localizó por su
encabezado, al que apunta `DEMO-FTMO.md:412`. Además, `DEMO-FTMO.md:397-432` (el tramo de D1 y D3)
y `mql5/JOURNAL.md:108-135`.

F2 y F3 van en el commit `d35b513e`. Su `make check` salió en verde y sellado: 4270 passed,
6 xfailed, en 22 min 44 s; `CONTRATO:` y `G2:` en verde; sello sobre el árbol `d29e457c`.

## F4 · Las dos frases de `mql5/JOURNAL.md` (2026-12-10, hacia las 18:00 de Lima)

Se hace porque el veredicto fue CASA (D6), y con D7 comprobado en F1. Solo cambian las dos frases.
La línea 10 y las 127-128 quedan intactas: el diff empieza en la 118 y la siguiente parte empieza en
la 130 vieja, `git diff -U0`.

**a) La frase de las líneas 118-119.** Antes decía «… pero copiarlos con el EA puesto **no está
medido**: las copias de la demo se hicieron con el EA quitado.» Ahora dice que copiarlos con el EA
puesto está medido dos veces en la demo, y lo que salió cada vez:
- el 2026-12-06, con el Explorador, el fichero del día validó entero, con su última línea completa
  (REJILLA-H4.md:471-472);
- el 2026-12-10, desde PowerShell, los seis ficheros validaron a la primera, también el del día en
  curso (F2, arriba).

Añade que el fichero del día en curso puede salir con la última línea cortada, por lo que la copia
para una lectura se hace cuando el día ya cerró (`DEMO-FTMO.md:407-413`). La de hoy validó a la
primera, y así se dice. No nombra `Copy-Item`, porque el mensaje de Aleks no dice la orden: dice
«PowerShell».

**b) La frase de las líneas 129-130.** Antes decía «En v3, `vela_h4` va detrás de `cambio_de_dia`
y `sesiones`, nunca delante.» Pierde el «nunca delante» y dice que ese orden vale con el EA
corriendo seguido. Gana el caso de borde de REJILLA-H4.md, punto 13 (`:646-650`): si el EA arranca
sin conexión antes del cambio de día y conecta ya en el día nuevo, escribe `cuenta`, `reloj`,
`sesiones` y `vela_h4` antes del `cambio_de_dia`, y la primera línea del fichero del día nuevo es
entonces `cuenta`. Lo último es el punto 2 de la respuesta: no se tocan las líneas 127-128. No
afirma nada del journal real, porque la pasada previa no lo permite (F2, «El orden»).

**Las comprobaciones de D7:**
- Antes del commit, `git diff --stat 80b6072e -- mql5/`: `mql5/JOURNAL.md | 15 ++++++++++++---`,
  1 file changed, y ningún otro fichero.
- `git diff --stat 80b6072e HEAD -- mql5/`, tras el commit: en «La entrega».
- `uv run pytest tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py tests/contract/test_capa_mt5.py -q`:
  todo en verde.

**Desviación decidida por el consultor (D7):** cambiar `mql5/JOURNAL.md` no es una versión nueva
del journal y no obliga a recompilar ni a reinstalar. El formato, los eventos, el lector y lo que
escribe el EA no cambian, y `JOURNAL.md` no se compila. Desde este commit, `git diff 80b6072e
main -- mql5/` ya no sale vacío al cerrar la rama. Lo que eso pide en la hoja (0.2, fila g; H3) va a
«Para la orden de cierre».

## La entrega

**D7 tras el commit de F4** (`git diff --stat 80b6072e HEAD -- mql5/`, en su propia llamada):

     mql5/JOURNAL.md | 15 ++++++++++++---
     1 file changed, 12 insertions(+), 3 deletions(-)

**Lo que no cambia** (`git diff --stat main...HEAD`, tras F4):

     PROJECT_STATE.md                                   |   8 +-
     contrato.yaml                                      |  32 ++
     docs/encargos/trabajo-lectura-rejilla-h4.md        | 135 +++++++
     docs/state/HISTORIA.md                             |  97 +++++
     docs/validation/HOLDOUT-EXPOSICIONES.md            |   1 +
     docs/validation/LECTURA-REJILLA-H4.md              | 422 +++++++++++++++++++++
     .../anexos/LECTURA-REJILLA-H4/lectura.txt          |  46 +++
     .../LECTURA-REJILLA-H4/lista-de-la-copia.txt       |  11 +
     .../anexos/LECTURA-REJILLA-H4/pasada-previa.txt    |  16 +
     mql5/JOURNAL.md                                    |  15 +-
     10 files changed, 776 insertions(+), 7 deletions(-)

`PROJECT_STATE.md` mide 10.271 bytes (`wc -c`), por debajo del tope de 25.000.

Ningún fichero de `rutas_protegidas`: ni `docs/plan/REJILLA-H4.yaml`, ni `scripts/`, ni `tests/`, ni
`knowledge/`, ni `docs/adr/`, ni `docs/state/DEUDA.md`, ni `docs/plan/HOJA-DE-RUTA.md`, ni nada de
`mql5/` fuera de `JOURNAL.md`. `sha256sum docs/plan/REJILLA-H4.yaml` sigue en `6a8d1115…600a`
(medido tras F4). `anclaje_h4` no se tocó (`knowledge/` sin cambios en el diff).

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`; encargo tal cual | Hecho | `34fcc0ec`; «Base» |
| 2 | QUÉ NO CAMBIA: yaml, lector y tests; `anclaje_h4`; `knowledge/`; de `mql5/` solo `JOURNAL.md` y en F4; hoja y DEUDA; MetaTrader, `D:\` | Hecho | «La entrega»: el diff contra `main` y contra `80b6072e`; la sesión no abrió la carpeta de MetaTrader ni `D:\` |
| 3 | LECTURA | Hecho, con dos lecturas declaradas | `HOJA-DE-RUTA.md:650-653` (0.2) y `REJILLA-H4.md:424-473` (F3, «Lecturas declaradas»): fuera de los tramos por número que nombra el encargo, por las razones dichas; la copia, solo con `ls`, `sha256sum`, `wc -l` y el lector |
| 4 | D1: la copia, la hace Aleks pasadas las 17:10, con el EA puesto, carpeta nueva; se lee entera | Hecho | Respuesta de Aleks (17:29); seis ficheros, todos leídos |
| 5 | D2: criterio tal cual, ninguna ventana excluida, huecos como contexto | Hecho | F3, «Los huecos» |
| 6 | D3: pasada previa primero; líneas de cada fichero; símbolo, capa_hash, cadena | Hecho | F2, puntos 3 y 4 |
| 7 | D4: `--commit 80b6072e` | Hecho | F2 y F3, las órdenes |
| 8 | D5: anexo con las tres cosas; la copia fuera de git | Hecho de otra forma (la pasada previa, con LF) | F2.5 y F3.2; desviación 1 |
| 9 | D6: veredicto sin interpretar, leído en «VEREDICTO:» | Hecho | F3.3: CASA |
| 10 | D7: F1 antes; a) y b); diff solo `JOURNAL.md`; `test_capa_mt5.py` en verde | Hecho | F1; F4; «La entrega» |
| 11 | D8: el build de cada arranque; la deuda propuesta | Hecho | F2.4 (6380 los tres); «Para la orden de cierre», 3 |
| 12 | D9: DEUDA:27 no se paga; las dos observaciones como relato | Hecho | F2, el relato frente a la pasada previa; «Para la orden de cierre», 5 |
| 13 | El relato: recuento de `arranque` y `fin` por fichero | Hecho | F2, la tabla |
| 14 | FASE 0: 0.0, 0.1, 0.2, un commit, sin parada | Hecho | `e2bf874c` |
| 15 | F1 | Hecho | F1 |
| 16 | PARADA DE LA COPIA: la respuesta tal cual, con su hora, bajo la cabecera pedida, en el commit de F3 | Hecho | `d35b513e`; las dos respuestas, en el encargo y aquí |
| 17 | F2.1 a F2.4 | Hecho | F2 |
| 18 | F3.1 a F3.4 (el lector una vez; `cp`; el veredicto con sus palabras; D6) | Hecho | F3 |
| 19 | F4, un commit | Hecho | `b63160c5` |
| 20 | Cada commit: estadiar → `make check` → leer → commit; cada ejecución en su llamada; horas con `date` | Hecho | los cuatro `make check`, abajo |
| 21 | Negativas de la guardia, en el momento | Hecho | «Las negativas de la guardia»: cuatro, en las cuatro lo que propuso |
| 22 | La respuesta del consultor, puntos 1 a 4 | Hecho | «Respuesta del consultor…», cómo se aplica |
| 23 | ENTREGA: push como `fix/`, CI de Linux; revisor con su alcance; informe con lo pedido; frase final | Hecho | «La CI», «El revisor» |

Los `make check` de la rama, todos en verde y sellados: apertura `34fcc0ec` (4270 passed, 6 xfailed,
22 min), fase 0 `e2bf874c` (la misma cuenta), F3 `d35b513e` (4270 passed, 6 xfailed,
22 min 44 s, árbol `d29e457c`), F4 `b63160c5` (4270 passed, 6 xfailed, 22 min 44 s, árbol `1bd58194`).

## Desviaciones

1. **La salida de la pasada previa va al anexo con LF, no con los bytes de la redirección (CRLF).**
   Aprobada por el consultor (punto 3 de su respuesta): sha256 de las dos en F2.5.
2. **D7, decidida por el consultor:** `mql5/JOURNAL.md` cambia sin versión nueva y sin recompilar
   (F4).
3. **La primera respuesta de Aleks (11:16:47) no traía la copia:** la sesión no siguió y la pidió; se
   copian las dos.
4. **La copia trae seis ficheros, no los cinco del relato:** el sexto es el día en curso; valida y
   cuenta (D1, «se lee la copia entera»). Sin él, el veredicto no se ha recalculado: el encargo no
   lo pide y sería una cuenta a mano.
5. **Lecturas fuera de los tramos por número del encargo:** `HOJA-DE-RUTA.md:650-653` (0.2) y
   `REJILLA-H4.md:424-473` (F3).
6. **Un guion de la carpeta de trabajo escribió un fichero** (`a_lf.py`, la pasada previa con LF),
   fuera del repo; al repo solo entró con `cp`. Otro guion de solo lectura sacó del registro de la
   conversación el texto exacto de la primera respuesta de Aleks (`primer_mensaje.py`), porque el
   resumen de la conversación la traía de segunda mano.

## Lo que no se pudo medir o decidir

- Qué orden usó Aleks para copiar (D1 decía `Copy-Item`; su mensaje dice «PowerShell»).
- La línea 547 del relato (el arranque del 10): la pasada previa no da números de línea.
- Qué cierre produjo el `fin` del 10 ni por qué falta en el 7 (0.2, fila e).
- Qué hace MQL5 con el disco lleno (`FileWriteArray` a medias, `FileFlush`): se leyó el código
  (afirmación 12), no se midió.
- El orden de `arranque` y `cambio_de_dia` en el journal real (F2, «El orden»).

Exposiciones: ninguna más allá de la fila del día, que ya nombraba la pasada del lector (las horas
de apertura H4 del servidor, sin precios).

## Para la orden de cierre

1. **El Estado de R6a.8 en `docs/plan/HOJA-DE-RUTA.md`: HECHA.** Texto propuesto, en lugar del de
   `:668-676`: «HECHA (`trabajo/lectura-rejilla-h4`, `stable/F40m-lectura-rejilla-h4`;
   LECTURA-REJILLA-H4.md): la copia de la semana del 2026-12-06 al 2026-12-10 más el día en curso
   (`data/rejilla_h4/copia-20261210-1729/`, fuera de git; sha256 de cada fichero en
   `anexos/LECTURA-REJILLA-H4/lista-de-la-copia.txt`), «COPIA: VALE» a la primera, y el lector
   pre-registrado con `--commit 80b6072e`: VEREDICTO: CASA (26 aperturas, todas inicio de vela; 6 días
   de mercado y 5 inicios de día). `anclaje_h4` no cambia de valor ni de estado. Lo que queda de la
   demo, en DEUDA.md.» Cita: el «Hecho cuando» de `:666-667` («el journal trae las aperturas H4 de una
   semana con un cambio de día y caen a las 17:00 de Nueva York»), y F3 de este informe. Y en el
   «Qué es» (`:658-660`, H3 y fila g de la 0.2): que desde esta rama `mql5/` del commit difiere del
   del tag solo en `mql5/JOURNAL.md`, documentación que no se compila (D7 de este encargo).
2. **El recuadro de ADR-0027 §4** (no escrito: `docs/adr/` está protegido). Texto propuesto, junto
   al recuadro de ADR-0090 §2:
   «> **Recuadro del 2026-12-10 (`trabajo/lectura-rejilla-h4`): la verificación de este punto está
   > hecha.** El EA 1.2 escribió en la demo de FTMO las aperturas H4 del servidor del 2026-12-04 al
   > 2026-12-11 (hora del servidor), y el lector pre-registrado (`docs/plan/REJILLA-H4.yaml`,
   > `scripts/leer_rejilla_h4.py`) dio CASA: las 26 aperturas distintas son inicio de vela de la
   > rejilla de `anclaje_h4` (17:00 de Nueva York, 240 min), en 6 días de mercado y con 5 inicios de
   > día (LECTURA-REJILLA-H4.md, F3; su salida, en `anexos/LECTURA-REJILLA-H4/lectura.txt`). No se abre
   > ninguna ambigüedad y `anclaje_h4` no cambia de valor ni de estado.»
3. **La deuda de D8**, para `docs/state/DEUDA.md` (protegido aquí). Línea propuesta: «Las pruebas del
   script de la capa (`BotsitoPruebasCapa.mq5`) siguen sin repetirse en el build 6380 en el que corre
   el EA (REJILLA-H4.md, «Para la orden de cierre», 11): las ocasiones del 2026-12-07 y del 2026-12-10
   no se aprovecharon (LECTURA-REJILLA-H4.md, D8). Dueño: el desmontaje de la demo, antes de que
   venza la prueba (hacia el 2026-12-17), con el mismo `.ex5`, el golden v3 y el build del día
   apuntado.»
4. **La deuda de la afirmación 12** (CIERTA, con dos matices). Línea propuesta: «El EA v3 da la vela
   H4 por escrita aunque `JournalEscribir` falle (`mql5/Experts/Botsito.mq5:47-48` no mira lo que
   devuelve, y `g_ultima_h4` impide reintentarla en esa sesión del EA): con el disco lleno puede
   faltar una apertura sin rastro en el journal (solo un `Print` en Expertos). Solo resta aperturas,
   nunca da un NO CASA. Qué hace MQL5 con el disco lleno no está medido (LECTURA-REJILLA-H4.md, 0.0,
   12). Dueño: la próxima rama que toque el EA.»
5. **Lo que los dos reinicios aportan a `DEUDA.md:27`, sin sacarla.** Tras los dos, el EA volvió a
   escribir `arranque` con `cadena_anterior` `sigue`, el mismo símbolo, el mismo `capa_hash`, la
   versión 1.2 y el build 6380 (F2). La cadena siguió válida a través de los seis ficheros y el lector
   no encontró ninguna apertura que no fuera inicio de vela (F3). El del 2026-12-07 no dejó `fin` y el
   del 2026-12-10 sí. Es una observación de dos reinicios, no una prueba: sigue sin medir cuándo
   escribe `vela_h4` (sin prueba dinámica) y si una deriva del reloj mueve `desfase_s`. Propuesta: la
   línea `:27` gana «dos reinicios observados en la demo (2026-12-07 y 2026-12-10), con la cadena
   seguida (LECTURA-REJILLA-H4.md, F2)» y sigue abierta.
6. **Lo que queda por hacer con la demo antes de que venza la prueba (hacia el 2026-12-17):** las
   pruebas del script en el 6380 (punto 3); la lectura del grabador F17 1.1 (`DEUDA.md:106`, otra
   rama), que comparte MetaTrader; y decidir el desmontaje (quitar el EA, o dejarlo escribiendo): no
   lo decide esta rama. El journal sigue creciendo: una copia nueva no cambia esta lectura, que es la
   de `copia-20261210-1729`.
7. **H1: las descripciones de `knowledge/spec/parametros.yaml`** (punto 4 de la respuesta): la de
   `anclaje_h4` (`:323-330`, «sigue SIN HACER: la mide R6a.8») y la de `broker_dst` (`:172-174`)
   quedan viejas. Se corrigen en una rama con `knowledge/` en su contrato, con `botsito spec docs
   --escribir` en el mismo commit y el trailer `Fuente:`, sin tocar valor ni `estado: CONFIRMED`
   (`:339`).
8. **Para la fila de ERRORES-RECURRENTES del cierre:** el relato del disco lleno del encargo, que
   decía «de las 08:49 a hacia las 09:53» cuando su fuente dice que se llenó hacia las 09:53
   (`GRABADOR-SIN-BUCLE.md:34`; punto 1 de la respuesta: el error era del encargo); y la omisión
   del 2026-12-07, cuando no se repitieron las pruebas del script en la ocasión que fijó REJILLA-H4.md
   (D8: omisión del consultor). Más lo que encuentre el revisor.
9. **H6:** la rama no es de fidelidad y no lleva la excepción a RUMBO §6; se declara sin decidir
   nada (0.2).
10. **`PROJECT_STATE.md`:** la Next Action no tiene entrada propia de R6a.8 (la F dice «R6a, en los
    huecos»): nada sale ni entra por esta rama, salvo lo que el cierre escriba de Current
    Branch y Completed Features.

## Estado

LISTA PARA REVISIÓN, NO cerrada (2026-12-10). La lectura de R6a.8 está hecha: VEREDICTO: CASA. Las
dos frases de `mql5/JOURNAL.md`, corregidas. Faltan la CI de Linux por `fix/lectura-rejilla-h4` y
el revisor, que se apuntan abajo. La rama no cierra ni crea el tag: espera la orden de cierre de
Aleks.
