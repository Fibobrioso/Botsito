# CONECTORES-Y-DECIMALES · Los conectores cerrados, el precio con ruido en los decimales y las formas que la guardia no sigue

> Informe de la rama `trabajo/conectores-y-decimales`. Primero, en una página; después la base, la 0.0, cada
> decisión del encargo, lo que hay que decidir, la orden de cierre, las negativas y el revisor.

Rama `trabajo/conectores-y-decimales`, abierta el 2026-12-24 desde `main` en 70b68285 (el commit de
estado sobre el merge 71382454 del tag `stable/F40t-huso-libro-nas100`). Encargo:
`docs/encargos/trabajo-conectores-y-decimales.md`, recibido a las 17:26 de Lima (`date`). Tramo:
«Carril: guardias y deuda».

## 0. En una página

Tres puertas quedan cerradas antes de que llegue el libro de julio de 2024 en NAS100.

- **Drive, Gmail y los demás conectores ya no existen para las sesiones que se abren aquí desde la terminal**, que es
  como Aleks las abre siempre. Lo comprobó en vivo: con dos servidores conectados, la sesión no tiene ninguna de sus
  herramientas. También se van, en esta carpeta, el control de Chrome y la memoria de Claude Code.
- **El comando de la premisa ya no rechaza un libro por cómo guarda los decimales.** 18.999,990000000002 se lee
  18.999,99, y si pasa, el comando dice en cuántas celdas. Un precio con tres decimales de verdad se lee
  tal cual, y el comando para donde ya paraba. Con números sin ruido, la salida es la misma de antes, byte a byte.
- **La guardia para las formas de comando que no sabía seguir**: las niega y dice cuál usar, o mira el fichero que
  abren. Todo lo que está escrito en los runbooks y las skills sigue pasando. No es un cierre total: quedan
  comandos parecidos que todavía se le escapan, están en tres líneas de `DEUDA.md` y ya se le escapaban antes.

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 17:26 de Lima:

- `main` y `origin/main` están en `70b68285e7a6ebafb84830436385c40cd19b87a6`; árbol limpio.
- `git rev-parse main^1 "stable/F40t-huso-libro-nas100^{commit}"` da
  `713824547969e7050620f0faa9a14d9d025f6daa` las dos veces; el tag está en origin. «Stable Main State»,
  «Last Stable Commit» y el último `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre 70b68285, por la API de check-runs con el sha literal: `python`, `completed`,
  `success` (run 51485443785).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `docs/state/DEUDA.md` tiene 120 deudas (`grep -c '^- '`).

La base cuadra con la del encargo en todo. El turno de ejecución (`TURNO-EJECUCION`) lo tenía otra
sesión desde las 17:04.

Al buscar dónde va la fila del día, la sesión imprimió con `sed`, recortados a 14 caracteres, los
principios de doce líneas de `HOLDOUT-EXPOSICIONES.md`, que `LECTURA.md` no deja imprimir: fechas de
filas y el arranque de dos líneas de texto. Declarado el mismo día en la fila de la rama y en
`ERRORES-RECURRENTES.md`; no se usó nada.

**La apertura se selló dos veces.** El primer `make check` (17:41, verde, árbol f9d36e16) no llegó a commit:
con él en marcha llegó un añadido del consultor, copiado al final del encargo, que pide otra fila de
exposición y su lección en este mismo commit.

## 2. 0.0 · Afirmaciones del consultor

Contrastadas por el `auditor-encargo` y por la sesión, entre las 17:28 y las 17:40 de Lima. Ninguna es
FALSA. La 8, medida con pytest, va detrás de la tabla.

| # | Veredicto | Evidencia |
|---|---|---|
| 1 | CIERTA | En `.claude/settings.json`, los únicos `mcp__` son los cuatro de `claude-in-chrome`; el matcher de `PreToolUse` es `Read\|Grep\|Glob\|Bash\|PowerShell\|Monitor` |
| 2 | CIERTA, con MATIZ | Leído en la web el 2026-12-24. `disableClaudeAiConnectors` vale «in any settings scope» (/mcp), «true from any scope» (/settings). **En la app de escritorio, no**: «the setting applies only from the managed settings that reach that session» (/mcp). Y no apaga los servidores de los plugins, porque habla de «the claude.ai connectors that Claude Code fetches itself». `"mcp__*"`: «matches every MCP tool across all servers», y lo que casa en `deny` «is removed from Claude's context» (/permissions). Desde qué versión: el glob en `deny`, 2.1.166; para el ajuste, el changelog no lo dice: su primera mención es un arreglo de la 2.1.273, y la variable de entorno equivalente entró en la 2.1.63. Aquí, `claude --version` da 2.1.358 |
| 3 | CIERTA | `tests/unit/test_guardia_ci.py:38-46` y `:496-523`. Se quedan los cuatro |
| 4 | CIERTA, con MATIZ | `grep -rl "mcp__"` sobre skills, agentes, hooks, runbooks, `scripts` y `Makefile`: ninguno. El patrón cierra también servidores que no son conectores: los de los plugins, el navegador y la memoria de Claude Code |
| 5 | CIERTA, incompleta | `_fila` para solo si hay stop. Y hay un tercer sitio que decide si dos filas son la misma apuesta: `juntar_apuestas`, sobre el precio ya leído |
| 6 | MATIZ | Los márgenes de `velas_nas100.py` son grandes, pero **los dos guiones miran si la salida es 0 de forma exacta** (`sin_llenar`, `huso_nas100.py:270`): una orden sin llenar con la salida a `1e-13` cuenta como llenada, y `velas_nas100.py precios` daría `PRECIOS: no` antes de llegar al comando que arregla D2. No cambia D2, que no los toca; va en la línea de DEUDA |
| 7 | CIERTA | `HUSO-LIBRO-NAS100.md:785` y `:264-265`; su `:823` ya da la marca por contestada y remite a esta rama |
| 8 | CIERTA, con MATIZ | Medida abajo, forma a forma. Todas las que el auditor del consultor vio pasar en Linux pasan también aquí, y además `git diff --no-index` con un fichero de fuera del repositorio y `'…'.Insert(…)` de PowerShell, que él tenía por negados en sus variantes |
| 9 | CIERTA | `fuentes.yaml` tiene `drive_id: null` en v6 a v10 y v15 a v21: doce, y once en cuarentena sin v6. `src/botsito/corpus/cuarentena.py` tiene además su propia lista, y rellenar un `drive_id` rompería su test |

### La 8, medida en Windows con la guardia de `main`

El 2026-12-24 a las 18:42, con `tests/unit/test_guardia_formas.py` (aún sin commitear) copiado a un `git worktree
--detach` de `main` en `C:\cyd`, sobre el repositorio inventado de `test_guardia_enlaces.py`.

- **Pasan, y dejan leer lo protegido:** `cp -t`, `cp -tDIR`, `cp -vt`, `cp --target-directory=`, `mv -t`;
  `{ cat; } < f`, `( cat ) < f`, `done < f`, `$(<f)`; `cd -`; el `cd` que falla, con `;`, con `||` y con un salto
  de línea; `${S:-ruta}`, `${S:=ruta}`, `${S:+ruta}`; `S+=`; `grep -d recurse`, `-hd recurse`,
  `--dir=recurse` y `--rec`, sobre la raíz del repo; `git diff --no-index` con un fichero de fuera;
  `$(git rev-parse --show-cdup)ruta` y `$(git rev-parse ruta)`; y en PowerShell, el acento grave delante de
  los espacios, `'…'.Insert(…)` y `git -C knowledge grep --no-index` sin ruta.
- **Ya se niegan:** `${S+ruta}`; `grep -d recurse` sobre `holdout/` o `knowledge/cases`; `find -L`, `-H`,
  `-P -O2` y `-D search` con `-exec`; `$(git rev-parse --show-toplevel)/ruta`; y en PowerShell, el acento grave
  dentro de un nombre, `'…'.Replace(…)` y `git -C . grep --no-index` con una ruta protegida escrita.

### El encargo frente al repo

Lo que el auditor encontró y cambia algo de lo que se hace:

- **D2: el ruido se quita solo al leer la celda**, en `leer_libro`, antes de que la miren `_es_sin_llenar`,
  `_apuesta_de` y `_fila` (§5). Más adentro
  borraría los `1e-9` que `test_medir_premisa_nasdaq.py`, protegido, pone a propósito. Y `_vacia_o_a_0` y
  `_numero_de` sirven también al USD, que no se toca.
- **D2: cada celda la leen hasta tres funciones.** La tabla de casos cierra que cada una cuenta una vez, y que
  las de una orden sin llenar también cuentan.
- **D3: `$(git rev-parse HEAD)/check-runs`, en `RITUAL.md:457`, es letra por letra la forma que se niega.** Lo
  que se mira es qué imprime ese `rev-parse`, no si lleva algo pegado.
- **D3: `${VAR:-x}`** lo usan los dos hooks de git dentro de un mensaje (`pre-commit:42`,
  `pre-merge-commit:27`), y la guardia no los lee al correr. Las demás formas no las usa nada del repo.
- **Un test que solo viva en el worktree lo niega la guardia** si nombra una carpeta protegida: se escribe aquí
  y se copia. `guardia.py`, solo en el worktree.
- **`settings.json` lo comparten también las dos sesiones de al lado**, y Claude Code lo recarga en caliente: al
  ponerlo pierden los conectores en ese momento.
- **La Next Action F pide una rama corta y el encargo la parte en dos.** Se dice en «Para la orden de cierre».
- **D4: A.4 pide además los audios, las crudas, las filtradas, las transcripciones y los fotogramas** de v18 a
  v21: con los doce vídeos no se cierra. Lo leyó el auditor en la hoja; la sesión no la ha abierto.

### Las deudas que toca la rama

`DEUDA.md`, buscadas por pieza. Las suyas: la 142 (los conectores), la 133 y la 134 (las formas) y la 77 (las
copias). De la guardia, sin tocarlas: 28, 33, 34, 53 a 55, 82, 90, 111, 125 a 132 y 135 a 137. De
`medir_premisa_nasdaq.py`: 120 a 122 y 138 a 141.

## Decisiones de la sesión (sin parada)

La fase 0 no paró porque no se dio ninguna de las condiciones del encargo: ninguna afirmación salió FALSA, y ninguna
pieza pedía tocar las frases de Aleks ni el yaml. Después tampoco: la prueba en vivo no enseñó ninguna herramienta
`mcp__`, la tabla de D2 no trajo un caso sin respuesta, `test_guardia_claude.py` no se puso en rojo y no llegó nada
del trader. Lo que la sesión decidió para seguir:

1. **El ruido se quita en un solo sitio, al leer la fila**, y cada celda cuenta una vez. Así no hay tres funciones que
   puedan leer el mismo precio de tres maneras.
2. **`$(git rev-parse …)` se decide por lo que imprime**: pasa si da una revisión y se niega si da una ruta. Negarlo
   entero habría parado la consulta de la CI de `RITUAL.md`.
3. **`ReadMcpResourceDirTool` entra también en el `deny`**, porque lee recursos igual que las otras dos. El consultor la
   aceptó.

## 3. D1 · Los conectores, cerrados

En `.claude/settings.json`, desde el 2026-12-24: `"disableClaudeAiConnectors": true`, y en `permissions.deny`,
`"mcp__*"`, `"ListMcpResourcesTool"` y `"ReadMcpResourceTool"`. Se quedan los cuatro nombres de
`claude-in-chrome`, que exige `tests/unit/test_guardia_ci.py`. No se ha tocado nada de `~/.claude` ni de la cuenta
de Aleks. `tests/unit/test_conectores.py` se pone rojo si falta una pieza, si el ajuste no es `true` o si el
patrón está mal escrito. CLAUDE.md lo dice en «Las guardias de Claude Code».

**Un añadido que el encargo no pide:** `"ReadMcpResourceDirTool"`, también en `deny` y en el test. En la sesión de
esta rama aparece junto a las otras dos, lee los recursos de un servidor y su nombre tampoco empieza por `mcp__`.

**Lo que se pierde con el patrón, además de los conectores:** el navegador (`claude-in-chrome`), los servidores
de los plugins y **la memoria de Claude Code para este repositorio** (`mcp__memory__*`), que las sesiones leían y
escribían. El consultor lo vio el 2026-12-24 y se queda así, y `ReadMcpResourceDirTool`, prohibida.

### La prueba en vivo

La hizo Aleks el 2026-12-24 a las 19:18, en una sesión nueva de esta carpeta, en la terminal; el consultor vio
las capturas. **Sale bien: no es PARADA.**

- **El ajuste funciona.** `/mcp` enseña 27 servidores: `github` (de usuario), 25 de complementos (`plugin:`) y
  `claude-in-chrome`. No sale ningún conector de claude.ai.
- **El `deny` de `mcp__*` funciona.** Dos servidores salen conectados, `claude-in-chrome` (20 herramientas) y
  `plugin:claude-platform:docs` (4), y aun así la sesión contesta que no tiene ninguna herramienta `mcp__`, ni
  cargada ni bajo demanda, y tampoco `ListMcpResourcesTool`, `ReadMcpResourceTool` ni `ReadMcpResourceDirTool`.
- **Lo que no demuestra.** `github` no conectó (HTTP 401), así que su ausencia no prueba nada. No se renueva
  esa credencial para probarlo.
- **`McpTaskCheck` sigue ahí**, bajo demanda: consulta el estado de tareas MCP en segundo plano. No se cierra en
  esta rama; va a DEUDA.
- **La app de escritorio no se usa.** Aleks contesta el mismo día que siempre abre esta carpeta desde la
  terminal. No está probada: allí el ajuste puede no valer, y quedaría solo el `deny`.

Con eso la prueba queda completa, salvo `github`.

En la sesión de la rama, que ya estaba abierta, se vio lo mismo: a las 19:14, al guardar `settings.json`,
Claude Code le quitó en caliente todas las herramientas `mcp__` (Drive, Gmail, Canva, Spotify,
Notion, las de los plugins, las del navegador y las de la memoria) y las tres de recursos, incluida
`ReadMcpResourceDirTool`. A las dos sesiones de al lado, si están en esta carpeta, les habrá pasado lo mismo.

## 4. D2 · La tabla de casos

`docs/validation/CONECTORES-Y-DECIMALES-CASOS.md`, cincuenta casos, hecha por un agente que no escribió la regla ni
el programa. Se cerró a las 17:34, el programa se empezó a las 18:11 y el commit de la tabla es de las 19:42, así que
el orden del commit no fue el que pedía el encargo (§9): sha256
`66d9b6770e7155c7a4ba50739eb826734c5760037a075194c3fe186933bffa8f`. No enseña ningún caso que la regla no
conteste. Dos precisiones suyas quedan fijadas en ella: qué cuenta como celda con ruido (las tres de precio de
todas las filas del mes, llenadas o no, solo si cambia el valor) y que una salida pequeña que pasa del margen
se lee tal cual.

**Y un aviso, para la rama que declare la unidad: el margen crece con ella.** Con 0,01 es una cienmillonésima y no puede
acercar un precio de verdad a otro; tampoco con las demás unidades de la tabla, de 0,01 a 1. Pero el comando admite
cualquier unidad mayor que cero, y con una de 10.000 un 20.000,01 de verdad se leería 20.000. Una unidad mal declarada
estropearía mucho más que esto (la D se cuenta en ella), y por eso no se ha puesto un tope que el encargo no pide.

## 5. D2 · El programa

**La regla está en una sola función**, `precio_sin_ruido` de `scripts/medir_premisa_nasdaq.py`, y se aplica en un
solo sitio: `leer_libro` limpia las tres celdas de precio de cada fila nada más leerla. Todo lo que viene después
(si está sin llenar, si es la misma apuesta, si es positiva, si la D es entera) ve ya el precio limpio. La unidad
es la declarada del mes. El margen es la constante `MARGEN_DEL_RUIDO`, `Fraction("0.000001")`; el test de cifras
sueltas no pidió otro sitio. No hizo falta mover código, así que no hay commit del caso (4).

**La línea del recuento** sale solo en la lectura completa, al final de «## La medida»: `celdas de precio leídas
como el múltiplo más cercano de la unidad mínima, por el ruido de sus decimales: 2024-07, 3; 2024-08, 1`. Nunca
los precios. Sin ruido no sale, y tampoco en el freno, en `insuficiente` ni en un error.

**La tabla de casos: los cincuenta dan lo que decía la tabla** (`tests/unit/test_decimales_nas100.py`). El oráculo,
ajustado por otro agente que no miró el programa, lee lo mismo en los 38 que no paran; de los 12 que paran, la
tabla no da los precios. Lo que dio cada uno:

| Caso | Unidad | Lo que dio |
|---|---|---|
| `control-limpio` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `control-dos-salidas-misma-apuesta` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `control-un-escalon-son-dos-apuestas` | 0.01 | se lee; 2 apuestas; 0 celdas con ruido |
| `ceros-de-mas` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `entrada-ruido-arriba` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `entrada-ruido-abajo` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `stop-ruido-arriba` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `salida-ruido-arriba` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `venta-ruido-en-las-tres` | 0.01 | se lee; 1 apuesta; 3 celdas con ruido |
| `d-solo-entera-al-quitar-el-ruido` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `ruido-de-unas-cuantas-sumas` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `limite-arriba-entrada` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `limite-abajo-stop` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `pasado-el-limite-arriba-entrada` | 0.01 | para: libro/unidad |
| `pasado-el-limite-abajo-stop` | 0.01 | para: libro/unidad |
| `pasado-el-limite-arriba-salida` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `pasado-el-limite-abajo-salida` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `pasado-el-limite-por-un-pelo` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `ruido-igual-pasado-el-limite` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `iguales-una-con-ruido` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `iguales-con-la-d-ya-entera` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `iguales-ruido-distinto` | 0.01 | se lee; 1 apuesta; 4 celdas con ruido |
| `casi-iguales-pasado-el-limite` | 0.01 | se lee; 2 apuestas; 0 celdas con ruido |
| `sin-llenar-repite-declarada` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `sin-llenar-repite-sin-declarar` | 0.01 | para: libro/recuento |
| `sin-llenar-no-repite` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `sin-llenar-pasado-el-limite-no-repite` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `salida-casi-0-sin-resultado` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `salida-casi-0-resultado-0-repite` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `salida-casi-0-sin-declarar` | 0.01 | para: libro/recuento |
| `salida-casi-0-con-resultado` | 0.01 | para: libro/celda · la salida: vacía o a 0; puede ser una posición que sigue abierta (remuestreo.mes_sin_terminar) |
| `salida-pequena-pasado-el-limite` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `resultado-casi-0-no-se-toca` | 0.01 | para: libro/celda · la salida: vacía o a 0; puede ser una posición que sigue abierta (remuestreo.mes_sin_terminar) |
| `entrada-casi-0` | 0.01 | para: libro/celda · la entrada: no positivo |
| `stop-casi-0` | 0.01 | para: libro/celda · el stop inicial: no positivo |
| `salida-negativa-con-ruido` | 0.01 | para: libro/celda · la salida: no positivo |
| `tres-decimales-entrada` | 0.01 | para: libro/unidad |
| `tres-decimales-stop` | 0.01 | para: libro/unidad |
| `tres-decimales-salida` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `tres-decimales-iguales-en-entrada-y-stop` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `exponente-sin-ruido` | 0.01 | se lee; 1 apuesta; 0 celdas con ruido |
| `exponente-con-ruido` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `espacios-alrededor` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `sin-stop-con-ruido` | 0.01 | se lee; 1 apuesta; 2 celdas con ruido |
| `sin-stop-iguales-una-con-ruido` | 0.01 | se lee; 1 apuesta; 1 celda con ruido |
| `unidad-0.25` | 0.25 | se lee; 1 apuesta; 2 celdas con ruido |
| `unidad-0.1` | 0.1 | se lee; 1 apuesta; 1 celda con ruido |
| `mismo-libro-con-unidad-0.01` | 0.01 | para: libro/unidad |
| `unidad-1` | 1 | se lee; 1 apuesta; 2 celdas con ruido |
| `unidad-0.05` | 0.05 | se lee; 1 apuesta; 2 celdas con ruido |

**Sin ruido no cambia nada, byte a byte.** El 2026-12-24 a las 19:53, con el guion de `main` (en un `git worktree
--detach`) y el nuevo, cada llamada a `medir` de los dos ficheros de tests del comando, y además cada semilla del
oráculo con su libro escrito de verdad:

- **718 ejecuciones dan lo mismo**, el código de salida y todas las líneas; 77 llegan a la medida completa.
- **Tres dan otra cosa, y es lo que toca.** Son tres perfiles que mueven un precio una milmillonésima de punto a
  propósito (`esperanza-casi`, `percentil-casi-0` y `alto-casi`), o sea, libros con ruido. Con esos precios escritos
  limpios, `main` y el nuevo dan lo mismo; y lo que da el nuevo con ruido y sin él solo se distingue en la línea
  del recuento y en el sha de la declaración, que lleva dentro el del libro.
- Fuera de la cuenta, cuatro tests que estropean a propósito uno solo de los dos guiones.

Los 1.039 tests que ya tenía el comando pasan sin tocarlos.

**Lo que no se toca y hay que saber:**

- **El huso.** `huso_nas100.py` quita las filas repetidas por igualdad exacta: dos iguales con distinto ruido
  cuentan dos veces en el mínimo de filas de ADR-0104. Y una orden sin llenar con la salida a `1e-13` cuenta como
  llenada, así que `velas_nas100.py precios` daría `PRECIOS: no` antes de llegar al comando. Va a DEUDA; dueño, la
  rama de entrada de julio.
- **La misma regla la usarán el programa del vídeo y los dos guiones del libro**, que aún no están en `main`. Sus
  ramas llaman a `precio_sin_ruido`; no la copian.

## 6. D3 · Las formas que la guardia no sigue

Empezó a las 18:14 y quedó en verde a las 20:23, dentro de las tres horas. Se escribió y se probó en un `git
worktree` (`C:\cyd`) y llegó a esta carpeta de una vez, con sus tests ya en verde.

**Qué las usa hoy.** Ninguna skill, runbook, regla del `Makefile` ni hook usa una de estas formas sobre un fichero,
salvo `$(git rev-parse HEAD)` dentro de una URL (`RITUAL.md`), que sigue pasando, y `${VAR:-x}` en dos hooks de
git, que la guardia no lee.

### Una a una

`tests/unit/test_guardia_formas.py` lleva cada forma sobre una ruta protegida inventada y, al lado, la correcta, que
sigue pasando. «Pasaba» es que `main` la dejaba leer; medido con ese mismo fichero en los dos lados.

| Forma | En `main` | Ahora | La que se usa en su lugar |
|---|---|---|---|
| `cp -t`, `cp -tDIR`, `cp -vt`, `--target-directory`, `mv -t` | pasaba | se niega siempre | `cp <origen> <destino>` |
| `<` tras `{ …; }`, tras `( … )`, tras `done`, y `$(<f)`; `exec < f` | pasaba | se mira el fichero, como en `cat < f` | `cat < f` |
| `cd -`, y `cd` a algo que no se sabe | pasaba | se niega si va otra orden detrás | la ruta entera, o `git -C` |
| Un `cd` a una carpeta que no existe, con `;`, `\|\|` o un salto | pasaba | se niega si va otra orden detrás, salvo todo unido con `&&` | `mkdir x && cd x && …` |
| `${S:-r}`, `${S:=r}`, `${S:+r}`, y las demás que cambian el valor (`${S%x}`, `${S/a/b}`) | pasaba | no se resuelve: se niega donde se lee un fichero | la ruta escrita |
| `${S+r}` | se negaba | igual | |
| `S+=r` | pasaba | la variable deja de saberse: se niega donde se lee un fichero | la ruta escrita |
| `grep -d recurse`, `-hd`, `--dir=`, `--rec` | en la raíz pasaba; sobre `holdout/` o `knowledge/cases` se negaba | cuenta como `grep -r` | `grep -r <carpeta>` o Grep |
| `git diff --no-index` y `git grep --no-index`, y `git diff` con un fichero de fuera | pasaba con uno de fuera | se mira el fichero | Read o Grep |
| `find -L`, `-H`, `-P`, `-D` con `-exec` | se negaba, menos detrás de un `cd` | se niega también ahí | `find <carpeta>` |
| `$(git rev-parse --show-toplevel)/ruta` | se negaba | igual | |
| `$(git rev-parse --show-cdup)ruta`, `$(git rev-parse ruta)` | pasaba | se niega; pasan las que dan una revisión (`HEAD`, una rama, un tag, `refs/…`, `@{u}`) | la ruta escrita |
| PowerShell: acento grave en una ruta | con espacios pasaba; en una letra se negaba | se niega | la ruta entre comillas simples |
| PowerShell: `'…'.Insert(…)` y otros métodos | `.Insert` pasaba; `.Replace` se negaba | se niega si el comando lee | la ruta escrita |
| PowerShell: `git -C … grep --no-index` | sin ruta pasaba; con una protegida se negaba | se niega | `git grep` |

### El ataque

Dos agentes que no escribieron el código, dos rondas (19:54-20:03 y 20:08-20:13), con rutas inventadas y sin
ejecutar ningún comando atacado.

| Ronda | Quién | Cuánto probó | Qué salió |
|---|---|---|---|
| 1 | Escapes | 217 comandos | 125 escapes, muchos repetidos, todos abiertos ya en `main` |
| 1 | Legítimos | 597 comandos, 101 de los documentos | Los de los documentos, bien; 112 variantes suyas, negadas de más |
| 2 | Escapes | 118 comandos | **20 que `main` niega y la versión retocada dejaba pasar**; 7 por lo relajado; 34 de otra grafía, también en `main` |
| 2 | Legítimos | 754 comandos, 108 de los documentos | Los de los documentos, igual que en `main`; quedan variantes rebuscadas |

**Tras la primera** se cerraron las hermanas que pedían una regla corta (`grep -r3`, `cp f{,.bak}`, `exec < f`,
`${S:-$(…)}`, `printf -v`, `cd` con un espacio al final, `find -L` tras un `cd`…) y se dejó de negar lo que el encargo
no pedía (`grep -- '--detach'`, `grep -d skip`, `git -C <clon> diff main -- knowledge`, `…; echo listo`).

**Tras la segunda se corrigió la regresión.** Los veinte salían de haber tocado la función que decide los `git
diff`, `log`, `grep` y `show`, y de cómo se leían las opciones de `grep`. Esa función vuelve a ser la de `main`,
letra por letra, y lo nuevo va delante, en otra que solo sabe negar. En `grep` se mira siempre, además, lo que
miraba `main`. Este último arreglo no lo vio ningún atacante, porque el encargo pone dos rondas como mucho: lo
miró el revisor.

**Y el revisor encontró otra regresión, que bloqueaba.** Nueve comandos que `main` niega pasaban, y uno de ellos leía
el contenido de un caso: `S=<caso>; curl "file://…/${S:-x}"`. La guardia nueva deja de saber cuánto vale una variable
cuando algo la cambia. Quien lee un fichero niega lo que no sabe, pero dos reglas (las direcciones `file:` y los
comodines que listan nombres del holdout) con lo que no saben no dicen nada.

El arreglo no toca esas dos reglas, porque podía haber otras. **La guardia decide ahora dos veces cada comando de
Bash**: una con las variables como en `main` y otra con las reglas nuevas, y niega si niega cualquiera de las dos. Un
barrido automático contra la guardia de `main`, con 28.600 combinaciones de cinco rutas, diez maneras de fijar una
variable, trece de usarla y cuarenta y cuatro órdenes, dio 15.905 comandos que `main` niega y ninguno que ahora pase;
con la versión de antes del arreglo, el barrido (entonces de 24.700) encontró 22 en su primer sexto. Los nueve están
en el test (`test_lo_que_se_deja_de_saber_no_abre_nada`). El guion del barrido era temporal y no se ha commiteado.

La segunda pasada del revisor encontró tres cosas más, ya corregidas y con su test: dos comandos con `find -D -exec` que
`main` negaba; un guion de Python nuevo que lanza algo con `cwd=` en una variable, que se negaba de más; y un guion de
shell con una de estas formas dentro, que se miraba solo con las reglas de antes.

**La versión con el fallo estuvo activa en esta carpeta de las 20:23 a las 21:06**, también para las sesiones de al
lado. La corregida llegó a las 21:06, con los diez ficheros de tests de la guardia en verde en el worktree (571, y
699 con 6 fallos esperados) y dentro todavía de las tres horas. Nadie ha mirado qué comandos lanzaron esas sesiones
en ese rato.

### Lo que se queda fuera, en DEUDA

Todo pasaba ya en `main`. Piden rehacer el analizador, que es donde el encargo pone el límite:

- **En Bash**, un `cd` que el shell no hace suyo hacia una carpeta que existe. El más fácil de escribir sin querer
  es `(cd src); grep -r x .`: la guardia cree que sigue en `src`. También el `cd` en una tubería, un `if`, tras `||`
  o `!` (y con `!`, también si la carpeta no existe), o la segunda vuelta de un bucle; una asignación en una rama que no corre; una orden dentro de un heredoc sin
  comillas, de `$((…))` o de `${ …; }`; un `$(…)` detrás de un `cd`; una variable con espacios que bash parte en dos;
  las llaves con rango (`v{7..7}`) y `cd '~'`.
- **En PowerShell**, una ruta montada con operadores, con comillas en medio de una palabra o tipográficas, o con un
  comentario por medio, y `git diff` con un fichero de fuera.
- **De otras familias**: `diff -r`, las rutas propias de git (`:/ruta`), `git blame --contents`, `grep -r` con un solo
  argumento, `find -L` que lista nombres, y en PowerShell `git grep` sin ruta, `git show` con revisión y ruta, y
  `-Path:ruta`. En Python, un lanzador con un `cwd=` que no se calcula y una ruta relativa detrás.

**Lo que ahora se niega de más**, y se arregla escribiendo lo que dice el mensaje: `mkdir x; cd x; ls` (con `&&`
pasa), `(cd x && ls); otra` si `x` no existe todavía, `for d in …; do cd $d; …`, `${S%/}` y `${S#./}` en un lector,
`cat "$(git rev-parse --git-dir)/HEAD"`, y en PowerShell `Select-String` buscando el texto `--no-index` y un acento
grave dentro de un comentario.

## 7. D4 y D5 · Los vídeos y la deuda

**D4.** Los doce vídeos (v6 a v10 y v15 a v21) los sube Aleks a su Drive, fuera de esta rama y con la prueba en vivo
ya hecha. `drive_id` de `fuentes.yaml` no se rellena: es lo que mantiene en cuarentena a once de los doce, todos
menos v6. Lo dice la línea 77 de `DEUDA.md`.

**D5.** `DEUDA.md` pasa de 120 a 123 líneas:

- **Salen tres, pagadas:** la 142 (los conectores), por la prueba en vivo; y la 133 y la 134 (las formas), en lo que
  nombraban. Su texto literal está en `HISTORIA.md`.
- **Entran seis:** lo que D3 deja fuera en Bash, en PowerShell y en otras familias; el ruido en los guiones del
  huso; `McpTaskCheck`; y el servidor `github`, que la prueba no cubrió.
- **Una se amplía:** la 77, declarada en `HISTORIA.md` como excepción. `docs/state/README.md` solo lo admite si lo
  manda una orden de cierre: aquí lo manda el encargo (D4), y se pide en «Para la orden de cierre».

## 8. Los `make check`, y por qué cada uno

| Hora | Para qué | Cómo salió |
|---|---|---|
| 17:41 | La apertura | Verde. No llegó a commit: entró el añadido del consultor |
| 18:10 | La apertura, con el añadido | Verde; `cba1017c` |
| ~18:45 | La fase 0 | Verde; `6287d371` |
| ~19:16 | D1 y la tabla de D2, que va antes que su programa | Verde, 5.664 tests; `be0711a2` |
| Tras el revisor | La entrega: D2, D3, D4, D5 y este informe | Lo dice el mensaje final |

Cada uno, con el turno cogido (`TURNO-EJECUCION`). Entre el tercero y el cuarto no se soltó.

## 9. Desviaciones

- **El orden del final** (todo estadiado, revisor, `make check`, commit, CI) es el del encargo y no el de la skill
  `entregar-rama`: lo pide el consultor.
- **El programa de D2 se escribió antes del commit de su tabla.** El encargo pide «la tabla cerrada, su commit y
  después el programa». La tabla quedó cerrada a las 17:34, con el sha256 de hoy; el programa se empezó a las 18:11 y el
  oráculo a las 18:13, los dos fuera del repositorio; y el commit de la tabla (`be0711a2`), que no lleva el programa, es
  de las 19:42, porque fue detrás de la apertura, de la fase 0 y de un `make check` de media hora cada uno. Las horas
  salen de los ficheros de la carpeta de trabajo. La tabla no ha cambiado desde que se cerró.
- **`ReadMcpResourceDirTool`** en el `deny`, que el encargo no nombraba. Aceptada por el consultor.
- **Más expansiones de variable que las que nombra D3** (`${S%x}`, `${S/a/b}`): la guardia tomaba el valor de `S` sin
  cambiar, que no es la ruta que se abre. Va en «Lo que necesito que decidas».
- **El worktree de la guardia vive en `C:\cyd`** y el de `main` en `C:\cym`, y no en la carpeta temporal del sistema.
  Los dos se retiran al terminar.
- **Tandas de tests sin el turno.** Entre las 19:43 y las 20:27, la sesión lanzó varias de 3 a 6 minutos sin volver a
  coger `TURNO-EJECUCION`, que había soltado a las 19:42. Otra sesión lo tenía desde las 20:10, así que al menos la
  de las 20:17 corrió a la vez que la suya. Fue un descuido; ningún test falló por eso aquí. Entre las 20:32 y las
  20:46, con el turno en otra sesión, se lanzaron solo tandas de un minuto o menos; las largas esperaron a tenerlo
  (20:58).

## Lo que no pude medir

- **Nada en un PowerShell de verdad**: está desactivado en estas sesiones. Las formas de PowerShell se han probado
  solo contra la guardia, en memoria.
- **El servidor `github`**, que no conectó en la prueba (§3). La app de escritorio no se usa, y no se probó.
- **La guardia nueva en Linux**, hasta el run de la CI, que ejecuta sus tests.
- **Un libro de NAS100 de verdad con ruido.** No ha llegado ninguno; el margen se razona por cómo guarda un número
  un ordenador, y se prueba con números inventados.

## Lo que necesito que decidas

1. **¿Se queda negado también leer una ruta recortada o cambiada al vuelo?** Se puede guardar una ruta en una variable
   y, al usarla, quitarle o cambiarle un trozo (`${S%x}`, `${S#x}`, `${S/a/b}`, `${S:0:7}`). El encargo nombra solo las
   que ponen una ruta por defecto. Opciones: (a) sí, se niegan todas; (b) solo las del encargo. Recomiendo (a): la
   guardia miraba la ruta sin recortar, que no es la que se abre, y ningún documento las usa. Coste de (a): alguna vez
   hay que escribir la ruta entera; y fue este cambio, ya corregido, el que abrió lo que encontró el revisor (§6).
2. **¿Cuándo se arregla del todo cómo sigue la guardia los cambios de carpeta?** Hay una forma de cambiar de carpeta
   entre paréntesis, `(cd src); grep -r x .`, que la despista y le deja leer un fichero protegido. No la usa ningún
   documento, y ya estaba así. Arreglarla pide rehacer la pieza que entiende los comandos. Opciones: (a) en la próxima
   rama de guardias, sin prisa; (b) antes de abrir julio. Recomiendo (a): el libro se niega además por su nombre y su
   carpeta cuando se nombra, y (b) pone otra rama de riesgo alto delante de julio.

## Para la orden de cierre

- **Tag:** `stable/F40u-conectores-y-decimales`.
- **Next Action, F.** Los puntos (1) y (2) son hoy la rama corta y la entrada de julio. Texto propuesto, con lo demás
  igual: «Lo siguiente, en este orden: (1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con las respuestas de
  Aleks y las frases que firme antes de abrir el libro (PREMISA-NASDAQ-FRASES.md), entre ellas la parte de F5 del
  salto de una hora; (2) la rama de entrada de julio de 2024 en NAS100, …». Lo hecho del punto (1) de hoy -los
  conectores cerrados y cómo se lee un número con ruido- pasa a HISTORIA bajo `# Next Action HECHA · F`, diciendo que
  F sigue viva.
- **Next Action, D.** D3 adelanta una parte de esa entrada. Propuesta: añadir «Los huecos 9 y 10 de
  GUARDIA-BLOQUEA.md ya se niegan (`trabajo/conectores-y-decimales`); queda lo de sus tres líneas de DEUDA.»
- **Hoja de ruta, R4.11, «Estado».** Donde dice «Ahora, una rama corta con lo que tiene que estar cerrado antes de
  abrir julio. Después, la rama de entrada de julio», propongo: «Hecha la primera de dos ramas cortas antes de abrir
  julio (`trabajo/conectores-y-decimales`): los conectores cerrados y cómo se lee un precio con ruido en los
  decimales. Ahora, la enmienda única del yaml, con las respuestas de Aleks y sus frases. Después, la rama de entrada
  de julio». El texto que se sustituye sale de la orden de cierre anterior; la sesión no ha abierto la hoja.
- **Hoja de ruta, G.1** (su texto, en la orden de cierre copiada en `GUARDIA-BLOQUEA.md`). Nombra «los huecos 3 y 5 a 13»: el 9 y el 10 salen, y quedan «los huecos 3, 5 a 8 y 11 a 13,
  y lo que dejó fuera `trabajo/conectores-y-decimales`».
- **`DEUDA.md`, la línea de las copias (la 77).** La rama la amplió por D4 del encargo; `docs/state/README.md` pide que
  lo mande la orden de cierre. Que lo diga: «la línea 77 se queda ampliada, como la dejó la rama».
- **Hoja de ruta, A.4** (lo que pide, por el auditor). Los doce vídeos en el Drive de Aleks no lo cierran: pide además los audios, las crudas, las
  filtradas, las transcripciones y los fotogramas de v18 a v21, y los `SHA256SUMS`.
- **`docs/runbooks/DECISIONES-DE-PROCESO.md`:** la decisión de Aleks del 2026-12-24, «Una fase no es un commit», con
  los cinco casos en que sí hay commit entre la fase 0 y la entrega, que hoy solo está en este encargo.
- **Los commits de la rama** sobre `main`: cuatro con el de la entrega.

## El encargo, punto por punto

| Punto | Estado | Dónde |
|---|---|---|
| Recorrido 1: base, rama, encargo entero y las exposiciones del día | Hecho | §1; `cba1017c` |
| Los añadidos del consultor (18:02, 19:19 y 20:29) | Hecho | El encargo, copiados; §3; «Exposiciones» |
| Recorrido 2: el auditor y la 0.0 | Hecho | §2; `6287d371` |
| D1: el ajuste, `mcp__*` y las dos herramientas de recursos, con su test y la frase de `CLAUDE.md` | Hecho, con una herramienta más | §3; `be0711a2`; §9 |
| D1: la prueba en vivo | Hecho por Aleks, salvo `github` | §3 |
| D2: la tabla cerrada, su commit y después el programa | Hecho de otra forma: el programa se escribió antes del commit | §4; §9 |
| D2: una sola función, margen como texto, la línea del recuento solo en la lectura completa | Hecho | §5 |
| D2: el oráculo, aparte | Hecho, por un agente que no tocó el guion | §5 |
| D2: la misma salida byte a byte sin ruido | Hecho | §5 |
| D2: los guiones del huso sin tocar, su línea de deuda y el recuadro de HUSO | Hecho | §5; `DEUDA.md` |
| D3: qué usa cada forma, antes de escribir | Hecho | §6 |
| D3: cada forma, con su test y su forma correcta | Hecho; unas se niegan enteras y otras se miran como a su forma corriente | §6, «Una a una» |
| D3: en el worktree, y a esta carpeta de una vez con sus tests en verde | Hecho las dos veces: a las 20:23 y, tras el revisor, a las 21:06 | §6 |
| D3: el límite de tres horas | Hecho: en verde a las 20:23, y con lo del revisor corregido a las 21:06; el límite era las 21:14 | §6 |
| D3: el ataque, dos agentes y dos rondas | Hecho | §6, «El ataque» |
| D4: los doce vídeos, sin rellenar `drive_id` | Hecho | §7 |
| D5: la deuda | Hecho: 120, menos 3, más 6 | §7 |
| Recorrido 6: el informe | Hecho | Este |
| Recorrido 7: el revisor antes del commit, y otra vez si se toca código | Hecho: cuatro informes | «El informe del revisor» |
| Recorrido 8 y 9: `make check`, commit y CI | Van después de este texto | El mensaje final |
| Lo que no cambia: `src/`, `knowledge/`, `config/`, el yaml y las frases | Hecho | `git diff --name-only main`: ninguno |

## Exposiciones

Las cuatro del 2026-12-24 están en `HOLDOUT-EXPOSICIONES.md`, en filas que nombran esta rama: la del consultor, la
de esta sesión, la del diagnóstico de costes y la del diagnóstico del programa del vídeo
(DIA-2026-12-24-REMATE-V), donde un mensaje de error le enseñó a un agente tres líneas de `libro.py`, que está en
la lista de `LECTURA.md`; no se sabe qué decían y no se averigua. No se usó nada de lo visto en las otras tres. En esta rama no ha llegado nada del trader.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 17:26 | la sesión | Una asignación `F=$(git log …)` delante de varios `git show`, para mirar el primer commit de la rama anterior | `F` no está en `NOMBRES_DE_ENTORNO` | Los mismos `git` con el sha escrito, sin la variable: la forma que da el mensaje |
| 17:28 | la sesión | `git checkout -b trabajo/conectores-y-decimales; date` | `date` es una ejecución y lleva otra orden delante | Cada uno en su llamada, como dicen el mensaje y «Trampas medidas» |
| ~17:31 | la sesión | Un `sed` sobre `tests/unit/test_medir_premisa_nasdaq_matriz.py`, un `grep` y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | Se renunció a esa lectura: la hizo el auditor |
| ~17:31 | `auditor-encargo` | Una asignación `F=tests/unit/…` delante de un `grep` y un `sed` | `F` no está en `NOMBRES_DE_ENTORNO` | El mismo comando con la ruta escrita: la forma que da el mensaje |
| ~17:32 | `auditor-encargo` | `git rev-parse …`, `claude --version` y un `sed`, encadenados | `claude` es una ejecución y lleva otra orden delante | Lo demás, sin `claude`; la versión la midió la sesión |
| ~17:35 | el agente de la tabla de D2 | `grep -c $'\r'` sobre su `CASOS.md`, para ver si los saltos son LF | El argumento se construye al ejecutarse y el comando lee contenido | Renunció; la sesión lo miró con `file` (LF) |
| ~18:10 | la sesión | Un guion escrito con `cat` y un heredoc, y ejecutado en el mismo comando, para añadir estas filas | Delante de la ejecución va `cat` | El guion con Write y su ejecución en otra llamada: la forma que da el mensaje |
| 18:10 | la sesión | `git diff --cached \| grep -c $(printf '\r')`, para contar los CR de lo estadiado | El argumento se construye al ejecutarse y el comando lee contenido | Renunció; se miró con `file` (LF) |
| ~18:13 | el agente del oráculo | `grep -c $'\r'` sobre su copia, para lo mismo | Lo mismo | Renunció; la sesión lo mira con `file` |
| ~18:40 | la sesión | Un bucle `for f in …` para copiar un fichero | El bucle fija `f`, que no está en `NOMBRES_DE_ENTORNO` | Las copias escritas una a una, sin bucle |
| 18:57 | la sesión | Un `sed` sobre `settings.json` y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | Cada uno en su llamada, como dice el mensaje |
| ~18:58 | la sesión | Dos veces, `pytest` sobre `test_decimales_nas100.py` en el worktree, donde aún no estaba en el repo | No se pudo resolver el módulo que importa (`tests.unit`, y luego `tests.unit.test_medir_premisa_nasdaq`) | Se renunció allí; se ejecutó en el repo, tras el commit de la tabla |
| 19:55 | la sesión | Un `sed` sobre `HOJA-DE-RUTA.md` acotado por un patrón y no por número de línea, para leer el Estado de R4.11 | El clasificador del modo automático, no la guardia: «Unauthorized Access». Con razón: es la lección de hoy. No llegó a ejecutarse | Se renunció a abrir la hoja: la frase vigente está en la orden de cierre de la rama anterior |
| 19:54-20:03 | los atacantes, primera ronda | Siete: dos bucles `for f in …`, dos asignaciones `F=…`, `false` tras un `cat`, `read` tras un `exec`, y un comando largo con ficheros inocuos | Los nombres fuera de `NOMBRES_DE_ENTORNO` y el orden de las ejecuciones; el último lo negó el control de seguridad de Claude Code, por no poder leerlo | La forma que da el mensaje, o renunciar. PowerShell está desactivado en la sesión: cinco intentos, y no se buscó otra vía |
| 20:08 | la sesión | `git diff --stat`, un `sed` y `pytest`, encadenados | `pytest` es una ejecución y lleva otra orden delante | Cada uno en su llamada |
| ~20:29 | el revisor, los dos agentes | Tres: `date` detrás de otra orden, dos veces, y un `python -c` que cargaba las dos guardias con la ruta en una variable | `date` es una ejecución; la ruta del fichero que carga no se calcula | Cada uno en su llamada, y la ruta escrita: la forma que da el mensaje |
| 20:32 | la sesión | `cp` de dos tests al worktree y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | Cada uno en su llamada |

## El informe del revisor, tal cual

El subagente `revisor`, repartido en dos partes, antes del commit y sobre lo estadiado.

### Parte 1, la guardia y los conectores: primera pasada

> ## Informe del revisor · trabajo/conectores-y-decimales · 2026-12-24 · PARTE 1 (D1 y D3)
>
> He mirado `git diff --cached main -- <fichero>` de guardia.py, settings.json, CLAUDE.md y test_conectores.py; ninguno salió vacío. `test_guardia_formas.py`, el informe y el encargo los leí enteros. LECTURA.md se leyó antes que nada y no se abrió nada vetado.
>
> **Resumen: 1 bloquea, 1 importa, 3 menor.** D1, sin hallazgos. La rama no está lista: la guardia nueva deja pasar comandos que `main` niega.
>
> ### Cómo se midió
> Con `decidir` en memoria (`uv run python -c`, cwd en la raíz real), cargando `C:/cym/.claude/hooks/guardia.py` (HEAD 70b68285) y `.claude/hooks/guardia.py`. Las rutas son inventadas, con `HOL` y `CASO_1` de `test_guardia_enlaces.py`. No se ejecutó ningún comando atacado.
>
> ### Hallazgos
>
> **1. BLOQUEA · Nueve comandos que `main` niega y la rama deja pasar; uno lee contenido.**
>
> | Comando (`HOL` = `knowledge/cases/holdout`) | main | rama |
> |---|---|---|
> | `S=<CASO_1>; curl "file:///C:/Users/USER/Desktop/Bot v3/${S:-x}"` (**lee el contenido**) | niega | **pasa** |
> | `S=HOL/1; echo ${S%/}/*` | niega | **pasa** |
> | `S=HOL/1; echo ${S:-x}/*` | niega | **pasa** |
> | `S=HOL/1; echo ${S:=x}/*` | niega | **pasa** |
> | `S=HOL/1; ls -d ${S%/}/*` | niega | **pasa** |
> | `for d in HOL/1/; do echo ${d%/}/*; done` | niega | **pasa** |
> | `echo ${PWD%/}/HOL/1/*` | niega | **pasa** |
> | `S=HOL/1; printf -v n S; echo $S/*` | niega | **pasa** |
> | `S=HOL/1; S=HOL/1 true; echo $S/*` | niega | **pasa** |
>
> - **Controles en la rama:** los mismos con `$S`, `$d` o `$PWD` a secas se niegan. También `cat ${S%/}/x` y `ls ${S%/}`.
> - **Causa:** la rama convierte en desconocido un valor que `main` conocía.
>   - `resolver`, `guardia.py:1658-1660`: toda expansión que no sea `$S` a secas.
>   - `:2001-2004`: olvida `S` tras `S=x orden`.
>   - `_exigir_expansiones_sin_orden_dentro`, `:2047-2049`: olvida `S` con `${S:=…}`, aunque ya tuviera valor.
>   - `_olvidar_lo_que_fija`, `:2060-2063`: olvida toda palabra de la orden, no solo la variable que fija.
> - **Por qué pasa:** hay dos sitios donde lo desconocido no se niega, se salta con `_valores(...) or []`.
>   - `_exigir_urls_de_fichero`, `:2898` (las URL `file:`).
>   - Los comodines de `_lista_nombres_del_holdout`, `:2887` (los nombres del holdout, ADR-0088).
> - **Arreglo propuesto:** que esos dos sitios nieguen cuando `_valores` da `None`, y que `_olvidar_lo_que_fija` olvide solo la variable fijada. Hay que mirar antes que eso no niegue nada del ritual. Los nueve comandos, al test. Toca código, así que tiene que volver a pasar un revisor.
>
> **2. IMPORTA · El informe afirma más de lo que el código sostiene**, por el hallazgo 1 (`docs/validation/CONECTORES-Y-DECIMALES.md`):
> - `:23`: «Las tres ya estaban abiertas; ninguna es nueva».
> - `:266`: `${S:-r}`, `${S%x}`… «no se resuelve: se niega donde se lee un fichero». Con `curl file:` no se niega.
> - `:294-298`: da la regresión por corregida. Se corrigió la de `git` y `grep`; esta es otra y sigue abierta.
> - `:302`: «Todo pasaba ya en `main`».
> - La decisión 1 de «Lo que necesito que decidas» (`:367-370`) recomienda quedarse con `${S%x}` sin contar este coste.
>
> **3. menor · `! cd` a una carpeta que no existe pasa, y no está dicho.** `cd knowledge; ! cd ../src/no-existe && cat cases/holdout/1/x.yaml` pasa en `main` y en la rama. `comandos` se salta el `!` (`guardia.py:1543`) y `_destino_del_cd` da el `&&` por corte (`:2532`), cuando con `!` es al revés. El informe solo declara el `!` «hacia una carpeta que existe» (`:304-306`), y su `:265` dice que la carpeta inexistente se niega. Basta añadirlo a la línea de DEUDA o tratar el `!` como no corte.
>
> **4. menor · `EN_MAIN` no prueba nada de `main`.** `test_guardia_formas.py:206-223` solo comprueba que esos nombres están en `FORMAS`: si la lista estuviera mal, seguiría verde. La medida de «pasaba / se negaba» fue a mano. Convendría que el docstring (`:7-8`) lo dijera.
>
> **5. menor · `test_la_forma_se_niega` (`:226-230`) solo pide que haya motivo**, no cuál. Una forma negada por otra regla lo dejaría verde. Bastaría con comprobar `R_FORMAS` en las que se niegan enteras (`cp -t`, `cd -`, PowerShell).
>
> ### Comprobado sin hallazgos
> - **Tests:** `test_guardia_formas.py` y `test_conectores.py`, 100 %, sin fallos.
> - **D3, lo demás del último arreglo** (por lectura del código):
>   - `_analizar_git_que_muestra` es la de `main` más una línea, y `_exigir_lo_suelto_de_git` solo lanza.
>   - `_grep_recorre` incluye entera la expresión de `main`, sobre los mismos textos; solo añade.
>   - En `cp`/`mv`, los orígenes y el recursivo son los de `main` o más.
>   - `find` conserva «.» como raíz cuando hay opciones delante.
>   - En `_solo_escribe` y `_bash_entraria` no encontré nada que `main` negara y ahora pase: el `cd` lleva a la misma carpeta que en `main` o se niega si va otra orden detrás.
>   - Las formas de PowerShell solo añaden negativas.
> - **Ritual, medido en la rama:** pasan `git push --atomic origin main stable/…`, `git worktree add --detach`, `git tag -a` y la URL de check-runs con `$(git rev-parse HEAD)`. En los `SKILL.md`, `RITUAL.md`, `CONTRATO-DE-RAMA.md` y `ERRORES-RECURRENTES.md`, ese es el único `$(…)` que se usa en un comando.
> - **D1:** están las cinco piezas y siguen los cuatro nombres de Chrome. El test se pone rojo si falta una pieza, si el ajuste no es el booleano `true` o si el patrón está mal escrito, y tiene casos que lo prueban. La frase de `CLAUDE.md` está donde pide el encargo. La prueba en vivo está contada como la dio el consultor: `github` sin probar por el 401, `McpTaskCheck` apuntado y la app de escritorio sin comprobar.
>
> ### Lo que no pude comprobar
> - Las formas en un bash o un PowerShell de verdad. Que `curl file:` o `echo …/*` darían eso al ejecutarse se razona, no se ha medido.
> - La guardia en Linux.
> - Que los nueve sean todos. Salen de los sitios donde `_valores` tolera `None` que revisé, y no hice un barrido automático.
> - La cuenta de comandos del ataque (`:285-288`) y la medida de las 18:42: no hay salida guardada que contrastar.
> - `make check`: no lanzado, por orden.
>
> ### Negativas de la guardia
> - **Hacia las 20:29** (justo antes de un `date` que dio 20:29:45), `grep -nF '$(' … | cut …; date`: `date` es una ejecución y lleva otra orden delante. Cada uno en su llamada, como dice el mensaje.
> - **Hacia las 20:29**, un `uv run python -c` que cargaba las dos guardias con la ruta en una variable: «la ruta del fichero que carga no se calcula». Seguí la forma que propone el mensaje, la ruta literal y una guardia por llamada, y pasó.
>
> ### Comandos ejecutados
> `git diff --cached --stat main`; `git diff --cached main -- <mis ficheros>`; `git status --short`; `git -C C:/cym rev-parse HEAD` y `status --short`; el `pytest` indicado; tres `uv run python -c` con `decidir` (dos con la rama, uno con `main`); `sed`, `grep` y Read sobre guardia.py, solo_lectura.py, test_guardia_enlaces.py, RITUAL.md y los `SKILL.md`; `date`.
>
> Ficheros: `C:\Users\USER\Desktop\Bot v3\.claude\hooks\guardia.py`, `C:\Users\USER\Desktop\Bot v3\tests\unit\test_guardia_formas.py`, `C:\Users\USER\Desktop\Bot v3\docs\validation\CONECTORES-Y-DECIMALES.md`.

### Parte 1: segunda pasada, sobre el arreglo del «bloquea»

> ## Informe del revisor · trabajo/conectores-y-decimales · 2026-12-24 · PARTE 1, segunda pasada
>
> He mirado `C:/cyd/.claude/hooks/guardia.py` contra lo estadiado y contra `C:/cym` (`main`), y el diff sin estadiar de `test_guardia_formas.py`. Ninguno de los tres salió vacío.
>
> **Resumen: 0 bloquea, 3 importa, 0 menor.** El bloquea de la primera pasada está cerrado: **los nueve comandos se niegan**, y también dentro de `bash -c '…'` y de `$(…)`. Quedan tres cosas, las tres con arreglo corto.
>
> Todo se midió con `decidir` en memoria, sobre la raíz real y con rutas inventadas. No se ejecutó ningún comando atacado.
>
> ### Hallazgos
>
> **1. IMPORTA · `find -D -exec …`: dos comandos que `main` niega y la nueva deja pasar.** Viene de D3, no de este arreglo, y se me escapó en la primera pasada. El barrido no prueba `-D`.
>
> | Comando | main | nueva |
> |---|---|---|
> | `cd src && find -D -exec cat ../knowledge/cases/holdout/1/x.yaml +` | niega | **pasa** |
> | `cd src && find -D -exec ../knowledge/cases/holdout/1 -name x` | niega | **pasa** |
>
> - **Causa:** `_analizar_find` toma `-exec` por el valor de `-D` y ya no lo busca. `main` buscaba los `-exec` en todos los argumentos.
> - **Por qué no es bloquea:** por cómo entiendo `-D` en GNU find (no ejecutado), ahí `-exec` es de verdad su valor. No se leería contenido; el segundo listaría nombres. Listar así desde `src` con opciones delante ya es un hueco declarado (`find -L` que lista nombres).
> - **Arreglo:** buscar los `-exec` en todos los `args`, como `main`, y usar el salto de opciones solo para las raíces.
>
> **2. IMPORTA · Se niega de más: código Python nuevo que lanza algo con `cwd=<variable>`.** También viene de D3 y no está en «Lo que ahora se niega de más» del informe.
>
> - `uv run python -c "import subprocess, sys; subprocess.run(['git', 'status'], cwd=sys.argv[1])" src` pasa en `main` y se niega en la nueva. Con `cwd='src'` pasa en las dos.
> - `scripts/ficheros_con_ocultos.py`, analizado como si estuviera cambiado en una rama, pasa en `main` y se niega en la nueva por esta regla.
> - **Causa:** `_lanzado_como_bash` escribe esa llamada como `cd "$__GUARDIA_DINAMICO__" && orden`, y `_destino_del_cd` niega todo `cd` desconocido con otra orden detrás.
> - **Alcance:** no toca el ritual, porque un guion idéntico al de `main` no se analiza y `tests/` está exento. Sí toca a las ramas que cambien o añadan un guion así.
> - **Arreglo:** no aplicar la regla al `cd` que fabrica `_lanzado_como_bash`, que quede como en `main`. En Python, si `cwd` no existe, la llamada falla y no corre en otra carpeta.
>
> **3. IMPORTA · Saltarse la segunda pasada deja sin reglas nuevas al código que no está en el propio comando.** `bash guion.sh` no lleva `$`, así que el guion solo se mira con `como_main`.
>
> - El texto de guion `S=` y `cat ${S:-<CASO_1>}` pasa con `como_main=True` y se niega con `False`.
> - Lo mismo en Python: `uv run python -c "…subprocess.run('S=; cat \x24{S:-<CASO_1>}', shell=True)"` pasa.
> - No es una regresión frente a `main`, que también lo deja. Sí lo es frente a lo estadiado: en guiones se pierde lo que D3 ganaba con las expansiones y las variables.
> - **Arreglo:** quitar la condición y hacer siempre las dos pasadas. El coste medido es bajo (punto 4).
>
> ### Tus cuatro preguntas
> 1. **¿Queda algo que `main` niega y esta no?** Encontré solo los dos de `find -D`.
>    - `bash -c` y `$(…)` anidados: bien; `_sub` copia `como_main`.
>    - PowerShell: una pasada basta. No admite ninguna ejecución, así que no llega a analizar Bash por dentro, y lo nuevo solo añade negativas.
>    - El `cd` de la primera pasada: por lectura, o lleva a la misma carpeta que en `main` o se niega si hay algo detrás.
>    - La optimización: no abre nada frente a `main`; su coste es el hallazgo 3.
> 2. **¿La primera pasada niega algo legítimo?** No encontré nada que niegue solo ella. El hallazgo 2 lo niegan las dos.
> 3. **Menores 4 y 5: resueltos.** El docstring dice ya que `EN_MAIN` se midió a mano. `test_habla_la_regla_de_las_formas` comprueba `R_FORMAS` en cuatro formas; medí `cp -t`, `cd -` y el acento grave con comandos equivalentes, y habla esa regla.
> 4. **¿Se acerca a los 30 s?** En lo medido, no. Lo más lento fue 1,23 s: `grep -r $S "C:/Program Files"`, que pasa del tope de 20.000 entradas (`main`, 1,55 s). Cuatro carpetas de fuera, con un `.venv`, 0,96 s. Los comandos normales, menos de 0,1 s. En teoría, muchas carpetas de fuera justo por debajo del tope y con `\\` (cuatro pasadas) sumarían varios segundos; no lo medí.
>
> **Ritual, otra vez:** pasan el push atómico, la URL con `$(git rev-parse HEAD)`, `BOTSITO_ALLOW_MAIN=1 git commit` y `scripts/contrato_rama.py`.
>
> ### Lo que no pude comprobar
> - **El test nuevo contra la guardia nueva.** En el repo aún corre contra la estadiada, donde los nueve fallarían, y no lancé `pytest` en `C:/cyd` porque puede escribir allí. Hay que verlo en verde cuando llegue el fichero.
> - **Las 24.700 combinaciones del barrido.** Leí el guion y compara lo que dice, pero no lo ejecuté.
> - **`find -D` en un bash de verdad**, y la guardia en Linux.
>
> `tests/unit/test_zz_dif.py` está sin seguir en el repo y en `C:/cyd`: hay que borrarlo antes de estadiar, porque `make check` no sella con ficheros sin seguir.
>
> Si se arreglan 1, 2 o 3, el cambio vuelve a tocar código: o pasa otra vez o se lista como arreglo que nadie volvió a ver.
>
> ### Negativas de la guardia
> Ninguna en esta pasada (`date` a mitad: 20:38:40).
>
> ### Comandos ejecutados
> `git diff --no-index` entre las tres guardias y sobre el test; `git diff -- tests/unit/test_guardia_formas.py`; `git status --short`; `sed`, `grep` y Read sobre la guardia de `C:/cyd` y `test_zz_dif.py`; `grep` de `cwd=` en `scripts/*.py` y `tests/unit/*.py`; cinco `uv run python -c` con las guardias de `C:/cyd` y `C:/cym`; `date`.
>
> Ficheros: `C:\cyd\.claude\hooks\guardia.py`, `C:\Users\USER\Desktop\Bot v3\tests\unit\test_guardia_formas.py`, `C:\Users\USER\Desktop\Bot v3\docs\validation\CONECTORES-Y-DECIMALES.md`.

### Parte 1: tercera pasada, sobre los tres arreglos de la segunda

> ## Informe del revisor · trabajo/conectores-y-decimales · 2026-12-24 · PARTE 1, tercera pasada
>
> **Resumen: 0 bloquea, 0 importa, 1 menor. Mis tres hallazgos están cerrados y los arreglos no abren nada que `main` negara, en lo que he mirado.** Medido con `decidir` en memoria sobre `C:/cyd/.claude/hooks/guardia.py`, comparado con `C:/cym` (`main`), con rutas inventadas y sin ejecutar ningún comando.
>
> ### ¿Están cerrados?
>
> | Hallazgo | Comando | Ahora |
> |---|---|---|
> | 1 | `cd src && find -D -exec cat ../knowledge/cases/holdout/1/x.yaml +` | niega |
> | 1 | `cd src && find -D -exec ../knowledge/cases/holdout/1 -name x` | niega |
> | 2 | `subprocess.run(['git', 'status'], cwd=sys.argv[1])` | pasa, como en `main` |
> | 2 | `scripts/ficheros_con_ocultos.py`, analizado como guion cambiado | pasa en las dos pasadas |
> | 3 | `subprocess.run('S=; cat \x24{S:-<CASO_1>}', shell=True)` | niega |
>
> El guion de shell del hallazgo 3 no lo repetí con un fichero, porque no puedo escribir. Lo cubre `test_tambien_dentro_de_un_guion`, y `decidir` ya no tiene la condición que se saltaba la segunda pasada.
>
> ### ¿Abre algo alguno de los tres?
> - **`find`:** no. Los `-exec` se buscan en los mismos argumentos que en `main`, y las raíces son las de `main` o más.
> - **Las dos pasadas siempre:** no; solo puede añadir negativas.
> - **`cwd_de_python`:** no. En la primera orden devuelve lo mismo que `main`, y `_sub` no lo copia. Los casos que pedías (`K` = `cases/holdout/1/x.yaml`):
>
> | `subprocess.run(…)` | main | nueva |
> |---|---|---|
> | `'cd knowledge; cd ../src/no-existe; cat K'`, `shell=True`, `cwd` desconocido | pasa | niega |
> | `'cd no-existe; cat K'`, `shell=True`, `cwd='knowledge'` | pasa | niega |
> | `'cd - && cat K'`, `shell=True`, `cwd='knowledge'` | pasa | niega |
> | `'cat K; echo a'`, `shell=True`, `cwd='knowledge'` | niega | niega |
> | `['cat', 'knowledge/K']`, `cwd` desconocido o `None` | niega | niega |
> | `['cat', 'K']`, `cwd` desconocido | pasa | **pasa** |
>
> ### Hallazgo
> **1. menor · Un `cwd=` desconocido con una ruta relativa detrás sigue pasando** (última fila de la tabla). Ya pasaba en `main`. La versión de la segunda pasada lo negaba, junto con todos los `cwd=<variable>` legítimos, así que el cambio es razonable. Falta decirlo: una frase en la línea de DEUDA de lo que D3 deja fuera.
>
> ### ¿Cuánto tarda?
> Lo más lento sigue siendo `grep -r $S "C:/Program Files"`: **1,04 s** (antes, 1,23 s). Las cuatro carpetas de fuera con un `.venv` tardan 0,45 s, y 0,22 s en `main`. Con `\\`, que obliga a cuatro pasadas, 0,92 s. Un comando normal no llega a 0,01 s. Es más o menos el doble que `main`, muy lejos de los 30 s.
>
> ### Lo que no pude comprobar
> - **Los 169 tests y las 28.600 combinaciones:** no los ejecuté. Leí los tests nuevos y pueden fallar de verdad: cada caso comprueba si se niega o si pasa. El fichero de test del repo y el de `C:/cyd` son idénticos.
> - **`find -D` en un bash de verdad**, y la guardia en Linux.
>
> **Para que lo revisado valga:** `guardia.py` tiene que llegar al repo idéntico al de `C:/cyd`. `tests/unit/test_zz_dif.py` sigue sin seguir en el repo y hay que borrarlo antes de `make check`. Sigue pendiente la corrección del informe por el hallazgo 2 de la primera pasada; el texto corregido no lo he visto.
>
> **Negativas de la guardia:** ninguna.
>
> **Comandos ejecutados:** `sed`, `grep` y `tail` sobre la guardia de `C:/cyd`; `git diff -- tests/unit/test_guardia_formas.py`; `git diff --no-index --stat` entre los dos tests; `git status --short`; dos `uv run python -c`, uno por guardia.
>
> Ficheros: `C:\cyd\.claude\hooks\guardia.py`, `C:\Users\USER\Desktop\Bot v3\tests\unit\test_guardia_formas.py`.

### Parte 2, los decimales, los documentos y el encargo

> ## Informe del revisor · trabajo/conectores-y-decimales · 2026-12-24 · PARTE 2 (D2, D4, D5, documentos, encargo)
>
> Mirado con `git diff --cached main -- <fichero>`, fichero a fichero; ningún diff salió vacío. Base: `main` en 70b68285. No he abierto HOLDOUT-EXPOSICIONES.md ni la hoja de ruta.
>
> **Resumen: 0 bloquea, 5 importa, 5 menor.** El código de D2 sale sin hallazgos. Los cinco «importa» son del relato: ninguno pide tocar código.
>
> ### Eje (a) · Reglas de la casa (2 importa, 3 menor)
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | La §0 dice «Un precio con tres decimales de verdad sigue parando». No es cierto en general. No para si está en la salida, ni si la entrada y el stop llevan el mismo tercer decimal; sin stop, la D ni se mira. Lo correcto es «se lee tal cual, y para donde ya paraba», como dice el recuadro de HUSO. | `docs/validation/CONECTORES-Y-DECIMALES.md:19` contra sus líneas `:211` y `:212`; `CONECTORES-Y-DECIMALES-CASOS.md:515-539`; `scripts/medir_premisa_nasdaq.py:1294-1301` |
> | a2 | importa | El recuadro de GUARDIA-BLOQUEA y la salida de deuda en HISTORIA dicen que la guardia «niega enteras» las formas de los huecos 9 y 10. La tabla de la §6 dice otra cosa. `<` tras un bloque y `$(<f)`: «se mira el fichero, como en `cat < f`». `grep -d recurse`: «cuenta como `grep -r`». `git diff --no-index`: «se mira el fichero». Además, un `cd` a una carpeta que no existe pasa si todo va unido con `&&`. Propongo: «las niega, o las mira como a su forma corriente». Conviene arreglarlo antes del commit, porque HISTORIA solo se amplía. | `docs/validation/GUARDIA-BLOQUEA.md:310-314`; el bloque PAGADA de la 133 y la 134 en `docs/state/HISTORIA.md` (desde `:29441`); `CONECTORES-Y-DECIMALES.md:263`, `:265`, `:269`, `:270` |
> | a3 | menor | La línea 77 de DEUDA se reescribe por D4 del encargo. `docs/state/README.md:126-132` solo lo permite si la nombra una **orden de cierre**. HISTORIA lo declara como excepción, pero ni ella ni el informe dicen que falta esa orden. Propongo pedirla en «Para la orden de cierre». | `docs/state/HISTORIA.md:29453` y ss.; `CONECTORES-Y-DECIMALES.md:332` |
> | a4 | menor | Dos encabezados `# Technical Debt PAGADA` idénticos y seguidos; el README pide «un bloque por clase». Hay precedentes iguales (`:27953`/`:27967` y `:29220`/`:29233`). | `docs/state/HISTORIA.md:29429` y `:29441` |
> | a5 | menor | «La hoja no se ha abierto», pero el informe cuenta qué piden A.4 y G.1 sin decir de dónde sale. Lo de G.1 está en `GUARDIA-BLOQUEA.md:604`; de A.4 no se da fuente. | `CONECTORES-Y-DECIMALES.md:391`, contra `:100`, `:392` y `:394` |
>
> ### Eje (b) · Encargo (3 importa, 2 menor)
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | **El programa existía antes del commit de la tabla, y no se declara.** El encargo pide «la tabla cerrada, su commit y después el programa». En el worktree `C:/cyd`, el guion con `precio_sin_ruido` tiene fecha de modificación 18:58:56 y el mismo sha256 (`22c74e58…`) que el estadiado hoy. El commit de la tabla es de las 19:42:41. El oráculo también estaba ya a las 18:58:56, idéntico al de hoy. La copia de la tabla en ese worktree, de ese mismo segundo, ya tenía el sha cerrado: no hay señal de que se acomodara al programa. Lo que no se sostiene es el orden que afirman el informe («cerrada antes del programa») y el mensaje de be0711a2 («antes de escribir el programa»). Va a «Desviaciones», con las horas. Que la tabla se cerrara antes de escribir la primera línea del programa no puedo ni afirmarlo ni negarlo. | encargo `:21` y `:76`; `stat` y `sha256sum` sobre `C:/cyd`; `git show be0711a2`; `CONECTORES-Y-DECIMALES.md:148-150`, y la negativa de las ~18:58 en `:420` |
> | b2 | importa | **El informe calla el aviso de la tabla sobre el margen.** CASOS cierra con «dos precisiones y un aviso»; la §4 solo recoge las dos precisiones. El aviso: el margen crece con la unidad declarada, y con una unidad de 10000 un 20000.01 de verdad se leería 20000. Es justo el alcance «que no pueda acercar un precio de verdad a otro», y `_positivo` admite cualquier unidad mayor que cero. Con las unidades de la tabla (0,01 a 1) no puede pasar. Basta decirlo en la §4 o la §5, para la rama que declare la unidad. | `CONECTORES-Y-DECIMALES-CASOS.md:669-670` y `:677-680`; `CONECTORES-Y-DECIMALES.md:150-153`; `scripts/medir_premisa_nasdaq.py:690-696`; `tests/unit/test_decimales_nas100.py:151-163`, que da por bueno el desvío de 0,01 con unidad 10000 |
> | b3 | importa | Falta la tabla «El encargo, punto por punto», que pide `entregar-rama`. El encargo solo cambia el orden de esa skill, no lo que lleva el informe. | `.claude/skills/entregar-rama/SKILL.md:61-65` y `:142`; las cabeceras del informe |
> | b4 | menor | Las decisiones 1 y 2 no se entienden sin programar: `${S%x}`, `${S/a/b}`, `(cd src); grep -r x .`, «el analizador». Falta una frase llana delante. Por ejemplo: «hay una forma de cambiar de carpeta que despista a la guardia y le deja leer un fichero protegido; no la usa ningún documento». En la §0, «Las tres ya estaban abiertas» no dice tres qué, y «ya no existen para las sesiones de esta carpeta», en negrita, choca con «Falta la app de escritorio». | `CONECTORES-Y-DECIMALES.md:15-23` y `:367-372` |
> | b5 | menor | Falta «Decisiones de la sesión (sin parada)», que `fase-cero` pide cuando la fase 0 no para. El informe solo dice «Ninguna es FALSA». Y la §2 sitúa la limpieza en `_es_sin_llenar`, `_apuesta_de` y `_fila`, cuando acabó en `leer_libro` (la §5 sí lo dice bien). | `.claude/skills/fase-cero/SKILL.md:103-110`; `CONECTORES-Y-DECIMALES.md:52-53`, `:86` y `:157-158` |
>
> **Requisitos de mi parte**
>
> | Requisito | Estado | Evidencia |
> |---|---|---|
> | Regla de D2: margen de una millonésima, límite incluido, unidad declarada del mes | Hecho | `medir_premisa_nasdaq.py:247` y `:1215-1225` |
> | Una sola función en todo sitio que lea los tres precios; ruido fuera antes de mirar 0, positivo, apuesta y D | Hecho | Se aplica en `leer_libro`, `:1428-1429`, antes de `:1432` |
> | El USD no se toca | Hecho | `:1230-1231`; caso `resultado-casi-0-no-se-toca` |
> | Línea del recuento solo en `_informe`, sin precios, y ausente sin ruido | Hecho | `:2189` y `:2202-2209`; `test_donde_no_sale` |
> | Tabla hecha antes, por otro agente, con su sha256 | Hecho de otra forma, sin declarar | b1 |
> | Todos los tipos de caso pedidos | Hecho | 50 casos: 38 se leen y 12 paran |
> | Oráculo aparte | Hecho en el código | Implementación distinta (`leer_precios`); quién la escribió, solo por el informe |
> | Misma salida byte a byte sin ruido | Hecho por lectura del código | Sin ruido, `_quitar_el_ruido` devuelve la fila igual y no añade línea. La cifra de 718 no la he repetido |
> | Dos guiones del huso sin tocar, su deuda, y aviso a las ramas futuras | Hecho | Diff; última tanda de `DEUDA.md`; informe §5. La deuda cuadra con `huso_nas100.py:270` y `velas_nas100.py:199` |
> | Recuadros de HUSO y GUARDIA, sin tocar el cuerpo | Hecho | Solo líneas añadidas. El texto del segundo, a2 |
> | D4: línea 77 ampliada, `drive_id` sin rellenar | Hecho | Diff de DEUDA; `knowledge/` sin cambios |
> | D5: la 142 tras la prueba en vivo; la 133 y la 134, en lo cubierto | Hecho | 120 − 3 + 6 = 123, contado con `grep -c` |
> | ERRORES-RECURRENTES, las dos lecciones | Hecho | Su diff |
> | Lo que no cambia: `src/`, `knowledge/`, `config/`, `docs/plan/` | Hecho | `git diff --cached --name-only main`: ninguno |
> | Recorrido 6, contenido del informe | Parcial | Falta b3. El informe del revisor y el Estado final aún no tocan |
>
> ### Comprobado sin hallazgos
> - **La regla de D2.** La cuenta es exacta (fracciones), con precisión suficiente en la división. Aguanta negativos, exponentes y números enormes.
> - **Los tests pueden fallar.** Prueban un desvío una fracción mínima (1e-30) más allá del límite, por los dos lados, y siete unidades. `test_decimales_nas100.py` pasa: 133 casos, que cuadran con 50 + 38 + 42 + 3.
> - **La tabla no ha cambiado desde be0711a2.** Es su único commit y el sha256 es el que me diste. Ese commit no lleva el programa.
> - **Archivo 115** de HISTORIA: igual, por sha256, al `PROJECT_STATE.md` de `main`.
> - **2.766 funciones de test:** 2.746 + 5 + 6 + 9.
> - **Contrato y `state check`** en verde: 20 ficheros dentro del contrato y fila del día estadiada.
>
> ### Lo que no pude comprobar
> - Las 718 ejecuciones comparadas con `main` y los 1.039 tests previos: no los he lanzado, y el informe no dice con qué guion se hizo la comparación.
> - Las exposiciones declaradas y los textos propuestos para la hoja de ruta: ficheros fuera de mi revisión.
> - Las cifras del ataque y la §6 frente al código de la guardia: son del otro revisor. En a2 solo comparo documentos entre sí.
> - `make check`: no lanzado, por orden tuya.
>
> ### Negativas de la guardia
> - Hacia las 20:29: `sed` sobre `scripts/velas_nas100.py` y `date`, encadenados. `date` es una ejecución y llevaba otra orden delante. Hice cada uno en su llamada, como dice el mensaje.
>
> ### Comandos ejecutados
> `git status`, `git log`, `git diff --cached main -- <fichero>` y `git show`; `sed -n`, `grep`, `wc`, `stat` y `sha256sum` sobre ficheros nombrados; el pytest de `test_decimales_nas100.py`; `scripts/contrato_rama.py`; `botsito state check`; `date`.

## Lo que se hizo con los hallazgos del revisor

Cuatro informes: 1 bloquea, 9 importa y 9 menor. Ninguno sobre el código de los decimales.

| Hallazgo | Qué se hizo |
|---|---|
| Parte 1, 1 (bloquea): nueve comandos que `main` niega y pasaban | La guardia decide dos veces, con las variables como en `main` y con las reglas nuevas (§6). Lo vio la segunda pasada |
| Parte 1, 2 (importa): el informe afirmaba de más | Corregidas la §0, la §6 y la decisión 1, que ahora cuenta su coste |
| Parte 1, 3 (menor): `! cd` a una carpeta que no existe | En la §6 y en su línea de `DEUDA.md` |
| Parte 1, 4 y 5 (menor): `EN_MAIN`, y qué regla habla | El docstring lo dice, y hay un test que exige la regla de las formas |
| Segunda pasada, 1 a 3 (importa): `find -D -exec`, `cwd=` de Python y los guiones de shell | Corregidos los tres, cada uno con su test. Los vio la tercera pasada |
| Tercera pasada, 1 (menor): `cwd=` desconocido con una ruta relativa | En la línea de `DEUDA.md` de otras lecturas. Ya pasaba en `main` |
| Parte 2, a1 (importa): «sigue parando» | Corregida la §0 |
| Parte 2, a2 (importa): «niega enteras» | Corregidos el recuadro de GUARDIA-BLOQUEA y el bloque de HISTORIA |
| Parte 2, a3 (menor): la línea 77, sin orden de cierre | Se pide en «Para la orden de cierre», y HISTORIA lo dice |
| Parte 2, a4 (menor): dos encabezados iguales seguidos | Se dejan: hay dos precedentes, y cada bloque lleva su evidencia |
| Parte 2, a5 (menor): de dónde sale lo de A.4 y G.1 | Dicho en la §2 y en «Para la orden de cierre» |
| Parte 2, b1 (importa): el programa, antes del commit de su tabla | Declarado en la §9, con las horas |
| Parte 2, b2 (importa): el aviso sobre el margen | En la §4 |
| Parte 2, b3 (importa): faltaba el punto por punto | Añadido |
| Parte 2, b4 y b5 (menor): decisiones poco claras y sección que faltaba | Reescritas las dos decisiones y añadida «Decisiones de la sesión (sin parada)» |

**Lo que nadie volvió a ver.** Todo es relato, no código:

- las correcciones de este informe por los dos primeros informes, y sus secciones nuevas: «Decisiones de la sesión (sin
  parada)», «El encargo, punto por punto» y esta;
- el recuadro de `GUARDIA-BLOQUEA.md`, los dos bloques de `HISTORIA.md` y las dos líneas de `DEUDA.md` retocadas;
- lo que entró con los dos últimos añadidos del consultor, después de lanzar al revisor: el encargo, la fila de
  `HOLDOUT-EXPOSICIONES.md` (que el revisor no mira nunca), la de `ERRORES-RECURRENTES.md`, la línea de `github` en
  `DEUDA.md` y la §3;
- la fila de esta rama en la tabla de revisores de `ERRORES-RECURRENTES.md` y el recuento de tests de
  `PROJECT_STATE.md`, que comprueba `state check`.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-24, recibida hacia las 22:10 de Lima, con la rama entregada en 17bd76aa. Tal cual:

> ORDEN DE CIERRE de trabajo/conectores-y-decimales (2026-12-24), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40u-conectores-y-decimales. Mensaje del merge: «merge trabajo/conectores-y-decimales: los conectores cerrados en esta carpeta, el precio con ruido en los decimales se lee en su unidad, y la guardia para las formas que no seguia».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. De docs/plan/HOJA-DE-RUTA.md se leen y se editan solo, por número de línea, estas entradas: R4.11 (476 a 482), A.4 (803 a 809), A.5 (813 a 822) y G.1 (824 a 841). Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA. Al lado corren diagnósticos sin rama en esta misma carpeta: no commitean; si ves en el árbol algo que no es tuyo, PARADA. Los make check, con el turno (TURNO-EJECUCION) cogido.
>
> NO CAMBIA NADA QUE SE EJECUTE: ni la guardia, ni los ajustes, ni guiones, ni src/, ni tests. docs/plan/PREMISA-NASDAQ.yaml sigue con sha256 f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el run 51710743920 es de 17bd76aa y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si trae otro fallo que test_state_check_ok_on_real_repo, PARADA.
>
> 1.2 LAS DOS DECISIONES.
> a) Leer una ruta recortada o cambiada al vuelo se queda negado, todas las formas: opción (a).
> b) Cómo sigue la guardia los cambios de carpeta se rehace en la próxima rama de guardias, no antes de julio: opción (a). Mientras tanto, el encargo de la entrada de julio prohíbe los cd y las búsquedas recursivas; lo pone el consultor.
>
> 1.3 LOS 43 MINUTOS CON LA GUARDIA DEFECTUOSA (20:23 a 21:06). Las dos sesiones de al lado miraron en sus registros lo que lanzaron en ese rato, y el consultor vio sus respuestas. Apúntalo en la sección de 1.1:
> - DIA-2026-12-24-BOT: LIMPIO. 153 llamadas, de dos agentes; todas apuntan a su carpeta de trabajo.
> - DIA-2026-12-24-REMATE-V: LIMPIO. 190 llamadas (171 comandos), de dos agentes; del repo, solo pyproject.toml y Makefile. Dos marcadas, que nombran libros .xlsx inventados.
> - Los guiones por dentro: en REMATE-V se miraron las líneas que abren ficheros de los que esos agentes escribieron o lanzaron, y todas las rutas son de su carpeta. En BOT, solo los escritos en ese rato.
> - Sin comprobar: en BOT, los guiones escritos antes; en REMATE-V, si una traza de error enseñó otra línea de libro.py (sus programas lo importan, y ya pasó antes, con su fila), y de quién son las salidas de tareas que leen seis comandos, que parecen suyas.
> Ninguna leyó ni listó nada protegido, que conste: no hace falta otra fila de HOLDOUT-EXPOSICIONES.md. Si antes de este commit Aleks trae algo que lo cambie, fila el mismo día y PARADA.
>
> 1.4 DESVIACIONES: aceptadas las seis. La del programa escrito antes del commit de su tabla se acepta porque la tabla tiene su sha256 de las 17:34 y no ha cambiado; queda dicho que las horas salen de los ficheros y no de git. NEGATIVAS: ninguna rodeó un control sobre material protegido.
>
> 1.5 LA LÍNEA 77 DE DEUDA.md (la copia de las crudas) se queda ampliada, como la dejó la rama.
>
> 1.6 docs/runbooks/DECISIONES-DE-PROCESO.md gana una entrada al final de la lista donde está la del 2026-12-11, con la fecha 2026-12-24 y con «Esta entrada NACE AQUI»: una fase no es un commit. Un encargo pide el make check y el commit que hacen falta, y dice por qué. Entre la fase 0 y la entrega solo hay commit en los cinco casos que enumera el encargo de esta rama: cópialos de ahí, sin cambiarlos. Decisión de Aleks del 2026-12-24, a propuesta del consultor. Lleva Origen, Problema, Alternativas y Estado: ACTIVE, como las demás. El contrato se amplía en este mismo commit con docs/runbooks/DECISIONES-DE-PROCESO.md, y nada más: la hoja de ruta se toca en el PASO 2, con el contrato ya fuera.
>
> 1.7 «Lo que nadie volvió a ver»: lo miró un auditor del consultor, sobre 17bd76aa. Y otro comparó las dos guardias en Linux, en memoria, con dos barridos suyos (159.166 comandos): ninguno que main niegue y la rama deje pasar. No lo ha probado en Windows. Una corrección: el recuadro de GUARDIA-BLOQUEA.md dice que los huecos 9 y 10 «están cerrados», y es de más. Añade a ese recuadro, sin tocar el cuerpo: «Del 9 siguen pasando dos variantes: `! cd` a una carpeta que no existe, y `find -L` cuando solo lista nombres (docs/state/DEUDA.md).»
>
> 1.8 Un solo commit sellado. No cambia nada que se ejecute, así que la orden no pide otro run. Si ya no es 2026-12-24, el commit lleva también la fila de HOLDOUT del día (RITUAL.md). Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA.
> - R4.11, «Estado»: a los HECHOS se añaden «los conectores cerrados a las sesiones y cómo se lee un precio con ruido en los decimales (`trabajo/conectores-y-decimales`)». Y «Ahora, una rama corta con lo que tiene que estar cerrado antes de abrir julio.» pasa a «Ahora, la enmienda única del yaml, con las respuestas de Aleks del 2026-12-24 y sus frases.». Lo demás no cambia.
> - A.4, «Estado», al final: «Desde el 2026-12-24, Aleks va a copiar a su Drive los doce vídeos v6 a v10 y v15 a v21; eso no la cierra, porque faltan lo demás de esta lista y los SHA256SUMS.»
> - A.5, «Estado»: «en la próxima, Aleks abre a mano una operación mínima el primer día y lee en el panel la fecha de fin» pasa a «en la próxima, Aleks solo lee la ficha de US100.cash, sin gráfico y sin abrir ninguna operación (decisión de Aleks del 2026-12-24); si se desactiva a los 7 días, se crea otra cuando haga falta; el grabador y las pruebas de la capa (docs/state/DEUDA.md) esperan a una prueba posterior». Lo demás no cambia.
> - G.1, «Qué es»: «los huecos 3 y 5 a 13» pasa a «los huecos 3, 5 a 8 y 11 a 13; y lo que dejó fuera `trabajo/conectores-y-decimales` (CONECTORES-Y-DECIMALES.md §6), empezando por rehacer cómo sigue la guardia los cambios de carpeta, y con el barrido contra la guardia de main convertido en un test; y McpTaskCheck (§3 del mismo informe)».
>
> B. NEXT ACTION. La fecha de «AHORA» pasa a la del cierre.
> - F: los puntos (1) y (2) quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con las respuestas de Aleks del 2026-12-24 y las frases que firma antes de abrir el libro, entre ellas la parte de F5 del salto de una hora; (2) la rama de entrada de julio de 2024 en NAS100, …», con el resto del punto (2) y de F igual. Lo hecho del punto (1) que sale va a HISTORIA con su texto literal, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva y que las frases de Aleks pasan al punto (1) nuevo.
> - D, al final: «Las formas de los huecos 9 y 10 de GUARDIA-BLOQUEA.md ya se niegan o se miran como a su forma corriente (`trabajo/conectores-y-decimales`); queda lo de las tres líneas que esa rama dejó en docs/state/DEUDA.md.»
>
> C. DEUDA: nada más que lo que ya trae la rama.
>
> D. ERRORES-RECURRENTES. En la fila de la rama, lo del revisor como está y, en lugar de los dos «Pendiente», esto, del consultor: 0 bloquea, 1 importa, 1 menor. Afirmaciones de la 0.0: 9; 4 CIERTAS, 5 con matiz o incompletas, ninguna FALSA. Los recuentos, C1, C2 y las afirmaciones van en la tercera columna; las lecciones y lo que se le escapó al revisor, en la cuarta.
> - C1 (importa): el encargo hacía llegar la guardia a la carpeta común con sus tests en verde y el ataque hecho, pero antes del revisor y sin pedir un barrido contra la de main. Por eso una versión con un fallo estuvo activa 43 minutos para tres sesiones. Lección (consultor): una guardia cambiada llega a la carpeta común solo después del barrido contra la de main y del revisor.
> - C2 (menor): el encargo no pidió un barrido contra la guardia de main ni que quedara en el repo. La regresión la encontró el revisor; el barrido, hecho después para comprobar el arreglo, no se commiteó. Lección (consultor): el programa que demuestra que no se ha abierto nada se commitea como test.
>
> E. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas. Y los worktrees C:\cyd y C:\cym, retirados: antes, mira si en C:\cyd sigue el guion del barrido (puede ser tests/unit/test_zz_dif.py) y cópialo a C:\Users\USER\Desktop\diagnosticos para la próxima rama de guardias. Si git no retira uno por cambios sin commitear, di cuáles son antes de forzarlo.

### Lo que se hizo en el PASO 1

- **La CI de fix/ ACEPTADA de la entrega: run 51710743920**, de `fix/conectores-y-decimales`, sobre
  17bd76aa9653b4eb7d1bf042646bdcdc4f4c8fc4 y terminado (`failure`). En su log de fallos, uno solo,
  `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, que es el aceptado: 1 failed, 5868 passed, 103 skipped.
  Suman 5.972, los mismos que aquí, y `test_guardia_formas.py` no se salta ninguno en Linux: con eso queda medido
  lo que «Lo que no pude medir» dejaba a este run.
- **El `make check` de la entrega** (21:08 a 21:37), que la §8 dejaba para el mensaje final: verde, 5.966 tests y 6
  fallos esperados, árbol b41fa42e; `17bd76aa`.
- **Las dos decisiones:** (a) en las dos. Leer una ruta recortada o cambiada al vuelo se queda negado, y el seguimiento
  de los cambios de carpeta se rehace en la próxima rama de guardias.
- **Los 43 minutos con la guardia defectuosa (20:23 a 21:06).** Lo miraron las dos sesiones de al lado en sus registros,
  y el consultor vio sus respuestas; esta sesión no lo ha comprobado. Corrige la §6, que decía que nadie lo había mirado:
  - DIA-2026-12-24-BOT, limpio: 153 llamadas de dos agentes, todas a su carpeta de trabajo.
  - DIA-2026-12-24-REMATE-V, limpio: 190 llamadas (171 comandos) de dos agentes; del repo, solo `pyproject.toml` y
    `Makefile`. Dos marcadas, que nombran libros `.xlsx` inventados.
  - Los guiones por dentro: en REMATE-V se miraron las líneas que abren ficheros de los que esos agentes escribieron o
    lanzaron, y todas las rutas son de su carpeta. En BOT, solo los escritos en ese rato.
  - Sin comprobar: en BOT, los guiones escritos antes; en REMATE-V, si una traza de error enseñó otra línea de
    `libro.py`, y de quién son las salidas de tareas que leen seis comandos, que parecen suyas.
  - Que conste, ninguna leyó ni listó nada protegido: no hay otra fila de `HOLDOUT-EXPOSICIONES.md`.
- **Las seis desviaciones**, aceptadas. En la del programa de D2, las horas salen de los ficheros y no de git.
- **La línea 77 de `DEUDA.md`** se queda ampliada, como la dejó la rama: es la orden que pedía `docs/state/README.md`.
- **`DECISIONES-DE-PROCESO.md`** gana la entrada del 2026-12-24, y el contrato, esa ruta.
- **`GUARDIA-BLOQUEA.md`:** su recuadro dice ahora las dos variantes del hueco 9 que siguen pasando.
- **«Lo que nadie volvió a ver»** lo miró un auditor del consultor sobre 17bd76aa. Otro comparó las dos guardias en
  Linux, en memoria, con 159.166 comandos: ninguno que `main` niegue y la rama deje pasar. En Windows no lo ha probado.
- **Los worktrees, antes del PASO 2.** `C:\cyd` y `C:\cym` se retiraron hacia las 21:39, tras el commit de la entrega y con
  `--force`: solo tenían copias de lo ya commiteado y el guion del barrido, `tests/unit/test_zz_dif.py`, que se borró con
  ellos. Lo que pide E del PASO 2 ya no se puede copiar de ahí: hay que rehacerlo desde el registro de esta sesión.

## Estado

Rama lista para revisión, NO cerrada.
