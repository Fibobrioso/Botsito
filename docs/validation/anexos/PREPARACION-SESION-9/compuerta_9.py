"""0.5 de trabajo/preparacion-sesion-9: la compuerta de ADR-0093 §3 a) a c) y las H4 cargadas, HOY,
sobre las candidatas de la sesion 9.

Copia de `anexos/LAMINAS-7B/compuerta_7b.py` (que es copia de `anexos/PREPARACION-SESION-7/dias_d3.py`)
con `anexos/LAMINAS-7B/h4_cargadas.py` dentro. Cambia: CANDIDATAS (las de 0.1 y todas las sesiones de
julio del 1 al 17); las filas «posible M» se leen de la corrida mas reciente,
`anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt` (spec anterior a ADR-0097 y a A-43 =
no_cuenta), y ademas de la de RECORRIDA-CONSTRUCCION-2, para ver si difieren; y marca las sesiones ya
operadas en la 7a o la 7b (no son dia nuevo).

Uso (desde la raiz del repo): uv run python docs/validation/anexos/PREPARACION-SESION-9/compuerta_9.py
a) el dia es dev de un mes de construccion y no esta en casos_ocultos ni en casos_reservados (se
   cuenta, no se imprime ningun id);
b) el dia de mercado anterior (el laborable anterior) tambien es dev de construccion y no oculto;
c) ninguna hora perdida dentro de la sesion (anexos/RESPALDO-M1/horas_perdidas.py, ventana en
   Europe/Madrid) y ninguna fila «posible M» de la sesion;
H4) las H4 cerradas cargadas al abrir la sesion, como el arnes (`arnes.dias_de_mercado`), minimo 60.
Imprime solo recuentos y si/no: ningun sesgo, precio ni operacion.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from botsito.cases import visto
from botsito.cases.criterio_fidelidad import cargar_criterio
from botsito.cases.holdout import casos_ocultos, casos_reservados
from botsito.cases.paquete import cargar_config
from botsito.config.ajustes import carpeta_datos
from botsito.config.registro import cargar_registro
from botsito.engine import arnes
from botsito.engine.relojes import reloj_de_las_sesiones

REPO = Path(".")
MADRID = ZoneInfo("Europe/Madrid")
SESIONES = {"07-11": (7, 11), "11-15": (11, 15)}
PATRONES = {
    "RC3": REPO / "docs/validation/anexos/RECORRIDA-CONSTRUCCION-3/patrones-cuenta-por-mes.txt",
    "RC2": REPO / "docs/validation/anexos/RECORRIDA-CONSTRUCCION-2/patrones-cuenta-por-mes.txt",
}
MINIMO_H4 = 60

JULIO = ["2026-07-01", "2026-07-02", "2026-07-03", "2026-07-06", "2026-07-07", "2026-07-08",
         "2026-07-09", "2026-07-10", "2026-07-13", "2026-07-14", "2026-07-15", "2026-07-16",
         "2026-07-17"]  # fmt: skip
CANDIDATAS = {
    "julio del 1 al 17 (todas las sesiones)": [f"{d} {s}" for d in JULIO for s in SESIONES],
    "abril y enero (herencias de 0.1)": ["2026-04-27 11-15", "2026-04-24 07-11",
                                         "2026-04-15 11-15", "2026-04-13 07-11",
                                         "2026-01-19 11-15", "2026-01-21 07-11",
                                         "2026-01-22 11-15"],
}  # fmt: skip
# Operadas por el trader en la 7a (SESION-07-EXTRACCION.md: sesiones 1 a 4 y la reserva del 13 de
# abril; la del 6 de julio no se hizo) y en la 7b (SESION-08-EXTRACCION.md §4: sesiones 1 a 4 y la
# reserva del 21 de enero; las del 22 de enero y el 16 de julio no se hicieron). El 2026-07-03 de 7 a
# 11 esta ademas gastado (SESION-07-EXTRACCION.md, PARADA 2).
OPERADAS = {
    "2026-07-07 11-15": "7a", "2026-07-02 11-15": "7a", "2026-07-03 07-11": "7a (gastada)",
    "2026-07-15 11-15": "7a", "2026-04-13 07-11": "7a (reserva)",
    "2026-04-24 07-11": "7b", "2026-04-15 11-15": "7b", "2026-04-27 11-15": "7b",
    "2026-01-19 11-15": "7b", "2026-01-21 07-11": "7b (reserva)",
}  # fmt: skip


def horas_perdidas() -> tuple[str, ...]:
    # la ruta, LITERAL: la guardia de Claude Code niega cargar un modulo por una ruta calculada
    # (respuesta del consultor a la PARADA de la fase 0 de trabajo/guardia-g1, punto 9)
    spec = importlib.util.spec_from_file_location(
        "horas_perdidas_anexo", "docs/validation/anexos/RESPALDO-M1/horas_perdidas.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return tuple(mod.HORAS_PERDIDAS)


def ventana_utc(dia: str, sesion: str) -> tuple[datetime, datetime]:
    a, b = SESIONES[sesion]
    d = date.fromisoformat(dia)
    ini = datetime(d.year, d.month, d.day, a, tzinfo=MADRID).astimezone(ZoneInfo("UTC"))
    fin = datetime(d.year, d.month, d.day, b, tzinfo=MADRID).astimezone(ZoneInfo("UTC"))
    return ini, fin


def posibles_m(ruta: Path) -> dict[tuple[str, str], int]:
    salida: dict[tuple[str, str], int] = {}
    fila = re.compile(r"posible M[^\]]*\]: (?:trader|bot) \| (\d{4}-\d{2}-\d{2}) \| (\S+) \|")
    for ln in ruta.read_text(encoding="utf-8").splitlines():
        m = fila.search(ln)
        if m:
            salida[(m.group(1), m.group(2))] = salida.get((m.group(1), m.group(2)), 0) + 1
    return salida


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    criterio = cargar_criterio(REPO)
    ocultos = casos_ocultos(REPO)
    reservados = casos_reservados(REPO)
    dev: set[str] = set()
    for mes in criterio.construccion:
        for caso, part in visto.asignacion(REPO, mes).items():
            if part == "dev":
                m = re.search(r"(\d{4}-\d{2}-\d{2})$", caso)
                assert m
                dev.add(m.group(1))
    oc_dias = {m.group(1) for c in ocultos if (m := re.search(r"(\d{4}-\d{2}-\d{2})", c))}
    re_dias = {m.group(1) for c in reservados if (m := re.search(r"(\d{4}-\d{2}-\d{2})", c))}
    print(f"construccion: {criterio.construccion}; dias dev: {len(dev)}")
    print(f"casos_ocultos: {len(ocultos)}; casos_reservados: {len(reservados)}")
    print(f"dias dev que estan en ocultos: {len(dev & oc_dias)}; en reservados: {len(dev & re_dias)}")

    def bueno(d: str) -> bool:
        return d in dev and d not in oc_dias and d not in re_dias

    def anterior(d: str) -> str:
        x = date.fromisoformat(d) - timedelta(days=1)
        while x.weekday() >= 5:
            x -= timedelta(days=1)
        return x.isoformat()

    excl_b = [d for d in sorted(dev) if not bueno(anterior(d))]
    print(f"condicion b) sobre los {len(dev)} dias dev: excluye {excl_b}")

    hp = horas_perdidas()
    pm = {k: posibles_m(r) for k, r in PATRONES.items()}
    for k, v in pm.items():
        print(f"filas posible M ({k}): {sum(v.values())} en {len(v)} sesiones")

    # H4 cargadas, como h4_cargadas.py
    todas = [s for ss in CANDIDATAS.values() for s in ss]
    registro = cargar_registro(REPO / "knowledge" / "spec" / "parametros.yaml")
    config = cargar_config(REPO / "knowledge" / "cases" / "kit" / "config.yaml")
    reloj = reloj_de_las_sesiones(registro)
    pedidos = {s.split()[0] for s in todas if bueno(s.split()[0])}
    meses = sorted({d[:7] for d in pedidos})
    dias = [d for d in arnes.dias_de_construccion(REPO, criterio, meses) if d.dia in pedidos]
    mercado = arnes.dias_de_mercado(REPO, carpeta_datos(REPO), config, registro, dias, reloj)
    sesiones_cfg = {s.nombre: s for s in config.sesiones}

    def h4(dia: str, nombre: str) -> int | None:
        if dia not in mercado:
            return None
        apertura = reloj.instante(date.fromisoformat(dia), sesiones_cfg[nombre].desde)
        return len(mercado[dia].datos.velas_h4_cerradas(int(apertura)))

    for grupo, sesiones in CANDIDATAS.items():
        print(f"\n## {grupo}")
        pasan = nuevas = 0
        for s in sesiones:
            dia, ses = s.split()
            a = bueno(dia)
            ant = anterior(dia)
            b = bueno(ant)
            ini, fin = ventana_utc(dia, ses)
            dentro = []
            for h in hp:
                hi = datetime.strptime(h, "%Y-%m-%dT%HZ").replace(tzinfo=ZoneInfo("UTC"))
                if hi < fin and hi + timedelta(hours=1) > ini:
                    dentro.append(h)
            m3, m2 = pm["RC3"].get((dia, ses), 0), pm["RC2"].get((dia, ses), 0)
            c = not dentro and m3 == 0
            n = h4(dia, ses) if a else None
            cumple_h4 = n is not None and n >= MINIMO_H4
            ok = a and b and c and cumple_h4
            pasan += ok
            op = OPERADAS.get(s)
            nuevas += ok and op is None
            print(
                f"{s}: a) {'si' if a else 'NO'}; b) anterior "
                f"{ant + ' si' if b else 'NO (no es de construccion; sin la fecha)'}; "
                f"c) horas perdidas dentro {dentro or 'ninguna'}, posible M RC3 {m3} (RC2 {m2}); "
                f"H4 cargadas {n if n is not None else '-'}"
                f" -> {'PASA' if ok else 'NO PASA'}"
                f"{'; ya operada en la ' + op if op else ''}"
            )
        print(f"pasan {pasan} de {len(sesiones)}; de ellas, dia nuevo (no operado en la 7a ni la 7b): {nuevas}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
