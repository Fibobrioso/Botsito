# ENMIENDA-PREMISA-NASDAQ · Cuatro meses, una sola lectura y los límites de cuenta aparte

> Informe de la rama `trabajo/enmienda-premisa-nasdaq`. Primero la página que manda leer el encargo;
> después la base, la 0.0 y el auditor, los textos, el comando con su oráculo y sus tests, la
> simulación, lo que queda para después, las negativas y las exposiciones; y al final el revisor y
> `## Estado`. La declaración de ejemplo va detrás de §4.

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
| H1 | `lectura.freno.cuando` | con los cuatro meses ya declarados, el freno no se mira («…o no queda ninguno por declarar, no se mira») | mirarlo también en esos 17 estados de 376; enero podría ser uno de sus dos meses |
| H2 | `costes_reales.cuando_se_leen` | «una insuficiente no los necesita» | negarse a decir «insuficiente» hasta tener los costes o el escrito de Aleks |
| H3 | `costes_reales.mientras_no_este_leido` | programar la comisión después de un «gana, PROVISIONAL» no es cambiar el comando, si la lectura de antes, relanzada, sale igual byte a byte | una comisión distinta de 0 que llega tarde quita el «gana» |
| H4 | `medidas.misma_apuesta` | la suma en dólares también va fila a fila («salvo medidas.control y medidas.en_dolares») | por apuesta junta; puede dar un «gana» que fila a fila no sale |
| H5 | `medidas.misma_apuesta` | «dos sin stop inicial cuentan como el mismo, también en medidas.sin_llenar» | cada fila sin stop es una operación; tumba antes el mes por el 5 % |
| H6 | `imprime_sin_lectura` | el margen se mira con `condiciones.riesgo_por_operacion`, el 0,5 % | una línea por cada riesgo |
| H7 | `lectura.despues_de_leer` | entre el freno y la lectura, el comando también puede cambiar «por si_el_comando_para», si el freno relanzado sale igual byte a byte | un fallo del código arreglado tras el freno cuenta como caso tardío y quita el «gana» |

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
   comando.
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
terminado: los 27 casos del ANEXO C, los bordes por grupos y los 625 estados posibles de los cuatro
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

**El oráculo** lo escribió otro agente desde el yaml y la matriz, sin ver el comando ni el código del
diagnóstico. Sí tenía, igual que el del comando, una hoja mía con las claves de la declaración y el texto
de cada línea; los dos podían equivocarse igual en lo que esa hoja dijera mal.

**La comparación.** 18.460 casos inventados al azar, con los 625 estados, los dos modos y los tres tipos
de costes; 400 de ellos de punta a punta con libros en disco y 60 con las 10.000 réplicas.
**Ninguna diferencia de código, de cifra ni de lectura.** Salieron 2.680 «gana», 2.140 «no gana», 2.476
no concluyentes, 3.090 insuficientes, 697 «antes de leer», 629 «para» y 1.459 «sigue». Los casos no
admisibles (996) el oráculo no los juzga: ahí el comando dio siempre su error. Dos diferencias de
**texto** (los avisos de `fuera-maximo` y de `comision`) y un mensaje flojo del comando (la posición
abierta) se corrigieron después; los dos textos del oráculo se igualaron a los del comando porque eran
mejores redacciones de la misma regla, y ninguna cifra se movió. El agente que comparó rompió además 24
reglas del comando y el azar cazó 23; la otra la caza un caso hecho a mano. Con los textos ya corregidos se compararon otros 7.000 casos al azar, línea a línea y sin igualar nada:
0 diferencias.

**Los tests.** `test_premisa_nasdaq.py`, 9 funciones; `test_medir_premisa_nasdaq.py`, 130 (eran 117); y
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

`simular.py` del diagnóstico, ampliado fuera del repo con el freno y con «julio y abril peores»: 10.000
repeticiones por caso (se pedían 4.000), 2.000 réplicas, 50 operaciones al mes, y sin límites de cuenta.
La tabla entera está en ADR-0103, «El problema». Lo que miraban las dos PARADAS, con meses iguales, sin y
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
- Los errores de esta rama, para `docs/runbooks/ERRORES-RECURRENTES.md`: un guion que arreglaba un test borró de paso 15 casos y todo siguió en verde; lo delató el recuento de
casos, no el resultado. Después de editar tests con un guion se mira el `git diff` de las líneas que
salen.
- Esta rama no paga ninguna deuda.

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

## Exposiciones

Las filas del 2026-12-22 y del 2026-12-23 en `docs/validation/HOLDOUT-EXPOSICIONES.md`: lo que leen los
`make check` de la rama. No se abrió, listó ni buscó nada del trader, y no llegó ningún libro ni vídeo.
El auditor declaró un `grep -n` de una sola palabra sobre los ficheros de `tests/unit/`, forma que
LECTURA.md solo admite con `-l` o `-c`; no imprimió ninguna línea de la carpeta.

## Estado

EN CURSO.
