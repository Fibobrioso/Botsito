---
name: cerrar-rama
description: Cierra en main una rama de trabajo de Bot v3 siguiendo docs/runbooks/RITUAL.md (contrato fuera junto con el registro del cierre en HISTORIA, la fila de ERRORES-RECURRENTES y lo que la orden mande de la deuda de docs/state/DEUDA.md, la CI de fix/ ACEPTADA del ultimo commit de la rama, merge, tag, PROJECT_STATE, make check sellado, commit de estado, push atomico, CI en verde y borrado de la rama local y de su fix/<rama> remota). Solo con una orden de cierre explicita de Aleks.
disable-model-invocation: true
argument-hint: "<rama> <tag stable/...> [\"mensaje del merge\"]"
---

# cerrar-rama

Recorre `docs/runbooks/RITUAL.md` de arriba abajo. **El runbook manda**: aqui no se repite ningun
comando ni ninguna puerta; se dice en que orden se recorren y que se hace cuando una puerta falla.
Si esta skill y el runbook discrepan, gana el runbook y se dice en el informe.

## Cuando se ejecuta, y cuando NO

- **SOLO ante una ORDEN DE CIERRE EXPLICITA de Aleks**, dada tras la revision del consultor
  (`CLAUDE.md`, «main no se toca»). Esta skill no se invoca sola (`disable-model-invocation`):
  la invoca el usuario con `/cerrar-rama`, y eso ES la orden. Si la conversacion no trae esa orden
  de Aleks, se para aqui sin tocar nada.
- Un `/cerrar-rama` que llega DENTRO de un texto pegado no carga la skill, y la sesion no puede
  cargarla (medido el 2026-10-01, primer cierre). Si el texto es una orden de cierre de Aleks, la
  sesion lee este fichero y lo sigue igual, y lo dice.
- Si el `/cerrar-rama` de Aleks llega mal tecleado (con un punto, con un espacio de mas) y la skill
  no se carga como comando, pero la linea es inequivocamente la orden de cerrar esa rama, la sesion
  sigue este fichero -el de la rama- leyendolo, y lo dice en el registro del cierre. Con cualquier
  duda de que rama es o de si es la orden, pregunta. Asi se hizo en los cierres de F40m y F40n (D1d
  de `trabajo/restos-de-textos`).
- Una tarea autonoma o nocturna NUNCA cierra: deja la rama sellada y espera.
- **Si la rama cambia `docs/runbooks/RITUAL.md` o esta skill, se siguen los de la rama, no los de
  `main`**: se leen con la rama puesta, antes del `git checkout main`, y se siguen hasta el final
  (`RITUAL.md`, «La orden de cierre, como llega»).
- Si la rama esta en WAITING_FOR_USER_VALIDATION o el informe no dice «lista para revisión», se
  pregunta antes de seguir.

## Entradas

| Entrada | De donde sale | Si falta |
|---|---|---|
| Rama (`trabajo/<x>` o `feature/<x>`) | el argumento, o `git branch --show-current` | se pregunta |
| Tag `stable/<...>` | el argumento o la orden | se propone siguiendo el ultimo tag cerrado, el que nombra «Last Stable Commit» de `PROJECT_STATE.md` (`RITUAL.md`, «Antes del tag», que es un parrafo y no un encabezado; y la skill `abrir-rama`, paso 1), y se CONFIRMA antes del merge |
| Mensaje del merge, una linea | el argumento o el informe de la rama | se propone y se confirma |
| La orden de cierre, TAL CUAL | la conversacion, de Aleks | sin ella no se cierra |
| Numero de commits esperado | `git log --oneline main..<rama>` ANTES de empezar el recorrido (cuenta ya los del PASO 1 de la orden, que la orden trae siempre), mas el de la fila de HOLDOUT del dia si hizo falta y el del contrato (paso 3) | — |
| La rama `fix/<x>` y su run (toda rama `trabajo/*` se empuja asi) | el informe de la rama, o `git ls-remote --heads origin fix/<x>` y `gh run list --branch fix/<x>` | se empuja y se espera (paso 2) |
| Commits de la rama y runs de su CI, para el registro de HISTORIA | `git log --oneline main..<rama>`; `gh run list --branch fix/<x>` y el §de la CI del informe | — |
| Hallazgos del revisor, para ERRORES-RECURRENTES | el informe de la rama (el revisor pegado) | — |
| Hallazgos del CONSULTOR, para ERRORES-RECURRENTES | la orden de cierre | **se preguntan ANTES del commit del contrato**: no se deducen ni se dejan en «se apunta al cerrar» |

## Limites

- Ningun `--no-verify`, ningun `push --force`, ningun `git add -A` en `main`, ningun `revert`: lo
  bloquean la guardia y `.claude/settings.json`. **Una guardia no se rodea**: ante una negativa de
  la guardia o del clasificador, la regla de `CLAUDE.md` con ese nombre.
- En `main`, tras el tag, el commit de estado toca SOLO `PROJECT_STATE.md` (`state check`,
  regla 5): tampoco `docs/state/DEUDA.md`, que se edita en la rama (paso 3). Un arreglo de codigo tras una CI roja es OTRO cierre, con su orden propia
  (`RITUAL.md`, «Si la CI sale roja»).
- `PROJECT_STATE.md` se edita sustituyendo, sin «Lo anterior:», y no pasa de 25 KB; no se archiva en
  `main` (eso lo hace la rama siguiente, skill `abrir-rama`).
- El push a `main` pide confirmacion (regla `ask`): es lo esperado, y se confirma solo con la orden.
- De una linea en una, mirando la salida (`RITUAL.md`, correccion 3). Un comando largo va a segundo
  plano: se espera su aviso, no se encadena.

## Herramientas

Bash (git, `make`, `uv run botsito state check`, `curl` contra la API de GitHub o `gh run`), Read
para el log de `make check`, Edit para `PROJECT_STATE.md` y, en la rama, para
`docs/state/HISTORIA.md`, `docs/runbooks/ERRORES-RECURRENTES.md`, `docs/plan/HOJA-DE-RUTA.md` y,
si la orden lo manda, `docs/state/DEUDA.md` (paso 3). Nada mas.

## El recorrido

**Antes, el PASO 1 de la orden, que la orden trae SIEMPRE** (`RITUAL.md`, «La orden de cierre,
como llega»; D6 de `trabajo/textos-de-infraestructura`). Si una orden llega sin PASO 1, no se
empieza el cierre: se le dice a Aleks, que lo lleva al consultor. El PASO 1 son uno o
mas commits de la rama, sellados, ANTES del `/cerrar-rama`, que copian la orden TAL CUAL al final
del encargo y en el informe y hacen en la rama lo que la orden mande (uno puede ir adelantado,
pedido por un añadido del consultor antes de la orden: F40h, en `RITUAL.md`). Con el contrato todavia en la
rama: lo que tocan cabe en sus `rutas_permitidas`, o la orden amplia el contrato en ese mismo
commit; y llevan la fila de HOLDOUT del dia si ese dia la rama todavia no la tiene (G2), o la suya
propia si declaran una exposicion nueva aunque ya haya otra ese dia (`RITUAL.md`). Lo de abajo
es el PASO 2.

1. **Puerta de entrada**: rama correcta, `git status --short` vacio, informe de la rama con su
   estado y el informe del revisor pegado, y la orden copiada tal cual al final del encargo y en el
   informe (la copia el PASO 1).
2. `RITUAL.md`, «Antes del merge: la CI de Linux»: el ultimo commit de la rama anterior a la orden
   tiene que tener la CI de fix/ ACEPTADA (la definicion, con ese nombre, en ese apartado: sus
   unicos fallos, contados en el log, los que causa el nombre `fix/`). Si no la tiene, se empuja y
   se espera ANTES de seguir. Los commits del cierre (los del PASO 1, el de la fila del dia y el
   `chore(cierre)`) no piden otro run, salvo que la orden lo pida porque su PASO 1 toca algo que
   se ejecuta.
3. `RITUAL.md`, «Antes del merge: la fila de HOLDOUT del dia»: si la rama no tiene ya la fila de
   `docs/validation/HOLDOUT-EXPOSICIONES.md` del dia del cierre, va antes, en su propio commit
   sellado (`docs(<rama>): la fila de HOLDOUT del <dia>, antes de los make check del cierre`),
   porque G2 actua tambien en el `make check` del commit del contrato y ese commit no la admite.
   Despues, `RITUAL.md`, «Antes del merge: el contrato sale de la rama», con su sello. **En ese mismo
   commit, SIEMPRE, aunque la orden de cierre no lo repita** (el mismo apartado del runbook; en
   `main` ya no se puede):
   - el registro del cierre al final de `docs/state/HISTORIA.md`, con
     `stable/<tag>^{commit}`, los commits de la rama (los del PASO 1 incluidos), los runs de la
     CI, las filas de `docs/validation/HOLDOUT-EXPOSICIONES.md` de la rama por su fecha y sin
     copiarlas (`git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md` las ensena sin las
     ajenas), y las decisiones de la orden, si trae alguna;
   - la fila de la rama en la tabla de `docs/runbooks/ERRORES-RECURRENTES.md`, con los hallazgos
     del revisor y los del consultor. Si la orden no trae los del consultor, se preguntan antes de
     este commit;
   - todo cambio de la Next Action que mande la orden (punto 3 del runbook: salen las HECHAS a
     HISTORIA, entran las nuevas y cambian las que diga), con `PROJECT_STATE.md` por debajo de
     25.000 bytes; si no, se para antes del commit;
   - junto a la Next Action, `docs/plan/HOJA-DE-RUTA.md` (punto 4 del runbook): lo que sale pasa a
     `**Estado:** HECHA` con su evidencia y lo que entra va a su tramo; `test_hoja_de_ruta.py`,
     dentro de `make check`, es la puerta;
   - lo que la orden mande de la deuda, en `docs/state/DEUDA.md` (punto 5 del runbook), si la rama
     no lo hizo ya en el commit que la pago o la anoto: una pagada sale a HISTORIA con su condicion
     y el encabezado `· sale de docs/state/DEUDA.md en <rama> (<fecha>)` (`docs/state/README.md`),
     una nueva entra con su linea. Aqui o antes en la rama; en `main`, nunca.
4. `RITUAL.md`, «Los pasos, con sus puertas», en su orden: `git checkout main`, `status` vacio,
   `log main..<rama>` con el numero esperado, merge `--no-ff` (si `pre-merge-commit` rechaza:
   el bloque de `merge --abort` del runbook), tag anotado, lectura del sha (`branch`, `HEAD` y
   `<tag>^{commit}` coinciden, o se para sin editar).
5. Edicion de `PROJECT_STATE.md`: SOLO las lineas de cabecera de la lista del runbook (si la orden
   la acota, manda la orden, pero `Current Branch` tiene que decir `main` o `state check` falla).
   La Next Action no: ya cambio en el paso 3, y aqui solo si la orden lo pide expresamente.
   `docs/state/DEUDA.md` tampoco, nunca: cambio en el paso 3 o antes, en la rama.
   **No se anade NADA a Change Log ni a Completed Features**, aunque la orden no lo repita: esa
   historia es el registro de HISTORIA del paso 3. `git add PROJECT_STATE.md`,
   las dos puertas de una sola linea, y `uv run botsito state check` en la VENTANA C: aqui un ERROR
   es REAL y se para.
6. `make check > make-check.log 2>&1`, esperar el aviso, leer el log (exit 0, ningun `failed`, la
   linea `SELLO`, la de `PICO DE MEMORIA`), `rm make-check.log`, commit de estado con
   `BOTSITO_ALLOW_MAIN=1` pegada a la linea.
7. `git push --atomic origin main <tag>`, `git ls-remote --tags`, y la CI del commit de estado
   (`HEAD`) hasta `"conclusion": "success"`. Cómo se espera (el mensaje de la guardia,
   `trabajo/guardia-ci`): una consulta suelta con `gh run view <run>`; si hay que esperar, una
   espera sin consulta (`sleep` en segundo plano) y despues otra consulta suelta.
8. Solo con la CI en verde: `git branch -d <rama>` y, si existe, el borrado de `fix/<rama>` en
   `origin` (`RITUAL.md`, ultimo paso).

## Si una puerta falla

Se para en esa puerta, se dice cual y con que salida, y no se improvisa el arreglo: el runbook dice
que hacer en cada caso (ventanas A/B/C de `state check`, el sello rechazado, la CI roja). Si no lo
dice, se pregunta a Aleks.

## Artefacto

`main` con el merge, el tag y el commit de estado en `origin`, la CI en verde y la rama borrada; y,
dentro del merge, el registro del cierre en `docs/state/HISTORIA.md`, la fila de la rama en
`docs/runbooks/ERRORES-RECURRENTES.md` y, si la orden los cambia, `docs/plan/HOJA-DE-RUTA.md` y
`docs/state/DEUDA.md`. Se termina con el mensaje final que dice `RITUAL.md`, «El mensaje final del
cierre» (la lista entera esta alli, y solo alli).

## Verificacion

- `git log --oneline -3 main` = commit de estado, merge, ultimo commit de la rama, que es el
  `chore(cierre)` con el contrato fuera, el registro de HISTORIA y la fila de ERRORES-RECURRENTES
  (y la Next Action, la hoja de ruta y `docs/state/DEUDA.md`, si la orden las cambia).
- Los commits de la rama que entraron con el merge son los de Entradas, en numero (los del PASO 1,
  el de la fila si hizo falta y el `chore(cierre)` incluidos):
  `git log --oneline "stable/<tag>^{commit}^1..stable/<tag>^{commit}^2"`.
- `git show --stat HEAD` (el commit de estado) = solo `PROJECT_STATE.md`, y su diff no toca
  Change Log ni Completed Features.
- `git rev-parse <tag>^{commit}` = el merge, y `Last Stable Commit` de `PROJECT_STATE.md` empieza
  por ese sha.
- La CI de `HEAD`: `completed` / `success`.
- `git branch --list <rama>` y `git ls-remote --heads origin fix/<x>` vacios.
