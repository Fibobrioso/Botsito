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
debilitarlo; o una mudanza que no pueda hacerse byte a byte. No se da ninguno (abajo, «¿PARADA?»),
así que la rama sigue con F1.

Lo medido aquí es `main` en 7b407bb7 más la apertura (que solo cambia la cabecera de
`PROJECT_STATE.md`, el Archivo 104 de HISTORIA, el encargo, el contrato, este informe y la fila
del día). El subagente `auditor-encargo` contrastó el encargo en paralelo; su informe, al final de
esta sección, y lo que añade, en cada punto.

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

Fuera del ámbito (contadas, no se tocan): `docs/adr/` 14 menciones en 11 ADR (protegidos),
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

### ¿PARADA?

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
  la cambió`, que la guardia deja pasar: la sesión estadió así DEUDA.md en F1); su puerta de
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
`docs/plan/MASTER_PLAN.html` 1. Fuera del ámbito: `docs/adr/` 14 en 11 ADR, `mql5/JOURNAL.md` 1 y
`docs/HANDOFF.md` 5. Ninguna es una instrucción viva (0.2), así que el contrato no se amplió por D8.
Las que quedan en los ficheros que esta rama edita son el nombre de la sección o de los encabezados
de HISTORIA (`# Technical Debt PAGADA`, …), que siguen siendo esos.

No hay tests nuevos en F2: el recuento sigue en 2424.

## Estado

EN CURSO: fase 0, F1 y F2 hechas; sigue la entrega (CI de Linux por `fix/deuda-a-su-fichero`, el
revisor y el informe final).
