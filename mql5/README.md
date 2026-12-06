# mql5/
Ejecucion en MetaTrader 5 (fase 6). Hoy hay SOLO la capa de R6a, que nunca decide una operacion
(ADR-0082; desde R6a.1, `trabajo/ea-conexion`): el EA, `Experts/Botsito.mq5`; lo comun, en
`Include/Botsito/Capa/` (`Cuenta.mqh`, `Journal.mqh`, `Reloj.mqh`, `Sesiones.mqh` y `Generado.mqh`);
y el script de pruebas, `Scripts/BotsitoPruebasCapa.mq5`. `Include/Botsito/Capa/Generado.mqh` se
GENERA desde `knowledge/spec/parametros.yaml` y el perfil de cuenta de `knowledge/cuentas/` con
`src/botsito/mql5bridge/generar_capa.py`, y no se edita a mano. `JOURNAL.md` define el formato del
journal que escribe el EA (v2 desde R6a.2, `trabajo/capa-generada`: cada linea lleva el `capa_hash`
de `Generado.mqh`; v3 desde R6a.8, `trabajo/rejilla-h4-servidor`: ademas, `vela_h4`, la apertura de
la vela H4 del servidor). Se compila con `src/botsito/mql5bridge/compilar.py`, nunca dentro del repo.

Aun NO existen (estan en `docs/plan/MASTER_PLAN.md`, sin hacer): `Include/Botsito/Params.mqh`,
generado desde `knowledge/spec/` (F28), `Scripts/RunCases.mq5` (F30) y los `.ini` y resultados del
Strategy Tester en `tester/` (F32). Los README de las subcarpetas van por detras: sus titulos aun
nombran eso que falta; el de `Include/Botsito/` no nombra `Generado.mqh` y llama v1 al journal, que
es v3; y el de `tester/` es solo un titulo.
