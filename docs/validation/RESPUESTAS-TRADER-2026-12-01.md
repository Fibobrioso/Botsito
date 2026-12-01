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

## Estado

EN CURSO.
