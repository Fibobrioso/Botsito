# El ritual de cierre

Como se cierra una rama de verdad. **Desde el 2026-09-26 lo ejecuta Claude Code, paso a paso y
mirando cada puerta, SOLO ante una orden de cierre explicita de Aleks dada tras la revision del
consultor**; hasta entonces lo ejecutaba el usuario con lineas `!` y la sesion no hacia merge, ni
tag, ni push. Los commits en las ramas `trabajo/*` los hace Claude Code; una tarea autonoma o
nocturna NUNCA cierra: deja la rama con sus commits sellados y espera la orden. Ninguna puerta
cambia: el sello, `main` y el tag en un solo push atomico, y la CI en verde antes de borrar la
rama. Las dos primeras ramas cerradas asi fueron `trabajo/visor-dias` (2026-09-25, con la orden
«sigue el ritual tal cual») y `trabajo/ticks-llenado` (2026-09-26, con la orden de cierre tras la
revision del consultor). Escrito el 2026-09-17 con lo aprendido en las ramas de fidelidad de la
spec, la guarda del holdout y los meses vistos. Desde el 2026-10-01 lo ejecuta la skill
`cerrar-rama` (`.claude/skills/cerrar-rama/SKILL.md`), que sigue este runbook paso a paso: aqui
estan las puertas, y alli solo como se recorren.

## Seis correcciones que han costado tiempo

1. **`BOTSITO_ALLOW_MAIN=1` va PEGADA a la linea del `git commit`.** Cada linea `!` abre una shell
   nueva, asi que un `export` en una linea anterior no sobrevive. El merge, el tag y el push no la
   necesitan: el merge no dispara `pre-commit` sino `pre-merge-commit`, que solo mira el sello
   (correccion 7).
2. **`make check` va ANTES del commit y lo SELLA; el commit y el push van DESPUES.** Pasa de los
   120 s y se va a segundo plano: se espera el aviso. Historia: el 2026-09-17 se pusheo antes de
   saber si pasaba; el 2026-09-22 el push se encadeno detras de `make check` con `&&`, despues del
   commit. **Desde el 2026-09-25 (`trabajo/blindaje`) el hook rechaza un commit cuyo arbol no tenga
   el sello de un `make check` en verde, asi que el orden commit → `make check` → push ya no
   funciona**: el commit se rechazaria. Ahora la puerta la pone el hook, y no la cadena.
3. **De una linea en una, mirando la salida.** `git status --short` vacio antes del merge, y
   `git diff --cached --name-only` con SOLO `PROJECT_STATE.md` antes del commit.
4. **`git add PROJECT_STATE.md`, NUNCA `git add -A`.** El 2026-09-22 se uso `git add -A`, entro un
   fichero de mas -una nota en un ADR- y el commit llego a `origin` con la CI en rojo. **La puerta
   del punto 3 existia y habria bastado**: lo que fallo es que se estadio con `-A` y no se miro la
   salida. Nombrar el fichero hace innecesario acordarse de mirar.
5. **Los comandos van COMO SE INVOCAN DE VERDAD**, con su `uv run` y sus flags. Dentro de un bloque
   pegado, **un `command not found` es indistinguible de una comprobacion que pasa**: imprime su
   error y la linea siguiente se ejecuta igual. El 2026-09-22 `botsito state check` a secas dio
   `command not found`.
6. **Ninguna comprobacion que pase siempre.** Hasta el 2026-09-22 aqui iba
   `git diff --stat stable/<tag>..HEAD` justo despues del tag, como «puerta 2». Tras el tag, `HEAD`
   ES el commit del tag, asi que compara un commit consigo mismo: **sale vacio siempre**, y un diff
   entre commits ni siquiera ve lo estadiado. Una puerta que no puede fallar no para nada. Lo que de
   verdad mira que no entre nada mas es `git diff --cached --name-only` junto con `git status --short`.

7. **La puerta del sello (2026-09-25, `trabajo/blindaje`).** `make check` en verde escribe el hash
   del arbol ESTADIADO en un sello; `pre-commit` y `pre-merge-commit` rechazan cualquier arbol que
   no sea ese. Por eso se estadia primero y se prueba despues, y por eso `make-check.log` esta en
   `.gitignore`: si no, el sello no se escribiria nunca. **`--no-verify` esta prohibido**
   (`CLAUDE.md`). Los hooks se instalan con `make hooks` (ver «La primera vez con la puerta»).

8. **`main` y el tag se empujan en el MISMO push, `--atomic`.** El run `36174003223` salió rojo porque
   se empujaron en dos líneas: el push de `main` (`ac4e3a0`) creó el run a las 18:31:45, y la CI hizo
   su `git fetch --tags` a las 18:31:50, antes de que llegara el tag. Sin el tag, `state check` ve el
   merge como «cambios sin tag estable» y falla. Relanzado con el tag ya en `origin`, el mismo árbol
   salió verde (intento 2). Hasta el 2026-09-25 el ritual encadenaba los dos pushes con `&&`, y
   `trabajo/blindaje` los separó en dos líneas; `git push --atomic` actualiza los dos refs de una
   vez (`docs/validation/ARREGLO-CI.md`).

9. **Ya no hace falta anteponer `PYTHONUTF8=1` al `git commit` (2026-09-25, rama
   `trabajo/simulador-cuenta`).** Desde una consola de Windows en cp1252, `lint-imports` pintaba un
   emoji, Python reventaba con `UnicodeEncodeError` y el hook lo contaba como «contrato de
   importacion roto»; la salida era escribir `PYTHONUTF8=1` pegada a cada `git commit`. Ahora los
   dos hooks versionados exportan la variable ellos mismos antes de lanzar ninguna herramienta
   Python, porque un hook no puede depender de lo que cada terminal tenga configurado. Lo vigila
   `tests/unit/test_hooks_utf8.py` con una consola cp1252 simulada y un `uv` falso: el hook
   versionado pasa y el mismo hook sin la linea vuelve a rechazar. Hay que reinstalarlos una vez con
   `make hooks` desde la rama que los trae.

## Cuándo falla `state check`, y cuándo un fallo es REAL

**`uv run botsito state check` lee el FICHERO DEL DISCO, no el commit.** Por eso el tramo en el que
falla a propósito **termina al EDITAR `PROJECT_STATE.md`, no al commitearlo**. Medido el 2026-09-22 en
un clon desechable, las tres ventanas:

- **(A) Tras el MERGE y antes del TAG → falla, y es ESPERADO.** El último tag estable todavía es el
  anterior, y `diff <último tag>..HEAD` trae los ficheros de la rama recién fusionada: *«main tiene
  cambios sin tag estable desde stable/…»*.
- **(B) Tras el TAG y antes de EDITAR `PROJECT_STATE.md` → falla, y es ESPERADO.** `Last Stable
  Commit` todavía declara el sha viejo mientras el tag nuevo apunta al merge: *«'Last Stable Commit'
  dice '…'; el tag … apunta a …»*.
- **(C) Con `PROJECT_STATE.md` YA EDITADO, aunque sin commitear → da OK.** **Aquí un ERROR no es
  esperado: ES REAL, y se para.**

En el ritual, `state check` **solo se corre en la ventana C**. El 2026-09-22 el error real estaba
justo ahí («main tiene cambios sin tag estable»), y este runbook decía que era esperado. Esa frase ya
no está.

## Los pasos, con sus puertas

Así se ejecutó el cierre de `trabajo/mayo-dev-ingerido` el 2026-09-22, en este orden. Hoy lo recorre
Claude Code con `/cerrar-rama` (skill `cerrar-rama`): una llamada por paso, mirando la salida de cada
una.

### La orden de cierre, como llega: el PASO 1 (desde el 2026-12-09)

La orden de cierre la escribe el consultor y la da Aleks tras revisar la rama. Trae SIEMPRE un
**PASO 1** (D6 de `trabajo/textos-de-infraestructura`, decisión del consultor; hasta entonces
«puede traer»): uno o más commits de la rama, sellados, ANTES del `/cerrar-rama`, que copian la orden
TAL CUAL al final del encargo (`docs/encargos/<rama con - en lugar de />.md`) y en el informe de la
rama, y hacen en la rama lo que la orden mande. Así se hizo de F40f a F40j: un commit en F40f
(96c6203c), F40g (34dc03e7), F40i (a7856359) y F40j (b3ea85fa), y dos en F40h. Allí el primero,
fc15008c, fue un PASO 1 **adelantado**: lo pidió un añadido del consultor ANTES de la orden, el
añadido se copió tal cual como se copia una orden, y la rama siguió esperando la orden; el
segundo, a4cf7d1d (el «1b»), llegó con la orden ya dada y la copió. Lo de este runbook a partir de
aquí es el PASO 2, el del `/cerrar-rama` (skill `cerrar-rama`). Decisión del consultor, D4 de
`trabajo/cierre-escrito`. **Si una orden llega sin PASO 1, la sesión no empieza el cierre**: se lo
dice a Aleks, que lo lleva al consultor.

- El PASO 1 se hace con el contrato todavía en la rama: lo que toca tiene que caber en sus
  `rutas_permitidas`, o la orden amplía el contrato en ese mismo commit (lo hizo F40g).
- Corre en `trabajo/<rama>`, así que su `make check` pide la fila de HOLDOUT del día (G2): si ese
  día la rama todavía no tiene fila, el PASO 1 la lleva; si ya la tiene, G2 no pide otra (F40i y el
  «1b» de F40h no tocaron HOLDOUT). Pero si el PASO 1 declara una exposición nueva, lleva su
  propia fila aunque la rama ya tenga otra ese día, porque toda exposición se declara el mismo día
  (F40f declaró la exposición del auditor independiente del consultor, F40g añadió «la cuarta
  fila del dia» y F40j la del diagnóstico). Si el PASO 1 se hace el mismo día que el cierre, la fila del cierre ya está en la rama y
  el commit propio de la fila (apartado «Antes del merge: la fila de HOLDOUT del día») no hace falta.
- Sus commits se cuentan en la puerta de `git log --oneline main..trabajo/<rama>`, como el de la
  fila y el del contrato, y entran en el registro del cierre, como todos los de la rama.
- El run de `fix/<rama>` del commit de la entrega no puede estar en el informe, que va dentro de
  ese commit: lo trae el mensaje final de la entrega a Aleks (skill `entregar-rama`), y el PASO 1
  lo comprueba y lo añade al informe. Así lo hizo la orden de cierre de F40n (su PASO 1.2: el run
  48735226589 sobre e35f1ebc, en df210502; D5 de `trabajo/restos-de-textos`).

**Si la rama que se cierra cambia este runbook o la skill `cerrar-rama`, la sesión que cierra lee
los de la rama, no los de `main`**: los lee con la rama puesta, antes del `git checkout main`, y los
sigue hasta el final, aunque en `main` digan otra cosa (precedente: el cierre de
`trabajo/deuda-a-su-fichero`, `docs/validation/DEUDA-A-SU-FICHERO.md`, «Para la orden de cierre»,
punto 1).

### Antes del merge: la CI de Linux por `fix/<rama>`, en toda rama `trabajo/*` (desde el 2026-10-01; en toda rama desde el 2026-12-11)

**Toda rama `trabajo/*` se empuja como `fix/<rama>` y espera su run antes de declararse lista para
revisión, toque o no la plataforma** (D5 de `trabajo/textos-de-infraestructura`, decisión del
consultor; así lo hicieron las ramas desde F40f). Hasta entonces se pedía solo a la rama que tocara
hooks (`scripts/git-hooks/`, `.claude/hooks/`), rutas, el sistema de archivos o scripts que dependan
de la plataforma, por lo que sigue. Los tests en local corren en Windows, y Windows tapa tres cosas que Linux no:
el separador `\`, `os.path.normcase` (que en Linux no baja a minúsculas) y las mayúsculas y
minúsculas de las rutas. Así salió roja la CI de `main` tras cerrar `trabajo/guardias-claude`
(run 36889215829, con todo verde en local; `docs/validation/GUARDIAS-CLAUDE.md`, recuadro inicial).

Una rama `trabajo/*` no dispara la CI (`.github/workflows/ci.yml` solo corre en `main`,
`feature/**` y `fix/**`), así que se empuja con otro nombre, sin tocar la local:
`git push origin trabajo/<rama>:refs/heads/fix/<rama>` (en texto y no en bloque: los bloques de este
runbook solo llevan el push atómico de `main` y el tag, `tests/unit/test_push_atomico.py`).
**La CI de fix/ ACEPTADA** (la definición, con este nombre; los demás textos la citan así). Es un
run del último commit de la rama, terminado, cuyos únicos fallos son los que causa el nombre
`fix/`: hoy uno, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, porque
`PROJECT_STATE.md` declara `trabajo/<rama>` y la rama del run es `fix/<rama>`. Esos fallos se
cuentan en el log de fallos (`gh run view <run> --log-failed`: sus líneas `FAILED` y el resumen
`N failed`), no se dan por supuestos; cualquier otro fallo detiene la entrega o el merge. El run
termina con `"conclusion": "failure"` aunque sea la CI de fix/ ACEPTADA: de esa CI no se dice «en
verde». Medido el 2026-12-10 en `trabajo/textos-de-infraestructura` sobre el run 48681843322
(`fix/lectura-rejilla-h4`, commit 92d11ff0): `failure`; el único paso en rojo, «Run make check»;
`1 failed, 4172 passed, 103 skipped`, y el fallo es ese test. Un segundo fallo detrás del
aceptado sale en el mismo log: el run 40056337257 (`fix/guardia-ci`) dio 2.

Lo que ese run NO prueba: `make` se para en el primer objetivo que falla (`Makefile`), y el test
aceptado falla en `test`, así que en Linux no llegan a correr `state`, `config`, `knowledge` ni
`sellar` (el log del run 48681843322 acaba en `make: *** [Makefile:51: test] Error 1`, sin
ninguno de los cuatro). Esos los prueban el `make check` sellado de cada commit, en local, y la CI
de `main` tras el push atómico.

Un run cancelado o sin ningún paso, o que falla en el paso de ffmpeg antes de `make check`, no es
un resultado: se relanza como dice el párrafo «Si un run de la CI no registra ningún paso en diez
minutos, o falla en el paso de ffmpeg», más abajo (así fue el 2026-10-01 con
`trabajo/guardia-linux`: el intento 1 del run 36894169605 se colgó 20 minutos instalando `ffmpeg`, y
el intento 2 dio un fallo, el aceptado). Qué run se canceló o se relanzó se dice en el informe de la
rama.

→ **Puerta:** la CI de fix/ ACEPTADA del último commit de la rama anterior a la orden de cierre.
Los commits del cierre (los del PASO 1, el de la fila del día y el `chore(cierre)`) no piden otro
run: su puerta es el `make check` sellado de cada uno y la CI de `main` tras el push atómico. Si un
PASO 1 toca algo que se ejecuta (código, tests, hooks, `Makefile`, workflows), la orden pide otro
run, y vale la misma definición. La rama remota `fix/<rama>` se borra al final del ritual, con las
demás.

### Antes del merge: la fila de HOLDOUT del día (desde el 2026-11-20)

El `make check` del commit del contrato (abajo) corre en `trabajo/<rama>`, y desde
`trabajo/guardias-holdout` no sella sin la fila de `docs/validation/HOLDOUT-EXPOSICIONES.md` del
día (reloj local) que nombre la rama, estadiada (G2: `docs/runbooks/CONTRATO-DE-RAMA.md`, «Que
comprueba `make check`, y que no»). Ese commit solo admite el contrato, HISTORIA,
ERRORES-RECURRENTES, `PROJECT_STATE.md`, la hoja de ruta y `docs/state/DEUDA.md` (su puerta), así que **si la fila del día
del cierre no está ya en la rama, va ANTES, en un commit propio de la rama, sellado**, con el
mensaje `docs(<rama>): la fila de HOLDOUT del <día>, antes de los make check del cierre`
(respuesta del consultor a la PARADA final de `trabajo/guardias-holdout`, punto 1; así lo hizo
`trabajo/sesion-07` en `f663aa2`). La fila dice qué leerán los `make check` del cierre: el M1 de
marzo y de junio para calentar, como todos. Si la fila del día ya está (la puede haber traído el
PASO 1 de la orden, apartado «La orden de cierre, como llega»), este commit no hace falta.

```
git branch --show-current
git add docs/validation/HOLDOUT-EXPOSICIONES.md
make check > make-check.log 2>&1
grep "G2: fila de HOLDOUT-EXPOSICIONES del" make-check.log
grep "SELLO: make check en verde" make-check.log
git commit -m "docs(<rama>): la fila de HOLDOUT del <día>, antes de los make check del cierre"
```
→ **Puerta:** la rama es la de trabajo; antes del `make check`, `git status --short` da solo
`M  docs/validation/HOLDOUT-EXPOSICIONES.md`; el log trae la línea `G2: fila … estadiada` con la
fecha de hoy y el `SELLO`. El contrato sigue en la rama en este commit, así que la fila tiene que
caber en él: si `rutas_permitidas` no nombra `docs/validation/HOLDOUT-EXPOSICIONES.md`, el
`make check` sale en rojo por `CONTRATO:` y la ruta se añade al contrato en este mismo commit
(`docs/runbooks/CONTRATO-DE-RAMA.md`, «La plantilla»). Este commit se cuenta en la puerta de
`git log --oneline main..trabajo/<rama>`, como el del contrato y los del PASO 1.

### Antes del merge: el contrato sale de la rama (desde el 2026-10-01)

Si la rama tiene `contrato.yaml` (`docs/runbooks/CONTRATO-DE-RAMA.md`), sale de ella ANTES del
merge, en la propia rama y con su sello, porque en `main` no se exige y la rama siguiente lo
heredaría. Es el último commit de la rama. Antes de él, el cierre puede haber añadido otros: los del
PASO 1 de la orden (apartado «La orden de cierre, como llega») y el de la fila del día del apartado
anterior cuando hace falta; todos se cuentan en la puerta de
`git log --oneline main..trabajo/<rama>`.

**TODO cierre lleva, en ESTE MISMO commit, dos cosas más. Son OBLIGATORIAS aunque la orden de cierre
no las repita** (decisión del consultor del 2026-10-01, `trabajo/ajustes-cierre`; antes solo iban si
la orden las pedía). Van aquí porque en `main`, tras el tag, solo puede cambiar `PROJECT_STATE.md`
(`state check`, regla 5):

1. **El registro del cierre en `docs/state/HISTORIA.md`**, al final del fichero, con el encabezado
   `# Registro de cierre · <rama> (<fecha>)` y, como mínimo:
   - el tag, y el merge escrito como `git rev-parse "stable/<tag>^{commit}"`: su sha todavía no
     existe, y el literal queda después en `Last Stable Commit`. El registro nombra su tag antes
     que ningún otro `stable/`: la rama siguiente lee el último tag de `PROJECT_STATE.md` y lo
     cruza con el primer `stable/` del tramo del último registro (skill `abrir-rama`, paso 1; D3
     de `trabajo/restos-de-textos`);
   - los commits de la rama, con su sha corto y de qué trata cada uno, más este;
   - los runs de la CI, con el commit de cada uno y su resultado: los de la CI de Linux por
     `fix/<rama>`, que tiene toda rama `trabajo/*` («Antes del merge: la CI de Linux»), con sus
     fallos y si fueron la CI de fix/ ACEPTADA, y los cancelados o relanzados; una `feature/*`
     dispara la CI con su nombre;
   - las filas de `docs/validation/HOLDOUT-EXPOSICIONES.md` de la rama, por su fecha y cuántas, sin
     copiarlas (se ven sin las ajenas con `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`);
   - las decisiones de la orden de cierre, si trae alguna (D4 de `trabajo/cierre-escrito`).
2. **La fila de la rama en la tabla de `docs/runbooks/ERRORES-RECURRENTES.md`** («La tabla»), con
   las cuatro columnas: los hallazgos del revisor (cuántos de cada gravedad, dónde están en el
   informe y qué se hizo con ellos), los del consultor, y lo que se le escapó al revisor o lo que hay
   que enseñarle. **Si la orden de cierre no trae los hallazgos del consultor, la sesión los pregunta
   antes de este commit**: no los deduce ni deja la columna en «se apunta al cerrar».
3. **TODO cambio de la Next Action que mande la orden de cierre se hace aquí, en este commit**
   (punto Y, decisión del consultor del 2026-10-08, `trabajo/adelgazar-estado`): salen las entradas
   que la rama deja HECHAS, entran las nuevas y cambian las que la orden diga. Las HECHAS salen de
   `PROJECT_STATE.md` y entran al final de `docs/state/HISTORIA.md`, con su texto literal, bajo
   `# Next Action HECHA · <letra> · sale de PROJECT_STATE.md en <rama> (<fecha>)`. En
   `PROJECT_STATE.md` no queda ni el resumen ni un «HECHA» (decisión del consultor del 2026-10-02,
   `feature/escenarios-por-sesion`: el cierre no puede pasar de 25 KB). Con la Next Action ya
   cambiada, `wc -c PROJECT_STATE.md` tiene que dar menos de 25.000 bytes; si no, se para ANTES de
   este commit y se pregunta. Si la orden no cambia la Next Action, este punto no toca nada.
4. **Junto a la Next Action, la hoja de ruta** (`docs/plan/HOJA-DE-RUTA.md`, desde
   `trabajo/hoja-de-ruta`, 2026-10-10): la entrada de cada letra o heredado que sale pasa a
   `**Estado:** HECHA` con su evidencia, entran las letras nuevas en su tramo o carril, y lo que la
   rama deja hecho se marca. `tests/unit/test_hoja_de_ruta.py`, dentro de `make check`, falla si
   una letra viva no está en la hoja, si una entrada HECHA sigue viva o si la Next Action depende de
   una letra que ya no está: el sello de este commit es la puerta.
5. **Junto a la Next Action, la deuda** (`docs/state/DEUDA.md`, desde `trabajo/deuda-a-su-fichero`,
   2026-12-08): lo que la orden de cierre mande de la deuda se hace aquí, en este commit, si la rama
   no lo hizo ya en el commit que la pagó o la anotó. Una deuda pagada, repetida, sustituida o que no
   es deuda sale a `docs/state/HISTORIA.md` con su condición y su evidencia, bajo
   `# Technical Debt PAGADA` o `# Technical Debt RECLASIFICADA` seguido de
   `· sale de docs/state/DEUDA.md en <rama> (<fecha>)`; una nueva entra con su línea
   (`docs/state/README.md`). Una línea que se queda solo se reescribe cuando la orden de cierre la
   nombra y lo manda: es la excepción declarada `# Technical Debt REESCRITA`, que describe
   `docs/state/README.md`. **NUNCA en el commit de estado de `main`**: allí, tras el tag, solo
   puede cambiar `PROJECT_STATE.md` (`state check`, regla 5). Si la orden no toca la deuda, este
   punto no toca nada.

El commit se llama siempre `chore(cierre): sale el contrato y entra el registro en HISTORIA`.

```
git branch --show-current
git rm contrato.yaml
git add docs/state/HISTORIA.md docs/runbooks/ERRORES-RECURRENTES.md
git add PROJECT_STATE.md   # solo si el punto 3 cambió la Next Action
git add docs/plan/HOJA-DE-RUTA.md   # solo si el punto 4 la cambió
git add docs/state/DEUDA.md   # solo si el punto 5 la cambió
make check > make-check.log 2>&1
grep "SELLO: make check en verde" make-check.log
rm make-check.log
git commit -m "chore(cierre): sale el contrato y entra el registro en HISTORIA"
```
→ **Puerta:** la rama es la de trabajo; `git status --short` da `D  contrato.yaml`,
`M  docs/state/HISTORIA.md` y `M  docs/runbooks/ERRORES-RECURRENTES.md` (las tres en la primera
columna), más `M  PROJECT_STATE.md` si el punto 3 cambió la Next Action,
`M  docs/plan/HOJA-DE-RUTA.md` si el punto 4 cambió la hoja de ruta y `M  docs/state/DEUDA.md` si
el punto 5 cambió la deuda; y `make check` dice
`CONTRATO: sin contrato.yaml` y, en la línea siguiente, `G2: fila de HOLDOUT-EXPOSICIONES del <hoy>
para trabajo/<rama>, estadiada`. Sin contrato, `make check` no comprueba nada del contrato, pero
G2 sí actúa: sin la fila del día (apartado anterior), sale en rojo.
→ Al leer el log: sin `contrato.yaml`, los tests salen con uno saltado más que en los commits de la
rama, `test_el_contrato_de_la_rama_actual_si_lo_hay_es_valido` de `tests/unit/test_contrato_rama.py`,
que se salta cuando no hay contrato. Es lo esperado, y lo mismo en el `make check` del commit de
estado (D1b de `trabajo/restos-de-textos`).

```
git checkout main
git status --short
```
→ **Puerta:** tiene que salir VACÍO. Si hay algo sin commitear, se para aquí.

```
git log --oneline main..trabajo/<rama>
```
→ **Puerta:** salen **los commits de la rama, en el número esperado** (el informe o la sesión lo
dice antes), y ninguno más. El número esperado son los que daba este mismo comando antes de
empezar el `/cerrar-rama` (los del PASO 1 de la orden incluidos), más el de la fila
del día si hizo falta y el `chore(cierre)` (skill `cerrar-rama`, Entradas).

```
git merge --no-ff trabajo/<rama> -m "merge: <qué entra, en una línea>"
```
→ **Puerta:** el `--stat` del merge trae los ficheros de la rama y ninguno más. Si la rama no tocaba
`knowledge/spec/`, `knowledge/evidence/` ni `knowledge/feedback/`, ahí no puede aparecer nada.
→ **Puerta del sello (desde el 2026-09-25):** el merge pasa por `pre-merge-commit`, que exige que el
árbol fusionado tenga sello. Si `main` no se ha movido desde que salió la rama, ese árbol es el del
último commit de la rama, que se selló al commitearlo, y pasa sin hacer nada. **No se corre
`make check` en `main` antes del merge:** reescribiría el sello con el árbol viejo. Si sale
`pre-merge-commit: rechazado`, el merge queda a medias. **No se sella en `main` a mitad de merge**:
`PROJECT_STATE.md` todavía declara la rama de trabajo y `state check` falla por diseño (ventana A),
así que `make check` saldría en rojo. Se vuelve atrás y se sella en la rama:

```
git merge --abort
git checkout trabajo/<rama>
make check > make-check.log 2>&1
grep "SELLO: make check en verde" make-check.log
rm make-check.log
git checkout main
git merge --no-ff trabajo/<rama> -m "merge: <qué entra, en una línea>"
```
Ese `make check` corre en `trabajo/<rama>`, así que G2 pide la fila de HOLDOUT del día: si es un
día distinto del de la fila de la rama, haría falta un commit más en la rama después del
`chore(cierre)`, y se para y se decide con el consultor (apartado «Antes del merge: la fila de HOLDOUT del día»). Si `main` se hubiera
movido desde que salió la rama, el árbol fusionado no es el de la rama, y esto no basta: se para y
se decide con el consultor.
→ Estamos en la **ventana A**: aquí `state check` fallaría por diseño. No se corre.

**Antes del tag** (2026-10-05, `trabajo/respuestas-ftmo`; fuente: decisión del consultor; la
comprobación venía de las órdenes de cierre de F36y y F36z):

- Antes del tag, se mira el último tag cerrado y se comprueba que el nuevo no existe ni en local ni en origin; si algo falla, se para. El último cerrado es el que nombra «Last Stable Commit» de `PROJECT_STATE.md`, que aquí todavía es el anterior: el último registro de cierre de HISTORIA ya es el de este cierre, con el tag nuevo (D1 de `trabajo/textos-de-infraestructura`; skill `abrir-rama`, paso 1).
- Agotadas las letras de una serie, se sigue en el número siguiente con la a; un número posterior a F35 es un contador, no una fase del MASTER_PLAN.

Tras `stable/F36z` la serie sigue en `stable/F37a-<nombre>`.

```
git tag -a stable/<tag> -m "<resumen de una línea>"
git rev-parse --short HEAD
```
→ Ese sha es el del merge, y es el que va en `PROJECT_STATE.md`.
→ Estamos en la **ventana B**: aquí `state check` también fallaría por diseño. No se corre.

**La sesión edita SOLO `PROJECT_STATE.md`**, **sin estadiar** y sin commitear, y en él SOLO las
líneas de cabecera: Current Branch (`main`), Current Feature, Stable Main State y Last Stable
Commit. Dos de ellas tienen forma fija, porque la rama siguiente lee de ellas el último tag (skill
`abrir-rama`, paso 1; D3 de `trabajo/restos-de-textos`): «Stable Main State» nombra el tag nuevo
tras «tag» y el anterior tras «sobre» («<sha del merge> · merge de `<rama>` (tag `stable/<tag>`),
sobre `stable/<anterior>` (<sha del merge anterior>). …»), y «Last Stable Commit» empieza por el
sha del merge y acaba en «· tag stable/<tag>». **La Next Action ya cambió en la rama, en el commit del contrato (punto 3 de arriba): aquí
solo cambia si la orden de cierre lo pide expresamente**, y solo en lo que pida (punto Y, decisión
del consultor del 2026-10-08; hasta entonces este paso la nombraba entre las líneas que se editan
aquí). **`docs/state/DEUDA.md` no se toca aquí, nunca**: la deuda cambió en la rama (punto 5 de
arriba, o el commit que la pagó o la anotó), y tras el tag `state check` (regla 5) rechaza todo
fichero que no sea `PROJECT_STATE.md`. **Desde el 2026-10-01 (`trabajo/dieta-y-skills`) se SUSTITUYE lo que deja de ser
verdad, sin «Lo anterior:»**: lo de antes ya está en `docs/state/HISTORIA.md`, y la rama siguiente
archiva allí este `PROJECT_STATE.md` al abrirse (`docs/state/README.md`). **En el commit de estado no
se añade NADA a Change Log ni a Completed Features**, aunque la orden no lo repita: la historia del
cierre vive en el registro de HISTORIA que entró con el contrato (arriba). Decisión del consultor
del 2026-10-01 (`trabajo/ajustes-cierre`); hasta entonces este runbook decía que Completed Features
ganaba una línea y Change Log una entrada. `PROJECT_STATE.md` no pasa de 25 KB
(`tests/unit/test_project_state.py`, dentro de `make check`): si lo pasara, `make check` sale en
rojo y no hay sello, así que se acorta lo sustituido, no se archiva en `main` (regla 5). **Una
entrada de Next Action que esta rama dejó HECHA ya salió en la rama** (punto 3 de arriba): aquí no se
marca HECHA ni se resume.

**El sha del merge lo LEE la sesión del repositorio; el mensaje que se le pasa NO lleva hueco
`<SHA>`.** Antes de editar, la sesión ejecuta:

```
git branch --show-current
git rev-parse --short HEAD
git rev-parse --short "stable/<tag>^{commit}"
```
→ **Puerta:** la rama es `main` y los dos sha coinciden. Si no está en `main`, o el tag no existe, o
no apunta a `HEAD`, **la sesión se para sin editar nada** y dice qué falta. Hasta el 2026-09-23 el
mensaje llevaba un hueco `<SHA>` que se rellenaba a mano, y se pegó sin rellenar cuatro veces, dos de
ellas antes del merge (patrón 5).

```
git add PROJECT_STATE.md
git diff --cached --name-only
git status --short
```
→ **Puerta:** `git diff --cached --name-only` da **una sola línea, `PROJECT_STATE.md`**. Se estadía
**nombrando el fichero**, nunca con `-A`.
→ **Puerta:** `git status --short` da **una sola línea, `M  PROJECT_STATE.md`**, con la **M en la
PRIMERA columna** (estadiado). Una `M` en la segunda columna (` M`) significa que no se ha estadiado.
Cualquier otra línea es un fichero de más, y tras el tag en `main` no puede cambiar nada más
(MASTER_PLAN §F); tampoco `docs/state/DEUDA.md` (punto 5 de arriba).

```
uv run botsito state check
```
→ **Puerta, ventana C:** tiene que dar **OK**. **Un ERROR aquí es REAL.** `state check` acumula los
errores y los imprime todos, sin cortocircuito (`cli.py:state_check`): se leen TODAS las líneas.

**Desde aquí el orden cambió el 2026-09-25: el hook solo deja entrar un commit cuyo árbol tenga el
sello de un `make check` en verde, así que `make check` va antes del commit, y el push, después.**

```
make check > make-check.log 2>&1
```
→ Tarda más de 120 s y se va a segundo plano: **se espera el aviso de la tarea antes de seguir.** La
salida va a un FICHERO, nunca a `/dev/null` (`lint-imports` falla al escribir ahí y `make` sale con 2
aunque todo esté verde). Si sale distinto de 0, no hay sello: el log se queda para leerlo y **no se
sigue**.

```
grep "SELLO: make check en verde" make-check.log
```
→ **Puerta:** una línea con el hash del árbol. Si en su lugar sale un `AVISO: ... NO se sella`, hay
algo sin estadiar o sin seguir: se arregla y se repite `make check`. Sin esta línea, el commit se
rechazará.
→ En el mismo log se lee también su última línea, `PICO DE MEMORIA`, antes del `rm make-check.log`
(skill `cerrar-rama`, paso 6).
→ En `main` tampoco hay `contrato.yaml`: el test saltado de más es el mismo que en el
`chore(cierre)`, `test_el_contrato_de_la_rama_actual_si_lo_hay_es_valido`, y es lo esperado.

```
rm make-check.log
BOTSITO_ALLOW_MAIN=1 git commit -m "docs(state): trabajo/<rama>, cerrada en main (stable/<tag>)"
```
→ **Puerta:** el commit sale con su sha. Si sale `pre-commit: rechazado`, el árbol no es el que se
probó: se vuelve a `make check`, nunca a `--no-verify`.
→ El mensaje del commit de estado es el literal del bloque, y va sin la línea de coautoría que
llevan los commits de la rama: no es un olvido (así el de F40n, 6db8914f, frente a fc7a2625 y
df210502 de su rama; D1c de `trabajo/restos-de-textos`).

```
git push --atomic origin main stable/<tag>
```
→ **Puerta:** termina sin error y lista los dos refs, `main` y el tag. Solo se ejecuta con el commit
hecho. **Desde el 2026-10-01 Claude Code pide confirmacion antes de este push** (regla `ask` de
`.claude/settings.json`, `trabajo/guardias-claude`): es lo esperado, y se confirma solo con la orden
de cierre dada. **`main` y el tag van SIEMPRE en el mismo push `--atomic`** (corrección 8): o llegan los dos,
o ninguno.

```
git ls-remote --tags origin stable/<tag>
```
→ **Puerta:** el tag está en `origin`. **El sha que sale es el del OBJETO TAG, no el del commit**,
porque el tag es anotado (`-a`). El commit al que apunta se ve con
`git rev-parse stable/<tag>^{commit}`, y tiene que ser el merge. El 2026-09-22 salió `0c477f3…`
para un tag que apunta al merge `48075f6`.

```
curl -s --ssl-no-revoke https://api.github.com/repos/Fibobrioso/Botsito/commits/$(git rev-parse HEAD)/check-runs | grep -o '"status": *"[^"]*"\|"conclusion": *"[^"]*"'
```
→ **`--ssl-no-revoke` hace falta en esta máquina**; sin él el `curl` falla.
→ **`"status": "in_progress"` o `"queued"`:** la CI sigue corriendo. Se espera y se repite la misma
línea. Cómo se espera (el mensaje de la guardia, `trabajo/guardia-ci`): una consulta suelta con
`gh run view <run>`; si hay que esperar, una espera sin consulta (`sleep` en segundo plano) y
despues otra consulta suelta. Nunca un bucle ni un guion que consulte: la guardia lo niega.
→ **`"status": "422"`:** no es un fallo de la CI. Es GitHub diciendo que **no conoce ese commit**, o
sea que **el push no llegó**.
→ **Puerta:** `"status": "completed"` con `"conclusion": "success"`. La CI que cuenta es la del
`docs(state)`, que es `HEAD`, no la del merge.

**Si un run de la CI no registra ningún paso en diez minutos, o falla en el paso de ffmpeg**
(`trabajo/limpieza-tests-ci`). Vale para el run de `main` y para el de `fix/<rama>`. Si `gh run view
<run> -v` (sin `-v`, un run en marcha no enseña sus pasos) lo enseña `queued` o `in_progress` diez
minutos después de empujar, sin ningún paso del job empezado, no es un resultado, y no se espera a que
lo cancele el límite del job (20 minutos, `.github/workflows/ci.yml`): se cancela con `gh run cancel
<run>` y, en otra llamada, se relanza con `gh run rerun <run>`; después se sigue como arriba, con una
consulta suelta cada vez. Es el mismo criterio que el de la CI de `fix/<rama>` en «Antes del merge: la
CI de Linux» (un run cancelado antes de `make check` no es un resultado y se relanza), aplicado a
`main` y sin esperar al límite. Un run que no registra ningún paso es un runner que no arrancó, y eso
no lo arregla el límite del paso de ffmpeg: lo cubre solo este párrafo. Desde esa rama, el paso de
ffmpeg tiene límite propio y reintentos (`ci.yml`), así que un `apt` colgado ya no deja el job
cancelado a los veinte minutos: lo hace FALLAR en ese paso, antes de `make check`, tras sus tres
intentos o al vencer el límite del paso. Ese fallo tampoco es un resultado, y se trata como el run
cancelado: se relanza una vez con `gh run rerun <run>`; si vuelve a fallar en el paso de ffmpeg, no se
relanza más: se para y se lleva su log (`gh run view <run> --log-failed`) al consultor. No es
«cualquier otro fallo» de la puerta de `fix/<rama>` ni una CI roja de las de abajo, que son las de
`make check`. La guardia deja sueltos `gh run cancel`, `gh run rerun` y `gh run view <run> -v`
(medido el 2026-12-05 en `trabajo/limpieza-tests-ci`); si el clasificador negara alguno, vale la
regla de `CLAUDE.md`, «Una guardia no se rodea» (su letra d: el comando exacto a Aleks, que lo
lanza con «!»). La CI que cuenta sigue siendo la del commit de estado (`HEAD`), y su veredicto es el
del intento relanzado. Qué run se canceló o se relanzó, a qué minuto y por qué se dice en el informe
de la rama si era el de `fix/<rama>`, y en el mensaje final del cierre si era el de `main`: el registro
del cierre ya entró con el merge, y tras el tag en `main` solo puede cambiar `PROJECT_STATE.md`
(«Antes del merge: el contrato sale de la rama»). Lo que dice ese mensaje, entero, está en «El
mensaje final del cierre», al final de estos pasos.

```
git branch -d trabajo/<rama>
```
→ **Solo con la CI en verde.** `-d` y no `-D`: si git se niega, es que algo no está fusionado.

La rama remota `fix/<rama>` (toda rama `trabajo/*` se empujó así para la CI de Linux: «Antes del
merge: la CI de Linux») se borra también aquí, con la CI de `main` en verde:
`git push origin --delete fix/<rama>` (en texto y no en bloque, como el push de la rama:
`tests/unit/test_push_atomico.py`).
→ **Puerta:** `git ls-remote --heads origin fix/<rama>` sale vacío. La guardia de Claude Code solo
deja borrar así ramas `trabajo/`, `feature/` o `fix/`, nombradas una a una; `main`, un tag o un
borrado que mezcle alguno de ellos los bloquea entero (`trabajo/dieta-y-skills`).

### El mensaje final del cierre

El cierre termina con un mensaje a Aleks (D4 de `trabajo/cierre-escrito`; aquí desde D7 de
`trabajo/textos-de-infraestructura`, que lo sacó del párrafo de la CI que no registra ningún paso;
skill `cerrar-rama`, Artefacto). Dice:
- el sha final de `main`, el tag, el run de la CI de `main` y su `conclusion`;
- si un run de la CI de `main` se canceló o se relanzó, cuál, a qué minuto y por qué (el párrafo
  «Si un run de la CI no registra ningún paso en diez minutos, o falla en el paso de ffmpeg»): tras
  el tag, en `main` solo puede cambiar `PROJECT_STATE.md`, y el registro del cierre ya entró con el
  merge;
- si el cierre se interrumpió y se retomó, en qué punto y qué se repitió;
- las negativas de la guardia o del clasificador posteriores al `chore(cierre)`, con su hora, el
  comando y lo que se hizo (`CLAUDE.md`, «Una guardia no se rodea»): las de antes ya están en el
  informe de la rama;
- las ramas que quedan en local y en `origin` (`git branch --list` y `git ls-remote --heads origin`,
  tras el borrado de arriba);
- el tamaño de `PROJECT_STATE.md` (`wc -c`) y el número de viñetas de `docs/state/DEUDA.md`
  (`grep -c '^- '`);
- y lo demás que pida la orden.

## Si la CI sale roja

No se revierte `main`. Se mira que fallo y se arregla con un commit encima, con el mismo orden:
estadiar el arreglo, `make check > make-check.log 2>&1`, comprobar el `SELLO`, `rm make-check.log`,
`BOTSITO_ALLOW_MAIN=1 git commit` y el push, que ahí es solo `git push origin main` porque no hay tag
nuevo.

**Eso vale solo si el arreglo toca `PROJECT_STATE.md` y nada más** (medido el 2026-09-29 y otra vez
el 2026-10-01, al cerrar `trabajo/guardias-claude`). `state check` (regla 5) no admite en `main`,
después del último tag `stable/*`, commits que toquen otra cosa: un arreglo de código encima de
`main` vuelve a poner la CI en rojo. Ese arreglo va por una rama corta, con su merge, su tag y su
commit de estado, y eso es otro cierre: necesita su propia orden de cierre. La rama que se estaba
cerrando no se borra hasta que la CI esté en verde.

## La primera vez con la puerta

Los hooks viven en `scripts/git-hooks/` y se COPIAN a `.git/hooks` con **un solo comando, desde la
raíz: `make hooks`**. Hay que ejecutarlo cada vez que cambia un hook. **Copia los hooks de la rama
EN LA QUE ESTÁS**, así que tras `trabajo/blindaje` va en esa rama, ANTES de `git checkout main`: en
`main`, antes del merge, instalaría los viejos. En ese primer cierre:

```
git branch --show-current
make hooks
```
→ **Puerta:** la rama es `trabajo/blindaje`, y `make hooks` lista `pre-commit` y `pre-merge-commit`.
Después, el ritual de siempre desde `git checkout main`. El merge pasa sin más, porque el último
commit de la rama ya se selló al hacerse.

Dos hechos de la puerta y de `main` que vivían en «Technical Debt» de `PROJECT_STATE.md` sin ser
deuda abierta, mudados tal cual el 2026-10-21 en `trabajo/previa-sesion-5` (PREVIA-SESION-5.md §6;
su texto y su condición, también en `docs/state/HISTORIA.md`):

- Hook local: tras cambiar `scripts/git-hooks/`, ejecutar `make hooks` (el 2026-09-07 la copia instalada no protegia `knowledge/corpus/fotogramas`; los tests de historial en CI son la garantia real).
- Proteccion de rama en GitHub activada el 2026-09-04 (sin force-push ni borrado de `main`); no exige
  checks previos porque el ritual hace merge local y push. Revisar si se anade `required_status_checks`
  cuando el merge pase por PR.
