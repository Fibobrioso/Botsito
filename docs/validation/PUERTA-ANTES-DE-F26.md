# PUERTA-ANTES-DE-F26 · La puerta del holdout, sin sus tres huecos, antes de la primera pregunta

> PLANTILLA: informe de la rama `trabajo/puerta-antes-de-f26`. Estado: EN CURSO (el estado,
> también al final). La base, la 0.0, el inventario, lo hecho por fase, la tabla de tests, la
> comparación con `main`, las desviaciones, «Lo que no se pudo medir o decidir», la CI, el revisor
> y «Para la orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/puerta-antes-de-f26`, abierta el 2026-12-08 desde `main` en f373c298 (el commit de
estado sobre el merge 9ebdc0fa del tag `stable/F40h-grabador-sin-bucle`). Encargo:
`docs/encargos/trabajo-puerta-antes-de-f26.md`. Tramo: R5. Riesgo: medio. Tag previsto al cerrar:
`stable/F40i-puerta-antes-de-f26` (no se crea en esta rama). La rama no abre material ni ejecuta
`kit kappa --incluir-holdout` sobre el repo real.

## Base, comprobada con git al abrir (2026-12-08)

- `git rev-parse main origin/main`: `f373c298d56362fd644167fe07fcad0e242e3568` las dos veces; el
  árbol, limpio.
- `git rev-parse "stable/F40h-grabador-sin-bucle^{commit}"` = `git rev-parse main^1` =
  `9ebdc0fa2f052b3d91b69ce91bb89ac4542d30e7`; en origin (`git ls-remote --tags`: el tag anotado
  f7f375c9 y su `^{}` 9ebdc0fa).
- CI de `main` sobre f373c298 (API de check-runs, sha literal): `python completed success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin` de `fix/*`, `trabajo/*` y
  `feature/*`: vacío.
- `PROJECT_STATE.md` en `main`: 24.585 bytes.

## Estado

EN CURSO.
