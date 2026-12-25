"""La premisa en el NAS100, pre-registrada antes de que el libro del trader llegue a nadie del
proyecto (ADR-0102, punto 5, enmendado por ADR-0103 y ADR-0105;
`docs/plan/PREMISA-NASDAQ.yaml`; ramas `trabajo/adr-premisa-nasdaq`,
`trabajo/enmienda-premisa-nasdaq` y `trabajo/enmienda-respuestas-nasdaq`).

El modelo es `tests/unit/test_premisa_costes.py`: el yaml se fija por su sha256, escrito aqui, asi
que cambiar un byte exige cambiar este test a la vista en el mismo commit. Ademas se lee con el
lector estricto y se comprueban la decision, la lista de meses en su orden, las condiciones, la
operativa que manda, el plazo de lo que se le pide al trader, las siete condiciones de «Cuando
vale» con sus porcentajes, el margen de la hora al contar velas, las claves y los ordenes de la
lectura y del freno, los limites de cuenta y sus dos riesgos, lo que hereda de
MEDIDA-COSTES-2024.yaml con un veredicto por error, que las claves a las que remite existen y que no
copia ninguna cifra ya pre-registrada; lo que cambian la tercera enmienda y la cuarta, por su
frase; y varias mutaciones rompen a proposito.

Enmendado cuatro veces antes de que llegue ningun libro: dos el 2026-12-21, con la respuesta del
consultor a la revision y con su orden de cierre, la tercera con ADR-0103 y la cuarta con
ADR-0105; las versiones anteriores son las de 731a3ddf, 3dd0ff3a, 6556d0e6 y 2f789e72.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import pytest

from botsito.comun.yaml_estricto import leer_yaml
from botsito.config.registro import cargar_registro

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "docs" / "plan" / "PREMISA-NASDAQ.yaml"
ADR = (
    RAIZ
    / "docs"
    / "adr"
    / "0102-la-salida-c-cambia-de-objetivo-y-la-premisa-se-mide-en-el-nasdaq.md"
)
ADR_103 = (
    RAIZ
    / "docs"
    / "adr"
    / "0103-la-premisa-en-el-nas100-se-lee-una-sola-vez-con-los-cuatro-meses.md"
)
PREMISA = RAIZ / "docs" / "plan" / "PREMISA-COSTES.yaml"
MEDIDA = RAIZ / "docs" / "plan" / "MEDIDA-COSTES-2024.yaml"
META = RAIZ / "docs" / "plan" / "META-TECHO-PAREJAS.yaml"
F17 = RAIZ / "docs" / "plan" / "F17-HISTORIAL.yaml"
CRITERIO = RAIZ / "knowledge" / "cases" / "criterio_fidelidad.yaml"
PARAMETROS = RAIZ / "knowledge" / "spec" / "parametros.yaml"
PERFIL = RAIZ / "knowledge" / "cuentas" / "ftmo-2step-swing-100k.yaml"
SHA256 = "b7dbb36fdd26616ea9c81c6a8de0a1acb9d222b0626dd2c08dfd16a7dde2243c"

CLAVES = [
    "decidido_el", "decision", "instrumento", "meses", "condiciones", "operativa", "cuando_vale",
    "unidades", "medidas", "formas_del_spread", "costes_reales", "lectura", "limites_de_cuenta",
    "remuestreo", "imprime_sin_lectura", "hereda_de_medida_2024",
]  # fmt: skip
MESES = ["2024-07", "2024-04", "2024-08", "2024-01"]
CONDICIONES = {
    "cuenta_usd": 100000,
    "spread_puntos_del_indice": "1.5",
    "comision": 0,
    "apalancamiento": "1:10",
}
SIETE = {
    "sin_fila",
    "contradice",
    "entrada_desviada",
    "encontradas_minimo_pct_de_todas_las_filas_del_mes",
    "no_aparece_maximo_pct_de_las_filas_cuya_hora_ensena_el_video",
    "sin_grabar_o_sin_voz",
    "condiciones",
}
ENCONTRADAS_MINIMO_PCT = 50
NO_APARECE_MAXIMO_PCT = 10
ENTRADA_DESVIADA_MAXIMO_PCT = 10
SIN_GRABAR = {
    "maximo_pct_de_todas_las_filas_del_mes": 10,
    "maximo_pct_de_los_dias_de_mercado_sin_video_con_filas_o_sin_ellas": "5 %",
}
TOLERANCIA = "1.5"
MANDA = "manda la operativa del primer mes comprobado;"
CONTANDO_VELAS = "una vela, "
PLAZO = "14 días naturales "
ORDEN = ["insuficiente", "gana", "no_gana", "no_concluyente"]
LECTURA = [
    "sobre", "de", "cuando", "antes_de_leer", "freno", "dos_que_faltan", "fecha", "pocos_dias",
    "despues_de_leer", "orden", *ORDEN, "un_mes_solo", "meses_que_no_valieron",
    "caso_no_previsto", "que_se_hace_con_cada_una",
]  # fmt: skip
FRENO = {"cuando", "para", "da", "si_para", "si_sigue", "nunca"}
MENOR_RIESGO = "0.25"
LIMITES = {
    "cuando", "no_cambian_la_lectura", "riesgos_que_se_prueban_pct", "contesta",
    "si_no_cabe_en_ninguno", "si_solo_cabe_con_el_menor", "cuales", "cuenta", "mueve", "dia",
    "saldo_de_corte", "saldos_por_operacion", "abiertas_a_las_00_00", "falla_d", "falla_e", "la_f",
}  # fmt: skip
# Lo que la tercera enmienda y la cuarta cambian y no es una cifra: clave y un trozo de su texto.
REGLAS_NUEVAS = [
    ("meses.los_demas", "se piden siempre los cuatro"),
    ("meses.los_demas", "ninguna cifra ni ninguna lectura decide que entre un mes"),
    ("meses.condicion", "para lo que sea, fuera de la única pasada"),
    (
        "meses.ya_operado_o_recorrido_en_nas100",
        "no se sustituye por otro y cuenta para lectura.dos_que_faltan",
    ),
    ("operativa.escrito_del_trader", "si alguna vez cierra por partes o abre más de una orden"),
    ("operativa.deja_entradas_sin_tomar", "más de una entrada"),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila",
        "faltan filas y el mes es no válida",
    ),
    ("cuando_vale.comprobado_si_se_cumplen_las_siete.condiciones", "aunque no lleve unidad"),
    ("cuando_vale.comprobado_si_se_cumplen_las_siete.condiciones", "y no lo tumba"),
    ("cuando_vale.si_algo_falla", "no se repone"),
    ("medidas.d_minima", "menor o igual que condiciones.spread_puntos_del_indice"),
    ("medidas.sin_llenar", "si pasan del 10 % de las filas del mes"),
    ("medidas.sin_llenar", "el libro da por llenada una fila sin salida si"),
    ("medidas.misma_apuesta", "su salida es la peor de las de sus filas"),
    ("medidas.misma_apuesta", "no difieren entre sí en más de"),
    ("medidas.control", "se mira fila a fila"),
    ("medidas.en_dolares", "solo quita un gana, nunca lo da"),
    ("medidas.en_dolares", "más lo que costes_reales reste en ese mes"),
    ("costes_reales.cuando_se_leen", "antes de la lectura"),
    ("costes_reales.comision", "los USD que vale un punto del índice por lote"),
    ("costes_reales.mientras_no_este_leido", "se vuelve a sacar una sola vez"),
    ("lectura.cuando", "una sola vez, cuando los cuatro meses de la lista están declarados"),
    ("lectura.antes_de_leer", "ni esperanza, ni percentiles, ni lectura, ni límites"),
    ("lectura.freno.cuando", "antes de declarar comprobado o no válida un mes posterior"),
    ("lectura.freno.para", "las dos formas dan no_gana"),
    ("lectura.freno.da", "ninguna cifra de R"),
    ("lectura.freno.nunca", "da gana, ni hace que entre un mes"),
    ("lectura.dos_que_faltan", "ya no puede salir gana y no se piden más"),
    ("lectura.gana", "al menos tres meses comprobados que aporten operaciones medidas"),
    ("lectura.pocos_dias", "es como si N no llegara"),
    ("lectura.despues_de_leer", "sale igual byte a byte"),
    ("lectura.que_se_hace_con_cada_una", "ADR-0103, punto 4"),
    ("limites_de_cuenta.cuando", "en toda lectura que no sea insuficiente, y nunca en el freno"),
    ("limites_de_cuenta.no_cambian_la_lectura", "que fallen no convierte un gana en otra cosa"),
    ("remuestreo.orden_de_los_dias", "el cronológico"),
    # Las que pidieron las mutaciones: muchas las cumple una persona y no el comando.
    (
        "condiciones.orden_que_no_cabe_por_margen",
        "la abre con el tamaño máximo que le deje la plataforma",
    ),
    ("condiciones.orden_que_no_cabe_por_margen", "solo cuenta en medidas.en_dolares"),
    ("meses.condicion", "ni recorrido en el replay de NAS100"),
    ("meses.condicion", "se trata como una declaracion_tardia que lo reconoce"),
    ("operativa.escrito_del_trader", "y con qué riesgo cada una"),
    ("operativa.deja_entradas_sin_tomar", "según él o según el vídeo"),
    (
        "operativa.deja_entradas_sin_tomar",
        "o no sabe cuántas, es no válida; una sola se dice y no anula",
    ),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila",
        "con seguridad más operaciones distintas y llenadas",
    ),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila",
        "aunque no se lea la hora de las que faltan",
    ),
    ("cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila", "antes se pide otra exportación"),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.condiciones",
        "todo lo que se vea de ellos y del deslizamiento tiene que serlo",
    ),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.condiciones",
        "lo que se dice, con su unidad, salvo un 0",
    ),
    ("medidas.sin_llenar", "salvo que el vídeo, la voz o el propio libro la den por llenada"),
    ("medidas.sin_llenar", "se cuentan además como sin comprobar"),
    ("medidas.sin_llenar", "contando las sin llenar"),
    ("medidas.sin_llenar", "hasta que el trader la cierra y vuelve a exportar"),
    ("medidas.sin_llenar", "salvo que se vea o se diga que esa orden se canceló o se rechazó"),
    ("medidas.fila_de_otro_mes", "o que no trae dateStart, queda fuera de todo"),
    ("medidas.fila_de_otro_mes", "de ella solo se mira el día"),
    ("medidas.misma_apuesta", "hasta tantas operaciones de su lado como filas tiene"),
    ("medidas.misma_apuesta", "todas dentro de cuando_vale margen_de_hora"),
    (
        "medidas.misma_apuesta",
        "no difieren entre sí en más de cuando_vale tolerancia_entrada_puntos_del_indice",
    ),
    ("medidas.misma_apuesta", "manda la más segura"),
    ("costes_reales.comision", "se resta igual, en las dos formas"),
    (
        "costes_reales.comision",
        "la de abrir y cerrar entre los USD que vale un punto del índice por lote",
    ),
    ("costes_reales.comision", "el de abrir y cerrar por la entrada"),
    ("costes_reales.comision", "si se cobra de otra forma, es un caso no previsto"),
    ("costes_reales.cuando_se_leen", "Aleks lo escribe antes de lanzarla, y solo entonces"),
    ("costes_reales.mientras_no_este_leido", "con ellos y con nada más cambiado"),
    ("costes_reales.mientras_no_este_leido", "una que no es gana no se vuelve a sacar"),
    (
        "costes_reales.mientras_no_este_leido",
        "relanzada con su misma declaración, sale igual byte a byte",
    ),
    ("lectura.cuando", "o antes si se cumple dos_que_faltan"),
    ("lectura.freno.cuando", "una sola vez, con los dos primeros meses comprobados"),
    ("lectura.freno.cuando", "después de comprobar el vídeo de los dos"),
    ("lectura.freno.cuando", "uno posterior que se salta no lo impide"),
    ("lectura.freno.para", "si N es al menos rentabilidad n_minimo, los días no son pocos"),
    ("lectura.freno.para", "con los costes reales que se conozcan"),
    ("lectura.freno.da", "ni la de cada forma, ni los límites, ni la causa"),
    ("lectura.freno.si_para", "no se piden más meses, los ya empezados o entregados no se abren"),
    ("lectura.freno.si_para", "la medida termina ahí como no_gana, sin imprimir nunca sus cifras"),
    ("lectura.dos_que_faltan", "se termina de comprobar, y se lee con los que haya comprobados"),
    ("lectura.dos_que_faltan", "si son menos de dos, es insuficiente"),
    ("lectura.fecha", "la de ADR-0103, punto 4"),
    (
        "lectura.fecha",
        "se declara no válida, por no entregar en plazo, aunque no hayan pasado los días",
    ),
    ("lectura.pocos_dias", "las traiga todas de un mismo día llega al menor de los dos extremos"),
    (
        "lectura.despues_de_leer",
        "no sale de ella, aunque lo pida cuando_vale, ni cambian sus datos",
    ),
    ("lectura.despues_de_leer", "para leer el formato de un libro nuevo"),
    (
        "lectura.despues_de_leer",
        "un caso no previsto tardío y una lectura gana pasa a no_concluyente",
    ),
    ("lectura.insuficiente", "hay menos de dos comprobados que aporten"),
    ("lectura.insuficiente", "solo se da N"),
    ("lectura.meses_que_no_valieron", "los dos cuentan igual para dos_que_faltan"),
    (
        "lectura.caso_no_previsto",
        "lo decide Aleks por escrito antes de que nadie lea ninguna cifra de R",
    ),
    ("limites_de_cuenta.si_no_cabe_en_ninguno", "no se migra, aunque la lectura sea gana"),
    (
        "limites_de_cuenta.si_solo_cabe_con_el_menor",
        "el riesgo no baja por esta cifra; lo decide un ADR propio",
    ),
    ("remuestreo.orden_de_los_dias", "con todos los meses medidos juntos"),
    # Las siete que cierran un hueco, PROVISIONALES hasta la revisión del consultor.
    ("lectura.freno.cuando", "o no queda ninguno por declarar, no se mira"),
    ("costes_reales.cuando_se_leen", "una insuficiente no los necesita"),
    ("costes_reales.mientras_no_este_leido", "no es cambiar el comando, si la de antes"),
    ("medidas.misma_apuesta", "salvo medidas.control y medidas.en_dolares"),
    ("medidas.misma_apuesta", "dos sin stop inicial cuentan como el mismo"),
    ("lectura.despues_de_leer", "o por si_el_comando_para, y solo si el freno"),
    ("imprime_sin_lectura", "por margen con condiciones.riesgo_por_operacion"),
    # La cuarta enmienda (ADR-0105): las respuestas de Aleks sobre el vídeo, el libro y los costes.
    ("meses.condicion", "volver atrás en ella solo para dibujar, o solo para repetir"),
    ("meses.condicion", "ese mismo día del gráfico, aunque se vuelva desde otro día"),
    ("meses.condicion", "si se leen los tres datos de las dos, sigue siendo esa única pasada"),
    ("meses.condicion", "una orden pendiente que la plataforma quitó al volver atrás"),
    ("meses.condicion", "con la entrada y el stop a esa misma tolerancia"),
    ("meses.condicion", "se pone cualquier otra, se quita o se cambia una"),
    ("meses.condicion", "se le mueve el stop a una operación que se reabrió"),
    ("meses.condicion", "también la de empezar de nuevo un mes que ya estaba grabando, no lo es"),
    ("meses.condicion", "que lo reconoce y no como ya_operado_o_recorrido_en_nas100"),
    ("meses.condicion", "la diga él, cuando sea, o la enseñe el vídeo"),
    ("meses.condicion", "las filas de este mes que trae el libro de otro mes de la lista"),
    ("meses.condicion", "salvo la que casa a la medianoche"),
    ("meses.condicion", "lo que de este mes enseñe solo el vídeo de otro no cuenta"),
    (
        "operativa.deja_entradas_sin_tomar",
        "una entrada que se borró al volver atrás cuenta como borrada, fuera cual fuera el motivo",
    ),
    ("operativa.deja_entradas_sin_tomar", "con otra entrada u otro stop es repetirla"),
    ("operativa.deja_entradas_sin_tomar", "también si él dice que era otra idea"),
    ("operativa.deja_entradas_sin_tomar", "repite a una sola de las borradas"),
    ("operativa.deja_entradas_sin_tomar", "no cuenta la que se sabe que se llenó"),
    ("cuando_vale.usa_solo", "la salida solo en reabiertas"),
    ("cuando_vale.reabiertas", "la salida del vídeo con la del libro, la última que se ve"),
    ("cuando_vale.reabiertas", "aquí sí vale el aviso de cierre"),
    ("cuando_vale.reabiertas", "la compara quien no es Aleks"),
    ("cuando_vale.reabiertas", "sin decir cómo acabó ninguna, y la fila se queda como estaba"),
    ("cuando_vale.una_a_una", "la que en su día no tiene ninguna fila libre de su dirección"),
    ("cuando_vale.una_a_una", "del día de antes o del de después"),
    ("cuando_vale.una_a_una", "si esa fila es de otro mes, sigue fuera de todo"),
    ("cuando_vale.dudosas", "la vuelve a mirar antes otro lector, que no sabe por qué se le pide"),
    ("cuando_vale.dudosas", "queda con ese estado, y si no, va a sin comprobar"),
    (
        "cuando_vale.comprobado_si_se_cumplen_las_siete.sin_fila",
        "si no tiene fila, solo se dice y no cuenta aquí",
    ),
    ("medidas.sin_llenar", "solo para este límite y sin entrar en las filas del mes"),
    ("medidas.fila_de_otro_mes", "salvo la hora y la dirección para lo que dice"),
    ("medidas.misma_apuesta", "si le quedan filas libres, casa después"),
    ("medidas.misma_apuesta", "primero con las llenadas del otro lado que se quedaron sin fila"),
    ("medidas.misma_apuesta", "después con las que no se sabe si se llenaron"),
    ("medidas.misma_apuesta", "el libro cuenta una por fila llenada"),
    ("medidas.en_dolares", "incluida la comisión de esa fila"),
    ("costes_reales.cuando_se_leen", "restando la comisión, como dice comision"),
    ("costes_reales.cubrir", "no cuentan los minutos en que US100.cash está cerrado"),
    ("costes_reales.cubrir", "dentro de un hueco ni lo alargan ni lo cortan"),
    ("limites_de_cuenta.abiertas_a_las_00_00", "la que abre a las 00:00:00 en punto cuenta"),
]
HEREDA = {
    "columnas", "control", "al_lector", "remuestreo", "en_un_error", "no_imprime", "no_decide",
    "errores_en_su_orden", "si_el_comando_para", "no_hereda",
}  # fmt: skip
NO_HEREDA = ["unidades", "regla_1_de_enero", "con_la_excepcion", "rotulo"]


def _sha256(datos: bytes) -> str:
    return hashlib.sha256(datos).hexdigest()


def _hojas(nodo: Any) -> list[Any]:
    """Todos los valores escalares del arbol."""
    if isinstance(nodo, dict):
        return [h for v in nodo.values() for h in _hojas(v)]
    if isinstance(nodo, list):
        return [h for v in nodo for h in _hojas(v)]
    return [nodo]


def _nulos(nodo: Any, donde: str = "") -> list[str]:
    """Las rutas de los valores nulos o vacios y de las claves nulas, en todo el arbol."""
    if nodo is None or (isinstance(nodo, str) and not nodo.strip()):
        return [donde or "(raiz)"]
    salida: list[str] = []
    if isinstance(nodo, dict):
        for clave, valor in nodo.items():
            sitio = f"{donde}.{clave}" if donde else str(clave)
            if clave is None or not str(clave).strip():
                salida.append(f"{sitio} (clave nula)")
            salida.extend(_nulos(valor, sitio))
    elif isinstance(nodo, list):
        for i, valor in enumerate(nodo):
            salida.extend(_nulos(valor, f"{donde}[{i}]"))
    return salida


def _pre_registradas() -> set[str]:
    """Las cifras ya pre-registradas que este yaml remite a su clave y no puede copiar."""
    rentabilidad = leer_yaml(CRITERIO)["rentabilidad"]
    meta = leer_yaml(META)["propios"]
    return {
        str(leer_yaml(PREMISA)["backtest_del_trader"]["condiciones"]["riesgo_por_operacion_pct"]),
        *(
            str(rentabilidad[k])
            for k in (
                "n_minimo", "esperanza_minima_r", "percentil_remuestreo", "replicas_remuestreo",
                "semilla_remuestreo", "perdida_diaria_max", "perdida_total_max",
            )
        ),
        str(meta["percentil_alto"]),
        str(meta["techo_no_gana_si_percentil_alto_por_debajo_de_r"]),
    }  # fmt: skip


def problemas(doc: Any) -> list[str]:
    """Lo que no casa con D2 de `trabajo/adr-premisa-nasdaq` ni con ADR-0103 ni ADR-0105."""
    if not isinstance(doc, dict):
        return ["el yaml no es un mapa"]
    salida: list[str] = [f"valor nulo en {r}" for r in _nulos(doc)]
    if list(doc) != CLAVES:
        salida.append("las claves de primer nivel no son las de la decision, en su orden")
    if doc.get("decision") != "ADR-0102":
        salida.append("no cita ADR-0102")
    if (doc.get("meses") or {}).get("lista") != MESES:
        salida.append(f"la lista de meses no es {MESES!r}")
    if not str((doc.get("meses") or {}).get("plazo")).startswith(PLAZO):
        salida.append("el plazo no es de 14 dias naturales")
    condiciones = doc.get("condiciones") or {}
    for clave, valor in CONDICIONES.items():
        if condiciones.get(clave) != valor:
            salida.append(f"condiciones.{clave} no es {valor!r}")
    operativa = doc.get("operativa") or {}
    if not str(operativa.get("cambia_entre_un_mes_y_otro")).startswith(MANDA):
        salida.append("no manda la operativa del primer mes comprobado")
    vale = doc.get("cuando_vale") or {}
    margen = vale.get("margen_de_hora") or {}
    if not str(margen.get("en_el_eje_contando_velas")).startswith(CONTANDO_VELAS):
        salida.append("el margen al contar velas no es una vela")
    siete = vale.get("comprobado_si_se_cumplen_las_siete") or {}
    if set(siete) != SIETE:
        salida.append("las condiciones de «Cuando vale» no son las siete")
    if siete.get("sin_grabar_o_sin_voz") != SIN_GRABAR:
        salida.append(f"los topes de sin_grabar_o_sin_voz no son {SIN_GRABAR!r}")
    desviada = siete.get("entrada_desviada") or {}
    if desviada.get("maximo_pct_de_las_filas_con_entrada_legible") != ENTRADA_DESVIADA_MAXIMO_PCT:
        salida.append(f"el maximo de ENTRADA DESVIADA no es {ENTRADA_DESVIADA_MAXIMO_PCT}")
    if siete.get("encontradas_minimo_pct_de_todas_las_filas_del_mes") != ENCONTRADAS_MINIMO_PCT:
        salida.append(f"el minimo de encontradas no es {ENCONTRADAS_MINIMO_PCT}")
    if (
        siete.get("no_aparece_maximo_pct_de_las_filas_cuya_hora_ensena_el_video")
        != NO_APARECE_MAXIMO_PCT
    ):
        salida.append(f"el maximo de NO APARECE no es {NO_APARECE_MAXIMO_PCT}")
    if vale.get("tolerancia_entrada_puntos_del_indice") != TOLERANCIA:
        salida.append(f"la tolerancia de la entrada no es {TOLERANCIA!r}")
    lectura = doc.get("lectura") or {}
    if list(lectura) != LECTURA:
        salida.append("la lectura no lleva sus claves, en su orden")
    if set(lectura.get("freno") or {}) != FRENO:
        salida.append("el freno no lleva sus claves")
    if lectura.get("orden") != ORDEN:
        salida.append(f"el orden de la lectura no es {ORDEN!r}")
    limites = doc.get("limites_de_cuenta") or {}
    if set(limites) != LIMITES:
        salida.append("los limites de cuenta no llevan sus claves")
    if limites.get("riesgos_que_se_prueban_pct") != [
        "premisa backtest_del_trader.condiciones.riesgo_por_operacion_pct",
        MENOR_RIESGO,
    ]:
        salida.append(f"los riesgos que se prueban no son el de la premisa y {MENOR_RIESGO!r}")
    hereda = doc.get("hereda_de_medida_2024") or {}
    if set(hereda) != HEREDA or hereda.get("no_hereda") != NO_HEREDA:
        salida.append("lo heredado de MEDIDA-COSTES-2024 no es lo decidido")
    copiadas = sorted(_pre_registradas() & {str(h) for h in _hojas(doc)})
    if copiadas:
        salida.append(f"copia cifras ya pre-registradas: {copiadas}")
    return salida


def test_el_yaml_es_el_pre_registrado() -> None:
    """Cualquier byte cambiado cambia el sha256: el test se cambia a la vista con el yaml."""
    assert _sha256(RUTA.read_bytes()) == SHA256


def test_el_yaml_va_con_saltos_lf() -> None:
    assert b"\r" not in RUTA.read_bytes()


def test_las_reglas_son_las_de_la_decision() -> None:
    assert problemas(leer_yaml(RUTA)) == []


def test_las_claves_a_las_que_remite_existen() -> None:
    """Cada clave remitida tiene que nombrarse en el yaml y existir en su fichero."""
    texto = RUTA.read_text(encoding="utf-8")
    premisa = leer_yaml(PREMISA)["backtest_del_trader"]
    rentabilidad = leer_yaml(CRITERIO)["rentabilidad"]
    meta = leer_yaml(META)["propios"]
    medida = leer_yaml(MEDIDA)
    assert "premisa backtest_del_trader.condiciones.riesgo_por_operacion_pct" in texto
    assert "riesgo_por_operacion_pct" in premisa["condiciones"]
    for clave in (
        "n_minimo", "esperanza_minima_r", "percentil_remuestreo", "replicas_remuestreo",
        "semilla_remuestreo", "perdida_diaria_max", "perdida_total_max",
    ):  # fmt: skip
        assert clave in texto, clave
        assert clave in rentabilidad, clave
    for clave in ("percentil_alto", "techo_no_gana_si_percentil_alto_por_debajo_de_r"):
        assert f"propios.{clave}" in texto, clave
        assert clave in meta, clave
    for clave in ("columnas", "control", "remuestreo", "en_un_error", "no_imprime", "no_decide"):
        assert f"medida_2024 {clave}" in texto, clave
        assert clave in medida, clave
    assert "medida_2024 dias_de_mercado.al_lector" in texto
    assert "al_lector" in medida["dias_de_mercado"]
    registro = cargar_registro(PARAMETROS).parametros
    for clave in ("huso_operativa", "firma_base_perdida_diaria"):
        assert f"registro {clave}" in texto, clave
        assert clave in registro, clave
    assert (
        "cubre_si a_minutos_con_tick, b_huecos y d1_spread_variable de docs/plan/F17-HISTORIAL.yaml"
        in texto
    )
    assert {"a_minutos_con_tick", "b_huecos", "d1_spread_variable"} <= set(
        leer_yaml(F17)["cubre_si"]
    )
    assert "perfil firma_huso_corte" in texto
    assert "nombre: firma_huso_corte" in PERFIL.read_text(encoding="utf-8")


def test_no_queda_nada_de_reponer_ni_de_dos_lecturas() -> None:
    """D1: una sola lectura, sin percentil propio, y un mes caido no se repone. La cabecera puede
    nombrar los commits de las versiones anteriores, y por eso se mira el arbol y no el texto."""
    textos = [str(h) for h in _hojas(leer_yaml(RUTA))]
    for prohibido in (
        "segunda lectura", "primera lectura", "última lectura", "dos lecturas", "percentil 3",
        "percentil_de_gana", "filas_identicas", "solo por N",
    ):  # fmt: skip
        assert [t for t in textos if prohibido in t] == [], prohibido
    assert [t for t in textos if "repone" in t] == [leer_yaml(RUTA)["cuando_vale"]["si_algo_falla"]]


def test_lo_que_dicen_la_tercera_enmienda_y_la_cuarta() -> None:
    """Cada regla nueva de la tercera y de la cuarta, por la frase que la lleva; las que ve el
    comando, ademas, en sus tests. La cuarta quita una frase que no usaba ninguna regla."""
    doc = leer_yaml(RUTA)
    for clave, frase in REGLAS_NUEVAS:
        nodo: Any = doc
        for paso in clave.split("."):
            nodo = nodo[paso]
        assert frase in str(nodo), (clave, frase)
    assert "su resultado en USD la suma" not in doc["medidas"]["misma_apuesta"]
    assert "percentil_remuestreo" in doc["remuestreo"]["con"]
    admitidos = doc["hereda_de_medida_2024"]["errores_en_su_orden"][5]["como"]
    assert (
        "comprobado, no válida y, por meses.ya_operado_o_recorrido_en_nas100, saltado" in admitidos
    )


def test_cada_error_de_la_medida_de_2024_tiene_su_veredicto() -> None:
    """«Di en el yaml, error por error, cual aplica»: uno por cada error, en su orden."""
    errores = leer_yaml(MEDIDA)["errores"]
    veredictos = leer_yaml(RUTA)["hereda_de_medida_2024"]["errores_en_su_orden"]
    assert len(veredictos) == len(errores)
    for error, veredicto in zip(errores, veredictos, strict=True):
        assert error.startswith(veredicto["error"]), veredicto["error"]
    assert veredictos[4]["error"] == errores[4]  # el quinto, entero
    assert all(v["aplica"] in {"sí", "no"} and v["como"] for v in veredictos)


def test_el_yaml_y_el_adr_no_se_separan() -> None:
    """ADR-0102 nombra el yaml y los cuatro meses, ADR-0103 lo enmienda, y el yaml los nombra."""
    adr = ADR.read_text(encoding="utf-8")
    assert "docs/plan/PREMISA-NASDAQ.yaml" in adr
    assert "julio y abril de 2024, y la extensión, agosto y enero de 2024, en ese orden" in adr
    adr_103 = ADR_103.read_text(encoding="utf-8")
    assert "docs/plan/PREMISA-NASDAQ.yaml" in adr_103
    for lectura in ("*gana*", "*no concluyente*", "*no gana*", "*insuficiente*"):
        assert lectura in adr, lectura
        assert lectura in adr_103, lectura
    assert "ENMENDADO POR ADR-0103" in adr


@pytest.mark.parametrize(
    ("viejo", "nuevo", "esperado"),
    [
        (
            "encontradas_minimo_pct_de_todas_las_filas_del_mes: 50\n",
            "encontradas_minimo_pct_de_todas_las_filas_del_mes: 40\n",
            ["el minimo de encontradas no es 50"],
        ),
        (
            'lista: ["2024-07", "2024-04", "2024-08", "2024-01"]\n',
            'lista: ["2024-07", "2024-01", "2024-08", "2024-04"]\n',
            [f"la lista de meses no es {MESES!r}"],
        ),
        (
            "orden: [insuficiente, gana, no_gana, no_concluyente]\n",
            "orden: [insuficiente, no_gana, gana, no_concluyente]\n",
            [f"el orden de la lectura no es {ORDEN!r}"],
        ),
        (
            "  riesgo_por_operacion: premisa backtest_del_trader.condiciones."
            "riesgo_por_operacion_pct\n",
            '  riesgo_por_operacion: "0.5"\n',
            ["copia cifras ya pre-registradas: ['0.5']"],
        ),
        (
            "  no_hereda: [unidades, regla_1_de_enero, con_la_excepcion, rotulo]\n",
            "  no_hereda: [unidades, regla_1_de_enero, con_la_excepcion]\n",
            ["lo heredado de MEDIDA-COSTES-2024 no es lo decidido"],
        ),
        (
            "maximo_pct_de_las_filas_con_entrada_legible: 10,",
            "maximo_pct_de_las_filas_con_entrada_legible: 20,",
            ["el maximo de ENTRADA DESVIADA no es 10"],
        ),
        (
            "la operativa del primer mes comprobado",
            "la operativa del último escrito",
            ["no manda la operativa del primer mes comprobado"],
        ),
        (
            "en_el_eje_contando_velas: una vela",
            "en_el_eje_contando_velas: dos velas",
            ["el margen al contar velas no es una vela"],
        ),
        (
            "plazo: 14 días",
            "plazo: 30 días",
            ["el plazo no es de 14 dias naturales"],
        ),
        (
            'riesgo_por_operacion_pct, "0.25"]',
            'riesgo_por_operacion_pct, "0.3"]',
            ["los riesgos que se prueban no son el de la premisa y '0.25'"],
        ),
        (
            'sin_ellas: "5 %"',
            'sin_ellas: "10 %"',
            [f"los topes de sin_grabar_o_sin_voz no son {SIN_GRABAR!r}"],
        ),
        (
            "    nunca: da gana, ni hace que entre un mes\n",
            "",
            ["el freno no lleva sus claves"],
        ),
        (
            "  no_cambian_la_lectura:",
            "  cambian_la_lectura:",
            ["los limites de cuenta no llevan sus claves"],
        ),
    ],
    ids=[
        "porcentaje",
        "meses",
        "orden",
        "copia_una_cifra",
        "herencia",
        "entrada_desviada",
        "operativa_que_manda",
        "margen_de_hora",
        "plazo",
        "riesgos_que_se_prueban",
        "dias_sin_video",
        "freno",
        "limites_aparte",
    ],
)
def test_una_regla_cambiada_rompe(
    tmp_path: Path, viejo: str, nuevo: str, esperado: list[str]
) -> None:
    """Rompe a proposito: cada mutacion cambia el sha256 y la nombra `problemas`."""
    texto = RUTA.read_bytes().decode("utf-8")
    assert texto.count(viejo) == 1
    mutado = tmp_path / "PREMISA-NASDAQ.yaml"
    mutado.write_bytes(texto.replace(viejo, nuevo).encode("utf-8"))
    assert _sha256(mutado.read_bytes()) != SHA256
    assert problemas(leer_yaml(mutado)) == esperado
