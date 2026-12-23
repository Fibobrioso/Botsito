# Mirar el material: fotogramas, transcripciones y el reloj de FX Replay

Lo que hace falta SOLO cuando una tarea abre fotogramas, lee transcripciones o compara el video con
las velas. Mudado TAL CUAL desde `CLAUDE.md` («Que se puede mirar y que no» y «Donde esta el texto
de las transcripciones») el 2026-10-01, en `trabajo/dieta-y-skills`; alli queda la regla corta
y el puntero a este fichero. Las fechas y los «hoy» son los de cuando se escribio cada parrafo.
Lo que se puede mirar y lo que no lo sigue diciendo `CLAUDE.md`: esto es el COMO.

Estan infrautilizados, y eso cuesta turnos del trader: hay **25.372 PNG a 1 fps** de los seis videos y
solo **8 fotogramas distintos, citados por 9 items de 365** el 2026-09-17 (dos de esos ocho los
cito aquella misma rama). Medido de nuevo el 2026-09-25 con el mismo recuento (ids
`fr-…/<ms>` dentro de `knowledge/evidence/`): **13 fotogramas distintos, citados por 12 items de
368**. Sigue siendo muy poco. La auditoria del 2026-09-13, epigrafe *Fotogramas no abiertos*, ya lo decia: los "aqui"
de v4 1:06:12, v1 0:14:54 y el bloque de origen siguen sin abrirse, y entonces `data/fotogramas` ni
siquiera estaba copiado. **Una pregunta de geometria se contesta muchas veces mirando el fotograma, sin
gastarle un turno al trader** (asi se resolvio el breaker de M1: `docs/validation/BREAKER-M1.md`).

> **Por que cambio esta regla, TERCERA vez (2026-09-21).** Hasta hoy el segundo punto prohibia
> "el detalle por operacion de los xlsx del corpus" EN BLOQUE, sin distinguir dias. Los dos
> documentos que mandan ya eran granulares por dia -`ADR-0021` §1 dice "en esos dias" desde el
> 2026-09-12, y `ADR-0025` §4 autoriza los 6 `dev` de mayo-, asi que este fichero volvia a ser MAS
> ESTRICTO QUE EL ADR sin que ningun ADR lo dijera, y tomado al pie de la letra prohibia F14a
> entera: la ingesta del detalle de los dias `dev`, que es el paso que el proceso exige. Corregido
> con ADR-0037, que ademas anade lo que faltaba y no estaba en ninguna parte: la regla para un
> fichero que MEZCLA granularidades, y la regla para leer estructura sin leer valores.
>
> **Por que cambio esta regla (2026-09-20).** Hasta hoy decia que el backtest de septiembre no se
> abria "hasta que sus particiones esten sorteadas y commiteadas". Estaba MAL ESCRITA desde el
> principio: bloqueaba un paso que el propio proceso exige, porque sin saber que dias cubre el
> material no hay universo que sortear. **Es la segunda vez que pasa lo mismo, y eso ya es un
> patron, no una anecdota**: la obligacion 6 de `HOLDOUT-EXPOSICIONES.md` prohibia ejecutar
> `kit check` y `kit build` con `data/` presente y dejaba la sesion 2 bloqueada para siempre
> (reescrita el 2026-09-17, ADR-0033). **En los dos casos este fichero era MAS ESTRICTO QUE
> ADR-0021 sin que ningun ADR lo dijera.** De ahi la regla de la regla: una prohibicion escrita
> aqui que no salga de un ADR se revisa antes de aplicarla, porque puede estar prohibiendo un paso
> necesario; y si se aparta de ADR-0021, o se corrige aqui o se cambia el ADR, pero no se deja el
> desacuerdo por escrito.

**COMO SE ABRE UN FOTOGRAMA: POR INSTANTE LOCALIZADO, NUNCA POR MUESTREO** (ADR-0038). Un
fotograma se abre solo en un instante que se haya localizado ANTES -por la transcripcion, por un
item de evidencia que ya lo cite, o por una marca de tiempo ya registrada-, y el vecindario
inmediato de un instante ya citado cuenta como localizado. **LA VIA DE LOCALIZACION ES LA
TRANSCRIPCION**, que ademas es mucho mas barata que barrer imagenes.

Es PROCEDIMIENTO y no una prohibicion nueva de contenido: lo que se puede mirar no cambia. El
motivo es que **no se puede saber que hay en un PNG antes de abrirlo**, asi que muestrear a
ciegas es incompatible con que una clase entera de imagenes -las capturas de Analytics- este
prohibida. Si un fotograma abierto asi resulta traer un AGREGADO, se declara el MISMO DIA con sus
cifras listadas y ninguna se usa (ADR-0021 §2, ADR-0038 §2). Medido el 2026-09-22: muestreando v4
se abrio la pestana Analytics de agosto; el mismo muestreo sobre v1 o v2 habria caido sobre mayo
o julio, que SI tienen dias reservados.

> **CORRECCIÓN (2026-10-12, rama `trabajo/entrada-julio`).** **Julio NO tiene días reservados**:
> `casos_reservados` y `casos_ocultos` dan 0 para 2026-07 (medido el 2026-10-12,
> `docs/validation/ENTRADA-JULIO.md` §0.a), y desde esa rama es material de DESARROLLO
> (decisión del consultor del 2026-10-12). Mayo sí los tiene. El procedimiento de arriba no cambia:
> un fotograma se abre por un instante localizado, y una captura de Analytics de cualquier mes,
> también de julio, no se abre.

> **CORRECCIÓN (2026-10-06, rama `trabajo/activacion-a42`, ADR-0069).** **El reloj de los graficos de FX Replay NO es UTC+2 fijo: es Europe/Madrid, con su
> cambio de hora** (UTC+1 en invierno, UTC+2 en verano). Lo de abajo leyo el reloj del pie, que
> va con el replay y ensena el desfase de hoy; el EJE de enero casa con Dukascopy con UTC+1
> (`docs/validation/RELOJ-INVIERNO.md` §5) y las capturas de sus graficos H4 de 2024 ponen el
> ancla de 17:00 America/New_York a las 22:00 y a las 23:00 segun la semana
> (`docs/validation/ACTIVACION-A42.md` §4). **La regla sigue valiendo, y mas**: antes de comparar
> dos fuentes se fija el huso de las dos, medido; y para una captura de invierno, el desfase es 1.

**EL RELOJ DE LOS GRAFICOS DE FX REPLAY ES UTC+2 FIJO.** Medido en el propio grafico de v4 sobre
un fotograma de ENERO -asi que NO es Europe/Madrid, que en enero es UTC+1-; confirmado porque con
ese desfase las velas de abril casan a 1 y 2 puntos con las de Dukascopy. Es una propiedad del
INSTRUMENTO y la necesita toda comparacion futura entre video y velas.

**Y LA REGLA QUE SALE DE AHI: antes de comparar dos fuentes se FIJA EL HUSO DE LAS DOS, medido y no
supuesto**, igual que las cabeceras se escriben antes de abrir el libro. El pre-registro impide
elegir el criterio despues de ver los datos; NO impide equivocarse al instrumentar, y la rama
`trabajo/abril-y-la-caja` lo demuestra: con los criterios congelados y respetados, suponer que el
eje del grafico era UTC dio una conclusion falsa -"las series no cuadran"- que estuvo a punto de
cerrar la rama. Lo que lo destapo fue mirar un fotograma de OTRO video por un motivo distinto.

## Donde esta el texto de las transcripciones

Es lo que mas tiempo hace perder. `knowledge/corpus/transcripciones/` solo tiene los MANIFIESTOS YAML
(`tr-<video>-<modelo>-<hash>.yaml`), no el texto.

- **El texto bueno:** `data/transcripciones/<video>/<modelo>/` -por ejemplo
  `data/transcripciones/v1/large-v3-int8-float16/`- con `cruda.jsonl`, `cruda.txt`, `corregida.jsonl`,
  `correcciones.jsonl`, `fragmentos/` y `parciales/`. La CRUDA es de la que se copia una cita literal.
- **Version legible para buscar:** `corpus/Estrategia del trader/_procesado/transcripciones/*.txt`
  (7 ficheros). Es el ASR pequeno heredado, con deriva de hasta un minuto (ADR-0007): sirve para
  LOCALIZAR, no para citar literal.
- **Los segmentos CRUDOS estan copiados dentro de `knowledge/_proposals/*.yaml`**, en
  `contexto.segmentos` (con `n`, `t0_ms`, `t1_ms`, `texto`, `senales`): suele ser la via mas rapida
  para ver el tramo que rodea a una evidencia. **Salvo las que copian segmentos que hoy se
  ocultan**: esas no se leen (lista calculada en `.claude/hooks/ficheros_con_ocultos.txt`, junto a
  las salidas de medicion con lineas ocultas; la guardia las bloquea).

> **Desde `stable/F36l-cuarentena-por-defecto` (2026-10-01), la via para LEER el texto es la CLI,
> que lo ensena FILTRADO.** `kb find`, `kb at`, `corpus transcript show`, `corpus frames show` y
> `evidence propose` ocultan por defecto las sesiones en cuarentena (v7 en adelante), los tramos no
> citables y el material reservado o sin sortear, y dicen cuantos segmentos ocultaron y por que
> (`docs/validation/CUARENTENA-POR-DEFECTO.md`). La opcion que lo ensena todo es solo de Aleks, en
> su terminal: la guardia la bloquea. Los ficheros de `data/transcripciones/` NO pasan por ese
> filtro: las crudas de v7 en adelante las bloquea la guardia, y la de v6 se lee por trozos que no
> toquen sus tramos (`CLAUDE.md`, «Las guardias de Claude Code»).

## Tres hechos del material que vivían en PROJECT_STATE

Mudados tal cual de «Technical Debt» de `PROJECT_STATE.md` el 2026-10-21, en
`trabajo/previa-sesion-5` (PREVIA-SESION-5.md §6): no eran deuda abierta, sino reglas o hechos de
cómo se mira el material. El de `idealTP`, con su texto entero del Archivo 1 de
`docs/state/HISTORIA.md` (`:564`), que `PROJECT_STATE.md` recortaba a su arranque. Su texto y su
condición, también en `docs/state/HISTORIA.md`.

- `idealTP`: UNA COLUMNA DEL MATERIAL QUE NO SABEMOS QUE ES Y NO USAMOS (2026-09-21, rama F14a, ADR-0037 §7). Esta en 47 de 47 filas de agosto, su RR implicito no tiene estructura (0,2 · 0,1 · -0,2 · 2,1 · 1,1 · 56,6) y en 4 de 47 cae DEL LADO DE LA PERDIDA -entre la entrada y el stop, las cuatro `sell` perdedoras-. NO se guarda en el caso y NO se le gasta al trader una pregunta por ella: no la miramos. Si algun dia hiciera falta, se pregunta con lo medido delante.
- Transcripciones heredadas (Whisper tiny, `_procesado/`): se conservan como historia y NO se citan; F07 cita solo sobre la transcripcion `tr-*` activa (decision 4 del informe F04, confirmada por el usuario el 2026-09-05).
- `data/fotogramas/` (8,9 GiB los 4 videos de F05 mas 0,15 GiB de v5) no se copia a Drive: se regenera en ~10 min desde los videos; si otra build de ffmpeg decodifica distinto, `extract` lo delata y la salida es otro manifiesto con `--reemplaza-a`.

## El material recibido: el mes entra en meses_reservados.yaml el mismo día

Regla del consultor del 2026-10-28 (respuesta a la PARADA de la fase 0 de
`trabajo/cuarentena-por-condicion-2`, punto 2; `docs/validation/CUARENTENA-POR-CONDICION-2.md`):

Todo mes del que se reciba material del trader y que no sea ya de construcción por su ADR (hoy
enero, abril, julio y agosto de 2026, y los meses de 2024 del backtest con costes de ADR-0100 y los de su backtest en NAS100 (ADR-0102)) entra en meses_reservados.yaml el mismo día que se recibe, antes de
que el consultor decida si es construcción o reservado. Hoy un mes no puede salir de este fichero
(holdout.py lo niega sin excepción), y ADR-0078 y ADR-0079 exigen que un mes de construcción no
esté en él: la rama que decida llevar a construcción un mes de aquí construye antes la salida, con
su ADR.

Por qué: la cuarentena del texto solo deja ver un mes DEMOSTRADO libre (`meses_libres`,
`src/botsito/cases/holdout.py`), y un mes recibido y fuera del repo pasaba por libre, porque no
tiene casos en ningún reparto (condición (a)) ni entrada en `knowledge/cases/meses_reservados.yaml`
(condición (b)). Diciembre de 2025 fue el caso: recibido el 2026-10-09 (la entrada I de la Next
Action de `PROJECT_STATE.md`; SESION-05-EXTRACCION.md §3.5), y el hueco, medido en
SESION-05-EXTRACCION.md §11, a4. La regla nombra la condición -material recibido y sin ADR de construcción- en vez de añadir
un mes a mano cada vez que alguien se da cuenta. Los meses de construcción, por sus ADR: abril y
agosto (ADR-0043), julio (ADR-0078) y enero (ADR-0079); para la premisa, los meses de 2024 del
backtest con costes (ADR-0100) y los de su backtest en NAS100 (ADR-0102).

Los libros y los vídeos del backtest en NAS100 (`trabajo/guardia-bloquea`, 2026-12-22): sus carpetas
llevan NAS100 en el nombre (`Backtest NAS100 julio 2024`), también mientras esperan fuera del repo, y
la guardia los abre mes a mes con `MESES_LEGIBLES_NAS100`. Nunca van dentro de `Backtest enero 2024`,
que es la de EURUSD y se lee.
El rescate, si la guardia lo bloquea todo: Aleks quita la línea `"onFailure": "block"` de
`.claude/settings.json` a mano, fuera de la sesión, y la repone al arreglarla.
Lo que Aleks escribe con `@` delante de una ruta no pasa por este hook: con un libro no se hace.
