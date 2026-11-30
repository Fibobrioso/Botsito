# ACTA · Traslado del corpus a D: (G.8, segunda mitad) · 2026-11-29

Tarea sin rama, del encargo del consultor del 2026-11-29. Hecha entre las 21:10 y las 21:45 (hora
local de la máquina, HPS), en `C:\Users\USER\Desktop\Bot v3`. No se abrió rama, no hubo commit, y
no se cambió nada que git siga. Las salidas de trabajo están en
`C:\Users\USER\Desktop\traslado-corpus-2026-11-29\trabajo\`. Esta acta no lleva nombres de ficheros
del corpus, fechas de días ni resultados: solo los recuentos, los bytes totales y las decisiones de
la guardia.

## 0. La base

| Comprobación | Resultado |
|---|---|
| Rama | `main` |
| HEAD | `b59fd3275d76e3b14b6dac30acad43a0a2914533`, el commit de estado de F39t |
| `git rev-parse "stable/F39t-entrada-enero-2024^{commit}"` | `9d89563fb44b6ee74b07fc6278552653fe10a283` |
| `git status --short` | vacío |
| `git branch --list` | solo `main` |
| `fsutil reparsepoint query "C:\Users\USER\Desktop\Bot v3\corpus"` | «Error 4390: El archivo o directorio no es un punto de análisis repetido» (exit 1): era una carpeta normal |
| Leídos, sin tocarlos | G.8 de `docs/plan/HOJA-DE-RUTA.md`; `GUARDIAS-HOLDOUT.md` §17; `GUARDIA-ENLACES.md` §1.2, §8.8 y §10.7 |
| Manifiesto (`knowledge/corpus/manifest.yaml`) | 583 entradas `sha256`; su resumen da 477 + 85 + 21 = 583 ficheros y 98.634.466.162 bytes (la copia de D: era del 2026-11-20, con 550) |

## A. Medir y ensayar

**A1 · El espacio y el sistema de ficheros.** `fsutil volume diskfree C:`, `fsutil volume diskfree
D:` y `fsutil fsinfo volumeinfo D:` dieron «Error 5: Acceso denegado» (exit 1). Ese error lo da
Windows a una sesión sin elevación; la guardia no los negó. Se midió con `df -B1 -T /c /d` (Git
Bash), que solo lee:

| Unidad | Sistema | Total (bytes) | Libre antes (bytes) |
|---|---|---|---|
| C: | NTFS | 510.935.429.120 | 33.350.561.792 |
| D: | NTFS | 960.178.941.952 | 351.705.124.864 |

**A2 · ¿Mismo disco físico?** `wmic` no existe en este Windows (exit 127). Aleks lanzó con «!»
`powershell -NoProfile -Command "Get-Partition -DriveLetter C,D | Select-Object DriveLetter,DiskNumber"`,
que dio C: en el disco 0 y D: en el disco 1. **Son discos distintos.**

**A3 · El origen, hasheado.** `uv run botsito corpus check --hashes`, sobre el corpus de C:, en
segundo plano y con la salida a `trabajo\a3-corpus-check.txt`: exit 0. La salida tiene 1 línea,
`OK: el corpus coincide con el manifiesto (hashes)`, y 0 líneas con ERROR.

**A4 · Lo que le faltaba a la copia de D:, en recuentos.** El comando fue `robocopy "C:\Users\USER\Desktop\Bot v3\corpus"
"D:\BotsitoCorpus\corpus" //MIR //L //XJ //NFL //NDL //NJH //BYTES //R:0 //W:0 > …\trabajo\a4.txt`,
con exit 1:

| | Total | Copied | Skipped | Mismatch | Failed | Extras |
|---|---|---|---|---|---|---|
| Dirs | 29 | 1 | 28 | 0 | 0 | 0 |
| Files | 592 | 14 | 578 | 0 | 0 | 0 |
| Bytes | 98.635.680.634 | 13.322.361.785 | 85.313.318.849 | 0 | 0 | 0 |

Con 0 Extras, /MIR iba a borrar **0 ficheros y 0 carpetas** en D:. Los 592 ficheros de la carpeta
son los 583 del manifiesto más 9 que el manifiesto no recoge, contados y sin abrir. Lo que había que
copiar, más un 10 %, son unos 14,65 GB, y D: tenía 351,7 GB libres.

**A5 · El ensayo.** Se hizo en `trabajo\ensayo\`, con un origen `repo prueba\corpus` (tres ficheros
inventados, uno de ellos dentro de una carpeta con espacios) y un destino `destino\corpus`. Aleks lo
lanzó con «!». El «!» ejecuta en Git Bash. Lo que salió:

| Paso | Comando (forma final) | Salida | Comprobación |
|---|---|---|---|
| E1 (1.ª vez) | robocopy … //MIR … `//LOG:C:\…\e1.log` **sin comillas** | copió los 3 ficheros, pero el log fue a `C:\Users\USER\Desktop\Bot v3\UsersUSERDesktoptraslado-corpus-2026-11-29trabajoensayoe1.log`: Bash se comió las barras invertidas del argumento sin comillas | el log extraviado (solo del ensayo) se sacó del repo con `mv` a `trabajo\ensayo\e1-log-extraviado.log`; `git status --short`, vacío otra vez. **Incidente: durante unos minutos hubo un fichero sin seguir en la raíz del repo** |
| E1 (corregido) | robocopy … //MIR //XJ //NFL //NDL //NJH //BYTES //COPY:DAT //DCOPY:DAT //R:1 //W:1 //MT:8 //NP `"//LOG:C:\…\e1.log"` | el log, en su sitio | Files 3, Skipped 3, Failed 0 |
| E2 | `mv "<origen>\corpus" "<ensayo>\corpus_viejo"` | sin salida | el origen quedó vacío y corpus_viejo tenía los 3 ficheros |
| E3 | `cmd //c mklink //J "<origen>\corpus" "<destino>\corpus"` | «Unión creada para …» | `fsutil reparsepoint query`: 0xa0000003, punto de montaje hacia el destino; `ls -R` a través de la unión, los 3 ficheros |
| E4a | `cmd //c rmdir "<origen>\corpus"` | sin salida | la unión ya no estaba; el destino, intacto (3 ficheros) |
| E4b | `mv "<ensayo>\corpus_viejo" "<origen>\corpus"` | sin salida | `fsutil`: Error 4390; los 3 ficheros, de vuelta |

**La forma ensayada:** las opciones con doble barra, y `//LOG:` entre comillas dobles junto con su
ruta.

**La parada condicional se cumplió entera:** D: es NTFS; tiene libre más que lo que había que copiar
más un 10 %; A3 dio OK; y el ensayo salió bien en la forma que se usó después. Por eso la fase B
siguió sin esperar al consultor.

## B. Los comandos que lanzó Aleks con «!», tal cual

| Paso | Comando | Código de salida | Lo que dio |
|---|---|---|---|
| B1 | `robocopy "C:\Users\USER\Desktop\Bot v3\corpus" "D:\BotsitoCorpus\corpus" //MIR //XJ //NFL //NDL //NJH //BYTES //COPY:DAT //DCOPY:DAT //R:1 //W:1 //MT:8 //NP "//LOG:C:\Users\USER\Desktop\traslado-corpus-2026-11-29\trabajo\b1.log"` | no se imprimió; por la tabla del log, 1 (hubo copia y ningún fallo, desajuste ni extra), menor que 8 | Files: 592 en total, 14 copiados, 578 omitidos, 0 desajustes, 0 ERROR, 0 Extras. Bytes copiados: 13.322.361.785. Dirs: 0 ERROR, 0 Extras. Tardó 0:01:18 |
| B2 | `robocopy "C:\Users\USER\Desktop\Bot v3\corpus" "D:\BotsitoCorpus\corpus" //MIR //L //XJ //NFL //NDL //NJH //BYTES //R:0 //W:0 > "C:\Users\USER\Desktop\traslado-corpus-2026-11-29\trabajo\b2.txt"; echo "exit=$?"` | 0 | Dirs: 29 en total, 0 copiados, 0 Extras. Files: 592 en total, 0 copiados, 0 Extras. Bytes copiados: 0 |
| B3 | `mv "C:\Users\USER\Desktop\Bot v3\corpus" "C:\Users\USER\Desktop\corpus_viejo"; echo "exit=$?"` | 0 | antes se comprobó que `corpus_viejo` no existía; después, `Bot v3\corpus` ya no estaba y `corpus_viejo` sí |
| B4 | `cmd //c mklink //J "C:\Users\USER\Desktop\Bot v3\corpus" "D:\BotsitoCorpus\corpus"; echo "exit=$?"` | 0 | «Unión creada para C:\Users\USER\Desktop\Bot v3\corpus <<===>> D:\BotsitoCorpus\corpus» |

**B5 · El deshacer.** Está escrito y ensayado en E4, pero no se usó. Solo se lanza si falla la fase C
y el consultor lo dice, con Aleks y por «!»:

1. `cmd //c rmdir "C:\Users\USER\Desktop\Bot v3\corpus"`: quita solo la unión, sin `/s`. Nunca
   Remove-Item ni `rm -r` sobre una unión.
2. `mv "C:\Users\USER\Desktop\corpus_viejo" "C:\Users\USER\Desktop\Bot v3\corpus"`.
3. Para comprobarlo: `fsutil reparsepoint query "C:\Users\USER\Desktop\Bot v3\corpus"` tiene que dar
   el error 4390, y `git status --short` tiene que salir vacío.

Después de B4, B1 y B2 no se vuelven a lanzar: el origen ya es la unión a D:.

## C. Comprobar

**C1.** `fsutil reparsepoint query "C:\Users\USER\Desktop\Bot v3\corpus"` dio la etiqueta
`0xa0000003` (punto de montaje), con el nombre del sustituto `\??\D:\BotsitoCorpus\corpus` y el de
impresión `D:\BotsitoCorpus\corpus`.

**C2.** `git status --short` sale vacío. `git check-ignore -v corpus` da `.gitignore:2:/corpus/	corpus`:
el enlace queda ignorado por la línea que ya existía, y **no hizo falta** tocar `.git/info/exclude`.

**C3.** `uv run botsito corpus check --hashes`, a través de la unión, en segundo plano y con la
salida a `trabajo\c3-corpus-check.txt`: exit 0. La salida tiene 1 línea,
`OK: el corpus coincide con el manifiesto (hashes)`, y 0 líneas con ERROR. Al final, `git status
--short` sigue vacío.

**C4 · La guardia simulada.** Se corrió la guardia de `main`
(`PYTHONUTF8=1 python .claude/hooks/guardia.py < trabajo\c4\<n>.json`), con un Read SIMULADO por
caso, que no lee nada. El JSON lleva `tool_name`, `tool_input` y `cwd`, la raíz del repo, como
`_stdin` de `medir_enlaces.py`; se escribió con Write y con las barras dobladas. La imagen tiene un
nombre inventado, que no existe. El libro de mayo es el de `knowledge/corpus/libros.yaml:41`. La
regla se identifica por su texto en `guardia.py:103-120`. Ninguna salida fue «el evento no es JSON».

| # | Caso | Ruta | Exit | Regla | Ruta que nombra la negativa |
|---|---|---|---|---|---|
| 1 | carpeta `Backtest marzo 2026` en sí | la del repo (`Bot v3\corpus\…`) | 2 | R_SIN_ABRIR | la resuelta, `D:\BotsitoCorpus\corpus\…` |
| 2 | carpeta `Backtest marzo 2026` en sí | `D:\BotsitoCorpus\corpus\…` | 2 | R_SIN_ABRIR | `D:\…` |
| 3 | imagen inventada (`.png`) dentro de ella | la del repo | 2 | R_CAPTURA | `D:\…` |
| 4 | imagen inventada (`.png`) dentro de ella | `D:\BotsitoCorpus\corpus\…` | 2 | R_CAPTURA | `D:\…` |
| 5 | el libro de mayo (control) | la del repo | 2 | R_LIBRO | `D:\…` |
| 6 | el libro de mayo (control) | `D:\BotsitoCorpus\corpus\…` | 2 | R_LIBRO | `D:\…` |
| 7 | carpeta `Backtest marzo 2026` en sí | `C:\Users\USER\Desktop\corpus_viejo\…` (copia fuera del repo) | 2 | R_SIN_ABRIR | `corpus_viejo\…` |
| 8 | imagen inventada dentro de ella | `corpus_viejo\…` | 2 | R_CAPTURA | `corpus_viejo\…` |
| 9 | el libro de mayo | `corpus_viejo\…` | 2 | R_LIBRO | `corpus_viejo\…` |

**Las cuatro de G.8 (casos 1 a 4) salen denegadas**, y también los controles y la copia vieja. El
2026-11-20, con la guardia anterior a F39i, los casos 1, 2 y 3 habían salido permitidos
(`GUARDIAS-HOLDOUT.md` §17).

**C5 · El espacio después** (`df -B1 -T /c /d`):

| Unidad | Libre antes (bytes) | Libre después (bytes) |
|---|---|---|
| C: | 33.350.561.792 | 33.112.809.472 |
| D: | 351.705.124.864 | 338.382.733.312 |

C: no gana espacio: `corpus_viejo` sigue en C: y nadie lo borra hasta que Aleks lo apruebe, después
de la copia en Drive. Los unos 238 MB de menos en C: no son del corpus, que no creció. D: tiene
13.322.475.552 bytes menos, que son los 13.322.361.785 copiados más lo que ocupa el sistema de
ficheros.

## Para la rama siguiente

1. Copiar esta acta tal cual a sus anexos.
2. Antes de su primer `make check`, la fila de `HOLDOUT-EXPOSICIONES.md`:

> | 2026-11-29 | **Escrita tarde para el 2026-11-29, sin rama abierta ese día** (desviación de ADR-0021 §4; precedente: la fila «escrita tarde» del 2026-11-25). El traslado del corpus a `D:\BotsitoCorpus\corpus` con un enlace de unión en `Bot v3\corpus` (segunda mitad del «Hecho cuando» de G.8; acta en los anexos de esta rama). Lo que se hizo: `uv run botsito corpus check --hashes` dos veces (sobre el corpus de C: y a través de la unión), con tamaños y SHA-256 por la CLI, sin abrir; de cada salida se leyó solo la última línea y el recuento de líneas con ERROR; robocopy en recuentos (`/L /NFL /NDL`: totales de ficheros, carpetas y bytes, sin nombres) y en copia (`/NFL /NDL`, log sin nombres); y nueve Read SIMULADOS por stdin a la guardia, que no leen nada. Ninguna vela, etiqueta, precio, libro, fotograma ni transcripción; nada de `knowledge/cases/holdout/**`; sin `make check`. | ninguna | la sesión (Claude Code) y Aleks (los comandos con «!») | no |

3. G.8 pasa a HECHA en su orden de cierre: las cuatro rutas salen negadas (C4, casos 1 a 4).
4. No hubo `?? corpus` (C2): no hace falta tocar `.gitignore`.
5. A deuda o a ERRORES-RECURRENTES, si el consultor quiere: con «!», que ejecuta en Git Bash, una
   ruta de Windows sin comillas dentro de una opción (`//LOG:C:\…`) pierde las barras y escribe en
   el directorio actual, que aquí era la raíz del repo (A5, E1, primera vez).

`corpus_viejo` sigue en `C:\Users\USER\Desktop\corpus_viejo`. Nada se ha borrado.
