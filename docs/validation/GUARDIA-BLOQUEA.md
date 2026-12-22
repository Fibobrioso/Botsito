# GUARDIA-BLOQUEA · La guardia falla cerrada y distingue los libros de NAS100

> Informe de la rama `trabajo/guardia-bloquea`. Primero la base y la 0.0; después cuánto tarda la
> guardia, la prueba en vivo, lo que hace con cada nombre de carpeta, el ataque, las negativas y los
> huecos; y al final lo que hay que decidir, el revisor y `## Estado`.

Rama `trabajo/guardia-bloquea`, abierta el 2026-12-22 desde `main` en 8766f8d7 (el commit de estado
sobre el merge 5fd4e855 del tag `stable/F40q-comando-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-guardia-bloquea.md`, recibido a las 17:40 de Lima (`date`). Tramo: «Carril:
guardias y deuda».

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 17:40 de Lima:

- `main` y `origin/main` están en `8766f8d71e309aca83a74c8b51341e6053803da4`; árbol limpio.
- `git rev-parse main^1 "stable/F40q-comando-premisa-nasdaq^{commit}"` da `5fd4e855b774…` las dos
  veces; el tag está en origin. «Stable Main State», «Last Stable Commit» y el último
  `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre 8766f8d7, por la API de check-runs con el sha literal:
  `python completed success` (run 51129858280).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `PROJECT_STATE.md`, 10.637 bytes; `docs/state/DEUDA.md`, 102 viñetas.

La base cuadra con la del encargo en todo.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 17:41 | la sesión | un recuento con `grep -c "$(printf '\r')"` sobre un fichero | el argumento se construye al ejecutarse | la forma que propone: el patrón literal, con `grep -c -P '\r$'` |
| 17:41 | la sesión | insertar la fila del día con `sed -i '308r <fichero>'` | un programa de `sed` fuera de la lista de lo admitido | renuncia al `sed`: `head`, `tail` y `cat` a un fichero de la carpeta de trabajo, y de ahí al sitio, sin imprimir ninguna línea ajena |
| 17:45 | la sesión | `git ls-files` con un `grep` detrás, para buscar carpetas que empiecen por «backtest» | lista los nombres de dentro del holdout | renuncia: se busca nombrando las carpetas |

## Exposiciones

Una fila del 2026-12-22 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama, lo de los dos diagnósticos sin rama que manda declarar el encargo, y dos descuidos de esta
sesión. A las 17:41, un `grep` de una palabra sobre `docs/state/HISTORIA.md` que sacó, además de
encabezados, cinco líneas del cuerpo. Y a las 17:45, al leer por número de línea lo que el encargo
levanta de `tests/unit/test_guardia_claude.py`, los tramos eran más anchos de lo permitido y entraron
`test_julio_se_lee_y_lo_demas_sigue_cerrado` (que solo se abría si se ponía en rojo),
`test_el_libro_de_julio_se_lee_en_el_repo_real` y los bordes de otros dos. Son casos inventados y
nombres de carpeta: ningún resultado de un día reservado, y nada se usó.

Al listar los nombres de las carpetas del Escritorio, la sesión vio que hay una que se llama
`nasdaq`. No se ha abierto ni listado, y no se sabe qué lleva dentro.

## Estado

EN CURSO.
