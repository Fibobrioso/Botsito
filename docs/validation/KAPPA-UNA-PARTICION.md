# KAPPA-UNA-PARTICION · Una pregunta del pre-registro abre una sola partición reservada

> PLANTILLA: informe de la rama `trabajo/kappa-una-particion`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el inventario, lo hecho por fase, la tabla de tests, la comparación con
> `main`, las desviaciones, «Lo que no se pudo medir o decidir», la CI, el revisor y «Para la orden
> de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/kappa-una-particion`, abierta el 2026-12-07 desde `main` en 3da70faf (el commit de
estado sobre el merge 392ad267 del tag `stable/F40f-recorte-estado-2026-12`). Encargo:
`docs/encargos/trabajo-kappa-una-particion.md`. Tramo: R5. Riesgo: medio. Tag previsto al cerrar:
`stable/F40g-kappa-una-particion` (no se crea en esta rama). La rama no abre material ni ejecuta
`kit kappa --incluir-holdout` sobre el repo real.

Uso del plan al abrir: no medido (Aleks duerme).

## La base, comprobada con git al abrir (2026-12-07, 08:52 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `3da70faf778e…` dos veces | sí |
| `git rev-parse "stable/F40f-recorte-estado-2026-12^{commit}"` y `git rev-parse main^1` | `392ad2673bc8…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40f-recorte-estado-2026-12` | `a9ebc66a…` (el objeto del tag anotado) | sí |
| check-runs de `3da70faf778ee6f1bb9cfada45b2ec3957eaba78` (sha literal) y `gh run list --branch main` | `python`, `completed`, `success`; run 47763745692 | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main`; `fix/*` remotas, ninguna | sí |
| otra sesión en la carpeta | sin `.git/index.lock` ni `MERGE_HEAD`, sin `make-check.log` ni `contrato.yaml`, ningún `make.exe` ni `python.exe` en marcha | sí |
| `wc -c PROJECT_STATE.md` en `main` / tras la apertura | 24335 / 24403 (tope de la PARADA: 24800) | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

## Negativas de la guardia, declaradas en el momento

1. 2026-12-07, 08:50, al comprobar la base: un solo comando con `git fetch origin` y, detrás,
   `git status`, `git rev-parse`, `git ls-remote` y `date` encadenados con `;`. La guardia negó
   ejecutar `date` detrás de otro ejecutable y propuso la forma alternativa (una llamada de Bash por
   ejecutable, con solo filtros detrás en la misma tubería). Se siguió: llamadas separadas. Es la
   trampa ya conocida («una llamada Bash por ejecutable»).
2. 2026-12-07, 08:53: `git show --stat $(git log ... -1)` para ver el commit de apertura de la rama
   anterior. La guardia negó el argumento construido al ejecutarse y propuso rutas literales. Se
   siguió: primero `git log --oneline --grep`, después `git show` con el sha literal.
3. 2026-12-07, 09:33: `git add` y `uv run botsito state check` en una sola llamada. La guardia negó
   el segundo ejecutable (y con él el comando entero: el `git add` no corrió). Se siguió su forma:
   una llamada por ejecutable.
4. 2026-12-07, 09:40: `git clone` del repo a la carpeta de trabajo de la sesión, para preparar F1
   mientras corría el `make check` de la fase 0. La guardia negó `git clone` (subcomando fuera de su
   lista cerrada). No se rodeó con un guion: F1 se escribió en el repo después del `make check`.
5. 2026-12-07, 10:08: `TMP=D:/kt TEMP=D:/kt make check`, para llevar los temporales de pytest a D:
   (ver «El disco lleno», abajo). La guardia negó `TMP` (no está en `NOMBRES_DE_ENTORNO`) y dijo
   que, si hace falta, la añade el consultor. No se rodeó: se liberó espacio en C:.

## Fase 0 (2026-12-07)

Medida sobre `main` (3da70faf; la rama aún no cambia código). El subagente `auditor-encargo` se
lanzó a las 08:57 con la regla de la línea 114 y, de `docs/adr/`, solo ADR-0033 (líneas 70-110 y
195-225) y ADR-0096 («Decision» desde §4, y sus alternativas), y volvió hacia las 09:11. La sesión
midió lo mismo por su cuenta: `tests/unit/test_puerta_holdout.py` se leyó solo con Read en los tramos
1-35, 36-113 y 115-449, y ningún grep impreso lo incluyó (los greps sobre `tests/` lo excluyen con
`!**/test_puerta_holdout.py`).

### 0.0 · Afirmaciones del consultor, medidas en main

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `_PREGUNTA` captura `id` y `estado` y nada más, con `re.MULTILINE` | CIERTA | `src/botsito/cases/holdout.py:88-91` |
| 2 | `RESERVADAS` = `PARTICIONES_RESERVADAS + PARTICIONES_RESERVADAS_FIDELIDAD` | CIERTA | `holdout.py:50`, `:56`, `:57` |
| 3 | `motivos_de_cierre` comprueba que la pregunta exista y esté ABIERTA, y no qué partición abre | CIERTA | `holdout.py:220-231`; la única partición que compara es la del campo `particion` de la AUTORIZACIÓN (`:191-192`) |
| 4 | `gastar_pregunta` sustituye solo «estado: ABIERTA» por «estado: GASTADA», y un campo detrás se conserva | MATIZ | Cierto (`holdout.py:298`, `replace(..., 1)` sobre la línea). Pero el regex admite `estado:\s*` (`:89`) y el `replace` busca el texto con UN espacio: **medido** en un directorio sintético fuera del repo, `estado:ABIERTA` y `estado:  ABIERTA` se leen ABIERTA y, tras `gastar_pregunta`, siguen ABIERTA (la línea con un espacio sí pasa a GASTADA). Es «leída y no gastada», latente: hoy no existe ninguna línea de pregunta. No es de este encargo; va a «Lo que no se pudo medir o decidir» y a «Para la orden de cierre» |
| 5 | `kappa_entre_sesiones` llama a `abrir` en un bucle sobre `sorted(por_particion)` y a `gastar_pregunta` una vez; existen `reservados`, `retirados`, `etiquetados`, `por_particion` | CIERTA | `src/botsito/cases/paquete.py:1334`, `:1352`, `:1354`, `:1359`, `:1364`, `:1371-1373`. `reservados` es `casos_ocultos(repo)`, hoy el mismo mapa que `casos_reservados` (`holdout.py:456-464`) |
| 6 | Con cero etiquetas reservadas el bucle no itera y la pregunta se gasta igual | MATIZ | Cierto (`paquete.py:1365-1373`), y es más: sin ninguna llamada a `abrir` la pregunta se gasta **sin comprobar ninguna autorización** (`gastar_pregunta` solo mira que el árbol la declare ABIERTA, `holdout.py:279-293`); y pasa igual si todas las etiquetas reservadas son de RETIRADOS, porque `por_particion` sale de `etiquetados - retirados` (`:1365`) |
| 7 | El único llamante de `kappa_entre_sesiones` en `src/` y `scripts/` es `cli.py`; la CLI exige `--pregunta` y no tiene `--particion` | CIERTA | `src/botsito/cli.py:1828`, `:1841`; `--pregunta` exigida solo con `--incluir-holdout` (`:1834`); el subparser (`:3297-3314`) no tiene `--particion` |
| 8 | El aviso de las excluidas se compone en `paquete.py` y la CLI lo imprime como `AVISO:`; con `incluir_holdout` no sale | CIERTA | `paquete.py:1410-1416`, `cli.py:1852-1853`; con `incluir_holdout`, `excluir = etiquetados & retirados` (`:1374`) y `excluir - retirados` queda vacío |
| 9 | `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` fija el defecto; `RELLENO` hacia 161-164; `_repo` fija AUTORIZACION-holdout-2.md | CIERTA | `tests/unit/test_puerta_holdout.py:389-448` (afirma el fallo nombrando `AUTORIZACION-holdout-1.md`, `:443`, y la pregunta ABIERTA, `:448`); `RELLENO` `:161-164`; `_repo` `:125-137` (el nombre, `:131`) |
| 10 | `test_kappa_desde_registros_y_cli` lee tres particiones con una P1; `_autorizar` escribe la línea de P1 fija | CIERTA | `tests/unit/test_kit.py:741`, `:816-820`; `_autorizar` `:705-738`, la línea en `:723`; el kit sintético tiene un caso en cada holdout (`:124`) |
| 11 | `test_retirados.py` usa un `RELLENO` con una línea sin partición | CIERTA | `tests/unit/test_retirados.py:51`; su test de `:92` espera APERTURA (`:101-102`) |
| 12 | Ninguna otra línea `- pregunta:` ni otro `incluir_holdout` en `tests/` fuera de esos tres ficheros (y `test_revisor.py`) | CIERTA | grep en todo `tests/` sin `test_puerta_holdout.py`: `test_kit.py:723`, `:807`; `test_retirados.py:51`; `test_revisor.py:169`, `:187`, `:223-224`. En `test_puerta_holdout.py`, por lo leído, `:163` y `:442` |
| 13 | `PREREGISTRO.md` de main sin ninguna línea de pregunta; ningún `AUTORIZACION-*.md` | CIERTA | `grep -c -- '- pregunta:'` = 0; `ls docs/validation/ \| grep -c '^AUTORIZACION'` = 0 |
| 14 | `.claude/hooks/solo_lectura.py` niega al revisor `--incluir-holdout` | CIERTA | `solo_lectura.py:51`, `:122-123` (por prefijo: `--particion` no le afecta) |
| 15 | La deuda «UNA PREGUNTA ABRE N PARTICIONES…» y la Next Action G | CIERTA | `PROJECT_STATE.md:124` y `:32`; la deuda hermana «No existe el comando que mida F26…», `:152` |

Ninguna FALSA: ninguna cambia una decisión, y no hay PARADA por la 0.0.

### El encargo frente al repo (auditor y lo medido)

El auditor contó 43 afirmaciones: 36 ciertas, 0 falsas y 7 con matiz, y 8 herencias que el encargo no
recoge. Las dos de la 0.0 están arriba (4 y 6). Las otras cinco con matiz:

- **D1, atar la pregunta a la partición en la puerta** (#28): ningún ADR lo dice. ADR-0033 pone el
  arreglo en el llamante (`0033:213`) y ADR-0096 §5 solo dice que la línea lleva su partición
  (`0096:77-79`). Es decisión del consultor, como el propio encargo declara; la enmienda va al cierre.
- **0.1 c), «ADR-0033 hacia 206-223»** (#35): el nombre del test está en `0033:224`.
- **0.1 c), «PREREGISTRO.md líneas 22-24»** (#36): el párrafo va de `:22` a `:26`; «ABIERTA y con su
  partición escrita» está en `:25`.
- **«T1, T3 y T4 fallan en main por la firma»** (#37): la primera mitad de T4 (`incluir_holdout` sin
  partición) no pasa `particion`, así que en main corre el código viejo y falla por comportamiento.
- **«T2, T5, T6, T7 y T8 fallan en main»** (#38): T5, T6, T7 y T8 fallan por comportamiento. T2 no:
  tiene que nombrar la partición, y en main eso da TypeError (por la función) o salida 2 de argparse
  (por la CLI). El comportamiento viejo de D5 (gastar sin etiquetas) se enseña aparte, con la llamada
  vieja, como T1 y T3. Va a «Desviaciones».

Las herencias:

| # | Qué | Qué se hace |
|---|---|---|
| H1 | `knowledge/cases/fidelidad/README.md:51-54` dice que antes de la primera autorización hay que cerrar «el agujero de `kappa_entre_sesiones`: tras pasar la puerta, `excluir` queda vacío» y que `PREREGISTRO.md` sigue vacío: las dos ya eran falsas (ADR-0033 desde el 2026-09-21; ADR-0096) | protegida (`knowledge/`): texto a «Para la orden de cierre» |
| H2 | ADR-0036 (`:51`, «FRENO, y es bloqueante», y `:159`) y ADR-0037 (`:277`) citan el defecto de kappa como bloqueante | no se leyeron (el encargo limita los ADR): a «Para la orden de cierre», para que el consultor decida si llevan recuadro |
| H3 | Dos contratos vigilan lo que cambia: ningún fichero de `src/` salvo `holdout.py` nombra la carpeta del holdout, y `etiquetas_de_registros(` solo se llama desde `paquete.py` (`tests/contract/test_import_contracts.py:198-214`, `:217-234`) | los textos nuevos de `cli.py` y `paquete.py` no nombran la carpeta; kappa sigue siendo el único llamante |
| H4 | `kit_kappa` solo captura `_kit_errores()` y `HoldoutCerradoError` (`cli.py:1831`, `:1442-1472`); con `required=True` o `choices=` argparse sale con 2 | el error de D4 es una subclase de `KitError`; `--particion` sin `required` ni `choices`, comprobado a mano como `--pregunta` |
| H5 | El texto nuevo de `PREREGISTRO.md` no puede empezar una línea con `- pregunta:`: ADR-0096 §5 lo prohíbe y `test_puerta_holdout.py:56` exige `preguntas_del_preregistro(texto) == {}` sobre el real | el texto propuesto para el cierre lleva la forma entre acentos graves y dentro de la frase |
| H6 | Tras F2, el fallback de `leer_fichero` (`holdout.py:331`, `RESERVADAS[0]`) solo lee una carpeta desconocida si la pregunta nombra `holdout-1` | no se toca (encargo); se dice en el texto propuesto para la deuda |
| H7 | El pytest de las comprobaciones corre `test_el_repo_real_retira_cinco_y_ninguna_salida_los_nombra` (`test_retirados.py:151-184`), que ejecuta `kit check` y `fidelidad check` sobre el repo real: lee velas de días reservados, que no es abrir | ya lo cubre la fila del día («lo mismo que el paso test»); la fila de la fase 0 lo dice expreso |
| H8 | El docstring del módulo (`holdout.py:12`) dice que kappa pasa «via `casos_reservados`», y usa `casos_ocultos` (`paquete.py:1352`) | se corrige en F2, junto a D9 (ruta permitida, el mismo fichero) |

El informe del auditor entero, tal cual, en el Anexo A, al final. Sus lecturas, declaradas en la fila
de la fase 0 de `HOLDOUT-EXPOSICIONES.md`.

### 0.1 · Inventario

**a) Llamantes** (sin las definiciones; `leer_fichero` de `data/velas.py` y `data/dataset.py` es otra
función):

| función | src/ | scripts/ | tests/ |
|---|---|---|---|
| `abrir` | `holdout.py:331` (`leer_fichero`), `:474` (`abrir_caso`); `paquete.py:1372` (kappa) | ninguno | `test_puerta_holdout.py:51` (repo real), `:174`, `:213`, `:241`, `:302`, `:310`, `:326`, `:328`; `test_retirados.py:101` |
| `gastar_pregunta` | `paquete.py:1373` | ninguno | `test_puerta_holdout.py:304`, `:334`, `:335`, `:337` |
| `preguntas_del_preregistro` | `holdout.py:221`, `:284` | ninguno | `test_puerta_holdout.py:56` (repo real) |
| `motivos_de_cierre` | `holdout.py:248` | ninguno | `test_puerta_holdout.py:173`, `:176`, `:210`, `:222`, `:225`, `:227`, `:234`, `:238`, `:246`, `:262`, `:276`, `:283-284`, `:301`, `:306`, `:319` |
| `leer_fichero` (la puerta) | ninguno | ninguno | `test_puerta_holdout.py:62`, `:64`, `:66` (repo real), `:357`, `:363` |
| `abrir_caso` | ninguno | ninguno | `test_retirados.py:102`, `:105` |
| `casos_medidos` | ninguno | ninguno | `test_retirados.py:96`, `:97`, `:112`, `:147`, `:161` |
| `kappa_entre_sesiones` | `cli.py:1841` | ninguno | `test_puerta_holdout.py:442`; por la CLI, `test_kit.py:799`, `:808`, `:811`, `:817`, `:825`, `:843` |

Ningún llamante de producción salvo kappa: el cambio de la puerta no rompe ninguno.

**b) Tests que esperan que la puerta ABRA con un pre-registro sintético** (romperán con F2 y reciben
su partición): `test_puerta_holdout.py` `:171` (`:173-174`), `:216` (`:225`), `:230` (`:234`, `:246`),
`:260` (`:262`), `:289` (`:301-302`), `:323` (`:326`; el mensaje de `:327-328` solo sale con los
motivos vacíos); `test_retirados.py:92` (`:101-102`); `test_kit.py:741` (`:817-820`); y los nuevos de
F1 que abren (T1, T3, el reescrito). Los parametrizados de `:206` no rompen (`any(aguja in m)`), y el
de la puerta real (`:39-56`) tampoco: sin autorización, `motivos_de_cierre` vuelve en `:168-170`,
antes de los motivos nuevos.

**c) Dónde se documenta la forma de la línea o el uso de `kit kappa --incluir-holdout`, y quién nombra
el test que se renombra:**

- En rutas permitidas (se corrigen en la rama): el docstring de `preguntas_del_preregistro`
  (`holdout.py:137-147`, D9), el del módulo (`holdout.py:12`, H8), el de `kappa_entre_sesiones`
  (`paquete.py:1342-1347`), el mensaje de la CLI (`cli.py:1834-1839`) y la ayuda (`cli.py:3302-3314`).
- En rutas protegidas (a «Para la orden de cierre»): `PREREGISTRO.md:22-26`; ADR-0033 `:28`, `:160`
  (la sección `## Preguntas` y la línea por pregunta) y `:169-170` («`--incluir-holdout` exige
  `--pregunta <id>`»), y «Lo que NO cierra», `:206-224`; ADR-0041 `:82`; `knowledge/cases/fidelidad/README.md:51-54`
  (H1); la entrada R5.1 de `docs/plan/HOJA-DE-RUTA.md:478-487`.
- Sin mención: `CLAUDE.md`, `docs/runbooks/**`, `.claude/skills/**` (grep vacío). `knowledge/cases/kit/README.md`
  y `docs/plan/features/F10-elicitation-kit.md:124` documentan `kit kappa` sin `--incluir-holdout`, y
  siguen siendo ciertos. `knowledge/cases/holdout/README.md`: 0 coincidencias de `incluir.holdout`,
  `pregunta:` y `kit kappa` (`grep -c`).
- Quién nombra el test que se renombra: ADR-0033 `:224`; `PUERTA-POR-PREGUNTA.md:191`;
  `PREREGISTRO-INVENTARIO.md:151` y `:167`; `docs/state/HISTORIA.md` (solo se amplía); el encargo. Los
  tres primeros son un ADR y dos informes cerrados: el ADR, a la enmienda; los informes no se tocan
  (si acaso, recuadro de corrección, decisión del cierre).

**d) Quién cita la deuda del punto 15 o «No existe el comando que mida F26…»:** `PROJECT_STATE.md:32`,
`:124`, `:152`; `docs/plan/HOJA-DE-RUTA.md:481-483`; `docs/validation/HOJA-DE-RUTA.md:163-166`;
`PREREGISTRO-INVENTARIO.md:146-171`, `:616`, `:678`, `:823`, `:838-848`; `PREREGISTRO.md:208-209` (el
comando de F26 sigue sin existir: sigue cierto); ADR-0096 `:61-65` y `:190`; ADR-0033 `:208-214`; H1 y
H2; e informes cerrados y `docs/HANDOFF.md`, congelado, que no se tocan.

### Lo que decido sin parar, por las condiciones del encargo

Ninguna FALSA cambia una decisión, no aparece un llamante de producción que no sea kappa y nada de
`rutas_protegidas` hace falta para que `make check` salga verde: **no hay PARADA**, y se sigue. Lo que
el encargo no fija y decido aquí, para que el consultor lo vea:

1. **D5 con retirados.** Una partición cuyas etiquetas en las dos rondas son todas de RETIRADOS cuenta
   como «sin etiquetas»: no habría nada que leer (los retirados no se leen nunca, ADR-0041), así que
   kappa se niega antes de gastar.
2. **El «error propio» de D4** es `ParticionDeKappaError`, subclase de `KitError`: la CLI ya lo captura
   y sale con 1 (H4).
3. **`--particion` sin `--incluir-holdout`** no hace nada, como `--pregunta` hoy: sin `--incluir-holdout`
   no se abre nada y el aviso de las excluidas lo dice.
4. **El hueco del espaciado** (0.0, punto 4) no se arregla: no es de este encargo. Va, medido, a «Lo que
   no se pudo medir o decidir».
5. **El contrato no cambia**: no hace falta ningún fichero más.

### Exposiciones de la fase 0

Ninguna nueva. Lo que leyeron el auditor y la sesión, declarado en la fila de la fase 0 de
`HOLDOUT-EXPOSICIONES.md` (2026-12-07). El auditor no vio ningún id de caso real ni ninguna etiqueta
o cifra de holdout; vio recuentos de casos por partición ya públicos en `main` y fechas dentro de ids
sintéticos (`caso-xxxyyy-…`) de los tests.

## El disco lleno (2026-12-07, fase 0)

El segundo `make check` de la rama (el de la fase 0, que solo cambiaba dos documentos) salió con
`44 failed, 3980 passed` y exit 2: los 44, seguidos por orden alfabético (de
`test_leer_rejilla_h4.py` a `test_meta_techo_parejas.py`), con `OSError: [Errno 28] No space left on
device`. C: estaba al 100 % (`df -h`: 2,3 GB libres de 476 GB); cada sesión de pytest deja unos
590 MB en `AppData/Local/Temp/pytest-of-USER` (medido con `du -sh` sobre la última). No es un fallo
del código: no se commiteó nada con ese log.

Lo que se hizo: se borraron las cuatro sesiones de temporales de pytest que había (5264, del 6 de
diciembre, que pytest ya tenía que haber rotado; 5416, de la madrugada; 5417 y 5418, de los dos
`make check` de la rama), que son salida de tests y nada más, y C: quedó con 3,9 GB libres. El
tercer `make check`, con el entorno de siempre, salió verde (4024 passed, 6 xfailed, SELLO) y es el
del commit de la fase 0. Lo que queda, para Aleks: C: sigue casi lleno (allí está `corpus_viejo`,
que no se borra sin su aprobación), y cada `make check` puede volver a quedarse sin disco.

## F1 · Kappa y la CLI (D4 a D7)

**`src/botsito/cases/paquete.py`.**
- `ParticionDeKappaError`, subclase de `KitError` (la CLI ya la convierte en salida 1, H4).
- `kappa_entre_sesiones` recibe `particion`. Con `incluir_holdout`, en este orden:
  1. lo primero, antes de cargar nada: si `particion` no está en `RESERVADAS` (vacía incluida),
     `ParticionDeKappaError`, con un texto para «no la nombra» y otro para «no es reservada» (D4);
  2. si la partición no tiene ninguna etiqueta en las dos rondas, o solo de retirados,
     `KitError` «ningun caso suyo tiene etiqueta…», antes de gastar (D5 y la decisión 1 de la fase 0);
  3. `abrir` UNA vez, para esa partición → `gastar_pregunta` → leer: el orden de D6, intacto;
  4. `excluir` = las etiquetas de las demás particiones reservadas y las de los retirados de la
     abierta (ADR-0041).
- El aviso de las excluidas conserva su texto; su desglose ya no cuenta la partición abierta.

**`src/botsito/cli.py`.** `--particion`, sin `required` ni `choices` (H4). `kit_kappa` exige con
`--incluir-holdout` `--pregunta` y `--particion`, ANTES de cargar el feedback: el error dice cuál
falta («falta --particion») y sale con 1 (D7). La ayuda de `--incluir-holdout` dice que abre solo la
de `--particion`.

**Tests, uno por uno:**

| test | qué afirmaba | qué afirma |
|---|---|---|
| `test_una_pregunta_abre_todas_las_particiones_con_etiqueta`, reescrito como `test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama` (`test_puerta_holdout.py`) | el defecto: con etiquetas en `holdout-1` y `holdout-2` y firmada solo `holdout-2`, kappa fallaba nombrando `AUTORIZACION-holdout-1.md`, y la pregunta seguía ABIERTA | lo contrario: nombrando `holdout-2` la puerta se llama una vez y solo para ella (espiada), se leen 2 unidades de 1 caso, la etiqueta de `holdout-1` es ilegible a propósito y no rompe nada (ni se parsea) y P1 queda GASTADA. Y conserva el lado seguro: nombrando `holdout-1`, sin firmar, falla nombrando `AUTORIZACION-holdout-1.md` y P1 sigue ABIERTA |
| `test_kappa_desde_registros_y_cli` (`test_kit.py`) | sin `--pregunta`, 1; con `--pregunta` y sin git, 1 por ADR-0021 §3; con tres autorizaciones citando P1, 0 con 10 unidades de 5 casos (po 0.900, kappa 0.818); la segunda vez, 1 | sin `--pregunta`, 1; con `--pregunta` y sin `--particion`, 1 («falta --particion»); con las dos y sin git, 1 por ADR-0021 §3; con la autorización de `holdout-2` sola, 0 con 6 unidades de 3 casos (po 0.833, kappa 0.714, medidos al ejecutarlo: 5 de 6 unidades coinciden) y el aviso «2 casos reservados excluidos sin leer su etiqueta (holdout-1: 1, holdout-3: 1)»; la segunda vez, 1 |
| T1 `test_kappa_lee_solo_la_particion_abierta_y_cuenta_las_demas_en_el_aviso` (nuevo) | — | etiquetas en `holdout-1`, `holdout-2` y un día `dev`; pregunta y autorización de `holdout-2`, nombrada: 4 unidades de 2 casos (dev y el de `holdout-2`), po 0.75; la de `holdout-1`, ilegible, no se parsea y sale en el aviso «1 casos reservados excluidos sin leer su etiqueta (holdout-1: 1)…»; P1 GASTADA |
| T2 `test_kappa_sin_etiquetas_de_la_particion_nombrada_se_niega_sin_gastar` (nuevo) | — | `holdout-2` sin ninguna etiqueta, con su autorización válida: `KitError` «ningun caso suyo tiene etiqueta» (no `HoldoutCerradoError`: su motivo, no la puerta), y P1 ABIERTA |
| T3 `test_kappa_no_lee_los_retirados_de_la_particion_abierta` (nuevo) | — | un retirado de `holdout-2`, con etiqueta ilegible, no se lee al abrir `holdout-2` (2 unidades de 1 caso, el aviso de retirados, ningún aviso de reservados) y P1 GASTADA; y con solo el retirado etiquetado, `KitError` antes de gastar, P1 ABIERTA |
| T4 `test_kappa_con_holdout_exige_nombrar_una_particion_reservada_antes_de_tocar_nada` (nuevo) | — | con `holdout-1` y `holdout-2` etiquetadas y firmadas: sin partición, y con `dev`, `holdout-4`, `holdout-2.5`, `HOLDOUT-2` y ` holdout-2`, `ParticionDeKappaError` (un `KitError`); `abrir` y `gastar_pregunta`, espiadas, no se llaman; P1 ABIERTA |
| T5 `test_kappa_cli_con_holdout_sin_particion_sale_con_1_aunque_todo_este_firmado` (nuevo, `test_kit.py`) | — | el kit sintético con sus 5 casos etiquetados y las tres particiones firmadas citando P1 (donde el código de antes abría las tres): `--incluir-holdout --pregunta P1` sin `--particion` sale con 1, «falta --particion», nada calculado, P1 ABIERTA |

Las importaciones nuevas de `paquete.py` van DENTRO de cada test, para que `test_puerta_holdout.py`
se pueda ejecutar entero con el código de `main` en la comparación. Las líneas 36-114 de `main` de
ese fichero siguen idénticas en la rama (ahora 39-117, por las dos importaciones nuevas y el
`from typing import Any`): comparado por un guion que no imprime ninguna línea, mismo sha256 del
tramo (`8baa4a3a51f7…`). Recuento: 2389 → 2394 funciones de test.

Commit de F1: `243382d1`, con su `make check` (4029 passed, 6 xfailed, SELLO sobre el árbol
`76000790…`, 21 min).

## F2 · La puerta: la pregunta con su partición (D2, D3, D9)

**`src/botsito/cases/holdout.py`.**
- `_CAMPO_PARTICION`, que se busca JUSTO donde acaba `_PREGUNTA` (tras el estado): `| particion:`
  y el campo ENTERO hasta el siguiente `|` o el fin de línea, sin los blancos de los lados. Los
  blancos son `[ \t]`, no `\s`, para no saltar de línea. Así `holdout-2.5`, `holdout-22` o
  `holdout-2 bis` se leen como lo que son, y no como `holdout-2` (D2). El regex del boceto 02 de D8
  no cumplía D2 (lo dice el encargo); este se escribió de cero.
- `particiones_del_preregistro(texto) -> {id: particion o None}`, aparte de
  `preguntas_del_preregistro`, que sigue dando `id -> estado` (D3). Usa el mismo `_PREGUNTA`.
- En `motivos_de_cierre`, si la pregunta que cita la autorización existe en el pre-registro, tres
  motivos nuevos, cada uno con su texto (D3, niega por defecto):
  1. «no escribe que particion abre (`| particion: <nombre>` justo despues de su estado)»;
  2. «escribe la particion X, que no es una particion reservada (…)»;
  3. «abre X, no Y: una pregunta abre UNA particion, la que escribe su linea».

  Si la pregunta no existe o el pre-registro no está commiteado, la puerta ya estaba cerrada por
  su motivo de siempre, y no se añade otro.
- D9: el docstring de `preguntas_del_preregistro` ya no dice «dentro de `## Preguntas`». Dice lo
  que hace (lee todo el fichero) y por qué ADR-0096 §5 prohíbe una pregunta de ejemplo. El
  comportamiento no cambia, y lo fija un test.
- H8: el docstring del módulo decía que kappa pasa «via `casos_reservados`», y usa
  `casos_ocultos`; corregido. El módulo lleva además un párrafo «UNA PREGUNTA, UNA PARTICION», y
  `abrir` y `gastar_pregunta` lo nombran en sus docstrings.
- `gastar_pregunta` no cambia: su `replace` toca solo `estado: ABIERTA`, y la partición se
  conserva (T10).

**Tests de hoy que esperan apertura, con su partición en la línea sintética (ninguno borrado ni
debilitado):**
- `RELLENO` de `test_puerta_holdout.py` lleva `| particion: holdout-2 |` (la de `BUENA`). La
  llevan todos los tests que abren con él: `test_con_todo_en_orden_se_abre`,
  `test_una_autorizacion_sin_commitear_no_autoriza`,
  `test_cambiar_el_preregistro_despues_de_autorizar_cierra_la_puerta`,
  `test_un_bom_no_rompe_una_autorizacion_buena`, `test_una_pregunta_gastada_no_se_vuelve_a_abrir`,
  `test_abrir_exige_la_pregunta_que_la_autorizacion_cita`, los cinco de kappa de F1 y la tabla
  parametrizada de motivos, que sigue con sus 15 casos y sus agujas.
- `RELLENO` de `test_retirados.py`: lo mismo, para `holdout-2`.
- `_autorizar(repo, particiones, abre)` de `test_kit.py`: el parámetro nuevo `abre` es la
  partición que escribe la línea de P1, y sus dos llamadas pasan `abre="holdout-2"`.
- El test de la puerta real (cero preguntas), en las líneas 36-114 de `main`, no se toca:
  comprobado de nuevo, mismo sha256 del tramo.

**Tests nuevos:**

| test | qué afirma |
|---|---|
| T6 `test_la_pregunta_de_otra_particion_no_abre_esta` | P1 escribe `holdout-1` y la autorización de `holdout-2`, válida en todo lo demás, cita P1: un solo motivo, que nombra `'holdout-1'` y `'holdout-2'`, y `abrir` lanza |
| T7 `test_la_pregunta_sin_particion_no_abre` (6 casos) | P1 sin el campo (dos formas), con el campo vacío (dos) o con `particion:` fuera de su sitio (tras la descripción, con `|` o con coma), y la autorización válida: un solo motivo, «no escribe que particion abre», y `abrir` lanza |
| T8 `test_la_pregunta_con_un_nombre_que_no_es_reservado_no_abre` (6 casos) | `holdout-2.5`, `holdout-22`, `holdout-2 bis`, `HOLDOUT-2`, `holdout-4` y `dev`: un solo motivo, el del nombre inválido, y `abrir` lanza |
| T9 `test_una_pregunta_de_fidelidad_abre_su_particion` | P1 escribe `fidelidad-2` (con blancos de más alrededor) y la autorización es de `fidelidad-2`: cero motivos, `abrir` no lanza. Pasa también en `main` |
| T10 `test_gastar_conserva_la_particion_de_la_linea` | tras `gastar_pregunta`, el fichero es RELLENO con solo `ABIERTA` → `GASTADA`; `particiones_del_preregistro` sigue dando `holdout-2` |
| `test_una_linea_de_pregunta_cuenta_en_todo_el_fichero` (D9, añadido) | una línea con forma de pregunta bajo `## Notas` es una pregunta: fija lo que el docstring corregido dice. No estaba en la lista del encargo; se añade porque D9 pide no cambiar el comportamiento, y esto lo deja medido |

T6, T7 y T8 usan solo `motivos_de_cierre` y `abrir`, que existen en `main`, para que allí fallen
por lo que afirman. La única importación nueva (`particiones_del_preregistro`) va dentro de T10.
Recuento: 2394 → 2400 funciones de test.

## Anexo A · El informe del subagente `auditor-encargo` (fase 0, 2026-12-07)

Tal cual, salvo su última sección («Lecturas y comandos»), cuyo contenido va resumido en la fila de la
fase 0 de `HOLDOUT-EXPOSICIONES.md`.

### Auditoría del encargo · trabajo/kappa-una-particion · 2026-12-07

Resumen: 43 afirmaciones: 36 ciertas, 0 falsas y 7 con matiz. Hay 8 herencias que el encargo no recoge. Ninguna afirmación es FALSA, así que ninguna obliga a cambiar una decisión ni es motivo de PARADA. Tampoco aparece ningún llamante de producción de la puerta, aparte de kappa, que el cambio rompa.

Base medida en el árbol de la rama: HEAD = main = 3da70faf. Lo estadiado es solo la apertura. Los 15 puntos de la 0.0 se midieron contra `src/` y `tests/`, que la rama no ha tocado.

### Afirmaciones

**0.0 · Afirmaciones del consultor**

| # | Afirmación (literal del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | «el regex `_PREGUNTA` (hacia 88-91) captura `id` y `estado` y nada más, con re.MULTILINE» | CIERTA | `src/botsito/cases/holdout.py:88-91`: `^-\s*pregunta:\s*(?P<id>…)\s*\|\s*estado:\s*(?P<estado>\S+)`, con `re.MULTILINE`. No tiene más grupos. |
| 2 | «`RESERVADAS` es `PARTICIONES_RESERVADAS + PARTICIONES_RESERVADAS_FIDELIDAD` (fidelidad-1 a 3)» | CIERTA | `holdout.py:50`, `:56` y `:57`. |
| 3 | «`motivos_de_cierre` comprueba que la pregunta citada exista y esté ABIERTA (hacia 220-232) y no qué partición abre» | CIERTA | `holdout.py:220-231`. Solo se hace si `preregistro is not None`. La única partición que compara es la del campo `particion` de la AUTORIZACIÓN (`:191-192`), nunca la de la pregunta. |
| 4 | «`gastar_pregunta` reescribe la línea sustituyendo solo «estado: ABIERTA» por «estado: GASTADA» (hacia 294-299), así que un campo añadido detrás se conserva» | MATIZ | Lo que dice es cierto: `holdout.py:298` hace `linea.replace(f"estado: {ABIERTA}", f"estado: {GASTADA}", 1)` y el resto de la línea queda igual. El matiz es que el regex acepta `estado:\s*` (`:89`) y el replace busca el texto literal con UN espacio. Con una línea `estado:ABIERTA` o `estado:  ABIERTA`, la puerta la lee como ABIERTA, el replace no cambia nada y `:300` reescribe el fichero igual (normalizado como lo compara `_commiteado_y_sin_cambios`, `:133-134`). Resultado: la pregunta no se gasta y la puerta sigue abierta, «leída y no gastada» (`:272-274`). Es latente (hoy no hay ninguna pregunta), pero está en el mismo sitio que tocan D3 y T10, y el lector del campo `particion` tiene que ser coherente con esa tolerancia. |
| 5 | «`paquete.py`, `kappa_entre_sesiones` (hacia 1334): con `incluir_holdout` llama a `abrir` en un bucle sobre `sorted(por_particion)` y a `gastar_pregunta` una vez (1371-1373); existen `reservados`, `retirados`, `etiquetados` y `por_particion`» | CIERTA | `src/botsito/cases/paquete.py:1334`, `:1371-1373`, `:1352`, `:1354`, `:1359` y `:1364`. Detalle: `reservados` es `casos_ocultos(repo)` (`:1352`); hoy es el mismo mapa que `casos_reservados` (`holdout.py:456-464`). |
| 6 | «Con cero etiquetas reservadas ese bucle no itera y la pregunta se gasta igual» | MATIZ | Cierto (`paquete.py:1365-1373`), y además pasa más de lo que dice. (a) Al no llamarse a `abrir`, la pregunta se gasta sin comprobar ninguna autorización ni el pre-registro commiteado: `gastar_pregunta` solo exige que el fichero del ÁRBOL la declare ABIERTA (`holdout.py:279-293`). (b) Pasa lo mismo si todas las etiquetas reservadas son de RETIRADOS, porque `por_particion` sale de `etiquetados - retirados` (`:1365`). (c) Con `pregunta=""` (el valor por defecto) `gastar_pregunta` lanza. Para D5: hay que decidir si una partición con etiquetas solo de retirados cuenta como «sin etiquetas». |
| 7 | «El único llamante de `kappa_entre_sesiones` en src/ y scripts/ es `cli.py` (hacia 1841); la CLI exige `--pregunta` (hacia 1834) y no tiene `--particion`» | CIERTA | Grep en src/ y scripts/: solo `src/botsito/cli.py:1828` y `:1841`. `--pregunta` solo se exige con `--incluir-holdout` (`cli.py:1834`). El subparser `kappa` (`cli.py:3297-3314`) tiene `--sesion-a`, `--sesion-b`, `--pregunta` e `--incluir-holdout`, y nada más. |
| 8 | «El aviso de las excluidas se compone en paquete.py (hacia 1410-1416) y la CLI lo imprime como `AVISO:` en stderr; hoy, con `incluir_holdout`, no sale» | CIERTA | `paquete.py:1410-1416` y `cli.py:1852-1853`. Con `incluir_holdout`, `excluir = etiquetados & retirados` (`:1374`), así que `excluir - retirados` queda vacío y el aviso no sale. Los avisos de retirados (`:1404-1409`) y de no ciego (`:1396-1403`) sí salen. |
| 9 | «`test_puerta_holdout.py` tiene `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` (hacia 389)…; su pre-registro sintético `RELLENO` está hacia 161-164 y su ayuda `_repo` fija el nombre AUTORIZACION-holdout-2.md» | CIERTA | Leído por tramos sin tocar la 114: el test está en `:389-448`, `RELLENO` en `:161-164` y `_repo` en `:125-137` (el nombre fijo en `:131`). El test exige el fallo nombrando `AUTORIZACION-holdout-1.md` (`:443`) y que la pregunta siga ABIERTA (`:448`). |
| 10 | «`test_kit.py`: `test_kappa_desde_registros_y_cli` (hacia 741) lee tres particiones con una P1 (816-820), y la ayuda `_autorizar` (hacia 705-738) escribe la línea de P1 fija» | CIERTA | `tests/unit/test_kit.py:741`, `:816-820` y `:705-738`; la línea fija está en `:723`. El kit sintético tiene un caso en cada holdout (`:124`). `_autorizar` solo se usa en `:816`. |
| 11 | «`test_retirados.py` usa un `RELLENO` con una línea de pregunta sin partición (hacia 51)» | CIERTA | `tests/unit/test_retirados.py:51`. Ojo: ese fichero tiene un test que espera APERTURA (`:101-102`); está en 0.1 b). |
| 12 | «No hay ninguna otra línea `- pregunta:` ni otro uso de `incluir_holdout` en tests/unit ni tests/contract fuera de esos tres ficheros (y cadenas de test_revisor.py…)» | CIERTA | Grep en TODO `tests/` (también integration, regression, golden, fixtures, conftest y guarda_holdout), sin `test_puerta_holdout.py`: solo `test_kit.py:723` y `:807`, `test_retirados.py:51` y `test_revisor.py:169`, `:187` y `:223-224`. En `test_puerta_holdout.py`, `grep -c` da 2 líneas, que con lo leído son la `:163` y la `:442`. El hook casa por prefijo (`solo_lectura.py:122`), así que añadir `--particion` no le afecta. |
| 13 | «PREREGISTRO.md de main no tiene ninguna línea de pregunta y no existe ningún AUTORIZACION-*.md» | CIERTA | `grep -c -e "- pregunta:"` da 0 en el árbol y 0 en `main:`. Glob `docs/validation/AUTORIZACION-*`: ninguno. |
| 14 | «`.claude/hooks/solo_lectura.py` niega al revisor `--incluir-holdout`» | CIERTA | `solo_lectura.py:51` y `:122-123`. Vale también para el auditor (`:1-2`; `.claude/agents/auditor-encargo.md:11`). |
| 15 | «PROJECT_STATE.md lleva la deuda «UNA PREGUNTA ABRE N PARTICIONES…» (hacia 124) y la Next Action G nombra «la rama corta del arreglo de kappa_entre_sesiones»» | CIERTA | `git show main:PROJECT_STATE.md`: deuda en `:124` y G en `:32` («la rama corta del arreglo de kappa_entre_sesiones, antes de cualquier autorización de kappa»). En la rama, las mismas líneas. La deuda hermana, «No existe el comando que mida F26…», está en `:152`; la del fallback de `leer_fichero`, en `:125`. |

**Base, contrato y decisiones**

| # | Afirmación (literal del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 16 | «main en 3da70faf» | CIERTA | `git rev-parse main` da 3da70faf778e… |
| 17 | «tag stable/F40f-recorte-estado-2026-12 (apunta al merge 392ad267)» | CIERTA | `git rev-parse "stable/F40f-…^{commit}"` da 392ad2673bc8… |
| 18 | «sin ninguna rama trabajo/, feature/ ni fix/ abierta» | CIERTA en local | `git branch --list`: solo `main` y la rama nueva. No miré las ramas `fix/*` del remoto (ver «Lo que no pude comprobar»). |
| 19 | «Tag previsto al cerrar: stable/F40g-kappa-una-particion» | CIERTA | `git tag --list "stable/F40*"` llega a F40f; F40g está libre en local. |
| 20 | «PROJECT_STATE.md pesa 24.335 bytes y el tope es 25.000» | CIERTA | `git show main:PROJECT_STATE.md \| wc -c` da 24335; el tope está en `tests/unit/test_project_state.py:21`. Otra cifra publicada: `docs/state/HISTORIA.md:25889` da 24.509, pero es del commit `chore(cierre)` (bdd2c06a); el posterior 3da70faf deja los 24.335 medidos. |
| 21 | «Si tras la apertura pasa de 24.800, PARADA» | CIERTA (no se dispara) | `wc -c PROJECT_STATE.md` en la rama da 24403. |
| 22 | «riesgo: medio — cambia la puerta… no abre nada» | CIERTA | `docs/runbooks/CONTRATO-DE-RAMA.md:82-85`: medio si cambia código o tests y no la spec, el motor ni abre material. |
| 23 | «tramo: R5» | CIERTA | Ver la nota del tramo, debajo de esta tabla. |
| 24 | D1: «ADR-0033, enmienda del 2026-09-21, «Lo que NO cierra» (el arreglo es que el llamante nombre la partición y el resto siga en `excluir`)» | CIERTA | `docs/adr/0033-…md:206-214`. |
| 25 | D1: «ADR-0096 §4 (kappa, rama corta aparte, antes de cualquier autorización de kappa)» | CIERTA | `docs/adr/0096-…md:61-65`. |
| 26 | D1: «§5 (la primera pregunta se añade «ABIERTA y con su partición escrita»)» | CIERTA | `0096:77-79`. |
| 27 | D1: «hoja de ruta, R5.1, «Hecho cuando: la puerta abre una sola partición por pregunta»» | CIERTA | `docs/plan/HOJA-DE-RUTA.md:487`. |
| 28 | D1: «Atar la pregunta a su partición en la puerta… es decisión del consultor» | MATIZ | Es así: ningún ADR lo dice. ADR-0033 pone el arreglo en el LLAMANTE (`0033:213`) y ADR-0096 §5 solo dice que la línea lleva su partición, no que la puerta la compruebe (`0096:77-79`). Es coherente con ADR-0033 §4, que descarta autorizar por flag (`0033:104-105`): `--particion` no autoriza nada, solo nombra, y la puerta sigue mandando. La enmienda queda para el cierre, como dice el encargo. |
| 29 | D4: «(ADR-0041, el comentario junto a `retirados`)» | CIERTA | `paquete.py:1353`. |
| 30 | D5: «Hoy la gasta sin leer nada (PUERTA-POR-PREGUNTA.md, hacia las líneas 194-200)» | CIERTA | `docs/validation/PUERTA-POR-PREGUNTA.md:194-200`. Véase también el matiz del #6. |
| 31 | D6: «El orden comprobar → gastar → leer» | CIERTA | `paquete.py:1368-1384`. |
| 32 | D9: «El docstring… dice «dentro de `## Preguntas`» y el regex lee todo el fichero» | CIERTA | `holdout.py:140` frente a `:148` y `:88-91`. Además, `PREREGISTRO.md` no tiene ninguna sección `## Preguntas`: sus `## ` están en `:8`, `:16`, `:28`, `:107`, `:166`, `:185` y `:203`. |
| 33 | «sus líneas 36 a 114 trabajan sobre el repo real» | CIERTA para 36-113 | `:36` define `REPO`. Los tests de `:39-56`, `:59-66` y `:69-113` usan `REPO`. La 114 no la leí (ver «Lo que no pude comprobar»). |
| 34 | Apertura: «recuentos de casos por partición en ADR-0096 y en PROJECT_STATE.md, que ya son públicos en main» | CIERTA | `PROJECT_STATE.md:32` (de main) y `0096:126`. No copio las cifras. |
| 35 | 0.1 c): «ADR-0033 hacia 206-223» cita el test por su nombre | MATIZ | El nombre está en `0033:224`, una línea después del tramo citado. |
| 36 | 0.1 c): «PREREGISTRO.md líneas 22-24» | MATIZ | El párrafo va de `:22` a `:26`. «ABIERTA y con su partición escrita» y la invalidación de autorizaciones están en `:25-26`. |
| 37 | Comprobación: «T1, T3 y T4 fallan en main por la firma (TypeError)» | MATIZ | T1 y T3 sí, porque pasan `particion=`. La primera mitad de T4 («`incluir_holdout` sin partición») NO pasa `particion`, así que en main no da TypeError: corre el código viejo, que llama a `abrir` o gasta. Falla por comportamiento, que sí demuestra algo. La segunda mitad (partición fuera de RESERVADAS) sí da TypeError. |
| 38 | Comprobación: «T2, T5, T6, T7 y T8 fallan con el código de main y pasan en la rama» (como prueba de comportamiento) | MATIZ | T5 (CLI sin `--particion`, todo autorizado): en main devuelve 0 y gasta P1, así que falla por comportamiento. T6, T7 y T8 van por `motivos_de_cierre`, cuya firma no cambia: en main da `[]`, también por comportamiento. T2, en cambio, nombra una partición: por la función, en main da TypeError (`kappa_entre_sesiones` no tiene `particion`, `paquete.py:1334-1341`); por la CLI, argparse sale con 2 porque no conoce `--particion` (`cli.py:3607`). Es el mismo caso que T1 y T3: el comportamiento viejo de D5 (gastar sin etiquetas) solo se enseña aparte, con la llamada vieja. |
| 39 | «T9… (Este no rompe en main…)» | CIERTA | En main no se compara la partición de la pregunta. Con la autorización de fidelidad-2 válida, `motivos_de_cierre` da `[]` (`holdout.py:151-232`). |
| 40 | «Cada commit con tests nuevos sube el recuento de PROJECT_STATE.md, o state check falla» | CIERTA | `cli.py:130-138`, que compara con `contar_tests`. |
| 41 | «único fallo aceptado: test_state_check_ok_on_real_repo» | CIERTA | `tests/unit/test_cli.py:54`; `.claude/skills/entregar-rama/SKILL.md:83-84`; `HISTORIA.md:25871-25872`. |
| 42 | «El test de la puerta real (cero preguntas) no se toca» (y F2 no lo rompe) | CIERTA | `test_puerta_holdout.py:39-56`. Sin autorización, `motivos_de_cierre` vuelve en `holdout.py:168-170`, antes de cualquier motivo nuevo de D3. |
| 43 | F1: «funciona con líneas de pregunta sin partición, y así el commit queda verde» | CIERTA | F1 no toca `motivos_de_cierre` ni `_PREGUNTA`, así que los `RELLENO` sin partición siguen abriendo. |

**Nota del tramo.** `tramo: R5` es válido: `scripts/contrato_rama.py:129-152` acepta el id de un `## `. La entrada `### R5.1` existe (`HOJA-DE-RUTA.md:476-487`) y sus Refs llevan `NA:G` (`:477`), que es la letra que nombra esta rama (`PROJECT_STATE.md:32`). Su «Depende de» dice «nada para lo que queda» (`:484`), así que no hay nada sin hacer de lo que dependa.

¿Es la siguiente según la hoja? La hoja no fija un orden lineal, y `PROJECT_STATE.md:23` dice: «El orden lo decide el consultor en cada encargo». Lo abierto que la F señala, R4.7 y R4.10, depende de cosas externas: la prueba de FTMO (`:445`) y que el trader grabe julio de 2024 (`:469`). El encargo no explica por qué va ahora, pero D1 cita ADR-0096 §4 («antes de cualquier autorización de kappa»), que es el motivo.

Y un matiz para «Para la orden de cierre»: el «Qué es» de R5.1 (`:478-483`) incluye además el comando de medida de F26 y pedir febrero. ADR-0096 §4 deja R5.1 pendiente con DOS dueños (`0096:64-65`). El «Hecho cuando» (`:487`) solo nombra la puerta.

### Lo que el repo pide y el encargo no recoge

| # | Qué | Dónde lo pide | Evidencia |
|---|---|---|---|
| H1 | `knowledge/cases/fidelidad/README.md:51-54` dice que «Antes de la PRIMERA autorización hay que cerrar el agujero de `kappa_entre_sesiones`: tras pasar la puerta, `excluir` queda vacío…» y que «`PREREGISTRO.md` sigue vacío». Las dos cosas ya eran falsas: la primera la desmiente ADR-0033 desde el 2026-09-21 (`0033:216-224`) y la segunda, ADR-0096. Tras esta rama, el defecto del que habla ya está cerrado. Está en `knowledge/` (protegida), así que va a «Para la orden de cierre». La lista de 0.1 c) y d) no lo nombra. | `CLAUDE.md`, «Nada afirma más de lo que su cita sostiene» | Read de `:49-56`. |
| H2 | ADR-0036 y ADR-0037 citan el defecto de kappa como bloqueante para abrir o firmar. Según los grep, `0036:51` («**FRENO, y es bloqueante.** `kappa_entre_sesiones` deja `excluir` vacío…»), `0036:159` («No cierra el defecto de `excluir`… bloqueante para abrir, §6») y `0037:277`. El encargo solo propone enmendar ADR-0033. No los leí (regla 2): hay que decidir si llevan enmienda o recuadro al cierre. | Los propios ADR (se marcan como freno) | `Grep` con conteo en docs/adr: 0036 tiene 3 coincidencias y 0037, 1. Las líneas salieron impresas en el primer grep. |
| H3 | Dos tests de contrato vigilan lo que va a cambiar. (a) `test_solo_la_puerta_nombra_la_carpeta_del_holdout`: ningún fichero de `src/` salvo `holdout.py` puede contener `cases/holdout`, así que la ayuda de `--particion` en `cli.py` o un mensaje nuevo de `paquete.py` no pueden nombrar la carpeta. (b) `test_el_valor_de_una_etiqueta_solo_se_lee_con_los_reservados_excluidos`: `etiquetas_de_registros(` solo se llama desde `paquete.py`. | `tests/contract/test_import_contracts.py:198-214` y `:217-234` | Read. |
| H4 | La salida 1 de D7 y T4/T5 depende de dos cosas. Primera: `kit_kappa` solo captura `_kit_errores()` más `HoldoutCerradoError` (`cli.py:1831`, `:1442-1472`), así que el «error propio» de D4 tiene que ser `KitError`, `HoldoutCerradoError` o una subclase; si no, la CLI acaba en traceback. Segunda: si `--particion` lleva `required=True` o `choices=`, argparse sale con 2 y no con 1 (`cli.py:3607`, `parser.parse_args`). Hay que comprobarlo a mano, como ya se hace con `--pregunta` (`cli.py:1834`). | El mecanismo de la CLI | Read. |
| H5 | El texto propuesto para `PREREGISTRO.md:22-26` no puede llevar la forma de D2 al principio de una línea (`^-\s*pregunta:`). ADR-0096 §5 lo prohíbe «tampoco como ejemplo, porque la puerta la leería como viva» (`0096:77-79`), y `test_puerta_holdout.py:56` exige `preguntas_del_preregistro(texto) == {}` sobre el fichero real. Dentro de la línea y entre acentos graves, sí. Es la lección de ERRORES-RECURRENTES (fila de `:112`): antes de ordenar que se escriba en un fichero que lee una puerta, se mide qué comprueba. | ADR-0096 §5; `test_puerta_holdout.py:56`; `ERRORES-RECURRENTES.md:112` | Read y grep. |
| H6 | La deuda de `PROJECT_STATE.md:125` (fallback de `leer_fichero`) sigue siendo cierta, pero D3 cambia su efecto. `leer_fichero` llama a `abrir(..., RESERVADAS[0], …)` (`holdout.py:331`), así que tras F2 una carpeta desconocida solo se lee si la pregunta nombra `holdout-1`. El texto de «Para la orden de cierre» podría decirlo. | `PROJECT_STATE.md:125` | Read. |
| H7 | El comando de comprobación `uv run pytest … tests/unit/test_retirados.py` corre `test_el_repo_real_retira_cinco_y_ninguna_salida_los_nombra` (`:151-184`). Ese test ejecuta `kit check` y `fidelidad check` sobre el repo REAL, y eso lee velas de días reservados: no es abrir (ADR-0021 §1), pero se declara por recuento. La fila del día de HOLDOUT, que hoy habla de los `make check`, conviene que diga que el pytest suelto lee lo mismo. | `CLAUDE.md`, «Que se puede mirar», punto 2 y «Toda exposicion se declara» | Read de `test_retirados.py:151-184`. |
| H8 | El docstring del módulo `holdout.py:12` dice «(`kappa_entre_sesiones`, via `casos_reservados`)», pero kappa usa `casos_ocultos` (`paquete.py:1352`). Es una imprecisión vieja en una ruta permitida, del mismo tipo que D9. | `CLAUDE.md`, «Nada afirma más de lo que su cita sostiene» | Read. |

**Inventario 0.1, mi lectura independiente**

a) Llamantes, sin contar las definiciones:

- **`abrir`**
  - src: `holdout.py:331` (`leer_fichero`), `holdout.py:474` (`abrir_caso`) y `paquete.py:1372` (kappa).
  - tests: `test_puerta_holdout.py:51` (repo real), `:174`, `:213`, `:241`, `:302`, `:310`, `:326` y `:328`; `test_retirados.py:101`.
- **`gastar_pregunta`**
  - src: `paquete.py:1373`.
  - tests: `test_puerta_holdout.py:304`, `:334`, `:335` y `:337`.
- **`preguntas_del_preregistro`**
  - src: `holdout.py:221` y `:284`.
  - tests: `test_puerta_holdout.py:56`.
- **`motivos_de_cierre`**
  - src: `holdout.py:248`.
  - tests: `test_puerta_holdout.py:173`, `:176`, `:210`, `:222`, `:225`, `:227`, `:234`, `:238`, `:246`, `:262`, `:276`, `:283-284`, `:301`, `:306` y `:319`.
- **`leer_fichero` de la puerta**
  - Ningún llamante en src ni en scripts. Los de `data/dataset.py:48` y `:442` son de `data.velas`, otra función.
  - tests: `test_puerta_holdout.py:62`, `:64` y `:66` (repo real), `:357` y `:363`.
- **`abrir_caso`**: ninguno en src ni en scripts; `test_retirados.py:102` y `:105`.
- **`casos_medidos`**: ninguno en src ni en scripts; `test_retirados.py:96`, `:97`, `:112`, `:147` y `:161`.
- **`kappa_entre_sesiones`** en tests: `test_puerta_holdout.py:442` por la función, y `test_kit.py` por la CLI (`:799`, `:808`, `:811`, `:817`, `:825` y `:843`).

Conclusión: no hay ningún llamante de producción, aparte de kappa, que el cambio rompa.

b) Tests que esperan que la puerta ABRA con un pre-registro sintético y romperán con F2:

- `test_puerta_holdout.py`:
  - `:171` (`:173-174`);
  - `:216` (`:225`);
  - `:230` (`:234` y `:246`);
  - `:260` (`:262`);
  - `:289` (`:301-302`);
  - `:323` (`:326`; además, el mensaje de `:327-328` solo sale si `motivos` está vacío).
- `test_retirados.py:92` (`:101-102`).
- `test_kit.py:741` (`:817-820`).
- El `:389`, reescrito en F1.
- Los nuevos T1, T3 y T5, cuando llegue F2.

Para T2: tras F2 tiene que afirmar el MENSAJE de «sin etiquetas». Si no, con una línea sin partición pasa por el motivo equivocado (la puerta cerrada), con el mismo error y la pregunta igual de ABIERTA.

Los parametrizados de `:206` no rompen, porque usan `any(aguja in m)`.

c) Dónde se documenta la forma de la línea o el uso de `--incluir-holdout`:

- **Rutas permitidas:** `holdout.py:137-147` (D9), `cli.py:1834-1839` y `:3302-3314`, `paquete.py:1342-1347`.
- **Protegidas:**
  - `PREREGISTRO.md:22-26`;
  - `0033:206-224`;
  - `knowledge/cases/fidelidad/README.md:51-54` (H1);
  - `HOJA-DE-RUTA.md` R5.1.
- **Sin cambio necesario:** `knowledge/cases/kit/README.md:30-32` y `docs/plan/features/F10-elicitation-kit.md:124`, que documentan `kit kappa` sin `--incluir-holdout`.
- **Ninguna mención:** `CLAUDE.md`, `docs/runbooks/**`, `.claude/skills/**` y `docs/plan/**`. No nombran ni la forma de la línea ni `--incluir-holdout` (grep de `AUTORIZACION-|gastar_pregunta|preguntas_del_preregistro|_PREGUNTA|estado: ABIERTA` y de `incluir-holdout|kit kappa`: vacío en esas rutas).
- **Quién nombra el test que se renombra:**
  - `0033:224`;
  - `PUERTA-POR-PREGUNTA.md:191`;
  - `PREREGISTRO-INVENTARIO.md:151` y `:167`, que cita líneas viejas (`:373-432`);
  - `HISTORIA.md`, 2 veces, y solo se amplía;
  - el encargo.
  - `HOLDOUT-EXPOSICIONES.md`: 0 (contado con `grep -c`).
- **Informes cerrados que se quedan como historia sin ser falsos:** `GUARDA-DE-HOLDOUT.md:108`, que da las 10 unidades sintéticas de `test_kit`, y `V6-FUERA-DEL-HOLDOUT.md:122`.

d) Quién cita la deuda del punto 15 o «No existe el comando que mida F26…»:

- `PROJECT_STATE.md:32`, `:124` y `:152`;
- `HOJA-DE-RUTA.md:481-483`;
- `docs/validation/HOJA-DE-RUTA.md:163-166`;
- `PREREGISTRO-INVENTARIO.md:146-171`, `:616`, `:678`, `:823` y `:838-848`;
- `PREREGISTRO.md:208-209` («El comando que mide F26 no existe…», que sigue cierto);
- `ADR-0096` `:61-65` y `:190`;
- `0033:208-214`;
- H1 y H2;
- `CAMINO-DE-FIDELIDAD.md:141`, `F14A-INGESTA.md:499` y `SEPTIEMBRE-SORTEO.md:97`, informes cerrados;
- `docs/HANDOFF.md:459` y `:498`, congelado.

### Comandos del encargo

| # | Comando | Existe y se ejecuta así | Evidencia |
|---|---|---|---|
| C1 | `uv run botsito state check` | Sí | `cli.py:3167-3169`. |
| C2 | `uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py -q` | Sí; los tres ficheros existen | Ver H7: corre comandos sobre el repo real. |
| C3 | `make check > make-check.log 2>&1` | Sí | `Makefile:82`. |
| C4 | `kit kappa --incluir-holdout` (no se ejecuta sobre el repo real) | Existe | `cli.py:3306-3314`. |
| C5 | T5: `kit kappa … --incluir-holdout --pregunta P1` sin `--particion` | Existe hoy; `--particion` todavía no | `cli.py:3297-3314`; ver H4 para la salida 1. |
| C6 | Skills `abrir-rama`, `fase-cero`, `comparar-con-main` y `entregar-rama`; subagentes `auditor-encargo` y `revisor` | Existen | `ls .claude/skills .claude/agents`. |
| C7 | Push como `fix/kappa-una-particion` | Forma `git push origin trabajo/<x>:refs/heads/fix/<x>` | `entregar-rama/SKILL.md:29-30` y `:76`. |
| C8 | `git apply` (prohibido) | No se usa | El encargo lo prohíbe. |

### Lo que no pude comprobar

- **La CI de main sobre 3da70faf y las ramas `fix/*` del remoto.** Necesita red o `gh`, fuera del repo (regla 3).
- **El contenido de la línea 114 de `test_puerta_holdout.py`**, y si «el propio comentario del test» da ese día por quemado. Lo impide la regla 1. Las líneas 111-113 cierran un `assert` y las 115-116 están en blanco, así que lo que hay en la 114 está dentro del test de `:69`.
- **Los dos bocetos de D8 del Escritorio.** Lo impide la regla 3.
- **ADR-0036 y ADR-0037 (H2), y la sección «Impacto» de ADR-0096 (`:190`).** Lo impide la regla 2. Solo vi las líneas que imprimió el grep.
- **`knowledge/cases/holdout/README.md`**, que según `PROJECT_STATE.md:166` dice quién autoriza y cómo. Lo impide la regla 3. Si describe el procedimiento de autorización, puede pedir un texto en «Para la orden de cierre».
- **Si el clasificador dejará empujar a `fix/` con Aleks dormido.** En ramas anteriores el push lo lanzó Aleks con «!»; `entregar-rama/SKILL.md:31-32` manda darle el comando. No es medible desde aquí.
- **Si la fila de apertura de HOLDOUT lleva su «¿Quema?»: no.** Solo conté tokens de la fila añadida: no lleva ningún `caso-`; lleva la fecha de hoy y el nombre de la rama, y está al final de la última tabla, sin filas `|` detrás. No la leí entera.

### Lo más grave

Ninguna afirmación es FALSA y las decisiones se apoyan en lo que el repo dice. Hay tres cosas que cambian lo que la sesión tiene que hacer.

1. **La comprobación contra main está mal repartida (#37 y #38).** T2 solo puede llamar nombrando la partición, por la función o por la CLI. En main eso falla por la firma (TypeError, o salida 2 de argparse), igual que T1 y T3, y no demuestra D5. El comportamiento viejo (la pregunta se gasta sin etiquetas y sin comprobar ninguna autorización, #6) hay que enseñarlo aparte, con la llamada vieja. Al revés, la primera mitad de T4 sí falla en main por comportamiento.
2. **Tras F2, T2 tiene que afirmar su mensaje**, o pasará por el motivo equivocado.
3. **El cierre tiene huecos que la lista de 0.1 c) y d) no ve**:
   - `knowledge/cases/fidelidad/README.md:51-54`, ya falso y que tras esta rama habla de un defecto cerrado (H1);
   - los frenos de ADR-0036 y ADR-0037 (H2);
   - la trampa de ADR-0096 §5 más `test_puerta_holdout.py:56`: el texto nuevo de `PREREGISTRO.md` no puede empezar una línea con `- pregunta:` (H5).

Como riesgo de implementación (H3 y H4): la salida 1 exige que el error propio de D4 sea `KitError` o `HoldoutCerradoError`, y que `--particion` no lleve `required` ni `choices`; ningún texto nuevo de `src/` fuera de la puerta puede nombrar `cases/holdout`. Hay también un hueco latente en `gastar_pregunta` (#4): una línea con otro espaciado tras `estado:` se lee ABIERTA y no se gasta. No es de esta rama, pero está donde trabajan D3 y T10.

### Lecturas y comandos (para la fila de HOLDOUT-EXPOSICIONES)

Las lecturas y comandos del auditor, con lo sensible que vio sin copiarlo, están declarados en la fila
de la fase 0 de `HOLDOUT-EXPOSICIONES.md` (2026-12-07); aquí no se repiten.

## Estado

EN CURSO.
