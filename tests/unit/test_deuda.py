"""La deuda tecnica abierta vive en docs/state/DEUDA.md (rama `trabajo/deuda-a-su-fichero`).

Hasta el 2026-12-08 era la seccion «## Technical Debt» de PROJECT_STATE.md, y pesaba mas de la mitad
de un fichero con tope de 25.000 bytes (`tests/unit/test_project_state.py`). Por decision de Aleks
del 2026-12-08 (docs/state/README.md) sale a un fichero propio, con sus tests; el tope no cambia.

Lo que se fija aqui, cada cosa con su caso que rompe:

- la seccion «## Technical Debt» de PROJECT_STATE.md sigue existiendo (la exigen
  `test_project_state.py` y `test_documentos_vivos.py`) y lleva EXACTAMENTE una linea, el puntero,
  y ninguna vineta: una deuda que vuelva a PROJECT_STATE.md se ve aqui;
- docs/state/DEUDA.md existe, tiene cabecera (todo lo que va antes de la primera linea que empieza
  por «- ») y, tras ella, solo vinetas de una linea, sin lineas en blanco.

Las rutas que cita DEUDA.md las mira `tests/unit/test_project_state_rutas.py`, con la misma
expresion que las de PROJECT_STATE.md; los ids (`ev-*`, `fb-*`, `ADR-NNNN`), `ids_citados`, que
recorre todo `docs/` (`src/botsito/validation/ids_citados.py`, `documentos`).
"""

from __future__ import annotations

from pathlib import Path

import pytest

ESTADO = "PROJECT_STATE.md"
DEUDA = "docs/state/DEUDA.md"
SECCION = "## Technical Debt"
PUNTERO = "La deuda abierta vive en docs/state/DEUDA.md (una línea por deuda)."
VINETA = "- "


def lineas_de_la_seccion(texto: str) -> list[str] | None:
    """Las lineas de «## Technical Debt» de PROJECT_STATE.md, sin su encabezado; None si no esta."""
    lineas = texto.split("\n")
    if SECCION not in lineas:
        return None
    inicio = lineas.index(SECCION) + 1
    fin = next((i for i in range(inicio, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
    return lineas[inicio:fin]


def problemas_del_puntero(texto: str) -> list[str]:
    seccion = lineas_de_la_seccion(texto)
    if seccion is None:
        return [f"{ESTADO} no tiene la seccion «{SECCION}»"]
    salida = [
        f"{ESTADO}, «{SECCION}»: una vineta de deuda ({linea[:60]!r}); la deuda vive en {DEUDA}"
        for linea in seccion
        if linea.startswith(VINETA)
    ]
    con_texto = [linea for linea in seccion if linea.strip()]
    if con_texto != [PUNTERO]:
        salida.append(
            f"{ESTADO}, «{SECCION}»: tiene que llevar solo la linea {PUNTERO!r}; "
            f"lleva {con_texto!r}"
        )
    return salida


def problemas_de_la_forma(texto: str) -> list[str]:
    salida: list[str] = []
    if "\r" in texto:
        salida.append(f"{DEUDA}: lleva CR; va con LF")
    if not texto.endswith("\n"):
        salida.append(f"{DEUDA}: no acaba en salto de linea")
    lineas = texto.split("\n")[:-1] if texto.endswith("\n") else texto.split("\n")
    primera = next((i for i, linea in enumerate(lineas) if linea.startswith(VINETA)), None)
    cabecera = lineas if primera is None else lineas[:primera]
    if not any(linea.strip() for linea in cabecera):
        salida.append(f"{DEUDA}: sin cabecera (lo que va antes de la primera vineta)")
    if primera is None:
        return salida
    for n, linea in enumerate(lineas[primera:], start=primera + 1):
        if not linea.startswith(VINETA) or not linea[len(VINETA) :].strip():
            salida.append(f"{DEUDA}:{n}: tras la cabecera, solo vinetas de una linea: {linea!r}")
    return salida


def problemas(repo: Path) -> list[str]:
    salida = problemas_del_puntero((repo / ESTADO).read_text(encoding="utf-8"))
    ruta = repo / DEUDA
    if not ruta.is_file():
        return [*salida, f"falta {DEUDA}"]
    return salida + problemas_de_la_forma(ruta.read_bytes().decode("utf-8"))


def test_project_state_solo_apunta_a_la_deuda(repo: Path) -> None:
    assert problemas_del_puntero((repo / ESTADO).read_text(encoding="utf-8")) == []


def test_la_deuda_vive_en_su_fichero_con_su_forma(repo: Path) -> None:
    assert problemas(repo) == []


# ------------------------------------------------- roto a proposito: cada caso tiene que fallar

ESTADO_BUENO = (
    "# PROJECT STATE\n\n## Known Ambiguities\nnada\n\n"
    f"{SECCION}\n{PUNTERO}\n\n## Reglas vivas\nnada\n"
)
DEUDA_BUENA = (
    "# Deuda tecnica abierta\n\nUna linea por deuda.\n\n"
    "- Una deuda (INFORME.md).\n- Otra deuda (OTRO.md §2).\n"
)


def _repo(tmp_path: Path, estado: str = ESTADO_BUENO, deuda: str | None = DEUDA_BUENA) -> Path:
    (tmp_path / ESTADO).write_text(estado, encoding="utf-8", newline="\n")
    if deuda is not None:
        (tmp_path / "docs" / "state").mkdir(parents=True)
        (tmp_path / DEUDA).write_bytes(deuda.encode("utf-8"))
    return tmp_path


def test_el_arbol_bueno_pasa(tmp_path: Path) -> None:
    assert problemas(_repo(tmp_path)) == []


@pytest.mark.parametrize(
    ("estado", "esperado"),
    [
        (
            ESTADO_BUENO.replace(PUNTERO, PUNTERO + "\n- Una deuda que vuelve (X.md)."),
            "una vineta de deuda",
        ),
        (ESTADO_BUENO.replace(PUNTERO + "\n", ""), "tiene que llevar solo la linea"),
        (
            ESTADO_BUENO.replace(PUNTERO, PUNTERO.replace("DEUDA.md", "OTRA.md")),
            "tiene que llevar solo la linea",
        ),
        (ESTADO_BUENO.replace(PUNTERO, PUNTERO + "\nY una frase mas."), "tiene que llevar solo"),
        (ESTADO_BUENO.replace(SECCION + "\n", ""), "no tiene la seccion"),
    ],
    ids=[
        "vineta-en-project-state",
        "sin-puntero",
        "puntero-cambiado",
        "linea-de-mas",
        "sin-seccion",
    ],
)
def test_project_state_roto_falla(tmp_path: Path, estado: str, esperado: str) -> None:
    salida = problemas(_repo(tmp_path, estado=estado))
    assert any(esperado in p for p in salida), salida


def test_sin_deuda_md_falla(tmp_path: Path) -> None:
    assert problemas(_repo(tmp_path, deuda=None)) == [f"falta {DEUDA}"]


@pytest.mark.parametrize(
    ("deuda", "esperado"),
    [
        (DEUDA_BUENA.replace("- Otra deuda", "Otra deuda"), "solo vinetas de una linea"),
        (DEUDA_BUENA.replace("\n- Otra", "\n\n- Otra"), "solo vinetas de una linea"),
        (DEUDA_BUENA + "  sigue la deuda en otra linea\n", "solo vinetas de una linea"),
        (DEUDA_BUENA + "- \n", "solo vinetas de una linea"),
        ("- Una deuda sin cabecera (X.md).\n", "sin cabecera"),
        (DEUDA_BUENA.rstrip("\n"), "no acaba en salto de linea"),
        (DEUDA_BUENA.replace("\n", "\r\n"), "lleva CR"),
    ],
    ids=[
        "linea-que-no-es-vineta",
        "linea-en-blanco",
        "vineta-de-dos-lineas",
        "vineta-vacia",
        "sin-cabecera",
        "sin-salto-final",
        "con-cr",
    ],
)
def test_deuda_md_rota_falla(tmp_path: Path, deuda: str, esperado: str) -> None:
    salida = problemas(_repo(tmp_path, deuda=deuda))
    assert any(esperado in p for p in salida), salida
