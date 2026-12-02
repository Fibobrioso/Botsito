"""El pivote de M15 mas reciente ya formado (ADR-0045), con el momento de «formado» como SELECTOR
y no como decision: A-35 sigue ABIERTA y la responde el trader.

Lo que si esta documentado, y de donde sale cada cosa:

- **El extremo lo marca la vela CONTRARIA al flujo de M15**, no un recuento de velas a cada lado,
  que el trader rehusa (`ev-v3-011540-5425b533`, v3 #975-#976; `ev-v4-005749-1e9325cb`, v4 #942;
  `docs/validation/A35-PIVOTE-FORMADO-CLASIFICACION.md`, dudas 1). En un flujo alcista una vela
  roja marca un ALTO; en un flujo bajista una vela verde marca un BAJO.
- **Cuando esta formado** es lo que A-35 pregunta, y el corpus documenta DOS lecturas, que son las
  dos opciones del selector `liquidez_m15_pivote_formado`:
  - `inicio_vela_contraria`: «apenas se inicia una vela contraria en un flujo de ordenes, yo ya lo
    tomo como un punto en el cual yo ya voy marcando» (v4 #942, `ev-v4-005749-1e9325cb`, P9 de la
    clasificacion). El pivote esta disponible desde el primer cierre de M1 en que la M15 en curso
    va contraria al flujo.
  - `cierre_vela_contraria`: «Uno ya formado», «Por encima de este ya formado» frente a «el punto
    mas alto de las ultimas velas aunque sigan en curso» (v4 #846, #849, `ev-v4-005053-885e2773`,
    P8), leido como que la vela que deja atras el extremo tiene que estar cerrada. El pivote esta
    disponible desde el cierre de esa vela.
  Ninguna otra lectura esta documentada (dudas 1 y 2 de la clasificacion): no se anade ninguna.
- **El mas reciente** de los formados es el que cuenta (ADR-0045, `ev-v1-001334-96e8ca40`).

- **La mecha que pasa el nivel y vuelve lo mueve a esa mecha** (sesion 5, S-3, segunda mitad de
  A-35: «se actualiza el de la mecha», `ev-v15-000553-9d95178a`; ADR-0084). El selector
  `liquidez_m15_mecha_que_vuelve` dice de que mechas: `no_mueve` (lo de antes de ADR-0084),
  `solo_la_contraria` (la mecha de la propia vela contraria que forma el pivote, el caso del
  ejemplo del trader) o `cualquier_mecha` (ademas, la de cualquier M1 posterior que lo pase con la
  mecha sin cruzarlo con el criterio de la toma, `nivel_con_mecha_que_vuelve`; LECTURA DEL
  CONSULTOR, ADR-0084). El nivel se CONGELA en cuanto una M1 lo cruza con el criterio (la toma,
  ADR-0062): asi casa con «lo tiene que pasar con cuerpo, no con mecha» de la sesion 4
  (`ev-v10-012456-9dc1d221`, que dice cuando queda TOMADO) y la identidad del pivote que guarda
  el productor de la zona no cambia tras la toma. En espejo en un BAJO: lo decidio el consultor
  (ADR-0084) y despues lo dijo el trader («es todo igual pero al revés», sesion 6,
  `ev-v17-001847-4e7b7c0b`).
  Solo M15: los llamadores de M1 (`domain/estructura_m1.py`) no piden ninguna mecha.

Lo que NO esta documentado y aqui se deja FIJO Y VISIBLE, sin decidirlo por el trader (candidatos a
ambiguedad en `docs/validation/PREPARACION-A35-A44.md`): el nivel es el extremo de la racha de
velas del mismo color inmediatamente anterior a la contraria (con `no_mueve`, la mecha de la propia
vela contraria no lo mueve; desde ADR-0084 la mueve segun el selector); una vela sin cuerpo
(cierre igual a la apertura) no es de ningun color, no es contraria y corta la racha (con
`corta_la_racha`, el valor por defecto; el motor de M15 pide desde la sesion 6 `no_corta_y_cuenta`,
y el de M1 `no_cuenta`: ADR-0085); y con la
lectura `inicio_vela_contraria` el pivote es el ESTADO en cada instante: si la vela en curso
vuelve a su color, el pivote desaparece (P9 dice «voy marcando»).

Puro: velas dentro, pivote fuera. Sin reloj, sin IO, sin registro (ADR-0002: los selectores los
lee quien construye los datos del dia, no este modulo).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, replace

from botsito.domain.velas import MinutoUtc, Vela

INICIO_VELA_CONTRARIA = "inicio_vela_contraria"
CIERRE_VELA_CONTRARIA = "cierre_vela_contraria"
LECTURAS = (INICIO_VELA_CONTRARIA, CIERRE_VELA_CONTRARIA)
ALTO = "alto"
BAJO = "bajo"
LADOS = (ALTO, BAJO)
# Las opciones de `liquidez_m15_mecha_que_vuelve` (A-35, ADR-0084): que mecha que pasa el nivel y
# vuelve lo mueve. `no_mueve` es lo que hacia el modulo hasta ADR-0084 y lo que piden los
# llamadores de M1.
NO_MUEVE = "no_mueve"
SOLO_LA_CONTRARIA = "solo_la_contraria"
CUALQUIER_MECHA = "cualquier_mecha"
MECHAS_QUE_VUELVEN = (NO_MUEVE, SOLO_LA_CONTRARIA, CUALQUIER_MECHA)
# Que hace una vela sin cuerpo con la racha (ADR-0085): `corta_la_racha` (lo de siempre, y el valor
# por defecto); en M1, `no_cuenta` (no corta la racha, no es contraria, no forma pivote y no entra
# en el extremo: sesion 5, S-8 y S-19), que piden los llamadores de domain/estructura_m1.py; y desde
# la sesion 6 (S-4; ADR-0085, recuadro del 2026-11-05 en §2), en M15, `no_corta_y_cuenta`: no corta
# la racha, no es contraria y SI entra en ella, asi que su extremo -su mecha- cuenta en el nivel
SIN_CUERPO_CORTA = "corta_la_racha"
SIN_CUERPO_NO_CUENTA = "no_cuenta"
SIN_CUERPO_NO_CORTA_Y_CUENTA = "no_corta_y_cuenta"
SIN_CUERPO = (SIN_CUERPO_CORTA, SIN_CUERPO_NO_CUENTA, SIN_CUERPO_NO_CORTA_Y_CUENTA)


class PivoteError(ValueError):
    """Argumentos que el modelo no admite: nunca se adivina."""


@dataclass(frozen=True)
class Pivote:
    """Un pivote de M15 formado: su lado, su nivel en puntos, la vela contraria que lo marco y el
    primer instante (cierre de M1, minuto UTC) en que la lectura lo da por formado."""

    lado: str
    nivel: int
    contraria_inicio: MinutoUtc  # inicio de la vela contraria que lo marca
    contraria_fin: MinutoUtc  # su fin (aunque este en curso): desde ahi cuentan los toques
    formado_en: MinutoUtc


def color(v: Vela) -> int:
    """+1 verde (cierra por encima de su apertura), -1 roja, 0 sin cuerpo."""
    if v.cierre > v.abierta:
        return 1
    if v.cierre < v.abierta:
        return -1
    return 0


def _racha_anterior(
    velas: Sequence[Vela], hasta: int, signo: int, sin_cuerpo: str = SIN_CUERPO_CORTA
) -> list[Vela]:
    """Las velas consecutivas de color `signo` que terminan justo antes del indice `hasta`. Con
    `sin_cuerpo = no_cuenta` (ADR-0085, M1) una vela de cuerpo cero en medio ni corta la racha ni
    entra en ella (su extremo no cuenta). Con `no_corta_y_cuenta` (M15, sesion 6, S-4) la vela de
    cuerpo cero ni corta la racha ni es contraria y SI entra en ella, una o varias seguidas, entre
    la racha y la contraria o en medio de la racha; las que quedan por DELANTE de la primera vela
    con color no entran: la racha empieza en una vela con color. Es LECTURA DEL CONSULTOR
    (encargo de trabajo/activar-sesion-06-motor, fase 2): el trader dijo que el alto puede ser la
    mecha de la vela sin cuerpo, tambien con dos o tres seguidas, y en un bajo desde la mecha mas
    baja (ev-v17-002155-f2c95111, ev-v17-002250-d6ca3ef8, ev-v17-002217-af442f84); que por eso no
    corte la racha es la conclusion de la extraccion, no una frase suya."""
    racha: list[Vela] = []
    pendientes: list[Vela] = []  # las de cuerpo cero vistas desde la ultima vela con color
    i = hasta - 1
    while i >= 0:
        c = color(velas[i])
        if c == signo:
            racha.extend(pendientes)
            pendientes = []
            racha.append(velas[i])
        elif c == 0 and sin_cuerpo == SIN_CUERPO_NO_CORTA_Y_CUENTA:
            pendientes.append(velas[i])
        elif not (c == 0 and sin_cuerpo == SIN_CUERPO_NO_CUENTA):
            break
        i -= 1
    racha.reverse()
    return racha


def _pivote_de(contraria: Vela, racha: Sequence[Vela], formado_en: MinutoUtc, mecha: str) -> Pivote:
    # con `solo_la_contraria` o `cualquier_mecha`, la mecha de la propia contraria mueve el nivel
    # si pasa el extremo de la racha (caso (i) de ADR-0084); con `no_mueve`, el extremo de la racha
    con_mecha = mecha != NO_MUEVE
    if color(contraria) < 0:
        nivel = int(max(int(v.maxima) for v in racha))
        if con_mecha:
            nivel = max(nivel, int(contraria.maxima))
        return Pivote(ALTO, nivel, contraria.inicio, contraria.fin, formado_en)
    nivel = int(min(int(v.minima) for v in racha))
    if con_mecha:
        nivel = min(nivel, int(contraria.minima))
    return Pivote(BAJO, nivel, contraria.inicio, contraria.fin, formado_en)


def _comprobar(
    cerradas: Sequence[Vela],
    n: int,
    en_curso: Vela | None,
    lectura: str,
    instante: int,
    mecha: str = NO_MUEVE,
    sin_cuerpo: str = SIN_CUERPO_CORTA,
) -> None:
    if lectura not in LECTURAS:
        raise PivoteError(f"lectura {lectura!r} no esta en {LECTURAS}")
    if mecha not in MECHAS_QUE_VUELVEN:
        raise PivoteError(f"mecha que vuelve {mecha!r} no esta en {MECHAS_QUE_VUELVEN}")
    if sin_cuerpo not in SIN_CUERPO:
        raise PivoteError(f"vela sin cuerpo {sin_cuerpo!r} no esta en {SIN_CUERPO}")
    if n < 0 or n > len(cerradas):
        raise PivoteError(f"n={n} fuera de las {len(cerradas)} velas cerradas")
    if n and int(cerradas[n - 1].fin) > instante:
        raise PivoteError("una M15 'cerrada' termina despues del instante: mira al futuro")
    if en_curso is not None and n and en_curso.inicio < cerradas[n - 1].fin:
        raise PivoteError("la M15 en curso empieza antes de que cierre la ultima cerrada")


def _formado_en(c: Vela, lectura: str) -> MinutoUtc:
    # con la lectura `inicio` una vela ya cerrada tambien esta formada: el instante en que empezo a
    # contar es su primer cierre de M1, y ya paso
    return c.fin if lectura == CIERRE_VELA_CONTRARIA else MinutoUtc(int(c.inicio) + 1)


def _pivote_en(
    cerradas: Sequence[Vela],
    i: int,
    lectura: str,
    mecha: str = NO_MUEVE,
    sin_cuerpo: str = SIN_CUERPO_CORTA,
) -> Pivote | None:
    """El pivote que marca la vela cerrada `i` si es contraria a una racha anterior. Una vela sin
    cuerpo nunca es contraria."""
    c = cerradas[i]
    signo = color(c)
    if signo == 0:
        return None
    racha = _racha_anterior(cerradas, i, -signo, sin_cuerpo)
    if not racha:
        return None
    return _pivote_de(c, racha, _formado_en(c, lectura), mecha)


def _pivote_en_curso(
    cerradas: Sequence[Vela],
    n: int,
    en_curso: Vela | None,
    mecha: str = NO_MUEVE,
    sin_cuerpo: str = SIN_CUERPO_CORTA,
) -> Pivote | None:
    """Con la lectura `inicio`: el pivote que la M15 en curso marca ahora mismo, si va contraria."""
    if en_curso is None or n == 0:
        return None
    signo = color(en_curso)
    if signo == 0:
        return None
    racha = _racha_anterior(cerradas, n, -signo, sin_cuerpo)
    if not racha:
        return None
    return _pivote_de(en_curso, racha, MinutoUtc(int(en_curso.inicio) + 1), mecha)


def pivotes_formados(
    cerradas: Sequence[Vela],
    en_curso: Vela | None,
    lectura: str,
    instante: int,
    n: int | None = None,
    mecha_que_vuelve: str = NO_MUEVE,
    sin_cuerpo: str = SIN_CUERPO_CORTA,
) -> list[Pivote]:
    """Todos los pivotes formados a la vista en `instante` (un cierre de M1), del mas antiguo al
    mas reciente. `cerradas` son las M15 en orden y sin solapar; cuentan las `n` primeras (todas
    si `n` es None), que tienen que tener fin <= instante; `en_curso` es la M15 que contiene
    `instante` construida SOLO con las M1 cerradas hasta el (None si no hay ninguna).
    `mecha_que_vuelve` es el selector de ADR-0084: con `no_mueve` (lo de siempre, y lo que piden
    los llamadores de M1) la mecha de la contraria no mueve el nivel. `sin_cuerpo` es lo de
    ADR-0085: con `corta_la_racha` (lo de siempre, y el valor por defecto) la vela sin cuerpo corta
    la racha; con `no_cuenta` (M1) ni la corta ni entra en el extremo; con `no_corta_y_cuenta` (M15
    desde la sesion 6) no la corta y entra en el extremo."""
    n = len(cerradas) if n is None else n
    _comprobar(cerradas, n, en_curso, lectura, instante, mecha_que_vuelve, sin_cuerpo)
    for a, b in zip(cerradas[:n], cerradas[1:n], strict=False):
        if b.inicio < a.fin:
            raise PivoteError("las M15 cerradas tienen que ir en orden y sin solapar")
    salida: list[Pivote] = []
    for i in range(1, n):
        p = _pivote_en(cerradas, i, lectura, mecha_que_vuelve, sin_cuerpo)
        if p is not None:
            salida.append(p)
    if lectura == INICIO_VELA_CONTRARIA:
        p = _pivote_en_curso(cerradas, n, en_curso, mecha_que_vuelve, sin_cuerpo)
        if p is not None:
            salida.append(p)
    return salida


def pivote_mas_reciente(
    cerradas: Sequence[Vela],
    en_curso: Vela | None,
    lectura: str,
    instante: int,
    lado: str,
    n: int | None = None,
    mecha_que_vuelve: str = NO_MUEVE,
    sin_cuerpo: str = SIN_CUERPO_CORTA,
) -> Pivote | None:
    """El pivote formado mas reciente del lado pedido (ADR-0045), o None si no hay ninguno.
    Busca hacia atras desde el mas reciente: no recorre toda la serie en cada instante. El nivel
    lleva la mecha de la contraria segun `mecha_que_vuelve`; las mechas de las M1 posteriores
    (`cualquier_mecha`) las aplica quien tiene las M1, con `nivel_con_mecha_que_vuelve`."""
    if lado not in LADOS:
        raise PivoteError(f"lado {lado!r} no esta en {LADOS}")
    n = len(cerradas) if n is None else n
    _comprobar(cerradas, n, en_curso, lectura, instante, mecha_que_vuelve, sin_cuerpo)
    if lectura == INICIO_VELA_CONTRARIA:
        p = _pivote_en_curso(cerradas, n, en_curso, mecha_que_vuelve, sin_cuerpo)
        if p is not None and p.lado == lado:
            return p
    for i in range(n - 1, 0, -1):
        p = _pivote_en(cerradas, i, lectura, mecha_que_vuelve, sin_cuerpo)
        if p is not None and p.lado == lado:
            return p
    return None


def nivel_con_mecha_que_vuelve(pivote: Pivote, m1: Sequence[Vela], criterio: str) -> Pivote:
    """El pivote con el nivel movido por las M1 que lo pasan solo con la mecha y vuelven (caso
    (ii) de ADR-0084, `cualquier_mecha`): `m1` son las M1 cerradas desde que el pivote esta
    formado, en orden. Cada una que lo pasa con la mecha SIN cruzarlo con `criterio` (la toma,
    `liquidez_m15_criterio_toma`) lleva el nivel a su mecha; la primera que lo cruza lo TOMA y
    el nivel se congela ahi: las M1 siguientes ya no lo mueven. Puro; con `no_mueve` o
    `solo_la_contraria` quien llama no usa esta funcion."""
    actual = pivote
    for v in m1:
        if int(v.inicio) < int(actual.formado_en):
            continue  # anterior a la formacion: su mecha ya esta en la contraria (caso (i))
        if cruza(v, actual, criterio):
            break
        if actual.lado == ALTO and int(v.maxima) > actual.nivel:
            actual = replace(actual, nivel=int(v.maxima))
        elif actual.lado == BAJO and int(v.minima) < actual.nivel:
            actual = replace(actual, nivel=int(v.minima))
    return actual


def toca(vela: Vela, pivote: Pivote) -> bool:
    """La vela llega al nivel del pivote (`alcanza_nivel`): con la mecha basta para LLEGAR."""
    if pivote.lado == BAJO:
        return int(vela.minima) <= pivote.nivel
    return int(vela.maxima) >= pivote.nivel


def cruza(vela: Vela, pivote: Pivote, criterio: str) -> bool:
    """La vela pasa al otro lado del nivel con el criterio declarado (RN-004,
    `liquidez_m15_criterio_toma`): `cuerpo`, el cierre queda al otro lado; `mecha`, basta con que
    la mecha lo perfore. Estrictamente al otro lado: tocar el nivel no es cruzarlo."""
    if criterio == "cuerpo":
        precio = int(vela.cierre)
    elif criterio == "mecha":
        precio = int(vela.minima) if pivote.lado == BAJO else int(vela.maxima)
    else:
        raise PivoteError(f"criterio de toma {criterio!r} desconocido")
    return precio < pivote.nivel if pivote.lado == BAJO else precio > pivote.nivel


__all__ = [
    "ALTO",
    "BAJO",
    "CIERRE_VELA_CONTRARIA",
    "CUALQUIER_MECHA",
    "INICIO_VELA_CONTRARIA",
    "LADOS",
    "LECTURAS",
    "MECHAS_QUE_VUELVEN",
    "NO_MUEVE",
    "SIN_CUERPO",
    "SIN_CUERPO_CORTA",
    "SIN_CUERPO_NO_CORTA_Y_CUENTA",
    "SIN_CUERPO_NO_CUENTA",
    "SOLO_LA_CONTRARIA",
    "Pivote",
    "PivoteError",
    "color",
    "cruza",
    "nivel_con_mecha_que_vuelve",
    "pivote_mas_reciente",
    "pivotes_formados",
    "toca",
]
