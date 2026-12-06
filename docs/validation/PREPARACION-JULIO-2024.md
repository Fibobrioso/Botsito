# PREPARACION-JULIO-2024 · lo que la rama de entrada de julio de 2024 necesita escrito antes de leer una fila (R4.10, R4.7)

> PLANTILLA: informe de la rama `trabajo/preparacion-julio-2024`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el auditor, la línea base, el recuadro y el ADR tal como quedaron, el
> criterio, el comando y su declaración con el ejemplo, cada test y cómo se vio rojo, en qué se apartó
> del diagnóstico, la CI, el revisor, lo que no se pudo medir o decidir y «Para la orden de cierre» se
> escriben aquí según avanza la rama.

Rama `trabajo/preparacion-julio-2024`, abierta el 2026-12-06 desde `main` en 0f3a5ef0 (el commit de
estado sobre el merge 01d42865 del tag `stable/F40d-rejilla-h4-servidor`). Encargo:
`docs/encargos/trabajo-preparacion-julio-2024.md`. Tramo: R4, entradas R4.10 y R4.7. Riesgo: alto.
Tag previsto al cerrar: F40e (no se crea en esta rama). La rama no abre material: ni el de julio de
2024, que no ha llegado, ni el de enero de 2024.

## La base, comprobada con git al abrir (2026-12-06, 13:10 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `0f3a5ef0d73e…` dos veces | sí |
| `git rev-parse "stable/F40d-rejilla-h4-servidor^{commit}" main^1` | `01d42865c90e…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40d-rejilla-h4-servidor` | `0fc67500…` (el objeto del tag anotado) | sí |
| `gh run view 47682275145 --json headSha,status,conclusion,headBranch` | `0f3a5ef0…`, `main`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 24318 | sí |
| `Tests Currently Passing` | 2352 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

El diagnóstico sin rama (`C:\Users\USER\Desktop\diagnosticos\NOCHE-2026-12-06\TERRENO\2-JULIO-2024.md`,
587 líneas) se leyó entero antes de la fase 0, con Read en dos tramos (1-487 y 488-587).

## Estado

EN CURSO.
