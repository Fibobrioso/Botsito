# CONECTORES-Y-DECIMALES · Los conectores cerrados, el precio con ruido en los decimales y las formas que la guardia no sigue

> PLANTILLA: informe de la rama `trabajo/conectores-y-decimales`, EN CURSO; lo rellenan sus fases.

Rama `trabajo/conectores-y-decimales`, abierta el 2026-12-24 desde `main` en 70b68285 (el commit de
estado sobre el merge 71382454 del tag `stable/F40t-huso-libro-nas100`). Encargo:
`docs/encargos/trabajo-conectores-y-decimales.md`, recibido a las 17:26 de Lima (`date`). Tramo:
«Carril: guardias y deuda».

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 17:26 de Lima:

- `main` y `origin/main` están en `70b68285e7a6ebafb84830436385c40cd19b87a6`; árbol limpio.
- `git rev-parse main^1 "stable/F40t-huso-libro-nas100^{commit}"` da
  `713824547969e7050620f0faa9a14d9d025f6daa` las dos veces; el tag está en origin. «Stable Main State»,
  «Last Stable Commit» y el último `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre 70b68285, por la API de check-runs con el sha literal: `python`, `completed`,
  `success` (run 51485443785).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `docs/state/DEUDA.md` tiene 120 deudas (`grep -c '^- '`).

La base cuadra con la del encargo en todo. El turno de ejecución (`TURNO-EJECUCION`) lo tenía otra
sesión desde las 17:04.

Al buscar dónde va la fila del día, la sesión imprimió con `sed`, recortados a 14 caracteres, los
principios de doce líneas de `HOLDOUT-EXPOSICIONES.md`, que `LECTURA.md` no deja imprimir: fechas de
filas y el arranque de dos líneas de texto. Declarado el mismo día en la fila de la rama y en
`ERRORES-RECURRENTES.md`; no se usó nada.

**La apertura se selló dos veces.** El primer `make check` (17:41, verde, árbol f9d36e16) no llegó a commit:
con él en marcha llegó un añadido del consultor, copiado al final del encargo, que pide otra fila de
exposición y su lección en este mismo commit.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 17:26 | la sesión | Una asignación `F=$(git log …)` delante de varios `git show`, para mirar el primer commit de la rama anterior | `F` no está en `NOMBRES_DE_ENTORNO` | Los mismos `git` con el sha escrito, sin la variable: la forma que da el mensaje |
| 17:28 | la sesión | `git checkout -b trabajo/conectores-y-decimales; date` | `date` es una ejecución y lleva otra orden delante | Cada uno en su llamada, como dicen el mensaje y «Trampas medidas» |
| ~17:31 | la sesión | Un `sed` sobre `tests/unit/test_medir_premisa_nasdaq_matriz.py`, un `grep` y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | Se renunció a esa lectura: la hizo el auditor |
| ~17:31 | `auditor-encargo` | Una asignación `F=tests/unit/…` delante de un `grep` y un `sed` | `F` no está en `NOMBRES_DE_ENTORNO` | El mismo comando con la ruta escrita: la forma que da el mensaje |
| ~17:32 | `auditor-encargo` | `git rev-parse …`, `claude --version` y un `sed`, encadenados | `claude` es una ejecución y lleva otra orden delante | Lo demás, sin `claude`; la versión la midió la sesión |
| ~17:35 | el agente de la tabla de D2 | `grep -c $'\r'` sobre su `CASOS.md`, para ver si los saltos son LF | El argumento se construye al ejecutarse y el comando lee contenido | Renunció; la sesión lo miró con `file` (LF) |
| ~18:10 | la sesión | Un guion escrito con `cat` y un heredoc, y ejecutado en el mismo comando, para añadir estas filas | Delante de la ejecución va `cat` | El guion con Write y su ejecución en otra llamada: la forma que da el mensaje |

## Estado

EN CURSO.
