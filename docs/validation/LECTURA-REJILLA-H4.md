# LECTURA-REJILLA-H4 · La lectura de R6a.8: el lector pre-registrado sobre el journal real de la demo

> PLANTILLA: informe de la rama `trabajo/lectura-rejilla-h4`. Estado: EN CURSO («Estado», al
> final). La base, la 0.0, el inventario 0.1, el auditor 0.2, F1, la parada de la copia, la pasada
> previa, el veredicto del lector, las dos frases de `mql5/JOURNAL.md`, «El encargo, punto por
> punto», las negativas de la guardia, las desviaciones, «Lo que no se pudo medir o decidir», «Para
> la orden de cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/lectura-rejilla-h4`, abierta el 2026-12-10 desde `main` en 396368b2 (el commit de
estado sobre el merge ad8f5de6 del tag `stable/F40l-copia-del-journal`). Encargo:
`docs/encargos/trabajo-lectura-rejilla-h4.md`, recibido a las 10:20 de Lima (`date`). Tramo: «R6a ·
La capa de MT5 que no decide operaciones (ADR-0082)». Riesgo: medio. Tag previsto al cerrar:
`stable/F40m-lectura-rejilla-h4` (no se crea en esta rama).

## Base, comprobada con git al abrir (2026-12-10, a las 10:20 de Lima por `date`)

- `git rev-parse main origin/main`: `396368b2cec47d0ac5dedd2c14b9ae9b0ad10367` las dos veces;
  `git status --short`, vacío (tras `git fetch origin`).
- `git rev-parse "stable/F40l-copia-del-journal^{commit}"` = `git rev-parse main^1` =
  `ad8f5de6dd9e0057c17879c775573c0fa458fcc1`; en origin (`git ls-remote --tags`: el tag anotado
  02e57d3d, el mismo que en local).
- CI de `main` sobre 396368b2: `gh run view 48565824802` da `ci`, `main`, headSha
  `396368b2cec47d0ac5dedd2c14b9ae9b0ad10367`, `completed` / `success`; la API de check-runs con el
  sha literal, `python completed success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.107 bytes (`wc -c`); `docs/state/DEUDA.md`: 90 viñetas
  (`grep -c '^- '`), las que esperaba el encargo.
