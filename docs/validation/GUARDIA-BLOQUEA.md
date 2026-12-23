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
  `NAS(100)`), y también son marca `NASD100` y `NQ`.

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
(contra `153ba102`, más el del ajuste, que esa versión no lleva) y 8 los de la segunda.

De `tests/unit/test_guardia_claude.py` se puso en rojo un solo test,
`test_la_guardia_frente_a_la_de_main_caso_a_caso`, que el encargo levantaba. Espera ahora las tres
rutas de enero de 2024 que dejan de leerse, y ninguna cuando la rama esté en `main`. En
`test_cada_bloqueo_cita_su_regla_en_el_repo_real` se añade una fila de NAS100. Ningún otro test de ese
fichero se puso en rojo ni se leyó por ello.

## 6. Qué pasa con cada nombre: la tabla del anexo, medida

Por las cuatro lecturas (Read, Grep, `cat` y `Get-Content`), con ficheros inventados. «Igual» es que
lo medido coincide con la tabla del §2 del anexo.

### Dentro del material adicional, y en una copia con su estructura

| Carpeta | Con la lista vacía | Abierto julio | Frente al anexo |
|---|---|---|---|
| `Backtest NAS100 julio 2024` | R_NAS100 | pasa | igual |
| Las variantes de la marca (24 grafías), vídeo y texto | R_NAS100 | pasa | igual |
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

No hubo tercera ronda, como manda el encargo: los arreglos de la segunda los cubren sus tests y los
mutantes, no otro ataque.

## 8. Los huecos que quedan

Cada uno con su línea en `docs/state/DEUDA.md`. Los 1 a 4 son de NAS100.

1. **NAS100 sin la marca dentro de `Backtest enero 2024`.** La guardia no puede distinguirlo: se lee.
   Dueño: la rama de entrada de NAS100 de enero de 2024.
2. **Un nombre que no dice nada.** Fuera del material: una carpeta sin «Backtest» y sin la marca,
   `Backtest julio` sin año, y los textos e imágenes de una con la marca y sin mes (`nasdaq/notas.txt`;
   sus libros y vídeos sí se niegan). Tampoco una errata como `Nasdac`. Dueño: Aleks, que las nombra.
3. **Una búsqueda desde una carpeta que contiene el repo**, como el Escritorio, no mira lo que espera
   al lado. Dueño: la próxima rama de guardias.
4. **Lo que se niega de más.** Un guion nuevo que nombre suelto `nas100_2024-07.csv` o el libro de
   enero sin su carpeta (con la ruta entera en un literal, pasa); un CSV de velas o una salida con la
   marca fuera de `data/`; nombres como `status100.csv`; y con julio abierto, un nombre con otra fecha
   en letras (`grabado 22 diciembre 2026.mkv`): se renombra. Dueño: la rama de entrada de NAS100.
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
| 17:40-17:49 | el auditor | una variable `f`, un bucle `for r` y `git ls-files` con `grep` | nombres fuera de la lista; lista nombres del holdout | la forma que propone, sin rodear ninguna |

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

## Estado

EN CURSO.
