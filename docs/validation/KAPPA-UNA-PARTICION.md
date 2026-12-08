# KAPPA-UNA-PARTICION · Una pregunta del pre-registro abre una sola partición reservada

> PLANTILLA: informe de la rama `trabajo/kappa-una-particion`. Estado: LISTA PARA REVISIÓN, NO
> CERRADA (el estado, también al final). La base, la 0.0, el inventario, lo hecho por fase, la tabla de tests, la comparación con
> `main`, las desviaciones, «Lo que no se pudo medir o decidir», la CI, el revisor y «Para la orden
> de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/kappa-una-particion`, abierta el 2026-12-07 desde `main` en 3da70faf (el commit de
estado sobre el merge 392ad267 del tag `stable/F40f-recorte-estado-2026-12`). Encargo:
`docs/encargos/trabajo-kappa-una-particion.md`. Tramo: R5. Riesgo: medio. Tag previsto al cerrar:
`stable/F40g-kappa-una-particion` (no se crea en esta rama). La rama no abre material ni ejecuta
`kit kappa --incluir-holdout` sobre el repo real.

Uso del plan al abrir: no medido (Aleks duerme). Uso del plan al entregar: no medido (Aleks duerme).

> **RECUADRO DE CORRECCIÓN (2026-12-08, rama `trabajo/puerta-antes-de-f26`, ADR-0033).**
> Tres cosas que este informe deja pendientes las cierra esa rama, antes de la primera
> pregunta (ADR-0033, enmienda del 2026-12-08; `PUERTA-ANTES-DE-F26.md`):
>
> - «Leída y no gastada»: las viñetas «Leída y no gastada» y «Con un id repetido» de «Lo
>   que no se pudo medir o decidir», y la deuda propuesta en «Para la orden de cierre».
>   `gastar_pregunta` niega sin escribir si la pregunta no quedaría GASTADA, y un id
>   repetido cierra la puerta.
> - El kappa con la partición nombrada en una sola ronda (la viñeta «Con etiqueta de la
>   partición nombrada en una sola de las dos rondas»): se niega antes de abrir y de
>   gastar.
> - El fallback de `leer_fichero`: ya no existe, y lo que no es de una partición conocida
>   se niega sin `abrir`. Lo citan H6 y la tabla a) del inventario de la fase 0, el
>   requisito 5 de «El encargo, punto por punto», la viñeta «El fallback de
>   `leer_fichero`» y, en el Anexo B, las citas comprobadas y el punto 2 del eje (b). Las
>   citas son `holdout.py:331`, la línea en el `main` de antes de
>   `trabajo/kappa-una-particion` (3da70faf), y `holdout.py:395`. En el tag F40g, y en el
>   `main` de antes de `trabajo/puerta-antes-de-f26` (f373c298), es la `:403`.
>
> Lo que este informe dice de sus dueños deja de ser cierto: «queda como deuda con
> dueño, la rama del comando de F26», «el fallback es de la rama siguiente» y «su dueño
> no cambia». Junto a cada pasaje va su recuadro, y el cuerpo no se edita.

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
6. 2026-12-07, hacia las 11:30, en la comparación con `main`: un test desechable, solo para el clon
   de `main` (el montaje de T2 llamado sin `particion`, para enseñar el D5 viejo), que importaba los
   auxiliares de `tests.unit.test_puerta_holdout`. La guardia negó importar un módulo que no podía
   resolver desde un fichero que no es de `main`, y dio la forma alternativa: «sin cargarlo». Se
   siguió: el test llevó dentro sus propios auxiliares.
7. Acto seguido, el mismo test autocontenido: la guardia negó `git -C` con una ruta dinámica
   (`tmp_path`) dentro de su `subprocess.run`, y pidió rutas literales. Se siguió: una carpeta
   desechable fija, `D:/cm/d5`, escrita literal.
8. Acto seguido: la guardia negó `git init` dentro de ese código (subcomando fuera de su lista
   cerrada, «puede ejecutar codigo»). Su forma alternativa (el guion con Write y su ejecución en otra
   llamada) era la que ya se seguía, y no hay otra. No se rodeó y no es PARADA: esa demostración no
   la pide el encargo (ver «Desviaciones», 1). El fichero desechable se borró del clon sin llegar a
   ejecutarse, y `D:/cm/d5` no llegó a crearse.

## Fase 0 (2026-12-07)

Medida sobre `main` (3da70faf; la rama aún no cambia código). El subagente `auditor-encargo` se
lanzó a las 08:57 con la regla de la línea 114 y, de `docs/adr/`, solo ADR-0033 (líneas 70-110 y
195-225) y ADR-0096 («Decision» desde §4, y sus alternativas), y volvió hacia las 09:11. La sesión
midió lo mismo por su cuenta: `tests/unit/test_puerta_holdout.py` se leyó solo con Read en los tramos
1-35, 36-113 y 115-448 (el final), y ningún grep impreso lo incluyó (los greps sobre `tests/` lo excluyen con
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

Commit de F2: `7cb7c80d`, con su `make check` (4045 passed, 6 xfailed, SELLO sobre el árbol
`3f9d39a0…`, 23 min; 16 más que en F1, porque T7 y T8 llevan 6 casos cada uno).

## Comparación con `main` (skill `comparar-con-main`, 2026-12-07, 11:20-11:40)

**Antes**, en el repo real: `git status --short` vacío; `git branch --list` = `main` y la rama;
`git tag -l | wc -l` = 192; `git worktree list` = solo el repo. **Los clones:** `git worktree add
--detach D:/cm/main main` (3da70faf) y `git worktree add --detach D:/cm/rama HEAD` (7cb7c80d), en D:
y no en `C:\cm` porque a C: le quedan 13 GB y cada clon crea su `.venv` (ruta igual de corta). Lo que
se ejecuta son tests sintéticos sobre `tmp_path`: no leen `data/` ni velas, y no hizo falta
`settings.local.toml`. **Ningún test del repo real corrió en un clon**: cada test se nombró por su
id, así que no corrió ninguno de las líneas 36-114 de `main`.

**1. Los tests de la rama con el código de `main`.** En `D:/cm/main`, `test_puerta_holdout.py` y
`test_kit.py` de la rama (copiados del árbol, idénticos) y `uv run pytest -p no:randomly -q
--tb=line -rA` con 13 ids (23 casos con los parametrizados). Salida: exit 1, 21 FAILED y 2 PASSED,
y el código que se importa es el del clon (`D:\cm\main\src\botsito\cases\holdout.py`, en el
ImportError de T10):

| test | en `main` | lo que dice la salida |
|---|---|---|
| T5 `test_kappa_cli_con_holdout_sin_particion_sale_con_1_aunque_todo_este_firmado` | FAILED, por comportamiento | `test_kit.py:881: assert 0 == 1`: `main` sale con 0, porque abre las tres y calcula |
| T6 `test_la_pregunta_de_otra_particion_no_abre_esta` | FAILED, por comportamiento | `:368: AssertionError: []`: cero motivos, la puerta abre |
| T7 `test_la_pregunta_sin_particion_no_abre` (6) | 6 FAILED, por comportamiento | `:395: AssertionError: []`, las seis |
| T8 `test_la_pregunta_con_un_nombre_que_no_es_reservado_no_abre` (6) | 6 FAILED, por comportamiento | `:413: AssertionError: []`, las seis |
| T4 `test_kappa_con_holdout_exige_nombrar_una_particion_reservada_antes_de_tocar_nada` | FAILED, por comportamiento | `:720: Failed: DID NOT RAISE KitError`: sin partición, `main` llama a `abrir` (espiada) y lee |
| T2 `test_kappa_sin_etiquetas_de_la_particion_nombrada_se_niega_sin_gastar` | FAILED, por la firma | `:564: TypeError: kappa_entre_sesiones() got an unexpected keyword argument 'particion'` |
| T1, T3 y el reescrito | FAILED, por la firma | el mismo TypeError, en `_kappa` (`:564`) |
| T10 `test_gastar_conserva_la_particion_de_la_linea` | FAILED | `ImportError: cannot import name 'particiones_del_preregistro'` (la función es nueva) |
| `test_kappa_desde_registros_y_cli` (ajustado) | FAILED | `test_kit.py:815`: `'falta --particion'` no está en la salida, que es la negativa de `main` por ADR-0021 §3 nombrando `AUTORIZACION-holdout-1.md` |
| T9 `test_una_pregunta_de_fidelidad_abre_su_particion` | PASSED | como prevé el encargo |
| `test_una_linea_de_pregunta_cuenta_en_todo_el_fichero` (D9) | PASSED | el comportamiento no cambia |

**2. Los mismos 13 ids en `D:/cm/rama`:** exit 0, 23 PASSED.

**3. El comportamiento de `main` con el test viejo que fijaba el defecto** (para T1, T3 y T4 y el
reescrito, que en `main` caen por la firma):
- `test_una_pregunta_abre_todas_las_particiones_con_etiqueta`, el de `main`, en `D:/cm/main` (con sus
  ficheros de test restaurados, `git restore --source=HEAD`): **PASSED**, exit 0. El defecto está: con
  etiqueta en `holdout-1` y `holdout-2` y firmada solo `holdout-2`, `main` exige la firma de
  `holdout-1` para contestar una pregunta sobre `holdout-2`.
- El mismo test, el de `main`, en `D:/cm/rama` (`git restore --source=main`): **FAILED** en su línea
  443, con
  `assert 'AUTORIZACION-holdout-1.md' in "abrir material reservado exige nombrar la UNICA particion que se abre, una de (...) (ADR-0096 §4); no se ha llamado a la puerta ni se ha gastado nada"`,
  de `ParticionDeKappaError`. La llamada sin partición ya no llega a la puerta. El mensaje de fallo del
  test viejo («si esto deja de fallar, HAY FUGA») no describe lo que pasa: no hay fuga, porque la
  llamada se niega antes de leer nada.

**4. El D5 de `main` (T2)** no se enseñó en vivo: el test desechable que lo hacía lo negó la guardia
tres veces (negativas 6 a 8) y no llegó a ejecutarse. Lo que hace `main`: el código de
`paquete.py:1371-1373` de `main` (el bucle de `abrir` sobre `por_particion` y, detrás, `gastar_pregunta`
sin condición) y la medida de `PUERTA-POR-PREGUNTA.md:194-200` («`P1 GASTADA despues: True`», con
cero `LABEL_CASE`).

**Después:** `git worktree remove --force` de los dos clones (`--force` porque cada uno tenía su
`.venv` sin seguir, y el de `main` la copia de `test_puerta_holdout.py`), `git worktree prune`. Repo
real: `git worktree list` = solo el repo; `git status --short` vacío; `git branch --list` = `main` y la
rama; 192 tags; `git ls-remote --heads origin` = solo `main`. Los logs de la comparación quedan fuera
del repo, en `D:/cm/*.log`.

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Base: `main` en 3da70faf, tag F40f sobre 392ad267, sin otras ramas, CI de `main` verde, ninguna otra sesión | Hecho | «La base», arriba |
| 2 | PROJECT_STATE ≤ 24.800 tras la apertura | Hecho | 24.403 bytes; hoy, también 24.403 |
| 3 | Contrato tal cual | Hecho | `contrato.yaml` (commit 0f556ed1); `CONTRATO:` verde en cada `make check` |
| 4 | No se abre ningún holdout; ninguna línea de pregunta ni autorización; ni `PREREGISTRO.md` ni `knowledge/` | Hecho | `git diff --stat main...HEAD`: 12 ficheros, 11 de `rutas_permitidas` y `contrato.yaml` |
| 5 | Ni el comando de F26 ni el fallback de `leer_fichero` | Hecho | ningún cambio de `holdout.py` toca `leer_fichero` ni `RESERVADAS[0]` (`holdout.py:395`): 0 líneas cambiadas que los nombren |
| 6 | Ninguna cifra, umbral ni ADR | Hecho | el diff no toca `knowledge/` ni `docs/adr/` |
| 7 | Nada del trader; `kit kappa --incluir-holdout` nunca sobre el repo real | Hecho | solo se ejecutaron tests sintéticos y `make check` |
| 8 | La línea 114: lectura por tramos, ningún grep que la imprima, los subagentes avisados, 36-114 sin editar | Hecho | greps con `!**/test_puerta_holdout.py`; el auditor y el revisor, con la regla en su encargo; tramo 36-114 de `main` idéntico en el árbol (sha256 `8baa4a3a51f7…`, comprobado en F1 y en F2) |
| 9 | D1: los dos cambios en esta rama | Hecho | F1 (kappa y CLI) y F2 (puerta) |
| 10 | D2: la forma de la línea y el campo entero | Hecho | `_CAMPO_PARTICION`; T7 y T8 |
| 11 | D3: tres motivos con su texto; niega por defecto; función aparte; `gastar_pregunta` conserva el campo | Hecho | `motivos_de_cierre`; `particiones_del_preregistro`; T6, T7, T8, T10 |
| 12 | D4: `particion`, comprobación primero con error propio, abre solo esa, las demás y los retirados en `excluir`, el aviso sin la abierta | Hecho | `ParticionDeKappaError`; T1, T3, T4; el reescrito |
| 13 | D5: sin etiquetas, se niega antes de gastar | Hecho | T2; T3 (solo retirados) |
| 14 | D6: el orden comprobar → gastar → leer | Hecho | `paquete.py`: `abrir` → `gastar_pregunta` → `excluir` y `etiquetas_de_registros`; T1 (GASTADA tras leer), T2 y T4 (ABIERTA si no se abre) |
| 15 | D7: la CLI exige `--pregunta` y `--particion`; error, salida 1, sin tocar nada | Hecho | `cli.py`, antes de cargar el feedback; T5 y `test_kappa_desde_registros_y_cli` |
| 16 | D8: los bocetos, solo leídos; sin `git apply`; el código, escrito de cero | Hecho | se leyeron los dos `.patch` y nada más de esa carpeta (fase 0); el regex es otro |
| 17 | D9: el docstring corregido, sin cambiar el comportamiento | Hecho | `holdout.py`; `test_una_linea_de_pregunta_cuenta_en_todo_el_fichero` |
| 18 | Apertura: fila de HOLDOUT con la exposición del auditor del consultor, sin ids, fechas ni cifras | Hecho | fila 1 del 2026-12-07 (commit 0f556ed1) |
| 19 | Fase 0: el auditor con la regla de la 114 y los ADR acotados; 0.0 de 15; 0.1 a-d; PARADA solo en sus tres casos | Hecho | «Fase 0»; Anexo A; ninguna PARADA |
| 20 | F1: T1-T5; reescribir el test del defecto con nombre nuevo; ajustar `test_kappa_desde_registros_y_cli`; test por test en el informe | Hecho | «F1» (commit 243382d1) |
| 21 | F2: T6-T10; los tests que abren reciben su partición; ninguno borrado ni debilitado; el de la puerta real sin tocar | Hecho | «F2» (commit 7cb7c80d) |
| 22 | El recuento de tests en cada commit con tests nuevos | Hecho | 2389 → 2394 (F1) → 2400 (F2); `state check` OK |
| 23 | Comparación: T2, T5, T6, T7 y T8 fallan en `main` y pasan en la rama | Hecho, T2 de otra forma | «Comparación con `main`», 1 y 2; T2 cae en `main` por la firma (Desviaciones, 1) |
| 24 | Comparación: T1, T3 y T4, el comportamiento de `main` con el test viejo | Hecho | «Comparación con `main`», 3 |
| 25 | Push como `fix/kappa-una-particion` y CI de Linux, con números de run | Hecho | «CI de Linux»: run 47875595617, solo el fallo aceptado; el run del último commit, en el mensaje final |
| 26 | El revisor, con la regla de la 114 y el alcance expreso; su informe pegado | Hecho | Anexo B, tal cual; «Lo que se hizo con los hallazgos del revisor» |
| 27 | El informe con sus secciones | Hecho | este fichero |
| 28 | Fila de HOLDOUT de cada día con `make check`, antes del primero | Hecho | todo el trabajo, el 2026-12-07; filas 1 y 2 de ese día |
| 29 | El uso del plan al abrir y al entregar | Hecho | «no medido» en los dos sitios |
| 30 | La frase final | Hecho | «Estado» |

## Desviaciones

1. **T2 falla en `main` por la firma, no por comportamiento.** El encargo la pone con T5-T8, pero T2
   tiene que nombrar la partición y en `main` eso da TypeError (ya lo advirtió el auditor, #38). El
   D5 de `main` se cita del código y de la medida de `PUERTA-POR-PREGUNTA.md:194-200`; la
   demostración en vivo la negó la guardia (negativas 6 a 8).
2. **La primera mitad de T4 falla en `main` por comportamiento**, no por la firma como dice el encargo
   («DID NOT RAISE»: sin partición, `main` abre y lee). La segunda mitad no llega a correr en `main`.
3. **Un test más de los pedidos:** `test_una_linea_de_pregunta_cuenta_en_todo_el_fichero`, que fija lo
   que el docstring corregido de D9 dice. Y T7 y T8 llevan seis casos cada uno, más que los ejemplos
   del encargo. T7 añade el campo vacío y el campo fuera de su sitio; T8, `holdout-22`,
   `holdout-2 bis`, `HOLDOUT-2`, `holdout-4` y `dev`. T3 lleva una segunda mitad (solo retirados
   etiquetados → se niega antes de gastar), por la decisión 1 de la fase 0. T5 afirma además el
   texto «falta --particion».
4. **H8 corregido** (el docstring del módulo nombra `casos_ocultos`): no lo pedía el encargo; mismo
   fichero, ruta permitida.
5. **La comprobación de D7 va antes de cargar el feedback**; en `main` iba después. Así «sin tocar
   nada» incluye no leer los registros.
6. **`_autorizar(repo, particiones, abre)`**: el parámetro nuevo es obligatorio, no opcional. Así
   cada llamada dice qué partición escribe la línea de P1.
7. **Los clones, en `D:\cm`** y no en `C:\cm`, por el espacio de C:.
8. **Se borraron las cuatro sesiones de temporales de pytest de C:** (disco lleno en la fase 0; «El
   disco lleno»).

## Lo que no se pudo medir o decidir

- **«Leída y no gastada», latente en cuatro formas de la línea de pregunta, sin arreglar.** Es de
  antes de la rama: ni `_PREGUNTA` ni `gastar_pregunta` cambian, y la rama no lo empeora. Medido el
  2026-12-07 a las 12:40, sin git, en un directorio desechable de la carpeta de trabajo
  (`medir_gastar.py`: escribe el pre-registro, llama a `gastar_pregunta` y compara los bytes):

  | línea de P1 | bytes iguales tras gastar | la puerta lee después |
  |---|---|---|
  | `estado: ABIERTA` (control) | no | GASTADA |
  | `estado:ABIERTA` | sí | ABIERTA |
  | `estado:  ABIERTA` | sí | ABIERTA |
  | partida en dos líneas (`- pregunta: P1` y, debajo, `\| estado: ABIERTA \| particion: …`) | sí | ABIERTA |
  | repetida (una GASTADA y otra ABIERTA) | sí | ABIERTA |

  Por qué pasa:
  - `_PREGUNTA` admite cualquier blanco con `\s*`, salto de línea incluido. `gastar_pregunta` busca
    línea a línea, y su `replace` busca `estado: ABIERTA` con un solo espacio.
  - Con el id repetido, la puerta lee la ÚLTIMA línea y `gastar_pregunta` toca la PRIMERA.

  Si el fichero no cambia, tampoco cambia su blob, y la autorización anclada a él sigue abriendo:
  la misma pregunta se podría leer otra vez. Es el defecto que cerró la enmienda de ADR-0033 del
  2026-09-21.

  Está latente porque no existe ninguna línea de pregunta. Se abriría si alguien escribiera la
  primera con una de esas formas.

  Las formas del espaciado se midieron en la fase 0 (0.0, punto 4). La partida y la repetida las
  encontró el revisor (A1 y B2) y aquí se midieron. **No se arregla en la rama**: no es de este
  encargo (decisión 4 de la fase 0), y D9 prohíbe cambiar el comportamiento de
  `preguntas_del_preregistro`.

  Un solo arreglo cubre las cuatro formas: que `gastar_pregunta`, tras escribir, vuelva a leer el
  fichero y lance `HoldoutCerradoError` si la pregunta no queda GASTADA. Así se niega antes de leer
  nada, que es el lado seguro.

  Aparte, se puede pensar en rechazar en `motivos_de_cierre` un id repetido, como ya se rechaza una
  clave repetida de la autorización (`holdout.py`, «claves repetidas»). Lo decide el consultor; la
  propuesta de deuda va abajo. El docstring de `gastar_pregunta` ya lo dice. **Decidido en la orden
  de cierre (decisión 1):** no se arregla aquí; queda como deuda con dueño, la rama del comando de
  F26, antes de su primera pregunta.
- **Con un id repetido** (B2), la partición que abre la pregunta la decide el orden de sus líneas:
  la puerta lee la última. Cada llamada sigue abriendo una sola partición, la que escribe una línea
  de esa pregunta. Latente y anterior a la rama, por lo mismo; el arreglo es el rechazo del id
  repetido de arriba.

  > **RECUADRO DE CORRECCIÓN (2026-12-08, rama `trabajo/puerta-antes-de-f26`, ADR-0033).**
  > Las dos viñetas de arriba se arreglan en esa rama, antes de la primera pregunta, y no
  > en la del comando de F26. `gastar_pregunta` lee el texto nuevo con el lector de la
  > puerta y niega sin escribir si la pregunta no queda GASTADA: lo hace con estas cuatro
  > formas y con las demás familias medidas en `PUERTA-ANTES-DE-F26.md` (0.0.2). Y
  > `motivos_de_cierre` cierra la puerta si el id citado está repetido.

- **El D5 de `main`, en vivo**: negado por la guardia (Desviaciones, 1).
- **El fallback de `leer_fichero`** (`holdout.py:395`, `RESERVADAS[0]`) pasa por `abrir` y, con él, por
  la regla nueva: una carpeta desconocida del holdout solo se leería si la pregunta escribe
  `holdout-1`. **No medido**: deducido del código, y el fallback es de la rama siguiente.

  > **RECUADRO DE CORRECCIÓN (2026-12-08, rama `trabajo/puerta-antes-de-f26`, ADR-0033).**
  > El fallback ya no existe: `leer_fichero` niega sin `abrir` lo que no está dentro de
  > una partición conocida, una carpeta desconocida incluida. Medido con el código de
  > antes, esa carpeta se leía con la autorización de `holdout-1` (`PUERTA-ANTES-DE-F26.md`,
  > 0.0.6). La línea citada, `holdout.py:395`, es la `:403` en el tag F40g.

- **ADR-0036 (`:51`, `:159`) y ADR-0037 (`:277`)** (H2): no se leyeron, porque el encargo limita los ADR.
  Si sus frases sobre el defecto de kappa llevan recuadro, lo decide el consultor. **Decidido en la
  orden de cierre (decisión 4):** ADR-0036 (`:51`, `:59`, `:159-160`) y ADR-0037 (`:277`) no se tocan
  aquí; los revisa la rama de F26, y va al registro del cierre.
- **Con etiqueta de la partición nombrada en una sola de las dos rondas, kappa abre y gasta igual**
  (anterior a la rama; lo vio el auditor del consultor; punto f) de la orden de cierre). D5 solo
  niega si no hay ninguna, porque `etiquetados` toma los `LABEL_CASE` de la ronda `a` o de la `b`
  (`paquete.py:1391-1398`). Medido el 2026-12-07 a las 15:30, en sintético: `test_una_sola_ronda.py`
  de la carpeta de trabajo, en `tmp_path`, sin git y con la puerta sustituida por un registrador de
  llamadas.

  | etiqueta del caso de `holdout-2` | llamadas | resultado |
  |---|---|---|
  | en ninguna ronda (control de D5) | ninguna | `KitError` «ningun caso suyo tiene etiqueta…» |
  | solo en S1 | `abrir(holdout-2, P1)`, `gastar(P1)` | `KitError` «las rondas no tienen las mismas unidades» |
  | solo en S2 | `abrir(holdout-2, P1)`, `gastar(P1)` | `KitError` «las rondas no tienen las mismas unidades» |
  | en las dos | `abrir(holdout-2, P1)`, `gastar(P1)` | sin error |

  La pregunta se gasta antes de leer, como manda el orden, y no sale ningún kappa: se pierde. Ya
  era así en `main`, que toma las etiquetas con el mismo `r.sesion in (a, b)` (`main:paquete.py:1362`)
  y llama a `abrir` por cada partición de `por_particion` (`:1372-1373`). No se arregla en la rama.

  > **RECUADRO DE CORRECCIÓN (2026-12-08, rama `trabajo/puerta-antes-de-f26`, ADR-0033).**
  > Arreglado en esa rama. Con `--incluir-holdout`, kappa comprueba ANTES de abrir y de
  > gastar que los casos con etiqueta de la partición abierta sean los mismos en las dos
  > rondas, y sin duplicados. Si no, niega sin llamar a `abrir` ni a `gastar_pregunta`,
  > con los casos contados y nunca nombrados.

## Para la orden de cierre

Nada de esto se toca en la rama: son rutas protegidas, o el cierre (`RITUAL.md`). **Así se
entregó.** Después, la orden de cierre amplió el contrato (decisión 2), y los puntos 4, 5 y 6 se
aplicaron en la rama en su PASO 1. Lo hecho y cómo se hizo está en «Orden de cierre del consultor»,
abajo. Los puntos 1, 2 y 3 son del `chore(cierre)`.

**1. La deuda del punto 15** (`PROJECT_STATE.md:124`, «UNA PREGUNTA ABRE N PARTICIONES…»). Kappa deja
de ser dueño, y la puerta ya ata cada pregunta a su partición. Propongo **sacarla de Technical Debt**
(entera, a HISTORIA en el cierre) y que la deuda hermana de `:152` diga lo que queda:

> - No existe el comando que mida F26 sobre una partición: la puerta protege solo `kit kappa --incluir-holdout`, y el arnés y la ingesta excluyen lo oculto. Dueño: la rama del comando de medida, que hereda de la puerta una partición por pregunta (F40g) (ADR-0096 §4).

La deuda del fallback de `leer_fichero` (`PROJECT_STATE.md:125`) se queda como está: sigue siendo
cierta y su dueño no cambia (A4 del revisor).

Y una deuda nueva, que recomiendo como requisito de la rama de F26 antes de su primera pregunta,
para el hueco latente de «Lo que no se pudo medir o decidir»:

> - «LEÍDA Y NO GASTADA», LATENTE: con `estado:ABIERTA`, `estado:  ABIERTA`, la pregunta partida en dos líneas o su id repetido, la puerta lee la pregunta ABIERTA y `gastar_pregunta` deja el fichero igual, así que el blob no cambia y la autorización sigue abriendo (medido, KAPPA-UNA-PARTICION.md). Arreglo: que `gastar_pregunta` compruebe que queda GASTADA y, si no, lance. Dueño: la rama del comando de F26, antes de añadir la primera pregunta.

> **RECUADRO DE CORRECCIÓN (2026-12-08, rama `trabajo/puerta-antes-de-f26`, ADR-0033).**
> El dueño cambió (decisión D1 del consultor del 2026-12-08). El fallback de
> `leer_fichero` y «leída y no gastada» los cierra `trabajo/puerta-antes-de-f26`, no
> la rama del comando de F26. Ninguna de las dos deudas sigue abierta.

**2. La Next Action G** (`PROJECT_STATE.md:32`), entera:

> G. PREREGISTRO.md relleno (ADR-0096, F39g): la rentabilidad de ADR-0092 fijada; F26, diagnóstico con la referencia de ADR-0043 y la regla de las 36 unidades efectivas, sobre febrero de 2026 grabado con vídeo y voz (holdout-1 cerrada mientras tanto); ninguna pregunta ni autorización. La puerta abre una sola partición por pregunta, la que escribe su línea y nombra quien llama (F40g). Falta, con dueño: Aleks pide febrero al trader (mensaje del consultor); la rama del comando de medida de F26, que añade la primera pregunta con su partición; el hash de la spec, en la rama de la medida de rentabilidad (ADR-0096 §5). fidelidad-1: 4 retirados y 6 medibles; holdout-3: 1 y 7.

**3. R5.1** (`docs/plan/HOJA-DE-RUTA.md:476-487`). Su «Hecho cuando» («la puerta abre una sola partición
por pregunta») **se cumple en lo de la puerta**: `motivos_de_cierre` cierra toda partición que la línea
de la pregunta no escriba (T6, T7, T8), y kappa abre solo la que nombra quien llama (el reescrito,
T1, T4). Pero su «Qué es» deja otra cosa pendiente: pedir febrero de 2026 con vídeo y voz. Dos
opciones:
- (a) R5.1 sigue abierta solo por febrero. Su «Qué es» pierde la frase de la puerta y su «Hecho
  cuando» pasa a «febrero de 2026, con vídeo y voz, pedido al trader».
- (b) R5.1 HECHA, y febrero pasa a otra entrada.

Recomiendo (a), porque febrero es condición previa de F26, que es lo que R5.1 agrupa. Si es (a), el
«Qué es» queda: «… A-16 ABIERTA con la regla de ADR-0092 §9). La puerta abre una sola partición por
pregunta (HECHO en `trabajo/kappa-una-particion`: la línea de la pregunta la escribe, y quien llama la
nombra). Queda: pedir febrero de 2026 con vídeo y voz.» (`tests/unit/test_hoja_de_ruta.py` decide si
una entrada HECHA puede nombrar letras: comprobarlo en el cierre.)

**4. Enmienda de ADR-0033**, al final de su enmienda del 2026-09-21. «Lo que NO cierra», primera
viñeta, deja de ser cierta:

> **Enmienda del <fecha del cierre> (`trabajo/kappa-una-particion`): una pregunta abre UNA partición.** La primera viñeta de «Lo que esta enmienda NO cierra» deja de ser cierta. (1) La línea de cada pregunta de `PREREGISTRO.md` escribe, justo después de su estado, la partición que abre: `- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | de qué va`; su valor es el campo entero, hasta `|` o el fin de línea. (2) `motivos_de_cierre` cierra la puerta si la pregunta que cita la autorización no escribe partición, escribe un nombre que no está en `RESERVADAS` u otra partición que la que se abre: lo hereda todo llamante, el comando de F26 incluido (decisión del consultor del 2026-12-07; ADR-0096 §4 y §5). (3) `kit kappa --incluir-holdout` exige además `--particion`; `kappa_entre_sesiones` abre solo esa, y las etiquetas de las demás particiones reservadas y las de los retirados siguen en `excluir`; si la nombrada no tiene etiquetas en las dos rondas, se niega antes de gastar la pregunta. El orden comprobar → gastar → leer no cambia. El test que fijaba el defecto, `test_una_pregunta_abre_todas_las_particiones_con_etiqueta`, se reescribió como `test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama` y afirma lo contrario.

Las frases viejas de la enmienda del 2026-09-21 que describen la sección `## Preguntas` (`:160`) y
«`--incluir-holdout` exige `--pregunta <id>`» (`:169-170`) quedan completadas por esta enmienda, sin
editarlas. ADR-0041 `:82` («`kit kappa` no lee nunca un retirado, ni con `--incluir-holdout`») sigue
siendo cierto (T3).

**5. `PREREGISTRO.md`, líneas 22-26**, el párrafo entero:

> - **Hoy la puerta está cerrada para las seis particiones** (`holdout-1/2/3`, `fidelidad-1/2/3`): no existe ninguna autorización y este fichero no declara ninguna pregunta. La puerta solo abre una pregunta declarada aquí, en estado ABIERTA, y solo para la partición que su línea escribe justo después del estado (`| particion: <nombre>`; `src/botsito/cases/holdout.py`, `_PREGUNTA` y `_CAMPO_PARTICION`): una pregunta abre UNA partición. La primera la añade, ABIERTA y con su partición escrita, la rama que construya el comando de medida de F26 (ADR-0096 §5). Cualquier cambio de este fichero invalida las autorizaciones que haya.

Al envolverlo en líneas, ninguna puede empezar por `- pregunta:` (H5: ADR-0096 §5, y el test del
repo real de `test_puerta_holdout.py` exige cero preguntas). Cambia el blob de `PREREGISTRO.md`, y
hoy no hay ninguna autorización que invalidar.

**6. Los demás textos de rutas protegidas (0.1 c):**
- `knowledge/cases/fidelidad/README.md:51-54` (H1), el recuadro entero:
  > **Antes de la PRIMERA autorización** ya no queda agujero en `kappa_entre_sesiones` (ADR-0033, enmiendas del 2026-09-21 y del <fecha del cierre>): todo caso reservado cuya etiqueta se lee pasó antes por la puerta, kappa lee solo la partición que nombra quien llama, y la puerta solo la abre si la línea de la pregunta en `PREREGISTRO.md` la escribe. Hoy, además, `PREREGISTRO.md` no declara ninguna pregunta y no hay ninguna autorización.

  Es un commit que toca `knowledge/cases/`: lleva el trailer `Fuente: ADR-0033` en el cuerpo.
- ADR-0036 y ADR-0037 (H2): sin leer; decide el consultor.
- Los informes cerrados que nombran el test viejo (`PUERTA-POR-PREGUNTA.md:191`;
  `PREREGISTRO-INVENTARIO.md:151` y `:167`), si el consultor quiere recuadro:
  > **Corrección del <fecha del cierre> (`trabajo/kappa-una-particion`):** `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` ya no existe con ese nombre: se reescribió como `test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama`, y afirma lo contrario. El cuerpo queda intacto.

**7. El recuento de tests:** 2400 funciones de test (`uv run botsito state check` en verde con
`PROJECT_STATE.md` en 2400); el último `make check`, 4045 passed y 6 xfailed.

**8. `PROJECT_STATE.md`:** 24.403 bytes. Si sale la deuda de `:124` y entran el texto nuevo de
`:152`, la deuda nueva de «leída y no gastada» y la G de arriba, el total se mide en el cierre contra
el tope de 25.000 (`tests/unit/test_project_state.py`).

## CI de Linux

`git push origin trabajo/kappa-una-particion:refs/heads/fix/kappa-una-particion` (la forma de
`RITUAL.md`; la rama local, sin tocar), a las 12:10 de Lima.

| run | commit | resultado |
|---|---|---|
| 47875595617 | 765f5db4 (el informe de la comparación) | `make check` sale con 2 por un único fallo, el aceptado: `1 failed, 3947 passed, 103 skipped`; el que falla es `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, con «ERROR: PROJECT_STATE declara la rama 'trabajo/kappa-una-particion'; la rama actual es 'fix/kappa-una-particion'» (`gh run view 47875595617 --log-failed`) |
| 47884851355 | 0162cafe (la entrega) | el mismo y único fallo aceptado: `1 failed, 3947 passed, 103 skipped in 445.74s`, `test_state_check_ok_on_real_repo` por el nombre `fix/` |

El commit de la entrega (este informe, con el del revisor) se empuja después de sellarse; su run es
el que cuenta, y va en el mensaje final a Aleks, porque no puede ir en el commit que prueba. Lo
mismo con el del PASO 1 de la orden de cierre: su run va al registro del cierre.

## Lo que se hizo con los hallazgos del revisor

El informe del revisor, tal cual, en el Anexo B. Ninguno se retira: no cita ningún tramo no citable.

| # | Gravedad | Qué se hizo |
|---|---|---|
| A1 | importa | **Aceptado y medido.** La pregunta partida y el id repetido son dos formas más del mismo «leída y no gastada» que el espaciado de la fase 0. Se midieron las cuatro, más el control, sin git: en las cuatro el fichero queda byte a byte igual y la puerta sigue leyendo ABIERTA. La consecuencia es peor de lo que el informe decía: como el blob no cambia, la autorización sigue abriendo. Está ahora en «Lo que no se pudo medir o decidir», con el arreglo que cubre las cuatro formas, y en «Para la orden de cierre» como deuda nueva para la rama de F26. Se corrigió el docstring de `particiones_del_preregistro` («la linea donde acaba el estado», que puede no ser la del `- pregunta:`), y el de `gastar_pregunta` declara el hueco. **No se arregla en la rama**: es anterior a ella, no es de este encargo (decisión 4 de la fase 0) y D9 prohíbe cambiar el comportamiento de `preguntas_del_preregistro`. Lo decide el consultor |
| A2 | menor | Corregido: «12 ficheros, 11 de `rutas_permitidas` y `contrato.yaml`» |
| A3 | menor | Cerrado: la CI, el Anexo B y la frase final están en este commit |
| A4 | menor | Corregido: el texto propuesto para `:152` ya no nombra el fallback, y la deuda de `:125` se queda como está |
| A5 | menor | Corregido: «115-448 (el final)» |
| B1 | bloquea (pendiente) | Cerrado en este commit: la CI (run 47875595617), el informe del revisor pegado y la frase final. El run del último commit va en el mensaje final |
| B2 | importa | **Aceptado y medido** (`medir_huecos.py`): con P1 repetida, la puerta lee la última línea (`{'P1': 'holdout-2'}`) y `gastar_pregunta` casa la primera. Va a «Lo que no se pudo medir o decidir», con el arreglo propuesto (que `motivos_de_cierre` rechace un id repetido, como ya rechaza las claves repetidas de la autorización). No se arregla en la rama: D3 fija tres motivos nuevos, y un cuarto lo decide el consultor |

El revisor declara un `grep` suyo sobre `tests/unit/test_puerta_holdout.py`, filtrado a las líneas
posteriores a la 117, que no pudo imprimir esa línea. Va en la tercera fila del día de
`HOLDOUT-EXPOSICIONES.md`.

## Orden de cierre del consultor (2026-12-07, 15:45 de Lima)

Dada por Aleks en la conversación de la sesión, tras la revisión del consultor de `0162cafe`.
Copiada tal cual (y al final del encargo).

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ORDEN DE CIERRE de trabajo/kappa-una-particion (consultor, 2026-12-07, 15:45 de Lima; pasada por auditor independiente). Revisada en fix/kappa-una-particion (0162cafe): aprobada. Tag: stable/F40g-kappa-una-particion; comprueba antes que no existe en local ni en origin. Cópiala tal cual al final del encargo y a su sección del informe.
>
> DECISIONES DEL CONSULTOR
> 1. El hueco latente de gastar_pregunta no se arregla aquí: queda como deuda con dueño, la rama del comando de F26, antes de su primera pregunta.
> 2. Los tres documentos que la rama deja diciendo algo que ya no es cierto se corrigen en esta rama, en el PASO 1, ampliando el contrato por orden del consultor (precedentes en HISTORIA: el contrato ampliado tras una PARADA).
> 3. R5.1 de la hoja de ruta: opción (a) del informe, sigue abierta solo por febrero.
> 4. ADR-0036 (:51, :59, :159-160) y ADR-0037 (:277) siguen hablando del freno de kappa y NO se tocan aquí: los revisa la rama de F26. Va al registro del cierre.
> 5. Ojo con las líneas: en la rama, el tramo protegido de tests/unit/test_puerta_holdout.py es 39-119 y el id real está en la línea 117, no en la 114 (F1 y F2 añadieron tres líneas de import). Así queda en main tras el merge. Nadie lo lee ni lo imprime; va al registro del cierre.
>
> PASO 1 · un commit en la rama, con su make check, su push a fix/ y su CI (único fallo aceptado: test_state_check_ok_on_real_repo). Mensaje con el trailer «Fuente: ADR-0033» en el CUERPO.
> a) contrato.yaml: de rutas_protegidas salen las entradas `docs/adr/` y `knowledge/`; a rutas_permitidas entran exactamente docs/adr/0033-*.md (el nombre entero del fichero), docs/validation/PREREGISTRO.md (que además sale de protegidas), knowledge/cases/fidelidad/README.md, docs/validation/PUERTA-POR-PREGUNTA.md y docs/validation/PREREGISTRO-INVENTARIO.md. El motivo, en un comentario YAML (una clave nueva rompería el contrato). El resto de docs/adr/ y de knowledge/ sigue negado por no estar permitido.
> b) ADR-0033: una sección nueva `## Enmienda del 2026-12-07 (trabajo/kappa-una-particion): una pregunta abre UNA partición`, después de la enmienda del 2026-09-21 y antes de «Fecha / fase» (forma de ADR-0007 y ADR-0009). Su texto es el del punto 4 de «Para la orden de cierre» del informe, con dos cambios: donde dice «no tiene etiquetas en las dos rondas», di «no tiene etiqueta en ninguna de las dos rondas»; y añade al final: «Lo que esta enmienda NO cierra: `gastar_pregunta` no gasta una pregunta cuya línea lleve el estado mal espaciado, esté partida en dos líneas o repita su id, así que "leída y no gastada", que la enmienda del 2026-09-21 daba por cerrado, sigue abierto en esos casos. Hoy es latente, porque el pre-registro no declara ninguna pregunta; lo arregla la rama del comando de F26 antes de añadir la primera.» El cuerpo anterior del ADR no se edita. `## Estado` sigue empezando por ACTIVE.
> c) PREREGISTRO.md, líneas 22-26: el párrafo del punto 5 del informe. Ninguna línea puede empezar por `- pregunta:`; comprueba después que `preguntas_del_preregistro` sigue dando cero. Lee además las líneas 203-210 (mencionan kappa): si algo ha dejado de ser cierto, corrígelo en el mismo sentido y dilo; si dudas, PARADA.
> d) knowledge/cases/fidelidad/README.md:51-54, el recuadro: «**Antes de la PRIMERA autorización**, el agujero de las particiones en `kappa_entre_sesiones` queda cerrado (ADR-0033, enmiendas del 2026-09-21 y del 2026-12-07): todo caso reservado cuya etiqueta se lee pasó antes por la puerta, kappa lee solo la partición que nombra quien llama, y la puerta solo la abre si la línea de la pregunta en `PREREGISTRO.md` la escribe. Queda una deuda con dueño (`gastar_pregunta`, ADR-0033, enmienda del 2026-12-07). Hoy, además, `PREREGISTRO.md` no declara ninguna pregunta y no hay ninguna autorización.»
> e) PUERTA-POR-PREGUNTA.md (:191) y PREREGISTRO-INVENTARIO.md (:151 y :167): un RECUADRO DE CORRECCIÓN junto a cada pasaje, con fecha y rama, con el texto del punto 6 del informe; el cuerpo queda intacto.
> f) Informe: esta orden copiada; y en «Lo que no se pudo medir o decidir», una línea más: con etiquetas de la partición en una sola de las dos rondas, kappa abre y gasta igual (anterior a la rama; lo vio el auditor del consultor).
> g) Uso del plan al abrir y al entregar: «no medido».
> Si el PASO 1 o el cierre caen en otro día, primero la fila de HOLDOUT de ese día, como manda RITUAL.
>
> PASO 2 · chore(cierre), cuando Aleks escriba /cerrar-rama. Commits esperados en la rama: 8 (6 + PASO 1 + este).
> - Sale contrato.yaml. Registro del cierre en HISTORIA: commits, runs de fix/ (47875595617, 47884851355 y el del PASO 1), las filas de HOLDOUT de la rama, y las decisiones 4 y 5 de arriba.
> - HISTORIA, bajo `# Technical Debt PAGADA · sale de PROJECT_STATE.md en trabajo/kappa-una-particion (2026-12-07)`: la línea «UNA PREGUNTA ABRE N PARTICIONES…» (PROJECT_STATE.md:124), literal, con su condición (a) y su evidencia (243382d1, 7cb7c80d, T1 a T8). Y el texto viejo, literal, de la línea 152, que se reescribe como EXCEPCIÓN declarada a «lo que se queda no se reescribe» de docs/state/README.md, por decisión del consultor (precedente en HISTORIA).
> - PROJECT_STATE.md, Technical Debt:
>   · sale la línea 124;
>   · la 152 pasa a: «- No existe el comando que mida F26 sobre una partición: la puerta protege solo `kit kappa --incluir-holdout`, y el arnés y la ingesta excluyen lo oculto. Dueño: la rama del comando de medida, que hereda de la puerta una partición por pregunta (F40g) (ADR-0096 §4).»
>   · entra: «- `gastar_pregunta` no gasta una pregunta con el estado mal espaciado, partida en dos líneas o repetida: latente (KAPPA-UNA-PARTICION.md). Dueño: la rama de F26, antes de su primera pregunta.»
> - PROJECT_STATE.md, Next Action G: el texto del punto 2 del informe. G cambia y no sale: sin bloque «Next Action HECHA».
> - HOJA-DE-RUTA.md, R5.1, opción (a): el «Qué es» del punto 3 del informe y «Hecho cuando: febrero de 2026, con vídeo y voz, pedido al trader». Sin «Estado: HECHA».
> - wc -c PROJECT_STATE.md por debajo de 25.000 antes del commit (previsto: unos 24.445). Nada a Completed Features ni a Change Log.
> - ERRORES-RECURRENTES, fila de la rama. El revisor: nada que el consultor encontrara después que bloquee o importe. Errores del consultor:
>   a) (importa) mandó a su auditor leer entero tests/unit/test_puerta_holdout.py afirmando, sin medirlo, que era sintético; llevaba el id de un caso real. Tercera exposición en doce horas por el mismo patrón. Lección: antes de mandar leer un fichero a un subagente, el consultor mide qué lleva o nombra los tramos.
>   b) (importa) el contrato del encargo protegía los tres documentos que describen el mecanismo que la rama cambia, y hubo que ampliarlo en el cierre. Lección: si una rama cambia un mecanismo, su contrato permite desde el principio los documentos que lo describen.
>   c) (menor) en la auditoría del cierre dio el rango 36-116 y la línea 114 para la rama sin medir que F1 y F2 lo habían desplazado tres líneas; lo cazó el auditor sin imprimir nada.
>   d) (menor, no llegó a Claude Code) el borrador ordenaba F1 la puerta y F2 kappa, que dejaba un commit en rojo; lo corrigió el auditor antes de la entrega.
>   e) (importa, de los diagnósticos sin rama de la noche del 6 al 7) no entregó las reglas junto con la segunda y la tercera tanda, y la sesión buscó en transcripciones de otras sesiones antes de tenerlas; y un subagente de esos diagnósticos rodeó una negativa de la guardia para contar bytes. Sin exposición. Lección: las reglas de un diagnóstico van en cada mensaje que encargue trabajo.
>   Afirmaciones FALSAS de la 0.0: ninguna.
> - Al final se borran la rama local y fix/kappa-una-particion.
>
> Informe final: sha de main, tag, run de la CI de main, ramas que quedan y tamaño de PROJECT_STATE.

### PASO 1, aplicado (2026-12-07, desde las 15:27 de Lima)

Un solo commit en la rama, el séptimo, con el trailer `Fuente: ADR-0033` en el cuerpo. Mismo día:
la fila de HOLDOUT del PASO 1 es la cuarta del 2026-12-07, escrita antes de su `make check`.

**Antes de nada, lo que la orden pide comprobar o dice sin medir:**
- El tag no existe: `git tag -l "stable/F40g*"` y `git ls-remote --tags origin "stable/F40g*"`
  salen vacíos.
- **La decisión 5, medida.** Un guion de la carpeta de trabajo (`comparar_36_116.py`) carga en
  memoria el tramo 36-116 de `main:tests/unit/test_puerta_holdout.py` y el 39-119 del árbol, y
  solo imprime recuentos, un prefijo del sha256 y la igualdad:
  `tramo 81 81`; `sha256 main 36-116 : 02192409b2ebee11`; `sha256 arbol 39-119: 02192409b2ebee11`;
  `identicos: True`; `main 114 = arbol 117: True`. Ninguna línea impresa. Hasta aquí el informe
  decía 36-114 y 39-117 (fase 0 y comparación): eran las líneas que el encargo nombraba; el tramo
  del consultor, 39-119, las contiene, y también es idéntico.
- **El punto f), medido** antes de escribirlo: ver «Lo que no se pudo medir o decidir».

**Punto por punto:**

| Punto | Hecho | Evidencia |
|---|---|---|
| a) contrato | Hecho | `contrato.yaml`: salen de `rutas_protegidas` `knowledge/`, `docs/adr/` y `docs/validation/PREREGISTRO.md`; entran en `rutas_permitidas` `docs/adr/0033-la-guarda-y-la-puerta-del-holdout.md`, `docs/validation/PREREGISTRO.md`, `knowledge/cases/fidelidad/README.md`, `docs/validation/PUERTA-POR-PREGUNTA.md` y `docs/validation/PREREGISTRO-INVENTARIO.md`, con el motivo en un comentario YAML justo encima |
| b) ADR-0033 | Hecho, con tres matices (abajo) | La sección nueva va entre la enmienda del 2026-09-21 y «Fecha / fase». Lleva los dos cambios pedidos, el cuerpo anterior intacto y `## Estado` en `ACTIVE` |
| c) `PREREGISTRO.md` | Hecho | Las líneas 22-26 pasan a 22-28, con el párrafo del punto 5. Medido después: `preguntas_del_preregistro` da `{}`, `particiones_del_preregistro` también, y 0 líneas empiezan por `- pregunta:`. Las 203-210, ahora 205-212, siguen siendo ciertas y no se tocan (abajo) |
| d) README de fidelidad | Hecho | El recuadro de `:51-54` pasa a `:51-56`, con el texto literal. `grep -c README` en los dos `anclas.yaml` da 0: ningún sha ancla ese fichero |
| e) recuadros | Hecho | Tres, con el texto del punto 6 y la fecha 2026-12-07: `PUERTA-POR-PREGUNTA.md`, tras la cita que acaba en `:192` (sangrado, dentro de la misma viñeta); `PREREGISTRO-INVENTARIO.md`, tras el párrafo (c) que acaba en `:157` y tras el párrafo que acaba en `:174`. El cuerpo, intacto |
| f) informe | Hecho | La orden, aquí y al final del encargo. La línea nueva de «Lo que no se pudo medir o decidir», con su medida |
| g) uso del plan | Hecho | «no medido» al abrir y al entregar (cabecera de este informe), sin cambios |

**Los tres matices de b)**, declarados:
1. **La frase en negrita del principio del punto 4 no se repite.** Era «Enmienda del <fecha del
   cierre> (`trabajo/kappa-una-particion`): una pregunta abre UNA partición.», y ahora es el título
   de la sección.
2. **«La primera viñeta de «Lo que esta enmienda NO cierra»» añade «de la enmienda del
   2026-09-21».** La sección nueva acaba con su propio «Lo que esta enmienda NO cierra», y sin el
   añadido la referencia sería ambigua.
3. **El párrafo que seguía a la cita en el punto 4 no entra en el ADR.** Hablaba de `:160`, de
   `:169-170` y de ADR-0041 `:82`: era una nota para el consultor, no parte del texto citado.

**c), las líneas 203-210 de `PREREGISTRO.md`** (ahora 205-212). No se cambian, porque las dos
viñetas siguen siendo ciertas:
- «Kappa, paridad y DSR … cada uno se pre-registra en la rama de su funcionalidad»: la rama no
  pre-registra ningún kappa ni cambia quién lo hace.
- «El comando que mide F26 no existe: lo construye su propia rama, con su ADR, abriendo UNA sola
  partición (ADR-0096 §4)»: sigue sin existir. Que abra una sola partición, ahora, además lo exige
  la puerta.

El párrafo nuevo cambia el blob de `PREREGISTRO.md`. No hay ninguna autorización que invalidar
(`docs/validation/AUTORIZACION-*` sigue sin ningún fichero).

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

## Anexo B · El informe del subagente `revisor` (entrega, 2026-12-07)

Lanzado a las 12:12 sobre 765f5db4, con la regla de la línea 114 (la 117 en la rama) y el alcance
expreso del encargo; de vuelta hacia las 12:30. Tal cual:

## Informe del revisor · trabajo/kappa-una-particion · 2026-12-07

Rutas relativas a `C:\Users\USER\Desktop\Bot v3`. Base `3da70faf` (`git merge-base main HEAD`), HEAD `765f5db4`, árbol limpio (`git status --short` vacío).

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 1 importa, 4 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| A1 | importa | Lo que el informe dice del hueco de `gastar_pregunta` se queda corto. En `KAPPA-UNA-PARTICION.md:440-442` pone: «El arreglo es una línea: que `gastar_pregunta` lance si el reemplazo no cambia la línea, o que `_PREGUNTA` exija un solo espacio». Pero el mismo caso, «leída y no gastada», sale por otras dos variantes que el informe no recoge. (i) **Pregunta partida en dos líneas.** `_PREGUNTA` usa `\s*` delante de `\|` y así cruza el `\n` (`holdout.py:96`). La puerta lee la pregunta ABIERTA y con su partición, pero `gastar_pregunta` busca línea a línea (`holdout.py:358-364`): no casa ninguna, no reemplaza nada y escribe el mismo texto. Ahí no llega a ejecutarse un «lance si el reemplazo no cambia la línea», porque ninguna línea casa. «Un solo espacio» solo lo cubre si se aplica a todos los `\s*` del regex, no solo al de `estado:`. (ii) **Id repetido.** La puerta lee la última línea y `gastar_pregunta` reescribe la primera. Además, en el caso (i) el docstring de `holdout.py:178-179` («la particion es un campo de la misma linea») no es cierto. El hueco ya existía antes de la rama (ni `_PREGUNTA` ni el bucle cambian) y está latente, porque no hay ninguna pregunta. | `uv run python -c` en memoria: con `"- pregunta: P1\n\| estado: ABIERTA \| particion: holdout-2 \| x\n"` sale `{'P1': 'ABIERTA'} {'P1': 'holdout-2'}`, y `_PREGUNTA.match` por línea da `[False, False]`. Con `"- pregunta: P1 \| estado: GASTADA \| particion: holdout-1\n- pregunta: P1 \| estado: ABIERTA \| particion: holdout-2\n"` sale `{'P1': 'ABIERTA'} {'P1': 'holdout-2'}`, y la primera línea que casa es la 0 (la GASTADA) |
| A2 | menor | En la tabla «El encargo, punto por punto», la fila 4 dice «12 ficheros, todos de `rutas_permitidas` (además, `contrato.yaml`)». Son 12 contando `contrato.yaml`: 11 de `rutas_permitidas` más el contrato. | `KAPPA-UNA-PARTICION.md:383`; `git diff --stat main...HEAD`: «12 files changed», con `contrato.yaml` entre ellos |
| A3 | menor | Las filas 25 y 26 remiten a «CI de Linux» y a «Anexo B», que todavía no existen. La 30 da por «Hecho» la frase final, pero el «Estado» sigue EN CURSO y no la lleva. Hay que cerrarlas en la entrega. | `KAPPA-UNA-PARTICION.md:404-405`, `:409`, `:718-721` |
| A4 | menor | «Para la orden de cierre», punto 1: el texto que propone para la deuda de `:152` mete dentro el fallback de `leer_fichero`. Ese fallback ya tiene su propia deuda en `PROJECT_STATE.md:125`, y la propuesta no dice si esa se queda o sale. Tal como está, la deuda quedaría escrita en dos líneas. | `KAPPA-UNA-PARTICION.md:458`; `PROJECT_STATE.md:125` |
| A5 | menor | El informe dice que se leyó el tramo «115-449», pero el fichero en `main` tiene 448 líneas. La fila de HOLDOUT del auditor dice 115-448. | `KAPPA-UNA-PARTICION.md:69`; mi guion de hash: «lineas main 448» |

Comprobado sin hallazgos:
- **Contrato.** `scripts/contrato_rama.py` da `CONTRATO: 12 ficheros dentro del contrato de trabajo/kappa-una-particion (riesgo medio, artefacto docs/validation/KAPPA-UNA-PARTICION.md, tramo 'R5', 3 comprobaciones para el revisor)` y `G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-07 para trabajo/kappa-una-particion, estadiada`.
- **Las comprobaciones del contrato.**
  - `uv run botsito state check` da OK.
  - El pytest de las tres comprobaciones da `104 passed in 210.55s`, exit 0.
  - `make-check.log`: la SELLO está sobre `3339366f06cd56c9e1fb50951c41f3febd60c609`, que es el árbol de HEAD (`git rev-parse HEAD^{tree}`); `4045 passed, 6 xfailed`; `PICO DE MEMORIA … 582 MiB`.
- **Trailers `Fuente:`.** No hacen falta: ningún commit toca `knowledge/spec` ni `knowledge/cases` (el `git log` filtrado sale vacío).
- **Holdout y material.** Nada bajo `knowledge/`.
- **Regímenes de cambio.** `git diff --name-status` no toca `knowledge/evidence/`, `knowledge/feedback/`, `data/manifests/`, `knowledge/corpus/` ni `libros.yaml`.
- **Ambigüedades, ADR e informes cerrados.**
  - No cambia ninguna ambigüedad ni ningún ADR.
  - El único informe de `main` que cambia es `HOLDOUT-EXPOSICIONES.md`, y solo con dos líneas añadidas.
- **HISTORIA.** `+182 -0`; el Archivo 101 contiene entero el `PROJECT_STATE.md` de `main` (comprobado con Python).
- **PROJECT_STATE.** Solo cambia lo de la apertura y el recuento (2389 → 2394 → 2400 en `0f556ed1`/`243382d1`/`7cb7c80d`); pesa 24.403 bytes.
- **Tres guardias de una `cita`.** No aplica.
- **Literales de negocio.** No hay: `make check` en verde.
- **Comparación con `main`.** Se hizo en clones `git worktree`, como manda la skill `comparar-con-main`, que copia el test dentro del clon de `main`. `git worktree list` ya solo muestra el repo.
- **Citas del informe, comprobadas contra su fuente:**
  - `holdout.py:395` (`RESERVADAS[0]`);
  - `PUERTA-POR-PREGUNTA.md:194-200` («`P1 GASTADA despues: True`»);
  - `test_kit.py:881`;
  - `test_puerta_holdout.py:368/395/413/564`;
  - `solo_lectura.py:51`, `:122-123`;
  - `PROJECT_STATE.md:32/124/152`;
  - y las líneas de fallo de la comparación contra `D:\cm\main-rama-tests.log`.
- **Evidencia nueva.** Ningún item nuevo en `knowledge/evidence/`.

### Eje (b) · Encargo
Resumen: 1 bloquea, 1 importa, 0 menor. Requisitos: 34 hechos (más 1 hecho de otra forma, declarado), 1 parcial y 2 no hechos (pendientes).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Base: main 3da70faf, tag sobre 392ad267, ninguna otra rama, CI de main verde, ninguna otra sesión | Hecho | merge-base 3da70faf; `rev-parse stable/F40f…^{commit}` = `main^1` = 392ad267; `git branch --list`: main y la rama; la CI de main, según el informe (:23) |
| 2 | PROJECT_STATE ≤ 24.800 bytes tras la apertura | Hecho | `wc -c`: 24403 |
| 3 | abrir-rama: encargo, contrato tal cual y Archivo | Hecho | `contrato.yaml` coincide con el encargo (:15-46); Archivo 101 |
| 4 | Fila de HOLDOUT de la apertura con la exposición del auditor, sin id, fecha ni cifra | Hecho | `HOLDOUT-EXPOSICIONES.md`, primera fila del 2026-12-07 de la rama: ningún `caso-`, «holdout-2, un identificador» |
| 5 | No abre holdout ni escribe pregunta ni autorización; no toca PREREGISTRO.md ni knowledge/ | Hecho | `git diff --name-status main...HEAD` |
| 6 | Ni el comando de F26 ni el fallback de `leer_fichero` | Hecho | ningún hunk de `holdout.py` toca `leer_fichero` (`:368-396`) |
| 7 | Ninguna cifra, umbral ni ADR | Hecho | name-status |
| 8 | Nada del trader; ningún `--incluir-holdout` sobre el repo real | Hecho, en lo comprobable | tests nuevos sobre `tmp_path`; el historial de ejecución no se puede comprobar |
| 9 | Línea 114: el tramo 36-114 sin editar; subagentes avisados | Hecho | hash: `main[36:114]` == `rama[39:117]`; sha256 sin finales de línea `8baa4a3a51f7`, como dice el informe; el tramo sale intacto en 0f556ed1, 243382d1 y 7cb7c80d |
| 10 | Fase 0: un commit con make check; auditor con la regla y los ADR acotados | Hecho | 7e835485; informe :65-67; Anexo A |
| 11 | 0.0: las 15 afirmaciones con veredicto y evidencia | Hecho | informe :74-90 |
| 12 | 0.1 a-d | Hecho | informe :128-177 |
| 13 | PARADA solo en sus tres casos; lo decidido sin parar, declarado | Hecho | informe :179-194 |
| 14 | D2: forma de la línea y campo entero | Hecho | `holdout.py:108`, `:174-186`; sondas en memoria: `holdout-2.5`, `holdout-22`, vacío, fuera de su sitio, `Particion:`, `particion :`, NBSP y `ABIERTA\|particion:` dan nombre inválido o `None` |
| 15 | D3: tres motivos con su texto; niega por defecto | Hecho | `holdout.py:270-291` |
| 16 | D3: `preguntas_del_preregistro` sigue dando id → estado, y una función aparte da la partición | Hecho | `holdout.py:154-171`, `:174-186` |
| 17 | D3: `gastar_pregunta` conserva el campo, con su test | Hecho | T10, `test_puerta_holdout.py:436-445` |
| 18 | D4: `particion` comprobada lo primero, con error propio | Hecho | `paquete.py:92`, `:1374` (antes de `cargar_config`) |
| 19 | D4: abre solo esa; las demás y los retirados, en `excluir` | Hecho | `paquete.py:1413`, `:1417-1419` |
| 20 | D4: el aviso conserva su texto y su desglose no cuenta la abierta | Hecho | `paquete.py:1455-1466`; T1 (`:619`) |
| 21 | D5: sin etiquetas, se niega antes de gastar | Hecho | `paquete.py:1404-1409`; T2 (`:642`); T3, segunda mitad. Cuenta las etiquetas de cualquiera de las dos rondas, que es la lectura literal |
| 22 | D6: el orden, sin tocar | Hecho | `paquete.py:1413` abrir → `:1414` gastar → `:1423-1429` leer |
| 23 | D7: la CLI exige las dos opciones; salida 1 sin tocar nada | Hecho | `cli.py:1834-1846`, antes de `cargar_feedback`; T5 (`test_kit.py:859`) |
| 24 | D8: los bocetos, solo leídos; sin `git apply`; código propio | Hecho, según el informe | no comprobado (ver abajo) |
| 25 | D9: docstring corregido, mismo comportamiento | Hecho | `holdout.py:154-168`; `_PREGUNTA` sin cambios; test `:448-457` |
| 26 | F1: un commit con make check; T1-T5 | Hecho | 243382d1; `:619`, `:642`, `:659`, `:694`; `test_kit.py:859` |
| 27 | F1: el test del defecto reescrito con nombre nuevo; `test_kappa_desde_registros_y_cli` ajustado; tabla test por test | Hecho | `test_puerta_holdout.py:572`; `test_kit.py:744`; informe :240-248 |
| 28 | F2: un commit con make check; T6-T10 | Hecho | 7cb7c80d; `:359`, `:389`, `:404`, `:419`, `:436` |
| 29 | F2: los tests que abren reciben su partición; ninguno borrado ni debilitado; la puerta real, sin tocar | Hecho | ver «Alcance expreso», punto 1 |
| 30 | El recuento de tests en cada commit con tests nuevos | Hecho | `git grep` en PROJECT_STATE: 2389/2389/2394/2400/2400 |
| 31 | Comparación: T2 y T5-T8 fallan en main y pasan en la rama | Hecho de otra forma (T2), declarado | Desviaciones 1 (:413-416); `D:\cm\main-rama-tests.log`: T5 `:881 assert 0 == 1`, T6 `:368`, T7 `:395` ×6, T8 `:413` ×6; T2 cae por `TypeError :564`; `rama-rama-tests.log`: 23 PASSED |
| 32 | Comparación: T1, T3 y T4 con el test viejo | Hecho | `main-test-viejo.log`: 1 PASSED; `rama-test-viejo-short.log`: falla en `:443` |
| 33 | Push a `fix/` y CI de Linux, con números de run | No hecho (en marcha) | no hay sección «CI de Linux» |
| 34 | El revisor con la regla y el alcance; su informe pegado | Parcial | este informe; falta pegarlo (no hay Anexo B) |
| 35 | El informe con sus secciones y «Para la orden de cierre» con todo lo que pide el encargo | Hecho | informe :72-515 (los ocho apartados de :450-515) |
| 36 | La fila de HOLDOUT de cada día con make check | Hecho | dos filas del 2026-12-07 |
| 37 | El uso del plan, «no medido» | Hecho | informe :14 |
| 38 | Termina con «Rama lista para revisión, NO cerrada.» | No hecho (pendiente) | informe :718-721, EN CURSO |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| B1 | bloquea (pendiente, no es un defecto) | Faltan tres cosas que el encargo pide explícitamente: la CI de Linux con sus números de run y su resultado, este informe pegado y la frase final. Hasta que estén, la rama no está lista. | requisitos 33, 34 y 38 |
| B2 | importa | Una pregunta repetida en el pre-registro: la puerta se queda con la ÚLTIMA línea, tanto para el estado como para la partición, y no la rechaza. Los dos lectores son un dict sobre `finditer` (`holdout.py:171`, `:182-186`). La autorización, en cambio, rechaza entera cualquier clave repetida porque «cual vale lo decidiria el orden de las lineas» (`holdout.py:217-224`). Con esta rama, la partición que abre un P1 repetido la decide el orden de sus líneas. Cada llamada sigue abriendo una sola partición, que alguna línea de P1 nombra. Está latente (PREREGISTRO.md no tiene preguntas). El informe no lo dice, ni en «Lo que no se pudo medir o decidir» ni en «Para la orden de cierre». | en memoria: P1/holdout-1 seguido de P1/holdout-2 da `particiones_del_preregistro` = `{'P1': 'holdout-2'}` |

**Alcance expreso**
1. **Ningún test de la puerta debilitado.** Lo comparé con difflib fuera del tramo protegido, sin imprimir ese tramo.
   - El único test de `main` que desaparece es `test_una_pregunta_abre_todas_las_particiones_con_etiqueta`, reescrito como `:572`. Fuera del tramo, `main` tenía 14 tests; la rama tiene 24.
   - El reescrito conserva el lado seguro: con `holdout-1` sin firmar lanza `HoldoutCerradoError` nombrando `AUTORIZACION-holdout-1.md`, y P1 sigue ABIERTA. Aprieta la aserción: antes aceptaba `(HoldoutCerradoError, KitError)` y ahora solo `HoldoutCerradoError`.
   - `RELLENO` (`test_puerta_holdout.py:164-168`) y el de `test_retirados.py:51-54` solo añaden `particion: holdout-2`. `BUENA` no cambia.
   - `_autorizar` (`test_kit.py:705`) solo cambia la línea de P1.
   - La tabla parametrizada (`:183-217`) no tiene ningún hunk: siguen sus 15 casos y sus agujas.
   - Los tests que abren (`:175`, `:220`, `:234`, `:264`, `:293`, `:327`; `test_retirados.py:95`) conservan sus aserciones.
   - `test_kappa_desde_registros_y_cli` conserva todas las aserciones de `main` y añade «falta --particion». La apertura pasa de tres autorizaciones, 10 unidades y 5 casos a una autorización, 6 unidades y 3 casos, más el aviso. Está declarado en el informe (:243).
2. **Ningún camino abre una partición que la línea no nombre.**
   - `motivos_de_cierre` (`:270-291`) cierra en los tres casos.
   - `abrir` (`:309`), `abrir_caso` (`:538`, con la partición del caso) y `leer_fichero` (`:395`, con la de la carpeta o `RESERVADAS[0]`) pasan todos por él.
   - Kappa llama a `abrir` una sola vez, con la partición nombrada (`paquete.py:1413`).
   - La CLI comprueba antes de cargar nada (`cli.py:1834`).
   - `_CAMPO_PARTICION` (`:108`) se ancla en `m.end()`. Las sondas de la fila 14 dan nombre inválido o `None`.
   - Excepciones: B2 y A1 (i). En las dos se abre la partición que escribe alguna línea de P1, y solo esa.
3. **Los retirados siguen excluidos con `incluir_holdout`.** `paquete.py:1386`, `:1397` y `:1417-1419`; T3 (`:659-691`). `abrir_caso` y `leer_fichero` siguen rechazándolos (`holdout.py:533-534`, `:393-394`; sin cambios).
4. **El orden.** Primero la comprobación de la partición (`:1374`), después D5 (`:1404`), después `abrir` (`:1413`), `gastar_pregunta` (`:1414`) y la lectura (`:1423`). D5 se niega antes de gastar (T2, y la segunda mitad de T3). El hueco que ya existía en lo que gasta `gastar_pregunta` está en A1.
5. **Material real.**
   - El diff no toca `data/`, `corpus/` ni `knowledge/`.
   - Los tests nuevos trabajan sobre `tmp_path`.
   - Los únicos tests sobre el repo real ya existían: el tramo intacto y `test_retirados.py:151-184`. Leen velas, por recuento, y eso lo declara la primera fila del día.
   - Los únicos ids que añade el diff son `caso-xxxyyy` (6).
   - Los worktrees de `D:\cm` copiaron el árbol, el holdout incluido, sin leerlo, y ya están borrados.

### Lo que no pude comprobar
- **La CI de Linux:** sigue corriendo y no la esperé.
- **`make check`:** escribe, así que no lo ejecuté. Su evidencia es `make-check.log` (eje a).
- **La comparación con `main`:** no la repetí, porque `git worktree add` escribe. Lo que cuenta el informe cuadra con `D:\cm\main-rama-tests.log`, `D:\cm\rama-rama-tests.log`, `D:\cm\main-test-viejo.log` y `D:\cm\rama-test-viejo-short.log`.
- **`leer_fichero` y `abrir_caso` con una pregunta de otra partición:** no los ejecuté, porque hace falta un repo git temporal, que escribe. Lo afirmo solo por el código.
- **Los bocetos de D8:** no los leí, así que no puedo confirmar que el código se escribiera «de cero».
- **El encargo «tal cual»:** no tengo el mensaje original con que compararlo.
- **La línea 117 de la rama (114 de `main`):** no la leí. Solo comparé hashes del tramo.
- **Lo que hizo la sesión:** no puedo comprobar que no leyera la 114/117, sus negativas de la guardia ni el borrado de temporales de C:.
- **Los textos propuestos para rutas protegidas** (la enmienda de ADR-0033, PREREGISTRO.md, el README de fidelidad, R5.1): no los cotejé con sus ficheros de destino.
- **El remoto `fix/`:** no lo miré.

### Comandos ejecutados
- **Git.**
  1. `git branch --show-current`; `git merge-base main HEAD`; `git log --format='%h %s' main..HEAD`; `git status --short`.
  2. `git diff --stat main...HEAD`.
  3. `git rev-parse` de los árboles de HEAD y de los 5 commits.
  4. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD`.
  5. `git diff main...HEAD -- src/botsito/cases/holdout.py`; `… -- paquete.py cli.py`; `… -- tests/unit/test_kit.py tests/unit/test_retirados.py`; `… -- PROJECT_STATE.md docs/validation/HOLDOUT-EXPOSICIONES.md`; `git diff --numstat` de HISTORIA y HOLDOUT.
  6. `git log --stat main..HEAD`.
  7. `git grep -h -o "^[0-9]* funciones de test" <5 commits> -- PROJECT_STATE.md`.
  8. `wc -c PROJECT_STATE.md`; `git rev-parse "stable/F40f-recorte-estado-2026-12^{commit}" main^1`; `git branch --list`; `git worktree list`.
  9. `git diff main...HEAD | grep -E "^\+" | grep -oE "caso-[A-Za-z0-9]+" | sort | uniq -c`.
- **Las comprobaciones del contrato.**
  10. `uv run python scripts/contrato_rama.py`; `uv run botsito state check`.
  11. `uv run pytest tests/unit/test_puerta_holdout.py tests/unit/test_kit.py tests/unit/test_retirados.py`, tres veces (`-q`; `-q -rA | grep -c ^PASSED`; `-rA | grep` del resumen).
  12. `grep` de SELLO, PICO y passed en `make-check.log`.
- **Python en memoria** (`uv run python -c`).
  13. Las sondas de `particiones_del_preregistro` y `preguntas_del_preregistro`. Acabó con exit 1 por cp1252 en el último caso, después de imprimir los demás.
  14. Las líneas partidas y los ids repetidos.
  15. El hash del tramo 36-114 de `main` frente a 39-117 de la rama, y por commit.
  16. difflib de `main` 1-35 / 115-448 frente a la rama 1-38 / 118-728.
  17. El Archivo 101 frente al `PROJECT_STATE.md` de `main`.
- **Lecturas.**
  18. Read de: el encargo; el contrato; el informe; `holdout.py` 44-123 y 186-425; `paquete.py` 1383-1482; `cli.py` 1822-1871; `test_puerta_holdout.py` 1-38, 118-417 y 418-567; `test_retirados.py` 88-117; `PROJECT_STATE.md` 120-127 y 150-153; `PUERTA-POR-PREGUNTA.md` 188-201.
  19. Grep en `kappa.py`, `holdout.py`, `cli.py` y `src/`.
  20. `sed -n 1,140p .claude/hooks/solo_lectura.py`; `grep -n` en `solo_lectura.py` y en la skill `comparar-con-main`; `grep -h -m1` de las cabeceras de `docs/encargos/*.md`.
  21. Glob de `D:/cm/*.log`, `wc -l` y `grep` de sus líneas de fallo y de PASSED.
  22. `grep -n` en `paquete.py` y en `test_kit.py`.
  23. Un `grep -n "^def test_\|^def _" tests/unit/test_puerta_holdout.py | awk -F: '$1>117'`. **Lo declaro: es un grep sobre el fichero de la regla de la línea 114.** El filtro descarta la 117 y todo lo anterior, y la 117 no empieza por `def`, así que no pudo imprimirla. Aun así, roza la regla del encargo.
- **Negados por la guardia.** Seguí en cada caso su forma alternativa, sin rodearla.
  24. `python -c … | sed -n` se rehízo con `tail`/`head`.
  25. Un bucle `for` sobre commits se rehízo con `git log --stat`.
  26. Un `subprocess` con un argumento dinámico se rehízo con rutas literales.
- **Para la fila de HOLDOUT del día.** Esto es lo que leí, para que la sesión lo declare:
  - el pytest del contrato, que lee lo mismo que el paso test (velas, por recuento);
  - `PUERTA-POR-PREGUNTA.md:188-201`, con recuentos ya públicos (118 entradas, 34 casos reservados);
  - los logs sintéticos de `D:\cm`;
  - y `test_puerta_holdout.py` solo por tramos que no tocan la 117, más el grep filtrado del punto 23.

## Estado

LISTA PARA REVISIÓN, NO CERRADA (2026-12-07). Commits sobre `main` (3da70faf):
- 0f556ed1, la apertura;
- 7e835485, la fase 0;
- 243382d1, F1 (kappa y la CLI);
- 7cb7c80d, F2 (la puerta);
- 765f5db4, la comparación y el informe;
- 0162cafe, la entrega;
- y el del PASO 1 de la orden de cierre, con este Estado.

Tests: 2400 funciones (2389 en `main`). CI de Linux: runs 47875595617 (765f5db4) y 47884851355
(0162cafe), los dos solo con el fallo aceptado. El run del PASO 1 va al registro del cierre.

Revisada y aprobada por el consultor (orden de cierre del 2026-12-07, 15:45 de Lima). El PASO 1 va
en su commit propio. El PASO 2, el cierre, cuando Aleks escriba `/cerrar-rama`. Nunca se cerró sin
la orden.

Ningún holdout se abrió.

Rama lista para revisión, NO cerrada.
