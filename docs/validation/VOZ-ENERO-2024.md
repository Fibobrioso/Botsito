# VOZ-ENERO-2024 · El vídeo de voz del trader sobre enero de 2024 (v23) y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/voz-enero-2024`. Estado: EN CURSO. La base, la apertura,
> la fase 0, las decisiones tomadas, F1 a F5, lo que no cambia, las exposiciones de cada día, los
> make check de la rama, las propuestas para la orden de cierre y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/voz-enero-2024`, abierta el 2026-11-30 desde `main` en 9c3fae0e (el commit de
estado sobre el merge cb38150b del tag `stable/F39u-video-enero-2024`). Encargo:
`docs/encargos/trabajo-voz-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `9c3fae0e94cd66598bafd8c26eaed5179efb4d71`, dos veces.
- `git rev-parse "stable/F39u-video-enero-2024^{commit}"` = `git rev-parse main^1` =
  `cb38150b14510eab54bafef7835c1e1d2cedd7fd`. El tag está en origin (`git ls-remote --tags origin
  stable/F39u-video-enero-2024`: objeto `a0b9277a…`) y es el último `- Tag: ` de HISTORIA.
- CI de `main` sobre `9c3fae0e…`: check-run `python`, `completed` / `success`, run 46480843904
  (job 142067407744), el que informó Aleks.
- `git branch --list -a`: solo `main` (y `origin/main`); `git ls-remote --heads origin`: solo
  `refs/heads/main`.

## Estado

EN CURSO.
