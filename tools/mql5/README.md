# tools/mql5/
Scripts de MetaTrader 5 para medir en una cuenta DEMO. Se compilan con `compilar.py herramienta`
(`src/botsito/mql5bridge/compilar.py`), que compila una copia del indice de git e instala el `.ex5`
en `MQL5/Scripts/Botsito` del terminal; el `.ex5` no se versiona. (`docs/runbooks/DEMO-FTMO.md`
describe para `MedirDemoFTMO` el camino a mano: copiarlo y compilarlo en MetaEditor.)

- `MedirDemoFTMO.mq5` · mide en la prueba gratuita de FTMO lo que ADR-0057, A-27 y A-28 dejaron
  pendiente y, desde la 1.2 (paso 8), cuándo comprueba MT5 el margen de una pendiente stop
  (ADR-0081 §4); escribe un CSV en `MQL5/Files`. Se niega fuera de una cuenta DEMO y no deja nada
  abierto. Como se ejecuta: `docs/runbooks/DEMO-FTMO.md`; como se lee: `scripts/leer_demo_ftmo.py`.
- `ExportarTicksFTMO.mq5` · F17, primera parte (ADR-0099 §5; rama `trabajo/f17-historial`): exporta
  el historial de ticks de EURUSD que el servidor de la demo de FTMO ya guarda, un CSV por dia con
  la M1 del servidor y uno de control con los relojes, en `MQL5/Files` con el prefijo `F17_`. SOLO
  LEE: no llama a ninguna funcion de trading (`tests/contract/test_exportar_ticks_ftmo.py`), se
  niega fuera de una cuenta DEMO y a cualquier dia que no sea de un mes de construccion. Se compila
  con `compilar.py herramienta` (un camino aparte del de la capa) y se instala en
  `MQL5/Scripts/Botsito`. Como se ejecuta: `docs/runbooks/F17-HISTORIAL.md`; como se lee:
  `scripts/leer_historial_f17.py`.
- `MedirOrdenesFTMO.mq5` · F17, la medida de las ordenes stop (ADR-0099 §5; rama
  `trabajo/f17-ordenes`): coloca en la DEMO una orden stop cada vez, alternando compra y venta, en
  dos estratos (1,00 lote y el lote de ADR-0081 D2), y registra cada entrada stop, cada cierre por
  stop y cada cierre a mercado con los ticks del servidor, en `MQL5/Files` con el prefijo `F17M_`.
  Se niega fuera de una cuenta DEMO, solo opera su numero magico y EURUSD, no deja nada abierto y
  para en cada tope de D4, leido de la cuenta y de su historial
  (`tests/contract/test_medir_ordenes_ftmo.py`). No calcula el deslizamiento.
- `GrabarTicksFTMO.mq5` · F17, el grabador (ADR-0099 §5; rama `trabajo/f17-ordenes`): graba los
  ticks de EURUSD de la DEMO, un CSV por hora del servidor con el prefijo `F17G_`, de forma
  atomica (`.part` y renombrado). SOLO LEE (`tests/contract/test_grabar_ticks_ftmo.py`). Desde la
  1.1 (rama `trabajo/grabador-sin-bucle`, `docs/validation/GRABADOR-SIN-BUCLE.md`): cuenta los
  ticks tarde en una linea por hora (`ticks_tarde_<hora>`), reverifica contra el servidor cada hora
  cerrada por reloj o saltada (`reverificada_<hora>`) y, si una escritura o una apertura falla, se
  para con Alert; el control tiene un tope de 20.000 lineas y no abre una hora con menos de 2.000 MB
  libres.
  Los dos se compilan con `compilar.py herramienta`. Como se ejecutan:
  `docs/runbooks/F17-ORDENES.md`; como se leen: `scripts/leer_ordenes_f17.py`.
