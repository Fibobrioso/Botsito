# ENMIENDA-PREMISA-NASDAQ · Cuatro meses, una sola lectura y los límites de cuenta aparte

> Informe de la rama `trabajo/enmienda-premisa-nasdaq`. Primero la página que manda leer el encargo
> (el sha del yaml, los huecos cerrados como PROVISIONAL, las desviaciones y qué decide quién);
> después la base, la 0.0, la matriz de casos, el comando, el oráculo, los tests, la simulación, las
> negativas y las exposiciones; y al final el revisor y `## Estado`.

Rama `trabajo/enmienda-premisa-nasdaq`, abierta el 2026-12-22 desde `main` en 5e2fad26 (el commit de
estado sobre el merge 0a3be7af del tag `stable/F40r-guardia-bloquea`). Encargo:
`docs/encargos/trabajo-enmienda-premisa-nasdaq.md`, recibido a las 23:06 de Lima (`date`). Tramo: R4
(R4.11).

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 23:06 de Lima:

- `main` y `origin/main` están en `5e2fad26ed818d159cb9377c2654e00388da6866`; árbol limpio.
- `git rev-parse main^1 "stable/F40r-guardia-bloquea^{commit}"` da `0a3be7afd259…` las dos veces; el
  tag está en origin. «Stable Main State», «Last Stable Commit» y el último `# Registro de cierre` de
  HISTORIA nombran esa misma rama.
- La CI de `main` sobre 5e2fad26, por la API de check-runs con el sha literal:
  `python completed success` (run 51241041474).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `docs/plan/PREMISA-NASDAQ.yaml` tiene el sha256
  `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`, el del encargo.
- La carpeta de partida `DIA-2026-12-22-ENSAYO` está, con los borradores que nombra el encargo.

La base cuadra con la del encargo en todo.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 23:06 | la sesión | `mkdir` de la carpeta de trabajo, un `cd`, `pwd` y `date` en el mismo comando | una ejecución detrás de otra orden | la forma que propone: `date` en su llamada; la carpeta la creó la herramienta Write |

## Exposiciones

La fila del 2026-12-22 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama. No se abre ni se busca nada del trader.

## Estado

EN CURSO.
