# ACTIVAR-RESPUESTAS-2026-12-02 · La respuesta en vídeo del trader del 2026-12-02 (A-35, A-43, A-58) y pagos pequeños (R4)

> PLANTILLA: informe de la rama `trabajo/activar-respuestas-2026-12-02`. Estado: Rama lista para revisión, NO cerrada (el estado, también al final). La base,
> la apertura, la fase 0, el bloque A hasta la PARADA 1, la respuesta del consultor, el bloque B, el
> D0, el bloque C, las desviaciones, los comandos, «Para la orden de cierre», la tabla de veredictos
> y el informe del revisor se escriben aquí según avanza la rama.

Rama `trabajo/activar-respuestas-2026-12-02`, abierta el 2026-12-02 desde `main` en c8347551 (el
commit de estado sobre el merge 522a2b96 del tag `stable/F39w-respuestas-trader`). Encargo:
`docs/encargos/trabajo-activar-respuestas-2026-12-02.md` (con el añadido del consultor de las 09:15).
Tramo: «R4 · La sesión 5 con el trader y su activación» (la letra F de la Next Action). Riesgo: alto.

## 0. La base y la apertura

Comprobada con git y gh antes de abrir (2026-12-02, hacia las 09:08 del reloj de la máquina):

- `git rev-parse --short main` → `c8347551`; `git rev-parse main origin/main` → dos veces
  `c83475512bf8cd0421a58e4ef5897715c7b2bc0f`; `git rev-parse main^1` → `522a2b961e462da27bcf745dbef28da2b553a167`.
- `git rev-parse "stable/F39w-respuestas-trader^{commit}"` → `522a2b961e462da27bcf745dbef28da2b553a167`;
  `git ls-remote --tags origin "stable/F39w-respuestas-trader"` → `0fb7c847… refs/tags/stable/F39w-respuestas-trader`
  (el objeto del tag anotado).
- `git tag --list "stable/F39x*"` y `git ls-remote --tags origin "stable/F39x*"`: vacíos.
- `git branch --list` → solo `main`; `git ls-remote --heads origin "fix/*"` y `"trabajo/*"`: vacíos.
- La CI de `main`: `gh run view 46757239892` → `✓ main ci · 46757239892`, job `python` en 7m28s;
  `--json headSha,status,conclusion,headBranch` →
  `{"conclusion":"success","headBranch":"main","headSha":"c83475512bf8cd0421a58e4ef5897715c7b2bc0f","status":"completed"}`.

La apertura: el encargo tal cual (con el añadido), `contrato.yaml` (riesgo alto; lista blanca del
encargo en `rutas_permitidas`, y las rutas de los bloques A, B y C también en `rutas_protegidas`
hasta el commit que las necesite), el Archivo 92 de `PROJECT_STATE.md` en `docs/state/HISTORIA.md`,
la cabecera de `PROJECT_STATE.md` (24 811 bytes tras abrir; tope 25 000) y la fila de
`HOLDOUT-EXPOSICIONES.md` del 2026-12-02, escrita antes del primer `make check`.

Commit de la apertura `1679b848`, sellado: `make check` 3853 passed, 6 xfailed; `CONTRATO:` en verde
(6 ficheros); `G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-02 para trabajo/activar-respuestas-2026-12-02,
estadiada`; SELLO sobre el árbol `75b9a2f7…`; 1614 s; PICO DE MEMORIA 578 MiB en `test`.

## 0.0 Las afirmaciones del consultor

Medidas por la sesión y por el subagente `auditor-encargo` (lanzado al empezar la fase 0; solo
documentos y código del repo). **Recuento: 22 afirmaciones; 18 CIERTAS, 4 MATIZ, 0 FALSAS.** Es la
tercera rama de la serie de la 0.0.

| # | Veredicto | Evidencia |
|---|---|---|
| 1 | CIERTA | `git rev-parse main origin/main` → c8347551 dos veces; `main^1` = 522a2b96 = `stable/F39w-respuestas-trader^{commit}`; `git tag --list "stable/F39x*"` y `git ls-remote --tags origin "stable/F39x*"`: vacíos (§0) |
| 2 | CIERTA | Un solo fichero en la carpeta (`ls -la`, antes de transcribir): `2026-12-02 14-16-54.mp4`, 567 097 652 bytes, sha256 `d8aee12c…01b0`, 735,633 s (12:15,6) por `ffprobe` (A.1). La hora de llegada y que no trajera texto los dice Aleks |
| 3 | CIERTA | `scripts/transcribir_sesion.py`: docstring :42-62; `EXCLUYENTES` :680 y su comprobación :693-694 y :825-826; `.mp4` en `EXTENSIONES_AUDIO` :97 |
| 4 | CIERTA | `fuentes.yaml`: «Material adicional» :369-489 y «Mensajes del trader» :397-489, un solo escalar; `manifest.yaml`: las notas del 2026-12-01 en :176-204 (y, del mismo día, :208 y :292-308) |
| 5 | CIERTA | `ambiguedades.yaml`: A-35 :1097/:1101 (ABIERTA, bloqueante true), A-43 :1394/:1398 (ABIERTA, false), A-58 :2036/:2040 (ABIERTA, false); `test_kit.py:380` |
| 6 | CIERTA | `parametros.yaml` :597-650, :475-505, :912-936 y :441-455; ninguno de los cuatro en `generar_capa.py` (`ENTRAN`, :59; `grep` vacío) |
| 7 | MATIZ | Citas exactas (`PREGUNTAS-7B.md:146-155` y :270-278). Omite la (b) de S-1 («→ `cualquier_mecha`, un CORRECT con el valor nuevo», :152). Y la regla de S-4 «cualquier otra respuesta → `otra`, con un ADR» la apartó ya el consultor el 2026-11-22: la 7b dio una «otra» formal en los dos dibujos y A-58 quedó «ABIERTA solo por el dibujo 1» (`ACTIVAR-SESION-08.md:1124`); aplicarla al pie de la letra chocaría con esa decisión y con «Ningún ADR nuevo» de este encargo (decisión 1) |
| 8 | MATIZ | §3.4 (`SESION-08-EXTRACCION.md:469`) y la fila de §6 «en parte» (:788): ciertos; sin ítem para [57:42]-[57:50] (en v20 solo 005440, 005520 y 005723): cierto; §3.1 y `ev-v17-001847-4e7b7c0b`: ciertos. Pero `ev-v20-005723-f1eff54a` no lleva «H4» en su `cita_literal` («siempre marco mi rango que es mi temporalidad mayor…»): «H4» está en sus `notas` |
| 9 | CIERTA | Los dos ítems de v19; `ACTIVAR-SESION-07.md:641-644` y :657 |
| 10 | CIERTA | Recuadro de ADR-0084 :58-79 («sin CORRECT y en tensión», :77-78); `parametros.yaml:627` |
| 11 | CIERTA | `SESION-DE-PREGUNTAS.md:259-261` |
| 12 | CIERTA | `fb-2026-10-04-sesion-04-d2e84172`: CONFIRM con `valor_resultante: mecha` sobre `sesgo_h4_criterio_ruptura`; `fb-2026-09-09-sesion-01-1b2203b0`: RESOLVE_UNKNOWN sobre `zonas_control_max_por_esquema` (cierra A-20); `fb-2026-11-16-sesion-07-33fdaa6c`: CORRECT sobre RN-003 |
| 13 | CIERTA | `feedback/modelo.py` :324-330, :312-313, :303-307 y :455-456; `validation/knowledge.py:77-88` (la duración solo de `videos`); `knowledge/feedback/2026-11-20-sesion-08/` no existe |
| 14 | CIERTA | :15, :44-52, `veredictos()`, :108 y :149-150 dicen lo afirmado. `solo_en_parte()` sobre las siete extracciones (copia literal de las dos funciones, guion de la carpeta de trabajo de la sesión): **A-13, A-43 y A-53**. A-13 manda desde SESION-08; A-43 y A-53, desde SESION-06; A-35 sale «no resuelve» en SESION-08; A-48 y A-58, mezcladas |
| 15 | CIERTA | `test_kit.py:332` y :459-473, `test_spec_fidelidad.py:468-473`, `test_mecha_que_vuelve.py:96-105` (:101 exige DEFAULT_AMBIGUOUS y :103 su fuente), `hoja_preguntas.py:59`, `test_hoja_preguntas.py:31`, `test_sesgo_rango.py:116`. Además congelan `test_kit.py:397` (`RESUELTAS`) y :490-505 (la tabla de PROJECT_STATE), que B.2 ya cubre |
| 16 | MATIZ | Los recuadros de ADR-0084 van de :58 a :79 y de :125 a :128 (:123 es cuerpo); el cuerpo dice además «A-35 sigue ABIERTA» en :14 (no se toca). `pivotes_m15.py:32` dice «decision del consultor», no «ABIERTA» ni «LECTURA DEL CONSULTOR». Las filas de `docs/adr/README.md` que nombran el estado: 51 (0045), 60 (0054, «las dos siguen ABIERTAS»), 90 (0084) y 99 (0094). La NOTA del 2026-10-26 de ACTIVAR-A35-A44.md (:15 y :21-22) también dice ABIERTA, y no se edita. Lo demás, exacto |
| 17 | CIERTA | Docstring en `test_kit.py:706-707` (el `def`, :705); `PROJECT_STATE.md:157` |
| 18 | CIERTA | `git diff --stat stable/F39l-recorrida-construccion-3 main -- src/botsito/engine src/botsito/domain knowledge/spec knowledge/cuentas config` → solo `ftmo-2step-swing-100k.yaml` (+29 −2, entradas de 2025, `desde` 2025-01-09). La fila 2026-07: T0 10, P5 18, P6 en sesión 2. ADR-0093:109-130, «OK: 14 y 39» y RECORRIDA-2. Fuera de esas rutas cambiaron `cases/criterio_fidelidad.py`, `cli.py`, `libros.yaml` y un manifiesto de velas de 2024-01: nada de engine ni domain. **Y el control lo reproduce, fila por fila** (B.7, abajo) |
| 19 | CIERTA | Medido sobre el fichero (guion de la carpeta de trabajo de la sesión): 8060 bytes, sha256 `f64c5e6a…dd74`, sin BOM, 54 CRLF, cabecera tal cual, 53 filas de 5 columnas, todas «movido y verificado», 10 330 ficheros; en LF, 8006 bytes y sha256 `13be0b56…1e1d`. `.gitattributes:2`; `.csv` en `TEXT_SUFFIXES` (`test_repository_integrity.py:24`) |
| 20 | CIERTA | `FTMO-REGLAS.md:56` (R9) y :58 (R11). R6 (:53), R8 (:55) y R13 (:60) ya traen parte de (a), (b) y (c) |
| 21 | MATIZ | Todo lo citado está donde dice (`PROJECT_STATE.md:36`; G.2 :809-812 con `NA:J`; HISTORIA :6463, y «SUSTITUIDA · J» en :6191; `hoja_docx.py:373-380`; `contexto_preguntas.yaml:488-489`, con solo las claves A-1 a A-12). Tres matices: G.2 nombra la J también en su «Depende de» (:843: «nada (J, antes de la próxima sesión que etiquete días)»), que C.4 no nombra; las abiertas de hoy también son A-16, A-54, A-55 y A-56 (de medición): las siete del encargo son las de clase `pregunta`; y la causa escrita de la J es otra, `numero_de_pregunta(preguntas, ANCLAJE_H4)`, que busca una pregunta de A-9 (`CASES-REJILLA.md:542-545`); la de `bloque_pregunta` es una segunda |
| 22 | CIERTA | `RESPUESTAS-TRADER-2026-12-01.md:581-583` |

**Fuera de la 0.0:**

- INCORRECTA: «la cabecera de la rama lo deja a unos 10 bytes del tope». Tras la apertura,
  `PROJECT_STATE.md` tiene 24 811 bytes: quedan **189**. No cambia lo que se hace: ninguna línea nueva
  entra en la rama.
- MATIZ: «ADR-0100 §2: lo que el trader enseña por su cuenta se declara el mismo día». ADR-0100:90 lo
  dice de los resultados del backtest de 2024; la regla general es ADR-0021 §4. La fila se escribió
  el mismo día igual.
- MATIZ en B.1: «Sobre la ambigüedad, RESOLVE_UNKNOWN» vale si se cierra. Para «CONFIRMED con la
  ambigüedad ABIERTA», el precedente es no registrar nada sobre la ambigüedad (`ACTIVAR-A35-A44.md:32-35`).
- MATIZ en B.7, que el auditor dio por riesgo: la línea base de RECORRIDA-3 se produjo sin
  `--meses`, y nadie había medido si con `--meses 2026-07` la reproduce. **Medido hoy: la
  reproduce** (B.7).

**Herencias que el encargo no recoge** (auditor):

1. El campo `bloqueante` de A-35 si se cierra, y su «porqué» («porque ahí es donde ha cerrado la
   vela»): el 2026-11-22 se mantuvo en true porque `validation/knowledge.py:845-848` y
   `cases/cuestionario.py:132` dependen de él (`RESPUESTAS-TRADER-2026-12-01.md:554-555`;
   `ACTIVAR-SESION-08.md:1130`). Decisión 3.
2. Tocar el texto de A-48 (B.5) obliga a `spec docs --escribir` en el mismo commit
   (`AMBIGUEDADES.md:18-24`). Se hará así.
3. C.5, para la orden de cierre: además de A.2 (:759) y A.5 (:789), `docs/runbooks/F17-ORDENES.md`
   (:13-21 y :1103-1104) dice que la medida no se lanza hasta que FTMO conteste y qué hace cada
   respuesta. No está en el contrato; R4.7 no tiene esa frase. Decisión 6.
4. El control de B.7 contra RECORRIDA-3 con `--meses`: medido, reproduce (arriba).
5. La lección (i) de la última fila de ERRORES-RECURRENTES (:143): toda herramienta que el encargo da
   por usable sobre un fichero concreto se prueba antes contra la guardia. `ffprobe` (A.1) y la
   transcripción (A.2) pasaron; `cp -n` al corpus (A.5) se prueba antes de copiar.
6. G.2 :843 «(J, …)» también sale (C.4, para la orden de cierre).

Rutas: `PREREGISTRO.md` es `docs/validation/PREREGISTRO.md` y `criterio_fidelidad.yaml`,
`knowledge/cases/criterio_fidelidad.yaml`; las demás existen o son las que crea la rama.

## 1. La fase 0

### 0.1 La fila de HOLDOUT del día

Escrita a las 09:12 (reloj de la máquina, hora de Lima), antes del primer `make check`, de la
primera corrida y de la transcripción: `HOLDOUT-EXPOSICIONES.md`, fila del 2026-12-02 de la rama
(a: el consultor no vio ni oyó el vídeo; b: Aleks oyó el primer minuto, el año lo dice él; c: lo que
lee la sesión, paso a paso). Lo leído después cabe en ella: los metadatos del vídeo, la filtrada y el
registro, el CSV del mapa, el control de D0 y el sintético de 0.3. **Resultados en la voz: 0
segmentos** (ningún «gané», «perdí», «stop», «objetivo», «saldo», R, dinero ni aspa en los 193).
**Meses y años en la voz visible: ninguno** (ni «julio» ni un año en la filtrada; 0 tapados); lo
que Aleks oyó del primer minuto cae, si está, en el hueco sin texto de 00:37 a 01:12 (A.4).

### 0.2 Herencias

| Herencia | Dónde | En esta rama |
|---|---|---|
| A-35, A-43 y A-58, contestadas por WhatsApp, «a activar» | PROJECT_STATE.md:28 (F) y :135; HOJA-DE-RUTA.md R4.6 | bloque B, con la respuesta a la PARADA 1 |
| «el `fb-` de cada respuesta» de A-35, A-43, A-48 y A-58 | RESPUESTAS-TRADER-2026-12-01.md:581-583 | desviación declarada del encargo (B.1): solo los que diga el consultor |
| A-48 a la sesión siguiente, con una zona de control completamente validada | RESPUESTAS-TRADER-2026-12-01.md:559-561; R4.6 | B.5 (la línea «RESPONDIDA EN PARTE»); su pregunta, en la rama de R4.6 |
| «A-43 sale de la lista si la activación la resuelve» | HOJA-DE-RUTA.md R4.6 | para la orden de cierre, según el destino |
| J: `kit hoja` roto | PROJECT_STATE.md:36; G.2 (HOJA-DE-RUTA.md:809-812, «Refs: NA:J», «(J, antes de la próxima sesión que etiquete días)» y su «Depende de») | C.4, para la orden de cierre |
| El docstring de `_autorizar` | PROJECT_STATE.md:157 | C.3 |
| La espera de FTMO (correo del 2026-11-26) | HOJA-DE-RUTA.md, A.2 («Estado», última frase) y A.5 («no se lanza hasta que FTMO conteste el correo del 2026-11-26») | C.5, para la orden de cierre |
| G.9: las guardias y el README de feedback | HOJA-DE-RUTA.md:906-913 | **no es de esta rama** (encargo, 0.2) |
| La deuda de las láminas | PROJECT_STATE.md:158 | **no es de esta rama**: de la rama de la preparación (R4.6) |
| `scripts/hoja_preguntas.py` con la regla 2 de la sesión 2 y sin A-50, A-53, A-57 | G.2 | solo lo que B.2 necesite (la línea que nombra A-35/A-43/A-58); el resto sigue en G.2 |

### 0.3 A-43: lo que hace hoy el motor

RN-004 dispara cuando, en el cierre de una M1, dan SÍ a la vez `alcanza_nivel`, `cruza` (con
`liquidez_m15_criterio_toma`) y `la_toma_es_de_la_sesion` (su `forma`, `strategy_spec.yaml`, RN-004).
`la_toma_es_de_la_sesion` (`src/botsito/engine/primitivas.py:317-347`) busca la PRIMERA M1 que
cruza el nivel entre la formación del pivote y la apertura de la sesión (:338-343): sin ninguna, SÍ;
si esa primera cerró antes de la ventana (antes de las 7), lo decide `toma_antes_de_la_ventana`
(:344-346: `cuenta` → SÍ, `no_cuenta` → NO); si cerró en una sesión anterior del día, NO (:347, A-46).
Hoy el valor es `cuenta` (CONFIRMED, `fb-2026-10-04-sesion-04-c3d0c855`; `parametros.yaml:912-934`).

Comprobado con un test sintético en la carpeta de trabajo de la sesión (no se commitea:
`test_a43_sintetico.py` y `te_local.py`, copia mínima de las piezas de
`tests/unit/test_escenarios_por_sesion.py`), pivote BAJO formado a las 06:30, sesgo alcista, el
registro real y una copia con `no_cuenta`; primer instante en que dispara RN-004, en minutos desde
las 07:00 (`1 passed`):

| Caso | `cuenta` (hoy) | `no_cuenta` |
|---|---|---|
| (1) tomada a las 06:45, vuelve arriba a las 06:50 y no se vuelve a tomar | no dispara en la sesión | no dispara |
| (1b) tomada a las 06:45 y el precio sigue debajo a las 07:00 | dispara al cierre de la M1 07:00-07:01 y en cada M1 que sigue debajo (la misma liquidez no abre otro escenario) | no dispara |
| (2) tomada a las 06:45, vuelve a las 06:50 y otra M1 cierra debajo a las 07:20 | dispara a las 07:21: abre escenario y deja operar | **no dispara**: la primera toma, la de las 06:45, manda, y la de las 07:20 no cuenta |
| control: sin toma antes de las 7; la primera M1 debajo, a las 07:20 | dispara a las 07:21 | dispara a las 07:21 |

Es decir: hoy, con `cuenta`, la toma de las 6:45 vale (si el precio sigue debajo a las 7, el
escenario se abre con la primera M1 de la sesión; si vuelve, se abre con la retoma de las 7:20). Con
`no_cuenta` el nivel tomado antes de las 7 no sirve en toda la sesión, ni siquiera si se retoma
dentro. Ninguna de las dos opciones distingue «la retoma de las 7:20 sí, la de las 6:45 no»: eso
sería una opción nueva del parámetro y una línea de motor (PARADA de esa parte, si se pidiera).

### 0.4 La guardia de «en parte»

Quién lee las tablas finales de las extracciones (`grep` de «EXTRACCION», «Tabla» y «en parte» en
`src/` y `tests/`):

- `tests/unit/test_en_parte_no_se_cierra.py`: la guardia. `EXTRACCIONES` (:15) es
  `sorted(glob("SESION-0*-EXTRACCION.md"))`; `solo_en_parte` (:44-52) deja mandar a la última;
  `veredictos` (:19-41) lee el último `## ` con «Tabla» en el título.
- `tests/unit/test_hoja_de_ruta.py`: `respondidas` (:123-145) y `problemas_d` (:225-245) leen
  `SESION-*-EXTRACCION.md` (:278-283), sin orden que importe: exigen que una A-nn que una tabla da por
  respondida y sigue ABIERTA esté en un tramo de sesión (R4/R5). No vigila cierres.
- `tests/unit/test_kit.py`: `EN_PARTE_SESION_4` (:332) y `test_una_en_parte_no_entra_en_resueltas`
  (:459-473), sin leer tablas.
- `src/`: nadie (`validation/knowledge.py` no lee tablas; la única coincidencia de «en parte» es un
  comentario de `spec/manifiesto.py:12`).

El cambio mínimo, solo si A-43 se cierra (B.4), todo en `test_en_parte_no_se_cierra.py`:

```python
# Los informes de activación con tabla de veredictos van DESPUÉS de todas las extracciones de
# sesión, en este orden escrito (no el del nombre): una respuesta posterior manda.
POSTERIORES = ("ACTIVAR-RESPUESTAS-2026-12-02.md",)
EXTRACCIONES = sorted(VALIDATION.glob("SESION-0*-EXTRACCION.md")) + [
    VALIDATION / n for n in POSTERIORES
]
```

y tres tests: una RESUELTA cuya última tabla (la del informe) dice «en parte» falla; con «resuelve»
pasa; y el informe colocado ANTES de `SESION-06-EXTRACCION.md` falla (la «en parte» de la 6 vuelve a
mandar). `:149-150` (A-43 entre las ABIERTAS de la sesión 6) cambia de sentido a propósito.
`problemas_d` no necesita el informe: una ambigüedad que el informe dé por respondida y siga
ABIERTA ya está en R4.6.

### 0.5 El tiempo y la memoria

- La corrida de julio del control (`motor arnes --simular --meses 2026-07`): **76,3 s, pico del
  proceso 154,5 MiB** (en `trabajo/activar-sesion-08`: 80,3 s y 154 MiB).
- El último `make check` sellado de `main` que trae su pico: el de la apertura de
  `trabajo/respuestas-trader-2026-12-01`, **573 MiB** (RESPUESTAS-TRADER-2026-12-01.md:29-30). El de
  la apertura de esta rama: 578 MiB en `test` (1614 s).

### B.7 · El control de D0 (fase 0, etiqueta `base`, código de `main`)

Sobre el árbol de `main` (la rama solo había estadiado documentos de la apertura). Las tres órdenes
sueltas, desde la raíz, y `delta_julio.py` contra la línea base vigente de RECORRIDA-3
(`anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt` y `cuenta-por-mes.txt`):

- `motor arnes --simular --meses 2026-07 --salida data/activar-respuestas-2026-12-02/julio-base.txt`
  → `TIEMPO: 76.3 s; MEMORIA: pico del proceso de 154.5 MiB`.
- `pivote_julio.py` → **T0 10; P5 18 (16 mismo lado, 2 otro lado); P6 en sesión 2; operaciones de
  más 20**; P1 1, P2 8, P3 14, P4 32, P7 2; sale con 1 («NO CUADRA: no son 14 y 39», que es el delta
  contra `PIVOTES-SESION-7.yaml`, no un fallo).
- `delta_julio.py` (RECORRIDA-3 → base de esta rama): **87 filas y 87; 0 cambian de patrón, 0
  aparecen, 0 desaparecen; 25 sesiones y 0 cambian de rn003.**
- **El control REPRODUCE** la fila de 2026-07 de RECORRIDA-3, fila por fila. Desviación declarada
  del recuadro del 2026-11-18 de ADR-0093 §4 (que nombra RECORRIDA-2 y «OK: 14 y 39»): la línea
  base vigente es la de RECORRIDA-3 (encargo, B.7).
- Las salidas de `pivote_julio.py` y `delta_julio.py` se escribieron primero en
  `data/activar-respuestas-2026-12-02/` y se repiten (solo leen salidas) en el anexo tras escribir su
  README.

## 2. Bloque A · El vídeo del trader del 2026-12-02, hasta la PARADA 1

### A.1 El material (solo metadatos; ningún fotograma)

| Qué | Medida |
|---|---|
| Carpeta | `C:\Users\USER\Desktop\respuestas-trader-2026-12-02\`: un solo fichero al empezar (`ls -la`, 09:0x); después, lo que escribió la transcripción junto a él |
| Nombre | `2026-12-02 14-16-54.mp4` |
| Bytes | 567 097 652 |
| sha256 | `d8aee12c2c47ccee80437eb1128b8fd63a913da9a1e5d47d0361bf07b23901b0` |
| Duración (`ffprobe`, formato) | 735,633 s (12:15,6); vídeo h264 735,633 s, audio aac 735,573 s |

Ningún fotograma abierto, ni con `corpus frames show` ni de ninguna otra forma; ninguna imagen.

### A.2 La transcripción

`uv run python scripts/transcribir_sesion.py --audio "C:\Users\USER\Desktop\respuestas-trader-2026-12-02\2026-12-02 14-16-54.mp4" --suelto`,
desde la raíz, sobre el fichero del Escritorio; la guardia no lo negó. Del registro (sin contenido
del trader):

- duración del audio **735,6 s** frente a 735,63 s de `ffprobe`: **diferencia 0,03 s**, dentro de
  la tolerancia de 0,5 s;
- `faster-whisper large-v3 int8_float16` en CUDA, ASR 196,1 s;
- **193 segmentos; 0 en cuarentena; 0 tapados** (por meses 0, por tramos 0, por ambos 0); 0
  bloques `[NO CITABLE]`; ningún motivo;
- la hoja de agrupación es la de la sesión 08 (por defecto): ningún código detectado, todo cae en
  «SIN PREGUNTA»;
- **sha256 de la filtrada: `e0a632aae8098f13f56980875dc7514ab53cf987c061b33ddd3256ec4c4b97d7`**.

Leídos solo `2026-12-02 14-16-54.filtrada.md` y el registro. Ni la cruda (`.cruda-NO-LEER.*`) ni la
carpeta `-trabajo/`.

### A.3 Resultados y meses en la voz

- **Resultados: 0 segmentos visibles** dicen el resultado de una operación (ganada, perdida,
  objetivo, stop, saldo, R, dinero o el aspa). «Ahí nos entramos» y «entramos» ([02:34]-[02:36])
  hablan de entrar, no de cómo acabó.
- **Meses, años y días: ninguno en el texto visible** (ni «julio», ni un año, ni un día). Lo que
  Aleks oyó en el primer minuto («los primeros días de julio») no está en la filtrada: si lo dice,
  cae en el hueco sin texto de **00:37-01:12** («Voy a escoger la sesión» y después 35 s sin
  segmento), que Aleks escucha. Hasta saber el año, ningún intervalo de ese hueco se cita.
- Horas del día en la voz, sin fecha: «desde las 11», «de las 11 a las 3», «las 9 y 45, 10», «las
  11 y 45 aproximadamente, 12», «a las 7 y 1», «la 6». No sitúan el ejemplo en ningún mes.

### A.4 El mapa

Por intervalo (mm:ss del audio):

| Intervalo | Responde a | Qué hace |
|---|---|---|
| 00:00-00:27 | (1) | lee la pregunta 1 (S-1) entera, en voz alta |
| 00:27-01:35 | (1) | anuncia ejemplos; **hueco sin texto 00:37-01:12** («Voy a escoger la sesión») |
| 01:35-02:53 | (1) | sobre el gráfico: traza la zona lineal de M15 y, en M1, la toma «con cuerpo» que activa los puntos breaker |
| 02:53-05:05 | (1) | dónde queda el nivel de M15: no se actualiza en M1; espera al cierre de la vela de M15 |
| 05:05-05:10 | (1) | el bajo: «al revés» |
| 05:14-05:23 | (2) | lee la pregunta 2 (S-4) |
| 05:23-07:44 | (2) | rango de 4 horas sobre el gráfico, alcista: cuándo se actualiza y cuándo no |
| 07:45-08:11 | (2) | lo mismo, bajista |
| 08:11-08:31 | (3) | la frase de la 7a sobre la mitigación antes de las 7 (¿la lee o la dice? Aleks) |
| 08:31-09:52 | (3) | «la pregunta 3»; ejemplo 1, en la sesión de las 11 |
| 09:52-11:19 | (3) | ejemplo 2 (nivel de las 9:45-10, interacción hacia las 11:45-12) y la regla |
| 11:19-11:58 | (3) | ejemplo 3, «lo de la 6»: la toma a las 7 y 1 |
| 11:58-12:15 | ninguna | cierre («si hay alguna duda pues me lo dices») |

Por pregunta y punto, sin interpretar (CONTESTA, EN PARTE o NO LO DICE):

**(1) S-1, el alto de M15 cuando una M1 lo pasa con la mecha y vuelve**

| Punto | Marca | Lo que dice la filtrada |
|---|---|---|
| siempre | NO LO DICE | la palabra «siempre» solo sale cuando lee la pregunta ([00:00]). Lo más cerca: «eso es muy importante» ([05:03]) y «esto es un punto muy importante a tener en cuenta» ([00:00]) |
| el alto se queda | EN PARTE | «yo esta zona lineal de M15 no la voy a actualizar aquí, vale, ¿por qué? … Porque si yo me dirijo a M15, esta vela de aquí todavía no cierra en M15» ([02:59]-[03:04]); «tiene que cerrar esta vela de M15 donde se encuentra dentro esta vela de M1 para yo ver si cumple las condiciones o no para yo poder actualizar mi zona lineal de M15 o pues trazar otra» ([03:15]-[03:20]); «yo no actualizaría esta zona lineal de M15 aquí ni aquí» ([03:47]). Depende del gráfico («aquí», «esta vela») |
| varias velas | EN PARTE | «no significa que voy a ir actualizando esta zona lineal de liquidez, aquí, aquí, aquí no, sino que en M15 nos enfocamos para trazar las zonas lineales de M15 en M15 y para poder actualizar también» ([04:51]-[05:03]). No dice «varias velas seguidas»; depende del gráfico |
| el bajo | CONTESTA | «si estamos buscando, trazamos por debajo, pues sería al revés» ([05:07]-[05:10]) |
| otra cosa que dice | — | «aquí ya me da otra vela bajista, entonces yo aquí ya podría atrasar mi zona lineal de M15» ([04:21]-[04:26]) y la zona lineal de M1 como cosa aparte ([04:00]); dependen del gráfico |

**(2) S-4, el rango de 4 horas**

| Punto | Marca | Lo que dice la filtrada |
|---|---|---|
| siempre | NO LO DICE | «siempre» solo al leer la pregunta ([05:15]-[05:23]); dice «y así consecutivamente» ([07:44], [07:55]) |
| del alto al bajo de la vela que rompe y cierra de su color | EN PARTE | «rompe con vela verde, cierra de color verde, que es lo importante, pero rompió el alto» ([05:23]); «actualizaría mi rango aquí» ([05:55]). No dice de dónde a dónde va el rango nuevo: depende del gráfico. (Sí lo dijo la nota de las 7:16 del 2026-12-01, 01:09: «va de esa misma vela verde, se traza el punto alto y el punto bajo».) |
| al revés | CONTESTA | «Si va a romper por debajo y me va a hacer un cambio de rango tendría que hacer una vela roja y romperlo con mecha o con cuerpo, pero que cierre roja» ([06:09]-[06:14]); «Pues bajista también. … Rango aquí. Rompimiento por debajo con cuerpo. Continúo operando bajistas» ([07:45]-[07:50]) |
| para Aleks, con el gráfico | — | «El rango de aquí se podría pasar aquí, ¿vale? Porque esto sería como una… esta parte de este impulso. Pero no ha roto por debajo» ([07:28]-[07:35]); y en el bajista: «ya esa vela es verde, entonces yo cambio a buscar operativas alcistas. Entonces, aquí, no me rompe por debajo, busco operativas alcistas» ([07:55]). Las dos dependen del gráfico y la sesión no las interpreta |

**(3) A-43, la liquidez de M15 tomada antes de las 7**

| Punto | Marca | Lo que dice la filtrada |
|---|---|---|
| lo que dijo en la 7a | EN PARTE | «La liquidez de M15 antes de las 7 es una sesión no digita que si la mitigación es antes de las 7 no es válida y tiene que mitigarse con la liquidez de esa sesión» ([08:11]). El ASR está roto en «es una sesión no digita»: si es él leyendo la pregunta o diciéndolo, lo dice Aleks |
| la de las 6:45 | NO LO DICE | no habla de una toma a las 6:45. Su ejemplo 3 («lo de la 6») es un nivel que se toma «a las 7 y 1» ([11:22]-[11:54]) |
| la de las 7:20 | NO LO DICE | — |
| si no vuelve a tomarla | NO LO DICE | — |
| la regla que da | — | «tiene que ser la zona lineal de liquidez no mitigado, y o sea, se puede usar, se puede usar, yo digo que, o sea, lo digo y es una regla, se puede usar, pero con esa condicional» ([11:05]-[11:15]); ejemplo 2: el nivel de las 9:45-10 que el precio no ha tocado antes vale para la sesión de las 11 si interactúa hacia las 11:45-12, «pero si hay una vela … hubiera llegado hasta aquí, ahí se cortaría la interacción … con este nivel, no, ya no nos sirve» ([10:33]-[10:58]); ejemplo 1: «si aquí esta vela no hubiera estado y hubiera esta liquidez llegado a mitigar aquí, hubiera sido válido … pero yo no considero ninguna operación por ese hecho» ([09:44]-[09:52]); ejemplo 3: «una toma de liquidez en la zona lineal de M15 a mi ya me valía para poder trazar entradas … me activa a las 7 … aquí lo hace con mecha, aquí ya con cuerpo, o sea, a las 7 y 1, entonces yo ya podría pues tratar de buscar alguna operación» ([11:34]-[11:58]) |

**Frases que dependen del gráfico** (las de arriba con «aquí», «esta vela», «este nivel»): todas las
de (1) salvo el bajo; las de (2) salvo «al revés»; los tres ejemplos de (3). Ninguna se puede leer
sin la pantalla, y la pantalla no se abre (A.1).

**Intervalos tapados: ninguno** (0 segmentos). **Huecos sin texto de más de 6 s**, para que Aleks
los escuche: 00:37-01:12 (35 s), 01:35-01:50, 02:00-02:09, 03:28-03:47, 05:48-05:55,
06:43-06:52, 08:42-08:48, 08:51-09:17 (26 s), 11:58-12:07.

### Lo que contradice algo ya fijado (regla del bloque B)

- **A-43.** Si [08:11] y [11:05]-[11:15] son del trader y dicen lo que dicen, una liquidez mitigada
  antes de las 7 no vale: es `no_cuenta`. Choca con `toma_antes_de_la_ventana = cuenta` (CONFIRMED;
  S-15 de la sesión 4, «¿lo usas para operar a partir de las 7? Sí.», `ev-v10-014613-6cf002b2`,
  `fb-2026-10-04-sesion-04-c3d0c855`) y con la nota de las 8:40 del 2026-12-01, 00:42 («sí, la 5 es
  sí, siempre sí, si coincide esa toma de liquidez lineal con la toma dentro de la sesión también es
  válido, eso está explicado en el vídeo»). Casa con lo de la 7a (`ev-v19-012529-685ae24d` y
  `ev-v19-012650-4f9f20ec`) y con «la toma ya dentro» de la sesión 3 (`ev-v9-004533-d075b080`).
  No se pisa: va a la respuesta del consultor con las fuentes.
- **A-35.** Nada de lo visible contradice `solo_la_contraria`: dice que en M1 no se actualiza el
  nivel de M15 y que se decide al cierre de la vela de M15; no nombra la mecha de la vela contraria.
  `ev-v15-000553-9d95178a` («se actualiza el de la mecha») sigue sin CORRECT y en tensión.
- **A-58.** [07:28]-[07:35] y [07:55] dependen del gráfico y podrían no casar con ADR-0094 (el rango
  que se «pasa» a «esta parte de este impulso»; cambiar a alcistas con una vela verde sin ruptura).
  Sin la pantalla la sesión no lo sabe: a Aleks.

### Lo que no pude medir

- **El año y los días de julio** que enseña el trader: la filtrada no los trae (A.3). Si los dice,
  está en un hueco sin texto; lo dice Aleks (pregunta 2).
- **Si [08:11] es el trader leyendo la pregunta o diciéndolo él**: el ASR está roto en «es una
  sesión no digita».
- **Todo lo que depende del gráfico** («aquí», «esta vela», «este nivel»): la pantalla no se abre.
- **Lo que hay en los huecos sin texto** (A.4).
- La exposición si el vídeo es de julio de 2024: la filtrada ya está leída (con orden del encargo,
  A.2) antes de saber el año. No trae fechas ni resultados, pero sí horas de tres ejemplos
  ([09:30]-[10:46], [11:50]-[11:54]). Lo dice la fila de HOLDOUT del día y es la decisión 4.

## Las exposiciones declaradas

La fila del 2026-12-02 de `HOLDOUT-EXPOSICIONES.md` (0.1). Lo que pasa de ella: nada hasta aquí. Lo
que depende del año, en la fila que se escriba con la respuesta de Aleks.

## PARADA 1 · Lo que necesito que decidas

Las preguntas a Aleks, copiadas tal cual del encargo:

1. «Escucha el vídeo entero, solo el audio y con la pantalla tapada. ¿Cada frase dice lo que transcribe el ASR? Corrige lo que no. De los intervalos tapados, ¿qué dice? No me digas resultados de ninguna operación.»
2. «¿De qué año y de qué días de julio dice que son los gráficos que enseña? ¿Nombra algún otro mes o día? ¿Dice algún resultado? Solo sí o no. Y en el primer minuto de esta mañana, ¿miraste la pantalla? Si la miraste, ¿qué fecha o qué mes se veía, si se veía alguno?»
3. «Para cada pregunta, con sus palabras: S-1, ¿dice "siempre"? ¿Qué dice de varias velas seguidas y del bajo? S-4, ¿dice "siempre"? ¿Qué dice de la ruptura por abajo? A-43, ¿con cuál busca entrada: la de las 6:45, la de las 7:20 o ninguna? ¿Y si solo la toma a las 6:45? ¿Dice algo de lo que dijo en la 7a?»
4. «Pega el WhatsApp que le mandaste ayer tal como salió y dime a qué hora lo enviaste.»
5. «¿A qué hora escuchaste el vídeo?»

Para la pregunta 1, no hay intervalos tapados (0 segmentos): lo que hay que escuchar son los huecos
sin texto (A.4), sobre todo **00:37-01:12** y **08:51-09:17**, y estas frases: [02:59]-[03:20],
[04:21]-[04:43] y [04:51]-[05:10] de S-1; [05:23], [05:55], [07:28]-[07:35] y [07:55] de S-4; y
[08:11] (¿la lee o la dice?), [09:44]-[09:52], [10:46]-[10:58] y [11:05]-[11:15] de A-43.

Y las decisiones, con lo medido:

0. **A-35 (S-1).** No dice «siempre»; dice que en M1 no se actualiza el nivel de M15, que se decide
   al cierre de la vela de M15 («para … actualizar mi zona lineal de M15 o pues trazar otra») y que
   en el bajo es al revés; lo de varias velas, solo sobre el gráfico («aquí, aquí, aquí no»). Nada
   visible contradice `solo_la_contraria` ni nombra la mecha de la vela contraria. Opciones:
   (a) SIGUE ABIERTA y bloqueante, el valor sin cambio y DEFAULT_AMBIGUOUS, sin `fb-`; la pregunta,
   a R4.6 sobre una lámina con varias M1 que pasen el alto con la mecha y la vela de M15 cerrada;
   (b) SIGUE ABIERTA y `liquidez_m15_mecha_que_vuelve` → CONFIRMED con un CONFIRM sobre el
   parámetro (desviación declarada, precedente de `liquidez_m15_pivote_formado`); (c) RESUELTA, solo
   si Aleks oye «siempre» o una regla dicha como regla. Recomiendo (a): el trader no dice el valor
   (no nombra la contraria) ni «siempre», y su respuesta depende del gráfico. Coste de (b): un
   CONFIRMED sobre un valor que no nombró.
1. **A-58 (S-4).** No dice «siempre» («y así consecutivamente»); da la condición (romper con mecha o
   con cuerpo y cerrar del color) y la contesta al revés; de dónde a dónde va el rango nuevo no lo
   dice en el vídeo, solo sobre el gráfico (lo dijo la nota de las 7:16 del 2026-12-01: «va de esa
   misma vela verde, se traza el punto alto y el punto bajo»). [07:28]-[07:35] y [07:55] podrían no
   casar con ADR-0094 y solo se leen con la pantalla. La regla de PREGUNTAS-7B («cualquier otra →
   `otra` con ADR») no aplica: la apartaste el 2026-11-22 y este encargo prohíbe ADR nuevos (0.0.7).
   Opciones: (a) SIGUE ABIERTA y `sesgo_h4_rango_nuevo` → CONFIRMED `vela_que_rompe_con_su_color`
   con un CONFIRM cuyo literal es el de la nota de las 7:16 (01:09) más el del vídeo ([06:09]-[06:14],
   al revés), desviación declarada; (b) SIGUE ABIERTA sin cambio; (c) RESUELTA, solo con «siempre»
   oído por Aleks. Recomiendo (a) si Aleks no oye en [07:28]-[07:35] ni en [07:55] otra regla; si la
   oye, (b). Coste de (a): una `fb-` de una nota del 2026-12-01 (desviación de B.1, que tú decides).
2. **A-43, CONTRADICE algo fijado** (regla del bloque B). Dice como regla («lo digo y es una regla»,
   [11:14]) que la zona lineal de M15 se puede usar si no está mitigada, y en [08:11] que una
   mitigación antes de las 7 no es válida. Fuentes que casan: `ev-v19-012529-685ae24d` y
   `ev-v19-012650-4f9f20ec` (7a), `ev-v9-004533-d075b080` («la toma ya dentro»). Fuentes que chocan:
   `toma_antes_de_la_ventana = cuenta` (`fb-2026-10-04-sesion-04-c3d0c855`, S-15: «¿lo usas para
   operar a partir de las 7? Sí.», `ev-v10-014613-6cf002b2`) y la nota de las 8:40 del 2026-12-01
   («sí, la 5 es sí, siempre sí, si coincide esa toma de liquidez lineal con la toma dentro de la
   sesión también es válido, eso está explicado en el vídeo»), que remite a este vídeo. No habla de
   las 6:45 ni de las 7:20: su ejemplo es un nivel que se toma a las 7 y 1. Con el motor de hoy
   (0.3), `no_cuenta` hace exactamente «mitigada antes de las 7, no vale en toda la sesión, ni
   retomada a las 7:20», sin una línea de código. Opciones: (a) A-43 RESUELTA con un CORRECT de
   `toma_antes_de_la_ventana` a `no_cuenta` y un RESOLVE_UNKNOWN, si Aleks confirma que [08:11] es del
   trader y la regla de [11:05]-[11:15]; las filas declaradas de julio las das tú (las sesiones con
   una toma antes de las 7 que hoy abren escenario; la sesión no las ha contado); y B.4 entra;
   (b) SIGUE ABIERTA, nada cambia, y la contradicción va a R4.6 con dos láminas (la de las 6:45 que
   se queda debajo y la de las 6:45 retomada a las 7:20); (c) CONFIRMED `cuenta`: contradice el vídeo.
   Recomiendo (a) con la condición, porque es una regla dicha como regla y casa con la 7a y la sesión
   3; si Aleks no lo confirma, (b). Coste de (a): pisa S-15 de la sesión 4 (con su registro como
   antecedente), cambia el comportamiento de julio y no se sabe cuánto hasta la corrida final.
3. **A-35 `bloqueante`**, solo si 0 cierra A-35: (a) pasa a false en el mismo commit, comprobando
   `validation/knowledge.py:845-848` y `cases/cuestionario.py:132`; (b) se queda true. Recomiendo (a)
   si se cierra. Con 0 (a), no aplica.
4. **El año de julio y lo ya leído.** Si Aleks dice 2026: construcción, nada que hacer. Si dice
   2024: (a) los literales de regla entran (no traen fecha ni resultado) y las horas de los tres
   ejemplos de A-43 ([09:30]-[10:46], [11:50]-[11:54]) no se citan; la exposición se declara en
   HOLDOUT y pasa al D0 de la rama de julio de 2024; (b) no entra ningún literal del vídeo y todo
   espera a la rama de julio. Recomiendo (a): lo que activa es la regla, no el día. Coste de (b): no
   se activa nada hasta esa rama.
5. **El nombre en el corpus (A.5):** `video-whatsapp-2026-12-02-0833-respuestas.mp4`, con la hora de
   llegada que dice Aleks (08:33). El nombre original, `2026-12-02 14-16-54.mp4`, lleva otra hora
   (de grabación, probablemente en el huso del trader). Recomiendo 0833, como las notas del
   2026-12-01 (hora de WhatsApp).
6. **C.5, la espera de FTMO en `docs/runbooks/F17-ORDENES.md`** (:13-21 y :1103-1104, herencia 3
   del auditor): (a) no se toca en la rama; la línea de A.2 y A.5 del cierre dice que FTMO contestó,
   con la remisión, y que la medida sigue sin correrse; (b) entra en el contrato para un recuadro.
   Recomiendo (a): el runbook dice «no se lanza hasta que FTMO conteste» y sigue sin lanzarse por tu
   decisión del 27-nov, así que no queda falso.

Espero tu respuesta a la PARADA 1. Mientras, el bloque C.

## Respuesta a la PARADA 1 (2026-12-02): las respuestas de Aleks y la del consultor

Copiadas tal cual, en el mismo mensaje y en este orden (los corchetes son del mensaje, sin
rellenar al recibirlo):

> RESPUESTAS DE ALEKS A LA PARADA 1 (2026-12-02):
> 1. Escuché el vídeo entero, solo el audio. Corrijo el ASR donde no dice lo que transcribe: [tus correcciones, o «ninguna»]. En 08:51-09:17 no dice nada relevante. En 08:11 solo lee la pregunta y dice que para responderla mirará el gráfico. En 11:05 dice: «tiene que ser la zona lineal de liquidez no mitigado, se puede usar y es una regla, con esa condicional». En 07:28 dice: «el rango de aquí se podría pasar aquí, porque esa zona es como un impulso que no ha roto por debajo para seguir buscando operaciones alcistas».
> 2. Los gráficos de julio son de 2026. No nombra ningún otro mes ni día y no dice ningún resultado. Esta mañana, en el primer minuto, [miré / no miré] la pantalla[; si la miraste: lo que se veía].
> 3. S-1: [lo que dice]. S-4: lo de 07:28. A-43: más allá de 11:05 no lo deja claro con sus palabras; se lo pregunté por escrito y contestó con audios (punto 6).
> 4. El WhatsApp que le mandé el 2026-12-01 a las [hora]: [pega el texto tal como salió].
> 5. Escuché el vídeo hacia las [hora] del 2026-12-02.
> 6. Hoy, a las [hora], le mandé este WhatsApp: «Hola, gracias por el vídeo, quedó muy claro. Una última cosa sobre la liquidez de M15 antes de las 7, para no equivocarnos. Si puedes, contéstame por escrito: 1. Si a las 6:45 el precio pasa tu alto de M15 y después de las 7 ya no lo vuelve a pasar, ¿buscas entrada después de las 7? Sí o no. 2. Si a las 6:45 lo pasa, vuelve a bajar y a las 7:20 lo vuelve a pasar, ¿buscas entrada con la de las 7:20? Sí o no. 3. ¿Lo haces siempre así? ¡Gracias!» [si lo cambiaste, pega el que salió]. Contestó con [n] audios, llegados hacia las [hora], que dejé en la misma carpeta del vídeo.
>
> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1 (2026-12-02) · trabajo/activar-respuestas-2026-12-02. Cópiala tal cual al final del encargo y al informe, con las respuestas de Aleks que van encima.
>
> 0 · Antes de nada: di en el informe cómo mediste 0.0.14 después de que la guardia negara el guion del scratchpad. Si lo mediste con el mismo código reescrito para que la guardia no lo viera, es rodearla: PARADA de ese punto, y el dato se vuelve a medir por una vía que la guardia permita.
>
> 1 · A-35: sigue ABIERTA y bloqueante, sin cambio de valor y sin fb-. Acepto tu recomendación: en el vídeo no dice «siempre», no nombra la vela contraria y lo de varias velas solo lo explica sobre el gráfico (SESION-DE-PREGUNTAS.md:259-261). Va a la sesión siguiente (R4.6), sobre una lámina.
>
> 2 · A-58: sigue ABIERTA y sesgo_h4_rango_nuevo sigue DEFAULT_AMBIGUOUS, sin fb-. Cambio respecto a tu recomendación: en 07:28 el trader da otro criterio (el rango se podría pasar a una zona de impulso que no ha roto por debajo), con un «podría» y señalando el gráfico. No confirma «alto y bajo de la vela que rompe» y no es una regla general. Va a R4.6 sobre una H4 real, con 07:28 como «Lo que nos has dicho».
>
> 3 · A-43, LOS AUDIOS NUEVOS (amplían el bloque A; misma mecánica, sin fotogramas):
>    A.1' Mide nombre, bytes, sha256 y duración (ffprobe, solo metadatos) de cada audio nuevo de la carpeta del Escritorio. Si la carpeta trae otra cosa además del vídeo y esos audios, PARADA.
>    A.2' Transcribe cada uno con --suelto, desde la raíz y sobre el fichero del Escritorio, y lee solo la .filtrada.md y el .registro.txt. Aplica las mismas reglas de A.3 (resultados y meses en la voz).
>    A.4' Mapa por audio de los tres puntos del WhatsApp de hoy (punto 6 de Aleks): (1) solo la toma de las 6:45: ¿busca entrada? sí / no / no lo dice; (2) la retoma de las 7:20: ¿busca entrada con ella? sí / no / no lo dice; (3) «siempre»: sí / no / no lo dice. Cada uno con su minuto y el texto de la filtrada, y marcando lo que dependa del gráfico.
>    A.5' Al corpus, con el vídeo: audio-whatsapp-2026-12-02-<HHMM>-a43.ogg (con -1, -2… si hay varios del mismo minuto), por la misma vía de A.5.
>    PARADA 1b, corta: el mapa A.4' y las frases que citarías. Aleks escucha los audios y confirma o corrige cada frase.
>    Con su confirmación, el destino ya queda fijado:
>    - (1) NO, (2) NO y «siempre» → A-43 RESUELTA con un CORRECT sobre toma_antes_de_la_ventana a no_cuenta (precedente de la acción: fb-2026-10-04-sesion-04-c3d0c855; el motor ya lo hace con no_cuenta, según tu 0.3). Es la corrección de su contradicción (sesión 4, S-15, ev-v10-014613-6cf002b2, y la nota de las 8:40 del 2026-12-01, frente a la 7a, ev-v19-012529-685ae24d y ev-v19-012650-4f9f20ec, la sesión 3 y 11:05 del vídeo), con las dos versiones delante y por escrito.
>    - (1) SÍ, (2) SÍ y «siempre» → A-43 RESUELTA con un RESOLVE_UNKNOWN de valor cuenta, sin cambio de valor, solo si tu 0.3 dice que con cuenta la retoma de las 7:20 también abre escenario. Si no lo dice, PARADA.
>    - (1) NO y (2) SÍ → la toma tiene que darse dentro de la sesión, y la retoma vale. Ninguno de los dos valores lo hace (con no_cuenta el nivel mitigado no vale en toda la sesión): es motor, PARADA de A-43, y va a su propia rama.
>    - Cualquier otra combinación, sin «siempre», con un «depende» o en dos sentidos → A-43 sigue ABIERTA, sin fb- ni cambio de valor, y va a R4.6 con dos láminas.
>    - Si A-43 se cierra: los cinco sitios, test_kit.py y los tests de 0.0.15 que la congelan, cambiando de sentido A PROPÓSITO; la guardia de «en parte» con B.4 tal cual; un recuadro en ADR-0062 junto a su §2; la descripción de toma_antes_de_la_ventana con la historia completa y sus fuentes; y, si el valor cambia, tests/unit/test_escenarios_por_sesion.py:52, que fija cuenta y cambia A PROPÓSITO. El fb- va con --medio audio, la grabación por su ruta del manifiesto y t0 y t1 de la filtrada, que compruebas tú contra la duración.
>    - Filas declaradas, solo si el valor cambia a no_cuenta: ANTES de cambiarlo, saca de la corrida base de julio, con `motor decisiones` sobre el código de main, la lista de las órdenes del bot cuyo escenario nace de una liquidez tomada antes de ventana_inicio. Solo (día, sesión, hora, dirección), sin R ni resultado, commiteada en los anexos. La declaración: esas órdenes deberían desaparecer en la corrida final, ninguna fila del bot debería aparecer y, si alguna era pareja del trader, se pierde y se dice. CASA si delta_julio.py da exactamente eso; si no, PARADA, y no se retoca nada.
>
> 4 · Lo demás de B:
>    - B.5 para A-48, como estaba.
>    - En ambiguedades.yaml, en el texto de A-35 y A-58 (y en el de A-43 si sigue abierta), una línea «RESPONDIDA EN PARTE el 2026-12-02 (vídeo del trader)» con el literal confirmado por Aleks y su minuto: para A-58, 07:28; para A-43, 11:05; para A-35, el que propongas de lo que Aleks confirmó, o ninguno si no hay ninguno dicho con palabras.
>    - spec docs --escribir y spec_version, con el trailer Fuente: que pida el repo (si un commit no tiene fb- ni ev-, el ADR de la pieza; verifícalo y dilo).
>    - B.6 solo para lo que el cambio de A-43 vuelva falso y para lo que ya lo era (pivotes_m15.py:32, si lo es), con la misma condición de solo comentarios.
>
> 5 · D0: si A-43 cambia de valor, hay corrida final con las filas declaradas del punto 3. Si no cambia ningún valor, no hay corrida final, y es desviación declarada del recuadro de ADR-0093 §4: no hay nada que medir, y el control de la fase 0 queda como única corrida.
>
> 6 · El año es 2026 y julio de 2026 es construcción: no hay exposición nueva. Lo que Aleks diga de la pantalla en el primer minuto se declara hoy, tal como lo diga.
>
> 7 · El nombre del vídeo en el corpus: video-whatsapp-2026-12-02-0833-respuestas.mp4. C.5: no toques F17-ORDENES.md. Aceptado.
>
> 8 · Para la fila de ERRORES-RECURRENTES del cierre, dos errores del consultor: (a) dar por bueno en el chat del 2026-12-01 «A-35 resuelve con matiz, A-43 resuelve» sin contrastarlo con lo pre-registrado, con SESION-DE-PREGUNTAS ni con la 7a; (b) «PROJECT_STATE a unos 10 bytes del tope», cuando eran 189.
>
> 9 · Para la orden de cierre, además de lo del encargo: la F y R4.6 llevan A-35, A-58 (con 07:28) y, si sigue abierta, A-43 a la sesión siguiente.
>
> Mientras tanto: el bloque C. Después de la PARADA 1b: lo que quede del B, la CI por fix/, el revisor y la entrega.

## 3. La respuesta a la PARADA 1, aplicada hasta la PARADA 1b

**Los huecos del mensaje.** Las respuestas de Aleks llegaron con corchetes sin rellenar (las
correcciones del ASR, si miró la pantalla en el primer minuto, lo que dice de S-1, la hora y el
texto del WhatsApp del 2026-12-01, la hora de escucha, la hora del WhatsApp de hoy y la de los
audios). Pedidos a Aleks el 2026-12-02; lo que conteste se copia tal cual debajo de este informe y
la pantalla del primer minuto va a su fila de HOLDOUT (respuesta, 6).

**Punto 0, cómo se midió 0.0.14.** La guardia negó el primer guion de la carpeta de trabajo porque
nombraba la raíz del repo y recorría `docs/validation` con un `glob` («el codigo nombra la carpeta
C:\Users\USER\Desktop\Bot v3, que contiene material protegido, y no se puede decidir que abrira
dentro»; su «Como reescribirlo»: «rutas LITERALES de ficheros que se puedan leer, o la CLI del
proyecto»). La sesión lo rehízo con las siete rutas literales de `SESION-0*-EXTRACCION.md` y el
mismo código, que es la forma que la propia negativa da, sobre ficheros que se leen sin puerta; no
cambió qué se leía. Para que no dependa de esa lectura, **se volvió a medir sin reescribir nada**,
con el código del propio test (igual al de `main`), desde la raíz:

```
uv run python -c "from tests.unit.test_en_parte_no_se_cierra import EXTRACCIONES, solo_en_parte; print([p.name for p in EXTRACCIONES]); print(sorted(solo_en_parte([p.read_text(encoding='utf-8') for p in EXTRACCIONES])))"
['SESION-02-EXTRACCION.md', ..., 'SESION-08-EXTRACCION.md']
['A-13', 'A-43', 'A-53']
```

La guardia lo dejó pasar y da lo mismo. 0.0.14 sigue CIERTA, con esta segunda medida como la que
cuenta.

**Puntos 1, 2, 6 y 7**, aplicados en lo que toca a esta parte: A-35 y A-58 siguen ABIERTAS, sin
cambio de valor y sin `fb-` (sus líneas «RESPONDIDA EN PARTE», en B); el año es 2026 (fila de
HOLDOUT de las 10:23); el nombre del vídeo en el corpus, `video-whatsapp-2026-12-02-0833-respuestas.mp4`;
`F17-ORDENES.md` no se toca.

### A.1' Los tres audios

La carpeta, a las 10:12 (`ls -la`): el vídeo, lo que escribió su transcripción (filtrada, registro,
cruda y carpeta `-trabajo/`) y tres audios. Nada más: no hay PARADA. sha256 por la sesión; bytes y
duración por Aleks con `ffprobe` («!»), porque la guardia lo niega sobre un `.ogg` («no es un
contenedor de video reconocido»; la misma negativa que G.9 ya recoge):

| Audio | Bytes | Duración (`ffprobe`) | Registro | sha256 |
|---|---|---|---|---|
| `WhatsApp Ptt 2026-12-02 at 10.10.06 AM.ogg` | 79 701 | 31,8465 s | 31,8 s · 2 segmentos | `0992d4ea852148e89e7a91fd1defffa4c2286b714e60d8173aa45b8b5e53ac7d` |
| `WhatsApp Ptt 2026-12-02 at 10.11.00 AM.ogg` | 73 124 | 29,4265 s | 29,4 s · 1 segmento | `04630479a638e5429e5fa0d63d5d35eca4b96f247f965d9c488074a3f1358a64` |
| `WhatsApp Ptt 2026-12-02 at 10.11.15 AM.ogg` | 33 840 | 13,8865 s | 13,9 s · 2 segmentos | `df3ec8841584ca899dbb59ae1a552c710661df2159f1932a4145183de3c7be08` |

### A.2' La transcripción

Una orden por audio, desde la raíz y sobre el fichero del Escritorio, hacia las 10:15:
`uv run python scripts/transcribir_sesion.py --audio "C:\Users\USER\Desktop\respuestas-trader-2026-12-02\WhatsApp Ptt 2026-12-02 at <hh.mm.ss> AM.ogg" --suelto`.
Los tres: 0 en cuarentena, 0 tapados, 0 `[NO CITABLE]`. La fila de HOLDOUT se escribió a las 10:23 y
las filtradas se leyeron después. Leídos solo las `.filtrada.md` y los registros. **A.3: 0
resultados, 0 meses, años o días**; solo horas («6 y 45», «7»).

### A.4' El mapa de los tres puntos del WhatsApp de hoy

| Punto | Marca | Audio y minuto | Texto de la filtrada |
|---|---|---|---|
| (1) solo la toma de las 6:45: ¿busca entrada? | **NO** | 10.11.15 [00:00]-[00:09] | «Pero si la vela, por ejemplo, después, o sea, se desarrolla una vela que está entre las 6 y 45 y 7, esa vela está fuera del horario. Entonces no, y llega a tomar esa liquidez, pues no cuenta.» |
| | (lo mismo, como regla) | 10.10.06 [00:00]-[00:30] | «… la toma, la toma en M1, tiene que estar, la vela que toma esa liquidez, esa liquidez tiene que estar en el horario, en la sesión.» |
| (2) la retoma de las 7:20: ¿busca entrada con ella? | **NO LO DICE** con la secuencia de la pregunta (tomada a las 6:45 y retomada a las 7:20) | 10.11.00 [00:00] | «La única manera que no sea válido esa toma de liquidez, pues sería que esté fuera, o sea, la vela de M1 que toma la zona lineal de liquidez de M1 esté fuera de horario, o sea, supongamos que tenemos trazada a las 6 y 45 una zona lineal de liquidez, entonces, si es a partir de las 7, si hay alguna vela que toma a partir de las 7, es válido.» Su ejemplo es un nivel TRAZADO a las 6:45 y tomado después de las 7, no uno tomado a las 6:45 y retomado. «La única manera» se puede leer como un SÍ para la de las 7:20, pero eso es lectura: lo dice Aleks. «de M1» en «zona lineal de liquidez de M1» puede ser «de M15» mal oído |
| (3) «siempre» | **NO** | 10.10.06 [00:00] | «… yo en el video especificé que, por lo general, o sea, a veces, claro, no necesariamente, lo que importa es que se pueda apoyar de zonas lineales de liquidez, o sea, marcadas fuera del horario, pero la toma … tiene que estar … en el horario, en la sesión.» Dice «por lo general … a veces … no necesariamente» (de qué, lo dice Aleks: de apoyarse en zonas marcadas fuera del horario o de la regla entera); y «la única manera» (10.11.00) suena a regla. Sin la palabra «siempre» |

Nada depende del gráfico: son notas de voz sin pantalla.

**Lo que se sigue de las reglas fijadas en la respuesta (punto 3), si Aleks lo confirma tal cual:**
(1) NO y (3) sin «siempre» → «cualquier otra combinación, sin "siempre"…» → **A-43 SIGUE ABIERTA**,
sin `fb-` ni cambio de valor, a R4.6 con dos láminas. Y si Aleks oye en (2) un SÍ (la toma dentro
de la sesión vale aunque el nivel se tomara antes) y una regla general: (1) NO y (2) SÍ → **motor,
PARADA de A-43 y a su propia rama**, porque ni `cuenta` ni `no_cuenta` lo hacen (0.3). En ninguno
de los dos casos cambia un valor, así que no hay `motor decisiones` ni corrida final (respuesta, 5).

### PARADA 1b

Aleks, escucha los tres audios y confirma o corrige cada frase de la tabla de A.4' (minuto y texto).
En particular:

1. 10.11.15 [00:00]-[00:09]: ¿dice «Entonces no, y llega a tomar esa liquidez, pues no cuenta»?
2. 10.11.00 [00:00]: ¿dice «zona lineal de liquidez de M1» o «de M15»? ¿Y dice algo de un nivel ya
   tomado a las 6:45 y vuelto a tomar a las 7:20, o solo de uno trazado a las 6:45?
3. 10.10.06 [00:00]: ¿a qué se refiere «por lo general, o sea, a veces, claro, no necesariamente»?
   ¿Dice «siempre» en algún sitio?

Las frases que citaría: las de la tabla de A.4', con tu versión donde corrijas.

## 4. Bloque C · Pagos pequeños

### C.1 · Las rutas del Escritorio desde el 2026-12-01

El 2026-12-01 Aleks movió 53 elementos del Escritorio a `Desktop\Bot v3 - archivo\` y a
`Desktop\2026-II UP\` con el guion del consultor `ordenar-escritorio-2026-12-01.ps1`, verificados por
sha256 (10 330 ficheros, 0 distintos); `Bot v3`, `Backtest-costes-2024` y `TRADING` no se movieron.
El mapa de ese traslado entra como
`docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/MAPA-ESCRITORIO-2026-12-01.csv`:

- de dónde sale: `cp -n` de `C:\Users\USER\Desktop\Bot v3 - archivo\_manifiesto\MAPA-ESCRITORIO-2026-12-01.csv`,
  sin abrir nada más de `_manifiesto` (el manifiesto por fichero no entra);
- pasado a LF con un guion de la carpeta de trabajo de la sesión que comprueba antes que la copia es
  byte a byte el original; solo cambian los finales de línea;
- **el original: 8060 bytes, sha256 `f64c5e6ae405e3ff5d02dc725576b7decfe5d797eafcd58a949ec8d4c005dd74`**
  (UTF-8 sin BOM, 54 CRLF); **la copia en LF: 8006 bytes, sha256
  `13be0b56b559d8f393067c518f5dd0c3060b9ebb9d8c918134cfc0e73d944e1d`**; 53 filas de 5 columnas,
  todas «movido y verificado»; la suma de `ficheros`, 10 330.

**Una ruta del Escritorio citada en un documento anterior se busca en la columna `ruta_vieja`**; su
sitio de hoy es la `ruta_nueva` de la misma fila. Los documentos cerrados no se tocan. Lo dice
también el README del anexo. Ninguna guardia se quejó del CSV (el `make check` de su commit, abajo).
Una primera copia, hecha antes del primer `make check` de la rama, se sacó del árbol para no romper
su sello y se rehízo con `cp -n` en este commit.

## Respuesta a la PARADA 1b (2026-12-02): las respuestas de Aleks y la del consultor

Copiadas tal cual, en el mismo mensaje y en este orden:

> RESPUESTAS DE ALEKS A LA PARADA 1b (2026-12-02), con lo que faltaba de la PARADA 1:
> 1. 10.11.15: confirmo tal cual, dice «Entonces no, y llega a tomar esa liquidez, pues no cuenta».
> 2. 10.11.00: dice «la única forma de que no sea válida esa liquidez sería si la vela que toma la zona de M1 está fuera. Si se supone que a las 6:45 se tiene trazada la zona de liquidez, entonces a partir de las 7, si hay alguna vela que toma, entonces válido». Habla de un nivel trazado a las 6:45 y tomado después de las 7, no de una retoma.
> 3. 10.10.06: «por lo general, a veces, no necesariamente» se refiere a que se apoya en zonas de liquidez marcadas fuera del horario; la toma tiene que ocurrir dentro del horario. No dice «siempre».
> Lo que faltaba de la PARADA 1:
> - Correcciones del ASR del vídeo: ninguna.
> - Esta mañana, en el primer minuto, no miré la pantalla.
> - S-1 en el vídeo (referido, no literal): dice que es importante tenerlo en cuenta y busca una operativa con la zona de liquidez por arriba para ejemplificarlo; hacia 1:53 dice que en esa zona traza su zona de liquidez y que, como no sabemos qué hizo el precio en esa zona en M15, en M1 para entrar se tiene que desarrollar una toma en M1 con cuerpo: para entrar tiene que existir una toma de liquidez de la zona lineal de M15.
> - Las horas de envío de los WhatsApp del 2026-12-01 y de hoy no las doy: no son relevantes. El de hoy es el texto que me pasó el consultor; los audios llegaron hacia las 10:10-10:11 (es la hora de su nombre).
>
> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1b (2026-12-02) · trabajo/activar-respuestas-2026-12-02. Cópiala tal cual al final del encargo y al informe, con las respuestas de Aleks que van encima.
>
> 0 · Punto 0: aceptado. Rehacer el guion con rutas literales, que es la forma que indica la propia guardia, y volver a medir con el código del test de main no es rodearla.
>
> 1 · A-43: la respuesta 3 de Aleks dice que la regla «la vela que toma esa liquidez tiene que estar en el horario, en la sesión» (10.10.06, junto con 10.11.15) está dicha como regla general: «por lo general, a veces» se refiere a que las zonas pueden marcarse fuera del horario, no a la toma. Por tanto:
>    - CORRECT sobre toma_antes_de_la_ventana a no_cuenta (precedente de la acción: fb-2026-10-04-sesion-04-c3d0c855). Contesta exactamente la pregunta del parámetro: una liquidez tomada antes de la primera sesión no vale para operar dentro de ella. Es la corrección de su contradicción (sesión 4, S-15, ev-v10-014613-6cf002b2, y la nota de las 8:40 del 2026-12-01, frente a la 7a, ev-v19-012529-685ae24d y ev-v19-012650-4f9f20ec, la sesión 3 y 11:05 del vídeo), con las dos versiones delante y por escrito.
>    - A-43 sigue ABIERTA, solo por la retoma de las 7:20, que los audios no contestan con esa secuencia (10.11.00 habla de un nivel trazado a las 6:45 y tomado después de las 7, que vale con los dos valores). DESVIACIÓN DECLARADA de mi respuesta a la PARADA 1, que para el CORRECT pedía también (2) NO y «siempre»: (1) contesta el parámetro entero, el «siempre» lo sustituye una regla dicha con «tiene que», y la retoma no es la pregunta del parámetro. Precedente: fb-…c3d0c855 se activó también con A-43 abierta, como desviación declarada.
>    - Lo que no_cuenta hace con la retoma (el nivel mitigado antes de las 7 no vale en toda la sesión) queda como LECTURA DEL CONSULTOR, apoyada en 11:05 del vídeo («tiene que ser la zona lineal de liquidez no mitigada»). Se escribe así en la descripción del parámetro y en el texto de A-43, y la retoma va a R4.6 con una lámina.
>    - Lo que se toca: la descripción de toma_antes_de_la_ventana (historia completa: PROVISIONAL no_cuenta, corregido a cuenta el 2026-10-04, corregido a no_cuenta el 2026-12-02, con todas las fuentes, la 7a y la sesión 3 incluidas); el texto de A-43 con «RESPONDIDA EN PARTE el 2026-12-02», los literales confirmados y la lectura de la retoma; tests/unit/test_escenarios_por_sesion.py:52, que fija cuenta y cambia A PROPÓSITO; un recuadro en ADR-0062 junto a su §2; y B.6 para lo que este cambio vuelva falso. Como A-43 sigue ABIERTA, no se tocan ni la guardia de «en parte», ni la tabla de PROJECT_STATE, ni test_kit.py, ni hoja_preguntas.py.
>    - El fb- va con --medio audio, la grabación por la ruta del manifiesto del audio de 10.10.06 y t0 y t1 de la filtrada, comprobados por ti contra la duración. El literal es el confirmado por Aleks; 10.11.15 va citado en la descripción.
>    - Filas declaradas antes, tal como las fijé en la PARADA 1, punto 3: ANTES de cambiar el valor, saca de la corrida base de julio, con `motor decisiones` sobre el código de main, la lista de las órdenes del bot cuyo escenario nace de una liquidez tomada antes de ventana_inicio. Solo (día, sesión, hora, dirección), sin R ni resultado, commiteada en los anexos. Esas órdenes deberían desaparecer, ninguna fila del bot debería aparecer y, si alguna era pareja del trader, se pierde y se dice. Corrida final de D0 sobre el commit del cambio. CASA si delta_julio.py da exactamente eso; si no, PARADA, y no se retoca nada.
>
> 2 · A-35: sigue ABIERTA y bloqueante, sin fb- ni cambio de valor. Lo que Aleks refiere de 1:53 trata de qué cuenta como toma (con cuerpo, en M1), no de si una mecha posterior mueve el alto: va al texto de A-35 como «RESPONDIDA EN PARTE el 2026-12-02 (vídeo, referido por Aleks, no literal)», con el minuto. A-58: sigue ABIERTA y sesgo_h4_rango_nuevo sigue DEFAULT_AMBIGUOUS, sin fb-, con su línea de 07:28.
>
> 3 · Los audios en el corpus: audio-whatsapp-2026-12-02-1010-a43.ogg, audio-whatsapp-2026-12-02-1011-a43.ogg y audio-whatsapp-2026-12-02-1011-2-a43.ogg (10.10.06, 10.11.00 y 10.11.15), y en la descripción del corpus a qué pregunta de hoy responden. El WhatsApp de hoy entra con el texto que dio el consultor, porque Aleks lo confirma; las horas de envío no se registran, y es una desviación declarada.
>
> 4 · Aleks no miró la pantalla en el primer minuto: se declara así hoy en HOLDOUT-EXPOSICIONES.
>
> 5 · Para la orden de cierre, además de lo ya dicho: la F y R4.6 dicen que toma_antes_de_la_ventana pasó a no_cuenta por palabras del trader y que A-43 queda abierta solo por la retoma; A-35 y A-58 van a la sesión siguiente.
>
> Después: el bloque C, lo que quede del B (con la corrida final de D0), la CI por fix/, el revisor y la entrega.

## 5. La respuesta a la PARADA 1b, aplicada

- **Punto 0:** aceptado; 0.0.14 queda CIERTA con la medida hecha con el código del test.
- **Punto 4:** Aleks no miró la pantalla en el primer minuto: fila de HOLDOUT del día escrita a las
  11:16, antes de la corrida de `motor decisiones`.
- **El WhatsApp de Aleks del 2026-12-02** sobre A-43 es el texto del consultor que copia la respuesta
  de Aleks a la PARADA 1 (punto 6), confirmado por Aleks; sus horas de envío, y la del WhatsApp del
  2026-12-01, no se registran (desviación declarada, respuesta 3). Los audios llegaron hacia las
  10:10-10:11, la hora de su nombre.
- **Los literales de los audios, confirmados por Aleks:** 10.11.15 tal cual («Entonces no, y llega a
  tomar esa liquidez, pues no cuenta»); 10.11.00 en su versión («la única forma de que no sea válida
  esa liquidez sería si la vela que toma la zona de M1 está fuera. Si se supone que a las 6:45 se
  tiene trazada la zona de liquidez, entonces a partir de las 7, si hay alguna vela que toma,
  entonces válido»; un nivel trazado a las 6:45, no una retoma); 10.10.06 sin corrección del texto,
  con su sentido: «por lo general, a veces, no necesariamente» es apoyarse en zonas marcadas fuera
  del horario, y la toma tiene que ocurrir dentro; no dice «siempre». Del vídeo, ninguna corrección
  del ASR; S-1, referido por Aleks hacia 1:53 (no literal).

### Las filas declaradas de A-43, antes de cambiar el valor

> AÑADIDO DEL CONSULTOR (2026-12-02, 11:10), sobre el punto b:
> - El observador entra en los anexos como guion, junto a la lista, con la orden exacta con que se corrió. Así la lista se puede reproducir. No toca ni parchea el código de src/: si lo envuelve o lo instrumenta en tiempo de ejecución, dilo en el informe y explica por qué da lo mismo que `motor decisiones`.
> - La lista declarada son ÓRDENES del bot (día, sesión, hora y dirección) cuyo escenario nace de una toma anterior a ventana_inicio, no tomas sueltas. Al lado, el recuento de tomas sin orden, solo como dato.

`motor decisiones --meses 2026-07 --bitacora <los 13 días de julio>` sobre el código de `main` (la
rama no había tocado código), lanzado desde un guion. Primero se corrió con un guion de la carpeta de
trabajo de la sesión; con el añadido de las 11:10, ese observador entró en los anexos como
`anexos/ACTIVAR-RESPUESTAS-2026-12-02/tomas_previas.py` y la corrida se repitió con él (la fila de
HOLDOUT de las 11:16 lo declara antes), con la orden exacta escrita en `filas-declaradas-a43.txt`; su
salida es `tomas-previas-base.txt`. Las dos corridas dan lo mismo.

**Cómo observa, y por qué da lo mismo que `motor decisiones`.** No edita ni parchea ningún fichero
de `src/`. Llama a `botsito.cli.main` con los mismos argumentos que `botsito motor decisiones`, y
antes, en tiempo de ejecución y solo en ese proceso, sustituye
`botsito.engine.primitivas_broker.primitivas_escritas` por una envoltura que devuelve las MISMAS
primitivas salvo `la_toma_es_de_la_sesion`, envuelto: llama al original y devuelve su resultado sin
cambiarlo; cuando es SÍ con `cuenta`, recalcula de solo lectura (`liquidez_m15` y `m1_entre` de los
datos del día, `cruza` de domain) si la primera M1 que cruza el nivel entre la formación del pivote y
la apertura de la sesión cerró antes de `ventana_inicio` (`primitivas.py:338-346`) y lo anota en un
diccionario propio. Ningún resultado ni ningún estado del motor cambia, así que decide lo mismo; y lo
comprueba la propia corrida: `base: (10, 20, 0, 121, 0, 0, 0)` dos veces, las 10 parejas y las 20 de
más del control de D0. Después lee las bitácoras que escribió esa corrida y, para cada toma anotada,
el escenario que se abre con ella, sus zonas y las órdenes colocadas en ellas. 135,5 s; pico
154,8 MiB.

**Las ÓRDENES del bot** cuyo escenario nace de una toma anterior a `ventana_inicio`: **dos**, las dos
del **2026-07-07, de 07 a 11, compra**: **o1**, colocada a las 07:00 (05:00Z), sin llenar; y **o2**,
colocada a las 07:01 (05:01Z) y llenada a las 07:02:37 (05:02:37Z). Como dato, al lado:

- **Dos tomas** solo valen con `cuenta`, las dos en la primera M1 de la sesión de 07 a 11
  (07:00): **2026-07-07** (bajo de M15 formado a las 06:45, cruzado con cuerpo por la M1 que cierra
  a las 06:59) y **2026-07-13** (alto formado a las 06:45, cruzado por la M1 que cierra a las 06:53).
  Ninguna en la sesión de 11 a 15.
  La del 07-13 abre el escenario 1 de su sesión **sin ninguna orden** (1 toma sin orden).
- **o2 ERA PAREJA (T0)** de la compra del trader del 2026-07-07 de 07 a 11 a las 05:02:50Z (07:02:50
  de Madrid), con Δentrada −1 punto y Δinstante 12 s: con `no_cuenta` esa pareja **se pierde**. El
  trader entró a las 07:02 sobre un nivel que, en nuestras velas (Dukascopy), ya estaba cruzado con
  cuerpo a las 06:59; con las suyas (Oanda) puede no estarlo. Se dice y no se interpreta.

La lista y la declaración, commiteadas antes del cambio:
`docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/filas-declaradas-a43.txt`. Lo que tiene que dar
`delta_julio.py` de la base a la corrida final: (1) la operación del bot del 07-07 a las 05:02:37Z
desaparece, la pareja T0 se pierde (T0 de 10 a 9) y la fila del trader de las 05:02:50Z deja de ser
T0; (2) ninguna fila del bot aparece; (3) ninguna fila del bot desaparece salvo la de (1), que va
dentro de la T0; (4) solo pueden cambiar de patrón filas del TRADER del 2026-07-07 de 07 a 11; (5)
ninguna sesión cambia de rn003. Si da otra cosa, también por la cuenta por mes en un día posterior,
PARADA.

## Añadido del consultor (2026-12-02, 11:35)

Copiado tal cual:

> AÑADIDO DEL CONSULTOR (2026-12-02, 11:35), a la declaración de filas de A-43, escrito ANTES de la corrida final:
> - Si en la corrida final aparece una orden nueva del bot en la misma sesión (2026-07-07, de 07 a 11), nacida de una toma dentro de la sesión, no es PARADA: se lista con día, sesión, hora y dirección, y se dice si es pareja. Cualquier otra fila nueva sigue siendo PARADA.
> - En «Para la orden de cierre» y en la lista de R4.6: la sesión 2026-07-07 de 07 a 11 es la candidata para la lámina de la retoma de A-43 (el trader entró a las 07:02 y la lectura del consultor sobre la retoma la deja sin pareja). En la preparación de la sesión 9 se mira su instante en el vídeo de julio, localizado por la voz.

Aplicado: entra en `anexos/ACTIVAR-RESPUESTAS-2026-12-02/filas-declaradas-a43.txt` como puntos 6 y 7
de la declaración, en el mismo commit que la lista y antes de la corrida final; el punto 7 va a «Para
la orden de cierre».

### C.2 · FTMO: tres FAQ, vueltas a abrir

Las tres URL del encargo, abiertas por la sesión el 2026-12-02 con un subagente de lectura web (la
única herramienta web de esta sesión), que copió los pasajes de cada página y las fechas de su
JSON-LD. Lo que dice cada página frente a la paráfrasis del consultor:

| Punto | La página | Frente al encargo |
|---|---|---|
| (a) Swing, `ftmo.com/faq/what-is-the-swing-account-type-and-how-does-it-work/` (canónica `/en/…`; `dateModified` 2026-10-06) | el apalancamiento base de Swing «is reduced from 1:100 to 1:30»; Swing, «available exclusively within the 2-Step FTMO Challenge product», no en el 1-Step ni en la Instant Account; de Swing a Standard, «only for accounts with no trades», y la cuenta nueva tras pasar cada fase o retirar un Reward cuenta como tal; de Standard a Swing, no | casa; donde el encargo dice «tras un Reward», la página dice al retirarlo («withdraw a Reward») |
| (b) Noticias, `ftmo.com/en/faq/can-i-trade-news/` (`dateModified` 2026-10-11) | no rige en ninguna cuenta Swing ni en Challenge y Verification; en la FTMO Account Standard, «restricts order execution for 2 minutes before and 2 minutes after selected news releases», incluidos Stop Loss, Take Profit y cualquier pendiente; se pueden mantener las posiciones abiertas más de 2 minutos antes | casa; la página habla de «ejecución de órdenes», donde el encargo dice «no se abre ni se cierra nada» |
| (c) Instrumentos, `ftmo.com/au/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/` (versión de FTMO Australia; `dateModified` 2026-04-21) | «the maximum volume per order as per the MetaTrader settings on Forex is 50 lots»; «200 orders at a time and 2000 max positions per day»; aceptación limitada de los mensajes al servidor, sin cifra | casa; la página no da cifra para los mensajes |

El recuadro, fechado, va en `docs/validation/FTMO-REGLAS.md` justo tras la tabla de las reglas (la
de R9), con el cuerpo intacto (`git diff --numstat`: 0 líneas borradas). Dice que los 50 lotes de (c)
no casan con el `"maxTradeVolume": 100` de la API (R11) y que manda lo medido en la demo, que ya dio
50 (ADR-0071 §2: `firma_volumen_max_lotes` de 100 a 50); que no cambia ningún parámetro ni la cuenta
(Swing, ADR-0081); y que es insumo del ADR de la salida C. Las citas en inglés de esta tabla son
tramos cortos de las páginas públicas de FTMO, como las de la tabla de FTMO-REGLAS; el recuadro va
parafraseado.

### C.3 · El docstring de `_autorizar` (test_kit.py)

`tests/unit/test_kit.py:706-707` decía que el PREREGISTRO del proyecto «sigue vacio a proposito
(ADR-0033)», viejo desde ADR-0096 (Technical Debt, `PROJECT_STATE.md:157`). Ahora dice lo de
ADR-0096: el PREREGISTRO está relleno, pero sin ninguna pregunta ni autorización commiteada, así que
la puerta de ADR-0033 sigue cerrada por esas dos barreras (ADR-0096, «Por que elegimos esta opcion»:
«Deja la puerta cerrada por dos barreras que no dependen de la marca: ninguna pregunta y ninguna
autorización»; e «Impacto», el test que exige que no haya autorizaciones ni preguntas). Solo el
docstring: ningún test cambia (`git diff` de esa función, 1 línea quitada y 3 puestas, todas del
docstring). `tests/` sale de `rutas_protegidas` en este commit (`tests/unit/test_cuarentena.py`
sigue protegido). La línea de Technical Debt sale en el cierre.

### C.5 · Correos de FTMO del 26-nov al 2-dic

Ticket MBL-WDWQW-823. **Parafraseados**: el pie de cada correo prohíbe compartirlos y el repo es
público, así que no entra ningún literal de FTMO ni ningún nombre de su personal. La fuente es lo que
el consultor leyó en Gmail y escribió en el añadido del encargo (2026-12-02, 09:15); la sesión no
abrió los correos.

1. **2026-11-26, Aleks (hilo original).** Dos preguntas: si la prueba gratuita ejecuta igual que el
   Challenge y la FTMO Account (spread, comisión, deslizamiento de las órdenes stop y de los stops,
   márgenes), y si se puede correr en ella un guion MQL5 que mida la ejecución con unos cientos de
   órdenes stop en 14 días.
2. **2026-11-27, FTMO.** Todas sus cuentas tienen las mismas condiciones de ejecución de mercado. El
   guion quedaría muy por debajo del límite de hiperactividad de 2000 peticiones al servidor por
   día, pero poner órdenes repetitivas solo para medir la ejecución, y no para operar de verdad,
   puede marcarse como participación no genuina en el mercado o como abuso de la infraestructura.
   Las pruebas gratuitas no se revisan para el Challenge, pero un abuso automatizado puede acabar en
   restricciones. Recomiendan que lo automatizado refleje una estrategia real.
3. **2026-11-27, 16:15 hora de Lima, Aleks.** No se corre el guion de medida. Tres preguntas: (a) si
   es aceptable el EA real con dos herramientas de solo lectura (exportar el histórico de ticks y
   grabar los ticks en vivo); (b) si un lote que varía de unos 10 a unos 25 lotes con el riesgo fijo
   en el 0,5 % (porque el stop va de unos 1,5 a 3 pips) puede contar como «posiciones sustancialmente
   mayores» de sus reglas de gestión del riesgo (R17 de FTMO-REGLAS.md); (c) el horario del Forex en
   MT5 del 24-12-2024 al 2-01-2025, con el huso del servidor.
4. **2026-11-30, FTMO, en el hilo original.** Acuse: lo tienen y prometen respuesta en uno o dos días
   hábiles.
5. **2026-12-02, 07:00 hora de Lima, FTMO.** A (a) y (b): según sus Términos, no dan indicaciones
   sobre cómo operar salvo las prácticas prohibidas y las reglas de gestión del riesgo; no aprueban
   ni desaprueban estrategias, sistemas, métodos de tamaño ni patrones de ejecución, ni hacen
   valoraciones a pedido; no hay límites numéricos de exposición ni de tamaño ni ningún
   multiplicador: «sustancialmente mayor» se juzga contra el historial del propio trader; y hay que
   evitar aumentos bruscos o desproporcionados del tamaño o del número de operaciones. A (c): no dan
   información más allá de la que está en su web y en la plataforma.

**Lectura del consultor (2026-12-02), suya y no de FTMO:** F17 (el historial y el grabador, de solo
lectura) sigue, porque nada de lo dicho lo toca y no pone órdenes; la medida de las órdenes stop
sigue sin correrse (lo decidido el 27-nov); R17 no se cierra por correo: queda como riesgo
declarado para el ADR de C; el horario de diciembre de 2024 se lee de la plataforma (las sesiones de
MT5 en la prueba gratuita). No cambia ningún parámetro.

`docs/validation/RESPUESTAS-FTMO.md` gana al principio un recuadro fechado que remite aquí, con el
cuerpo intacto; `docs/runbooks/F17-ORDENES.md` no se toca (respuesta a la PARADA 1, punto 7): dice
que la medida no se lanza hasta que FTMO conteste, y sigue sin lanzarse por la decisión del 27-nov.

## 6. A.5 y A.5' · El vídeo y los tres audios en el corpus

Con los nombres que fijó el consultor (respuesta a la PARADA 1, 7, y a la PARADA 1b, 3), copiados con
`cp -n` del Escritorio a `corpus/Estrategia del trader/Material adicional de su operativa/Mensajes del trader/`
(la guardia no puso pegas) y vueltos a hashear con `sha256sum` en el corpus: casan los cuatro.

| Original (Escritorio) | Entra como | Bytes | sha256 | Filtrada (fuera del repo), sha256 |
|---|---|---|---|---|
| `2026-12-02 14-16-54.mp4` | `video-whatsapp-2026-12-02-0833-respuestas.mp4` | 567 097 652 | `d8aee12c2c47ccee80437eb1128b8fd63a913da9a1e5d47d0361bf07b23901b0` | `e0a632aae8098f13f56980875dc7514ab53cf987c061b33ddd3256ec4c4b97d7` |
| `WhatsApp Ptt 2026-12-02 at 10.10.06 AM.ogg` | `audio-whatsapp-2026-12-02-1010-a43.ogg` | 79 701 | `0992d4ea852148e89e7a91fd1defffa4c2286b714e60d8173aa45b8b5e53ac7d` | `2fa6219c9071857cd349d2d824ee249d59e42d3f9b58e27f3a34bc0d1a740f72` |
| `WhatsApp Ptt 2026-12-02 at 10.11.00 AM.ogg` | `audio-whatsapp-2026-12-02-1011-a43.ogg` | 73 124 | `04630479a638e5429e5fa0d63d5d35eca4b96f247f965d9c488074a3f1358a64` | `e91bf0f366c0b644e7db38dd65033a7aaa00ea10c5c70d97f8ec68767d9d21e6` |
| `WhatsApp Ptt 2026-12-02 at 10.11.15 AM.ogg` | `audio-whatsapp-2026-12-02-1011-2-a43.ogg` | 33 840 | `df3ec8841584ca899dbb59ae1a552c710661df2159f1932a4145183de3c7be08` | `6ada12ec2d596091e8072672f67b9edbe663873ff1f15cf6cc6f48da56494ffe` |

**El inventario, primero en un clon desechable** (la vía de RESPUESTAS-TRADER-2026-12-01, D2):
`git worktree add --detach` en la carpeta de trabajo de la sesión, en `03b8e615`, con su
`fuentes.yaml` cambiado (Edit) a la raíz absoluta del corpus; `uv run botsito --repo <clon> corpus
inventory`: «OK: manifiesto escrito · heredado_v2: 477 ficheros, 117,626,282 bytes ·
material_adicional: 103 ficheros, 579,838,367 bytes · video_original: 23 ficheros, 109,551,070,007
bytes», ningún `AVISO`. El diff de su `manifest.yaml`: **4 entradas nuevas** bajo `Mensajes del
trader/`, con los bytes y el sha256 de la tabla; `resumen.material_adicional`, `ficheros` 99 → 103 y
`bytes` 12 554 050 → 579 838 367 (la diferencia, 567 284 317, es la suma de los cuatro); y la línea
`raiz:`, que es la del clon. Ninguna otra, tampoco `ffprobe:`. El clon se quitó
(`git worktree remove`). El `.mp4` entra como un fichero más de `material_adicional`, sin entrada en
`videos` (no es un vídeo de sesión) y sin fotogramas.

**Después, en la rama:** `uv run botsito corpus inventory`, la misma línea «OK» y ningún `AVISO`;
`git diff --stat knowledge/corpus/manifest.yaml`, 18 líneas más y 2 menos: las 4 entradas (16
líneas) y las dos del resumen, sin la línea `raiz:`. `uv run botsito corpus check --hashes`: «OK: el
corpus coincide con el manifiesto (hashes)».

**`fuentes.yaml`** amplía el párrafo «Mensajes del trader» con la forma de la ampliación del
2026-12-01: qué entra, la fecha, a qué responde, que ningún fotograma se ha abierto, que el vídeo no
lleva entrada vN y que las transcripciones quedan fuera del repo, nombradas aquí por el sha256 de su
filtrada. No entran: lo que escribió el guion de la transcripción (filtradas, registros, crudas y
carpetas `-trabajo/`). Las dos rutas salen de `rutas_protegidas` en este commit.

## 7. Bloque B · A-43: `toma_antes_de_la_ventana` pasa a `no_cuenta` (A-43 sigue ABIERTA)

Destino fijado por el consultor (respuesta a la PARADA 1b, punto 1): CORRECT de
`toma_antes_de_la_ventana` a `no_cuenta`; A-43 SIGUE ABIERTA solo por la retoma de las 7:20, y lo que
`no_cuenta` hace con ella es LECTURA DEL CONSULTOR.

**El registro: `fb-2026-11-20-sesion-08-08c80619`** (`knowledge/feedback/2026-11-20-sesion-08/`,
carpeta nueva), `CORRECT` sobre `parametro:toma_antes_de_la_ventana`, `valor_resultante: no_cuenta`:

- `--sesion 2026-11-20-sesion-08 --fecha 2026-11-20` (A-43 no se preguntó en la 7b: es la B-13 de
  «las que no caben», PREGUNTAS-7B.md §3, y se archiva ahí con el precedente de A-42);
  `--recibido-el 2026-12-02`, `--procedencia trader_grabado`, `--medio audio` (la respuesta es una
  nota de voz: respuesta a la PARADA 1b, punto 1);
- `--grabacion "Material adicional de su operativa/Mensajes del trader/audio-whatsapp-2026-12-02-1010-a43.ogg"`,
  la ruta tal como la escribe `manifest.yaml`; `--t0 0:00:00 --t1 0:00:31`, los dos segmentos de la
  filtrada ([00:00] y [00:30]); **t1 frente a la duración**, que nada comprueba para un fichero que no
  es de `videos` (0.0.13): 31 s ≤ 31,8465 s (`ffprobe`, A.1');
- `--respuesta`: «lo que importa es que se pueda apoyar de zonas lineales de liquidez, o sea,
  marcadas fuera del horario, pero la toma, la toma en M1, tiene que estar, la vela que toma esa
  liquidez, esa liquidez tiene que estar en el horario, en la sesión.» Es el texto de la filtrada:
  Aleks no lo corrigió y dijo a qué se refiere «por lo general, a veces, no necesariamente»
  (respuesta 3 a la PARADA 1b); `--registrado-por` lo dice, y que Aleks no dio la hora de escucha;
- **`--supersede fb-2026-10-04-sesion-04-c3d0c855`.** No lo pedía la respuesta; lo pide lo medido.
  Con un primer registro igual pero sin `supersede` (borrado antes de commitear; su id no se cita
  porque no existe en ningún commit), `feedback pending` listaba el CORRECT de S-15 como pendiente («no lo cita todavia
  (`botsito feedback apply`)»), y `feedback apply --sesion 2026-10-04-sesion-04 --check` daba
  «~ toma_antes_de_la_ventana 'cuenta' <- fb-2026-10-04-sesion-04-c3d0c855»: aplicar la sesión 4
  devolvía el valor viejo. `supersede` es justo «para saber cual manda» (`feedback/aplicar.py`), y las
  dos versiones siguen en el historial. Con él, `feedback pending` ya no lo nombra (0 líneas) y el
  `apply` de la sesión 4 da «0 cambian». Desviación declarada del «precedente de la acción» del
  consultor, que no llevaba `supersede` porque corregía un valor PROVISIONAL sin registro.

`feedback apply --sesion 2026-11-20-sesion-08 --check` y después sin `--check`: «1 parametros; 1
cambian» (`toma_antes_de_la_ventana` → `no_cuenta`, fuente el registro nuevo). `spec_version` 19.1.5 →
**19.1.6** (parche: «solo cambia un valor o una redaccion», `spec_manifest.yaml`), `spec manifest
--escribir`, `spec docs --escribir`; `spec check`: «OK: 37 reglas … hash del manifiesto al dia».
Trailer del commit: `Fuente: fb-2026-11-20-sesion-08-08c80619`.

**Lo que se toca, y nada más** (punto 1, «Lo que se toca»):

- `parametros.yaml`, la descripción de `toma_antes_de_la_ventana`: la historia entera (PROVISIONAL
  `no_cuenta`; `cuenta` el 2026-10-04 por S-15; `no_cuenta` el 2026-12-02), con todas las fuentes, la
  sesión 3, la 6, la 7a, la nota de las 8:40, el vídeo (11:05) y las notas del 2026-12-02 (10:10 y
  la segunda de las 10:11), las dos versiones a la vista y la LECTURA DEL CONSULTOR sobre la retoma.
- `ambiguedades.yaml`, A-43: «RESPONDIDA EN PARTE el 2026-12-02», los literales confirmados por
  Aleks (11:05, 10:10, la segunda de las 10:11 y su versión de la primera de las 10:11), el
  CORRECT, la lectura de la retoma y la lámina de R4.6 (candidata, la sesión 2026-07-07 de 07 a
  11, añadido de las 11:35). Sigue ABIERTA y no bloqueante.
- `strategy_spec.yaml`, las notas de RN-004: decían «`cuenta` desde el 2026-10-11», que deja de ser
  cierto; gana una frase «DESDE EL 2026-12-02», sin tocar lo de antes. La `forma` no cambia.
- `docs/adr/0062-…md`: un RECUADRO junto a su §2 («A-43 no se activa»), con el cuerpo intacto. Su
  fila de `docs/adr/README.md` no nombra el estado de A-43: no cambia.
- `tests/unit/test_escenarios_por_sesion.py`, **cambia de sentido A PROPÓSITO**: `:52` (lo que el
  ayudante `_registro` sustituye) pasa de `valor: cuenta` a `valor: no_cuenta`; en
  `test_la_toma_antes_de_la_ventana_la_decide_el_parametro`, el registro real da ahora NO para la
  toma de las 06:45 y `cuenta` pasa a pedirse expresamente; su docstring lo dice, con el registro.
  `uv run pytest tests/unit/test_escenarios_por_sesion.py tests/unit/test_arnes_motor.py
  tests/unit/test_orden_lado_malo.py tests/unit/test_punto_usado.py tests/unit/test_sello_respaldo.py
  tests/contract/test_spec_docs_generados.py`: todos pasan.
- B.6: ningún docstring ni comentario de `src/botsito/domain/` habla de esta toma (`grep` de
  «A-43» y «toma_antes» en `domain/`: nada), así que el cambio no vuelve falso ninguno. El
  comentario de `engine/interprete.py:76` («una toma de liquidez cuenta solo si ocurre dentro de la
  sesion (A-46; A-43 antes de la ventana)») sigue siendo cierto, y el motor no se toca.

**Lo que no se toca**, porque A-43 sigue ABIERTA (punto 1): la guardia de «en parte», la tabla de
`PROJECT_STATE.md`, `tests/unit/test_kit.py` y `scripts/hoja_preguntas.py`.

## 8. D0 · La corrida final de julio: NO CASA → PARADA 2

Sobre `130083c5` (el commit del cambio de A-43, `toma_antes_de_la_ventana = no_cuenta`), con su fila
de HOLDOUT de las 14:22 antes de correr. Las tres órdenes de ADR-0093 §4, sueltas:

- `motor arnes --simular --meses 2026-07 --salida data/activar-respuestas-2026-12-02/julio-final.txt`
  → `TIEMPO: 84.0 s; MEMORIA: pico del proceso de 154.3 MiB`.
- `pivote_julio.py` → `anexos/ACTIVAR-RESPUESTAS-2026-12-02/pivote-julio-final.txt`: **T0 9; P5 19
  (17 mismo lado, 2 otro lado); P6 en sesión 2; operaciones de más 21**; P1 1, P2 8, P3 15, P4 32,
  P7 2. **Delta contra el control (10 y 20): parejas −1, operaciones de más +1.**
- `delta_julio.py` (base → final) → `anexos/ACTIVAR-RESPUESTAS-2026-12-02/delta-julio-base-final.txt`:
  87 → 88 filas; 25 sesiones y 0 cambian de rn003; **2 filas cambian de patrón, 1 aparece, 0
  desaparecen**:
  - `T0 pareja -> P3 otra zona [otra entrada]`: trader, 2026-07-07, 07-11, compra, 05:02:50Z. **Lo
    declarado** (punto 1): la pareja se pierde y la fila deja de ser T0.
  - `+ P5 de mas [mismo lado]`: **bot, 2026-07-10, 07-11, compra, 07:59:02Z (09:59:02 de Madrid).
    NO declarado**: es otro día, fuera del punto 6 del añadido de las 11:35, y contradice el punto 2
    («ninguna fila del bot aparece»).
  - `P2 entrada [Δentrada minima 26 puntos] -> P2 entrada [Δentrada minima 4 puntos]`: trader,
    2026-07-10, 07-11, compra, 08:01:25Z: la misma fila del trader, con la operación nueva del bot
    como la más cercana. Consecuencia de la anterior.

**Por qué aparece** (`motor decisiones --meses 2026-07 --bitacora 2026-07-07,2026-07-10` sobre el
código final, a `data/activar-respuestas-2026-12-02/decisiones-final/`, contra la bitácora base del
07-10; la fila de HOLDOUT de las 14:22 lo prevé): `base: (9, 21, 0, 124, 0, 0, 0)` dos veces. En el
07-10 de 07 a 11, las tomas, los escenarios y las órdenes o1 a o8 son los mismos en las dos corridas
(mismas horas y precios); cambian los lotes (o1: 23,01 en la base, 23,15 en la final), porque sin la
operación del 07-07 el saldo de la cuenta de julio es otro (la cuenta por mes). Y con ese saldo
**RN-032** («no se abre una operación cuyo riesgo no cabe antes del límite de la firma») empieza a
prohibir abrir a las **10:01** (08:01Z) y no a las **09:52** (07:52Z), como en la base: en ese hueco
se colocan o9, o10 y o11 (09:56-09:58, sin llenar) y **o12** (09:59, compra, llenada a las 09:59:02),
que es la fila nueva. No la produce la toma de antes de las 7 sino el freno de la cuenta: es el caso
que la declaración dejaba como PARADA («si la cuenta por mes mueve un freno o un lote en un día
posterior y eso cambia una fila»).

**No se retoca nada.** El valor `no_cuenta` queda commiteado (`130083c5`), y la decisión es del
consultor.

### PARADA 2 · Lo que necesito que decidas

0. **El D0 de A-43 no casa por un freno de la cuenta en otro día.** Lo declarado casa (la pareja T0
   del 07-07 se pierde, sin filas del bot nuevas ese día), y sobra una operación del bot el 07-10 de
   07 a 11 (09:59), que sale de RN-032 movido por el saldo. Opciones: (a) se acepta como
   consecuencia de la cuenta por mes y se declara en el informe, con `no_cuenta` commiteado; el D0
   queda «casa lo declarado; una fila más por RN-032 el 07-10, explicada»; (b) se acepta, pero se
   repite la corrida con una cuenta por día (`--diagnostico-cuenta-diaria`) como diagnóstico, para
   aislar el efecto del parámetro sin el saldo; (c) se deshace el CORRECT y A-43 vuelve a `cuenta`
   hasta otra rama. Recomiendo (a): la toma solo quita lo declarado, y lo demás es el freno de la
   cuenta, que ya es la causa medida de cambios así en julio (ACTIVAR-SESION-08.md, la corrida de
   F2: RN-032 el 07-10 de 11 a 15). Coste de (b): una corrida más y su fila de HOLDOUT, sin cambiar
   lo que se commitea. Coste de (c): volver a una versión del trader que él mismo corrigió con una
   regla.

## 9. Bloque B · A-35, A-48 y A-58: sus líneas «RESPONDIDA EN PARTE», y B.6

Las tres siguen ABIERTAS, sin registro de feedback ni cambio de valor (respuesta a la PARADA 1,
puntos 1, 2 y 4, y a la PARADA 1b, punto 2). En `ambiguedades.yaml`, al final de su `pregunta`:

- **A-35**: «RESPONDIDA EN PARTE el 2026-12-02 (video del trader, referido por Aleks, no literal)»,
  hacia 1:53: qué cuenta como toma (con cuerpo, en M1), no si una mecha posterior mueve el alto; no
  dice «siempre», no nombra la vela contraria y lo de varias velas solo lo explica sobre el gráfico.
  Sigue bloqueante; a R4.6 sobre una lámina.
- **A-58**: «RESPONDIDA EN PARTE el 2026-12-02», con 07:28 en la versión de Aleks («el rango de aquí
  se podría pasar aquí, porque esa zona es como un impulso que no ha roto por debajo para seguir
  buscando operaciones alcistas»): otro criterio, con un «podría» y señalando el gráfico.
  `sesgo_h4_rango_nuevo` sigue DEFAULT_AMBIGUOUS; a R4.6 sobre una H4 real, con 07:28 como «Lo que
  nos has dicho».
- **A-48** (B.5): «RESPONDIDA EN PARTE por WhatsApp el 2026-12-01», con los dos literales de la nota
  de las 7:13 en la versión de Aleks (00:00 y 00:27; RESPUESTAS-TRADER-2026-12-01.md:503-504) y su
  nota (`audio-whatsapp-2026-12-01-0713-s3-cero-de-la-caja.ogg`). Sin `fb-`.

`spec docs --escribir` en el mismo commit (`docs/spec/ambiguedades.md`). `ambiguedades.yaml` no
entra en el hash de la spec (`spec_manifest.yaml`, `cubre`): `spec_version` no se mueve. Trailer
`Fuente:` de este commit: los ADR de cada pieza, porque no trae `fb-` ni `ev-` nuevos (respuesta a la
PARADA 1, punto 4): **ADR-0084** (A-35), **ADR-0094** (A-58) y **ADR-0056** (A-48: la entrada con la
ruptura, de cuyo diseño nace; `grep -l A-48 docs/adr/*.md` la nombra), y `ev-v17-001847-4e7b7c0b`,
que cita B.6. Se comprueba con `knowledge validate` («commits con Fuente») en el `make check`.

**B.6, los comentarios de domain.** El cambio de A-43 no vuelve falso ninguno (ninguno habla de esta
toma). Los de `sesgo.py` (:14, :18, :152 y :157) y el de `tests/unit/test_sesgo_rango.py:116` dicen
que A-58 es LECTURA DEL CONSULTOR, y lo sigue siendo: no se tocan. **`pivotes_m15.py:32` sí era
viejo**: decía «En espejo en un BAJO (decision del consultor)», y el trader lo dijo en la sesión 6
(`ev-v17-001847-4e7b7c0b`, «es todo igual pero al revés», tema
`liquidez.m15.nivel_congelado_al_tomarse`, nota «S-3 (A-35; ADR-0084 §49-50, el bajo en espejo)») y
otra vez en el vídeo (05:07, «sería al revés»). Ahora dice que lo decidió el consultor (ADR-0084) y
después lo dijo el trader, con el ítem. **Evidencia de que solo toca el docstring**: `git diff -U0
src/botsito/domain/pivotes_m15.py` da un solo trozo, `@@ -32 +32,3 @@`, y el docstring del módulo
va de la línea 1 a la 49 (`grep -n '"""'`: 1 y 49); `sesgo.py`, sin cambios. Ningún test cambia por
esto. `src/` sale de `rutas_protegidas` en este commit (`src/botsito/engine/` sigue protegido, y solo
`pivotes_m15.py` y `sesgo.py` están en la lista blanca).

## Respuesta del consultor a la PARADA 2 (2026-12-02, 14:50)

Copiada tal cual:

> RESPUESTA DEL CONSULTOR A LA PARADA 2 (2026-12-02, 14:50). Cópiala tal cual al encargo y al informe.
>
> 1 · Decisión 0: la (b), y con su resultado la (a). Antes de aceptar nada, aísla el efecto del parámetro:
>    - Fila de HOLDOUT del día antes de correr (lo que se lee para calentar).
>    - Dos corridas de julio con --diagnostico-cuenta-diaria (una cuenta por día), cada una suelta, desde la raíz y sobre código commiteado: «base-diaria» con el código de main y «final-diaria» sobre 130083c5. Sus salidas, en data/; a los anexos solo pivote y delta.
>    - CASA si delta_julio.py entre las dos da exactamente lo declarado: la compra del trader del 2026-07-07 de 07 a 11 pierde su pareja (T0 → P3) y no aparece ninguna fila del bot, salvo lo que permite el punto 6 del añadido de las 11:35. Si casa, se aplica la (a): no_cuenta se queda, y el D0 del informe dice las dos cosas: con cuenta diaria casa exactamente; con cuenta arrastrada, además, una operación del bot el 2026-07-10 de 07 a 11 (P5 de más) y el cambio de Δentrada de la fila de las 08:01, por RN-032 y el saldo (o9 a o12; o12 llenada), con tu lectura de motor decisiones como evidencia.
>    - Si no casa, PARADA, y no se retoca nada.
>    - Ni corrida ni decisión cambian el Marcador ni el pivote: las cifras de 9 parejas y 21 de más (cuenta arrastrada) son dato y no se leen aquí.
>
> 2 · El supersede del CORRECT nuevo sobre fb-2026-10-04-sesion-04-c3d0c855: aceptado. Era necesario (lo mediste), y es una desviación declarada.
>
> 3 · Para la fila de ERRORES-RECURRENTES del cierre, una lección del consultor: una declaración de filas de ADR-0093 §4 se escribe sobre la cuenta diaria, o nombra antes los efectos del saldo (RN-032 y lotes), porque con la cuenta arrastrada quitar una operación mueve las de días siguientes. Lo aplica la próxima activación.
>
> Después: lo que tenías (el repaso final del informe, la CI por fix/, el revisor y la entrega).

## 10. D0 con cuenta diaria (respuesta a la PARADA 2): NO CASA exactamente → PARADA 3

Fila de HOLDOUT de las 14:57 antes de correr. Dos clones desechables fuera del repo, en una carpeta
corta (`git worktree add --detach C:/cm/main main` y `C:/cm/final 130083c5`), cada uno con su
`config/settings.local.toml` (`[rutas] data` = el `data/` real; las velas no se copian). Antes, en el
código: `motor arnes` solo escribe su `--salida` (`cli.py`, `motor_arnes`, `salida.write_text`); lo
que escribe en `data/` en `data/dataset.py` es de `data download`, que el arnés no usa. Desde la raíz
de cada clon, una corrida cada vez:

- «base-diaria», código de `main`: `uv run botsito motor arnes --simular --meses 2026-07
  --diagnostico-cuenta-diaria --salida ".../data/activar-respuestas-2026-12-02/julio-base-diaria.txt"`
  → `julio-base-diaria.DIAGNOSTICO.cuenta=diaria.txt`; 87,8 s, pico 156,2 MiB.
- «final-diaria», sobre `130083c5`: la misma orden → `julio-final-diaria.DIAGNOSTICO.cuenta=diaria.txt`;
  84,3 s, pico 156,5 MiB.
- Los clones, quitados después (`git worktree remove --force`, porque llevaban su `settings.local.toml`
  y su `.venv`, ignorados; `git worktree prune`; `git worktree list`: solo el repo).

`patrones.py`, `pivote_julio.py` y `delta_julio.py` en la rama (solo leen salidas):

- `pivote-julio-base-diaria.txt`: **T0 19**; P5 38; P6 en sesión 2; operaciones de más 40.
- `pivote-julio-final-diaria.txt`: **T0 17**; P5 38; P6 en sesión 2; operaciones de más 40.
- `delta-julio-base-final-diaria.txt`: 107 y 107 filas; 25 sesiones y 0 cambian de rn003; **2 filas
  cambian de patrón, 0 aparecen, 0 desaparecen**:
  - `T0 pareja -> P3 otra zona [otra entrada]`: trader, **2026-07-07**, 07-11, compra, 05:02:50Z. Lo
    declarado.
  - `T0 pareja -> P3 otra zona [otra entrada]`: trader, **2026-07-13**, 07-11, venta, 05:17:55Z. **No
    declarado.**

**Por qué** (sin otra corrida: `motor decisiones` no tiene la opción de la cuenta diaria, `cli.py`,
su parser). En la base diaria, la venta del trader del 2026-07-13 a las 05:17:55Z empareja con una
venta del bot a las 05:17:58Z (07:17:58 de Madrid; `patrones-julio-base-diaria.txt`). Con la cuenta
arrastrada, ese día el bot no tenía ninguna orden (`patrones-julio-base.txt`: «P4 sin orden … ninguna
operacion del bot en la sesion»; la bitácora base, sin órdenes). Las tomas no dependen de la cuenta, y
la bitácora base del 07-13 de 07 a 11 solo tiene dos: la de las 07:00, que abre el escenario 1 y es la
SEGUNDA de las dos tomas que solo valen con `cuenta` (`tomas-previas-base.txt`: «2026-07-13 | 07-11 |
toma a las 07:00 | … | escenario 1 | 0 ordenes»), y la de las 09:10. Así que la venta de las 07:17:58
nace del escenario 1, de una toma anterior a las 7: con `no_cuenta` desaparece y la pareja se pierde.
Es el mismo mecanismo que el 07-07. La declaración no la listó porque se hizo sobre la cuenta
arrastrada, donde ese escenario no daba orden por el freno de la cuenta: la lección 3 de la respuesta
a la PARADA 2, medida.

**Con cuenta diaria no aparece ninguna fila del bot** (tampoco la del 07-10 de la cuenta arrastrada,
que era del saldo) y todo lo que cambia son las dos tomas de antes de las 7 que la lista de tomas ya
nombraba. Pero no es «exactamente lo declarado» (una pareja más): por la regla de la respuesta, no se
retoca nada.

### PARADA 3 · Lo que necesito que decidas

0. **Con cuenta diaria, `no_cuenta` quita dos parejas, no una: la del 07-07 (declarada) y la del
   2026-07-13 de 07 a 11 (venta de las 05:17:55Z), que nace de la otra toma de antes de las 7 de la
   lista; ninguna fila del bot aparece.** Opciones: (a) se acepta y se aplica la (a) de la PARADA 2:
   `no_cuenta` se queda y el D0 dice las tres cosas (con cuenta diaria, las dos parejas de las dos
   tomas de antes de las 7; con cuenta arrastrada, la del 07-07 más la operación del bot del 07-10
   por RN-032); (b) se deshace el CORRECT y A-43 vuelve a `cuenta` hasta otra rama. Recomiendo (a):
   las dos parejas que se pierden salen de las dos tomas que `tomas-previas-base.txt` nombró antes del
   cambio, y la diferencia con lo declarado es solo que la lista de órdenes se sacó con la cuenta
   arrastrada. Coste de (b): volver a una versión que el trader corrigió con una regla. Las dos
   sesiones (07-07 y 07-13, de 07 a 11) quedarían como candidatas para la lámina de la retoma de
   A-43 en R4.6, si lo decides.

## Respuesta del consultor a la PARADA 3 (2026-12-02, 15:20)

Copiada tal cual:

> RESPUESTA DEL CONSULTOR A LA PARADA 3 (2026-12-02, 15:20). Cópiala tal cual al encargo y al informe.
>
> 1 · Decisión 0: la (a). no_cuenta se queda. Con cuenta diaria, el cambio quita exactamente las operaciones que nacen de las dos tomas anteriores a ventana_inicio que la lista de antes del cambio ya nombraba, y nada más: casa con la declaración por su regla, aunque no con su lista, que se sacó con la cuenta arrastrada (la lección del punto 3 de mi respuesta a la PARADA 2). El D0 del informe dice las tres cosas que propones, con los dos deltas en los anexos.
>
> 2 · Por qué no se deshace: las dos parejas que se pierden (2026-07-07 y 2026-07-13, de 07 a 11) son operaciones del trader, y eso es una contradicción entre su regla dicha y su práctica. Pero el delta no elige nada (ADR-0093 §4): la regla entró por sus palabras, y la contradicción se resuelve preguntándole a él, no con el resultado de julio.
>
> 3 · Las dos sesiones, 2026-07-07 y 2026-07-13 de 07 a 11, son las candidatas para la lámina de A-43 en la sesión 9, en «Para la orden de cierre» y en R4.6, con esta nota del consultor: la hipótesis es que, para el trader, lo de antes de las 7 fue una mecha y no una toma (S-1 del vídeo hacia 1:53, referido por Aleks: la toma en M1 tiene que ser con cuerpo), así que A-43 y A-35 pueden ser la misma duda y se preguntan juntas sobre esos dos días. En la preparación se mira en el vídeo de julio, por instantes localizados por la voz, qué hizo el precio antes de las 7 y qué tomó él.
>
> 4 · Para la orden de cierre: la F dice que toma_antes_de_la_ventana pasó a no_cuenta por palabras del trader y que eso le quita dos parejas en julio (con cuenta diaria), que van a la sesión 9 como contradicción entre lo dicho y lo hecho.
>
> Después: el repaso final del informe, la CI por fix/, el revisor y la entrega.

## 11. C.4 · La J, como decisión de proceso del consultor (2026-12-02)

Sin tocar código: `kit hoja`, `src/botsito/cases/hoja_docx.py` y `knowledge/cases/kit/` no cambian
(`git diff --stat main...HEAD`: no aparecen). La decisión, para el cierre: **`kit hoja` y la hoja
Word del kit quedan solo para el paquete congelado de la sesión 1; las sesiones se preparan con
`PREGUNTAS-*.md`, el PDF del consultor y las láminas** (ADR-0093, y D1 de la preparación de la 7).
La evidencia es la de 0.0.21 (con sus tres matices): `bloque_pregunta`
(`src/botsito/cases/hoja_docx.py:373-380`) exige una entrada de `knowledge/cases/kit/contexto_preguntas.yaml`
por pregunta y ese yaml solo trae las claves A-1 a A-12, ninguna de las abiertas de hoy; su `cierre`
(:488-489) lleva «(pregunta P-03)» y «Las tres preguntas bloqueantes» a mano; y la causa escrita de
la J es `numero_de_pregunta(preguntas, ANCLAJE_H4)`, que busca una pregunta de A-9
(`CASES-REJILLA.md:542-545`).

**Quién cita la J** (`grep -rn 'NA:J'` en `docs/plan`, `PROJECT_STATE.md` y `docs/runbooks`, y de
«(J,» en la hoja): `PROJECT_STATE.md:36` (la entrada), y en G.2 de la hoja de ruta su `Refs`
(:810, `NA:J`), su «Qué es» (:811-812, «`kit hoja` roto para un paquete nuevo (J, antes de la
próxima sesión que etiquete días)») y su «Depende de» (:843, «nada (J, …)»). Ninguna otra entrada de
la Next Action depende de la J. HISTORIA ya trae «# Next Action HECHA · J» de su vida anterior
(:6463, letra reutilizada): el registro nuevo va al final, detrás del último Archivo en que estaba
viva (el 92, de esta rama).

**Comprobado sobre copias** (`anexos/ACTIVAR-RESPUESTAS-2026-12-02/simular_cierre.py`, salida en
`simular-cierre.txt`): con la J fuera de la Next Action, su registro al final de HISTORIA y G.2 sin
`NA:J` ni «(J, …)» en sus tres sitios, `problemas_a` a `problemas_d` de `tests/unit/test_hoja_de_ruta.py`
dan `[]`, la J no está viva y `letras_registradas_tras_su_ultima_vida` la incluye.

## 12. El D0, resuelto (respuesta a la PARADA 3)

`no_cuenta` se queda. El D0 de A-43 dice tres cosas, con los dos deltas en los anexos:

1. **Con cuenta diaria** (`delta-julio-base-final-diaria.txt`): el cambio quita exactamente las
   operaciones que nacen de las dos tomas anteriores a `ventana_inicio` que la lista de antes del
   cambio ya nombraba (`tomas-previas-base.txt`), y nada más: se pierden las parejas del trader del
   **2026-07-07** (compra, 05:02:50Z) y del **2026-07-13** (venta, 05:17:55Z), las dos de 07 a 11
   (T0 de 19 a 17); ninguna fila del bot aparece ni desaparece; ninguna sesión cambia de rn003. Casa
   con la declaración por su regla, no con su lista, que se sacó con la cuenta arrastrada (la
   lección del punto 3 de la respuesta a la PARADA 2).
2. **Con cuenta arrastrada** (`delta-julio-base-final.txt`): se pierde la pareja del 07-07 (T0 de
   10 a 9); la del 07-13 no existía, porque ese día el freno de la cuenta no dejaba poner ninguna
   orden.
3. **Y además, con cuenta arrastrada**, una operación del bot el **2026-07-10 de 07 a 11** (compra,
   09:59:02 de Madrid, P5 de más) y el cambio de Δentrada (26 → 4 puntos) de la fila del trader de
   las 08:01 de ese día, por **RN-032** y el saldo: sin la operación del 07-07 el saldo de julio es
   otro, los lotes cambian y RN-032 empieza a prohibir a las 10:01 y no a las 09:52, y en ese hueco
   se colocan o9 a o12 y se llena o12 (`motor decisiones`, §8).

Las cifras de 9 parejas y 21 de más (cuenta arrastrada) y de 17 y 40 (cuenta diaria) son dato: no se
leen aquí, y ni el Marcador ni el pivote cambian (respuesta a la PARADA 2, punto 1). Las dos parejas
que se pierden son operaciones del trader: una contradicción entre su regla dicha y su práctica, que
no se resuelve con el delta (ADR-0093 §4) sino preguntándole (respuesta a la PARADA 3, puntos 2 y 3).
Las dos sesiones, **2026-07-07 y 2026-07-13 de 07 a 11**, son las candidatas para la lámina de A-43
en la sesión 9, con la nota del consultor (lo de antes de las 7 pudo ser, para el trader, una mecha y
no una toma, así que A-43 y A-35 pueden ser la misma duda).

## 13. Las desviaciones, todas declaradas

1. **El margen de PROJECT_STATE** era de 189 bytes tras abrir, no de unos 10 (0.0, «Fuera de la
   0.0»). Ninguna línea nueva entró en la rama: sigue en 24 811 bytes.
2. **El control de D0 contra RECORRIDA-3** y no contra RECORRIDA-2 («OK: 14 y 39»): desviación
   del recuadro de ADR-0093 §4 que declaraba el propio encargo (B.7). Reproduce, y con `--meses`,
   que nadie había medido contra RECORRIDA-3.
3. **La primera copia del CSV del mapa** se hizo antes del primer `make check` y se sacó del árbol
   para no romper su sello; se rehízo con `cp -n` en el commit de C.1.
4. **`ffprobe` sobre los tres `.ogg`** lo negó la guardia («no es un contenedor de video
   reconocido», la misma negativa que G.9 ya recoge); lo lanzó Aleks con «!». No se rodeó.
5. **0.0.14 se midió dos veces**: la guardia negó un guion con `glob` sobre la raíz, se rehízo con
   rutas literales y se volvió a medir con el código del test de `main`; aceptado (respuesta a la
   PARADA 1b, punto 0).
6. **Los tres audios se transcribieron antes de su fila de HOLDOUT** (hacia las 10:15; la fila,
   a las 10:23), sin leer nada de lo escrito; las filtradas se leyeron después. La fila lo dice.
7. **Dos `make check` se pararon** (TaskStop, sin procesos sueltos: `tasklist`) para meter en el
   mismo commit los añadidos del consultor de las 11:10 y las 11:35, que tenían que ir antes de la
   corrida final.
8. **La fila de HOLDOUT de las 11:16 se amplió antes de repetir la corrida** con el guion del
   anexo (añadido de las 11:10); misma exposición.
9. **El registro de A-43** se archivó en la sesión 8 con `--medio audio` (B.1 decía `video`; la
   respuesta a la PARADA 1b manda `audio`), sin la hora de escucha (Aleks no la dio), con el texto de
   la filtrada (Aleks no lo corrigió y dijo su sentido) y con `--supersede` al CORRECT de la sesión 4
   (medido: sin él, `feedback apply` de la sesión 4 devolvía `cuenta`; aceptado, respuesta a la
   PARADA 2, punto 2). Un primer registro sin `supersede` se borró antes de commitear.
10. **El CORRECT sin «(2) NO y siempre»** y **con A-43 ABIERTA**: desviaciones del consultor
    (respuesta a la PARADA 1b, punto 1), con el precedente de `fb-2026-10-04-sesion-04-c3d0c855`.
11. **Sin `fb-` para A-35, A-48 y A-58** (y para las notas del 2026-12-01): la desviación de B.1
    sobre la herencia de 0.0.22, con lo que decidió el consultor (ninguna lleva `fb-`).
12. **Las horas de envío de los WhatsApp** del 2026-12-01 y del 2026-12-02 no se registran (Aleks no
    las dio; respuesta a la PARADA 1b, punto 3).
13. **La corrida final de D0 se hizo sobre `130083c5`**, el commit del cambio (respuesta a la PARADA
    1b, punto 1). El encargo (B.7) decía «el último commit con spec del bloque B», que es `b036cd52`:
    ese commit solo cambia textos de `ambiguedades.yaml` (fuera del hash de la spec) y un docstring de
    domain, así que el motor corre igual. Y el D0 no casó con lo declarado: PARADAS 2 y 3, resueltas
    por el consultor (§12).
14. **Las FAQ de FTMO se abrieron con un subagente de lectura web**, la única herramienta web de la
    sesión (C.2).
15. **El informe va en orden cronológico**: C.2, C.3 y C.5 quedaron detrás de la respuesta a la
    PARADA 1b, y A.5 y B detrás de C. Cada sección lleva su letra.
16. **La guardia de «en parte» (B.4), la tabla de PROJECT_STATE, `test_kit.py` (salvo el docstring de
    C.3), `hoja_preguntas.py` y la NOTA de ACTIVAR-A35-A44.md no se tocan**: ninguna ambigüedad se
    cerró (respuestas a las PARADAS 1 y 1b).

## 14. Los tests que cambian de sentido, con el código de `main` y con el de la rama

Uno: `tests/unit/test_escenarios_por_sesion.py::test_la_toma_antes_de_la_ventana_la_decide_el_parametro`
(y `:52`, lo que sustituye su ayudante). En un clon `--detach` de `main` en `C:\cm\main`, con el
fichero de la rama copiado encima, `uv run pytest tests/unit/test_escenarios_por_sesion.py -q -k
"toma_antes_de_la_ventana"` → **FAILED** (el registro de `main` trae `valor: cuenta` y el ayudante ya
no lo encuentra: `AssertionError` en `:67`); en la rama, la misma orden → **1 passed**. El clon se
quitó (`git worktree remove --force`, por su `.venv` ignorado). Ningún otro test cambió: el de
`test_kit.py` es solo el docstring (C.3).

## 15. El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | §0 Base: main en c8347551, CI 46757239892 en verde, sin otra rama | Hecho | §0 |
| 2 | §0 Apertura con abrir-rama: encargo, contrato, Archivo 92 | Hecho | `1679b848` |
| 3 | §0 Contrato de riesgo alto, lista blanca, lo protegido sale en su commit | Hecho | `contrato.yaml`; cada commit lo dice |
| 4 | §0 Ninguna línea nueva en PROJECT_STATE | Hecho | 24 811 bytes desde la apertura |
| 5 | §1 El motor no cambia; domain solo comentarios | Hecho | §9 (B.6): un trozo de docstring |
| 6 | §1 A-13, A-48, A-53 y A-59 sin estado ni valor (A-48 solo su línea) | Hecho | `ambiguedades.yaml` |
| 7 | §1 Ni láminas, ni `transcribir_sesion.py`, ni SESION_EN_CURSO | Hecho | diff |
| 8 | §1 Nada de julio de 2024 ni del recuadro de enero; el literal del aspa en ningún fichero | Hecho | el año es 2026 (Aleks); la sesión no conoce ese literal (no abrió la captura) y lo único nuevo del trader son el vídeo y las tres notas, sin resultados |
| 9 | §1 El vídeo de mapeo sin abrir; PIVOTES, PREREGISTRO, criterio_fidelidad, Marcador, pivote | Hecho | diff |
| 10 | §1 La Next Action, la Technical Debt y la hoja de ruta, solo preparadas | Hecho | §16 y `simular_cierre.py` |
| 11 | 0.0 Las 22 afirmaciones, con recuento | Hecho | §0.0: 18/4/0 |
| 12 | 0.1 La fila de HOLDOUT antes del primer make check | Hecho | fila de las 09:12 |
| 13 | 0.2 Herencias | Hecho | §1, 0.2 |
| 14 | 0.3 A-43 en el motor, con un sintético | Hecho | §1, 0.3 |
| 15 | 0.4 La guardia de «en parte» y el cambio mínimo | Hecho (no aplicado: A-43 sigue abierta) | §1, 0.4 |
| 16 | 0.5 Tiempo y memoria | Hecho | §1, 0.5 |
| 17 | A.1 a A.4 y la PARADA 1 | Hecho | §2 |
| 18 | A.5 El vídeo en el corpus, clon, diff, `corpus check` | Hecho | §6, `38cca81e` |
| 19 | Respuesta 1: A.1' a A.5' y la PARADA 1b | Hecho | §3, §6 |
| 20 | B.1 Registro de feedback de A-43 | Hecho de otra forma | §7; desviaciones 9-11 |
| 21 | B.2 Los cinco sitios | No aplica: ninguna ambigüedad se cerró | §7 y §9 |
| 22 | B.3 Recuadros de ADR | Hecho para ADR-0062; los demás no cambian (ninguna se cierra) | §7 |
| 23 | B.4 La guardia de «en parte» | No aplica: A-43 sigue ABIERTA | respuesta a la PARADA 1b |
| 24 | B.5 A-48, «RESPONDIDA EN PARTE» | Hecho | §9 |
| 25 | B.6 Docstrings de domain | Hecho | §9 |
| 26 | B.7 D0: control, filas declaradas, final | Hecho, con PARADAS 2 y 3 | §1 B.7, §5, §8, §10, §12 |
| 27 | C.1 El mapa del Escritorio | Hecho | §4 C.1, `792c4f91` |
| 28 | C.2 FTMO-REGLAS, recuadro | Hecho | §4 C.2, `03bd417e` |
| 29 | C.3 El docstring de test_kit.py | Hecho | §4 C.3, `1f59bcf1` |
| 30 | C.4 La J | Hecho (en el informe, para el cierre) | §11 |
| 31 | C.5 Los correos de FTMO | Hecho | §4 C.5, `03b8e615` |
| 32 | §6 Para la orden de cierre, comprobado sobre copias | Hecho | §16 |
| 33 | §7 Informe, CI por fix/, revisor, frase final | Hecho | CI: run 46972655337 sobre ab69f09c (§19); el revisor y su respuesta, al final |
| 34 | Respuestas a las PARADAS 2 y 3 | Hecho | §10, §12 |
| 35 | Añadidos de las 11:10 y las 11:35 | Hecho | §5, `filas-declaradas-a43.txt` |

## 16. Los comandos, tal como se ejecutaron (los que producen algo que el informe cita)

Desde la raíz del repo salvo que se diga otra cosa; cada uno en su propia llamada.

```
gh run view 46757239892 --json headSha,status,conclusion,headBranch
sha256sum "/c/Users/USER/Desktop/respuestas-trader-2026-12-02/2026-12-02 14-16-54.mp4"
ffprobe -v error -show_entries format=duration,size,format_name:stream=codec_type,codec_name,duration -of default=noprint_wrappers=1 "/c/Users/USER/Desktop/respuestas-trader-2026-12-02/2026-12-02 14-16-54.mp4"
uv run python scripts/transcribir_sesion.py --audio "C:\Users\USER\Desktop\respuestas-trader-2026-12-02\2026-12-02 14-16-54.mp4" --suelto
uv run python scripts/transcribir_sesion.py --audio "C:\Users\USER\Desktop\respuestas-trader-2026-12-02\WhatsApp Ptt 2026-12-02 at 10.10.06 AM.ogg" --suelto   (y 10.11.00 y 10.11.15)
! ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 "C:\Users\USER\Desktop\respuestas-trader-2026-12-02\WhatsApp Ptt 2026-12-02 at 10.10.06 AM.ogg"   (Aleks; y los otros dos)
uv run python -c "from tests.unit.test_en_parte_no_se_cierra import EXTRACCIONES, solo_en_parte; ..."
uv run python -m pytest "<carpeta de trabajo>/test_a43_sintetico.py" -q -s -p no:cacheprovider
uv run botsito motor arnes --simular --meses 2026-07 --salida data/activar-respuestas-2026-12-02/julio-base.txt
uv run python docs/validation/anexos/RECORRIDA-CONSTRUCCION-2/patrones.py data/activar-respuestas-2026-12-02/julio-base.txt --filas > data/activar-respuestas-2026-12-02/patrones-julio-base.txt
uv run python docs/validation/anexos/PREPARACION-SESION-7/pivote_julio.py data/activar-respuestas-2026-12-02/patrones-julio-base.txt
uv run python docs/validation/anexos/ACTIVAR-SESION-07/delta_julio.py <patrones base> <patrones nuevo> <arnés base> <arnés nuevo>
uv run python docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/tomas_previas.py data/activar-respuestas-2026-12-02/decisiones-base <los 13 días de julio>
uv run botsito motor arnes --simular --meses 2026-07 --salida data/activar-respuestas-2026-12-02/julio-final.txt
uv run botsito motor decisiones --carpeta data/activar-respuestas-2026-12-02/decisiones-final --meses 2026-07 --bitacora 2026-07-07,2026-07-10
(en C:\cm\main y C:\cm\final) uv run botsito motor arnes --simular --meses 2026-07 --diagnostico-cuenta-diaria --salida ".../data/activar-respuestas-2026-12-02/julio-<base|final>-diaria.txt"
cp -n "<original del Escritorio>" "corpus/Estrategia del trader/Material adicional de su operativa/Mensajes del trader/<nombre>"   (cuatro)
uv run botsito --repo <clon> corpus inventory ; uv run botsito corpus inventory ; uv run botsito corpus check --hashes
uv run botsito feedback new --sesion 2026-11-20-sesion-08 --fecha 2026-11-20 --medio audio --grabacion "Material adicional de su operativa/Mensajes del trader/audio-whatsapp-2026-12-02-1010-a43.ogg" --t0 0:00:00 --t1 0:00:31 --objetivo-tipo parametro --objetivo-id toma_antes_de_la_ventana --accion CORRECT --respuesta "…" --valor no_cuenta --registrado-por "…" --recibido-el 2026-12-02 --procedencia trader_grabado --supersede fb-2026-10-04-sesion-04-c3d0c855 --notas "…"
uv run botsito feedback apply --sesion 2026-11-20-sesion-08 --check ; uv run botsito feedback apply --sesion 2026-11-20-sesion-08
uv run botsito spec manifest --escribir ; uv run botsito spec docs --escribir ; uv run botsito spec check
uv run python -B docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/simular_cierre.py
make check > make-check.log 2>&1   (uno por commit)
```

Los `make check` de la rama: todos en verde, 3853 passed y 6 xfailed, con su `SELLO` y un pico de
entre 574 y 584 MiB en `test`.

## 17. Para la orden de cierre (preparado, sin aplicar)

Comprobado sobre copias con `anexos/ACTIVAR-RESPUESTAS-2026-12-02/simular_cierre.py` (salida en
`simular-cierre.txt`): `problemas_a` a `problemas_d` de `tests/unit/test_hoja_de_ruta.py` dan `[]`;
letras vivas A D F G I M N Q (la J fuera, la F viva); la J registrada tras su última vida; y
PROJECT_STATE del cierre, con las cabeceras del ritual (sha de relleno), **24 753 bytes**, que caben
en 25 000 (la rama: 24 811). Lo que simula, y es lo que se propone:

- **La F** (de 1852 a 2214 bytes): «A-35, A-43 y A-58, contestadas por WhatsApp (…), a activar;
  A-48, a la sesión siguiente.» pasa a «A-35, A-43, A-48 y A-58, activadas el 2026-12-02
  (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta por palabras del
  trader y le quita dos parejas en julio con cuenta diaria (07-07 y 07-13, de 07 a 11), que van a la
  sesión 9 como contradicción entre lo dicho y lo hecho; A-43, abierta solo por la retoma; A-35, A-48
  y A-58, a la sesión 9. Lo siguiente: la rama que prepara la sesión 9 (R4.6), que paga la deuda de
  las láminas y no graba hasta R4.7.» (respuesta a la PARADA 1b, punto 5, y a la PARADA 3, punto 4).
- **La J sale** de la Next Action (210 bytes), y al final de HISTORIA, detrás del Archivo 92, el
  bloque «# Next Action HECHA · J · sale de PROJECT_STATE.md en trabajo/activar-respuestas-2026-12-02
  (2026-12-02)» con su texto literal y la decisión de C.4 (§11).
- **Technical Debt**: sale «tests/unit/test_kit.py:706-707 (docstring de _autorizar) …» (C.3; 189
  bytes); la de A-35 **no sale** (A-35 sigue ABIERTA): pasa a «A-35, ABIERTA y bloqueante: respondida
  en parte el 2026-12-01 y el 2026-12-02; a la sesión 9 (R4.6).». **Una deuda nueva de esta rama**:
  `motor decisiones` no admite `--diagnostico-cuenta-diaria`, así que una fila de la corrida diaria
  se explica sin bitácora (§10). Destino propuesto: G.2 de la hoja de ruta (no PROJECT_STATE, por los
  bytes); si va a PROJECT_STATE, son unos 170 bytes y caben (24 753 + 170).
- **La hoja de ruta**: G.2 pierde `NA:J` de su `Refs`, «`kit hoja` roto para un paquete nuevo (J,
  antes de la próxima sesión que etiquete días)» de su «Qué es» y «(J, …)» de su «Depende de»
  («nada.»). **R4.6**: «A-43, A-48 y A-58, contestadas por WhatsApp el 2026-12-01 (…); A-43 sale de
  la lista si la activación la resuelve.» pasa a decir que las cuatro se activaron en lo que contestó
  el trader, que `toma_antes_de_la_ventana` pasó a `no_cuenta` y que **ninguna sale de la lista**:
  A-43 solo por la retoma, junto con A-35 (la hipótesis del consultor: lo de antes de las 7 fue una
  mecha y no una toma), sobre las sesiones **2026-07-07 y 2026-07-13 de 07 a 11** (que pierden su
  pareja con `no_cuenta`; en la preparación se mira en el vídeo de julio, por instantes localizados
  por la voz, qué hizo el precio antes de las 7 y qué tomó él); A-58 sobre una H4 real, con 07:28 como
  «Lo que nos has dicho»; A-48 reformulada sobre una lámina con la zona de control completamente
  validada. **A.2** y **A.5**: la espera de FTMO («respuesta pendiente, y la medida de F17 no se lanza
  sin ella»; «no se lanza hasta que FTMO conteste el correo del 2026-11-26») pasa a decir que FTMO
  contestó el 2026-11-27 y el 2026-12-02, con la remisión a «Correos de FTMO del 26-nov al 2-dic», que
  la medida de las órdenes stop no se corre (decisión del 2026-11-27), que F17 de solo lectura sigue
  y que R17 queda como riesgo para el ADR de C. R4.7 no tiene esa frase (0.0, herencia 3).
  `docs/runbooks/F17-ORDENES.md` no se toca (respuesta a la PARADA 1, punto 7).
- **G.9** (las guardias y el README de feedback) y **la deuda de las láminas** (`PROJECT_STATE.md:158`)
  no son de esta rama: siguen igual (0.2). Esta rama suma a G.9, como dato, otra negativa de `ffprobe`
  sobre `.ogg` (desviación 4).
- **Para el registro de HISTORIA, la línea del mapa**: «El mapa del Escritorio del 2026-12-01 (53
  elementos movidos a `Desktop\Bot v3 - archivo\` y `Desktop\2026-II UP\`, 10 330 ficheros
  verificados) está en `docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/MAPA-ESCRITORIO-2026-12-01.csv`:
  una ruta del Escritorio citada en un documento anterior se busca en su columna `ruta_vieja`.»
- **Para la fila de ERRORES-RECURRENTES** (la escribe `cerrar-rama`): (a) error del consultor: dar
  por bueno en el chat del 2026-12-01 «A-35 resuelve con matiz, A-43 resuelve» sin contrastarlo con
  lo pre-registrado, con SESION-DE-PREGUNTAS ni con la 7a; (b) error del consultor: «PROJECT_STATE a
  unos 10 bytes del tope», cuando eran 189; (c) lección del consultor: una declaración de filas de
  ADR-0093 §4 se escribe sobre la cuenta diaria, o nombra antes los efectos del saldo (RN-032 y
  lotes), porque con la cuenta arrastrada quitar una operación mueve las de días siguientes (aquí:
  la fila del 07-10 apareció y la pareja del 07-13 no se declaró); (d) de la sesión: un CORRECT
  nuevo sobre un parámetro que ya tiene un CORRECT de otra sesión necesita `supersede`, o `feedback
  apply` de la sesión vieja devuelve el valor viejo (medido); (e) de la sesión: `motor decisiones`
  no tiene la cuenta diaria (la deuda nueva de arriba).
- El encargo de la sesión 9 hereda: S-1 (A-35) y A-43 juntas sobre el 07-07 y el 07-13; S-4 (A-58)
  con 07:28; A-48 con la zona de control validada.

## Estado

Rama lista para revisión, NO cerrada. Lo repite «Estado final», al final del todo, tras el informe del revisor (revisor, a1: la tabla de veredictos tiene que ser la última sección con esa palabra en el título, y el estado va al final).

## 18. Tabla final de veredictos

Con las columnas de una extracción. Es la ÚLTIMA sección de este informe con «Tabla» en el título:
ni el informe del revisor ni nada posterior lleva esa palabra en un título (B.4). La guardia de «en
parte» no lee este informe (no se tocó: A-43 sigue ABIERTA).

| Código | Ambigüedad | Tramo | Propuesta |
|---|---|---|---|
| S-1 (vídeo del 2026-12-02) | A-35 | 01:15-05:10 (1:53, referido por Aleks) | en parte: sin «siempre», sin la vela contraria, varias velas solo sobre el gráfico; SIGUE ABIERTA y bloqueante, sin `fb-` |
| S-4 (vídeo del 2026-12-02) | A-58 | 05:14-08:11 (07:28) | en parte: otro criterio con un «podría»; SIGUE ABIERTA, DEFAULT_AMBIGUOUS, sin `fb-` |
| A-43 (vídeo y notas del 2026-12-02) | A-43 | 08:11-11:58 (11:05); notas de las 10:10 y las 10:11 | en parte: `toma_antes_de_la_ventana` → `no_cuenta` (CORRECT, `fb-2026-11-20-sesion-08-08c80619`); SIGUE ABIERTA por la retoma |
| S-3 (nota de las 7:13 del 2026-12-01) | A-48 | 00:00-00:27 | en parte: no dice dónde pone el 0; SIGUE ABIERTA, sin `fb-` |

## 19. La CI de Linux

La rama toca tests de guardia (encargo, §7): empujada sin tocar la local,
`git push origin trabajo/activar-respuestas-2026-12-02:refs/heads/fix/activar-respuestas-2026-12-02`.

- **Run 46972655337**, sobre `ab69f09c` (el commit del informe completo, antes del revisor): `X
  python in 8m39s`, falla `Run make check` con **un solo test**,
  `tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama
  'trabajo/activar-respuestas-2026-12-02'; la rama actual es 'fix/activar-respuestas-2026-12-02'»),
  el fallo aceptado por el nombre `fix/`; **1 failed, 3755 passed, 103 skipped**
  (`gh run view 46972655337 --log-failed`).
- El run del último commit (el de los arreglos del revisor) va en el mensaje de entrega: un commit
  no puede llevar el número de su propio run.

El informe del revisor (el subagente `revisor`, con los ocho alcances del encargo, §7), pegado tal
cual en la sección siguiente; no cita ningún tramo no citable, así que no se retira nada.

## Informe del revisor · trabajo/activar-respuestas-2026-12-02 · 2026-12-02

Revisado sobre HEAD ab69f09c (13 commits sobre main c8347551; árbol limpio). El sello de `make-check.log` (`SELLO: make check en verde sobre el arbol 698eac87…`) coincide con `git rev-parse HEAD^{tree}` = `698eac877bba3a6dcb01243268a16a54cf31d8d9`.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | menor | El estado del informe se contradice y no está al final. La cabecera dice «Estado: EN CURSO». La sección «## Estado» ya dice «Rama lista para revisión, NO cerrada», cuando a esa hora todavía faltaban la CI y el revisor. Además, esa sección va antes de §18, cuando CLAUDE.md pide «con su estado al final». Hay un conflicto con B.4, que obliga a que la tabla de veredictos sea la última sección con esa palabra. Qué hace falta: en el último commit, dejar un solo estado y poner la cabecera de acuerdo con él. Lo de que vaya al final, compatibilizarlo con B.4 (por ejemplo, repetir el estado al final del todo, sin esa palabra en el título). | `docs/validation/ACTIVAR-RESPUESTAS-2026-12-02.md:3` («Estado: EN CURSO»); `:1324-1326`; `:1328` («## 18. Tabla final de veredictos») |
| a2 | menor | Una cita del mapa A.4 junta dos segmentos y quita el «¿Por qué?» repetido sin poner «…». El informe dice «…¿por qué? Porque si yo me dirijo a M15…», y la filtrada dice «¿por qué?» [03:02] seguido de «¿Por qué? Porque si yo me dirijo…» [03:04]. No cambia el sentido y no entra en la spec. Qué hace falta: poner «…» donde se omite texto. | `ACTIVAR-RESPUESTAS-2026-12-02.md:292`; filtrada del vídeo, líneas `[03:02]` y `[03:04]` |

Comprobado sin hallazgos:
- **Contrato.** `uv run python scripts/contrato_rama.py` da `CONTRATO: 37 ficheros dentro del contrato de trabajo/activar-respuestas-2026-12-02 (riesgo alto, …, 6 comprobaciones para el revisor)` y `G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-02 para trabajo/activar-respuestas-2026-12-02, estadiada`, con exit 0.
- **Comprobaciones del contrato que no escriben:**
  - `uv run botsito state check` da `OK: rama 'trabajo/activar-respuestas-2026-12-02' - funcionalidad actual: …`, con exit 0.
  - `uv run botsito knowledge validate` da exit 0, con `OK: 204 registros de feedback, historial intacto, commits con Fuente`, `OK: 753 items de evidencia, 0 contradicciones abiertas, historial intacto`, `OK: 1323 documentos: todo id citado existe…`, `OK: 37 reglas de spec … hash del manifiesto al dia` y `OK: 59 ambiguedades registradas…`. Los AVISO son los de siempre: 8 citas con tiempos parciales, 396 ítems llm sin propuesta y los dos `ventanas.yaml` con su config congelado.
  - `uv run botsito feedback apply --sesion 2026-11-20-sesion-08 --check` da `= toma_antes_de_la_ventana 'no_cuenta' <- fb-2026-11-20-sesion-08-08c80619` / `1 parametros; 0 cambian, 1 ya estaban` / `--check: no se ha escrito nada`, con exit 0.
  - `uv run botsito corpus check --hashes` da `OK: el corpus coincide con el manifiesto (hashes)`, con exit 0.
- **`make check`, no lo lancé.** Su evidencia, en `make-check.log`: `3853 passed, 6 xfailed in 1648.75s`, `SELLO … 698eac87…` (= árbol de HEAD) y `PICO DE MEMORIA de make check: 581 MiB en test`.
- **Trailers `Fuente:`.** Los dos commits que tocan `knowledge/spec` llevan Fuente en el cuerpo:
  - 130083c5: `Fuente: fb-2026-11-20-sesion-08-08c80619`. El registro existe.
  - b036cd52: `Fuente: ADR-0084, ADR-0094, ADR-0056, ev-v17-001847-4e7b7c0b`. Los tres ADR existen (`0056` nombra A-48 cinco veces) y el ítem existe en `knowledge/evidence/v17/`.
  - Ningún commit toca `knowledge/cases`.
- **Holdout:**
  - Nada en `knowledge/cases/` (`git diff --name-status`).
  - Ningún fotograma: `knowledge/corpus/fotogramas/` no cambia, y entre los comandos del informe no hay ningún `frames show`.
  - Las fechas añadidas por mes son 2025-01:1, 2026-04:2, 2026-07:183, 2026-09:9, 2026-10:57, 2026-11:81 y 2026-12:417. Revisé las de octubre y noviembre una a una: son fechas de trabajo (sesiones, registros, ramas, carpetas del Escritorio), ninguna es un día de material.
  - Los anexos no llevan R, dinero, porcentajes ni resultados (el `grep` de usd, %, R=, ganad, perdid y saldo sale vacío).
  - El aspa solo aparece en lo copiado del encargo y en la lista de lo que no se copia.
  - Las cinco filas del 2026-12-02 de HOLDOUT-EXPOSICIONES solo se añaden (5/0), cada una con su hora y escrita antes de lo que declara. La de las 09:12 lleva (a), (b) y (c). La de las 11:16 declara que Aleks no miró la pantalla. Que los audios se transcribieran antes de su fila está declarado (desviación 6).
- **Regímenes de cambio:**
  - `knowledge/feedback/`: una sola `A`. `data/manifests/`, `transcripciones/`, `fotogramas/` y `libros.yaml`: sin cambios. HISTORIA: 181/0.
  - CORRECT frente a RESOLVE: el valor `cuenta` estaba fijado por el trader (fb-…c3d0c855). El nuevo es un `CORRECT` con `supersede: fb-2026-10-04-sesion-04-c3d0c855`, que es el último de su cadena: solo esos dos registros nombran el parámetro.
- **Ambigüedades:**
  - Ningún `estado:` cambia en `ambiguedades.yaml`: solo crece el texto de A-35, A-43, A-48 y A-58.
  - En los dos commits, `docs/spec/ambiguedades.md` va en el mismo commit que el yaml (`git show --stat 130083c5 b036cd52`).
  - La tabla Known Ambiguities de PROJECT_STATE no cambia (el diff solo toca la cabecera y «Archivo 92»).
- **ADR.** Solo cambia ADR-0062, con un recuadro (12/0, todas las líneas `>`). Su `## Estado` no cambia, y su fila del README sigue `ACTIVE`.
- **Informes cerrados.** FTMO-REGLAS.md (33/0) y RESPUESTAS-FTMO.md (10/0) solo ganan un recuadro `>` fechado y con la rama (comprobado con `git diff -U0` filtrando lo que no es `>` ni vacío: nada).
- **Tres guardias de `cita`.** No aplica: no hay ningún sitio nuevo con `cita`.
- **Cifras.** Ninguna `forma` cambia (`strategy_spec.yaml` solo cambia en las notas de RN-004).
- **Citas del informe comprobadas contra su fuente:**
  - `primitivas.py:317-347` y `:344-346`: casan.
  - ADR-0071 §2 «`firma_volumen_max_lotes`: 100 → 50»: casa (`docs/adr/0071-*.md:56`).
  - `ev-v17-001847-4e7b7c0b` («es todo igual pero al revés», tema `liquidez.m15.nivel_congelado_al_tomarse`): casa.
  - `ev-v17-010424-6d7f2d3f` («antes de las 7 solo se usa para trazo de liquidez»), citado en `parametros.yaml`: casa.
  - `ev-v9-004533-d075b080` («la toma ya dentro»): casa.
  - Los literales de A-48 (00:00 y 00:27) y de la nota de las 8:40 (00:42) casan con `RESPUESTAS-TRADER-2026-12-01.md:503-510`.
- **Evidencia nueva.** No aplica: no se añade ningún ítem a `knowledge/evidence/`.
- **Ensayos.** Las corridas diarias y la regresión de §14 se hicieron en `git worktree` desechables, según el informe (§10, §14).

### Eje (b) · Encargo
Resumen: 0 bloquea, 2 importa, 1 menor. Requisitos: 30 hechos, 1 parcial, 0 no hechos (y 3 que no aplican porque nada se cerró, más 3 hechos de otra forma y declarados).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | §0 Base c8347551 y CI de main 46757239892 en verde | Hecho | `gh run view 46757239892 --json headSha,conclusion,headBranch` da `success`, `main`, `c8347551…` |
| 2 | §0 Apertura: encargo, contrato y Archivo 92 | Hecho | 1679b848; HISTORIA +181/0 |
| 3 | §0 Lo protegido sale en el commit que lo necesita | Hecho | `git show 1679b848:contrato.yaml`: protegidos A, B y C; salen en 03bd417e…b036cd52 (`git log -- contrato.yaml`) |
| 4 | §0 Ninguna línea nueva en PROJECT_STATE | Hecho | diff 4/4 (cabecera y «Archivo 92»); `wc -c` da 24811 |
| 5 | §1 El motor no cambia; en domain solo comentarios (alcance 5) | Hecho | El diff de `src/` es un trozo de `pivotes_m15.py` (líneas 32-34), dentro del docstring del módulo (`"""` en :1 y :49). `src/botsito/engine` no aparece en el diff |
| 6 | §1 A-13, A-48, A-53 y A-59 sin estado ni valor | Hecho | Ningún `estado:`/`valor:` de ambigüedades en el diff |
| 7 | §1 Ni láminas, ni `transcribir_sesion.py`, ni SESION_EN_CURSO | Hecho | No aparecen en `--name-status` |
| 8 | §1 El literal del aspa en ningún fichero | Hecho | El grep de «aspa» en el diff solo da el encargo copiado, las listas de prohibidos y el informe §15:8 |
| 9 | §1 PIVOTES, PREREGISTRO, criterio_fidelidad, Marcador, docs/plan sin tocar | Hecho | No aparecen en el diff |
| 10 | §1 Next Action, Technical Debt y hoja de ruta, solo preparadas | Hecho | informe §17; `simular_cierre.py` |
| 11 | 0.0 Las 22 afirmaciones, con recuento | Hecho | informe :41 (18/4/0); cuadra con las filas :46-67 |
| 12 | 0.1 Fila de HOLDOUT antes del primer make check, con (a), (b) y (c) | Hecho | fila de las 09:12 |
| 13 | 0.2-0.5 | Hecho | informe §1 |
| 14 | A.1-A.4 y PARADA 1 con las preguntas tal cual | Hecho | informe :223-435 |
| 15 | A.5/A.5' Corpus: clon, diff del manifiesto (entradas + resumen, sin `raiz:`), `corpus check` | Hecho | diff de `manifest.yaml`: 4 entradas y 2 líneas del resumen; `corpus check --hashes` OK |
| 16 | A.5 `fuentes.yaml` con la forma del 2026-12-01 | Hecho | `fuentes.yaml:490-508`; misma forma que :465-489 |
| 17 | A.1'-A.4' y PARADA 1b | Hecho | informe :523-573 |
| 18 | B.1 fb- de A-43: CORRECT a no_cuenta, `--medio audio`, grabación, t0/t1, `recibido_el`, procedencia (alcance 3) | Hecho de otra forma (declarado) | `fb-…08c80619.yaml`; desviaciones 9-10; `supersede` aceptado por el consultor (PARADA 2, punto 2); t1 31 s ≤ 31,85 s |
| 19 | B.1 Sin fb- para A-35, A-48 y A-58 | Hecho | Solo hay un registro nuevo |
| 20 | Respuesta 1b: A-43 SIGUE ABIERTA (alcances 3 y 6) | Hecho | No cambia ningún `estado:`; `test_en_parte_no_se_cierra.py` no está en el diff |
| 21 | B.2 Los cinco sitios | No aplica (nada se cerró) | PROJECT_STATE, `hoja_preguntas.py`, la guardia y `test_kit.py` (salvo el docstring) no cambian |
| 22 | B.3 Recuadro en ADR-0062 junto a §2 | Hecho | `0062-…md:34-45`, tras §2 y antes de §3 |
| 23 | B.4 Guardia de «en parte» | No aplica (alcance 6: no se tocó) | No aparece en el diff |
| 24 | B.5 A-48 con su línea y los dos literales de 7:13 | Hecho | `ambiguedades.yaml` (+8); los literales casan con RESPUESTAS-TRADER-2026-12-01.md:503-504 |
| 25 | Respuesta 1, punto 4: líneas «RESPONDIDA EN PARTE» de A-35 (referida), A-58 (07:28) y A-43 (11:05) | Hecho | Los literales casan con las versiones de Aleks y con la filtrada (alcance 2, abajo) |
| 26 | Test que cambia de sentido a propósito (alcance 4) | Hecho | `test_escenarios_por_sesion.py:52` y el test `…la_decide_el_parametro`: el diff lo dice en el comentario y en el docstring; regresión contra main en informe §14 |
| 27 | B.6 Comentarios de domain | Hecho | Solo `pivotes_m15.py:32` (era viejo); `sesgo.py` no cambia |
| 28 | B.7 D0: control, filas declaradas antes, final, y PARADAS 2 y 3 | Hecho de otra forma (declarado) | `filas-declaradas-a43.txt` va en a3ae25b4, antes de 130083c5; deltas en los anexos; desviación 13 |
| 29 | C.1 Mapa del Escritorio, README y sección | Hecho | README del anexo :42-67 con los dos sha256 y `ruta_vieja` |
| 30 | C.2 Recuadro de FTMO-REGLAS (alcance 7) | Hecho, sin poder abrir la web (abajo) | FTMO-REGLAS.md:69-100 casa con lo que el informe dice que trae cada página (:726-728) |
| 31 | C.3 Docstring de `_autorizar` | Hecho | `test_kit.py:706-709`, solo docstring |
| 32 | C.4 La J, sin tocar código | Hecho | `hoja_docx.py` y `knowledge/cases/kit/` no aparecen en el diff; informe §11 |
| 33 | C.5 Correos parafraseados, sin literales ni nombres; recuadro de remisión | Hecho | informe :750-791 sin nombres; RESPUESTAS-FTMO.md +10/0 |
| 34 | §6 Para la orden de cierre, comprobado sobre copias | Hecho | informe §17; `simular-cierre.txt` |
| 35 | §7 CI por fix/ con el número de run en el informe | Parcial | Ver b1 |
| 36 | Respuestas copiadas tal cual en el encargo y en el informe | Hecho | `diff` de los seis bloques (PARADA 1, 1b, 2, 3 y los añadidos de las 11:10 y 11:35): idénticos |
| 37 | Diff vacío fuera de la lista blanca (alcance 8) | Hecho | `contrato_rama.py`: 37 ficheros dentro; `--name-status` revisado a mano |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | El requisito 33 del informe («§7 Informe, CI por fix/, revisor, frase final») va como «Hecho», pero el informe no trae el número de run, que el encargo pide («Dame el número de run»). Esa CI no había terminado al revisar. Qué hace falta: cuando acabe, poner el run y su conclusión en el informe y dejar el requisito en «Hecho» solo entonces. | `ACTIVAR-RESPUESTAS-2026-12-02.md:1227`; `grep "fix/\|gh run"` en el informe: ningún run de la rama. `gh run list --branch fix/activar-respuestas-2026-12-02` da `in_progress … 46972655337`, con `refs/heads/fix/activar-respuestas-2026-12-02` = ab69f09c |
| b2 | importa | El texto de A-43 en la spec se quedó en la decisión anterior a la PARADA 3: «con una lamina; candidata, la sesion 2026-07-07 de 07 a 11». La respuesta a la PARADA 3 (punto 3) fija dos sesiones candidatas, 07-07 y 07-13, y la hipótesis de que A-43 y A-35 se pregunten juntas. El informe sí lo dice (§12, §17), pero la spec no. La respuesta no obliga a tocar el yaml, pero el consultor lo vería desfasado. Qué hace falta: o una línea más en A-43 (con `spec docs --escribir` y su Fuente en el mismo commit), o decir en el informe que el texto de la spec se queda así a propósito y por qué. | `knowledge/spec/ambiguedades.yaml:1395-1396`; encargo :339 (PARADA 3, punto 3) |
| b3 | menor | La `respuesta_literal` del fb- es el texto de la filtrada de 10.10.06, y casa con ella exactamente. Pero Aleks no dijo «confirmo tal cual» de ese audio, como sí hizo con 10.11.15: dio su sentido. La respuesta 1b pedía «El literal es el confirmado por Aleks». Está declarado (desviación 9: «Aleks no lo corrigió y dijo su sentido») y el consultor no lo objetó después. Qué hace falta: nada en la rama; si el consultor quiere confirmación expresa, que Aleks la dé. | `fb-2026-11-20-sesion-08-08c80619.yaml:9-11`; filtrada 10.10.06 `[00:00]`+`[00:30]`; encargo :263 (respuesta 3 de Aleks) y :281 |

Alcance (2), literales contra la filtrada y contra Aleks:
- **Filtrada de 10.10.06:** el fb- y la cita de 10:10 en `parametros.yaml`, `ambiguedades.yaml` y `strategy_spec.yaml` casan.
- **10.11.15:** «Entonces no, y llega a tomar esa liquidez, pues no cuenta» casa con la filtrada `[00:09]` y con Aleks (encargo :261).
- **10.11.00:** se usa la versión de Aleks, palabra por palabra (encargo :262).
- **Vídeo, 11:05 y 07:28:** se usan las versiones de Aleks, palabra por palabra (encargo :207).
- **A-35:** referida, como manda la respuesta 1b (punto 2); casa con la filtrada [01:53]-[02:40].
- **Citas del mapa A.4 contra la filtrada del vídeo:** casan, salvo a2.

### Lo que no pude comprobar
- **Las tres URL de FTMO (alcance 7).** Mi Bash no puede usar `curl` («SOLO LECTURA bloquea: `curl` escribe»), y la guardia niega `curl | python -c`. No tengo herramienta web. Comparé el recuadro con lo que el informe dice que trae cada página (:726-728), y casan. Hay una frase del recuadro (a) que la tabla del informe no recoge: «un Challenge comprado como Standard no pasa nunca a Swing». Las fechas `dateModified` (2026-10-06, 2026-10-11, 2026-04-21) tampoco las pude ver.
- **C.5 contra los correos.** No tengo los correos. No encuentro nombres de personal. Las únicas comillas atribuibles son «sustancialmente mayor(es)», en español, igual que en la paráfrasis del consultor del encargo (:195, :197), y no las puedo cotejar con el original.
- **La CI de `fix/activar-respuestas-2026-12-02`:** run 46972655337, `in_progress` al revisar (b1).
- **`make check`:** no lo lancé (escribe); uso `make-check.log` (arriba). No ejecuté pytest suelto (escribe caché); `test_escenarios_por_sesion.py` va cubierto por el sello del árbol de HEAD.
- **El fin del segmento `[00:30]` de 10.10.06**, para saber si t1 = 0:00:31 lo cubre entero: la filtrada solo da el inicio. Sí está dentro de la duración (31,85 s).
- **Que ningún fotograma se abrió:** solo lo sostienen los comandos del informe y que `fotogramas/` no cambia. No hay registro que lo pruebe.
- **Los audios y el vídeo:** no los escuché, así que no puedo confirmar por mi cuenta las versiones de Aleks. Me atuve a su texto copiado en el encargo.

### Comandos ejecutados
```
git branch --show-current ; git merge-base main HEAD ; git log --format='%h %s' main..HEAD ; git diff --stat main...HEAD ; git status --short
uv run python scripts/contrato_rama.py
uv run botsito state check
uv run botsito feedback apply --sesion 2026-11-20-sesion-08 --check
uv run botsito corpus check --hashes
git ls-remote --heads origin "fix/*" "trabajo/*" ; git branch -a
gh run list --branch fix/activar-respuestas-2026-12-02 --limit 3
git diff main...HEAD -- src/ tests/unit/test_kit.py tests/unit/test_escenarios_por_sesion.py
git diff --name-status main...HEAD
git log --format='%h%n%B----' main..HEAD -- knowledge/spec knowledge/cases
ls docs/adr | grep … ; git ls-files knowledge/evidence | grep ev-v17-001847-4e7b7c0b
git diff main...HEAD -- knowledge/spec/ambiguedades.yaml knowledge/spec/parametros.yaml knowledge/spec/strategy_spec.yaml knowledge/spec/spec_manifest.yaml
grep -n "aspa" docs/validation/RESPUESTAS-TRADER-2026-12-01.md ; sed -n 495,510p … ; grep -n "8:40\|siempre sí" …
git diff main...HEAD | grep -n -i "aspa\| X)\|una X"
git diff --numstat main...HEAD -- (HOLDOUT, FTMO-REGLAS, RESPUESTAS-FTMO, ADR-0062, HISTORIA, fuentes, manifest, PROJECT_STATE) ; git diff … HOLDOUT-EXPOSICIONES.md | grep '^+|'
git diff main...HEAD -- PROJECT_STATE.md ; wc -c PROJECT_STATE.md
git diff -U2 main...HEAD -- ADR-0062 FTMO-REGLAS.md RESPUESTAS-FTMO.md
curl … (NEGADO por solo_lectura y por la guardia; dos intentos)
git diff main...HEAD -- knowledge/corpus/manifest.yaml knowledge/corpus/fuentes.yaml ; sed -n 455,489p knowledge/corpus/fuentes.yaml
grep -o -h -E fechas en los anexos | sort | uniq -c
git diff main...HEAD (sin HISTORIA) | grep '^+' | fechas por mes ; fechas de oct/nov únicas y su contexto
cut -d';' -f1,3,5 MAPA-ESCRITORIO-2026-12-01.csv | cut -c25-   (un primer intento con sed, negado por la guardia)
ls -la make-check.log ; grep SELLO/PICO/passed make-check.log ; git rev-parse HEAD^{tree}
Read: encargo, informe, contrato, fb-…08c80619.yaml, filas-declaradas-a43.txt, tomas_previas.py, README del anexo
Read (fuera del repo): las cuatro .filtrada.md y dos .registro.txt de C:\Users\USER\Desktop\respuestas-trader-2026-12-02\
grep -n cita_literal/tema de ev-v17-001847-4e7b7c0b, ev-v17-010424-6d7f2d3f, ev-v9-004533-d075b080
grep -rl toma_antes_de_la_ventana/c3d0c855 knowledge/feedback/
git diff main...HEAD -- docs/spec/glosario.md docs/spec/parametros.md
grep "^## .*Tabla" SESION-08-EXTRACCION.md e informe ; sed -n 19,41p tests/unit/test_en_parte_no_se_cierra.py
uv run botsito knowledge validate (salida al terminal, sin log)
git diff -U0 (recuadros) | grep -v '^+>' 
git log/show contrato.yaml (1679b848)
git show --stat 130083c5 b036cd52
sed -n 14,22p knowledge/spec/spec_manifest.yaml
sed -n 317,347p src/botsito/engine/primitivas.py ; grep ADR-0071 ; grep FTMO-REGLAS R11
grep -n 0062 docs/adr/README.md
diff <(encargo) <(informe) de los seis bloques copiados
gh run view 46757239892 --json headSha,conclusion,headBranch
grep resultados/dinero en los .txt de los anexos
```

Ficheros relevantes: `C:\Users\USER\Desktop\Bot v3\docs\validation\ACTIVAR-RESPUESTAS-2026-12-02.md`, `C:\Users\USER\Desktop\Bot v3\knowledge\spec\ambiguedades.yaml`, `C:\Users\USER\Desktop\Bot v3\knowledge\feedback\2026-11-20-sesion-08\fb-2026-11-20-sesion-08-08c80619.yaml`, `C:\Users\USER\Desktop\Bot v3\docs\validation\FTMO-REGLAS.md`, `C:\Users\USER\Desktop\Bot v3\make-check.log`.

## Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | menor | Arreglado: la cabecera dice ya «Rama lista para revisión, NO cerrada»; la sección «## Estado» remite al final, y «## Estado final», sin esa palabra en el título, cierra el informe tras esta respuesta. La tabla de veredictos sigue siendo la última sección con «Tabla» en el título (B.4) |
| a2 | menor | Arreglado: la cita del mapa A.4 lleva «…» donde se omite el segundo «¿Por qué?» ([03:02]-[03:04]) |
| b1 | importa | Arreglado: §19 con el run 46972655337 sobre `ab69f09c` y su resultado (el único fallo aceptado); el requisito 33 de §15 lo cita. El run del último commit, en el mensaje de entrega |
| b2 | importa | Arreglado: el texto de A-43 en `ambiguedades.yaml` dice ya las dos sesiones candidatas (2026-07-07 y 2026-07-13 de 07 a 11), que la contradicción se le pregunta al trader y no la decide el delta, y la hipótesis del consultor de preguntar A-43 y A-35 juntas (respuesta a la PARADA 3, punto 3); `spec docs --escribir` en el mismo commit, con `Fuente: fb-2026-11-20-sesion-08-08c80619` |
| b3 | menor | Sin cambio en la rama, como dice el revisor: está declarado (desviación 9) y el consultor no lo objetó. Si quiere confirmación expresa del literal de la nota de las 10:10, la da Aleks |

Lo que el revisor no pudo comprobar: las tres URL de FTMO (sin herramienta web; las abrió la sesión
con un subagente de lectura web, C.2, y la frase «un Challenge comprado como Standard no pasa nunca a
Swing» es de la página (a): «if you purchase an FTMO Challenge as a Standard account type, it is not
possible to change it to a Swing account type at a later stage»); los correos de FTMO (no los tiene
nadie más que el consultor); y la CI, que ya terminó (§19).

## Estado final

Rama lista para revisión, NO cerrada.
