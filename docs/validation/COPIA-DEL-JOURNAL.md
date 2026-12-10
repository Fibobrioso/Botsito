# COPIA-DEL-JOURNAL · El lector de la rejilla H4 frente a una copia mal hecha, y su pasada previa

> PLANTILLA: informe de la rama `trabajo/copia-del-journal`. Estado: EN CURSO. La base, la 0.0, lo
> que fijan los tests, el inventario 0.2, lo hecho por fase, los tests nuevos con su rojo o su
> mutación, el caso de regresión byte a byte, mypy, «El encargo, punto por punto», las negativas de
> la guardia, las desviaciones, «Lo que no se pudo medir o decidir», «Para Aleks», «Para la orden de
> cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/copia-del-journal`, abierta el 2026-12-09 desde `main` en e785ac01 (el commit de
estado sobre el merge fdd9e6d6 del tag `stable/F40k-cierre-escrito`). Encargo:
`docs/encargos/trabajo-copia-del-journal.md`, recibido a las 20:33 de Lima (`date`). Tramo: «R6a ·
La capa de MT5 que no decide operaciones (ADR-0082)». Riesgo: medio. Tag previsto al cerrar:
`stable/F40l-copia-del-journal` (no se crea en esta rama). La rama no lee material del trader ni
ningún journal real: todo con journals sintéticos.

## Base, comprobada con git al abrir (2026-12-09, justo después de las 20:33 de Lima por `date`)

- `git rev-parse main origin/main`: `e785ac013ac4d108e81482c0918a19d303f9a3c2` las dos veces;
  `git status --short`, vacío (tras `git fetch origin`).
- `git rev-parse "stable/F40k-cierre-escrito^{commit}"` = `git rev-parse main^1` =
  `fdd9e6d6ef604bf324ffe0f14f197686ae09ba79`; en origin (`git ls-remote --tags`: el tag anotado
  7f93aae6, el mismo que en local).
- CI de `main` sobre e785ac01 (API de check-runs con el sha literal, por `gh api`): `python completed
  success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.050 bytes (`wc -c`); `docs/state/DEUDA.md`: 86 viñetas
  (`grep -c '^- '`), las que esperaba el encargo.

## Estado

EN CURSO.
