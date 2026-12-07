# PREREGISTRO-INVENTARIO · Lo que hace falta para rellenar PREREGISTRO.md (R5.1, entrada G) · fase 0 y segundo tiempo

> PLANTILLA hasta la fase 0 (la línea con que nació): la fase 0 ya está, abajo.

Rama `trabajo/preregistro`, abierta el 2026-11-19 desde `main` en e490fe33 (commit de estado sobre
el merge 50f6a6fc del tag `stable/F39f-laminas-sesion-7b`). Encargo:
`docs/encargos/trabajo-preregistro.md`. Tramo: R5 (R5.1 de `docs/plan/HOJA-DE-RUTA.md`; la G de la
Next Action). Tag previsto: `stable/F39g-preregistro` (no existe ni en local ni en origin:
`git tag -l 'stable/F39g*'` y `git ls-remote --tags origin 'stable/F39g*'` vacíos). Riesgo: **alto**,
como manda el encargo (toca la puerta del holdout).

```ids-inexistentes
ADR-0087 — el de S-15, que nunca se creó; se cita como precedente de un número saltado
ADR-0095 — declarado inexistente por trabajo/laminas-sesion-7b; se cita para decir por qué no se usa
```

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse --short main` = `e490fe33`, y `git rev-parse main origin/main` da dos veces
  `e490fe3361701bb30f1d5708674d1acf0678d813`.
- `git rev-parse "stable/F39f-laminas-sesion-7b^{commit}"` = `50f6a6fc9293bdb5f9b72a54a9d394e10289b89f`
  = `git rev-parse main^1`; el tag está en origin (`git ls-remote --tags origin` lo da).
- CI de `main` sobre e490fe33: run **44576448998**, `completed` / `success`
  (`gh run view 44576448998 --json headSha,status,conclusion`: `headSha` =
  `e490fe3361701bb30f1d5708674d1acf0678d813`).
- `git branch --list` solo da `main`; `git ls-remote --heads origin "fix/*"` sale vacío.

## Cómo se hizo, y qué no se tocó

Solo lectura del repo, más tres guiones que imprimen recuentos, commiteados en
`anexos/PREREGISTRO-INVENTARIO/` con su salida:

| Guion | Qué lee | Qué imprime | Salida |
|---|---|---|---|
| `recuento_particiones.py` | `casos_reservados`, `casos_retirados`, `casos_medidos` y `cargar_retirados` (`src/botsito/cases/holdout.py`), y los VALORES de la `asignacion` de cada reparto de `repartos_commiteables` | días por partición, retirados (y cuántos con `retirado_el` anterior al 2026-10-17), medibles; ninguna clave | `recuento-particiones.txt` |
| `exposiciones_por_particion.py` | `docs/validation/HOLDOUT-EXPOSICIONES.md` | filas que nombran cada partición y su fecha de declaración (primera columna); nada del contenido | `exposiciones-por-particion.txt` |
| `densidad_construccion.py` | `anexos/RECORRIDA-CONSTRUCCION-2/cuenta-por-mes.txt` (construcción) | operaciones del trader por día `dev` y por mes | `densidad-construccion.txt` |

Dos negativas, ninguna rodeada: el clasificador de Claude Code negó un `grep -rn` sobre `knowledge/`
y `docs/validation/` buscando umbrales de kappa (recursivo sobre una carpeta que contiene el
holdout; con razón), y lo rehíce con Grep limitado a `docs/adr/` y al primer nivel de
`docs/validation/`; la guardia negó un `git ls-files | grep` y un bucle `for`, que rehíce con rutas
literales. El subagente del barrido de 0.1 dice que un primer Grep suyo devolvió dos líneas de
`docs/validation/anexos/` (de `A-16-proveedor-de-datos…md` y de `METODO-FIDELIDAD-RENTABILIDAD/README.md`)
y que no las usó ni abrió esos ficheros; ninguno está en `.claude/hooks/ficheros_con_ocultos.txt`.

En el primer tiempo, nada de `src/`, `tests/`, `knowledge/` ni `docs/adr/` cambió y `PREREGISTRO.md` siguió con su marca; lo que tocó el segundo, en «El segundo tiempo».
Ninguna corrida del arnés, de `motor laminas` ni de `motor decisiones`; nada de `data/`. Ningún
fichero de `knowledge/cases/holdout/**`. Ninguna fecha de un día reservado en lo commiteado.

---

## 0.1 Las herencias

Búsqueda de los diez términos del encargo en la Next Action, los pendientes heredados (texto entero
en `docs/state/HISTORIA.md`), Technical Debt, la hoja de ruta (R5.1 a R5.6) y los 92 informes de
primer nivel de `docs/validation/` tocados desde el 2026-10-01 (`git log --since=2026-10-01
--name-only -- 'docs/validation/*.md'`, sin `anexos/`). El barrido de los informes lo hizo un
subagente de solo lectura; tres de sus citas las comprobé yo (`SEPTIEMBRE-ENTRA.md:32-33`,
`SESGO-H4-COLOR.md:665-673`, `METODO-FIDELIDAD-RENTABILIDAD.md:543-551`). Columna «la cubre»: el
punto de este informe que la trata.

| Herencia | Fichero:línea | Qué pide a esta rama (o a G) | La cubre |
|---|---|---|---|
| La G | `PROJECT_STATE.md:34` | rellenar PREREGISTRO con lo de ADR-0092 §13; antes, el consultor fija cuántos días reservados y si se pide otro mes; condiciones previas de Technical Debt y A-16; cambiar `test_puerta_holdout` en el mismo commit; MASTER_PLAN §H y la fila de F30; holdout-3 y fidelidad-1 con días retirados; S-14 al elegir libros | 0.2 d, 0.3, 0.6, 0.7, 0.8 |
| R5.1 | `docs/plan/HOJA-DE-RUTA.md:418-430` | métrica, umbral, partición, autorización; «una pregunta abre N particiones» (rama de código); qué conjunto es el universo; A-56; A-16; S-14. «Hecho cuando: PREREGISTRO relleno y commiteado, y la puerta abre una sola partición» | 0.2 c, 0.3, 0.6 |
| R5.2 · Mayo | `HOJA-DE-RUTA.md:432-440` | medir mayo cuando la corrida llegue al umbral de ADR-0070 | 0.5 (no es de esta rama) |
| R5.5 · F26 y F27 | `HOJA-DE-RUTA.md:462-467` | F26 y F27 con su cifra contra el umbral pre-registrado; depende de R5.1, R5.2 y R5.3 | 0.5, 0.6 d |
| R5.6 · Rentabilidad | `HOJA-DE-RUTA.md:469-481` | «la spec sellada en PREREGISTRO (G)»; heredados 7, 9 y 10; calendario de cierres; F17 | 0.7 |
| Heredado 6 (febrero) | `HISTORIA.md:696` | febrero no se toca ni se descarga: rama propia y declaración | 0.3 |
| Heredado 7 (junio) | `HISTORIA.md:698` | la guardia de `stable/F14-cobertura` saca junio del universo de un paquete ciego; el reparto de la sesión 1 tiene once días de junio reservados | 0.3, 0.7 (R5.6 lo nombra por junio de 2025) |
| Heredado 9 (re-descargar) | `HISTORIA.md:701` | re-descargar un mes rompe `kit build`; R5.6 lo nombra por los manifiestos de 2025 | 0.7 (de la rama de la medida) |
| Heredado 10 (demo, F17) | `HISTORIA.md:702` | el grabador de spread y ticks; F17 da el deslizamiento | 0.7 (§4) |
| TD «F26 lee 3,00/3,75» | `PROJECT_STATE.md:128` | A-56, medida o declarada conocida | 0.6 a |
| TD «dos días sin partición» | `PROJECT_STATE.md:132` (entera, `HISTORIA.md:569`) | F26 tiene que saberlo | 0.3 |
| TD «una pregunta abre N particiones» | `PROJECT_STATE.md:133` (entera, `HISTORIA.md:570`) | bloqueante antes de la primera autorización; el arreglo es rama propia | 0.2 c |
| TD «fallback de `leer_fichero`» | `PROJECT_STATE.md:134` (entera, `HISTORIA.md:571`) | juzga una carpeta desconocida bajo `holdout-1`; entra el día que tenga llamante | «Lo que el encargo no preguntó» |
| TD «lector guardado por camino» | `PROJECT_STATE.md:130` (entera, `HISTORIA.md:567`) | el día que un camino guarde material reservado en `knowledge/cases/<camino>/`, lector guardado antes | «Lo que el encargo no preguntó» |
| TD «no_trade por ausencia» y S-14 | `PROJECT_STATE.md:126` | sin decidir; S-14 | 0.6 c |
| TD «M1 de marzo en cada `make check`» | `PROJECT_STATE.md:102`, `:105`, `:107` | se declara cada día | Exposiciones |
| `ACTIVAR-SESION-05.md:1146-1148` | | R5.1: al elegir libros, los sin vídeo omiten las sesiones de break even | 0.6 c |
| `CASES-REJILLA.md:772` | | G: el consultor fija antes cuántos días y si se pide otro mes | Decisiones |
| `CORRIDA-CONSTRUCCION.md:1790`; `SESGO-H4-COLOR.md:1287-1324` | | holdout-3 y fidelidad-1 con días retirados: F26 lo tiene en cuenta | 0.3 |
| `SESGO-H4-COLOR.md:665-673` | | el sesgo del trader en directo sobre velas de `fidelidad-1` (v6 1:03:48-1:05:35): «lo que eso vale para la fidelidad lo decide F26 al rellenar el PREREGISTRO» | 0.3, decisiones |
| `SEPTIEMBRE-ENTRA.md:32-33` | | «F26 excluye en bloque los días sin operaciones» del rango de septiembre, por anticipado | 0.3, decisiones |
| `METODO-FIDELIDAD-RENTABILIDAD.md:348`, `:1061-1074`, `:1269` | | la NOTA de PREREGISTRO (borrador) y la línea de G; no aflojar `test_puerta_holdout` | 0.8, 0.2 d |
| `METODO-FIDELIDAD-RENTABILIDAD.md:543-551` | | si la rentabilidad se midiera en reservados iría por la puerta en la misma apertura que F26 (descartado: se mide sobre 2025) | 0.7 |
| `PLATAFORMA-ADELANTADA.md:39-41`; `CAPA-GENERADA.md:364` | | la parte de estrategia de la capa (RN-032, hash de la spec) espera a F26 | 0.7 (hash) |
| `FILTRADAS-ESCENARIO-B.md:804` | | F26 cita dos filas de exposición | 0.3 |
| `BARRIDO-SESION-5.md:85` | | A-16 y A-56 se miden, no se preguntan | 0.6 |
| `PUERTA-POR-PREGUNTA.md:169-216` (anterior al 2026-10-01; lo trajo el auditor) | | «una pregunta abre N» bloqueante y rama propia; `kit kappa --incluir-holdout` sin etiquetas gasta la pregunta sin abrir nada; «la primera autorización real será `fidelidad-1`» | 0.2 c, decisiones |

---

## 0.2 La puerta, tal como es hoy

**Los ADR que la sostienen, y los que no pintan.** Pintan: ADR-0021 (qué es abrir, §1; quién
autoriza y con qué, §3: «`PREREGISTRO.md` commiteado ANTES con los umbrales, mas un ADR que diga que
se midio y contra que umbral»; §6: `holdout-1` para la nota de F26, `holdout-2` para corregir,
`holdout-3` para la fase final; §7: pedir un mes no tocado), ADR-0033 (la puerta y su enmienda del
2026-09-21), ADR-0025 (el reparto de mayo no se toca), ADR-0034 y ADR-0036 (septiembre, el camino
de fidelidad y sus nombres de partición), ADR-0035 (los dos días fuera del paquete), ADR-0037 (la
granularidad por día), ADR-0041 (los retirados), ADR-0043, ADR-0047 (la unidad es la operación
también en el holdout), ADR-0046 (marzo), ADR-0072 (quién lee la columna de fechas). Añado:
ADR-0070 y ADR-0092 (umbral de construcción y papel de F26), ADR-0040 y ADR-0073 (A-56). No pintan
en la puerta: ADR-0042 (el reparto dev-visto no tiene particiones reservadas; la puerta solo recorre
sus repartos, `holdout.py:61-63`) y ADR-0088 (cómo se cuentan los nombres de dentro del holdout: es
de la guardia de la sesión, no de la puerta).

**(a) Qué forma tiene que tener `PREREGISTRO.md` para que la puerta lo dé por relleno, y qué no lee.**
Lo único que la puerta lee del fichero (`motivos_de_cierre`, `holdout.py:151-232`):
1. que esté commiteado y sea igual en el árbol que en `HEAD` (`_commiteado_y_sin_cambios`,
   `:124-134`; normaliza BOM y CRLF);
2. que la cadena `SIN RELLENAR` no aparezca **en ninguna parte** del fichero (`:159-165`, por
   subcadena: quitarla también de los comentarios);
3. las líneas de pregunta, por la expresión `_PREGUNTA` (`:88-91`): `- pregunta: <id> | estado:
   <estado>`, con el id empezando por letra o dígito; lo que siga tras el estado es libre. Se busca
   en **todo** el texto (`preguntas_del_preregistro`, `:137-148`, `finditer` con `MULTILINE`): el
   encabezado `## Preguntas` lo dice el docstring (`:140`), pero **el código no lo exige**. La
   pregunta que cita la autorización tiene que existir y estar exactamente `ABIERTA` (`:220-231`).

**No lee nada más**: ni `umbral:`, ni la métrica, ni la partición, ni las exposiciones, ni a qué
partición va cada pregunta. Medido en los propios tests: `RELLENO` lleva `umbral: 0.8` y ningún
código lo lee (`test_puerta_holdout.py:145-148`), y el test que lo cambia a 0.6 solo cierra la
puerta por el blob (`:214-230`). **Las cifras del fichero las protege solo el `preregistro_blob`**,
y con una consecuencia declarada: si se cambian y se devuelven byte a byte, la puerta vuelve a abrir
(`holdout.py:33-35`). De la autorización tampoco lee el ADR: solo que exista un fichero
`docs/adr/<NNNN>-*.md` (`:195-197`); su contenido -«qué se midió y contra qué umbral», ADR-0021 §3-
no lo comprueba nadie.

**(b) Qué ata la autorización a la versión del fichero.** `AUTORIZACION-<particion>.md`, commiteada
y sin cambios en el árbol (`:166-170`), con seis campos sin repetir (`:77-84`, `:171-190`):
`particion` (tiene que ser la que se abre), `autorizado_por`, `fecha` (AAAA-MM-DD), `adr` (que
exista), `pregunta` y `preregistro_blob`, que tiene que ser `git rev-parse HEAD:docs/validation/PREREGISTRO.md`
(`:198-214`). Consecuencias, medidas en los tests:
- **cualquier** cambio del fichero, commiteado o no, cierra todas las autorizaciones de todas las
  particiones (`test_una_autorizacion_sin_commitear_no_autoriza`, `:200-211`;
  `test_cambiar_el_preregistro_despues_de_autorizar_cierra_la_puerta`, `:214-230`); hace falta una
  autorización nueva con el blob nuevo;
- **gastar una pregunta es un cambio del fichero** (`gastar_pregunta`, `holdout.py:269-301`): tras la
  primera apertura, toda autorización anterior -también las de otras particiones y otras preguntas-
  deja de valer (`test_una_pregunta_gastada_no_se_vuelve_a_abrir`, `:273-304`);
- y por lo mismo: **escribir algo después en `PREREGISTRO.md`** (el hash de la spec, una NOTA, una
  pregunta nueva) invalida las autorizaciones ya dadas. Pesa en la decisión 5.

**(c) «Una pregunta abre N particiones».** El único bucle está en `kappa_entre_sesiones`
(`src/botsito/cases/paquete.py:1364-1373`): cuenta las particiones reservadas con etiqueta en las
dos rondas (`por_particion`), llama a `abrir` para **cada una** con la misma pregunta y gasta la
pregunta **una vez**. Lo que permite hoy: contestar una pregunta exige firmar toda partición
reservada con etiqueta en esas rondas, o el comando falla entero sin gastar
(`test_una_pregunta_abre_todas_las_particiones_con_etiqueta`, `test_puerta_holdout.py:373-432`); y
una autorización de cada partición que cite la misma pregunta abre las N a la vez. La puerta no ata
la pregunta a una partición: en el pre-registro la línea de pregunta no lleva partición, y en la
autorización la pregunta y la partición son campos independientes. Dos datos más, de
`PUERTA-POR-PREGUNTA.md:198-203`: hoy no hay ningún `LABEL_CASE`, así que `kit kappa
--incluir-holdout --pregunta P1` **gasta P1 sin abrir nada**; y `leer_fichero` no tiene llamante de
producción: la puerta protege hoy un solo comando, `kit kappa --incluir-holdout`.

> **Corrección del 2026-12-07 (`trabajo/kappa-una-particion`):**
> `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` ya no existe con ese nombre: se
> reescribió como `test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama`, y afirma lo
> contrario. El cuerpo queda intacto.

El cambio mínimo, **descrito y no hecho**:
1. `kappa_entre_sesiones` recibe la partición que se abre (y la CLI una opción `--particion`,
   obligatoria con `--incluir-holdout`); llama a `abrir` solo para ella, y los casos de las demás
   particiones siguen en `excluir` (`excluir = (etiquetados - casos de esa partición) |
   (etiquetados & retirados)`); gasta la pregunta una vez, como hoy;
2. opcional, para cerrar el espejo desde el pre-registro: la línea de pregunta lleva su partición
   (`- pregunta: P1 | estado: ABIERTA | particion: holdout-1 | ...`) y `motivos_de_cierre` exige que
   la `particion` de la autorización sea la de la pregunta.
Tests que romperían: `test_una_pregunta_abre_todas_las_particiones_con_etiqueta`
(`test_puerta_holdout.py:373`), que hoy exige el fallo nombrando `AUTORIZACION-holdout-1.md` y
pasaría a tener que exigir que se abre solo `holdout-2` y que la etiqueta de `holdout-1` sigue sin
leerse; y `test_kappa_desde_registros_y_cli` (`tests/unit/test_kit.py`, con `_autorizar` en
`:705-735` firmando las tres particiones con P1 y esperando `unidades: 10` en `:815-817`). Con el
punto 2, además, `RELLENO`/`BUENA` de `test_puerta_holdout.py:145-152` y `RELLENO` de
`test_retirados.py:51`. Las cadenas de comando de `test_revisor.py:187` y `:224` no rompen (solo
clasifican la orden).

> **Corrección del 2026-12-07 (`trabajo/kappa-una-particion`):**
> `test_una_pregunta_abre_todas_las_particiones_con_etiqueta` ya no existe con ese nombre: se
> reescribió como `test_una_pregunta_abre_solo_la_particion_que_nombra_quien_llama`, y afirma lo
> contrario. El cuerpo queda intacto.

**(d) El test que cambia en el commit que quite la marca, y su sustituto.**
`test_con_el_preregistro_de_hoy_la_puerta_se_niega_y_nombra_adr_0021`
(`test_puerta_holdout.py:34-40`, parametrizado sobre las seis `RESERVADAS`) afirma tres cosas: la
marca está en el fichero (`:36`), la puerta se niega con «ADR-0021 §3» y el motivo contiene «sigue
vacio» (`:39`) y nombra `AUTORIZACION-<p>.md` (`:40`). Dos roturas, no una:
- quitar la marca rompe `:36` y `:39`;
- **y antes, cualquier edición del fichero** rompe `:39` en el `make check` que sella el commit: con
  el fichero estadiado y sin commitear, el motivo pasa a ser «no esta commiteado tal como esta en el
  arbol» y no «sigue vacio». Es lo que paró la NOTA en la PARADA 2 de
  `METODO-FIDELIDAD-RENTABILIDAD.md` (`:1061`); vale para el segundo tiempo de esta rama aunque la
  marca se quedara.
Sustituto que propongo describir en el segundo tiempo (no escrito): para cada reservada, la puerta
se niega con «ADR-0021 §3» y nombrando `AUTORIZACION-<p>.md` (cierto commiteado o no, mientras no
haya autorizaciones), más dos afirmaciones que no dependen del estado de git: que no existe ningún
`docs/validation/AUTORIZACION-*.md` en el repo real, y que `preguntas_del_preregistro` del fichero
real da solo estados `ABIERTA` o `GASTADA`. La marca deja de ser una de las barreras; quedan la
autorización por partición y la pregunta `ABIERTA`. `test_kit.py:806-811` (repo sintético) y
`test_retirados.py` no dependen del fichero real.

---

## 0.3 Las particiones

**Recuento** (`recuento_particiones.py`, salida en el anexo; ninguna clave impresa):

| Partición | Reparto | Días | Retirados | de ellos, `retirado_el` antes del 2026-10-17 | Medibles por `casos_medidos` | Filas de HOLDOUT-EXPOSICIONES que la nombran | Declaradas los días |
|---|---|---|---|---|---|---|---|
| holdout-1 | `kit/2026-09-09-sesion-01` | 8 | 0 | 0 | 8 | 15 | 2026-09-11, -12, -13, -22; 2026-10-04, -10, -14, -17, -18, -27 |
| holdout-2 | `kit/2026-09-09-sesion-01` | 8 | 0 | 0 | 8 | 16 | las mismas diez fechas, más 2026-11-19 (la fila de esta rama, que nombra el día quemado; no es una exposición nueva) |
| holdout-3 | `kit/2026-09-09-sesion-01` | 8 | 1 | 1 | 7 | 19 | las mismas, más 2026-11-08 |
| fidelidad-1 | `fidelidad/eurusd-2026-09` | 10 | 4 | 1 | 6 | 4 | 2026-09-23; 2026-10-04, -10, -17 |
| fidelidad-2 | — | 0 | 0 | 0 | 0 | 0 | — |
| fidelidad-3 | — | 0 | 0 | 0 | 0 | 0 | — |
| **total** | | **34** | **5** | **2** | **29** | | |

Además, 15 filas nombran «holdout» sin partición (entre el 2026-09-20 y el 2026-11-14), y la tabla
tiene 149 filas en total (`exposiciones-por-particion.txt`, sacada con la fila de esta rama ya
ampliada). Las fechas de retirada: una del 2026-09-23, una del 2026-10-14 y tres del
2026-10-17 (`retirados.yaml:11-13` lo dice igual). Los repartos de los cuatro meses de construcción
(`visto/2026-01`, `-04`, `-07`, `-08`) solo tienen `dev` (21, 21, 13 y 21).

Lo que el recuento NO dice, y pesa más que el recuento:
- **La Next Action se queda corta con `fidelidad-1`**: dice «3 días medidos menos desde el
  2026-10-17» (`PROJECT_STATE.md:34`) y son 4 retirados, uno de ellos del 2026-09-23 (el día de v6):
  medibles 6 de 10, no 7. La cabecera de `retirados.yaml:11-13` ya decía 6.
- **El día quemado de `holdout-2` no está en `retirados.yaml`**: `HOLDOUT-EXPOSICIONES.md:176-180`
  (obligación 4) dice que F26 lo excluye y que `holdout-2` «se queda en 3 dias medibles», pero
  `casos_medidos` lo cuenta como medible (0 retirados en `holdout-2`). La exclusión vive solo en
  prosa.
- **Los 24 días de `holdout-1/2/3` son de mayo y de junio de 2026** (`recuento-compuerta.txt` de
  METODO-FIDELIDAD-RENTABILIDAD §1.3: los 34 reservados están en 2026-05, 2026-06 y 2026-09). Junio
  quedó descartado como material el 2026-09-12 (`PREREGISTRO.md:28-29`; heredado 7, once días de
  junio reservados): **los días de junio no tienen operaciones del trader**, y la ingesta no ingiere
  un día de un mes sin `cobertura_material` (`cases/ingesta.py:24-29`). Los de mayo, por partición,
  son 6, 4 y 3 según `PREREGISTRO.md:28` y la fila del 2026-09-11 de HOLDOUT-EXPOSICIONES. Partir
  los medibles por mes exige leer el mes de la clave: no lo saqué (el encargo lo limita a contar
  valores) y va a la PARADA (decisión 2). Con lo escrito: `holdout-2` con material, 3 (4 menos el
  quemado); `holdout-3`, 3 o 2 según de qué mes sea el retirado del 2026-10-14, que no sé.
- **Septiembre no es ciego** (ADR-0034) y el trader dio su sesgo en directo sobre velas de días de
  `fidelidad-1` (`SESGO-H4-COLOR.md:665-673`); y «F26 excluye en bloque los días sin operaciones» de
  septiembre (`SEPTIEMBRE-ENTRA.md:32-33`).

**Los dos días del universo de la sesión 1 fuera de toda partición.** Recuento: **2** (universo 42,
paquete 40, porque los cupos suman 40). Fuente: `docs/validation/UNIVERSO-CONGELADO.md:32-60` (§2b)
y ADR-0035 «Impacto» (`docs/adr/0035-*.md:104-110`; ese párrafo escribe las fechas y no se copian).
No son `dev` ni holdout, «no queman ni protegen nada» y «no sirven para medir fidelidad contra un
reparto ciego» (UNIVERSO-CONGELADO.md §2b). **Lo que el ADR deja decidir**: sobre qué conjunto se da
cada cifra («un kappa sobre el universo y uno sobre el paquete no son el mismo conjunto»: toda cifra
dice sobre cuál), y que si algún día se etiquetaran habría que fijarlos antes en un paquete.

**El material fuera de construcción, por mes, sin abrir nada:**

| Mes | Qué hay | Estado | Por dónde entraría |
|---|---|---|---|
| Febrero 2026 | nada recibido | el mes limpio pedido al trader, «ciego, sin descargar y sin reparto»; reservado entero (`meses_reservados.yaml:29-35`); heredado 6 | rama propia y declaración (`HISTORIA.md:696`); no hay runbook |
| Marzo 2026 | xlsx y 7 imágenes, sin vídeo (`REGISTRO-MARZO.md` §1) | recibido el 2026-09-30, SIN ABRIR; reservado entero (`meses_reservados.yaml:36-41`, cuyo motivo aún dice «hasta que A-42 este resuelta»: está resuelta, ADR-0069, y el fichero es solo-añadir); no está en `vistos.yaml` (solo 01, 04, 05, 07, 08 y 09) | `docs/runbooks/ENTRADA-MARZO.md`: falta el paso 0 (marzo en `vistos.yaml`), el paso a (fechas, Aleks) y el sorteo; cupos por regla: 1/3 a `fidelidad-dev` y el resto a `fidelidad-2` y `fidelidad-3` (`knowledge/cases/fidelidad/config.yaml:102-107`; ADR-0046 §3); el paso b2 retira los días vistos en v13 |
| Mayo 2026 | xlsx, 7 capturas de Analytics y 2 de WhatsApp, sin vídeo (`fuentes.yaml:288-295`); `libros.yaml:41` | 6 `dev` y 13 reservados (6/4/3) más los de junio en las mismas particiones; el «conjunto de medida» de ADR-0043 son sus días `dev` | `kit/2026-09-09-sesion-01`; la medida, por R5.2 (ADR-0070) |
| Septiembre 2026 | xlsx y 6 capturas (ADR-0034:38), sin vídeo; **no está en `libros.yaml`** | sorteado (4 `fidelidad-dev`, 10 `fidelidad-1`); el libro no se puede leer sin su entrada (CLAUDE.md, ADR-0039) | camino de fidelidad (ADR-0036); falta declarar el libro |
| Octubre y noviembre 2026 | un vídeo de mapeo (2026-10-23 a 2026-11-17 según el trader) | SIN ABRIR, fuera del repo, no se ingiere; reservados enteros (`meses_reservados.yaml:49-64`) | ninguno escrito |
| Diciembre 2025 | xlsx y capturas de Analytics, sin vídeo | SIN ABRIR, fuera del repo; reservado entero hasta que el consultor decida (`meses_reservados.yaml:42-48`; NA:I) | R5.4; antes, `RENOVAR-CIERRES.md` condición 1; si va a construcción, la salida de `meses_reservados.yaml` con su ADR (hoy no existe) |

---

## 0.4 La densidad, solo sobre construcción

De `anexos/RECORRIDA-CONSTRUCCION-2/cuenta-por-mes.txt` (la línea base vigente, ADR-0070 NOTA del
2026-11-08), sección «## Por sesion» sumada por día y «Resumen por mes» para los días corridos
(`densidad_construccion.py`; el guion comprueba que la suma de cada mes da el total del resumen):

| Mes | Días dev | Operaciones del trader | Días con alguna | Media por día | Mediana | Mín | Máx |
|---|---|---|---|---|---|---|---|
| 2026-01 | 21 | 54 | 21 | 2,57 | 2 | 1 | 7 |
| 2026-04 | 21 | 35 | 16 | 1,67 | 2 | 0 | 5 |
| 2026-07 | 13 | 67 | 13 | 5,15 | 5 | 2 | 11 |
| 2026-08 | 21 | 42 | 19 | 2,00 | 2 | 0 | 6 |
| **total** | **76** | **198** | **69** | **2,61** | **2** | **0** | **11** |

Ningún día reservado entra. Julio, que cuenta como grabado en vídeo solo de forma provisional (`criterio_fidelidad.yaml`, `material_sin_video`; de abril, solo el día 29), tiene el doble de
operaciones por día que los otros tres (S-14: los libros sin vídeo omiten sesiones; 0.6 c). El
mínimo de potencia escrito para F26 son «36 unidades efectivas independientes»
(`AUDITORIA-2026-09-13-ultracode.md` §6.1, citado en `cases/fidelidad.py:18-24` y ADR-0036 §8), que
«nada construible hoy lo alcanza»; esa cifra se escribió para unidades de etiqueta, no para
operaciones, y no la traduzco.

---

## 0.5 La métrica de F26, tal como está escrita hoy

- **Unidad y emparejamiento** (ADR-0043:14-26): la operación dentro de su día y su sesión; uno a uno
  si coinciden día, sesión y dirección, |Δentrada| ≤ 3 puntos y |Δinstante de llenado| ≤ 15 min;
  desempate por menor |Δinstante|, menor |Δentrada| y la más temprana, voraz y global (`:78-79`).
- **Métricas**: cobertura = trader emparejadas / trader; precisión = bot emparejadas / bot, solo en
  días con alguna del trader; las del bot en días sin trader se informan aparte (ADR-0016); sin
  denominador, sin definir (`:80`).
- **Tolerancias** (`criterio_fidelidad.yaml:14-22`): `tolerancia_entrada_puntos: 3`,
  `tolerancia_instante_min: 15`, `tolerancia_stop_puntos: 3` (solo la fidelidad por criterios),
  `escala_puntos: 100000`.
- **`umbral_cobertura: "0.70"`, `umbral_precision: "0.60"`** (`:24-25`), «sobre el conjunto de
  MEDIDA». **ADR-0043:55-56: «Umbral de desarrollo: cobertura ≥ 70 % y precisión ≥ 60 % sobre el
  conjunto de medida. Esto NO es el PREREGISTRO del holdout.»** La cabecera del yaml (`:10`) lo
  repite. `medida: ["2026-05"]` (`:48`): son los días **`dev`** de mayo (y la parte `fidelidad-dev`
  de marzo, ADR-0043:49-52), no los reservados.
- **Fuera del criterio**: stop (solo en la fidelidad por criterios), **TP, resultado y gestión**
  (ADR-0043:34-40 con el recuadro de ADR-0092).
- **«Cambios»** (ADR-0043:59-61): no se modifica tras la primera salida del motor sobre la medida
  salvo con un ADR que declare quemado lo visto; **NOTA de ADR-0092** (`:63-69`): esa salida no se
  ha producido, ADR-0092 enmienda sin quemar mayo, y lo que obliga a declarar lo visto de
  construcción es ADR-0070 punto 4 (declarado en ADR-0092 §12).
- **ADR-0070**: mayo se mide solo cuando UNA corrida de `motor arnes` sobre toda la construcción,
  con `--simular`, perfil `ftmo-2step-swing-100k` y su primera fase, solo con opciones de la lista
  cerrada y una cuenta por mes, dé cobertura ≥ 0,70 y precisión ≥ 0,60 a la vez (`:44-70`, `:115-122`);
  el arnés lo escribe en la línea «habilita medir…» (`:151-160`). No se construye ningún comando de
  medida (`:161-163`). **La última re-corrida que cuenta**: `RECORRIDA-CONSTRUCCION-2.md:420` y su
  anexo `cuenta-por-mes.txt:13`: `habilita medir el conjunto de medida (2026-05) (ADR-0070): no
  (cobertura 15.7 % por debajo de 70.0 %; precision 13.9 % por debajo de 60.0 %)`. Es la más reciente
  que la publica con cifra propia; la repiten ADR-0070:124-128 y la citan `ACTIVAR-SESION-07.md:684`,
  `SESION-07-EXTRACCION.md:881` y `TRAZAS-ABLACION.md:973`.
- **ADR-0092**: §1 (`:26-45`) la fidelidad por operación y por criterios es la herramienta de
  construcción, la de criterios **sin umbral de paso**; §2 la cascada; §7 (`:180-201`) **F26 «deja
  de ser la condición necesaria para operar en vivo y queda como diagnóstico que se informa en el
  memorando»**, y sus condiciones previas (3,00/3,75 y los dos días) siguen siendo de cualquier
  métrica sobre reservados; F27 (DSR, N de pruebas) no se sustituye y F35 depende de ella; F35 es la
  decisión de Aleks y la puerta de §3 es condición necesaria, no la decisión; §9 (`:233-239`) las
  tolerancias quedan y la regla de A-16 (0.6 b).

---

## 0.6 Las condiciones previas que nombra la G

**(a) A-56 y 3,00/3,75.** `knowledge/spec/ambiguedades.yaml:1911-1950`: ABIERTA, clase medición,
no bloqueante, `resuelve_en: [F26]`, sin evidencia (fuentes documentales a ADR-0040). **Solo
declarada conocida, no medida**: «F26 lee la diferencia como conocida» (`:1926`; ADR-0073 §4,
`:62-68`; ADR-0040 «Impacto», `:124-129`); lo que la resolvería es «un material que traiga la caja»
y el libro de agosto con vídeo (NA:Q). **Cómo puntuaría F26 el objetivo: hoy no lo puntúa en ningún
caso.** El criterio por operación deja fuera TP y resultado (ADR-0043:34-40), y la fidelidad por
criterios no tiene la caja como pieza precisamente para no arrastrar A-56 (ADR-0092 §1, `:36-39`).
A-56 solo pesaría si el pre-registro añadiera el objetivo como pieza: con la diferencia «conocida»,
una pieza de objetivo sobre el material del trader daría por construcción una distancia de hasta
0,75 R entre lo que dice la regla y lo que mide el libro.

**(b) A-16.** Medida en R3.7 (`METODO-FIDELIDAD-RENTABILIDAD.md:858-909`, §1.3): 198 operaciones,
mediana M1 0 puntos, p90 0, 92,4 % dentro del rango de la M1, 8 sin ticks. Regla de ADR-0092 §9
(mediana > 3 puntos o proporción < 50 %): veredicto literal «**no se dispara**. No nace ninguna
línea de Technical Debt por ella, y la tolerancia no cambia» (`:882-884`). A-16 sigue ABIERTA,
`resuelve_en: [F26]` (`ambiguedades.yaml:313-331`): la medida no compara vela con vela ni la ruptura
por una milésima (`:889-893`).

**(c) El material sin vídeo.** El bloque `material_sin_video` (`criterio_fidelidad.yaml:55-65`) solo
cubre construcción (enero, abril salvo el 29, agosto; julio provisional con vídeo). Para lo
reservado, sin abrir nada: **mayo, septiembre y marzo llegaron como xlsx más capturas, ninguno
grabado en vídeo** (`ACTIVAR-SESION-05.md:298`: «Mayo 2026 | No»; ADR-0034:38 para septiembre;
`REGISTRO-MARZO.md` §1 para marzo); diciembre de 2025, sin vídeo (NA:I). Por S-14 (`ev-v15-011912-0ae32588`,
`ev-v16-003421-b824b770`), en los backtests sin vídeo el trader se saltaba las sesiones que iban a
acabar en break even: **todo el material reservado que existe tiene ese sesgo**, y la cobertura que
F26 midiera sobre él lo arrastra. Octubre y noviembre traen un vídeo de mapeo, no un backtest.

**(d) Lo que MASTER_PLAN §H pide además** (`MASTER_PLAN.md:229`): «`PREREGISTRO.md` con umbrales de
fidelidad, kappa, paridad y DSR, commiteado antes de abrir cualquier holdout; los informes citan su
hash | F26, F27, F32, F35». Ningún ADR fija ni retira ninguno de los tres: kappa sin cifra en ningún
ADR (búsqueda en `docs/adr/`; `AUDITORIA-2026-09-13-ultracode.md:1598` y `:1622` lo pedían «con su
N»); DSR, solo nombrado en ADR-0092 §7 (`:193-194`) para F27; paridad, sin umbral en ningún ADR (la
fila de F32, `MASTER_PLAN.md:134`, dice «> 95 % operaciones» y la de F30, `:132`, «100 % decisiones
iguales», como criterio de la fila, no pre-registrado). Kappa mide la consistencia del trader entre
rondas (sesión 2, `MASTER_PLAN.md:208`), no se ha celebrado ninguna ronda con etiquetas
(`PUERTA-POR-PREGUNTA.md:198`); la paridad (F30, F32) y el DSR (F27) no abren ningún holdout de
fidelidad. **De quién**: lo leo como de cada funcionalidad, pero la fila de §H dice «antes de abrir
cualquier holdout»: decisión 7.

**(e) Otras condiciones de 0.1.** El comando que mida F26 no existe (0.2 c y «Lo que el encargo no
preguntó»); el día quemado de `holdout-2` fuera de `retirados.yaml` y los días de junio sin material
(0.3); el sesgo del trader en directo sobre `fidelidad-1` (0.3); y `PUERTA-POR-PREGUNTA.md:216`, que
da `fidelidad-1` como primera autorización, frente a MASTER_PLAN:127 y `PREREGISTRO.md:15`, que dan
`holdout-1` (decisión 1).

---

## 0.7 La rentabilidad: lo que ADR-0092 §13 manda llevar a PREREGISTRO.md

ADR-0092 §13 (`:323-326`). **La rentabilidad no lee reservados ni material del trader** (§7,
`:191-192`; se mide sobre junio a noviembre de 2025): no pasa por la puerta y su pre-registro no
protege ningún holdout; protege contra ajustar la spec a la cifra (§6).

| Pieza | Dónde vive ya | ¿Se fija hoy? |
|---|---|---|
| Métrica y cálculo (§3): R neto por operación llenada, comisión del perfil y swaps entre riesgo al colocar; criterios a) a f); «insuficiente» si no a); remuestreo por días con su forma (PARADA 2, punto 2) | ADR-0092:66-97; funciones puras en `cases/criterio_fidelidad.py` | Sí: se copia |
| Umbrales | `criterio_fidelidad.yaml:66-80` (`n_minimo`, `esperanza_minima_r`, `percentil_remuestreo`, `replicas_remuestreo`, `semilla_remuestreo`, `perdida_diaria_max`, `perdida_total_max`) | Sí: se copian |
| Meses, extensión y por qué | yaml `:84-85`; ADR-0092 §5 `:117-158` | Sí |
| Fase | yaml `:68` (`fondeada`); §5 | Sí |
| Deslizamiento (§4) | yaml `:82-83` (`pendiente_F17`, percentil 90); ADR-0092:99-115; «la puerta no puede dar "pasa" antes de F17» | Sí, la regla; la cifra la da F17 |
| Qué se hace si no pasa | §5 `:155-158`, §6; `vistos_rentabilidad: []` (yaml `:86`) | Sí |
| Hash de la spec sellada y sha de `src/` | §5 `:142-144`: «el hash de `strategy_spec.yaml`, `parametros.yaml`, el perfil de `knowledge/cuentas/` y `knowledge/simulador/llenado.yaml`, y el sha de `src/`, en `PREREGISTRO.md`, que rellena G» | **No hoy** (abajo) |

**El hash de la spec.** No existe ningún comando ni función que calcule el conjunto de §5. Lo que
existe: `spec/manifiesto.hash_de` (`src/botsito/spec/manifiesto.py:168-172`) y `botsito spec
manifest` (`cli.py:869`, `:3465`), un hash CANÓNICO (estructura re-serializada, no bytes) sobre
`parametros.yaml`, `strategy_spec.yaml` y `glossary.yaml` (`knowledge/spec/spec_manifest.yaml:14-17`,
`spec_version` 19.0.5): incluye el glosario, que §5 no nombra, y **no incluye ni el perfil ni
`llenado.yaml`**. §5 no dice si el hash es de bytes o canónico, ni cómo se compone el de cuatro
ficheros, ni si el sha de `src/` es el de un árbol (`git rev-parse HEAD:src`) o el de un commit.
**Un hash escrito hoy caduca** con la activación de la 7b (cambia `knowledge/spec/`, NA:F paso 2) y
con cada rama de construcción hasta que la corrida dé «habilita medir: sí» (§5 `:154`). Y escribirlo
más tarde en `PREREGISTRO.md` cambia su blob (0.2 b): cualquier autorización de holdout dada antes
caduca con él. De ahí la decisión 5.

**Si el pivote de la sesión 7 pasara a un bot de alta precisión** (solo con lo escrito; la lectura
no está hecha, ADR-0093 §6): seguirían valiendo la puerta y su mecanismo, las particiones y sus
recuentos, las exposiciones, los retirados, la regla «medir una vez», la rentabilidad de ADR-0092
entera (no depende de cómo se construya el bot: mide R neto del bot sobre meses no vistos), y la
unidad «operación» si el bot sigue colocando las mismas órdenes. Habría que rehacer: la métrica de
F26 en lo que la ate a reproducir al trader -con un bot que opera menos, la **cobertura** de
ADR-0043 deja de medir lo que se quiere y la **precisión** pasa a ser la cifra que importa-, el
umbral de construcción de ADR-0070 (exige las dos a la vez), y el reparto de pesos entre fidelidad
y rentabilidad que fija ADR-0092 §1 y §7. Eso no se precisa aquí: el pivote no es de esta rama.

---

## 0.8 Los textos que el segundo tiempo tendrá que tocar

**El borrador de la NOTA** (`METODO-FIDELIDAD-RENTABILIDAD.md:1066-1074`), tal cual:

> **NOTA de ADR-0092 (2026-11-07, `trabajo/metodo-fidelidad-rentabilidad`; no rellena nada: este
> fichero sigue SIN RELLENAR).** Desde ADR-0092 la condicion necesaria para operar en vivo es la
> RENTABILIDAD pre-registrada (ADR-0092 §3), medida una vez sobre meses que el bot no ha visto
> (junio a noviembre de 2025, con su extension, §5); F26 queda como diagnostico. Para la
> rentabilidad, este fichero tendra que llevar (ADR-0092 §13): la metrica y su calculo (el R neto
> por operacion, §3); los umbrales (`criterio_fidelidad.yaml`, bloque `rentabilidad`); los meses, la
> extension y por que esos, y la fase (§5); el hash de la spec sellada y el sha de `src/` (§5); el
> tratamiento del deslizamiento, pendiente de F17 (§4); y que se hace si no pasa
> (`vistos_rentabilidad`, §5). La ampliacion de «Que tiene que llevar» es de G.

Lo que respondió el consultor (`:1269`), tal cual: «0. PREREGISTRO.md: (a). No se toca en esta rama
y test_puerta_holdout no se afloja. Lo que tendrá que llevar ya está en ADR-0092 §13 y en la NOTA de
MASTER_PLAN; tu texto de la NOTA se queda en el informe como borrador para G. Línea para el cierre,
en G de la Next Action: «G rellena PREREGISTRO.md con lo de ADR-0092 §13 (borrador de la NOTA en
METODO-FIDELIDAD-RENTABILIDAD.md, PARADA 2), y en el mismo commit cambia test_puerta_holdout, que ata
ese fichero a HEAD (_commiteado_y_sin_cambios)». Porqué: una guardia del holdout no se afloja para
meter una nota; G tiene que tocar ese test de todos modos.» Ojo: el borrador lleva la cadena «SIN
RELLENAR» en su primera línea; copiado tal cual a un fichero ya relleno, la puerta lo volvería a
dar por vacío (`holdout.py:159`).

**`PREREGISTRO.md`, «Que tiene que llevar» (`:15-24`)** y **«Lo que hay que saber al rellenarlo»
(`:26-33`)**, con lo viejo marcado:

| Línea | Texto | ¿Viejo? |
|---|---|---|
| `:1` | «# PREREGISTRO de umbrales — VACIO: NO SE HA PRE-REGISTRADO NADA» | cambia al rellenar |
| `:3` | «**Estado: SIN RELLENAR. …**» | la marca |
| `:15` | «## Que tiene que llevar, antes de abrir `holdout-1` (F26)» | viejo: la primera apertura puede ser otra partición (`PUERTA-POR-PREGUNTA.md:216`), y desde ADR-0092 el fichero lleva también la rentabilidad, que no abre nada |
| `:17-18` | 1. la métrica exacta «… stop y objetivo con que tolerancia» | en parte: el objetivo no se puntúa (ADR-0043:34-40; 0.6 a) |
| `:19` | 2. el umbral «y que pasa si no se alcanza» | vigente, pero F26 es diagnóstico (ADR-0092 §7): decisión 0 |
| `:20-21` | 3. la partición; 4. quién autoriza | vigentes (quien autoriza: Aleks, ADR-0021 §3; ADR-0072:20 fija los papeles) |
| `:22-23` | 5. las exposiciones «Hoy hay una: la del 2026-09-11» | **viejo**: hoy de 15 a 19 filas por partición de `holdout-*` y 4 de `fidelidad-1` (0.3) |
| `:24` | 6. si falla, `holdout-2` | vigente según ADR-0021 §6, pero `holdout-2` tiene 3 días de mayo medibles (0.3) |
| `:28-29` | «Mayo es el unico material: 19 dias, 6 `dev` y 13 holdout (6/4/3). Junio quedo descartado» | **viejo**: hay septiembre (`fidelidad-1`), marzo recibido, diciembre de 2025, octubre y noviembre; y no dice que en las tres `holdout-*` hay también días de junio sin material |
| `:30-31` | «Trece de esos dias tienen su PnL diario expuesto … F26 lo cita» | vigente, incompleto (más exposiciones; retirados) |
| `:32-33` | «Esta pendiente pedirle al trader un mes que no haya tocado. Si llega antes de F26 …» | vigente: febrero sigue pendiente (heredado 6) |

**MASTER_PLAN.md**:
- §A, F26 (`:127`): «| F26 | `feature/F26-fidelity-validator` | Fidelidad contra el trader (holdout-1; umbrales pre-registrados en `PREREGISTRO.md`; cita la exposicion declarada, ADR-0021) | F10, F14, F24 | comparador; holdout; pre-registro | informe reproducible que cita PREREGISTRO.md |» — vieja en «holdout-1» y en que no dice que es diagnóstico (ADR-0092 §7).
- §A, F30 (`:132`): «| F30 | `feature/F30-differential-testing` | Harness Python ↔ MQL5 | F29, F26 | harness | 100 % decisiones iguales |» — la G pide tocarla «con la rentabilidad» (`PROJECT_STATE.md:34`): depende de F26, y desde ADR-0092 lo que precede a F29-F30 es la rentabilidad (Regla viva, `PROJECT_STATE.md:169`).
- §H, el pre-registro (`:229`): citada en 0.6 d.
- Además (auditor): el principio «Validacion de fidelidad (F26) antes de cualquier MQL5»
  (`MASTER_PLAN.md:45`), ya enmendado por las NOTAS de cabecera (`:11-26`).

**R5.1** (`docs/plan/HOJA-DE-RUTA.md:418-430`): citada en 0.1. Su «Hecho cuando» exige «la puerta
abre una sola partición», que es código en la puerta (0.2 c) y no entra en las rutas del segundo
tiempo que nombra el encargo; y `docs/plan/HOJA-DE-RUTA.md` tampoco está entre ellas (solo
`MASTER_PLAN.md`).

---

## El número del ADR del pre-registro

El último que existe es el **0094** (`ls docs/adr`). El **0095** está declarado inexistente en
**dos** bloques, no uno: `docs/encargos/trabajo-laminas-sesion-7b.md:11-13` y
`docs/validation/LAMINAS-7B.md:13-15` (informe cerrado). Leído en el código
(`src/botsito/validation/ids_citados.py:20-24`, `:55`, `:143-145`): «si el id declarado EXISTE,
falla (declaracion obsoleta)», con el mensaje «id declarado inexistente que SI existe»; lo corre
`knowledge validate` sobre `docs/**`, `CLAUDE.md` y `PROJECT_STATE.md` (`:66-71`). Crear el 0095
rompe los dos documentos hasta sacar los dos bloques. Precedente: el ADR-0087 nunca se creó, sigue
declarado en el encargo e informe de `trabajo/activar-sesion-05-motor` y la numeración siguió en el
0088 (`PROJECT_STATE.md:96`). **Le toca el ADR-0096** si se sigue el precedente; el ADR-0095 exige
sacarlo de los dos bloques, uno de ellos en un informe cerrado. Nada creado. Este informe declara
los dos (y el 0087) en su propio bloque `ids-inexistentes`: la rama que cree el ADR-0096 lo saca de
aquí en el mismo commit.

---

## El encargo frente al repo (auditor)

El subagente `auditor-encargo` contrastó 32 afirmaciones: 22 correctas, 0 incorrectas, 10 con
matiz, y 7 herencias que el encargo no recoge. Las que cambian lo que se pide:

1. **Los umbrales de fidelidad «ya pre-registrados»** (OBJETIVO): las cifras 0,70 y 0,60 están en
   el yaml, pero son el umbral de DESARROLLO sobre los días `dev` de mayo y el de construcción;
   ADR-0043:55-56 y `criterio_fidelidad.yaml:10` dicen que no son el PREREGISTRO del holdout, y
   ADR-0092 §7 dejó F26 como diagnóstico. **Ningún ADR fija hoy un umbral de F26 sobre lo
   reservado**, y `PREREGISTRO.md:19` lo pide «con su numero». El segundo tiempo no lo puede
   «copiar»: decisión 0.
2. **ADR-0070 punto 4** gobierna el umbral de construcción; el de medida lo gobierna la cláusula
   «Cambios» de ADR-0043 (`:59-61`) con su NOTA.
3. **El 0095 está declarado en dos documentos**, no en uno (arriba).
4. **«Una pregunta abre N particiones»** es «bloqueante antes de la primera autorización» y «rama
   propia» (`PUERTA-POR-PREGUNTA.md:171-174`, anterior al corte del 2026-10-01 de 0.1), y R5.1 lo
   pone en su «Hecho cuando»; las rutas del segundo tiempo no incluyen `src/botsito/cases/`.
5. **La Next Action con `fidelidad-1`**: 4 retirados, no 3 (0.3).
6. **«No busques dentro de anexos/: hay ficheros con líneas ocultas»**: `.claude/hooks/ficheros_con_ocultos.txt`
   no lista ninguno de `anexos/`; los cuatro de `docs/validation/` son `*-SALIDA.txt` del primer
   nivel. La prohibición es prudente y la cumplí (salvo el anexo de construcción que manda 0.4).
7. **El orden**: R5.1 «Depende de: la decisión del consultor sobre cuántos días» (`HOJA-DE-RUTA.md:428`),
   y la F de la Next Action pone delante grabar y activar la 7b; el encargo no dice por qué G se
   adelanta (la Next Action deja el orden al consultor, `PROJECT_STATE.md:23`).
8. **Las rutas del segundo tiempo** nombran `MASTER_PLAN.md` pero no `docs/plan/HOJA-DE-RUTA.md`,
   y el cierre actualiza R5.1.

Los demás matices (el tag en origin, que el auditor no pudo ver sin red y yo sí; el tamaño de
`PROJECT_STATE.md` en la rama, 24.480 tras la apertura; «## Preguntas» que el código no exige; los
papeles de ADR-0072) están recogidos en sus puntos.

---

## Lo que el encargo no preguntó y hace falta

1. **No existe el camino que mide F26 sobre una partición.** La puerta protege hoy un solo comando
   (`kit kappa --incluir-holdout`). El arnés solo lee días `dev` y lanza si un caso está oculto
   (`engine/arnes.py:139-162`), y niega todo mes de medida (ADR-0048 §7); la ingesta descarta los
   días reservados «sin escribirse en ningun sitio» (`cases/ingesta.py:8-18`). Medir F26 exige
   ingerir el detalle por operación de los días de una partición -eso ES abrirla (ADR-0021 §1)- por
   un camino guardado que llame a `abrir` y gaste la pregunta antes de leer, y que no deje ese
   detalle commiteado en `knowledge/cases/<camino>/` sin lector guardado (Technical Debt,
   `PROJECT_STATE.md:130`). Es rama propia con su ADR, como la de mayo (ADR-0070 punto 6), y es el
   sitio natural del arreglo de 0.2 c: un comando nuevo que nombre su partición no tiene el bucle de
   `kappa_entre_sesiones`.
2. **El día quemado de `holdout-2` debería estar en `retirados.yaml`** (ADR-0041 es posterior a la
   obligación 4 de HOLDOUT-EXPOSICIONES) o el pre-registro tiene que excluirlo por escrito; hoy
   `casos_medidos` lo cuenta.
3. **Los días de junio de `holdout-1/2/3` no tienen material**: el pre-registro tiene que decir si
   el conjunto medido es «los días de la partición con material del trader» y qué pasa con los de
   junio (fuera, y no `no_trade`, que está sin decidir: `PROJECT_STATE.md:126`).
4. **El fallback de `leer_fichero`** (`holdout.py:328-331`) juzga una carpeta desconocida bajo
   `holdout-1`; entra con su primer llamante de producción (`PROJECT_STATE.md:134`).
5. **El libro de septiembre no está en `libros.yaml`**: no se puede leer, ni siquiera abierto por la
   puerta, sin su declaración (ADR-0039).
6. **El motivo de marzo en `meses_reservados.yaml:36-41`** dice «hasta que A-42 este resuelta», y
   lo está (ADR-0069); el fichero es solo-añadir y no se corrige: lo vigente lo dice `CLAUDE.md`.
7. **Quién autoriza y quién decide**: el encargo dice «decido yo» (el consultor); la apertura la
   autoriza Aleks (ADR-0021 §3; ADR-0072:20), y el pre-registro tiene que nombrarlo así.

## Lo que no me convence

1. **Que G sea un solo fichero para dos cosas que no se parecen.** La rentabilidad no abre ningún
   holdout y tiene todas sus cifras fijadas; F26 sobre lo reservado no tiene umbral, ni partición
   decidida, ni comando, y ya no es condición necesaria de nada. Con un solo `PREREGISTRO.md`, quitar
   la marca para escribir la rentabilidad deja a la puerta con dos barreras (autorización y pregunta
   `ABIERTA`) aunque nada de F26 esté decidido; y escribir después el hash de la spec o la parte de
   F26 invalida cualquier autorización ya dada (0.2 b). Se puede vivir con ello (sin preguntas
   `ABIERTA` ninguna autorización vale), pero hay que decidirlo sabiendo que es así.
2. **Que F26 tenga potencia para algo.** Con lo escrito: `holdout-1` tiene 6 días de mayo con
   material, `holdout-2` 3, `holdout-3` 3 o 2, y `fidelidad-1` 6 días medibles de un mes no ciego en
   el que «F26 excluye en bloque los días sin operaciones»; todo sin vídeo (S-14). A la densidad de
   construcción (mediana 2 operaciones por día, 0.4), cualquiera de esas particiones da unas pocas
   decenas de operaciones como mucho. `cases/fidelidad.py:18-24` ya lo dice: una cifra descriptiva
   con su intervalo, no una medida con potencia.
3. **Que el sesgo del material sin vídeo afecte por igual a construcción y a medida.** Todo lo
   reservado es sin vídeo; julio, con vídeo de forma provisional, tiene el doble de operaciones por día. Una
   cobertura medida sobre un libro que omite sesiones no es la del trader.
4. **El conteo de exposiciones** (15, 16, 19 y 4 filas) no dice que ninguna queme; lo dice cada
   fila, y el pre-registro las tiene que copiar (`PREREGISTRO.md:22-23`). Copiarlas sin abrir su
   contenido en el terminal no es posible: la fila del 2026-09-11 escribe el PnL diario de mayo.
5. **El hash de la spec en G**: ADR-0092 §5 lo pone en «la spec sellada en PREREGISTRO, que rellena
   G», pero la spec no está sellada hoy y no lo estará hasta que la construcción llegue al umbral;
   G no puede escribir hoy un hash que valga.

## Lo que no pude medir

- Cuántos días medibles de cada partición son de mayo, de junio o de septiembre: exige leer el mes
  de la clave de la asignación, que el encargo no permite (decisión 2).
- De qué mes es el día retirado de `holdout-3` el 2026-10-14.
- Si las exposiciones de cada fila afectan a días concretos: el encargo pide solo su número.

## Exposiciones

Declaradas en `docs/validation/HOLDOUT-EXPOSICIONES.md`, fila del 2026-11-19 de esta rama, escrita
antes del primer `make check` y de la primera lectura de 0.2, y ampliada en el commit de la fase 0
con lo leído de más ese mismo día (abajo). Ninguna quema:
- recuentos de días de la asignación por partición (ninguna clave en el terminal);
- los `make check` del día (el M1 de marzo, como siempre);
- **escrito tarde, el mismo día**: al mirar la forma de la tabla de HOLDOUT-EXPOSICIONES y la
  obligación 4, el terminal enseñó la fila del 2026-09-11 (el calendario de PnL de mayo, ya
  declarado ese día), la fecha del día quemado de `holdout-2` (que escriben
  `HOLDOUT-EXPOSICIONES.md:177` desde la fila de T3, y `tests/unit/test_puerta_holdout.py:98` en `main`), y al leer ADR-0021 las
  cuatro cifras de PnL de su línea 48 (ya declaradas); y el subagente auditor leyó la cabecera de
  `retirados.yaml` y su recuento.

## Lo que necesito que decidas

0. **El umbral de F26 sobre lo reservado, que no existe.** Opciones: (a) el ADR del pre-registro
   adopta para F26 las cifras de ADR-0043 (las mismas, sin cifra nueva) y dice que F26 es diagnóstico
   (ADR-0092 §7): un «no llega» no bloquea nada, se informa en el memorando; (b) F26 sin umbral:
   cifra descriptiva con su intervalo, y el ADR del pre-registro enmienda ADR-0021 §3 («contra que
   umbral») para el diagnóstico; (c) un umbral propio de F26, que fijas tú en el ADR. Recomiendo
   (a): cumple ADR-0021 §3 sin cifra nueva y no contradice §7. Coste de (b): enmendar ADR-0021.
   Coste de (c): una cifra nueva elegida con las corridas de construcción a la vista.
1. **Sobre qué partición se mide F26 primero.** Opciones: (a) `holdout-1` (ADR-0021 §6,
   MASTER_PLAN:127): mayo, ciego, 6 días con material; (b) `fidelidad-1` (`PUERTA-POR-PREGUNTA.md:216`):
   septiembre, no ciego, 6 medibles, sesgo en directo del trader sobre sus velas; (c) esperar a
   marzo (`fidelidad-2`/`-3`, entra por R5.3) o a febrero (heredado 6). Recomiendo (a): es el único
   reservado ciego y el que ADR-0021 guarda para esto. Coste de (b): un mes visto y con una
   exposición en directo. Coste de (c): F26 espera a R5.3 o a una rama de febrero.
2. **Cuántos días hacen falta, y cómo se cuentan.** Opciones: (a) los días de la partición CON
   material del trader (mayo), excluyendo por escrito los de junio y el quemado de `holdout-2`, y me
   autorizas a contar los medibles por mes de la clave sin imprimirla, para dártelos; (b) tomar los
   recuentos de `PREREGISTRO.md:28` (6/4/3) y la obligación 4 tal cual, sin medir; (c) juntar
   particiones en una sola medida. Recomiendo (a): el número que decide es «días con material»,
   y hoy no está medido. Coste de (b): no ve el retirado de `holdout-3`. Coste de (c): gasta dos
   oportunidades a la vez (ADR-0021 §6).
3. **Pedir otro mes al trader.** Opciones: (a) pedírselo ya, con vídeo (por S-14); (b) contar con
   marzo y febrero; (c) no pedirlo. Recomiendo (a): todo lo reservado es sin vídeo. Coste de (b):
   marzo tampoco es ciego para el sesgo de S-14 ni tiene vídeo.
4. **«Una pregunta abre N particiones».** Opciones: (a) la rama que construya el comando de medida
   de F26 lo nace abriendo una sola partición, y el arreglo de `kappa_entre_sesiones` es una rama
   corta aparte antes de cualquier autorización de kappa; (b) el segundo tiempo de esta rama hace el
   arreglo (amplía el contrato a `src/botsito/cases/` y `tests/`); (c) nada hasta la primera
   autorización. Recomiendo (a): hoy el bucle solo existe en kappa, y no hay etiquetas. Coste de
   (b): una rama de documentos se convierte en rama de código de la puerta. Coste de (c): R5.1 no
   puede darse por hecha («abre una sola partición»).
5. **Qué entra en PREREGISTRO.md en el segundo tiempo.** Opciones: (a) la rentabilidad entera menos
   el hash de la spec y el sha de `src/`, que se escriben en la rama de la medida antes de correr (con
   el procedimiento fijado ahora: qué ficheros, bytes o canónico, árbol o commit); la parte de F26
   con lo que decidas aquí; las preguntas sin ninguna `ABIERTA` hasta la rama de medida; marca fuera;
   (b) lo mismo, pero la marca se queda hasta que F26 tenga comando; (c) dos ficheros
   (`PREREGISTRO.md` para el holdout y otro para la rentabilidad), enmendando ADR-0092 §13.
   Recomiendo (a): la rentabilidad queda fijada ya y la puerta sigue cerrada por las preguntas.
   Coste de (b): cada edición siguiente vuelve a toparse con `test_puerta_holdout`. Coste de (c): un
   ADR que enmienda ADR-0092.
6. **Qué se hace si F26 no llega.** Opciones: (a) lo de ADR-0021 §6: se corrige y se mide en
   `holdout-2`; (b) con F26 diagnóstico, se informa y no se repite; (c) se repite solo con un mes
   nuevo. Recomiendo (b) si en 0 eliges (a) o (b): un diagnóstico no se re-mide, y `holdout-2` tiene
   3 días de mayo. Coste de (a): gasta `holdout-2` en una cifra que ya no decide nada.
7. **Kappa, paridad y DSR de MASTER_PLAN §H.** Opciones: (a) cada uno a su funcionalidad (kappa a
   la sesión que etiquete, paridad a F30/F32, DSR a F27), y la fila de §H lo dice; (b) los fija el
   segundo tiempo. Recomiendo (a): ninguno abre un holdout de fidelidad y no hay medida que los
   sostenga. Coste de (b): tres cifras nuevas sin medida.
8. **El número del ADR del pre-registro.** Opciones: (a) el 0096, saltando el 0095 como se saltó el
   0087; (b) el 0095, sacándolo de los dos bloques (uno en un informe cerrado). Recomiendo (a):
   no toca un informe cerrado. Coste de (b): editar `LAMINAS-7B.md`, cerrado en `main`.
9. **Las rutas del segundo tiempo.** Además de las que nombra el encargo: `docs/plan/HOJA-DE-RUTA.md`
   (R5.1) y, si en 2 eliges retirar el quemado, `knowledge/cases/retirados.yaml` (con `Fuente:`).
   Opciones: (a) entran; (b) R5.1 se toca en el cierre. Recomiendo (a).

## Estado de la fase 0

`PROJECT_STATE.md`: 24.505 bytes (`wc -c`), por debajo de 25.000. Sin revisor en este primer tiempo,
como manda el encargo (lo lleva el segundo, sobre la rama entera); el auditor sí se lanzó.

EN CURSO: el segundo tiempo, con la respuesta del consultor a la PARADA (abajo, copiada tal cual).

## Respuesta del consultor a la PARADA (2026-11-19)

Copiada tal cual:

> Modelo: Opus · Esfuerzo: alto
>
> Respuesta del consultor a la PARADA de la fase 0 de trabajo/preregistro (2026-11-19). Cópiala tal cual al final de docs/encargos/trabajo-preregistro.md y de docs/validation/PREREGISTRO-INVENTARIO.md, con la fecha, en un commit propio, y aplícala punto por punto (skill fase-cero). Con ella empieza el SEGUNDO TIEMPO de la rama. Esta respuesta nombra ADR-0096: al copiarla al encargo, añade allí un bloque ids-inexistentes que lo declare (la declaración vale por documento), y el commit que cree el ADR lo saca de los dos bloques, el del encargo y el del informe.
>
> Antes de las decisiones, una corrección mía: el encargo decía que 0,70 y 0,60 eran umbrales ya pre-registrados para F26. No lo son: ADR-0043 los da como umbral de DESARROLLO sobre los días dev de mayo y dice que no es el pre-registro del holdout. Tu lectura es la buena y va a la fila de errores del consultor.
>
> MIS DECISIONES
>
> 0. El umbral de F26: (a), sin ninguna cifra nueva. F26 es diagnóstico (ADR-0092 §7): no bloquea nada y se informa en el memorando. Su referencia son las cifras de ADR-0043, cobertura ≥ 0,70 y precisión ≥ 0,60, con su misma unidad, emparejamiento y tolerancias. Y vale lo que el repo ya tiene escrito sobre su potencia (ADR-0036 §8; cases/fidelidad.py): por debajo de 36 unidades efectivas independientes lo que sale es una cifra descriptiva con su intervalo, y nadie la cita como si midiera. PREREGISTRO.md lo dice así: el informe de F26 da N del trader, N del bot en días con operaciones del trader, las dos cifras, su intervalo y cuántas unidades efectivas hay; solo con 36 o más se escribe «llega» o «no llega» contra la referencia; con menos, «descriptiva». Cómo se cuentan las unidades efectivas sobre operaciones y qué intervalo se usa lo fija, leyendo AUDITORIA-2026-09-13-ultracode.md §6.1 y antes de medir nada, el ADR de la rama que construya el comando de medida; aquí no se inventa. La cascada por criterios de ADR-0092 §2 se informa al lado, sin umbral. El objetivo, el resultado y la gestión siguen fuera (ADR-0043), así que A-56 no puntúa. A-16 sigue ABIERTA con la regla de ADR-0092 §9, que con la medida de hoy no se dispara.
>
> 1. Sobre qué se mide F26: (c), esperar al mes limpio. Con lo que mediste, holdout-1 tiene unos 6 días de mayo con material, de un libro sin vídeo: a las densidades de 0.4 (de 1,67 a 5,15 operaciones por día según el mes) son entre unas 10 y unas 30 operaciones, muy por debajo de cualquier potencia, y abrirla sería gastar la única partición ciega en una cifra que ya sabemos descriptiva. ADR-0021 §7 ya decía que un mes no tocado es «la única forma de tener una partición limpia de verdad», y el propio PREREGISTRO.md de hoy dice que si llega antes de F26 se mide sobre él. Así que: F26 se mide sobre febrero de 2026 cuando el trader lo entregue grabado en vídeo y con voz (S-14), que entra reservado entero por su propia rama, con su ADR y su partición. holdout-1 sigue intacta y reservada para la nota de F26, como dice ADR-0021 §6, y NO se abre mientras el mes limpio esté pendiente; si algún día se decide abrirla sin él, hace falta un ADR que lo diga. ADR-0021 no se enmienda: nada de esto lo contradice.
>    Cuándo: no antes de que mayo dev esté medido (R5.2; es el orden de la hoja de ruta, R5.5, no una regla de un ADR, y se dice así), una sola vez, con la spec de esa corrida y una cuenta para el mes (la misma condición que ADR-0092 §8 pone a mayo, que ADR-0096 extiende a este caso diciéndolo).
>    Lo que cambia respecto de PUERTA-POR-PREGUNTA.md, que preveía fidelidad-1 como primera autorización: fidelidad-1 no es ciega y no se usa para F26; queda sin uso asignado. El informe cerrado no se toca: lo dice ADR-0096.
>
> 2. Cuántos días hacen falta, y cómo se cuentan. Hacen falta los que den 36 unidades efectivas: en la práctica, un mes entero con vídeo. Se escribe así, con la tabla de 0.4 como fuente y sin prometer un número de días.
>    El conjunto medido, cuando exista, son los días de la partición que caen dentro de un tramo de cobertura_material (el criterio es el tramo, no el mes: junio figura en el fichero con cero tramos); los demás quedan fuera por escrito, y no como días sin operación. Los dos días del universo de la sesión 1 que no están en ninguna partición no entran en ningún conjunto medido, y toda cifra dice sobre qué conjunto se da (ADR-0035).
>    Te autorizo a contar, por partición, los días totales, los retirados, los medibles y, de estos, cuántos caen dentro de un tramo de cobertura_material, con un guion commiteado en anexos/PREREGISTRO-INVENTARIO/ que imprima solo recuentos y nunca una clave, con su fila de HOLDOUT-EXPOSICIONES escrita antes de lanzarlo. Si la guardia lo niega, no la rodees: PREREGISTRO.md lleva entonces los recuentos de 0.3 y la frase «por tramo, sin medir», y lo dices.
>    El día quemado de holdout-2 NO entra ahora en retirados.yaml: pide la huella de su id y cambia un test, y holdout-2 no tiene uso asignado. Queda excluido por escrito en PREREGISTRO.md (citando la obligación 4 de HOLDOUT-EXPOSICIONES por fichero y línea, sin su fecha) y como línea de Technical Debt con dueño: la rama que dé uso a holdout-2 lo retira antes.
>
> 3. Otro mes al trader: (a). Febrero de 2026, el que meses_reservados.yaml tiene reservado entero como el mes limpio pedido; con vídeo y con voz. El mensaje lo redacto yo para Aleks cuando esta rama esté cerrada; la rama solo lo deja escrito en PREREGISTRO.md y en la G nueva.
>
> 4. «Una pregunta abre N particiones»: (a). La rama que construya el comando de medida de F26 lo hace nacer abriendo una sola partición, y el arreglo de kappa_entre_sesiones es una rama corta aparte, antes de cualquier autorización de kappa. Esta rama no toca src/. Consecuencia que acepto y que se escribe: R5.1 no queda «hecha» con esta rama; queda con el pre-registro relleno y lo de la puerta pendiente con dueño.
>
> 5. Qué entra en PREREGISTRO.md: (a). La marca sale. Entran: la rentabilidad entera, copiada de ADR-0092 y de criterio_fidelidad.yaml sin cambiar una cifra; la parte de F26 con las decisiones 0 a 3 y 6, y con sus límites conocidos dichos (la potencia; el sesgo de los libros sin vídeo, S-14); quién autoriza (Aleks, ADR-0021 §3; el consultor decide el contenido y la sesión ejecuta); las exposiciones POR REFERENCIA (fichero, fecha de cada fila y el recuento por partición del anexo), sin copiar el contenido de ninguna fila; y NINGUNA línea de pregunta, tampoco como ejemplo, porque la puerta la leería como viva: la primera la añade, ABIERTA y con su partición escrita, la rama del comando de medida.
>    El hash de la spec no se escribe ahora. Se fija el procedimiento: en la rama de la medida de rentabilidad, antes de correr y antes de que exista ninguna autorización de holdout, se escriben en PREREGISTRO.md el sha del commit desde el que se corre y, en ese commit (git rev-parse <commit>:<ruta>), el id de blob de knowledge/spec/strategy_spec.yaml, de knowledge/spec/parametros.yaml, de knowledge/cuentas/ftmo-2step-swing-100k.yaml y de knowledge/simulador/llenado.yaml, que son los cuatro de ADR-0092 §5, más el id del árbol de knowledge/cuentas/ (cubre también el calendario de cierres, que §5 no nombra y la corrida lee) y el del árbol de src/. Son bytes commiteados, no el hash canónico de spec manifest, y no hace falta código nuevo. Verifica las rutas y escribe las exactas.
>    El fichero conserva «Para qué sirve» y pierde lo que ha quedado viejo (mayo como único material, la lista de lo que tenía que llevar). La cadena de la marca no puede quedar en ninguna parte del fichero, tampoco en una frase que cuente que la tuvo.
>
> 6. Si F26 no llega: (b). Un diagnóstico se informa y no se repite. holdout-2 y holdout-3 siguen cerradas; el «si hace falta corregir y volver a medir» de ADR-0021 §6 es condicional y aquí no hace falta, así que no se enmienda.
>
> 7. Kappa, paridad y DSR: (a). Cada uno se pre-registra en la rama de su funcionalidad (kappa, la sesión que etiquete; paridad, F30 y F32; DSR, F27), antes de su primera medida.
>
> 8. El ADR del pre-registro: (a), ADR-0096.
>
> 9. Las rutas: (a), con dos correcciones. En el contrato, en un commit propio antes de tocar nada, entran en rutas_permitidas y SALEN de rutas_protegidas (lo protegido manda): docs/validation/PREREGISTRO.md, tests/unit/test_puerta_holdout.py, docs/plan/MASTER_PLAN.md, docs/adr/0096-*.md, docs/adr/README.md y docs/adr/0092-*.md (solo recuadros). Lo demás de tests/, de knowledge/, de docs/adr/ y de docs/plan/ sigue protegido. docs/plan/HOJA-DE-RUTA.md NO se toca en la rama: va en el commit del cierre, como mandan entregar-rama y RITUAL.md; aquí solo se prepara su texto.
>
> SOBRE LO QUE EL ENCARGO NO PREGUNTÓ
> 1 (no existe el comando que mida F26), 4 (el fallback de leer_fichero) y 5 (el libro de septiembre sin entrada en libros.yaml): líneas para la orden de cierre, con dueño (la rama del comando de medida las dos primeras; la rama que vaya a leer septiembre, la tercera). 2 y 3: decisión 2. 6: nada; lo vigente lo dice CLAUDE.md. 7: tienes razón, y PREREGISTRO.md lo escribe como en la decisión 5.
>
> SOBRE LO QUE NO TE CONVENCE
> 1. Un solo fichero para dos cosas: se queda así, sabiéndolo; la puerta sigue cerrada porque no hay ninguna pregunta ni ninguna autorización, y el orden de la decisión 5 evita que el hash invalide una autorización. 2 y 3 (la potencia y el sesgo del material sin vídeo): son el porqué de las decisiones 0, 1 y 3. 4: decisión 5, por referencia. 5: decisión 5.
>
> EL SEGUNDO TIEMPO, EN ESTE ORDEN
> T1. Esta respuesta, copiada, en su commit (con el bloque ids-inexistentes del encargo).
> T2. El contrato de la decisión 9, en su commit.
> T3. El recuento de la decisión 2, con su fila de HOLDOUT antes.
> T4. ADR-0096, «El pre-registro: la rentabilidad, fijada; F26, diagnóstico sobre el mes limpio», con las decisiones 0 a 8, sus alternativas descartadas (tus opciones no elegidas, con su coste; entre ellas, medir F26 sobre holdout-1 ya) y, por ADR-0070 punto 4, lo visto por el consultor antes de decidir: la última re-corrida que cuenta (15,7 % y 13,9 %), julio en la línea base y tras las dos activaciones de la 7a (14 y 39; 14 y 24; 11 y 19), la tabla de densidad de 0.4 y los recuentos de 0.3. Con él, los recuadros de ADR-0092 (§5 y §13: G fija el procedimiento del hash y la rama de la medida lo escribe), la fila del índice y la salida de ADR-0096 de los dos bloques ids-inexistentes.
> T5. En UN commit: PREREGISTRO.md relleno y el test que sustituye a test_con_el_preregistro_de_hoy_la_puerta_se_niega_y_nombra_adr_0021, con el docstring del fichero de tests puesto al día. El sustituto, para cada partición reservada: la puerta se niega con «ADR-0021 §3» y nombra AUTORIZACION-<partición>.md; no existe ningún docs/validation/AUTORIZACION-*.md en el repo real; el fichero real no lleva la marca; y el fichero real no tiene hoy ninguna línea de pregunta (la rama que añada la primera cambia esta afirmación a la vista). Ninguna de las cuatro depende de si el fichero está estadiado o commiteado. Comprueba con comparar-con-main que el test nuevo ROMPE con el PREREGISTRO.md de main (por la marca) y pasa con el de la rama.
> T6. MASTER_PLAN.md: una NOTA de cabecera, junto a las que ya tiene y sin tocar ninguna fila, que diga que el pre-registro vive en PREREGISTRO.md con ADR-0096, que F26 es diagnóstico y se mide sobre el mes limpio, y que kappa, paridad y DSR se pre-registran cada uno en su rama (decisión 7).
> T7. El informe: PREREGISTRO-INVENTARIO.md gana «El segundo tiempo» con lo hecho punto por punto y, preparado para la orden de cierre sin aplicarlo: la G nueva de la Next Action, MÁS CORTA que la de hoy (qué quedó fijado, y lo que falta con su dueño: pedir febrero con vídeo, el comando de medida de F26 que abre una sola partición, el arreglo de kappa, el hash en la rama de la medida); el texto de R5.1 para la hoja de ruta; las líneas de Technical Debt de arriba (el comando, el fallback, el libro de septiembre, el día quemado de holdout-2, el comentario viejo de tests/unit/test_kit.py sobre el PREREGISTRO vacío); y la corrección de «fidelidad-1 tiene 3 días medidos menos» (son 4 retirados y 6 medibles). PROJECT_STATE.md tiene que quedar por debajo de 25.000 bytes con eso (hoy 24.505): di el tamaño que saldría y, si no cabe, qué recortarías.
>
> QUÉ NO CAMBIA
> - Ningún fichero de src/ ni de knowledge/. Ninguna cifra de criterio_fidelidad.yaml, de ADR-0043, de ADR-0070 ni del bloque de rentabilidad; ninguna cifra nueva. Ningún hash escrito. ADR-0021 no se toca.
> - Ninguna corrida del arnés. Nada de data/. El pivote de la sesión 7 no se toca.
> - Nada de lo reservado se abre: solo los recuentos de la decisión 2. Ninguna fecha de un día reservado ni ningún resultado en nada commiteado ni en el terminal.
> - No se crea ningún AUTORIZACION-*.md.
>
> ENTREGA
> knowledge validate y make check en cada commit. Revisor sobre la rama entera, con estos alcances además de los suyos: (1) que ninguna cifra ya pre-registrada haya cambiado al copiarla (compara PREREGISTRO.md con criterio_fidelidad.yaml y ADR-0092 campo a campo) y que no haya ninguna cifra nueva; (2) que la puerta siga cerrada para las seis particiones con el fichero nuevo; (3) que ningún fichero nuevo lleve una fecha reservada, un resultado, el contenido de una fila de exposiciones ni una línea que la puerta pueda leer como pregunta; (4) que el test sustituto no pueda pasar con la marca puesta. Push a fix/preregistro y CI de Linux (el único fallo aceptado es el de state check por el nombre fix/); dame el número del run, el sha del último commit y el número de commits. Si algo de T3 a T7 no cuadra con lo medido, lo dejas en una PARADA final con la alternativa que ves y sigues con lo demás.
>
> Rama lista para revisión, NO cerrada.

## El segundo tiempo (la respuesta del consultor del 2026-11-19, aplicada)

Las líneas de `tests/unit/test_puerta_holdout.py` que cita 0.2 son las de `main` (e490fe33): T5
añade cinco líneas al docstring del fichero, una al import y diez al test sustituto.

### El encargo, punto por punto

| # | Requisito (encargo y respuesta del consultor) | Estado | Evidencia |
|---|---|---|---|
| P1 | Abrir con `abrir-rama`: base con git, CI de `main` con `gh run view` y su número | Hecho | 783b2196; run 44576448998 («La base, comprobada al abrir») |
| P2 | Contrato (R5, riesgo alto, artefacto, lista blanca del primer tiempo); tag comprobado | Hecho | 783b2196; `git tag -l` y `git ls-remote --tags` vacíos para `stable/F39g*` |
| P3 | Número del ADR del pre-registro, leyendo `ids_citados.py` | Hecho | «El número del ADR del pre-registro» |
| P4 | Fila de HOLDOUT del día antes del primer `make check` y de 0.2 | Hecho | 783b2196 (`HOLDOUT-EXPOSICIONES.md:165`) |
| P5 | 0.1 a 0.8, cada dato con fichero y línea | Hecho | §0.1 a §0.8 |
| P6 | «Lo que el encargo no preguntó», «Lo que no me convence», la PARADA con decisiones y sin cifras de umbral | Hecho | sus secciones |
| P7 | Guiones commiteados en `anexos/PREREGISTRO-INVENTARIO/` | Hecho | tres en 9da183a0 y el de T3 en 49890443, cada uno con su salida |
| P8 | `knowledge validate` y `make check` antes de entregar | Hecho | en cada commit, exit 0 y SELLO |
| P9 | Push a `fix/preregistro` y CI de la fase 0, con su número | Hecho | run **44594439039** sobre 9da183a0: un solo fallo, `test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama 'trabajo/preregistro'; la rama actual es 'fix/preregistro'»), el aceptado; 3448 pasados |
| P10 | PROJECT_STATE bajo 25.000 bytes, con su tamaño | Hecho | 24.505 en la fase 0; 24.508 hoy |
| P11 | Auditor sí, revisor no, en el primer tiempo | Hecho | «El encargo frente al repo (auditor)» |
| T1 | La respuesta, copiada tal cual al encargo y al informe, con el bloque `ids-inexistentes` del encargo, en su commit | Hecho | e584ae51 |
| T2 | El contrato de la decisión 9, en su commit | Hecho de otra forma | 6eee2aa9. Las seis rutas entran en `rutas_permitidas`; como los patrones no admiten excepciones y lo protegido manda, `tests/`, `docs/adr/` y `docs/plan/` enteros salen de `rutas_protegidas` y se nombran los ficheros que la rama no toca (`HOJA-DE-RUTA.md`, ADR-0021/0043/0070, `test_kit.py`, `test_retirados.py`, la guarda, `tests/contract/`); el resto lo protege la lista blanca |
| T3 | El recuento de la decisión 2, con su fila de HOLDOUT antes | Hecho | 49890443; fila «segundo tiempo (T3)» del 2026-11-19 escrita antes de lanzar; `anexos/PREREGISTRO-INVENTARIO/recuento_por_tramo.py` y `recuento-por-tramo.txt`; la guardia no lo negó |
| T4 | ADR-0096 con 0-8, alternativas, lo visto; recuadros de ADR-0092 §5 y §13; índice; ADR-0096 fuera de los dos bloques | Hecho | 49890443 (junto a T3: un commit para los dos, para no gastar un `make check` de 25 minutos más; desviación declarada) |
| T5 | PREREGISTRO.md relleno y el test sustituto en UN commit, con el docstring al día; comparar-con-main | Hecho | f2ef22cc; «La regresión contra main», abajo |
| T6 | NOTA de cabecera en MASTER_PLAN, sin tocar filas | Hecho | `docs/plan/MASTER_PLAN.md`, NOTA del 2026-11-19 (en el commit de T6 y T7, como T3 y T4) |
| T7 | «El segundo tiempo» y lo preparado para el cierre, con el tamaño de PROJECT_STATE | Hecho | esta sección |
| 0 | F26 diagnóstico con la referencia de ADR-0043 y la regla de las 36 unidades; unidades e intervalo, del ADR del comando | Hecho | ADR-0096 §0; `PREREGISTRO.md` §2 |
| 1 | F26 sobre febrero de 2026 con vídeo y voz; `holdout-1` cerrada; cuándo; `fidelidad-1` sin uso | Hecho | ADR-0096 §1; `PREREGISTRO.md` §2 |
| 2 | 36 unidades; el conjunto por tramo; los dos días; el recuento autorizado; el quemado por escrito y en Technical Debt | Hecho | ADR-0096 §2; `PREREGISTRO.md` §2 y §3; la línea de Technical Debt, abajo |
| 3 | Pedir febrero con vídeo y voz | Hecho (escrito) | `PREREGISTRO.md` §2; la G nueva, abajo |
| 4 | Una sola partición: el comando de medida y la rama corta de kappa; R5.1 no queda hecha | Hecho | ADR-0096 §4; R5.1 abajo |
| 5 | Qué lleva PREREGISTRO.md; sin marca; sin preguntas; el procedimiento del hash con las rutas verificadas | Hecho | `PREREGISTRO.md`; `grep -c` de la marca da 0; `preguntas_del_preregistro` da `{}` (lo afirma el test sustituto); las seis rutas existen (`ls -d`) |
| 6 | Si no llega, se informa y no se repite | Hecho | ADR-0096 §6; `PREREGISTRO.md` §2 |
| 7 | Kappa, paridad y DSR en su rama | Hecho | ADR-0096 §7; `PREREGISTRO.md` §5; NOTA de MASTER_PLAN |
| 8 | ADR-0096 | Hecho | `docs/adr/0096-…md` |
| 9 | Las rutas; HOJA-DE-RUTA solo en el cierre | Hecho | T2; R5.1 preparada abajo, sin aplicar |
| N1 | Ningún fichero de `src/` ni de `knowledge/`; ninguna cifra cambiada ni nueva; ningún hash; ADR-0021 intacto | Hecho | `git diff --stat main...HEAD` (abajo); el revisor, alcance 1 |
| N2 | Ninguna corrida del arnés; nada de `data/`; el pivote no se toca | Hecho | ningún comando de motor en la sesión |
| N3 | Nada reservado se abre salvo los recuentos de la decisión 2; ninguna fecha reservada ni resultado | Hecho | anexos con solo recuentos; el revisor, alcance 3 |
| N4 | Ningún `AUTORIZACION-*.md` | Hecho | lo afirma el test sustituto |

### El recuento por tramo (T3)

`uv run python docs/validation/anexos/PREREGISTRO-INVENTARIO/recuento_por_tramo.py .`, exit 0:

| Partición | Días | Retirados | Medibles | En un tramo | En un mes con cero tramos | En un mes sin declarar | Fuera de los tramos |
|---|---|---|---|---|---|---|---|
| holdout-1 | 8 | 0 | 8 | 6 | 2 | 0 | 0 |
| holdout-2 | 8 | 0 | 8 | 4 | 4 | 0 | 0 |
| holdout-3 | 8 | 1 | 7 | 3 | 4 | 0 | 0 |
| fidelidad-1 | 10 | 4 | 6 | 6 | 0 | 0 | 0 |
| fidelidad-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| fidelidad-3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **total** | **34** | **5** | **29** | **19** | **10** | **0** | **0** |

Cuadra con lo escrito: 6, 4 y 3 de mayo (`PREREGISTRO.md` de `main`, línea 28), y en `holdout-2`
los 4 incluyen el quemado, que `PREREGISTRO.md` excluye por escrito (3 medibles, como dice la
obligación 4). Lo que «Lo que no pude medir» dejaba abierto: el retirado de `holdout-3` era de un
mes con cero tramos, porque quedan los 3 de mayo.

### La regresión contra main del test sustituto (T5, skill `comparar-con-main`)

- Antes: `git status --short` vacío; `git branch --list`: `main`, `trabajo/preregistro`; 166 tags.
- `git worktree add --detach C:/cm/main main` (e490fe33) y `git worktree add --detach C:/cm/rama
  HEAD` (f2ef22cc). En el clon de `main`, `tests/unit/test_puerta_holdout.py` de la rama copiado
  encima (es lo único que difiere en ese clon).
- `uv run pytest tests/unit/test_puerta_holdout.py -q -k preregistro_relleno` en `C:/cm/main`: **6
  fallos**, los seis en `tests\unit\test_puerta_holdout.py:55`, `assert MARCA_SIN_RELLENAR not in
  texto` → `AssertionError: assert 'SIN RELLENAR' not in '# PREREGIST...replantea.\n'`. Rompe por la
  marca, que es lo que se pedía.
- `uv run pytest tests/unit/test_puerta_holdout.py -q` en `C:/cm/rama`: **36 pasados**.
- Y en el repo real, antes de editar el test, una corrida del fichero viejo con el `PREREGISTRO.md`
  nuevo falló en las seis particiones de
  `test_con_el_preregistro_de_hoy_la_puerta_se_niega_y_nombra_adr_0021`: el test viejo no podía
  convivir con el fichero relleno.
- Después: `git worktree remove --force C:/cm/main` (con `--force` porque llevaba el test copiado
  sin seguir) y `git worktree remove C:/cm/rama`; `git worktree prune`; `git worktree list` solo
  da el repo real; `git status --short` vacío; ramas y tags, los mismos.
- No hay salidas de comandos que comparar por hash: la comparación es el resultado del test.

### Desviaciones, declaradas

1. **T3 y T4 en un commit, y T6 y T7 en otro.** La respuesta da el orden y pide commit propio para
   T1, T2 y T5; agrupar los otros ahorra dos `make check` de unos 25 minutos. El orden se respeta
   dentro de cada commit.
2. **El contrato de T2** saca `tests/`, `docs/adr/` y `docs/plan/` enteros de `rutas_protegidas`
   (motivo, arriba). Lo que la respuesta quería protegido lo sigue estando, por la lista blanca.
3. **La guardia negó mi guion de edición del test** (`t5_test.py`, en la carpeta de trabajo: «el
   código recorre directorios que construye al ejecutarse y nombra material sensible»). No la
   rodeé con otro guion: el cambio se hizo con la herramienta Edit, que es la forma normal de
   editar un fichero. El texto es el mismo que llevaba el guion.
4. **Las cifras de julio de «lo visto»** (14 y 39; 14 y 24; 11 y 19) las comprobé antes de
   escribirlas: `ACTIVAR-SESION-07.md:87` («OK: 14 y 39») y `:790-791` (los deltas). Son parejas y
   operaciones del bot de más del pivote de julio (ADR-0093 §6), y ADR-0096 lo dice así.

### Preparado para la orden de cierre (NO aplicado en la rama)

**La G nueva de la Next Action** (683 bytes; la de hoy, 1.201):

> G. PREREGISTRO.md relleno (ADR-0096, F39g): la rentabilidad de ADR-0092 fijada; F26, diagnóstico
> con la referencia de ADR-0043 y la regla de las 36 unidades efectivas, sobre febrero de 2026
> grabado con vídeo y voz (holdout-1 cerrada mientras tanto); ninguna pregunta ni autorización.
> Falta, con dueño: Aleks pide febrero al trader (mensaje del consultor); la rama del comando de
> medida de F26, que abre una sola partición y añade la primera pregunta; la rama corta del arreglo
> de kappa_entre_sesiones, antes de cualquier autorización de kappa; el hash de la spec, en la
> rama de la medida de rentabilidad (ADR-0096 §5). fidelidad-1: 4 retirados y 6 medibles;
> holdout-3: 1 y 7.

La última frase es la **corrección** de «fidelidad-1 tiene 3 días medidos menos» de la G de hoy:
son 4 retirados (uno del 2026-09-23 y tres del 2026-10-17) y 6 medibles.

**R5.1 para `docs/plan/HOJA-DE-RUTA.md`** (va en el commit del cierre):

> ### R5.1 · Las condiciones previas de F26
> - **Refs:** NA:G · F:F26 · ID:A-16 · ID:A-56 · ID:ADR-0021 · ID:ADR-0033 · ID:ADR-0096
> - **Qué es:** PREREGISTRO.md relleno (HECHO en `trabajo/preregistro`, ADR-0096: la rentabilidad
>   fijada, el procedimiento del hash, F26 diagnóstico sobre el mes limpio con la regla de las 36
>   unidades; el conjunto medido por tramo; los dos días de la sesión 1 fuera; A-56 no puntúa; A-16
>   ABIERTA con la regla de ADR-0092 §9). Queda: que la puerta abra una sola partición por pregunta
>   (el comando de medida de F26 nace así; el arreglo de `kappa_entre_sesiones`, rama corta antes de
>   cualquier autorización de kappa); y pedir febrero de 2026 con vídeo y voz.
> - **Depende de:** nada para lo que queda; F26 depende además de febrero y de R5.2.
> - **Quién:** el consultor decide; Aleks pide febrero y autoriza la apertura (ADR-0021 §3); la
>   sesión ejecuta.
> - **Hecho cuando:** la puerta abre una sola partición por pregunta.

**Technical Debt** (líneas nuevas):

> - No existe el comando que mida F26 sobre una partición: la puerta protege solo `kit kappa
>   --incluir-holdout`, y el arnés y la ingesta excluyen lo oculto. Dueño: la rama del comando de
>   medida, que nace abriendo una sola partición (ADR-0096 §4).
> - El libro de septiembre no está en libros.yaml: no se lee, ni por la puerta, sin su declaración
>   (ADR-0039). Dueño: la rama que vaya a leer septiembre.
> - El día quemado de holdout-2 no está en retirados.yaml (lo excluyen HOLDOUT-EXPOSICIONES, «Lo
>   que esto obliga», 4, y PREREGISTRO.md) y casos_medidos lo cuenta. Dueño: la rama que dé uso a
>   holdout-2 lo retira antes (ADR-0096 §2).
> - tests/unit/test_kit.py:706-707 (docstring de _autorizar) dice que el PREREGISTRO del proyecto
>   «sigue vacio a proposito»: viejo desde ADR-0096. Lo corrige la rama que toque test_kit.py.

Y dos líneas que ganan su dueño: «UNA PREGUNTA ABRE N PARTICIONES…» (`PROJECT_STATE.md:133`) +
«Dueños (ADR-0096 §4): el comando de medida de F26 nace abriendo una; kappa, rama corta.»; y «EL
FALLBACK DE `leer_fichero`…» (`:134`) + «Dueño: la rama del comando de medida de F26.»

**El tamaño de `PROJECT_STATE.md`**: hoy 24.491 bytes en la rama (24.508 al escribir esto, antes del último cambio de `Current Feature`, que el cierre sustituye entero). Con la G nueva, las cuatro líneas
nuevas, los dos dueños y `Current Branch`/`Current Feature` de vuelta a `main` con una frase como la
del cierre anterior, saldría **24.884 bytes** (simulado en memoria sobre una copia, sin escribir:
`simular_ps.py` en la carpeta de trabajo de la sesión). Cabe, con 116 bytes de margen. Si el resto
del cierre (`Stable Main State`, `Last Stable Commit`) lo pasara, recortaría dos líneas de Technical
Debt que ADR-0096 deja sin objeto, llevándolas enteras a HISTORIA: «F26 lee la diferencia 3,00/3,75
… la mide en A-56» (`:128`; A-56 ya no puntúa en F26, ADR-0096 §0) y «DOS DIAS DEL UNIVERSO DE LA
SESION 1 NO ESTAN EN NINGUNA PARTICION, y F26 tiene que saberlo» (`:132`; `PREREGISTRO.md` los deja
fuera por escrito). Unos 380 bytes entre las dos.

**La fila de ERRORES-RECURRENTES** (la escribe `cerrar-rama`): el hallazgo del consultor que él
mismo pide anotar (el encargo dio 0,70 y 0,60 por pre-registrados para F26, y ADR-0043:55-56 dice
que son el umbral de desarrollo, «NO el PREREGISTRO del holdout»; lección: antes de escribir que
una cifra está pre-registrada para algo, se lee en el ADR para qué la pre-registra); los
del auditor; y los del revisor de esta rama.

## El revisor

Su informe, tal cual (con una retirada, abajo):

> ## Informe del revisor · trabajo/preregistro · 2026-11-19
>
> Revisada la rama entera: 7 commits de 783b2196 a f527f8c3, base e490fe33, árbol limpio. Encargo: `C:\Users\USER\Desktop\Bot v3\docs\encargos\trabajo-preregistro.md`. Informe: `C:\Users\USER\Desktop\Bot v3\docs\validation\PREREGISTRO-INVENTARIO.md`.
>
> **Resultado: la rama NO está lista.** Hay un bloquea en el eje (b): el segundo tiempo no se ha empujado a `fix/preregistro` y no tiene CI. Los cuatro alcances del consultor salen sin hallazgos que bloqueen.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 2 importa, 4 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | El pre-registro dice más que su fuente sobre julio. `PREREGISTRO.md:130-131` dice «julio, el único con vídeo según el trader». La fuente dice que julio solo es provisional y que el 29 de abril también tiene vídeo. El propio informe lo dice bien en otro sitio y repite la frase corta en otros dos. | `criterio_fidelidad.yaml:58-59` («julio cuenta como CON video mientras sea provisional, hasta que T lo compruebe») y `:63-64` (`dias_con_video: ["2026-04-29"]`, `provisionales_con_video: ["2026-07"]`). `PREREGISTRO-INVENTARIO.md:344` («julio provisional con vídeo»); la frase corta en `:273` y `:560` |
> | a2 | importa | La rentabilidad no está «entera» (decisión 5) y el informe no declara qué falta. No cambia ninguna cifra. De §4 faltan tres cosas: que d) y e) se recalculan sobre la curva recompuesta, que los lotes y los bloqueos de RN-032 no se recalculan, y el punto de equilibrio. De §5 falta la lista «Antes de correr la medida»: calendario de cierres hasta enero de 2025, velas y ticks de 2025 según los heredados 7 y 9, y la deuda del spread. | ADR-0092:107-110, :114-115 y :145-154, frente a `PREREGISTRO.md:69-74` y :81-91. ADR-0092:332-335 (§13) pide llevar «el tratamiento del deslizamiento (§4)» |
> | a3 | menor | El informe cita la obligación 4 en la línea 176; con la fila de T3 añadida ya es la 177. `PREREGISTRO.md:141` sí cita bien la 177. | `PREREGISTRO-INVENTARIO.md:586`. `grep -n` sobre `HOLDOUT-EXPOSICIONES.md` (solo número de línea) da 177 |
> | a4 | menor | Partes del informe ya no son verdad tras el segundo tiempo: el título dice «primer tiempo: fase 0» y la línea 47 dice que tests/ y docs/adr/ no cambian y que el fichero «sigue con su marca». | `PREREGISTRO-INVENTARIO.md:1`, `:3`, `:47` |
> | a5 | menor | ADR-0096 dice que el test sustituto «no depende» de la marca, pero el test sí comprueba que la marca no esté (que es justo lo que pidió T5). Conviene precisar la frase. | `0096-…md:182-184`; `test_puerta_holdout.py:55` |
> | a6 | menor | La fila de ADR-0092 en el índice sigue diciendo «PREREGISTRO sigue sin rellenar y sin tocar». | `docs/adr/README.md:97` |
>
> Comprobado sin hallazgos:
> - **Contrato.** `contrato_rama.py` da «CONTRATO: 20 ficheros dentro del contrato … tramo 'R5', 3 comprobaciones», exit 0.
> - **make check.** `make-check.log` tiene `SELLO: … ad8e361b…`, que es el árbol de f527f8c3 (`git log --format='%h %T'`); «3536 passed, 6 xfailed»; `PICO DE MEMORIA … 318 MiB`.
> - **knowledge validate.** Exit 0: «58 ambiguedades», «203 registros de feedback», «710 items de evidencia».
>   - Avisa de que el config congelado del kit difiere del global en `cobertura_material`. Lo medí: el congelado no lleva esa clave, así que `recuento_por_tramo.py`, que usa el global, usa el único que hay.
> - **Tests de la puerta.** `uv run pytest tests/unit/test_puerta_holdout.py -q`: 36 pasan.
> - **Fuente:** y regímenes de cambio. Ningún commit toca `knowledge/` ni `src/` (`git log main..HEAD -- knowledge/ src/`: 0), así que no hace falta trailer `Fuente:` y no cambia nada inmutable. HISTORIA solo gana líneas (181 añadidas, 0 quitadas) y HOLDOUT-EXPOSICIONES gana 2 filas.
> - **Ambigüedades y citas.** No cambia ninguna ambigüedad ni ningún sitio con `cita`.
> - **ADRs.** ADR-0096 termina en `## Estado` con ACTIVE. Los cambios a ADR-0092 son solo dos recuadros `>` (15 líneas añadidas, 0 quitadas). La NOTA de MASTER_PLAN y la fila del índice no tocan otras filas.
> - **Exposiciones.** La fila de la fase 0 está en el commit de apertura 783b2196, antes del primer make check. La de T3 entra en 49890443, con el guion.
> - **Citas comprobadas contra su fuente:** ADR-0043:55-56, `fidelidad.py:18-24` (las 36 unidades), `RECORRIDA-CONSTRUCCION-2.md:420` (15.7 % y 13.9 %), `ACTIVAR-SESION-07.md:87` y `:790-791`, `PUERTA-POR-PREGUNTA.md:216` (§10), `PROJECT_STATE.md:128/132-134`, `test_kit.py:706-707`. Los ids de S-14 (`ev-v15-011912-0ae32588`, `ev-v16-003421-b824b770`) existen.
> - **Rutas del procedimiento del hash.** Existen las seis (`ls -d`).
>
> Los cuatro alcances del consultor:
>
> **(1) Ninguna cifra cambiada al copiar.** Comparé `PREREGISTRO.md` con `criterio_fidelidad.yaml` y con ADR-0092 campo a campo; todo coincide:
> - `n_minimo` 100; `esperanza_minima_r` "0.10";
> - `percentil_remuestreo` 5; `replicas_remuestreo` 10000; `semilla_remuestreo` 20261107;
> - `perdida_diaria_max` "0.03"; `perdida_total_max` "0.06";
> - `fase` fondeada; `deslizamiento` pendiente_F17; percentil 90;
> - `meses` 2025-06 a 2025-11; `extension` 05, 04, 03, 02, 01; `vistos_rentabilidad` vacío;
> - comisión 2,50; la forma del remuestreo, igual a ADR-0092:80-86;
> - `umbral_cobertura` "0.70", `umbral_precision` "0.60", tolerancias 3 y 15.
>
> No hay ninguna cifra de umbral nueva. Las que aparecen nuevas son descriptivas y tienen fuente: densidad 2,61 / 2 / 76 / 1,67 a 5,15 (cuadran con `densidad-construccion.txt`), recuentos 8/8/8/10 y 6/4/3/6 (cuadran con `recuento-por-tramo.txt`), filas 15/16/19/4 y 15 sin partición (cuadran con `exposiciones-por-particion.txt`), y en ADR-0096 «lo visto» que pidió T4. La salvedad es el hallazgo a2, que son omisiones, no cifras cambiadas.
>
> **(2) La puerta sigue cerrada para las seis particiones.** Lo comprobé llamando a la puerta directamente:
> - `abrir` se niega en las seis, cada una con un solo motivo: «no hay autorizacion del usuario commiteada en docs/validation/AUTORIZACION-<p>.md».
> - `Glob docs/validation/AUTORIZACION-*` no encuentra nada.
> - El fichero no lleva la marca y `preguntas_del_preregistro` da `{}`.
> - Ojo: con la marca fuera, la puerta queda cerrada solo por la falta de autorización y, detrás de ella, por la falta de pregunta ABIERTA. ADR-0096 ya lo dice así.
>
> **(3) Nada reservado en lo añadido.** Revisé las 1944 líneas añadidas por la rama:
> - 191 fechas en total. 15 coinciden con días reservados u ocultos (2 fechas distintas), y lo comprobé sin imprimir ninguna. Ninguna se refiere a un día reservado:
>   - una es la fecha de declaración de la primera fila de exposiciones, en las listas de fechas de declaración, en las líneas de «escrito tarde» y en `PREREGISTRO.md:178`;
>   - la otra es parte del nombre del directorio del kit (`kit/…-sesion-01`), en `recuento-particiones.txt:12` y en la tabla de 0.3.
> - Ninguna fecha de mayo ni de junio de 2026.
> - Ningún PnL ni precio copiado: las menciones de PnL solo dicen que existe, sin cifras.
> - Ninguna fila de exposiciones copiada: `PREREGISTRO.md` §4 da solo recuentos y fechas.
> - 0 líneas que la puerta lea como pregunta (`_PREGUNTA`), ni en lo añadido ni en el fichero entero.
>
> **(4) El test sustituto no puede pasar con la marca puesta.** `test_puerta_holdout.py:55` hace `assert MARCA_SIN_RELLENAR not in texto` sobre el fichero real del árbol, sin skip ni xfail (solo `parametrize`). La regresión del informe (`:774-777`) da 6 fallos en esa misma línea con el fichero de main. No pude ejecutar yo la mutación en memoria (ver «Lo que no pude comprobar»).
>
> ### Eje (b) · Encargo
> Resumen: 1 bloquea, 0 importa, 1 menor. Requisitos: 23 hechos, 1 parcial, 1 no hecho.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Apertura: encargo, contrato (R5, riesgo alto, artefacto) y Archivo 75 | Hecho | 783b2196; `contrato.yaml:1-4` |
> | 2 | Base y CI de main con su run | Hecho | informe:19-26 (run 44576448998) |
> | 3 | Fila de HOLDOUT antes del primer make check y de 0.2 | Hecho | 783b2196 añade `HOLDOUT-EXPOSICIONES.md:165` |
> | 4 | Secciones 0.1 a 0.8, con fichero y línea | Hecho | encabezados del informe en :53, :95, :197, :259, :282, :323, :372, :412 |
> | 5 | «Lo que el encargo no preguntó», «Lo que no me convence», «Lo que necesito que decidas», sin cifras de umbral | Hecho | informe:517, :544, :590 |
> | 6 | Guiones commiteados en los anexos | Hecho | los 4 `.py` con su salida `.txt` |
> | 7 | Push de la fase 0 a fix/ y CI | Parcial | run 44594439039 sobre 9da183a0; su único fallo es `test_state_check_ok_on_real_repo` por el nombre fix/ (aceptado). El número del run no aparece en el informe |
> | 8 | PS por debajo de 25.000 bytes, con su tamaño | Hecho | informe:648 (24.505); hoy `wc -c` da 24508 |
> | 9 | T1: respuesta copiada tal cual en los dos sitios, en su commit | Hecho | e584ae51; `diff` de encargo:56-115 contra informe:657-716 da IGUALES |
> | 10 | T1/T4: el bloque ids-inexistentes entra y ADR-0096 sale de los dos | Hecho | 49890443 (encargo −4, informe −1); el bloque que queda en informe:12-15 tiene solo 0087 y 0095 |
> | 11 | T2: contrato en commit propio | Hecho de otra forma (declarado) | 6eee2aa9; informe:728 y :793-794 |
> | 12 | T3: recuento por tramo con su fila antes | Hecho | 49890443; `recuento-por-tramo.txt` |
> | 13 | T4: ADR-0096 (0-8, alternativas, lo visto), recuadros de 0092 §5 y §13, índice | Hecho | `0096-…md`; ADR-0092:160-167 y :337-341; README:100 |
> | 14 | T5: en un commit, PREREGISTRO relleno, el test sustituto con sus 4 afirmaciones y el docstring | Hecho | f2ef22cc; `test_puerta_holdout.py:40-56`, docstring :1-9 |
> | 15 | T5: comparar-con-main | Hecho | informe:768-786 |
> | 16 | T6: NOTA de MASTER_PLAN sin tocar filas | Hecho | diff: 10 líneas añadidas en la cabecera |
> | 17 | T7: segundo tiempo, G más corta, R5.1, Technical Debt, corrección de fidelidad-1, tamaño de PS | Hecho | informe:718-865 |
> | 18 | Decisión 2: el quemado se cita por fichero y línea, sin su fecha | Hecho | `PREREGISTRO.md:139-141` |
> | 19 | Decisión 5: sin la marca, sin preguntas, procedimiento del hash con las rutas exactas | Hecho | ver alcance (2); rutas verificadas |
> | 20 | Decisión 5: la rentabilidad entera | Hecho, con omisiones | hallazgo a2 |
> | 21 | No cambia src/ ni knowledge/; ADR-0021, 0043 y 0070 intactos; ningún AUTORIZACION | Hecho | `git diff --stat main...HEAD` |
> | 22 | HOJA-DE-RUTA no se toca | Hecho | no está en el diff |
> | 23 | Sin PARADA final (T3 a T7 cuadran con lo medido) | Hecho | |
> | 24 | ENTREGA: push del segundo tiempo a fix/preregistro, CI de Linux, número del run, sha y número de commits | **No hecho** | ver b1 |
> | 25 | Informe con «El encargo, punto por punto» (E5) | Hecho | informe:723 |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | bloquea | El segundo tiempo no se ha empujado y no tiene CI. La ENTREGA lo pide (encargo:113) y `entregar-rama` lo pone en el paso 7, antes del revisor (SKILL.md:66-76). | `git ls-remote --heads origin fix/preregistro` da `9da183a0… refs/heads/fix/preregistro` y HEAD es f527f8c3. `gh run list --branch fix/preregistro` solo da 44594439039 (fase 0) |
> | b2 | menor | «El encargo, punto por punto» solo cubre el segundo tiempo: faltan el primer tiempo (0.1 a 0.8, PARADA, push de la fase 0) y el número de su run. | informe:723-747 |
>
> ### Lo que no pude comprobar
> - **La mutación en memoria del alcance (4)** (importar el módulo de test, añadir la marca a `read_text` en memoria y ver que las 6 rompen). La guardia la negó porque el módulo de test nombra `knowledge/cases/holdout/2/caso-secreto.yaml`, de un repo temporal. No la rodeé. La sustituye la lectura de `test_puerta_holdout.py:52-56` y la regresión del informe:774-777.
> - **El tiempo de la fila de T3** («escrita antes de lanzarlo»): git solo muestra que va en el mismo commit que el guion.
> - **Exposición mía, a declarar si la sesión lo ve necesario:** un `sed -n '170,180p'` de `HOLDOUT-EXPOSICIONES.md` enseñó en mi terminal la fecha del día quemado de `holdout-2`. Es texto ya commiteado en main (:177) y ya declarado en la fila del 2026-11-19 (5). Además leí el diff de las dos filas nuevas y comparé por mes, sin fechas, la `cobertura_material` del config global del kit con la del congelado del paquete: solo meses y booleanos.
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 2. `uv run python scripts/contrato_rama.py`
> 3. `uv run pytest tests/unit/test_puerta_holdout.py -q`
> 4. `tail -5 make-check.log; grep -n "SELLO\|PICO DE MEMORIA\|failed" make-check.log`
> 5. Un bucle con `git rev-parse` (negado por la guardia, bucle `for`) → `git log --format='%h %T' main..HEAD`
> 6. `uv run botsito knowledge validate > <scratchpad>` (negado por solo_lectura) → `uv run botsito knowledge validate 2>&1 | tail -5` (en segundo plano)
> 7. Read: encargo, contrato, PREREGISTRO.md, criterio_fidelidad.yaml, holdout.py, ADR-0092 (:1-345), ADR-0096, informe (:1-52, :255-279, :640-869), recuento_por_tramo.py, paquete.py (:1060-1109)
> 8. `sed` de ADR-0043:52-58, fidelidad.py:15-26, RECORRIDA-CONSTRUCCION-2.md:418-421, ACTIVAR-SESION-07.md:85-88 y :788-792
> 9. `git diff main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md; sed -n '170,180p' …`
> 10. `cat` de los cuatro `.txt` de `anexos/PREREGISTRO-INVENTARIO/`
> 11. `grep -n` de frases clave y encabezados del informe
> 12. Tres `uv run python -c` sobre `git diff -U0 main...HEAD` contra `casos_ocultos`/`casos_reservados`: recuentos, ficheros y líneas, y contexto con la fecha enmascarada. Ninguna clave impresa
> 13. `sed` del informe :445-449, :562-566 y :576-589
> 14. `git diff main...HEAD -- tests/unit/test_puerta_holdout.py`
> 15. `uv run python -c` de mutación (negado por la guardia)
> 16. Grep en paquete.py; dos `uv run python -c` comparando la cobertura global con la congelada (solo meses y booleanos)
> 17. `diff` de la respuesta copiada en encargo e informe; `grep ids-inexistentes`; `git log main..HEAD -- knowledge/ src/ | wc -l`; `git branch -r | grep`
> 18. `git rev-parse origin/fix/preregistro HEAD`; `git show 49890443 --stat`
> 19. Grep en `.claude/skills/entregar-rama`
> 20. `git ls-remote --heads origin fix/preregistro`
> 21. `gh run list --branch fix/preregistro --limit 5`; `gh run view … --jq` (negado por la guardia); `gh run view 44594439039`; `gh run view 44594439039 --log-failed | grep …`
> 22. `git diff main...HEAD -- PROJECT_STATE.md docs/plan/MASTER_PLAN.md docs/adr/README.md`; `git diff --numstat …`; `wc -c PROJECT_STATE.md`
> 23. `git log -S…` sobre HOLDOUT-EXPOSICIONES; `git show 783b2196 --stat`; `git diff --stat 783b2196 9da183a0 -- …`; `grep -n -i "solo a.adir|…"`
> 24. `grep -n "<FECHA>" … | cut -d: -f1` en tres ficheros (solo números de línea)
> 25. `git show main:docs/validation/PREREGISTRO.md | head -40`
> 26. `sed` de PROJECT_STATE.md:128 y :132-134, y de test_kit.py:704-708
> 27. Grep en PUERTA-POR-PREGUNTA.md; Glob de los dos ids de S-14
> 28. `git diff -U0 main...HEAD | grep "^+" | grep -i "pnl|USD|…"`
> 29. `git show --stat` de los commits 9da183a0, e584ae51, 6eee2aa9, f2ef22cc y f527f8c3
> 30. `ls -d` de las seis rutas del hash y `ls knowledge/cuentas`
> 31. `uv run python -c` con `motivos_de_cierre`/`abrir` sobre las seis particiones, más la marca y las preguntas del fichero real

### Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado. `PREREGISTRO.md` §2 dice ahora que julio cuenta como grabado en vídeo solo de forma provisional, hasta que T lo compruebe, y que de abril solo el 29 está grabado (`criterio_fidelidad.yaml`, `material_sin_video`); las dos frases cortas del informe (§0.4 y «Lo que no me convence», 3), igual. |
| a2 | importa | Arreglado, sin ninguna cifra nueva. `PREREGISTRO.md` §1 gana de ADR-0092 §4 que d) y e) se recalculan sobre la curva recompuesta, que los lotes y los bloqueos de RN-032 no se recalculan y el punto de equilibrio; y de §5 la lista «Antes de correr la medida» (calendario de cierres hasta enero de 2025, velas y ticks según los heredados 7 y 9, la deuda del spread, la construcción en el umbral). Copiado de ADR-0092:107-115 y :145-154. |
| a3 | menor | Arreglado: la cita es `HOLDOUT-EXPOSICIONES.md:177` desde la fila de T3. |
| a4 | menor | Arreglado: el título dice «fase 0 y segundo tiempo», y la línea de «Cómo se hizo» dice que lo de `src/`, `tests/` y la marca valía para el primer tiempo. La línea 3 (la de PLANTILLA) se queda: dice con qué nació el informe. |
| a5 | menor | Arreglado: ADR-0096, «Impacto», dice que el test sustituto exige que la marca NO esté, sin depender del estado de git. |
| a6 | menor | Arreglado: la fila de ADR-0092 en `docs/adr/README.md` añade «(relleno desde ADR-0096)» detrás de «PREREGISTRO sigue sin rellenar y sin tocar», sin borrar lo que decía. |
| b1 | bloquea | Lo resuelve la entrega: tras el último commit, push de la rama a `fix/preregistro` y su CI de Linux; el número del run va en el mensaje final a Aleks (el run que cuenta es el del último commit, y escribirlo aquí exigiría otro commit). El orden de `entregar-rama` pone la CI antes del revisor; aquí el revisor se lanzó primero para que su informe y sus arreglos entraran en el último commit con una sola CI, y lo declaro como desviación. |
| b2 | menor | Arreglado: «El encargo, punto por punto» gana P1 a P11, el primer tiempo, con el run de la fase 0 (44594439039) y su único fallo, el aceptado. |
| — | exposición | La que el revisor declara (la fecha del día quemado de `holdout-2`, vista en su terminal al comprobar la fila): añadida a la fila del 2026-11-19 de esta rama en HOLDOUT-EXPOSICIONES, el mismo día. |
| — | no comprobado | La mutación en memoria del alcance 4, negada por la guardia: la cubre la regresión contra main de T5 (seis fallos en `test_puerta_holdout.py:55` con el `PREREGISTRO.md` de `main`). |

Al pegarlo, una retirada: la fecha de un día reservado que el informe del revisor escribía en su
comando 24 (el día quemado de `holdout-2`), sustituida por `<FECHA>`; nada más se tocó.

## Estado

Rama lista para revisión, NO cerrada. `PROJECT_STATE.md`: 24.491 bytes. La CI del último commit,
en el mensaje final de la entrega.
