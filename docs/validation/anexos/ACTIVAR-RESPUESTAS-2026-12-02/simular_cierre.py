"""Simula las lineas preparadas para el cierre de `trabajo/activar-respuestas-2026-12-02`
(ACTIVAR-RESPUESTAS-2026-12-02.md, «Para la orden de cierre»; encargo, §6), sin aplicarlas: la F
reescrita (sigue viva); la J sale de la Next Action (C.4) con su registro «# Next Action HECHA · J ·»
al final de HISTORIA; en Technical Debt sale la linea del docstring de test_kit.py (C.3) y la de
A-35 se reescribe (A-35 sigue ABIERTA); en la hoja de ruta, G.2 sin J ni NA:J, R4.6 con lo que quedo
de A-35, A-43, A-48 y A-58, y A.2 y A.5 con la respuesta de FTMO (C.5). Como
`anexos/RECORRIDA-CONSTRUCCION-3/simular_cierre.py`: contra `tests/unit/test_hoja_de_ruta.py` (a,
b, c y d) y `tests/unit/test_project_state.py`, cargados por su ruta LITERAL.

Lee PROJECT_STATE.md, HOJA-DE-RUTA.md, HISTORIA.md, ambiguedades.yaml y las extracciones de sesion
del directorio de trabajo (la raiz del repo) y aplica en memoria sustituciones exactas (cada una
casa UNA vez). Las comprobaciones de PROJECT_STATE corren sobre una copia en una carpeta temporal
fuera del repo, que se borra al acabar. En el repo no escribe nada. Simula tambien las cabeceras que
escribe el ritual, con un sha de relleno.

    uv run python -B docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/simular_cierre.py
"""

# ruff: noqa: E501  (las sustituciones son literales de los documentos: tienen que casar tal cual)
from __future__ import annotations

import importlib.machinery
import importlib.util
import sys
import tempfile
from pathlib import Path
from types import ModuleType


def _modulo(spec: importlib.machinery.ModuleSpec | None) -> ModuleType:
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # type: ignore[union-attr]
thr = _modulo(importlib.util.spec_from_file_location("thr", "tests/unit/test_hoja_de_ruta.py"))
tps = _modulo(importlib.util.spec_from_file_location("tps", "tests/unit/test_project_state.py"))

raiz = Path.cwd()
ps = (raiz / "PROJECT_STATE.md").read_text(encoding="utf-8")
hoja = (raiz / "docs" / "plan" / "HOJA-DE-RUTA.md").read_text(encoding="utf-8")
historia = (raiz / "docs" / "state" / "HISTORIA.md").read_text(encoding="utf-8")
ambiguedades = (raiz / "knowledge" / "spec" / "ambiguedades.yaml").read_text(encoding="utf-8")


def cambiar(texto: str, viejo: str, nuevo: str) -> str:
    assert texto.count(viejo) == 1, viejo[:80]
    return texto.replace(viejo, nuevo)


bytes_rama = len(ps.encode("utf-8"))

# --- PROJECT_STATE: la F (lo que quedo de A-35, A-43, A-48 y A-58, y lo siguiente)
F_VIEJA = next(x for x in ps.splitlines() if x.startswith("F. "))
F_NUEVA = cambiar(
    F_VIEJA,
    "A-35, A-43 y A-58, contestadas por WhatsApp (RESPUESTAS-TRADER-2026-12-01.md), a activar; A-48, a la sesión siguiente.",
    "A-35, A-43, A-48 y A-58, activadas el 2026-12-02 (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta por palabras del trader y le quita dos parejas en julio con cuenta diaria (07-07 y 07-13, de 07 a 11), que van a la sesión 9 como contradicción entre lo dicho y lo hecho; A-43, abierta solo por la retoma; A-35, A-48 y A-58, a la sesión 9. Lo siguiente: la rama que prepara la sesión 9 (R4.6), que paga la deuda de las láminas y no graba hasta R4.7.",
)
ps = cambiar(ps, F_VIEJA + "\n", F_NUEVA + "\n")

# --- PROJECT_STATE: la J sale (C.4), con la linea en blanco que la sigue
J_VIEJA = next(x for x in ps.splitlines() if x.startswith("J. "))
ps = cambiar(ps, J_VIEJA + "\n\n", "")

# --- PROJECT_STATE: Technical Debt
DEUDA_TEST_KIT = next(x for x in ps.splitlines() if x.startswith("- tests/unit/test_kit.py:706-707"))
ps = cambiar(ps, DEUDA_TEST_KIT + "\n", "")
ps = cambiar(
    ps,
    "- A-35, ABIERTA y bloqueante: contestada por WhatsApp el 2026-12-01, a activar.\n",
    "- A-35, ABIERTA y bloqueante: respondida en parte el 2026-12-01 y el 2026-12-02; a la sesión 9 (R4.6).\n",
)

# --- HISTORIA: el registro de la J, al final (detras del ultimo Archivo en que estaba viva)
historia += (
    "\n# Next Action HECHA · J · sale de PROJECT_STATE.md en trabajo/activar-respuestas-2026-12-02 (2026-12-02)\n\n"
    "Su texto literal en la Next Action (decision de proceso del consultor del 2026-12-02, C.4 de su encargo; ACTIVAR-RESPUESTAS-2026-12-02.md):\n\n"
    + J_VIEJA
    + "\n\nLa decision: kit hoja y la hoja Word del kit quedan solo para el paquete congelado de la sesion 1; las sesiones se preparan con PREGUNTAS-*.md, el PDF del consultor y las laminas (ADR-0093, y D1 de la preparacion de la 7). No se toca codigo.\n"
)

# --- La hoja de ruta: G.2 sin J ni NA:J
hoja = cambiar(hoja, "- **Refs:** NA:J · NA:N · HER:6", "- **Refs:** NA:N · HER:6")
hoja = cambiar(
    hoja,
    "la revisión de `ev-v7-001550-82e5cffc` (L); `kit hoja` roto para un paquete nuevo\n  (J, antes de la próxima sesión que etiquete días); el calendario",
    "la revisión de `ev-v7-001550-82e5cffc` (L); el calendario",
)
hoja = cambiar(
    hoja,
    "- **Depende de:** nada (J, antes de la próxima sesión que etiquete días).",
    "- **Depende de:** nada.",
)

# --- R4.6: lo que quedo de las cuatro y las dos sesiones candidatas
hoja = cambiar(
    hoja,
    "A-43, A-48 y A-58, contestadas por WhatsApp el 2026-12-01 (RESPUESTAS-TRADER-2026-12-01.md); A-43 sale de la lista si la activación la resuelve.",
    "A-35, A-43, A-48 y A-58, activadas en lo que contestó el trader el 2026-12-01 y el 2026-12-02 (ACTIVAR-RESPUESTAS-2026-12-02.md): toma_antes_de_la_ventana pasó a no_cuenta por sus palabras, y ninguna sale de la lista. A-43, solo por la retoma, junto con A-35 (hipótesis del consultor: lo de antes de las 7 fue una mecha y no una toma, así que pueden ser la misma duda), sobre las sesiones 2026-07-07 y 2026-07-13 de 07 a 11, que con no_cuenta pierden su pareja (contradicción entre lo dicho y lo hecho); en la preparación se mira en el vídeo de julio, por instantes localizados por la voz, qué hizo el precio antes de las 7 y qué tomó él. A-58, sobre una H4 real, con 07:28 del vídeo como «Lo que nos has dicho». A-48, reformulada sobre una lámina con la zona de control completamente validada.",
)

# --- A.2 y A.5: FTMO contesto (C.5)
hoja = cambiar(
    hoja,
    "respuesta pendiente, y la medida de F17 no se lanza sin ella (F17-ORDENES.md).",
    "FTMO contestó el 2026-11-27 y el 2026-12-02 (ticket MBL-WDWQW-823; parafraseado en ACTIVAR-RESPUESTAS-2026-12-02.md, «Correos de FTMO del 26-nov al 2-dic»): la medida de las órdenes stop no se corre (decisión del 2026-11-27), F17 de solo lectura sigue y R17 queda como riesgo para el ADR de C.",
)
hoja = cambiar(
    hoja,
    "y no se lanza hasta que FTMO conteste el correo del 2026-11-26 (A.2).",
    "y no se corre: FTMO contestó (A.2) y la medida se dejó el 2026-11-27; el historial y el grabador, de solo lectura, siguen.",
)

# --- Las comprobaciones de la hoja de ruta
ids = thr._ids_existentes()
funciones = thr._funcionalidades()
vivas = thr.entradas_vivas(ps)
estados = thr._estados_de_ambiguedades(ambiguedades)
print(f"letras vivas en la copia: {' '.join(sorted(vivas))}; F viva? {'F' in vivas}; J viva? {'J' in vivas}")
print(f"NA:J en la hoja? {'NA:J' in hoja}; «(J,» en la hoja? {'(J,' in hoja}")
print("a:", thr.problemas_a(ps, hoja))
print("b:", thr.problemas_b(ps, hoja, historia, ids, funciones))
print("c:", thr.problemas_c(ps))
print("d:", thr.problemas_d(hoja, thr._extracciones(), estados))
print(f"J registrada tras su ultima vida? {'J' in thr.letras_registradas_tras_su_ultima_vida(historia)}")


def _seccion(texto: str, titulo: str, nuevo: str) -> str:
    viejo = texto.split(f"## {titulo}\n", 1)[1].split("\n\n", 1)[0]
    return cambiar(texto, f"## {titulo}\n{viejo}\n", f"## {titulo}\n{nuevo}\n")


# las cabeceras que escribe el ritual, con la forma de las de main y un sha de 8 de relleno
SHA = "xxxxxxxx"
ps_cierre = _seccion(ps, "Current Branch", "main")
ps_cierre = _seccion(
    ps_cierre,
    "Current Feature",
    "Ninguna abierta: trabajo/activar-respuestas-2026-12-02 cerrada en main (stable/F39x-activar-respuestas). Lo siguiente, en la Next Action (F).",
)
ps_cierre = _seccion(
    ps_cierre,
    "Stable Main State",
    f"{SHA} · merge de `trabajo/activar-respuestas-2026-12-02` (tag `stable/F39x-activar-respuestas`), sobre `stable/F39w-respuestas-trader` (522a2b96). Informe docs/validation/ACTIVAR-RESPUESTAS-2026-12-02.md; el registro del cierre, al final de HISTORIA.",
)
ps_cierre = _seccion(
    ps_cierre,
    "Last Stable Commit",
    f"{SHA} · merge trabajo/activar-respuestas-2026-12-02: el vídeo y las notas del trader del 2026-12-02 (A-43 a no_cuenta) y los pagos de G.2, deuda y FTMO · tag stable/F39x-activar-respuestas",
)
with tempfile.TemporaryDirectory() as tmp:
    copia = Path(tmp)
    (copia / "PROJECT_STATE.md").write_text(ps_cierre, encoding="utf-8", newline="\n")
    tps.test_project_state_has_required_sections_in_order(copia)
    tps.test_project_state_declares_a_branch(copia)
    try:
        tps.test_project_state_cabe_en_el_tope(copia)
        tope = "cabe"
    except AssertionError:
        tope = "NO CABE"
print(
    f"PROJECT_STATE del cierre: {len(ps_cierre.encode('utf-8'))} bytes ({tope} en {tps.TOPE_BYTES}); "
    f"la rama hoy: {bytes_rama} bytes"
)
print(f"bytes de la F: antes {len(F_VIEJA.encode('utf-8'))}, despues {len(F_NUEVA.encode('utf-8'))}")
print(f"bytes de la J que sale: {len(J_VIEJA.encode('utf-8')) + 2}")
print(f"bytes de la linea de deuda que sale: {len(DEUDA_TEST_KIT.encode('utf-8')) + 1}")
