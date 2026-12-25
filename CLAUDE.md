# Reglas de la casa

Lo que toda sesion tiene que saber antes de tocar nada. Cada regla de aqui esta comprobada contra el
repositorio (la primera version, el 2026-09-17 en `trabajo/reglas-de-la-casa`); si alguna deja de
ser cierta, se corrige aqui en el mismo commit que la rompe. Cada regla dice primero QUE SE HACE y
despues la guarda; lo que ya hace cumplir un test, un hook o el contrato va en una linea que nombra
esa guardia, y lo que solo se usa en algunas tareas vive en `docs/runbooks/` con su puntero
(revision del 2026-10-01, `trabajo/dieta-y-skills`).

## Por donde se empieza

Lo primero, antes de leer nada: `docs/runbooks/LECTURA.md`, lo que no se abre aunque la guardia lo
deje y como se mira sin abrir (vale para la sesion, para todo subagente que lance y para los
diagnosticos sin rama; D4 de `trabajo/textos-de-infraestructura`). Despues, en este orden:

1. `PROJECT_STATE.md`: el presente, y manda sobre cualquier otro documento. La historia vive en
   `docs/state/HISTORIA.md`: se lee solo si la tarea la necesita.
2. `docs/state/DEUDA.md`: la deuda tecnica abierta, una linea por deuda (desde el 2026-12-08; antes
   era una seccion de `PROJECT_STATE.md`, que hoy solo apunta aqui). No se lee entera al empezar:
   antes de tocar una pieza -un fichero, un comando, una regla- se buscan ahi las deudas que la
   nombran, y la fase 0 las lista (skill `fase-cero`).
3. `docs/plan/features/<Current Feature>.md`, si hay funcionalidad abierta.
4. `docs/HANDOFF.md`: un archivo congelado de las primeras semanas (hasta el 2026-09-21), que ya no
   se actualiza; se lee solo si la tarea necesita ese contexto, y si contradice a
   `PROJECT_STATE.md`, manda `PROJECT_STATE.md`.
5. `make check > make-check.log 2>&1`.

Si `Current Feature` esta en WAITING_FOR_USER_VALIDATION, se pregunta antes de avanzar.

Las tareas repetidas tienen skill en `.claude/skills/`, en el orden de una rama (lista completa
desde `trabajo/entorno-code`):
- `abrir-rama`: al abrirla; comprueba la base entera (main, origin, el tag, la CI, ninguna otra
  rama) y escribe encargo, contrato y Archivo de `PROJECT_STATE.md`.
- `fase-cero`: si el encargo pide FASE 0, un inventario o una PARADA; y al llegar la respuesta del
  consultor, que se copia tal cual y se aplica punto por punto.
- `activar-sesion`: para llevar a la spec y al motor las respuestas del trader ya extraidas.
- `comparar-con-main`: para una regresion contra `main` o probar un test con el codigo de `main`,
  en clones desechables.
- `entregar-rama`: al terminar, hasta «Rama lista para revisión, NO cerrada».
- `cerrar-rama`: solo con orden de cierre de Aleks.

Aparte:
- `ingerir-sesion`: una sesion grabada con el trader, hasta su extraccion.
- `retomar-rama`: tras una sesion nueva o una conversacion compactada (el hook de arranque
  `.claude/hooks/estado_sesion.py` ya ensena la rama, el contrato y si se espera al consultor).

Y dos agentes de solo lectura en `.claude/agents/`:
- `auditor-encargo`: al empezar la fase 0, contrasta el encargo con el repo.
- `revisor`: antes de declarar la rama lista.

## Se trabaja en una rama: main no se toca

Se trabaja en una rama (`feature/F##-nombre` o `trabajo/<nombre>`), que se abre con la skill
`abrir-rama`. **Los commits en las ramas `trabajo/*` los hace Claude Code. El cierre en `main`
-merge, tag, `PROJECT_STATE`, push atomico, verificacion de la CI y borrado de la rama- lo ejecuta
Claude Code SOLO ante una ORDEN DE CIERRE EXPLICITA de Aleks, dada tras la revision del consultor;
una tarea autonoma o nocturna NUNCA cierra**: deja la rama con sus commits sellados y espera la
orden (regla del 2026-09-26; skill `cerrar-rama`, que sigue `docs/runbooks/RITUAL.md` con todas sus
puertas).
- Guardias: el hook `pre-commit` rechaza un commit directo en `main` salvo con `BOTSITO_ALLOW_MAIN=1`,
  que solo usa el ritual; el push a `main` pide confirmacion (regla `ask` de `.claude/settings.json`).

**El orden de un commit es siempre el mismo: estadiar lo que se va a commitear →
`make check > make-check.log 2>&1` → leer el log (exit 0, ningun `failed` y la linea `SELLO`) →
commit.** Si quedan cambios sin estadiar o ficheros sin seguir, `make check` lo avisa y no sella.
**Ningún commit sin el sello de `make check`, y NUNCA `--no-verify`**, ni en `git commit` ni en
`git merge`: si el hook rechaza, se vuelve a `make check`.
- Guardias: `make check` en verde sella el hash del arbol ESTADIADO y los hooks `pre-commit` y
  `pre-merge-commit` rechazan cualquier otro (`trabajo/blindaje`, `RITUAL.md` correccion 7); la
  guardia de Claude Code y `.claude/settings.json` bloquean `--no-verify` y `core.hooksPath`.
- El trabajo entra por commits y merges, que pasan por los hooks: `cherry-pick` y `rebase` no pasan
  por `pre-commit`: no se usan para meter trabajo (la guardia los bloquea).

**Ensayos aislados, y nada escribe mientras corre `make check`** (regla del 2026-09-28,
`docs/validation/BLINDAR-MAKE-CHECK.md`):
1. Un script que escribe archivos se ensaya en un clon desechable creado con `git worktree add` en
   un directorio temporal, no con copias sueltas de ficheros.
2. La raiz de un instalador, o de cualquier script que escriba, sale de un argumento o de una
   variable de entorno. Una sustitucion con `sed` no sirve: sobre una ruta de Windows, con sus
   barras invertidas, `sed` no casa y no avisa, y el script escribe en el repositorio real.
3. Mientras corre `make check`, lo que haya que escribir en el repositorio espera. Guardia: `make
   check` toma una huella del arbol al empezar y otra al sellar; si difieren sale en rojo, nombra
   los ficheros y no sella.

## Regimenes de cambio

- `knowledge/evidence/` → INMUTABLE tras commit. Una correccion es un item nuevo que supersede, con
  `botsito evidence new --supersede <id>` y el MISMO tema que el item que corrige (lo exige la
  guardia). La via de propuesta (`evidence propose --check` + `accept`) no admite `supersede`: por
  ahi no se puede corregir (deuda anotada el 2026-09-17). Guardia: el hook `pre-commit`.
- `knowledge/feedback/` → SOLO ANADIR: un registro nuevo, nunca se edita uno. Guardia: el hook.
- `knowledge/corpus/libros.yaml` → SOLO ANADIR (ADR-0039). El sha fija los bytes, asi que el formato
  y el huso con que se lee un libro no pueden cambiar nunca: una entrada commiteada no se edita ni se
  borra. Y ningun libro se lee sin su entrada. Guardia: `knowledge validate` contra el historial (el
  hook no, porque solo sabe de inmutabilidad fichero a fichero).
- `knowledge/spec/`, `knowledge/cases/` → versionados; cada cambio de valor cita su fuente (el
  trailer `Fuente:`, abajo).
- `docs/validation/` → un informe CERRADO en `main` se corrige con un RECUADRO DE CORRECCION al
  principio (o junto al pasaje que corrige), con fecha y rama, y el cuerpo queda intacto (practica de
  `F14A-INGESTA.md` y ADR-0037 §7, escrita como regla el 2026-09-22). Nada lo comprueba
  mecanicamente todavia (es deuda abierta, en `docs/state/DEUDA.md`).
- `PROJECT_STATE.md` → solo el PRESENTE: lo que deja de ser verdad se SUSTITUYE, sin
  «Lo anterior:», porque lo de antes ya esta archivado (regla del 2026-10-01, `trabajo/dieta-y-skills`;
  el cierre lo edita asi, `RITUAL.md`). Guardia: `tests/unit/test_project_state.py` (sus secciones y
  un tope de 25.000 bytes). Su seccion «Technical Debt» lleva solo la linea que apunta a
  `docs/state/DEUDA.md` (desde el 2026-12-08; guardia: `tests/unit/test_deuda.py`).
- `docs/state/DEUDA.md` → solo la deuda ABIERTA, una linea por deuda que apunta a su informe: una
  nueva entra con su linea; una pagada, repetida, sustituida o que no es deuda SALE a
  `docs/state/HISTORIA.md` con las condiciones (a) a (d) de `docs/state/README.md`. Se edita en la
  rama -en el commit que paga o anota la deuda, o en el `chore(cierre)`-, NUNCA en el commit de
  estado de `main` (`state check`, regla 5), y no se archiva con el Archivo N (el fichero propio, decision
  de Aleks del 2026-12-08; este regimen, del encargo de `trabajo/deuda-a-su-fichero`). Guardias: `tests/unit/test_deuda.py` (su forma y
  el puntero de `PROJECT_STATE.md`) y `tests/unit/test_project_state_rutas.py` (las rutas que cita).
- `docs/state/HISTORIA.md` → SOLO SE AMPLIA: al abrir cada rama se anade al final, como `# Archivo N`,
  el `PROJECT_STATE.md` de `main` entero (`docs/state/README.md`). Guardia:
  `tests/unit/test_historia.py` contra el historial.
- `data/manifests/`, `knowledge/corpus/transcripciones/`, `knowledge/corpus/fotogramas/` → INMUTABLES
  tras commit. Guardia: el hook.
- `src/botsito/domain/` → sin IO, sin reloj, sin MetaTrader. Guardia: import-linter.

## El trailer `Fuente:`

Todo commit que toque `knowledge/spec/` o `knowledge/cases/` lleva en el CUERPO del mensaje (en el
asunto no cuenta) un trailer `Fuente:` con ids que EXISTAN: `ev-*`, `fb-*` o `ADR-NNNN`. Un sha de
commit no es un id valido. Guardia: `comun/historial.py` (`DIRECTORIOS_CON_FUENTE`).

## Al anadir un sitio con `cita` propia, las TRES guardias

Un sitio nuevo que lleve `cita` amplia, EN EL MISMO COMMIT, las tres de `src/botsito/spec/modelo.py`:
`comprobar_contra`, `comprobar_literales` y `comprobar_citas_revocadas`. Ha nacido corta cuatro
veces, y nada lo comprueba.

## Las cifras van en el registro de parametros

Si un valor puede cambiar, es un parametro del registro (ADR-0002: una sola puerta, tipos no
intercambiables, lectura estricta), y la forma ejecutable nombra el parametro sin llevar el numero
dentro. Guardia: `tests/contract/test_no_business_literals.py`.

## Que se puede mirar y que no: son TRES cosas distintas, no una

`corpus/` y casi todo `data/` estan fuera de git (`.gitignore`: `/corpus/`, `/data/*` salvo
`/data/manifests/`), asi que viven en la maquina.

**1. SE LEEN, y conviene leerlos: `data/fotogramas/**` y `data/transcripciones/**`.** No son holdout,
y se regeneran desde el corpus. Son la fuente primaria de lo que el trader hace EN PANTALLA, y la via
es `botsito corpus frames show --video <v> --t h:mm:ss [--n N]`. **Un fotograma se abre por un
instante LOCALIZADO antes** -por la transcripcion, por un item que ya lo cite, o por una marca de
tiempo registrada-, nunca por muestreo (ADR-0038): no se puede saber que hay en un PNG antes de
abrirlo, y una clase entera de imagenes -las capturas de Analytics- esta prohibida. Si uno trae un
AGREGADO, se declara el MISMO DIA con sus cifras listadas y ninguna se usa (ADR-0021 §2). **Antes de
abrir fotogramas, leer transcripciones o comparar el video con las velas: `docs/runbooks/MIRAR-EL-MATERIAL.md`**
(como se abre un fotograma, donde esta el texto de cada transcripcion, y que el reloj de los graficos
de FX Replay es Europe/Madrid CON cambio de hora -no el «UTC+2 fijo» que se leyo hasta el 2026-10-06
en el reloj del pie, que va con el replay; ADR-0069-: antes de comparar dos fuentes se fija el huso
de las dos, medido).

**2. LAS VELAS DE `data/` SE LEEN para recalcular ventanas, y eso NO es abrir un holdout** (ADR-0021
§1). `kit build` y `kit check` se ejecutan con `data/` presente y declaran en su salida, por RECUENTO y
no por fechas, los dias reservados cuyas velas leen (ADR-0033). Ninguna etiqueta y ningun precio.

**3. PROHIBIDO sin pasar por la puerta de ADR-0033** (`botsito.cases.holdout`, que exige `PREREGISTRO.md`
relleno y autorizacion commiteada por particion, atada por `preregistro_blob`). **El criterio no es
el TIPO DE FICHERO: es la GRANULARIDAD DEL DATO** (ADR-0037):
- `knowledge/cases/holdout/**` (particiones 1, 2 y 3);
- el **detalle por operacion** de los xlsx del corpus **DE LOS DIAS QUE ESTEN EN UNA PARTICION
  RESERVADA** -hora, direccion, entrada, stop, objetivo-. El dia manda, no el fichero: las filas de
  un dia `dev` del MISMO libro se leen sin puerta (ADR-0021 §1; ADR-0025 §4 para mayo);
- **todo AGREGADO sobre un rango que incluya un dia reservado** -totales del mes, un calendario de
  PnL, un recuento por columna del fichero entero, la lista de fechas presentes en el libro- y esto
  **no lo abre ninguna autorizacion**, porque un agregado no se trocea por dia: mirarlo ES leer una
  cifra que contiene los reservados. Vale aunque viva en el mismo fichero que las filas que si se
  pueden leer;
- las **capturas de Analytics** de FX Replay, EN BLOQUE y de cualquier mes: no se pueden trocear
  por dia.

**Material de DESARROLLO, que no es holdout y se abre sin puerta:** enero, abril, julio y agosto de
2026 (`HOLDOUT-EXPOSICIONES.md`; julio desde `trabajo/entrada-julio`, decision del consultor del
2026-10-12). Que no tienen ni un dia en ninguna particion se COMPRUEBA antes de abrir con
`casos_reservados(repo)`, no se supone, y se declara igual el mismo dia. Sus imagenes no se abren.
Además, por ADR-0100, los meses de 2024 del backtest con costes del trader son de construcción para
la premisa: no van a meses_reservados.yaml ni son `construccion` de criterio_fidelidad.yaml, y se
leen solo desde sus ramas de entrada (ADR-0100 §2, recuadro del 2026-11-28: la de enero de 2024,
sin medidas, y la de julio de 2024, con las de los dos meses; y recuadro del 2026-11-29: y la del
vídeo de enero de 2024, sin medidas; y recuadro del 2026-11-30: y la de la voz de enero de 2024,
que solo localiza y comprueba). Desde ADR-0102, la rama de julio de 2024 en EURUSD no se hace;
los meses de 2024 del backtest en NAS100 (julio, abril, agosto y enero, que se piden siempre:
ADR-0103) son de construcción solo para la premisa y se leen solo desde su rama de entrada. Sus
carpetas llevan NAS100 en el nombre, y la guardia los abre mes a mes con `MESES_LEGIBLES_NAS100`
(ADR-0100 §2, recuadro del 2026-12-22).

**Lo minimo para fijar el universo SI se lee, y no es abrir.** De un backtest del trader se puede
leer QUE DIAS CUBRE EL MATERIAL -la columna de fechas- porque eso no es leer una etiqueta ni medir
una cifra del bot (ADR-0021 §1), y sin universo no hay sorteo. Vale para CUALQUIER backtest, no solo el de septiembre: febrero
o marzo vienen detras. Con tres ataduras (ADR-0072, que fija tambien los tres papeles: Aleks, el
consultor -Claude en el chat- y la sesion):

- **QUIEN:** Aleks. Ni el consultor ni la sesion, que son agentes; el consultor recibe de Aleks solo
  la lista de fechas, nunca el fichero.
- **CUANDO:** una sola vez, ANTES del sorteo. Nunca despues.
- **QUE:** solo la columna de fechas. Ni resultados, ni PnL, ni una fila de operaciones.

**Marzo de 2026 esta RECIBIDO y SIN ABRIR** (`docs/validation/REGISTRO-MARZO.md`, decision del
consultor del 2026-09-30): entra por el camino de fidelidad como mes reservado, en el orden de
`docs/runbooks/ENTRADA-MARZO.md`. A-42 esta RESUELTA (ADR-0069) y `cases/` cuenta la ventana de cada
caso por la rejilla H4 desde `trabajo/cases-rejilla` (CASES-REJILLA.md), asi que la PARADA B0 ya no
lo detiene; no se sortea ni se ingiere hasta cumplir lo que queda antes del paso b: del paso 0,
marzo en `vistos.yaml` (REGISTRO-MARZO.md §2), y el paso a. La confirmacion escrita del trader
llego el 2026-10-25 (SESION-05-EXTRACCION.md §3.5; hoja de ruta, A.3).
Lo unico que se lee antes es la columna de fechas, UNA vez y antes del sorteo, y **la lee Aleks**
(ADR-0072; para marzo, ADR-0046 §6a, excepcion acotada a ADR-0039 §1); sus 7 imagenes no se abren. Guardia: la de Claude
Code bloquea su carpeta `Backtest marzo 2026`.

**Toda exposicion se declara en `docs/validation/HOLDOUT-EXPOSICIONES.md` el mismo dia, siempre**
(ADR-0021 §4).
- Guardia: en una rama `trabajo/*`, `make check` no sella si el fichero ESTADIADO no tiene una fila
  de su tabla con la fecha de hoy (reloj local) que nombre la rama (la fila del dia en
  `scripts/contrato_rama.py`, desde `trabajo/guardias-holdout`); en `main`, `fix/` y `feature/` no
  actua.

**Una prohibicion escrita aqui que no salga de un ADR se revisa contra el ADR antes de aplicarla**:
tres veces este fichero fue mas estricto que ADR-0021 sin que ningun ADR lo dijera y bloqueo un paso
que el proceso exige. Si se aparta del ADR, o se corrige aqui o se cambia el ADR, pero no se deja el
desacuerdo por escrito (historia de las tres, en `docs/runbooks/MIRAR-EL-MATERIAL.md`). Si ese ADR
esta en la lista de `docs/runbooks/LECTURA.md` y el encargo no levanta el veto nombrandolo y
diciendo que seccion se lee, no se abre: se anota «sin contrastar: ADR vetado por LECTURA.md» y
lo decide el consultor (`docs/runbooks/LECTURA.md`, «Quién manda»).
- Guardia: la de Claude Code bloquea leer el contenido de lo del punto 3 (abajo). La barrera sigue
  siendo el codigo: `casos_reservados` y la puerta de ADR-0033.

## Ambiguedades

**Antes de abrir, editar o cerrar una ambiguedad de `knowledge/spec/ambiguedades.yaml`, se lee
`docs/runbooks/AMBIGUEDADES.md`**: abrirla toca dos sitios, cerrarla cinco (y hay dos formas,
ADR-0022); una RESUELTA se REABRE con un registro `REOPEN` y una DECIDIDA solo con otro ADR; una
`medicion` puede citar una fuente documental en vez de evidencia; y tocar su texto obliga a
`botsito spec docs --escribir` en el MISMO commit, igual que
`parametros.yaml`, `strategy_spec.yaml` y `glossary.yaml`. Guardias: `tests/unit/test_kit.py` (la
tabla de `PROJECT_STATE.md` son exactamente las abiertas),
`tests/contract/test_spec_docs_generados.py`, `tests/unit/test_hoja_preguntas.py` (la hoja de
preguntas no lleva una cerrada) y `tests/unit/test_reabrir_y_fuente_documental.py` (REOPEN y
fuentes documentales).

`knowledge/spec/ambiguedades.yaml` esta en la lista de `docs/runbooks/LECTURA.md`, por la deuda
abierta de `docs/state/DEUDA.md` que nombra ese fichero: una rama de ambiguedades o de activacion
de una sesion lo abre solo si su encargo levanta ese veto nombrandolo (`LECTURA.md`, «Quién manda»).

## Como se trabaja

- Antes de escribir codigo, revision de diseno; se contesta MIDIENDO, no razonando.
- **Y lo mismo vale para los briefs: toda afirmacion del consultor sobre como se comporta un
  mecanismo se mide antes de escribirla en ningun documento; si la medida la contradice, gana la
  medida y se dice con su nombre.** Es la regla de arriba aplicada a los briefs, y cubre el sub-caso
  del patron 5 que mas ha costado; el patron 5 entero sigue sin deteccion mecanica
  (`docs/runbooks/ERRORES-RECURRENTES.md`, «Los cinco patrones de defecto»).
- Un informe por rama en `docs/validation/`, con su estado al final.
- Nada afirma mas de lo que su cita sostiene.
- **Al abrir una rama** (skill `abrir-rama`): el prompt que la origina se copia tal cual en
  `docs/encargos/<rama con - en lugar de />.md`, se escribe su `contrato.yaml`
  (`docs/runbooks/CONTRATO-DE-RAMA.md`) y se archiva en `docs/state/HISTORIA.md` el
  `PROJECT_STATE.md` de `main`. Guardia: `make check` comprueba el contrato.
- Antes de declarar una rama lista para revisión: guarda el encargo en docs/encargos/, pasa el revisor y pega su informe al final del informe de la rama.
  El revisor es el subagente `revisor` (`.claude/agents/revisor.md`); lo que encuentra el y lo que
  encuentra despues el consultor se apunta en `docs/runbooks/ERRORES-RECURRENTES.md`, que tambien
  recoge los errores que ya se conocen, con su senal y que hacer.

## Trampas medidas

- **Los regex se escriben con Write, nunca dentro de un heredoc con delimitador sin comillas.** En Git
  Bash, `cat > f <<EOF` convierte `\b` en BACKSPACE (0x08) antes de que Python lo vea; con `<<'EOF'`
  se conserva, pero lo seguro es Write, y lo mismo para Python con comillas y sangrado complicado:
  script a la carpeta de trabajo y ejecutarlo. Guardia: la de Claude Code bloquea el heredoc sin
  comillas con `\`.
- **Un texto que contenga literalmente la opcion `--crudo` o `crudo=True` (un encargo, un informe,
  un mensaje de commit) se escribe con Write o Edit, nunca con un heredoc ni con `-m`**: la guardia
  bloquea cualquier comando de Bash o PowerShell que los lleve. El mensaje de commit va a un fichero
  escrito con Write, y `git commit -F <fichero>`. Guardia: la de Claude Code
  (`.claude/hooks/guardia.py`, `exigir_sin_crudo`).
- **`make check` con la salida a un FICHERO, nunca a `/dev/null`:** `lint-imports` falla al escribir
  ahi y `make` sale con 2 aunque todo este verde. Guardia: la de Claude Code bloquea `make check` sin
  fichero de salida.
- **Delante de una ejecucion, en el mismo comando, solo va preparacion; y detras, en su misma
  tuberia, solo filtros.** Son ejecuciones, para la guardia, entre otras, un guion, codigo en
  linea, un heredoc, `make`, `pytest`, `botsito` o lo que lanza `find -exec` o un alias de git (su
  cabecera), y tambien `date`; la lista no es cerrada (un bucle `for` que fija una variable fuera
  de `NOMBRES_DE_ENTORNO` se niega, y un subcomando de git fuera de la lista cerrada de la guardia
  se niega aunque solo lea: `git check-attr`, solo o detras de `git status`), y no todo `uv run`
  lo es (`git add` seguido de `uv run ruff check` paso). Delante caben solo `cd` con un argumento
  (no `-`), asignaciones con valor literal, `export NOMBRE=valor` literal y
  `set -e`/`-u`/`-o pipefail`, sin ninguna redireccion; y una asignacion cuyo nombre no esta en
  `NOMBRES_DE_ENTORNO` se niega igual (`PYTHONUTF8=1` pasa, `A=1` no). Detras, en la misma
  tuberia, `head`, `tail`, `grep`, `wc`, `sort`, `uniq` o `cut` sin redirigir (`| tee` se niega).
  Por eso `git add` seguido de `uv run botsito state check` o de `make check`, o `wc` seguido de
  `date`, se niegan, y cada uno va en su llamada. Detras de una ejecucion, fuera de la tuberia,
  puede ir lo que no ejecuta (`uv run botsito state check` seguido de `git add` paso), pero no otra
  ejecucion: esa la tiene a ella delante (`uv run botsito state check`, `git add` y `make check`
  encadenados se niegan por el `make check`). `git status`, `git log` y `wc -c` encadenados pasan.
  En PowerShell, ninguna ejecucion. Guardia: la de Claude Code (cabecera de
  `.claude/hooks/guardia.py`, familia 3; `_es_preparacion` y `_exigir_lo_de_antes`), medida el
  2026-12-09 (`docs/validation/CIERRE-ESCRITO.md`, «Negativas de la guardia»).
- El `## Estado` de un ADR empieza por `ACTIVE` o `SUPERSEDED`, sin punto: se lee con `split()[0]`.
  Guardia: `tests/unit/test_adr.py`.
- **Si una ejecucion larga en segundo plano muere con «system running low on memory», no es un fallo
  de la suite**: es el recorte de procesos en segundo plano de Claude Code. No se relanza sin
  permiso; se evita arrancando Claude Code con `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1`
  (`docs/runbooks/ERRORES-RECURRENTES.md`). El pico de cada `make check` sale en la ultima linea del
  log, `PICO DE MEMORIA`.

## Las guardias de Claude Code (`.claude/`)

Un hook `PreToolUse` (`.claude/hooks/guardia.py`, desde el 2026-10-01,
`docs/validation/GUARDIAS-CLAUDE.md`) mira cada Read, Grep, Glob, Bash y PowerShell. **Bloquea leer
el CONTENIDO del material protegido** del punto 3 -el holdout, los libros de meses con dias
reservados o sin sortear, las imagenes del material adicional, las hojas de las sesiones, las crudas
de las sesiones en cuarentena (v7 en adelante) y lo que nombre un caso reservado- y deja contarlo,
medirlo y hashearlo por la CLI; los nombres de dentro de `knowledge/cases/holdout/{1,2,3}` se
cuentan, no se listan (ADR-0088, desde `trabajo/guardia-g1`); y bloquea las operaciones prohibidas
que su cabecera enumera (`--no-verify`,
`push --force`, borrar tags o una rama remota que no sea `trabajo/`, `feature/` o `fix/`, ...).
**Los conectores (Google Drive, Gmail y toda herramienta `mcp__`) estan cerrados en esta carpeta, no
se abren para un encargo, y lo que haga falta de una cuenta de Aleks lo baja el** (decision de Aleks
del 2026-12-24). Guardia: `.claude/settings.json` y `tests/unit/test_conectores.py`.
- Guardia: las clases protegidas se deciden por TODAS las formas de la ruta -la textual (sin
  resolver enlaces) y la canonica, relativas a la raiz- y, fuera del repo, tambien por su
  ESTRUCTURA: una copia o un clon con `estrategia del trader/material adicional de su operativa/`,
  `estrategia del trader/sesiones/`, `knowledge/cases/holdout/{1,2,3}/`, la transcripcion de un
  video en cuarentena o con tramos no citables, `knowledge/cases/`, `data/visor/`,
  `knowledge/feedback/` o una ruta de la lista con ocultos se decide como dentro; la carpeta
  `Backtest <mes>` de un mes no legible, como objetivo de Read o Grep, como su contenido (Glob,
  `ls` y `Get-ChildItem` la listan: ADR-0021 §1); y una carpeta de fuera de mas de 20.000 entradas
  no se recorre: se niega, por el plazo de 30 s del hook (`trabajo/guardia-enlaces`,
  `tests/unit/test_guardia_enlaces.py`).

Lo que cuenta para la sesion:
- **La CLI ensena el corpus filtrado.** `kb find`, `kb at`, `corpus transcript show`,
  `corpus frames show` y `evidence propose` ocultan por defecto las sesiones en cuarentena, los
  tramos no citables y el material reservado o sin sortear, y dicen cuantos segmentos ocultaron
  (`src/botsito/corpus/cuarentena.py`, la UNICA fuente). La opcion que lo ensena todo es solo de
  Aleks, en su terminal, y su equivalente en Python solo lo usan las FUNCIONES de `AUTORIZADOS`
  (`tests/unit/test_cuarentena.py`, negar por defecto: nunca un fichero entero; cada una con su
  motivo: la verificacion de citas, `corpus glossary apply`, `corpus transcript check`, la evidencia
  de kb que copia un tramo no citable y dos funciones de `scripts/transcribir_sesion.py`) y los
  tests. La EVIDENCIA tiene su propio criterio, porque es un extracto revisado y se lee con Read:
  `kb` solo oculta el item cuya cita cae en un tramo no citable o cuyo texto lo copia, o el que
  trae un dia de `casos_ocultos` (decision del consultor del 2026-10-01).
  Un fichero del repositorio que copia texto oculto no se lee: las propuestas de
  `knowledge/_proposals/` con segmentos ocultos y las salidas de medicion con lineas ocultas (lista
  calculada en `.claude/hooks/ficheros_con_ocultos.txt` por `scripts/ficheros_con_ocultos.py`).
  Guardias: la de Claude Code bloquea las dos cosas, y `tests/unit/test_cuarentena.py` falla si
  aparece otro llamador o alguien lee la cruda sin pasar por las funciones que filtran.
- **Una guardia no se rodea.** Ante una negativa de la guardia de Claude Code o del clasificador,
  la regla es esta, entera, y los demas textos la citan sin describirla con otras palabras (D3 de
  `trabajo/textos-de-infraestructura`; precisa la entrada del 2026-10-21 de
  `docs/runbooks/DECISIONES-DE-PROCESO.md`, punto 1):
  a) Rodear es que la sesion, o un subagente suyo, consiga que se ejecute lo mismo que se nego por
     una via que la guardia no vea: reescribirlo, disfrazarlo o cambiar de herramienta. No se hace
     nunca. No es rodear seguir la forma que la guardia propone en su mensaje, ni la que este
     fichero o una skill dan como la forma correcta de ese comando (por ejemplo, cada ejecucion en
     su llamada, de «Trampas medidas»). Tampoco que Aleks lance con «!» un comando legitimo: es la
     decision humana de la letra d).
  b) Si el mensaje de la guardia propone una forma, o este fichero o una skill la dan, se sigue
     esa, tal cual, y se declara.
  c) Si no hay tal forma y el encargo dijo de antemano que hacer con esa negativa, se hace eso.
  d) Si no, hay dos salidas y ninguna mas: renunciar a lo negado, cuando es una medida de la que no
     depende nada de lo que sigue, y apuntarlo en «Lo que no pude medir»; o detenerse y decirselo
     a Aleks con el comando exacto. Si el comando es legitimo, lo lanza Aleks con «!»; cuando lo
     negado es un guion nuevo o cambiado en la rama, antes lo ve el consultor. Como lo lanza es
     practica de Aleks, no un hecho medido de la herramienta: en el cuadro de Claude Code, no en
     otra terminal, y con toda ruta de Windows entre comillas.
  e) Toda negativa se apunta en el momento en la seccion «Negativas de la guardia» del informe: la
     hora (`date`), el comando, lo que dijo la guardia y lo que se hizo. Salvo las posteriores al
     `chore(cierre)`, que van al mensaje final del cierre, porque el informe ya esta cerrado
     (`RITUAL.md`, «El mensaje final del cierre»).
  f) Si la guardia nego algo legitimo, su correccion va en otra rama: la sesion propone la linea de
     `docs/state/DEUDA.md` en «Para la orden de cierre».
- **Solo un guion identico al de `main` es codigo revisado.** Uno nuevo o cambiado en la rama en
  curso, aunque este commiteado, se lee como codigo sin revisar: por eso un guion que nombre una
  carpeta protegida se bloquea aunque no la abra.
- **Los tramos no citables** (`knowledge/corpus/tramos_no_citables.yaml`) de un video que no esta en
  cuarentena tampoco se leen: v6 queda fuera de la cuarentena solo con sus tramos bloqueados
  (0:41:00-0:50:11 y 1:53:30-1:57:31), en sus ficheros, en las propuestas que copian sus segmentos y
  en la CLI; su cruda se lee por trozos (Read con `offset` y `limit`) que no los toquen. Decisiones
  del consultor del 2026-10-01.
- **Si la guardia falla, bloquea** (`"onFailure": "block"`, `trabajo/guardia-bloquea`). El rescate, si
  lo bloquea todo: Aleks quita esa linea de `.claude/settings.json` a mano, fuera de la sesion, y la
  repone al arreglarla. Lo que Aleks escribe con `@` delante de una ruta no pasa por este hook: con un
  libro no se hace.
- Es defensa en profundidad: la barrera sigue siendo el codigo (`casos_reservados`, la compuerta del
  arnes).
