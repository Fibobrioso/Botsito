# CIERRE-ESCRITO · La fase 0 que no para, la 0.0, la orden de cierre como llega y HOLDOUT sin filas ajenas

> PLANTILLA: informe de la rama `trabajo/cierre-escrito`. Estado: EN CURSO. La base, la 0.0, lo
> que fijan los tests, el inventario 0.2, lo hecho por fase, los tests nuevos, «El encargo, punto
> por punto», las negativas de la guardia, las desviaciones, «Lo que no se pudo medir o decidir»,
> «Para Aleks», «Para la orden de cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/cierre-escrito`, abierta el 2026-12-09 desde `main` en 31f6b740 (el commit de
estado sobre el merge 9327f6fa del tag `stable/F40j-deuda-a-su-fichero`). Encargo:
`docs/encargos/trabajo-cierre-escrito.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio.
Tag previsto al cerrar: `stable/F40k-cierre-escrito` (no se crea en esta rama). La rama no lee
material del trader.

## Base, comprobada con git al abrir (2026-12-09, 12:46 de Lima por `date`)

- `git rev-parse main origin/main`: `31f6b7401ba56b71485d5df5d3df27a7c95d2315` las dos veces;
  `git status --short`, vacío.
- `git rev-parse "stable/F40j-deuda-a-su-fichero^{commit}"` = `git rev-parse main^1` =
  `9327f6fa7a1e95c3228cb240a92e5b13edd6f9d0`; en origin (`git ls-remote --tags`: el tag anotado
  1ca22299).
- CI de `main` sobre 31f6b740 (API de check-runs, sha literal): `python completed success`, run
  48358358120 (el del mensaje final del cierre de F40j).
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.091 bytes (`wc -c`); `docs/state/DEUDA.md`: 86 viñetas
  (`grep -c '^- '`).

## Estado

EN CURSO.
