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
| 107 | remisiones viejas a «PROJECT_STATE.md, Technical Debt» | se deja: de los ficheros del contrato, las remisiones viejas a esa sección son dos: `ERRORES-RECURRENTES.md:34` («(Technical Debt)», en la celda de un patrón) y `PROJECT_STATE.md:34` («…el sesgo de enero depende de diciembre (Technical Debt).», en la entrada I de la Next Action, que el encargo no deja tocar); `ERRORES-RECURRENTES.md:42` dice de dónde se copiaron los errores, y es historia, como las diez menciones de las filas de rama de «La tabla» (62 a 156; `git grep -c "Technical Debt"` da 12 líneas en el fichero), que no se editan; `CLAUDE.md:105`, `PROJECT_STATE.md:74` y las de RITUAL nombran la sección o su historia, no la dan como sitio de la deuda (precisado tras el hallazgo a4 del revisor y su s1 de la segunda pasada), y el encargo deja de ERRORES solo la celda de la 30; la de `DECISIONES-DE-PROCESO.md:28` está en una ruta protegida |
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
| `auditor-encargo` | — | — | 47-51: lo mismo, salvo que el encargo levante el veto nombrándolo y diciendo qué sección se lee (lo de la sección, tras b2) |
| `fase-cero` | — | 45-46: la regla de `CLAUDE.md`, entera | 84-88: lo mismo que LECTURA |
| `CLAUDE.md` | — | 342-366: la regla entera, a) con quién rodea y e) con la excepción del `chore(cierre)` | 216-223: lo mismo que LECTURA |

Dicen lo mismo. Las tres formas de nombrar el último tag (RITUAL 340, cerrar-rama 40, abrir-rama
49-59) leen «Last Stable Commit»; RITUAL fija además los formatos que abrir-rama cruza. Las seis
menciones de una negativa remiten a la regla de `CLAUDE.md` o dicen lo que dice una de sus letras.
Las cuatro de un ADR vetado dicen la misma cosa: el veto se levanta si el encargo nombra el ADR y
dice qué sección se lee, y si no, «sin contrastar: ADR vetado por LECTURA.md» y decide el consultor
(tras el hallazgo b2 del revisor, los tres textos que no lo decían nombran también la sección, como
LECTURA.md). Y RITUAL, en el registro del cierre, dice ahora (224-227 tras el hallazgo b1; en
095ed69c, 224-226 decían que la rama siguiente «toma por último tag» el primer `stable/` del
registro) que la rama siguiente lee el último tag de `PROJECT_STATE.md` y lo cruza con HISTORIA,
como `abrir-rama`.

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
| 32 | Push como `fix/restos-de-textos` y la CI de fix/ ACEPTADA del último commit | Hecho | «La CI»: el run 48900172601 de la entrega; el del último commit, en el mensaje final (D5) |
| 33 | Revisor con el informe terminado, el run visto y su alcance; segunda pasada si se arregla algo | Hecho, con la desviación 7 | «El informe del revisor»: tres pasadas |
| 34 | El informe con todas sus secciones, en su orden, y la frase final | Hecho con la entrega | este fichero |

## Negativas de la guardia

| Hora (`date`) | Comando | Lo que dijo la guardia | Lo que se hizo |
|---|---|---|---|
| 16:21:47 | un `for c in 6db8914f fc7a2625 df210502; do … git log -1 --format=%B $c …; done` con otras lecturas detrás | «`git log` con un argumento que se construye al ejecutarse. Como reescribirlo: rutas LITERALES, sin `$VAR`…» | la forma que propone: tres `git log -1 --format=%B <sha> \| grep -c "Co-Authored-By"` con el sha literal. La forma del bucle ya la da por negada CLAUDE.md («Trampas medidas») |
| 16:23:53 | un `git grep … \| sort \| uniq -c` seguido, por descuido, de un bucle vacío `for n in 1; do :; done` | «ejecutar `:`: antes, en el mismo comando, va `git grep …`» | el mismo `git grep` sin el bucle, que sobraba |
| 16:53:30 | `uv run python` de un guion de la carpeta de trabajo que hacía `sys.path.insert(0, str(raiz / …))` con la raíz de un argumento | «cambia `sys.path` con un valor que no se calcula. Como reescribirlo: el modulo o el guion por una ruta o un nombre LITERAL» | la forma que propone: el guion, con la ruta de `tests/unit` literal en `sys.path.insert` |
| 16:53:45 | `for_lines="5 7 …"; sed -n -e 5p … docs/state/DEUDA.md` (una asignación que sobraba) | «el nombre de entorno `for_lines` no esta en la lista cerrada (`NOMBRES_DE_ENTORNO`)… Como reescribirlo: sin esa variable» | la forma que propone: el `sed -n` sin la asignación |
| 18:08:21 | `git commit … && git log --oneline -1 && git status --short && date "+%Y-%m-%d %H:%M:%S"` (el commit de F1 con un `date` detrás) | «ejecutar `date`: antes, en el mismo comando, va `git commit …`» | el commit solo, y el `date` en su propia llamada (la forma que da `CLAUDE.md`) |
| 19:06:25 (del revisor, segunda pasada) | un `grep -rn … --include=*.md .` sobre el repo entero | negado por el punto 3 (capturas de Analytics e imágenes del material adicional); no imprimió nada | el revisor lo repitió con `grep -c` fichero por fichero; fue un error suyo contra `LECTURA.md` («Cómo se mira sin abrir») |
| 19:09:19 (del revisor, segunda pasada) | `gh run view … --json jobs --jq '…select…'` | «consulta de CI y espera en el mismo comando» | la forma que propone: `gh run view 48900172601 -v` suelto |
| 19:09:50 (del revisor, segunda pasada) | `sed -n '219,222p' CLAUDE.md \| python -c …` | «antes, en el mismo comando, va `sed`» | renunció a medir con Python; midió con `sed -n '221p' CLAUDE.md \| wc -m` |
| 19:14:02 (del revisor, tercera pasada) | unos `sed -n … docs/validation/RESTOS-DE-TEXTOS.md \| …` con un `date "+%H:%M:%S"` detrás | «ejecutar `date`: antes, en el mismo comando, va `sed -n …`» | la forma que propone: `date` en su llamada y el resto sin él |

Las cinco primeras filas son de la sesión; las cuatro últimas, del revisor (tres de su segunda
pasada y una de la tercera). De las cinco de la sesión, tres se negaron por formas que `CLAUDE.md`
(«Trampas medidas») ya da por negadas: una ejecución detrás de otra (16:23:53, el `:` del bucle
vacío detrás del `git grep`; y 18:08:21, el `date` detrás del commit) y una asignación fuera de
`NOMBRES_DE_ENTORNO` (16:53:45). Las otras dos se negaron por reglas de la guardia que
`CLAUDE.md` no nombra: la de las 16:21:47, por «`git log` con un argumento que se construye al
ejecutarse» (el `$c` del bucle); y la de las 16:53:30, por `sys.path` sin un valor literal («un
valor que no se calcula», en palabras de la guardia; la regla la cita su mensaje: la respuesta a
la parada de la fase 0 de `trabajo/guardia-g1`, punto 9). En las cinco, la forma que propuso la
guardia funcionó: ninguna negó algo que no tuviera una forma admitida, así que ninguna pide
corrección de la guardia. Son descuidos de la sesión: la desviación 4. (Corregido tras los
hallazgos a1, s5 y t3 del revisor: decía que las cinco, y después cuatro, estaban en «Trampas
medidas».)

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
4. **Cinco negativas de la guardia por descuidos de la sesión** (arriba): tres, formas que
   `CLAUDE.md` ya da por negadas; dos (el argumento de `git log` que se construye al ejecutarse y
   `sys.path` sin literal), por reglas de la guardia que `CLAUDE.md` no nombra. Todas se
   resolvieron con la forma que proponía la guardia.
5. **D5 tocó también el paso 9 de `entregar-rama`**, no solo «El mensaje final a Aleks»: el paso
   decía que el run del último commit se anota, y ahora dice que va en el mensaje final, para no
   contradecirlo.
6. **La línea 2 del README de runbooks** dice lo que la carpeta tiene hoy en una frase con los
   temas, y que F33 todavía no tiene runbook: el encargo pedía «dice lo que la carpeta tiene hoy»,
   sin forma.
7. **Sin cuarta pasada del revisor.** Los arreglos de la tercera (cuatro menores, todos del texto
   de este informe) no pasaron por otra pasada («El informe del revisor», lo hecho con la tercera).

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

- **Run 48900172601**, sobre 95413330 (la entrega), empujado a las 18:43:14 (`date`) con
  `git push origin trabajo/restos-de-textos:refs/heads/fix/restos-de-textos` (el clasificador lo
  dejó pasar). `gh run view 48900172601 -v`: `failure`, el único paso en rojo «Run make check»;
  `gh run view 48900172601 --log-failed`: una sola línea `FAILED`,
  `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, y el resumen
  `1 failed, 4180 passed, 103 skipped`. **Es la CI de fix/ ACEPTADA** (`RITUAL.md`, «Antes del
  merge: la CI de Linux»). Ningún run cancelado ni relanzado.
- El run del último commit de la rama, el que trae el informe del revisor, no puede estar aquí (D5):
  va en el mensaje final a Aleks, y el PASO 1 de la orden de cierre lo comprueba y lo añade.
- **Run 48908042908**, sobre 0124193b (el último commit, el del revisor), empujado a las 19:45:09
  (`date`) con el mismo comando. Comprobado el 2026-12-11, tras la orden: `gh run view 48908042908
  --json headSha,conclusion` da `0124193b5d6f68797c58bc9f4ea94245dd7d3a1d failure`;
  `gh run view 48908042908 -v`, el único paso en rojo «Run make check»; `--log-failed`, una sola
  línea `FAILED`, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, el resumen
  `1 failed, 4180 passed, 103 skipped` y `make: *** [Makefile:51: test] Error 1`. **Es la CI de
  fix/ ACEPTADA.** Ningún run cancelado ni relanzado. (añadida en el PASO 1 de la orden de cierre)

## El informe del revisor

Una pasada sobre 95413330, con el informe terminado y el run 48900172601 ya visto, con el alcance
del encargo, la LECTURA del encargo copiada entera y el comando de HOLDOUT con `-U0`. Su informe,
tal cual (en cita, para que sus encabezados no cuenten como cabeceras de este):

> ## Informe del revisor · trabajo/restos-de-textos · 2026-12-11
>
> Ninguno de los dos ejes tiene un hallazgo que bloquee. Hay uno que importa: una afirmación del informe sobre la guardia que su fuente no sostiene. Hay además cinco menores.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 1 importa, 3 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | El informe dice que las cinco negativas de la guardia eran «formas que `CLAUDE.md` («Trampas medidas») ya da por negadas (…, `sys.path` sin literal)». La desviación 4 lo repite: «Cinco negativas de la guardia por formas que `CLAUDE.md` ya da por negadas». Pero `CLAUDE.md` no nombra `sys.path` en ningún sitio. La negativa de las 16:53:30 sí está medida. Lo que la cita no sostiene es que `CLAUDE.md` ya la diera por negada. Se cae a la vez el «ninguna pide corrección» que se apoya en eso. Es el punto 5 del alcance: ningún texto afirma de la guardia nada que no esté medido. | `docs/validation/RESTOS-DE-TEXTOS.md:400-403` y `:417-418`. `grep -n -c "sys.path" CLAUDE.md` da `0`. `grep -rn -l "sys.path" docs/runbooks .claude/skills` solo da `docs/runbooks/ERRORES-RECURRENTES.md`, en filas de rama. |
> | a2 | menor | La línea nueva de D4a en «Ambiguedades» va pegada, sin línea en blanco, al párrafo de las guardias. En Markdown queda dentro de ese párrafo, detrás de «fuentes documentales).». | `CLAUDE.md:237-240` |
> | a3 | menor | El comentario ampliado del test parte mal la línea: queda una línea corta suelta, «# CLAUDE.md citan apartados», antes de «# y frases de RITUAL.md…». | `tests/unit/test_skills.py:180-183` |
> | a4 | menor | §2.2, deuda 107, dice que «de los ficheros del contrato, solo `ERRORES-RECURRENTES.md:34` y `:42` hablan de Technical Debt». En el contrato hay más menciones. Lo que el informe quiere decir es que son las únicas **remisiones viejas**. | `RESTOS-DE-TEXTOS.md:110`. `git grep -n -o "Technical Debt" main -- …` da también `CLAUDE.md:105`, `PROJECT_STATE.md:34,74` y `RITUAL.md:253,256,537`. |
>
> Comprobado sin hallazgos:
> - **El contrato.** `uv run python scripts/contrato_rama.py` da «CONTRATO: 18 ficheros dentro del contrato de trabajo/restos-de-textos (riesgo bajo, artefacto docs/validation/RESTOS-DE-TEXTOS.md, tramo 'Carril: guardias y deuda', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-11 para trabajo/restos-de-textos, estadiada».
> - **Las tres comprobaciones del contrato:**
>   - `uv run botsito state check` da `OK: rama 'trabajo/restos-de-textos' …`.
>   - El pytest de los cinco ficheros sale todo en verde (105 tests, ningún fallo).
>   - `make check` no lo ejecuto. Su evidencia es `make-check.log` (18:42): «4278 passed, 6 xfailed», «SELLO: make check en verde sobre el arbol cef52acd79b9…» y «PICO DE MEMORIA … 580 MiB». `git rev-parse HEAD^{tree}` da `cef52acd…`, así que el sello es del árbol de 95413330.
>   - Los sellos de §6 casan con el árbol de cada commit: 32d2bf48 da `b7f5eefc`, ed5c57f4 da `5087140b` y 095ed69c da `6bb408df`.
> - **Los trailers `Fuente:`.** Ningún commit de la rama toca `knowledge/spec` ni `knowledge/cases` (`git log … -- knowledge/spec knowledge/cases` sale vacío).
> - **El holdout y el material.**
>   - El diff `-U0` de HOLDOUT-EXPOSICIONES trae una sola fila, la del 2026-12-11. Dice «Ninguna» y «No», y nombra la rama.
>   - Nada toca `knowledge/cases/holdout`.
>   - Ninguna lectura de material declarada.
> - **Los regímenes de cambio.** Nada en `knowledge/evidence`, `knowledge/feedback`, `data/manifests`, el corpus ni `libros.yaml` (`git diff --name-status`).
> - **Ambigüedades y ADR.** `ambiguedades.yaml` sin diff; ningún ADR nuevo ni cambiado.
> - **Los informes cerrados.** Ningún `docs/validation/*.md` de `main` cambia, salvo HOLDOUT, que se mira por el punto 3.
> - **Las tres guardias de `cita`.** No aplica: no se toca la spec.
> - **HISTORIA.** Solo una suma al final (+97 −0, un solo trozo en la 28141), con el encabezado «# Archivo 109 · PROJECT_STATE.md de main en 6db8914f». Las líneas 28144-28237 pesan 10.168 bytes, lo mismo que `git show main:PROJECT_STATE.md | wc -c`.
> - **`PROJECT_STATE.md`.** Solo cambian la cabecera y las líneas «desde el Archivo 109». La Next Action no se toca.
> - **Ningún guion que escriba y ninguna copia suelta.** `git status --short` vacío; los únicos ficheros añadidos son `contrato.yaml`, el encargo y el informe.
> - **Citas del informe contra su fuente:**
>   - el run 48735226589 sobre e35f1ebc, en df210502: `TEXTOS-DE-INFRAESTRUCTURA.md:977`, y `git log -1 df210502`;
>   - la coautoría 0/1/1 de 6db8914f, fc7a2625 y df210502: `git log -1 --format=%B <sha> | grep -c Co-Authored-By`;
>   - «/cerrar-rama.» en F40m y F40n: `HISTORIA.md:27726` y `:28006`;
>   - el run 48826806482 sobre 6db8914f en `success`: `gh run view`;
>   - `PROJECT_STATE.md` pesa 10.278 en la rama y 10.168 en `main`, y su línea 19 dice 2445 funciones;
>   - DEUDA tiene 94 viñetas;
>   - `docs/runbooks` tiene 18 ficheros.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 0 importa, 2 menor. Requisitos: 35 hechos (dos de ellos hechos de otra forma, declarados), 2 parciales (pendientes del commit siguiente), 0 no hechos.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Abrir con `abrir-rama`; el encargo, tal cual | Hecho | 32d2bf48; `A docs/encargos/trabajo-restos-de-textos.md` |
> | 2 | La base, comprobada; decir si el paso 1 nuevo casó | Hecho | `RESTOS-DE-TEXTOS.md:14-37`. Recomprobado: `gh run view 48826806482` da success sobre 6db8914f…. |
> | 3 | El contrato, tal cual | Hecho | `contrato.yaml:1-40` frente a `encargo:18-22` |
> | 4 | De HOLDOUT solo la fila del día, de HISTORIA solo el Archivo, de ERRORES solo la celda de la 30 | Hecho | El diff `-U0` de HOLDOUT da una fila. HISTORIA: un trozo `+28141,97`. ERRORES: un solo trozo `@@ -30 +30 @@`, y el `--word-diff` solo cambia «Linux, si la rama toca la plataforma»→«Linux» y «Linux en verde»→«fix/ ACEPTADA», en la tercera celda. |
> | 5 | Ningún hook, `settings.json`, `.github`, `Makefile`, `src`, `scripts`, `knowledge`, `mql5`, ADR, hoja ni Next Action | Hecho | `git diff --name-status main...HEAD`: 18 rutas, todas del contrato |
> | 6 | Ningún bloque de código de RITUAL | Hecho | Líneas que abren o cierran bloque: 36 en `main` y 36 en la rama. `git diff … RITUAL.md | grep -c '^[-+] *```'` da 0, y todas las líneas añadidas o quitadas están fuera de los bloques. |
> | 7 | Ningún test se borra ni se relaja | Hecho | Solo cambia `test_skills.py`: +3 rutas en `textos_que_citan_ritual` (`:207-209`) y su comentario. `problemas_de_las_citas_de_ritual` sigue con `== []`. |
> | 8 | `DECISIONES-DE-PROCESO.md` sin tocar | Hecho | Sin diff |
> | 9 | DEUDA sin cambios; lo pagado de la 117, parte por parte | Hecho | Sin diff. `RESTOS-DE-TEXTOS.md:454-485` cubre las siete partes de `TEXTOS-DE-INFRAESTRUCTURA.md:692-711` y las del consultor. |
> | 10 | «Si un cierre se corta» no entra | Hecho | Ningún texto lo trata; deuda 116 en `:486-488` |
> | 11 | G.1, G.4, el cierre preaprobado y las skills nuevas no entran | Hecho | Ninguna skill nueva en el diff |
> | 12 | A-56 ni se abre ni se corrige | Hecho | `knowledge/` sin diff |
> | 13 | D1a | Hecho | `.claude/skills/cerrar-rama/SKILL.md:40` |
> | 14 | D1b, sin recuento | Hecho | `RITUAL.md:289-292` y `:425-426` |
> | 15 | D1c | Hecho | `RITUAL.md:434-436` |
> | 16 | D1d | Hecho | `cerrar-rama/SKILL.md:23-27` |
> | 17 | D2a | Hecho | `CLAUDE.md:346-351` |
> | 18 | D2b | Hecho | `CLAUDE.md:361-364` |
> | 19 | D2, el `Makefile` de `entregar-rama` | Hecho | `entregar-rama/SKILL.md:46-50`; casa con `CLAUDE.md` d) |
> | 20 | D3, en prosa, donde RITUAL describe cada pieza | Hecho | `RITUAL.md:224-226` y `:354-358` |
> | 21 | D4a | Hecho | `LECTURA.md:26-31`, `CLAUDE.md:238-240`, `AMBIGUEDADES.md:6-9`, `activar-sesion/SKILL.md:32-35`. Los seis textos de fuera, declarados en `:467-472` (decisión 1). |
> | 22 | D4b | Hecho de otra forma (declarado) | `auditor-encargo.md:48-51`, `fase-cero/SKILL.md:86-88`, `CLAUDE.md:219-222`. `LECTURA.md:51-56` cambia una frase que el encargo no nombraba (decisión 2, desviación 2). |
> | 23 | D4c | Hecho | `auditor-encargo.md:73-74` |
> | 24 | D5 | Hecho | `RITUAL.md:119-122`; `entregar-rama/SKILL.md:121-122` y `:129-133` |
> | 25 | D6 | Hecho | `docs/runbooks/README.md:2-6` y `:54-56` (17 entradas `- \``, frente a 17 runbooks) |
> | 26 | D7: el rojo sin commitear, después la celda | Hecho de otra forma (declarado) | §4 (`RESTOS-DE-TEXTOS.md:302-317`); el comentario del test, en la desviación 1 |
> | 27 | FASE 0 en un commit; «## Decisiones de la sesión (sin parada)»; ninguna cabecera con la palabra de la parada en mayúsculas | Hecho | ed5c57f4 solo toca el informe. `grep -n "^#"` del informe: la 212 es esa, y no hay ninguna con PARADA (`grep -c PARADA` da 0). Dice por qué no paró: `:214-217`. |
> | 28 | 0.0 | Hecho | `:44-65` |
> | 29 | 0.1 | Hecho | Recontado con `git grep -n -i -o … main -- <13 ficheros>`: sale 36 veces y todas están en la tabla `:72-92` (cerrar-rama 35 y 47; entregar 43; fase-cero 45; activar 99; auditor 59; CLAUDE 225, 336, 340 y 341; AMBIGUEDADES 3, 15 y 28; LECTURA 26 y 27; README 2; RITUAL 150, 467 y 500; ERRORES 68, 71, 86, 100, 114, 116, 117, 118, 137, 139, 140, 143 y 156). Cada una, con «se cambia» o «no se toca» y su motivo. |
> | 30 | 0.2 | Hecho | `:97-115` |
> | 31 | 0.3, el auditor antes del inventario | Hecho | `:117-121` |
> | 32 | F1 en un commit, el test primero, y la tabla | Hecho | 095ed69c; §4 y §5 |
> | 33 | El orden de cada commit, la fila del día, `date`, ningún guion que escriba y la ortografía | Hecho | Los sellos casan con los árboles; la fila entra en 32d2bf48 |
> | 34 | Push a `fix/` y la CI de fix/ ACEPTADA del último commit | Hecho | `gh run view 48900172601`: `fix/restos-de-textos`, sha `95413330…`, `failure`. `--log-failed` da un solo `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo` y «1 failed, 4180 passed, 103 skipped». |
> | 35 | El revisor con su alcance, y su informe pegado | Parcial (en curso) | Este informe; se pega en el commit siguiente |
> | 36 | El informe con todas las secciones del encargo | Hecho | Cabeceras `:14-516`; G.13 con la forma de G.12 (`:491-499`); el tamaño de PS y las viñetas, en `:501-502` |
> | 37 | La frase final «Rama lista para revisión, NO cerrada.» | Parcial (pendiente) | `## Estado` (`:516-519`) todavía no la lleva |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | menor | Tabla de F1, sobre el último tag. RITUAL dice que «la rama siguiente toma por último tag el primer `stable/` del tramo del último registro». Pero `abrir-rama` lo saca de `PROJECT_STATE.md` («Stable Main State» y «Last Stable Commit»), y HISTORIA solo lo cruza. No hay contradicción en el resultado, pero la frase de RITUAL hace de HISTORIA la fuente. | `RITUAL.md:224-226` frente a `.claude/skills/abrir-rama/SKILL.md:49-54` |
> | b2 | menor | Tabla de F1, sobre un ADR vetado. La tabla dice que los cuatro textos dicen «la misma cosa con las mismas palabras», y no del todo. LECTURA levanta el veto si «el encargo dice qué sección se lee» (y «Quién manda» pide nombrarla y decir qué tramo y para qué). Los otros tres dicen «si … el encargo no levanta el veto nombrandolo», sin la sección. Lo atenúa que los tres remiten a «Quién manda». | `LECTURA.md:50-53`; `auditor-encargo.md:48-49`; `fase-cero/SKILL.md:86-87`; `CLAUDE.md:219-220`; la frase de la tabla, en `RESTOS-DE-TEXTOS.md:337-338` |
>
> Sobre el alcance:
> - **(1)** Ningún test se relajó, ni cambiaron hooks, `settings.json` o bloques de RITUAL (requisitos 5-7).
> - **(2)** De ERRORES solo cambió la celda 30 (requisito 4).
> - **(3)** El inventario está completo (requisito 29).
> - **(4)** No hay contradicciones; solo los matices b1 y b2. El último tag sale de «Last Stable Commit» en `RITUAL.md:340`, `cerrar-rama:40` y `abrir-rama:49-59`. Las negativas remiten todas a la regla de `CLAUDE.md`, y la excepción del `chore(cierre)` está en `CLAUDE.md:361-364` y en `RITUAL.md:518-520`.
> - **(5)** Los textos nuevos del repo no afirman de la guardia nada sin medir. Lo único que se aparta es el informe, en el hallazgo a1.
>
> ### Lo que no pude comprobar
> - **El orden dentro de F1.** «Primero el test de D7, visto en rojo; después los textos»: solo hay un commit, así que el orden en el árbol de trabajo descansa en lo que dice el informe (el rojo a las 17:30:30).
> - **Los `make check` de 32d2bf48, ed5c57f4 y 095ed69c.** Su log ya no existe: queda solo el del último. Los sellos que da el informe sí casan con los árboles.
> - **Las 23 citas de RITUAL que cuenta el informe.** No conté el número. El test que las comprueba pasa.
> - **Qué texto de `CLAUDE.md` fija `tests/unit/test_guardia_claude.py`.** Está vetado por `LECTURA.md`; no lo abrí.
> - **Que la sesión respetara la LECTURA del encargo en todas sus lecturas.** No deja rastro en el repo, salvo lo que declara la desviación 3.
> - **El run de CI del commit que pegará este informe.** No existe todavía.
>
> ### Comandos ejecutados
> 1. Read `docs/runbooks/LECTURA.md`
> 2. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
> 3. Read del encargo, de `contrato.yaml` y de `docs/validation/RESTOS-DE-TEXTOS.md` (entero, en dos tramos)
> 4. `uv run python scripts/contrato_rama.py`
> 5. `git diff main...HEAD -- .claude/ CLAUDE.md docs/runbooks/ tests/unit/test_skills.py PROJECT_STATE.md`
> 6. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
> 7. `git diff --name-status main...HEAD`; `git diff --numstat main...HEAD -- docs/state/HISTORIA.md`; las cabeceras del diff `-U0` de HISTORIA
> 8. `git diff -U0 main...HEAD -- docs/state/HISTORIA.md | grep -n "^+#" | head -5`; `wc -l` de HISTORIA y del PS de `main`
> 9. `uv run botsito state check`
> 10. `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_estado_sesion.py -q`
> 11. `ls -la make-check.log`; `grep -n "SELLO\|PICO DE MEMORIA\|passed\|failed" make-check.log`; `git log -1`
> 12. `git rev-parse HEAD^{tree} 095ed69c^{tree}`; `git log … main..HEAD -- knowledge/spec knowledge/cases`; los trailers de coautoría de la rama
> 13. El recuento de líneas de bloque de RITUAL en `main` y en la rama, y en el diff
> 14. `git diff -U0` y `--word-diff` de ERRORES-RECURRENTES
> 15. `grep -n "^#"` y `grep -n "Antes del tag\|ACEPTADA"` de RITUAL
> 16. Read de `cerrar-rama/SKILL.md`, de `abrir-rama/SKILL.md:40-69`, de `RITUAL.md:68-147`, `:210-299` y `:330-529`, y de `entregar-rama/SKILL.md:36-135`
> 17. `git log -1` de df210502, e35f1ebc y fc7a2625; `grep -n -o` de los ids en TEXTOS; las cabeceras de TEXTOS
> 18. Read de `TEXTOS-DE-INFRAESTRUCTURA.md:955-1031` («Revisión del consultor…») y `:658-714` («14. Para la orden de cierre»)
> 19. `grep -n -i "tag"` y `grep -n -i "negativa|se rodea|niega|nego"` sobre los textos de la tabla de F1
> 20. `sed -n '27998,28140p' HISTORIA | grep -o …skipped…`
> 21. Read de `tests/unit/test_contrato_rama.py:238-249`; `grep -rl -e show-current -e contrato.yaml tests/`; `grep -c` y `grep -n skip` en cuatro tests
> 22. `git grep -n -i -o` (el inventario 0.1) sobre los 13 ficheros del contrato en `main`
> 23. `git rev-parse` de los árboles de ed5c57f4 y 32d2bf48; `wc -c` de PS (rama y `main`); `sed -n 19p` del PS de `main`; `grep -c '^- '` de DEUDA; `ls docs/runbooks | wc -l`; `grep -n` de las líneas nuevas (ambigüedades, «sin contrastar», «El mensaje final del cierre» y las letras a-f de `CLAUDE.md`)
> 24. `head` de `ACTIVAR-A35-A44.md`, `LAMINAS.md` y `DEMO-FTMO.md`; `ls docs/runbooks`; `grep -c` de las entradas del README
> 25. `gh run view 48900172601 --json …`; `gh run view 48900172601 --log-failed | grep -E …`
> 26. `git grep -n -c` y `-o "Technical Debt"` sobre el contrato en `main`; `sed -n` de `RITUAL:535-538` (en `main`) y de `DEUDA:107`; `sed -n '34p;42p'` de ERRORES
> 27. `sed -n '27726p;28006p'` de HISTORIA
> 28. Los tres `git log -1 --format=%B <sha> | grep -c "Co-Authored-By"`
> 29. `gh run view 48826806482 --json …`
> 30. Read de `CLAUDE.md:226-241` y de `tests/unit/test_skills.py:176-235`
> 31. `grep -c "sys.path" CLAUDE.md`; `grep -rn -l "sys.path" docs/runbooks .claude/skills`
> 32. `sed -n '28144,28237p' HISTORIA | wc -c` frente a `git show main:PROJECT_STATE.md | wc -c`
>
> Ficheros: `C:\Users\USER\Desktop\Bot v3\docs\validation\RESTOS-DE-TEXTOS.md`, `C:\Users\USER\Desktop\Bot v3\CLAUDE.md`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md`, `C:\Users\USER\Desktop\Bot v3\tests\unit\test_skills.py`

### Lo que se hizo con los hallazgos del revisor

- **a1 (importa), arreglado**: «Negativas de la guardia» y la desviación 4 dicen ahora que cuatro de
  las cinco son formas de «Trampas medidas» y que la de `sys.path` sale de una regla que cita el
  mensaje de la guardia y `CLAUDE.md` no nombra; el «ninguna pide corrección» se apoya ahora en que
  las cinco tenían una forma admitida y la forma propuesta funcionó.
- **a2 (menor), arreglado**: línea en blanco antes de la línea de D4a en «Ambiguedades» de
  `CLAUDE.md`.
- **a3 (menor), arreglado**: el comentario de `test_skills.py`, reflujado sin línea suelta. Al
  unir la línea suelta, las siguientes pasaban de 100 caracteres (`ruff check`, `line-too-long`):
  el bloque de comentario entero (líneas 180-189) se reflujó, con las mismas palabras.
- **a4 (menor), arreglado**: §2.2, deuda 107, precisa que la única remisión vieja del contrato es
  `ERRORES-RECURRENTES.md:34`, y que la 42 es historia.
- **b1 (menor), arreglado**: RITUAL, en el registro del cierre, dice que la rama siguiente lee el
  último tag de `PROJECT_STATE.md` y lo cruza con HISTORIA.
- **b2 (menor), arreglado**: `CLAUDE.md`, el `auditor-encargo` y `fase-cero` dicen ahora «nombrandolo
  y diciendo que seccion se lee», como LECTURA.md; y la frase de la tabla de §5 dice lo que dicen.
- Los requisitos 35 y 37 del eje (b), parciales, se completan en este commit.
- Por los arreglos, los números de línea de §3 y §5 son los de 095ed69c: en `CLAUDE.md` corren una
  línea desde la 238, por la línea en blanco de a2 (la «Ambiguedades» de D4a está en 239-241,
  la regla de la guardia en 343-367 y la cita de «El mensaje final del cierre» en la 365); en RITUAL, una desde la 227 (340 pasa a 341,
  353-358 a 354-359, 486 a 487 y 518-520 a 519-521).

### Segunda pasada, sobre los arreglos

Sobre el diff sin commitear de los arreglos de arriba (HEAD 95413330). Su informe, tal cual:

> ## Informe del revisor · trabajo/restos-de-textos · 2026-12-11 · segunda pasada
>
> Esta pasada mira los arreglos sin commitear sobre 95413330: `git diff HEAD` de los seis ficheros.
>
> Resumen: 0 bloquea, 1 importa, 4 menor. Los seis arreglos resuelven su hallazgo. Uno de ellos, el de a4, abre otro hallazgo.
>
> ### Hallazgos
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | s1 | importa | **El arreglo de a4 afirma algo que no es cierto.** El nuevo texto de §2.2 (deuda 107) dice que las demás menciones de «Technical Debt» del contrato, entre ellas `PROJECT_STATE.md`, «no remiten a ella como sitio de la deuda». Pero `PROJECT_STATE.md:34` acaba en «…el sesgo de enero depende de diciembre (Technical Debt).». Es la misma forma de remisión vieja que `ERRORES-RECURRENTES.md:34` («…sin haber evaluado nada (Technical Debt)»). La decisión «se deja» se sostiene igual, porque esa línea es de la Next Action y el encargo no deja tocarla. Lo que falla es el motivo escrito. Mi hallazgo a4 de la primera pasada ya era impreciso: daba a ERRORES:34 y :42 como las únicas remisiones viejas y no vio la de PS:34. | `RESTOS-DE-TEXTOS.md:110`; `sed -n '34p' PROJECT_STATE.md \| grep -o ".\{0,100\}Technical Debt.\{0,60\}"` da «…depende de diciembre (Technical Debt).» |
> | s2 | menor | La línea nueva de b2 en `CLAUDE.md` no se reajustó al ancho del párrafo. Mide unos 120 caracteres; la anterior mide 93 y las de alrededor rondan 100. | `CLAUDE.md:221`; `sed -n '221p' CLAUDE.md \| wc -m` da 121 |
> | s3 | menor | La nota de los números de línea dice que en `CLAUDE.md` las líneas «corren una línea desde la 221». No es así. El cambio de b2 sustituye 2 líneas por 2 (trozo `@@ -217,8 +217,8 @@`). El desplazamiento empieza en la 238, con la línea en blanco de a2 (trozo `@@ -235,6 +235,7 @@`). Las cifras que da después (239-241, 343-367 y 365) sí son correctas. | `git diff HEAD -- CLAUDE.md`; `grep -n` da 239, 343 y 365 |
> | s4 | menor | §5 mezcla numeraciones y queda con una celda vieja. La nota dice que los números de §3 y §5 son los de 095ed69c, pero la prosa nueva de §5 cita «RITUAL 224-227», que es la numeración nueva (en 095ed69c eran 224-226, como dice la propia tabla en la 326). Además, la fila del `auditor-encargo` sigue diciendo «salvo que el encargo levante el veto nombrándolo», sin la sección que b2 le añadió. | `RESTOS-DE-TEXTOS.md:326`, `:331`, `:341` y la nota en `:691-694` |
> | s5 | menor | Dos detalles de redacción en «Negativas de la guardia». Primero, el informe atribuye la negativa de las 16:23:53 a «un bucle `for` que fija una variable», pero el mensaje que copia la tabla es el de una ejecución detrás de otra («ejecutar `:`: antes, en el mismo comando, va `git grep …`»). Las dos formas están en «Trampas medidas», así que el recuento de cuatro se sostiene. Segundo, «`sys.path` con un valor calculado» invierte la palabra de la guardia, que niega «un valor que no se calcula»; la desviación 4 lo dice mejor: «sin literal». | `RESTOS-DE-TEXTOS.md:399`, `:405-407`; `.claude/hooks/guardia.py:4934` |
>
> ### Comprobado sin hallazgos
>
> 1. **Cada arreglo, contra su hallazgo:**
>    - **a1:** la regla de la guardia que cita el informe existe. `guardia.py:4847-4851` (`R_CARGA`) dice «respuesta del consultor a la PARADA de la fase 0 de `trabajo/guardia-g1`, punto 9», y `_niega_carga` la añade al mensaje (`:4894`). `grep -c "sys.path" CLAUDE.md` sigue dando 0. «Todas se resolvieron con la forma que proponía la guardia» también se sostiene para las dos negativas cuyo mensaje copiado está recortado: `_niega` añade `COMO_EJECUTAR` («su ejecucion en OTRA llamada», `guardia.py:3079-3084`, `:4244-4246`).
>    - **a2:** hay línea en blanco en `CLAUDE.md:238`.
>    - **a3:** el comentario se reflujó sin línea suelta. Las palabras son idénticas: el md5 del comentario sin `#` ni saltos coincide entre HEAD 176-195 y el árbol de trabajo 176-194. `git diff HEAD -- tests/unit/test_skills.py` no cambia ninguna línea que no sea comentario. `ruff check --no-cache` da «All checks passed!».
>    - **b1:** `RITUAL.md:224-227` casa con `abrir-rama/SKILL.md:49-60`. Ningún texto del contrato cita la frase vieja: `grep -c "toma por último tag"` da 0 en todos, salvo la cita de mi primer informe.
>    - **b2:** `auditor-encargo.md:49-51`, `fase-cero/SKILL.md:86-88` y `CLAUDE.md:220-222` dicen ahora «nombrandolo y diciendo que seccion se lee».
> 2. **Bloques de código y tests:**
>    - El diff de RITUAL no toca ninguna valla: 36 en HEAD y 36 en el árbol, y `grep -c '^[-+] *```'` del diff da 0. Antes de la 222 hay 2 vallas (paridad par), así que el cambio queda fuera de los bloques.
>    - El pytest de los cinco ficheros del contrato, con `-p no:cacheprovider`, da 105 puntos y ningún fallo.
> 3. **Coherencia entre textos:**
>    - **El ADR vetado.** `LECTURA.md:50-56`, «Quién manda» (sin diff), `CLAUDE.md:219-223`, el punto 2 del auditor y el paso 5 de fase-cero dicen lo mismo.
>    - **El último tag.** `RITUAL.md:224-227`, `:341` y `:354-359`, `cerrar-rama:40` (sin diff) y `abrir-rama:49-60` (sin diff) leen el tag de `PROJECT_STATE.md` y lo cruzan con HISTORIA.
> 4. **«La CI»:**
>    - `gh run list --branch fix/restos-de-textos` da un solo run, 48900172601: attempt 1, sobre 95413330…, `failure`, creado a las 23:43:13Z (las 18:43 locales).
>    - `gh run view 48900172601 -v` da como único paso en rojo «Run make check».
>    - `--log-failed` da un solo `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo` y «1 failed, 4180 passed, 103 skipped».
> 5. **El primer informe, pegado:**
>    - Las líneas 532-671 empiezan todas por «>»: `grep -v -c '^>'` sobre ese tramo da 0.
>    - Su contenido coincide con lo que recuerdo de los hallazgos a1-a4 y b1-b2 y de las tablas.
>    - `grep -n "^#"` del informe no da ninguna cabecera con PARADA ni con «Lo que necesito que decidas»: la 212 es «(sin parada)», en minúsculas.
>
> ### Lo que no pude comprobar
>
> - **Que el primer informe esté pegado TAL CUAL, palabra por palabra.** No hay copia del original fuera del informe: ni en el repo ni en el scratchpad, donde solo están `bloques.py`, `citas.py` y `kv.log`. La estructura y los hallazgos casan, pero la letra no la puedo cotejar.
> - **«el clasificador lo dejó pasar»** (el push) y **«la ruta literal funcionó»** (16:53:30). No dejan rastro en el repo.
> - **Que sin reflujar todo el bloque las líneas pasaran de 100** (a3). Es un contrafactual; ruff pasa con el bloque como está.
> - **Pendiente, no hallazgo:** `## Estado` (`:698-701`) sigue diciendo «falta la pasada del revisor» y no lleva «Rama lista para revisión, NO cerrada.». El informe dice que los requisitos 35 y 37 se completan en este commit.
> - **Mis propias negativas de la guardia**, para la sección de la rama:
>   - **19:06:25.** Lancé un `grep -rn … --include=*.md .` sobre el repo entero. Fue un error mío contra `LECTURA.md` («Cómo se mira sin abrir»: nada de `grep` sobre carpetas). La guardia lo negó (punto 3: capturas de Analytics e imágenes del material adicional) y no imprimió nada. Lo repetí con `grep -c` fichero por fichero.
>   - **19:09:19.** `gh run view … --json jobs --jq '…select…'` fue negado como «consulta de CI y espera en el mismo comando». Seguí la forma que propone la guardia: `gh run view 48900172601 -v` suelto.
>   - **19:09:50.** `sed -n '219,222p' CLAUDE.md | python -c …` fue negado («antes, en el mismo comando, va `sed`»). Renuncié a medir con Python y medí con `sed -n '221p' CLAUDE.md | wc -m`.
>
> ### Comandos ejecutados
>
> 1. Read `docs/runbooks/LECTURA.md`.
> 2. `git status --short && git log --format='%h %s' -3`.
> 3. `git diff HEAD --stat -- <los seis>`; `git diff HEAD -- <los cinco sin el informe>`; `git diff HEAD -- docs/validation/RESTOS-DE-TEXTOS.md`.
> 4. Read `RESTOS-DE-TEXTOS.md:320-439`; Read `abrir-rama/SKILL.md:40-69`.
> 5. `grep -n` en `.claude/hooks/guardia.py` («antes, en el mismo comando», `sys.path`, `guardia-g1`, «punto 9»); `grep -c "sys.path" CLAUDE.md`; `sed -n` de `guardia.py` 4843-4856, 4920-4940, 4255-4275, 4244-4252 y `COMO_EJECUTAR`; `grep -n` de `_niega` y «Como reescribirlo».
> 6. `grep -n` de las líneas de `CLAUDE.md` (ambigüedades, regla de la guardia, «El mensaje final del cierre»); `awk` de longitudes; `sed -n '236,242p' CLAUDE.md`.
> 7. `sed -n` de `RITUAL.md` (222-229, 341, 354-359, 487, 519-521); recuento de vallas en HEAD, árbol y diff.
> 8. `grep -rn … .`: NEGADO (19:06:25); `date`.
> 9. `head -221 RITUAL.md | grep -c '^ *```'`; `grep -c "toma por último tag"` sobre 13 ficheros concretos.
> 10. `uv run pytest -p no:cacheprovider` de los cinco ficheros (dos veces); `uv run ruff check --no-cache tests/unit/test_skills.py`.
> 11. `git diff HEAD --word-diff=porcelain` de `test_skills.py`; md5 del comentario en HEAD y en el árbol.
> 12. `ls` del scratchpad.
> 13. `grep -n` de los límites del informe pegado, de cabeceras y de PARADA; `sed -n '532,671p' | grep -v -c '^>'`; `sed -n '698,710p'`.
> 14. `gh run list --branch fix/restos-de-textos --json …`; `gh run view … --jq select`: NEGADO (19:09:19); `date`; `gh run view 48900172601 --log-failed | grep | cut`; `gh run view 48900172601 -v`.
> 15. `sed -n '34p;42p'` de ERRORES; `grep -n "Technical Debt"` de `CLAUDE.md`, `PROJECT_STATE.md` y `RITUAL.md`; `grep -o` del contexto en ERRORES, `PROJECT_STATE.md:34` y `RITUAL.md:557-559`.
> 16. `git diff --stat 095ed69c 95413330`.
> 17. `sed | python -c`: NEGADO (19:09:50); `date`; `sed -n '221p'` y `'220p'` de `CLAUDE.md` `| wc -m`.
> 18. `sed -n '40p'` de `cerrar-rama/SKILL.md`; `git diff --stat HEAD` de cerrar-rama, abrir-rama y `LECTURA.md` (vacío).
>
> Ficheros: `C:\Users\USER\Desktop\Bot v3\docs\validation\RESTOS-DE-TEXTOS.md`, `C:\Users\USER\Desktop\Bot v3\PROJECT_STATE.md`, `C:\Users\USER\Desktop\Bot v3\CLAUDE.md`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md`, `C:\Users\USER\Desktop\Bot v3\.claude\hooks\guardia.py`

### Lo que se hizo con los hallazgos de la segunda pasada

- **s1 (importa), arreglado**: §2.2, deuda 107, nombra las dos remisiones viejas del contrato,
  `ERRORES-RECURRENTES.md:34` y `PROJECT_STATE.md:34` (en la entrada I de la Next Action, que el
  encargo no deja tocar). La decisión, «se deja», no cambia.
- **s2 (menor), arreglado**: `CLAUDE.md:220-222`, reajustado al ancho del párrafo.
- **s3 (menor), arreglado**: la nota de los números de línea dice que en `CLAUDE.md` el
  desplazamiento empieza en la 238.
- **s4 (menor), arreglado**: la prosa de §5 cita RITUAL con la numeración de 095ed69c, y la fila del
  `auditor-encargo` nombra la sección.
- **s5 (menor), arreglado**: «Negativas de la guardia» atribuye la de las 16:23:53 a una ejecución
  detrás de otra y dice «sin un valor literal» con la palabra de la guardia.
- **Las tres negativas del revisor** (19:06:25, 19:09:19 y 19:09:50) van a «Negativas de la
  guardia». La de las 19:06:25 fue un `grep` sobre el repo entero, contra `LECTURA.md`: la guardia
  lo negó sin imprimir nada, así que no hubo exposición.
- La rama no tiene copia del primer informe del revisor fuera de este fichero (lo que el revisor no
  pudo cotejar): se pegó desde su mensaje de vuelta, tal cual.

### Tercera pasada, sobre los arreglos de la segunda

Sobre el diff sin commitear de los arreglos de s1 a s5 (HEAD 95413330). Su informe, tal cual:

> ## Informe del revisor · trabajo/restos-de-textos · 2026-12-11 · tercera pasada
>
> Esta pasada mira solo los arreglos de s1 a s5, sin commitear sobre HEAD 95413330: `git diff HEAD` de `CLAUDE.md` y de `docs/validation/RESTOS-DE-TEXTOS.md`.
>
> Resumen: 0 bloquea, 0 importa, 4 menor. Los cinco arreglos resuelven su hallazgo. El de s1 queda incompleto en lo que enumera, y el de s5 deja sin tocar una fila con el mismo defecto. Los cuatro menores son de redacción o de exactitud, y ninguno cambia una decisión.
>
> ### Hallazgos
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | t1 | menor | **El arreglo de s1 dice que las remisiones viejas a Technical Debt «son dos», y no nombra otras diez menciones de ERRORES.** El texto da `ERRORES-RECURRENTES.md:34` y `PROJECT_STATE.md:34`, y llama historia a la `:42`. Pero ERRORES tiene 12 menciones de «Technical Debt» en `main`. Las otras diez están en filas de «La tabla» (cabecera en `:48`), y algunas tienen la misma forma de remisión: `:107` «…las skills, en una rama corta (Technical Debt). \|» y `:113` «(Technical Debt, en el cierre)». Son historia de ramas, de la misma clase que la `:42`, así que «se deja» se sostiene. Lo que falla es la enumeración. Basta con una cláusula: «y las filas de "La tabla" (`:62` a `:156`) son historia de ramas». Mis pasadas a4 y s1 tampoco vieron estas filas. | `RESTOS-DE-TEXTOS.md:110`. `git grep -c "Technical Debt" main -- docs/runbooks/ERRORES-RECURRENTES.md` da `12`. `grep -n -o` da `:34, :42, :62, :90, :97 (2), :106 (3), :107, :113, :117, :125, :140, :156` (son 12 líneas; con las repeticiones dentro de una misma línea, 15 apariciones). `grep -n "^#"` de ERRORES da `48:## La tabla`. |
> | t2 | menor | **`## Estado` sitúa mal la tercera pasada y da por arreglado lo que aún no se conoce.** Dice «la tercera, abajo; todo arreglado». Pero el marcador `TERCERA_PASADA_PENDIENTE` está en la `:796`, encima de `## Estado` (`:798`): sería «arriba». Y «todo arreglado» incluye esta pasada antes de que exista. Solo será cierto si t1 a t4 se arreglan o se declaran. | `grep -n` da `796:TERCERA_PASADA_PENDIENTE` y `798:## Estado`. El texto, en `RESTOS-DE-TEXTOS.md:800-803`. |
> | t3 | menor | **El párrafo de las negativas tiene en la de las 16:21:47 el mismo defecto que s5 señaló en la de las 16:23:53.** Atribuye esa negativa a «un bucle `for` que fija una variable», pero el mensaje que copia la tabla es otro: «`git log` con un argumento que se construye al ejecutarse». Esa regla de la guardia (`guardia.py:2627`) no la nombra `CLAUDE.md`. Lo único que nombra `CLAUDE.md` es el bucle `for` «que fija una variable fuera» de `NOMBRES_DE_ENTORNO` (`CLAUDE.md:280`). La forma de la orden sí está en «Trampas medidas», pero la guardia no la negó por eso. Mi s5 no vio esta fila. | Fila de las 16:21:47 en `RESTOS-DE-TEXTOS.md:398`; el párrafo, en `:406-408`. `grep -c "construye" CLAUDE.md` da `0`. `grep -n "se construye al ejecutarse" .claude/hooks/guardia.py` da `:2627` («`git {sub}` con un argumento que se construye al ejecutarse»). |
> | t4 | menor | **La prosa de §5 junta un rango de 095ed69c con el texto de ahora.** Dice «Y RITUAL (224-226 en 095ed69c) dice que la rama siguiente lee el último tag de `PROJECT_STATE.md`…». En 095ed69c esas líneas dicen otra cosa: «la rama siguiente toma por último tag el primer `stable/` del tramo del último registro». Lo nuevo está en 224-227 del árbol de trabajo. El «(tras el hallazgo b1)» del final lo deja entender, pero la frase confunde. Además, dos líneas nuevas del informe pasan de los 100 caracteres de su párrafo: `:697` («…la regla de la guardia en 343-367 y») y `:410` («…la regla es la que cita el propio mensaje de la guardia (la»). | `git show 095ed69c:docs/runbooks/RITUAL.md \| sed -n '222,227p'` frente a `sed -n '222,228p' docs/runbooks/RITUAL.md`. El texto, en `RESTOS-DE-TEXTOS.md:337-338`. |
>
> ### Comprobado sin hallazgos
>
> - **s1.** `PROJECT_STATE.md:34` es la entrada I de la Next Action (`## Next Action` empieza en la 21, y la 34 empieza por «I. Backtest de DICIEMBRE de 2025»). Es la misma línea en `main`. La cita «…depende de diciembre (Technical Debt).» casa. Las otras menciones también casan con cómo las clasifica el texto:
>   - `CLAUDE.md:105` y `PROJECT_STATE.md:74` (`## Technical Debt`) nombran la sección;
>   - `RITUAL.md:260`, `:263` y `:557` nombran su historia.
> - **s2.** `git diff HEAD --word-diff=plain -- CLAUDE.md` cambia una sola cosa de palabras: `[-nombrandolo,-]{+nombrandolo y+} {+diciendo que seccion se lee,+}`, que es el arreglo de b2. Lo demás es la línea en blanco de a2 (`--numstat`: 4 añadidas, 3 quitadas). No hay ningún otro cambio. Anchos de las líneas: 219=98, 220=92, 221=97, 222=70. Las de alrededor miden entre 98 y 100.
> - **s3.** La nota de `:696-699` da la 238 como inicio del desplazamiento, y casa: el trozo de b2 cambia 3 líneas por 3, y el desplazamiento lo mete la línea en blanco de a2. `grep -n` da `220` (ADR vetado), `239` (D4a), `343` (la regla de la guardia), `365` («El mensaje final del cierre») y `367` (fin de la letra f).
> - **s4.** La fila del `auditor-encargo` en §5 nombra ya la sección. Su rango 47-51 de 095ed69c incluye la línea que da el contexto. La prosa cita ahora RITUAL con la numeración de 095ed69c (con la salvedad de t4).
> - **s5.** La negativa de las 16:23:53 aparece ya como «una ejecución detrás de otra», y casa con su mensaje («ejecutar `:`: antes, en el mismo comando, va `git grep …`»). La de `sys.path` dice «sin un valor literal» y cita «un valor que no se calcula», que es la palabra de la guardia. Mis tres negativas de la segunda pasada están en la tabla con su hora, su comando y lo que hice, igual que las di.
> - **Mi segundo informe, pegado en cita.** `sed -n '705,776p' … | grep -v -c '^>'` da `0`. Tiene una línea en blanco antes (`:704`) y otra después (`:777`). El primer informe sigue entero en cita, de la 537 a la 676: solo quedan fuera de la cita las dos líneas de antes de que empiece, la 535 de prosa y la 536 en blanco.
> - **Recuentos de `## Estado`.** La primera pasada: 1 importa y 5 menor (3 del eje (a) y 2 del eje (b)). La segunda: 1 importa y 4 menor. Casan. La frase final «Rama lista para revisión, NO cerrada.» está.
> - **La guardia y la exposición.** Lo nuevo sobre la guardia está medido o sale de mi segundo informe. «No hubo exposición» en la de las 19:06:25 se apoya en que no se imprimió nada, que es lo que yo informé.
>
> ### Lo que no pude comprobar
>
> - **Que mi segundo informe esté pegado palabra por palabra.** No tengo el texto original: soy otra instancia, y no hay copia fuera del informe. La estructura, los hallazgos s1 a s5 y las tres negativas casan con lo que el informe dice que se arregló.
> - **Que `c` estuviera fuera de `NOMBRES_DE_ENTORNO`** en la negativa de las 16:21:47. No lo medí, y t3 no depende de ello.
>
> ### Mis negativas de la guardia
>
> - **19:14:02** (`date` justo después). Comando: `cd … && sed -n '531,537p;674,679p' docs/validation/RESTOS-DE-TEXTOS.md | cut -c1-90 && sed … | grep -v -c '^>' ; sed … | cut -c1-40; date "+%H:%M:%S"`. La guardia dijo: «ejecutar `date`: antes, en el mismo comando, va `sed -n 531,537p;674,679p …`». Fue un descuido mío: la forma ya está en «Trampas medidas». Seguí la forma que propone: `date` solo en su llamada, y el resto del comando sin `date`.
>
> ### Comandos ejecutados
>
> 1. Read `docs/runbooks/LECTURA.md`.
> 2. `git status --short && git diff HEAD --stat`.
> 3. `git diff HEAD -- CLAUDE.md`; `git diff HEAD -- docs/validation/RESTOS-DE-TEXTOS.md` (salida guardada por la herramienta y leída con Read).
> 4. `grep -n "^#"` del informe; `grep -n` de `TERCERA_PASADA_PENDIENTE`, de «Segunda pasada, sobre» y de «Lo que se hizo con los hallazgos».
> 5. `sed -n '705,776p' … | grep -v -c '^>'`; `sed -n '703,704p;777p'`; `sed -n '394,417p'` del informe.
> 6. `grep -n -o ".\{0,90\}Technical Debt.\{0,60\}"` sobre `PROJECT_STATE.md`, `CLAUDE.md`, `ERRORES-RECURRENTES.md` y `RITUAL.md`.
> 7. `git grep -c "Technical Debt" main -- docs/runbooks/ERRORES-RECURRENTES.md`; `grep -n "^#"` de ERRORES; `sed -n '62p'` de ERRORES `| cut`.
> 8. `grep -n "^#" PROJECT_STATE.md | head`; `sed -n '34p'` de PS en el árbol y en `main` `| cut`.
> 9. `sed -n '694,699p'` del informe; `grep -n` de las líneas de `CLAUDE.md`; `awk` de los anchos 216-223.
> 10. `git show 095ed69c:docs/runbooks/RITUAL.md | sed -n '222,227p'`; `sed -n '222,228p'` de RITUAL; `sed -n '366,368p'` de `CLAUDE.md`; `git show 095ed69c:.claude/agents/auditor-encargo.md | sed -n '46,51p'`.
> 11. `git diff HEAD --word-diff=plain -- CLAUDE.md | grep`; `git diff HEAD --numstat -- CLAUDE.md`.
> 12. El comando con `date` detrás: NEGADO (19:14:02).
> 13. `date "+%H:%M:%S"`.
> 14. El mismo comando sin `date`: los límites de las dos citas y el final del informe.
> 15. `grep -c "construye" CLAUDE.md`; `grep -n -o` del bucle `for` en `CLAUDE.md`.
> 16. `grep -n "^NOMBRES_DE_ENTORNO\|se construye al ejecutarse" .claude/hooks/guardia.py | head`.
>
> Ficheros: `C:\Users\USER\Desktop\Bot v3\docs\validation\RESTOS-DE-TEXTOS.md`, `C:\Users\USER\Desktop\Bot v3\CLAUDE.md`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\ERRORES-RECURRENTES.md`, `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md`, `C:\Users\USER\Desktop\Bot v3\PROJECT_STATE.md`, `C:\Users\USER\Desktop\Bot v3\.claude\hooks\guardia.py`

### Lo que se hizo con los hallazgos de la tercera pasada

- **t1, arreglado**: §2.2, deuda 107, nombra también las diez menciones de las filas de rama de «La
  tabla» de ERRORES, como historia que no se edita.
- **t2, arreglado**: `## Estado` dice dónde están las tres pasadas y qué se hizo con la tercera.
- **t3, arreglado**: el párrafo de las negativas y la desviación 4 dicen que la de las 16:21:47 se
  negó por una regla de la guardia que `CLAUDE.md` no nombra (el argumento de `git log` que se
  construye al ejecutarse): tres de las cinco de la sesión salen de «Trampas medidas» y dos, de
  reglas de la guardia que solo cita su mensaje.
- **t4, arreglado**: la prosa de §5 dice qué decía RITUAL en 095ed69c y qué dice ahora; las dos
  líneas largas del informe, reajustadas.
- La tercera negativa del revisor (19:14:02) va a «Negativas de la guardia».
- **Sin cuarta pasada.** Los cuatro hallazgos son menores y del texto de este informe, sin tocar
  ningún fichero de trabajo, y cada arreglo es la corrección literal que el hallazgo pedía. Se
  declara aquí; si el consultor quiere otra pasada, se hace antes del cierre.

## Revisión del consultor y orden de cierre (2026-12-11)

Recibida de Aleks el 2026-12-11 a las 20:39:13 (hora de Lima, con `date`). Tal cual:

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/restos-de-textos, tras la revisión del consultor (la fecha y la hora de recepción las pones tú con date), pasada por su auditor independiente. Tag: stable/F40o-restos-de-textos. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 0124193b en fix/restos-de-textos contra main 6db8914f, en el clon del consultor. La rama toca solo rutas de su contrato: las skills cerrar-rama, entregar-rama, fase-cero y activar-sesion, el agente auditor-encargo, CLAUDE.md, RITUAL.md, LECTURA.md, AMBIGUEDADES.md, el README de docs/runbooks, una celda de la primera tabla de ERRORES-RECURRENTES.md, tests/unit/test_skills.py, el encargo, el informe, la fila del día, el Archivo 109, PROJECT_STATE.md y contrato.yaml. Ningún hook, ni settings.json, ni el Makefile, ni .github/, ni src/, scripts/, knowledge/, mql5/, docs/plan/, DEUDA.md ni ningún ADR. Leídos los textos nuevos enteros en el diff: dicen lo que pedían D1 a D7. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/restos-de-textos, y de ella lees docs/runbooks/RITUAL.md, docs/runbooks/LECTURA.md y la skill cerrar-rama: la rama cambió las tres cosas.
> - git status --short vacío; HEAD empieza por 0124193b; git rev-parse main origin/main da 6db8914f las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40o-restos-de-textos no existe ni en local ni en origin.
> - La fila de HOLDOUT del día: si la rama ya tiene la del día en que hagas el PASO 1, G2 no pide otra, y la única fila nueva es la de la declaración de la decisión 6 (PASO 1.4); si no la tiene, el PASO 1 escribe la fila del día y la declaración va en esa misma fila. Y si el chore(cierre) cae en un día distinto del PASO 1, la suya va antes, en su commit propio, como manda RITUAL.
> - Vale docs/runbooks/LECTURA.md de la rama para todo el cierre, y la LECTURA del encargo. De docs/plan/HOJA-DE-RUTA.md, solo el «Carril: guardias y deuda».
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas. Usa solo las cabeceras que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-restos-de-textos.md, bajo «## Orden de cierre (<fecha del día>)», y TAL CUAL en docs/validation/RESTOS-DE-TEXTOS.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (<fecha del día>)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Hazlo con Edit: ningún guion que escriba en el repo.
> 2. Comprueba con gh el run 48908042908: que es sobre 0124193b y que es la CI de fix/ ACEPTADA como la define el RITUAL de la rama (un solo FAILED, tests/unit/test_cli.py::test_state_check_ok_on_real_repo, contado en el log de fallos). Si falla otro, te detienes. En el informe, «## La CI» gana una viñeta con ese run y lo que mediste, marcada «(añadida en el PASO 1 de la orden de cierre)». Es D5 de esta misma rama, usado por primera vez.
> 3. En el informe, «## Estado» conserva lo que dice y gana dos frases: «Revisada por el consultor; orden de cierre recibida el <fecha del día>. Los hallazgos del revisor son quince (6, 5 y 4), no catorce (C9 de la orden).»
> 4. docs/validation/HOLDOUT-EXPOSICIONES.md: la declaración de la decisión 6. Si la rama ya tiene fila de hoy, en una fila nueva de la rama para hoy con solo esa declaración (no edites una fila commiteada); si no, en la fila del día que escribe este PASO 1. La fila lleva la fecha del día en que la escribes y dice que la lectura del consultor fue el 2026-12-11; si es otro día, dice además que se declara tarde.
> 5. git add de los ficheros tocados → make check > make-check.log 2>&1 → lee el log → commit: docs(restos-de-textos): la revisión del consultor y la orden de cierre.
> 6. No hay otro push a fix/: este PASO 1 no toca nada que se ejecute.
> 7. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor en el encargo; lo vieron la 0.0 (afirmación 6, con matiz) y el auditor-encargo (afirmación 6 y herencia 3). D4a daba por completa la lista de textos que nombran knowledge/spec/ambiguedades.yaml (tres) y hay más, en cinco ficheros fuera del contrato (la sesión y su auditor los cuentan como seis textos; son cinco ficheros y nueve menciones, una de ellas, la de ACTIVAR-A35-A44.md:46, sin listar). El consultor contó los que conocía y no los buscó con grep. La sesión no amplió el contrato y los dejó nombrados (su decisión 1). Lección para el consultor: cuando un encargo dice «los textos que nombran X son estos», la lista sale de un grep hecho ese día, con su comando en la 0.0.
> C2 · menor · error del consultor en el encargo; lo vio el auditor-encargo (33). D4b, escrito al pie de la letra, contradecía a LECTURA.md, «Quién manda» («se pregunta antes de abrirlo»). La sesión cambió también esa frase de LECTURA.md (desviación 2).
> C3 · menor · error del consultor en el encargo; lo vio el auditor-encargo (30). D1c explicaba la coautoría solo del commit de estado, y los bloques de RITUAL de la fila del día y del chore(cierre) tienen la misma diferencia con lo que de verdad se commitea. Entra en la deuda (decisión 4).
> C4 · menor, dos veces · imprecisiones del encargo que vio el auditor-encargo: el aviso de D7 sobre «Antes del tag» se podía leer como que esa cita saldría en rojo, y no (27); y «ninguna línea de DEUDA.md cambia en esta rama» quería decir antes de la orden (32).
> C5 · menor · error del consultor en el encargo; lo vio el auditor-encargo (herencias 1 y 2). El encargo no decía que dos partes de la deuda que venía a pagar quedaban fuera: la cita corta que el test da por buena y la remisión vieja de DECISIONES-DE-PROCESO.md:28, que es ruta protegida. La sesión las declaró sin pagar.
> C6 · menor · del consultor, fuera de la rama; lo vio el auditor-encargo (herencia 5). «Qué se hace si un cierre se corta» salió por segunda vez de un encargo tras la auditoría del consultor, y su línea de deuda seguía nombrando como dueña a esta rama. Decisión 4.
> C7 · menor · error del consultor al revisar (decisión 6).
> C8 · de la sesión, declaradas por ella o vistas por su revisor (no cuentan como hallazgos del consultor): cinco negativas de la guardia por descuido (desviación 4); recuentos con git grep sobre HISTORIA entera (desviación 3); los quince hallazgos de las tres pasadas del revisor (6, 5 y 4), todos arreglados; cuatro negativas del revisor, una de ellas un grep sobre el repo entero contra LECTURA.md que la guardia negó sin imprimir nada; y una negativa del auditor-encargo.
> C9 · menor · hallazgo del consultor (de su auditor) que el revisor no vio. «## Estado» del informe da los recuentos de las tres pasadas (6, 5 y 4) y los suma como «catorce»; son quince. Lo corrige el PASO 1.3. Lección para el revisor: un total escrito al lado de sus sumandos se suma.
> Recuento de la 0.0 para la serie: 13 afirmaciones; 12 CIERTAS y una con MATIZ (la 6); ninguna FALSA. Fuera de la 0.0 llegaron a la sesión seis errores del consultor (C2, C3, los dos de C4, C5 y C6); C1 es la afirmación 6 de la 0.0.
>
> DECISIONES DEL CONSULTOR
> 1. Desviaciones 1, 2, 5 y 6, aprobadas: el comentario del test; la frase de LECTURA.md, «Quién manda»; el paso 9 de entregar-rama; y la línea 2 del README de runbooks como está.
> 2. Desviaciones 3, 4 y 7: bastan como están declaradas. La 3 no es una exposición: fueron recuentos, sin imprimir texto. La 7, aprobada: no hace falta cuarta pasada.
> 3. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre). Hoja de ruta, un cambio y nada más: entra la entrada G.13 tal cual la propones en «Para la orden de cierre», 3, al final del «Carril: guardias y deuda», detrás de G.12 y antes del encabezado del carril siguiente.
> 4. Deuda, en el chore(cierre):
>    a) La línea que empieza por «De trabajo/textos-de-infraestructura queda sin resolver…» se REESCRIBE en su sitio, por esta orden (la excepción declarada de docs/state/README.md). Su texto de antes va literal a HISTORIA, con el motivo (esta rama pagó casi todo) y esta decisión, bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/restos-de-textos (<fecha del día>)», con la fecha del día del chore(cierre), la forma del bloque de trabajo/textos-de-infraestructura y, como él, al final de HISTORIA y delante del registro del cierre. La línea nueva es exactamente esta:
> - De trabajo/textos-de-infraestructura y trabajo/restos-de-textos queda sin resolver: la remisión vieja a «PROJECT_STATE.md, Technical Debt» de docs/runbooks/DECISIONES-DE-PROCESO.md:28 (también de la deuda de las remisiones viejas); que el test de las citas de RITUAL de tests/unit/test_skills.py da por buena una cita corta (cualquier prefijo de un encabezado); que cinco ficheros que D4a de trabajo/restos-de-textos no tocó nombran knowledge/spec/ambiguedades.yaml sin remitir al veto de docs/runbooks/LECTURA.md (RESTOS-DE-TEXTOS.md, «Para la orden de cierre», 1); y que los bloques de docs/runbooks/RITUAL.md de la fila de HOLDOUT del día y del chore(cierre) van sin la línea de coautoría, que el chore(cierre) de F40n sí llevó, y solo el del commit de estado dice que es a propósito (RESTOS-DE-TEXTOS.md, «Para Aleks», 1). Dueño: la próxima rama de textos de infraestructura.
>    b) La línea «Qué se hace si un cierre se corta…» NO cambia. Su dueño, «la próxima rama de textos de infraestructura», se lee desde hoy: es la siguiente a esta. Que salió también del encargo de esta rama queda dicho en C6 y en el registro del cierre, no en la línea.
>    DEUDA.md queda en 94 viñetas. Ninguna otra línea sale ni cambia.
> 5. «Para Aleks», 2 (todo ERRORES-RECURRENTES.md queda bajo el test de las citas): vale desde este mismo cierre. La fila de esta rama no cita RITUAL con la forma «RITUAL.md, «…»», salvo que la cita se resuelva; si make check sale en rojo por esa fila, se cambia la fila, no el test.
> 6. Una declaración del consultor, que entra en la fila de HOLDOUT del PASO 1 y en el registro, sin copiar nada más que esto: al revisar esta rama en su clon, el 2026-12-11, el consultor lanzó un git diff sin -U0 que incluía docs/validation/HOLDOUT-EXPOSICIONES.md e imprimió líneas de contexto de ese fichero (filas de ramas del proyecto del 2026-12-10). Va contra docs/runbooks/LECTURA.md. Lo que vio no lleva fechas de días de meses reservados ni cifras del trader. Exposición: no. Las filas de la rama se quedan con «No».
> 7. Lo que «Para la orden de cierre» dice del test de la cita corta y de los textos que nombran ambiguedades.yaml no cambia nada en este cierre: lo recoge la deuda de la decisión 4a.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el bloque REESCRITA de la decisión 4a y, detrás, el registro del cierre con la forma del de trabajo/textos-de-infraestructura, que nombra stable/F40o-restos-de-textos antes que cualquier otro «stable/» (lo pide ya el RITUAL de la rama, D3): la orden, el tag con stable/F40o-restos-de-textos^{commit}, lo hecho con sus sha, los dos runs de la CI de fix/ (48900172601 sobre 95413330, la CI de fix/ ACEPTADA según el informe, y 48908042908 sobre 0124193b, con lo que midió el PASO 1.2), las tres pasadas del revisor, las siete desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C9 y las decisiones 1 a 7;
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena»: con el modelo del revisor leído de su fichero; las tres pasadas con sus recuentos, leídos del informe; lo que vio el auditor-encargo y era del consultor (C1 a C6); C7, del consultor al revisar; C9, del consultor y no visto por el revisor; C8 no cuenta. En total, del consultor: 0 bloquea, 1 importa (C1) y 8 menor (C2, C3, los dos de C4, C5, C6, C7 y C9). Las lecciones de C1 y de C9; y el recuento de la 0.0. Con la decisión 5 a la vista;
> - docs/plan/HOJA-DE-RUTA.md: la entrada G.13 de la decisión 3;
> - docs/state/DEUDA.md: la decisión 4a.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. El consultor simuló en su clon la línea de la decisión 4a y la entrada G.13 contra test_deuda.py, test_project_state_rutas.py, test_hoja_de_ruta.py, test_skills.py y tests/contract/test_documentos_vivos.py, y pasan; test_historia.py no pudo medirlo (clon superficial). Si alguno falla por lo que mandan las decisiones 3 y 4, te detienes con el mensaje del test: no reescribas nada por tu cuenta.
> git log --oneline main..trabajo/restos-de-textos tiene que dar 7 commits (los 5 de la entrega, el PASO 1 y el chore(cierre)); 8 si hizo falta un commit con la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/restos-de-textos: los restos de los textos de trabajo (tag desde Last Stable Commit, formatos del cierre, quién rodea, LECTURA y los ADR vetados, el run de la entrega, las citas de RITUAL)
> Tag anotado stable/F40o-restos-de-textos con este mensaje:
> F40o · los restos de los textos de trabajo
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md, con las formas que fija el RITUAL de la rama (D3): Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre `stable/F40n-textos-de-infraestructura` (87538a7e)» y el informe; Last Stable Commit, que empieza por el sha del merge y acaba en «· tag stable/F40o-restos-de-textos». Ni la Next Action, ni Tests Currently Passing, ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/restos-de-textos, cerrada en main (stable/F40o-restos-de-textos).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/restos-de-textos en origin.
>
> MENSAJE FINAL
> El que manda RITUAL.md de la rama, «El mensaje final del cierre», entero (las viñetas de DEUDA.md tienen que ser 94), y tres cosas más que pide esta orden: el sha del merge; el tamaño de PROJECT_STATE.md y el recuento de funciones de test; y lo que no casó de RITUAL, cerrar-rama o entregar-rama al usar por primera vez lo que esta rama escribió (el test saltado sin contrato, los formatos de la cabecera, el run de la entrega en el PASO 1), aunque sea menor.

## Estado

D1 a D7 hechos, con la fase 0 y F1 sellados. La CI de fix/ de la entrega (run 48900172601 sobre
95413330) es la CI de fix/ ACEPTADA. El revisor pasó tres veces, arriba: la primera, 0 bloquea, 1
importa y 5 menor; la segunda, sobre sus arreglos, 0 bloquea, 1 importa y 4 menor; la tercera,
sobre los de la segunda, 0 bloquea, 0 importa y 4 menor. Los catorce hallazgos, arreglados; sin
cuarta pasada (declarado en «Lo que se hizo con los hallazgos de la tercera pasada»). El run de fix/ del último commit va en el mensaje final a Aleks (D5). Ninguna exposición.

Revisada por el consultor; orden de cierre recibida el 2026-12-11. Los hallazgos del revisor son quince (6, 5 y 4), no catorce (C9 de la orden).

Rama lista para revisión, NO cerrada.
