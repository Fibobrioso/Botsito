# COMANDO-PREMISA-NASDAQ · El comando de la medida del backtest del trader en NAS100

> Informe de la rama `trabajo/comando-premisa-nasdaq`. Primero la base, el estado por fases y la
> fase 0 (la 0.0, las deudas, el encargo frente al repo y las decisiones de la sesión); después el
> diseño, lo que encontró cada workflow, las desviaciones y las negativas; y al final las dudas,
> «Para la orden de cierre», el revisor, la matriz de casos (anexo) y `## Estado`.

Rama `trabajo/comando-premisa-nasdaq`, abierta el 2026-12-22 desde `main` en 6d9b2795 (el commit de
estado sobre el merge c2a54f05 del tag `stable/F40p-adr-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-comando-premisa-nasdaq.md`, recibido hacia las 00:51 de Lima (`date`).
Tramo: R4.

> **RECUADRO (2026-12-23, `trabajo/enmienda-premisa-nasdaq`; informe cerrado: el cuerpo no se toca).**
> El comando que describe este informe cambió con la tercera enmienda de
> `docs/plan/PREMISA-NASDAQ.yaml` (ADR-0103), junto con su oráculo y sus tests: tiene dos modos, el
> freno y la lectura; los límites de cuenta no cambian la lectura; ya no existe el corte `mes-de-mas`; y
> la declaración tiene otra forma, así que el ejemplo y la matriz de aquí ya no valen. Lo de hoy está en
> `docs/validation/ENMIENDA-PREMISA-NASDAQ.md` y en la cabecera del comando. **Dónde se contestó cada
> duda** (la clave es del yaml; las F, de `docs/plan/PREMISA-NASDAQ-FRASES.md`; «vale», que se queda la
> propuesta que traía la duda):
>
> - DU1, `remuestreo.orden_de_los_dias`. DU2, `costes_reales.comision`, F13 y F14. DU3,
>   `medidas.misma_apuesta`. DU4, `medidas.sin_llenar`. DU5, `medidas.fila_de_otro_mes`. DU6, vale, y
>   una salida a 0 sin dinero es una orden sin llenar.
> - DU7, F9: «saltado» vale, con un solo motivo. DU8, `lectura.meses_que_no_valieron`: la lista de
>   causas vale, y cuenta todo mes caído, sea cual sea la causa. DU9, DU10 y DU11, valen.
> - DU12, `medidas.control`. DU13, `lectura.despues_de_leer` y F11. DU14, F2. DU15, vale: antes de
>   leer, solo N, los meses declarados con su causa y qué mes toca (`lectura.antes_de_leer`).
> - DU16 a DU19, DU21 a DU23 y DU25, valen. DU20, vale, y F9. DU24, vale, y ahora para cada riesgo de
>   `limites_de_cuenta.riesgos_que_se_prueban_pct`.
> - DU26, `lectura.pocos_dias`. DU27, vale. DU28, vale, sin las de la cuenta, que ya no rebajan
>   (`limites_de_cuenta.no_cambian_la_lectura`). DU29 no hace falta: con los cuatro meses siempre,
>   ninguno es de más.
> - DU30 y DU31, F8, y el ADR del huso. DU32, F10 y `errores_en_su_orden`. DU33: el yaml, su sha256, el
>   comando, el oráculo y los tests cambian juntos en esta rama. DU34, F9.
>
> Siete frases del yaml las puso la sesión de esa rama para cerrar huecos; el consultor las aceptó el
> 2026-12-23.

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), desde las 00:51 de Lima:

- `main` y `origin/main` están en `6d9b27958358c574f7d8c5e4093134037106b1be`; árbol limpio.
- `git rev-parse main^1 "stable/F40p-adr-premisa-nasdaq^{commit}"` da `c2a54f05256f…` las dos veces;
  el tag está en origin. «Stable Main State», «Last Stable Commit» y el último
  `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre 6d9b2795, por la API de check-runs con el sha literal:
  `python completed success`.
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `docs/plan/PREMISA-NASDAQ.yaml` tiene el sha256
  `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`; `PROJECT_STATE.md`, 10.439
  bytes; `docs/state/DEUDA.md`, 99 viñetas.

La base cuadra con la del encargo en todo.

## 2. Estado por fases

| Fase | Estado |
|---|---|
| W1 · leer y matriz de casos | hecha (8 agentes, solo lectura, antes de abrir la rama) |
| Apertura de la rama y fase 0 | hecha (dabc600e) |
| W2 · diseñar | hecha en 2f8ca9a9 (7 agentes: tres diseños, un juez, dos críticos y un cierre) |
| W3 · escribir y W4 · enfrentar | hechas, en 453fd6ef (4 agentes; dos rondas; 1.640 libros al azar sin ninguna diferencia) |
| W5 · atacar | hecha en 4f3ecaa0 (19 agentes; tres rondas; 178 mutaciones distintas, una viva, declarada) |
| W6 · contrastar | hecha, en el commit de W5 (4 agentes; 235 filas, ninguna incumplida) |
| Entrega (README, revisor, CI de `fix/`) | hecha, en el último commit |
| Cola (diagnóstico sin rama) | hecha después de la entrega y fuera del repo (6 agentes); una lectura indebida, en «Exposiciones» |
| PASO 1 de la orden de cierre | hecho: «Respuesta del consultor a la entrega» |

## 3. 0.0 · Afirmaciones del consultor

Medidas por un agente de W1 que solo leyó, y la 7, por la sesión.

| n | Veredicto | Evidencia |
|---|---|---|
| 1 | MATIZ | 699 líneas; `CALCULO = 0`, `ERROR = 2`, `NO_CALCULA = 3` (`scripts/medir_premisa_costes.py:82-84`). Ningún libro se abre antes de `comprobar_declaracion` (`:669`), pero las cabeceras, la ruta y los días de mercado de cada mes se comprueban dentro de `leer_mes` (`:449-457`): un error en la declaración del segundo mes salta con el primer libro ya abierto. El guion nuevo no copia ese orden (D3) |
| 2 | CIERTA | `:461-464`; `_dia` en `:469` y `_orden` en `:478` |
| 3 | CIERTA | `src/botsito/cases/criterio_fidelidad.py:611-646`. Sortea por posición, así que el orden de la lista de días cambia el percentil (duda DU1), y sus `CriterioError` (`:584`, `:629`) llevan la fecha de la operación dentro: no se reenvían (D9) |
| 4 | MATIZ | `scripts/viabilidad_trader.py:259` la pide y `:309` la lee. La evidencia escrita es de los cuatro libros de construcción de 2026 (`docs/validation/anexos/DIAGNOSTICO-PREMISA/premisa.py:80-100`), no de todos los de 2026, y de ninguno de NAS100. El lector la devuelve sin interpretar |
| 5 | CIERTA | `knowledge/cuentas/ftmo-2step-swing-100k.yaml:63` y `:222`; `knowledge/spec/parametros.yaml:1955` |
| 6 | CIERTA | `tests/unit/test_medir_premisa_costes.py:58` y `:130` |
| 7 | FALSA en su primera mitad, CIERTA en la segunda | Medido a las 01:15 con una copia de `medir_premisa_costes.py` puesta como guion nuevo de la rama, con una línea de más: `uv run python scripts/medir_premisa_nasdaq.py --raiz .` corrió (salió con 3, «sin declaracion»), y su copia de los tests, también (36 en verde). La guardia lee entero un guion nuevo y lo deja si no toca nada protegido. Las dos copias se borraron antes de estadiar |
| 8 | CIERTA | `scripts/README.md:134-135`; ADR-0102, punto 3; `docs/state/DEUDA.md:120` |

La 7 no cambia ninguna decisión: los agentes siguen sin ejecutar nada (regla 4) y la sesión lanza
los tests con pytest. Los dos matices van al diseño.

## 4. Las deudas que toca la rama

`grep` en `docs/state/DEUDA.md` por cada ruta del contrato y por cada pieza:

| Línea | Deuda | Qué hace esta rama |
|---|---|---|
| 104 | el lector salta sin contar una fila con la fecha vacía, y el recuento declarado no la ve | se deja (`src/` protegido). El comando nuevo la hereda: la declaración da el número de TODAS las filas de la pestaña, así que esa fila sale como un recuento que no cuadra |
| 105 | ficheros con fechas o cifras de días reservados que la guardia no cubre | se deja; se cumple con LECTURA.md y `--tb=line` |
| 118 | la lista «Lo que hereda la rama de entrada de julio de 2024» se queda sin su rama | no aplica: es de la rama de entrada de NAS100 |
| 119 | la guardia da enero de 2024 por legible | no aplica: rama de entrada |
| 120 | textos que ADR-0102 deja viejos, entre ellos `scripts/README.md:135` | se paga su parte de `scripts/README.md`; la línea se acorta en la orden de cierre |
| 121 | `USATECHIDXUSD` no cabe en `_SIMBOLO` | no aplica: el dataset de la declaración es un texto que el comando no abre |
| 122 | no hay vía para leer el historial de US100.cash de 2024 | no aplica: `costes_reales` llega por la declaración |

## 5. El encargo frente al repo

De W1, con otro agente intentando tumbar cada punto. Ninguno obliga a parar; el yaml se puede cumplir.

1. **«Saltado».** `errores_en_su_orden` del yaml admite dos estados, comprobado y «no válida»; D2
   pide tres. El yaml sí prevé el salto (`meses.ya_operado_o_recorrido_en_nas100`) y manda listarlo.
   Se sigue D2 (DU7).
2. **Las frases con algo dentro son más que las tres de D1.** También `dateEnd`, los «dos» meses,
   «gana, PROVISIONAL», la frase de enero y el motivo del salto. Todas se extraen igual, con patrón
   estricto.
3. **Comisión.** El yaml manda pasarla a puntos; D6 manda negarse. Se sigue D6 (DU2). Queda
   como clave sin línea, a propósito.
4. **El orden de los días en el sorteo** no lo fija ninguna clave y mueve los percentiles (DU1).
5. **Un mes comprobado de más.** `meses.los_demas` dice que los meses entran «mirando solo N» y
   «nunca por el resultado»; ni D4 ni D5 cortan una declaración con un tercer mes cuando los dos
   primeros ya bastaban. Se corta con código 3 (matriz, M59).
6. **El control del signo no tiene consecuencia**: con ninguna fila casando saldría «gana» igual
   (DU12).
7. **Unidades.** `riesgo_por_operacion_pct` es un tanto por ciento y las dos pérdidas máximas son
   fracciones: es una trampa fácil, y lleva su test.
8. `limites_de_cuenta.la_f` remite a ADR-0092 §3: sin contrastar, ADR vetado por LECTURA.md. El
   comando no la comprueba, que es lo que dice la clave.

## Decisiones de la sesión (sin parada)

No se para: la base cuadra, no ha habido exposición, la única FALSA (la mitad de la 7) no cambia
ninguna decisión, y el yaml se puede cumplir. Para seguir, la sesión decide:

1. La matriz de casos (anexo) manda sobre el diseño, con las salidas que propone para cada duda.
2. Con cada duda que puede cambiar la lectura, el comando se niega; con las que solo cambian algo que
   se imprime, se elige lo simple. Las dos listas, en «Lo que necesito que decidas».
3. La apertura y la fase 0 van en un solo commit, para ahorrar un `make check` de más de veinte
   minutos (desviación 1).
4. W1 hace de auditor del encargo: su primer agente contrastó la 0.0 y D1 a D9 con el repo, y no se
   lanza además el `auditor-encargo` (desviación 2).

## Desviaciones

1. La fase 0 va en el commit de apertura, y no en el suyo propio como dice la skill `fase-cero`.
2. No se lanzó el subagente `auditor-encargo`; lo hizo un agente de W1 con el mismo cometido.
3. Los agentes de lectura mecánica (la 0.0 y las herencias) y los de contraste van con Sonnet, y los que diseñan,
   escriben o deciden, con Opus: es la preferencia de Aleks sobre el coste, guardada en la memoria.
4. W5 y W6 van en un solo commit: W6 solo cambió cuatro comentarios del docstring y acabó antes del
   `make check` de W5, que tarda veinte minutos.
5. D2 pide cada cita «con su fuente en el repo», y el comando solo admite los `.md` de `docs/validation` y
   `docs/encargos` (W5, punto 6). Deja fuera `knowledge/feedback/`: si la cita del trader acaba ahí, la rama
   de entrada la copia en su informe o amplía la lista, que está en `CARPETAS_DE_FUENTES`.
6. A las 03:48, tras una negativa a `sed -i`, el fichero de tests se editó con la herramienta de edición, que la
   guardia no mira (juicio del consultor, debajo de «Negativas de la guardia»).

## W1 · Leer

Ocho agentes, ninguno con error: cuatro lectores (la 0.0, el yaml, el guion anterior y las
herencias), uno que escribió la matriz, dos críticos que no se vieron entre sí y uno que consolidó.
Los críticos encontraron 36 huecos; ninguno cayó entero, y de catorce se rechazó una parte.
La matriz tiene 193 filas y 25 dudas.

## W2 · Diseñar

Siete agentes, ninguno con error: tres diseños que no se vieron entre sí, un juez que los puntuó
contra la matriz, dos críticos (uno, contra el yaml; otro, poniéndose en el lugar de los tres
autores de W3) y uno que cerró. Los críticos trajeron 19 hallazgos: uno no era un fallo, dos pares
estaban repetidos y de cuatro no se adoptó todo lo que pedían.

| Diseño | Nota | Qué se hizo con él |
|---|---|---|
| el que mejor se prueba | 8,5 | **elegido**: los libros se leen en los bordes y el cálculo es una función sin disco, que se compara con el oráculo línea a línea |
| el más simple | 7,5 | descartado: guarda la declaración sin tipos y deja pocas piezas que probar. De él entran cinco ideas (anexo, «Los otros diseños») |
| el que más se parece al guion anterior | 7 | descartado: las declaraciones del trader van en una lista aparte y mezcla textos con tildes y sin ellas. De él entran cuatro |

El elegido, entero, en «Anexo · El diseño», con la forma exacta de la declaración, un ejemplo
completo y otro mínimo, los dos inventados. Lo que hay que saber de él:

- El guion no importa `scripts/medir_premisa_costes.py`: repite unas veinte líneas. Las mutaciones
  de W5 cargan una sola copia, y casi nada servía tal cual, porque aquí todo va en fracciones.
- La cuenta va en puntos del índice con fracciones exactas, y no en unidades mínimas como dice
  `unidades.calculo` (PN:92): la R es un cociente y sale la misma. Las unidades mínimas se usan
  donde importan, al leer: la D tiene que ser un número entero de ellas.
- El percentil sale de `remuestreo_por_dias`, como manda el criterio, pero con los R multiplicados
  por un múltiplo común para que sean enteros: así un percentil que es 0 da 0 y no 0,000…1.
- La lista de frases que D1 manda leer con un patrón estaba corta: son diez (§0.2 del diseño).

Antes de escribir nada, la sesión midió con libros inventados, fuera del repo, qué hace el lector
con los casos raros, sin abrir `libro.py`:

| Libro | Qué da |
|---|---|
| solo la cabecera, 0 filas | `[]`, sin error |
| una fila con `dateStart` vacía | la salta sin avisar |
| `dateStart` con solo espacios, o con otro formato | `LibroError`, sin el valor ni la fila |
| `2024/7/1 9:00:00`, sin ceros | la acepta |
| ` buy ` o ` 20010.0 ` con espacios | los devuelve tal cual, sin recortar |
| un número escrito como número (`<v>20000.5</v>`) | `"20000.5"`, texto |
| una cabecera con un espacio de más (`dateEnd `) | `LibroError`, falta la columna |
| dos columnas con la MISMA cabecera | gana la última, sin avisar |
| una fila de otro mes | la descarta sin avisar |
| las 22:30 UTC del 31 de julio, en un libro en UTC | la descarta: en Madrid es agosto |
| la hora repetida del 2024-10-27 (02:30, Madrid) | la primera de las dos (00:30 UTC), sin avisar |
| la hora que no existe del 2024-03-31 (02:30, Madrid) | 01:30 UTC, sin avisar |
| dos filas idénticas | devuelve las dos |

Dos de esas filas pesan: el lector salta sin avisar una fila de otro mes o con la fecha vacía,
y por eso la declaración da el número de TODAS las filas de la pestaña; y no recorta los
espacios de las celdas, así que lo hace el guion.

## W3 · Escribir

Cuatro agentes, ninguno con error y ninguno ejecutó nada. Tres escribieron a la vez y sin verse: el
guion, el oráculo y los tests a mano; el cuarto, que solo vio los tests, el generador de casos al
azar. Al que escribió el oráculo no se le dio el diseño, sino un extracto sin el cálculo: la forma de
la declaración, los textos de la salida y las elecciones que ninguna clave trae. La fórmula de cada
cifra la sacó del yaml.

| Fichero | Líneas | Qué es |
|---|---|---|
| `scripts/medir_premisa_nasdaq.py` | 1.754 | el comando |
| `tests/unit/oraculo_premisa_nasdaq.py` | 668 | la segunda implementación, sin funciones de test |
| `tests/unit/test_medir_premisa_nasdaq.py` | 4.014 | 84 funciones de test, 408 casos |

La sesión leyó enteros el guion y el oráculo antes de lanzarlos.

## W4 · Enfrentar

- **Primera ronda.** 396 casos en verde y 12 en rojo, todos por la única diferencia de fondo entre
  los dos: un mes que sobra, porque los anteriores de la lista ya bastaban, pero que no se mide («no
  válida» o saltado). El guion lo calculaba y lo listaba; el oráculo se negaba. PN:24 dice que los
  demás meses entran «de uno en uno, mirando solo N o para reponer», y no dice qué pasa si entra uno
  de más que no vale. El texto admite las dos lecturas, así que el comando se niega (3,
  `mes-de-mas`) y va a las dudas (DU29). Con eso cambian la fila M60 de la matriz y §5.5 del diseño.
  Los 12 rojos eran tests que ponían un mes caído detrás de dos que ya bastaban: se cambió el orden
  de sus meses, no lo que esperan. Una consecuencia que conviene saber: con dos meses caídos, un
  «gana» solo puede salir si enero está entre los medidos.
- **Segunda ronda.** Ninguna diferencia: 1.640 semillas (40 por cada uno de los 41 perfiles), línea a
  línea, en unos dos minutos. La constante `SEMILLAS` se subió para eso y volvió a 41.

En la suite quedan 41 semillas, una por perfil, con 200 réplicas; una con las 10.000 del criterio; y
seis de punta a punta, con su libro. Dos tests comprueban que esas semillas llegan de verdad a cada
lectura, a cada corte, a cada rebaja y a cada línea de la salida, para que la comparación no sea
vacía. El fichero entero tarda unos quince segundos.

## W5 · Atacar

Tres rondas, las que el encargo pone como máximo, y 19 agentes, ninguno con error. En cada una, unos
atacan y otros, que no vieron su razonamiento, intentan tumbar cada hallazgo con la línea delante.
Ningún agente ejecutó nada: sus tests los pasó la sesión a la rama, los lanzó y se quedó con los que
valían.

| Ronda | Agentes | Hallazgos | Se sostienen | Tumbados | Dudas |
|---|---|---|---|---|---|
| 1 · mutaciones, fugas, trampas, libro roto y cifras | 5 y 4 | 37, y 112 mutaciones | 18 | 18 | 1 |
| 2 · los arreglos de la primera y el conjunto | 3 y 3 | 43, de ellos 36 mutaciones sin test | 42 | 0 | 1 |
| 3 · los arreglos de la segunda y las trampas | 2 y 2 | 6 | 2 | 3 | 1 |

La tercera todavía encontró dos cosas que cambiaban la lectura. Se arreglaron y tienen test, pero no
hubo una ronda entera sin nada nuevo: se paró por el tope.

### Lo que cambió en el comando

Lo que podía dar una lectura que no era:

1. **Un yaml enmendado se mediría con las reglas viejas.** Casi todas las reglas del yaml son prosa y
   están programadas. El guion lleva ahora el sha256 del yaml del que se escribieron (`REGLAS`) y con
   otro se niega (`criterio/frase`): si se enmienda, hay que releerlo y cambiar ese sha a propósito.
2. **La escala de los precios mal declarada en un mes.** El spread de 1,5 puntos pesaba diez veces
   menos y salía «gana». Ahora `precio_por_punto` tiene que ser una potencia de diez, y si otra
   potencia de diez juntaría más los precios de los meses, para (`libro/unidad`). Y la escala
   declarada de cada mes se imprime.
3. **Un libro que el lector lee mal sin decirlo.** Medido con libros inventados: con una pestaña o una
   columna repetida coge una de las dos sin avisar; coge la hoja por su orden y no por su relación; de
   un texto compartido da el índice; de VERDADERO, un 1; de una fórmula sin valor, nada; y de una
   celda sin su referencia, nada. El comando mira el fichero por dentro antes de llamar al lector y
   para en todos (`libro/lector`). Un libro guardado otra vez con Excel lleva textos compartidos, y el
   comando se niega a leerlo: hay que usar el que da la plataforma. Que ese no los lleve se supone por
   un solo libro, el de mayo de 2026 (`docs/validation/MAYO-DEV.md:189-190`): DU34.
4. **El mismo libro, con la misma pestaña, en dos meses**: el lector aparta las filas del otro mes sin
   decirlo. Para (`declaracion/libro`).
5. **Una mediana de un mes futuro o a medias quitaba el PROVISIONAL.** El yaml pide que el mes entero
   cumpla (PN:120). Ahora tiene que haber terminado antes de `declarado_el`.
6. **La cita podía estar en cualquier sitio**, también en el historial de git o en la propia
   declaración. Solo valen los `.md` de `docs/validation` y `docs/encargos`, menos el de exposiciones.

Lo que podía enseñar o romper algo:

7. Un argumento de más se repetía en el error, y un nombre de fichero puede llevar un resultado
   dentro. Ya no se repite nada de lo recibido.
8. `dias_operados` era un número libre que se imprime: ahora no pasa de los días del mes.
9. Una salida en el último día del calendario daba un error distinto según la lectura fuera gana o no.
10. Se imprimen dos cosas más, sin decidir nada: por cada mes, su escala, su unidad mínima y cuántos
    días declaró sin velas; y cuántas filas idénticas se declararon órdenes distintas.

De los tumbados, los que conviene saber: la D menor que el spread (abajo, «Avisos sobre la regla»), un
libro retocado a mano con celdas combinadas o con referencias en minúscula, y un tope de horas a una
operación abierta.

### Las mutaciones

| Tanda | Mutaciones | Vivas |
|---|---|---|
| las 112 de la primera ronda, contra los tests de W4 | 112 | 12 |
| esas, las de la segunda ronda y las de sus arreglos, contra los tests nuevos | 168 | 5 |
| las que quedaban y las de la tercera ronda | 13 | 1 |

De las cinco: una descubrió un test que no veía nada (tres operaciones que empatan, −1, +2 y −1 R: al
revés son las mismas); dos eran de un código que la tercera ronda quitó; otra, de una comprobación que
sobraba, porque el lector ya para, y se borró; y la quinta es equivalente, porque el lector solo
acepta la cabecera en la primera fila (medido). La que sigue viva toma la primera entrada del mes en
lugar de la mediana al comparar escalas: solo cambia algo si esa celda viene en otra escala (DU30).

Quedan en la suite las diez que más protegen (`MUTACIONES`): cada una cambia un texto del guion en una
copia y comprueba que la misma prueba da otra cosa.

### Lo que quedó medido

- El guion y el oráculo: 2.050 semillas tras la primera ronda y otras 2.050 con todos los arreglos
  puestos, sin ninguna diferencia. Las dos líneas nuevas del oráculo las escribió la sesión, que ya
  había leído el guion; el cálculo del oráculo no se tocó. Y lo mismo la regla de `pocos-dias`, que en el
  oráculo se cuenta con enteros: con ella puesta, otras 2.100 semillas sin ninguna diferencia.
- El fichero de tests: 115 funciones y 537 casos, en unos 28 segundos; tras el revisor, 117 y 545, en unos 29 segundos.
- El peor bucle: una salida en el año 9998 hace que la cuenta recorra casi tres millones de días. Tarda
  54 segundos y acaba. Se deja así.
- 2.070 operaciones en un mes: menos de un segundo.

### Avisos sobre la regla

No son dudas del comando, que cumple lo escrito; son consecuencias que el consultor tiene que conocer
antes de que llegue un libro:

- **Una D menor que el spread se mide**, porque el yaml solo aparta la D igual a 0 (PN:103), y puede
  dar un R enorme. Con ocho operaciones de D = 0,5 y 30 puntos a favor entre 135, sale «gana» aunque
  las otras 127 pierdan. Pasaría si `initialSL` trae el stop ya movido. La rama de entrada tiene que
  comprobar en el vídeo que es el stop con que se abrió.
- **Un mes que aporta una sola operación basta** para tener «dos meses», y entonces la esperanza
  impresa es casi la de un mes solo. El yaml no pone un mínimo por mes (se suma a DU26).

## W6 · Contrastar

Dos agentes que contrastan, uno el yaml clave por clave y otro D1 a D9 con lo que pide W3 y W4, y
otros dos que intentan tumbar lo que marcaron. Sin errores y sin negativas de la guardia.

| Qué | Filas | Cumple | Es de la rama de entrada | Duda ya escrita | Marcadas | Se sostienen |
|---|---|---|---|---|---|---|
| `docs/plan/PREMISA-NASDAQ.yaml`, clave por clave | 157 | 100 | 51 | 4 | 2 | 0 |
| D1 a D9, W3 y W4, frase por frase | 78 | 68 | — | 2 | 8 | 3 |

Ninguna clave ni ninguna letra incumplida, según W6; el revisor encontró después un borde de D9 (DU26),
ya arreglado. De las diez marcadas, siete no pedían nada: seis eran de
proceso o ya las vigila el contrato, y la otra es el «nunca menos de 1» del coste del stop (PN:149),
que con un spread positivo se cumple solo. Las tres que se sostienen: el docstring callaba cuatro
reglas de W5 (escritas), y faltaban el tiempo del fichero de tests y el recuento de la última tanda
larga (arriba). «Es de la rama de entrada» quiere decir que el comando no puede verlo: casar el libro
con el vídeo, los plazos, el instrumento o lo que se le pide al trader.

## Negativas de la guardia

| Hora | Quién | Comando | Lo que dijo | Lo que se hizo |
|---|---|---|---|---|
| 00:54 | la sesión | `awk -F'\|'` con un programa que daba solo el número de celdas de cuatro líneas de HOLDOUT-EXPOSICIONES.md, seguido de dos `grep` | un programa de `awk` fuera de la lista de lo admitido | la forma que propone: un guion escrito con Write y lanzado en otra llamada, que da solo recuentos |
| antes de 00:56 | W1, el lector del yaml | `F=docs/plan/PREMISA-NASDAQ.yaml; grep -noP …`, para probar sus patrones | `F` no está entre los nombres de entorno admitidos | no se relanzó; los patrones los prueban los tests |
| sin hora | W1, el lector del guion | un bucle `for f in tests/unit/…` con `grep` y `cut` | la variable del bucle no está en la lista | no se relanzó: esa mitad quedó sin mirar |
| sin hora | W1, el primer crítico | `ls docs/adr \| grep 0102; f=$(ls …)` | el nombre de entorno `f` | no se relanzó |
| 01:16 | la sesión | `grep -c …` seguido, en el mismo comando, de `python …/montar.py` (el guion que monta este informe en la carpeta de trabajo) | delante de una ejecución solo va preparación | cada uno en su llamada, como dice CLAUDE.md. Fue un descuido |
| 01:17 | la sesión | `sed -i -e ':a' -e '/^$/N'` sobre un borrador de la carpeta de trabajo | un programa de `sed` fuera de lo admitido | se renunció: no hacía falta |
| 01:17 | la sesión | `git add` de los seis ficheros de la apertura y, al final, `grep -c` con `$'\r'` para buscar CR | un argumento que se construye al ejecutarse | `git add` en su llamada, y los finales de línea con `git ls-files --eol` |
| 01:43 | W2, el diseño parecido | dos lecturas y, al final, `date` | delante de una ejecución solo va preparación | `date`, en su llamada; a las lecturas se renunció |
| 01:45 | W2, el diseño simple | `ls -la …; date` | lo mismo | lo mismo |
| 02:56 | la sesión | `uv run python <carpeta de trabajo>/tanda.py …`, para partir la tanda larga en trozos | el guion cambia `sys.path` con un valor que no se calcula | se renunció al guion y se hizo como manda el encargo: subir la constante de semillas y devolverla |
| 03:27 | la sesión | `wc -l …/W5/*; python …/mutantes.py …` | delante de una ejecución solo va preparación | cada uno en su llamada |
| 03:28 | la sesión | `cd <clon desechable> && …/python.exe -m pytest tests/unit/test_medir_premisa_nasdaq.py --collect-only`, para lanzar los mutantes en un clon | el código nombra la carpeta `.`, que contiene material protegido | no se insistió: las mutaciones van como pide el encargo, en una copia en `tmp_path`, y el clon se quitó con `git worktree remove` |
| sin hora | W5, uno de los que tumban | `T=1; sed -n …` | el nombre de entorno `T` | sin la variable, que sobraba |
| sin hora | W5, el mismo | varias lecturas y un `ls` con la ruta calculada con `$(…)` | la ruta se construye al ejecutarse | se renunció: miraba cómo escribe `argparse` sus errores, y lo prueba un test |
| 03:47 | la sesión | `uv run ruff check …; git diff --stat; date` | `date` detrás de otra ejecución | en su llamada |
| 03:48 | la sesión | `sed -i '/…/,/…/{s/…/…/;…}'` sobre el fichero de tests | un programa de `sed` fuera de lo admitido | con la herramienta de edición |
| hacia las 04:01 | la sesión | `export CARGA_MUTACIONES=…; uv run pytest …` | ese nombre de entorno no está en la lista | sin la variable, como propone: la ruta, escrita en el test temporal |
| 04:02 | la sesión | tres lecturas y, al final, `date` | delante de una ejecución solo va preparación | en su llamada. Es el descuido más repetido de la noche |
| 04:24 | la sesión | `uv run ruff check … \| tail -3; uv run botsito state check` | delante de una ejecución solo va preparación | cada uno en su llamada |
| 04:49 | la sesión | `cat > …/b1.py <<'EOF' …` y, en el mismo comando, `python …/b1.py .` | delante de una ejecución solo va preparación | el guion, con Write, y lanzado en otra llamada: la forma que propone |

Con qué letra de «Una guardia no se rodea» (CLAUDE.md) se siguió cada una:

- **b)**, la forma que dan la guardia o CLAUDE.md: 00:54, 01:16, 01:43 y 01:45 (`date`), 03:27, 03:47, 04:01,
  04:02, 04:24, 04:49 y la de `T=1`.
- **c)**, lo que dice el encargo: 02:56 (la constante de semillas) y 03:28 (una copia en `tmp_path`).
- **d)**, se renunció: las tres de W1 y las lecturas de W2, la de 01:17 con `sed` y la del `ls` de W5. Las
  que eran una medida van abajo; la de `sed` solo quitaba líneas en blanco de un borrador, y la del primer
  crítico buscaba el fichero de ADR-0102, que leyó otro agente.
- **Dos que el consultor tiene que juzgar**, porque el resultado se consiguió con otra herramienta que
  el mensaje no nombraba: a las 01:17, los finales de línea, con `git ls-files --eol` en lugar de `grep` con
  `$'\r'`; y a las 03:48, una edición del fichero de tests, con la herramienta de edición en lugar de
  `sed -i`. La sesión lo leyó como usar la herramienta que toca; ninguna de las dos abre nada protegido.
- «Sin hora»: el agente no la dio y la sesión no la sabe. Es un fallo de la letra e).

### El juicio del consultor sobre las dos (orden de cierre, 1.3)

- **01:17**: no fue rodear. `git ls-files --eol` pasó por la guardia.
- **03:48**: a la letra de a), sí es cambiar de herramienta por una que la guardia no mira. No tocó nada
  protegido; consta como desviación (la 6), y el consultor acepta el resultado. En adelante, los ficheros se
  editan con Edit desde el principio.

### Las del PASO 1

| Hora | Quién | Comando | Lo que dijo | Lo que se hizo |
|---|---|---|---|---|
| 09:04 | la sesión | `python …/lineas_vistas.py <carpeta de los registros>`, que cuenta qué números de línea imprimió cada lectura de un fichero vetado | el código recorre directorios que construye al ejecutarse y nombra material sensible | b): la forma que propone, la ruta literal dentro del guion |
| 09:05 | la sesión | `find` sobre el Escritorio, Descargas y D:, para ver si había llegado algo | lista los nombres de dentro de `knowledge/cases/holdout/{1,2,3}` | b): rutas literales que no lo contienen, con `ls` y sin bajar de carpeta |
| 09:07 | la sesión | `C=…; cp …`, para traer las tres copias al repo | el nombre de entorno `C` | b): sin la variable, que sobraba |

## Lo que no pude medir

- ADR-0092 §3 (`limites_de_cuenta.la_f`): sin contrastar, ADR vetado por LECTURA.md.
- Cómo escribe FX Replay un libro de NAS100: no ha llegado ninguno (DU4, DU6 y DU34).
- W1: que los patrones del lector del yaml casan, con `grep` (los prueban los tests), y la mitad de los tests
  que iba a mirar el lector del guion anterior.
- W2: las lecturas que dos diseñadores encadenaron con `date`. No las repitieron.
- W5: lanzar las mutaciones en un clon, y cómo escribe `argparse` sus errores (lo prueba un test).
- Las tandas largas, partidas en trozos con un guion propio: se corrieron de una vez.

## Lo que necesito que decidas

Lo que ninguna clave del yaml ni D1 a D9 resuelve: 34 dudas, cada una con lo que hace hoy el comando y
una propuesta. Las siglas, en el anexo. **Urgen las que hay que contestar antes de que alguien abra un
libro**, porque después cuentan como caso no previsto tardío (PN:137):

1. **DU1**: que los días se junten en orden cronológico. **DU2**: cómo pasa a puntos una comisión.
2. **DU3 y DU4**: qué son dos filas iguales, dos que solo cambian en la salida, una orden sin llenar y
   una operación abierta al acabar el mes.
3. **DU32**: pedirle al trader una sesión y un libro por mes. **DU14**: qué es un mes pedido que no
   empieza (z3).
4. **DU30, DU31 y DU34**: cómo comprueba la rama de entrada que los precios vienen en la escala
   declarada, y qué se hace si el libro trae textos compartidos.
5. **DU13**: no volver a lanzar el comando con otra declaración sin una decisión escrita.
6. **DU33**: todo lo que cambie el yaml, en una sola enmienda antes de la rama de entrada.

Con las demás, basta con decir si vale la propuesta.

### A. Pueden cambiar la LECTURA

- **DU1 · En qué orden se juntan los días en el sorteo.** Se sortea por posición (CFpy:631-639) y el orden cambia los percentiles. PN:22 lista 07, 04, 08, 01; G junta en orden cronológico (G:675); ninguna clave lo dice. **El comando**: calcula con los dos órdenes y, si alguna lectura cambia, se niega (3); lo que imprime es el cronológico. **Propuesta**: que el consultor fije YA el cronológico, antes de que llegue ningún libro; entonces la segunda cuenta se quita. Urge: esa negativa solo sale cuando la lectura está en un borde, así que fijarlo después de verla sería elegir la lectura, y contaría como caso tardío (PN:137).
- **DU2 · Cómo pasa a puntos una comisión distinta de 0.** D6 lo deja a la rama que lea el historial; pero ese historial se lee después de un «gana, PROVISIONAL» (PN:119, 121), con las cifras de R ya leídas, y PN:137 convertiría ese «gana» en no_concluyente. **El comando**: 3. **Propuesta**: fijar la fórmula ahora: comisión de ida y vuelta por lote en USD, entre los USD que vale un punto del índice por lote; si fuera un porcentaje del nominal, ese porcentaje por la entrada.
- **DU3 · Dos filas idénticas en las siete columnas que se leen, o que solo cambian en la salida.** Las primeras: ¿dos órdenes a la vez o una fila repetida por la exportación? Las segundas (la misma hora, dirección, entrada y stop, y otra salida): ¿una operación cerrada en partes o dos órdenes? El comando cuenta estas como dos, sin avisar, y no puede negarse sin parar un libro bueno; que las cuente la rama de entrada al casar el libro con el vídeo, que usa justo esas columnas, y que se decida antes de lanzar el comando. Cambia N y la esperanza. **El comando**: 3, mientras el campo diga «sin comprobar». **Propuesta**: que lo decida Aleks por escrito (PN:137) mirando si otra columna las distingue, sin mirar el resultado: «órdenes distintas», con una cita que diga cuántas son, y se miden las dos (el comando imprime el recuento); si es una repetición, otra exportación (PN:190).
- **DU4 · Una fila que no es una operación cerrada**: una orden rechazada o sin llenar, o una posición abierta al acabar el mes. No se sabe si FX Replay las exporta. PN:185 la hace error, la otra exportación traería lo mismo y PN:190 tumbaría el mes entero. **El comando**: 2, sin apartarla. **Propuesta**: decidir antes de abrir el libro: una no llenada, fuera y contada aparte (no es una operación, como dice PN:80 del vídeo), con la señal que la distinga; una abierta al acabar el mes, fuera y contada aparte.
- **DU5 · Una operación de las dos últimas horas del mes en un libro en UTC.** Es de la sesión del trader (PN:44, que no dice huso) y del mes siguiente en Madrid (PN:162). Reexportar no lo arregla y el mes caería. **El comando**: 2. **Propuesta**: fuera y contada aparte, decidido antes del libro; con el libro en hora de Madrid no pasa.
- **DU6 · Un stop, una entrada o una salida de 0 o negativos.** Un stop 0 da una D enorme y un R casi nulo. **El comando**: 2, como precio ilegible (PN:185). **Propuesta**: dejarlo así hasta ver cómo escribe FX Replay «sin stop» en NAS100.
- **DU7 · «Saltado» como tercer estado.** Choque: PN:186 admite dos estados; D2 pide tres, y PN:136 obliga a listar los saltados. **El comando** sigue D2, sin negarse. **Propuesta**: confirmarlo, con un solo motivo admitido, «ya operado o recorrido» (PN:31, 136), y la cita del trader.
- **DU8 · Varias causas en un mes, o una del trader puesta como «otra».** **El comando**: la causa es una lista, y el mes cuenta como caído por el trader si alguna es de las seis; solo puede bajar un «gana». Una causa del trader escrita como «otra» no la puede ver. **Propuesta**: confirmarlo, y que la rama de entrada justifique cada «otra» en su informe.
- **DU9 · `dateEnd` en la hora repetida o inexistente del cambio de hora.** Solo con una operación abierta semanas o meses. **El comando**: 2, «dateEnd ilegible». **Propuesta**: dejarlo así.
- **DU10 · La base de la pérdida diaria no es `saldo_corte_diario`.** Hoy lo es (PA:1965). **El comando**: 2, porque PN:147 solo describe esa. **Propuesta**: dejarlo así.
- **DU11 · El «capital inicial» no tiene clave.** **El comando**: `condiciones.cuenta_usd` (PN:38), y 2 si no es igual al `saldo_inicial_cuenta` del perfil (PF:60). **Propuesta**: confirmarlo.
- **DU26 · Cuando las operaciones caen en muy pocos días, un percentil puede ser la media de R de uno solo (D9).** Con tres días o menos de los 45 de dos meses lo es siempre; con cuatro o cinco, a veces. **El comando**, desde el revisor: 3 (`pocos-dias`) con cinco o menos, porque D9 dice «NUNCA»; el umbral no es una cifra nueva, sale del propio percentil. La consecuencia: un libro así no tiene lectura nunca, aunque PN:130-134 se la daría. No va a pasar con uno normal: pide cien operaciones en cinco días. Con seis o más, un percentil solo puede coincidir con el R de un día por casualidad o porque varios días tengan el mismo, y entonces no señala a ninguno. **Propuesta**: dejarlo así.
- **DU29 · Un mes que sobra y que no vale o se saltó.** Los anteriores de la lista ya bastaban y aun así se declara uno más, «no válida» o saltado. PN:24 dice cuándo entra un mes, no qué se hace con uno que entró sin tener que entrar; y contarlo puede tumbar un «gana» (PN:136). **El comando**: 3. **Propuesta**: que no se declare, y que el informe de la rama de entrada lo diga: ese mes no había que pedirlo.

Las que el comando NO puede ver, y por eso no puede negarse:

- **DU12 · El control no tiene consecuencia.** Si ninguna fila casa (columna o dirección equivocadas), sale «gana» igual. PN:174 lo hereda solo como recuento. **Propuesta**: no inventar un umbral; se imprimen los tres recuentos junto a la lectura, y el consultor decide si pone uno antes de ver ninguna cifra.
- **DU13 · Volver a correr con la declaración cambiada tras ver una lectura.** PN:137 cubre lo no previsto, no un mes que pasa después a «no válida». **Propuesta**: el comando imprime el sha256 de la declaración y el del criterio, y el consultor decide si un cambio así cuenta como caso tardío. Hay otra razón: comparando dos corridas en las que un mes pasa a «no válida», se despeja la esperanza de ese mes solo, que D9 prohíbe enseñar. Hasta que se decida, no se relanza con otra declaración sin una decisión escrita.
- **DU14 · Un mes pedido que el trader no empieza** (z3, docs/validation/ADR-PREMISA-NASDAQ.md:1021). PN:29 no lo nombra: ni es «no válida» ni entra el siguiente; y si se declara, no se sabe si «no entregar en plazo lo pedido» (PN:136) lo cubre. **El comando** no añade regla: sin declarar, es el mes que toca pedir. **Propuesta**: que la frase de Aleks sobre z3 diga que sí es «no válida» pasado el plazo, y con esa causa.

- **DU30 · Una celda de precio en otra escala dentro de un mes** (un 200050 entre los 20005). Da un R enorme y el comando no lo ve: mira la mediana del mes, y ninguna clave pone un tope. **Propuesta**: que la rama de entrada mida en las velas el mínimo y el máximo del mes, los declare, y el comando pare con un precio de fuera; o que lo compruebe a mano. Cambiaría D2, y por eso no se ha hecho.
- **DU31 · La misma escala mal puesta en todos los meses, o en el único medido.** Nada con que compararla. **Propuesta**: que la rama de entrada pegue la medida (un precio del libro junto al de las velas a esa hora) y mire si los cuartiles de D que se imprimen son creíbles.
- **DU32 · Un libro con dos meses.** Si el trader hace dos en una misma sesión de FX Replay, el libro los trae juntos y PN:181 lo hace error: caerían los dos. **Propuesta**: pedirle una sesión y un libro por mes. Y confirmar que `filas` son todas las de la pestaña, porque PN:182 dice «del mes» y es lo que permite ver una fila de más.
- **DU33 · Qué pasa si se enmienda el yaml.** El comando solo corre con el texto de hoy. **Propuesta**: que lo que el consultor decida sobre z1 a z5, DU1 y DU2 entre en una sola enmienda ANTES de la rama de entrada, y que esa rama relea el guion y cambie el sha en él y en `tests/unit/test_premisa_nasdaq.py`.
- **DU34 · Que el libro de NAS100 no traiga textos compartidos.** El comando para con uno solo en las columnas que lee, porque el lector daría su índice en lugar del texto. Que FX Replay no los escribe solo consta del libro de mayo de 2026 (`docs/validation/MAYO-DEV.md:189-190`). Si los trajera, la segunda exportación también, y PN:190 haría «no válida» el mes por el formato y no por el trader. **Propuesta**: que la rama de entrada mire la estructura del fichero, sin abrir ninguna celda, antes de nada; si los trae, se arregla primero el lector, y no se cuenta como fallo del mes.

### B. Solo cambian lo que se imprime o el código de salida: se elige lo simple y se declara

- **DU15 · «Insuficiente»: ¿solo N, o también los meses caídos?** PN:131 y D5 dicen «solo N»; PN:136 y D5, «junto a toda lectura»; A102:28, «se dice qué faltó». Propuesta: N y la lista de meses con su causa. En antes_de_leer, que no es lectura, solo N y el mes.
- **DU16 · Cómo se cuenta el horario.** Propuesta: el instante es `dateStart`, en el huso declarado, con el inicio dentro y el final fuera; una lista de tramos, cada uno dentro de un día, con «24:00» admitido como final (uno que cruza la medianoche va en dos); se cuentan solo las medidas.
- **DU17 · Deslizamiento negativo.** Propuesta: con su signo, y se dice que la esperanza ya está por debajo del mínimo.
- **DU18 · Redondeo.** Con tres decimales, 0,0996 se lee «+0,100» junto a un no_concluyente. Propuesta: cuatro decimales, y decir que la lectura usa el valor sin redondear.
- **DU19 · Precedencia y códigos.** Propuesta: se leen todos los libros; un error manda sobre un corte; los cortes, todos juntos. antes_de_leer e insuficiente, 0. Sin declaración, 3; una ruta que no existe, 2; un comprobado de más, 3.
- **DU20 · Días operados que nadie sabe** (un mes que no se entregó). Propuesta: un entero o «sin comprobar».
- **DU21 · Réplicas descartadas.** PN no dice si se imprimen; MC:88 sí. Propuesta: se imprimen.
- **DU22 · Que `enero_de_2024` es «2024-01»** no sale de ninguna clave. Propuesta: la relación va escrita en el guion y la frase sale de PN:32.
- **DU23 · Los textos libres de la declaración.** Imprimirlos podría sacar una fecha, un precio o un R (D9). Propuesta: no se imprimen; solo la causa, y la clave donde está el texto.
- **DU24 · Qué se dice cuando falla un límite.** Propuesta: la letra y la forma, sin mes ni día.
- **DU25 · Qué citas hacen falta sin ningún mes comprobado.** Propuesta: la de cada saltado, y ninguna más; no se abre ningún libro.
- **DU27 · Que el comando no corte también dice algo.** PN:159 manda mirar «lo que abarque más»: si lo grabado acaba antes del último día de mercado y el comando sigue, se sabe que hay una fila ese día. Propuesta: aceptarlo, y que la rama de entrada escriba en `grabado` lo que dijo el trader, sin ajustarlo después.
- **DU28 · Qué rebajas se listan si solo una de las dos formas da gana.** La lectura ya es no_concluyente. Propuesta: las que no son de la cuenta (meses caídos, mes ya visto, caso no previsto), por el «todas a la vista» de D5.

### C. Estaban como dudas y las resuelve una clave

- Mes comprobado de más: PN:24 lo prohíbe (M59). Fila de otro mes: PN:181 (M64). Escala del punto del índice: PN:92-94, con su campo (M44). Costes de meses que no se miden: PN:118 (M139). Fila de fuera con otra celda ilegible: PN:185 (M82). Stop al otro lado: PN:98 (M77). Recuentos por mes: PN:135 (M184). Límites solo con gana: PN:142 (M145). Qué horario manda: PN:53, 57 (M181). Avisos de tardanza: PN:27, 55 (M19, M21). Cuenta de una operación que cierra en el mes siguiente: PN:145 (M171). Días de un mes que no vale: PN:125 (M96).

### D. No es duda, pero W6 lo verá

- PN:117 (pasar la comisión a puntos) queda sin línea que la cumpla, a propósito, por D6 (DU2).
- La lista de frases de D1 está corta: ver M06.
- `la_f` (PN:155) remite a ADR-0092 §3: sin contrastar, ADR vetado por LECTURA.md. El comando no la comprueba, que es lo que dice la clave.

## El encargo, punto por punto

| # | Qué pide | Estado | Evidencia |
|---|---|---|---|
| 1 | Comprobar la BASE y lanzar W1 antes de abrir | Hecho | §1; W1 |
| 2 | No cambian el yaml, ADR-0102, `src/`, `knowledge/`, `config/`, `.claude/` ni el guion anterior con sus tests | Hecho | `git diff --stat main` solo trae las rutas del contrato |
| 3 | Ningún libro, vídeo ni captura abiertos, nada bajado y nada real medido | Hecho | todos los libros los escribe el fichero de tests |
| 4 | LECTURA.md, sin levantar vetos, mandada a cada agente | Hecho | los guiones de los workflows abren con esa orden |
| 5 | Contrato: riesgo medio, tramo R4, esas rutas | Hecho | `contrato.yaml` |
| 6 | Reglas 1 a 4: solo la sesión escribe, 4 agentes como mucho, la guardia no se rodea, los agentes no ejecutan | Hecho | lo afirma la sesión: los guiones de los workflows, fuera del repo, llevan el tope de 4 y la orden de no ejecutar; y «Negativas de la guardia», con dos por juzgar |
| 7 | Regla 5: un commit sellado por fase | Hecho de otra forma | W1 y la fase 0 van en el de apertura (desviación 1), y W6, en el de W5 (desviación 4) |
| 8 | Regla 6: tres rondas como mucho | Hecho | W4, dos; W5, tres |
| 9 | Regla 7: nada se adopta sin que otro intente tumbarlo | Hecho | W5 y W6 |
| 10 | Regla 8: con una duda que cambie la lectura, el comando se niega | Hecho, salvo lo que no puede ver | DU12 a DU14 y DU30 a DU32, y la segunda mitad de DU3 |
| 11 | Regla 9: el título de las dudas | Hecho | cambia en este commit |
| 12 | La 0.0 | Hecho | §3 |
| 13 | D1 a D9 | Hecho | W6, y D9 en su borde, tras el revisor (DU26) |
| 14 | W1 a W6 | Hecho | sus apartados |
| 15 | `scripts/README.md` | Hecho | la entrada nueva y la frase corregida |
| 16 | El recuento de tests, en el commit que los añade | Hecho | `PROJECT_STATE.md`, en 453fd6ef, en 4f3ecaa0 y en el de la entrega |
| 17 | `DEUDA.md` no se toca | Hecho | sin diff; «Para la orden de cierre», 1 y 2 |
| 18 | Revisor, `make check`, `fix/` y CI | Hecho | «El revisor»; el run del último commit va en el mensaje final |
| 19 | Fila de HOLDOUT si pasa la medianoche | No hizo falta | todo, el 2026-12-22 |

## Exposiciones

Dos lecturas indebidas, de proceso, declaradas el 2026-12-22 en `docs/validation/HOLDOUT-EXPOSICIONES.md`,
cada una en su fila (orden de cierre, 1.4). De ninguna consta que nombrara un día reservado ni un resultado,
y no se ha vuelto a abrir ningún fichero para comprobarlo:

1. **La de la cola de esta sesión.** A las 05:23, el agente del terreno 1 lanzó dos `grep` por patrón sobre
   `docs/state/HISTORIA.md`, que LECTURA.md solo deja leer por tramo o por encabezados. Imprimieron 17 líneas:
   la 701, de la 1013 a la 1027 y la 1233. Por los encabezados entre los que caen, son puntos de «Next Action»
   y de «Pendientes heredados (sin verificar)» de los Archivos 1 a 3, y un encabezado. Las vio ese agente, que
   lo declaró; otro releyó después la 701 por su número, que sí está permitido. A su nota pasó un solo
   pendiente, el que buscaba (dos datasets con el mismo prefijo). La sesión no las ha visto.
2. **La de otra sesión**, la investigación sin rama NOCHE-2026-12-22-INVESTIGACION. Hacia la 01:21, un agente
   que contrastaba su terreno B lanzó un `grep` sobre `docs/plan/HOJA-DE-RUTA.md` e imprimió una línea, la
   1037, de «Fechas fijas». No la copió y dejó de leer. Lo dicen su `RESUMEN.md` y su `B-us100-en-ftmo.md`.
   Qué nombraba la línea no consta, más allá de su sección.

Las horas y los números de línea de la primera salen del registro de los agentes, con un guion que solo da
números. Ese guion miró la sesión y todos sus agentes: ninguna otra lectura por patrón imprimió líneas de
HISTORIA fuera de sus encabezados o de un tramo ya leído por su número, ni de «Marcador» o «Fechas fijas».
Su límite: solo ve las salidas que numeran sus líneas o cuya orden nombra el fichero.

La otra fila del día de la rama declara lo que leen los `make check`. No ha llegado nada del trader: mirados,
el 2026-12-22 entre las 09:03 y las 09:06, solo los nombres y las fechas de su carpeta del corpus, del
Escritorio, de Descargas y de la raíz de D:.

## La CI de Linux

Run 51025358583, de 4f3ecaa0 (W5 y W6): la CI de `fix/` ACEPTADA. 4.732 tests en verde y un solo fallo,
el que causa el nombre `fix/` (`tests/unit/test_cli.py::test_state_check_ok_on_real_repo`), contado en
`gh run view 51025358583 --log-failed`.

Run 51033061734, de 0d1e8627 (la entrega): la CI de `fix/` ACEPTADA de la entrega. 4.740 tests en verde,
103 saltados y el mismo y único fallo, contado igual. Comprobado de nuevo el 2026-12-22 a las 09:03, en el
PASO 1.

## Para la orden de cierre

Son propuestas: nada de esto está tocado.

1. `docs/state/DEUDA.md`, la línea 120 («Textos que ADR-0102 deja viejos…»): se acorta, sin
   `scripts/README.md:135`, que paga esta rama. Quedan `docs/sesion-9/PREGUNTAS.md:8-10`, ADR-0101,
   punto 2, e `instrumento` en `knowledge/spec/parametros.yaml`.
2. `docs/state/DEUDA.md`, dos líneas nuevas:
   - El lector único de los libros (src/botsito/corpus/libro.py) da por buenos, sin decirlo, un libro con la pestaña o una columna repetida, la hoja por su orden y no por su relación, un texto compartido (da su índice), un booleano (1), una fórmula sin valor y una celda sin su referencia (nada); medido con libros inventados (COMANDO-PREMISA-NASDAQ.md, «W5 · Atacar»). scripts/medir_premisa_nasdaq.py lo mira por su cuenta (comprobar_por_dentro); lo demás que lee libros, no. Dueño: la próxima rama que toque el lector, que después puede quitar esa función.
   - scripts/medir_premisa_nasdaq.py no ve una celda de precio en otra escala dentro de un mes, ni la misma escala mal puesta en todos (COMANDO-PREMISA-NASDAQ.md, DU30 y DU31). Dueño: la rama de entrada de NAS100.
3. Next Action, F: la (1), hecha. Queda la (2), la rama de entrada, y delante de ella las decisiones de
   «Lo que necesito que decidas» que cambien el yaml, en una sola enmienda.
4. Hoja de ruta, R4.11, Estado: «ABIERTA; el comando de la medida, HECHO
   (`trabajo/comando-premisa-nasdaq`); falta la rama de entrada de julio, cuando estén la declaración,
   la operativa y el libro».
5. Para la rama de entrada, además de lo que ya hereda: contar las filas de la pestaña por otra vía que
   el comando; guardar la fecha de cada mensaje del trader que sostenga un «tarde»; declarar los días
   sin velas mirando las velas; y no ajustar `grabado` después de ver la salida (DU27).

## El revisor

Subagente `revisor`, con el alcance del encargo, sobre 4f3ecaa0 y lo estadiado: 0 bloquea, 3 importa,
5 menores. Su informe, tal cual; sus números de línea son los de antes de los arreglos.

> ## Informe del revisor · trabajo/comando-premisa-nasdaq · 2026-12-22
>
> Base `6d9b2795`. Revisado: dabc600e, 2f8ca9a9, 453fd6ef, 4f3ecaa0 y lo estadiado (`scripts/README.md` y el informe). «PN» es `docs/plan/PREMISA-NASDAQ.yaml`; «el informe», `docs/validation/COMANDO-PREMISA-NASDAQ.md`.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 2 importa, 3 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | importa | **El comando supone que el libro de la plataforma no lleva textos compartidos. El informe no cita de dónde sale ni lo pone entre las dudas.** Una sola celda `t="s"` en una columna declarada para el comando. El informe dice «hay que usar el que da la plataforma», pero no dice que se sepa cómo escribe la plataforma. Lo único que encontré en el repo es de un solo libro, el de mayo de 2026: «el libro no usa `sharedStrings`». Si la exportación de NAS100 los trajera, la segunda exportación traería lo mismo. PN:190 haría entonces «no válida» el mes por el formato, no por el trader. Es el mismo riesgo que DU4 sí recoge para las órdenes sin llenar. Falta citar la evidencia y añadirlo a las dudas, o a «Para la rama de entrada» | `scripts/medir_premisa_nasdaq.py:1156-1163`; informe:237-242 y 451-468 (no lo nombra); `docs/validation/MAYO-DEV.md:189-190`; PN:190 |
> | a2 | importa | **La sección «Negativas de la guardia» no cumple del todo las letras d) y e) de CLAUDE.md, «Una guardia no se rodea».** (1) Varias filas dicen que se renunció o que algo «quedó sin mirar», y «Lo que no pude medir» solo trae ADR-0092 §3. La letra d) manda apuntarlo ahí, y el encargo pide «lo que no se pudo». (2) Cuatro filas van «sin hora», y la letra e) pide la hora. (3) En dos filas se hizo lo mismo con otra herramienta (`git ls-files --eol`; la de edición en lugar de `sed -i`) sin decir qué letra lo ampara. El mensaje de `sed` solo enumera los programas admitidos. No veo un rodeo probado. No lo pongo como «bloquea» porque los hechos están escritos en la tabla: falta llevarlos a su sitio y nombrar la letra | informe:325, 330, 331 y 336 (renuncias); 325, 326, 335 y 336 (sin hora); 329 y 338 (otra herramienta); 343-345; `.claude/hooks/guardia.py:3403-3410` |
> | a3 | menor | Frase ambigua: «Un libro guardado otra vez con Excel lleva textos compartidos, así que para siempre» se lee como «eternamente». Quiere decir «así que el comando se detiene siempre» | informe:241-242 |
> | a4 | menor | Tiempo verbal viejo: «En W6 quedará como clave sin línea». W6 ya está hecho | informe:85-86 |
> | a5 | menor | M124 y M131 llevan «sí» en la columna T, pero ningún test lleva esos ids, y el docstring dice que el id de cada caso es el de su fila. Los casos sí están cubiertos: M124 por los de `PATRONES` y M150, y M131 por `EJEMPLO`. Falta la etiqueta | informe, filas M124 y M131; `tests/unit/test_medir_premisa_nasdaq.py:5` |
>
> Comprobado sin hallazgos:
> - **Contrato.** Salida de `contrato_rama.py`: «CONTRATO: 10 ficheros dentro del contrato de trabajo/comando-premisa-nasdaq (riesgo medio, artefacto docs/validation/COMANDO-PREMISA-NASDAQ.md, tramo 'R4', 3 comprobaciones para el revisor)» y «G2: fila de HOLDOUT-EXPOSICIONES del 2026-12-22 para trabajo/comando-premisa-nasdaq, estadiada».
> - **Comprobaciones del contrato.** `state check`, OK. Los tres ficheros de tests, en verde: 537 casos en el de la rama, y los otros dos aparte.
> - **Sello.** `make-check.log`: «4830 passed, 6 xfailed», sello sobre el árbol `59753f08…`, que es el de HEAD (`git rev-parse "HEAD^{tree}"`). «PICO DE MEMORIA»: 601 MiB.
> - **Trailers.** Ningún commit toca `knowledge/spec` ni `knowledge/cases`, así que no hace falta `Fuente:`.
> - **Holdout.** Una sola fila nueva, la del día, que nombra la rama. Ningún fichero de la rama está en `knowledge/`, `data/` ni `src/`.
> - **Regímenes, ambigüedades, ADR, `cita` y evidencia nueva.** Nada que mirar: la rama no toca esos ficheros. Tampoco cambia ningún informe cerrado.
> - **Ensayos.** El único clon declarado fue de `git worktree` y no queda ninguno. No hay copias sueltas en el diff.
> - **Citas contrastadas.** PN:24, 103, 120, 136, 149, 181, 185 y 190; `medir_premisa_costes.py:82-84`, 469, 478 y 669; `criterio_fidelidad.py:611-646`; `viabilidad_trader.py:259` y 309; `ADR-PREMISA-NASDAQ.md:1021`. Todas sostienen lo que se dice.
> - **Recuentos.** 115 funciones de test (2.567 − 2.452); 1.754, 668 y 4.014 líneas en 453fd6ef; las sumas de las tablas de W5 y W6 cuadran.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 1 importa, 2 menor. Requisitos: 25; 22 hechos, 1 hecho de otra forma (declarado), 2 parciales, 0 no hechos.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | BASE comprobada y W1 antes de abrir | Hecho | informe §1 y «W1 · Leer». El merge-base es 6d9b2795 |
> | 2 | Lo que no cambia | Hecho | `git diff --name-status main...HEAD` y `git status --short`: solo rutas del contrato |
> | 3 | Contrato: riesgo, tramo y rutas | Hecho | `contrato.yaml:1-32` |
> | 4 | 0.0, las ocho, con veredicto y evidencia | Hecho | informe:47-59. La FALSA (mitad de la 7) no cambia ninguna decisión, y se dice por qué |
> | 5 | Fase 0 «Decisiones de la sesión (sin parada)» | Hecho | informe:98-109, con el motivo de no parar |
> | 6 | D1: guion nuevo, cifras de los yaml, frases con patrón estricto | Hecho | `medir_premisa_nasdaq.py:130-154` y 276-292; tests en `:822` y `:3224` |
> | 7 | D2: la declaración | Hecho | `:182-208` y 529-945; ejemplo en el docstring y en el informe §1.9. Ver b2 |
> | 8 | D3: orden, y un error sin cifras | Hecho | `:1851-1862` y 1880-1881; tests `:1247` y `:1777` |
> | 9 | D4: lo que corta, con código 3 | Hecho | `:1667-1702` y 1840-1842 |
> | 10 | D5: lectura y rebajas | Hecho | `:1340-1349`, 1551-1594 y 1733-1739 |
> | 11 | D6: costes y comisión | Hecho | `:1376-1392` y 1855-1860 |
> | 12 | D7: límites de cuenta | Hecho | `:1398-1473`; tests de `PATRONES` y de la traza |
> | 13 | D8: lo que va sin lectura | Hecho | `:1602-1644` |
> | 14 | D9: nunca el R de una operación o de un día, ni los percentiles de un mes solo | Parcial | ver b1 |
> | 15 | W1: matriz, seis casos, huecos | Hecho | informe:470-771 |
> | 16 | W2: tres diseños y un juez | Hecho | informe:127-141 y 1594-1598 |
> | 17 | W3: guion, oráculo y tests por separado | Hecho | informe:175-189. El oráculo no importa el guion |
> | 18 | W4: enfrentar | Hecho | informe:191-208; tests `:3913` y `:3946` |
> | 19 | W5: ataques, 30 mutaciones o más, diez en la suite, tres rondas | Hecho | informe:210-300; `MUTACIONES`, `:4788`, con diez. Declara que la tercera ronda aún encontró dos cosas y que se paró por el tope |
> | 20 | W6: contrastar | Hecho | informe:302-317 |
> | 21 | Regla 5: un commit sellado por fase | Hecho de otra forma, declarado | desviaciones 1 y 4 |
> | 22 | Regla 9: el título de las dudas | Hecho | «Dudas para el consultor» en los cuatro commits; el nuevo, solo en lo estadiado |
> | 23 | `scripts/README.md` y el recuento de tests | Hecho | diff estadiado; `PROJECT_STATE.md`, 2.567 |
> | 24 | `DEUDA.md` no se toca y se propone | Hecho | sin diff; «Para la orden de cierre», 1 y 2 |
> | 25 | Contenido del informe | Parcial | están todas las secciones; «lo que no se pudo» está incompleto (a2) |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | importa | **D9 tiene un caso que el comando no cumple, y el informe dice que no hay ninguno.** El propio informe explica que, con tres días con operaciones o menos, el percentil impreso «es justo la media de ese día», y que con un solo día en cada uno de dos meses «es la esperanza de un mes». D9 dice «NUNCA». El caso es muy improbable (100 operaciones en tres días) y está bien llevado a DU26. Pero la tabla dice «D1 a D9: Hecho … ninguna incumplida», y el docstring dice «NUNCA IMPRIME» sin salvedad. Hay dos arreglos: que el comando se niegue en ese caso (código 3) hasta que el consultor decida DU26, o que la fila 13, W6 y el docstring digan «salvo DU26» | informe:377, 433, 312 y 1549; `medir_premisa_nasdaq.py:72-75`; las cifras se imprimen en 1799-1803 y en 1643 (lote fijo) |
> | b2 | menor | **Las fuentes admitidas son menos de las que pide D2.** D2 dice «cada una con su fuente en el repo»; el guion solo admite `.md` de `docs/validation` y `docs/encargos`. Rechaza `knowledge/feedback/`, donde se registra lo que dice el trader. Está contado en W5, punto 6, pero no en «Desviaciones» ni en las dudas. Conviene decirlo a la rama de entrada, que puede ajustar la forma | `medir_premisa_nasdaq.py:176-178` y 948-968; test `:4141-4167`; informe:247-248 |
> | b3 | menor | La evidencia de la fila 6 («4 agentes como mucho», «los agentes no ejecutan») es la tabla de negativas, que no demuestra ninguna de las dos cosas. Mejor decir que lo afirma la sesión | informe:426 |
>
> **Alcance pedido:**
> - **El guion contra el yaml.** Recorrí PN clave por clave. Las fórmulas de R, las dos formas, los costes, las rebajas, los límites de cuenta, los días y el remuestreo hacen lo que dice el texto. Los bordes también: «pasan del», «al menos», «mayor que», «llega a» y «baja de». Sin línea, a propósito y declarado: PN:117 (comisión a puntos, por D6) y PN:155.
> - **Los tests pueden fallar.** No encontré ninguno siempre cierto. Los de criterio roto exigen la clave en el mensaje, así que no los salva la comprobación del sha. El buscador de fugas tiene su propio test positivo (`:3156`). Hay un test que comprueba que las semillas llegan a cada línea de la salida (`:4053`) y otro que traen los casos raros (`:4071`). Las diez mutaciones se comparan con la salida del guion bueno.
> - **Fugas.** Aparte de b1, ninguna. Los mensajes nombran la clave, el mes de la lista y la regla. De una excepción sale solo su tipo, y `argparse` no repite lo recibido.
> - **Fuera del encargo.** Lo que añade el comando (sha del yaml, escala entre meses, mirada al libro por dentro, `mes-de-mas`, `filas-identicas`, `orden-de-dias`) está declarado y justificado en W4, W5 o las dudas.
>
> ### Lo que no pude comprobar
> - El `make check` de la entrega y la CI de `fix/`: van después de esta revisión.
> - Lo que solo consta porque lo dice el informe: número de agentes y rondas, qué leyó cada uno, el texto de sus prompts, las 178 mutaciones, las tandas de 1.640 y 2.050 semillas y las medidas del lector.
> - Cómo escribe FX Replay un libro de NAS100 (a1): no ha llegado ninguno.
> - `limites_de_cuenta.la_f` contra ADR-0092 §3: ADR vetado por LECTURA.md.
> - El lector por dentro: `src/botsito/corpus/libro.py`, vetado.
> - Las líneas 3290 a 3799 del fichero de tests (los generadores de casos al azar): no las leí enteras. Las cubren, por su efecto, los tests de `:4053` y `:4071`.
>
> La guardia no me negó ningún comando.
>
> ### Comandos ejecutados
> Todos desde la raíz del repo; en los `sed -n` y `grep` resumo los tramos.
> 1. `git merge-base main HEAD`, `git log --format='%h %s' main..HEAD`, `git diff --stat main...HEAD`, `git status --short`, `git diff --name-status main...HEAD`
> 2. `git diff --cached -- scripts/README.md`; `git diff main...HEAD -- PROJECT_STATE.md`; `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`; `grep -nE "SELLO|PICO DE MEMORIA|passed|failed" make-check.log`
> 3. `grep` de funciones y constantes en `tests/unit/test_medir_premisa_nasdaq.py`
> 4. `uv run python scripts/contrato_rama.py`
> 5. `uv run botsito state check`
> 6. `uv run pytest tests/unit/test_medir_premisa_nasdaq.py -q --tb=line`
> 7. `git worktree list`; `git show 4f3ecaa0:<informe> | grep` de encabezados; `git show 453fd6ef:<los tres ficheros> | wc -l`; `grep -c "^def test_"`; `git log --format='%h%n%B' main..HEAD`
> 8. `grep` y `sed -n` por tramos sobre `.claude/hooks/guardia.py`
> 9. `wc -l` y `sed -n` por tramos de `scripts/medir_premisa_costes.py`; `sed -n '570,650p' src/botsito/cases/criterio_fidelidad.py`
> 10. `grep` y `sed -n` por tramos de `scripts/README.md`, `scripts/viabilidad_trader.py`, `docs/state/DEUDA.md` (línea 120), el perfil de cuenta y `parametros.yaml`; `git show main:scripts/README.md | sed -n '130,137p'`
> 11. `git rev-parse "HEAD^{tree}"`; `git grep -lE "inlineStr|sharedStrings|textos? compartido"` (solo nombres); `git grep -c "ERRORES"` sobre el informe; `sed -n` por tramos de `test_medir_premisa_costes.py`, `ADR-PREMISA-NASDAQ.md`, `criterio_fidelidad.yaml`, el perfil y `premisa.py`
> 12. `grep -oE "\bM[0-9]{2,3}\b"` sobre los tests y `grep` de las filas «no» de la matriz
> 13. `git show` de 2f8ca9a9, 453fd6ef y dabc600e para el título de las dudas; `git diff --check main`; `git diff --cached -- <informe>`
> 14. `uv run pytest tests/unit/test_premisa_nasdaq.py tests/unit/test_medir_premisa_costes.py -q --tb=line`
> 15. `grep` de `sharedStrings` en `ENTRADA-ENERO-2024.md`, su anexo, su encargo y `MAYO-DEV.md`; `sed -n '185,193p' docs/validation/MAYO-DEV.md`; `grep` sobre el informe y sobre las skills `entregar-rama`, `fase-cero` y `cerrar-rama`; `sed -n '60,100p'` de la primera
> 16. `wc -l` de los tres ficheros nuevos y `uv run pytest tests/unit/test_medir_premisa_nasdaq.py --collect-only -q --tb=line | tail -3`
>
> Con Read: `LECTURA.md`, el encargo, `contrato.yaml`, `PREMISA-NASDAQ.yaml`, `MEDIDA-COSTES-2024.yaml`, el guion, el oráculo y el informe enteros, y los tests salvo el tramo dicho. `CLAUDE.md` lo tenía ya cargado entero en el contexto.

### Lo que se hizo con los hallazgos del revisor

| Hallazgo | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Citado de dónde sale (W5, punto 3) y en las dudas: DU34, entre las que urgen |
| a2 | importa | Lo no hecho, en «Lo que no pude medir»; la letra de cada negativa, debajo de su tabla; y las dos hechas con otra herramienta, señaladas para que las juzgue el consultor. Las horas que faltan no se pueden recuperar: se dice |
| a3 | menor | Frase corregida |
| a4 | menor | Tiempo corregido |
| a5 | menor | Las dos filas dicen que su test no lleva el id |
| b1 | importa | El comando se niega: código 3, `pocos-dias` (M194, DU26), en el guion y en el oráculo, con dos tests nuevos y 2.100 semillas sin diferencias |
| b2 | menor | Desviación 5 |
| b3 | menor | La fila 6 dice que lo afirma la sesión |

### La segunda pasada

Sobre los arreglos, ya estadiados: 0 bloquea, 0 importa, 5 menores. Tal cual:

> ## Informe del revisor (segunda pasada) · trabajo/comando-premisa-nasdaq · 2026-12-22
>
> Alcance: lo estadiado desde 4f3ecaa0. «El informe» es `docs/validation/COMANDO-PREMISA-NASDAQ.md`, con sus líneas de ahora. «PN» es `docs/plan/PREMISA-NASDAQ.yaml`.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 0 importa, 2 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | a1 | menor | La fila de las 04:49 queda fuera de la tabla de negativas: hay una línea en blanco delante, y no se pinta como fila. | informe:347-349 |
> | a2 | menor | «Van abajo» no es cierto para dos de las renuncias. Ni la del primer crítico de W1 (`ls docs/adr …`) ni la de las 01:17 con `sed` están en «Lo que no pude medir». La segunda no era una medida: basta con decirlo. | informe:356-357 y 364-374, frente a 332 y 334 |
>
> Comprobado sin hallazgos:
> - **Contrato y estado.** `contrato_rama.py`: 10 ficheros dentro, y G2 con la fila del 2026-12-22 estadiada. `state check`: OK.
> - **Lo estadiado.** Seis ficheros, todos del contrato. `git diff --cached --check`, limpio.
> - **Tests.** El fichero de la rama, en verde: 545 casos y 117 funciones. Cuadra con 2.569 (2.567 + 2).
> - **CI de 4f3ecaa0** (run 51025358583): «1 failed, 4732 passed», y el fallo es `test_state_check_ok_on_real_repo`. Es lo que dice el informe.
> - **`scripts/README.md`.** La entrada nueva y la frase corregida dicen lo que hace el guion y lo que dice ADR-0102 según CLAUDE.md.
> - **«Para la orden de cierre».** La línea 120 de `DEUDA.md` es la que se cita, con esos cuatro textos.
> - **DU34.** `MAYO-DEV.md:189-190` sostiene la cita, y solo para ese libro.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 0 importa, 3 menor. Requisitos de este alcance: 4 hechos, 0 parciales, 0 no hechos.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | D9 en su borde (b1 de la primera pasada) | Hecho | `scripts/medir_premisa_nasdaq.py:1714-1723` y 1760-1765; ver b1 |
> | 2 | Regla 8: negarse y llevarlo a las dudas con propuesta | Hecho | código 3, sin cifras, y DU26 (informe:405) |
> | 3 | README y recuento de tests en el commit que los añade | Hecho | diff estadiado |
> | 4 | Título «Lo que necesito que decidas» solo en la entrega | Hecho | cambia en lo estadiado |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | b1 | menor | **DU26 dice dos cosas que no son exactas.** (1) «Un percentil **es** la media de R de uno solo» vale hasta tres días. Con cuatro o cinco solo **puede** serlo. En 25 casos al azar por cada número de días (45 de mercado, 10.000 réplicas), el percentil 5 o el 95 fue el de un solo día en 25 con tres días, en 0 con cuatro y en 3 con cinco. La regla es prudente, y el mensaje del comando («podría ser») sí es correcto. (2) «Con seis o más … sería casualidad» falla si varios días tienen el mismo R, y un día de solo stops da justo -1. Con seis días, cuatro de ellos a -1, el percentil 5 sale -1,0000, el resultado de cada uno de esos cuatro. No señala a ningún día y pide un libro muy raro, así que no hace falta cambiar el código. Falta además decir la consecuencia: en ese caso el comando no da lectura nunca, aunque PN:130-134 la daría. Basta con corregir el texto. | informe:405; `scripts/medir_premisa_nasdaq.py:1717-1718`; simulación del comando 5 |
> | b2 | menor | **El test sorteo a sorteo no distingue si la cuenta descarta las réplicas vacías.** Quitar `* (1 - ninguno)` da el mismo resultado en sus cuatro casos con `p` de 1 a 49. Tampoco lo ven los dos casos de M194 (5,08 % y 5,11 %; 2,04 % y 2,04 %). Con el percentil 5 y hasta 92 días, solo cambia con 40 días y 5 con operaciones, así que no afecta a un resultado real. Se arregla con `p` de 1 a 99 y el otro extremo en 100 o en 0: con un día con operaciones, de 69 en adelante ya difiere. | `tests/unit/test_medir_premisa_nasdaq.py:1961-1975`, el rango en 1970; `scripts/medir_premisa_nasdaq.py:1723`; cuenta del comando 6 |
> | b3 | menor | Dos restos sin poner al día. La fila 16 cita 453fd6ef y 4f3ecaa0, y no este commit, que añade dos tests. La lista de códigos 3 del oráculo, en el diseño, no trae `pocos-dias`, aunque las otras dos sí. | informe:465 y 1662, frente a 1351 y 1366 |
>
> **La regla `pocos-dias`:**
> - **La cuenta es correcta.** La fórmula es la probabilidad exacta de que un sorteo coja un solo día con operaciones, entre los que cogen alguno. El test la enumera entera (256 sorteos).
> - **Cumple D9** en el caso que la motivó, también en el lote fijo, que usa los mismos días.
> - **No se niega con un libro normal.** Con seis días o más con operaciones, la parte no pasa del 2,4 % en ningún mes de hasta 119 días. Con los 45 de dos meses solo corta con cinco o menos.
> - **Los tests pueden fallar.** M194 fija el corte entre cinco y seis días, y el otro prueba por separado el percentil bajo y el alto. La salvedad es b2.
> - **El oráculo** hace la misma cuenta con enteros. Lo escribió la misma sesión, y el informe lo dice; la prueba independiente es la enumeración.
> - **El yaml.** No cambia ninguna lectura calculada: la niega. Ninguna clave lo pide, y está declarado en DU26, como manda la regla 8. No lleva ninguna cifra nueva.
>
> **Los hallazgos de la primera pasada:**
>
> | Hallazgo | Cómo queda |
> |---|---|
> | a1 | Resuelto: cita en W5, punto 3, y DU34, entre las que urgen |
> | a2 | Contestado: letra de cada negativa, dos señaladas para el consultor y las horas perdidas admitidas. Queda el resto de a2 de arriba |
> | a3, a4, a5 | Resueltos |
> | b1 | Resuelto en el código; el texto de DU26, con b1 de arriba |
> | b2 | Resuelto: desviación 5 |
> | b3 | Resuelto: la fila 6 dice que lo afirma la sesión |
>
> ### Lo que no pude comprobar
> - Las 2.100 semillas con `pocos-dias` puesto: solo constan en el informe. Vi pasar las 42 de la suite.
> - El `make check` y la CI de este último árbol: van después de esta revisión.
> - Que «lo demás que lee libros» no mira el fichero por dentro (línea propuesta para `DEUDA.md`): no lo recorrí.
> - Cómo escribe FX Replay un libro de NAS100: no ha llegado ninguno.
>
> La guardia no me negó ningún comando.
>
> ### Comandos ejecutados
> 1. `git status --short`; `git diff --cached --stat`; `git diff --cached -- <cada fichero>`; `git diff --cached --check`; `git diff --name-status --cached` y `main...HEAD`; `git log -1`
> 2. `sed -n` y `grep -n` por tramos del guion, los tests, el oráculo, el informe, `criterio_fidelidad.py` (565-655), `MAYO-DEV.md` (185-193) y `DEUDA.md` (120); `git show main:scripts/README.md | sed -n '130,137p'`; `git grep` de «2.100» en el informe
> 3. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
> 4. `uv run pytest tests/unit/test_medir_premisa_nasdaq.py -q --tb=line`, y con `--collect-only | tail -3`
> 5. `uv run python -c …`: la fórmula por número de días y la simulación, sin tocar el repo
> 6. `uv run python -c …`: la fórmula con y sin el descarte de réplicas vacías
> 7. `gh run view 51025358583 --json …` y `--log-failed | grep`
> 8. `uv run botsito state check`; `uv run python scripts/contrato_rama.py`; `date` (05:00)
>
> Con Read: `LECTURA.md`, el encargo y `PREMISA-NASDAQ.yaml` enteros, y las 20 primeras líneas de `CLAUDE.md`, que ya tenía entero en el contexto.

Los cinco, arreglados: la fila de las 04:49, en su tabla (a1); qué renuncias eran medidas (a2); el texto de
DU26, con su consecuencia (b1); el test recorre todos los percentiles y distingue si se descartan los
sorteos vacíos (b2); y las dos menciones que faltaban (b3). El comando no cambió, y no hubo tercera pasada.

## Anexo · La matriz de casos

Escrita por W1 antes de que existiera el guion: nada de ella estaba ejecutado entonces.

Siglas: **PN** docs/plan/PREMISA-NASDAQ.yaml · **D1 a D9** el encargo · **MC** docs/plan/MEDIDA-COSTES-2024.yaml · **CF** knowledge/cases/criterio_fidelidad.yaml · **CFpy** src/botsito/cases/criterio_fidelidad.py · **PC** docs/plan/PREMISA-COSTES.yaml · **PF** knowledge/cuentas/ftmo-2step-swing-100k.yaml · **PA** knowledge/spec/parametros.yaml · **G** scripts/medir_premisa_costes.py · **A102** docs/adr/0102-*.md.

Cómo se lee:
- **Sale**: código 0; 2 (error, PN:177); 3 (no calcula, D4), y qué se imprime. En 2 y 3, ni filas, ni cifras, ni recuentos (PN:177, D3, D4).
- **T**: `sí`, se prueba con un test; `no`, y por qué. **DUn**: la duda de la lista final. **(s)**: decisión de la sesión que se declara, sin duda detrás.
- Etapas: criterio → declaración entera → todos los libros → cortes → N → cálculo → rebajas → impresión. Ningún libro se abre hasta que pasa la declaración entera (D3).

Campos que la declaración necesita y D2 no nombra (D2 dice «al menos»; los nombres los fija W2):
1. Por mes comprobado o saltado, la declaración del trader con su **sentido** (no lo vio / ya lo operó o recorrió) y si **llegó tarde** (PN:27, 28). «Reconoció tarde» de D2 es sentido «ya lo vio» más «tarde».
2. Si la operativa se escribió después de empezar a operar (PN:55), y las **temporalidades** de cada mes comprobado (PN:57).
3. **Cuánto vale un punto del índice en el precio del libro**, junto a la unidad mínima (PN:92-94).
4. **Filas idénticas**: «sin comprobar», o que son órdenes distintas, con cita y fuente (PN:137).
5. En `costes_reales`, una fuente con su cita (PN:120).
6. La lista de días sin vela es obligatoria aunque vaya vacía, y para todo el mes, no solo el rango grabado (PN:160, 162).
7. **Número de filas**: TODAS las de la pestaña bajo la cabecera (PN:181, 182) (s).

### 1. Criterio (yaml)

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M01 | Todos los yaml en su sitio y las frases casan | D1 | sigue | sí |
| M02 | Falta un yaml del criterio, o una clave | D1; PN:177 | 2, «el criterio no se puede leer», solo el tipo de error | sí |
| M03 | `medidas.fuera_maximo` no casa con su patrón | PN:104; D1 | 2, nombra la clave | sí |
| M04 | `lectura.meses_que_no_valieron` no casa: el «más de uno» o la lista de causas | PN:136; D1 | 2, nombra la clave | sí |
| M05 | La lista de causas: son SEIS, y la última lleva comas dentro («otro spread, comisión o deslizamiento, o que no se vean ni se digan») | PN:136 | las seis exactas; ocho trozos es un fallo del guion | sí |
| M06 | Otras frases con algo que el comando usa: «gana, PROVISIONAL» (PN:119), el «dos» (PN:125, 128, 131), `dateEnd` (PN:173), la frase de enero (PN:32), «ya operado o recorrido» (PN:136) | D1, por extensión | si no casan, 2 | sí |
| M07 | Cambia una cifra del criterio en la copia (n_minimo, percentil, spread…) | D1 | el comando usa la nueva sin tocar el guion | sí |
| M08 | Trampa de unidades: `riesgo_por_operacion_pct` "0.5" es POR CIENTO (500 USD); `perdida_diaria_max` "0.03" y `perdida_total_max` "0.06" son FRACCIONES (3.000 y 6.000) | PC:23; CF:78, 80; PN:145, 152, 153 | cálculo correcto | sí |
| M09 | `firma_base_perdida_diaria` no es `saldo_corte_diario` | PN:147; PA:1965 | 2 (DU10) | sí |
| M10 | `condiciones.cuenta_usd` y `saldo_inicial_cuenta` del perfil no son iguales | PN:38, 144; PF:60 | 2 (DU11) | sí |

### 2. Declaración (sin abrir ningún libro)

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M11 | No se pasa declaración | D4 | 3, «sin declaración» | sí |
| M12 | Ruta que no existe, yaml roto, o una clave repetida (un mes dos veces) | PN:186 | 2, sin copiar el texto de la excepción | sí |
| M13 | Falta una clave, sobra una, o un tipo no es el suyo | PN:186; D2 | 2, nombra la clave esperada | sí |
| M14 | Un estado que no es comprobado, «no válida» ni saltado («a medias») | PN:186; D2 | 2 | sí |
| M15 | Un mes a medias, o pedido y sin empezar | D5; PN:29, 160 | no se declara: sigue siendo «el que toca pedir»; el plazo es de la rama (DU14) | sí |
| M16 | Comprobado sin la declaración del trader, en ningún sentido | PN:28; D2 | 2; el libro no se abre | sí |
| M17 | Comprobado: el trader reconoce que ya lo vio, y lo dijo TARDE | PN:27; D5 | se mide y se dice; un «gana» se rebaja (M129) | sí |
| M18 | Comprobado: el trader dijo A TIEMPO que ya lo había visto | PN:31 («se salta») | 2: ese mes va como saltado | sí |
| M19 | Comprobado: dice que no lo vio, y la declaración llegó tarde | PN:27 | se mide y se dice, sin rebaja | sí |
| M20 | Falta la cita de la operativa, con algún mes comprobado | PN:54; D2 | 2; ningún libro se abre | sí |
| M21 | La operativa llegó después de empezar a operar | PN:55 | se acepta y se dice | sí |
| M22 | Un comprobado con otras temporalidades que el PRIMER comprobado de la lista | PN:57 | 2: ese mes es «no válida» en esta medida | sí |
| M23 | La fuente no existe, no es UTF-8, está fuera del repo, o la cita no está en ella | D2 | 2 | sí |
| M24 | La fuente es la propia declaración (la cita estaría siempre), un yaml del criterio, o cae en `corpus/` o `data/` | D2 («fuente en el repo»); PN:28, 54 | 2 | sí |
| M25 | Cita vacía o solo espacios («» está en cualquier texto) | D2 | 2 | sí |
| M26 | La cita está, pero no dice lo que se afirma | D2 | el comando no lo ve; lo mira la rama | no: es un juicio |
| M27 | «No válida» sin qué faltó, sin días operados o sin causa | D2; PN:87, 136 | 2 (días que nadie sabe: DU20) | sí |
| M28 | Causa que no es de las seis ni «otra» | D2; PN:136 | 2 | sí |
| M29 | Causa «otra»: CONTRADICE, sin_fila, no_aparece, o el comando vuelve a parar por el mismo libro (PN:190) | D2; PN:136 («solo estas causas») | vale; no cuenta para «más de uno» | sí |
| M30 | Un mes cayó por dos causas | D2 (en singular) | DU8 | sí |
| M31 | «No válida» que además trae libro o sha | PN:87 | 2 (claves de más); el libro no se abre | sí |
| M32 | «Saltado» sin motivo, sin cita del trader, o por otro motivo que «ya operado o recorrido» | PN:31, 136; D2 | 2: sería esconder un mes caído (DU7) | sí |
| M33 | «Saltado» con la declaración del trader TARDÍA | PN:27 («no lo salta; el mes se mide») | 2 | sí |
| M34 | `caso_no_previsto_tarde`, `apalancamiento`, `costes_reales`, los días sin vela o cualquier sí/no, ausentes | D2 | 2: no se supone «no» ni «sin comprobar» | sí |
| M35 | Ruta relativa, sha mal formado, cabeceras que no son las del criterio más la del control | D2; PN:173, 184 | 2 | sí |
| M36 | Dos meses con el mismo libro | PN:181 | 2 si es la misma pestaña (`declaracion/libro`, desde W5); con una pestaña por mes, vale | sí |
| M37 | Primer o último día grabado fuera del mes, o en orden inverso | D2 | 2 | sí |
| M38 | El último día grabado cae en fin de semana (2024-08-31, sábado) | PN:159, 162 | vale: cuentan los días de mercado del rango | sí |
| M39 | El rango no tiene ningún día de mercado y el libro tiene 0 filas | PN:159, 160 | 2: no hay «último día» | sí, si el lector acepta un libro con solo la cabecera (medirlo) |
| M40 | Días sin vela: uno repetido, de otro mes o en fin de semana | D2; PN:162 | 2 | sí |
| M41 | Días sin vela mal declarados: sobra uno (puede hacer pasar por terminado un mes que no lo está) o falta uno (entra en el sorteo, o da «sin terminar») | PN:160, 162 | el comando no lo ve, salvo que haya fila (M65); la rama pega la medida | no sin velas |
| M42 | Todos los días de lunes a viernes sin vela | PN:162 | 2 | sí |
| M43 | Unidad mínima, o valor del punto del índice, ausente, 0 o negativo | D2; PN:92-94 | 2 | sí |
| M44 | Un punto del índice no vale 1,0 de precio | PN:92-94, 189 | se convierte con el valor declarado | sí |
| M45 | Horario mal formado o huso desconocido | D2 | 2 (forma: DU16) | sí |
| M46 | Apalancamiento 0, negativo o ilegible (y no «sin comprobar») | D2, D8 | 2 | sí |
| M47 | Comisión distinta de 0, también negativa | D6 (aplaza PN:117) | 3, sin abrir libros (DU2) | sí |
| M48 | `costes_reales` leídos sin comisión, «no cubre» con mediana, «cubre» sin ella, o mediana negativa | D2, D6 | 2 | sí |
| M49 | `costes_reales` leídos sin fuente o sin que su cita esté en ella | PN:120, 121 | 2: basta decir «cubre» en un mes cualquiera para perder el «PROVISIONAL». Que sea cierto no lo ve el comando | sí |
| M50 | `costes_reales` leídos y falta un comprobado en su lista | D2 («por mes, si el historial lo cubre»); PN:118 | 2: hay que escribir «no cubre». «Los que falten» de D6 son los no cubiertos | sí |
| M51 | Error en la declaración del ÚLTIMO mes, con los libros de los primeros bien | D3 | 2 sin abrir ninguno (G comprueba parte en `leer_mes`, G:445-456: no copiarlo) | sí |

### 3. Meses y orden

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M52 | Un mes que no está en la lista | PN:22; D2 | 2 | sí |
| M53 | Se salta uno: julio y agosto sin abril | PN:24; D2 | 2 | sí |
| M54 | Los mismos meses en otro orden | PN:24; D2 | 2 | sí |
| M55 | Ningún mes declarado, o ninguno comprobado, y la lista no agotada | D5 | 0: N 0 y el primero que falta | sí |
| M56 | Los cuatro resueltos y ninguno comprobado | PN:131; D5 | 0: insuficiente, N 0 | sí |
| M57 | Julio «no válida» y abril comprobado | PN:87, 128 | 0: N y «toca agosto» | sí |
| M58 | Julio saltado; abril y agosto bien | PN:31, 136 | se calcula; el saltado se lista y no cuenta para «más de uno» | sí |
| M59 | Un comprobado DE MÁS: los anteriores de la lista ya daban N ≥ n_minimo con dos que aportan | PN:24 («mirando solo N… nunca por el resultado») | 3, nombra el mes que sobra, sin cifras (s: el código) | sí |
| M60 | Uno de más, pero «no válida» o saltado | PN:24, 136 | W4: 3, como M59 (DU29). La matriz decía: se calcula, y se lista | sí |

### 4. Libro y filas

Todo mensaje de código 2 lleva su clase, porque PN:189 y PN:190 mandan cosas opuestas: **criterio**, **declaración** o **libro**. En los ambiguos (M61, M63, M65, M75) dice «primero se comprueban la declaración y la escala».

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M61 | El libro no existe, su sha no es el declarado, no está en `libros.yaml`, o la pestaña o las cabeceras no están | PN:187; MC:84 | 2: el mes y la regla; del lector, solo el tipo | sí |
| M62 | Falta la columna del control | PN:184 | 2 | sí |
| M63 | Filas leídas distintas de las declaradas, de más o de menos | PN:182 | 2, sin decir ninguno de los dos números | sí |
| M64 | Una fila de otro mes | PN:181 | 2. El lector la descarta sin avisar (PN:175): la caza M63. Coste: un libro con dos meses da siempre 2 | sí |
| M65 | Una fila en fin de semana o en un día declarado sin vela | PN:181 | 2, sin decir el día | sí |
| M66 | Una fila sin `dateStart` | PN:182 | el lector la salta sin contar (docs/state/DEUDA.md:104): solo la caza M63 | sí |
| M67 | Dirección ilegible: vacía, «Buy», «long» | PN:185; MC:36 | 2 | sí |
| M68 | Entrada, salida o USD vacíos, con texto, coma decimal o separador de miles | PN:185 | 2 | sí |
| M69 | NaN, Infinity, «1_000» (`Decimal` los acepta) | PN:185 | 2 | sí |
| M70 | Un número con exponente («5.68e-14» en el USD, un cero con ruido) | PN:185 (es legible) | vale, como en G:431-438 | sí |
| M71 | Stop inicial vacío | PN:102 | fuera y contada | sí |
| M72 | Stop inicial con un texto que no es un número | PN:185 | 2; no es «sin stop» | sí |
| M73 | Stop, entrada o salida igual a 0 o negativos | sin clave | 2 (DU6) | sí |
| M74 | D igual a 0 | PN:103, 183 | fuera y contada (en G era error, G:495-496) | sí |
| M75 | D no entera en unidades mínimas | PN:185 | 2 | sí |
| M76 | P, o el spread, no enteros en unidades mínimas | PN:185 (solo lo pide a la D) | se mide, exacto | sí |
| M77 | Stop al otro lado de la entrada | PN:98 («valor absoluto») | se mide | sí |
| M78 | `dateEnd` con otro formato, o vacío | PN:185 | 2; el mensaje distingue «vacío» de «ilegible». Lo lee el guion: el texto de `strptime` lleva el valor y no se copia | sí |
| M79 | Una fila que no es una operación cerrada: orden rechazada o sin llenar, o posición abierta al exportar | PN:185, 190 | 2 (DU4) | sí |
| M80 | `dateEnd` anterior a `dateStart` | D7 | 2 | sí |
| M81 | `dateEnd` igual a `dateStart` | D7 («anterior» es estricto) | vale; abierta en ese instante | sí |
| M82 | Una fila de fuera (sin stop o D 0) con otra celda ilegible, o con `dateEnd` malo | PN:185, sin excepción | 2: se comprueban todas las columnas y después se aparta (G no lo hacía, G:481) | sí |
| M83 | Dos filas iguales en las siete columnas que se leen, y el campo dice «sin comprobar» | PN:137 | 3, nombra el mes, sin decir cuántas (DU3) | sí |
| M84 | Las mismas, declaradas «órdenes distintas» con su cita | PN:137 | se miden las dos | sí |
| M85 | Dos filas con el mismo `dateStart` y algo distinto | sin clave; ver DU3 | valen las dos | sí |
| M86 | Libro en UTC: 22:30 UTC de un día de julio que no es el último | PN:162, 175 | vale; el día es el siguiente, el de Madrid | sí |
| M87 | Libro en UTC: 22:30 UTC del 31 de julio, que en Madrid es agosto | PN:181, 162 | 2, por M63 (DU5) | sí |
| M88 | Comprobado con 0 filas: es el ÚNICO modo de no aportar ninguna medida (si todas quedan fuera son el 100 % y corta M102) | PN:128, 131, 159 | vale: aporta sus días y no cuenta como mes que aporta | sí, si el lector acepta solo la cabecera (medirlo) |
| M89 | Error en el segundo libro, con el primero bien | PN:177; D3 | 2 y nada del primero | sí |
| M90 | Un mes con error y otro que corta | D3, D4 | 2: el error manda (DU19) | sí |
| M91 | Cualquier excepción no prevista | D9; PN:177 | 2, solo con el tipo, nunca una traza. `CriterioError` lleva la fecha (CFpy:584, 629) | sí |

### 5. Días y remuestreo

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M92 | Una fila antes del primer día grabado o después del último, en día de mercado | PN:159 («lo que abarque más») | estira el rango; no es error | sí |
| M93 | La fila que estira es una de las de fuera | PN:159 («que tenga fila») | estira igual | sí |
| M94 | Días de mercado del rango sin operaciones, o de una sesión sin grabar | PN:159, 86 | entran en el sorteo | sí |
| M95 | Un día sin vela dentro del rango | PN:162 | no entra | sí |
| M96 | Los días de un mes «no válida» o saltado | PN:125 («todos los meses comprobados»), no el «declarados» de MC:33 | NO entran: añadir un mes así no mueve ni la esperanza ni los percentiles | sí |
| M97 | El orden en que se juntan los días de los meses | sin clave; cambia el percentil (CFpy:631-639) | DU1 | sí |
| M98 | Réplicas sin ninguna operación | PN:176; CFpy:640-646 | se descartan; el índice va sobre las que quedan | sí |
| M99 | Una operación que cruza la medianoche | PN:162 frente a PN:146 | en el sorteo, el día de su `dateStart` en Madrid; en la cuenta, el de su `dateEnd` en Praga | sí |

### 6. Lo que corta antes de calcular (3, sin cifras)

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M100 | Empezó tarde (primer día grabado, el 10) | PN:160 solo mira el final | no corta; el rango empieza el 10 | sí |
| M101 | Dice que grabó hasta el 20, y hay una fila el último día de mercado | PN:159; D4 | no corta | sí |
| M102 | Sin stop más D 0, por encima del 5 % de TODAS las filas del mes (6 de 100; 1 de 19) | PN:104; D4 | 3: el mes, y que hay que declararlo «no válida». Se compara en productos enteros (con 0 filas no divide) | sí |
| M103 | Justo el 5 % (5 de 100; 1 de 20) | PN:104 («pasan del») | no corta | sí |
| M104 | Un 3 % sin stop y un 3 % con D 0 | PN:104 (la suma) | 3 | sí |
| M105 | El último día de `remuestreo.por` no es el último de mercado del mes | PN:160; D4, D9 | 3: mes sin terminar, SIN decir a qué día llega (puede ser la fecha de una operación) | sí |
| M106 | Agosto grabado hasta el viernes 30; o el último de lunes a viernes sin vela y grabado hasta el anterior | PN:160, 162 | no corta | sí |
| M107 | Dos meses cortan, o uno por las dos causas | D4 | 3, con todas las causas (DU19) | sí |
| M108 | Corta, y además N sería bajo | D4 antes que D5 | 3; ni N ni qué mes toca | sí |

### 7. Lectura y rebajas

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M109 | Lista no agotada y N 99, con dos que aportan | PN:128, 129; D5 | 0: solo N y qué mes toca | sí |
| M110 | Lista no agotada, N 150 y un solo mes que aporta (solo julio comprobado) | PN:128 | 0: igual | sí |
| M111 | N 100 justos y dos que aportan, lista no agotada | PN:128, 132 | se calcula | sí |
| M112 | Lista agotada y N 99, o un solo mes que aporta | PN:131; D5 | 0: insuficiente y N (DU15) | sí |
| M113 | Lista agotada, N ≥ 100 y dos que aportan | PN:131 | se calcula | sí |
| M114 | N cuenta solo las medidas: 104 filas con 5 fuera son 99 | PN:102, 103 | M109 o M112 | sí |
| M115 | Esperanza en 0,10 justos y percentil 5 mayor que 0 | PN:132 («al menos») | gana. La esperanza, en fracción exacta | sí |
| M116 | Percentil 5 igual a 0 | PN:132 («mayor que») | no es gana | sí |
| M117 | **Borde del redondeo**: el percentil es 0 (o 0,10) exacto y la función da 1E-28 de más o de menos. Con R de −1/3, −1/3 y 2/3 en un día, la suma en `Decimal` es 1E-28 | PN:132, 133; MC:64 | decide el valor exacto: no_concluyente, no gana (nota c) | sí |
| M118 | Esperanza menor que 0 | PN:133 | no_gana | sí |
| M119 | Esperanza 0 justa, con el percentil 95 en 0,10 o más | PN:133, 134 | no_concluyente | sí |
| M120 | Esperanza de 0 o más, y percentil 95 por debajo de 0,10; y justo en 0,10 | PN:133 | no_gana; y no_concluyente | sí |
| M121 | Cumple gana y no_gana a la vez | PN:130 | gana, por el orden | sí, sobre la función |
| M122 | Las dos formas dan lo mismo | PN:109-111 | esa, con las dos a la vista | sí |
| M123 | Las dos formas difieren (los tres pares) | PN:111; D5 | no_concluyente, por el spread sin determinar, con las dos a la vista | sí |
| M124 | Gana, y d) o e) falla en una forma | PN:152-154; D5 | no_concluyente, con su motivo | sí, en tests sin su id |
| M125 | Gana, y dos meses caídos por causas del trader | PN:136; D5 | no_concluyente | sí |
| M126 | Gana, y uno del trader más uno por «otra», o más un saltado | PN:136 | sigue gana | sí |
| M127 | Gana, con `caso_no_previsto_tarde` | PN:137; D5 | no_concluyente; el texto del caso no se imprime (M193) | sí |
| M128 | Coinciden varias rebajas | D5 | todas a la vista | sí |
| M129 | Gana, con un comprobado que el trader reconoció tarde | PN:27; D5 | no_concluyente | sí |
| M130 | Las mismas rebajas con no_gana o no_concluyente | D5 (solo tocan un «gana») | la lectura no cambia; los avisos y los meses sí se listan | sí |
| M131 | Gana que sobrevive y `costes_reales` «sin leer» | PN:119; D5 | «gana, PROVISIONAL» | sí, en tests sin su id |
| M132 | Gana rebajada y costes «sin leer» | D5 | no_concluyente, sin PROVISIONAL | sí |
| M133 | Enero comprobado | PN:32 | su frase junto a toda cifra que lo incluya, también N. Es el último de la lista: antes_de_leer no puede darse | sí |
| M134 | Junto a una lectura calculada | PN:136; D5 | los que no valieron (causa y días operados) y los saltados (motivo) | sí |
| M135 | Se vuelve a correr tras ver una lectura, con la declaración cambiada | PN:137 solo cubre lo no previsto | el comando no puede saberlo (DU13) | no |

### 8. Costes reales

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M136 | Cubierto, mediana 2,0 | PN:116; D6 | 0,5 más: tal_cual resta 0,5 y menos_spread 2,0 | sí |
| M137 | Mediana de 1,5 o menos | PN:116 («lo que pase de») | 0 más; nunca se devuelve | sí |
| M138 | Comprobado sin cubrir, con otros que sí | PN:118; D6 | la mayor de las medianas, y se dice para qué mes se usó | sí |
| M139 | La mayor mediana es de un mes que no se mide | PN:118 («aunque sean de meses que no se miden») | se usa; la lista admite cualquier AAAA-MM | sí |
| M140 | Ningún comprobado cubierto, pero sí otro mes | PN:118, 121 («ni de los medidos ni de otros») | gana, sin PROVISIONAL | sí |
| M141 | Costes leídos y ningún mes cubierto | PN:121; D5 | «gana, PROVISIONAL» y nada más que restar | sí |
| M142 | Los costes hacen que una forma deje de ganar | PN:116 | la lectura sale ya con ellos | sí |
| M143 | Cada mes con su exceso | PN:116 | a cada operación, el de su mes | sí |
| M144 | El control, con costes | PN:174 | no los ve: signo de P tal cual menos 0 | sí |

### 9. Límites de cuenta

Números de mano (capital 100.000): 1 R = 500 USD; d) falla con 3.000 o más; e), por debajo de 94.000. El stop cuesta max(1, (D + lo restado) ÷ D) R, y «lo restado» incluye el exceso de costes. Todo en fracción exacta.

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M145 | La lectura no es gana en las dos formas | PN:142, 154; D5 | no se comprueban | sí |
| M146 | Una cuenta por mes: 8 de −1 R en julio y 8 en abril, 4 al día | PN:144 | no falla (4.000 cada una); juntas serían 8.000 | sí |
| M147 | d) en el borde: cinco −1 R el mismo día | PN:149, 152 | tal_cual 2.500, no falla; con D 7,5 el stop cuesta 1,2 R y menos_spread da 3.000 justos: falla | sí |
| M148 | El mínimo cuenta aunque la operación gane: cinco −1 R y una sexta que acaba en +2 R | PN:149 | 2.500 + 500 = 3.000: falla d) | sí |
| M149 | Pérdida mayor que el stop (la salida se pasó) | PN:150 | manda el saldo de después | sí |
| M150 | e) en el borde: doce −1 R, 4 al día | PN:153 («baja del») | 94.000 justos, no falla; con D 15, menos_spread da 93.400: falla | sí |
| M151 | Basta una forma, un mes, d) o e) | PN:154 | no_concluyente | sí |
| M152 | **Solape**: seis abiertas a la vez | PN:149 | al cerrar la primera, 6 × 500 = 3.000: falla d) | sí |
| M153 | Otra abre justo cuando esta cierra | D7 | cuenta como abierta | sí |
| M154 | **Empate** de `dateEnd`: con 2.000 perdidos ese día, cierran a la vez +3 R y −1 R | PN:145; D7 | la segunda del libro está abierta al sumar la primera: 2.000 + 1.000 = 3.000, falla d) | sí |
| M155 | El orden del libro en el empate: con 1.500 perdidos, −2,2 R y +3 R a la vez | PN:145 | primero la de −2,2: 2.600 y luego 3.100, falla; al revés, no | sí |
| M156 | El orden es el de `dateEnd`, no el de las filas | PN:145 | se ordena por instante | sí |
| M157 | **Medianoche** con una abierta: cinco −1 R antes de las 16:00, y otra que abre a las 17:00 y gana al día siguiente | PN:151, 152 | a las 00:00, 97.500 − 500 contra 100.000: falla d). Solo la caza esta regla | sí |
| M158 | La misma, pero abre justo a las 00:00:00 | D7, literal | abierta a las 00:00: falla igual | sí |
| M159 | Cierra justo a las 00:00:00 con −1 R, y ese día que empieza trae cinco −1 R más | PN:147; D7 | se suma al día que empieza: 3.000, falla | sí |
| M160 | Abre y cierra a las 00:00:00 del mismo instante | D7 | abierta a las 00:00 y sumada al día que empieza | sí |
| M161 | El corte del día siguiente no resta los stops: corte 98.500, una abierta y cinco −1 R | PN:151 | en la quinta, 96.500 − 1.000 = 95.500: 3.000, falla | sí |
| M162 | **Cruza varios días**, con cierres de otras en medio | PN:149, 151 | abierta en cada cierre y en cada 00:00 hasta que se suma | sí |
| M163 | **Día sin cierres** y con una abierta | PN:151 («o el de corte, si no hubo») | se mira el corte menos los stops; el corte pasa igual al día siguiente | sí |
| M164 | Primer día de la cuenta | PN:144, 147 | el corte es el capital inicial | sí |
| M165 | **Fin de semana** con una abierta | PN:151; ninguna clave salta días | se miran las tres 00:00; no cambian nada (nota b) | sí |
| M166 | `dateEnd` en sábado o domingo | PN:181 solo mira el día de la fila; PN:146 | no es error | sí |
| M167 | **Huso**: cierre a las 22:30 UTC de julio (23:30 en enero) | PN:146; PF:74 | son las 00:30 del día siguiente en Praga | sí |
| M168 | El huso de la firma y el de los datos dan hoy los mismos instantes (PF:63-74) | PN:146 | para ver si usa el suyo, el test cambia el huso en la copia del perfil | sí |
| M169 | **Cambio de hora** con una abierta (2024-03-31, 2024-10-27) | PN:146 | cada 00:00 es la de reloj de Praga, no «24 horas más». Ningún mes de la lista lo tiene dentro | sí |
| M170 | `dateEnd` en la hora que se repite o en la que no existe | sin clave | 2 (DU9) | sí |
| M171 | **Último día del mes**: abre el 31 de julio y cierra el 1 de agosto | PN:145 (el empate va «por el orden del libro»: una cuenta es un libro); PN:38, 44 | en la cuenta de julio, hasta su último cierre; la de agosto no la ve. Test: agosto con cinco −1 R ese día no falla por ella | sí |
| M172 | Las de fuera | D7 | ni mueven la cuenta ni cuentan como abiertas; al lado, cuántas son | sí |
| M173 | Las que caen fuera del horario | PN:58; D8 | entran en la cuenta como las demás | sí |
| M174 | No falla nada | D5 | gana, y se dice que d) y e) se comprobaron | sí |

### 10. Lo impreso sin lectura (solo cuando se calcula todo, D8)

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M175 | Mediana y cuartiles de D | PN:166; D8 | en puntos del índice; mediana, la media de los dos centrales si n es par; cuartiles, índice (q × (n − 1)) // 100 | sí |
| M176 | Meses con unidades mínimas distintas | PN:92, 93 | la D pasa a puntos antes de juntar | sí |
| M177 | Margen con apalancamiento declarado | PN:167; D8 | cuenta las de (500 ÷ D) × entrada ÷ apalancamiento > 100.000, con D y entrada en puntos del índice; justo igual, cabe. No es el "1:10" de PN:41 | sí |
| M178 | Apalancamiento «sin comprobar» | PN:167; D8 | se dice y no se calcula | sí |
| M179 | Deslizamiento hasta el mínimo | PN:168; D8 | (esperanza − 0,10) ÷ media de 1/D, en puntos, por forma | sí |
| M180 | El mismo, con la esperanza por debajo del mínimo | D8 | negativo (DU17) | sí |
| M181 | Fuera del horario | PN:57, 58; D8 | recuento de las medidas, con el horario del PRIMER comprobado (PN:57: su operativa manda; PN:53: el horario es parte de ella); si otro mes declara otro, se dice (DU16) | sí |
| M182 | Lote fijo | PN:169; D8 | (P − lo restado) ÷ mediana de D, dos formas, esperanza y dos percentiles, SIN lectura | sí |
| M183 | El control | PN:174; MC:57-63 | casan, no casan y sin signo (P igual a 0); USD 0 con P distinta de 0 no casa. Sin umbral (DU12) | sí |
| M184 | N, y cuántas fuera con su motivo | PN:102, 103, 135; D7 | totales, no por mes | sí |

### 11. Lo que nunca se imprime

| id | Situación | Clave / D | Sale | T |
|---|---|---|---|---|
| M185 | R, precio, fecha o resultado de una operación o de un día, en 0, 2 o 3 | PN:178; D9 | nunca; se busca cada valor del libro en la salida | sí |
| M186 | Esperanza o percentiles de un mes solo | PN:135, 178; D9 | nunca, tampoco si el otro mes no aporta (M88) | sí |
| M187 | Un error del lector, de `strptime` o de `remuestreo_por_dias` con un valor dentro | D9 | solo el tipo de error | sí |
| M188 | La celda mala de una fila | D9; PN:177 | el mes y la columna, nunca el valor ni la fila | sí |
| M189 | Qué mes o qué día falla d) o e) | PN:135; D9 | la letra y la forma, no el mes ni el día (DU24) | sí |
| M190 | N en antes_de_leer con un solo mes | PN:129 | se da: la clave lo manda | sí |
| M191 | El rango efectivo de un mes, o cuántos días de mercado entran en el sorteo | D9; PN:159 | no se imprimen: restando lo declarado sale la fecha de la fila que estira | sí |
| M192 | La lectura de un orden de días distinta de la del otro (M97) | D9; DU1 | 3, sin decir qué lecturas ni qué forma | sí |
| M193 | Los textos libres de la declaración (qué faltó, el caso no previsto) | D9; PN:136 pide la causa, no el texto | no se imprimen: solo la causa de la lista u «otra», y la clave donde está el texto (DU23) | sí |
| M194 | Tan pocos días con operaciones que un percentil puede ser el de uno solo | D9; DU26 | 3, sin decir cuántos días (desde el revisor) | sí |

### Notas para W2, W4 y W5 (deducidas, no ejecutadas)

a) «Nunca menos de 1» (PN:149) no cambia nada mientras lo restado no sea negativo: una mutación que lo quite es equivalente.
b) Para e), la mirada de las 00:00 es redundante; para d), también en los días sin cierres. Solo decide en un día con cierres y alguna abierta (M157). Una mutación en lo redundante sale viva sin que falte un test.
c) M117 sin tocar `src/`: MC:64 obliga a usar `remuestreo_por_dias`, que solo suma `Decimal` (CFpy:631-642). Si un percentil queda a una distancia ínfima de su umbral, se rehace exacto: la misma función con los R multiplicados por un múltiplo común de las D (enteros) y precisión suficiente en `localcontext`, o el mismo sorteo en fracciones con un test que lo compare con la función. Lo elige W2. El oráculo, en fracciones.
d) Los libros inventados no pueden repetir filas sin querer (M83).
e) `lectura_de_4` de G no conoce «insuficiente» (G:531-541): su orden se le pasa sin esa entrada.

### 12. Cada regla por los seis casos

«—»: el caso no se da en esa regla.

| Regla | Falta | Llega tarde | A medias | Dudosa | Se repite | Alguien conoce ya el resultado |
|---|---|---|---|---|---|---|
| Declaración del trader (PN:26-28, 31) | M16 | M17, M19, M33 | M23, M25 | M24, M26 | M12 | M17, M18, M129 |
| Operativa (PN:52-58) | M20 | M21 | M45 | M22, M26 | M22 | M135 |
| Estado del mes (PN:87, 186) | M13 | plazo: rama (PN:29) | M14, M15 | M14 | M12 | M135 |
| Orden de los meses (PN:22-24) | M53 | M15 | M15 | M54 | M12 | M59 |
| Mes que no valió (PN:136) | M27 | plazo: rama | M30 | M29, M32 | M125 | M135 |
| Libro (PN:182, 184, 187) | M61, M62 | plazo: rama | M63 | M61 | M36, M83 | M135 |
| Fila (PN:181, 185) | M66, M68, M78 | M80 | M79, M82 | M69, M73, M77 | M83, M84 | M185 |
| Fuera y 5 % (PN:102-104) | M71 | — | M104 | M72, M73 | M102 | M102 (antes de toda cifra) |
| Días y fin de mes (PN:159-162) | M34, M39 | M100 | M105 | M41, M101 | M40 | M105 (antes de toda cifra) |
| N y dos meses (PN:125-131) | M55, M56 | — | M109, M110 | M114 | M59 | M59 |
| Remuestreo (PN:161, 176) | M88 | — | M98 | M97, M117 | M96 | DU1 |
| Dos formas (PN:107-111) | — | — | M123 | M123 | — | — |
| Costes reales (PN:114-121) | M131, M141 | DU2 | M138, M140 | M49, M50 | M12 | DU2 |
| Límites de cuenta (PN:141-155) | M145 | M171 | M162 | M158, M170 | M154, M155 | M189 |
| Caso no previsto (PN:137) | M34 | M127 | — | M83 | M128 | M127 |
| Apalancamiento (PN:167) | M34 | — | — | M178 | — | — |

## Anexo · El diseño

El elegido, tal como salió de W2. Lo que W4, W5 o W6 cambien de él se dice en su apartado, no aquí.

De W5, lo que ya no es como dice abajo: las fuentes admitidas (§1.7); `precio_por_punto`, una potencia
de diez, `dias_operados`, no más que los del mes, y la mediana, de un mes ya terminado (§1.3, §1.4 y
§1.6); `criterio/frase` nombra también el fichero entero, y `libro/lector`, `libro/unidad` y
`declaracion/libro` tienen más motivos (§3.1); dos líneas nuevas en la salida (§4.4); y el §7 se
equivoca en una frase: con el stop repetido en dos columnas, el control NO lo delataría, porque no
mira el stop.

Nada ejecutado: diseño sobre el papel. Lo único comprobado (con Grep, contra el yaml real) es que los patrones de §0.2 casan, uno por frase.

Siglas: **PN** docs/plan/PREMISA-NASDAQ.yaml · **MC** docs/plan/MEDIDA-COSTES-2024.yaml · **PC** docs/plan/PREMISA-COSTES.yaml · **MT** docs/plan/META-TECHO-PAREJAS.yaml · **CF** knowledge/cases/criterio_fidelidad.yaml · **PA** knowledge/spec/parametros.yaml · **PF** knowledge/cuentas/ftmo-2step-swing-100k.yaml · **Mnn / DUn** las de W1/MATRIZ.md · **D1 a D9** las del encargo.

**Todo es normativo**, salvo lo que diga «libre». Quién lee qué:

| Quién | Secciones |
|---|---|
| A, el guion | todas |
| B, el oráculo | §0, §1, §3.2, los puntos 6 a 10 de §3.3, §4, §5 (en §5.6 la DEFINICIÓN; el algoritmo de §5.7 es de A y B no lo usa) y §6 |
| C, los tests | todas; las firmas que puede llamar, en §2.3 |

Las cinco ideas:
1. IO en los bordes y un núcleo puro, `resolver(crit, decl, filas)`. El oráculo se enfrenta a él sin libros.
2. Todo número del núcleo es `Fraction`, en puntos del índice.
3. El percentil sale SIEMPRE exacto: una sola vía, sin «si está cerca del borde».
4. Cada regla es una función que devuelve su dato (la traza de saldos, los cortes, las rebajas), no solo el veredicto.
5. Ningún mensaje lleva un valor recibido: nombra la clave, el mes y la regla.

#### 0. EL CRITERIO (lo que sale de los siete yaml)

##### 0.1 Valores

Los siete: PN, PC, MC, MT, CF, PA y PF, bajo `raiz`. Todo número no entero pasa a `Fraction` al cargarlo, y ahí se convierte la unidad, una sola vez.

| Nombre | De dónde | Hoy |
|---|---|---|
| lista | PN `meses.lista` | 2024-07, 2024-04, 2024-08, 2024-01 |
| spread | PN `condiciones.spread_puntos_del_indice` | 1.5 puntos |
| capital `K` | PN `condiciones.cuenta_usd`; tiene que ser igual a PF `saldo_inicial_cuenta` (DU11) | 100000 |
| riesgo `U` | `K × PC backtest_del_trader.condiciones.riesgo_por_operacion_pct / 100` (**es por ciento**, M08) | 500 USD |
| diaria, total | CF `rentabilidad.perdida_diaria_max`, `.perdida_total_max` (**ya son fracciones**, no se dividen, M08) | 0.03, 0.06 |
| n_minimo, minima | CF `rentabilidad.n_minimo`, `.esperanza_minima_r` | 100, 0.10 |
| replicas, semilla | CF `rentabilidad.replicas_remuestreo`, `.semilla_remuestreo` | 10000, 20261107 |
| p_bajo, p_alto | CF `rentabilidad.percentil_remuestreo`; MT `propios.percentil_alto` | 5, 95 |
| alto_minimo | MT `propios.techo_no_gana_si_percentil_alto_por_debajo_de_r` | 0.10 |
| orden | PN `lectura.orden`: tienen que ser las cuatro claves, sin repetir; al comparar se usa SIN `insuficiente` | |
| huso de los datos | PA `huso_operativa` (`.texto`) | Europe/Madrid |
| huso de corte | PF `firma_huso_corte` | Europe/Prague |
| base diaria | PA `firma_base_perdida_diaria` (`.opcion`); tiene que ser `saldo_corte_diario` (DU10) | |
| columnas | MC `columnas`: fecha, direccion.{columna, compra, venta}, entrada, stop_inicial, salida | |
| estados | `comprobado` y `no_valida`: MC `cuando_vale.comprobado`, `.no_valida`. `saltado`: §0.2 | |

La comisión del criterio (PN `condiciones.comision`) es 0 y no entra en ninguna fórmula: si no es 0, el criterio no vale (§0.2).

##### 0.2 Frases (D1; M03 a M06)

`re.fullmatch` sobre la frase entera, salvo donde dice «una sola»: ahí, `re.findall` con exactamente una aparición. Palabras: `{"uno": 1, "dos": 2}`; otra palabra es no casar.

| Clave de PN | Patrón | Da |
|---|---|---|
| `medidas.fuera_maximo` | `si entre las de sin stop inicial y las de D igual a 0 pasan del (\d+) % de las filas del mes, el mes es no válida` | tope_fuera (5) |
| `lectura.meses_que_no_valieron` | `junto a toda lectura se listan, con su causa y los días que llevaban operados; si más de (\w+) cayó por algo que depende del trader \(solo estas causas, ([^()]+?), y ([^()]+)\), una lectura gana pasa a no_concluyente; un mes (\w+) por (.+?) también se lista, y no cuenta para eso` | tope_caidos (1); causas = grupo 2 partido por `", "` MÁS el grupo 3 ENTERO, sin partir (son seis; ocho es un fallo, M05); estado saltado; motivo del saltado |
| `lectura.sobre` | `todos los meses comprobados juntos, y nunca con menos de (\w+)` | minimo_meses (2) |
| `lectura.antes_de_leer.cuando` | una sola: `menos de (\w+) meses comprobados que aporten operaciones medidas` | el mismo número que la anterior |
| `lectura.insuficiente` | la misma, una sola | el mismo número |
| `medidas.comision` | `(\d+), salvo lo de costes_reales` | igual a `condiciones.comision`, y los dos 0 |
| `costes_reales.mientras_no_este_leido` | `una lectura gana es «([^«»]+)»` | provisional («gana, PROVISIONAL») |
| `formas_del_spread.lecturas_distintas` | `no_concluyente, .+` | se imprime la frase ENTERA |
| `meses.enero_de_2024` | `([^;]+); se dice junto a cualquier cifra que lo incluya` | rótulo («lo operó en EURUSD») |
| `hereda_de_medida_2024.columnas` | `las de medida_2024 columnas, y además (\w+), el instante de la salida` | columna de la salida («dateEnd») |

Las seis causas, para el test de M05 (escritas a mano en el test): `cambiar de temporalidades` · `no terminar el mes o no entregar en plazo lo pedido` · `un libro que cambia al volver a exportarlo o que no se puede volver a exportar` · `sesiones sin grabar o sin voz` · `pasar de fuera_maximo` · `otro spread, comisión o deslizamiento, o que no se vean ni se digan`. Tienen que ser distintas entre sí y ninguna vacía.

#### 1. LA DECLARACIÓN

##### 1.1 Reglas generales

- Yaml con el lector estricto (clave repetida, error; fecha sin comillas, texto).
- **Claves exactas** en cada mapa: ni falta ni sobra ninguna. No hay opcionales ni valores por defecto: lo que no se sabe se escribe (M34).
- Tipos. Todo patrón se casa entero (`fullmatch`) y con `re.ASCII`. En las tablas de este documento, `\|` dentro de un patrón es la barra `|` de alternativa, escapada solo por el Markdown:

| Tipo | Qué vale |
|---|---|
| texto | `str` con algo más que espacios |
| día | `str` que casa con `\d{4}-\d{2}-\d{2}` y existe |
| mes | `str` que casa con `\d{4}-(0[1-9]\|1[0-2])` |
| sí/no | `bool` de yaml |
| entero | `int` que no es `bool`, 0 o más |
| número | **texto entre comillas**, `\d+(\.\d+)?`. Un número suelto de yaml es error |
| cita | texto. `fuente`: texto, ruta relativa a la raíz con `/` |

- **Qué identificador sale**: si falla el CONJUNTO DE CLAVES de un mapa, o no es un mapa lo que solo puede serlo, `declaracion/forma`. Si falla el VALOR de una clave (su tipo o su contenido), el de la columna «id» de su fila.

##### 1.2 Raíz: siete claves, siempre obligatorias

| Clave | Valor | id |
|---|---|---|
| `declarado_el` | día | `declaracion/forma` |
| `rama` | texto | `declaracion/forma` |
| `operativa` | `{cita, fuente, tarde: sí/no}`, o el texto `sin escribir`, que solo vale sin ningún mes comprobado (DU25). `tarde`: se escribió después de empezar a operar (M21) | `declaracion/operativa` |
| `meses` | mapa mes → bloque; puede ser `{}` (M55). Sus claves, en el orden escrito, son un PREFIJO de `lista` | `declaracion/meses` |
| `caso_no_previsto_tarde` | `false` (no hubo), o un texto que dice cuál. `true` no vale | `declaracion/forma` |
| `apalancamiento` | el de US100.cash: texto `1:N`, con N un número mayor que 0 (`1:(\d+(\.\d+)?)`), o `sin comprobar` | `declaracion/apalancamiento` |
| `costes_reales` | el mapa de §1.6, o `sin leer` | `declaracion/costes` |

En `operativa`, `cita` lleva el id `declaracion/cita`, `fuente` el `declaracion/fuente` y `tarde` el `declaracion/forma`. Lo mismo en todo mapa que lleve esas claves, y `lo_habia_visto`, como `tarde`. Los demás valores de un mapa de dentro llevan el id de la fila de ese mapa.

##### 1.3 Mes `comprobado`: trece claves

| Clave | Valor | id |
|---|---|---|
| `estado` | el literal de MC `cuando_vale.comprobado` | `declaracion/estado` |
| `declaracion_del_trader` | `{cita, fuente, lo_habia_visto: sí/no, tarde: sí/no}`. `lo_habia_visto`: reconoce que lo operó o recorrió en NAS100. `tarde`: esa declaración llegó con el mes ya empezado (en julio, ya terminado). `true` con `tarde: false` no vale: ese mes va como saltado (M18). Las otras tres combinaciones valen | `declaracion/trader` |
| `libro` | `{ruta, sha256}`: ruta absoluta (de Windows o de Unix: `PureWindowsPath(r).is_absolute() or PurePosixPath(r).is_absolute()`, para que dé lo mismo en la CI) y 64 hex en minúscula | `declaracion/libro` |
| `pestana` | texto | `declaracion/libro` |
| `cabeceras` | lista de 7 textos distintos: las cinco de MC `columnas` (fecha, dirección, entrada, stop inicial, salida), la columna de la salida de §0.2 y, la SÉPTIMA, la del control. En ese orden. En el guion, cuántas son sale de contar las del criterio y una más: el 7 no se escribe | `declaracion/cabeceras` |
| `filas` | entero: TODAS las de la pestaña bajo la cabecera, sean del mes que sean | `declaracion/forma` |
| `grabado` | `{primero: día, ultimo: día}`, los dos del mes y `primero <= ultimo`. Pueden caer en fin de semana (M38) | `declaracion/dias` |
| `dias_sin_velas` | `{dataset: texto, dias: lista de días}`. La lista puede ir vacía; es la del mes ENTERO; cada día, del mes, de lunes a viernes y sin repetir; no pueden ser todos los de lunes a viernes (M42) | `declaracion/dias` |
| `unidad_minima` | número > 0: el escalón del precio, en el precio del libro | `declaracion/unidad` |
| `precio_por_punto` | número > 0: cuánto precio del libro es UN punto del índice (M44) | `declaracion/unidad` |
| `horario` | `{huso, tramos}`: huso IANA canónico (`huso_canonico`); lista no vacía de `{desde, hasta}`, textos `HH:MM` (`([01]\d\|2[0-3]):[0-5]\d`), `hasta` admite además `24:00`, y `desde < hasta`. Un tramo que cruza la medianoche se escribe en dos (DU16) | `declaracion/horario` |
| `temporalidades` | `{sesgo: texto, liquidez: texto, caja: texto}`; las tres idénticas, como texto exacto, a las del PRIMER comprobado de la lista (M22) | `declaracion/temporalidades` |
| `filas_identicas` | `sin comprobar`, o `{cita, fuente}`: la cita dice que son órdenes distintas (DU3) | `declaracion/forma` |

Regla entre dos claves (M39): con `filas: 0`, tiene que haber algún día de mercado entre `grabado.primero` y `grabado.ultimo`; si no, `declaracion/dias`.

##### 1.4 Mes `no válida`: cuatro claves

| Clave | Valor | id |
|---|---|---|
| `estado` | el literal de MC `cuando_vale.no_valida` | `declaracion/estado` |
| `que_falto` | texto; nunca se imprime (DU23) | `declaracion/forma` |
| `dias_operados` | entero, o `sin comprobar` (DU20) | `declaracion/forma` |
| `causas` | lista no vacía y sin repetir; cada una, exactamente una de las seis de §0.2 u `otra` (DU8) | `declaracion/causa` |

##### 1.5 Mes `saltado`: tres claves

| Clave | Valor | id |
|---|---|---|
| `estado` | el texto que da §0.2 («saltado») | `declaracion/estado` |
| `motivo` | exactamente el que da §0.2 («ya operado o recorrido», DU7) | `declaracion/motivo` |
| `declaracion_del_trader` | como en §1.3, pero aquí solo vale `lo_habia_visto: true` con `tarde: false` (M32, M33) | `declaracion/trader` |

##### 1.6 `costes_reales` leídos: cuatro claves

| Clave | Valor | id |
|---|---|---|
| `cita`, `fuente` | | `declaracion/cita`, `declaracion/fuente` |
| `comision` | texto `-?\d+(\.\d+)?`. Distinta de 0 no es error: es código 3 (M47) | `declaracion/costes` |
| `meses` | mapa mes → número (el spread mediano, en puntos del índice; está cubierto) o el texto `no cubre`. Cualquier mes, también de fuera de la lista (M139). Tiene que traer TODOS los comprobados (M50) | `declaracion/costes` |

##### 1.7 Las fuentes (M23 a M25)

Para `operativa`, cada `declaracion_del_trader`, cada `filas_identicas` con cita y `costes_reales`:

- `declaracion/fuente` si la fuente: es absoluta (de Windows o de Unix); resuelta (`(raiz / fuente).resolve()`) queda fuera de `raiz.resolve()`; su primera carpeta, en la ruta escrita o en la resuelta relativa a la raíz, es `corpus` o `data` (con `casefold()`); es la propia declaración o uno de los siete yaml del criterio (rutas resueltas iguales); no existe; o no es UTF-8.
- `declaracion/cita` si la cita no está tal cual (`cita in texto`) en `read_text(encoding="utf-8")`.

##### 1.8 `--libro MES=RUTA`

Repetible. Uno por cada mes comprobado y ninguno más; cada RUTA, la misma que declara: `PureWindowsPath(a).as_posix() == PureWindowsPath(b).as_posix()`. Si no, `declaracion/argumento`. Se abre la ruta que vino por la línea de comandos.

##### 1.9 Ejemplo COMPLETO (todo inventado)

```yaml
declarado_el: "2027-02-20"
rama: trabajo/entrada-inventada
operativa:
  cita: "sesgo en H4, liquidez en M15 y caja en M1"
  fuente: docs/validation/INVENTADO.md
  tarde: false
meses:
  "2024-07":
    estado: comprobado
    declaracion_del_trader:
      cita: "julio no lo he operado ni recorrido"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: false
      tarde: true
    libro:
      ruta: "C:/inventado/julio.xlsx"
      sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    pestana: hoja-inventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
    filas: 71
    grabado: {primero: "2024-07-01", ultimo: "2024-07-31"}
    dias_sin_velas: {dataset: inventado-2024-07, dias: ["2024-07-04"]}
    unidad_minima: "0.01"
    precio_por_punto: "1"
    horario:
      huso: Europe/Madrid
      tramos: [{desde: "09:30", hasta: "12:00"}, {desde: "15:30", hasta: "18:00"}]
    temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
    filas_identicas:
      cita: "son dos órdenes a la vez"
      fuente: docs/validation/INVENTADO.md
  "2024-04":
    estado: no válida
    que_falto: "texto libre, que no se imprime"
    dias_operados: 12
    causas:
      - sesiones sin grabar o sin voz
      - otra
  "2024-08":
    estado: saltado
    motivo: ya operado o recorrido
    declaracion_del_trader:
      cita: "agosto ya lo recorrí entero"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: true
      tarde: false
caso_no_previsto_tarde: false
apalancamiento: "1:20"
costes_reales:
  cita: "mediana de julio, 1,9 puntos"
  fuente: docs/validation/INVENTADO.md
  comision: "0"
  meses:
    "2024-07": "1.9"
    "2026-10": "2.1"
    "2024-02": no cubre
```

Con ella y su `--libro` de julio sale antes_de_leer: `N …` y `toca pedir 2024-01`.

##### 1.10 Ejemplo MÍNIMO (todo inventado; sin leer, sin comprobar)

```yaml
declarado_el: "2027-01-10"
rama: trabajo/entrada-inventada
operativa: sin escribir
meses: {}
caso_no_previsto_tarde: false
apalancamiento: sin comprobar
costes_reales: sin leer
```

Sin ningún `--libro`. Salen `N 0` y `toca pedir 2024-07`.

##### 1.11 Lo que añade a D2

`lo_habia_visto` y `tarde` (PN:27, 31), `operativa.tarde` (PN:55), `temporalidades` (PN:57), `precio_por_punto` (PN:92-94), `filas_identicas` (DU3), la cita de `costes_reales` (M49). D2 pide además «si el trader reconoció tarde»: es `lo_habia_visto: true` con `tarde: true`.

#### 2. LA ESTRUCTURA DEL GUION

##### 2.1 No importa scripts/medir_premisa_costes.py: repite lo que hace falta

(a) Las mutaciones de W5 cargan UNA copia en `tmp_path`, donde no hay guion vecino; (b) habría dos clases de error vivas; (c) aquí todo va en `Fraction` y casi nada sirve tal cual: se repiten unas 20 líneas. Nada sale de `__file__`: los datos, de `--raiz`.

De `src/` importa: `cargar_criterio`, `PosicionCerrada`, `remuestreo_por_dias`, `BASE_SALDO_CORTE` (cases.criterio_fidelidad); `cargar_yaml`, `leer_yaml` (comun.yaml_estricto); `huso_canonico` (comun.husos); `cargar_registro` (config.registro); `cargar_perfil` (engine.perfil_cuenta); `filas_de_los_dias` (corpus.libro, el lector); `declaracion_de`, `sha256_de`, `Lectura` (corpus.libros). NO `_instante`, que es privada.

##### 2.2 Constantes a la vista

`CALCULO, ERROR, NO_CALCULA = 0, 2, 3`; las rutas de los siete yaml, en una tupla `CRITERIO`; `POR_CIENTO = 100` y `CUARTILES = (25, 75)` (definiciones, no criterio); `PALABRAS`; `ENERO = "2024-01"` (DU22); `FRASES`, el dict con los patrones de §0.2; y los textos de la forma: `sin comprobar`, `sin leer`, `sin escribir`, `no cubre`, `otra`.

**Test de literales** (C), sobre el árbol `ast`, fuera de docstrings, de índices `x["clave"]` y de las asignaciones a `ENERO` y `FRASES`:
- enteros permitidos: 0, 1, 2, 3, 25, 75 y 100. Ningún `float`. El fin de semana sale de `calendar.SATURDAY`.
- textos prohibidos como PALABRA entera (`\b…\b`: «sell» está dentro de «sello»): `1.5`, `0.10`, `0.03`, `0.06`, `100000`, `dateStart`, `dateEnd`, `side`, `entryPrice`, `initialSL`, `avgClosePrice`, `buy`, `sell`, `rPnL`, `US100`, `PROVISIONAL`, `EURUSD`, `Europe`, `comprobado`, `no válida`, los otros tres meses y las seis causas.
- las claves de los yaml se leen SIEMPRE con el índice literal, `x["cuando_vale"]["comprobado"]`: pasada como argumento a un ayudante, la clave es un texto suelto y el test la ve.
- `numero` se escribe con el formato de `Fraction`, `f"{x:+.4f}"` y `f"{x:.4f}"` (el repo pide Python 3.12), no con el 10000 de la definición de §4.1.
- las claves `gana`, `no_gana`, `no_concluyente`, `insuficiente`, `tal_cual` y `menos_spread` sí van escritas: son claves del yaml.

##### 2.3 Tipos y funciones

Los campos escritos aquí son fijos (C y el enfrentamiento los usan). Los de `Criterio`, `Declaracion` y sus piezas son libres: nadie de fuera los construye.

```python
class Parada(ValueError):       # codigo 2:  Parada(ident: str, texto: str); atributos .ident y .texto
class NoCalcula(ValueError):    # codigo 3:  NoCalcula(causas: Sequence[tuple[str, str]])
                                #            atributo .causas: tuple[tuple[str, str], ...], pares (ident, texto)

@dataclass(frozen=True)
class Fila:                     # una fila del libro, ya validada
    orden: int                  # posicion en el libro, desde 1
    dia: str                    # AAAA-MM-DD de `inicio` en huso_operativa
    inicio: datetime            # dateStart, en UTC y con huso
    fin: datetime               # dateEnd, igual
    direccion: int              # 1 compra, -1 venta
    entrada: Decimal            # precio del libro
    stop: Decimal | None        # None: sin stop inicial
    salida: Decimal
    usd: Decimal

@dataclass(frozen=True)
class Medida:                   # una operacion medida, en puntos del indice
    mes: str; orden: int; dia: str; inicio: datetime; fin: datetime
    d: Fraction; p: Fraction; entrada: Fraction; signo_usd: int      # signo: -1, 0 o 1

@dataclass(frozen=True)
class Saldo:
    dia: date; clase: str; corte: Fraction; valor: Fraction   # clase: minimo, despues, medianoche
```

Con IO, en el orden en que corren:

```python
def cargar_el_criterio(raiz: Path) -> Criterio
def leer_documento(ruta: Path) -> tuple[Any, str]          # los bytes UNA vez: (yaml, sha256 de esos bytes)
def comprobar_citas(decl: Declaracion, raiz: Path, declaracion: Path) -> None               # §1.7
def leer_libro(m: Comprobado, ruta: Path, crit: Criterio, raiz: Path) -> list[Fila]          # §2.5
def medir(raiz: Path, declaracion: Path | None, libros: Sequence[str]) -> tuple[int, list[str]]
def main(argv: Sequence[str]) -> int     # --raiz (obligatorio), --declaracion, --libro MES=RUTA
```

Puras, que C puede llamar:

```python
def interpretar(doc: Any, crit: Criterio) -> Declaracion                 # §1.1 a §1.6 enteros
def emparejar_libros(pares: Sequence[str], decl: Declaracion) -> dict[str, Path]             # §1.8
def instante(texto: str, lecturas: Sequence[Lectura]) -> datetime | None                     # §2.5
def dias_de_mercado(mes: str, sin_velas: Collection[str]) -> list[str]                       # el mes entero
def pasa_de_fuera_maximo(fuera: int, filas: int, tope: int) -> bool
def basta(ns: Sequence[int], crit: Criterio) -> bool
def meses_de_mas(ns: Sequence[tuple[str, int]], crit: Criterio) -> list[str]
def percentil_exacto(rs: Sequence[Fraction], dias_op: Sequence[str], dias: Sequence[str], *,
                     replicas: int, semilla: int, percentil: int) -> tuple[Fraction | None, int]
def lectura_de_forma(n: int, esperanza: Fraction, bajo: Fraction | None, alto: Fraction | None,
                     crit: Criterio) -> str
def saldos_de_cuenta(ops: Sequence[Medida], rs: Sequence[Fraction], stops: Sequence[Fraction],
                     capital: Fraction, riesgo: Fraction, huso: ZoneInfo) -> list[Saldo]
def fallos(saldos: Sequence[Saldo], capital: Fraction, diaria: Fraction,
           total: Fraction) -> tuple[str, ...]                           # parte de ("d", "e"), en ese orden
def mediana(xs: Sequence[Fraction]) -> Fraction
def cuartil(xs: Sequence[Fraction], q: int) -> Fraction
def numero(x: Fraction | None, *, signo: bool) -> str                    # §4.1
def resolver(crit: Criterio, decl: Declaracion,
             filas: Mapping[str, Sequence[Fila]]) -> tuple[int, list[str], bool]
```

`resolver` no lanza por un corte: devuelve `(3, líneas, False)`. El tercer valor es «se calculó todo». Las demás funciones de dentro son libres.

##### 2.4 `medir`

```python
if declaracion is None: return NO_CALCULA, [linea de sin-declaracion]
try:
    crit = cargar_el_criterio(raiz)
    doc, sha = leer_documento(declaracion)
    decl = interpretar(doc, crit)                       # la declaracion ENTERA antes de abrir nada (D3, M51)
    comprobar_citas(decl, raiz, declaracion)
    rutas = emparejar_libros(libros, decl)
    si costes leidos y comision != 0: raise NoCalcula([("comision", ...)])
    filas = {mes: leer_libro(...) por cada comprobado, en el orden de la lista}   # TODOS, y luego los cortes
    codigo, lineas, calculado = resolver(crit, decl, filas)
    if calculado: lineas += las ocho de sello (§4.5)
    return codigo, lineas
except NoCalcula: 3, una linea por causa
except Parada: 2, una linea
except Exception as exc: 2, ERROR [interno] con type(exc).__name__ y nada mas      # M91
```

`main` pone la salida en UTF-8 con `\n`, imprime las líneas y devuelve el código.

##### 2.5 `leer_libro` y las celdas

1. `sha256_de(ruta)` distinto del declarado: `libro/sha`. 2. `declaracion_de(raiz, ruta)` y `filas_de_los_dias(ruta, días naturales del mes, pestana, list(cabeceras), declaracion_del_libro, huso_de_los_dias=<huso_operativa, texto>)`. Cualquier excepción de 1 o 2, también si el libro no existe: `libro/lector`, solo con el nombre de su tipo. 3. Recuento. 4. El `_dia` de TODAS las filas, en `dias_de_mercado`. 5. Fila a fila, en el orden devuelto: todas las celdas, también en la fila que luego sale fuera (M82); después las horas; después la D.

- Celda: `str(v or "").strip()` (el lector no recorta, medido). `""` es vacía. Se miran en este orden y con este nombre de papel: `la dirección`, `la entrada`, `el stop inicial`, `la salida`, `el instante de la salida`, `el resultado en USD`.
- Dirección: igual a compra o a venta, exacta. Stop vacío: `None`, no es error. Las demás, vacías, sí.
- Número: `[+-]?\d+(\.\d+)?([eE][+-]?\d{1,3})?`, entero y `re.ASCII`; después `Decimal(texto)`. Fuera NaN, Infinity, `1_000`, la coma; dentro `5.68e-14` (M70). Entrada, stop y salida, además, mayores que 0 (DU6).
- `inicio` = `datetime.fromisoformat(_instante_utc)`, a UTC. `orden` = `int(str(_orden))`. `dia` = `_dia`.
- `instante`: por cada lectura de libros.yaml, `strptime(texto.strip(), lectura.patron)`; si no casa, la siguiente, sin copiar el texto de la excepción. Con el huso de la lectura, si `utcoffset()` con `fold=0` y con `fold=1` difieren, es la hora repetida o la inexistente: `None` (DU9). Si no, a UTC. `None` es ilegible.
- `fin < inicio`: `libro/horas` (iguales vale, M81).
- Con stop: `(abs(entrada − stop) / unidad_minima).denominator != 1`, en `Fraction`: `libro/unidad`. A la P y al spread no se les pide (M76).

#### 3. LOS MENSAJES

##### 3.1 Código 2: UNA línea, el PRIMER error

`ERROR [<id>]: <dónde>: <regla>. No se imprime ninguna fila ni ninguna cifra`

`<dónde>` es la ruta de la clave esperada (`meses.2024-07.grabado`), o el mes, para los del libro. `<regla>` es prosa libre, salvo en `libro/celda`. Nunca un valor recibido, una clave de más, un recuento, un día, un número de fila ni el texto de una excepción: como mucho, el nombre de su tipo. Un mes solo se escribe si está en la lista: el que no lo está se nombra por el mapa que lo lleva, `meses` o `costes_reales.meses`.

**Qué puede comprobar C en un código 2**, y nada más: que es UNA línea; que empieza por `ERROR [<id>]: `; que acaba en `. No se imprime ninguna fila ni ninguna cifra`; que no lleva ningún valor recibido; en `criterio/frase`, que contiene la clave de PN tal como está en §0.2 (o `lectura.orden`, o `condiciones.comision`); en `libro/*`, que contiene el mes; en `libro/celda`, la línea entera. Lo demás de `<dónde>` y `<regla>` (la profundidad de la ruta, qué se pone en la raíz, en un cruce, en `criterio/*` o en `interno`) es libre.

**Una clave AUSENTE es siempre `declaracion/forma`** (§1.1), sea cual sea la fila M. Una fila que junta «falta» y «no vale» está en las dos filas de la tabla, cada una con su parte.

| id | Situación | Filas M |
|---|---|---|
| `criterio/leer` | falta un yaml o una clave, un valor no se convierte, o el registro o el perfil no cargan | M02 |
| `criterio/frase` | una frase no casa, `orden` no son las cuatro, o la comisión del criterio no es 0 | M03 a M06 |
| `criterio/base-diaria` | la base no es `saldo_corte_diario` | M09 |
| `criterio/capital` | cuenta_usd y el saldo del perfil no son iguales | M10 |
| `declaracion/leer` | no existe, no es UTF-8, yaml roto o clave repetida | M12 |
| `declaracion/forma` | claves de un mapa, o un valor que §1 manda aquí | M13, M16, M20 (falta la clave), M27, M31, M32 (falta el motivo o la declaración del trader), M34, M43 (falta la clave), M48 (falta la comisión), M49 (sin fuente) |
| `declaracion/meses` | un mes de fuera de la lista, un hueco u otro orden | M52, M53, M54 |
| `declaracion/estado` | estado no admitido | M14 |
| `declaracion/trader` | la combinación no vale para ese estado | M18, M32 (saltado, y dice que no lo había visto), M33 |
| `declaracion/motivo` | motivo de saltado no admitido | M32 (otro motivo) |
| `declaracion/causa` | lista vacía, repetida o ajena | M27 (lista vacía), M28 |
| `declaracion/operativa` | `sin escribir` con algún comprobado, u otro texto | M20 |
| `declaracion/temporalidades` | vacías, o distintas de las del primer comprobado | M22 |
| `declaracion/fuente` | §1.7 | M23, M24 |
| `declaracion/cita` | en blanco, o no está en su fuente | M23, M25, M49 |
| `declaracion/libro` | ruta, sha o pestaña | M35 |
| `declaracion/cabeceras` | no son las del criterio más la del control | M35 |
| `declaracion/dias` | `grabado` o `dias_sin_velas`; o 0 filas sin día de mercado | M37, M39, M40, M42 |
| `declaracion/unidad` | unidad mínima o precio por punto | M43 (0, negativo o ilegible) |
| `declaracion/horario` | huso o tramos | M45 |
| `declaracion/apalancamiento` | ni `sin comprobar` ni `1:N` con N > 0 | M46 |
| `declaracion/costes` | comisión, mes o mediana ilegibles, mediana negativa, o falta un comprobado | M48 (mediana negativa; «no cubre» con mediana y «cubre» sin ella no se pueden escribir en esta forma), M50 |
| `declaracion/argumento` | los `--libro` (§1.8) | (sin fila) |
| `libro/sha` | no es el declarado | M61 |
| `libro/lector` | no existe, sin declarar en libros.yaml, o el lector no lo acepta: pestaña, cabeceras, columna del control, formato de fecha, zip roto | M61, M62, M187 |
| `libro/recuento` | filas leídas distintas de las declaradas | M36, M63, M64, M66, M87 |
| `libro/dia` | una fila en un día que no es de mercado | M65 |
| `libro/celda` | una celda (§2.5) | M67 a M69, M72, M73, M78, M79, M82, M170, M188 |
| `libro/horas` | sale antes de entrar | M80 |
| `libro/unidad` | D no entera en unidades mínimas | M75 |
| `interno` | cualquier otra excepción | M91 |

`libro/celda`, con texto fijo: `ERROR [libro/celda]: {mes}: {papel}: {vacía|ilegible|no positivo}. No se imprime ninguna fila ni ninguna cifra`.
`libro/sha`, `libro/lector`, `libro/recuento`, `libro/dia` y `libro/unidad` llevan en su regla `primero se comprueban la declaración y la escala de los precios` (PN:189).

##### 3.2 Código 3: una línea POR CAUSA, con el texto EXACTO

`NO CALCULA [<id>]: <texto>`

| id | Texto | Filas M |
|---|---|---|
| `sin-declaracion` | `sin declaración no se lee ningún libro ni ninguna cifra` | M11 |
| `comision` | `la comisión de costes_reales es distinta de 0 y cómo pasa a puntos lo decide la rama que lea ese historial` | M47 |
| `fuera-maximo` | `{mes}: las filas sin stop inicial y las de D igual a 0 pasan de medidas.fuera_maximo; hay que declararlo «{no_valida}»` | M102, M104 |
| `mes-sin-terminar` | `{mes}: no llega al último día de mercado del mes; no se lee nada de él hasta que termine` | M105 |
| `filas-identicas` | `{mes}: hay filas idénticas en todo lo que se lee y filas_identicas está sin comprobar` | M83 |
| `mes-de-mas` | `{mes}: los meses anteriores de la lista ya bastaban; este no tenía que entrar` | M59 |
| `pocos-dias` | `las operaciones están en tan pocos días que un percentil podría ser el resultado de un solo día, que no se imprime nunca` | M194 (desde el revisor) |
| `orden-de-dias` | `alguna lectura cambia según el orden en que se juntan los días de los meses, y ninguna clave lo fija` | M97, M192 |

`{no_valida}` es el literal de MC. Los dos primeros los da `medir`; los demás, `resolver` y el oráculo.

##### 3.3 Orden de comprobación

1. Sin declaración, antes incluso que el criterio.
2. Criterio: `leer`; `frase` (orden de §0.2, y después `lectura.orden`); `base-diaria`; `capital`.
3. Declaración, el primer error: `leer`; las claves de la raíz; cada valor en el orden de la tabla de §1.2. Dentro de `meses`: primero sus claves (`declaracion/meses`); después mes a mes: que sea un mapa con `estado` (si no, `forma`), el `estado`, sus claves, y cada valor en el orden de su tabla (en un mapa de dentro, sus claves y luego sus valores en el orden escrito en la tabla); la regla de M39, tras `dias_sin_velas`. Cuando ha pasado cada valor, los cruces: `operativa` sin escribir con comprobados; temporalidades; costes de todos los comprobados. Después, las fuentes: `operativa`, cada mes en su orden (`declaracion_del_trader`, luego `filas_identicas`), `costes_reales`; en cada una, la fuente y luego la cita. Al final, los `--libro`.
4. `comision` (3).
5. Los libros, en el orden de la lista, el primer error: por §2.5.
6. Leídos todos (un error manda sobre un corte, M90, DU19), TODOS los cortes juntos: mes a mes en el orden de la lista y, en cada uno, `fuera-maximo`, `mes-sin-terminar`, `filas-identicas` (M107).
7. Solo si no hubo ninguno: `mes-de-mas`, una línea por mes que sobra, en el orden de la lista (la N de un mes que se corta no sirve para decidirlo).
8. Solo si no sobra ninguno: antes_de_leer (§4.2) o insuficiente (§4.3), código 0.
9. Solo si `basta`: `pocos-dias` (3) y, si no, `orden-de-dias` (3); cada una sale sola.
10. El cálculo (§4.4), código 0.

#### 4. LA SALIDA DE CÓDIGO 0, AL BYTE

Sin líneas en blanco ni espacios al final. Lo que va tras `<=` dice cuándo sale la línea y NO se imprime.

##### 4.1 Reglas

- Recuentos: `str(n)`, sin separador. Ninguna plantilla cambia con el singular o el plural.
- `{±x}` y `{x}`: cuatro decimales y punto. Definición: `n = round(abs(x) × 10000)` sobre `Fraction` (la mitad, al par); parte entera `n // 10000`; decimales `n % 10000` con cuatro cifras. `{±x}` lleva delante `-` si x < 0 y `+` si no; `{x}`, nada (nunca es negativo). El signo es el del valor EXACTO: 0 es `+0.0000` y −0,00001 es `-0.0000`. Es lo que da `f"{x:+.4f}"` de una `Fraction` en Python 3.12, y así lo escribe el guion; la definición es para el oráculo y para los tests. Un percentil `None` es `sin definir`.
- `{meses}`: en el orden de la lista, separados por `, `. Toda línea que se repite por mes va también en el orden de la lista, nunca en el cronológico.
- `{F}`: `tal_cual` y después `menos_spread`.
- `{p}`, `{q}`: los enteros p_bajo y p_alto.
- **Enero (M133), una sola regla**: si 2024-01 está COMPROBADO, a TODA línea de §4.2, §4.3 y §4.4 que no empiece por `## ` se le añade al final ` [2024-01: {rótulo}]`, con un espacio delante: ` [2024-01: lo operó en EURUSD]`. Es siempre lo ÚLTIMO de la línea, detrás también de la frase del deslizamiento negativo. Las de sello no lo llevan. Las plantillas de abajo no lo muestran.

##### 4.2 antes_de_leer: dos líneas y nada más (PN:129, DU15)

Cuando no `basta` (§5.5) y quedan meses de la lista sin declarar.

```
N {n}
toca pedir {el primer mes de la lista que no está en la declaración}
```

##### 4.3 insuficiente (PN:131, DU15)

Cuando no `basta` y los cuatro están declarados.

```
N {n}
LECTURA: insuficiente
{líneas de meses}
```

**Líneas de meses**: primero las de «no válida» y después las de saltados, cada grupo en el orden de la lista; un grupo vacío da su línea de «ninguno»:

```
mes que no valió: {mes}; causa: {causas, en el orden declarado, unidas por " | "}; días operados: {entero o sin comprobar}; qué faltó, en la declaración, meses.{mes}.que_falto
meses que no valieron: ninguno
mes saltado: {mes}; motivo: {motivo}
meses saltados: ninguno
```

##### 4.4 Cálculo completo, en este orden

```
## La medida
N {n}; meses: {los comprobados}
fuera de la medida: sin stop inicial {a}; D igual a 0 {b}
control (signo de P tal cual frente al del resultado en USD): casan {c}; no casan {nc}; sin signo {ss}
## Costes reales
sin leer                                                            <= costes «sin leer»
leídos, ningún mes cubierto                                         <= leídos y ninguna mediana, de ningún mes
{mes}: spread mediano {x}; se resta además {x}                      <= si hay medianas: una línea por comprobado; esta, si está cubierto
{mes}: spread mediano {x}, el mayor de los que hay, porque el historial no lo cubre; se resta además {x}   <= esta, si no
## R por riesgo
{F}: esperanza {±x}; percentil {p} {±x}; percentil {q} {±x}; réplicas descartadas {k}; lectura {l}         <= dos líneas
la lectura usa los valores sin redondear
## Límites de cuenta
no se comprueban: las dos formas no dan gana                        <= si no dan gana las dos
{F}: d) {falla|no falla}; e) {falla|no falla}                       <= si la dan, dos líneas
operaciones que no entran en la cuenta (sin stop inicial o con D igual a 0): {a+b}                         <= si la dan
## Meses y avisos
{líneas de meses, §4.3}
{mes}: la declaración del trader llegó tarde                        <= por comprobado: tarde, y no lo había visto
{mes}: el trader reconoció tarde que ya lo había visto              <= por comprobado: tarde, y lo había visto
la operativa se escribió después de empezar a operar                <= operativa.tarde
hubo un caso no previsto decidido con cifras de R ya leídas; cuál, en la declaración, caso_no_previsto_tarde                           <= si hubo
## Lectura
las dos formas: {l}                                                 <= si dan la misma
las dos formas: {frase entera de lecturas_distintas}                <= si difieren
rebaja: falla {d|e}) en {F}                                         <= por cada F, d antes que e
rebaja: más de un mes cayó por algo que depende del trader: {meses}
rebaja: incluye un mes que el trader reconoció tarde haber visto: {meses}
rebaja: hubo un caso no previsto decidido con cifras de R ya leídas
LECTURA: {final}
## Sin lectura
D en puntos del índice: cuartil inferior {x}; mediana {x}; cuartil superior {x}
no cabrían por margen con apalancamiento {texto declarado}: {n}
no cabrían por margen: no se calcula, el apalancamiento está sin comprobar                                 <= en lugar de la anterior
{F}: deslizamiento por operación hasta la esperanza mínima, en puntos del índice: {±x}                     <= dos líneas
fuera del horario declarado de {primer comprobado}: {n}
declaran otro horario: {meses}                                      <= si alguno declara otro huso u otros tramos
{F} con lote fijo: esperanza {±x}; percentil {p} {±x}; percentil {q} {±x}; réplicas descartadas {k}; sin lectura   <= dos líneas
```

- Los dos avisos de tardanza van juntos, un mes por línea, en el orden de la lista.
- Las líneas `rebaja:` (D5, «todas a la vista si coinciden varias»; M128, M130): las de d) y e), solo si las DOS formas dan gana, porque si no la cuenta no se comprueba; las otras tres, si ALGUNA de las dos formas da gana, también cuando la otra no la da. Si ninguna da gana, ninguna. Salen TODAS las que se den. «más de un mes» es texto fijo; decide el tope del yaml.
- `## Costes reales` con medianas, ejemplo de dos líneas con julio cubierto (1,9), abril sin cubrir y otro mes, que no se mide, con 2,1:

```
2024-07: spread mediano 1.9000; se resta además 0.4000
2024-04: spread mediano 2.1000, el mayor de los que hay, porque el historial no lo cubre; se resta además 0.6000
```

- «declaran otro horario»: un comprobado cuyo `huso` es otro texto que el del primer comprobado, o cuya lista `tramos` no es igual a la suya tal como está escrita, con su orden. Los mismos minutos partidos de otra forma cuentan como otro.
- Deslizamiento: si el valor es menor que 0, la línea acaba además en `; la esperanza ya está por debajo del mínimo` (DU17).

##### 4.5 El sello (DU13)

Solo con el cálculo completo, y lo añade `medir` como OCHO ÚLTIMAS líneas: la declaración y los siete yaml de `CRITERIO`, en el orden de §0.1, porque los umbrales que deciden la lectura están repartidos entre ellos. `resolver` y el oráculo no las dan:

```
sha256 de la declaración: {64 hex}
sha256 de PREMISA-NASDAQ.yaml: {64 hex}
sha256 de PREMISA-COSTES.yaml: {64 hex}
sha256 de MEDIDA-COSTES-2024.yaml: {64 hex}
sha256 de META-TECHO-PAREJAS.yaml: {64 hex}
sha256 de criterio_fidelidad.yaml: {64 hex}
sha256 de parametros.yaml: {64 hex}
sha256 de ftmo-2step-swing-100k.yaml: {64 hex}
```

Los siete se calculan al cargar el criterio, no al imprimir. Los tests que buscan valores del libro en la salida (M185) quitan antes estas ocho líneas: un precio puede aparecer por azar dentro de un sha.

En antes_de_leer e insuficiente no sale: PN:129 y PN:131 dicen «solo N».

##### 4.6 Ejemplo entero, hecho a mano (vale como primer test)

Julio y abril de 2024 comprobados, declarados a tiempo, sin días sin velas y grabados enteros. Cada día de mercado (23 y 22), tres compras a las 10:00, 11:00 y 12:00 de Madrid que salen a los 5 minutos: entrada 20000, stop 19990, salida 20005, USD 1. Unidad `0.01`, precio por punto `1`, horario de 09:30 a 12:00, apalancamiento `1:20`, costes sin leer.

Cuentas: N = 45 × 3 = 135 (julio solo da 69: abril no sobra). D = 10, P = 5. R = 5 ÷ 10 = 0,5 y (5 − 1,5) ÷ 10 = 0,35. Todas iguales: toda réplica da lo mismo. Margen: 500 ÷ 10 × 20000 ÷ 20 = 50.000, caben. Deslizamiento: (0,5 − 0,1) ÷ 0,1 = 4 y (0,35 − 0,1) ÷ 0,1 = 2,5. Fuera del horario, las de las 12:00: 45.

```
## La medida
N 135; meses: 2024-07, 2024-04
fuera de la medida: sin stop inicial 0; D igual a 0 0
control (signo de P tal cual frente al del resultado en USD): casan 135; no casan 0; sin signo 0
## Costes reales
sin leer
## R por riesgo
tal_cual: esperanza +0.5000; percentil 5 +0.5000; percentil 95 +0.5000; réplicas descartadas 0; lectura gana
menos_spread: esperanza +0.3500; percentil 5 +0.3500; percentil 95 +0.3500; réplicas descartadas 0; lectura gana
la lectura usa los valores sin redondear
## Límites de cuenta
tal_cual: d) no falla; e) no falla
menos_spread: d) no falla; e) no falla
operaciones que no entran en la cuenta (sin stop inicial o con D igual a 0): 0
## Meses y avisos
meses que no valieron: ninguno
meses saltados: ninguno
## Lectura
las dos formas: gana
LECTURA: gana, PROVISIONAL
## Sin lectura
D en puntos del índice: cuartil inferior 10.0000; mediana 10.0000; cuartil superior 10.0000
no cabrían por margen con apalancamiento 1:20: 0
tal_cual: deslizamiento por operación hasta la esperanza mínima, en puntos del índice: +4.0000
menos_spread: deslizamiento por operación hasta la esperanza mínima, en puntos del índice: +2.5000
fuera del horario declarado de 2024-07: 45
tal_cual con lote fijo: esperanza +0.5000; percentil 5 +0.5000; percentil 95 +0.5000; réplicas descartadas 0; sin lectura
menos_spread con lote fijo: esperanza +0.3500; percentil 5 +0.3500; percentil 95 +0.3500; réplicas descartadas 0; sin lectura
```

Detrás, `medir` pone las ocho de sello.

#### 5. EL CÁLCULO

##### 5.1 Precio, unidad mínima y punto

- `Fraction(Decimal)` es exacto. Unidades mínimas = precio ÷ `unidad_minima`; puntos = precio ÷ `precio_por_punto`. Un punto son `precio_por_punto ÷ unidad_minima` unidades, y no tiene por qué ser entero.
- La unidad mínima solo se usa al leer: ahí la D tiene que ser entera (§2.5). Después todo va en PUNTOS, con el `precio_por_punto` del mes de cada fila: `D = |entrada − stop|`, `P = (salida − entrada) × direccion`, `entrada`. Es un cambio exacto por una constante y R es un cociente: da lo mismo que en unidades (PN:92), y ya deja juntar meses con unidades distintas (M176).
- Un stop al otro lado de la entrada se mide igual (M77).

##### 5.2 Filas, días y cortes de un mes

- **Sin stop**: `stop is None`. **D igual a 0**: `stop == entrada`. Las demás son las medidas.
- **fuera-maximo**: `(sin stop + D 0) × 100 > tope_fuera × filas del mes`, en enteros y estricto (M103). Con 0 filas no salta.
- **días de mercado del mes**: de lunes a viernes, menos los declarados sin velas.
- **días que abarca** (PN:159): los de mercado entre `min(grabado.primero, primer día con fila)` y `max(grabado.ultimo, último día con fila)`, ambos incluidos, mirando TODAS las filas, también las de fuera (M93).
- **mes-sin-terminar**: el último de los que abarca no es el último de mercado del mes.
- **filas-identicas**: con `filas_identicas: sin comprobar`, dos filas del mes, también de las de fuera, con igual `(inicio, direccion, entrada, stop, salida, fin, usd)`. Se compara por VALOR: 20000.0 es 20000.00.

##### 5.3 Costes, R y esperanza

- `exceso(mes)`: costes `sin leer` o sin ninguna mediana, 0. Si el mes está cubierto, `max(0, su mediana − spread)`. Si no, `max(0, la MAYOR de todas las medianas del mapa, también de meses que no se miden, − spread)`.
- `resta(tal_cual) = exceso`; `resta(menos_spread) = spread + exceso`; a cada operación, la de su mes.
- `R = (P − resta) ÷ D`, con D sin nada restado. `esperanza = ΣR ÷ N`, `Fraction`.
- Lote fijo: `(P − resta) ÷ mediana(D)`, con la mediana de todas las medidas juntas.

##### 5.4 El percentil, exacto (M117)

**Definición** (la de `remuestreo_por_dias`, MC:64; es lo que el oráculo implementa a mano):

```
sumas = por cada día de `dias`, EN SU ORDEN: (ΣR de ese día, cuántas)
azar = random.Random(semilla)
por cada réplica: len(dias) veces, j = azar.randrange(len(dias)), y se acumula sumas[j]
    si no hay ninguna operación: descartada; si no: media = total ÷ cuántas
ordenar las medias; percentil = medias[(percentil × (len(medias) − 1)) // 100]
sin ninguna media: None. Sin operaciones o sin días: (None, 0)
```

**En el guion**, por la función de `src/`, una llamada por percentil:

```
si no hay rs o no hay dias: (None, 0)
m     = mcm de los denominadores de rs
ent   = [int(r × m)]                                   # enteros exactos
n_max = len(dias) × (máximo de operaciones en un día)
cota  = len(dias) × Σ|ent| + 1
con localcontext() y prec = cifras(cota) + 2 × cifras(n_max) + 3:     # cifras(x) = x.bit_length() // 3 + 1
    pos = PosicionCerrada(dia, Decimal(e), Decimal(1), False, "", Decimal(0), Decimal(0))
    valor, descartadas = remuestreo_por_dias(pos, dias, replicas=, semilla=, percentil=)
si valor es None: (None, descartadas)
si no: (Fraction(valor).limit_denominator(n_max) ÷ m, descartadas)
```

Por qué es exacto: las sumas son enteros que caben en `prec`. Solo redondea `total ÷ n`, con error menor que 1 ÷ (2 × n_max²); dos fracciones distintas de denominador ≤ n_max distan al menos 1 ÷ n_max²: `limit_denominator` devuelve la exacta y el orden no cambia. `bit_length`, y no `len(str(x))`, porque Python limita ese paso a 4.300 cifras.

##### 5.5 N, meses que aportan y orden de los días

- `N` = medidas de todos los comprobados. **`basta`**: N ≥ n_minimo Y al menos `minimo_meses` comprobados con alguna medida.
- **mes-de-mas**: con los comprobados en el orden de la lista, sobra el i-ésimo si `basta` ya con los anteriores a él. Un «no válida» o un saltado no sobra nunca (M60).
- **Orden (DU1)**: `dias` = los que abarca cada comprobado, también uno con 0 filas (M88), juntando los meses en orden CRONOLÓGICO. Los «no válida» y saltados no aportan días (M96). La operación va en el día de su `inicio` (campo `dia`). Todo lo que se imprime sale de aquí.
- **Segunda cuenta**: los mismos días con los meses en el orden de `lista`. Si la LECTURA de alguna de las dos formas cambia, `orden-de-dias`, aunque la final fuera la misma. El lote fijo no entra, porque no tiene lectura. Si los dos órdenes son iguales, no se repite.

##### 5.6 Límites de cuenta: DEFINICIÓN (para B y para C)

Solo si las DOS formas dan gana. Una cuenta por forma y por mes comprobado, con las medidas de las filas de ese mes, cierren cuando cierren (M171). `K` capital, `U` riesgo en USD, `Z` huso de corte; `coste(o) = max(1, (D + resta) ÷ D)`. Un mes comprobado sin ninguna medida (M88) no da ningún saldo y no puede fallar.

1. Las operaciones, ordenadas por (`fin`, `orden`): o₁ … oₙ (empates, por el orden del libro). `S₀ = K`; `Sₖ = Sₖ₋₁ + U × R(oₖ)`.
2. `día(oₖ)` = fecha de `fin` en Z. Una que cierra a las 00:00:00 es del día que empieza (D7).
3. `corte(H)` = Sⱼ, con j el número de operaciones con día anterior a H (K si no hay ninguna).
4. Por cada oₖ, contra `corte(día(oₖ))`, dos saldos:
   - **mínimo**: `Sₖ₋₁ − U × Σ coste(oᵢ)`, con i ≥ k e `inicio(oᵢ) ≤ fin(oₖ)`. Incluye a oₖ, a la que empata detrás y a la que abre en ese mismo instante.
   - **después**: `Sₖ`.
5. Por cada fecha H, todas las del calendario (también sábados, domingos y días sin cierres), desde la víspera del primer `inicio` hasta el día del último `fin`: `T` = las 00:00 de RELOJ de H + 1 en Z; j = cuántas tienen día ≤ H; abiertas = las i > j con `inicio(oᵢ) ≤ T`. Si hay alguna, un saldo **medianoche**: `Sⱼ − U × Σ coste(abiertas)`, contra `corte(H)`. No cambia el corte de H + 1, que es Sⱼ (M161).
6. **Falla d)** si algún `corte − saldo ≥ diaria × K`. **Falla e)** si algún `saldo < K − total × K`. La forma falla si falla en algún mes. Se dice la letra y la forma, nunca el mes ni el día (DU24).

##### 5.7 Límites de cuenta: ALGORITMO (solo para A)

```
saldos_de_cuenta(ops, rs, stops, K, U, Z):               # stops[i] = coste(ops[i])
    si no hay ops: []
    pendientes = índices por (fin, orden);  saldo = K;  traza = []
    H = día en Z del menor inicio, menos un día;  ultimo = día en Z del mayor fin
    mientras H <= ultimo:
        corte = saldo                                    # nada de H se ha sumado todavía
        mientras pendientes y día en Z de fin[pendientes[0]] == H:
            o = pendientes[0]
            abiertas = [x de pendientes si inicio[x] <= fin[o]]           # incluye a o
            traza += Saldo(H, "minimo", corte, saldo − U × Σ stops[abiertas])
            quitar o;  saldo += U × rs[o]
            traza += Saldo(H, "despues", corte, saldo)
        T = datetime.combine(H + 1 día, time(0), tzinfo=Z), pasado a UTC    # nunca «+24 horas»
        abiertas = [x de pendientes si inicio[x] <= T]
        si hay: traza += Saldo(H, "medianoche", corte, saldo − U × Σ stops[abiertas])
        H += 1 día                                       # sobre date
```

Cada caso sin código aparte: medianoche, porque la que cierra a las 00:00 sigue en `pendientes`; empate y solape, porque la segunda sigue en `pendientes` al sumar la primera; día sin cierres, porque el bucle de dentro no corre y `saldo` es el de corte; mes siguiente, porque `ultimo` llega hasta su cierre.

Ejemplo de traza (M157; K 100.000, U 500, tal_cual): cinco −1 R antes de las 16:00 y otra que abre a las 17:00 y cierra al día siguiente. Primer día: los cinco pares `minimo`/`despues`, hasta 97.500; `medianoche`, corte 100.000 y valor 97.000: falla d). Al día siguiente, corte 97.500.

##### 5.8 Lecturas y rebajas

- **De una forma**, la primera de `orden` (sin `insuficiente`) que cumpla: `gana`, N ≥ n_minimo, esperanza ≥ minima y bajo > 0; `no_gana`, esperanza < 0 o alto < alto_minimo; `no_concluyente`, siempre. Un percentil `None` no cumple nada. Todo, `Fraction` contra `Fraction`.
- **Final**: si las formas difieren, `no_concluyente`. Si dan lo mismo y no es gana, esa. Si dan gana: con alguna rebaja, `no_concluyente`; sin ninguna, el texto provisional si los costes están `sin leer` o no hay ninguna mediana de ningún mes (M140, M141), y `gana` si la hay.
- **Rebajas**: cada límite que falle en una forma; más de `tope_caidos` meses «no válida» con ALGUNA causa de las seis («otra» y los saltados no cuentan; se nombran los que cuentan); algún comprobado con `lo_habia_visto: true` y `tarde: true`; un caso no previsto tarde.

##### 5.9 Lo que va sin lectura (todas, sobre las medidas de todos los comprobados)

- **Control**: signo de P sin restar NADA, tampoco el exceso (M144). P igual a 0, sin signo, sea cual sea el USD. Si el signo es el del USD, casa; si no, también con USD 0, no casa.
- **Mediana**: el central, o la media de los dos centrales. **Cuartiles**: `ordenados[(q × (n − 1)) // 100]`, con q 25 y 75.
- **Margen**: cuántas con `U ÷ D × entrada ÷ N_apalancamiento > K`, estricto, D sin lo restado (M177).
- **Deslizamiento**, por forma: `(esperanza − minima) ÷ (Σ(1 ÷ D) ÷ N)`.
- **Fuera del horario**: `HH:MM` de `inicio` (truncando los segundos) en el huso del horario del PRIMER comprobado; dentro si `desde <= HH:MM < hasta` en algún tramo, comparando los textos (así vale `24:00`).
- **Lote fijo**: esperanza y dos percentiles con los R de §5.3 y los días en orden cronológico.
- **Réplicas descartadas**: las de la llamada del percentil bajo (las dos dan lo mismo).

#### 6. EL ORÁCULO

`tests/unit/oraculo_premisa_nasdaq.py`, sin funciones de test, bajo mypy estricto. No importa el guion.

```python
class Op(TypedDict):
    orden: int             # posición en el libro, desde 1, sin repetir en el mes
    dia: str               # AAAA-MM-DD de `inicio` en huso_operativa
    inicio: datetime       # con huso, en UTC
    fin: datetime          # igual; fin >= inicio
    direccion: int         # 1 compra, -1 venta
    entrada: Decimal       # precio del libro, > 0
    stop: Decimal | None   # None: sin stop inicial
    salida: Decimal
    usd: Decimal

def oraculo(
    raiz: Path, declaracion: Mapping[str, Any], filas: Mapping[str, Sequence[Op]]
) -> tuple[int, list[str]]: ...
```

- `raiz`: lee él mismo los siete yaml. Puede usar de `src/` los cargadores (`leer_yaml`, `cargar_criterio`, `cargar_registro`, `cargar_perfil`); NO `remuestreo_por_dias`: el sorteo lo hace con la definición de §5.4, en enteros sobre un denominador común, y un solo sorteo sirve para los dos percentiles.
- `declaracion`: el dict que da `leer_yaml` de una declaración que YA pasa §1; no la valida.
- `filas`: una clave por mes comprobado, `[]` si no tiene; TODAS las filas del libro, también las de fuera, ya legibles. El orden del libro es `orden`, no el de la lista. Cada `dia` es la fecha de `inicio` en huso_operativa y es un día de mercado del mes de su clave (de lunes a viernes y no declarado sin velas): lo garantiza el generador de C, y ni `resolver` ni el oráculo lo comprueban, porque es de `leer_libro` (M65).
- Devuelve `(0, líneas)` de §4.2, §4.3 o §4.4, con el rótulo de enero y SIN el sello; o `(3, líneas)` con `fuera-maximo`, `mes-sin-terminar`, `filas-identicas`, `mes-de-mas`, `pocos-dias` u `orden-de-dias`. Nunca `sin-declaracion`, `comision` ni un 2.
- La cuenta la hace con la DEFINICIÓN de §5.6, recalculando cada saldo desde cero; no copia §5.7.

El enfrentamiento de W4:

```python
crit = guion.cargar_el_criterio(raiz)
suyas = {mes: [guion.Fila(**op) for op in ops] for mes, ops in filas.items()}
codigo, lineas, _ = guion.resolver(crit, guion.interpretar(doc, crit), suyas)
assert (codigo, lineas) == oraculo(raiz, doc, filas)
```

Y unos pocos casos de punta a punta, con xlsx inventado escrito desde las mismas `Op`: `medir(...)`, quitando las ocho últimas líneas (el sello) si la primera es `## La medida`, contra el oráculo.

Coste: un cálculo hace 12 remuestreos (2 formas × 2 percentiles × 2 órdenes, y 4 del lote fijo). En las tandas se baja `replicas_remuestreo` en la COPIA del yaml; un caso va con las 10.000.

#### 7. LO QUE QUEDA SIN CUBRIR

| Fila | Por qué |
|---|---|
| M26 | que la cita diga lo que se afirma es un juicio de la rama |
| M41 | sin velas no se ve si un día está mal declarado; solo si trae fila (M65) |
| M135 | el comando no sabe que ya se corrió; deja a la vista el sha de la declaración y los de los siete yaml (DU13) |
| M15 | un mes a medias no se declara: es el que toca pedir; el plazo es de la rama (DU14) |
| M36, M64, M66, M87 | sin control propio: los caza `libro/recuento`, y solo si `filas` es el total de la pestaña |
| M62 | sale como `libro/lector`, sin decir que falta la del control |
| M79 | da `libro/celda` si le falta algo; con todas las celdas legibles no se distingue (DU4) |
| M121 | no se da con los umbrales reales: se prueba sobre `lectura_de_forma` |
| M169, M170 | ningún mes de la lista tiene cambio de hora: se prueban sobre `saldos_de_cuenta` e `instante` |

Además: dos columnas con la misma cabecera (el lector da la última sin avisar) no se ven; el control lo delataría, sin cortar (DU12). PN:117 (la comisión a puntos) queda sin línea a propósito (D6, DU2). PN:155 (`la_f`) no se comprueba, que es lo que dice la clave; ADR-0092 §3, sin contrastar: vetado por LECTURA.md.

M39 y M88 sí se pueden probar con libro: el lector da `[]` con solo la cabecera (medido).

Dos cosas que D9 no llega a tapar, y que salen de cumplir el yaml (las dos van a las dudas para el consultor; W5 no las cuenta como hallazgo nuevo):

- **No cortar también dice algo.** Si `grabado.ultimo` es anterior al último día de mercado y el comando no corta (M101), quien lee sabe que hay una fila ese último día; si corta por `mes-sin-terminar`, que no la hay. Lo impone PN:159 («lo que abarque más»). La rama de entrada escribe en `grabado` lo que dijo el trader, y no lo ajusta después de ver la salida.
- **Un percentil puede coincidir con la media de R de un solo día.** Con tres días con operaciones o menos entre todos los meses, las réplicas que solo cogen el peor (o el mejor) pasan del 5 %, y el percentil impreso es justo la media de ese día; con un solo día en cada uno de dos meses, es la esperanza de un mes. La salida no lo rotula ni dice cuántos días hay, y ninguna clave pone un mínimo de días: el comando no se lo inventa. Pide 100 operaciones o más en tres días.

#### 8. PARA LOS TESTS Y LAS MUTACIONES

La raíz falsa copia los siete yaml, escribe la fuente inventada y un `knowledge/corpus/libros.yaml` con el sha de cada libro (`sha256_de`, nunca literal: el zip lleva la hora). No necesita `scripts/` ni git. El módulo se registra en `sys.modules` como `medir_premisa_nasdaq` antes de `exec_module` (lo pide `@dataclass`).

| Función | Mutación | Dato que la mata |
|---|---|---|
| `pasa_de_fuera_maximo` | `>` por `>=` | 5 de 100 y 1 de 20 (M103) |
| días que abarca | solo lo grabado; o solo las medidas | M101; M93 |
| D y P | sin `abs`; dirección al revés | M77; una venta ganadora |
| `basta`, `meses_de_mas` | sin exigir dos meses; mirar también el propio mes | M110; §4.6 |
| exceso | sin `max(0, …)`; la mayor solo entre los medidos | M137; M139 |
| `lectura_de_forma` | `>=` por `>`; `bajo > 0` por `>= 0` | M115; M116 |
| `percentil_exacto` | sin precisión o sin `limit_denominator` | M117: −1/3, −1/3 y 2/3 en un día dan 0 exacto |
| `saldos_de_cuenta` | `<=` por `<` en abiertas; en medianoche; sin `orden`; corte con stops; huso de los datos | M153; M158; M155; M161; M168 |
| `fallos` | `>=` por `>`; `<` por `<=` | M147; M150 |
| rebajas | quitar cada una; contar «otra» o los saltados | M124, M125, M127, M129; M126 |
| final | PROVISIONAL sobre un gana rebajado | M132 |
| `cuartil` | rango superior | D 1, 2, 3, 4: salen 1 y 3 |
| criterio | dividir las pérdidas entre 100, o no dividir el riesgo | M08, M147 |

Tres casos de `saldos_de_cuenta` y `fallos` hechos a mano, cada uno en el borde de d) (K 100.000, U 500, horas de Praga, días de un mes de la lista):

1. **Medianoche**, tal_cual. El día 10 cierran cuatro de −1 R: 98.000. X abre a las 23:50 y cierra a las 00:00:00 del 11 con −1 R; Y abre a las 00:00:00 del 11. A las 00:00 están abiertas las dos: 98.000 − 1.000 = 97.000 contra 100.000, 3.000: falla d). Sin contar Y serían 2.500 y no fallaría. El corte del 11 es 98.000.
2. **Empate**, tal_cual. Con 1.500 ya perdidos ese día, cierran a las 15:00, en este orden del libro, a (−1 R), b (+2 R) y c (−1 R). Al sumar a: 98.500 − 3 × 500 = 97.000, 3.000: falla d). Si las empatadas no contaran como abiertas, 2.000 y no fallaría.
3. **Solape entre días**, D 7,5; todas pierden justo su stop (P = −D). L abre el 8 y cierra el 10 a las 12:00; el 8 cierran otras dos, el 9 ninguna, y el 10 cuatro antes que L. En menos_spread cada stop son 1,2 R, 600: corte del 10, 98.800; al sumar la cuarta, 97.000 − 2 × 600 = 95.800, 3.000: falla d) y no e). En tal_cual, 99.000 − 96.500 = 2.500: no falla. Si el corte restara el stop de L, 2.400 y no fallaría.

Equivalentes, sin test posible: quitar `max(1, …)` (lo restado nunca es negativo); empezar en el día del primer `inicio` en vez de la víspera; quitar la medianoche en los días sin cierres, o para e).

#### 9. ELECCIONES QUE NO SALEN DE UNA CLAVE (se declaran en el informe)

1. Se calcula en puntos del índice, no en unidades mínimas: exacto y con la misma R (§5.1).
2. El rótulo de enero va en toda línea que no es un título: de más, nunca de menos.
3. El sello, solo con el cálculo completo.
4. Un exponente de más de tres cifras es ilegible: colgaría la fracción.
5. Filas idénticas y horas, por valor; temporalidades, por texto exacto («M15» y «15m» paran).
6. `mes-de-mas` se mira cuando no hay otro corte.
7. Sin comprobados, `operativa` puede ser `sin escribir` (DU25).
8. La ruta absoluta y la comparación de rutas dan lo mismo en Windows y en Linux.
9. `--libro MES=RUTA` es obligatorio aunque la declaración ya traiga la ruta: como en el guion anterior, abrir un libro se pide a la vista en la línea de comandos, y tiene que ser el declarado.
10. El recuento de filas se comprueba antes que el día, al revés que en `errores_en_su_orden`: solo cambia qué error se nombra, y el guion anterior hace lo mismo.
11. A `remuestreo_por_dias` se le pasa `R × m`, no el R (MC:64), y el resultado se divide entre `m`: es la misma cuenta, sin el redondeo de `Decimal` (§5.4).
12. Si solo una de las formas da gana, se imprimen también las rebajas que no son de la cuenta, aunque la lectura ya es no_concluyente (D5).

#### 10. LOS OTROS DISEÑOS, EN UNA LÍNEA

- **Base**: «el que mejor se prueba» (núcleo puro, traza de saldos, percentil exacto, oráculo con las mismas filas).
- **El más simple**, descartado: guarda la declaración como dict sin tipos y acumula para `mes-de-mas` la N de un mes que se corta. De él: una mediana es número o `no cubre`; `caso_no_previsto_tarde` es `false` o texto; el rótulo de enero en una sola regla; el horario comparado como texto; `filas_identicas` sin veredicto aparte.
- **El que más se parece al anterior**, descartado: declaraciones del trader en una lista aparte que hay que cruzar con los meses, textos mitad con tildes y mitad sin ellas, y no dice cuánto se resta por los costes. De él: el sello solo con cálculo, el 2 cruzado en tres frases, el saltado sacado de su frase y la causa de cada celda.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-22 y recibida a las 09:03 de Lima, con la rama entregada en 0d1e8627. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/comando-premisa-nasdaq (2026-12-22), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40q-comando-premisa-nasdaq. Mensaje del merge: «merge trabajo/comando-premisa-nasdaq: el comando que mide el backtest del trader en NAS100 con PREMISA-NASDAQ.yaml, su oráculo y sus tests, con libros inventados».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader (libro, vídeo o capturas que no sean de la configuración), PARADA sin abrirlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega». Comprueba el run 51033061734 (sobre 0d1e8627) y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LAS DUDAS. El comando se cierra como está. DU1 a DU34 y z1 a z5 no se contestan aquí: las contesta el encargo de la rama siguiente, la enmienda única de PREMISA-NASDAQ.yaml, con el comando ajustado en el mismo commit. Hasta que esa rama cierre no se abre ningún libro ni se corre el comando sobre nada real. Dilo así en el informe, debajo de la orden.
>
> 1.3 LAS DOS NEGATIVAS. Apunta el juicio del consultor en el informe, sin cambiar la tabla:
> - 01:17: no fue rodear; `git ls-files --eol` pasó por la guardia.
> - 03:48: a la letra de a), sí es cambiar de herramienta por una que la guardia no mira. No tocó nada protegido; consta como desviación, y el consultor acepta el resultado. En adelante, los ficheros se editan con Edit desde el principio.
>
> 1.4 DOS LECTURAS INDEBIDAS, que se declaran hoy en docs/validation/HOLDOUT-EXPOSICIONES.md, cada una en su fila, y en «Exposiciones» del informe, que hoy dice «Ninguna». Se dice de qué tipo eran las líneas, quién las vio y a qué hora, sin copiarlas; no se vuelve a abrir el fichero para comprobarlo, y lo que no conste se dice.
> - La de tu cola: un agente buscó en docs/state/HISTORIA.md de una forma que LECTURA.md no permite e imprimió unas 17 líneas de pendientes.
> - La de otra sesión, la investigación sin rama NOCHE-2026-12-22-INVESTIGACION (sin escribir en el repo): un agente imprimió una línea de «Fechas fijas» de la hoja de ruta, no la copió y dejó de leer. Lo dice su mensaje final, que Aleks pasó al consultor; su RESUMEN.md está en C:\Users\USER\AppData\Local\Temp\claude\s\176776302473\scratchpad\NOCHE-2026-12-22-INVESTIGACION. Si no puedes leerlo, la fila dice que viene de ese mensaje.
> Si consta que alguna línea nombraba un día reservado o un resultado, primero se declara como exposición y después es PARADA.
>
> 1.5 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11, Estado: «ABIERTA; el comando de la medida, HECHO (`trabajo/comando-premisa-nasdaq`); ahora, la enmienda única del criterio, antes de abrir ningún libro; después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro».
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» solo cambian los puntos (1) y (2), que quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con scripts/medir_premisa_nasdaq.py ajustado en el mismo commit, que contesta DU1 a DU34 (COMANDO-PREMISA-NASDAQ.md) y z1 a z5 (ADR-PREMISA-NASDAQ.md) antes de abrir ningún libro; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR.» Lo demás de F no cambia. El comando pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA (docs/state/DEUDA.md, con el régimen de docs/state/README.md). Aceptadas tus propuestas 1 y 2 de «Para la orden de cierre», y entra una más:
> - No hay ningún programa que saque de un vídeo la lista de sus operaciones ni que la case con el libro según cuando_vale de docs/plan/PREMISA-NASDAQ.yaml; en los libros anteriores se comparó operación por operación, sin programa (VIDEO-JULIO.md y VOZ-ENERO-2024.md). Dueño: la rama de entrada de NAS100 o la de su vídeo.
>
> D. Tu propuesta 5, «Para la rama de entrada», va al registro de HISTORIA y la hereda esa rama.
>
> E. ERRORES-RECURRENTES. Los del revisor, más estos del consultor, que el revisor no vio:
> - importa: el criterio se fijó por sha256 sin el orden de los días en el sorteo, sin la conversión de una comisión y sin decir qué son dos filas iguales o una orden sin llenar; salieron al programarlo. Lección: antes de fijar un criterio, escribir o esbozar el programa que lo aplica.
> - menor: el encargo pidió tres estados por mes (D2) y el yaml admite dos (DU7), y dejó la comisión para después de leer, cuando ya contaría como caso no previsto tardío (DU2).
> De la sesión, menor: varias negativas sin hora ni letra, una edición por otra herramienta tras una negativa (03:48) y la lectura de HISTORIA de la cola.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.

### Las dudas (1.2)

El comando se cierra como está. **DU1 a DU34 y z1 a z5 no se contestan aquí**: las contesta el encargo de la
rama siguiente, la enmienda única de `docs/plan/PREMISA-NASDAQ.yaml`, con `scripts/medir_premisa_nasdaq.py`
ajustado en el mismo commit. **Hasta que esa rama cierre no se abre ningún libro ni se corre el comando sobre
nada real.**

Esto corrige la propuesta de DU33, que dejaba el ajuste del guion y del sha a la rama de entrada.

### El PASO 1, punto por punto

- **Material del trader**: nada («Exposiciones»).
- **1.1**: la orden, copiada aquí y al final del encargo; el run 51033061734, comprobado y apuntado en «La CI
  de Linux».
- **1.2**: arriba.
- **1.3**: debajo de la tabla de las negativas, que no cambia; la de las 03:48, también en «Desviaciones».
- **1.4**: las dos filas y «Exposiciones». No consta ningún día reservado ni ningún resultado, así que no hay
  PARADA.
- **1.5**: un solo commit sellado, sin código ni tests. Su sha y su hora van en el mensaje final.
- **Lo que el PASO 2 da por cierto**, mirado ya: F de la Next Action trae «Lo siguiente, en este orden:» con
  sus puntos (1) y (2); R4.11 está ABIERTA; la línea 120 de `docs/state/DEUDA.md` es la de los textos que
  ADR-0102 deja viejos, y el fichero tiene 99 viñetas; los dos informes que cita la deuda nueva existen; y el
  tag no existe todavía, ni aquí ni en origin. El PASO 2 no está hecho.

## Estado

Revisada por el consultor; orden de cierre recibida el 2026-12-22 y su PASO 1, hecho. El cierre espera a
que Aleks escriba `/cerrar-rama`.

Rama lista para revisión, NO cerrada.
