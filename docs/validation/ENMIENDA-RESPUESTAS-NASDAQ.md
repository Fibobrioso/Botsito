# ENMIENDA-RESPUESTAS-NASDAQ · Las respuestas de Aleks sobre el vídeo y el libro entran en la regla antes de abrir nada

> Informe de la rama `trabajo/enmienda-respuestas-nasdaq`, EN CURSO: la base, la fase 0 y la PARADA 1, que
> espera respuesta. Lo que hay que contestar está en «Lo que necesito que decidas».

Rama `trabajo/enmienda-respuestas-nasdaq`, abierta el 2026-12-25 desde `main` en dd396785 (el commit de
estado sobre el merge c0b895eb del tag `stable/F40u-conectores-y-decimales`). Encargo:
`docs/encargos/trabajo-enmienda-respuestas-nasdaq.md`, recibido hacia las 01:57 de Lima. Tramo: R4.

El ADR de esta rama aún no existe; este bloque sale en el commit que lo crea:

```ids-inexistentes
ADR-0105 — el que manda escribir el encargo; aún no existe
```

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 01:58 de Lima:

- `git rev-parse main origin/main` da dos veces `dd396785bf1e5cc15b4d67d85bf2e49ddd2db7b1`; árbol limpio.
- `git rev-parse main^1 "stable/F40u-conectores-y-decimales^{commit}"` da c0b895eb las dos veces; el tag está en
  origin. «Stable Main State», «Last Stable Commit» y el último `# Registro de cierre` de HISTORIA nombran
  esa misma rama.
- La CI de `main` sobre dd396785, por la API de check-runs con el sha literal: `python`, `completed`,
  `success` (run 51741737821).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `sha256sum docs/plan/PREMISA-NASDAQ.yaml`: f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3.
- `docs/state/DEUDA.md` tiene 123 deudas (`grep -c '^- '`).

La base cuadra con la del encargo en todo. El turno de ejecución (`TURNO-EJECUCION`) lo tenía otra
sesión desde las 01:54.

Al buscar dónde va la fila del día, la sesión imprimió con `grep -o` las fechas de la primera celda de ocho
filas de `HOLDOUT-EXPOSICIONES.md`, que `LECTURA.md` no deja imprimir. Declarado en la fila de la rama; no se
usó nada. Y buscó en `HOJA-DE-RUTA.md` con un `grep` sobre el fichero entero, contra lo que pide el encargo
(solo tramos por número de línea): salieron los títulos de todas las secciones y las líneas que nombran R4.11,
ninguna de las dos secciones vetadas salvo su título.

## 2. Fase 0 (2026-12-25)

### 2.0 · 0.0, afirmaciones del consultor

| # | Afirmación, resumida | Marca | Evidencia |
|---|---|---|---|
| 1 | La huella está en dos sitios que se ejecutan | CIERTA | `scripts/medir_premisa_nasdaq.py:217` (`REGLAS`) y `tests/unit/test_premisa_nasdaq.py:52` (`SHA256`); los demás que la nombran son documentos |
| 2 | Aplicado el ANEXO A, el sha256 es f42848bc…2885, con LF | CIERTA | Un guion sacó los once bloques del encargo guardado, byte a byte, y los puso sobre el yaml de `main` en una copia de fuera del repo: `f42848bc7a500395e8afa21fad63964ed88d4b2e01b517c8f94aa16e5b292885`, sin ningún CR |
| 3 | Con las dos huellas cambiadas, los dos ficheros de tests pasan enteros | CIERTA | En una copia desechable de `main`, con el yaml nuevo y las dos huellas: 796 de 796, en Windows. Antes, con el yaml nuevo y las huellas viejas, fallaron 381: `test_el_yaml_es_el_pre_registrado` y 380 de `test_medir_premisa_nasdaq.py`, porque el comando se niega a correr. La matriz tampoco se ha pasado aquí: irá en el `make check` de la enmienda |
| 4 | Los commits de las versiones anteriores | CIERTA | `git log main -- docs/plan/PREMISA-NASDAQ.yaml` da justo esos cuatro; el de 2f789e72 tiene el sha f2eb169c |
| 5 | Ninguna frase cambia una cifra ni una clave que lea el comando | MATIZ | A la letra, cierta. Pero dos claves que el comando tiene que cumplir piden algo que hoy no hace: §2.2 |
| 6 | «su resultado en USD la suma» no lo usa ninguna regla, y la deuda es de esta rama | CIERTA | yaml de `main`, `:109`; `docs/state/DEUDA.md:142` |
| 7 | No existe ADR-0105 | CIERTA | Ningún fichero en `docs/adr`, ni en `git log --all` |

Ninguna FALSA: por la 0.0 no hay que parar.

### 2.1 · El encargo frente al repo (`auditor-encargo`)

- D1 cita las líneas 210 y 211 del comando; el texto está en `:215-216`. El fondo es cierto.
- D4 pide el docstring de `test_premisa_nasdaq.py`: lo que envejece son sus líneas 2, 12, 15 y 16-17, y el
  comentario de `:99`.
- Todas las demás referencias de D1 a D6 son correctas, y los once bloques del ANEXO A sustituyen la clave que toca.
- Lo que el encargo da por hecho y no tiene otra fuente en el repo: el escrito del trader del 23-dic, el del
  24-dic y lo hablado entre el consultor y Aleks. ADR-0105 y la deuda 140 citarán este encargo.
- Que lo visto por DIA-2026-12-24-DEUDAS no sea una exposición: sin contrastar, ADR vetado por `LECTURA.md`. Lo decide el
  consultor en el encargo.
- Lo que hay que decidir de su informe está abajo, en las decisiones del consultor.

### 2.2 · El comando, releído entero con el yaml nuevo (D1)

Qué reglas no cumple todavía `scripts/medir_premisa_nasdaq.py`:

1. **`costes_reales.cuando_se_leen`, y F14 en el freno.** Con costes leídos y una comisión distinta de 0, para con 3
   (`_la_comision`). Pero con `sin_via` la declaración no tiene dónde ponerla, y el comando sigue **sin restarla y sin
   avisar**, en la lectura y en el freno. El encargo dice que no la resta; no decía que calla.
2. **`medidas.en_dolares`.** `_dinero_sin_el_spread` resta el spread de cada fila y no su comisión.

Lo demás que toca la enmienda ya se cumple o no es del comando: la que abre a las 00:00:00 cuenta como abierta
(`inicio <= hasta`, en `saldos_de_cuenta`); `juntar_apuestas` sigue sumando el resultado en USD de una apuesta, que no
usa nada; y lo del vídeo, los lectores y la cobertura de los costes lo hace una persona u otro programa.

### 2.3 · Las deudas que toca la rama

| Línea de `DEUDA.md` | Qué se hace |
|---|---|
| 142, «su resultado en USD la suma» | se paga en la entrega |
| 140, si cierra por partes o abre más de una orden | se queda, puesta al día (D5) |
| 120, la vía para leer los costes | se queda, ampliada (D5), con lo de §2.2 |
| 124, el programa del vídeo contra el libro | se queda, ampliada (D5) |
| 139 y 141 (las cinco filas de menor D y la unidad del spread; lo que el comando no ve) | se dejan: no cambian |

### 2.4 · El lector que no había visto nada

Leyó solo `LECTURA.md`, el yaml nuevo y las frases nuevas. Dio 19 hallazgos. La sesión los contrastó con el texto:

- **Catorce pueden cambiar si un mes vale.** Son los casos de la PARADA.
- **Uno que él ponía entre esos no lo es, a juicio de la sesión:** que `medidas.misma_apuesta` junte las filas y F3 diga
  que el mes es no válida si cada una llevaba el riesgo entero. No se contradicen: una dice cómo se cuentan y la otra si el mes
  vale, y la deuda 140 ya lo sigue.
- **Uno es del freno y no de un mes:** el punto 21.
- **Tres son de redacción:** la línea vieja sobre el ADR del huso (punto 20); un «lo» repetido en `meses.condicion`, que se
  entiende; y qué quiere decir «la más segura», que va en el caso 5.

**Su informe no se pega aquí a propósito:** dice, caso a caso, qué le pasa a un mes con cada lectura, y Aleks tiene que contestar
sin saberlo. Está fuera del repo, para el consultor.

### 2.5 · Ensayado y sin aplicar

En una copia desechable de `main` están ensayados el yaml, las frases (ANEXO B, sin cambiar una palabra), las dos huellas, los
recuadros, las notas y los índices. **Nada de eso está en la rama**: las respuestas a la PARADA pueden cambiar el texto, y con él
su sha256.

## PARADA 1 · Casos que el texto nuevo no decide

## Lo que necesito que decidas

**Primera parte, los casos: los contesta Aleks.** No se dice qué le hace a un mes cada opción, y la sesión no recomienda ninguna,
porque lo sabe. Los ejemplos son inventados.

0. **Vuelve atrás para dibujar, y en el trozo que se repite toca una orden.** Tres situaciones, y cada una puede llevar su respuesta:
   (i) la plataforma le quitó una orden pendiente al volver y la pone otra vez igual; (ii) pone una nueva; (iii) cierra a mano, o le
   mueve el stop, a una operación que se reabrió. Opciones: (a) sigue siendo volver «solo para dibujar»; (b) ya no lo es. Y si vuelve
   por una orden rechazada y repone otra que la plataforma quitó: (a) eso es «tocar otra»; (b) no lo es.
1. **«Ese mismo día», al repetir una orden rechazada.** Se la rechazan el día 9 a las 17:00, sigue hasta el día 10 a las 10:00, vuelve
   al 9 a las 17:00 y la repite. Opciones: (a) es el mismo día, porque cuenta el día del gráfico en que la repite; (b) no lo es, porque
   volvió desde otro día.
2. **Empieza el mes de nuevo.** Graba del 1 al 10 con seis operaciones llenadas, vuelve a empezar, hace el mes entero y entrega ese
   libro y todos los vídeos. Opciones: (a) con el libro se compara solo el vídeo de la pasada entregada; (b) se compara todo lo
   grabado, también la pasada que dejó.
3. **«En su horario», en el día que se gasta.** Su horario es de 15:30 a 18:00. A las 19:00 del gráfico vuelve a las 16:00 y pone una
   orden. Opciones: (a) cuenta la hora desde la que vuelve; (b) cuenta la hora en que pone la orden.
4. **Varias entradas borradas al volver atrás y una sola repuesta.** Tenía tres compras puestas, se borran las tres y ese día pone una
   compra con otra entrada. Opciones: (a) esa repite a las tres; (b) repite a una, y las otras dos siguen borradas. ¿Y si él dice que
   la nueva era otra idea? (a) la repite igual; (b) no la repite.
5. **Una apuesta con dos operaciones del mismo lado, igual de seguras, y cada una daría un estado distinto.** La regla de «la primera
   del vídeo» está escrita solo para las de lados distintos. Opciones: (a) también aquí manda la primera del vídeo; (b) otra regla, la
   que se diga. Y «la más segura»: (a) es solo sí o no, si se apuntó que se llenó; (b) también cuenta que sea dudosa por otra cosa.
6. **Queda una fila libre y dos operaciones que la quieren:** una de su lado que no se sabe si se llenó, y una llenada del otro lado.
   Opciones: (a) casa primero la de su lado; (b) casa primero la llenada.
7. **«Un CONTRADICE que decide el mes», cuando hay más de uno.** Opciones: (a) los confirma todos otro lector; (b) solo se confirma
   cuando hay uno.
8. **Confirmar un CONTRADICE en el que la entrada no se lee.** El primer lector ve el otro lado y no puede leer la entrada; el segundo,
   igual. Opciones: (a) han visto lo mismo; (b) no, porque el segundo no leyó la entrada.
9. **Cuántas operaciones trae el libro en un día, si dos filas son una misma apuesta.** El vídeo da dos llenadas ese día y a una no se le
   lee la hora. Opciones: (a) el libro trae dos, una por fila; (b) trae una, porque la apuesta es una.
10. **Una fila en un trozo que el replay se saltó.** El reloj salta de 14:25 a 14:45 y la fila es de las 14:30. Opciones: (a) es una fila
    sin grabar; (b) es una fila que no se localiza.
11. **Hay vídeo a la hora de la fila, pero en pantalla está otro gráfico y no el de la caja.** Opciones: (a) el vídeo enseña su hora;
    (b) no la enseña.
12. **Lo que se encuentra al volver al vídeo con el libro ya abierto.** Una operación llenada que no estaba en la hoja y que casa con una
    fila sin pareja. Opciones: (a) la fila toma el estado que salga; (b) queda sin comprobar, porque no se apuntó antes. Y si en esa vuelta
    se ve una llenada que no tiene fila: (a) cuenta como operación sin fila; (b) solo se dice.
13. **La medianoche y otro mes.** (i) Una operación de las 23:59 que no se sabe si se llenó, y una fila de su lado a las 00:00 del día
    siguiente: (a) pueden casar; (b) no, la medianoche es solo para las seguras. (ii) El vídeo de julio sigue hasta el 1 de agosto y
    enseña ese día una llenada sin fila: (a) queda fuera de todo, como una fila de otro mes; (b) es una operación sin fila. (iii) El libro de
    julio trae dos filas de agosto: (a) agosto no está recorrido; (b) está recorrido en parte.

**Segunda parte: la contesta el consultor.**

14. **Cinco cosas están en los ANEXOS A y B y no en el C ni en el D**, que promete llevar todo lo que añade el consultor: que volver atrás solo
    para dibujar sigue siendo la única pasada (`meses.condicion`); que no cuenta como borrada la que se sabe que se llenó, a qué hora y de qué
    lado (`deja_entradas_sin_tomar`); que en una reabierta vale el aviso de cierre (`reabiertas`); que si dos lectores no coinciden miran la
    imagen de al lado, prueban la forma siguiente de leer la hora, o dejan el dato sin leer (F18); y que si el otro lector no lee la hora de una
    dudosa se usa la del primero (F11). Opciones: (a) entran en el ANEXO D y Aleks los aprueba con la respuesta; (b) salen del texto.
    Recomiendo (a): sin eso, ADR-0105 no puede decir que lo añadido está entero. Coste de (b): cambia el sha.
15. **ADR-0105 pide qué se preguntó y las otras opciones de cada pregunta, y el encargo trae solo el nombre corto y la respuesta.** Opciones:
    (a) el consultor pasa el texto de las preguntas con sus opciones; (b) el ADR lleva lo que hay y lo dice. Recomiendo (a): es lo que hace
    comprobable la tabla. Coste de (b): las opciones descartadas se deducen de la respuesta.
16. **«vela, no toca» y «4, no toca»**: no se sabe qué preguntaban. Opciones: (a) el consultor lo dice; (b) la tabla pone «sin regla que
    escribir». Recomiendo (a), con el punto 15.
17. **El recorrido de julio, `HUSO-LIBRO-NAS100.md` §9, sigue diciendo que la parte de F5 del salto está PENDIENTE del trader**, la Next Action F
    remite a él, y no cabe en el contrato. Opciones: (a) ampliar el contrato para ponerle un recuadro; (b) dejarlo para la rama de julio.
    Recomiendo (a): es lo que leerá quien abra el libro.
18. **El comando, sin vía y con comisión a la vista, ni la resta ni avisa** (§2.2). Opciones: (a) decirlo así en la deuda 120, y que hasta
    programarlo no se lanza nada en ese caso; (b) dejar la deuda como la dicta D5. Recomiendo (a): hoy saldría una lectura mal hecha sin que nada lo dijera.
19. **El párrafo «Quién las usa» de las frases** dice que F14 la cumple la rama que lea los costes, y la F14 nueva vale también sin historial y en
    el freno. Opciones: (a) añadir «y, sin historial o antes del freno, quien lance el comando»; (b) dejarlo. Recomiendo (a).
20. **La línea «El ADR del huso que nombra F8 no existe todavía»**, que es falsa desde ADR-0104. Opciones: (a) quitarla, con su mención en la nota
    de F8; (b) dejarla, como está hoy, corregida por esa nota. Recomiendo (a).
21. **Antes del freno, ¿se mira si la plataforma enseña comisión?** F14 la resta «si ya está apuntada», y nadie dice si hay que mirarla. Opciones:
    (a) se mira y se apunta siempre antes del freno; (b) solo cuenta si alguien la apuntó. Recomiendo (a): el freno no puede depender de si alguien se acordó.

## Lo que no pude medir

- La forma exacta en que FX Replay trata las órdenes pendientes y las posiciones al volver atrás. El punto 0 se pregunta sin suponerlo.
- Los estados que `cuando_vale.estados` toma de VOZ-ENERO-2024.md: el lector en frío no podía abrirlo.

## Exposiciones

La fila del 2026-12-25 en `HOLDOUT-EXPOSICIONES.md`: lo que leen los `make check` y las ocho fechas que imprimió la sesión (§1). Aparte, el
diagnóstico sin rama DIA-2026-12-24-DEUDAS vio, al leer ficheros permitidos por `LECTURA.md`, fechas de un mes con días reservados y las dos frases
que marcan un tramo no citable de v6; no copió nada, y el consultor decide que no es una exposición. En esta rama no ha llegado nada del trader.

## Negativas de la guardia

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 01:58 | la sesión | `cat docs/runbooks/LECTURA.md` y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | Read, y `date` en su llamada |
| ~01:59 | la sesión | `wc`, `tail … \| xxd`, un `awk` y dos `grep`, encadenados | `xxd` es una ejecución y lleva otra orden delante | Se renunció a `xxd`; el resto, por separado |
| ~02:00 | la sesión | `git add` y `uv run botsito knowledge validate`, encadenados | `botsito` lleva otra orden delante | Cada uno en su llamada |
| ~02:03 | el auditor | Un bucle `for c in …` con `git show` | El bucle fija `c`, que no está en `NOMBRES_DE_ENTORNO` | Las órdenes escritas una a una |
| ~02:03 | el auditor | `git tag --points-at main`, con otras de lectura | `git tag` cambia referencias | Renunció; el tag lo comprobó la sesión (§1) |
| ~02:03 | el auditor | `grep -c $'\r'` | El argumento se construye al ejecutarse | `git ls-files --eol` |
| ~02:06 | el auditor | Tres `grep` y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | `date` en su llamada; repitió dos de los `grep` |
| 02:52 | la sesión | `git diff --stat` de dos copias, un `grep` y `nproc`, encadenados | `nproc` es una ejecución y lleva otra orden delante | Se renunció a `nproc` |
| 02:52 | la sesión | Lo mismo, con `date -r` al final | `date` es una ejecución y lleva otra orden delante | Sin `date`, que fue en su llamada |

## Estado

PARADA 1 (2026-12-25): la base, la 0.0 y la fase 0, hechas. El yaml, las frases y ADR-0105 no se han tocado: esperan la respuesta.
