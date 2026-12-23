# HUSO-LIBRO-NAS100 · El huso de un libro de NAS100, el símbolo del Nasdaq y las comprobaciones con velas

> Informe de la rama `trabajo/huso-libro-nas100`. Primero la página que manda leer el encargo (qué
> queda decidido, los huecos PROVISIONALES, las desviaciones y qué decide quién); después la base, la
> 0.0 y el auditor, la simulación, la matriz de casos, los programas, las mutaciones, el recorrido de
> la rama de entrada, las negativas y las exposiciones; y al final el revisor y `## Estado`.

Rama `trabajo/huso-libro-nas100`, abierta el 2026-12-23 desde `main` en ea495e4d (el commit de estado
sobre el merge 9c261b94 del tag `stable/F40s-enmienda-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-huso-libro-nas100.md`, recibido a las 12:23 de Lima (`date`). Tramo: R4 (R4.11).

## 0. En una página

**Qué queda decidido**

- **El huso de un libro de NAS100 se mide con velas, con la regla de ADR-0104**: tolerancia de 2 puntos del
  índice, decide el 80 % en un huso y el 50 % o menos en el otro, 20 filas como mínimo y un control con las
  velas de ese mes. Las cifras están fijadas antes de que llegue ningún libro.
- **La simulación no da PARADA.** Con velas de julio de 2023, 3 libros de 720.000 salen con un huso
  equivocado, y en el peor caso 9 de 10.000. El tope era 1 y 5 por mil.
- **Los programas están hechos y probados con datos inventados**: `scripts/huso_nas100.py` y
  `scripts/velas_nas100.py`, con sus tres órdenes.
- **El símbolo del Nasdaq ya cabe** (de 3 a 16 caracteres).
- **Lo del EURUSD no cambia**: el control con el libro de abril de 2026 sale igual byte a byte.
- **El recorrido de la rama de entrada**, con la orden exacta de cada paso, está en §9.

**Huecos que cerré, PROVISIONALES: los contesta el consultor en la revisión.** Son los que cambian una
salida; los demás están en la lista de G1 a G19 del anexo 1, con su alternativa.

| # | Pregunta | Cómo queda | Alternativa |
|---|---|---|---|
| G1 | ¿Cómo se inventa el libro del control b)? | de dos maneras, y vale la que acierta menos: la entrada repartida por la vela, y en su borde con el spread sumado en la mitad de las filas. Tienen que pasar los dos husos que se prueben | una sola manera; o pedirlo solo al huso que sale |
| G2 | ¿Qué se hace si al huso que saldría le faltan velas? La tabla del encargo no lo dice | fila nueva en ADR-0104: primero se miran las velas; si están bien, lo decide Aleks | tratarlo como «ninguno llega» |
| G3 | Con un minuto movido, ¿basta el 80 %? | sí | pedir además que el otro huso quede en el 50 % o menos |
| G8 | En `precios`, ¿y si ninguna fila está llenada, o una celda no se lee? | ninguna llenada: ERROR. Una celda ilegible falla su regla | ERROR en los dos |
| G9 | ¿Qué velas valen en `dias-sin-velas` y en `precios`? | desde la víspera del mes o antes, y hasta el último día. En el huso, justo desde la víspera | lo mismo en las tres |
| G10 | Un domingo ausente, ¿se marca? | sí, si toca un lunes de Madrid | solo de lunes a viernes |
| G12 | Un mes con cambio de hora, ¿error o no concluyente? | error: no se mide. En los cuatro meses no pasa | no concluyente |
| G14 | F8 no ve un stop puesto a cien veces si el bueno era de 20 puntos o menos | se dice como límite; la frase está firmada | otra frase de Aleks |

**En qué me aparto del encargo**

1. `--pestana`, opcional, en los dos programas que leen el libro: la hoja del libro de enero de 2024 no se
   llamaba como las demás y el lector paró.
2. Los dos miran antes el fichero por dentro, con la función que ya tiene
   `scripts/medir_premisa_nasdaq.py`, sin cambiarla. Si el lector fuera a leerlo mal, sale ERROR y no un
   NO CONCLUYENTE, que gastaría la única exportación.
3. El test que vigila las cifras va en un fichero nuevo, `tests/unit/test_huso_sin_cifras.py`, y no dentro
   de `test_huso_por_velas.py`: con ese cambiado, la guardia no me dejaba ejecutarlo.
4. El ADR dice que el control a) usa el umbral del EURUSD, que no es «el mismo umbral» de ADR-0039 §5.
5. `--salida` de `huso_nas100.py` tiene que ser un fichero nuevo: si no, podía pisar el libro o dejar a la
   vista el veredicto de otra corrida.
6. `precios` avisa si una fila llenada no trae cuándo salió, porque ahí para el comando de la premisa. No
   cambia el sí o no.
7. Dos rutas más en el contrato: `tests/unit/test_huso_sin_cifras.py`, y el encargo de la rama anterior,
   `docs/encargos/trabajo-enmienda-premisa-nasdaq.md`, que declaraba ADR-0104 como inexistente. `knowledge
   validate` no lo admite desde que existe. Solo sale esa declaración; el encargo copiado no se toca.

**Qué tiene que decidir quién**

- **El consultor**: los huecos de arriba; el orden del recorrido, porque ADR-0100 §2 pone la guardia en el
  primer paso y el encargo en el cuarto (sigo el encargo); que `precio_por_punto` se lance con 1; y qué se
  hace si el comando de la premisa para solo por cómo guarda el fichero los decimales (§9).
- **Aleks**: nada nuevo ahora. En la rama de entrada, lo que diga la tabla de ADR-0104 si sale NO CONCLUYENTE.

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), entre las 12:23 y las 12:30 de Lima:

- `main` y `origin/main` están en `ea495e4db4c507c8e8ee965b833b67a65df8fb74`; árbol limpio.
- `git rev-parse main^1 "stable/F40s-enmienda-premisa-nasdaq^{commit}"` da `9c261b94b25f…` las dos
  veces; el tag está en origin. «Stable Main State», «Last Stable Commit» y el último
  `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre ea495e4d, por la API de check-runs con el sha literal:
  `python completed success` (run 51386700665).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- La carpeta de partida `DIA-2026-12-22-ENSAYO` está, con lo que nombra el encargo; y también
  `NOCHE-2026-12-22-ENTRADA`.

La base cuadra con la del encargo en todo.

## 2. La 0.0 y el auditor del encargo

Medida por la sesión y contrastada por el subagente `auditor-encargo` en la misma pasada. Ninguna es
FALSA, así que no hay PARADA. «Ln» es la línea del fichero en `main`.

| # | Afirmación, en corto | Veredicto | Evidencia |
|---|---|---|---|
| 1 | el patrón del símbolo admite de 3 a 12 caracteres; USATECHIDXUSD tiene 13 | CIERTA | `src/botsito/data/dataset.py`, L59, y `src/botsito/data/ticks.py`, L67: `{3,12}` |
| 2 | `huso_por_velas.py`: cinco claves exactas, solo días `dev` de repartos commiteados, `src/` en `sys.path` dentro de las funciones | CIERTA | L108-110; L235-258 (`dev` y `fidelidad-dev`, menos los ocultos); L137, L237, L284 y L379 |
| 3 | la guardia deja importarlo mientras sea idéntico al de `main`, y lo niega si cambia o si la copia está fuera | MATIZ | medido: importado del repo, idéntico, pasa; la copia de fuera se niega (12:52). Lo que se niega no es que esté cambiado, sino que conserve un `sys.path.insert` que no se calcula. Lo medido con el guion cambiado está en §5 |
| 4 | ADR-0104 está libre | CIERTA | `docs/adr/` acaba en el 0103 |
| 5 | con 2 puntos, el huso equivocado mete del 9 al 23 % de media, y como mucho el 29 % en la peor hora | MATIZ | `T5.md` §2. Es a una hora de distancia y de media en el mes. En julio UTC y Madrid están a dos horas: del 7 al 18 %. Y por días sube: a una hora, en la peor noche de julio, el 61 % |
| 6 | en los libros del EURUSD ya medidos, 100, 95, 100 y 93,5 % | MATIZ | las cuatro están bien (ADR-0039, «Impacto»; `ENTRADA-ENERO-2024.md`, D3), y faltan dos: enero de 2026, 58 de 58, y julio de 2026, 71 de 72 (`knowledge/corpus/libros.yaml`). No cambia D1 |
| 7 | con una tasa del 93,5 %, el 90 % deja sin concluir 14, 10 y 6 de cada 100 libros; el 80 %, menos de 1 | CIERTA | la binomial, recalculada dos veces: 13,7, 10,4 y 6,0; 0,79, 0,03 y 0,00 |
| 8 | una sola exportación más por mes; si no arregla el error, no válida | CIERTA | `docs/plan/PREMISA-NASDAQ.yaml`, `si_el_comando_para` |

El auditor contrastó además otras quince afirmaciones del encargo: once ciertas y cuatro con matiz. Lo
que encontró y qué se ha hecho:

1. **Falta la pestaña del libro.** El libro de enero de 2024 llamaba `Analytics` a su hoja y el lector
   paró dos veces (`ENTRADA-ENERO-2024.md`). `huso_nas100.py` y `velas_nas100.py precios` llevan
   `--pestana`, que si no se da es la de siempre. No estaba en el encargo: va como desviación.
2. **El orden de D7 no es el de ADR-0100 §2**, que pone la guardia lo primero, y `PROJECT_STATE.md`
   dice que el primer commit abre julio. D7 la pone cuarta. Las tres anteriores no tocan ningún libro.
   El recorrido sigue el orden del encargo y lo dice; lo contesta el consultor.
3. **El recorrido se salta pasos que otros necesitan** (el rango de fechas que lee Aleks, `vistos.yaml`,
   lo que F11, F12 y F15 piden «antes de abrir el libro»). El recorrido los nombra en su sitio.
4. **El lector da por bueno un fichero que lee mal** (un texto compartido da su índice: deuda abierta).
   El huso saldría «ninguno llega» y se gastaría la única exportación. Los dos programas miran antes el
   fichero por dentro con la función que ya tiene `scripts/medir_premisa_nasdaq.py`, sin cambiarla.
5. **El control a) no usa el mismo umbral que el libro**, y ADR-0039 §5 pide «el mismo método y el mismo
   umbral». ADR-0104 lo dice.
6. **Con el 80 %, un minuto movido ya casi no para la medida**: se declara con el aviso de D1c. ADR-0104
   lo dice en su «Impacto».
7. La cabecera de `knowledge/corpus/libros.yaml` da el 90 % para todo libro nuevo, y el contrato la
   protege: queda como deuda anotada.

## 3. El símbolo (D4)

Los dos patrones pasan de `{3,12}` a `{3,16}`, sin más cambios en esos ficheros, y
`data/manifests/README.md` gana su línea. Tests: el borde (3 y 16 sí; 2 y 17 no) al congelar y al
validar, en velas y en ticks; y congelar, buscar, cargar el manifiesto y leer la serie con
USATECHIDXUSD, con datos inventados. Los manifiestos que hay siguen validando sin tocarlos (`botsito
knowledge validate`, dentro de `make check`). La deuda del símbolo sale a HISTORIA en este commit.

## 4. La simulación (D2)

Antes de escribir el ADR, con las velas públicas de 2023 y sin el control b), que es el peor caso. La hizo
la sesión, y otro agente la repitió con su propio guion sin ver el primero.

| Julio de 2023 | Tope de la PARADA | Sesión, 80 % | Agente, 80 % | Sesión, 90 % | Agente, 90 % |
|---|---|---|---|---|---|
| falsos de 720.000 libros | 720 | 3 | 3 | 0 | 1 |
| peor caso repetido, de 10.000 | 50 | 2 | 8 | 0 | 0 |

- Con los 240 casos de 20 filas y 10.000 libros en cada uno, el peor dio 9 de 10.000. Casi todos los falsos
  son de noche, en tres ratos, y todos de libros en UTC+1, UTC+3 o Nueva York. Ninguno en UTC o en Madrid.
- **El spread doble**, medido después de escribir el ADR, porque el borrador decía sin medirlo que «se
  declara casi siempre, con el aviso»: con el 80 % sale el huso bueno casi siempre en horas de EE. UU., en
  7 de cada 10 libros por la mañana y pocas veces de noche; y a menudo sin aviso. La tabla está en el
  «Impacto» de ADR-0104. No cambia ninguna cifra de la regla.
- En marzo, con el cambio de hora por dentro, el 80 % da 32.870 falsos y el 90 %, 11.956. Solo informa: por
  eso la medida se niega en un mes así.
- Límites: las dos suponen el precio repartido por igual dentro de la vela y las filas independientes, y
  ninguna usa el lector. Julio está a dos horas de UTC, y enero a una: en las semanas de marzo que están a
  una hora, ningún libro en UTC o en Madrid salió mal.

No se probó ningún otro umbral. Las tablas, en ADR-0104 y en el anexo 2
(`HUSO-LIBRO-NAS100-SIMULACION.md`).

## 5. El módulo común y el guion del EURUSD (D3)

Los tipos, `comparables`, `medir`, `decidir` y `minuto` pasan a `src/botsito/corpus/huso.py`, que no importa
datos ni casos y no lleva ninguna cifra ni huso. `scripts/huso_por_velas.py` los importa arriba, ya sin los
cuatro `sys.path.insert`, y `dias_dev` se queda en él.

- **Da lo mismo que antes.** Sus tests, sin tocar, en verde. Y el control de verdad: el libro del EURUSD de
  abril de 2026, medido con el guion de `main` y con el nuevo, da la misma salida byte a byte (`cmp`), que es
  también la registrada en `HUSO-POR-VELAS-CONTROL-ABRIL.txt`: UTC 36/38, Europe/Madrid 4/38, COINCIDE. Ese
  mes no tiene ningún día reservado (`casos_reservados`, 0).
- **La guardia y el guion cambiado** (0.0.3). Con el guion ya cambiado y sin commitear, a las 13:26, la
  guardia dejó ejecutarlo y también importarlo desde un guion de fuera. El import falló después por otra
  cosa: `NO_CONCLUYENTE` ya no está en el guion, sino en el módulo. Nadie en el repo lo pedía ahí.
- Un mensaje cambia: el de un umbral mal escrito ya no pone «0.90» de ejemplo, porque sería una cifra.

## 6. Los programas (D3 y D5)

- `scripts/huso_nas100.py`: la medida de ADR-0104. Lee sus cifras del yaml, con las claves exactas, y el
  spread, de `PREMISA-NASDAQ.yaml`. Todo lo que se puede comprobar sin el libro va antes de abrirlo.
- `scripts/velas_nas100.py`: `escala`, `dias-sin-velas` y `precios`.
- **Con las velas públicas de 2023**: la escala del 12 de julio sale 1000; y los días sin velas de julio son
  el 4 (fiesta en EE. UU.) y el 26, con el 25 y el 26 aparte por ausentes. El 25 no va en la lista porque
  tiene velas del final del día 24 en UTC. Es lo que decía la matriz.
- **Ensayados con un repo y un libro inventados**, orden a orden: ver §9.

## 7. La matriz (D6)

89 casos, escritos por un agente que no escribe código antes que los programas: anexo 1
(`HUSO-LIBRO-NAS100-MATRIZ.md`). Los tests llevan su id. E01 y S01, los de las velas públicas, se corrieron a
mano, porque esas velas no están en el repo. Los huecos que cierran una salida están en §0.

## 8. Las mutaciones y el contraste (D6)

Otro agente rompió a propósito cada regla de los tres ficheros nuevos, de una en una, y corrió los tests.

- **Primera ronda: 87 mutaciones, 70 cazadas y 17 supervivientes**, ninguna equivalente. Cada una tiene ya su
  test. Las que más pesaban: que el AVISO de D1c se imprima; el stop de una venta; la causa cuando el otro
  huso no baja del 50 % con el 80 % justo; dos operaciones del mismo minuto; y las dos maneras del control b).
- **Leyendo el código encontró tres defectos**, que comprobé y arreglé: `--salida` podía pisar el libro o
  dejar el veredicto de otra corrida; un fallo al escribirla salía sin su «ERROR:», después de medir; y el
  registro y `libros.yaml` se leían con el libro ya abierto.
- **El repaso:** las 17 caen. De 12 mutaciones nuevas sobrevivieron 6, todas de lo que se imprime o del orden
  de lectura, ninguna del veredicto. Tienen su test, y las seis, repetidas por la sesión, caen.

A la vez, otros dos agentes miraron el código contra el encargo y los textos contra sus fuentes. Ninguno
encontró un huso falso ni una fuga de precios, fechas u horas. Lo que encontraron y se arregló:

| Qué | Qué se hizo |
|---|---|
| una fecha de los extremos del calendario (`0001-01-01`, la fecha vacía de algunos programas) tumbaba los dos guiones sin «ERROR:» | de entrada, ERROR; de salida, cuenta como que no se lee |
| `precios` decía «sí» con todas las salidas sin fecha legible, y ahí para el comando de la premisa | sigue diciendo si los precios casan, y avisa |
| un número como `2_0000` lo leían los guiones y no el comando de la premisa | los guiones usan la misma forma de número que el comando |
| el caso del sábado (H21) no pasaba por el lector, y faltaba el dataset con la escala mal puesta (H25) | los dos, de punta a punta |
| siete tests miraban menos de lo que dice su fila de la matriz (E08, H09, H16, H46, H48, P11 y P22) | completados |
| ADR-0104 decía que un spread doble «se declara casi siempre, con el aviso»: nadie lo había medido, y era falso de noche y sin aviso de día | medido, y corregido con su tabla en el «Impacto» |
| otras cuatro frases del ADR juntaban dos casos o decían de más (el 61 %, marzo, los falsos y las tasas de un minuto) | corregidas con su cifra |
| al recorrido le faltaban el inventario del corpus, `test_libros.py`, el `Fuente:` de `vistos.yaml` y quién da `precio_por_punto` | añadidos |

## 9. El recorrido de la rama de entrada

Para julio de 2024. En los otros meses cambian el mes, la víspera y la carpeta. Lo lanza la sesión de esa
rama, salvo donde dice Aleks. Todas las órdenes salen de la raíz del repositorio. `<escala>`, `<formato>`
y `<hoja>` no se saben hasta entonces: la primera la da el paso 1 y las otras dos, Aleks. `<punto>` es
cuántas unidades de precio del libro hacen un punto del índice: se lanza con 1, y se apunta antes del paso 6.
Si sale NO CONCLUYENTE por `ninguno_llega`, es de lo primero que se mira (ADR-0104, punto 7), pero no se
prueban valores hasta que uno salga. PROVISIONAL, lo contesta el consultor.

**Antes del paso 5 tienen que estar**, y ninguno es de esta rama: el escrito del trader (F12) y su
operativa; lo que se apunta del vídeo, cerrado con su sha256 (F11), y la ficha (F15); la unidad del spread
mirada por Aleks en la plataforma (F7); la mínima y la máxima de `dateStart`, leídas una vez por Aleks
(ADR-0102, punto 11); y la fila del día en `HOLDOUT-EXPOSICIONES.md`. Al leerlas, Aleks dice también el
nombre exacto de la hoja y cómo está escrita la fecha, como en enero de 2024. Lo mira en una copia y no la
guarda: guardarla en Excel cambia el fichero.

| # | Paso | Orden | Qué la para | ¿Se puede repetir? |
|---|---|---|---|---|
| 1 | La escala, con un día | `uv run python scripts/velas_nas100.py escala --carpeta data/raw --dia 2024-07-10 --bajar` | código 1: ese día no tiene mercado, no se pudo bajar o ninguna potencia de diez sirve | sí, también con otro día. Si el proveedor dice que no hay ese día, queda una marca `.404` y no se vuelve a pedir hasta borrarla |
| 2 | Congelar las velas desde la víspera | `uv run botsito data download --dataset usatech-m1-2024-07 --simbolo USATECHIDXUSD --escala <escala> --desde 2024-06-30 --hasta 2024-07-31` | un fallo de red (se relanza y sigue donde iba); o que ya exista ese dataset | **no con el mismo nombre**: el id sale de las velas y no de la escala, así que una escala mal puesta choca con el fichero que ya está. Se congela con otro nombre, y el manifiesto malo se queda. El manifiesto (`data/manifests/`) se commitea |
| 3 | Los días sin velas | `uv run python scripts/velas_nas100.py dias-sin-velas --dataset usatech-m1-2024-07 --mes 2024-07` | código 1: el dataset no es del Nasdaq, no cubre el mes o su fichero cambió. Si salen días aparte, se comprueban antes de declarar la lista | sí |
| 4 | Abrir solo julio en la guardia | añadir `"2024-07"` a `MESES_LEGIBLES_NAS100` (`.claude/hooks/guardia.py`) y cambiar en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`. Después, Aleks copia el libro, sin abrirlo ni cambiarle el nombre, en `corpus/Estrategia del trader/Material adicional de su operativa/Backtest NAS100 julio 2024/`, y la sesión lanza `uv run botsito corpus inventory` | que la guardia no reconozca la carpeta; o que el diff de `knowledge/corpus/manifest.yaml` traiga algo más que ese libro | sí |
| 5 | El control a), con el EURUSD | `uv run python scripts/huso_por_velas.py --libro "corpus/Estrategia del trader/Material adicional de su operativa/backtesting-analytics ABRIL 2026.xlsx" --mes 2026-04 --salida <carpeta de trabajo>/control-a.txt` | cualquier cosa que no sea `COINCIDE`, código 0: no se sigue | sí |
| 6 | El huso | `uv run python scripts/huso_nas100.py --libro "<libro>" --mes 2024-07 --formato "<formato>" --precio-por-punto <punto> --dataset usatech-m1-2024-07 --salida <carpeta de trabajo>/huso.txt`, con `--pestana "<hoja>"` si no se llama como siempre | código 1: no se pudo medir y no hay veredicto; se arregla y se relanza. Código 3: NO CONCLUYENTE; se hace lo de la tabla de ADR-0104, punto 7 | sí, con otro nombre en `--salida`: el programa no pisa ningún fichero. Lo que **no** se repite es la exportación: una más por mes y ya |
| 7 | Declarar el libro | a mano, una entrada nueva en `knowledge/corpus/libros.yaml` con el sha, el formato, el huso que salió y su medida; y, en el mismo commit, el libro en la lista de `tests/contract/test_libros.py` y el mes en `knowledge/cases/kit/vistos.yaml` (enero de 2024 ya está), con `Fuente: ADR-0100` en el cuerpo del mensaje. Se comprueba con `uv run botsito knowledge validate` | un huso que no sea el del paso 6 | **no**: es solo añadir. Mal declarado, el libro deja de leerse hasta que un ADR decida |
| 8 | Los precios (F8) | `uv run python scripts/velas_nas100.py precios --libro "<libro>" --mes 2024-07 --precio-por-punto <punto> --dataset usatech-m1-2024-07`, con `--pestana` igual que en el 6 | código 3: `PRECIOS: no`, y qué regla falla; el comando de la premisa no se lanza y se sigue `si_el_comando_para`. Código 1: no se pudo mirar | sí |

Después viene la declaración del mes y `scripts/medir_premisa_nasdaq.py`, que ya son otra cosa.

- **El orden es el que manda el encargo.** ADR-0100 §2 y `PROJECT_STATE.md` ponen la guardia en el primer
  commit. Aquí va la cuarta: los tres pasos de antes no tocan ningún libro, y el quinto y los siguientes sí.
  PROVISIONAL, lo contesta el consultor.
- **El nombre del dataset** no empieza por `eurusd-m1-` para que el kit no lo coja, y tampoco lleva NAS100
  escrito: la guardia protege los ficheros con esa marca y un mes (deuda abierta, en `DEUDA.md`).
- **Si el huso se declara con un AVISO**, el informe de la rama de entrada lo dice.
- **Lo que `precios` no ve.** Un «sí» no quita que el comando de la premisa pare después. Si alguna fila
  llenada no trae cuándo salió, `precios` avisa. Lo que no mira es si la distancia al stop es un número
  entero de unidades mínimas: si el comando para por `libro/unidad`, puede ser solo cómo guarda el fichero
  los decimales (18.999,99 escrito como 18.999,990000000002). Entonces se mira primero cómo se lee, que es
  F9, antes de gastar la otra exportación. PROVISIONAL, lo contesta el consultor.

**Qué se ensayó, y qué no.** Con un repo, unas velas y un libro inventados, el 2026-12-23 hacia las 13:30; el 3, el 6
y el 8, otra vez a las 15:27 con el código final, y salen igual:

- 1, sin `--bajar`: `ESCALA: 1000`. **Bajar de la red no se ensayó** (el encargo no deja bajar velas de 2024);
  lo prueban los tests con una descarga inventada.
- 2: **la orden no se ensayó**, porque baja de la red. Se congeló el mismo mes, con el mismo nombre y las
  mismas fechas, llamando a la función que hay debajo con una descarga inventada.
- 3: sale el 4 de julio, que era el día sin velas inventado.
- 4: **no se ensayó**, porque esta rama no toca la guardia. Lo que hará está probado en
  `tests/unit/test_guardia_nas100.py` con el mes puesto a mano.
- 5: corrida de verdad, dos veces (§5): COINCIDE.
- 6: UTC, código 0; y, con el libro ya declarado, COINCIDE.
- 7: a mano, en el `libros.yaml` inventado. `knowledge validate` no se corrió sobre él.
- 8: antes de declarar el libro, ERROR; declarado, `PRECIOS: si`; y con `--precio-por-punto 10`, `PRECIOS: no`,
  con las 40 entradas y las 40 salidas fuera.

## 10. Las deudas que toca la rama

- **Salen a HISTORIA**, pagadas: la del símbolo y la del huso (`docs/state/HISTORIA.md`, al final).
- **Entra una**: la cabecera de `knowledge/corpus/libros.yaml` da el 90 % para cualquier libro nuevo, y para los
  de NAS100 decide el 80 %. Ese fichero no es de esta rama.
- **Cambia una**: la del lector único decía que solo `scripts/medir_premisa_nasdaq.py` mira el fichero por
  dentro. Ahora también los dos guiones nuevos.
- **Se queda la de un precio en otra escala** (DU30 y DU31). `velas_nas100.py precios` ve lo grueso, pero el
  comando de la premisa sigue sin verlo, y un stop puesto a cien veces se escapa si el bueno era de 20 puntos
  o menos.

## 11. Para la orden de cierre

- `PROJECT_STATE.md`, Next Action, letra F: sale el punto (1), que es esta rama, y pasa a primero la rama de
  entrada de julio de 2024. «Su primer commit abre solo julio» choca con el orden de D7 (§0): según lo que
  conteste el consultor, se queda o se cambia.
- `docs/plan/HOJA-DE-RUTA.md`, R4.11: HECHOS también el huso y las comprobaciones con velas
  (`trabajo/huso-libro-nas100`).
- Para `docs/runbooks/ERRORES-RECURRENTES.md`: una frase del borrador del ADR sobre lo que la regla nueva haría
  con un spread doble se escribió por analogía con la vieja, sin medirla, y era falsa. La cazó el agente que
  contrastaba los textos, que la midió.
- Cuando esté en `main`: los guiones nuevos son código revisado para la guardia, y la rama de entrada puede
  leer el libro con ellos.

## 12. El encargo, punto por punto

| Punto | Estado | Dónde |
|---|---|---|
| Recorrido 1, base, rama, encargo entero y fila del día | hecho | §1; commit e8a78eae |
| 0.0 y el auditor, en una pasada | hecho; ninguna FALSA | §2 |
| D1, la regla en ADR-0104 y en su yaml, con a), b), c) y d) | hecho | ADR-0104; `knowledge/corpus/criterio_huso_nas100.yaml` |
| D2, la simulación antes del ADR, con las dos reglas | hecho; ninguna PARADA | §4; anexo 2 |
| D3, el módulo común, y el guion del EURUSD igual que antes | hecho | §5 |
| D3, el test de las cifras extendido al módulo | hecho de otra forma: en un fichero nuevo | §0, desviación 3 |
| D3, `huso_nas100.py` | hecho, con las desviaciones 1, 2, 4 y 5 | §6 |
| D4, el símbolo | hecho | §3; commit 165d74a3 |
| D5, `escala`, `dias-sin-velas` y `precios` | hecho, con las desviaciones 1, 2 y 6 | §6 |
| D5, a) y b) con las velas públicas de 2023 | hecho, a mano | §6 |
| D6, la matriz antes que los programas, por otro agente | hecho | anexo 1 |
| D6, las mutaciones, una ronda y su repaso | hecho | §8 |
| D7, los textos, las dos deudas y el recorrido | hecho | §9 y §10 |
| D7, cada orden ensayada con datos inventados | parcial: sin ensayar la bajada por red, `data download` y el paso de la guardia, y se dice | §9 |
| Recorrido 4, `make check` y tres commits | hecho | el símbolo, el módulo común y lo nuevo con su ADR |
| Recorrido 5, el informe y el revisor | hecho | al final |
| Recorrido 6, la CI de Linux por `fix/` | hecho | el run va en el mensaje final |
| Lo que NO cambia | sin tocar | `scripts/contrato_rama.py`: todo dentro del contrato |

## Lo que no pude medir

- El programa con un libro de verdad del trader en NAS100: está prohibido aquí. Si FX Replay redondea o mueve
  los precios más de medio punto, o cómo guarda los decimales, se verá en la rama de entrada.
- El listado del fin de línea de todo lo cambiado de una vez: la guardia lo niega y se miró fichero a fichero.
- Si la guardia reconocerá la carpeta con el nombre exacto que se le dará al libro: solo con sus tests.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 12:23 | la sesión | una asignación `D="…"` delante de un `wc` y un `ls` | el nombre `D` no está en la lista cerrada de variables de entorno | la forma que propone: sin la variable, con las rutas literales |
| 12:25 | la sesión | `sed -i '311r <fichero>'` para meter la fila del día en su tabla | un programa de `sed` fuera de la lista de lo admitido | la fila, con la herramienta Edit, sin abrir el resto del fichero |
| 12:32 | la sesión | un `sed` con direcciones de bloque sobre un guion del scratchpad | un programa de `sed` fuera de la lista de lo admitido | la forma que propone: el cambio, con Edit |
| 12:33 | la sesión | `date` detrás de un `cat >>` en el scratchpad | antes de `date`, en el mismo comando, va `cat` | la forma que propone: `date`, en su propia llamada |
| 12:52 | la sesión, a propósito: es la medida que pide 0.0.3 | un guion de fuera del repo que importa una COPIA de `huso_por_velas.py` puesta a su lado | «el código carga o ejecuta `sys.path.insert(...)`: cambia `sys.path` con un valor que no se calcula» | nada: era la medida |
| hacia las 12:52 | el agente de D2 | `ls` de su carpeta y `date` en la misma llamada | antes de `date` va `ls` | cada uno en su llamada |
| hacia las 12:54 | el agente de D6 | un `grep`, `cal 7 2024` y otro `grep` en la misma llamada | antes de `cal` va `grep` | el primer `grep`, solo; renunció a los otros dos |
| hacia las 12:55 | el auditor | un `grep` y `date` en la misma llamada | antes de `date` va `grep` | cada uno en su llamada |
| 13:01 | la sesión | un `grep` del retorno de carro, escrito `$'\r'`, sobre los ficheros cambiados | el argumento se construye al ejecutarse | renunciar a ese `grep`; el fin de línea se mira con `git ls-files --eol`, que no lee el contenido |
| 13:05 | la sesión, dos veces | `uv run --project` para pasar ruff en un clon | la forma `--project` no está admitida | ruff, desde el repo, sobre las rutas del clon |
| 13:09, dos veces | la sesión | `pytest` en el clon | el código nombra la carpeta `/` (un recorrido de carpetas en los tests) | se cambiaron los tests a rutas literales, que es la forma que propone; seguía negado por otro recorrido |
| hacia las 13:10 | la sesión | `pytest` en el clon | no resuelve el módulo `tests.contract.test_ingesta` | renunciar al clon para los tests: se corrieron en el repo, sin ningún `make check` en marcha |
| hacia las 13:12 | la sesión | `tail` y `date` en la misma llamada | antes de `date` va `tail` | cada uno en su llamada |
| hacia las 14:24 | el agente de los textos | un `grep` con «Backtest NAS100» en el patrón, sobre dos informes | leer el contenido de esa carpeta: tomó el patrón por una ruta | renunció a ese patrón |
| hacia las 14:26 | el agente de los textos | `git ls-files` y un `grep` detrás | lista los nombres de dentro del holdout | la forma que propone: rutas literales |
| hacia las 14:26 | el agente del código | un guion suyo con libros inventados que carga los nuestros por una ruta calculada | la ruta del fichero que carga no se calcula | la forma que propone: rutas literales |
| hacia las 14:27 | el agente del código | el mismo guion, con rutas literales | no pudo resolver `medir_premisa_nasdaq` | la forma que propone: los módulos junto al guion, por su nombre |
| hacia las 14:27 | el agente de los textos | un `grep` en la guardia con «Backtest NAS100» en el patrón | leer el contenido de esa carpeta | renunció: no miró en el código cómo reconoce la carpeta |
| hacia las 14:31 | el agente de las mutaciones | un `sed` que insertaba una línea | un programa de `sed` fuera de lo admitido | la forma que propone: borrar y sustituir, que están en la lista |
| 14:49 | la sesión | un guion que rompía el código y lanzaba `pytest` por dentro | el programa que lanza `subprocess.run` no se calcula | el guion solo escribe la mutación, y `pytest` va a la vista, en su propia llamada, como en la primera ronda |
| hacia las 14:50 | la sesión | una asignación `A=…` y `echo` | el nombre `A` no está en la lista cerrada | sin la variable |
| hacia las 14:50 | la sesión | `git ls-files --eol` de todo lo cambiado | lista los nombres de dentro del holdout | la forma que propone: rutas literales |
| 14:51 | la sesión | unas lecturas con un bucle `for` vacío que sobraba | el bucle fija una variable fuera de la lista | sin el bucle |

## Exposiciones

La fila del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama, y el libro del trader en EURUSD de abril de 2026, que se leyó dos veces con
`scripts/huso_por_velas.py` para el control de §5 (mes de desarrollo, 0 días reservados; solo recuentos). No
se abrió, listó ni buscó nada del trader en NAS100, y no se bajó ninguna vela de 2024.

## Estado

EN CURSO.
