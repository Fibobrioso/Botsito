# GRABADOR-SIN-BUCLE · El grabador de ticks no escribe sin límite ni se queda sin avanzar

> PLANTILLA: informe de la rama `trabajo/grabador-sin-bucle`. Estado: EN CURSO (el estado, también
> al final). El incidente, la base, la 0.0, la 0.1, el inventario, lo hecho por fase, la tabla de
> reglas del contrato con su mutación, la comparación con `main`, las desviaciones, «Lo que no se
> pudo medir o decidir», la CI, el revisor, «Para Aleks» y «Para la orden de cierre» se escriben
> aquí según avanza la rama.

Rama `trabajo/grabador-sin-bucle`, abierta el 2026-12-07 desde `main` en 83ac57f5 (el commit de
estado sobre el merge 9180f393 del tag `stable/F40g-kappa-una-particion`). Encargo:
`docs/encargos/trabajo-grabador-sin-bucle.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio.
Tag previsto al cerrar: `stable/F40h-grabador-sin-bucle` (no se crea en esta rama). La rama no
compila, no instala ni toca MetaTrader, y no lee ningún dato grabado.

## Base, comprobada con git al abrir (2026-12-07, 18:13 de la máquina)

- `git rev-parse --short main` = `83ac57f5`; `git rev-parse main origin/main` da dos veces
  `83ac57f5a9b5c81bba96f0b0bffc3ac6efd1dcac`.
- `git rev-parse "stable/F40g-kappa-una-particion^{commit}"` = `git rev-parse main^1` =
  `9180f3937a2b686b404975ada33ca28c5c22722e`; en origin, `refs/tags/stable/F40g-kappa-una-particion^{}`
  apunta al mismo commit.
- CI de `main` sobre su HEAD: check-run `python` en `completed` / `success`; la ejecución
  47933730029 tiene `headSha` 83ac57f5a9b5c81bba96f0b0bffc3ac6efd1dcac, `completed` / `success`.
- `git branch --list` solo daba `main`; `git ls-remote --heads origin "fix/*"`, vacío.
- `PROJECT_STATE.md` pesaba 24.302 bytes en `main`.

## Estado

EN CURSO.
