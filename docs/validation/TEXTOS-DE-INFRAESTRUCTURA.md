# TEXTOS-DE-INFRAESTRUCTURA · Los textos de trabajo, una sola cosa y lo que de verdad se hace

> PLANTILLA: informe de la rama `trabajo/textos-de-infraestructura`. Estado: EN CURSO. La base, la
> 0.0, lo que fijan los tests, el inventario 0.2, las deudas, el auditor-encargo, F1 a F3 con sus
> sha, los tests nuevos, la tabla de coherencia, «El encargo, punto por punto», las negativas de la
> guardia, las desviaciones, «Lo que no pude medir», «Para Aleks», «Para la orden de cierre», la CI
> y el revisor se escriben aquí según avanza la rama.

Rama `trabajo/textos-de-infraestructura`, abierta el 2026-12-10 desde `main` en 00c493e5 (el
commit de estado sobre el merge ca46624f del tag `stable/F40m-lectura-rejilla-h4`). Encargo:
`docs/encargos/trabajo-textos-de-infraestructura.md`, recibido a las 22:59 de Lima (`date`).
Tramo: «Carril: guardias y deuda». Corre de noche, sin Aleks: la fase 0 no para salvo en las
condiciones del encargo (ninguna se dio: «Decisiones de la sesión (sin parada)»).

## 1. La base

Comprobada con git a las 22:59-23:00 de Lima, antes del primer commit, con el paso 1 de
`abrir-rama` tal como estaba en `main` salvo el último tag, que el encargo manda tomar de la BASE
(«Ojo al abrir»): la línea `- Tag: ` más reciente de HISTORIA es la 26131, del cierre de F40g, y con
ella la comprobación del paso 1 habría fallado. Lo hice con el tag de la BASE, que es el que
nombran `Stable Main State` y `Last Stable Commit` de `PROJECT_STATE.md` y el primer `stable/` del
tramo del último `# Registro de cierre · ` (lo que D1 escribe en la skill).

| Comprobación | Comando | Salida |
|---|---|---|
| árbol limpio | `git status --short` (en `main`, tras `git fetch origin`) | vacío |
| `main` = 00c493e5 = `origin/main` | `git rev-parse --short main`; `git rev-parse main origin/main` | `00c493e5`; `00c493e568d6766767c331a6556b378b709ad81c` dos veces |
| el tag, del `PROJECT_STATE.md` de `main` | `git show main:PROJECT_STATE.md \| grep -A1 -e "^## Stable Main State" -e "^## Last Stable Commit"` | `ca46624f · merge de trabajo/lectura-rejilla-h4 (tag stable/F40m-lectura-rejilla-h4), sobre stable/F40l-copia-del-journal (ad8f5de6)…` y `ca46624f · merge trabajo/lectura-rejilla-h4: … · tag stable/F40m-lectura-rejilla-h4` |
| HISTORIA lo cruza | `git show main:docs/state/HISTORIA.md \| grep -n "^# Registro de cierre · " \| tail -1`; `git show main:docs/state/HISTORIA.md \| tail -n +27721 \| grep -m1 -o "stable/[A-Za-z0-9._-]*"` | `27721:# Registro de cierre · trabajo/lectura-rejilla-h4 (2026-12-10)`; `stable/F40m-lectura-rejilla-h4` (su viñeta, la 27733, es «- **El tag.**») |
| el tag apunta a `main^1` | `git rev-parse "stable/F40m-lectura-rejilla-h4^{commit}"`; `git rev-parse main^1` | `ca46624fe1e3d138b30b2c10c2de6850cc706f6b` las dos; `git rev-parse --short main^1` = `ca46624f`, el sha con que empieza `Last Stable Commit` |
| el tag está en origin | `git ls-remote --tags origin stable/F40m-lectura-rejilla-h4` | `3056c9c9… refs/tags/stable/F40m-lectura-rejilla-h4` (el objeto tag, anotado; con `^{}`, `ca46624f…`) |
| la CI de `main` (HEAD, 00c493e5) | `gh run view 48701848727 --json status,conclusion,headSha,headBranch,name`; la API de check-runs con el sha de 40 caracteres | `completed` / `success`, `headSha` 00c493e568d6…, `main`; check-run `python completed success` |
| ninguna otra rama | `git branch --list`; `git ls-remote --heads origin "fix/*" "trabajo/*" "feature/*"` | `* main`; vacío |
| `PROJECT_STATE.md` | `wc -c PROJECT_STATE.md`; la línea de «Tests Currently Passing» | 10116 bytes; «2442 funciones de test» |
| `docs/state/DEUDA.md` | `grep -c '^- ' docs/state/DEUDA.md` | 94 |

Todo cuadra con la BASE del encargo. El run 48701848727, que el consultor no pudo comprobar, es
`success`.

La apertura: `chore(rama)` con el encargo, el contrato, el Archivo 108 de HISTORIA, `PROJECT_STATE.md`
apuntando a la rama, este informe y la fila del 2026-12-10 de `HOLDOUT-EXPOSICIONES.md` (ensayada
antes en un clon de `git worktree add`, porque la escribe un guion: abajo, «Negativas de la guardia», 1).

## 2. La 0.0 · Afirmaciones del consultor

Medidas en la rama recién abierta (las líneas de HISTORIA anteriores al Archivo 108 son las de
`main`; `PROJECT_STATE.md`, con `git show main:`).

| # | Veredicto | Evidencia |
|---|---|---|
| 1 | CIERTA | `.claude/skills/abrir-rama/SKILL.md:49-52`; `git grep -n -e "- Tag: " -- .claude/skills CLAUDE.md docs/runbooks docs/state/README.md` da solo `abrir-rama/SKILL.md:49`. |
| 2 | CIERTA | `grep -n` sobre HISTORIA: `- Tag: ` en 25850 (F40f) y 26131 (F40g, la última); `- **Tag**:` en 26406 (F40h); `- **El tag.**` en 26759, 27040, 27289, 27504 y 27733. Los ocho encabezados, en 25841, 26123, 26396, 26749, 27027, 27277, 27492 y 27721. Un guion de la carpeta de trabajo (solo imprime números y tags) da, para cada uno, el primer `stable/`: 25850 F40f, 26131 F40g, 26406 F40h, 26759 F40i, 27033 F40j, 27289 F40k, 27504 F40l y 27733 F40m, cada uno el de su cierre (el de F40j sale en la 27033, antes de su «El tag.» de la 27040, y es el mismo tag). |
| 3 | CIERTA | `git show main:PROJECT_STATE.md`, líneas 13 y 16 (tabla de §1). «Stable Main State» nombra además el tag anterior (`sobre stable/F40l-copia-del-journal`): el último es el que va tras «tag». |
| 4 | CIERTA | `.claude/agents/revisor.md:62-72` (punto 3: `git diff -U0 main -- …` o número de línea) y `:93-96` (punto 7: `git diff main...HEAD -- <fichero>`, sin `-U0`, sin excepción). |
| 5 | CIERTA | `tests/unit/test_revisor.py:72-90`: dieciséis fragmentos, con `"HOLDOUT-EXPOSICIONES"` y `"recuadro de correccion"`; solo `in texto`. Además, `test_claude_md_manda_pasar_el_revisor_y_la_metrica_existe` (:160-167) fija una frase de `CLAUDE.md` («Antes de declarar una rama lista para revisión: guarda el encargo…»), que esta rama no toca. |
| 6 | CIERTA | `CLAUDE.md:332-333`; `.claude/skills/fase-cero/SKILL.md:45-47`; `docs/runbooks/DECISIONES-DE-PROCESO.md:28`, punto (1); `entregar-rama/SKILL.md:41-45` («desde su terminal» en :41-42, el `Makefile` en :43-45); `RITUAL.md:431-432`. |
| 7 | CIERTA | `RITUAL.md:123` (encabezado), `:125-126` («en verde ANTES del merge»), `:136-139` (`"conclusion": "success"`, «salvo UN fallo esperado»); `cerrar-rama/SKILL.md:78-80`; `entregar-rama/SKILL.md:20`, `:95-104`, `:111`, `:118` y `:128`. |
| 8 | CIERTA | `.github/workflows/ci.yml:4` (`["main", "feature/**", "fix/**"]`), `:8-12` (`group: ci-${{ github.ref }}`, `cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}`). |
| 9 | CIERTA (medida) | Run 48681843322 (`gh run view … --json`; `gh run view … --log-failed`, guardado fuera del repo): `fix/lectura-rejilla-h4`, 92d11ff0, `completed` / **`failure`**; falla un solo paso, el 8, «Run make check» (los 1-7, `success`; el 15, `skipped`). En su log, `1 failed, 4172 passed, 103 skipped`, y el único `FAILED` es `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, con «ERROR: PROJECT_STATE declara la rama 'trabajo/lectura-rejilla-h4'; la rama actual es 'fix/lectura-rejilla-h4'»; después, `make: *** [Makefile:51: test] Error 1`. Los objetivos que corren son los de `medir desellar`, `contrato`, `lint`, `types`, `contracts` y `test` (`grep -o "medir [a-z]*"`); `state`, `config`, `knowledge` y `sellar` no aparecen (`grep -c` = 0): `make` se para en `test` (`Makefile:82`, `check: desellar contrato lint types contracts test state config knowledge sellar`). El run 40056337257 (`fix/guardia-ci`, 74336c7, 2026-10-24): `failure` en el mismo paso, con **2 failed**: el aceptado y `tests/unit/test_guardia_ci.py::test_sin_la_regla_vuelve_lo_de_antes`. La `conclusion` es la misma con uno o con dos fallos; el segundo lo vio quien contó el log (`docs/validation/GUARDIA-CI.md:883`). |
| 10 | CIERTA | `RITUAL.md:94`; `cerrar-rama/SKILL.md:66` y `:76`; `docs/runbooks/CONTRATO-DE-RAMA.md:54`. |
| 11 | CIERTA | `RITUAL.md:436-441`, dentro del párrafo que empieza en `:414`; `cerrar-rama/SKILL.md:139-143` («`RITUAL.md`, el parrafo del mensaje final»). |
| 12 | CIERTA | `grep -n "^#" docs/runbooks/RITUAL.md`: 1, 16, 68, 87, 92, 123, 144, 174, 455 y 469. `git grep -n -i -e cortado -e interrumpido -e "se corta"` sobre RITUAL y `.claude/skills` da solo `comparar-con-main/SKILL.md:58` («recortado al cambio»), que no habla de un cierre. |
| 13 | CIERTA | Un prototipo de la comparación de D12 (carpeta de trabajo, solo lee) da quince: siete en `cerrar-rama` (:26, :50, :66, :78, :81, :85, :106; «La orden de cierre, como llega» dos veces), cuatro en `CONTRATO-DE-RAMA.md` (:44, :53, :54, :94), tres en `docs/state/README.md` (:38, :48, :56, el mismo título) y una frase en `abrir-rama` (:53, partida en dos líneas). Las quince se resuelven; las de `cerrar-rama:81` y `CONTRATO-DE-RAMA.md:44` y `:94` llevan «dia». |
| 14 | CIERTA | `RITUAL.md:89-90`; `grep -n "PICO DE MEMORIA\|REESCRITA\|RESPONDIDA"` sobre RITUAL y el README de `docs/state` da solo `docs/state/README.md:130` (REESCRITA); HISTORIA: un solo `# Technical Debt RESPONDIDA` (4980) y dos `# Technical Debt REESCRITA` (26385 y 27262). |
| 15 | CIERTA | `ls docs/adr \| grep -c "^[0-9][0-9][0-9][0-9]-"` = 100 (con la plantilla 0000); no hay 0087 ni 0095; `grep -c "0087\|0095" docs/adr/README.md` = 0. `tests/unit/test_adr.py:45` (`FILA_INDICE`, `^\| (\d{4}) \|` multilínea) y `:59-64` (`test_el_readme_indexa_exactamente_los_adr_que_existen`: falla si sobra). |
| 16 | CIERTA | `src/botsito/validation/ids_citados.py:39` y `:66-67` (`docs/**`, `CLAUDE.md`, `PROJECT_STATE.md`); el id de ADR es `^ADR-\d{4}$` (`src/botsito/comun/ids.py:14` y `:30-32`). |
| 17 | CIERTA | `sed -n 109,113p docs/state/DEUDA.md`. |
| 18 | CIERTA | `tests/unit/test_skills.py:21` (los prefijos), `:57-66` (solo quita `(:\d[\d\-,]*)?[.,;:)]*$`): `tests/unit/test_cli.py::test_…` entre comillas invertidas se buscaría como ruta. |
| 19 | CIERTA | `grep -c '^- \`' docs/runbooks/README.md` = 14; `ls docs/runbooks/` da 16 más el README; faltan `ACTIVAR-A35-A44.md` y `LAMINAS.md`. `tests/unit/test_tree.py:90-92` solo pide que el README exista; `grep -rln "runbooks/README" tests/` no da nada. |
| 20 | CIERTA | `docs/plan/HOJA-DE-RUTA.md:945` (G.11, la última del carril, 794-951). |
| 21 | MATIZ | La frase de la cabecera sobre las entradas que nacen en el fichero está en las líneas 10-11, no 9-10; la del 2026-10-21 está en la 28. |
| 22 | CIERTA | `docs/runbooks/CONTRATO-DE-RAMA.md:15-16` (lo protegido manda) y `:61` (`*` no cruza carpetas). Medido con la función `casa` del propio `scripts/contrato_rama.py` y el `contrato.yaml` de la rama (un guion de la carpeta de trabajo que lo carga por su ruta literal; «Negativas de la guardia», 4): `docs/adr/README.md` → permitida `docs/adr/README.md`, protegida ninguna; `docs/adr/0021-x.md` y `docs/adr/0101-el-spread.md` → protegida `docs/adr/0*.md`; `.claude/hooks/guardia.py` → protegida `.claude/hooks/`; `Makefile` → protegida. Al abrir, `uv run python scripts/contrato_rama.py` dio `CONTRATO: 6 ficheros dentro del contrato` y la línea `G2:`. |
| 23 | (se mide en F1 y F2) | Lo dice F1 (Edit de `.claude/skills/abrir-rama/SKILL.md` y de `.claude/agents/revisor.md`, y el pytest suelto de `tests/unit/test_revisor.py` cambiado) y F2 (crear `docs/runbooks/LECTURA.md`). |

## 3. 0.1 · Lo que fijan los tests

| Test | Lo que fija de lo que la rama toca |
|---|---|
| `tests/unit/test_skills.py` | Toda ruta entre comillas invertidas de una skill o un agente que empiece por `docs/`, `src/`, `scripts/`, `tests/`, `knowledge/` o `.claude/` existe (sin plantillas con `<`, `>`, `{`, `*`, `0N`, `NN`; solo recorta `:línea` y puntuación final, :57-66); toda skill o agente nombrado entre comillas invertidas junto a «skill», «subagente» o «agente» existe (:25-28, :95-98); cabeceras de skills y agentes (:77-91); que están las diez piezas del entorno (:106-111). No mira el contenido. |
| `tests/unit/test_revisor.py` | En `revisor.md`, dieciséis fragmentos (:72-90); su frontmatter, herramientas de lectura y el hook `solo_lectura.py` (:47-67); el de `auditor-encargo.md` (:214-223). Y una frase de `CLAUDE.md` («Antes de declarar una rama lista para revisión: guarda el encargo en docs/encargos/, pasa el revisor y pega su informe al final del informe de la rama», :160-167) y la cabecera de la tabla de `ERRORES-RECURRENTES.md`. |
| `tests/unit/test_push_atomico.py` | En los bloques ``` de `RITUAL.md`, un solo `git push`, el `--atomic` de `main` y el tag (:126-129); en los bloques de todo `docs/runbooks/*.md`, ningún push de `main` o de un `stable/` sin `--atomic` (:132-141). No prohíbe otro `git push` en un bloque de otro runbook (afirmación 31 del auditor, INCORRECTA): `LECTURA.md` no lleva ningún bloque de código. |
| `tests/unit/test_hooks_utf8.py` | `RITUAL.md` contiene «PYTHONUTF8» y no «PYTHONUTF8=1 git commit» (:185-188). |
| `tests/unit/test_adr.py` | Que el índice de `docs/adr/README.md` lista cada ADR como `| NNNN |` (:38-42) y exactamente los que existen, leídos con `^\| (\d{4}) \|` multilínea (:49, :64-66): la nota de D10 no puede empezar una línea con `| 0087 |`. |
| `tests/unit/test_deuda.py` | `PROJECT_STATE.md`, «Technical Debt», solo el puntero; `docs/state/DEUDA.md` con cabecera y, tras ella, solo viñetas de una línea, LF y salto final (:44-85). Sacar dos viñetas no lo rompe. |
| `tests/unit/test_estado_sesion.py` | El hook de arranque: una cabecera del informe con «PARADA» en mayúsculas o «Lo que necesito que decidas», sin respuesta detrás, es «ESPERANDO al consultor» (:110-142). Este informe no lleva ninguna. |

Y otros que el auditor añadió (su H4), leídos: `tests/unit/test_sello_make_check.py` (que `CLAUDE.md` nombre `--no-verify`), `tests/unit/test_contrato_rama.py` (los bloques yaml de `CONTRATO-DE-RAMA.md` son contratos válidos), `tests/unit/test_project_state_rutas.py` (las rutas de `PROJECT_STATE.md` y `DEUDA.md`), `tests/unit/test_historia.py` (HISTORIA solo se amplía) y `tests/contract/test_ids_citados.py` (los ids citados en `docs/**`, `CLAUDE.md` y `PROJECT_STATE.md` existen: por eso 0087 y 0095 van sueltos).

## 4. 0.2 · Inventario de menciones

`git grep -n` sobre `.claude/skills`, `.claude/agents`, `CLAUDE.md`, `docs/runbooks/RITUAL.md`,
`docs/runbooks/CONTRATO-DE-RAMA.md`, `docs/runbooks/README.md` y `docs/state/README.md`, nombrados
uno a uno, con «- Tag: », «toca la plataforma», «se empujó/se empujo», «Puede traer», «si lo trae»,
«si lo trajo», «si la orden trajo», «verde», «rodea», «niega», «negativa», «clasificador», «!»,
«lanza Aleks», «terminal», «mensaje final», «último tag», y el prototipo de D12 para las citas.

| Mención | Fichero:línea | Qué se hace |
|---|---|---|
| «- Tag: » | `abrir-rama/SKILL.md:49` | se cambia (D1) |
| último tag | `RITUAL.md:297` («Antes del tag»: «se mira en HISTORIA el último tag cerrado») | se cambia (D1): en ese punto el `chore(cierre)` ya metió en HISTORIA el registro del cierre en curso, con el tag NUEVO (auditor, H6); el último cerrado es el de «Last Stable Commit» |
| último tag | `cerrar-rama/SKILL.md:35` (Entradas: `git tag -l "stable/*" --sort=-creatordate`) | no se toca: propone el tag nuevo desde git y se confirma; no contradice a D1 |
| último tag | `RITUAL.md:74-75`, `:464`; `docs/state/README.md:19` | no se tocan: hablan de `state check` y de qué lleva `PROJECT_STATE.md` |
| «toca la plataforma» | `cerrar-rama/SKILL.md:3`, `:78-80` | se cambian (D5) |
| «toca la plataforma» | `entregar-rama/SKILL.md:3`, `:20`, `:95`, `:110`, `:118`, `:128` | se cambian (D5) |
| «toca la plataforma» | `RITUAL.md:123` (encabezado), `:125-127` | se cambian (D5) |
| «verde» de la CI de la rama | `RITUAL.md:126`, `:136-139`; `cerrar-rama/SKILL.md:80`; `entregar-rama/SKILL.md:111` | se cambian (D5b) |
| «verde» de la CI de `main` o de `make check` | `RITUAL.md:8`, `:26`, `:44`, `:54`, `:130`, `:163`, `:238`, `:282`, `:360`, `:367`, `:371`, `:446`, `:467`; `cerrar-rama:125`, `:136`; `abrir-rama:102`, `:122`, `:124`; `activar-sesion:134`; `ingerir-sesion:52`, `:150-153`; `CLAUDE.md:64`, `:264`; `entregar-rama:62` | no se tocan (D5: «los demás usos de "en verde" no se tocan») |
| «verde» junto al borrado de `fix/` | `RITUAL.md:449` («con la CI en verde», que es la de `main`) | se precisa al reescribir `:448` (D5): «la CI de `main`» |
| «se empujó» | `RITUAL.md:194`, `:448`; `cerrar-rama/SKILL.md:39` («se empujo») | se cambian (D5a) |
| negativa: la regla | `CLAUDE.md:332-333` | se cambia: la regla entera (D3) |
| negativa | `fase-cero/SKILL.md:45-47` | se cambia: cita la regla, sin la entrada para la Next Action (D3) |
| negativa y «!» | `entregar-rama/SKILL.md:41-42` («desde su terminal») | se cambia: cita la regla, letra d (D3) |
| «!» | `entregar-rama/SKILL.md:43-45` (el `Makefile`) | se queda como caso particular que cita la regla (D3) |
| negativa | `cerrar-rama/SKILL.md:47` («**Una guardia no se rodea.**») | se cambia: cita la regla (D3) |
| negativa y «!» | `RITUAL.md:431-432` | se cambia: remisión a la regla (D3) |
| negativa | `DECISIONES-DE-PROCESO.md:28` | no se edita; entra una entrada nueva (D3) |
| negativa, casos particulares | `abrir-rama:57` (el clasificador puede negar la orden con `$(git rev-parse HEAD)`: sha literal); `entregar-rama:68-70` (el guion propio negado suelto: vale la línea de `make-check.log`); `entregar-rama:75-77` (la sección «Negativas de la guardia», que es la letra e); `entregar-rama:101` (la API con el sha si el clasificador niega `gh`); `RITUAL.md:408` (ningún bucle: la guardia lo niega) | no se tocan: dan la forma correcta (letra b) o son la letra e; no contradicen la regla |
| negativa, otros sentidos | `RITUAL.md:446` (git se niega a `-d`); `docs/runbooks/README.md:22` (negativas del motor); `docs/state/README.md:95` («Niega por defecto»); `CLAUDE.md:270-284` («Trampas medidas»: qué niega y la forma correcta; la regla la cita como ejemplo), `:312` | no se tocan |
| «!», historia | `RITUAL.md:5`, `:18` | no se tocan (D9a) |
| «!» | `RITUAL.md:89-90` («Una línea `!` por paso») | se cambia (D9a) |
| «en su terminal» (otra cosa: la opción que lo enseña todo) | `CLAUDE.md:320`; fuera del contrato, `ingerir-sesion/SKILL.md:42` | no se tocan: no hablan de una negativa |
| negativa, fuera del contrato | `ingerir-sesion/SKILL.md:27`, `:69-73`, `:90`, `:103`, `:105` | no se tocan: casos particulares (qué niega la guardia y la forma), no la contradicen; se declaran |
| «!», fuera del contrato | `docs/plan/HOJA-DE-RUTA.md:809` (G.1: los `make check` con el `Makefile` cambiado los lanza Aleks con «!») | no se toca (QUÉ NO CAMBIA: los pendientes de G.1) |
| mensaje final del cierre | `RITUAL.md:433-441` | se cambia: sale a «El mensaje final del cierre» (D7) |
| mensaje final del cierre | `cerrar-rama/SKILL.md:139-143` | se cambia: cita la sección (D7) |
| mensaje final de la entrega | `entregar-rama/SKILL.md:114-122` | solo su línea de la CI (D5) |
| «Puede traer» | `RITUAL.md:94` | se cambia (D6) |
| «si lo trae», «si lo trajo», «si la orden trajo» | `cerrar-rama/SKILL.md:38`, `:66`, `:76`; `RITUAL.md:262` | se cambian (D6) |
| «trae un PASO 1» | `CONTRATO-DE-RAMA.md:54` | se cambia (D6) |
| «la puede haber traído el PASO 1» (la fila del día) | `RITUAL.md:156` | no se toca: habla de la fila, y sigue siendo verdad |
| «si trae alguna» (decisiones de la orden) | `RITUAL.md:197`; `cerrar-rama/SKILL.md:92` | no se tocan: no hablan del PASO 1 |
| citas de RITUAL con la forma de D12 | las quince de la 0.0, 13 | las vigila el test de D12; cambia la de `cerrar-rama:78` (D5) |
| citas de RITUAL de otra forma | `entregar-rama:10-11` («Antes del merge: la CI de Linux», entre paréntesis); `RITUAL.md:150`, `:156`, `:171`, `:179`, `:236`, `:289`, `:420-421`, `:436`, `:448` (las que RITUAL se hace a sí mismo); `cerrar-rama:24-26`, `:72`, `:143` | se repasan a mano en F3 |
| CI de `fix/` | `CONTRATO-DE-RAMA.md:41-43` (G2 no actúa en `fix/`) | coherente con D5; gana una frase: en la CI de `fix/` el contrato sí se comprueba (D5) |

Fuera del contrato no queda ninguna mención viva que contradiga lo que esta rama escribe: las de
`ingerir-sesion` y la hoja de ruta se declaran arriba.

## 5. 0.3 · Las deudas que toca la rama

`grep -n -i` en `docs/state/DEUDA.md` por cada fichero del contrato y cada pieza (las cuatro skills,
los dos agentes, RITUAL, CLAUDE.md, CONTRATO-DE-RAMA, DECISIONES, el README de ADR, 0087, 0095,
`test_skills`, `test_revisor`, los dos README, «lectura», «negativa», «clasificador», `fix/`,
«PASO 1», «mensaje final»), más las tres que añadió el auditor (H7).

| Línea | Deuda (arranque) | Qué se hace |
|---|---|---|
| 111 | «Los puntos 3 y 7 de .claude/agents/revisor.md se contradicen…» | **se paga** en F1 (D2), y sale a HISTORIA |
| 113 | «En docs/runbooks/RITUAL.md, lo que tiene que decir el mensaje final…» | **se paga** en F3 (D7), y sale a HISTORIA |
| 109 | «Del repaso de los cierres de F40f a F40j…» | **en parte** (D5a, D6, D9; y D3 trata «la negativa resuelta de otra forma»); la línea no se toca: lo que queda, en «Para la orden de cierre» |
| 112 | «La guardia toma por la carpeta actual un literal «.»…» | se deja: es código de la guardia (QUÉ NO CAMBIA) |
| 107 | «Quedan remisiones viejas a «PROJECT_STATE.md, Technical Debt»…» | se deja: su dueño es la rama que toque cada fichero vivo, y esta toca `DECISIONES-DE-PROCESO.md`, pero la remisión está dentro de la entrada del 2026-10-21 (`:28`), que el encargo prohíbe editar; la de `:40-42` es el título de una sección histórica |
| 105 | «HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037, src/botsito/corpus/libro.py y varios tests…» | se deja: `LECTURA.md` (D4) la nombra; la guardia no se toca |
| 40 | «ADR 0087 (S-15, no existe)…» | se deja: D10 escribe la nota, y la línea la saca la rama que cree ese número |
| 28 | «La guardia niega a un guion nuevo dos falsos positivos, que lanza Aleks con «!»…» | se deja: código de la guardia; D3 d escribe la práctica general de «!» |
| 63 | «NADA COMPRUEBA MECANICAMENTE QUE EL CUERPO DE UN INFORME CERRADO NO CAMBIE…» | se deja: D2 solo saca HOLDOUT-EXPOSICIONES del punto 7 del revisor |
| 45 | «Sin guardia contra fechas de días ocultos en lo que añade una rama…» | se deja (y `LECTURA.md` no lleva ninguna fecha de un día de mercado) |
| 38, 39, 93 | riesgos residuales y el texto del sesgo del visor, que nombran al revisor como fuente | no aplica |
| 110 | «En make check, mypy no pasa por scripts/…» | no aplica (el `Makefile`, protegido) |

## 6. 0.4 · El encargo frente al repo: el auditor-encargo

Lanzado a las 23:00 de Lima con la LECTURA del encargo copiada entera; devolvió su informe hacia las
23:12. Resumen: 60 afirmaciones; 47 correctas, 1 incorrecta, 11 con matiz, 1 sin comprobar (la 23).
Siete herencias. Ninguna INCORRECTA cambia una decisión.

Lo que cambia lo que hago (todo, en «Decisiones de la sesión (sin parada)»):
- H3: la definición de D5b tiene que dejar fuera los runs cancelados, sin pasos o rotos en el paso de
  ffmpeg, que `RITUAL.md:414-431` dice que no son resultado y se relanzan.
- 31, INCORRECTA: `test_push_atomico.py` no prohíbe un `git push` cualquiera en un bloque de otro
  runbook; solo el de `main` o un tag sin `--atomic`. No lo afirmo en ningún sitio.
- 36, MATIZ: D4 prohíbe en `LECTURA.md` toda fecha de un día de mercado, y D4f pide «la semana del
  2026-12-07», que fue lunes.
- 3, MATIZ: «Stable Main State» nombra dos tags (el nuevo y, tras «sobre», el anterior).
- H6: «Antes del tag» de RITUAL contradice a D1.
- H2: las entradas de `DECISIONES-DE-PROCESO.md` llevan formato propio (NACE AQUI, Problema,
  Alternativas, Estado).
- H5: `CLAUDE.md:212` manda revisar contra su ADR toda prohibición que no salga de un ADR, y
  `LECTURA.md` es una regla del consultor que veta abrir ADR: D4f lo resuelve dentro de `LECTURA.md`;
  lo de `CLAUDE.md:212`, `auditor-encargo.md` (punto 2) y `fase-cero` (paso 5) va a «Para la orden
  de cierre».
- Las demás matizaciones (21, 29, 40, 56) y H1, H4 y H7 están recogidas en la 0.0, la 0.1 y la 0.3.

El informe del auditor, tal cual:

> ## Auditoria del encargo · trabajo/textos-de-infraestructura · 2026-12-10
>
> Resumen: 60 afirmaciones; 47 correctas, 1 incorrecta, 11 con matiz, y 1 que no pude comprobar (la 23). 7 herencias no recogidas.
>
> Ninguna afirmación FALSA cambia una decisión del encargo. Sobre la 0.0 (23 puntos): 19 CORRECTAS, 3 con MATIZ (la 3, la 9 y la 21) y la 23 sin comprobar. En este informe los dos números de D10 van sueltos (0087 y 0095), sin el prefijo de ADR.
>
> ### Afirmaciones
>
> **0.0 · Afirmaciones del consultor**
>
> | # | Afirmación (literal del encargo) | Veredicto | Evidencia |
> |---|---|---|---|
> | 1 | abrir-rama:49-52 busca el último tag como «la ultima linea - Tag: »; es la única mención de «- Tag: » en .claude/skills, CLAUDE.md, docs/runbooks y docs/state/README.md | CORRECTA | `.claude/skills/abrir-rama/SKILL.md:49-52`. `git grep -n -- "- Tag: " main -- .claude/skills CLAUDE.md docs/runbooks docs/state/README.md` da solo la línea 49. Ampliando a `Tag**:`, «El tag.» y «último tag» en `.claude/`: tampoco hay más en skills ni agentes. |
> | 2 | La última «- Tag: » de HISTORIA es la 26131 (F40g); F40h «- **Tag**:» (26406); de F40i a F40m «- **El tag.**» (26759, 27040, 27289, 27504, 27733); en los ocho últimos registros el primer «stable/» tras el encabezado es el tag de ese cierre | CORRECTA | Sobre `git show main:docs/state/HISTORIA.md`: las líneas `^- Tag: ` acaban en 26131; las ocho líneas citadas dicen lo afirmado. Con awk, el primer `stable/` tras cada encabezado es F40f (25850), F40g (26131), F40h (26406), F40i (26759), F40j (27033; el «El tag.» está en 27040), F40k (27289), F40l (27504) y F40m (27733). Los encabezados están en 25841, 26123, 26396, 26749, 27027, 27277, 27492 y 27721. |
> | 3 | «Stable Main State» y «Last Stable Commit» de PROJECT_STATE.md nombran el tag stable/F40m-lectura-rejilla-h4 | MATIZ | `git show main:PROJECT_STATE.md`: la línea 13 (Stable Main State) nombra **dos** tags, `stable/F40m-lectura-rejilla-h4` y, detrás («sobre …»), `stable/F40l-copia-del-journal`. La línea 16 (Last Stable Commit) nombra solo F40m. Un comando de D1 que haga `grep -o "stable/..."` sobre Stable Main State saca dos tags: o toma el primero, o se lee de Last Stable Commit. |
> | 4 | revisor.md: el punto 3 (62-72) solo deja git diff -U0 o número de línea; el punto 7 (93-96) manda git diff main...HEAD sin -U0 sin exceptuar el fichero | CORRECTA | `.claude/agents/revisor.md:62-72` y `:93-96`. |
> | 5 | test_revisor.py fija en revisor.md dieciséis fragmentos, entre ellos «HOLDOUT-EXPOSICIONES» y «recuadro de correccion»; tocar el cuerpo sin borrar fragmentos no rompe nada | CORRECTA | `tests/unit/test_revisor.py:72-94`: 16 fragmentos. El mismo fichero fija además texto de CLAUDE.md y de ERRORES-RECURRENTES (`:160-167`); va en la herencia H4. |
> | 6 | Los tres textos de la negativa (CLAUDE.md:332-333; fase-cero:45-47; DECISIONES:28 punto 1) y «!» (entregar-rama:41-45; RITUAL:431-432) | CORRECTA | Las cinco citas casan. La de fase-cero es un fragmento: el texto entero dice «es un hallazgo **importa** en el informe, con una entrada propuesta para la Next Action que la corrija en su rama». |
> | 7 | RITUAL:123 encabezado; :125-126 «en verde ANTES del merge»; :136-139 «salvo UN fallo esperado»; cerrar-rama:78-80; entregar-rama:20, :95-104, :111, :118, :128 | CORRECTA | Todas casan. Hay más menciones que la afirmación no cuenta (ver la 41). |
> | 8 | ci.yml corre en main, feature/** y fix/**, y cancela el run anterior de una misma rama que no sea main | CORRECTA | `.github/workflows/ci.yml:3-4` y `:8-12`. |
> | 9 | Mídelo: el run de fix/ termina en failure aunque solo falle el aceptado; qué pasos y tests fallan en 48681843322; si se escondió un segundo fallo (40056337257) | MATIZ (medido) | `gh run view 48681843322 --json …`: `conclusion: failure`, headSha `92d11ff0…`, rama `fix/lectura-rejilla-h4`. El único paso en X es «Run make check». En `--log-failed`: `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, «1 failed, 4172 passed, 103 skipped» y `make: *** [Makefile:51: test] Error 1`. Los pasos medidos fueron solo desellar, contrato, lint, types, contracts y test; state, config, knowledge y sellar, 0. El 40056337257 (fix/guardia-ci, 74336c7) dio 2 fallos: el aceptado y `tests/unit/test_guardia_ci.py::test_sin_la_regla_vuelve_lo_de_antes`. No se escondió: quedó escrito en HISTORIA:12178-12179 y el run siguiente dio 1 failed. Lo que sí queda tapado en todo run de fix/ es lo que corre después de test. |
> | 10 | RITUAL:94 «Puede traer»; cerrar-rama:66 «si lo trae», :76 «si la orden trajo PASO 1»; CONTRATO-DE-RAMA:54 | CORRECTA | Las cuatro casan. Hay además «si lo trajo» en `cerrar-rama/SKILL.md:38` y en `RITUAL.md:262`. |
> | 11 | Lo del mensaje final está en RITUAL:436-441, dentro del párrafo que empieza en :414; cerrar-rama:139-143 lo cita como «el parrafo del mensaje final» | CORRECTA | `RITUAL.md:414-441`; `cerrar-rama/SKILL.md:143`. |
> | 12 | Diez encabezados en RITUAL (1, 16, 68, 87, 92, 123, 144, 174, 455, 469); «cortado», «interrumpido» y «se corta» no aparecen con sentido de cierre a medias | CORRECTA | `grep -n "^#" docs/runbooks/RITUAL.md` da esas diez líneas. El único resultado de esas palabras es «recortado», en `comparar-con-main/SKILL.md:58`, y no habla de un cierre. |
> | 13 | Quince citas de la forma D12 (siete en cerrar-rama, cuatro en CONTRATO, tres en README, una en abrir-rama partida); todas se resuelven; tres con «dia» sin tilde | CORRECTA | cerrar-rama:26, 50, 66, 78, 81, 85, 106; CONTRATO:44, 53, 54, 94; README:38, 48, 56; abrir-rama:53-54. Las tres con «dia»: cerrar-rama:81, CONTRATO:44-45 y :94. Ojo: las tres del README llevan la ruta delante (`docs/runbooks/RITUAL.md`, «…»), así que el patrón de D12 tiene que admitir ese prefijo. |
> | 14 | RITUAL:89-90 «Una línea `!` por paso…»; PICO y REESCRITA no están en RITUAL; REESCRITA sí en README:130; RESPONDIDA no en README; HISTORIA tiene un solo «# Technical Debt RESPONDIDA» (4980) | CORRECTA | grep: 0 en RITUAL; `docs/state/README.md:130`; HISTORIA:4980 es el único encabezado RESPONDIDA. Hay REESCRITA en HISTORIA:26385 y :27262. |
> | 15 | Cien ficheros numerados en docs/adr (0000 y 99 ADR); no existen 0087 ni 0095; el README no los nombra; test_adr falla si la tabla lista un número sin fichero y lee «| NNNN |» a principio de línea | CORRECTA | `ls docs/adr \| grep -c "^[0-9]{4}-"` da 100; 0087 y 0095 dan 0 ficheros y 0 menciones en el README. `tests/unit/test_adr.py:49` (`^\| (\d{4}) \|`, re.M) y `:64-65`. |
> | 16 | ids_citados mira docs/**, CLAUDE.md y PROJECT_STATE.md, no .claude/; un número suelto no es un id | CORRECTA | `src/botsito/validation/ids_citados.py:39-40` y `:66-72`; `src/botsito/comun/ids.py:30-31` (`ADR-\d{4}`). |
> | 17 | DEUDA:109, 111, 113 y 112 empiezan como se dice | CORRECTA | `git show main:docs/state/DEUDA.md \| sed -n '109,113p'`. |
> | 18 | test_skills exige toda ruta entre comillas invertidas con esos prefijos; LECTURA.md en el mismo commit; solo recorta «:línea»; un id con «::» lo rompe | CORRECTA | `tests/unit/test_skills.py:21-22` y `:57-66`. Además del «:línea» recorta la puntuación final `[.,;:)]`; `test_cli.py::test_…` acaba en letra y no se recorta. |
> | 19 | El README de runbooks lista 14; la carpeta tiene 16 más el README; faltan ACTIVAR-A35-A44.md y LAMINAS.md; ningún test lo exige | CORRECTA | `grep -n '^- \`' docs/runbooks/README.md` da 14 entradas; `ls docs/runbooks` da 17 ficheros. `tests/unit/test_tree.py:13,90-92` solo pide que exista el README. Ningún otro test lee ese README: grep -c sobre los ficheros que nombran «runbooks». |
> | 20 | La hoja no tiene entrada para esta rama; la última del carril es G.11 (945) | CORRECTA | `docs/plan/HOJA-DE-RUTA.md:945-951`, el final del carril (794-952). |
> | 21 | DECISIONES admite entradas que nacen en él (cabecera, 9-10) y la del 2026-10-21 está en la 28 | MATIZ | La frase está en las líneas **10-11** («Desde el 2026-10-22 … también lleva entradas que nacen aquí … cada una lo dice en su texto»), no en la 9. La 28 casa. |
> | 22 | En los patrones «*» no cruza carpetas; docs/adr/0*.md protege los ADR y deja fuera el README; lo protegido manda | CORRECTA (leído en el código; el guion no lo ejecuté) | `docs/runbooks/CONTRATO-DE-RAMA.md:15-16` y `:61`; `scripts/contrato_rama.py:156-182` (`*` → `[^/]*`, fullmatch). |
> | 23 | Edit sobre .claude/skills y .claude/agents; crear LECTURA.md; pytest suelto de los dos tests cambiados | No comprobada | Ver «Lo que no pude comprobar». |
>
> **El resto del encargo**
>
> | # | Afirmación (literal del encargo) | Veredicto | Evidencia |
> |---|---|---|---|
> | 24 | main y origin/main en 00c493e5, el commit de estado sobre el merge ca46624f del tag F40m | CORRECTA | `git rev-parse main origin/main main^1 "stable/F40m-lectura-rejilla-h4^{commit}"` da 00c493e5… dos veces y ca46624f… dos veces. |
> | 25 | La CI de main de ese commit es el run 48701848727, success | CORRECTA | `gh run view 48701848727 --json …`: `success`, headSha `00c493e568d6…`, rama `main`. |
> | 26 | Ninguna rama trabajo/, feature/ ni fix/ en local ni en origin | CORRECTA | `git ls-remote --heads origin` da solo `main`. En local, solo main y la rama ya abierta. |
> | 27 | PROJECT_STATE.md pesa 10.116 bytes, dice 2442, DEUDA.md tiene 94 viñetas | CORRECTA | `wc -c` da 10116; la línea 19 dice «2442 funciones de test»; `grep -c "^- "` da 94 (todo sobre main). |
> | 28 | Hoy la última «- Tag: » es la del cierre de F40g | CORRECTA | Ver la 2. |
> | 29 | riesgo medio: «cambia … cuatro runbooks o README» | MATIZ (menor) | Son seis: cuatro runbooks (LECTURA, el README de runbooks, CONTRATO-DE-RAMA, DECISIONES) más `docs/state/README.md` y `docs/adr/README.md`. El riesgo «medio» casa con `CONTRATO-DE-RAMA.md:84-86`. |
> | 30 | test_push_atomico.py fija un solo git push en bloque, el atómico | CORRECTA | `tests/unit/test_push_atomico.py:126-129`, solo para RITUAL. |
> | 31 | D4: «test_push_atomico.py alcanza a todo docs/runbooks/*.md: ningún git push en un bloque» | INCORRECTA | En los demás runbooks, `test_ningun_runbook_empuja_main_o_un_tag_por_separado` (`:132-141`) solo falla si un push en bloque lleva `main` o un `stable/` sin `--atomic`. Un `git push origin x:refs/heads/fix/x` en un bloque de LECTURA.md pasaría. «Un solo push» solo se exige a RITUAL (`:126-129`). La norma vale como norma, pero ese test no la guarda. No cambia ninguna decisión. |
> | 32 | test_hooks_utf8.py fija lo de PYTHONUTF8 | CORRECTA | `tests/unit/test_hooks_utf8.py:185-188`: RITUAL tiene que contener «PYTHONUTF8» y no «PYTHONUTF8=1 git commit». |
> | 33 | D1: state check contrasta el sha con que empieza «Last Stable Commit», no el nombre del tag | CORRECTA | `src/botsito/cli.py:140-147`. |
> | 34 | D3: tres textos que no dicen lo mismo y dos más que hablan de «!» | CORRECTA | Ver la 6. Otras menciones para el 0.2: `cerrar-rama/SKILL.md:47` («Una guardia no se rodea.»), `entregar-rama/SKILL.md:68-70` (el guion propio negado suelto: «vale la linea de make-check.log»), `entregar-rama:101` y, fuera del contrato, `ingerir-sesion/SKILL.md:27` («no se rodea»). |
> | 35 | D4b: la fuente de la lista es docs/encargos/trabajo-lectura-rejilla-h4.md, hacia 29-31 | CORRECTA | Las líneas 30-31 de ese encargo. Igual en `trabajo-copia-del-journal.md:30-31` y en `trabajo-cierre-escrito.md:32-33`. |
> | 36 | D4: LECTURA.md «no lleva ninguna fecha de un día de mercado», y D4f le pide decir «decisiones de la semana del 2026-12-07» | MATIZ | El encargo se contradice: el 2026-12-07 fue lunes, día de mercado (calculado: 1-1-2026 jueves, día 341 del año). Al pie de la letra, D4f obliga a escribir lo que D4 prohíbe. O se entiende «fecha de un día reservado», o se escribe sin la fecha; la sesión tiene que decidirlo y declararlo. |
> | 37 | D5a: «así lo hicieron todas las ramas desde F40f» | CORRECTA (indicio) | Los ocho registros de cierre desde 25841 mencionan `fix/` (de 4 a 6 veces cada uno, contado con awk). `CIERRE-ESCRITO.md:645` dice «Las cinco últimas la hicieron». Conté menciones, no runs. |
> | 38 | D5b: el fallo aceptado es test_state_check_ok_on_real_repo, porque PROJECT_STATE declara trabajo/<rama> | CORRECTA | Log del run 48681843322; `cli.py:123-128`. |
> | 39 | D5b: con el test aceptado en rojo, make se para en test y no llegan state, config, knowledge ni sellar | CORRECTA (medido) | `Makefile:7-10` («make para en el primer objetivo que falla») y `:82` (el orden). En el log, `make: *** [Makefile:51: test]` y 0 pasos medidos de state, config, knowledge y sellar. Aunque make siguiera, el paso `state` también fallaría en fix/ por la misma regla 1 (`Makefile:53-54`). |
> | 40 | D5: poner al día CONTRATO-DE-RAMA.md entre las menciones de la CI de fix/ | MATIZ | CONTRATO-DE-RAMA no dice «toca la plataforma», ni «en verde», ni pide la CI de fix/. Su única mención (`:41-43`) es que G2 no actúa en fix/, y es coherente con D5. Para D5 no hay nada que cambiar; para D6 sí (`:54`). |
> | 41 | D5: en entregar-rama, la description, la introducción, Entradas, los pasos 7, 8 y 9, el mensaje final y Verificación | CORRECTA | `entregar-rama/SKILL.md:3`, `:10-11`, `:20`, `:95-104`, `:110` («y al 7 si toca la plataforma»), `:111`, `:118`, `:128`. |
> | 42 | D5: en cerrar-rama, la description, Entradas y el paso 2 | CORRECTA | `cerrar-rama/SKILL.md:3`, `:39` y `:78-80`. |
> | 43 | D5: RITUAL, también donde dice «si la rama se empujó así» | CORRECTA | `RITUAL.md:194`; y `:448` («Si la rama se empujó como `fix/<rama>`»). |
> | 44 | D6: la orden trae PASO 1 en todas desde F40f | CORRECTA | `RITUAL.md:97-101` (F40f a F40j). Los registros de F40k, F40l y F40m (27277, 27492 y 27721) mencionan «PASO 1» 10, 8 y 8 veces. `CIERRE-ESCRITO.md:672-673`. |
> | 45 | D6: los demás «si lo trajo» y «si la orden trajo» | CORRECTA | `cerrar-rama:38`, `:76`; `RITUAL:262`. |
> | 46 | D7: RITUAL, hacia 436-441 | CORRECTA | Ver la 11. «Los pasos, con sus puertas» va de 87 a 454; la sección nueva cabe tras la 453. |
> | 47 | D9a: las líneas 5 y 18 de RITUAL son historia | CORRECTA | `RITUAL.md:5` y `:18`. |
> | 48 | D9b: cerrar-rama (paso 6) ya pide PICO DE MEMORIA | CORRECTA | `cerrar-rama/SKILL.md:118-119`. |
> | 49 | D9c: README «una vez», hacia 132-133; ya son dos (HISTORIA:26385 y 27262); RESPONDIDA del 2026-10-05 | CORRECTA | `docs/state/README.md:132-133`; HISTORIA:26385, :27262 y :4980. |
> | 50 | D10: el motivo de cada número, en PREREGISTRO-INVENTARIO 12-15, LAMINAS-7B 14 y DEUDA:40 | CORRECTA | `PREREGISTRO-INVENTARIO.md:12-15` y `LAMINAS-7B.md:13-15`: bloques `ids-inexistentes`. `DEUDA.md:40` termina «lo saca la rama que lo cree». |
> | 51 | D10: test_adr falla si el índice lista un número sin fichero | CORRECTA | `tests/unit/test_adr.py:64-65` y `:69-73`. Una nota en prosa no puede llevar «\| 0087 \|» a principio de línea. |
> | 52 | D11: las cuatro líneas de deuda nombradas | CORRECTA | Ver la 17. |
> | 53 | D11: el encabezado «# Technical Debt PAGADA · sale de docs/state/DEUDA.md en …» | CORRECTA | `docs/state/README.md:99-101`. |
> | 54 | D12: «con el patrón del fichero: una función pura, el test sobre el repo real y un caso roto sobre tmp_path» | CORRECTA | `tests/unit/test_skills.py:69-103` y `:114-146`. |
> | 55 | D12: el rojo natural en F3, al cambiar el encabezado antes de la cita de cerrar-rama | CORRECTA | `cerrar-rama:78` cita el título entero, con «, si la rama toca la plataforma». `entregar-rama:10-11` y `RITUAL:420-421, 448` citan solo «Antes del merge: la CI de Linux», que sigue siendo el arranque. |
> | 56 | «Cada fichero, en la ortografía que ya lleva (las skills, sin tildes)» | MATIZ (menor) | Las skills van casi sin tildes, pero no del todo: `cerrar-rama:69` «añadido», `:122` «Cómo», `:141` «tamaño»; `entregar-rama:57` «viñeta», `:85` «Tamaño», `:112` «revisión». |
> | 57 | D3: DECISIONES, «donde van sus entradas fechadas» | CORRECTA | `DECISIONES-DE-PROCESO.md:22-30` («Decisions and Rationale»). |
> | 58 | D4: fase-cero (paso 2) y entregar-rama (paso 8) lanzan los subagentes | CORRECTA | `fase-cero/SKILL.md:60-63`; `entregar-rama/SKILL.md:105-110`. |
> | 59 | D2: el punto 3 «gana ni git show» | CORRECTA | Hoy `revisor.md:69` no dice git show. |
> | 60 | El tramo del contrato | CORRECTA | `contrato.yaml:4` es «Carril: guardias y deuda», un `## ` de la hoja (794). El encargo no trae `NA:` y la entrada se propone como G.12 al cierre. «POR QUÉ AHORA» explica el hueco. No pude leer «Marcador» para ver si es la siguiente. |
>
> ### Lo que el repo pide y el encargo no recoge
>
> | # | Qué | Dónde lo pide | Evidencia |
> |---|---|---|---|
> | H1 | La deuda de las remisiones viejas a «PROJECT_STATE.md, Technical Debt». Su dueño es «la próxima rama que toque cada fichero vivo», y nombra a DECISIONES-DE-PROCESO.md, que esta rama toca. La remisión viva está en `DECISIONES-DE-PROCESO.md:28` («la línea de Technical Debt de `PROJECT_STATE.md` sobre el guion que espera a la CI en bucle»), dentro de una entrada que el encargo prohíbe editar. El encargo no dice qué se hace con esa deuda: tiene que salir en la 0.3 como «se deja», con su porqué. | `docs/state/DEUDA.md:107`; `CIERRE-ESCRITO.md:627-629` (la 4.ª parte, NO pagada) | La lista de ficheros está en `DEUDA-A-SU-FICHERO.md`, «Las menciones que no se persiguen» (línea 357), que la LECTURA no deja leer. Solo la conté: «DECISIONES-DE-PROCESO» aparece 6 veces en ese informe, «RITUAL» 26, «CONTRATO-DE-RAMA» 9 y los nombres de las cuatro skills 42. |
> | H2 | El formato de una entrada de DECISIONES: «Formato obligatorio por decision» (Problema, Alternativas, Estado) y «Esta entrada NACE AQUI». D3 solo dice qué añade y por qué decisión. | `DECISIONES-DE-PROCESO.md:24` y `:10-11`; precedentes en `:28-30` | Las entradas de 2026-10-21, 2026-10-27 y 2026-12-03 llevan «NACE AQUI», «Problema:», «Alternativas:» y «Estado: ACTIVE». |
> | H3 | La definición de D5b choca con el párrafo de los runs sin pasos o con ffmpeg roto. Ese párrafo dice que un run cancelado, sin pasos o roto en ffmpeg «no es un resultado» y se relanza una vez, y que no es «cualquier otro fallo» de la puerta de fix/. Con D5b tal cual («terminado, cuyos únicos fallos…; cualquier otro fallo detiene»), un run roto en ffmpeg terminado detendría la entrega. La definición tiene que dejar fuera esos runs. | `RITUAL.md:140-141` y `:414-431` | `RITUAL.md:426-429` («Ese fallo tampoco es un resultado… No es «cualquier otro fallo» de la puerta de `fix/<rama>`»). |
> | H4 | Tests que fijan texto de lo que la rama toca y que la 0.1 no nombra: `test_sello_make_check.py:307` (CLAUDE.md tiene que contener `--no-verify`); `test_contrato_rama.py:235` (los bloques yaml de CONTRATO-DE-RAMA tienen que ser contratos válidos); `test_project_state_rutas.py` (las rutas de PROJECT_STATE y DEUDA existen); `test_historia.py` (los bloques PAGADA van al final de HISTORIA); `tests/contract/test_ids_citados.py` (los ids de LECTURA.md, de la entrada D3 y de la nota del README de ADR). Dentro de la 0.1: `test_revisor.py:160-167` fija la frase de `CLAUDE.md:246` y la cabecera de la tabla de ERRORES. Y `test_skills.py:25-28`: nombrar entre comillas invertidas, detrás de «skill» o «agente», una skill futura (de la rama siguiente de textos) rompe el test. | La regla de la 0.1 y «Ningún test se relaja» | grep -l y grep -n sobre esos ficheros, nombrados uno a uno. |
> | H5 | CLAUDE.md:212 dice «Una prohibicion escrita aqui que no salga de un ADR se revisa contra el ADR antes de aplicarla», y la línea nueva de CLAUDE.md lleva a LECTURA.md, que no sale de un ADR y prohíbe abrir ADR-0021 y ADR-0037. También `auditor-encargo.md` (punto 2: «Para cada regla, busca el ADR del que sale») y `fase-cero` (paso 5) mandan contrastar con el ADR. D4f lo resuelve dentro de LECTURA.md, pero D4 solo cambia el punto 3 del auditor y nada de fase-cero ni de CLAUDE.md:212. | `CLAUDE.md:212-218`; `auditor-encargo.md:41-44`; `fase-cero/SKILL.md:83-85` | Texto citado. |
> | H6 | En «Antes del tag» de RITUAL, «se mira en HISTORIA el último tag cerrado». En ese punto el `chore(cierre)` ya metió el registro de ESTE cierre con el tag NUEVO, así que con el criterio de D1 («el último encabezado # Registro de cierre») saldría el tag que se va a crear. El encargo dice que esa línea no cambia «salvo que contradiga a D1»: hay que juzgarlo. | `RITUAL.md:297` y `:188-191` | Texto citado. |
> | H7 | Deudas que la 0.3 tiene que listar y que el encargo no nombra: `DEUDA.md:28` (falsos positivos que lanza Aleks con «!», lo mismo que D3d); `:63` (nada comprueba que el cuerpo de un informe cerrado no cambie: el punto 7 del revisor es la comprobación a mano); `:45` (sin guardia contra fechas de días ocultos en lo que añade una rama, que toca la regla de LECTURA.md). Y, de `CIERRE-ESCRITO.md:643-662`, las partes del punto 4 que esta rama no paga: H3 (el plan de Aleks en el registro), E6/P6 (el revisor tras la CI, sin comprobación), P5, «que el auditor contraste con la guardia los comandos que el encargo manda ejecutar», «fronteras y cifras» del revisor y P10. D11 pide decir qué queda sin pagar: esta es la lista. | `DEUDA.md:109`; `CIERRE-ESCRITO.md:643-673` | Texto citado. |
>
> ### Comandos del encargo
>
> | # | Comando | Existe y se ejecuta así | Evidencia |
> |---|---|---|---|
> | C1 | `uv run botsito state check` | Sí | `src/botsito/cli.py:3176-3178`. |
> | C2 | `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py tests/unit/test_push_atomico.py tests/unit/test_hooks_utf8.py tests/unit/test_deuda.py tests/unit/test_adr.py tests/unit/test_estado_sesion.py -q` | Los siete ficheros existen (`ls`). Si la guardia deja lanzarlo suelto tras cambiar dos de ellos, no lo medí (la 23). | `ls tests/unit/…` |
> | C3 | `make check > make-check.log 2>&1` | Sí | `Makefile:82`. |
> | C4 | `uv run python scripts/contrato_rama.py` | Sí (el guion existe; no lo ejecuté) | `scripts/contrato_rama.py`. |
> | C5 | `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md` | Sí | Es la forma de `revisor.md:68` y de `entregar-rama:31`. |
> | C6 | Push como `fix/textos-de-infraestructura` (`git push origin trabajo/textos-de-infraestructura:refs/heads/fix/textos-de-infraestructura`) | Sí, en prosa y no en un bloque | `RITUAL.md:134`; `ci.yml:4`. |
> | C7 | `gh run view 48681843322` y `--log-failed` | Sí. Los ejecuté y la guardia los dejó pasar. | Salida en la afirmación 9. |
> | C8 | `git apply` | Prohibido por el encargo | — |
>
> ### Lo que no pude comprobar
>
> - **La 23** (Edit sobre `.claude/skills` y `.claude/agents`, crear LECTURA.md y el pytest suelto): no tengo Edit, y pytest escribe cachés mientras corre el `make check` de la sesión.
> - **La 22 ejecutando el guion:** la comprobé leyendo el código, sin lanzar `scripts/contrato_rama.py`.
> - **Qué ficheros lista `DEUDA-A-SU-FICHERO.md` en «Las menciones que no se persiguen»** (H1): la LECTURA solo deja leer los tramos que el encargo nombra; solo conté.
> - **Si el 2026-12-07 cae en un mes reservado** (afirmación 36): `meses_reservados.yaml` está vetado. El matiz se queda en la letra de D4: «día de mercado».
> - **Si esta rama es la siguiente según la hoja de ruta:** «Marcador» no se lee.
> - **Los mapas TERRENO-3 y TERRENO-5:** no los leí enteros; de TERRENO-2 leí el .md, que casa con lo medido (fallo aceptado, `failure`, el paso `state` tras `test`).
> - **Una negativa de la guardia, mía** (hora no tomada en el momento; `date` al final: jueves 10-12-2026, 23:12). Comando: un bucle `for f in …; do echo "$f $(grep -c …)"; done` sobre ocho tests. La guardia dijo que «el argumento `$f` se construye al ejecutarse…; rutas LITERALES». Seguí la forma que proponía: un `grep -c` con las ocho rutas literales. Si la sesión pega este informe, que la apunte en «Negativas de la guardia» como del auditor.
>
> ### Lo mas grave
>
> No hay ninguna afirmación FALSA que cambie una decisión: la fase 0 no tiene por qué parar por esta auditoría. Lo que más pesa son tres cosas.
>
> - **D5b (H3):** la definición de la CI de fix/ ACEPTADA tiene que dejar fuera los runs cancelados, sin pasos o rotos en ffmpeg, que RITUAL (`:426-429`) dice que no son resultado y se relanzan. Si no, RITUAL se contradice a sí mismo en la sección que esta rama escribe. Lo demás de D5b está medido y se cumple: run `failure`, un solo test fallido, make parado en `Makefile:51`, sin state, config, knowledge ni sellar.
> - **La afirmación 31 es INCORRECTA:** `test_push_atomico.py` no impide un `git push` en un bloque de LECTURA.md u otro runbook si no empuja `main` ni un tag. La sesión no debe escribir que el test lo guarda.
> - **D4 se contradice (36):** prohíbe fechas de días de mercado en LECTURA.md y en D4f le pide la «semana del 2026-12-07», que es lunes.
>
> Además:
> - **D1 (la 3):** «Stable Main State» nombra dos tags (F40m y F40l), así que un `grep` del tag tiene que tomar el primero o leer «Last Stable Commit».
> - **Deuda de las remisiones viejas (H1):** `DEUDA.md:107` tiene por dueño a la próxima rama que toque DECISIONES-DE-PROCESO.md, que es esta; el encargo no lo recoge y la 0.3 tiene que decir que se deja y por qué.
> - **La entrada nueva de DECISIONES (H2)** tiene que llevar el formato obligatorio del propio fichero.
>
> Ficheros relevantes:
> - `C:\Users\USER\Desktop\Bot v3\docs\encargos\trabajo-textos-de-infraestructura.md`
> - `C:\Users\USER\Desktop\Bot v3\docs\runbooks\RITUAL.md`
> - `C:\Users\USER\Desktop\Bot v3\docs\state\DEUDA.md`
> - `C:\Users\USER\Desktop\Bot v3\docs\runbooks\DECISIONES-DE-PROCESO.md`
> - `C:\Users\USER\Desktop\Bot v3\tests\unit\test_push_atomico.py`
> - `C:\Users\USER\Desktop\Bot v3\.claude\skills\cerrar-rama\SKILL.md`
> - `C:\Users\USER\Desktop\Bot v3\.claude\skills\entregar-rama\SKILL.md`

## Decisiones de la sesión (sin parada)

No para: ninguna de las condiciones del encargo se da.
- Ninguna afirmación FALSA de la 0.0 cambia una decisión: las 23 son CIERTAS salvo el matiz de la
  21 (dos números de línea), y la 22 y la 23 se miden (la 23, en F1 y F2: si Claude Code no deja
  editar un fichero del contrato, ahí se para). La única INCORRECTA del auditor (la 31) es una frase
  de D4 sobre lo que guarda un test, que no cambia qué se escribe.
- Ningún cambio pedido obliga a tocar una ruta protegida, un bloque de código de RITUAL, un hook ni a
  relajar un test: todo lo de RITUAL va en prosa, y los dos tests solo ganan casos.
- No ha habido ninguna exposición.

Lo que decido para seguir, con su porqué:
1. **`LECTURA.md` sin la fecha de D4f.** D4 dice que no lleva ninguna fecha de un día de mercado, y
   el 2026-12-07 fue lunes. Escribo la fuente por su rama: «la escribieron sus encargos desde D5 de
   `trabajo/cierre-escrito` y los que la siguieron». Desviación, declarada.
2. **D5b deja fuera lo que no es un resultado.** La definición de la CI de `fix/` ACEPTADA remite al
   párrafo de los runs sin pasos o con el paso de ffmpeg roto: un run cancelado, sin pasos o roto
   antes de `make check` no es un resultado, se relanza, y no es «cualquier otro fallo».
3. **«Antes del tag» de RITUAL (`:297`), al día con D1.** Contradice a D1 (QUÉ NO CAMBIA lo permite
   en ese caso): el último tag cerrado es el de «Last Stable Commit» de `PROJECT_STATE.md`, que en
   ese punto todavía es el anterior, porque el registro del cierre en curso ya está en HISTORIA con el
   tag nuevo. Va en F1, con D1.
4. **D1, del final de «Last Stable Commit».** «Stable Main State» nombra dos tags; la skill toma el
   que va tras «tag» y cruza con «Last Stable Commit», que nombra uno.
5. **La entrada de D3 en `DECISIONES-DE-PROCESO.md`, con el formato de las demás**: «NACE AQUI»,
   Problema, Alternativas y Estado: ACTIVE, como las del 2026-10-21, 2026-10-27 y 2026-12-03.
6. **`CONTRATO-DE-RAMA.md` y D5.** No pide la CI de `fix/` ni dice «en verde»; gana una frase junto
   a la de G2: toda rama `trabajo/*` se empuja como `fix/` para su CI, y en ese run el contrato sí
   se comprueba (`_sin_prefijo`, `scripts/contrato_rama.py:219-238`; la línea `CONTRATO:` está en el
   log del run 48681843322) y G2 no.
7. **El test de D12** mira el cuerpo de RITUAL sin sus encabezados y sin lo que el propio RITUAL pone
   entre comillas angulares, para que un título viejo que RITUAL todavía se cite a sí mismo no haga
   pasar una cita rota; y falla si no encuentra ninguna cita (que el patrón no se quede sin casar
   nada). Lo admite tanto `RITUAL.md`, como `` `RITUAL.md` `` y `docs/runbooks/RITUAL.md` delante.
8. **Ninguna línea nueva de deuda.** Lo que esta rama descubre y no paga va a «Para la orden de
   cierre».

## 7. F1 · Lo viejo y lo que se contradice (D1, D2, D9, D10 y la primera deuda de D11)

- **D2, primero el test.** `tests/unit/test_revisor.py` gana un fragmento (con su comentario) en
  `test_las_instrucciones_tienen_los_dos_ejes_y_las_tres_gravedades`: «salvo
  `docs/validation/HOLDOUT-EXPOSICIONES.md`, que es del punto 3». Con `revisor.md` sin tocar,
  `uv run pytest tests/unit/test_revisor.py -q -k "dos_ejes"` dio (sin commitear el rojo):

  ```
  E           AssertionError: salvo `docs/validation/HOLDOUT-EXPOSICIONES.md`, que es del punto 3
  FAILED tests/unit/test_revisor.py::test_las_instrucciones_tienen_los_dos_ejes_y_las_tres_gravedades
  ```

  Después, `.claude/agents/revisor.md`: el punto 3 añade «un `git show`» a lo que nunca se usa, y el
  punto 7 exceptúa por su nombre el fichero («salvo `docs/validation/HOLDOUT-EXPOSICIONES.md`, que
  es del punto 3 y solo se mira como dice el punto 3»). El mismo pytest, entero: 57 en verde.
- **D1.** `.claude/skills/abrir-rama/SKILL.md`, paso 1: el último tag sale de «Stable Main State» y
  «Last Stable Commit» de `PROJECT_STATE.md` de `main`, `state check` contrasta el sha con que
  empieza «Last Stable Commit», y HISTORIA lo cruza por el primer `stable/` del tramo del último
  «# Registro de cierre · », con los tres comandos tal como se ejecutaron sobre `main` al abrir (su
  salida, en «1. La base»). Y, por H6 del auditor, `RITUAL.md`, «Antes del tag»: el último cerrado
  es el de «Last Stable Commit», porque en ese punto el último registro de HISTORIA ya es el del
  cierre en curso.
- **D9.** a) `RITUAL.md`, «Los pasos, con sus puertas»: «Una línea `!` por paso» pasa a «Hoy lo
  recorre Claude Code con `/cerrar-rama` (skill `cerrar-rama`): una llamada por paso, mirando la
  salida de cada una»; las líneas 5 y 18, sin tocar. b) Tras la puerta del SELLO del commit de
  estado, en prosa fuera del bloque: se lee también `PICO DE MEMORIA` antes del `rm make-check.log`.
  c) El punto 5 nombra la excepción `# Technical Debt REESCRITA` y remite a `docs/state/README.md`,
  que dice ahora «dos veces» (grabador-sin-bucle, 2026-12-08, y cierre-escrito, 2026-12-09, medido
  con `grep -n "^# Technical Debt REESCRITA"`) y que `# Technical Debt RESPONDIDA` existe una sola
  vez (`trabajo/respuestas-ftmo`, 2026-10-05, HISTORIA:4980) y no se usa para deudas nuevas.
- **D10.** `docs/adr/README.md`: una nota en prosa bajo la tabla sobre el 0087 y el 0095, con los
  números sueltos y ninguna fila nueva. El motivo del 0087, de `ACTIVAR-SESION-05-MOTOR.md:28`
  (el ADR que tendría S-15) y `docs/state/DEUDA.md:40`; el del 0095, de `LAMINAS-7B.md:13-15`; y
  `PREREGISTRO-INVENTARIO.md:12-15`, que los cita como saltados.
- **D11, primera deuda.** La línea 111 de `docs/state/DEUDA.md` sale (94 → 93 viñetas) y entra al
  final de HISTORIA bajo «# Technical Debt PAGADA · sale de docs/state/DEUDA.md en
  trabajo/textos-de-infraestructura (2026-12-11)», con su texto literal, su condición y su evidencia.
  La fecha es la del commit de F1, que cae pasada la medianoche.
- **La 23 de la 0.0, medida:** Claude Code dejó hacer Edit sobre `.claude/agents/revisor.md` y
  `.claude/skills/abrir-rama/SKILL.md`, y la guardia dejó lanzar suelto el pytest de
  `tests/unit/test_revisor.py` cambiado. CIERTA para F1; crear `docs/runbooks/LECTURA.md`, en F2.
- Antes del `make check`: los siete tests de texto de la 0.1 (y `test_historia.py` y
  `test_project_state_rutas.py`) en verde con el pytest suelto, y ningún CR en los ocho ficheros.
- La fila de HOLDOUT del 2026-12-11, con el mismo guion, ensayado otra vez en un clon desechable de
  `git worktree add` y comprobado con `git diff -U0` (una línea, la 302).
- **Desviación:** para poner esta sección detrás de «Decisiones de la sesión (sin parada)» usé un
  guion de la carpeta de trabajo (`mover_f1.py`) que reescribió este informe en el repo sin
  ensayarlo antes en un clon, contra `CLAUDE.md` («Ensayos aislados», 1). Solo toca este informe, que
  no estaba commiteado con esta sección; lo comprobé después con `grep -n "^## "` y `git diff --stat`.

## 8. F2 · La negativa y la lectura (D3 y D4)

F1 quedó en `683f3301` (su `make check`: 4270 passed, 6 xfailed, 0 failed, `SELLO` sobre el árbol
`abac1a23`, PICO 578 MiB).

- **D3, la regla entera en `CLAUDE.md`**, en la viñeta «Una guardia no se rodea», con las letras a)
  a f) del encargo y la remisión a la entrada que precisa. Y la citan, sin volver a describirla:
  - `fase-cero` (Limites): la viñeta deja de pedir una entrada para la Next Action y remite a la
    regla, con un resumen de sus salidas que no añade nada;
  - `entregar-rama` (Limites): «desde su terminal» pasa a la letra d), dicha como práctica de Aleks
    y no como hecho medido; el caso del `Makefile` se queda como caso particular de esa letra;
  - `cerrar-rama` (Limites): «**Una guardia no se rodea**» remite a la regla de `CLAUDE.md`;
  - `RITUAL.md`, el párrafo de la CI que no registra pasos: «si el clasificador negara alguno» remite
    a la regla y a su letra d;
  - `docs/runbooks/DECISIONES-DE-PROCESO.md` gana una entrada fechada el 2026-12-11, con el formato
    de las que nacen allí (NACE AQUI, Origen, Problema, Alternativas, Estado): precisa el punto 1 de
    la del 2026-10-21, que no se edita, y dice qué añade (c y d) y por qué decisión (D3).
  Los casos particulares del inventario 0.2 que no se tocan (la forma correcta de un comando negado
  en `abrir-rama`, `entregar-rama` y `RITUAL.md`) son la letra b) y no contradicen la regla.
- **D4, `docs/runbooks/LECTURA.md`, nuevo**, con su línea en `docs/runbooks/README.md` (solo esa:
  los dos runbooks que le faltan al README van a «Para la orden de cierre»). Lleva a) a f) del
  encargo. Sin la fecha de D4f (decisión 1 de la fase 0) y sin cifras: los únicos números son los
  de los ADR, el tramo de líneas de `test_puerta_holdout.py` y las líneas del encargo de
  `trabajo/lectura-rejilla-h4`. De la guardia solo dice que no cubre la lista, y lo atribuye a la
  deuda abierta que lo anota (`docs/state/DEUDA.md`, «HOLDOUT-EXPOSICIONES.md, ADR-0021,
  ADR-0037…»): esta rama no lo midió. Cómo llega a cada uno:
  - `CLAUDE.md`, «Por donde se empieza»: una frase antes de la lista, que la nombra como lo primero
    que se lee, sin renumerar;
  - `revisor.md` y `auditor-encargo.md`, «Antes de empezar»: la leen lo primero, antes que
    `CLAUDE.md`, y les vale además la LECTURA del encargo si se la pasan;
  - `fase-cero` (paso 2) y `entregar-rama` (paso 8): al subagente se le pasa además la LECTURA
    propia del encargo, copiada entera;
  - `auditor-encargo.md`, punto 3: sus búsquedas en HISTORIA, los informes y la hoja, como manda
    `LECTURA.md`.
- **La 23 de la 0.0, la otra mitad:** Claude Code dejó crear `docs/runbooks/LECTURA.md` (copiado de
  la carpeta de trabajo con `cp`) y editar con Edit las dos skills y los dos agentes de esta fase.
  CIERTA.

## 9. F3 · El cierre (D5, D6, D7, D12 y la segunda deuda de D11)

F2 quedó en `f96b92e0` (su `make check`: 4270 passed, 6 xfailed, 0 failed, `SELLO` sobre el árbol
`5abd255e`, PICO 581 MiB).

- **D12, primero el test, en verde sobre lo que había.** `tests/unit/test_skills.py` gana
  `problemas_de_las_citas_de_ritual` (función pura), `test_las_citas_de_ritual_existen` (sobre el
  repo real; falla también si el patrón no casa con ninguna cita), `test_una_cita_que_existe_pasa`
  (tres casos sobre `tmp_path`: sin tilde y sin el paréntesis del título, partida y en minúsculas, y
  una frase) y `test_una_cita_rota_falla` (cuatro casos: un título que no está, uno que no es el
  arranque, uno que solo cita el propio RITUAL y una frase que no está). Tres funciones de test más:
  2442 → 2445 en `PROJECT_STATE.md` (`uv run botsito state check`, OK). Con RITUAL todavía sin
  tocar: `uv run pytest tests/unit/test_skills.py -q`, todo en verde; `ruff check`, `ruff format
  --check` y `mypy` del fichero, limpios.
- **El rojo natural.** Cambié el encabezado de D5 antes de poner al día la cita de `cerrar-rama`, y
  `uv run pytest tests/unit/test_skills.py -q -k "citas_de_ritual_existen"` dio (sin commitear):

  ```
  E         Left contains one more item: '.claude/skills/cerrar-rama/SKILL.md:79: cita «Antes del merge: la CI de Linux, si la rama toca la plataforma» de RITUAL.md, que no esta'
  FAILED tests/unit/test_skills.py::test_las_citas_de_ritual_existen - Assertio...
  ```

  (las comillas angulares salieron como `�` en la consola cp1252). Es de regresión sobre el repo
  real; el rojo a propósito lo dan los siete casos de `tmp_path`.
- **D5, en `RITUAL.md`**, apartado «Antes del merge: la CI de Linux por `fix/<rama>`, en toda rama
  `trabajo/*`…» (conserva el arranque y el motivo histórico): toda rama `trabajo/*` se empuja como
  `fix/<rama>` y espera su run, toque o no la plataforma; la definición con nombre, **la CI de fix/
  ACEPTADA**, con lo medido en la 0.0, 9 (run 48681843322: `failure`, el único paso en rojo «Run make
  check», `1 failed, 4172 passed, 103 skipped`, ese test; el 40056337257 con 2); lo que ese run no
  prueba (`make` parado en `test`: ni `state`, ni `config`, ni `knowledge`, ni `sellar` en Linux);
  los runs cancelados, sin pasos o rotos en ffmpeg, que no son resultado (decisión 2 de la fase 0);
  y la puerta: el último commit anterior a la orden, los commits del cierre sin otro run salvo un
  PASO 1 que toque algo que se ejecuta. Al día también: el registro del cierre (los runs de
  `fix/<rama>` con sus fallos y si fueron ACEPTADA), y el borrado de `fix/<rama>` («si la rama se
  empujó así» pasa a «toda rama `trabajo/*` se empujó así», y su «con la CI en verde», que es la de
  `main`, dice ahora «la CI de `main`»: inventario 0.2). Los demás «en verde» no se tocan (D5): un
  primer borrador había precisado también «la CI de `main`» en el `git branch -d` de RITUAL y en el
  paso 8, el Artefacto y la description de `cerrar-rama`; lo vi antes de commitear, paré mi
  `make check` de F3 (TaskStop) y lo devolví a su texto de `main`. En `cerrar-rama`: la
  description (solo la CI de `fix/`), la entrada de `fix/<x>` y el paso 2, que cita el apartado
  por su arranque. En `entregar-rama`: la description, la introducción, la entrada (el
  run de `fix/<x>`, en lugar de «Si toca la plataforma»), los pasos 7, 8 y 9, el mensaje final y la
  Verificación; el id del test aceptado va sin comillas invertidas. En `CONTRATO-DE-RAMA.md`, junto a
  G2: en la CI de `fix/` el contrato sí se comprueba y G2 no (decisión 6 de la fase 0).
- **D6**: `RITUAL.md` («Trae SIEMPRE un PASO 1», y si una orden llega sin él no se empieza el cierre:
  se le dice a Aleks, que lo lleva al consultor) y su «si lo trajo» de la puerta de `git log`;
  `cerrar-rama`, Entradas («que la orden trae siempre»), el PASO 1 y el paso 1; `CONTRATO-DE-RAMA.md`,
  «La orden de cierre trae siempre un PASO 1».
- **D7**: `RITUAL.md` gana «### El mensaje final del cierre», la última sección de «Los pasos, con
  sus puertas», con lo de antes más el run cancelado o relanzado, el cierre interrumpido y retomado
  y las negativas posteriores al `chore(cierre)`; el párrafo de la CI que no registra pasos deja
  una remisión. `cerrar-rama`, Artefacto, cita la sección por su nombre (y lo guarda D12).
- **D11, segunda deuda**: la línea «En docs/runbooks/RITUAL.md, lo que tiene que decir el mensaje
  final…» (la 113 de `main`, 112 tras F1) sale de `docs/state/DEUDA.md` (93 → 92 viñetas) y entra al
  final de HISTORIA como PAGADA, con su texto literal, su condición y su evidencia.
- **Los bloques de código de RITUAL, intactos:** un guion de la carpeta de trabajo
  (`bloques_ritual.py`, solo lee y compara) da `bloques en main: 18 en la rama: 18 identicos: True`.
  Y `tests/unit/test_push_atomico.py`, `tests/unit/test_hooks_utf8.py` y
  `tests/unit/test_contrato_rama.py`, en verde con el pytest suelto.
- **Las citas de otra forma, repasadas a mano** (las que no ve D12): las que RITUAL se hace a sí
  mismo («La primera vez con la puerta», «Antes del merge: la fila de HOLDOUT del día», «La orden de
  cierre, como llega», «Antes del merge: la CI de Linux», «Antes del merge: el contrato sale de la
  rama» y el arranque en negrita «Si un run de la CI no registra ningún paso en diez minutos, o
  falla en el paso de ffmpeg», que no es un encabezado sino el arranque de un párrafo), la de
  `entregar-rama` entre paréntesis («Antes del merge: la CI de Linux») y las de `cerrar-rama` en
  «Cuando se ejecuta» y en el PASO 1 («La orden de cierre, como llega»): todas siguen existiendo.
  «Para la orden de cierre», en RITUAL, es la sección de otro informe, no de RITUAL.

### La tabla de coherencia

Lo que dice cada texto, tras F3, de los cuatro temas.

| Tema | `RITUAL.md` | `cerrar-rama` | `entregar-rama` | `CONTRATO-DE-RAMA.md` | `DECISIONES-DE-PROCESO.md` | `CLAUDE.md` |
|---|---|---|---|---|---|---|
| La CI de `fix/` | :126-170: toda rama `trabajo/*`; la definición «la CI de fix/ ACEPTADA»; lo que no prueba; la puerta, el último commit anterior a la orden; :222-225 (registro), :478-482 (borrado, con la CI de `main`) | :3, :39, :81-86: la CI de fix/ ACEPTADA del último commit, citando el apartado | :3, :10-11, :21, :99-113, :120, :127-128, :138: toda rama, ACEPTADA, sin «en verde» | :48-51: en `fix/` se comprueba el contrato y G2 no | no habla de ella | no habla de ella |
| El PASO 1 | :93-123: SIEMPRE; sin él, no se empieza el cierre; :295 | :38, :67-75, :79-80: SIEMPRE; sin él, no se empieza | no habla de él (no cierra) | :59: siempre | no habla de él | no habla de él (la regla de main remite a `cerrar-rama`) |
| El mensaje final del cierre | :487-505, la sección; :469-473, la remisión | :145-146: cita la sección | su mensaje final es el de la entrega, otra cosa | no habla de él | no habla de él | no habla de él |
| La negativa de la guardia | :466-468 (cita la regla, letra d); :498-499 (las posteriores al `chore(cierre)` van al mensaje final) | :47-48: cita la regla | :42-49: cita la regla; el `Makefile`, caso de la letra d; :79-82, la sección del informe (letra e) | no habla de ella | :28 (la del 2026-10-21, intacta) y :31 (la nueva, que la precisa) | :336-357: la regla entera, a) a f) |

Ningún par dice cosas distintas: donde un texto no habla de un tema, otro lo dice y él no lo
contradice. La 2026-10-21 de `DECISIONES-DE-PROCESO.md` sigue diciendo «PARADA» sin las letras c y
d, porque sus entradas no se editan; la del 2026-12-11, justo debajo, la precisa y lo dice.

## Negativas de la guardia

| # | Hora (`date`) | Comando | Lo que dijo la guardia | Lo que se hizo |
|---|---|---|---|---|
| 1 | 23:02:08 | un `awk` que contaba, sin imprimir texto, las barras de las líneas de la tabla de `HOLDOUT-EXPOSICIONES.md` | «`awk` con un programa fuera de la lista de lo admitido»; propone el guion con Write y su ejecución en otra llamada | la forma que propone: `filas_holdout.py` en la carpeta de trabajo (solo imprime números) y, para escribir la fila, `insertar_fila.py`, ensayado antes en un clon de `git worktree add` |
| 2 | 23:06:15 | `grep -n "^## \|^### " docs/plan/HOJA-DE-RUTA.md \| awk … \|\| true` | «ejecutar `true`: antes, en el mismo comando, va `grep …`» | renuncié a ese comando; el carril, con Read de sus líneas 794-952, que la LECTURA deja leer. El `\|\| true` era mío: CLAUDE.md, «Trampas medidas», ya lo dice |
| 3 | 23:06 (`date` siguiente: 23:06:31) | `F=".claude/skills …"; git grep … -- $F` | «el nombre de entorno `F` no esta en la lista cerrada» | la forma que propone: sin la variable, cada ruta literal. Lo dice CLAUDE.md, «Trampas medidas» |
| 4 | 23:10:08 | un guion de la carpeta de trabajo que cargaba `scripts/contrato_rama.py` con `importlib` y una ruta calculada | «la ruta del fichero que carga no se calcula»; propone una ruta LITERAL | la forma que propone: la ruta literal; medido (0.0, 22) |
| 5 | hacia las 23:26 (`date` siguiente: 23:27:03) | `git commit … && git log --oneline -1 && date …` | «ejecutar `date`: antes, en el mismo comando, va `git commit …`» | la forma que propone: el `date` en su propia llamada. Lo dice CLAUDE.md, «Trampas medidas» |
| 6 | hacia las 23:30 (`date` siguiente: 23:30:50) | `git add docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md && git status --short && uv run botsito knowledge validate > … 2>&1` | «ejecutar `botsito knowledge validate`: antes, en el mismo comando, va `git add …`» | la forma que propone: cada uno en su llamada. Lo dice CLAUDE.md, «Trampas medidas» |
| 7 | hacia las 23:56 (`date` siguiente: 23:56:32) | `git diff --stat && grep -c $'\r' <ocho ficheros>` | «el argumento `$'\r'` se construye al ejecutarse y este comando lee contenido» | la forma que propone para contar: un guion con Write (`contar_cr.py`, solo imprime el número de CR de cada fichero) en otra llamada. Ya lo dice la memoria de la sesión: CR se cuenta con Python |
| 8 | hacia las 01:12 del 2026-12-11 (`date` siguiente: 01:12:06) | `git add PROJECT_STATE.md && uv run botsito state check` | «ejecutar `botsito state check`: antes, en el mismo comando, va `git add PROJECT_STATE.md`» | la forma que propone: cada uno en su llamada. Lo dice CLAUDE.md, «Trampas medidas» |
| A | hacia las 23:12 (la hora, del auditor) | del auditor-encargo: un bucle `for f in …; do echo "$f $(grep -c …)"; done` | «el argumento `$f` se construye al ejecutarse…; rutas LITERALES» | el auditor siguió la forma propuesta: un `grep -c` con las rutas literales |

Las 1, 3, 5, 6, 7 y 8 son formas que `CLAUDE.md` ya da por negadas: errores míos, no falsos positivos de la
guardia. Ninguna es algo legítimo negado: no propongo ninguna línea de deuda por ellas.

Una nota del `git diff -U0` de la fila propia: la cabecera de su único trozo trae, como contexto, una
línea de prosa del fichero («Qué es cada cosa, en corto…»), no una fila: lo que ya dicen
`entregar-rama` («Limites») y el revisor (punto 3).

## Estado

EN CURSO: fase 0, F1, F2 y F3 hechas, sin parada; sigue la entrega.
