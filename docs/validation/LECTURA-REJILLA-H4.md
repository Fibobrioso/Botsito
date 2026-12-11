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

La copia: no dice con qué orden se hizo. D1 manda `Copy-Item`; el mensaje dice que PowerShell imprimió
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

## F3 · El lector (2026-12-10, a las 17:30 de Lima; el `--salida` es de las 17:30:37)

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
- el 2026-12-10, a una carpeta nueva, los seis ficheros validaron a la primera, también el del día
  en curso (F2, arriba).

Añade que el fichero del día en curso puede salir con la última línea cortada, por lo que la copia
para una lectura se hace cuando el día ya cerró (`DEMO-FTMO.md:407-413`). La de hoy validó a la
primera, y así se dice. No nombra herramienta para la de hoy, porque el mensaje de Aleks no dice la
orden: solo que PowerShell imprimió el listado. En `b63160c5` decía «desde PowerShell»; lo quitó el
hallazgo b4 del revisor.

**b) La frase de las líneas 129-130.** Antes decía «En v3, `vela_h4` va detrás de `cambio_de_dia`
y `sesiones`, nunca delante.» Pierde el «nunca delante» y dice que ese orden vale con el EA
corriendo seguido. Gana el caso de borde de REJILLA-H4.md, punto 13 (`:646-650`): si el EA arranca
sin conexión antes del cambio de día y conecta ya en el día nuevo, escribe `cuenta`, `reloj`,
`sesiones` y `vela_h4` antes del `cambio_de_dia`, y la primera línea del fichero del día nuevo es
entonces `cuenta`. Lo último es el punto 2 de la respuesta: no se tocan las líneas 127-128. No
afirma nada del journal real, porque la pasada previa no lo permite (F2, «El orden»).

Tras el revisor (hallazgo b3), la frase gana además una condición que pide el código: lo primero que
le llega al EA en el día nuevo tiene que ser un tick (`OnTick`), no un latido. `OnTimer` mira el
cambio de día antes de llamar a `AlConectar` (`mql5/Experts/Botsito.mq5:105-115`, frente a
`:118-121`). Es una lectura del código, no una medida. El texto de D7 b) y el punto 13 de
REJILLA-H4.md no la llevan: desviación 7.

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

`PROJECT_STATE.md` mide 10.271 bytes (`wc -c`) tras F4 y 10.313 tras el commit de la entrega, que
cambia su Current Feature: por debajo del tope de 25.000. Las cifras de este diff son las de F4
(`b63160c5`); los commits de después solo hacen crecer el informe y cambian `PROJECT_STATE.md` y
`mql5/JOURNAL.md` (tras el revisor).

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
| 10 | D7: F1 antes; a) y b); diff solo `JOURNAL.md`; `test_capa_mt5.py` en verde | Hecho de otra forma (b) lleva la condición del tick, desviación 7) | F1; F4; «La entrega» |
| 11 | D8: el build de cada arranque; la deuda propuesta | Hecho | F2.4 (6380 los tres); «Para la orden de cierre», 3 |
| 12 | D9: DEUDA:27 no se paga; las dos observaciones como relato | Hecho | F2, el relato frente a la pasada previa; «Para la orden de cierre», 5 |
| 13 | El relato: recuento de `arranque` y `fin` por fichero | Hecho | F2, la tabla |
| 14 | FASE 0: 0.0, 0.1, 0.2, un commit, sin parada | Hecho | `e2bf874c` |
| 15 | F1 | Hecho | F1 |
| 16 | PARADA DE LA COPIA: la respuesta tal cual, con su hora, bajo la cabecera pedida, en el commit de F3 | Hecho | `d35b513e`; las dos respuestas, en el encargo y aquí |
| 17 | F2.1 a F2.4 | Hecho | F2 |
| 18 | F3.1 a F3.4 (el lector una vez; `cp`; el veredicto con sus palabras; D6) | Hecho de otra forma (los guiones de la carpeta de trabajo no se ensayaron en un clon, desviación 6) | F3 |
| 19 | F4, un commit | Hecho | `b63160c5` |
| 20 | Cada commit: estadiar → `make check` → leer → commit; cada ejecución en su llamada; horas con `date` | Hecho | los cuatro `make check`, abajo |
| 21 | Negativas de la guardia, en el momento | Hecho | «Las negativas de la guardia»: cuatro, en las cuatro lo que propuso |
| 22 | La respuesta del consultor, puntos 1 a 4 | Hecho | «Respuesta del consultor…», cómo se aplica |
| 23 | ENTREGA: push como `fix/`, CI de Linux; revisor con su alcance; informe con lo pedido; frase final | Hecho | «La CI de Linux», «El revisor» y «Lo que se hizo con los hallazgos del revisor», al final |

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
6. **Dos guiones de la carpeta de trabajo escribieron un fichero cada uno, y los dos fuera del repo.**
   - `a_lf.py` hizo la pasada previa con LF.
   - `primer_mensaje.py` sacó del registro de la conversación el texto exacto de la primera
     respuesta de Aleks, porque el resumen de la conversación la traía de segunda mano, y lo dejó en
     `mensajes.txt` (corregido tras el revisor, a1: en `2ea8b937` se le llamaba «de solo lectura»).

   Los dos toman la ruta de salida de un argumento (`CLAUDE.md`, «Ensayos aislados», 2). No se
   ensayaron en un clon desechable, como pide F3.2 para un guion (hallazgo b5): esa regla protege el
   repo de un guion que escriba en él, y estos no escribieron nada en el repo. Al anexo solo entró la
   salida de `a_lf.py`, con `cp`.
7. **La frase b) de `mql5/JOURNAL.md` lleva una condición que D7 b) no trae** (hallazgo b3 del
   revisor, por lectura del código): el caso de borde solo se da si lo primero que llega en el día
   nuevo es un tick y no un latido (F4). Sin ella, la frase afirmaría más de lo que el código
   sostiene. Lo revisa el consultor; si prefiere el texto de D7 tal cual, se vuelve a él.

## Lo que no se pudo medir o decidir

- Qué orden usó Aleks para copiar: D1 decía `Copy-Item`, y su mensaje solo dice que PowerShell
  imprimió el listado.
- Si el caso de borde de la frase b) se da en la demo: sale de leer el código, no se midió (b3).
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
   no encontró ninguna apertura que no fuera inicio de vela (F3). El fichero del 7 tiene 0 `fin` y el
   del 10 tiene 1. Qué cierre escribió ese `fin` no lo mide esta rama: `fin` se escribe en todo
   `OnDeinit` (corregido tras el revisor, a2). Es una observación de dos reinicios, no una prueba:
   sigue sin medir cuándo escribe `vela_h4` (sin prueba dinámica) y si una deriva del reloj mueve `desfase_s`. Propuesta: la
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
   (D8: omisión del consultor). Y del revisor: la frase b) de D7 y el punto 13 de REJILLA-H4.md
   describían el caso de borde sin la condición del tick (b3). Es el patrón 5: una afirmación sobre
   cómo se comporta un mecanismo, escrita sin leer el código entero.
9. **H6:** la rama no es de fidelidad y no lleva la excepción a RUMBO §6; se declara sin decidir
   nada (0.2).
10. **`PROJECT_STATE.md`:** la Next Action no tiene entrada propia de R6a.8 (la F dice «R6a, en los
    huecos»): nada sale ni entra por esta rama, salvo lo que el cierre escriba de Current
    Branch y Completed Features.
11. **`mql5/JOURNAL.md:10`** («Cambiar cualquier cosa de este documento es una **versión nueva**»)
    queda más ancha que la regla que D7 dice que es: la de las constantes del formato (hallazgo b7
    del revisor). Se propone acotarla así en una rama con `mql5/JOURNAL.md` en su contrato. No se
    hace aquí, porque D7 deja tocar solo las dos frases.
12. **El punto 13 de REJILLA-H4.md** (informe cerrado) describe el caso de borde sin la condición del
    tick (b3). Se propone un recuadro de corrección en una rama que lo tenga en su contrato.

## La CI de Linux

`git push origin trabajo/lectura-rejilla-h4:refs/heads/fix/lectura-rejilla-h4` con `2ea8b937`: run
`48675780937` (`gh run view`), `make check` en rojo SOLO por
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama
'trabajo/lectura-rejilla-h4'; la rama actual es 'fix/lectura-rejilla-h4'»), el único fallo que el
encargo acepta: `1 failed, 4172 passed, 103 skipped in 384.54s` (`gh run view 48675780937
--log-failed`). El run del último commit lo da el mensaje final a Aleks («Estado»).

## El revisor (primera pasada, sobre `2ea8b937`)

Lanzado con la rama, la LECTURA del encargo copiada entera, lo que la sesión leyó de más, el comando
de HOLDOUT con `-U0` y el alcance que añade el encargo; duró 7 min 9 s (lo que da su notificación).
Su informe, tal cual:

## Informe del revisor · trabajo/lectura-rejilla-h4 · 2026-12-10

HEAD 2ea8b937, base 396368b2 (`git merge-base main HEAD`). Commits: 34fcc0ec, e2bf874c, d35b513e, b63160c5, 2ea8b937. `git status --short` vacío. `origin/fix/lectura-rejilla-h4` = 2ea8b937.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 2 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | La desviación 6 llama a `primer_mensaje.py` «guion de solo lectura», pero escribe un fichero: abre `argv[2]` en modo `"w"` y deja `mensajes.txt` (23.313 bytes) en la carpeta de trabajo. Ninguno de los dos guiones que escriben (`a_lf.py`, `primer_mensaje.py`) escribe en el repo, y los dos toman la ruta de salida de un argumento (CLAUDE.md, «Ensayos aislados» 2, se cumple). Lo que falla es la descripción del informe. | `docs/validation/LECTURA-REJILLA-H4.md:498-500` («Otro guion de solo lectura sacó…»); `C:\Users\USER\AppData\Local\Temp\claude\s\922727032818\scratchpad\primer_mensaje.py:6,20-21` (`salida = sys.argv[2]` … `with open(salida, "w", …) as g: g.write(…)`); `stat`: `mensajes.txt` 17:32:55.8, `primer_mensaje.py` 17:32:52.6 |
| a2 | importa | «Para la orden de cierre» 5 atribuye el `fin` del día 10 al reinicio («El del 2026-12-07 no dejó `fin` y el del 2026-12-10 sí»). El propio informe dice que eso no se mide: la pasada previa solo cuenta un `fin` en el fichero, y `fin` se escribe en todo `OnDeinit`. | `LECTURA-REJILLA-H4.md:551-552` frente a `:303-305` («Qué cierre los produjo no lo mide esta rama») y `:506`; `pasada-previa.txt:12` (`fin 1`); `mql5/Experts/Botsito.mq5:123-126` |
| a3 | menor | La hora de F3 no casa con la del fichero: el informe dice «a las 17:31», y el `--salida` del lector se escribió a las 17:30:37, 21 s después de la pasada previa (17:30:16). | `LECTURA-REJILLA-H4.md:311`; `stat -c '%y'` sobre la carpeta de trabajo: `previa.txt 17:30:16.748`, `lectura.txt 17:30:37.187`, `lectura-stdout.txt 17:30:37.193` |
| a4 | menor | «La entrega» da cifras de F4 que ya no valen en HEAD: el diffstat dice 422 líneas para el informe (hoy 582) y PROJECT_STATE.md figura con 10.271 bytes, cuando HEAD tiene 10.313 (el commit de entrega cambió Current Feature). | `LECTURA-REJILLA-H4.md:438,445`; `git cat-file -s HEAD:PROJECT_STATE.md` → 10313, `b63160c5:` → 10271; `git diff --stat main...HEAD` → `LECTURA-REJILLA-H4.md | 582` |

Comprobado sin hallazgos:
- **Contrato.** `contrato_rama.py` da: `CONTRATO: 10 ficheros dentro del contrato … 3 comprobaciones` y `G2: fila … del 2026-12-10 … estadiada`.
  - `botsito state check` da OK.
  - `pytest` de los tres ficheros del contrato: todo en verde (67 puntos, `[100%]`).
  - `make-check.log`: `4270 passed, 6 xfailed`. Dice `SELLO: make check en verde sobre el arbol 97c4dbc9…`, que es `git rev-parse HEAD^{tree}`. `PICO DE MEMORIA … 587 MiB`.
- **`Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`: la salida está vacía.
- **Holdout.** La rama no toca nada de `knowledge/`. `git diff -U0` de HOLDOUT-EXPOSICIONES trae una sola fila, del 2026-12-10, que nombra la rama: velas M1 del `make check` y el lector sobre la copia, sin libros, imágenes ni casos reservados.
- **Regímenes de cambio.** El diff no toca `knowledge/evidence`, `feedback`, `data/manifests`, `corpus` ni `libros.yaml`. HISTORIA.md solo suma un trozo (`@@ -27622,0 +27623,97`) con `# Archivo 107`; el PS de main tiene 94 líneas y el Archivo, 97 con su cabecera.
- **Ambigüedades, ADR, citas de la spec, evidencia nueva.** No hay ninguna en el diff.
- **Informes cerrados.** El único `docs/validation` de main que cambia es HOLDOUT, por su fila (el punto 7 no se aplica, según la LECTURA).
- **Copias.** Ni copias ni ficheros con sufijo de copia en el diff ni en el árbol.
- **Citas del informe, comprobadas contra su fuente:**
  - `test_rejilla_h4_criterio.py:23` (SHA256); `REJILLA-H4.yaml:31,32,35`.
  - `leer_rejilla_h4.py:529,544-556,568-570,583-589`.
  - `Botsito.mq5:42-49,61,89,107,123-127`; `Journal.mqh:244-268`; `Reloj.mqh:76-79`.
  - `DEUDA.md:27`; `HISTORIA.md:25461`; `GRABADOR-SIN-BUCLE.md:33-37`; `DEMO-FTMO.md:397-431`; `REJILLA-H4.md:424-473,628-650`.
  - ADR-0027:23-35 y ADR-0090:90-100 (solo «Decision»); `HOJA-DE-RUTA.md:654-676`.
  - Todas casan. Las cifras de la base (PS de main, 10107 bytes; DEUDA, 90 viñetas; tag `^{commit}` = `main^1` = ad8f5de6) también.

### Eje (b) · Encargo
Resumen: 1 bloquea, 4 importa, 2 menor. Requisitos: 34 hechos (2 de ellos de otra forma, declarados), 1 parcial, 2 no hechos (pendientes de la entrega).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | BASE: sha, tag, CI, ninguna rama, PS 10.107, DEUDA 90 | Hecho | informe :15-30; `git cat-file -s main:PROJECT_STATE.md` 10107; `grep -c '^- '` 90; `git rev-parse` ad8f5de6 ×2 |
| 2 | CONTRATO tal cual (rutas, protegidas, comprobaciones, tramo) | Hecho | `contrato.yaml:1-32` frente a encargo :13-16 |
| 3 | Encargo copiado tal cual | Hecho (no comparable con el original) | `docs/encargos/trabajo-lectura-rejilla-h4.md:1-110`; luego solo +25 líneas al final (`git diff --numstat 34fcc0ec HEAD` → `25 0`) |
| 4 | QUÉ NO CAMBIA: yaml, lector y sus tests | Hecho | `sha256sum docs/plan/REJILLA-H4.yaml` → 6a8d1115…600a; ni `scripts/` ni `tests/` en `git diff --name-status` |
| 5 | `anclaje_h4` ni de valor ni de estado; nada de `knowledge/` | Hecho | `git diff --name-status main...HEAD -- knowledge/` vacío |
| 6 | De `mql5/` solo JOURNAL.md, y en F4 | Hecho | `git diff --stat 80b6072e HEAD -- mql5/` → `mql5/JOURNAL.md | 15`, 1 file; en `git log --stat` solo b63160c5 toca `mql5/` |
| 7 | HOJA y DEUDA sin tocar; propuestas en «Para la orden de cierre» | Hecho | no están en el diff; informe :514-575 |
| 8 | LECTURA | Hecho de otra forma (declarado) | lecturas de más: `HOJA-DE-RUTA.md:650-653` y `REJILLA-H4.md:424-473`, en :57-62, :375-379 y la desviación 5 |
| 9 | D1 copia de Aleks, pasadas las 17:10, carpeta nueva, leída entera | Hecho | encargo :124-135; `ls -la data/rejilla_h4/` (una carpeta `copia-*` y el fichero del día 6 suelto) |
| 10 | D2 sin excluir ventanas; huecos como contexto | Hecho | informe :360-370; `lectura.txt:13` «27; cuentan 27» |
| 11 | D3 pasada previa primero, líneas de cada fichero, símbolo/capa_hash/cadena | Hecho | informe :275-281; `pasada-previa.txt:3,6,13` |
| 12 | D4 `--commit 80b6072e` | Hecho | informe :254, :315 |
| 13 | D5 anexo con 3 ficheros; la copia fuera de git | Hecho de otra forma (LF, aprobado) | anexos: `sha256sum` 9874a1b7…, 910d64b7…, 36d17f8d…, iguales a los de la carpeta de trabajo; `previa.txt` 72cdda86… (CRLF, 1302 B) |
| 14 | D6 veredicto sin interpretar, leído en «VEREDICTO:» | Hecho | informe :332-347 = `lectura.txt` 1-6, 13-14, 41-46 (`diff` → IGUALES) |
| 15 | D7 a) frase de 118-119 | Hecho, con hallazgo b4 | `mql5/JOURNAL.md:118-125` |
| 16 | D7 b) frase de 129-130, sin tocar 127-128 | Hecho, con hallazgo b3 | `git diff main...HEAD -- mql5/JOURNAL.md` (127-128 intactas) |
| 17 | D8 build de cada arranque; deuda propuesta con dueño | Hecho | `pasada-previa.txt:3,6,13` (build 6380); informe :536-541 |
| 18 | D9 DEUDA:27 no se paga; observaciones como relato | Hecho | informe :291-305, :548-555 |
| 19 | Recuento de `arranque`/`fin` por fichero | Hecho | informe :293-302 |
| 20 | 0.0 con sus 13 afirmaciones | Hecho | informe :37-51 |
| 21 | 0.1 (:27, y :26/:31/:110 como «no aplica») | Hecho | informe :111-120 |
| 22 | 0.2 auditor-encargo | Hecho | informe :53-104 |
| 23 | Fase 0 en un commit, sección «sin parada», por qué no para | Hecho | e2bf874c (solo el informe); informe :159-167; ninguna cabecera dice «Lo que necesito que decidas» |
| 24 | F1 vacía; Generado.mqh igual | Hecho | vuelto a ejecutar: los tres vacíos; 801c53a6… en main, 80b6072e y HEAD |
| 25 | Parada de la copia; respuesta tal cual, con hora y cabecera, en el encargo y en el informe, dentro del commit de F3 | Hecho | `diff` de encargo :118-135 contra informe :201-218 → IGUALES; d35b513e toca el encargo (+25) |
| 26 | F2.1-F2.4 | Hecho | `sha256sum` y `wc -l` de la copia, vueltos a pasar: iguales a `lista-de-la-copia.txt:5-11` (2212895 B, 5487 líneas); solo hay 6 `journal_*.jsonl` |
| 27 | F3.1 el lector una sola vez | Hecho | un solo `lectura.txt`/`lectura-stdout.txt` en la carpeta de trabajo, los dos de las 17:30:37 |
| 28 | F3.2 con `cp`; un guion se ensaya antes en un clon | Hecho, con hallazgo b5 | informe :283-289 y :323-327 |
| 29 | F3.3 el veredicto con las palabras del lector; recuentos suyos; huecos | Hecho | véase el 14; informe :349-353 |
| 30 | F4 en un commit; diff solo de JOURNAL.md; test_capa_mt5 en verde | Hecho | b63160c5; `pytest` de los tres ficheros en verde |
| 31 | `make check` antes de cada commit | Hecho | HEAD sellado (árbol 97c4dbc9); los demás pasaron el hook del sello |
| 32 | Negativas de la guardia, en el momento | Hecho | informe :140-147 |
| 33 | Puntos 1-4 de la respuesta aplicados | Hecho | informe :220-228; JOURNAL.md:136-139; anexo con LF; «Para la orden de cierre» 7 y 1 |
| 34 | Push como fix/ y CI de Linux | Parcial | `git rev-parse origin/fix/lectura-rejilla-h4` = 2ea8b937; la CI corre y no está en el informe |
| 35 | Informe con relato, veredicto y los 6 contenidos de «Para la orden de cierre» | Hecho | informe :291-300, :349, :516-560 |
| 36 | Frase final «Rama lista para revisión, NO cerrada.» | No hecho (pendiente) | `grep -n "Rama lista para revisión"` sobre el informe: nada; el informe acaba en :579-582 |
| 37 | El informe del revisor pegado | No hecho (pendiente) | no hay sección «El revisor» (`grep -n "^#"`) |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | bloquea | Faltan cosas que el encargo pide: la frase final y las secciones de la CI y del revisor. Es lo esperable antes de pegar este informe, pero hasta entonces la rama no está lista. | encargo :107-110; informe :577-582 («Faltan la CI … y el revisor, que se apuntan abajo»), y debajo no hay nada |
| b2 | importa | «El encargo, punto por punto» marca la fila 23 (ENTREGA) como «Hecho» y remite a «La CI» y «El revisor», dos secciones que no existen. | informe :478; `grep -n "^#"` no da ni «La CI» ni «El revisor» |
| b3 | importa | La frase b) nueva afirma sin condición que, si el EA arranca sin conexión antes del cambio de día y conecta en el día nuevo, «escribe `cuenta`, `reloj`, `sesiones` y `vela_h4` antes del `cambio_de_dia`» y que la primera línea es entonces `cuenta`. Según el código, eso solo ocurre si el primer evento del día nuevo es un `OnTick`. `OnTimer` corre cada 60 s, con conexión o sin ella, y mira el cambio de día ANTES de llamar a `AlConectar`. Así que, si el primer latido del día nuevo llega antes que el tick, la primera línea es `cambio_de_dia`. El texto viene de REJILLA-H4.md, punto 13, que D7 b) manda usar: el defecto es de origen, pero la frase no dice lo medido. | `mql5/JOURNAL.md:136-139`; `Botsito.mq5:96` (`EventSetTimer(LATIDO_SEG)`), `:24` (`LATIDO_SEG 60`), `:105-107` (`CambioDeDia` → `cambio_de_dia`) antes de `:115` (`AlConectar()`), `:118-121` (`OnTick` → `AlConectar`); `Reloj.mqh:12-16`; `REJILLA-H4.md:646-649`. Lectura del código, no medida |
| b4 | importa | La frase a) dice que la copia del 2026-12-10 se hizo «desde PowerShell». El mensaje de Aleks solo dice que PowerShell imprimió el listado, no con qué se copió, y el informe reconoce que la orden no se sabe. | `mql5/JOURNAL.md:121`; encargo :135 («La carpeta y lo que imprimió PowerShell van arriba; la copia se hizo a las 17:29…»); informe :230 («no dice con qué orden se hizo»), :400-401 y :504 |
| b5 | importa | F3.2 pide que, si se usa un guion, se ensaye antes en un clon desechable. El `pasada-previa.txt` del anexo es la salida de un guion (`a_lf.py`), y el informe no dice que se ensayara ni por qué no hacía falta. El guion escribe fuera del repo, con la ruta por argumento, y el anexo se llevó con `cp`, así que el riesgo que protege la regla no se dio; lo que falta es la justificación. | encargo :97; informe :287-289 y desviación 6 (:497-498); `scratchpad\a_lf.py:5-9` (`destino = sys.argv[2]`; `open(destino, "wb")`) |
| b6 | menor | Se leyó de la hoja más de lo que deja la LECTURA (`HOJA-DE-RUTA.md:650-653`, el final de R6a.7) por un Read que empezaba en la 650. Está declarado y no es «Marcador» ni «Fechas fijas». | informe :57-62 y desviación 5 (:495-496); encargo :32 |
| b7 | menor | `mql5/JOURNAL.md:10` sigue diciendo «Cambiar cualquier cosa de este documento es una **versión nueva**», y esta rama lo cambia sin versión nueva (D7 lo decide). «Para la orden de cierre» no propone acotar esa frase a las constantes del formato, como dice D7. | `mql5/JOURNAL.md:10`; encargo :45; informe :514-575 |

Lo que el encargo añade al alcance:
- **Veredicto palabra por palabra.** Sí: el `diff` de las líneas del informe contra `lectura.txt` da IGUALES, y la pasada previa citada en el informe coincide con `pasada-previa.txt`.
- **Copia no abierta ni validada por otra vía.** No hay rastro de lo contrario:
  - la carpeta solo tiene los 6 ficheros, y ninguno se modificó después de las 17:28;
  - los sha256 coinciden con la lista;
  - en la carpeta de trabajo no hay más salidas sobre la copia que `previa.txt` y `lectura*.txt`.
  No puedo probar que no hubiera otra orden (véase abajo).
- **Ninguna línea excluida ni añadida.** Las `vela_h4` por fichero de la pasada previa suman 27 (1+7+6+6+6+1), que son las que el lector dice que cuentan («27; cuentan 27»).
- **mql5/.** Solo cambia JOURNAL.md, con los hallazgos b3 y b4 sobre sus frases.
- **anclaje_h4.** No se toca: `knowledge/` no está en el diff.

### Lo que no pude comprobar
- Que el encargo de :1-110 sea el prompt original tal cual: no tengo el original.
- La CI de Linux de `fix/lectura-rejilla-h4`: está corriendo y se me pidió no esperarla.
- Los `make check` de 34fcc0ec, e2bf874c, d35b513e y b63160c5: solo queda el log del último (HEAD). Los anteriores constan porque el hook `pre-commit` exige el sello.
- Que la copia no se tocara con ninguna otra orden ni el lector se pasara más de una vez: no tengo el registro de órdenes de la sesión, solo la carpeta de trabajo y las fechas de sus ficheros.
- El orden de F2.1 y F2.2. El mensaje llegó a las 17:30:09 y `previa.txt` es de las 17:30:16, así que `sha256sum`, `wc -l` y `ls` pudieron ir en paralelo con la pasada previa. Lo que importa queda igual: nada abrió la copia.
- Que `lectura-stdout.txt` sea el mismo texto que el `--salida` leído en cp1252 sin CR: no lo comparé, porque haría falta un guion y no escribo. Los tamaños cuadran: 4924 + 46 CR − 4 bytes de cuatro caracteres no ASCII = 4966.
- b3 sale de leer el código, no de una medida: que `OnTimer` corra sin conexión y que `TimeTradeServer()` avance sin ella es el comportamiento documentado de MQL5, no algo medido aquí.
- Las filas ajenas de HOLDOUT-EXPOSICIONES (no se miran) y lo que la LECTURA prohíbe (ADR 0021/0036/0037/0041/0043/0092/0099, `libro.py`, `test_guardia_claude.py`, `meses_reservados.yaml`, `ambiguedades.yaml`): no los abrí.

### Comandos ejecutados
1. `git branch --show-current; git merge-base main HEAD; git log --format='%h %s' main..HEAD; git diff --stat main...HEAD; git status --short`
2. Read: `docs/encargos/trabajo-lectura-rejilla-h4.md`, `contrato.yaml`, `docs/validation/LECTURA-REJILLA-H4.md` (1-483 y 484-583), los tres ficheros de `docs/validation/anexos/LECTURA-REJILLA-H4/`
3. `uv run python scripts/contrato_rama.py`
4. `uv run botsito state check`
5. `uv run pytest tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py tests/contract/test_capa_mt5.py -q -p no:cacheprovider`
6. `ls -la make-check.log; grep -n -E "SELLO|PICO DE MEMORIA|passed|failed|CONTRATO|G2:" make-check.log | tail -20`
7. `git rev-parse HEAD^{tree} d35b513e^{tree} b63160c5^{tree} e2bf874c^{tree}; git status --short`
8. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases; git diff --name-status main...HEAD; git diff --name-status main...HEAD -- knowledge/ data/manifests/ docs/adr/ src/ scripts/ tests/ docs/plan/ docs/runbooks/ .claude/ mql5/`
9. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
10. `git diff main...HEAD -- mql5/JOURNAL.md; git diff --stat 80b6072e HEAD -- mql5/`
11. Read: `docs/validation/REJILLA-H4.md` 424-473 y 624-652; `docs/runbooks/DEMO-FTMO.md` 397-432
12. `git log --stat --format='==== %h %ad %s' --date=iso main..HEAD`
13. `git diff --numstat 34fcc0ec HEAD -- docs/encargos/…; git diff 34fcc0ec HEAD -- docs/encargos/… | head -12`
14. `diff <(sed -n '118,135p' encargo) <(sed -n '201,218p' informe)` → IGUALES
15. Uno con `A=…` delante, NEGADO por la guardia (la variable `A` no está en `NOMBRES_DE_ENTORNO`), que propuso hacerlo sin la variable. Lo partí en dos sin la variable:
    - 15a: `diff` de las líneas del veredicto contra `lectura.txt` → IGUALES.
    - 15b: `diff <(…) pasada-previa.txt`, NEGADO por la guardia (sustitución `<(...)`), que propuso un guion con Write. Como no escribo, lo sustituí por la comparación visual de los dos textos leídos con Read, línea a línea.
16. `sha256sum docs/validation/anexos/LECTURA-REJILLA-H4/*; wc -c …`
17. `ls -la data/rejilla_h4/ data/rejilla_h4/copia-20261210-1729/`
18. (en la carpeta de la copia) `sha256sum journal_*.jsonl; wc -l journal_*.jsonl`
19. `sed -n '20,25p' tests/unit/test_rejilla_h4_criterio.py; sed -n '28,36p' docs/plan/REJILLA-H4.yaml; sha256sum docs/plan/REJILLA-H4.yaml`; después `grep -n "6a8d1115" …; grep -n -E "dias_minimo|…" …`
20. `sed -n '525,592p' scripts/leer_rejilla_h4.py | cat -n`
21. `grep -n "" mql5/Experts/Botsito.mq5 | sed -n '38,130p'`
22. `grep -n -E "LATIDO_SEG|CambioDeDia|AperturaNueva" -A4 mql5/Include/Botsito/Capa/Reloj.mqh; grep -rn LATIDO_SEG …`
23. `grep -n "" mql5/Include/Botsito/Capa/Journal.mqh | sed -n '234,272p'`
24. `sed -n '27p' docs/state/DEUDA.md | cut -c1-400; sed -n '25461p' docs/state/HISTORIA.md | grep -o …; sed -n '33,37p' docs/validation/GRABADOR-SIN-BUCLE.md`
25. `git diff main...HEAD -- PROJECT_STATE.md; wc -c PROJECT_STATE.md`; `git cat-file -s HEAD:/b63160c5:/main:PROJECT_STATE.md`
26. `git diff --numstat/-U0 main...HEAD -- docs/state/HISTORIA.md …`; `git show main:PROJECT_STATE.md | wc -l; sed -n '27623,27628p' docs/state/HISTORIA.md`
27. Glob `**/a_lf.py` en la carpeta temporal; `ls -la` y `stat -c '%y %n'` de la carpeta de trabajo de la sesión; Read de `a_lf.py`, `primer_mensaje.py` y `buscar_journal_md.py`; `sha256sum previa.txt previa-lf.txt lectura.txt lista.txt; wc -c previa.txt lectura-stdout.txt`
28. `grep -n "^#" docs/validation/LECTURA-REJILLA-H4.md; grep -n "Rama lista para revisión" …`
29. Read de `docs/plan/HOJA-DE-RUTA.md` 654-676 (solo R6a.8)
30. `ls docs/adr | grep -E "^00(27|90)-"; grep -n "^## " …`; Read de ADR-0027 20-36 y ADR-0090 88-101 (dentro de «Decision»)
31. `git show main:docs/state/DEUDA.md | grep -c '^- '; git rev-parse "stable/F40l-copia-del-journal^{commit}" main^1 main origin/main; git branch -a`
32. Lo de F1: `git diff --stat 80b6072e stable/F40d-rejilla-h4-servidor -- mql5/`; `git diff --stat 80b6072e main -- mql5/`; `git log --oneline 80b6072e..main -- mql5/`; `git rev-parse` de Generado.mqh en main, 80b6072e y HEAD; `git rev-parse origin/fix/lectura-rejilla-h4`
33. `grep -n "JOURNAL.md" tests/contract/test_capa_mt5.py tests/unit/test_leer_rejilla_h4.py tests/unit/test_rejilla_h4_criterio.py; grep -n -E "nunca delante|no está medido" mql5/JOURNAL.md`; `git show main:mql5/JOURNAL.md | grep -n …`
34. `grep -n -E "R6a|en los huecos" PROJECT_STATE.md`; `sed -n '28p' PROJECT_STATE.md | grep -o -E ".{0,80}R6a.{0,80}"`
35. `grep -n -E "desde PowerShell|caso de borde|nuevo es entonces|versión nueva\*\*, con su lector" mql5/JOURNAL.md`

Ficheros: `C:\Users\USER\Desktop\Bot v3\docs\validation\LECTURA-REJILLA-H4.md`, `C:\Users\USER\Desktop\Bot v3\mql5\JOURNAL.md`, `C:\Users\USER\Desktop\Bot v3\docs\validation\anexos\LECTURA-REJILLA-H4\`, `C:\Users\USER\AppData\Local\Temp\claude\s\922727032818\scratchpad\primer_mensaje.py`, `C:\Users\USER\AppData\Local\Temp\claude\s\922727032818\scratchpad\a_lf.py`.

## Lo que se hizo con los hallazgos del revisor

Los números de línea que cita el revisor son los de `2ea8b937`; tras los arreglos se han movido.

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado: la desviación 6 dice ya que los dos guiones escribieron un fichero cada uno, fuera del repo. |
| a2 | importa | Arreglado: el punto 5 de «Para la orden de cierre» da solo los recuentos (0 `fin` en el fichero del 7 y 1 en el del 10) y dice que qué cierre lo escribió no se mide. |
| a3 | menor | Arreglado: la cabecera de F3 dice las 17:30, y el `--salida` es de las 17:30:37. La hora de la negativa de las 17:31:41 es posterior al lector. |
| a4 | menor | Arreglado: «La entrega» dice que las cifras son las de F4 (`b63160c5`) y da los dos tamaños de `PROJECT_STATE.md`. |
| b1 | bloquea | Arreglado: la CI, este informe del revisor, la segunda pasada, el Estado y la frase final. |
| b2 | importa | Arreglado: la fila 23 remite a estas secciones, que ya existen. |
| b3 | importa | Arreglado en `mql5/JOURNAL.md`: la frase b) gana la condición del tick, por lectura de `Botsito.mq5:101-121`, que la sesión rehízo. Es una desviación de D7 b) y queda declarada (desviación 7). A ERRORES-RECURRENTES y a un recuadro de REJILLA-H4.md, en «Para la orden de cierre», 8 y 12. |
| b4 | importa | Arreglado en `mql5/JOURNAL.md`: la frase a) ya no nombra herramienta para la copia del 2026-12-10 («a una carpeta nueva»). |
| b5 | importa | Contestado en la desviación 6: no se ensayaron en un clon porque no escribieron en el repo, y la regla protege el repo. |
| b6 | menor | Ya declarado (0.2 y desviación 5); no se hace nada más. |
| b7 | menor | Arreglado: va a «Para la orden de cierre», 11. |

Los arreglos de b3 y b4 vuelven a tocar `mql5/JOURNAL.md` después de F4. Va en el mismo fichero y
sus mismas dos frases, dentro del contrato, y la regla de D7 sigue igual: `git diff --stat 80b6072e
HEAD -- mql5/` da solo `mql5/JOURNAL.md` (abajo, medido sobre el árbol del último commit).

`git diff --stat 80b6072e -- mql5/` sobre el árbol con los arreglos, antes del último commit:

     mql5/JOURNAL.md | 18 +++++++++++++++---
     1 file changed, 15 insertions(+), 3 deletions(-)

## El revisor (segunda pasada, sobre el diff de los arreglos)

Lanzado sobre `git diff HEAD -- mql5/JOURNAL.md docs/validation/LECTURA-REJILLA-H4.md`, con
`HEAD` en `2ea8b937` y la LECTURA copiada entera. Duró 3 min 33 s. Su informe, tal cual:

## Informe del revisor (segunda pasada) · trabajo/lectura-rejilla-h4 · 2026-12-10

Alcance: solo los arreglos sin commitear que hay sobre HEAD `2ea8b937`. El `git status --short` da dos ficheros cambiados, `docs/validation/LECTURA-REJILLA-H4.md` y `mql5/JOURNAL.md`, y nada más. No he ejecutado `make check` ni el lector, y no he escrito nada.

### Mi informe, pegado sin cambios: sí
Saqué el texto de mi primera pasada del registro de ese subagente (`...\subagents\agent-affdf52e9fe5aebc6.jsonl`, la llamada `SubagentHandback`). Lo comparé en memoria con lo que va en el informe entre «## Informe del revisor · trabajo/lectura-rejilla-h4 · 2026-12-10» y «## Lo que se hizo con los hallazgos del revisor». Son iguales carácter a carácter (`identical True`, diff vacío), si no se cuentan los saltos de línea de los extremos.

### Los hallazgos de la primera pasada
| # | Estado | Evidencia |
|---|---|---|
| a1 | cerrado | `LECTURA-REJILLA-H4.md:507-516` dice ya que los dos guiones escribieron un fichero cada uno, fuera del repo, y que los dos toman la salida de un argumento. |
| a2 | cerrado | `:573-575` da solo los recuentos (0 `fin` el 7, 1 el 10) y dice que qué cierre lo escribió no se mide. Casa con `pasada-previa` (`:262`, `:269`) y con `Botsito.mq5:123-127` (`fin` en todo `OnDeinit`). |
| a3 | cerrado | Cabecera de F3 en `:311`: «a las 17:30 de Lima; el `--salida` es de las 17:30:37». La negativa de las 17:31:41 (`:145`) es posterior al lector. |
| a4 | cerrado | `:452-455`. Los tamaños coinciden: `git cat-file -s b63160c5:PROJECT_STATE.md` da 10271 y `HEAD:` da 10313. También es cierto que «los commits de después» solo tocan PS, el informe y JOURNAL: `git show --stat 2ea8b937` da PROJECT_STATE.md y LECTURA-REJILLA-H4.md, y el árbol, el informe y JOURNAL.md. |
| b1 | fuera de esta pasada | Como pediste. Siguen faltando el `## Estado`, que el diff quita, la frase final y la CI del último commit («El run del último commit, abajo», `:614`). |
| b2 | cerrado | La fila 23 (`:488`) remite a «La CI de Linux» (`:608`), «El revisor» (`:617`) y «Lo que se hizo…» (`:771`). Las tres existen. La CI citada es correcta: `gh run view 48675780937 --json headSha` da `2ea8b937…`, y `--log-failed` da `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo` y `1 failed, 4172 passed, 103 skipped in 384.54s`. |
| b3 | cerrado, con un hallazgo nuevo (n1) | Contrasté la frase nueva (`mql5/JOURNAL.md:136-142`) con el código. `OnTimer` (`Botsito.mq5:105-109`) escribe `cambio_de_dia`/`sesiones` antes de llamar a `AlConectar` (`:115`). `OnTick` (`:118-121`) solo llama a `AlConectar`, que escribe `cuenta`, `reloj`, `sesiones` y `vela_h4` (`:61-73`) y no toca `g_ultimo_srv`. Así que la condición «lo primero que le llega en el día nuevo es un tick y no un latido» es exacta. Además: está declarada como desviación 7 (`:517-520`) y en «Lo que no se pudo medir» (`:526`, «lectura del código, no medida»). Que D7 b) del encargo trae el caso de borde sin la condición lo confirma `encargo:48`, y que el punto 13 de REJILLA-H4 tampoco la lleva, `REJILLA-H4.md:646-649`. Las propuestas 8 y 12 (`:593-595`, `:605-606`) se sostienen. |
| b4 | cerrado | `mql5/JOURNAL.md:121` («a una carpeta nueva») y `LECTURA-REJILLA-H4.md:395`, `:400-402`, `:230`, `:524-525`: ninguno nombra ya una herramienta. `encargo:135` solo dice lo que «imprimió PowerShell». |
| b5 | cerrado como contestación declarada | Desviación 6 (`:513-516`). El argumento («la regla protege el repo») casa con mi punto 9: un guion «que escribe en el repo». Casa también con el precedente de `ERRORES-RECURRENTES.md:158`, que eran guiones que escribieron en el informe y en el runbook. El literal de CLAUDE.md, «Ensayos aislados» 1, es más ancho («un script que escribe archivos»). Eso lo decide el consultor; no es hallazgo mío. |
| b6 | cerrado | No pedía acción: ya estaba declarado (`:505-506`). |
| b7 | cerrado | «Para la orden de cierre», 11 (`:601-604`). Se sostiene en D7 (`encargo:45`: la regla «hablaba de las constantes del formato»). |

Comprobado sin hallazgos en el diff:
- `git diff --stat 80b6072e -- mql5/` (árbol) da `mql5/JOURNAL.md | 18`, 1 file.
- `git diff -U0 80b6072e -- mql5/JOURNAL.md` da los trozos `-118,2 +118,8` y `-130 +136,7`: la línea 10 y las 127-128 siguen intactas, y los dos arreglos caen dentro de las dos frases de D7. Lo dice `:789-791`.
- Desde el final de mi primera pasada no hay ninguna negativa nueva de la guardia en el registro de la sesión. La última es la de las 22:31:36 UTC, las 17:31 de Lima, que está en la tabla.

### Hallazgos nuevos del diff
| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| n1 | importa | «El encargo, punto por punto» no se actualizó con las dos desviaciones nuevas. La fila 10 (D7: a) y b)) sigue en «Hecho», pero ahora b) lleva una condición que D7 b) no trae (desviación 7). La fila 18 (F3.1-F3.4, con el «si usas un guion, se ensaya antes en un clon») sigue en «Hecho», pero la desviación 6 dice que los guiones no se ensayaron en un clon. Las dos filas deberían ir en «Hecho de otra forma» y apuntar a su desviación. | `LECTURA-REJILLA-H4.md:475` y `:483`, frente a `:513-520`; `encargo:48` y `:97` |
| n2 | menor | La cita nueva de JOURNAL.md da la ruta relativa a `mql5/` (`Experts/Botsito.mq5`). El resto del documento cita desde la raíz del repo. | `mql5/JOURNAL.md:142`, frente a `:5` y `:18` (`mql5/Include/Botsito/Capa/...`) |
| n3 | menor | Una línea del arreglo de a2 queda sin cortar, de unos 120 caracteres; el resto del informe va a unos 100. | `LECTURA-REJILLA-H4.md:575` |

### Lo que no pude comprobar
- Que el árbol con los arreglos pase `make check` y `contrato_rama.py`: lo primero escribe, y el diff está sin estadiar. Queda para el commit (b1).
- El diffstat de «La entrega» tras el commit, que `:791` promete «abajo»: todavía no existe.

### Comandos ejecutados
1. `git status --short; git log --format='%h %s' -3; git diff HEAD --stat`
2. `git diff HEAD -- mql5/JOURNAL.md`
3. `git diff HEAD -- docs/validation/LECTURA-REJILLA-H4.md` (leído entero de su salida guardada)
4. `ls` de la carpeta de la sesión y de `subagents/`; `cat *.meta.json`; `grep -l` del título de mi informe
5. `python -` (heredoc con comillas, solo lectura): saca el `SubagentHandback` de `agent-affdf52e9fe5aebc6.jsonl` y lo compara en memoria con el tramo pegado. Resultado: `identical True`
6. `grep -n "" mql5/Experts/Botsito.mq5 | sed -n '88,130p'` y `'20,87p'`
7. Read de `REJILLA-H4.md` 640-652; Grep en `mql5/JOURNAL.md` (`Experts/Botsito|Botsito\.mq5` y rutas); Read de `mql5/JOURNAL.md` 114-145
8. `git diff --stat 80b6072e -- mql5/`; `git diff -U0 80b6072e -- mql5/JOURNAL.md | grep "^@@"` (también contra `main`)
9. Read de `docs/encargos/trabajo-lectura-rejilla-h4.md` 90-136, 45 y 46-48; Grep en el encargo de `D7` y de `caso de borde|primera línea del día|nunca delante`. Un `sed -n '45p' … | fold` lo NEGÓ la guardia (ejecución detrás de otra fuera de los filtros); lo sustituí por un Read de la línea 45
10. `grep -n -E` de cabeceras y pasajes arreglados en el informe; Read del informe 138-149, 226-325, 384-463, 462-493 y 494-608
11. Grep y `grep -o` de «clon desechable|fuera del repo» en `docs/runbooks/ERRORES-RECURRENTES.md`
12. `git show --stat 2ea8b937`; `git cat-file -s HEAD:/b63160c5:PROJECT_STATE.md`; `wc -c PROJECT_STATE.md`
13. `gh run view 48675780937`; `gh run view 48675780937 --json headSha,headBranch,conclusion`; `--log-failed | grep`
14. Las negativas de la guardia en el registro de la sesión principal: `python -` de solo lectura. El primer intento, con `ls -la` delante, lo NEGÓ la guardia («antes, en el mismo comando, va `ls -la …`»), y lo repetí sin el `ls`. Después, un segundo `python -` para ver el tipo del registro de las 15:26:52 UTC: es un `tool_result`.

Ficheros: `C:\Users\USER\Desktop\Bot v3\docs\validation\LECTURA-REJILLA-H4.md`, `C:\Users\USER\Desktop\Bot v3\mql5\JOURNAL.md`, `C:\Users\USER\Desktop\Bot v3\mql5\Experts\Botsito.mq5`, `C:\Users\USER\Desktop\Bot v3\docs\encargos\trabajo-lectura-rejilla-h4.md`.

## Lo que se hizo con los hallazgos de la segunda pasada

| # | Gravedad | Qué se hizo |
|---|---|---|
| n1 | importa | Arreglado: las filas 10 y 18 de «El encargo, punto por punto» pasan a «Hecho de otra forma», cada una con su desviación (7 y 6). |
| n2 | menor | Arreglado: la cita de `mql5/JOURNAL.md` es ya `mql5/Experts/Botsito.mq5`. |
| n3 | menor | Arreglado: la línea está cortada. |

No hay tercera pasada. Los tres arreglos son de forma: dos filas de una tabla, una ruta y un salto de
línea. El último `make check` y la CI del último commit, en «Estado».

## Revisión del consultor y orden de cierre (2026-12-10)

Dada por Aleks, recibida a las 20:22:07 de Lima (`date`). Copiada tal cual, como cita (la misma, al
final del encargo).

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/lectura-rejilla-h4, tras la revisión del consultor (2026-12-10; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40m-lectura-rejilla-h4. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 92d11ff0 en fix/lectura-rejilla-h4 contra main 396368b2, en el clon del consultor y por su auditor. La rama toca solo rutas de su contrato: el encargo, el informe, sus tres anexos, la fila del día, el Archivo 107, PROJECT_STATE.md, contrato.yaml y mql5/JOURNAL.md; src/, scripts/, tests/, tools/, knowledge/, docs/adr/, docs/plan/, docs/runbooks/, .claude/ y docs/state/DEUDA.md, sin diff. De mql5/ solo cambia JOURNAL.md, en sus dos frases. Leídos los tres anexos enteros: la pasada previa da «COPIA: VALE» con seis ficheros en una sola cadena y tres arranques (ninguna, sigue, sigue), los tres con «si» en el símbolo y en el capa_hash, versión 1.2 y build 6380; el lector da 27 líneas vela_h4, 26 aperturas distintas, las 26 inicio de vela, 6 días de mercado y 5 inicios de día: VEREDICTO: CASA. El informe lo dice con las palabras del lector y no hace ninguna cuenta a mano. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/lectura-rejilla-h4, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama.
> - git status --short vacío; HEAD empieza por 92d11ff0; git rev-parse main origin/main da 396368b2 las dos veces; git log --oneline main..HEAD da 6 commits.
> - El tag stable/F40m-lectura-rejilla-h4 no existe ni en local ni en origin.
> - La rama ya tiene fila de HOLDOUT del 2026-12-10. Si el PASO 1 cae en otro día, la fila de ese día entra en el propio PASO 1; y si el chore(cierre) cae en un día distinto del PASO 1, la suya va antes, en su commit propio, como manda RITUAL.
> - Vale la LECTURA del encargo para todo el cierre: de docs/validation/HOLDOUT-EXPOSICIONES.md, solo el número de línea o git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md; nada de lo que esa lista veta. De docs/plan/HOJA-DE-RUTA.md, solo los tramos que esta orden nombra; de docs/adr/0027, solo «Decision».
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas: el hook de arranque la leería como una sin respuesta. Usa solo la cabecera que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-lectura-rejilla-h4.md, bajo «## Orden de cierre (2026-12-10)», y TAL CUAL en docs/validation/LECTURA-REJILLA-H4.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-10)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Hazlo con Edit; si usas un guion que escriba en el repo, se ensaya ANTES en un clon desechable.
> 2. En mql5/JOURNAL.md, la frase b) de F4 gana, detrás de «`OnTick` de `mql5/Experts/Botsito.mq5`», estas palabras, dentro del mismo paréntesis: «; leído en el código, sin medir en la demo». Nada más de ese fichero. Después, git diff --stat 80b6072e HEAD -- mql5/ tiene que seguir dando solo mql5/JOURNAL.md.
> 3. El recuadro de ADR-0027 (decisión 7) entra aquí, y no en el chore(cierre), porque RITUAL.md no admite un ADR en ese commit; según el auditor del consultor, es el camino que siguió trabajo/kappa-una-particion con ADR-0033 en su PASO 1 (commit 34dc03e7: compruébalo con git show --stat antes de seguirlo, y si no fue así, dímelo). Para eso amplías el contrato, con la autorización de esta orden: en contrato.yaml, «docs/adr/» sale de rutas_protegidas y «docs/adr/0027-los-relojes-con-ftmo-el-dia-de-riesgo-es-civil.md» entra en rutas_permitidas, con un comentario que cite esta orden. Nada más de docs/adr/ se toca. Si el contrato o tests/unit/test_adr.py no lo admiten, te detienes con su mensaje.
> 4. En docs/validation/LECTURA-REJILLA-H4.md, «## Estado» conserva lo que dice (con su «lista para revisión») y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-10.»
> 5. Comprueba con gh el run 48681843322: que es sobre 92d11ff0 y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo. Si falla otro, te detienes.
> 6. git add de los cinco ficheros (el encargo, el informe, mql5/JOURNAL.md, contrato.yaml y el ADR-0027) → make check > make-check.log 2>&1 → lee el log → commit: docs(lectura-rejilla-h4): la revisión del consultor, el recuadro de ADR-0027 §4 y la orden de cierre.
> 7. Dispensa de esta orden, que el registro dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos; la CI de main tras el push atómico es la puerta.
> 8. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · menor · error del consultor en el encargo; lo vio la sesión en la fase 0. El relato decía que el disco C: estuvo lleno «de las 08:49 a hacia las 09:53» del 2026-12-07; la fuente (GRABADOR-SIN-BUCLE.md:34) dice que un fichero creció en ese tramo y que el disco se llenó hacia las 09:53. Venía de adoptar la frase de un auditor sin releer la línea. Lección para el consultor: lo que trae un auditor se relee en la fuente antes de copiarlo a un encargo, también cuando es un relato y no un mecanismo.
> C2 · importa · omisión del consultor. REJILLA-H4.md, «Para la orden de cierre», 11, mandaba repetir las pruebas del script en la primera ocasión en que MetaTrader se cerrara. La ocasión se dio el 2026-12-07 y nadie la recogió, porque vivía solo en un informe cerrado. Lección: una herencia con condición («en la primera ocasión en que…») entra en DEUDA.md con su dueño el día en que se escribe, no se deja en un «Para la orden de cierre».
> C3 · importa · error del consultor; lo vio el revisor (b3). La frase b) de D7 y el punto 13 de REJILLA-H4.md describían el caso de borde del orden sin su condición: solo se da si lo primero que llega en el día nuevo es un tick y no un latido, porque OnTimer mira el cambio de día antes de llamar a AlConectar. Es el patrón 5: una afirmación sobre un mecanismo, escrita sin leer el código entero. El consultor lo ha comprobado ahora en mql5/Experts/Botsito.mq5 (OnTimer y OnTick).
> C4 · menor · error del consultor, fuera del encargo. Dijo a Aleks que la copia traería cinco ficheros; trae seis, porque a las 17:00 de Lima empieza el día siguiente del servidor y el EA abre su fichero. El encargo solo preveía el fichero del día en curso si salía cortado. Lección: al fijar la hora de una copia, se cuenta también el fichero que esa hora abre.
> C5 · de la sesión, declaradas por ella o vistas por su revisor (no cuentan como hallazgos del consultor): la entrega sin terminar en la primera pasada (bloquea, arreglado); dos guiones que escribieron fuera del repo sin ensayo en un clon (desviación 6); dos lecturas fuera de los tramos del encargo (desviación 5); un guion llamado «de solo lectura» que escribía (a1, corregido); y cuatro negativas de la guardia, las cuatro seguidas como proponía.
> Recuento de la 0.0 para la serie: 13 afirmaciones; 13 CIERTAS, cuatro de ellas con matiz (2, 10, 11 y 12) y la 13 medida sin lanzar el lector, y ninguna FALSA. Fuera de la 0.0 llegaron a la sesión dos errores del consultor (C1 y C3).
>
> DECISIONES DEL CONSULTOR
> 1. El veredicto es el del lector: CASA. No se abre ninguna ambigüedad y anclaje_h4 no cambia de valor ni de estado (ADR-0027 §4).
> 2. Desviación 4, aprobada: el sexto fichero, el del día en curso, valida y cuenta, porque el criterio se aplica como está escrito y D1 mandaba leer la copia entera. No se recalcula nada sin él.
> 3. Desviación 7, aprobada: la frase b) se queda con la condición del tick, y con las palabras del PASO 1.2.
> 4. Desviaciones 1, 2, 3, 5 y 6: bastan como están declaradas.
> 5. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 6. Hoja de ruta, tres cambios y nada más:
>    a) El «Estado» de R6a.8 (hacia 668-676) pasa a ser, entero, el texto que propones en «Para la orden de cierre», 1, con dos retoques: quita la frase final «Lo que queda de la demo, en DEUDA.md.» y pon en su lugar «Desde esta rama, `mql5/` de main difiere del commit instalado (`80b6072e`) solo en `mql5/JOURNAL.md`, documentación que no se compila. Lo que queda de la demo, en `docs/state/DEUDA.md`.» El «Qué es» no se toca.
>    b) En A.2 (hacia 772), al final de su «Estado», detrás de «… y R17 queda como riesgo para el ADR de C.», entra esta frase: «Enviado el 2026-12-10 (hilo nuevo, de Aleks a soporte): la pregunta 6 del ticket VDW-DPMWR-965 (A-55); si una petición rechazada cuenta para las 2.000 y qué hace el servidor al pasarse (A-54); el tope de volumen sumado en EURUSD (P-D1, punto 3); qué es la «maximum capital allocation rule» (heredado 27); y si una pendiente stop tampoco reserva margen en el Challenge y en la FTMO Account (ADR-0090 §4). Respuesta pendiente.»
>    c) En la fila F:F17 de la tabla de F01-F35 (hacia 975), «la medida de las órdenes stop, sin correr» pasa a «la medida de las órdenes stop no se corre (decisión del 2026-11-27, A.2)». Nada más de esa fila.
> 7. ADR-0027: entra, tal cual, el recuadro que propones en «Para la orden de cierre», 2, dentro de su punto 4 de «Decision», detrás del recuadro de la enmienda de ADR-0090 §2 (el que acaba en «`anclaje_h4` no cambia de valor ni de estado.»), separado de él por una línea en blanco, antes del punto 5 y con la misma sangría que ese recuadro. Es un recuadro que no reescribe el cuerpo. Va en el PASO 1 (punto 3), no en el chore(cierre). Nada más de docs/adr/.
> 8. Deuda: ninguna sale, y la línea 27 no se toca (es una línea acortada; lo que aportan los dos reinicios queda en tu informe, «Para la orden de cierre», 5). Entran cuatro líneas nuevas al final de docs/state/DEUDA.md, en este orden y exactamente estas:
> - Las pruebas del script de la capa (BotsitoPruebasCapa.mq5) siguen sin repetirse en el build 6380 en el que corre el EA (REJILLA-H4.md, «Para la orden de cierre», 11): las ocasiones del 2026-12-07 y del 2026-12-10 no se aprovecharon (LECTURA-REJILLA-H4.md, D8). Dueño: el desmontaje de la demo, antes de que venza la prueba (hacia el 2026-12-17), con el mismo .ex5, el golden v3 y el build del día apuntado.
> - El EA v3 da la vela H4 por escrita aunque JournalEscribir falle (mql5/Experts/Botsito.mq5, EscribirVelaH4, no mira lo que devuelve, y g_ultima_h4 impide reintentarla en esa sesión del EA): con el disco lleno puede faltar una apertura sin rastro en el journal. Solo resta aperturas. Qué hace MQL5 con el disco lleno no está medido (LECTURA-REJILLA-H4.md, 0.0, afirmación 12). Dueño: la próxima rama que toque el EA.
> - Las descripciones de anclaje_h4 y de broker_dst en knowledge/spec/parametros.yaml quedan viejas: la primera dice que la verificación contra la rejilla H4 real sigue sin hacer y la segunda, que la mide R6a.8; la hizo trabajo/lectura-rejilla-h4 (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 7). Dueño: la próxima rama con knowledge/spec/ en su contrato, sin tocar valor ni estado.
> - REJILLA-H4.md, «Para la orden de cierre», 13, describe el caso de borde del orden sin la condición del tick, y pide un recuadro de corrección; y mql5/JOURNAL.md:10 dice «cualquier cosa» donde la regla es la de las constantes del formato (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 11 y 12). Dueño: la próxima rama que toque mql5/JOURNAL.md.
> 9. Las filas de HOLDOUT de la rama se quedan con «No». Esta orden no declara ninguna exposición del consultor ni de sus auditores: los anexos traen horas de apertura de velas del servidor de la demo, sin precios, y no son material del trader.
> 10. Lo que «Para la orden de cierre» dice del desmontaje (punto 6) y de RUMBO §6 (punto 9) no cambia nada en este cierre: el desmontaje tiene su propio encargo.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el registro del cierre con la forma del de trabajo/copia-del-journal (la orden, el tag con stable/F40m-lectura-rejilla-h4^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ (los del informe, «La CI de Linux») y la dispensa del PASO 1.7, las dos pasadas del revisor, las siete desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C5 y las decisiones 1 a 10);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena», con el modelo del revisor leído de su fichero: las dos pasadas con sus recuentos, leídos del informe; lo que el revisor vio y era del consultor: C3; lo que vio la sesión en la fase 0: C1; C2 y C4, del consultor y fuera de la rama; C5 no cuenta; las lecciones de C1, C2, C3 y C4; y el recuento de la 0.0;
> - docs/plan/HOJA-DE-RUTA.md: los tres cambios de la decisión 6;
> - docs/state/DEUDA.md: las cuatro líneas de la decisión 8.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py, test_project_state_rutas.py, test_hoja_de_ruta.py o test_documentos_vivos.py fallan por lo que mandan las decisiones 6 y 8, te detienes con el mensaje del test: no reescribas nada por tu cuenta. Si lo que falla es que R6a.8 pasa a HECHA con una referencia que sigue viva, dime cuál.
> git log --oneline main..trabajo/lectura-rejilla-h4 tiene que dar 8 commits (los 6 de la entrega, el PASO 1 y el chore(cierre)); 9 si hizo falta un commit con la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/lectura-rejilla-h4: la lectura de R6a.8, VEREDICTO: CASA (26 aperturas H4 del servidor de la demo, todas en la rejilla de anclaje_h4; 6 días de mercado y 5 inicios de día)
> Tag anotado stable/F40m-lectura-rejilla-h4 con este mensaje:
> F40m · la rejilla H4 real del servidor casa con anclaje_h4
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40l-copia-del-journal (ad8f5de6)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing, ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/lectura-rejilla-h4, cerrada en main (stable/F40m-lectura-rejilla-h4).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/lectura-rejilla-h4 en origin.
>
> MENSAJE FINAL
> El que manda Artefacto de cerrar-rama (sha final de main, tag, run de la CI de main y su conclusion, ramas que quedan, tamaño de PROJECT_STATE.md y viñetas de DEUDA.md, que tienen que ser 94), y una cosa más que pide esta orden: el sha del merge.

PASO 1, hecho en un commit sellado:
- La orden, copiada en el encargo y aquí.
- `mql5/JOURNAL.md`: la frase b) gana «; leído en el código, sin medir en la demo».
- `contrato.yaml`: `docs/adr/` sale de `rutas_protegidas`, y el ADR-0027 entra en
  `rutas_permitidas`, con un comentario que cita la orden. El precedente es `34dc03e7`, de
  `trabajo/kappa-una-particion`: `git show --stat` le da `docs/adr/0033-…` y `contrato.yaml`, con la
  ampliación por orden del consultor en su mensaje. Así fue.
- El recuadro de ADR-0027 §4, en su punto 4, detrás del de ADR-0090 §2.
- El run 48681843322, comprobado con `gh run view --json`: `headSha` `92d11ff0bdb3…`,
  `fix/lectura-rejilla-h4`. Su único fallo es `test_state_check_ok_on_real_repo` (`--log-failed`).

## Estado

LISTA PARA REVISIÓN, NO cerrada (2026-12-10, a las 19:02 de Lima por `date`). Revisada por el
consultor; orden de cierre recibida el 2026-12-10.
- La lectura de R6a.8 está hecha: VEREDICTO: CASA.
- Las dos frases de `mql5/JOURNAL.md` están corregidas (D7, con la desviación 7).
- Se respondió a las dos pasadas del revisor.

Este último commit lo sella su `make check`, y su CI de Linux es la del push a
`fix/lectura-rejilla-h4`, con el único fallo aceptado de `test_state_check_ok_on_real_repo`. Los dos
los da el mensaje final a Aleks: un número de run escrito aquí cambiaría el árbol que mide. La rama
no cierra ni crea el tag: espera la orden de cierre de Aleks.

Rama lista para revisión, NO cerrada.
