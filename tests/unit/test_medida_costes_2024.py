"""El criterio de la medida del backtest del trader con costes, pre-registrado antes de que llegue
julio de 2024 (ADR-0101, punto 4; `docs/plan/MEDIDA-COSTES-2024.yaml`; rama
`trabajo/preparacion-julio-2024`, F2).

El modelo es `tests/unit/test_premisa_costes.py`: el yaml se fija por su sha256, escrito aqui, asi
que cambiar un byte exige cambiar este test a la vista en el mismo commit. Ademas se lee con el
lector estricto y se comprueba que no copia ninguna cifra ya pre-registrada (las remite a su clave),
que las claves a las que remite existen, que dice cual manda, que sus listas cerradas (estados,
formas del spread, recuentos del control, casos sin calculo y errores) son las de la decision, que
los meses de la extension que se derivan de construccion son los de PREMISA-COSTES.yaml, que su
factor de pip a punto es el del registro, y que dos mutaciones rompen a proposito.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from botsito.comun.yaml_estricto import leer_yaml
from botsito.config.registro import cargar_registro

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "docs" / "plan" / "MEDIDA-COSTES-2024.yaml"
PREMISA = RAIZ / "docs" / "plan" / "PREMISA-COSTES.yaml"
META = RAIZ / "docs" / "plan" / "META-TECHO-PAREJAS.yaml"
CRITERIO = RAIZ / "knowledge" / "cases" / "criterio_fidelidad.yaml"
PARAMETROS = RAIZ / "knowledge" / "spec" / "parametros.yaml"
SHA256 = "a9fe1839002bf7954a68db73bd209e595bba28835febd3f4eb917d5f79332425"

CLAVES = [
    "decidido_el", "decision", "manda", "meses", "cuando_vale", "dias_de_mercado", "columnas",
    "unidades", "medidas", "control", "remuestreo", "lectura", "regla_1_de_enero", "no_calcula",
    "errores", "en_un_error", "imprime", "no_imprime", "no_decide",
]  # fmt: skip
MANDA = {"enero", "spread", "el_resto"}
ESTADOS = {
    "con_la_excepcion": "no comprobado, por el recuadro del 2026-12-06",
    "comprobado": "comprobado",
    "no_valida": "no válida",
}
COLUMNAS = {
    "fecha": "dateStart",
    "direccion": {"columna": "side", "compra": "buy", "venta": "sell"},
    "entrada": "entryPrice",
    "stop_inicial": "initialSL",
    "salida": "avgClosePrice",
}
FORMAS = ["tal_cual", "menos_spread"]
RECUENTOS_DEL_CONTROL = ["casan", "no_casan", "sin_signo"]
NO_CALCULA = 4
ERRORES = 7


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
    salida: list[str] = []
    if nodo is None:
        return [donde or "(raiz)"]
    if isinstance(nodo, dict):
        for clave, valor in nodo.items():
            sitio = f"{donde}.{clave}" if donde else str(clave)
            if clave is None or not str(clave).strip():
                salida.append(f"{sitio} (clave nula)")
            salida.extend(_nulos(valor, sitio))
    elif isinstance(nodo, list):
        for i, valor in enumerate(nodo):
            salida.extend(_nulos(valor, f"{donde}[{i}]"))
    elif isinstance(nodo, str) and not nodo.strip():
        salida.append(f"{donde} (texto vacio)")
    return salida


def _pre_registradas() -> set[str]:
    """Las cifras ya pre-registradas que este yaml no puede copiar, como texto."""
    premisa = leer_yaml(PREMISA)["backtest_del_trader"]
    rentabilidad = leer_yaml(CRITERIO)["rentabilidad"]
    meta = leer_yaml(META)["propios"]
    cifras = [
        premisa["meses"]["maximo_de_meses"],
        *premisa["condiciones"].values(),
        premisa["medidas"]["c_pips"],
        *(rentabilidad[k] for k in ("n_minimo", "esperanza_minima_r", "percentil_remuestreo",
                                    "replicas_remuestreo", "semilla_remuestreo")),
        meta["percentil_alto"],
        meta["techo_no_gana_si_percentil_alto_por_debajo_de_r"],
    ]  # fmt: skip
    return {str(c) for c in cifras if not isinstance(c, str) or c.replace(".", "").isdigit()}


def problemas(doc: Any) -> list[str]:
    """Lo que no casa con la decision del consultor del 2026-12-06 y la respuesta de Aleks."""
    if not isinstance(doc, dict):
        return ["el yaml no es un mapa"]
    salida: list[str] = [f"valor nulo en {r}" for r in _nulos(doc)]
    if list(doc) != CLAVES:
        salida.append("las claves de primer nivel no son las de la decision, en su orden")
    if doc.get("decision") != "ADR-0101" or doc.get("decidido_el") != "2026-12-06":
        salida.append("no es la decision ADR-0101 del 2026-12-06")
    if set(doc.get("manda") or {}) != MANDA:
        salida.append("no dice cual manda para enero, para el spread y en el resto")
    cuando = doc.get("cuando_vale") or {}
    if {k: cuando.get(k) for k in ESTADOS} != ESTADOS:
        salida.append("los estados de cuando_vale no son los admitidos")
    columnas = dict(doc.get("columnas") or {})
    if not str(columnas.pop("control", "")).strip() or columnas != COLUMNAS:
        salida.append("las columnas no son las de D3 d) con el control declarado por mes")
    medidas = doc.get("medidas") or {}
    if medidas.get("formas_del_spread") != FORMAS:
        salida.append("las formas del spread no son tal_cual y menos_spread")
    if (doc.get("control") or {}).get("recuentos") != RECUENTOS_DEL_CONTROL:
        salida.append("los recuentos del control no son casan, no_casan y sin_signo")
    if len(doc.get("no_calcula") or []) != NO_CALCULA:
        salida.append(f"no son {NO_CALCULA} casos sin calculo")
    if len(doc.get("errores") or []) != ERRORES:
        salida.append(f"no son {ERRORES} errores")
    dias = (doc.get("dias_de_mercado") or {}).get("con_la_excepcion") or {}
    if (dias.get("primero"), dias.get("ultimo")) != ("2024-01-02", "2024-01-29"):
        salida.append("los dias de enero no son del 2 al 29 (ENTRADA-ENERO-2024.md)")
    copiadas = sorted(
        str(h) for h in _hojas(doc) if not isinstance(h, bool) and str(h) in _pre_registradas()
    )
    if copiadas:
        salida.append(f"copia cifras ya pre-registradas: {copiadas}")
    return salida


def test_el_yaml_es_el_pre_registrado() -> None:
    """Cualquier byte cambiado cambia el sha256: el test se cambia a la vista con el yaml."""
    assert _sha256(RUTA.read_bytes()) == SHA256


def test_el_yaml_va_con_saltos_lf() -> None:
    assert b"\r" not in RUTA.read_bytes()


def test_es_la_decision_y_no_copia_ninguna_cifra_pre_registrada() -> None:
    assert problemas(leer_yaml(RUTA)) == []


def test_las_claves_a_las_que_remite_existen() -> None:
    premisa = leer_yaml(PREMISA)["backtest_del_trader"]
    for clave in ("propuestos", "extension", "maximo_de_meses"):
        assert clave in premisa["meses"]
    assert "spread_pips" in premisa["condiciones"]
    for clave in ("d", "c_pips"):
        assert clave in premisa["medidas"]
    for clave in ("orden", "gana", "no_gana", "no_concluyente", "no_valida", "insuficiente"):
        assert clave in premisa["lectura"]
    criterio = leer_yaml(CRITERIO)
    assert isinstance(criterio["escala_puntos"], int)
    assert isinstance(criterio["construccion"], list)
    for clave in ("n_minimo", "esperanza_minima_r", "percentil_remuestreo", "replicas_remuestreo",
                  "semilla_remuestreo"):  # fmt: skip
        assert clave in criterio["rentabilidad"]
    meta = leer_yaml(META)["propios"]
    assert {"percentil_alto", "techo_no_gana_si_percentil_alto_por_debajo_de_r"} <= set(meta)
    registro = cargar_registro(PARAMETROS)
    assert registro.texto("huso_operativa")


def test_el_mes_de_la_excepcion_es_un_propuesto_y_la_extension_sale_de_construccion() -> None:
    """Los meses de la extension (número de mes de construcción que no es de un propuesto, en su
    año) son los «4 u 8» de la prosa de PREMISA-COSTES.yaml."""
    doc = leer_yaml(RUTA)
    propuestos = leer_yaml(PREMISA)["backtest_del_trader"]["meses"]["propuestos"]
    assert doc["meses"]["con_la_excepcion"] in propuestos
    numeros = {int(m[5:]) for m in leer_yaml(CRITERIO)["construccion"]}
    numeros -= {int(m[5:]) for m in propuestos}
    assert numeros == {4, 8}
    assert "4 u 8" in leer_yaml(PREMISA)["backtest_del_trader"]["meses"]["extension"]


def test_el_factor_de_pip_a_punto_es_el_del_registro() -> None:
    """Un pip es una unidad del cuarto decimal con 5 digitos: escala_puntos entre 10 elevado a
    (instrumento_digitos - 1) da los puntos por pip, y escala_puntos es 10 elevado a los digitos."""
    doc = leer_yaml(RUTA)
    digitos = cargar_registro(PARAMETROS).entero("instrumento_digitos")
    escala = leer_yaml(CRITERIO)["escala_puntos"]
    assert escala == 10**digitos
    assert doc["unidades"]["puntos_por_pip"] == escala // 10 ** (digitos - 1)
    assert doc["unidades"]["mediana_de_d_se_imprime_en"].startswith("pips")


def test_un_estado_cambiado_rompe(tmp_path: Path) -> None:
    """Rompe a proposito: «no válida» por «no valida» cambia el sha256 y la rechaza."""
    texto = RUTA.read_bytes().decode("utf-8")
    linea = "  no_valida: no válida\n"
    assert texto.count(linea) == 1
    mutado = tmp_path / "MEDIDA-COSTES-2024.yaml"
    mutado.write_bytes(texto.replace(linea, "  no_valida: no valida\n").encode("utf-8"))
    assert _sha256(mutado.read_bytes()) != SHA256
    assert problemas(leer_yaml(mutado)) == ["los estados de cuando_vale no son los admitidos"]


def test_una_cifra_copiada_rompe(tmp_path: Path) -> None:
    """Rompe a proposito: copiar el spread de PREMISA-COSTES.yaml en lugar de remitir a su clave."""
    texto = RUTA.read_bytes().decode("utf-8")
    linea = (
        "  menos_spread: p menos premisa backtest_del_trader.condiciones.spread_pips en cada "
        "operación (ADR-0101, punto 1)\n"
    )
    assert texto.count(linea) == 1
    mutado = tmp_path / "MEDIDA-COSTES-2024.yaml"
    mutado.write_bytes(texto.replace(linea, '  menos_spread: "0.2"\n').encode("utf-8"))
    assert problemas(leer_yaml(mutado)) == ["copia cifras ya pre-registradas: ['0.2']"]
