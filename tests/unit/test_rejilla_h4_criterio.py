"""El criterio de la lectura de la rejilla H4 real del servidor, pre-registrado antes de que
exista ningun journal v3 de la demo (`docs/plan/REJILLA-H4.yaml`; rama
`trabajo/rejilla-h4-servidor`, D4 del encargo; ADR-0027 §4 con su recuadro de ADR-0090 §2).

El yaml se fija por su sha256, escrito aqui: cambiar una cifra (o cualquier byte) exige cambiar
este test a la vista en el mismo commit, como `test_f17_historial_criterio.py`. Ademas se lee con
el lector estricto y se comprueban sus cifras y sus frases, que la rejilla que nombra es la de
`anclaje_h4` del registro, que los tres resultados del veredicto estan y se excluyen, y un test
rompe a proposito.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from botsito.comun.yaml_estricto import leer_yaml
from botsito.config.registro import cargar_registro

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "docs" / "plan" / "REJILLA-H4.yaml"
SHA256 = "6a8d1115d9a023fafdbb4de7deb1b9659cb9df994ad3c1f4cffae85c2c6e600a"

# Las cifras y el simbolo de D4, tal cual los decidio el consultor.
CIFRAS = {
    ("instante", "multiplo_s"): 1800,
    ("instante", "tolerancia_s"): 120,
    ("veredicto", "dias_minimo"): 5,
    ("veredicto", "inicios_de_dia_minimo"): 3,
}
FRASES = (
    ("universo", "regla"),
    ("universo", "fichero_que_valida"),
    ("universo", "fichero_que_no_valida"),
    ("universo", "cuentan"),
    ("universo", "arranque_que_manda"),
    ("universo", "reinicio"),
    ("universo", "distintas"),
    ("instante", "regla"),
    ("instante", "reloj_dudoso"),
    ("instante", "registro"),
    ("veredicto", "casa"),
    ("veredicto", "no_casa"),
    ("veredicto", "insuficiente"),
    ("veredicto", "orden"),
)


def _sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def problemas(doc: dict[str, Any]) -> list[str]:
    """Lo que no es lo pre-registrado: el simbolo, las cifras, las frases y lo que no autoriza."""
    salida: list[str] = []
    if doc.get("simbolo") != "EURUSD":
        salida.append("el simbolo no es EURUSD")
    for (bloque, clave), valor in CIFRAS.items():
        if (doc.get(bloque) or {}).get(clave) != valor:
            salida.append(f"{bloque}.{clave} no es {valor!r}")
    for bloque, clave in FRASES:
        if not str((doc.get(bloque) or {}).get(clave) or "").strip():
            salida.append(f"falta {bloque}.{clave}")
    for clave in ("rejilla", "dia_de_mercado", "lo_que_sigue", "no_imprime", "no_autoriza"):
        if not str(doc.get(clave) or "").strip():
            salida.append(f"falta {clave}")
    if "ADR-0027 §4" not in str(doc.get("lo_que_sigue") or ""):
        salida.append("lo_que_sigue no copia ADR-0027 §4")
    return salida


def test_el_yaml_es_el_pre_registrado() -> None:
    """Cualquier byte cambiado cambia el sha256: el test se cambia a la vista con el yaml."""
    assert _sha256(RUTA.read_bytes()) == SHA256


def test_el_yaml_va_con_saltos_lf() -> None:
    assert b"\r" not in RUTA.read_bytes()


def test_las_cifras_y_las_frases_son_las_de_d4() -> None:
    assert problemas(leer_yaml(RUTA)) == []


def test_la_rejilla_que_nombra_es_la_de_anclaje_h4_del_registro() -> None:
    """D4 c: la rejilla es la del repo; si `anclaje_h4` cambiara, el yaml quedaria desfasado y este
    test lo diria (el yaml no cambia ningun valor, D4 e)."""
    anclaje = cargar_registro(RAIZ / "knowledge" / "spec" / "parametros.yaml").hora("anclaje_h4")
    texto = str(leer_yaml(RUTA)["rejilla"])
    assert f"{anclaje.hora} {anclaje.huso}" in texto
    assert "anclaje_h4" in texto and "MINUTOS_H4" in texto
    assert "limites_entre" in texto and "limites_del_dia" in texto


def test_el_veredicto_tiene_tres_resultados_en_su_orden() -> None:
    """Los tres, en una cadena de «si no» (que los hace excluyentes); que el lector los aplique asi
    lo prueba test_leer_rejilla_h4.py (revisor de R6a.8, a7: «"CASA" in» no podia fallar)."""
    v = leer_yaml(RUTA)["veredicto"]
    assert {"casa", "no_casa", "insuficiente"} <= set(v)
    orden = v["orden"]
    assert orden.index("NO CASA") < orden.index("si no, CASA") < orden.index("si no, INSUFICIENTE")
    assert "no es un veredicto" in v["insuficiente"]


def test_una_cifra_cambiada_rompe(tmp_path: Path) -> None:
    """Rompe a proposito: los dias minimos a 4 cambian el sha256 y la rechazan."""
    texto = RUTA.read_bytes().decode("utf-8")
    linea = "  dias_minimo: 5\n"
    assert texto.count(linea) == 1
    mutado = tmp_path / "REJILLA-H4.yaml"
    mutado.write_bytes(texto.replace(linea, "  dias_minimo: 4\n").encode("utf-8"))
    assert _sha256(mutado.read_bytes()) != SHA256
    assert problemas(leer_yaml(mutado)) == ["veredicto.dias_minimo no es 5"]
