# CONECTORES-Y-DECIMALES · Los conectores cerrados, el precio con ruido en los decimales y las formas que la guardia no sigue

> PLANTILLA: informe de la rama `trabajo/conectores-y-decimales`, EN CURSO; lo rellenan sus fases.

Rama `trabajo/conectores-y-decimales`, abierta el 2026-12-24 desde `main` en 70b68285 (el commit de
estado sobre el merge 71382454 del tag `stable/F40t-huso-libro-nas100`). Encargo:
`docs/encargos/trabajo-conectores-y-decimales.md`, recibido a las 17:26 de Lima (`date`). Tramo:
«Carril: guardias y deuda».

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

- **D2: el ruido se quita solo al leer la celda** (`_es_sin_llenar`, `_apuesta_de` y `_fila`). Más adentro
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
  v21: con los doce vídeos no se cierra.

### Las deudas que toca la rama

`DEUDA.md`, buscadas por pieza. Las suyas: la 142 (los conectores), la 133 y la 134 (las formas) y la 77 (las
copias). De la guardia, sin tocarlas: 28, 33, 34, 53 a 55, 82, 90, 111, 125 a 132 y 135 a 137. De
`medir_premisa_nasdaq.py`: 120 a 122 y 138 a 141.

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
escribían. Va en «Lo que necesito que decidas».

**La prueba en vivo: sin comprobar en vivo.** La hace Aleks.

Lo que se vio en la sesión de la rama, que no la sustituye porque ya estaba abierta: a las 19:14, al guardar
`settings.json`, Claude Code le quitó en caliente todas las herramientas `mcp__` (Drive, Gmail, Canva, Spotify,
Notion, las de los plugins, las del navegador y las de la memoria) y las tres de recursos, incluida
`ReadMcpResourceDirTool`. A las dos sesiones de al lado, si están en esta carpeta, les habrá pasado lo mismo.

## 4. D2 · La tabla de casos

`docs/validation/CONECTORES-Y-DECIMALES-CASOS.md`, cincuenta casos, hecha por un agente que no escribió la regla ni
el programa, y cerrada antes del programa: sha256
`66d9b6770e7155c7a4ba50739eb826734c5760037a075194c3fe186933bffa8f`. No enseña ningún caso que la regla no
conteste. Dos precisiones suyas quedan fijadas en ella: qué cuenta como celda con ruido (las tres de precio de
todas las filas del mes, llenadas o no, solo si cambia el valor) y que una salida pequeña que pasa del margen
se lee tal cual.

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

## Estado

EN CURSO.
