# VIDEO-ENERO-2024 · El vídeo del backtest con costes de enero de 2024 y el «Cuándo vale» de enero (R4.10)

> PLANTILLA: informe de la rama `trabajo/video-enero-2024`. Estado: EN CURSO. D0, la fase 0, F1 a
> F5, lo que no cambia, las exposiciones de cada día, los make check de la rama, las propuestas
> para la orden de cierre y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/video-enero-2024`, abierta el 2026-11-29 desde `main` en b59fd327 (el commit de
estado sobre el merge 9d89563f del tag `stable/F39t-entrada-enero-2024`). Encargo:
`docs/encargos/trabajo-video-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`; la
letra F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `b59fd3275d76e3b14b6dac30acad43a0a2914533`, dos veces.
- `git rev-parse "stable/F39t-entrada-enero-2024^{commit}"` = `git rev-parse main^1` =
  `9d89563fb44b6ee74b07fc6278552653fe10a283`. El tag está en origin (`git ls-remote --tags origin
  stable/F39t-entrada-enero-2024`: objeto `fe06a684…`) y es el último `- Tag: ` de HISTORIA.
- CI de `main` sobre `b59fd327…`: check-run `python`, `completed` / `success`, run 46332869529
  (job 141566483842), el que informó Aleks.
- `git branch --list -a`: solo `main` (y `origin/main`); `git ls-remote --heads origin`: solo
  `refs/heads/main`.

## La apertura

- El acta del traslado del corpus, copiada tal cual a
  `anexos/VIDEO-ENERO-2024/ACTA-TRASLADO-CORPUS-2026-11-29.md` (solo `ACTA.md`, sin la subcarpeta
  `trabajo\`). Antes de copiarla se comprobaron las dos cosas del encargo:
  - no trae nombres de ficheros del corpus, fechas de días ni resultados. Lo que tiene de `.png`
    es «imagen inventada (`.png`)», y sus fechas son de trabajo: 2026-11-20, 2026-11-25 y
    2026-11-29;
  - su C4 da los cuatro Read de G.8 negados (exit 2): la carpeta «Backtest marzo 2026», con
    R_SIN_ABRIR, y la imagen inventada, con R_CAPTURA, por la ruta del repo y por la de D:.
- La rama abre el 2026-11-29, así que la declaración del traslado va en la fila de hoy de
  `HOLDOUT-EXPOSICIONES.md`, sin «tarde».

## D0. La rama, dicha en el ADR (commit propio, antes de leer nada de enero de 2024)

- **ADR-0100 §2**: un RECUADRO nuevo del 2026-11-29 al final de §2, después del recuadro del
  2026-11-28, con el texto del encargo tal cual. El cuerpo y el recuadro anterior no se tocan.
- **`CLAUDE.md`**: la frase que nombra las ramas de entrada de los meses de 2024 (`:163-167`)
  añade «y recuadro del 2026-11-29: y la del vídeo de enero de 2024, sin medidas».
- **Lo que no se toca**: «Impacto» de ADR-0100 y el `entra` de `docs/plan/PREMISA-COSTES.yaml`,
  que está fijado por su sha256, siguen diciendo dos ramas. Manda el recuadro, como en F39t.
