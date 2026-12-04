# F17-CORRIDA-HISTORIAL · la primera corrida del historial de F17 en una prueba gratuita de FTMO

> PLANTILLA: informe de la rama `trabajo/f17-corrida-historial`. Estado: EN CURSO (el estado, también
> al final). La base, la fase 0 (0.0) con su evidencia, el auditor, cada fase con lo medido, el uso
> del plan, las desviaciones, «Lo visto», «Para la orden de cierre» y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/f17-corrida-historial`, abierta el 2026-12-03 desde `main` en e18477df (el commit de
estado sobre el merge 58c29738 del tag `stable/F39z-xdist-make-check`). Encargo:
`docs/encargos/trabajo-f17-corrida-historial.md`. Tramo: R4 (R4.7 de `docs/plan/HOJA-DE-RUTA.md`, que
depende de F17, A.5). Riesgo: medio. Tag previsto al cerrar: F40a (no se crea en esta rama).

## La base, comprobada al abrir (2026-12-03)

- `git rev-parse main origin/main` → `e18477dff56cbf6ca92835c9acfa3b225f9bb6ef` dos veces; `git status
  --short` vacío.
- `git rev-parse "stable/F39z-xdist-make-check^{commit}" main^1` → `58c2973834f8…` dos veces; la
  última línea `- Tag: ` de HISTORIA es `stable/F39z-xdist-make-check`, y `git ls-remote --tags
  origin` lo da (objeto tag `ff4c7b0b…`).
- `gh run view 47246608414 --json status,conclusion,headSha,headBranch` → `e18477df…`, `main`,
  `completed`, `success`.
- `git branch --list -a` → solo `main` (y `origin/main`); `git ls-remote --heads origin` → solo
  `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 23774.

## Estado

EN CURSO.
