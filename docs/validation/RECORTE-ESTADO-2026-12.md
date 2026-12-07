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
4. 2026-12-06, hacia las 21:53, en la entrega: `tail`, `grep` y `python -c` en el mismo comando. La
   misma negativa que la 1 y la 2, con la misma forma alternativa; se siguió (dos llamadas).

## Fase 0

Escrita el 2026-12-06 entre las 19:50 y las 20:10 (hora de Lima), durante el `make check` de la
apertura y sin escribir en el repositorio mientras corría: las medidas, con guiones de solo lectura en
la carpeta de trabajo de la sesión, sobre `git show main:PROJECT_STATE.md`. Los números de línea
`:N` son los de `PROJECT_STATE.md` en `main`, que en la rama son los mismos (la apertura solo cambia
la línea de `Current Branch` y la de `Current Feature`, una cada una, y las dos «— ninguna desde el
Archivo 100» de `Completed Features` y `Change Log`, al final; corregido tras el revisor, a2). El encargo no pide PARADA de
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
  suya no se reproduce** (corregido tras el revisor, b2: la primera versión decía que salía del corte
  con el «; » de dentro del paréntesis de HOLDOUT-EXPOSICIONES, y el revisor midió ese corte, de 151
  bytes: ahorra 38 con las dos citas, 59 con la de VISOR-CONSTRUCCION sola y 67 con la de XDIST sola;
  ninguna da 57). Ese corte, además, no vale: deja el inciso abierto y no es final de frase ni de
  inciso (arriba, «Cómo se mide»). Con el corte tras «(calienta abril)», que es el válido más largo,
  y las dos citas literales, 290 → 186; el revisor confirma el 104. El detalle, en F1.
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
| :79 | El EA v3 de R6a.8: la lógica de cuándo escribe vel… | 258 | no | **(e)**: 258 → 117, ahorra 141 (corte antes de «: », 19 bytes de arranque) | `docs/validation/REJILLA-H4.md:614-617` (la copia entera, de la rama que la trajo) |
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
| :79 | 258 | 19 | 117 | 141 | antes de «: » tras «R6a.8» (el único válido de 160 como mucho: la frase siguiente acaba pasados los 160 y la coma no cuenta) | «REJILLA-H4.md, «Para la orden de cierre», 5» | `REJILLA-H4.md:614-617`, la copia entera en el informe cerrado de la rama que la trajo; sigue entera en HISTORIA |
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

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama` y copiar el encargo tal cual | Hecho | `26ad31de`; `docs/encargos/trabajo-recorte-estado-2026-12.md` |
| 2 | Tramo «Carril: guardias y deuda» | Hecho | `contrato.yaml:4`; `make check`: `CONTRATO: … tramo 'Carril: guardias y deuda'` |
| 3 | Tag F40f previsto, no se crea | Hecho | ningún tag en la rama |
| 4 | Si llega el material de julio de 2024, no se toca | No aplica | no llegó durante la rama |
| 5 | Solo parar en las PARADAS; nunca cerrar | Hecho | ninguna PARADA; la rama queda sin cerrar |
| 6 | La BASE, comprobada con git antes del primer commit | Hecho | «La base, comprobada con git al abrir» |
| 7 | Contrato de riesgo bajo, con esas `rutas_permitidas` y todo lo demás protegido | Hecho | `contrato.yaml`; lo que no está permitido ya falla en `contrato_rama.py`, y las carpetas principales van además en `rutas_protegidas` |
| 8 | Objetivo: `PROJECT_STATE.md` en 23.300 bytes o menos | **No alcanzado (D6)** | 24.321 en la rama (≈ 24.169 en `main` tras el cierre, antes de lo que añada la orden); «Tamaño final» |
| 9 | D1: solo Technical Debt y Reglas vivas | Hecho | en PS, respecto de `main`, solo cambian `:79`, `:100` y `:158` y lo de la apertura (F1, comprobación 5); Reglas vivas, sin cambios |
| 10 | D2: (e) a toda línea de más de 200 bytes, sin acortar, que ahorre 60 o más, como margen-pendiente y las posteriores | Hecho | F1: las tres que cumplen con el corte válido más largo; las otras trece, en el inventario con su ahorro |
| 11 | D3: (a)-(d) solo sin duda; niega por defecto; nada se paga | Hecho | F2: ninguna sale; ni código, ni spec, ni documentos fuera del contrato |
| 12 | D4: quién cita cada línea, antes de tocarla | Hecho | columna «quién la cita» del inventario y de F1; ninguna de las tocadas la cita un test ni la hoja de ruta |
| 13 | D5: la línea en blanco de en medio se queda | Hecho | `:108`, intacta |
| 14 | D6: sin llegar, no se fuerza; tamaño y dudosas | Hecho | «Tamaño final» y «Dudosas» |
| 15 | PARADAS (FALSA en la 0.0, un test roto, una negativa sin alternativa) | Ninguna | 0.0 sin FALSA; `make check` en verde en cada commit; las cuatro negativas de la guardia trajeron su forma alternativa, seguida y declarada en el momento |
| 16 | Fase 0: la 0.0, con la skill `fase-cero` y el auditor | Hecho | «0.0 · Afirmaciones del consultor» y «El encargo frente al repo» |
| 17 | El inventario de las dos secciones | Hecho | «Inventario» |
| 18 | La fila de HOLDOUT del día antes del primer `make check` | Hecho | fila del 2026-12-06 de la rama, estadiada en la apertura (`G2:` en el log) |
| 19 | La fase 0 en su commit | Hecho | `afb42474` |
| 20 | F1 en su commit con su `make check` | Hecho | `69432f53` |
| 21 | F2: sin commit si no sale ninguna, y decirlo | Hecho | «F2» |
| 22 | F3: push como `fix/` y la CI de Linux sobre el último commit, con un solo fallo aceptado | Ver «La CI» | «La CI» |
| 23 | El revisor, con el alcance del encargo además del suyo | Ver «Informe del revisor» | «Informe del revisor» |
| 24 | El informe con todo lo que pide | Hecho | este fichero |
| 25 | El uso del plan al abrir y al entregar, pedido a Aleks en un mensaje al final | Pendiente de Aleks | se pide en el mensaje final |
| 26 | Cada día con `make check`, su fila de HOLDOUT que nombre la rama | Hecho | todos los `make check` de la rama, el 2026-12-06 |
| 27 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | al final |
| A1 | Añadido: copiado tal cual al final del encargo y en su sección del informe | Hecho | «Añadido del consultor» |
| A2 | Añadido: commit propio con su `make check`, hoy antes de medianoche | Hecho | `b14598c7`, a las 21:32:26 |
| A3 | Añadido: la fila nueva, con los cuatro puntos y sin fecha de día reservado ni cifra | Hecho | fila del 2026-12-06 escrita a las 21:08 |
| A4 | Añadido: no abrir ni buscar la fila que vio el subagente | Hecho | «Cómo se aplicó», punto 2 |
| A5 | Añadido: las dos líneas para la orden de cierre | Hecho | «Para la orden de cierre», 2 y 3 |

### Desviaciones y errores, declarados

- **Dos horas de la fase 0 mal escritas** (20:55 y 20:57, cuando fue hacia las 20:10), estimadas sin
  mirar el reloj: corregidas en el informe en F1 y en `HOLDOUT-EXPOSICIONES.md` por una fila que
  corrige sin editar (en el commit del añadido).
- **`:100`**: el ahorro (104) no es el del auditor (57); la diferencia es la lectura del corte, y se
  dice en «El encargo frente al repo».
- Nada más hecho de otra forma ni de más.

## Tamaño final

| | bytes |
|---|---|
| `PROJECT_STATE.md` en `main` (dd70e33a) | 24.493 |
| en la rama, tras la apertura | 24.645 |
| en la rama, tras F1 (= al entregar) | **24.321** |
| en `main` tras el cierre, estimado: las cuatro líneas de cabecera como hoy en `main`, sin lo que añada la orden | ≈ 24.169 |
| y con la línea de Technical Debt del añadido (abajo, 2) | ≈ 24.363 (literal, 194) o ≈ 24.415 (con el puntero a su informe, 246) |
| tope (`tests/unit/test_project_state.py`, estrictamente menor) | 25.000 |
| objetivo del encargo | 23.300, **no alcanzado** |

Quedaron con duda, y por eso enteras: `:92` y `:135` («Dudosas»). Las trece de más de 200 bytes que
no cumplen (e) se quedan porque la regla no las alcanza, no por duda (inventario, con su ahorro).

## Para la orden de cierre

1. **La Next Action no cambia** por esta rama (D1), y la hoja de ruta tampoco: la rama no tiene
   entrada `###` propia en «Carril: guardias y deuda».
2. **Technical Debt, la línea del añadido**, literal: «- HOLDOUT-EXPOSICIONES.md lleva, en filas que
   cualquier sesión lee, cifras y fechas de meses reservados ya declaradas, y la guardia no lo cubre;
   quien lo lee para otra cosa se expone otra vez.» Pesa 194 bytes. `docs/state/README.md` pide que
   una deuda nueva entre «con una línea que apunte a su informe»; con «(RECORTE-ESTADO-2026-12.md,
   añadido del consultor)» delante del punto final pesa 246 (y entonces pasaría de 200). Cuál de las
   dos, lo decide la orden.
3. **ERRORES-RECURRENTES, error del consultor (importa)**, literal del añadido: «mandó a un
   diagnóstico sin rama leer HOLDOUT-EXPOSICIONES.md y escribió que no dejaba fila. Lección, que ya
   estaba escrita: un diagnóstico sin rama que lea material o declaraciones nombra en su encargo la
   fila que deja y la rama que la escribe.» Va en la fila de la rama, que escribe `cerrar-rama`.
4. **La fila de HOLDOUT del añadido deja «¿Quema?» sin decidir**: el añadido no lo dice; lo decide el
   consultor (ADR-0021).
5. **H6 del auditor**: `docs/plan/HOJA-DE-RUTA.md:782` cita de Technical Debt «Copia de seguridad de
   las crudas y los WAV: hecha hasta v17», y la línea de PS (`:132`, acortada) ya no lo dice. Venía de
   antes; la arregla la rama que toque la hoja.
6. **Las dos dudosas** (`:92`, el ADR 0087; `:135`, A-35): se quedan; si el consultor decide que el
   número 0087 no se va a usar, `:92` saldría por (c) en otra rama.
7. **El uso del plan** al abrir y al entregar: pendiente de Aleks.
8. Tag previsto: `stable/F40f-recorte-estado-2026-12` (no creado).

## Lo que no se pudo medir o decidir

- Que ninguna línea de menos de 200 bytes esté pagada en parte por una rama que no la sacó (fase 0,
  «Lo que no pude medir»).
- Si la exposición del diagnóstico G quema: no es de esta rama.
- La llegada del material de julio de 2024: no llegó con la rama abierta.

## La CI

| run | commit | resultado |
|---|---|---|
| 47736384860 | `b14598c7` (el añadido; el último commit con cambios en `PROJECT_STATE.md`, `HISTORIA.md`, el encargo y `HOLDOUT-EXPOSICIONES.md`), empujado a las 21:33 como `fix/recorte-estado-2026-12` | `failure` **solo por el fallo aceptado**: `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo` (el nombre `fix/`); «1 failed, 3926 passed, 103 skipped in 435.62s» (`gh run view 47736384860 --log-failed`) |

El commit de esta entrega (el informe con esta sección y el revisor, y la línea de cabecera del
encargo corregida tras el revisor, b3) va también a `fix/recorte-estado-2026-12`; su run, que es el
del último commit, no puede ir dentro de él: va en el mensaje final a Aleks y en el registro del
cierre.

## Informe del revisor

El subagente `revisor`, lanzado a las 21:34 sobre `b14598c7` más las secciones de la entrega aún sin
commitear, y de vuelta hacia las 21:53, con el alcance de F3 del encargo además del suyo. Pegado tal
cual, citado con «> »; ninguna retirada (no cita ningún tramo no citable).

> ## Informe del revisor · trabajo/recorte-estado-2026-12 · 2026-12-06
>
> Revisado sobre HEAD = b14598c7, más el árbol de trabajo: las secciones de la entrega, todavía sin commitear, en `docs/validation/RECORTE-ESTADO-2026-12.md`. Base: `git merge-base main HEAD` = dd70e33a. La rama cambia seis ficheros y todos están dentro del contrato.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 0 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | menor | La copia entera de `:79` que hace REJILLA-H4.md se cita como `:614-616`, pero ocupa `:614-617`: la línea 617 es «de cierre», 5).»». | `sed -n '614,617p' docs/validation/REJILLA-H4.md`. La cita está en el informe, en `:152` y en `:301`. |
> | a2 | menor | La fase 0 dice que la apertura «solo cambia la línea de `Current Branch` y la de `Current Feature`, una cada una». También cambia las dos líneas «— ninguna desde el Archivo 100» (`Completed Features` y `Change Log`), como dice el propio informe en la comprobación (5) de F1. Las dos líneas son de la cabecera y no mueven ninguna numeración, así que la conclusión (los `:N` de main valen en la rama) se mantiene. | Informe `:53-54` frente a `:320-321`. `git diff main...HEAD -- PROJECT_STATE.md` da cinco hunks: `:7`, `:10`, `:79`, `:100` y `:158`, más `:174` y `:178`. |
>
> Comprobado sin hallazgos:
> 1. **El contrato.**
>    - `uv run python scripts/contrato_rama.py` (exit 0) dice, tal cual: «CONTRATO: 6 ficheros dentro del contrato de trabajo/recorte-estado-2026-12 (riesgo bajo, artefacto docs/validation/RECORTE-ESTADO-2026-12.md, tramo 'Carril: guardias y deuda', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-06 para trabajo/recorte-estado-2026-12, estadiada».
>    - `uv run botsito state check`: «OK: rama 'trabajo/recorte-estado-2026-12' …», exit 0.
>    - Los seis ficheros de test, con `-p no:cacheprovider`: 79 passed, exit 0. Son un superconjunto de la comprobación 2 del contrato.
>    - `make check` no lo ejecuté. Su evidencia es `make-check.log` de las 21:32: «4024 passed, 6 xfailed in 1337.42s», «SELLO: make check en verde sobre el arbol 1a77204ac23a…», que es `b14598c7^{tree}`, y «PICO DE MEMORIA … 580 MiB en `test`».
> 2. **Trailers `Fuente:`.** Ningún commit de la rama toca `knowledge/spec/` ni `knowledge/cases/`: `git log … -- knowledge/spec knowledge/cases` sale vacío.
> 3. **Holdout.** Nada bajo `knowledge/` cambia. El informe no declara haber leído ningún libro, imagen, fotograma ni transcripción. Las filas de HOLDOUT del día existen.
> 4. **Regímenes de cambio.** No hay cambios en `knowledge/evidence/`, `knowledge/feedback/`, `data/manifests/`, `knowledge/corpus/` ni `libros.yaml`. HOLDOUT-EXPOSICIONES.md solo añade: numstat 4/0.
> 5. **Ambigüedades y ADR.** Ninguna ambigüedad cambia y no hay ADR nuevo ni cambiado.
> 6. **Informes cerrados.** Ningún informe de main se edita.
> 7. **HISTORIA solo se amplía.** HEAD empieza byte a byte por la de main. La apertura añade 181 líneas y quita 0, F1 añade 16 y quita 0. El disco es igual a HEAD. El Archivo 100 contiene `main:PROJECT_STATE.md` entero.
> 8. **Citas del informe, contrastadas con su fuente.** Las once casan:
>    - `tests/unit/test_project_state.py:21`, `:52` y `:50-55`;
>    - `tests/unit/test_historia.py:24-46`;
>    - `knowledge/spec/strategy_spec.yaml:2093` («lo pregunta A-31»);
>    - `knowledge/corpus/libros.yaml:15`;
>    - `pyproject.toml:28` (pytest-xdist en dev; el `Makefile` no nombra xdist);
>    - `CLAUDE.md:81-82` y `:92-93`;
>    - `docs/plan/HOJA-DE-RUTA.md:782`;
>    - `XDIST-MAKE-CHECK.md:534` y `:538`;
>    - `ADR-0092:171`;
>    - `PREPARACION-JULIO-2024.md:419`;
>    - `MARGEN-PENDIENTE.md:303`, el precedente de `:130`.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 1 importa, 2 menor. Requisitos: 31 hechos, 3 parciales, 2 no hechos (uno, el objetivo de 23.300, cubierto por D6 y declarado).
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Abrir con `abrir-rama` y copiar el encargo tal cual | Hecho | Commit `26ad31de` con el fichero del encargo. «Tal cual» no lo puedo comparar: no tengo el mensaje original. |
> | 2 | Tramo «Carril: guardias y deuda» | Hecho | `contrato.yaml:4` y la salida de `contrato_rama.py`. |
> | 3 | Tag F40f previsto, sin crearlo | Hecho | `git tag -l 'stable/F40f*' \| wc -l` da 0. |
> | 4 | El material de julio de 2024 no se toca | Hecho | `git diff --name-status main...HEAD` da 6 ficheros, todos del contrato. |
> | 5 | Nunca cerrar | Hecho | `main` y `origin/main` siguen en dd70e33a. |
> | 6 | Base comprobada antes del primer commit | Hecho | Informe `:13-25`. Reconfirmado: `main` = `origin/main` = dd70e33a; `stable/F40e…^{commit}` = `main^1` = 8644d110; `gh run view 47721736680` da `success` sobre dd70e33a en `main`. |
> | 7 | Contrato de riesgo bajo con esas `rutas_permitidas` | Hecho | `contrato.yaml:2` y `:5-10`. |
> | 8 | Objetivo: ≤ 23.300 bytes | No hecho (D6, declarado) | `git cat-file -s HEAD:PROJECT_STATE.md` = 24321. |
> | 9 | D1: solo Technical Debt y Reglas vivas, más lo de `abrir-rama` | Hecho | El diff solo toca `:7`, `:10` (Branch, Feature), `:79`, `:100`, `:158` y `:174`, `:178` (Archivo 99 → 100). `abrir-rama/SKILL.md:84-85` manda esas cuatro de cabecera. Reglas vivas no cambia. |
> | 10 | D2: (e) a toda línea de más de 200 bytes sin acortar que ahorre 60 o más | Hecho | Ver «Alcance F3», punto 2 y cifras. |
> | 11 | D2: hacerlo como `margen-pendiente` y las ramas posteriores | Hecho | El bloque nuevo tiene la misma forma que el de `dieta-estado` (`HISTORIA.md:18130-18145`): línea entera y debajo «  Queda en PROJECT_STATE: …». |
> | 12 | D3: (a)-(d) solo sin duda; niega por defecto | Hecho (no sale ninguna) | Ver «Alcance F3», punto 3. |
> | 13 | D3: no se paga deuda ni se toca código, spec o documentos fuera del contrato | Hecho | Solo cambian los 6 ficheros del contrato. |
> | 14 | D4: quién cita cada línea, y que la cita en un test o en la hoja siga casando | Hecho | Mi búsqueda de los 40 primeros caracteres (con y sin acentos graves) en `tests/**/*.py`, `HOJA-DE-RUTA.md`, `docs/runbooks/*.md` y `CLAUDE.md` (234 ficheros) da un solo acierto: `:132` en la hoja. En los tres últimos informes salen `:79` (REJILLA-H4), `:156` (LIMPIEZA-TESTS-CI, 4 veces) y `:159` (PREPARACION-JULIO-2024). Coincide con la columna del inventario. Ninguna línea tocada la cita un test ni la hoja. |
> | 15 | D5: la línea en blanco se queda | Hecho | `:108` no aparece en el diff. |
> | 16 | D6: tamaño y dudosas | Hecho | Informe, «Tamaño final» y «Dudosas». |
> | 17 | PARADAS solo en sus casos; negativa con alternativa seguida y declarada | Hecho | Tres negativas, en el informe `:31-46`. Ningún test roto: 79 passed y el log de b14598c7. |
> | 18 | Fase 0 con `fase-cero` y `auditor-encargo` | Hecho | Informe `:80-124`. El informe del auditor no está en el repo. |
> | 19 | La 0.0: seis afirmaciones con veredicto y evidencia | Hecho | Remedido: Technical Debt 14.489, Next Action 5.050 (828 + 4.222), Known Ambiguities 1.947, Reglas vivas 1.615; 16 líneas de más de 200 bytes sin la marca; 11 acortadas de más de 200. |
> | 20 | Inventario de las dos secciones | Hecho | Informe `:142-248`. |
> | 21 | Fila de HOLDOUT del día antes del primer `make check`, por recuento y sin fechas | Hecho | Fila añadida en `26ad31de` (`git diff --numstat main 26ad31de` da 1/0). Su texto solo da meses. |
> | 22 | La fase 0 en su commit | Hecho | `afb42474`. |
> | 23 | F1 en su commit con su `make check` | Hecho | `69432f53` (los hooks exigen el sello). |
> | 24 | F2 sin commit si no sale ninguna, y decirlo | Hecho | Informe `:326-332`. |
> | 25 | F3: push como `fix/recorte-estado-2026-12` | Hecho | `git ls-remote --heads origin` da `b14598c7… refs/heads/fix/recorte-estado-2026-12`. |
> | 26 | F3: CI de Linux sobre el último commit, con un solo fallo aceptado | Parcial | Run 47736384860 sobre b14598c7: «1 failed, 3926 passed, 103 skipped», y el único FAILED es `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`. «La CI» (informe `:464-466`) sigue sin escribir, y el commit de entrega será posterior a b14598c7. |
> | 27 | El revisor con el alcance del encargo | Hecho | Este informe. |
> | 28 | El informe con todo lo que pide el encargo | Parcial | Faltan «La CI» y «Informe del revisor»: siguen como marcadores (`:464-470`). |
> | 29 | Uso del plan, pedido a Aleks al final | Parcial | Declarado «Pendiente de Aleks» (`:400`, `:454`). |
> | 30 | Cada día con `make check`, su fila de HOLDOUT con la rama | Hecho | Cuatro filas del 2026-12-06 que nombran la rama. |
> | 31 | Terminar con «Rama lista para revisión, NO cerrada.» | No hecho (todavía) | `grep -n "Rama lista para revisi"` solo encuentra la fila 27 de la tabla (`:402`). El informe acaba en «## Estado» EN CURSO (`:472-475`). |
> | A1 | Añadido copiado tal cual al final del encargo y en su sección del informe | Hecho | Encargo `:57-70` e informe `:339-352` son iguales byte a byte (14 líneas, sin CR). |
> | A2 | Añadido en commit propio con `make check`, hoy antes de medianoche | Hecho | `b14598c7` a las 21:32:26 toca solo el encargo, HOLDOUT y el informe. SELLO sobre su árbol. |
> | A3 | Fila nueva: fecha de hoy, nombra la rama, cuatro puntos, sin fecha de día reservado ni cifra | Hecho | `git diff -U0 main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md \| grep '^+'`, fila 3. Solo trae horas, «2026-12-06», la carpeta «NOCHE-2026-12-07» del propio añadido y «mayo de 2026» como mes. Ningún día reservado ni ninguna cifra. |
> | A4 | No abrir ni buscar la fila que vio el subagente | Hecho, según el informe | El `grep -m1 -A1 '^| Fecha'` declarado imprime la cabecera y la línea `\|---\|---\|…`, ninguna fila (lo comprobé con los 12 primeros caracteres de la segunda línea). |
> | A5 | Las dos líneas para la orden de cierre | Hecho | Informe `:437-446`, literales del añadido. Los 194 y 246 bytes, remedidos. |
>
> **Alcance F3 del encargo**
> 1. **Todo lo que se acortó está entero y literal en HISTORIA.**
>    - Las tres líneas de `main` (`:79`, `:100`, `:158`), con su `\n`, están en el bloque «# Technical Debt ACORTADA · sale de PROJECT_STATE.md en trabajo/recorte-estado-2026-12 (2026-12-06)».
>    - Cada «  Queda en PROJECT_STATE: » coincide con la línea de HEAD.
>    - El bloque es lo último del fichero: 1.833 bytes, más el salto que lo separa, 1.834, como dice el informe.
> 2. **Los cortes.**
>    - Cada arranque es prefijo literal de su línea de main: 19, 85 y 58 bytes, todos ≤ 160. Lo que sigue en main es «: la l…», « en cada mak…» y «: MASTER_PLA…».
>    - `R6a.8`, `test_preparar_a35.py` y `trabajo/limpieza-tests-ci` quedan enteros.
>    - Enumeré todos los cortes válidos de ≤ 160 bytes («. », «; », «: » o «)» de nivel 0; fuera de acentos graves; sin paréntesis abierto). En `:79` y `:158` hay uno solo y en `:100` el único es el 85. El «; » de 151 en `:100` está dentro de un paréntesis. Ninguna de las 27 acortadas de main deja un paréntesis abierto, así que la afirmación del informe `:66` se sostiene.
>    - Las otras 13 líneas de más de 200 bytes dan exactamente los ahorros del inventario: `:78` 58, `:103` 29, `:106` 6, `:109` 37 (55 sin la cita, que no lleva sección), `:110` 27, `:111` 46, `:140` 47, `:141` 12, `:142` 11, `:152` 44, `:154` 49. `:122` y `:139` no tienen ningún corte válido de ≤ 160. Ninguna llega a 60 con ninguna lectura.
> 3. **Ninguna línea sale por (a)-(d) y las negativas son ciertas:**
>    - `:92`: no existe `docs/adr/0087*`; el listado salta de 0086 a 0088.
>    - `:94`: la nota sigue en `strategy_spec.yaml:2093`.
>    - `:98`: `grep -ci "diagn|mes anterior"` en VISOR-DIAS.md da 0.
>    - `:101`: xdist sigue en dev.
>    - `:104`: el docstring sigue en `freno.py:7-8`.
>    - `:130`: precedente en `MARGEN-PENDIENTE.md:303`.
>    - `:133` y `:134`: `grep -c "v2[23]"` en `cuarentena.py` da 0.
>    - `:135`: la entrada F (`PROJECT_STATE.md:28`) no trae el 2026-12-01 ni R4.6.
>    - `:149`: el lint de `Makefile:36-37` es `src tests scripts .claude/hooks`, sin los anexos.
>    - `:153`: `libros.yaml` solo nombra septiembre en el comentario de `:15`.
>    - `:156`: `tools/mql5/ExportarTicksFTMO.mq5` no cambia desde `958ffec3`.
>    - `:168`: la tercera regla no vive en CLAUDE.md.
>
>    No encontré ninguna línea que cumpla sin duda. Las negativas genéricas («≤ 200 bytes; sin evidencia…») solo las comprobé por muestreo (ver abajo).
> 4. **Fuera de las dos secciones**, solo cambian las cuatro líneas de cabecera de `abrir-rama` (fila 9).
>
> Cifras: main 24.493; apertura 24.645 (`26ad31de`); F1 24.321 (`69432f53` y HEAD, igual en disco). Los ahorros 141 + 104 + 79 = 324 y la diferencia de 152 con main cuadran. Las derivadas también: ≈ 24.169, ≈ 1.021 y ≈ 869, margen 830, y los 506 y 354 con el «estrictamente menor».
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | La fila 27 de «El encargo, punto por punto» dice «Hecho \| al final» para «Terminar con «Rama lista para revisión, NO cerrada.»», y el informe no termina así. La frase solo aparece en esa fila. La fila no puede decir «Hecho» antes de que lo esté. Si el commit final no acaba con la frase, esto pasa a bloquear. | `grep -n "Rama lista para revisi" docs/validation/RECORTE-ESTADO-2026-12.md` da solo `402:` (la tabla). `:472-475` es «## Estado / EN CURSO: …». |
> | b2 | menor | Remedí el corte que el informe atribuye al auditor y no sale su 57. El informe explica el 57 de `:100` así: «la suya sale de otro corte: el más largo que admite un «; » dentro del paréntesis». Ese corte, el de 151 bytes, con las dos citas ahorra 38; con solo VISOR-CONSTRUCCION, 59; con solo XDIST, 67. El 104 del informe sí lo confirmo. Lo que no se sostiene es la explicación del 57; mejor decir que la cifra del auditor no se reproduce. | Informe `:104-108`. Lo medí con `uv run python -c` sobre `git show main:PROJECT_STATE.md`: «100 151 'VISOR-CONSTRUCCION.md §4.3; XDIST-MAKE-CHECK.md' 290 -> 252 ahorra 38». |
> | b3 | menor | Hay dos versiones de cuándo llegó el añadido. El encargo dice «con la rama abierta (F1 en su `make check`)» y el informe, «con F1 ya aplicada y sus tests sueltos en marcha». | Encargo `:54` frente a informe `:336-337`. |
>
> ### Lo que no pude comprobar
> - **El encargo frente a los mensajes de Aleks.** Que la parte original del encargo y el añadido sean literalmente lo que Aleks escribió: no tengo esos mensajes. Solo comparé entre sí las dos copias del añadido, que son idénticas.
> - **El informe del auditor.** Sus 30 afirmaciones (22, 0, 8), sus 11 herencias y cómo calculó su 57: no está en el repo.
> - **El `make check` de la apertura.** 27 min 14 s, 572 MiB y SELLO f8d0dfe7: `make-check.log` ya es el de b14598c7. Solo comprobé que f8d0dfe7 es el árbol de `26ad31de`.
> - **Qué ejecutó la sesión al escribir la fila del añadido.** Que no abriera la fila que vio el subagente lo sostiene solo su declaración. Lo único que comprobé es lo que imprime el grep declarado.
> - **Las negativas genéricas del inventario.** Unas 40 líneas con «≤ 200 bytes; sin evidencia de pagada…»: comprobar el pago de cada una exige leer código línea a línea. Muestreé `:115` (el guion existe), `:118` y `:123` (el código que nombran existe) y `:149`. «Niega por defecto» cubre el resto.
> - **El commit de entrega.** Todavía no existe, así que no hay su `make check` ni su CI. El encargo pide la CI «sobre el último commit». Ese commit tendrá que decir de qué commit es la CI que recoge (hoy, 47736384860 sobre b14598c7) y, si se empuja, verificar la suya.
> - **Las demás filas de HOLDOUT-EXPOSICIONES.md.** No las leí, por orden expresa. Solo vi las 4 de la rama y la cabecera.
> - **Lo que la rama no escribe.** La línea de Technical Debt y la fila de ERRORES-RECURRENTES del añadido son de la orden de cierre.
>
> ### Comandos ejecutados
> 1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 2. Read del encargo, de `contrato.yaml` y del informe.
> 3. `git diff main...HEAD -- PROJECT_STATE.md`; `git diff --name-status main...HEAD`
> 4. Grep y Read de `docs/state/README.md` (`:55-104`).
> 5. `git diff --numstat main...HEAD`; `git diff main...HEAD -- docs/state/HISTORIA.md | grep -n …` y `| sed -n '180,215p'`
> 6. `git diff -U0 main...HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md | grep '^+' | grep -v '^+++'`
> 7. `wc -l` y `sed -n '1,80p' .claude/hooks/solo_lectura.py`
> 8. `uv run python -c` (tamaños y cabeceras de sección de PS en main, HEAD y disco)
> 9. `git cat-file -s` de PS en 26ad31de, afb42474, 69432f53 y b14598c7
> 10. `uv run python -c` (bytes, prefijo y cola de `:79`, `:100`, `:158`)
> 11. `uv run python -c` (cortes válidos de las 16 líneas de más de 200 bytes)
> 12. `uv run python -c` (texto de las 13 no acortadas)
> 13. `uv run python -c` (ahorros con cada cita, y variantes del corte 151 de `:100`)
> 14. `uv run python -c` sobre HISTORIA con argumentos compuestos. **Negado por la guardia** («`git show` con un argumento que se construye al ejecutarse»). Seguí su alternativa: rutas literales.
> 15. `uv run python -c` (HISTORIA solo se amplía, Archivo 100, líneas literales del bloque)
> 16. `git cat-file -s` de HISTORIA en main y en los cuatro commits
> 17. `uv run python scripts/contrato_rama.py`
> 18. `uv run botsito state check`
> 19. `uv run pytest <los seis ficheros> -q -p no:cacheprovider | tail -5`
> 20. El mismo pytest con `-rA | grep -cE "^PASSED"` (79, exit 0). Lo pasó a segundo plano el propio Claude Code.
> 21. `grep -nE "SELLO|PICO DE MEMORIA|…" make-check.log | tail -15; ls -l make-check.log`
> 22. `git rev-parse` de los cuatro árboles; `git log --format='%h %ad %s' main..HEAD`
> 23. `git log … -- knowledge/spec knowledge/cases | wc -l`; `git diff --name-status … -- knowledge/ data/manifests/ docs/adr/ src/ tests/ | wc -l`; `git status --short --untracked-files=all`
> 24. `git diff --stat HEAD -- <informe>`, y las líneas quitadas
> 25. `uv run python -c` (las dos copias del añadido comparadas, y los CR)
> 26. `git log` y `git diff --numstat` del encargo y de HOLDOUT por commit
> 27. Read de la salida de la tarea de fondo
> 28. `grep -m1 '^| Fecha' …HOLDOUT…` y `grep -m1 -A1 '^| Fecha' … | tail -1 | cut -c1-12`
> 29. `sed` de `test_project_state.py:21,50-55` y de `test_historia.py:24-46`
> 30. `sed`/`grep` de `strategy_spec.yaml:2093`, `libros.yaml:15`, `pyproject.toml:26-30`, `Makefile` (xdist), `CLAUDE.md:81-82,92-93` y `freno.py:7-8`
> 31. `git show main:PROJECT_STATE.md | sed -n` (líneas del inventario)
> 32. Comando compuesto con `git ls-files`. **Negado por la guardia** (ADR-0088: `git ls-files` sin ruta lista el holdout). Seguí su alternativa: ruta literal.
> 33. Los `grep -c` de VISOR-DIAS.md, `cuarentena.py` y `Makefile` (anexos); `ls docs/adr | grep 008[6-8]`
> 34. `git ls-files mql5 | grep -i exportarticks` (vacío); Glob `**/ExportarTicksFTMO*`
> 35. `git log … -- tools/mql5/ExportarTicksFTMO.mq5`
> 36. `grep -ni sept knowledge/corpus/libros.yaml`
> 37. `git show main:PROJECT_STATE.md | grep -n "A-35"` y la cola de `:28`
> 38. `sed` de `XDIST-MAKE-CHECK.md:532-538`, `PREPARACION-JULIO-2024.md:419`, `HOJA-DE-RUTA.md:782`, `ADR-0092:171`, `ADR-0082:31` y `REJILLA-H4.md:614-617`; `grep -c` en LIMPIEZA-TESTS-CI.md
> 39. `grep -c` y `grep -o … | wc -l` de `:156` en LIMPIEZA-TESTS-CI.md
> 40. `grep -rnF` de las tres líneas acortadas en tests, docs/plan, docs/runbooks, CLAUDE.md y docs/validation
> 41. `grep -n "^# Technical Debt ACORTADA" docs/state/HISTORIA.md`; Read de `HISTORIA.md:18130-18145`
> 42. `uv run python -c` (búsqueda D4 en tests, la hoja, runbooks y CLAUDE.md)
> 43. `uv run python -c` (búsqueda D4 en los tres últimos informes)
> 44. `git tag -l 'stable/F40f*' | wc -l`; `git rev-parse main origin/main <tag>^{commit} main^1`; `git ls-remote --heads origin`
> 45. `grep -c "Rama lista para revisi"`; `git show --stat` de b14598c7 y 69432f53
> 46. `grep -n "Rama lista para revisi" <informe>`
> 47. `grep -c recorte-estado` y `grep -n "Carril: guardias y deuda"` en HOJA-DE-RUTA.md
> 48. `grep -n "apunte a su informe"` en README y RITUAL; `uv run python -c` (secciones de PS, acortadas de más de 200, 194/246 bytes)
> 49. `uv run python -c` (Pendientes heredados, 828/4.222)
> 50. `git log --format='=== %h%n%B' main..HEAD`
> 51. `gh run list --branch fix/recorte-estado-2026-12 --limit 3 --json …`
> 52. `gh run view 47736384860 --log-failed | grep -E …`
> 53. `gh run view 47736384860 --json jobs --jq …`. **Negado por la guardia** (consulta de CI con `select`). Seguí su alternativa: consulta suelta.
> 54. `gh run view 47736384860`
> 55. `git show main:PROJECT_STATE.md | sed -n '130p;149p;168p;…'`; `grep` de lint en `Makefile` y de ruff en `pyproject.toml`
> 56. `grep -n "0.h.1|PROPUESTA NO ADMITE" MARGEN-PENDIENTE.md`
> 57. `ls scripts/v5_criterio.py`; `sed` de PS `:118,123,126,146,157`
> 58. `grep -rln "def lectura_de_velas|cobertura_material" src | head -5`
> 59. `uv run python -c` (ninguna acortada de main deja un paréntesis abierto)
> 60. `git diff --numstat` de HISTORIA en la apertura y en F1
> 61. `git diff 69432f53 b14598c7 -- <informe>`, las líneas cambiadas sin la cita
> 62. `grep -lE "dias_de_mercado|…"` en los seis tests; `gh run view 47721736680 --json headSha,conclusion,headBranch`
> 63. `grep -nE … tests/unit/test_hoja_de_ruta.py` (el acierto era «revisor», no velas)
>
> ### Lo que leyó el revisor (para su fila de HOLDOUT-EXPOSICIONES)
> Solo documentos, código y metadatos del repo y de la CI:
> - `PROJECT_STATE.md` (main, HEAD y disco) y `docs/state/HISTORIA.md` (lo que añade la rama, por `git show`, y Read de `:18130-18145`);
> - `docs/state/README.md`, el informe, el encargo, `contrato.yaml` y `make-check.log` (grep);
> - la cabecera de `.claude/hooks/solo_lectura.py` y `.claude/skills/abrir-rama/SKILL.md` (grep);
> - tramos citados de tests, `strategy_spec.yaml`, `libros.yaml` (un comentario), `pyproject.toml`, `Makefile`, `CLAUDE.md`, `freno.py`, `cuarentena.py` (grep -c), ADR-0082 y ADR-0092, la hoja de ruta, y los informes XDIST-MAKE-CHECK, REJILLA-H4, PREPARACION-JULIO-2024, LIMPIEZA-TESTS-CI y MARGEN-PENDIENTE;
> - `git log` de `tools/mql5/ExportarTicksFTMO.mq5`;
> - una búsqueda de prefijos en `tests/**/*.py`, `docs/runbooks/*.md`, `CLAUDE.md` y la hoja;
> - `gh run view` de los runs 47736384860 y 47721736680.
>
> De `HOLDOUT-EXPOSICIONES.md` leí solo las 4 filas de esta rama (`git diff -U0 … | grep '^+'`), la cabecera de la tabla y los 12 primeros caracteres de la línea separadora. Ninguna otra fila.
>
> Ejecuté `state check`, `contrato_rama.py` y seis ficheros de test, que no leen velas (lo comprobé con grep).
>
> Ningún libro, transcripción, fotograma ni imagen; nada de `corpus/`, `data/` ni `knowledge/cases/**`; ninguna llamada a `casos_reservados`. Exposición: ninguna.

### Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | menor | **Arreglado.** La cita de la copia de `:79` es ahora `REJILLA-H4.md:614-617`, en el inventario y en la tabla de F1. |
| a2 | menor | **Arreglado.** La frase de la fase 0 nombra también las dos líneas «— ninguna desde el Archivo 100» de `Completed Features` y `Change Log`. |
| b1 | importa | **Arreglado.** El informe termina con «Rama lista para revisión, NO cerrada.», y la fila 27 ya es cierta. |
| b2 | menor | **Arreglado.** «El encargo frente al repo» dice ahora que el 57 del auditor no se reproduce, con las cifras del revisor para el corte de 151 bytes (38, 59 y 67), y que el revisor confirma el 104. |
| b3 | menor | **Arreglado.** La línea de cabecera del añadido en el encargo, que es de la sesión y no del texto copiado, dice ahora «F1 aplicada, con sus tests sueltos en marcha y antes de su `make check`», como el informe. El texto citado del consultor no cambia. |

Las filas que el revisor deja en «Parcial» (26, 28 y 29): la 26 y la 28 quedan cumplidas con este
commit («La CI» y este informe; el run del último commit, en el mensaje final); la 29, el uso del
plan, es un dato de Aleks y se pide en el mensaje final. Lo que el revisor leyó lo declara su fila
de `HOLDOUT-EXPOSICIONES.md` del día, en este mismo commit.

## Orden de cierre del consultor (2026-12-06, 23:05 de Lima)

Llegó a las 23:12 del reloj de la máquina. Copiada tal cual (también al final del encargo):

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de trabajo/recorte-estado-2026-12 (consultor, 2026-12-06, 23:05 de Lima; pasada por auditor independiente). Revisada en fix/recorte-estado-2026-12 (d9a238b5): aprobada. Tag: stable/F40f-recorte-estado-2026-12; comprueba antes que no existe ni en local ni en origin. Cópiala tal cual al final del encargo y a su sección del informe.
>
> Decisiones del consultor
> 1. El objetivo de 23.300 bytes no se alcanzó y se acepta: las reglas (a)-(e) daban 324 bytes y D6 prohibía forzar. No se recorta nada más en esta rama.
> 2. La exposición del diagnóstico G NO quema ninguna partición más. Lo visto es un agregado por día ya declarado, de la clase que ADR-0021 puntos 2 y 5 ya juzgó; no es ninguna decisión del trader, no se copió y nada se usa. No cambia nada de lo que ADR posteriores ya decidieron sobre aquella exposición. Lo decide el consultor (ADR-0072 §1: decide lo técnico) y lo ratifica Aleks al dar esta orden.
> 3. Las dos dudosas (:92, el ADR 0087; :135, A-35) se quedan como están.
> 4. H6 del auditor de la fase 0 (HOJA-DE-RUTA.md:782) no se toca aquí: lo arregla la rama que toque la hoja.
>
> PASO 1 · un commit previo en la rama, con su make check, su push a fix/ y su CI (único fallo aceptado: test_state_check_ok_on_real_repo)
> HOLDOUT-EXPOSICIONES.md, dos filas nuevas con la fecha del reloj de la máquina al escribirlas, que nombren la rama, sin ninguna fecha de día reservado ni cifra:
> a) Completa, sin editarla, la fila del añadido del 2026-12-06: «¿Quema?» queda decidido con el texto del punto 2.
> b) Una exposición nueva del 2026-12-06, hacia las 23:00 de Lima: el auditor independiente del consultor (subagente de solo lectura, sobre un clon fuera de la carpeta de Aleks), al comprobar esta orden por encargo del consultor, vio en la sección «Problema que resuelve» de ADR-0021 cifras por día de mayo de 2026 con sus fechas, y en ADR-0037 §6 la fecha de un día reservado. Quién lo vio: ese auditor; no copió nada, el consultor no lo ha visto. Qué se usa: nada. ¿Quema?: no, por lo mismo que el punto 2. Es error del consultor: mandó leer esos ADR sin saber qué llevan. Si esta fila se escribe ya el día 7, dice que declara lo del 6.
> No abras esas secciones de ADR-0021 ni de ADR-0037, ni la fila que vio el subagente del diagnóstico G: para escribir las filas no hace falta.
> Informe y encargo: esta orden, copiada; y el uso del plan: al abrir no se midió (última medida del día, 17:44: semana 25 %, sesión 26 %, Fable 30 %); al entregar, lo que Aleks escriba debajo de esta orden, y si no escribe nada, «no medido».
>
> EL RELOJ. La fila del día la mira make check con la fecha local. Si el PASO 1 se sella pasada la medianoche, lleva además la fila del 2026-12-07 (los make check del día) en ese mismo commit. Y si el PASO 1 quedó commiteado el día 6 y el cierre se hace el 7, antes del chore(cierre) va un commit propio con la fila del 7 (RITUAL.md, «Antes del merge: la fila de HOLDOUT del día»), porque el chore(cierre) no admite ese fichero.
>
> PASO 2 · chore(cierre), con /cerrar-rama cuando Aleks lo escriba
> - Sale contrato.yaml y entra el registro del cierre en HISTORIA: los commits de la rama, los runs de la CI de fix/ (47736384860, 47742727468 y el del PASO 1) y las filas de HOLDOUT de la rama.
> - PROJECT_STATE.md entra en este commit (git add expreso; precedente: el chore(cierre) de F40e), con una línea nueva en Technical Debt, literal:
>   - HOLDOUT-EXPOSICIONES.md, ADR-0021 y ADR-0037 llevan cifras y fechas de días reservados que cualquier sesión lee, y la guardia no lo cubre (RECORTE-ESTADO-2026-12.md, orden de cierre).
>   Antes del commit, wc -c PROJECT_STATE.md por debajo de 25.000. Nada a Completed Features ni a Change Log.
> - Next Action y hoja de ruta: no cambian.
> - ERRORES-RECURRENTES, fila de la rama. El revisor: nada que el consultor encontrara después. Errores del consultor:
>   a) (importa) mandó a un diagnóstico sin rama leer HOLDOUT-EXPOSICIONES.md y escribió que no dejaba fila. Lección, que ya estaba escrita: un diagnóstico sin rama que lea material o declaraciones nombra en su encargo la fila que deja y la rama que la escribe.
>   b) (importa) dos horas y media después repitió el patrón: mandó a su auditor leer ADR-0021 y los ADR que lo citan sin saber que llevan cifras y fechas de días reservados. Lección: antes de mandar a un subagente a un documento que trata del holdout, el encargo nombra las secciones que puede leer; ADR-0021 se lee solo en «Decision».
>   c) (importa) fijó el objetivo de 23.300 bytes sin medir cuánto daban los criterios que el propio encargo permitía; daban 324. Lección: un objetivo numérico de un encargo se mide contra sus propias reglas antes de escribirlo.
>   d) (menor) el añadido no decía si la exposición quema, y ADR-0021 punto 4 lo pide en la misma fila; y la fila citó ADR-0021 para «lo decide el consultor», que ese ADR no dice.
>   Afirmaciones FALSAS de la 0.0: ninguna.
> - Al final se borran la rama local y fix/recorte-estado-2026-12.
>
> Informe final: sha de main, tag, run de la CI de main, ramas que quedan y tamaño de PROJECT_STATE.

### El PASO 1, aplicado

- **El tag** `stable/F40f-recorte-estado-2026-12` no existe: `git tag -l 'stable/F40f*'` y `git
  ls-remote --tags origin 'stable/F40f*'` salen vacíos (23:12).
- **Las dos filas de `HOLDOUT-EXPOSICIONES.md`**, con la fecha del reloj de la máquina al escribirlas
  (2026-12-06), que nombran la rama, sin ninguna fecha de día reservado ni cifra: (a) completa, sin
  editarla, la fila del añadido, con «¿Quema?» decidido con el texto del punto 2; (b) la exposición
  del auditor independiente del consultor, hacia las 23:00. **No se abrieron** «Problema que
  resuelve» de ADR-0021, ni ADR-0037 §6, ni la fila que vio el subagente del diagnóstico G.
- **Una corrección mía, por el punto d) de los errores del consultor**: la cita «(ADR-0021)» para
  «lo decide el consultor», en la columna «¿Quema?» de la fila del añadido y en este informe
  («Cómo se aplicó», punto 2, y «Para la orden de cierre», punto 4), la puse yo, no el añadido; ese
  ADR no lo dice. La fila (a) no la repite: cita la orden (ADR-0072 §1). El texto de arriba no se
  reescribe.
- **El uso del plan**: al abrir, no se midió (última medida del día, a las 17:44: semana 25 %,
  sesión 26 %, Fable 30 %); al entregar, **no medido** (Aleks no escribió nada debajo de la orden).
- **El reloj**: el PASO 1 se commitea el 2026-12-06 si su `make check` sella antes de medianoche; si
  sella pasada, lleva también la fila del 2026-12-07. Si el cierre se hace el 7, antes del
  `chore(cierre)` va un commit propio con la fila del 7.

## Estado

Revisada y aprobada por el consultor (orden de cierre del 2026-12-06, 23:05). PASO 1 en su
commit propio; el PASO 2, el cierre, cuando Aleks escriba `/cerrar-rama`. Nunca se cerró sin la orden.

Rama lista para revisión, NO cerrada.
