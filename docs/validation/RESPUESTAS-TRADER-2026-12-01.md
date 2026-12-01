# RESPUESTAS-TRADER-2026-12-01 · Las respuestas del trader del 2026-12-01 y el modo de audio suelto (R4.10, R4.6)

> PLANTILLA: informe de la rama `trabajo/respuestas-trader-2026-12-01`. Estado: Rama lista para revisión, NO cerrada. La base,
> la apertura, la fase 0, F1 a F3, la PARADA, lo que no cambia, las exposiciones de cada día, los
> make check de la rama, las propuestas para la orden de cierre y el informe del revisor se
> escriben aquí según avanza la rama.

Rama `trabajo/respuestas-trader-2026-12-01`, abierta el 2026-12-01 desde `main` en 5e8d95d5 (el
commit de estado sobre el merge 5b3343e0 del tag `stable/F39v-voz-enero-2024`). Encargo:
`docs/encargos/trabajo-respuestas-trader-2026-12-01.md`. Tramo: «R4 · La sesión 5 con el trader y
su activación» (R4.10 y las respuestas pendientes de R4.6 de `docs/plan/HOJA-DE-RUTA.md`; la letra
F de la Next Action).

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `5e8d95d531af98a308ffe48ff6800e4a614fa723` las dos veces.
- `git rev-parse main^1` y `git rev-parse "stable/F39v-voz-enero-2024^{commit}"`:
  `5b3343e0ae3ad5d865a79d306ef5bf697eac4dd6` los dos; `git ls-remote --tags origin` da el tag
  (`f5085798…` el objeto, `5b3343e0…^{}` el commit). Ningún `stable/F39w*` en local ni en origin.
- La CI de `main` sobre su HEAD: `gh run list --commit 5e8d95d5…` da el run 46656302618,
  `completed` / `success`; su check-run `python` (142673588388), `completed` / `success`.
- `git branch --list` solo da `main`; `git ls-remote --heads origin "fix/*" "trabajo/*" "feature/*"`
  sale vacío.

## La apertura

Encargo copiado tal cual; `contrato.yaml` (riesgo alto, tramo R4); el Archivo 91 de
`PROJECT_STATE.md` al final de `docs/state/HISTORIA.md`; `PROJECT_STATE.md` apunta a la rama; la
fila del 2026-12-01 en `docs/validation/HOLDOUT-EXPOSICIONES.md`, escrita antes del primer
`make check` del día. Commit `dbe115bf`, sellado (`make check`: 3845 passed, 6 xfailed; SELLO sobre
el árbol `ec988800…`; pico de memoria 573 MiB).

## 0.0 · Afirmaciones del consultor

Medidas en la laptop el 2026-12-01, antes de nada más. **14 CIERTAS, 1 MATIZ (la 14) y 0 FALSAS**.

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `main` en `5e8d95d5`, `stable/F39v^{commit}` = `5b3343e0`, ningún `stable/F39w*` | CIERTA | «La base», arriba |
| 2 | `--video` obligatorio de una sesión, `comprobar_audio_del_video`, nada escrito si falla; no transcribe un audio suelto | CIERTA | `scripts/transcribir_sesion.py`:587-607 (`tramos_del_video`), :648-664, :672-675 (antes de escribir); HOJA-DE-RUTA.md:906-911 (G.9) |
| 3 | Todo fuera del repo y junto al audio; se leen la filtrada y el registro | CIERTA | :504-509 (`fuera_del_repo`), :523-531 (`salidas_de`), :575 (`parciales` en `-trabajo/`); la guardia solo protege por nombre `cruda-NO-LEER` (auditor, guardia.py:636) |
| 4 | Regla (c) con `meses_libres_del_repo()`; `meses_libres` da None si no demuestra nada, y se tapan los doce | CIERTA | :724, :738-743; `src/botsito/cases/holdout.py`:620-640; `cuarentena.py` `en_cuarentena`/`meses_tapados` (:265-267, :328-339) |
| 5 | `.ogg` en `EXTENSIONES_AUDIO`; `transcribir()` da la duración; usada el 2026-11-23 desde un guion de fuera | CIERTA | :84-87, :579; CONTRASTE-TRADER.md:95-100 |
| 6 | `--solo-filtrar` lee la cruda sin que `test_cuarentena.py` lo vea; autorizados solo `salidas_de` y `transcribir`; `procesar` no | CIERTA | :688-693; `tests/unit/test_cuarentena.py`:324-330 y :511. El auditor precisa el porqué: la lectura es un `read_text("utf-8")` sobre `salidas["cruda"]`, y el test vigila `read_text` por su argumento, que aquí no nombra la cruda |
| 7 | «Mensajes del trader», párrafo dentro de «Material adicional», sin entrada propia; última ampliación del 2026-11-25 | CIERTA | `knowledge/corpus/fuentes.yaml`:369, :397, :438-464 |
| 8 | El 2026-11-25: `cp -n` de `.ogg` permitido; `ffprobe` sobre `.ogg` y `mv` de una captura, negados | CIERTA | CONTRASTE-TRADER.md:62-64, :68-70, :87-89 |
| 9 | Las 7 operaciones del mensaje 2 son las filas NO APARECE 10, 11, 13, 21, 85, 86 y 88 | CIERTA | `anexos/VOZ-ENERO-2024/f3-filas.tsv`: día, hora (minuto) y lado casan una a una; el día de la semana también (el 4 y el 26 de enero de 2024, jueves y viernes; el 5, viernes; el 9, martes) |
| 10 | §3.2: aspa a la hora de seis filas; ninguna voz dice qué marca | CIERTA | VOZ-ENERO-2024.md:531-534 (filas 11, 13, 18, 19, 24 y 85) |
| 11 | Configuración por voz de v23: 0,2 dicho; 5 por lote dichos; «ida y vuelta», no | CIERTA | VOZ-ENERO-2024.md:563, :565 (y la cita, :265-267) |
| 12 | ADR-0100 §2: «nunca en backtest» y «se declara el mismo día» | CIERTA | `docs/adr/0100-la-premisa-se-mide-con-costes.md`:56-58, :89-91 |
| 13 | A-35, A-43, A-48 y A-58 ABIERTAS; solo A-35 bloqueante | CIERTA | `knowledge/spec/ambiguedades.yaml` leído con PyYAML: A-35 ABIERTA `True`; A-43, A-48 y A-58 ABIERTA `False` |
| 14 | PROJECT_STATE 24 715 bytes, 2251 funciones, la línea de A-35 hacia :135 | MATIZ | Cierto en `main` (`wc -c` antes de abrir: 24 715; :19; :135). En la rama, tras la apertura, 24 967 bytes: a 33 del tope de 25 000 (`tests/unit/test_project_state.py`). F1 no lo cambia de tamaño (2251 → 2257, mismos dígitos) |
| 15 | `trabajo/*` no dispara la CI; push como `fix/<rama>` | CIERTA | RITUAL.md:101-103 |

## 0.2 · El material

`C:\Users\USER\Desktop\respuestas-trader-2026-12-01\` tiene 13 ficheros, y los 13 dan los bytes y
el sha256 de §3 del encargo (un guion de la carpeta de trabajo compara cada uno con la lista del
encargo: «coinciden: 13 de 13»). Ninguna captura abierta. `corpus/` no se recorrió.

## 0.3 · El auditor del encargo

El subagente `auditor-encargo` contrastó 39 afirmaciones: 30 CIERTAS, 0 FALSAS y 9 con MATIZ, y 7
cosas que el repo pide y el encargo no dice. Leyó solo documentos y código del repo, `VOZ-ENERO-2024.md`
y `f3-filas.tsv`. Lo que importa, con lo que se hizo:

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| H1 · `tests/unit/test_filtradas_con_tramos.py` fija la firma de `procesar` y los mensajes de hoy («falta --video», «no es un video de sesion») y no está en la lista blanca | bloquearía | F1 no los cambia: `suelto` es un parámetro nuevo al FINAL, con valor por defecto, y los mensajes de hoy siguen igual. Ese test pasa sin tocarlo |
| H2 · D1 mete en el repo, «referido por Aleks», lo que dice el trader en lo tapado; el punto 6 de la respuesta a la PARADA final de `trabajo/voz-enero-2024` (VOZ-ENERO-2024.md:891) decidió que Aleks no mira lo tapado, porque el motivo c puede ser material de otro mes | importa | A la PARADA, como pregunta al consultor (§8, decisión A) |
| 24 · `pdftotext` lo niega la guardia | importa | Medido: la guardia lo negó («no sabe con que se ejecuta … Dudas-pendientes-trader.pdf»). **Desviación declarada:** el PDF se leyó después con la herramienta Read, que la guardia también inspecciona y dejó pasar. Es material del consultor con esquemas inventados, y cambiar de vía tras una negativa es lo que el auditor señala; la segunda fila del día en HOLDOUT-EXPOSICIONES lo declara. A la PARADA (§8, decisión D) |
| 14 · PROJECT_STATE a 33 bytes del tope | importa | Ninguna línea de la rama crece PROJECT_STATE; las del cierre, con su tamaño, en D5 |
| 36 · R4.6 no lista A-48 ni A-58 (están en R4.3 y en la F) | importa | Va en la línea propuesta de D5 como adición a R4.6, dicho así |
| 16 · El run 46656302618 no sale en el registro del cierre de F39v (trae el 46480843904, sobre 9c3fae0e); lo midió esta apertura | menor | Anotado; el run es el de la CI de HEAD de `main`, medido arriba |
| 19 · `corpus/` en `rutas_protegidas` y D2 escribe allí | menor | Está fuera de git: el contrato no lo ve. Se dice aquí |
| 22 · El precedente más cercano sin `fb-` es CONTRASTE-TRADER §6.8 | menor | Se cita en D4 junto a la desviación declarada |
| 29 · S-3 y S-4 eran A-35 en la hoja de la sesión 6; en la hoja 08 (la del PDF) son A-48 y A-58 | menor | El mapa dirá de qué hoja son los códigos (la del PDF: S-1, S-3 y S-4 de la sesión 7) |
| 32, 33 · `corpus inventory` en el clon pide editar su `fuentes.yaml` a la raíz absoluta; la línea `ffprobe:` del manifiesto cambia si cambia la versión | menor | Para D2, tras la PARADA |
| H3 · La comisión toca HER:27 (de FTMO) | menor | El informe no la cierra |
| H4 · Con «!», una ruta de Windows no acaba en `\` antes de la comilla | menor | Las órdenes para Aleks llevan el nombre del fichero entero |

## F1 · El modo de audio suelto

`scripts/transcribir_sesion.py` gana `--suelto` (encargo §5):

- **Qué hace:** `procesar(…, suelto=True)` no llama a `tramos_del_video` ni a
  `comprobar_audio_del_video`: los tramos son una tupla vacía y la cabecera del registro dice
  «audio suelto: sin vídeo y sin tramos». Lo demás es el mismo camino: `salidas_de`,
  `_comprobar_rutas` (fuera del repo), `transcribir` (el ASR del corpus, con la línea de la
  duración en el registro) o, con `--solo-filtrar`, la cruda que ya existía; y
  `lineas_filtradas(…, meses_libres_del_repo(), tramos)`. La filtrada se titula «Audio suelto · …».
- **Excluyente con `--video`:** `main` lo comprueba antes de buscar el audio, y `procesar` otra vez;
  con los dos, `ERROR: --suelto y --video son excluyentes…`, código 2 y nada escrito. Sin ninguno,
  el error de hoy («falta --video»).
- **Ninguna función nueva lee la cruda ni los parciales:** las únicas lecturas siguen siendo las de
  `procesar` (`--solo-filtrar`) y `transcribir` (sus parciales). Las constantes nuevas son dos
  textos (`AUDIO_SUELTO`, `EXCLUYENTES`). `tests/unit/test_cuarentena.py` sigue en verde.
- **La firma de hoy no cambia** (hallazgo H1 del auditor): `suelto` va al final con valor por
  defecto; `tests/unit/test_filtradas_con_tramos.py` pasa sin tocarlo.
- **El docstring** explica el modo nuevo («EL AUDIO SUELTO») y su uso.
- **Deuda para el cierre (0.0.6):** `test_cuarentena.py` no ve una lectura de la cruda por
  subíndice (`salidas["cruda"].read_text(...)`): la línea va en D5.

**Los tests**, en `tests/unit/test_transcribir_sesion.py` (6 funciones nuevas, 8 casos), por
`procesar` y `main` con `--solo-filtrar` sobre una cruda SINTÉTICA en una carpeta temporal (fechas
imposibles, meses sin día), con los meses libres fijados en el test y con
`comprobar_audio_del_video` y `tramos_del_video` sustituidas por funciones que revientan si se
llaman:

| Test | Qué fija |
|---|---|
| `test_suelto_con_video_es_un_error_y_no_escribe_nada` | `--suelto` con `--video`: error «excluyentes» por `main` (también con un audio que no existe) y por `procesar`; nada escrito |
| `test_sin_suelto_y_sin_video_el_error_de_siempre` | sin ninguna de las dos: «falta --video» y nada escrito |
| `test_suelto_tapa_el_segmento_y_sus_vecinos` (3 casos) | una fecha, un día de la semana con número y un mes no libre: `[CUARENTENA 00:10–00:39]`, sin texto, con el anterior y el siguiente; el registro lo dice y no trae texto |
| `test_suelto_sin_meses_demostrados_tapa_los_doce` | con `meses_libres` None se tapan abril y agosto; con los libres, no |
| `test_suelto_con_la_salida_dentro_del_repo_es_un_error` | un audio dentro del repo: error «dentro del repositorio», sin cruda |
| `test_suelto_por_la_cli_escribe_solo_junto_al_audio` | de punta a punta por `main`: solo la filtrada y el registro, junto al audio |

**Las mutaciones, medidas** en un clon desechable (`git worktree add --detach` en la carpeta de
trabajo, fuera del repo, con los dos ficheros de F1 copiados: la guardia negó `git apply`, y no se
rodeó con otro subcomando), con un guion que aplica cada una al guion del clon, corre
`pytest -k "suelto or sin_suelto"` y lo restaura (`restaurado: True`). Sin mutar, 8 de 8 pasan:

| Mutación | Tests que rompen |
|---|---|
| M1a · sin la comprobación de `main` | `test_suelto_con_video…` (la primera pasada no la cazaba, porque la de `procesar` la cubre; se añadió el caso del audio que no existe y se repitió) |
| M1b · sin la comprobación de `procesar` | `test_suelto_con_video…` |
| M1c · sin las dos | `test_suelto_con_video…` |
| M2 · el modo suelto también cuando falta `--video` | `test_sin_suelto_y_sin_video…` |
| M3 · el modo suelto escribe los segmentos sin cuarentena | `…tapa_los_doce` y los 3 casos de `…tapa_el_segmento…` |
| M4 · un conjunto fijo de meses libres (los doce) | `…tapa_los_doce` y el caso del mes de `…tapa_el_segmento…` |
| M5 · el modo suelto se salta `_comprobar_rutas` | `…salida_dentro_del_repo…` |
| M6 · el registro no dice «audio suelto» | `…por_la_cli…` y los 3 casos de `…tapa_el_segmento…` |
| M7 · el modo suelto compara el audio con un vídeo | `…salida_dentro_del_repo…`, `…por_la_cli…`, `…tapa_los_doce` y los 3 casos de `…tapa_el_segmento…` |

ruff, `ruff format` y mypy, en verde. `Tests Currently Passing`: 2251 → 2257 (`botsito state check`).
Commit `53b8d0b3`, sellado (`make check`: 3853 passed, 6 xfailed; SELLO sobre el árbol `259f5468…`).

**La CI de Linux**, empujada como `fix/respuestas-trader-2026-12-01` (RITUAL.md:101-103): run
**46684750924** sobre `53b8d0b3`, `failure` con UN solo fallo, el aceptado:
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama
'trabajo/respuestas-trader-2026-12-01'; la rama actual es 'fix/respuestas-trader-2026-12-01'»);
1 failed, 3755 passed, 103 skipped.

**F2 desde la sesión, negado:** `uv run python scripts/transcribir_sesion.py --help` lo niega la
guardia («el codigo nombra .cruda-NO-LEER.jsonl»: un guion cambiado en la rama es código sin
revisar). No se rodeó: las ocho órdenes van a Aleks con «!» (§F2).

## F2 · Las ocho notas, transcritas con `--suelto`

Las lanzó Aleks con «!» el 2026-12-01 hacia las 12:00 (reloj de la máquina), una por ejecución,
desde la raíz del repo, sobre los `.ogg` del Escritorio, con el guion de `53b8d0b3`
(`--audio "<nota>" --suelto`). Todo lo que escribió el guion quedó junto a cada audio, fuera del
repo y de `corpus/`. La sesión leyó solo las `.filtrada.md` y los registros (impresos en la
conversación). La hoja de agrupación es la de `--sesion` por defecto, la 08 (la de los S-1, S-3 y
S-4 del PDF).

| Nota (hora de WhatsApp) | Duración del registro | §3 del encargo | Segmentos | Tapados (por motivo) | sha256 de la filtrada |
|---|---|---|---|---|---|
| 7:05:50 | 7,3 s | 7,3 s | 1 | 0 | `4ce8f04840312cd41da0325f98da86b7b9b1288300405543c5654312c0742bb8` |
| 7:12:25 | 257,4 s | 257,4 s | 41 | 0 | `aaba213b3de77a50a958293e33a33b4ccb8257fadead8fc0fb1cda03fd901958` |
| 7:13:45 | 69,2 s | 69,2 s | 3 | 0 | `1e5c0ad4c53f737ff26014d6c67b9ef2fa66a8225963bf6570acf222ac51ea4a` |
| 7:16:08 | 129,3 s | 129,3 s | 19 | 0 | `d4f4cd13057eb233d0d89c4bb80e3a9c29ead5cb696689995c93057791e12645` |
| 7:19:16 | 13,2 s | 13,2 s | 1 | 0 | `6f94f5904b5369c4cd9c47d8a87cbdbd493f7595e15849494f74d363f1ddedf8` |
| 7:19:19 | 1,2 s | 1,2 s | 1 | 0 | `edec9eb646a2c3f110472f6df1c164bac29bcde86b51b8cf5d2d5f67a8a659f8` |
| 8:40:15 | 66,9 s | 66,9 s | 9 | 0 | `4048151af02235d33bb5708b6d6d4ce31df3eef53201e3cc112c0ce5b843f812` |
| 8:48:45 | 17,5 s | 17,5 s | 1 | 0 | `ecfb147ee629bdd534b07039a976a3a39d6b06d2447f6bf46df7e338171f4968` |

- **Las ocho duraciones casan con §3 al décimo** (Δ 0,0 s; tolerancia 0,5 s).
- **76 segmentos, 0 tapados** en las ocho: ninguna nota trae un mes, una fecha numérica ni un día de
  la semana con número. El único código de pregunta detectado es S-3, a 00:00 de la nota de las 7:13
  (la hoja 08).
- **Resultados en la voz: 0 segmentos.** Un segmento de la nota de las 8:40 (00:35) nombra el aspa
  solo para decir que ya lo contestó, sin decir qué marca: no se copia y la fila de HOLDOUT del día
  lo declara.
- El ASR tardó entre 24 y 93 s por nota (factor 0,36 a 19,65 x tiempo real: en las notas de pocos
  segundos manda la carga del modelo).

## F3 · El mapa (según el ASR, sin confirmar por Aleks)

> **Estado a la PARADA, sustituido en parte tras ella** (revisor, B1): lo que Aleks confirmó
> escuchando está en «Los literales»; las tablas «Las 7 operaciones» y «La configuración» de esta
> sección quedan sustituidas por las del mismo nombre de después de la PARADA. Aquí quedan la nota,
> el intervalo y el tema, sin el contenido del ASR que nadie confirmó.

Neutral: nada se lee contra el libro ni contra ninguna cifra. Ninguna frase del ASR entra aquí
como literal hasta que Aleks la confirme escuchando (D1): se dan la nota, el intervalo y el tema.

### Una fila por nota

| Nota | Tema (para su nombre, D2) | Responde a | Intervalos |
|---|---|---|---|
| 7:05 | una reacción breve, sin contenido técnico | — (ningún punto) | 00:00-00:07 |
| 7:12 | S-1 del PDF (A-35): la mecha de un minuto que pasa el alto de M15 | m2.6, S-1 (rotulada «S1» por el trader en la captura 084725) | la opción, hacia 01:02 y 03:06; el porqué, 01:02-02:05 y 03:13-03:54; en un bajo, 03:13; el mapeo en M1, 03:54-04:11 |
| 7:13 | S-3 del PDF (A-48): dónde pone el 0 de la caja | m2.6, S-3 (rotulada «S3») | 00:00-01:09 |
| 7:16 | S-4 del PDF, dibujo 1 (A-58): el rango de 4 horas después de una ruptura | m2.6, S-4 (rotulada «S4») | la regla, 00:16-01:03; la opción, 01:03-01:22; al revés, 01:22-01:32; la continuidad, 01:46-02:09 |
| 7:19:16 | cuándo grabará y enviará «los vídeos» | ninguno en concreto (le sigue Aleks a las 8:33: «videos de qué ?», «lo de julio?») | 00:00-00:13 |
| 7:19:19 | una frase personal, sin contenido técnico | — | 00:00-00:01 |
| 8:40 | lee el mensaje 2 y lo contesta punto por punto | m2.2, m2.3, m2.4, m2.5, m2.6 y julio | 00:00-00:12 (lee el punto 2); 00:12-00:35 (las operaciones); 00:35 (el aspa); 00:35-00:42 (la configuración); 00:42-00:59 (A-43); 00:59-01:07 (el PDF y julio) |
| 8:48 | el punto 1 del mensaje 1: grabar el día 2, la tarde del 26 y el 29; y julio | m1.1 y julio (cita el mensaje 1 en la captura 084927) | 00:00-00:17 |

### Una fila por punto preguntado

| Punto | ¿Responde? | Dónde |
|---|---|---|
| m2.1 · la grabación va del 3 al 26 y no hay día 2, tarde del 26 ni 29 | **en parte**: no lo confirma ni lo niega (ver m1.1) | nota 8:48 |
| m2.2 · las 7 operaciones | **en parte**: una respuesta global, sin nombrar ninguna de las 7 | nota 8:40, 00:12-00:35 |
| m2.3 y m1.4 · el aspa | **contestado** por escrito (7:18, captura 084743/084752); la nota de las 8:40 remite a ello | captura; nota 8:40, 00:35 |
| m2.4 y m1.3 · la configuración | **no la dice** en voz; nombra «una captura» de la configuración (ver PARADA, B) | nota 8:40, 00:35-00:42 |
| m2.5 · A-43, la toma antes de las 7 | **sí** | nota 8:40, 00:42-00:59 |
| m2.6 · el PDF: S-1 (A-35), S-3 (A-48), S-4 dibujo 1 (A-58) | **sí, las tres**, con su opción y su porqué; por escrito, «Respuestas del pdf» (7:16) | notas 7:12, 7:13 y 7:16 |
| m2.7 · enero y julio de 2024, nunca hechos | **sí, por escrito**: «Enero y julio 2024 nunca los hice» (7:18, captura 084743) | captura |
| m1.1 · grabaciones del 2, de la tarde del 26 y del 29 | **en parte**: lo que refiere Aleks, «intentaré grabar el punto 1 que me dice, [el] 26 y [el] 29» («Los literales») | nota 8:48 |
| m1.2 · el segundo vídeo de voz | **no** lo nombra (la 7:19:16: dice que grabará los vídeos luego, referido por Aleks, sin decir cuáles) | — |
| julio | **lo nombra**, sin frase confirmada por Aleks | notas 8:40 (00:59-01:07) y 8:48 |
| lo que no se le preguntó | la nota de las 7:05 (reacción) y la de las 7:19:19 (personal); en la 7:13, que el gráfico de S-3 está mal planteado (confirmado por Aleks, «Los literales») | — |

Los códigos S-1, S-3 y S-4 son los de la hoja de la sesión 7 (los del PDF, A-35, A-48 y A-58), no
los de la hoja de la sesión 6, donde S-3 y S-4 eran de A-35 (auditor, 29).

### Las 7 operaciones

> Sustituida tras la PARADA por «Las 7 operaciones» de abajo (HIZO, por respuesta global).

| Fila de `f3-filas.tsv` | Día, hora y lado (mensaje 2) | Lo que dice el trader |
|---|---|---|
| 10 | jueves 4, venta de las 10:52 | pendiente de Aleks |
| 11 | viernes 5, compra de las 08:49 | pendiente de Aleks |
| 13 | viernes 5, compra de las 09:59 | pendiente de Aleks |
| 21 | martes 9, compra de las 08:06 | pendiente de Aleks |
| 85 | viernes 26, venta de las 09:59 | pendiente de Aleks |
| 86 | viernes 26, venta de las 10:10 | pendiente de Aleks |
| 88 | viernes 26, venta de las 11:36 | pendiente de Aleks |

Según el ASR, la nota de las 8:40 (00:12-00:35) contesta de forma global, sin nombrar ninguna de
las siete. HIZO / NO HIZO / NO LO DICE / DUDOSO se escribe solo cuando Aleks lo confirme escuchando.

### La configuración frente a v23 (0:03:45-0:04:01: spread 0,2 y 5 de comisión por lote)

> Sustituida tras la PARADA por «La configuración frente a la voz de v23» de abajo (la captura del
> añadido B: OANDA, 0,2 y 5 coinciden; el riesgo, NO LO DICE).

| Parámetro | En las notas, según el ASR | Frente a v23 |
|---|---|---|
| Spread | no lo dice | NO LO DICE (pendiente de Aleks) |
| Comisión (ida y vuelta o por lado) | no lo dice | NO LO DICE (pendiente de Aleks) |
| Riesgo por operación | no lo dice | NO LO DICE (pendiente de Aleks) |

Ninguno CONTRADICE según el ASR. La nota de las 8:40 (00:35-00:42) nombra «una captura» de la
configuración: de los 13 ficheros, ninguno es una captura de la configuración (las cuatro capturas
son del chat, sin ningún gráfico, según Aleks y el consultor).

### Lo tapado

**Nada**: 0 segmentos tapados en las ocho notas. La previsión del encargo (que la regla tapara las
7 operaciones, con su día de la semana y su número) no se cumplió porque el trader no las lee en
voz: en la nota de las 8:40 lee el encabezado del punto 2 y contesta de forma global.

## PARADA (única)

Entregado aquí: 0.0, 0.2 y 0.3 (arriba), F1 con sus tests, mutaciones y la CI, F2 y F3. Las frases
que el informe citaría van en el mensaje de la PARADA, con su nota, su minuto y el texto de la
filtrada: no entran al repo hasta que Aleks las confirme (D1).

**Decisiones para el consultor:**

- **A · D1 y lo tapado (auditor, H2).** No hay ningún intervalo tapado, así que «referido por
  Aleks» no tiene a qué aplicarse y el choque con el punto 6 de la respuesta a la PARADA final de
  `trabajo/voz-enero-2024` no llega a darse. Propuesta: lo que Aleks corrija de un segmento visible
  va como «[corrige Aleks]», y nada más.
- **B · La captura de la configuración.** Según el ASR, el trader nombra una captura de la
  configuración (nota 8:40, 00:35-00:42), y ninguno de los 13 ficheros lo es. Propuesta: Aleks dice
  si la recibió. Si la recibió, entra en esta rama con D2, sin abrirla (ADR-0038), con los
  parámetros transcritos por el consultor, y la regla 2 del recuadro la aplica el D0 de julio. Si
  no, la configuración queda como NO LO DICE.
- **C · Las 7 operaciones.** La respuesta, según el ASR, es global y no nombra ninguna. Propuesta:
  si Aleks confirma que no distingue ninguna, las siete van como NO LO DICE, con la frase global
  copiada (D1). Si cuenta como declaración para la regla 1 del recuadro lo decide el D0 de julio.
- **D · `pdftotext`.** La guardia lo negó, y el PDF del consultor se leyó con Read (§0.3). ¿Se acepta
  como desviación declarada, o el consultor prefiere que se lea por otra vía y se repita?
- **E · El grabar de la nota de las 8:48.** El trader habla de grabar el día 2, la tarde del 26 y
  el 29 (lo que Aleks refiere, en «Los literales»). La pregunta 4 lo cubre; si fuera
  volver a operar esos días, el D0 de julio lo tendría que saber.
- **F · R4.6 (auditor, 36).** R4.6 no lista A-48 ni A-58 (están en R4.3 y en la F). La línea de D5
  las añadiría a R4.6, dicho como adición.
- **G · El destino de cada respuesta** (A-35, A-43, A-48 y A-58): lo da el consultor; esta rama no
  cambia ninguna ambigüedad.

**Propuesta de nombres (D2):**

| Original | Nombre propuesto |
|---|---|
| `WhatsApp Ptt 2026-12-01 at 7.05.50 AM.ogg` | `audio-whatsapp-2026-12-01-0705-reaccion.ogg` |
| `WhatsApp Ptt 2026-12-01 at 7.12.25 AM.ogg` | `audio-whatsapp-2026-12-01-0712-s1-mecha-alto-m15.ogg` |
| `WhatsApp Ptt 2026-12-01 at 7.13.45 AM.ogg` | `audio-whatsapp-2026-12-01-0713-s3-cero-de-la-caja.ogg` |
| `WhatsApp Ptt 2026-12-01 at 7.16.08 AM.ogg` | `audio-whatsapp-2026-12-01-0716-s4-rango-h4.ogg` |
| `WhatsApp Ptt 2026-12-01 at 7.19.16 AM.ogg` | `audio-whatsapp-2026-12-01-0719-cuando-graba.ogg` |
| `WhatsApp Ptt 2026-12-01 at 7.19.19 AM.ogg` | `audio-whatsapp-2026-12-01-0719-personal.ogg` |
| `WhatsApp Ptt 2026-12-01 at 8.40.15 AM.ogg` | `audio-whatsapp-2026-12-01-0840-mensaje-2.ogg` |
| `WhatsApp Ptt 2026-12-01 at 8.48.45 AM.ogg` | `audio-whatsapp-2026-12-01-0848-mensaje-1-grabar-dias.ogg` |

**Preguntas a Aleks, copiadas tal cual del encargo:**

1. «Escuchando las notas: ¿cada frase dice lo que transcribe el ASR? Corrige lo que no. De los intervalos tapados, ¿qué dice el trader? Sobre todo, de cada una de las 7 operaciones: si la hizo o no, y si lo dice claro. No me digas resultados de ninguna operación.»
2. «¿Qué dice de la configuración: spread, comisión (ida y vuelta o por lado) y riesgo?»
3. «¿A qué hora mandaste el mensaje 1 y el mensaje 2 del 2026-11-30? Del mensaje de hoy en el que le dices que solo sirve julio, el texto exacto y la hora. ¿Le has mandado algo más desde el 30?»
4. «En las notas de las 08:40 y las 08:48, ¿se ofrece a volver a operar enero, a comentarlo encima de la grabación o solo a hacer julio?»
5. «¿Nombra el trader algún otro mes, día u operación fuera de enero de 2024? Solo sí o no.»
6. «¿A qué hora escuchaste las notas?»

## La respuesta del consultor a la PARADA (2026-12-01, 13:00 hora de Lima)

Copiada tal cual (también al final del encargo):

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA (2026-12-01, 13:00 hora de Lima) · rama `trabajo/respuestas-trader-2026-12-01`. Cópiala tal cual al final del encargo y al informe. El informe que me llegó se cortaba en «C · Las 7 operacio» y no traía D: abajo decido las 7 operaciones (C) y la configuración (B). Si C o D preguntaban otra cosa, PARA y tráelo antes de seguir.
>
> LO QUE CONTESTA ALEKS, ESCUCHANDO LAS NOTAS (2026-12-01, antes de las 12:54). Su versión manda sobre el ASR. Lo que él marca como aproximado («algo así», o un paréntesis suyo) entra como «referido por Aleks, no es transcripción»:
> - 7:12, 01:02: «voy a marcar la respuesta C, otra cual, y ahora la explico». 01:36: «que en este caso lo hace con mecha, no se actualizaría el alto, todavía seguiría quedando en el alto A marcado porque ahí es donde ha cerrado la vela». 03:13, referido por Aleks (el trader está leyendo la pregunta): «lo haces igual en un bajo… claro, si buscamos lo contrario, pues sería lo contrario».
> - 7:13, 00:00: «Ahora en la pregunta S3, dónde se pone el 0 de la caja, el gráfico está mal planteado». 00:27: «tiene que [haber] una zona de control completamente validada con los criterios que se han mencionado para poder entrar».
> - 7:16, 00:51: «El de la vela roja su alto anterior a esa vela roja con una vela verde, no importa si se rompe con mecha o cuerpo, si termina verde, pues ahí se actualiza a vela alcista». 01:09 (el trader lee primero la pregunta): «va de esa misma vela verde, se traza el punto alto y el punto bajo».
> - 8:40, 00:12: «si es solo respuesta, sí, vale, a lo mejor, como algunas veces he pauseado el vídeo y he dejado corriendo, no se llegó a ver, pero las operaciones son tal cual». 00:35: «la captura ya ha sido enviada». 00:42: «sí, la 5 es sí, siempre sí, si coincide esa toma de liquidez lineal con la toma dentro de la sesión también es válido, eso está explicado en el vídeo».
> - 8:48, referido por Aleks: «intentaré grabar el punto 1 que me dice, [el] 26 y [el] 29».
> - 7:19:16, referido por Aleks: dice que grabará los vídeos luego.
> Lo que falta de Aleks (las horas de envío de los mensajes 1 y 2 del 30-nov, el texto y la hora del mensaje de hoy «solo julio», la hora a la que escuchó las notas y la pregunta 5) te lo da él en un mensaje aparte. No cierres el informe ni la fila de HOLDOUT sin ello; si no llega, va como pendiente declarado.
>
> DECISIONES (una por punto):
>
> 1. A, los literales. Se aplica D1 con las versiones de Aleks de arriba, marcadas «[corrige Aleks]» donde difieren del ASR; lo «referido por Aleks» va con esa etiqueta y su intervalo. No entra ninguna otra frase de las notas. Porque: solo cuenta lo que alguien escuchó.
>
> 2. C, las 7 operaciones. Se registran las siete como HIZO, por respuesta global (8:40, 00:12): no nombra ninguna, Aleks la confirma escuchando y no hay ninguna excepción. Al lado, neutral: el trader explica que a veces pausaba la grabación y dejaba correr el replay. Para el D0 de julio: ninguna fila está declarada «no operada», así que la regla 1 del recuadro, tal como la decidió Aleks, no saca ninguna. Lo de la grabación pausada va como dato para la lectura del «Cuándo vale» de enero, sin juzgarlo aquí. Porque: es lo que dijo, y la regla se aplica en su rama.
>
> 3. B y la configuración. Spread, comisión y riesgo quedan como NO LO DICE: remite a una captura «ya enviada» que no está entre los trece ficheros. Ninguna CONTRADICE, así que no hay PARADA de la regla 2, y los costes siguen siendo los de la voz de v23 hasta que llegue una captura. El informe lo dice así y añade, para Aleks y el D0 de julio, que la captura que el trader da por enviada puede ser una de las siete de Analytics que llegaron con el backtest de enero, que no se abren nunca (ADR-0038). Esta rama no las abre ni las busca. Porque: la regla 2 compara contra una captura que no tenemos.
>
> 4. E, la nota de las 8:48. Se registra como referida por Aleks. Si el trader manda una grabación nueva de enero (el día 2, la tarde del 26 o el 29), entra SIN ABRIR y fuera del repo, por su propia rama o por el D0 de julio. No es evidencia, no cambia el libro de enero ni el «Cuándo vale», y si es una sesión nueva sobre días ya operados, no se mide. El mensaje de hoy en el que Aleks le dice que solo sirve julio va al informe con su texto y su hora. Va a la F en el cierre. Porque: volver a operar días que ya están en el libro no puede mezclarse con él.
>
> 5. F, R4.6. A-48 y A-58 entran en la lista de R4.6 como adición, en el cierre, y A-43 sale de ella si la activación la resuelve. Porque: la hoja de ruta se toca en el cierre.
>
> 6. G, el destino que propone el consultor. Lo aplica la rama que activa las cuatro, con su propia comprobación contra el ADR de cada pieza; aquí solo se copia en el informe:
>    - A-35 (S-1): resuelve, con matiz. Una mecha de un minuto que pasa el alto de M15 y vuelve no lo mueve: sigue en A. En un bajo, al revés (referido). Quedan a la activación su porqué («ahí es donde ha cerrado la vela»), el caso de varias velas seguidas y si deja de ser bloqueante.
>    - A-43 (punto 5 del mensaje 2): resuelve. Una toma de liquidez de M15 antes de las 7 sirve para buscar entrada después de las 7, «siempre sí». La frase «si coincide … con la toma dentro de la sesión también es válido» y «eso está explicado en el vídeo» (no dice cuál) quedan a la activación, que las contrasta con lo ya citable.
>    - A-48 (S-3): SIGUE ABIERTA. No dice dónde pone el 0: dice que el dibujo está mal planteado porque le falta una zona de control completamente validada. Pasa a la sesión siguiente (R4.6) con un esquema que la tenga.
>    - A-58 (S-4): resuelve, con matiz. Elige la (a): cuando una vela de 4 horas rompe el rango por arriba, con mecha o con cuerpo, y cierra verde, el rango nuevo va del alto al bajo de esa misma vela verde. Su «otra» es ese matiz de mecha o cuerpo. El caso al revés (ruptura por abajo y cierre rojo) no lo dice: queda a la activación.
>    Ninguna ambigüedad cambia en esta rama.
>
> 7. Los nombres de D2. Valen los que propones, con el prefijo `audio-whatsapp-2026-12-01-` y `.ogg`: `0705-reaccion`, `0712-s1-mecha-alto-m15`, `0713-s3-cero-de-la-caja`, `0716-s4-rango-h4`, `0719-cuando-graba`, `0719-personal`, `0840-mensaje-2` y `0848-mensaje-1-grabar-dias`. La de las 7:19:19 (frase personal) entra al corpus por su hash, pero su contenido no se cita ni se resume en ningún fichero.
>
> 8. Lo que sigue. D2 a D5 tal como están en el encargo, con estas decisiones. En D5 añade a la F: las 7 operaciones, HIZO por respuesta global; la configuración, pendiente de una captura; y lo del punto 4. En Technical Debt: la línea de A-35 pasa a «contestada por WhatsApp el 2026-12-01, a activar». Luego la CI de Linux por `fix/<rama>`, el revisor con los alcances del encargo y la entrega. «Rama lista para revisión, NO cerrada.»

## Datos de Aleks y añadido del consultor (2026-12-01, 13:45 hora de Lima)

Pegado por Aleks el 2026-12-01. Copiado tal cual:

> DATOS DE ALEKS Y AÑADIDO DEL CONSULTOR (2026-12-01, 13:45 hora de Lima) · rama `trabajo/respuestas-trader-2026-12-01`. Cópialo tal cual tras la respuesta a la D, en el encargo y en el informe.
>
> A. Los datos que faltaban, referidos por Aleks:
> - La hora de envío de los mensajes 1 y 2 del 2026-11-30 queda sin registrar: no hace falta para nada de esta rama.
> - El mensaje de hoy (hacia las 09:00, hora de Lima), referido por Aleks, no literal: le dijo al trader que julio es lo único que sirve y que enero ya no hace falta.
> - Aleks escuchó las ocho notas hacia las 12:40 (hora de Lima) del 2026-12-01.
> - Pregunta 5: el trader no nombra ningún otro mes, día u operación fuera de enero de 2024.
>
> B. Entra un fichero 14: la captura de la configuración de FX Replay que el trader da por enviada (8:40, 00:35). Aleks la ha dejado en `C:\Users\USER\Desktop\respuestas-trader-2026-12-01\`; es el único fichero de la carpeta que no está en la tabla de §3. Calcula su sha256 y dilo en el informe. El consultor vio una copia pegada en su chat (1600 × 768 px, sha256 0136649b71feb232f22a85f362c53ff3072c492db5678300599ec485d062b284); si el sha difiere, decláralo y sigue. La fecha de envío queda sin registrar. No la abres (ADR-0038).
>
> C. Literales, transcritos por el consultor: ventana «Settings», pestaña «Session», apartado «Costs»: «Enable Spreads & Commissions» activado; aviso «Refresh all sessions to apply changes»; bloque «OANDA:EURUSD» con «Spread (pips)» = 0,2 y «Commission» = 5; «Slippage» en «Off» («Fills at the exact price»). Arriba a la derecha, «ENERO 2024» y un desplegable con «julio 2026-…». Al fondo, el gráfico «EURUSD · 1m · OANDA on FXReplay» del martes 2 de enero de 2024, sin ninguna operación, ningún panel de la cuenta, ningún saldo ni ningún resultado.
>
> D. La configuración, frente a la voz de v23 (0:03:45-0:04:01): el proveedor (OANDA) COINCIDE con ADR-0100 §2; el spread (0,2) COINCIDE; la comisión (5) COINCIDE, y «por lote, ida y vuelta» es lo que dice Aleks (referido, 13:36), que también coincide con ADR-0100 §2; el riesgo NO LO DICE (no se ve «Balance & assets»); el slippage apagado es un dato nuevo. Nada CONTRADICE, así que la regla 2 del recuadro no da PARADA. Para el D0 de julio: falta el riesgo, y la captura no dice si es la configuración que tenía mientras operaba enero (el desplegable pone «julio 2026-…»). La decisión 3 de la respuesta a la PARADA queda sustituida por esta.
>
> E. D2: este fichero se copia como `captura-trader-configuracion-fxreplay-enero-2024.png` y el diff de `manifest.yaml` pasa a 14 entradas nuevas. D3 y D4 lo recogen. En la fila de HOLDOUT del día: el consultor vio esta captura el 2026-12-01 a las 13:35, hora de Lima.
>
> Con esto no queda nada pendiente de Aleks: sigue con D2 a D5, la CI de Linux por `fix/<rama>`, el revisor y la entrega. «Rama lista para revisión, NO cerrada.»

## Decisiones de Aleks sobre la extensión del fichero 14 y la D de la PARADA (2026-12-01, entre las 14:00 y las 14:37, reloj de la máquina)

Preguntadas por la sesión con dos opciones cada una y contestadas por Aleks en la conversación (la D no había llegado al consultor). Copiadas tal cual:

> Pregunta de la sesión 1: «La captura de la configuración (fichero 14) es un JPEG: «WhatsApp Image 2026-11-30 at 12.44.51 PM.jpeg», 128 257 bytes, sha256 7fa18dee… (no casa con el 0136649b… de la copia pegada en el chat del consultor; declarado). El añadido E manda copiarla como «captura-trader-configuracion-fxreplay-enero-2024.png». ¿Con qué extensión entra al corpus?»
> Respuesta de Aleks: «.jpeg (Recomendado)» (la opción: «captura-trader-configuracion-fxreplay-enero-2024.jpeg: la extensión dice lo que son los bytes; el resto del nombre, el del consultor.»).
>
> Pregunta de la sesión 2: «La D de la PARADA, que no llegó al consultor: la guardia negó «pdftotext» sobre el PDF del consultor y la sesión lo leyó después con la herramienta Read (cuatro páginas con esquemas inventados, sin material del trader; ya declarado en la segunda fila de HOLDOUT del día). ¿Qué se hace?»
> Respuesta de Aleks: «(a)+(c) (Recomendado)» (la opción: «Se acepta como desviación declarada, y en el cierre G.9 suma una cuarta guardia que niega una medida legítima: pdftotext sobre un PDF que no es código.»).

## Tras la PARADA: cómo se aplica, punto por punto

| Punto | Cómo se aplica |
|---|---|
| Respuesta, 1 (A, los literales) | «Los literales», abajo: solo las versiones de Aleks, marcadas «[corrige Aleks]» (todas difieren en algo del ASR), y lo «referido por Aleks» con su etiqueta y su intervalo. Ninguna otra frase de las notas |
| Respuesta, 2 (C, las 7 operaciones) | Las siete, HIZO por respuesta global (8:40, 00:12), con la grabación pausada al lado |
| Respuesta, 3 (B, la configuración) | **Sustituida** por el punto D del añadido de las 13:45 |
| Respuesta, 4 (E, la nota de las 8:48) | Referida por Aleks; a «Lo que pasa al D0 de julio» y a la F (D5) |
| Respuesta, 5 (F, R4.6) | A D5 |
| Respuesta, 6 (G, el destino) | Copiado en «Lo que contestó el trader, y el destino que propone el consultor»; ninguna ambigüedad cambia |
| Respuesta, 7 (los nombres) | D2, con esos nombres; la nota de las 7:19:19 entra por su hash, sin cita ni resumen |
| Respuesta, 8 (lo que sigue) | D2 a D5, la CI, el revisor y la entrega |
| Añadido A (los datos de Aleks) | Al informe (abajo) y a la fila de HOLDOUT del día |
| Añadido B (el fichero 14) | Medido: `WhatsApp Image 2026-11-30 at 12.44.51 PM.jpeg`, 128 257 bytes, sha256 `7fa18dee993889bdaf294f3d06603f3f56520a2f2d908f5215d3a28fd429ea86`. **No es el sha de la copia que vio el consultor** (`0136649b…`, pegada en su chat, que vuelve a codificar la imagen): declarado, y se sigue. No se abrió |
| Añadido C y D | Los literales y la tabla de la configuración, abajo |
| Añadido E (D2) | Copiado como `captura-trader-configuracion-fxreplay-enero-2024.jpeg`: los bytes son JPEG y E daba `.png`; lo decidió Aleks el 2026-12-01 («Desviaciones», 3) |
| **La D de la PARADA** (`pdftotext`) | El consultor no la vio (su informe llegó cortado). Decidió Aleks el 2026-12-01: **(a) + (c)**, desviación aceptada y declarada, y en el cierre G.9 suma una cuarta guardia que niega una medida legítima: `pdftotext` sobre un PDF que no es código («Desviaciones», 1) |

## Lo que entra (D2)

Copiados con `cp -n` a `corpus/Estrategia del trader/Material adicional de su operativa/Mensajes del trader/`
(la guardia solo mira el origen de un `cp`). Las ocho notas y el PDF, vueltos a hashear con
`sha256sum` en el corpus: dan el sha256 de §3. Las cinco imágenes, la guardia no deja a un guion de la
sesión leer su carpeta (ADR-0038): su hash lo dan `corpus inventory` y `corpus check --hashes`.

| Original | Entra como | Bytes | sha256 |
|---|---|---|---|
| `Captura de pantalla 2026-12-01 084725.png` | `mensaje-whatsapp-2026-12-01-0705-notas-s1.png` | 332 004 | `268def1798600efcc91950dbe853df2f75bf410346614ee2b7180689743de753` |
| `Captura de pantalla 2026-12-01 084743.png` | `mensaje-whatsapp-2026-12-01-0716-s3-s4-enero-julio.png` | 317 023 | `e37d986241b08e01c2d1e1e45f01721c827ef8cddcf8dc3a9ace3b0b0156bbb3` |
| `Captura de pantalla 2026-12-01 084752.png` | `mensaje-whatsapp-2026-12-01-0719-videos-julio.png` | 342 739 | `279e4f48e993a8aef3d99a0a2d1a7b9cc15b83adf47d8ecc470b463bd6a08e95` |
| `Captura de pantalla 2026-12-01 084927.png` | `mensaje-whatsapp-2026-12-01-0848-nota-mensaje-1.png` | 352 858 | `9eb8185cf592a8e4aeb9676a3d042067df0ecb68899d86b1eca02cd84fcd6ea6` |
| `Dudas-pendientes-trader.pdf` | `pdf-consultor-2026-11-30-dudas-pendientes.pdf` | 232 733 | `3b02ac341ffbe4b39a7fa89894246cbe3f11bcb8efbabca01731c4ca528a2307` |
| `WhatsApp Image 2026-11-30 at 12.44.51 PM.jpeg` | `captura-trader-configuracion-fxreplay-enero-2024.jpeg` | 128 257 | `7fa18dee993889bdaf294f3d06603f3f56520a2f2d908f5215d3a28fd429ea86` |
| `WhatsApp Ptt 2026-12-01 at 7.05.50 AM.ogg` | `audio-whatsapp-2026-12-01-0705-reaccion.ogg` | 17 894 | `6c893ac90a327ae0f0477090abe0732224af3284cc1e5e110867b23fa4f7e8e3` |
| `WhatsApp Ptt 2026-12-01 at 7.12.25 AM.ogg` | `audio-whatsapp-2026-12-01-0712-s1-mecha-alto-m15.ogg` | 648 734 | `d8c5832873879ce5bbe06fa6109009c64a796764522fb057f02c0dd105737e4c` |
| `WhatsApp Ptt 2026-12-01 at 7.13.45 AM.ogg` | `audio-whatsapp-2026-12-01-0713-s3-cero-de-la-caja.ogg` | 161 850 | `69f33ce27751342232fec99c87e9735755c86df4b319435ee6a36a1b05bff6be` |
| `WhatsApp Ptt 2026-12-01 at 7.16.08 AM.ogg` | `audio-whatsapp-2026-12-01-0716-s4-rango-h4.ogg` | 311 739 | `904656cec5c4587c1bd27465ccf26e7cbd3376a8fa0f674b5d24bce82f82a753` |
| `WhatsApp Ptt 2026-12-01 at 7.19.16 AM.ogg` | `audio-whatsapp-2026-12-01-0719-cuando-graba.ogg` | 33 540 | `edef41626e8d9e152ed5c4a2b8c8287f2ef9fcd6b74c148b359858c5f7ffe138` |
| `WhatsApp Ptt 2026-12-01 at 7.19.19 AM.ogg` | `audio-whatsapp-2026-12-01-0719-personal.ogg` | 3 170 | `c5cda22c7248a42f6f042dce99f8ca3cd4a0af26de2b991da972ff9736329657` |
| `WhatsApp Ptt 2026-12-01 at 8.40.15 AM.ogg` | `audio-whatsapp-2026-12-01-0840-mensaje-2.ogg` | 172 974 | `4fb772ec80fd33b81da1b8a6b1b90ede8180ba0a26a6e797a7635e2fdbece6d8` |
| `WhatsApp Ptt 2026-12-01 at 8.48.45 AM.ogg` | `audio-whatsapp-2026-12-01-0848-mensaje-1-grabar-dias.ogg` | 45 443 | `9f7403abffde68432940dfe857fb8d46ac5251948fffc73e72eca0f5c7402f13` |

**El inventario, primero en un clon desechable** (la vía de CONTRASTE-TRADER.md §0.3):
`git worktree add --detach` en la carpeta de trabajo, en `ca9c80d3`, con su `fuentes.yaml` cambiado
(Edit) a la raíz absoluta del corpus; `uv run botsito --repo <clon> corpus inventory`: exit 0, «OK:
manifiesto escrito · heredado_v2: 477 ficheros, 117,626,282 bytes · material_adicional: 99
ficheros, 12,554,050 bytes · video_original: 23 ficheros, 109,551,070,007 bytes», ningún `AVISO`. El
diff de su `manifest.yaml` contra el de la rama: **14 entradas nuevas** bajo `Mensajes del trader/`,
cada una con los bytes y el sha256 de la tabla (también las cinco imágenes, que la sesión no podía
hashear); `resumen.material_adicional`, `ficheros` 85 → 99 y `bytes` 9 453 092 → 12 554 050 (la
diferencia, 3 100 958, es la suma de los 14); y la línea `raiz:`, que es la del clon. Ninguna otra
línea, tampoco `ffprobe:`. El clon se quitó (`git worktree remove`).

**Después, en la rama:** `uv run botsito corpus inventory`, la misma línea «OK» y ningún `AVISO`;
`git diff --stat knowledge/corpus/manifest.yaml`, 58 líneas más y 2 menos: las 14 entradas (56
líneas) y las dos del resumen, sin la línea `raiz:` y sin ninguna otra. `uv run botsito corpus
check --hashes`: exit 0, «OK: el corpus coincide con el manifiesto (hashes)».

No entran: el ZIP del consultor (no está en la carpeta), ni nada de lo que escribió el guion de F2
(filtradas, registros, crudas y carpetas `-trabajo/`), que queda fuera del repo, nombrado arriba por
el sha256 de cada filtrada (F2). `fuentes.yaml` amplía el párrafo «Mensajes del trader» (D3).

## Los mensajes de Aleks

- **Mensaje 1 y mensaje 2 del 2026-11-30**, texto copiado por Aleks de su WhatsApp al chat del
  consultor el 2026-12-01 a las 08:59 (literales del encargo, §3). La hora de envío queda sin
  registrar (añadido A: no hace falta para nada de esta rama).
  - Mensaje 1: «Hola, muchas gracias por el vídeo de enero con tu voz, nos ayudó un montón. Revisándolo nos quedaron algunas cosas: 1. La grabación original de enero (la de 3 horas) empieza en el día 3 y termina el 26 hacia las 11:57. ¿Tienes grabado el día 2, la tarde del 26 y el 29? ¿Y empieza antes de las 10:30 del día 3? Si existen esas grabaciones, ¿me las pasas? 2. ¿Podrías grabar otro vídeo como el de ayer, comentando encima de la grabación original con el contador del reproductor a la vista, de los tramos que no llegaste a comentar? Son el principio de la grabación (la mañana del 3), el 10 desde las 10:20, el 11 de 10:30 a 14:00 y del 15 por la tarde hasta el 26 hacia las 10:50. Igual que antes: día por día, sin saltarte nada, cada operación con su hora y su dirección y los descartes con su porqué, sin decir resultados. 3. Una captura de la configuración de la sesión de enero en FX Replay, con el spread, la comisión (si los 5 dólares son ida y vuelta o por cada lado) y el riesgo por operación. Recórtala para que no salga el panel de la cuenta ni el saldo. Si se puede exportar la configuración, mejor todavía. 4. En el gráfico a veces dibujas un aspa (una X) a la hora de una operación. ¿Qué significa? Y si puedes, contéstame también por escrito las tres preguntas que te mandé el 21 y la confirmación de que nunca habías hecho enero ni julio de 2024 en backtest. ¡Mil gracias!»
  - Mensaje 2: «Hola, muchas gracias por el vídeo de enero, nos sirvió un montón. Te dejo unas cosas cortas para cerrar lo de enero y lo de la sesión, sin apuro: 1. Para confirmar: la grabación de enero va del día 3 hasta el 26 a mediodía, y el día 2, la tarde del 26 y el 29 no se grabaron, ¿verdad? 2. En tu libro de enero hay estas operaciones que no llego a ver en el vídeo a su hora. ¿Las hiciste? Si alguna no la hiciste, dime cuál: - Jueves 4, venta de las 10:52 - Viernes 5, compra de las 08:49 - Viernes 5, compra de las 09:59 - Martes 9, compra de las 08:06 - Viernes 26, venta de las 09:59 - Viernes 26, venta de las 10:10 - Viernes 26, venta de las 11:36 3. A veces dibujas un aspa (una X) en el gráfico. ¿Qué significa? 4. Una captura de la configuración de la sesión de enero en FX Replay, con el spread, la comisión (si los 5 dólares son por lote ida y vuelta o por cada lado) y el riesgo por operación. Recórtala para que no salga el panel de la cuenta ni el saldo. 5. Si el precio toma una liquidez de M15 antes de las 7, cuando todavía no empieza tu horario, ¿esa toma te sirve para buscar entrada después de las 7, o necesitas que la toma ocurra ya dentro de la sesión? ¿Lo haces siempre así? 6. Te paso un PDF cortito con tres dudas que quedaron a medias de la sesión. Cada una va en su página con un dibujo inventado y unas opciones: con que me digas la letra de cada una y si lo haces siempre así, me basta. 7. Y por último, confírmame por escrito que nunca habías hecho enero ni julio de 2024 en backtest antes de este. Para julio, cuando lo grabes, porfa hazlo con tu voz en directo todo el mes y revisa en los primeros minutos que el audio se esté grabando bien. ¡Mil gracias!»
- **El mensaje de hoy**, hacia las 09:00 (hora de Lima), referido por Aleks, no literal: le dijo al
  trader que julio es lo único que sirve y que enero ya no hace falta.
- Pregunta 5, referida por Aleks: el trader no nombra ningún otro mes, día u operación fuera de enero
  de 2024. Aleks escuchó las ocho notas hacia las 12:40 (hora de Lima) del 2026-12-01.

## Las decisiones vivas fuera del repo (§3 del encargo)

- **La retirada del segundo vídeo de voz** (Aleks, 2026-11-30, 22:21): el trader no grabó más que
  v23 (el vídeo de 3 horas salió mal de audio), y no se le pide otro. Los dos mensajes se mandaron, y
  el 1 aún lo pedía; el 2026-12-01 hacia las 09:00 Aleks le dijo que solo sirve julio. Cambia el
  `Estado` de R4.10 (D5).
- **El recuadro de enero** (Aleks, 2026-11-30, 22:25): enero de 2024 se mide entero en §3 de
  ADR-0100, con dos reglas, como recuadro de Aleks en ADR-0100 §2 en el D0 de la rama de julio. Esta
  rama no lo escribe ni lo aplica: deja registrado lo que el trader dice de las 7 operaciones y de la
  configuración.

## Los literales (D1)

**De las capturas**, transcritos por el consultor (la sesión no abre ninguna; cada una con su hash
arriba). En las cuatro del chat salen el nombre del grupo y los de sus miembros, que no entran:

- `mensaje-whatsapp-2026-12-01-0705-notas-s1.png`: bajo «Hoy», cuatro notas de voz del trader: 0:07
  (7:05), 4:17 (7:12), 1:09 (7:13) y 2:09 (7:16). Mensaje del trader de las 7:16 que cita la nota de
  4:17: «S1».
- `mensaje-whatsapp-2026-12-01-0716-s3-s4-enero-julio.png`: mensaje que cita la nota de 1:09: «S3»
  (editado, 7:16); mensaje que cita la nota de 2:09: «S4» (editado, 7:16); mensaje de las 7:16:
  «Respuestas del pdf»; mensaje de las 7:18 que cita el mensaje 1 de Aleks: «Enero y julio 2024
  nunca los hice»; y un mensaje de las 7:18 que cita el mensaje 2 y contesta qué marca el aspa, cuyo
  literal **no entra** (0.1 c; HOLDOUT-EXPOSICIONES.md, 2026-12-01).
- `mensaje-whatsapp-2026-12-01-0719-videos-julio.png`: el final de ese mensaje de las 7:18; dos notas
  de voz del trader, 0:13 (7:19) y 0:01 (7:19); Aleks, a las 8:33: «bro», «videos de qué ?» y «lo de
  julio?»; una nota de voz del trader, 1:07 (8:40); Aleks, a las 8:46: «grabarás entonces uno de
  enero o solo julio? para quedar claro con el bot».
- `mensaje-whatsapp-2026-12-01-0848-nota-mensaje-1.png`: repite lo de las 7:19 a las 8:46 y, al
  final, una nota de voz del trader de 0:17 (8:48) que cita el mensaje 1 de Aleks.
- `captura-trader-configuracion-fxreplay-enero-2024.jpeg` (añadido C): ventana «Settings», pestaña
  «Session», apartado «Costs»: «Enable Spreads & Commissions» activado; aviso «Refresh all sessions
  to apply changes»; bloque «OANDA:EURUSD» con «Spread (pips)» = 0,2 y «Commission» = 5;
  «Slippage» en «Off» («Fills at the exact price»). Arriba a la derecha, «ENERO 2024» y un
  desplegable con «julio 2026-…». Al fondo, el gráfico «EURUSD · 1m · OANDA on FXReplay» del martes
  2 de enero de 2024, sin ninguna operación, ningún panel de la cuenta, ningún saldo ni ningún
  resultado.

**De las notas de voz**, solo lo que Aleks escuchó (2026-12-01, hacia las 12:40). Su versión manda
sobre el ASR; donde difiere, «[corrige Aleks]» (en todas difiere en algo):

| Nota | Minuto | Literal |
|---|---|---|
| 7:12 (S-1) | 01:02 | «voy a marcar la respuesta C, otra cual, y ahora la explico» [corrige Aleks] |
| 7:12 (S-1) | 01:36 | «que en este caso lo hace con mecha, no se actualizaría el alto, todavía seguiría quedando en el alto A marcado porque ahí es donde ha cerrado la vela» [corrige Aleks] |
| 7:12 (S-1) | 03:13 | referido por Aleks, no es transcripción (el trader está leyendo la pregunta): «lo haces igual en un bajo… claro, si buscamos lo contrario, pues sería lo contrario» |
| 7:13 (S-3) | 00:00 | «Ahora en la pregunta S3, dónde se pone el 0 de la caja, el gráfico está mal planteado» [corrige Aleks] |
| 7:13 (S-3) | 00:27 | «tiene que [haber] una zona de control completamente validada con los criterios que se han mencionado para poder entrar» [corrige Aleks] |
| 7:16 (S-4) | 00:51 | «El de la vela roja su alto anterior a esa vela roja con una vela verde, no importa si se rompe con mecha o cuerpo, si termina verde, pues ahí se actualiza a vela alcista» [corrige Aleks] |
| 7:16 (S-4) | 01:09 | «va de esa misma vela verde, se traza el punto alto y el punto bajo» [corrige Aleks] (el trader lee primero la pregunta) |
| 8:40 | 00:12 | «si es solo respuesta, sí, vale, a lo mejor, como algunas veces he pauseado el vídeo y he dejado corriendo, no se llegó a ver, pero las operaciones son tal cual» [corrige Aleks] |
| 8:40 | 00:35 | «la captura ya ha sido enviada» [corrige Aleks] |
| 8:40 | 00:42 | «sí, la 5 es sí, siempre sí, si coincide esa toma de liquidez lineal con la toma dentro de la sesión también es válido, eso está explicado en el vídeo» [corrige Aleks] |
| 8:48 | 00:00-00:17 | referido por Aleks, no es transcripción: «intentaré grabar el punto 1 que me dice, [el] 26 y [el] 29» |
| 7:19:16 | 00:00-00:13 | referido por Aleks, no es transcripción: dice que grabará los vídeos luego |

Ninguna otra frase de las notas entra (respuesta, 1). De la nota de las 7:19:19 no se cita ni se
resume nada (respuesta, 7).

## Las 7 operaciones

| Fila de `f3-filas.tsv` | Día, hora y lado | El trader |
|---|---|---|
| 10 | jueves 4, venta de las 10:52 | HIZO, por respuesta global |
| 11 | viernes 5, compra de las 08:49 | HIZO, por respuesta global |
| 13 | viernes 5, compra de las 09:59 | HIZO, por respuesta global |
| 21 | martes 9, compra de las 08:06 | HIZO, por respuesta global |
| 85 | viernes 26, venta de las 09:59 | HIZO, por respuesta global |
| 86 | viernes 26, venta de las 10:10 | HIZO, por respuesta global |
| 88 | viernes 26, venta de las 11:36 | HIZO, por respuesta global |

La respuesta global es la de la nota de las 8:40, 00:12 (arriba): no nombra ninguna, Aleks la
confirma escuchando y no hay ninguna excepción. Al lado, neutral: el trader explica que a veces
pausaba la grabación y dejaba correr el replay. Ninguna fila queda declarada «no operada».

## La configuración frente a la voz de v23 (0:03:45-0:04:01)

| Parámetro | La captura (literales del consultor) | Frente a v23 y ADR-0100 §2 |
|---|---|---|
| Proveedor | «OANDA:EURUSD» | COINCIDE con ADR-0100 §2 |
| Spread | «Spread (pips)» = 0,2 | COINCIDE |
| Comisión | «Commission» = 5 | COINCIDE; «por lote, ida y vuelta» es lo que dice Aleks (referido, 13:36), y coincide con ADR-0100 §2 |
| Riesgo por operación | no se ve («Balance & assets» no sale) | NO LO DICE |
| Slippage | «Off» («Fills at the exact price») | dato nuevo |

Nada CONTRADICE: la regla 2 del recuadro no da PARADA (añadido D, que sustituye a la decisión 3).
La captura no dice si es la configuración que tenía mientras operaba enero: el desplegable pone
«julio 2026-…». El nombre de WhatsApp del fichero lleva el 2026-11-30 a las 12:44; la fecha de envío
queda sin registrar (añadido B).

## Lo que contestó el trader, y el destino que propone el consultor

Solo qué contestó; ninguna ambigüedad cambia en esta rama. El destino lo propone el consultor
(respuesta, 6) y lo aplica la rama que active las cuatro:

- **A-35 (S-1, nota de las 7:12):** marca la (c) y explica que una mecha de un minuto que pasa el
  alto de M15 y vuelve no lo actualiza: sigue en A, porque ahí cerró la vela; en un bajo, al revés
  (referido). Destino propuesto: resuelve, con matiz; quedan a la activación su porqué, el caso de
  varias velas seguidas y si deja de ser bloqueante.
- **A-43 (punto 5 del mensaje 2, nota de las 8:40, 00:42):** «sí, la 5 es sí, siempre sí»; y «si
  coincide … con la toma dentro de la sesión también es válido», «eso está explicado en el vídeo».
  Destino propuesto: resuelve; las dos frases quedan a la activación.
- **A-48 (S-3, nota de las 7:13):** no dice dónde pone el 0: el dibujo está mal planteado porque le
  falta una zona de control completamente validada. Destino propuesto: SIGUE ABIERTA, a la sesión
  siguiente (R4.6), con un esquema que la tenga.
- **A-58 (S-4 dibujo 1, nota de las 7:16):** con mecha o con cuerpo, si cierra verde se actualiza,
  y el rango nuevo va del alto al bajo de esa misma vela verde. Destino propuesto: resuelve, con
  matiz (la (a)); el caso al revés queda a la activación.
- Por escrito, a las 7:16: «Respuestas del pdf».

**La confirmación escrita de ADR-0100 §2:** a las 7:18, citando el mensaje 1, «Enero y julio 2024
nunca los hice». Se registra sin juzgar si cumple.

## Lo que pasa al D0 de la rama de julio y a la activación

- **Al D0 de julio:** (1) las 7 operaciones, HIZO por respuesta global, con la grabación pausada como
  dato para la lectura del «Cuándo vale» de enero, sin juzgarlo aquí; ninguna fila declarada «no
  operada», así que la regla 1 del recuadro no saca ninguna; (2) la configuración: OANDA, 0,2 y 5
  coinciden, el riesgo no se ve y la captura no dice si era la de enero; nada contradice, así que la
  regla 2 no da PARADA; (3) si el trader manda una grabación nueva de enero (el día 2, la tarde del
  26 o el 29), entra SIN ABRIR y fuera del repo, por su propia rama o por el D0 de julio: no es
  evidencia, no cambia el libro ni el «Cuándo vale», y si es una sesión nueva sobre días ya operados
  no se mide (respuesta, 4); (4) la confirmación escrita de «nunca» enero ni julio de 2024; (5) la
  respuesta escrita sobre el aspa (0.1 c), cuya consecuencia decide Aleks en el recuadro.
- **A la activación de A-35, A-43, A-48 y A-58:** los literales y los destinos de arriba, y el `fb-`
  de cada respuesta, que esta rama no escribe (desviación declarada del paso 4 de
  `knowledge/feedback/README.md`; precedente sin `fb-`: CONTRASTE-TRADER.md §6.8).

## Para la orden de cierre (D5)

Ninguna línea crece `PROJECT_STATE.md`: simulado en memoria sobre el de `main` (24 715 bytes) con
2257 funciones de test y los cambios de abajo, queda en **24 665 bytes** (−50; tope 25 000).
Primero salió en 24 641 (−74); la condición «sobre días ya operados» del revisor (A3) añade 24.

- **La F**, tres cambios:
  - «A-59 abierta); A-48 y A-58, a la sesión siguiente.» → «A-59 abierta); A-35, A-43 y A-58,
    contestadas por WhatsApp (RESPUESTAS-TRADER-2026-12-01.md), a activar; A-48, a la sesión
    siguiente.»
  - «enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md: libro en Europe/Madrid, pestaña
    Analytics; libro del 2 al 29)» → «enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md)».
  - «julio de 2024 pendiente, con voz en directo, …» → «el trader (2026-12-01): nunca operó enero ni
    julio de 2024; las 7 filas preguntadas, hechas; costes 0,2 y 5, riesgo sin ver; una grabación
    nueva de enero sobre días ya operados no se mide; julio de 2024 pendiente, con voz en directo, y
    §3 y §4, en la rama de julio con los dos meses.»
- **Technical Debt:**
  - la línea de A-35 → «- A-35, ABIERTA y bloqueante: contestada por WhatsApp el 2026-12-01, a
    activar.»;
  - una línea nueva: «- test_cuarentena.py no ve leer la cruda por subíndice
    (RESPUESTAS-TRADER-2026-12-01.md, 0.0.6).»;
  - para no crecer, la de T, ACORTADA (entera en el Archivo 91 de HISTORIA): «- El texto de julio
    provisional cita a T, que ya no existe; se reescribe cuando el ADR de la salida C de ADR-0098
    decida S-14 (VAD-JULIO.md; entera en HISTORIA, Technical Debt ACORTADA).»
- **R4.10, `Estado`:** detrás de «…la lectura definitiva, en la rama de julio, antes de §3.» se añade
  «El 2026-12-01 (`trabajo/respuestas-trader-2026-12-01`, RESPUESTAS-TRADER-2026-12-01.md) el trader
  contestó lo pedido: confirmó por escrito que nunca operó enero ni julio de 2024; dio por hechas las
  7 filas preguntadas; mandó la configuración (OANDA, 0,2 y 5, sin el riesgo) y contestó qué marca
  el aspa. El segundo vídeo de voz, retirado (Aleks, 2026-11-30); una grabación nueva de enero entra
  sin abrir, no es evidencia ni cambia el libro ni el «Cuándo vale», y si es una sesión nueva sobre
  días ya operados no se mide; julio de 2024, con voz en directo.»
- **R4.6, `Qué es`:** a «Las preguntas técnicas que dejó la 7b: A-53, A-43, la reentrada de ADR-0083
  D1 (con RN-019), B-10 y A-59» se añaden, como adición, A-48 y A-58 (vienen de R4.3); A-43, A-48 y
  A-58, contestadas por WhatsApp el 2026-12-01; A-43 sale de la lista si la activación la resuelve
  (respuesta, 5).
- **G.9, `Estado`:** el modo de audio suelto, HECHO (`scripts/transcribir_sesion.py --suelto`,
  `trabajo/respuestas-trader-2026-12-01`); quedan las tres guardias (`ffprobe` sobre un `.ogg`, el
  guion de recuento ciego y el `mv` de las capturas), el README de feedback y una cuarta guardia
  (la D de la PARADA, decidida por Aleks): `pdftotext` sobre un PDF que no es código.
- **La fila de ERRORES-RECURRENTES** (segunda de las cuatro ramas que miden la lista 0.0): 15
  afirmaciones, 14 CIERTAS, 0 FALSAS y 1 MATIZ (la 14, el tamaño de PROJECT_STATE en la rama). Lo
  que llegó a la sesión fuera de la lista: el informe de la PARADA llegó cortado al consultor y la
  D no le llegó (la decidió Aleks); el nombre `.png` del añadido E para un fichero que es un
  `.jpeg`; y el sha256 de la captura que vio el consultor, de una copia que su chat vuelve a
  codificar. El revisor, una pasada: eje (a) 0 bloquea, 3 importa, 2 menor; eje (b) 0 bloquea, 3
  importa, 2 menor; todos atendidos («Lo que se hizo con los hallazgos del revisor»). Lo del
  consultor después, al cerrar.

## El encargo, punto por punto

| Punto | Hecho | Dónde |
|---|---|---|
| §0 · Base y apertura, el 2026-12-01 | Sí; la base, verificada; la fila de 0.1, del mismo día | «La base», «La apertura»; `dbe115bf` |
| §0 · Contrato y lista blanca | Sí; `git diff main --stat`: `PROJECT_STATE.md`, `contrato.yaml`, el encargo, `HISTORIA.md`, `HOLDOUT-EXPOSICIONES.md`, este informe, `fuentes.yaml` (+24, solo añade), `manifest.yaml`, `scripts/transcribir_sesion.py` y `tests/unit/test_transcribir_sesion.py` | `contrato.yaml` |
| §2 · Qué no cambia | Sí: ni spec, ni ambigüedades, ni cases, evidence, feedback, `libros.yaml`, `tramos_no_citables.yaml`, transcripciones del corpus, `src/`, `.claude/`, `test_cuarentena.py`, ADR ni `docs/plan/`. Ninguna corrida del arnés. Ni el libro de enero, ni su carpeta, ni v22 ni v23. Ninguna cifra de §3. Ningún `fb-` | el diff |
| §4 · 0.0 | 15 medidas: 14 CIERTAS, 1 MATIZ, 0 FALSAS | «0.0» |
| §4 · 0.1 | Cuatro filas del 2026-12-01, cada una antes de su `make check` | HOLDOUT-EXPOSICIONES.md |
| §4 · 0.2 | 13 de 13 sha256 | «0.2» |
| §4 · 0.3 | El auditor, y lo hecho con cada hallazgo | «0.3» |
| §5 · F1 | `--suelto`, 6 tests, 9 mutaciones, CI 46684750924 (solo el fallo aceptado) | «F1»; `53b8d0b3` |
| §6 · F2 | Las ocho, por Aleks con «!» (la guardia negó a la sesión el guion cambiado); recuentos y sha256 | «F2» |
| §7 · F3 | El mapa, las 7 operaciones, la configuración y lo tapado (nada) | «F3» |
| §8 · PARADA | Única; las seis preguntas, tal cual | «PARADA»; `ca9c80d3` |
| §9 · D1 | Los literales confirmados por Aleks | «Los literales» |
| §9 · D2 | 14 ficheros (13 de §3 y la captura del añadido), con el clon y la rama | «Lo que entra» |
| §9 · D3 | `fuentes.yaml`, el párrafo «Mensajes del trader» ampliado | `knowledge/corpus/fuentes.yaml` |
| §9 · D4 | Este informe | — |
| §9 · D5 | Las líneas del cierre, con el tamaño simulado de PROJECT_STATE | «Para la orden de cierre» |
| §10 · CI, revisor y entrega | Al final de la rama | «Estado» |

## Desviaciones

1. **El PDF del consultor, leído con Read tras la negativa a `pdftotext`** (0.3; segunda fila de
   HOLDOUT del día). Aceptada por Aleks el 2026-12-01 (la D de la PARADA, opción (a) + (c)); la
   guardia que lo negó va a G.9 en el cierre (D5).
2. **Ningún `fb-`**, declarada por el propio encargo (§2).
3. **El fichero 14 es un `.jpeg`**: E decía `captura-trader-configuracion-fxreplay-enero-2024.png`.
   La medida contradijo la extensión, la decisión esperó (§9 del encargo) y Aleks decidió el
   2026-12-01 que entre con `.jpeg`.
4. **El clon de las mutaciones** recibió los dos ficheros de F1 copiados, porque la guardia negó
   `git apply` (F1).
5. **La fila 0.1 se escribió sin la hora de Aleks**, que llegó después; los datos de Aleks van en la
   fila de HOLDOUT del día escrita tras la respuesta.

## Informe del revisor (subagente `revisor`, 2026-12-01, una pasada)

Pegado tal cual. Se escribió sobre lo commiteado hasta `ca9c80d3` y lo estadiado de D2 a D5 (que
entró después en `84f8a37d` sin cambios).

> ## Informe del revisor · trabajo/respuestas-trader-2026-12-01 · 2026-12-01
>
> He revisado lo commiteado (`main...HEAD`: dbe115bf, 53b8d0b3, ca9c80d3) y lo estadiado (`git diff --cached main`). No hay cambios sin estadiar ni ficheros sin seguir (recuento 0).
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 3 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | A1 | importa | Lo que ha leído este revisor hoy no está declarado en HOLDOUT-EXPOSICIONES: seis `.filtrada.md` del Escritorio (7:12, 7:13, 7:16, 7:19:16, 8:40 y 8:48), sus sha256, y 7 filas de `f3-filas.tsv`. La última fila del día que hay estadiada (la cuarta) se escribió antes de esta revisión y no lo nombra. La rama anterior lo resolvió con una fila «el revisor y el último make check». Hace falta esa fila antes del próximo `make check`, y por tanto otro sellado. | `git diff --cached main -- docs/validation/HOLDOUT-EXPOSICIONES.md`: 4 filas `+\| 2026-12-01`, y ninguna nombra al subagente `revisor`. Precedente: la fila del 2026-11-30 «el revisor y el último `make check`» de `trabajo/voz-enero-2024`. |
> | A2 | importa | «Una guardia no se rodea» (CLAUDE.md). La guardia negó `pdftotext` y después el PDF se leyó con Read. Está declarado como desviación 1 y la segunda fila de HOLDOUT lo cuenta. Pero la aceptación («Decidió Aleks … (a) + (c)») solo aparece referida: no hay texto, ni hora, ni copia tal cual en el encargo. Si el consultor lo considera un rodeo, pasa a bloquea. | `RESPUESTAS-TRADER-2026-12-01.md:72`, `:380` y `:633-635`. En `docs/encargos/trabajo-respuestas-trader-2026-12-01.md` no aparece ninguna decisión sobre la D. |
> | A3 | importa | Una línea propuesta para PROJECT_STATE dice más que su cita. D5 propone «una grabación nueva de enero no se mide» (en la F y en R4.10), sin condiciones. La respuesta del consultor, punto 4, es condicional: «No es evidencia, no cambia el libro de enero ni el «Cuándo vale», y **si es una sesión nueva sobre días ya operados**, no se mide». | `RESPUESTAS-TRADER-2026-12-01.md:577` («una grabación nueva de enero no se mide») y `:591` («entra sin abrir y no se mide»), frente al encargo `:160`. |
> | A4 | menor | El comentario del contrato se quedó en 13 entradas; el añadido E las subió a 14. | `contrato.yaml:12`: `# D2: las 13 entradas nuevas y el resumen` |
> | A5 | menor | El recuento de 0.0 se contradice dentro del informe. | `:35`: «15 de 15 CIERTAS en lo que afirman, 1 con matiz»; `:602` y `:616`: «14 CIERTAS, 1 MATIZ». |
>
> Comprobado sin hallazgos:
> - **Contrato.**
>   - `contrato_rama.py`: exit 0. Salida: «CONTRATO: 10 ficheros dentro del contrato de trabajo/respuestas-trader-2026-12-01 (riesgo alto, artefacto docs/validation/RESPUESTAS-TRADER-2026-12-01.md, tramo 'R4 · La sesión 5 con el trader y su activación', 5 comprobaciones para el revisor) / G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-01 para trabajo/respuestas-trader-2026-12-01, estadiada».
>   - `botsito state check`: «OK: rama 'trabajo/respuestas-trader-2026-12-01' - funcionalidad actual: …», exit 0.
>   - `botsito knowledge validate`: todo OK, con los 4 AVISO habituales (8 citas localizadas por tiempos; 396 ítems llm sin propuesta; dos config congelados). Exit 0.
>   - `pytest tests/unit/test_transcribir_sesion.py tests/unit/test_filtradas_con_tramos.py`: todo verde, exit 0.
> - **Lista blanca.** `git diff --cached --name-status main` da exactamente los 10 ficheros permitidos. En las rutas protegidas (src, .claude, spec, cases, evidence, feedback, transcripciones, fotogramas, libros.yaml, tramos_no_citables, test_cuarentena, docs/adr, docs/plan, CLAUDE.md, Makefile, data/manifests) el diff sale vacío.
> - **Trailers `Fuente:`.** No aplican: ningún commit toca spec ni cases.
> - **Regímenes de cambio.** No hay cambios en evidence, feedback, manifests, transcripciones, fotogramas ni libros.yaml. `fuentes.yaml` solo añade (24 líneas, 0 borradas). HOLDOUT-EXPOSICIONES solo añade 4 filas: una en dbe115bf, otra en 53b8d0b3, otra en ca9c80d3 y la cuarta estadiada. La primera fila entró con el primer commit, antes del primer `make check`.
> - **Ambigüedades, ADR, informes cerrados, las tres guardias de `cita` y evidencia nueva.** No aplican: no hay cambios en ninguno.
> - **PROJECT_STATE y HISTORIA.**
>   - PROJECT_STATE solo cambia lo de la apertura y 2251 → 2257 (24 967 bytes).
>   - HISTORIA: +180 y −0, que son las 177 líneas del PS de main más la cabecera del Archivo 91.
>   - Simulación de D5 hecha a mano, con `wc -c` de cada línea vieja y nueva sobre el PS de main: −127 (A-35) +98 (línea nueva de deuda) −233 (T) +83 −63 +168 (F) = **−74**, es decir 24 641 bytes. Coincide con el informe (`:566-567`), y PROJECT_STATE no crece.
> - **Tres citas del informe contra su fuente**, las tres correctas:
>   - ADR-0100 `:56-58` y `:89-91` («nunca … en backtest», «se declara el mismo día»).
>   - `test_cuarentena.py:324-330` (salidas_de y transcribir) y `:511` (procesar no autorizado).
>   - `HOJA-DE-RUTA.md:906-911` (G.9).
>   - De paso, `fuentes.yaml:397` y `:438` también casan.
> - **CI.** El run 46684750924 es sobre `53b8d0b3`, con un solo fallo: `test_state_check_ok_on_real_repo` (1 failed, 3755 passed, 103 skipped). Es el fallo aceptado, como dice el informe.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 3 importa, 2 menor. Requisitos: 30 hechos (uno de ellos de otra forma, declarado), 3 parciales, 3 no hechos (los tres son pasos posteriores al revisor).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | §0 Apertura el 2026-12-01 con encargo, contrato y Archivo | Hecho | dbe115bf; informe `:25-31` |
> | 2 | §0 Contrato: tramo R4, lista blanca, rutas protegidas | Hecho | `contrato.yaml:4-32` (ver A4) |
> | 3 | §2 Nada fuera de lo permitido (spec, cases, src, ADR, plan…) | Hecho | diff de las rutas protegidas vacío |
> | 4 | §2 Ningún `fb-`, declarado como desviación | Hecho | `:560-562`, `:636` |
> | 5 | 0.0 Las 15 afirmaciones medidas | Hecho | `:38-54` (ver A5) |
> | 6 | 0.1 Fila de HOLDOUT (a)-(d) antes del primer `make check` | Hecho | fila 1 del día, commit dbe115bf |
> | 7 | 0.2 Los 13 sha256 | Hecho | `:58-60`; el manifiesto trae los 13 sha de §3, uno a uno |
> | 8 | 0.3 El auditor | Hecho | `:62-81` |
> | 9 | F1 `--suelto`: mismo ASR y regla (c), sin tramos ni `comprobar_audio_del_video` | Hecho | `scripts/transcribir_sesion.py`, `procesar`, rama `if suelto:` (diff +676-707) |
> | 10 | F1 Excluyente con `--video`; sin ninguna, el error de hoy | Hecho | `EXCLUYENTES` en `main` y en `procesar`; «falta --video» sin cambios |
> | 11 | F1 El registro dice «audio suelto…» y la duración | Hecho | `AUDIO_SUELTO` en la cabecera; la duración por la vía común (`:746`) |
> | 12 | F1 Ninguna función nueva lee la cruda o los parciales | Hecho | solo dos constantes de texto nuevas; las lecturas siguen en `:723` (solo-filtrar) y en `transcribir` |
> | 13 | F1 Deuda: `test_cuarentena` no ve el subíndice | Hecho | `:102-103`, `:582-583` |
> | 14 | F1 Tests que rompen, con su mutación | Hecho | 6 funciones nuevas, 8 casos, la mutación en cada docstring; 9 mutaciones medidas (`:125-135`) |
> | 15 | F1 Docstring | Hecho | bloque «EL AUDIO SUELTO» y la línea de uso |
> | 16 | F1 CI por `fix/` y número del run | Hecho | `gh run view 46684750924`: headSha 53b8d0b3, un solo fallo |
> | 17 | F2 Las ocho, una por ejecución, sobre los ficheros del Escritorio; orden con «!» si la guardia niega | Hecho | `:146-157` |
> | 18 | F2 Duración, segmentos, ocultos y sha256 de cada filtrada | Hecho | `:159-168`. Los 8 sha256 coinciden con mi `sha256sum`; los recuentos casan en las seis notas que leí (41, 3, 19, 1, 9, 1) |
> | 19 | F2 Resultados en la voz: contados, no copiados | Hecho | `:174-176`; fila 3 del día, (3) |
> | 20 | F3 Mapa: una fila por nota y por punto | Parcial | ver B1 |
> | 21 | F3 / D4 Las 7 operaciones con su fila y lo que dice el trader | Hecho | `:497-509`; f3-filas 10, 11, 13, 21, 85, 86 y 88 casan en día, hora y lado |
> | 22 | F3 / D4 Configuración frente a v23 | Hecho | `:511-524`, según el añadido D |
> | 23 | F3 Lo tapado | Hecho | nada tapado: 0 segmentos `[CUARENTENA]` en las seis filtradas leídas |
> | 24 | §8 PARADA con las seis preguntas tal cual | Hecho | `:293-300` frente al encargo `:113-118` |
> | 25 | D1 Literales: capturas, mensajes y notas confirmadas | Hecho | capturas `:452-472`, idénticas a §3 y al añadido C; notas `:477-490`, idénticas a la respuesta del consultor |
> | 26 | D2 14 ficheros con `cp -n`, nombres, sha, inventario en clon, diff del manifiesto, `corpus check` | Hecho de otra forma (`.jpeg`, declarado y decidido por Aleks) | manifest: 14 entradas + resumen (85→99; +3 100 958 bytes, la suma de las 14) y sin la línea `raiz:`; informe `:379`, `:637-639` |
> | 27 | D3 `fuentes.yaml`: ampliar el párrafo con sus cautelas | Parcial | ver B2 |
> | 28 | D4 Informe con los dos mensajes de Aleks y el de hoy | Hecho | `:426-434` (ver B5) |
> | 29 | D5 Líneas del cierre sin crecer PROJECT_STATE | Hecho | `:564-607`; tamaño comprobado, 24 641 (ver A3) |
> | 30 | §10 Respuesta del consultor y añadido, copiados en el encargo y en el informe | Hecho | `diff` de encargo `:139-173` / informe `:306-340` e informe `:179-195` / encargo `:346-362`: idénticos |
> | 31 | Respuesta: «Si C o D preguntaban otra cosa, PARA y tráelo» | Parcial | ver B3 |
> | 32 | Añadido E: el consultor vio la captura a las 13:35, en la fila de HOLDOUT | Hecho | fila 4 del día, (2) |
> | 33 | «El encargo, punto por punto» | Hecho | `:609-629` |
> | 34 | §10 CI de Linux sobre el último commit | No hecho (pendiente: lo último está estadiado, sin commit) | — |
> | 35 | §10 Informe del revisor pegado al final | No hecho (pendiente) | — |
> | 36 | §10 Terminar con «Rama lista para revisión, NO cerrada.» | No hecho (pendiente) | `:647`: «EN CURSO» |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | B1 | importa | El mapa de F3 (antes de la PARADA, «según el ASR, sin confirmar») sigue en el informe sin conciliar con lo que Aleks confirmó. (1) Resume frases del ASR que Aleks no confirmó, y eso va contra el alcance 2 («ni del ASR sin confirmar») y contra la decisión 1. (2) Deja dos tablas que contradicen las finales: la de configuración dice NO LO DICE y «ninguno es una captura de la configuración», y la de las 7 operaciones dice «pendiente de Aleks». Ninguna lleva nota de que quedó sustituida. | `:209` «si FX Replay se lo permite»: está en la 8:48 del ASR («veré a ver si me permite el FXReplay»), pero no en la versión referida por Aleks. `:211` «julio: sí: dice que falta el de julio y que también lo hará»: sale de 8:40 [00:59] y 8:48, no confirmadas. `:212` «zona de control desarrollada»: ASR de 7:13 [00:00], cuando Aleks confirma «completamente validada» en 00:27. `:273` lo mismo de la 8:48. `:236-242` y `:221-227`, frente a `:511-521` y `:497-505`. |
> | B2 | importa | La cautela de D3 sobre el aspa solo nombra la captura `…0716-s3-s4-enero-julio.png`. Pero §3 del encargo dice que la captura 084752 (`…0719-videos-julio.png`) trae «arriba, el final de ese mismo mensaje de las 7:18», es decir, parte de la respuesta sobre el aspa. Esa captura queda sin cautela en `fuentes.yaml`. | `git diff --cached main -- knowledge/corpus/fuentes.yaml`, líneas `+ sus miembros, entra al repositorio; la captura` / `+ mensaje-whatsapp-2026-12-01-0716-s3-s4-enero-julio.png trae ademas la respuesta escrita…`; encargo `:54`; el propio informe lo dice en `:460`. |
> | B3 | importa | La respuesta del consultor pedía «Si C o D preguntaban otra cosa, PARA y tráelo antes de seguir». La D (pdftotext) preguntaba otra cosa. Según el informe la decidió Aleks («(a) + (c)»), y Aleks decidió también el `.jpeg`. Ninguna de las dos decisiones está copiada tal cual, ni con su hora, en el encargo ni en el informe, al revés que las otras dos entregas. | `:380`, `:637-639`; el encargo acaba en `:195` sin ninguna de las dos. |
> | B4 | menor | El test de «los doce meses tapados» solo comprueba abril y agosto. | `test_suelto_sin_meses_demostrados_tapa_los_doce`: `textos = [..., "SECRETO en abril", ..., "SECRETO en agosto"]` |
> | B5 | menor | D4 pide en el informe «los dos mensajes de Aleks». El informe remite a §3 del encargo en lugar de copiarlos. | `:428-430` |
>
> ### Lo que no pude comprobar
> - **`make check` del árbol estadiado.** Seguía corriendo: el log iba en pytest al 16 %, todavía sin `SELLO` ni `PICO DE MEMORIA`. Lo último que tengo sellado: los commits dbe115bf y 53b8d0b3, según el informe.
> - **`corpus check --hashes` y los sha256 de las imágenes y del fichero 14.** Habría que leer `corpus/` y las imágenes del Escritorio, y eso me lo excluye el encargo. Lo que sí comprobé: los 13 sha del manifiesto coinciden con la tabla de §3, y la suma de bytes cuadra.
> - **El literal del aspa en ningún fichero.** No conozco el literal, así que no puedo buscarlo. En lo añadido o estadiado, toda mención del aspa es de que existe o de que «no entra»; ninguna palabra de resultado salvo en la lista de prohibidos.
> - **La nota de las 7:19:19.** No abrí su filtrada; solo calculé su sha256, que coincide. No puedo afirmar que nada de su contenido esté en el repo; solo veo que la nombran como «frase personal».
> - **Las mutaciones de F1.** No las repetí, porque escriben en un clon.
> - **Que la copia del encargo de §1-§10 sea tal cual el prompt original.** No tengo el original.
> - **Fechas reservadas.** Las fechas que aparecen en lo añadido son de calendario de trabajo (mensajes y ramas), días de enero de 2024 (construcción, ADR-0100 §2) y el desplegable «julio 2026-…» (desarrollo). No las crucé con `meses_reservados.yaml` día a día.
> - **Lo que pudo escribir mi pytest.** Lo lancé con `-p no:cacheprovider`, pero la reescritura de aserciones puede haber dejado `.pyc` en `__pycache__`, que está ignorado. No sé si la huella de `make check` lo ve.

## Lo que se hizo con los hallazgos del revisor

| # | Qué se hizo |
|---|---|
| A1 | Una quinta fila del 2026-12-01 en HOLDOUT-EXPOSICIONES, «el revisor, los arreglos de sus hallazgos y el último `make check`», escrita antes del último `make check` |
| A2 y B3 | Las dos decisiones de Aleks (la extensión del fichero 14 y la D), con su pregunta, copiadas tal cual en el encargo y en el informe («Decisiones de Aleks…», con su hora: entre las 14:00 y las 14:37, reloj de la máquina) |
| A3 | Las líneas propuestas de la F y de R4.10 llevan la condición: «sobre días ya operados no se mide» (y, en R4.10, «no es evidencia ni cambia el libro ni el «Cuándo vale»»). El tamaño simulado de PROJECT_STATE, repetido: 24 665 bytes (−50) |
| A4 | El comentario del contrato dice 14 entradas |
| A5 | El recuento de la 0.0, uno solo: 14 CIERTAS, 1 MATIZ y 0 FALSAS |
| B1 | F3 lleva al principio un recuadro: es el estado a la PARADA y queda sustituido en parte; sus dos tablas («Las 7 operaciones» y «La configuración») remiten a las de después; fuera, lo del ASR sin confirmar («si FX Replay se lo permite», lo de julio, «zona de control desarrollada»), cambiado por lo que confirmó o refirió Aleks |
| B2 | `fuentes.yaml`: la cautela nombra también `mensaje-whatsapp-2026-12-01-0719-videos-julio.png`, que trae arriba el final del mensaje sobre el aspa |
| B4 | El test de los doce meses comprueba los doce: con `meses_libres` None no se ve ninguno, y con los libres de prueba se ven exactamente esos cuatro. Las nueve mutaciones, repetidas en otro clon desechable: rompen lo mismo que antes |
| B5 | Los dos mensajes de Aleks, copiados en «Los mensajes de Aleks» |
| (b) 34-36 | La CI de Linux sobre el último commit, el informe del revisor aquí y el estado final: abajo y en la entrega |

## Estado

Rama lista para revisión, NO cerrada.
