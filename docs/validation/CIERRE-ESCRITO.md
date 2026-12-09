# CIERRE-ESCRITO · La fase 0 que no para, la 0.0, la orden de cierre como llega y HOLDOUT sin filas ajenas

> PLANTILLA: informe de la rama `trabajo/cierre-escrito`. La base, la 0.0, lo que fijan los
> tests, el inventario 0.2, lo hecho por fase, los tests nuevos, «El encargo, punto por punto», las
> negativas de la guardia, las desviaciones, «Lo que no se pudo medir o decidir», «Para Aleks»,
> «Para la orden de cierre», la CI, el revisor y el Estado.
>
> Commits de la rama: ecc7c853 (apertura), 8a052a44 (fase 0), e9b481d3 (F1), 3c46b15d (F2) y el
> de la entrega, que lleva este informe terminado.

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

## Fase 0 (2026-12-09), commit 8a052a44

Medida entre las 12:50 y las 13:14 (`date`). El árbol de la rama solo cambia, respecto a `main`
31f6b740, el encargo, el contrato, `PROJECT_STATE.md`, el Archivo 105 al final de HISTORIA, la fila
del día y este informe (commit de apertura ecc7c853), así que todo lo que la 0.0 cita está como en
`main`: las líneas citadas son de `main` 31f6b740. La fase 0 no para: no se dio ninguna de las
condiciones del encargo (abajo, «Decisiones de la sesión (sin parada)»).

Orden: la skill `fase-cero` lanza el auditor antes del inventario (paso 2), y el encargo lo repite
(0.4). Aquí se lanzó a las 12:58, después de medir buena parte de la 0.0 y del 0.2 y antes de
escribir nada de la fase 0 en el informe; lo medido se contrastó después con lo suyo (desviación 1).

### 0.0 · Afirmaciones del consultor, medidas

16 afirmaciones: 11 CIERTAS y 5 con MATIZ (2, 3, 4, 15 y 16) al cerrar la fase 0; la 16 quedó
CIERTA entera al medir su segunda mitad en F1. Ninguna FALSA cambia una decisión: la parte «como
G.10» de la 15 es falsa y solo toca la propuesta para la orden de cierre.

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
   negativas, abajo). (La versión de F1 sí la presentaba como cerrada; lo vio el revisor, a2, y se
   corrigió en el commit de la entrega.)
8. **Lo que queda de T8 y la clase RESPONDIDA** no entran: van a «Para la orden de cierre».

## F1 · La fase 0 escrita y lo documental (D2, D3, D6, D7, D8), commit e9b481d3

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
  y qué hacer si el hook avisa de una espera que el informe no tiene. Tras el revisor (b3), en el
  commit de la entrega, vuelve la frase general de `main` («Una PARADA … posterior a la ultima
  respuesta significa que se espera») y sale la regla del hook, que no pedía D2.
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
  escribe «dos ejecutables». Tras el revisor (a1 y a2), en el commit de la entrega: el título dice
  «y detras, en su misma tuberia, solo filtros», porque detrás de una ejecución y fuera de la
  tubería pasa lo que no ejecuta; la lista de ejecuciones va «entre otras» y dice que no es cerrada
  (el `for` y un subcomando de git fuera de la lista cerrada de la guardia); y sale «varias lecturas
  de git encadenadas pasan, porque no ejecutan nada», que solo estaba medido con `status` y `log`.
  Las tres medidas nuevas, en «Negativas de la guardia».
- `docs/state/README.md` (D7): el encabezado `# Technical Debt REESCRITA · excepción declarada en
  <rama> (<fecha>)` como otra excepción declarada, que solo abre una orden de cierre del consultor
  que nombre la línea; con su único uso (`docs/state/HISTORIA.md:26385`, cierre de
  `trabajo/grabador-sin-bucle`, PASO 2 de su orden, leído en `:26385-26394`). Dice «otro
  encabezado» y no «el tercero» (decisión 3 de la sesión).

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

## F2 · El cierre y la entrega (D4, D5, D9), commit 3c46b15d

Los precedentes del PASO 1, medidos por la sesión antes de escribir (13:53-14:00 por `date`), con
`git log --oneline -N "stable/<tag>^{commit}^2"` y `git show --stat --format= <sha>`:

| Tag | PASO 1 | ¿Toca HOLDOUT? | ¿Toca el contrato? | Después |
|---|---|---|---|---|
| F40f | 96c6203c | sí, dos filas: (a) «completa, sin editarla, la fila del añadido» de ese día (b14598c7, 21:32, ya había tocado HOLDOUT), y (b) «la exposicion del auditor independiente del consultor», que es la exposición nueva | — | 34e0e88b (la fila del 2026-12-07) y bdd2c06a (`chore(cierre)`) |
| F40g | 34dc03e7 | sí, una línea: «la cuarta fila del dia, la del PASO 1» | sí (lo amplía) | a8548a3f (`chore(cierre)`) |
| F40h | fc15008c («paso 1 del cierre, adelantado»: lo pidió un añadido del consultor del 2026-12-08, 03:55, ANTES de la orden) y a4cf7d1d («paso 1b», con la orden de las 11:00) | a4cf7d1d, no | — | 9f9e7a4f (`chore(cierre)`) |
| F40i | a7856359 | no | — | 5699ec53 (`chore(cierre)`) |
| F40j | b3ea85fa («la revisión del consultor, la fila del diagnóstico y la orden de cierre») | sí, una línea: la del diagnóstico, con la fila del 2026-12-09 ya en la rama (0951d537, 00:53) | — | 221661a2 (`chore(cierre)`) |

Las casillas con «—» no se midieron. Las de HOLDOUT de F40g y F40j se midieron tras la primera
pasada del revisor, solo con `git show --stat` (nombres y recuentos, ninguna fila), y el porqué de
cada fila, tras la segunda (c1), con los mensajes de los commits (`git show -s --format=%b`) y sus
horas (`git show -s --format='%h %ad %s' --date=iso`). En los tres PASO 1 que tocan HOLDOUT, la
rama ya tenía fila ese día: la llevaron para declarar una exposición nueva, no porque G2 la pidiera.
F2 los dio como ejemplos de «si ese día la rama no tiene fila, el PASO 1 la lleva», y estaba mal
(c1). El mensaje de fc15008c también se leyó con `git show -s`. `git log --oneline "stable/F40j-deuda-a-su-fichero^{commit}^1..stable/F40j-deuda-a-su-fichero^{commit}^2"`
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
    orden va al PASO 1 o al `chore(cierre)` (esto último, deshecho en el commit de la entrega por el
    hallazgo b1 del revisor: vuelve a decir lo de `main`, «van al `chore(cierre)`»).
  - El paso 6: `state check` antes del `make check` si el commit añade o quita tests.
  - El paso 8: el comando `-U0` va en el alcance del revisor.
- `.claude/agents/revisor.md` (D5): en el punto 3 del eje (a), solo las filas de la rama, con el
  comando `-U0` o por número de línea; en el punto 9, el ensayo sobre copias sueltas se busca
  también en el diff (`git diff --name-status main...HEAD` y `git status --short`).
- `docs/state/DEUDA.md` (D9): sale la línea 108 («Ni la skill entregar-rama ni el agente revisor…»)
  y entra en `docs/state/HISTORIA.md`, al final, bajo «# Technical Debt PAGADA · sale de
  docs/state/DEUDA.md en trabajo/cierre-escrito (2026-12-09)», con su texto literal, su condición
  (a) y su evidencia. «Restos de la mudanza…» y la de A-56 no se tocan.

### Lo que dicen RITUAL, cerrar-rama y entregar-rama, pasaje por pasaje (tras F2, 3c46b15d, y los arreglos del revisor en el commit de la entrega)

La primera versión de esta tabla, sobre 3c46b15d, marcaba «sí» en todas las filas, y el revisor
encontró dos contradicciones (b1 y b2) y una diferencia de palabras (b7). Esta es la tabla con los
arreglos; las filas que cambiaron lo dicen.

| Tema | `docs/runbooks/RITUAL.md` | `.claude/skills/cerrar-rama/SKILL.md` | `.claude/skills/entregar-rama/SKILL.md` | ¿Lo mismo? |
|---|---|---|---|---|
| Qué es el PASO 1 | «La orden de cierre, como llega»: uno o más commits de la rama, sellados, antes del `/cerrar-rama`, que copian la orden TAL CUAL al final del encargo y en el informe y hacen en la rama lo que la orden mande; uno puede ir adelantado, pedido por un añadido del consultor antes de la orden (fc15008c de F40h, hallazgo a3); lo de después es el PASO 2 | «Antes, el PASO 1 de la orden, si lo trae»: lo mismo, con el adelantado y la remisión a RITUAL | no lo trata | sí |
| Lo preparado para la orden: Next Action, hoja y DEUDA | puntos 3 y 4: TODO cambio de la Next Action que mande la orden va en el `chore(cierre)`, y la hoja junto a ella | paso 3: lo mismo | paso 4: «van al `chore(cierre)`, que tambien es un commit de la rama», como en `main` | sí, tras b1: en 3c46b15d entregar-rama decía «al PASO 1 de la orden, si lo trae, o al `chore(cierre)`», que contradecía a RITUAL, a cerrar-rama y a `docs/state/README.md:55-60` |
| La orden copiada | la copia el PASO 1, si lo hay | puerta de entrada: «si la orden trajo PASO 1, la orden copiada tal cual al final del encargo y en el informe (la copia el PASO 1)» | no lo trata | sí, tras b2: en 3c46b15d la puerta la pedía siempre. Sin PASO 1, ninguno de los tres dice quién la copia («Para la orden de cierre», 7) |
| El PASO 1 y el contrato | cabe en `rutas_permitidas`, o la orden amplía el contrato en ese mismo commit (F40g) | lo mismo | no lo trata | sí; `docs/runbooks/CONTRATO-DE-RAMA.md` dice lo mismo |
| El PASO 1 y la fila del día | la lleva si ese día la rama no la tiene (G2); si ya la tiene, G2 no pide otra (F40i, el «1b» de F40h); y si declara una exposición nueva, lleva la suya aunque ya haya otra ese día (F40f, F40g y F40j; corregido tras c1 de la segunda pasada); si es del mismo día que el cierre, el commit propio de la fila no hace falta; el apartado de la fila dice que la puede haber traído el PASO 1 | la lleva si ese día la rama no la tiene (G2) | paso 6: la fila del día antes de cada `make check` de un día nuevo (sin cambio) | sí |
| Las cuentas de commits | la fila «se cuenta … como el del contrato y los del PASO 1»; el contrato «es el último commit de la rama», y antes pueden ir los del PASO 1 y el de la fila, «todos se cuentan»; la puerta: los que daba el mismo `git log --oneline main..trabajo/<rama>` antes de empezar el `/cerrar-rama` (los del PASO 1 incluidos), más el de la fila si hizo falta y el `chore(cierre)` | Entradas: `git log --oneline main..<rama>` antes de empezar el recorrido (ya cuenta los del PASO 1), más el de la fila si hizo falta y el del contrato; Verificación: los que entraron con el merge son los de Entradas, con el comando `^1..^2` | no cuenta commits del cierre (su mensaje final lista los commits de la rama, que es otra cosa) | sí, tras b7: en 3c46b15d la puerta de RITUAL contaba «los de la rama hasta la entrega», y un commit posterior a la entrega que no fuera del PASO 1 caía en una cuenta y no en la otra |
| El registro de HISTORIA | los commits de la rama, más este; los runs; las filas de HOLDOUT por fecha, sin copiarlas, con el comando `-U0`; las decisiones de la orden | paso 3: los commits (los del PASO 1 incluidos), los runs, las filas por fecha sin copiarlas con el comando `-U0`, las decisiones de la orden | no lo escribe (su introducción: el cierre es de `cerrar-rama`) | sí |
| El mensaje final del cierre | sha final de `main`, tag, run de la CI de `main` y su `conclusion`, ramas que quedan en local y en `origin`, tamaño de `PROJECT_STATE.md`, viñetas de `docs/state/DEUDA.md`, y lo demás que pida la orden | Artefacto: lo mismo, con los mismos comandos | «El mensaje final a Aleks» es el de la ENTREGA (commits, runs, encargo, revisor, decisiones, la frase final): otro mensaje, que no habla del cierre | sí |
| Qué runbook y qué skill sigue el cierre | si la rama los cambia, los de la rama, leídos con la rama puesta antes del `git checkout main` | lo mismo, en «Cuando se ejecuta» | no lo trata | sí |

Y contra `CLAUDE.md` y `docs/state/README.md`:
- `CLAUDE.md` («Se trabaja en una rama»): los commits en `trabajo/*` los hace Claude Code, y el
  cierre en `main` solo con orden explícita. El PASO 1 es un commit de la rama hecho con la orden ya
  dada: no lo contradice.
- `CLAUDE.md` y `docs/state/README.md` (régimen de `docs/state/DEUDA.md`): «se edita en la rama, en
  el commit que paga o anota la deuda, o en el `chore(cierre)`», nunca en el commit de estado de
  `main`. Los tres textos mandan lo que prepara la entrega al `chore(cierre)`: no lo contradicen.
  (La primera versión de este punto defendía la frase de entregar-rama que el revisor tumbó en b1:
  miraba solo DEUDA y no la Next Action, que el README, `:55-60`, manda entera al commit que saca
  el contrato.)
- `docs/state/README.md` (D7): REESCRITA solo con una orden de cierre que la nombre. RITUAL, punto
  5, nombra PAGADA y RECLASIFICADA para lo que sale; REESCRITA no saca la línea, la reescribe, así
  que no se contradicen, pero RITUAL no la nombra (va a «Para la orden de cierre», 5).

## Los tests nuevos

| Test | Qué fija | Rojo antes |
|---|---|---|
| `tests/unit/test_revisor.py::test_las_instrucciones_tienen_los_dos_ejes_y_las_tres_gravedades`, fragmento «Decisiones de la sesión (sin parada)» | que `revisor.md` nombre el título de la fase 0 que no para | sí: visto en rojo a las 13:44, antes de tocar `revisor.md` (F1), y sin commitear |
| `tests/unit/test_estado_sesion.py::test_la_fase_0_que_no_para_no_espera` | con «## Decisiones de la sesión (sin parada)», el hook no dice ESPERANDO ni AVISO | no: de regresión, verde antes y después (el hook no cambia) |
| `tests/unit/test_estado_sesion.py::test_la_palabra_en_mayusculas_en_un_titulo_si_espera` | con «## Decisiones (sin PARADA)», el hook dice ESPERANDO | no: de regresión, verde antes y después |

Funciones de test: de 2424 a 2426 (`uv run botsito state check`). En `make check`: 4246 passed en la
fase 0 y 4248 en F1 y F2, siempre con 6 xfailed.

## El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Rama `trabajo/cierre-escrito`; el tag no se crea | Hecho | `git tag -l "stable/F40k*"`: nada |
| 2 | Abrirla con `abrir-rama` y copiar el encargo tal cual | Hecho | ecc7c853; `docs/encargos/trabajo-cierre-escrito.md` |
| 3 | El contrato del encargo; otro runbook, «en un commit propio» | Hecho de otra forma | ampliado con `docs/runbooks/CONTRATO-DE-RAMA.md` en 8a052a44, el commit de la fase 0, no en uno propio (decisión 2 de la sesión; desviación 2) |
| 4 | QUÉ NO CAMBIA: ningún hook, ni la guardia, ni `settings.json` | Hecho | `git diff --numstat main...HEAD -- .claude/hooks .claude/settings.json`: nada |
| 5 | Ningún test se borra ni se relaja | Hecho | `git diff --numstat main...HEAD -- tests`: 17 y 3 líneas añadidas, 0 quitadas |
| 6 | Ningún bloque de código de RITUAL | Hecho | 18 bloques idénticos (F2) |
| 7 | No se toca cuándo se pide la CI de `fix/` | Hecho | ninguna línea cambiada de RITUAL, cerrar-rama ni entregar-rama nombra «plataforma» (`git diff -U0 … \| grep "^[-+]" \| grep -c -i plataforma`: 0) |
| 8 | Ni `src/`, `scripts/`, `knowledge/`, `docs/adr/`, `mql5/`, la hoja de ruta ni la Next Action | Hecho | `git diff --numstat main...HEAD` sobre esas rutas y `docs/plan`: nada; en `PROJECT_STATE.md` solo cambian Current Branch, Current Feature, Completed Features, Change Log (apertura) y el recuento de tests |
| 9 | Los pendientes de G.1 y G.4 no se recogen | Hecho | ningún cambio los toca |
| 10 | La LECTURA | Hecho, con dos desviaciones | desviaciones 3 y 4; ninguna fila ajena de HOLDOUT impresa |
| 11 | D1: el hook no cambia | Hecho | como el 4 |
| 12 | D2: los dos títulos en fase-cero, retomar-rama y revisor; el fragmento nuevo; dos casos de regresión | Hecho | F1 |
| 13 | D3: la 0.0 como primer punto del paso 3; el auditor la nombra primero | Hecho | F1 |
| 14 | D4 a) el PASO 1, la frase del «único commit» y las cuentas | Hecho, con matiz | F2; «uno o más commits» y «o la orden amplía el contrato» (decisión 1 de la sesión, por los precedentes medidos); tras el revisor, el PASO 1 adelantado de F40h (a3), la puerta de cerrar-rama solo si hubo PASO 1 (b2) y la cuenta de RITUAL con las palabras de cerrar-rama (b7) |
| 15 | D4 b) el registro: filas de HOLDOUT por fecha y decisiones de la orden | Hecho | F2 |
| 16 | D4 c) el mensaje final: ramas, tamaño de PS y viñetas de DEUDA | Hecho | F2 (Artefacto de cerrar-rama y una frase en RITUAL) |
| 17 | D4 d) Herramientas y Artefacto de cerrar-rama nombran la hoja (y Artefacto, DEUDA) | Hecho | F2 |
| 18 | D4 e) si la rama cambia RITUAL o cerrar-rama, se leen los de la rama | Hecho | F2 |
| 19 | D5: entregar-rama y revisor, solo la fila propia de HOLDOUT, con el comando `-U0` entero para un subagente; negativas, `state check` y `date` en entregar-rama; copias sueltas en el diff en el revisor | Hecho | F2 |
| 20 | D6: la viñeta de CLAUDE.md, medida, sin «dos ejecutables» | Hecho | F1; corregida antes del commit por la medida de `uv run ruff`, y otra vez en el commit de la entrega por a1 y a2 del revisor, con tres medidas nuevas |
| 21 | D7: REESCRITA en el README | Hecho, con matiz | «otro encabezado», no «el tercero» (decisión 3 de la sesión) |
| 22 | D8: el orden lo da la hoja, sin letras | Hecho | F1 |
| 23 | D9: sale DEUDA:108 a HISTORIA en el commit de D5; «Restos…» y A-56 no se tocan; ninguna línea nueva | Hecho | F2; ninguna deuda nueva descubierta que la rama no pague (lo que queda va a «Para la orden de cierre») |
| 24 | FASE 0: un commit con su `make check`; 0.0 a 0.4; título de D2 | Hecho, con una desviación | 8a052a44; el auditor se lanzó tarde (desviación 1) |
| 25 | F1: un commit; el fragmento, rojo antes | Hecho | e9b481d3; «Los tests nuevos» |
| 26 | F2: un commit; la tabla tras él, y que los tres textos digan lo mismo | Hecho tras el revisor | 3c46b15d; la tabla, arriba, marcaba «sí» en todo y no era cierto (b1, b2 y b7): se arregló en el commit de la entrega y la tabla lo dice fila por fila |
| 27 | Cada commit: estadiar, `state check` si hay tests, `make check`, leer, commit; las horas con `date` | Hecho | F1 (2424→2426); las horas del informe salen de `date` |
| 28 | ENTREGA: push como `fix/cierre-escrito` y CI de Linux del último commit | Hecho en parte | la de 3c46b15d, en «La CI de Linux»; la del último commit (el de la entrega) no puede ir dentro de él: va en el mensaje final a Aleks |
| 29 | ENTREGA: el revisor, con la LECTURA y el alcance, el comando `-U0` entero; segunda pasada si se arregla algo | Hecho | «Informe del revisor», las dos pasadas |
| 30 | El informe, con todas sus secciones | Hecho | este informe |
| 31 | La frase final; no cerrar ni crear el tag | Hecho | «Estado»; `git tag -l "stable/F40k*"`, vacío |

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

Tras el revisor (a1 y a2), antes de las 15:23 (la lectura de `date` que vino justo después; no se
tomó la hora de cada una), tres más por la misma vía:

| Comando | Salida | Lo que dice |
|---|---|---|
| `git check-attr diff -- CLAUDE.md` | 2 | «ejecutar `git check-attr`: `git check-attr`: subcomando fuera de la lista cerrada; puede ejecutar codigo (`bisect run`, `submodule foreach`...)» |
| `git status --short && git check-attr diff -- CLAUDE.md` | 2 | lo mismo |
| `uv run botsito state check && git add PROJECT_STATE.md && make check > make-check.log 2>&1` | 2 | «ejecutar `make check`: antes, en el mismo comando, va `uv run botsito state check`» |

## Desviaciones

1. **El auditor, después de medir.** La skill `fase-cero` lo pone antes del inventario (paso 2), y el
   encargo también (0.4: «sigue el orden de la skill»). Se lanzó a las 12:58, con buena parte de la
   0.0 y del 0.2 ya medidos pero sin nada escrito en el informe. No hubo un porqué: fue un error de
   orden de la sesión, no una decisión, y se vio al lanzarlo (hallazgo b5 del revisor). Lo medido se
   contrastó después con lo suyo (0.4): coincidió en todo menos en lo que el auditor añadió, que
   entra arriba.
2. **El contrato, ampliado en el commit de la fase 0** con `docs/runbooks/CONTRATO-DE-RAMA.md`
   (decisión 2 de la sesión), y no «en un commit propio», como pide el encargo (CONTRATO, última
   viñeta). Se juntó porque la decisión salió de la fase 0 y el informe que la explica iba en ese
   commit; no hay otra razón, y separarlo ahora exigiría reescribir la historia de la rama, que no
   se hace (hallazgo b6 del revisor). En el mismo commit, el comentario del `riesgo` decía «tres
   skills» cuando el contrato nombra cuatro; ahora dice cuatro y nombra CONTRATO-DE-RAMA.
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
5. **Lectura de más del revisor en `.claude/hooks/guardia.py`**, declarada por él: un Read de 4265 a
   4276 cubrió la línea `def` y dos de docstring de `_exigir_lo_de_a_la_vez` (4274-4276), fuera de
   lo que deja D6. No las cita. Sus negativas, ninguna rodeada: un `for` (`NOMBRES_DE_ENTORNO`),
   `git check-attr` (que usó como evidencia de a2), `git reflog` (negado por `solo_lectura.py`) y un
   `git grep` de «Technical Debt» sobre todo `HEAD` (negado por el clasificador, repetido sobre los
   ficheros del contrato).

Guiones que escribieron en el repo: uno, `insertar_fila.py` (la fila del día), ensayado antes en un
clon de `git worktree add --detach` (Exposiciones, arriba). Los demás guiones de la carpeta de
trabajo solo leen: `bloques_ritual.py` (F2) y los JSON de la guardia, que no se ejecutan.

## Lo que no se pudo medir o decidir

- **Por qué la guardia trata `date` como una ejecución y `uv run ruff` no.** La causa está fuera de lo
  que D6 deja leer de `guardia.py`; se mide el efecto, y la viñeta dice solo el efecto.
- **`export` con un nombre fuera de `NOMBRES_DE_ENTORNO`**: no se midió (solo `export PYTHONUTF8=1`).
  La viñeta dice lo que lee `_es_preparacion` (`NOMBRE=valor` literal), sin afirmar que pase con
  cualquier nombre.
- **Que el hook avise de una PARADA real con otro título** («avisa de más, nunca de menos», QUÉ NO
  CAMBIA): con el hook de hoy no se puede; lo cubre la regla de la skill (una fase 0 que para usa
  «Lo que necesito que decidas»), no la máquina (0.4, punto 2).
- **La CI de `fix/` en toda rama**: no la decide esta rama (lo dice el encargo).

## Para Aleks

- **La hora del encargo.** Dice «13:45 de Lima», y a las 12:46 (`date`) la sesión ya lo tenía y
  comprobaba la base; a las 12:59 el auditor lo leyó copiado en la rama (`date`), y el commit de
  apertura, ecc7c853, es de las 13:14:00 (`git log --date=iso`). Es el patrón P9 de T8, el que D5
  escribe en entregar-rama. (La primera redacción decía que a las 12:46 la rama ya estaba abierta,
  y no lo estaba: `git branch --list` solo daba `main`; lo vio el revisor, a4.) Y la fila de
  HOLDOUT de la rama, escrita en la apertura, dice «abierta a las 12:46 (`date`)»: es la hora a la
  que la sesión empezó a abrirla (la comprobación de la base), no la del commit de apertura. La
  fila no se edita, porque las filas se completan sin editarlas (lo hizo F40f, 96c6203c), y el
  desfase se declara aquí (c2 de la segunda pasada).
- **La 15 de la 0.0**: G.10 ya existe (HECHA en F40j); la entrada de esta rama se propone como G.11
  (abajo).
- **La viñeta de D6 se corrigió por una medida que salió sola**: `git add … && uv run ruff check …`
  pasó la guardia. La regla no es «dos ejecutables» ni «`git add` delante de `uv run`»: es qué
  cuenta como ejecución para la guardia, y la viñeta lo dice con lo medido.
- **El pytest suelto del test del hook, ya cambiado, lo dejó la guardia** (0.0, 16): el riesgo que
  vio el auditor no se dio.
- **Medir la guardia por stdin funcionó**: `PYTHONUTF8=1 python .claude/hooks/guardia.py < <json>`,
  sin ejecutar el comando medido. T8 (c.2) lo daba por negado a la sesión; aquí no lo estuvo.

## Para la orden de cierre

1. **Este cierre, con la regla nueva (D4e aplicado a sí mismo).** La rama cambia RITUAL y
   `cerrar-rama`: la sesión que cierre lee los de la rama, con `trabajo/cierre-escrito` puesta, antes
   del `git checkout main`. El `chore(cierre)` admite: `git rm contrato.yaml`; HISTORIA (el registro
   del cierre); ERRORES-RECURRENTES (la fila de la rama); `PROJECT_STATE.md` si la orden cambia la
   Next Action; `docs/plan/HOJA-DE-RUTA.md` (la entrada de esta rama, punto 3); y
   `docs/state/DEUDA.md` si la orden saca o mete alguna deuda (punto 2).
2. **La deuda «Restos de la mudanza de la deuda…» (`docs/state/DEUDA.md:107`)**, que la rama no
   toca (D9). Sus cuatro partes:
   - «Herramientas y Artefacto de la skill cerrar-rama no nombran la hoja de ruta»: PAGADA en F2
     (D4d, 3c46b15d).
   - «docs/state/README.md no recoge el encabezado «Technical Debt REESCRITA» que HISTORIA ya usa»:
     PAGADA en F1 (D7, e9b481d3).
   - «el agente auditor-encargo toma el orden de «la entrada F de la Next Action»»: PAGADA en F1
     (D8, e9b481d3).
   - «siguen las remisiones viejas a «PROJECT_STATE.md, Technical Debt» que el informe lista»: NO
     pagada; están fuera del contrato de esta rama (DEUDA-A-SU-FICHERO.md, «Las menciones que no se
     persiguen»).
   Qué se hace con la línea lo dice la orden: con la regla de D7, solo una orden de cierre que la
   nombre la puede reescribir (bajo REESCRITA) para que diga solo lo que queda.
3. **La entrada propuesta para el «Carril: guardias y deuda» de la hoja**, tras G.10:

   ```
   ### G.11 · El cierre escrito
   - **Refs:** —
   - **Qué es:** lo que los cierres de F40f a F40j hacían sin que estuviera escrito, y la fase 0 que no para: fase-cero da título a la fase 0 que no para y escribe la 0.0; RITUAL y cerrar-rama escriben el PASO 1 de la orden de cierre, el registro y el mensaje final; entregar-rama y el revisor miran de HOLDOUT-EXPOSICIONES solo la fila propia (git diff -U0); CLAUDE.md dice qué puede ir delante de una ejecución; el README de docs/state recoge REESCRITA (encargo de trabajo/cierre-escrito, D1 a D9).
   - **Depende de:** nada.
   - **Quién:** la sesión, con el encargo del consultor.
   - **Hecho cuando:** RITUAL, cerrar-rama y entregar-rama dicen lo mismo del PASO 1, las cuentas y el mensaje final; una fase 0 que no para no dispara el hook; la deuda de las filas de HOLDOUT sale de DEUDA.md.
   - **Estado:** HECHA (`trabajo/cierre-escrito`, `stable/F40k-cierre-escrito`; CIERRE-ESCRITO.md).
   ```
4. **Lo que queda de T8 sin hacer** (`T8-LECCIONES-CIERRES.md`, apartados b y d; ninguno lo pide
   este encargo):
   - H8: **la CI de `fix/` en toda rama**, toque o no la plataforma. Las cinco últimas la hicieron;
     RITUAL y entregar-rama la piden solo si la rama toca la plataforma. Es decisión del consultor, y
     esta rama no la toca.
   - H3: el uso del plan de Aleks en el registro del cierre.
   - E3: el `PICO DE MEMORIA`, que `cerrar-rama` (paso 6) pide leer en el log del commit de estado y
     RITUAL no nombra.
   - E1: «Una línea `!` por paso» (RITUAL, «Los pasos, con sus puertas») es de cuando el cierre lo
     ejecutaba Aleks; hoy lo ejecuta Claude Code con `/cerrar-rama`.
   - E6 y P6: el revisor, con el informe terminado y la CI acabada: escrito en entregar-rama, sin
     ninguna comprobación.
   - P5, en parte: D5 hace que el revisor busque en el diff los ensayos sobre copias sueltas; la
     lista de TODOS los guiones que escribieron en el repo, con su clon, no la pide ninguna skill
     (este informe la trae, arriba).
   - Del boceto de entregar y auditor: que el auditor contraste con la guardia los comandos que el
     encargo manda ejecutar; y que una negativa resuelta de otra forma que la que propone la
     guardia sea PARADA.
   - Del boceto de fase-cero y revisor: el punto de «fronteras y cifras» del revisor.
   - P10: las citas de línea desplazadas; nada mecánico las mira.
5. **Dos encabezados de deuda que el README o RITUAL no nombran**: `# Technical Debt RESPONDIDA`
   (HISTORIA:4980, `trabajo/respuestas-ftmo`, 2026-10-05), que el README no recoge; y REESCRITA,
   que el README recoge desde F1 pero el punto 5 de RITUAL no nombra (no se contradicen: REESCRITA
   no saca la línea).
6. **Medidas para el mensaje final**: `PROJECT_STATE.md` pesa 10.275 bytes en la rama (`wc -c`;
   10.091 en `main`); `docs/state/DEUDA.md` tiene 85 viñetas (`grep -c '^- '`; 86 en `main`).
7. **Sin PASO 1, nadie copia la orden** (hallazgo b2 del revisor): RITUAL, cerrar-rama y
   entregar-rama solo la hacen copiar al PASO 1, y la lista de lo que admite el `chore(cierre)` no
   lleva el encargo ni el informe. La rama no lo decide (D4a dice que la orden «puede traer» un
   PASO 1): o la orden lo trae siempre, o el `chore(cierre)` admite copiarla. Las cinco últimas
   órdenes trajeron PASO 1.

## La CI de Linux

Push de 3c46b15d (F2) como `fix/cierre-escrito` el 2026-12-09 a las 14:54 de Lima (`date`): run
48391363066, medido con `gh run view 48391363066 --json headSha,conclusion,status,headBranch,event`
(`headSha` 3c46b15d3a72039abda994babd5497d2477f1d81, `headBranch` fix/cierre-escrito, `status`
completed, `conclusion` failure) y `--log-failed`: ruff en verde («All checks passed!») y en pytest
`1 failed, 4150 passed, 103 skipped in 408.75s`. El único que falla es el aceptado,
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («PROJECT_STATE declara la rama
'trabajo/cierre-escrito'; la rama actual es 'fix/cierre-escrito'»). Son 4.254 tests, los mismos que
en Windows (4248 passed y 6 xfailed).

El último commit de la entrega, el que lleva este informe, se empuja igual y su run se da en el
mensaje final a Aleks: no puede ir dentro del commit que mide.

El de la entrega, escrito en el PASO 1 de la orden de cierre (punto 3a): push de 987811bd a
`fix/cierre-escrito` a las 16:00 de Lima (`date`), run 48404217984. Comprobado con gh después de
recibir la orden (16:47, `date`): `gh run view 48404217984 --json headSha,conclusion,status,headBranch,event`
da `headSha` 987811bda272449fd0cc4f23f64f23f3ccb03084, `headBranch` fix/cierre-escrito, `status`
completed y `conclusion` failure; y `--log-failed`, `1 failed, 4150 passed, 103 skipped in
249.49s`, con un solo FAILED, el aceptado, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`
(«PROJECT_STATE declara la rama 'trabajo/cierre-escrito'; la rama actual es
'fix/cierre-escrito'»).

## Lo hecho con los hallazgos del revisor

La primera pasada fue sobre 3c46b15d, con la CI ya terminada y el informe del árbol de trabajo
(con «## Estado» todavía en «EN CURSO», b4). Todo lo arreglado va en el commit de la entrega, y la
segunda pasada mira ese diff (`git diff HEAD`).

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| a1 · el título de la viñeta, «y detras, solo filtros» | importa | «y detras, en su misma tuberia, solo filtros»; y una frase nueva, medida, sobre lo que puede ir detrás fuera de la tubería (lo que no ejecuta sí; otra ejecución no) |
| a2 · la lista de ejecuciones, presentada como cerrada | importa | «entre otras» y «la lista no es cerrada», con el `for` y `git check-attr` (medido por stdin, dos veces); sale «varias lecturas de git encadenadas pasan» y queda lo medido: `git status`, `git log` y `wc -c` |
| a3 · fc15008c, PASO 1 «de la orden» | importa | RITUAL y cerrar-rama dicen que fue un PASO 1 adelantado, pedido por un añadido del consultor antes de la orden; la tabla de F2 lo dice también |
| a4 · «a las 12:46 la rama ya estaba abierta» | menor | «Para Aleks» lo dice con lo medido: 12:46 (base), 12:59 (auditor), 13:14:00 (apertura) |
| b1 · entregar-rama mandaba lo preparado «al PASO 1 o al `chore(cierre)`» | bloquea | vuelve a decir lo de `main`, «van al `chore(cierre)`»; la tabla de coherencia y su punto sobre `CLAUDE.md` y el README, corregidos |
| b2 · la puerta de cerrar-rama pedía siempre la orden copiada | importa | «si la orden trajo PASO 1»; quién la copia sin PASO 1 va a «Para la orden de cierre», 7 |
| b3 · retomar-rama quitaba la regla general y añadía la del hook | importa | vuelve la frase de `main` y sale la regla del hook; quedan los dos títulos y cuál es cuál, que es lo que pide D2 |
| b4 · el informe no estaba terminado; filas 28, 29 y 31 | importa | las filas 28 y 31 dicen lo que hay; «Estado» se escribe tras la segunda pasada, antes del commit |
| b5 · el auditor tarde, sin porqué | menor | desviación 1: fue un error de orden, no una decisión |
| b6 · CONTRATO-DE-RAMA no en un commit propio | menor | desviación 2 y fila 3, con el porqué |
| b7 · las cuentas, con palabras distintas | menor | la puerta de RITUAL cuenta como las Entradas de cerrar-rama |
| «Lo que no pude comprobar»: HOLDOUT en los PASO 1 de F40g y F40j | — | medido con `git show --stat`: una línea en cada uno; la tabla de F2 y RITUAL lo dicen |
| «Lo que no pude comprobar»: `insertar_fila.py` | — | toma por argumento la ruta del fichero que escribe (`destino = Path(sys.argv[1])`, su línea 9), y no la cambia ningún `sed`; su ensayo en el clon está en «Exposiciones» |

La segunda pasada (sobre `git diff HEAD`, con los arreglos de arriba) dio dos hallazgos nuevos, que
se arreglaron también en el commit de la entrega:

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| c1 · RITUAL daba F40f, F40g y F40j como ejemplos de «si ese día la rama no tiene fila, el PASO 1 la lleva», y en los tres la rama ya la tenía | importa | RITUAL y cerrar-rama dicen las dos cosas: la fila de G2 si falta, y la propia de una exposición nueva aunque ya haya otra ese día (F40f, F40g, F40j). La tabla de precedentes de F2 dice el porqué de cada fila, medido en los mensajes de los commits, y la de coherencia lo corrige. El error venía ya de F2 (el «(F40f)» de 3c46b15d), no solo del arreglo de a3 |
| c2 · la fila de HOLDOUT de la rama dice «abierta a las 12:46», y «Para Aleks» dice ahora que a esa hora no estaba abierta | menor | declarado en «Para Aleks»; la fila no se edita |

El arreglo de c1 toca otra vez RITUAL y cerrar-rama, y c1 nació de un arreglo: hubo una tercera
pasada, corta, solo sobre esas líneas (abajo). Dio 0 bloquea, 0 importa y 2 menores, arreglados
también en el commit de la entrega, sin otra pasada:

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| d1 · el ejemplo de F40f en RITUAL citaba la fila que completa otra, no la de la exposición nueva | menor | RITUAL: «F40f declaró la exposición del auditor independiente del consultor» (la fila (b) del mensaje de 96c6203c, leído con `git show -s`); la tabla de precedentes nombra las dos filas |
| d2 · una frase sin verbo tras la tabla de precedentes | menor | «El mensaje de fc15008c también se leyó con `git show -s`.» |

## Informe del revisor (subagente `revisor`, 2026-12-09), primera pasada, tal cual

## Informe del revisor · trabajo/cierre-escrito · 2026-12-09

Revisado: los commits ecc7c853, 8a052a44, e9b481d3 y 3c46b15d sobre `main` 31f6b740 (merge-base comprobado), más el informe `docs/validation/CIERRE-ESCRITO.md` tal como está en el árbol de trabajo (sin commitear). `git status --short` solo muestra ` M docs/validation/CIERRE-ESCRITO.md`.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 3 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | El título de la viñeta nueva de CLAUDE.md dice de la guardia algo que la medida del propio informe contradice. El título dice «y detras, solo filtros», sin más. Pero la medida muestra que, detrás de una ejecución y con `&&`, pasa algo que no es un filtro. El cuerpo de la viñeta sí precisa «en la misma tuberia», así que lo que sobra es el título. | `CLAUDE.md:266`: «**Delante de una ejecucion, en el mismo comando, solo va preparacion; y detras, solo filtros.**». Frente a eso, `CIERRE-ESCRITO.md:506`: `uv run botsito state check && git add PROJECT_STATE.md` sale con 0, «lo de detrás no lo mira `_exigir_lo_de_antes`». |
| a2 | importa | La viñeta presenta como definición una lista de lo que cuenta como ejecución que no es cerrada. Dice «Una ejecucion, para la guardia, es un guion, … `find -exec` o un alias de git (su cabecera), y tambien `date`». Pero la guardia trata como ejecución más cosas: un bucle `for` (negativa 3 del propio informe) y un subcomando de git fuera de su lista, aunque solo lea. Por eso tampoco se sostiene en general «varias lecturas de git encadenadas pasan, porque no ejecutan nada»: está medido solo con `status` y `log`. La decisión 7 de la sesión dice que la viñeta «no presenta como cerrada la lista», pero el texto la presenta así. | `CLAUDE.md:267-269` y `:275-276`. En la cabecera, `guardia.py:43-45`, la lista va entre guiones, como ejemplos. Negativa 3 del informe, `CIERRE-ESCRITO.md:482-484`: «ejecutar `for t`». Medido hoy: `git check-attr diff -- …` lo negó la guardia con «ejecutar `git check-attr`: `git check-attr`: subcomando fuera de la lista cerrada; puede ejecutar codigo». |
| a3 | importa | RITUAL da fc15008c como uno de los dos commits del PASO 1 «de la orden» de F40h, y define el PASO 1 como los commits «que copian la orden TAL CUAL». Su propio mensaje dice que es anterior a la orden y que copió un añadido. Lo que el precedente enseña (un PASO 1 adelantado en un añadido, antes de la orden) no está escrito. | `docs/runbooks/RITUAL.md:94-99`. `git show -s fc15008c`: «Anadido del consultor del 2026-12-08 (03:55 de Lima)… La rama no se cierra: espera la orden de cierre». `git show -s a4cf7d1d`: «Orden de cierre del consultor del 2026-12-08 (11:00 de Lima), aprobada sobre fc15008c». `docs/encargos/trabajo-grabador-sin-bucle.md:162`: «el PASO 1 del cierre, adelantado… la orden de cierre completa llega después». |
| a4 | menor | «Para Aleks» dice «a las 12:46 la rama ya estaba abierta con el encargo copiado». Su evidencia es el `date` de las 12:46, que es el de la comprobación de la base, y en esa comprobación `git status --short` salió vacío y `git branch --list` solo daba `main`. La conclusión (que la hora del encargo, 13:45, es errónea) se sostiene igual con el `date` de las 12:59 y con el commit de apertura. | `CIERRE-ESCRITO.md:550-551` frente a `:17-27` y a la negativa 1 (`:477-479`). `git log --format='%h %ad' --date=iso main..HEAD`: ecc7c853 a las 13:14:00 -0500. |

Comprobado sin hallazgos:
- **El contrato.** `uv run python scripts/contrato_rama.py` sale así: «CONTRATO: 19 ficheros dentro del contrato de trabajo/cierre-escrito (riesgo medio, artefacto docs/validation/CIERRE-ESCRITO.md, tramo 'Carril: guardias y deuda', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-09 para trabajo/cierre-escrito, estadiada».
- **Las comprobaciones del contrato.**
  - `uv run botsito state check`: OK.
  - La línea de pytest del contrato (con `-p no:cacheprovider`, sin `-q`): `113 passed in 9.07s`.
  - `make check` no lo ejecuté. Su evidencia es `make-check.log` (14:53): «4248 passed, 6 xfailed», «SELLO: make check en verde sobre el arbol 17e5831076dfdfe2492d7a273b8adf6feea017c6» y «PICO DE MEMORIA … 583 MiB». Ese árbol es `3c46b15d^{tree}`, comprobado con `git rev-parse`.
- **Los trailers `Fuente:`.** Ningún commit toca `knowledge/spec/` ni `knowledge/cases/`.
- **El holdout.** Ninguna ruta de `knowledge/`, `data/manifests/`, `docs/adr/`, `src/`, `scripts/`, `mql5/`, `tools/`, `.claude/hooks/` ni `.claude/settings.json` en `git diff --name-status main...HEAD`. HOLDOUT-EXPOSICIONES: una sola línea añadida (`@@ -295,0 +296 @@`), con fecha 2026-12-09, que nombra la rama; la vi solo con el comando `-U0`.
- **Los regímenes de cambio.**
  - `docs/state/DEUDA.md` pierde una línea, la :108 de `main`. Sale literal a HISTORIA bajo «# Technical Debt PAGADA · sale de docs/state/DEUDA.md en trabajo/cierre-escrito (2026-12-09)», con su condición (a) y su evidencia.
  - `docs/state/HISTORIA.md`: solo añadidos.
  - `PROJECT_STATE.md`: solo el presente (Current Branch, Current Feature, recuento de 2424 a 2426, Archivo 105).
- **Ambigüedades, ADR, informes cerrados y citas de la spec.** Ninguna ambigüedad, ningún ADR, ningún informe cerrado ni ninguna `cita` de la spec cambian.
- **Copias sueltas.** Ni el diff ni el árbol tienen copias ni guiones añadidos. El único guion que escribió en el repo, `insertar_fila.py`, está declarado con su clon de `git worktree add` (`CIERRE-ESCRITO.md:227-237` y `:532-534`).
- **Citas del informe comprobadas contra su fuente, y ciertas:**
  - `estado_sesion.py:29` y `:106-123`;
  - `main:.claude/agents/auditor-encargo.md:57`;
  - `main:docs/state/DEUDA.md:107-109` (109 líneas);
  - `main:docs/runbooks/RITUAL.md:146`;
  - `main:.claude/skills/fase-cero/SKILL.md:101`, `:109-110` y `:113-115`;
  - `main:tests/unit/test_estado_sesion.py:98`, `:110-118` y `:128-131`;
  - `docs/plan/HOJA-DE-RUTA.md:934` y `:940` (G.10 HECHA);
  - `docs/state/HISTORIA.md:26385`;
  - `ERRORES-RECURRENTES.md:141` (la decisión del 2026-11-29 en la fila de `trabajo/video-enero-2024`);
  - `DEUDA-A-SU-FICHERO.md:460-469` (el precedente de D4e);
  - las cifras de la base: `wc -c` 10091 y 86 viñetas en `main`; 10275 y 85 en la rama;
  - los 7 commits de F40j con `^1..^2`;
  - las dos greps de 0.0 (6 y 9) vacías en `main`.

### Eje (b) · Encargo
Resumen: 1 bloquea, 3 importa, 3 menor. Requisitos: 36 hechos, 3 hechos de otra forma (declarados), 5 parciales, 0 no hechos.

El alcance que pidió el encargo:
1. **Tests y hooks: sin hallazgos.** En `git diff --numstat main...HEAD -- tests` solo hay líneas añadidas (17 y 3), ninguna quitada. `.claude/hooks` y `.claude/settings.json` no cambian.
2. **Inventario 0.2: sin hallazgos.** Lo rehíce con `git grep` sobre `main` y no falta ninguna mención viva. Cada «se cambia» cambió.
3. **Coherencia entre RITUAL, cerrar-rama y entregar-rama: NO se cumple.** Ver b1 y b2, más la menor b7.
4. **La viñeta de CLAUDE.md:** ver a1 y a2.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama` y copiar el encargo | Hecho | ecc7c853; `docs/encargos/trabajo-cierre-escrito.md` |
| 2 | BASE comprobada antes del primer commit | Hecho | `CIERRE-ESCRITO.md:17-29`; lo rehíce: `main` y `origin/main` en 31f6b740, 10091 B, 86 viñetas |
| 3 | El contrato; otro runbook, «en un commit propio» | Hecho de otra forma | `contrato.yaml:15` (CONTRATO-DE-RAMA.md), metido en el commit de la fase 0 8a052a44 (b6) |
| 4 | Ningún hook, ni la guardia, ni `settings.json` | Hecho | numstat vacío |
| 5 | Ningún test borrado ni relajado; solo ganan casos | Hecho | numstat 17/0 y 3/0; diff de `tests/` |
| 6 | Ningún bloque de código de RITUAL | Hecho | los trozos del diff de RITUAL son prosa; `test_push_atomico` y `test_hooks_utf8` en verde |
| 7 | No se toca cuándo se pide la CI de `fix/` | Hecho | 0 líneas cambiadas con «plataforma» |
| 8 | Ni src, scripts, knowledge, adr, mql5, hoja ni Next Action | Hecho | `--name-status` |
| 9 | G.1 y G.4 no se recogen | Hecho | diff de cerrar-rama |
| 10 | La LECTURA | Hecho de otra forma | desviaciones 3 y 4 declaradas (`CIERRE-ESCRITO.md:521-530`) |
| 11 | D1 | Hecho | hook sin cambios |
| 12 | D2 en fase-cero (título exacto, «parada» en minúsculas, el porqué, todas las menciones) | Hecho | diff de fase-cero, pasos 6 y 8, «Cuando llega», Artefacto y Verificación |
| 13 | D2 en revisor.md y retomar-rama | Hecho | ver b3 por lo añadido en retomar-rama |
| 14 | D2 en test_revisor: se queda el fragmento viejo, entra el nuevo | Hecho | `tests/unit/test_revisor.py:88-92`; el fragmento no está en `main:revisor.md` (grep -c = 0), así que se ve en rojo |
| 15 | D2: dos casos de regresión | Hecho | `tests/unit/test_estado_sesion.py:128-142` |
| 16 | D3 en fase-cero | Hecho | paso 3, primer punto, sin renumerar |
| 17 | D3: el auditor la nombra primero | Hecho | `auditor-encargo.md:32-37` |
| 18 | D4a: el PASO 1, el «único commit» y las cuentas | Hecho | RITUAL:92-109, :170-175, :254-257; cerrar-rama:38, :66-75, :148-150 (ver b2 y a3) |
| 19 | D4b | Hecho | RITUAL:189-191; cerrar-rama:86-90 |
| 20 | D4c | Hecho | RITUAL, párrafo del mensaje final; cerrar-rama:137-141 |
| 21 | D4d | Hecho | cerrar-rama:61 y :136 |
| 22 | D4e | Hecho | RITUAL:111-115; cerrar-rama:24-26 |
| 23 | D5: solo la fila propia, con `-U0`; el comando entero a un subagente | Hecho | entregar-rama, Límites; `revisor.md:67-72` |
| 24 | D5: negativas, `state check` y `date` en entregar-rama | Hecho | entregar-rama:28-29, :75-77, :90-91 |
| 25 | D5: las copias sueltas, también en el diff | Hecho | `revisor.md:101-106` |
| 26 | D6: viñeta medida, sin «dos ejecutables» | Parcial | a1 y a2 |
| 27 | D7 | Hecho | `docs/state/README.md:126-133` («otro encabezado», declarado) |
| 28 | D8 | Hecho | `auditor-encargo.md:62-64`, sin letras |
| 29 | D9: sale :108 en el commit de D5 | Hecho | 3c46b15d (DEUDA e HISTORIA) |
| 30 | D9: «Restos…» y A-56 intactas; lo pagado en «Para la orden de cierre» | Hecho | diff de DEUDA; `CIERRE-ESCRITO.md:571-583` |
| 31 | D9: ninguna línea nueva salvo deuda descubierta | Hecho | `CIERRE-ESCRITO.md:465` |
| 32 | FASE 0: un commit; el título de D2 | Hecho | 8a052a44; `grep -n "^#"`: ninguna cabecera con PARADA |
| 33-36 | 0.0, 0.1, 0.2 y 0.3 | Hecho | secciones del informe; citas comprobadas en el eje (a) |
| 37 | 0.4: el auditor en el orden de la skill | Hecho de otra forma | desviación 1 (b5) |
| 38 | F1: un commit; el fragmento en rojo antes | Hecho | e9b481d3; `CIERRE-ESCRITO.md:274-279` |
| 39 | F2: un commit, y la tabla «tienen que decir lo mismo» | Parcial | b1 y b2 |
| 40 | Orden de cada commit; horas con `date` | Hecho | según el informe (ver «Lo que no pude comprobar») |
| 41 | ENTREGA: push a `fix/` y CI del ÚLTIMO commit | Parcial | run 48391363066 sobre 3c46b15d (ver b4); el del commit de entrega, pendiente |
| 42 | Revisor con la LECTURA, el alcance y `-U0` | Hecho | esta pasada |
| 43 | Informe con todas sus secciones | Parcial | faltan el revisor y el Estado (b4) |
| 44 | Frase final; no cerrar ni crear el tag | Parcial | el tag no existe (`git tag -l "stable/F40k*"` y `ls-remote --tags`, vacíos); la frase falta (b4) |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | bloquea | entregar-rama y RITUAL no dicen lo mismo sobre el PASO 1. entregar-rama, paso 4, manda las líneas de la Next Action y las entradas de la hoja que prepara la entrega «al PASO 1 de la orden, si lo trae, … o al `chore(cierre)`». RITUAL (puntos 3 y 4), cerrar-rama (paso 3) y el README de `docs/state` dicen que TODO cambio de la Next Action que mande la orden va en el commit que saca el contrato, y la hoja «junto a la Next Action». El encargo pedía que los tres textos dijeran lo mismo del PASO 1, y la tabla del informe marca «sí». Además el cambio no lo pide el encargo: en `main` decía «van al `chore(cierre)`», y ninguna decisión de la sesión lo justifica. | `.claude/skills/entregar-rama/SKILL.md:77-82`. `docs/runbooks/RITUAL.md:197` («**TODO cambio de la Next Action que mande la orden de cierre se hace aquí, en este commit**») y `:206`. `.claude/skills/cerrar-rama/SKILL.md:94-99`. `docs/state/README.md:55-60` («Va en el commit que saca el contrato… ese commit lleva TODO cambio de la Next Action»). `CIERRE-ESCRITO.md:407`, que marca «sí». Encargo, línea 84: «tienen que decir lo mismo». |
| b2 | importa | La puerta de entrada de cerrar-rama pide siempre «la orden de cierre copiada tal cual al final del encargo y en el informe (por el PASO 1, si lo hubo)». En RITUAL el PASO 1 es opcional («Puede traer»), y RITUAL no tiene esa puerta. Si la orden no trae PASO 1, nadie dice quién copia la orden ni en qué commit: la lista de lo que admite el `chore(cierre)` no incluye ni el encargo ni el informe. | `.claude/skills/cerrar-rama/SKILL.md:73-75`. `docs/runbooks/RITUAL.md:94-95` y `:177-220`. Encargo D4a: el PASO 1 es el commit «que copia la orden». |
| b3 | importa | retomar-rama va más allá de D2 y no lo justifica. Quita la regla general de `main` («Una PARADA (o un «Lo que necesito que decidas») posterior a la ultima respuesta significa que se espera»). En su lugar deja la espera solo para el título de la fase 0, y añade una regla que nadie pidió: si el hook dice ESPERANDO y no hay una «PARADA real», «no se espera», sin decir qué la hace real. El informe lo menciona, pero no figura entre las decisiones de la sesión ni dice por qué. | `git diff main...HEAD -- .claude/skills/retomar-rama/SKILL.md`: en `main` era `:24-26`, en la rama `:23-30`. `CIERRE-ESCRITO.md:300-301`; decisiones 0 a 8 en `:246-270`. Encargo, QUÉ NO CAMBIA: «avisa de más, nunca de menos, y eso se conserva». |
| b4 | importa | El informe que se me pasa como terminado no lo está, y la tabla del encargo da por hechas cosas que aún no están. `## Estado` dice «EN CURSO.», y entregar-rama, paso 4, pide `## Estado` sin «EN CURSO» antes del revisor (paso 8: «con el informe ya terminado»). Las filas 28, 29 y 31 dicen «Hecho» con evidencias que no existen: la sección «Informe del revisor», el Estado y la frase final no están, y el run es de 3c46b15d, no del último commit. | `CIERRE-ESCRITO.md:636-638` y `:470-473`. `grep -n "^#"` del informe: no hay ninguna cabecera del revisor. `.claude/skills/entregar-rama/SKILL.md:73-75`, `:105-106` y `:113`. |
| b5 | menor | El auditor se lanzó después de medir buena parte de la 0.0 y del 0.2. El encargo dice «sigue el orden de la skill». La desviación está declarada, pero no dice por qué. | Encargo, línea 80. `CIERRE-ESCRITO.md:514-517`. |
| b6 | menor | CONTRATO-DE-RAMA entró en el contrato dentro del commit de la fase 0, junto con el informe, y no «en un commit propio» como pide el encargo. Está declarado, sin el porqué de no separarlo. | Encargo, línea 18. `git show --stat 8a052a44`: `contrato.yaml` e informe. `CIERRE-ESCRITO.md:252-256` y `:518-520`. |
| b7 | menor | Las cuentas no se dicen con las mismas palabras. La puerta de RITUAL cuenta «los de la rama hasta la entrega, los del PASO 1…»; las Entradas de cerrar-rama cuentan `git log main..<rama>` «ANTES de empezar el recorrido». Un commit posterior a la entrega que no sea del PASO 1 entra en una cuenta y no en la otra. | `docs/runbooks/RITUAL.md:254-257`; `.claude/skills/cerrar-rama/SKILL.md:38`. |

### Lo que no pude comprobar
- **El `make check` del commit de entrega.** No lo lancé, porque escribe. El único log sella el árbol de 3c46b15d, no el actual, con el informe cambiado. Los `make check` de la fase 0 y de F1 (4246 y 4248 passed) tienen el log sobrescrito; solo queda de prueba indirecta que el hook `pre-commit` exige el sello.
- **El rojo de F1 en su momento.** Solo comprobé que el fragmento no está en `main:revisor.md`, que es lo que lo pondría en rojo.
- **`insertar_fila.py`.** No sé si toma la raíz por argumento o por variable (CLAUDE.md, «Ensayos aislados», 2), ni cómo fue su ensayo en el clon: el guion vive fuera del repo y no lo leí.
- **Que el PASO 1 de F40f (96c6203c) llevara la fila de su día.** Habría que leer filas de HOLDOUT de otra rama, y no lo hice. Que 34dc03e7 (F40g) toca HOLDOUT sí lo vi en `--stat` (una línea): la tabla del informe lo deja en «—».
- **Que las negativas se escribieran «en el momento»**, que el `ls … | grep -i T8` solo imprimiera nombres con T8, que el encargo esté copiado tal cual (no tengo el mensaje original) y qué devolvió el auditor, más allá del resumen del informe.
- **Lectura de más, mía.** De `.claude/hooks/guardia.py`, un Read de 4265 a 4276 cubrió también 4274-4276: la línea `def` y dos líneas de docstring de `_exigir_lo_de_a_la_vez`, fuera de lo que deja D6. No las cito.
- **Tres negativas que me afectaron, ninguna rodeada:**
  - la guardia negó un `for c in …` (`NOMBRES_DE_ENTORNO`) y `git check-attr` («subcomando fuera de la lista cerrada»); el segundo lo usé como evidencia de a2, y `.gitattributes` lo leí con Read;
  - `solo_lectura.py` negó `git reflog`;
  - el clasificador de Claude Code negó un `git grep` de «Technical Debt» sobre todo `HEAD`. Lo repetí restringido a los ficheros del contrato.

### Comandos ejecutados
1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
2. Read del encargo, de `contrato.yaml` y del informe (en dos tramos)
3. `uv run python scripts/contrato_rama.py`
4. `uv run botsito state check`
5. `uv run pytest tests/unit/test_estado_sesion.py tests/unit/test_revisor.py tests/unit/test_skills.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_deuda.py -q -p no:cacheprovider | tail -5`, y lo mismo sin `-q`, con `| tail -3`
6. `ls -la make-check.log && grep -n "SELLO\|PICO DE MEMORIA\|passed\|failed" make-check.log | tail -10`; `git rev-parse "3c46b15d^{tree}"`
7. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `git diff --name-status main...HEAD`, también sobre las rutas protegidas
8. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
9. `git diff main...HEAD --` de CLAUDE.md, README, CONTRATO-DE-RAMA, DEUDA, tests/, las cuatro skills, los dos agentes, RITUAL, PROJECT_STATE e HISTORIA (este, solo cabeceras y líneas quitadas)
10. `for c in …` (NEGADO); después, `git show --stat --format=…` de 8a052a44, e9b481d3, 3c46b15d y ecc7c853
11. Read de `.claude/hooks/estado_sesion.py:20-129`; `grep -n "^#"` del informe
12. Read de `cerrar-rama/SKILL.md` entero, `retomar-rama/SKILL.md`, `entregar-rama/SKILL.md:55-130`, `auditor-encargo.md:68-92`, `CONTRATO-DE-RAMA.md:36-60`, `RITUAL.md:60-119`, `:168-225` y `:272-287`, `docs/state/README.md:40-79` y `:78-137`, `HISTORIA.md:26383-26395`, `DEUDA-A-SU-FICHERO.md:460-489`
13. `cat .gitattributes; git check-attr …` (NEGADO); Glob y Read de `.gitattributes`
14. `git tag -l "stable/F40*"`; `git log --oneline "stable/<F40f…F40j>^{commit}^1..^2"`; `git show --stat --format=…` de fc15008c, a4cf7d1d, 34dc03e7, a7856359 y 96c6203c; `grep -n -i "^#\|paso 1\|adelant"` del encargo de grabador-sin-bucle
15. `git grep -n -i` sobre `main` (`.claude/skills`, `.claude/agents`, `docs/runbooks`, `CLAUDE.md`) de «necesito que / que decidas», «nico commit / commits esperad / numero esperado», «mensaje final / se termina diciendo / commits de la rama» y «chore(cierre) / orden de cierre»
16. `grep` en ERRORES-RECURRENTES del 2026-11-29 y `sed -n '141p'`
17. `grep -n` de las definiciones en `guardia.py`; Read de `guardia.py:1-74`, `:4185-4206` y `:4265-4276`
18. `git show 3c46b15d -- docs/state/HISTORIA.md`
19. `git grep "Technical Debt"` sobre todo `HEAD` (NEGADO por el clasificador); la misma búsqueda sobre los ficheros del contrato
20. `git show main:<fichero> | sed -n …` de auditor-encargo, DEUDA, test_estado_sesion y fase-cero; `sed -n '934p;940p' docs/plan/HOJA-DE-RUTA.md`; `grep` de «orden» en PROJECT_STATE y de «Lo mas grave»
21. `git reflog …` (NEGADO); `git log --format='%h %ad' --date=iso main..HEAD`
22. `git diff --stat HEAD`; `git diff -U0 HEAD -- docs/validation/CIERRE-ESCRITO.md` (cabeceras y primer tramo)
23. `gh run view 48391363066 --json headSha,conclusion,status,headBranch,event`; `gh run view 48391363066 --log-failed | grep -E "FAILED|[0-9]+ failed|passed"`: «1 failed, 4150 passed, 103 skipped», y solo falla `test_state_check_ok_on_real_repo`
24. `grep -c "Decisiones de la sesión (sin parada)"` en `main:revisor.md` (0) y en la rama (1)
25. `git diff -U0 main...HEAD` de RITUAL y las dos skills, con `grep -c` de «plataforma» y de «PYTHONUTF8» (0 y 0); `awk` de líneas largas
26. `git grep` de 0.0 y de `-U0` sobre `main` (vacíos); `git tag -l "stable/F40k*"` y `git ls-remote --tags origin "stable/F40k*"` (vacíos); `wc -c` y `grep -c '^- '` en `main` y en la rama; `git rev-parse main origin/main`; `git branch --list`; `git ls-remote --heads origin`

## Informe del revisor, segunda pasada (sobre `git diff HEAD`), tal cual

## Informe del revisor · trabajo/cierre-escrito · 2026-12-09 (segunda pasada, sobre `git diff HEAD`)

Revisé solo el diff de los arreglos contra 3c46b15d, que sigue siendo HEAD. Hay seis ficheros cambiados sin commitear: CLAUDE.md, RITUAL.md, las skills cerrar-rama, entregar-rama y retomar-rama, y el informe. No se toca nada más del contrato.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 1 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| c1 | importa | **El arreglo abre un hallazgo nuevo en RITUAL.** Da F40f, F40g y F40j como ejemplos de «si ese día la rama todavía no tiene fila, el PASO 1 la lleva». En los tres, la rama ya tenía fila ese día, y el PASO 1 añadió otra para declarar una exposición nueva. Así la regla escrita («si ya la tiene, no») queda con unos ejemplos que la contradicen. El informe repite el error en su tabla de coherencia y lo da por medido en «Lo hecho con los hallazgos». En realidad, `git show --stat` solo mide que el commit toca HOLDOUT, no por qué. | `docs/runbooks/RITUAL.md:107-109`; `CIERRE-ESCRITO.md:426` y `:700`. F40f: b14598c7 (2026-12-06 21:32) y d9a238b5 (22:29) ya tocan HOLDOUT antes del PASO 1 96c6203c (23:45), cuyo mensaje dice «(a) completa, sin editarla, la fila del añadido». F40g: el mensaje de 34dc03e7 dice «HOLDOUT-EXPOSICIONES: la cuarta fila del dia, la del PASO 1». F40j: 0951d537 (2026-12-09 00:53) es «… fila del 2026-12-09», y b3ea85fa (11:08 del mismo día) dice «La fila de HOLDOUT-EXPOSICIONES del diagnóstico sin rama del consultor». Lo medí con `git log -1 --format='%h %ad %s' --date=iso`, `git show -s --format=%b` y `git show --stat`, sin imprimir ninguna fila. |
| c2 | menor | **Tras arreglar a4, la fila de HOLDOUT de la rama contradice al informe.** La fila dice «abierta a las 12:46 (`date`)». «Para Aleks» dice ahora que a las 12:46 la rama no estaba abierta. | `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`: «abierta a las 12:46 (`date`)». `CIERRE-ESCRITO.md:588-592`: «La primera redacción decía que a las 12:46 la rama ya estaba abierta, y no lo estaba». |

Comprobado sin hallazgos:
- **La viñeta de CLAUDE.md (a1 y a2).** No afirma nada sin medir.
  - El título ya no sobra: «y detras, en su misma tuberia, solo filtros» (`CLAUDE.md:266-267`).
  - La lista va «entre otras» y dice que «no es cerrada».
  - `git check-attr`, solo o detrás de `git status`, sale con 2 en las dos medidas nuevas (`CIERRE-ESCRITO.md:535-536`). Coincide con lo que me dijo a mí la guardia en la primera pasada.
  - Detrás de una ejecución, fuera de la tubería, puede ir lo que no ejecuta: medido con `state check && git add`, que sale con 0 (`:524`). Otra ejecución, no: medido con `… && make check`, que sale con 2 (`:537`). Es lo que hace `_exigir_lo_de_antes` (`guardia.py:4265-4271`).
  - Ya no dice «varias lecturas de git … no ejecutan nada»: queda lo medido (`git status`, `git log`, `wc -c`).
  - Hoy, en esta pasada, la guardia me negó un `grep … ; uv run botsito state check`, con «antes, en el mismo comando, va `grep …`»: otra confirmación. Lo partí en dos llamadas.
- **a3.** RITUAL (`:98-103`) y cerrar-rama (`:68-69`) cuentan fc15008c como un PASO 1 adelantado, pedido por un añadido antes de la orden, y a4cf7d1d como el que llegó con la orden y la copió. Coincide con los mensajes de los dos commits y con `docs/encargos/trabajo-grabador-sin-bucle.md:162` y `:184`.
- **Ningún bloque de código de RITUAL cambió.** Los bloques de `main` y los del árbol dan el mismo md5 (`8a8a18c4da43a8825f990e1686536c38`): 36 vallas, 18 bloques.
- **Las comprobaciones, sobre el árbol actual.**
  - `uv run python scripts/contrato_rama.py`: CONTRATO, 19 ficheros, y G2 con la fila del 2026-12-09 estadiada.
  - `uv run botsito state check`: OK.
  - La línea de pytest del contrato: `113 passed in 9.85s`.
  - `make check` no lo lancé.
- **Las afirmaciones del informe sobre los arreglos.**
  - `insertar_fila.py:9` es `destino = Path(sys.argv[1])`: lo leí.
  - Mi primera pasada está pegada tal cual (`:703-849`).
  - La desviación 5 cuenta bien mi lectura de más y mis negativas.
  - Ninguna cabecera del informe lleva «PARADA» (`grep -n "^#"`).

### Eje (b) · Encargo
Resumen: 0 bloquea, 0 importa, 0 menor. Requisitos: los 26 (D6) y 39 (F2, «tienen que decir lo mismo») pasan de Parcial a Hecho. El 41 (la CI del último commit) sigue en parte, y el informe ya lo dice así (fila 28). El 43 y el 44 dependen de «## Estado», que no marco, como pediste.

Cada arreglo, contra su hallazgo:

| # | Requisito / hallazgo | Estado | Evidencia |
|---|---|---|---|
| b1 | entregar-rama, paso 4 | Resuelto | `git diff -U0 main` de entregar-rama: el final del paso 4 vuelve a ser el de `main` («van al `chore(cierre)`, que tambien es un commit de la rama»), y en la skill no queda ningún «PASO 1». Ahora RITUAL (puntos 3 y 4), cerrar-rama (paso 3) y `docs/state/README.md:55-60` dicen lo mismo. |
| b2 | La puerta de cerrar-rama | Resuelto | `.claude/skills/cerrar-rama/SKILL.md:75`: «si la orden trajo PASO 1, la orden copiada…». El caso sin PASO 1 queda declarado para la orden (`CIERRE-ESCRITO.md:661-665`). |
| b3 | retomar-rama | Resuelto | `retomar-rama/SKILL.md:24-26`: vuelve la frase de `main`, idéntica. Sale la regla del hook. Solo se añaden los dos títulos, que es lo que pide D2. |
| b4 | Filas 28 a 31 y el Estado | Resuelto, salvo el Estado (no marcado) | `CIERRE-ESCRITO.md:488` («Hecho en parte»). |
| b5 y b6 | Las desviaciones, con su porqué | Resuelto | `CIERRE-ESCRITO.md:541-552`; fila 3, `:463`. |
| b7 | Las cuentas | Resuelto | `RITUAL.md:258-260` cuenta igual que `cerrar-rama/SKILL.md:38`: el mismo `git log` antes de empezar, más la fila y el `chore(cierre)`. |

**Coherencia con CLAUDE.md y `docs/state/README.md`.** Sin contradicción: los tres textos mandan al `chore(cierre)` lo que prepara la entrega. `CLAUDE.md` y `docs/state/README.md` no nombran el PASO 1 (grep vacío). El único punto flojo es el de c1, que es un error de ejemplos dentro de RITUAL, no una contradicción entre los textos.

### Lo que no pude comprobar
- **El `make check` del commit de la entrega.** No lo lancé, porque escribe. Tampoco busqué otros tests que lean CLAUDE.md: el encargo prohíbe un grep sobre `tests/unit` entero, así que solo cuenta la línea del contrato.
- **Que la fila del añadido de F40f (b14598c7) nombre la rama.** Haría falta leer la fila. Para c1 me basta el «completa … la fila del añadido» del mensaje de 96c6203c, más los otros dos casos, que no dejan duda.
- **Las tres medidas nuevas por stdin.** No las repetí: copiarlas exige escribir el JSON. Dos de ellas coinciden con mis negativas reales.

### Comandos ejecutados
1. `git rev-parse --short HEAD && git status --short && git diff --stat HEAD`
2. `git diff HEAD -- CLAUDE.md .claude/skills/ docs/runbooks/RITUAL.md`
3. `grep -n "^#" docs/validation/CIERRE-ESCRITO.md`; `git diff -U0 HEAD -- docs/validation/CIERRE-ESCRITO.md | grep "^@@"`
4. Read de `CIERRE-ESCRITO.md:1-16`, `:262-413` y `:414-703`, y de `:703-854`
5. `git log -1 --format='%h %ad %s' --date=iso` de 0951d537, b3ea85fa, 221661a2, 0162cafe, 34dc03e7, a8548a3f, d9a238b5, 34e0e88b y b14598c7; `git show -s --format='%b'` de b3ea85fa, 34dc03e7 y 96c6203c; `git show --stat --format=` de b14598c7, d9a238b5, 0951d537 y b3ea85fa
6. Glob de `**/insertar_fila.py` en `C:\Users\USER\AppData\Local\Temp\claude`; Read de `…\scratchpad\insertar_fila.py`
7. `git show main:docs/runbooks/RITUAL.md | awk '/^```/{f=!f; print; next} f' | md5sum`, y lo mismo sobre el fichero del árbol, con `grep -c '^```'`
8. `uv run pytest` de los seis ficheros del contrato con `-p no:cacheprovider | tail -3`
9. `uv run python scripts/contrato_rama.py`
10. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
11. `grep -n "PASO 1" … ; uv run botsito state check` (NEGADO por la guardia); después, cada uno en su llamada
12. `grep -n` de los pasajes arreglados en RITUAL, cerrar-rama, CLAUDE.md, retomar-rama y el informe
13. `git diff -U0 main --` de entregar-rama y retomar-rama, filtrado a líneas cambiadas

## Informe del revisor, tercera pasada (solo los arreglos de c1 y c2), tal cual

## Informe del revisor · trabajo/cierre-escrito · 2026-12-09 (tercera pasada, solo los arreglos de c1 y c2)

c1 y c2 quedan resueltos y no se abre nada que bloquee o importe. RITUAL y cerrar-rama dicen lo mismo de la fila del PASO 1, y mi segunda pasada está pegada tal cual. Solo quedan dos menores: un precedente de F40f elegido con la fila equivocada y una frase suelta. HOLDOUT-EXPOSICIONES no cambia (`git diff --stat HEAD` sobre él, vacío), y el árbol sigue con los mismos seis ficheros sin commitear.

Resumen: 0 bloquea, 0 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| d1 | menor | El ejemplo de F40f no casa con la regla que ilustra. RITUAL da a F40f como ejemplo de «si el PASO 1 declara una exposición nueva, lleva su propia fila», pero cita la fila que **completa** otra ya escrita: «completó sin editarla la fila del añadido». Ese PASO 1 llevó dos filas, y la que declara una exposición nueva es la otra, la (b), la del auditor del consultor. La tabla de precedentes dice «dos filas» y solo nombra la (a). La regla se sostiene igual con la (b). | `docs/runbooks/RITUAL.md:109-111` y `CIERRE-ESCRITO.md:355`. Mensaje de 96c6203c (`git show -s --format=%b`): «(a) completa, sin editarla, la fila del añadido con el «¿Quema?» del punto 2 (no quema); (b) la exposicion del auditor independiente del consultor … que no quema». |
| d2 | menor | Queda una frase suelta, sin verbo, en el párrafo que sigue a la tabla de precedentes: «El mensaje de fc15008c, con `git show -s`.» Es un resto de la redacción anterior. | `CIERRE-ESCRITO.md:367`. |

**c1, resuelto:**
- RITUAL distingue ya los dos casos:
  - la fila de G2, si falta; y si ya la hay, «G2 no pide otra» (F40i y el «1b» de F40h, que no tocan HOLDOUT, según `git show --stat` de a7856359 y a4cf7d1d en la primera pasada);
  - la fila propia de una exposición nueva, aunque ya haya otra ese día (F40f, F40g y F40j), «porque toda exposición se declara el mismo día», como dice CLAUDE.md (ADR-0021 §4).
- Lo cito de `RITUAL.md:107-113`. cerrar-rama dice lo mismo en `:70-72`. La fila de la tabla de coherencia también (`CIERRE-ESCRITO.md:430`).

**La tabla de precedentes (`:355-359`) y el párrafo que la sigue (`:361-367`):** el porqué de cada fila sale de los mensajes y las horas de los commits, que medí en la segunda pasada:
- F40f: b14598c7 tocó HOLDOUT a las 21:32 del 2026-12-06, antes del PASO 1 de las 23:45.
- F40g: «la cuarta fila del dia, la del PASO 1».
- F40j: la fila del 2026-12-09 ya estaba en 0951d537 (00:53), y b3ea85fa (11:08) añadió la del diagnóstico.
- La única imprecisión es d1.

**c2, resuelto como declaración:** «Para Aleks» (`:596-600`) explica que el «12:46» de la fila de HOLDOUT es la hora de la comprobación de la base, no la del commit de apertura (13:14:00), y que la fila no se edita, con el precedente de 96c6203c, que completa una fila sin editarla. Cuadra con la sección «Base» (`:17-27`).

**«Lo hecho con los hallazgos del revisor», la tabla de la segunda pasada (`:714-717`):** dice lo que se hizo con c1 y c2. Además reconoce que el «(F40f)» venía ya de 3c46b15d, y es cierto: lo cité en la primera pasada.

**Mi segunda pasada, pegada (`:870-939`):** está tal cual. La comparé con lo que entregué: cabecera, tablas c1 y c2, «Comprobado sin hallazgos», eje (b), «Lo que no pude comprobar» y los 13 comandos.

**Lo que no pude comprobar:** que la fila del añadido de F40f (b14598c7) nombre la rama, porque habría que leer filas ajenas. No cambia nada: el mensaje de 96c6203c dice que sus dos filas «nombran la rama». Y `make check` no lo lancé.

**Comandos y lecturas:**
1. Read de `RITUAL.md:92-119`, `cerrar-rama/SKILL.md:64-77`, `CIERRE-ESCRITO.md:348-369`, `:428-431`, `:590-601`, `:689-723` y `:868-944`.
2. `grep -n` de las cabeceras y las filas buscadas en el informe.
3. `git status --short && git diff --stat HEAD -- docs/validation/HOLDOUT-EXPOSICIONES.md && git show -s --format='%b' 96c6203c | head -6`.

## Revisión del consultor y orden de cierre (2026-12-09)

Pegada por Aleks en un solo mensaje, recibida a las 16:47 de Lima (`date`). Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/cierre-escrito, tras la revisión del consultor (2026-12-09; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40k-cierre-escrito. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado 987811bd en fix/cierre-escrito contra main 31f6b740, en el clon del consultor y por su auditor. Ningún hook ni settings.json cambia; src/, scripts/, knowledge/, docs/adr/, mql5/, tools/ y la hoja, sin diff; los tests solo ganan líneas (dos casos de regresión del hook y un fragmento del revisor); los bloques de código de RITUAL son idénticos en main y en la rama. RITUAL, cerrar-rama, entregar-rama y CONTRATO-DE-RAMA dicen lo mismo del PASO 1, de las cuentas de commits y del mensaje final; fase-cero, revisor y retomar-rama, lo mismo de los dos títulos. La ampliación del contrato con CONTRATO-DE-RAMA.md en el commit de la fase 0 se acepta. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/cierre-escrito, y de ella lees docs/runbooks/RITUAL.md y la skill cerrar-rama (su propia regla nueva).
> - git status --short vacío; HEAD empieza por 987811bd; git rev-parse main origin/main da 31f6b740 las dos veces; git log --oneline main..HEAD da 5 commits.
> - El tag stable/F40k-cierre-escrito no existe ni en local ni en origin.
> - La rama ya tiene fila de HOLDOUT del 2026-12-09. Si el chore(cierre) cae en otro día, la fila de ese día va antes, en su commit propio, como manda RITUAL, y el encabezado REESCRITA de la decisión 3 lleva la fecha de ese día.
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas: el hook de arranque la leería como una sin respuesta. Usa solo la cabecera que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-cierre-escrito.md, bajo «## Orden de cierre (2026-12-09)», y TAL CUAL en docs/validation/CIERRE-ESCRITO.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-09)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro.
> 2. Una fila NUEVA en docs/validation/HOLDOUT-EXPOSICIONES.md, de hoy y con el nombre de esta rama, por una exposición del auditor independiente del consultor al revisar el encargo de esta rama, antes de entregarlo (antes de las 12:46 de Lima, hora no medida): un git grep de la palabra «RITUAL» sobre tests/unit y tests/contract le imprimió siete líneas de tests/unit/test_guardia_claude.py (las 1028, 1108, 1147, 1149, 1158, 1183 y 1339 de main), fichero que tenía vetado. Según declara, son nombres de listas y un docstring, sin fechas ni resultados; no se citan ni se usan. Juicio del consultor: no quema. Columna de quema: No. No abras ese fichero para comprobarlo. Localiza el sitio de la fila por número de línea o con git diff -U0.
> 3. En docs/validation/CIERRE-ESCRITO.md, además:
>    a) en «La CI de Linux», el run del último commit: Aleks informa del 48404217984 sobre 987811bd; compruébalo con gh (commit, conclusión y que el único test que falla es tests/unit/test_cli.py::test_state_check_ok_on_real_repo). Si falla otro, te detienes;
>    b) «## Estado» conserva lo que dice (con su «lista para revisión») y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-09.»
> 4. git add de los tres ficheros → make check > make-check.log 2>&1 → lee el log → commit: docs(cierre-escrito): la revisión del consultor, la fila del auditor y la orden de cierre.
> 5. Dispensa de esta orden, que el registro dirá con esas palabras: no hace falta otro push a fix/, porque desde aquí solo cambian documentos; la CI de main tras el push atómico es la puerta.
> 6. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor; el revisor no lo vio. D6 del encargo pedía medir, pero llevaba escrito como hecho «por eso git add seguido de uv run en el mismo comando se niega», tomado de lo que su auditor había leído en la guardia sin ejecutarlo. La medida de la sesión lo matizó: se niega con uv run botsito state check y con make check, y pasa con uv run ruff; la viñeta se escribió con lo medido. Lección para el consultor: lo que un auditor lee de un mecanismo va en el encargo solo como «mídelo», sin el «por eso».
> C2 · menor · error del consultor. La cabecera del encargo dice «13:45 de Lima» y la sesión lo tenía a las 12:46: una hora escrita sin reloj, otra vez. Lección: el consultor no pone hora en la cabecera; la pone la sesión con date al recibirlo.
> C3 · menor · error del consultor. La 15 de la 0.0 decía que la entrada de la hoja se propondría «como G.10», que ya existía.
> C4 · importa · de la sesión; lo vio el revisor (b1, bloquea). En F2, entregar-rama pasó a mandar lo preparado para la orden «al PASO 1 o al chore(cierre)», contra RITUAL, cerrar-rama y el README, y la tabla de coherencia lo daba por bueno. Arreglado en 987811bd. La tabla pasaje por pasaje no sustituye al revisor.
> C5 · menor · de la sesión, declaradas o vistas por el revisor (no cuentan como hallazgos del consultor): el auditor-encargo lanzado después de empezar a medir (desviación 1); la ampliación del contrato en el commit de la fase 0 (2); las lecturas de más en guardia.py, de la sesión y del revisor (3 y 5); el listado de nombres de la carpeta del diagnóstico (4); y la hora «12:46» de la fila de la rama, que es la de empezar a abrirla (la fila no se edita).
> Recuento de la 0.0 para la serie: 16 afirmaciones; al cerrar la fase 0, 11 CIERTAS y 5 con MATIZ; al final, 12 y 4, con una parte FALSA dentro de la 15 que no cambia ninguna decisión.
>
> DECISIONES DEL CONSULTOR
> 1. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 2. Hoja de ruta: entra G.11 tal como la propones en «Para la orden de cierre», 3, justo después de G.10, con su «Estado: HECHA». Nada más de la hoja.
> 3. Deuda, primera línea. La que empieza por «Restos de la mudanza de la deuda…» se REESCRIBE por esta orden, que la nombra (docs/state/README.md, la excepción que esta misma rama escribe): su texto de antes va literal a HISTORIA bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/cierre-escrito (2026-12-09)», con el motivo (tres de sus cuatro partes quedaron pagadas por D4d, D7 y D8 de esta rama, con sus commits) y esta orden; y en DEUDA.md, en su mismo sitio, queda exactamente esta línea:
> - Quedan remisiones viejas a «PROJECT_STATE.md, Technical Debt» en ficheros que la mudanza de la deuda no tocó (DEUDA-A-SU-FICHERO.md, «Las menciones que no se persiguen» y «Lo que no se pudo medir o decidir»): varios ADR, docs/runbooks/DECISIONES-DE-PROCESO.md y los demás que ese informe lista. Dueño: la próxima rama que toque cada fichero vivo (los registros y los congelados no se editan); en un ADR, solo con recuadro.
> 4. Deuda, una línea nueva al final de DEUDA.md, exactamente esta:
> - Del repaso de los cierres de F40f a F40j queda sin escribir en RITUAL, las skills, los agentes y el README de docs/state lo que lista CIERRE-ESCRITO.md, «Para la orden de cierre» 4, 5 y 7; entre ello, si la CI de fix/ se pide en toda rama y quién copia la orden cuando no trae PASO 1, que decide el consultor antes de esa rama. Dueño: la próxima rama de guardias.
>    La de A-56 no se toca. Ninguna deuda sale en el cierre (la de las filas de HOLDOUT ya salió en F2).
> 5. «Sin PASO 1 nadie copia la orden» (b2 del revisor): no se cambia nada más en el repo que la línea de la decisión 4. Las cinco últimas órdenes y esta traen PASO 1; si una llegara sin él, la sesión pregunta antes de seguir.
> 6. Las dos filas de HOLDOUT de la rama (la de la apertura y la del auditor) se quedan con «No».
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: el bloque REESCRITA de la decisión 3 y, al final, el registro del cierre con la forma del de trabajo/deuda-a-su-fichero (la orden, el tag con stable/F40k-cierre-escrito^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ y la dispensa del PASO 1.5, las tres pasadas del revisor, las desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C5 y las decisiones 1 a 6);
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena», con el modelo del revisor leído de su fichero: las tres pasadas con sus recuentos, leídos del informe; lo que no vio y vio el consultor: C1, C2 y C3; C4 lo vio el revisor; C5 no cuenta; las lecciones de C1, C2 y C4;
> - docs/plan/HOJA-DE-RUTA.md: G.11 (decisión 2);
> - docs/state/DEUDA.md: las decisiones 3 y 4.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py o test_project_state_rutas.py fallan por las líneas de las decisiones 3 y 4, te detienes con el mensaje del test: no las reescribas por tu cuenta.
> git log --oneline main..trabajo/cierre-escrito tiene que dar 7 commits (los 5 de hoy, el PASO 1 y el chore(cierre)); 8 si hizo falta el commit de la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/cierre-escrito: la fase 0 que no para y la 0.0, escritas; RITUAL y cerrar-rama con el PASO 1 de la orden; HOLDOUT sin filas ajenas
> Tag anotado stable/F40k-cierre-escrito con este mensaje:
> F40k · el cierre, escrito como se hace
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40j-deuda-a-su-fichero (9327f6fa)» y el informe; Last Stable Commit). Ni la Next Action, ni Tests Currently Passing (ya dice 2426), ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/cierre-escrito, cerrada en main (stable/F40k-cierre-escrito).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/cierre-escrito en origin.
>
> MENSAJE FINAL
> El que manda Artefacto de cerrar-rama de la rama (sha final de main, tag, run de la CI de main y su conclusion, ramas que quedan, tamaño de PROJECT_STATE.md y viñetas de DEUDA.md, que tienen que ser 86), y dos cosas más que pide esta orden: el sha del merge, y una línea sobre qué paso del RITUAL o de cerrar-rama recién escritos no casó con lo que hubo que hacer en este cierre, si alguno.

## Estado

Lista para revisión (2026-12-09). La fase 0 (8a052a44), F1 (e9b481d3), F2 (3c46b15d) y el commit
de la entrega, con los arreglos de las tres pasadas del revisor (b1 bloquea; a1, a2, a3, b2, b3,
b4 y c1 importa; el resto, menores; todos arreglados o declarados). La CI de Linux de 3c46b15d da
solo el fallo aceptado; la del commit de la entrega va en el mensaje final. El tag
`stable/F40k-cierre-escrito` no se ha creado y la rama no se cierra: espera la orden de cierre de
Aleks.

Revisada por el consultor; orden de cierre recibida el 2026-12-09.

Rama lista para revisión, NO cerrada.
