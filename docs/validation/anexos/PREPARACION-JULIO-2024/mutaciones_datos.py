"""Las mutaciones con que se vio rojo cada test de la rama con su arreglo deshecho
(PREPARACION-JULIO-2024.md, «Cada test y cómo se vio rojo»): las de test_medir_premisa_costes.py
mutan el comando, y las de test_medida_costes_2024.py, el criterio o un yaml al que remite.

Es SOLO DATOS: no ejecuta nada. Lo lee `generar_runner.py`, que escribe un guion con cada paso
literal (el fichero, el cambio y la orden de pytest), como pide la guardia de Claude Code; ese
guion trabaja en un clon desechable de `git worktree add --detach`, fuera del repo y de AppData
(`C:/Users/USER/mut-preparacion-julio-2024`), cambia una vez un fichero del clon, corre los tests
que lo deben cazar, apunta si fallan y lo restaura. Los ficheros de tests del clon, los del arbol.
"""

from __future__ import annotations

GUION = "scripts/medir_premisa_costes.py"
TESTS = "tests/unit/test_medir_premisa_costes.py"
TESTS_YAML = "tests/unit/test_medida_costes_2024.py"

# (nombre, texto del arreglo, texto deshecho, tests que lo cazan)
MUTACIONES = [
    (
        "lectura de §4: esperanza >= minima pasa a >",
        "and esperanza >= esperanza_min",
        "and esperanza > esperanza_min",
        ["test_las_tres_lecturas_de_4_con_cifras_de_mano"],
    ),
    (
        "lectura de §4: el percentil alto bajo el umbral ya no da no_gana",
        "or (alto is not None and alto < alto_minimo),",
        "or False,",
        ["test_las_tres_lecturas_de_4_con_cifras_de_mano"],
    ),
    (
        "ADR-0101: la lectura de la medida es la de tal_cual",
        "    if len(distintas) == 1:\n        return next(iter(distintas)), False\n",
        "    if True:\n        return next(iter(lecturas.values())), False\n",
        ["test_las_dos_formas_del_spread_por_adr_0101",
         "test_las_dos_formas_que_dan_lecturas_distintas"],
    ),
    (
        "la mediana: el central de los pares, sin la media",
        "    return (Decimal(orden[n // 2 - 1]) + Decimal(orden[n // 2])) / 2\n",
        "    return Decimal(orden[n // 2])\n",
        ["test_la_mediana_tiene_la_forma_de_la_de_premisa"],
    ),
    (
        "sin declaracion: calcula igual",
        "    if declaracion is None:\n        return NO_CALCULA,",
        "    if False:\n        return NO_CALCULA,",
        ["test_sin_declaracion_no_calcula"],
    ),
    (
        "un solo mes: no se dice",
        "    if len(decl.meses) == 1:\n",
        "    if False:\n",
        ["test_un_solo_mes_declarado_no_calcula"],
    ),
    (
        "julio no válida: se calcula",
        "    if no_validos:\n",
        "    if False:\n",
        ["test_julio_no_valida_no_calcula_y_dice_que_falto"],
    ),
    (
        "una fila de julio no operada: se calcula",
        "    if marcadas:\n",
        "    if False:\n",
        ["test_una_fila_de_julio_marcada_no_operada_no_calcula"],
    ),
    (
        "los estados: no se comprueban",
        "        if m.mes == crit.con_la_excepcion:\n            if m.cuando_vale",
        "        if False:\n            if m.cuando_vale",
        ["test_un_estado_fuera_de_los_admitidos_es_error"],
    ),
    (
        "sin stop: se mide",
        "        if not str(f.get(crit.stop_inicial) or \"\").strip():\n",
        "        if False:\n",
        ["test_una_operacion_sin_stop_queda_fuera_y_contada"],
    ),
    (
        "D igual a 0: se mide",
        "        if d == 0:\n",
        "        if False:\n",
        ["test_una_d_igual_a_0_es_error"],
    ),
    (
        "la regla 1: la fila no sale",
        "        if int(str(f[\"_orden\"])) in no_operadas:\n",
        "        if False:\n",
        ["test_una_fila_de_enero_sale_por_la_regla_1"],
    ),
    (
        "el remuestreo: solo los dias con operaciones",
        "            dias.extend(mercado)\n",
        "            dias.extend(sorted({o.dia for o in leido.medidas}))\n",
        ["test_un_dia_de_mercado_sin_operaciones_cuenta_en_el_remuestreo"],
    ),
    (
        "dia que no es de mercado: no se comprueba",
        "    if not set(str(f[\"_dia\"]) for f in filas) <= set(mercado):\n",
        "    if False:\n",
        ["test_una_fila_en_un_dia_que_no_es_de_mercado_es_error"],
    ),
    (
        "al lector, solo los dias de mercado (la letra de D4)",
        "            ruta, dias_naturales(m.mes), m.pestana,",
        "            ruta, mercado, m.pestana,",
        ["test_una_fila_en_un_dia_que_no_es_de_mercado_es_error"],
    ),
    (
        "el recuento de filas: no se comprueba",
        "    if len(filas) != m.filas:\n",
        "    if False:\n",
        ["test_el_numero_de_filas_que_no_cuadra_es_error"],
    ),
    (
        "la pestana: la de siempre en lugar de la declarada",
        "            ruta, dias_naturales(m.mes), m.pestana,",
        "            ruta, dias_naturales(m.mes), \"backtesting-analytics\",",
        ["test_otra_pestana_que_la_de_siempre"],
    ),
    (
        "el control: un P - c igual a 0 casa",
        "    casan = [o for o in ops if o.p - c != 0 and _signo(o.p - c) == o.signo_usd]\n",
        "    casan = [o for o in ops if _signo(o.p - c) in (o.signo_usd, 0)]\n",
        ["test_el_control_que_casa_el_que_no_y_el_sin_signo"],
    ),
    (
        "el control: un USD igual a 0 casa",
        "    casan = [o for o in ops if o.p - c != 0 and _signo(o.p - c) == o.signo_usd]\n",
        "    casan = [o for o in ops if o.p - c != 0 and o.signo_usd in (_signo(o.p - c), 0)]\n",
        ["test_el_control_que_casa_el_que_no_y_el_sin_signo"],
    ),
    (
        "la columna del control: no se pide al lector",
        "    esperadas += (crit.salida, m.columna_control)\n",
        "    esperadas += (crit.salida,)\n",
        ["test_la_columna_del_control_que_falta_es_error"],
    ),
    (
        "N por debajo de n_minimo: se lee igual",
        "    if len(ops) < r.n_minimo:\n",
        "    if len(ops) < 0:\n",
        ["test_n_por_debajo_de_n_minimo_da_solo_n_y_la_extension"],
    ),
    (
        "la mediana de D: en puntos",
        "        f\"mediana de D: {mediana / pip} pips{rot}\",\n",
        "        f\"mediana de D: {mediana} pips{rot}\",\n",
        ["test_gana_y_no_gana_con_las_dos_formas_iguales"],
    ),
    (
        "menos_spread: no se resta",
        "    restas = {crit.formas[0]: Decimal(0), crit.formas[1]: crit.spread_pips * pip}\n",
        "    restas = {crit.formas[0]: Decimal(0), crit.formas[1]: Decimal(0)}\n",
        ["test_las_dos_formas_que_dan_lecturas_distintas"],
    ),
    (
        "la salida: cada R por operacion",
        "            lecturas[forma] = res.lectura\n",
        "            lecturas[forma] = res.lectura\n"
        "            lineas.extend(f\"{x:+.3f}\" for x in rs)\n",
        ["test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion"],
    ),
    (
        "la salida: sin el rotulo",
        "    rot = f\"  [{crit.rotulo}]\"\n",
        "    rot = \"\"\n",
        ["test_la_salida_no_lleva_ningun_r_precio_ni_fecha_por_operacion",
         "test_gana_y_no_gana_con_las_dos_formas_iguales"],
    ),
]

MUTACIONES += [
    (
        "los estados de julio: no se comprueban",
        "        elif m.cuando_vale not in (crit.comprobado, crit.no_valida):\n",
        "        elif False:\n",
        ["test_un_estado_fuera_de_los_admitidos_es_error"],
    ),
    (
        "una cifra dentro del guion: el sabado como 5",
        "        if dia.weekday() < calendar.SATURDAY:\n",
        "        if dia.weekday() < 5:\n",
        ["test_el_comando_no_lleva_ninguna_cifra_ni_ningun_literal_del_criterio"],
    ),
    (
        "un literal del criterio dentro del guion: la pestana",
        "            ruta, dias_naturales(m.mes), m.pestana,",
        "            ruta, dias_naturales(m.mes), m.pestana or \"Analytics\",",
        ["test_el_comando_no_lleva_ninguna_cifra_ni_ningun_literal_del_criterio"],
    ),
]

# Las de los tests que pidio el revisor (B1 y B2), tras su informe.
MUTACIONES += [
    (
        "un mes solo con operaciones medidas: se lee igual",
        "    if len([m for m in meses if m.medidas]) == 1:\n",
        "    if False:\n",
        ["test_un_mes_solo_con_operaciones_medidas_no_da_ninguna_lectura"],
    ),
    (
        "con maximo_de_meses: la extension en lugar de insuficiente",
        "        if len(meses) < crit.maximo_de_meses:\n",
        "        if True:\n",
        ["test_con_maximo_de_meses_y_n_por_debajo_es_insuficiente"],
    ),
    (
        "un mes que no es de la extension: entra",
        " or not extension <= crit.meses_de_la_extension:\n",
        ":\n",
        ["test_un_mes_de_la_extension_entra_y_otro_no"],
    ),
    (
        "mas meses que maximo_de_meses: entran",
        "    if len(declarados) > crit.maximo_de_meses:\n",
        "    if False:\n",
        ["test_mas_meses_que_maximo_de_meses_es_error"],
    ),
    (
        "lo ilegible: pasa",
        "    if valor is None or not x.is_finite():\n",
        "    if False:\n",
        ["test_lo_ilegible_es_error"],
    ),
    (
        "la direccion ilegible: pasa",
        "        if lado not in (crit.compra, crit.venta):\n",
        "        if False:\n",
        ["test_lo_ilegible_es_error"],
    ),
    (
        "una D que no da puntos enteros: pasa",
        "        if d != d.to_integral_value():\n",
        "        if False:\n",
        ["test_lo_ilegible_es_error"],
    ),
    (
        "la cita de nunca_operados: no se busca en su fuente",
        "        if str(entrada[\"cita\"]) not in texto:\n",
        "        if False:\n",
        ["test_la_cita_de_nunca_operados_tiene_que_estar_y_cubrir_cada_mes"],
    ),
    (
        "la cita de nunca_operados: no se comprueba que cubra cada mes",
        "    if sorted(cubiertos) != sorted(declarados):\n",
        "    if False:\n",
        ["test_la_cita_de_nunca_operados_tiene_que_estar_y_cubrir_cada_mes"],
    ),
    (
        "la ruta del libro: no se comprueba",
        "    if not ruta.is_absolute() or Path(m.ruta).as_posix() != ruta.as_posix():\n",
        "    if False:\n",
        ["test_la_ruta_del_libro_es_absoluta_y_la_declarada"],
    ),
]

# Las del criterio: (fichero, nombre, arreglo, deshecho, tests de test_medida_costes_2024.py).
MUTACIONES_YAML = [
    (
        "docs/plan/MEDIDA-COSTES-2024.yaml",
        "el factor de pip a punto, distinto del registro",
        "  puntos_por_pip: 10\n",
        "  puntos_por_pip: 100\n",
        ["test_el_yaml_es_el_pre_registrado", "test_el_factor_de_pip_a_punto_es_el_del_registro"],
    ),
    (
        "docs/plan/MEDIDA-COSTES-2024.yaml",
        "el mes de la excepcion, uno que no es propuesto",
        '  con_la_excepcion: "2024-01"\n',
        '  con_la_excepcion: "2024-02"\n',
        ["test_el_mes_de_la_excepcion_es_un_propuesto_y_la_extension_sale_de_construccion"],
    ),
    (
        "docs/plan/MEDIDA-COSTES-2024.yaml",
        "una forma del spread de menos",
        "  formas_del_spread: [tal_cual, menos_spread]\n",
        "  formas_del_spread: [tal_cual]\n",
        ["test_es_la_decision_y_no_copia_ninguna_cifra_pre_registrada"],
    ),
    (
        "docs/plan/MEDIDA-COSTES-2024.yaml",
        "un salto de linea CRLF",
        "decision: ADR-0101\n",
        "decision: ADR-0101\r\n",
        ["test_el_yaml_va_con_saltos_lf"],
    ),
    (
        "docs/plan/MEDIDA-COSTES-2024.yaml",
        "un error de menos en la lista cerrada",
        "  - lo que el lector no acepta; la pestaña o las cabeceras declaradas, el sha256 declarado"
        " o su declaración en libros.yaml, o una fecha fuera de su formato declarado\n",
        "",
        ["test_es_la_decision_y_no_copia_ninguna_cifra_pre_registrada"],
    ),
    (
        "docs/plan/META-TECHO-PAREJAS.yaml",
        "una clave a la que remite, que falta",
        "  percentil_alto: 95\n",
        "  percentil_alto_otro: 95\n",
        ["test_las_claves_a_las_que_remite_existen"],
    ),
]

