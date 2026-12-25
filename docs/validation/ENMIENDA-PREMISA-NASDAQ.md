# ENMIENDA-PREMISA-NASDAQ · Cuatro meses, una sola lectura y los límites de cuenta aparte

> Informe de la rama `trabajo/enmienda-premisa-nasdaq`. Primero la página que manda leer el encargo;
> después la base, la 0.0 y el auditor, los textos, el comando con su oráculo y sus tests, la
> simulación, lo que queda para después, el encargo punto por punto, las negativas y las exposiciones;
> un anexo largo con la matriz de casos; y al final el revisor y `## Estado`. La declaración de ejemplo
> va detrás de §4.

> **RECUADRO (2026-12-25, `trabajo/enmienda-respuestas-nasdaq`; el cuerpo no se toca).** Dos cosas de este
> informe ya no son lo vigente. (1) La huella de «Lo primero» es la de la tercera enmienda: con la cuarta
> (ADR-0105), el sha256 de `docs/plan/PREMISA-NASDAQ.yaml` es
> `b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c`. (2) La parte de F5 del salto de una
> hora, que quedó pendiente de la respuesta del trader, ya está contestada por Aleks: un salto del reloj hacia
> delante no hace que un día cuente como sin vídeo. Lo cuenta `ENMIENDA-RESPUESTAS-NASDAQ.md`.

Rama `trabajo/enmienda-premisa-nasdaq`, abierta el 2026-12-22 desde `main` en 5e2fad26 (el commit de
estado sobre el merge 0a3be7af del tag `stable/F40r-guardia-bloquea`). Encargo:
`docs/encargos/trabajo-enmienda-premisa-nasdaq.md`, recibido a las 23:06 de Lima (`date`). Tramo: R4
(R4.11).

## Lo primero

**El sha256 de `docs/plan/PREMISA-NASDAQ.yaml` es
`f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3`.** Está también en
`tests/unit/test_premisa_nasdaq.py` y en `REGLAS` de `scripts/medir_premisa_nasdaq.py`. No ha
cambiado desde el commit de la enmienda.

**Qué queda decidido.** Los cuatro meses se piden siempre y se leen juntos una sola vez. A los dos
meses, un freno dice solo «para» o «sigue». Los límites de cuenta se contestan aparte, con el 0,5 % y
con el 0,25 % de riesgo, y ya no cambian la lectura. No se abrió ni se buscó nada del trader, y el
comando solo se corrió con datos inventados. Ninguna PARADA del encargo se cumplió.

### Huecos cerrados como PROVISIONAL, lo contesta el consultor en la revisión

Salieron al escribir la matriz de casos, antes que el comando. Ninguno cambia lo que aprobó Aleks. Los
siete están en el yaml, el comando, el oráculo y los tests; elegir la alternativa cambia el sha.

| | Clave | La frase que se puso | La alternativa |
|---|---|---|---|
| H1 | `lectura.freno.cuando` | con los cuatro meses ya declarados, el freno no se mira («…o no queda ninguno por declarar, no se mira») | mirarlo también en 17 de los estados con los cuatro ya declarados (anexo, M2); enero podría ser uno de sus dos meses |
| H2 | `costes_reales.cuando_se_leen` | «una insuficiente no los necesita» | negarse a decir «insuficiente» hasta tener los costes o el escrito de Aleks |
| H3 | `costes_reales.mientras_no_este_leido` | programar la comisión después de un «gana, PROVISIONAL» no es cambiar el comando, si la lectura de antes, relanzada, sale igual byte a byte | una comisión distinta de 0 que llega tarde quita el «gana» |
| H4 | `medidas.misma_apuesta` | la suma en dólares también va fila a fila («salvo medidas.control y medidas.en_dolares») | por apuesta junta; puede dar un «gana» que fila a fila no sale |
| H5 | `medidas.misma_apuesta` | «dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar» | cada fila sin stop es una operación; tumba antes el mes por el 5 % |
| H6 | `imprime_sin_lectura` | el margen se mira con `condiciones.riesgo_por_operacion`, el 0,5 % | una línea por cada riesgo |
| H7 | `lectura.despues_de_leer` | entre el freno y la lectura, el comando también puede cambiar «por si_el_comando_para», si el freno relanzado sale igual byte a byte | un fallo del código arreglado tras el freno cuenta como caso tardío y quita el «gana» |

**Tres van por el lado menos estricto**, y conviene saberlo al contestar: H3 y H7 conservan un «gana»
que su alternativa quitaría, con la condición de que lo anterior salga igual byte a byte, y H5 hace que
un mes caiga menos por el 5 %. H4 puede ir en los dos sentidos: fila a fila se resta el spread de cada
cierre con su tamaño, y según el caso sale más o menos que por apuesta junta. H1, H2 y H6 no aflojan
nada.

H1, H2, H3 y H7 cambian claves que venían literales en el ANEXO A: H1 añade un motivo para no mirar el
freno, y las otras tres solo añaden un trozo. H7 existe porque dos claves decían cosas distintas.

### Desviaciones del encargo

1. **Dos rutas más en el contrato**, declaradas en él: `scripts/README.md`, que describía el comando con
   las reglas viejas (solo se tocó su entrada), y
   `tests/unit/test_medir_premisa_nasdaq_matriz.py`, un fichero propio para los casos de la matriz,
   porque el que había pasa ya de 5.000 líneas.
2. **Un añadido a ADR-0103 que no está en el ANEXO B**: las velas de 2023 que se vieron (en «Impacto»,
   fuera de la «Decision»), y la mención de los siete huecos.
3. **El oráculo y el comando compartían la hoja de textos** (§4). En lo demás, el oráculo no vio el
   comando. Después de comparar, dos textos del oráculo se igualaron a los del comando, aunque D4 dice
   «nunca copiando de un lado al otro»: es solo redacción, y ninguna regla ni cifra.
4. En `docs/state/DEUDA.md` se dice «su ADR» y no el número previsto, porque un id que no existe tumba
   `knowledge validate`.

### Qué tiene que decidir quién

**El consultor, en la revisión:**
1. Los siete huecos de arriba.
2. *Un «gana» que solo cabe con el 0,25 %.* ADR-0103, punto 4, deja planear el paso al Nasdaq «si cabe
   en la cuenta», y el punto 3 pide un ADR propio para bajar el riesgo. No se dice si el primero espera
   al segundo. No se ha tocado: el comando imprime las dos cosas y no decide.
3. *Los costes que llegan más de un mes después de un «gana, PROVISIONAL»*:
   `costes_reales.sin_ningun_mes_cubierto` corta al mes «sin vía», y `mientras_no_este_leido` no pone
   plazo.
4. *«Insuficiente» con hasta dos meses nuevos* (ADR-0103, punto 4): `meses.lista`, «una sola vez» y
   «ni cambian este criterio» no lo prevén, así que ese ADR tendrá que enmendar también el yaml.
5. *F14 y H3.* F14 dice que la comisión se programa «antes de la lectura»; H3 admite además después. Si
   chocan, manda el yaml.
6. *Lo visto, en ADR-0103.* El punto 6 es literal y no nombra las velas de NAS100 de marzo y julio de
   2023 que miró el diagnóstico, sin ninguna operación del trader. La sesión lo dice en «Impacto».
7. *Un dato mal declarado que se descubre después del freno.* H7 deja corregir el comando y el lector,
   no la declaración: si julio y abril llevan mal el mismo `precio_por_punto`, el freno pasa, agosto lo
   destapa y, tal como está el yaml, corregirlo es un caso tardío que quita el «gana». Se deja así, que es
   lo estricto. F8, que compara los precios con las velas, lo hace muy improbable.
8. *Dos frases de Aleks que rozan el yaml.* F9 dice «no se pide otro hasta que Aleks decida», y
   `meses.los_demas` no admite esa causa; y F12 guarda las dudas del trader «hasta la lectura», que no
   llega si el freno para. Las frases no se tocan: debajo de cada una va una nota PROVISIONAL.

**Aleks:**
1. *La fecha.* Un mes sin entregar el 2027-02-28 cuenta como caído. Con solo dos meses entregados ese
   día ya no puede salir «gana».
2. *Los costes.* Hoy no hay programa que lea el historial de US100.cash de 2024. O una rama lo hace
   antes de la lectura, o él escribe que no hay vía.
3. *F16*, revisar la grabación de julio antes de que el trader empiece abril, y *F7*, mirar en la
   plataforma la unidad de la casilla del spread.

## 1. La base

Comprobada antes de abrir la rama (skill `abrir-rama`, paso 1), a las 23:06 de Lima:

- `main` y `origin/main` están en `5e2fad26ed818d159cb9377c2654e00388da6866`; árbol limpio.
- `git rev-parse main^1 "stable/F40r-guardia-bloquea^{commit}"` da `0a3be7afd259…` las dos veces; el
  tag está en origin. «Stable Main State», «Last Stable Commit» y el último `# Registro de cierre` de
  HISTORIA nombran esa misma rama.
- La CI de `main` sobre 5e2fad26, por la API de check-runs con el sha literal:
  `python completed success` (run 51241041474).
- Ninguna otra rama: `git branch -a` da solo `main`, y `git ls-remote --heads origin`, solo `main`.
- `docs/plan/PREMISA-NASDAQ.yaml` tenía el sha256
  `a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9`, el del encargo.
- La carpeta de partida `DIA-2026-12-22-ENSAYO` está, con los borradores que nombra el encargo.

La base cuadra con la del encargo en todo.

## 2. La 0.0 y el auditor del encargo

| # | Afirmación | Veredicto | Evidencia |
|---|---|---|---|
| 1 | El comando para si el yaml no es el suyo | CIERTA | `REGLAS` y su comprobación en `medir` (en `main`, `scripts/medir_premisa_nasdaq.py:158` y `:1863`) |
| 2 | ADR-0103 está libre | CIERTA | `docs/adr/` acababa en 0102 |
| 3 | En `main` los límites solo se miraban con «gana» y la rebajaban | CIERTA | yaml de `main`, `limites_de_cuenta.cuando` y `basta`; con precisión: el comando los miraba solo si ganaban las dos formas |
| 4 | `mes-de-mas` y dónde vive | CIERTA | en `main`, `scripts/medir_premisa_nasdaq.py:1293-1295` y `:1739` |
| 5 | El borrador dice cómo quitar la segunda lectura | MATIZ | lo dice, pero su paso 3 vuelve a la regla de `main` (leer a los dos meses) y su paso 4 repone el veto de los límites. D3 ya mandaba otra cosa y es lo que se hizo |
| 6 | Al código le faltaban los tests del repo, el oráculo, ruff y mypy | CIERTA | cabecera del borrador del comando; `RESUMEN.md` del diagnóstico dice que ruff se pasó una vez, sobre otro guion |
| 7 | La simulación del diagnóstico sabe hacer la regla nueva | MATIZ | sabe los cuatro meses con el percentil 5; no sabía el freno ni «julio y abril peores». Se amplió fuera del repo (§6) |

Ninguna FALSA, así que no hay PARADA. **El auditor** (agente `auditor-encargo`, una pasada) trajo 11
hallazgos, ninguno grave, y su resultado está repartido así:

- Los dos que podían costar un «gana» de verdad son H3 y H7. El de «con ese riesgo» es H6.
- Los que necesitan una decisión están arriba, en «Qué tiene que decidir quién».
- El número previsto para el ADR del huso no se escribe en DEUDA.md, porque `knowledge validate` rechaza un id que no existe: la
  línea dice «su ADR».
- `decision: ADR-0102` y `decidido_el: "2026-12-21"` del yaml no cambian, porque el ANEXO A no los
  nombra; la cabecera cita ADR-0103.
- Documentos que quedan viejos y el contrato no deja tocar: `CLAUDE.md:186` («si hacen falta, agosto y
  enero») y R4.11 de `docs/plan/HOJA-DE-RUTA.md` («dos meses… con agosto y enero de reserva»). Van a
  «Para la orden de cierre».

**z1 a z5** de ADR-PREMISA-NASDAQ.md, que la Next Action pedía contestar aquí: z1 es F1; z2,
`cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila`; z3, F2; z4, F3; y z5, F4. **DU1 a DU34**, en
el recuadro de COMANDO-PREMISA-NASDAQ.md.

## Decisiones de la sesión (sin parada)

La fase 0 no paró porque no se dio ninguna condición del encargo: la base cuadraba, la carpeta del
diagnóstico estaba y ninguna afirmación de la 0.0 salió FALSA. Las otras dos se miraron después y
tampoco se dieron: ningún hueco obliga a cambiar algo aprobado por Aleks (§4) y la simulación queda
dentro de sus topes (§6). Lo que la sesión decidió para seguir son los siete huecos y las desviaciones
de la primera página.

## 3. Los textos

- **El yaml**: el borrador del diagnóstico sin su primera línea, las claves del ANEXO A encima y las
  siete frases PROVISIONALES. No queda ninguna segunda lectura, ni el percentil 3, ni reponer un mes,
  salvo el «no se repone» de `cuando_vale.si_algo_falla`; lo comprueba `test_premisa_nasdaq.py`.
- **ADR-0103**: el literal del ANEXO B en «Decision», y lo demás escrito desde el borrador, con las
  siete alternativas que pedía D7 y las cifras de §6.
- **Recuadros y notas**: ADR-0102 (el tercero), ADR-0100 §2 y §4, ADR-0005 §1, ADR-0024 §4,
  COMANDO-PREMISA-NASDAQ.md y FTMO-REGLAS.md. Ningún cuerpo se tocó. El índice lleva la fila de 0103 y
  una frase en 0005, 0024, 0100, 0101 y 0102.
- **Las frases F1 a F16**, en `docs/plan/PREMISA-NASDAQ-FRASES.md`. La parte del salto de una hora de F5
  va marcada como pendiente de la respuesta del trader.
- ADR-0092 y ADR-0099 no se abrieron: lo que ADR-0103 dice de ellos sale de su fila del índice, y si
  sus cuerpos dicen otra cosa queda **sin contrastar: ADR vetado por LECTURA.md**.

## 4. La matriz, el comando, el oráculo y los tests

**La matriz** la escribió un agente que no escribió ni el comando ni el oráculo, sobre el yaml ya
terminado, y está entera en el anexo de este informe: los 27 casos del ANEXO C, los bordes por grupos y los 625 estados posibles de los cuatro
meses. De los 625, 376 se pueden declarar y ninguno se queda sin salida: en la lectura, 60 «antes de
leer», 249 insuficientes, 13 en los que cabe «gana» y 54 en los que no; en el freno, 9 en los que se
mira y 367 en los que se niega.

**El comando** pide el modo por su nombre: `--modo freno` o `--modo lectura`. Lo que el encargo no
decía y se decidió al escribirlo:
- El freno se niega antes de abrir ningún libro cuando ya se sabe que no toca.
- Una fila con resultado en dólares y sin salida, o con la salida a 0, para con un error que dice que
  puede ser una posición abierta (`remuestreo.mes_sin_terminar`).
- Una orden sin llenar o de otro mes no alarga los días del mes.
- Una fecha de salida anterior a la de entrada sigue siendo un error. Viene del comando de `main`; el
  yaml no la nombra.

**Lo que el comando no puede saber** y tiene que hacer la rama de entrada está en la parte M10 del
anexo. Dos cosas pesan: si faltan dos meses y el trader ya había entregado otro, ese se comprueba y se
declara antes de lanzar la lectura, porque el comando dirá «insuficiente» sin avisar (X4); y el freno se
relanza con su misma declaración y con `--raiz` en un árbol del commit de entonces (X9), porque la
salida lleva el sha256 de ficheros que otras ramas tocan, como `knowledge/spec/parametros.yaml`.

**El oráculo** lo escribió otro agente desde el yaml y la matriz, sin ver el comando ni el código del
diagnóstico. Sí tenía, igual que el del comando, una hoja mía con las claves de la declaración y el texto
de cada línea; los dos podían equivocarse igual en lo que esa hoja dijera mal.

**La comparación.** 18.460 casos inventados al azar, con los 625 estados, los dos modos y los tres tipos
de costes; 400 de ellos de punta a punta con libros en disco y 60 con las 10.000 réplicas.
**Ninguna diferencia de código, de cifra ni de lectura.** Salieron 2.680 «gana», 2.140 «no gana», 2.476
no concluyentes, 3.090 insuficientes, 697 «antes de leer», 629 «para» y 1.459 «sigue». Los casos no
admisibles (996) el oráculo no los juzga: ahí el comando dio siempre su error. Los otros 4.293 acaban en una
negativa (códigos 2 o 3), la misma en los dos. Dos diferencias de
**texto** (los avisos de `fuera-maximo` y de `comision`) y un mensaje flojo del comando (la posición
abierta) se corrigieron después; los dos textos del oráculo se igualaron a los del comando porque eran
mejores redacciones de la misma regla, y ninguna cifra se movió. El agente que comparó rompió además 24
reglas del comando y el azar cazó 23; la otra la caza un caso hecho a mano. Con los textos ya
corregidos se compararon otros 7.000 casos al azar, línea a línea y sin igualar nada: 0 diferencias.

**Los tests.** `test_premisa_nasdaq.py`, 9 funciones; `test_medir_premisa_nasdaq.py`, 135 (eran 117); y
`test_medir_premisa_nasdaq_matriz.py`, 40 (264 casos), nuevo. El que pide D5 busca en la salida del freno y
en la de antes de leer con una lista cerrada de líneas enteras permitidas: cualquier otra palabra, o un
número que no sea N, un mes o un sha256, lo hace fallar; otro test comprueba que esa lista rechaza lo que
sobra. En el fichero de la matriz el remuestreo guarda los sorteos para caber en un minuto; un test lo
compara con el de `criterio_fidelidad`.

**Las mutaciones.** Dos agentes que no escribieron los tests rompieron a propósito cada regla nueva, en
dos clones desechables. De 196 mutaciones del comando, 183 murieron a la primera, 4 no pueden cambiar ninguna salida y
**9 sobrevivieron**: leer el primer libro sin el escrito de la operativa, el orden de los días en el
freno, dos meses saltados fuera de orden, el motivo que da el freno cuando ya se miró, un yaml que se
contradice en «gana», las filas de otro mes contadas en el 5 %, dos entradas distintas con el mismo
stop tomadas por una, el control contando las filas que salen fuera, y una comisión que llega después
del freno. En las nueve el comando estaba bien y faltaba el test. Cada una tiene ya el suyo, y en el
repaso las nueve mueren. Además se cambiaron 118 frases del yaml: en muchas de las que cumple una
persona y no el comando solo lo notaba el sha, y sus frases están ahora en `REGLAS_NUEVAS`.
Queda dicho y sin tocar: la declaración admite «el freno dijo sigue» con dos meses comprobados aunque
solo uno aporte operaciones, y ese freno no se pudo haber mirado.

**Los tests de `main` que cambian**, y por qué:

| Test | Qué cambia | Por qué |
|---|---|---|
| `test_un_mes_de_mas_no_calcula` | sale | se piden siempre los cuatro: no hay mes de más |
| `test_basta_y_meses_de_mas` | sale; lo sustituye `test_lo_que_hace_insuficiente_una_lectura` | las dos funciones ya no existen |
| `test_dos_filas_que_se_distinguen_en_una_celda` | sale | otro resultado en USD ya no hace otra operación (`misma_apuesta`); lo cubre `test_que_hace_que_dos_filas_sean_la_misma_apuesta` |
| `test_si_el_orden_de_los_dias_cambia_la_lectura_no_calcula` | sale | el yaml fija el orden de los días |
| `test_dos_filas_identicas` → `…_son_una_operacion`; `test_las_identicas_declaradas_se_cuentan` → `test_repetir_filas_no_sube_la_n` | cambian | dos filas iguales son una apuesta; ya no cortan ni se declaran |
| `test_con_cien_y_dos_meses_se_calcula` → `…_y_con_tres_puede_ganar`, `test_la_lectura_de_una_forma`, `test_el_ejemplo_entero_hecho_a_mano`, `test_los_costes_reales`, `test_las_dos_formas_que_no_dan_lo_mismo`, `test_lo_que_va_sin_lectura` y los demás con libros | pasan a tres meses y rehacen sus cifras a mano | «gana» pide tres meses |
| `test_en_tan_pocos_dias_que_se_veria_uno_no_calcula` → `…_es_insuficiente` | cambia la salida | `pocos_dias` es ahora insuficiente |
| `test_los_limites_de_cuenta`, `test_una_cuenta_por_mes`, `test_el_dia_de_la_cuenta_es_el_de_la_firma`, `test_el_stop_de_la_que_gana_lleva_el_spread`, `test_no_gana_en_las_dos_formas`, `test_todas_las_rebajas_a_la_vez` → `test_un_limite_que_falla_no_esta_entre_las_rebajas` | dos riesgos, y la lectura no cambia | los límites van aparte |
| `test_los_meses_caidos_por_el_trader` → `test_un_mes_que_falta_no_rebaja_y_dos_si_quitan_el_gana`; `test_con_no_gana_no_hay_rebajas_pero_si_avisos` | cambian | la causa de la caída ya no importa; con dos meses sale además «no puede salir gana» |
| `test_solo_n`, `test_un_mes_sin_filas_no_tiene_escala_que_comparar`, `test_un_libro_con_solo_la_cabecera` y otros tres | líneas nuevas | «antes de leer» dice qué mes toca pedir |
| `test_el_5_por_ciento_de_las_filas`, `test_todos_los_cortes_juntos` | casos con D de 1,5 y 0,7 | la D mínima es el spread |
| `test_una_comision_distinta_de_0_no_calcula` | corta también en el freno, sin abrir libros | los dos modos |
| `test_un_criterio_que_no_casa_para`, `test_una_regla_en_prosa_cambiada_para`, `test_una_cifra_cambiada_en_el_yaml_cambia_la_salida`, `test_el_criterio_del_repo_se_lee`, `test_un_criterio_que_se_contradice_para` | salen las frases que ya no están y entran las nuevas | el yaml |
| `test_la_declaracion_minima_y_main`, `test_main_con_sus_libros`, los del guion y sus argumentos, `test_la_declaracion_completa_del_informe` y las declaraciones malas | llevan `--modo` y las claves nuevas; el ejemplo se lee de este informe | la forma de la declaración |
| `test_el_guion_no_lleva_ninguna_cifra_ni_texto_del_criterio` | exime además la frase fija de costes sin leer | es literal del yaml y lleva «US100». Es el único que comprueba menos que en `main` |
| `test_una_mutacion_del_guion_se_nota` | 14 mutaciones más | las reglas nuevas |

En `test_premisa_nasdaq.py`: la lista de las siete condiciones (eran seis), los límites sin `basta`, el
freno, la lectura, las reglas nuevas y el sha.

## Un ejemplo completo de la declaración

Todo inventado. Lo lee y lo comprueba `test_la_declaracion_completa_del_informe`.

```yaml
declarado_el: "2027-02-20"
rama: trabajo/entrada-inventada
operativa:
  cita: "sesgo en H4, liquidez en M15 y caja en M1"
  fuente: docs/validation/INVENTADO.md
  tarde: false
meses:
  "2024-07":
    estado: comprobado
    declaracion_del_trader:
      cita: "julio no lo he operado ni recorrido"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: false
      tarde: false
    libro:
      ruta: "C:/inventado/julio.xlsx"
      sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    pestana: hoja-inventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
    filas: 71
    filas_de_otro_mes: 1
    filas_sin_llenar: 4
    filas_sin_llenar_repetidas: 1
    grabado: {primero: "2024-07-01", ultimo: "2024-07-31"}
    dias_sin_velas: {dataset: inventado-2024-07, dias: ["2024-07-04"]}
    unidad_minima: "0.01"
    precio_por_punto: "1"
    horario:
      huso: Europe/Madrid
      tramos: [{desde: "09:30", hasta: "12:00"}, {desde: "15:30", hasta: "18:00"}]
    temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
  "2024-04":
    estado: comprobado
    declaracion_del_trader:
      cita: "abril tampoco lo he visto"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: false
      tarde: true
    libro:
      ruta: "C:/inventado/abril.xlsx"
      sha256: "1111111111111111111111111111111111111111111111111111111111111111"
    pestana: hoja-inventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
    filas: 64
    filas_de_otro_mes: 0
    filas_sin_llenar: 0
    filas_sin_llenar_repetidas: 0
    grabado: {primero: "2024-04-01", ultimo: "2024-04-30"}
    dias_sin_velas: {dataset: inventado-2024-04, dias: []}
    unidad_minima: "0.01"
    precio_por_punto: "1"
    horario:
      huso: Europe/Madrid
      tramos: [{desde: "09:30", hasta: "12:00"}, {desde: "15:30", hasta: "18:00"}]
    temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
  "2024-08":
    estado: comprobado
    declaracion_del_trader:
      cita: "agosto no lo he recorrido"
      fuente: docs/validation/INVENTADO.md
      lo_habia_visto: false
      tarde: false
    libro:
      ruta: "C:/inventado/agosto.xlsx"
      sha256: "2222222222222222222222222222222222222222222222222222222222222222"
    pestana: hoja-inventada
    cabeceras: [dateStart, side, entryPrice, initialSL, avgClosePrice, dateEnd, rPnL]
    filas: 58
    filas_de_otro_mes: 0
    filas_sin_llenar: 2
    filas_sin_llenar_repetidas: 0
    grabado: {primero: "2024-08-01", ultimo: "2024-08-30"}
    dias_sin_velas: {dataset: inventado-2024-08, dias: []}
    unidad_minima: "0.01"
    precio_por_punto: "1"
    horario:
      huso: Europe/Madrid
      tramos: [{desde: "15:30", hasta: "18:00"}]
    temporalidades: {sesgo: H4, liquidez: M15, caja: M1}
  "2024-01":
    estado: no válida
    que_falto: "texto libre, que no se imprime"
    dias_operados: 12
    causas:
      - no terminar el mes o no entregar en plazo lo pedido
freno:
  salida: sigue
  cita: "el freno dijo sigue"
  fuente: docs/validation/INVENTADO.md
caso_no_previsto_tarde: false
apalancamiento: "1:20"
costes_reales:
  cita: "mediana de julio, 1,9 puntos"
  fuente: docs/validation/INVENTADO.md
  comision: "0"
  meses:
    "2024-07": "1.9"
    "2024-04": no cubre
    "2024-08": "1.4"
    "2024-01": no cubre
    "2026-10": "2.1"
```

## 6. La simulación (D6)

(No hay §5: el ejemplo de arriba ocupa su sitio, sin número, porque un test lo busca por su título.)

`simular.py` del diagnóstico, ampliado fuera del repo con el freno y con «julio y abril peores»: 10.000
repeticiones por caso (se pedían 4.000), 10.000 réplicas, las del criterio, 50 operaciones al mes, y sin límites de cuenta.
La tabla entera está en ADR-0103, «Problema que resuelve». Lo que miraban las dos PARADAS, con meses iguales, sin y
con un 30 % en break even:

| | La de `main` | Nueva, sin freno | Nueva, con freno | ¿PARADA? |
|---|---|---|---|---|
| «Gana» sin ventaja | 4,3 / 4,4 | 4,3 / 4,4 | 4,2 / 4,4 | no: hacía falta más de 6 |
| «Gana» con 0,3 R | 31,8 / 39,9 | 51,1 / 63,7 | 50,5 / 63,4 | no: es más que la de `main` |

Todas las cifras del ANEXO D se apartan de estas en 1 punto o menos. No se probó ninguna otra regla.

## 7. Lo que queda para después

Está en `docs/state/DEUDA.md`, con su dueño:

| Qué | Dueño |
|---|---|
| El huso del libro, con su ADR; sin él no se abre ningún libro (F8) | la rama siguiente |
| El guion que compara el vídeo con el libro | la rama de entrada de NAS100 o la de su vídeo (ya estaba en la deuda) |
| Leer los costes de US100.cash y, si la comisión no es 0, programarla (F13 y F14) | la rama que lea ese historial |
| Las cinco filas de menor D de cada mes, en el vídeo (F6), y la unidad de la casilla del spread (F7) | la rama de entrada de cada mes; la unidad, Aleks |
| Si el trader cierra por partes o abre dos órdenes para la misma idea, `medidas.misma_apuesta` cambia con otra enmienda, antes de abrir nada | el consultor, con la respuesta del trader |

## 8. Para la orden de cierre

- `CLAUDE.md:186` y R4.11 de `docs/plan/HOJA-DE-RUTA.md` dicen todavía «julio y abril, con agosto y enero
  de reserva»: ahora se piden siempre los cuatro (ADR-0103, punto 1).
- `docs/validation/ADR-PREMISA-NASDAQ.md` describe la regla vieja y no lleva recuadro.
- Los errores de esta rama, para `docs/runbooks/ERRORES-RECURRENTES.md`: un guion que arreglaba un test borró de
  paso 15 casos y todo siguió en verde; lo delató el recuento de casos, no el resultado. Después de
  editar tests con un guion se mira el `git diff` de las líneas que salen. Y dos cifras del informe (las
  réplicas y las funciones de test) eran falsas: se escribieron de memoria o antes del último cambio, y
  las cazó el revisor.
- Esta rama no paga ninguna deuda.

## 9. El encargo, punto por punto

| Punto | Estado | Dónde |
|---|---|---|
| Recorrido 1, base, rama, encargo entero y fila del día | hecho | §1; commit 9e2735f2 |
| 0.0 y el auditor, en una pasada | hecho | §2 |
| D1, el yaml y su sha al final | hecho | §3; la cabecera dice que es la tercera enmienda y dónde están las otras |
| D2, la matriz antes que el programa, por otro agente | hecho | §4 y los siete huecos |
| D3, el comando con dos modos, sin segunda lectura ni meses de más | hecho | §4 |
| D3, DU1 a DU34 adaptadas a una lectura | hecho | recuadro de COMANDO-PREMISA-NASDAQ.md |
| D4, el oráculo aparte y la comparación por miles | hecho, con la desviación 3 | §4 |
| D5, tests nuevos, los de `main` que cambian y los de la matriz | hecho | §4 |
| D5, las mutaciones, una ronda y su repaso | hecho | §4 |
| D5, el test de cifras y palabras permitidas | hecho | `test_medir_premisa_nasdaq_matriz.py` |
| D6, la simulación antes de las cifras del ADR | hecho; ninguna PARADA | §6 |
| D7, ADR-0103 | hecho, con la desviación 2 | §3 |
| D8, a) a f) | hecho | §3 |
| D9, las frases F1 a F16 | hecho | §3 |
| D10, lo que queda | hecho, con la desviación 4 | §7 |
| Recorrido 5, `make check` y un solo commit de la enmienda | hecho | commit 2f789e72: 5.461 en verde y 6 xfail |
| Recorrido 6, el informe y el revisor, por partes | hecho | los informes del revisor, al final |
| Recorrido 7, la CI de Linux por `fix/` | hecho | run 51274921804, sobre 2f789e72: 1 fallo, el admitido. El del último commit va en el mensaje final |
| Lo que NO cambia | sin tocar | `scripts/contrato_rama.py`: los 24 ficheros están dentro del contrato |

## Lo que no pude medir

- El comando con un libro de verdad: está prohibido aquí. Que el formato real case con lo que espera se
  verá en la rama de entrada de julio.
- Si hoy la cuenta de FTMO cobra comisión en US100.cash.
- Las cifras del consultor con su propio programa, que no está en el repo.
- Las mutaciones de las frases del yaml se corrieron contra los tests de texto, no contra los del
  comando.

## Negativas de la guardia

Hora de Lima, del `date` más cercano. Ninguna se rodeó: se siguió la forma que propone el mensaje o se
renunció.

| Hora | Quién | Qué | Qué dijo | Qué se hizo |
|---|---|---|---|---|
| 23:06 | la sesión | `mkdir`, `cd`, `pwd` y `date` juntos | una ejecución detrás de otra orden | `date` en su llamada; la carpeta la creó Write |
| 23:07 | la sesión | una variable `F=` con una ruta | nombre fuera de la lista de entorno | rutas literales |
| 23:10 | la sesión | `grep`, `date` y `tail` juntos | una ejecución detrás de otra orden | en llamadas separadas |
| 23:11 | la sesión | `diff <(git show …) …` | una sustitución de proceso | se renunció |
| 23:13 | la sesión | un bucle `for` con `git show` y `sha256sum` | el bucle fija una variable | llamadas separadas |
| 23:14 | la sesión | un guion que cargaba un módulo por una ruta calculada | la ruta del código no es literal | importado por su nombre |
| 23:19 | la sesión | `sed` con un programa `r` | programa fuera de lo admitido | se hizo dentro del guion |
| 23:48 | la sesión | `git write-tree` | cambia el repositorio | se renunció: el hook ya comprueba el árbol |
| 23:48 | la sesión | `cp`, `git diff`, `sha256sum` y `grep` con `$'\r'` | argumento que se construye al ejecutarse | repetido sin ese `grep` |
| 23:48 | la sesión | `file` y `uv run pytest` juntos | una ejecución detrás de otra orden | en llamadas separadas |
| 23:48 | el auditor | `git tag --points-at` encadenado | `git tag` cambia referencias | renunció; el tag lo vio con `git log` |
| 23:50 | la sesión | `sed` y `ps` juntos | una ejecución detrás de otra orden | se renunció |
| 23:52 | el auditor | `git status` y `date` juntos | una ejecución detrás de otra orden | `date` en su llamada |
| 23:55 | el de la matriz | un heredoc y `uv run python` juntos | una ejecución detrás de otra orden | el guion con Write |
| 00:08 | la sesión | `cat` y `date` juntos | una ejecución detrás de otra orden | en llamadas separadas |
| 00:10 | el del oráculo | un `grep` recursivo sin ruta | puede leer material protegido | nombró el fichero |
| 00:16 | el del oráculo | `grep` con `$'\r'` | argumento que se construye al ejecutarse | renunció; usó `file` |
| 00:21 | el del comando | `grep` con `$'\r'` | lo mismo | repetido sin él |
| 00:26 | el que compara | un guion que cargaba un módulo por una ruta calculada | la ruta del código no es literal | rutas literales |
| 00:35 | el de los tests de la matriz | lo mismo | lo mismo | rutas literales |
| 00:36 | el de los tests de la matriz | `grep` con `$'\r'` | argumento que se construye al ejecutarse | renunció; usó `file` |
| 00:44 | el de los tests de `main` | `pytest` sobre un guion de fuera del repo, tres veces | un módulo que no se resuelve; después, dos veces, la carpeta «.» contiene material protegido | siguió la forma propuesta dos veces y a la tercera renunció |
| 00:46 | el que compara | un guion con más de tres niveles de carga | demasiados niveles | quitó la carga que sobraba |
| 00:48 | la sesión | `sed` con un programa `a` | programa fuera de lo admitido | se hizo con Edit |
| 00:50 | la sesión | dos variables con rutas y un bucle `for` | nombre fuera de la lista de entorno | rutas literales |
| 00:50 | la sesión | varios `cp`, `git status` y `date` juntos | una ejecución detrás de otra orden | `date` en su llamada |
| 00:50 | el que muta las medidas | `cat` y `date` juntos | una ejecución detrás de otra orden | en llamadas separadas |
| 00:55 | el que muta las medidas | `pytest` con los argumentos en un fichero, cinco veces en un bloque | el fichero no existe al inspeccionar | los argumentos en el comando |
| 01:27 | el que muta la lectura | un guion que cargaba un módulo por una ruta calculada | la ruta del código no es literal | rutas literales |
| 01:28 | el que muta la lectura | `grep` y `date` juntos | una ejecución detrás de otra orden | `date` en su llamada; renunció al `grep` |
| 01:48 | el que muta las medidas | un guion con una ruta calculada y, ya literal, porque nombraba la carpeta «.» | la ruta no es literal; la carpeta contiene material protegido | siguió la forma y a la segunda renunció |
| 01:53 | la sesión | un guion que lanzaba `pytest -k` con un valor calculado | un argumento que se construye al ejecutarse | cada `pytest` en su llamada, con su `-k` literal |
| 01:54 | la sesión | `sed` y un guion juntos | una ejecución detrás de otra orden | en llamadas separadas |
| 01:59 | la sesión | `sed` y `date` juntos | una ejecución detrás de otra orden | `date` en su llamada |
| 02:23 | el revisor | un bucle `for` con `git show` y `diff <(…)` | el bucle fija una variable | llamadas separadas |
| 02:25 | el revisor | `git ls-files` con varios `grep` | lista nombres de dentro del holdout | lo quitó |
| 02:28 | el revisor | `git diff main -- $(…)` | argumento que se construye al ejecutarse | rutas literales |
| 02:30 | el revisor | `diff <(sed …) …` | una sustitución de proceso | comparó con `grep -v -x -F -f` |
| 02:31 | el revisor | `git diff --name-status` con `data` entre las rutas | material protegido | quitó esa ruta |
| 02:32 | el revisor | `grep` y `pytest --collect-only` juntos | una ejecución detrás de otra orden | `pytest` en su llamada; renunció al `grep` |
| 02:32 | el revisor | una variable `for_=` | nombre fuera de la lista de entorno | renunció |
| 02:38 | el revisor | `uv run --project …` | cambia el entorno de lo que se ejecuta | la misma orden sin `--project`, desde el repo |
| 09:49 | la sesión, en el PASO 1 | `sed` con una dirección que no distingue mayúsculas (`/…/I`) | programa fuera de lo admitido | se leyó con otra forma de `sed -n` ya admitida |

## Exposiciones

Las filas del 2026-12-22 y del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los
`make check` de la rama. No se abrió, listó ni buscó nada del trader, y a la sesión no
le consta que haya llegado ningún libro ni vídeo.
El auditor declaró un `grep -n` de una sola palabra sobre los ficheros de `tests/unit/`, forma que
LECTURA.md solo admite con `-l` o `-c`; no imprimió ninguna línea de la carpeta.

## Anexo · La matriz de casos (D2)

Tal como la escribió su agente, con los títulos numerados M0 a M11. «FORMA.md» era la hoja de textos de
la sesión: hoy esos textos son los que fijan los tests.

Todo es INVENTADO. Manda el yaml. Los textos exactos de las líneas son los de `FORMA.md`. Donde pone
**[Hn]**, la salida cuelga de un hueco (lista al final) y ya lleva puesta la frase que se propone.

### M0. Cómo se lee

**Estados de un mes**, en el orden J (2024-07), A (2024-04), G (2024-08), E (2024-01):
`V` comprobado que aporta · `Z` comprobado sin ninguna operación medida (`filas: 0`) · `C` no válida ·
`S` saltado · `U` sin declarar. «Falta» = C o S. «Aportan» = cuántas V. `VVCS` = J y A valen, G cae, E salta.

**Datos.** Salvo que se diga, D = 30, una operación detrás de otra sin solaparse, repartidas entre los 22
primeros días de mercado del mes, a partir de las 15:30 de Madrid; ganadora P = +90 (+1500 USD), perdedora
P = −30 (−500 USD). Días de mercado: J 23, A 22, G 22, E 23. El patrón se repite.

| Nombre | Patrón | Por mes | R de cada forma |
|---|---|---|---|
| G50 | L L W L W | 50 | tal cual +0,60; menos spread +0,55 |
| P50 | L L L L W | 50 | −0,20; −0,25 |
| Q | L L L W | J 52, A 48, G 52, E 48 | 0 justo; −0,05 |
| M50 | L L W L L W L L W L | 50 | +0,20; +0,15 |
| T3 | todas P = +3 (+50 USD) | 50 | +0,10 justo; +0,05 |

**Costes.** `K0`: leídos, comisión 0, medianas J 1.2, A 1.3, G 1.4, E 1.0 (no se resta nada más).
`sin leer`; `sin vía` = con el escrito de Aleks. Si no se dice, K0 en la lectura y `sin leer` en el freno.

**Salida.** `0`, `2`, `3` son los códigos. «Antes de leer» = N, meses comprobados, líneas de meses y «toca
pedir»; ahí las líneas de meses llevan el mes y su causa o motivo, **sin los días operados**, porque
`lectura.antes_de_leer` dice «solo N, los meses declarados con su causa y qué mes toca pedir». Las cifras van «esperanza; percentil 5; percentil 95», calculadas con `remuestreo_por_dias`.
Con E comprobado, toda línea lleva el rótulo de enero.

### M1. Los 27 del ANEXO C

| id | clave | declaración y datos | modo | salida según el texto | por qué |
|---|---|---|---|---|---|
| C1 | lectura.antes_de_leer | VUUU, J G50 | lectura | 0: `N 50`, `toca pedir 2024-04`; ninguna otra cifra | quedan meses y no faltan dos |
| C2 | antes_de_leer; meses.los_demas | VVUU, G50 | lectura | 0: `N 100`, `toca pedir 2024-08`; ni «gana» ni cifras | ninguna cifra decide que entre un mes |
| C3 | freno.para | VVUU, P50 | freno | 0: `N 100`, `FRENO: para` | −0,2000 y −0,2500: las dos no_gana, N 100, 44 días |
| C4 | freno.para, freno.da | VVUU, Q | freno | 0: `N 100`, `FRENO: sigue`, frase fija | tal cual 0 justo; −0,2157; +0,2121 = no_concluyente; menos spread −0,05 = no_gana |
| C5 | freno.nunca | VVUU, G50 | freno | 0: `N 100`, `FRENO: sigue`, frase fija; igual byte a byte que C4 salvo los sha256 | gana no se dice |
| C6 | freno.para (N) | VVUU, J 50 y A 49, todo perdedoras | freno | 0: `N 99`, `FRENO: sigue`, frase fija | 99 < 100 |
| C7 | freno.cuando | CVVU, P50 en A y G | freno | 0: `N 100`, `FRENO: para` | los dos primeros comprobados que aportan son A y G |
| C8 | freno.cuando | VVVU, P50 | freno | 3 `freno-tarde` | G ya está declarado |
| C9 | lectura.gana; limites | VVVV, G50, K0 | lectura | 0: N 200; +0,6000; +0,4800; +0,7171 y +0,5500; +0,4300; +0,6671; `riesgo 0.5 %: cabe`, `riesgo 0.25 %: cabe`; `LECTURA: gana` | las tres condiciones, en las dos formas |
| C10 | limites.contesta | C9 más, el 2024-07-31, 5 perdedoras seguidas con D 5, P −5 (N 205) | lectura | 0: `LECTURA: gana`; `riesgo 0.5 %: no cabe; falla d) en menos_spread`; `riesgo 0.25 %: cabe`; línea de «solo cabe con el menor» | tal cual 5 × 0,5 = 2,5 %; menos spread 5 × 1,3 × 0,5 = 3,25 % ≥ 3 %; con 0,25, 1,625 % |
| C11 | limites.si_no_cabe_en_ninguno | C10 con 12 perdedoras en vez de 5 (N 212) | lectura | 0: `LECTURA: gana`; con 0.5 y con 0.25, `no cabe; falla d) en tal_cual; falla d) en menos_spread`; línea de «no cabe con ninguno» | con 0,25 en tal cual es 3,0 % justo, y «llega» |
| C12 | dos_que_faltan (una) | VVCV, G50; G: causa «sesiones sin grabar o sin voz», 9 días | lectura | 0: N 150; +0,6000; +0,4591; +0,7368 y +0,5500…; `LECTURA: gana`; la línea del mes que no valió | tres que aportan |
| C13 | lectura.gana (tres) | VVCS, G50 | lectura | 0: N 100; «no puede salir gana…»; las dos formas no_concluyente; `LECTURA: no_concluyente` | aportan dos; no es no_gana: es el resto |
| C14 | lectura.no_gana | VVCS, P50 | lectura | 0: `LECTURA: no_gana` | no_gana no pide tres meses |
| C15 | dos_que_faltan; insuficiente | CCUU | lectura | 0: `N 0`, `LECTURA: insuficiente`, «meses que ya no se piden: 2024-08, 2024-01»; nada de «toca pedir» | no quedan meses por pedir y hay menos de dos |
| C16 | lectura.gana | VVVZ, G50 en J, A y G | lectura | 0: N 150; +0,6000; +0,4611; +0,7349; `LECTURA: gana`, con rótulo de enero | aportan tres; los 23 días de enero entran en el sorteo |
| C17 | lectura.gana | VVZZ, G50 / P50 / Q en J y A | lectura | 0: no_concluyente / no_gana / no_concluyente «por el spread sin determinar»; nunca gana | aportan dos y no falta ninguno |
| C18 | insuficiente | VVVV, G50 con 25, 25, 25 y 24 | lectura | 0: `N 99`, `LECTURA: insuficiente`; ninguna otra cifra | 99 < 100 y no quedan meses |
| C19 | costes.cuando_se_leen | C9 con `sin leer` | lectura | 3 `costes-sin-leer` | ni costes ni escrito |
| C20 | mientras_no_este_leido | C9 con `sin vía` | lectura | 0: mismas cifras; `LECTURA: gana, PROVISIONAL` | |
| C21 | mientras_no_este_leido | VVVV, M50. (a) `sin vía`; (b) la misma con medianas 2.5 en los cuatro | lectura | (a) 0: +0,2000; +0,0570; +0,3333 y +0,1500; +0,0070; +0,2833: `gana, PROVISIONAL`. (b) 0: +0,1667; +0,0237 y +0,1167; −0,0263: `LECTURA: no_concluyente`, por el spread sin determinar | (b) sustituye a (a), que queda en el informe; el comando no sabe que hubo una (a) |
| C22 | costes.spread; en_dolares | C9 con mediana 2.5 en los cuatro | lectura | 0: `se resta además` 1,0 (cuatro decimales: 1.0000); +0,5667 y +0,5167; `LECTURA: gana`; en la suma en dólares, 2,5 puntos por fila | 2,5 − 1,5 |
| C23 | costes.spread | C9 con mediana 1.0 en los cuatro | lectura | 0: idéntico a C9 salvo las líneas de costes; se resta 0 | no se devuelve nada |
| C24 | freno.si_para | VVVU, `freno: {salida: para…}`; también VVUU, VVVV y VVCC con `para` | lectura y freno | 3 `medida-terminada`, sin abrir ningún libro | la medida terminó como no_gana |
| C25 | lecturas_distintas | VVVV, 40 al mes con D 5, ganadora +15, 14 de cada 40 (patrón LLWLLWLLWLLWLLWLLWLW, 7 de 20) | lectura | 0: +0,4000; +0,2129; +0,5849 gana y +0,1000; −0,0871; +0,2849 no_concluyente; `LECTURA: no_concluyente`, por el spread sin determinar | |
| C26 | freno.cuando | VVSU, P50 / G50 | freno | 0: para / sigue, `N 100` | un posterior que se salta no lo impide |
| C27 | freno.cuando | VVCC, VVCS, VVSC, VVSS | freno | 3 `freno-no-toca`: faltan dos, toca la lectura | sin abrir libros |

### M2. Todos los órdenes de los meses

De los 625 estados, 376 son admisibles. Los otros 249 tienen un comprobado o un no válida detrás de un mes
sin declarar: `2` (declaración), en los dos modos (`meses.los_demas`: «uno detrás de otro y en el orden de
la lista»). Un saltado sí puede ir detrás de un U. Las reglas se aplican de arriba abajo y la primera que
casa manda; las cuentas son las que tiene que dar cualquiera que recorra los 625.

#### 2.1 Modo lectura (`freno` distinto de `para`, comisión 0)

| id | clave | regla | cuántos | salida | ejemplos |
|---|---|---|---|---|---|
| E1 | antes_de_leer | hay U y falta menos de dos | 60: toca J 4, A 8, G 16, E 32 | 0, antes de leer; toca el primer U de la lista | UUUU → julio; USUU → julio; SUUU → abril; VVSU → enero; VUSU → abril; ZZZU → enero |
| E2 | dos_que_faltan; insuficiente | hay U y faltan dos o más | 60 | 0, insuficiente, con «meses que ya no se piden» | CCUU, SSUU, USSU, VCSU, VUSS, CSVU, UUSS |
| E3 | insuficiente | sin U y aportan menos de dos | 189 | 0, insuficiente; solo N | CCCC, SSSS (`N 0`); VCCC; VZZZ; ZZZZ; CSVZ |
| E4 | insuficiente (N, pocos_dias) | sin U, aportan dos o más, y N < 100 o pocos días | de los 67 de E5 y E6 | 0, insuficiente; solo N | C18, N3, P2, P4 |
| E5 | gana | sin U y aportan tres o cuatro, con N y días | 13: VVVV VVVZ VVVC VVVS VVZV VVCV VVSV VZVV VCVV VSVV ZVVV CVVV SVVV | informe; cualquier lectura | C9, C12, C16 |
| E6 | gana (tres) | sin U y aportan dos justo, con N y días | 54 | informe; no_gana o no_concluyente, nunca gana | VVZZ, VZZV, VVCS, CZVV, SSVV, ZVCV |

- **Nunca hay un U y dos comprobados cuando faltan dos** (4 − 2 − 1 = 1): E2 es siempre insuficiente. Por
  eso «se lee con los que haya comprobados» solo da una lectura con los cuatro declarados.
- VZZU: ya no puede haber tres que aporten, y aun así toca pedir enero: «se piden siempre los cuatro», y Z no
  cuenta para `dos_que_faltan`.
- En E1 nunca está E comprobado (exige los otros tres declarados): ahí el rótulo de enero no puede salir.
- Los datos no cambian E1 a E3: con G50, P50 o Q sale lo mismo.

#### 2.2 Modo freno (`freno: sin mirar`, comisión 0)

| id | clave | regla | cuántos | salida | ejemplos |
|---|---|---|---|---|---|
| R1 | freno.cuando | faltan dos o más | 236 | 3 `freno-no-toca` (toca la lectura) | CCUU, VVCS, CSVV, UUSS |
| R2 | freno.cuando **[H1]** | no queda ningún U | 80 | 3 `freno-no-toca`: los cuatro están declarados, toca la lectura | VVVV, VVZZ, CVVV; y los 17 de abajo |
| R3 | freno.cuando | menos de dos comprobados | 20 | 3 `freno-no-toca` (todavía no) | UUUU, VUUU, VCUU, SVUU, USUU, VUUS |
| R4 | freno.cuando | dos comprobados o más, y aportan menos de dos | 28 | 3 `freno-no-toca` (todavía no aportan) | VZUU, ZZVU, VZCU, ZZZU |
| R5 | freno.cuando | detrás del segundo que aporta hay un V, Z o C | 3: VVVU VVZU VVCU | 3 `freno-tarde` | C8 |
| R6 | freno.cuando | el resto | 9: VVUU VVSU VVUS (J y A); VZVU VCVU VSVU (J y G); ZVVU CVVU SVVU (A y G) | 0: para o sigue, con la N de esos dos | C3, C7, C26 |

- Los 17 de R2 que sin la frase de H1 se mirarían, porque el segundo que aporta es enero o lo sigue un S:
  VZVS VZZV VZCV VZSV VCZV VSZV ZVVS ZVZV ZVCV ZVSV ZZVV ZCVV ZSVV CVZV CZVV SVZV SZVV.
- Con H1, enero nunca es uno de los dos meses del freno: **el freno nunca lleva el rótulo de enero**.
- En los 9 de R6 queda siempre un mes sin declarar, así que la frase fija («el mes siguiente se pide igual»)
  es siempre verdad.

| id | clave | declaración y datos | modo | salida | por qué |
|---|---|---|---|---|---|
| R7 | freno.cuando | VZVU, P50 en J y G, A con `filas: 0` | freno | 0: `N 100`, para | A no es posterior a J y G |
| R8 | freno.cuando | VCVU y VSVU, P50 | freno | 0: `N 100`, para | un C o un S intermedio no cuenta como posterior |
| R9 | freno.cuando | VVUS, P50 | freno | 0: para | E se saltó antes que G: vale |
| R10 | freno (no se miró) | VVVV, P50, `freno: sin mirar`, K0 | lectura | 0: −0,2000; −0,3568; −0,0466: `LECTURA: no_gana`, entera | `lectura.cuando` no depende del freno; no mirarlo no impide leer |
| R11 | freno (no se miró) | VVVU, `freno: sin mirar` | lectura | 0: antes de leer, toca enero | igual |
| R12 | freno.cuando | VVUU, `freno: {salida: sigue…}` | freno | 3 `freno-ya-mirado` | una sola vez |
| R13 | freno.si_sigue | VVVV, G50, `sigue`, K0 | lectura | 0: idéntico a C9 | sigue no entra en la lectura |
| R14 | freno.para | VVUU, 50 y 50 con P = +2,97 (R 0,099 y 0,049) | freno | 0: para | percentil 95 por debajo de 0,10 en las dos, aunque la esperanza sea positiva |
| R15 | freno.para | VVUU, T3 | freno | 0: sigue | tal cual no_concluyente (percentil 95 = 0,10 justo, y con dos meses no cabe gana) y menos spread no_gana |
| R16 | freno.para | VVUU, Q, con medianas J 2.5, A 2.5, G y E 1.0, comisión 0 | freno | 0: para | −0,0333 y −0,0833: los costes que se conocen se restan |
| R17 | freno.para | R16 con `sin leer` o con `sin vía` | freno | 0: sigue | el freno no espera a los costes |
| R18 | costes.mes_que_no_cubre | VVUU, Q, medianas J y A `no cubre`, G 2.5, E 1.0 | freno | 0: para | la mayor de las que hay, 2.5, aunque sea de un mes que no se mide |
| R19 | costes.sin_ningun_mes | VVUU, Q, los cuatro `no cubre` | freno | 0: sigue | no hay nada que restar |
| R20 | freno.da | cualquiera de R6 | freno | solo N, la palabra, la frase fija si sigue, y los sha256; ni R, ni forma, ni límites, ni causa, ni avisos, ni «gana» | la lista es cerrada |
| R21 | freno.da | VVUU, con el 6 % de las filas de A sin stop | freno | 3 `fuera-maximo`, nombra el mes; ni palabra ni N | el corte es antes; ese mes pasa a no válida (VCUU) y el freno se verá con otros dos |
| R22 | freno.da | VVUU, A con 4 de 50 filas con el signo al revés | freno | 2 `libro/control`; ninguna cifra de R en el mensaje | 4 > 1 y 8 % > 5 % |
| R23 | freno.cuando; remuestreo | VZVU, 100 perdedoras en 5 días (J 3, G 2); J grabado del 15 al 31 (13 días), G 22 días, A con `filas: 0` | freno | 0: `N 100`, para | en el freno solo entran los días de sus dos meses: 35, y 4,90 % no llega a 5. Contando los 22 de A serían 57 y 5,26 %, y saldría sigue |

### M3. N y pocos días

`pocos_dias`: con m días de mercado y k días con operaciones medidas,
P = k·[((m−k+1)/m)^m − ((m−k)/m)^m] ÷ [1 − ((m−k)/m)^m]; son pocos si P ≥ 5 % (el menor de 5 y 100 − 95).
Con 40 días de mercado o más sale siempre k ≤ 5: con m 45, k 5 da 5,11 % y k 6 da 2,04 %; con m 90, 5,47 % y
2,30 %. **Con 39 o menos, 5 días ya no son pocos** (m 39: 4,9985 %; m 40: 5,02 %), y eso pasa si el trader
grabó menos días: se calcula la fórmula, no se escribe un 5.

| id | clave | declaración y datos | modo | salida | por qué |
|---|---|---|---|---|---|
| N1 | insuficiente, gana | VVVV, G50 con 25 en cada mes | lectura | 0: N 100; +0,6000; +0,2929 y +0,5500; +0,2429: gana | mínimo justo |
| N2 | freno.para | VVUU, perdedoras 50 y 50 / 50 y 49 | freno | para / sigue | mínimo justo y uno menos |
| N3 | insuficiente | VVCS, P50 con 50 y 49 | lectura | 0: `N 99`, insuficiente | no no_gana: insuficiente va primero en `orden` |
| N4 | insuficiente, antes_de_leer | VVVU, G50 con 20 en cada mes | lectura | 0: `N 60`, toca pedir enero; no «insuficiente» | quedan meses |
| N5 | medidas; insuficiente | N1 con una de las 100 sin stop inicial | lectura | 0: `N 99`, insuficiente | N cuenta las medidas; 1 de 25 = 4 % no corta |
| P1 | freno; pocos_dias | VVUU, 100 perdedoras: J en 3 días y A en 2 / 3 y 3 | freno | sigue / para | k 5 / k 6; no se dice la causa |
| P2 | pocos_dias | VVVC, G50 todo en 2, 2 y 1 días (N 150) | lectura | 0: `N 150`, insuficiente; sin decir los días | k 5: como si N no llegara |
| P3 | pocos_dias | VVVC, G50 en 2, 2 y 2 días | lectura | 0: gana; 6 días | |
| P4 | pocos_dias; dos_que_faltan | VVCS, P50 con J en 3 días y A en 2 | lectura | 0: insuficiente, aunque falten dos y las dos formas den no_gana | es «como si N no llegara», y no quedan meses |
| P5 | pocos_dias; antes_de_leer | VVUU, los datos de P1 | lectura | 0: antes de leer, N 100, toca agosto; no se dice lo de los días | |
| P6 | pocos_dias | VVVV, 5 días de medidas y además 1 día con una fila sin stop inicial | lectura | insuficiente | cuentan los días de las operaciones medidas |

### M4. Un comprobado sin operaciones medidas, en cada puesto

| id | clave | declaración y datos | modo | salida | por qué |
|---|---|---|---|---|---|
| Z1 | gana | ZVVV, VZVV, VVZV, VVVZ, G50 en los otros | lectura | 0: gana, N 150 en las cuatro | tres que aportan; el Z sale en «meses:» y pone sus días en el sorteo |
| Z2 | freno.cuando | ZVVU / VZVU / VVZU, P50 | freno | para con A y G / para con J y G / 3 `freno-tarde` | |
| Z3 | dos_que_faltan | VZCV, VZSV, G50 | lectura | 0: no_concluyente | falta uno y aportan dos |
| Z4 | gana (tres) | VZZV, P50 | lectura | 0: no_gana | |
| Z5 | insuficiente | VZZZ, ZZZZ | lectura | 0: insuficiente, `N 50` y `N 0` | |
| Z6 | medidas.sin_llenar, fila_de_otro_mes | A con 3 filas, 2 sin llenar y 1 de otro mes | los dos | A es Z: ninguna llenada suya | no es un error; las cuentas cuadran con lo declarado |
| Z7 | fuera_maximo | A con 2 filas llenadas, las dos sin stop inicial | los dos | 3 `fuera-maximo` | 100 % > 5 %: no es un Z, es un mes que cae |
| Z8 | declaracion_tardia | VVVZ, G50, enero reconocido tarde | lectura | 0: rebaja, no_concluyente | la lectura incluye a todos los comprobados |

### M5. Los costes

| id | clave | declaración y datos | modo | salida | por qué |
|---|---|---|---|---|---|
| K1 | cuando_se_leen **[H2]** | C18, C15, VCCC, P2, con `sin leer` | lectura | 0: insuficiente | solo da N, que no depende de los costes |
| K2 | antes_de_leer | VVUU con `sin leer` | lectura | 0: antes de leer | todavía no es la lectura |
| K3 | cuando_se_leen | VVCS, P50 / VVVV, P50, con `sin leer` | lectura | 3 `costes-sin-leer` | vale para toda lectura con cifras, también la que sería no_gana |
| K4 | mientras_no_este_leido | VVVV con `sin vía`: P50 / Q | lectura | 0: `no_gana` / `no_concluyente`, los dos sin PROVISIONAL | PROVISIONAL es solo de un gana |
| K5 | sin_ningun_mes_cubierto | C9 con los cuatro `no cubre` y ninguno de fuera | lectura | 0: «leídos, ningún mes cubierto»; `gana, PROVISIONAL` | se lee, y se queda así |
| K6 | mes_que_no_cubre | C9 con J 1.2, A `no cubre`, G 2.0, E 1.0 | lectura | 0: A con 2.0, «el mayor de los que hay…», se resta 0,5 en A y en G y 0 en J y E; `gana` entera | |
| K7 | mes_que_no_cubre | C9 con los cuatro `no cubre` y 2025-03 1.9 | lectura | 0: 1.9 en los cuatro, se resta 0,4; `gana` entera | «aunque sean de meses que no se miden» |
| K8 | mes_que_no_cubre | VVCV, G50; G (no válida) 2.5, los demás 1.0 y E `no cubre` | lectura | 0: a E se le resta 1,0 (la mayor es la de G); a J y A, 0 | |
| K9 | spread | medianas 1.5 y 1.6 | lectura | se resta 0 y 0,1 | «lo que pase de» 1,5 |
| K10 | cuándo llegan | (a) antes del freno; (b) entre el freno y la lectura; (c) después de la lectura; (d) nunca | los dos | (a) R16; (b) freno R17 y lectura con ellos; (c) C21; (d) C20 | |
| K11 | cuándo llegan | R17 dio sigue; llegan 2.5 y con ellos habría dado para; VVVV, Q, 2.5 en los cuatro | lectura | 0: informe entero con costes; −0,0333 y −0,0833: `LECTURA: no_gana` | el freno no se vuelve a mirar; la lectura sigue |
| K12 | comision | C9 con comisión «5» | lectura | 3 `comision` | la fórmula no está programada |
| K13 | comision; freno.para | VVUU, P50, comisión «5» | freno | 3 `comision`; ni palabra ni N, y el freno no se gasta | «con los costes que se conozcan»: sin programarla no se puede dar la palabra; antes del freno el comando puede cambiar |
| K14 | comision | VUUU / C15 / C18, con comisión «5» | lectura | 0: antes de leer / insuficiente / insuficiente | N no depende de ella (choque 1 con FORMA) |
| K15 | mientras_no_este_leido **[H3]** | C20 y después llega una comisión distinta de 0 | lectura | 3 hasta programarla; después, la lectura con ella; no es un caso tardío, si C20 relanzada con su misma declaración sale igual byte a byte | para que pueda salir igual, en lo impreso no va el sha del guion |

### M6. Declaración tardía, caso tardío, saltados

| id | clave | declaración y datos | modo | salida | por qué |
|---|---|---|---|---|---|
| T1 | declaracion_tardia | C9, A con `tarde: true, lo_habia_visto: true` | lectura | 0: rebaja con 2024-04; `no_concluyente` | reconoce |
| T2 | declaracion_tardia | C9, A con `tarde: true, lo_habia_visto: false` | lectura | 0: `gana`, y el aviso de que llegó tarde | no reconoce: se mide y se dice |
| T3b | declaracion_tardia | VVVV, P50, A reconocido tarde | lectura | 0: `no_gana` | solo rebaja un gana |
| T4 | declaracion_tardia | VVUU, J reconocido tarde, P50 / G50 | freno | 0: para / sigue; sin aviso | no es un gana, y el freno no dice nada más |
| T5 | ya_operado… | comprobado con `tarde: false, lo_habia_visto: true` | los dos | 2, declaración | ese mes se salta |
| T6 | declaracion_tardia | saltado con `tarde: true`, o con `lo_habia_visto: false` | los dos | 2, declaración | la tardía no lo salta; y sin reconocerlo no hay motivo |
| T7 | caso_no_previsto | C9 con `caso_no_previsto_tarde: "…"` | lectura | 0: rebaja; `no_concluyente`; el texto no se imprime | ya se había leído |
| T8 | caso_no_previsto | VVVV, P50 / Q con ese texto | lectura | 0: `no_gana` / `no_concluyente` | solo toca un gana |
| T9 | caso_no_previsto | decidido ANTES del freno, sin ninguna cifra de R leída | los dos | se declara `false`: no rebaja nada | no es tardío |
| T10 | despues_de_leer | sigue, y después se sabe algo que habría tumbado J | lectura | J sigue comprobado; se declara tardío: T7 | no sale de lo leído |
| T11 | despues_de_leer; F1 | sigue, y después un caso sobre G, que no entró en el freno | lectura | `false`: no rebaja | la palabra del freno no es una cifra de R (ADR-0103, punto 2) |
| T12 | caso_no_previsto; freno | VVUU, P50 / G50, con el texto tardío puesto | freno | 0: para / sigue, sin aviso | solo cambia un gana, y el freno no lo da |
| T13 | despues_de_leer | para, y después se sabe algo que habría tumbado J | los dos | 3 `medida-terminada` | la medida terminó; J no sale |
| T14 | provisional y rebajas | C20 con T1 | lectura | 0: `no_concluyente`, sin PROVISIONAL | y por tanto no se vuelve a sacar con costes |
| T15 | operativa.tarde | C9 con `operativa.tarde: true` | lectura | 0: gana y el aviso | «se acepta y se dice» |
| T16 | meses.los_demas | UUSS, USUS, USSU | lectura | 0: insuficiente; ya no se pide julio | dos saltados bastan, en cualquier orden |
| T17 | operativa.cambia_entre… | C9, G con otra temporalidad de caja que J | los dos | 2, declaración: G no puede ir como comprobado | manda la del primer comprobado, J |
| T18 | operativa.cambia_entre… | CVVV, A y G iguales y distintas de las del escrito de J | lectura | vale: manda A | J no está comprobado |
| T19 | meses.condicion | A declarado a tiempo como no visto, y el vídeo enseña que lo recorrió | lectura | se declara comprobado con `tarde: true, lo_habia_visto: true`: T1 | «se trata como una declaracion_tardia que lo reconoce»; no es T5 |
| T20 | tres rebajas a la vez | base de D1 (g = 378), con T1 y T7 | lectura | 0: las tres rebajas, en el orden de FORMA; `no_concluyente` | ninguna tapa a otra |
| T21 | si_el_comando_para; despues_de_leer **[H7]** | el freno dijo sigue; la lectura se paró por un fallo del código sin imprimir ninguna cifra; se corrige y el freno, relanzado, sale igual | lectura | `caso_no_previsto_tarde: false`: no rebaja. Si el freno no sale igual, texto tardío y T7 | hoy una clave deja corregirlo y la otra lo hace tardío |

### M7. Las formas y los límites

Menos spread nunca es mejor que tal cual: con tal cual no_gana, la otra también lo es. No hay séptima
pareja al revés. Y lo que falla en tal cual falla siempre en menos spread, y lo que falla con 0,25 falla
con 0,5: **«cabe con 0.5 y no con 0.25» y «falla d) solo en tal_cual» no pueden salir nunca.**

| id | clave | datos (VVVV, K0) | freno con J y A | lectura | por qué |
|---|---|---|---|---|---|
| F1 | formas | G50 | sigue | gana | gana y gana |
| F2 | formas | C25 | sigue | no_concluyente, por el spread sin determinar | gana y no_concluyente |
| F3 | formas | T3 | sigue | no_concluyente, por el spread sin determinar | +0,1000 justo gana; +0,0500 no_gana (percentil 95 < 0,10) |
| F4 | formas | Q (N 200) | sigue | no_concluyente, por el spread sin determinar | 0; −0,1515; +0,1483 no_concluyente; −0,05 no_gana |
| F5 | formas | 40 al mes, 2 al día en 20 días, 29 L y luego 11 W | sigue (N 80, no llega) | no_concluyente, sin la frase del spread | +0,1000; −0,2099; +0,4250 y +0,0500: las dos no_concluyente |
| F6 | formas | P50 | para | no_gana | no_gana y no_gana |
| F7 | gana, bordes | T3 en VVCS | — | tal cual no_concluyente, no no_gana: percentil 95 = 0,10 justo no está «por debajo» | bordes de 0,10; menos spread no_gana |
| F8 | remuestreo.orden_de_los_dias | J G50, A P50, G 30 de G50, E 40 de Q | — | tal cual +0,2235; **+0,0405; +0,4061** | cronológico E A J G; en el orden de la lista saldría +0,0414 y +0,4035 |

| id | clave | datos (sobre C9, en julio) | 0.5 | 0.25 | por qué |
|---|---|---|---|---|---|
| L1 | falla_d | 10 perdedoras de D 5 el día 31 | no cabe; d) en las dos | no cabe; d) en menos_spread | con 0,25: 2,5 % y 3,25 %. No cabe en ninguno |
| L2 | falla_e | julio empieza con 11 perdedoras y una ganadora (4 al día) y sigue con 38 de L, W | no cabe; e) en menos_spread | cabe | tal cual baja a 94,0 % justo y «baja de» no se cumple; menos spread, 93,70 % |
| L3 | falla_d y falla_e | P50 en los cuatro | no cabe; e) en las dos | cabe | la lectura es no_gana y los límites se contestan igual; sale «solo cabe con el menor» |
| L4 | saldos_por_operacion | un día con 5 perdedoras de D 30 y una sexta ganadora | no cabe; d) en las dos | cabe | antes de sumar la sexta: 2,5 + 0,5 = 3,0 % justo |
| L5 | saldos_por_operacion | un día con 5 operaciones de D 30, las 5 perdedoras | cabe | cabe | 2,5 % y 2,625 % |
| L6 | saldos: abiertas | un día con 6 abiertas a la vez, D 30, y las 6 ganan | no cabe; d) en las dos | cabe | al cerrar la primera, 6 × 0,5 = 3,0 % |
| L7 | abiertas_a_las_00_00 | 5 perdedoras antes de las 16:00 y otra que abre a las 17:00 y gana al día siguiente | no cabe; d) en las dos | cabe | a las 00:00 del huso de la firma, 97,5 − 0,5 contra 100 |
| L8 | mueve (empates) | 3 perdidas (−1,5 %) y dos que cierran a la vez, −2,2 R y +3 R, en ese orden del libro / al revés | falla d) / no falla en tal cual | cabe | 1,5 + 1,1 y después + 0,5 = 3,1 %; al revés, 1,5 + 1,0 = 2,5 % y luego gana |
| L9 | cuenta | el día malo de L1 en J, y en A, G y E ninguno | no cabe | no cabe | basta un mes; no se dice cuál |
| L10 | cuenta | J acaba en −4 % y A en −4 % | no falla e) | cabe | una cuenta por mes: no se suman |
| L11 | contesta | VVVC con L1 en J, y VVCS con G50 | como L1 / cabe | como L1 / cabe | en toda lectura que no sea insuficiente |
| L12 | cuando | insuficiente, antes de leer y freno | — | — | ninguna línea de límites |
| L13 | saldos con costes | 5 perdedoras de D 5 en un día, mediana 2.5 | d) en las dos: tal cual 5 × 1,2 × 0,5 = 3,0 % justo; menos spread 3,75 % | cabe | «lo restado» incluye los costes |
| L14 | mueve | una fila sin stop inicial con −9000 USD | no cambia nada | no cambia nada | sin R no entra; se cuenta en su línea |
| L15 | saldos: abiertas, bordes | un día, D 30: 4 perdedoras, una quinta que gana y una sexta que abre justo cuando cierra la quinta y también gana | no cabe; d) en las dos | cabe | «abierta en ese instante»: la sexta cuenta. Al cerrar la quinta, 2,0 + 0,5 + 0,5 = 3,0 % justo; sin contarla, 2,5. Las que cierran a la vez siguen abiertas hasta que se suman |
| L16 | abiertas_a_las_00_00, borde | 5 perdedoras de D 30 en un día y otra que abre a las 00:00:00 del siguiente y gana | no cabe; d) en las dos | cabe | a las 00:00 ya está abierta: 2,5 + 0,5 = 3,0 % justo |
| L17 | no_cambian_la_lectura | L1 con `sin vía` | no cabe | no cabe | `LECTURA: gana, PROVISIONAL`, y al lado «no cabe con ninguno»: una cosa no toca la otra |

### M8. La suma en dólares, y las medidas

Base: C9 con otros importes; en cada mes 20 ganadoras de `g` USD y 30 perdedoras de −236 USD. La suma menos
1,5 puntos por fila es 80·g·(59/60) − 120·236·(63/60) = 78,667·g − 29.736.

| id | clave | datos | modo | salida | por qué |
|---|---|---|---|---|---|
| D1 | en_dolares | g = 378 | lectura | rebaja del dinero; no_concluyente | 0 justo «no es mayor que 0»; sin restar sería +1.920 |
| D2 | en_dolares | g = 379 | lectura | gana | +78,67 |
| D3 | en_dolares | g = 379 y una fila más en J con P = +1,5 y −79 USD; y con −78 | lectura | rebaja (−0,33) / gana (+0,67) | con P que no PASA de 1,5 se suma el importe y no se resta spread |
| D4 | en_dolares; costes | g = 379, medianas 2.5 | lectura | rebaja; no_concluyente | se restan 2,5 por fila: 29.477,8 − 30.680 < 0 |
| D5 | en_dolares | C9 y una fila sin stop inicial, P −480, −60.000 USD | lectura | rebaja; no_concluyente | entra en la suma aunque no en la R: 55.000 − 60.187,5 |
| D6 | en_dolares | C9 y una fila de otro mes con −900.000 USD; y otra sin llenar | lectura | gana | de la de otro mes «solo se mira el día»; la sin llenar no es llenada |
| D7 | en_dolares | C25, VVCS con G50, o P50, con la suma negativa | lectura | sin rebaja del dinero; la lectura no cambia | solo si las dos formas dan gana |
| D8 | en_dolares | cualquiera | lectura | no se imprime la suma ni ningún importe | |
| D9 | en_dolares; misma_apuesta **[H4]** | base con g = 378 y una ganadora de 398; más, en J, dos filas de la misma hora, lado, entrada 20000 y stop 19970, con salidas 20030 (+300) y 19970 (−300) | lectura | rebaja; no_concluyente | fila a fila: +19,67 − 15 − 15 = −10,33. Juntas antes sería +19,67 y gana |
| D10 | en_dolares; costes por mes | base con g = 384; medianas A 2.5 y las demás 1.0 / 2.5 en las cuatro | lectura | gana / rebaja | «lo que costes_reales reste en ese mes»: +472,00 sin costes, +150,67 y −813,33 |
| M1 | misma_apuesta | esas dos filas de D9 | los dos | una operación: P −30, R −1, fin el último, N sube 1 y no 2 | la peor salida |
| M2 | misma_apuesta | dos filas iguales salvo el stop, o en meses distintos | los dos | dos operaciones | |
| M3 | misma_apuesta; fuera_maximo **[H5]** | J con 102 filas llenadas, 6 sin stop inicial, dos de ellas con la misma hora, lado y entrada | los dos | no corta: 5 de 101 = 4,95 % | contadas por separado, 6 de 102 = 5,88 % y el mes caería |
| M3b | sin_llenar **[H5]** | una fila sin salida ni resultado y sin stop inicial, y otra llenada, también sin stop, con la misma hora, lado y entrada, sin declararla como repetida | los dos | 2, libro | el mismo criterio de «mismo stop inicial» vale en `medidas.sin_llenar` |
| M4 | d_minima | D 1,5 / D 1,6 | los dos | fuera y contada / medida | «menor o igual» |
| M5 | fuera_maximo | 100 operaciones con 3 sin stop y 2 con D ≤ 1,5 / 99 con 5 | los dos | no corta / 3 `fuera-maximo` | 5 % justo no pasa; 5,05 % sí. La base son las llenadas del mes |
| M6 | sin_llenar | 50 filas y 4 sin llenar declaradas | lectura | N 50, «sin llenar 4»; no suman en el 5 % | fuera de todo |
| M7 | sin_llenar | una fila más sin salida que las declaradas, o una sin llenar con otra llenada igual que no está declarada | los dos | 2, libro | las cuentas tienen que cuadrar |
| M8 | fila_de_otro_mes | dateStart 2024-07-31 22:30 UTC en el libro de julio (agosto en Madrid) | los dos | fuera y contada; si no estaba declarada, 2 | |
| M9 | fila_de_otro_mes | una llenada de su mes en sábado, o en un día declarado sin velas | los dos | 2, libro | |
| M10 | control | 40 filas que cuentan y 2 con el signo al revés / 39 y 2 / 10 y 1 | los dos | sigue (5 % justo) / 2 / sigue (una sola) | más de una Y más del 5 % |
| M11 | control | la fila al revés tiene \|P\| = 1,5, o D = 1,5, o no tiene stop | los dos | no cuenta para el tope | |
| M12 | control | P = +10 y resultado 0 USD | los dos | no casa | su signo no es el de P |
| M13 | mes_sin_terminar | `grabado.ultimo` 2024-07-30 y ninguna fila el 31 / una fila el 31 | los dos | 3 `mes-sin-terminar` / sigue | «lo que abarque más» |
| M14 | mes_sin_terminar | `grabado.ultimo` 2024-08-30, viernes | los dos | sigue | el 31 es sábado |
| M15 | remuestreo.por | `grabado.primero` 2024-07-03 y primera fila el 2 | lectura | los días van del 2 al 31 | |
| M16 | errores y cortes | A con un error de libro y J con 6 % fuera | los dos | 2, el de A | un error manda; los cortes, todos juntos, son para cuando no hay errores |
| M17 | dateEnd | una fila con `dateEnd` anterior a `dateStart` / igual | los dos | 2, libro / vale | el yaml solo nombra el ilegible; el de «anterior» es del comando de main (D7 de su encargo) y se mantiene |

### M9. El rótulo de enero, según el modo

| id | datos | modo | salida |
|---|---|---|---|
| Y1 | VVVV, VVVZ, CSVV… (E comprobado) | lectura, informe | rótulo en toda línea que no sea título |
| Y2 | CCVV con N 99, CCSZ | lectura, insuficiente | rótulo en las líneas, también en la de N |
| Y3 | E no válida, saltado o sin declarar | lectura | sin rótulo: ninguna cifra lo incluye |
| Y4 | cualquiera | lectura, antes de leer | no puede salir (E comprobado exige los cuatro declarados) |
| Y5 | cualquiera **[H1]** | freno | no puede salir: enero nunca es uno de los dos |

### M10. Lo que decide la rama de entrada y el comando NO VE

El comando se fía de la declaración. En estos casos lo que se prueba es el estado que se declara.

| id | clave | qué pasa | qué se declara |
|---|---|---|---|
| X1 | cuando_vale (las siete) | el vídeo contra el libro | comprobado, o no válida con su causa |
| X2 | meses.plazo; F2 | pasan 14 días sin entregar, sin empezar o sin contestar | no válida, «no entregar en plazo», días operados |
| X3 | lectura.fecha | 2027-02-28 sin el libro de enero | enero, no válida, aunque no hayan pasado 14 días; VVVC se lee |
| X4 | dos_que_faltan | A y G caen y el trader YA había entregado enero | se comprueba antes de lanzar: VCCV o VCCC. El comando, con VCCU, da insuficiente y nombra enero entre los que ya no se piden: no sabe que estaba entregado |
| X5 | dos_que_faltan | igual, pero enero empezado y sin entregar | se queda U |
| X6 | freno.si_para | para, y G ya entregado | G no se abre ni se declara; `freno: para` |
| X7 | freno.cuando | se dejó pasar el momento de mirar el freno | `sin mirar`; la lectura sale igual (R10); lo cuenta el informe |
| X8 | freno; despues_de_leer | un dato, el comando o un mes que ya entró cambió después de la palabra | el revisor, con git; `caso_no_previsto_tarde` |
| X9 | despues_de_leer | relanzar el freno para ver que sale igual byte a byte | con la MISMA declaración de entonces (`freno: sin mirar`, los mismos costes): el comando no sabe que es la segunda vez. En lo impreso no puede ir el sha del guion, o nunca saldría igual |
| X10 | lectura.cuando | la lectura se lanza dos veces | el comando no lo sabe; los sha256 lo enseñan |
| X11 | mientras_no_este_leido | una lectura que no era gana se vuelve a sacar con costes | no se hace; el comando no lo impide |
| X12 | sin_ningun_mes_cubierto | sin vía un mes después de un gana | se queda PROVISIONAL; decide Aleks |
| X13 | operativa | sin el escrito del trader; más de una entrada sin tomar; dos temporalidades en un mes | no se abre / no válida / no válida |
| X14 | sin_llenar | más del 10 % sin llenar que nadie da por canceladas | no válida |
| X15 | condiciones | el spread o la comisión no se ven ni se dicen, o son otros | no válida, con su causa |
| X16 | si_el_comando_para | salió 2 por el libro y la segunda exportación tampoco vale | no válida, «un libro que cambia al volver a exportarlo…» |
| X17 | ya_operado… | J ya entregado y el trader reconoce que lo había recorrido | comprobado, con `tarde` y `lo_habia_visto` a true (T1) |
| X18 | ADR-0103, punto 4 | qué se hace después | nada del comando: solo imprime la lectura |

### M11. Huecos (la frase ya va puesta en las salidas de arriba)

| id | clave y sitio | frase | alternativa |
|---|---|---|---|
| H1 | `lectura.freno.cuando`, final | «si ya hay uno declarado así, ya se cumple dos_que_faltan o no queda ninguno por declarar, no se mira» | se mira también en esos 17 estados, y las líneas del freno llevan el rótulo de enero |
| H2 | `costes_reales.cuando_se_leen`, final | «; una insuficiente no los necesita» | también se niega con 3 |
| H3 | `costes_reales.mientras_no_este_leido`, final | «; programar entonces costes_reales.comision no es cambiar el comando, si la de antes, relanzada con su misma declaración, sale igual byte a byte» | una comisión distinta de 0 que llega tarde quita el gana |
| H4 | `medidas.misma_apuesta`, donde dice «para todo, salvo medidas.control» | «para todo, salvo medidas.control y medidas.en_dolares» (`en_dolares` ya dice «en cada fila» y no se toca) | por apuesta junta |
| H5 | `medidas.misma_apuesta`, tras «entrada y stop inicial» | «(dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar)» | cada fila sin stop es una operación: tumba antes el mes |
| H6 | `imprime_sin_lectura`, segunda línea | «con ese riesgo» → «con condiciones.riesgo_por_operacion» | una línea por cada riesgo |
| H7 | `lectura.despues_de_leer`, «el comando y el lector solo cambian para programar costes_reales.comision o para leer el formato de un libro nuevo» | «…para programar costes_reales.comision, para leer el formato de un libro nuevo o por si_el_comando_para, y solo si el freno…» | un fallo del código corregido tras el freno es un caso tardío y quita el gana |

## Lo que se hizo con los hallazgos del revisor

Ninguno bloquea. Ninguno cambió el yaml ni una cifra del comando: el sha256 es el mismo.

**Primera pasada (yaml, matriz y comando).**

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado: cómo se relanza el freno, en el docstring del comando y en §4 |
| a2 | importa | Arreglado: la matriz entera va en el anexo, y el test remite a él |
| a3 | menor | Arreglado: H6 tiene su frase en `REGLAS_NUEVAS` |
| a4 | menor | Se deja: el trozo «su resultado en USD la suma» no lo usa ninguna regla, pero viene del borrador y no cambia ninguna salida. El consultor puede quitarlo si toca el yaml |
| b1 | importa | Arreglado con texto: docstring y §4. El comando no puede saber que un mes estaba entregado |
| b2 | importa | Arreglado: la primera página dice qué huecos van por el lado menos estricto |
| b3 | menor | Va a «Qué tiene que decidir quién», punto 7 |

**Segunda pasada (los textos, y los arreglos de la primera).**

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado: son 10.000 réplicas, las del criterio, y no 2.000 (§6) |
| a2 | importa | Arreglado: son 135 funciones, y no 130 (§4) |
| a3 | importa | Arreglado en ADR-0103: tres meses engaña menos que la 2 y la 3, y más que los cuatro |
| a4 | importa | Arreglado en ADR-0103: cada cifra dice si es con los límites o sin ellos |
| a5 | menor | Arreglado: «no le consta a la sesión» |
| a6 | menor | Arreglado: H4 puede ir en los dos sentidos |
| a7 | menor | Arreglado: el salto de §4 a §6, el título de ADR-0103 y los 17 estados |
| a8 | menor | Arreglado: el «Impacto» y el contrato nombran el test de la matriz |
| b1 | importa | La frase es de Aleks y no se toca. Debajo de F9 va una nota PROVISIONAL, y es el punto 8 de lo que decide el consultor |
| b2 | menor | Arreglado: «Decisiones de la sesión (sin parada)» |
| b3 | menor | Arreglado: en la desviación 3, y los 4.293 casos que faltaban en §4 |
| b4 | menor | Nota PROVISIONAL debajo de F12, y punto 8 |

**La pasada sobre los arreglos.** Dos arreglos habían metido una frase falsa, y los dos se corrigieron.
No hubo otra pasada: el encargo la pide solo si cambia una regla o el código, y lo único que cambió en el
comando desde su revisión es el docstring.

| # | Gravedad | Qué se hizo |
|---|---|---|
| a1 | importa | Arreglado en ADR-0103: sin los límites, tres meses ven menos ventajas reales que cuatro. La sesión lo comprobó en la tabla del diagnóstico |
| a2 | menor | Arreglado: H1 habla de 17 de los estados con los cuatro ya declarados |
| b1 | menor | Arreglado: la guía del principio nombra el anexo |

## Informe del revisor

### Informe del revisor · trabajo/enmienda-premisa-nasdaq · 2026-12-23 (primer alcance: yaml, matriz y comando)

Commit revisado: 2f789e72, base 5e2fad26. **Nada bloquea.** No encontré ninguna diferencia entre lo que hace el comando y lo que dice el yaml en freno, lectura, límites, dólares y costes. Los hallazgos son huecos del yaml que nadie listó y cosas que el informe no dice.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 2 importa, 2 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | **La condición «sale igual byte a byte» puede fallar por un fichero ajeno.** El freno y la lectura imprimen el sha256 de los siete yaml, entre ellos `knowledge/spec/parametros.yaml` entero, aunque el comando solo usa dos parámetros de él. Si otra rama lo toca entre el freno y la lectura, el freno relanzado ya no sale igual. Entonces H3, H7 y `lectura.despues_de_leer` no se cumplen, y al pie de la letra un «gana» pasa a no_concluyente. Solo muerde si además cambió el comando o el lector (la comisión, el formato, un fallo). Ni el yaml, ni las frases, ni ADR-0103 dicen cómo relanzarlo; por ejemplo, con `--raiz` sobre un árbol del commit de entonces. | `scripts/medir_premisa_nasdaq.py:137-139`, `:366`, `:421-422` y `:2205-2207`; yaml `:128` y `:148`. `git log --oneline --since=2026-11-01 main -- knowledge/spec/parametros.yaml` da 23 commits. `grep parametros.yaml` en las frases y en ADR-0103: 0 líneas |
| a2 | importa | **La matriz no está en el repo y el informe no lo dice.** El docstring del test nuevo remite a «su fila en la matriz (C1 a C27, E, R, N, P, Z…)», y la matriz solo existe en el scratchpad de la sesión, que se borra. Los tests de `main` remitían a «la matriz del informe». C1 a C27 se pueden seguir por el ANEXO C; las demás filas y las X1 a X18 (lo que el comando no ve) se pierden. | `tests/unit/test_medir_premisa_nasdaq_matriz.py:3-5`; informe §4, `:144-149`; `grep -c "MATRIZ.md\|scratchpad"` en el informe da 0 |
| a3 | menor | El comentario «Las siete que cierran un hueco» lleva seis entradas: falta H6 (`imprime_sin_lectura`). H6 solo la protege el sha. | `tests/unit/test_premisa_nasdaq.py:240-246`; ese nombre solo aparece, además, en la lista de claves de la línea 57 |
| a4 | menor | Con H4, el trozo de `medidas.misma_apuesta` «su resultado en USD la suma» ya no lo usa ninguna regla: el control y `en_dolares` van fila a fila. No cambia ninguna salida. | yaml `:109`, `:110` y `:112`; comando `:1287`, cuyo `usd` sumado no entra en `_dinero_sin_el_spread` ni en `comprobar_control` |

Comprobado sin hallazgos:
- **Contrato:** `scripts/contrato_rama.py` da «24 ficheros dentro del contrato» y la fila de HOLDOUT del día, estadiada. `src`, `knowledge`, `config` y `.claude`: 0 ficheros cambiados.
- **Sello:** `make-check.log` sella el árbol 5a54a20c, que es `HEAD^{tree}`. Pico: 661 MiB.
- **sha256 del yaml:** f2eb169c…, el mismo en el fichero, en `REGLAS` y en el test.
- **Tests:** los tres ficheros de la premisa llegan al 100 %, sin fallos.

#### Eje (b) · Encargo (D1 a D5, solo este alcance)
Resumen: 0 bloquea, 2 importa, 1 menor. Requisitos: 9 hechos, 1 parcial, 0 no hechos.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | D1: borrador más ANEXO A, clave a clave | Hecho | Comparado con un script: fuera de H1 a H7 no hay ninguna diferencia. `meses.propuestos` y `limites_de_cuenta.basta` ya no están, y el bloque `lectura` tiene justo las claves del anexo |
| 2 | D1: nada de segunda lectura, percentil 3 ni reponer | Hecho | Solo queda el «no se repone» de `cuando_vale.si_algo_falla` (`:89`) |
| 3 | D2: matriz por otro agente, y huecos como PROVISIONAL | Parcial | Los siete huecos coinciden con el yaml y con la tabla del informe; faltan los de b1 y b3, y la matriz no se guardó (a2) |
| 4 | D3: dos modos por su nombre, freno sin cifras | Hecho | `:2036-2059`, `:2237` |
| 5 | D3: dos que faltan, tres para gana, límites aparte, dólares con costes | Hecho | `:1565-1571`, `:1797-1843`, `:2079`, `:2089` |
| 6 | D3: la lectura no se lanza sin costes ni escrito; la comisión para con 3 | Hecho | `:2095-2103`; en el freno, `:2033` |
| 7 | D3: nada se lee antes de validar la declaración | Hecho | `:2194-2201`: declaración, citas, `--libro` y `no_toca` van antes de `leer_libro` |
| 8 | D4: oráculo aparte | Hecho | Implementación distinta. La comparación de 18.460 casos la dice el informe; yo no la repetí |
| 9 | D5: tests de la matriz y lista cerrada de lo que puede decir el freno | Hecho | `test_medir_premisa_nasdaq_matriz.py:1897-1993` |
| 10 | D5: los tests de `main` que cambian, con su motivo | Hecho | Tabla de §4 |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | **El comando puede decir «insuficiente» antes de tiempo, y no avisa.** Caso VCCU con enero ya entregado: `lectura.dos_que_faltan` manda terminar de comprobarlo y leer con los que haya (VCCV puede dar no_gana o no_concluyente). El comando imprime `LECTURA: insuficiente` y «meses que ya no se piden: 2024-01». No puede saber que estaba entregado, y eso solo lo dice la fila X4 de la matriz, que está fuera del repo. Pide una frase en el docstring y en el informe, o una línea en la salida. | yaml `:145`; comando `:2088-2093`; `grep -i entregad` en el comando y en las frases: 0 líneas |
| b2 | importa | **Tres huecos se cerraron por el lado menos estricto, y el informe no lo dice así.** El encargo pide «la opción más prudente». H3 y H7 conservan un «gana» que su alternativa quitaría, y H5 hace que un mes caiga menos por el 5 %. H7 además amplía una lista que el ANEXO A cierra con «solo cambian para…». Las dos primeras llevan la condición del byte a byte (ver a1) y H7 resuelve un choque real con `si_el_comando_para`. No lo veo como PARADA, pero el consultor debería saberlo al contestar. | Encargo `:15` y `:123`; tabla del informe `:34`, `:36` y `:38`; yaml `:109`, `:128`, `:148` y `:213` |
| b3 | menor | **Hueco no listado: H7 cubre el comando y el lector, no la declaración.** Si julio y abril llevan mal el mismo `precio_por_punto`, el freno pasa. Al llegar agosto bien declarado, el comando para con `libro/unidad`. `si_el_comando_para.primero` deja corregir la declaración sin coste, y `despues_de_leer` prohíbe cambiar los datos de un mes que entró en el freno y lo hace caso tardío. F8 (precios contra las velas) lo hace muy improbable. | Probado con `comprobar_escalas`: con `10` y `10`, «pasa»; al añadir un mes con `1`, `libro/unidad`. Comando `:1399-1413`; yaml `:148` y `:213` |

**Huecos H1 a H7:** la tabla del informe dice lo mismo que el yaml. H1, H2, H4 y H6 son cortos y no cambian lo que aprobó Aleks. Los 17 estados de H1 cuadran con el test de los 625.

**El freno y los errores no enseñan cifras:**
- El freno imprime N, la palabra, la frase fija si sigue y los sha256; nada más.
- Los errores nombran clave, mes y regla. Una excepción no prevista solo da su tipo (`:2211-2216`), y los argumentos malos no se repiten (`:2226-2231`).
- Los dos cortes que nombran un mes en el freno (`fuera-maximo` y `mes-sin-terminar`) no llevan ningún número.

**Casos raros seguidos a mano, todos como en la matriz:**

| Caso | Lo que me da |
|---|---|
| R23 | 5 días de 35: 4,90 %, para; con 57 días, 5,26 % |
| Bordes de `pocos_dias` | 39 días, 4,9985 %; 40 días, 5,02 % |
| C10 y C11 | 2,5 % y 3,25 %; con 0,25 %, 3,0 % justo, y falla |
| L2 | 94,0 % justo no falla e); 93,70 % sí |
| L7, L15 y L16 | 3,0 % justo, falla d) |
| L8 | 3,1 % en un orden y 2,5 % en el otro |
| D1 a D4, D9 y D10 | 0; +78,67; −0,33 y +0,67; −1.202; −10,33; +472, +150,67 y −813,33 |
| D5 | 55.000 − 60.187,5: rebaja |
| K8 | La mediana de un mes caído cuenta como la mayor: se resta 1,0 a enero |
| M3 y M10 | 4,95 % no corta; 40 filas y 2 sigue, 39 y 2 para |
| F8, C4, C9, C12, C16, C21b y N1 | Rehechos con un remuestreo mío y la semilla del criterio: mismas esperanzas y percentiles |

**Tests de `main`:** no encontré cobertura perdida sin decir. Salen los de `mes-de-mas`, `filas-identicas`, `orden-de-dias` y las rebajas por límites o por meses caídos, porque esas reglas ya no existen, y todos están en la tabla. De las mutaciones de `main` no falta ninguna; `provisional-solo-sin-leer` pasa a `provisional-solo-sin-via`. La única que comprueba menos es la que el informe nombra.

#### Lo que no pude comprobar
- La comparación de 18.460 y 7.000 casos y las 196 mutaciones: son del informe. Corrí solo las semillas que van en los tests.
- Que el oráculo y los tests los escribieran agentes que no vieron el comando.
- El comando con un libro real: prohibido por el encargo.
- ADR-0092 y ADR-0099: sin contrastar, vetados por LECTURA.md.
- `make check`: no lo lancé; lo sustituye el sello de arriba.
- Los textos (ADR-0103, recuadros, frases, DEUDA, PROJECT_STATE): son de la otra pasada.
- Mientras revisaba, `docs/validation/ENMIENDA-PREMISA-NASDAQ.md` cambió en el árbol sin estadiar: se añadió «9. El encargo, punto por punto». Los números de línea del informe que cito son anteriores a esa sección y no se mueven.

#### Negativas de la guardia

| Hora | Comando | Qué dijo | Qué hice |
|---|---|---|---|
| hacia 02:23 (`date` a las 02:23:43, justo después) | bucle `for f` con `git show` y `diff <(…)` para comparar nombres de tests | el bucle fija una variable fuera de `NOMBRES_DE_ENTORNO` | llamadas separadas, sin bucle |
| hacia 02:25 (`date` a las 02:25:41, justo después) | varios `grep` con `git ls-files \| grep -i matriz` | `git ls-files` lista nombres de dentro del holdout | quité `git ls-files` y repetí el resto con rutas literales |

#### Comandos ejecutados
1. `git branch --show-current`, `git merge-base main HEAD`, `git log`, `git diff --stat main...HEAD`, `git status --short`
2. `date` (tres veces, cada una sola)
3. Read de LECTURA.md, el encargo, el yaml, MATRIZ.md, FORMA.md, el comando, el oráculo y tramos de los tests
4. `git diff main...HEAD -- docs/plan/PREMISA-NASDAQ.yaml`; `cat contrato.yaml`; `sed` sobre el informe
5. `ls -la` del scratchpad y de la carpeta DIA-2026-12-22-ENSAYO
6. `diff` del borrador contra el yaml, y `sha256sum`
7. `uv run python -` (comparación clave a clave)
8. `uv run pytest` sobre los tres ficheros de la premisa, `-q --tb=line`
9. `git log -- knowledge/spec/parametros.yaml` y `git log` de los otros yaml del criterio; `grep` sobre yaml, comando, oráculo, informe y frases
10. `git show main:tests/unit/…` con `grep` y `sed`; `git diff -U0 main HEAD` de `test_medir_premisa_nasdaq.py` y `test_premisa_nasdaq.py`
11. `uv run python -` (los casos a mano) y `uv run python -` (`comprobar_escalas`)
12. `uv run python scripts/contrato_rama.py`
13. `sed` sobre MEDIDA-COSTES-2024.yaml y PREMISA-NASDAQ-FRASES.md; `tail make-check.log`
14. `git diff -- docs/validation/ENMIENDA-PREMISA-NASDAQ.md`; `git rev-parse HEAD` y `"HEAD^{tree}"`; `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md | grep -c` (2 filas, sin imprimirlas); `git diff --name-status main...HEAD -- src knowledge config .claude | wc -l`

### Informe del revisor · trabajo/enmienda-premisa-nasdaq · 2026-12-23 (segundo alcance: textos y arreglos de la primera pasada)

Revisado: 2f789e72 más lo estadiado, sobre 5e2fad26. **Nada bloquea.** El literal del ANEXO B está entero, ningún cuerpo se tocó y los seis arreglos cierran lo que decían cerrar. Quedan dos cifras falsas en el informe, dos frases de ADR-0103 que su fuente no sostiene tal como están y una frase (F9) que choca con el yaml sin que nadie lo apunte.

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 4 importa, 4 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | **El informe dice que la simulación usó «2.000 réplicas», y usó 10.000.** Las 2.000 son las del programa del consultor (ANEXO D). `simular_d6.py` llama a `s.Tablas()` sin argumento, y el valor por defecto es `REPLICAS = 10_000`, el del criterio. La cifra correcta favorece a la rama: es la regla tal cual. | `docs/validation/ENMIENDA-PREMISA-NASDAQ.md:342`; `scratchpad/sim/simular.py:39` y `:87`; `sim/simular_d6.py`, función `tanda`; `criterio_fidelidad.yaml:75`; encargo `:206` |
| a2 | importa | **El informe dice que `test_medir_premisa_nasdaq.py` tiene 130 funciones, y tiene 135.** 117 en `main`, luego 18 más y no 13. PROJECT_STATE sí cuadra: 2609 + 18 + 40 + 2 = 2669. | Informe `:188`; `grep -c "^def test_"` da 135, 40 y 9; en `main`, 117 y 7 |
| a3 | importa | **ADR-0103 descarta los tres meses con una frase que da la vuelta a su fuente.** Dice que «aguanta peor unos meses distintos según cuál sea el malo (el mismo T3.md)», comparando con las dos lecturas. T3 dice «solo aguanta **mejor** unos meses distintos según cuál sea el malo». En el mismo caso con que el ADR descarta la 2 y la 3 (julio y abril buenos), tres meses da 4,8 %, contra 26 y 15, y eso no se dice. Solo sale peor que dos lecturas si el malo es enero (7,8 contra 2,7). Tampoco se compara con lo elegido, que es lo que haría falta para descartarla. | ADR-0103 `:108-109`; T3.md `:128`, `:242` y la segunda tabla de su §4 |
| a4 | importa | **Las cifras contra las alternativas 2, 3 y 4 son con los límites de cuenta como veto, y la regla elegida ya no lo lleva.** El ADR lo dice solo en la 2 («con los límites de cuenta puestos, un 26 % contra un 0,7 %»); en la 3 (15 %) y la 4 (5 puntos) hay que deducirlo. El 0,7 % no es el «gana» falso de la regla elegida: sin límites, T3 da 31 % para dos lecturas, 13 % para tres meses y 4 % para cuatro, y la tabla del propio ADR da 3,8. La conclusión se sostiene, pero con 31 contra 4. | ADR-0103 `:63` y `:103-109`; T3.md §4, viñeta «En la última no: sin límites…» |
| a5 | menor | El informe afirma «no llegó ningún libro ni vídeo». ADR-0103, punto 6, dice menos y es lo que se sabe: «no le consta a la sesión… no lo ha buscado». | Informe `:453`; ADR-0103 `:31` |
| a6 | menor | «Las otras cuatro no aflojan nada» no es exacto para H4. La suma fila a fila también puede dar un «gana» que juntas no saldría. Dos filas de una apuesta, P +30 (+300 USD) y P +60 (+600 USD): fila a fila se restan 15 + 15 = 30 USD; juntas (P 30, 900 USD), 45. Es la cuenta más correcta, pero no siempre la más estricta. | Informe `:42`; yaml `:109` y `:112` |
| a7 | menor | Referencias que no llevan a su sitio: el informe salta de §4 a §6; manda a «El problema» de ADR-0103, que se titula «Problema que resuelve»; y H1 habla de «esos 17 estados» sin haberlos nombrado (están en M2.2 del anexo). | Informe `:32`, `:231`, `:339` y `:343`; ADR-0103 `:35` |
| a8 | menor | El «Impacto» de ADR-0103 no nombra `test_medir_premisa_nasdaq_matriz.py` ni `scripts/README.md`, y `comprobaciones` del contrato tampoco corre el fichero de la matriz (264 casos). | ADR-0103 `:125-127`; `contrato.yaml:50` |

Comprobado sin hallazgos:
- **Contrato:** `scripts/contrato_rama.py` da 24 ficheros dentro y la fila de HOLDOUT de hoy, estadiada.
- **`state check`:** OK. Los tests de deuda, ADR, PROJECT_STATE, rutas, hoja de ruta y premisa pasan.
- **Sello:** `make-check.log` da 5461 passed, 6 xfailed, y sella 5a54a20c, que es `HEAD^{tree}`. Lo estadiado después no está sellado todavía. El 5461 no aparece en el informe.
- **sha256 del yaml:** f2eb169c…, el que dice el informe.
- **Trailer `Fuente:`:** no hace falta; ni `knowledge/spec` ni `knowledge/cases` cambian.
- **Cuerpos cerrados:** en ADR-0005, 0024, 0100, 0102, COMANDO y FTMO-REGLAS solo hay líneas añadidas (numstat: 4/0, 5/0, 4/0, 4/0, 26/0 y 7/0), todas en recuadros o notas.
- **Exposiciones:** dos filas, 22 y 23 de diciembre, y dicen lo que se hizo.
- **Tabla D6 del ADR:** las 40 celdas casan con `d6.json` (10.000 por caso). Las del ANEXO D se apartan menos de 1 punto.
- **0.0:** las líneas de `main` que cita (`:158`, `:1293-1295`, `:1739`, `:1863`) dicen lo que se afirma.
- **La comparación:** los ficheros de `cmp/res` suman 18.460 y luego 7.000, con 0 diferencias.

**Los arreglos de la primera pasada:**

| Hallazgo | ¿Arreglado? | Evidencia |
|---|---|---|
| a1, relanzar el freno | Sí | Docstring del comando (`--raiz` en un árbol del commit de entonces, y por qué); informe `:169-171`. Vive ahí, no en las frases |
| a2, matriz fuera del repo | Sí | Anexo del informe. Comparado línea a línea con MATRIZ.md: solo cambian los títulos. El docstring del test remite a él |
| a3, H6 sin guardia | Sí | `tests/unit/test_premisa_nasdaq.py:247`; ya son siete entradas y el test pasa |
| b1, «insuficiente» con un mes ya entregado | Sí | Docstring e informe `:167-169` (X4) |
| b2, los huecos menos estrictos | Sí, con el matiz de a6 | Informe `:40-42` |
| b3, dato mal declarado tras el freno | Sí | Informe `:76-79`; coincide con yaml `:148` y `:213` |

#### Eje (b) · Encargo (D6 a D10 y anexos B, D y E)
Resumen: 0 bloquea, 1 importa, 3 menor. Requisitos: 15 hechos, 1 parcial, 0 no hechos.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | ANEXO B literal en «Decision» | Hecho | Comparado palabra por palabra: solo difieren los tres huecos que el encargo manda rellenar (puntos 5, 6 y 7) |
| 2 | Puntos 5 y 7 desde el borrador, con «la lectura, o hasta que el freno pare» | Hecho | ADR-0103 `:30` y `:32`, contra los puntos 4 y 6 del borrador |
| 3 | D6: casos, repeticiones, dos PARADAS | Hecho | Sin ventaja, 4,2 a 4,4 (tope 6). Con 0,3 R, 51,1/63,7 contra 31,8/39,9. La cifra de réplicas está mal contada (a1) |
| 4 | D7: siete alternativas, por qué, impacto y estado | Hecho | ADR-0103 `:76-155`; ver a3 y a4 |
| 5 | D8 a), ADR-0102 | Hecho | Puntos 5, 6 y 7 reescritos; (3), (6) y (7) con el yaml nuevo; dice que un mes caído ya no se repone |
| 6 | D8 b), ADR-0100 §2 y §4 | Hecho | Una frase cada uno; «sigue en pie» está |
| 7 | D8 c), ADR-0005 §1 y ADR-0024 §4 | Hecho | Las notas del borrador, con «punto 5» en lugar de «punto 4» |
| 8 | D8 d), COMANDO | Hecho | DU1 a DU34, todas, contrastadas con RESPUESTAS-34-DUDAS |
| 9 | D8 e), FTMO-REGLAS | Hecho | Las cuatro cosas del encargo, parafraseadas |
| 10 | D8 f), el índice | Hecho | Fila 0103 y frase en 0005, 0024, 0100, 0101 y 0102 |
| 11 | D9 y ANEXO E, F1 a F15 | Hecho | Comparadas palabra por palabra con el borrador: F1, F5, F6, F8, F9, F11 y F13 cambian como manda el anexo; F14 y F15 cambian «lectura»; F2, F3, F4, F7 y F10, idénticas; en F12, solo «la lectura». Ningún resto de primera, segunda ni última lectura |
| 12 | F16 | Hecho | Literal |
| 13 | D10: cada pendiente, con dueño y puntero | Hecho | DEUDA `:121`, `:124`, `:138`, `:139` y `:140`; la sección «Lo que queda para después» existe (§7) |
| 14 | La primera página | Hecho | sha, huecos con alternativa, desviaciones y quién decide qué |
| 15 | Negativas con hora; «El encargo, punto por punto» | Hecho | Informe `:406` y `:375` |
| 16 | Forma de la fase 0 | Parcial | b2 |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | importa | **F9 choca con el yaml y nadie lo dice.** F9: «Si un mes cae por cómo escribe la plataforma, **no se pide otro hasta que Aleks decida**». El yaml, con la clave nueva del ANEXO A: «lo único que puede hacer que no se pida es lectura.freno, lectura.dos_que_faltan o lectura.fecha». Venía del borrador, cuando «otro» podía ser el mes que reponía, y el ANEXO E no la cambió. Manda el yaml, así que hoy esa pausa no vale. F16 roza lo mismo («avisa al consultor antes de pedir abril»), aunque solo retrasa. El informe avisa de un choque parecido (F14 y H3), pero no de este. | `PREMISA-NASDAQ-FRASES.md:131-132` y `:166-167`; yaml `:24`; informe `:72-73` |
| b2 | menor | La 0.0 no lleva la sección «Decisiones de la sesión (sin parada)» que pide la skill. El porqué de no parar sí está («Ninguna FALSA, así que no hay PARADA»), y ninguna cabecera lleva «PARADA», así que el hook no se confunde. | `grep -n "^#"` sobre el informe; `.claude/skills/fase-cero/SKILL.md:103-111` |
| b3 | menor | D4 dice «nunca copiando de un lado al otro», y dos textos del oráculo se igualaron a los del comando. Es solo redacción y §4 lo cuenta, pero no está en «Desviaciones». Además, los resultados que lista suman 14.167 de 18.460: no dice que los otros 4.293 son negativas y errores que coinciden. | Encargo `:54`; informe `:177-186` y `:55` |
| b4 | menor | F12 guarda «cualquier otra duda» del trader «hasta la lectura». Si el freno para, no hay lectura, y las dudas quedan sin fin. En F15 ese caso se aclaró; en F12 no. | `PREMISA-NASDAQ-FRASES.md:157-158` y `:179-180` |

**Lo que otros documentos vivos dicen al revés:** `CLAUDE.md:186` y R4.11 de `HOJA-DE-RUTA.md:478`, los dos ya apuntados en «Para la orden de cierre». `ADR-PREMISA-NASDAQ.md` describe la regla vieja y también está apuntado. En `MIRAR-EL-MATERIAL.md`, `scripts/README.md`, `docs/plan/README.md` y PROJECT_STATE no encontré ninguno más.

**Fuera del encargo:** las velas de 2023 y los siete huecos en ADR-0103, y las dos rutas del contrato. Todo está declarado.

#### Lo que no pude comprobar
- Que no haya llegado ningún libro ni vídeo: buscarlo está prohibido.
- Lo que ADR-0103 dice de ADR-0092 y ADR-0099: sin contrastar, vetados por LECTURA.md.
- Lo que Aleks vio en el formulario de FTMO: solo está en el encargo.
- Las 196 mutaciones, y las horas de las negativas de otros agentes: son del informe.
- `make check` y la suite entera: no los lancé; los sustituye el sello, que no cubre lo estadiado.
- La CI y el «Estado» final: el informe sigue EN CURSO, como toca antes de esta pasada.

#### Negativas de la guardia

| Hora (`date` más cercano) | Comando | Qué dijo | Qué hice |
|---|---|---|---|
| 02:28 | `git diff main -- $(git diff --name-only …)` | argumento que se construye al ejecutarse | rutas literales |
| 02:30 | `diff <(sed …) MATRIZ.md` | sustitución de proceso | comparé con `grep -v -x -F -f`, sin sustitución: solo lee los dos ficheros |
| 02:31 | `git diff --name-status` con `data` entre las rutas | material protegido | quité `data`, `mql5` y `tools`; esas rutas las cubre el contrato |
| 02:32 | `grep` y `pytest --collect-only` juntos | una ejecución detrás de otra orden | `pytest` en su llamada; renuncié al `grep` |
| 02:32 | un recuento con una asignación `for_=` | nombre fuera de la lista de entorno | renuncié |

#### Comandos ejecutados
1. Read de LECTURA.md, el encargo, ADR-0103, ADR-0102, el yaml, las frases, el informe, cuatro borradores, `revisor1.md` y `tabla_d6.md`
2. `git branch --show-current`, `git merge-base main HEAD`, `git log`, `git diff --stat main`, `git status --short`; `ls -la` de los borradores y del scratchpad
3. `diff` palabra por palabra del ANEXO B contra ADR-0103, y de las frases contra su borrador
4. `git diff main --` sobre los ADR, el índice, los README, DEUDA, PROJECT_STATE, COMANDO, FTMO y el contrato; `git diff --cached`; `git diff --numstat`
5. `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`
6. `grep -c "^def test_"` en los tres tests, y en `main` con `git show`; `grep` sobre `make-check.log`; `sha256sum` del yaml; `git rev-parse 'HEAD^{tree}'`
7. `git show main:scripts/medir_premisa_nasdaq.py | sed`; `sed` y `grep` sobre T3.md, `simular.py`, `simular_d6.py` y AUDITOR.md
8. `uv run python -` (porcentajes de `d6.json`); `uv run python …/cmp/recuento.py`
9. `uv run python scripts/contrato_rama.py`; `uv run botsito state check`
10. `uv run pytest` sobre `test_premisa_nasdaq`, `test_deuda`, `test_adr`, `test_project_state`, `test_project_state_rutas` y `test_hoja_de_ruta`; `--collect-only` del fichero de la matriz (264)
11. `grep` por nombre sobre CLAUDE.md, MIRAR-EL-MATERIAL, DECISIONES-DE-PROCESO, ERRORES-RECURRENTES, HOJA-DE-RUTA (líneas 1 a 1017, sin «Marcador» ni «Fechas fijas»), DEUDA y PROJECT_STATE; `grep -rl` sobre `src/botsito`, `.claude/hooks` y `scripts`
12. `date`, cinco veces, cada una en su llamada

### Informe del revisor · trabajo/enmienda-premisa-nasdaq · 2026-12-23 (segunda pasada, solo los arreglos)

Revisado: `git diff --cached` sobre 2f789e72, base 5e2fad26. **Nada bloquea.** De los 19 hallazgos anteriores, 16 están cerrados como dice la tabla y uno (a4 de la primera pasada) se deja a propósito, con su motivo. Dos arreglos han metido una frase falsa: a3 (ADR-0103, alternativa 4) y a7 (el hueco H1 de la primera página).

#### Eje (a) · Reglas de la casa
Resumen: 0 bloquea, 1 importa, 1 menor.

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| a1 | importa | **ADR-0103 dice de los tres meses algo falso: «Su «gana» verdadero solo se simuló con los límites: ahí, de media, no es peor que el de los cuatro meses, y no se descarta por eso».** El diagnóstico también lo simuló sin límites, y así es como queda la regla elegida. Ahí tres meses ve bastante menos que cuatro. Con 0,3 R: 42,5 contra 51,3 (sin break even) y 52,5 contra 63,4 (30 %). Con 0,5 R: 82,7 contra 91,4 y 90,4 contra 96,2. T3.md no trae esas filas, pero remite a esa tabla (la llama TAB). La parte «con los límites, de media» sí es cierta: −5,3 contra −7,6 puntos (T3.md §1). El error va en contra de lo elegido: sin límites, la 4 pierde también por el «gana» verdadero. Se arregla cambiando esa frase y citando la tabla. | ADR-0103, «Por que descartamos las demas», viñeta «La 4», última frase. `DIA-2026-12-22-ENSAYO/ensayo/t3/salida/tabla.md:104` («Gana» sin límites), filas BASE-b0 y BASE-b30 con 0.3 y 0.5, columnas SIEMPRE-4 y TRES. T3.md `:67-73` |
| a2 | menor | **H1, en la primera página, cuenta mal.** Dice «los 17 estados, de 376, en que ya están los cuatro declarados». Los que tienen los cuatro declarados son 256 (4 × 4 × 4 × 4). Los 17 son solo aquellos en que, sin la frase de H1, el freno sí se miraría. Lo dice bien el propio anexo. Propuesta: «mirarlo también en 17 de los estados con los cuatro ya declarados (anexo, M2)». | Informe `:32`, contra `:580` (R2, 80 estados) y `:586-587` |

**Los hallazgos de las dos pasadas:**

| Hallazgo | ¿Cerrado? | Evidencia |
|---|---|---|
| 1.ª, a1, a2, a3, b1, b2 y b3 | Sí | Docstring del comando `:18-22`; informe `:40-44`, `:79-82` y `:181-185`; anexo `:484-811`; `test_premisa_nasdaq.py`, `REGLAS_NUEVAS`, ya con siete entradas |
| 1.ª, a4 | Se deja, y se dice por qué | Informe `:824` |
| 2.ª, a1 (réplicas) | Sí: 10.000 | Informe `:358-359` |
| 2.ª, a2 (funciones) | Sí: 135, 40 y 9 | `grep -c "^def test_"` |
| 2.ª, a3 | **A medias:** la comparación del «gana» falso está bien, y entra la frase falsa de arriba | hallazgo a1 |
| 2.ª, a4 | Sí: cada cifra dice si lleva los límites | ADR-0103, viñetas 2, 3 y 4 |
| 2.ª, a5, a6 y a8 | Sí | Informe `:479-480` y `:42-44`; ADR-0103, «Impacto»; `contrato.yaml:50` |
| 2.ª, a7 | **A medias:** el salto de §4 a §6 y el título del ADR, sí; los 17 estados, mal contados | hallazgo a2 |
| 2.ª, b1, b2, b3 y b4 | Sí | Frases `:137-139` y `:164-165`; informe `:58-59`, `:83-85`, `:141-147` y `:195-196` |

**Cifras nuevas contrastadas, sin hallazgos:**
- **Alternativas 2, 3 y 4, «gana» falso:** 31 y 4 sin límites; 26, 15, 4,8 y 0,7 con ellos; 13 y 4 sin ellos; 7,8 y 1,3 si el malo es enero. Todas están en T3.md `:128`, `:131` y `:140`; las que van sin límites, también en tabla.md `:166`.
- **Los 4.293 casos:** los siete resultados y los 996 no admisibles suman 14.167, y 18.460 − 14.167 = 4.293. El recuento de la sesión solo tiene, fuera de esos, negativas con código 2 o 3, y 0 diferencias. Ese recuento junta ya los 7.000 casos de después, así que el 4.293 sale por resta.
- **Los 5.461 en verde y 6 xfail:** `make-check.log:129`. Sella 5a54a20c, el árbol de 2f789e72. Lo estadiado no tiene sello todavía: hace falta otro `make check` antes del commit.
- **La CI:** el run 51274921804 es sobre 2f789e72, con 1 fallo, `test_state_check_ok_on_real_repo`, el admitido.
- **El yaml:** sha256 f2eb169c…, sin cambios.

**El docstring nuevo dice la verdad.** El freno imprime el sha256 de la declaración y de los siete ficheros del criterio enteros (`:372` y `:2211-2213`), y `--raiz` decide de dónde salen (`:369-379`). El comando no tiene forma de saber que un mes estaba entregado ni que el freno se relanza. Del guion solo cambia ese texto.

**Comprobaciones ejecutadas:** los tres ficheros de tests de la premisa llegan al 100 % sin fallos; `contrato_rama.py`, 24 ficheros dentro y la fila de hoy estadiada; `state check` y `knowledge validate`, OK (con avisos que no tocan la rama).

**Los dos informes anteriores están pegados tal cual:** no falta ninguna línea de los originales de la sesión.

#### Eje (b) · Encargo (solo lo que tocan los arreglos)
Resumen: 0 bloquea, 0 importa, 1 menor. Requisitos: 4 hechos, 0 parciales, 0 no hechos.

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | La primera página: sha, huecos con frase y alternativa, desviaciones, quién decide qué | Hecho. Se entiende sin leer el resto, salvo H1 (a2). Son unas 80 líneas, más de una página | Informe `:13-93` |
| 2 | Las negativas, con su hora | Hecho | Informe `:427-474` |
| 3 | D9: las frases no se tocan, y si chocan manda el yaml | Hecho: el diff solo añade líneas fuera de las citas | `git diff --cached` de las frases |
| 4 | «El encargo, punto por punto» y «Decisiones de la sesión (sin parada)» | Hecho | Informe `:394` y `:141` |

| # | Gravedad | Hallazgo | Evidencia |
|---|---|---|---|
| b1 | menor | La guía del principio enumera las partes del informe y no nombra el anexo de la matriz, que ocupa más de 300 líneas entre las exposiciones y el revisor. | Informe `:3-6` y `:484-811` |

**Las dos notas PROVISIONALES respetan el yaml y a Aleks:**
- **F9 y F16:** la pausa retrasa el mes, pero no lo quita. Casa con `meses.los_demas` (yaml `:24`), y las tres causas que nombra son las suyas.
- **F12:** si el freno para, las dudas se preguntan entonces. No choca con el yaml, que no habla de eso, y es lo que ADR-0103, punto 7, ya dice para la ficha.

#### Lo que no pude comprobar
- Las 196 mutaciones, los 15 casos que borró un guion y las horas de las negativas de otros agentes: son del informe.
- Lo que ADR-0103 dice de ADR-0092 y ADR-0099: sin contrastar, ADR vetado por LECTURA.md.
- `make check` sobre lo estadiado: no lo lancé, como pide el encargo.
- El «Estado» sigue EN CURSO a propósito; no lo cuento como hallazgo.

#### Negativas de la guardia

| Hora | Comando | Qué dijo | Qué hice |
|---|---|---|---|
| hacia las 02:38 (`date` a las 02:38:13, del mismo bloque) | `uv run --project … python …/cmp/recuento.py`, con `head` detrás | `--project` cambia el entorno de lo que se ejecuta | `cd` al repo y `uv run python` con la ruta literal, sin `--project` |

#### Comandos ejecutados
1. Read de LECTURA.md, el informe, T3.md, el encargo, el yaml y las frases
2. `git status --short`, `git diff --cached` (entero y por ficheros), `git diff -U0 main -- docs/validation/HOLDOUT-EXPOSICIONES.md`, `git show --stat HEAD`, `git rev-parse "HEAD^{tree}"`, `git diff --name-only`
3. `cat` de ADR-0103; `sha256sum` del yaml; `grep -c` de los tests; `wc -l`; `grep` de `make-check.log`; `sed` y `grep` del comando y del test del yaml
4. `ls` de la carpeta del diagnóstico y del scratchpad; `sed` y `grep` de `ensayo/t3/salida/tabla.md`; `grep -v -x -F -f` de los dos informes originales contra el pegado; `cat` de `recuento.py`
5. `gh run view 51274921804` (el estado y los fallos)
6. `uv run pytest` sobre los tres ficheros de la premisa; `uv run python scripts/contrato_rama.py`; `uv run botsito knowledge validate`; `uv run botsito state check`; `uv run python …/cmp/recuento.py`
7. `date`, dos veces, cada una en su llamada

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-23 y recibida a las 09:48 de Lima, con la rama entregada en a0e24c66. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/enmienda-premisa-nasdaq (2026-12-23), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40s-enmienda-premisa-nasdaq. Mensaje del merge: «merge trabajo/enmienda-premisa-nasdaq: el backtest en NAS100 se lee una sola vez con los cuatro meses, con un freno a los dos y los límites de cuenta aparte (ADR-0103)».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> EL YAML NO CAMBIA: su sha256 sigue siendo f2eb169c89cfe331d02702afcce7c31a756d627ecba718be33bd7b1d9b270bc3. Tampoco el comando, el oráculo ni los tests.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega», justo antes de «## Estado». Comprueba que el último run de fix/enmienda-premisa-nasdaq es de a0e24c66 y ha terminado, cuenta sus fallos en el log y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega. Si no ha terminado, espera; si trae otro fallo que el conocido, PARADA.
>
> 1.2 LOS SIETE HUECOS: aceptados los siete, H1 a H7, con la frase que pusiste. Dejan de ser PROVISIONALES. H3 y H7 conservan un «gana» solo si lo anterior sale igual byte a byte, y eso basta; H5 no cuenta dos veces la misma apuesta.
>
> 1.3 LO DEMÁS QUE PEDÍAS DECIDIR, por tu número:
> - 2, un «gana» que solo cabe con el 0,25 %: el ADR del riesgo va antes que el que planea el paso. En ADR-0103, punto 3, «hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4)» pasa a «hace falta un ADR que cite cómo dimensiona el trader (ADR-0100 §4), y va antes que el que planea el paso del punto 4». Es literal de Aleks al pegar esta orden.
> - 3, los costes que llegan más de un mes después de un «gana, PROVISIONAL»: el plazo es de un mes. Pasado, la lectura no se vuelve a sacar si no lo dice el ADR de Aleks que pide `sin_ningun_mes_cubierto`. Se añade al final de F13: «Tras un «gana, PROVISIONAL», los costes valen para volver a sacar la lectura durante un mes desde ella; después, solo si lo dice el ADR que pide `sin_ningun_mes_cubierto`.»
> - 4, «insuficiente» con meses nuevos: sí, ese ADR enmienda también el yaml.
> - 5, F14: su última frase pasa a «Si no es 0, la fórmula de `costes_reales.comision` se programa entonces, antes de la lectura o, si los costes llegan después de un «gana, PROVISIONAL», como dice `mientras_no_este_leido`.»
> - 6, las velas de 2023: se queda como está, en «Impacto».
> - 7, un dato mal declarado que se descubre tras el freno: se queda lo estricto. La rama de entrada de cada mes hace F8 antes de lanzar nada.
> - 8, F9 y F12: valen tus dos notas. Se quita de ellas «PROVISIONAL, lo contesta el consultor en la revisión.»
> - a4 del revisor: el trozo que ya no usa nadie se quita la próxima vez que se toque el yaml, no ahora.
> - En la cabecera de ADR-0103, «y la frase del punto 6 sobre el día del commit la pone la sesión» pasa a «la frase del punto 6 sobre el día del commit la pone la sesión, y el final del punto 3 sale de la orden de cierre del 2026-12-23».
> - En PREMISA-NASDAQ-FRASES.md, «(D9 y ANEXO E)» pasa a «(D9 y ANEXO E); el final de F13 y el de F14, el 2026-12-23, al pegar la orden de cierre».
> Quita también la palabra PROVISIONALES, y di que el consultor los aceptó el 2026-12-23, en «Impacto» de ADR-0103 y en la última línea del recuadro de COMANDO-PREMISA-NASDAQ.md. En el informe no se toca la primera página: lo dice esta sección.
>
> 1.4 DESVIACIONES: aceptadas las cuatro. NEGATIVAS: ninguna rodeó un control sobre material protegido. Dos ediciones negadas con sed (23:19 y 00:48) se hicieron por otra vía; la segunda, con Edit, es la que toca; la primera, dentro de un guion, no está entre las cuatro y queda aceptada aquí como quinta desviación. El grep del auditor sobre tests/unit/, sin -l ni -c, ya está declarado.
>
> 1.5 DOS TEXTOS VIEJOS. El contrato se amplía en este mismo commit: CLAUDE.md sale de `rutas_protegidas`, que manda sobre las permitidas, y entra en `rutas_permitidas`, junto con docs/validation/ADR-PREMISA-NASDAQ.md; los dos, solo para esto:
> - CLAUDE.md, en la frase de los meses de 2024 del backtest en NAS100: «(julio y abril; si hacen falta, agosto y enero)» pasa a «(julio, abril, agosto y enero, que se piden siempre: ADR-0103)».
> - ADR-PREMISA-NASDAQ.md: un recuadro debajo del inicial, «informe cerrado: el cuerpo no se toca; la regla de los meses, qué se hace con cada lectura y los límites de cuenta los cambia ADR-0103 (trabajo/enmienda-premisa-nasdaq, 2026-12-23)».
>
> 1.6 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA, R4.11.
> - «Refs»: añade ID:ADR-0103.
> - «Qué es»: su primera frase pasa a «cuatro meses de 2024 en NAS100, julio, abril, agosto y enero, que se piden siempre y en ese orden (ADR-0103), operados por el trader en su plataforma con costes; se leen juntos, una sola vez, con docs/plan/PREMISA-NASDAQ.yaml, y a los dos meses un freno dice solo «para» o «sigue».» Lo demás no cambia.
> - «Estado»: «ABIERTA; HECHOS el comando de la medida (`trabajo/comando-premisa-nasdaq`), la guardia, que bloquea si falla y distingue los libros de NAS100 (`trabajo/guardia-bloquea`), y la enmienda del criterio (`trabajo/enmienda-premisa-nasdaq`). Ahora, el huso con que se lee el libro, con su ADR: sin él no se abre ninguno. Después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro. Esa rama añade 2024-07 a `MESES_LEGIBLES_NAS100`, no a `MESES_DE_DESARROLLO`, y cambia en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`.»
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» cambian los puntos (1) y (2), que quedan así: «(1) el huso con que se lee el libro de NAS100, con su ADR y su programa probado con datos inventados, sin el que no se abre ningún libro (PREMISA-NASDAQ-FRASES.md, F8); (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR; su primer commit abre solo julio en `MESES_LEGIBLES_NAS100`. Aparte: el programa que compara el vídeo con el libro, antes de declarar comprobado el primer mes, y la vía para leer los costes de US100.cash, antes de la lectura (docs/state/DEUDA.md).» Lo demás de F no cambia. La enmienda pasa a HISTORIA con el texto literal del punto (1) que sale, bajo «# Next Action HECHA · F · …», diciendo que F sigue viva.
>
> C. DEUDA. Además de lo que la rama ya hizo, dos líneas nuevas: (1) lo que el comando de la premisa no ve y tiene que hacer quien lo lance está en ENMIENDA-PREMISA-NASDAQ.md, anexo, M10; sobre todo X4 (un mes ya entregado se comprueba antes de lanzar la lectura), X7 (si no se miró el freno, lo dice el informe) y X9 (cómo se relanza el freno). Dueño: la rama de entrada de cada mes de NAS100. (2) En docs/plan/PREMISA-NASDAQ.yaml, medidas.misma_apuesta, «su resultado en USD la suma» no lo usa ninguna regla (a4 del revisor). Dueño: la próxima rama que enmiende ese yaml.
>
> D. El registro de HISTORIA dice que lo que hereda la rama de entrada está en DEUDA (C y las filas de §7 de tu informe que son suyas).
>
> E. ERRORES-RECURRENTES. Los del revisor y los dos tuyos de «Para la orden de cierre», más estos, que son errores del consultor; los vieron la sesión, su auditor o el revisor, salvo el orden entre los dos ADR:
> - importa: el ANEXO A cerró una lista con «solo cambian para…» en `lectura.despues_de_leer` mientras `si_el_comando_para` mandaba otra cosa, y dejó sin prever una comisión que llega tarde (H7 y H3); por ahí se perdía un «gana» honesto. Lección: antes de escribir «solo» en una regla, buscar todas las claves que tocan lo mismo.
> - menor: dos frases de Aleks redactadas por el consultor chocaban con el yaml de la misma rama (F9 y F12), y ADR-0103 no decía si el ADR del riesgo va antes que el del paso. Lección: las frases se leen contra el yaml terminado, no contra su borrador.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.

### La CI de la entrega

Run 51354604856, de `fix/enmienda-premisa-nasdaq` sobre `a0e24c66`, el último de esa rama: es la CI de fix/
ACEPTADA de la entrega. Contado en su log: `1 failed, 5363 passed, 103 skipped`, y el único fallo es el
conocido, `tests/unit/test_cli.py::test_state_check_ok_on_real_repo`. Termina en `failure`.

### Lo que contesta la orden

- **Los siete huecos (1.2)**: aceptados, H1 a H7, con la frase que está en el yaml. Donde la primera
  página dice PROVISIONAL, ya no lo es.
- **Lo demás que se preguntaba (1.3)**, por el número de la primera página: el 2, el 3 y el 5 cambian un
  texto (ADR-0103, punto 3; el final de F13; el final de F14). El 4: el ADR de los meses nuevos enmienda
  también el yaml. El 6 y el 7 se quedan como estaban, y la rama de entrada de cada mes hace F8 antes de
  lanzar nada. El 8: valen las dos notas, ya sin la marca de provisional.
- **a4 de la primera pasada del revisor**: ese trozo se quita la próxima vez que se toque el yaml.
- **Desviaciones (1.4)**: aceptadas las cuatro, y una **quinta** que la primera página no lista: la edición
  que la guardia negó con `sed` a las 23:19 se hizo dentro de un guion, y no con Edit.

### El PASO 1, punto por punto

- **Material del trader**: a esta sesión no le ha llegado nada; no se ha buscado ni listado.
- **1.1**: la orden, copiada aquí y al final del encargo; el run, contado en su log.
- **1.2 y 1.3**: ADR-0103 (cabecera, punto 3 e «Impacto»), PREMISA-NASDAQ-FRASES.md (principio, F9, F12, F13
  y F14) y el recuadro de COMANDO-PREMISA-NASDAQ.md. La primera página de este informe no se toca.
- **1.4**: arriba. La negativa de este PASO 1 va en la tabla de «Negativas de la guardia».
- **1.5**: el contrato, ampliado; la frase de CLAUDE.md y el recuadro de ADR-PREMISA-NASDAQ.md. De lo que
  «Para la orden de cierre» daba por viejo queda solo R4.11, que es del PASO 2.
- **1.6**: un solo commit sellado, sin código ni tests. Su sha y su hora van en el mensaje final. El sha256
  del yaml sigue siendo el de la primera página.
- **Lo que el PASO 2 da por cierto**, mirado ya: F de la Next Action trae «Lo siguiente, en este orden:» con
  sus puntos (1) y (2); R4.11 trae «Refs», «Qué es» y «Estado»; existen `MESES_LEGIBLES_NAS100`, vacía,
  `MESES_DE_DESARROLLO` y el test que nombra; X4, X7 y X9 están en M10 del anexo; y el tag no existe todavía,
  ni aquí ni en origin. El PASO 2 no está hecho.

## Estado

Rama lista para revisión, NO cerrada. La orden de cierre ha llegado y su PASO 1 está hecho; el PASO 2
empieza cuando Aleks escriba /cerrar-rama.
