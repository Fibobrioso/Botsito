# XDIST-MAKE-CHECK · pytest-xdist en el paso test de make check (G.4)

> PLANTILLA: informe de la rama `trabajo/xdist-make-check`. Estado: EN CURSO (el estado, también al
> final). La base, la apertura, la fase 0 (0.0), las condiciones de medida, la tabla de corridas, las
> líneas DURACION y PICO de cada make check, el criterio punto por punto, lo que negó la guardia, las
> desviaciones y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/xdist-make-check`, abierta el 2026-12-03 desde `main` en 51f33d33 (el commit de estado
sobre el merge ed4f45e2 del tag `stable/F39y-preparacion-sesion-9`). Encargo:
`docs/encargos/trabajo-xdist-make-check.md`. Tramo: «Carril: guardias y deuda» (G.4 de
`docs/plan/HOJA-DE-RUTA.md`). Riesgo: medio. Tag previsto al cerrar: F39z (no se crea en esta rama).

Esta rama no mira material: ningún fotograma ni transcripción.

## La base, comprobada al abrir (2026-12-03)

- `git rev-parse main origin/main` → `51f33d337f44370e3872d722d434f3795992336a` dos veces; `git status
  --short` vacío.
- `git rev-parse "stable/F39y-preparacion-sesion-9^{commit}" main^1` → `ed4f45e2c1bd…` dos veces; la
  última línea `- Tag: ` de HISTORIA es `stable/F39y-preparacion-sesion-9`, y `git ls-remote --tags
  origin` lo da (objeto tag `e51dc7d8…`).
- `gh run view 47146842634 --json headSha,status,conclusion` → `51f33d33…`, `completed`, `success`.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 23485.

## Estado

EN CURSO: apertura.
