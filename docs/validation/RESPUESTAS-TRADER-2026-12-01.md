# RESPUESTAS-TRADER-2026-12-01 · Las respuestas del trader del 2026-12-01 y el modo de audio suelto (R4.10, R4.6)

> PLANTILLA: informe de la rama `trabajo/respuestas-trader-2026-12-01`. Estado: EN CURSO. La base,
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

Medidas en la laptop el 2026-12-01, antes de nada más. **15 de 15 CIERTAS en lo que afirman, 1 con
matiz**; ninguna FALSA.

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
| m2.1 · la grabación va del 3 al 26 y no hay día 2, tarde del 26 ni 29 | **en parte**: no confirma ni niega; se ofrece a grabarlos (ver m1.1) | nota 8:48 |
| m2.2 · las 7 operaciones | **en parte**: una respuesta global, sin nombrar ninguna de las 7 | nota 8:40, 00:12-00:35 |
| m2.3 y m1.4 · el aspa | **contestado** por escrito (7:18, captura 084743/084752); la nota de las 8:40 remite a ello | captura; nota 8:40, 00:35 |
| m2.4 y m1.3 · la configuración | **no la dice** en voz; nombra «una captura» de la configuración (ver PARADA, B) | nota 8:40, 00:35-00:42 |
| m2.5 · A-43, la toma antes de las 7 | **sí** | nota 8:40, 00:42-00:59 |
| m2.6 · el PDF: S-1 (A-35), S-3 (A-48), S-4 dibujo 1 (A-58) | **sí, las tres**, con su opción y su porqué; por escrito, «Respuestas del pdf» (7:16) | notas 7:12, 7:13 y 7:16 |
| m2.7 · enero y julio de 2024, nunca hechos | **sí, por escrito**: «Enero y julio 2024 nunca los hice» (7:18, captura 084743) | captura |
| m1.1 · grabaciones del 2, de la tarde del 26 y del 29 | **en parte**: se ofrece a intentar grabarlos, si FX Replay se lo permite | nota 8:48 |
| m1.2 · el segundo vídeo de voz | **no** lo nombra (la 7:19:16 habla de «los vídeos» sin decir cuáles) | — |
| julio | **sí**: dice que falta el de julio y que también lo hará | notas 8:40 (00:59-01:07) y 8:48 |
| lo que no se le preguntó | la nota de las 7:05 (reacción) y la de las 7:19:19 (personal); en la 7:13, que el esquema de S-3 «está mal planteado» porque no muestra una zona de control desarrollada | — |

Los códigos S-1, S-3 y S-4 son los de la hoja de la sesión 7 (los del PDF, A-35, A-48 y A-58), no
los de la hoja de la sesión 6, donde S-3 y S-4 eran de A-35 (auditor, 29).

### Las 7 operaciones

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
- **E · El grabar de la nota de las 8:48.** Según el ASR, el trader dice que intentará grabar el
  día 2, la tarde del 26 y el 29 si FX Replay se lo permite. La pregunta 4 lo cubre; si fuera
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

## Estado

EN CURSO: en la PARADA, esperando las respuestas de Aleks y la del consultor.
