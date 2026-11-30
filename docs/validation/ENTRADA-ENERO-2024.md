# ENTRADA-ENERO-2024 · El libro del backtest con costes de enero de 2024 entra sin medir (R4.10)

> PLANTILLA: informe de la rama `trabajo/entrada-enero-2024`. Estado: lista para revisión, NO
> cerrada. **Enero de 2024 entra sin medir**: la guardia, las velas, el huso (Europe/Madrid,
> medido por velas con control), la declaración en `libros.yaml` y `vistos.yaml`, y lo de «Cuándo
> vale» que sale del libro (D5). La PARADA (c) de la pestaña se resolvió el 2026-11-29 con el
> diagnóstico autorizado por el consultor: la única hoja se llama `Analytics`, con mayúscula
> (§R3). La fase 0, D0 a D6, la comparación caso a caso de la guardia, las desviaciones, las
> exposiciones y los tres informes del revisor, abajo.

Rama `trabajo/entrada-enero-2024`, abierta el 2026-11-28 desde `main` en 48f2b92f (commit de
estado sobre el merge 6e3e9665 del tag `stable/F39s-vad-julio`). Encargo:
`docs/encargos/trabajo-entrada-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`;
la letra F de la Next Action).

## Lo que queda parado, y por qué

- **Nada de esta rama.** La PARADA (c) se resolvió el 2026-11-29 por el caso (i) de la respuesta
  del consultor (§R3): el espacio de nombres del cuaderno es el transicional, hay una sola hoja y
  su nombre exacto es `'Analytics'` (`anexos/ENTRADA-ENERO-2024/estructura_enero_2024.txt`). Con
  ese nombre, D3, D4 y D5 se hicieron sin preguntar. Lo que queda abierto es de otras ramas: D6
  (la línea del trader, que se pide para julio) y §3 y §4 de ADR-0100 (rama de julio).
- Lo que sigue es la historia de las dos PARADAS (c), tal como se escribió.
- **PARADA (c), segunda vez (2026-11-29): para D3, la declaración de `libros.yaml` y D5.** Con la
  pestaña que nombró Aleks escrita antes en los anexos (`PESTANA_ENERO_2024 = "analytics"`,
  respuesta del consultor del 2026-11-29, §R2), el lector da «backtesting-analytics_ENERO_2024.xlsx:
  no tiene la pestana esperada 'analytics' (no se nombran las que si tiene: enumerarlas seria leer
  estructura, ADR-0037 §5)» (`anexos/ENTRADA-ENERO-2024/huso_enero_2024-2026-11-29.txt`). Gana la
  medida: lo que Aleks vio en Excel no es, para el lector, una pestaña llamada `analytics`. Lo que
  pide decidir, en «Lo que pide decidir al consultor». No se leyó ni una fila del libro.
- **PARADA (c), primera vez (2026-11-28): para D3 a D5.** El lector único, pedido el libro de enero de 2024 con cada formato
  del vocabulario, da las dos veces «backtesting-analytics_ENERO_2024.xlsx: no tiene la pestana
  esperada 'backtesting-analytics' (no se nombran las que si tiene: enumerarlas seria leer
  estructura, ADR-0037 §5)» (`anexos/ENTRADA-ENERO-2024/mensaje_del_lector.txt`). Lo esperado que
  falta es la PESTAÑA; si las seis columnas están dentro de otra pestaña no se sabe, porque el
  lector para antes. No se leyó ni una fila del libro, no se tocó `src/`, y ni `libros.yaml` ni
  `vistos.yaml` cambian. Decide el consultor (§D3, «Lo que pide decidir»).
- **Lo que quedaba a la vista por la PARADA** (un `kit build` NUEVO metería los días de enero de
  2024 en su universo, porque las velas de D2 ya están) **está cerrado**: la entrada 2024-01 de
  `vistos.yaml` entró el 2026-11-29 (commit 90edf92c), por la respuesta del consultor, punto 3.
- Antes, D3 a D5 esperaron a que el libro estuviera en el corpus y a la decisión sobre la
  excepción a ADR-0039 §1, que salió de la fase 0 (no es una PARADA de §4). Resuelto con la
  respuesta del consultor del 2026-11-28 (§R).
- Las otras PARADAS no se dieron: (a) la copia tiene el sha256 del original; (b) la guardia lee el
  nombre como 2024-01; (e) el inventario solo trae el libro; (f) las velas no cambian nada de lo
  que corre; (g) las dos fechas de Aleks son de enero de 2024. (d) no llegó a medirse.

## La base, comprobada al abrir (skill `abrir-rama`, paso 1)

- `git rev-parse main origin/main`: `48f2b92f47356eb7720dbf929024674396e7c49e` dos veces.
- `git rev-parse "stable/F39s-vad-julio^{commit}"` = `git rev-parse main^1` =
  `6e3e96656aeb27c1b29fa74505381f38a2f091fb`; el tag está en origin (`git ls-remote --tags origin
  stable/F39s-vad-julio`: objeto `ef3cda53…`, `^{}` `6e3e9665…`). Es el último tag
  (`git tag -l "stable/F39*" --sort=creatordate`: F39q, F39r, F39s).
- CI de `main` sobre `48f2b92f…`: check-run `python`, `completed` / `success`, run 46164515902
  (job 141038977424), la que daba el informe final de la sesión anterior.
- `git branch --list`: solo `main`; `git ls-remote --heads origin "fix/*"`: vacío.

## 0. Fase 0 (inventario)

Las líneas de `.claude/hooks/guardia.py` de esta fase son las de `main` (antes de D1); las de
después, en §D1.

### 0.2 Lo que el encargo pide repetir

- **(a)** 2024-01 no está en `knowledge/cases/meses_reservados.yaml`: sus claves son `2026-02`
  (:29), `2026-03` (:36), `2025-12` (:42), `2026-10` (:49) y `2026-11` (:57); ningún mes de 2024.
  Medido también por el código: `cargar_meses_reservados(repo)` da 5 meses, «2024-01 dentro: False |
  algún mes de 2024: False».
- **(b)** Por recuento, sin ids (guion de la carpeta de trabajo de la sesión, fuera del repo):
  `casos_reservados: 34 | de 2024-01: 0`; `casos_ocultos: 34 | de 2024-01: 0`; «casos de 2024 en
  cualquiera de los dos: 0».
- **(c)** ADR-0100 §2 (`docs/adr/0100-la-premisa-se-mide-con-costes.md`:54-91): los meses (:56-63),
  su régimen de construcción para la premisa (:64-70), las condiciones (:71-76), N < `n_minimo`
  (:77-80), «Cuándo vale» (:81-83) y «Cómo entra» (:84-91). En `docs/plan/PREMISA-COSTES.yaml`,
  `valida_si` (:26: «el libro trae todas las operaciones de los días grabados y las condiciones se
  ven en el vídeo o en la configuración exportada») y `entra` (:27: «SIN ABRIR y fuera del repo
  hasta su propia rama, que por este orden amplía a esos meses la lista de meses legibles de la
  guardia con sus tests, mide el huso con velas M1 de esos meses y lo declara en libros.yaml,
  vistos.yaml y HOLDOUT-EXPOSICIONES.md»). El yaml está fijado por su sha256
  (`tests/unit/test_premisa_costes.py`:152-153) y no se toca.
- **(d)** `CLAUDE.md`:163-165 ya llevaba la frase de ADR-0100 «Impacto» («Además, por ADR-0100, los
  meses de 2024 del backtest con costes del trader son de construcción para la premisa […] y se
  leen solo desde su rama de entrada»), y `docs/runbooks/MIRAR-EL-MATERIAL.md` también (:124, en la
  regla del material recibido, y :137-138, en la lista de meses de construcción por su ADR). Los
  textos de la guardia que nombran meses sin año, verificados:
  - el docstring, `.claude/hooks/guardia.py`:16-17 («-enero, abril, julio y agosto, y solo
    mientras ninguno tenga un dia reservado-»);
  - `R_LIBRO`, :103-109, con los meses en :106 («solo enero, abril, julio y agosto son material de
    DESARROLLO»);
  - el comentario sobre `MESES_DE_DESARROLLO`, :349-352: no enumera los meses, solo nombra
    «Julio» (:350) sin año; la tupla, :353.

### 0.3 El material, sin abrir nada

**La carpeta que da el encargo no existe**: `ls C:\Users\USER\Desktop\backtest-costes-2024\enero\`
da «No such file or directory». El material está directamente en
`C:\Users\USER\Desktop\backtest-costes-2024\`, y se listó esa carpeta y ninguna otra del
Escritorio (nombres, bytes y fechas de modificación, reloj local -05:00):

| Fichero | Bytes | Modificado | sha256 |
|---|---|---|---|
| `2026-11-27 17-43-40.mp4` | 8 466 951 917 | 2026-11-28 12:00:29 | `b3d2df593e93ec084ebdd7f52b9f239be9af9a5237a3e0e9fb5e75c79eb4f842` |
| `backtesting-analytics_ENERO_2024.xlsx` | 16 940 | 2026-11-28 12:31:03 | `3e7c874f8a731a442cc4dac2506131aabf416a98aabdaa0b8f4dccc46c2762dc` |
| `WhatsApp Image 2026-11-27 at 8.16.38 PM.jpeg` | 116 806 | 2026-11-28 12:31:12 | `2381374c8ce0a9bd1e8e31367e95d59cb9d62e77db1d91b849b76310b5e6488d` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PM.jpeg` | 112 515 | 2026-11-28 12:31:17 | `2a025a62ed34c51fd35d6ac86a8ca6f7e6fd68cacf5781d02d3e4c699bb9d874` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PMa.jpeg` | 86 414 | 2026-11-28 12:31:35 | `e8b799b43dcda0579582086f612105a745100ba68c7417157ef16bf8c27524f6` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PMada.jpeg` | 109 395 | 2026-11-28 12:31:40 | `271f3e776e0b95105b55a0b6c1661032ba6fab7033209c69a6620516baf9544d` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PMasdasd.jpeg` | 101 071 | 2026-11-28 12:31:50 | `98f2b961edf0580de7410068d20390c996c74babc01c6d4564150a92c0169480` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PMs.jpeg` | 90 339 | 2026-11-28 12:31:27 | `5dedb3583c844ed289d1d465fcbdb2706fcbe8084069f979ee557e27428272b2` |
| `WhatsApp Image 2026-11-27 at 8.16.39 PMsadsad.jpeg` | 107 595 | 2026-11-28 12:31:44 | `143e00d23aeca242d8eb39b44295ebe6769583756ed464fba0f1bd48f955ecc3` |

- **Además del vídeo y del libro hay SIETE imágenes** (`WhatsApp Image …jpeg`). No se abrió
  ninguna, ni miniatura: pueden ser capturas de Analytics de FX Replay, que no se abren nunca
  (ADR-0038), o la «configuración exportada» de «Cuándo vale»; no se sabe sin abrirlas, y no se
  abren para saberlo. No se copian al corpus. Que lo son o no lo dice Aleks, si lo sabe.
- **Del vídeo, `ffprobe` de la cabecera** (sin extraer nada): contenedor mp4 (`iso4`), duración
  10 979,97 s (3 h 3 min), dos pistas: vídeo h264 y **una pista de audio** aac, 48 kHz, 2 canales,
  de 10 979,90 s; `encoder=OBS Studio (33.0.3)`, `creation_time=2026-11-27T16:43:40.000000Z`
  (el nombre del fichero, `17-43-40`, es esa hora en UTC+1). El vídeo no se abre ni entra al
  corpus en esta rama.

### 0.4 Lo pedido a Aleks

Pedido en el terminal el 2026-11-28, con la ruta corregida (§0.3):
1. que copie SOLO el libro, sin renombrarlo, a
   `corpus/Estrategia del trader/Material adicional de su operativa/Backtest enero 2024/`, después
   de que acabara el `make check` de la apertura (para que nada escribiera en el repo mientras
   corría), con el comando de PowerShell dado para lanzarlo con «!»; las siete imágenes y el vídeo
   no se copian;
2. que lea él, una sola vez, la fecha mínima y la máxima de `dateStart` y nada más.

Después del auditor (§0.6, hallazgo 1), y antes de que lea las fechas, se le pidió decidir cómo
queda escrita la excepción a ADR-0039 §1: (a) una NOTA en ADR-0039 §1 en esta rama, ampliando el
contrato, como la de julio, citando la decisión del consultor del 2026-11-28; (b) que la decida el
consultor (un ADR corto o su NOTA dictada); o (c) que no lea las fechas y la comprobación de que el
libro es solo de enero la haga D5, ya con el libro declarado (con el límite de que el lector no
cuenta las filas de los días que no se le piden). Recomendado: (b), o (a) si el consultor no está.

Sus respuestas, tal cual:
1. La copia. El primer comando, de PowerShell, no corrió: el «!» de esta sesión va a Bash, y la
   barra final dejó una comilla abierta («/usr/bin/bash: eval: line 1: unexpected EOF while
   looking for matching `"'»), sin crear nada. Con la forma de Bash que se le dio después,
   Aleks lanzó `mkdir -p "/c/Users/USER/Desktop/Bot v3/corpus/Estrategia del trader/Material
   adicional de su operativa/Backtest enero 2024" && cp -p
   "/c/Users/USER/Desktop/backtest-costes-2024/backtesting-analytics_ENERO_2024.xlsx" "…/Backtest
   enero 2024/"`, sin salida. La copia: 16 940 bytes y sha256 `3e7c874f…62dc`, el del original
   (`sha256sum` de los dos). No hay PARADA (a).
2. Las fechas, con la decisión (b) y la NOTA del consultor (§R), tal cual las pegó: «mínima:
   2024/01/02 07:50:30» y «máxima: 2024/01/29 08:39:10». Leídas por Aleks el 2026-11-28 sobre el
   ORIGINAL del Escritorio, con la hoja abierta en Excel mirando solo la columna `dateStart`,
   una vez, cerrando sin guardar. Las dos caen en enero de 2024: **no hay PARADA (g)**. Después,
   el original sigue con el sha256 de §0.3 (`3e7c874f…62dc`) y la misma fecha de modificación
   (2026-11-28 12:31:03), y no hay ningún fichero de bloqueo `~$…` a su lado (listado de la
   carpeta). Declarado en HOLDOUT-EXPOSICIONES el mismo día.

### 0.5 El terreno

**La guardia.** Lo que decide si un libro se lee:
- `_MES` (`.claude/hooks/guardia.py`:394) busca el nombre de un mes en minúsculas, sin letras
  pegadas, y hasta tres no-dígitos antes del año; `mes_de` (:621-625) da `AAAA-MM` solo si hay año.
- `motivo_fichero` (:627-642) cierra, ESTÉ DONDE ESTÉ, todo fichero con extensión de libro y
  `backtesting-analytics` en el nombre cuyo mes no esté en `meses_legibles` (:634-637), con
  `regla_del_mes` (:713-716): `R_LIBRO` si el mes tiene días reservados, `R_SIN_ABRIR` si no.
- `_motivo_material` (:674-684), dentro del material adicional: toda imagen, `R_CAPTURA`; luego la
  carpeta `Backtest <mes>`; luego un libro suelto de un mes no legible.
- `_motivo_backtest` (:686-700): la carpeta `Backtest <mes> <año>` de un mes no legible, ella misma
  y todo lo de dentro.
- `meses_legibles` (:436-438) = `MESES_DE_DESARROLLO` (:353) menos los meses con días reservados.

**Con qué regla quedan hoy el nombre real del libro y su carpeta, medido sin leer el libro.** La
medida directa con la `Politica` en un guion la negó la propia guardia, dos veces, y no se rodeó:
- un guion que nombraba la carpeta del material adicional: «el codigo nombra la carpeta corpus/
  Estrategia del trader/Material adicional de su operativa, que contiene material protegido»
  (`R_CAPTURA`);
- el mismo guion sin la carpeta, con el nombre del libro y la ruta del Escritorio: «el codigo
  nombra backtesting-analytics_ENERO_2024.xlsx» con **`R_SIN_ABRIR`**.

Esa segunda negativa ES la medida: la guardia de `main` lee `backtesting-analytics_ENERO_2024.xlsx`
como un mes con año (si `mes_de` no le diera mes, el libro no se cerraría por su nombre:
:634-637), que no es legible y no tiene días reservados (`regla_del_mes` → `R_SIN_ABRIR`). Por la
regex, `_enero_2024` da `2024-01` (el `_` no es letra y cuenta entre los tres no-dígitos). **No hay
PARADA (b).** La carpeta `Backtest enero 2024` da `2024-01` por la misma regex y hoy cierra todo lo
de dentro con `R_SIN_ABRIR` (`_motivo_backtest`). Lo de antes y después de D1, caso a caso, lo fijan
los tests nuevos de D1 (§D1), que son el instrumento con que la guardia se mide en este repo.

**Lo que hace D1 fuera del repo** (hallazgo 4 y 5 del auditor, comprobado en :579-602 y :634-637):
la carpeta del Escritorio no lleva ningún anclaje de estructura, así que la guardia no protege ni
el vídeo ni las siete imágenes de allí; y el libro, que se decide por su NOMBRE, se abre allí en
cuanto 2024-01 entra en la lista. La defensa en el Escritorio es la disciplina (ADR-0038): la
sesión no abre nada de esa carpeta.

**Los tests que fijan la lista o la comparan con `main`** (repetido en D1 con la lista cambiada):
- rompen `test_la_politica_lee_los_repartos_las_sesiones_y_los_meses`
  (`tests/unit/test_guardia_claude.py`:138, el conjunto de :145),
  `test_contra_el_repo_real_ve_lo_mismo_que_el_codigo` (:148, el de :165) y
  `test_la_guardia_frente_a_la_de_main_caso_a_caso` (:432; espera los cambios de julio de 2026,
  :470-474, y su matriz `_NOMBRES_DE_MES`, :362-384, no tiene meses de 2024);
- no rompen `test_un_mes_de_desarrollo_con_un_dia_reservado_deja_de_ser_legible` (:187),
  `test_julio_se_lee_y_lo_demas_sigue_cerrado` (:213), `test_el_libro_de_julio_se_lee_en_el_repo_real`
  (:480) ni los dos de la lista blanca de `tests/unit/test_cuarentena_por_condicion.py` (:274 y
  :289): 2024-01 no tiene casos ni está en `meses_reservados.yaml`, así que el cruce sale vacío.
- **Otro que rompe, fuera de la guardia: `tests/contract/test_libros.py`:161**
  (`test_el_registro_real_declara_enero_mayo_julio_agosto_y_abril_y_nada_mas`): lee el mes de la
  palabra en mayúsculas del nombre (`[A-Z]{4,}`), y con el libro de enero de 2024 declarado habría
  dos `ENERO`, la lista no casaría y el diccionario `formatos["ENERO"]` chocaría. Se pone al día
  en el commit de D4 y entra al contrato en ese commit, como en julio (`ENTRADA-JULIO.md`:526-531).

**Las velas.** Julio de 2026: `data/manifests/eurusd-m1-2026-07-aa162170.yaml`, `proveedor:
dukascopy` (:47), `simbolo: EURUSD` (:50), `escala: 100000` (:19), `tipo_precio: BID` (:52),
`huso_datos: UTC`; el id lleva el hash que añade `data download` (`cli.py`:3552, «el id anade
-hash8»). Lo que los leen:
- `make check`: el sesgo solo recorre la construcción (`test_sesgo_rango_real.py`:41-44) y
  `knowledge validate` comprueba que ningún manifiesto commiteado cambió
  (`validation/knowledge.py`:913-926); ningún test fija la lista real de manifiestos.
- el kit: `manifiestos_del_prefijo` (`src/botsito/cases/paquete.py`:593-614) devuelve, SIN
  `datasets` (un paquete nuevo), todos los del prefijo `eurusd-m1-` (:603-609), así que un
  `kit build` nuevo metería enero de 2024 en el universo; la cobertura no lo excluye, y solo lo
  saca `vistos.yaml` (:586-588). Con `datasets` (un paquete existente, `kit check`, fidelidad) usa
  su lista congelada y no cambia. Por eso hace falta la entrada de `vistos.yaml`: no la exige
  ningún check (`kit check` del paquete de la sesión 1 recompone con sus datasets congelados, y un
  `visto_el` posterior a su sesión no cuenta para él), sino ADR-0100 §2 y que un `kit build` NUEVO
  no sortee enero de 2024.

**El huso** (D3):
- la cabecera de `knowledge/corpus/libros.yaml` (:10-13) y `knowledge/corpus/criterio_huso.yaml`
  (margen 2 puntos, UTC frente a Europe/Madrid, decide >= 0.90 con el otro <= 0.50);
- `scripts/huso_por_velas.py` mide los días `dev` de los repartos; `medir` (:199-221) cuenta una
  fila sin vela en el total y no dentro;
- `anexos/RELOJ-INVIERNO/huso_enero.py` y `anexos/ENTRADA-JULIO/huso_julio.py` repiten el método
  sobre TODOS los días de un mes sin reparto. Su `vela_de` (`huso_julio.py`:109-118) da `None` con
  `.get` para un minuto sin vela (cuenta «sin vela»), pero busca el dataset del MES DEL INSTANTE
  (:110-112): un instante de otro mes iría a por otro manifiesto, y si no lo hay, falla. D3 dice «no
  se busca otro dataset», así que el anexo nuevo lo adapta: solo el dataset del mes del libro.
- Riesgo que el encargo no prevé (hallazgo 8 del auditor, sin medir): las velas son BID y el margen
  es de 2 puntos; el backtest se hizo con 0,2 pips de spread (ADR-0100 §2), que son 2 puntos. Si FX
  Replay pone las compras al ask (V01, abierta), sus entradas quedan en el borde del margen: más
  riesgo de NO CONCLUYENTE (PARADA (d)).

**`corpus inventory`** escribe siempre `manifest.yaml` (`cli.py`:206): no tiene modo seco. Lo que
metería se mide sin escribir con `corpus check`, que lista lo «no inventariado»
(`corpus/inventario.py`:421-425): hoy, «OK: el corpus coincide con el manifiesto (tamanos)», así
que con el libro copiado debe salir solo él. `corpus` no está en `make check` (`Makefile`:82), así
que copiar el libro no rompe los sellos de los commits de antes del inventario.

**`vistos.yaml`**: una entrada de `meses` lleva `mes`, `motivo`, `fuente` y `visto_el`
(`paquete.py`:396-404; la cabecera de `vistos.yaml`, `visto_el` obligatorio). `kit check` exige
`--sesion` (`cli.py`:3286-3287): el único paquete es `2026-09-09-sesion-01`, así que el comando es
`uv run botsito kit check --sesion 2026-09-09-sesion-01` (corregido en el contrato en el commit de
D0). Su salida antes y después de la entrada, en D4.

### 0.6 El auditor

El subagente `auditor-encargo` contrastó el encargo con el repo: 47 afirmaciones, 33 correctas,
4 incorrectas y 10 con matiz. Lo que cambia el trabajo:

1. **(ALTA) Que Aleks lea la mínima y la máxima de `dateStart` ANTES de declarar el libro es una
   excepción a ADR-0039 §1** («Ningún libro de backtest del trader se lee sin su formato y su huso
   declarados», `docs/adr/0039-…md`:17-24), y sus dos NOTAS la acotan a marzo (ADR-0046, :26-30) y
   a julio de 2026 (ADR-0078, :32-36). En julio fue un hallazgo de la fase 0 y se resolvió con un
   ADR y una NOTA (`ENTRADA-JULIO.md`:192-194 y :306). Aquí no hay ni lo uno ni lo otro, el encargo
   dice «Ningún ADR nuevo» y ADR-0039 no está en el contrato. Comprobado por la sesión. Se le
   pregunta a Aleks (§0.4); hasta su respuesta no lee las fechas.
2. **(ALTA) El precedente que cita §1 para D0** («como en la respuesta del consultor a la PARADA de
   `trabajo/entrada-julio`, punto 9») se resolvió con un ADR (ADR-0078) y su NOTA, no con un
   recuadro; y ADR-0100 es una «Decisión de Aleks» (:9), mientras el recuadro la atribuye al
   consultor. El recuadro se escribe con el texto del encargo, y la diferencia queda en
   Desviaciones.
3. **(MEDIA) El recuadro va solo al final de §2**: «Impacto» (:264 tras el recuadro; :258 en `main`, «entra por su propia rama, que
   aplica §2 a §4 tal cual») y `PREMISA-COSTES.yaml`:27 (`entra`, fijado por su sha) siguen
   diciendo una sola rama. Desviaciones.
4. **(MEDIA) La ruta del material**, `…\enero\`, no existe, y hay siete imágenes (§0.3).
5. **(MEDIA) D1 abre el libro en la guardia antes de que Aleks confirme sus fechas** (la guardia que
   corre es la del árbol de trabajo). La sesión no lo lee hasta entonces, y lo dice aquí.
6. **(MEDIA) `kit check` sin `--sesion` no se ejecuta**: corregido en el contrato.
7. **(MEDIA) `tests/contract/test_libros.py` no estaba en el contrato**: entra con D4.
8. **(MEDIA, sin medir) el spread frente al margen del huso** (§0.5).
9. **(BAJA) De `avgClosePrice` y `dateEnd` el lector no tiene modo «solo la cabecera»**: lo que se
   pide como cabecera vuelve con su valor en cada fila (`corpus/libro.py`:203-204). El anexo de D5
   los quita de cada fila en cuanto el lector la devuelve, sin mirarlos.
10. **(BAJA) `vela_de` de `huso_julio.py`**: adaptado (§0.5).
11. **(BAJA) La entrada de `vistos.yaml` no la exige ningún check** (§0.5).
12. **(BAJA) La regla 2 de `CLAUDE.md` es para guiones que escriben**; los anexos de D3 y D5
    escriben su salida en el fichero de `--salida`, y la raíz va por argumento igual.

## R. Respuesta del consultor a las dos preguntas (2026-11-28), tal cual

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

Y su añadido, tal cual:

> AÑADIDO DEL CONSULTOR (2026-11-28) a la respuesta anterior, punto 3. Cópialo tal cual al informe.
>
> Aleks confirma que las siete imágenes de WhatsApp de backtest-costes-2024\ son capturas del resumen de FX Replay con sus métricas, es decir, capturas de Analytics: prohibidas en bloque (CLAUDE.md, punto 3; ADR-0037). No se abren, no se copian al corpus ni a ninguna carpeta del repo, y ninguna rama las toca nunca; en el informe solo su nombre, sus bytes y su sha256. La fila de HOLDOUT del día declara que el trader las envió por su cuenta con el backtest de enero de 2024 (ADR-0100 §2: se declara el mismo día y la lectura sigue siendo la de aquí), que la sesión no las abrió y que Aleks tampoco las miró. Para la orden de cierre: que la rama del vídeo y la de julio nombren estas siete imágenes como excluidas.

### Cómo se aplicó

1. **La NOTA**, en un commit propio, antes de leer ninguna fila del libro: al final del §1 de
   `docs/adr/0039-ningun-libro-se-lee-sin-su-formato-y-su-huso.md`, debajo de las dos NOTAS,
   tal cual, con la sangría de las otras dos y sin tocar el cuerpo. El contrato gana esa ruta
   en `rutas_permitidas`, con su motivo, en el mismo commit; `docs/adr/` no está en
   `rutas_protegidas` (`scripts/contrato_rama.py`, «CONTRATO: … dentro del contrato»).
   **Quién cita las NOTAS de ADR-0039 §1** (búsqueda de `ADR-0039`, `0039-ningun`, «excepción
   acotada» y las NOTAS de ADR-0078 en `tests/`, `CLAUDE.md`, `docs/runbooks/`, `scripts/` y
   `.claude/`): solo `CLAUDE.md`:187 y `docs/runbooks/ENTRADA-MARZO.md`:21, y los dos nombran la
   de MARZO en su propio contexto («para marzo, ADR-0046 §6a, excepción acotada a ADR-0039 §1»);
   la de julio de 2026 tampoco la nombra nadie, y ningún test fija el contenido de ADR-0039 ni
   cuenta sus NOTAS (los que citan ADR-0039 lo hacen por el registro de libros). **Ninguno
   necesita nombrar la nueva**: no se propone nada para el cierre por este punto.
2. **Las fechas**: en §0.4, tal cual, con las dos comprobaciones de sha256 y la de `~$`; y en
   la fila de HOLDOUT del día, antes del `make check` del commit de la NOTA. D5 sigue contando
   los días laborables sin filas.
3. **La ruta del material**: desviación declarada, con el error del consultor (Desviaciones; y
   la línea para ERRORES-RECURRENTES, en «Para la orden de cierre»). **Las siete imágenes**:
   capturas de Analytics según Aleks; solo nombre, bytes y sha256 (§0.3), no se abren, no se
   copian; declaradas en la fila de HOLDOUT del día como enviadas por el trader por su cuenta,
   sin abrir por la sesión ni mirar por Aleks.
4. **D6**: Aleks pegó en la sesión su mensaje al trader con la pregunta (§D6); la respuesta del
   trader no ha llegado.
5. **El inventario** ya estaba corrido y commiteado (a4b47d27) cuando llegó la respuesta: su
   diff de `manifest.yaml`, en §D4; solo el libro, sin PARADA (e).

## R2. Respuesta del consultor a la PARADA (c) (2026-11-29), tal cual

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

### Cómo se aplicó

- **La fila de HOLDOUT del 2026-11-29**, antes del primer `make check` del día: lo que Aleks
  informa (una sola hoja, «analytics», con `dateStart` en la columna 2) y lo que se lee hoy.
- **`vistos.yaml` (punto 3)**, en su propio commit con `Fuente: ADR-0100`: la entrada 2024-01
  con la `fuente` y el `visto_el` dictados. `kit check --sesion 2026-09-09-sesion-01` da la
  MISMA salida antes y después (sha256 `aafe403a…` las dos, el mismo que el 2026-11-28). Commit
  90edf92c (con la fila de HOLDOUT del día y esta respuesta en el encargo y en el informe, que no
  son datos: la entrada de `vistos.yaml` es lo único de `knowledge/` del commit).
- **Punto 1, la pestaña**: los anexos de D3 y D5 llevan `PESTANA_ENERO_2024 = "analytics"` con
  un comentario que cita esta respuesta; los controles de 2026 siguen con `PESTANA_OPERACIONES`.
  Y el anexo de D3 dice ahora el mensaje del lector tal cual: solo «no casa con ningun formato»
  hace probar el formato siguiente (la lección del 2026-11-28).
- **Punto 2, D3**: lanzado por Aleks con «!» (comando exacto dado). **PARADA (c) otra vez**: el
  lector no encuentra la pestaña `analytics` (§D3). Por la regla de la casa («si la medida la
  contradice, gana la medida y se dice con su nombre»), no se prueba otro nombre: probar nombres
  hasta que uno case es lo que ADR-0039 §1 prohíbe con los formatos. Los tres controles,
  COINCIDEN como el día 28. **D4 (`libros.yaml`) y D5 no se hacen**: el anexo de D5 queda escrito
  como pide el punto 2 (las seis cabeceras solo para el sábado 2024-01-06, y el resto con
  `dateStart`, `side`, `entryPrice` e `initialSL`), sin correr. `mensaje_del_lector.py` no se
  vuelve a lanzar; su desviación, en Desviaciones 7, y su lección, en la fila de
  ERRORES-RECURRENTES propuesta.
- **Punto 1, la medida de §3 en la rama de julio**: propuesto en «Para la orden de cierre».
- **Punto 4, D6**: sin respuesta del trader; pendiente.
- **La tercera viñeta del punto 1 (el texto de la `medida` de `libros.yaml`)**, parada con D4
  hasta el 2026-11-29 (b1 de la segunda pasada del revisor). Al declarar el libro no se copia tal
  cual, porque el nombre exacto de la pestaña es `Analytics`: la `medida` dice «Pestaña: Analytics
  (unica hoja; Aleks la nombro analytics el 2026-11-29 y su nombre exacto, con mayuscula, sale
  del diagnostico de estructura autorizado por el consultor; los libros de 2026 traian
  backtesting-analytics)» (Desviación 13).

## R3. Respuesta del consultor a la segunda PARADA (c) y a la segunda pasada del revisor (2026-11-29, 2.ª), tal cual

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

### Cómo se aplicó

1. **El diagnóstico de estructura**: `anexos/ENTRADA-ENERO-2024/estructura_enero_2024.py`, solo
   con la biblioteca estándar, con la raíz y la salida por argumento, que comprueba el sha del
   libro antes de leer y del zip lee solo `[Content_Types].xml` y `xl/workbook.xml` (de
   `xl/worksheets/sheet1.xml`, solo si existe). Lo lanzó Aleks con «!». Su salida, tal cual
   (`estructura_enero_2024.txt`):

   ```
   LIBRO: 3e7c874f8a73... (el autorizado)
   xl/workbook.xml: elemento raiz 'workbook'; espacio de nombres 'http://schemas.openxmlformats.org/spreadsheetml/2006/main': el transicional, el que reconoce el lector (_NS)
   elementos `sheet`: 1
     sheet 1: name='Analytics' (espacio de nombres 'http://schemas.openxmlformats.org/spreadsheetml/2006/main')
   existe xl/worksheets/sheet1.xml: si
   ContentType del cuaderno ([Content_Types].xml, PartName /xl/workbook.xml): 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml'
   ```

   Es el **caso (i)**: el espacio de nombres de siempre, una sola hoja, y su nombre exacto
   difiere de «analytics» solo por la mayúscula. El `ContentType` se da tal cual, sin clasificarlo:
   ni el anexo ni este informe miden si un xlsx estricto usa otro (a4 de la tercera pasada del
   revisor); el caso (i) se decide por el espacio de nombres, que es el transicional. `PESTANA_ENERO_2024 = "Analytics"` en los anexos de D3 y D5,
   y D3, D4 y D5 siguen sin preguntar.
2. **D3** (lanzado por Aleks): Europe/Madrid 87/93 (93,5 %) frente a UTC 9/93 (9,7 %): veredicto
   Europe/Madrid, sin PARADA (d) (§D3). **D4**: `libros.yaml` declara el libro (§D4). **D5**
   (lanzado por Aleks): §D5.
3. **La segunda pasada del revisor**: a1, la frase corregida en el informe (§D5) y en el anexo
   de D5 (docstring y comentario de `DIA_SIN_OPERACIONES`), tal como la dejó el consultor; a2,
   en §D3 (qué salida es de qué versión del anexo); a4 y a5, en la fila de HOLDOUT del
   2026-11-29 que lleva este commit («Escrita tarde para el 2026-11-28» y la segunda simulación y
   la pasada del revisor); a6, las citas de «leer estructura» dicen ahora ADR-0039 §1, que es lo
   que impide leer un libro sin declarar, y ADR-0037 §5 solo para «seleccionar y no enumerar»;
   b1, en «Cómo se aplicó» de §R2.
4. **a3, `visto_el: "2026-11-27"`**, en el commit de D4 y D5, con el trailer `Fuente: ADR-0039,
   ADR-0100` (que lleva ADR-0100; Desviación 16); `kit
   check --sesion 2026-09-09-sesion-01`, la MISMA salida antes y después (sha256 `aafe403a…`).
   **La razón dictada no casa con la medida, y gana la medida**: la respuesta dice que «las
   fechas de modificación del vídeo y de las capturas (0.3) demuestran el 27», y en §0.3 las
   fechas de modificación son del 2026-11-28, entre las 12:00 y las 12:31 (reloj local; por qué
   tienen esa fecha no está medido, a2 de la tercera pasada del revisor). Lo que demuestra el 27 son los NOMBRES de los ficheros (las
   capturas, `WhatsApp Image 2026-11-27 at …`; el vídeo, `2026-11-27 17-43-40.mp4`) y el
   `creation_time` del vídeo (`2026-11-27T16:43:40Z`). Por eso la `fuente` añade «nombres y
   metadatos de los ficheros entregados … (ENTRADA-ENERO-2024.md, 0.3)» en vez de «fechas de
   modificación», y un comentario en `vistos.yaml` lo dice (como la corrección de septiembre). La
   decisión, el 27, no cambia. El motivo y la `fuente` siguen diciendo la entrega a Aleks del 28.

## D0. La excepción, donde está la regla (commit d7299e8b)

- Al final de ADR-0100 §2 (`docs/adr/0100-la-premisa-se-mide-con-costes.md`, tras «Cómo entra»),
  el recuadro con el texto del encargo, en la forma de los recuadros de la casa (`> **RECUADRO
  (…).**`), sin tocar el cuerpo.
- En `CLAUDE.md`:163-166, «y se leen solo desde su rama de entrada» pasa a «y se leen solo desde
  sus ramas de entrada (ADR-0100 §2, recuadro del 2026-11-28: la de enero de 2024, sin medidas, y
  la de julio de 2024, con las de los dos meses)». Ningún test fija la frase (búsqueda de «rama de
  entrada» en `tests/`: solo un comentario de `test_kit.py`:378, de otro tema).
- En el mismo commit, el contrato corrige su comprobación `kit check`, que exige `--sesion`
  (hallazgo 6 del auditor).

## D1. La guardia y sus tests (commit f30c8e08)

**El cambio** (`.claude/hooks/guardia.py`):
- `MESES_DE_DESARROLLO` gana `"2024-01"` (:357), con el comentario del encargo y una línea que
  enumera los meses con su año (:350-356). Solo 2024-01: julio de 2024 entra en su rama.
- Los textos que nombraban meses sin año dicen ahora «enero, abril, julio y agosto de 2026, y enero
  de 2024 por ADR-0100»: el docstring (:16-18) y `R_LIBRO` (:106-107). Lo que deciden no cambia: lo
  comprueba la comparación con `main`, que compara por el NOMBRE de la regla.

**Los tres tests que rompían, puestos al día a la vista** (`tests/unit/test_guardia_claude.py`):
- `test_la_politica_lee_los_repartos_las_sesiones_y_los_meses` y
  `test_contra_el_repo_real_ve_lo_mismo_que_el_codigo`: el conjunto de `meses_legibles` gana
  `2024-01`, con un comentario que nombra la rama.
- `test_la_guardia_frente_a_la_de_main_caso_a_caso`: la matriz `_NOMBRES_DE_MES` gana `2024-01` y
  `2024-07`, y lo esperado pasa a ser lo de enero de 2024 que no es imagen (antes, julio de 2026).

**Tests nuevos, que rompen a propósito en los dos sentidos** (dos funciones; el recuento de
`PROJECT_STATE.md` pasa de 2249 a 2251, pedido por `state check`):
- `test_enero_de_2024_se_lee_y_lo_demas_sigue_cerrado`, sobre el repo sintético, con la grafía REAL
  del libro (`Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx`) y con la de la matriz
  (`backtesting-analytics ENERO 2024.xlsx`):
  - el libro (las dos grafías) y lo que no es libro ni imagen se leen por Read y por `cat`, y la
    carpeta deja de cerrarse (`motivo_carpeta_backtest` → None); `mes_de` da 2024-01 para los dos
    nombres y para la carpeta;
  - las imágenes (la grafía de las de WhatsApp y un `.png`) siguen en `R_CAPTURA`, se niega `cat`
    y pasa `sha256sum`;
  - julio de 2024 (las dos grafías), febrero y marzo de 2026 y diciembre de 2025 siguen en
    `R_SIN_ABRIR`;
  - roto (1): sin 2024-01 en la lista, el libro, lo de dentro y la carpeta vuelven a `R_SIN_ABRIR`;
  - roto (2): con julio de 2024 y los otros en la lista, se abrirían;
  - roto (3): sin sus extensiones en `EXT_IMAGEN`, las imágenes se abrirían;
  - roto (4): un día de enero de 2024 (inventado) en una partición reservada cierra el libro y la
    carpeta con `R_LIBRO`.
- `test_el_libro_de_enero_de_2024_se_lee_en_el_repo_real`: con los repartos REALES, el nombre real
  del libro y su carpeta no se cierran.
- Además, `test_cada_bloqueo_cita_su_regla_en_el_repo_real` gana dos casos: una imagen de
  `Backtest enero 2024` (`R_CAPTURA`) y el libro de julio de 2024 (`R_SIN_ABRIR`).

`tests/unit/test_cuarentena_por_condicion.py` no se toca: sus dos tests de la lista blanca (:274 y
:289) pasan con 2024-01 porque no tiene ningún caso ni está en `meses_reservados.yaml`.

**La comparación caso a caso con la guardia de `main`**
(`anexos/ENTRADA-ENERO-2024/guardia_caso_a_caso.txt`, la salida del test con `-s`): 174 rutas;
cambian **8**, y todas son de enero de 2024 y no son imagen: pasan de `R_SIN_ABRIR` a legible.

| Ruta (bajo el material adicional, salvo la última) | main | rama |
|---|---|---|
| `Backtest enero 2024/backtesting-analytics ENERO 2024.xlsx` | R_SIN_ABRIR | legible |
| `Backtest enero 2024/video.mp4` | R_SIN_ABRIR | legible |
| `Backtest enero 2024/notas.txt` | R_SIN_ABRIR | legible |
| `Backtest Enero 2024/backtesting-analytics_ENERO_2024.xlsx` | R_SIN_ABRIR | legible |
| `Backtest Enero 2024/grabacion.mkv` | R_SIN_ABRIR | legible |
| `operaciones enero 2024.csv` | R_SIN_ABRIR | legible |
| `backtesting-analytics ENERO 2024.xlsx` | R_SIN_ABRIR | legible |
| `para-revisar/backtesting-analytics ENERO 2024.xlsx` (fuera del material) | R_SIN_ABRIR | legible |

No cambian: las tres imágenes de enero de 2024 (`R_CAPTURA` en las dos), las once rutas de julio
de 2024 (`R_SIN_ABRIR` o `R_CAPTURA` en las dos) y todo lo demás (por regla: 35 legibles, 46
`R_CAPTURA`, 3 `R_CUARENTENA`, 1 `R_HOJA`, 1 `R_HOLDOUT`, 24 `R_LIBRO` y 56 `R_SIN_ABRIR`, iguales).
La última fila es la regla de siempre: un libro se decide por su nombre esté donde esté
(`motivo_fichero`, :634-637), igual que julio de 2026 desde su rama.

## D2. Las velas (commit 9d8b3bb0)

- `uv run botsito data download --dataset eurusd-m1-2024-01 --simbolo EURUSD --escala 100000
  --desde 2024-01-01 --hasta 2024-01-31` (el símbolo y la escala de julio de 2026). El primer
  intento salió con «HTTP Error 503: Service Unavailable» de Dukascopy en un día; el segundo, con
  la caché de lo ya bajado, dio «OK: data/manifests/eurusd-m1-2024-01-ee022c0a.yaml
  (eurusd-m1-2024-01-ee022c0a) · 31688 velas M1 en 1 ficheros; dias presentes 31, ausentes 0, sin
  datos 4; planas descartadas 12952 (108 dentro de sesion); huecos >= 60 min: 4».
- `uv run botsito data check --dataset eurusd-m1-2024-01-ee022c0a --hashes`: «OK:
  eurusd-m1-2024-01-ee022c0a coincide con el disco (hashes)».
- **(f), comprobada antes del commit:** `kit check --sesion 2026-09-09-sesion-01` da la MISMA
  salida antes y después del manifiesto (sha256 `aafe403a…` las dos; el paquete recompone con sus
  datasets congelados), y el `make check` del commit, los mismos 3845 tests en verde (6 xfailed)
  que el de D1, goldens incluidos. No hay PARADA (f).
- El manifiesto, en su commit, con el trailer `Fuente: ADR-0005` que pide la salida de
  `data download` (`cli.py`:2907).

## D3. El huso: Europe/Madrid (tras dos PARADAS (c))

- **El anexo** `anexos/ENTRADA-ENERO-2024/huso_enero_2024.py` repite `huso_julio.py` con lo que
  pide D3: la raíz y la salida por argumento; todos los días de enero de 2024 y ninguno más, con 0
  casos en particiones y 2024-01 fuera de `meses_reservados.yaml` comprobados dentro; las velas
  SOLO del dataset del mes del libro (un minuto que no está en él cuenta «sin vela» y no se busca
  otro dataset); UTC frente a Europe/Madrid con las cifras de `criterio_huso.yaml`, Etc/GMT-2 solo
  como dato; el formato, el único de `FORMATOS` que case con todas las filas (como enero y julio de
  2026, frente a ADR-0039 §1, que dice «nunca se prueban formatos hasta que uno parsee»: el
  precedente prueba los dos y exige que case uno solo); controles con el mismo método sobre enero,
  agosto y julio de 2026; y del libro, solo `dateStart` y `entryPrice`.
- **Quién lo ejecutó**: Aleks, con «!». La guardia lo negó a la sesión: «el codigo carga o ejecuta
  `sys.path.insert(...)`: cambia `sys.path` con un valor que no se calcula» (respuesta del
  consultor a la PARADA de la fase 0 de `trabajo/guardia-g1`, punto 9). Es la raíz por argumento
  que pide la lección del encargo: la guardia no puede saber qué carga. No se rodeó (encargo,
  «Lecciones»: «el guion del huso … dale a Aleks el comando exacto»).
- **La salida** (`anexos/ENTRADA-ENERO-2024/huso_enero_2024.txt`):
  - enero de 2024: «FORMATOS del vocabulario que casan con todas las filas: 0 de 2» y «PARADA (c):
    no hay un unico formato que case con todas las filas». **Esa segunda línea es imprecisa**: el
    guion contaba como «no casa» cualquier error del lector que no fuera de columnas. El
    diagnóstico `anexos/ENTRADA-ENERO-2024/mensaje_del_lector.py` (lanzado también por Aleks)
    imprime el mensaje del lector tal cual para cada formato, y es el de la pestaña (arriba): el
    lector para en `xl/workbook.xml`, antes de las cabeceras y de ninguna fila.
  - Los tres controles, con el mismo método y todos los días de su mes, COINCIDEN: enero de 2026
    UTC 58/58 (100 %) frente a Europe/Madrid 2/58 (3,4 %; Etc/GMT-2 3/58); agosto de 2026 UTC 47/47
    (100 %) frente a 1/47 (2,1 %); julio de 2026 Europe/Madrid 71/72 (98,6 %) frente a UTC 5/72
    (6,9 %; Etc/GMT-2 71/72). Ninguna fila sin vela. Y con la herramienta de `main` sobre sus días
    `dev` (§0.5): enero 58/58 frente a 2/58, agosto 47/47 frente a 1/47, julio 71/72 frente a 5/72,
    los tres COINCIDE (sus salidas, `anexos/ENTRADA-ENERO-2024/control_herramienta_enero.txt`,
    `control_herramienta_agosto.txt` y `control_herramienta_julio.txt`, copiadas al repo tras el
    hallazgo b6). El método sirve; lo que no se puede leer es el libro.
- **Sin veredicto de huso para enero de 2024**: no es NO CONCLUYENTE (PARADA (d)), es que no hay
  filas que medir.
- **El 2026-11-29**, con la pestaña `analytics` escrita antes (§R2) y el anexo ya corregido para
  dar el mensaje del lector tal cual, Aleks lo lanzó otra vez con «!»
  (`anexos/ENTRADA-ENERO-2024/huso_enero_2024-2026-11-29.txt`): «== 2024-01: libro
  3e7c874f8a73...; pestaña 'analytics'; dataset eurusd-m1-2024-01-ee022c0a» y «PARADA (c):
  backtesting-analytics_ENERO_2024.xlsx: no tiene la pestana esperada 'analytics' (no se nombran
  las que si tiene: enumerarlas seria leer estructura, ADR-0037 §5)». Los tres controles, iguales
  que el 28 y COINCIDE. El lector busca la pestaña por su nombre EXACTO entre las hojas del
  espacio de nombres de SpreadsheetML transicional (`src/botsito/corpus/libro.py`:58 y :140-147):
  lo que Aleks vio en Excel puede no casar por el nombre (mayúsculas, espacios u otro carácter)
  o porque el libro no usa ese espacio de nombres (entonces ninguna hoja casaría, se llame como
  se llame). Distinguirlo es leer un libro sin declarar (ADR-0039 §1): no se hace sin decisión.
- **El 2026-11-29, con `Analytics`**, el nombre exacto del diagnóstico (§R3), Aleks lo lanzó por
  tercera vez (`anexos/ENTRADA-ENERO-2024/huso_enero_2024-Analytics.txt`):

  ```
  == 2024-01: libro 3e7c874f8a73...; pestaña 'Analytics'; dataset eurusd-m1-2024-01-ee022c0a
  FORMATOS del vocabulario que casan con todas las filas: 1 de 2
  formato 'AAAA/MM/DD HH:MM:SS'; declarado: NO (sin entrada en libros.yaml)
  FILAS comparables: 93; sin entrada numerica: 0; descartadas por frontera de dia: no
  UTC: 9/93 = 9.7 % (0 sin vela)
  Europe/Madrid: 87/93 = 93.5 % (0 sin vela)
  Etc/GMT-2 (solo dato; 93 filas comparables con UTC): 3/93 = 3.2 % (0 sin vela)
  VEREDICTO (ADR-0039 §5, entre UTC y Europe/Madrid): Europe/Madrid
  ```

  y los tres controles, iguales y COINCIDE. **Europe/Madrid**: 93,5 % >= 0,90 y UTC 9,7 % <= 0,50
  (`criterio_huso.yaml`); no hay PARADA (d). Como julio de 2026, y no como enero de 2026 (UTC).
  El formato es el único del vocabulario que casa con todas las filas (frente a ADR-0039 §1, como
  enero y julio de 2026: se prueban los dos y se exige que case uno solo). Ninguna fila sin vela.
- **Qué salida es de qué versión del anexo** (a2 de la segunda pasada del revisor; el anexo se
  cambió después de correr, a diferencia de `mensaje_del_lector.py`): `huso_enero_2024.txt` es
  la salida del código de 4ab4c04a (sin pestaña propia, `PESTANA_OPERACIONES`, y los errores
  agrupados); `huso_enero_2024-2026-11-29.txt`, la del de 894eb718 (`"analytics"`, mensaje del
  lector tal cual); `huso_enero_2024-Analytics.txt`, la del código de este commit (`"Analytics"`),
  que es la medida que se declara.

## D4. La declaración: el inventario, `libros.yaml` y `vistos.yaml`

- **El inventario** (commit a4b47d27, `Fuente: ADR-0100`), adelantado a D3 porque solo hashea los
  bytes: `uv run botsito corpus inventory` tras la copia, y el diff de `knowledge/corpus/manifest.yaml`:

  ```diff
  @@ -29,6 +29,10 @@ ficheros:
     papel: material_adicional
     ruta: Material adicional de su operativa/Backtest Julio 2026/backtesting-analytics_JULIO_2026.xlsx
     sha256: a8cb4ef47faaccee4d0f35adb13da9001abd241a10a3ab810acc33986b41f49f
  +- bytes: 16940
  +  papel: material_adicional
  +  ruta: Material adicional de su operativa/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx
  +  sha256: 3e7c874f8a731a442cc4dac2506131aabf416a98aabdaa0b8f4dccc46c2762dc
  @@ -2314,8 +2318,8 @@ resumen:
     material_adicional:
  -    bytes: 9436152
  -    ficheros: 84
  +    bytes: 9453092
  +    ficheros: 85
  ```

  Solo el libro: no hay PARADA (e). Antes de la copia, `corpus check` daba «OK: el corpus coincide
  con el manifiesto (tamanos)»; con ella, solo «no inventariado: …/Backtest enero 2024/
  backtesting-analytics_ENERO_2024.xlsx».
- **`vistos.yaml`**: la entrada 2024-01, el 2026-11-29, en su propio commit (90edf92c), por la
  respuesta del consultor (§R2, punto 3); `kit check`, la misma salida antes y después.
- **`libros.yaml`, el 2026-11-29**: entrada nueva al final y nada más (la cabecera no se toca):
  el sha del libro, `fichero` (`Material adicional de su operativa/Backtest enero
  2024/backtesting-analytics_ENERO_2024.xlsx`, el nombre original, sin renombrar), `lecturas`
  (`AAAA/MM/DD HH:MM:SS`, Europe/Madrid), `medida` (las cifras de D3, los controles y la pestaña),
  `declarado_el: "2026-11-29"` y `fuente: [ADR-0039, ADR-0100]`.
- **`tests/contract/test_libros.py`**, al día a la vista y en el contrato en este commit:
  `test_el_registro_real_declara_enero_mayo_julio_agosto_y_abril_y_nada_mas` leía el mes de la
  palabra en mayúsculas del nombre, y con dos «ENERO» la lista no casaba (fase 0.5); ahora lo lee
  con su año, la lista gana `ENERO 2024` y fija su lectura (`AAAA/MM/DD HH:MM:SS`,
  Europe/Madrid). Pasa con la entrada nueva.
- **`vistos.yaml`**: `visto_el` pasa al 2026-11-27 en este commit (§R3, punto 4).

## D5. Lo de «Cuándo vale»

**El 2026-11-29** el anexo cambia como pide la respuesta del consultor (§R2, punto 2): la pestaña
`analytics` (después `Analytics`, §R3); las seis cabeceras se piden solo para el sábado
2024-01-06, y el resto, para todos los días, solo con `dateStart`, `side`, `entryPrice` e
`initialSL`. **Pedir un sábado garantiza que no se DEVUELVE ni se usa ningún valor de resultado,
no que no se cargue**: el lector parsea la hoja entera y convierte en diccionario las celdas de
cada fila antes de filtrar por día (`src/botsito/corpus/libro.py`, `_fila_como_dict` antes del
filtro; a1 de la segunda pasada del revisor, aceptado por el consultor).

**Lo que dio, el 2026-11-29**, lanzado por Aleks con el libro ya declarado
(`anexos/ENTRADA-ENERO-2024/libro_enero_2024.txt`), tal cual:

```
LIBRO: 3e7c874f8a73...; pestaña 'Analytics'; lecturas declaradas: [('AAAA/MM/DD HH:MM:SS', 'Europe/Madrid')]
COLUMNAS esperadas, las seis presentes: ['dateStart', 'side', 'entryPrice', 'initialSL', 'avgClosePrice', 'dateEnd'], pedidas solo para el 2024-01-06 (sabado; filas de ese dia: 0; de ['avgClosePrice', 'dateEnd'] no se mira ningun valor)
DIAS pedidos: los 31 de enero de 2024, en Europe/Madrid (huso_operativa), con ['dateStart', 'side', 'entryPrice', 'initialSL']
FILAS devueltas por el lector: 93 (las de dateStart vacio, saltadas sin contar por el lector, no estan)
sin initialSL: 0
con side que no es buy ni sell: 0
con entryPrice que no es un numero: 0
filas en sabado o domingo: 0
DIAS laborables de enero de 2024: 23; con al menos una fila: 20; sin ninguna: 3
sin ninguna fila: 2024-01-01, 2024-01-30, 2024-01-31
```

- Las seis columnas existen; del sábado pedido para la cabecera no vino ninguna fila, así que no
  se devolvió ningún valor de resultado.
- 93 filas, todas con `initialSL`, con `side` de compra o venta y con `entryPrice` numérico; ninguna
  en fin de semana. Límite: las filas con `dateStart` vacío no las cuenta el lector.
- Tres días laborables sin ninguna fila: el 1 de enero y los dos últimos del mes, el 30 y el 31,
  coherente con la fecha máxima que leyó Aleks (el 29). Sin veredicto: si el trader operó esos
  días y faltan filas, o no los operó, lo dice el vídeo, en su rama. Es lo que el encargo quería
  saber a tiempo de avisarle antes de que acabe julio.
- **El añadido del consultor del 2026-11-29**, tal cual:

  > AÑADIDO DEL CONSULTOR (2026-11-29) para trabajo/entrada-enero-2024. Cópialo tal cual al informe, en lo de D5 y en «Para la orden de cierre».
  >
  > Aleks informa hoy, 2026-11-29, que el trader le dijo por WhatsApp que el backtest de enero de 2024 PARÓ EL 29: no operó el 30 ni el 31. Así que los dos laborables sin filas del final de D5 (el 30 y el 31) no son operaciones que falten del libro, sino días que no se grabaron (el 1 es festivo).
  >
  > Decisión del consultor:
  > - Para ADR-0100 §2 («Cuándo vale»), el libro de enero cuenta para los días grabados, del 2 al 29 de enero de 2024. Que traiga todas las operaciones de esos días lo comprueba la rama del vídeo.
  > - Las medidas de §3 de la rama de julio cuentan, en enero, solo los días de mercado del 2 al 29 (no el 30 ni el 31). Esto va a «Para la orden de cierre», como herencia para la rama de julio.
  > - No se le piden al trader el 30 ni el 31: saldría un libro nuevo para dos días, y si falta N, §4 ya prevé añadir meses.
  > - La captura del mensaje del trader la copia Aleks a «Mensajes del trader» cuando pueda. Hasta entonces, en el informe va como «informado por Aleks», sin literal.

  Así que, según Aleks y sin literal todavía (la captura irá a «Mensajes del trader»), los
  días grabados son del 2 al 29 de enero de 2024; el 30 y el 31 no faltan del libro: no se
  grabaron. La comprobación de que el libro trae todas las operaciones de esos días es de la
  rama del vídeo.
- Con el libro declarado y ningún día de 2024 en una partición, son filas de construcción por
  ADR-0100 §2, no la lectura del universo de ADR-0072, que hizo Aleks en 0.4.

Lo que sigue describe la versión del 2026-11-28.

El anexo `anexos/ENTRADA-ENERO-2024/libro_enero_2024.py` está escrito y en la rama, SIN EJECUTAR:
exige la declaración en `libros.yaml` y sale con error sin ella. Hace lo que pide D5: las seis
columnas como cabeceras esperadas (de `avgClosePrice` y `dateEnd` se quita el valor de cada fila
en cuanto el lector la devuelve, sin mirarlo: el lector no tiene un modo «solo la cabecera»,
hallazgo 9 del auditor); cuántas filas, cuántas sin `initialSL`, con un `side` que no sea `buy` ni
`sell`, con un `entryPrice` que no sea un número y en fin de semana (esto último no lo pide D5:
se añadió porque una operación en sábado o domingo, sin mercado, es justo lo que el vídeo tendría
que explicar al comparar; hallazgo b4); los días laborables de enero
de 2024 con y sin filas (la lista de los que no tienen, sin recuento por día); y el límite del
lector con `dateStart` vacío. Con la pestaña que falta, también pararía en el lector. Como él, la
guardia no lo dejará ejecutar a la sesión (cambia `sys.path` con la raíz por argumento): lo lanza
Aleks.

## D6. Las condiciones de ADR-0100 §2 sobre los meses

Como hechos, con la decisión del consultor del encargo:

- **Uno de cada mitad del año** (ADR-0100 §2, :56-57): sí, enero y julio de 2024.
- **Pedidos por escrito por Aleks**: sí, por la primera vía de la regla («los que Aleks le pidió
  por escrito»): el mensaje de Aleks de las 18:00 (hora de Lima) en
  `mensaje-whatsapp-2026-11-24-1719-meses-enero-julio-2024.png` (`CONTRASTE-TRADER.md` §6.4,
  :501-504). Con sus matices, tal como los recoge §6.4: la petición era condicional («si todavía no
  arrancaste el backtest, mejor hazlo de enero y julio de 2024 en vez de junio y noviembre»); antes,
  a las 17:19, el trader había aceptado por escrito junio y noviembre de 2024 (:498-499); a la de
  las 18:00 no contestó por escrito (:505-506); y el día de esas capturas sale del «Ayer» de otra
  captura, sin confirmar por Aleks (:481-483).
- **Que el trader no los haya operado nunca en backtest**: no hay línea escrita
  (`CONTRASTE-TRADER.md` §6.4, «Dos hechos», :513-516: la petición de enero y julio no repite la
  pregunta de si ya los había hecho, y ninguna captura recoge que no). Según el encargo, Aleks se
  la pide hoy por WhatsApp, junto con la confirmación de que los meses son enero y julio de 2024.
- **Decisión del consultor** (encargo, D6): ninguna medida de §3 se calcula sin esa línea; si el
  trader dice que ya hizo alguno de los dos meses, decide el consultor antes de medir. Esta rama no
  mide nada de §3, así que no la necesita para lo suyo.
- Aleks pegó en la sesión, el 2026-11-28, el mensaje con que se la pide al trader, tal cual:

> Bro, me llegó enero, gracias. Unas cosas para julio:
> 1. Al empezar cada sesión, di en voz alta la fecha del gráfico y que tienes puesto el spread de 0,2 y la comisión de 5 USD. Si puedes, enseña la configuración un momento.
> 2. Al terminar me mandas solo el Excel completo del mes y los vídeos. Las fotos del resumen con las métricas no me las mandes, que no las puedo usar.
> 3. No borres todavía la sesión de enero en FX Replay, por si hace falta exportar algo más.
> Y para dejarlo por escrito: los dos meses son enero y julio de 2024, y ¿nunca los habías hecho en backtest antes de esto?

- La respuesta del trader, si Aleks la pega durante la rama, se copia aquí tal cual, y se
  pide su captura para «Mensajes del trader». (Pendiente.)

## Desviaciones

1. **El backtest entra en dos ramas** (encargo §1): se aparta de la letra de ADR-0100 §2 («Esa
   rama, por este orden…») y de «Impacto» («entra por su propia rama, que aplica §2 a §4 tal
   cual»), y de `CLAUDE.md` («se leen solo desde su rama de entrada»); aceptado por el consultor y
   escrito donde está la regla (D0). Con tres matices del auditor (§0.6, 2 y 3): el precedente que
   cita el encargo (`trabajo/entrada-julio`, punto 9) se resolvió con un ADR y su NOTA, no con un
   recuadro; ADR-0100 es una «Decisión de Aleks» y el recuadro la atribuye al consultor (con el
   texto del encargo, tal cual); y «Impacto» (:264) y `PREMISA-COSTES.yaml`:27 (`entra`, fijado por
   su sha) siguen diciendo una sola rama, sin recuadro.
2. **La ruta del material** del encargo (`backtest-costes-2024\enero\`) no existe: el material está
   en `backtest-costes-2024\` (§0.3). El error es del consultor, que no comprobó la ruta que le
   dieron (respuesta del consultor, punto 3). Se listó esa carpeta y ninguna otra.
3. **Siete capturas de Analytics** que el encargo no esperaba («un vídeo y el libro»): no se abren,
   no se copian, y en el informe solo su nombre, sus bytes y su sha256 (§0.3, y el añadido del
   consultor en §R).
4. **La excepción a ADR-0039 §1** para leer las fechas antes de declarar el libro no estaba en el
   encargo («Ningún ADR nuevo»): la encontró el auditor y el consultor la decidió con una NOTA
   (commit f99a268c); el contrato ganó la ruta del ADR.
5. **El orden de D4**: el inventario va antes de D3, porque solo hashea bytes y el libro ya estaba
   copiado (commit a4b47d27). Lo demás de D4, parado.
6. **Los anexos de D3 y D5, y el diagnóstico, los lanza Aleks con «!»**: la raíz por argumento que
   pide la lección del encargo hace que la guardia niegue el `sys.path.insert` (D3). No se rodeó.
7. **Un anexo que no pedía el encargo**: `mensaje_del_lector.py`, para dar con el mensaje del
   lector qué falta (PARADA (c)), porque la línea de D3 lo agrupaba mal. **Y pidió de más**
   (hallazgo b2 del revisor): pide al lector las SEIS columnas de D5, `avgClosePrice` y `dateEnd`
   incluidas, sobre todas las filas de enero de 2024, con una declaración solo en memoria y antes
   de declarar el libro. Si un formato hubiera casado, habría cargado en memoria los valores de esas
   dos columnas de resultado (sin imprimirlos) e impreso el número de filas, que es lo de D5, que
   el encargo pone después de D4; el encargo (§2 y D3) no lo cubre. No pasó: el lector paró en la
   pestaña, antes de las cabeceras (`mensaje_del_lector.txt`). Para diagnosticar bastaba pedir
   `dateStart`. El guion no se cambia después de correr, para que su salida commiteada siga siendo
   la de su código; no se vuelve a usar así.
8. **El contrato** corrigió su comprobación de `kit check` (exige `--sesion`) en el commit de D0.
9. **La guardia fuera del repo** (§0.5): en el Escritorio no protege el vídeo ni las capturas, y
   desde D1 abre el libro por su nombre. La sesión no abrió nada de allí salvo para hashear.
10. **La primera fila de HOLDOUT del día va en el commit de la apertura** (a7152f94), no en uno
    propio después (hallazgo b5): G2 no sella el primer `make check` de una rama `trabajo/*` sin
    ella (`abrir-rama`, paso 6). Y nombraba la carpeta del encargo, que no existe: la corrige, sin
    editarla, la quinta fila del día (hallazgo a2).
11. **El commit de `vistos.yaml` (90edf92c) lleva también la fila de HOLDOUT del 2026-11-29 y la
    respuesta del consultor en el encargo y el informe**, porque G2 no sella el primer `make
    check` del día sin la fila; lo único de `knowledge/` del commit es la entrada de `vistos.yaml`.
12. **Lo que Aleks vio del libro no casa con lo que lee el lector** (§D3, 2026-11-29): la pestaña
    `analytics` no la encuentra. No se prueba otro nombre.
13. **La `medida` de `libros.yaml` no copia tal cual el texto dictado de la pestaña** («pestaña:
    analytics …»), porque el nombre exacto es `Analytics` (§R2, «Cómo se aplicó»).
14. **La `fuente` del cambio de `visto_el` no copia «fechas de modificación de los ficheros
    entregados»**: la medida lo contradice (§R3, punto 4); cita los nombres y el `creation_time`.
15. **Un diagnóstico de estructura que el encargo no tenía** (`estructura_enero_2024.py`),
    autorizado por el consultor solo para este libro (§R3).
16. **D4, D5 y el cambio de `visto_el` van en un solo commit**, no en los dos que pedía el
    encargo (§6) ni en el «commit nuevo» de la respuesta: con un `make check` de 25-40 minutos por
    commit y un árbol que no sella con cambios sin estadiar, la declaración, su lectura y la fecha
    van juntas, con el trailer `Fuente: ADR-0039, ADR-0100`; lo de `knowledge/` del commit es la
    entrada de `libros.yaml` y el cambio de `vistos.yaml`.
17. **D3 corrió tres veces** (el 28 sin pestaña propia; el 29 con `analytics` y con `Analytics`):
    las tres salidas, en el anexo (§D3).

## El encargo, punto por punto

| Punto | Qué pedía | Hecho | Evidencia |
|---|---|---|---|
| 0 | Base y apertura con `abrir-rama` | Sí | «La base»; commit a7152f94 |
| 0.2 (a)-(d) | Repetir lo del ADR, los recuentos y los textos | Sí | §0.2 |
| 0.3 | El material sin abrir: nombres, bytes, fechas, sha256, `ffprobe` | Sí, en la carpeta real | §0.3 |
| 0.4 | La copia y las fechas, por Aleks | Sí, tras la NOTA | §0.4 |
| 0.5 | El terreno | Sí | §0.5 |
| 0.6 | El auditor | Sí | §0.6 |
| D0 | Recuadro en ADR-0100 §2 y frase de `CLAUDE.md` | Sí | commit d7299e8b |
| D1 | La guardia, sus tests, la comparación con `main` | Sí | commit f30c8e08; §D1 |
| D2 | Las velas y (f) | Sí, sin (f) | commit 9d8b3bb0; §D2 |
| D3 | El huso | Sí, el 2026-11-29 con `Analytics`: Europe/Madrid (tras dos PARADAS (c)) | §D3 |
| D4 | Inventario; `libros.yaml`, `vistos.yaml`, HOLDOUT | Sí: inventario, `vistos.yaml` (§R2 y §R3), `libros.yaml` el 2026-11-29 y HOLDOUT | §D4 |
| D5 | Lo de «Cuándo vale» | Sí, el 2026-11-29: seis columnas, 93 filas, tres laborables sin filas | §D5 |
| D6 | Las condiciones de ADR-0100 §2, como hechos | Sí; la respuesta del trader, pendiente | §D6 |
| 6 | Commits sellados, CI por `fix/`, informe, revisor | Sí: cada commit sellado; la CI sobre c7b55aac; el revisor y sus respuestas, abajo; la CI del último commit, en el mensaje final a Aleks (no cabe en el commit que la dispara) | abajo; hallazgo b3 |
| §R | La respuesta del consultor, punto por punto | Sí | §R, «Cómo se aplicó» |
| §R2 | La respuesta a la PARADA (c), punto por punto | Sí, hasta la PARADA (c) de D3 | §R2, «Cómo se aplicó» |
| §R3 | La segunda respuesta del 2026-11-29, punto por punto | Sí; la razón de `visto_el`, con la medida | §R3, «Cómo se aplicó» |

## Las exposiciones del día y el tamaño de `PROJECT_STATE.md`

Cinco filas de `HOLDOUT-EXPOSICIONES.md` del 2026-11-28 para esta rama, cada una escrita antes del
`make check` de su commit:
1. la apertura, la fase 0, D0, D1 y D2 (antes del primer `make check` y de leer nada del libro);
2. lo leído después hasta D2: los controles de la herramienta del huso sobre días `dev`, los dos
   `kit check` (que leen, por recuento, las velas de 24 días reservados) y los tests en el clon;
3. lo que Aleks leyó del libro (la mínima y la máxima de `dateStart`, tal cual) y las siete
   capturas de Analytics que mandó el trader, sin abrir;
4. D3 y la PARADA (c): ninguna fila del libro de enero de 2024; los controles sobre enero, agosto y
   julio de 2026;
5. la corrección de la carpeta de la primera (`backtest-costes-2024\`, la que de verdad se listó,
   hasheó y pasó por `ffprobe`) y la pasada del revisor (sus `kit check` y pytest).

Y dos del 2026-11-29, la primera antes del primer `make check` del día:
6. lo que Aleks informa del libro (una sola hoja, «analytics», con `dateStart` en la columna 2,
   visto al abrirlo el 28) y lo que se iba a leer ese día;
7. lo que de verdad se leyó: ninguna fila del libro (el lector paró en la pestaña), los controles
   de 2026, los `kit check` de `vistos.yaml`; D5 no corrió;
8. el diagnóstico de estructura, D3 con `Analytics` (93 filas, `dateStart` y `entryPrice`), D5 (las
   seis cabeceras para el sábado y cuatro columnas para todos los días), los `kit check` del cambio
   de `visto_el`, la segunda simulación del cierre y la segunda pasada del revisor; y, escrito
   tarde para el 28, lo que Aleks vio de la hoja al abrir el libro;
9. lo que Aleks informó del trader (que paró el 29), la tercera pasada del revisor y el último
   `make check`, con el matiz de que el lector carga las celdas de cada fila antes de quedarse con
   las columnas pedidas (a1 de la tercera pasada).

`PROJECT_STATE.md`: 24 175 bytes en la rama (tope 25 000; 24 054 en `main`): cambian `Current
Branch`, `Current Feature`, el recuento de tests (2249 → 2251) y las dos líneas del Archivo 88.

## Para la orden de cierre

Una propuesta por línea; las dos primeras, simuladas en un clon desechable con
`anexos/ENTRADA-ENERO-2024/simular_cierre.py` contra TODOS los tests que leen `PROJECT_STATE.md` o
la hoja de ruta (`test_documentos_vivos`, `test_ids_citados`, `test_adr`, `test_estado_sesion`,
`test_historia`, `test_hoja_de_ruta`, `test_kit`, `test_project_state`, `test_project_state_rutas`,
`test_push_atomico` y `test_tree`): «123 passed», y `PROJECT_STATE.md` queda en 24 372 bytes
(simulado por última vez el 2026-11-29, con el texto de abajo).

- **La F de la Next Action**: «F17 (ADR-0099 §5; F17-HISTORIAL.md y F17-ORDENES.md, sin correr) y
  el backtest del trader con costes (ADR-0100, R4.10), pendientes.» pasa a «F17 (ADR-0099 §5;
  F17-HISTORIAL.md y F17-ORDENES.md, sin correr), pendiente; el backtest del trader con costes
  (ADR-0100, R4.10): enero de 2024 entrado sin medir (ENTRADA-ENERO-2024.md: libro en
  Europe/Madrid, pestaña Analytics; grabado del 2 al 29), julio de 2024 pendiente, y §3 y §4,
  en la rama de julio con los dos meses.»
- **El `Estado` de R4.10** en `HOJA-DE-RUTA.md`: «ABIERTA.» pasa a «ABIERTA. Enero de 2024
  entrado sin medir (`trabajo/entrada-enero-2024`, ENTRADA-ENERO-2024.md: guardia, velas, huso
  Europe/Madrid, declaración en libros.yaml y vistos.yaml, y lo de «Cuándo vale» que sale del
  libro); julio de 2024, pendiente, y con él §3 y §4 sobre los dos meses (ADR-0100 §2, recuadro
  del 2026-11-28), que tiene que pasar la pestaña de cada libro desde lo declarado.»
- **La fila de esta rama en `ERRORES-RECURRENTES.md`** (las cuatro columnas de la tabla; la segunda
  se completa con el informe del revisor):

  ```
  | `trabajo/entrada-enero-2024` | Tres pasadas (ENTRADA-ENERO-2024.md, «Informe del revisor», «Segunda pasada» y «Tercera pasada»). Primera: eje (a) 1 bloquea, 1 importa, 1 menor; eje (b) 0 bloquea, 3 importa, 4 menor (el estado final; la carpeta real del Escritorio en HOLDOUT; la respuesta del consultor al final del encargo; el diagnóstico que pidió las seis columnas). Segunda: eje (a) 0 bloquea, 3 importa, 3 menor; eje (b) 1 menor (que pedir un sábado no evita CARGAR las columnas de resultado, solo devolverlas; qué salida es de qué versión de un anexo cambiado; `visto_el` frente a la evidencia del 27). Todos arreglados o contestados. <la tercera> | Errores del consultor, apuntados: (a) el cierre de F39s mandó copiar «tal cual» una línea de Technical Debt sin probarla contra los tests de PROJECT_STATE.md, y test_las_rutas_de_project_state_existen rompió por una ruta con llaves; (b) el encargo de esta rama dio una ruta del material (backtest-costes-2024\enero\) que no comprobó y no existía; (c) pidió la lectura de las fechas del libro antes de declararlo sin ver que era una excepción a ADR-0039 §1 (la cazó el auditor). | Lecciones: toda línea que una orden manda a PROJECT_STATE.md se simula contra TODOS sus tests antes de entregarla; la ruta del material se comprueba con un ls antes de escribirla en un encargo; un guion de anexo con la raíz por argumento no lo ejecuta la sesión (la guardia niega el sys.path.insert), así que lo lanza Aleks con «!» desde el principio; un guion que diagnostica no agrupa los errores del lector: imprime su mensaje (D3 dijo «formato» y era la pestaña); un anexo de diagnóstico pide solo las columnas que el encargo deja leer (mensaje_del_lector.py pidió las seis para todos los días; respuesta del consultor del 2026-11-29); lo que alguien ve de un libro en Excel (el nombre de una pestaña) se comprueba con el lector antes de construir sobre ello (Aleks informó «analytics» y la hoja se llama «Analytics»); y toda razón de una decisión del consultor sobre un hecho medido se contrasta con la medida antes de escribirla (las «fechas de modificación» del 27 eran del 28). |
  ```
- **Herencia para la rama de julio** (añadido del consultor del 2026-11-29): las medidas de §3
  cuentan, en enero de 2024, solo los días de mercado del 2 al 29 (no el 30 ni el 31), y no se le
  piden al trader esos dos días.
- **La medida de ADR-0100 §3 en la rama de julio** (respuesta del consultor del 2026-11-29, punto
  1): el código de medida (premisa, viabilidad) lee hoy `PESTANA_OPERACIONES`; la rama de julio
  tiene que pasar la pestaña de cada libro desde lo declarado. Si eso exige tocar `src/`, va con su
  propio test y, si cambia un contrato del lector, con su ADR. La pestaña de enero de 2024 es
  `Analytics` (§R3).
- **La rama siguiente**: el vídeo de enero de 2024 (su `video_id`, su `drive_id`, la transcripción y
  la comparación con lo de D5 y con las condiciones de ADR-0100 §2), que nombre como EXCLUIDAS las
  siete capturas de Analytics de `backtest-costes-2024\` (añadido del consultor); y la de julio de
  2024, también. La del vídeo compara con D5: el libro trae filas del 2 al 29 y, según Aleks, el trader paró
  el 29 (añadido del consultor del 2026-11-29, §D5).

## Lo que pide decidir al consultor

**Desde la segunda respuesta del 2026-11-29, nada que pare esta rama.** Quedan, para él:
- **El aviso al trader**, contestado: D5 dio tres días laborables sin filas (el 1, el 30 y el 31)
  y, según Aleks, el trader paró el 29 (añadido del consultor del 2026-11-29, §D5): el libro cuenta
  para los días grabados, del 2 al 29, y no se le piden el 30 ni el 31. Para julio, que el libro
  traiga TODOS los días que grabe y que lo exporte igual (la hoja se llamó «Analytics»).
- **La captura del mensaje del trader** sobre el 29, a «Mensajes del trader» (Aleks).
- **D6**: la línea del trader de que nunca había hecho enero ni julio de 2024 en backtest sigue
  sin llegar; ninguna medida de §3 se calcula sin ella (rama de julio).
- **La razón de `visto_el`** (§R3, punto 4): la decisión se aplicó con la fuente que la sostiene.

Lo que sigue es lo que pedía decidir cada PARADA (c), tal como se escribió.

**Desde el 2026-11-29.** El lector tampoco encuentra la pestaña `analytics` que Aleks vio en
Excel (§D3). El lector compara el nombre exacto, y solo entre las hojas del espacio de nombres de
SpreadsheetML transicional (`src/botsito/corpus/libro.py`:58 y :140-147), así que caben al menos
dos causas, que no se distinguen sin leer el libro, que no está declarado (ADR-0039 §1): que el nombre no sea
exactamente `analytics` (mayúsculas, espacios u otro carácter), o que el libro use otro espacio de
nombres (por ejemplo, el de OOXML estricto), y entonces ninguna hoja casaría, se llame como se
llame. Caminos, sin recomendar uno: (1) que Aleks copie el nombre de la pestaña TAL CUAL
(renombrar en Excel y copiar el texto, sin guardar), con su decisión escrita; (2) que la sesión
mida, con una autorización escrita y sin enumerar nombres, un booleano de estructura (si
`xl/workbook.xml` declara hojas en el espacio de nombres transicional), como el precedente de
mayo («medido por booleanos de estructura», `libros.yaml`); (3) que el trader exporte otra vez el
libro con el formato de siempre. Los caminos del 2026-11-28, abajo, siguen valiendo.

**El 2026-11-28.** El libro (`3e7c874f…62dc`) no tiene la pestaña `backtesting-analytics`, que es la que lee el
lector único (`PESTANA_OPERACIONES`, `src/botsito/corpus/libro.py`:57) y la que traían los libros
de enero, abril, mayo, julio y agosto de 2026. Qué pestañas tiene no se sabe: el lector no las
nombra (ADR-0037 §5). Caminos, sin recomendar uno sobre otro porque cambian lo que se puede leer:
- que el trader lo **exporte otra vez** desde FX Replay con el formato de siempre (la sesión de
  enero sigue en FX Replay: el mensaje de Aleks del 2026-11-28 le pide que no la borre). Un libro
  nuevo es otro sha y otra entrada del inventario;
- que **Aleks mire el nombre de la pestaña** en Excel, como miró la columna de fechas: es leer
  un libro sin declarar (ADR-0039 §1), así que necesita su decisión escrita, como la NOTA;
- que **el lector acepte otra pestaña** por un ADR: es `src/`, fuera de esta rama.

Lo de `vistos.yaml` lo decidió el consultor el 2026-11-29 (entró ya).

## La CI de Linux

`git push origin trabajo/entrada-enero-2024:refs/heads/fix/entrada-enero-2024`, sobre c7b55aac
(D0 a D2 y la guardia): run 46193697889, `completed` / `failure` con un único fallo, el aceptado:
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («ERROR: PROJECT_STATE declara la rama
'trabajo/entrada-enero-2024'; la rama actual es 'fix/entrada-enero-2024'»); «1 failed, 3747 passed,
103 skipped». La del último commit de la rama, que es el que cuenta, la dispara el push de ese
commit y no puede ir dentro de él: va en el mensaje final a Aleks (hallazgo b3).

## Los tests que rompen a propósito, con el código de `main`

En clones desechables (`git worktree add --detach` en la carpeta de trabajo de la sesión), sin
tocar el repo real:
- **Los tests de `main` contra la guardia de la rama** (en el clon de f30c8e08, con
  `git checkout main -- tests/unit/test_guardia_claude.py`): `test_guardia_claude.py` y
  `test_cuarentena_por_condicion.py` enteros dan «3 failed, 625 passed», y los tres son los que
  predijo el auditor del consultor: `test_la_politica_lee_los_repartos_las_sesiones_y_los_meses`,
  `test_contra_el_repo_real_ve_lo_mismo_que_el_codigo` y
  `test_la_guardia_frente_a_la_de_main_caso_a_caso`. No rompen el de :187, el de julio, el del
  libro de julio ni los dos de la lista blanca.
- **Los tests de la rama contra la guardia de `main`** (en el clon de 4ab4c04a, con
  `git checkout main -- .claude/hooks/guardia.py`): fallan
  `test_la_politica_lee_los_repartos_las_sesiones_y_los_meses`,
  `test_contra_el_repo_real_ve_lo_mismo_que_el_codigo`,
  `test_enero_de_2024_se_lee_y_lo_demas_sigue_cerrado` y
  `test_el_libro_de_enero_de_2024_se_lee_en_el_repo_real`. `test_la_guardia_frente_a_la_de_main_caso_a_caso`
  pasa ahí por diseño: con la misma lista en las dos guardias no espera ningún cambio («ya en
  main: las dos guardias son la misma»).
- **Con la guardia de la rama**, todos en verde: el `make check` de 4ab4c04a, «3845 passed, 6
  xfailed».

## Informe del revisor (subagente `revisor`, 2026-11-28), tal cual

Sin retiradas: no cita ningún tramo no citable. Sus encabezados bajan un nivel.

### Informe del revisor · trabajo/entrada-enero-2024 · 2026-11-28

Base `48f2b92f` (merge-base con main). Ocho commits, de a7152f94 a 4ab4c04a, más el informe sin commitear: 22 líneas añadidas al final y ninguna quitada (`git diff --stat`).

#### Eje (a) · Reglas de la casa
Resumen: 1 bloquea, 1 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | bloquea | El informe no acaba en su estado. Le falta la sección `## Estado` al final y la frase «Rama lista para revisión, NO cerrada.». Lo exige `CLAUDE.md` («Un informe por rama en docs/validation/, con su estado al final»). Es el último paso de `entregar-rama`, así que hoy solo está pendiente, pero sin él la rama no está lista. | `grep -n "^## \|NO cerrada\|Rama lista"` sobre el informe: la última sección es `:653 ## Los tests que rompen a propósito…`. La única línea con «NO cerrada» es `:301`, que es la cita del consultor. |
| a2 | importa | La primera fila del día en HOLDOUT-EXPOSICIONES (commit a7152f94, escrita antes de listar) dice que se listó «La carpeta `backtest-costes-2024\enero` del Escritorio, y solo esa», con el `ffprobe` del vídeo. Esa carpeta no existe. Lo que se listó, se hasheó y se pasó por `ffprobe` fue la carpeta madre `backtest-costes-2024\`. La tercera fila cubre el hasheo de las imágenes de esa carpeta, pero ninguna fila corrige la ruta de la primera, y el `ffprobe` del vídeo solo consta bajo la ruta equivocada. La fila es de la rama y no está en main, así que puede corregirse o completarse con otra fila del día. | Fila de `docs/validation/HOLDOUT-EXPOSICIONES.md` añadida en el diff, punto (3), frente a `ENTRADA-ENERO-2024.md`:84-87 («La carpeta que da el encargo no existe… se listó esa carpeta [la madre]»). |
| a3 | menor | Esta pasada del revisor también es una exposición del día. `kit check` declaró «LECTURA: 24 dias reservados cuyas velas se leen: holdout-1 8, holdout-2 8, holdout-3 8» (solo velas, por recuento), y además corrió pytest. Las filas de ramas anteriores declaran al revisor (las de `trabajo/vad-julio` del 2026-11-27). Hace falta una línea en la fila del día antes del `make check` del commit que pegue este informe. | Salida de `uv run botsito kit check --sesion <paquete de la sesión 1>`, última línea LECTURA. |

Comprobado sin hallazgos:
- **Contrato.** `uv run python scripts/contrato_rama.py` devolvió `CONTRATO: 20 ficheros dentro del contrato de trabajo/entrada-enero-2024 (riesgo alto, artefacto docs/validation/ENTRADA-ENERO-2024.md, tramo 'R4', 4 comprobaciones para el revisor)` y `G2: fila de HOLDOUT-EXPOSICIONES del 2026-11-28 para trabajo/entrada-enero-2024, estadiada`, con exit 0.
- **`state check`.** OK sobre la rama, exit 0.
- **`knowledge validate`** (salida solo por stdout). OK: 59 ambigüedades, 203 feedback con «historial intacto, commits con Fuente», 753 evidencias con «historial intacto». Exit 0.
- **`kit check` del paquete de la sesión 1.** OK, «sin diferencias que no explique la sesion celebrada». Los datasets que lee no incluyen el de enero de 2024.
- **`make check`** no lo ejecuté. En `make-check.log`, la línea 107 dice `3845 passed, 6 xfailed`, la 131 `SELLO: make check en verde sobre el arbol 618aa2c0…` y la 133 `PICO DE MEMORIA … 574 MiB`. `git cat-file -p HEAD` da `tree 618aa2c0…`: el sello es el de 4ab4c04a. El añadido sin commitear todavía no tiene sello.
- **pytest** con `tests/unit/test_guardia_claude.py` y `tests/unit/test_cuarentena_por_condicion.py`: exit 0, todo en verde.
- **Trailers `Fuente:`.** Ningún commit toca `knowledge/spec/` ni `knowledge/cases/` (`git log … -- knowledge/spec knowledge/cases` sale vacío). Los de `knowledge/corpus` y `data/manifests` llevan `Fuente: ADR-0100` (a4b47d27) y `Fuente: ADR-0005` (9d8b3bb0), en el cuerpo.
- **Regímenes.** `git diff --name-status` sobre evidence, feedback, manifests, transcripciones, fotogramas, `libros.yaml`, `cases/`, `spec/`, `src/` y `docs/plan/` solo da `A data/manifests/eurusd-m1-2024-01-ee022c0a.yaml`. HISTORIA solo crece: 0 líneas quitadas y Archivo 88 en :22525. HOLDOUT-EXPOSICIONES tiene 4 líneas añadidas y ninguna quitada.
- **Holdout.** Nada toca `knowledge/cases/holdout/`. No hay agregados de meses reservados: los controles son de enero, julio y agosto de 2026, todos de construcción.
- **ADR.** El `## Estado` de ADR-0039 (:131) y el de ADR-0100 (:272) empiezan por `ACTIVE`. Los dos diffs solo añaden líneas, sin tocar el cuerpo.
- **No hay sitios nuevos con `cita`, ni ambigüedades, ni evidencias nuevas.** No aplican los puntos 5, 8 y 10.
- **Informes cerrados de main.** Solo cambia HOLDOUT-EXPOSICIONES, y solo con filas añadidas.
- **`PROJECT_STATE.md`** pesa 24 175 bytes (main: 24 054). Recuento 2249 → 2251.
- **Ensayos en clones.** El informe (:655) los declara hechos en clones creados con `git worktree add --detach`, no sobre copias sueltas.
- **Tres citas del informe, comprobadas contra su fuente:**
  - `test_premisa_costes.py`:152-153: sha del yaml, sí.
  - `cli.py`:2907: «Commit del manifiesto con Fuente: ADR-0005», sí.
  - `corpus/libro.py`:57 (`PESTANA_OPERACIONES = "backtesting-analytics"`), :181 (el `if not crudo: continue`) y :203-204 (las cabeceras vuelven con su valor): sí.
  - Además: `paquete.py`:593-609 (sin `datasets` devuelve todo el prefijo), `CLAUDE.md`:187, `ENTRADA-MARZO.md`:21, `CONTRASTE-TRADER.md` §6.4 :481-516 y `test_libros.py`:161/174/181. Todas se sostienen.
- **Líneas de la guardia de main citadas en §0.2 (d) y §0.5** (`git show main:…`): :16-17, :106, :349-353, :394 y :436-438, todas como dice el informe.

#### Eje (b) · Encargo
Resumen: 0 bloquea, 3 importa, 4 menor. Requisitos: 32 hechos, 3 parciales, 5 no hechos, y 2 hechos de otra forma (declarados).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | 0.1: base con `abrir-rama` (main, origin, tag F39s, CI, sin otras ramas) | Hecho | informe :36-45 |
| 2 | Apertura: encargo tal cual, contrato y Archivo en HISTORIA | Hecho | a7152f94; HISTORIA:22525 «Archivo 88» |
| 3 | Lista blanca y `rutas_protegidas` del contrato | Hecho (ver b7) | `contrato.yaml`:5-29 |
| 4 | 0.2 (a): 2024-01 no está en `meses_reservados.yaml` | Hecho | informe :54-57 |
| 5 | 0.2 (b): recuentos sin ids | Hecho | informe :58-60 (guion fuera del repo) |
| 6 | 0.2 (c): ADR-0100 §2 y `entra`/`valida_si` | Hecho | informe :61-69 |
| 7 | 0.2 (d): `CLAUDE.md`, MIRAR-EL-MATERIAL y los textos de la guardia, con sus líneas | Hecho | informe :70-80; líneas de main comprobadas |
| 8 | 0.3: listado, sha256 y `ffprobe` de `…\enero\` | Hecho de otra forma, declarado | informe :84-109; Desviación 2 (:544-546); respuesta del consultor, punto 3 |
| 9 | 0.4: copia sin renombrar y sha256 igual | Hecho | informe :129-136 |
| 10 | 0.4: mínima y máxima de `dateStart` leídas por Aleks, y la fila de HOLDOUT | Hecho | informe :137-143; tercera fila de HOLDOUT del día |
| 11 | 0.5: cómo decide la guardia y el nombre real del libro, sin PARADA (b) | Hecho | informe :147-179 |
| 12 | 0.5: los tests que rompen, repetidos | Hecho | informe :181-195 y :653-673 |
| 13 | 0.5: velas de julio de 2026, `make check`/kit y `manifiestos_del_prefijo` | Hecho | informe :197-211; `paquete.py`:593-609 |
| 14 | 0.5: procedimiento del huso y `vela_de` | Hecho | informe :213-226 |
| 15 | 0.5: qué metería `corpus inventory` | Hecho | informe :228-232 |
| 16 | 0.5: esquema de `vistos.yaml` y `kit check` antes y después de la entrada | Parcial (PARADA (c)) | informe :234-238 dice «en D4», y D4 está parado |
| 17 | 0.6: el auditor | Hecho | informe :240-272 |
| 18 | D0: recuadro al final de ADR-0100 §2, con el texto tal cual | Hecho | `docs/adr/0100-…md`:93-97. Coincide palabra por palabra con el encargo :98; solo añade la negrita del encabezado, declarada en el informe :339-340. Va tras «Cómo entra» y antes de `### 3`. |
| 19 | D0: la frase de `CLAUDE.md` | Hecho | `CLAUDE.md`:165-166, idéntica a la del encargo :99 |
| 20 | D1: 2024-01 en `MESES_DE_DESARROLLO`, con el comentario dictado | Hecho | `guardia.py`:355-357 |
| 21 | D1: los textos con el año, sin cambiar lo que deciden | Hecho | `guardia.py`:16-18, :106 y :351 |
| 22 | D1: los tres tests puestos al día a la vista | Hecho | `test_guardia_claude.py`:145-146, :166-167, :451-454 y :567 |
| 23 | D1: tests que rompen a propósito, las cinco viñetas y las dos grafías | Hecho | `test_guardia_claude.py`:276-342: rotos (1) a (4) e imágenes en `R_CAPTURA` |
| 24 | D1: comparación caso a caso, que solo cambie lo de enero de 2024 que no es imagen | Hecho | Anexo `guardia_caso_a_caso.txt`: 174 rutas y 8 cambios (:5, :8-11, :13-15), todos `R_SIN_ABRIR → None`. Las 3 imágenes de enero de 2024 siguen en `R_CAPTURA` (:6, :7, :12) y las 11 de julio de 2024 no cambian (:16-26). El test exige igualdad estricta (:564-571) y pasa en verde. Recuentos por regla del informe :404-406: los recompuse y salen 35+46+3+1+1+24+56+8 = 174. |
| 25 | D1/§6: CI por `fix/` con los números de run | Parcial | run 46193697889 sobre c7b55aac, que ya contiene f30c8e08 (informe :647-651). Falta «la de la punta final de la rama, abajo», que el informe promete en :651 (ver b3). |
| 26 | D2: velas, `data check`, trailer y (f) | Hecho | 9d8b3bb0; informe :412-425 |
| 27 | D3: anexo del huso | Parcial (PARADA (c)) | El anexo cumple las viñetas (`huso_enero_2024.py`:13-35, :51-56 y :88-103). La medida no sale: `huso_enero_2024.txt`:6-7 y `mensaje_del_lector.txt`:2-3. |
| 28 | D3: controles con el mismo método y con la herramienta de main | Hecho (ver b6) | `huso_enero_2024.txt`:9-34; informe :450-455 |
| 29 | D4: inventario en commit propio con `Fuente: ADR-0100` y su diff en el informe | Hecho de otra forma (adelantado), declarado | a4b47d27; informe :461-483; Desviación 5 |
| 30 | D4: `libros.yaml` y `vistos.yaml` | No hecho, por PARADA (c), legítima | sin diff en los dos |
| 31 | D4: la fila de HOLDOUT | Hecho | cuarta fila del día |
| 32 | D5: «Cuándo vale» | No hecho, por PARADA (c); el anexo está escrito sin correr | `libro_enero_2024.py`:75-77 exige la declaración |
| 33 | D6: condiciones como hechos y mensaje de Aleks tal cual | Hecho | informe :503-532 |
| 34 | §6: secciones del informe, desviaciones y tamaño de `PROJECT_STATE.md` | Hecho | informe :534-596 |
| 35 | §6: «Para la orden de cierre», las cuatro líneas, y la F simulada contra todos los tests | Hecho | informe :598-627; `simular_cierre.py` |
| 36 | §6: el revisor pegado al final del informe | No hecho todavía (es este informe) | — |
| 37 | Terminar con «Rama lista para revisión, NO cerrada.» | No hecho todavía | ver a1 |
| 38 | §R.1: la NOTA de ADR-0039 §1 tal cual, en commit propio, con contrato, grep y fila de HOLDOUT | Hecho | `docs/adr/0039-…md`:39-44, idéntica a la dictada en el informe :282, debajo de las dos NOTAS (:27-37); f99a268c con `contrato.yaml`:15; informe :316-322 |
| 39 | §R.2: fechas tal cual, los dos sha256 y el fichero `~$` | Hecho | informe :137-143 |
| 40 | §R.3: ruta como error del consultor, línea para ERRORES y las siete imágenes | Hecho | informe :326-330 y :622 |
| 41 | Añadido: las imágenes en la fila de HOLDOUT y que las ramas del vídeo y de julio las excluyan | Hecho | tercera fila del día; informe :624-627 |
| 42 | La respuesta y el añadido del consultor, copiados también al final del encargo | No hecho | ver b1 |

Lo que el encargo dice que NO se toca, comprobado con el diff:
- No cambian `src/`, la spec, `docs/plan/` (con `PREMISA-COSTES.yaml`), `meses_reservados.yaml`, `criterio_fidelidad.yaml`, `cases/`, evidence, feedback, `libros.yaml` ni `vistos.yaml`.
- El cuerpo de ADR-0100 y el de ADR-0039 quedan intactos: sus diffs solo añaden.
- Julio de 2024 sigue cerrado: anexo :16-26, la entrada nueva de `test_cada_bloqueo…` y la salida de `kit check`.

Las cuatro cosas que el encargo pide mirar sobre todo:
1. **La comparación caso a caso.** Solo cambia lo de enero de 2024 que no es imagen. Sus imágenes y julio de 2024 siguen cerrados (fila 24).
2. **El recuadro de D0 y la NOTA.** Son el texto dictado, y el cuerpo no se toca (filas 18 y 38).
3. **Columnas de resultado.**
   - Ningún valor de `avgClosePrice`, `dateEnd` ni PnL se leyó ni se usó: el lector paró en `xl/workbook.xml` antes de las cabeceras (`mensaje_del_lector.txt`:2-3).
   - El vídeo solo pasó por `ffprobe` y las siete capturas solo se hashearon, según el informe y las filas de HOLDOUT (no se puede verificar desde el repo).
   - Pero un diagnóstico pidió esas columnas: ver b2.
4. **Fechas reservadas y cifras de resultado en lo commiteado.**
   - En las líneas añadidas (sin HISTORIA), las únicas fechas de meses de 2025-2026 que no son de construcción son el nombre del paquete de la sesión 1, que ya está en main, y fechas de trabajo (decisiones y el día de hoy). Ninguna es un día de un caso reservado.
   - No hay ninguna cifra de resultado. Lo que hay son recuentos de velas, tasas de coincidencia del huso y bytes y sha256.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | La respuesta del consultor (2026-11-28) y su añadido están copiados en el informe (§R) pero no al final del encargo. La skill `fase-cero` manda copiarlos en los dos sitios, y aquí no se pueden comparar. | `.claude/skills/fase-cero/SKILL.md`:90; `git log --format=%h main..HEAD -- docs/encargos/` da solo a7152f94; `grep -c "RESPUESTA DEL CONSULTOR\|AÑADIDO DEL CONSULTOR"` sobre el encargo da 0; el encargo acaba en :152. |
| b2 | importa | El diagnóstico `mensaje_del_lector.py`, que no estaba en el encargo, pide al lector las seis columnas, `avgClosePrice` y `dateEnd` incluidas, sobre todas las filas de enero de 2024, con una declaración solo en memoria y antes de que el libro estuviera declarado. Si un formato hubiera casado, habría cargado en memoria los valores de las dos columnas de resultado y habría impreso el número de filas. Eso es lo de D5, que el encargo pone después de D4. El encargo (§2: «de `avgClosePrice` y `dateEnd` solo se comprueba que la columna existe»; D3: «lee solo `dateStart` y `entryPrice`») no lo cubre, y la Desviación 7 no dice qué columnas pide. No se leyó nada porque el lector paró en la pestaña. | `mensaje_del_lector.py`:11, :27, :58-66; `mensaje_del_lector.txt`:2-3; informe :557-558 |
| b3 | importa | La tabla «El encargo, punto por punto» da el punto 6 («Commits sellados, CI por `fix/`, informe, revisor») como «Sí», pero faltan la CI de la punta, que el informe promete en «abajo» (:651) y no está, el revisor y el estado final. | informe :580 y :651; secciones del informe (ver a1) |
| b4 | menor | El anexo de D5 cuenta además «filas en sabado o domingo», que D5 no pide. Está nombrado en el informe, pero sin decir por qué. | `libro_enero_2024.py`:113 y :131; informe :497 |
| b5 | menor | §6 pedía la fila de HOLDOUT del día en un commit propio, tras la apertura. Fue dentro del commit de apertura y el informe no lo dice. | `git log --stat`: a7152f94 incluye `HOLDOUT-EXPOSICIONES.md` |
| b6 | menor | El resultado del control con `scripts/huso_por_velas.py` de main (D3, última viñeta) solo consta en el informe. No hay anexo ni salida en el repo: la segunda fila de HOLDOUT dice «fuera del repo». Las cifras son coherentes: los días con filas de julio de 2026 son los 13 `dev` (`ENTRADA-JULIO.md`:605). | informe :453-455; segunda fila de HOLDOUT del día |
| b7 | menor | `rutas_permitidas` abre `docs/encargos/` entero, cuando la lista blanca dice «este encargo». | `contrato.yaml`:6; encargo :16 |

#### Lo que no pude comprobar
- **Que no se abrió nada más allá de lo declarado** (ni el vídeo por dentro ni las siete imágenes), ni la lectura de Aleks en Excel. Pasó fuera del repo, y el Escritorio no lo abro.
- **Los sha256 de §0.3** y que la copia del corpus sea la del original. El libro es material protegido y no lo hasheé. La entrada de `manifest.yaml` coincide con el sha del informe.
- **Los resultados de los clones** de «Los tests que rompen a propósito» y de `simular_cierre.py` («123 passed», 24 375 bytes). Crear clones escribe.
- **El control con la herramienta de main y los recuentos de 0.2 (b).** Sus salidas están fuera del repo, y repetirlos lee libros.
- **La CI** (run 46193697889). No consulté `gh`.
- **Los anexos `huso_enero_2024.py`, `mensaje_del_lector.py` y `libro_enero_2024.py`.** No los ejecuté porque leen el libro. Los leí como código.
- **El añadido sin commitear.** Su sello necesita un `make check`, y ese comando escribe.

#### Comandos ejecutados
1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git diff --stat main...HEAD && git status --short`
2. `uv run python scripts/contrato_rama.py`
3. `git diff main...HEAD -- docs/adr/ CLAUDE.md .claude/hooks/guardia.py knowledge/corpus/manifest.yaml PROJECT_STATE.md docs/validation/HOLDOUT-EXPOSICIONES.md`
4. `git diff main...HEAD -- tests/`
5. `grep -n` de los helpers de `tests/unit/test_guardia_claude.py`
6. `uv run pytest -p no:cacheprovider -q tests/unit/test_guardia_claude.py tests/unit/test_cuarentena_por_condicion.py` (exit 0)
7. Un comando con `f=…`, que la guardia negó por `NOMBRES_DE_ENTORNO`. No lo rodeé: leí el anexo con Read.
8. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases` y `-- knowledge/corpus data/manifests`
9. `git diff --name-status main...HEAD --` sobre evidence, feedback, manifests, transcripciones, fotogramas, `libros.yaml`, `cases/`, `spec/`, `src/`, `docs/plan/` y HISTORIA; `grep` de `## Estado` de los dos ADR
10. `sed` de los Estados de los ADR y recuento de líneas quitadas en HISTORIA
11. Un bucle `for c …`, que la guardia negó. Lo sustituí por `git log --stat --format='== %h %s' main..HEAD`
12. `git diff main...HEAD | grep '^+' | grep -oE` de fechas de 2025-2026
13. `git grep -c` del nombre del paquete de la sesión 1 en main
14. `uv run botsito state check`
15. `uv run botsito knowledge validate 2>&1 | tail -5`
16. `uv run botsito kit check --sesion <paquete de la sesión 1> 2>&1 | tail -8`
17. `ls -la make-check.log && grep -nE "SELLO|PICO DE MEMORIA|passed|failed" make-check.log`; `git rev-parse HEAD^{tree}`; `git cat-file -p HEAD`
18. `git diff --stat` y `git diff -- docs/validation/ENTRADA-ENERO-2024.md` (líneas quitadas y bloques del diff)
19. `sed` sobre `test_premisa_costes.py`, `cli.py`, `corpus/libro.py`, `cases/paquete.py`, `CLAUDE.md`, `ENTRADA-MARZO.md` y `CONTRASTE-TRADER.md`
20. `git show main:.claude/hooks/guardia.py | sed -n …`
21. `grep` de los meses sin año en la guardia, `CLAUDE.md` y MIRAR-EL-MATERIAL
22. `grep` sobre `tests/contract/test_libros.py` y el manifiesto nuevo
23. `grep` de caracteres no ASCII en la guardia de main y de la rama
24. `grep` de la medida de julio en `libros.yaml` y de los días `dev` de julio en `ENTRADA-JULIO.md`
25. `wc -c` de `PROJECT_STATE.md` (rama y main) y `git grep "Archivo 88"`
26. `grep` en `.claude/skills/fase-cero/SKILL.md`, `entregar-rama/SKILL.md` y `CONTRATO-DE-RAMA.md`
27. Read de: el encargo, `contrato.yaml`, el informe, `guardia_caso_a_caso.txt`, `huso_enero_2024.py`/`.txt`, `mensaje_del_lector.py`/`.txt`, `libro_enero_2024.py`, `simular_cierre.py`, `test_guardia_claude.py` (:195-219 y :450-579), ADR-0039 :14-45, ADR-0100 :50-99 y `fase-cero/SKILL.md` :80-111

## Lo que se hizo con los hallazgos del revisor

- **a1 (bloquea)**: `## Estado` al final, con la frase (abajo).
- **a2 (importa)**: una quinta fila de HOLDOUT del día corrige, sin editar la primera, la carpeta
  que de verdad se listó, hasheó y pasó por `ffprobe` (`backtest-costes-2024\`); Desviación 10.
- **a3 (menor)**: la misma quinta fila declara la pasada del revisor (sus `kit check`, con las
  velas de 24 días reservados por recuento, y pytest), antes del `make check` de este commit.
- **b1 (importa)**: la respuesta del consultor y su añadido, copiados tal cual también al final de
  `docs/encargos/trabajo-entrada-enero-2024.md` (`fase-cero`, «Cuando llega la respuesta»).
- **b2 (importa)**: contestado en la Desviación 7, que dice ahora qué columnas pidió el diagnóstico
  y qué habría cargado si un formato hubiera casado; no pasó. El guion no se cambia después de
  correr (su salida commiteada es la de su código).
- **b3 (importa)**: la fila 6 de «El encargo, punto por punto» y §«La CI de Linux» dicen ahora
  dónde va cada cosa: el revisor y el estado, aquí; la CI del último commit, en el mensaje final a
  Aleks, porque la dispara el push de ese commit.
- **b4 (menor)**: §D5 dice por qué cuenta las filas en sábado o domingo.
- **b5 (menor)**: Desviación 10.
- **b6 (menor)**: las tres salidas de la herramienta de `main`, copiadas al anexo
  (`control_herramienta_enero.txt`, `control_herramienta_agosto.txt` y
  `control_herramienta_julio.txt`), y citadas en §D3.
- **b7 (menor)**: se queda: `abrir-rama` (paso 4) manda poner siempre `docs/encargos/` en
  `rutas_permitidas`, y la rama solo toca su propio encargo (`git diff --stat main...HEAD`).

## Segunda pasada del revisor (subagente `revisor`, 2026-11-29), tal cual

Sin retiradas. Sus encabezados bajan un nivel.

### Informe del revisor · trabajo/entrada-enero-2024 · 2026-11-29 (segunda pasada, corta)

Alcance: lo nuevo desde 4ab4c04a, es decir el commit 73d38d6d, el commit 90edf92c y lo estadiado sin commitear (`git diff --cached`: el informe, HOLDOUT, `huso_enero_2024.py`, `libro_enero_2024.py`, `simular_cierre.py` y `huso_enero_2024-2026-11-29.txt`). Por el `make check` en marcha, solo he usado Read, Grep y git de lectura. No he ejecutado `contrato_rama.py`, pytest, `kit check`, `validate`, `state check` ni ningún anexo.

En resumen: lo nuevo aplica la respuesta del 2026-11-29 punto por punto, y la segunda PARADA (c) está bien parada. Los hallazgos de la primera pasada están resueltos. Hay cuatro hallazgos `importa` y ninguno `bloquea`.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 3 importa, 3 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | **El mecanismo dictado no se midió, y el código lo contradice al pie de la letra.** El informe y el anexo de D5 dicen que pedir las seis cabeceras solo para el sábado permite comprobar la cabecera «sin cargar ningún valor» de `avgClosePrice` ni de `dateEnd`. El lector no funciona así. Antes de comprobar la cabecera parsea la hoja entera. Después convierte en diccionario todas las celdas de cada fila, de todos los días, y solo entonces filtra por día. Lo que garantiza la restricción al sábado es que no se DEVUELVE ningún valor (salvo filas de ese día). No garantiza que no se carguen. La frase puede leerse como «cargar = devolver», y por eso no la pongo en `bloquea`, pero la regla de CLAUDE.md («si la medida la contradice, gana la medida y se dice con su nombre») pide decirlo. | `src/botsito/corpus/libro.py`:156 (`ElementTree.fromstring` de la hoja entera), :168, :180 (`_fila_como_dict` de cada fila antes del filtro de :194). Frente a `ENTRADA-ENERO-2024.md` (estadiado) §D5 :561-563 («sin cargar ningún valor de `avgClosePrice` ni `dateEnd`») y `libro_enero_2024.py`:52 (`# sabado: para la cabecera, sin cargar valores`) y :13-14. |
| a2 | importa | **`huso_enero_2024.py` cambia después de correr, y su salida commiteada `huso_enero_2024.txt` ya no es la de su código.** El informe dice lo contrario como principio de la rama y no lo matiza para este anexo. Solo dice «el anexo ya corregido». Falta una línea: `huso_enero_2024.txt` es la salida del código de 4ab4c04a. | `git diff --cached --name-status`: `M .../huso_enero_2024.py`, con `huso_enero_2024.txt` sin cambiar. Informe :642-643 y :958-959: «El guion no se cambia después de correr, para que su salida commiteada siga siendo la de su código». §D3 :499 cita `huso_enero_2024.txt` sin decir de qué versión es; :516-517 dice «el anexo ya corregido». |
| a3 | importa | **`visto_el` y la `fuente` de `vistos.yaml` dan el 2026-11-28 como fecha de entrega, y el material medido en §0.3 apunta al 2026-11-27.** Las siete capturas se llaman «WhatsApp Image 2026-11-27 at 8.16.3x PM», y el vídeo tiene `creation_time=2026-11-27T16:43:40Z`. El valor está dictado por el consultor y es válido como «a más tardar» (vistos.yaml:22-23), así que no mueve ningún paquete. Pero la frase «entregado … el 2026-11-28» queda commiteada en `knowledge/cases/` contra la evidencia del propio informe. El precedente de septiembre corrigió exactamente esto (fecha de entrega frente a fecha del backtest). Hay que decírselo al consultor, no corregirlo por su cuenta. | `knowledge/cases/kit/vistos.yaml`:107 y :113; informe §0.3 :99-105 (nombres de las capturas) y :113 (`creation_time`); precedente en `vistos.yaml`:85-88. |
| a4 | menor | **La primera fila de HOLDOUT del 2026-11-29 declara algo que Aleks vio el 2026-11-28** (que el libro tiene una sola hoja y cómo se llama). No lo marca como escrito tarde ni dice que completa el «Nada más del libro» de la fila del 28. La práctica de la casa en esos casos es «Escrita tarde», que sale 7 veces en el fichero. | `HOLDOUT-EXPOSICIONES.md`: fila del 2026-11-29 (90edf92c), punto (1); fila del 2026-11-28, punto (1): «Nada más del libro». `Grep "[Ee]scrita tarde"`: 7. |
| a5 | menor | **La segunda simulación de `simular_cierre.py` en un clon (11 ficheros de tests) no consta en ninguna fila del 2026-11-29**, que acaban en «Nada más». La del día 28 sí declaraba «los tests en el clon». | Informe :707-708 («simulado otra vez el 2026-11-29»); las dos filas del 2026-11-29 (la estadiada, puntos (1)-(4)). |
| a6 | menor | **ADR-0037 §5 no sostiene por sí solo el «no se hace sin decisión».** Ese apartado habla de un fichero «que contenga días reservados», y enero de 2024 no tiene ninguno. La parada es correcta, pero el ADR que la sostiene para un libro sin declarar es ADR-0039 §1 («ningún libro se lee sin su entrada»). Es el patrón de «más estricto que el ADR», y el consultor escribió lo mismo en su respuesta. | `docs/adr/0037-…md`:35-38; informe :526 y :743. |

Comprobado sin hallazgos:
- **Contrato.** No lo ejecuté. Los ficheros nuevos de 73d38d6d, 90edf92c y lo estadiado caen todos en `rutas_permitidas` (`contrato.yaml`:5-21): encargos, informe, anexos, HOLDOUT y `knowledge/cases/kit/vistos.yaml`. No se toca `src/`, `libros.yaml`, `spec/`, `docs/plan/` ni ningún fichero de `rutas_protegidas` (`git diff --name-status main...HEAD`).
- **Trailer `Fuente:`.** El único commit que toca `knowledge/cases` es 90edf92c, y lleva `Fuente: ADR-0100` en el cuerpo. ADR-0100 existe.
- **Regímenes.** `vistos.yaml` da 12 líneas añadidas y 0 quitadas. HOLDOUT, 0 líneas quitadas en toda la rama y 0 en lo estadiado. El encargo, 0 líneas quitadas. No cambia ningún `data/manifests` nuevo.
- **HOLDOUT del día.** Hay dos filas del 2026-11-29 que nombran la rama. La segunda, estadiada, completa la primera: «D5 no corrió» y `mensaje_del_lector.py` no se relanzó.
- **Columnas de resultado.** El anexo de D3 pide `hpv.COLUMNAS = ("dateStart", "entryPrice")` (`scripts/huso_por_velas.py`:50, igual que en main; `huso_enero_2024.py`:120). El de D5 pide las seis cabeceras solo para `{DIA_SIN_OPERACIONES}`, quita las dos columnas de resultado (:102-118) y lee el resto con `CABECERAS_LEIDAS` de cuatro columnas (:120-131). No corrió.
- **Fechas y cifras.** En las líneas añadidas desde 4ab4c04a, las fechas son 2026-09-09 (el paquete de la sesión 1, ya en main), fechas de trabajo de noviembre de 2026 y fechas de enero de 2024. Ninguna es de un día reservado. No hay cifras de resultado: PnL y `avgClosePrice` solo aparecen para decir que no se leyeron. `huso_enero_2024-2026-11-29.txt` solo trae recuentos y tasas.
- **Citas comprobadas.** `libro.py`:58 y :140-147 dicen lo que afirma el informe. El mensaje del lector de :190-191 contiene «no casa con ningun formato», así que `NO_CASA` casa. El mensaje de la pestaña (:150-151) es el citado en el informe :18-21 y en el txt :6. «medido por booleanos de estructura» está en `libros.yaml`:46-47.
- **ADR y informes cerrados.** Ningún ADR nuevo ni cambiado en lo nuevo, y ningún informe cerrado de main modificado (HOLDOUT solo crece).
- **El informe acaba en su estado** y con «Rama lista para revisión, NO cerrada.».

#### Eje (b) · Encargo (respuesta del consultor del 2026-11-29, y los hallazgos de la primera pasada)
Resumen: 0 bloquea, 0 importa, 1 menor. Requisitos: 22 hechos, 4 parciales (tres legítimos por la PARADA (c) y la CI declarada), 1 no hecho (legítimo por la PARADA, pero sin declarar en «Cómo se aplicó»: b1), 1 en curso (esta pasada).

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | P1: constante `PESTANA_ENERO_2024 = "analytics"` en los anexos de D3 y D5, con un comentario que cita la respuesta | Hecho | `huso_enero_2024.py`:66-69, :178; `libro_enero_2024.py`:44-47 |
| 2 | P1: los controles de 2026 siguen con `PESTANA_OPERACIONES`, y este libro no lo usa | Hecho | `huso_enero_2024.py`:178; `libro_enero_2024.py`:67 ya no lo importa |
| 3 | P1: la fila de HOLDOUT del 2026-11-29 declara el nombre de la hoja y la columna de `dateStart` | Hecho (ver a4) | fila del 2026-11-29, punto (1) |
| 4 | P1: el texto de la `medida` en `libros.yaml` | No hecho, por la PARADA (c), legítima; no consta en «Cómo se aplicó» | ver b1 |
| 5 | P1: proponer en el informe la pestaña por libro para la rama de julio | Hecho | informe :728-732 |
| 6 | P2: los anexos los lanza Aleks con «!» y comandos exactos | Hecho, según el informe | informe :382-383 (no verificable) |
| 7 | P2: D3 con solo `dateStart` y `entryPrice` | Hecho | `huso_por_velas.py`:50; `huso_enero_2024.py`:120 |
| 8 | P2: D5 con las seis cabeceras solo para el 2024-01-06 | Hecho en el código, sin correr | `libro_enero_2024.py`:52, :102-118 (ver a1) |
| 9 | P2: el resto de D5 con `dateStart`, `side`, `entryPrice` e `initialSL` | Hecho en el código, sin correr | `libro_enero_2024.py`:50, :120-131 |
| 10 | P2: PARADA (c) otra vez, con el mensaje del lector tal cual | Hecho | `huso_enero_2024-2026-11-29.txt`:6; informe :18-24, :516-526 |
| 11 | Se paró sin probar otros nombres de pestaña | Hecho | una sola constante (`huso_enero_2024.py`:69, :178), sin bucle de nombres; informe :383-385 y Desviación 12 (:654-655) |
| 12 | P2: `mensaje_del_lector.py` no se relanza | Hecho, según la fila | segunda fila del 2026-11-29, punto (3) |
| 13 | P2: declararlo como desviación (pidió las seis columnas para todos los días) | Hecho | Desviación 7, :634-643 |
| 14 | P2: su lección, a la fila de ERRORES-RECURRENTES | Hecho (propuesta) | informe :726 |
| 15 | P3: la entrada 2024-01 de `vistos.yaml` ya, en su propio commit | Hecho, de otra forma y declarado (el commit también lleva HOLDOUT, encargo e informe) | 90edf92c; Desviación 11, :651-653 |
| 16 | P3: trailer `Fuente: ADR-0100` | Hecho | cuerpo de 90edf92c |
| 17 | P3: `fuente` con a4b47d27, ADR-0100 y el texto dictado | Hecho, literal | `vistos.yaml`:104-107 |
| 18 | P3: `visto_el: "2026-11-28"` | Hecho, literal (ver a3) | `vistos.yaml`:113 |
| 19 | P3: `kit check` con la misma salida antes y después | Hecho, según el informe (sha256 `aafe403a`) | informe :372-374 (no verificable sin ejecutar) |
| 20 | P4: D6 sigue igual, pendiente | Hecho | informe :608-609 y «Cómo se aplicó» |
| 21 | La fila de HOLDOUT del día antes del primer `make check` | Hecho (G2 no sellaría sin ella) | 90edf92c la lleva |
| 22 | D3 → D4 (`libros.yaml`) → D5, en orden | Parcial, por la PARADA (c), legítima | informe :15-24, :555-557, :564 |
| 23 | El revisor sobre lo nuevo | En curso (esta pasada) | — |
| 24 | La CI por `fix/` con el número de run | Parcial, declarado: solo el run 46193697889 sobre c7b55aac; la del último commit, en el mensaje final a Aleks | informe :766-773 |
| 25 | El informe al día, con «Para la orden de cierre» | Hecho | :701-736 |
| 26 | Terminar con «Rama lista para revisión, NO cerrada.» | Hecho | la última línea del informe estadiado |
| 27 | La respuesta tal cual en el informe y al final del encargo | Hecho, idénticas | `diff` de las líneas `>` de las dos copias: «IDENTICAS»; también la del 2026-11-28 («IDENTICAS_R») |
| 28 | La primera pasada (a1-a3, b1-b7), resuelta como dice el informe :948-969 | Hecho (b2, con la salvedad de a2 del eje a) | a1: `## Estado` :971 y frase final. a2 y a3: quinta fila del 28 (73d38d6d). b1: encargo :154-187. b2: Desviación 7. b3: fila 6 :674 y :772-773. b4: §D5 :572-574. b5: Desviación 10. b6: `control_herramienta_{enero,agosto,julio}.txt` (leídos: recuentos y tasas, COINCIDE). b7: justificado :968-969 |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | menor | **«Cómo se aplicó» de §R2 no dice qué pasa con la tercera viñeta del punto 1** (el texto de la `medida` de `libros.yaml`). Queda parada con D4, pero no se dice. Además, la pestaña que el lector no encontró hace que ese texto dictado («pestaña: analytics (única hoja…)») ya no pueda copiarse tal cual cuando D4 se retome. | informe :351 (lo dictado) frente a :367-390 («Cómo se aplicó», sin mención) |

Lo que el encargo dice que no se toca: comprobado con `git diff --name-status main...HEAD`. No cambian `src/`, `libros.yaml`, `docs/plan/`, `knowledge/spec/` ni `meses_reservados.yaml`. `vistos.yaml` solo añade.

#### Lo que no pude comprobar
- **El sello de lo estadiado.** Hay un `make check` en marcha: `make-check.log` (15:06) solo trae «SELLO: borrado el anterior…» y «All checks passed!». Todavía no hay `SELLO` ni `PICO DE MEMORIA`. Los commits 73d38d6d y 90edf92c pasaron el hook, que exige sello.
- **`contrato_rama.py`, `kit check` antes y después (`aafe403a`), `state check` y `knowledge validate`.** No los ejecuté, por la orden de no escribir nada con el `make check` corriendo. Sustituto: la lista de ficheros frente a `contrato.yaml` y los trailers, leídos con git.
- **La re-simulación de `simular_cierre.py`** («123 passed», 24 410 bytes). Crear clones escribe. Solo comprobé que sus textos `F_DESPUES` y `R410_DESPUES` coinciden con los del informe :710-721.
- **Que Aleks lanzó D3 con «!» y con el comando dado, y que no relanzó `mensaje_del_lector.py`.** Pasó fuera del repo. Solo consta la salida `huso_enero_2024-2026-11-29.txt`.
- **El libro, las capturas, `corpus/`, el Escritorio y `data/`** (salvo `data/manifests/`): no los abrí.
- Una lectura de los tres `control_herramienta_*.txt` con un bucle `for` la negó la guardia (`NOMBRES_DE_ENTORNO`). No la rodeé: los leí con Read (enero y julio; agosto, por su línea en el informe §D3).

#### Comandos ejecutados
1. `git branch --show-current && git merge-base main HEAD && git log --format='%h %s' main..HEAD && git status --short && git diff --cached --stat`
2. `git show --stat 73d38d6d 90edf92c && git show 90edf92c --format='%h%n%B'`
3. `git diff --cached -- docs/validation/anexos/ docs/validation/HOLDOUT-EXPOSICIONES.md`
4. `git diff --cached -- docs/validation/ENTRADA-ENERO-2024.md`
5. Grep de los encabezados del informe; Read del informe :483-702, :700-796 y :797-985 y §0.3 :86-150
6. `git diff --quiet main -- src/botsito/corpus/libro.py` y grep de los mensajes y de `_NS` en `libro.py`; Read de `libro.py` :90-207
7. Read de `huso_enero_2024.py` y `libro_enero_2024.py`
8. grep de `COLUMNAS` y `CONTROL_FALLA` en `scripts/huso_por_velas.py`; `git diff --quiet main` sobre él; `git diff --name-status main...HEAD`; `git diff --cached --name-status`
9. Read de `contrato.yaml`
10. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases`; `--numstat` de HOLDOUT, del encargo, de 73d38d6d y de 90edf92c
11. Read de `knowledge/cases/kit/vistos.yaml` (entero)
12. `diff` de las líneas `>` de las respuestas del consultor del 2026-11-29 y del 2026-11-28 (encargo frente al informe estadiado)
13. Fechas de 2024-2026 y términos de resultado en las líneas añadidas desde 4ab4c04a (`git diff 4ab4c04a HEAD; git diff --cached | grep -oE …`)
14. Un bucle `for f` sobre los controles, negado por la guardia; sustituido por Read de `control_herramienta_julio.txt` y `control_herramienta_enero.txt`
15. `ls -la make-check.log`, grep de `SELLO`/`PICO`/`passed`/`failed`; `git rev-parse HEAD^{tree} 73d38d6d^{tree}`
16. Grep de «booleanos de estructura» en `libros.yaml`; Grep y Read de ADR-0037 :30-41; Grep de «Escrita tarde» en HOLDOUT
17. `git show :docs/validation/ENTRADA-ENERO-2024.md | tail -3` y recuento de líneas quitadas en HOLDOUT (rama y estadiado); un primer intento con `$'\r'`, negado por la guardia y no rodeado

## Lo que se hizo con los hallazgos de la segunda pasada

El consultor los aceptó todos (§R3, punto 2):
- **a1 (importa)**: la frase corregida, en §D5 y en el anexo de D5.
- **a2 (importa)**: §D3, «Qué salida es de qué versión del anexo».
- **a3 (importa)**: `visto_el: "2026-11-27"`, con la razón medida (§R3, punto 4).
- **a4 (menor)**: la fila de HOLDOUT del 2026-11-29 de este commit, «Escrita tarde para el
  2026-11-28».
- **a5 (menor)**: esa misma fila declara la segunda simulación y la segunda pasada.
- **a6 (menor)**: las citas de «leer estructura» para un libro sin declarar dicen ADR-0039 §1.
- **b1 (menor)**: «Cómo se aplicó» de §R2 y Desviación 13.

## Tercera pasada del revisor (subagente `revisor`, 2026-11-29), tal cual

Sin retiradas. Sus encabezados bajan un nivel.

### Informe del revisor · trabajo/entrada-enero-2024 · 2026-11-29 (tercera pasada, corta)

Alcance: el commit 894eb718 y lo estadiado (`git diff --cached`, 14 ficheros). Como corre un `make check` que toma huella del árbol, solo usé Read, Grep, Glob y git de lectura. No ejecuté `contrato_rama.py`, pytest, `kit check`, `knowledge validate`, `state check` ni ningún anexo. No abrí el libro, `corpus/`, el Escritorio ni `data/`.

En resumen: la 2.ª respuesta del 2026-11-29 está aplicada punto por punto, y la objeción de la sesión al motivo de `visto_el` es cierta contra §0.3. No hay nada que bloquee ni que importe. Quedan cinco menores, casi todos frases viejas o afirmaciones sin cita.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 0 importa, 4 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | menor | **«SOLO dateStart y entryPrice» (D3) y la parte de cuatro columnas de D5 no llevan el matiz de a1.** El matiz que aceptó el consultor vale también aquí: el lector convierte en diccionario todas las celdas de cada fila del libro, también las de resultado, antes de filtrar por día y de quedarse con las columnas pedidas. La fila de HOLDOUT nueva solo lo dice para el sábado, en el punto (4). No es exposición (2024 no tiene ningún día en una partición), pero «SOLO» se lee como «solo se cargó». | `src/botsito/corpus/libro.py`:168, :180 (`_fila_como_dict` de cada fila) y :203-204 (la proyección a `cabeceras`, después). Frente a `HOLDOUT-EXPOSICIONES.md`, fila nueva del 2026-11-29: «(3) … SOLO `dateStart` y `entryPrice` de sus filas» y «(4) … SOLO `dateStart`, `side`, `entryPrice` e `initialSL`» |
| a2 | menor | **Una causa sin medir en `vistos.yaml` y en el informe: «al copiarlos Aleks al Escritorio».** §0.3 mide las fechas de modificación (todas del 2026-11-28, de 12:00:29 a 12:31:50), pero no dice por qué tienen esa fecha. Además, en WhatsApp el nombre «WhatsApp Image 2026-11-27 at 8.16.3x PM» suele llevar la hora del mensaje. Si es así, las capturas llegaron a Aleks el 27, y la `fuente` sigue diciendo «entregado … el 2026-11-28». Esto último viene de conocimiento de fuera, no medido, y no mueve `visto_el`. | `git show :knowledge/cases/kit/vistos.yaml` (el comentario «CORREGIDA EL 2026-11-29»: «se modificaron el 2026-11-28, al copiarlos Aleks al Escritorio»); informe estadiado :467-468; §0.3 :103-111 |
| a3 | menor | **Una afirmación sin cita en la lección propuesta para `ERRORES-RECURRENTES`: «Excel enseñó «analytics» y la hoja se llama «Analytics»».** Lo que consta es que Aleks informó «analytics». Que Excel lo enseñara en minúscula no está medido; Excel suele enseñar el nombre de la hoja con sus mayúsculas. | informe estadiado, «Para la orden de cierre», la fila de ERRORES (hacia :891); la fila de HOLDOUT del 2026-11-29 (90edf92c), punto (1): «Aleks informa … llamada «analytics»» |
| a4 | menor | **Una afirmación sin cita sobre el `ContentType`: «lo que distingue transicional de estricto es el espacio de nombres».** Es la base para decir que el `ContentType` impreso no es «otro ContentType» del caso (ii). Probablemente es cierta (el ContentType impreso es el estándar del cuaderno), pero no lleva fuente, y el anexo no hace la clasificación que pedía el consultor. | `estructura_enero_2024.py`:88-97 (imprime el `ContentType` tal cual, sin clasificarlo); informe estadiado :449-451 («El `ContentType` se da tal cual: … lo que distingue … es el espacio de nombres») |

Comprobado sin hallazgos:
- **Contrato.** `tests/contract/test_libros.py` entra en `rutas_permitidas` con su motivo (`contrato.yaml`, la línea nueva). Todo lo estadiado cae en rutas permitidas. Nada de lo estadiado toca `src/`, `docs/adr/`, `knowledge/spec/`, `docs/plan/` ni `rutas_protegidas` (`git diff --cached --name-status -- src docs/adr knowledge/spec`: vacío).
- **Trailers.** Los commits de la rama que tocan `knowledge/cases` o `knowledge/corpus` son 90edf92c y a4b47d27, y los dos llevan `Fuente: ADR-0100`. El commit que viene toca `knowledge/cases/kit/vistos.yaml` (`DIRECTORIOS_CON_FUENTE`, `comun/historial.py`:33) y `libros.yaml`, así que necesita en el CUERPO `Fuente: ADR-0039, ADR-0100`. Los dos existen en `docs/adr/`, y el parser admite comas (`historial.py`:284). Una nota: §R3 punto 4 (:463) dice «con el trailer `Fuente: ADR-0100`» y la Desviación 16 dice `ADR-0039, ADR-0100`. Las dos valen; conviene que el informe diga lo mismo en los dos sitios.
- **Regímenes.** `libros.yaml` gana 21 líneas y no pierde ninguna (numstat 21/0), y la cabecera queda intacta. HOLDOUT 1/0 y el encargo 27/0. `vistos.yaml` 12/1: la única línea quitada es `visto_el` (fichero versionado, con Fuente). Ningún `A` nuevo en evidence, feedback, manifests, transcripciones ni fotogramas, y nada en holdout.
- **La entrada de `libros.yaml`.** Tiene exactamente las cinco claves que exige `_declaracion` (`corpus/libros.py`:79). El sha y `fichero` coinciden con `manifest.yaml`:34-35. La lectura es `AAAA/MM/DD HH:MM:SS` + Europe/Madrid, que casa con `huso_enero_2024-Analytics.txt`:7 y :12. La `medida` copia fielmente lo medido: 87/93 = 93,5 %, 9/93 = 9,7 %, Etc/GMT-2 3/93, 0 sin vela, «1 de 2» formatos, y los controles 100/3,4, 100/2,1 y 98,6/6,9 con COINCIDE (`huso_enero_2024-Analytics.txt`:9-39). D3 corrió antes de declarar («declarado: NO», :7) y D5 después (con las lecturas declaradas, `libro_enero_2024.txt`:1).
- **`test_libros.py`.** La regex nueva `([A-Z]{4,})\D{0,3}(\d{4})` saca «ENERO 2024» de `backtesting-analytics_ENERO_2024.xlsx` y el mes con su año de los cinco de 2026, con espacio o con guion bajo. Fija Europe/Madrid para enero de 2024. No la ejecuté.
- **HOLDOUT del día.** Fila nueva del 2026-11-29 que nombra la rama. Declara el diagnóstico, D3, D5, los `kit check`, la simulación y el revisor, y la exposición «Escrita tarde» del 28 (a4 y a5 de la segunda pasada).
- **Fechas y cifras.** Las fechas de las líneas añadidas son de 2024-01 (01, 06, 30, 31), 2026-09-09 y 2026-11-27/28/29: ningún día reservado. `PnL`, `avgClosePrice` y `dateEnd` solo salen para decir que no se leyeron. No hay ninguna cifra de resultado.
- **Columnas de resultado en los anexos.** D5 pide las seis columnas solo para `{DIA_SIN_OPERACIONES}`, quita las dos de resultado sin mirarlas, y el resto lo lee con `CABECERAS_LEIDAS` (`libro_enero_2024.py`:108-137). `estructura_enero_2024.py` no lee ninguna celda. 2024-01-06 es sábado, y los 23 laborables de enero de 2024 están bien contados.
- **La objeción de la sesión al motivo de `visto_el`, contra §0.3: CIERTA.** Las nueve fechas de modificación son del 2026-11-28, de 12:00:29 a 12:31:50 (informe :103-111). Lo que lleva el 27 son los nombres (`2026-11-27 17-43-40.mp4` y `WhatsApp Image 2026-11-27 at …`, :103-111) y el `creation_time=2026-11-27T16:43:40Z` (:119). La sesión lo dice por su nombre (Desviación 14, §R3 punto 4, el comentario de `vistos.yaml`), como pide CLAUDE.md.
- **ADR e informes cerrados.** No cambia ningún ADR en lo nuevo, y HOLDOUT solo crece.

#### Eje (b) · Encargo (2.ª respuesta del 2026-11-29)
Resumen: 0 bloquea, 0 importa, 1 menor. Requisitos: 17 hechos (dos de ellos hechos de otra forma, declarados), 2 parciales y declarados.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | El diagnóstico lee del zip solo `[Content_Types].xml` y `xl/workbook.xml` | Hecho | `estructura_enero_2024.py`:66-75 (`getinfo` de `sheet1.xml` solo para ver si existe) |
| 2 | Imprime el espacio de nombres raíz | Hecho | :76-85; `.txt`:2 |
| 3 | Imprime el número de `sheet` y sus `name` con `repr()` | Hecho | :86-90; `.txt`:3-4 |
| 4 | Imprime si existe `sheet1.xml` | Hecho | `.txt`:5 |
| 5 | Imprime si el ContentType es transicional o estricto | Hecho de otra forma, declarado: lo imprime tal cual y el informe razona (ver a4) | :91-99; informe :449-451 |
| 6 | No abre `worksheets/` ni `sharedStrings.xml`, y no imprime ninguna celda | Hecho | todo el fichero |
| 7 | Comprueba el sha dentro y sale sin leer si no es este libro | Hecho | :59-63 |
| 8 | Lo lanza Aleks, y la salida va al anexo y a HOLDOUT | Hecho (lo de Aleks, no verificable) | `.txt`; HOLDOUT nueva (2) |
| 9 | Caso (i): `PESTANA_ENERO_2024` con el nombre exacto, dicho en el informe, y D3, D4 y D5 sin preguntar | Hecho, y bien aplicado: espacio de nombres transicional, una sola hoja, `'Analytics'` (solo cambia la mayúscula) | `huso_enero_2024.py`:71; `libro_enero_2024.py`:53; informe :447-451 |
| 10 | D3 solo con `dateStart` y `entryPrice` (lo que se pide y lo que vuelve) | Hecho (ver a1 del eje a) | `huso_enero_2024.py`, sin más cambio que la constante; `huso_enero_2024-Analytics.txt` |
| 11 | D5: las seis cabeceras solo para el sábado | Hecho | `libro_enero_2024.py`:108-124; `.txt`:2 (0 filas) |
| 12 | D5: el resto con cuatro columnas | Hecho | :126-137; `.txt`:3 |
| 13 | a1: la frase tal como la dejó el consultor, en el informe y en el anexo de D5 | Hecho, literal | informe §D5 (diff :182-185); `libro_enero_2024.py`, docstring :14-15, y comentario de :59 |
| 14 | a2: decir qué salida es de qué versión | Hecho | §D3, «Qué salida es de qué versión del anexo» |
| 15 | a3: `visto_el` el 27, con la `fuente` ampliada, el motivo del 28 y `kit check` igual | Hecho. La frase de la `fuente`, hecha de otra forma y declarada (Desviación 14), con la medida que la sostiene. Que `kit check` dé lo mismo, según el informe (sha `aafe403a`) | `vistos.yaml` (estadiado); informe :463-473 |
| 16 | a3: commit nuevo con `Fuente: ADR-0100` | Parcial y declarado (pendiente del commit; va junto con D4 y D5, Desviación 16) | informe, Desviación 16 |
| 17 | a4, a5, a6 y b1, como los propuso el revisor | Hecho | HOLDOUT nueva (1) y (6); informe :460-461 y :931-937; Desviación 13 |
| 18 | Punto 3: el informe al día, «Para la orden de cierre» y el final «Rama lista para revisión, NO cerrada.» | Hecho (ver b1) | informe :865-900 y la última línea |
| 19 | Punto 3: la CI por `fix/` con el número de run | Parcial y declarado (b3 de la primera pasada: la del último commit va al mensaje final) | informe :943-946 |
| — | La respuesta copiada tal cual en el informe y al final del encargo | Hecho, idénticas | `diff` de las 24 líneas `>`: «IDENTICAS» |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | menor | **Quedan frases de antes de resolver (c) que ya no son ciertas.** Tres encabezados: «## D3. El huso: PARADA (c)», «## D4. … `libros.yaml` y `vistos.yaml`, parados por (c)» y «## D5. Lo de «Cuándo vale»: no corrió». Y en «Para la orden de cierre»: «(si el consultor resuelve (c) antes del cierre, se reescribe y se vuelve a simular)», «antes, la pestaña real de enero de 2024 (abajo)» y «Las dos, después de resolver (c)». | `git show :docs/validation/ENTRADA-ENERO-2024.md`: :566, :635, :674, :886-887, :896-897, :900 |

Lo que el encargo dice que no se toca: comprobado con git. No cambian `src/`, `knowledge/spec/`, `docs/plan/`, `meses_reservados.yaml` ni `criterio_fidelidad.yaml`, ni el libro. La cabecera de `libros.yaml` queda intacta.

#### Lo que no pude comprobar
- **El sello de lo estadiado.** `make-check.log` (16:22) solo trae «SELLO: borrado el anterior…» y «All checks passed!»; todavía no hay `SELLO` ni `PICO DE MEMORIA`.
- **`contrato_rama.py`, `state check`, `knowledge validate`, pytest de `test_libros.py` y el `kit check` de antes y después (`aafe403a`).** Escriben o están vedados con el `make check` en marcha. Lo que los sustituye: la lista de ficheros frente a `contrato.yaml`, las claves contra `corpus/libros.py`:79 y la regex del test leída a mano.
- **La segunda simulación del cierre** («123 passed», 24 376 bytes con los textos nuevos): crear clones escribe. Solo comprobé que `F_DESPUES` y `R410_DESPUES` de `simular_cierre.py` coinciden con el informe :878-890.
- **Que Aleks lanzara con «!» el diagnóstico, D3 y D5**: pasó fuera del repo; constan solo las tres salidas `.txt`.
- **Qué hora lleva el nombre de una imagen de WhatsApp** (la del mensaje o la de la descarga) y **si un xlsx Strict usa otro ContentType para el cuaderno**: es conocimiento de fuera, no medido en el repo (a2, a4).
- El libro, las capturas, `corpus/`, el Escritorio y `data/` (salvo `data/manifests/`): no los abrí.

#### Comandos ejecutados
1. `git branch --show-current && git log --format='%h %s' main..HEAD && git status --short && git diff --cached --stat && git show --stat 894eb718`
2. `git diff --cached -- docs/encargos/… contrato.yaml docs/validation/HOLDOUT-EXPOSICIONES.md knowledge/cases/kit/vistos.yaml knowledge/corpus/libros.yaml`
3. Grep de `0.3|creation_time|WhatsApp Image|modificaci` en el informe; Read del informe :90-129
4. `git diff --cached -- docs/validation/anexos/ tests/contract/test_libros.py`
5. `git diff --cached -- docs/validation/ENTRADA-ENERO-2024.md` (entero, en dos tramos)
6. Read de `src/botsito/corpus/libro.py`:95-207
7. Read de `libro_enero_2024.py`:60-187
8. Read de `knowledge/corpus/libros.yaml`; Grep de `manifest.yaml` (el sha y la ruta)
9. Grep de «pestaña: analytics|herramienta de main|control_herramienta» en el informe; Grep del encargo (D4, D5, commits) y Read del encargo :112-131
10. `diff` de las líneas `>` de la 2.ª respuesta (el encargo frente al informe estadiado): IDENTICAS, 24 líneas
11. `git diff --cached --numstat`; `git diff --name-status main` sobre evidence, feedback, manifests, transcripciones, fotogramas, holdout, src y adr; `git diff --cached --name-status -- src docs/adr knowledge/spec`
12. `git show :contrato.yaml`
13. `ls -la make-check.log` y grep de `SELLO|PICO|failed|passed`
14. Fechas y términos de resultado en las líneas `+` de `git diff --cached`, y su contexto
15. Glob de `docs/adr/{0039,0100}-*.md`; `git show :knowledge/cases/kit/vistos.yaml` (cabecera y entradas)
16. Grep de `copiarl|descarg|al Escritorio` en el informe; Grep de `Fuente|DIRECTORIOS_CON_FUENTE|split` en `comun/historial.py`
17. Grep de `def test_|REAL` en `test_libros.py`; Grep y Read de `corpus/libros.py`:60-159
18. `git log --format='%h%n%B' main..HEAD -- knowledge/spec knowledge/cases knowledge/corpus` (los trailers)
19. Encabezados y frases viejas del informe estadiado (`git show :… | grep -n`); `sed -n` de :566-575, :866-900 y :924-940; Grep de `leer estructura|ADR-0037 §5`
20. Configuración de yamllint (no hay) y líneas de más de 100 caracteres en `libros.yaml` (ya las había en `main`: :41 y :69)

## Lo que se hizo con los hallazgos de la tercera pasada

Todos menores, arreglados en el último commit:
- **a1**: la fila de HOLDOUT del 2026-11-29 del último commit dice que el lector carga las
  celdas de cada fila antes de quedarse con las columnas pedidas, también en D3 y en las cuatro
  columnas de D5; no es exposición (2024 no tiene ningún día en una partición).
- **a2**: la causa «al copiarlos Aleks al Escritorio» sale del informe y del comentario de
  `vistos.yaml`: se dice que no está medida. Que la hora del nombre de una imagen de WhatsApp sea
  la del mensaje (y entonces las capturas llegaran a Aleks el 27) tampoco está medido: no mueve
  `visto_el`, y la `fuente` sigue diciendo la entrega del 28 que dictó el consultor; se le dice.
- **a3**: la lección dice «Aleks informó «analytics»».
- **a4**: §R3 da el `ContentType` sin clasificarlo y dice que no se mide.
- **b1**: los tres encabezados y las tres frases de «Para la orden de cierre», al día; y §R3,
  punto 4, nombra el trailer del commit como la Desviación 16.

## Estado

**Lista para revisión, NO cerrada.** Enero de 2024 entra sin medir, por el orden de ADR-0100 §2:
la guardia lo lee (D1, comparación caso a caso con `main`), sus velas M1 están (D2, sin (f)), el
huso del libro se midió por velas con control (D3: Europe/Madrid, 87/93 frente a 9/93), y el libro
se declara en `libros.yaml`, `vistos.yaml` (`visto_el` del 2026-11-27) y `HOLDOUT-EXPOSICIONES.md`
(D4). Lo de «Cuándo vale» que sale del libro (D5): seis columnas, 93 filas sin stop vacío ni lado
o entrada raros, y tres días laborables sin filas, el 1 (festivo) y el 30 y el 31, que según Aleks
no se grabaron: el libro cuenta para los días grabados, del 2 al 29 (añadido del consultor). Además,
D0 (el recuadro de ADR-0100 §2 y la frase de `CLAUDE.md`), la NOTA de ADR-0039 §1, el
diagnóstico de estructura autorizado y D6 como hechos (la línea del trader, pendiente). Ninguna
medida de §3, ningún resultado, ni el vídeo ni las siete capturas de Analytics abiertos, y `src/`
sin tocar.

Rama lista para revisión, NO cerrada.
