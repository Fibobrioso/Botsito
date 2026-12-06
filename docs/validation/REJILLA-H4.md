# REJILLA-H4 · la apertura de las velas H4 del servidor en el journal v3 (R6a.8)

> PLANTILLA: informe de la rama `trabajo/rejilla-h4-servidor`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0 y los datos verificados, el auditor, la línea base, cada fase con cómo se
> vio rojo cada test, el criterio, la compilación y las pruebas de la mañana, el .ex5 instalado, las
> primeras líneas del journal de la demo, las dos CI, el revisor, las desviaciones, lo que no se pudo
> medir o decidir y «Para la orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/rejilla-h4-servidor`, abierta el 2026-12-05 desde `main` en 4d759ccb (el commit de
estado sobre el merge 7102a7e6 del tag `stable/F40c-limpieza-tests-ci`). Encargo:
`docs/encargos/trabajo-rejilla-h4-servidor.md`. Tramo: R6a, «La capa de MT5 que no decide
operaciones (ADR-0082)», entrada R6a.8. Riesgo: medio. Tag previsto al cerrar: F40d (no se crea en
esta rama). Es una excepción al reparto de `docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks
del 2026-12-05.

## La base, comprobada con git al abrir (2026-12-05, 21:00 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `4d759ccb14a5…` dos veces | sí |
| `git rev-parse "stable/F40c-limpieza-tests-ci^{commit}" main^1` | `7102a7e650c0…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40c-limpieza-tests-ci` | `3c8e55a5…` (el objeto del tag anotado) | sí |
| `gh run view 47579353891 --json headSha,conclusion,status` | `4d759ccb…`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 23983 | sí |
| `Tests Currently Passing` | 2317 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

## Estado

EN CURSO.
