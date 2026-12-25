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
- **El control del mes tiene un precio, de noche.** Un libro bueno con todas las filas en tres ratos de
  la noche puede no pasar ese control hasta 14 de cada 100 veces, y entonces lo decide Aleks. De día pasa
  siempre (§4).
- **Los programas están hechos y probados con datos inventados**: `scripts/huso_nas100.py` y
  `scripts/velas_nas100.py`, con sus tres órdenes.
- **El símbolo del Nasdaq ya cabe** (de 3 a 16 caracteres).
- **Lo del EURUSD no cambia**: el control con el libro de abril de 2026 sale igual byte a byte.
- **El recorrido de la rama de entrada**, con la orden exacta de cada paso, está en §9.

**Huecos que cerré, PROVISIONALES: los contesta el consultor en la revisión.** Son los que cambian una
salida; los demás están en la lista de G1 a G19 del anexo 1, con su alternativa.

| # | Pregunta | Cómo queda | Alternativa |
|---|---|---|---|
| G1 | ¿Cómo se inventa el libro del control b)? | de dos maneras, y vale la que acierta menos: la entrada repartida por la vela, y en su borde con el spread sumado en la mitad de las filas. Tienen que pasar los dos husos que se prueben | una sola manera; o pedirlo solo al huso que sale. No se midió si así caerían menos libros buenos de noche |
| G2 | ¿Qué se hace si al huso que saldría le faltan velas? La tabla del encargo no lo dice | fila nueva en ADR-0104: primero se miran las velas; si están bien, lo decide Aleks | tratarlo como «ninguno llega» |
| G3 | Con un minuto movido, ¿basta el 80 %? | sí | pedir además que el otro huso quede en el 50 % o menos |
| G8 | En `precios`, ¿y si ninguna fila está llenada, una celda no se lee, o la salida no trae fecha o es de antes de entrar? | ninguna llenada: ERROR. Una celda ilegible falla su regla. Una salida así se mira como si fuera del mes, con aviso | ERROR en todos |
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
   de `test_huso_por_velas.py`. La guardia negó ejecutar el fichero de tests nuevo cuando llevaba ese test
   dentro (13:09, en «Negativas»). Así, además, los tests del guion del EURUSD quedan sin tocar.
4. El ADR dice que el control a) usa el umbral del EURUSD, que no es «el mismo umbral» de ADR-0039 §5.
5. `--salida` de `huso_nas100.py` tiene que ser un fichero nuevo: si no, podía pisar el libro o dejar a la
   vista el veredicto de otra corrida.
6. `precios` avisa si una fila llenada no trae cuándo salió, o dice que salió antes de entrar, porque ahí
   para el comando de la premisa. El precio de esas salidas se mira como si fueran del mes.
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
6. **Con el 80 %, un minuto movido para la medida mucho menos que con el 90 %**: con todas las entradas en su
   vela, de día se declara en 81 a 95 de cada 100 libros, en vez de en 8 a 42. ADR-0104 lo dice en su
   «Impacto». Si además falla alguna entrada, menos: la tabla está en el anexo 2.
7. La cabecera de `knowledge/corpus/libros.yaml` da el 90 % para todo libro nuevo, y el contrato la
   protege: queda como deuda anotada.

## 3. El símbolo (D4)

Los dos patrones pasan de `{3,12}` a `{3,16}`, sin más cambios en esos ficheros, y
`data/manifests/README.md` gana su línea. Tests: el borde (3 y 16 sí; 2 y 17 no) al congelar y al
validar, en velas y en ticks; y congelar, buscar, cargar el manifiesto y leer la serie con
USATECHIDXUSD, con datos inventados. Los manifiestos que hay siguen validando sin tocarlos (`botsito
knowledge validate`, dentro de `make check`). La deuda del símbolo sale a HISTORIA en este commit.

## 4. La simulación (D2)

Antes de escribir el ADR, con las velas públicas de 2023 y sin el control b), que es el peor caso para los
falsos. La hizo la sesión, y otro agente la repitió con su propio guion sin ver el primero.

| Julio de 2023 | Tope de la PARADA | Sesión, 80 % | Agente, 80 % | Sesión, 90 % | Agente, 90 % |
|---|---|---|---|---|---|
| falsos de 720.000 libros | 720 | 3 | 3 | 0 | 1 |
| peor caso repetido, de 10.000 | 50 | 2 | 8 | 0 | 0 |

- Con los 240 casos de 20 filas y 10.000 libros en cada uno, el peor dio 9 de 10.000. Casi todos los falsos
  son de noche, en tres ratos, y todos de libros en UTC+1, UTC+3 o Nueva York. Ninguno en UTC o en Madrid.
- **Con el control b) concluyen menos libros buenos de noche**, medido después por la sesión y por el revisor,
  cada uno con su cuenta y 400 libros por caso. De día pasan todos; de noche con 20 filas sueltas, de 97 a
  100 de cada 100; y de noche en tres ratos, de 86 a 99. Los falsos no suben, porque el control
  solo quita declaraciones. La tabla, en el anexo 2.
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
- `scripts/velas_nas100.py`: `escala`, `dias-sin-velas` y `precios`. Lleva escritas dos cifras, el nivel de
  10.000 a 40.000 (D5a) y la décima parte de F8: son del encargo y de la frase firmada, no del criterio del
  huso, y ningún test vigila que no haya más.
- **Con las velas públicas de 2023**: la escala del 12 de julio sale 1000; y los días sin velas de julio son
  el 4 (fiesta en EE. UU.) y el 26, con el 25 y el 26 aparte por ausentes. El 25 no va en la lista porque
  tiene velas del final del día 24 en UTC. Es lo que decía la matriz.
- **Ensayados con un repo y un libro inventados**, orden a orden: ver §9.

## 7. La matriz (D6)

89 casos, más P23, que se añadió tras el revisor. Los 89, escritos por un agente que no escribe código antes que los programas: anexo 1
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

> **RECUADRO (2026-12-25, `trabajo/enmienda-respuestas-nasdaq`; el cuerpo no se toca).** Donde este recorrido
> dice que la parte de F5 del salto de una hora sigue pendiente, ya no es así: Aleks la contestó el 2026-12-24
> («no se aplica») y está en F5 de `docs/plan/PREMISA-NASDAQ-FRASES.md`, que es la que manda (ADR-0105).

Para julio de 2024. En los otros meses cambian el mes, la víspera y la carpeta. Lo lanza la sesión de esa
rama, salvo donde dice Aleks. Todas las órdenes salen de la raíz del repositorio. `<escala>`, `<formato>`
y `<hoja>` no se saben hasta entonces: la primera la da el paso 1 y las otras dos, Aleks. `<punto>` es
cuántas unidades de precio del libro hacen un punto del índice: se lanza con 1, y se apunta antes del paso 6.
Si sale NO CONCLUYENTE por `ninguno_llega`, es de lo primero que se mira (ADR-0104, punto 7), pero no se
prueban valores hasta que uno salga. PROVISIONAL, lo contesta el consultor.

**Antes del paso 5 tienen que estar**, y ninguno es de esta rama: el escrito del trader (F12) y su
operativa; lo que se apunta del vídeo, cerrado con su sha256 (F11), y la ficha (F15); la unidad del spread
mirada por Aleks en la plataforma (F7); la parte de F5 del salto de una hora, que sigue PENDIENTE de la
respuesta del trader y la firma Aleks antes de abrir el libro; la mínima y la máxima de `dateStart`, leídas una vez por Aleks
(ADR-0102, punto 11); y la fila del día en `HOLDOUT-EXPOSICIONES.md`. Al leerlas, Aleks dice también el
nombre exacto de la hoja y cómo está escrita la fecha, como en enero de 2024. Lo mira en una copia y no la
guarda: guardarla en Excel cambia el fichero.

| # | Paso | Orden | Qué la para | ¿Se puede repetir? |
|---|---|---|---|---|
| 1 | La escala, con un día | `uv run python scripts/velas_nas100.py escala --carpeta data/raw --dia 2024-07-10 --bajar` | código 1: ese día no tiene mercado, no se pudo bajar o ninguna potencia de diez sirve | sí, también con otro día. Si el proveedor dice que no hay ese día, queda una marca `.404` y no se vuelve a pedir hasta borrarla |
| 2 | Congelar las velas desde la víspera | `uv run botsito data download --dataset usatech-m1-2024-07 --simbolo USATECHIDXUSD --escala <escala> --desde 2024-06-30 --hasta 2024-07-31` | un fallo de red (se relanza y sigue donde iba); o que ya exista ese dataset | **no con el mismo nombre**: el id sale de las velas y no de la escala, así que una escala mal puesta choca con el fichero que ya está. Se congela con otro nombre, y el manifiesto malo se queda. El manifiesto (`data/manifests/`) se commitea |
| 3 | Los días sin velas | `uv run python scripts/velas_nas100.py dias-sin-velas --dataset usatech-m1-2024-07 --mes 2024-07` | código 1: el dataset no es del Nasdaq, no cubre el mes o su fichero cambió. Si salen días aparte, se comprueban antes de declarar la lista | sí |
| 4 | Abrir solo julio en la guardia | añadir `"2024-07"` a `MESES_LEGIBLES_NAS100` (`.claude/hooks/guardia.py`) y cambiar en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`. Después, Aleks copia el libro, sin abrirlo ni cambiarle el nombre, en `corpus/Estrategia del trader/Material adicional de su operativa/Backtest NAS100 julio 2024/`, y la sesión lanza `uv run botsito corpus inventory`. En el commit que trae el libro va también el mes en `knowledge/cases/kit/vistos.yaml`, con `Fuente: ADR-0100` en el cuerpo del mensaje: no espera al huso, porque el mes está visto aunque luego caiga (enero de 2024 ya está) | que la guardia no reconozca la carpeta; o que el diff de `knowledge/corpus/manifest.yaml` traiga algo más que ese libro | sí |
| 5 | El control a), con el EURUSD | `uv run python scripts/huso_por_velas.py --libro "corpus/Estrategia del trader/Material adicional de su operativa/backtesting-analytics ABRIL 2026.xlsx" --mes 2026-04 --salida <carpeta de trabajo>/control-a.txt` | cualquier cosa que no sea `COINCIDE`, código 0: no se sigue | sí |
| 6 | El huso | `uv run python scripts/huso_nas100.py --libro "<libro>" --mes 2024-07 --formato "<formato>" --precio-por-punto <punto> --dataset usatech-m1-2024-07 --salida <carpeta de trabajo>/huso.txt`, con `--pestana "<hoja>"` si no se llama como siempre | código 1: no se pudo medir y no hay veredicto; se arregla y se relanza. Código 3: NO CONCLUYENTE; se hace lo de la tabla de ADR-0104, punto 7 | sí, con otro nombre en `--salida`: el programa no pisa ningún fichero. Lo que **no** se repite es la exportación: una más por mes y ya |
| 7 | Declarar el libro | a mano, una entrada nueva en `knowledge/corpus/libros.yaml` con el sha, el formato, el huso que salió y su medida; y, en el mismo commit, el libro en la lista de `tests/contract/test_libros.py`. Se comprueba con `uv run botsito knowledge validate` | un huso que no sea el del paso 6 | **no**: es solo añadir. Mal declarado, el libro deja de leerse hasta que un ADR decida |
| 8 | Los precios (F8) | `uv run python scripts/velas_nas100.py precios --libro "<libro>" --mes 2024-07 --precio-por-punto <punto> --dataset usatech-m1-2024-07`, con `--pestana` igual que en el 6 | código 3: `PRECIOS: no`, y qué regla falla; el comando de la premisa no se lanza y se sigue `si_el_comando_para`. Código 1: no se pudo mirar | sí |

Después viene la declaración del mes y `scripts/medir_premisa_nasdaq.py`, que ya son otra cosa.

- **El orden es el que manda el encargo.** ADR-0100 §2 y `PROJECT_STATE.md` ponen la guardia en el primer
  commit. Aquí va la cuarta: los tres pasos de antes no tocan ningún libro, y el quinto y los siguientes sí.
  PROVISIONAL, lo contesta el consultor.
- **El nombre del dataset** no empieza por `eurusd-m1-` para que el kit no lo coja. La guardia sí lo reconoce
  como del Nasdaq, porque `usatech` es una de sus marcas. Se puede leer porque está bajo `data/`, donde deja
  pasar las velas. Una copia fuera de ahí se niega (deuda abierta, en `DEUDA.md`).
- **Si el huso se declara con un AVISO**, el informe de la rama de entrada lo dice.
- **Dos errores a la vez se compensan**: con las velas congeladas a una escala diez veces mayor y
  `--precio-por-punto 10`, el huso sale con una tolerancia de 20 puntos, y `precios` dice que sí. Por eso
  `<punto>` es 1 y la escala es la del paso 1, sin retocar una para que case la otra.
- **Lo que `precios` no ve.** Un «sí» no quita que el comando de la premisa pare después. Las filas sin fecha
  de entrada o de otro mes no se cuentan en ningún sitio. Si alguna fila llenada no trae cuándo salió,
  `precios` avisa. Tampoco mira si la distancia al stop es un número entero de unidades mínimas: si
  el comando para por `libro/unidad`, puede ser solo cómo guarda el fichero los decimales (18.999,99 escrito como 18.999,990000000002). Entonces se mira primero cómo se lee, que es
  F9, antes de gastar la otra exportación. PROVISIONAL, lo contesta el consultor.

  > **RECUADRO (2026-12-24, `trabajo/conectores-y-decimales`; el cuerpo no se toca).** La regla que faltaba ya está
  > escrita y probada con números inventados. `scripts/medir_premisa_nasdaq.py` (`precio_sin_ruido`) lee la entrada,
  > el stop inicial y la salida como el múltiplo de `unidad_minima` más cercano, si están a una millonésima de ella o
  > menos; si no, tal cual, y para donde paraba. Así, 18.999,990000000002 se lee 18.999,99 y no para. El resultado
  > en USD no se toca. `huso_nas100.py` y `velas_nas100.py` no la usan. Está en
  > `docs/validation/CONECTORES-Y-DECIMALES.md`, §4 y §5.

**Qué se ensayó, y qué no.** Con un repo, unas velas y un libro inventados, el 2026-12-23 hacia las 13:30; el 3, el 6
y el 8, otra vez a las 16:28 con el código final, y salen igual:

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
- El comentario de `scripts/contrato_rama.py` (línea 48) dice que su `sys.path.insert` es «lo mismo que
  huso_por_velas.py», que ya no lo tiene. Ese fichero no es de esta rama.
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
| Recorrido 4, `make check` y los commits | hecho | el símbolo, el módulo común, lo nuevo con su ADR y, aparte, los arreglos del revisor |
| Recorrido 5, el informe y el revisor | hecho | al final |
| Recorrido 6, la CI de Linux por `fix/` | hecho | sobre d1af38a8, el run 51436814906: 5539 passed, 103 skipped y un fallo, el admitido. El del último commit va en el mensaje final |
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
| hacia las 16:02 | el revisor | un `grep` sobre la raíz del repo | leer el contenido de `.` | rutas concretas |
| hacia las 16:04 | el revisor | `PYTHONDONTWRITEBYTECODE=1` delante de `uv run python -` | el nombre no está en la lista cerrada | sin la variable |
| hacia las 16:05 | el revisor | un bucle `for` con `git show` | el bucle fija una variable fuera de la lista | cada `git show`, escrito entero |
| 16:12 a 16:15 | el revisor de los textos, dos veces | `--help` de `botsito data download` y de `botsito corpus inventory` | ese subcomando escribe | leyó los argumentos en `src/botsito/cli.py` |
| 16:12 a 16:15 | el revisor de los textos | un `grep`, un `sed` y `date` en la misma llamada | antes de `date` va `grep` | cada uno en su llamada |
| hacia las 16:14 | el revisor de los arreglos, tres veces | código en línea que importaba los módulos de tests | no pudo resolver `tests.contract.test_ingesta` | renunció a correr los tests nuevos con el código viejo |
| 16:28 | la sesión | un guion del scratchpad que cargaba funciones de otro con `exec` | el código que ejecuta no es literal ni un fichero literal | la forma que propone: sin cargarlo, con las funciones escritas en él |
| hacia las 18:31, en el PASO 1 del cierre | la sesión | un `sed` que metía en este informe la orden de cierre, desde un fichero del scratchpad | un programa de `sed` fuera de la lista de lo admitido | la forma que propone: un guion escrito con Write y ejecutado en otra llamada; deja el resultado en el scratchpad, y de ahí se copió |

## Exposiciones

La fila del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama, y el libro del trader en EURUSD de abril de 2026, que se leyó dos veces con
`scripts/huso_por_velas.py` para el control de §5 (mes de desarrollo, 0 días reservados; solo recuentos). No
se abrió, listó ni buscó nada del trader en NAS100, y no se bajó ninguna vela de 2024.

## Lo que se hizo con los hallazgos del revisor

Primera pasada, las reglas y el código, sobre d1af38a8: 0 bloquea, 1 importa y 5 menores.

| # | Qué | Qué se hizo |
|---|---|---|
| b1, importa | un «sí» falso en `precios`: una salida fechada antes de su entrada contaba como de otro mes | arreglado: no dice de qué mes es, así que su precio se mira y sale el AVISO. Tests con cinco fechas y el libro declarado en los dos husos |
| b2 | `precios` no decía que hay filas que no se cuentan | dicho en su cabecera y en §9 |
| b3 | la escala y `precio_por_punto` mal a la vez se compensan | dicho en §9. No se añade una comprobación, porque sería otra regla de la medida y el encargo no la trae; la puede pedir el consultor |
| b4 | la razón de la desviación 3 no cuadraba con «Negativas» | corregida |
| a1 | dos cifras escritas en `velas_nas100.py` | dicho en §6 |
| a2 | un comentario viejo en `scripts/contrato_rama.py` | apuntado en §11 |
| sin número | `--mes 0001-01` acababa en un traceback | `--mes` solo admite años 20xx |

Pasada sobre esos arreglos: 0 bloquea, 0 importa y 2 menores. El fallo de `precios` está arreglado en los dos
husos. Ocho de los diez casos nuevos fallarían con el código de antes; los otros dos ya salían bien.

| # | Qué | Qué se hizo |
|---|---|---|
| c1 | la regla de la salida anterior a su entrada no estaba en la matriz ni en los huecos | añadida: P23 y G8 del anexo 1, y G8 de §0 |
| c2 | el mensaje de `--mes` no decía por qué no vale 1999-12 | ahora pide un año 20xx |

Segunda pasada, los textos: 0 bloquea, 5 importa y 3 menores.

| # | Qué | Qué se hizo |
|---|---|---|
| b1, importa | la tabla de los libros que concluyen se hizo sin el control b), que de noche tumba libros buenos | medido otra vez por la sesión, con su cuenta: sale lo mismo. Dicho en ADR-0104, en §0 y en §4, con la tabla en el anexo 2 |
| b2, importa | la razón del nombre del dataset era falsa | corregida en §9 |
| b3, importa | `vistos.yaml` iba en el paso 7, tarde | pasa al 4 |
| b4, importa | a «antes del paso 5» le faltaba F5 | añadida |
| b5, importa | «un minuto movido ya casi no para la medida» decía de más | corregida en §2, con la tabla en el anexo 2 |
| b6 | ADR-0104 decía de más sobre un minuto movido de noche | corregido con su cifra |
| b7 | ADR-0104 daba 2 como el peor de una pasada en que fue 1 | corregido: 9 y 1; y 8 y 2 en la repetida |
| b8 | la nota de F8 no se entendía | reescrita |

Última pasada, sobre los arreglos de los textos: 0 bloquea, 0 importa y 5 menores. Los diez arreglos están.
No hay otra pasada: estos no cambian ninguna regla ni el código.

| # | Qué | Qué se hizo |
|---|---|---|
| m1 | el ensayo de las 15:27 era de antes de los arreglos | repetidos el 3, el 6 y el 8 a las 16:28: igual |
| m2 | 81 en el anexo 2 y 82 en ADR-0104 para el mismo 81,5 | 82 en los dos |
| m3 | la pasada repetida usó cinco maneras, no las seis | dicho en ADR-0104 |
| m4 | dos tablas no decían que van sin el control b) | dicho en las dos |
| m5 | P23 no llevaba su id en el test | puesto, y en G8 |
| sin número | las dos cuentas del control b) comparten el sorteo de la sesión | dicho en el anexo 2 |

## El informe del revisor, tal cual

### Informe del revisor · trabajo/huso-libro-nas100 · 2026-12-23 (primera pasada: reglas de la casa y código)

HEAD d1af38a8, base ea495e4d. `LECTURA.md` leído lo primero. No se abrió nada de la lista ni nada de `corpus/` o `data/`.

**En corto:** 0 bloquea, 1 importa, 5 menores. No encontré ningún huso falso con argumentos correctos, ni fugas de precio, fecha, hora o número de fila. Sí encontré un «sí» falso en `precios`.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | menor | `velas_nas100.py` lleva escritos el nivel 10.000-40.000 y la décima parte de F8. Ningún test los vigila y el informe no lo declara. Las cifras las fijan el encargo y F8, así que no rompen la forma ejecutable, pero conviene una línea que lo diga. | `scripts/velas_nas100.py:78-79`; `tests/unit/test_huso_sin_cifras.py:33-37` solo mira `huso.py` y `huso_nas100.py` |
| a2 | menor | El comentario de `scripts/contrato_rama.py` queda viejo: explica su `sys.path.insert` con «lo mismo que huso_por_velas.py», que ya no lo tiene. El fichero está fuera del contrato: basta anotarlo para el cierre. | `scripts/contrato_rama.py:47-49`; `grep -c "sys.path" scripts/huso_por_velas.py` da 0 |

**Comprobado sin hallazgos**
- **Contrato:** `contrato_rama.py` da «28 ficheros dentro del contrato… riesgo alto», y G2 da la fila del día.
- **Sello:** `make-check.log` trae «5637 passed, 6 xfailed», `SELLO … 7fdee4bf…` y un pico de 735 MiB. `git rev-parse HEAD^{tree}` da ese mismo árbol. `git status --short` sale vacío.
- **`state check`:** OK.
- **Tests:** 242 passed en `test_huso_por_velas`, `test_huso_nas100`, `test_velas_nas100`, `test_huso_sin_cifras`, `test_dataset`, `test_ticks` y `test_adr`. También en verde `test_ensayo_marzo` (usa el guion viejo), `test_libros`, `test_deuda`, `test_project_state`, `test_project_state_rutas`, `test_historia` y `test_no_business_literals`. `ruff` limpio.
- **`Fuente:`:** no aplica, nada toca `knowledge/spec/` ni `knowledge/cases/`.
- **Inmutables:** ningún cambio en evidence, feedback, manifiestos `.yaml`, transcripciones ni fotogramas; tampoco en `libros.yaml`. No hay evidencia nueva, así que el punto 10 no aplica.
- **Holdout:** el diff `-U0` trae una sola línea añadida, la de la rama. Coincide con el informe en lo leído (abril de 2026, dos veces).
- **ADR-0104:** `## Estado` empieza por `ACTIVE`. ADR-0039 recibe solo la NOTA. Fila del índice puesta.
- **Informes cerrados:** ninguno cambiado. Sin ambigüedades tocadas ni sitios nuevos con `cita`.
- **DEUDA:** salen las dos pagadas, y su texto está literal en HISTORIA (`29220-29244`).

#### Eje (b) · Encargo (solo D1, D3, D4, D5, D6 y «Qué no cambia»)
Resumen: 0 bloquea, 1 importa, 3 menor. Requisitos: 21 hechos, 1 parcial, 0 no hechos, 1 hecho de otra forma.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | D1a: 80 % y 50 % | Hecho | `criterio_huso_nas100.yaml:15-16`; bordes H26, H27 y H28 |
| 2 | D1b: sin llenar por `avgClosePrice` vacía o 0, sin mirar `dateEnd` ni el USD | Hecho | `huso_nas100.py:87`, `270-272` |
| 3 | D1c: diagnóstico siempre, y avisos | Hecho | `huso_nas100.py:462-474`, `559-572` |
| 4 | D1d: 2 puntos, dos husos, 20 filas, negarse si cambia la distancia, tope de filas sin vela con su clave | Hecho | yaml `9-29`; `huso_nas100.py:249-260`, `446-451` |
| 5 | D3: módulo común sin `data` ni `cases`, sin cifras ni husos | Hecho | imports de `huso.py:9-17`; `test_huso_sin_cifras.py` |
| 6 | D3: `comparables`, `minuto`, `medir` y `decidir`, sin cambiar | Hecho | las líneas 147-232 del guion de `main` están todas, en orden, en el módulo (el `diff` no da ninguna `<`) |
| 7 | D3: import arriba, fuera los cuatro `sys.path.insert`, `dias_dev` se queda | Hecho | `huso_por_velas.py:45-72`, `117` |
| 8 | D3: sus tests, sin cambiar | Hecho | `test_huso_por_velas.py` no está en el diff y pasa |
| 9 | D3: el test de las cifras, extendido al módulo | Hecho de otra forma, declarado | fichero nuevo; desviación 3 (ver b4) |
| 10 | D3: claves exactas, dataset justo desde la víspera, todos los días, spread de la premisa, no escribe en `libros.yaml` | Hecho | `huso_nas100.py:124-195`, `212-218`, `238-241`, `303-305`; H03, H04, H08 y H48 |
| 11 | D4: los dos patrones hasta 16, borde, congelar y cargar USATECHIDXUSD, línea del README | Hecho | `dataset.py:59`, `ticks.py:67`; tests |
| 12 | D5a: escala (carpeta, `--bajar`, sin manifiesto, para si no hay una) | Hecho | `velas_nas100.py:85-119`; E02 a E09 |
| 13 | D5b: días sin velas, ausentes aparte, para si no cubre el mes | Hecho | `velas_nas100.py:123-150`; S02 a S10 |
| 14 | D5c: las tres reglas, recuentos, sin precio, fecha ni fila | **Parcial** | `velas_nas100.py:163-226`; ver b1 |
| 15 | D6: matriz, y cada caso con su test | Hecho | contrastados los ids; E01 y S01 van a mano, y se dice |
| 16-23 | «Qué no cambia»: yaml de la premisa, su comando, su oráculo, sus tests, `criterio_huso.yaml`, spec, guardia y `libros.yaml` | Hecho (8) | ninguno sale en `git diff --name-status main...HEAD` |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | **importa** | **«Sí» falso en `precios`: una salida fechada antes que su entrada no se comprueba, y no hay AVISO.** `mes_de` da un mes distinto y la fila se cuenta como «salida en otro mes». Entra ahí una fecha vacía que la plataforma escriba como 1970-01-01, o una de un mes anterior. | Ver detalle abajo |
| b2 | menor | `precios` no dice, ni en su cabecera ni en §9, que las filas sin `dateStart` o de otro mes desaparecen sin recuento. `huso_nas100.py` sí lo dice. Un «sí» puede cubrir menos filas de las que trae el libro. Lo para después el comando de la premisa. | `velas_nas100.py:20-24` frente a `huso_nas100.py:31-32`; `medir_premisa_nasdaq.py:1383` |
| b3 | menor | Dos errores que se compensan pasan: velas congeladas con la escala por 10 y `--precio-por-punto 10`. La tolerancia sube a 20 puntos. En `precios` también se anulan, por la fórmula. Con `--precio-por-punto 1`, como manda §9, no pasa. Arreglo barato: comparar la escala del manifiesto con `potencia()`. | medido con `medir_filas`: escala 10000, precio_por_punto 10 y entradas a 15 puntos de su vela dan `UTC (40, 40, 0)`, margen 20000; con escala 1000 y 1, `ninguno_llega (0, 40, 0)` |
| b4 | menor | La razón de la desviación 3 («con ese cambiado, la guardia no me dejaba ejecutarlo») no tiene fila en «Negativas». Las de 13:05 a 13:10 hablan del clon y de un recorrido de carpetas. | `HUSO-LIBRO-NAS100.md:48-49` y `334-336` |

**Detalle de b1**
- **Dónde:** `velas_nas100.py:154-160` y `200-203`.
- **Medido:** llamé a `precios` con las piezas de lectura sustituidas en memoria: 20 filas con la entrada en julio, la salida a 999999 y las velas entre 18.000 y 20.000.
  - Con `dateEnd` 1970-01-01 o 2024-06-15 sale código 0, `PRECIOS: si`, «con la salida en otro mes: 20», con el libro en UTC y en Europe/Madrid.
  - Con 0001-01-01 y el libro declarado en **Europe/Madrid**, lo mismo. Declarado en UTC sale `no`, con aviso.
- **Contradice al informe:** §8 (línea 201) dice que una fecha del extremo del calendario, «de salida, cuenta como que no se lee». Solo es cierto en UTC.
- **El test no lo ve:** `test_velas_nas100.py:374-375` prueba esas fechas, pero `_precios` declara siempre `huso="UTC"` (línea 288).
- **Alcance:** el recuento «en otro mes» sí se imprime, y el comando de la premisa para después («una fila sale antes de entrar», `medir_premisa_nasdaq.py:1258`). No llega a una cifra, pero `precios` responde mal.
- **Arreglo posible:** excluir de la regla solo las salidas de un mes **posterior**. Una anterior a su entrada se mira como del mes y cuenta en el AVISO. Test con el libro declarado en Madrid.

**Fuera del encargo:** `--pestana`, el examen por dentro, `--salida` nuevo y el AVISO están declarados como desviaciones 1, 2, 5 y 6. Las dos rutas añadidas al contrato, en la 7.

**Un traceback, sin gravedad:** `--mes 0000-07` y `--mes 0001-01` pasan `mes_valido`. Después `dias_naturales` lanza `ValueError` y la resta de la víspera `OverflowError`, y ninguno está en `ERRORES` (`huso_nas100.py:235-236`, `602-610`). Solo se llega con un dataset existente, y no filtra nada.

#### Lo que no pude comprobar
- **El control byte a byte de abril de 2026:** exige abrir un libro de `corpus/` y escribir la salida. Lo sustituyen los tests sin tocar, el código idéntico y `HUSO-POR-VELAS-CONTROL-ABRIL.txt`, cuyas cifras (36/38, 4/38, COINCIDE) son las del informe.
- **Los mensajes de `LibroError` con una fila mala:** `libro.py` está vedado. Los tests comprueban que no traen la fecha, y los de `test_ingesta.py` que no dan la posición en el libro. No comprobé si dan otra posición.
- **Si el lector se niega ante un día reservado.** `huso_nas100.py` no llama a `casos_reservados`. El encargo pide todos los días porque en NAS100 no hay reparto, así que para un libro de EURUSD de un mes reservado la barrera que veo es la guardia.
- **Las mutaciones y el orden matriz-programas:** los dos llegan en el mismo commit; solo está lo que cuenta el informe.
- **`make check` y E01/S01 con velas de 2023:** no ejecutados.
- **Textos** (D2, D7, cifras, recorrido): para la segunda pasada. Que mire también §12, que ya da por hechos el revisor y la CI.

#### Negativas de la guardia (mías)
| Hora | Qué | Qué dijo | Qué hice |
|---|---|---|---|
| hacia las 16:02 | un `cat`, un `grep -rn` y un `grep -rln … .` sobre la raíz, en una llamada | leer el contenido de `.` (imágenes del material) | rutas concretas |
| hacia las 16:04 | `PYTHONDONTWRITEBYTECODE=1` delante de `uv run python -` | nombre fuera de `NOMBRES_DE_ENTORNO` | sin la variable, como propone |
| hacia las 16:05 | `for c in <shas>; do git show --stat …` | el bucle fija `c`, fuera de la lista | cada `git show`, escrito literal |

#### Comandos ejecutados
1. `git branch`, `merge-base`, `rev-parse`, `log`, `diff --stat`, `diff --name-status`, `status --short`; `cat contrato.yaml`; `git log --format='%h%n%B'`
2. Lectura de encargo, informe, matriz, ADR-0104, los guiones, el módulo, los dos criterios y los tests; `git diff main...HEAD` de `src/botsito/data`, `huso_por_velas.py`, los dos tests, los README, ADR-0039, FRASES, DEUDA y PROJECT_STATE
3. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
4. `uv run python scripts/contrato_rama.py`; `uv run botsito state check`
5. `uv run pytest` (tres veces, con `-p no:cacheprovider`) sobre los ficheros citados; `uv run ruff check --no-cache`
6. `grep` y `sed -n` por tramos en `medir_premisa_nasdaq.py`, `libros.py`, `dukascopy.py`, `dataset.py`, `test_ingesta.py`, `test_libros.py`, `guardia.py`, los anexos que importan `huso_por_velas`, `make-check.log` y HISTORIA `29220-29244`
7. `git show main:scripts/huso_por_velas.py | sed -n '147,232p' | diff - src/botsito/corpus/huso.py | grep "^<"`: sin salida
8. Tres `uv run python -` en memoria, sin escribir ficheros: bordes de `mes_valido`, `sin_llenar`, `potencia` y `mes_de`; `precios` con `dateEnd` anteriores; y `medir_filas` con la escala compensada
9. `git show --stat` de los tres últimos commits; `git diff e8a78eae HEAD` del encargo y el contrato (solo sale el bloque de ids); `date`

### Informe del revisor · trabajo/huso-libro-nas100 · 2026-12-23 (pasada sobre los arreglos de código)

Miré `git diff HEAD` de los dos guiones, sus dos tests y `PROJECT_STATE.md`, sobre d1af38a8. Lo primero que leí fue `LECTURA.md`. No abrí nada de su lista, ni de `corpus/`, `data/` o NAS100 del trader.

**En corto:** b1 está arreglado con el libro en UTC y en Europe/Madrid. 0 bloquea, 0 importa, 2 menores.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 0 menor. Sin hallazgos.

Comprobado:
- `pytest` de los dos ficheros de tests: verde.
- `mypy`: «no issues found in 353 source files».
- `ruff check` y `ruff format --check`: limpios.
- `botsito state check`: OK, con 2746 funciones de test (hay dos nuevas).
- `make check` no lo ejecuté. Estos cambios aún no tienen sello.

#### Eje (b) · Encargo (D5c)
Resumen: 0 bloquea, 0 importa, 2 menor. Requisitos: 1 hecho (D5c, que era «Parcial»), 0 parciales, 0 no hechos.

| Pregunta | Resultado | Evidencia |
|---|---|---|
| ¿b1 arreglado? | Sí | `precios` en memoria, 20 filas con la salida a 999999. Con `dateEnd` 1970-01-01, 2024-06-15 y 0001-01-01, en los dos husos: código 3, `falla salida: 20 filas` y AVISO. Con 2024-08-02: código 0, sin aviso |
| ¿Rompe un caso bueno? | No | 22 parejas de entrada y salida por huso (44). En todas las salidas que valen da el mismo mes que HEAD: mes siguiente, mismo segundo y fin de mes a las 21:59:59 y 22:00:00 UTC |
| ¿Cambio de hora? | Igual que HEAD | Una hora repetida o inexistente en Madrid ya daba None. La premisa para ahí por «ilegible» |
| ¿Puede dar un traceback? | No encontré ninguno | Si `_instante_utc` viniera sin zona, la comparación de la línea 162 daría un `TypeError` que nadie captura. Pero los tests pasan por el lector real con los dos husos y comparan todas las filas llenadas que traen `dateEnd` legible, así que trae zona. `OverflowError` se captura |
| ¿Coincide con `_fila` y `_cabe_en_la_cuenta`? | Sí, en los 44 casos | None sale justo donde la premisa para por el instante de salida. La comparé con Europe/Madrid como huso de corte |
| ¿Cambió algo más? | Solo dos cosas | Unas horas del final de 9999 pasan de `9999-12` a None, como en la premisa. `--mes` solo admite 20xx en todas las órdenes que lo llevan. Ninguna toca un mes real |

**Dónde se aparta de la premisa, sin efecto práctico:** la premisa mira el último día del calendario con el huso de corte de la firma, y `precios` con `huso_operativa`. Solo podría importar en las últimas horas de 9999.

**¿Fallarían los tests nuevos con el código de HEAD?**

No pude ejecutarlos contra HEAD (ver negativas). Lo deduzco de comparar, caso a caso, la función nueva con la vieja copiada en memoria:

| Test | Con HEAD |
|---|---|
| `test_una_salida_que_no_dice_su_mes_se_mira` | Fallan 8 de 10 casos. Pasan 0001-01-01 y 9999-12-31, los dos en UTC, porque HEAD ya daba None |
| `test_salir_en_el_mismo_segundo_vale` | Pasa. No prueba b1: protege de cambiar `<` por `<=` |
| `test_p01_p21_los_recuentos` | Falla, solo por el texto del aviso |
| `{"mes": "0001-01"}` | Falla: HEAD aceptaba ese mes y no salía con código 2 |

Para b1 basta con los ocho. Conviene no escribir en el informe que «todos» fallaban antes.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| c1 | menor | La regla nueva no está en la matriz ni en los huecos. Mirar como del mes una salida anterior a su entrada es una decisión que ni D5c ni F8 contestan. D6 pide cerrarla como PROVISIONAL, y hoy solo sale como desviación 6. Bastan una fila P23 y ampliar G8. | `HUSO-LIBRO-NAS100-MATRIZ.md:170` (G8 solo habla de «salida sin `dateEnd` legible») y su tabla P, que acaba en P22; `HUSO-LIBRO-NAS100.md:54-55` |
| c2 | menor | El mensaje de `--mes` se queda corto: con 1999-12 dice «el mes va como AAAA-MM», que es lo que se escribió. | `scripts/huso_nas100.py:92` y `587-590` |

**Un límite que sigue, y no es un fallo:** una salida fechada por error en un mes posterior sigue fuera de la regla, sin AVISO. Es lo que manda F8, la premisa tampoco para ahí, y queda a la vista en el recuento «con la salida en otro mes».

#### Lo que no pude comprobar
- Los tests nuevos ejecutados contra el código de HEAD. Lo sustituye la comparación de funciones.
- El código del lector, que está vedado. Lo que trae `_instante_utc` lo sé por cómo se comportan los tests.
- `make check`, que escribe.

#### Negativas de la guardia (mías)
| Hora | Qué | Qué dijo | Qué hice |
|---|---|---|---|
| hacia las 16:14 | tres `uv run python -` que importaban los módulos de tests: los tests con la función de HEAD, la comparación de casos, y `precios` con libros en una carpeta temporal | no se pudo resolver `tests.contract.test_ingesta`; propone un módulo por nombre literal que exista, o no cargarlo | renuncié a ejecutar los tests con HEAD y a los libros temporales. Las otras medidas, desde `scripts/`, importando solo los guiones y sin cargar los tests |

#### Comandos ejecutados
1. `git status --short`; `git diff HEAD` de los ficheros del encargo, y del informe solo el principio; `git diff HEAD --stat`
2. Lectura de `LECTURA.md`, el encargo, los dos guiones, `test_velas_nas100.py`, `medir_premisa_nasdaq.py:1140-1404` y tramos del informe, la matriz, `test_huso_nas100.py`, `test_huso_por_velas.py`, `ingesta.py` y `libros.py`
3. `uv run pytest` de los dos ficheros, y otra vez con `-k` sobre los casos de salida (15 passed)
4. `uv run botsito state check`; `uv run ruff check`; `uv run ruff format --check`; `uv run mypy --cache-dir=nul`
5. Dos `uv run python -` en memoria desde `scripts/`: las 44 parejas, y `precios` con las piezas de lectura sustituidas
6. `date` (16:14:27 y 16:15:14)

### Informe del revisor · trabajo/huso-libro-nas100 · 2026-12-23 (segunda pasada: los textos, D1, D2, D7 y «EL INFORME»)

HEAD d1af38a8 más los seis ficheros sin commitear del árbol; base ea495e4d. `LECTURA.md` leído lo primero. No abrí nada de su lista, ni nada de `corpus/` o `data/`, ni nada del trader en NAS100.

**En corto:** 0 bloquea, 5 importa, 3 menores. Recalculé las tablas de ADR-0104 y las de §4 desde los CSV y salen todas. Lo que falla son cuatro frases que dicen más de lo medido, o lo contrario, y dos huecos en el recorrido (§9).

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 0 menor. Sin hallazgos.

**Comprobado sin hallazgos**
- **ADR-0104:** `## Estado` empieza por `ACTIVE`, y están las ocho secciones.
- **ADR-0039:** solo gana la NOTA, debajo de §5, con la frase del encargo. La fila del índice está puesta.
- **`DEUDA.md`:** salen dos deudas, entra una y cambia una. Las dos pagadas están literales en HISTORIA, y las líneas que cita (120 y 137) son correctas.
- **Exposición:** el diff `-U0` trae una sola línea, la de la rama, y cuadra con «Exposiciones».
- **Estado de la rama:** `state check` da OK. `contrato_rama.py` da 28 ficheros dentro del contrato y la fila del día.
- **Tests:** en verde `test_adr`, `test_deuda`, `test_project_state_rutas`, `test_huso_sin_cifras`, `test_huso_por_velas`, `test_huso_nas100` y `test_velas_nas100`.

#### Eje (b) · Encargo (D1, D2, D7 y «EL INFORME»)
Resumen: 0 bloquea, 5 importa, 3 menor. Requisitos: 15 hechos, 2 parciales, 0 no hechos.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | D1a: 80 %, por qué baja, no se mueve; el 90 % sigue en EURUSD | Hecho | ADR, «Decision» 1; tabla binomial recalculada: 13,7 / 10,4 / 6,0 y 0,79 / 0,03 / 0,00; con cuatro meses, 44,6 / 35,6 / 22,0 |
| 2 | D1b: sin llenar | Hecho | ADR, «Decision» 4 |
| 3 | D1c: diagnóstico siempre, y avisos | Hecho | ADR, «Decision» 8 |
| 4 | D1d: el resto del borrador; 80 % donde decía 90 %; clave propia del tope | Hecho | ADR, «Decision» 2, 3 y 5 a 7; yaml `:29` |
| 5 | D1: las medidas de ENS se citan como hechas con el 90 % | Hecho | ADR, «La tolerancia» |
| 6 | D2: las dos reglas juntas, en el ADR | Hecho | tablas de falsos y de libros que concluyen, iguales a `primera.csv` y `repetidos.csv` |
| 7 | D2: decir que se simula sin el control b) | **Parcial** | b1 |
| 8 | D2: 720 casos por mes, repetición con 10.000, barajados aparte, marzo solo informa | Hecho | julio: 3 y 0 falsos de 720.000, 2 de 10.000 en el peor repetido, 0 barajados de 72.000; marzo: 32.870 y 11.956 |
| 9 | D7: ADR con ocho secciones, NOTA y fila | Hecho | arriba |
| 10 | D7: nota debajo de F8 | Hecho | FRASES, tras F8 (ver b8) |
| 11 | D7: salen las dos deudas | Hecho | arriba |
| 12 | D7: recorrido en el orden pedido, con quién lanza y qué para cada paso | Hecho | §9 |
| 13 | D7: orden exacta de cada paso | **Parcial** | las órdenes valen; faltan b3 y b4 |
| 14 | D7: qué se repite y qué no; escala mal congelada | Hecho | §9, paso 2, y `dataset.py`: el id sale del CSV, no de la escala |
| 15 | D7: ensayo, y cuál no se pudo | Hecho | relancé `escala`, `dias-sin-velas` y `precios` sobre los datos inventados: salen como dice §9 |
| 16 | Informe: una página delante, PROVISIONALES con alternativa, desviaciones, quién decide | Hecho | §0 |
| 17 | Informe: negativas con su hora | Hecho | «Negativas de la guardia» |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | **importa** | **La tabla de «libros que concluyen con el huso bueno» se hizo sin el control b), y ahí eso favorece.** El ADR (`:96`) y el informe (`:130`) llaman a no tenerlo «el peor caso». Es verdad para los falsos y al revés para los que concluyen. La tabla del ADR (`:111`) no lo avisa. Con el control concluyen menos de noche. | Detalle abajo |
| b2 | **importa** | **La razón del nombre del dataset es falsa.** El informe (`:245-246`) dice que «tampoco lleva NAS100 escrito: la guardia protege los ficheros con esa marca y un mes». `usatech` ES una de las marcas, y `usatech-m1-2024-07` lleva además el mes. | `.claude/hooks/guardia.py:385` (`…\|usatech\|ndx`) y `_carpeta_de_la_premisa`. Lo que lo deja leer es estar bajo `data/` (`_es_dato_del_repo`). Una copia fuera de `data/` se niega: `test_guardia_nas100.py:607-616` lo prueba con velas de NAS100. El nombre sirve; hay que cambiar la razón |
| b3 | **importa** | **El recorrido pone `vistos.yaml` tarde.** El paso 7 (`:237`) lo mete en el commit de `libros.yaml`. Su cabecera manda ponerlo «en el commit que trae el material, ANTES de correr ningun `kit build`», que es el paso 4. Si el paso 6 sale NO CONCLUYENTE y el mes cae, el paso 7 no llega y el mes no queda apuntado como visto. | `knowledge/cases/kit/vistos.yaml:1-2`. Precedente: `ENTRADA-ENERO-2024.md`, respuesta del consultor: «entra ya, sin esperar a D3, porque no depende de leer el libro… en su propio commit». Contradice también el paso 11 de `3-PASOS.md` |
| b4 | **importa** | **A la lista «Antes del paso 5 tienen que estar» (`:222-227`) le falta F5.** Su parte del salto de una hora está pendiente y la firma Aleks «en la rama de julio, antes de abrir el libro». No se puede arreglar después de abrirlo. | `docs/plan/PREMISA-NASDAQ-FRASES.md:86-87` |
| b5 | **importa** | **«Con el 80 %, un minuto movido ya casi no para la medida» (informe `:115`) no se sostiene.** Solo es así si todas las entradas están en su vela. Con la tasa del libro con costes (93,5 %), de día concluyen de 53 a 66 de cada 100; con el 90 %, de 28 a 56. Esas cifras no están en ningún texto: el ADR (`:125-130`) solo dice «concluyen menos», y el anexo 2 no trae la tabla. | `d2-sesion/salida/primera.csv`, julio, «un minuto tarde» y «pronto», `bien_80`. Con todas dentro, de día, 81 a 95. Arreglo: matizar la frase y poner la tabla en el anexo 2 |
| b6 | menor | El ADR (`:127`) dice que de noche un minuto movido «concluye casi siempre con las dos reglas». Su propia tabla (`:180`) da 82 a 94 con el 90 %: hasta casi uno de cada cinco no concluye. | mismo CSV: de 81,5 a 93,7. Basta: «con el 80 %, casi siempre; con el 90 %, de 82 a 94» |
| b7 | menor | El ADR (`:99-101`) da 9 y 2 de 10.000 como el peor de una misma pasada de «seis maneras». Son de dos: el 9 es de la de seis (cuyo peor con el 90 % es 1), y el 2, de la repetición con cinco maneras y sin las filas del 25 y el 26. El anexo 2 (`:24`) dice 1, así que se contradicen. | `denso_no.csv`: máximos 9 y 1. `denso_si.csv`: 8 y 2 |
| b8 | menor | La nota de F8 es enrevesada: «lo que dice arriba «Quién las usa», que aún no existe, queda viejo» se lee como que no existe «Quién las usa». | Propuesta: «El ADR del huso ya existe: es ADR-0104. La línea de arriba que dice que no existe todavía queda vieja.» |

**Detalle de b1**
- **Qué medí:** usé el módulo `simular.py` de la sesión con las velas públicas de julio de 2023. Repetí el control b) como lo hace `controlar`: los dos husos, los dos modos, 1.000 inventados y 99 de 100. Fueron 400 libros por caso, en memoria y sin escribir nada.
- **Es una cuenta mía, no el programa.** El margen de azar es de unos 2 a 3 puntos.

| Franja y filas | Pasa el control b), escrito en UTC / en Madrid | La tabla del ADR, con todas las entradas dentro |
|---|---|---|
| de día, 20, 50 y 100 | 100 / 100 | 100 |
| de noche, 20 | 98,8 / 99,8 | 99,9 |
| de noche, 50 y 100 | 100 / 100 | 100 |
| de noche en tres ratos, 20 | **86,5 / 93,5** | 97,9 |
| de noche en tres ratos, 50 | 96,5 / 97,2 | 98,8 |
| de noche en tres ratos, 100 | 95,2 / 98,0 | 98,8 |

- **Por qué importa:** esos libros salen «falla el control del mes», que otra exportación no arregla y decide Aleks.
- **No cambia D1 ni la PARADA:** el control solo quita declaraciones, así que los falsos no suben.
- **Arreglo mínimo:** decir en la tabla «sin el control b); con él, de noche y en pocos ratos concluyen menos». Y en `:96` y `:130`, «el peor caso para los falsos».

**Comprobado sin hallazgos**
- **La 0.0 (§2):** las líneas citadas de `main` existen y dicen eso (L59, L67, L108-110, L137, L237, L284, L379). Las tasas de EURUSD están en ADR-0039 «Impacto», `ENTRADA-ENERO-2024.md` D3 y `libros.yaml`.
- **T5.md:** «9 al 23 %», «29 % en la peor hora», «7 al 18 %» a dos horas y «61 %» en la peor noche salen de T5 y de su `repaso-salida.txt`.
- **Spread doble:** las tablas del ADR y del anexo son las de `spread-doble-salida.txt`.
- **Anexo 2:** cuadra con los CSV del agente (299 y 21 falsos, 192 / 80 / 27, 33.483 y 12.294, 8.680 y 5.337).
- **Matriz:** 48 + 9 + 10 + 22 = 89 casos, como dice §7.
- **§5:** las dos salidas de abril son iguales byte a byte entre sí y a `HUSO-POR-VELAS-CONTROL-ABRIL.txt`.
- **§6:** relancé `dias-sin-velas` con julio de 2023: 4 y 26, y aparte 25 y 26.
- **§9:** los argumentos de las órdenes, los códigos de salida, la caché `data/raw`, la marca `.404`, el test que hay que cambiar, la ruta del libro de abril y el prefijo `eurusd-m1-` del kit existen y valen. F7, F11, F12, F15 y ADR-0102 punto 11 dicen lo que se les atribuye.
- **ADR-0100 §2:** pone la guardia lo primero, como avisa el informe.
- **`scripts/README.md` y el yaml:** coinciden con el código.

#### Lo que no pude comprobar
- **`data download` y `corpus inventory` en vivo:** escriben. Miré sus argumentos en `src/botsito/cli.py`.
- **`escala` del 12 de julio de 2023:** no la relancé. Sí la del día inventado de §9 (1000).
- **Las quince afirmaciones del auditor, las horas de las negativas y el recuento de mutaciones:** solo está lo que cuenta el informe.
- **El control b) en enero, con los husos a una hora:** no lo medí.
- **`make check` sobre el árbol de ahora:** `make-check.log` sella `7fdee4bf…`, el de d1af38a8, y no los cambios sin commitear.

#### Negativas de los hooks (mías)
Las tres, entre las 16:12 y las 16:15, sin hora exacta (`date` dio 16:15:57 justo después de la tercera).

| Qué | Qué dijo | Qué hice |
|---|---|---|
| `uv run botsito data download --help` | `solo_lectura.py`: ese subcomando escribe | leí los argumentos en `cli.py` |
| `uv run botsito corpus inventory --help` | `solo_lectura.py`: ese subcomando escribe | lo mismo |
| un `grep`, un `sed` y `date` en la misma llamada | guardia: antes de `date` va `grep` | cada uno en su llamada |

#### Comandos ejecutados
1. `git log`, `git diff --stat main`, `git status --short`, `git merge-base`, `git rev-parse`, `git log -1 --format=%B`; `git diff main --` de los textos; `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`; `git diff main -- docs/state/HISTORIA.md`, por tramos
2. Lectura de encargo, informe, anexos, ADR-0104, yaml, contrato, los dos guiones, `T5.md` con su borrador y sus salidas, y `3-PASOS.md`
3. `git show main:` de `huso_por_velas.py`, `dataset.py`, `ticks.py` y ADR-0039, por tramos
4. `grep` y `sed -n` en ADR-0039, 0072, 0100 y 0102, FRASES, PREMISA-NASDAQ.yaml, `libros.yaml`, `vistos.yaml`, ENTRADA-ENERO-2024, ENTRADA-MARZO, COMANDO-PREMISA-NASDAQ, GUARDIA-BLOQUEA, `guardia.py`, `cli.py`, `dataset.py`, `dukascopy.py`, `medir_premisa_nasdaq.py`, `test_guardia_nas100.py` y `test_libros.py`
5. `cmp` de las salidas de abril y de las dos `huso.txt` del ensayo
6. `uv run python -` en memoria: recuento de los CSV (cinco veces) y control b) simulado (dos; la primera falló por la carpeta de las velas); `binomial.py`
7. `velas_nas100.py`: `escala`, `dias-sin-velas` (2023 y 2024 inventado) y `precios`, con la raíz o la carpeta en el scratchpad
8. `uv run botsito state check`; `uv run python scripts/contrato_rama.py`; `uv run pytest -p no:cacheprovider` de siete ficheros; `date`

### Informe del revisor · trabajo/huso-libro-nas100 · 2026-12-23 (última pasada: los arreglos de los textos)

Miré `git diff --cached` sobre d1af38a8. `LECTURA.md` leído lo primero. No abrí nada de su lista, ni `HOLDOUT-EXPOSICIONES.md`, ni `corpus/`, `data/` o nada del trader en NAS100.

**En corto:** 0 bloquea, 0 importa, 5 menores. Los diez arreglos (b1 a b8, c1 y c2) están donde se dice. Los menores son una frase que el último arreglo dejó vieja y cuatro imprecisiones.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 0 menor. Sin hallazgos.

Comprobado:
- `contrato_rama.py`: 28 ficheros dentro del contrato, y la fila del día está.
- `pytest` de `test_huso_nas100`, `test_velas_nas100`, `test_adr`, `test_project_state` y `test_huso_sin_cifras`: verde.
- `git diff --cached --check` no da nada, y no queda nada sin estadiar.
- El ADR sigue en `ACTIVE`, y la frase firmada de F8 no cambia (solo la NOTA).
- `make check` no lo ejecuté.

#### Eje (b) · Encargo (los arreglos)
Resumen: 0 bloquea, 0 importa, 5 menor. Arreglos: 10 hechos, 0 parciales, 0 no hechos.

| Arreglo | Estado | Evidencia |
|---|---|---|
| b1, el control b) | Hecho | La tabla y el guion del anexo 2 son iguales a `control-b-salida.txt` y a `con_control_b.py` (`diff` sin diferencias). «De 97 a 100», «de 86 a 99» y «hasta 14 de cada 100» salen de juntar las dos cuentas (97,5 a 99,8; 86,5 a 99,5) |
| b1, el guion contra `controlar` | Hecho | Hace la misma regla: dos husos, dos modos y el peor; el spread, sumado al máximo en la mitad; una fila sin vela cuenta como fuera; no se prueba el huso con más del 10 % sin vela; 99 de cada 100 |
| b2, el nombre del dataset | Hecho | `usatech` está en `_NAS100` (`guardia.py:385`); lo que deja leerlo es `_es_dato_del_repo` (`:822`); la copia fuera de `data/` está en `DEUDA.md:128` |
| b3, `vistos.yaml` | Hecho | En el paso 4, con su `Fuente:`, y ya no en el 7. Cuadra con la cabecera de `vistos.yaml` |
| b4, F5 | Hecho | Cuadra con lo pendiente en `PREMISA-NASDAQ-FRASES.md` («antes de abrir el libro») |
| b5, un minuto movido | Hecho | Recalculé las 24 celdas del anexo 2 desde `primera.csv`: salen, salvo el redondeo de m2 |
| b6, de noche | Hecho | Con el 90 %, de noche suelta, 82,1 a 93,7 (ver m2) |
| b7, el peor caso | Hecho | `denso_no.csv`: 9 y 1. `denso_si.csv`: 8 y 2 (ver m3) |
| b8, la nota de F8 | Hecho | Se entiende, y la línea vieja que nombra está al principio del fichero |
| c1 y c2 | Hecho | P23 coincide con el test y con `mes_de_la_salida`; G8 está en §0 y en el anexo 1. El mensaje de `--mes` dice «de 2000 a 2099», igual que su patrón, y `velas_nas100.py` usa la misma función |

| # | Gravedad | Hallazgo | Evidencia y arreglo |
|---|---|---|---|
| m1 | menor | **«Otra vez a las 15:27 con el código final» ya no es verdad.** Los dos guiones cambiaron después. | `HUSO-LIBRO-NAS100.md:267-268`; última escritura de `velas_nas100.py` a las 16:12 y de `huso_nas100.py` a las 16:22. Repetir el 3, el 6 y el 8 y poner la hora nueva, o decir «con el código de d1af38a8». El revisor de los textos ya relanzó el 3 y el 8 en su pasada, pero no el 6 |
| m2 | menor | **El ADR y el anexo 2 no dan el mismo mínimo de noche con el 90 %.** El ADR dice «82 a 94»; el anexo, 81 en tres ratos. En la tabla del «Impacto», el 95 de la columna de al lado sí incluye los tres ratos. | `ADR-0104:130` y `:183`; anexo 2, última fila de «Un minuto movido». El dato es 81,5, redondeado de dos maneras. Poner 82 en el anexo o 81 en el ADR |
| m3 | menor | **La repetición sin el 25 y el 26 de julio no usó las seis maneras.** Fueron cinco, y una de ellas no estaba en la primera. La frase del ADR hace pensar en las mismas seis. | `ADR-0104:99-101`; en `denso_si.csv` los modos son `borde, diez, mes, peor, vecina`; en `denso_no.csv`, `borde, cerca, lejos, mes, peor, vecina`. Basta «repetida con cinco maneras y sin las filas…» |
| m4 | menor | **La tabla del «Impacto» tampoco lleva el control b), y no lo dice.** Ahora que el ADR avisa arriba de que con él concluyen menos de noche, el «95 a 100» de noche se lee como el resultado final. Lo mismo pasa con la tabla de un minuto movido del anexo 2. | `ADR-0104:174-183`; las cifras salen de `bien_80` y `bien_90`, sin control. Añadir «sin el control b)» en los dos sitios |
| m5 | menor | **P23 no tiene su id en ningún test**, y la matriz y §7 dicen que los tests los llevan. La fila G8 tampoco cita P23. §7 sigue en 89 casos, que son los del agente; con P23 son 90. | `grep -i p23` en `test_velas_nas100.py` no da nada; el test es `test_una_salida_que_no_dice_su_mes_se_mira`. Poner «P23» en su docstring y en la última columna de G8, y «89 casos… más P23, añadido tras el revisor» en §7 |

**Una precisión, sin número:** «cada uno con su cuenta» es cierto para el control b), pero las dos cuentas usan `simular.py` de la sesión para las velas, las horas y el sorteo. No son tan independientes como la simulación del otro agente. Cabe en media frase del anexo 2.

#### Lo que no pude comprobar
- **La salida de `con_control_b.py`:** no lo relancé. Comparé su salida guardada, leí el guion y contrasté con las cifras del revisor anterior.
- **El sello del árbol estadiado:** `make check` escribe.

#### Negativas de la guardia
Ninguna.

#### Comandos ejecutados
1. `git status --short`; `git diff --cached` (`--stat`, `--check` y por ficheros); `git diff --name-only`
2. Lectura de `LECTURA.md`, el informe, el anexo 2, ADR-0104 y `huso_nas100.py`; por tramos, FRASES, `guardia.py`, `vistos.yaml`, `DEUDA.md` (solo las líneas con NAS100) y `test_velas_nas100.py`
3. `sed -n … | diff --strip-trailing-cr -` del anexo 2 contra `control-b-salida.txt` y `con_control_b.py`
4. Dos `uv run python -` en memoria: las tasas de `primera.csv`, y los máximos y modos de los dos `denso_*.csv`
5. `uv run pytest -q -p no:cacheprovider` de cinco ficheros; `uv run python scripts/contrato_rama.py`
6. `ls -l --time-style=full-iso`; `grep`; `date` (16:27:31)

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-23 y recibida a las 18:28 de Lima, con la rama entregada en 4ec06071. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/huso-libro-nas100 (2026-12-23), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40t-huso-libro-nas100. Mensaje del merge: «merge trabajo/huso-libro-nas100: el huso de un libro de NAS100 se mide por velas y decide el 80 % (ADR-0104), con sus programas probados con datos inventados».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA. No uses ninguna herramienta mcp__. Puede haber otra sesión con un diagnóstico sin rama en esta misma carpeta: no commitea ni lanza make check mientras corre el tuyo; si ves en el árbol algo que no es tuyo, PARADA.
>
> NO CAMBIA NADA QUE SE EJECUTE: ni guiones, ni src/, ni tests, ni knowledge/corpus/criterio_huso_nas100.yaml. docs/plan/PREMISA-NASDAQ.yaml sigue con sha256 f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el run 51446996280 es de 4ec06071 y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si trae otro fallo que test_state_check_ok_on_real_repo, PARADA.
>
> 1.2 LOS HUECOS, G1 a G19: aceptados los diecinueve, como quedaron. Dejan de ser PROVISIONALES. G1 se queda en lo estricto: si tumba un libro bueno de noche, lo decide Aleks, y eso es mejor que declarar un huso que la prueba no distingue. G14 se queda como límite dicho, sin frase nueva. En ADR-0104 se quita la palabra PROVISIONAL de sus dos sitios (el control b del punto 6 y la última fila de la tabla del punto 7), con el paréntesis que la acompaña, y en la cabecera «lo marcado PROVISIONAL lo cerró la sesión y lo contesta el consultor en la revisión» pasa a «la forma de inventar el libro del control b) y la última fila de la tabla del punto 7 las cerró la sesión, y el consultor las aceptó el 2026-12-23». La matriz y la primera página del informe no se tocan: lo dice esta sección.
>
> 1.3 EL ORDEN DEL RECORRIDO: se queda el de §9, con la guardia en el cuarto paso. Como ADR-0100 §2 la pone lo primero y un encargo no cambia un ADR, va un recuadro nuevo en ADR-0100, debajo del último de «Cómo entra» y antes de «### 3.»:
> > **RECUADRO de ADR-0104 (2026-12-23, `trabajo/huso-libro-nas100`; el cuerpo y los recuadros anteriores no se tocan).** Decisión de Aleks, propuesta por el consultor. En NAS100, la rama de entrada de cada mes abre su mes en la guardia justo antes de que Aleks copie el libro, y no lo primero: antes se bajan y se comprueban las velas, que no tocan ningún libro, y así el mes sigue cerrado hasta que hace falta. El recorrido es el de `docs/validation/HUSO-LIBRO-NAS100.md`, §9. Lo demás de «Cómo entra» no cambia.
> En ADR-0104, «Impacto», una línea: «Un recuadro en ADR-0100 §2, con el orden de la rama de entrada en NAS100.»
> El contrato se amplía en este mismo commit con docs/adr/0100-*, solo para ese recuadro. En docs/adr/README.md, la fila de ADR-0100 gana, antes del paréntesis final, «; recuadro en §2, por ADR-0104: en NAS100, la guardia se abre justo antes de copiar el libro»; el comentario de esa ruta en el contrato pasa a «las filas del 0104 y del 0100».
> Dos avisos para quien haga el paso 2 de §9, que quedan dichos aquí: el manifiesto se commitea con `Fuente: ADR-0005`, y antes de bajar velas nuevas se mira el heredado 9 de PROJECT_STATE.md (`kit build`).
>
> 1.4 precio_por_punto: sí, se lanza con 1, apuntado antes del paso 6, y no se prueban valores hasta que uno salga. Si sale `ninguno_llega`, se mira si está mal, como manda ADR-0104, punto 7: solo se cambia si la unidad del precio se comprueba por otra vía, y se dice en el informe. No se pide la comprobación de b3: con 1 y la escala del paso 1, sin retocar una para que case la otra, no hace falta.
>
> 1.5 LOS DECIMALES. Si el comando de la premisa para solo por cómo guarda el fichero los decimales, manda `si_el_comando_para.primero`: lo que está mal es nuestra lectura, se corrige a la vista y no gasta la otra exportación. Pero la regla para leer un número así no se inventa con el libro delante: se escribe y se prueba con números inventados en la rama corta que va antes de la de julio (B, abajo). En esta no se toca nada.
>
> 1.6 DESVIACIONES: aceptadas las siete. NEGATIVAS: ninguna rodeó un control sobre material protegido.
>
> 1.7 DOS COSAS DE FUERA, para que consten en esta sección y nada más: la línea de DEUDA de los costes de US100.cash, que amplió trabajo/enmienda-premisa-nasdaq y su cierre pidió dar por buena, vale como está. Y en un diagnóstico sin rama de hoy, un agente vio los títulos de las dos secciones vetadas de HOJA-DE-RUTA.md, sin su texto: no lleva fila, porque LECTURA.md ya nombra esos títulos.
>
> 1.8 Un solo commit sellado. No cambia nada que se ejecute, así que la orden no pide otro run. Si ya no es 2026-12-23, el commit lleva también la fila de HOLDOUT del día (RITUAL.md). Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11.
> - «Refs»: añade ID:ADR-0104.
> - «Estado»: a los HECHOS se añade «el huso con que se lee el libro y las comprobaciones con velas (`trabajo/huso-libro-nas100`)». Y «Ahora, el huso con que se lee el libro, con su ADR: sin él no se abre ninguno. Después, la rama de entrada de julio» pasa a «Ahora, una rama corta con lo que tiene que estar cerrado antes de abrir julio. Después, la rama de entrada de julio». «cuando estén la declaración del trader, su operativa y el libro» pasa a «cuando estén el libro, el vídeo y el escrito de la entrega». Lo demás no cambia.
>
> B. NEXT ACTION, F. Los puntos (1) y (2) quedan así: «(1) una rama corta antes de abrir julio: cerrar a las sesiones el Google Drive, el Gmail y los demás conectores, que la guardia no mira; las frases que firme Aleks antes de abrir el libro, entre ellas la parte de F5 del salto de una hora; y cómo se lee un número que el fichero guarda con ruido en los decimales, probado con números inventados; (2) la rama de entrada de julio de 2024 en NAS100, con el recorrido de HUSO-LIBRO-NAS100.md, §9, cuando Aleks tenga el libro y el vídeo, SIN ABRIR, y el escrito de la entrega; lo que se apunta del vídeo se cierra con su sha256 antes de abrir el libro (PREMISA-NASDAQ-FRASES.md, F11 y F15). La declaración de los cuatro meses y la operativa las tiene por escrito desde el 2026-12-23, salvo si el trader cierra por partes.» «Su primer commit abre solo julio…» sale, por 1.3. Lo demás de F no cambia. El huso pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA, dos líneas nuevas: (1) la guardia no mira las herramientas de los conectores (mcp__), y en las sesiones aparecen las que leen el Google Drive y el Gmail de Aleks: un libro que llegara por ahí se podría abrir sin que nada lo parase; no consta que haya pasado (HUSO-LIBRO-NAS100.md, «Respuesta del consultor a la entrega»). Dueño: la rama corta de antes de julio. (2) el comentario de scripts/contrato_rama.py sobre su sys.path.insert dice «lo mismo que huso_por_velas.py», que ya no lo tiene (HUSO-LIBRO-NAS100.md, §11). Dueño: la próxima rama que toque ese guion.
>
> D. El registro de HISTORIA dice que lo que hereda la rama de entrada está en HUSO-LIBRO-NAS100.md, §9 («Antes del paso 5 tienen que estar»), y en DEUDA.
>
> E. ERRORES-RECURRENTES. Los del revisor y el tuyo de §11, más estos, que son errores del consultor y los vio tu auditor:
> - importa: el encargo puso el recorrido de la rama de entrada en un orden distinto del de ADR-0100 §2 sin decirlo. Lección: el orden de pasos de un encargo también se contrasta con el ADR de la pieza.
> - menor: el encargo no dijo nada de la pestaña del libro, que ya había parado el lector dos veces en enero de 2024. Lección: antes de encargar un programa que lee algo, leer el informe de la última vez que se leyó.
> - menor: el recorrido del encargo se saltaba pasos que otros papeles piden antes de abrir el libro (las dos fechas que lee Aleks, `vistos.yaml`, F11, F12 y F15). Lección: un recorrido se contrasta con todo lo que dice «antes de abrir el libro».
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.

### Lo que se hizo en el PASO 1

| Punto | Qué se hizo |
|---|---|
| 1.1, la CI de `fix/` | ACEPTADA la de la entrega: el run 51446996280 es de `fix/huso-libro-nas100` sobre 4ec06071 y ha terminado. En su log, 5551 passed, 103 skipped y 1 failed, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`, que es el admitido |
| 1.2, los huecos | G1 a G19 dejan de ser PROVISIONALES. ADR-0104 ya no lleva la palabra en ninguno de sus tres sitios: la cabecera, el control b) y la tabla del punto 7. Las marcas de §0 y del anexo 1 se quedan como estaban |
| 1.3, el orden | recuadro en ADR-0100 §2, su línea en el «Impacto» de ADR-0104, la fila de ADR-0100 en `docs/adr/README.md` y la ruta en el contrato. La marca PROVISIONAL del orden, en §9, queda contestada: el recorrido no cambia |
| 1.3, los dos avisos para el paso 2 de §9 | el manifiesto se commitea con `Fuente: ADR-0005`; y antes de bajar velas nuevas se mira el heredado 9 de `PROJECT_STATE.md` (`kit build`) |
| 1.4, `precio_por_punto` | la marca de §9 queda contestada: con 1. Si sale `ninguno_llega`, solo se cambia si la unidad del precio se comprueba por otra vía. La comprobación de b3 no se pide |
| 1.5, los decimales | la marca de §9 queda contestada: es nuestra lectura y no gasta la otra exportación. Cómo se lee un número así se escribe y se prueba en la rama corta de antes de julio. Aquí no se toca nada |
| 1.6 y 1.7 | constan en la orden, sin nada que hacer |

No cambia nada que se ejecute, ni `knowledge/corpus/criterio_huso_nas100.yaml`; `docs/plan/PREMISA-NASDAQ.yaml`
sigue con el sha256 que da la orden. De los textos que cambia el PASO 2 se miró que están en el repo como
los cita. En esta sesión no ha aparecido nada del trader en NAS100, y no se buscó. La guardia
negó un comando en el PASO 1, y está en «Negativas de la guardia».

## Estado

Rama lista para revisión, NO cerrada.
