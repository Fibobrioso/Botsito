# Anexos de trabajo/activar-respuestas-2026-12-02

Informe: `docs/validation/ACTIVAR-RESPUESTAS-2026-12-02.md`. Escrito ANTES de escribir aquí ninguna
salida (encargo, B.7).

## D0, la corrida de julio (ADR-0093 §4, recuadro del 2026-11-18)

Solo las salidas de `pivote_julio.py` y de `delta_julio.py`, que leen salidas del arnés y no corren
nada. Las del arnés (`julio-<etiqueta>.txt`) y las de `patrones.py` (`patrones-julio-<etiqueta>.txt`,
con los CR quitados) se quedan en `data/activar-respuestas-2026-12-02/`, fuera de git.

- `pivote-julio-base.txt`: `docs/validation/anexos/PREPARACION-SESION-7/pivote_julio.py` sobre
  `patrones-julio-base.txt` (etiqueta `base`: el código de `main` en c8347551, el control de la
  fase 0). Sale con 1 cuando no da 14 y 39: es el delta contra `PIVOTES-SESION-7.yaml`, no un fallo.
- `delta-julio-recorrida3-base.txt`: `docs/validation/anexos/ACTIVAR-SESION-07/delta_julio.py` de la
  línea base vigente (`anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt` y
  `cuenta-por-mes.txt`) a la base de esta rama. Es el control: tiene que dar 0 filas que cambien,
  aparezcan o desaparezcan.
- Las de la etiqueta `final` (sobre el último commit con spec del bloque B), cuando se corran, con
  el mismo nombre y su etiqueta.

Ninguna lleva R, dinero ni porcentajes. Lo que lee cada corrida para calentar (el M1 de junio de
2026) está declarado en `HOLDOUT-EXPOSICIONES.md`, fila del día, antes de correr.
