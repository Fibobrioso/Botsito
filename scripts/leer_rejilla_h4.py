"""Lee las aperturas de las velas H4 del servidor que el EA de la capa escribe en el journal v3 de
la demo de FTMO (evento `vela_h4`, R6a.8) y dice si casan con la rejilla H4 del repo, segun el
criterio pre-registrado de `docs/plan/REJILLA-H4.yaml` (rama `trabajo/rejilla-h4-servidor`, D4 y
D5 de su encargo; ADR-0027 §4 con su recuadro de ADR-0090 §2).

SOLO LEE los journals que recibe, el yaml y el registro, y NO lleva ninguna cifra de negocio dentro:
el simbolo, el multiplo y la tolerancia del desfase y los minimos del veredicto salen del yaml; la
rejilla, de `anclaje_h4` del registro con la agregacion de velas del repo (`limites_entre` y
`limites_del_dia` de `botsito.data.agregacion`, con `MINUTOS_H4`); el reloj del registro, que va al
lado como dato, de `broker_offset_base` y `broker_dst` (el `RelojServidor` de
`scripts/leer_historial_f17.py`, sin copiarlo). Cada fichero se valida con el validador de
`botsito.mql5bridge.journal`. No imprime ningun precio: el journal no los trae.

    uv run python scripts/leer_rejilla_h4.py <journal o carpeta>... --commit <sha> --salida <f>
    uv run python scripts/leer_rejilla_h4.py <journal o carpeta>... --commit <sha> --solo-validar

`--commit` es el commit cuyo `mql5/` se compilo e instalo en la demo (D7 del encargo): de su
`Generado.mqh` sale el `capa_hash` que tienen que llevar las lineas que cuentan.

Los journals se dan sueltos o por carpeta (de una carpeta, sus `journal_*.jsonl`, sin bajar a sus
subcarpetas), y su nombre tiene que ser exactamente `journal_AAAAMMDD.jsonl`, cada uno una vez: un
fichero que no existe, otro nombre (una copia de Windows, «... (2)» o «... - copia») o el mismo
nombre dos veces es un error, con salida 2, y no se adivina cual es el bueno (D1 de la rama
`trabajo/copia-del-journal`).

`--solo-validar` es la pasada previa (D2 de esa rama): del yaml solo lee el simbolo; no carga el
registro, no calcula ninguna apertura ni da veredicto, y no escribe `--salida`, que con ella deja de
ser obligatoria. Imprime, por fichero y en el orden en que se leen, si valida (y si no, el motivo) y
su enlace con el anterior; si valida, sus lineas y cuantas de cada evento, y de cada `arranque` su
`cadena_anterior`, si su `simbolo` es el del criterio, si su `capa_hash` es el de `--commit`, su
`version_ea` y su `build`. Su ultima linea es una de tres: `COPIA: VALE` (salida 0), `COPIA: VALE
SALVO EL ULTIMO FICHERO` (salida 0: solo el ultimo no vale, y es porque su ultima linea esta
cortada) o `COPIA: NO VALE` (salida 1).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import re
import subprocess
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parents[1]
CRITERIO = Path("docs") / "plan" / "REJILLA-H4.yaml"
REGISTRO = Path("knowledge") / "spec" / "parametros.yaml"
GENERADO = "mql5/Include/Botsito/Capa/Generado.mqh"
F17 = Path("scripts") / "leer_historial_f17.py"
# Los motivos por los que una linea `vela_h4` de un fichero que valida no cuenta (D4 a y b).
SIN_ARRANQUE = "sin arranque conocido"
OTRO_SIMBOLO = "arranque en otro simbolo"
OTRO_CAPA_HASH = "arranque con otro capa_hash"
RELOJ_DUDOSO = "reloj del ordenador dudoso"
# El nombre de un journal, exacto: uno por dia del servidor (`mql5/JOURNAL.md`; D1 de la rama
# `trabajo/copia-del-journal`). Y los tres textos de la pasada previa (D2 de esa rama).
NOMBRE_JOURNAL = re.compile(r"journal_\d{8}\.jsonl", re.ASCII)
COPIA_VALE = "COPIA: VALE"
COPIA_VALE_SALVO = "COPIA: VALE SALVO EL ULTIMO FICHERO"
COPIA_NO_VALE = "COPIA: NO VALE"


class RejillaError(ValueError):
    """Algo que impide leer o decidir: el mensaje dice que, y no se adivina."""


def _src(raiz: Path) -> None:
    if str(raiz / "src") not in sys.path:
        sys.path.insert(0, str(raiz / "src"))


# ----------------------------------------------------------------------------- el criterio


@dataclass(frozen=True)
class Criterio:
    simbolo: str
    multiplo_s: int
    tolerancia_s: int
    dias_minimo: int
    inicios_de_dia_minimo: int
    lo_que_sigue: str
    sha256: str


def cargar_criterio(raiz: Path) -> Criterio:
    _src(raiz)
    from botsito.comun.yaml_estricto import leer_yaml

    ruta = raiz / CRITERIO
    doc = leer_yaml(ruta)
    return Criterio(
        simbolo=str(doc["simbolo"]),
        multiplo_s=int(doc["instante"]["multiplo_s"]),
        tolerancia_s=int(doc["instante"]["tolerancia_s"]),
        dias_minimo=int(doc["veredicto"]["dias_minimo"]),
        inicios_de_dia_minimo=int(doc["veredicto"]["inicios_de_dia_minimo"]),
        lo_que_sigue=str(doc["lo_que_sigue"]),
        sha256=hashlib.sha256(ruta.read_bytes()).hexdigest(),
    )


# ----------------------------------------------------------------- la rejilla y los relojes


@dataclass(frozen=True)
class Rejilla:
    """La rejilla H4 del repo desde `anclaje_h4`, y su dia de mercado (D4 c y d)."""

    anclaje: Any  # HoraLocal
    periodo_min: int

    def es_inicio_de_vela(self, instante: datetime) -> bool:
        from botsito.data.agregacion import limites_entre
        from botsito.data.velas import a_minuto
        from botsito.domain.velas import MinutoUtc

        if instante.second or instante.microsecond:
            return False
        m = a_minuto(instante)
        siguiente = MinutoUtc(m + 1)
        return limites_entre(m, siguiente, self.periodo_min, self.anclaje)[0] == m

    def inicio_del_dia(self, dia: date) -> datetime:
        """El instante UTC en que empieza el dia de mercado `dia` (su fecha en el huso del
        anclaje): el primer limite del dia entero."""
        from botsito.data.agregacion import limites_del_dia
        from botsito.data.velas import a_datetime
        from botsito.domain.velas import MINUTOS_POR_DIA

        return a_datetime(limites_del_dia(dia, MINUTOS_POR_DIA, self.anclaje)[0])

    def dia_de_mercado(self, instante: datetime) -> date:
        """La fecha, en el huso del anclaje, del dia de mercado al que pertenece `instante`: el
        ultimo dia cuyo inicio no pasa de `instante`."""
        from botsito.comun.husos import huso_canonico

        dia = instante.astimezone(huso_canonico(self.anclaje.huso)).date()
        while self.inicio_del_dia(dia) > instante:
            dia -= timedelta(days=1)
        return dia


def rejilla_del_registro(registro: Any) -> Rejilla:
    from botsito.cases.ventanas import MINUTOS_H4

    return Rejilla(registro.hora("anclaje_h4"), MINUTOS_H4)


def reloj_del_registro(raiz: Path, registro: Any) -> Any:
    """El `RelojServidor` de `scripts/leer_historial_f17.py` con `broker_offset_base` y
    `broker_dst` del registro (solo como dato, D4 b)."""
    spec = importlib.util.spec_from_file_location("leer_historial_f17", raiz / F17)
    if spec is None or spec.loader is None:
        raise RejillaError(f"no se puede cargar {F17.as_posix()}")
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["leer_historial_f17"] = modulo  # lo pide @dataclass al crear la clase
    try:
        spec.loader.exec_module(modulo)
    finally:
        sys.modules.pop("leer_historial_f17", None)
    return modulo.RelojServidor.del_registro(registro)


def capa_hash_del_commit(raiz: Path, commit: str) -> str:
    """El capa_hash del `Generado.mqh` de `commit` (el que el EA lleva en cada linea, D7)."""
    _src(raiz)
    from botsito.mql5bridge.generar_capa import capa_hash

    r = subprocess.run(
        ["git", "-C", str(raiz), "show", f"{commit}:{GENERADO}"], check=False, capture_output=True
    )
    if r.returncode != 0:
        raise RejillaError(f"{GENERADO} no esta en el commit {commit}")
    return capa_hash(r.stdout)


# ---------------------------------------------------------------------------- los ficheros


@dataclass(frozen=True)
class Fichero:
    nombre: str
    valida: bool
    motivo: str  # por que no valida, o ""
    enlace: str  # como se une al anterior, si valida
    lineas: tuple[Any, ...] = ()  # las `Linea` de journal.py, si valida


def validar_ficheros(ficheros: Sequence[tuple[str, bytes]]) -> list[Fichero]:
    """Cada fichero, en el orden de su nombre, segun `universo` del yaml: valida si journal.py lo
    valida entero por si solo (su primera linea puede seguir una cadena de un fichero anterior) y,
    si el anterior de la lista valido y este no abre una cadena nueva, ademas unido a ese."""
    from botsito.mql5bridge.journal import GENESIS, JournalError, leer

    salida: list[Fichero] = []
    anterior: tuple[str, bytes] | None = None
    for nombre, contenido in sorted(ficheros, key=lambda f: (Path(f[0]).name, f[0])):
        try:
            lineas = leer([(nombre, contenido)], sigue_de_fuera=True)
        except JournalError as e:
            salida.append(Fichero(nombre, False, str(e), ""))
            anterior = None
            continue
        if lineas[0].objeto["prev"] == GENESIS:
            enlace = "abre una cadena nueva"
        elif anterior is None:
            enlace = "su enlace con el anterior, sin comprobar: " + (
                "el anterior no valida" if salida else "es el primero"
            )
        else:
            try:
                leer([anterior, (nombre, contenido)], sigue_de_fuera=True)
            except JournalError as e:
                motivo = f"no sigue la cadena de {Path(anterior[0]).name}: {e}"
                salida.append(Fichero(nombre, False, motivo, ""))
                anterior = None
                continue
            enlace = f"sigue la cadena de {Path(anterior[0]).name}"
        salida.append(Fichero(nombre, True, "", enlace, tuple(lineas)))
        anterior = (nombre, contenido)
    return salida


# ---------------------------------------------------------------------------- las aperturas


def desfase_redondeado(desfase_s: int, multiplo_s: int) -> int:
    """El multiplo de `multiplo_s` mas cercano a `desfase_s` (a media distancia, el de arriba: con
    cualquier tolerancia menor que medio multiplo, esa linea es dudosa igual)."""
    q, r = divmod(desfase_s, multiplo_s)
    return (q + (1 if 2 * r >= multiplo_s else 0)) * multiplo_s


@dataclass(frozen=True)
class Cuenta:
    """Una linea `vela_h4` que cuenta, con su instante UTC y el que da el registro."""

    donde: str
    apertura: str  # reloj del servidor, tal cual
    instante: datetime  # UTC, por su desfase medido (D4 b)
    registro: datetime | None  # UTC, por el reloj del registro; None si no lo da
    registro_motivo: str


@dataclass
class Lectura:
    ficheros: list[Fichero]
    total: int = 0
    cuentan: list[Cuenta] = field(default_factory=list)
    no_cuentan: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))


def leer_aperturas(
    ficheros: Sequence[Fichero], capa_hash: str, criterio: Criterio, reloj: Any
) -> Lectura:
    """Las lineas `vela_h4` de los ficheros que validan, cada una con lo que la deja contar o no
    (D4 a y b). El `arranque` que manda es el ultimo de su misma cadena en lo que se ve."""
    from botsito.mql5bridge.journal import GENESIS

    lectura = Lectura(list(ficheros))
    arranque: dict[str, Any] | None = None
    for f in ficheros:
        if not f.valida:
            arranque = None
            continue
        for x in f.lineas:
            o = x.objeto
            if o["prev"] == GENESIS:
                arranque = None
            if o["ev"] == "arranque":
                arranque = o
                continue
            if o["ev"] != "vela_h4":
                continue
            lectura.total += 1
            donde = f"{Path(x.fichero).name}:{x.numero}"
            if arranque is None:
                lectura.no_cuentan[SIN_ARRANQUE].append(donde)
                continue
            if arranque["datos"]["simbolo"] != criterio.simbolo:
                lectura.no_cuentan[OTRO_SIMBOLO].append(donde)
                continue
            if arranque["capa_hash"] != capa_hash:
                lectura.no_cuentan[OTRO_CAPA_HASH].append(donde)
                continue
            redondo = desfase_redondeado(o["desfase_s"], criterio.multiplo_s)
            if abs(o["desfase_s"] - redondo) > criterio.tolerancia_s:
                lectura.no_cuentan[RELOJ_DUDOSO].append(f"{donde} (desfase_s {o['desfase_s']})")
                continue
            servidor = datetime.fromisoformat(o["datos"]["apertura"])
            instante = (servidor - timedelta(seconds=redondo)).replace(tzinfo=UTC)
            registro, motivo = _por_el_registro(reloj, servidor)
            lectura.cuentan.append(
                Cuenta(donde, o["datos"]["apertura"], instante, registro, motivo)
            )
    return lectura


def _por_el_registro(reloj: Any, servidor: datetime) -> tuple[datetime | None, str]:
    ms = int(servidor.replace(tzinfo=UTC).timestamp() * 1000)
    try:
        utc = reloj.a_utc(ms)
    except ValueError as e:
        return None, str(e)
    return datetime.fromtimestamp(utc / 1000, tz=UTC), ""


# ------------------------------------------------------------------------------- el veredicto


@dataclass(frozen=True)
class Apertura:
    apertura: str
    instante: datetime
    inicio_de_vela: bool
    dia: date
    inicio_de_dia: bool


def aperturas_distintas(lectura: Lectura, rejilla: Rejilla) -> list[Apertura]:
    """Los pares (apertura, instante UTC) distintos de las lineas que cuentan (D4 a), en orden."""
    pares = sorted({(c.instante, c.apertura) for c in lectura.cuentan})
    salida = []
    for instante, apertura in pares:
        dia = rejilla.dia_de_mercado(instante)
        salida.append(
            Apertura(
                apertura,
                instante,
                rejilla.es_inicio_de_vela(instante),
                dia,
                instante == rejilla.inicio_del_dia(dia),
            )
        )
    return salida


def veredicto(aperturas: Sequence[Apertura], criterio: Criterio) -> str:
    """D4 d: NO CASA si alguna no es inicio de vela; si no, CASA con los minimos; si no,
    INSUFICIENTE (que no es un veredicto)."""
    if any(not a.inicio_de_vela for a in aperturas):
        return "NO CASA"
    dias = {a.dia for a in aperturas}
    inicios = sum(a.inicio_de_dia for a in aperturas)
    if len(dias) >= criterio.dias_minimo and inicios >= criterio.inicios_de_dia_minimo:
        return "CASA"
    return "INSUFICIENTE"


def _hora(t: datetime | None) -> str:
    return "-" if t is None else t.strftime("%Y-%m-%dT%H:%M:%S")


def informe(
    lectura: Lectura,
    rejilla: Rejilla,
    criterio: Criterio,
    reloj: Any,
    capa_hash: str,
    commit: str,
) -> list[str]:
    """Las lineas de la salida: ficheros, lineas que no cuentan, aperturas y veredicto."""
    aperturas = aperturas_distintas(lectura, rejilla)
    validan = [f for f in lectura.ficheros if f.valida]
    salida = [
        f"CRITERIO: {CRITERIO.as_posix()} (pre-registrado; sha256 {criterio.sha256})",
        f"REJILLA: anclaje_h4 = {rejilla.anclaje}, velas de {rejilla.periodo_min} min "
        "(la agregacion del repo)",
        f"RELOJ DEL REGISTRO, como dato y sin uso en el veredicto: servidor = UTC + "
        f"{reloj.base_minutos} min + verano de {reloj.huso or 'ninguno'} "
        "(broker_offset_base y broker_dst)",
        f"CAPA_HASH que cuenta: {capa_hash} (Generado.mqh del commit {commit})",
        f"SIMBOLO que cuenta: {criterio.simbolo}",
        f"FICHEROS: {len(lectura.ficheros)}, validan {len(validan)}",
    ]
    for f in lectura.ficheros:
        estado = f"valida ({f.enlace})" if f.valida else f"NO VALIDA, no cuenta: {f.motivo}"
        salida.append(f"  {Path(f.nombre).name}: {estado}")
    salida.append(
        f"LINEAS vela_h4 en los ficheros que validan: {lectura.total}; cuentan "
        f"{len(lectura.cuentan)}"
    )
    for motivo in (SIN_ARRANQUE, OTRO_SIMBOLO, OTRO_CAPA_HASH, RELOJ_DUDOSO):
        donde = lectura.no_cuentan.get(motivo, [])
        if donde:
            salida.append(f"  no cuentan, {motivo}: {len(donde)} ({', '.join(donde)})")
    salida.append(f"APERTURAS DISTINTAS que cuentan: {len(aperturas)}")
    for a in aperturas:
        salida.append(
            f"  {a.apertura} servidor -> {_hora(a.instante)} UTC: inicio de vela "
            f"{'si' if a.inicio_de_vela else 'NO'}; dia de mercado del {a.dia.isoformat()}; "
            f"inicio de su dia {'si' if a.inicio_de_dia else 'no'}"
        )
    repetidas = defaultdict(set)
    for a in aperturas:
        repetidas[a.apertura].add(a.instante)
    for apertura, instantes in sorted(repetidas.items()):
        if len(instantes) > 1:
            horas = ", ".join(_hora(t) for t in sorted(instantes))
            salida.append(f"  la misma apertura {apertura} sale con dos instantes UTC: {horas}")
    difieren = [c for c in lectura.cuentan if c.registro != c.instante]
    salida.append(
        "RELOJ DEL REGISTRO: "
        + (
            "da el mismo instante en todas las lineas que cuentan"
            if not difieren
            else f"DIFIERE en {len(difieren)} lineas"
        )
    )
    for c in difieren:
        otro = _hora(c.registro) if c.registro is not None else f"no lo da ({c.registro_motivo})"
        salida.append(f"  {c.donde}: {c.apertura} -> {_hora(c.instante)} UTC; el registro, {otro}")
    dias = sorted({a.dia for a in aperturas})
    inicios = sum(a.inicio_de_dia for a in aperturas)
    no_inicio = sum(not a.inicio_de_vela for a in aperturas)
    salida += [
        f"QUE NO SON INICIO DE VELA: {no_inicio}",
        f"DIAS DE MERCADO distintos: {len(dias)} (minimo {criterio.dias_minimo})",
        f"INICIOS DE DIA: {inicios} (minimo {criterio.inicios_de_dia_minimo})",
    ]
    v = veredicto(aperturas, criterio)
    salida.append(
        f"VEREDICTO: {v}"
        + (" (no es un veredicto: faltan aperturas)" if v == "INSUFICIENTE" else "")
    )
    salida.append(f"LO QUE SIGUE (no lo decide el yaml): {criterio.lo_que_sigue}")
    return salida


# ------------------------------------------------------------------------ la pasada previa


def simbolo_del_criterio(raiz: Path) -> str:
    """Del yaml del criterio, solo el simbolo: la pasada previa no usa nada mas (D2)."""
    _src(raiz)
    from botsito.comun.yaml_estricto import leer_yaml

    return str(leer_yaml(raiz / CRITERIO)["simbolo"])


def _buenos(ficheros: Sequence[Fichero]) -> list[bool]:
    """Por fichero, si valida y ademas abre una cadena nueva o sigue al anterior, que tambien valida
    (ese enlace ya lo comprobo `validar_ficheros`). El primero solo es bueno si abre una cadena."""
    from botsito.mql5bridge.journal import GENESIS

    salida: list[bool] = []
    anterior = False
    for f in ficheros:
        abre = f.valida and f.lineas[0].objeto["prev"] == GENESIS
        salida.append(f.valida and (abre or anterior))
        anterior = f.valida
    return salida


def copia(ficheros: Sequence[tuple[str, bytes]], validados: Sequence[Fichero]) -> str:
    """El texto de la copia (D2, con la decision 1 de la sesion de `trabajo/copia-del-journal`):
    VALE si todos los ficheros son buenos; VALE SALVO EL ULTIMO FICHERO si lo son todos menos el
    ultimo y este no vale porque su ultima linea esta cortada (no acaba en LF: el del dia en curso,
    que el EA tiene abierto) y lo que trae entero es bueno; si no, NO VALE."""
    if all(_buenos(validados)):
        return COPIA_VALE
    contenidos = dict(ficheros)
    *antes, (nombre, contenido) = [(f.nombre, contenidos[f.nombre]) for f in validados]
    if not contenido.endswith(b"\n"):
        entero = contenido[: contenido.rfind(b"\n") + 1]
        resto = [*antes, (nombre, entero)] if entero else antes
        if all(_buenos(validar_ficheros(resto))):
            return COPIA_VALE_SALVO
    return COPIA_NO_VALE


def _si(cierto: bool) -> str:
    return "si" if cierto else "no"


def informe_de_la_copia(
    ficheros: Sequence[tuple[str, bytes]], simbolo: str, capa_hash: str
) -> list[str]:
    """Las lineas de la pasada previa (D2): por fichero, en el orden en que se leen, si valida (y si
    no, el motivo del validador) y su enlace con el anterior; si valida, sus lineas y cuantas de
    cada evento, y de cada `arranque` su `cadena_anterior`, si su `simbolo` es el del criterio, si
    su `capa_hash` es el de `--commit`, su `version_ea` y su `build`. Ninguna apertura, ninguna hora
    y ningun veredicto: la ultima linea es el texto de la copia."""
    validados = validar_ficheros(ficheros)
    salida: list[str] = []
    for f in validados:
        nombre = Path(f.nombre).name
        if not f.valida:
            salida.append(f"{nombre}: NO VALIDA: {f.motivo}")
            continue
        salida.append(f"{nombre}: valida ({f.enlace})")
        eventos = Counter(str(x.objeto["ev"]) for x in f.lineas)
        recuento = ", ".join(f"{ev} {n}" for ev, n in sorted(eventos.items()))
        salida.append(f"  lineas {len(f.lineas)}: {recuento}")
        for x in f.lineas:
            if x.objeto["ev"] != "arranque":
                continue
            datos = x.objeto["datos"]
            salida.append(
                f"  arranque: cadena_anterior {datos['cadena_anterior']}; "
                f"simbolo el del criterio: {_si(datos['simbolo'] == simbolo)}; "
                f"capa_hash el de --commit: {_si(x.objeto['capa_hash'] == capa_hash)}; "
                f"version_ea {datos['version_ea']}; build {datos['build']}"
            )
    salida.append(copia(ficheros, validados))
    return salida


# ---------------------------------------------------------------------------------- la orden


def journals_de(rutas: Sequence[Path]) -> list[tuple[str, bytes]]:
    """Los ficheros que se dan y, de cada carpeta que se da, sus `journal_*.jsonl` (sin bajar a sus
    subcarpetas). Solo nombres exactos `journal_AAAAMMDD.jsonl`, cada uno una vez: un fichero que
    no existe, otro nombre o el mismo nombre dos veces (en dos carpetas, o un fichero dado dos
    veces) es un `RejillaError` que los nombra, y no se adivina cual es el bueno (D1)."""
    faltan = [str(r) for r in rutas if not r.exists()]
    if faltan:
        raise RejillaError(f"no existe: {', '.join(faltan)}")
    ficheros: list[Path] = []
    for r in rutas:
        ficheros += sorted(r.glob("journal_*.jsonl")) if r.is_dir() else [r]
    raros = [str(p) for p in ficheros if not NOMBRE_JOURNAL.fullmatch(p.name)]
    if raros:
        raise RejillaError(f"nombres que no son journal_AAAAMMDD.jsonl: {', '.join(raros)}")
    rutas_por_nombre: dict[str, list[str]] = defaultdict(list)
    for p in ficheros:
        rutas_por_nombre[p.name].append(str(p))
    repetidos = [
        f"{n} ({', '.join(rs)})" for n, rs in sorted(rutas_por_nombre.items()) if len(rs) > 1
    ]
    if repetidos:
        raise RejillaError(f"el mismo nombre mas de una vez: {'; '.join(repetidos)}")
    return [(str(p), p.read_bytes()) for p in ficheros]


def main(argv: Sequence[str] | None = None, raiz: Path = RAIZ) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("journals", type=Path, nargs="+", help="ficheros o carpetas de journals")
    ap.add_argument("--commit", required=True, help="el commit del EA instalado en la demo (D7)")
    ap.add_argument("--salida", type=Path, help="obligatoria, salvo con --solo-validar")
    ap.add_argument(
        "--solo-validar",
        action="store_true",
        help="la pasada previa: si la copia vale, sin aperturas ni veredicto; no escribe --salida",
    )
    a = ap.parse_args(argv)
    if a.salida is None and not a.solo_validar:
        ap.error("--salida es obligatoria sin --solo-validar")
    _src(raiz)
    if a.solo_validar:
        try:
            simbolo = simbolo_del_criterio(raiz)
            capa_hash = capa_hash_del_commit(raiz, a.commit)
            journals = journals_de(a.journals)
            if not journals:
                raise RejillaError("no hay ningun journal que leer")
        except RejillaError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        lineas = informe_de_la_copia(journals, simbolo, capa_hash)
        print("\n".join(lineas))
        return 1 if lineas[-1] == COPIA_NO_VALE else 0
    from botsito.config.registro import cargar_registro

    try:
        criterio = cargar_criterio(raiz)
        registro = cargar_registro(raiz / REGISTRO)
        rejilla = rejilla_del_registro(registro)
        reloj = reloj_del_registro(raiz, registro)
        capa = capa_hash_del_commit(raiz, a.commit)
        ficheros = journals_de(a.journals)
        if not ficheros:
            raise RejillaError("no hay ningun journal que leer")
        lectura = leer_aperturas(validar_ficheros(ficheros), capa, criterio, reloj)
    except RejillaError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    salida = informe(lectura, rejilla, criterio, reloj, capa, a.commit)
    a.salida.write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(salida))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
