# Deuda técnica abierta

Una linea por deuda ABIERTA; texto entero y criterio de salida: `docs/state/README.md`.

Hasta el 2026-12-08 era la sección «Technical Debt» de `PROJECT_STATE.md`. Salió aquí entera, en
su orden y byte a byte, en `trabajo/deuda-a-su-fichero` (`docs/validation/DEUDA-A-SU-FICHERO.md`),
por decisión de Aleks del mismo día; en `PROJECT_STATE.md` queda el encabezado con una línea que
apunta aquí.

El régimen (`docs/state/README.md`, «Que sale de PROJECT_STATE, y con que criterio»): una deuda
nueva entra con su línea, que apunta a su informe; una pagada, repetida, sustituida o que no es
deuda SALE a `docs/state/HISTORIA.md` con las condiciones (a) a (d), bajo su encabezado. La
condición (e) ACORTADA ya no se aplica a deudas nuevas; las líneas que la llevan («entera en
HISTORIA, Technical Debt ACORTADA») tienen su texto entero en HISTORIA. Se edita en la rama, en el
commit que paga o anota la deuda o en el `chore(cierre)`, y NUNCA en el commit de estado de `main`
(`state check`, regla 5). Antes de tocar una pieza se buscan aquí las deudas que la nombran
(`CLAUDE.md`, «Por donde se empieza»; skill `fase-cero`).

Guardias: `tests/unit/test_deuda.py` (esta forma: la cabecera y, tras ella, solo viñetas de una
línea; y el puntero de `PROJECT_STATE.md`), `tests/unit/test_project_state_rutas.py` (las rutas
citadas existen) e `ids_citados` (los ids, como en todo `docs/`). No es un documento vivo de
`tests/contract/test_documentos_vivos.py`: cada línea lleva las cifras del día en que se anotó.

- El texto de julio provisional cita a T, que ya no existe. S-14 ya está decidida: límite declarado, sin rama (ADR-0102, punto 8). Falta reescribir ese texto, que vive en knowledge/ (VAD-JULIO.md; entera en HISTORIA, Technical Debt ACORTADA). Dueño: la próxima rama con knowledge/cases/ en su contrato.
- Hoy un mes no puede salir de `knowledge/cases/meses_reservados.yaml` (holdout.py lo niega sin excepción) … (CUARENTENA-POR-CONDICION-2.md, respuesta del consultor a la PARADA de la fase 0, punto 2; entera en HISTORIA, Technical Debt ACORTADA)
- El validador del journal (v1, v2 y v3) vive en `botsito.mql5bridge`, que `engine` no puede importar (import-linter): cuando F23 lo necesite, el esquema baja a una capa que `engine` vea, en su rama y tocando pyproject.toml (EA-CONEXION.md, respuesta a la PARADA, punto 4).
- El EA v3 de R6a.8 … (REJILLA-H4.md, «Para la orden de cierre», 5; entera en HISTORIA, Technical Debt ACORTADA)
- La guardia niega a un guion nuevo dos falsos positivos, que lanza Aleks con «!» … (CAPA-GENERADA.md, «La guardia»; entera en HISTORIA, Technical Debt ACORTADA)
- El bróker simulado reserva margen por cada pendiente stop viva y comprueba el margen al colocarla (ADR-0081 §4) … (DEMO-EJECUCIONES-2-3.md §0.f; entera en HISTORIA, Technical Debt ACORTADA)
- Los docstrings de `scripts/viabilidad_trader.py:11` («5 USD por lote en cada lado») y `scripts/viabilidad_comision.py:45` («10 (perfil)») … (DEMO-EJECUCIONES-2-3.md §3.1; entera en HISTORIA, Technical Debt ACORTADA)
- La comprobación del LF final en `UltimaLinea` (`mql5/Include/Botsito/Capa/Journal.mqh`) es redundante con la del formato: ninguna prueba la caza sola (EA-CONEXION.md §6, rotura r3).
- Que el EA reinicie sus globales tras un cambio de símbolo (el defecto de la demo del 2026-10-20) … (EA-CONEXION.md §10; entera en HISTORIA, Technical Debt ACORTADA)
- La guardia no mira las herramientas que leen un fichero local fuera de Read/Grep/Glob/Bash/PowerShell/Monitor … (GUARDIA-G1.md §1.j; entera en HISTORIA, Technical Debt ACORTADA)
- Riesgo residual de `trabajo/guardia-g1` (§4.3) … (entera en HISTORIA, Technical Debt ACORTADA)
- Riesgo residual de C (§5): una ruta compuesta a través de una función propia, de un dato leído o de un nombre asignado más de una vez no se calcula … (entera en HISTORIA, Technical Debt ACORTADA)
- Riesgo residual de B (§5): solo Python; `node`, `perl` y demás siguen sin resolver lo que cargan … (entera en HISTORIA, Technical Debt ACORTADA)
- Los guiones de la plataforma (`contrato_rama.py`, `sello_make_check.py`, `instalar_hooks.py`, `pico_memoria.py`, `huso_por_velas.py`) … (GUARDIA-G1.md §6.4; entera en HISTORIA, Technical Debt ACORTADA)
- Riesgo residual de la excepción de la carga por ruta (revisor, A2; GUARDIA-G1.md §6.2) … (entera en HISTORIA, Technical Debt ACORTADA)
- Riesgo residual de ADR-0088 (revisor, B7) … (entera en HISTORIA, Technical Debt ACORTADA)
- ADR 0087 (S-15, no existe) sigue en los `ids-inexistentes` del encargo y del informe de trabajo/activar-sesion-05-motor; lo saca la rama que lo cree.
- RN-019 no dispara nunca en el motor: su forma pide `por: activacion_sin_ruptura` y la orden stop lleva `por = primer_esquema` (zonas.py) … (PUNTO-USADO.md §1.h; entera en HISTORIA, Technical Debt ACORTADA)
- La nota de RN-019 (strategy_spec.yaml, hacia :1840) dice que A-31 lo pregunta, y A-31 está RESUELTA desde el 2026-09-29 (PUNTO-USADO.md §1.h).
- Una zona del productor reutilizada en un escenario nuevo (misma caja del mismo punto tras una toma nueva) … (PUNTO-USADO.md §1.c y §4.f; entera en HISTORIA, Technical Debt ACORTADA)
- El visor no conecta `--diagnostico-cuenta-diaria` (cli.py: la valida `_diagnostico_de`, :2250-2261; el arnés la aplica, :2438; `motor_visor`, :2479, no) … (VISOR-CONSTRUCCION.md §4.3; entera en HISTORIA, Technical Debt ACORTADA)
- Sin guardia contra fechas de días ocultos en lo que añade una rama. … (GUARDIAS-HOLDOUT.md §4.3 y §9; entera en HISTORIA, Technical Debt ACORTADA)
- VISOR-DIAS.md no recoge las opciones de diagnóstico del visor ni que calienta con el M1 del mes anterior (VISOR-CONSTRUCCION.md §4.3).
- El visor no enseña las H4 que el sesgo salta por el color (ADR-0080 §10; VISOR-CONSTRUCCION.md §4.3).
- `test_visor.py` y `test_preparar_a35.py` hacen leer el M1 de marzo (calienta abril) … (VISOR-CONSTRUCCION.md §4.3; XDIST-MAKE-CHECK.md; entera en HISTORIA, Technical Debt ACORTADA)
- pytest-xdist está en dev y no en make check (XDIST-MAKE-CHECK.md).
- `motor visor --hasta` no recorta las H4 de contexto, las listas ni el resumen del bróker (VISOR-CONSTRUCCION.md §4.3).
- `arnes.dias_de_mercado` lee para calentar el M1 entero de marzo y de junio (días reservados) en cada corrida del arnés y cada make check, sin declararlo; declarado en HOLDOUT-EXPOSICIONES (2026-10-14); la línea LECTURA: va a G.2 (CORRIDA-CONSTRUCCION.md §1.c).
- El docstring de `engine/freno.py:7-8` dice que el adaptador real de MetaTrader usará la misma clase; ADR-0082 lo enmienda (el EA la porta). Lo paga R6a.4 (PLATAFORMA-ADELANTADA.md).
- La guardia no niega leer con Read las crudas de data/transcripciones/ de un vídeo sin cuarentena ni tramos (VIDEO-JULIO.md §10.8).
- La forma de medida de ffmpeg de la guardia no admite -ss/-t sobre un tramo de un vídeo del corpus: falso positivo de la lista cerrada de GUARDIA-FFMPEG (VIDEO-JULIO.md, respuesta a las PARADAS 2 y 3).
- Un fotograma dentro de un tramo no citable se puede abrir: la guardia niega corpus frames show en el tramo, pero no el Read del PNG por su ruta, y la CLI imprime la ruta (VIDEO-JULIO.md §11.1).
- La ingesta asigna la sesión con el reloj del registro y no con el congelado del artefacto; hoy son el mismo. Antes de cambiar reloj_sesiones en el registro, la ingesta pasa a leer el congelado (CASES-REJILLA.md).
- Sin git callan, sin aviso, las comprobaciones que leen git fuera de validation/ y no pasan por Historial: las anclas de paquetes, fidelidad y dev-visto y la subida de spec_version (docs/validation/HISTORIAL-SIN-GIT.md §3 y §6.1).
- RN-029 a RN-032 citan de relleno ev-v4-012524-0ef85a89 (FundedNext): las sostienen el reglamento de FTMO y ADR-0026/0031, y una regla no admite fuente documental (docs/validation/REABRIR-Y-FUENTE-DOCUMENTAL.md §4.4).
- La condición 2 de ADR-0042 §2 (la lectura COMPLETA del libro, declarada) … (falso positivo medido con enero, ENTRADA-ENERO.md §0.b; entera en HISTORIA, Technical Debt ACORTADA)
- `engine/simulador_config.py` busca el spread supuesto de `llenado.yaml` por la hora de PARED de Europe/Madrid, no por la rejilla … (ENTRADA-ENERO.md §0.c; entera en HISTORIA, Technical Debt ACORTADA)
- LA GRAMATICA DEL KIT PASA A LA UNIDAD OPERACION (2026-09-25, ADR-0047).
- `scripts/v5_criterio.py` SOLO RECONOCE CAJAS DE VENTA (2026-09-23):
- NADA COMPRUEBA MECANICAMENTE QUE EL CUERPO DE UN INFORME CERRADO NO CAMBIE (2026-09-22, `trabajo/guardia-ids-docs`).
- LA SERIE DEL TRADER ES OANDA Y LA NUESTRA DUKASCOPY (2026-09-21, rama de abril; el reloj quedó corregido el 2026-10-06, ADR-0069).
- LA GUARDIA DE `cobertura_material` EN `universo()` ES MAS ESTRICTA DE LO QUE ADR-0025 SOSTIENE (2026-09-21, y el defecto es de la rama del dia anterior).
- EL `no_trade` POR AUSENCIA NO ESTA DECIDIDO, Y NO ENTRA EN LA RAMA DE MAYO (2026-09-21): ADR-0102 no lo decide; su mitad de S-14 (sesión 5) es ya un límite declarado (ADR-0102, punto 8) (ACTIVAR-SESION-05.md §0.b.7; entera en HISTORIA, Technical Debt ACORTADA)
- `fecha_grabacion` TIENE QUE SER UN EJE DE PRIMERA CLASE, Y EL DETECTOR DE CONTRADICCIONES TIENE QUE ORDENAR POR ELLA (2026-09-21, deuda con nombre puesta por el consultor).
- BUSCAR EN EL CORPUS ANTES DE REDACTAR CUALQUIER AMBIGUEDAD, Y ESCRIBIR QUE SE BUSCO (2026-09-21, rama F14a).
- EL DIA QUE UN CAMINO GUARDE MATERIAL EN `knowledge/cases/<camino>/`, NECESITA LECTOR GUARDADO ANTES DE QUE ESE FICHERO SE COMMITEE (2026-09-21, rama de la puerta por pregunta; enmienda de ADR-0033, informe §5).
- `lectura_de_velas` SIGUE LEYENDO EL `config.yaml` DE HOY para el prefijo del kit (2026-09-21, rama de los cupos congelados, informe §7).
- UN TOKEN NO PUEDE DECLARAR QUIEN LO PRODUCE, Y LOS PREDICADOS DE `fuente: mercado` NO PASAN POR COMPROBACION DE ALCANZABILIDAD (2026-09-20, rama de la liquidez de M15, informe §4).
- UNA `pregunta` DE AMBIGUEDAD PUEDE NOMBRAR UN INSTANTE DEL CORPUS SIN ENLAZAR SU ITEM, Y NINGUNA GUARDIA SE QUEJA (2026-09-20, rama de la liquidez de M15, informe §8).
- EL PUNTO CIEGO DEL DETECTOR DE CONTRADICCIONES, TERCERA APARICION (2026-09-20).
- EL DETECTOR DE CONTRADICCIONES NO VE LOS TEMAS HERMANOS (2026-09-17, rama del breaker de M1, informe §5).
- LA VIA DE PROPUESTA NO ADMITE `supersede` (2026-09-17, rama del breaker de M1, informe §3).
- UN CONFIRM SOBRE UN ITEM SUPERSEDIDO QUEDA INVISIBLE Y SIN AVISO (2026-09-17, rama del breaker de M1, informe §2).
- Copia de seguridad de las crudas y los WAV … falta v18 a v23 (entera en HISTORIA, Technical Debt ACORTADA)
- kb find devuelve la transcripción de v23, que no es evidencia (fuentes.yaml, v23).
- La transcripción de v22 es texto del ASR sobre música; kb find y transcript show la devuelven; no se cita ni localiza (fuentes.yaml, v22).
- A-35, ABIERTA y bloqueante: respondida en parte el 2026-12-01 y el 2026-12-02; congelada por ADR-0102, punto 3 (la sesión 9, R4.6, no se graba).
- test_cuarentena.py no ve leer la cruda por subíndice (RESPUESTAS-TRADER-2026-12-01.md, 0.0.6).
- Riesgos residuales del alias de la raíz (GUARDIA-ALIAS.md §5): si `os.path.realpath` lanza OSError la guardia compara la forma sin prefijos … (entera en HISTORIA, Technical Debt ACORTADA)
- Las cotizaciones sin tick del bróker no usan la misma vela. En el cierre de la M1 k, Mercado.cotizacion (precio_invalido y stops_level, ADR-0057 §4) … (RESPALDO-M1.md §0.a y §0.b; entera en HISTORIA, Technical Debt ACORTADA)
- La zona que RN-005 liga al escenario vigente en el mismo cierre de M1 en que RN-004 abre uno nuevo se queda en el escenario anterior, y su stop cuenta en los cartuchos de ese (2026-07-03 09:23 y 09:35, zona:46 y zona:51; TRAZAS-ABLACION.md F5): la deuda de la zona reutilizada de PUNTO-USADO.md §1.c y §4.f en su forma directa; no se toca sin la regla del trader.
- La comparación de `motor decisiones` mira cada operación por (día, sesión, lado, instante, entrada) y no su lote, su stop ni su objetivo: un cambio de lote solo se ve si mueve las no enviadas, los rechazos o las cuentas suspendidas (TRAZAS-ABLACION.md F4.3).
- El `toca_colocar_orden_limite` sintético de tests/unit/test_cableado.py guarda en una clausura que ya dio SÍ y solo coloca en la primera corrida del proceso; los tests que corren el día dos veces usan uno sin estado (TRAZAS-ABLACION.md F2).
- `motor laminas` no dice el esquema: con la orden en el punto, `zona_del_punto` crea toda zona con `por = primer_esquema` (zonas.py:414-416); la frase vuelve cuando el motor distinga los dos esquemas (LAMINAS.md, respuesta a la PARADA final, 1).
- Un texto que ADR-0093 deja viejo y que trabajo/preparacion-sesion-7 no podía tocar … (PREPARACION-SESION-7.md §0.2, H8; el de engine/decisiones.py lo corrigió trabajo/activar-sesion-08; entera en HISTORIA, Technical Debt ACORTADA)
- `motor laminas`: la CLI solo se prueba entera con las velas reales (LAMINAS.md, F4.3) … (entera en HISTORIA, Technical Debt ACORTADA)
- La guardia toma por ruta una barra dentro de una cadena que no es una ruta (una etiqueta de cierre HTML, « / » entre espacios) … (LAMINAS.md, «Aplicación de la respuesta a la PARADA final», al final; LAMINAS.md, respuesta tras revisar la v4, 6; entera en HISTORIA, Technical Debt ACORTADA)
- `feedback pending` lista como pendientes los CORRECT antiguos de una regla que ya cita otro (RN-003; ACTIVAR-SESION-07.md F1.1).
- El sesgo de 20 sesiones de enero con menos de 60 H4 cargadas depende del arranque (ACTIVAR-SESION-07.md F1.3).
- El texto del sesgo del visor no tiene test (revisor de trabajo/activar-sesion-07, b7).
- Los guiones de los anexos no pasan por lint en make check.
- b1: la lámina calla la segunda causa de tope si también se cumple (0 casos en la 7b; LAMINAS-7B.md F2).
- motor laminas da LaminaError si RN-004 abre escenario en el cierre en que RN-016 o RN-001 dispararon por los intentos (0 casos en la 7a y la 7b; LAMINAS-7B.md F2).
- No existe el comando que mida F26 sobre una partición: la puerta protege solo `kit kappa --incluir-holdout`, y el arnés y la ingesta excluyen lo oculto. Dueño: la rama del comando de medida, que hereda de la puerta una partición por pregunta (F40g) (ADR-0096 §4).
- El libro de septiembre no está en libros.yaml: no se lee, ni por la puerta, sin su declaración (ADR-0039). Dueño: la rama que vaya a leer septiembre.
- El día quemado de holdout-2 no está en retirados.yaml (lo excluyen HOLDOUT-EXPOSICIONES, «Lo que esto obliga», 4, y PREREGISTRO.md) y casos_medidos lo cuenta. Dueño: la rama que dé uso a holdout-2 lo retira antes (ADR-0096 §2).
- Tests que no miran el estado en los días sin ticks (`test_sello_respaldo`; ACTIVAR-SESION-08.md, F2). Dueño: la rama que vuelva a tocar el respaldo M1 o test_sello_respaldo.
- ExportarTicksFTMO.mq5 pide la M1 con CopyRates una vez, sin reintento ni error en el control (F17-CORRIDA-HISTORIAL.md, PARADA 1).
- `modificaciones_en_historial` no vigila las rutas que git entrecomilla ni decide bien las que llevan *, ? o [ (VALIDAR-EN-LOTE.md, «Lo que no se pudo medir o decidir», 3 y 12).
- Restos desfasados que trabajo/limpieza-tests-ci no tocó … (LIMPIEZA-TESTS-CI.md, «Lo que no se pudo medir o decidir»; entera en HISTORIA, Technical Debt ACORTADA)
- El lector de libros salta sin contar una fila con la fecha vacía, y el recuento declarado de medir_premisa_costes.py no la ve (PREPARACION-JULIO-2024.md).
- HOLDOUT-EXPOSICIONES.md, ADR-0021, ADR-0037, src/botsito/corpus/libro.py y varios tests llevan fechas o cifras de días reservados que cualquier sesión lee, y la guardia no lo cubre (GRABADOR-SIN-BUCLE.md).
- Grabador F17 1.1: sin prueba dinámica (D9), la reverificación del lunes sin medir y lo que quedó fuera (D10): GRABADOR-SIN-BUCLE.md, «Para la orden de cierre». La prueba gratuita en la que corría terminó el 2026-12-11, desactivada por no abrir ninguna operación en 7 días (dato de Aleks y del consultor). Dueño: la rama de la lectura del grabador, en la próxima prueba gratuita.
- Quedan remisiones viejas a «PROJECT_STATE.md, Technical Debt» en ficheros que la mudanza de la deuda no tocó (DEUDA-A-SU-FICHERO.md, «Las menciones que no se persiguen» y «Lo que no se pudo medir o decidir»): varios ADR, docs/runbooks/DECISIONES-DE-PROCESO.md y los demás que ese informe lista. Dueño: la próxima rama que toque cada fichero vivo (los registros y los congelados no se editan); en un ADR, solo con recuadro.
- La pregunta de A-56 en knowledge/spec/ambiguedades.yaml lleva, según el diagnóstico sin rama del 2026-12-09 (terreno 7), un agregado por mes sobre un rango que incluye un mes con días reservados; el consultor no lo ha leído ni comprobado, y lo ve cualquiera que lea la spec. Falta saber de dónde sale, si su rama lo declaró y si tiene que salir del texto (docs/runbooks/AMBIGUEDADES.md). Dueño: la próxima rama que toque ambiguedades.yaml, por encargo del consultor.
- Del repaso de los cierres de F40f a F40j queda sin escribir, de lo que lista CIERRE-ESCRITO.md, «Para la orden de cierre», 4: H3 (el plan de Aleks en el registro del cierre); E6 y P6 (el revisor tras la CI, sin comprobación); P5 (la lista de los guiones que escribieron en el repo, con su clon); que el auditor contraste con la guardia los comandos que el encargo manda ejecutar; «fronteras y cifras» del revisor; y P10 (las citas de línea desplazadas). Lo demás lo pagó trabajo/textos-de-infraestructura, o lo decidió de otra forma con su D3 (TEXTOS-DE-INFRAESTRUCTURA.md, «Para la orden de cierre», 1). Dueño: la próxima rama de guardias.
- En make check, mypy no pasa por scripts/, salvo por scripts/contrato_rama.py (COPIA-DEL-JOURNAL.md, 0.0, afirmación 12); REJILLA-H4.md daba esta deuda por anotada y no lo estaba. Dueño: la próxima rama de infraestructura que toque el Makefile.
- La guardia toma por la carpeta actual un literal «.» que no es argumento de nada que abra ficheros, y niega el guion que lo lleva (COPIA-DEL-JOURNAL.md, «Las negativas de la guardia», 3). Dueño: la próxima rama de guardias.
- Las pruebas del script de la capa (BotsitoPruebasCapa.mq5) siguen sin repetirse en el build 6380 en el que corría el EA (REJILLA-H4.md, «Para la orden de cierre», 11): las ocasiones del 2026-12-07 y del 2026-12-10 no se aprovecharon (LECTURA-REJILLA-H4.md, D8), y la prueba gratuita terminó el 2026-12-11. Dueño: quien monte la próxima prueba gratuita, con el mismo .ex5, el golden v3 y el build del día apuntado.
- El EA v3 da la vela H4 por escrita aunque JournalEscribir falle (mql5/Experts/Botsito.mq5, EscribirVelaH4, no mira lo que devuelve, y g_ultima_h4 impide reintentarla en esa sesión del EA): con el disco lleno puede faltar una apertura sin rastro en el journal. Solo resta aperturas. Qué hace MQL5 con el disco lleno no está medido (LECTURA-REJILLA-H4.md, 0.0, afirmación 12). Dueño: la próxima rama que toque el EA.
- Las descripciones de anclaje_h4 y de broker_dst en knowledge/spec/parametros.yaml quedan viejas: la primera dice que la verificación contra la rejilla H4 real sigue sin hacer y la segunda, que la mide R6a.8; la hizo trabajo/lectura-rejilla-h4 (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 7). Dueño: la próxima rama con knowledge/spec/ en su contrato, sin tocar valor ni estado.
- REJILLA-H4.md, «Para la orden de cierre», 13, describe el caso de borde del orden sin la condición del tick, y pide un recuadro de corrección; y mql5/JOURNAL.md:10 dice «cualquier cosa» donde la regla es la de las constantes del formato (LECTURA-REJILLA-H4.md, «Para la orden de cierre», 11 y 12). Dueño: la próxima rama que toque mql5/JOURNAL.md.
- Qué se hace si un cierre se corta (la sesión muere entre el PASO 1 y el borrado final) no está escrito en docs/runbooks/RITUAL.md ni en las skills cerrar-rama y retomar-rama; el precedente, según el consultor y sin rastro en ningún informe, es el cierre de trabajo/copia-del-journal, cortado por un reinicio de la máquina y retomado midiendo primero y con un /cerrar-rama nuevo de Aleks. Salió del encargo de trabajo/textos-de-infraestructura (docs/encargos/trabajo-textos-de-infraestructura.md, «QUÉ NO CAMBIA») porque, según el consultor, su tabla de estados pide un ensayo en un git clone (C5 de su orden de cierre). Dueño: la próxima rama de textos de infraestructura.
- De trabajo/textos-de-infraestructura y trabajo/restos-de-textos queda sin resolver: la remisión vieja a «PROJECT_STATE.md, Technical Debt» de docs/runbooks/DECISIONES-DE-PROCESO.md:28 (también de la deuda de las remisiones viejas); que el test de las citas de RITUAL de tests/unit/test_skills.py da por buena una cita corta (cualquier prefijo de un encabezado); que cinco ficheros que D4a de trabajo/restos-de-textos no tocó nombran knowledge/spec/ambiguedades.yaml sin remitir al veto de docs/runbooks/LECTURA.md (RESTOS-DE-TEXTOS.md, «Para la orden de cierre», 1); y que los bloques de docs/runbooks/RITUAL.md de la fila de HOLDOUT del día y del chore(cierre) van sin la línea de coautoría, que el chore(cierre) de F40n sí llevó, y solo el del commit de estado dice que es a propósito (RESTOS-DE-TEXTOS.md, «Para Aleks», 1). Dueño: la próxima rama de textos de infraestructura.
- La lista «Lo que hereda la rama de entrada de julio de 2024» (PREPARACION-JULIO-2024.md) se queda sin su rama, porque julio de 2024 en EURUSD no se hace (ADR-0102, punto 3). Dueño: la rama de entrada de julio de 2024 en NAS100, que toma de ella lo que valga, con el número con que se lee el minuto.
- Textos que ADR-0102 deja viejos y que su rama no podía tocar: docs/sesion-9/PREGUNTAS.md:8-10 («no se graba hasta que el ADR resuelva la salida C», que ahora se lee como permiso) y ADR-0101, punto 2; y, de antes, instrumento, en knowledge/spec/parametros.yaml, que cita un registro supersedido (6eceb844; el vigente es fb-2026-09-09-sesion-01-4418c127) (ADR-PREMISA-NASDAQ.md, «Para la orden de cierre», 37). Dueño: la próxima rama que tenga cada uno en su contrato.
- USATECHIDXUSD, el símbolo de Dukascopy del NAS100, tiene 13 caracteres y _SIMBOLO admite 12 (src/botsito/data/dataset.py:59 y src/botsito/data/ticks.py:67) (ADR-PREMISA-NASDAQ.md, «La orden de cierre y el PASO 1»). Dueño: la rama de entrada de NAS100.
- El exportador y el lector de F17 no admiten meses fuera de construccion, así que hoy no hay vía para leer el historial de US100.cash de 2024 (docs/plan/PREMISA-NASDAQ.yaml, costes_reales). Dueño: la rama que lea ese historial.
- El lector único de los libros (src/botsito/corpus/libro.py) da por buenos, sin decirlo, un libro con la pestaña o una columna repetida, la hoja por su orden y no por su relación, un texto compartido (da su índice), un booleano (1), una fórmula sin valor y una celda sin su referencia (nada); medido con libros inventados (COMANDO-PREMISA-NASDAQ.md, «W5 · Atacar»). scripts/medir_premisa_nasdaq.py lo mira por su cuenta (comprobar_por_dentro); lo demás que lee libros, no. Dueño: la próxima rama que toque el lector, que después puede quitar esa función.
- scripts/medir_premisa_nasdaq.py no ve una celda de precio en otra escala dentro de un mes, ni la misma escala mal puesta en todos (COMANDO-PREMISA-NASDAQ.md, DU30 y DU31). Dueño: la rama de entrada de NAS100.
- No hay ningún programa que saque de un vídeo la lista de sus operaciones ni que la case con el libro según cuando_vale de docs/plan/PREMISA-NASDAQ.yaml; en los libros anteriores se comparó operación por operación, sin programa (VIDEO-JULIO.md y VOZ-ENERO-2024.md). Dueño: la rama de entrada de NAS100 o la de su vídeo.
- La guardia no ve un libro, un vídeo o un texto de NAS100 sin la marca metido en la carpeta «Backtest enero 2024», que es la de EURUSD y se lee (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 1). Dueño: la rama de entrada de NAS100 de enero de 2024.
- La guardia no reconoce lo de NAS100 que no lo dice en su nombre: fuera del material, una carpeta sin «Backtest» y sin la marca, una «Backtest julio» sin año y los textos e imágenes de una carpeta con la marca y sin mes, como «nasdaq»; dentro, una carpeta que no diga su mes con el año y un vídeo suelto sin la marca (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 2). Dueño: Aleks, que nombra las carpetas.
- Una búsqueda recursiva desde una carpeta que contiene el repo, como el Escritorio, se decide como la raíz y no recorre lo que espera al lado (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 3). Dueño: la próxima rama de guardias.
- La guardia niega de más un guion nuevo que nombre suelto «nas100_2024-07.csv» o el libro de enero de 2024 sin su carpeta, un CSV de velas o una salida con la marca fuera de data/, y nombres que acaban en la marca por casualidad, como «status100.csv» (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 4). Dueño: la rama de entrada de NAS100.
- Read sin limit sobre una cruda con tramos no citables: la guardia cuenta 2.000 líneas, y la herramienta puede leer más desde que su tope es por tokens (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 5). Dueño: la próxima rama de guardias.
- Si falta o queda vacío ficheros_con_ocultos.txt, tramos_no_citables.yaml o un particiones.yaml, o queda vacío fuentes.yaml, la guardia sigue con la lista vacía y deja pasar lo que esa lista protegía; fuentes.yaml borrado sí bloquea (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 6). Dueño: la próxima rama de guardias.
- solo_lectura.py no ve varias formas de escribir: dentro de un $(...), un acento grave, bash -c o xargs; find -delete y -exec; >& y <> a un fichero; --output de git log y git show; git symbolic-ref con dos nombres; sed --in-place y sort -o (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 7). Dueño: la próxima rama de guardias.
- La guardia da por vacía una carpeta que no consigue listar (os.walk sin onerror y el iterdir de _ruta_real), y numera las líneas de una cruda con splitlines: un separador raro (U+2028, U+0085, salto de página) antes de un tramo no citable corre la cuenta y deja leer líneas suyas (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 8). Dueño: la próxima rama de guardias.
- El analizador de Bash de la guardia no sigue algunas formas y deja leer cualquier material protegido: cp -t, un < detrás de un bloque o dentro de $(<f), el cd que vuelve o que falla, ${S:-ruta} y S+=, git diff --no-index con un fichero de fuera, grep -d recurse, find -L, y $(git rev-parse ...) pegado a una ruta (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 9). Dueño: la próxima rama de guardias.
- El analizador de PowerShell de la guardia no sigue una ruta con los espacios escapados con acento grave, ni una cadena concatenada con un método, ni git -C con grep --no-index (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 10). Dueño: la próxima rama de guardias.
- La guardia no reconoce como carpeta una ruta de más de 260 caracteres, y sus recorridos no entran en una unión de nombre neutro que grep -R sí sigue (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 11). Dueño: la próxima rama de guardias.
- Si git falla al decir la rama, la guardia deja pasar git add -A y git commit -a en main; detrás queda el hook pre-commit (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 12). Dueño: la próxima rama de guardias.
- El onFailure del hook de los agentes revisor y auditor-encargo está puesto y con test, pero no se ha visto actuar en vivo (GUARDIA-BLOQUEA.md, «Los huecos que quedan», 13). Dueño: la próxima rama de guardias.
