# COMANDO-PREMISA-NASDAQ · El comando de la medida del backtest del trader en NAS100

> Informe de la rama `trabajo/comando-premisa-nasdaq`. Primero la base, el estado por fases y la
> fase 0 (la 0.0, las deudas, el encargo frente al repo y las decisiones de la sesión); después el
> diseño, lo que encontró cada workflow, las desviaciones y las negativas; y al final las dudas,
> «Para la orden de cierre», el revisor, la matriz de casos (anexo) y `## Estado`.

Rama `trabajo/comando-premisa-nasdaq`, abierta el 2026-12-22 desde `main` en 6d9b2795 (el commit de
estado sobre el merge c2a54f05 del tag `stable/F40p-adr-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-comando-premisa-nasdaq.md`, recibido hacia las 00:51 de Lima (`date`).
Tramo: R4.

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
| Apertura de la rama y fase 0 | hecha (este commit) |
| W2 · diseñar | pendiente |
| W3 · escribir y W4 · enfrentar | pendiente |
| W5 · atacar | pendiente |
| W6 · contrastar | pendiente |
| Entrega (README, revisor, CI de `fix/`) | pendiente |
| Cola (diagnóstico sin rama) | pendiente |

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
3. **Comisión.** El yaml manda pasarla a puntos; D6 manda negarse. Se sigue D6 (DU2). En W6 quedará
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
   se imprime, se elige lo simple. Las dos listas, en «Dudas para el consultor».
3. La apertura y la fase 0 van en un solo commit, para ahorrar un `make check` de más de veinte
   minutos (desviación 1).
4. W1 hace de auditor del encargo: su primer agente contrastó la 0.0 y D1 a D9 con el repo, y no se
   lanza además el `auditor-encargo` (desviación 2).

## Desviaciones

1. La fase 0 va en el commit de apertura, y no en el suyo propio como dice la skill `fase-cero`.
2. No se lanzó el subagente `auditor-encargo`; lo hizo un agente de W1 con el mismo cometido.
3. Los agentes de lectura mecánica (la 0.0 y las herencias) y los de contraste van con Sonnet, y los que diseñan,
   escriben o deciden, con Opus: es la preferencia de Aleks sobre el coste, guardada en la memoria.

## W1 · Leer

Ocho agentes, ninguno con error: cuatro lectores (la 0.0, el yaml, el guion anterior y las
herencias), uno que escribió la matriz, dos críticos que no se vieron entre sí y uno que consolidó.
Los críticos encontraron 36 huecos; ninguno cayó entero, y de catorce se rechazó una parte.
La matriz tiene 193 filas y 25 dudas.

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

## Lo que no pude medir

- ADR-0092 §3 (`limites_de_cuenta.la_f`): sin contrastar, ADR vetado por LECTURA.md.

## Dudas para el consultor

Lo que ninguna clave del yaml ni D1 a D9 resuelve. Las siglas, en el anexo.

### A. Pueden cambiar la LECTURA

- **DU1 · En qué orden se juntan los días en el sorteo.** Se sortea por posición (CFpy:631-639) y el orden cambia los percentiles. PN:22 lista 07, 04, 08, 01; G junta en orden cronológico (G:675); ninguna clave lo dice. **El comando**: calcula con los dos órdenes y, si alguna lectura cambia, se niega (3); lo que imprime es el cronológico. **Propuesta**: que el consultor fije YA el cronológico, antes de que llegue ningún libro; entonces la segunda cuenta se quita. Urge: esa negativa solo sale cuando la lectura está en un borde, así que fijarlo después de verla sería elegir la lectura, y contaría como caso tardío (PN:137).
- **DU2 · Cómo pasa a puntos una comisión distinta de 0.** D6 lo deja a la rama que lea el historial; pero ese historial se lee después de un «gana, PROVISIONAL» (PN:119, 121), con las cifras de R ya leídas, y PN:137 convertiría ese «gana» en no_concluyente. **El comando**: 3. **Propuesta**: fijar la fórmula ahora: comisión de ida y vuelta por lote en USD, entre los USD que vale un punto del índice por lote; si fuera un porcentaje del nominal, ese porcentaje por la entrada.
- **DU3 · Dos filas idénticas en las siete columnas que se leen.** ¿Dos órdenes a la vez o una fila repetida por la exportación? Cambia N y la esperanza. **El comando**: 3, mientras el campo diga «sin comprobar». **Propuesta**: que lo decida Aleks por escrito (PN:137) mirando si otra columna las distingue, sin mirar el resultado: «órdenes distintas», con cita, y se miden las dos; si es una repetición, otra exportación (PN:190).
- **DU4 · Una fila que no es una operación cerrada**: una orden rechazada o sin llenar, o una posición abierta al acabar el mes. No se sabe si FX Replay las exporta. PN:185 la hace error, la otra exportación traería lo mismo y PN:190 tumbaría el mes entero. **El comando**: 2, sin apartarla. **Propuesta**: decidir antes de abrir el libro: una no llenada, fuera y contada aparte (no es una operación, como dice PN:80 del vídeo), con la señal que la distinga; una abierta al acabar el mes, fuera y contada aparte.
- **DU5 · Una operación de las dos últimas horas del mes en un libro en UTC.** Es de la sesión del trader (PN:44, que no dice huso) y del mes siguiente en Madrid (PN:162). Reexportar no lo arregla y el mes caería. **El comando**: 2. **Propuesta**: fuera y contada aparte, decidido antes del libro; con el libro en hora de Madrid no pasa.
- **DU6 · Un stop, una entrada o una salida de 0 o negativos.** Un stop 0 da una D enorme y un R casi nulo. **El comando**: 2, como precio ilegible (PN:185). **Propuesta**: dejarlo así hasta ver cómo escribe FX Replay «sin stop» en NAS100.
- **DU7 · «Saltado» como tercer estado.** Choque: PN:186 admite dos estados; D2 pide tres, y PN:136 obliga a listar los saltados. **El comando** sigue D2, sin negarse. **Propuesta**: confirmarlo, con un solo motivo admitido, «ya operado o recorrido» (PN:31, 136), y la cita del trader.
- **DU8 · Varias causas en un mes, o una del trader puesta como «otra».** **El comando**: la causa es una lista, y el mes cuenta como caído por el trader si alguna es de las seis; solo puede bajar un «gana». Una causa del trader escrita como «otra» no la puede ver. **Propuesta**: confirmarlo, y que la rama de entrada justifique cada «otra» en su informe.
- **DU9 · `dateEnd` en la hora repetida o inexistente del cambio de hora.** Solo con una operación abierta semanas o meses. **El comando**: 2, «dateEnd ilegible». **Propuesta**: dejarlo así.
- **DU10 · La base de la pérdida diaria no es `saldo_corte_diario`.** Hoy lo es (PA:1965). **El comando**: 2, porque PN:147 solo describe esa. **Propuesta**: dejarlo así.
- **DU11 · El «capital inicial» no tiene clave.** **El comando**: `condiciones.cuenta_usd` (PN:38), y 2 si no es igual al `saldo_inicial_cuenta` del perfil (PF:60). **Propuesta**: confirmarlo.

Las que el comando NO puede ver, y por eso no puede negarse:

- **DU12 · El control no tiene consecuencia.** Si ninguna fila casa (columna o dirección equivocadas), sale «gana» igual. PN:174 lo hereda solo como recuento. **Propuesta**: no inventar un umbral; se imprimen los tres recuentos junto a la lectura, y el consultor decide si pone uno antes de ver ninguna cifra.
- **DU13 · Volver a correr con la declaración cambiada tras ver una lectura.** PN:137 cubre lo no previsto, no un mes que pasa después a «no válida». **Propuesta**: el comando imprime el sha256 de la declaración y el del criterio, y el consultor decide si un cambio así cuenta como caso tardío.
- **DU14 · Un mes pedido que el trader no empieza** (z3, docs/validation/ADR-PREMISA-NASDAQ.md:1021). PN:29 no lo nombra: ni es «no válida» ni entra el siguiente; y si se declara, no se sabe si «no entregar en plazo lo pedido» (PN:136) lo cubre. **El comando** no añade regla: sin declarar, es el mes que toca pedir. **Propuesta**: que la frase de Aleks sobre z3 diga que sí es «no válida» pasado el plazo, y con esa causa.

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

### C. Estaban como dudas y las resuelve una clave

- Mes comprobado de más: PN:24 lo prohíbe (M59). Fila de otro mes: PN:181 (M64). Escala del punto del índice: PN:92-94, con su campo (M44). Costes de meses que no se miden: PN:118 (M139). Fila de fuera con otra celda ilegible: PN:185 (M82). Stop al otro lado: PN:98 (M77). Recuentos por mes: PN:135 (M184). Límites solo con gana: PN:142 (M145). Qué horario manda: PN:53, 57 (M181). Avisos de tardanza: PN:27, 55 (M19, M21). Cuenta de una operación que cierra en el mes siguiente: PN:145 (M171). Días de un mes que no vale: PN:125 (M96).

### D. No es duda, pero W6 lo verá

- PN:117 (pasar la comisión a puntos) queda sin línea que la cumpla, a propósito, por D6 (DU2).
- La lista de frases de D1 está corta: ver M06.
- `la_f` (PN:155) remite a ADR-0092 §3: sin contrastar, ADR vetado por LECTURA.md. El comando no la comprueba, que es lo que dice la clave.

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
| M36 | Dos meses con el mismo libro | PN:181 | sin control propio: lo caza el recuento de filas (M63) | sí |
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
| M60 | Uno de más, pero «no válida» o saltado | PN:24, 136 | se calcula: solo puede bajar un «gana»; se lista | sí |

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
| M85 | Dos filas con el mismo `dateStart` y algo distinto | PN:145 | valen las dos | sí |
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
| M124 | Gana, y d) o e) falla en una forma | PN:152-154; D5 | no_concluyente, con su motivo | sí |
| M125 | Gana, y dos meses caídos por causas del trader | PN:136; D5 | no_concluyente | sí |
| M126 | Gana, y uno del trader más uno por «otra», o más un saltado | PN:136 | sigue gana | sí |
| M127 | Gana, con `caso_no_previsto_tarde` | PN:137; D5 | no_concluyente; el texto del caso no se imprime (M193) | sí |
| M128 | Coinciden varias rebajas | D5 | todas a la vista | sí |
| M129 | Gana, con un comprobado que el trader reconoció tarde | PN:27; D5 | no_concluyente | sí |
| M130 | Las mismas rebajas con no_gana o no_concluyente | D5 (solo tocan un «gana») | la lectura no cambia; los avisos y los meses sí se listan | sí |
| M131 | Gana que sobrevive y `costes_reales` «sin leer» | PN:119; D5 | «gana, PROVISIONAL» | sí |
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

## Estado

EN CURSO.
