# Encargo · trabajo/adr-premisa-nasdaq

Dado por Aleks (consultor) el 2026-12-21, en un solo mensaje con dos textos pegados (el encargo y
un AÑADIDO), recibido a las 17:30 de Lima (`date`). Copiados tal cual, uno detrás de otro. El ADR
que el encargo manda escribir fue declarado aquí en un bloque `ids-inexistentes`, como exige
`knowledge validate`, y el bloque salió en el commit que creó el ADR. Un segundo añadido, A8, llegó
el mismo día, antes de ese commit, y va al final.

## El encargo

> Modelo: Opus 5.6 · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor (la fecha y la hora de recepción las pones tú con date), pasado por su auditor independiente. Rama: trabajo/adr-premisa-nasdaq. Tag previsto al cerrar: stable/F40p-adr-premisa-nasdaq (no se crea en esta rama). Ábrela con la skill abrir-rama y copia este encargo tal cual a docs/encargos/trabajo-adr-premisa-nasdaq.md, con ADR-0102 en su bloque ids-inexistentes. Ese bloque solo exime al documento que lo lleva: el informe de la fase 0 lleva el suyo si lo cita, y PROJECT_STATE.md y la fila de HOLDOUT no lo nombran antes de que exista. En el commit que crea el ADR salen todos los bloques. Antes de nada, revisa /model. Nunca cierres.
>
> POR QUÉ AHORA
> Aleks y el trader decidieron el 2026-12-20 dejar de perseguir los costes del EURUSD en M1 y probar la estrategia en el Nasdaq. El trader está haciendo ya el backtest de julio de 2024 en el NAS100, y el libro puede llegar mañana por la noche. Lo que se lea de él tiene que estar escrito ANTES de que llegue, como se hizo con ADR-0100. Es el ADR de la salida C que pide ADR-0099 §7 (R4.7), y su plazo ya pasó.
>
> Es una rama de documentos y un criterio: no abre material, no baja velas, no toca el motor ni la spec y no mide nada. Corre de noche sin esperas previstas.
>
> BASE (compruébala con git antes del primer commit; si algo no cuadra, detente y dilo)
> - main y origin/main en 8ab8e8e9, sobre el merge 969cfa21 del tag stable/F40o-restos-de-textos; árbol limpio; ninguna otra rama en local ni en origin.
> - PROJECT_STATE.md pesa 10.128 bytes y dice 2445 funciones de test; docs/state/DEUDA.md tiene 94 viñetas.
>
> DATOS DE ALEKS (cópialos tal cual al informe; ninguno es una medida tuya)
> - A1. Decisión con el trader (hablado, 2026-12-20): la barrera de costes es demasiada en la temporalidad de hoy; quieren evaluar un cambio que dé fidelidad y supere los costes. El mismo día eligió el Nasdaq en el CFD de FTMO (US100) frente al EURUSD en M5 y a los futuros, tras la comparación de costes del consultor, hecha con estimaciones.
> - A2. Lo que se le enseñó al trader (Aleks, 2026-12-05): en la reunión del 2026-11-23 le contó lo que pasaba, sin darle números. Si el 2026-12-20 o el 21 le dio alguna cifra nuestra: SIN RESPUESTA a la hora de este encargo.
> - A3. La configuración del trader en FX Replay (capturas del 2026-12-21, vistas por el consultor): activo NAS100 de Dukascopy (USATECHIDXUSD), cuenta de 100.000 USD, spread 1,5, comisión 0, apalancamiento 1:10, deslizamiento sin activar, velas suavizadas desactivadas, periodo del 2024-07-01 00:00 al 2024-07-31 23:59.
> - A4. El trader hizo en esa sesión una orden de prueba con el 0,5 % de riesgo, y la plataforma la rechazó por margen, por llevar un stop muy corto (captura del 2026-12-21, vista por el consultor). Sus cifras no se copian.
> - A5. La operativa del trader en el Nasdaq por escrito (temporalidades, horario, stop típico): SIN RESPUESTA a la hora de este encargo.
> - A6. Las reglas de «Cuándo vale» de D2 d) (el 50 % y el 10 %), la cuenta de D2 i) y la fecha tope del 2027-01-31 de D1.6 las propuso el consultor el 2026-12-12 y el 2026-12-21. Aleks las aprueba al ordenar esta rama, sabiendo que relajan la regla de tolerancia cero de VOZ-ENERO-2024.md y que se eligieron después de ver los recuentos de julio de 2026 y de enero de 2024.
>
> CONTRATO
> - rama: trabajo/adr-premisa-nasdaq · riesgo: alto (el ADR que resuelve la salida C y el criterio con que se leerá una medida) · artefacto: docs/validation/ADR-PREMISA-NASDAQ.md · tramo: R4.
> - rutas_permitidas: docs/encargos/trabajo-adr-premisa-nasdaq.md; docs/validation/ADR-PREMISA-NASDAQ.md; docs/validation/HOLDOUT-EXPOSICIONES.md (la fila del día); docs/adr/0102-*.md (nuevo); docs/adr/0100-la-premisa-se-mide-con-costes.md, docs/adr/0099-la-salida-c-se-resuelve-midiendo-primero.md y docs/adr/0098-la-meta-se-mide-en-la-corrida-3.md (solo un recuadro en cada uno); docs/adr/README.md; docs/plan/PREMISA-NASDAQ.yaml (nuevo); tests/unit/test_premisa_nasdaq.py (nuevo); CLAUDE.md (solo la frase de D4); docs/runbooks/MIRAR-EL-MATERIAL.md (solo las dos frases de D4); PROJECT_STATE.md; docs/state/HISTORIA.md (lo de abrir-rama).
> - rutas_protegidas: src/; scripts/; mql5/; tools/; knowledge/; config/; data/; .claude/; .github/; Makefile; docs/plan/PREMISA-COSTES.yaml; docs/plan/MEDIDA-COSTES-2024.yaml; docs/plan/PIVOTES-SESION-7.yaml; docs/plan/META-TECHO-PAREJAS.yaml; docs/plan/F17-ORDENES.yaml; docs/plan/HOJA-DE-RUTA.md; docs/state/DEUDA.md. Comprueba que ninguna tapa una ruta permitida.
> - comprobaciones: uv run botsito state check; uv run pytest tests/unit/test_premisa_nasdaq.py tests/unit/test_premisa_costes.py tests/unit/test_adr.py -q; make check > make-check.log 2>&1.
>
> LECTURA (vale para ti, para el auditor-encargo y para el revisor; cópiala entera en lo que les pases)
> - docs/runbooks/LECTURA.md vale entero.
> - Se levanta UN veto, para la sesión, el auditor-encargo y el revisor: de docs/adr/0099-la-salida-c-se-resuelve-midiendo-primero.md, solo su «### 7. Lo que resuelve la salida C», hasta el «### 8» (localiza las dos líneas con grep -n "^### " y lee ese tramo por número de línea). Es el §7 que este ADR cumple. El consultor lo leyó el 2026-12-12 y el 2026-12-21 (líneas 192 a 204) sin que ningún encargo levantara el veto: decláralo así en la fila del día.
> - De ADR-0100, todo menos su §7. De ADR-0098, §3 y §4.
> - Toda referencia a ADR-0092 sale de knowledge/cases/criterio_fidelidad.yaml (bloque rentabilidad); el ADR no se abre.
> - Nada de knowledge/cases/dev/, de libros ni de transcripciones.
>
> QUÉ NO CAMBIA
> - Ninguna cifra pre-registrada, ningún parámetro (instrumento sigue en EURUSD), ninguna regla, ningún caso ni partición. Febrero, mayo, junio, septiembre y todo lo reservado siguen reservados.
> - El cuerpo de ADR-0098, ADR-0099 y ADR-0100 y sus recuadros anteriores.
> - La hoja de ruta, la Next Action y DEUDA.md: van en «Para la orden de cierre».
>
> D1 · ADR-0102, DE ALEKS
> Fichero docs/adr/0102-la-salida-c-cambia-de-objetivo-y-la-premisa-se-mide-en-el-nasdaq.md, con el formato de docs/adr/0000-template.md, status y Estado ACTIVE, y la fecha del día en que lo escribas. «Decision» es LITERAL (solo compruebas antes que cada cita existe; si una no cuadra, punto de decisión):
>
> 1. **La salida C.** De las tres opciones de ADR-0099 §7 se elige, de la tercera, cambiar de objetivo y no parar, con condición: el objetivo que se pone a prueba es la misma estrategia del trader en el NAS100, que en FTMO es el CFD US100.cash de la cuenta 2-Step Swing. No es todavía una migración: lo que se hace depende de la lectura del punto 6. La primera opción (seguir con las sesiones de fidelidad en EURUSD) no se elige, porque ADR-0098 §3 pide que el trader gane con nuestros costes antes de seguir afinando, y lo medido no lo dice. La segunda (la sombra en diferido de R7.3) tampoco: compara al bot con el trader sobre días recientes, y la premisa que los dos comparten sigue sin demostrar.
> 2. **El plazo.** ADR-0099 §7 ponía este ADR, como tarde, en la semana en que llegaran los ingenieros (hacia el 2026-12-03). Se escribe después, y el retraso se declara: el 2026-12-05 se decidió esperar a julio de 2024 en EURUSD, que no llegó.
> 3. **El EURUSD en M1 queda congelado, no borrado.** No se graba la sesión 9, no se piden más meses de EURUSD y no se corre ninguna medida nueva de fidelidad. Julio de 2024 en EURUSD no se hace, así que la medida de ADR-0100 §3 y §4 no se completa: su lectura no llegará, y enero de 2024 no se mide solo. Las particiones reservadas siguen reservadas. Reabrirlo pide un ADR.
> 4. **De dónde sale el Nasdaq.** De la palabra del trader, no de una cifra: en la sesión 1, preguntado por dónde ampliar, contestó que si la operativa se puede calcar tal cual, sería el NASDAQ (`fb-2026-09-09-sesion-01-4418c127`). La hoja de ruta (R7.2) ponía los otros activos después de tener el bot de EURUSD funcionando; este ADR adelanta el NASDAQ, solo para medir la premisa. Sigue en pie lo demás de R7.2: cada activo con su fidelidad, su holdout y su puerta de rentabilidad, sin heredar nada de EURUSD.
> 5. **La medida.** El backtest del trader en NAS100, con las condiciones, la regla de «Cuándo vale», las medidas y la lectura de docs/plan/PREMISA-NASDAQ.yaml, fijado por su sha256. Su «Cuándo vale» relaja, a sabiendas, la regla de tolerancia cero con que se leyó enero de 2024 (VOZ-ENERO-2024.md) y lo que pide ADR-0100 §2. Con la de tolerancia cero no quedó comprobado ninguno de los dos meses comparados con su vídeo, julio de 2026 y enero de 2024. La regla del spread que no se ve (ADR-0101, punto 1) se aplica a NAS100 por este ADR. Los meses son julio y abril de 2024, y la extensión, agosto y enero de 2024, en ese orden, solo por N o para reponer un mes que no vale, nunca por el resultado. En NAS100 son material de construcción por este ADR, para la premisa y nada más, con el régimen de ADR-0100 §2: entran SIN ABRIR y fuera del repo hasta su rama, no van a meses_reservados.yaml y no son construccion de criterio_fidelidad.yaml. A cualquier otro mes de NAS100 que llegue se le aplica la regla de docs/runbooks/MIRAR-EL-MATERIAL.md para el material recibido, y no se abre hasta el ADR que lo reparta.
> 6. **Qué se hace con cada lectura.**
>    - *gana*: un ADR nuevo decide la migración, con el instrumento, el reparto de meses de NAS100 en construcción y examen, y la fidelidad desde cero. El bot no opera en NAS100 por esta lectura: le falta su puerta de rentabilidad. Si la lectura es «gana, PROVISIONAL», porque falta leer los costes reales de US100.cash, ese ADR no se escribe hasta leerlos y volver a sacar la lectura con ellos.
>    - *no concluyente*: no se migra con esto solo. Aleks decide con un ADR.
>    - *no gana*: el NAS100 con esa operativa se descarta. Aleks y el trader eligen con un ADR entre otra temporalidad, otro mercado o parar.
>    - *insuficiente*: se dice qué faltó, no se lee ninguna cifra y decide Aleks. Un mes «no válida» no es una lectura: no cuenta y se repone con el siguiente de la lista. Si el 2027-01-31 todavía no hay lectura, decide Aleks: esa fecha no da ninguna, solo obliga a decidir.
> 7. **El riesgo por operación.** Sigue en el 0,5 %. Subirlo pide un ADR posterior a una lectura «gana», y que con el riesgo propuesto se sigan cumpliendo los dos límites de cuenta que ya están pre-registrados en el bloque rentabilidad de criterio_fidelidad.yaml (`perdida_diaria_max` y `perdida_total_max`). Los costes menores no son un motivo: el coste en R no depende del riesgo.
> 8. **Lo que ADR-0098 §3 C mandó revisar y queda como está.** El deslizamiento: la medida de órdenes de F17 no se corre en una prueba gratuita (FTMO contestó el 2026-11-27 que las órdenes repetidas solo para medir pueden tratarse como participación no genuina); queda sin vía decidida, `docs/plan/F17-ORDENES.yaml` no cambia, y la fija el ADR de la migración si la lectura es «gana», porque la puerta de rentabilidad lo pide antes de operar. El material sin vídeo y las 24 operaciones de julio de 2026 sin comprobar (S-14): límite declarado de las cifras de EURUSD, sin rama; julio de 2026 sigue «provisional». El contraste de la premisa con el trader: no se pudo hacer con resultados reales, porque contestó que hoy opera la estrategia solo en backtest, y que en sus backtests no usó spread ni comisión (CONTRASTE-TRADER.md §6.3); en ese mismo mensaje nombró FundedNext, y las dos cosas siguen sin conciliar. Este backtest, con costes, ocupa su lugar. A-16: abierta para EURUSD; en NAS100 el trader y el simulador usarían el mismo proveedor, Dukascopy, pero el bot decidiría con los precios de FTMO, así que habrá que medirla otra vez. Las cuatro diferencias de spread de F17: no se combinan. R17 (el tamaño de las órdenes frente al historial del trader): riesgo aceptado y declarado; un stop más ancho lo reduce.
> 9. **Lo visto antes de decidir, declarado.** De EURUSD: el techo de la corrida (3), −0,239 R en 191 operaciones; la tabla del puente, con todo_junto en +0,022 R, «no concluyente» por el R y «no gana» por la lectura de ADR-0098 §2, porque incumple el límite diario; los dos diagnósticos de ADR-0100 §5 y §6; las cifras de julio frente al pivote en la corrida (3) y tras la activación del 2026-12-02; las diferencias de spread de F17; y lo declarado de enero de 2024 en ADR-0101, punto 3. Con ellas el consultor comparó costes entre mercados el 2026-12-20 y el 2026-12-21, con stops del Nasdaq supuestos y no medidos. De NAS100: la configuración del trader y una orden de prueba rechazada, con unas velas del gráfico alrededor de la apertura del 2024-07-01; ningún resultado ni ninguna operación. Lo que se le enseñó al trader sigue SIN DETERMINAR (CONTRASTE-TRADER.md §6.6): Aleks dijo el 2026-12-05 que en la reunión del 2026-11-23 le contó lo que pasaba, sin darle números, y en un audio de ese día el trader menciona 191 operaciones, el número de la corrida (3). Es una posible desviación de ADR-0098 §3 C que no se puede confirmar ni descartar. La consecuencia: este backtest no es una prueba ciega, porque el trader sabe que el proyecto duda de los costes; lo protegen la voz en directo, el libro completo y que esta lectura está escrita antes de que llegue.
> 10. **Lo que no cambia.** Ninguna cifra de criterio_fidelidad.yaml, META-TECHO-PAREJAS.yaml, PREMISA-COSTES.yaml, MEDIDA-COSTES-2024.yaml ni PIVOTES-SESION-7.yaml; ningún parámetro ni regla de la spec; la firma y el tipo de cuenta (ADR-0026).
>
> Las demás secciones las redactas tú con esto, sin añadir ninguna regla. Alternativas consideradas y por qué se descartan: (a) el EURUSD con la entrada en M5: baja el coste, pero sobre el papel queda más caro que el Nasdaq con un stop de la misma proporción, y no es lo que el trader dijo que calca mejor; sigue siendo la salida natural si el NAS100 no gana; (b) futuros del Nasdaq (NQ o MNQ) en otra firma: menos coste por operación, pero otra plataforma, otra firma y rehacer la capa de MT5; puede entrar por otro ADR; (c) el S&P 500: más coste en proporción al movimiento, según la estimación del consultor; (d) completar antes julio de 2024 en EURUSD: gasta al trader en un objetivo que ya no se persigue; (e) migrar el motor al Nasdaq antes de medir la premisa: repetiría el orden que llevó a la salida C. Las cifras de (a) a (c) son estimaciones del consultor sin medir: dilo así y no las copies como hechos.
>
> D2 · docs/plan/PREMISA-NASDAQ.yaml, con su sha256 fijado por tests/unit/test_premisa_nasdaq.py (el modelo es PREMISA-COSTES.yaml con su test, con los tests que rompen a propósito). Va en el MISMO commit que D1 y D3. Donde algo ya esté pre-registrado, remite a su clave y NO copia la cifra. Contenido, con sus claves a tu criterio y sus reglas tal cual:
>  a) Meses: la lista es 2024-07, 2024-04, 2024-08 y 2024-01, en ese orden. Los dos primeros son los propuestos; los otros entran de uno en uno, mirando solo N o para reponer un mes que no vale. Ninguno operado antes por el trader en NAS100, declarado por él por escrito antes de que se abra el libro (ADR-0100 §2 lo pedía antes de empezar; aquí se relaja, porque julio ya está en marcha). Un mes ya operado en NAS100 se salta y entra el siguiente. Enero de 2024 lo operó en EURUSD: se dice junto a cualquier cifra que lo incluya.
>  b) Condiciones: las de A3; riesgo por operación, el de PREMISA-COSTES.yaml (backtest_del_trader.condiciones.riesgo_por_operacion_pct); vídeo y voz en directo de las sesiones enteras; el libro completo; sin capturas de Analytics ni resultados. Si una orden no cabe por margen, la abre con el tamaño máximo que le deje la plataforma y lo dice: el tamaño no entra en la medida, porque R sale de los precios.
>  c) La operativa: el trader deja por escrito, antes de que se abra el libro, las temporalidades del sesgo, de la liquidez y de la caja, el horario y si cierra en el día. Sin ese escrito no se abre el libro. Si llega después de que empezara a operar, se acepta y se dice. Si cambia de temporalidades dentro de un mes, ese mes es «no válida». Si las cambia entre un mes y otro, lo dice en un escrito nuevo: cuentan juntos solo los meses hechos con la operativa del último escrito, y los demás se tratan como no válidos y se reponen. Una operación fuera de su horario declarado entra igual, contada aparte.
>  d) «Cuándo vale», por mes, con el vídeo y la voz contra el libro, usando solo la fecha, la dirección, la entrada y el stop inicial. Se buscan TODAS las filas, no hasta llegar a un mínimo. Los estados son los de VOZ-ENERO-2024.md, y CONTRADICE es: aparece con otra dirección, en otro minuto o con la entrada a más de 1,5 puntos del índice. Encontradas son COINCIDE y APARECE, con o sin entrada legible, también las débiles, que además se cuentan aparte; la tolerancia de 1,5 puntos del índice sustituye a la de 3 puntos en todos los estados. El mes está «comprobado» si se cumplen las cinco: ninguna operación nombrada por la voz o vista llenada en el vídeo queda sin fila; ninguna fila en CONTRADICE; las encontradas son al menos el 50 % de todas las filas del mes; las NO APARECE son como mucho el 10 % de las filas cuya hora enseña el vídeo; y el spread, la comisión y el riesgo se ven o se dicen al menos una vez en el mes. Las demás filas, también las de una sesión sin grabar, quedan «sin comprobar» y se cuentan por causa. Si algo falla, el mes es «no válida», se dice qué faltó y no se lee ninguna cifra de él: no cuenta para N y se repone con el siguiente de la lista.
>  e) Medidas por operación: D, el valor absoluto de entrada menos stop inicial; P, salida menos entrada por la dirección; comisión 0, salvo lo de g); R = P ÷ D, sin swap. D, P y el spread se calculan en unidades mínimas del precio (las fija la rama de entrada, n) y se imprimen en puntos del índice. Sin stop inicial, fuera y contada; D igual a 0, error.
>  f) El spread en los precios, de las dos formas de ADR-0101, punto 1: P tal cual y P menos 1,5 puntos. Si dan lecturas distintas, «no concluyente» por el spread sin determinar.
>  g) Los costes reales de FTMO en US100.cash. Cuando su historial esté leído, para cada mes medido que cubra se toma el spread mediano de las horas del horario declarado en c), y lo que pase de 1,5 puntos se resta además a las operaciones de ese mes, en las dos formas; una comisión distinta de 0 se pasa a puntos del índice en cada operación y se resta igual. Un mes que el historial no cubra usa la mayor de las medianas mensuales que sí haya, aunque sean de meses que no se miden, y se dice. Mientras no esté leído, una lectura «gana» es «gana, PROVISIONAL».
>  h) Lectura, con las claves del bloque rentabilidad y de META-TECHO-PAREJAS.yaml, sobre todos los meses comprobados juntos y nunca con menos de dos. En este orden: insuficiente: la lista de a) está agotada y, además, o hay menos de dos meses comprobados que aporten operaciones medidas o N está por debajo de n_minimo; solo se da N; gana: N ≥ n_minimo, esperanza ≥ esperanza_minima_r y percentil percentil_remuestreo > 0; no_gana: esperanza < 0, o el percentil alto por debajo de techo_no_gana_si_percentil_alto_por_debajo_de_r; no_concluyente, el resto. Una sola medida con lectura, la de R por riesgo. El mismo cálculo con lote fijo (P ÷ mediana de D) se imprime como diagnóstico, sin lectura.
>  i) Con «gana», además, los límites d) y e) del bloque rentabilidad, por esta cuenta y ninguna otra. Una cuenta por mes, que empieza en el capital inicial; cada operación mueve ese mismo riesgo del capital inicial por su R, en el orden de dateEnd (empates, por el orden del libro). El día es el de firma_huso_corte, y el saldo de corte, el del último cierre anterior a sus 00:00 (firma_base_perdida_diaria). Para cada operación se miran dos saldos: el mínimo, que es el saldo antes de sumarla menos, por ella y por cada otra que esté abierta en ese instante, lo que costaría su stop en esa forma, (D + lo restado) ÷ D en R y nunca menos de 1; y el saldo después de sumarla. Si al llegar las 00:00 hay operaciones abiertas, para el día que acaba se mira también el saldo tras su último cierre (o el de corte, si no hubo) menos lo que costaría el stop de todas ellas, contra el saldo de corte de ese día; y el día siguiente empieza con ese saldo sin restar los stops. Falla d) si el saldo de corte menos cualquiera de esos saldos llega a perdida_diaria_max del capital inicial; falla e) si alguno baja del capital inicial menos perdida_total_max. Basta que falle en una de las dos formas de f) para que la lectura sea «no concluyente». La f) de ADR-0098 no se comprueba aparte: d) y e) son más estrictas que los límites de la firma.
>  j) Remuestreo por días de mercado, con o sin operaciones, del primer al último día que el trader diga que grabó, con las réplicas, la semilla y los percentiles pre-registrados. Día de mercado: de lunes a viernes, en huso_operativa, salvo los que no tengan ninguna vela en el dataset del mes.
>  k) Con la lista sin agotar, si N es menor que n_minimo o hay menos de dos meses comprobados que aporten operaciones medidas: solo N y qué mes toca pedir; ni esperanza, ni percentiles, ni lectura. Nunca se da una cifra de un mes solo.
>  l) Se imprimen, sin lectura: la mediana y los cuartiles de D; cuántas operaciones no habrían cabido por margen con ese riesgo y con el apalancamiento de US100.cash que se lea en la plataforma (hoy sin comprobar, y así lo dice el yaml, sin cifra); y el deslizamiento por operación que llevaría la esperanza a esperanza_minima_r.
>  m) Lo que hereda de MEDIDA-COSTES-2024.yaml, nombrando sus claves: columnas, a las que se añade dateEnd; control; dias_de_mercado.al_lector; remuestreo; errores, en_un_error, no_imprime y no_decide. No hereda lo que es de EURUSD o de enero: unidades, regla_1_de_enero, con_la_excepcion y rotulo. Di en el yaml, error por error, cuál aplica.
>  n) La escala de los precios de Dukascopy para USATECHIDXUSD la mide la rama de entrada; el yaml lo dice y no la fija.
>
> D3 · LOS RECUADROS, en el mismo commit que D1 y D2 (knowledge validate no deja citar un ADR que no existe):
> - Al final de ADR-0099 §7, detrás de su recuadro de ADR-0100: «> **RECUADRO de ADR-0102 (<fecha>, `trabajo/adr-premisa-nasdaq`; el cuerpo no se toca).** El ADR que este §7 pide es ADR-0102: elige cambiar de objetivo, con condición, y pone a prueba la premisa en el NAS100.»
> - Al final de ADR-0100 §4: «> **RECUADRO de ADR-0102 (<fecha>, `trabajo/adr-premisa-nasdaq`; el cuerpo no se toca).** Esta medida no se completa: julio de 2024 en EURUSD no se hace y enero no se mide solo. La premisa se mide en el NAS100 con docs/plan/PREMISA-NASDAQ.yaml.»
> - Al final de ADR-0098 §3, detrás de su recuadro de ADR-0099: «> **RECUADRO de ADR-0102 (<fecha>, `trabajo/adr-premisa-nasdaq`; el cuerpo no se toca).** La salida C se resuelve en ADR-0102: el EURUSD en M1 queda congelado y no se graba la sesión siguiente.»
> - docs/adr/README.md: la fila de 0102 y la nota en las filas de 0098, 0099 y 0100, como hace el índice con otras enmiendas.
>
> D4 · En ese mismo commit. La frase de CLAUDE.md sobre los meses de 2024 (el párrafo de grep -n "Además, por ADR-0100" CLAUDE.md) gana al final: «Desde ADR-0102, la rama de julio de 2024 en EURUSD no se hace; los meses de 2024 del backtest en NAS100 (julio y abril; si hacen falta, agosto y enero) son de construcción solo para la premisa y se leen solo desde su rama de entrada.» Y docs/runbooks/MIRAR-EL-MATERIAL.md, en los dos sitios que nombran los meses de 2024 (grep -n "backtest con costes"), gana «y los de su backtest en NAS100 (ADR-0102)». Antes, busca con grep -l quién cita esas frases en tests y di si alguno rompe.
>
> FASE 0 (inventario; no para salvo punto de decisión; su sección de decisiones se titula «Decisiones de la sesión (sin parada)» y ninguna cabecera lleva la palabra PARADA en mayúsculas)
> 0.0 · Afirmaciones del consultor, en tabla CIERTA / FALSA / MATIZ con su evidencia. Una FALSA que cambie una decisión es punto de decisión.
>  1. ADR-0101 es el último ADR y 0102 está libre.
>  2. ADR-0099 §7 da tres opciones, el plazo «hacia el 2026-12-03» y pide declarar lo visto.
>  3. ADR-0098 §3 dice que C manda sobre cualquier salida del pivote y que la sesión siguiente no se graba hasta un ADR de Aleks.
>  4. fb-2026-09-09-sesion-01-4418c127 existe, nadie lo supersede y lleva la frase del punto 4 de D1; supersede a 6eceb844, al que todavía remite la descripción de instrumento en parametros.yaml.
>  5. R7.2 de la hoja de ruta pone oro y NASDAQ después de que el bot sea funcional.
>  6. El bloque rentabilidad tiene n_minimo, esperanza_minima_r, percentil_remuestreo, replicas_remuestreo, semilla_remuestreo, perdida_diaria_max y perdida_total_max; META-TECHO-PAREJAS.yaml, propios.percentil_alto y propios.techo_no_gana_si_percentil_alto_por_debajo_de_r.
>  7. MEDIDA-COSTES-2024.yaml tiene las claves columnas, control, dias_de_mercado.al_lector, remuestreo, errores, en_un_error, no_imprime y no_decide.
>  8. El techo de la corrida (3) es −0,239 R en 191 operaciones y todo_junto da +0,022 R, «no concluyente» por el R y «no gana» por la lectura de ADR-0098 §2 (PUENTE-TECHO.md).
>  9. La respuesta de FTMO del 2026-11-27 sobre las órdenes solo para medir está en ACTIVAR-RESPUESTAS-2026-12-02.md.
> 10. VAD-JULIO.md dice que quedan 24 operaciones de julio de 2026 sin comprobar.
> 11. CLAUDE.md nombra los meses de 2024 del backtest en un solo párrafo, y MIRAR-EL-MATERIAL.md, en dos sitios.
> 12. tests/unit/test_adr.py exige que el índice liste exactamente los ADR que existen y las secciones de la plantilla.
> 13. La regla de lectura de VOZ-ENERO-2024.md (hacia la línea 293) para dar por comprobado un libro contra su vídeo es de tolerancia cero, y VIDEO-JULIO.md tiene una equivalente; ninguno de los dos meses comparados la ha cumplido.
> 14. CONTRASTE-TRADER.md §6.6 deja lo enseñado al trader SIN DETERMINAR y la consecuencia, a este ADR; §6.3 trae su respuesta de que no trabajó con spread ni comisión.
> Después: la fila de HOLDOUT del día antes del primer make check (esta rama no abre material; declara la lectura de ADR-0099 §7 y que el consultor vio las capturas de A3 y A4); las deudas que toca, por grep; y el auditor auditor-encargo con la LECTURA copiada entera.
>
> PUNTOS DE DECISIÓN (cada uno detiene solo lo que depende de él): una cita de D1 que no cuadre con su fuente; que D2 fije algo ya pre-registrado con otro valor o deje un caso sin salida; que haga falta tocar una ruta protegida o un test que ya existe; que el libro del trader llegue antes de que el commit de D1 a D4 esté hecho (en ese caso nadie lo abre, y se dice la hora de los dos). Si te detienes esperando al consultor, la sección del informe se titula «Lo que necesito que decidas».
>
> ENTREGA
> - Los commits, cada uno con su make check sellado: apertura (con la fila); informe de la fase 0 con los datos de Aleks; D1, D2, D3 y D4 en UNO solo; informe final. Si la rama cruza la medianoche, la fila del día nuevo va antes de su primer make check.
> - En cuanto el commit de D1 a D4 esté hecho, empuja a refs/heads/fix/adr-premisa-nasdaq: ese push deja la hora del pre-registro fuera de la laptop. Da su sha y su hora (git log --format="%h %cI"). La CI de fix/ que cuenta es la del último commit, con un único fallo ACEPTADO, el de state check por el nombre fix/.
> - El informe docs/validation/ADR-PREMISA-NASDAQ.md: la 0.0, los datos de Aleks, el auditor, cada decisión y cómo quedó, el sha256 del yaml, cada test y cómo se vio rojo, «Desviaciones», «Negativas de la guardia», y «Para la orden de cierre», una propuesta por línea y sin tocar nada: el Estado de R4.6, R4.7, R4.10, R7.2 y A.5 en la hoja de ruta; la Next Action F y qué letras quedan congeladas (mira al menos F, G, I, M, N y Q, y los heredados 6 a 9: di qué cambia en cada una) y las entradas de la hoja que quedan congeladas (R2.3, R2.4, R4.6, R5, R7.3, A.2, A.3); la fila de ERRORES-RECURRENTES.md; las líneas de DEUDA.md que entran o salen (la de julio provisional, que esperaba lo que este ADR decida de S-14; y las de las líneas 106 y 112, sobre la prueba de FTMO: terminó el 2026-12-11, desactivada por no abrir ninguna operación en 7 días, dato de Aleks y del consultor); y las respuestas de FTMO del 2026-12-11 para A.2, que traerá la orden.
> - Errores del consultor para la fila: supuso stops de unos 20 puntos en el Nasdaq sin preguntarlos ni medirlos; leyó mal una captura y dijo a Aleks que el trader arriesgaba el 1 % cuando era el 0,5 %; propuso un límite diario del 3,5 % para subir el riesgo sin ver que el repo ya tenía pre-registrado otro; y en el borrador de este encargo citó un registro supersedido y negó que hubiera una regla de «comprobado», dos errores que cazó el auditor.
> - El revisor (skill entregar-rama), con la LECTURA entera. Que mire sobre todo: que la «Decision» sea la de este encargo palabra por palabra; que el yaml no deje un caso sin lectura ni copie cifras ya pre-registradas; que ninguna estimación del consultor quede escrita como medida; y que nada commiteado lleve fechas de días reservados ni resultados.
> - Termina con: «Rama lista para revisión, NO cerrada.»

## El añadido

> AÑADIDO del consultor al encargo de trabajo/adr-premisa-nasdaq. Cópialo tal cual al encargo y al informe. No cambia ninguna regla de D2.
> - A7 (dato de Aleks, 2026-12-21, 17:26, con un guion del consultor fuera del repo, sin revisar por la sesión): stop estimado en el NAS100 en julio de 2024, trasladando la proporción entre el stop y las velas de M1 de 186 operaciones de EURUSD de construcción. Con la caja en M1: de 4 a 8 puntos de 07 a 15 hora de España, y de 14 a 24 de 16 a 22. Con la caja en M5: de 8 a 19 y de 33 a 52. Es una estimación del tamaño, no de resultados.
> - En D1, punto 9, detrás de «con stops del Nasdaq supuestos y no medidos», añade: «; el 2026-12-21, antes de escribir este ADR, se estimó además el tamaño del stop por horas con las velas de julio de 2024, sin ninguna operación ni resultado de NAS100».
> - Si el commit de D1 a D4 ya está hecho, no lo toques: déjalo escrito en el informe y en «Para la orden de cierre».

## El añadido A8

> AÑADIDO A8 del consultor (2026-12-21), para trabajo/adr-premisa-nasdaq. Cópialo tal cual al final del encargo.
>
> Verifica primero que ADR-0039 §1 solo admite leer la columna de fechas antes de declarar un libro con una excepción por libro (sus NOTAS de ADR-0046, ADR-0078 y ADR-0100). Si no es así, para y dilo.
>
> Si es así:
> 1. La «Decision» de ADR-0102 gana un punto 11, literal: «La excepción de ADR-0039 §1 se extiende a los libros de NAS100 de este backtest (julio, abril, agosto y enero de 2024): Aleks lee solo su columna de fechas, la mínima y la máxima de dateStart, una vez y antes de declarar cada libro, para comprobar que no trae días de otros meses, y se declara el mismo día en HOLDOUT-EXPOSICIONES.md. Estos meses no se sortean.»
> 2. docs/adr/0039-ningun-libro-se-lee-sin-su-formato-y-su-huso.md gana una NOTA fechada con lo mismo, con la forma de las anteriores y sin tocar el cuerpo. Va en el mismo commit que D1, D2 y D3. Si ese commit ya está hecho, en uno nuevo, sellado.
> 3. El contrato añade ese fichero a rutas_permitidas en ese mismo commit.
>
> Nada más cambia.

## La respuesta del consultor a la revisión

Pegada por Aleks el 2026-12-21, vista por la sesión a las 20:18 (`date`), con la rama entregada en
062eabe6. Tal cual:

> Modelo: Opus · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA REVISIÓN de trabajo/adr-premisa-nasdaq (2026-12-21), aprobada por Aleks al pegarla. La rama NO se cierra todavía: primero se enmienda el pre-registro, antes de que llegue ningún libro. Copia esta respuesta TAL CUAL al final del encargo y en el informe, antes de «## El informe del revisor».
>
> ANTES DE NADA: si a esta sesión o a la carpeta de Aleks ha llegado algo del backtest del trader en NAS100 (libro, vídeo o capturas nuevas que no sean de la configuración), PARADA: no lo abras y dilo. Si algo de esta respuesta no cuadra con el repo, PARADA.
>
> LECTURA: la de siempre (docs/runbooks/LECTURA.md) y la del encargo. No se levanta ningún veto nuevo.
>
> DECISIONES SOBRE LAS PROPUESTAS 1 A 6
> 1. Costes reales sin historial (H4): aceptada. Sin ningún mes cubierto, o sin vía para leer el historial un mes después de un «gana», la lectura se queda en PROVISIONAL, no se migra y decide Aleks con un ADR. «Cubrir» queda definido ya, con las cifras de F17-HISTORIAL.yaml. (Y7)
> 2. Condiciones distintas (H8): aceptada para el spread, la comisión y el deslizamiento, porque cambian la medida. Lo que se ve manda sobre lo que se dice, y un lapsus de voz no anula. El riesgo se anota y nunca anula, porque R sale de los precios. (Y6)
> 3. Tolerancia de la entrada (H1): la tolerancia sigue en 1,5 puntos. Una fila que casa en dirección y hora, y cuya entrada se desvía más de eso pero no más de su propia D, es ENTRADA DESVIADA: cuenta como encontrada y se admite hasta el 10 % de las filas con entrada legible, y una siempre. Más allá de la D es CONTRADICE, que sigue en cero. (Y5)
> 4. Cambio de temporalidades (H2): manda la operativa del primer mes comprobado, no la del último escrito. Eso protege el primer mes frente a un cambio posterior. No protege los siguientes: por eso junto a toda lectura se listan los meses que no valieron, y si más de uno cae por algo que depende del trader (lista cerrada en Y16), un «gana» pasa a «no concluyente». (Y4 e Y16)
> 5. Órdenes no llenadas (H3): aceptada. (Y5)
> 6. Definiciones (H5, H6 y H7):
>    - Los días van del primero al último que el trader diga que grabó o que tenga fila, lo que abarque más. Un mes a medias no se lee hasta que se termine. (Y8 e Y9)
>    - Una D igual a 0 sale contada, como las que no llevan stop inicial; si entre las dos pasan del 5 % del mes, no vale. (Y10 e Y11)
>    - Si el comando para, primero se miran la declaración y la escala. Si es del libro, se pide una sola exportación más, y no puede cambiar nada salvo el error. (Y14)
>    - APARECE dudosa va a sin comprobar; NO APARECE dudosa cuenta como NO APARECE. (Y5)
>    - La hora se fija ahora y no en la rama de entrada, por un dato de Aleks del 2026-12-21, 17:27: el trader va a trazar la caja en M3. En M3 no se lee el minuto, y «en otro minuto» anularía meses buenos. (Y5)
>    - El quinto error entero (Y12 e Y13) y la cabecera (Y15).
> 7. Una del consultor, que no estaba en la lista: un mes que el trader recorrió para elegir la operativa se salta, como uno ya operado. Lo declara antes de empezar cada mes; en julio, antes de terminarlo. Una declaración tardía no lo salta, pero si reconoce que lo operó o lo recorrió antes, un «gana» que lo incluya pasa a «no concluyente». Sin declaración no se abre el libro. (Y1 a Y3)
>
> LO VISTO AL DECIDIRLO: los recuentos de julio de 2026 y de enero de 2024, y los cuatro avisos de enero (VOZ-ENERO-2024.md, «El Δ de la entrada»). De NAS100, lo que ya dice el punto 9 de la «Decision» y la caja en M3. Los porcentajes, los márgenes y los topes nuevos son propuestas del consultor, no medidas. Va al informe tal cual.
>
> E1 · docs/plan/PREMISA-NASDAQ.yaml. 16 sustituciones literales; cada texto viejo aparece una sola vez. Aplicadas todas sobre el yaml de 731a3ddf, al consultor le da este sha256: 31929d85be36318e0ec0a9c793a1538dfafb12cc1db5e677b0995a9f63b8b331. Compruébalo. Si te da otro, PARADA y dime en qué difiere.
>
> Y1 · SUSTITUYE
>   condicion: ninguno operado antes por el trader en NAS100, declarado por él por escrito antes de que se abra el libro
> POR
>   condicion: ninguno operado antes por el trader en NAS100, ni recorrido en el replay, entero o en parte, para elegir la operativa o las temporalidades; la orden de prueba rechazada del 2026-12-21 no cuenta
>   la_declara: el trader, por escrito, antes de empezar cada mes; en julio, que ya está en marcha, en respuesta a la pregunta de Aleks y antes de terminar el mes y de entregar nada
>   declaracion_tardia: la que llega con el mes ya empezado (en julio, ya terminado) no lo salta; el mes se mide y se dice, y si reconoce que lo operó o lo recorrió antes, una lectura gana que lo incluya pasa a no_concluyente
>   sin_declaracion: en un sentido o en otro, no se abre el libro
>
> Y2 · SUSTITUYE
>   relaja: ADR-0100 §2, que pedía esa declaración antes de empezar; julio ya está en marcha
> POR
>   relaja: ADR-0100 §2, que pedía esa declaración antes de empezar, y solo para julio
>
> Y3 · SUSTITUYE
>   ya_operado_en_nas100: se salta y entra el siguiente de la lista
> POR
>   ya_operado_o_recorrido_en_nas100: se salta y entra el siguiente de la lista
>
> Y4 · SUSTITUYE
>   cambia_entre_un_mes_y_otro: lo dice en un escrito nuevo; cuentan juntos solo los meses hechos con la operativa del último escrito, y los demás se tratan como no válidos y se reponen
> POR
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; un mes hecho con otras temporalidades es no válida en esta medida y se repone; medir la operativa nueva pide otra medida con su ADR, que nombra los meses de esta y su lectura, si la hay
>
> Y5 · SUSTITUYE
>   estados: los de VOZ-ENERO-2024.md (su §3.0), con la tolerancia de aquí en lugar de la de 3 puntos en todos ellos
>   tolerancia_entrada_puntos_del_indice: "1.5"
>   contradice: aparece con otra dirección, en otro minuto o con la entrada a más de tolerancia_entrada_puntos_del_indice
>   encontradas: COINCIDE y APARECE, con o sin entrada legible, también las débiles, que además se cuentan aparte
>   comprobado_si_se_cumplen_las_cinco:
>     sin_fila: ninguna operación nombrada por la voz o vista llenada en el vídeo queda sin fila
>     contradice: ninguna fila en CONTRADICE
> POR
>   estados: los de VOZ-ENERO-2024.md (su §3.0), con la tolerancia de aquí en lugar de la de 3 puntos y margen_de_hora en lugar del mismo minuto y de «la hora a ojo»; CONTRADICE es la de aquí
>   una_a_una: cada operación del vídeo casa con una sola fila, la más cercana en hora de su día y su dirección, y cada fila con una sola operación
>   tolerancia_entrada_puntos_del_indice: "1.5"
>   margen_de_hora:
>     se_lee: en el gráfico donde traza la caja, nunca en el de la liquidez ni en el del sesgo; de la vela de la entrada a la vela que contiene dateStart
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma o la dice la voz
>     en_el_eje_contando_velas: una vela, si las velas se distinguen y se cuentan desde la marca más cercana
>     en_el_eje_sin_contar_velas: la distancia entre dos marcas, si es de 15 minutos o menos; si es mayor, la hora no se lee y la fila queda sin comprobar
>   contradice: aparece con otra dirección, a más de margen_de_hora, o con la entrada legible más allá de entrada_desviada
>   entrada_desviada: la dirección y la hora casan y la entrada legible está a más de tolerancia_entrada_puntos_del_indice, pero a no más de la D de esa fila; no es CONTRADICE, cuenta como encontrada y se cuenta además aparte; una fila sin stop inicial o con D igual a 0 que pase de la tolerancia queda sin comprobar
>   encontradas: COINCIDE, APARECE, con o sin entrada legible, y ENTRADA DESVIADA, también las débiles, que además se cuentan aparte
>   dudosas: una APARECE dudosa va a sin comprobar; una NO APARECE dudosa cuenta como NO APARECE
>   comprobado_si_se_cumplen_las_seis:
>     sin_fila: ninguna operación que la voz dé por llenada o que se vea llenada en el vídeo queda sin fila; una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte
>     contradice: ninguna fila en CONTRADICE
>     entrada_desviada: {maximo_pct_de_las_filas_con_entrada_legible: 10, se_admite_siempre: una sola aunque pase de ese porcentaje}
>
> Y6 · SUSTITUYE
>     condiciones: el spread, la comisión y el riesgo se ven o se dicen al menos una vez en el mes
> POR
>     condiciones: el spread y la comisión de la sesión se ven o se dicen al menos una vez en el mes, en el vídeo, en la voz o en la captura de su configuración, y son los de condiciones, también el deslizamiento si se ve; lo que se ve manda sobre lo que se dice, y una mención suelta o sin unidad se anota y no anula; el riesgo se anota, y ni otro riesgo ni que falte anulan, porque R sale de los precios
>
> Y7 · SUSTITUYE
>   mientras_no_este_leido: una lectura gana es «gana, PROVISIONAL»
> POR
>   mientras_no_este_leido: una lectura gana es «gana, PROVISIONAL»
>   cubrir: que el mes cumpla cubre_si a_minutos_con_tick y b_huecos de docs/plan/F17-HISTORIAL.yaml, con sus cifras, sobre los minutos del horario declarado en operativa, en los días de remuestreo.dia_de_mercado y solo en los minutos en que Dukascopy tenga vela
>   sin_ningun_mes_cubierto: ni de los medidos ni de otros, o sin vía para leer el historial un mes después de una lectura gana; se queda en «gana, PROVISIONAL», no se migra y Aleks decide con un ADR
>
> Y8 · SUSTITUYE
>   por: días de mercado, con o sin operaciones, del primer al último día que el trader diga que grabó
> POR
>   por: días de mercado, con o sin operaciones, del primer al último día del mes que el trader diga que grabó o que tenga fila en el libro, lo que abarque más
>   mes_sin_terminar: si el trader no llega al último día de mercado del mes, no se lee nada de él hasta que lo termine; si no lo termina, es no válida
>
> Y9 · SUSTITUYE
> como: "los días de mercado son los de remuestreo; una fila fuera de ellos para el comando"}
> POR
> como: "los días de mercado son los de remuestreo; queda una fila en fin de semana, en un día sin velas o de otro mes"}
>
> Y10 · SUSTITUYE
>   d_igual_a_0: error
> POR
>   d_igual_a_0: fuera y contada
>   fuera_maximo: si entre las de sin stop inicial y las de D igual a 0 pasan del 5 % de las filas del mes, el mes es no válida
>
> Y11 · SUSTITUYE
>     - {error: "una D igual a 0", aplica: "sí", como: tal cual}
> POR
>     - {error: "una D igual a 0", aplica: "no", como: "sale contada, como dice medidas.d_igual_a_0"}
>
> Y12 · SUSTITUYE
>     - {error: "una dirección, una entrada, un stop inicial, una salida o un resultado en USD ilegibles", aplica
> POR
>     - {error: "una dirección, una entrada, un stop inicial, una salida o un resultado en USD ilegibles, o una D que no da un número entero de puntos", aplica
>
> Y13 · SUSTITUYE
> como: "la unidad es la de unidades.calculo, y también un dateEnd ilegible"}
> POR
> como: "la D, en un número entero de las unidades de unidades.calculo; y también un dateEnd ilegible"}
>
> Y14 · SUSTITUYE
>   no_hereda: [unidades, regla_1_de_enero, con_la_excepcion, rotulo]
> POR
>   si_el_comando_para:
>     primero: se comprueban la declaración y la escala de los precios; lo que esté mal en ellas o en el código se corrige a la vista y se vuelve a lanzar, porque el comando no ha impreso ninguna cifra
>     si_sigue_es_del_libro: se pide una sola vez otra exportación completa de la misma sesión; si cambia algo más que lo que daba el error, o si el error sigue, el mes es no válida; con la nueva se repite cuando_vale
>   no_hereda: [unidades, regla_1_de_enero, con_la_excepcion, rotulo]
>
> Y15 · SUSTITUYE
> # proyecto (ADR-0102, punto 5). Reglas propuestas por el consultor el 2026-12-12 y el 2026-12-21 y
> # aprobadas por Aleks al ordenar la rama trabajo/adr-premisa-nasdaq. Lo ya pre-registrado no se
> POR
> # proyecto (ADR-0102, punto 5). Reglas propuestas por el consultor y aprobadas por Aleks al ordenar
> # la rama trabajo/adr-premisa-nasdaq y al pegar la respuesta del consultor a la revisión, que lo
> # enmienda antes de que llegue ningún libro (la versión anterior es la de 731a3ddf). Lo ya pre-registrado no se
>
> Y16 · SUSTITUYE
>   un_mes_solo: nunca se da una cifra de un mes solo
> POR
>   un_mes_solo: nunca se da una cifra de un mes solo
>   meses_que_no_valieron: junto a toda lectura se listan, con su causa y los días que llevaban operados; si más de uno cayó por algo que depende del trader (solo estas causas, cambiar de temporalidades, no terminar el mes, un libro que cambia al volver a exportarlo, sesiones sin grabar o sin voz, y otro spread, comisión o deslizamiento), una lectura gana pasa a no_concluyente
>
> E2 · tests/unit/test_premisa_nasdaq.py, en el mismo commit:
> - El SHA256 nuevo.
> - CINCO pasa a SEIS, con la clave comprobado_si_se_cumplen_las_seis y sus seis condiciones. Comprueba el 10 de entrada_desviada.
> - El docstring, que habla de cinco condiciones y de cinco mutaciones.
> - El quinto error se compara entero y no con startswith.
> - HEREDA gana si_el_comando_para.
> - a_minutos_con_tick y b_huecos existen en cubre_si de F17-HISTORIAL.yaml.
> - Tres casos nuevos en test_una_regla_cambiada_rompe: el 10 de entrada_desviada a 20; «la operativa del primer mes comprobado» a «la operativa del último escrito»; y «en_el_eje_contando_velas: una vela» a «dos velas». Para los dos últimos, problemas() tiene que comprobar esas reglas. Vistos en rojo antes de entrar.
> - Si añades alguna función de test, su recuento en PROJECT_STATE.md va en ese mismo commit.
>
> E3 · ADR-0102, en el mismo commit. La «Decision» no se toca. Detrás del punto 11 entra este recuadro, literal:
> > **RECUADRO (2026-12-21, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml se enmienda tras la revisión de la rama; su sha256 lo fija su test. (1) Punto 5, «Cuándo vale»: la hora se compara con un margen, porque el trader traza la caja en M3, y una entrada que se desvía se admite hasta un máximo; siguen sin admitir ningún fallo la dirección, la hora fuera de margen, las operaciones llenadas sin fila y un spread, una comisión o un deslizamiento distintos de los fijados. (2) Punto 5, los meses: uno que el trader recorrió para elegir su operativa se salta, como uno ya operado; si cambia de temporalidades entre meses, manda la operativa del primero comprobado; un mes a medias no se lee; los meses que no valieron se listan junto a toda lectura; y un «gana» pasa a «no concluyente» si más de uno cayó por algo que depende del trader, o si incluye un mes que el trader reconoce tarde haber operado o recorrido antes. (3) Punto 6: sin ningún mes de US100.cash cubierto, o sin vía para leerlo, la lectura se queda en «gana, PROVISIONAL», no se migra y Aleks decide con un ADR. (4) Punto 8: «un stop más ancho lo reduce», sobre R17, no tiene fuente y no se usa. (5) Punto 9: a lo visto se añaden los totales de los libros del trader vistos el 2026-11-24, las demás cifras de FTMO de F17-CORRIDA-HISTORIAL.md §F6 y que el trader trazará la caja en M3, dato que el consultor tenía desde las 17:27 y no puso en el encargo; y la cifra de operaciones del audio es de la transcripción automática, sin comprobar.
>
> E4 · El informe. Una sección «Respuesta del consultor y cómo se aplicó», punto por punto, y las propuestas 1 a 6 marcadas como decididas sin reescribirlas. El dato de la caja en M3, en «Los datos de Aleks». El «## Estado», al día.
>
> LO DEMÁS
> - La desviación 6 (no parar en H4) queda aceptada, porque el pre-registro valía por su hora. La próxima vez, empuja y para.
> - Las propuestas 7 a 39 no se aplican ahora: las contesto en la orden de cierre.
>
> COMMITS Y ENTREGA
> 1. Un commit sellado con E1, E2, E3 y la copia de esta respuesta en el encargo. Si pasa la medianoche, antes va la fila de HOLDOUT del día nuevo.
> 2. Empújalo a fix/adr-premisa-nasdaq en cuanto esté y apunta su sha y su hora: es la hora del pre-registro enmendado. No esperes a la CI para empujar.
> 3. El revisor, una pasada corta sobre ese diff. Que mire sobre todo dos cosas: que el yaml sea el de las 16 sustituciones y nada más, y que ningún caso quede sin salida con las reglas nuevas.
> 4. El commit del informe, su push y la CI de fix/ ACEPTADA.
> 5. El mensaje final: sha y hora del pre-registro enmendado, el sha256 del yaml, el run de la CI, los hallazgos del revisor y si ha llegado algo del trader.
>
> Rama lista para revisión, NO cerrada.

## La orden de cierre

Pegada por Aleks el 2026-12-21, con la rama entregada en 3ce451ad. Tal cual:

> Modelo: Opus · Esfuerzo: alto
>
> ORDEN DE CIERRE de trabajo/adr-premisa-nasdaq (2026-12-21), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40p-adr-premisa-nasdaq. Mensaje del merge: «merge trabajo/adr-premisa-nasdaq: ADR-0102, la salida C cambia de objetivo y la premisa se mide en NAS100, con PREMISA-NASDAQ.yaml pre-registrado».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md y la del encargo. Ningún veto nuevo. Si ha llegado algo de NAS100 del trader (libro, vídeo o capturas que no sean de la configuración), PARADA sin abrirlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe. Comprueba el run 50950645483 (sobre 3ce451ad) y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LAS NUEVE DECISIONES. Tus propuestas, aceptadas, con estos matices:
> - r1: aparte y sin anular, mientras no pasen del 10 % de las filas del mes. (Z8)
> - r2: aceptada. (Z12)
> - r3: el plazo es de 14 días naturales desde que Aleks lo pide por escrito, y vale también para el libro, el vídeo y otra exportación. (Z2 y Z11)
> - r4: manda el aviso o el reloj; si no hay, contar velas; si no se puede, la voz que dice el minuto, con una vela de margen; y al final, la distancia entre marcas. El reparto, como propones. (Z4 y Z5)
> - r5: entra d1. Que el exportador y el lector de F17 no admitan 2024 va a la deuda. (Z9)
> - r6 y r7: aceptadas. (Z6 y Z7)
> - r8: el primero, en el orden de la lista. (Z3)
> - r9: entran pasar del máximo de filas fuera, las condiciones que no se ven ni se dicen y no entregar en plazo. El mes saltado se lista y no cuenta. (Z10)
> - Y una del consultor, para no seguir enmendando: lo que las reglas no digan lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, un «gana» pasa a «no concluyente». (Z10)
> Es la última enmienda de esta rama. Si el revisor encuentra otro caso sin salida, va al informe y lo cubre esa regla: no para el cierre.
>
> 1.3 docs/plan/PREMISA-NASDAQ.yaml. 12 sustituciones literales sobre el de 3dd0ff3a; cada texto viejo aparece una sola vez. Al consultor le da este sha256: a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9. Si te da otro, PARADA.
>
> Z1 · SUSTITUYE
> # la rama trabajo/adr-premisa-nasdaq y al pegar la respuesta del consultor a la revisión, que lo
> # enmienda antes de que llegue ningún libro (la versión anterior es la de 731a3ddf). Lo ya pre-registrado no se
> POR
> # la rama trabajo/adr-premisa-nasdaq y al pegar las dos enmiendas del consultor, hechas antes de que
> # llegue ningún libro (las versiones anteriores son las de 731a3ddf y 3dd0ff3a). Lo ya pre-registrado no se
>
> Z2 · SUSTITUYE
>   sin_declaracion: en un sentido o en otro, no se abre el libro
> POR
>   sin_declaracion: en un sentido o en otro, no se abre el libro
>   plazo: 14 días naturales desde que Aleks pide por escrito la declaración, el escrito de la operativa, que termine un mes a medias, el libro o el vídeo de un mes terminado, u otra exportación; si no llega en ese plazo, el mes es no válida y se repone
>
> Z3 · SUSTITUYE
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; un mes
> POR
>   cambia_entre_un_mes_y_otro: manda la operativa del primer mes comprobado; el primero, en el orden de meses.lista; un mes
>
> Z4 · SUSTITUYE
>   una_a_una: cada operación del vídeo casa con una sola fila, la más cercana en hora de su día y su dirección, y cada fila con una sola operación
> POR
>   una_a_una: cada operación del vídeo casa con una sola fila de su día y su dirección, y cada fila con una sola operación; si caben varios repartos, el de menos distancia total en hora, decidido antes de mirar la entrada
>
> Z5 · SUSTITUYE
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma o la dice la voz
> POR
>     manda: el aviso o el reloj; si no hay, contar velas; si no se puede, la voz; y al final, la distancia entre marcas
>     con_la_hora_exacta: un minuto, si la da un aviso o el reloj de la plataforma
>     por_la_voz: una vela, solo si dice el minuto; una hora redondeada no sitúa la operación
>
> Z6 · SUSTITUYE
> una fila sin stop inicial o con D igual a 0 que pase de la tolerancia queda sin comprobar
> POR
> una fila sin stop inicial, o con D menor que la tolerancia, que se desvíe más que la tolerancia queda sin comprobar
>
> Z7 · SUSTITUYE
>   dudosas: una APARECE dudosa va a sin comprobar; una NO APARECE dudosa cuenta como NO APARECE
> POR
>   dudosas: una APARECE o una CONTRADICE dudosa va a sin comprobar, y la segunda se cuenta además aparte; una NO APARECE dudosa cuenta como NO APARECE; una operación que no se sabe si se llenó se cuenta aparte
>
> Z8 · SUSTITUYE
> una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte
> POR
> una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte; una llenada que no se puede situar por hora o por dirección se cuenta aparte y no anula, mientras no pasen del 10 % de las filas del mes
>
> Z9 · SUSTITUYE
> cubre_si a_minutos_con_tick y b_huecos de docs/plan/F17-HISTORIAL.yaml
> POR
> cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml
>
> Z10 · SUSTITUYE
> (solo estas causas, cambiar de temporalidades, no terminar el mes, un libro que cambia al volver a exportarlo, sesiones sin grabar o sin voz, y otro spread, comisión o deslizamiento), una lectura gana pasa a no_concluyente
> POR
> (solo estas causas, cambiar de temporalidades, no terminar el mes o no entregar en plazo lo pedido, un libro que cambia al volver a exportarlo o que no se puede volver a exportar, sesiones sin grabar o sin voz, pasar de fuera_maximo, y otro spread, comisión o deslizamiento, o que no se vean ni se digan), una lectura gana pasa a no_concluyente; un mes saltado por ya operado o recorrido también se lista, y no cuenta para eso
>   caso_no_previsto: lo que estas reglas no digan lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, una lectura gana pasa a no_concluyente
>
> Z11 · SUSTITUYE
> no se lee nada de él hasta que lo termine; si no lo termina, es no válida
> POR
> no se lee nada de él hasta que lo termine; si no lo termina en meses.plazo, es no válida
>
> Z12 · SUSTITUYE
> si cambia algo más que lo que daba el error, o si el error sigue, el mes es no válida;
> POR
> si cambia algo más que lo que daba el error, si el comando vuelve a parar por el libro o si no se puede volver a exportar, el mes es no válida;
>
> 1.4 tests/unit/test_premisa_nasdaq.py: el SHA256 nuevo; d1_spread_variable, con los otros dos, en la comprobación de cubre_si; y un caso más en test_una_regla_cambiada_rompe, «plazo: 14 días» a «plazo: 30 días», con su comprobación en problemas(), visto en rojo antes. El docstring pasa a nueve mutaciones.
>
> 1.5 ADR-0102, detrás del recuadro que ya hay, literal:
> > **RECUADRO (2026-12-21, segunda enmienda, antes de que llegue ningún libro; la «Decision» no se toca). Decisión de Aleks, a propuesta del consultor.** PREMISA-NASDAQ.yaml gana un plazo de 14 días para lo que se le pide al trader, el orden con que se lee la hora, la salida de las operaciones llenadas que no se pueden situar (se cuentan aparte y no anulan hasta el 10 % de las filas, lo que matiza el punto (1) del recuadro anterior), el control de que el spread de FTMO varía (d1 de F17-HISTORIAL.yaml) y una regla para lo no previsto: lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R; si ya se leyó, un «gana» pasa a «no concluyente».
>
> 1.6 Un solo commit sellado con todo lo del PASO 1. Antes de commitear, el revisor hace una pasada corta sobre el diff estadiado, y su informe va pegado en el informe. Empújalo a fix/adr-premisa-nasdaq y espera su CI: esta orden pide el run porque cambia un test. Tiene que ser la CI de fix/ ACEPTADA. Si pasa la medianoche, antes va la fila de HOLDOUT del día nuevo, en su commit.
>
> 1.7 Termina con «PASO 1 terminado», el sha y la hora del commit, el sha256 del yaml, el run de la CI y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA. Aceptadas tus propuestas 7 a 17, con estos cambios:
> - 9 (R4.10): «CERRADA SIN MEDIR» y no HECHA.
> - 10: entra R4.11 con este contenido, en la forma de las demás:
>   «### R4.11 · El backtest del trader en NAS100 (ADR-0102)». Refs: NA:F · ID:ADR-0102. Qué es: dos meses de 2024 en NAS100, julio y abril, con agosto y enero de reserva, operados por el trader en su plataforma con costes; se leen con docs/plan/PREMISA-NASDAQ.yaml. El trader va a trazar la caja en M3 (dato de Aleks, 2026-12-21). Entra SIN ABRIR y fuera del repo hasta su rama. Depende de: por escrito, que no operó ni recorrió antes el mes, y su operativa (temporalidades, horario y si cierra en el día); y que Aleks traiga el libro y el vídeo. Quién: el trader lo hace, Aleks lo trae sin abrir, la sesión lo mide con el encargo del consultor. Hecho cuando: su lectura, escrita. Estado: ABIERTA; antes del libro, la rama del comando de la medida, con datos sintéticos; después, la de entrada de julio.
> - 12 (A.5): añade que una prueba gratuita se desactiva sola si no se abre ninguna operación en 7 días (correo de FTMO del 2026-12-03, leído por el consultor). En la próxima, Aleks abre a mano una operación mínima el primer día y lee en el panel la fecha de fin.
> - 17 (A.2): cambia el «Respuesta pendiente» con que acaba el **Estado**, y no el de «Qué es», por el texto que sigue; y a su «Sin respuesta: P-D1…» se le antepone «Hasta el 2026-12-11,». El texto: «FTMO contestó el 2026-12-11 (ticket BVX-HTJKK-955; parafraseado, leído por el consultor): (1) en Swing se pueden mantener posiciones y pendientes en fin de semana, y una pendiente que se llena en un cierre de mercado no infringe ni hay que cancelarla; lo prohibido es buscar a propósito el beneficio del hueco; (2) las peticiones rechazadas cuentan para las 2.000, y al pasarse el servidor bloquea las siguientes ese día y la cuenta puede quedar pausada; (3) no hay tope de volumen sumado en EURUSD más allá de los 50 lotes por orden; (4) la asignación máxima es de 400.000 USD por trader o por estrategia entre todas las cuentas, antes de escalar; (5) las pendientes stop y limit no reservan margen hasta dispararse, en todas las fases en MT5. Falta llevarlo a A-54, A-55 y FTMO-REGLAS.md en la rama que las toque». La pregunta nueva sobre US100.cash no se manda: apalancamiento, comisión y horario se leen en la plataforma en la próxima prueba.
> - 18 (A.3): no se toca. La agenda del NAS100 vive en R4.11.
>
> B. NEXT ACTION. Aceptadas tus propuestas 19 a 31. Cada letra congelada empieza por «CONGELADA por ADR-0102, punto 3 (EURUSD en M1).» y conserva su texto, salvo N, que empieza por «CONGELADA mientras no corra nada nuevo; si vale para US100.cash lo mira la rama que lo use.». «AHORA» pasa a 2026-12-21. F queda así:
> «F. La salida C, resuelta por ADR-0102: EURUSD en M1 queda congelado y la premisa se mide en NAS100 con docs/plan/PREMISA-NASDAQ.yaml, pre-registrado antes de que llegue ningún libro (R4.11 de la hoja de ruta). Lo siguiente, en este orden: (1) la rama del comando de la medida, con datos sintéticos, sin esperar al libro; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR. Si no hay lectura el 2027-01-31, decide Aleks. Se congela con esto la sesión 9 (PREPARACION-SESION-9.md), que no se graba sin otro ADR; la línea base sigue siendo anexos/RECORRIDA-CONSTRUCCION-3/cuenta-por-mes.txt, y A-35, A-43, A-48 y A-58 siguen respondidas en parte. El vídeo de mapeo (recibido el 2026-11-18): SIN ABRIR y fuera del repo, no se ingiere; octubre y noviembre de 2026, reservados. R6a, solo lo que sirva para cualquier instrumento.»
> El heredado 27 gana «la primera, contestada el 2026-12-11 (A.2)».
>
> C. DEUDA (docs/state/DEUDA.md, con el régimen de docs/state/README.md). Aceptadas tus propuestas 32 a 39. En las líneas 106 y 112 el plazo pasa a «la próxima prueba gratuita». Entran además dos:
> - USATECHIDXUSD tiene 13 caracteres y _SIMBOLO admite 12 (src/botsito/data/dataset.py:59 y ticks.py:67). Dueño: la rama de entrada de NAS100.
> - El exportador y el lector de F17 no admiten meses fuera de construccion, así que hoy no hay vía para leer el historial de US100.cash de 2024 (PREMISA-NASDAQ.yaml, costes_reales). Dueño: la rama que lea ese historial.
> Si quieres apuntar que instrumento, en parametros.yaml, cita un registro supersedido (6eceb844), júntalo con la línea de la propuesta 37.
>
> D. ERRORES-RECURRENTES. Los de tu propuesta y los del revisor, más estos del consultor, que el revisor no vio:
> - importa: fijó por sha256 unas reglas sin recorrer sus casos, y el pre-registro necesitó tres versiones en una noche. Lección: antes de fijar un criterio, pasar cada regla por seis casos: falta, llega tarde, está a medias, es dudoso, se repite, y alguien conoce ya el resultado.
> - importa: sabía desde las 17:27 que la caja va en M3 y no lo puso en el encargo, con una regla que exigía leer el minuto. Lección: un dato nuevo se contrasta con el criterio antes de entregarlo.
> - menor: el encargo no extendía ADR-0039 §1 a los libros de NAS100; lo arregló el A8.
> De la sesión, menor: lanzó el revisor a la vez que el make check y no después del push. Queda aceptado, porque el contenido era el mismo.
>
> E. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de líneas de DEUDA.md.
