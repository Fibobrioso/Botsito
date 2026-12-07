# RECORTE-ESTADO-2026-12 · PROJECT_STATE.md por debajo de 23.300 bytes con los criterios de docs/state/README.md

> PLANTILLA: informe de la rama `trabajo/recorte-estado-2026-12`. Estado: EN CURSO (el estado, también
> al final). La base, la 0.0, el inventario, cada línea tocada con su antes y su después en bytes, su
> condición y su evidencia, las que se quedaron con duda, el tamaño final, la CI, el revisor y «Para la
> orden de cierre» se escriben aquí según avanza la rama.

Rama `trabajo/recorte-estado-2026-12`, abierta el 2026-12-06 desde `main` en dd70e33a (el commit de
estado sobre el merge 8644d110 del tag `stable/F40e-preparacion-julio-2024`). Encargo:
`docs/encargos/trabajo-recorte-estado-2026-12.md`. Tramo: «Carril: guardias y deuda». Riesgo: bajo.
Tag previsto al cerrar: F40f (no se crea en esta rama). La rama no abre material.

## La base, comprobada con git al abrir (2026-12-06, 19:39 de Lima)

| comprobación | salida | cuadra |
|---|---|---|
| `git rev-parse main origin/main` | `dd70e33a2d4f…` dos veces | sí |
| `git rev-parse "stable/F40e-preparacion-julio-2024^{commit}" main^1` | `8644d110af2a…` dos veces: `main` es el commit de estado sobre el merge del tag | sí |
| `git ls-remote --tags origin stable/F40e-preparacion-julio-2024` | `c7f01761…` (el objeto del tag anotado) | sí |
| `gh run view 47721736680 --json headSha,status,conclusion,headBranch` | `dd70e33a…`, `main`, `completed`, `success` | sí |
| `git branch --list` y `git ls-remote --heads origin` | solo `main` | sí |
| `wc -c PROJECT_STATE.md` en `main` | 24493 | sí |
| `Tests Currently Passing` | 2389 funciones de test | sí |

Nada que no cuadre: no hubo PARADA antes del primer commit.

La línea base: el `make check` de la apertura (commit `26ad31de`), 4024 passed y 6 xfailed en 27 min
14 s, con `CONTRATO:` y `G2:` en verde y el `SELLO` sobre el árbol `f8d0dfe7…`; pico de memoria,
572 MiB.

## Negativas de la guardia, declaradas en el momento

1. 2026-12-06, 19:39, al abrir: un solo comando con `wc -l`, `grep` y `date` encadenados con `;`. La
   guardia negó ejecutar `date` detrás de otro ejecutable y propuso la forma alternativa (una llamada
   de Bash por ejecutable, con solo filtros detrás en la misma tubería). Se siguió: tres llamadas
   separadas. Es la trampa ya conocida («una llamada Bash por ejecutable», memoria de
   `trabajo/respaldo-m1` y `trabajo/f17-ordenes`).
2. 2026-12-06, hacia las 20:10, antes del `make check` de la fase 0: `git add` y `uv run botsito
   knowledge validate` en el mismo comando. La misma negativa y la misma forma alternativa; se siguió
   (dos llamadas). [Hora corregida en F1: el commit de la fase 0 decía «hacia las 20:57», estimada
   sin mirar el reloj; la apertura se commiteó a las 20:09:17 y la fase 0 a las 20:36:28.]
3. 2026-12-06, hacia las 20:40, en F1: un guion de comprobación de la carpeta de trabajo que lanzaba
   `git -C <raíz> show HEAD:docs/state/HISTORIA.md` con la raíz como argumento. La guardia lo negó
   («`git -C` con una ruta dinámica») y propuso rutas literales; se siguió: `git show
   HEAD:docs/state/HISTORIA.md` a un fichero de la carpeta de trabajo, en una llamada aparte, y el
   guion lee ese fichero.

## Fase 0

Escrita el 2026-12-06 entre las 19:50 y las 20:10 (hora de Lima), durante el `make check` de la
apertura y sin escribir en el repositorio mientras corría: las medidas, con guiones de solo lectura en
la carpeta de trabajo de la sesión, sobre `git show main:PROJECT_STATE.md`. Los números de línea
`:N` son los de `PROJECT_STATE.md` en `main`, que en la rama son los mismos (la apertura solo cambia
la línea de `Current Branch` y la de `Current Feature`, una cada una). El encargo no pide PARADA de
fase 0 ni la hubo: ninguna FALSA en la 0.0.

### Cómo se mide

- **Bytes en UTF-8, con el salto de línea** (`docs/state/README.md`, «Como se lee», la lectura de
  MARGEN-PENDIENTE.md §0.h.2): los 200 de una línea, con su `\n`; los 160 del arranque, desde el
  «- ». El auditor midió lo mismo por otra vía (`awk -b`) y las sumas casan: 24.493 en `main`.
- **Corte válido** (la lectura estricta de `trabajo/margen-pendiente`, aceptada por el consultor):
  justo antes de «. », «; » o «: », o tras el «)» que cierra un inciso; nunca en la coma de una
  enumeración, nunca dentro de un literal entre acentos graves, y nunca con un paréntesis abierto en
  lo que queda (un «; » dentro de un paréntesis no es final de frase ni de inciso: deja el inciso a
  medias, y ninguna línea acortada hasta hoy lo hace). **El corte es el válido más largo de 160 bytes
  como mucho** (DIETA-ESTADO.md §0.3 y §0.4, corregido tras su revisor, a3), y el ahorro se calcula
  con ese corte: si no llega a 60, (e) no se aplica.
- **El paréntesis** conserva delante la cita de su informe tal como la línea la escribe; si la línea
  cita dos informes, las dos, literales y en su orden (como `trabajo/dieta-estado` con la línea de
  LAMINAS.md: «quitar una sería escoger»); si la cita ya va en el arranque, no se repite; las ADR y
  los registros (HOLDOUT-EXPOSICIONES) no son «su informe».
- **Quién la cita** (D4): los primeros 40 caracteres de cada línea, literales y también sin acentos
  graves, buscados con los saltos de línea y los «> » de las citas hechos un espacio en
  `tests/**/*.py`, `docs/plan/HOJA-DE-RUTA.md`, `docs/runbooks/*.md`, `CLAUDE.md` y los informes de
  las tres últimas ramas (`PREPARACION-JULIO-2024.md`, `REJILLA-H4.md`, `LIMPIEZA-TESTS-CI.md`:
  F40e, F40d y F40c); y, por el auditor (afirmación 18 y H7), las referencias que remiten a
  «(Technical Debt)» sin copiar el texto.

### 0.0 · Afirmaciones del consultor

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | La base | **CIERTA** | «La base, comprobada con git al abrir», arriba. Un matiz que no cambia nada: «a 507 bytes de su tope» es 25.000 − 24.493, pero el test exige `tamano < TOPE_BYTES` (`tests/unit/test_project_state.py:52`), así que el margen real es de 506; en la rama, con la apertura, PS pesa 24.645 (quedan 354). |
| 2 | El tope es 25.000 bytes | **CIERTA** | `tests/unit/test_project_state.py:21` (`TOPE_BYTES = 25_000`) y `:50-55` (`stat().st_size`, estrictamente menor). Lo mantiene la decisión de Aleks del 2026-10-30 (`docs/state/README.md`, «Que sale de PROJECT_STATE»). |
| 3 | README trae (a)-(d), (e) desde el 2026-10-31 con 200, 160 y 60, y «niega por defecto» | **CIERTA** | `docs/state/README.md`: (a) HECHA o PAGADA, (b) REPETIDA, (c) SUSTITUIDA, (d) NO ES DE SU SECCION, «**Niega por defecto: si hay duda, la linea se queda**», y (e) ACORTADA «Desde el 2026-10-31 (decision del consultor, `trabajo/margen-pendiente`)», con sus 200, 160 y 60 bytes, y el «Como se lee». |
| 4 | Technical Debt ≈ 14.500 y la mayor con diferencia; la Next Action ≈ 5.000 | **CIERTA** | Medido: Technical Debt 14.489 bytes; Next Action 5.050 (con los Pendientes heredados, 828; sin ellos, 4.222); la siguiente, Known Ambiguities, 1.947; Reglas vivas, 1.615. |
| 5 | Hay líneas de Technical Debt de más de 200 bytes sin la marca | **CIERTA** | 16: `:78`, `:79`, `:100`, `:103`, `:106`, `:109`, `:110`, `:111`, `:122`, `:139`, `:140`, `:141`, `:142`, `:152`, `:154` y `:158`. Con MATIZ: solo tres cumplen (e) con el corte válido más largo (`:79`, `:100` y `:158`); las otras trece ahorrarían menos de 60 o no tienen corte (inventario). Hay además 11 acortadas que pasan de 200, que D2 deja como están. |
| 6 | HISTORIA solo se amplía, y lo vigila `test_historia.py` contra el historial | **CIERTA** | `tests/unit/test_historia.py:24-46`: cada versión commiteada empieza por la anterior y el disco por HEAD. La apertura solo añadió (`git diff --cached --numstat`: 181 líneas añadidas, 0 quitadas). |

### El encargo frente al repo (auditor)

El subagente `auditor-encargo`, lanzado a las 19:50 y de vuelta a las 20:03, solo lectura y sin
`uv`, `pytest` ni `make` mientras corría el `make check`: **30 afirmaciones, 22 CIERTAS, 0 FALSAS y
8 con MATIZ; 11 herencias**. Ninguna cambia el encargo. Lo que importa para la rama, y qué hago con
ello:

- **El objetivo de 23.300 no se alcanza con los criterios del encargo** («Lo más grave» del auditor;
  es la lección c1 de `trabajo/dieta-estado` en ERRORES-RECURRENTES.md: un umbral fijado sin estimar
  lo que dan los criterios). Lo mido abajo, en «Previsión»; D6 lo cubre: se entrega con lo que haya.
- **Dónde se mide la cifra** (afirmación 13): el encargo no lo dice. Doy las dos, como DIETA-ESTADO.md:
  en la rama (con la cabecera de la apertura, 152 bytes más que en `main`) y la estimada en `main`
  tras el cierre.
- **`:100` y «la cita»** (H3): el auditor da 57 de ahorro con las dos citas. **Mi medida es 104, y la
  suya sale de otro corte**: el más largo que admite un «; » dentro del paréntesis de
  HOLDOUT-EXPOSICIONES, que deja el inciso abierto y no es final de frase ni de inciso (arriba,
  «Cómo se mide»). Con el corte tras «(calienta abril)», que es el válido más largo, y las dos citas
  literales, 290 → 186. Gana la medida; el detalle, en F1.
- **Las precisiones de `trabajo/dieta-estado`** (afirmación 17: para (b) y (d) solo cuentan la Next
  Action, CLAUDE.md o un runbook, no un informe, la hoja ni HISTORIA): las aplico porque son las de la
  última rama que hizo este mismo trabajo y la más estricta, que es lo que pide «niega por defecto».
  El auditor señala dos precedentes de (d) con un informe (HISTORIA:7087-7098 y :20411-20414); con
  ellos tampoco sale ninguna línea de hoy sin duda (inventario).
- **Referencias que no copian el texto** (afirmación 18, H7): la I de la Next Action remite a `:147`,
  la G repite los dueños de `:124`, `:125` y `:152`, y CLAUDE.md remite a `:116` y habla de `:130`.
  Ninguna de esas sale ni se acorta.
- **H6: la hoja de ruta (`HOJA-DE-RUTA.md:782`) cita de `:132` un texto que ya no casa** («hecha
  hasta v17»; PS dice «… falta v18 a v23»). No es de esta rama: venía de antes, `docs/plan/` está
  protegido en el contrato y `:132` no se toca. Se declara, no se arregla.
- **H5: lo que el cierre añade a PS**, en «Para la orden de cierre».
- Las demás (H1, H2, H4, H8 a H11) confirman lo que la sesión ya había medido o no aplican: ningún
  test cita el texto de Technical Debt ni de Reglas vivas (H1); dieta-estado ya inventarió casi todas
  las líneas (H2); el informe nombra el ADR que no existe como «ADR 0087», con espacio (H4); ninguna
  línea con «Dueño:» se acorta (H9) y ninguna sale en F2 (H10, H11).

### Previsión

| | bytes |
|---|---|
| `PROJECT_STATE.md` en `main` | 24.493 |
| en la rama, tras la apertura | 24.645 |
| (e), F1: `:79` (−141), `:100` (−104), `:158` (−79) | −324 |
| (a)-(d), F2: ninguna sin duda | 0 |
| **en la rama tras F1** | **24.321** |
| en `main` tras el cierre, estimado (las cuatro líneas de cabecera como hoy en `main`) | ≈ 24.169 |
| objetivo del encargo | 23.300 |
| lo que faltaría | ≈ 1.021 en la rama; ≈ 869 en `main` |

**D6: no se llega a 23.300 y no se fuerza nada.** El margen hasta el tope queda en unos 830 bytes en
`main` (los 506 de hoy más los 324 de F1).

### Inventario

#### Technical Debt (`PROJECT_STATE.md:74-160` en `main`)

| PS | arranque | bytes | ACORTADA ya | qué le aplica | quién la cita por su texto |
|---|---|---|---|---|---|
| :75 | (cabecera de la sección) | 88 | — | no es una línea de deuda; no se toca | — |
| :76 | El texto de julio provisional cita a T, que ya no … | 187 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :77 | Hoy un mes no puede salir de knowledge/cases/mese… | 248 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :78 | El validador del journal (v1, v2 y v3) vive en bo… | 274 | no | se queda: (e) no: el corte más largo (117) ahorra 58 (< 60) | nadie |
| :79 | El EA v3 de R6a.8: la lógica de cuándo escribe vel… | 258 | no | **(e)**: 258 → 117, ahorra 141 (corte antes de «: », 19 bytes de arranque) | `docs/validation/REJILLA-H4.md:614-616` (la copia entera, de la rama que la trajo) |
| :80 | La guardia niega a un guion nuevo dos falsos posit… | 168 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :81 | El bróker simulado reserva margen por cada pendien… | 197 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :82 | Los docstrings de scripts/viabilidad_trader.py:11… | 225 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :83 | La comprobación del LF final en UltimaLinea (mq… | 186 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :84 | Que el EA reinicie sus globales tras un cambio de … | 171 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :85 | La guardia no mira las herramientas que leen un fi… | 183 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :86 | Riesgo residual de trabajo/guardia-g1 (§4.3) … (… | 100 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :87 | Riesgo residual de C (§5): una ruta compuesta a tr… | 205 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :88 | Riesgo residual de B (§5): solo Python; node, p… | 151 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :89 | Los guiones de la plataforma (contrato_rama.py, … | 207 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :90 | Riesgo residual de la excepción de la carga por ru… | 141 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :91 | Riesgo residual de ADR-0088 (revisor, B7) … (enter… | 94 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :92 | ADR 0087 (S-15, no existe) sigue en los ids-inexi… | 152 | no | se queda (dudosa): el ADR 0087 sigue sin existir (`docs/adr/` salta de 0086 a 0088); que nadie vaya a usar ya ese número no es un hecho del repo (igual que DIETA-ESTADO.md §0.5, 1) | nadie |
| :93 | RN-019 no dispara nunca en el motor: su forma pide… | 211 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :94 | La nota de RN-019 (strategy_spec.yaml, hacia :1840… | 147 | no | se queda: la nota sigue (`knowledge/spec/strategy_spec.yaml:2093`, «lo pregunta A-31») | nadie |
| :95 | Una zona del productor reutilizada en un escenario… | 188 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :96 | El visor no conecta --diagnostico-cuenta-diaria … | 235 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :97 | Sin guardia contra fechas de días ocultos en lo qu… | 155 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :98 | VISOR-DIAS.md no recoge las opciones de diagnóstic… | 139 | no | se queda: `docs/runbooks/VISOR-DIAS.md` sin «diagnostico» (grep -c = 0) | nadie |
| :99 | El visor no enseña las H4 que el sesgo salta por e… | 107 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :100 | test_visor.py y test_preparar_a35.py hacen lee… | 290 | no | **(e)**: 290 → 186, ahorra 104 (corte tras «(calienta abril)», 85 bytes) | `docs/validation/XDIST-MAKE-CHECK.md:534` (fuera de las tres últimas ramas) |
| :101 | pytest-xdist está en dev y no en make check (XDIST… | 70 | no | se queda: sigue siendo verdad (`pyproject.toml:28` en dev; el `Makefile` no nombra xdist); (d) no: no vive literal en CLAUDE.md ni en un runbook, y la mandó escribir aquí el consultor (XDIST-MAKE-CHECK.md:538, respuesta a la PARADA 2, punto 4) | nadie |
| :102 | motor visor --hasta no recorta las H4 de context… | 123 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :103 | arnes.dias_de_mercado lee para calentar el M1 en… | 267 | no | se queda: (e) no: el corte más largo (156) ahorra 29 | nadie |
| :104 | El docstring de engine/freno.py:7-8 dice que el … | 185 | no | se queda: el docstring sigue (`src/botsito/engine/freno.py:7-8`); R6a.4 sin hacer | nadie |
| :105 | La guardia no niega leer con Read las crudas de da… | 135 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :106 | La forma de medida de ffmpeg de la guardia no admi… | 204 | no | se queda: (e) no: el corte más largo (100) ahorra 6 | nadie |
| :107 | Un fotograma dentro de un tramo no citable se pued… | 197 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :108 | (línea en blanco) | 1 | — | no es una línea de deuda; no se toca (D5) | — |
| :109 | La ingesta asigna la sesión con el reloj del regis… | 216 | no | se queda: (e) no: el corte más largo (110) ahorra 37 | nadie |
| :110 | Sin git callan, sin aviso, las comprobaciones que … | 234 | no | se queda: (e) no: el corte más largo (106) ahorra 27 | nadie |
| :111 | RN-029 a RN-032 citan de relleno ev-v4-012524-0ef8… | 220 | no | se queda: (e) no: el corte más largo (69) ahorra 46 | nadie |
| :112 | La condición 2 de ADR-0042 §2 (la lectura COMPLETA… | 184 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :113 | engine/simulador_config.py busca el spread supue… | 205 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :114 | LA GRAMATICA DEL KIT PASA A LA UNIDAD OPERACION (2… | 74 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :115 | scripts/v5_criterio.py SOLO RECONOCE CAJAS DE VE… | 70 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :116 | NADA COMPRUEBA MECANICAMENTE QUE EL CUERPO DE UN I… | 119 | no | se queda: CLAUDE.md apunta aquí («Nada lo comprueba mecanicamente todavia (Technical Debt)») | nadie por su texto; `CLAUDE.md:92-93` remite aquí («(Technical Debt)») |
| :117 | LA SERIE DEL TRADER ES OANDA Y LA NUESTRA DUKASCOP… | 134 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :118 | LA GUARDIA DE cobertura_material EN universo()… | 156 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :119 | EL no_trade POR AUSENCIA NO ESTA DECIDIDO, Y NO … | 191 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :120 | fecha_grabacion TIENE QUE SER UN EJE DE PRIMERA … | 175 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :121 | BUSCAR EN EL CORPUS ANTES DE REDACTAR CUALQUIER AM… | 111 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :122 | EL DIA QUE UN CAMINO GUARDE MATERIAL EN knowledge… | 214 | no | se queda: (e) no: sin corte válido de 160 bytes como mucho | nadie |
| :123 | lectura_de_velas SIGUE LEYENDO EL config.yaml … | 140 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :124 | UNA PREGUNTA ABRE N PARTICIONES Y N LO DECIDE EL D… | 210 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie por su texto; la G de la Next Action (`PROJECT_STATE.md:32`) repite sus dueños |
| :125 | EL FALLBACK DE leer_fichero JUZGA UNA CARPETA DE… | 190 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie por su texto; la G de la Next Action (`PROJECT_STATE.md:32`) repite su dueño |
| :126 | UN TOKEN NO PUEDE DECLARAR QUIEN LO PRODUCE, Y LOS… | 184 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :127 | UNA pregunta DE AMBIGUEDAD PUEDE NOMBRAR UN INST… | 171 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :128 | EL PUNTO CIEGO DEL DETECTOR DE CONTRADICCIONES, TE… | 82 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :129 | EL DETECTOR DE CONTRADICCIONES NO VE LOS TEMAS HER… | 109 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :130 | LA VIA DE PROPUESTA NO ADMITE supersede (2026-09… | 95 | no | se queda: CLAUDE.md la nombra pero no entera (MARGEN-PENDIENTE.md §0.h.1) | nadie por su texto; `CLAUDE.md:81-82` dice la deuda con otras palabras |
| :131 | UN CONFIRM SOBRE UN ITEM SUPERSEDIDO QUEDA INVISIB… | 118 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :132 | Copia de seguridad de las crudas y los WAV … falta… | 111 | sí | se queda: ACORTADA ya; la cita `HOJA-DE-RUTA.md:782` la nombra | `docs/plan/HOJA-DE-RUTA.md:782` (Refs, por un texto que ya no casa: «hecha hasta v17»; auditor, H6) |
| :133 | kb find devuelve la transcripción de v23, que no e… | 86 | no | se queda: `src/botsito/corpus/cuarentena.py` no nombra v23 | nadie |
| :134 | La transcripción de v22 es texto del ASR sobre mús… | 143 | no | se queda: `src/botsito/corpus/cuarentena.py` no nombra v22 | nadie |
| :135 | A-35, ABIERTA y bloqueante: respondida en parte el… | 104 | no | se queda (dudosa): (b) no entera: la F de la Next Action dice «respondidas en parte el 2026-12-02» y «sin grabar hasta R4.7», no el 2026-12-01 ni R4.6; Known Ambiguities da A-35 bloqueante | nadie |
| :136 | test_cuarentena.py no ve leer la cruda por subíndi… | 98 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :137 | Riesgos residuales del alias de la raíz (GUARDIA-A… | 194 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :138 | Las cotizaciones sin tick del bróker no usan la mi… | 233 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :139 | La zona que RN-005 liga al escenario vigente en el… | 368 | no | se queda: (e) no: sin corte válido de 160 bytes como mucho (el primer «)» de nivel 0 pasa de 160) | nadie |
| :140 | La comparación de motor decisiones mira cada ope… | 265 | no | se queda: (e) no: el corte más largo (142) ahorra 47 | nadie |
| :141 | El toca_colocar_orden_limite sintético de tests/… | 246 | no | se queda: (e) no: el corte más largo (160) ahorra 12 | nadie |
| :142 | motor laminas no dice el esquema: con la orden e… | 247 | no | se queda: (e) no: el corte más largo (141) ahorra 11 | nadie |
| :143 | Un texto que ADR-0093 deja viejo y que trabajo/pre… | 238 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :144 | motor laminas: la CLI solo se prueba entera con … | 138 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :145 | La guardia toma por ruta una barra dentro de una c… | 299 | sí | se queda: ACORTADA ya (D2: no se vuelve a acortar) | nadie |
| :146 | feedback pending lista como pendientes los CORRE… | 131 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :147 | El sesgo de 20 sesiones de enero con menos de 60 H… | 113 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie por su texto; la I de la Next Action (`PROJECT_STATE.md:34`) remite aquí («(Technical Debt)») |
| :148 | El texto del sesgo del visor no tiene test (reviso… | 89 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :149 | Los guiones de los anexos no pasan por lint en mak… | 61 | no | se queda: el `Makefile` no nombra los anexos | nadie |
| :150 | b1: la lámina calla la segunda causa de tope si ta… | 108 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :151 | motor laminas da LaminaError si RN-004 abre escena… | 166 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :152 | No existe el comando que mida F26 sobre una partic… | 250 | no | se queda: (e) no: el corte más largo (155) ahorra 44 (la línea no cita informe; con ADR-0096 §4, menos) | nadie por su texto; la G de la Next Action (`PROJECT_STATE.md:32`) repite su dueño |
| :153 | El libro de septiembre no está en libros.yaml: no … | 155 | no | se queda: septiembre sigue fuera (`knowledge/corpus/libros.yaml:15`, «NO ESTAN enero ni septiembre»: el comentario quedó viejo para enero, no para septiembre) | nadie |
| :154 | El día quemado de holdout-2 no está en retirados.y… | 237 | no | se queda: (e) no: el corte más largo (137) ahorra 49 (sus citas ya van en el arranque) | nadie |
| :155 | Tests que no miran el estado en los días sin ticks… | 178 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :156 | ExportarTicksFTMO.mq5 pide la M1 con CopyRates una… | 133 | no | se queda: `ExportarTicksFTMO.mq5` no cambia desde `958ffec3` (F39p), anterior a la línea (F40c) | `docs/validation/LIMPIEZA-TESTS-CI.md` (4 veces) |
| :157 | modificaciones_en_historial no vigila las rutas … | 181 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | nadie |
| :158 | Restos desfasados que trabajo/limpieza-tests-ci no… | 249 | no | **(e)**: 249 → 170, ahorra 79 (corte antes de «: », 58 bytes) | nadie |
| :159 | El lector de libros salta sin contar una fila con … | 158 | no | se queda: ≤ 200 bytes; sin evidencia de pagada, repetida, sustituida ni de otra sección | `docs/validation/PREPARACION-JULIO-2024.md:419` |
| :160 | (línea en blanco) | 1 | — | no es una línea de deuda; no se toca | — |

#### Reglas vivas (`PROJECT_STATE.md:161-171` en `main`)

| PS | arranque | bytes | ACORTADA ya | qué le aplica | quién la cita por su texto |
|---|---|---|---|---|---|
| :162 | (cabecera de la sección) | 230 | — | no es una línea de deuda; no se toca | — |
| :163 | (línea en blanco) | 1 | — | no es una línea de deuda; no se toca | — |
| :164 | (cabecera de la sección) | 65 | — | no es una línea de deuda; no se toca | — |
| :165 | knowledge/cases/holdout/{1,2,3}/ → tres particione… | 576 | no | se queda: (b)/(d) no: CLAUDE.md no dice «cada una se abre una sola vez» ni la guarda de `tests/conftest.py` (DIETA-ESTADO.md §0.3); (e) solo es de Technical Debt | nadie |
| :166 | (línea en blanco) | 1 | — | no es una línea de deuda; no se toca | — |
| :167 | (cabecera de la sección) | 36 | — | no es una línea de deuda; no se toca | — |
| :168 | Regimenes de cambio de knowledge/. · Pureza de dom… | 108 | no | se queda: «Parametros no se optimizan contra resultados» no vive en CLAUDE.md ni en un runbook (ADR-0092:171 la llama «la Regla viva») | nadie |
| :169 | La rentabilidad pre-registrada de ADR-0092, medida… | 340 | no | se queda: ADR-0082:31 y ADR-0092 la sostienen, pero no vive literal en CLAUDE.md ni en un runbook | nadie |
| :170 | La firma y el tipo de cuenta (FTMO 2-Step Swing, A… | 241 | no | se queda: ADR-0026 la sostiene; no vive literal en CLAUDE.md ni en un runbook | nadie |
| :171 | (línea en blanco) | 1 | — | no es una línea de deuda; no se toca | — |

### Dudosas (se quedan)

1. `:92` «ADR 0087 (S-15, no existe) sigue en los `ids-inexistentes`…»: el ADR 0087 sigue sin
   existir (`docs/adr/` salta de 0086 a 0088). Podría ser (c) si ningún ADR va a llevar ya ese
   número, pero eso es una decisión, no un hecho del repo (igual que DIETA-ESTADO.md §0.5, 1).
2. `:135` «A-35, ABIERTA y bloqueante: respondida en parte el 2026-12-01 y el 2026-12-02; a la sesión
   9 (R4.6).»: (b) pediría su contenido entero en otra entrada de la Next Action; la F dice
   «respondidas en parte el 2026-12-02» y «sin grabar hasta R4.7», y no el 2026-12-01 ni R4.6. No
   está entera: se queda.
3. `:79`, que sí se acorta: su corte válido más largo deja solo «- El EA v3 de R6a.8», la etiqueta,
   porque la siguiente frase acaba pasados los 160 bytes y la coma de «propia, y no está medido» no
   cuenta. La regla lo permite y hay precedente (las de «Riesgo residual de `trabajo/guardia-g1`
   (§4.3) …» y «Riesgo residual de ADR-0088 (revisor, B7) …»); lo señalo por si el consultor prefiere
   otra cosa.

### Lo que no pude medir

- Que ninguna línea de menos de 200 bytes añadida después del 2026-11-13 esté pagada en parte por
  una rama que no la sacó: lo comprobado, línea a línea, está en la tabla; para el resto no hay
  evidencia de commit, tag, ADR ni test, y la regla de la casa es que la rama que paga una deuda
  saca su línea. Con «niega por defecto», se quedan.
- «En uno o dos días» (la llegada del material de julio de 2024): no es del repo.

### Exposiciones

Ninguna nueva. La fila del día (`HOLDOUT-EXPOSICIONES.md`, 2026-12-06, la de esta rama, escrita a
las 19:45 y estadiada antes del primer `make check`) declara lo que calienta cada `make check`: el
M1 de marzo de 2026 en `test_visor.py` y `test_preparar_a35.py` y el calentamiento de marzo y junio
de 2026 de `arnes.dias_de_mercado`, por recuento y sin fechas. Una segunda fila del mismo día,
escrita hacia las 20:10 y estadiada en el commit de la fase 0, declara lo que leyeron la fase 0 y el
auditor: solo documentos y código del repo (el auditor contó la primera fila con `grep -c`, sin
imprimirla). [Corregido en F1: esa fila dice «escrita después, a las 20:55», una hora estimada sin
mirar el reloj; fue hacia las 20:10. La corrige, sin editarla, una fila posterior del mismo día.]

### Lo que necesito que decidas

Nada antes de seguir: el encargo da las decisiones por adelantado y no pide PARADA de fase 0. Para
la revisión, las tres lecturas que tomé y que cambian bytes: el corte válido más largo (no uno más
corto que ahorre más), las dos citas de `:100`, y las precisiones (1) y (2) de dieta-estado para (b)
y (d).

## F1 · La condición (e) (D2)

Las tres líneas de la previsión, ni una más. Bytes con el salto de línea; el arranque, desde el «- ».
Cada una con lo que queda en `PROJECT_STATE.md`, literal, y entera en el bloque nuevo al final de
`docs/state/HISTORIA.md`, «# Technical Debt ACORTADA · sale de PROJECT_STATE.md en
trabajo/recorte-estado-2026-12 (2026-12-06)», con la forma de `trabajo/margen-pendiente` y las
ramas posteriores (la línea entera con su «- » y, debajo, «  Queda en PROJECT_STATE: …»).

| PS | antes | arranque | después | ahorra | corte | cita del paréntesis | quién la cita (D4) |
|---|---|---|---|---|---|---|---|
| :79 | 258 | 19 | 117 | 141 | antes de «: » tras «R6a.8» (el único válido de 160 como mucho: la frase siguiente acaba pasados los 160 y la coma no cuenta) | «REJILLA-H4.md, «Para la orden de cierre», 5» | `REJILLA-H4.md:614-616`, la copia entera en el informe cerrado de la rama que la trajo; sigue entera en HISTORIA |
| :100 | 290 | 85 | 186 | 104 | tras el «)» de «(calienta abril)» (el siguiente «)» de nivel 0 pasa de 160) | «VISOR-CONSTRUCCION.md §4.3; XDIST-MAKE-CHECK.md», las dos citas de informe, literales y en su orden | `XDIST-MAKE-CHECK.md:534` (fuera de las tres últimas ramas) |
| :158 | 249 | 58 | 170 | 79 | antes de «: » tras «no tocó» | «LIMPIEZA-TESTS-CI.md, «Lo que no se pudo medir o decidir»» | nadie |

Total: **324 bytes**. `PROJECT_STATE.md` en la rama: 24.645 → **24.321**.

Lo que queda, literal:

- `:79`: `- El EA v3 de R6a.8 … (REJILLA-H4.md, «Para la orden de cierre», 5; entera en HISTORIA, Technical Debt ACORTADA)`
- `:100`: ``- `test_visor.py` y `test_preparar_a35.py` hacen leer el M1 de marzo (calienta abril) … (VISOR-CONSTRUCCION.md §4.3; XDIST-MAKE-CHECK.md; entera en HISTORIA, Technical Debt ACORTADA)``
- `:158`: `- Restos desfasados que trabajo/limpieza-tests-ci no tocó … (LIMPIEZA-TESTS-CI.md, «Lo que no se pudo medir o decidir»; entera en HISTORIA, Technical Debt ACORTADA)`

Comprobado con un guion de solo lectura de la carpeta de trabajo, contra `git show
main:PROJECT_STATE.md` y `git show HEAD:docs/state/HISTORIA.md`: (1) cada arranque es prefijo literal
de su línea de `main` y lo que le sigue en ella es «: » (`:79`, `:158`) o « en» tras el «)» (`:100`);
(2) ningún corte cae dentro de un literal entre acentos graves, de una ruta (`trabajo/limpieza-tests-ci`
y `test_preparar_a35.py` quedan enteros) ni de un id (`R6a.8` entero); (3) cada línea de `main`
entera, y cada «Queda en PROJECT_STATE:» igual a la línea nueva, están en el bloque añadido; (4)
HISTORIA de la rama empieza, byte a byte, por la de HEAD (solo se amplía, 1.834 bytes); (5) en
`PROJECT_STATE.md` solo cambian, respecto de `main`, estas tres líneas y las dos de la apertura
(`Current Branch`, `Current Feature`) y las dos del Archivo 100 (`Completed Features`, `Change Log`).
Los tests que leen PS (`test_project_state.py`, `test_project_state_rutas.py`, `test_historia.py`,
`test_kit.py`, `test_hoja_de_ruta.py`, `test_documentos_vivos.py`), sueltos antes del `make check`, en
verde: 79 passed, exit 0.

## F2 · Las condiciones (a) a (d) (D3)

**No sale ninguna línea: no hay commit de F2** (encargo, F2: «Si no sale ninguna, no hay commit y se
dice»). Lo comprobado, línea a línea, está en el inventario de la fase 0; ninguna de Technical Debt
ni de Reglas vivas tiene evidencia que no admita duda de estar pagada, repetida entera en la Next
Action, en CLAUDE.md o en un runbook, sustituida, o viva literal en otro sitio. Las dos que más se
acercan, `:92` (el ADR 0087) y `:135` (A-35), en «Dudosas».

## Añadido del consultor (2026-12-06, 20:45 de Lima)

Llegó hacia las 20:40 del reloj de la máquina (el añadido dice 20:45), con F1 ya aplicada y sus
tests sueltos en marcha. Copiado tal cual (también al final del encargo):

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Añadido del consultor (2026-12-06, 20:45 de Lima) a trabajo/recorte-estado-2026-12. Cópialo tal cual al final del encargo y a su sección del informe. Va en un commit propio con su make check, hoy, antes de medianoche; si la rama ya está entregada, es un commit más antes del cierre, con su push a fix/ y su CI.
>
> Una fila nueva en HOLDOUT-EXPOSICIONES.md, con fecha de hoy, que nombre esta rama y diga, sin ninguna fecha de día reservado ni ninguna cifra:
> - Qué pasó: hoy, hacia las 20:30 de Lima, un subagente de solo lectura de un diagnóstico sin rama del consultor (sesión paralela de Claude Code; carpeta NOCHE-2026-12-07, diagnóstico G, fuera del repo) vio en la salida de un comando, al leer HOLDOUT-EXPOSICIONES.md por encargo del consultor, una fila ya commiteada en main que lleva la fecha de un día reservado de mayo de 2026 y las cifras por día del calendario de ese mes.
> - Quién lo vio: ese subagente. No copió nada a ningún fichero; la sesión que lo lanzó no volvió a leerlo; el consultor no lo ha visto.
> - Qué se usa: nada. Ninguna cifra ni ninguna fecha de lo visto entra en ningún fichero, encargo ni decisión.
> - Por qué se declara desde esta rama: el diagnóstico no tenía rama, y el encargo del consultor decía que no dejaba fila; es un error del consultor, que mandó leer ese fichero sin nombrar la fila ni la rama que la escribe.
> No abras ni busques la fila que el subagente vio: para escribir esta no hace falta.
>
> Para la orden de cierre, dos líneas más:
> - Technical Debt: HOLDOUT-EXPOSICIONES.md lleva, en filas que cualquier sesión lee, cifras y fechas de meses reservados ya declaradas, y la guardia no lo cubre; quien lo lee para otra cosa se expone otra vez.
> - ERRORES-RECURRENTES, error del consultor (importa): mandó a un diagnóstico sin rama leer HOLDOUT-EXPOSICIONES.md y escribió que no dejaba fila. Lección, que ya estaba escrita: un diagnóstico sin rama que lea material o declaraciones nombra en su encargo la fila que deja y la rama que la escribe.

### Cómo se aplicó

En su commit propio, con su `make check`, hoy antes de medianoche (la rama aún no estaba entregada):

1. **Copiado tal cual** al final de `docs/encargos/trabajo-recorte-estado-2026-12.md` y aquí.
2. **La fila nueva de `HOLDOUT-EXPOSICIONES.md`**, con fecha de hoy y que nombra esta rama, escrita a
   las 21:08 con los cuatro puntos del añadido (qué pasó, quién lo vio, qué se usa y por qué se
   declara desde esta rama), sin ninguna fecha de día reservado ni ninguna cifra. **No se abrió ni se
   buscó la fila que el subagente vio**: para escribir la nueva solo se leyó la cabecera de la tabla
   (`grep -m1 -A1 '^| Fecha'`) y las filas de esta rama, que la sesión había escrito. Dos columnas
   que el añadido no fija: «Particiones» dice mayo de 2026 sin nombrar la partición (esta rama no la
   busca), y «¿Quema?» queda «sin decidir aquí», para el consultor (ADR-0021).
3. **En el mismo commit, otra fila**, que corrige sin editarla la segunda fila de la rama («escrita
   después, a las 20:55», cuando fue hacia las 20:10; ver F1).
4. **Las dos líneas «Para la orden de cierre»** (la de Technical Debt y la de ERRORES-RECURRENTES)
   no se escriben en esta rama: `docs/runbooks/` está protegido en el contrato y la orden de cierre es
   la que las pide. Van, literales, en «Para la orden de cierre», con lo que pesa la de Technical Debt.

## Estado

EN CURSO: fase 0, F1 y el añadido del consultor hechos; F2 sin commit (ninguna línea sale); sigue la
entrega (F3).
