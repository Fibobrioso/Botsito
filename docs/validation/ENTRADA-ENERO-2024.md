# ENTRADA-ENERO-2024 · El libro del backtest con costes de enero de 2024 entra sin medir (R4.10)

> PLANTILLA: informe de la rama `trabajo/entrada-enero-2024`. Estado: lista para revisión, NO
> cerrada, **con la PARADA (c)**: el libro de enero de 2024 no tiene la pestaña
> `backtesting-analytics`, así que D3 no midió el huso, D4 no declaró el libro (ni `libros.yaml` ni
> `vistos.yaml`) y D5 no corrió; decide el consultor. Hechos y sellados: la apertura, D0, D1, D2,
> el inventario (primera mitad de D4) y la NOTA de ADR-0039 §1. La fase 0, D0 a D6, la comparación
> caso a caso de la guardia, las desviaciones, las exposiciones del día y el informe del revisor,
> abajo.

Rama `trabajo/entrada-enero-2024`, abierta el 2026-11-28 desde `main` en 48f2b92f (commit de
estado sobre el merge 6e3e9665 del tag `stable/F39s-vad-julio`). Encargo:
`docs/encargos/trabajo-entrada-enero-2024.md`. Tramo: R4 (R4.10 de `docs/plan/HOJA-DE-RUTA.md`;
la letra F de la Next Action).

## Lo que queda parado, y por qué

- **PARADA (c): para D3 a D5.** El lector único, pedido el libro de enero de 2024 con cada formato
  del vocabulario, da las dos veces «backtesting-analytics_ENERO_2024.xlsx: no tiene la pestana
  esperada 'backtesting-analytics' (no se nombran las que si tiene: enumerarlas seria leer
  estructura, ADR-0037 §5)» (`anexos/ENTRADA-ENERO-2024/mensaje_del_lector.txt`). Lo esperado que
  falta es la PESTAÑA; si las seis columnas están dentro de otra pestaña no se sabe, porque el
  lector para antes. No se leyó ni una fila del libro, no se tocó `src/`, y ni `libros.yaml` ni
  `vistos.yaml` cambian. Decide el consultor (§D3, «Lo que pide decidir»).
- **Lo que queda a la vista por la PARADA**: las velas de D2 ya están en `data/manifests/` y la
  entrada de `vistos.yaml` no, así que un `kit build` NUEVO metería hoy los días de enero de 2024
  en su universo (`manifiestos_del_prefijo`, §0.5). No hay ningún `kit build` previsto; se dice
  para que la decisión del consultor lo cubra.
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
    los tres COINCIDE. El método sirve; lo que no se puede leer es el libro.
- **Sin veredicto de huso para enero de 2024**: no es NO CONCLUYENTE (PARADA (d)), es que no hay
  filas que medir.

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
- **`libros.yaml`, `vistos.yaml` y `tests/contract/test_libros.py`**: no se tocan. Sin la medida
  de D3 no hay `lecturas` que declarar, y la PARADA (c) para D4. `test_libros.py` no entra al
  contrato (lo habría hecho en ese commit). La entrada de `vistos.yaml` no depende de leer el
  libro, pero el encargo la pone en el commit de D4 y la PARADA lo para entero: lo decide el
  consultor (véase «Lo que queda parado»).

## D5. Lo de «Cuándo vale»: no corrió

El anexo `anexos/ENTRADA-ENERO-2024/libro_enero_2024.py` está escrito y en la rama, SIN EJECUTAR:
exige la declaración en `libros.yaml` y sale con error sin ella. Hace lo que pide D5: las seis
columnas como cabeceras esperadas (de `avgClosePrice` y `dateEnd` se quita el valor de cada fila
en cuanto el lector la devuelve, sin mirarlo: el lector no tiene un modo «solo la cabecera»,
hallazgo 9 del auditor); cuántas filas, cuántas sin `initialSL`, con un `side` que no sea `buy` ni
`sell`, con un `entryPrice` que no sea un número y en fin de semana; los días laborables de enero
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
   lector qué falta (PARADA (c)), porque la línea de D3 lo agrupaba mal.
8. **El contrato** corrigió su comprobación de `kit check` (exige `--sesion`) en el commit de D0.
9. **La guardia fuera del repo** (§0.5): en el Escritorio no protege el vídeo ni las capturas, y
   desde D1 abre el libro por su nombre. La sesión no abrió nada de allí salvo para hashear.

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
| D4 | Inventario; `libros.yaml`, `vistos.yaml`, HOLDOUT | Inventario y HOLDOUT, sí; lo demás, PARADA (c) | §D4 |
| D5 | Lo de «Cuándo vale» | Anexo escrito, sin correr: PARADA (c) | §D5 |
| D6 | Las condiciones de ADR-0100 §2, como hechos | Sí; la respuesta del trader, pendiente | §D6 |
| 6 | Commits sellados, CI por `fix/`, informe, revisor | Sí | abajo |
| §R | La respuesta del consultor, punto por punto | Sí | §R, «Cómo se aplicó» |

## Las exposiciones del día y el tamaño de `PROJECT_STATE.md`

Cuatro filas de `HOLDOUT-EXPOSICIONES.md` del 2026-11-28 para esta rama, cada una escrita antes del
`make check` de su commit:
1. la apertura, la fase 0, D0, D1 y D2 (antes del primer `make check` y de leer nada del libro);
2. lo leído después hasta D2: los controles de la herramienta del huso sobre días `dev`, los dos
   `kit check` (que leen, por recuento, las velas de 24 días reservados) y los tests en el clon;
3. lo que Aleks leyó del libro (la mínima y la máxima de `dateStart`, tal cual) y las siete
   capturas de Analytics que mandó el trader, sin abrir;
4. D3 y la PARADA (c): ninguna fila del libro de enero de 2024; los controles sobre enero, agosto y
   julio de 2026.

`PROJECT_STATE.md`: 24 175 bytes en la rama (tope 25 000; 24 054 en `main`): cambian `Current
Branch`, `Current Feature`, el recuento de tests (2249 → 2251) y las dos líneas del Archivo 88.

## Para la orden de cierre

Una propuesta por línea; las dos primeras, simuladas en un clon desechable con
`anexos/ENTRADA-ENERO-2024/simular_cierre.py` contra TODOS los tests que leen `PROJECT_STATE.md` o
la hoja de ruta (`test_documentos_vivos`, `test_ids_citados`, `test_adr`, `test_estado_sesion`,
`test_historia`, `test_hoja_de_ruta`, `test_kit`, `test_project_state`, `test_project_state_rutas`,
`test_push_atomico` y `test_tree`): «123 passed», y `PROJECT_STATE.md` queda en 24 375 bytes.

- **La F de la Next Action**: «F17 (ADR-0099 §5; F17-HISTORIAL.md y F17-ORDENES.md, sin correr) y
  el backtest del trader con costes (ADR-0100, R4.10), pendientes.» pasa a «F17 (ADR-0099 §5;
  F17-HISTORIAL.md y F17-ORDENES.md, sin correr), pendiente; el backtest del trader con costes
  (ADR-0100, R4.10): enero de 2024 en el corpus, con la guardia y sus velas, pero SIN DECLARAR,
  porque su libro no trae la pestaña esperada (ENTRADA-ENERO-2024.md, PARADA c; decide el
  consultor); julio de 2024, pendiente.» (si el consultor resuelve (c) antes del cierre, se
  reescribe y se vuelve a simular).
- **El `Estado` de R4.10** en `HOJA-DE-RUTA.md`: «ABIERTA.» pasa a «ABIERTA. Enero de 2024
  (`trabajo/entrada-enero-2024`, ENTRADA-ENERO-2024.md): la guardia lo lee, sus velas M1 están y su
  libro está en el corpus, pero sin declarar: no trae la pestaña `backtesting-analytics` (PARADA c,
  decide el consultor). Julio de 2024, pendiente, y con él §3 y §4 sobre los dos meses (ADR-0100
  §2, recuadro del 2026-11-28).»
- **La fila de esta rama en `ERRORES-RECURRENTES.md`** (las cuatro columnas de la tabla; la segunda
  se completa con el informe del revisor):

  ```
  | `trabajo/entrada-enero-2024` | <hallazgos del revisor> | Errores del consultor, apuntados: (a) el cierre de F39s mandó copiar «tal cual» una línea de Technical Debt sin probarla contra los tests de PROJECT_STATE.md, y test_las_rutas_de_project_state_existen rompió por una ruta con llaves; (b) el encargo de esta rama dio una ruta del material (backtest-costes-2024\enero\) que no comprobó y no existía; (c) pidió la lectura de las fechas del libro antes de declararlo sin ver que era una excepción a ADR-0039 §1 (la cazó el auditor). | Lecciones: toda línea que una orden manda a PROJECT_STATE.md se simula contra TODOS sus tests antes de entregarla; la ruta del material se comprueba con un ls antes de escribirla en un encargo; un guion de anexo con la raíz por argumento no lo ejecuta la sesión (la guardia niega el sys.path.insert), así que lo lanza Aleks con «!» desde el principio; y un guion que diagnostica no agrupa los errores del lector: imprime su mensaje (D3 dijo «formato» y era la pestaña). |
  ```
- **La rama siguiente**: el vídeo de enero de 2024 (su `video_id`, su `drive_id`, la transcripción y
  la comparación con lo de D5 y con las condiciones de ADR-0100 §2), que nombre como EXCLUIDAS las
  siete capturas de Analytics de `backtest-costes-2024\` (añadido del consultor); y la de julio de
  2024, también. Las dos, después de resolver (c), porque D5 es lo que el vídeo compara.

## Lo que pide decidir al consultor (PARADA (c))

El libro (`3e7c874f…62dc`) no tiene la pestaña `backtesting-analytics`, que es la que lee el
lector único (`PESTANA_OPERACIONES`, `src/botsito/corpus/libro.py`:57) y la que traían los libros
de enero, abril, mayo, julio y agosto de 2026. Qué pestañas tiene no se sabe: el lector no las
nombra (ADR-0037 §5). Caminos, sin recomendar uno sobre otro porque cambian lo que se puede leer:
- que el trader lo **exporte otra vez** desde FX Replay con el formato de siempre (la sesión de
  enero sigue en FX Replay: el mensaje de Aleks del 2026-11-28 le pide que no la borre). Un libro
  nuevo es otro sha y otra entrada del inventario;
- que **Aleks mire el nombre de la pestaña** en Excel, como miró la columna de fechas: es leer
  estructura (ADR-0037 §5), así que necesita su decisión escrita, como la NOTA;
- que **el lector acepte otra pestaña** por un ADR: es `src/`, fuera de esta rama.

Y, aparte, si la entrada de `vistos.yaml` de 2024-01 entra ya, sin esperar al libro (no depende de
leerlo; hoy un `kit build` nuevo metería enero de 2024 en su universo).

## La CI de Linux

`git push origin trabajo/entrada-enero-2024:refs/heads/fix/entrada-enero-2024`, sobre c7b55aac
(D0 a D2 y la guardia): run 46193697889, `completed` / `failure` con un único fallo, el aceptado:
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo` («ERROR: PROJECT_STATE declara la rama
'trabajo/entrada-enero-2024'; la rama actual es 'fix/entrada-enero-2024'»); «1 failed, 3747 passed,
103 skipped». La de la punta final de la rama, abajo.
