# PROJECT STATE

> Lo que es verdad HOY. Que va aqui, que va a `docs/state/HISTORIA.md` y como se archiva:
> `docs/state/README.md`.

## Current Branch
trabajo/copia-del-journal

## Current Feature
trabajo/copia-del-journal, EN CURSO: el lector de la rejilla H4 rechaza los journals mal nombrados o repetidos y gana una pasada previa, --solo-validar, que dice si la copia vale sin enseñar ninguna apertura; el runbook de la demo, con la copia en carpeta nueva. Encargo docs/encargos/trabajo-copia-del-journal.md; informe docs/validation/COPIA-DEL-JOURNAL.md.

## Stable Main State
fdd9e6d6 · merge de `trabajo/cierre-escrito` (tag `stable/F40k-cierre-escrito`), sobre `stable/F40j-deuda-a-su-fichero` (9327f6fa). Informe docs/validation/CIERRE-ESCRITO.md; el registro del cierre, al final de HISTORIA.

## Last Stable Commit
fdd9e6d6 · merge trabajo/cierre-escrito: la fase 0 que no para y la 0.0, escritas; RITUAL y cerrar-rama con el PASO 1 de la orden; HOLDOUT sin filas ajenas · tag stable/F40k-cierre-escrito

## Tests Currently Passing
2442 funciones de test. Lo que cubre cada una lo dice el informe de la rama que la trajo; la lista acumulada hasta el 2026-10-01, en docs/state/HISTORIA.md (Archivo 1, «Tests Currently Passing»).

## Next Action

**AHORA** (2026-11-22). El orden lo decide el consultor en cada encargo; cada entrada dice de qué depende.

D. Endurecer la guardia por formas raras de bash, git, awk, sed y PowerShell que ninguna sesión usa (lista en GUION-MISMO-COMANDO.md §1.26). Rama propia, sin prisa: la barrera real sigue siendo el código.


F. La sesión 7 (7a y 7b, R4.3), ingerida y ACTIVADA; A-35, A-43, A-48 y A-58, respondidas en parte el 2026-12-02 (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta; A-43, abierta solo por la retoma. La sesión 9, preparada (PREPARACION-SESION-9.md y docs/sesion-9/PREGUNTAS.md: S-1 A-35 con A-43, S-2 A-59 y S-3 A-58, el bloque de días y sus láminas, fuera del repo), sin grabar hasta R4.7; las láminas ya dibujan las esperas de ADR-0097. La corrida (3) de ADR-0070 §3 dio «no» (RECORRIDA-CONSTRUCCION-3.md); la línea base vigente es anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt; el pivote de ADR-0093 §6, «una sesión más». La meta de ADR-0098 (salida C), ADR-0099 (historial F17: CUBRE) y el backtest del trader con costes (ADR-0100: enero y julio de 2024); el recuadro de enero, ADR-0101 y el criterio y el comando de la medida, escritos (PREPARACION-JULIO-2024.md); falta la rama de entrada de julio, en R4.7 y R4.10 de la hoja de ruta. El vídeo de mapeo (recibido el 2026-11-18): SIN ABRIR y fuera del repo, no se ingiere; octubre y noviembre de 2026, reservados. R6a, en los huecos.



G. PREREGISTRO.md relleno (ADR-0096, F39g): la rentabilidad de ADR-0092 fijada; F26, diagnóstico con la referencia de ADR-0043 y la regla de las 36 unidades efectivas, sobre febrero de 2026 grabado con vídeo y voz (holdout-1 cerrada mientras tanto); ninguna pregunta ni autorización. La puerta abre una sola partición por pregunta, la que escribe su línea y nombra quien llama (F40g); desde F40i, sin los tres huecos de PUERTA-ANTES-DE-F26.md. Falta, con dueño: Aleks pide febrero al trader (mensaje del consultor); la rama del comando de medida de F26, que añade la primera pregunta con su partición; el hash de la spec, en la rama de la medida de rentabilidad (ADR-0096 §5). fidelidad-1: 4 retirados y 6 medibles; holdout-3: 1 y 7.

I. Backtest de DICIEMBRE de 2025, recibido el 2026-10-09 (xlsx y capturas de Analytics, que no se abren nunca; SIN vídeo), SIN ABRIR y fuera del repo. El calendario de cierres ya lo cubre (RENOVAR-CIERRES-2025.md): entra por su propia rama cuando el consultor decida si es construcción o reservado, teniendo en cuenta que no trae vídeo. En v10 el trader ya comentó operaciones de diciembre (HOLDOUT-EXPOSICIONES, 2026-10-04); en la sesión 6 dijo que aún no lo ha grabado con su voz (SESION-06-EXTRACCION.md §3.5). Pesa más desde la 7a: el sesgo de enero depende de diciembre (Technical Debt).

A. Opcional, para Aleks: el calendario de las noticias restringidas de FTMO (FAQ «Can I trade news?») de los meses de construcción, en corpus/noticias/ como CSV fecha_utc,hora_utc,divisa,evento; stops_cortos.py --noticias <csv> --ventana-min 2 da la medida (MARGEN-LOTE.md §2.b). El panel del límite diario quedó declarado el 2026-11-07 (HISTORIA, Next Action HECHA · A).

Q. El trader da por bueno el backtest de agosto grabado en vídeo (S-16, sesión 4; ADR-0073 §5); Aleks le pide su exportación; hasta que llegue, los casos dev de agosto siguen saliendo del xlsx; al llegar, entra por su propia rama (libros.yaml solo se amplía) y ADR-0040/A-56 se revisan. Julio ya entró por su xlsx (ADR-0078); su exportación cubre solo del 1 al 17. En la sesión 6 no afirmó que la exportación esté en el Drive (§3.5); Aleks se la vuelve a pedir.

M. **El break even de una venta que salta por el ASK** (ADR-0065 §6): sin objeto mientras break_even_condicion sea cierre (ACTIVAR-SESION-07.md).

N. El calendario de cierres (knowledge/cuentas/cierres/) cubre del 9-1-2025 al 7-10-2026, ya pasado, y se renueva por condición, no cada semana (decisión del consultor del 2026-10-03, stable/F36s-renovar-cierres; docs/runbooks/RENOVAR-CIERRES.md). La condición 2 la cumple la lectura de SymbolInfoSessionTrade de R6a.1 (EA-CONEXION.md §11, el journal de la demo del 2026-10-21 en anexos/EA-CONEXION/demo-20261021-cierre/), y R6a.5 la usa (ADR-0082 D6).

### Pendientes heredados (sin verificar)

Del Next Action viejo, sin evidencia de estar hechos; texto entero: `docs/state/HISTORIA.md`;
criterio de salida: `docs/state/README.md`.

- 6. FEBRERO NO SE TOCA Y NO SE DESCARGA. Unico mes ciego limpio confirmado por el trader. Bajar sus velas es…
- 7. JUNIO, LA GUARDIA Y LOS ONCE DIAS. La guardia de `stable/F14-cobertura` saca junio del universo de un…
- 8. EL BRIEF PARA ABRIR LOS 4 `dev` DE SEPTIEMBRE, que es lo unico que se puede abrir de ese material y no se…
- 9. LA CITA QUE YA TENEMOS CON UN PROBLEMA, y no es una deuda abstracta: RE-DESCARGAR UN MES ROMPE `kit build`…
- 27. Para Aleks con FTMO: la «maximum capital allocation rule» y el asterisco de «USD/LOT*» (hoja de ruta, A.2); la medida de ADR-0090 §3 casa con leer «commission: 5» como ida y vuelta.
## Known Ambiguities
Las ABIERTAS, exactamente (`tests/unit/test_kit.py`); de donde salen: `docs/state/README.md`.

| Id | Ambiguedad | Clase | Bloqueante | Resuelve en |
|---|---|---|---|---|
| A-13 | break even al toque o con cuerpo | pregunta | no | F11, F23, F26 |
| A-16 | cuanto se separan las velas de Oanda de las de Dukascopy | medicion | no | F26 |
| A-35 | cuándo un pivote de M15 está formado | pregunta | si | F19, F20 |
| A-43 | si una liquidez de M15 tomada antes de las 7 cuenta para operar después | pregunta | no | F19, F20 |
| A-48 | qué velas forman el bloque de la caja | pregunta | no | F20, F21 |
| A-53 | la orden sin llenar cuando el precio toma otra liquidez de M15 | pregunta | no | F20, F22 |
| A-54 | qué cuenta FTMO como petición al servidor y con qué margen frena el bot | medicion | no | F33 |
| A-55 | qué hace FTMO con las órdenes pendientes antes de un cierre largo, y qué mercado cuenta | medicion | no | F33 |
| A-56 | la regla del objetivo dicha por el trader frente a lo que mide su material | medicion | no | F26 |
| A-58 | qué alto y qué bajo forman el rango de H4 cuando una H4 lo rompe | pregunta | no | F18 |
| A-59 | qué haces con la orden cuando se forma la caja y el precio ya está más allá del 0 | pregunta | no | F20, F22 |

Candidatas a ambiguedad sin abrir (de «Open Questions», tal cual):
- Candidatas a ambiguedad de docs/validation/DISENO-ENTRADA-RUPTURA.md §2.8 (2026-09-28, ADR-0056), SIN ABRIR: C1 que hace con la orden pendiente cuando aparece una caja nueva (v7 n.o 2 redibujo la caja con la orden puesta); C2 y C3 abiertas como A-48 y A-49 (A-49 RESUELTA por la sesión 6); C4 el stop en dos tiempos y la orden sin stop de v8 n.o 1 (toca A-18 y A-11); C5 la caja frente a la toma de M15 (hay una caja anterior a la toma del productor; toca RN-004, RN-008 y A-29); C6 la orden 2 puntos mas alla del 0 en v7 n.o 3 (toca A-36); C7 cuanto vive una orden stop sin llenar.

## Technical Debt
La deuda abierta vive en docs/state/DEUDA.md (una línea por deuda).

## Reglas vivas
Las que solo vivian aqui y se quedan (`docs/state/README.md`). Change Regimes de los manifiestos, el LF y UTF-8, Decisions and Rationale y Known Issues: `docs/runbooks/DECISIONES-DE-PROCESO.md`, en sus secciones del mismo nombre.

### Change Regimes (must be respected), lo que CLAUDE.md no dice
- knowledge/cases/holdout/{1,2,3}/ → tres particiones reservadas; cada una se abre una sola vez. QUE CUENTA COMO ABRIRLA, quien lo autoriza y que se hace ante una exposicion: `knowledge/cases/holdout/README.md` (ADR-0021). No se lee desde ningun sitio salvo la puerta `botsito.cases.holdout`, que se niega sin `PREREGISTRO.md` relleno y sin autorizacion commiteada por particion; la guarda de `tests/conftest.py` vigila a cualquier llamante durante los tests, y `kit build` / `kit check` declaran las velas de dias reservados que leen, que no es abrir (ADR-0021, ADR-0033).

### Things That Must Not Be Changed
- Regimenes de cambio de knowledge/. · Pureza de domain/. · Parametros no se optimizan contra resultados.
- La rentabilidad pre-registrada de ADR-0092, medida una vez sobre meses que el bot no ha visto, precede a todo lo que decida operaciones en vivo (F29, F30 y lo de F31-F32 que dependa de ellos), y la fidelidad sigue siendo la herramienta de construcción; la capa de plataforma de ADR-0082, que nunca decide una operación, puede ir antes.
- La firma y el tipo de cuenta (FTMO 2-Step Swing, ADR-0026) no se cambian sin ADR: el tipo se elige EN LA COMPRA, Standard -> Swing no existe, y con Standard vuelve la restriccion de noticias entera (calendario, RN-028, `filtro_noticias`).

## Completed Features
Las cerradas desde el ultimo archivo; el cierre no anade nada (`docs/state/README.md`).
— ninguna desde el Archivo 106 (2026-12-09).

## Change Log
Las entradas desde el ultimo archivo; el cierre no anade ninguna (`docs/state/README.md`).
— ninguna desde el Archivo 106 (2026-12-09).
