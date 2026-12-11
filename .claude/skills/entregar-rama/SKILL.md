---
name: entregar-rama
description: Deja una rama de Bot v3 «lista para revision» -repaso del encargo punto por punto, make check sellado, la CI de fix/ ACEPTADA del ultimo commit (toda rama trabajo/* se empuja como fix/<rama>), informe completo con su estado, revisor con su alcance y su informe pegado- y da a Aleks el resumen final. Usala cuando el trabajo de una rama esta hecho y el encargo termina en «Rama lista para revision, NO cerrada».
argument-hint: "<rama>"
---

# entregar-rama

El final de toda rama, en un solo recorrido. No cierra nada: el cierre es `cerrar-rama`, y solo con
orden de Aleks. Las reglas viven en `CLAUDE.md`, `docs/runbooks/RITUAL.md` («Antes del merge: la CI
de Linux», donde esta la definicion de la CI de fix/ ACEPTADA) y `.claude/agents/revisor.md`; aqui
solo el orden y las puertas. La fila de la rama en
`ERRORES-RECURRENTES.md` NO se escribe aqui: la escribe `cerrar-rama`.

## Entradas

| Entrada | De donde sale | Si falta |
|---|---|---|
| El encargo y las respuestas del consultor | `docs/encargos/<rama con - en lugar de />.md` (al final) y el informe | — |
| El informe | el `artefacto` de `contrato.yaml` | se pregunta |
| El run de `fix/<x>` del ultimo commit | `gh run list --branch fix/<x>` | se empuja (paso 7): toda rama `trabajo/*` lo tiene, toque o no la plataforma (D5 de `trabajo/textos-de-infraestructura`) |
| El alcance del revisor | el encargo («Pasa el revisor ... con este alcance») | los dos ejes de siempre |

## Limites

- Ningun commit sin sello; nunca `--no-verify`; nada se reescribe para que una guardia no lo vea.
- **Una desviacion no declarada es un defecto**, aunque el resultado sea mejor: todo lo hecho de
  otra forma o de mas se declara en el informe con su porque.
- El informe no afirma nada que no muestre (`fichero:linea`, comando y salida, o hash). Sus horas
  salen de `date`, en su propia llamada, no de memoria ni estimadas.
- **De `docs/validation/HOLDOUT-EXPOSICIONES.md` solo se mira la fila propia**: con
  `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`, que ensena solo lo que la rama
  anade (y, en la cabecera de cada trozo, como contexto, la ultima linea anterior que empieza por
  letra, que es de prosa: nunca una fila, que empieza por `|`), o por su numero de linea. Nunca un
  Read del fichero, un `grep` que imprima filas ni un `git diff` sin `-U0`, cuyo contexto por
  defecto imprime filas ajenas: en `trabajo/deuda-a-su-fichero` se imprimieron asi dos veces, una
  con un `grep` y otra con el `git diff` sin `-U0` que se le dio al revisor
  (`docs/validation/DEUDA-A-SU-FICHERO.md`, desviaciones 1 y 7). El comando que se le pasa a un
  subagente va entero y con `-U0` (D5 de `trabajo/cierre-escrito`).
- Una rama `trabajo/<x>` se empuja como `fix/<x>`, SIN tocar la local, con la forma exacta de
  `RITUAL.md`. Una `feature/*` ya dispara la CI con su nombre.
- **Si la guardia o el clasificador niegan algo, un push incluido**, vale la regla de `CLAUDE.md`
  («Una guardia no se rodea»). Sin forma propuesta ni nada dicho por el encargo, vale su letra d),
  que esta skill no repite: dos salidas y ninguna mas, renunciar a la medida o parar con el
  comando exacto para Aleks, que lo lanza con «!» como dice esa letra.
- **Si la rama cambia el `Makefile`** (un caso particular de esa letra d): la guardia de Claude
  Code no deja ejecutar ningun `make` (sus recetas son codigo sin revisar: medido en
  `trabajo/entorno-code`): ese `make check` lo lanza Aleks con «!», y se dice en el informe. Antes
  de que lo lance, el consultor ve el diff del `Makefile`, como manda esa letra d) para un guion
  nuevo o cambiado en la rama (D2 de `trabajo/restos-de-textos`).
- El codigo de `main` se prueba en un clon `--detach` (skill `comparar-con-main`), nunca con un
  checkout en el repo real.

## Herramientas

Bash (git, `make check`, `gh run list` / `gh run view <run> --log-failed` o la API de check-runs
de GitHub con el sha escrito tal cual), Read, Edit para el informe, y el subagente `revisor`.

## El recorrido

1. **Repaso del encargo contra lo hecho.** Parte el encargo, y cada respuesta del consultor, en
   requisitos numerados (cada fase, cada viñeta, cada «test que rompe», cada «NO cambia»). Para
   cada uno: Hecho / Parcial / No hecho / Hecho de otra forma, con evidencia. Lo Parcial y lo No
   hecho se terminan o se declaran con su motivo ANTES de seguir. Esa tabla va al informe
   («El encargo, punto por punto»).
2. **Lo que NO cambia**: `git diff --stat main...HEAD` contra la lista del encargo; un fichero que
   no debia tocarse es un bloqueo. `uv run python scripts/contrato_rama.py` en verde, que desde
   `trabajo/guardias-holdout` (G2) exige tambien, en una rama `trabajo/*`, la fila de
   `docs/validation/HOLDOUT-EXPOSICIONES.md` del dia que nombre la rama, ESTADIADA: su salida trae
   `CONTRATO:` y `G2: fila de HOLDOUT-EXPOSICIONES del <hoy> para <rama>, estadiada` (en `feature/`
   G2 no actua y esa linea no sale). Si es un dia nuevo, la fila
   se escribe y se estadia antes (`docs/runbooks/CONTRATO-DE-RAMA.md`, «Que comprueba
   `make check`, y que no»). Si la rama cambio el propio guion, la guardia lo niega suelto: vale la
   linea de `make-check.log` (respuesta del consultor a la PARADA final de
   `trabajo/guardias-holdout`, punto 4).
3. **Tests que rompen a proposito**: cada uno que pida el encargo, demostrado fallando con el codigo
   de `main` (skill `comparar-con-main`) y pasando con el de la rama; comando y salida al informe.
4. **Informe completo**: fase 0, PARADAS y respuestas tal cual, lo hecho por fase, desviaciones,
   exposiciones declaradas (o «ninguna»), regresion con hashes si la hubo, y `## Estado` sin
   «EN CURSO». Las negativas de la guardia van en una seccion propia, «Negativas de la guardia»,
   escrita en el momento y no al final: cada una con su hora (`date`), el comando negado, lo que
   dijo la guardia y lo que se hizo. Y, preparadas para el commit del contrato del cierre
   (`RITUAL.md`, puntos 3 a 5), las lineas de la Next Action que salen, entran o cambian, las
   entradas de `docs/plan/HOJA-DE-RUTA.md` que cambian (p. ej. la de la rama, HECHA) y las lineas
   de `docs/state/DEUDA.md` que la orden de cierre tendria que sacar o meter: antes de la orden no
   se tocan, y despues van al `chore(cierre)`, que tambien es un commit de la rama.
   La deuda que la propia rama paga o anota es otra cosa: se edita en `docs/state/DEUDA.md` en el
   commit que la paga o la anota (con la ruta en el contrato), y NUNCA en el commit de estado de
   `main` (`state check`, regla 5; `docs/state/README.md`).
5. **Tamaño de `PROJECT_STATE.md`**: `wc -c PROJECT_STATE.md`; el tope es el de
   `tests/unit/test_project_state.py`, y el saldo de bytes de la rama o el tope que fije el
   encargo, si fija alguno.
6. **Sello y commit**: `git add` de los ficheros nombrados, `uv run botsito knowledge validate` si
   se toco `knowledge/`, `uv run botsito state check` si el commit anade o quita funciones de test
   (el recuento de «Tests Currently Passing» de `PROJECT_STATE.md` falla al FINAL de `make check`),
   `make check > make-check.log 2>&1`, esperar, leer el log (exit 0, ningun `failed`, la linea
   `SELLO`), commit. Si este `make check` empieza en un dia sin la fila de
   `docs/validation/HOLDOUT-EXPOSICIONES.md` de la rama (al volver aqui desde los pasos 7 u 8, o
   pasada la medianoche), la fila se escribe y se estadia ANTES: en `trabajo/*`, G2 no sella sin ella.
7. **CI de Linux por `fix/<x>`, en toda rama `trabajo/*`** (`RITUAL.md`, «Antes del merge: la CI de
   Linux»): `git push origin trabajo/<x>:refs/heads/fix/<x>`,
   esperar el run (como dice el mensaje de la guardia, `trabajo/guardia-ci`: una consulta suelta
   con `gh run view <run>`; si hay que esperar, una espera sin consulta (`sleep` en segundo plano)
   y despues otra consulta suelta) y anotar numero, commit y resultado: con
   `gh run list --branch fix/<x>`, o por
   la API de check-runs con el sha de 40 caracteres escrito tal cual (las ordenes de cierre del
   consultor, `docs/state/HISTORIA.md`), que vale tambien si el clasificador niega lo otro; el
   log de un fallo, con `gh run view <run> --log-failed`. El run tiene que ser la CI de fix/
   ACEPTADA (la definicion, en `RITUAL.md`): sus unicos fallos, contados en ese log, los que causa
   el nombre `fix/` (hoy uno, test_state_check_ok_on_real_repo de `tests/unit/test_cli.py`); el run
   sale `failure` igual, y no se dice «en verde». Cualquier otro fallo se arregla en la rama y se
   vuelve al paso 6. Un run cancelado, sin pasos o roto en el paso de ffmpeg no es resultado: se
   relanza como dice `RITUAL.md`. El run que cuenta es el del ULTIMO commit.
8. **Revisor**, con el informe ya terminado: lanzar el subagente `revisor` con la rama y el alcance
   del encargo, con la LECTURA propia del encargo copiada entera, si la trae (el agente lee por su
   cuenta `docs/runbooks/LECTURA.md`, antes que `CLAUDE.md`), y con el comando para ver las filas
   de la rama en HOLDOUT-EXPOSICIONES escrito entero y con `-U0` (Limites). Pegar su informe al final del de la rama TAL CUAL, salvo lo que cite de un tramo no
   citable, que se retira diciendo cuantas retiradas. Cada hallazgo **bloquea** o **importa** se
   arregla o se contesta en «Lo que se hizo con los hallazgos del revisor», uno por uno; si se
   arreglo algo, se vuelve al paso 6 y al 7.
9. **Ultimo commit sellado** y el ultimo push a `fix/<x>`, con la CI de fix/ ACEPTADA de ese commit,
   que va en el mensaje final y no en el informe (abajo).
10. **Frase final** del informe y del mensaje: «Rama lista para revisión, NO cerrada.»

## El mensaje final a Aleks

Cabe en una pantalla, en este orden:
- commits de la rama (sha corto y de que tratan);
- runs de la CI de `fix/<x>` (numero, commit, fallos contados en el log, y si es la CI de fix/
  ACEPTADA), y los cancelados o relanzados. El del ultimo commit, el de la entrega, va solo aqui:
  el informe no puede llevarlo, porque va dentro de ese commit; el PASO 1 de la orden de cierre lo
  comprueba y lo anade al informe (`RITUAL.md`, «La orden de cierre, como llega»; D5 de
  `trabajo/restos-de-textos`);
- el encargo: N requisitos, cuantos hechos, y las desviaciones declaradas en una linea cada una;
- el revisor: cuantos bloquea / importa / menor, y que se hizo;
- lo que pide decidir al consultor, si algo;
- «Rama lista para revisión, NO cerrada.»

## Verificacion

- `git status --short` vacio y el ultimo commit sellado.
- El informe tiene «El encargo, punto por punto», el informe del revisor, sus respuestas y `## Estado`.
- El ultimo run de `fix/<x>` es del ultimo commit de la rama y es la CI de fix/ ACEPTADA.
