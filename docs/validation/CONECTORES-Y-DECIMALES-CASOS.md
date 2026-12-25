# CONECTORES-Y-DECIMALES-CASOS · La tabla cerrada de los decimales con ruido

Esta tabla dice, caso a caso, qué tiene que dar `scripts/medir_premisa_nasdaq.py` cuando el libro
guarda un precio con ruido en los decimales (D2 de `docs/encargos/trabajo-conectores-y-decimales.md`).
La inventó, antes de que se escribiera el programa, un agente que no escribió ni la regla ni el
programa. **Ningún precio es del trader**: todos son inventados. Lo que da cada caso se dedujo a mano
del guion de antes de la rama más la regla, y la cuenta se hizo con aritmética exacta.

La regla: el precio de una celda (entrada, stop inicial y salida) se lee como el múltiplo de
`unidad_minima` más cercano, si está a una millonésima de `unidad_minima` o menos, el límite incluido.
Si está más lejos, se lee tal cual, y para donde ya paraba. El resultado en USD no se toca.

Cómo se lee cada campo:

- `unidad_minima`: la declarada del mes.
- `filas`: las del libro, en su orden y todas del mismo mes. Los valores son el texto de la celda, y
  `""` es una celda vacía. Dos filas de la misma apuesta llevan la misma `hora`. El día y el instante
  de la salida no los da la tabla: los pone el test, válidos.
- `sin_llenar` y `sin_llenar_repetidas`: lo que declara la rama de entrada.
- `da.error`: `""` si el libro se lee. Si para, el identificador y, cuando es de una celda, el papel y
  la causa como los escribe el guion, sin el mes.
- `da.leidos`: entrada, stop y salida de cada fila llenada, sin juntar y en el orden del libro; `""` si
  no hay stop. Se comparan por su valor exacto, no por su texto: `19000.00` y `19000` son lo mismo.
  Lista vacía si para.
- `da.apuestas`: las operaciones que quedan tras juntar las filas de una misma apuesta; 0 si para.
- `da.celdas_con_ruido`: las celdas de precio de las filas del mes, llenadas o no, cuyo valor leído no
  es el escrito. Un cero de más o un exponente no cambian el valor, y no cuentan. 0 si para.

```yaml
casos:
  # ---------------------------------------------------------------- controles sin ruido
  - id: control-limpio
    prueba: "sin ruido, todo se lee como está escrito"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: control-dos-salidas-misma-apuesta
    prueba: "sin ruido, dos filas con la misma entrada y el mismo stop son una apuesta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.99", salida: "19010.35", usd: "50"}
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.99", salida: "19020.01", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19010.35"], ["18999.99", "18989.99", "19020.01"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: control-un-escalon-son-dos-apuestas
    prueba: "un escalón entero de diferencia en la entrada no es ruido: son dos apuestas"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:00", direccion: buy, entrada: "19000.01", stop: "18990.00", salida: "19010.00", usd: "99.90"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"], ["19000.01", "18990.00", "19010.00"]]
      apuestas: 2
      celdas_con_ruido: 0
  - id: ceros-de-mas
    prueba: "los ceros de más no cambian el valor y no son ruido"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.990", stop: "18989.99000000000", salida: "19010.0", usd: "100.10"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- ruido por papel
  - id: entrada-ruido-arriba
    prueba: "ruido de ordenador por arriba en la entrada; la D solo sale entera al quitarlo"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.990000000002", stop: "18989.99", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: entrada-ruido-abajo
    prueba: "ruido de ordenador por abajo en la entrada"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.989999999998", stop: "18989.99", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: stop-ruido-arriba
    prueba: "ruido por arriba solo en el stop inicial"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.990000000002", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: salida-ruido-arriba
    prueba: "ruido por arriba solo en la salida: nunca paró, y ahora se lee limpia"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19020.010000000002", usd: "200.10"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19020.01"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: venta-ruido-en-las-tres
    prueba: "una venta con ruido en los tres precios, por arriba y por abajo"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: sell, entrada: "18999.989999999998", stop: "19010.350000000002", salida: "18975.049999999999", usd: "249.40"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "19010.35", "18975.05"]]
      apuestas: 1
      celdas_con_ruido: 3
  - id: d-solo-entera-al-quitar-el-ruido
    prueba: "ruido opuesto en la entrada y en el stop: la D solo da unidades enteras sin él"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.100000000002", stop: "18990.099999999999", salida: "19010.10", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.10", "18990.10", "19010.10"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: ruido-de-unas-cuantas-sumas
    prueba: "ruido inventado, mil veces mayor que el de un ordenador y aún dentro del margen"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.990000003", stop: "18989.989999996", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 2

  # ---------------------------------------------------------------- el límite
  - id: limite-arriba-entrada
    prueba: "justo en el límite por arriba (0,00000001) se quita"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99000001", stop: "18989.99", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: limite-abajo-stop
    prueba: "justo en el límite por abajo se quita"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.98999999", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: pasado-el-limite-arriba-entrada
    prueba: "un paso más allá del límite por arriba se lee tal cual, y la D para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.990000011", stop: "18989.99", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/unidad"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: pasado-el-limite-abajo-stop
    prueba: "un paso más allá del límite por abajo se lee tal cual, y la D para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.989999989", salida: "19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/unidad"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: pasado-el-limite-arriba-salida
    prueba: "la salida un paso más allá por arriba se lee tal cual y no para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.000000011", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.000000011"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: pasado-el-limite-abajo-salida
    prueba: "la salida un paso más allá por abajo se lee tal cual y no para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19009.999999989", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19009.999999989"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: pasado-el-limite-por-un-pelo
    prueba: "pasa del límite en la cifra 31 tras la coma: solo una cuenta exacta lo ve, y se lee tal cual"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.0000000100000000000000000000001", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.0000000100000000000000000000001"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: ruido-igual-pasado-el-limite
    prueba: "el mismo desvío en la entrada y en el stop, pasado el límite: la D es 10 exactos, no para y se lee tal cual"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00000005", stop: "18990.00000005", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00000005", "18990.00000005", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- dos filas de la misma apuesta
  - id: iguales-una-con-ruido
    prueba: "dos filas iguales, una con ruido en la entrada: una sola apuesta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.99", salida: "19009.99", usd: "50"}
      - {hora: "10:00", direccion: buy, entrada: "18999.990000000002", stop: "18989.99", salida: "19009.99", usd: "50"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"], ["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: iguales-con-la-d-ya-entera
    prueba: "el mismo ruido en la entrada y en el stop de la segunda: antes no paraba y contaba dos apuestas; ahora es una"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "50"}
      - {hora: "10:00", direccion: buy, entrada: "19000.000000000004", stop: "18990.000000000004", salida: "19020.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"], ["19000.00", "18990.00", "19020.00"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: iguales-ruido-distinto
    prueba: "dos filas iguales con ruido distinto, una por arriba y otra por abajo: una sola apuesta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: sell, entrada: "18999.990000000002", stop: "19010.349999999999", salida: "18989.99", usd: "50"}
      - {hora: "10:00", direccion: sell, entrada: "18999.989999999998", stop: "19010.350000000002", salida: "18989.99", usd: "50"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "19010.35", "18989.99"], ["18999.99", "19010.35", "18989.99"]]
      apuestas: 1
      celdas_con_ruido: 4
  - id: casi-iguales-pasado-el-limite
    prueba: "la segunda se desvía más del límite, con la D entera: se lee tal cual y son dos apuestas"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "50"}
      - {hora: "10:00", direccion: buy, entrada: "19000.00000005", stop: "18990.00000005", salida: "19010.00", usd: "50"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"], ["19000.00000005", "18990.00000005", "19010.00"]]
      apuestas: 2
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- filas sin llenar
  - id: sin-llenar-repite-declarada
    prueba: "una sin llenar con ruido repite otra llenada, y así se declara"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.99", salida: "19009.99", usd: "100"}
      - {hora: "10:00", direccion: buy, entrada: "18999.990000000002", stop: "18989.989999999998", salida: "", usd: ""}
    sin_llenar: 1
    sin_llenar_repetidas: 1
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: sin-llenar-repite-sin-declarar
    prueba: "la misma, sin declarar que repite: para, porque puede ser una posición abierta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "18989.99", salida: "19009.99", usd: "100"}
      - {hora: "10:00", direccion: buy, entrada: "18999.990000000002", stop: "18989.989999999998", salida: "", usd: ""}
    sin_llenar: 1
    sin_llenar_repetidas: 0
    da:
      error: "libro/recuento"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: sin-llenar-no-repite
    prueba: "una sin llenar con ruido que no repite ninguna: se lee, y su celda con ruido cuenta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:30", direccion: buy, entrada: "18975.049999999999", stop: "18965.05", salida: "", usd: ""}
    sin_llenar: 1
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: sin-llenar-pasado-el-limite-no-repite
    prueba: "una sin llenar que se desvía más del límite no repite la llenada, y no es ruido"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:00", direccion: buy, entrada: "19000.00000005", stop: "18990.00", salida: "", usd: ""}
    sin_llenar: 1
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- la salida casi 0
  - id: salida-casi-0-sin-resultado
    prueba: "una salida casi 0 y negativa, sin resultado, es 0: la fila está sin llenar"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:30", direccion: buy, entrada: "19005.00", stop: "18995.00", salida: "-1.4551970739518083e-12", usd: ""}
    sin_llenar: 1
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: salida-casi-0-resultado-0-repite
    prueba: "una salida casi 0 con resultado 0 está sin llenar, y repite la llenada"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "0.000000000002", usd: "0"}
    sin_llenar: 1
    sin_llenar_repetidas: 1
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: salida-casi-0-sin-declarar
    prueba: "una salida casi 0 con resultado 0, sin declararla sin llenar: no cuadra el recuento"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.00", usd: "100"}
      - {hora: "10:30", direccion: buy, entrada: "19005.00", stop: "18995.00", salida: "0.000000000002", usd: "0"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/recuento"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: salida-casi-0-con-resultado
    prueba: "una salida casi 0 con resultado es una salida a 0 de una fila llenada: para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "0.000000000002", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/celda · la salida: vacía o a 0; puede ser una posición que sigue abierta (remuestreo.mes_sin_terminar)"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: salida-pequena-pasado-el-limite
    prueba: "una salida pequeña pero a más del límite de 0 no es 0: se lee tal cual, como antes"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: sell, entrada: "19000.00", stop: "19010.00", salida: "0.00000002", usd: "190000"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "19010.00", "0.00000002"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: resultado-casi-0-no-se-toca
    prueba: "el resultado en USD no se limpia: casi 0 no es 0, la fila cuenta como llenada y para en su salida vacía"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "", usd: "0.000000000002"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/celda · la salida: vacía o a 0; puede ser una posición que sigue abierta (remuestreo.mes_sin_terminar)"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- 0 o negativo con ruido
  - id: entrada-casi-0
    prueba: "una entrada casi 0 es 0: no es un precio positivo"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "0.0000000001", stop: "18990.00", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/celda · la entrada: no positivo"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: stop-casi-0
    prueba: "un stop casi 0 es 0, y un stop a 0 no es una fila sin stop: para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "5.551115123125783e-17", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/celda · el stop inicial: no positivo"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: salida-negativa-con-ruido
    prueba: "una salida negativa con ruido sigue siendo negativa: para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "-19010.000000000004", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/celda · la salida: no positivo"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- tres decimales de verdad
  - id: tres-decimales-entrada
    prueba: "tres decimales de verdad en la entrada no son ruido: la D para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.005", stop: "18990.00", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/unidad"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: tres-decimales-stop
    prueba: "tres decimales de verdad en el stop no son ruido: la D para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18989.999", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/unidad"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: tres-decimales-salida
    prueba: "tres decimales de verdad en la salida se leen tal cual y no paran"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.00", stop: "18990.00", salida: "19010.001", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.00", "18990.00", "19010.001"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: tres-decimales-iguales-en-entrada-y-stop
    prueba: "el mismo tercer decimal en la entrada y en el stop: la D es entera, no para y se leen tal cual"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.005", stop: "18990.005", salida: "19010.00", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.005", "18990.005", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0

  # ---------------------------------------------------------------- exponente, espacios, sin stop
  - id: exponente-sin-ruido
    prueba: "la notación con exponente, sin ruido, no cambia el valor y no cuenta"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "1.899999E4", stop: "1898999e-2", salida: "1.901E+4", usd: "100.10"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 0
  - id: exponente-con-ruido
    prueba: "la notación con exponente, con ruido por arriba y por abajo"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "1.8999990000000002E4", stop: "1.8989989999999998e+4", salida: "1.901E4", usd: "100.10"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19010.00"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: espacios-alrededor
    prueba: "los espacios se quitan como antes; la entrada tiene ruido y la salida no"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: " 18999.990000000002 ", stop: "18989.99 ", salida: " 19009.99", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "18989.99", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: sin-stop-con-ruido
    prueba: "sin stop inicial, el ruido de la entrada y de la salida se quita igual"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.990000000002", stop: "", salida: "19010.349999999999", usd: "103.60"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "", "19010.35"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: sin-stop-iguales-una-con-ruido
    prueba: "dos filas iguales sin stop, una con ruido: antes no paraba y contaba dos apuestas; ahora es una"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "18999.99", stop: "", salida: "19009.99", usd: "50"}
      - {hora: "10:00", direccion: buy, entrada: "18999.989999999998", stop: "", salida: "19009.99", usd: "50"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["18999.99", "", "19009.99"], ["18999.99", "", "19009.99"]]
      apuestas: 1
      celdas_con_ruido: 1

  # ---------------------------------------------------------------- otra unidad mínima
  - id: unidad-0.25
    prueba: "con 0,25: ruido de ordenador en la entrada, y la salida justo en su límite (0,00000025)"
    unidad_minima: "0.25"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "17000.250000000004", stop: "16990.50", salida: "17020.75000025", usd: "205"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["17000.25", "16990.50", "17020.75"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: unidad-0.1
    prueba: "con 0,1, un desvío de 0,00000005 está dentro del margen y se quita"
    unidad_minima: "0.1"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.10000005", stop: "18990.1", salida: "19010.1", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000.1", "18990.1", "19010.1"]]
      apuestas: 1
      celdas_con_ruido: 1
  - id: mismo-libro-con-unidad-0.01
    prueba: "el mismo libro con 0,01: el margen es diez veces menor, se lee tal cual y para"
    unidad_minima: "0.01"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.10000005", stop: "18990.1", salida: "19010.1", usd: "100"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: "libro/unidad"
      leidos: []
      apuestas: 0
      celdas_con_ruido: 0
  - id: unidad-1
    prueba: "con 1: la entrada justo en su límite (0,000001) se quita, y una salida a medio escalón se lee tal cual"
    unidad_minima: "1"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "19000.000001", stop: "18989.999999999996", salida: "19010.5", usd: "105"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["19000", "18990", "19010.5"]]
      apuestas: 1
      celdas_con_ruido: 2
  - id: unidad-0.05
    prueba: "con 0,05: ruido en la entrada y en el stop, y una salida que no es múltiplo se lee tal cual"
    unidad_minima: "0.05"
    filas:
      - {hora: "10:00", direccion: buy, entrada: "17000.150000000001", stop: "16990.049999999999", salida: "17012.32", usd: "121.70"}
    sin_llenar: 0
    sin_llenar_repetidas: 0
    da:
      error: ""
      leidos: [["17000.15", "16990.05", "17012.32"]]
      apuestas: 1
      celdas_con_ruido: 2
```

## Lo que la regla no contesta

Ninguno: la regla da una sola respuesta para cada caso de la tabla, y la de todo desvío mayor que el
límite es la estricta, «leerlo tal cual». Quedan dos precisiones, que no cambian ningún precio leído, y
un aviso:

- **Qué cuenta como celda con ruido.** La regla dice «cuántas celdas» y no dice cuáles. Aquí se fija:
  las tres de precio de las filas del mes, llenadas o no, y solo si cambia el valor. Un cero de más o un
  exponente no cuentan, y un desvío mayor que el límite tampoco, porque se leyó tal cual.
- **Una salida pequeña que pasa del límite** (`salida-pequena-pasado-el-limite`). Se lee tal cual y no
  para, porque antes tampoco paraba. Es la salida estricta, aunque el precio sea absurdo.
- **Aviso: el margen crece con la unidad declarada.** Con las unidades de la tabla no alcanza a ningún
  precio de verdad. La declaración, sin embargo, admite cualquier número mayor que cero: con una unidad
  de 10000 el margen sería 0,01, y un 20000.01 de verdad se leería 20000. La regla lo contesta (lo
  acerca), así que no es un hueco, pero depende de que la unidad esté bien declarada.
