# Encargo · trabajo/recorte-estado-2026-12

Dado por Aleks (consultor) el 2026-12-06, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: medio
>
> Encargo del consultor (2026-12-06): rama nueva trabajo/recorte-estado-2026-12. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-recorte-estado-2026-12.md. Tramo: «Carril: guardias y deuda» de la hoja de ruta. Tag previsto al cerrar: F40f (no lo crees).
>
> Es una rama de infraestructura, corta: PROJECT_STATE.md está a 507 bytes de su tope y la rama de entrada de julio de 2024, que llega en uno o dos días, necesita sitio para cerrar. Si ese material llega con esta rama abierta, no se toca: esta se termina primero. Las decisiones van por adelantado y solo paras en las PARADAS de abajo. Nunca cierras.
>
> BASE (compruébala con git al abrir): main y origin/main en dd70e33a, commit de estado sobre el merge 8644d110, tag stable/F40e-preparacion-julio-2024; CI de main sobre dd70e33a, run 47721736680, success (con un gh run view suelto); ninguna otra rama local ni remota; PROJECT_STATE.md en 24.493 bytes; 2389 funciones de test. Si algo no cuadra, PARADA antes del primer commit.
>
> CONTRATO: riesgo bajo. rutas_permitidas: PROJECT_STATE.md, docs/state/HISTORIA.md, el informe docs/validation/RECORTE-ESTADO-2026-12.md, el encargo y HOLDOUT-EXPOSICIONES.md. Protegido todo lo demás.
>
> OBJETIVO, en una frase
> Dejar PROJECT_STATE.md en 23.300 bytes o menos aplicando, tal cual, los criterios de docs/state/README.md («Que sale de PROJECT_STATE, y con que criterio»), sin perder una palabra: lo que sale o se acorta va entero y literal a HISTORIA.md.
>
> DECISIONES DEL CONSULTOR
> D1 · Solo se tocan «Technical Debt» y «Reglas vivas». La Next Action, Known Ambiguities y las demás secciones no cambian (salvo lo que abrir-rama hace siempre).
> D2 · Primero, la condición (e), ACORTADA, a toda línea de Technical Debt de más de 200 bytes que aún no esté acortada y cuyo recorte ahorre 60 bytes o más: su arranque literal, cortado al final de una frase o de un inciso, en 160 bytes como mucho, nunca dentro de una ruta ni de un id, conservando la cita de su informe en el paréntesis; el texto entero, a HISTORIA bajo su encabezado. Mira cómo lo hicieron trabajo/margen-pendiente y las ramas posteriores, y hazlo igual.
> D3 · Después, las condiciones (a) a (d), solo para las líneas en que la evidencia no admite duda, cada una con su condición y su evidencia (fichero:línea, commit, tag o ADR) y en su bloque de HISTORIA. Niega por defecto: con duda, la línea se queda. No se paga ninguna deuda en esta rama: no se toca código, ni spec, ni documentos fuera del contrato.
> D4 · Antes de sacar o acortar una línea, busca quién la cita (tests/, docs/plan/HOJA-DE-RUTA.md, docs/runbooks/, CLAUDE.md y los informes de las tres últimas ramas) y dilo. Una línea citada por su texto en un test o en la hoja de ruta no sale; si se acorta, la cita tiene que seguir casando.
> D5 · La línea en blanco que hay en medio de la lista de Technical Debt se queda como está.
> D6 · Si con (e) y con lo indudable de (a) a (d) no se llega a 23.300, no fuerces nada: entrega con lo que haya, di el tamaño y qué líneas quedaron con duda y por qué.
>
> PARADAS
> - Una FALSA en la 0.0 que cambie el encargo.
> - Que un test que ya existe falle por un recorte hecho según la regla (test_project_state.py, test_historia.py, test_kit.py, test_hoja_de_ruta.py u otro).
> - Una negativa de la guardia, salvo que proponga la forma alternativa: esa se sigue y se declara en el informe en el momento.
> No hay PARADA de fase 0 ni PARADA final si todo sale limpio.
>
> FASE 0 (skill fase-cero y agente auditor-encargo)
> 0.0 · Afirmaciones del consultor. CIERTA, FALSA o MATIZ con su evidencia.
>  1. La base de arriba.
>  2. El tope de PROJECT_STATE.md es 25.000 bytes (tests/unit/test_project_state.py).
>  3. docs/state/README.md trae las condiciones (a) HECHA o PAGADA, (b) REPETIDA, (c) SUSTITUIDA, (d) NO ES DE SU SECCIÓN y, desde el 2026-10-31, (e) ACORTADA, con sus 200, 160 y 60 bytes, y «niega por defecto».
>  4. «Technical Debt» pesa hoy unos 14.500 bytes y es, con diferencia, la sección mayor; la Next Action, unos 5.000.
>  5. Hay líneas de Technical Debt de más de 200 bytes sin la marca «entera en HISTORIA, Technical Debt ACORTADA».
>  6. HISTORIA.md solo se amplía, y lo vigila tests/unit/test_historia.py contra el historial.
> Después, el inventario: cada línea de las dos secciones con su tamaño, si ya está acortada, qué condición le aplicaría y con qué evidencia, y quién la cita. La fila de HOLDOUT-EXPOSICIONES del día antes del primer make check (lo que calienta cada make check, por recuento y sin fechas; esta rama no abre material). La fase 0, en su commit.
>
> FASES (un commit por fase, cada uno con su make check)
> F1 · La condición (e) (D2).
> F2 · Las condiciones (a) a (d) (D3). Si no sale ninguna, no hay commit y se dice.
> F3 · Entrega. Push como fix/recorte-estado-2026-12 y la CI de Linux sobre el último commit, con un solo fallo aceptado (test_state_check_ok_on_real_repo). Después, el revisor, con este alcance además del suyo: que cada texto que salió o se acortó esté entero y literal en HISTORIA; que ningún recorte corte dentro de una ruta o de un id ni cambie una palabra del arranque; que cada salida por (a) a (d) tenga evidencia que se sostenga; y que nada fuera de las dos secciones haya cambiado.
>
> INFORME
> docs/validation/RECORTE-ESTADO-2026-12.md: la base, la 0.0, el inventario, cada línea tocada con su antes y su después en bytes, su condición y su evidencia, las que se quedaron con duda, el tamaño final, la CI, el revisor y «Para la orden de cierre». El uso del plan al abrir y al entregar es un dato de Aleks: pídeselo en un solo mensaje al final y, si no está, «pendiente de Aleks». Cada día con make check lleva su fila de HOLDOUT que nombre la rama.
>
> Termina con: «Rama lista para revisión, NO cerrada.»

## Añadido del consultor (2026-12-06, 20:45 de Lima)

Dado por Aleks en la conversación de la sesión, con la rama abierta (F1 aplicada, con sus tests sueltos en marcha y antes de su `make check`;
corregido tras el revisor, b3).
Copiado tal cual.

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

## Orden de cierre del consultor (2026-12-06, 23:05 de Lima)

Dada por Aleks en la conversación de la sesión, tras la revisión del consultor de `d9a238b5`.
Copiada tal cual.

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
