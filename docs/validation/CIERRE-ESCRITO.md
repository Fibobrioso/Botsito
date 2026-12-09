# CIERRE-ESCRITO · La fase 0 que no para, la 0.0, la orden de cierre como llega y HOLDOUT sin filas ajenas

> PLANTILLA: informe de la rama `trabajo/cierre-escrito`. Estado: EN CURSO. La base, la 0.0, lo
> que fijan los tests, el inventario 0.2, lo hecho por fase, los tests nuevos, «El encargo, punto
> por punto», las negativas de la guardia, las desviaciones, «Lo que no se pudo medir o decidir»,
> «Para Aleks», «Para la orden de cierre», la CI y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/cierre-escrito`, abierta el 2026-12-09 desde `main` en 31f6b740 (el commit de
estado sobre el merge 9327f6fa del tag `stable/F40j-deuda-a-su-fichero`). Encargo:
`docs/encargos/trabajo-cierre-escrito.md`. Tramo: «Carril: guardias y deuda». Riesgo: medio.
Tag previsto al cerrar: `stable/F40k-cierre-escrito` (no se crea en esta rama). La rama no lee
material del trader.

## Base, comprobada con git al abrir (2026-12-09, 12:46 de Lima por `date`)

- `git rev-parse main origin/main`: `31f6b7401ba56b71485d5df5d3df27a7c95d2315` las dos veces;
  `git status --short`, vacío.
- `git rev-parse "stable/F40j-deuda-a-su-fichero^{commit}"` = `git rev-parse main^1` =
  `9327f6fa7a1e95c3228cb240a92e5b13edd6f9d0`; en origin (`git ls-remote --tags`: el tag anotado
  1ca22299).
- CI de `main` sobre 31f6b740 (API de check-runs, sha literal): `python completed success`, run
  48358358120 (el del mensaje final del cierre de F40j).
- `git branch --list`: solo `main`; `git ls-remote --heads origin`: solo `refs/heads/main` (ni
  `fix/*`, ni `trabajo/*`, ni `feature/*`).
- `PROJECT_STATE.md` en `main`: 10.091 bytes (`wc -c`); `docs/state/DEUDA.md`: 86 viñetas
  (`grep -c '^- '`).

## Fase 0 (2026-12-09)

Medida entre las 12:50 y las 13:14 (`date`). El árbol de la rama solo cambia, respecto a `main`
31f6b740, el encargo, el contrato, `PROJECT_STATE.md`, el Archivo 105 al final de HISTORIA, la fila
del día y este informe (commit de apertura ecc7c853), así que todo lo que la 0.0 cita está como en
`main`: las líneas citadas son de `main` 31f6b740. La fase 0 no para: no se dio ninguna de las
condiciones del encargo (abajo, «Decisiones de la sesión (sin parada)»).

Orden: la skill `fase-cero` lanza el auditor antes del inventario (paso 2), y el encargo lo repite
(0.4). Aquí se lanzó a las 12:58, después de medir buena parte de la 0.0 y del 0.2 y antes de
escribir nada de la fase 0 en el informe; lo medido se contrastó después con lo suyo (desviación 1).

### 0.0 · Afirmaciones del consultor, medidas

16 afirmaciones: 11 CIERTAS y 5 con MATIZ (2, 3, 4, 15 y 16). Ninguna FALSA cambia una decisión: la
parte «como G.10» de la 15 es falsa y solo toca la propuesta para la orden de cierre.

| # | Veredicto | Evidencia |
|---|---|---|
| 1 | CIERTA | `.claude/hooks/estado_sesion.py:29`: `PARADA = re.compile(r"PARADA\|Lo que necesito que decidas")`, sin `^` ni `re.IGNORECASE`. `esperando` (:106-123) cuenta como PARADA toda cabecera (`^#{1,6}`, :28 y :92-93) que case y no lleve «Respuesta del consultor», y da ESPERANDO si la última es posterior a la última respuesta y hay más PARADAS que respuestas en el encargo. «(sin parada)» no casa, «(sin PARADA)» sí: lo prueban los dos casos nuevos de F1 contra el hook de hoy. |
| 2 | MATIZ | Las cabeceras, CIERTAS: «1. Lo que necesito que decidas» (`tests/unit/test_estado_sesion.py:112`, `:117`, `:130`) y «2. Respuesta del consultor a la PARADA» (`:117`); `assert len(salida) < 15` (`:98`). «Solo llama a estado()» lo cumplen los casos de PARADA, no el fichero: llama también a `lista_cerrada` y `leer` (`:174-184`) y a `main` (`:271`), lanza el hook como proceso (`:209-232`), lo analiza por AST (`:187-206`) y lee `.claude/settings.json` (`:238`, `:278`). No cambia nada: los dos casos nuevos van por `estado()`. |
| 3 | MATIZ | Los ocho pasos, en ese orden (`.claude/skills/fase-cero/SKILL.md:59-93`), y el 6 con la forma exacta (`:77-83`): CIERTO. El título está en «Cuando llega la respuesta» (`:103`) y en Artefacto, partido en dos líneas (`:109-110`, así que un `git grep` del literal no lo encuentra); en Verificación (`:114`) NO está: dice «en la PARADA». La remisión «formato del paso 6» (`:101`) es la única a un número de paso: `git grep -n -i "fase-cero.\{0,4\}, paso\|paso [0-9] de fase-cero"` en `.claude`, `docs/runbooks`, `CLAUDE.md` y `docs/state/README.md` no da nada. No cambia nada: Verificación se pone al día igual. |
| 4 | MATIZ | Los quince fragmentos, CIERTOS (`tests/unit/test_revisor.py:72-91`), con los tres nombrados. Del frontmatter de `revisor.md` fija además una `description` de más de 40 caracteres y ninguna clave fuera de seis (`:48-53`); de `auditor-encargo.md`, también que el cuerpo no esté vacío (`:211-220`). Y fija en `CLAUDE.md` una frase («Antes de declarar una rama lista para revisión: guarda el encargo en docs/encargos/, pasa el revisor y pega su informe al final del informe de la rama», `:157-162`) que D6 no toca. Tocar solo el cuerpo sin borrar fragmentos no rompe nada: CIERTO. |
| 5 | CIERTA | `tests/unit/test_skills.py:21-28` (prefijos; `NOMBRADO` casa también el nombre que va delante de «skill» o «agente», y los plurales) y `:57-66` (el primer término del código, sin las plantillas con `<`, `>`, `{`, `*`, `0N` o `NN`, ni `:línea` ni puntuación final). `git diff -U0 main -- …` empieza por `git` y no se mira. Ninguna skill ni agente nombrará el informe de esta rama. |
| 6 | CIERTA | `git grep -n -i "0\.0 ·\|afirmaciones del consultor" main -- .claude docs/runbooks/RITUAL.md`: sin salida. |
| 7 | CIERTA | `docs/runbooks/RITUAL.md:146-148`: «Es el único commit que el cierre añade a la rama, salvo el de la fila del día del apartado anterior cuando hace falta, y los dos se cuentan en la puerta de `git log --oneline main..trabajo/<rama>`». `git grep -n "PASO 1" main -- docs/runbooks/RITUAL.md .claude/skills CLAUDE.md`: sin salida (con `-i`, solo `abrir-rama:127` y `comparar-con-main:63`, que hablan de su propio paso 1). |
| 8 | CIERTA | `.claude/skills/cerrar-rama/SKILL.md:53-58` (Edit para `PROJECT_STATE.md`, HISTORIA, ERRORES-RECURRENTES y, si la orden lo manda, DEUDA.md; «Nada mas.»), `:82` (la hoja, en el paso 3), `:117-122` (Artefacto, sin la hoja ni DEUDA.md), `:126-128` (Verificación, con las dos). |
| 9 | CIERTA | `git grep -n -F -- "-U0" main -- .claude/skills .claude/agents docs/runbooks/RITUAL.md CLAUDE.md`: sin salida. |
| 10 | CIERTA | `git grep -n "REESCRITA" main -- docs/state/README.md`: sin salida. `grep -n "^# Technical Debt REESCRITA" docs/state/HISTORIA.md`: una línea, la 26385, «# Technical Debt REESCRITA · excepción declarada en trabajo/grabador-sin-bucle (2026-12-08)». |
| 11 | CIERTA | `.claude/agents/auditor-encargo.md:57`: «segun la hoja, que manda el orden (lo dicen la propia hoja y la entrada F de la Next Action).» |
| 12 | CIERTA | `.claude/agents/revisor.md:95-96`: «ningun ensayo de un script que escribe se hizo sobre copias sueltas (si el informe lo cuenta)»; `:120`: «el informe tiene «Lo que necesito que decidas» (o su PARADA)». |
| 13 | CIERTA | `docs/state/DEUDA.md` tiene 109 líneas (`wc -l`); la 107 empieza por «Restos de la mudanza de la deuda», la 108 por «Ni la skill entregar-rama ni el agente revisor» y la 109 por «La pregunta de A-56». |
| 14 | CIERTA | `docs/state/README.md:88-93` (las condiciones (a) a (d)), `:95-99` («lo que se queda no se resume ni se reescribe»; texto literal, condición y evidencia; un encabezado por clase) y `:100-102` (los dos de la deuda, seguidos de `· sale de docs/state/DEUDA.md en <rama> (<fecha>)`). |
| 15 | MATIZ | Sin entrada ni letra, CIERTO: `grep -n "cierre-escrito" docs/plan/HOJA-DE-RUTA.md` no da nada, y en `PROJECT_STATE.md` solo salen las dos líneas que escribió la apertura (`:7`, `:10`). Pero «como G.10» es FALSO: `docs/plan/HOJA-DE-RUTA.md:934` ya es «### G.10 · La deuda técnica en su fichero», HECHA en F40j (`:940`). La entrada se propone como G.11. No cambia ninguna decisión: la hoja no se toca en la rama. |
| 16 | MATIZ | Edit: CIERTO, medido (abajo). El `uv run pytest tests/unit/test_estado_sesion.py` suelto con el test ya cambiado no se puede medir hasta F1, y se mide allí; el auditor avisa de que ese test nombra literal `knowledge/cases/holdout/1/caso.yaml` (`:154`), así que la guardia puede negarlo en cuanto cambie (precedente: PUERTA-ANTES-DE-F26.md, negativas). Medido en F1: la guardia lo DEJÓ (15 passed); la 16 queda CIERTA entera. |

**La 16, medida (13:14).** Tras el commit de apertura, una edición reversible con Edit en cada uno
de los seis ficheros de `.claude/` del contrato (`fase-cero`, `entregar-rama`, `cerrar-rama` y
`retomar-rama`, y los agentes `revisor` y `auditor-encargo`): las seis entraron sin confirmación y
se deshicieron con otro Edit; `git status --short` salió vacío.

### 0.1 · Lo que fijan los tests

- `tests/unit/test_estado_sesion.py`: el COMPORTAMIENTO del hook, no texto de lo que toca la rama.
  Una cabecera «Lo que necesito que decidas» sin respuesta da ESPERANDO (`:110-113`); con la
  respuesta copiada al informe y al encargo, no (`:114-125`); copiada solo al encargo, un AVISO
  (`:128-141`); la salida, menos de 15 líneas (`:98`); el hook solo abre su lista cerrada (`:171-206`),
  no lee lo que la guardia bloquea (`:151-168`), nunca bloquea y tarda menos de `TOPE_SEGUNDOS` = 5
  (`:24`, `:221-232`), sin la guardia no lee nada (`:250-261`), un error dentro es una línea y sale con
  0 (`:264-274`), y `.claude/settings.json` lo lanza con un `timeout` mayor que el tope (`:235-247`,
  `:277-284`). La rama solo le añade dos casos.
- `tests/unit/test_revisor.py`: en `.claude/agents/revisor.md`, los quince fragmentos (`:72-91`,
  entre ellos «Lo que necesito que decidas», que se queda) y el frontmatter (`:48-53`: nombre,
  `description` de más de 40 caracteres, `model`, claves; `:56-67`: solo herramientas de lectura y su
  Bash por `solo_lectura.py`); en `.claude/agents/auditor-encargo.md`, lo mismo de las herramientas y
  un cuerpo no vacío (`:211-220`); en `CLAUDE.md`, la frase del revisor, y en ERRORES-RECURRENTES la
  cabecera de su tabla (`:157-164`). El resto, lo que niega o deja `solo_lectura.py`. La rama le
  añade un fragmento.
- `tests/unit/test_skills.py`: en cada skill y cada agente, que exista toda ruta entre comillas
  invertidas que empiece por `docs/`, `src/`, `scripts/`, `tests/`, `knowledge/` o `.claude/`, que
  exista toda skill o agente nombrado, y su frontmatter (`:69-99`).
- `tests/unit/test_push_atomico.py`: en los BLOQUES de código de RITUAL, un solo `git push`, el
  atómico (`:126-129`); en los de cualquier runbook, ningún push de `main` o de un tag suelto
  (`:132-141`). La prosa no cuenta.
- `tests/unit/test_hooks_utf8.py`: RITUAL ENTERO, prosa incluida, lleva «PYTHONUTF8» y no lleva
  «PYTHONUTF8=1 git commit» (`:185-188`).
- Y los que fijan la forma de lo que edita D9 (los nombra el auditor; el primero ya está en las
  comprobaciones): `tests/unit/test_deuda.py` (DEUDA.md con LF, cabecera y después solo viñetas de una
  línea, sin líneas en blanco; el puntero de `PROJECT_STATE.md`), `tests/unit/test_project_state_rutas.py`
  (existen las rutas que citan DEUDA.md y `PROJECT_STATE.md`), `tests/unit/test_historia.py` (HISTORIA
  solo se amplía) y `tests/unit/test_project_state.py` (las secciones y el tope de 25.000 bytes).

### 0.2 · Las menciones, una por una

`git grep -n -i` sobre `.claude/skills`, `.claude/agents`, `docs/runbooks` y `CLAUDE.md` (más
«necesito que» y «que decidas» sueltos, por las líneas partidas). Ninguna mención viva cae fuera del
contrato salvo `docs/runbooks/CONTRATO-DE-RAMA.md:52-54`, que entra (decisión 2 de la sesión).

| Fichero:línea | Mención | Qué se hace |
|---|---|---|
| `.claude/skills/fase-cero/SKILL.md:77-83` | el paso 6, «con esta forma exacta» | se cambia (D2): los dos títulos |
| `.claude/skills/fase-cero/SKILL.md:93` | paso 8: «Espero tu respuesta a la PARADA» | se cambia (D2): solo si para |
| `.claude/skills/fase-cero/SKILL.md:101` | «Una PARADA nueva lleva el formato del paso 6» | se cambia (D2): el formato de cuando para |
| `.claude/skills/fase-cero/SKILL.md:103` | «Si la respuesta no contesta a un punto de «Lo que necesito que decidas»» | se cambia (D2) |
| `.claude/skills/fase-cero/SKILL.md:109-110` | Artefacto, el título partido | se cambia (D2) |
| `.claude/skills/fase-cero/SKILL.md:114` | Verificación: «en la PARADA» | se cambia (D2) |
| `.claude/agents/revisor.md:120` | «el informe tiene «Lo que necesito que decidas» (o su PARADA)» | se cambia (D2); el fragmento que fija el test se queda |
| `.claude/skills/retomar-rama/SKILL.md:24-26` | «Una PARADA (o un «Lo que necesito que decidas») posterior …» | se cambia (D2) |
| `docs/runbooks/ERRORES-RECURRENTES.md:138` | «(el encargo punto por punto, «Lo que necesito que decidas» …)» | no se toca: registro de su rama |
| `docs/runbooks/RITUAL.md:146-148` | «Es el único commit que el cierre añade a la rama …» | se cambia (D4a) |
| `docs/runbooks/RITUAL.md:139-140` | el de la fila «se cuenta … como el del contrato» | se cambia (D4a): y como el del PASO 1 |
| `docs/runbooks/RITUAL.md:222-225` | la puerta, «los commits de la rama, en el número esperado» | se cambia (D4a): qué entra en la cuenta |
| `docs/runbooks/RITUAL.md:249-251` | «haría falta un commit más en la rama después del `chore(cierre)`» | no se toca: es el caso del merge rechazado, que el PASO 1 no cambia |
| `docs/runbooks/RITUAL.md:159` | registro: «los commits de la rama … más este» | no se toca: ya cuenta todos, el PASO 1 incluido; D4b añade dos viñetas debajo |
| `.claude/skills/cerrar-rama/SKILL.md:34` | Entradas, «Numero de commits esperado» | se cambia (D4a) |
| `.claude/skills/cerrar-rama/SKILL.md:90` | paso 4, «con el numero esperado» | no se toca: remite a Entradas |
| `.claude/skills/cerrar-rama/SKILL.md:126-128` | Verificación: el último commit es el `chore(cierre)` | se cambia (D4a): gana la cuenta de Entradas. Lo que ya dice sigue siendo cierto con un PASO 1, que va antes del `chore(cierre)` (lo apunta el auditor) |
| `.claude/skills/cerrar-rama/SKILL.md:36` | Entradas, los commits de la rama para el registro | no se toca |
| `.claude/skills/entregar-rama/SKILL.md:102` | «commits de la rama» en el mensaje de la entrega | no se toca: es la entrega, no el cierre |
| `.claude/skills/cerrar-rama/SKILL.md:121-122` | Artefacto: «Se termina diciendo el sha final de `main`, el tag, el run de la CI y su `conclusion`» | se cambia (D4c y D4d) |
| `docs/runbooks/RITUAL.md:394-398` | «en el mensaje final del cierre si era el de `main`» | se cambia (D4c): una frase en ese párrafo |
| `.claude/skills/entregar-rama/SKILL.md:99-107` | «El mensaje final a Aleks» | no se toca: es el de la entrega |
| `docs/runbooks/ERRORES-RECURRENTES.md:149` | «b1 al mensaje final del cierre» | no se toca: registro |
| `docs/runbooks/CONTRATO-DE-RAMA.md:52-54` | el contrato sale «como primer paso del ritual tras la orden de cierre» | entra en el contrato y se cambia (D4a): el PASO 1 va antes, con el contrato |

Fuera del ámbito del `git grep`, vivas y sin tocar: `.claude/hooks/estado_sesion.py:29` (D1) y los
literales de `tests/unit/test_estado_sesion.py` y `tests/unit/test_revisor.py`, que solo ganan casos.
Y las listas de lo que admite el commit del cierre (herencia 1 del auditor): `RITUAL.md:118-119` (lo
que admite el `chore(cierre)`, dicho en el apartado de la fila), `:194-213` (el bloque y la puerta del
`chore(cierre)`) y `cerrar-rama:67-70`. No se tocan: hablan del commit de la fila y del
`chore(cierre)`, y el PASO 1 es otro commit, anterior, que admite lo que admita el contrato.

### 0.3 · Las deudas que toca la rama

Buscadas en `docs/state/DEUDA.md` por cada ruta del contrato y por sus piezas («fase-cero»,
«entregar-rama», «cerrar-rama», «retomar-rama», «revisor», «auditor», «RITUAL», «CLAUDE.md»,
«README», «test_estado_sesion», «test_revisor», «estado_sesion», «hook de arranque», «PARADA»,
«HOLDOUT-EXPOSICIONES», «HISTORIA», «orden de cierre», «skill»):

| Deuda (arranque) | ¿Qué toca de la rama? | Decisión |
|---|---|---|
| `:108` «Ni la skill entregar-rama ni el agente revisor llevan escrito el comando …» | entregar-rama y revisor | se paga en F2 (D5) y sale a HISTORIA en el mismo commit (D9) |
| `:107` «Restos de la mudanza de la deuda …» | cerrar-rama, el README, el auditor | se paga en parte (D4d, D7, D8) y la línea no se toca (D9): lo que queda, en «Para la orden de cierre» |
| `:109` «La pregunta de A-56 …» | nada | no aplica (D9: no se toca) |
| `:105` «HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037 …» | la fila del día | no aplica: la fila no escribe ninguna fecha de día reservado |
| `:51` «`arnes.dias_de_mercado` lee para calentar el M1 entero de marzo y de junio …» y `:99` «El día quemado de holdout-2 …» | nombran HOLDOUT-EXPOSICIONES | no aplica: la fila del día solo declara lo que ya leen todos los `make check` |

Las demás que casan, por línea (`grep -n -o -i` de esas palabras): `:3`, `:10` y `:17`, la cabecera
de DEUDA.md, que la rama no toca; `:25`, `:26`, `:54`, `:87`, `:90` y `:101`, «PARADA» como cita de
la respuesta a una PARADA de otra rama; `:27` y `:106`, «Para la orden de cierre» de otro informe;
`:38`, `:39` y `:93`, hallazgos del revisor de otras ramas. Ninguna nombra el hook, la fase 0 ni el
cierre como los toca esta rama. Y, para la viñeta de D6, un `grep -n -i` de «mismo comando», «lo de
antes», «delante», «guion-mismo-comando» y «NOMBRES_DE_ENTORNO» en DEUDA.md no da nada.

### 0.4 · El encargo frente al repo (el informe del auditor)

El subagente `auditor-encargo`, lanzado a las 12:58 con la LECTURA del encargo copiada entera (y,
de `guardia.py`, solo la cabecera y las dos funciones de D6), devolvió: 51 afirmaciones, 32
correctas, 2 incorrectas y 17 con matiz; 7 herencias no recogidas; ninguna FALSA que cambie una
decisión. Lo que añade a lo medido arriba, y qué hace la rama con cada cosa:

1. **La hora del encargo** («13:45 de Lima»): a las 12:59 la máquina daba 12:59 (`date`, y `date -u`
   17:59, así que está en la hora de Lima) y el encargo ya estaba copiado. INCORRECTA, menor; no
   cambia nada. Va a «Para Aleks».
2. **«Avisa de más, nunca de menos»** (QUÉ NO CAMBIA): MATIZ. El hook solo lee cabeceras, así que una
   PARADA con otro título no avisa (precedente: «Lo que decido sin parar», KAPPA-UNA-PARTICION.md:202).
   La skill lo cubre con la regla de que una fase 0 que para usa «Lo que necesito que decidas».
3. **test_hooks_utf8 lee RITUAL entero**, prosa incluida: ninguna frase nueva escribe
   «PYTHONUTF8=1 git commit».
4. **G.4 no nombra cerrar-rama** (QUÉ NO CAMBIA): MATIZ, sin efecto: no se recoge nada de G.1 ni G.4.
5. **D1, «cuatro ramas»**: MATIZ. El aviso está medido en grabador y en deuda, y deducido en puerta y
   recorte; RECORTE-ESTADO-2026-12.md:289 usó el título de la skill, no uno improvisado.
6. **D3**: ERRORES-RECURRENTES.md:141 la apunta como una serie que «se mide en cuatro ramas», con
   «cambia el encargo»; D3 la hace permanente y dice «cambia una decisión». La skill usa las palabras
   de D3 y cita la fila. Y el auditor marca CORRECTA/INCORRECTA/MATIZ donde la 0.0 dice
   CIERTA/FALSA/MATIZ: `auditor-encargo.md` dirá cómo se corresponden (decisión 4 de la sesión).
7. **D4a, tres precedentes que matizan la frase del encargo**, medidos por el auditor con
   `git log` de cada tag: F40h hizo DOS commits de PASO 1 (fc15008c y a4cf7d1d, el «1b»); F40g
   AMPLIÓ el contrato en su PASO 1 (34dc03e7, «Ampliado por la orden de cierre»); y F40i (a7856359)
   y el 1b de F40h no tocaron HOLDOUT-EXPOSICIONES, porque ese día la rama ya tenía su fila. RITUAL y
   cerrar-rama lo dirán así (decisión 1 de la sesión).
8. **D4a, la cuenta de Verificación de cerrar-rama no cambia** con un PASO 1 anterior al
   `chore(cierre)`, y el paso 4 (`:90`) también cuenta: arriba, en 0.2.
9. **D6**: además de lo que dice el encargo, `_es_preparacion` no admite ninguna redirección ni
   heredoc (`guardia.py:4189-4190`), y la lista de ejecuciones de la cabecera (`:44`) no es cerrada:
   `date` cuenta como una. Lo midió el auditor y lo midió la sesión (abajo, «Negativas de la
   guardia»); la viñeta lo dice.
10. **D7, «el tercer encabezado»**: el README ya recoge tres clases de la deuda (PAGADA, RECLASIFICADA
    y ACORTADA, `:97-113`), y HISTORIA usa además «# Technical Debt RESPONDIDA» una vez (`:4980`, de
    `trabajo/respuestas-ftmo`, 2026-10-05), que el README tampoco recoge. El README dirá «otro
    encabezado» (decisión 3 de la sesión); RESPONDIDA va a «Para la orden de cierre».
11. **Herencias**: (1) las listas de lo que admite el commit del cierre, arriba en 0.2; (2) que el
    revisor compruebe que ninguna cabecera de una fase 0 sin parada dispara el hook
    (ERRORES-RECURRENTES.md:156, lección de F40j): entra en el punto de `revisor.md` que D2 cambia;
    (3) `docs/runbooks/CONTRATO-DE-RAMA.md:52-54`: entra en el contrato; (4) los puntos 1 a 5 de
    RITUAL se citan por número desde otros ficheros: D4b añade viñetas DENTRO del punto 1 y el PASO 1
    va en un apartado propio, así que ningún número cambia; (5) los tests de la forma de D9: arriba,
    en 0.1; (6) lo de T8 que el encargo no toma (la lista de guiones en entregar-rama, el auditor
    contra la guardia, una negativa resuelta de otra forma que la propuesta, el PICO DE MEMORIA, el
    uso del plan): no entra, va a «Para la orden de cierre»; (7) esta rama cambia RITUAL y
    cerrar-rama, así que su propio cierre arranca con la rama puesta: va a «Para la orden de cierre».
12. **El pytest suelto de test_estado_sesion.py** con el test cambiado: riesgo de negativa; se mide en
    F1 y, si la guardia lo niega, vale el `make check` (lo prevé el encargo).

Negativas que tuvo el auditor, ninguna rodeada: un `for` (`t` fuera de `NOMBRES_DE_ENTORNO`), un
patrón de grep con acentos graves, `date; date -u`, y `git branch -a --list` en `solo_lectura.py`.

### Lo que no pude medir

- El `uv run pytest tests/unit/test_estado_sesion.py` suelto con el test cambiado: hasta F1.
- Por qué la guardia trata `date` como una ejecución: está fuera de lo que D6 deja leer de
  `guardia.py`. Se mide el efecto, no la causa.

### Exposiciones

Ninguna de material del trader. La fila del día (`HOLDOUT-EXPOSICIONES.md`, la 296 en el árbol de la
apertura) la insertó un guion de la carpeta de trabajo, `insertar_fila.py`, que no imprime nada del
fichero: se ensayó antes en un clon desechable de `git worktree add --detach` y después se ejecutó
en el repo; el clon se quitó con `git worktree remove`. La tabla se localizó solo por números de
línea (cabecera en la 15, última fila en la 295, cinco columnas), con un `awk` que imprime solo
números; las columnas, de `tests/unit/test_fila_del_dia.py`. La comprobación del ensayo fue
`git diff -U0 --stat` en el clon, y `-U0` lleva consigo el parche: imprimió el `--stat` («1
insertion»), la fila propia y la cabecera del trozo, `@@ -295,0 +296 @@`, seguida de la línea que
git toma como contexto, que es la última anterior que empieza por letra, así que de prosa: las filas
empiezan por `|` y no pueden salir ahí. Es lo mismo que imprimirá el `git diff -U0 main` de D5, y la
skill lo dirá. Ninguna fila ajena se imprimió.

## Decisiones de la sesión (sin parada)

La fase 0 no para: ninguna afirmación FALSA cambia una decisión (la 15 solo toca la propuesta de la
hoja); ningún cambio pedido obliga a tocar una ruta protegida, un bloque de código de RITUAL ni a
relajar un test; y Claude Code deja editar los seis ficheros de `.claude/` del contrato (0.0, 16).
Decisiones que toma la sesión para seguir, cada una con su porqué:

0. **La entrada de la hoja se propone como G.11**, no G.10, que ya existe (0.0, 15).
1. **D4a con los precedentes medidos**: el PASO 1 es «uno o más commits de la rama»; lo que toca
   cabe en `rutas_permitidas` o la orden amplía el contrato en ese mismo commit (F40g); y lleva la
   fila de HOLDOUT del día si ese día la rama todavía no la tiene (G2). Escribir «un commit», «cabe»
   y «lleva la fila» sin más dejaría en RITUAL tres frases que los cierres de F40g a F40i ya
   desmienten (0.4, punto 7).
2. **El contrato gana `docs/runbooks/CONTRATO-DE-RAMA.md`**: su `:52-54` dice que el contrato sale
   «como primer paso del ritual tras la orden de cierre», y con el PASO 1 escrito eso ya no es así
   (lo prevé el encargo: «otro runbook que describa el mismo mecanismo»). La ampliación va en el
   commit de esta fase 0, junto con el informe y nada más del repo (desviación 2), y el texto
   cambia en F2.
3. **D7 dice «otro encabezado», no «el tercero»**: el README ya recoge PAGADA, RECLASIFICADA y
   ACORTADA. RESPONDIDA no se recoge: el encargo no lo pide.
4. **`auditor-encargo.md` dice cómo se corresponden sus veredictos con los de la 0.0**: CORRECTA es
   CIERTA, INCORRECTA es FALSA, y MATIZ es MATIZ. Sin eso, D3 dejaría dos vocabularios para la misma
   tabla.
5. **D3 con las palabras de D3** («una FALSA que cambia una decisión es PARADA»), citando la fila de
   `trabajo/video-enero-2024` en ERRORES-RECURRENTES, que es donde vive la decisión del 2026-11-29.
6. **El punto 5 del eje (b) de `revisor.md`** acepta los dos títulos y, en una fase 0 sin parada,
   mira que ninguna cabecera del informe lleve «PARADA» en mayúsculas (herencia 2): es el mismo
   punto que D2 cambia.
7. **La viñeta de D6** no presenta como cerrada la lista de ejecuciones, dice que tampoco caben
   redirecciones delante y nombra `NOMBRES_DE_ENTORNO` y `date`, todo medido (0.4, punto 9; las
   negativas, abajo).
8. **Lo que queda de T8 y la clase RESPONDIDA** no entran: van a «Para la orden de cierre».

## F1 · La fase 0 escrita y lo documental (D2, D3, D6, D7, D8)

**El test primero (13:44 por `date`).** `tests/unit/test_revisor.py` gana el fragmento
«Decisiones de la sesión (sin parada)» en la tupla de
`test_las_instrucciones_tienen_los_dos_ejes_y_las_tres_gravedades`. Con `revisor.md` aún sin tocar,
`uv run pytest tests/unit/test_revisor.py -q -k test_las_instrucciones_tienen_los_dos_ejes` falló:
`AssertionError: Decisiones de la sesión (sin parada)` (`tests/unit/test_revisor.py:94`). El rojo
no se commiteó.

**Los dos de regresión** en `tests/unit/test_estado_sesion.py`, verdes antes y después porque el hook
no cambia (`git diff main -- .claude/hooks` vacío): `test_la_fase_0_que_no_para_no_espera` (con
«## Decisiones de la sesión (sin parada)», ni ESPERANDO ni AVISO) y
`test_la_palabra_en_mayusculas_en_un_titulo_si_espera` (con «## Decisiones (sin PARADA)», ESPERANDO).
`uv run pytest tests/unit/test_estado_sesion.py -p no:cacheprovider -k "fase_0_que_no_para or
mayusculas_en_un_titulo" -rA`: `2 passed, 13 deselected`. Y el fichero entero, suelto y ya cambiado:
`15 passed` (la segunda mitad de la 0.0, 16: la guardia no lo negó). `uv run botsito state check`
pidió subir el recuento de 2424 a 2426, y `PROJECT_STATE.md` lo dice. La línea de pytest del
contrato, con F1 estadiado: `113 passed` (sin `-q`: la configuración del proyecto ya lo pone, y con
dos no sale la línea de resumen).

**Lo que cambia, fichero por fichero:**

- `.claude/skills/fase-cero/SKILL.md` (D2 y D3): la `description` nombra la 0.0 y las decisiones de
  la sesión; el paso 3 gana como primer punto «0.0 · Afirmaciones del consultor», sin renumerar, con
  la regla de la FALSA que cambia una decisión, su origen y la equivalencia con los veredictos del
  auditor; el paso 6 da los dos títulos y por qué (el hook, con su condición exacta, leída en
  `.claude/hooks/estado_sesion.py:106-123`); el paso 8, «Cuando llega la respuesta» (puntos 2 y 3),
  Artefacto y Verificación los nombran. El título de Artefacto ya no está partido en dos líneas.
- `.claude/skills/retomar-rama/SKILL.md` (D2): el punto 3 acepta los dos títulos, dice cuál es cuál
  y qué hacer si el hook avisa de una espera que el informe no tiene.
- `.claude/agents/revisor.md` (D2): el punto 5 del eje (b) acepta los dos títulos y dice cuál es
  cuál; con el de la fase 0 que no para, pide que el informe diga por qué no paró y que ninguna
  cabecera de la fase 0 dispare el hook (herencia 2 del auditor). El fragmento «Lo que necesito que
  decidas» sigue.
- `.claude/agents/auditor-encargo.md` (D3 y D8): lo primero que contrasta es la 0.0; sus
  veredictos se corresponden con los de la 0.0 (decisión 4 de la sesión); y el orden lo da la hoja
  de ruta, sin nombrar ninguna letra. La frase nueva dice además que la Next Action añade que el
  consultor decide el orden en cada encargo, porque lo dice `PROJECT_STATE.md:23` («El orden lo
  decide el consultor en cada encargo») y la cabecera de la hoja dice que lleva «El ORDEN y el
  ESTADO vivos de todo lo pendiente» (`docs/plan/HOJA-DE-RUTA.md:3`): las dos son ciertas.
- `CLAUDE.md` (D6): la viñeta nueva de «Trampas medidas», tras la de `make check` con la salida a un
  fichero. Cada cosa que dice, de dónde sale: la lista de lo que cabe delante, de `_es_preparacion`
  (`guardia.py:4185-4204`: `cd` con un argumento que no sea `-`; `export` con `NOMBRE=valor` en cada
  argumento; `set` por `_set_admitido`; ninguna redirección ni heredoc); que una asignación fuera de
  `NOMBRES_DE_ENTORNO` se niega, de la medida con `A=1` (la negativa no sale de esas dos funciones,
  por eso la viñeta lo dice aparte); lo de detrás, del mensaje de la guardia y de la medida con
  `| tee`; qué es una ejecución, de la cabecera (`guardia.py:43-48`: «un guion, codigo en linea, un
  heredoc, `make`, `pytest`, `botsito`, lo que lanza `find -exec` o un alias de git»), más `date`
  (medido) y menos `uv run ruff check` (medido sin querer, abajo); que PowerShell no admite
  ninguna, de la cabecera (`guardia.py:48`, leída, no medida); y los ejemplos, de las medidas. No
  escribe «dos ejecutables».

**El primer `make check` de F1 salió en rojo** (entre las 13:44 y las 13:51 por `date`, en el paso
de lint, el primero tras el contrato): `ruff check` dio
`line-too-long` en el docstring nuevo de `tests/unit/test_estado_sesion.py:129` (101 > 100). Se
acortó, y antes de relanzar se pasaron `ruff check`, `ruff format --check` y `mypy` sobre los dos
tests (los tres en verde, 13:51). Al estadiar el arreglo, el comando
`git add tests/unit/test_estado_sesion.py && uv run ruff check tests/unit/test_estado_sesion.py
tests/unit/test_revisor.py` PASÓ la guardia, aunque lleva `git add` delante de `uv run`: la guardia
no trata `uv run ruff` como una ejecución de las suyas. La primera redacción de la viñeta de D6
decía «`git add` seguido de `uv run` … se niegan», que era más de lo medido (lo negado fue
`uv run botsito state check`); se corrigió antes del commit, y la viñeta lo dice.
- `docs/state/README.md` (D7): el encabezado `# Technical Debt REESCRITA · excepción declarada en
  <rama> (<fecha>)` como otra excepción declarada, que solo abre una orden de cierre del consultor
  que nombre la línea; con su único uso (`docs/state/HISTORIA.md:26385`, cierre de
  `trabajo/grabador-sin-bucle`, PASO 2 de su orden, leído en `:26385-26394`). Dice «otro
  encabezado» y no «el tercero» (decisión 3 de la sesión).

## F2 · El cierre y la entrega (D4, D5, D9)

Los precedentes del PASO 1, medidos por la sesión antes de escribir (13:53-14:00 por `date`), con
`git log --oneline -N "stable/<tag>^{commit}^2"` y `git show --stat --format= <sha>`:

| Tag | PASO 1 | ¿Toca HOLDOUT? | ¿Toca el contrato? | Después |
|---|---|---|---|---|
| F40f | 96c6203c | sí | — | 34e0e88b (la fila del 2026-12-07) y bdd2c06a (`chore(cierre)`) |
| F40g | 34dc03e7 | — | sí (lo amplía) | a8548a3f (`chore(cierre)`) |
| F40h | fc15008c («paso 1 del cierre, adelantado») y a4cf7d1d («paso 1b») | a4cf7d1d, no | — | 9f9e7a4f (`chore(cierre)`) |
| F40i | a7856359 | no | — | 5699ec53 (`chore(cierre)`) |
| F40j | b3ea85fa («la revisión del consultor, la fila del diagnóstico y la orden de cierre») | — | — | 221661a2 (`chore(cierre)`) |

Las casillas con «—» no se midieron. `git log --oneline "stable/F40j-deuda-a-su-fichero^{commit}^1..stable/F40j-deuda-a-su-fichero^{commit}^2"`
da 7 commits, el último el `chore(cierre)`: es el comando que cerrar-rama gana en Verificación,
probado aquí sobre un tag real.

**Lo que cambia, fichero por fichero:**

- `docs/runbooks/RITUAL.md` (D4), solo prosa: los 18 bloques de código son idénticos a los de
  e9b481d3 (un guion de la carpeta de trabajo, de solo lectura, que extrae los bloques de
  `git show HEAD:docs/runbooks/RITUAL.md` y del fichero y los compara: «bloques en HEAD: 18; ahora:
  18; identicos: True»).
  - Un apartado nuevo, «La orden de cierre, como llega: el PASO 1», antes de «Antes del merge: la CI
    de Linux»: qué es el PASO 1 (uno o más commits, decisión 1 de la sesión), los precedentes, que
    cabe en el contrato o la orden lo amplía, cuándo lleva la fila, que se cuenta en la puerta y en
    el registro (D4a); y D4e.
  - La fila del día: puede haberla traído el PASO 1, y su commit se cuenta como el del contrato y los
    del PASO 1.
  - La frase del «único commit» pasa a «Es el último commit de la rama. Antes de él, el cierre puede
    haber añadido otros…» (D4a).
  - El registro gana dos viñetas: las filas de HOLDOUT de la rama por fecha, sin copiarlas, con el
    comando `-U0`, y las decisiones de la orden (D4b).
  - La puerta de `git log --oneline main..trabajo/<rama>` dice qué entra en el número esperado (D4a).
  - El párrafo que habla del mensaje final del cierre gana su contenido: sha, tag, run y
    `conclusion`, las ramas que quedan en local y en `origin`, el tamaño de `PROJECT_STATE.md` y el
    número de viñetas de DEUDA.md (D4c).
- `docs/runbooks/CONTRATO-DE-RAMA.md` (D4a, decisión 2 de la sesión): el contrato sale en el
  `chore(cierre)`, y el PASO 1 va antes, con el contrato en la rama.
- `.claude/skills/cerrar-rama/SKILL.md` (D4):
  - D4e en «Cuando se ejecuta».
  - Entradas gana «La orden de cierre, TAL CUAL» y el número de commits cuenta el PASO 1 (D4a).
  - Herramientas nombra la hoja de ruta (D4d).
  - Un párrafo «Antes, el PASO 1 de la orden» encabeza el recorrido sin renumerar los pasos, y la
    puerta de entrada pide la orden copiada (D4a).
  - El registro del paso 3, como el de RITUAL (D4b).
  - Artefacto nombra la hoja y DEUDA.md y el mensaje final entero (D4c, D4d).
  - Verificación gana la cuenta de los commits que entraron con el merge (D4a).
- `.claude/skills/entregar-rama/SKILL.md` (D5):
  - Límites: las horas con `date`; de HOLDOUT, solo la fila propia, con el comando `-U0` y qué
    trae la cabecera del trozo; y el comando, entero y con `-U0`, para un subagente.
  - El paso 4: la sección «Negativas de la guardia», escrita en el momento; y lo preparado para la
    orden va al PASO 1 o al `chore(cierre)`.
  - El paso 6: `state check` antes del `make check` si el commit añade o quita tests.
  - El paso 8: el comando `-U0` va en el alcance del revisor.
- `.claude/agents/revisor.md` (D5): en el punto 3 del eje (a), solo las filas de la rama, con el
  comando `-U0` o por número de línea; en el punto 9, el ensayo sobre copias sueltas se busca
  también en el diff (`git diff --name-status main...HEAD` y `git status --short`).
- `docs/state/DEUDA.md` (D9): sale la línea 108 («Ni la skill entregar-rama ni el agente revisor…»)
  y entra en `docs/state/HISTORIA.md`, al final, bajo «# Technical Debt PAGADA · sale de
  docs/state/DEUDA.md en trabajo/cierre-escrito (2026-12-09)», con su texto literal, su condición
  (a) y su evidencia. «Restos de la mudanza…» y la de A-56 no se tocan.

## Negativas de la guardia (declaradas en el momento)

1. 12:46, al comprobar la base: `grep … && git rev-parse … && wc -c … && grep -c … && grep -c … &&
   date …` lo negó: «ejecutar `date`: antes, en el mismo comando, va `grep -n ^- Tag:  docs/state/HISTORIA.md`».
   Se partió como propone la guardia: los recuentos en una llamada y `date` en otra.
2. 13:14, tras las ediciones reversibles de la 16: `git status --short; echo …; date '+%H:%M'` lo
   negó: «ejecutar `date`: antes, en el mismo comando, va `git status --short`». Igual: dos llamadas.
3. 13:53, al medir los precedentes del PASO 1: `for t in F40f F40g F40h F40i F40j; do :; done;
   git tag -l "stable/F40[f-j]*"` lo negó: «ejecutar `for t`: el bucle `for` fija `t`, que no esta
   en la lista (`NOMBRES_DE_ENTORNO`)». El bucle, vacío, se coló por error delante del comando; se
   rehízo sin él (`git tag -l` solo), y cada `git log` de los precedentes fue en su llamada.

Y una del clasificador de Claude Code, no de la guardia: a las 12:48, un `git grep -n -F "| Fecha |"`
sobre `tests`, `scripts`, `docs/runbooks` y `.claude/skills` para hallar las columnas de la tabla de
exposiciones. No se repitió así: las columnas salieron de `tests/unit/test_fila_del_dia.py`, nombrado
fichero a fichero (el encargo prohíbe el grep sobre `tests/unit` entero).

Para D6 la sesión pasó por stdin a `.claude/hooks/guardia.py` (que es el de `main`) diez comandos
escritos en JSON en la carpeta de trabajo, sin ejecutar ninguno (salida 2 = niega, 0 = deja):

| Comando | Salida | Lo que dice |
|---|---|---|
| `git add docs/validation/CIERRE-ESCRITO.md && uv run botsito state check` | 2 | «ejecutar `botsito state check`: antes, en el mismo comando, va `git add …`» |
| `git add docs/validation/CIERRE-ESCRITO.md && make check > make-check.log 2>&1` | 2 | «ejecutar `make check`: antes … va `git add …`» |
| `wc -c PROJECT_STATE.md && date '+%H:%M'` | 2 | «ejecutar `date`: antes … va `wc -c PROJECT_STATE.md`» |
| `uv run pytest tests/unit/test_revisor.py -q \| tee salida.txt` | 2 | «detras, en la misma tuberia, va `tee salida.txt`: solo filtros que leen de la entrada estandar y no escriben ningun fichero» |
| `cd "C:/Users/USER/Desktop/Bot v3" && A=1 && export PYTHONUTF8=1 && set -e && uv run pytest … \| tail -3` | 2 | «el nombre de entorno `A` no esta en la lista cerrada (`NOMBRES_DE_ENTORNO`)» |
| el mismo sin `A=1` | 0 | — |
| `PYTHONUTF8=1 uv run pytest tests/unit/test_revisor.py -q` | 0 | — |
| `cd docs && cd validation && uv run botsito state check` | 0 | — |
| `git status --short && git log --oneline -3 && wc -c PROJECT_STATE.md` | 0 | — (nada se ejecuta) |
| `uv run botsito state check && git add PROJECT_STATE.md` | 0 | — (lo de detrás no lo mira `_exigir_lo_de_antes`) |

Un undécimo, `cd docs && export PYTHONUTF8=1 && set -e && uv run pytest tests/unit/test_revisor.py -q
| tail -3`, salió 2 por otra razón: «tests/unit/test_revisor.py no existe al inspeccionar el
comando» (tras el `cd`, la ruta relativa no existe). No se cuenta.

## Desviaciones

1. **El auditor, después de medir.** La skill `fase-cero` lo pone antes del inventario (paso 2), y el
   encargo también (0.4). Se lanzó a las 12:58, con buena parte de la 0.0 y del 0.2 ya medidos pero
   sin nada escrito en el informe. Lo medido se contrastó después con lo suyo (0.4): coincidió en
   todo menos en lo que el auditor añadió, que entra arriba.
2. **El contrato, ampliado en el commit de la fase 0** con `docs/runbooks/CONTRATO-DE-RAMA.md`
   (decisión 2 de la sesión). En el mismo commit, el comentario del `riesgo` decía «tres skills»
   cuando el contrato nombra cuatro; ahora dice cuatro y nombra CONTRATO-DE-RAMA.
3. **Lectura de más en `.claude/hooks/guardia.py`.** D6 deja leer la cabecera, `_es_preparacion` y
   `_exigir_lo_de_antes`. Un Read de las líneas 4185 a 4294 cubrió, además, las que hay entre las
   dos y detrás: `_es_filtro` (4207), `_visible` (4228), `_hay_sustitucion_de_proceso` (4235),
   `_niega` (4244), `_exigir_sin_expansiones` (4249) y el principio de `_exigir_lo_de_a_la_vez`
   (4274). La viñeta de D6 se apoya solo en la cabecera, en esas dos funciones, en el mensaje de la
   guardia y en las diez medidas por stdin; nada de lo leído de más se cita.
4. **Un listado de nombres en `diagnosticos/NOCHE-2026-12-09/`.** El encargo deja leer de esa carpeta
   `T8-LECCIONES-CIERRES.md` y sus `.patch`, y nada más. Para localizarlos, un `ls` de la carpeta con
   `| grep -i T8` detrás imprimió los nombres que casan con «T8» (el informe y sus parches); no se
   abrió ningún otro fichero.

## Estado

EN CURSO.
