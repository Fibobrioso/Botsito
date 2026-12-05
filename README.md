# Botsito

Bot fiel a la estrategia de un trader concreto (EURUSD, H4 → M15 → M1), verificable caso a caso
contra sus decisiones y ejecutable en MetaTrader 5. Sin IA en ejecución.

## Cómo orientarse

1. `CLAUDE.md` — las reglas de la casa: qué se hace y qué guardia lo hace cumplir.
2. `PROJECT_STATE.md` — el presente: dónde estamos, qué funciona, qué viene. Manda sobre cualquier
   otro documento; la historia está en `docs/state/HISTORIA.md`.
3. `docs/plan/MASTER_PLAN.md` — el plan de desarrollo, por funcionalidades y fases; y
   `docs/plan/HOJA-DE-RUTA.md`, el orden de lo que queda.
4. `docs/research/2026-09-03-del-corpus-al-bot.html` — la investigación de método que justifica la
   arquitectura.

`docs/HANDOFF.md` es un archivo de las primeras semanas (hasta el 2026-09-21) y ya no se actualiza.

## Flujo de trabajo

`main` siempre estable. Cada trabajo va en su rama (`feature/F##-nombre` o `trabajo/<nombre>`,
abierta con la skill `abrir-rama`), con un `make check` en verde que sella lo estadiado antes de cada
commit, y termina en «Rama lista para revisión, NO cerrada». El cierre en `main` (merge, tag, estado,
push atómico y CI) solo se hace con la orden explícita de Aleks tras la revisión del consultor:
`docs/runbooks/RITUAL.md`.

## Arranque

```
make sync                          # uv sync --locked --group dev, e instala los hooks de git
make check > make-check.log 2>&1   # siempre a un fichero; se lee: exit 0, ningún failed y SELLO
```

## La CLI

Paquete Python: `botsito` (`src/botsito`). `uv run botsito --help` lista los grupos, y cada grupo sus
órdenes. Hoy son estas (sacadas de `build_parser()`, en `src/botsito/cli.py`, el 2026-12-05; la lista
viva es la de `--help`):

- `state check`
- `knowledge validate`
- `corpus inventory | check | transcribe | glossary apply | transcript check | transcript show |
  frames extract | frames check | frames show`
- `evidence new | contradictions | propose | accept | reject | list`
- `kit build | check | anclar | kappa | hoja`
- `fidelidad build | check | anclar`
- `motor arnes | visor | decisiones | laminas`
- `casos ingerir | check | visto`
- `kb find | at`
- `feedback new | trace | pending | apply`
- `spec status | check | docs | manifest`
- `data download | check | download-ticks | check-ticks | aggregate`
- `config validate`

La transcripción con faster-whisper necesita `uv sync --locked --group dev --group asr`, ffmpeg y la
GPU local (ADR-0007).
