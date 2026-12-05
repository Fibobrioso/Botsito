# VALIDAR-EN-LOTE · modificaciones_en_historial pide a git en lote

> PLANTILLA: informe de la rama `trabajo/validar-en-lote`. Estado: EN CURSO (el estado, también al
> final). La base, la 0.0, el auditor, la línea base, cada fase con lo medido, el criterio punto por
> punto, las tres mutaciones, las desviaciones respecto a P-C, lo que no se pudo medir o decidir, «Para
> la orden de cierre» y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/validar-en-lote`, abierta el 2026-12-04 desde `main` en 1c336557 (el commit de estado
sobre el merge 2d56826c del tag `stable/F40a-f17-corrida-historial`). Encargo:
`docs/encargos/trabajo-validar-en-lote.md`. Tramo: «Carril: guardias y deuda» (el de
`trabajo/xdist-make-check`). Riesgo: medio. Tag previsto al cerrar: F40b (no se crea en esta rama).
Es una excepción al reparto de `docs/plan/RUMBO-2026-11.md` §6, por decisión de Aleks del 2026-12-03.

Esta rama no mira material: ningún fotograma, ninguna transcripción, ningún libro.

## La base, comprobada al abrir (2026-12-04, 21:38, reloj de la máquina)

- `git fetch origin`; `git status --short` vacío; `git rev-parse main origin/main` →
  `1c336557f5bb839e827852b833d79b7e074b210e` dos veces.
- La última línea `- Tag: ` de HISTORIA es `stable/F40a-f17-corrida-historial`;
  `git rev-parse "stable/F40a-f17-corrida-historial^{commit}"` y `git rev-parse main^1` →
  `2d56826cc0717d60dc27442d7277e071f1eada0f` dos veces (el merge «merge trabajo/f17-corrida-historial: …»);
  `git ls-remote --tags origin stable/F40a-f17-corrida-historial` → objeto tag `50345822…`.
- La CI de `main` sobre su HEAD, por la API de check-runs con el sha literal
  (`…/commits/1c336557f5bb839e827852b833d79b7e074b210e/check-runs`): `python`, `completed`, `success`,
  terminada el 2026-12-05T02:27:12Z.
- `git branch --list` → solo `main`; `git ls-remote --heads origin` → solo `refs/heads/main`.
- `wc -c PROJECT_STATE.md` en `main` → 24005.

## Estado

EN CURSO: apertura.
