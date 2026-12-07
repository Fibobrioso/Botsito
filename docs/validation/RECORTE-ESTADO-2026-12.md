# RECORTE-ESTADO-2026-12 · PROJECT_STATE.md por debajo de 23.300 bytes con los criterios de docs/state/README.md

> PLANTILLA: informe de la rama `trabajo/recorte-estado-2026-12`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el inventario, cada línea tocada con su antes y su después en bytes, su
> condición y su evidencia, las que se quedaron con duda, el tamaño final, la CI, el revisor y «Para la
> orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/recorte-estado-2026-12`, abierta el 2026-12-06 desde `main` en dd70e33a (el commit de
estado sobre el merge 8644d110 del tag `stable/F40e-preparacion-julio-2024`). Encargo:
`docs/encargos/trabajo-recorte-estado-2026-12.md`. Tramo: «Carril: guardias y deuda». Riesgo: bajo.
Tag previsto al cerrar: F40f (no se crea en esta rama). La rama no abre material.

## La base, comprobada con git al abrir (2026-12-06, 19:39 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `dd70e33a2d4f…` dos veces | sí |
| `git rev-parse "stable/F40e-preparacion-julio-2024^{commit}" main^1` | `8644d110af2a…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40e-preparacion-julio-2024` | `c7f01761…` (el objeto del tag anotado) | sí |
| `gh run view 47721736680 --json headSha,status,conclusion,headBranch` | `dd70e33a…`, `main`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 24493 | sí |
| `Tests Currently Passing` | 2389 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

## Negativas de la guardia, declaradas en el momento

1. 2026-12-06, 19:39, al abrir: un solo comando con `wc -l`, `grep` y `date` encadenados con `;`. La
   guardia negó ejecutar `date` detrás de otro ejecutable y propuso la forma alternativa (una llamada
   de Bash por ejecutable, con solo filtros detrás en la misma tubería). Se siguió: tres llamadas
   separadas. Es la trampa ya conocida («una llamada Bash por ejecutable», memoria de
   `trabajo/respaldo-m1` y `trabajo/f17-ordenes`).

## Estado

EN CURSO.
