"""0.0.2 de trabajo/puerta-antes-de-f26: las formas de linea que la puerta lee ABIERTAS, frente a
lo que hace `gastar_pregunta`. Sintetico y SIN git: cada forma se escribe con write_bytes en un
directorio temporal, en LF, CRLF, BOM y BOM+CRLF.

"La puerta lee" se reproduce con la lectura de `_commiteado_y_sin_cambios` despues de su
comprobacion de git (holdout.py:150): read_text(encoding="utf-8-sig").replace("\\r\\n", "\\n"),
y sobre ese texto `preguntas_del_preregistro`.

Uso: python medir_formas.py  (con el src que se quiera medir en el PYTHONPATH del entorno uv)
Imprime una linea por forma y codificacion, y un resumen por familia.
"""

from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path

import botsito.cases.holdout as puerta
from botsito.cases.holdout import (
    FICHERO_PREREGISTRO,
    HoldoutCerradoError,
    gastar_pregunta,
    preguntas_del_preregistro,
)

print("holdout.py medido:", puerta.__file__)
print("sha256 holdout.py:", hashlib.sha256(Path(puerta.__file__).read_bytes()).hexdigest()[:16])

CABECERA = "# PREREGISTRO\n\numbral: 0.8\n\n## Preguntas\n\n"
COLA = " | particion: holdout-2 | de que va\n"


def linea(estado_sep: str) -> str:
    return f"- pregunta: P1 | estado:{estado_sep}ABIERTA{COLA}"


FAMILIAS: dict[str, dict[str, str]] = {
    "0 control (un U+0020)": {"": linea(" ")},
    "1 sin espacio": {"": linea("")},
    "2 dos espacios": {"": linea("  ")},
    "3 tabulador": {"": linea("\t")},
    "4 espacio duro U+00A0": {"": linea("\u00a0")},
    "5 otros blancos Unicode": {
        f"U+{ord(c):04X}": linea(c)
        for c in [
            "\u2009",
            "\u202f",
            "\u3000",
            *[chr(x) for x in range(0x2000, 0x200B)],
            "\u205f",
            "\u1680",
            "\x1f",
        ]
    },
    "6 partida tras el id": {"": f"- pregunta: P1\n| estado: ABIERTA{COLA}"},
    "7 partida en otros puntos": {
        "tras el guion": f"-\npregunta: P1 | estado: ABIERTA{COLA}",
        "tras pregunta:": f"- pregunta:\nP1 | estado: ABIERTA{COLA}",
        "tras estado:": linea("\n"),
    },
    "8 separadores invisibles": {
        f"U+{ord(c):04X}": linea(c)
        for c in ["\u2028", "\u2029", "\x85", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e"]
    },
    "9 retorno suelto": {"": linea("\r")},
    "10 repetida GASTADA y despues ABIERTA": {
        "": f"- pregunta: P1 | estado: GASTADA{COLA}- pregunta: P1 | estado: ABIERTA{COLA}"
    },
    "11 repetida ABIERTA dos veces": {"": linea(" ") + linea(" ")},
    "12 literal mas adelante en la linea": {
        "": f"- pregunta: P1 | estado:ABIERTA | particion: holdout-2 | nota: estado: ABIERTA\n"
    },
    "14 lado seguro (la puerta NO la lee ABIERTA)": {
        "estado : ABIERTA": f"- pregunta: P1 | estado : ABIERTA{COLA}",
        "estado: abierta": f"- pregunta: P1 | estado: abierta{COLA}",
        "sin blanco antes de |": "- pregunta: P1 | estado: ABIERTA| particion: holdout-2\n",
        "U+200B": linea("\u200b"),
        "dos puntos U+FF1A": f"- pregunta: P1 | estado\uff1a ABIERTA{COLA}",
        "sangrada": f"  - pregunta: P1 | estado: ABIERTA{COLA}",
        "con asterisco": f"* pregunta: P1 | estado: ABIERTA{COLA}",
    },
}

CODIFICACIONES = {
    "LF": lambda t: t.encode("utf-8"),
    "CRLF": lambda t: t.replace("\n", "\r\n").encode("utf-8"),
    "BOM": lambda t: b"\xef\xbb\xbf" + t.encode("utf-8"),
    "BOM+CRLF": lambda t: b"\xef\xbb\xbf" + t.replace("\n", "\r\n").encode("utf-8"),
}


def lee_la_puerta(ruta: Path) -> str | None:
    texto = ruta.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    return preguntas_del_preregistro(texto).get("P1")


def medir(texto: str, codificar) -> tuple[str | None, str, bool, str | None]:
    with tempfile.TemporaryDirectory() as d:
        raiz = Path(d)
        ruta = raiz / FICHERO_PREREGISTRO
        ruta.parent.mkdir(parents=True)
        datos = codificar(CABECERA + texto)
        ruta.write_bytes(datos)
        antes = lee_la_puerta(ruta)
        try:
            gastar_pregunta(raiz, "P1")
            resultado = "no lanza"
        except HoldoutCerradoError as exc:
            resultado = "lanza: " + str(exc)[:60]
        cambia = ruta.read_bytes() != datos
        despues = lee_la_puerta(ruta)
        return antes, resultado, cambia, despues


resumen: dict[str, set[str]] = {}
for familia, formas in FAMILIAS.items():
    for nombre, texto in formas.items():
        for cod, codificar in CODIFICACIONES.items():
            antes, resultado, cambia, despues = medir(texto, codificar)
            if antes != "ABIERTA":
                veredicto = "la puerta no la lee ABIERTA"
            elif despues == "GASTADA":
                veredicto = "GASTADA"
            elif cambia:
                veredicto = "NO GASTADA, bytes cambiados"
            else:
                veredicto = "NO GASTADA, bytes iguales"
            if resultado != "no lanza":
                veredicto += " (gastar lanza)"
            resumen.setdefault(familia, set()).add(f"{cod}: {veredicto}")
            print(
                f"{familia:44s} | {nombre or '-':22s} | {cod:8s} | puerta antes={antes!a} | "
                f"gastar {resultado[:9]:9s} | bytes {'cambian' if cambia else 'iguales'} | "
                f"puerta despues={despues!a}"
            )

print()
print("RESUMEN por familia (union de lo medido en sus variantes):")
for familia, vistos in resumen.items():
    print(f"- {familia}: " + "; ".join(sorted(vistos)))
