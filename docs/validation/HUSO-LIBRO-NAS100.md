# HUSO-LIBRO-NAS100 · El huso de un libro de NAS100, el símbolo del Nasdaq y las comprobaciones con velas

> Informe de la rama `trabajo/huso-libro-nas100`. Primero la página que manda leer el encargo (qué
> queda decidido, los huecos PROVISIONALES, las desviaciones y qué decide quién); después la base, la
> 0.0 y el auditor, la simulación, la matriz de casos, los programas, las mutaciones, el recorrido de
> la rama de entrada, las negativas y las exposiciones; y al final el revisor y `## Estado`.

Rama `trabajo/huso-libro-nas100`, abierta el 2026-12-23 desde `main` en ea495e4d (el commit de estado
sobre el merge 9c261b94 del tag `stable/F40s-enmienda-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-huso-libro-nas100.md`, recibido a las 12:23 de Lima (`date`). Tramo: R4 (R4.11).

```ids-inexistentes
ADR-0104 — el del huso del libro de NAS100, que escribe esta rama; aún no existe
```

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
| 5 | con 2 puntos, el huso equivocado mete del 9 al 23 % de media, y como mucho el 29 % en la peor hora | MATIZ | `T5.md` §2. Es a una hora de distancia y de media en el mes. En julio UTC y Madrid están a dos horas: del 7 al 18 %. Y por días sube: hubo noches de julio con el 61 % |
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

## Exposiciones

La fila del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama. No se abre ni se busca nada del trader en NAS100.

## Estado

EN CURSO.
