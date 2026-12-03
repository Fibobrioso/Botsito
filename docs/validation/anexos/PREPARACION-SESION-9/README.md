# Anexos de PREPARACION-SESION-9 (la fase 0 de la sesión 9 y las esperas en las láminas)

Las salidas de `trabajo/preparacion-sesion-9` (`docs/validation/PREPARACION-SESION-9.md`). Sin R,
sin PnL, sin precios y sin ninguna fecha reservada: todas las fechas son de construcción, y los días
se leen por la compuerta. Lo que cada guion lee está declarado en
`docs/validation/HOLDOUT-EXPOSICIONES.md` (fila del 2026-12-02 de esta rama) antes de correr nada.

| Fichero | Qué es | Cómo se reproduce (desde la raíz) |
|---|---|---|
| `auditor-encargo.md` | El informe del subagente `auditor-encargo`, tal cual | — |
| `sesiones_9.py` → `sesiones-9.txt` | 0.2 y 0.3 c): `motor decisiones` sobre los cuatro meses de construcción, con un observador que no cambia nada; por sesión, recuentos (trader, sin pareja, bot, esperas, frenos), y las tomas de antes de las 7 que la spec vigente rechaza | `uv run python docs/validation/anexos/PREPARACION-SESION-9/sesiones_9.py data/preparacion-sesion-9/decisiones 2026-01,2026-04,2026-07,2026-08 <los días del informe>` (al anexo, sin las líneas `OK:` y sin CR) |
| `compuerta_9.py` → `compuerta-9.txt` | 0.5: ADR-0093 §3 a) a c) y las H4 cargadas de las candidatas | `uv run python docs/validation/anexos/PREPARACION-SESION-9/compuerta_9.py` (sin CR) |
| `filas_9.py` → `filas-9.txt` | 0.4: las filas de la línea base (RECORRIDA-3, cuenta por mes) en las sesiones de A-43 y de A-59 | `uv run python docs/validation/anexos/PREPARACION-SESION-9/filas_9.py` (sin CR) |
