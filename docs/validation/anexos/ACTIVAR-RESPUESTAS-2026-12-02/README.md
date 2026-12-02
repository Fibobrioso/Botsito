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
- `pivote-julio-final.txt` y `delta-julio-base-final.txt`: la corrida final sobre `130083c5` (cuenta
  arrastrada) frente a la base. `pivote-julio-base-diaria.txt`, `pivote-julio-final-diaria.txt` y
  `delta-julio-base-final-diaria.txt`: las dos corridas con `--diagnostico-cuenta-diaria`
  (respuesta del consultor a la PARADA 2), «base-diaria» con el código de `main` y «final-diaria»
  sobre `130083c5`, cada una en un clon desechable.
- `simular_cierre.py` y su salida `simular-cierre.txt`: las líneas preparadas para la orden de
  cierre, aplicadas en memoria y comprobadas con `tests/unit/test_hoja_de_ruta.py` (a a d) y
  `tests/unit/test_project_state.py`; no escribe en el repo.
- `tomas_previas.py` y su salida `tomas-previas-base.txt`: corre `motor decisiones --meses 2026-07`
  sobre el código del repo, observando en tiempo de ejecución (sin cambiar lo que devuelve ni tocar
  `src/`) el predicado `la_toma_es_de_la_sesion`, y lista las ÓRDENES del bot cuyo escenario nace de
  una toma que solo vale con `toma_antes_de_la_ventana = cuenta`, con el recuento de tomas sin
  orden como dato (añadido del consultor de las 11:10). La orden exacta, en
  `filas-declaradas-a43.txt`.
- `filas-declaradas-a43.txt`: esa lista y lo que tiene que dar `delta_julio.py` tras pasar
  `toma_antes_de_la_ventana` a `no_cuenta`. Escrito y commiteado ANTES del cambio (respuesta del
  consultor a la PARADA 1b, punto 1). Solo día, sesión, hora y dirección.

Ninguna lleva R, dinero ni porcentajes. Lo que lee cada corrida para calentar (el M1 de junio de
2026) está declarado en `HOLDOUT-EXPOSICIONES.md`, fila del día, antes de correr.

## C.1, el mapa del Escritorio (`MAPA-ESCRITORIO-2026-12-01.csv`)

Qué es: la tabla de los 53 elementos que Aleks movió el 2026-12-01 desde
`C:\Users\USER\Desktop\` a `Desktop\Bot v3 - archivo\` (en carpetas numeradas: sesiones con el
trader, láminas, mensajes del trader, auditorías y borradores, hashes y traslados, herramientas y
demo) y a `Desktop\2026-II UP\`, con el guion del consultor `ordenar-escritorio-2026-12-01.ps1`,
verificados por sha256 (10 330 ficheros, 0 distintos). `Bot v3`, `Backtest-costes-2024` y `TRADING`
no se movieron.

De dónde sale: copiado con `cp -n` de
`C:\Users\USER\Desktop\Bot v3 - archivo\_manifiesto\MAPA-ESCRITORIO-2026-12-01.csv` el 2026-12-02,
sin abrir nada más de `_manifiesto` (el manifiesto por fichero no entra), y pasado a LF (el repo
guarda el texto en LF: `.gitattributes`, `test_no_crlf_in_tracked_text_files`). Solo cambian los
finales de línea:

| | Bytes | sha256 |
|---|---|---|
| El original (UTF-8 sin BOM, CRLF) | 8060 | `f64c5e6ae405e3ff5d02dc725576b7decfe5d797eafcd58a949ec8d4c005dd74` |
| Esta copia (LF) | 8006 | `13be0b56b559d8f393067c518f5dd0c3060b9ebb9d8c918134cfc0e73d944e1d` |

Separador `;`; cabecera `ruta_vieja;ruta_nueva;ficheros;bytes;estado`; 53 filas, todas
«movido y verificado».

**Cómo se usa:** una ruta del Escritorio citada en un documento anterior al 2026-12-01 (por ejemplo
`C:\Users\USER\Desktop\sesion-08-audio`) se busca en la columna `ruta_vieja`; su sitio de hoy es la
`ruta_nueva` de la misma fila. Los documentos cerrados no se corrigen.
