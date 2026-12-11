# RESTOS-DE-TEXTOS · Los huecos que se conocen en los textos de trabajo/textos-de-infraestructura

> PLANTILLA: informe de la rama `trabajo/restos-de-textos`. Estado: el de `## Estado`, al final. La
> base, la 0.0, el inventario, las deudas, el auditor-encargo, lo hecho con sus sha, el test con su
> rojo, la tabla de coherencia, «El encargo, punto por punto», las negativas de la guardia, las
> desviaciones, «Lo que no pude medir», «Para Aleks», «Para la orden de cierre», la CI y el revisor
> se escriben aquí según avanza la rama.

Rama `trabajo/restos-de-textos`, abierta el 2026-12-11 desde `main` en 6db8914f (el commit de
estado sobre el merge 87538a7e del tag `stable/F40n-textos-de-infraestructura`). Encargo:
`docs/encargos/trabajo-restos-de-textos.md`, recibido a las 16:18 de Lima (`date`). Tramo:
«Carril: guardias y deuda».

## 1. La base

Comprobada con git antes del primer commit (skill `abrir-rama`, paso 1), a las 16:18 de Lima:

- `git rev-parse main origin/main` da `6db8914f7056167b5951bbfb3598331d373d8403` las dos veces;
  `git status --short` vacío.
- **El paso 1 nuevo de `abrir-rama` casó tal como está escrito.** Sus tres comandos, copiados de la
  skill: `git show main:PROJECT_STATE.md | grep -A1 -e "^## Stable Main State" -e "^## Last Stable Commit"`
  da «87538a7e · merge de `trabajo/textos-de-infraestructura` (tag
  `stable/F40n-textos-de-infraestructura`), sobre `stable/F40m-lectura-rejilla-h4` (ca46624f)…» y
  «87538a7e · merge trabajo/textos-de-infraestructura: … · tag stable/F40n-textos-de-infraestructura»;
  `git show main:docs/state/HISTORIA.md | grep -n "^# Registro de cierre · " | tail -1` da
  `27998:# Registro de cierre · `trabajo/textos-de-infraestructura` (2026-12-11)`; y
  `git show main:docs/state/HISTORIA.md | tail -n +27998 | grep -m1 -o "stable/[A-Za-z0-9._-]*"`
  da `stable/F40n-textos-de-infraestructura`. Los tres nombran el mismo tag.
- `git rev-parse "stable/F40n-textos-de-infraestructura^{commit}" main^1`: `87538a7e7b07…` las dos
  veces; `git ls-remote --tags origin stable/F40n-textos-de-infraestructura` da el objeto tag
  `a867abcf…` (anotado).
- La CI de `main` sobre 6db8914f, por la API de check-runs con el sha de 40 caracteres:
  `python completed success`, run 48826806482 (job 150130133176). Es el run que daba el encargo.
- `git branch --list` da solo `main`; `git ls-remote --heads origin "fix/*" "trabajo/*" "feature/*"`
  sale vacío.
- `wc -c PROJECT_STATE.md` da 10168 y su línea 19 dice 2445 funciones de test;
  `grep -c "^- " docs/state/DEUDA.md` da 94. Lo que decía el encargo.

La apertura, 32d2bf48 (`make check`: 4278 passed, 6 xfailed; `CONTRATO:` y `G2:` en verde; SELLO
sobre el árbol b7f5eefc; pico 584 MiB).

## 2. Fase 0

### 2.0 Afirmaciones del consultor

Medidas en la rama recién abierta (el árbol de `main` 6db8914f más la apertura, que no toca ninguno
de estos ficheros).

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `cerrar-rama/SKILL.md:35` propone el tag con `git tag -l "stable/*" --sort=-creatordate`; 20-22 dicen qué pasa si `/cerrar-rama` llega en un texto pegado | CIERTA | `.claude/skills/cerrar-rama/SKILL.md:35` y `:20-22` |
| 2 | En RITUAL, «Antes del tag» es párrafo en negrita (hacia 327); `### El mensaje final del cierre` en la 488, que manda al mensaje final las negativas posteriores al `chore(cierre)` (499-501); «skipped» solo en la 150; la coautoría no se nombra | CIERTA | `grep -n "^#\|Antes del tag\|skipped\|saltad\|oautor\|Co-Authored" docs/runbooks/RITUAL.md`: `327:**Antes del tag**`, `488:### El mensaje final del cierre`, `150:… 103 skipped`, y ninguna línea con coautoría; `RITUAL.md:499-501` |
| 3 | 6db8914f sin coautoría; fc7a2625 y df210502, con ella | CIERTA | `git log -1 --format=%B <sha> \| grep -c "Co-Authored-By"`: 0, 1 y 1 |
| 4 | `test_contrato_rama.py:243-246` es el test que se salta sin `contrato.yaml` | CIERTA | `tests/unit/test_contrato_rama.py:243-246`, el `pytest.skip` en la 245 |
| 5 | `CLAUDE.md:336` es «Una guardia no se rodea», letras a) a f) en 340-357 | CIERTA | `CLAUDE.md:336`; a) 340, b) 345, c) 347, d) 348, e) 354, f) 356-357 |
| 6 | `LECTURA.md:26` lista los dos yaml y 31-32 dicen que no se dice qué llevan; nombran `ambiguedades.yaml` activar-sesion (99), AMBIGUEDADES.md (tres líneas) y «Ambiguedades» de CLAUDE.md | MATIZ | Lo que nombra es cierto: `LECTURA.md:26` y `:30-32`; `activar-sesion/SKILL.md:99`; `AMBIGUEDADES.md:3,15,28`; `CLAUDE.md:225`. Pero no son los únicos textos que lo nombran: también `.claude/agents/revisor.md:89`, `docs/runbooks/SESION-DE-PREGUNTAS.md:111,121,253`, `docs/runbooks/ACTIVAR-A35-A44.md:196`, `docs/runbooks/ENTRADA-MARZO.md:140` y `docs/state/README.md:43,176`, todos fuera del contrato (auditor, afirmación 6; leídas esas líneas con `sed -n`). No cambia D4a: decisión de la sesión 1 |
| 7 | `DEUDA.md:108` es la de A-56; la 117, la última, empieza por «De trabajo/textos-de-infraestructura queda sin resolver» | CIERTA | `docs/state/DEUDA.md:108` y `:117`; `wc -l` da 117 |
| 8 | `PROJECT_STATE.md:13` y `:16` cumplen D3 para F40n; el primer «stable/» de los registros de F40m y F40n (HISTORIA:27721 y 27998) es su tag | CIERTA | líneas 13 y 16 de arriba (§1); `sed -n 27721p` da el encabezado de F40m y `tail -n +27721 … \| grep -m1 -o "stable/…"` da `stable/F40m-lectura-rejilla-h4`; el de F40n, en §1 |
| 9 | `docs/runbooks/README.md:2` acaba en «Vacio hasta F33.»; lista 15 de 17 y le faltan `ACTIVAR-A35-A44.md` y `LAMINAS.md` | CIERTA | `README.md:2`; `grep -c "^- "` da 15; `ls docs/runbooks/` da 18 ficheros con el README |
| 10 | ERRORES-RECURRENTES.md tiene dos citas con la forma del test, la 30 (no se resuelve) y la 32 (sí); LECTURA y DECISIONES, ninguna; ningún test fija la celda de la 30 | CIERTA | `Grep` del patrón del test (`CITA_DE_RITUAL`, `test_skills.py:190`) en `docs/runbooks`: ERRORES 2, CONTRATO-DE-RAMA 5, ninguno más en una línea; la 30 cita «Antes del merge: la CI de Linux, si la rama toca la plataforma», y el encabezado de hoy (`RITUAL.md:126`) sigue con «por `fix/<rama>`…»; la 32 cita «Si la CI sale roja» (`RITUAL.md:508`). Ningún test contiene «si la rama toca la plataforma» (auditor, 10). El rojo, medido en F1 (§4) |
| 11 | `textos_que_citan_ritual` (201-208) recorre skills, agentes, CONTRATO-DE-RAMA.md, el README de docs/state y CLAUDE.md; hoy 18 citas, todas se resuelven | CIERTA | `tests/unit/test_skills.py:201-208`; ejecutadas sus funciones desde un guion de la carpeta de trabajo (`citas_de_ritual` y `problemas_de_las_citas_de_ritual`): «citas: 18», «problemas: []» |
| 12 | `auditor-encargo.md:46-47` manda buscar el ADR de cada regla; `entregar-rama:126-127` lista en el mensaje final los runs de fix/ | CIERTA | `.claude/agents/auditor-encargo.md:46-48` (la frase empieza en la 46 y acaba en la 48); `.claude/skills/entregar-rama/SKILL.md:126-127` |
| 13 | `test_revisor.py` (hacia 164-168) fija «Antes de declarar una rama lista para revisión…» en CLAUDE.md; `test_sello_make_check.py:307`, «--no-verify» | CIERTA | `tests/unit/test_revisor.py:164-168`; `tests/unit/test_sello_make_check.py:307`. La rama no toca `CLAUDE.md:250` ni ninguna línea con `--no-verify` |

Ninguna FALSA. Recuento: 13 afirmaciones, 12 CIERTAS y una con MATIZ (la 6).

### 2.1 Inventario de menciones

`git grep -n -i` de «creatordate», «Co-Authored», «coautor», «skipped», «saltad», «rodea», «Marcador»,
«ambiguedades.yaml» y «Vacio hasta», sobre cada fichero del contrato nombrado en el comando.

| Fichero:línea | Mención | Qué se hace |
|---|---|---|
| `.claude/skills/cerrar-rama/SKILL.md:35` | `--sort=-creatordate` | se cambia (D1a): el tag sale de «Last Stable Commit» |
| `.claude/skills/cerrar-rama/SKILL.md:47` | «Una guardia no se rodea» | no se toca: remite a la regla, que no cambia de nombre |
| `.claude/skills/entregar-rama/SKILL.md:43` | «Una guardia no se rodea» | no se toca: lo mismo. Lo de D2 en entregar-rama es el caso del Makefile (46-48) |
| `.claude/skills/fase-cero/SKILL.md:45` | «Una guardia no se rodea» | no se toca: lo mismo |
| `.claude/skills/activar-sesion/SKILL.md:99` | `ambiguedades.yaml` | no se toca la línea; gana una línea que remite a LECTURA (D4a) |
| `.claude/agents/auditor-encargo.md:59` | «Marcador» | no se toca: ya dice que de la hoja nunca «Marcador»; D4c va en su punto 5 |
| `CLAUDE.md:225` | `ambiguedades.yaml` | no se toca la línea; la sección gana una línea (D4a) |
| `CLAUDE.md:336`, `:340`, `:341` | «rodea», «Rodear» | se cambia la letra a) (D2a); la 336 y la 341 quedan |
| `docs/runbooks/AMBIGUEDADES.md:3`, `:15`, `:28` | `ambiguedades.yaml` | no se tocan; el fichero gana una línea (D4a) |
| `docs/runbooks/LECTURA.md:26` | `ambiguedades.yaml` | se cambia (D4a): remite a la deuda y a la regla de precedencia |
| `docs/runbooks/LECTURA.md:27` | «Marcador» | no se toca: es el veto que D4c respeta |
| `docs/runbooks/README.md:2` | «Vacio hasta F33» | se cambia (D6) |
| `docs/runbooks/RITUAL.md:150` | `103 skipped` | no se toca: es el recuento medido de un run de fix/; D1b va donde se lee el log del cierre |
| `docs/runbooks/RITUAL.md:467`, `:500` | «Una guardia no se rodea» | no se tocan: remiten a la regla |
| `docs/runbooks/ERRORES-RECURRENTES.md:68, 71, 86, 100, 114, 116, 117, 118, 137, 139, 140, 143, 156` | «ambiguedades.yaml», «rodeada», «rodearla», «Marcador», «saltadas» | no se tocan: son filas de rama de «La tabla» (la primera, la 62), y el encargo deja solo la celda de la 30 |
| `tests/unit/test_skills.py` | ninguna | — |
| `PROJECT_STATE.md` | ninguna | — |
| `docs/state/HISTORIA.md` | 194 líneas (`git grep -c -i`) | no se tocan: HISTORIA solo se amplía |
| `docs/encargos/trabajo-restos-de-textos.md` | 16 líneas | no se tocan: es la copia literal del encargo |

`docs/validation/HOLDOUT-EXPOSICIONES.md` no se recorre: `LECTURA.md` no deja imprimir sus líneas.
Las menciones de los textos de fuera del contrato las da la afirmación 6.

### 2.2 Las deudas que toca la rama

`grep -n -o` sobre `docs/state/DEUDA.md` de cada fichero del contrato y de cada pieza (CLAUDE.md,
RITUAL, LECTURA, el README de runbooks, AMBIGUEDADES, ERRORES-RECURRENTES, las cuatro skills, el
auditor-encargo, test_skills, HOLDOUT-EXPOSICIONES, HISTORIA, PROJECT_STATE.md). Las líneas 5, 7,
12, 17 y 20 son la prosa de cabecera del fichero, no deudas.

| Línea | Deuda | Qué se hace |
|---|---|---|
| 40 | ADR 0087 en los ids inexistentes de activar-sesion-05-motor | no aplica: casó por «PROJECT_STATE»/«HISTORIA», no es de estos textos |
| 51 | `arnes.dias_de_mercado` lee el M1 de marzo y junio | no aplica (va a G.2) |
| 88, 93, 99 | textos que ADR-0093 deja viejos, el sesgo del visor, el día quemado de holdout-2 | no aplica |
| 105 | HOLDOUT-EXPOSICIONES, ADR-0021, ADR-0037… y la guardia no lo cubre | se deja: es la cobertura de la guardia, no un texto de esta rama |
| 107 | remisiones viejas a «PROJECT_STATE.md, Technical Debt» | se deja: de los ficheros del contrato, solo `ERRORES-RECURRENTES.md:34` y `:42` hablan de Technical Debt, y el encargo deja de ERRORES solo la celda de la 30; la de `DECISIONES-DE-PROCESO.md:28` está en una ruta protegida |
| 108 | la pregunta de A-56 en `ambiguedades.yaml` | se deja (el encargo: no se abre ni se corrige); LECTURA.md remite a ella (D4a) |
| 109 | del repaso de los cierres de F40f a F40j | se deja: nombra al auditor y al revisor, pero su dueño es la próxima rama de guardias y el encargo no la nombra |
| 112-115 | grabador, EA, `anclaje_h4`, `mql5/JOURNAL.md` | no aplica: casaron por «LECTURA-REJILLA-H4.md» |
| 116 | qué se hace si un cierre se corta | se deja: el encargo la saca («QUÉ NO CAMBIA») |
| 117 | de trabajo/textos-de-infraestructura queda sin resolver… | se paga en parte en la rama; la línea no se toca (el encargo): lo pagado y lo no pagado, parte por parte, en «Para la orden de cierre» |

### 2.3 El auditor-encargo

Lanzado con la rama abierta y el encargo estadiado, mientras corría el `make check` de la apertura
(antes de su commit; el auditor solo lee y no escribió nada), con la LECTURA del encargo copiada entera. Su informe, tal
cual (en cita, para que sus encabezados no cuenten como cabeceras de este informe):

> ## Auditoría del encargo · trabajo/restos-de-textos · 2026-12-11
>
> Resumen: 37 afirmaciones; 32 correctas, 0 incorrectas, 5 con matiz. 4 herencias no recogidas, y una quinta recogida solo en parte.
>
> Ninguna afirmación es FALSA y ninguna cambia una decisión. Todo lo que piden D1 a D7 cae dentro de `rutas_permitidas`.
>
> Negativas de la guardia (1): un bucle `for c in 6db8914f fc7a2625 df210502; do git log -1 --format=%B $c | grep -c Co-Authored-By; done` se negó porque «el bucle `for` fija `c`, que no esta en `NOMBRES_DE_ENTORNO`». Seguí la forma que dan `CLAUDE.md` y la guardia: tres `git log -1 --format=%B <sha> | grep -c` en tres llamadas.
>
> ### Afirmaciones
> | # | Afirmación (literal del encargo) | Veredicto | Evidencia |
> |---|---|---|---|
> | 1 | «cerrar-rama/SKILL.md:35 propone el tag "siguiendo el ultimo git tag -l "stable/*" --sort=-creatordate"; sus líneas 20-22 ya dicen qué pasa si /cerrar-rama llega dentro de un texto pegado» | CORRECTA | `.claude/skills/cerrar-rama/SKILL.md:35` y `:20-22`. Es la única mención de `creatordate` en `.claude`, `docs/runbooks`, `CLAUDE.md` y `docs/state/README.md` (`git grep`). |
> | 2 | «"Antes del tag" es un párrafo en negrita (hacia 327), no un encabezado; "### El mensaje final del cierre" está en la 488 y ya manda al mensaje final las negativas posteriores al chore(cierre) (hacia 499-501); "skipped" solo aparece en el recuento de la línea 150 y la coautoría no se nombra» | CORRECTA | `docs/runbooks/RITUAL.md:327` (`**Antes del tag**`), `:488`, `:499-501`, `:150` (`103 skipped`). `grep -n "skipped\|saltad\|Co-Authored\|coautor"` solo da la 150. |
> | 3 | «El commit de estado 6db8914f no lleva línea de coautoría; fc7a2625 y df210502, sí» | CORRECTA | `git log -1 --format=%B <sha> \| grep -c Co-Authored-By` da 0, 1 y 1. |
> | 4 | «tests/unit/test_contrato_rama.py:243-246 es el test que se salta sin contrato.yaml» | CORRECTA | `tests/unit/test_contrato_rama.py:243-246`, con el `pytest.skip` en la 245. |
> | 5 | «CLAUDE.md:336 es la viñeta "Una guardia no se rodea", con sus letras a) a f) en 340-357» | CORRECTA | `CLAUDE.md:336`; a) en la 340, b) 345, c) 347, d) 348-353, e) 354-355 y f) 356-357. |
> | 6 | «LECTURA.md:26 lista meses_reservados.yaml y ambiguedades.yaml, y sus líneas 31-32 dicen que no se dice ahí qué lleva dentro cada uno. Nombran ambiguedades.yaml la skill activar-sesion (línea 99), AMBIGUEDADES.md (en tres líneas) y la sección "Ambiguedades" de CLAUDE.md» | MATIZ | Lo que nombra es cierto: `LECTURA.md:26` y `:30-32`; `activar-sesion/SKILL.md:99`; `AMBIGUEDADES.md:3,15,28`; `CLAUDE.md:225`. Pero la lista no está completa. Fuera del contrato hay más textos que mandan leer o editar ese fichero: `.claude/agents/revisor.md:89`, `docs/runbooks/SESION-DE-PREGUNTAS.md:111,121,253`, `docs/runbooks/ACTIVAR-A35-A44.md:196`, `docs/runbooks/ENTRADA-MARZO.md:140` y `docs/state/README.md:43,176`. Lo saqué con `git grep -c "ambiguedades.yaml"`. |
> | 7 | «DEUDA.md:108 es la deuda de la pregunta de A-56 y la 117, la última, empieza por "De trabajo/textos-de-infraestructura queda sin resolver"» | CORRECTA | `docs/state/DEUDA.md:108` y `:117`; `wc -l` da 117. |
> | 8 | «PROJECT_STATE.md:13 y :16 cumplen los formatos de D3 para F40n, y el primer "stable/" de los registros de cierre de F40m y F40n (HISTORIA:27721 y 27998) es su propio tag» | CORRECTA | `git show main:PROJECT_STATE.md`, líneas 13 y 16. Encabezados en `HISTORIA.md:27721` y `:27998`. El primer `stable/` de cada tramo es `stable/F40m-lectura-rejilla-h4` (línea 27733) y `stable/F40n-textos-de-infraestructura` (línea 28000). |
> | 9 | «README.md: su línea 2 acaba en "Vacio hasta F33."; lista 15 runbooks de 17 y le faltan ACTIVAR-A35-A44.md y LAMINAS.md» | CORRECTA | `docs/runbooks/README.md:2`. El Glob da 18 ficheros con el README, o sea 17 runbooks; el README lista 15. |
> | 10 | «ERRORES-RECURRENTES.md tiene dos citas de RITUAL con la forma que mira el test: la de la 30, que no se resuelve, y la de la 32, que sí. LECTURA.md y DECISIONES-DE-PROCESO.md no tienen ninguna. Ningún test fija la celda de la línea 30» | CORRECTA | `ERRORES-RECURRENTES.md:30` («…, si la rama toca la plataforma»: ningún encabezado de RITUAL empieza así; el actual es `RITUAL.md:126`) y `:32` («Si la CI sale roja» = `RITUAL.md:508`). En LECTURA y DECISIONES no aparece `RITUAL.md`, seguido de `«`. Ningún test contiene «si la rama toca la plataforma» (`grep -rl` sobre `tests/`). |
> | 11 | «test_skills.py: textos_que_citan_ritual (201-208) recorre las skills, los agentes, CONTRATO-DE-RAMA.md, el README de docs/state y CLAUDE.md, y nada más; hoy hay 18 citas y las 18 se resuelven» | CORRECTA (por lectura, sin ejecutar) | `tests/unit/test_skills.py:201-208` y `:51-55`. Cuento 18 citas, también las partidas en dos líneas: abrir-rama:65; cerrar-rama:26, 51, 67, 81, 87, 91, 112 y 145; entregar-rama:98; CONTRATO-DE-RAMA:44, 49, 58, 59 y 100; `docs/state/README.md`:38, 48 y 56. Cada una casa con un encabezado de RITUAL o con una frase de su cuerpo (la de abrir-rama:65, con `RITUAL.md:446-447`). |
> | 12 | «auditor-encargo.md:46-47 manda buscar el ADR del que sale cada regla; entregar-rama:126-127 ya lista en el mensaje final los runs de fix/» | CORRECTA | `.claude/agents/auditor-encargo.md:46-47`; `.claude/skills/entregar-rama/SKILL.md:126-127`. |
> | 13 | «test_revisor.py (hacia 164-168) fija en CLAUDE.md la frase "Antes de declarar…" y test_sello_make_check.py:307, "--no-verify"» | CORRECTA | `tests/unit/test_revisor.py:165-168`; `tests/unit/test_sello_make_check.py:307` (`grep -n`). La frase fijada está en `CLAUDE.md:250` y `--no-verify` en `:66`. |
> | 14 | BASE: «main y origin/main en 6db8914f, el commit de estado sobre el merge 87538a7e; ninguna rama trabajo/, feature/ ni fix/» | CORRECTA | `git rev-parse main origin/main` da 6db8914f las dos veces. `git log` muestra 6db8914f y debajo 87538a7e. `git ls-remote --heads origin` solo da `main`; en local solo están `main` y esta rama. |
> | 15 | «La CI de main de ese commit es el run 48826806482, success» | CORRECTA | `gh run view 48826806482 --json …` da `completed`, `success`, `main`, sha 6db8914f7056…. |
> | 16 | «PROJECT_STATE.md pesa 10.168 bytes y dice 2445 funciones de test» | CORRECTA | `git show main:PROJECT_STATE.md \| wc -c` da 10168. La línea 19 dice 2445. TEXTOS:712 daba 10.116 en main antes del cierre; la cifra del encargo es posterior. |
> | 17 | «docs/state/DEUDA.md tiene 94 viñetas» | CORRECTA | `grep -c '^- '` da 94, lo mismo que manda TEXTOS:1007, la orden de F40n. |
> | 18 | «Tag previsto: stable/F40o-restos-de-textos» | CORRECTA | `git tag -l "stable/F40*"`: el último es `stable/F40n-textos-de-infraestructura`. |
> | 19 | D1d: «Así se hizo en los cierres de F40m y F40n» | CORRECTA | `HISTORIA.md:27726` y `:28006`: «Aleks tecleó después «/cerrar-rama.» en una línea, y la sesión lo tomó como la orden». |
> | 20 | D3: «Los cierres de F40m y F40n los cumplen» | CORRECTA | F40m, en el Archivo 108 (`HISTORIA.md:27869-27873`): «(tag `stable/F40m…`), sobre `stable/F40l…`» y «· tag stable/F40m-lectura-rejilla-h4». F40n, en la afirmación 8. |
> | 21 | D5: «Es lo que hizo la orden de cierre de F40n» | CORRECTA | `TEXTOS-DE-INFRAESTRUCTURA.md:977`, PASO 1.2: el run 48735226589 se comprueba y va a «15. La CI». |
> | 22 | D2 y QUÉ NO CAMBIA: «D2 precisa dos letras de la regla sin contradecir su entrada del 2026-12-11» | CORRECTA | `DECISIONES-DE-PROCESO.md:31` describe las letras a) a d); quién rodea y la excepción de e) no la contradicen. Aparte: `CLAUDE.md:337-339` cita la entrada del 2026-10-21 y no la del 2026-12-11. |
> | 23 | D2: entregar-rama tiene un caso del Makefile que no dice que antes lo vea el consultor | CORRECTA | `entregar-rama/SKILL.md:46-48`, frente a `CLAUDE.md:350-351`. Es el b2 del revisor de F40n (TEXTOS:706-708). |
> | 24 | D4b: «Lo dicen auditor-encargo.md (su punto 2), fase-cero (su paso 5) y … el párrafo de CLAUDE.md que empieza por "Una prohibicion escrita aqui…"» | CORRECTA | `auditor-encargo.md:42-48`; `fase-cero/SKILL.md:84-86`; `CLAUDE.md:216-219`. Ningún otro texto de `.claude` ni de `docs/runbooks` manda contrastar una regla con su ADR (`git grep`). |
> | 25 | D4c: auditor-encargo.md, su punto 5 | CORRECTA | `auditor-encargo.md:65-70`. |
> | 26 | D6: los dos runbooks, «cada uno con una línea sacada de su propio encabezado» | CORRECTA | `ACTIVAR-A35-A44.md:1` y `LAMINAS.md:1` tienen encabezado propio. |
> | 27 | D7: «Ojo: … "Antes del tag" es un párrafo de RITUAL, no un encabezado» | MATIZ | Es un párrafo, sí. Pero el test no rechazaría `RITUAL.md`, «Antes del tag»: acepta frases del cuerpo fuera de encabezados y de comillas angulares (`test_skills.py:225,230`), y «Antes del tag» está en `RITUAL.md:327` y `:330`. El aviso no debe leerse como «esa cita saldría en rojo». |
> | 28 | D7: «Se ve en rojo … por la cita de ERRORES-RECURRENTES.md:30» | CORRECTA (por lectura) | De las citas de ERRORES con la forma del test (`ERRORES-RECURRENTES.md:30` y `:32`), solo la 30 no se resuelve. LECTURA y DECISIONES no tienen ninguna. |
> | 29 | D1b: «sin contrato.yaml sale un test saltado más, test_el_contrato_de_la_rama_actual_si_lo_hay_es_valido» | CORRECTA | Es el único skip ligado a `contrato.yaml`. `grep -rl contrato.yaml tests/` da 3 ficheros, y solo `test_contrato_rama.py:245` tiene `skip`. |
> | 30 | D1c: «El commit de estado se queda … sin la línea de coautoría que llevan los commits de la rama» | MATIZ | Es cierto del commit de estado (`RITUAL.md:414`; 6db8914f da 0). Pero el bloque del `chore(cierre)` (`RITUAL.md:273`) y el de la fila de HOLDOUT (`:193`) también van con `-m` y sin coautoría, y el `chore(cierre)` real (fc7a2625) sí la lleva. El merge 87538a7e tampoco la lleva (0). La misma confusión que D1c quiere evitar vale para esos bloques. |
> | 31 | QUÉ NO CAMBIA: «su ensayo pide git init y git clone, que según el auditor la guardia niega (leído…)» | CORRECTA (por lectura) | `.claude/hooks/guardia.py:3165-3175` (`GIT_SUBCOMANDOS`) no tiene `clone` ni `init`. `CLAUDE.md`, «Trampas medidas»: un subcomando fuera de esa lista se niega. |
> | 32 | QUÉ NO CAMBIA: «docs/state/DEUDA.md: ninguna línea sale ni cambia en esta rama … lo que se hace con ella lo dice la orden» | MATIZ | El `chore(cierre)` es un commit de la rama, y allí se toca la deuda si la orden lo manda (`RITUAL.md:249-259`; `cerrar-rama/SKILL.md:108-111`). Hay que leerlo como «antes de la orden». |
> | 33 | D4b: «no se abre: se anota "sin contrastar…" y lo decide el consultor» | MATIZ | `LECTURA.md:45-47` deja que el encargo levante el veto nombrando qué sección se lee, y si no lo hace se pregunta antes de abrir. El texto nuevo tiene que mantener ese «salvo que el encargo diga qué sección», o contradice a LECTURA. Lo tiene que mirar la tabla de F1. |
> | 34 | CONTRATO: rutas, protegidas, tramo entre comillas y comprobaciones, tal cual | CORRECTA | `contrato.yaml:1-40`: las 17 permitidas y las 13 protegidas coinciden con el encargo, y ninguna permitida cae bajo una protegida. |
> | 35 | D1a: «como dice RITUAL en su párrafo "Antes del tag" y como hace abrir-rama» | CORRECTA | `RITUAL.md:330`; `.claude/skills/abrir-rama/SKILL.md:49-59`. |
> | 36 | D2b: la excepción «que RITUAL ya tiene» | CORRECTA | `RITUAL.md:499-501`. |
> | 37 | 0.3: «La skill lo pone antes del inventario» | CORRECTA | `fase-cero/SKILL.md:59-65`: paso 2 el auditor, paso 3 el inventario. |
>
> ### Lo que el repo pide y el encargo no recoge
> | # | Qué | Dónde lo pide | Evidencia |
> |---|---|---|---|
> | 1 | La deuda 117 dice también que el test de citas «da por buena una cita corta». D7 dice que «nada más del test cambia», y el encargo no declara esta parte como no pagada. | `docs/state/DEUDA.md:117` | El test acepta como título cualquier prefijo de un encabezado (`test_skills.py:229`). Tiene que salir como «sin pagar» en «Para la orden de cierre». |
> | 2 | La remisión vieja a «PROJECT_STATE.md, Technical Debt» de `DECISIONES-DE-PROCESO.md:28`, que entra en la deuda 117 a través de la lista de TEXTOS, «Para la orden de cierre», 4. | `TEXTOS-DE-INFRAESTRUCTURA.md:701-702`; `DEUDA.md:107` y `:117` | `DECISIONES-DE-PROCESO.md` está protegido aquí, así que no se puede pagar, y el encargo no lo nombra. Tiene que salir como no pagado. |
> | 3 | Otros textos, fuera del contrato, mandan leer o editar `ambiguedades.yaml` y chocan con LECTURA igual que los tres de D4a. | `revisor.md:89`; `SESION-DE-PREGUNTAS.md:111,121,253`; `ACTIVAR-A35-A44.md:196`; `ENTRADA-MARZO.md:140`; `docs/state/README.md:43,176` | `git grep -c "ambiguedades.yaml"`. Ninguno está protegido: la cláusula «Si hace falta otro texto … amplía el contrato» los alcanza, o se declaran como no tratados. |
> | 4 | Con D7, todo el `ERRORES-RECURRENTES.md` queda bajo el test, también la fila que el `chore(cierre)` de esta rama añadirá y las filas de rama, que no se editan. Una cita de RITUAL con la forma del test en esa fila tiene que resolverse, y un cambio futuro de un encabezado de RITUAL podría poner en rojo filas históricas. | `test_skills.py:201-208` tras D7 | Hoy ninguna fila de rama tiene esa forma: solo `ERRORES:30` y `:32`, que no son filas de rama. El encargo no lo advierte para el cierre. |
> | 5 | (Recogida en parte.) La deuda 116, «qué se hace si un cierre se corta», tiene por dueño «la próxima rama de textos de infraestructura», que es esta. El encargo la saca con su motivo, pero la línea seguirá nombrando como dueña a una rama que ya pasó. | `DEUDA.md:116` | La orden tendría que decir si reescribe el dueño. |
>
> Mencionado y excluido a propósito, así que no cuenta como herencia: los pendientes de G.1 sobre el Makefile en cerrar-rama (`HOJA-DE-RUTA.md:808-810`) y la deuda de A-56 (`DEUDA.md:108`). La deuda 109 nombra al auditor-encargo, pero su dueño es la próxima rama de guardias (`DEUDA.md:109`).
>
> ### Comandos del encargo
> | # | Comando | Existe y se ejecuta así | Evidencia |
> |---|---|---|---|
> | 1 | `uv run botsito state check` | Sí | `src/botsito/cli.py:3176-3178` (`state` → `check`) y `:105` (`state_check`). |
> | 2 | `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_estado_sesion.py -q` | Sí: los cinco ficheros existen (`ls`) | Sin `-o`, que según la memoria del proyecto la guardia niega. |
> | 3 | `make check > make-check.log 2>&1` | Sí, solo en su llamada | `CLAUDE.md`, «Trampas medidas». |
> | 4 | `git grep` sobre los ficheros del contrato, uno a uno (0.1) | Sí | `grep` está en `GIT_SUBCOMANDOS` (`guardia.py:3167`). |
> | 5 | Push como `fix/restos-de-textos` | Sí, con la forma `git push origin trabajo/restos-de-textos:refs/heads/fix/restos-de-textos` | `RITUAL.md:139`. Que el clasificador lo deje pasar no está medido; el encargo ya dice qué hacer si lo niega. |
> | 6 | `gh run view` / `gh run list` (CI de fix/) | Sí | `run` está en `GH_SUBCOMANDOS` (`guardia.py:3184-3185`). |
> | 7 | `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md` (revisor) | Sí | `LECTURA.md:20`. |
>
> ### Lo que no pude comprobar
> - Si esta rama es la siguiente según la hoja. La hoja todavía no tiene entrada para esta rama: el encargo no trae `NA:` y propone G.13 al cerrar, como se hizo con G.12 (`HOJA-DE-RUTA.md:953-959`). El tramo existe (`HOJA-DE-RUTA.md:794`, `## Carril: guardias y deuda`). Saber el orden pide la cabecera o «Marcador», y la LECTURA del encargo limita la hoja a ese carril. El encargo sí dice por qué ahora: la última de infraestructura antes del ADR de la salida C.
> - `tests/unit/test_guardia_claude.py` (vetado por LECTURA) lee `CLAUDE.md`: `grep -c "CLAUDE.md"` da 3. Los recuentos de «rodea», «Ambiguedades|ambiguedades.yaml» y «prohibicion escrita» dan 0, pero no sé qué texto de `CLAUDE.md` fija. Lo cambiado en D2 y D4 lo prueba el `make check`.
> - Las 18 citas y el rojo de D7 los saqué leyendo y con `grep`; no ejecuté el test, porque no ejecuto nada mientras corre `make check`.
> - `CLAUDE.md:216-219` («tres veces … mas estricto que ADR-0021»): sin contrastar, porque ADR-0021 está vetado por LECTURA.md. El encargo no depende de esa cifra.
> - Lo que el encargo atribuye al «mensaje final» de F40n y a su auditor no está en el repo. Solo comprobé lo que deja rastro en HISTORIA (afirmaciones 19 y 20).
>
> ### Lo más grave
> Nada es FALSO. Lo que más puede torcer el trabajo es el alcance de D4a. El encargo da por completa la lista de textos que chocan con el veto a `ambiguedades.yaml` (activar-sesion, AMBIGUEDADES.md y CLAUDE.md), y hay al menos seis más fuera del contrato: el revisor (`revisor.md:89`), SESION-DE-PREGUNTAS, ACTIVAR-A35-A44, ENTRADA-MARZO y el README de `docs/state`. Si la sesión solo toca los tres, la tabla de coherencia de F1 tendrá huecos, o habrá que ampliar el contrato con un commit propio; ninguno de esos ficheros está protegido. Hay otros dos puntos que la tabla de F1 debe vigilar. D4b puede contradecir a `LECTURA.md:45-47` si no deja abierta la vía de que el encargo levante el veto nombrando la sección. Y el aviso de D7 sobre «Antes del tag» es exacto como descripción, pero ese test sí resolvería esa cita como frase del cuerpo. En «Para la orden de cierre» tienen que salir como no pagadas dos partes de la deuda 117 que el encargo no nombra: la «cita corta» del test y la remisión de DECISIONES:28.
>
> Ficheros principales: `C:\Users\USER\Desktop\Bot v3\docs\encargos\trabajo-restos-de-textos.md`, `C:\Users\USER\Desktop\Bot v3\contrato.yaml`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md`, `C:\Users\USER\Desktop\Bot v3\tests\unit\test_skills.py`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\LECTURA.md`.

Lo que la sesión hace con lo que trae el auditor: sus cinco MATIZ (6, 27, 30, 32 y 33) y sus
herencias 1 a 3 van a las decisiones de abajo o a «Para la orden de cierre»; la 4 (todo
ERRORES-RECURRENTES.md queda bajo el test, también la fila que entre en el `chore(cierre)`) va a
«Para Aleks»; la 5 (el dueño de la deuda 116), a «Para la orden de cierre». Su negativa de la
guardia es la misma forma que la primera de la sesión.

## Decisiones de la sesión (sin parada)

Ninguna condición de parada del encargo se da: ninguna afirmación de la 0.0 es FALSA; nada de D1 a
D7 obliga a tocar una ruta protegida, un bloque de código de RITUAL, un hook ni a relajar un test
(lo que cambia está en §3); Claude Code ha dejado editar todo lo del contrato que se ha tocado; y no
ha habido ninguna exposición. Las decisiones que toma la sesión para seguir:

1. **D4a, solo los tres textos que nombra.** La 0.0 (afirmación 6, MATIZ) encuentra seis textos más
   que nombran `ambiguedades.yaml`, fuera del contrato. No se amplía el contrato: ninguno describe
   el veto, que es el mecanismo de D4a; son pasos de trabajos (una sesión de preguntas, una
   activación, la entrada de marzo, lo que mira el revisor si el fichero cambia) que solo corren en
   una rama que ya tiene que abrirlo, y a esa rama la alcanza la línea nueva de `LECTURA.md`, que
   vale para la sesión y para todo subagente. Los seis quedan nombrados en «Para la orden de
   cierre».
2. **D4b sin contradecir a LECTURA.md.** `LECTURA.md:45-47` deja que el encargo levante el veto de
   un ADR diciendo qué sección se lee, y si no lo dice «se pregunta antes de abrirlo». Los textos de
   D4b dicen lo mismo con las palabras de D4b: si el encargo no nombra el ADR y su sección, no se
   abre, se anota «sin contrastar: ADR vetado por LECTURA.md» y lo decide el consultor; y LECTURA
   cambia su «se pregunta antes de abrirlo» por eso mismo, para que la tabla de F1 diga una sola cosa
   (auditor, afirmación 33).
3. **D1c, solo el commit de estado.** El auditor (afirmación 30) ve que los bloques de la fila de
   HOLDOUT y del `chore(cierre)` también van con `-m` y sin coautoría, y que el `chore(cierre)` real
   (fc7a2625) sí la llevó. D1c habla solo del commit de estado y la rama no decide los otros dos: va
   a «Para Aleks».
4. **D7: el comentario del test.** El bloque de comentario de `test_skills.py` que dice qué textos
   recorre la función (líneas 178-188) gana los tres ficheros nuevos, para no quedar viejo en el
   mismo commit. Es lo único que cambia además de la lista; se declara en «Desviaciones».
5. **«Antes del tag» como cita.** El test la resuelve como frase del cuerpo de RITUAL (327 y 330),
   no como encabezado (auditor, 27). La cita de cerrar-rama (D1a) va con esa forma y nombra el
   párrafo como párrafo.

## 3. F1: lo hecho (D1 a D7)

Un commit (su sha, en §6). Todo con Edit; ningún guion escribió en el repo. Cada fichero, en su
ortografía: sin tildes en las skills, el agente, `CLAUDE.md`, `AMBIGUEDADES.md`, el README y
ERRORES-RECURRENTES; con tildes en RITUAL y LECTURA.

- **D7, primero** (§4): `tests/unit/test_skills.py`, `textos_que_citan_ritual` recorre además
  `docs/runbooks/ERRORES-RECURRENTES.md`, `docs/runbooks/LECTURA.md` y
  `docs/runbooks/DECISIONES-DE-PROCESO.md`; visto en rojo sin commitear; después,
  `ERRORES-RECURRENTES.md:30`, solo la celda «Que hacer»: la cita pasa a «Antes del merge: la CI de
  Linux» y «la CI de Linux en verde» a «la CI de fix/ ACEPTADA».
- **D1a**: `cerrar-rama/SKILL.md:40`, el tag se propone desde el último tag cerrado, el de «Last
  Stable Commit» (`RITUAL.md`, «Antes del tag», nombrado como párrafo; y `abrir-rama`, paso 1).
- **D1b**: RITUAL, en la puerta del `chore(cierre)` (tras la 282) y donde se lee el log del commit
  de estado (tras «PICO DE MEMORIA»): sin `contrato.yaml` sale un test saltado más,
  `test_el_contrato_de_la_rama_actual_si_lo_hay_es_valido` de `tests/unit/test_contrato_rama.py`, y
  es lo esperado. Sin recuento.
- **D1c**: RITUAL, tras la puerta del bloque del commit de estado: el mensaje es el literal del
  bloque y va sin la línea de coautoría; no es un olvido (6db8914f frente a fc7a2625 y df210502).
- **D1d**: `cerrar-rama/SKILL.md:23-27`, el `/cerrar-rama` mal tecleado: si la línea es
  inequívocamente la orden, se sigue el fichero de la rama leyéndolo y se dice en el registro; con
  duda, se pregunta.
- **D2a y D2b**: `CLAUDE.md`, letra a) (quién rodea: la sesión o un subagente suyo; que Aleks lance
  con «!» un comando legítimo no es rodear, es la letra d) y letra e) (las negativas posteriores al
  `chore(cierre)`, al mensaje final, `RITUAL.md`, «El mensaje final del cierre»).
  `entregar-rama/SKILL.md:46-50`: antes de que Aleks lance el `make check` de una rama que cambia el
  `Makefile`, el consultor ve su diff.
- **D3**: RITUAL, en el registro del cierre (224-226: nombra su tag antes que ningún otro `stable/`)
  y donde se editan las cabeceras de `PROJECT_STATE.md` (353-358: «Stable Main State», el tag nuevo
  tras «tag» y el anterior tras «sobre»; «Last Stable Commit» acaba en «· tag stable/<tag>»).
- **D4a**: `LECTURA.md:26-31` remite a la deuda de `DEUDA.md` que nombra el fichero (la de la
  pregunta de A-56), sin decir qué lleva, y dice que una rama de ambigüedades o de activación lo abre
  solo si su encargo levanta el veto nombrándolo. Ganan su línea: `CLAUDE.md:238-240` («Ambiguedades»),
  `AMBIGUEDADES.md:6-9` y `activar-sesion/SKILL.md:32-35`.
- **D4b**: `auditor-encargo.md:47-51` (punto 2), `fase-cero/SKILL.md:84-88` (paso 5) y
  `CLAUDE.md:216-223`: si el ADR está en la lista de LECTURA y el encargo no levanta el veto, no se
  abre: «sin contrastar: ADR vetado por LECTURA.md», y decide el consultor. `LECTURA.md:50-55`
  («Quién manda») dice lo mismo, en vez de «se pregunta antes de abrirlo» (decisión de la sesión 2).
- **D4c**: `auditor-encargo.md:73-74` (punto 5): si no puede saberse sin leer «Marcador», lo dice
  así, sin leerlo.
- **D5**: RITUAL, «La orden de cierre, como llega» (una viñeta nueva) y `entregar-rama`, «El mensaje
  final a Aleks» y su paso 9: el run de fix/ del commit de la entrega va en el mensaje final, y el
  PASO 1 de la orden lo comprueba y lo añade al informe.
- **D6**: `docs/runbooks/README.md`, la línea 2 (ya no «Vacio hasta F33»: dice lo que la carpeta
  tiene hoy y que F33 todavía no tiene runbook) y dos entradas al final, `ACTIVAR-A35-A44.md` y
  `LAMINAS.md`, sacadas de su encabezado (la primera, también de su NOTA).

Lo que no cambió, medido:
- Los 18 bloques de código de RITUAL, idénticos a los de `main`: un guion de la carpeta de trabajo
  extrae los bloques ```` ``` ```` de `git show main:docs/runbooks/RITUAL.md` y del fichero de la
  rama y los compara: «bloques main: 18 rama: 18», «identicos: True».
- Las citas de RITUAL que mira el test, con los textos nuevos: 23, y «problemas: []» (las nuevas:
  `cerrar-rama:40` «Antes del tag», que el test resuelve como frase del cuerpo; `entregar-rama:132`
  «La orden de cierre, como llega»; `CLAUDE.md:364` «El mensaje final del cierre»; y las dos de
  ERRORES-RECURRENTES).
- `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_estado_sesion.py tests/unit/test_contrato_rama.py -q`:
  todo en verde (130 tests). Ningún test se borra ni se relaja; el recuento de funciones de test no
  cambia (la rama no añade ninguna).

## 4. El test de D7, en rojo

Con la lista de `textos_que_citan_ritual` ampliada y `ERRORES-RECURRENTES.md:30` todavía sin tocar,
sin commitear, a las 17:30:30 (`date`):

```
uv run pytest tests/unit/test_skills.py -q -k test_las_citas_de_ritual_existen
F
>       assert problemas_de_las_citas_de_ritual(RAIZ) == []
E       AssertionError: assert ['docs/runboo... que no esta'] == []
E         Left contains one more item: 'docs/runbooks/ERRORES-RECURRENTES.md:30: cita «Antes del merge: la CI de Linux, si la rama toca la plataforma» de RITUAL.md, que no esta'
FAILED tests/unit/test_skills.py::test_las_citas_de_ritual_existen - Assertio...
```

(En la consola, las comillas angulares salieron como `�`, por la página de códigos de Windows.) Con
la celda corregida, el mismo comando da `.`.

## 5. La tabla de coherencia

Lo que dicen los ocho textos, pasaje por pasaje, del último tag, de una negativa de la guardia y de
un ADR vetado (líneas de la rama tras F1). «—»: el texto no habla de eso.

| Texto | El último tag | Una negativa de la guardia | Un ADR vetado por LECTURA.md |
|---|---|---|---|
| `RITUAL.md` | 340: el último cerrado es el de «Last Stable Commit»; 224-226: el registro del cierre nombra su tag antes que ningún otro `stable/`; 353-358: las formas de «Stable Main State» y «Last Stable Commit». (74-78, la ventana A, habla del último tag de git antes del tag nuevo: es el mismo) | 486: remite a `CLAUDE.md`, letra d), el comando exacto a Aleks; 518-520: las posteriores al `chore(cierre)`, al mensaje final | — |
| `cerrar-rama` | 40: se propone desde el último cerrado, el de «Last Stable Commit» (RITUAL, «Antes del tag»; `abrir-rama`, paso 1) | 52-53: la regla de `CLAUDE.md` con ese nombre | — |
| `entregar-rama` | — | 42-45: la regla de `CLAUDE.md`, letra d); 46-50: el `Makefile`, por la letra d), con el consultor antes; 80-83: la sección «Negativas de la guardia», con hora, comando, lo dicho y lo hecho | — |
| `abrir-rama` | 49-59: sale de «Stable Main State» (tras «tag») y «Last Stable Commit» (al final), cruzado con el primer `stable/` del último registro de HISTORIA | — | — |
| `LECTURA.md` | — | — | 50-55: el encargo dice qué sección; si no, no se abre, «sin contrastar: ADR vetado por LECTURA.md», decide el consultor |
| `auditor-encargo` | — | — | 47-51: lo mismo, salvo que el encargo levante el veto nombrándolo |
| `fase-cero` | — | 45-46: la regla de `CLAUDE.md`, entera | 84-88: lo mismo que LECTURA |
| `CLAUDE.md` | — | 342-366: la regla entera, a) con quién rodea y e) con la excepción del `chore(cierre)` | 216-223: lo mismo que LECTURA |

Dicen lo mismo. Las tres formas de nombrar el último tag (RITUAL 340, cerrar-rama 40, abrir-rama
49-59) leen «Last Stable Commit»; RITUAL fija además los formatos que abrir-rama cruza. Las seis
menciones de una negativa remiten a la regla de `CLAUDE.md` o dicen lo que dice una de sus letras.
Las cuatro de un ADR vetado dicen la misma cosa con las mismas palabras entre comillas.

## 6. Los commits

| sha | Qué | `make check` |
|---|---|---|
| 32d2bf48 | la apertura: encargo, contrato, Archivo 109, `PROJECT_STATE.md`, el informe y la fila del día | 4278 passed, 6 xfailed; SELLO b7f5eefc; 584 MiB |
| ed5c57f4 | la fase 0 (§1 y §2, decisiones, negativas) | 4278 passed, 6 xfailed; SELLO 5087140b; 579 MiB |
| 095ed69c | F1: D1 a D7 y §3 a §5 de este informe | 4278 passed, 6 xfailed; `CONTRATO:` 18 ficheros; SELLO 6bb408df; 582 MiB |
| el de la entrega | este informe completo | en el mensaje final (va dentro del commit) |

Ninguno con un `failed`: la única línea del log con esa palabra es el resumen («6 xfailed»).

## 7. El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`; el encargo tal cual en `docs/encargos/trabajo-restos-de-textos.md` | Hecho | 32d2bf48 |
| 2 | BASE comprobada con git; si el paso 1 nuevo de abrir-rama casó | Hecho | §1: casó tal como está escrito |
| 3 | Contrato: rama, riesgo bajo, artefacto, tramo entre comillas, las 17 permitidas tal cual y sin nada detrás, las 13 protegidas, las tres comprobaciones | Hecho | `contrato.yaml`; auditor, 34 |
| 4 | Ningún hook, settings.json, `.github/`, Makefile, `src/`, `scripts/`, `knowledge/`, `mql5/`, ADR, hoja de ruta ni Next Action | Hecho | `git diff --stat main...HEAD`: solo rutas del contrato (§3, y el `CONTRATO:` del log de F1) |
| 5 | Ningún bloque de código de RITUAL; todo en prosa | Hecho | §3: 18 bloques idénticos |
| 6 | Ningún test se borra ni se relaja | Hecho | el único test tocado amplía su lista (D7) |
| 7 | DECISIONES-DE-PROCESO.md no se toca; D2 no contradice su entrada del 2026-12-11 | Hecho | ruta protegida, sin diff; auditor, 22 |
| 8 | DEUDA.md: ninguna línea sale ni cambia; lo pagado de la 117, en «Para la orden de cierre» | Hecho | sin diff; «Para la orden de cierre», 1 |
| 9 | Qué hacer si un cierre se corta: no entra | Hecho | nada escrito de eso |
| 10 | G.1, G.4, cierre preaprobado, skills nuevas: no entran | Hecho | — |
| 11 | La pregunta de A-56: no se abre ni se corrige | Hecho | `knowledge/` sin diff; nadie abrió `ambiguedades.yaml` |
| 12 | LECTURA: `LECTURA.md` entero, para la sesión, el auditor y el revisor; de la hoja solo el carril; de HISTORIA, encabezados y tramos; de `docs/validation/`, solo las dos secciones de TEXTOS | Hecho | §2 y desviación 3 (los recuentos por `git grep` sobre HISTORIA) |
| 13 | D1a | Hecho | §3 |
| 14 | D1b, sin recuento exacto | Hecho | §3 |
| 15 | D1c | Hecho | §3 |
| 16 | D1d | Hecho | §3 |
| 17 | D2a, D2b y el Makefile de entregar-rama | Hecho | §3 |
| 18 | D3, en prosa, donde RITUAL describe cada pieza | Hecho | §3 |
| 19 | D4a (LECTURA y las tres líneas) | Hecho, con la decisión de la sesión 1 | §3; los seis textos de fuera, en «Para la orden de cierre» |
| 20 | D4b | Hecho, con la decisión de la sesión 2 | §3 |
| 21 | D4c | Hecho | §3 |
| 22 | D5 | Hecho | §3 |
| 23 | D6 | Hecho | §3 |
| 24 | D7: el test, visto en rojo sin commitear, y después la celda | Hecho, con la desviación 1 | §4 |
| 25 | FASE 0 en un commit con su `make check`; «## Decisiones de la sesión (sin parada)»; ninguna cabecera con la palabra de la parada en mayúsculas | Hecho | ed5c57f4; `grep -n "^#"` del informe, ninguna |
| 26 | 0.0 con CIERTA, FALSA o MATIZ | Hecho | §2.0 |
| 27 | 0.1 con `git grep` sobre los ficheros del contrato, uno a uno | Hecho | §2.1 |
| 28 | 0.2 | Hecho | §2.2 |
| 29 | 0.3, el auditor antes del inventario | Hecho | §2.3 |
| 30 | F1 en un commit; test primero; la tabla de coherencia | Hecho | 095ed69c; §4 y §5 |
| 31 | Cada commit con su orden; la fila del día antes del primer `make check`; horas con `date`; ningún guion escribe en el repo; cada fichero en su ortografía | Hecho | §6; la fila, en 32d2bf48; los guiones de la carpeta de trabajo solo leen |
| 32 | Push como `fix/restos-de-textos` y la CI de fix/ ACEPTADA del último commit | en «La CI» | — |
| 33 | Revisor con el informe terminado, el run visto y su alcance | en «El informe del revisor» | — |
| 34 | El informe con todas sus secciones, en su orden, y la frase final | Hecho con la entrega | este fichero |

## Negativas de la guardia

| Hora (`date`) | Comando | Lo que dijo la guardia | Lo que se hizo |
|---|---|---|---|
| 16:21:47 | un `for c in 6db8914f fc7a2625 df210502; do … git log -1 --format=%B $c …; done` con otras lecturas detrás | «`git log` con un argumento que se construye al ejecutarse. Como reescribirlo: rutas LITERALES, sin `$VAR`…» | la forma que propone: tres `git log -1 --format=%B <sha> \| grep -c "Co-Authored-By"` con el sha literal. La forma del bucle ya la da por negada CLAUDE.md («Trampas medidas») |
| 16:23:53 | un `git grep … \| sort \| uniq -c` seguido, por descuido, de un bucle vacío `for n in 1; do :; done` | «ejecutar `:`: antes, en el mismo comando, va `git grep …`» | el mismo `git grep` sin el bucle, que sobraba |
| 16:53:30 | `uv run python` de un guion de la carpeta de trabajo que hacía `sys.path.insert(0, str(raiz / …))` con la raíz de un argumento | «cambia `sys.path` con un valor que no se calcula. Como reescribirlo: el modulo o el guion por una ruta o un nombre LITERAL» | la forma que propone: el guion, con la ruta de `tests/unit` literal en `sys.path.insert` |
| 16:53:45 | `for_lines="5 7 …"; sed -n -e 5p … docs/state/DEUDA.md` (una asignación que sobraba) | «el nombre de entorno `for_lines` no esta en la lista cerrada (`NOMBRES_DE_ENTORNO`)… Como reescribirlo: sin esa variable» | la forma que propone: el `sed -n` sin la asignación |
| 18:08:21 | `git commit … && git log --oneline -1 && git status --short && date "+%Y-%m-%d %H:%M:%S"` (el commit de F1 con un `date` detrás) | «ejecutar `date`: antes, en el mismo comando, va `git commit …`» | el commit solo, y el `date` en su propia llamada (la forma que da `CLAUDE.md`) |

Las cinco eran formas que `CLAUDE.md` («Trampas medidas») ya da por negadas (un bucle `for`, una
asignación fuera de `NOMBRES_DE_ENTORNO`, una ejecución detrás de otra, `sys.path` sin literal);
ninguna era legítima, y ninguna pide corrección de la guardia. Son descuidos de la sesión: la
desviación 4.

## Desviaciones

1. **D7 decía «Nada más del test cambia», y cambió también su comentario** (decisión de la sesión
   4): el bloque de comentario que dice qué textos recorre la función nombra los tres nuevos, para
   no quedar viejo en el mismo commit. Ninguna línea de código más.
2. **LECTURA.md, «Quién manda», cambió una frase que el encargo no nombraba** (decisión de la sesión
   2): «si no lo dice, se pregunta antes de abrirlo» pasa a decir lo de D4b, para que la tabla de F1
   diga una sola cosa. `LECTURA.md` está en el contrato.
3. **Recuentos con `git grep -c -i` y `-o` sobre `docs/state/HISTORIA.md` entero** (§2.1): el
   encargo deja de HISTORIA solo encabezados y tramos por número de línea. No imprimieron texto
   (recuento por fichero, y por línea solo la palabra buscada); se declara porque recorrieron el
   fichero entero.
4. **Cinco negativas de la guardia por formas que `CLAUDE.md` ya da por negadas** (arriba). Todas se
   resolvieron con la forma que proponía la guardia.
5. **D5 tocó también el paso 9 de `entregar-rama`**, no solo «El mensaje final a Aleks»: el paso
   decía que el run del último commit se anota, y ahora dice que va en el mensaje final, para no
   contradecirlo.
6. **La línea 2 del README de runbooks** dice lo que la carpeta tiene hoy en una frase con los
   temas, y que F33 todavía no tiene runbook: el encargo pedía «dice lo que la carpeta tiene hoy»,
   sin forma.

## Lo que no pude medir

- Qué texto de `CLAUDE.md` fija `tests/unit/test_guardia_claude.py`, que `LECTURA.md` veta (auditor,
  «Lo que no pude comprobar»): no se abrió. Los cambios de D2 y D4 en `CLAUDE.md` pasaron el
  `make check` de F1 (4278 passed), que lo corre.
- Si la rama es la siguiente de la hoja: saberlo pide «Marcador», que `LECTURA.md` veta; el encargo
  dice por qué va ahora.
- Que los cierres de F40m y F40n siguieran `cerrar-rama` leyéndola tras un `/cerrar-rama.` (D1d): lo
  midió el auditor en `HISTORIA.md:27726` y `:28006` (auditor, 19); la sesión no leyó esas líneas.
- Que una cita con la forma del test en la fila de ERRORES-RECURRENTES de un cierre futuro se
  resuelva: depende de lo que escriba ese cierre («Para Aleks», 2).

## Para Aleks

1. **La coautoría de los otros bloques de RITUAL** (auditor, 30): D1c explica en prosa que el commit
   de estado va sin la línea de coautoría. Los bloques de la fila de HOLDOUT del día y del
   `chore(cierre)` también van con `-m` y sin ella, y el `chore(cierre)` de F40n (fc7a2625) sí la
   llevó. Esta rama no lo decide: si el consultor quiere la misma frase para esos dos bloques, es
   otra línea de prosa.
2. **Desde D7, todo `ERRORES-RECURRENTES.md` está bajo el test de las citas de RITUAL** (auditor,
   herencia 4), también la fila que añade cada `chore(cierre)`. Si esa fila cita RITUAL con la forma
   «`RITUAL.md`, «…»», la cita tiene que resolverse o el `make check` del `chore(cierre)` sale en
   rojo; y si un día cambia un encabezado de RITUAL citado así en una fila de rama, el test pide
   tocar una fila que no se edita. Hoy ninguna fila de rama tiene esa forma.
3. **El push a `fix/`**: el resultado, en «La CI».

## Para la orden de cierre

1. **La deuda «De trabajo/textos-de-infraestructura queda sin resolver…»** (`docs/state/DEUDA.md:117`),
   parte por parte:
   - de lo que lista `TEXTOS-DE-INFRAESTRUCTURA.md`, «Para la orden de cierre», 4:
     - CLAUDE.md, el auditor-encargo y fase-cero frente al veto de ADR de LECTURA.md: **pagado**
       (D4b);
     - el punto 5 del auditor-encargo frente a «Marcador»: **pagado** (D4c);
     - `docs/runbooks/README.md` sin dos runbooks: **pagado** (D6);
     - la remisión vieja a «PROJECT_STATE.md, Technical Debt» de `DECISIONES-DE-PROCESO.md:28`:
       **sin pagar** (ruta protegida en esta rama; es también de la deuda 107);
     - `ERRORES-RECURRENTES.md:30`: **pagado** (D7);
     - el caso del `Makefile` de entregar-rama sin el consultor antes: **pagado** (D2);
     - la letra e) sin su excepción: **pagado** (D2b);
   - del consultor y de su auditor:
     - el veto de LECTURA.md a `ambiguedades.yaml` frente a CLAUDE.md, AMBIGUEDADES.md y
       activar-sesion: **pagado en esos tres y en LECTURA.md** (D4a). **Sin tratar**: seis textos
       más lo nombran sin remitir al veto (`.claude/agents/revisor.md:89`,
       `docs/runbooks/SESION-DE-PREGUNTAS.md:111,121,253`, `docs/runbooks/ACTIVAR-A35-A44.md:196`,
       `docs/runbooks/ENTRADA-MARZO.md:140`, `docs/state/README.md:43,176`; decisión de la sesión
       1). El veto mismo dura lo que dure la deuda 108;
     - la letra a) sin quién: **pagado** (D2a);
     - los tres formatos que RITUAL no fijaba: **pagado** (D3);
     - el test de las citas sin ERRORES, LECTURA ni DECISIONES: **pagado** (D7); que da por buena
       una cita corta (cualquier prefijo de un encabezado, `test_skills.py:234`): **sin pagar** (D7:
       «Nada más del test cambia»);
     - dónde queda el run de fix/ del commit de la entrega: **pagado** (D5).

   Si la orden lo quiere así, una línea que sustituya a la 117 con lo que queda (la propone la
   sesión; la decide la orden):

   ```
   - De trabajo/textos-de-infraestructura y trabajo/restos-de-textos queda sin resolver: la remisión vieja a «PROJECT_STATE.md, Technical Debt» de docs/runbooks/DECISIONES-DE-PROCESO.md:28 (también de la deuda de las remisiones viejas); que el test de las citas de RITUAL de tests/unit/test_skills.py da por buena una cita corta (cualquier prefijo de un encabezado); y que seis textos que D4a de trabajo/restos-de-textos no tocó nombran knowledge/spec/ambiguedades.yaml sin remitir al veto de docs/runbooks/LECTURA.md (RESTOS-DE-TEXTOS.md, «Para la orden de cierre», 1). Dueño: la próxima rama de textos de infraestructura.
   ```
2. **La deuda «Qué se hace si un cierre se corta…»** (`docs/state/DEUDA.md:116`) tiene por dueño
   «la próxima rama de textos de infraestructura», que es esta, y el encargo la dejó fuera (auditor,
   herencia 5). La orden dice si se reescribe su dueño.
3. **La entrada G.13 propuesta** para el «Carril: guardias y deuda», con la forma de G.12:

   ```
   ### G.13 · Los restos de los textos de trabajo
   - **Refs:** —
   - **Qué es:** los huecos conocidos de los textos de trabajo/textos-de-infraestructura, cerrados: cerrar-rama propone el tag desde «Last Stable Commit» y dice qué hacer con un /cerrar-rama mal tecleado; RITUAL dice el test saltado sin contrato, el commit de estado sin coautoría, los formatos del registro y de las cabeceras de PROJECT_STATE.md, y dónde queda el run de fix/ de la entrega; CLAUDE.md dice quién rodea y la excepción de la letra e); LECTURA.md, CLAUDE.md, el auditor-encargo y fase-cero dicen lo mismo de un ADR vetado y de ambiguedades.yaml; el README de runbooks, completo; test_skills.py mira también ERRORES-RECURRENTES.md, LECTURA.md y DECISIONES-DE-PROCESO.md (encargo de trabajo/restos-de-textos, D1 a D7).
   - **Depende de:** G.12.
   - **Quién:** la sesión, con el encargo del consultor.
   - **Hecho cuando:** RITUAL, cerrar-rama, entregar-rama, abrir-rama, LECTURA.md, el auditor-encargo, fase-cero y CLAUDE.md dicen lo mismo del último tag, de una negativa de la guardia y de un ADR vetado (RESTOS-DE-TEXTOS.md, §5); test_las_citas_de_ritual_existen recorre los tres textos nuevos y pasa.
   - **Estado:** HECHA (`trabajo/restos-de-textos`, `stable/F40o-restos-de-textos`; RESTOS-DE-TEXTOS.md).
   ```
4. **La Next Action no cambia**: el encargo no lo pide y la rama no deja ninguna letra hecha.
5. **Medidas**: `PROJECT_STATE.md` pesa 10.278 bytes en la rama (`wc -c`; 10.168 en `main`);
   `docs/state/DEUDA.md` tiene 94 viñetas (`grep -c '^- '`), las mismas que en `main`.
6. **Exposiciones**: ninguna. La fila del día dice «Ninguna» y «No».

## La CI

Este informe va dentro del commit de la entrega, que se empuja como `fix/restos-de-textos`: su run
no puede estar aquí (D5). Lo trae el commit siguiente, el del informe del revisor, y el run de ese
último commit va en el mensaje final a Aleks.

## El informe del revisor

Se lanza con este informe terminado y el run de fix/ de la entrega ya visto; su informe, tal cual,
va en el commit siguiente.

## Estado

Entregada: D1 a D7 hechos, con la fase 0 y F1 sellados; falta la pasada del revisor, que va con
el informe terminado y el run de fix/ ya visto.
