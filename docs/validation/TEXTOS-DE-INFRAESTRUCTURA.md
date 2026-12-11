# TEXTOS-DE-INFRAESTRUCTURA · Los textos de trabajo, una sola cosa y lo que de verdad se hace

> PLANTILLA: informe de la rama `trabajo/textos-de-infraestructura`. Estado: el de `## Estado`, al final. La base, la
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
`ingerir-sesion` y la hoja de ruta se declaran arriba. **Corregido tras el revisor (b1):** sí queda
una, `docs/runbooks/ERRORES-RECURRENTES.md:30`, que cita el encabezado viejo de RITUAL («Antes del
merge: la CI de Linux, si la rama toca la plataforma») y pide la CI de Linux «en verde». El encargo
no deja tocar ERRORES («sus filas son registro de cada rama»): se declara aquí y va a «Para la
orden de cierre», 4.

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

## 10. El encargo, punto por punto

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`; encargo copiado tal cual | Hecho | `28317b24`; `docs/encargos/trabajo-textos-de-infraestructura.md` |
| 2 | BASE comprobada con git antes del primer commit (main, origin, tag, CI 48701848727, ninguna otra rama; PS 10.116 bytes y 2442; DEUDA 94) | Hecho | «1. La base» |
| 3 | El último tag de la apertura, el de la BASE, con las comprobaciones del paso 1, dicho en el informe | Hecho | «1. La base» (los tres comandos de D1 sobre `main`) |
| 4 | CONTRATO: rama, riesgo, artefacto, tramo entre comillas, rutas permitidas y protegidas, comprobaciones | Hecho | `contrato.yaml`; `CONTRATO:` en cada `make-check.log` |
| 5 | Ampliar el contrato si hace falta otro texto | Hecho (no hizo falta) | `ingerir-sesion` y la hoja de ruta, declaradas en el 0.2 |
| 6 | QUÉ NO CAMBIA: ningún hook, `settings.json`, `ci.yml` ni `Makefile` | Hecho | `git diff --name-status main...HEAD` (lo ejecutó el revisor, su eje (b), 4): ninguno |
| 7 | QUÉ NO CAMBIA: ningún test borrado ni relajado; los dos solo ganan casos | Hecho | `test_revisor.py`, +1 fragmento; `test_skills.py`, +3 funciones y nada quitado |
| 8 | QUÉ NO CAMBIA: ningún bloque de código de RITUAL | Hecho | `bloques_ritual.py`: 18 y 18, idénticos (F3) |
| 9 | QUÉ NO CAMBIA: ningún ADR, la hoja, la Next Action, `src/`, `scripts/`, `knowledge/`, `mql5/` | Hecho | `git diff --stat`; `docs/adr/README.md` no es un ADR (0.0, 22) |
| 10 | DECISIONES: solo una entrada nueva | Hecho | F2; `:28` intacta |
| 11 | ERRORES-RECURRENTES sin tocar | Hecho | `git diff --stat` |
| 12 | Fuera: cierre preaprobado, «si un cierre se corta» (solo su sitio en el mensaje final), G.1/G.4, skills nuevas, plantilla | Hecho | D7 deja la viñeta del cierre interrumpido; nada más |
| 13 | El README de runbooks solo gana la línea de `LECTURA.md` | Hecho | F2; los dos que faltan, en «Para la orden de cierre» |
| 14 | LECTURA del encargo, para la sesión y los subagentes | Hecho | copiada entera al auditor y al revisor; «Lo que no pude medir» |
| 15 | D1 | Hecho | F1 (`683f3301`); `abrir-rama`, paso 1; RITUAL, «Antes del tag» |
| 16 | D2, con el rojo antes y el verde después | Hecho | F1; la salida, en «7. F1» |
| 17 | D3, la regla entera en `CLAUDE.md`, citada en los demás | Hecho | F2 (`f96b92e0`); tabla de coherencia |
| 18 | D3, la entrada nueva de DECISIONES | Hecho | F2 |
| 19 | D3, `entregar-rama` («desde su terminal» y el `Makefile`) y `fase-cero` (sin la entrada para la Next Action) | Hecho | F2 |
| 20 | D4, `LECTURA.md` (a a f) y su línea en el README | Hecho de otra forma | sin la fecha de D4f (desviación 1) |
| 21 | D4, cómo llega a cada uno (CLAUDE.md, los dos agentes, `fase-cero` paso 2, `entregar-rama` paso 8, el punto 3 del auditor) | Hecho | F2 |
| 22 | D5a, toda rama `trabajo/*` por `fix/`, el run que cuenta, los commits del cierre | Hecho | F3 (`9d3f77c7`); RITUAL, `cerrar-rama`, `entregar-rama` |
| 23 | D5b, la definición con nombre, medida, con lo que no prueba; nunca «en verde» de la CI de `fix/` | Hecho | F3; 0.0, 9 |
| 24 | D5, todas las menciones (inventario 0.2) y `CONTRATO-DE-RAMA.md` | Hecho | F3; tabla de coherencia |
| 25 | D5, el id del test sin comillas invertidas en skills y agentes | Hecho | `entregar-rama`, paso 7; `test_skills.py` en verde |
| 26 | D6 | Hecho | F3 |
| 27 | D7, con la remisión y la cita de `cerrar-rama` | Hecho | F3 |
| 28 | D9 a, b y c | Hecho | F1 |
| 29 | D10, nota en prosa, sin fila, números sueltos | Hecho | F1 |
| 30 | D11, la 111 sale en el commit de D2 y la 113 en el de D7; la 109 no se toca | Hecho | F1 y F3; las partes de la 109, en «Para la orden de cierre» |
| 31 | D11, ninguna línea nueva de deuda | Hecho | lo que esta rama ve, en «Para la orden de cierre», 4 |
| 32 | D12, con el patrón del fichero, el rojo natural guardado, las citas de otra forma repasadas | Hecho | F3 |
| 33 | FASE 0, un commit, sin parada, con «Decisiones de la sesión (sin parada)» | Hecho | `7b9c1812` |
| 34 | 0.0 (23), 0.1, 0.2, 0.3 y 0.4 | Hecho | secciones 2 a 6 |
| 35 | F1, F2 y F3, un commit cada una, con el orden de siempre | Hecho | `683f3301`, `f96b92e0` y `9d3f77c7` |
| 36 | La fila de HOLDOUT antes del primer `make check` de cada día | Hecho | 2026-12-10 (línea 301) y 2026-12-11 (línea 302), con `git diff -U0` |
| 37 | Las horas, con `date` | Hecho | «Negativas de la guardia» y cada hora del informe |
| 38 | Cada fichero en su ortografía (las skills, sin tildes) | Hecho | lo añadido a skills y agentes va sin tildes |
| 39 | ENTREGA: push como `fix/` y la CI de fix/ ACEPTADA | Parcial | la de `9d3f77c7`, ACEPTADA (§15); la del commit de la entrega, en el mensaje final (desviación 10) |
| 40 | ENTREGA: el revisor con la LECTURA entera, el `-U0` y el alcance; segunda pasada si se arregla algo | Hecho | §16: dos pasadas, y lo que se hizo con cada hallazgo |
| 41 | ENTREGA: las secciones del informe y la frase final | Hecho | este informe |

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
| 9 | hacia las 01:58 del 2026-12-11 (`date` siguiente: 01:58:50) | `grep -n "^#.*PARADA…" <informe>; python contar_cr.py …` | «ejecutar `python …contar_cr.py`: antes, en el mismo comando, va `grep -n …`» | la forma que propone: cada uno en su llamada (`grep -c`, que dio 0, y el guion, 0 CR en los seis ficheros). Lo dice CLAUDE.md, «Trampas medidas» |
| R | sin hora (el revisor no tomó `date`; su pasada fue entre las 01:43 y las 01:51 del 2026-12-11) | del revisor: un bucle `for c in 7b9c1812 683f3301 f96b92e0 9d3f77c7; do … git show --stat … $c …; done` | «el bucle `for` fija `c`, que no esta en la lista (`NOMBRES_DE_ENTORNO`)» | el revisor siguió la forma de `CLAUDE.md`, «Trampas medidas»: un solo `git show --stat` con los cuatro sha literales. Error suyo, no un falso positivo |
| A | hacia las 23:12 (la hora, del auditor) | del auditor-encargo: un bucle `for f in …; do echo "$f $(grep -c …)"; done` | «el argumento `$f` se construye al ejecutarse…; rutas LITERALES» | el auditor siguió la forma propuesta: un `grep -c` con las rutas literales |

Las 1, 3, 5, 6, 7, 8 y 9 son formas que `CLAUDE.md` ya da por negadas: errores míos, no falsos positivos de la
guardia. Ninguna es algo legítimo negado: no propongo ninguna línea de deuda por ellas.

Una nota del `git diff -U0` de la fila propia: la cabecera de su único trozo trae, como contexto, una
línea de prosa del fichero («Qué es cada cosa, en corto…»), no una fila: lo que ya dicen
`entregar-rama` («Limites») y el revisor (punto 3).

## 11. Desviaciones

1. **`LECTURA.md` sin la fecha de D4f** («la semana del» y un lunes de diciembre): D4 prohíbe en ese
   fichero toda fecha de un día de mercado, y esa lo es (auditor, 36). La fuente se dice por su
   rama: «la escribieron sus encargos desde D5 de `trabajo/cierre-escrito` y los que la siguieron».
2. **«Antes del tag» de RITUAL, cambiado** con D1 (auditor, H6): contradecía a D1, y el encargo deja
   cambiarlo en ese caso.
3. **D5b deja fuera los runs cancelados, sin pasos o rotos en ffmpeg**, que el propio RITUAL dice
   que no son resultado (auditor, H3).
4. **`CONTRATO-DE-RAMA.md` gana una frase de D5** que el encargo no pedía tal cual (en `fix/` el
   contrato sí se comprueba, y G2 no), porque D5 lo nombra entre las menciones y no tenía nada que
   cambiar (auditor, 40).
5. **Un guion escribió en el repo sin ensayo en clon** (`mover_f1.py`, solo sobre este informe, en
   F1); declarado allí.
6. **Cuatro «en verde» de más**, precisados como «la CI de `main`» en un borrador de F3 y devueltos a
   su texto antes del commit (F3): costó parar mi `make check` de F3 a los pocos minutos y
   relanzarlo.
7. **`entregar-rama` y `cerrar-rama` ya llevaban algunas tildes** (auditor, 56): se dejan; lo
   añadido va sin tildes.
8. **Horas de negativas sin `date` en el momento** (revisor, a2): la 3 y las 5 a 9 llevan la hora
   del `date` que tomé justo después (la 3 sin «hacia las», las demás con él); la del auditor y la del revisor, sin el suyo. Contra la
   letra e) que esta rama escribe y contra «Limites» de `entregar-rama`. No se puede rehacer.
9. **Tramos de informes que el encargo no nombra** (revisor, b3), contra su LECTURA («solo los
   tramos que este encargo nombra»): para D10 imprimí con `grep -n "0087"` tres líneas de
   `docs/validation/ACTIVAR-SESION-05-MOTOR.md` (28, 292 y 311; el motivo del 0087, que el encargo
   buscaba en `DEUDA.md:40`), y cité `docs/validation/GUARDIA-CI.md:883` desde el informe del
   auditor (0.0, 9). Y el revisor leyó `docs/validation/CIERRE-ESCRITO.md:625-642`, fuera de los
   puntos 4, 5 y 7 que el encargo nombra (su «Lo que no pude comprobar»). Ninguno es material del
   holdout ni de la lista de `LECTURA.md`: no van a `HOLDOUT-EXPOSICIONES.md`; se declaran aquí.
10. **El revisor, lanzado con el run de `fix/` en curso y el informe sin sus §15 y §16** (revisor,
    b4): `entregar-rama` pone la CI (paso 7) antes del revisor (paso 8). La CI de `9d3f77c7` salió
    ACEPTADA durante su pasada (§15); el run del último commit, el de la entrega, va al mensaje
    final.
11. **Sin tercera pasada del revisor** tras los arreglos de la segunda (§16): son de redacción, sobre
    los pasajes que la segunda ya miró; el encargo pide una pasada sobre el diff de lo arreglado tras
    la primera, y la tuvo.
12. **El informe del revisor, no del todo tal cual** (§16): sus dos listas «Comandos ejecutados» van
    resumidas por mí, entre paréntesis; el resto, literal.

## 12. Lo que no pude medir

- **Si la guardia cubre o no la lista de `LECTURA.md`.** `LECTURA.md` dice que la deuda abierta
  anota que no cubre parte de ella, y que el resto no se ha medido; medirlo era intentar abrir lo
  vetado, y eso no se hace.
- **Si esta rama es la siguiente según la hoja de ruta**: «Marcador» no se lee (LECTURA).
- **Qué ficheros lista `DEUDA-A-SU-FICHERO.md` en «Las menciones que no se persiguen»** (para la
  deuda 107): la LECTURA solo deja leer los tramos que el encargo nombra.
- **Cómo lanza Aleks un comando con «!»** (D3 d): es práctica suya, y se escribe así, no medida.

## 13. Para Aleks

- La regla ante una negativa está ahora en un solo sitio, `CLAUDE.md`, «Una guardia no se rodea». Su
  letra d) dice que un comando legítimo negado lo lanzas tú con «!», en el cuadro de Claude Code,
  con las rutas de Windows entre comillas: escrito como práctica tuya, no como hecho medido.
- Para esta rama no tienes que lanzar nada: el push a `fix/` pasó (15. La CI).

## 14. Para la orden de cierre

1. **La deuda «Del repaso de los cierres de F40f a F40j…»** (`docs/state/DEUDA.md:109`), parte por
   parte de lo que lista `CIERRE-ESCRITO.md`, «Para la orden de cierre»:
   - pagado aquí: 4, H8 (la CI de `fix/` en toda rama: D5a); 4, E3 (`PICO DE MEMORIA` en RITUAL:
     D9b); 4, E1 (la línea `!`: D9a); 5 (RESPONDIDA y REESCRITA: D9c); 7 (sin PASO 1, nadie copia la
     orden: D6, la orden trae siempre un PASO 1); y las dos decisiones que la línea dejaba al
     consultor (la CI de `fix/` en toda rama, y quién copia la orden sin PASO 1, que ya no se da);
   - tratado, sin ser lo que pedía: 4, «que una negativa resuelta de otra forma que la que propone
     la guardia sea PARADA»: D3 dice qué es rodear y qué no, y deja dos salidas;
   - sin pagar: 4, H3 (el plan de Aleks en el registro del cierre); 4, E6 y P6 (el revisor tras la
     CI, sin comprobación); 4, P5 (la lista de los guiones que escribieron en el repo, con su clon);
     4, que el auditor contraste con la guardia los comandos que el encargo manda ejecutar; 4,
     «fronteras y cifras» del revisor; 4, P10 (las citas de línea desplazadas).
   Qué se hace con la línea lo dice la orden.
2. **La entrada G.12 propuesta** para el «Carril: guardias y deuda», con la forma de G.11:

   ```
   ### G.12 · Los textos de trabajo, una sola cosa
   - **Refs:** —
   - **Qué es:** los textos con los que trabaja cada sesión dicen una sola cosa y lo que de verdad se hace: abrir-rama saca el último tag de PROJECT_STATE.md; el revisor mira HOLDOUT-EXPOSICIONES solo por su punto 3; la regla ante una negativa vive entera en CLAUDE.md; docs/runbooks/LECTURA.md fija lo que no se abre; toda rama trabajo/* pide la CI de fix/ ACEPTADA, definida en RITUAL; la orden de cierre trae siempre PASO 1; el mensaje final del cierre tiene sección propia (encargo de trabajo/textos-de-infraestructura, D1 a D12).
   - **Depende de:** nada.
   - **Quién:** la sesión, con el encargo del consultor.
   - **Hecho cuando:** RITUAL, cerrar-rama, entregar-rama, CONTRATO-DE-RAMA.md, DECISIONES-DE-PROCESO.md y CLAUDE.md dicen lo mismo de la CI de fix/, el PASO 1, el mensaje final y la negativa; test_skills.py vigila las citas de RITUAL; salen de DEUDA.md las deudas de los puntos 3 y 7 del revisor y del mensaje final.
   - **Estado:** HECHA (`trabajo/textos-de-infraestructura`, `stable/F40n-textos-de-infraestructura`; TEXTOS-DE-INFRAESTRUCTURA.md).
   ```
3. **Lo que el mapa de los diagnósticos propone y esta rama no hace** (`DIA-2026-12-10-INFRA`): que
   `state check` acepte `fix/`, la CI en `trabajo/**`, un test que asierte el fallo aceptado, una
   variable de entorno o renombrar en el runner (C1 a C5), y su parche de `test_cli.py`; una
   «LECTURA-COMUN» copiada por `abrir-rama` con una comprobación en `contrato_rama.py` (aquí,
   `LECTURA.md`, sin comprobación mecánica); la plantilla de encargo; los seis puntos nuevos del
   revisor y el parche del auditor; `test_informe_de_entrega.py`; y las skills de TERRENO-4. Donde
   el mapa y el encargo no dicen lo mismo (el nombre del fichero de lectura, y que se copie en cada
   rama), mandó el encargo.
4. **Lo que esta rama ve y no paga** (para que la orden decida si entra como deuda; no la anoto):
   - `CLAUDE.md` («Una prohibicion escrita aqui que no salga de un ADR se revisa contra el ADR»), el
     punto 2 del `auditor-encargo` y el paso 5 de `fase-cero` mandan contrastar cada regla con su
     ADR, y `LECTURA.md`, que no sale de un ADR, veta abrir ADR-0021 y ADR-0037: `LECTURA.md` lo
     resuelve para sí (el encargo dice qué sección, o se pregunta), pero esos tres textos no lo
     nombran (auditor, H5);
   - el punto 5 del `auditor-encargo` pide decir si la entrada de la rama «es la siguiente según la
     hoja de ruta», y `LECTURA.md` veta «Marcador»;
   - `docs/runbooks/README.md` no lista `ACTIVAR-A35-A44.md` ni `LAMINAS.md` (0.0, 19);
   - la remisión vieja a «PROJECT_STATE.md, Technical Debt» de la entrada del 2026-10-21 de
     `DECISIONES-DE-PROCESO.md` (`:28`), de la deuda 107, que esta rama no puede editar;
   - `docs/runbooks/ERRORES-RECURRENTES.md:30` (revisor, b1): su fila de errores conocidos cita el
     encabezado viejo de RITUAL y pide la CI de Linux «en verde»; el encargo no deja tocar ERRORES,
     y `test_skills.py` (D12) no lo recorre;
   - el caso del `Makefile` de `entregar-rama` (código cambiado en la rama) dice que lo lanza Aleks
     con «!» sin el paso previo por el consultor de la letra d) (revisor, b2): el encargo lo deja
     como caso particular y deja fuera los pendientes de G.1 sobre él;
   - la letra e) de `CLAUDE.md` dice «toda negativa» al informe, y RITUAL manda al mensaje final las
     posteriores al `chore(cierre)` (revisor, b6): no se contradicen en la práctica, pero e) no
     nombra esa excepción, y D3 dice que la regla dice «esto, y nada más».
5. **Medidas para el mensaje final**: `PROJECT_STATE.md` pesa 10.312 bytes en la rama (`wc -c`;
   10.116 en `main`); `docs/state/DEUDA.md` tiene 92 viñetas (`grep -c '^- '`; 94 en `main`).

## 15. La CI

Push de F3 (`9d3f77c7`) a las 01:41:58 del 2026-12-11 (`date`), con
`git push origin trabajo/textos-de-infraestructura:refs/heads/fix/textos-de-infraestructura`: el
clasificador no lo negó.

- **Run 48730345816**, `fix/textos-de-infraestructura`, headSha
  `9d3f77c7948001fb6e95bbf7a5a0cb7045784096`: `completed` / `failure`. El único paso en rojo, «Run
  make check» (ffmpeg, en verde). En `gh run view 48730345816 --log-failed`:
  `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo - AssertionError: assert 1 == 0`,
  `1 failed, 4180 passed, 103 skipped in 328.05s` y `make: *** [Makefile:51: test] Error 1`. Un solo
  fallo, el que causa el nombre `fix/`: **la CI de fix/ ACEPTADA** de `9d3f77c7`, según la
  definición que esta rama escribe en RITUAL. Ninguno cancelado ni relanzado.
- Tras F3, el commit de la entrega (este informe terminado y los arreglos del revisor) es el último
  de la rama: su run de `fix/` se empuja y se espera, y lo dice el mensaje final a Aleks, porque
  este informe no puede llevar el run de su propio commit (revisor, b4).
- **Run 48735226589** (añadida en el PASO 1 de la orden de cierre), `fix/textos-de-infraestructura`,
  headSha `e35f1ebc0b73be611333f240467158f5e915287c` (el commit de la entrega), `attempt` 1:
  `completed` / `failure`. El único paso en rojo, «Run make check» (ffmpeg, en verde). En
  `gh run view 48735226589 --log-failed`, una sola línea `FAILED` (`grep -c`: 1),
  `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo - AssertionError: assert 1 == 0`,
  y `1 failed, 4180 passed, 103 skipped in 452.71s (0:07:32)` y `make: *** [Makefile:51: test] Error 1`:
  **la CI de fix/ ACEPTADA** de `e35f1ebc`. Medido el 2026-12-11 tras recibir la orden.

## 16. El informe del revisor

### Lo que se hizo con los hallazgos del revisor

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | bloquea | No se puede deshacer: `mover_f1.py` ya escribió. Queda declarado (F1 y desviación 5) para que lo decida el consultor; la lección es la de siempre, y ya repetida: un guion que escribe en el repo, por corto que sea, va antes a un clon (`CLAUDE.md`, «Ensayos aislados», 1). Los arreglos de esta segunda vuelta se hicieron todos con Edit. |
| a2 | importa | Declarado (desviación 8); no se puede rehacer. |
| a3 | menor | Arreglado: la cabecera remite al `## Estado` final. |
| a4 | menor | Arreglado: `RITUAL.md` (el borrado de `fix/`) y `CONTRATO-DE-RAMA.md` (el PASO 1), cortadas; los bloques de RITUAL siguen idénticos a los de `main` (`bloques_ritual.py`: 18 y 18, `True`). |
| b1 | importa | Declarado: corregida la frase del inventario 0.2 (recuadro «Corregido tras el revisor») y llevado a «Para la orden de cierre», 4; ERRORES no se toca (encargo). |
| b2 | importa | Arreglado: `fase-cero` ya no resume la regla (solo la cita, entera); `entregar-rama`, tras la segunda pasada, tampoco la redescribe: remite a la letra d) de `CLAUDE.md` («dos salidas y ninguna mas … como dice esa letra»). El caso del `Makefile` se deja como lo pide el encargo y va a «Para la orden de cierre», 4. |
| b3 | importa | Declarado (desviación 9). |
| b4 | importa | Declarado (desviación 10); la CI de `9d3f77c7`, ACEPTADA (§15); el run del commit de la entrega, en el mensaje final. |
| b5 | menor | Arreglado: `LECTURA.md` dice ahora que la deuda anota que la guardia no cubre parte de la lista, y que el resto no se ha medido. |
| b6 | menor | Sin cambio: la letra e) es texto de D3 («dice esto, y nada más»); va a «Para la orden de cierre», 4. |
| b7 | menor | Arreglado: la fila 6 de «El encargo, punto por punto» remite al `git diff --name-status` del revisor. |

**Segunda pasada**, sobre el diff de estos arreglos (`git diff HEAD` de los seis ficheros): 0
bloquea, 2 importa, 4 menor. Lo que se hizo:

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado de verdad: el párrafo del PASO 1 de `CONTRATO-DE-RAMA.md` y la línea del borrado de `fix/` de RITUAL, recortados a menos de 100 columnas (la frase larga del contrato ya lo era en `main`). Los bloques de RITUAL, idénticos (`bloques_ritual.py`). |
| a2 | importa | Arreglado: «Lo que no pude medir», primera viñeta, dice lo que `LECTURA.md` dice ahora. |
| a3 | menor | Arreglado: la desviación 8 distingue la 3 (sin «hacia las») de las 5 a 8. |
| b1 | menor | Arreglado: `entregar-rama` ya no repite la letra d), la cita. |
| b2 | menor | Sin cambio: «aunque la guardia lo deje» es la frase del propio encargo (D4 b), concesiva, y la usan también `CLAUDE.md`, los dos agentes y el README de runbooks. |
| b3 | menor | Arreglado: las filas 5, 39 y 40 de «El encargo, punto por punto» usan el vocabulario de la skill. |

A lo que la segunda pasada no pudo comprobar: el comando de la desviación 9 fue
`grep -n "0087" docs/validation/ACTIVAR-SESION-05-MOTOR.md | cut -c1-200 | head -3`, así que imprimió
solo esas tres líneas. Y el revisor declara que, para comprobar §14.1, leyó
`docs/validation/CIERRE-ESCRITO.md:611-674` entera, más que los puntos 4, 5 y 7: se suma a la
desviación 9. No hubo tercera pasada: los arreglos de la segunda son de redacción, sobre los
mismos pasajes que ella miró.

### El informe, tal cual

Los dos, como los devolvió el subagente `revisor` (sin la línea de aviso que antepone el arnés de
Claude Code, que no es del revisor), **salvo sus listas «Comandos ejecutados»** (46 y 33 comandos
numerados), que resumo yo entre paréntesis por su tamaño: desviación 12. Ninguno cita un tramo no
citable: cero retiradas.

#### Primera pasada

## Informe del revisor · trabajo/textos-de-infraestructura · 2026-12-11

Base: `git merge-base main HEAD` = 00c493e5. Cinco commits (28317b24, 7b9c1812, 683f3301, f96b92e0, 9d3f77c7). Sin commitear: +138 líneas en `docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md`, que son las secciones 10 a 16 del informe.

### Eje (a) · Reglas de la casa
Resumen: 1 bloquea, 1 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | **bloquea** | Un guion que escribe se ejecutó sobre el repo real sin ensayarlo antes en un clon de `git worktree add`. Va contra `CLAUDE.md`, «Ensayos aislados», punto 1. El informe lo declara, pero declararlo no lo convierte en un ensayo hecho, y la regla no admite la excepción «solo toca el informe». Ya no se puede deshacer: lo decide el consultor, y queda como precedente repetido (también en `trabajo/puerta-antes-de-f26` y en `trabajo/copia-del-journal`). | `docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md:403-406` («usé un guion de la carpeta de trabajo (`mover_f1.py`) que reescribió este informe en el repo sin ensayarlo antes en un clon»); desviación 5 en `:608-609`. |
| a2 | importa | Cinco de las ocho negativas no tienen la hora tomada con `date` en el momento. Llevan «hacia las…», reconstruida desde el `date` siguiente. Esto incumple la letra e) que esta misma rama escribe en `CLAUDE.md` («Toda negativa se apunta en el momento… la hora (`date`)») y el Limites de `entregar-rama` («Sus horas salen de `date`… no de memoria ni estimadas»). Al auditor le pasa lo mismo: «devolvió su informe hacia las 23:12». | Informe `:581` (n.º 3), `:583-586` (n.º 5 a 8) y `:163-164`; `CLAUDE.md:354-355`; `.claude/skills/entregar-rama/SKILL.md:29-30`. |
| a3 | menor | El recuadro de cabecera del informe dice «PLANTILLA… Estado: EN CURSO». Si se queda así, contradice el `## Estado` final. | Informe `:3-7`. |
| a4 | menor | Quedan dos líneas sin cortar dentro de prosa reescrita: `RITUAL.md:481` («…con la CI de `main` en verde: `git push origin --delete fix/<rama>` (en») y la frase del PASO 1 de `CONTRATO-DE-RAMA.md` (`:59-60`). | `git diff main...HEAD -- docs/runbooks/RITUAL.md docs/runbooks/CONTRATO-DE-RAMA.md`. |

Comprobado sin hallazgos:
- **El contrato.** `uv run python scripts/contrato_rama.py` dio, tal cual:
  `CONTRATO: 23 ficheros dentro del contrato de trabajo/textos-de-infraestructura (riesgo medio, artefacto docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md, tramo 'Carril: guardias y deuda', 3 comprobaciones para el revisor)` / `G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-11 para trabajo/textos-de-infraestructura, estadiada`.
- **Comprobación 1.** `uv run botsito state check` dio «OK: rama 'trabajo/textos-de-infraestructura' - funcionalidad actual: …».
- **Comprobación 2.** El pytest de los siete ficheros terminó entero en verde (126 puntos, ninguna F ni E). La consola filtró la línea de resumen.
- **Comprobación 3.** `make check` escribe, así que no lo ejecuté. Su evidencia es `make-check.log` (01:41), con `4278 passed, 6 xfailed`, `SELLO: make check en verde sobre el arbol 4b4d2db933312aaf29d089d002af6e4d7aa3be6c` y `PICO DE MEMORIA de make check: 579 MiB en test`. `git rev-parse "9d3f77c7^{tree}"` da `4b4d2db9…`: el sello es el del árbol de F3. Los sellos de F1 y F2 solo los cuenta el informe (árboles `abac1a23` y `5abd255e`, que coinciden con `git rev-parse` de 683f3301 y f96b92e0).
- **Los trailers `Fuente:`.** La rama no toca `knowledge/spec` ni `knowledge/cases`: `git log … -- knowledge/spec knowledge/cases` sale vacío.
- **El holdout.** `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md` da dos filas, la 301 (2026-12-10) y la 302 (2026-12-11), las dos «Ninguna» exposición. No toca `knowledge/cases/holdout/`.
- **Los regímenes de cambio.** Ningún cambio en `knowledge/`, `data/manifests/` ni `corpus/`. `git diff --name-status` sobre las rutas protegidas solo da `M docs/adr/README.md`, que no es un ADR.
- **Ambigüedades, ADR, citas, regla 7.** No hay ambigüedades, ningún ADR cambiado, ninguna `cita` nueva ni ningún item de evidencia. El único `docs/validation/*.md` de `main` que cambia es HOLDOUT, exceptuado del punto 7.
- **Las cifras.** No aplica.
- **Los ensayos con guion.** La fila de HOLDOUT, escrita con guion, se ensayó en un clon de worktree (informe `:41-42` y `:401-402`).
- **Las citas del informe, contra su fuente.**
  - Run 48681843322: `failure`. Su `--log-failed` da el único `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, `1 failed, 4172 passed, 103 skipped` y `make: *** [Makefile:51: test] Error 1`. Objetivos medidos: desellar, contrato, lint, types, contracts y test; no aparecen state, config, knowledge ni sellar; la línea `CONTRATO:` sí sale.
  - Run 40056337257: `2 failed`, el aceptado y `test_guardia_ci.py::test_sin_la_regla_vuelve_lo_de_antes`.
  - HISTORIA:27262 y 27266-27267: la REESCRITA de cierre-escrito, por su «decisión 3».
  - `CIERRE-ESCRITO.md:643-673`: la lista de §14.1 casa parte por parte.

### Eje (b) · Encargo
Resumen: 0 bloquea, 4 importa, 3 menor. Requisitos: 30 hechos (uno, de otra forma y declarado), 6 parciales, 2 no hechos todavía (pendientes de la CI y del cierre del informe).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Abrir con `abrir-rama`, con el encargo tal cual | Hecho | 28317b24; `docs/encargos/trabajo-textos-de-infraestructura.md` |
| 2 | La BASE, comprobada con git | Hecho | informe §1 |
| 3 | El contrato, como lo da el encargo | Hecho | `contrato.yaml:1-42`, igual a las rutas y comprobaciones del encargo `:18-21` |
| 4 | Ningún hook, `settings.json`, `ci.yml` ni `Makefile` | Hecho | `git diff --name-status main...HEAD`: ninguno |
| 5 | Ningún test borrado ni relajado | Hecho | `git diff main...HEAD -- tests/unit/test_revisor.py tests/unit/test_skills.py`: solo líneas `+` |
| 6 | Ningún bloque de código de RITUAL cambia | Hecho | md5 de los bloques extraídos con `sed`: `8a8a18c4…` en `main` y en la rama; 36 líneas de apertura y cierre de bloque en los dos |
| 7 | Ningún ADR, hoja, Next Action, `src/`, `scripts/`, `knowledge/` ni `mql5/` | Hecho | name-status; en `PROJECT_STATE.md` solo cambian Branch, Feature, Tests y el Archivo 108 |
| 8 | DECISIONES gana solo una entrada nueva | Hecho | diff: +1 línea (`:31`) |
| 9 | ERRORES-RECURRENTES sin tocar | Hecho | name-status |
| 10 | El README de runbooks solo gana LECTURA | Hecho | diff: +3 líneas |
| 11 | Respetar la LECTURA del encargo | Parcial | ver b3 |
| 12 | D1 | Hecho | `abrir-rama/SKILL.md:49-64`; RITUAL, «Antes del tag» |
| 13 | D2, con el rojo y el verde | Hecho | `revisor.md` puntos 3 y 7; `test_revisor.py:93-95`; el rojo, en informe `:365-368` |
| 14 | D3, la regla en CLAUDE.md | Hecho | `CLAUDE.md:336-357` |
| 15 | D3, la entrada nueva de DECISIONES | Hecho | `DECISIONES-DE-PROCESO.md:31` |
| 16 | D3: los demás la citan sin redescribirla; entregar-rama dice lo de d); fase-cero sin la Next Action | Parcial | ver b2 |
| 17 | D4, LECTURA.md de a) a f) | Hecho de otra forma | sin la fecha de D4f; declarado (desviación 1) |
| 18 | D4, cómo llega a cada uno | Hecho | `CLAUDE.md:12-14`; `revisor.md` y `auditor-encargo.md`, «Antes de empezar»; `fase-cero` paso 2; `entregar-rama` paso 8; auditor punto 3 |
| 19 | D5a | Hecho | `RITUAL.md:128-130` y `:166-171`; `cerrar-rama:81-86` |
| 20 | D5b, la definición medida y lo que no prueba | Hecho | `RITUAL.md:141-158`; medida por mí, arriba |
| 21 | D5, todas las menciones | Parcial | ver b1 |
| 22 | D6 | Hecho | `RITUAL.md:95-106`; `cerrar-rama:38`, `:67-69` y `:79-80`; `CONTRATO-DE-RAMA.md:59` |
| 23 | D7 | Hecho | `RITUAL.md:470-473` (la remisión) y `:487-505` (la sección); `cerrar-rama:145-146` |
| 24 | D9 a, b y c | Hecho | `RITUAL.md:89-91`, `:409-410` y `:255-257`; `docs/state/README.md:132-140` |
| 25 | D10 | Hecho | `docs/adr/README.md:108-114`: números sueltos, ninguna fila nueva |
| 26 | D11 | Hecho | DEUDA −2 líneas (la 111 en 683f3301 y la 113 en 9d3f77c7); HISTORIA `:27953` y `:27967`; la 109 intacta |
| 27 | D12, con el rojo natural | Hecho | `test_skills.py:178-280`; el rojo, en informe `:463-466` |
| 28 | Fase 0: un commit, sin parada, con su título | Hecho | 7b9c1812; `grep -n "^#"`: ninguna cabecera con PARADA ni «Lo que necesito que decidas»; por qué no paró, en `:323-330` |
| 29 | Las secciones 0.0 a 0.4 | Hecho | informe §2-§6 |
| 30 | F1, F2 y F3, un commit cada una | Hecho | `git show --stat` de los tres commits. F1 llevó además el «Antes del tag» de D1 (declarado); F2 tocó `cerrar-rama` por D3 |
| 31 | La fila de HOLDOUT de cada día | Hecho | filas 301 y 302 |
| 32 | Las horas, con `date` | Parcial | eje (a), a2 |
| 33 | La ortografía de cada fichero | Hecho | `git diff … .claude/skills .claude/agents \| grep "^+" \| grep "[áéíóúñ…]"`: vacío |
| 34 | La tabla de coherencia de F3 | Hecho | informe `:514-527`; sus números de línea, comprobados |
| 35 | ENTREGA: push a `fix/` y la CI de fix/ ACEPTADA | No hecho todavía | `gh run view 48730345816`: `in_progress` sobre 9d3f77c7 |
| 36 | ENTREGA: el revisor, con el informe terminado | Parcial | ver b4 |
| 37 | ENTREGA: todas las secciones del informe | Parcial | §15, §16 y Estado, pendientes (`PENDIENTE_CI`, `PENDIENTE_REVISOR`, «EN CURSO») |
| 38 | La frase final | No hecho todavía | informe `:690` |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | Fuera del contrato queda una mención viva que sigue diciendo lo viejo y que el informe no declara. La tabla de errores conocidos de `ERRORES-RECURRENTES.md` cita el encabezado viejo de RITUAL y pide la CI «en verde». El informe afirma lo contrario (`:136-137`: «Fuera del contrato no queda ninguna mención viva que contradiga lo que esta rama escribe»). El encargo prohíbe tocar ERRORES («sus filas son registro»), así que tocaba declararla, como manda la 0.2 («Una mención viva fuera del contrato… se declara»), y llevarla a «Para la orden de cierre». El test de D12 no la ve, porque no recorre ERRORES. | `sed -n 30p docs/runbooks/ERRORES-RECURRENTES.md`: «La regla de `RITUAL.md`, «Antes del merge: la CI de Linux, si la rama toca la plataforma»: se empuja la rama como `fix/<rama>` y se espera la CI de Linux en verde ANTES del merge». `git grep -l "si la rama toca la plataforma"` fuera de `docs/validation` y de HISTORIA: solo ERRORES y el encargo. |
| b2 | importa | D3 pide que los demás textos citen la regla «sin volver a describirla con otras palabras». `fase-cero` la resume, y su resumen es más estrecho que la regla: «la forma propuesta, si la hay» deja fuera la letra b) («o la que CLAUDE.md o una skill dan»), y no dice ni el «!» ni «Lo que no pude medir». El informe lo llama «un resumen… que no añade nada» (`:415-416`), sin declararlo como desviación. `entregar-rama`, a la que D3 sí manda decir lo de d), deja fuera de d) la cláusula «cuando lo negado es un guion nuevo o cambiado en la rama, antes lo ve el consultor». Y su caso del `Makefile` (código cambiado en la rama) dice que lo lanza Aleks con «!», sin ese paso previo. | `.claude/skills/fase-cero/SKILL.md:45-49`; `.claude/skills/entregar-rama/SKILL.md:42-49`; `CLAUDE.md:349-353` (la letra d entera). |
| b3 | importa | Se leyeron tramos de informes de `docs/validation/` que el encargo no nombra, contra su LECTURA («De los informes de docs/validation/, solo los tramos que este encargo nombra»), y no se declaró. El encargo nombra, para D10, PREREGISTRO-INVENTARIO 12-15, LAMINAS-7B 14 y DEUDA:40; no ACTIVAR-SESION-05-MOTOR ni GUARDIA-CI. Por el recuento, el contenido es inocuo (`grep -c "ids-inexistentes" docs/validation/ACTIVAR-SESION-05-MOTOR.md` = 9). La falta es de proceso. | Informe `:389-390` («El motivo del 0087, de `ACTIVAR-SESION-05-MOTOR.md:28`») y `:59` («`docs/validation/GUARDIA-CI.md:883`»); el nombre del primero también queda en `docs/adr/README.md:111`. |
| b4 | importa | El revisor se lanza con el run de `fix/` en curso y el informe sin terminar (§15, §16 y Estado), y con el informe sin commitear. La ENTREGA pide «Revisor, con el informe terminado», y `entregar-rama` pone la CI (paso 7) antes del revisor (paso 8). Además, cuando se commiteen las secciones 10 a 16, ese commit será el último de la rama: D5a y el paso 9 de `entregar-rama` le piden su propia CI de fix/ ACEPTADA, y el run 48730345816 (sobre 9d3f77c7) ya no será el que cuenta. Hay que declararlo y repetir la CI sobre el commit final. | `gh run view 48730345816 --json status,…`: `"status":"in_progress"`, headSha `9d3f77c7…`; `git status --short`: ` M docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md`; `entregar-rama/SKILL.md:99-120`; encargo `:140-141`. |
| b5 | menor | Alcance 4. LECTURA.md afirma de la guardia una sola cosa: «la guardia de Claude Code no cubre esta lista». La cita (la deuda de `DEUDA.md:105`) solo nombra HOLDOUT-EXPOSICIONES, ADR-0021, ADR-0037, `libro.py` y «varios tests», no la lista entera (0036, 0041, 0043, 0092, 0099, `meses_reservados.yaml`, `ambiguedades.yaml`, la hoja, HISTORIA). La frase la dicta D4f y el informe la da por no medida (`:618-619`). La cabecera de `guardia.py` (`:10-27`, leída) no protege ninguno de esos ficheros, lo que la sostiene por lectura y no por medida. La regla de D3 en CLAUDE.md no afirma nada de la guardia sin medir: «como lo lanza es práctica de Aleks». | `docs/runbooks/LECTURA.md:4-6`; `docs/state/DEUDA.md:105`. |
| b6 | menor | Alcance 3, un matiz de coherencia. La letra e) de CLAUDE.md dice que «toda negativa» va a «Negativas de la guardia» del informe. RITUAL (D7) manda las posteriores al `chore(cierre)` al mensaje final, porque el informe ya está en `main`. No se contradicen en la práctica, pero e) no nombra esa excepción. | `CLAUDE.md:354-355`; `RITUAL.md:498-500`. |
| b7 | menor | La fila 6 de «El encargo, punto por punto» remite su evidencia a «15. La CI», que está pendiente y no es donde va un `git diff --stat`. | Informe `:538`. |

Resultado del alcance pedido:
1. **Tests, hooks, `settings.json` y bloques de RITUAL**: ningún test relajado; ningún hook ni `settings.json` cambiado; los bloques de RITUAL, idénticos a los de `main` (md5).
2. **El inventario 0.2**: todo lo que nombra está tratado (`git grep` de lo viejo en los ficheros del contrato solo da menciones nuevas o históricas). Queda, fuera del contrato, `ERRORES-RECURRENTES.md:30` (b1).
3. **Coherencia de los cuatro temas**: sobre la CI de fix/, el PASO 1 y el mensaje final, los textos dicen lo mismo. Sobre la negativa, fase-cero y entregar-rama la redescriben de forma incompleta (b2), más el matiz de b6.
4. **Lo que se afirma de la guardia**: ver b5.
5. **Fechas y cifras en LECTURA.md**: `grep "[0-9]" docs/runbooks/LECTURA.md` solo da números de ADR, de línea, la etiqueta `-U0` y «F40k a F40m». Ninguna fecha ni cifra de resultados.

### Lo que no pude comprobar
- **`make check`**: escribe, así que no lo ejecuté. Lo sustituyen `make-check.log` y `git rev-parse 9d3f77c7^{tree}` (arriba).
- **La CI de fix/ de esta rama**: el run 48730345816 sigue `in_progress`, y no sé si será ACEPTADA. Tampoco existe todavía el run del commit que llevará las secciones 10 a 16.
- **Que el guion `mover_f1.py` solo tocara el informe**: no está en el repo, y solo lo dice el informe.
- **Que la fila de cada día fuera antes del primer `make check` de ese día**: G2 solo lo exige al sellar, y no hay log de los `make check` anteriores.
- **Si la guardia cubre o no la lista de LECTURA.md**: medirlo exigiría intentar abrir lo vetado. Solo leí la cabecera de `guardia.py`.
- **El contenido de `ACTIVAR-SESION-05-MOTOR.md:28` y `GUARDIA-CI.md:883`**: no los abrí (LECTURA); solo los conté.
- **Una exposición mía, sin consecuencias, que la sesión debe apuntar**: al comprobar §14.1 leí `docs/validation/CIERRE-ESCRITO.md:625-674`. Las líneas 625-642 (el final de su punto 2 y la entrada G.11, su punto 3) quedan fuera de lo que el encargo nombra («Para la orden de cierre», 4 y 5, y el 7 de la deuda). No hay fechas de mercado ni cifras de resultados.
- **Una negativa de la guardia, mía**, para «Negativas de la guardia». Hora sin `date`: es la de antes de mi primer `git show --stat` (no tomé `date`). Comando: `for c in 7b9c1812 683f3301 f96b92e0 9d3f77c7; do …; git show --stat … $c …; done`. La guardia dijo «el bucle `for` fija `c`, que no esta en la lista (`NOMBRES_DE_ENTORNO`)». Lo que hice: seguí la forma de `CLAUDE.md`, «Trampas medidas», con un solo `git show --stat` y los cuatro sha literales. Fue error mío, no un falso positivo.

### Comandos ejecutados
(46 comandos, de la lectura de `docs/runbooks/LECTURA.md` a los `grep -n` de «Una guardia no se rodea» y «Negativas de la guardia» en CLAUDE.md, las skills, RITUAL y DECISIONES-DE-PROCESO.md; la lista entera, en la transcripción de la sesión. Entre ellos: `uv run python scripts/contrato_rama.py`, `uv run botsito state check`, el pytest de los siete ficheros del contrato, el md5 de los bloques de RITUAL en `main` y en la rama, `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`, `gh run view` de los runs 48681843322, 48730345816 y 40056337257, y un bucle `for` NEGADO por la guardia.)

Ficheros clave: `docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md`, `docs/runbooks/ERRORES-RECURRENTES.md` (línea 30), `.claude/skills/fase-cero/SKILL.md`, `.claude/skills/entregar-rama/SKILL.md`, `docs/runbooks/LECTURA.md`, `CLAUDE.md`.

#### Segunda pasada

## Informe del revisor · trabajo/textos-de-infraestructura (segunda pasada, solo el diff sin commitear sobre 9d3f77c7) · 2026-12-11

Ámbito: `git diff HEAD` de los seis ficheros (`fase-cero`, `entregar-rama`, `LECTURA.md`, `RITUAL.md`, `CONTRATO-DE-RAMA.md` y el informe, §10 a §16 y la cabecera). La guardia no me negó nada en esta pasada. `date` al empezar a medir la CI: 01:53:42 -0500.

### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 2 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | §16, fila a4, dice «Arreglado: … cortadas», y el diff no lo sostiene. En CONTRATO-DE-RAMA.md el desbordamiento solo se ha movido de sitio: dos líneas largas pasan a ser una aún más larga. En RITUAL, lo largo pasa de una línea a la siguiente. | `awk 'length'` en la rama: `CONTRATO-DE-RAMA.md:61: 199` (en HEAD, `:60: 157` y `:61: 135`); `RITUAL.md:482: 124` (en HEAD, `:481: 121`). Texto del informe: «`RITUAL.md` (el borrado de `fix/`) y `CONTRATO-DE-RAMA.md` (el PASO 1), cortadas». |
| a2 | importa | §12, primera viñeta: no se puso al día con el arreglo b5. Atribuye a LECTURA.md una frase que LECTURA.md ya no dice. | `TEXTOS-DE-INFRAESTRUCTURA.md:637`: «`LECTURA.md` dice que no la cubre y lo atribuye a la deuda». Frente a `LECTURA.md:4-7`: «que la guardia de Claude Code no cubre parte de esta lista lo anota la deuda abierta …; para el resto no se ha medido». |
| a3 | menor | La desviación 8 dice que las negativas «3 y 5 a 8 llevan "hacia las"», pero la 3 no lo lleva. | `TEXTOS-DE-INFRAESTRUCTURA.md:585`: «23:06 (`date` siguiente: 23:06:31)», sin «hacia las». |

Comprobado sin hallazgos:
- `uv run python scripts/contrato_rama.py` da exit 0: «CONTRATO: 23 ficheros dentro del contrato … 3 comprobaciones para el revisor» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-11 para trabajo/textos-de-infraestructura, estadiada».
- Los bloques de código de RITUAL son idénticos a los de `main` y a los de HEAD. Lo comprobé con un `diff` del contenido entre vallas, extraído con `awk` (salida: BLOQUES_IGUALES_A_MAIN y BLOQUES_IGUALES_A_HEAD). Hay 36 líneas de valla en cada lado, es decir 18 bloques.
- Ningún test se ha relajado. El diff sin commitear no toca `tests/`. Contra `main`: `git diff main -- tests/ | grep -c '^-[^-]'` da 0, y `test_skills.py` gana 3 `def test_`.
- `uv run pytest tests/unit/test_skills.py tests/unit/test_revisor.py -q` pasa sin ningún fallo (81 puntos). `tests/unit/test_push_atomico.py` sale con exit 0; lo pasé porque la línea de `git push origin --delete` de RITUAL se ha movido.
- `git diff HEAD --check` da exit 0. `git ls-files --eol` dice `w/lf` en los seis ficheros: no se ha colado ningún CRLF.
- Las citas del informe que comprobé contra su fuente son correctas:
  - `ERRORES-RECURRENTES.md:30` (b1) cita de verdad el encabezado viejo y la CI «en verde».
  - `DEUDA.md:109` es la línea «Del repaso…».
  - `DEUDA.md:40` es la del ADR 0087.
  - La deuda que cita LECTURA.md existe: `DEUDA.md:105`.
  - §14.5 cuadra: PS mide 10312 bytes en la rama y 10116 en `main`; DEUDA tiene 92 viñetas en la rama y 94 en `main`.
  - §14.1 cuadra, parte por parte, con `CIERRE-ESCRITO.md` «Para la orden de cierre», puntos 4, 5 y 7.
- HOLDOUT: solo miré las cabeceras de trozo y las columnas de fecha y rama de las filas propias. Hay un trozo, `@@ -300,0 +301,2 @@`, con las filas 301 (2026-12-10) y 302 (2026-12-11). Esto confirma la fila 36 de §10.

### Eje (b) · Encargo
Resumen: 0 bloquea, 0 importa, 3 menor. Requisitos: 7 hechos, 2 parciales, 0 no hechos.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | D3: `fase-cero` cita la regla sin volver a describirla | Hecho | `fase-cero/SKILL.md:45-46`: «vale la regla de `CLAUDE.md` con ese nombre, entera (letras a) a f)); aqui no se repite». |
| 2 | D3: `entregar-rama` dice lo de la letra d) | Hecho (con b1) | `entregar-rama/SKILL.md:42-48` frente a `CLAUDE.md:348-353`. Están el consultor antes que un guion nuevo y «Lo que no pude medir». |
| 3 | D3/D4: LECTURA.md no afirma de la guardia nada sin medir | Parcial (b2) | El cuerpo está corregido (`LECTURA.md:4-7`); el título sigue igual (b2). |
| 4 | D4: LECTURA.md sin fechas de días de mercado ni cifras de resultados | Hecho | El fichero entero (59 líneas) no tiene ninguna fecha. Los únicos números son de ADR, de línea (39-119, 29-31) y de tag (F40k-F40m). |
| 5 | QUÉ NO CAMBIA: los bloques de código de RITUAL | Hecho | Diff con `awk` contra `main`: son iguales. |
| 6 | QUÉ NO CAMBIA: ningún test relajado | Hecho | Ver eje (a). |
| 7 | ENTREGA: CI de fix/ ACEPTADA del último commit | Parcial, declarado | Run 48730345816: `{"conclusion":"failure","headBranch":"fix/textos-de-infraestructura","headSha":"9d3f77c7948001fb6e95bbf7a5a0cb7045784096","status":"completed"}`. En `--log-failed`: `FAILED tests/unit/test_cli.py::test_state_check_ok_on_real_repo - AssertionError: assert 1 == 0` y `1 failed, 4180 passed, 103 skipped in 328.05s`. Solo falla «Run make check»; ffmpeg sale `success`; `attempt` 1; es el único run de esa rama. Así que §15 es exacta y cumple la definición de `RITUAL.md:141-151`. El run del commit de la entrega todavía no existe: está declarado en la desviación 10 y en §15, y se deja para el mensaje final. |
| 8 | ENTREGA: segunda pasada sobre el diff de los arreglos | Hecho | Este informe. |
| 9 | ENTREGA: las secciones del informe, con su estado | Hecho | Encabezados en las líneas 533, 579, 601, 635, 644, 651, 708, 725 y 749; `## Estado` dice EN CURSO, lo que corresponde mientras la entrega no ha terminado. |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | menor | `entregar-rama` repite la letra d) con otras palabras y le faltan tres piezas: «y ninguna mas» (que solo hay esas dos salidas), «de lo que sigue» y «de la herramienta». El encargo pide a la vez «pasa a decir lo de d)» y «la citan sin volver a describirla». | `CLAUDE.md:348`: «hay dos salidas y ninguna mas: renunciar a lo negado, cuando es una medida de la que no depende nada de lo que sigue». Frente a `entregar-rama/SKILL.md:44`: «se renuncia a una medida de la que no depende nada (y se apunta en …)». |
| b2 | menor | El título de LECTURA.md sigue afirmando que la guardia deja abrir toda la lista, mientras que el cuerpo arreglado dice que para el resto no se ha medido. | `LECTURA.md:1`: «lo que no se abre aunque la guardia lo deje»; `LECTURA.md:6-7`: «para el resto no se ha medido». |
| b3 | menor | La tabla «El encargo, punto por punto» usa estados que no están en el vocabulario de la skill (Hecho / Parcial / No hecho / Hecho de otra forma). | `entregar-rama/SKILL.md:64`. En el informe: fila 5 «No hizo falta», filas 39 y 40 «ver «15. La CI»» y «ver «16…»» con la evidencia vacía (`TEXTOS-DE-INFRAESTRUCTURA.md`, filas 5, 39 y 40 de §10). |

Desviaciones (punto 5): la 8, la 9 y la 10 dicen qué pasó y por qué. La 10 queda sostenida por la CI medida arriba.

### Lo que no pude comprobar
- La desviación 9 dice que «imprimí con `grep -n "0087"` tres líneas (28, 292 y 311)». En el fichero hay 9 líneas con «0087»: lo comprobé con `grep -c`, que da 9, y con `grep -n | cut -d: -f1`, que da 28, 292, 311, 336, 341, 676, 785, 819 y 1170. Las tres citadas son las tres primeras, y eso encaja con una salida recortada. Pero no veo el comando de la sesión, así que no puedo afirmar ni negar que imprimiera solo tres. No abrí ninguna de esas líneas.
- La hora de la primera pasada del revisor que da la fila R (entre 01:43 y 01:51) no está tomada con `date`. Solo es coherente con el log del run, que termina a las 06:47:58Z, es decir 01:47:58 en -0500.
- Para comprobar §14.1 leí `CIERRE-ESCRITO.md:611-674` (la sección «Para la orden de cierre» entera). Eso incluye los puntos 1-3 y 6, además de los 4, 5 y 7 que nombra la deuda de `DEUDA.md:109`. No hay ahí material del holdout ni de la lista de LECTURA. Lo declaro por la LECTURA del encargo («solo los tramos que este encargo nombra»).
- No ejecuté `make check`, porque escribe. Su evidencia para el estado sin commitear todavía no existe: estos arreglos no están commiteados.

### Comandos ejecutados
(33 comandos: de la lectura de `docs/runbooks/LECTURA.md` y `git diff HEAD` de los seis ficheros a los `grep -n` de «Negativas de la guardia» y «no se rodea»; entre ellos, el `diff` de los bloques de RITUAL contra `main` y HEAD, el pytest de `test_skills.py`, `test_revisor.py` y `test_push_atomico.py`, `gh run view 48730345816`, `git diff HEAD --check`, `git ls-files --eol` y `uv run python scripts/contrato_rama.py`; la lista entera, en la transcripción de la sesión.)

## Revisión del consultor y orden de cierre (2026-12-11)

Dada por Aleks, recibida a las 10:00:31 de Lima (`date`). Copiada tal cual, como cita; la misma
copia está al final del encargo.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> ORDEN DE CIERRE de Aleks para trabajo/textos-de-infraestructura, tras la revisión del consultor (2026-12-11; la hora de recepción la pones tú con date), pasada por su auditor independiente. Tag: stable/F40n-textos-de-infraestructura. Esta orden NO cierra por sí sola: haces el PASO 1, me lo dices, y el cierre empieza cuando Aleks escriba /cerrar-rama solo en una línea.
>
> VEREDICTO DEL CONSULTOR
> Revisado e35f1ebc en fix/textos-de-infraestructura contra main 00c493e5, en el clon del consultor y por su auditor. La rama toca solo rutas de su contrato: cuatro skills, los dos agentes, CLAUDE.md, RITUAL.md, LECTURA.md (nuevo), CONTRATO-DE-RAMA.md, DECISIONES-DE-PROCESO.md (una entrada nueva), los README de docs/runbooks, docs/state y docs/adr, DEUDA.md, los dos tests, el encargo, el informe, las filas del día, el Archivo 108, PROJECT_STATE.md y contrato.yaml. Ningún hook, ni settings.json, ni el Makefile, ni .github/, ni src/, scripts/, knowledge/, mql5/ ni ningún ADR. Los 18 bloques de código de RITUAL.md son idénticos a los de main (comparados por el consultor). Leídos los textos nuevos enteros: dicen lo que pedían D1 a D12. La rama se cierra.
>
> ANTES DE EMPEZAR (si algo no cuadra, te detienes y me lo dices)
> - La rama puesta es trabajo/textos-de-infraestructura, y de ella lees docs/runbooks/RITUAL.md, docs/runbooks/LECTURA.md y la skill cerrar-rama: es el primer cierre que usa los textos que esta rama escribió.
> - git status --short vacío; HEAD empieza por e35f1ebc; git rev-parse main origin/main da 00c493e5 las dos veces; git log --oneline main..HEAD da 6 commits.
> - El tag stable/F40n-textos-de-infraestructura no existe ni en local ni en origin.
> - La fila de HOLDOUT del día: si la rama ya tiene la del día en que hagas el PASO 1, no escribes otra; si no, entra en el propio PASO 1. Y si el chore(cierre) cae en un día distinto del PASO 1, la suya va antes, en su commit propio, como manda RITUAL.
> - Vale docs/runbooks/LECTURA.md de la rama para todo el cierre, y la LECTURA del encargo. De docs/plan/HOJA-DE-RUTA.md, solo el «Carril: guardias y deuda».
> - Al copiar esta orden al informe, ninguna cabecera (línea que empiece por #) puede llevar la palabra de la parada en mayúsculas. Usa solo las cabeceras que te doy abajo.
>
> PASO 1 · Commit previo en la rama, sellado
> 1. Copia esta orden TAL CUAL al final de docs/encargos/trabajo-textos-de-infraestructura.md, bajo «## Orden de cierre (2026-12-11)», y TAL CUAL en docs/validation/TEXTOS-DE-INFRAESTRUCTURA.md, antes de «## Estado», bajo «## Revisión del consultor y orden de cierre (2026-12-11)». En las copias, el cuerpo de la orden va como cita (líneas con «> »), sin cabeceras dentro. Hazlo con Edit: ningún guion que escriba en el repo.
> 2. Comprueba con gh el run 48735226589: que es sobre e35f1ebc y que es la CI de fix/ ACEPTADA como la define el RITUAL de la rama (un solo FAILED, tests/unit/test_cli.py::test_state_check_ok_on_real_repo, contado en el log de fallos). Si falla otro, te detienes. En el informe, «15. La CI» gana una viñeta con ese run y lo que mediste, marcada «(añadida en el PASO 1 de la orden de cierre)».
> 3. En el informe, «## Estado» conserva lo que dice y gana una frase: «Revisada por el consultor; orden de cierre recibida el 2026-12-11.»
> 4. En docs/state/README.md, la frase que empieza por «HISTORIA lo usa dos veces:» y acaba en «da dos encabezados).» deja de llevar la cuenta, que este cierre dejaría vieja (decisión 6a). Pasa a decir, y nada más: «Los cierres que la han usado se listan con `grep -n "^# Technical Debt REESCRITA" docs/state/HISTORIA.md`.» El resto del párrafo no cambia.
> 5. git add de los tres ficheros (el encargo, el informe y docs/state/README.md; y HOLDOUT-EXPOSICIONES.md si hizo falta la fila) → make check > make-check.log 2>&1 → lee el log → commit: docs(textos-de-infraestructura): la revisión del consultor y la orden de cierre.
> 6. No hay otro push a fix/: lo dice ya el RITUAL de la rama («Antes del merge: la CI de Linux», la puerta), porque este PASO 1 no toca nada que se ejecute.
> 7. Dime «PASO 1 terminado», el sha, el recuento de make check y el run comprobado. Y espera.
>
> HALLAZGOS DEL CONSULTOR (van al registro y a la fila de ERRORES-RECURRENTES)
> C1 · importa · error del consultor en el encargo; lo vio el auditor-encargo (afirmación 31). D4 decía que tests/unit/test_push_atomico.py impide cualquier git push en un bloque de cualquier runbook; solo lo exige a RITUAL.md, y a los demás les niega el push de main o de un tag sin --atomic. Venía de adoptar una frase del auditor del consultor sin leer la segunda función del test. Es la misma lección de C1 de trabajo/lectura-rejilla-h4, repetida a la rama siguiente: lo que trae un auditor se relee en la fuente antes de copiarlo a un encargo. No llegó a ningún texto: la sesión no lo escribió.
> C2 · menor · error del consultor en el encargo; lo vio el auditor-encargo (36). D4 prohibía en LECTURA.md toda fecha de un día de mercado y D4f mandaba escribir una. La sesión lo resolvió nombrando la rama en vez de la fecha (desviación 1).
> C3 · menor · error del consultor en la 0.0 (afirmación 21): la frase de la cabecera de DECISIONES-DE-PROCESO.md está en las líneas 10-11, no 9-10.
> C4 · importa · error del consultor, fuera de la rama. El traspaso entre dos chats del consultor llevó como hallazgo pendiente «falta la fila del 0095 en el índice de ADR», que el propio consultor había descartado ese día; añadir la fila habría roto tests/unit/test_adr.py. Se recomprobó antes de escribir el encargo y D10 pidió una nota en prosa. Lección: lo que se descarta se quita del buzón el mismo día; un traspaso no arrastra hallazgos sin su veredicto.
> C5 · menor · del consultor, fuera de la rama. Anunció a Aleks que esta rama llevaría «qué se hace si un cierre se corta» y lo sacó tras su auditoría (la tabla de estados tenía estados sin fila y filas que no se distinguían). Se le dijo a Aleks al entregar el encargo; entra como deuda (decisión 6).
> C6 · menor · hallazgo del consultor que el revisor no vio. El cruce del último tag que abrir-rama hace desde esta rama (el primer «stable/» del tramo del último registro de cierre) da por hecho que el registro nombra su tag antes que ningún otro, y RITUAL (lo que lleva el registro) no lo pide. Los ocho últimos registros lo cumplen. Lección para el revisor: cuando un texto nuevo depende del formato de otro, se busca qué texto fija ese formato. Entra en la deuda (decisión 6), y el registro de este cierre lo cumple (PASO 2).
> C7 · menor, cuatro veces · defectos del encargo que vio el auditor-encargo y que la sesión resolvió con una desviación o una decisión suya: D5b chocaba con el párrafo de RITUAL sobre los runs que no son resultado (H3, desviación 3); «Antes del tag» contradecía a D1 (H6, desviación 2); D3 no daba el formato de una entrada de DECISIONES-DE-PROCESO.md (H2); y D5 nombraba CONTRATO-DE-RAMA.md entre las menciones sin que tuviera nada que cambiar (afirmación 40, desviación 4). Lección para el consultor: una definición nueva se contrasta con todos los párrafos del mismo runbook que hablan de lo mismo, no solo con el que sustituye.
> C8 · de la sesión, declaradas por ella o vistas por su revisor (no cuentan como hallazgos del consultor): mover_f1.py reescribió el informe en el repo sin ensayo en un clon (bloquea del revisor, desviación 5; el revisor nombra dos precedentes, trabajo/puerta-antes-de-f26 y trabajo/copia-del-journal); horas de negativas tomadas después y no en el momento (desviación 8); lecturas fuera de los tramos del encargo, de la sesión y de su revisor (desviación 9); el revisor lanzado con el run en curso (desviación 10); y once negativas de la guardia, nueve de la sesión, una de su revisor y una del auditor-encargo, con lo que el informe dice de cada una en «Negativas de la guardia» (de siete de las nueve, que eran formas que CLAUDE.md ya da por negadas).
> Recuento de la 0.0 para la serie: 23 afirmaciones; 21 CIERTAS, una con MATIZ (la 21) y la 23 medida en F1 y F2; ninguna FALSA. Fuera de la 0.0 llegaron a la sesión seis errores del consultor (C1, C2 y los cuatro de C7).
>
> DECISIONES DEL CONSULTOR
> 1. Desviaciones 1, 2, 3 y 4, aprobadas: LECTURA.md sin la fecha; «Antes del tag» de RITUAL cambiado con D1; la definición de la CI de fix/ ACEPTADA deja fuera los runs cancelados, sin pasos o rotos en ffmpeg; y la frase de CONTRATO-DE-RAMA.md sobre el contrato y G2 en fix/.
> 2. Desviación 5 (mover_f1.py): no se deshace nada. Lo único que tocó es el informe, y el consultor lo ha leído entero como quedó. Va a la fila de ERRORES-RECURRENTES como tercera repetición; la parte P5 de la deuda «Del repaso de los cierres…» sigue abierta por esto.
> 3. Desviaciones 6 a 12: bastan como están declaradas; la 12 (las listas de comandos del revisor, resumidas) se acepta por esta vez. La 9 no es una exposición: ni docs/validation/ACTIVAR-SESION-05-MOTOR.md, ni GUARDIA-CI.md, ni CIERRE-ESCRITO.md son material del holdout ni están en la lista de LECTURA.md. La 11, aprobada: no hace falta tercera pasada.
> 4. Next Action: no cambia. PROJECT_STATE.md no entra en el chore(cierre).
> 5. Hoja de ruta, un cambio y nada más: entra la entrada G.12 tal cual la propones en «Para la orden de cierre», 2, al final del «Carril: guardias y deuda», detrás de G.11 y antes del encabezado del carril siguiente.
> 6. Deuda, en el chore(cierre):
>    a) La línea que empieza por «Del repaso de los cierres de F40f a F40j…» se REESCRIBE en su sitio, por esta orden (la excepción declarada de docs/state/README.md). Su texto de antes va literal a HISTORIA, con el motivo (esta rama pagó parte y decidió otra parte de otra forma, con D3) y esta decisión, bajo «# Technical Debt REESCRITA · excepción declarada en trabajo/textos-de-infraestructura (<fecha del día>)», con la forma del bloque de trabajo/cierre-escrito y, como él, al final de HISTORIA y delante del registro del cierre. La línea nueva es exactamente esta:
> - Del repaso de los cierres de F40f a F40j queda sin escribir, de lo que lista CIERRE-ESCRITO.md, «Para la orden de cierre», 4: H3 (el plan de Aleks en el registro del cierre); E6 y P6 (el revisor tras la CI, sin comprobación); P5 (la lista de los guiones que escribieron en el repo, con su clon); que el auditor contraste con la guardia los comandos que el encargo manda ejecutar; «fronteras y cifras» del revisor; y P10 (las citas de línea desplazadas). Lo demás lo pagó trabajo/textos-de-infraestructura, o lo decidió de otra forma con su D3 (TEXTOS-DE-INFRAESTRUCTURA.md, «Para la orden de cierre», 1). Dueño: la próxima rama de guardias.
>    b) Entran dos líneas nuevas al final de docs/state/DEUDA.md, en este orden y exactamente estas:
> - Qué se hace si un cierre se corta (la sesión muere entre el PASO 1 y el borrado final) no está escrito en docs/runbooks/RITUAL.md ni en las skills cerrar-rama y retomar-rama; el precedente, según el consultor y sin rastro en ningún informe, es el cierre de trabajo/copia-del-journal, cortado por un reinicio de la máquina y retomado midiendo primero y con un /cerrar-rama nuevo de Aleks. Salió del encargo de trabajo/textos-de-infraestructura (docs/encargos/trabajo-textos-de-infraestructura.md, «QUÉ NO CAMBIA») porque, según el consultor, su tabla de estados pide un ensayo en un git clone (C5 de su orden de cierre). Dueño: la próxima rama de textos de infraestructura.
> - De trabajo/textos-de-infraestructura queda sin resolver lo que lista TEXTOS-DE-INFRAESTRUCTURA.md, «Para la orden de cierre», 4: entre ello, que CLAUDE.md, el auditor-encargo y fase-cero mandan contrastar cada regla con su ADR y docs/runbooks/LECTURA.md veta abrir algunos; que el auditor-encargo tiene que decir si la rama es la siguiente de la hoja y LECTURA.md veta «Marcador»; que docs/runbooks/README.md no lista dos runbooks; y que docs/runbooks/ERRORES-RECURRENTES.md cita el encabezado viejo de RITUAL y pide la CI de Linux «en verde». Y, del consultor y de su auditor: docs/runbooks/LECTURA.md veta como suelo knowledge/spec/ambiguedades.yaml, que CLAUDE.md («Ambiguedades»), docs/runbooks/AMBIGUEDADES.md y la skill activar-sesion mandan abrir, así que hasta resolverlo cada encargo que lo necesite levanta ese veto nombrándolo; la letra a) de «Una guardia no se rodea» no dice quién rodea, y leída al pie de la letra choca con su letra d); el cruce del último tag de la skill abrir-rama da por hechos tres formatos que RITUAL no fija (que el registro de cierre nombra su tag antes que ningún otro, y cómo acaban «Stable Main State» y «Last Stable Commit»); el test de las citas de RITUAL de tests/unit/test_skills.py no recorre ERRORES-RECURRENTES.md, LECTURA.md ni DECISIONES-DE-PROCESO.md y da por buena una cita corta; y ningún texto dice dónde queda el run de fix/ del commit de la entrega, que el informe no puede llevar. Dueño: la próxima rama de textos de infraestructura.
>    DEUDA.md queda en 94 viñetas (92 más las dos nuevas). Ninguna otra línea sale ni cambia.
> 7. Las filas de HOLDOUT de la rama se quedan con «No». Esta orden no declara ninguna exposición del consultor ni de sus auditores.
> 8. Lo que «Para la orden de cierre», 3, dice del mapa de los diagnósticos no cambia nada en este cierre: lo recogen los encargos de las ramas siguientes.
>
> PASO 2 · El cierre (solo tras el /cerrar-rama de Aleks), siguiendo RITUAL.md y cerrar-rama de la rama
> chore(cierre): sale el contrato y entra el registro en HISTORIA, con:
> - git rm contrato.yaml;
> - docs/state/HISTORIA.md: al final, el registro del cierre con la forma del de trabajo/lectura-rejilla-h4, que nombra stable/F40n-textos-de-infraestructura antes que cualquier otro «stable/» (C6): la orden, el tag con stable/F40n-textos-de-infraestructura^{commit}, lo hecho por fase con sus sha, los dos runs de la CI de fix/ (48730345816 sobre 9d3f77c7, la CI de fix/ ACEPTADA según el informe, y 48735226589 sobre e35f1ebc, con lo que midió el PASO 1.2), las dos pasadas del revisor, las doce desviaciones, las filas de HOLDOUT de la rama por su fecha, C1 a C8 y las decisiones 1 a 8. Y el bloque REESCRITA de la decisión 6a, donde test_historia.py lo admita;
> - docs/runbooks/ERRORES-RECURRENTES.md: la fila de la rama, como dice «Como se rellena»: con el modelo del revisor leído de su fichero; las dos pasadas con sus recuentos, leídos del informe; lo que vio el auditor-encargo y era del consultor: C1, C2 y los cuatro de C7; C3, del consultor en la 0.0; C4 y C5, del consultor y fuera de la rama; C6, del consultor y no visto por el revisor; C8 no cuenta. En total, del consultor: 0 bloquea, 2 importa (C1 y C4) y 8 menor (C2, C3, C5, C6 y los cuatro de C7). Las lecciones de C1, C4, C6 y C7; y el recuento de la 0.0. Al contar C4, el número del ADR va suelto, sin el prefijo con guion. Solo la fila: su línea 30 no se toca (es de la deuda nueva);
> - docs/plan/HOJA-DE-RUTA.md: la entrada G.12 de la decisión 5;
> - docs/state/DEUDA.md: la decisión 6.
> Puerta: git status --short da D contrato.yaml y M en HISTORIA, ERRORES-RECURRENTES, HOJA-DE-RUTA y DEUDA.md, las cinco en la primera columna, y nada más; make check sella. Si test_deuda.py, test_project_state_rutas.py, test_historia.py, test_hoja_de_ruta.py o test_documentos_vivos.py (este, en tests/contract) fallan por lo que mandan las decisiones 5 y 6, te detienes con el mensaje del test: no reescribas nada por tu cuenta.
> git log --oneline main..trabajo/textos-de-infraestructura tiene que dar 8 commits (los 6 de la entrega, el PASO 1 y el chore(cierre)); 9 si hizo falta un commit con la fila de otro día.
>
> Merge --no-ff con este mensaje:
> merge trabajo/textos-de-infraestructura: los textos de trabajo dicen una sola cosa (último tag, revisor, negativa de la guardia, LECTURA.md, la CI de fix/ ACEPTADA, PASO 1 siempre, mensaje final)
> Tag anotado stable/F40n-textos-de-infraestructura con este mensaje:
> F40n · los textos de trabajo, una sola cosa
>
> Commit de estado en main: SOLO la cabecera de PROJECT_STATE.md (Current Branch main; Current Feature; Stable Main State con el merge, el tag, «sobre stable/F40m-lectura-rejilla-h4 (ca46624f)» y el informe; Last Stable Commit, que acaba en «· tag stable/F40n-textos-de-infraestructura», como lo lee abrir-rama desde esta rama). Ni la Next Action, ni Tests Currently Passing, ni Change Log, ni Completed Features, ni DEUDA.md. Mensaje: docs(state): trabajo/textos-de-infraestructura, cerrada en main (stable/F40n-textos-de-infraestructura).
> make check sellado, push atómico de main y el tag en un solo comando (Aleks elige «1. Yes»), CI de main en verde, y solo entonces se borran la rama local y fix/textos-de-infraestructura en origin.
>
> MENSAJE FINAL
> El que manda RITUAL.md de la rama, «El mensaje final del cierre», entero (las viñetas de DEUDA.md tienen que ser 94), y dos cosas más que pide esta orden: el sha del merge; y lo que no casó de RITUAL, cerrar-rama o LECTURA.md al usarlos por primera vez, aunque sea menor.

## Estado

LISTA PARA REVISIÓN: fase 0 (`7b9c1812`), F1 (`683f3301`), F2 (`f96b92e0`) y F3 (`9d3f77c7`) hechas,
sin parada; la CI de fix/ ACEPTADA de `9d3f77c7` (run 48730345816); el revisor, en dos pasadas, con
lo que se hizo con cada hallazgo; el commit de la entrega, que trae este informe terminado y los
arreglos del revisor, con su propio run de `fix/`, que dice el mensaje final. La rama no cierra ni
crea el tag: espera la orden de cierre de Aleks. Revisada por el consultor; orden de cierre recibida el 2026-12-11.

Rama lista para revisión, NO cerrada.
