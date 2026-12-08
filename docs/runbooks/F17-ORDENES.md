# La medida de las órdenes stop y el grabador de ticks de la demo de FTMO (F17, segunda parte)

Para Aleks, en las pruebas gratuitas de FTMO que se activen después (otras ramas). Dos scripts de
MetaTrader 5: **`tools/mql5/MedirOrdenesFTMO.mq5`** (versión 1.0) coloca órdenes stop en la DEMO y
registra cada entrada stop, cada cierre por stop y cada cierre a mercado con los ticks del servidor;
**`tools/mql5/GrabarTicksFTMO.mq5`** (versión 1.1, desde `trabajo/grabador-sin-bucle`) graba los
ticks de EURUSD, una hora por fichero.
El repositorio los lee con el criterio escrito antes de cualquier llenado
(`docs/plan/F17-ORDENES.yaml`): el deslizamiento por clase (ADR-0092 §4, ADR-0099 §5) y el spread
de FTMO por hora. **No cambia nada de la estrategia ni de los parámetros**: `deslizamiento` sigue en
`pendiente_F17` hasta que el ADR que resuelva C, o la rama que lea la medida, diga cómo entra.
Rama: `trabajo/f17-ordenes`; el historial, en `docs/runbooks/F17-HISTORIAL.md`.

## Antes de nada: la pregunta a FTMO

**La medida no se lanza hasta que FTMO conteste** al correo de Aleks del 2026-11-26 (si la prueba
gratuita ejecuta como el Challenge y la cuenta real, P4-08; y si medir con un guion propio, con 1 lote
y unos 25, es práctica prohibida, hiperactividad o afecta a un Challenge futuro: R13, R16 y R17;
el correo, en `docs/validation/F17-ORDENES.md`). El historial y el grabador sí, porque solo leen. Si
la respuesta dice que mezclar los dos tamaños incumple R17, se hace un estrato por prueba; si dice
que la medida está prohibida, no se corre. En los dos casos, PARADA al consultor en la rama de la
prueba. La respuesta entra parafraseada, nunca literal.

## Las pruebas

Cada prueba gratuita dura 14 días y solo puede haber una activa. Lo que hace falta (D3): **100
muestras por clase en el estrato «uno»** (1,00 lote) y **30 por clase en el «bot»** (el lote de
ADR-0081 D2, unos 25); si la mediana «bot» pasa a la «uno» en 1 punto o más, el lote importa y hacen
falta 100 «bot» por clase. Cada ciclo da una entrada y una salida (por stop, o a mercado a los 300
s), así que los ciclos son las muestras de la clase más escasa entre las dos salidas.

- **Antes de lanzar nada en una prueba nueva**: los `F17G_*` y `F17M_*` de la prueba anterior que
  queden en **MQL5 → Files** se mueven a una carpeta propia (p. ej. `MQL5\Files\prueba-<fecha>\`),
  para que el grabador no intente rehacer desde ellos ni la medida cuente sus rechazadas.
- **La primera prueba**: el historial primero (`F17-HISTORIAL.md`), luego el grabador en marcha todo
  el tiempo, y la medida: «uno» entero (unos 250 ciclos, unos 3 días de ventana) y lo que quepa de
  «bot». **Los dos estratos, repartidos en los mismos días y horas**: el estrato va por ejecución
  (`InpEstrato`), así que cada día de medida se alternan ejecuciones «uno» y «bot» a lo largo de la
  ventana (p. ej. una «uno» de 07:00 a 09:00, una «bot» de 09:00 a 11:00, y al día siguiente al
  revés), para que las dos medianas salgan de las mismas condiciones de mercado. No se hace «uno»
  entero primero y «bot» después.
- **Las siguientes**: «bot» hasta sus 30 por clase. **Cuántas, no está medido**, y el plan se rehace
  con lo que mida la primera (la fracción de ciclos que salen por stop y el coste por ciclo). Las dos
  estimaciones, las dos SUPUESTOS (F17-ORDENES.md, 0.4 y el auditor):
  - con el supuesto de martingala (el coste esperado de un ciclo «bot» es la comisión, el spread y el
    deslizamiento, 150-200 USD): una prueba más para «bot», dos con margen; seis o siete más si el
    lote importa;
  - con la del auditor (unos 20 ciclos «bot» por prueba, contando unos 575 USD por un ciclo que sale
    por stop y unos 175 por uno a mercado): unas tres pruebas para «bot»; unas diez si el lote importa.

## Lo que hacen, y lo que no hacen nunca

**MedirOrdenesFTMO** (`tests/contract/test_medir_ordenes_ftmo.py`):

- **se niega a correr si la cuenta no es DEMO**, antes de cualquier petición, con la condición de
  `MedirDemoFTMO.mq5`; y si el capital del historial no es el de la prueba (100.000);
- **solo EURUSD y su número mágico** (57057100, que no es el de `MedirDemoFTMO`); la limpieza solo
  toca lo suyo;
- **un ciclo cada vez**, alternando compra y venta: una orden stop a 5 puntos del precio, con su stop
  a 18 puntos en la orden (y un objetivo lejano de respaldo, por si el script muere) y caducidad; si
  no se llena en 120 s se borra; si se llena, sale por su stop o, a los 300 s, a mercado;
- tras cada llenado, espera 5 s y guarda los ticks del servidor desde que se puso hasta que se llenó;
- al empezar, tras cada ciclo y al terminar, borra lo suyo y comprueba que no queda nada.

**Los topes**, cada uno leído de la cuenta y de su historial, así que valen igual si se relanza el
mismo día. Son constantes del script; un test exige que sean estos:

| tope | valor | qué hace |
|---|---|---|
| (a) peor caso de todo lo vivo, compras y ventas | 1.000 USD | si con el lote del estrato no cabe, se baja el lote hasta que quepa; si ninguno cabe, para |
| (b) pérdida del día de riesgo | 3.000 USD | para si la equity de la cuenta baja del saldo al empezar el día menos esto |
| (c) pérdida total | 8.000 USD | para si la equity baja del capital inicial menos esto |
| (d) peticiones de trading del día | 500 | las cuenta del historial y de sus propios CSV del día (las rechazadas) |
| pausa entre peticiones | 1.500 ms | fija, no es una entrada |
| (e) margen hasta el cierre de la sesión | 150 min | no coloca nada más cerca del fin de la sesión de hoy |
| ventana muerta | de 22 a 3 h del servidor | ni coloca ni tiene nada: así el saldo a las 00:00 del servidor es el de las 00:00 de España |

**Los topes (b) y (c) son de la cuenta entera**, como los cuenta FTMO: **mientras corre la medida, en
esa cuenta no opera nada más** (el exportador y el grabador solo leen). Las 2 h 30 min de (e) son un
margen nuestro, no de R15 (que habla de dos horas o menos antes de un cierre de al menos dos), y las
sesiones de MetaTrader no traen los festivos (ADR-0068, «Alternativas», 2): **no se lanza la medida
un día con un cierre anunciado por FTMO, ni el día hábil anterior**.

**GrabarTicksFTMO** (`tests/contract/test_grabar_ticks_ftmo.py`):

- **no opera**: no llama a ninguna función de órdenes ni de posiciones; no necesita *Algo Trading*;
- se niega fuera de DEMO; solo EURUSD;
- graba en bucle, una hora del servidor por fichero, escrito primero en `.part` y renombrado al
  cerrar la hora, así que un `.csv` está siempre entero;
- desde la 1.1 (`docs/validation/GRABADOR-SIN-BUCLE.md`): si la hora del servidor pasa sin que llegue
  un tick de la siguiente, y el grabador está al día (no se está poniendo al día tras una desconexión,
  con lotes llenos), la **cierra por reloj** (nota `grabada, cerrada por reloj`). Los ticks de
  una hora ya cerrada que lleguen después (por ejemplo, de golpe al reconectar) **se cuentan, en una
  línea por hora**, y el grabador sigue. Cada hora cerrada por reloj, y cada hora que se salte sin
  dejar `.csv`, se **reverifica una vez** contra el servidor: su `.csv` solo se rehace si el servidor
  da más ticks de los que se escribieron en vivo;
- **si algo falla, se para a la vista**: una escritura que no sale entera, una hora que no se puede
  abrir, cerrar o renombrar, menos de 2.000 MB libres en el disco de `MQL5\Files`, el control con
  20.000 líneas, o un lote de ticks en el que no puede avanzar. Sale una ventana **«GrabarTicksFTMO se
  detiene: …»** con el motivo, el control lo apunta en `fallo` si aún puede escribir en él (con el tope
  de 20.000 líneas ya no: el motivo queda solo en la ventana y en la pestaña Expertos) y el script sale
  del gráfico. La hora en curso queda en `.part` y se rehace al relanzarlo; **díselo a la sesión antes de
  relanzarlo**.

Lo que no se sabe de MetaTrader se mide con lo que sale (ADR-0082 D7): en qué huso van las sesiones
(la capa las da por servidor), si una petición rechazada entra en el historial, si a los 5 s el
terminal tiene todos los ticks del llenado y hasta dónde guarda el servidor los ticks hacia atrás;
y, de lo que el revisor de la rama no pudo medir, si `CopyTicksRange` bloquea en un script, si se
puede pedir algo en los 3 s que siguen a quitar el script del gráfico (la limpieza de al terminar) y
si FTMO mueve el saldo con deals que no son de trading (el tope diario solo resta los de trading). Si
EURUSD no admite caducidad en las pendientes, el guion se niega al empezar; y una colocación
rechazada para la ejecución.

## Una vez: compilarlos e instalarlos

La guardia de Claude Code no deja a la sesión lanzar MetaEditor con un guion cambiado en la rama:
lo lanzas tú, con el comando exacto que te da el consultor tras revisar el diff, desde la raíz del
repositorio (una línea `!`), sobre los ficheros commiteados (tienen que estar en el índice de git):

    uv run python src/botsito/mql5bridge/compilar.py herramienta --repo . --metaeditor "<ruta de MetaEditor64.exe>" --salida docs/validation/anexos/F17-ORDENES --instalar "<carpeta de datos del terminal>" tools/mql5/MedirOrdenesFTMO.mq5 tools/mql5/GrabarTicksFTMO.mq5

El log tiene que decir **0 errors, 0 warnings** para los dos. El `.ex5` no entra en git.

## Una versión nueva del grabador, con el grabador en marcha

Por ejemplo, la 1.1. Con la rama que la trae sacada y sus ficheros commiteados, en este orden:

1. **Quita el script del gráfico** (la cruz junto a su nombre, arriba a la derecha del gráfico). El EA,
   si está en otro gráfico, no se toca. La hora en curso queda en `.part` y se rehace al relanzarlo.
2. **Compila e instala solo el grabador**, desde la raíz del repositorio, con una línea `!`:

       uv run python src/botsito/mql5bridge/compilar.py herramienta --repo . --metaeditor "<ruta de MetaEditor64.exe>" --salida docs/validation/anexos/GRABADOR-SIN-BUCLE --instalar "<carpeta de datos del terminal>" tools/mql5/GrabarTicksFTMO.mq5

   `compilar.py herramienta` no cierra el terminal. El log
   (`docs/validation/anexos/GRABADOR-SIN-BUCLE/GrabarTicksFTMO.log`) tiene que decir **0 errors, 0
   warnings**, y su cabecera `# fuente: … sha256 <sha>` ser el `sha256sum` del fuente commiteado.
   `compilar.py` instala aunque haya avisos (y entonces sale con 1): se lee el log, no solo cómo sale.
3. **Relánzalo**: arrastra **GrabarTicksFTMO** al gráfico de EURUSD, como siempre. Rehace del servidor
   desde la hora siguiente al último `.csv` entero.
4. **Comprueba el control nuevo** (el `F17G_control_<AAAAMMDD_HHMMSS>.csv` más reciente de
   **MQL5 → Files**): su segunda línea dice la versión nueva, `"version_script","1.1",""`.

## Cada vez: el grabador

1. Un gráfico de EURUSD. **Ver → Navegador → Scripts → Botsito**, arrastra **GrabarTicksFTMO**.
   No tiene entradas.
2. **Déjalo corriendo** toda la prueba. Para pararlo, quítalo del gráfico: la hora en curso queda en
   `.part`.
3. **Si el terminal se cierra o se reinicia, el grabador no vuelve solo** (un script no se recarga;
   un servicio sí, pero `compilar.py` solo instala scripts): **relánzalo** igual. Al relanzarlo
   borra el `.part` y rehace del servidor, hora a hora, desde la siguiente al último `.csv` entero,
   **como mucho 72 horas hacia atrás** (un fin de semana y una noche). Una hora sin ticks sale en el
   control como **HUECO** si es de un día laborable (el servidor ya no la guarda) y como
   **`mercado_cerrado`** si es de sábado o domingo del servidor; el lector las cuenta por separado.
   Si el último `.csv` está más atrás de 72 horas (por ejemplo, de una prueba anterior que no se
   movió), no rehace nada: escribe **`hueco_largo`** con las horas que faltan y empieza como la
   primera vez.
4. La primera vez empieza al inicio de la hora en que lo lanzas, nunca antes.
5. El control apunta el número de la cuenta (`login`) para saber de qué prueba es cada grabación;
   **ese número no se copia al repositorio** (ni al manifiesto ni a ningún informe): es público.
6. **Las líneas del control de la 1.1**, además de las de la 1.0: `ticks_tarde_<AAAA-MM-DD_HH>` (los
   ticks que llegaron con su hora ya cerrada: cuántos, y el primero y el último),
   `reverificada_<AAAA-MM-DD_HH>` (cuántos ticks dio el servidor al reverificar la hora, cuántos se
   escribieron en vivo y si el `.csv` se pisó), `sin_reverificar_<AAAA-MM-DD_HH>` (las que quedaban
   al pararlo), `disco_libre_mb` (al arrancar) y `fallo` (por qué se paró). La 1.0 escribía en su
   lugar una línea `tick_tarde` por tick. Un lunes salen unas 48 `reverificada_` del fin de semana,
   con 0 ticks: es lo normal. Tras una reconexión, alguna hora puede traer `ticks_tarde_` y su
   `reverificada_` con `pisada`: también es lo esperado (el terminal tardó en tener esos ticks).
7. **Una hora con `sin_reverificar_`, o con `NO SE PUDO PISAR` en su `reverificada_`, se queda con su
   `.csv` de en vivo, que puede estar incompleto**, y el relanzado no la rehace (empieza en la hora
   siguiente al último `.csv`). No la borres ni la muevas: **díselo a la sesión**, que la anota para la
   rama de la lectura (se lee como posiblemente incompleta, o se reverifica contra el servidor).

## Cada vez: comprobar el grabador, una vez al día

- **El control del arranque en curso no pasa de 1 MB.** Un relanzado de 72 h escribe unas 375 líneas y
  una semana normal del orden de 300 (unos 25 KB): **un control de más de 1 MB es una alarma**. Si
  pasa, quita el script del gráfico y díselo a la sesión, sin borrar nada.
- **La última hora cerrada tiene su `.csv`** (`F17G_<AAAA-MM-DD>_<HH>.csv` de la hora anterior del
  servidor) y no ha salido ninguna ventana de Alert.
- **Ninguna línea `sin_reverificar_` ni `NO SE PUDO PISAR`** en los controles del día (punto 7 de «Cada
  vez: el grabador»); si sale alguna, díselo a la sesión con la hora que nombra.
- **Cada control de una ejecución ya terminada acaba en `terminado`**. Si no acaba así, o el terminal
  cortó el script antes de cerrarlo, o el control llegó a su tope de líneas, o ya no se pudo escribir en
  él; las horas que tuviera pendientes de reverificar pueden no estar anotadas: díselo a la sesión.
- **El equipo no se suspende nunca** mientras graba (la suspensión, en «Nunca», como quedó el
  2026-12-07): al despertar, el terminal recibe de golpe los ticks atrasados, y con la 1.0 eso llenó el
  disco el 2026-12-07 (`docs/validation/GRABADOR-SIN-BUCLE.md`).

## Cada vez: la medida

1. **Solo cuando FTMO haya contestado** (arriba), en un día hábil sin cierre anunciado ni víspera de
   uno, **en la ventana del bot**: de 07:00 a 15:00 de España. El script no coloca nada de 22:00 a
   03:00 del servidor.
2. Un gráfico de EURUSD y el botón **Algo Trading** activado. Arrastra **MedirOrdenesFTMO**. Las
   entradas: **`InpEstrato`** `uno` o `bot` (nada más: el lote lo calcula el script) e
   **`InpCiclos`**, cuántos como mucho en esa ejecución. Las dos se alternan en la misma cuenta:
   una ejecución «uno», otra «bot».
3. **Esperar** a la ventana **«MedirOrdenesFTMO: terminado»**. Si salta un tope, lo dice su fila y la
   cuenta queda sin nada del script; si dice «ATENCION: quedan», ciérralo a mano (Ctrl+T) y díselo
   a la sesión. Relanzarlo el mismo día es seguro: los topes se leen de la cuenta.

## Cómo se congela y cómo se lee

MetaTrader deja los ficheros en **MQL5 → Files**: de la medida, `F17M_<estrato>_<AAAAMMDD_HHMMSS>.csv`
por ejecución y `F17M_ticks_<deal>.csv` por llenado; del grabador, `F17G_<AAAA-MM-DD>_<HH>.csv` por
hora y `F17G_control_<AAAAMMDD_HHMMSS>.csv` por arranque. **No los abras con Excel ni los renombres**:
cópialos tal cual a `data/f17-ordenes/<AAAA-MM-DD>/` y `data/f17-grabador/<AAAA-MM-DD>/` (fuera de git).

**Antes de leer nada**, la sesión escribe la fila del día en `HOLDOUT-EXPOSICIONES.md` (por recuento
de días, y si su mes está en `meses_reservados.yaml`) y congela cada carpeta con su manifiesto en
`data/manifests/f17-ordenes/` o `data/manifests/f17-grabador/` (esquemas `schema_f17_ordenes: 1` y
`schema_f17_grabador: 1` de `data/manifests/README.md`; nunca en `f17/`). Después:

    uv run python scripts/leer_ordenes_f17.py medida data/f17-ordenes/<dia 1> data/f17-ordenes/<dia 2> ... --salida <fichero fuera del repo>
    uv run python scripts/leer_ordenes_f17.py grabador data/f17-grabador/<dia 1> ... --salida <fichero fuera del repo>

**El veredicto de D3 se lee con TODAS las carpetas congeladas a la vez**, de todos los días y de
todas las pruebas: los tamaños (100 por clase en «uno», 30 en «bot») solo se alcanzan juntándolos, y
una carpeta sola saldrá «insuficiente». El lector las junta y busca los ticks de cada llenado junto a
su CSV. La medida da por clase y estrato n, mediana, percentil 90, máximo, `sin_tick`, `al_colocar`, fuera
de ventana y `bot_reducido`, y el veredicto de D3; el grabador, el spread de FTMO por hora de la
ventana. Imprimen puntos y recuentos; ningún precio. El lector suma los ticks tarde de las dos
versiones del grabador: uno por línea `tick_tarde` (1.0) y el valor de cada `ticks_tarde_<hora>`
(1.1); las `reverificada_` todavía no las cuenta. Lo que el número no dice: que la prueba
gratuita ejecute como el Challenge y la cuenta real (P4-08).
