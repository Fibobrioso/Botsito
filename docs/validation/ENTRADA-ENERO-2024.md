# ENTRADA-ENERO-2024 · El libro del backtest con costes de enero de 2024 entra sin medir (R4.10)

> PLANTILLA: informe de la rama `trabajo/entrada-enero-2024`. Estado: lista para revisión, NO
> cerrada, **con la PARADA (c) por segunda vez**: el lector no encuentra en el libro de enero de
> 2024 ni la pestaña `backtesting-analytics` (2026-11-28) ni `analytics`, la que nombró Aleks
> (2026-11-29, §R2), así que D3 no midió el huso, `libros.yaml` no declara el libro y D5 no corrió;
> decide el consultor. Hechos y sellados: la apertura, D0, D1, D2, el inventario, la NOTA de
> ADR-0039 §1 y la entrada 2024-01 de `vistos.yaml`. La fase 0, D0 a D6, la comparación caso a
> caso de la guardia, las desviaciones, las exposiciones y los informes del revisor, abajo.

Rama `trabajo/entrada-enero-2024`, abierta el 2026-11-28 desde `main` en 48f2b92f (commit de
estado sobre el merge 6e3e9665 del tag `stable/F39s-vad-julio`). Encargo:
`docs/encargos/trabajo-entrada-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`;
la letra F de la Next Action).

## Lo que queda parado, y por qué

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

## D3. El huso: PARADA (c)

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
  se llame). Distinguirlo es leer estructura (ADR-0037 §5): no se hace sin decisión.

## D4. La declaración: el inventario hecho; `libros.yaml` y `vistos.yaml`, parados por (c)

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
- **`libros.yaml` y `tests/contract/test_libros.py`**: no se tocan. Sin la medida de D3 no hay
  `lecturas` que declarar, y la PARADA (c) lo para. `test_libros.py` no entra al contrato (lo
  habría hecho en ese commit).

## D5. Lo de «Cuándo vale»: no corrió

**El 2026-11-29** el anexo cambia como pide la respuesta del consultor (§R2, punto 2): la pestaña
`analytics`; las seis cabeceras se piden solo para el sábado 2024-01-06, para que el lector
compruebe la cabecera sin cargar ningún valor de `avgClosePrice` ni `dateEnd`; y el resto, para
todos los días, solo con `dateStart`, `side`, `entryPrice` e `initialSL`. Sigue sin correr, porque
exige el libro declarado. Lo que sigue describe la versión del 2026-11-28.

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
| D3 | El huso | Anexo y controles, sí; la medida, PARADA (c) | §D3 |
| D4 | Inventario; `libros.yaml`, `vistos.yaml`, HOLDOUT | Inventario, `vistos.yaml` (§R2, punto 3) y HOLDOUT, sí; `libros.yaml`, PARADA (c) | §D4 |
| D5 | Lo de «Cuándo vale» | Anexo escrito, sin correr: PARADA (c) | §D5 |
| D6 | Las condiciones de ADR-0100 §2, como hechos | Sí; la respuesta del trader, pendiente | §D6 |
| 6 | Commits sellados, CI por `fix/`, informe, revisor | Sí: cada commit sellado; la CI sobre c7b55aac; el revisor y sus respuestas, abajo; la CI del último commit, en el mensaje final a Aleks (no cabe en el commit que la dispara) | abajo; hallazgo b3 |
| §R | La respuesta del consultor, punto por punto | Sí | §R, «Cómo se aplicó» |
| §R2 | La respuesta a la PARADA (c), punto por punto | Sí, hasta la PARADA (c) de D3 | §R2, «Cómo se aplicó» |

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
   de 2026, los `kit check` de `vistos.yaml`; D5 no corrió.

`PROJECT_STATE.md`: 24 175 bytes en la rama (tope 25 000; 24 054 en `main`): cambian `Current
Branch`, `Current Feature`, el recuento de tests (2249 → 2251) y las dos líneas del Archivo 88.

## Para la orden de cierre

Una propuesta por línea; las dos primeras, simuladas en un clon desechable con
`anexos/ENTRADA-ENERO-2024/simular_cierre.py` contra TODOS los tests que leen `PROJECT_STATE.md` o
la hoja de ruta (`test_documentos_vivos`, `test_ids_citados`, `test_adr`, `test_estado_sesion`,
`test_historia`, `test_hoja_de_ruta`, `test_kit`, `test_project_state`, `test_project_state_rutas`,
`test_push_atomico` y `test_tree`): «123 passed», y `PROJECT_STATE.md` queda en 24 410 bytes
(simulado otra vez el 2026-11-29, con el texto de abajo).

- **La F de la Next Action**: «F17 (ADR-0099 §5; F17-HISTORIAL.md y F17-ORDENES.md, sin correr) y
  el backtest del trader con costes (ADR-0100, R4.10), pendientes.» pasa a «F17 (ADR-0099 §5;
  F17-HISTORIAL.md y F17-ORDENES.md, sin correr), pendiente; el backtest del trader con costes
  (ADR-0100, R4.10): enero de 2024 en el corpus y en vistos.yaml, con la guardia y sus velas,
  pero SIN DECLARAR, porque el lector no encuentra en su libro la pestaña esperada
  (ENTRADA-ENERO-2024.md, PARADA c; decide el consultor); julio de 2024, pendiente.» (si el consultor resuelve (c) antes del cierre, se
  reescribe y se vuelve a simular).
- **El `Estado` de R4.10** en `HOJA-DE-RUTA.md`: «ABIERTA.» pasa a «ABIERTA. Enero de 2024
  (`trabajo/entrada-enero-2024`, ENTRADA-ENERO-2024.md): la guardia lo lee, sus velas M1 están, y
  su libro está en el corpus y en vistos.yaml, pero sin declarar: el lector no encuentra ni
  `backtesting-analytics` ni `analytics` (PARADA c, decide el consultor). Julio de 2024,
  pendiente, y con él §3 y §4 sobre los dos meses (ADR-0100 §2, recuadro del 2026-11-28).»
- **La fila de esta rama en `ERRORES-RECURRENTES.md`** (las cuatro columnas de la tabla; la segunda
  se completa con el informe del revisor):

  ```
  | `trabajo/entrada-enero-2024` | <hallazgos del revisor> | Errores del consultor, apuntados: (a) el cierre de F39s mandó copiar «tal cual» una línea de Technical Debt sin probarla contra los tests de PROJECT_STATE.md, y test_las_rutas_de_project_state_existen rompió por una ruta con llaves; (b) el encargo de esta rama dio una ruta del material (backtest-costes-2024\enero\) que no comprobó y no existía; (c) pidió la lectura de las fechas del libro antes de declararlo sin ver que era una excepción a ADR-0039 §1 (la cazó el auditor). | Lecciones: toda línea que una orden manda a PROJECT_STATE.md se simula contra TODOS sus tests antes de entregarla; la ruta del material se comprueba con un ls antes de escribirla en un encargo; un guion de anexo con la raíz por argumento no lo ejecuta la sesión (la guardia niega el sys.path.insert), así que lo lanza Aleks con «!» desde el principio; un guion que diagnostica no agrupa los errores del lector: imprime su mensaje (D3 dijo «formato» y era la pestaña); un anexo de diagnóstico pide solo las columnas que el encargo deja leer (mensaje_del_lector.py pidió las seis para todos los días; respuesta del consultor del 2026-11-29); y lo que alguien ve de un libro en Excel (el nombre de una pestaña) se comprueba con el lector antes de construir sobre ello (la pestaña «analytics» no la encontró). |
  ```
- **La medida de ADR-0100 §3 en la rama de julio** (respuesta del consultor del 2026-11-29, punto
  1): el código de medida (premisa, viabilidad) lee hoy `PESTANA_OPERACIONES`; la rama de julio
  tiene que pasar la pestaña de cada libro desde lo declarado. Si eso exige tocar `src/`, va con su
  propio test y, si cambia un contrato del lector, con su ADR. Y para eso, antes, la pestaña real
  de enero de 2024 (abajo).
- **La rama siguiente**: el vídeo de enero de 2024 (su `video_id`, su `drive_id`, la transcripción y
  la comparación con lo de D5 y con las condiciones de ADR-0100 §2), que nombre como EXCLUIDAS las
  siete capturas de Analytics de `backtest-costes-2024\` (añadido del consultor); y la de julio de
  2024, también. Las dos, después de resolver (c), porque D5 es lo que el vídeo compara.

## Lo que pide decidir al consultor (PARADA (c))

**Desde el 2026-11-29.** El lector tampoco encuentra la pestaña `analytics` que Aleks vio en
Excel (§D3). El lector compara el nombre exacto, y solo entre las hojas del espacio de nombres de
SpreadsheetML transicional (`src/botsito/corpus/libro.py`:58 y :140-147), así que caben al menos
dos causas, que no se distinguen sin leer estructura (ADR-0037 §5): que el nombre no sea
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
  estructura (ADR-0037 §5), así que necesita su decisión escrita, como la NOTA;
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

## Estado

**Lista para revisión, NO cerrada, con la PARADA (c) por segunda vez.** Hecho y sellado: la
apertura, D0 (el recuadro de ADR-0100 §2 y la frase de `CLAUDE.md`), D1 (enero de 2024 en la
guardia, con sus tests y la comparación caso a caso con `main`), D2 (las velas M1 de enero de
2024, sin (f)), el inventario del libro (sin (e)), la NOTA de ADR-0039 §1 dictada por el
consultor, la lectura de fechas de Aleks (sin (g)), la entrada 2024-01 de `vistos.yaml` (kit
check igual) y D6. Parado por (c): el lector no encuentra en el libro ni `backtesting-analytics`
ni `analytics`, así que no hay huso medido (D3), ni declaración en `libros.yaml` (D4), ni lo de
«Cuándo vale» (D5); decide el consultor («Lo que pide decidir al consultor»). Ninguna fila del
libro se leyó, ningún resultado, ni el vídeo ni las siete capturas de Analytics se abrieron, y
`src/` no se tocó.

Rama lista para revisión, NO cerrada.
