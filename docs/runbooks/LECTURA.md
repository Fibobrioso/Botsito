# Lectura: lo que no se abre aunque la guardia lo deje

El suelo de lectura que, hasta la rama que escribió este fichero, cada encargo copiaba a mano en su
sección LECTURA. Se lee **antes de leer nada**, porque es una regla escrita y no una barrera: que
la guardia de Claude Code no cubre parte de esta lista lo anota la deuda abierta de
`docs/state/DEUDA.md` que empieza por «HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037…»; para el resto
no se ha medido, y no se mide intentando abrirlo. Escrito en `trabajo/textos-de-infraestructura`
(D4 de su encargo).

## Para quién vale

Para la sesión; para todo subagente que lance (el `auditor-encargo`, el `revisor` y cualquier
otro, que lo leen antes que `CLAUDE.md`); y para los diagnósticos sin rama. A un subagente se le
pasa además, copiada entera, la LECTURA propia del encargo, si la trae.

## Lo que no se abre

- `docs/validation/HOLDOUT-EXPOSICIONES.md`: ni se abre ni se imprime ninguna de sus líneas,
  tampoco con `git show`. La fila propia se mira por su número de línea o con
  `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`. Para el revisor, el punto 7 de
  `.claude/agents/revisor.md` no se aplica a este fichero: vale solo su punto 3.
- Los ADR 0021, 0036, 0037, 0041, 0043, 0092 y 0099 de `docs/adr/`.
- `src/botsito/corpus/libro.py` y `tests/unit/test_guardia_claude.py`.
- Las líneas 39 a 119 de `tests/unit/test_puerta_holdout.py`. El tramo es el de hoy: si una rama
  cambia ese fichero, su encargo da el tramo nuevo.
- `knowledge/cases/meses_reservados.yaml` y `knowledge/spec/ambiguedades.yaml`. Del segundo, por
  qué está aquí lo dice la deuda abierta de `docs/state/DEUDA.md` que nombra ese fichero (la de la
  pregunta de A-56). Una rama de ambigüedades o de activación de una sesión, que lo necesita, lo
  abre solo si su encargo levanta este veto nombrándolo (abajo, «Quién manda»); a ella remiten
  `CLAUDE.md` («Ambiguedades»), `docs/runbooks/AMBIGUEDADES.md` y la skill `activar-sesion` (D4a
  de `trabajo/restos-de-textos`).
- De `docs/plan/HOJA-DE-RUTA.md`, las secciones «Marcador» y «Fechas fijas».
- De `docs/state/HISTORIA.md`, todo lo que no sea un tramo por número de línea o sus encabezados.

La lista es la de los encargos de F40k a F40m (`docs/encargos/trabajo-lectura-rejilla-h4.md`, hacia
las líneas 29 a 31) y la del encargo de `trabajo/textos-de-infraestructura`. Nadie abre esos
ficheros para comprobarla: por eso no se dice aquí qué lleva dentro cada uno.

## Cómo se mira sin abrir

- Por recuento: `grep -c`, `grep -l`, `wc -l`, que no imprimen líneas.
- Por número de línea, leyendo solo el tramo que hace falta.
- Las filas propias de `HOLDOUT-EXPOSICIONES.md`, con `git diff -U0` (el comando de arriba).
- Los `grep` y los listados nombran ficheros y tramos, no carpetas: un `grep` sobre `tests/unit`,
  `docs/adr` o `docs/validation` enteros alcanza a lo de la lista; si hace falta la carpeta, con
  `grep -l` o `grep -c`.

## Quién manda

Un encargo puede añadir restricciones a esta lista. Para levantar una tiene que nombrarla y decir qué
tramo se lee y para qué. Cuando haya que contrastar una regla con uno de los ADR de la lista, el
encargo dice qué sección se lee; si no lo dice, no se abre: se anota «sin contrastar: ADR vetado
por LECTURA.md» y lo decide el consultor. Así lo dicen también `CLAUDE.md` (el párrafo «Una
prohibicion escrita aqui que no salga de un ADR…»), el punto 2 del `auditor-encargo` y el paso 5
de `fase-cero` (D4b de `trabajo/restos-de-textos`; hasta entonces aquí decía «se pregunta antes de
abrirlo»).

## Si algo de la lista se abre por error

Se declara el mismo día en `docs/validation/HOLDOUT-EXPOSICIONES.md` y en el informe de la rama (o
del diagnóstico), sin copiar lo que se vio.

## De dónde sale

Es una regla del consultor, y no sale de un ADR: la escribieron sus encargos desde D5 de
`trabajo/cierre-escrito` y los que la siguieron. Dura hasta que una guardia la cubra; mientras
tanto, la única barrera es haberla leído.
