# ENMIENDA-RESPUESTAS-NASDAQ · Las respuestas de Aleks sobre el vídeo y el libro entran en la regla antes de abrir nada

> Informe de la rama `trabajo/enmienda-respuestas-nasdaq`, EN CURSO: la base, la fase 0 y la PARADA 1, que
> espera respuesta. Lo que hay que contestar está en «Lo que necesito que decidas».

Rama `trabajo/enmienda-respuestas-nasdaq`, abierta el 2026-12-25 desde `main` en dd396785 (el commit de
estado sobre el merge c0b895eb del tag `stable/F40u-conectores-y-decimales`). Encargo:
`docs/encargos/trabajo-enmienda-respuestas-nasdaq.md`, recibido hacia las 01:57 de Lima. Tramo: R4.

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
| ~11:23 | el segundo lector | `cd`, un `sed -n` de VOZ-ENERO-2024.md y `date`, encadenados | `date` es una ejecución y lleva otra orden delante | `date` en su llamada, y el tramo con Read |
| ~11:35 | la sesión | Un `sed -i` que añadía una línea a este informe, con otras órdenes detrás | Ese programa de `sed` no está entre los admitidos | Un guion escrito con Write, en su llamada, como propone la guardia |

## Respuesta del consultor a la PARADA 1 (2026-12-25), tal cual

> RESPUESTA A LA PARADA 1 de trabajo/enmienda-respuestas-nasdaq (2026-12-25), del consultor. Las respuestas 0 a 13 son de Aleks, dadas en el chat con el consultor; al pegar esto aprueba además los textos de los ANEXOS A y B y todo el ANEXO D.
>
> Bien parado. Aplica esto y sigue el recorrido del encargo desde su paso 3. Los ANEXOS A y B de aquí sustituyen enteros a los del encargo; el C y el D lo completan. Copia esta respuesta tal cual al final del encargo y en el informe.
>
> ================ 1. LO QUE CONTESTÓ ALEKS, el 2026-12-25 ================
>
> La letra es la opción del informe, «Lo que necesito que decidas». De 10:44 a 10:49, hora de Lima.
>
> 0. (i) a, sigue siendo solo para dibujar · (ii) b, ya no lo es · (iii) b, ya no lo es · y la última pregunta, b: reponer la que la plataforma quitó no es «tocar otra».
> 1. a. Es el mismo día: cuenta el del gráfico en que la repite.
> 2. b. Se compara todo lo grabado, también la pasada que dejó.
> 3. b. Cuenta la hora en que pone la orden.
> 4. La primera, b: cada una repite a una sola. La segunda, a: la repite igual, aunque él diga que era otra idea.
> 5. La primera, b, otra regla: manda la que sale después en el vídeo. La segunda, b: también cuenta que sea dudosa por otra cosa. La de lados distintos se queda como estaba, la que sale antes.
> 6. b. Casa primero la llenada.
> 7. a. Los confirma todos otro lector.
> 8. a. Han visto lo mismo.
> 9. a. El libro trae dos, una por fila.
> 10. a. Es una fila sin grabar.
> 11. a. El vídeo enseña su hora.
> 12. La primera, a: la fila toma el estado que salga. La segunda, b: solo se dice.
> 13. (i) a, pueden casar · (ii) b, es una operación sin fila · (iii) b, agosto está recorrido en parte.
>
> Y tres más que salieron al escribir esto, contestadas a las 11:15, sin recomendación y sin decirle qué cambia:
> - cerrar. Cerrar a mano una operación que se reabrió al volver atrás, o moverle el stop, ¿es lo mismo que cambiar una orden, para saber si se gasta el día? Sí · no, una operación abierta no es una orden. → Sí.
> - vídeo de otro mes. El libro de julio no trae filas de agosto, pero su vídeo sigue y enseña el 1 de agosto. ¿Está agosto recorrido en parte? Sí, igual · no, solo cuentan las filas del libro. → No, solo las filas del libro.
> - fila de medianoche. Una operación del 31 de julio a las 23:59 queda en el libro a las 00:00:10 del 1 de agosto. ¿Hace esa fila que agosto esté recorrido en parte? Sí · no, porque es la operación de julio. → No.
>
> LO QUE SE SABÍA AL CONTESTAR, para ADR-0105:
> - Antes de contestar no había visto nada, y no abrió el informe del lector: lo pasó al consultor sin abrirlo.
> - Contestó a unas preguntas reescritas por el consultor en lenguaje llano, con los ejemplos y las opciones del informe, sin recomendación y sin decirle qué cambia con cada una.
> - En la 5, cuando eligió «otra regla», el consultor le ofreció cuatro: la última, la más parecida, ninguna, u otra que dijera él. En la 9 preguntó si las dos filas son idénticas, y se le dijo que sí.
> - En la 13 (iii) el consultor le avisó, antes de cerrarla, de que chocaba con la última línea de F10, que él había aprobado el 22-dic, y le preguntó cuál valía. Contestó que la de hoy. No se le dijo qué cambia.
> - El consultor leyó el informe del lector después de recibir todas las respuestas, así que sabe qué le hace a un mes cada opción. No propuso cambiar ninguna. El ANEXO D, del 24 al 36 menos el 26 y el 34, lo escribió o lo cerró después de leerlo: donde el yaml ya decía algo, aplica su letra, y ADR-0105 lo dice así.
>
> ================ 2. LAS DEL CONSULTOR, 14 a 21: opción (a) en todas ================
>
> 14. Las cinco entran en el ANEXO D (19 a 23).
> 15 y 16. El ANEXO E trae las preguntas con sus opciones, y dice qué eran «vela» y «4».
> 17. El contrato se amplía con docs/validation/HUSO-LIBRO-NAS100.md, solo para un recuadro junto a su §9: la parte de F5 del salto está contestada desde el 2026-12-24 («no se aplica»), y manda F5. El cuerpo no se toca.
> 18. La deuda 120 dice además que el comando, sin vía y con comisión a la vista, ni la resta ni avisa; y que hasta programarlo no se lanza ni el freno ni la lectura en ese caso.
> 19 y 20. En el ANEXO B: «Quién las usa», la línea del ADR del huso, que sale, y la nota de F8.
> 21. En el ANEXO B, F14: antes del freno se mira y se apunta siempre.
>
> De tus hallazgos:
> - El 11 del lector (cómo se cuentan dos filas iguales, y si el mes vale): de acuerdo contigo, no se contradicen. Va dicho en el ANEXO D, 32.
> - El «lo» repetido de meses.condicion y el orden de misma_apuesta quedan corregidos en el ANEXO A, porque el yaml se toca igual.
> - Lo de DIA-2026-12-24-DEUDAS: queda como decisión del consultor, dicha así.
> - Las dos faltas (las ocho fechas impresas y el grep sobre la hoja de ruta entera): bien declaradas. Van también a tu fila de ERRORES-RECURRENTES.md, con la forma correcta de cada una.
> - El informe del lector no se pega en el repo: el consultor lo guarda. El informe de la rama dice que existe y por qué no está.
>
> ================ 3. CÓMO SIGUE ================
>
> a) La afirmación 2 de la 0.0 cambia: aplicado el ANEXO A de aquí al yaml de main, su sha256 es b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c, con LF. Compruébalo en una copia antes de tocar nada, con los dos ficheros de tests.
> b) Un lector nuevo, que no sea el de antes ni haya visto esta respuesta, lee el yaml y las frases nuevos enteros, ANTES del commit de la enmienda. Lo que encuentre se contrasta y se apunta. No es PARADA que quede otro caso sin decidir: va al informe, en «Casos que siguen sin decidir», con su ejemplo y sus opciones y sin decir qué le hacen a un mes, y Aleks los contesta por lectura.caso_no_previsto y F1 antes de que se abra ningún vídeo. Sí es PARADA una sola cosa: que dos textos digan lo contrario para el mismo caso y no se sepa cuál manda.
> c) ADR-0105, D3.a: la tabla lleva las preguntas y las opciones del ANEXO E, y las 0 a 13 del informe y las tres últimas del apartado 1, con su respuesta. D3.b, con el apartado 1 de aquí. D3.c, con el ANEXO D entero, del 1 al 38. Y dice que en dos, los minutos en que FTMO está cerrado y F17, el consultor recomendó que sí.
> d) REGLAS_NUEVAS de tests/unit/test_premisa_nasdaq.py, con una frase también por cada cambio nuevo del ANEXO A.
> e) DEUDA 124: ese programa tiene que cumplir ADR-0105, y lo que hoy tiene escrito fuera del repo sigue la regla de antes en el orden de las llenadas del otro lado, en cuál manda en una apuesta y en lo que se compara cuando el mes se empieza de nuevo.
> f) El revisor, con los alcances del encargo y uno más: que ninguna de las respuestas del apartado 1 falte ni diga otra cosa en el yaml o en las frases.
> Lo demás del encargo no cambia. Nunca cierres.
>
> ================ ANEXO A · EL YAML, entero (sustituye al del encargo) ================
> Los números de línea son los de main. Cada bloque sustituye entero a lo que nombra.
>
> --- main, líneas 3 a 5, pasa a ser:
> # la rama trabajo/adr-premisa-nasdaq y al pegar las cuatro enmiendas del consultor, hechas antes de que
> # llegue ningún libro (las versiones anteriores son las de 731a3ddf, 3dd0ff3a, 6556d0e6 y 2f789e72; la
> # tercera enmienda es la de ADR-0103, con el tercer recuadro de ADR-0102, y la cuarta, la de ADR-0105). Lo ya pre-registrado no se
> --- main, línea 25, pasa a ser:
>   condicion: ninguno operado antes por el trader en NAS100, ni recorrido en el replay de NAS100, entero o en parte y para lo que sea, fuera de la única pasada en que hace el mes, que es la que graba; volver atrás en ella solo para dibujar, o solo para repetir ese mismo día del gráfico, aunque se vuelva desde otro día, una orden que se ve rechazada, del mismo lado y con la entrada y el stop a cuando_vale tolerancia_entrada_puntos_del_indice o menos, aunque cambie el tamaño y si se leen los tres datos de las dos, sigue siendo esa única pasada; en las dos vale volver a poner igual, del mismo lado y con la entrada y el stop a esa misma tolerancia, una orden pendiente que la plataforma quitó al volver atrás, y ya no lo es si, antes de que el replay alcance otra vez el punto del que volvió, se pone cualquier otra, se quita o se cambia una, o se cierra o se le mueve el stop a una operación que se reabrió; cualquier otra vuelta atrás, también la de empezar de nuevo un mes que ya estaba grabando, no lo es, y se trata como una declaracion_tardia que lo reconoce y no como ya_operado_o_recorrido_en_nas100, la diga él, cuando sea, o la enseñe el vídeo; si el vídeo enseña que lo operó o lo recorrió fuera de ella y no lo dice él, se trata también como una declaracion_tardia que lo reconoce; las filas de este mes que trae el libro de otro mes de la lista dicen que está recorrido en parte, salvo la que casa a la medianoche, por cuando_vale una_a_una, con una operación de aquel mes; lo que de este mes enseñe solo el vídeo de otro no cuenta; la orden de prueba rechazada del 2026-12-21 no cuenta
> --- main, línea 57, pasa a ser:
>   deja_entradas_sin_tomar: un mes en que, según él o según el vídeo, no tomó, quitó o borró más de una entrada que daba por válida, por cómo iba a acabar o para no afectar al muestreo, o no sabe cuántas, es no válida; una sola se dice y no anula; una entrada que se borró al volver atrás cuenta como borrada, fuera cual fuera el motivo, si no se volvió a poner ese mismo día y del mismo lado; volver a ponerla con otra entrada u otro stop es repetirla, también si él dice que era otra idea, y cada una que se pone repite a una sola de las borradas; no cuenta la que se sabe que se llenó, a qué hora y de qué lado
> --- main, línea 64, pasa a ser:
>   usa_solo: [la fecha, la dirección, la entrada, el stop inicial, y la salida solo en reabiertas]
>   reabiertas: a una operación cerrada que la plataforma dejó otra vez abierta al volver atrás se le compara además la salida del vídeo con la del libro, la última que se ve, y casa si el precio está a tolerancia_entrada_puntos_del_indice o menos y el instante dentro de margen_de_hora contado contra dateEnd, y aquí sí vale el aviso de cierre; la compara quien no es Aleks, solo se dice cuántas no casan y cuántas no se pudieron leer, sin decir cómo acabó ninguna, y la fila se queda como estaba
> --- main, línea 67, pasa a ser:
>   una_a_una: cada operación del vídeo casa con una sola fila de su día y su dirección, y cada fila con una sola operación; si caben varios repartos, el de menos distancia total en hora, decidido antes de mirar la entrada; la que en su día no tiene ninguna fila libre de su dirección dentro de margen_de_hora puede casar con una fila de su dirección del día de antes o del de después que esté dentro de margen_de_hora, y entonces cuenta en el día de esa fila, también en sin_fila; si esa fila es de otro mes, sigue fuera de todo y la operación no se queda sin fila
> --- main, línea 79, pasa a ser:
>   dudosas: una COINCIDE o una ENTRADA DESVIADA dudosa la vuelve a mirar antes otro lector, que no sabe por qué se le pide; si la lee sin duda y sale COINCIDE o ENTRADA DESVIADA, queda con ese estado, y si no, va a sin comprobar; una APARECE o una CONTRADICE dudosa va a sin comprobar, y la segunda se cuenta además aparte; una NO APARECE dudosa cuenta como NO APARECE; una operación que no se sabe si se llenó se cuenta aparte
> --- main, línea 81, pasa a ser:
>     sin_fila: ninguna operación que la voz dé por llenada o que se vea llenada en el vídeo queda sin fila; una orden cancelada, rechazada o no llenada no es una operación y se cuenta aparte; una llenada que no se puede situar por hora o por dirección se cuenta aparte y no anula, mientras no pasen del 10 % de las filas del mes; la llenada que no se apuntó antes de abrir el libro y aparece al volver al vídeo, si no tiene fila, solo se dice y no cuenta aquí; si en un mismo día, el de dateStart en registro huso_operativa, el vídeo o la voz dan con seguridad más operaciones distintas y llenadas que las que trae el libro, faltan filas y el mes es no válida, aunque no se lea la hora de las que faltan; antes se pide otra exportación, si no se había pedido ya, con las reglas de si_el_comando_para.si_sigue_es_del_libro
> --- main, líneas 107 a 109, pasa a ser:
>   sin_llenar: una fila sin salida ni resultado en USD, vacíos o iguales a 0, es una orden que no se llenó, salvo que el vídeo, la voz o el propio libro la den por llenada; queda fuera de todo, también de la regla del día, y contada aparte, y la rama de entrada declara cuántas hay; las que ni el vídeo ni la voz den por canceladas, rechazadas o no llenadas se cuentan además como sin comprobar, solo para este límite y sin entrar en las filas del mes de cuando_vale, y si pasan del 10 % de las filas del mes, contando las sin llenar, el mes es no válida; la llenada y sin salida, también la que trae resultado, es una posición que sigue abierta, y el mes no está terminado hasta que el trader la cierra y vuelve a exportar (remuestreo.mes_sin_terminar); el libro da por llenada una fila sin salida si trae otra llenada con su mismo dateStart, dirección, entrada y stop inicial, salvo que se vea o se diga que esa orden se canceló o se rechazó; esas se declaran además aparte, y si el comando encuentra otra así, para; una fila con salida y sin su instante sigue siendo un error
>   fila_de_otro_mes: una fila cuyo día en registro huso_operativa no es de su mes, o que no trae dateStart, queda fuera de todo y contada aparte, y la rama de entrada declara cuántas hay; de ella solo se mira el día, salvo la hora y la dirección para lo que dice cuando_vale.una_a_una; una fila llenada de su mes en fin de semana o en un día sin velas sigue siendo un error
>   misma_apuesta: las filas de un mes, sin las de sin_llenar, con el mismo dateStart, dirección, entrada y stop inicial (dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar) son una sola operación para todo, salvo medidas.control y medidas.en_dolares, también en cuando_vale y en fuera_maximo, que cuentan operaciones donde dicen filas; en cuando_vale casa con hasta tantas operaciones de su lado como filas tiene, todas dentro de cuando_vale margen_de_hora, si las entradas y los stops que se lean de ellas no difieren entre sí en más de cuando_vale tolerancia_entrada_puntos_del_indice; si le quedan filas libres, casa después, sin pasar en total de ese número y dentro del mismo margen, primero con las llenadas del otro lado que se quedaron sin fila y después con las que no se sabe si se llenaron; cuentan también como una, y manda la más segura; solo al contar, para cuando_vale sin_fila, cuántas operaciones hay en un día, el libro cuenta una por fila llenada y el vídeo, una por cada llenada; su salida es la peor de las de sus filas, la que da menor P, su instante el último y su sitio en el libro el de la primera
> --- main, línea 112, pasa a ser:
>   en_dolares: si las dos formas dan gana y la suma de los resultados en USD de todas las filas llenadas de los meses leídos, también las que salen fuera de la medida, no es mayor que 0, la lectura es no_concluyente; de esa suma se resta antes, en cada fila cuya P pasa de condiciones.spread_puntos_del_indice en valor absoluto, ese spread, más lo que costes_reales reste en ese mes, incluida la comisión de esa fila, por lo que vale un punto en ella, que es su resultado en USD entre su P, sin signo; solo quita un gana, nunca lo da, y de esa suma no se imprime nada más
> --- main, línea 127, pasa a ser:
>   cuando_se_leen: antes de la lectura; si no hay vía para leerlos, Aleks lo escribe antes de lanzarla, y solo entonces se lee sin ellos, restando la comisión, como dice comision, si la plataforma la enseña; si se leyeron y no cubren ningún mes, se lee también, como dice sin_ningun_mes_cubierto; una insuficiente no los necesita
> --- main, línea 129, pasa a ser:
>   cubrir: que el mes cumpla cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml, con sus cifras, sobre los minutos del horario declarado en operativa, en los días de remuestreo.dia_de_mercado y solo en los minutos en que Dukascopy tenga vela; no cuentan los minutos en que US100.cash está cerrado según el horario de cotización que enseñe la plataforma el día en que se leen los costes, y dentro de un hueco ni lo alargan ni lo cortan
> --- main, línea 175, pasa a ser:
>   abiertas_a_las_00_00: para el día que acaba se mira también el saldo tras su último cierre (o el de corte, si no hubo) menos lo que costaría el stop de todas ellas, contra el saldo de corte de ese día; el día siguiente empieza con ese saldo sin restar los stops; la que abre a las 00:00:00 en punto cuenta entre ellas
>
> ================ ANEXO B · LAS FRASES, entero (sustituye al del encargo) ================
> Además, sale la línea «El ADR del huso que nombra F8 no existe todavía: es el de la rama siguiente.», y sale la nota PENDIENTE del salto, detrás de F5. F18 va delante de «## Sobre el libro» y F17 al final. Las líneas se pueden repartir de otra forma, sin cambiar una palabra.
>
> **Qué son.** Decisiones pequeñas de Aleks sobre cosas que `docs/plan/PREMISA-NASDAQ.yaml` no dice, por
> la vía que el propio yaml prevé: `lectura.caso_no_previsto` deja que Aleks decida por escrito lo que
> falte, si lo hace antes de que nadie lea ninguna cifra de R. Las aprobó el 2026-12-22, al pegar el
> encargo de `trabajo/enmienda-premisa-nasdaq` (D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23,
> al pegar la orden de cierre; F17, F18 y los cambios de F3, F5, F10, F11, F13 y F14, el 2026-12-24 y el 2026-12-25, al contestar dos hojas y
> unas preguntas más, y su texto, al pegar el encargo de `trabajo/enmienda-respuestas-nasdaq` y la respuesta a su
> PARADA 1 (ADR-0105). Los nombres en letra de código son claves del yaml.
>
> **Quién las usa.** La rama de entrada de cada mes las cumple y las cita por su número. F13 y F14 las
> cumple la rama que lea los costes de US100.cash; F14 la cumple además, sin historial o antes del freno, quien
> lance el comando.
>
> **F3. Qué es una operación segura, y los empates.**
>
> > Una operación es segura si, antes de ver el libro, se apuntó que se llenó; «con seguridad», en
> > `sin_fila`, es eso. Las que no se sabe si se llenaron no entran en el reparto de `una_a_una`: se casan
> > después, con las filas que queden y solo dentro de `margen_de_hora`, también a la medianoche, como en
> > `una_a_una`, y detrás de las llenadas del otro lado; su fila queda sin comprobar, no es encontrada, NO
> > APARECE ni CONTRADICE, y sigue en el total. En el reparto valen primero los que casan más operaciones;
> > entre esos, el de menos distancia total en minutos; si empatan, el que deja menos operaciones fuera de
> > `margen_de_hora`; después, el que respeta el orden del reloj; y al final, la fila más temprana. Un
> > empate entre operaciones del mismo minuto nunca deja el mes sin decidir: las filas que cambien de
> > estado quedan sin comprobar. Si en todos los repartos empatados queda alguna CONTRADICE que no sea
> > dudosa, se cuenta una, en la más temprana de esas filas. Se nombran, con su número de fila, las
> > apuestas que casaron con más de una orden del vídeo, y las filas del mismo lado, la misma entrada y el
> > mismo stop que entran a un minuto o menos una de otra. Se mira lo que el trader dejó en
> > `operativa.escrito_del_trader`: si eran partes de un mismo riesgo, entran como están; si cada una
> > llevaba el riesgo entero, o a una le falta su fila, el mes es no válida; si el escrito no lo dice, lo
> > decide Aleks antes de leer nada, sin saber si ganaron. Una llenada que se queda sin fila de su lado
> > casa después con una fila libre del otro lado de ese día, solo dentro de `margen_de_hora`, y es
> > CONTRADICE. Una apuesta con más filas que operaciones tiene libres las que le sobran, también si ya
> > casó con alguna, y casa con tantas como le sobren. Lo de la medianoche de `una_a_una` se mira antes
> > que las filas de su lado fuera de `margen_de_hora` y que las del otro lado. Cada intento de una
> > operación borrada al volver atrás y repetida cuenta como una operación, sean dos o más. En
> > `deja_entradas_sin_tomar`, «ese mismo día» es el del gráfico en que estaba la entrada, no el de la
> > grabación ni aquel desde el que se vuelve. En una apuesta que acaba con varias operaciones manda la
> > más segura: antes la que se apuntó que se llenó que la que no se sabe, y entre dos iguales en eso, la
> > que no es dudosa por ninguna otra cosa. Si varias empatan también en eso, se mira de qué lado son las
> > que empatan: si son todas del mismo, manda la que sale la última en el vídeo; si las hay de los dos,
> > la que sale la primera, sea del lado que sea; la apuesta queda con el estado de la que manda. Si el
> > lado que se ve y el que se dice no son el mismo, manda el que se ve.
>
> **F5. Sobre qué filas se cuenta.**
>
> > Las filas cuya hora enseña el vídeo son las encontradas, las CONTRADICE y las NO APARECE. Las de
> > entrada legible son las COINCIDE, las APARECE con entrada legible y las ENTRADA DESVIADA. Una fila sin
> > comprobar no entra en ninguna de las dos cuentas, y sí en el total del mes. Una cuenta con cero filas
> > se da por cumplida. Si en el mes no se leyó ninguna entrada o ningún stop, se dice junto al resultado.
> > Una fila es de una sesión sin grabar o sin voz si a la hora de su entrada no hay vídeo, o si en ese
> > vídeo no se oye al trader en ningún momento. Un hueco del audio, un rato sin texto en un vídeo en el
> > que sí se le oye, no es eso: se cuenta aparte y no suma en el 10 %. Los ratos con vídeo, y si en ellos
> > se oye al trader, se apuntan en `grabacion`, en el fichero del vídeo; si la causa de una fila dice
> > otra cosa, la fila cuenta como sin grabar. Un día sin vídeo es uno de mercado que ningún vídeo enseña,
> > tenga filas o no; y un día cuenta además como sin vídeo si el trader vuelve atrás y, a una hora del
> > gráfico que está en su horario, pone, quita o cambia una orden antes de que el replay alcance otra vez
> > el punto del que volvió; cerrar una operación que se reabrió, o moverle el stop, es cambiar una orden.
> > Si vuelve a otro día, el que se gasta es aquel desde el que vuelve, no aquel en que pone la orden. No
> > lo gasta volver atrás solo para dibujar, ni solo para repetir la orden rechazada, como describe
> > `meses.condicion` las dos cosas, pase el tiempo que pase entre el rechazo y la vuelta. Las filas de un
> > día gastado así suman también en el 10 % de filas sin grabar, y no cambian de estado. Un salto del
> > reloj hacia delante no hace que un día cuente como sin vídeo, pero una fila que no se localiza y cuya
> > hora cae en el trozo saltado es una fila sin grabar. Hay vídeo a la hora de una fila, y el vídeo
> > enseña su hora, aunque en ese momento esté en pantalla otro gráfico y no el de la caja. Un día del que
> > solo hay vídeo de un rato es un día con vídeo.
>
> **F10. Un libro por mes, y una sola exportación más.**
>
> > Cada mes va en su sesión y en su libro. Si empieza el mes de nuevo, con ese libro se compara todo lo
> > grabado de ese mes, también lo del intento que dejó. Vale el primero que entrega; otro que nadie pidió
> > no se abre y se apunta. Solo se pide otra exportación por mes, y antes se miran todas las causas. Una
> > llenada sin fila también es causa para pedirla. Volver a exportar porque quedaba una posición abierta
> > es terminar el mes, y no gasta esa. Unas filas sueltas de otro mes de la lista quieren decir que ese
> > otro mes está recorrido en parte, como dice `meses.condicion`, y se sigue el yaml: si ese mes no ha
> > empezado, `meses.ya_operado_o_recorrido_en_nas100`, y si ya empezó, `meses.declaracion_tardia`. Una
> > llenada que el vídeo de un mes enseña en un día de otro, y que no tiene fila en el libro, cuenta en
> > `sin_fila` como las demás.
>
> **F11. Cómo se apunta y qué se publica.**
>
> > La hora, el lado, la entrada y el stop se apuntan parando el vídeo en la entrada, antes de ver cómo
> > acaba, y se cierran con su sha256 antes de abrir el libro. Un CONTRADICE que decide el mes lo confirma
> > otro lector que no sabe que lo decide; si deciden entre varios, se confirman todos. Si no ve lo mismo,
> > es dudosa, y va a sin comprobar. Ve lo mismo si lee el mismo lado y la misma entrada, a la tolerancia
> > o menos, y no consigue leer la hora; si la lee, tiene que ser también la misma, dentro de
> > `margen_de_hora`, y del mismo día. Si ninguno de los dos puede leer la entrada, basta el lado, con esa
> > misma regla para la hora, también si el otro lector no la lee. A ese lector se le mezclan operaciones
> > de relleno; vale el primero que lea, aunque lea mal alguna de relleno, y se dice cuántas leyó mal. Ese
> > lector no es ninguno de los que apuntaron el dato. El relleno, que valga el primero que lea y que no
> > sea ninguno de los que apuntaron valen también para el otro lector de `cuando_vale.dudosas`; el estado
> > lo da esa clave, y si no lee la hora, se usa la del primero. Si se ve que una orden se canceló, manda
> > lo que se ve. Una fila llenada cuya orden se ve sin llenar es NO APARECE. Al repo va solo el número de
> > fila, el estado y la causa. La declaración se commitea antes de lanzar el comando, y la salida del
> > freno va entera al informe, con sus sha256. Antes de la lectura, el revisor compara con git que nada
> > de un mes que entró en el freno cambió.
>
> **F13. El spread.**
>
> > El spread de un mes es la mediana, con un voto por minuto, del spread mediano de los ticks de cada
> > minuto, las dos por rango más cercano, como `mediana` de docs/plan/F17-HISTORIAL.yaml. La mediana y
> > `cubrir` usan los mismos minutos: los del horario declarado, en días de mercado, con vela de Dukascopy
> > y con US100.cash abierto, como dice `costes_reales.cubrir`. Un minuto sin vela de Dukascopy dentro de
> > un hueco ni lo alarga ni lo corta, y un hueco no pasa de un día a otro. Se leen siempre los cuatro
> > meses de `meses.lista`, se midan o no; si no cubre ninguno, los tres últimos meses completos antes de
> > leer el historial que el programa dé por no reservados, nombrados por escrito antes de pedir el primer
> > tick; ninguno más. El horario es el del primer mes comprobado, para todos. Los costes se leen antes de
> > la lectura, y el freno no espera por ellos; si no se puede, Aleks escribe que no hay vía antes de
> > lanzarla. Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes
> > desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.
>
> **F14. La comisión.**
>
> > La comisión de US100.cash es la que enseñe la plataforma el día en que se lean los costes, para todos
> > los meses, y se dice. Si la ficha no enseña ninguna línea de comisión, se apunta «no aparece» y en las
> > cuentas es 0. Si no hay vía para leer el historial y la plataforma sí enseña la comisión, se resta
> > igual, la que enseñe el día en que Aleks escribe que no hay vía. Antes del freno se mira siempre si la
> > plataforma la enseña, y se apunta con su día; si no es 0, es un coste que se conoce: se programa antes
> > y se resta también en él. Si no es 0, la fórmula de `costes_reales.comision` se programa entonces,
> > antes de la lectura o, si los costes llegan después de un «gana, PROVISIONAL», como dice
> > `mientras_no_este_leido`.
>
> La nota de F8:
>
> NOTA del 2026-12-23 (`trabajo/huso-libro-nas100`; no cambia la frase): el ADR del huso ya existe: es
> ADR-0104. La comprobación la hace `scripts/velas_nas100.py precios`, que dice sí o no y, si es no, dice también qué regla falla
> (entrada, salida o stop) y en cuántas filas; eso lo aprobó Aleks en el encargo de esa rama. Las filas
> sin llenar no entran.
>
> ## Sobre cómo se lee el vídeo
>
> **F18. Quién lee, y cómo se vuelve al vídeo.**
>
> > La hora, el lado, la entrada y el stop los leen dos lectores por separado, solo con las imágenes. Si
> > no coinciden, miran la imagen de al lado. Si siguen sin coincidir en la hora, se prueba la forma
> > siguiente de `margen_de_hora`; en otro dato, ese dato queda sin leer en la imagen. Si la hora, o que
> > se llenó, sale solo de la voz, la sesión lo lee en la transcripción, solo el trozo de la entrada y sin
> > leer cómo acaba. Con el libro abierto, la hoja cerrada no se cambia. Aparte de lo que vuelve a mirar
> > otro lector y de `cuando_vale.reabiertas`, se vuelve al vídeo para dos cosas, las filas sin pareja y
> > la segunda pasada de F6, y solo a instantes que localice la voz o una hora del gráfico apuntada antes
> > de abrir el libro. Puede volver cualquiera y las veces que haga falta; cada vuelta se apunta, también
> > la que no encuentra nada, y lo ya apuntado no se cambia. Si al volver aparece una llenada que no
> > estaba apuntada y casa con una fila sin pareja, la fila toma el estado que salga; si no tiene fila,
> > solo se dice, y no cuenta en `sin_fila`. Una fila que no se localiza es NO APARECE si el vídeo enseña
> > su hora, y si no, queda sin comprobar, como no localizada; se dice cuántas hay de estas.
>
> ## Sobre lo que dice el resultado
>
> **F17. Qué dice cada palabra, y qué no dice.**
>
> > Vale salga lo que salga, y no cambia ninguna regla. (1) La cifra es la media por operación: cada una
> > pesa lo mismo, tenga el stop que tenga y caiga en el día que caiga. (2) El percentil sale de repetir
> > el cálculo muchas veces barajando los días, y es el resultado que solo ese tanto por ciento de las
> > veces queda por debajo. El 5 % es el margen que se pidió, no una garantía: baraja días y no meses,
> > habla de los meses de 2024 que se leyeron y no mide cuánto cambia la estrategia de un mes a otro. (3)
> > EURUSD fue la primera vez que se midió si el trader gana con costes, y no salió «gana». El NAS100 es
> > la segunda. El intento, si lo hay, será la tercera y la última. Se cuentan siempre juntas, y ninguna
> > borra a otra. La frase del ADR-0103 sobre las dos medidas se escribe igual, junto a la lectura del
> > intento. (4) «No concluyente» quiere decir que con estos meses no se sabe; no es «no gana» ni «casi
> > gana». Se dan los dos percentiles y la causa que imprime el comando. Lo cerca que quedó no se cita
> > como motivo. Si se gasta el intento con meses nuevos, es por ADR-0103, punto 4, y no porque quedara
> > cerca. No se escribe que con más meses saldría. (5) «Sigue» solo quiere decir que no se cumplió todo
> > lo que hace falta para parar. No se cita como señal ni adelanta ningún gasto. Si el freno para, se
> > escribe «no gana, por el freno, con dos meses». (6) Si el freno no se llegó a mirar, el informe dice
> > por qué, y un «gana» vale igual: el freno solo puede quitar, y el listón no se bajó por tenerlo. Si se
> > miró, junto a la media final se escribe que pasó por un freno y que no está corregida por eso. (7) La
> > cifra es del trader, operando a mano en un replay. No dice que el bot vaya a repetirla, y no trae ni
> > deslizamiento ni swap. Las tres cosas se escriben junto a un «gana».
>
> ================ ANEXO D · LO QUE AÑADE EL CONSULTOR (sigue al del encargo; Aleks lo aprueba al pegar esto) ================
>
> El punto 1 del encargo cambia: donde dice «sin tocar ninguna otra», valen el 24 y el 25.
>
> 19. Volver atrás solo para dibujar sigue siendo la única pasada. Lo contestó Aleks en la 1 de la hoja 8, y faltaba decirlo aquí.
> 20. No cuenta como borrada la entrada que se sabe que se llenó, a qué hora y de qué lado.
> 21. En una reabierta vale el aviso de cierre para saber cuándo se cerró.
> 22. Si los dos lectores no coinciden, miran la imagen de al lado; si siguen sin coincidir, en la hora se prueba la forma siguiente de leerla, y en otro dato, queda sin leer.
> 23. Si el que vuelve a mirar una dudosa no lee la hora, se usa la del primero.
> 24. Volver a poner «igual» una orden que la plataforma quitó es del mismo lado y con la entrada y el stop a 1,5 puntos o menos.
> 25. Lo que vale al volver para dibujar vale también al volver para repetir una rechazada, y lo que no vale, tampoco.
> 26. (Contestada por Aleks: «cerrar», apartado 1.)
> 27. «Más segura» se mira en este orden: primero, la que se apuntó que se llenó; después, la que no es dudosa por ninguna otra cosa.
> 28. «La última del vídeo» vale cuando todas las que empatan son del mismo lado. Si empatan de los dos lados, vale lo que Aleks contestó el 24-dic: la primera de todas ellas.
> 29. Una operación que no se sabe si se llenó casa la última, también a la medianoche.
> 30. Al confirmar un CONTRADICE sin entrada legible, la hora se mira igual que en los demás: si el otro lector no la lee, basta el lado.
> 31. Si aparece al volver al vídeo una operación sin fila, no cuenta en sin_fila, pero se dice.
> 32. medidas.misma_apuesta dice cómo se cuentan las filas iguales, y F3 dice si el mes vale: no se contradicen.
> 33. Solo para la cuenta de operaciones de un día, en sin_fila, una apuesta cuenta en el libro por sus filas llenadas, y en el vídeo por cada llenada; en todo lo demás sigue siendo una.
> 34. Cuando las filas del libro de un mes dicen que otro está recorrido en parte, a ese otro se le aplica lo que ya dice el yaml: si no ha empezado, ya_operado_o_recorrido_en_nas100; si ya empezó, declaracion_tardia.
> 35. Lo del trozo saltado vale para una fila que no se localiza; la que sí se encuentra se queda con su estado. «Sin grabar» es la misma cuenta que la de una fila sin vídeo a su hora.
> 36. Para saber si volver atrás gasta el día, cuenta la hora del gráfico en que pone, quita o cambia la orden, en el horario que declaró.
> 37. Antes del freno se mira siempre si la plataforma enseña comisión, y se apunta con su día.
> 38. F14 la cumple también, sin historial o antes del freno, quien lance el comando.
>
> ================ ANEXO E · LAS PREGUNTAS Y SUS OPCIONES, para la tabla de ADR-0105 ================
>
> En las dos hojas, algunas opciones llevaban a la vista la marca [enmienda] o [programa], que solo decía que pedían cambiar la regla fija o el programa.
>
> HOJA 8 (2026-12-24, de 11:49 a 11:56; sin recomendación):
> - salto. En su horario, el reloj avanza más de una hora y ese rato no se ve. ¿Cuenta como día sin vídeo? Se aplica · solo dentro de una misma grabación · no se aplica. → No se aplica.
> - vela. Si en «salto» la respuesta es «no se aplica», se escribe «no toca». Si no: el gráfico avanza más de una hora con una sola vela, ¿es un salto? Es un salto · no es un salto. → No toca, por la respuesta anterior.
> - 1. Volvió atrás dentro de lo que grababa. ¿Esa vuelta forma parte de la única pasada? Es la única pasada · no lo es · solo la repetida (sí cuando vuelve solo para dibujar o solo para repetir la orden rechazada). → Solo la repetida.
> - 2. Una operación se llenó, se borró al volver atrás, la repitió ese día del mismo lado y se llenó otra vez. ¿Cuántas son? Dos · una por día, solo al contar cuántas hubo ese día · una, para todo. → Dos.
> - 3. Al volver atrás quedó otra vez abierta una operación ya cerrada. ¿Se compara la salida del vídeo con la del libro? Se mira · no se mira. → Se mira. Y si no coinciden, preguntado en el chat a las 11:55 con tres opciones: solo se dice.
> - 4. Solo si en la 2 se contesta «una»: ¿cuál de los intentos vale? El primero · el último. Si no, «no toca». → No toca, porque en la 2 contestó «dos».
> - 5. Volvió atrás, y no solo para dibujar, no tocó ninguna orden hasta que el replay alcanzó otra vez el punto donde estaba, y después puso, quitó o cambió una. ¿Cuenta como día sin vídeo? Todo el día · hasta alcanzar. → Hasta alcanzar.
> - 6. Un día con vídeo cuenta como sin vídeo por un salto o por volver atrás. ¿Sus operaciones se apuntan como sin grabar? Suman · no suman. → Suman.
> - 7. Al volver atrás se borró una entrada y no la repitió. ¿Entra en la cuenta de las que daba por válidas y no tomó, quitó o borró? (No es este caso si se sabe que se llenó, a qué hora y de qué lado.) Cuenta · no cuenta. → Cuenta.
> - repetida. La plataforma rechazó una orden, y ese día volvió atrás y puso la misma. ¿Cuenta como día sin vídeo? Sí cuenta · no cuenta; y, si quiere, un límite de minutos. → No cuenta, sin límite.
>
> HOJA DE DECISIONES (2026-12-24, 14:19 y 14:20):
> - G, con recomendación del consultor («sí»). ¿Dejan de contar los minutos en que FTMO tiene cerrado el Nasdaq? Sí · no. → Sí.
> - H, con recomendación del consultor («firmarla»). La frase F17, con cuatro puntos. Firmo · no firmo. → La acepta y pide más matices; de ahí salen los siete.
> Las demás, sin recomendación:
> - lado. Se ve una compra y él dice «venta». Manda lo visto · manda lo dicho · ninguno. → Manda lo visto.
> - lectores. Cuántos leen cada operación. Uno · dos. → Dos.
> - escucha. Una hora, o que se llenó, sale solo de la voz. ¿Quién lo da por bueno? Aleks · la sesión. → La sesión.
> - buscar. Con el libro abierto, a qué momentos se vuelve. Solo la voz · la voz o una marca. → La voz o una marca.
> - volver. Quién y cuántas veces. Quien no conoce la fila, una sola vez · cualquiera, las veces que haga falta. → Cualquiera.
> - rato. De un día solo hay vídeo de un rato. Cuenta como grabado · no cuenta. → Cuenta.
> - otro-dia. El otro lector la lee en otro día. Es lo mismo · no es lo mismo. → No es lo mismo.
> - sin-hora. El otro lector lee la misma entrada y no la hora. Es lo mismo · no es lo mismo. → Es lo mismo.
> - cambio-de-lector. El otro lector lee mal alguna de relleno. Vale el primero · vale el primero que lea bien. → Lo dejó al consultor, que aplicó la letra de F11: vale el primero.
> - sin-llenar-sin-ver. Una orden sin llenar que ni se ve ni se dice. ¿Cuenta como fila sin comprobar en los porcentajes? Entran · no entran. → No entran.
> - otro-lado. Cuántas del lado contrario casan con un grupo de filas idénticas. Una sola · tantas como filas. → Tantas como filas.
> - apuesta-a-medias. Un grupo de dos filas ya casó con una. ¿Queda sitio? Tiene una fila libre · no tiene. → Lo dejó al consultor, que aplicó la letra del yaml: tiene una fila libre.
> - medianoche. Se lee 23:59 y el libro pone 00:00:10 del día siguiente. Casa · no casa. → Casa.
> - coincide-dudosa. Una operación dudosa que casa con su fila. Va a sin comprobar · no va. → «Va, pero comprobar», aclarado a las 14:20: antes la vuelve a mirar otro lector.
>
> EN EL CHAT, a las 18:11 del 2026-12-24, sin recomendación:
> - mezcla. Dos filas idénticas de compra; una compra casa y sobra una venta llenada. Contradice · manda la más segura. → Manda la más segura.
> - medianoche entre meses. Se ve a las 23:59 del último día y su fila es ya del mes siguiente. ¿Se da por buena? Sí · no. → Sí.
> - R4. La ficha no enseña ninguna línea de comisión. En las cuentas: «0» · «no aparece». → «0».
> - HC-6. No hay precios guardados y la plataforma enseña la comisión. Se resta · no se resta nada. → Se resta.
> - HC-9. Qué horario se usa para los costes. El que esté escrito el día en que se leen · el del primer mes que se compruebe. → El del primer mes.
>
> EN EL CHAT, a las 20:14 y a las 20:30 del 2026-12-24, sin recomendación:
> - empate, en una mezcla con las dos igual de seguras. La que casa · la que contradice · la primera del vídeo. → La primera del vídeo.
> - día gastado. El martes vuelve al lunes y pone una orden. ¿Qué día se gasta? El de la orden · aquel desde el que volvió · los dos. → Aquel desde el que volvió.
> - otra vuelta. ¿Importa si la vuelta atrás que no vale la dice él o la enseña el vídeo? Da igual · no da igual. → Da igual. Es la que contestó sabiendo qué le pasaría a julio con cada opción.
>
> EN EL CHAT, a la 1:47 del 2026-12-25, sin recomendación:
> - mes de nuevo. Llega al día 10, vuelve al 1 y empieza otra vez. Una vuelta atrás más · un mes que ya había recorrido antes. → Una vuelta atrás más.

## 3. Cómo se aplicó la respuesta a la PARADA 1

### 3.1 · La huella, otra vez (sustituye a la afirmación 2 de la 0.0)

Antes de tocar el repo, en dos copias desechables: aplicados los doce bloques del ANEXO A de la respuesta al yaml de
`main`, el sha256 es `b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c`, con LF: el que da la respuesta.
Con el yaml nuevo y las huellas viejas fallan 381 tests de los dos ficheros, los mismos que en la fase 0; con toda la
enmienda aplicada pasan los 796.

### 3.2 · Punto por punto

| Punto | Qué se hizo |
|---|---|
| 0 a 13, y las tres de las 11:15 | En el yaml y en las frases, con los ANEXOS A y B tal cual; en ADR-0105, cada una con sus opciones y su sitio |
| 14 | Son los puntos 19 a 23 de la lista de ADR-0105 |
| 15 y 16 | La tabla de ADR-0105 lleva el ANEXO E |
| 17 | `contrato.yaml` ampliado, y el recuadro al principio del §9 de `HUSO-LIBRO-NAS100.md` |
| 18 | En la deuda 120, en la entrega |
| 19, 20 y 21 | En las frases: «Quién las usa», la línea del ADR del huso, la nota de F8 y F14 |
| a) | §3.1 |
| b) | §3.3 y §3.4 |
| c) | ADR-0105, hecho con un guion que copia las preguntas, las opciones, las respuestas y los 38 puntos de sus textos; la sesión pone el sitio de cada uno |
| d) | `REGLAS_NUEVAS`: 39 frases de la cuarta enmienda |
| e) | En la deuda 124, en la entrega |
| f) | El revisor, en la entrega |

Las palabras de los ANEXOS A y B se compararon con los ficheros con un guion: ninguna cambia.

### 3.3 · Los lectores nuevos

**No fueron del todo en frío, y la respuesta lo pedía.** Se lanzaron dos, de tipos distintos. A los dos les llegó, sin que la
sesión se lo pasara, un trozo cortado de la respuesta a la PARADA 1: la herramienta adjunta el mensaje reciente a cualquier agente
que se lance. Los dos lo dijeron, y dicen que no lo usaron. Un lector limpio solo se consigue desde otra sesión; no se ha hecho.

Leyeron el yaml y las frases nuevos enteros antes de este commit. Contradicciones que señalaron:

| Qué | Qué se hace |
|---|---|
| `margen_de_hora` deja sin comprobar la fila cuya hora no se lee por las marcas, y F18 la llevaría a NO APARECE (los dos) | Manda el yaml, y está escrito. Lo que queda abierto es el caso 1 |
| `misma_apuesta` junta las filas iguales, y F3 mira si cada una llevaba el riesgo entero (el segundo) | Ya contestado: ADR-0105, punto 32 de lo que añade el consultor |
| `una_a_una` reparte antes de mirar la entrada, y `misma_apuesta` pide que las entradas de sus operaciones se parezcan (el segundo) | A juicio de la sesión no chocan: `misma_apuesta` es la única que deja casar a una apuesta con más de una operación, y esa es su condición; si no se cumple, casa con una. Cuál de las dos, si son del mismo minuto, lo dice F3. **Que lo confirme el consultor** |

Ninguna es de las que piden PARADA: en ninguna quedan dos textos contrarios sin que se sepa cuál manda.

De redacción, sin tocar nada: «débiles» y «APARECE con entrada legible» no se definen; `imprime_sin_lectura` no dice cuándo se
imprime; «si la causa de una fila dice otra cosa» (F5) y «todas dentro de margen_de_hora» (`misma_apuesta`) se leen de dos maneras;
F6 no dice si habla solo de las cinco filas; y F2 no dice qué pasa si la captura no llega y el vídeo ya enseña el spread y la
comisión. «La primera» y «la última» del vídeo son por la grabación: lo dice ADR-0105, punto 17.

**Sus informes no se pegan:** dicen qué le hace a un mes cada lectura. Están fuera del repo, para el consultor.

### 3.4 · Casos que siguen sin decidir

Los contesta Aleks, por `lectura.caso_no_previsto` y F1, antes de que se abra ningún vídeo. No se dice qué le hace a un mes cada
opción. Los ejemplos son inventados.

1. **Se ve la caja y no se puede leer su hora.** (i) Ese día hay dos compras sin pareja en el libro, y una sola caja de compra sin hora:
   (a) las dos filas quedan sin comprobar; (b) solo una; (c) ninguna. (ii) La hora sale solo de la voz y redondeada, «a las tres y
   media»: (a) su fila queda sin comprobar, como cuando fallan las marcas; (b) se trata como una fila que no se localiza.
2. **Cuándo se puede decir que una operación es dudosa.** Se apuntó «venta, 10:12» sin reservas; con el libro abierto, se ve que la
   caja estaba borrosa. (a) Solo vale la duda apuntada antes de abrir el libro; (b) también la que surge después; (c) solo la que
   salga del otro lector.
3. **Vuelve atrás y toca una operación que no se «reabrió».** (i) Tenía una compra abierta que nunca se cerró, vuelve para dibujar y le
   mueve el stop. (ii) Vuelve a repetir una orden rechazada, se llena, y antes de alcanzar el punto del que volvió la cierra a mano o le
   mueve el stop. En cada una: (a) es como cambiar una orden; (b) no lo es.
4. **Vuelve y hace algo más que repetir una sola rechazada.** (i) La repite, se la rechazan otra vez y la pone por tercera vez. (ii) Le
   rechazaron dos y repite las dos en la misma vuelta. (iii) Repite la rechazada y además dibuja la caja. En cada una: (a) sigue siendo la
   única pasada; (b) ya no lo es.
5. **Vuelve atrás y no hace nada.** Se pasa dos velas, vuelve, mira, y ni dibuja ni toca una orden. (a) Es como volver solo para
   dibujar; (b) es cualquier otra vuelta atrás.
6. **Dice que volvió atrás y puso órdenes, y no recuerda qué días.** El vídeo no lo enseña. (a) No se gasta ningún día; (b) se gastan
   tantos como veces diga; (c) solo los que se vean.
7. **Vuelve desde un día que no es del mes.** El replay de julio llega al 1 de agosto, vuelve al 31 de julio y pone una orden. (a) Julio no
   gasta ningún día; (b) gasta el 31.
8. **No hay vídeo a la hora de la fila, pero la caja se ve después.** El vídeo empieza a las 16:00 y enseña la caja de una venta de las
   15:36, que casa con su fila. (a) Tiene el estado que salga y no es una fila sin grabar; (b) tiene ese estado y además es sin grabar;
   (c) queda sin comprobar, como sin grabar.
9. **Se lee la hora de la caja y no el lado.** El libro trae una compra a esa hora. (a) Su fila queda sin comprobar; (b) es NO APARECE.
10. **Él cuenta lo mismo que enseña el vídeo de otro mes.** El vídeo de julio sigue hasta el 1 de agosto, sin filas de agosto, y antes de
    empezar agosto escribe «el día 1 lo vi un rato al acabar julio». (a) No cuenta, porque es lo que enseña ese vídeo; (b) cuenta, porque
    ya lo dice también él.
11. **Vio el mes fuera del replay.** Al entregar abril escribe «miré el gráfico de abril en otra web, sin replay». (a) Se dice y nada más;
    (b) es como haberlo recorrido; (c) el libro no se abre, porque F12 le pide escribir que no lo ha visto.
12. **Han caído dos meses y otro está empezado y sin entregar.** (a) Se espera a que lo termine, con su plazo; (b) no se espera.
13. **Quitó entradas que daba por buenas y no recuerda por qué**, sin volver atrás. (a) Cuentan; (b) no cuentan.
14. **Una entrada sin tomar la dice él, y otra distinta la enseña el vídeo.** (a) Se suman y son dos; (b) cada fuente se cuenta por su lado.
15. **Una apuesta con varias operaciones y una dudosa.** (i) (a) Primero la mira el otro lector y después se elige la que manda; (b) primero
    se elige, y solo se mira esa. (ii) Si la que mandaba no la confirma el otro lector: (a) pasa a mandar otra; (b) la apuesta queda sin
    comprobar.
16. **Los dos lectores no coinciden en si se llenó**, o uno apunta una operación y el otro no. Tras mirar la imagen de al lado, siguen igual.
    (a) Vale como llenada; (b) vale como que no se sabe si se llenó; (c) no se apunta.
17. **Al volver al vídeo aparece una llenada que casa con la fila libre de una apuesta que ya tenía otra.** Para elegir la que manda: (a)
    cuenta como las que se apuntaron antes; (b) va detrás de ellas; (c) no entra.

## Estado

EN CURSO (2026-12-25): contestada la PARADA 1 y aplicada la enmienda. Faltan las deudas, el resto del informe, el revisor y la CI de Linux.
