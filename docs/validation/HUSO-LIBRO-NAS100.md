# HUSO-LIBRO-NAS100 · El huso de un libro de NAS100, el símbolo del Nasdaq y las comprobaciones con velas

> Informe de la rama `trabajo/huso-libro-nas100`. Primero la página que manda leer el encargo (qué
> queda decidido, los huecos PROVISIONALES, las desviaciones y qué decide quién); después la base, la
> 0.0 y el auditor, la simulación, la matriz de casos, los programas, las mutaciones, el recorrido de
> la rama de entrada, las negativas y las exposiciones; y al final el revisor y `## Estado`.

Rama `trabajo/huso-libro-nas100`, abierta el 2026-12-23 desde `main` en ea495e4d (el commit de estado
sobre el merge 9c261b94 del tag `stable/F40s-enmienda-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-huso-libro-nas100.md`, recibido a las 12:23 de Lima (`date`). Tramo: R4 (R4.11).

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), entre las 12:23 y las 12:30 de Lima:

- `main` y `origin/main` están en `ea495e4db4c507c8e8ee965b833b67a65df8fb74`; árbol limpio.
- `git rev-parse main^1 "stable/F40s-enmienda-premisa-nasdaq^{commit}"` da `9c261b94b25f…` las dos
  veces; el tag está en origin. «Stable Main State», «Last Stable Commit» y el último
  `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre ea495e4d, por la API de check-runs con el sha literal:
  `python completed success` (run 51386700665).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- La carpeta de partida `DIA-2026-12-22-ENSAYO` está, con lo que nombra el encargo; y también
  `NOCHE-2026-12-22-ENTRADA`.

La base cuadra con la del encargo en todo.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 12:23 | la sesión | una asignación `D="…"` delante de un `wc` y un `ls` | el nombre `D` no está en la lista cerrada de variables de entorno | la forma que propone: sin la variable, con las rutas literales |
| 12:25 | la sesión | `sed -i '311r <fichero>'` para meter la fila del día en su tabla | un programa de `sed` fuera de la lista de lo admitido | la fila, con la herramienta Edit, sin abrir el resto del fichero |

## Exposiciones

La fila del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama. No se abre ni se busca nada del trader en NAS100.

## Estado

EN CURSO.
