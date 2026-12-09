# DEUDA-A-SU-FICHERO · La deuda técnica sale de PROJECT_STATE.md a docs/state/DEUDA.md

> PLANTILLA: informe de la rama `trabajo/deuda-a-su-fichero`. Estado: EN CURSO. La base, la 0.0,
> el inventario, lo hecho por fase, la tabla de tests, la comparación con `main`, las desviaciones,
> «Lo que no se pudo medir o decidir», la CI, el revisor, «Para Aleks» y «Para la orden de cierre»
> se escriben aquí según avanza la rama.

Rama `trabajo/deuda-a-su-fichero`, abierta el 2026-12-08 desde `main` en 7b407bb7 (el commit de
estado sobre el merge 1f5bf75f del tag `stable/F40i-puerta-antes-de-f26`). Encargo:
`docs/encargos/trabajo-deuda-a-su-fichero.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio.
Tag previsto al cerrar: `stable/F40j-deuda-a-su-fichero` (no se crea en esta rama). La rama no lee
material del trader.

## Base, comprobada con git al abrir (2026-12-08)

- `git rev-parse main origin/main`: `7b407bb7370fbba8b0d2ff866be5363fe69c3d4f` las dos veces; el
  árbol, limpio.
- `git rev-parse "stable/F40i-puerta-antes-de-f26^{commit}"` = `git rev-parse main^1` =
  `1f5bf75f604525e9a277a2a587899404b1cc9a9f`; en origin (`git ls-remote --tags`: el tag anotado
  01c90499).
- CI de `main` sobre 7b407bb7 (API de check-runs, sha literal): `python completed success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 24.260 bytes.
## Fase 0 (2026-12-08)

El encargo dice que la fase 0 no para salvo en cuatro casos: una afirmación FALSA de la 0.0 que
cambie una decisión; tocar una ruta protegida; un test o herramienta que lea las viñetas de
Technical Debt de `PROJECT_STATE.md` de un modo que la mudanza rompa sin poder arreglarlo sin
debilitarlo; o una mudanza que no pueda hacerse byte a byte. No se da ninguno (abajo, «¿Hay que parar?»),
así que la rama sigue con F1.

Lo medido aquí es `main` en 7b407bb7 más la apertura (que solo cambia la cabecera de
`PROJECT_STATE.md`, el Archivo 104 de HISTORIA, el encargo, el contrato, este informe y la fila
del día). El subagente `auditor-encargo` contrastó el encargo en paralelo; al final de esta sección van
su resumen y lo que añade, punto por punto (su informe entero no se pegó: revisor, b3).

### 0.0 · Las afirmaciones, medidas

| # | Afirmación (resumida) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `test_project_state.py` exige las secciones en orden (con «Technical Debt»), rechaza encabezados de más, tope de 25.000 bytes; no lee las viñetas | CIERTA | `tests/unit/test_project_state.py:6-18` (la lista; «Technical Debt» en :14), :37-40 (orden y `sobran`), :21 y :52 (`tamano < TOPE_BYTES`). `_sections` (:24-25) solo mira las líneas `## `. |
| 2 | `test_documentos_vivos.py` exime «## Technical Debt», comprueba por subcadena que exista; `VIVOS` tiene siete ficheros, ninguno de `docs/state/` | CIERTA | `tests/contract/test_documentos_vivos.py:67` (la exención), :88 (`s not in texto`: subcadena), :46-55 (seis README y `docs/plan/HOJA-DE-RUTA.md`). |
| 3 | `test_project_state_rutas.py` lee PROJECT_STATE entero y exige las rutas bajo src, docs, knowledge, tests, scripts y config; la deuda cita unas diez, casi todas solo ahí | CIERTA | `tests/unit/test_project_state_rutas.py:16` (la expresión) y :20 (el texto entero). Con la misma expresión, la sección cita 10 rutas distintas; 8 solo ahí (auditor, punto 3): `docs/validation/HISTORIAL-SIN-GIT.md`, `docs/validation/REABRIR-Y-FUENTE-DOCUMENTAL.md`, `knowledge/cases/meses_reservados.yaml`, tres de `scripts/`, `src/botsito/corpus/libro.py` y `tests/unit/test_cableado.py`. |
| 4 | `ids_citados` vigila CLAUDE.md, PROJECT_STATE.md y todo `docs/`: un fichero nuevo bajo `docs/state/` queda cubierto sin cambios | MATIZ | Cubierto sin cambios: `src/botsito/validation/ids_citados.py:39-40` (`DOCUMENTOS_RAIZ`, `DIRECTORIO_DOCS`) y `documentos` (`rglob("*")` de `docs/`, sobre el disco). El matiz: «los ids» son solo los de `comun.ids.FUENTE` (`ev-*`, `fb-*`, `ADR-NNNN`); los `A-nn` y `RN-nnn` de las viñetas no los comprueba nadie, ni hoy en PROJECT_STATE ni mañana en DEUDA.md. No se pierde nada respecto a hoy; no cambia ninguna decisión. |
| 5 | `test_tree.py` exige el README de `docs/state`, y nada a un fichero nuevo ahí | CIERTA | `tests/unit/test_tree.py:14` (`docs/state` en `DOC_DIRS`); `docs/state/README.md` existe. |
| 6 | `state check` lee Current Branch, Current Feature, Tests Currently Passing, Last Stable Commit y Completed Features, no Technical Debt; la regla 5 impide, en `main` tras el tag, cambiar otro fichero que PROJECT_STATE.md | CIERTA | `src/botsito/cli.py:105-176`: :123, :130-138, :143, :160-168 (también los archivos de HISTORIA) y :174 (Current Feature, solo para imprimir el OK). Regla 5 en :149-157 (`git diff --name-only <tag>..HEAD`, todo lo que no sea `PROJECT_STATE.md` es error). |
| 7 | `test_hoja_de_ruta.py` lee la Next Action y los Pendientes heredados, no Technical Debt, y no valida la forma de un Refs en prosa | CIERTA | `tests/unit/test_hoja_de_ruta.py:46-47` y :60-62; las referencias son solo los tokens `NA:`, `HER:`, `ID:` y `F:` (`referencias`, :105-114). Matiz del auditor: `problemas_b` busca esos tokens en todo el bloque de la entrada, no solo en el Refs; la línea de A.4 no lleva ninguno. |
| 8 | El hook de arranque solo lee la Next Action; ninguna skill ni agente lee las viñetas | CIERTA | `.claude/hooks/estado_sesion.py:126-129` (`letras_vivas`). En `.claude/` la única mención de «Technical Debt» es `.claude/skills/ingerir-sesion/SKILL.md:74`, que remite a una deuda sin leerla. |
| 9 | Ningún script ni test lee PAGADA, RECLASIFICADA o ACORTADA | MATIZ | `git grep` en `tests`, `src`, `scripts`, `.claude`, `Makefile` y `pyproject.toml`: cero. El matiz (auditor): tres guiones de anexos que nada ejecuta las nombran (`docs/validation/anexos/PREVIA-SESION-5/comprobar_movido.py`, `anexos/VIDEO-ENERO-2024/simular_cierre.py` y `anexos/VOZ-ENERO-2024/simular_cierre.py`). |
| 10 | `docs/state/README.md` fija la línea por deuda, las condiciones (a) a (d) y sus encabezados, la (e) solo de Technical Debt y la decisión del 2026-10-30 | MATIZ | Las cuatro cosas: `docs/state/README.md:13-16`, :21-22, :58-75, :77-92 y :94-97. El matiz: para la deuda hay dos encabezados (PAGADA y RECLASIFICADA, :73-74), y HISTORIA ya usa otro que el README no recoge, `# Technical Debt REESCRITA · excepción declarada en trabajo/grabador-sin-bucle` (auditor, punto 10). Va a «Para la orden de cierre». |
| 11 | La sección pesa unos 14.250 bytes con 83 viñetas; tras la mudanza PROJECT_STATE.md queda en unos 10.100 | CIERTA | Guion de medida de la sesión sobre `git show main:PROJECT_STATE.md`: la sección (líneas 74-160, encabezado y blancos incluidos) pesa 14.259 bytes; 83 viñetas de una línea, 14.151 bytes con su salto; sha256 de las viñetas en orden `5836e695ed7eecdcaa09c749c4cf8086f0370afab08fadac14691d7b249f7efa`. Previsto: 24.260 − 14.259 + 18 + 69 + 1 = 10.089 desde `main`; 10.184 desde la rama abierta (24.355). El real, en F1. |
| 12 | Ningún fichero de `.claude/skills` ni de `.claude/agents` está bloqueado por la guardia ni por `.claude/settings.json` | CIERTA (en el repo) | El hook de la guardia solo mira `Read\|Grep\|Glob\|Bash\|PowerShell\|Monitor` (`.claude/settings.json`, `PreToolUse`); ni `ask` ni `deny` nombran `.claude/`. Lo que haga Claude Code por su cuenta al editar `.claude/` se ve en F2. |

Ninguna es FALSA. Las tres con MATIZ no cambian ninguna decisión del encargo.

### 0.1 · El texto que fijan los tests

- `tests/unit/test_skills.py`: en cada skill y agente, toda ruta entre comillas invertidas que
  empiece por `docs/`, `src/`, `scripts/`, `tests/`, `knowledge/` o `.claude/` tiene que existir
  (plantillas fuera); cada skill o agente nombrado tiene que existir; y la cabecera (`name` igual a
  su carpeta y `description`; en un agente, también `tools` y `model`). Consecuencia: ninguna skill
  puede nombrar `docs/state/DEUDA.md` antes de que exista, así que las skills van en F2, después de
  F1.
- `tests/unit/test_revisor.py`: los fragmentos de `.claude/agents/revisor.md` (:72-90; la rama no lo
  toca); la frase de `CLAUDE.md` «Antes de declarar una rama lista para revisión: guarda el encargo
  en docs/encargos/, pasa el revisor y pega su informe al final del informe de la rama» y la
  cabecera de la tabla de ERRORES-RECURRENTES (:157-164); el frontmatter de `auditor-encargo.md`
  con YAML estricto, sus herramientas de lectura y su hook de Bash (:211-220).
- `tests/unit/test_push_atomico.py`: en los bloques de código de `RITUAL.md`, un solo
  `git push --atomic origin main stable/<tag>`, y en ningún runbook un push suelto de `main` o de un
  tag (:126-141). Nada más del texto de RITUAL.
- Y, de los que el auditor añade: `tests/unit/test_hooks_utf8.py:185-190` (RITUAL contiene
  «PYTHONUTF8» y no «PYTHONUTF8=1 git commit»); `tests/unit/test_contrato_rama.py:234-240` (cada
  bloque ```yaml de CONTRATO-DE-RAMA.md es un contrato válido, y hay al menos cuatro: la nota de D4d
  va en la prosa, no en la plantilla); `tests/unit/test_sello_make_check.py:307` (CLAUDE.md contiene
  «--no-verify»); y la lista `RITUAL` de `tests/unit/test_guardia_claude.py` (:1100-1143), fija
  dentro del test: un comando nuevo en RITUAL no entra en ella solo.

Nada de eso cambia con lo que la rama tiene que escribir; ninguno se toca ni se debilita, y el
contrato no necesita ampliarse por ellos.

### 0.2 · Inventario

**«Technical Debt» en el ámbito del encargo** (`git grep -n 'Technical Debt'`, por fichero y
recuento):

| Fichero | Menciones | ¿Instrucción viva? |
|---|---|---|
| `tests/unit/test_project_state.py` | 1 | No: el nombre de la sección en `REQUIRED_SECTIONS` (:14). Se queda. |
| `tests/contract/test_documentos_vivos.py` | 1 | No: la exención (:67). Su motivo se pone al día (D5). |
| `tests/contract/test_regla_mes_sin_filas.py` | 1 | No: comentario (:168). D8. |
| `src/botsito/cases/holdout.py` | 1 | No: comentario (:75). D8; ruta protegida. |
| `src/botsito/cases/ingesta.py` | 1 | No: docstring (:46). D8; ruta protegida. |
| `scripts/contrato_rama.py` | 1 | No: comentario (:274). D8; ruta protegida. |
| `.claude/skills/ingerir-sesion/SKILL.md` | 1 | No: remite a una deuda (:74). D8. |
| `CLAUDE.md` | 1 | La remisión del pasaje de `docs/validation/` (:93): pasa a nombrar el fichero (D6). |
| `docs/state/README.md` | 9 | Sí: la regla (:21, :61, :73-74, :81-86) y la historia (:127-128). D6. |
| `docs/runbooks/RITUAL.md` | 1 | No: historia (:428). Pero RITUAL describe el chore(cierre) y el commit de estado sin nombrar la deuda: D3 lo cambia en F2. |
| `docs/runbooks/ERRORES-RECURRENTES.md` | 11 | No como instrucción del runbook: son filas fechadas de la tabla de cada rama y una remisión entre paréntesis en un patrón (:34). Dos llevan una lección: la de :97 («buscar en Technical Debt las deudas cuyo dueño es "la próxima rama que toque <ruta>" frente a las rutas del contrato») la hace desde F2 el paso nuevo de `fase-cero` (D4b); la de :106 («grep del número en `docs/` y en Technical Debt») se sigue cumpliendo porque DEUDA.md está bajo `docs/`. No se editan (son el registro de cada rama). D8. |
| `docs/runbooks/DECISIONES-DE-PROCESO.md` | 3 | No: historia (:40-42) y una remisión (:28) que ya hoy no casa con ninguna línea (auditor, punto 8). D8. |
| `docs/runbooks/MIRAR-EL-MATERIAL.md` | 1 | No: historia (:108). D8. |
| `docs/plan/HOJA-DE-RUTA.md` | 5 | Remisiones en prosa: R5.6 (:538), R6a.4 (:615), R6a.6 (:637), ABIERTAS (ninguna lleva `**Estado:** HECHA`); el Refs de A.4 (:784), ABIERTA (:789); y G.5 (:891), HECHA (:898), que no se toca. D7. |
| `docs/plan/MASTER_PLAN.html` | 1 | No: un `## Technical Debt` de otra época (:774). D8. |

Fuera del ámbito (contadas, no se tocan): `docs/adr/` 14 menciones en 11 ADR (protegidos; 13 por
línea con `git grep -c`, y una partida entre dos líneas de ADR-0038, :44-45: revisor, a4),
`mql5/JOURNAL.md` 1 (protegido), `docs/HANDOFF.md` 5 (congelado).

Ningún runbook lleva una instrucción viva de anotar en «Technical Debt» de PROJECT_STATE: el
contrato no se amplía por D8.

**Qué hace `make check` con un fichero nuevo bajo `docs/state/`.** Si no está estadiado, no sella
(`CLAUDE.md`, «main no se toca»). Estadiado: el contrato lo admite (`docs/state/DEUDA.md` está en
`rutas_permitidas`); `ids_citados` lo recorre (0.0, 4); `test_tree.py` no le pide nada (0.0, 5); y
la lista de ficheros con texto oculto de la guardia (`scripts/ficheros_con_ocultos.py`) recorre los
ficheros de `docs/` seguidos por git: las mismas 83 líneas ya están en HISTORIA (Archivo 104) y
HISTORIA no está en esa lista, así que no se espera ningún cambio (auditor, punto 2; se comprueba en
el `make check` de F1). Ningún test lee la sección de deuda de PROJECT_STATE.md más allá de su
encabezado.

**Los pasajes que D2 a D6 obligan a cambiar**:

- `docs/state/README.md`: la lista de ficheros (:7-9), «Que va en cada sitio» (:13-16 y :21-22), el
  criterio de salida y sus encabezados (:58-75), la condición (e) (:81-86), la decisión de Aleks
  (:94-97); y «Como se archiva» (:44-56), que dice qué se archiva (D4d). F1.
- `CLAUDE.md`: «Por donde se empieza» (:10-18, el punto de D4a), el régimen de `PROJECT_STATE.md`
  (:94-97), una línea nueva en «Regímenes de cambio» y la remisión de :93. F1.
- `docs/runbooks/RITUAL.md`: lo que admite el chore(cierre) en DOS sitios, :118-119 (la frase «Ese
  commit solo admite …» del apartado de la fila de HOLDOUT; auditor, punto 4) y :150-181 (la lista);
  su bloque de comandos (:185-195); su puerta de `git status` (:196-202); lo que se edita en el
  commit de estado (:260-275) y su puerta (:295-300). F2.
- `.claude/skills/cerrar-rama/SKILL.md`: la `description` (:3), los Límites (:44-48), las
  Herramientas (:55-57, que dicen «Nada mas»: sin cambiarlas, la skill prohibiría editar la deuda
  en el cierre), el paso 3 (:70-83) y la Verificación (:120-124). F2.
- `.claude/skills/entregar-rama/SKILL.md`: el paso 4 (:63-67). F2.
- `.claude/skills/abrir-rama/SKILL.md`: las rutas de siempre del contrato (:69-70) y el paso 5 del
  Archivo (:80-86). F2.
- `.claude/skills/fase-cero/SKILL.md`: un paso nuevo tras el inventario (:64-66). F2.
- `.claude/agents/auditor-encargo.md`: el punto 3 (:40-46). F2.
- `docs/runbooks/CONTRATO-DE-RAMA.md`: el párrafo de las rutas de siempre (:88-92). F2.

### Las deudas que nombran lo que esta rama toca (lo que D4b pedirá a cada rama)

Buscadas en la sección de deuda de `main` por cada ruta de `rutas_permitidas` y por sus piezas
(«PROJECT_STATE», «HISTORIA», «README», «RITUAL», «skill», «auditor», «hoja de ruta», «CLAUDE»,
«test_project_state», «test_documentos_vivos», «ids_citados»):

| Deuda (arranque) | ¿Qué toca de la rama? | Decisión |
|---|---|---|
| «NADA COMPRUEBA MECANICAMENTE QUE EL CUERPO DE UN INFORME CERRADO NO CAMBIE» | la cita `CLAUDE.md:93` | se deja: la rama solo cambia la remisión |
| «Copia de seguridad de las crudas y los WAV … falta v18 a v23» | el Refs de A.4 en la hoja | se deja: D7 solo corrige el Refs |
| «Sin guardia contra fechas de días ocultos en lo que añade una rama.» y «HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037 …» | la fila de HOLDOUT que la rama añade | no aplica: la rama no escribe fechas de días ocultos |
| «Los guiones de los anexos no pasan por lint en make check.» | el guion de la mudanza vive fuera del repo | no aplica |

Ninguna deuda nombra `test_project_state.py`, `test_project_state_rutas.py`,
`test_documentos_vivos.py`, `docs/state/README.md`, RITUAL, CONTRATO-DE-RAMA, las cuatro skills ni el
auditor. Ninguna se paga en esta rama.

### El encargo frente al repo (el informe del auditor)

Resumen del auditor: 29 afirmaciones, 24 correctas, 0 incorrectas, 5 con matiz; 8 herencias que el
encargo no recoge y 2 que recoge sin citar su origen; ningún motivo de PARADA. Lo que añade, y qué
hace la rama con cada cosa:

1. Tests que fijan texto y que 0.1 no nombra: arriba, en 0.1. No se debilita ninguno.
2. La lista de ficheros con texto oculto recorre `docs/`: arriba, en 0.2; se comprueba en F1.
3. La clase `# Technical Debt REESCRITA` de HISTORIA (excepción declarada por el consultor en
   `trabajo/grabador-sin-bucle`), que el README no recoge: la rama no la convierte en regla; va a
   «Para la orden de cierre».
4. Pasajes de D3 que el encargo no enumera (`RITUAL.md:118-119`; la `description`, las Herramientas,
   el paso 3 y la Verificación de `cerrar-rama`; el paso 4 de `entregar-rama`): entran en F2, porque
   sin ellos las reglas se contradirían justo en el cierre de esta rama.
5. La herencia H6 de `docs/validation/RECORTE-ESTADO-2026-12.md` («lo arregla la rama que toque la
   hoja»): la corrección del Refs de A.4 (D7) la cumple; se cita en F2.
6. La lección de `ERRORES-RECURRENTES.md:97`: D4b la implementa (arriba, 0.2).
7. Menciones fuera del ámbito (ADR, `mql5/JOURNAL.md`, MASTER_PLAN, HANDOFF): contadas en 0.2.
8. `DECISIONES-DE-PROCESO.md:28`, una remisión que ya hoy no casa: D8 la lista.
9. `.claude/agents/auditor-encargo.md:55` dice que el orden lo da «la entrada F de la Next Action»,
   y la F de hoy trata de otra cosa: la rama no lo cambia (no es de su encargo); va a «Para la orden
   de cierre».
10. La comprobación del contrato con `tests/unit/test_deuda.py` no puede correr hasta F1: se corre
    desde F1.

### Lo que no pude medir

- Si Claude Code pide una confirmación al editar `.claude/skills/*` o `.claude/agents/*`: se verá en
  F2; si la pide, D4 manda dejar esos cambios para el último commit, como parche en «Para Aleks».

### Exposiciones

Ninguna de material del trader. La fila del día está en `HOLDOUT-EXPOSICIONES.md` y dice, además,
que un `grep` de la sesión para hallar el final de la primera tabla imprimió tres filas ajenas (las
líneas 269, 291 y 292 de `main`), que no se citan ni se usan.

### ¿Hay que parar?

No. Ninguna afirmación es FALSA; no hace falta tocar ninguna ruta protegida (los comentarios de
`src/` y `scripts/` se listan, D8); ningún test ni herramienta lee las viñetas; y la mudanza se
puede hacer byte a byte (83 viñetas de una línea, con su sha256). Las decisiones menores tomadas,
declaradas arriba: las lecciones de ERRORES-RECURRENTES no se editan; REESCRITA y la remisión vieja
del auditor van a la orden de cierre; los pasajes de D3 que el encargo no enumera entran en F2.

## F1 · La mudanza, sus guardias y sus reglas (2026-12-08)

### La mudanza (D1, D2)

Un guion de la sesión, fuera del repo (en su carpeta de trabajo; recibe la raíz por argumento),
ensayado primero en un clon `git worktree add --detach D:/wtdeuda HEAD` y después ejecutado sobre el
repo, con la misma salida en los dos:

| Medida | Valor |
|---|---|
| Viñetas que salen de `PROJECT_STATE.md` (en orden, cada una con su `\n`) | 83, sha256 `5836e695ed7eecdcaa09c749c4cf8086f0370afab08fadac14691d7b249f7efa` |
| Viñetas que entran en `docs/state/DEUDA.md`, releídas del disco | 83, sha256 `5836e695ed7eecdcaa09c749c4cf8086f0370afab08fadac14691d7b249f7efa` (iguales byte a byte) |
| Acortadas (llevan «Technical Debt ACORTADA») | 29 |
| Línea de introducción que sale | «Una linea por deuda ABIERTA; texto entero y criterio de salida: `docs/state/README.md`.»: sigue siendo cierta y pasa, tal cual, a la cabecera de DEUDA.md |
| Líneas en blanco descartadas entre viñetas | 1 (la que había entre la viñeta de los fotogramas de un tramo no citable y la de la ingesta) |
| `PROJECT_STATE.md` | 24.355 → 10.184 bytes (`main`: 24.260) |
| `docs/state/DEUDA.md` | 15.706 bytes, de ellos 1.555 de cabecera |

En `PROJECT_STATE.md` queda `## Technical Debt` con una sola línea, «La deuda abierta vive en
docs/state/DEUDA.md (una línea por deuda).», y la línea en blanco de antes de `## Reglas vivas`.
Las secciones y su orden no cambian. La cabecera de DEUDA.md dice qué es el fichero, de dónde sale,
su régimen (D2: entra la nueva, sale con (a) a (d) a HISTORIA, la (e) ya no para deudas nuevas, se
edita en la rama y nunca en el commit de estado), que antes de tocar una pieza se buscan ahí sus
deudas, sus guardias y que no es documento vivo; ninguna línea suya empieza por «- ».

### Las guardias (D5)

- `tests/unit/test_deuda.py` (nuevo, 6 funciones): la sección de PROJECT_STATE.md lleva
  exactamente el puntero y ninguna viñeta; DEUDA.md existe, sin CR, acaba en salto de línea, tiene
  cabecera y, tras ella, solo viñetas de una línea no vacías.
- `tests/unit/test_project_state_rutas.py` (2 funciones más): las rutas que cita DEUDA.md existen,
  con la misma expresión `_RUTA` que las de PROJECT_STATE.md. `test_las_rutas_de_project_state_existen`
  no cambia ni una línea, y ahora exige además `docs/state/DEUDA.md`, porque el puntero la cita.
- Los ids: `ids_citados` recorre todo `docs/` (`src/botsito/validation/ids_citados.py`,
  `documentos`), así que DEUDA.md queda cubierta sin cambios, con el matiz de la 0.0, 4: vigila
  `ev-*`, `fb-*` y `ADR-NNNN`, no `A-nn` ni `RN-nnn`, igual que hacía en PROJECT_STATE.md. No es
  motivo de PARADA (no se pierde nada).
- `tests/contract/test_documentos_vivos.py`: DEUDA.md NO entra en `VIVOS`, y lo dice un comentario
  junto a la lista (cada deuda lleva las cifras del día en que se anotó). La exención de
  «## Technical Debt» se queda (la sección sigue, D1) con su motivo al día: apunta a DEUDA.md.
- `tests/unit/test_project_state.py`: solo un comentario junto a «Technical Debt» en
  `REQUIRED_SECTIONS`. El tope de 25.000 y las secciones, iguales.

Recuento: 2416 → 2424 funciones de test (`uv run botsito state check`).

| Test | Qué fija | El caso que rompe |
|---|---|---|
| `test_deuda.py::test_project_state_solo_apunta_a_la_deuda` | la sección de PROJECT_STATE, solo con el puntero | sobre el árbol de `main`: falla (83 viñetas y la introducción); sintéticos en `test_project_state_roto_falla`: `vineta-en-project-state`, `sin-puntero`, `puntero-cambiado`, `linea-de-mas`, `sin-seccion` |
| `test_deuda.py::test_la_deuda_vive_en_su_fichero_con_su_forma` | DEUDA.md existe y tiene su forma | sobre `main`: falla («falta docs/state/DEUDA.md», y las viñetas de PROJECT_STATE); sintéticos: `test_sin_deuda_md_falla` y, en `test_deuda_md_rota_falla`, `linea-que-no-es-vineta`, `linea-en-blanco`, `vineta-de-dos-lineas`, `vineta-vacia`, `sin-cabecera`, `sin-salto-final`, `con-cr` |
| `test_deuda.py::test_el_arbol_bueno_pasa` | el control: un árbol sintético bien formado no da ningún problema | — |
| `test_project_state_rutas.py::test_las_rutas_de_la_deuda_existen` | las rutas que cita DEUDA.md existen | sobre `main`: falla («falta docs/state/DEUDA.md»); sintético: `test_una_ruta_inexistente_en_la_deuda_falla` (una deuda que cita `src/botsito/no_existe.py:12` y `docs/validation/NO-EXISTE.md`: las dos salen) |
| `test_project_state_rutas.py::test_las_rutas_de_project_state_existen` | sin cambios | — (ahora también rompe si falta DEUDA.md) |

### La comparación con `main` (skill `comparar-con-main`, «Para probar un test con el código de main»)

Dos clones desechables en `D:` (`git worktree add --detach D:/wtmain main` y `D:/wtdeuda HEAD`,
este con la mudanza ensayada), con `test_deuda.py` y `test_project_state_rutas.py` de la rama
copiados dentro, y `uv run pytest tests/unit/test_deuda.py tests/unit/test_project_state_rutas.py
-q -p no:cacheprovider --tb=line` en cada uno:

- `main`: `FF...............F.`, 3 fallan y 16 pasan. Fallan
  `test_project_state_solo_apunta_a_la_deuda` (84 problemas: uno por cada una de las 83 viñetas y
  otro porque la sección no es solo el puntero), `test_la_deuda_vive_en_su_fichero_con_su_forma`
  (85: los mismos y «falta docs/state/DEUDA.md») y `test_las_rutas_de_la_deuda_existen`
  («AssertionError: falta docs/state/DEUDA.md»). Los 16 que pasan son los sintéticos, que no
  dependen del árbol, y la comprobación de rutas de PROJECT_STATE de siempre.
- La rama (con los cuatro ficheros de tests del contrato que tocan esto: `test_deuda.py`,
  `test_project_state_rutas.py`, `test_project_state.py` y `test_documentos_vivos.py`): 33 pasan.

Los dos clones se borraron (`git worktree remove --force`, porque llevaban su `.venv` y los tests
copiados sin seguir) y `git worktree prune`; `git worktree list` volvió a dar solo el repo. Ningún
tag ni rama se creó en ellos. La primera versión de `test_las_rutas_de_la_deuda_existen` fallaba en
`main` por un `FileNotFoundError` y no por lo que afirma: se le añadió la aserción de que el
fichero existe antes de leerlo.

### Las reglas escritas (D6, la parte de F1)

- `docs/state/README.md`: la lista de ficheros de `docs/state` (entra DEUDA.md, con sus guardias);
  «Que va en cada sitio» (PROJECT_STATE lleva el puntero; DEUDA.md, la deuda, con su forma; la regla
  de la deuda dice cuándo se edita: en la rama, nunca en el commit de estado); «Como se archiva»
  (DEUDA.md no se archiva); el criterio de salida, que vale igual para DEUDA.md, con sus dos
  encabezados seguidos de «sale de docs/state/DEUDA.md»; la condición (e), que ya no se aplica a
  deudas nuevas (las 29 se quedan como están); la decisión de Aleks del 2026-12-08 tal cual, y la
  del 2026-10-30 debajo, como historia.
- `CLAUDE.md`: en «Por donde se empieza», el punto 2 nuevo (la deuda en DEUDA.md y que antes de
  tocar una pieza se buscan ahí las deudas que la nombran; los puntos 2 a 4 pasan a 3 a 5, y nada
  los cita por número fuera de informes viejos); el régimen de `PROJECT_STATE.md` dice que su
  «Technical Debt» solo apunta; una línea nueva en «Regímenes de cambio» para `docs/state/DEUDA.md`
  con sus guardias; y la remisión del pasaje de `docs/validation/` nombra el fichero. Las frases que
  fijan `test_revisor.py` y `test_sello_make_check.py` no se tocan.

Comprobado antes del `make check`, con todo estadiado: `uv run botsito state check` OK; las
comprobaciones del contrato (`test_project_state.py`, `test_project_state_rutas.py`,
`test_deuda.py`, `test_documentos_vivos.py`, `test_hoja_de_ruta.py`) más `test_historia.py`,
`test_ids_citados.py`, `test_tree.py`, `test_revisor.py`, `test_sello_make_check.py` y
`test_la_lista_de_la_guardia_es_la_que_se_calcula` (DEUDA.md no entra en la lista de ficheros con
texto oculto), en verde.

## F2 · El cierre, las skills y la hoja (2026-12-08)

Ningún fichero de `.claude/` pidió confirmación al editarse (0.0, 12): los cambios de `.claude/` van
en este commit y no hay parche pendiente para Aleks.

### Dónde y cuándo se edita la deuda (D3)

La regla, la misma en todos los sitios: la deuda se edita EN LA RAMA, en el commit que la paga o la
anota, o en el `chore(cierre)` si la manda la orden de cierre; NUNCA en el commit de estado de
`main` (`state check`, regla 5).

- `docs/runbooks/RITUAL.md`, en los seis sitios del inventario: la frase de lo que admite el
  `chore(cierre)` en el apartado de la fila de HOLDOUT (entra `docs/state/DEUDA.md`); un punto 5
  nuevo en «Antes del merge: el contrato sale de la rama» (la deuda junto a la Next Action, con los
  encabezados de salida); su bloque de comandos (`git add docs/state/DEUDA.md   # solo si el punto 5
  la cambió`; la sesión estadió DEUDA.md con `git add` en F1, pero la línea con su comentario no se
  probó contra la guardia: revisor, «Lo que no pude comprobar»); su puerta de
  `git status`; lo que se edita en el commit de estado (DEUDA.md no, nunca); y la puerta de una
  sola línea del commit de estado. El `git push --atomic` único y las frases de PYTHONUTF8 que fijan
  `test_push_atomico.py` y `test_hooks_utf8.py`, intactos.
- `.claude/skills/cerrar-rama/SKILL.md`: la `description`, los Límites (el commit de estado
  tampoco toca DEUDA.md), las Herramientas (Edit para DEUDA.md en la rama, si la orden lo manda: sin
  esto la skill lo prohibía con su «Nada mas»), el paso 3 (la deuda junto a la Next Action y la
  hoja, punto 5 del runbook), el paso 5 y la Verificación.
- `.claude/skills/entregar-rama/SKILL.md`, paso 4: lo que se prepara para el `chore(cierre)` incluye
  las líneas de DEUDA.md que la orden tendría que sacar o meter, y la deuda que la propia rama paga
  o anota se edita en el commit que la paga o la anota.
- `docs/state/README.md` y `CLAUDE.md` lo dicen igual desde F1.

### Que no se pierda de vista (D4b, D4c, D4d)

- `.claude/skills/fase-cero/SKILL.md`: un paso 4 nuevo, «Las deudas que toca la rama»: un `grep` en
  DEUDA.md por cada ruta de `rutas_permitidas` y por cada pieza, y la lista en el informe con «se
  paga», «se deja» o «no aplica». Los pasos 4 a 7 pasan a 5 a 8; la remisión interna «el formato
  del paso 5» pasa a «del paso 6», y el Artefacto nombra la sección nueva. Nada de fuera cita los
  pasos de `fase-cero` por número (`git grep`). Esta rama la hizo a mano en su fase 0 («Las deudas
  que nombran lo que esta rama toca»).
- `.claude/agents/auditor-encargo.md`, punto 3: busca también en `docs/state/DEUDA.md` (las deudas
  que nombran lo que el contrato deja tocar y las que tienen por dueño una rama como esta). El
  frontmatter, intacto (`test_revisor.py`).
- `.claude/skills/abrir-rama/SKILL.md`: las rutas de siempre del contrato recuerdan
  `docs/state/DEUDA.md` si la rama va a pagar o anotar una deuda; el paso 5 dice que el Archivo copia
  `PROJECT_STATE.md` entero y nada más, y que DEUDA.md no se archiva.
- `docs/runbooks/CONTRATO-DE-RAMA.md`: la misma nota, en el párrafo de las rutas de siempre (en la
  prosa: los bloques ```yaml que lee `test_contrato_rama.py` no cambian).

### La hoja de ruta (D7)

- R5.6, R6a.4 y R6a.6 (ABIERTAS): «(Technical Debt)» pasa a «(docs/state/DEUDA.md)».
- A.4, el Refs: cita la línea de deuda tal como está hoy, «Copia de seguridad de las crudas y los WAV
  … falta v18 a v23 (entera en HISTORIA, Technical Debt ACORTADA)», en DEUDA.md. Con eso se cumple la
  herencia H6 de `docs/validation/RECORTE-ESTADO-2026-12.md` («lo arregla la rama que toque la
  hoja»; auditor, punto 5). El «Estado» de A.4 no se toca (va a «Para la orden de cierre»).
- G.5, HECHA, no se toca. La hoja es documento vivo: lo escrito no lleva recuentos.

### Las menciones que no se persiguen (D8)

Por fichero y recuento, tras F2 (`git grep -c 'Technical Debt'`): `tests/contract/test_regla_mes_sin_filas.py`
1, `src/botsito/cases/holdout.py` 1, `src/botsito/cases/ingesta.py` 1, `scripts/contrato_rama.py` 1,
`.claude/skills/ingerir-sesion/SKILL.md` 1, `docs/runbooks/ERRORES-RECURRENTES.md` 11,
`docs/runbooks/DECISIONES-DE-PROCESO.md` 3, `docs/runbooks/MIRAR-EL-MATERIAL.md` 1 y
`docs/plan/MASTER_PLAN.html` 1. Fuera del ámbito: `docs/adr/` 13 por `git grep -c` en 11 ADR (14 con la que ADR-0038 parte en dos líneas), `mql5/JOURNAL.md` 1 y
`docs/HANDOFF.md` 5. Ninguna es una instrucción viva (0.2), así que el contrato no se amplió por D8.
Las que quedan en los ficheros que esta rama edita son el nombre de la sección o de los encabezados
de HISTORIA (`# Technical Debt PAGADA`, …), que siguen siendo esos.

No hay tests nuevos en F2: el recuento sigue en 2424.

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | BASE comprobada con git; sha de `main` y tamaño de PROJECT_STATE en el informe | Hecho | «Base, comprobada con git al abrir»: 7b407bb7, F40i sobre 1f5bf75f, CI verde, ninguna rama; 24.260 bytes |
| 2 | Tag previsto `stable/F40j-deuda-a-su-fichero`, sin crearlo | Hecho | no se creó ningún tag (`git tag -l "stable/F40j*"` vacío) |
| 3 | La decisión de Aleks, copiada tal cual a `docs/state/README.md` | Hecho | README, tras la condición (e): las dos frases entre comillas y la frase «Sustituye a su decisión del 2026-10-30 …», con la del 2026-10-30 debajo como historia |
| 4 | El contrato | Hecho | `contrato.yaml`, igual al del encargo (dos comentarios de más); no se amplió |
| 5 | OBJETIVO: la deuda en DEUDA.md con sus guardias; PROJECT_STATE lejos del tope; ninguna deuda perdida de vista | Hecho | F1 (10.184 bytes) y F2 (CLAUDE.md, fase-cero, auditor, abrir-rama) |
| 6 | QUÉ NO CAMBIA: ninguna deuda pagada, reescrita, resumida ni reordenada | Hecho | sha256 de las 83 viñetas igual antes y después (F1) |
| 7 | QUÉ NO CAMBIA: tope, secciones y su orden, Next Action (con la «(Technical Debt)» de la I), heredados y Reglas vivas | Hecho | `git diff main -- PROJECT_STATE.md`: solo la cabecera de la rama (Current Branch y Current Feature), Completed Features y Change Log (Archivo 104, como en toda apertura), el recuento de tests y la sección de deuda |
| 8 | QUÉ NO CAMBIA: HISTORIA solo se amplía; nada de src/, scripts/, knowledge/ ni ADR | Hecho | `git diff main --stat`; `test_historia.py` en cada `make check` |
| 9 | QUÉ NO CAMBIA: la rama no lee material del trader | Hecho | filas de HOLDOUT del 2026-12-08 y del 2026-12-09 |
| 10 | D1: la mudanza byte a byte, el puntero, la introducción a la cabecera, el blanco fuera, sha256 y recuento | Hecho | F1, «La mudanza» |
| 11 | D2: la forma y el régimen de DEUDA.md; (e) no para deudas nuevas; las acortadas contadas | Hecho | la cabecera de DEUDA.md; README; 29 acortadas |
| 12 | D3: RITUAL, cerrar-rama y entregar-rama dicen igual dónde y cuándo se edita | Hecho, y más | F2; con los pasajes que añadió el auditor (desviación 3) |
| 13 | D4a: CLAUDE.md, «Por donde se empieza» | Hecho | punto 2 nuevo (F1) |
| 14 | D4b: fase-cero, el paso de las deudas | Hecho | paso 4 nuevo (F2) |
| 15 | D4c: el auditor contrasta con DEUDA.md | Hecho | punto 3 (F2) |
| 16 | D4d: abrir-rama (Archivo y rutas) y CONTRATO-DE-RAMA | Hecho | F2 |
| 17 | D4: si `.claude/` pidiera confirmación, al último commit | No hizo falta | ninguna edición pidió confirmación (F2) |
| 18 | D5: las cuatro guardias; DEUDA.md fuera de VIVOS, dicho; motivo de la exención al día; la hoja sin recuentos | Hecho | F1, «Las guardias»; los ids, con el matiz de la 0.0, 4 |
| 19 | D6: README y CLAUDE.md en F1; RITUAL, CONTRATO-DE-RAMA, skills y agente en F2 | Hecho | F1 y F2 |
| 20 | D7: R5.6, R6a.4 y R6a.6; el Refs de A.4; HECHAS y Estado de A.4 intactos | Hecho | F2, «La hoja de ruta» |
| 21 | D8: las menciones listadas por fichero y recuento; instrucciones vivas corregidas | Hecho | F2, «Las menciones que no se persiguen»; ninguna instrucción viva |
| 22 | D9: el diagnóstico leído como mapa, solo ese fichero | Hecho | se leyó solo `T1-TECHNICAL-DEBT.md`; sus cifras no se usaron: todas se midieron de nuevo |
| 23 | PARADA solo en sus cuatro casos | Hecho | fase 0, «¿Hay que parar?»: ninguno se dio |
| 24 | FASE 0 en un commit con su make check: 0.0, 0.1, 0.2 | Hecho | 8a05e674 |
| 25 | F1 en un commit con su make check; los cinco casos que rompen; comparación con main en D:; sha256, recuento, acortadas, tamaños | Hecho | a682456a; F1 |
| 26 | F2 en un commit con su make check | Hecho | 2ecfd473 |
| 27 | ENTREGA: push como `fix/deuda-a-su-fichero` y CI de Linux, con un único fallo aceptado | Hecho | «La CI de Linux»: run 48233760433 sobre 2ecfd473, solo `test_state_check_ok_on_real_repo` |
| 28 | ENTREGA: el revisor con el alcance del encargo | Hecho | «Informe del revisor», pegado al final: 0 bloquea, 2 importa, 8 menor; lo hecho con cada uno, en «Lo hecho con los hallazgos del revisor» |
| 29 | ENTREGA: las secciones del informe | Hecho | este informe |
| 30 | ENTREGA: cada commit con tests nuevos sube el recuento | Hecho | F1: 2416 → 2424; F2 y la entrega no traen tests |
| 31 | ENTREGA: la fila de HOLDOUT de cada día antes de su primer make check, al final de la primera tabla, sin abrir otras | Hecho, con dos desviaciones | filas del 2026-12-08 y del 2026-12-09; desviaciones 1 y 7 |
| 32 | ENTREGA: el uso del plan, «no medido» | Hecho | «Lo que no se pudo medir o decidir» |
| 33 | REGLAS DE SIEMPRE | Hecho | cada commit con su `make check` sellado; ningún `--no-verify`; el guion de la mudanza, ensayado antes en un clon |

## Desviaciones

1. **Tres filas ajenas de HOLDOUT-EXPOSICIONES impresas.** Al buscar con `grep` el final de la
   primera tabla, la sesión imprimió las líneas 269, 291 y 292 de `main`. No se citan ni se usan; lo
   dice la propia fila del día, escrita antes del primer `make check`. Después, las líneas de ese
   fichero se localizaron solo por número.
2. **CLAUDE.md se adelantó un commit a fase-cero.** D6 pone CLAUDE.md en F1 y las skills en F2: entre
   a682456a y el commit de F2, el punto 2 de «Por donde se empieza» nombraba un paso de `fase-cero`
   que todavía no existía.
3. **D3, más pasajes que los que enumera el encargo.** El auditor encontró otra lista de lo que admite
   el `chore(cierre)` (`RITUAL.md`, apartado de la fila de HOLDOUT) y, en `cerrar-rama`, la
   `description`, las Herramientas («Nada mas»), el paso 5 y la Verificación. Sin cambiarlos, las
   reglas se contradecían justo en el cierre de esta rama; entran en F2, dentro del contrato.
4. **El motivo de la exención de «## Technical Debt» cambió**, como pide D5, aunque D1 diga que la
   exención «no cambia»: la exención sigue; solo su texto dice ahora que la sección apunta a DEUDA.md.
5. **La comparación con `main` se hizo antes del commit de F1.** El lado de la rama fue el clon donde
   se ensayó la mudanza (`D:/wtdeuda`, HEAD de la apertura más la mudanza y los dos tests), no un
   clon del commit de F1; el `make check` de F1, sobre el repo, corrió después los mismos tests en
   verde.
6. **Dos renumeraciones.** Los puntos 2 a 4 de «Por donde se empieza» pasan a 3 a 5, y los pasos 4
   a 7 de `fase-cero` a 5 a 8 (con su remisión interna). Nada vivo los citaba por número.
7. **Tres filas ajenas de HOLDOUT-EXPOSICIONES, impresas también al revisor.** El comando que la
   sesión le dio para ver las filas de la rama, `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
   sin `-U0`, le sacó como contexto las líneas 290 a 292 de `main`. No las cita ni las usa; se
   declara en la fila del 2026-12-09, antes de commitearla (revisor, a1).

## Lo que no se pudo medir o decidir

- **El uso del plan: no medido.**
- **La clase `# Technical Debt REESCRITA` de HISTORIA** (excepción declarada por el consultor en
  `trabajo/grabador-sin-bucle`): el README no la recoge, ni antes ni ahora; la rama no la convierte
  en regla. A decidir por el consultor si se escribe, y con qué encabezado.
- **Los ids `A-nn` y `RN-nnn` de la deuda no los vigila nadie**, ni antes en PROJECT_STATE ni ahora en
  DEUDA.md (`ids_citados` mira `ev-*`, `fb-*` y `ADR-NNNN`). No se pierde nada; es un hueco previo.
- **Remisiones que ya apuntaban mal o apuntarán a donde ya no está, en ficheros que la rama no
  puede o no debe tocar:** `docs/adr/0089-el-tope-del-trader-se-reinicia-de-sesion-en-sesion.md:13`
  y otros diez ADR («PROJECT_STATE.md, Technical Debt»; protegidos); `docs/runbooks/DECISIONES-DE-PROCESO.md:28`
  (una línea de deuda «que sigue abierta» que ya no existe); `.claude/agents/auditor-encargo.md:55`
  («la entrada F de la Next Action» da el orden, y la F de hoy trata de otra cosa).

## Para Aleks

- No queda ningún parche de `.claude/` pendiente: las cuatro skills y el agente se editaron sin
  pedir confirmación y van en el commit de F2.
- La sesión que cierre esta rama tiene que arrancar con la rama puesta (abajo, «Para la orden de
  cierre», 1).
- El hook de arranque (`.claude/hooks/estado_sesion.py`, `PARADA = re.compile(r"PARADA|…")`, que
  distingue mayúsculas) leía el título de la fase 0, entonces «¿PARADA?», como una PARADA sin
  respuesta y decía «ESPERANDO al consultor»; la fase 0 no paró, como manda el encargo. El título
  pasa a «¿Hay que parar?» en la entrega. Es la misma trampa que ya se conocía con los títulos que
  llevan la palabra en mayúsculas.

## Para la orden de cierre

1. **Cómo se escribe ESTE cierre con la regla nueva.** La sesión que cierre arranca con
   `trabajo/deuda-a-su-fichero` puesta, no con `main`: así lee el `RITUAL.md` y la skill
   `cerrar-rama` de la rama, que ya nombran `docs/state/DEUDA.md`; los de `main` todavía no. El
   `chore(cierre)` admite: `git rm contrato.yaml`; `docs/state/HISTORIA.md` (el registro del cierre);
   `docs/runbooks/ERRORES-RECURRENTES.md` (la fila de la rama); `PROJECT_STATE.md` si la orden cambia
   la Next Action; `docs/plan/HOJA-DE-RUTA.md` (la entrada de esta rama, abajo); y
   `docs/state/DEUDA.md` solo si la orden saca o mete alguna deuda (esta rama no paga ninguna). El
   commit de estado de `main` toca solo la cabecera de `PROJECT_STATE.md`; DEUDA.md, nunca.
2. **Propuesta de entrada para el «Carril: guardias y deuda» de la hoja:**

   ```
   ### G.10 · La deuda técnica en su fichero
   - **Refs:** —
   - **Qué es:** la deuda técnica abierta sale de PROJECT_STATE.md a docs/state/DEUDA.md, byte a byte, con sus guardias (tests/unit/test_deuda.py y las rutas de test_project_state_rutas.py), y el cierre, las skills y el auditor dicen dónde vive y cuándo se edita (decisión de Aleks del 2026-12-08, docs/state/README.md).
   - **Depende de:** nada.
   - **Quién:** la sesión, con el encargo del consultor.
   - **Hecho cuando:** PROJECT_STATE.md lleva solo el puntero; DEUDA.md tiene su forma y sus rutas vigiladas; RITUAL, cerrar-rama, entregar-rama, README y CLAUDE.md dicen lo mismo, y fase-cero y el auditor buscan en DEUDA.md.
   - **Estado:** HECHA (`trabajo/deuda-a-su-fichero`, `stable/F40j-deuda-a-su-fichero`; DEUDA-A-SU-FICHERO.md).
   ```
3. **Las deudas con fecha o con dueño**, para que el consultor decida si alguna sube a la Next Action
   (en DEUDA.md, por su arranque). «Con fecha» se lee aquí como fecha de vencimiento: 23 líneas de
   DEUDA.md llevan una fecha, casi todas la del día en que se anotaron, y esas no se listan (revisor,
   b2):
   - «Grabador F17 1.1: sin prueba dinámica (D9), la reverificación del lunes sin medir …»: dueño, la
     rama de la lectura del grabador, **antes de que la prueba venza, hacia el 2026-12-17**;
   - «No existe el comando que mida F26 sobre una partición …»: dueño, la rama del comando de medida;
   - «El libro de septiembre no está en libros.yaml …»: dueño, la rama que vaya a leer septiembre;
   - «El día quemado de holdout-2 no está en retirados.yaml …»: dueño, la rama que dé uso a holdout-2;
   - «Tests que no miran el estado en los días sin ticks …»: dueño, la rama que vuelva a tocar el
     respaldo M1 o `test_sello_respaldo`;
   - «El docstring de `engine/freno.py:7-8` …»: lo paga R6a.4;
   - «ADR 0087 (S-15, no existe) …»: lo saca la rama que lo cree.
4. **El rango de vídeos de A.4**, sin tocar: la línea de deuda (y ahora el Refs) dice «falta v18 a
   v23»; el «Estado», «falta la copia de v18 a v21»; el «Hecho cuando», «v6 a v21».
5. **Las menciones de D8**: F2, «Las menciones que no se persiguen», y las tres remisiones de «Lo que
   no se pudo medir o decidir».
6. **Fuera del alcance, visto por el revisor:** en `cerrar-rama`, las Herramientas siguen sin
   nombrar Edit para `docs/plan/HOJA-DE-RUTA.md`, aunque el paso 3 la edita (`.claude/skills/cerrar-rama/SKILL.md`,
   Herramientas frente al paso 3). Es el mismo «Nada mas» que esta rama corrigió para DEUDA.md, y
   viene de antes; se deja para la próxima rama que toque la skill.
7. **El tamaño de PROJECT_STATE.md**: 10.184 bytes en la rama (la sección de deuda, de 14.259 a 88
   bytes, contados igual: encabezado, contenido y la línea en blanco de antes de «Reglas vivas»); en `main`, tras el cierre, cambiará solo lo que cambie su cabecera.

## La CI de Linux

Push de 2ecfd473 (F2) como `fix/deuda-a-su-fichero` el 2026-12-09 a las 00:08 (hora de Lima): run
48233760433 (`gh run view 48233760433 --log-failed`). `make check` en Linux: ruff y el resto en
verde, y en pytest `1 failed, 4148 passed, 103 skipped in 451.22s`. El único fallo es el aceptado,
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama
'trabajo/deuda-a-su-fichero'; la rama actual es 'fix/deuda-a-su-fichero'»). En total son 4.252
tests, los mismos que en Windows (4246 passed y 6 xfailed); en Linux 103 se saltan.

El último commit de la entrega, 0951d537, se empujó igual el 2026-12-09: run 48239430757, medido
con `gh run view 48239430757 --json headSha,conclusion,status,headBranch,event` (`headSha`
0951d537611a6f785165b25057ad8acfbc5086ac, `headBranch` fix/deuda-a-su-fichero, `status` completed,
`conclusion` failure) y `--log-failed`: `1 failed, 4148 passed, 103 skipped in 393.67s`, y el único
que falla es el aceptado, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, con el mismo
mensaje.

## Lo hecho con los hallazgos del revisor

El revisor pasó sobre 2ecfd473, con el informe del árbol de trabajo; sus hallazgos se arreglaron después,
en el último commit, sin una segunda pasada.

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| a1 · su propia exposición a tres filas ajenas | importa | declarada en la fila del 2026-12-09, antes de commitearla, y como desviación 7; la causa es el comando sin `-U0` que le dio la sesión |
| a2 · `docs/state/README.md` pegado a las rutas de abrir-rama | menor | «como dice `docs/state/README.md`» |
| a3 · CLAUDE.md atribuía a Aleks todo el régimen | menor | «el fichero propio, decision de Aleks del 2026-12-08; este regimen, del encargo de `trabajo/deuda-a-su-fichero`» |
| a4 · 14 menciones en 11 ADR | menor | «13 por `git grep -c`, y una partida entre dos líneas de ADR-0038», en la fase 0 y en F2 |
| a5 · la fila 7 no nombraba Completed Features ni Change Log | menor | nombrados |
| b1 · las tres filas ajenas que imprimió la sesión | importa | ya estaba declarado (desviación 1 y fila del 2026-12-08); al consultor queda juzgarlo |
| b2 · «con fecha» sin declarar su lectura | menor | declarada en «Para la orden de cierre», 3 |
| b3 · el informe del auditor no está entero | menor | la frase dice ahora que van su resumen y lo que añade, no su informe entero |
| b4 · «en la rama no se tocan» frente a «se edita en la rama o en el `chore(cierre)`» | menor | entregar-rama: «antes de la orden no se tocan, y despues van al `chore(cierre)`, que tambien es un commit de la rama» |
| b5 · la fila 26 sin sha | menor | 2ecfd473 |
| Fuera del alcance: cerrar-rama, Herramientas sin la hoja de ruta | — | a «Para la orden de cierre», 6 |
| No comprobado: la línea nueva del RITUAL contra la guardia | — | F2 lo dice ya sin afirmar que pasa |

## Informe del revisor (subagente `revisor`, 2026-12-09), tal cual

## Informe del revisor · trabajo/deuda-a-su-fichero · 2026-12-09

Revisado sobre HEAD 2ecfd473, con base `main` 7b407bb7 (`git merge-base main HEAD` = 7b407bb7). El informe se ha leído en la versión del árbol de trabajo, como se pidió. En el árbol quedan dos ficheros cambiados sin estadiar: `docs/validation/DEUDA-A-SU-FICHERO.md` y `docs/validation/HOLDOUT-EXPOSICIONES.md`.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 1 importa, 4 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | **Hay que declarar la exposición del revisor en la fila del 2026-12-09.** La fila, sin commitear, dice: «El subagente `revisor` lee lo mismo, con el encargo de no abrir material ni filas de este fichero». Pero el comando que me indicasteis, `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`, sacó por pantalla tres filas ajenas como contexto del diff: las líneas 290 a 292 de `main`. No las cito ni las uso. CLAUDE.md exige declarar toda exposición el mismo día, así que la fila tiene que contarlo antes de commitearse. La próxima vez conviene usar `-U0`. | Salida de `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`: el bloque empieza en `@@ -290,6 +290,8 @@`, con tres líneas de contexto antes de las dos `+`. |
| a2 | menor | En abrir-rama, «`docs/state/README.md`» queda pegado a la lista de rutas de siempre del contrato. Se puede leer como una ruta más que añadir a `rutas_permitidas`, cuando es la referencia de la regla. | `.claude/skills/abrir-rama/SKILL.md:71`: «y `docs/state/DEUDA.md` si la rama va a pagar o anotar una deuda, `docs/state/README.md`)» |
| a3 | menor | CLAUDE.md atribuye a Aleks todo el régimen de DEUDA.md. Su decisión (README:126-128) solo dice que la lista sale a un fichero propio, con sus tests, y que el tope se mantiene. «Se edita en la rama» y «no se archiva» son decisiones del consultor (D3 y D4d del encargo). | `CLAUDE.md:103-109`: «… y no se archiva con el Archivo N (regla del 2026-12-08, decision de Aleks, `trabajo/deuda-a-su-fichero`)»; encargo:69 y :74 |
| a4 | menor | El informe dice «`docs/adr/` 14 menciones en 11 ADR» y lo atribuye a `git grep -c 'Technical Debt'`. Ese comando da 13 líneas en 11 ADR. La número 14 está partida entre dos líneas de ADR-0038 (:44 «…en Technical» y :45 «> Debt: …»), y ese comando no la cuenta. | `git grep -c "Technical Debt" HEAD -- docs/adr` suma 13; Grep multilínea `Technical\s+Debt` da «13 total occurrences across 11 files»; `git grep -n -E "Technical *$\|^[> ]*Debt" HEAD -- docs/adr` muestra 0038:44-45. Informe:106 y :361 |
| a5 | menor | La fila 7 de «El encargo, punto por punto» dice que en PROJECT_STATE solo cambian «la cabecera de la rama, el recuento de tests y la sección de deuda». También cambian las líneas de Completed Features y Change Log (Archivo 103 → 104). Es lo normal al abrir la rama, pero la frase no lo recoge. | `git diff main...HEAD -- PROJECT_STATE.md`: bloque `@@ -171,8 +87,8 @@`, «— ninguna desde el Archivo 104». Informe:378 |

Comprobado sin hallazgos:
- **Contrato.** `uv run python scripts/contrato_rama.py` da `CONTRATO: 21 ficheros dentro del contrato … 3 comprobaciones para el revisor`. Hoy sale con exit=1 por `G2: falta la fila de HOLDOUT-EXPOSICIONES del 2026-12-09 … estadíala`: la fila está escrita en el árbol pero sin estadiar. Hay que estadiarla antes del próximo `make check`. No es un defecto de lo commiteado. Los 21 ficheros de `git diff --name-status main...HEAD` están dentro de `rutas_permitidas`, más `contrato.yaml`.
- **Comprobaciones del contrato.**
  - `uv run botsito state check` da OK (exit=0).
  - `uv run pytest` de los cinco ficheros del contrato con `-p no:cacheprovider` da 53 en verde (exit=0).
  - `make check` no lo ejecuto. Su evidencia: `make-check.log` (00:08) trae `4246 passed, 6 xfailed`, `SELLO: make check en verde sobre el arbol cfba5ccc…` y `PICO DE MEMORIA … 579 MiB`. Ese árbol es `git rev-parse "HEAD^{tree}"` = cfba5ccc…, es decir, el sello es el de HEAD.
  - Además: test_skills, test_revisor, test_push_atomico, test_hooks_utf8, test_historia y test_tree dan 89 en verde.
- **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec` ni `knowledge/cases` (`git log … -- knowledge/spec knowledge/cases` da 0 líneas).
- **Holdout y regímenes.** `git diff --name-status main...HEAD` sobre knowledge/, data/manifests/, docs/adr/, src/, scripts/, mql5/, tools/, .claude/hooks/ y .claude/settings.json da 0 ficheros. HOLDOUT-EXPOSICIONES solo gana líneas (1+0 commiteada y 1 más en el árbol). Ninguna evidencia, feedback, ambigüedad ni ADR.
- **HISTORIA solo se amplía.** La de HEAD empieza byte a byte por la de `main`, y lo añadido contiene `git show main:PROJECT_STATE.md` entero (Archivo 104). numstat: 181 añadidas, 0 quitadas.
- **Informes cerrados.** Ningún `docs/validation/*.md` de `main` cambia salvo HOLDOUT-EXPOSICIONES (solo filas añadidas).
- **Tres guardias de `cita`.** No aplica: no se toca la spec.
- **Ensayos.** El guion de la mudanza se ensayó en `git worktree add --detach D:/wtdeuda` (informe:207-209). `git worktree list` da solo el repo.
- **Citas del informe contrastadas con su fuente, todas sostienen lo que dicen:**
  - `test_project_state.py` (main) :14, :21, :24, :39-40, :52;
  - `test_documentos_vivos.py` (main) :46-54, :67, :88;
  - `cli.py` (main) :149-157, la regla 5;
  - `.claude/hooks/estado_sesion.py:124-127`;
  - `test_revisor.py:157-164` y `test_push_atomico.py:126-141`;
  - `ids_citados.py:39-40` y :66-71;
  - `.claude/settings.json:76`: el matcher no incluye Edit ni Write;
  - HISTORIA:26385, el encabezado REESCRITA, que el README no recoge;
  - DECISIONES-DE-PROCESO:28: no hay en DEUDA.md ninguna línea sobre la CI en bucle.
- **Evidencia nueva.** Ninguna.

Fuera del alcance (no es un hallazgo de esta rama): en cerrar-rama, el apartado «Herramientas» sigue sin listar Edit para `docs/plan/HOJA-DE-RUTA.md`, aunque el paso 3 la edita (`.claude/skills/cerrar-rama/SKILL.md:55-58` frente a :82-84). Es el mismo «Nada mas» que la rama corrigió para DEUDA.md, y viene de antes.

### Eje (b) · Encargo
Resumen: 0 bloquea, 1 importa, 4 menor. Requisitos: 27 hechos, 3 parciales o en curso, 1 no hecho todavía. Además, 1 no aplica y 1 no se puede verificar.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | BASE: sha de main y tamaño de PS en el informe | Hecho | informe:14-24. `git merge-base` = 7b407bb7; `git cat-file -s main:PROJECT_STATE.md` = 24260. La CI de main no la he comprobado. |
| 2 | Tag F40j sin crear | Hecho | `git tag -l "stable/F40j*"` sale vacío |
| 3 | Decisión de Aleks copiada tal cual al README | Hecho | README:126-131. Comparada con encargo:14 normalizando espacios: idéntica (`in README: True`). La del 2026-10-30 sigue intacta en :135-138. |
| 4 | Contrato | Hecho | contrato.yaml:1-38 es igual que encargo:17-54, más dos comentarios |
| 5 | QUÉ NO CAMBIA: mudanza byte a byte, sin reordenar | Hecho | Viñetas de `main:PROJECT_STATE.md` (líneas 74-160) frente a las de `HEAD:docs/state/DEUDA.md`: 83 y 83, `equal lists True`, sha256 `5836e695ed7eecdcaa09c749c4cf8086f0370afab08fadac14691d7b249f7efa` en los dos lados. El árbol de trabajo es igual a HEAD. |
| 6 | Tope, secciones y orden, Next Action (con la «(Technical Debt)» de la I), heredados, Reglas vivas | Hecho | `PROJECT_STATE.md:34` conserva «(Technical Debt)». `grep "^## "`: las 11 secciones, en su orden. El diff no toca la Next Action, los heredados ni las Reglas vivas. |
| 7 | HISTORIA solo se amplía; nada de src/, scripts/, knowledge/ ni ADR | Hecho | Ver eje (a) |
| 8 | No se lee material del trader | Hecho (según lo declarado) | Filas de HOLDOUT del 12-08 y del 12-09 |
| 9 | D1: puntero exacto, la introducción a la cabecera, el blanco fuera, sha256 y recuento | Hecho | PROJECT_STATE.md:74-76; DEUDA.md:3; sección de 14.259 → 88 bytes; PS 24.355 → 10.184 (`git cat-file -s` en f924b585 y a682456a) |
| 10 | D2: forma y régimen; (e) no para deudas nuevas; acortadas contadas; encabezados | Hecho | DEUDA.md:1-23, cabecera de 1.555 bytes y ninguna línea «- »; 15.706 bytes, sin CR; 29 líneas con «Technical Debt ACORTADA»; README:100-102 y :121-124 |
| 11 | D3: RITUAL (lo que admite, bloque, puerta de status, commit de estado), cerrar-rama y entregar-rama | Hecho | RITUAL:119, :182-190, :200, :206-210, :276-278, :313; cerrar-rama:3, :45, :57-58, :85-88, :96, :128; entregar-rama:65-71 |
| 12 | D4a | Hecho | CLAUDE.md:14-17 |
| 13 | D4b | Hecho | fase-cero:67-73, con la renumeración interna correcta (:101 «paso 6») |
| 14 | D4c | Hecho | auditor-encargo:42-43 |
| 15 | D4d: abrir-rama y CONTRATO-DE-RAMA | Hecho | abrir-rama:70-71 y :84-86; CONTRATO-DE-RAMA:92-95 |
| 16 | D4, contingencia de `.claude/` | No aplica | informe:303-304 |
| 17 | D5: cuatro guardias; DEUDA.md fuera de VIVOS y dicho; motivo de la exención; hoja sin recuentos | Hecho | Ver el detalle debajo de esta tabla |
| 18 | D6: F1 = README + CLAUDE; F2 = RITUAL, CONTRATO, skills y agente | Hecho | `git show --stat a682456a` y `2ecfd473` |
| 19 | D7 | Hecho | HOJA:538, :615, :637 (R5.6, R6a.4 y R6a.6, ninguna HECHA) y :784 (el Refs, igual a la línea de DEUDA.md:79). G.5 (:891) y el Estado de A.4 sin tocar. |
| 20 | D8 | Hecho | Mismos recuentos con `git grep -c` en HEAD y en main (salvo lo de a4). Ninguna instrucción viva: DECISIONES:28/:40-42, MIRAR:108, ingerir-sesion:74, código y tests son historia o comentarios. |
| 21 | D9: solo ese fichero del diagnóstico | Sin verificar | Fuera del repo |
| 22 | PARADA solo en sus casos | Hecho | informe:195-201 |
| 23 | FASE 0 en un commit con make check | Hecho | 8a05e674 (solo el informe) |
| 24 | F1: un commit, los cinco casos que rompen, comparación con main, cifras | Hecho | Casos: test_deuda.py:120-175 (vineta-en-project-state, sin-puntero, puntero-cambiado, sin DEUDA.md, linea-que-no-es-vineta…) y test_project_state_rutas.py:46-58. Con la lógica de test_deuda en memoria sobre `main:PROJECT_STATE.md`: 84 problemas, como dice el informe:264. |
| 25 | F2 en un commit con make check | Hecho | 2ecfd473; su SELLO es el árbol de HEAD |
| 26 | Push como fix/ y CI de Linux | En curso | `git ls-remote --heads origin fix/deuda-a-su-fichero` = 2ecfd473; el resultado de la CI está pendiente (informe:488-491) |
| 27 | Revisor | En curso | Este informe |
| 28 | Las secciones del informe y los seis puntos de «Para la orden de cierre» | Hecho | informe:368-486 |
| 29 | Cada commit con tests nuevos sube el recuento | Hecho | 2416 → 2424 (6 + 2 funciones); `state check` OK |
| 30 | Fila de HOLDOUT de cada día, antes del primer make check, al final de la primera tabla, sin abrir otras filas | Parcial | La del 12-08 entra en f924b585 (21:46, antes del primer make check). La del 12-09 está en el árbol, sin estadiar. Tres filas ajenas impresas (b1). |
| 31 | Uso del plan «no medido» | Hecho | informe:430 |
| 32 | Reglas de siempre | Hecho | Sellos; ensayo en worktree; sin worktrees sueltos |
| 33 | Terminar con «Rama lista para revisión, NO cerrada.» | No hecho todavía | informe:495 dice EN CURSO; es lo que toca en este momento de la entrega |

Detalle del requisito 17 (D5):
- **test_deuda.py:88-93** vigila la sección de PS (solo el puntero, ninguna viñeta) y la forma de DEUDA.md.
- **test_project_state_rutas.py:31-43** comprueba las rutas de DEUDA.md con el mismo `_RUTA`. La función de PS (:23-28) no cambia ni una línea, y ahora exige además DEUDA.md por el puntero.
- **Los ids**: `ids_citados` recorre todo `docs/` (ids_citados.py:66-71).
- **test_documentos_vivos.py**: el comentario de :56-58 deja DEUDA.md fuera de VIVOS, y el motivo de la exención está al día en :70-71.
- Ninguna guardia queda debilitada: test_project_state.py solo gana un comentario.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | **Se incumplió la prohibición de abrir otras filas de HOLDOUT-EXPOSICIONES.** Un `grep` de la sesión imprimió las líneas 269, 291 y 292 de `main`. Está declarado, con el motivo, en la desviación 1 y en la fila del 12-08, y no tiene vuelta atrás. Lo pongo como importa y no como bloquea porque está declarado y no se puede deshacer. El informe no dice si esas filas traen fechas de días reservados: que lo juzgue el consultor. | informe:408-411; la fila del 2026-12-08 de la rama en `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`; encargo:116 |
| b2 | menor | En «Para la orden de cierre», punto 3, «las deudas que llevan fecha» se lee como «con fecha de vencimiento», y esa lectura no se declara. 23 líneas de DEUDA.md llevan una fecha, casi todas la del día en que se anotaron. La lista da 7 deudas: 6 con dueño y la del grabador con su vencimiento. | `grep -c -E "^- .*20[0-9]{2}-[0-9]{2}-[0-9]{2}" docs/state/DEUDA.md` = 23; informe:470-480; encargo:114 |
| b3 | menor | La sección del auditor anuncia «su informe, al final de esta sección», pero lo que hay es un resumen y diez puntos. De los «5 con matiz» del auditor no se puede saber cuáles son, ni comprobar que todos estén recogidos. | informe:35-36 frente a :161-182 |
| b4 | menor | Hay una tensión literal en D3. entregar-rama dice, de las líneas que la orden de cierre tendría que cambiar, «en la rama no se tocan». README, CLAUDE y DEUDA.md dicen «Se edita EN LA RAMA … o en el `chore(cierre)`», y el `chore(cierre)` es un commit de la rama. La fórmula ya se usaba así para la Next Action y en el fondo no se contradicen, pero la letra sí. | `.claude/skills/entregar-rama/SKILL.md:68`; `docs/state/README.md:37`; `docs/state/DEUDA.md:14-15` |
| b5 | menor | La fila 26 de «El encargo, punto por punto» cita «el commit de F2» sin el sha (2ecfd473). | informe:397 |

Alcance pedido. Una sesión nueva que siga CLAUDE.md (punto 2), abrir-rama (rutas) y fase-cero (paso 4, con el auditor en su punto 3) acaba viendo las deudas que tocan su rama. Una rama SIN fase 0 depende solo del punto 2 de CLAUDE.md, porque fase-cero y el auditor no se lanzan. Es lo que pide D4; no lo cuento como hallazgo.

### Lo que no pude comprobar
- **La comparación con `main` en clones de `D:`**: crear un worktree escribe. Lo sustituyo con la lógica de `test_deuda.py` cargada en memoria sobre `git show main:PROJECT_STATE.md`: 84 problemas, como dice el informe. Y sobre HEAD: 0 problemas en PS y 0 en DEUDA.md. Que en main falte DEUDA.md es inmediato.
- **Si la guardia deja pasar la línea nueva del RITUAL**, `git add docs/state/DEUDA.md   # solo si el punto 5 la cambió`. Probarlo pasando un JSON por stdin a `guardia.py` lo negó la propia guardia, y no reescribí el comando para esquivarla. La lista RITUAL de `test_guardia_claude.py` está fija dentro del test (informe:76-78) y no la cubre.
- **La CI de `main` sobre 7b407bb7 y la de `fix/deuda-a-su-fichero`**: no consulté la API. Para la segunda, el informe dice que está pendiente.
- **Lo que no deja rastro en el repo**: que solo se leyera `T1-TECHNICAL-DEBT.md` del diagnóstico (D9), que ninguna edición de `.claude/` pidiera confirmación y que el guion de la mudanza se ensayara antes en `D:/wtdeuda`.
- **El informe completo del auditor**: no está en el repo (ver b3).
- **Material**: no abrí nada. De HOLDOUT-EXPOSICIONES solo vi lo que imprimió el diff: las dos filas de la rama y, como contexto, tres filas ajenas (main:290-292; ver a1).

### Comandos ejecutados
1. `git branch --show-current && git merge-base main HEAD && git rev-parse HEAD main && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
2. Read: el encargo, `contrato.yaml`, `docs/validation/DEUDA-A-SU-FICHERO.md` (árbol), `docs/state/DEUDA.md` (:1-26), `tests/unit/test_deuda.py`, `tests/unit/test_project_state_rutas.py` (:1-30), `.claude/skills/fase-cero/SKILL.md`, `.claude/skills/cerrar-rama/SKILL.md`, `.claude/skills/abrir-rama/SKILL.md` (:64-88), `docs/runbooks/RITUAL.md` (:140-209), `docs/state/README.md` (:78-152), `docs/plan/HOJA-DE-RUTA.md` (:791-802)
3. `git diff main...HEAD -- PROJECT_STATE.md` (dos tramos con `head` y `sed`)
4. `uv run python -c '…'` con refs dinámicas: **negado por la guardia**. Lo repetí con refs literales: viñetas, sha256, tamaños y acortadas.
5. `git diff main...HEAD -- tests/`
6. `uv run python scripts/contrato_rama.py`
7. `git diff main -- docs/validation/HOLDOUT-EXPOSICIONES.md`; `git diff main...HEAD --stat -- …`; `git diff --cached --stat`
8. `uv run botsito state check`
9. pytest con `PYTHONDONTWRITEBYTECODE=1`: **negado por la guardia**. Después, `uv run pytest tests/unit/test_project_state.py tests/unit/test_project_state_rutas.py tests/unit/test_deuda.py tests/contract/test_documentos_vivos.py tests/unit/test_hoja_de_ruta.py -q -p no:cacheprovider`
10. `ls -la make-check.log && grep -n -E "SELLO|PICO DE MEMORIA|passed|failed|CONTRATO|G2" make-check.log | tail -20`
11. `git rev-parse "HEAD^{tree}"`; `git log -1 --format='%ci %h' HEAD`; `git log --format='%h %ci' main..HEAD`
12. `git diff --numstat main...HEAD`; `git diff --name-status main...HEAD`
13. Comprobación de HISTORIA con `git diff` y `python` en la misma llamada: **negada por la guardia**. Después, `uv run python -c '…'`: HISTORIA empieza por la de main y contiene el PS de main.
14. `git diff main...HEAD -- docs/state/README.md`, `-- CLAUDE.md`, `-- docs/runbooks/RITUAL.md docs/runbooks/CONTRATO-DE-RAMA.md`, `-- .claude/`, `-- docs/plan/HOJA-DE-RUTA.md`
15. Grep en RITUAL.md: `chore\(cierre\)|solo admite|HOJA-DE-RUTA.md|DEUDA`
16. `grep -n "Technical Debt" docs/plan/HOJA-DE-RUTA.md`; `grep -n -E "^### (R5\.6|…)"`; `sed -n '…' docs/plan/HOJA-DE-RUTA.md | grep -n -E "^###|Estado"`
17. `git grep -c "Technical Debt" HEAD -- tests src scripts .claude docs/runbooks docs/plan CLAUDE.md docs/state/README.md`, lo mismo en `main`, y las variantes sobre `docs/adr`, `mql5/JOURNAL.md` y `docs/HANDOFF.md`; Grep multilínea `Technical\s+Debt` en docs/adr; `git grep -n -E "Technical *$|^[> ]*Debt" HEAD -- docs/adr`
18. `grep -n -E "DOCUMENTOS_RAIZ|…" src/botsito/validation/ids_citados.py`
19. `git show main:tests/unit/test_project_state.py | grep …`; `git show main:tests/contract/test_documentos_vivos.py | grep …`; `git show main:src/botsito/cli.py | sed -n '149,157p'`
20. `sed -n` sobre `.claude/hooks/estado_sesion.py`, `tests/unit/test_revisor.py` y `tests/unit/test_push_atomico.py`
21. `grep -n "Technical Debt" docs/runbooks/ERRORES-RECURRENTES.md | cut -c1-260`
22. `uv run python -c '…'`: la decisión de Aleks, del encargo al README
23. `grep -n -i -E "due[ñn]o|…" docs/state/DEUDA.md`; `grep -c -E "^- .*20[0-9]{2}-…" docs/state/DEUDA.md` y su lista
24. `grep -n -E "^## |^### G\." docs/plan/HOJA-DE-RUTA.md`
25. `git grep -n -E "Por donde se empieza" HEAD -- …`
26. `grep -n -A3 "^## Technical Debt" PROJECT_STATE.md; grep -n "^## " PROJECT_STATE.md; …`
27. `git cat-file -s` del PS en f924b585, 8a05e674, a682456a y main, y de `HEAD:docs/state/DEUDA.md`
28. Bucle `for` con `git show --stat`: **negado por la guardia**. Después, `git show --stat --format='%h %s'` de a682456a, 2ecfd473, 8a05e674 y f924b585
29. `git tag -l "stable/F40j*"; git ls-remote --heads origin fix/deuda-a-su-fichero; git grep -n "Technical Debt" HEAD -- PROJECT_STATE.md`
30. `grep -n "Technical Debt"` en DECISIONES-DE-PROCESO, MIRAR-EL-MATERIAL, ingerir-sesion, test_regla_mes_sin_filas, contrato_rama.py, holdout.py e ingesta.py; `grep -n -o ".\{200\}Technical Debt.\{120\}" docs/runbooks/DECISIONES-DE-PROCESO.md`
31. `git worktree list; git branch --list; git stash list`
32. `uv run python -c '…'`: bytes de las viñetas de DEUDA.md (14151 y 1555)
33. `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_historia.py tests/unit/test_tree.py -q -p no:cacheprovider`
34. `uv run python -c '…'`: carga `tests/unit/test_deuda.py` y aplica `problemas_del_puntero` y `problemas_de_la_forma` a main y a HEAD
35. `printf … | uv run python .claude/hooks/guardia.py`: **negado por la guardia**; no se reintentó por otra vía
36. `grep -n -E '"matcher"|…' .claude/settings.json`; `grep -n "^# Technical Debt REESCRITA" docs/state/HISTORIA.md`; `grep -c "REESCRITA" docs/state/README.md`; `grep -n -i -E "bucle|espera a la CI" docs/state/DEUDA.md`; `sed -n '783,790p' docs/plan/HOJA-DE-RUTA.md | grep -n -o -E "v[0-9]+ a v[0-9]+"`
37. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases | wc -l`; `git diff --name-status main...HEAD -- knowledge/ data/manifests/ docs/adr/ src/ scripts/ mql5/ tools/ .claude/hooks/ .claude/settings.json | wc -l`
38. Grep de números de línea para la evidencia: README, CLAUDE.md, entregar-rama, test_documentos_vivos, test_project_state_rutas, auditor-encargo, abrir-rama y CONTRATO-DE-RAMA

## Revisión del consultor y orden de cierre (2026-12-09)

La orden de cierre de Aleks, pegada el 2026-12-09 hacia las 10:40 (reloj local), está entera en
`docs/encargos/trabajo-deuda-a-su-fichero.md`, «Orden de cierre (2026-12-09)». De ella, tal cual:

### El veredicto

Revisado 0951d537 en fix/deuda-a-su-fichero contra main 7b407bb7. La mudanza es byte a byte (83 viñetas, el mismo sha256 5836e695…f7efa en la sección de main y en DEUDA.md, medido por el consultor y por su auditor). Ninguna guardia se debilita: test_project_state.py solo gana un comentario, la exención de test_documentos_vivos.py cambia de motivo y no de alcance, y test_deuda.py y test_project_state_rutas.py son altas con sus casos rotos a propósito. RITUAL, cerrar-rama, entregar-rama, README y CLAUDE.md dicen lo mismo sobre dónde y cuándo se edita la deuda. La rama se cierra.

### Los hallazgos del consultor

- C1 · importa · error del consultor; el revisor no lo vio. D3 del encargo nombraba RITUAL, cerrar-rama y entregar-rama en bloque, sin enumerar los pasajes que dicen qué admite el chore(cierre); los encontró el auditor del encargo en la fase 0 (informe, «El encargo frente al repo», punto 4, y desviación 3). Lección para el consultor: cuando un encargo cambia una regla del cierre, se buscan con grep TODAS las listas de «qué admite el commit» en RITUAL y en cerrar-rama antes de escribir la decisión.
- C2 · menor · error del consultor; el revisor no lo vio. D1 decía que la exención de «## Technical Debt» «no cambia» y D5 pedía cambiar su motivo (desviación 4). Bien resuelto: sigue la exención, cambia el texto.
- C3 · importa · de la sesión; el revisor lo vio (a1, b1). Dos veces se imprimieron filas ajenas de HOLDOUT-EXPOSICIONES.md: un grep de la sesión (líneas 269, 291 y 292 de main) y un git diff sin -U0 dado al revisor (290 a 292). Juicio del consultor: NO queman. Son filas del día de ramas del 6 al 8 de diciembre (trabajo/preparacion-julio-2024, trabajo/grabador-sin-bucle dos veces y la apertura de trabajo/puerta-antes-de-f26), identificadas con git blame por su commit, sin leer su texto. Las dos filas de la rama se quedan como están, con «No».
- C4 · menor · de la sesión. Los ocho menores del revisor se corrigieron en 0951d537 sin segunda pasada. Aceptado: el consultor leyó ese diff. Dos son de redacción y el de entregar-rama quita una contradicción con RITUAL (b4) sin crear regla nueva.
- C5 · menor · guardia; el revisor no lo vio. El hook de arranque leyó el título «¿PARADA?» como una PARADA sin respuesta. Va a la rama de guardias.
- C6 · importa · error del consultor, fuera de la rama. En el diagnóstico sin rama del 2026-12-09, dos listas de lectura del consultor incluían knowledge/cases/meses_reservados.yaml (su campo motivo lleva fechas de meses reservados) y knowledge/spec/ambiguedades.yaml (la pregunta de A-56). Lección para el consultor: de esos dos ficheros se dan claves y tramos, nunca el fichero entero, y nunca un grep con contexto.
- Informe que se contradice: la fase 0 y la desviación 3 no listan los mismos pasajes de D3 (paso 3 frente a paso 5 de cerrar-rama; entregar-rama solo en una). No se corrige ahora; queda dicho aquí.
- Recuento de la 0.0 para la serie: 12 afirmaciones, 0 FALSAS, 3 con MATIZ.

### Las decisiones del consultor

1. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
2. Hoja de ruta: entra G.10 tal como la propones en «Para la orden de cierre», 2, justo después de G.9, con su «Estado: HECHA». Nada más de la hoja. En este cierre, Edit de docs/plan/HOJA-DE-RUTA.md por esta orden, aunque Herramientas de cerrar-rama no lo nombre.
3. Deuda (primer uso de la regla nueva): entran TRES líneas al final de docs/state/DEUDA.md, exactamente estas y en este orden:
   - Restos de la mudanza de la deuda (DEUDA-A-SU-FICHERO.md, «Las menciones que no se persiguen», «Lo que no se pudo medir o decidir» y «Para la orden de cierre» 6): Herramientas y Artefacto de la skill cerrar-rama no nombran la hoja de ruta; docs/state/README.md no recoge el encabezado «Technical Debt REESCRITA» que HISTORIA ya usa; siguen las remisiones viejas a «PROJECT_STATE.md, Technical Debt» que el informe lista; y el agente auditor-encargo toma el orden de «la entrada F de la Next Action», que hoy trata de otra cosa. Dueño: la próxima rama de guardias.
   - Ni la skill entregar-rama ni el agente revisor llevan escrito el comando para ver las filas propias de HOLDOUT-EXPOSICIONES (git diff -U0, o el número de línea), y en trabajo/deuda-a-su-fichero se imprimieron filas ajenas dos veces (DEUDA-A-SU-FICHERO.md, desviaciones 1 y 7). Dueño: la próxima rama de guardias.
   - La pregunta de A-56 en knowledge/spec/ambiguedades.yaml lleva, según el diagnóstico sin rama del 2026-12-09 (terreno 7), un agregado por mes sobre un rango que incluye un mes con días reservados; el consultor no lo ha leído ni comprobado, y lo ve cualquiera que lea la spec. Falta saber de dónde sale, si su rama lo declaró y si tiene que salir del texto (docs/runbooks/AMBIGUEDADES.md). Dueño: la próxima rama que toque ambiguedades.yaml, por encargo del consultor.

   Ninguna deuda sale.
4. La clase «Technical Debt REESCRITA» sigue siendo una excepción declarada, no una regla, hasta la rama de guardias.
5. A.4 (el rango de vídeos de la copia de seguridad) no se toca: depende de un dato que solo tiene Aleks, y el consultor se lo pregunta.
6. Las tres filas de HOLDOUT de la rama (8 y 9 de diciembre y la del diagnóstico) se quedan con «No».

Las tres líneas de la decisión 3 entran en `docs/state/DEUDA.md` en el `chore(cierre)`, no en este
commit.

### Lo que dio el blame de la pregunta de A-56 (PASO 1, punto 2)

Sin imprimir el contenido de las líneas:

- `git blame -s -L 1966,1973 main -- knowledge/spec/ambiguedades.yaml | cut -c1-9 | sort -u` da un
  solo sha: `10a392238`.
- `git log -1 --format='%h %ad %s' --date=short 10a392238` da `10a39223 2026-10-11 feat(spec):
  ADR-0073: A-18 y A-33 RESUELTAS por el testimonio (S-3, S-12), A-56 abierta y ADR-0040 enmendado`.
- La rama, medida con `git log --merges --ancestry-path --format='%h %ad %s' --date=short
  10a39223..main | tail -1` (el primer merge que lo lleva a `main`) y `git tag --points-at cbe8e096`:
  el merge cbe8e096 del 2026-10-11, «merge: la sesion 4 entra en la spec: siete ambiguedades
  RESUELTAS, ADR-0073 (A-56) y ADR-0074 (R1.1, parte de spec)», con el tag
  `stable/F37m-activar-sesion-04`; es decir, `trabajo/activar-sesion-04`.

Las ocho líneas las escribió, pues, un solo commit de `trabajo/activar-sesion-04`. Si aquella rama
declaró el agregado, y de dónde sale, queda para la rama que pague la deuda (decisión 3, tercera
línea): esta no lo abre.

### La fila del diagnóstico

Nueva en `docs/validation/HOLDOUT-EXPOSICIONES.md`, al final de su primera tabla, con la fecha de
hoy y el nombre de la rama. Su única fuente es la sección «Exposición, por partes» de
`C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-09\RESUMEN.md`; no se abrió ninguno de los
ficheros que nombra. No copia ninguna fecha ni cifra del material, y lleva el juicio del consultor y
«No» en la columna de quema. La sesión leyó solo esa sección (líneas 18 a 67 del resumen, hacia las
10:42), que nombra ficheros y describe su contenido sin copiar fechas ni cifras; y lo dice en la
misma fila.

Dispensa de la orden (PASO 1, punto 5), con sus palabras: «no hace falta otro push a fix/, porque
desde aquí solo cambian documentos y una línea de DEUDA.md que el consultor ya pasó por los dos
tests; la CI de main tras el push atómico es la puerta».

## Estado

Rama lista para revisión, NO cerrada. Revisada por el consultor; orden de cierre recibida el 2026-12-09. Fase 0 (8a05e674), F1 (a682456a) y F2 (2ecfd473) hechas;
la CI de Linux de F2, con solo el fallo aceptado; el revisor, sin nada que bloquee, y sus hallazgos
arreglados o declarados en el último commit. El cierre espera la orden de Aleks.
