"""Caso limite fuera de las 13 familias: P1 declarada dos veces, la primera partida y ABIERTA y la
ultima bien formada y ABIERTA. Sin git. Imprime que hace gastar_pregunta y como queda leida."""

import tempfile
from pathlib import Path

from botsito.cases.holdout import (
    FICHERO_PREREGISTRO,
    HoldoutCerradoError,
    _PREGUNTA,
    gastar_pregunta,
    preguntas_del_preregistro,
)

TEXTO = (
    "# PREREGISTRO\n\n## Preguntas\n\n"
    "- pregunta: P1\n| estado: ABIERTA | particion: holdout-2 | partida\n"
    "- pregunta: P1 | estado: ABIERTA | particion: holdout-2 | bien formada\n"
)
with tempfile.TemporaryDirectory() as d:
    ruta = Path(d) / FICHERO_PREREGISTRO
    ruta.parent.mkdir(parents=True)
    ruta.write_bytes(TEXTO.encode("utf-8"))
    try:
        gastar_pregunta(Path(d), "P1")
        print("gastar: no lanza")
    except HoldoutCerradoError as exc:
        print("gastar: lanza:", str(exc)[:80])
    despues = ruta.read_text(encoding="utf-8")
    print("la puerta lee despues:", preguntas_del_preregistro(despues))
    print("estados de cada coincidencia:", [m.group("estado") for m in _PREGUNTA.finditer(despues)])
