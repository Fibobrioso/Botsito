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

## Estado

EN CURSO.
