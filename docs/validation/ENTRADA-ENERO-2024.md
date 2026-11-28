# ENTRADA-ENERO-2024 · El libro del backtest con costes de enero de 2024 entra sin medir (R4.10)

> PLANTILLA: informe de la rama `trabajo/entrada-enero-2024`. Estado: EN CURSO. La fase 0, D0 a
> D6, la comparación caso a caso de la guardia, las desviaciones, las exposiciones del día y el
> informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/entrada-enero-2024`, abierta el 2026-11-28 desde `main` en 48f2b92f (commit de
estado sobre el merge 6e3e9665 del tag `stable/F39s-vad-julio`). Encargo:
`docs/encargos/trabajo-entrada-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`;
la letra F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `48f2b92f47356eb7720dbf929024674396e7c49e` dos veces.
- `git rev-parse "stable/F39s-vad-julio^{commit}"` = `git rev-parse main^1` =
  `6e3e96656aeb27c1b29fa74505381f38a2f091fb`; el tag está en origin (`git ls-remote --tags origin
  stable/F39s-vad-julio`: objeto `ef3cda53…`, `^{}` `6e3e9665…`). Es el último tag
  (`git tag -l "stable/F39*" --sort=creatordate`: F39q, F39r, F39s).
- CI de `main` sobre `48f2b92f…`: check-run `python`, `completed` / `success`, run 46164515902
  (job 141038977424), la que daba el informe final de la sesión anterior.
- `git branch --list`: solo `main`; `git ls-remote --heads origin "fix/*"`: vacío.
