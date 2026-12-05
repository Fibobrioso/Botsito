# LIMPIEZA-TESTS-CI · el test intermitente, la CI, el reloj y los documentos desfasados

> PLANTILLA: informe de la rama `trabajo/limpieza-tests-ci`. Estado: EN CURSO (el estado, también al
> final). La base, la 0.0, el auditor, la línea base, cada punto con lo que se hizo y cómo se vio rojo
> su test, las desviaciones respecto a P-G, los dos runs de la CI con la duración del paso de ffmpeg,
> lo que no se pudo medir o decidir, «Para la orden de cierre» y el informe del revisor se escriben
> aquí según avanza la rama.

Rama `trabajo/limpieza-tests-ci`, abierta el 2026-12-05 desde `main` en a32f9477 (el commit de estado
sobre el merge a39c4396 del tag `stable/F40b-validar-en-lote`). Encargo:
`docs/encargos/trabajo-limpieza-tests-ci.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio. Tag
previsto al cerrar: F40c (no se crea en esta rama). Es una excepción al reparto de
`docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks del 2026-12-05.

Esta rama no mira material: ningún fotograma, ninguna transcripción, ningún libro.

## La base, comprobada al abrir (2026-12-05, 10:08, reloj de la máquina)

- `git fetch origin`; `git status --short` vacío; `git rev-parse main origin/main` →
  `a32f94779cf227e134cbef2cd97bb62c4a2c65e6` dos veces.
- `git rev-parse main^1` y `git rev-parse "stable/F40b-validar-en-lote^{commit}"` →
  `a39c4396faf24ebc682f58ed09c142a5e1096be6` dos veces; la última línea `- Tag: ` de HISTORIA es
  `stable/F40b-validar-en-lote`; `git ls-remote --tags origin stable/F40b-validar-en-lote` → objeto
  tag `ce00a60b…`.
- La CI de `main`, con un `gh run view` suelto: run 47532587467, `headSha` a32f9477…, `completed`,
  `success`.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` → 24016.

## Estado

EN CURSO: apertura.
