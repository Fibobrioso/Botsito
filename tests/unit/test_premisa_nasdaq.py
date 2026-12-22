"""La premisa en el NAS100, pre-registrada antes de que el libro del trader llegue a nadie del
proyecto (ADR-0102, punto 5; `docs/plan/PREMISA-NASDAQ.yaml`; rama `trabajo/adr-premisa-nasdaq`).

El modelo es `tests/unit/test_premisa_costes.py`: el yaml se fija por su sha256, escrito aqui, asi
que cambiar un byte exige cambiar este test a la vista en el mismo commit. Ademas se lee con el
lector estricto y se comprueban la decision, la lista de meses en su orden, las condiciones, la
operativa que manda, el plazo de lo que se le pide al trader, las seis condiciones de «Cuando
vale» con sus tres porcentajes, el margen de la hora al contar velas, los ordenes de la lectura,
los limites de cuenta, lo que hereda de MEDIDA-COSTES-2024.yaml con un veredicto por error, que
las claves a las que remite existen y que no copia ninguna cifra ya pre-registrada; y nueve
mutaciones rompen a proposito.

Enmendado dos veces el 2026-12-21, antes de que llegue ningun libro: con la respuesta del consultor
a la revision y con su orden de cierre; las versiones anteriores son las de 731a3ddf y 3dd0ff3a.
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
PREMISA = RAIZ / "docs" / "plan" / "PREMISA-COSTES.yaml"
MEDIDA = RAIZ / "docs" / "plan" / "MEDIDA-COSTES-2024.yaml"
META = RAIZ / "docs" / "plan" / "META-TECHO-PAREJAS.yaml"
F17 = RAIZ / "docs" / "plan" / "F17-HISTORIAL.yaml"
CRITERIO = RAIZ / "knowledge" / "cases" / "criterio_fidelidad.yaml"
PARAMETROS = RAIZ / "knowledge" / "spec" / "parametros.yaml"
PERFIL = RAIZ / "knowledge" / "cuentas" / "ftmo-2step-swing-100k.yaml"
SHA256 = "a44f19540aa42ad3089283629ce642681ab60feccb4de2e8f7e801c3cb2d89a9"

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
SEIS = {
    "sin_fila",
    "contradice",
    "entrada_desviada",
    "encontradas_minimo_pct_de_todas_las_filas_del_mes",
    "no_aparece_maximo_pct_de_las_filas_cuya_hora_ensena_el_video",
    "condiciones",
}
ENCONTRADAS_MINIMO_PCT = 50
NO_APARECE_MAXIMO_PCT = 10
ENTRADA_DESVIADA_MAXIMO_PCT = 10
TOLERANCIA = "1.5"
MANDA = "manda la operativa del primer mes comprobado;"
CONTANDO_VELAS = "una vela, "
PLAZO = "14 días naturales "
ORDEN = ["insuficiente", "gana", "no_gana", "no_concluyente"]
LIMITES = {
    "cuando", "cuales", "cuenta", "mueve", "dia", "saldo_de_corte", "saldos_por_operacion",
    "abiertas_a_las_00_00", "falla_d", "falla_e", "basta", "la_f",
}  # fmt: skip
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
    """Lo que no casa con D2 del encargo de `trabajo/adr-premisa-nasdaq`."""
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
    seis = vale.get("comprobado_si_se_cumplen_las_seis") or {}
    if set(seis) != SEIS:
        salida.append("las condiciones de «Cuando vale» no son las seis")
    desviada = seis.get("entrada_desviada") or {}
    if desviada.get("maximo_pct_de_las_filas_con_entrada_legible") != ENTRADA_DESVIADA_MAXIMO_PCT:
        salida.append(f"el maximo de ENTRADA DESVIADA no es {ENTRADA_DESVIADA_MAXIMO_PCT}")
    if seis.get("encontradas_minimo_pct_de_todas_las_filas_del_mes") != ENCONTRADAS_MINIMO_PCT:
        salida.append(f"el minimo de encontradas no es {ENCONTRADAS_MINIMO_PCT}")
    if (
        seis.get("no_aparece_maximo_pct_de_las_filas_cuya_hora_ensena_el_video")
        != NO_APARECE_MAXIMO_PCT
    ):
        salida.append(f"el maximo de NO APARECE no es {NO_APARECE_MAXIMO_PCT}")
    if vale.get("tolerancia_entrada_puntos_del_indice") != TOLERANCIA:
        salida.append(f"la tolerancia de la entrada no es {TOLERANCIA!r}")
    lectura = doc.get("lectura") or {}
    if lectura.get("orden") != ORDEN:
        salida.append(f"el orden de la lectura no es {ORDEN!r}")
    for clave in ("antes_de_leer", *ORDEN):
        if not lectura.get(clave):
            salida.append(f"falta la lectura {clave}")
    if set(doc.get("limites_de_cuenta") or {}) != LIMITES:
        salida.append("los limites de cuenta no llevan sus claves")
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
    """ADR-0102 nombra el yaml y los cuatro meses, y el yaml nombra el ADR."""
    adr = ADR.read_text(encoding="utf-8")
    assert "docs/plan/PREMISA-NASDAQ.yaml" in adr
    assert "julio y abril de 2024, y la extensión, agosto y enero de 2024, en ese orden" in adr
    for lectura in ("*gana*", "*no concluyente*", "*no gana*", "*insuficiente*"):
        assert lectura in adr, lectura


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
