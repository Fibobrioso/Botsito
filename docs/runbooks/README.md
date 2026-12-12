# runbooks/
Los procedimientos de trabajo de hoy, uno por fichero: el ritual de cierre y el contrato de una rama,
lo que se lee y como se mira el material, las ambiguedades y las activaciones, las sesiones con el
trader, el arnes del motor y su visor, la entrada de marzo, el calendario de cierres, lo que Aleks
ejecuta en la demo de FTMO y los errores que ya se conocen. La operacion en
demo y real (F33: arranque, pre-vuelo, incidentes, kill-switch) todavia no tiene el suyo.

- `RITUAL.md` · el ritual de cierre de una rama, con sus puertas. Desde el 2026-09-26 lo ejecuta
  Claude Code solo ante una orden de cierre explicita de Aleks; desde el 2026-10-01, con la skill
  `cerrar-rama`.
- `LECTURA.md` · lo que no se abre aunque la guardia lo deje, y como se mira sin abrir: el suelo
  de lectura de la sesion, de todo subagente y de los diagnosticos sin rama, que hasta el
  2026-12-11 copiaba a mano cada encargo (`trabajo/textos-de-infraestructura`, D4).
- `MIRAR-EL-MATERIAL.md` · como se abre un fotograma (por instante localizado), donde esta el texto
  de cada transcripcion, el reloj de FX Replay (Europe/Madrid; decia «UTC+2 fijo» hasta el
  2026-10-06, con su recuadro) y por que cambio tres veces la regla de
  lo que se puede mirar. Mudado de `CLAUDE.md` el 2026-10-01.
- `AMBIGUEDADES.md` · que toca abrir, editar y cerrar una ambiguedad. Mudado de `CLAUDE.md` el
  2026-10-01.
- `DECISIONES-DE-PROCESO.md` · las reglas vivas de `PROJECT_STATE.md` que solo vivian alli (Change
  Regimes de los manifiestos, LF y UTF-8, Decisions and Rationale, Known Issues) y la limitacion
  declarada de F07. Mudado de `PROJECT_STATE.md` el 2026-10-21 en `trabajo/previa-sesion-5`.
- `ENTRADA-MARZO.md` · como entra el backtest de marzo por el camino de fidelidad (ADR-0046 §6):
  comandos, salida esperada y las paradas de la sesion. Ensayado en
  `tests/contract/test_ensayo_marzo.py`.
- `SESION-DE-PREGUNTAS.md` · una sesion solo de preguntas con el trader, sin kit ni casos: antes,
  durante y despues, con sus cuatro reglas y como entran las respuestas. Escrito para la sesion 02.
- `ARNES-MOTOR.md` · corre el motor sobre construccion y lee su informe: criterio de fidelidad,
  embudo sobre el grafo de hechos y negativas (ADR-0048).
- `DEMO-FTMO.md` · para Aleks: ejecutar `tools/mql5/MedirDemoFTMO.mq5` en la prueba gratuita de
  FTMO, sin jerga, y a donde va su CSV (`data/demo_ftmo/`); tres veces, alrededor del cambio de hora
  de octubre. Se lee con `scripts/leer_demo_ftmo.py`.
- `F17-HISTORIAL.md` · para Aleks: exportar con `tools/mql5/ExportarTicksFTMO.mq5` el historial de
  ticks que el servidor de la demo de FTMO ya guarda, un mes de construccion cada vez, y a donde van
  sus CSV (`data/f17/<AAAA-MM>/`, con su manifiesto en `data/manifests/f17/`). Se lee con
  `scripts/leer_historial_f17.py` y el criterio de `docs/plan/F17-HISTORIAL.yaml` (ADR-0099 §5).
- `F17-ORDENES.md` · para Aleks: la medida de las ordenes stop con
  `tools/mql5/MedirOrdenesFTMO.mq5` y el grabador `tools/mql5/GrabarTicksFTMO.mq5` en las pruebas
  gratuitas de FTMO (la medida, solo cuando FTMO conteste el correo del 2026-11-26), sus topes, y a
  donde van sus CSV (`data/f17-ordenes/` y `data/f17-grabador/`, con sus manifiestos). Se leen con
  `scripts/leer_ordenes_f17.py` y el criterio de `docs/plan/F17-ORDENES.yaml` (ADR-0099 §5).
- `CONTRATO-DE-RAMA.md` · el `contrato.yaml` de una rama de trabajo: rutas permitidas y
  protegidas, comprobaciones, riesgo y el informe esperado; lo comprueba `make check`. Con la
  plantilla y tres ejemplos.
- `ERRORES-RECURRENTES.md` · los errores que ya se conocen (patron, senal y que hacer), los cinco
  patrones de defecto, y por rama cuantos hallazgos encontro el subagente revisor y cuantos encontro
  despues el consultor; el segundo numero debe tender a cero.
- `VISOR-DIAS.md` · el visor de dias de construccion: una pagina por dia con las velas, lo que
  hizo el trader, lo que hizo el bot y por que, para depurar una regla nueva. La salida no se
  comitea.
- `RENOVAR-CIERRES.md` · cuando y como se renueva el calendario de cierres de FTMO
  (`knowledge/cuentas/cierres/`): por condicion, no cada semana; quien, de donde sale el dato y que
  bloquea la rama que conecte el bot en tiempo real.
- `ACTIVAR-A35-A44.md` · activar RN-004 y RN-020 con la respuesta del trader (A-35 y A-44). Ya se
  ejecuto con la sesion 5: su NOTA del 2026-10-26 dice lo que se fijo.
- `LAMINAS.md` · las laminas del bot: como se generan y que no se ensena (`trabajo/laminas`).
