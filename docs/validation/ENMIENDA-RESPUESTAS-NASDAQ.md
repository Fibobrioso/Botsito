# ENMIENDA-RESPUESTAS-NASDAQ · Las respuestas de Aleks sobre el vídeo y el libro entran en la regla antes de abrir nada

> PLANTILLA. Informe de la rama `trabajo/enmienda-respuestas-nasdaq`, EN CURSO: la base; el resto lo escriben
> la fase 0 y la entrega.

Rama `trabajo/enmienda-respuestas-nasdaq`, abierta el 2026-12-25 desde `main` en dd396785 (el commit de
estado sobre el merge c0b895eb del tag `stable/F40u-conectores-y-decimales`). Encargo:
`docs/encargos/trabajo-enmienda-respuestas-nasdaq.md`, recibido hacia las 01:57 de Lima. Tramo: R4.

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 01:58 de Lima:

- `git rev-parse main origin/main` da dos veces `dd396785bf1e5cc15b4d67d85bf2e49ddd2db7b1`; árbol limpio.
- `git rev-parse main^1 "stable/F40u-conectores-y-decimales^{commit}"` da c0b895eb las dos veces; el tag está en
  origin. «Stable Main State», «Last Stable Commit» y el último `# Registro de cierre` de HISTORIA nombran
  esa misma rama.
- La CI de `main` sobre dd396785, por la API de check-runs con el sha literal: `python`, `completed`,
  `success` (run 51741737821).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `sha256sum docs/plan/PREMISA-NASDAQ.yaml`: f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
- `docs/state/DEUDA.md` tiene 123 deudas (`grep -c '^- '`).

La base cuadra con la del encargo en todo. El turno de ejecución (`TURNO-EJECUCION`) lo tenía otra
sesión desde las 01:54.

Al buscar dónde va la fila del día, la sesión imprimió con `grep -o` las fechas de la primera celda de ocho
filas de `HOLDOUT-EXPOSICIONES.md`, que `LECTURA.md` no deja imprimir. Declarado en la fila de la rama; no se
usó nada. Y buscó en `HOJA-DE-RUTA.md` con un `grep` sobre el fichero entero, contra lo que pide el encargo
(solo tramos por número de línea): salieron los títulos de todas las secciones y las líneas que nombran R4.11,
ninguna de las dos secciones vetadas salvo su título.

## Estado

EN CURSO (2026-12-25): abierta; falta la fase 0.
