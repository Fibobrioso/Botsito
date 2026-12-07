# KAPPA-UNA-PARTICION · Una pregunta del pre-registro abre una sola partición reservada

> PLANTILLA: informe de la rama `trabajo/kappa-una-particion`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el inventario, lo hecho por fase, la tabla de tests, la comparación con
> `main`, las desviaciones, «Lo que no se pudo medir o decidir», la CI, el revisor y «Para la orden
> de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/kappa-una-particion`, abierta el 2026-12-07 desde `main` en 3da70faf (el commit de
estado sobre el merge 392ad267 del tag `stable/F40f-recorte-estado-2026-12`). Encargo:
`docs/encargos/trabajo-kappa-una-particion.md`. Tramo: R5. Riesgo: medio. Tag previsto al cerrar:
`stable/F40g-kappa-una-particion` (no se crea en esta rama). La rama no abre material ni ejecuta
`kit kappa --incluir-holdout` sobre el repo real.

Uso del plan al abrir: no medido (Aleks duerme).

## La base, comprobada con git al abrir (2026-12-07, 08:52 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `3da70faf778e…` dos veces | sí |
| `git rev-parse "stable/F40f-recorte-estado-2026-12^{commit}"` y `git rev-parse main^1` | `392ad2673bc8…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40f-recorte-estado-2026-12` | `a9ebc66a…` (el objeto del tag anotado) | sí |
| check-runs de `3da70faf778ee6f1bb9cfada45b2ec3957eaba78` (sha literal) y `gh run list --branch main` | `python`, `completed`, `success`; run 47763745692 | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main`; `fix/*` remotas, ninguna | sí |
| otra sesión en la carpeta | sin `.git/index.lock` ni `MERGE_HEAD`, sin `make-check.log` ni `contrato.yaml`, ningún `make.exe` ni `python.exe` en marcha | sí |
| `wc -c PROJECT_STATE.md` en `main` / tras la apertura | 24335 / 24403 (tope de la PARADA: 24800) | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

## Negativas de la guardia, declaradas en el momento

1. 2026-12-07, 08:50, al comprobar la base: un solo comando con `git fetch origin` y, detrás,
   `git status`, `git rev-parse`, `git ls-remote` y `date` encadenados con `;`. La guardia negó
   ejecutar `date` detrás de otro ejecutable y propuso la forma alternativa (una llamada de Bash por
   ejecutable, con solo filtros detrás en la misma tubería). Se siguió: llamadas separadas. Es la
   trampa ya conocida («una llamada Bash por ejecutable»).
2. 2026-12-07, 08:53: `git show --stat $(git log ... -1)` para ver el commit de apertura de la rama
   anterior. La guardia negó el argumento construido al ejecutarse y propuso rutas literales. Se
   siguió: primero `git log --oneline --grep`, después `git show` con el sha literal.

## Estado

EN CURSO.
