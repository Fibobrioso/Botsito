# Encargo · trabajo/entrada-enero-2024

Dado por Aleks (consultor) el 2026-11-28. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> ENCARGO DEL CONSULTOR (2026-11-28) · rama `trabajo/entrada-enero-2024` · tag al cerrar: `stable/F39t-entrada-enero-2024` (verifica con `abrir-rama`, contra origin, que el último tag es F39s)
>
> Antes de nada, revisa /model (Opus 5.5, alto). Aleks deja esta rama corriendo: las PARADAS de §4 son condicionales y las decisiones van por adelantado en §5. Nunca cierres.
>
> ## 0. Base y apertura
>
> - Base: `main` en `48f2b92f` (commit de estado del cierre de F39s; el merge `6e3e9665` lleva el tag `stable/F39s-vad-julio`; CI de main 46164515902 según el informe final de la sesión: confírmalo con `gh`), sin ninguna otra rama local ni `fix/` remota. Verifícalo con la skill `abrir-rama`; si algo no cuadra, PARA y dilo.
> - Abre con `/abrir-rama trabajo/entrada-enero-2024`: encargo copiado tal cual en `docs/encargos/trabajo-entrada-enero-2024.md`, `contrato.yaml` y el Archivo en HISTORIA. Tramo: R4 (R4.10, NA:F). Riesgo: alto (abre un mes nuevo de material y toca la guardia). Ningún ADR nuevo.
> - Lista blanca del contrato:
>   - este encargo y `contrato.yaml`;
>   - `.claude/hooks/guardia.py`, solo para D1;
>   - `docs/adr/0100-la-premisa-se-mide-con-costes.md` y `CLAUDE.md`, solo para D0;
>   - `tests/unit/test_guardia_claude.py` y `tests/unit/test_cuarentena_por_condicion.py`, y los tests que la fase 0 diga que hay que tocar (se añaden al contrato en el commit que los toca, con su motivo);
>   - `data/manifests/eurusd-m1-2024-01-*.yaml` (solo el manifiesto nuevo de D2);
>   - `knowledge/corpus/manifest.yaml` (solo la entrada del libro de enero de 2024), `knowledge/corpus/libros.yaml` (solo añadir) y `knowledge/cases/kit/vistos.yaml` (solo la entrada de 2024-01);
>   - el informe `docs/validation/ENTRADA-ENERO-2024.md` y sus anexos en `docs/validation/anexos/ENTRADA-ENERO-2024/`;
>   - `docs/validation/HOLDOUT-EXPOSICIONES.md`;
>   - `PROJECT_STATE.md` y `docs/state/HISTORIA.md` (lo de `abrir-rama` y el recuento de tests si `state check` lo pide).
> - `rutas_protegidas`: las de la plantilla de `docs/runbooks/CONTRATO-DE-RAMA.md`, más `src/`, `knowledge/spec/`, `docs/plan/`, `knowledge/cases/meses_reservados.yaml` y `knowledge/cases/criterio_fidelidad.yaml`, sin tapar ninguna ruta de la lista blanca.
> - Lecciones que aplican:
>   - la fila de HOLDOUT-EXPOSICIONES del día va ANTES del primer `make check` del día, y si el trabajo pasa la medianoche, la del día nuevo antes del siguiente;
>   - toda frase «la herramienta X da Y» se ejecuta antes de escribirla;
>   - si la guardia o el clasificador niegan algo legítimo (un `sha256sum` o un `ffprobe` sobre el Escritorio, el guion del huso, un push), para y dale a Aleks el comando exacto para lanzarlo con «!»; nunca lo rodees con otra forma del mismo comando;
>   - un guion de anexo nuevo recibe la raíz y la salida por argumento (regla 2 de `CLAUDE.md`; los anexos de enero y julio de 2026 la sacaban de `__file__`, y eso no se copia), y nombra cada libro con su ruta LITERAL y entera (`anexos/ENTRADA-JULIO/huso_julio.py`:55-57);
>   - todo commit que toque `knowledge/cases/` lleva trailer `Fuente:` con ids que existen (`comun/historial.py`:33); los de `knowledge/corpus/` también, por costumbre;
>   - `state check` pide el recuento de tests al día si añades funciones (córrelo antes).
>
> ## 1. Objetivo
>
> ADR-0100 §2, «Cómo entra», para ENERO de 2024: el primer mes del backtest del trader con costes (R4.10). Llegó a Aleks el 2026-11-28 (un vídeo y el libro en Excel) y está SIN ABRIR, fuera del repo y con sus nombres originales en `C:\Users\USER\Desktop\backtest-costes-2024\enero\`. Julio de 2024 aún no ha llegado.
>
> Por este orden, el de ADR-0100 §2:
> 1. 2024-01 entra en `MESES_DE_DESARROLLO` de la guardia, con sus tests, y se comprueba que la guardia reconoce el nombre del libro;
> 2. se bajan las velas M1 de enero de 2024 y se mide el huso del libro con el procedimiento de `libros.yaml`;
> 3. el libro se declara en `libros.yaml` (solo añadir), en `vistos.yaml` y en `HOLDOUT-EXPOSICIONES.md`.
>
> Además, lo de «Cuándo vale» que sale del libro sin leer ningún resultado (D5).
>
> Por qué enero ya, sin esperar a julio (decisión del consultor del 2026-11-28): nada de esto depende de julio, y si el libro trae un problema (el nombre, el formato, una columna, días sin filas) se sabe mientras el trader todavía hace julio, a tiempo de corregírselo. Las medidas de ADR-0100 §3 y la lectura de §4 NO se hacen aquí: se calculan sobre los días de mercado de los meses medidos y con N frente a `n_minimo` (§3 y §4), así que van en la rama de entrada de julio, con los dos meses. Es una desviación de la letra de ADR-0100 (§2: «Esa rama, por este orden: amplía a esos meses…»; «Impacto»: «entra por su propia rama, que aplica §2 a §4 tal cual») y de `CLAUDE.md` («se leen solo desde su rama de entrada»), aceptada por el consultor: el backtest entra en dos ramas, §2 a §4 se aplican igual, y ninguna cifra de §3 se calcula antes de tener los dos meses. La excepción se escribe donde está la regla (D0), como en la respuesta del consultor a la PARADA de `trabajo/entrada-julio`, punto 9.
>
> ## 2. Qué NO cambia
>
> - `src/` entero, la spec, el motor, el simulador, los casos, la evidencia y el feedback.
> - 2024-01 no es `construccion` de `criterio_fidelidad.yaml` ni va a `meses_reservados.yaml` (ADR-0100 §2): nada de `casos visto`, `casos ingerir`, reparto, ticks ni `cobertura_material`.
> - `docs/plan/PREMISA-COSTES.yaml` (fijado por su sha) y ninguna cifra pre-registrada. El cuerpo de ADR-0100 no se toca: solo su recuadro (D0).
> - Julio de 2024: su libro sigue cerrado por la guardia hasta su rama.
> - El vídeo de enero no entra al corpus y no se abre (ni fotogramas, ni audio, ni transcripción): de él, solo nombre, bytes, sha256 y `ffprobe`, en el Escritorio. Entra en su propia rama.
> - Ningún resultado: ni R, ni pips de salida, ni PnL, ni ningún agregado de resultado. Del libro solo se usan `dateStart`, `side`, `entryPrice` e `initialSL`; de `avgClosePrice` y `dateEnd` solo se comprueba que la columna existe.
> - La hoja de ruta y la Next Action: van en el cierre.
>
> ## 3. Fase 0 (inventario; solo la apertura escribe en el repo)
>
> - 0.1 La base, con `abrir-rama`.
> - 0.2 Repite y escribe, con fichero:línea o salida de comando:
>   - (a) 2024-01 no está en `knowledge/cases/meses_reservados.yaml`;
>   - (b) `casos_reservados(repo)` y `casos_ocultos(repo)` no tienen ningún caso de 2024-01 (recuento, sin ids);
>   - (c) ADR-0100 §2 y las claves `entra` y `valida_si` de `PREMISA-COSTES.yaml`;
>   - (d) que `CLAUDE.md` (hacia :162-165) y `docs/runbooks/MIRAR-EL-MATERIAL.md` ya llevan la frase de los meses de 2024 (ADR-0100 «Impacto»), y qué textos de la guardia quedan imprecisos al añadir 2024-01 porque nombran meses sin año (el docstring hacia :16-21, `R_LIBRO` hacia :103-109 y el comentario sobre `MESES_DE_DESARROLLO` hacia :349-352; verifica las líneas).
> - 0.3 El material, sin abrir nada:
>   - lista SOLO nombres, bytes y fechas de modificación de `C:\Users\USER\Desktop\backtest-costes-2024\enero\` (ninguna otra carpeta del Escritorio) y el sha256 de cada fichero;
>   - del vídeo, `ffprobe` (duración, pistas de audio y metadatos de la cabecera), sin extraer nada;
>   - si hay algo que no sea el vídeo y un libro (imágenes, otro libro), solo nombre, bytes y sha256, y dilo: no se copia.
> - 0.4 Pídele a Aleks en el terminal dos cosas, y copia sus respuestas tal cual al informe:
>   - que copie SOLO el libro, sin renombrarlo, a `corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/` (carpeta nueva, en la misma raíz que `Backtest Julio 2026`, la que protege la guardia e inventaría `corpus inventory`). Comprueba que el sha256 de la copia es el del original;
>   - que lea él, una sola vez, la fecha MÍNIMA y la MÁXIMA de la columna `dateStart` del libro y nada más (ADR-0072, como en julio de 2026: punto 2 de la PARADA de `trabajo/entrada-julio`). Decláralo en HOLDOUT ese mismo día. Si alguna de las dos cae fuera de enero de 2024, PARADA (g).
>   - Mientras no conteste, sigue con 0.5, D0, D1 y D2. Nada del libro se lee antes de su respuesta.
> - 0.5 El terreno, con fichero:línea y sin cambiar nada:
>   - `guardia.py`: qué decide si un libro se lee (`mes_de`, `_MES`, `motivo_fichero`, `_motivo_material`, `_motivo_backtest`) y con qué regla quedan hoy la carpeta y el NOMBRE REAL del libro, medido con la `Politica` y sin leer el libro. Si el nombre no lleva un mes y un año que `mes_de` lea como 2024-01, PARADA (b);
>   - los tests que fijan la lista o la comparan con `main`. El auditor del consultor midió, en una copia con 2024-01 añadido, que rompen tres de `test_guardia_claude.py`: `test_la_politica_lee_los_repartos_las_sesiones_y_los_meses` (hacia :138), `test_contra_el_repo_real_ve_lo_mismo_que_el_codigo` (hacia :148) y `test_la_guardia_frente_a_la_de_main_caso_a_caso` (hacia :432, que espera julio de 2026 y cuya matriz, `_NOMBRES_DE_MES` hacia :363, no tiene meses de 2024); y que no rompen el de hacia :187, `test_julio_se_lee_y_lo_demas_sigue_cerrado`, `test_el_libro_de_julio_se_lee_en_el_repo_real` ni los dos de la lista blanca de `test_cuarentena_por_condicion.py`. Repítelo tú y di lo que salga;
>   - cómo se bajaron las velas de julio de 2026 (el nombre del dataset, el símbolo y la escala de `data/manifests/eurusd-m1-2026-07-aa162170.yaml`) y qué leen los manifiestos de M1 en `make check` y en el kit. El auditor vio que el sesgo de `make check` solo recorre la construcción y que `manifiestos_del_prefijo` (`cases/paquete.py`, hacia :593-609) mete todo dataset `eurusd-m1-` en cada `kit build` nuevo: compruébalo, porque es lo que hace necesaria la entrada de `vistos.yaml`;
>   - el procedimiento del huso: la cabecera de `libros.yaml`, `knowledge/corpus/criterio_huso.yaml`, `scripts/huso_por_velas.py` y los dos guiones que lo repiten sobre todas las filas de un mes sin reparto (`anexos/RELOJ-INVIERNO/huso_enero.py` y `anexos/ENTRADA-JULIO/huso_julio.py`), incluido qué hace `vela_de` con un minuto sin vela (hacia :110-116 de `huso_julio.py`);
>   - `corpus inventory`: qué metería hoy en `manifest.yaml` además del libro (si no se puede medir sin escribir, dilo y mídelo en D4 antes de commitear);
>   - `vistos.yaml`: el esquema de una entrada de `meses`, qué exigen de ella `knowledge validate` y `kit check`, y si una entrada 2024-01 cambia la salida de `kit check` de algún paquete (mídelo antes y después, como se hizo con septiembre; ver el comentario de esa entrada).
> - 0.6 El auditor `auditor-encargo`, contra este encargo.
>
> ## 4. PARADAS condicionales
>
> Escribe la fase 0 en el informe y sigue. Cada PARADA para solo lo que depende de ella; todo lo demás se termina:
> - (a) El libro no está en la carpeta, o su sha256 no es el del original: para D3 a D5.
> - (b) La guardia no lee el nombre del libro como 2024-01. Decisión ya tomada: Aleks renombra la COPIA (nunca el original) a `backtesting-analytics ENERO 2024.<su extensión>`; los bytes no cambian, y el nombre original queda en el informe y en la `medida` de `libros.yaml`. Dale el comando exacto para lanzarlo con «!», comprueba después el sha256 y sigue.
> - (c) El libro no es un xlsx con la pestaña `backtesting-analytics`; le falta alguna de `dateStart`, `side`, `entryPrice`, `initialSL`, `avgClosePrice` o `dateEnd`; o `dateStart` no casa en todas las filas con un mismo formato de `FORMATOS` (`corpus/libros.py`). Para D3 a D5, no toques `src/` y dime qué falta con el mensaje del lector, que nombra solo lo esperado que falta.
> - (d) El huso sale NO CONCLUYENTE, o un control no da su huso declarado: el libro no se declara; sigue con lo demás.
> - (e) `corpus inventory` mete en `manifest.yaml` algo que no sea el libro de enero de 2024: no lo commitees y para D4.
> - (f) Las velas nuevas cambian alguna cifra, golden o salida de lo que ya corre en `make check`: para y dilo antes de commitear el manifiesto.
> - (g) La mínima o la máxima de `dateStart` que lea Aleks cae fuera de enero de 2024: el libro no se toca (puede traer días de otros meses, reservados incluidos, y un agregado sobre ellos no se lee nunca, ADR-0037); para D3 a D5 y decide el consultor.
>
> Si se da alguna, el informe dice arriba qué quedó parado y por qué, y entregas igual como lista para revisión.
>
> ## 5. Decisiones dadas por adelantado
>
> - D0. **La excepción, donde está la regla** (en un commit propio, antes de leer el libro):
>   - al final de ADR-0100 §2, un recuadro fechado, sin tocar el cuerpo: «RECUADRO (2026-11-28, `trabajo/entrada-enero-2024`; el cuerpo no se toca). El backtest entra en dos ramas. La de enero de 2024 aplica "Cómo entra" a enero y no mide nada. La de julio de 2024 aplica "Cómo entra" a julio y §3 y §4 a los dos meses, con el libro de enero ya declarado. Ninguna cifra de §3 se calcula antes de tener los dos meses. Decisión del consultor del 2026-11-28: así, un problema del libro de enero se sabe antes de que el trader acabe julio.»
>   - en `CLAUDE.md`, la frase «y se leen solo desde su rama de entrada» pasa a «y se leen solo desde sus ramas de entrada (ADR-0100 §2, recuadro del 2026-11-28: la de enero de 2024, sin medidas, y la de julio de 2024, con las de los dos meses)».
> - D1. **La guardia** (en su propio commit; la rama se empuja como `fix/`):
>   - 2024-01 entra en `MESES_DE_DESARROLLO`, con el comentario «Enero de 2024, desde `trabajo/entrada-enero-2024`: construcción para la premisa por ADR-0100 §2; no es `construccion` de criterio_fidelidad.yaml». Solo 2024-01: julio de 2024 entra en su rama.
>   - Los textos de 0.2 (d) pasan a decir el año («enero, abril, julio y agosto de 2026, y enero de 2024 por ADR-0100»), sin cambiar lo que deciden.
>   - Los tres tests de 0.5 que rompen se ponen al día a la vista: los dos de `meses_legibles` con 2024-01, y en el de la comparación con `main`, la matriz gana 2024-01 y 2024-07 y lo esperado pasa a ser lo de enero de 2024.
>   - Tests que rompen a propósito en los dos sentidos, con la grafía real del libro y con la de la matriz:
>     - el libro de enero de 2024 se lee y su carpeta deja de cerrarse;
>     - las imágenes de esa carpeta siguen en `R_CAPTURA`;
>     - sin 2024-01 en la lista, el libro y la carpeta vuelven a `R_SIN_ABRIR`;
>     - un libro de julio de 2024 y los de febrero y marzo de 2026 y diciembre de 2025 siguen cerrados;
>     - un día de enero de 2024 en una partición reservada cierra el mes (como el test hacia :187).
>   - La comparación caso a caso con la guardia de `main` (el test y la tabla del informe): solo cambia lo de enero de 2024 que deja de cerrarse, y sus imágenes no.
> - D2. **Las velas**: `uv run botsito data download --dataset eurusd-m1-2024-01 --simbolo <el de julio de 2026> --escala <la de julio de 2026> --desde 2024-01-01 --hasta 2024-01-31`, y después `uv run botsito data check --dataset <id> --hashes`. El manifiesto va en su commit, con el trailer `Fuente: ADR-0005` que pide la propia salida de `data download` (`cli.py`, hacia :2907), tras la comprobación de (f).
> - D3. **El huso**: un anexo `huso_enero_2024.py` que repite `huso_julio.py` (con la raíz y la salida por argumento):
>   - pide al lector todos los días de enero de 2024 y ninguno más, comprobando dentro 0 ocultos, 0 reservados y que 2024-01 no está en `meses_reservados.yaml`;
>   - una fila cuyo minuto no tenga vela en el dataset de D2 cuenta como «sin vela», se dice cuántas son y no se busca otro dataset;
>   - UTC frente a Europe/Madrid, con las cifras de `criterio_huso.yaml`; Etc/GMT-2 solo como dato, como en `huso_enero.py`;
>   - el formato es el único de `FORMATOS` que casa con todas las filas, como se hizo con enero y julio de 2026 (sus `medida` en `libros.yaml`); dilo frente a ADR-0039 §1;
>   - controles con el mismo método sobre enero de 2026 (invierno, UTC), agosto de 2026 (UTC) y julio de 2026 (Europe/Madrid), para cubrir los dos veredictos, y con `scripts/huso_por_velas.py` de `main` sobre sus días `dev`;
>   - lee solo `dateStart` y `entryPrice`, por el lector único (`corpus.libro`), con una declaración en memoria por huso, e imprime solo recuentos y tasas.
> - D4. **La declaración**, tras D3, en dos commits:
>   - primero, `uv run botsito corpus inventory`, con el diff de `manifest.yaml` en el informe (solo el libro; si no, (e)), en su propio commit, con el trailer `Fuente: ADR-0100` (como mayo y septiembre, que citaron en `vistos.yaml` el commit de su inventario);
>   - después, en un commit con el trailer `Fuente: ADR-0039, ADR-0100` y el anexo de D3:
>     - `libros.yaml`, entrada nueva y nada más (la cabecera no se toca): `fichero`, `lecturas` (el formato y el huso medidos), `medida` (las cifras de D3, los controles y, si hubo (b), el nombre original), `declarado_el` (el día) y `fuente: [ADR-0039, ADR-0100]`;
>     - `vistos.yaml`: mes `"2024-01"`, motivo «backtest con costes de enero de 2024 que el trader hizo para ADR-0100 (disparador b)», `fuente` con el commit del inventario, ADR-0100 y «entregado por el trader a Aleks el 2026-11-28; sin captura en el corpus», y `visto_el: "2026-11-28"` (la fecha de la entrega, a más tardar). `kit check` da la misma salida antes y después;
>     - la fila de HOLDOUT de lo leído ese día.
> - D5. **Lo de «Cuándo vale» que sale del libro**, en un anexo `libro_enero_2024.py` con la declaración ya escrita, sobre las filas de los días de enero de 2024 que devuelve el lector (fuera de esos días no se cuenta nada), e imprimiendo solo recuentos y fechas de enero de 2024:
>   - que existen las seis columnas de (c): se piden como cabeceras esperadas, y de `avgClosePrice` y `dateEnd` no se usa ningún valor;
>   - cuántas filas devuelve; cuántas sin `initialSL` (ADR-0100 §3: quedan fuera, contadas); cuántas con un `side` que no sea de compra ni de venta; cuántas con un `entryPrice` que no sea un número. El lector salta sin contar las filas con `dateStart` vacío (`corpus/libro.py`, hacia :181): dilo como límite;
>   - de los días laborables de enero de 2024 (día en `huso_operativa`), cuántos tienen al menos una fila y la lista de los que no tienen ninguna, sin recuento por día. Con el libro ya declarado y ningún día de 2024 en una partición, son filas de construcción por ADR-0100 §2 y no la lectura del universo de ADR-0072, que hizo Aleks en 0.4: escríbelo así;
>   - sin veredicto de «válida» o «no válida»: eso se juzga con el vídeo, en su rama. Sirve para comparar con el vídeo y, si falta algo, avisar al trader antes de que acabe julio.
> - D6. **Las condiciones de ADR-0100 §2 sobre los meses**, al informe como hechos y con la decisión del consultor:
>   - uno de cada mitad del año: sí, enero y julio;
>   - pedidos por escrito por Aleks: sí, la primera vía de la regla (`CONTRASTE-TRADER.md` §6.4, el mensaje de las 18:00 del día de la captura 3), con sus matices: la petición era condicional («si todavía no arrancaste…»), antes el trader había aceptado por escrito junio y noviembre, y el día sale del «Ayer» de otra captura, sin confirmar por Aleks;
>   - que el trader no los haya operado nunca en backtest: no hay línea escrita (`CONTRASTE-TRADER.md` §6.4, «Dos hechos»). Aleks se la pide hoy por WhatsApp, junto con la confirmación de que los meses son enero y julio de 2024.
>   - Decisión: ninguna medida de §3 se calcula sin esa línea. Si el trader dice que ya hizo alguno de los dos meses, decide el consultor antes de medir. Si Aleks te pega la respuesta durante la rama, cópiala al informe tal como te la pegue y pídele la captura para «Mensajes del trader».
>
> ## 6. Entrega
>
> - Los commits de la rama, cada uno con su `make check` sellado: la apertura; la fila de HOLDOUT del día; D0; la guardia y sus tests (D1); el manifiesto de las velas (D2); el inventario (D4, primero); `libros.yaml`, `vistos.yaml` y el anexo del huso (D3 y D4, después); el anexo de D5 y el informe.
> - La CI de Linux, porque toca `.claude/`: `git push origin trabajo/entrada-enero-2024:refs/heads/fix/entrada-enero-2024` (`RITUAL.md`, hacia :103), con los números de run. El único fallo aceptado es el de `state check` por el nombre `fix/`.
> - El informe `docs/validation/ENTRADA-ENERO-2024.md`, con:
>   - la fase 0, con las respuestas de Aleks tal cual, y el encargo punto por punto, con su evidencia;
>   - las desviaciones (la de §1 incluida);
>   - la comparación caso a caso de la guardia;
>   - lo de D3, D5 y D6;
>   - las exposiciones del día y el tamaño de `PROJECT_STATE.md`;
>   - «Para la orden de cierre», una propuesta por línea:
>     - en la F de la Next Action, el texto nuevo del backtest con costes (enero de 2024 entrado sin medir; julio pendiente), simulado contra TODOS los tests de `PROJECT_STATE.md` y no solo `test_hoja_de_ruta`, sin pasar de 25.000 bytes (hoy 24.054);
>     - el `Estado` nuevo de R4.10 en `HOJA-DE-RUTA.md`;
>     - la fila de esta rama en `ERRORES-RECURRENTES.md`, que lleva además un error del consultor en el cierre de F39s: la orden mandaba copiar «tal cual» una línea de Technical Debt sin probarla contra los tests de `PROJECT_STATE.md`, y `test_las_rutas_de_project_state_existen` rompió por una ruta con llaves. Lección: toda línea que una orden manda a `PROJECT_STATE.md` se simula contra todos sus tests antes de entregarla;
>     - la rama siguiente: el vídeo de enero de 2024 (su `video_id`, su `drive_id`, la transcripción y la comparación con lo de D5 y con las condiciones de ADR-0100 §2).
> - El revisor (skill `entregar-rama`), con su informe pegado al final del tuyo. Que mire sobre todo la comparación caso a caso de la guardia, el recuadro de D0, que no se haya usado ninguna columna de resultado ni abierto el vídeo, y que nada commiteado lleve fechas reservadas ni cifras de resultado.
> - Termina con: «Rama lista para revisión, NO cerrada.»

## Respuesta del consultor a las dos preguntas de la fase 0 (2026-11-28)

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR (2026-11-28) a tus dos preguntas de trabajo/entrada-enero-2024. Cópiala tal cual al informe y aplícala punto por punto. Termina antes lo que estés corriendo; nada de lo de abajo se escribe mientras corra un make check.
>
> 1. La excepción a ADR-0039 §1: opción (b). La decide el consultor y la escribes tú:
>    - En un commit propio, ANTES de leer ninguna fila del libro (D3), añade al final del §1 de `docs/adr/0039-ningun-libro-se-lee-sin-su-formato-y-su-huso.md`, debajo de las dos NOTAS que ya tiene, esta NOTA tal cual, sin tocar el cuerpo:
>      > **NOTA del 2026-11-28 (ADR-0100 §2 y su recuadro del 2026-11-28; decisión del consultor; no reescribe el cuerpo).** La excepción de arriba se extiende a los libros del backtest con costes del trader, enero y julio de 2024: Aleks lee solo su columna de fechas (la mínima y la máxima de `dateStart`), una vez y antes de declarar el libro, para comprobar que no trae días de otros meses (ADR-0037), y lo declara el mismo día en `HOLDOUT-EXPOSICIONES.md`. Estos meses no se sortean.
>    - Mete `docs/adr/0039-ningun-libro-se-lee-sin-su-formato-y-su-huso.md` en `rutas_permitidas` del contrato en ese mismo commit, con su motivo, y comprueba que no queda tapado por `rutas_protegidas`.
>    - Antes de escribirla, busca con grep quién cita las NOTAS de ADR-0039 §1 (tests, CLAUDE.md, runbooks, MIRAR-EL-MATERIAL) y di si alguno tiene que nombrar la nueva. Si alguno la necesita, propónlo para la orden de cierre; en la rama solo cambia el ADR.
>    - La fila de HOLDOUT del día, al día antes del make check de ese commit.
>
> 2. La lectura de Aleks (ADR-0072 y la NOTA de arriba), hecha el 2026-11-28 sobre el ORIGINAL del Escritorio, solo la columna `dateStart`, una vez, cerrando sin guardar. Sus dos fechas, tal cual las pegó:
>    - mínima: 2024/01/02 07:50:30
>    - máxima: 2024/01/29 08:39:10
>    Las dos caen en enero de 2024: no hay PARADA (g). Cópialas tal cual al informe y a la fila de HOLDOUT del día (Aleks vio la hoja abierta en Excel, mirando solo esa columna; decláralo así).
>    - Comprueba que la copia del corpus tiene el sha256 del original.
>    - Comprueba que el sha256 del original del Escritorio no ha cambiado desde 0.3 después de que Aleks lo abriera y lo cerrara sin guardar. Si cambió, PARA y dilo antes de seguir. Si ves un fichero de bloqueo `~$…` junto al original, dilo y no lo toques.
>    - Que esas dos fechas caen en enero NO sustituye a lo de D5: D5 sigue contando, con el libro ya declarado, los días laborables sin filas (enero termina el 31).
>
> 3. Lo que encontraste al inventariar:
>    - la ruta real del material (`backtest-costes-2024\`, sin la subcarpeta `enero\`) es una desviación del encargo; el error es del consultor, que no comprobó la ruta que le dieron. Decláralo así en el informe y propón la línea para la fila de ERRORES-RECURRENTES;
>    - las siete imágenes de WhatsApp siguen sin abrirse y no se copian; en el informe solo su nombre, sus bytes y su sha256. Qué son lo dirá Aleks; hasta entonces no las toca ninguna rama.
>
> 4. Si Aleks te pega la respuesta del trader sobre si ya había operado enero o julio de 2024 en backtest, aplica D6 tal cual.
>
> Lo que sigue: la NOTA (punto 1), D3, D4 (el inventario en su propio commit primero; si ya corriste corpus inventory, enséñame su diff de manifest.yaml en el informe y aplica (e) si trae algo que no sea el libro), D5, el revisor y el informe al día. Termina con: «Rama lista para revisión, NO cerrada.»

## Añadido del consultor a esa respuesta, punto 3 (2026-11-28)

> AÑADIDO DEL CONSULTOR (2026-11-28) a la respuesta anterior, punto 3. Cópialo tal cual al informe.
>
> Aleks confirma que las siete imágenes de WhatsApp de backtest-costes-2024\ son capturas del resumen de FX Replay con sus métricas, es decir, capturas de Analytics: prohibidas en bloque (CLAUDE.md, punto 3; ADR-0037). No se abren, no se copian al corpus ni a ninguna carpeta del repo, y ninguna rama las toca nunca; en el informe solo su nombre, sus bytes y su sha256. La fila de HOLDOUT del día declara que el trader las envió por su cuenta con el backtest de enero de 2024 (ADR-0100 §2: se declara el mismo día y la lectura sigue siendo la de aquí), que la sesión no las abrió y que Aleks tampoco las miró. Para la orden de cierre: que la rama del vídeo y la de julio nombren estas siete imágenes como excluidas.

## Respuesta del consultor a la PARADA (c) (2026-11-29)

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR (2026-11-29) a la PARADA (c) de trabajo/entrada-enero-2024. Cópiala tal cual al informe y aplícala punto por punto. Hoy es otro día: la fila de HOLDOUT del 2026-11-29 va antes del primer make check.
>
> 1. La pestaña. Aleks, que abrió el libro el 2026-11-28 para leer la columna de fechas, informa hoy, 2026-11-29: el libro tiene UNA sola hoja, llamada «analytics», y `dateStart` está en esa hoja, en la columna 2. Decisión: no hace falta reexportar ni tocar `src/`. `filas_de_los_dias` recibe la pestaña como argumento (`corpus/libro.py`, firma y docstring: «`pestana` y `cabeceras` son lo ESPERADO, escrito antes de abrir»), y eso es justo lo que pide ADR-0037 §5: la pestaña se declara antes, se selecciona y no se enumera. El libro no tiene ningún día reservado (enero de 2024; la mínima y la máxima de dateStart que leyó Aleks, en el informe).
>    - Los anexos de D3 y D5 llevan la pestaña como constante escrita, `PESTANA_ENERO_2024 = "analytics"`, con un comentario que cita esta respuesta. No usan `PESTANA_OPERACIONES` para este libro; los controles de 2026 siguen con `PESTANA_OPERACIONES`.
>    - La fila de HOLDOUT del 2026-11-29 declara lo que Aleks leyó del libro: el nombre de la única hoja y la columna de `dateStart`. Al abrirlo el día 28 vio la hoja en Excel, mirando solo la columna de fechas (ya declarado). Nada más.
>    - En la `medida` de la entrada de `libros.yaml`, además de lo de D3: «pestaña: analytics (única hoja; la nombró Aleks el 2026-11-29; los libros de 2026 traían backtesting-analytics)».
>    - Para la orden de cierre y la rama de julio: el código de medida de ADR-0100 §3 (premisa, viabilidad) lee hoy `PESTANA_OPERACIONES`. La rama de julio tiene que pasar la pestaña de cada libro desde lo declarado. Si eso exige tocar `src/`, va con su propio test y, si cambia un contrato del lector, con su ADR. Proponlo en el informe; aquí no se toca.
>
> 2. D3, D4 y D5, en el orden del encargo, con la pestaña de arriba:
>    - Los anexos los lanza Aleks con «!» (la guardia te niega los guiones con la raíz por argumento: ya lo sabes, dale los comandos exactos de una vez).
>    - D3: solo `dateStart` y `entryPrice`, como dice el encargo.
>    - D5: la existencia de `avgClosePrice` y `dateEnd` se comprueba pidiendo las seis cabeceras para UN solo día sin operaciones (un sábado de enero de 2024, por ejemplo 2024-01-06), para que el lector compruebe la cabecera sin cargar ningún valor de esas columnas. El resto de D5 pide solo `dateStart`, `side`, `entryPrice` e `initialSL`.
>    - Si falta una columna o ningún formato casa, PARADA (c) otra vez, con el mensaje del lector tal cual.
>    - El anexo de diagnóstico `mensaje_del_lector.py` (hallazgo b2 del revisor) no se vuelve a lanzar. Decláralo como desviación (pidió las seis columnas para todos los días) y su lección va a la fila de ERRORES-RECURRENTES: un anexo de diagnóstico pide solo las columnas que el encargo deja leer.
>
> 3. `vistos.yaml`: la entrada 2024-01 entra ya, sin esperar a D3, porque no depende de leer el libro y, sin ella, un `kit build` nuevo metería enero de 2024 en su universo (las velas ya están). Va en su propio commit, con el trailer `Fuente: ADR-0100`, y su `fuente` lleva el commit del inventario (a4b47d27), ADR-0100 y «entregado por el trader a Aleks el 2026-11-28; sin captura en el corpus», con `visto_el: "2026-11-28"`. `kit check` da la misma salida antes y después; si no, PARA y dilo.
>
> 4. D6 sigue igual: si Aleks te pega la respuesta del trader, la aplicas; si no, queda pendiente y ninguna medida de §3 se calcula sin ella (eso es de la rama de julio).
>
> Lo que sigue: la fila de HOLDOUT del día, vistos.yaml (3), D3, D4 (libros.yaml), D5, el revisor sobre lo nuevo, la CI por fix/ con el número de run, y el informe al día con «Para la orden de cierre». Termina con: «Rama lista para revisión, NO cerrada.»

## Respuesta del consultor a la segunda PARADA (c) y a la segunda pasada del revisor (2026-11-29, 2.ª)

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR (2026-11-29, 2.ª) a la segunda PARADA (c) y a la segunda pasada del revisor de trabajo/entrada-enero-2024. Cópiala tal cual al informe y aplícala punto por punto. Nada se escribe mientras corra un make check.
>
> 1. Diagnóstico de la pestaña, decisión del consultor:
>    - Si el lector no encuentra ni «backtesting-analytics» ni «analytics», el problema puede no ser el nombre: el espacio de nombres del libro (un xlsx «Strict», que `_NS` no reconoce), la grafía exacta (mayúsculas o espacios que Excel no enseña) o la forma del fichero.
>    - Este libro no tiene ningún día reservado (enero de 2024; la mínima y la máxima de dateStart que leyó Aleks, en el informe), y la restricción de ADR-0037 §5 de no enumerar es «contra un fichero que contenga días reservados». Por eso se autoriza, SOLO para este libro (sha 3e7c874f…62dc), un anexo de diagnóstico `estructura_enero_2024.py` que lee del zip SOLO `[Content_Types].xml` y `xl/workbook.xml` e imprime:
>      - el espacio de nombres raíz de `workbook.xml`;
>      - el número de elementos `sheet` y, para cada uno, su atributo `name` con `repr()` (para que se vean los espacios y las mayúsculas);
>      - si existe `xl/worksheets/sheet1.xml` (sí o no);
>      - si el `ContentType` del cuaderno es el de transitional o el de strict.
>    - No abre `xl/worksheets/`, ni `sharedStrings.xml`, ni ningún otro miembro, y no imprime ninguna celda.
>    - Comprueba dentro que el sha del fichero es el de este libro; si no, sale sin leer. Lo lanza Aleks con «!», y su salida va al anexo y a la fila de HOLDOUT del día.
>    - Con la salida, sin preguntarme:
>      - (i) si el espacio de nombres es el de siempre y hay una sola hoja cuyo nombre exacto difiere de «analytics» (mayúsculas o espacios), usa ese nombre exacto como `PESTANA_ENERO_2024`, dilo en el informe y sigue con D3, D4 y D5;
>      - (ii) en cualquier otro caso (otro espacio de nombres, otro ContentType, más de una hoja, o un nombre que no es una variante de «analytics»), PARADA con la salida tal cual. No toques `src/` ni el libro, y propón las vías (que el lector acepte ese formato con su ADR en su propia rama; que el trader exporte otra vez desde FX Replay; otra que veas). Decido yo.
>
> 2. La segunda pasada del revisor:
>    - a1: de acuerdo, el lector carga en memoria todas las celdas antes de filtrar por día. La frase corregida queda así: pedir un sábado garantiza que no se DEVUELVE ni se usa ningún valor de resultado, no que no se cargue. Aplícala en el informe y en el anexo de D5.
>    - a2: de acuerdo, dilo.
>    - a3: decido `visto_el: "2026-11-27"`. Es lo que se pide, la fecha a más tardar en que el trader ya lo había visto, y las fechas de modificación del vídeo y de las capturas (0.3) demuestran el 27. La `fuente` de la entrada añade «fechas de modificación de los ficheros entregados (ENTRADA-ENERO-2024.md, 0.3)», y el motivo sigue diciendo que se le entregó a Aleks el 2026-11-28. Si la entrada ya está commiteada con el 28, cámbiala en un commit nuevo con el trailer `Fuente: ADR-0100`. `kit check`, igual antes y después; si no, PARA.
>    - a4, a5, a6 y b1: de acuerdo como los propones.
>
> 3. Lo demás sigue igual: el informe al día, el último commit sellado, la CI por fix/ con el número de run y «Para la orden de cierre». Termina con: «Rama lista para revisión, NO cerrada.»

## Añadido del consultor sobre D5 (2026-11-29)

> AÑADIDO DEL CONSULTOR (2026-11-29) para trabajo/entrada-enero-2024. Cópialo tal cual al informe, en lo de D5 y en «Para la orden de cierre».
>
> Aleks informa hoy, 2026-11-29, que el trader le dijo por WhatsApp que el backtest de enero de 2024 PARÓ EL 29: no operó el 30 ni el 31. Así que los dos laborables sin filas del final de D5 (el 30 y el 31) no son operaciones que falten del libro, sino días que no se grabaron (el 1 es festivo).
>
> Decisión del consultor:
> - Para ADR-0100 §2 («Cuándo vale»), el libro de enero cuenta para los días grabados, del 2 al 29 de enero de 2024. Que traiga todas las operaciones de esos días lo comprueba la rama del vídeo.
> - Las medidas de §3 de la rama de julio cuentan, en enero, solo los días de mercado del 2 al 29 (no el 30 ni el 31). Esto va a «Para la orden de cierre», como herencia para la rama de julio.
> - No se le piden al trader el 30 ni el 31: saldría un libro nuevo para dos días, y si falta N, §4 ya prevé añadir meses.
> - La captura del mensaje del trader la copia Aleks a «Mensajes del trader» cuando pueda. Hasta entonces, en el informe va como «informado por Aleks», sin literal.
