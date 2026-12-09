# PUERTA-ANTES-DE-F26 · La puerta del holdout, sin sus tres huecos, antes de la primera pregunta

> PLANTILLA: informe de la rama `trabajo/puerta-antes-de-f26`. Estado: LISTA PARA REVISIÓN, NO
> CERRADA (el estado, también al final). La base, la 0.0, el inventario, lo hecho por fase, la tabla de tests, la
> comparación con `main`, las desviaciones, «Lo que no se pudo medir o decidir», la CI, el revisor
> y «Para la orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/puerta-antes-de-f26`, abierta el 2026-12-08 desde `main` en f373c298 (el commit de
estado sobre el merge 9ebdc0fa del tag `stable/F40h-grabador-sin-bucle`). Encargo:
`docs/encargos/trabajo-puerta-antes-de-f26.md`. Tramo: R5. Riesgo: medio. Tag previsto al cerrar:
`stable/F40i-puerta-antes-de-f26` (no se crea en esta rama). La rama no abre material ni ejecuta
`kit kappa --incluir-holdout` sobre el repo real.

## Base, comprobada con git al abrir (2026-12-08)

- `git rev-parse main origin/main`: `f373c298d56362fd644167fe07fcad0e242e3568` las dos veces; el
  árbol, limpio.
- `git rev-parse "stable/F40h-grabador-sin-bucle^{commit}"` = `git rev-parse main^1` =
  `9ebdc0fa2f052b3d91b69ce91bb89ac4542d30e7`; en origin (`git ls-remote --tags`: el tag anotado
  f7f375c9 y su `^{}` 9ebdc0fa).
- CI de `main` sobre f373c298 (API de check-runs, sha literal): `python completed success`.
- `git branch --list`: solo `main`; `git ls-remote --heads origin` de `fix/*`, `trabajo/*` y
  `feature/*`: vacío.
- `PROJECT_STATE.md` en `main`: 24.585 bytes.

## Fase 0 (2026-12-08)

El encargo dice que la fase 0 no para salvo en cuatro casos. No se da ninguno (abajo, «¿PARADA?»),
así que la rama sigue con F1.

Todo lo medido aquí es del código de `main`: `src/botsito/cases/holdout.py` con sha256
`0561512502…`, igual en la rama. La excepción es lo marcado «con el borrador»: el cambio de F1 a F3
(D2 a D6) escrito en el árbol, medido y devuelto a HEAD con `git checkout --` antes de este commit.
El `holdout.py` del borrador tiene sha256 `2dded5cc…`. Los tests nuevos tampoco entran en este
commit: entran en F1, F2 y F3.

Los bocetos de D9 (`B-PUERTA-HOLDOUT.md` y los tres `.patch`) se leyeron como propuesta sin
revisar. No se aplicaron, ni con `git apply` ni de ninguna otra forma: el borrador está escrito a
mano sobre D1 a D8. Esta sesión no leyó nada más de esa carpeta.

### Cómo se midió

Los guiones y sus salidas están en `docs/validation/anexos/PUERTA-ANTES-DE-F26/`. Esa ruta entra en
`rutas_permitidas` en este commit, como permite el encargo, y no es una ruta protegida. Todo es
sintético y sin git: cada guion escribe su `PREREGISTRO.md` y su kit en un directorio temporal. Del
repo real solo se lee `git show main:docs/validation/PREREGISTRO.md`, con el lector de la puerta.

- `medir_formas.py` (0.0.2). Prueba cada forma de línea en LF, CRLF, BOM y BOM+CRLF. «La puerta
  lee» se reproduce con la lectura de `_commiteado_y_sin_cambios` (`read_text(encoding="utf-8-sig")`
  y `replace("\r\n", "\n")`) y `preguntas_del_preregistro`.
  - Salidas: `medir_formas-main.txt` y `medir_formas-borrador.txt`, tabuladas con `tabular.py`.
  - El guion que se ejecutó primero llevaba los blancos y separadores Unicode como caracteres
    literales. El del anexo los lleva como escapes `\uXXXX`. Sus dos salidas sobre `main` son
    iguales línea a línea, salvo la cabecera (medido con `diff`).
- `medir_kappa.py` (0.0.3 a 0.0.5): un pytest suelto. Sustituye `holdout.abrir` por un registrador
  que deja pasar y usa el `gastar_pregunta` real. Salida: `medir_kappa-main.txt`. Hay un cambio
  respecto a lo que imprimió el guion: los tres ids de registros sintéticos, que solo existieron en
  el directorio temporal, se escriben `fb_sintetico-…` en vez de `fb-…`. `knowledge validate` toma
  cualquier `fb-…` por una cita y los daba por inexistentes. Nada más cambia.
- `medir_limite.py`: un caso fuera de las familias, medido con el borrador (abajo, 0.0.2).
- `contar_preguntas.py` (0.0.11).

### 0.0 · Las afirmaciones del consultor

| # | Veredicto | Evidencia |
|---|---|---|
| 1 | CIERTA | Código de `main`. `_PREGUNTA` (`holdout.py:95-98`) solo lleva `re.MULTILINE`, y `preguntas_del_preregistro` (:154-171) lo aplica con `finditer` al texto entero, en un dict donde gana la última línea de un id. `gastar_pregunta` (:331-373) comprueba el estado con ese lector y parte con `splitlines(keepends=True)`. Después toma la PRIMERA línea que casa, sustituye `f"estado: {ABIERTA}"` (con un espacio) y escribe siempre con `write_text`, sin releer. |
| 2 | CIERTA | Medido (`medir_formas-main.txt`; detalle abajo). Las 12 familias nombradas, con 36 formas, dan 144 filas en 4 codificaciones. En las 144 la puerta lee ABIERTA antes y después, y `gastar_pregunta` no lanza. La «13» es «las anteriores con CRLF o BOM»: son las columnas de cada familia, no una forma más. `main` cambia bytes en 111 de las 144 filas, y la puerta sigue leyendo ABIERTA. |
| 3 | CIERTA | `medir_kappa-main.txt`, «reservado solo en la ronda a» y «… en la ronda b». En los dos casos se llama a `abrir` con `holdout-2`, P1 queda GASTADA y sale el `KitError` «las rondas no tienen las mismas unidades», que nombra las unidades `caso\|sesion` del caso de la abierta. |
| 4 | CIERTA, con MATIZ | Medido (`medir_kappa-main.txt`): los cinco fallos llegan con P1 ya GASTADA y `abrir` ya llamado. Son desarrollo en una sola ronda, desarrollo mal formado, duplicado del reservado, nombre de ronda inválido y `vistos.yaml` ilegible. MATIZ (el del auditor, medido): ningún registro puede llevar un nombre de sesión inválido, porque `escribir_registro` lo valida. Así que el nombre malo solo llega como argumento. La medida renombró los registros en memoria y falló en `fecha_de_sesion`, tras calcular. Con registros reales, un nombre malo no encuentra etiquetas y falla antes, en `calcular`, pero igualmente después de gastar. El test de F2 llama a la función con el nombre malo, como pide el encargo. |
| 5 | CIERTA | `medir_kappa-main.txt`, «0.0.5 CLI»: `kit kappa` sale con 1, y el caso de la abierta va en stderr, no en stdout (`cli.py:1858-1860`). |
| 6 | CIERTA | Medido con los tests nuevos de F3 sobre el código de `main` (abajo, «Los tests nuevos contra main»). (a) Con la autorización de `holdout-1` firmada, `main` lee `4/caso.yaml`, `fidelidad-1/caso.yaml`, `01/caso.yaml`, `suelto.yaml` y el `README.md` de la raíz: los cinco dan «DID NOT RAISE». Sin autorización, el README de la raíz se niega con «no se abre holdout-1 (P1)». (b) `knowledge/cases/holdout`, `…/holdout/.` y `…/holdout/2/..` dan `IndexError` en `holdout.py:403`. (c) No hay llamadores (0.1): fuera de la puerta, `leer_fichero` solo sale en un docstring de `ambiguedades.py:99` y en `data/velas.py:152`, que es otra función, la que usa `data/dataset.py:442`. `abrir_caso` solo sale en `holdout.py` y en `test_retirados.py`. |
| 7 | CIERTA | `PROJECT_STATE.md:124` (el fallback de `leer_fichero`) y `:160` (`gastar_pregunta`), las dos con dueño la rama de F26. Ninguna línea habla del kappa de una ronda (el auditor: `grep -ci ronda` da 0). |
| 8 | CIERTA | ADR-0033:202-204 (punto 7: «…pasa por `abrir`, incluida una `4/` que aparezca mañana») y :254-258 (la enmienda del 2026-12-07 acaba con «Lo que esta enmienda NO cierra: `gastar_pregunta`…» y da el arreglo a la rama del comando de F26). |
| 9 | CIERTA | `tests/contract/test_import_contracts.py:218-234`: busca por regex qué ficheros de `src/` contienen `parsear_etiqueta(` (solo `kappa.py`) y `etiquetas_de_registros(` (solo `paquete.py`). No mira `excluir` ni cuántas llamadas hay. |
| 10 | CIERTA | Medido con el borrador: los cuatro ficheros de las comprobaciones del contrato, con los tests nuevos, dan 250 casos en verde y 0 fallos. Por fichero: `test_import_contracts.py` 12, `test_kit.py` 42, `test_puerta_holdout.py` 190 (56 de hoy y 134 nuevos) y `test_retirados.py` 6. Eso incluye el tramo 39-119, que no se leyó en la 117. Las líneas 62-69 piden a `leer_fichero` tres cosas, y D6 mantiene las tres: que `2/<caso>.yaml` se niegue con «holdout-2», que `1/README.md` sea libre y que `kit/config.yaml` dé `ValueError` «no esta en». El riesgo que vio el auditor (D4 hecha con `calcular` rompería :572-616) no se da: D4 compara los conjuntos de `etiquetas_de_registros`, sin `calcular`. |
| 11 | CIERTA | `contar_preguntas.py` sobre `git show main:docs/validation/PREREGISTRO.md`: 0 preguntas en el dict de la puerta, 0 coincidencias de `_PREGUNTA` y 0 líneas que empiecen por `- pregunta`. Las líneas 22-28 siguen siendo ciertas con esta rama (una pregunta ABIERTA abre UNA partición; la primera la añade la rama de F26). Las 203-211, que el auditor señaló porque nombran kappa, también: kappa se pre-registra en la rama de la sesión que etiquete, y el comando de F26 no existe. Antes de leer los dos tramos se comprobó, con `grep -c`, que no tienen fechas. |

**0.0.2 en detalle** (filas por familia en LF, CRLF, BOM y BOM+CRLF, tabuladas con `tabular.py`):

| Familia | Formas | `main`: la puerta, después | `main`: bytes | Con el borrador |
|---|---|---|---|---|
| 0 control (un espacio) | 1 | GASTADA en las 4 | cambian | GASTADA en las 4 |
| 1 sin espacio · 2 dos espacios · 3 tabulador · 4 U+00A0 | 1 cada una | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 5 otros blancos (U+2000-U+200A, U+202F, U+205F, U+3000, U+1680, U+001F) | 16 | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 6 partida tras el id | 1 | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 7 partida tras el guion, tras `pregunta:` o tras `estado:` | 3 | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 8 separadores (U+2028, U+2029, U+0085, U+000B, U+000C, U+001C-U+001E) | 8 | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 9 `\r` suelto | 1 | ABIERTA | cambian en las 4 | lanza, bytes iguales |
| 10 repetida, GASTADA y después ABIERTA | 1 | ABIERTA | iguales en LF, cambian en las otras 3 | lanza, bytes iguales |
| 11 repetida, ABIERTA dos veces («a medias») | 1 | ABIERTA | cambian en las 4 | lanza, bytes iguales |
| 12 el literal más adelante en la línea | 1 | ABIERTA | cambian en las 4 | lanza, bytes iguales |
| 14 lado seguro: la puerta NO la lee ABIERTA (`estado : `, minúsculas, sin blanco antes de `\|`, U+200B, U+FF1A, sangrada, con `*`) | 7 | no la lee ABIERTA ni antes ni después | iguales | lanza, bytes iguales (igual que `main`) |

- Con CRLF o BOM, `main` reescribe siempre el fichero en LF y sin BOM, y la puerta sigue leyendo la
  pregunta ABIERTA. El blob cambia y la autorización vieja deja de valer, pero eso no gasta la
  pregunta.
- El `\r` suelto llega a la puerta como `\n` (los saltos universales de `read_text`, como previó el
  auditor), y se comporta como una línea partida.
- Un caso que no está en las familias (`medir_limite.py`, con el borrador): P1 declarada dos veces,
  la primera partida y ABIERTA y la última bien formada y ABIERTA. Con el borrador, D2 sola gasta la
  bien formada y la puerta la lee GASTADA, aunque `_PREGUNTA` sigue viendo la partida ABIERTA. Lo
  cierra D3 antes: con dos coincidencias del id, `motivos_de_cierre` cierra la puerta y no se llega
  a gastar. D2 y D3 cierran el caso juntas; ninguna de las dos lo cierra sola.

### 0.1 · Inventario (nombres de fichero y recuentos)

Las líneas que nombran las cinco funciones en los `.py` (`grep -rc` sobre `src`, `scripts` y
`tests`; el de `test_puerta_holdout.py` es un recuento, sin imprimir líneas):

| Función | Ficheros (líneas que la nombran) |
|---|---|
| `gastar_pregunta` | `holdout.py` 1 (la definición), `paquete.py` 2 (import y llamada), `test_puerta_holdout.py` 9 |
| `leer_fichero` de la puerta | `holdout.py` 2, `test_puerta_holdout.py` 6, `ambiguedades.py` 1 (docstring); ningún llamador de producción. `data/velas.py` 1, `data/dataset.py` 2, `test_velas.py` 5 y `test_golden_ohlc.py` 2 son la OTRA `leer_fichero`, la de las velas |
| `abrir_caso` | `holdout.py` 1, `test_retirados.py` 3; ningún llamador de producción |
| `motivos_de_cierre` | `holdout.py` 4, `test_puerta_holdout.py` 22 |
| `kappa_entre_sesiones` | `paquete.py` 2, `cli.py` 3 (el único llamador de producción, `kit kappa`), `holdout.py` 1 (comentario), `test_import_contracts.py` 1, `test_puerta_holdout.py` 2 |

Los documentos (`grep -rc` sobre `docs`, `PROJECT_STATE.md`, `CLAUDE.md` y
`knowledge/cases/fidelidad/README.md`, sin imprimir líneas; ADR-0021, ADR-0037 y
`HOLDOUT-EXPOSICIONES.md` llevan fechas reservadas). El anexo de esta rama y su encargo nombran todo
esto, y no se listan:

| Tema | Documentos (recuento de líneas) |
|---|---|
| `gastar_pregunta` | `PROJECT_STATE.md` 1, ADR-0033 3, `knowledge/cases/fidelidad/README.md` 1, `KAPPA-UNA-PARTICION.md` 34, `PUERTA-POR-PREGUNTA.md` 3, `PREREGISTRO-INVENTARIO.md` 1, `HOLDOUT-EXPOSICIONES.md` 1, `docs/state/HISTORIA.md` 5, `docs/HANDOFF.md` 1, el encargo de `trabajo/kappa-una-particion` 8, `docs/runbooks/ERRORES-RECURRENTES.md` 1 (protegida) |
| `leer_fichero` (incluye su fallback) | `PROJECT_STATE.md` 1, ADR-0033 1, ADR-0041 2, ADR-0096 1, `KAPPA-UNA-PARTICION.md` 16, `PUERTA-POR-PREGUNTA.md` 4, `PREREGISTRO-INVENTARIO.md` 5, `docs/state/HISTORIA.md` 106, `docs/HANDOFF.md` 3, `docs/runbooks/ERRORES-RECURRENTES.md` 1 (protegida), y 1 o 2 en otros doce informes, encargos y anexos cerrados |
| el kappa de una ronda («una sola ronda», «solo en una ronda») | `docs/runbooks/ERRORES-RECURRENTES.md` 1 (protegida); ningún otro documento fuera de esta rama. `KAPPA-UNA-PARTICION.md` lo describe con otras palabras (en `main`, :488-505 y :519-520; F3 le inserta recuadros y desplaza esas líneas) |

Lo que estos documentos dicen y esta rama deja desfasado:

- En rutas permitidas, se corrige en F3:
  - ADR-0033 (D7);
  - el recuadro de `knowledge/cases/fidelidad/README.md` (D8);
  - `KAPPA-UNA-PARTICION.md`, con recuadros de corrección.
- En rutas protegidas, va a «Para la orden de cierre»:
  - `ERRORES-RECURRENTES.md:46` y `:153`;
  - ADR-0036 y ADR-0037, que esta rama no abre.
- Leído y sin desfase:
  - ADR-0041 (`:13-17` y `:78-82`, sin fechas: «la puerta lo rechaza siempre»; con D6 un retirado
    se sigue negando antes de `abrir`).
  - ADR-0096 «Impacto» (`:189-191`, sin fechas). Es la lista de pendientes del cierre de esa rama,
    y no da dueño al fallback. Queda dicho en la enmienda de D7.
  - `PREREGISTRO.md` (0.0.11).
  - Los informes cerrados de otras ramas no se tocan.

### Los tests nuevos contra el código de `main` (adelanto de la comparación)

Con los 134 casos nuevos en el árbol (11 funciones de test) y el `src/` de `main`, los 134 fallan.
Ninguno pasa con `main`.

| Motivo del fallo | Casos |
|---|---|
| «DID NOT RAISE HoldoutCerradoError» | 114 |
| `abrir` o `gastar_pregunta` llamados antes del error | 7 |
| `assert [] …` (la puerta sin motivo para un id repetido) | 4 |
| `IndexError` en `holdout.py:403` | 3 |
| el mensaje no casa | 2 |
| `assert False` | 1 |
| `RuntimeError` sin envolver | 1 |
| `OSError` sin envolver | 1 |
| el mensaje del error de parseo, sin el aviso de pregunta gastada | 1 |

La comparación de verdad, con clones desechables y test por test, es la de la skill
`comparar-con-main`, al final de la rama.

### El encargo frente al repo

El subagente `auditor-encargo` revisó 42 afirmaciones. 33 son ciertas, ninguna es incorrecta y 8
tienen matiz; la 0.0.2 no la pudo comprobar, porque hay que ejecutar. Encontró además 5 herencias
que el encargo no recoge. Así queda cada cosa:

- **Matiz 4, el tramo R5.** R5.1 no recoge este trabajo. Va a «Para la orden de cierre»:
  `docs/plan/` está protegido.
- **Matiz 9 y herencia 1, ADR-0096.** Su «Impacto» (`:189-191`) se leyó: no asigna el fallback a la
  rama de F26. Es la lista de pendientes del cierre de `trabajo/preregistro`, y no queda falsa.
  Tampoco hace falta ampliar el contrato. La enmienda de D7 lo nombra.
- **Matiz 19, el trailer.** `Fuente: ADR-0033` va en el commit de F3 aunque la guardia solo lo pida
  para `.yaml`.
- **Matiz 21, el test del repo real.** Ocupa 62-69; D6 no lo rompe (0.0.10, medido).
- **Matiz 25** es el matiz de la 0.0.4 (arriba).
- **Matiz 31** es la 0.0.10: medida y sin `calcular` en D4.
- **Matiz 32 y herencia 2, `PREREGISTRO.md:203-210`.** Se leyeron sin fechas y no quedan
  desfasadas. Se leyó hasta la 211, porque la frase de la 210 termina en la 211, que es la última
  del fichero (fila 11 de la 0.0).
- **Matiz 37, el recuento de tests.** `state check` cuenta funciones: cada commit de fase sube
  `PROJECT_STATE.md` en las funciones nuevas (F1, 5; F2, 3; F3, 3; de 2405 a 2416).
- **Herencia 3, los docstrings que D2 y D6 dejan falsos.** Se reescriben en F1 y F3.
- **Herencia 4, `test_import_contracts.py:221-223`.** Las llamadas nuevas a `etiquetas_de_registros`
  quedan dentro de `kappa_entre_sesiones`, en la función local que la lee, así que su docstring
  sigue siendo cierto.
- **Herencia 5.** Se usó la skill `fase-cero`.

El informe del auditor, tal cual:

> ## Auditoría del encargo · trabajo/puerta-antes-de-f26 · 2026-12-08
>
> Resumen: 42 afirmaciones. 41 comprobadas: 33 ciertas, ninguna incorrecta y 8 con matiz. Una no la pude comprobar (la 0.0.2). Hay 5 herencias que el encargo no recoge.
>
> Reglas respetadas:
> - `test_puerta_holdout.py` leído solo en 1-116 y 118-728.
> - ADR-0033 leído solo en 139-260. ADR-0096, solo en §4 y §5 (61-96) y en «Alternativas» (120-136). Del resto, solo recuentos con `grep -c` o `awk` sin imprimir nada.
> - `PREREGISTRO.md` leído solo en 22-28.
> - Nada bajo `knowledge/cases/holdout/`. No se imprimió ni una línea de ADR-0021, de ADR-0037 ni de `HOLDOUT-EXPOSICIONES.md`.
> - No ejecuté ningún test ni `kit kappa`.
> - El clasificador me negó imprimir las líneas de `docs/validation/PREREGISTRO-INVENTARIO.md` que nombran `leer_fichero`. No lo intenté de otra forma.
>
> ### Afirmaciones
>
> | # | Afirmación del encargo | Veredicto | Evidencia |
> |---|---|---|---|
> | 1 | Base: main en el commit de estado del cierre de F40h, el tag sobre su merge, la CI en verde y ninguna rama trabajo/, feature/ ni fix/ | CIERTA | main es `f373c298` y el tag `stable/F40h` está sobre `9ebdc0fa`. `gh run list` da `success` para `f373c298`. `git branch -a` y `ls-remote --heads` solo muestran main y esta rama. |
> | 2 | Tag previsto `stable/F40i-puerta-antes-de-f26` | CIERTA | `git tag -l "stable/F40*"` termina en F40h. |
> | 3 | PROJECT_STATE ronda los 24.580 bytes, el tope es 25.000 y hay PARADA si pasa de 24.900 | CIERTA | 24.585 bytes en main y 24.665 tras la apertura. `TOPE_BYTES = 25_000` en `test_project_state.py:21`. |
> | 4 | tramo: R5 | MATIZ | R5 es un tramo válido (`HOJA-DE-RUTA.md:474`; `contrato_rama.py:129-152`). La entrada con NA:G es R5.1 (:476-487), y su «Depende de» es «nada para lo que queda». Pero el «Qué es» de R5.1 no recoge este trabajo: solo «Queda: pedir febrero». Además, la NA F apunta a la entrada de julio (R4.7 y R4.10). El encargo no dice por qué esta rama va antes, aunque R4.7 y R4.10 esperan dependencias externas (:445 y :469). |
> | 5 | En `test_puerta_holdout.py`, el tramo del repo real es 39-119 y la 117 lleva un id real | CIERTA | `HISTORIA.md:26179-26184`. La 39 es `REPO =`, la 118 y la 119 están en blanco y la 120 es `def _git`. No hay diff con main. |
> | 6 | D1: dos deudas de PROJECT_STATE nombran la rama de F26 | CIERTA | `PROJECT_STATE.md:124` (el fallback de `leer_fichero`) y `:160` (`gastar_pregunta`). |
> | 7 | D1: ADR-0096 §4 pidió el arreglo de kappa en rama corta, antes de cualquier autorización de kappa | CIERTA | ADR-0096:61-64. |
> | 8 | D1: ADR-0096 descartó «no hacer nada hasta la primera autorización» | CIERTA | ADR-0096:129-130, opción 4(c). |
> | 9 | D1: «nada en ADR-0096 §4 y §5 ni en ADR-0033 obliga a hacerlos dentro de la rama de F26» | MATIZ | Dos citas en contra. ADR-0033:257-258 dice «lo arregla la rama del comando de F26 antes de añadir la primera»; D7 la sustituye, así que eso está cubierto. Además, ADR-0096 «Impacto» (sección desde :180) tiene una viñeta en :189-191 con «dueñ», «F26» y «comando de medida» en la 189, y «leer_fichero» y «fallback» en la 190. Esto sale de recuentos de `awk`, sin leer el texto. `HISTORIA.md:19435-19437` confirma que el dueño de «EL FALLBACK DE `leer_fichero`» se puso al cerrar `trabajo/preregistro`, la rama de ADR-0096. |
> | 10 | D1: §5 solo le reserva la primera línea de pregunta | CIERTA | ADR-0096:77-79. El hash de la spec es de otra rama (:81-83). |
> | 11 | D3: se cuenta con `_PREGUNTA.finditer` sobre el fichero entero | CIERTA | `holdout.py:171` y :183. |
> | 12 | D4: `test_el_valor_de_una_etiqueta_solo_se_lee_con_los_reservados_excluidos` vigila `etiquetas_de_registros(` | CIERTA | `test_import_contracts.py:218-234`. |
> | 13 | D5: los tests de hoy buscan la subcadena «ningun caso suyo tiene etiqueta» | CIERTA | `test_puerta_holdout.py:654` y :689. El mensaje de hoy dice «en {a} y {b}» (`paquete.py:1406`). |
> | 14 | D6: el README.md de la raíz del holdout hoy solo se lee con la autorización de holdout-1 | CIERTA | `holdout.py:400-403`: para `("README.md",)` llama a `abrir(..., RESERVADAS[0])`, y RESERVADAS[0] es holdout-1 (:57 y :64). |
> | 15 | D6: el docstring solo promete libres los README de cada partición | CIERTA | `holdout.py:377` y :389-391. |
> | 16 | D6: la comprobación de retirados va delante de `abrir` | CIERTA | `holdout.py:401-403`. |
> | 17 | D7: la enmienda va después de la del 2026-12-07 y antes de «Fecha / fase», y `## Estado` empieza por ACTIVE | CIERTA | Encabezados `## ` en 238, 260 (Fecha / fase) y 264 (Estado). `grep -c "^ACTIVE"` da 1. |
> | 18 | D8: el recuadro está hacia 51-56 y dice «queda una deuda con dueño (`gastar_pregunta`…)» | CIERTA | `knowledge/cases/fidelidad/README.md:51-56`. |
> | 19 | D8: el commit de F3 lleva el trailer «por tocar knowledge/cases/» | MATIZ | `CLAUDE.md` lo pide. La guardia es más estrecha: solo exige el trailer a `.yaml` y deja fuera `README.md` (`historial.py:33-47`). No hace daño ponerlo. |
> | 20 | D9: los cuatro ficheros del diagnóstico existen | CIERTA | `ls` de las cuatro rutas exactas (24381, 7733, 11824 y 6611 bytes). No leí su contenido. |
> | 21 | PARADA: el test del repo real está «hacia las líneas 62-71» y llama a `leer_fichero` | MATIZ | Ocupa 62-69; la 70 y la 71 están en blanco. Leyendo el código, D6 no lo rompe: `2/` va a `abrir(holdout-2)`, `1/README.md` sigue libre y `kit/config.yaml` da ValueError. Ningún llamador de producción puede romperse, porque no hay ninguno (fila 27). |
> | 22 | 0.0.1 | CIERTA | `holdout.py:95-98` usa solo `re.MULTILINE`. El dict de :171 se queda con la última línea de un id repetido. :356-373: comprueba con ese lector, parte con `splitlines`, hace `break` en la primera línea que casa, sustituye `f"estado: {ABIERTA}"` y escribe siempre (:372) sin releer. |
> | 23 | 0.0.2: 13 familias de línea | — | No comprobada; ver abajo. |
> | 24 | 0.0.3 | CIERTA | `paquete.py:1391-1395` cuenta la ronda a o la b. :1404 solo mira que la unión no esté vacía. :1413-1414 abre y gasta. Después falla en `kappa.py:95-100`. Lo midió F40g: `KAPPA-UNA-PARTICION.md:488-504`. |
> | 25 | 0.0.4: tras gastar falla por duplicados, por una etiqueta mal formada, por un caso de desarrollo en una sola ronda, por el nombre de una ronda o por `vistos.yaml` (estos dos tras calcular) | MATIZ | El orden es el que dice: `kappa.py:164-172`, :95-100, y después de :1429 vienen `fecha_de_sesion` (:1443 a :437) y `cargar_vistos` (:455 a :138). Pero ningún registro puede llevar un nombre de sesión inválido (`test_feedback.py:79`). Así que en main un nombre malo falla antes, en `calcular`, aunque igualmente después de gastar. |
> | 26 | 0.0.5 | CIERTA | `kappa.py:96-100` nombra las unidades `caso\|sesion`, también las de la partición abierta, porque no están en `excluir`. `cli.py:1858-1860` lo saca por stderr. |
> | 27 | 0.0.6 | CIERTA | `holdout.py:403`. Con `resto=()`, `resto[0]` da IndexError en :403. `grep -rl` en `src/` y `scripts/`: el único fichero fuera de la puerta que nombra `leer_fichero` es `ambiguedades.py:99`, y es un docstring. `abrir_caso` solo aparece en `holdout.py` y `test_retirados.py`. |
> | 28 | 0.0.7 | CIERTA | `PROJECT_STATE.md:124` y :160. `grep -ci ronda` sobre PROJECT_STATE da 0. |
> | 29 | 0.0.8 | CIERTA | ADR-0033:202-204 (dice literalmente «…pasa por `abrir`, incluida una `4/` que aparezca mañana») y :254-258. |
> | 30 | 0.0.9 | CIERTA | `test_import_contracts.py:227-234`: busca la presencia por fichero; no mira `excluir` ni cuántas llamadas hay. |
> | 31 | 0.0.10: desde la 120 ningún test rompe con D2, D3, D4 ni D6 | MATIZ | Leyendo los tests, con D2, D3 y D6 no rompe ninguno (:293-341, :436-445 y :460-483). Con D4 hay un riesgo. El test de :572-616 no tiene ningún caso de desarrollo: si «la parte de desarrollo se lea y case» se hace con `calcular`, salta «no hay unidades que comparar» (`kappa.py:101-102`) y la primera aserción, que espera HoldoutCerradoError, rompe. Hay que comparar los conjuntos de unidades. En `test_kit.py:818-821` (sin git) las comprobaciones previas pasan, porque :802 sale con 0. No ejecuté nada. |
> | 32 | 0.0.11 | MATIZ | Cero preguntas: lo afirma `test_puerta_holdout.py:57-59` sobre el fichero real, y la CI de main está en verde. Las líneas 22-28 siguen siendo ciertas. Pero `PREREGISTRO.md:203-210` nombra kappa dos veces (`grep -c`). El cierre de F40g mandó leerlas (`KAPPA-UNA-PARTICION.md:632`) y este encargo no las cubre. |
> | 33 | F1: que tras un gasto correcto se lea GASTADA ya lo afirma un test de hoy | CIERTA | `test_puerta_holdout.py:436-445`. |
> | 34 | F2: en main estos casos ya dan KitError después de gastar | CIERTA | `paquete.py:1430-1436`, :138 y :437. |
> | 35 | F2: «si `escribir_registro` no admite dos activos del mismo caso…» | CIERTA | Sí los admite: `test_kit.py:844-849` da «dos LABEL_CASE activos». |
> | 36 | F3: KAPPA-UNA-PARTICION.md cita el fallback en una línea que ya no es la suya | CIERTA | Lo cita en `holdout.py:331` (:121, :135) y en :395 (:384, :481, :949, :1018). Hoy está en :403, igual que en el tag F40g (`git show`). También :519-520 («su dueño no cambia») y :483 («es de la rama siguiente») dejan de ser ciertas. |
> | 37 | Cada commit con tests nuevos sube el recuento de PROJECT_STATE | MATIZ | `state check` cuenta funciones, no casos (`cli.py:130-138`): el parametrizado de las 13 familias cuenta como 1. |
> | 38 | Push como fix/; único fallo aceptado: `test_state_check_ok_on_real_repo` | CIERTA | Precedente en `HISTORIA.md:26153-26157`. |
> | 39 | La fila de HOLDOUT del día, antes del primer make check | CIERTA | `contrato_rama.py:15-18`. Hoy ya hay 1 fila con la fecha y la rama (`grep -c`). |
> | 40 | Las frases de ADR-0036 y ADR-0037 sobre el freno de kappa siguen siendo de la rama de F26 | CIERTA | `HISTORIA.md:26177-26178` (decisión 4 de F40g). Recuento: ADR-0036 nombra esas funciones 2 veces y ADR-0037, 1. |
> | 41 | `ERRORES-RECURRENTES.md` nombra las deudas y es ruta protegida | CIERTA | Patrón 3 en :46 (el fallback a holdout-1) y la fila de F40g en :153 (la ronda única y la lección b). |
> | 42 | `comparar-con-main` con clones desechables en D: | CIERTA | La skill pide `worktree add --detach` en una carpeta de un nivel en la raíz de un disco (`SKILL.md:23-31`). D: cumple. |
>
> ### Lo que el repo pide y el encargo no recoge
>
> | # | Qué | Dónde lo pide | Evidencia |
> |---|---|---|---|
> | 1 | ADR-0096 «Impacto» :189-191 probablemente da el fallback de `leer_fichero` a la rama del comando de F26. D1 mueve ese dueño, pero D7 solo enmienda ADR-0033. ADR-0096 no está en `rutas_permitidas` (tampoco está protegida, así que la cláusula del encargo permite añadirla), y la regla 3 me impide leerla. | `CLAUDE.md`: un desacuerdo con un ADR no se deja por escrito. `ERRORES-RECURRENTES.md:153`, lección b: el contrato permite desde el principio los documentos que describen el mecanismo. | Recuentos por línea de `awk` sobre 184-193. `HISTORIA.md:19435-19437`. |
> | 2 | `PREREGISTRO.md:203-210` nombra kappa, y D4 y D5 cambian lo que kappa hace antes de gastar. Está protegida: si queda desfasada, es PARADA. | La orden de cierre de F40g (`KAPPA-UNA-PARTICION.md:632`) mandó leer esas líneas. | `sed -n 203,210p \| grep -ci kappa` da 2; «gast» y «ronda» dan 0. |
> | 3 | Docstrings que D2 y D6 dejan falsos, en ficheros permitidos: `holdout.py:344-349` («HUECO LATENTE») y :389-391 («pasa por `abrir`… una `4/`»). | `CLAUDE.md`: «Nada afirma más de lo que su cita sostiene». | Leídos. |
> | 4 | El docstring de `test_import_contracts.py:221-223` dice «solo la llama `kappa_entre_sesiones`». Deja de ser cierto si D4 pone sus llamadas nuevas en otra función de `paquete.py`. | Lo mismo. | Leído. |
> | 5 | La skill `fase-cero` no se nombra, y el encargo tiene FASE 0. | `CLAUDE.md`, lista de skills. | — |
>
> ¿Bastan las `rutas_permitidas`? Para el código, los tests, ADR-0033, el README de fidelidad y KAPPA-UNA-PARTICION.md, sí. Pueden faltar:
> - ADR-0096 (herencia 1).
> - Un anexo para el guion de la 0.0.2.
> - `src/botsito/cases/kappa.py`, solo si D4 exige un contador que no parsee.
> - `PREREGISTRO.md` y el `README.md` de la raíz del holdout (que `PROJECT_STATE.md:167` describe) están protegidos. No pude comprobar si alguno describe lo que cambia D6.
>
> ### Comandos del encargo
>
> | # | Comando | Existe y se ejecuta así | Evidencia |
> |---|---|---|---|
> | 1 | `uv run botsito state check` | Sí | `cli.py:3176-3178` y :3627-3628 |
> | 2 | `uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py tests/contract/test_import_contracts.py -q` | Sí; existen los cuatro ficheros | `wc -l` |
> | 3 | `make check > make-check.log 2>&1` | Sí | `Makefile:82` |
> | 4 | `kit kappa --incluir-holdout` (prohibido sobre el repo real) | Existe y exige `--pregunta` y `--particion` | `cli.py:3306-3333` y :1834-1846 |
>
> ### Lo que no pude comprobar
>
> - **La 0.0.2 (las 13 familias).** Hace falta ejecutar `gastar_pregunta`, que escribe. Un matiz del código para la medida: `Path.read_text` (`holdout.py:150` y :353) lee con saltos universales, y `git show` también, por `subprocess` en modo texto (`historial.py:52-58`). Así, un `\r` suelto llega como `\n`: esa familia se comportaría como una línea partida, main reescribiría el fichero con LF y la puerta lo seguiría dando por commiteado. No lo medí.
> - **El texto de ADR-0096:189-191, de `PREREGISTRO.md:203-210` y de `knowledge/cases/holdout/README.md`.** Me lo impiden las reglas 3 y 4; solo tengo recuentos.
> - **`PREREGISTRO-INVENTARIO.md`.** El clasificador me negó imprimir sus líneas.
> - **Los tests.** No ejecuté ninguno: la 0.0.10 está juzgada leyendo. Tampoco leí la línea 117.
> - **Los bocetos de D9.** No leí su contenido.
> - **La guardia en el clon de main.** No probé si deja ejecutar el test de la rama copiado dentro del clon de main.
>
> ### Lo más grave
>
> D1 se apoya en que «nada en ADR-0096 §4 y §5 ni en ADR-0033» obliga a dejar los arreglos para la rama de F26. Eso es literalmente cierto, pero ADR-0096 tiene en su «Impacto» (:189-191, fuera de lo que se me deja leer) una viñeta con «dueñ», «F26», «comando de medida», «leer_fichero» y «fallback». Y `HISTORIA.md:19435-19437` dice que el dueño de esa deuda se puso al cerrar la rama de ADR-0096. Si esa viñeta asigna el fallback a la rama de F26:
> - D6 y el cambio de dueño dejarían ADR-0096 diciendo algo falso.
> - ADR-0096 no está en el contrato.
> - La enmienda de D7 solo toca ADR-0033.
>
> Antes de F3, la sesión debería leer ADR-0096:189-191 y, si lo confirma, ampliar el contrato o preguntar al consultor. También debería medir las líneas 203-210 de `PREREGISTRO.md`, que están protegidas. En lo técnico, el mayor riesgo es implementar D4 con `calcular`: rompería el test de `test_puerta_holdout.py:572-616`, que no tiene ningún caso de desarrollo.

### Guardias y clasificador en la fase 0

Ninguna negativa se rodeó. Cada una se resolvió por la vía que la propia regla indica:

- La guardia negó un pytest suelto de la carpeta de trabajo. Construía en `tmp_path` un
  `knowledge/cases/holdout/2/caso.yaml` sintético para medir la 0.0.6. Es la regla escrita en
  `CLAUDE.md`: «un guion que nombre una carpeta protegida se bloquea aunque no la abra». No es un
  falso positivo, y no se propone corregirla. La 0.0.6 se midió con los tests de F3, que viven en
  `tests/` y se ejecutan con pytest, como cualquier test de la rama.
- La guardia negó varios comandos por forma, que se repitieron como pide su mensaje:
  - comandos compuestos que ejecutan código detrás de otro;
  - un `for`;
  - una asignación con `$(...)`;
  - un `git -C` con ruta calculada en un guion;
  - `uv run --project`.
- El clasificador negó imprimir dos filas de `HOLDOUT-EXPOSICIONES.md`. No se leyeron: la fila del
  día se escribió con un guion que lee el fichero sin imprimirlo, busca la cabecera de la tabla y
  recorre sus filas para insertar la nueva tras la última; solo imprime el número de línea
  (corregido en la entrega: antes decía que solo miraba la cabecera y la última fila, y el guion
  se ejecutó sin ensayo en un clon, desviación 11). Al auditor le negó imprimir las líneas de `PREREGISTRO-INVENTARIO.md` que nombran
  `leer_fichero`, y aquí solo constan recuentos.

### Lo que no se pudo medir o decidir (fase 0)

- `kit kappa --incluir-holdout` sobre el repo real no se ejecutó: lo prohíbe el encargo. Todo kappa
  aquí es sintético.
- El texto de `knowledge/cases/holdout/README.md` (protegido; `PROJECT_STATE.md:167` lo describe) no
  se leyó. D6 lo deja negado sin `abrir`, y lo que diga de sí mismo queda sin comprobar. Va a «Para
  la orden de cierre».
- Un id repetido de OTRA pregunta no cierra la partición de la citada (D3, «solo el id citado»). El
  test `test_el_id_repetido_cierra_solo_su_pregunta` lo fija. Va a «Lo que esta enmienda NO cierra»
  de D7.

### Exposiciones

Ninguna. La fila del día en `HOLDOUT-EXPOSICIONES.md` declara lo que leen los `make check` de la
rama y que la rama no abre material.

### ¿PARADA?

No. Ninguno de los cuatro casos del encargo se da:

- **Una afirmación FALSA de la 0.0 que cambie una decisión.** Las 11 son CIERTAS, la 4 con un matiz
  que no cambia D4.
- **Un arreglo que obligue a debilitar un test o a tocar una ruta protegida.** Medido con el
  borrador: 250 en verde sin tocar un test de hoy, y ninguna ruta protegida.
- **El test del repo real (62-69) roto por D6.** Medido: en verde.
- **D6 rompe un llamador de producción.** No hay ninguno (0.1).

## F1 · `gastar_pregunta` y el id repetido (D2, D3)

Cambia `src/botsito/cases/holdout.py`. El cambio es el del borrador de la fase 0, sin D6.

- **Un lector, el de la puerta.** `_texto_como_lo_lee_la_puerta` es la lectura que
  `_commiteado_y_sin_cambios` ya hacía (`read_text(encoding="utf-8-sig")` y
  `replace("\r\n", "\n")`). La usan esa función y `gastar_pregunta`, para leer y para releer.
- **D2.** `gastar_pregunta` prepara el texto nuevo como hasta ahora: la primera línea que casa, con
  el literal `estado: ABIERTA` cambiado. Después:
  - lo lee con `preguntas_del_preregistro`, y si la pregunta no queda GASTADA lanza
    `HoldoutCerradoError` («no queda GASTADA») antes de escribir: el fichero queda byte a byte igual;
  - escribe y relee; si al releer no se lee GASTADA, lanza «quedo escrito … no se lee GASTADA: no se
    restaura (restaurarlo reabriria la pregunta) y no se ha leido nada»;
  - un `OSError` al escribir o releer sale como `HoldoutCerradoError`, con el texto del error y las
    mismas dos frases.

  Las líneas mal escritas no se arreglan: el mensaje pide corregir la línea a mano, lo que cambia el
  blob y pide una autorización nueva. El docstring del «HUECO LATENTE» se sustituye por lo que la
  función hace ahora.
- **D3.** En `motivos_de_cierre`, si el id que cita la autorización aparece más de una vez en el
  `PREREGISTRO.md` commiteado, la puerta queda cerrada con el motivo «la pregunta 'P1' esta
  declarada N veces». Se cuenta con `_PREGUNTA.finditer` sobre el fichero entero, así que cuentan
  también las formas partidas. Solo cuenta el id citado.

Tests nuevos, al final de `tests/unit/test_puerta_holdout.py` (5 funciones y 115 casos):

| Test | Qué afirma | Con el código de `main` |
|---|---|---|
| `test_gastar_niega_sin_escribir_una_pregunta_que_no_quedaria_gastada` (36 formas × LF, CRLF y BOM = 108) | la puerta la lee ABIERTA; `gastar_pregunta` lanza «no queda GASTADA» y los bytes no cambian | no lanza (DID NOT RAISE) |
| `test_gastar_relee_lo_escrito_y_lanza_si_no_se_lee_gastada` | con `write_text` sustituido por una escritura que no prende, lanza «no se lee GASTADA», con «no se restaura» y «no se ha leido nada» | no lanza |
| `test_gastar_envuelve_un_fallo_al_escribir_en_el_error_de_la_puerta` | un `OSError` al escribir sale como `HoldoutCerradoError` con su texto y las dos frases | sale el `OSError` crudo |
| `test_un_id_repetido_cierra_la_puerta_aunque_la_autorizacion_sea_buena` (4: la misma línea otra vez, GASTADA antes, otra partición antes, partida antes) | motivo «declarada 2 veces» y `abrir` lanza con él | sin motivo, y `abrir` abre |
| `test_el_id_repetido_cierra_solo_su_pregunta` | P1 dos veces cierra; P2 dos veces y P1 una no cierra la partición de P1 | la primera aserción falla (sin motivo) |

- **El tramo protegido.** Los tests van al final del fichero, sin tocar el tramo 39-119. La huella
  sha256 de 1-119 (`765ecb7d…`) y la de 39-119 (`02192409…`) son las de `main`, y la línea con la
  huella de la 117 sigue en la 117. Se midió sin imprimir nada, con `b"\n".join` de las líneas y
  sin el salto final. Con `sed -n 'A,Bp' | sha256sum` salen `6ba8db16…` y `747fa6bd…`, también
  iguales en la rama y en `main` (hallazgo A5 del revisor).
- **Los blancos Unicode.** Van escritos con `chr()` y sin ningún carácter invisible literal en el
  fichero (comprobado por punto de código).
- **Lo que no se reescribe.** Que tras un gasto correcto la pregunta se lea GASTADA ya lo afirmaba
  `test_gastar_conserva_la_particion_de_la_linea` de hoy (:436-445), y no se duplica.
- **Comprobaciones.** Los cuatro ficheros del contrato dan 231 casos en verde (12 + 42 + 171 + 6).
  `PROJECT_STATE.md` pasa de 2405 a 2410 funciones de test.

## F2 · Kappa antes de gastar (D4, D5)

Cambia `src/botsito/cases/paquete.py`, solo dentro de `kappa_entre_sesiones`; `cli.py` no cambia.

**D4.** Con `incluir_holdout`, antes de `abrir` y de `gastar_pregunta` se comprueba, en este orden:

1. **El nombre de las dos rondas** (`fecha_de_sesion`).
2. **`vistos.yaml`**, leído por `vistos_en_el_paquete` sin ningún día: que se pueda leer.
3. **Que la partición abierta tenga etiqueta** (la negativa de F40g, con su mensaje de D5).
4. **Que los casos con etiqueta de la abierta** (su `objetivo.id`, nunca su valor) **sean los mismos
   en las dos rondas, y uno solo activo por ronda.** Se cuentan y no se nombran: «holdout-2: 1 casos
   suyos tienen etiqueta solo en <a> y 0 solo en <b>…» y «… tienen mas de un LABEL_CASE activo en
   una misma ronda (1 en <a>, 0 en <b>)…».
5. **La parte de desarrollo.** Se lee con `etiquetas_de_registros` y todos los reservados en
   `excluir`, y sus unidades tienen que casar. Su valor es libre. No se usa `calcular`, que con una
   parte de desarrollo vacía daría «no hay unidades que comparar» (el riesgo que vio el auditor). El
   mensaje nombra las unidades de desarrollo que difieren, que no son reservadas.

Cada negativa termina en «la pregunta 'P1' ni se abre ni se gasta».

**La consecuencia que D4 acepta, escrita aquí como pide el encargo: un error de datos se anuncia
antes que una puerta cerrada.** Las cinco comprobaciones van de `paquete.py:1469` a `:1543`, y
`abrir` está en `:1544`. Si la puerta está cerrada (sin autorización, o con un motivo de cierre) y
además hay un error de datos, kappa da el error de datos. Corregido el dato, la siguiente ejecución
da la puerta cerrada. Ninguna de las dos abre ni gasta. Se sostiene en el orden del código; no hay un
test con las dos cosas a la vez, porque los de F2 firman `holdout-2` para P1 con la puerta abierta.

**D5.**
- El mensaje de F40g dice «ningun caso suyo tiene etiqueta en ninguna de las dos rondas (<a> ni
  <b>; …)», y conserva la subcadena que buscan T2 y T3.
- Tras gastar, la lectura, el cálculo y los avisos van en una función local, `leer_y_calcular`, y
  TODO error que salga de ahí se convierte en `KitError` con «La pregunta 'P1' YA SE GASTO al abrir
  holdout-2: docs/validation/PREREGISTRO.md queda escrito y sin commitear, y se commitea tal cual
  (no se restaura: restaurarlo reabriria la pregunta)…». Los errores de antes de escribir no lo
  llevan: ni los de D4, ni el de `abrir`, ni el «no queda GASTADA» de `gastar_pregunta`.
- La pista «(las etiquetas de los dias reservados no se leen sin abrir su holdout…)» ya no se pone
  cuando `incluir_holdout` está activo, porque ahí la abierta sí se leyó y la pista invitaría a
  pensar que no pasó nada. Sin `incluir_holdout` sale igual que en `main`.

Las cuatro llamadas a `etiquetas_de_registros(` están en `paquete.py`, dentro de
`kappa_entre_sesiones` (dos en `leer_y_calcular` y dos en la comprobación de desarrollo). Ningún
otro fichero de `src/` salvo `kappa.py` nombra esa función con paréntesis, así que el docstring de
`test_import_contracts.py:221-223` sigue siendo cierto.

Tests nuevos (3 funciones y 10 casos). Todos firman `holdout-2` para P1, y `abrir` y
`gastar_pregunta` de verdad quedan envueltos en un registrador de llamadas. Las etiquetas reservadas
son ILEGIBLES: si se leyeran, el error sería otro.

| Test | Qué afirma | Con el código de `main` |
|---|---|---|
| `test_kappa_niega_antes_de_abrir_y_de_gastar_sin_nombrar_ningun_caso_reservado` (7: la abierta solo en la ronda a; solo en la b; dos veces en una ronda; `vistos.yaml` ilegible; nombre de ronda inválido, pasado a la función; desarrollo en una sola ronda; desarrollo mal formado) | `KitError` con su aguja y «ni se abre ni se gasta»; ninguna llamada a `abrir` ni a `gastar_pregunta`; P1 sigue ABIERTA; el mensaje no nombra ningún caso reservado ni su día, y no dice «YA SE GASTO» | abre y gasta, y falla después |
| `test_kappa_sin_etiquetas_de_la_abierta_lo_dice_de_las_dos_rondas` | «ningun caso suyo tiene etiqueta en ninguna de las dos rondas», sin llamadas y con P1 ABIERTA | el mensaje dice «en <a> y <b>» |
| `test_kappa_un_fallo_despues_de_gastar_dice_que_la_pregunta_ya_se_gasto` (2: una etiqueta de la abierta mal formada; `calcular` sustituido por uno que lanza `RuntimeError`) | llamadas `abrir holdout-2` y `gastar P1`, P1 GASTADA, y el mensaje con «YA SE GASTO» y «se commitea tal cual» | el primero sale sin el aviso, y el segundo como `RuntimeError` crudo |

- **Lo que no cambia.** El duplicado se escribió con `escribir_registro` (lo admite si el contenido
  difiere, como dijo el auditor), no a mano. Los tests de hoy no se tocan.
- **Comprobaciones.** Los cuatro ficheros del contrato dan 241 casos en verde. `PROJECT_STATE.md`
  pasa de 2410 a 2413 funciones de test.

## F3 · `leer_fichero`, la enmienda de ADR-0033 y los recuadros (D6, D7, D8)

**D6** (`src/botsito/cases/holdout.py`, `leer_fichero`). Si la ruta resuelta no está dentro de una
partición de `CARPETAS_RESERVADAS`, se niega con `HoldoutCerradoError` sin llamar a `abrir`. Son la
carpeta misma, una carpeta desconocida y un fichero suelto en la raíz, el `README.md` de la raíz
incluido. El mensaje no repite la ruta: «lo que no esta dentro de ninguna particion conocida de
knowledge/cases/holdout (1/, 2/, 3/) no lo abre ninguna autorizacion…».

De una partición conocida, el `README.md` es libre. Lo demás pasa por la comprobación de retirados
y después por `abrir`, con `CARPETAS_RESERVADAS[resto[0]]`: `RESERVADAS[0]` ya no se usa. No se
mira si el fichero existe. El docstring dice lo que hace ahora y lo que hacía hasta esta rama.

**D7** (`docs/adr/0033-la-guarda-y-la-puerta-del-holdout.md`). La enmienda nueva, «Enmienda del
2026-12-08 (trabajo/puerta-antes-de-f26): la puerta, sin sus tres huecos, antes de la primera
pregunta», va después de la del 2026-12-07 y antes de «## Fecha / fase». Recoge:
- (1) lo que cierran D2 y D3, y que sustituye a la frase final de la enmienda del 2026-12-07;
- (2) lo que cambian D4 y D5;
- (3) que D6 sustituye a la letra del punto 7 de la del 2026-09-21, el `README.md` de la raíz
  incluido;
- los dueños, donde dice que la viñeta de ADR-0096 «Impacto» no da dueño y no se edita;
- «Lo que esta enmienda NO cierra», uno por uno:
  - un id repetido que no es el citado;
  - una etiqueta mal formada de la partición abierta;
  - que una línea mal escrita se pueda commitear;
  - lo que el README de la raíz dice de sí mismo, que no se leyó.

El cuerpo anterior no se edita (`git diff --numstat` de ADR-0033: 73 líneas añadidas y 0 quitadas),
y `## Estado` sigue siendo `ACTIVE`.

**D8** (`knowledge/cases/fidelidad/README.md`). El recuadro de las líneas 51-56 pasa a citar las
tres enmiendas, el id no repetido, `gastar_pregunta` y el kappa que comprueba antes de gastar. Ya no
dice «Queda una deuda con dueño». El commit lleva `Fuente: ADR-0033`.

**`KAPPA-UNA-PARTICION.md`.** Cinco recuadros de corrección, solo insertados: `git diff --numstat`
da 48 líneas añadidas y 0 quitadas (49 desde la corrección de A2 del revisor, desviación 12). Los
metió un guion que comprueba antes cada línea de anclaje, ensayado sobre una copia en la carpeta
de trabajo y con la raíz por argumento. Le faltó el clon de `git worktree add` que pide
`CLAUDE.md`; el ensayo en el clon se hizo después (desviación 11).
- Uno al principio, con lo que se cierra y las tres frases de dueños que dejan de ser ciertas.
- Uno junto a las viñetas «Leída y no gastada» y «Con un id repetido».
- Uno junto a la del fallback de `leer_fichero`.
- Uno junto a la de la ronda única.
- Uno tras la deuda propuesta en «Para la orden de cierre».

Los recuadros citan secciones y frases, no números de línea, porque insertarlos desplaza las
líneas. Sobre las citas viejas de `holdout.py:331` y `:395`, medido con `git show`: la `:331` era
la del `main` de antes de F40g (3da70faf), y en el tag F40g la línea es la `:403`.

Tests nuevos (3 funciones y 9 casos):

| Test | Qué afirma | Con el código de `main` |
|---|---|---|
| `test_lo_que_no_es_de_una_particion_conocida_no_lo_abre_la_autorizacion_de_holdout_1` (5: `4/caso.yaml`, `fidelidad-1/caso.yaml`, `01/caso.yaml`, `suelto.yaml`, `README.md`) | con P1 de `holdout-1` y su autorización válidas, se niega con «ninguna particion conocida» y `abrir` no se llama | los lee (DID NOT RAISE) |
| `test_la_carpeta_del_holdout_misma_se_niega_con_el_error_de_la_puerta` (3: la carpeta, `…/.` y `…/2/..`) | `HoldoutCerradoError` «ninguna particion conocida» | `IndexError` en `holdout.py:403` |
| `test_solo_son_libres_los_readme_de_cada_particion_y_un_retirado_sigue_negado` | sin autorización: el README de la raíz se niega sin `abrir`; los de `1/`, `2/` y `3/` se leen; un retirado de `2/` se niega con «no se abre nunca» antes de `abrir`; `3/otro.yaml` va a `abrir` con `holdout-3` | el README de la raíz se juzga con `holdout-1` («no se abre holdout-1 (P1)») |

- **El test del repo real (62-69) sigue en verde.** `2/<caso>.yaml` se niega con «holdout-2»,
  `1/README.md` es libre y `kit/config.yaml` da `ValueError`. Va dentro del tramo 39-119, que no se
  edita: las huellas sha256 son las de `main`.
- **Comprobaciones.** Los cuatro ficheros del contrato dan 250 casos en verde (12 + 42 + 190 + 6).
  `PROJECT_STATE.md` pasa de 2413 a 2416 funciones de test.

## Regresión contra `main` (2026-12-08, skill `comparar-con-main`)

Se hizo con el código de las tres fases ya commiteado (e43cdbd3), en dos clones desechables
desacoplados de toda rama, en `D:\pf`: `git worktree add --detach D:/pf/main main` (f373c298) y
`git worktree add --detach D:/pf/rama HEAD` (e43cdbd3). Cada uno llevaba su
`config/settings.local.toml` con `data` apuntando al `data/` real por ruta absoluta, sin copiar
ni descargar velas. Las salidas fueron a `D:\pf`, fuera de los dos clones.

**Qué se compara.** El encargo pide que cada test nuevo falle con el código de `main` por lo que
afirma. No hay ningún comando de `kit` ni de `fidelidad` que comparar byte a byte: la rama no
cambia `cli.py`, y `git diff --stat main..HEAD -- src/ tests/` da solo `holdout.py` (92),
`paquete.py` (215) y `tests/unit/test_puerta_holdout.py`, que crece 444 líneas sin quitar ninguna.
`test_kit.py`, `test_retirados.py` y `test_import_contracts.py` son los de `main`.

**Lectura de `data/`.** `kit check` y `fidelidad check` no escriben (`cli.py:1497` y `:1592`).
El único que escribe es `fidelidad anclar` (`escribir_anclas`, `cli.py:1640`), y ningún test de
estos cuatro ficheros lo ejecuta. Los tests del repo real
(`test_el_repo_real_retira_cinco_y_ninguna_salida_los_nombra` y el tramo 39-119 de
`test_puerta_holdout.py`) leen en los clones lo mismo que en cada `make check`, que ya declara la
fila del día de `HOLDOUT-EXPOSICIONES.md`. Su salida la captura pytest y no se imprimió.

**Comandos y su salida** (el clon de `main`, primero con su propio fichero de tests y después con
el de la rama copiado dentro, comprobado con `cmp`):

| Clon | Comando | Exit | Resultado |
|---|---|---|---|
| `main` | `uv run pytest tests/unit/test_puerta_holdout.py --co -p no:cacheprovider` | 0 | 56 tests |
| rama | el mismo | 0 | 190 tests |
| `main` con el test de la rama | `uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py tests/contract/test_import_contracts.py -p no:cacheprovider --tb=no -rf` | 1 | 134 failed, 116 passed |
| rama | el mismo | 0 | 250 passed |
| `main` con el test de la rama, otra vez | el mismo con `--tb=short` en vez de `--tb=no`, para tener el motivo de cada fallo | 1 | 134 failed, 116 passed |

La guardia negó `pytest -o addopts=` («cambia su configuracion»). No se rodeó: sin el `-q` propio,
el de `addopts` basta para que `--co` liste los ids.

**El contraste**
(`docs/validation/anexos/PUERTA-ANTES-DE-F26/comparar_fallos.py`, con la salida en
`comparar_fallos-salida.txt`). Trata los ids por conjuntos y enmascara toda fecha: hay 12 ids con
fecha, iguales en los dos lados, y no se imprimen. Escribe los ids sintéticos como
`fb_sintetico-`. El resultado:
- 134 tests nuevos y 0 quitados;
- fallan 134 en el clon de `main`;
- ningún test nuevo pasa con `main`, y ningún test de `main` falla;
- los 116 que pasan son los 56 de `main` y los 60 de los otros tres ficheros.

El motivo de cada fallo es la primera línea `E` de su traceback, agrupada por función:

| Función | Casos | Falla en `main` con |
|---|---|---|
| `test_gastar_niega_sin_escribir_una_pregunta_que_no_quedaria_gastada` | 108 | `DID NOT RAISE HoldoutCerradoError` |
| `test_gastar_relee_lo_escrito_y_lanza_si_no_se_lee_gastada` | 1 | `DID NOT RAISE HoldoutCerradoError` |
| `test_gastar_envuelve_un_fallo_al_escribir_en_el_error_de_la_puerta` | 1 | `OSError: disco lleno, simulado` (sale crudo) |
| `test_un_id_repetido_cierra_la_puerta_aunque_la_autorizacion_sea_buena` | 4 | `AssertionError: []` (ningún motivo de cierre) |
| `test_el_id_repetido_cierra_solo_su_pregunta` | 1 | `assert False` |
| `test_kappa_niega_antes_de_abrir_y_de_gastar_sin_nombrar_ningun_caso_reservado` | 7 | `assert ['abrir holdo..., 'gastar P1'] == []` (abre y gasta) |
| `test_kappa_sin_etiquetas_de_la_abierta_lo_dice_de_las_dos_rondas` | 1 | `Regex pattern did not match.` |
| `test_kappa_un_fallo_despues_de_gastar_dice_que_la_pregunta_ya_se_gasto` | 2 | el error de la etiqueta mal formada, sin el aviso; y `RuntimeError: fallo simulado despues de gastar`, crudo |
| `test_lo_que_no_es_de_una_particion_conocida_no_lo_abre_la_autorizacion_de_holdout_1` | 5 | `DID NOT RAISE HoldoutCerradoError` |
| `test_la_carpeta_del_holdout_misma_se_niega_con_el_error_de_la_puerta` | 3 | `IndexError: tuple index out of range` |
| `test_solo_son_libres_los_readme_de_cada_particion_y_un_retirado_sigue_negado` | 1 | `Regex pattern did not match.` |

Por motivo, el reparto es 114 `DID NOT RAISE`, 7, 4, 3, 2, 1, 1, 1 y 1: el mismo que midió la fase
0 con el borrador. Cada test falla por lo que afirma, ninguno por un error de montaje.

**Hashes de las salidas** (sha256, 16 primeras cifras). Ninguna es igual entre lados, y así tiene
que ser: son dos ejecuciones distintas, con lo que difiere declarado arriba.

| Fichero | sha256 |
|---|---|
| `ids-main.txt` (colección de `main`) | `c15b79fcaabea008` |
| `ids-rama.txt` (colección de la rama) | `bf00af723f0d7fd7` |
| `main-con-tests-rama.log` | `d5893d5c8e07022a` |
| `rama.log` | `1c03a91b00ce1ea3` |

**El repo real y origin, antes y después** (iguales):
- `git status --short` vacío;
- `git branch --list` da `main` y `trabajo/puerta-antes-de-f26`;
- 194 tags (el último, `stable/F40h-grabador-sin-bucle`);
- `git ls-remote --heads --tags origin`: 387 refs, la única cabeza es `main` (f373c298);
- `git worktree list` solo da el principal.

Antes de quitarlo, el fichero de tests del clon de `main` se devolvió a su versión con
`git checkout --`. Los dos `git worktree remove` fueron sin `--force`, y después vino
`git worktree prune`.

## El encargo, punto por punto

Commits: 4ec88c09 (apertura), 7220d8b3 (fase 0), 461a3e4b (F1), c7a0b10f (F2), e43cdbd3 (F3) y el
de este informe. Cada uno con su `make check` en verde y sellado; los de las fases dieron 4094
(fase 0), 4209 (F1), 4219 (F2) y 4228 (F3) casos en verde, más 6 xfailed.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama` sobre la base comprobada, con el sha de `main` en el informe | Hecho | «Base, comprobada con git al abrir»: `main` f373c298, el tag F40h sobre 9ebdc0fa, la CI en verde y ninguna otra rama |
| 2 | Tag previsto F40i, sin crearlo | Hecho | `git tag -l "stable/F40*"` termina en F40h; 194 tags antes y después de la comparación |
| 3 | `PROJECT_STATE.md` por debajo de 24.900 tras la apertura (PARADA si no) | Hecho | 24.665 bytes tras la apertura y ahora (24.585 en `main`); `Current Feature` en una línea |
| 4 | El contrato del encargo; lo que haga falta de más, en el commit de la fase 0 y dicho | Hecho | `contrato.yaml`, más `docs/validation/anexos/PUERTA-ANTES-DE-F26/` en 7220d8b3; `contrato_rama.py`: «23 ficheros dentro del contrato» con este commit |
| 5 | No se abre ningún holdout; ninguna línea de pregunta ni autorización; `PREREGISTRO.md` y el material, intactos | Hecho | `git diff --name-only main..HEAD`: ninguna ruta de `rutas_protegidas`; «Exposiciones: ninguna» |
| 6 | No se construye el comando de F26 y `abrir_caso` no se toca | Hecho | `cli.py` sin cambios; `git diff main..HEAD -- src/ \| grep -c abrir_caso` da 0 |
| 7 | El orden comprobar → gastar → leer, y una pregunta abre UNA partición | Hecho | `paquete.py:1544-1545`, y después la lectura; `abrir` sigue recibiendo la partición que nombra quien llama |
| 8 | Ninguna cifra ni ningún umbral | Hecho | ni `knowledge/spec/` ni el registro de parámetros cambian |
| 9 | Nada de material del trader: kits y pre-registros sintéticos; nunca `kit kappa --incluir-holdout` sobre el repo real | Hecho | los tests nuevos construyen todo en `tmp_path`; el único contacto con el repo real es el de los tests de `main` que ya lo tenían |
| 10 | ADR-0036 y ADR-0037 no se abren | Hecho | solo recuentos en la fase 0 |
| 11 | La línea 117: lecturas por tramos que no la tocan, sin grep que la imprima; el tramo 39-119 no se edita; el desplazamiento, medido por sha256 | Hecho | los tests van al final. Las huellas de 1-119 y 39-119 son las de `main` con los dos métodos: `765ecb7d…` y `02192409…` con `b"\n".join` de las líneas, sin el salto final (el guion de la sesión), y `6ba8db16…` y `747fa6bd…` con `sed -n 'A,Bp' \| sha256sum` (hallazgo A5 del revisor). La 117 sigue en la 117. Los recuentos sobre el fichero fueron con `grep -c` |
| 12 | El inventario de documentos por `grep -l` o `-c` | Hecho | 0.1, «Los documentos» |
| 13 | D1: los tres arreglos en esta rama | Hecho | F1, F2 y F3. Las dos deudas salen en el cierre («Para la orden de cierre», 1) |
| 14 | D2 | Hecho | F1; 110 casos |
| 15 | D3, solo el id citado, que va a «Lo que esta enmienda NO cierra» | Hecho | F1; 5 casos; la enmienda de D7 |
| 16 | D4, en su orden, contando sin nombrar, con `etiquetas_de_registros(` solo en `paquete.py`, y la consecuencia escrita en el informe | Hecho | F2; el recuento de `etiquetas_de_registros\(` en `src/` da 4 en `paquete.py` y 1 en `kappa.py`, que es su `def` (`kappa.py:135`). La consecuencia está en F2 y en el docstring (`paquete.py:1374`) |
| 17 | D5: «en ninguna de las dos rondas», y el aviso de «YA se gastó» en todo error posterior a gastar y en ninguno anterior | Hecho | F2; `test_kappa_niega_antes_…` afirma que ningún mensaje anterior dice «YA SE GASTO» |
| 18 | D6 | Hecho | F3; el test del repo real (62-69), en verde |
| 19 | D7 | Hecho | F3; `git diff --numstat` de ADR-0033: 73 añadidas y 0 quitadas; `## Estado` sigue siendo `ACTIVE` |
| 20 | D8, con `Fuente: ADR-0033` | Hecho | F3; `git log -1 --format='%(trailers)' e43cdbd3` da `Fuente: ADR-0033` |
| 21 | D9: de esa carpeta, solo los cuatro ficheros; sin `git apply`; el cambio, escrito a mano | Hecho | se leyeron en la fase 0 como propuesta y ninguno se aplicó |
| 22 | PARADA solo en sus cuatro casos | No se dio ninguno | fase 0, «¿PARADA?» |
| 23 | El auditor, con la regla de la 117, la del recuento y solo los tramos de ADR nombrados | Hecho | su informe, tal cual, en la fase 0 («Reglas respetadas») |
| 24 | 0.0: las 11 afirmaciones medidas en `main` | Hecho | 11 CIERTAS, 4 con matiz; la 0.0.2 con guion sintético en LF, CRLF y BOM |
| 25 | 0.1: el inventario | Hecho | fase 0 |
| 26 | Fase 0 en un commit con su `make check` | Hecho | 7220d8b3 |
| 27 | F1: el parametrizado de las 13 familias, con `write_bytes` donde hace falta | Hecho de otra forma (más fino) | las 13 familias en 36 formas concretas × LF, CRLF y BOM = 108 casos (desviación 2) |
| 28 | F1: la escritura que no prende lanza tras releer | Hecho | `test_gastar_relee_lo_escrito_…` |
| 29 | F1: un id repetido cierra la puerta aunque la autorización sea buena | Hecho | 4 casos, y uno más que no pidió el encargo (desviación 3) |
| 30 | Los tests de hoy no se debilitan | Hecho | el fichero de tests solo añade (444 líneas, 0 quitadas); los otros tres ficheros del contrato no cambian |
| 31 | F1, F2 y F3, un commit cada una con su `make check` | Hecho | 461a3e4b, c7a0b10f, e43cdbd3 |
| 32 | F2: la etiqueta en una sola ronda, en los dos sentidos | Hecho | 2 casos de `test_kappa_niega_antes_…` |
| 33 | F2: el duplicado de la abierta (si `escribir_registro` no lo admite, dicho y a mano) | Hecho | lo admite si el contenido difiere; escrito con `escribir_registro` |
| 34 | F2: `vistos.yaml` ilegible | Hecho | 1 caso |
| 35 | F2: el nombre de ronda inválido, pasado a la función | Hecho | 1 caso |
| 36 | F2: el mensaje «en ninguna de las dos rondas» | Hecho | `test_kappa_sin_etiquetas_de_la_abierta_…` |
| 37 | F2: un fallo posterior a gastar dice que la pregunta se gastó | Hecho | 2 casos |
| 38 | F2: ningún mensaje anterior a `abrir` nombra un caso de la partición, y un test lo afirma | Hecho | `test_kappa_niega_antes_…` (los 7 casos) |
| 39 | F3: las cuatro viñetas de tests | Hecho | 3 funciones y 9 casos |
| 40 | F3: la enmienda, el recuadro del README de fidelidad y los recuadros de `KAPPA-UNA-PARTICION.md` | Hecho | F3 |
| 41 | Comprobación contra `main` con clones en D:, cada test nuevo fallando por lo que afirma | Hecho | «Regresión contra `main`»: 134 de 134, por motivo |
| 42 | Push como `fix/` y la CI de Linux; único fallo aceptado `test_state_check_ok_on_real_repo` | Hecho para e43cdbd3 (run 48173661872, solo el fallo aceptado); el del último commit, en el mensaje final | «CI de Linux» |
| 43 | El revisor, con la regla de la 117 y el alcance del encargo | Hecho | una pasada sobre 13dcadad; su informe tal cual en el Anexo, y las respuestas en «Lo que se hizo con los hallazgos del revisor» |
| 44 | El informe con todo lo que pide el encargo | Hecho | este fichero |
| 45 | Cada commit con tests nuevos sube el recuento | Hecho | 2405 → 2410 → 2413 → 2416 |
| 46 | La fila de HOLDOUT de cada día, antes del primer `make check` | Hecho | un solo día, el 2026-12-08; `contrato_rama.py`: «G2: fila … del 2026-12-08 … estadiada» |
| 47 | El uso del plan al abrir y al entregar, preguntado a Aleks | Hecho, según la orden de cierre | al abrir, no medido (la medida del día, 10:52 de Lima: semana 59 %, sesión 22 %, Fable 63 %); al entregar, no medido («Uso del plan») |
| 48 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | `## Estado` |

## Desviaciones

1. **El contrato se amplió** con `docs/validation/anexos/PUERTA-ANTES-DE-F26/` en el commit de la
   fase 0, como permite el encargo.
2. **Las 13 familias son 36 formas.** Las familias con más de un miembro («otros blancos Unicode»,
   «partida en otros puntos», «separadores invisibles») se desdoblan en una forma por punto de
   código o por punto de corte. Por tres codificaciones dan 108 casos, y ninguno falta de lo que
   enumera la 0.0.2.
3. **Un test que el encargo no pidió**: `test_el_id_repetido_cierra_solo_su_pregunta` fija la otra
   mitad de D3, que un duplicado de otra pregunta no cierra la partición de la citada.
4. **El orden de D4, con la negativa de F40g dentro.** «Ningun caso suyo tiene etiqueta» va entre
   `vistos.yaml` y la comprobación de que la abierta tenga los mismos casos en las dos rondas: sin
   ningún caso no hay nada que comparar. La parte de desarrollo se comprueba comparando los
   conjuntos de unidades, no con `calcular`, por el riesgo que vio el auditor.
5. **Un cambio de mensaje que el encargo no pidió.** Con `incluir_holdout`, la pista «(las
   etiquetas de los dias reservados no se leen sin abrir su holdout…)» ya no se añade tras gastar,
   porque ahí la abierta sí se leyó. Sin `incluir_holdout`, sale como en `main` (F2, D5).
6. **Los recuadros de `KAPPA-UNA-PARTICION.md` citan secciones y frases**, no números de línea,
   porque insertarlos desplaza las líneas (F3).
7. **Los ids sintéticos de los anexos se escriben `fb_sintetico-`.** `knowledge validate` lee como
   cita cualquier cadena `fb-…` de `docs/` (fase 0 y «Regresión»).
8. **La comparación se apartó de la skill en cuatro cosas:**
   - las salidas fueron a `D:\pf`, junto a los clones y no dentro de cada uno;
   - `--co` se ejecutó sin `-q`, porque la guardia negó `-o addopts=`;
   - el clon de `main` se ejecutó dos veces, la segunda con `--tb=short` para tener los motivos;
   - no hubo comandos de `kit` ni de `fidelidad` que comparar byte a byte: la rama no cambia
     `cli.py`, y lo que se compara es qué tests fallan con `main` y por qué.
9. **La CI se adelantó.** El commit del código (e43cdbd3) se empujó a `fix/` antes de este commit
   del informe, para tener antes un fallo de Linux si lo hubiera. El run que cuenta es el del último
   commit.
10. **La 0.0.6 se midió con los tests de F3** y no con un pytest suelto, que negó la guardia (fase
    0, «Guardias y clasificador»).
11. **Los dos guiones que escribieron en el repo no se ensayaron en un clon de `git worktree add`**
    (hallazgo A1 del revisor; `CLAUDE.md`, «Ensayos aislados», regla 1). Los dos llevaban la raíz
    por argumento (regla 2), pero no cumplieron la regla 1:
    - `f3_recuadros.py`, el de los recuadros de `KAPPA-UNA-PARTICION.md` en F3, se ensayó sobre una
      copia suelta del fichero en la carpeta de trabajo y después se ejecutó sobre el repo;
    - `fila_holdout.py`, el de la fila del día de `HOLDOUT-EXPOSICIONES.md` en la apertura, se
      ejecutó directamente sobre el repo (raíz `.`), sin ensayo. El revisor no lo pudo saber; lo
      encontró la sesión en su transcripción al contestar A1.

    **Medido después, en un clon como manda la regla.** Los dos guiones se ejecutaron en
    `git worktree add --detach D:/pe main`, con la raíz `D:/pe`: `f3_recuadros.py` (sha256
    `f942b24c…`) y `fila_holdout.py` (`c5a7d323…`).
    - `KAPPA-UNA-PARTICION.md` sale byte a byte igual al de e43cdbd3 (`8c38fdf1…`).
    - `HOLDOUT-EXPOSICIONES.md` sale igual al de 4ec88c09 y al de HEAD (`be79dad2…`).
    - Se comparó por sha256, sin imprimir nada.

    Después, los dos ficheros del clon volvieron a su estado con `git checkout --`. El clon se quitó
    sin `--force`, y `git worktree prune`.
12. **El primer recuadro de `KAPPA-UNA-PARTICION.md` se corrigió tras el revisor** (hallazgo A2). La
    corrección toca solo líneas que esta rama había insertado. `git diff --numstat main` da ahora 49
    añadidas y 0 quitadas (eran 48).

## Lo que no se pudo medir o decidir

- **Kappa sobre el repo real.** `kit kappa --incluir-holdout` no se ejecutó, porque lo prohíbe el
  encargo. Todo kappa de la rama es sintético.
- **`knowledge/cases/holdout/README.md`, el de la raíz.** No se leyó, porque está protegido.
  - Con D6, la puerta ya no lo sirve con ninguna autorización.
  - `PROJECT_STATE.md:167` lo nombra como el documento que dice qué cuenta como abrir. Sigue siendo
    cierto, pero ahora se lee fuera de la puerta.
  - Lo que dice de sí mismo, sin comprobar.
- **La consecuencia de D4 con las dos cosas a la vez** (puerta cerrada y error de datos) se sostiene
  en el orden del código (`paquete.py:1469-1544`). Ningún test la junta.
- **Lo que la enmienda NO cierra.** Son las cuatro viñetas de D7:
  - un id repetido que no es el citado;
  - una etiqueta mal formada de la partición abierta, que solo se sabe leyéndola: falla tras
    gastar, con el aviso de D5;
  - una línea de pregunta mal escrita se puede commitear. La puerta la lee y `abrir` pasa, pero
    `gastar_pregunta` la niega antes de escribir y no se lee nada. Corregirla cambia el blob y pide
    una autorización nueva;
  - lo que el README de la raíz dice de sí mismo.
- **`PREREGISTRO-INVENTARIO.md`.** El clasificador le negó al auditor imprimir sus líneas; de él
  solo hay recuentos.

## Exposiciones

Ninguna en toda la rama. La única fila es la del 2026-12-08 en `HOLDOUT-EXPOSICIONES.md`: declara
lo que leen los `make check` y que la rama no abre material. La comparación leyó en los clones lo
mismo que un `make check` («Regresión contra `main`», «Lectura de `data/`»). El ensayo de la
desviación 11 hizo que `fila_holdout.py` leyera y reescribiera, en el clon, el
`HOLDOUT-EXPOSICIONES.md` de `main`, igual que en la apertura. El guion lee el fichero entero sin
imprimirlo, busca la cabecera de la tabla, recorre sus filas hasta la última e inserta la nueva
detrás (comprueba que la nueva tenga seis `|`). Solo imprime el número de línea. Se comparó por
sha256, sin imprimir nada.

## CI de Linux

`git push origin trabajo/puerta-antes-de-f26:refs/heads/fix/puerta-antes-de-f26` (la forma de
`RITUAL.md`; la rama local, sin tocar), a las 17:11 (hora local).

| run | commit | resultado |
|---|---|---|
| 48173661872 | e43cdbd3 (F3, el último del código) | `make check` sale con 2 por un único fallo, el aceptado: `1 failed, 4130 passed, 103 skipped in 466.96s`. Falla `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, con «ERROR: PROJECT_STATE declara la rama 'trabajo/puerta-antes-de-f26'; la rama actual es 'fix/puerta-antes-de-f26'» (`gh run view 48173661872 --log-failed`, filtrado a las líneas `FAILED`, el resumen y ese `ERROR`, con las fechas enmascaradas) |
| 48181756841 | 13dcadad (la comparación y el informe) | el mismo y único fallo aceptado: `1 failed, 4130 passed, 103 skipped in 357.43s`, `test_state_check_ok_on_real_repo` por el nombre `fix/` (lo mismo, filtrado y enmascarado) |

| 48190390712 | a362a74b (la entrega) | el mismo y único fallo aceptado: `1 failed, 4130 passed, 103 skipped in 452.12s`, `test_state_check_ok_on_real_repo` por el nombre `fix/` (lo mismo, filtrado y enmascarado) |

El commit del PASO 1 de la orden de cierre se empuja después de sellarse. Su run va al registro del
cierre, porque no puede ir en el commit que prueba.

## Para la orden de cierre

**1. Las dos líneas de Technical Debt que SALEN de `PROJECT_STATE.md`.** Las dos nombran como
dueña a la rama de F26, y esta rama las cierra (D1). `PROJECT_STATE.md:124`, 190 bytes con su
salto de línea:

```
- EL FALLBACK DE `leer_fichero` JUZGA UNA CARPETA DESCONOCIDA BAJO LA AUTORIZACION DE `holdout-1` (2026-09-21, rama de la puerta por pregunta). Dueño: la rama del comando de medida de F26.
```

`PROJECT_STATE.md:160`, 194 bytes con su salto de línea:

```
- `gastar_pregunta` no gasta una pregunta con el estado mal espaciado, partida en dos líneas o repetida: latente (KAPPA-UNA-PARTICION.md). Dueño: la rama de F26, antes de su primera pregunta.
```

Salen 384 bytes. Hoy son 24.665 en la rama, y sin esas dos líneas quedarían 24.281, antes de lo
demás que edite el cierre. El kappa de una ronda no tenía línea (0.0.7), así que no sale nada más.

**2. «No existe el comando que mida F26…» (`PROJECT_STATE.md:151`) y la Next Action G.**
- `:151` sigue siendo cierta: el comando no existe, y su dueño hereda la puerta de una partición por
  pregunta. Recomiendo no tocarla.
- G sigue siendo cierta. Propuesta opcional, de unos 70 bytes: tras «…y nombra quien llama
  (F40g)», añadir «; desde F40i, sin los tres huecos de PUERTA-ANTES-DE-F26.md». Su «Falta, con
  dueño» no cambia: la primera pregunta sigue siendo de la rama del comando de F26.

**3. R5.1 de `docs/plan/HOJA-DE-RUTA.md`** (protegida; `:476-487`). Su «Qué es» no recoge este
trabajo (matiz 4 del auditor). Propuesta: tras «(HECHO en `trabajo/kappa-una-particion`: la línea
de la pregunta la escribe, y quien llama la nombra).», añadir «Sin sus tres huecos (HECHO en
`trabajo/puerta-antes-de-f26`: `gastar_pregunta` y el id repetido, kappa antes de gastar,
`leer_fichero` sin fallback).». «Queda», «Depende de» y «Hecho cuando» no cambian. No nombra
letras de la Next Action.

**4. Textos de rutas protegidas que quedan desfasados.**
- **`docs/runbooks/ERRORES-RECURRENTES.md:46`**, el patrón 3, dice en presente que
  `CARPETAS_RESERVADAS` «convive con un fallback a `holdout-1` que es una enumeracion con agujero».
  Desde F3 no hay fallback: `leer_fichero` niega por defecto, que es el arreglo que el propio patrón
  prescribe. Propuesta: que la fila de esta rama, que escribe `cerrar-rama`, lo diga, o un recuadro
  junto a esa frase.
- **`ERRORES-RECURRENTES.md:153`**, la fila de `trabajo/kappa-una-particion`. Es historia y no se
  edita. Lo que deja como deuda tiene dueño y cierre en esta rama: A1 y B2 (D2 y D3) y el kappa de
  una sola ronda (D4). Que lo diga la fila de esta rama.
- **ADR-0036 y ADR-0037.** Sus frases sobre el freno de kappa (2 y 1 líneas, por recuento) siguen
  siendo de la rama de F26, como dice el encargo. No se abrieron, y no se sabe si D4 y D5 las
  desfasan.
- **`knowledge/cases/holdout/README.md`.** Sin leer (arriba).
- **Sin desfase:** `PREREGISTRO.md` (22-28 y 203-211, fase 0), ADR-0096 «Impacto» (189-191) y
  ADR-0041.

**5. El recuento de tests.** `PROJECT_STATE.md` dice 2416 funciones de test (2405 en `main`; +11:
5, 3 y 3). `make check` de F3: 4228 en verde y 6 xfailed (4094 en la fase 0; +134).

**6. Para la fila de esta rama en `ERRORES-RECURRENTES.md`** (la escribe `cerrar-rama`):
- **Lo que encontró el revisor.** A1 (bloquea): dos guiones que escribían en el repo, sin ensayo
  en un clon de `git worktree add`: uno ensayado sobre una copia suelta, el otro sin ensayo.
- **La lección.** Un guion que escribe se ensaya en el clon AUNQUE sea corto, solo inserte y
  compruebe sus anclajes. La regla 2 (la raíz por argumento) no sustituye a la 1. Y el ensayo hecho
  después en el clon, comparando por sha256 con lo commiteado, es la forma de comprobar lo que ya
  se ejecutó.
- **A2 (importa).** Un recuadro que dice «esa rama» y cita una línea de código tiene que nombrar el
  `main` por su sha: en un recuadro, «esa rama» es la que lo escribe.
- **Lo que deja.** El patrón 3 de `:46` gana su arreglo: el fallback a `holdout-1` ya no existe.

## Uso del plan

Lo fija la orden de cierre (PASO 1):
- **Al abrir:** no se midió. La medida del día, a las 10:52 de Lima, dio semana 59 %, sesión 22 % y
  Fable 63 % de su cuota.
- **Al entregar:** no medido. Aleks no escribió nada debajo de la orden.

## Lo que se hizo con los hallazgos del revisor

El informe del revisor, tal cual, va en el Anexo. No se retira nada: no cita ningún tramo no
citable ni ninguna fecha reservada.

| # | Gravedad | Qué se hizo |
|---|---|---|
| A1 | bloquea | **Aceptado, declarado y medido.** Desviación 11. La sesión encontró además un segundo caso: `fila_holdout.py`, sin ensayo. Los dos guiones, ejecutados después en un clon `git worktree add --detach D:/pe main`, dan byte a byte lo commiteado (sha256). No hay nada que repetir en el repo: el resultado está probado igual al que da el ensayo correcto. La lección va a «Para la orden de cierre», punto 6 |
| A2 | importa | **Corregido** en `KAPPA-UNA-PARTICION.md`, dentro del recuadro que esta rama insertó. Ahora dice «la línea en el `main` de antes de `trabajo/kappa-una-particion` (3da70faf)… En el tag F40g, y en el `main` de antes de `trabajo/puerta-antes-de-f26` (f373c298), es la `:403`». Medido con `git show <sha>:src/botsito/cases/holdout.py \| grep -n 'RESERVADAS\[0\]'`: 331 en 3da70faf y 403 en f373c298. `git diff --numstat main` de ese fichero: 49 y 0 (desviación 12) |
| A3 | menor | **Unificado.** La frase de la 210 termina en la 211, que es la última línea del fichero, así que el texto propio dice 203-211, con la nota en «El encargo frente al repo». Las citas del auditor, dentro de su informe, quedan tal cual |
| A4 | menor | **Se mantiene.** La línea de PLANTILLA es la convención de `abrir-rama` (paso 4). Los informes cerrados la conservan: `KAPPA-UNA-PARTICION.md`, `GRABADOR-SIN-BUCLE.md` y `RECORTE-ESTADO-2026-12.md` la llevan en sus primeros 600 caracteres. Su texto ya dice el estado final |
| A5 | menor | **Corregido.** F1 y la fila 11 de «El encargo, punto por punto» dicen ahora los dos métodos y sus huellas: `b"\n".join` sin el salto final (`765ecb7d…` y `02192409…`) y `sed -n 'A,Bp' \| sha256sum` (`6ba8db16…` y `747fa6bd…`). Los dos dan lo mismo en la rama que en `main`, medido otra vez por la sesión |

**«Lo que no pude comprobar» del revisor.**
- **`vistos.yaml` antes de `abrir`.** No es un hallazgo, como dice el revisor. Un error de
  `vistos.yaml` puede repetir un día de ese fichero, y ese mensaje es el mismo que da `main` en
  kappa sin holdout y en cualquier comando que lo lea, sin ninguna puerta. D4 solo lo adelanta
  a antes de gastar.
- **El guion de la fila de HOLDOUT.** Contestado en A1: se ejecutó sin ensayo, y el ensayo hecho
  después en el clon da el mismo fichero.
- **Lo demás** (lo ejecutado fuera del repo, el sello de los commits anteriores y el detalle del
  run 48173661872) queda en el informe y en los logs de la CI.

## Anexo · El informe del subagente `revisor` (entrega, 2026-12-08)

Una pasada, sobre 13dcadad, con la regla de la línea 117 y el alcance del encargo en su mensaje.
Tal cual:

## Informe del revisor · trabajo/puerta-antes-de-f26 · 2026-12-08

Revisado: HEAD 13dcadad, con el árbol limpio, contra la base `main` f373c298 (`git merge-base main HEAD` = `git rev-parse main`). Commits: 4ec88c09, 7220d8b3, 461a3e4b, c7a0b10f, e43cdbd3 y 13dcadad.

Este informe no está todavía en 13dcadad, y es lo esperado: va en el commit siguiente con las respuestas (fila 43 de «El encargo, punto por punto», `PUERTA-ANTES-DE-F26.md:641`). No es un hallazgo.

### Eje (a) · Reglas de la casa

Resumen: 1 bloquea, 1 importa, 3 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| A1 | bloquea | **Un guion que escribe se ensayó sobre una copia suelta, y no se declara como desviación.** Los cinco recuadros de `KAPPA-UNA-PARTICION.md` los insertó un guion «ensayado sobre una copia en la carpeta de trabajo». `CLAUDE.md` exige ensayarlo en un clon desechable de `git worktree add`, «no con copias sueltas de ficheros». La raíz sí iba por argumento (regla 2), pero la regla 1 es otra. «Desviaciones» (1-10) no lo recoge. El resultado en el árbol está bien: `git diff --numstat` da 48 líneas añadidas y 0 quitadas, y no hay ningún CR. Así que el arreglo es declararlo, no repetirlo: una desviación con lo que se hizo y por qué el resultado está intacto, y su línea en «Para la orden de cierre», para `ERRORES-RECURRENTES.md`. | `PUERTA-ANTES-DE-F26.md:479-481`: «Los metió un guion que comprueba antes cada línea de anclaje, ensayado sobre una copia en la carpeta de trabajo y con la raíz por argumento.» `CLAUDE.md:68`: «Un script que escribe archivos se ensaya en un clon desechable creado con `git worktree add` en un directorio temporal, no con copias sueltas de ficheros.» |
| A2 | importa | **El primer recuadro de `KAPPA-UNA-PARTICION.md` atribuye una línea de código al `main` equivocado.** Dice que `holdout.py:331` es «la línea en el `main` de antes de esa rama», y en ese recuadro «esa rama» es `trabajo/puerta-antes-de-f26`. En ese `main` (f373c298), la `:331` es `def gastar_pregunta` y el fallback está en la `:403`. La `:331` es la de 3da70faf, el `main` de antes de F40g, que es lo que dice bien el propio informe de la rama. Hay que corregirlo antes del merge: cuando ese recuadro esté en `main`, solo se podrá corregir con otro recuadro. | `KAPPA-UNA-PARTICION.md:31`. `git show 3da70faf:src/botsito/cases/holdout.py \| grep -n "RESERVADAS\[0\]"` da `331:`; lo mismo sobre `f373c298` y sobre `stable/F40g-kappa-una-particion` da `403:`. `git show main:src/botsito/cases/holdout.py \| grep -n "^def gastar_pregunta"` da `331:`. El informe acierta en `PUERTA-ANTES-DE-F26.md:489-490`. |
| A3 | menor | **Dos rangos distintos para el mismo tramo de `PREREGISTRO.md`.** La fila 11 de la 0.0 dice «Las 203-211». El resto del informe dice 203-210. | `PUERTA-ANTES-DE-F26.md:77` frente a `:183` y `:767`. |
| A4 | menor | **Queda la palabra «PLANTILLA:» en la cabecera de un informe ya terminado.** | `PUERTA-ANTES-DE-F26.md:3`. |
| A5 | menor | **Las huellas del tramo protegido no dicen con qué método se calcularon.** Con la orden que nombra el encargo (`sed -n 'A,Bp' \| sha256sum`) salen 6ba8db16… (1-119) y 747fa6bd… (39-119), iguales en la rama y en `main`. Los `765ecb7d…` y `02192409…` del informe salen con `'\n'.join` de las líneas, sin el salto final. Lo que afirma el informe (que son las de `main`) es cierto; solo falta decir el método. | `PUERTA-ANTES-DE-F26.md:378` y `:609`. Mis medidas: `sed -n '39,119p' tests/unit/test_puerta_holdout.py \| sha256sum` y lo mismo sobre `git show main:…` dan `747fa6bd…` las dos veces; con `uv run python -c` (join con `\n`) salen `02192409` y `765ecb7d`. |

Comprobado sin hallazgos:
1. **El contrato.**
   - `uv run python scripts/contrato_rama.py`, tal cual: «CONTRATO: 23 ficheros dentro del contrato de trabajo/puerta-antes-de-f26 (riesgo medio, artefacto docs/validation/PUERTA-ANTES-DE-F26.md, tramo 'R5', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-08 para trabajo/puerta-antes-de-f26, estadiada». Exit 0.
   - `uv run botsito state check`: «OK: rama 'trabajo/puerta-antes-de-f26' …», exit 0.
   - El pytest de las comprobaciones, con `-q -p no:cacheprovider`: exit 0 y sin fallos. Con el `-q` doble no sale la línea de resumen. Contados con `--co -q … \| grep -v "::"`: 12 + 42 + 190 + 6 = 250 casos.
   - `make check` no lo ejecuté. Su `make-check.log` dice `SELLO: make check en verde sobre el arbol 7564d55b…`, y ese es el árbol de 13dcadad (`git rev-parse 13dcadad^{tree}`). También dice `4228 passed, 6 xfailed` y `PICO DE MEMORIA … 583 MiB`. El único «failed» del log es el de «xfailed».
2. **El trailer `Fuente:`.** El único commit que toca `knowledge/cases/` es e43cdbd3, y lleva `Fuente: ADR-0033` en el cuerpo. ADR-0033 existe. Ningún commit toca `knowledge/spec/`.
3. **El holdout y el material.**
   - Nada bajo `knowledge/cases/holdout/`.
   - El informe no cuenta la lectura de ningún libro, imagen, fotograma ni transcripción.
   - La fila del día está en 4ec88c09, antes del primer `make check`. Añade 1 línea y no quita ninguna. Por recuento, nombra la rama y el 2026-12-08, no lleva otra fecha y menciona el diagnóstico, lo sintético, los ADR y `make check`.
4. **Los regímenes de cambio.** El diff no toca `knowledge/evidence`, `knowledge/feedback`, `data/manifests`, las transcripciones, los fotogramas ni `libros.yaml`.
5. **Las ambigüedades.** No cambian.
6. **Los ADR.** El `## Estado` de ADR-0033 sigue en `ACTIVE` (`:339`). La enmienda nueva (`:260`) va entre la de F40g (`:238`) y «Fecha / fase» (`:333`). `git diff --numstat` da 73 líneas añadidas y 0 quitadas.
7. **Los informes cerrados.** `KAPPA-UNA-PARTICION.md` da 48 líneas añadidas y 0 quitadas: solo recuadros `>`, cada uno con fecha y rama.
8. **Las tres guardias de una `cita`.** No aplica: ningún sitio nuevo con `cita`.
9. **Lo demás de `CLAUDE.md`.**
   - Ninguna cifra en la forma ejecutable, y `knowledge/spec` no cambia.
   - El informe existe y termina en «Rama lista para revisión, NO cerrada.» (`:784`).
   - `PROJECT_STATE.md` tiene 24.665 bytes.
   - El Archivo 103 es el `PROJECT_STATE.md` de `main` entero: el sha256 de las 180 últimas líneas de HISTORIA es igual al de `git show main:PROJECT_STATE.md` (e630f6b3…).
   - Ningún fichero de la rama lleva CR.
   - Citas comprobadas contra su fuente, todas bien:
     - `PROJECT_STATE.md:124` y `:160`: el texto y sus bytes, 190 y 194;
     - `paquete.py:1544` (`abrir`);
     - `test_import_contracts.py:218-234`, con 4 llamadas en `paquete.py` y 1 en `kappa.py`, que es su `def`;
     - `cli.py:1858-1860`, que escribe en stderr;
     - las líneas de `main` de la 0.0.1 (`holdout.py:95`, `:154-171`, `:331`, `:372`);
     - la viñeta «Pendiente con dueño» de ADR-0096 «Impacto», que no nombra dueño;
     - `PREREGISTRO.md` 22-28 y 203-210, que no quedan desfasadas;
     - `ERRORES-RECURRENTES.md:46` y `:153`, por recuento;
     - la tabla de la 0.0.2 contra su anexo: 144 filas de las familias 1-12, las 144 con «gastar no lanza» y ABIERTA después, 111 con «bytes cambian»; con el borrador, 172 filas con «bytes iguales» y ninguna «no lanza». El `holdout.py` commiteado tiene el sha256 del borrador medido (`2dded5cc…`).
   - La negativa de la guardia al pytest suelto y la 0.0.6 medida con los tests de F3 están declaradas (Desviación 10). No lo cuento como rodear la guardia: esos tests los pide F3 y viven en `tests/`, como cualquier test de la rama.
10. **La afirmación de los items de evidencia nuevos.** La rama no añade ninguno.

### Eje (b) · Encargo

Resumen: 0 bloquea, 0 importa, 0 menor. Requisitos: 49 hechos y 2 hechos de otra forma, los dos declarados; 0 parciales y 0 no hechos. Queda 1 pendiente esperado (el revisor) y 1 que está declarado pero no se puede comprobar.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Base: `main` en el estado del cierre de F40h, el tag sobre su merge y ninguna otra rama; el sha de `main` en el informe | Hecho | `PUERTA-ANTES-DE-F26.md:8-24`. `git rev-parse "stable/F40h-grabador-sin-bucle^{commit}" main^1` da 9ebdc0fa las dos veces. |
| 2 | El tag F40i, previsto y sin crear | Hecho | `git tag -l "stable/F40i*" \| wc -l` da 0. |
| 3 | `PROJECT_STATE.md` por debajo de 24.900 tras la apertura, y `Current Feature` corto | Hecho | `wc -c` da 24.665; `Current Feature` ocupa una línea. |
| 4 | El contrato; lo que haga falta de más, en la fase 0 y dicho | Hecho | `contrato.yaml:10` (los anexos) entra en 7220d8b3; Desviación 1. |
| 5 | No se abre ningún holdout; ninguna línea de pregunta ni autorización; `PREREGISTRO.md` y el material, intactos | Hecho | 0 rutas protegidas en `git diff --name-only main...HEAD`; `git diff --quiet main...HEAD -- docs/validation/PREREGISTRO.md` sale con 0. |
| 6 | No se construye el comando de F26, y `abrir_caso` no se toca | Hecho | `cli.py` sin diff; `git diff main...HEAD -- src/ \| grep -c abrir_caso` da 0. |
| 7 | El orden comprobar → gastar → leer, y una pregunta abre UNA partición | Hecho | `paquete.py:1544-1545`, y después `leer_y_calcular`. `holdout.py:310-315`, sin cambios. |
| 8 | Ninguna cifra ni ningún umbral | Hecho | `knowledge/spec` sin diff; `make check` en verde. |
| 9 | Los tests nuevos, con kits y pre-registros sintéticos | Hecho | En `test_puerta_holdout.py:729-1172`: 0 `REPO` y 31 `tmp_path`. Los anexos trabajan en directorios temporales. |
| 10 | Nunca `kit kappa --incluir-holdout` sobre el repo real; ADR-0036 y ADR-0037 sin abrir; de la carpeta del diagnóstico, solo los cuatro ficheros y sin `git apply` (D9) | Declarado; no comprobable | `PUERTA-ANTES-DE-F26.md:11-12`, `:37-39`, `:608` y `:619`. No deja rastro en el repo. |
| 11 | El tramo 39-119 no se edita, y el desplazamiento se mide por sha256 | Hecho | El sha256 del tramo es igual en la rama y en `main` (747fa6bd…); el fichero de tests da 444 líneas añadidas y 0 quitadas. |
| 12 | El inventario, por `grep -l` o `-c` | Hecho | `PUERTA-ANTES-DE-F26.md:106-145`. |
| 13 | D1 | Hecho | F1 a F3. Las dos líneas de Technical Debt, en «Para la orden de cierre» (`:723-738`). |
| 14 | D2 | Hecho | `holdout.py:401-423`. |
| 15 | D3, solo para el id citado, y su límite en «NO cierra» | Hecho | `holdout.py:285-293`; ADR-0033 `:319-322`. |
| 16 | D4, en su orden y contando sin nombrar | Hecho de otra forma (declarado) | `paquete.py:1466-1543`. La negativa de F40g va entre `vistos.yaml` y la comparación, y la parte de desarrollo se comprueba sin `calcular` (Desviación 4). |
| 17 | D4: `etiquetas_de_registros(` solo en `paquete.py` | Hecho | `grep -rc` da 4 en `paquete.py` y 1 en `kappa.py`, que es su `def`. |
| 18 | D4: la consecuencia, escrita en el informe | Hecho | `PUERTA-ANTES-DE-F26.md:407-412`; docstring en `paquete.py:1374`. |
| 19 | D5: «en ninguna de las dos rondas», conservando la subcadena | Hecho | `paquete.py:1485`. Los tests de hoy que la buscan (`:654` y `:689`), en verde. |
| 20 | D5: el aviso de «YA se gastó» en todo error posterior a gastar, y en ninguno anterior | Hecho | `paquete.py:1554-1556`; `test_puerta_holdout.py:1010` y `:1029`. |
| 21 | D6 | Hecho | `holdout.py:456-467`. |
| 22 | D7 | Hecho | ADR-0033 `:260-332`: 73 líneas añadidas y 0 quitadas; el Estado sigue en ACTIVE. |
| 23 | D8, en el commit de F3 y con `Fuente: ADR-0033` | Hecho | El diff del README cambia solo el recuadro; el trailer está en el cuerpo de e43cdbd3. |
| 24 | PARADA solo en sus cuatro casos | Hecho (no se dio ninguno) | `PUERTA-ANTES-DE-F26.md:332-341`. |
| 25 | El auditor, con la regla de la 117, la del recuento y los tramos de ADR | Hecho | `PUERTA-ANTES-DE-F26.md:198-204`. |
| 26 | 0.0: las 11 afirmaciones, y la 0.0.2 con guion sintético en LF, CRLF y BOM | Hecho | `PUERTA-ANTES-DE-F26.md:65-104`; contrastada con su anexo (eje (a), 9). |
| 27 | 0.0.10: los tests con el borrador y las líneas 60-75 | Hecho | `PUERTA-ANTES-DE-F26.md:76`. Leí `test_puerta_holdout.py:62-69`: pide lo que dice el informe. |
| 28 | 0.1, y lo de rutas protegidas a «Para la orden de cierre» | Hecho | `PUERTA-ANTES-DE-F26.md:106-145` y `:754-768`. |
| 29 | La fase 0, un commit con su `make check` | Hecho | 7220d8b3. |
| 30 | F1: el parametrizado de las 13 familias, con `write_bytes` | Hecho de otra forma (declarado) | `test_puerta_holdout.py:750-807`: 36 formas en LF, CRLF y BOM, 108 casos (Desviación 2). |
| 31 | F1: la escritura que no prende lanza tras releer | Hecho | `test_puerta_holdout.py:810-822`. |
| 32 | F1: un id repetido cierra la puerta con una autorización válida | Hecho | `test_puerta_holdout.py:842-864`. |
| 33 | Los tests de hoy no se debilitan | Hecho | Punto 5 del alcance, abajo. |
| 34 | F1, F2 y F3, un commit cada una con su `make check` | Hecho | 461a3e4b, c7a0b10f y e43cdbd3. |
| 35 | F2: la abierta en una sola ronda, en los dos sentidos | Hecho | `test_puerta_holdout.py:937-950`. |
| 36 | F2: el duplicado de un caso de la abierta | Hecho | `test_puerta_holdout.py:951-957`; `escribir_registro` lo admite (`PUERTA-ANTES-DE-F26.md:441-442`). |
| 37 | F2: `vistos.yaml` ilegible | Hecho | `test_puerta_holdout.py:958`. |
| 38 | F2: un nombre de ronda inválido, pasado a la función | Hecho | `test_puerta_holdout.py:959` y `:1001-1003`. |
| 39 | F2: el mensaje «en ninguna de las dos rondas» | Hecho | `test_puerta_holdout.py:1013-1029`. |
| 40 | F2: un fallo posterior a gastar dice que la pregunta se gastó | Hecho | `test_puerta_holdout.py:1032-1062`. |
| 41 | F2: un test afirma que ningún mensaje anterior a `abrir` nombra un caso | Hecho | `test_puerta_holdout.py:1008-1009` y `:1029`. |
| 42 | F2: cada test afirma que P1 sigue ABIERTA, que no se llama a `abrir` y el mensaje | Hecho | `test_puerta_holdout.py:1004-1007`. |
| 43 | F3: las cuatro viñetas de tests | Hecho | `test_puerta_holdout.py:1104-1172`. |
| 44 | F3: la enmienda, el README de fidelidad y los recuadros de `KAPPA-UNA-PARTICION.md` | Hecho | Están los tres. La cita de línea de un recuadro es el hallazgo A2 del eje (a). |
| 45 | La comparación contra `main`, en clones desechables en D: | Hecho | `PUERTA-ANTES-DE-F26.md:506-589`. `ls D:/pf` dice que ya no existe, y `git worktree list` solo da el principal. |
| 46 | Push como `fix/` y CI de Linux, con solo el fallo aceptado | Hecho | `git ls-remote`: `fix/puerta-antes-de-f26` está en 13dcadad. Run 48181756841: «1 failed, 4130 passed, 103 skipped», y el único FAILED es `test_state_check_ok_on_real_repo`. |
| 47 | El revisor, con su informe pegado | Pendiente, esperado | Va en el commit siguiente. |
| 48 | El informe, con todo lo que pide el encargo, «Para la orden de cierre» incluida | Hecho | `PUERTA-ANTES-DE-F26.md:63-771`. |
| 49 | Cada commit con tests nuevos sube el recuento | Hecho | `git show <commit>:PROJECT_STATE.md` da 2405, 2405, 2410, 2413 y 2416. |
| 50 | La fila de HOLDOUT de cada día, antes del primer `make check` | Hecho | Está en 4ec88c09. |
| 51 | El uso del plan | Hecho («no medido», se pregunta al entregar) | `PUERTA-ANTES-DE-F26.md:773-776`. |
| 52 | «El encargo, punto por punto» (E5) | Hecho | `PUERTA-ANTES-DE-F26.md:591-646`. |
| 53 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | `PUERTA-ANTES-DE-F26.md:784`. |

**Lo que la rama hace y el encargo no pide.** Está todo declarado en el informe:
- el test `test_el_id_repetido_cierra_solo_su_pregunta` (Desviación 3);
- quitar la pista de los reservados cuando se usa `incluir_holdout` (Desviación 5);
- `_texto_como_lo_lee_la_puerta` (F1);
- la viñeta de los dueños en la enmienda.

**Lo que el encargo dice que no se toca:** comprobado en las filas 5, 6 y 11.

**FASE 0.** Tiene su «¿PARADA?» (no se dio ninguna). No hay respuestas del consultor que copiar, y el informe tiene «El encargo, punto por punto».

**El alcance de la ENTREGA, punto por punto:**
1. **Ninguna forma de línea que la puerta lea ABIERTA puede leerse dos veces: Hecho.**
   - Por construcción, `gastar_pregunta` solo vuelve si, al releer con la misma lectura que la puerta (`_texto_como_lo_lee_la_puerta` y `preguntas_del_preregistro`), la pregunta está GASTADA (`holdout.py:419-423`). Antes de escribir, niega si el texto nuevo no la dejaría GASTADA (`:402-409`).
   - Un id citado más de una vez cierra la puerta (`:285-293`). Con un solo `_PREGUNTA` del id, el estado GASTADA de lo releído es el que lee la puerta.
   - Si lanza, en kappa la excepción sale antes de `leer_y_calcular` (`paquete.py:1545`), así que no se lee nada.
   - Las formas que no casan por líneas (las que tienen U+2028 o `\r` suelto) caen en la negativa previa. Lo prueba `test_gastar_niega_…` con 108 casos, que en `main` dan «DID NOT RAISE» (`PUERTA-ANTES-DE-F26.md:555`).
   - Dos límites que no son de este punto ni nuevos. Restaurar a mano el fichero gastado lo reabre, y por eso los mensajes dicen «no se restaura». `leer_fichero` llama a `abrir` y no gasta, como manda el docstring de `abrir` (`holdout.py:330-331`), y no tiene ningún llamador de producción.
2. **Ningún camino de kappa gasta sin poder leer por algo que se podía saber antes: Hecho.**
   - Antes de `abrir` se comprueban el nombre de las rondas y `vistos.yaml`, que se lee entero aunque la lista de días vaya vacía (`paquete.py:454-457` y `:395-426`). Después, que la abierta tenga etiqueta, que tenga los mismos casos en las dos rondas y que no haya duplicados (`:1508` y `:1518`), y que la parte de desarrollo se lea y case (`:1535`).
   - Las unidades son `caso|sesion_h4`, y `parsear_etiqueta` exige todas las sesiones (`kappa.py:71-73`). Por eso, con los mismos casos en las dos rondas, `calcular` ya no puede fallar por unidades distintas. La configuración prohíbe que no haya sesiones (`paquete.py:289-290`), así que tampoco puede fallar por «no hay unidades».
   - Tras gastar solo queda una etiqueta de la abierta mal formada, que solo se sabe leyéndola y está declarada en «NO cierra», o lo imprevisto. Los dos casos llevan el aviso de D5.
3. **Ningún mensaje anterior a `abrir` nombra un caso reservado: Hecho**, con una reserva en «Lo que no pude comprobar» (`vistos.yaml`).
   - Los mensajes de D4 cuentan y no nombran (`paquete.py:1508-1524`).
   - Los de desarrollo leen con todos los reservados en `excluir`. `etiquetados` sale del mismo `activos(...)` que usa `etiquetas_de_registros`, y los retirados están dentro, porque `casos_ocultos` es `casos_reservados` (`holdout.py:592-600`).
   - La negativa de D6 no repite la ruta (`holdout.py:457-463`), y `_NUNCA_SE_ABRE` tampoco la nombra (`:525-528`).
   - Un test lo afirma en 8 escenarios (`test_puerta_holdout.py:1008-1009` y `:1029`).
4. **`leer_fichero` no abre nada que no sea de una partición conocida: Hecho.** Decide sobre la ruta resuelta: un enlace se resuelve antes de decidir. Niega con `not resto or resto[0] not in CARPETAS_RESERVADAS` antes de los retirados y de `abrir` (`holdout.py:456-463`). Lo demás pasa por `abrir` con su partición (`:467`). Lo prueban `test_puerta_holdout.py:1104-1172`. El test del repo real (`:62-69`) sigue en verde.
5. **Ningún test quedó debilitado: Hecho.**
   - `git diff --numstat main...HEAD -- tests/` da `444 0 tests/unit/test_puerta_holdout.py` y nada más.
   - El tramo 39-119 tiene la misma huella en la rama y en `main`.
   - En las líneas nuevas no hay ningún `skip` ni `xfail` (recuento 0), y no cambia ninguna configuración de pytest (`pyproject.toml`, `conftest.py`, `Makefile`: 0).
   - Los tests de hoy que miré siguen afirmando lo mismo: T2, T3 y `:572-616`, que sigue llegando a la puerta con `HoldoutCerradoError`, y `test_kit.py:795-850`.
   - La colección da 250 casos y pasan todos.
6. **Nada de la rama lee material real: Hecho** en lo que deja escrito: tests y anexos sintéticos. El único contacto con el repo real es el de los tests de `main` (el tramo 39-119), igual que en cada `make check`, y la fila del día lo declara. `contar_preguntas.py` lee `git show main:docs/validation/PREREGISTRO.md`, como pide la 0.0.11. Lo que la sesión ejecutó no deja rastro (fila 10).

Hallazgos del eje (b): sin hallazgos.

### Lo que no pude comprobar

- **Lo que la sesión ejecutó o abrió fuera del repo.** Que no corrió `kit kappa --incluir-holdout` sobre el repo real, que no abrió ADR-0036 ni ADR-0037, y que de `C:\Users\USER\Desktop\diagnosticos\` solo leyó los cuatro ficheros, sin `git apply`. Solo está la palabra del informe. Esa carpeta no la abrí.
- **Si el encargo está copiado tal cual.** No tengo el mensaje original.
- **El sello de los `make check` de los commits anteriores.** Solo queda el log del último, cuyo sello es el árbol de 13dcadad. Que los commits existan es indicio de que el hook los aceptó con sello.
- **La CI de e43cdbd3 (run 48173661872).** `gh run list` la da como `failure`; su detalle lo tomo del informe. Solo leí el log de fallos de 48181756841.
- **`vistos.yaml` antes de `abrir`.** Sus errores pueden repetir un `dia` válido de `vistos.yaml` (`paquete.py:392`, a través de `_fecha_vista`, y el error de YAML). Si alguno de esos días es reservado no lo puedo saber sin exponerlo. No es nuevo: en `main`, el kappa sin holdout y los demás comandos que leen `vistos.yaml` dan el mismo mensaje sin pasar por ninguna puerta.
- **El texto de la fila de `HOLDOUT-EXPOSICIONES.md`.** Solo la medí por recuentos. Tampoco sé si el guion que la escribió (`PUERTA-ANTES-DE-F26.md:311-313`) se ensayó en un clon: el informe no lo dice.
- **`knowledge/cases/holdout/README.md`.** No se abre, por regla.
- **La línea de resumen de pytest.** Con el `-q` doble no sale. La guardia me negó filtrar la salida con `sed` detrás de pytest, y no lo rodeé: el recuento sale de `--co`.

### Comandos ejecutados

1. `git branch --show-current`; `git merge-base main HEAD`; `git rev-parse main`; `git log --format='%h %s' main..HEAD`; `git status --short`
2. `git diff --stat main...HEAD`
3. Read de `docs/encargos/trabajo-puerta-antes-de-f26.md` y de `contrato.yaml`
4. `uv run python scripts/contrato_rama.py`
5. `uv run botsito state check`
6. `uv run pytest <los 4 ficheros> -q -p no:cacheprovider 2>&1 \| sed -E …`: NEGADO por la guardia (sed detrás de pytest)
7. `uv run pytest <los 4 ficheros> -q -p no:cacheprovider 2>&1 \| tail -n 2`, en segundo plano: exit 0
8. `ls -la make-check.log`; `grep -n -E "SELLO|PICO DE MEMORIA|passed|failed" make-check.log \| tail -n 8`
9. `git rev-parse <commit>^{tree}` para 13dcadad, e43cdbd3, c7a0b10f, 461a3e4b y 7220d8b3
10. Read de `docs/validation/PUERTA-ANTES-DE-F26.md` (1-785)
11. `git diff main...HEAD -- src/botsito/cases/holdout.py`; Read de `holdout.py` (40-478 y 578-607)
12. `git diff main...HEAD -- src/botsito/cases/paquete.py`; Read de `paquete.py` (1325-1414 y 386-484)
13. `grep -n -E "^def \|raise \|class " src/botsito/cases/kappa.py`; Read de `kappa.py` (35-176)
14. `grep -n -E "^def (vistos_en_el_paquete\|fecha_de_sesion\|cargar_vistos)" src/botsito/cases/*.py`; `grep -n -A 12 "^def _yaml" …/paquete.py`; `grep -n -E "nombres_sesiones" …/paquete.py`; `grep -n -E "sesiones_h4\|…" …/paquete.py`
15. `grep -n -E "^def (casos_ocultos\|casos_retirados\|casos_reservados\|_fecha_vista)" src/botsito/cases/*.py`; `grep -n -A 4 "^_NUNCA_SE_ABRE" …/holdout.py`
16. `git diff --numstat main...HEAD -- tests/`; `git diff --name-status main...HEAD -- tests/`
17. `sed -n '39,119p' tests/unit/test_puerta_holdout.py \| sha256sum` y el mismo sobre `git show main:…`; `sed -n '1,119p' … \| sha256sum` (rama y `main`); `wc -l`
18. `uv run python -c` con hashlib, que imprime solo los prefijos de las huellas y el recuento de CR del fichero de tests
19. Read de `tests/unit/test_puerta_holdout.py` (560-1172)
20. `sed -n '729,1172p' … \| grep -c -E "skip\|xfail\|importorskip"`; `git diff --name-only main...HEAD -- pyproject.toml conftest.py tests/conftest.py setup.cfg pytest.ini Makefile \| wc -l`
21. `grep -n -A 3 "addopts" pyproject.toml`
22. `uv run pytest <los 4 ficheros> --co -q -p no:cacheprovider 2>&1 \| grep -v "::"`
23. `grep -c -i "failed" make-check.log`; `grep -n -i -E "error\|failed\|exit" make-check.log \| head`; `sed -n '1,8p' make-check.log`
24. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`
25. `git diff --numstat main...HEAD -- <los 6 documentos>`
26. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md \| grep …`: solo con `-c` (la fila del día, «diagn», «sint», ADR-0033, ADR-0096, «make check», «ADR», «tramo», fechas, fechas distintas de hoy)
27. `git log --format='%h %s' main..HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md`; un `for` sobre los commits: NEGADO por la guardia; `git log --format='== %h' --name-status main..HEAD`
28. `grep -n -A 2 "^## Estado" docs/adr/0033-… \| sed` (fechas enmascaradas); `grep -n "^## " … \| sed`; `sed -n '260,336p' … \| sed` (fechas enmascaradas)
29. `ls docs/adr/ \| grep -c "^0096-"`; `sed -n '180,195p' docs/adr/0096-*.md \| grep -c <fecha>`; `grep -n "^## " docs/adr/0096-*.md \| sed`; `sed -n '180,193p' docs/adr/0096-*.md`
30. `git diff -U1 main...HEAD -- docs/validation/KAPPA-UNA-PARTICION.md \| sed` (fechas enmascaradas)
31. `git show {3da70faf,f373c298,stable/F40g-kappa-una-particion}:src/botsito/cases/holdout.py \| grep -n "RESERVADAS\[0\]"`; `git tag -l "stable/F40g*"`
32. `git diff main...HEAD -- knowledge/cases/fidelidad/README.md \| sed` y `-- PROJECT_STATE.md \| sed` (fechas enmascaradas); `wc -c < PROJECT_STATE.md`
33. `sed -n '124p' PROJECT_STATE.md \| wc -c`; `sed -n '160p' … \| wc -c`; `sed -n '124p;160p' … \| sed` (fechas enmascaradas)
34. `sed -n '1466,1470p;1540,1547p' src/botsito/cases/paquete.py`
35. Read de `tests/contract/test_import_contracts.py` (216-237); `grep -rc "etiquetas_de_registros(" src/`; `grep -rc "parsear_etiqueta(" src/`
36. `git show main:PROJECT_STATE.md \| grep -ci ronda`; `… \| wc -c`; `grep -n "leer_fichero" <ambiguedades.py, velas.py, dataset.py> \| cut -c1-80`
37. `ls -la "D:/pf"`
38. `git worktree list`; `git branch --list`; `git ls-remote --heads origin \| cut`; `git ls-remote origin refs/heads/fix/puerta-antes-de-f26 refs/heads/main`
39. `gh run list --branch fix/puerta-antes-de-f26 --limit 5`; `gh run view 48181756841 --log-failed \| grep -E "FAILED\|passed\|ERROR: PROJECT_STATE" \| cut \| sed` (fechas enmascaradas)
40. `git show main:src/botsito/cases/holdout.py \| grep -n -E "^_PREGUNTA\|^def …\|write_text\|…"`
41. `sed -n '22,28p' docs/validation/PREREGISTRO.md \| grep -c <fecha>`; lo mismo para 203-210; `git diff --quiet main...HEAD -- docs/validation/PREREGISTRO.md`; Read de `PREREGISTRO.md` 22-28 y 203-210
42. `sed -n '795,850p' tests/unit/test_kit.py \| grep -c <fecha>`, y después `… \| sed` (fechas enmascaradas)
43. `git diff main...HEAD -- src/ \| grep -c "abrir_caso"`; `git diff --name-only main...HEAD \| grep -c -E <rutas protegidas>`; `git tag -l "stable/F40i*" \| wc -l`; `git rev-parse "stable/F40h-grabador-sin-bucle^{commit}" main^1`
44. `git show <commit>:PROJECT_STATE.md \| grep -o "^[0-9]* funciones de test"` para los cinco commits de la rama que van de 4ec88c09 a e43cdbd3
45. `head -n 8 …/medir_formas-main.txt \| cut`; `wc -l`; `grep -c <fecha>`; recuentos con `grep -E "^(1\|…\|12) " … \| grep -c …` sobre `medir_formas-main.txt` y `medir_formas-borrador.txt`
46. `sha256sum src/botsito/cases/holdout.py \| cut`; `git show main:… \| sha256sum \| cut`; `head -n 2 …/medir_formas-borrador.txt \| cut`
47. `sed -n '1855,1862p' src/botsito/cli.py`; `git diff --quiet main...HEAD -- src/botsito/cli.py`; `grep -n -E "kappa_entre_sesiones\|HoldoutCerradoError\|except KitError" src/botsito/cli.py \| sed -n '1,40p'`
48. `sed -n '55,75p' tests/unit/test_puerta_holdout.py \| grep -c <fecha>`, y después `… \| sed` (fechas enmascaradas)
49. `git show main:PROJECT_STATE.md \| wc -l`; `… \| sha256sum \| cut`; `tail -n 179` y `tail -n 180 docs/state/HISTORIA.md \| sha256sum \| cut`; `git diff … -- docs/state/HISTORIA.md \| grep -c "^+# Archivo 103"`; `tail -n 181 … \| head -n 1 \| cut`
50. `sed -n '46p' docs/runbooks/ERRORES-RECURRENTES.md \| grep -c …`; `sed -n '153p' … \| grep -c …` (dos veces)
51. `sed -n '729,1172p' tests/unit/test_puerta_holdout.py \| grep -c` (`REPO`, `tmp_path`, fechas)
52. `grep -n -E "corpus\|data/\|holdout/\|…" docs/validation/anexos/PUERTA-ANTES-DE-F26/*.py`; Read de `medir_kappa.py` y de `contar_preguntas.py`
53. `uv run python -c` que cuenta CR en los 11 ficheros de texto y código de la rama
54. `grep -n "se ensaya en un clon desechable" CLAUDE.md`; `grep -n` en el informe («carpeta de trabajo», «203-21[01]», «PLANTILLA»); `grep -n "holdout.py:331" docs/validation/KAPPA-UNA-PARTICION.md \| cut`
55. `grep -n -E "ninguna de las dos rondas\|except Exception as exc\|…" src/botsito/cases/paquete.py`; `grep -n -E "^\*\*Lo que esta enmienda NO cierra\|…" docs/adr/0033-…`

## Orden de cierre del consultor (2026-12-08)

Pegada por Aleks en un solo mensaje, recibida a las 19:35 (reloj local). Copiada tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de trabajo/puerta-antes-de-f26 (consultor, 2026-12-08, 19:50 de Lima; pasada por auditor independiente). Revisada en fix/puerta-antes-de-f26 (a362a74b): aprobada. Tag: stable/F40i-puerta-antes-de-f26; comprueba antes que no existe en local ni en origin. Cópiala tal cual al final del encargo y, en el informe, en su sección antes de «## Estado», para que el informe siga terminando en su estado.
>
> DECISIONES DEL CONSULTOR
> 1. El código de F1, F2 y F3 queda como está: el consultor leyó entero el diff de holdout.py y de paquete.py, y su auditor independiente lo repasó sin hallazgos (con 60.000 pre-registros aleatorios, ninguno quedó leído ABIERTO sin gastar; con el código de main, más de 3.600).
> 2. Las desviaciones, aceptadas. La de los dos guiones que escribieron en el repo sin ensayo previo en un clon de git worktree (hallazgo A1 del revisor) queda como está: se midió después en un clon de main y da byte a byte lo commiteado; va a ERRORES-RECURRENTES con su lección.
> 3. Que con `incluir_holdout` desaparezca la pista «las etiquetas de los dias reservados no se leen sin abrir su holdout» es correcto: en ese modo la partición sí se abrió, y el aviso que vale es el de D5. Y se acepta que, con la puerta cerrada, kappa dé recuentos de etiquetas de la partición nombrada antes de negar: son existencias, no valores.
> 4. Siguen siendo de la rama del comando de F26, y van al registro del cierre para que su encargo los nombre: las frases de ADR-0036 y ADR-0037 sobre el freno de kappa (no se abrieron); la primera línea de pregunta; y lo que la enmienda nueva de ADR-0033 declara que NO cierra (un id repetido que la autorización no cita; una línea de pregunta mal escrita que se puede commitear; una etiqueta mal formada de la partición abierta; el README de la raíz del holdout).
> 5. knowledge/cases/holdout/README.md no se leyó y no se toca.
>
> PASO 1 · un commit en la rama, con su make check, su push a fix/ y su CI (único fallo aceptado: test_state_check_ok_on_real_repo)
> - Informe y encargo: esta orden, copiada.
> - El uso del plan: al abrir no se midió (medida del día, 10:52 de Lima: semana 59 %, sesión 22 %, Fable 63 % de su cuota); al entregar, lo que Aleks escriba debajo de esta orden, y si no escribe nada, «no medido».
> - La fila de HOLDOUT del día, si el commit cae en un día sin fila de la rama.
>
> PASO 2 · chore(cierre), cuando Aleks escriba /cerrar-rama
> - Commits esperados en la rama: 9 (los 7 que tiene, el PASO 1 y este). Si el chore(cierre) cae en un día distinto del PASO 1, antes va el commit propio de la fila de HOLDOUT de ese día (RITUAL.md) y son 10.
> - Mensaje del merge: «merge trabajo/puerta-antes-de-f26: gastar_pregunta decide con el lector de la puerta, kappa comprueba antes de gastar y leer_fichero niega lo desconocido». Mensaje del tag: «F40i · la puerta del holdout, sin sus tres huecos antes de F26». No pares a confirmarlos.
> - Sale contrato.yaml. Registro del cierre en HISTORIA: los commits; los runs de fix/ con su commit (48173661872 sobre e43cdbd3; 48181756841 sobre 13dcadad; 48190390712 sobre a362a74b; y el del PASO 1), todos solo con el fallo aceptado; la fila de HOLDOUT de la rama; y las decisiones 4 y 5.
> - HISTORIA, bajo `# Technical Debt PAGADA · sale de PROJECT_STATE.md en trabajo/puerta-antes-de-f26 (<fecha del cierre>)`: las dos líneas del punto 1 de «Para la orden de cierre» del informe, literales, cada una con su condición (a) y su evidencia (461a3e4b y sus tests para `gastar_pregunta`; e43cdbd3 y sus tests para el fallback de `leer_fichero`).
> - PROJECT_STATE.md, Technical Debt: salen esas dos líneas («EL FALLBACK DE `leer_fichero`…» y «`gastar_pregunta` no gasta una pregunta…»). No entra ninguna.
> - PROJECT_STATE.md, Next Action G: tras «y nombra quien llama (F40g)», se añade «; desde F40i, sin los tres huecos de PUERTA-ANTES-DE-F26.md». Nada más de G cambia. La línea «No existe el comando que mida F26…» no se toca.
> - docs/plan/HOJA-DE-RUTA.md, R5.1: la frase del punto 3 de «Para la orden de cierre» del informe, añadida donde allí se dice. Ojo: el texto tras el que se inserta está partido entre dos líneas (hacia 479 y 480), así que una sustitución literal de una sola línea no casa; respeta el ajuste de línea. Sin «Estado: HECHA».
> - wc -c PROJECT_STATE.md por debajo de 25.000 antes del commit (previsto: 24.340, y unos 24.260 tras el commit de estado). Nada a Completed Features ni a Change Log.
> - ERRORES-RECURRENTES, fila de la rama:
>   · el revisor: 1 bloquea, 1 importa, 3 menor (dos corregidos, uno mantenido), con lo del punto 6 de «Para la orden de cierre» del informe (los hallazgos A1 y A2 y sus lecciones);
>   · que esta rama cierra lo que la fila de trabajo/kappa-una-particion dejó como deuda (A1, B2 y el kappa de una sola ronda), y que el patrón 3 de la línea 46 ya tiene su arreglo: el fallback a holdout-1 no existe;
>   · lo que el consultor encontró después del revisor: nada;
>   · errores del consultor:
>     a) (importa, no llegó a Claude Code) el borrador del encargo pedía tres tests «que rompen en main» que en main pasaban, y daba por cierto que «ningún test de hoy rompe» a partir de un diagnóstico que no había leído el tramo del repo real de test_puerta_holdout.py. Lo corrigió el auditor independiente antes de la entrega. Lección: «rompe en main» y «no rompe nada» se miden o se escriben como «compruébalo», también cuando vienen de un diagnóstico propio.
>     b) (menor, no llegó a Claude Code) dijo a Aleks que la lectura del grabador tenía que salir antes de que venciera la prueba de FTMO, cuando lo que vence es la grabación; y le dio mal el día de la semana del vencimiento del reinicio del plan. Corregido en el chat.
>   · afirmaciones FALSAS de la 0.0: ninguna (4 con matiz).
> - Al final se borran la rama local y fix/puerta-antes-de-f26.
>
> Informe final: sha de main, tag, run de la CI de main, ramas que quedan y tamaño de PROJECT_STATE.

### PASO 1, aplicado (2026-12-08)

- **La orden, copiada.** Va al final de `docs/encargos/trabajo-puerta-antes-de-f26.md` y en esta
  sección.
- **El tag.** `git tag -l "stable/F40i*"` y `git ls-remote --tags origin "stable/F40i*"` dan 0
  líneas: no existe ni en local ni en origin.
- **El uso del plan.** Al abrir, no se midió (la medida del día, a las 10:52 de Lima: semana 59 %,
  sesión 22 %, Fable 63 % de su cuota). Al entregar, no medido: Aleks no escribió nada debajo de
  la orden. Va en «Uso del plan».
- **La fila de HOLDOUT.** El commit cae el 2026-12-08, que ya tiene la fila de la rama, así que no
  hace falta otra.
- **El commit, su `make check`, su push a `fix/` y su CI.** El run va al registro del cierre.

## Estado

LISTA PARA REVISIÓN, NO CERRADA (2026-12-08). Commits sobre `main` (f373c298):
- 4ec88c09, la apertura;
- 7220d8b3, la fase 0;
- 461a3e4b, F1 (`gastar_pregunta` y el id repetido);
- c7a0b10f, F2 (kappa antes de gastar);
- e43cdbd3, F3 (`leer_fichero`, la enmienda y los recuadros);
- 13dcadad, la comparación y el informe;
- a362a74b, la entrega, con el informe del revisor y sus respuestas;
- y el del PASO 1 de la orden de cierre, con este Estado.

Tests: 2416 funciones (2405 en `main`). CI de Linux: runs 48173661872 (e43cdbd3), 48181756841
(13dcadad) y 48190390712 (a362a74b), los tres solo con el fallo aceptado. El run del PASO 1 va al
registro del cierre.

Revisor: una pasada. Eje (a): 1 bloquea (A1, declarado y medido en un clon), 1 importa (A2,
corregido) y 3 menor (A3 y A5 corregidos; A4 se mantiene por convención). Eje (b): sin hallazgos.

Revisada y aprobada por el consultor (orden de cierre del 2026-12-08). El PASO 1 va en su commit
propio. El PASO 2, el cierre, cuando Aleks escriba `/cerrar-rama`. Nunca se cerró sin la orden.

Ningún holdout se abrió.

Rama lista para revisión, NO cerrada.
