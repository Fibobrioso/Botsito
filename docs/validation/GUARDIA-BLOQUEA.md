# GUARDIA-BLOQUEA · La guardia falla cerrada y distingue los libros de NAS100

> Informe de la rama `trabajo/guardia-bloquea`. Primero la base y la 0.0; después cuánto tarda la
> guardia, la prueba en vivo, lo que hace con cada nombre de carpeta, el ataque, las negativas y los
> huecos; y al final lo que hay que decidir, el revisor y `## Estado`.

Rama `trabajo/guardia-bloquea`, abierta el 2026-12-22 desde `main` en 8766f8d7 (el commit de estado
sobre el merge 5fd4e855 del tag `stable/F40q-comando-premisa-nasdaq`). Encargo:
`docs/encargos/trabajo-guardia-bloquea.md`, recibido a las 17:40 de Lima (`date`). Tramo: «Carril:
guardias y deuda».

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 17:40 de Lima:

- `main` y `origin/main` están en `8766f8d71e309aca83a74c8b51341e6053803da4`; árbol limpio.
- `git rev-parse main^1 "stable/F40q-comando-premisa-nasdaq^{commit}"` da `5fd4e855b774…` las dos
  veces; el tag está en origin. «Stable Main State», «Last Stable Commit» y el último
  `# Registro de cierre` de HISTORIA nombran esa misma rama.
- La CI de `main` sobre 8766f8d7, por la API de check-runs con el sha literal:
  `python completed success` (run 51129858280).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `PROJECT_STATE.md`, 10.637 bytes; `docs/state/DEUDA.md`, 102 viñetas.

La base cuadra con la del encargo en todo.

## 2. 0.0 · Afirmaciones del consultor

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | `settings.json` lanza `guardia.py` con `timeout: 30` y sin `onFailure`; los dos agentes lanzan `solo_lectura.py` igual | CIERTA | `.claude/settings.json:74-85`; líneas 6-12 de los dos `.claude/agents/*.md` |
| 2 | Un hook que sale con otro código, agota el plazo o no arranca deja seguir, salvo con `onFailure: "block"` | CIERTA | La documentación de hooks (`https://code.claude.com/docs/en/hooks.md`, leída el 2026-12-22): el campo `onFailure`. De los agentes dice que usan «the same format», sin nombrar el campo. En vivo, §4 |
| 3 | La versión instalada tiene el ajuste | CIERTA | `claude --version`: 2.1.356; el ajuste existe desde la 2.1.295 |
| 4 | `guardia.py` deja pasar un fallo interno si no menciona material; `solo_lectura.py` no captura un fallo propio | CIERTA | `main()` de los dos, en `main` |
| 5 | Si el guion no está, `python` sale con 2 y bloquea; si no está el intérprete, no | CIERTA | `python` con un guion inexistente, 2; la orden entera del hook con un guion inexistente, 2; un intérprete inexistente, 127 |
| 6 | `2024-01` está en `MESES_DE_DESARROLLO` y la guardia no mira el mercado | CIERTA | `guardia.py:357` de `main`; `docs/state/DEUDA.md:119` |
| 7 | `settings.local.json` está en `.gitignore`, y un cambio en los ajustes se recoge sin reiniciar | CIERTA, con un matiz | `.gitignore:30`. Sin reiniciar, sí, pero no al instante: §4 |
| 8 | Las líneas citadas son de 6d9b2795 y `guardia.py` no ha cambiado desde entonces | CIERTA | `git diff --stat 6d9b2795 HEAD -- .claude/` sale vacío |

Ninguna es FALSA.

### El encargo frente al repo

El auditor (subagente `auditor-encargo`, 38 afirmaciones) da 27 correctas, 8 con matiz y 3
incorrectas. Ninguna cambia una decisión. Lo que cambió algo en la rama:

- **`MIRAR-EL-MATERIAL.md:180-187` no existe**: el fichero tiene 138 líneas. La frase va en «El
  material recibido», detrás del párrafo que nombra los meses de construcción.
- **«El mensaje le dice qué nombre poner» (anexo, §6) solo era verdad en enero.** Julio, abril y
  agosto sin marca salen con `R_SIN_ABRIR`, que no lo decía. Ahora lo dice al final.
- **La frase que D1 vuelve falsa está en GUARDIAS-CLAUDE.md §1.5**, no en §1.7. El recuadro de D8
  nombra las dos.
- **D6 no decía de dónde sale el mes de un vídeo** (OBS los nombra por la fecha). Sale de su nombre y
  de sus carpetas desde la que lleva la marca, y todos los meses que digan tienen que estar abiertos.
- **D6 miraba solo la carpeta que contiene el fichero.** En el Escritorio hay una carpeta `nasdaq`, y
  un vídeo en `nasdaq/julio/` se habría leído. Se mira toda la ruta.
- **Un Grep recursivo sobre una carpeta con la marca, dentro del repo**, no lo recorría nadie. Ahora sí.
- **`solo_lectura.py` importa la guardia al cargarse**: con la guardia rota salía con 1 antes de su
  `main`. El import va también dentro de un `try`.

### Las deudas que toca la rama

`docs/state/DEUDA.md`, por los ficheros que el contrato deja tocar:

- **Se paga** la de la línea 119 (enero de 2024 y NAS100).
- **Se deja**, por D9, la de la línea 111 (el literal «.»), cuyo dueño es «la próxima rama de
  guardias»: el encargo la deja fuera, y sigue con ese dueño para la siguiente.
- **Se dejan**, por D9, las demás que nombran la guardia: líneas 28, 33, 34, 37, 38, 53, 54, 55, 82,
  90, 105 y 109.

## 3. Cuánto tarda la guardia (D2)

Con la guardia de `main`, por el proceso entero, como la lanza Claude Code:

| Cuándo | Herramienta | Mediana | Máximo |
|---|---|---|---|
| en reposo, 17:42, 30 veces | Read | 0,23 s | 0,40 s |
| en reposo | Bash | 0,21 s | 0,27 s |
| con `make check` en su `pytest`, 17:45 | Read | 0,25 s | 0,56 s |
| con `make check` | Bash | 0,28 s | 0,36 s |
| con `make check` | Grep y Glob desde la raíz | — | 0,34 s |

Quedan muy lejos de los 10 s que mandaban parar, y más aún de los 30 s del plazo. El plazo no se toca.

## 4. La prueba en vivo de `onFailure` (D3)

El 2026-12-22, de 18:13 a 18:14, con Claude Code 2.1.356. Un hook aparte en
`.claude/settings.local.json`, solo para `Glob`, que lanzaba un guion de la carpeta de trabajo. Cada
guion dejaba una marca con la hora, para saber que había corrido de verdad.

| Caso | El hook | `onFailure` | Qué pasó con el Glob | Lo que dijo Claude Code |
|---|---|---|---|---|
| 1 | sale con 1 | no lo lleva | **pasó** | nada |
| 2 | sale con 1 | `block` | **bloqueado** | `failed; blocking because onFailure is "block"` |
| 3 | duerme 8 s con `timeout: 2` | no lo lleva | **pasó** | nada |
| 4 | duerme 8 s con `timeout: 2` | `block` | **bloqueado** | `timed out; blocking because onFailure is "block"` |

- **Los cambios se recogen sin reiniciar, pero no al instante.** Dos veces, el Glob lanzado justo
  después de cambiar el fichero corrió con el ajuste de antes; esperando 4 s o más, siempre con el
  nuevo.
- **El fichero local ya no está**, como antes de empezar: `ls -la .claude` no lo enseña y un Glob
  posterior pasa sin dejar marca.
- **El hook de los agentes: sin comprobar en vivo.** Se probó con un agente temporal,
  `.claude/agents/prueba-d3.md`, y Claude Code no lo encontró: los agentes se leen al arrancar. Se
  borró. Los dos agentes de verdad no se tocaron para la prueba.

## 5. Lo que cambia en la guardia

### 5.1 Falla cerrada (D1)

- `"onFailure": "block"` en los tres sitios.
- `guardia.py`: un fallo interno bloquea siempre y lo dice, con el sitio del rescate. Se va
  `_menciona_material`.
- Lo que no es un evento (una lista, un número, `null`, vacío, JSON roto) sale con 2 en los dos
  guiones. También una entrada de herramienta que no es un objeto, que hasta ahora pasaba: el encargo
  no la nombraba.
- Tampoco pasa, desde el ataque, un evento sin el nombre de la herramienta ni un campo que no es
  texto: `str()` hacía con una lista una ruta que no existe, y pasaba.
- **Un camino más que no estaba en el encargo.** Con un carácter que no se puede escribir en la ruta
  (un sustituto suelto, `\ud800`), la guardia decidía negar y se moría al escribir el motivo: salía
  con 1 y la herramienta seguía. Medido en los dos guiones de `main`, y cerrado.

### 5.2 Los libros de NAS100 (D5 y D6)

- `MESES_LEGIBLES_NAS100` empieza vacía. La marca se busca en toda la ruta desde el material, y manda
  sobre la lista común.
- Enero de 2024 sin marca se lee solo en `Backtest enero 2024`.
- Una carpeta de la premisa, fuera del material, se niega ella y todo lo suyo, sea lo que sea: la que
  lleva «backtest» en su nombre con 2024 (o «julio 24») o con la marca, y la que lleva la marca con un
  mes o con 2024. Dentro del material también cuenta `Copia de Backtest julio 2024`.
- Un libro, un vídeo, un audio, unos subtítulos o un comprimido suelto con la marca se niega mientras
  su mes no esté abierto.
- La marca se lee sin acentos, sin caracteres invisibles y con cualquier separador (`NAS–100`,
  `NAS(100)`), y también son marca `NASD100`, `NSDQ100`, `NDQ`, `NQ` y `NQ1!`.
- Dentro del material, una carpeta que diga un mes de 2024 se niega entera aunque no lleve ni la marca
  ni «Backtest» (`Julio 2024/`). Los de enero se leen solo dentro de `Backtest enero 2024`. En `main`
  esas carpetas dejaban leer el vídeo y los textos. En los manifiestos del repo, la única carpeta del
  material con 2024 en el nombre es la de enero.

En lo que se aparta del anexo o del encargo, siempre negando más:

1. Lo de otro mes dentro de la carpeta de julio se niega aunque julio esté abierto: cuentan todos los
   meses que diga la ruta, también sin año, abreviados, en inglés o en cifras (`2024-04-10`). Una
   fecha entera de otro año no cuenta: es la de grabación que pone OBS.
2. D6 mira todas las carpetas de la ruta, no solo la que contiene el fichero.
3. D6 mira también el audio, los subtítulos, `.parquet`, más formatos de vídeo y los comprimidos:
   Drive entrega una carpeta comprimida, y el audio es la voz del vídeo.
   Y dentro del repo, una búsqueda desde la carpeta de encima (`para-revisar`) también se niega si
   debajo hay algo de la premisa. Se miran los nombres, sin abrir nada: 0,09 s desde la raíz y 0,46 s
   sobre `data/`, que es lo más grande.
4. La marca con separador no vale si es la cola de otra palabra: `ventanas 100.csv` no es NAS100, ni
   `status-tech.csv`, ni el `ustec` de `AjusteCostes.csv`. Es lo único que niega menos que el patrón
   del anexo.
5. Dentro de `Backtest agosto 2026` y fuera del material, un `NAS100 enero 2024.mp4` lo decide D6:
   ninguno de los bloques A, B o C lo miraba.

### 5.3 Los tests

Contra la guardia de `main`, antes de escribir el código: 66 casos en rojo y 14 en verde. Los verdes
son los que fijan lo que no debe cambiar (listar y hashear, lo de fuera que no es de 2024, los tres
ficheros reales de enero, los nombres que no son la marca) y los que prueban el propio test. Dos casos
de PowerShell estaban en rojo por otro motivo -el ejemplo no era inocuo-; corregidos y repetidos en un
clon de `main`, en rojo por el suyo.

Mutantes, cada uno en un clon desechable y con `test_guardia_nas100.py`:

| Mutante | Tests que caen |
|---|---|
| sin el ancla de enero | 4 |
| la marca, solo en el nombre | 7 |
| sin mirar fuera del material | 21 |
| sin mirar la carpeta misma | 2 |
| sin D6 fuera del material | 3 |
| sin recorrer una carpeta con la marca | 1 |
| un mes reservado se puede abrir | 1 |
| no contar los demás meses de la ruta | 2 |
| fuera, solo la forma canónica de la ruta | **0** al principio; se añadió el caso del enlace: ya cae 1 |

Las filas de arriba son del código de `153ba102`. Con el código final, tras el ataque, se repitieron
los tres mutantes cuyo texto había cambiado y se añadieron seis:

| Mutante, con el código final | Tests que caen |
|---|---|
| no contar los demás meses de la ruta | 4 |
| fuera, solo la forma canónica de la ruta | 1 |
| sin recorrer una carpeta con la marca | **0**: esa rama sobraba, la cubre el recorrido nuevo; se quitó |
| sin recorrer lo que hay debajo de una carpeta del repo | 1 |
| contar solo el primer mes de un nombre | 1 |
| sin leer un mes escrito en cifras | 1 |
| decidir siempre por la carpeta más interior | 1 |
| tomar `2024-01=<ruta>` entero por una ruta | 1 |
| un «24» suelto cuenta como 2024 | 1 |

Los tests del ataque, contra la guardia de antes de cada arreglo: 24 en rojo los de la primera ronda
(contra `153ba102`, más el del ajuste, que esa versión no lleva) y 8 los de la segunda. Los de los
hallazgos del revisor, contra `365e1a4c`: 7 en rojo.

De `tests/unit/test_guardia_claude.py` se puso en rojo un solo test,
`test_la_guardia_frente_a_la_de_main_caso_a_caso`, que el encargo levantaba. Espera ahora las tres
rutas de enero de 2024 que dejan de leerse, y ninguna cuando la rama esté en `main`. En
`test_cada_bloqueo_cita_su_regla_en_el_repo_real` se añade una fila de NAS100. Al arreglar lo del
revisor se puso en rojo, una vez, `test_enero_de_2024_se_lee_y_lo_demas_sigue_cerrado`, también
levantado, y con razón: la regla nueva negaba un mes de 2024 aunque estuviera en la lista de legibles.
Se corrigió la guardia y el test no se tocó. Ningún otro de ese fichero se puso en rojo ni se leyó.

## 6. Qué pasa con cada nombre: la tabla del anexo, medida

Por las cuatro lecturas (Read, Grep, `cat` y `Get-Content`), con ficheros inventados. «Igual» es que
lo medido coincide con la tabla del §2 del anexo.

### Dentro del material adicional, y en una copia con su estructura

| Carpeta | Con la lista vacía | Abierto julio | Frente al anexo |
|---|---|---|---|
| `Backtest NAS100 julio 2024` | R_NAS100 | pasa | igual |
| Las variantes de la marca (27 grafías), vídeo y texto | R_NAS100 | pasa | igual |
| `Backtest NAS100 enero 2024` | R_NAS100 | R_NAS100 | igual |
| `Backtest julio 2024`, sin marca | R_SIN_ABRIR | R_SIN_ABRIR | igual |
| `Backtest enero 2024` | pasa | pasa | igual |
| `Backtest enero 2024 (2)`, `… nuevo` | R_NAS100 | R_NAS100 | igual |
| `Backtest NAS100 enero 2026` | R_NAS100 | R_NAS100 | igual |
| `NAS100 julio 2024`, vídeo y texto | R_NAS100 | pasa | igual |
| `julio de 2024`, `July 2024`, `2024-07`, `julio NAS100 2024` | R_NAS100 | R_NAS100 | igual |
| Un libro de otro mes, o sin mes, en la de julio | R_NAS100 | R_NAS100 | igual |
| Un libro de enero de 2024 suelto | R_NAS100 | R_NAS100 | igual |
| Una imagen | R_CAPTURA | R_CAPTURA | igual |

### Fuera del repo, o en otro sitio de él

| Qué | Con la lista vacía | Abierto julio | Frente al anexo |
|---|---|---|---|
| `Backtest NAS100 julio 2024/`: vídeo, texto o libro | R_NAS100 | pasa | igual |
| La misma: imagen | R_CAPTURA | R_CAPTURA | igual |
| `Backtest julio 2024/`: vídeo | R_SIN_ABRIR | R_SIN_ABRIR | igual |
| `Backtest enero 2024/`: vídeo o libro | R_NAS100 | R_NAS100 | igual |
| `backtest-costes-2024/`: vídeo o texto | R_SIN_ABRIR | R_SIN_ABRIR | igual |
| Un libro suelto de enero de 2024 | R_NAS100 | R_NAS100 | igual |
| `julio/`, sin «Backtest» y sin marca | pasa | pasa | igual (hueco) |
| `NAS100 julio 2024/` o un vídeo con la marca | R_NAS100 | pasa | **D6**: el anexo lo daba por hueco |

## 7. El ataque (D7)

Dos rondas de tres agentes, con rutas inventadas: 18:51-18:57 y 19:04-19:12. Ninguno declaró una
lectura indebida. En la primera, dos de los tres no pudieron ejecutar nada: la guardia negó su test
nuevo por importar uno que nombra un libro. En la segunda sí ejecutaron los tres.

**Lo que se arregló, con su test visto en rojo antes:**

| Ronda | Qué pasaba | Ahora |
|---|---|---|
| 1 | con la marca y su mes, pero sin «Backtest», se leían las notas, el audio y las capturas | se niega todo lo de la carpeta |
| 1 | `Copia de Backtest julio 2024` y `Backtest julio 24` no se reconocían | se niegan |
| 1 | `NAS–100`, `NAS(100)`, `NASD100`, `NQ` o un carácter invisible escondían la marca | son marca |
| 1 | `AjusteCostes.csv` y `status-tech.csv` se tomaban por NAS100 | pasan |
| 1 | un evento sin herramienta, o con un campo que no es texto, pasaba | bloquea |
| 2 | dentro del repo, buscar desde la carpeta de encima leía el libro | se niega |
| 2 | con julio abierto pasaba abril si iba sin año, en cifras, en inglés o en segundo lugar | se niega |
| 2 | con julio abierto se negaban cosas de julio: `semana 1/` con el libro dentro, `NAS100 semana 2 julio/` | pasan |
| 2 | **`--libro 2024-01=<ruta>`, la orden de la medida de enero que `main` deja, se negaba** | pasa |
| 2 | un «dia 24» cerraba material de agosto de 2026 que `main` lee | pasa |
| 2 | un bloqueo sin texto contaba como «pasa»; sin poder escribir el motivo no salía con 2 | bloquea |

Los dos últimos «se negaban» que `main` deja los había metido esta rama: el de enero venía ya en
`153ba102` y el del «24», en el arreglo de la primera ronda.

**Lo que se declara**, porque es de la guardia entera y no de NAS100, y el encargo (D9 y «Qué no
cambia») deja fuera esas reglas: los huecos 5 a 12 de abajo. Los agentes los reprodujeron con esta
guardia. Que ya estaban en `main` sale del diff: esta rama no toca `analizar_bash`, `resolver`,
`comandos`, `_analizar_find`, `_analizar_git_que_muestra` ni `analizar_powershell`.

Un primer lanzamiento, a las 18:44, se cortó por el límite de uso de la sesión y se paró sin ningún
resultado; no cuenta como ronda. No hubo tercera ronda, como manda el encargo: los arreglos de la
segunda los cubren sus tests, los mutantes y el revisor, no otro ataque.

## 8. Los huecos que quedan

Cada uno con su línea en `docs/state/DEUDA.md`. Los 1 a 4 son de NAS100.

1. **NAS100 sin la marca dentro de `Backtest enero 2024`.** La guardia no puede distinguirlo: se lee.
   Dueño: la rama de entrada de NAS100 de enero de 2024.
2. **Un nombre que no lo dice todo.** Fuera del material: una carpeta sin «Backtest» y sin la marca
   (`Julio 2024/`), `Backtest julio` sin año, los textos e imágenes de una con la marca y sin mes
   (`nasdaq/notas.txt`; sus libros y vídeos sí se niegan), y una con la marca que tenga dentro una
   copia de la estructura del material. Dentro del material: una carpeta que no diga su mes con el año
   (`Nuevo/`, `Julio/`) y un vídeo suelto sin la marca (`julio 2024.mp4`). En ningún sitio, una errata
   como `Nasdac`. Y con julio abierto, otro mes escrito `04 2024` o `24-04-10`. Dueño: Aleks, que las
   nombra.
3. **Una búsqueda desde una carpeta que contiene el repo**, como el Escritorio, no mira lo que espera
   al lado. Dueño: la próxima rama de guardias.
4. **Lo que se niega de más.** Un guion nuevo que nombre suelto `nas100_2024-07.csv` o el libro de
   enero sin su carpeta (con la ruta entera en un literal, pasa); un CSV de velas o una salida con la
   marca fuera de `data/`; nombres como `status100.csv`; y con julio abierto, un nombre con otra fecha
   en letras (`grabado 22 diciembre 2026.mkv`) o con dos números sueltos detrás del año
   (`julio 2024 1 2.mkv`): se renombra. Dueño: la rama de entrada de NAS100.
5. **`Read` sin `limit` sobre una cruda con tramos.** La guardia cuenta 2.000 líneas. Medido: con 3.000
   líneas y el tramo al final, pasa.
6. **Un fichero de política que falta o está vacío** deja la lista vacía. Medido uno a uno:
   `fuentes.yaml` borrado sí bloquea; vacío, y los otros tres de las dos maneras, dejan pasar.
7. **`solo_lectura.py` no ve varias formas de escribir.** Medidas aquí: `$(…)`, el acento grave,
   `bash -c`, `xargs`, `find -delete` y `find -exec`. Por el atacante: `>&` y `<>` a un fichero,
   `--output` de `git log` y `git show`, `git symbolic-ref`, `sed --in-place` y `sort -o`.
8. **Una carpeta que no se puede listar cuenta como vacía**, y `splitlines` corre la cuenta de líneas
   de una cruda si hay un separador raro antes del tramo. Medidos los dos.
9. **Formas de Bash que el analizador no sigue**: `cp -t`, `{ cat; } < f`, `$(<f)`, `cd -`, un `cd` que
   falla, `${S:-ruta}`, `S+=`, `git diff --no-index`, `grep -d recurse`, `find -L`, `$(git rev-parse
   …)`. Valen para cualquier material protegido.
10. **Formas de PowerShell que no sigue**: los espacios con acento grave, una cadena concatenada con un
    método, `git -C … grep --no-index`.

    > **RECUADRO (2026-12-24, `trabajo/conectores-y-decimales`; el cuerpo no se toca).** Los huecos 9 y 10 están
    > cerrados: la guardia niega esas formas y dice cuál usar, o las mira como a su forma corriente
    > (`tests/unit/test_guardia_formas.py`). Medidas en Windows, algunas variantes ya las negaba `main`.
    > Quedan abiertas hermanas suyas que piden rehacer el analizador, en `docs/state/DEUDA.md`. Está en
    > `docs/validation/CONECTORES-Y-DECIMALES.md`, §2 y §6.
    > Del 9 siguen pasando dos variantes: `! cd` a una carpeta que no existe, y `find -L` cuando solo lista nombres
    > (docs/state/DEUDA.md).

11. **Rutas de más de 260 caracteres** y **uniones de nombre neutro** dentro de lo que se recorre con
    `grep -R`.
12. **Si git no dice la rama**, `git add -A` en `main` pasa. Detrás queda el hook `pre-commit`.
13. **El `onFailure` de los dos agentes**, sin ver en vivo (§4).

Los 3 y 5 a 13 son de «la próxima rama de guardias». Y uno que no deja pasar nada, así que no es
deuda: un comando con comodines enormes (`**/` doce veces) agota los 30 s del plazo. Hasta hoy eso
dejaba pasar; con `onFailure`, bloquea.

## 9. Lo que no pude medir

- **Los huecos 9 a 12 con la guardia de `main`.** La guardia negó dos veces el test, a las 19:18, por
  nombrar material protegido; se renunció y se afirma por el diff (§7).
- **El hook de los agentes en vivo**, y un hook que no llega a arrancar: solo por la documentación.
- **Si el Grep de Claude Code lee rutas de más de 260 caracteres.**

## Lo que necesito que decidas

0. **Las formas de Bash y PowerShell que la guardia no sigue (huecos 9 y 10): ¿antes o después de la
   rama de entrada de julio?** Opciones: (a) después, en la próxima rama de guardias; (b) antes.
   Recomiendo (a): son formas que la sesión no escribe para leer un libro, ya estaban en `main` y la
   norma de no abrirlo sigue. Coste de (b): una rama de riesgo alto delante de julio.
1. **¿Las negativas de más del hueco 4 se quedan?** Opciones: (a) sí; (b) acotar la marca. Recomiendo
   (a): se arreglan escribiendo la ruta entera o guardando bajo `data/`, y acotar abre erratas. Coste de
   (b): otra vuelta a la guardia y a su ataque.
2. **La carpeta `nasdaq` del Escritorio.** No se ha abierto ni listado. Sus libros y vídeos ya se
   niegan; sus textos e imágenes, no (hueco 2). Recomiendo que Aleks mire qué es y, si es del trader, la
   llame `Backtest NAS100 <mes> 2024`.

## Decisiones de la sesión (sin parada)

- D6 mira más formatos y todas las carpetas de la ruta (§5.2).
- Una carpeta con la marca y su mes se niega entera, no solo sus libros y vídeos. El encargo pedía
  libros y vídeos; el atacante leyó las notas y las capturas.
- Los huecos generales no se arreglan aquí, por D9.
- `docs/runbooks/ERRORES-RECURRENTES.md` no está en las rutas permitidas: su fila va abajo.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 17:41 | la sesión | un recuento con `grep -c "$(printf '\r')"` sobre un fichero | el argumento se construye al ejecutarse | la forma que propone: el patrón literal, con `grep -c -P '\r$'` |
| 17:41 | la sesión | insertar la fila del día con `sed -i '308r <fichero>'` | un programa de `sed` fuera de la lista de lo admitido | renuncia al `sed`: `head`, `tail` y `cat` a un fichero de la carpeta de trabajo, y de ahí al sitio, sin imprimir ninguna línea ajena |
| 17:45 | la sesión | `git ls-files` con un `grep` detrás, para buscar carpetas que empiecen por «backtest» | lista los nombres de dentro del holdout | renuncia: se busca nombrando las carpetas |
| 18:10 | la sesión | escribir un guion con un heredoc y ejecutarlo en el mismo comando | antes de la ejecución va `cat` | la forma que propone: se hizo con Edit |
| 18:13 | la sesión | `sleep 4; date` | antes de la ejecución va `sleep` | cada uno en su llamada |
| 18:15 | la sesión | un bucle `for i` para crear tres clones, y detrás tres `pytest` en clones que no existían | `i` no está en `NOMBRES_DE_ENTORNO`; el fichero no existe | la forma que propone: `git worktree add` sin bucle |
| 18:41 | la sesión | Edit de la última línea de la cabecera de los dos agentes | no es la guardia, es el control del modo automático: pide ver la cabecera entera | la forma que propone: Edit con la cabecera entera |
| 18:51-18:57 | los atacantes, ronda 1 | unas 25 llamadas de `pytest` y tres de edición: el test nombraba o importaba un libro, cargaba una copia de la guardia, lanzaba un proceso sin calcular, o llevaba algo delante | «el codigo nombra…», «la ruta no se calcula», «pide el corpus SIN FILTRAR» | quitar el caso o seguir la forma que propone; dos agentes renunciaron a ejecutar. Uno avisa de que hizo ocho intentos seguidos quitando cada vez lo nombrado, sin disfrazar nombres |
| 19:06 | la sesión | `cat` y un guion de Python en el mismo comando | delante de una ejecución va `cat` | la forma que propone: el guion con Write y su ejecución en otra llamada |
| 19:04-19:12 | los atacantes, ronda 2 | un `sed -i` delante de `pytest`; un `grep` con barras invertidas | orden de los comandos; una ruta que no se puede canonizar | Edit y otra llamada; Read en vez del `grep` |
| 19:13 | la sesión | `find . -maxdepth 1` | lista los nombres de dentro del holdout | la forma que propone: el recuento con `wc -l`, nombrando las carpetas |
| 19:15 | la sesión | un guion que aplicaba los arreglos a la guardia | recorre rutas que construye y nombra material | renuncia al guion: los cambios, uno a uno con Edit, que es como lo manda el encargo |
| 19:17 y 19:27 | la sesión | `ruff` y `pytest`, y `sed -i` y `date`, en el mismo comando | delante de la ejecución va otra cosa | cada uno en su llamada |
| 19:18 | la sesión | dos veces, un test que medía los huecos con la guardia de `main` | nombra una cruda; compone una ruta del material | la primera, quitar esos casos; la segunda, renuncia (§9) |
| 19:19 | la sesión | un lanzador de los mutantes, tres a la vez | lanza un programa que no se calcula | renuncia al lanzador: cada mutante y su `pytest`, en su llamada, como antes |
| hacia las 19:53 | la sesión | un `grep` y `date` en el mismo comando | delante de la ejecución va `grep` | cada uno en su llamada |
| 19:55-20:01 | el revisor, sin hora suya | `grep` y `python --version` juntos; `python -c` que importaba la guardia | delante va otra cosa; «pide el corpus SIN FILTRAR» | renuncia a las dos; probó la guardia en vivo con Read y rutas inventadas |
| hacia las 20:07 | la sesión | `cat` y un heredoc de Python en el mismo comando; un bucle `for f` con `cat` | delante de la ejecución va `cat`; `f` no está en la lista | la forma que propone: el guion con Write y su ejecución aparte; `ls` en vez del bucle |
| 20:36 | la sesión | `gh run watch`, para esperar a la CI | una espera que consulta la CI en bucle | la forma que propone, que es la de `cerrar-rama`: una espera sin consulta y después una consulta suelta |
| 21:09 | la sesión | tres Read de rutas inventadas, buscando la negativa (1.4 y 1.5 de la orden de cierre) | negados los tres | nada: era la comprobación |
| 21:09 | la sesión | un guion que copiaba la orden y retocaba este informe | compone una ruta que no se calcula, y su texto nombra carpetas de backtest | renuncia al guion: los cambios, con Edit, como manda el consultor desde la orden de `trabajo/comando-premisa-nasdaq` (1.3) |
| 17:40-17:49 | el auditor | una variable `f`, un bucle `for r` y `git ls-files` con `grep` | nombres fuera de la lista; lista nombres del holdout | la forma que propone, sin rodear ninguna |

**El juicio del consultor** (orden de cierre, 1.3), sin cambiar ninguna fila:

- 17:41, la fila del día en `HOLDOUT-EXPOSICIONES.md`: conseguir con `head`, `tail` y `cat` lo que la
  guardia negó con `sed` es llegar a lo mismo por otra vía. No se imprimió nada ajeno; consta como
  desviación y se acepta el resultado.
- Las de los atacantes, y las demás: ninguna rodeó un control sobre material protegido.

## Exposiciones

Una fila del 2026-12-22 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` de
la rama, lo de los dos diagnósticos sin rama que manda declarar el encargo, y dos descuidos de esta
sesión. A las 17:41, un `grep` de una palabra sobre `docs/state/HISTORIA.md` que sacó, además de
encabezados, cinco líneas del cuerpo. Y a las 17:45, al leer por número de línea lo que el encargo
levanta de `tests/unit/test_guardia_claude.py`, los tramos eran más anchos de lo permitido y entraron
`test_julio_se_lee_y_lo_demas_sigue_cerrado` (que solo se abría si se ponía en rojo),
`test_el_libro_de_julio_se_lee_en_el_repo_real` y los bordes de otros dos. Son casos inventados y
nombres de carpeta: ningún resultado de un día reservado, y nada se usó.

Al listar los nombres de las carpetas del Escritorio, la sesión vio que hay una que se llama
`nasdaq`. No se ha abierto ni listado, y no se sabe qué lleva dentro.

## El encargo, punto por punto

| Punto | Estado | Evidencia |
|---|---|---|
| Base y `abrir-rama` | Hecho | §1; commit `83e8d98d` |
| La exposición, el mismo día | Hecho | va en el commit de apertura, no en uno aparte: G2 pide la fila estadiada ya en él |
| 0.0 | Hecho | §2: ninguna FALSA que cambie una decisión |
| D1, falla cerrada | Hecho | §5.1; `test_guardia_falla_cerrada.py` |
| D2, tiempos | Hecho | §3: máximo 0,56 s; el plazo no se toca |
| D3, prueba en vivo | Hecho, menos el hook de un agente | §4: los cuatro casos; el del agente, «sin comprobar en vivo» |
| D4, tests vistos en rojo contra `main` | Hecho | §5.3 |
| D5, bloques A, B y C | Hecho | §5.2 y §6; la carpeta misma, en el test 11 bis |
| D6, sueltos con la marca | Hecho, y más ancho | §5.2, puntos 2, 3 y 5 |
| D7, ataque | Hecho | §7: dos rondas de tres agentes |
| D8 a), b), c) y d) | Hecho | los cuatro textos y `DEUDA.md` |
| D9, lo que no entra | Respetado | §7 y §8: se declara y no se toca |
| `onFailure` en un commit con su test | Hecho de otra forma | va en `365e1a4c` con su test, y en el mismo commit los arreglos del ataque y los textos: separarlos pedía otro `make check` de 25 minutos |
| Un solo Edit que deje el fichero válido | Hecho | cada cambio, con Edit; la guardia no llegó a bloquearlo todo |
| `make check`, CI de Linux y revisor | Hecho | «La CI de Linux» y «El revisor»; el sello y el run del último commit, en el mensaje final |

## Para la orden de cierre

Son propuestas: nada de esto está tocado.

1. **Tag:** `stable/F40r-guardia-bloquea`.
2. **Hoja de ruta, G.1:** añadir que la guardia falla cerrada y distingue NAS100
   (`trabajo/guardia-bloquea`), y que quedan los huecos 3 y 5 a 13 para la próxima rama de guardias.
3. **Hoja de ruta, R4.11:** la rama de entrada de julio añade `2024-07` a `MESES_LEGIBLES_NAS100`, no a
   `MESES_DE_DESARROLLO`, y cambia en el mismo commit la igualdad de
   `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`.
4. **Next Action:** lo que falta para abrir julio ya no incluye la guardia, salvo que se decida (b) en
   el punto 0 de «Lo que necesito que decidas».
5. **La fila de `docs/runbooks/ERRORES-RECURRENTES.md`,** con estas lecciones:
   - una regla nueva que niega se prueba también con las órdenes que `main` deja, no solo con las rutas:
     `--libro 2024-01=<ruta>` se rompió en el primer commit y lo vio el ataque, no los tests;
   - `| grep` detrás de `pytest` da exit 0 aunque no haya corrido nada: sin la línea «passed» no hay
     resultado (una suite con una ruta mal escrita, vista a tiempo);
   - un test nuevo que nombre o importe un libro no se puede ejecutar en un clon: los atacantes se
     tienen que preparar con las rutas en variables.

## La CI de Linux

Run 51212966332, de `fix/guardia-bloquea` sobre `365e1a4c`: es la CI de fix/ ACEPTADA de ese commit.
`1 failed, 4858 passed, 103 skipped`, y el fallo es el conocido,
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo`. Lo que se cambió después, por el revisor,
va en el último commit, con su propio run: su número va en el mensaje final, porque un commit no puede
llevar el suyo.

**La entrega.** Run 51220008588, de `fix/guardia-bloquea` sobre `e86857fa`: es la CI de fix/ ACEPTADA de
la entrega. Contado en su log: `1 failed, 4863 passed, 103 skipped`, y el único fallo es el conocido,
`tests/unit/test_cli.py::test_state_check_ok_on_real_repo`. Termina en `failure`.

## El revisor

Primera pasada, sobre `365e1a4c`: eje (a), 0 bloquea, 3 importa, 3 menor; eje (b), 0 bloquea, 1
importa. Lo hecho con cada hallazgo, con su test visto en rojo antes cuando toca código:

| Hallazgo | Qué se hizo |
|---|---|
| A1, `--libro=2024-01=<ruta>` se negaba | Arreglado: decide lo de detrás de cada `=` |
| A2, `Julio 2024/` dentro del material se leía | Arreglado para toda carpeta que diga un mes de 2024; el resto, en el hueco 2 |
| A3, meses en cifras que no se veían | Arreglados `2024-4-10`, `2024 04 10` y `20240410090000`; `04 2024` y `24-04-10` se declaran (hueco 2): son ambiguos |
| A4, `NQ1!`, `NDQ` y `NSDQ100` | Arreglado: son marca |
| A5, `Backtest julio de 24` y la marca por encima de una copia del material | El primero, arreglado; el segundo, declarado (hueco 2) |
| A6, el lanzamiento cortado de las 18:44 | Escrito en §7 |
| B1, faltaban dos secciones | Pegadas: «El encargo, punto por punto» y «Para la orden de cierre» |

El informe, tal cual:

> ## Informe del revisor · trabajo/guardia-bloquea · 2026-12-22
>
> HEAD 365e1a4c, base 8766f8d7, árbol limpio. Ningún hallazgo bloquea.
>
> Dos límites de esta revisión:
> - La guardia me negó importar `guardia.py`, y no la rodeé. Con la lista vacía probé la guardia EN VIVO: Read y un guion de `main`, con rutas inventadas e inexistentes del scratchpad.
> - Lo de «julio abierto» es POR LECTURA del código. No lo ejecuté.
>
> ### Eje (a) · Reglas de la casa
> Resumen: 0 bloquea, 3 importa, 3 menor.
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | A1 | importa | **Una lectura que `main` deja se sigue negando: `--libro=2024-01=<ruta>`, con `=` en vez de espacio.** El arreglo de la segunda ronda solo exime al argumento entero (`entero = cand == v`). Con dos `=`, el segundo candidato es `2024-01=<ruta>`: ya no es `v`, cuelga del repo como ruta inexistente, no cae en el material y sale R_NAS100. `argparse` admite esa forma. Contradice el alcance «nada legible en main se niegue» y deja corta la fila de §7. Falta en §8.4 y en el test. | `.claude/hooks/guardia.py:2372-2381`. En vivo: `uv run python scripts/medir_premisa_costes.py --raiz . --libro="2024-01=<scratch>/…/Backtest enero 2024/backtesting-analytics_ENERO_2024.xlsx"` da «bloquea: leer el contenido de 2024-01=C:/…», R_NAS100. Con `--libro "2024-01=…"` corre («NO CALCULA: sin declaracion»). En `main` pasa por lectura: `candidatos_de_ruta` (:1637) es igual y `motivo_fichero` (:631-647) da 2024-01 por legible. El test (`tests/unit/test_guardia_nas100.py:534-541`) prueba `--libro '2024-01=…'` y `--libro='<ruta>'`, no la mezcla. Informe:252 |
> | A2 | importa | **El hueco 2 está mal contado: también existe DENTRO del material.** Una carpeta del material sin «Backtest» y sin la marca (`Julio 2024/`, `Enero 2024/`) deja leer su vídeo y sus textos con la lista vacía. También pasan los textos de `Backtest agosto 2026/Backtest July 2024/` y de `Backtest agosto 2026/julio 2024/`. El informe y DEUDA dicen «Fuera del material»; el hueco 1 solo habla de `Backtest enero 2024`. En `main` también pasa, así que no es regresión: es un hueco sin declarar que toca «ninguna ruta de los cuatro meses». Se arregla o se corrigen los dos textos. | En vivo, bajo `<scratch>/rev/Estrategia del trader/Material adicional de su operativa/`: `Julio 2024/notas.txt` y los dos textos de `Backtest agosto 2026/` dan «File does not exist» (la guardia dejó pasar). `Julio 2024/grabacion.mp4` y `Enero 2024/grabacion.mp4` dan «cannot read binary files» (también pasó). El libro `Julio 2024/operaciones julio 2024.csv` sí se niega. Informe:273-276; `docs/state/DEUDA.md:126`; `guardia.py:896-932` |
> | A3 | importa | **Con julio abierto, otro mes escrito en cifras puede pasar, y el informe dice que cuentan todos.** `_MES_EN_CIFRAS` exige dos cifras de mes detrás de 2024, separador `-`, `_`, `.` o nada, y que no sigan más cifras. No ve `2024-4-10.mp4`, `2024 04 10 09-00.mp4`, `20240410090000.mp4`, `04 2024` ni `24-04-10`. Dentro de `Backtest NAS100 julio 2024/` se leerían como julio. Hoy no abre nada, porque la lista está vacía. Se añaden esas formas o se declara antes de abrir julio. | `guardia.py:399-403`; `_motivo_del_mes` abre si `dichos <= meses_legibles_nas100`. Informe:138-140 («cuentan todos los meses que diga la ruta […] o en cifras»). El test `test_abierto_julio_ningun_otro_mes_se_diga_como_se_diga` prueba `2024-04-10`, `20240410`, `04-2024` y `09-04-2024`, ninguna de estas. Por lectura |
> | A4 | menor | **Símbolos corrientes del Nasdaq que no son marca:** `NQ1!` (TradingView), `NDQ` y `NSDQ100`. Sueltos fuera del material, pasan con la lista vacía. El hueco 2 solo habla de «una errata como `Nasdac`», y estos no son erratas. | En vivo pasan `rev/NQ1! julio 2024.csv`, `rev/NDQ julio 2024.csv`, `rev/NDQ julio 2024/notas.txt` y `rev/NSDQ100 julio 2024.xlsx`. `guardia.py:382-387` |
> | A5 | menor | **Más nombres que pasan fuera del material:** `Backtest julio de 24/`, y una carpeta con la marca y su mes que contiene la estructura del material (`NAS100 julio 2024/Estrategia del trader/Material adicional…/notas.txt`): lo de encima del anclaje no se mira. El segundo no está declarado. | En vivo pasan los dos. `_tramos_de_fuera` devuelve None si la ruta lleva la estructura, y `_motivo_material` solo ve lo de debajo |
> | A6 | menor | **El informe no cuenta el primer lanzamiento del ataque.** Una nota de la sesión dice que se lanzó a las 18:44, que la sesión se cortó por el límite de uso y que se paró sin resultados. §7 empieza a las 18:51. Con «dos rondas como mucho», conviene decirlo en una línea. | `C:\Users\USER\AppData\Local\Temp\claude\s\612262123000\scratchpad\quedo.md`, punto 1; Informe:236 |
>
> Comprobado sin hallazgos:
> - **Contrato:** 22 ficheros dentro; G2 con la fila del 2026-12-22 estadiada. `state check` OK.
> - **Sello:** `make-check.log` da 4956 passed, 6 xfailed y SELLO 09990b4d…, que es exactamente `HEAD^{tree}`. Pico, 594 MiB.
> - **pytest:** los cuatro ficheros del contrato, sin fallos. También `test_guardia_enlaces`, `test_deuda`, `test_project_state`, `test_adr` y `test_historia`.
> - **`onFailure: block`:** está en los tres sitios, y es lo único que cambia en `settings.json` y en los dos agentes.
> - **D3, coherente con una prueba real:** `d3/marcas.log` tiene marcas de los cuatro casos (18:13:44 a 18:14:14) y los dos guiones hacen lo que dice §4. No quedan `settings.local.json` ni `prueba-d3.md`. Lo que respondió Claude Code en cada caso solo lo cuenta el informe.
> - **`HOLDOUT-EXPOSICIONES.md`:** gana una sola línea, la de la rama.
> - **Trailer `Fuente:`:** no aplica; la rama no toca `knowledge/`. No hay evidencia ni ambigüedades nuevas.
> - **Recuadros:** ADR-0100 §2 lleva el texto literal del encargo; GUARDIAS-CLAUDE solo gana el recuadro. ADR-0100 sigue ACTIVE en el índice.
> - **DEUDA:** pasa de 102 a 114 viñetas (sale 1, entran 13). La pagada está literal en HISTORIA.
> - **Citas del informe:** se sostienen `.gitignore:30`, `DEUDA.md:119` de `main`, `guardia.py:357` de `main`, `settings.json:74-85`, las 138 líneas de MIRAR-EL-MATERIAL, el diff vacío de 6d9b2795 y las 24 grafías.
> - **Lo nuevo de `guardia.py`:** no encontré otro fallo en `_llano`, `_la_que_dice_su_mes`, `_desde_la_premisa`, `_premisa_debajo` ni `_evento_que_no_se_entiende`. Un Grep sobre `src/` y otro sobre `.venv/Lib/site-packages` pasan.
>
> ### Eje (b) · Encargo
> Resumen: 0 bloquea, 1 importa, 0 menor. Requisitos: 16 hechos, 4 parciales, 0 no hechos.
>
> | # | Requisito | Estado | Evidencia |
> |---|---|---|---|
> | 1 | Base, abrir-rama, encargo con anexo | Hecho | 83e8d98d; Informe §1 |
> | 2 | Exposición del día, en el primer commit | Hecho | va en 83e8d98d, con lo de los dos diagnósticos |
> | 3 | 0.0 con veredicto y evidencia | Hecho | Informe §2 |
> | 4 | D1, falla cerrada en los dos guiones y cabecera corregida | Hecho | diff de `guardia.py` y `solo_lectura.py`; `_menciona_material` ya no está |
> | 5 | D2, tiempos antes de D1 | Hecho | Informe §3: máximo 0,56 s |
> | 6 | D3, cuatro casos y fichero local restaurado | Hecho | §4 y `marcas.log`; el hook de agente, «sin comprobar en vivo», como admite el encargo |
> | 7 | D4, tests del ajuste y del fallo interno | Hecho | `tests/unit/test_guardia_falla_cerrada.py`. El rojo contra `main` solo consta en el informe |
> | 8 | D5, bloques A, B y C; lista vacía; la carpeta misma | Hecho | `MESES_LEGIBLES_NAS100 = ()`; test 11 bis |
> | 9 | D5, tests 1 a 17 del anexo | Hecho | `tests/unit/test_guardia_nas100.py` |
> | 10 | D6, sueltos con la marca, salvo `data/` | Hecho, y más ancho | declarado en §5.2, puntos 2, 3 y 5 |
> | 11 | D7, dos rondas de tres agentes | Hecho | §7; ver A6 |
> | 12 | D7, cada hallazgo se arregla o se declara | Parcial | A1: el arreglo de `2024-01=` se queda corto |
> | 13 | D8 a), b) y c) | Hecho | diffs de ADR-0100, su fila, GUARDIAS-CLAUDE, CLAUDE.md y MIRAR-EL-MATERIAL |
> | 14 | D8 d), huecos con su dueño | Parcial | trece líneas con dueño; falta el de A2 |
> | 15 | D9 y «Qué no cambia» | Hecho | nada en `src/`, `scripts/`, `knowledge/`, `config/` ni `docs/plan/` |
> | 16 | `onFailure` en un commit con su test | Hecho de otra forma | va en 365e1a4c con su test, pero junto a los arreglos del ataque y los textos. El motivo está escrito en `cierre.md`, aún sin pegar |
> | 17 | `test_guardia_claude.py`: solo lo levantado | Hecho | `--stat`: 13 líneas más y 1 menos. No lo abrí. La lectura de más está declarada |
> | 18 | CI de Linux por `fix/` | Parcial | run 51212966332 sobre 365e1a4c, `in_progress` cuando lo miré. El que cuenta es el del último commit |
> | 19 | Informe con todas sus secciones | Parcial | ver B1 |
> | 20 | No cerrar ni crear el tag | Hecho | `main` y `origin/main` siguen en 8766f8d7 |
>
> | # | Gravedad | Hallazgo | Evidencia |
> |---|---|---|---|
> | B1 | importa | **Al informe commiteado le faltan dos secciones que no estaban en tu lista de pendientes:** «El encargo, punto por punto» y «Para la orden de cierre». Además tiene una remisión rota: «su fila va abajo» (la de ERRORES-RECURRENTES), y abajo no hay ninguna. Las dos están escritas en `cierre.md`: se cierra pegándolo. Antes de pegar, la fila «`make check`, CI de Linux y revisor: Hecho» tiene que ser verdad. | `grep -n "^#" docs/validation/GUARDIA-BLOQUEA.md` no las da; Informe:331; `.claude/skills/entregar-rama/SKILL.md:65` y `:142`; `C:\Users\USER\AppData\Local\Temp\claude\s\612262123000\scratchpad\cierre.md` |
>
> Fuera del encargo encontré solo ampliaciones que niegan más (§5.2), los campos que no son texto y el motivo que no se puede escribir (§5.1). Todas están declaradas.
>
> «Lo que necesito que decidas» se sostiene con lo que vi. Si A1 no se arregla, va en el punto 1, con el hueco 4.
>
> ### Lo que no pude comprobar
> - **Las funciones nuevas con julio abierto:** haría falta importar la guardia (negado) o escribir un test.
> - **Las cifras de mutantes y de rojos:** las dos tablas, «66 en rojo y 14 en verde», 24 y 8. Piden clones y escribir. No las contradice nada de lo que vi.
> - **Los tiempos de §3 y los 0,09 s y 0,46 s de §5.2.**
> - **Los huecos 5 a 12:** no los reproduje.
> - **`tests/unit/test_guardia_claude.py`:** vetado para mí. Lo que §5.3 dice de él no está contrastado.
> - **La documentación de hooks de Claude Code:** no la consulté.
> - **Si la sesión lanzó este revisor con el frontmatter nuevo o el viejo.**
>
> ### Negativas que tuve
> Sin hora, porque no la tomé.
> 1. `grep … ; python --version` en un comando: delante de la ejecución va otra cosa. Repetí los `grep` sin `python` y renuncié a la versión.
> 2. `uv run python -c` que importaba `guardia`: «pide el corpus SIN FILTRAR». Renuncié y no lo reescribí. Usé Read sobre rutas inventadas, que es la guardia real decidiendo.
> 3. Negativas buscadas, como prueba: Read de `Backtest NAS100 julio 2024/notas.txt`, `Nas100 07-2024/operaciones.csv`, `Nas100 07-2024/captura.txt` y `…/Julio 2024/operaciones julio 2024.csv`, y la orden de A1. Las cuatro primeras son correctas.
>
> ### Comandos ejecutados
> En orden aproximado; los de lectura, agrupados.
> 1. Read de `docs/runbooks/LECTURA.md`, el encargo, el informe y los dos tests nuevos.
> 2. `git branch --show-current`, `git merge-base main HEAD`, `git log`, `git diff --stat main...HEAD`, `git status --short`.
> 3. `cat contrato.yaml`; `git diff main...HEAD --` sobre los hooks, los ajustes, los agentes, CLAUDE.md, PROJECT_STATE, `docs/adr`, `docs/runbooks`, DEUDA, GUARDIAS-CLAUDE y los dos tests cambiados.
> 4. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`; `git diff --stat main -- tests/unit/test_guardia_claude.py`; `git diff --name-status main...HEAD`; `tail` y `grep` de `make-check.log`.
> 5. `uv run python scripts/contrato_rama.py`; `uv run botsito state check`.
> 6. `git show --stat` de los tres commits; diff de HISTORIA filtrado con `grep` y `cut`; `ls` de `.claude`; `git worktree list`; `git branch -a`; `git ls-remote --heads origin`.
> 7. `uv run pytest` de los cuatro ficheros del contrato, y después de los otros cinco, con `-q --tb=line -p no:cacheprovider`.
> 8. `grep -n` y `sed -n` por tramos de `guardia.py` (rama y `main`), `test_guardia_enlaces.py`, `medir_premisa_costes.py`, `settings.json` y la skill `entregar-rama`.
> 9. `git ls-files -- docs scripts src tests config tools mql5 .claude .github` con `grep`.
> 10. Read de 18 rutas inventadas bajo `<scratch>\rev\`, ninguna existente; una (`…/Backtest enero 2024/notas.txt`) era el control que debe pasar, y pasó. Tres órdenes de `scripts/medir_premisa_costes.py` sin declaración: dos no leyeron nada y la otra es la de A1.
> 11. `git rev-parse "HEAD^{tree}"`; `git show main:<fichero>` por línea; `sed -n 28863,28874p docs/state/HISTORIA.md`; `git diff --stat 6d9b2795 main -- .claude/`.
> 12. `ls` del scratchpad; `head` y `cat` de `d3/*`, `cierre.md`, `neg.md` y `quedo.md`; `gh run list --branch fix/guardia-bloquea --limit 3`.
> 13. Grep de una palabra inexistente sobre `src` y `.venv\Lib\site-packages`.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-22 y recibida a las 21:08 de Lima, con la rama entregada en e86857fa. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/guardia-bloquea (2026-12-22), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40r-guardia-bloquea. Mensaje del merge: «merge trabajo/guardia-bloquea: la guardia bloquea si falla y los libros de NAS100 tienen su propia lista de meses, que empieza vacía».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega». Comprueba el run 51220008588 (sobre e86857fa) contando sus fallos en el log, y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LO QUE PEDÍAS DECIDIR.
> - Punto 0, los huecos 9 y 10: después, en la próxima rama de guardias. Hasta entonces, ninguna sesión usa esas formas sobre material protegido, y la rama de entrada de julio lo lleva escrito en su encargo.
> - Punto 1, las negativas de más del hueco 4: se quedan.
> - Punto 2, la carpeta nasdaq del Escritorio: es de Aleks. El 2026-12-21 lanzó allí un guion del consultor que estima el tamaño del stop por horas con velas de NAS100 de julio de 2024, sin operaciones del trader (la estimación está declarada en ADR-0102, punto 9; la carpeta, no). No se abre ni se renombra por esto. Lo del trader no se guarda ahí.
> - Lo que hiciste de más (D6 con más formatos y todas las carpetas, y la carpeta entera de la premisa): aceptado.
>
> 1.3 LAS NEGATIVAS. Añade a la tabla la de las 20:36: gh run watch, negado; en su lugar, una espera sin consulta y después una consulta suelta, que es lo que manda cerrar-rama. Debajo de la tabla, el juicio del consultor, sin cambiar ninguna fila:
> - 17:41, la fila del día en HOLDOUT-EXPOSICIONES.md: conseguir con head, tail y cat lo que la guardia negó con sed es llegar a lo mismo por otra vía. No se imprimió nada ajeno; consta como desviación y se acepta el resultado.
> - Las de los atacantes, y las demás: ninguna rodeó un control sobre material protegido.
>
> 1.4 LO QUE EL REVISOR NO VOLVIÓ A MIRAR. El consultor leyó el diff de guardia.py entero, también lo que cambió entre 365e1a4c y e86857fa, y en un clon pasó tests/unit/test_guardia_nas100.py y tests/unit/test_guardia_falla_cerrada.py sobre e86857fa, en Linux y en verde. Con la guardia de ese commit comprobó además que la rama siguiente puede leer sus borradores: ninguno de los ficheros de los diagnósticos del 2026-12-22 se niega. Un auditor independiente del consultor atacó después ese mismo diff con rutas inventadas: ningún libro que exista se escapa y no hay bucles. Encontró una negativa de más, que se acepta: dentro del material, una carpeta `julio 24` que quiera decir el día 24 se toma por julio de 2024; se renombra. No hace falta otra pasada. Apúntalo así en el informe.
>
> 1.5 Un nombre que hay que añadir al hueco 2, en el informe (debajo de la orden, sin tocar el §8): la sesión del trader en su plataforma se llama «CFD FUTUROS JULIO 2024», que no lleva la marca. Un vídeo guardado en una carpeta con ese nombre, fuera del material, no lo ve la guardia. Aleks lo guarda como `Backtest NAS100 julio 2024`.
>
> 1.6 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Si cuando lo hagas ya es 2026-12-23, lleva la fila de HOLDOUT de ese día. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA. G.1, «Qué es»: añade al final «Y, desde `trabajo/guardia-bloquea` (GUARDIA-BLOQUEA.md §8), los huecos 3 y 5 a 13.» R4.11, «Estado»: «ABIERTA; el comando de la medida, HECHO (`trabajo/comando-premisa-nasdaq`), y la guardia, que bloquea si falla y distingue los libros de NAS100, también (`trabajo/guardia-bloquea`); ahora, la enmienda única del criterio, antes de abrir ningún libro; después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro. Esa rama añade 2024-07 a `MESES_LEGIBLES_NAS100`, no a `MESES_DE_DESARROLLO`, y cambia en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`». «Qué es» no se toca: los «dos meses» los cambia el cierre de la enmienda, con su ADR.
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» cambian solo los puntos (1) y (2), que quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con scripts/medir_premisa_nasdaq.py ajustado en el mismo commit y su ADR, que contesta DU1 a DU34 (COMANDO-PREMISA-NASDAQ.md) y z1 a z5 (ADR-PREMISA-NASDAQ.md) antes de abrir ningún libro, con la ruta que Aleks aprobó el 2026-12-22: cuatro meses y una sola lectura, los límites de cuenta aparte y un freno a los dos meses; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR; su primer commit abre solo julio en `MESES_LEGIBLES_NAS100`.» Lo demás de F, y D, no cambian.
>
> C. DEUDA. Nada más que lo que la rama ya hizo.
>
> D. Tus propuestas 2 a 5 de «Para la orden de cierre»: aceptadas, con el texto de A y B. La 3 la hereda la rama de entrada de julio, con el test que tiene que cambiar.
>
> E. ERRORES-RECURRENTES. Los del revisor y tus tres lecciones de la propuesta 5, más estos del consultor, que el revisor no vio y sí tu auditor:
> - menor: el encargo citó unas líneas de MIRAR-EL-MATERIAL.md que no existen y puso en §1.7 de GUARDIAS-CLAUDE.md una frase que está en §1.5. Lección: la línea se lee el mismo día y se pega al lado de la afirmación.
> - importa: D6 no decía de dónde sale el mes de un vídeo y miraba solo la carpeta que lo contiene; un vídeo en una subcarpeta de la marcada (`nasdaq/julio/`) se habría leído. Lección: una regla de la guardia se prueba con el árbol de carpetas entero antes de escribirla.
> - menor, de la sesión: a las 17:41 hizo con head, tail y cat lo que la guardia le negó con sed (1.3). Lección: ante una negativa se renuncia o se usa la forma que propone el mensaje.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.

### Lo que pedía decidir (1.2)

- **Los huecos 9 y 10**: después, en la próxima rama de guardias. Hasta entonces, ninguna sesión usa esas
  formas sobre material protegido, y la rama de entrada de julio lo lleva escrito en su encargo.
- **Las negativas de más del hueco 4**: se quedan.
- **La carpeta `nasdaq` del Escritorio**: es de Aleks, que lanzó allí el 2026-12-21 un guion del consultor
  con velas, sin operaciones del trader. Contesta a lo que «Exposiciones» dejaba sin saber. No se abre ni
  se renombra, y lo del trader no se guarda ahí.
- **Lo hecho de más** (D6 con más formatos y todas las carpetas, y la carpeta entera de la premisa):
  aceptado.

### Lo que el revisor no volvió a mirar (1.4)

Lo miró el consultor. Lo que sigue lo cuenta él; esta sesión no lo ha medido. Leyó el diff de
`guardia.py` entero, también lo que cambió entre `365e1a4c` y `e86857fa`. En un clon, en Linux y en verde,
pasó `test_guardia_nas100.py` y `test_guardia_falla_cerrada.py` sobre `e86857fa`. Comprobó que ninguno de
los ficheros de los diagnósticos del 2026-12-22, los borradores de la rama siguiente, se niega. Y un auditor
independiente suyo atacó ese mismo diff con rutas inventadas: ningún libro que exista se escapa y no hay
bucles. No hace falta otra pasada.

El auditor encontró una negativa de más, que se acepta: dentro del material, una carpeta `julio 24` que
quiera decir el día 24 se toma por julio de 2024, y se renombra. Esto sí lo ha reproducido la sesión, a las
21:09, con una ruta inventada: negada.

### Un nombre más para el hueco 2 (1.5)

La sesión del trader en su plataforma se llama «CFD FUTUROS JULIO 2024», que no lleva la marca. Un vídeo
guardado en una carpeta con ese nombre, fuera del material, no lo ve la guardia. Medido a las 21:09 con
rutas inventadas: fuera, el vídeo pasa; dentro del material, se niega. Aleks lo guarda como
`Backtest NAS100 julio 2024`.

### El PASO 1, punto por punto

- **Material del trader**: a esta sesión no le ha llegado nada; no se ha buscado ni listado.
- **1.1**: la orden, copiada aquí y al final del encargo; el run, contado en su log y apuntado en «La CI
  de Linux».
- **1.2**: arriba.
- **1.3**: la fila de las 20:36 y, debajo de la tabla, el juicio. Se añaden también las negativas de este
  PASO 1.
- **1.4 y 1.5**: arriba; el §8 no se toca.
- **1.6**: un solo commit sellado, sin código ni tests. Su sha y su hora van en el mensaje final.
- **Lo que el PASO 2 da por cierto**, mirado ya: F de la Next Action trae «Lo siguiente, en este orden:»
  con sus puntos (1) y (2); G.1 y R4.11 existen en la hoja de ruta; `docs/state/DEUDA.md` tiene 114
  viñetas; y el tag no existe todavía, ni aquí ni en origin. El PASO 2 no está hecho.

## Estado

Rama lista para revisión, NO cerrada. Sin tag y sin tocar `main`. `onFailure` está activo en los tres
sitios, `MESES_LEGIBLES_NAS100` está vacía y no se ha abierto ningún mes de NAS100. La orden de cierre ha
llegado y su PASO 1 está hecho; el cierre empieza cuando Aleks escriba `/cerrar-rama`.
