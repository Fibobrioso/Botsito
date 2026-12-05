# Master Development Plan · Botsito

> **NOTA (2026-10-10, rama `trabajo/hoja-de-ruta`).** El ORDEN y el ESTADO vivos del trabajo están en
> `docs/plan/HOJA-DE-RUTA.md`, que un test cuadra con la Next Action de `PROJECT_STATE.md`. Este plan
> no se mantiene desde el 2026-09-16: §A sigue siendo la definición de cada funcionalidad (F01-F35,
> que la hoja de ruta cita como `F:Fnn` con su estado medido), y **§E queda como historia**. Desde
> F16 los tags `stable/F16..F37` son un contador, no la funcionalidad del plan con ese número. El
> cuerpo no se toca.
>
> **NOTA (2026-10-18, rama `trabajo/plataforma-adelantada`, ADR-0082).** El principio de §0
> «Validacion de fidelidad (F26) antes de cualquier MQL5» queda enmendado: la validación de
> fidelidad (F26) precede a todo lo que decida operaciones en vivo (F29, F30 y lo de F31-F32 que
> dependa de ellos); la capa de plataforma de ADR-0082, que nunca decide una operación, puede ir
> antes. Esa capa vive en el EA de MQL5 y adelanta, antes de F26: de F28, los parámetros de firma,
> bróker, instrumento y ejecución, el perfil de cuenta y el calendario de cierres, generados (la
> parte de estrategia espera); de F31, las órdenes idempotentes, el veto de la firma salvo RN-032,
> el journal y la reconstrucción del estado al arrancar; y de F33, el pre-vuelo. Su orden vive en
> el tramo R6a de `docs/plan/HOJA-DE-RUTA.md`.
>
> **NOTA (2026-11-07, rama `trabajo/metodo-fidelidad-rentabilidad`, ADR-0092).** La condición
> necesaria para todo lo que decida operaciones en vivo es la RENTABILIDAD pre-registrada de
> ADR-0092 (§3), medida una vez sobre meses que el bot no ha visto (§5), y no F26: la fidelidad, por
> operación y por criterios, es la herramienta de construcción, y F26 queda como diagnóstico que se
> informa en el memorando. F27 (sensibilidad y ventaja, DSR, N declarado) sigue, y F35 sigue
> dependiendo de ella y siendo el memorando y la decisión humana. La fila de F30 (que depende de
> F26) y la del pre-registro en §H las actualiza G. El cuerpo no se toca.
>
> **NOTA (2026-11-19, rama `trabajo/preregistro`, ADR-0096).** El pre-registro vive en
> `docs/validation/PREREGISTRO.md`, relleno con ADR-0096: la rentabilidad de ADR-0092, copiada sin
> cambiar una cifra (el hash de la spec lo escribe la rama de la medida, con el procedimiento de
> ADR-0096 §5); y F26 como DIAGNÓSTICO, con la referencia de ADR-0043 y la regla de las 36 unidades
> efectivas, que se mide sobre el mes limpio (febrero de 2026, grabado con vídeo y voz) y no sobre
> `holdout-1`, que sigue cerrada mientras ese mes esté pendiente. Kappa, paridad y DSR de §H se
> pre-registran cada uno en la rama de su funcionalidad (kappa, la sesión que etiquete; paridad, F30
> y F32; DSR, F27), antes de su primera medida. Esta NOTA es la actualización que la de ADR-0092
> encargaba a G para la fila de F30 y la del pre-registro en §H: ninguna fila cambia.
>
> **NOTA (2026-11-24, rama `trabajo/puente-techo`, ADR-0099).** F17 deja de ser solo un grabador de
> ticks y spread (hoy está PARCIAL: existe el guion de medición de la demo, con siete observaciones de
> deslizamiento, ADR-0090 §7, y no el grabador): ADR-0099 §5 le añade la medida de las órdenes stop
> (un guion que las coloca y registra el nivel, el tick que dispara y el llenado), porque un grabador
> que no coloca órdenes no mide el deslizamiento que ADR-0092 §4 pide, y pone delante medir y exportar
> el historial de ticks reales que el servidor de la demo ya sirve. La fila de F17 no se toca.

Version Markdown del plan (la version completa con detalle de cada funcionalidad esta en
`MASTER_PLAN.html`, instantanea congelada del 2026-09-03; este Markdown manda cuando difieren). Deriva del informe de investigacion
`docs/research/2026-09-03-del-corpus-al-bot.html` y no redefine el metodo: lo convierte en
funcionalidades, ramas, tests y criterios de aceptacion.

Las letras de las secciones (0, B, A, D, E, F, G, H) siguen la numeracion del HTML original para
que las citas cruzadas (`seccion H`, `orden E`) valgan en ambos; no hay seccion C.

## 0 · Principios

- Una funcionalidad = una rama `feature/F##-nombre` = un `FUNCTIONALITY VALIDATION REPORT` = un
  merge `--no-ff` tras validacion del usuario. `main` siempre estable, etiquetado `stable/F##`.
- Regimenes de contenido: evidencia inmutable; feedback del trader solo-anadir; especificacion
  y casos versionados citando evidencia o feedback; manifiestos de datos, de transcripcion y de
  fotogramas inmutables (ADR-0005, ADR-0007, ADR-0008).
- `domain/` puro (sin IO, reloj ni MetaTrader), impuesto por import-linter y test AST.
- Causalidad en tipos y tests; parametros congelados por argumento, nunca optimizados.
- Validacion de fidelidad (F26) antes de cualquier MQL5.
- Sesion nueva de IA: `PROJECT_STATE.md` → brief de la funcionalidad actual → sus ficheros.
- Cambios de arquitectura solo via ARCHITECTURE CHANGE PROPOSAL y ADR.

## 0 bis · Quien decide que (escrito el 2026-09-12)

Hasta hoy el plan solo conocia dos papeles, "usuario" y "trader", y la palabra **consultor** no
aparecia ni una vez pese a ser quien mas decide. Esta tabla no inventa nada: recoge lo que se venia
haciendo, y lo hace comprobable.

| Objeto | Quien decide | Que lo sostiene |
|---|---|---|
| parametro de `categoria: estrategia` | el **trader** | un `ev-*` o un `fb-*` (ADR-0004) |
| parametro de entorno (instrumento, broker, prop_firm, ejecucion) | el **consultor** | un `ADR-NNNN` en `fuente` (ADR-0004) |
| regla construida sobre un parametro de entorno | el **consultor** | campo `decision` en la regla, y `knowledge validate` lo exige (ADR-0016) |
| una ambiguedad que es juicio del trader | el **trader** | `estado: RESUELTA` con un registro `RESOLVE_UNKNOWN` cuyo objetivo sea la ambiguedad; hay guardia desde el 2026-09-12 |
| una ambiguedad de alcance, metodo o herramienta | el **consultor** | `estado: DECIDIDA` con `decision: ADR-NNNN` y `decidida_el` (ADR-0022, 2026-09-12). Tres guardias: el ADR existe, el ADR **nombra** la ambiguedad, y no vale sobre una `bloqueante` ni sobre una que sostenga el default de un parametro. **A-15 y A-16 siguen ABIERTA**: el mecanismo esta, falta el ADR que las cierre, y mientras tanto entran en el cuestionario de la sesion siguiente |
| el reparto de particiones, el alcance de una fase, el metodo | el **consultor** | un ADR. Reparticionar es legitimo mientras no exista ningun `LABEL_CASE`; despues, no |
| validar una rama y ordenar el merge | el **usuario** | el tag `stable/F##`. Los comandos sobre `main` los ejecuta el, no el agente |

Corolario que ya costo dinero una vez (ADR-0016): cuando el consultor decide algo que el trader no
dijo, **se declara**. Una regla que dice mas que su `literal` lleva `decision`; un registro que
refiere una respuesta en vez de transcribirla lo dice en `registrado_por`.

## B · Estructura del repositorio

| Ruta | Responsabilidad |
|---|---|
| `PROJECT_STATE.md` | memoria operativa |
| `docs/plan/` | este plan y `features/F##-*.md` (briefs) |
| `docs/adr/` | decisiones con estado ACTIVE / SUPERSEDED |
| `docs/validation/` | informes de validacion por rama, informes de fidelidad |
| `docs/spec/` | especificacion legible GENERADA (F13) |
| `docs/runbooks/` | operacion demo/real (F33) |
| `knowledge/corpus` | manifiesto con hash y huecos (F03); glosario del ASR y manifiestos inmutables de transcripcion (F04); obligatorios y manifiestos inmutables de fotogramas (F05) |
| `knowledge/evidence` | `EvidenceItem` inmutables (F06); cita verificada contra la cruda o el fotograma, `_temas.yaml`, `_contradicciones.yaml` (F07, ADR-0009) |
| `knowledge/_proposals` | propuestas de evidencia con prompt, modelo, contexto, salida sellada y decision humana (F07, ADR-0009); manual y versionado |
| `knowledge/feedback` | `FeedbackRecord` solo-anadir (F09) |
| `knowledge/spec` | `parametros.yaml` (F02, ADR-0002/0004), `strategy_spec.yaml`, glosario (F11) |
| `knowledge/cases/{dev,holdout/1,holdout/2,holdout/3,fixtures}` | casos ejecutables; tres particiones reservadas ilegibles para spec/domain (F14) |
| `knowledge/cases/kit` | kit de elicitacion (F10, ADR-0011): config, mapa de parametros, dias vistos y un paquete por sesion (cuestionario, ventanas, particiones commiteadas antes de la sesion, hoja del trader) |
| `src/botsito/{corpus,evidence,retrieval,feedback,spec,cases,data,domain,engine,validation,viewer,mql5bridge}` | paquete Python; ver docstring de cada subpaquete (`retrieval`: busqueda de desarrollo, F08, ADR-0010) |
| `mql5/` | EA, includes (Params.mqh generado), RunCases, tester (fase 6) |
| `tests/{unit,contract,integration,golden,regression,differential}` | por capa de validacion |
| `scripts/`, `config/` | operaciones puntuales; settings sin secretos |
| `corpus/`, `data/` | gitignored; solo manifiestos con hash entran en git |

## A · Fases y funcionalidades

| Id | Rama | Objetivo | Depende de | Pruebas clave | Aceptacion |
|---|---|---|---|---|---|
| **Fase 0 · Fundamentos** | | | | | |
| F01 | `feature/F01-project-scaffold` | Andamiaje y contratos | — | docs, import-linter | CI verde; PROJECT_STATE completo |
| F02 | `feature/F02-config-and-parameter-registry` | Parametros con procedencia | F01 | sin fuente = error | una sola puerta por parametro |
| **Fase 1 · Base de conocimiento** | | | | | |
| F03 | `feature/F03-corpus-inventory` | Manifiesto con hash y huecos | F01 | huecos sinteticos | manifiesto determinista |
| F04 | `feature/F04-transcription-pipeline` | Transcripcion alineada (large-v3) | F03 | desfases; clip fixture | las citas de la investigacion (33 marcas: 29 de la investigacion + 3 del lineamiento + V1 0:00:00; no 50) conservan sentido |
| F05 | `feature/F05-frame-extraction` | Fotogramas de todo el video a 1 fps sin perdida, con `pts` real e indice inmutable (ADR-0008; antes "densos en tramos con decision") | F03, F04 | integridad del indice; regla de seleccion con `pts` exactos | sin huecos > 2 s en ningun video; fotogramas obligatorios de las marcas no verificables por audio presentes y legibles |
| F06 | `feature/F06-evidence-model` | Evidencia inmutable | F03 | inmutabilidad; contradiccion | sin cita = rechazado |
| F07 | `feature/F07-evidence-extraction` | Poblar evidencia (humano; LLM propone) | F04, F05, F06 | esquema LLM; golden | 100 % citas verificadas |
| F08 | `feature/F08-evidence-retrieval` | Busqueda por texto y tiempo | F07 (usa F04 y F05 via F07) | indice; fuentes | toda respuesta con fuente |
| **Fase 2 · Feedback del experto** | | | | | |
| F09 | `feature/F09-expert-feedback-model` | Feedback solo-anadir con procedencia | F06 | solo-anadir; trazabilidad | cambio de spec sin id = error |
| F10 | `feature/F10-elicitation-kit` | Preguntas desde UNKNOWN; etiquetado ciego; kappa | F09, F15; fase 1 cerrada (F03-F08) | kappa; determinismo | paquete reproducible |
| **Fase 3 · Formalizacion** | | | | | |
| F11 | `feature/F11-strategy-spec-schema` | StrategySpec (reglas, parametros, ambiguedades; los statecharts pasan a F22; la TABLA DE DECISION quedo DESCARTADA en F12, que en su lugar hizo la forma ejecutable de ADR-0019 -predicados con argumentos, acciones, efectos, hechos y acumuladores-. F11 deja las reglas en prosa citada y validada) | F02, F07, F09 | referencias; estados | carga estricta |
| F12 | `feature/F12-spec-semantic-validator` | Validacion semantica | F11 | por comprobacion | falla nombrando el id |
| F13 | `feature/F13-spec-documents` | Docs y hoja del trader generados | F11 | anti-deriva | docs = generado |
| F14 | `feature/F14-case-library` | Casos ejecutables con tres particiones reservadas (holdout-1/2/3) | F09, F11, F15 | guarda de holdout por audit hook | runner independiente |
| **Fase 4 · Datos** | | | | | |
| F15 | `feature/F15-market-data-ohlc` | OHLC y agregacion con anclaje y huso | F02 | DST; anclaje; golden | H4 reproducible para cualquier `anclaje_h4`; golden del trader en F10 (F07 no encontro fotograma con la apertura de una H4) |
| F16 | `feature/F16-market-data-ticks` | Ticks a Parquet con calidad | F15 | comprobaciones | M1 desde ticks coincide |
| F17 | `feature/F17-demo-tick-recorder` | Grabar ticks y spread de la demo | F16 | rotacion | perfil de spread |
| **Fase 5 · Motor y fidelidad** | | | | | |
| F18 | `feature/F18-domain-types-and-h4-bias` | Tipos y sesgo H4 | F11, F14 | golden; lint | casos de sesgo verdes |
| F19 | `feature/F19-domain-m15-zones` | Zonas M15 y mitigacion | F18 | causalidad | truncado = completo |
| F20 | `feature/F20-domain-m1-breaker-and-control-zones` | Mapeo M1, breaker, zonas de control | F19 | causalidad; negativos | casos de entrada verdes |
| F21 | `feature/F21-domain-risk-geometry` | Caja, stop y lotaje por parametro, objetivo, BE | F18 | golden 4,08 / 3,94 | el stop lo fija `stop_fraccion_caja`, el objetivo `objetivo_rr` sobre `base_calculo_objetivo` y el LOTE la distancia hasta el stop (`lotaje_base: hasta_stop_fraccion`, ADR-0020, que invirtio la base el 2026-09-11); ninguna cifra en el codigo (ADR-0002, ADR-0014, ADR-0020) |
| F22 | `feature/F22-domain-state-machines` | Statecharts jornada y ciclo (Decider) | F20, F21 | property | invariantes probadas |
| F23 | `feature/F23-engine-event-loop` | Bucle, reloj determinista, journal | F22 | determinismo | mismo sha256 |
| F24 | `feature/F24-engine-tick-backtest` | Simulacion sobre ticks | F16, F23 | llenado; golden | llenado defendible |
| F25 | `feature/F25-viewer` | Visor de tres marcos | F24 | igualdad con journal | dibuja lo que hay en memoria |
| F26 | `feature/F26-fidelity-validator` | Fidelidad contra el trader (holdout-1; umbrales pre-registrados en `PREREGISTRO.md`; cita la exposicion declarada, ADR-0021) | F10, F14, F24 | comparador; holdout; pre-registro | informe reproducible que cita PREREGISTRO.md |
| F27 | `feature/F27-sensitivity-and-edge-report` | Sensibilidad y ventaja (DSR, N declarado) | F24, F26 | DSR | N declarado |
| **Fase 6 · MQL5 y diferencial** | | | | | |
| F28 | `feature/F28-mql5-spec-export` | Params.mqh y fixtures generados | F11, F14 | roundtrip | regenerar sin diff |
| F29 | `feature/F29-mql5-domain` | Dominio en MQL5 | F28 | compilacion | RunCases produce CSV |
| F30 | `feature/F30-differential-testing` | Harness Python ↔ MQL5 | F29, F26 | harness | 100 % decisiones iguales |
| F31 | `feature/F31-mql5-expert-advisor` | EA, ordenes idempotentes, veto de riesgo, journal | F29, F30 | retcodes | nunca duplica |
| F32 | `feature/F32-strategy-tester-parity` | Paridad con Strategy Tester (ticks reales) | F24, F31 | comparacion | > 95 % operaciones |
| **Fase 7 · Demo y sombra** | | | | | |
| F33 | `feature/F33-demo-deployment` | Demo, pre-vuelo, runbooks | F17, F31 | pre-vuelo | aborta si no cuadra |
| F34 | `feature/F34-shadow-reconciliation` | Reconciliacion diaria demo ↔ backtest | F32, F33 | triage | 3 meses en umbral |
| F35 | `feature/F35-go-live-gate` | Memorando de decision | F27, F34 | reproducibilidad | decision humana |

## D · Grafo de dependencias

Grafo simplificado: la tabla A es la fuente de las dependencias. No se dibujan, por legibilidad,
F15 → F14 (fixtures OHLC), F10 → F26 y F14 → F26 (validacion de fidelidad).

```
F01 ── F02 ── F15 ── F16 ── F17
 └── F03 ── F04 ─┬── F05 ─┐
      │          └────────┼── F07 ── F08
      └── F06 ───┘   │
           └── F09 ──┴── F11 ── F12 / F13 / F14
                └── F10 (usa F15)
F11 + F14 ── F18 ── F19 ── F20 ─┐
               └── F21 ─────────┴── F22 ── F23 ── F24 ── F25
                                                    ├── F26 ── F27
F11 + F14 ── F28 ── F29 ── F30 (◄ F26) ── F31 ── F32 (◄ F24)
                                            F17 ── F33 ── F34 ── F35 (◄ F27)
```

## E · Orden de desarrollo

F01, F02 → F03, F06, F09 → F15 → F04, F05, F07, F08 → F10 + sesion 1 con el trader → F11–F14 →
F16, F17 → F18–F22 → F23–F25 → F26 + sesion 2 (punto de decision: reglas solas o respaldo) → F27 →
F28–F32 → F33–F35.

## F · Validacion (13 capas acumulativas)

Estructura de documentos → esquema de knowledge → regimenes de cambio → semantica de la spec →
causalidad → invariantes → casos dorados → determinismo → fidelidad en holdout → diferencial
Python/MQL5 → paridad con tester → paridad en vivo → validacion humana (usuario y trader).

Metodo supervisado por funcionalidad (acordado con el usuario el 2026-09-04): (a) brief en
`docs/plan/features/` revisado por un agente ANTES de programar (hallazgos aceptados o
descartados quedan en el brief); (b) construccion con commits pequenos; (c) auditoria de cierre
con dos agentes en paralelo (codigo/tests y docs/proceso) cuyas correcciones se aplican en la
rama; (d) informe con seccion "Que debe decidir el usuario" y pasos concretos para validar.

Ritual de cierre de rama: `make regress` → informe en `docs/validation/F##-nombre.md` con estado
`WAITING_FOR_USER_VALIDATION` → parada → tras validacion: re-ejecucion, docs, commits, y en
este orden exacto (el unico que `state check` acepta en verde), con `BOTSITO_ALLOW_MAIN=1`
EXPORTADA durante toda la secuencia -quien la exige es el hook `pre-commit` en el paso (3), no el
merge del (1): `git merge --no-ff` no dispara `pre-commit` y no existe ningun `pre-merge-commit`,
asi que ponerla como prefijo de un solo comando hace fallar el ritual en el paso 3-: (1)
`git merge --no-ff` en `main`; (2) `git tag -a stable/F##` sobre el commit de merge; (3)
commit `docs(state)` que toca solo `PROJECT_STATE.md` (`Current Branch: main`, `Last Stable
Commit: <sha del merge>`, `Completed Features`); (4) `make check` desde `main`; (5) push de
`main` y del tag. **Los comandos sobre `main` los ejecuta el usuario**: el clasificador del modo
automatico bloquea el merge y el agente se detiene con la rama preparada. **Si tras el informe
aparece un hallazgo** -otra auditoria, una revision del consultor, una guardia nueva-, la rama NO
se cierra: se aplica en la rama, se anade al informe una fila fechada en su tabla de auditoria y
el informe vuelve a `WAITING_FOR_USER_VALIDATION`. Ha pasado dos veces (F11, once puntos tras el
informe; F12, 57 hallazgos), asi que es la regla y no la excepcion. Tras el merge y antes de (3),
`state check` falla a proposito (rama declarada
y cambios sin tag): no es un error del ritual. `docs/HANDOFF.md` es un archivo congelado desde el
2026-09-21 y ya no se actualiza en cada rama (`trabajo/limpieza-tests-ci`). En `main`, tras el tag,
solo puede cambiar `PROJECT_STATE.md`; un commit `docs(handoff)` en `main` pone `state check` y la CI
en rojo (paso con F04 3b754f1 y F05 f452e6f, revertido). El run de CI que se anota es el del
`docs(state)` (el merge se pushea junto y no tiene run propio). Una rama de auditoria global (sin
numero F) sigue el mismo ritual con tag `stable/F##-auditoria-N` (F## = ultima funcionalidad) y
un informe `docs/validation/AUDITORIA-<fecha>-<tema>.md`. Una rama de trabajo sin numero propio (previos de una
funcionalidad) sigue el mismo ritual con tag `stable/F##-<tema>` (F## = ultima funcionalidad
cerrada; por ejemplo `stable/F05-previos-F07`) y un informe `docs/validation/<tema>.md`.

## G · Bucle del experto

| Cuando | Que valida | Objeto que crea | Que modifica (via diff propuesto) |
|---|---|---|---|
| Sesion 1 (CELEBRADA 2026-09-09; ver docs/validation/SESION-01-2026-09-09.md) | 3 preguntas bloqueantes sobre casos: A-2, A-4 y A-9 (con captura del grafico), P-01..P-03 de `hoja_trader.md` (F10; ver mapeo en `PROJECT_STATE.md`, Known Ambiguities); ronda 1 de etiquetado; hoja de reglas | FeedbackRecord | spec (F11), casos dev/holdout |
| Sesion 2 (tras F26) | discrepancias en el visor; FP/FN; fronterizos; ronda 2 (kappa) | FeedbackRecord | reglas, su forma ejecutable, casos; posible ACP de respaldo |
| Sesion 3 (tras F32) | divergencias de ejecucion | FeedbackRecord | reglas de ejecucion |
| Mensual (F34) | discrepancias en vivo | FeedbackRecord | igual |

Invariantes: la evidencia nunca cambia; toda etiqueta tiene autor y fecha; decision del sistema y del
experto se guardan como hechos distintos; un UNKNOWN se cierra solo con un registro de feedback
del trader -grabado, escrito o en la hoja de la sesion: "grabacion en vivo" no es una via aparte,
es un medio de ese registro-. Una ambiguedad que NO decide el trader sino el consultor (alcance,
herramienta, metodo) se cierra con `estado: DECIDIDA` y el ADR que la nombra (ADR-0022,
2026-09-12); A-22 es la primera. Lo que queda abierto no es el mecanismo sino su uso: A-15 y
A-16 llevan decididas de hecho desde el 2026-09-09 y siguen ABIERTA, asi que hoy entrarian en
el cuestionario de la sesion 2 y se le preguntaria al trader lo que el consultor ya decidio.

## H · Salvaguardas anadidas por la auditoria de fases (2026-09-04)

Fuente: `docs/plan/AUDITORIA_FASES_2026-09-04.html` (instantanea). Aprobadas por el usuario. Cada
una se incorpora al brief de la funcionalidad indicada cuando se abra.

| Salvaguarda | Funcionalidades | Que impide |
|---|---|---|
| Tres particiones reservadas: `holdout-1` (se abre en F26, sesion 2), `holdout-2` (cifra final de fidelidad, una sola apertura), `holdout-3` (correcciones de fase 7). La asignacion se commitea con seed ANTES de la sesion de etiquetado; un test comprueba la fecha del commit. F10 (hecho): guardia de ancestro en git (`commit_que_anadio` + `es_ancestro`) y asignacion inmutable tras el etiquetado (`intacto_desde`) | F10, F14, F26, F34, F35 | Medir la fidelidad final sobre casos ya vistos al corregir |
| Pre-registro: `docs/validation/PREREGISTRO.md` con umbrales de fidelidad, kappa, paridad y DSR, commiteado antes de abrir cualquier holdout; los informes citan su hash | F26, F27, F32, F35 | Ajustar el umbral a la cifra |
| Test en CI contra el historial de git: cada fichero de `knowledge/evidence/`, `knowledge/feedback/`, etiquetas de casos y manifiestos de datos es byte-identico a su primera version commiteada | F06, F09, F14, F15 (hecho: `tests/contract/test_data_manifest_history.py`), F04 (hecho: `test_transcripcion_history.py`), F05 (hecho: `test_fotogramas_history.py`) | Editar evidencia o feedback saltando los hooks |
| Prohibicion de inferencias en `evidence/` (cita literal obligatoria; la afirmacion no anade condiciones); todo lo importado de Bot v2 se re-cita sobre la transcripcion large-v3 o entra como UNKNOWN; los defaults del ADR-0015 de Bot v2 (no existe en este repositorio) entran como ambiguedades abiertas | F06, F07 | Arrancar la base de conocimiento contaminada |
| Propuestas de LLM en `knowledge/_proposals/` con prompt, modelo, salida y decision humana; `extractor` y `revisado_por` (persona, hoja y metodo) obligatorios en evidencia. F07 (hecho, ADR-0009): `pr-<video>-<t0>-<t1>-<hash8>.yaml` con prompt y sha256, modelo, contexto de la cruda, `items`/`no_consta`, sello `salida_sha256` recomputado por `knowledge validate`; `evidence accept|reject` anotan la decision; 20 propuestas, 341 items aceptados por el usuario el 2026-09-07 | F07 | Perder el rastro de que propuso la IA |
| Cita de evidencia con id de transcripcion y verificada contra la CRUDA: campo opcional `transcripcion` (id `tr-*`) en EvidenceItem sin alterar ids existentes; `evidence new` comprueba `cita_literal` contra `transcript show --capa cruda` de la transcripcion activa (la corregida cambia con cada edicion del glosario bajo el mismo id, asi que no sirve de referencia; las `palabras` solo se citan desde la cruda); condicion previa a la primera evidencia con `transcripcion:`: glosario v2 aprobado, los 5 videos (v1-v5) retranscritos con `--reemplaza-a`, copia de `cruda.jsonl`/`audio.wav` en Drive y v5 subido a Drive con su `drive_id` en `fuentes.yaml`; atribucion de voz por contexto (sin diarizacion, riesgo del brief F04). F07 (hecho, ADR-0009): `evidence/verificacion.py` localiza la cita por tokens en `[t0 - 2 s, t1 + 2 s]` con tiempo real por `palabras` y comodin `[...]`; 341 items (337 con `transcripcion`; los 4 de pantalla anclados a `fr-*`); `verificar_citas` en `knowledge validate` | F07 | Citas que no se pueden localizar ni reproducir |
| Transcripciones en dos capas: cruda del ASR (inmutable) y corregida solo por sustituciones del glosario; test `cruda + glosario = corregida`; nombradas por modelo | F04 (hecho: `corpus/manifiestos_transcripcion.comprobar` recomputa `cruda + glosario` en `knowledge validate`; manifiesto inmutable por transcripcion `tr-<video>-<motor>-<hash8>` vigilado por `tests/contract/test_transcripcion_history.py`, ADR-0007) | Reescribir lo que dijo el trader |
| Modelo de llenado como parametro declarado; informe de ventaja con dos modelos (al tocar / cruce + latencia) | F24, F27 | Un modelo optimista que infla resultados |
| Contador automatico y versionado de N (ejecuciones de backtest) para el Deflated Sharpe | F24, F27 | N declarado incompleto |
| Regla: toda divergencia Python/MQL5 se resuelve citando la spec; si la spec no decide, es una ambiguedad nueva | F30 | Parches que alinean implementaciones sin fuente |
| `spec_version` y hash en journal, informes y `Params.mqh`; pre-vuelo de la demo compara el hash con el tag `stable/*` vigente | F11, F28, F33 | Operar con una spec distinta de la validada |
| Parametros con tipos `Porcentaje` y `Fraccion` no intercambiables, valores `Decimal`; leer un parametro `UNKNOWN` falla siempre; `settings.toml` no puede contener claves del registro | F02 | Error de factor 100 y dobles puertas |
| `state check` ampliado: recuento real de tests, tag estable, informe de validacion por funcionalidad completada | F02 | PROJECT_STATE que miente |
| Manifiestos de datos inmutables con `dataset_id`, proveedor, fecha, `schema_version`; escritura atomica en el grabador de demo; desfase servidor-UTC registrado | F15 (hecho: `data/manifests/`, id con hash del contenido, `reemplaza_a`, guardia de historial y hook), F16, F17 | Re-descargas que cambian datos congelados; ficheros truncados |
| MQL5: enteros de puntos en el dominio; verificacion de `ACCOUNT_MARGIN_MODE` al arrancar; journal con flush y hash encadenado; veto de riesgo con parametros propios | F29, F31 | Discrepancias por redondeo; posicion duplicada; journal truncado |

### Puertas de fase

Cada fase termina con su lista de comprobacion (en la auditoria) verificada y registrada en
`PROJECT_STATE.md` bajo "Completed Phases" con fecha y commit. La puerta es por dependencia
(seccion D) y por el orden E, no por numero de fase: F06, F09 y F15 se abren con la fase 1 sin
cerrar porque no dependen de F04/F05/F07/F08, y F10 (sesion 1) exige la fase 1 cerrada. Ninguna
funcionalidad se abre con una dependencia de D sin validar. (Reescrito en la auditoria extrema del
2026-09-04: la redaccion anterior contradecia el orden E.)

### Trailer de commit

Todo commit que toque `knowledge/spec/` o `knowledge/cases/` lleva un trailer `Fuente: <ids>` con
ids de evidencia (`ev-…`), feedback (`fb-…`) o decision (`ADR-NNNN`), separados por comas.
`knowledge validate` lo comprueba desde `stable/F06` (SHA `b6b82f2` como ancla si el tag falta).
La auditoria de fases lo llamaba `Feedback:`/`Evidence:`; el nombre real es `Fuente:`.

### H.2 · Riesgos de ejecucion absorbidos por funcionalidad (auditoria extrema 2026-09-04)

Tres agentes auditaron codigo, plan y repositorio antes de F15. Lo corregible ahora se corrigio
(ver Change Log de PROJECT_STATE). Lo que pertenece a una funcionalidad futura queda aqui y entra
en su brief al abrirla. Ninguna fila se cierra sin cita en el informe de validacion.

| Riesgo | Funcionalidad | Que debe hacer |
|---|---|---|
| Tres relojes (trader Europe/Madrid, servidor GMT+2/+3, datos UTC) con desfase variable. **Corregido el 2026-09-14 (ADR-0027)**: el dia de riesgo de la prop firm NO es el del servidor; con FTMO se corta a medianoche CE(S)T, que es el reloj civil del trader, y el tercer reloj desaparece | F11, F15, F17, F28, F31, F33 | F15 (hecho, ADR-0005): `huso_operativa` como parametro; `huso_datos` NO es parametro sino campo fijo de cada manifiesto (una puerta por valor); el reloj de servidor se aproxima como `17:00 America/New_York` (brokers MT5 con DST de Nueva York). F11: `dst_servidor` (`us | eu | ninguno`) y `offset_base_servidor` en categoria `broker`, por ADR. F17: desfase servidor-UTC en cada evento (`TimeTradeServer() - TimeGMT()`; el modulo `MetaTrader5` de Python devuelve `time` en hora de servidor). F28: exportar tabla de transiciones DST del horizonte, no un offset fijo. F31: dia de riesgo = dia civil en `huso_operativa` (`reloj_dia_riesgo = civil_operativa`, ADR-0027; decia "dia de servidor" hasta el 2026-09-14). F17: el desfase y el calendario de horario de verano del servidor de FTMO se miden desde cero (A-28; los de FundedNext no se heredan, y el calendario exige observar la transicion de octubre). F33: pre-vuelo compara offset real con la tabla y aborta |
| Anclaje de la vela H4 (00:00 Madrid, 00:00 servidor o 17:00 NY) cambia el sesgo la mitad de los dias; MQL5 `PERIOD_H4` nativo divergiria de Python | F07, F10, F15, F29, F30, F33 | Parametro `anclaje_h4` en estado UNKNOWN/DEFAULT_AMBIGUOUS (A-9) hasta evidencia `modalidad: pantalla` de la configuracion del grafico. F07 (hecho): ningun fotograma muestra la hora de apertura de una H4; la evidencia registra el reloj del grafico en UTC+2 (`ev-v3-000136-6160fcea`, `ev-v3-000157-b26147c7`); la captura se pide en la sesion 1 (F10). F15 (hecho): agregacion por particion de la recta UTC segun el reloj de pared del anclaje (ADR-0005), `anclaje_h4` UNKNOWN sin huso, `--anclaje` explicito en el CLI; verificado con datos reales de las cuatro semanas de cambio de hora y con M1 sintetico 24/7; el golden contra la captura del trader pasa a F10 (decision del usuario 2026-09-07) como test de regresion sobre F15. F10: mientras A-9 siga abierta, el kit dibuja cada caso con los dos anclajes candidatos (Madrid y servidor). F29: H4 agregada desde M1 con el mismo anclaje; prohibido `iTime/iClose(PERIOD_H4)`. F33: comparar ultima H4 cerrada EA vs Python |
| Parametros de instrumento, broker, prop firm y ejecucion sin hogar (HECHO en F11: nueve parametros medidos contra la demo real) | F11, F24, F28, F31, F33 | Categorias del ADR-0004 (hecho). F11 los puebla citando ADR. F24 simula `stops_level`, `freeze_level`, comision y modo de llenado desde `instrumento`/`broker`. F28: `Params.mqh` (estrategia+instrumento+ejecucion) y `Risk.mqh` (prop_firm) con dos hashes en el journal. F33: `[broker]` en settings, entorno `real`, pre-vuelo contra `SymbolInfo*`/`AccountInfo*`. **F12 (2026-09-11)**: cada parametro con valor que ninguna regla nombra declara su lector en `consumido_por`, y estos tres se apoyaban en esta fila sin estar nombrados, asi que se nombran: F17 y F33 leen `cuenta_pruebas` (F17 mide el reloj del servidor contra ese terminal), F33 lee `cuenta_objetivo`, y F24 arranca el backtest con `saldo_inicial_cuenta`, que no es base de ningun calculo |
| Veto de riesgo solo en MQL5: el backtest Python del mismo dia ejecutaria lo que el EA veto y F34 lo contaria como divergencia | F21, F22, F24, F30 | El veto de la firma es RN-029 (diario) y RN-031 (total, permanente), con el cierre de la posicion viva en RN-030 y la lectura prospectiva -no abrir lo que no cabe- en RN-032 (ADR-0026; desde el 2026-09-16 los cuatro saltan en el limite menos `firma_margen_seguridad`, ADR-0031): `firma_perdida_diaria_max` sobre el capital inicial, contado desde el saldo a medianoche CE(S)T (`firma_base_perdida_diaria`, `reloj_dia_riesgo`, ADR-0027), y `firma_perdida_total_max` estatico, los dos sobre equity (`firma_magnitud_vigilada`); mas `firma_mensajes_dia_max` y el margen que impone `firma_apalancamiento`. Hasta el 2026-09-14 esta celda decia "5 % diario sobre equity a medianoche de servidor, 10 % total" SIN FUENTE y con el reloj equivocado. Es regla pura del dominio con `equity`, `balance_al_corte_diario`, `mensajes_enviados_hoy`; se evalua POR TICK (ADR-0028); F24 la ejecuta; F28 la exporta; F30 la cubre; el journal registra cada veto como abstencion |
| Redondeo fraccion → puntos (0,75 × 137 = 102,75) y lotaje al paso: `Decimal` no lo resuelve frente a MQL5 | F18, F21, F28, F29 | F18: tipo `Puntos(int)` (creado en F15 en `valores.py`; F18 anade la regla), regla escrita en ADR-0029 (geometria en BID; al punto entero mas cercano y, en empate, en contra del bot: el stop se aleja y el objetivo se acerca; lote hacia abajo al paso), test AST que prohibe `float`/`Decimal` en `domain/` salvo `valores.py`. F21: golden con residuo ,5. F28: fracciones como racionales `num/den`; F29: aritmetica en `long` |
| Sesion 1 sin registro, sin reglas ni casos: `RESOLVE_UNKNOWN` sobre parametros inexistentes falla; `LABEL_CASE` sobre casos que F14 aun no creo; la particion holdout debe existir antes de la sesion | F10 | F10 pre-puebla `parametros.yaml` con todos los nombres en `UNKNOWN` (commit `Fuente: ADR-0004`), genera ids de caso, seed y asignacion dev/holdout-1/2/3 con el test de fecha (F14 conserva runner y fixtures). Papel `sesion_feedback` en `fuentes.yaml`, `drive_id` opcional para grabaciones locales, `t0/t1` del feedback contra la duracion de la grabacion. F10 (hecho, ADR-0011): 30 UNKNOWN de estrategia (incluidas las decisiones que la evidencia no nombra: dias operables, noticias, spread maximo, topes de perdida, que hacer sin regla) y objetivo de feedback `paquete` para la precondicion de ceguera; `knowledge/cases/kit/<sesion>/{ventanas,particiones}.yaml` con seed y guardia de ANCESTRO en `knowledge validate` (no de fecha) e inmutabilidad tras el primer `LABEL_CASE`; grabaciones de sesion como `videos` sin `drive_id`; `t1` contra `duracion_s` |
| Dos ficheros de spec sin version ni hash comun (HECHO en F11: `spec_manifest.yaml` con semver y hash canonico sobre los TRES ficheros, huso incluido) | F11 | `spec_manifest.yaml` con `spec_version` semver y hash canonico sobre `parametros.yaml + strategy_spec.yaml + glossary.yaml`; `strategy_spec.yaml` referencia parametros por nombre, nunca por valor |
| Restricciones del broker fuera de la spec (HECHO en F11: RN-026 abstencion por stops level, RN-027 redondeo del lote a la baja) | F11, F24, F31 | Seccion "restricciones de ejecucion" en la spec con decision explicita (rechazo por stops level = abstencion, nunca aproximacion); F24 las simula; F31 solo implementa lo que la spec dice |
| Estado de jornada no persistente en el EA: reinicio a media jornada = cartuchos a cero; contador de mensajes igual | F23, F31 | F23: esquema de journal versionado y compartido (UTC, offset servidor, evento, regla, condicion fallida, `spec_hash`, `risk_hash`, lecturas ambiguas). F31: al arrancar reconstruye la jornada desde el historial de MT5 (magic + comentario con `spec_hash` y numero de cartucho) y el journal; test "reinicio a media jornada" |
| Tipos que faltan: `enum`, `booleano`, `puntos`, `minutos`, `lotes` (HECHO en F11) | F11, F28 | F11 anade los tipos con `opciones`; F28 los exporta como `enum`/`bool`/`long` |
| Modelo de llenado en la spec pero no en el registro (HECHO en F11: `modelo_llenado` y `latencia_ms`) | F11, F24, F27 | Parametro `categoria: ejecucion`, `tipo: enum` (`al_tocar` / `cruce_mas_latencia`) con `latencia_ms`; dos informes en F27 |
| Test de literales prohibe `0.5` y `2000` globalmente (chocara con punto medio de vela y timeouts) | F18 | Exenciones por linea `# no-negocio: motivo`, listadas en el informe de validacion |
| Casos con datos reales: un caso debe citar de que dataset y ventana salen sus velas, y las velas no deben copiarse sin manifiesto | F10, F14 | F14: un caso referencia `dataset_id` + `desde/hasta` (ventana de `cargar_serie`, F15) y `knowledge/cases/fixtures/` guarda hashes, no copias sin manifiesto; F10 genera los casos desde los datasets congelados |
| Proveedor publico (Dukascopy, BID) distinto del broker: minutos aislados, spread y volumen (milesimas del float del proveedor) pueden diferir; un cambio de `filtro_planas` o `decodificador_version` invalida datasets | F16, F17, F33 | F16: M1 reconstruido desde ticks comparado con el M1 congelado dentro de tolerancia declarada; decide si el volumen se compara o se ignora. F17: spread real de la demo por hora. F33: comparar las ultimas velas del terminal con el dataset; un cambio de version de filtro o decodificador exige `reemplaza_a` en todos los datasets afectados |
| Esquema del manifiesto de datos atado a Dukascopy M1 (`proveedor`, `escala_volumen`, `periodo_min` fijos) | F16, F17 | `schema_version: 2` con campo `contenido: ohlc_m1 | ticks` y tabla `PROVEEDORES` (dukascopy, mt5_demo) al abrir F16; el validador acepta 1 y 2; los manifiestos de F15 no se editan |
| Tipos monetarios y de tiempo que faltan en `domain/valores.py`: `Lotes`, `Dinero` (lotaje = riesgo x equity / valor del punto), `Minutos`, instante de tick | F21, F22, F24 | F21 anade `Lotes`/`Dinero` en `valores.py` (unico sitio con `Decimal`) antes de la geometria del riesgo; F22 define `MilisegundoUtc` para eventos de tick y una "hora de pared" resuelta por el motor (`comun/husos.py`), nunca por el dominio |
| F05 sin insumo definido: "tramo con decision" no dice quien lo declara; el HTML habla de intervalos del manifiesto y el brief F04 de la transcripcion | F05 (hecho, ADR-0008) | RESUELTO midiendo: cualquier regla de palabras clave sobre las crudas marca el 46-99 % de cada video (ahorro 7-29 %), asi que F05 extrae TODO el video a 1 fps sin perdida (decision del usuario 2026-09-05: maxima fidelidad sin restriccion de recursos) y el concepto "tramo con decision" desaparece. Obligatorios en `knowledge/corpus/fotogramas_obligatorios.yaml` (V3 0:28:56, V2 0:33:21, V4 0:12:30; validados contra el indice activo). Configuracion del grafico (A-9): sin instante conocido; el informe de F05 lista candidatos buscados en las crudas y F07 elige el fotograma |
| Detalle vivo de F05–F35 solo en `MASTER_PLAN.html` con nombres obsoletos (`botv3 corpus frames --dense`, `botv3 kb ...`) | F04, F05 (hecho), F07+ | Trasladar el detalle por funcionalidad al Markdown al abrir cada una (el HTML queda como instantanea) |

| Previos y entradas de F07 (evidence-extraction), reunidos aqui por la auditoria global del 2026-09-05 | F07 | Previos, HECHOS el 2026-09-06/07 en `feature/F07-previos` (informe `docs/validation/F07-previos.md`): (1) glosario v2 aprobado por el usuario (29 terminos, 6 globales + 6 de segmento); huella sin GPU/driver; `initial_prompt` cabe (96 de 223 tokens, guardia `comprobar_prompt`); `hotwords` medido y DESCARTADO (ADR-0007 enmienda: segmentos de hasta 40 s, perdida de ~10 s con el hecho A-10, "sell" -> "SL"); (2) los 5 videos retranscritos (`tr-v1-...-bbd8a931`, `tr-v2-...-28391c2c`, `tr-v3-...-270a4851`, `tr-v4-...-a8d1bccc`, `tr-v5-...-3c6fbb57`; contenido conservado, ratio 0,958-1,000); (3) y (4) carpeta de Drive `1zYZjUAYMoine0RILKg2ZJyzcLz5-1p-R` con SHA256SUMS, manifiestos, crudas, WAV y v5 (subidos por el usuario el 2026-09-06; `drive_id` de v5 en `fuentes.yaml`). Entradas de F07: cita de audio contra la CRUDA (`transcript show --capa cruda`, ADR-0007 §7; `palabras` solo desde la cruda), cita de pantalla `fr-<id>/<t_ms>` o `material_adicional` via `manifiestos_fotogramas.referencias_conocidas` conectada a `validar_contra_manifiesto` y al `comprobar` de `evidence new` (ADR-0008 §6) y `knowledge/evidence/README.md` actualizado (`video_id` v1..v5); `knowledge/_proposals/` con `extractor`/`revisado_por` (fila H); lo heredado (`heredado_v2`, Whisper tiny) no se cita. Hechos ya leidos que F07 registra: obligatorios de F05 (Excel V3 0:28:56 `2,83 / 3,3`; ratios 4,08 / 3,94 V2 0:33:21; caja 0,75 = 1,19537 V4 0:12:30), candidatos A-9 (relojes UTC+2, V3 0:01:41), ficha de reglas en Word `fr-v3-982da728/101000`, v5 (0,8 "SL por defecto", reentrada tras equal, RR sobre 1 %, 1:3 con 1:4 futuro), backtest de abril (38 operaciones), V4 1:28:20 (riesgo por operacion): todo en PROJECT_STATE "Lineamientos recibidos del usuario y hechos del corpus". Golden H4 del trader como test de regresion sobre F15 (trasladado a F10). Entradas de F07: HECHAS el 2026-09-07 (F07, `stable/F07`; 341 items, hechos y ambiguedades enlazados a ids en PROJECT_STATE) |

## Change Log del plan
- 2026-09-14 · Rama `trabajo/ftmo-y-arquitectura`: LA FIRMA PASA A SER FTMO 2-Step Swing (ADR-0026), porque FundedNext no admite bots desde 50.000. Los topes de la firma entran en el registro (`firma_*`) y en la spec (RN-029, `gate`); el tipo Swing no restringe noticias, asi que RN-028 se DESCARTA y `filtro_noticias` vuelve a `no` (enmienda de ADR-0022) y el calendario de noticias sale del camino critico. El dia de riesgo pasa a ser civil (ADR-0027) y H.2 deja de decir "medianoche de servidor". Y los cuatro ADR de arquitectura que la auditoria del 2026-09-13 echo en falta: el reloj del motor en tres fases con el riesgo por tick (ADR-0028), el lado del precio y el redondeo (ADR-0029) y el reparto arbol generico + primitivas a mano (ADR-0030, que es la lectura con que se interpreta la tabla A para F18-F22). A-17 y A-19 DECIDIDAS, A-27 y A-28 abiertas (mediciones en la demo de FTMO). spec_version 10.2.0 -> 11.1.0 (11.0.0 con la regla nueva y la que cambia de sentido; 11.0.1 con las correcciones de la auditoria de cierre; 11.1.0 al partir el cierre de la firma a RN-030 con su parametro, a peticion del consultor al validar).
- 2026-09-12 (4) · F13 spec-documents: `docs/spec/` se GENERA desde `knowledge/spec/` (`botsito spec docs`) y la guardia compara el texto entero; muere el §2 del acta de la sesion 1 y el recuento de `knowledge/spec/README.md`. La hoja del trader entra en la biblioteca (`botsito kit hoja`). El vocabulario de la forma ejecutable gana `tokens`: los sujetos de geometria y los estados dejan de ser texto libre, que era la mitad abierta de ADR-0019 -la auditoria de cierre demostro SEIS formas distintas de colar un valor de negocio en `forma`, incluida `tope: 9.5`-. spec_version 10.0.0 -> 10.1.1.
- 2026-09-12 (3) · ADR-0022: EL BOT NO OPERA NOTICIAS en la cuenta fondeada, y nace el estado `DECIDIDA` para las ambiguedades que decide el consultor. El trader SI las opera -en cuentas propias, y su estrategia funciona dentro del evento- pero el bot va a una cuenta que puede prohibirlo, con la cuenta como sancion. RN-021 se parte y las noticias van a RN-028 (`gate`), que nace con `pendiente_definicion: A-17` porque nadie ha leido aun el reglamento. A-17 se parte en dos: la verificacion (ABIERTA) y la decision de alcance (A-22, DECIDIDA). ADR-0023: el registro de feedback gana `recibido_el` y `procedencia`.
- 2026-09-12 (2) · ADR-0021: QUE CUENTA COMO ABRIR UN HOLDOUT. Llevaba desde F01 escrito "un holdout abierto queda quemado" sin decir que es abrir, quien autoriza ni que hacer ante una exposicion, y la exposicion ya habia ocurrido: el material de mayo trae el PnL dia a dia de los 19 dias, trece de ellos reservados. Abrir = leer sus etiquetas o medir una cifra del bot sobre esos dias; ver el resultado agregado NO abre pero SI se declara. La exposicion del 2026-09-11 no quema y queda registrada en `docs/validation/HOLDOUT-EXPOSICIONES.md`, nuevo. Nace tambien `docs/validation/PREREGISTRO.md`, que el plan exigia en presente desde §G y no existia: va VACIO a proposito, y mientras lo este no se abre ningun holdout. F26 hereda citar la exposicion; F14, implementar de verdad la guarda de `tests/conftest.py`, que hoy es un stub.
- 2026-09-12 · F12 spec-semantic-validator CERRADA, esperando validacion. El plan cambia en tres sitios: la fila F11 deja de prometer la TABLA DE DECISION -descartada en F12, que en su lugar hizo la forma ejecutable de ADR-0019-; la fila F21 cita ADR-0020; y §F documenta que `BOTSITO_ALLOW_MAIN=1` va EXPORTADA (la exige el commit `docs(state)`, no el merge) y que un hallazgo posterior al informe devuelve la rama a WAITING_FOR_USER_VALIDATION en vez de cerrarse. ADR-0018, ADR-0019 y ADR-0020 nuevos.
- 2026-09-11 · ADR-0020: EL LOTAJE CAMBIA DE BASE. El 0,5 % de riesgo se mide EN el nivel 0,8 y no sobre la caja completa, asi que el lote sube un 25 %, el stop cuesta el riesgo entero y RN-012 dice lo contrario de lo que decia. Es la decision de negocio mas cara desde la sesion 1 y toca a F18, F21, F24, F26, F28 y F33. Ademas: el trader entrega el backtest de MAYO 2026 (68 operaciones), cierra A-20 por escrito, y JUNIO QUEDA DESCARTADO por el consultor el 2026-09-12: F14 se construye solo con mayo, 19 dias, 6 dev y 13 holdout.
- 2026-09-09 · F11 strategy-spec-schema construida tras la sesion 1. Absorbidas las filas H.2 de spec_manifest, tipos que faltaban, parametros de instrumento/broker/prop_firm, restricciones de ejecucion y modelo de llenado; la del DST del servidor queda a medias (existen `broker_dst` y `broker_offset_base`; la tabla de transiciones para exportar sigue siendo de F28). Tres agentes auditaron la rama antes del merge y encontraron, entre otras cosas, que `make check` no estaba verde, que `apply` podia no escribir nada diciendo OK, que el huso no entraba en el hash de la spec, que ocho de nueve definiciones del glosario decian mas que su cita, y que la aritmetica del "freno del dia" era falsa porque el contador de cartuchos no es diario. Detalle en `docs/validation/F11-strategy-spec-schema.md`.
- 2026-09-08 · F10 abierta y construida (rama `feature/F10-elicitation-kit`): brief con revision de diseno de agente (bloqueantes: julio y agosto vistos por el trader -> ventanas sobre 2026-05/06 con confirmacion escrita previa; cifras de negocio del kit como datos; etiqueta por sesion H4); ADR-0011; tabla B con `knowledge/cases/kit` y `knowledge/spec/ambiguedades.yaml`; filas H.2 "Sesion 1 sin registro..." (registro pre-poblado, ids de caso, seed y particiones con guardia de ancestro, grabaciones de sesion como videos) y "Tres particiones reservadas" (asignacion commiteada antes con test) cubiertas por F10
- 2026-09-08 · F08 abierta y construida (rama `feature/F08-evidence-retrieval`): brief con revision de diseno de agente (3 bloqueantes: token de busqueda con acentos plegados y numeros normalizados, `--frase` via `buscar_secuencia` y no `localizar_cita`, `no_consta` fuera; capa `retrieval` entre `spec` y `feedback`); ADR-0010 con enmiendas en ADR-0006 y ADR-0009; tabla B con `retrieval`; golden de 15 consultas de referencia (tabla A fila F08: "toda respuesta con fuente") 15/15; `kb find` 1,04 s. Cierra la fase 1 (F03-F08) cuando el usuario valide
- 2026-09-07 · F07 cerrada (ronda 2; el usuario acepto los 341 items): filas H "Propuestas de LLM" y "Cita contra la CRUDA" marcadas como hechas; fila H.2 "Anclaje de la vela H4" y tabla A (F15) corregidas: el golden H4 del trader pasa a F10; fila H.2 "Previos y entradas de F07" cerrada; tabla B con `knowledge/_proposals` y la evidencia verificada
- 2026-09-06 · F07 abierta (rama `feature/F07-evidence-extraction`): brief con revision de diseno de agente (bloqueantes: `evidence` no importa `corpus`, comodin `[...]`, tiempo por `palabras`, `material_adicional` solo desde video, `revisado_por` con metodo, sello de propuestas); ADR-0009; fila H "Propuestas de LLM" y "Cita contra la CRUDA" implementadas; golden H4 sobre F15 a F10 (ningun fotograma muestra la hora de apertura de una H4); ronda 1 (propuestas) en espera de la decision del usuario
- 2026-09-06 · previos de F07 (rama `feature/F07-previos`): fila H.2 marcada como hecha (Drive completado por el usuario el 2026-09-06) (glosario v2, `hotwords` descartado con medicion, huella sin GPU, 5 videos retranscritos); ADR-0007 con enmienda; §F con el tag de una rama de trabajo sin numero propio (`stable/F##-<tema>`)
- 2026-09-05 · auditoria global de la estructura (rama `feature/F05-auditoria-estructura`): §0 y B con fotogramas (ADR-0008); §F con la regla del HANDOFF (en la rama, nunca en main tras el tag), el run de CI que se anota y el ritual de una rama de auditoria; H con F04/F05 en la fila de tests de historial y 5 videos + v5 en Drive en la fila de cita; H.2 con F05 hecho y fila nueva "Previos y entradas de F07"; Change Log reordenado
- 2026-09-05 · F05: tabla A fila F05 reescrita (cobertura completa a 1 fps sin perdida en lugar de tramos con decision; ADR-0008) tras medir sobre las crudas que una regla de tramos no filtra (46-99 % marcado) y por instruccion del usuario (maxima fidelidad sin restriccion de recursos); H.2 fila F05 resuelta; brief con revision de diseno por agente (7 bloqueantes: `fps=1` elegia el fotograma equivocado y reescribia el `pts`, huecos vacuos, referencias heredadas citables, etc.), todos aplicados
- 2026-09-05 · F04: tabla B (transcripcion en dos capas), tabla A (33 marcas; F05 depende de F04; F08 y F10 con dependencias explicitas), fila H "dos capas" hecho (pendiente de validacion del usuario) y fila H cita de evidencia decidida contra la cruda con la secuencia glosario v2 -> retranscribir -> Drive -> F07; H.2: fila nueva para F05 (insumo y fotogramas obligatorios) y F07 ampliada; §0 regimenes con manifiestos inmutables; §F con el metodo supervisado (revision de diseno, auditoria de cierre con dos agentes, decisiones del usuario); G con A-12; grafo D con F04 -> F05
- 2026-09-04 · F15: H.2 marca "hecho" tres relojes (ADR-0005: `huso_operativa` parametro, `huso_datos` campo del manifiesto), anclaje H4 (particion UTC por reloj de pared, `anclaje_h4` UNKNOWN/A-9), `Puntos(int)` y manifiestos inmutables; filas nuevas: casos con datos reales (F10/F14 citan `dataset_id` + ventana), proveedor Dukascopy vs broker (F16/F17/F33), esquema de manifiesto v2 (F16) y tipos monetarios (F21/F22); detalle de F15 trasladado del HTML al brief. ADR-0006: contrato de capas revisado (validation > viewer/mql5bridge > engine > cases > spec > feedback > evidencia/corpus/data/config > comun > domain), paquete `comun`, accesores del registro por tipo declarado; ritual de cierre con el orden real (merge, tag, docs(state), make check)

- 2026-09-04 · auditoria de fases: seccion H, tres particiones reservadas, pre-registro, tests contra
  historial; F01 amplia su alcance con `.gitattributes`, tests de integridad del indice, hook anti-main,
  `uv sync --locked`.
- 2026-09-04 · auditoria extrema previa a F15: puertas por dependencia, trailer `Fuente:`
  documentado, seccion H.2 con los riesgos de ejecucion absorbidos por funcionalidad, ADR-0004.
- 2026-09-03 · version inicial (35 funcionalidades, 8 fases).
