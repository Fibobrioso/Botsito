"""La puerta del holdout (ADR-0033): el unico sitio por el que se ABRE material reservado.

ADR-0021 §1 define abrir un holdout como leer sus etiquetas -los `LABEL_CASE` de sus dias, o el
detalle por operacion del backtest- o medir una cifra del bot sobre ellos. Y §3 dice quien lo
autoriza y con que: el usuario, con `docs/validation/PREREGISTRO.md` commiteado ANTES y un ADR que
diga que se mide y contra que umbral. Hasta esta rama eso era solo texto: nada en el codigo lo
comprobaba, y la guarda de `tests/conftest.py` era un stub.

LO QUE PASA POR ESTA PUERTA, y lo que no (se comprueba con un grep, `test_import_contracts`):
  - Pasa: cualquier lectura de `knowledge/cases/holdout/{1,2,3}/**` que no sea su `README.md`
    (`leer_fichero`), y el VALOR de un `LABEL_CASE` cuyo caso esta asignado a una particion
    reservada (`kappa_entre_sesiones`, via `casos_ocultos`). Ningun modulo de `src/` fuera de
    este nombra la carpeta del holdout.
  - NO pasa: las velas de mercado. Construir o comprobar un paquete exige leer las de todos los dias
    del universo, reservados incluidos -que dias son reservados depende de cuales entran, y eso de
    sus velas-, y leer velas para recalcular una ventana no es abrir (ADR-0021 §1). Tampoco pasan
    `knowledge validate`, `feedback pending` ni la guardia de ancestro: CARGAN los registros, pero
    no usan el valor de la etiqueta. La frontera es usar el valor, no cargar el fichero.

LA AUTORIZACION es un fichero COMMITEADO por particion,
`docs/validation/AUTORIZACION-<particion>.md`, y no una variable de entorno: una variable se deja
puesta sin querer y no queda en ningun sitio; un fichero commiteado con fecha, autor y ADR es
dificil de crear por accidente y trivial de auditar con `git log`. Y no basta con el: el
`PREREGISTRO.md` tiene que estar commiteado y RELLENO, y ser EXACTAMENTE el que se aprobo.

QUE VERSION SE APROBO lo fija `preregistro_blob`: el sha del BLOB de `PREREGISTRO.md`, no el de un
commit. Sin este campo se podia rellenar, autorizar, abrir y despues cambiar los umbrales: la
autorizacion seguia valiendo y el fichero seguia commiteado y relleno, que es justo lo que un
pre-registro existe para impedir. El blob y no el commit porque lo que se aprueba es un CONTENIDO:
el sha del blob cambia con cualquier byte del fichero y con nada mas -otro commit que no toque el
PREREGISTRO no lo mueve-, sobrevive a un rebase o a un merge, y se compara directamente con
`git rev-parse HEAD:docs/validation/PREREGISTRO.md`. El sha de un commit fija un instante: habria
que ir a buscar el fichero dentro de el, y un rebase lo deja apuntando a nada. Consecuencia
declarada: si los umbrales se cambian y despues se devuelven byte a byte a lo aprobado, la puerta
vuelve a abrir, porque el contenido vuelve a ser el aprobado.

UNA PREGUNTA, UNA PARTICION (rama `trabajo/kappa-una-particion`, decision del consultor del
2026-12-07 sobre ADR-0096 §4 y §5): la linea de cada pregunta del pre-registro escribe la particion
que abre, y `motivos_de_cierre` cierra cualquier otra. Quien llama nombra la particion
(`kit kappa --particion`) y la puerta comprueba que es la de la pregunta, asi que lo hereda todo
llamante. Hasta esa rama una pregunta abria tantas particiones como autorizaciones la citaran, y en
kappa cuantas lo decidia el dato (ADR-0033, enmienda del 2026-09-21, «Lo que NO cierra»).
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

from botsito.comun import historial
from botsito.comun.historial import blob_en_head, contenido_en_head
from botsito.comun.yaml_estricto import YamlError, cargar_yaml, leer_yaml
from botsito.corpus.cuarentena import TODOS_LOS_MESES

PARTICIONES_RESERVADAS = ("holdout-1", "holdout-2", "holdout-3")
# Las del camino de fidelidad (ADR-0036). ADR-0034 separo DOS cegueras: la DEL TRADER, que
# septiembre ya no tiene, y LA NUESTRA, que sigue intacta. Es la nuestra la que esta puerta
# protege, asi que el material etiquetado no ciego pasa por ella igual. Dejar estos nombres fuera
# seria material reservado POR INTENCION y desprotegido POR MECANISMO, que es la forma de defecto
# que llevan cerrando las tres ultimas ramas; a sabiendas seria peor que las anteriores.
PARTICIONES_RESERVADAS_FIDELIDAD = ("fidelidad-1", "fidelidad-2", "fidelidad-3")
RESERVADAS = PARTICIONES_RESERVADAS + PARTICIONES_RESERVADAS_FIDELIDAD
DIRECTORIO_HOLDOUT = "knowledge/cases/holdout"
DIRECTORIO_KIT = "knowledge/cases/kit"
DIRECTORIO_FIDELIDAD = "knowledge/cases/fidelidad"
# El reparto dev-visto (ADR-0042): material ya visto, todo `dev`, sin sorteo. No tiene particiones
# reservadas, pero la puerta lo recorre igual: un camino fuera del glob es un camino que nadie mira.
DIRECTORIO_VISTO = "knowledge/cases/visto"
# Subcarpeta de material reservado -> particion que la guarda. Explicita en vez de construida
# con f-strings: una particion nueva que no este aqui se ve en el diff. `DIRECTORIO_FIDELIDAD`
# NO tiene entrada: hoy sus carpetas solo llevan ASIGNACION -`ventanas.yaml`,
# `particiones.yaml`, `anclas.yaml`, `config.yaml`-, y leer asignacion no es abrir. El
# disparador para que la necesite esta escrito en la enmienda de ADR-0033 y en Technical Debt.
CARPETAS_RESERVADAS = {"1": "holdout-1", "2": "holdout-2", "3": "holdout-3"}
FICHERO_PREREGISTRO = "docs/validation/PREREGISTRO.md"
# Los dias RETIRADOS del holdout (ADR-0041): SOLO ANADIR, y cada entrada por la HUELLA del id del
# caso -su sha256-, nunca por el id ni por la fecha.
FICHERO_RETIRADOS = "knowledge/cases/retirados.yaml"
CLAVES_RETIRADO = frozenset({"motivo", "exposicion", "adr", "retirado_el"})
# El PREREGISTRO nacio vacio el 2026-09-12 con esta marca en su cabecera. Mientras siga, no se abre.
MARCA_SIN_RELLENAR = "SIN RELLENAR"
_CAMPOS_AUTORIZACION = (
    "particion",
    "autorizado_por",
    "fecha",
    "adr",
    "pregunta",
    "preregistro_blob",
)
# Las preguntas del pre-registro, una por linea, con su estado en la misma linea. Una sola
# fuente de verdad: una seccion aparte de `gastadas` se desincroniza y ademas invita a
# borrarla entera.
_PREGUNTA = re.compile(
    r"^-\s*pregunta:\s*(?P<id>[A-Za-z0-9][\w-]*)\s*\|\s*estado:\s*(?P<estado>\S+)",
    re.MULTILINE,
)
# La PARTICION que abre cada pregunta, en su misma linea y JUSTO DESPUES del estado:
#
#     - pregunta: P1 | estado: ABIERTA | particion: holdout-2 | de que va, en una frase
#
# Su valor es el campo ENTERO, hasta el siguiente `|` o el fin de linea y sin los blancos de los
# lados: `holdout-2.5` o `holdout-22` se leen como lo que son, nombres que no estan en RESERVADAS,
# y no como `holdout-2` (decision del consultor del 2026-12-07). Se busca justo donde acaba
# `_PREGUNTA`, asi que un `particion:` en otro sitio de la linea no cuenta y la puerta niega. Los
# blancos son `[ \t]` y no `\s` para no saltar a la linea siguiente.
_CAMPO_PARTICION = re.compile(r"[ \t]*\|[ \t]*particion:(?P<particion>[^|\n]*)")
ABIERTA, GASTADA = "ABIERTA", "GASTADA"
_SHA = re.compile(r"^[0-9a-f]{40}$", re.ASCII)
_FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$", re.ASCII)
_ADR = re.compile(r"^ADR-(\d{4})$", re.ASCII)
_SHA256 = re.compile(r"^[0-9a-f]{64}$", re.ASCII)


class HoldoutCerradoError(PermissionError):
    """Se intento abrir material de holdout sin lo que exige ADR-0021 §3."""


class RetiradosError(ValueError):
    """`retirados.yaml` no tiene la forma declarada: la puerta no sabe que dias estan retirados."""


class RepartoIlegibleError(ValueError):
    """Un `particiones.yaml` que la puerta no puede leer.

    La puerta no puede responder a medias: si no puede leer la asignacion, NO SABE que hay que
    ocultar, y un mapa incompleto es indistinguible de uno completo. Hasta el 2026-09-21 esto
    era un `continue` en silencio, con un comentario que delegaba en `knowledge validate`; el
    comentario era FALSO para toda carpeta que el glob ve y el validador de su camino no
    reconoce -medido: un `BORRADOR_2026-09/` daba exit 0 en todas partes con sus reservados
    invisibles-. Ningun comando que deba sobrevivir a un paquete a medio escribir pasa por
    aqui: ni `kit build`, ni `kit check`, ni `knowledge validate`, ni un clon sin `data/`.
    """


def fichero_autorizacion(particion: str) -> str:
    return f"docs/validation/AUTORIZACION-{particion}.md"


def _texto_como_lo_lee_la_puerta(fichero: Path) -> str:
    """El texto de un fichero del arbol tal como lo lee la puerta: sin BOM y con los saltos de
    linea universales de `read_text` (un `\\r` suelto llega como `\\n`). `gastar_pregunta` lee y
    relee con esto mismo, para decidir con el MISMO lector que `motivos_de_cierre`."""
    return fichero.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def _commiteado_y_sin_cambios(repo: Path, ruta: str) -> str | None:
    """El texto del fichero si esta en HEAD y el arbol no lo ha cambiado; si no, None."""
    try:
        en_head = contenido_en_head(repo, ruta)
    except OSError:
        return None  # sin `git` en el PATH no hay forma de saber que esta commiteado: cerrado
    fichero = repo / ruta
    if en_head is None or not fichero.is_file():
        return None
    actual = _texto_como_lo_lee_la_puerta(fichero)
    return actual if actual == en_head.lstrip("\ufeff").replace("\r\n", "\n") else None


def preguntas_del_preregistro(texto: str) -> dict[str, str]:
    """`id -> estado` de las preguntas declaradas en el pre-registro. La particion que abre cada
    una la da `particiones_del_preregistro`.

    La forma es una linea por pregunta, con su estado y, justo despues, la particion que abre:

        - pregunta: P1 | estado: ABIERTA | particion: holdout-2 | de que va, en una frase

    Se lee en TODO el fichero, y no solo bajo una seccion: cualquier linea con esta forma es una
    pregunta viva, y por eso ADR-0096 §5 prohibe escribir una como ejemplo en el pre-registro.
    Hasta la rama `trabajo/kappa-una-particion` este docstring decia «dentro de `## Preguntas`», y
    el regex nunca lo comprobo.

    Empieza por `- ` a proposito: el parser de la AUTORIZACION parte por el primer `:` de cada
    linea, asi que una linea que empezara por `pregunta:` en columna cero seria una clave si
    alguien reusara ese parser aqui.
    """
    return {m.group("id"): m.group("estado") for m in _PREGUNTA.finditer(texto)}


def particiones_del_preregistro(texto: str) -> dict[str, str | None]:
    """`id -> particion` que escribe la linea de cada pregunta del pre-registro, o None si no la
    escribe justo despues del estado o la deja vacia (`_CAMPO_PARTICION`).

    Las mismas preguntas que `preguntas_del_preregistro`, leidas con el mismo `_PREGUNTA`: la
    particion es un campo de la linea donde acaba el estado (que, por los `\\s*` de `_PREGUNTA`,
    puede no ser la del `- pregunta:`), no una seccion aparte que se pueda desincronizar.
    """
    salida: dict[str, str | None] = {}
    for m in _PREGUNTA.finditer(texto):
        campo = _CAMPO_PARTICION.match(texto, m.end())
        valor = campo.group("particion").strip() if campo is not None else ""
        salida[m.group("id")] = valor or None
    return salida


def motivos_de_cierre(repo: Path, particion: str) -> list[str]:
    """Por que `particion` NO se puede abrir hoy. Lista vacia: se puede."""
    if particion not in RESERVADAS:
        return [f"{particion!r} no es una particion reservada {RESERVADAS}"]
    motivos: list[str] = []
    preregistro = _commiteado_y_sin_cambios(repo, FICHERO_PREREGISTRO)
    if preregistro is None:
        motivos.append(f"{FICHERO_PREREGISTRO} no esta commiteado tal como esta en el arbol")
    elif MARCA_SIN_RELLENAR in preregistro:
        # Por subcadena en TODO el fichero, a proposito: falla del lado seguro. Quien lo rellene
        # tiene que quitar la marca tambien de cualquier comentario.
        motivos.append(
            f"{FICHERO_PREREGISTRO} sigue vacio (lleva la marca {MARCA_SIN_RELLENAR!r} en alguna "
            f"parte; al rellenarlo se quita de todo el fichero)"
        )
    ruta = fichero_autorizacion(particion)
    autorizacion = _commiteado_y_sin_cambios(repo, ruta)
    if autorizacion is None:
        motivos.append(f"no hay autorizacion del usuario commiteada en {ruta}")
        return motivos
    campos: dict[str, str] = {}
    repetidas: set[str] = set()
    for linea in autorizacion.splitlines():
        clave, sep, valor = linea.partition(":")
        if sep and clave.strip() in _CAMPOS_AUTORIZACION:
            if clave.strip() in campos:
                repetidas.add(clave.strip())
            campos[clave.strip()] = valor.strip()
    if repetidas:
        # Con una clave repetida, cual vale lo decidiria el orden de las lineas: una autorizacion
        # para holdout-2 con una segunda linea `particion: holdout-1` abria holdout-1 (auditoria de
        # cierre de la rama de la guarda). Se rechaza entera.
        motivos.append(
            f"{ruta}: claves repetidas {sorted(repetidas)}; una autorizacion no es ambigua"
        )
        return motivos
    faltan = [c for c in _CAMPOS_AUTORIZACION if not campos.get(c)]
    if faltan:
        motivos.append(f"{ruta}: faltan {faltan}")
        return motivos
    if campos["particion"] != particion:
        motivos.append(f"{ruta}: autoriza {campos['particion']!r}, no {particion!r}")
    if not _FECHA.match(campos["fecha"]):
        motivos.append(f"{ruta}: fecha {campos['fecha']!r} no es AAAA-MM-DD")
    adr = _ADR.match(campos["adr"])
    if adr is None or not list((repo / "docs" / "adr").glob(f"{adr.group(1)}-*.md")):
        motivos.append(f"{ruta}: adr {campos['adr']!r} no es un ADR que exista")
    aprobado = campos["preregistro_blob"]
    if not _SHA.match(aprobado):
        motivos.append(
            f"{ruta}: preregistro_blob {aprobado!r} no es un sha de blob (40 hex; lo da "
            f"`git rev-parse HEAD:{FICHERO_PREREGISTRO}`)"
        )
    else:
        try:
            vigente = blob_en_head(repo, FICHERO_PREREGISTRO)
        except OSError:
            vigente = None
        if vigente != aprobado:
            motivos.append(
                f"{ruta}: aprueba el {FICHERO_PREREGISTRO} con blob {aprobado[:12]}…, y el "
                f"commiteado es {vigente[:12] + '…' if vigente else 'ninguno'}: el pre-registro "
                f"cambio despues de autorizar, y hace falta una autorizacion nueva"
            )
    # La PREGUNTA que esta autorizacion abre (ADR-0033, enmienda del 2026-09-21). Sin esto, una
    # autorizacion es de un solo uso POR VERSION DEL PRE-REGISTRO y no por pregunta: si el
    # pre-registro lleva tres preguntas en el blob B1, una autorizacion anclada a B1 abre para las
    # tres y para una cuarta que nadie escribio. Se comprueba contra el `preregistro` que ya
    # tenemos en la mano: ni una llamada mas a git.
    if preregistro is not None:
        estado = preguntas_del_preregistro(preregistro).get(campos["pregunta"])
        if estado is None:
            motivos.append(
                f"{ruta}: cita la pregunta {campos['pregunta']!r} y el {FICHERO_PREREGISTRO} "
                f"commiteado no la tiene"
            )
        elif estado != ABIERTA:
            motivos.append(
                f"{ruta}: la pregunta {campos['pregunta']!r} ya se gasto (estado {estado}): una "
                f"autorizacion abre UNA pregunta, y esa ya esta contestada"
            )
        # UN ID REPETIDO CIERRA (rama `trabajo/puerta-antes-de-f26`, D3): de un id repetido el
        # estado y la particion los decide la ULTIMA linea (`preguntas_del_preregistro` es un
        # dict), y `gastar_pregunta` no puede dejarla gastada sin dejar otra viva. Se cuenta con
        # el mismo `_PREGUNTA.finditer` sobre el fichero entero, asi que cuentan tambien las formas
        # partidas. Solo el id que cita esta autorizacion: un duplicado de otra pregunta no cierra
        # esta particion, y queda dicho (PUERTA-ANTES-DE-F26.md, «Lo que no se pudo medir o
        # decidir»).
        veces = sum(
            1 for m in _PREGUNTA.finditer(preregistro) if m.group("id") == campos["pregunta"]
        )
        if veces > 1:
            motivos.append(
                f"{FICHERO_PREREGISTRO}: la pregunta {campos['pregunta']!r} esta declarada {veces} "
                f"veces; una pregunta se declara en UNA linea, y con su id repetido su estado y su "
                f"particion los decidiria la ultima"
            )
        # UNA PREGUNTA, UNA PARTICION (ver el docstring del modulo): la particion la escribe la
        # LINEA de la pregunta, y la puerta solo abre esa. Niega por defecto: sin el campo, con un
        # nombre que no es de RESERVADAS o con otra particion, cerrada.
        if estado is not None:
            escrita = particiones_del_preregistro(preregistro).get(campos["pregunta"])
            if escrita is None:
                motivos.append(
                    f"{FICHERO_PREREGISTRO}: la pregunta {campos['pregunta']!r} no escribe que "
                    f"particion abre (`| particion: <nombre>` justo despues de su estado): una "
                    f"pregunta abre UNA particion, la que escribe su linea"
                )
            elif escrita not in RESERVADAS:
                motivos.append(
                    f"{FICHERO_PREREGISTRO}: la pregunta {campos['pregunta']!r} escribe la "
                    f"particion {escrita!r}, que no es una particion reservada {RESERVADAS}"
                )
            elif escrita != particion:
                motivos.append(
                    f"{FICHERO_PREREGISTRO}: la pregunta {campos['pregunta']!r} abre "
                    f"{escrita!r}, no {particion!r}: una pregunta abre UNA particion, la que "
                    f"escribe su linea"
                )
    return motivos


def abrir(repo: Path, particion: str, pregunta: str) -> None:
    """Deja pasar o se niega. Todo acceso a material reservado llama aqui antes.

    `pregunta` es el ID de la pregunta pre-registrada que se esta abriendo, y es LOAD-BEARING: la
    autorizacion cita una, y si no coinciden la puerta se niega nombrando las dos. Hasta el
    2026-09-21 este parametro se llamaba `para_que`, era una frase y solo aparecia en el mensaje
    de error: cuando la puerta ABRIA -que es cuando importa- esa cadena no dejaba rastro en
    ningun sitio, porque `abrir` es pura y no escribe. Con el id, el acto de abrir DECLARA para
    que se abre, y esa declaracion se compara. Y la linea de esa pregunta en el pre-registro tiene
    que escribir esta misma `particion` (`motivos_de_cierre`): una pregunta abre UNA.

    Sigue siendo PURA: comprueba y vuelve. Quien gasta la pregunta es el COMANDO, y la gasta
    ANTES de leer (ADR-0033, enmienda del 2026-09-21).
    """
    motivos = motivos_de_cierre(repo, particion)
    if not motivos:
        ruta = fichero_autorizacion(particion)
        texto = _commiteado_y_sin_cambios(repo, ruta) or ""
        citada = next(
            (
                linea.partition(":")[2].strip()
                for linea in texto.splitlines()
                if linea.partition(":")[0].strip() == "pregunta"
            ),
            None,
        )
        if citada != pregunta:
            motivos = [f"{ruta}: autoriza la pregunta {citada!r} y se esta abriendo {pregunta!r}"]
    if motivos:
        raise HoldoutCerradoError(
            f"no se abre {particion} ({pregunta}): ADR-0021 §3 exige autorizacion del usuario y "
            f"PREREGISTRO.md commiteado y relleno ANTES de abrir. " + "; ".join(motivos)
        )


def gastar_pregunta(repo: Path, pregunta: str) -> Path:
    """Marca una pregunta como GASTADA en el pre-registro. LO LLAMA EL COMANDO, nunca `abrir`.

    Se gasta ANTES de leer, no despues, y los dos modos de fallo no son simetricos: "gastada y no
    leida" cuesta volver a pre-registrar; "leida y no gastada" es exactamente el defecto que esta
    enmienda cierra.

    Escribe y no commitea, como `kit anclar`. Y en cuanto escribe, la puerta YA esta cerrada
    aunque nadie haya commiteado: `_commiteado_y_sin_cambios` exige que el arbol coincida con HEAD.

    Solo cambia `estado: ABIERTA` por `estado: GASTADA`: la particion que la linea escribe y el
    resto de la linea se conservan (`test_gastar_conserva_la_particion_de_la_linea`).

    DECIDE EL LECTOR DE LA PUERTA (rama `trabajo/puerta-antes-de-f26`, D2). El texto nuevo se lee
    con el mismo `preguntas_del_preregistro` que usa `motivos_de_cierre`, y si la pregunta no queda
    GASTADA se lanza `HoldoutCerradoError` SIN escribir: el fichero queda byte a byte igual. Hasta
    esa rama, con el estado mal espaciado (sin blanco, dos, un tabulador, un espacio duro u otro
    blanco Unicode), la linea partida (tambien por un separador de linea invisible o un retorno
    suelto), el id repetido o el literal `estado: ABIERTA` mas adelante en la linea, la puerta la
    leia ABIERTA y esta funcion no la gastaba -dejaba el fichero igual, lo cambiaba sin gastarla o
    la gastaba a medias-: «leida y no gastada» (PUERTA-ANTES-DE-F26.md, 0.0.2). Las lineas mal
    escritas no se arreglan: se niega, y se corrigen a mano (lo que cambia el blob y pide una
    autorizacion nueva). Despues de escribir se relee el fichero con el mismo lector y se lanza
    igual si no se lee GASTADA; entonces NO se deshace nada, porque restaurar el fichero reabriria
    la pregunta. Un fallo de E/S al escribir sale como el mismo error.
    """
    ruta = repo / FICHERO_PREREGISTRO
    try:
        texto = _texto_como_lo_lee_la_puerta(ruta)
    except OSError as exc:
        raise HoldoutCerradoError(f"{FICHERO_PREREGISTRO}: {exc}") from exc
    estados = preguntas_del_preregistro(texto)
    if pregunta not in estados:
        raise HoldoutCerradoError(
            f"{FICHERO_PREREGISTRO} no declara la pregunta {pregunta!r}: "
            f"{sorted(estados) or 'ninguna'}"
        )
    if estados[pregunta] != ABIERTA:
        raise HoldoutCerradoError(
            f"la pregunta {pregunta!r} ya estaba {estados[pregunta]}: no se gasta dos veces"
        )
    lineas = texto.splitlines(keepends=True)
    for i, linea in enumerate(lineas):
        m = _PREGUNTA.match(linea)
        if m is not None and m.group("id") == pregunta:
            lineas[i] = linea.replace(f"estado: {ABIERTA}", f"estado: {GASTADA}", 1)
            break
    nuevo = "".join(lineas)
    if preguntas_del_preregistro(nuevo).get(pregunta) != GASTADA:
        raise HoldoutCerradoError(
            f"{FICHERO_PREREGISTRO}: la pregunta {pregunta!r} no queda GASTADA al cambiar su "
            f"`estado: {ABIERTA}`, leida con el mismo lector que la puerta (estado mal espaciado, "
            f"linea partida, id repetido o el literal en otro sitio de la linea): no se ha escrito "
            f"nada y no se lee nada. Se corrige su linea a mano, y eso cambia el blob y pide una "
            f"autorizacion nueva"
        )
    try:
        ruta.write_text(nuevo, encoding="utf-8", newline="\n")
        releido = _texto_como_lo_lee_la_puerta(ruta)
    except OSError as exc:
        raise HoldoutCerradoError(
            f"{FICHERO_PREREGISTRO}: fallo de E/S al escribir la pregunta {pregunta!r} como "
            f"GASTADA ({exc}); el fichero puede haber quedado escrito, entero o a medias: no se "
            f"restaura (restaurarlo reabriria la pregunta) y no se ha leido nada"
        ) from exc
    if preguntas_del_preregistro(releido).get(pregunta) != GASTADA:
        raise HoldoutCerradoError(
            f"{FICHERO_PREREGISTRO} quedo escrito, y al releerlo la pregunta {pregunta!r} no se "
            f"lee GASTADA: no se restaura (restaurarlo reabriria la pregunta) y no se ha leido nada"
        )
    return ruta


def leer_fichero(repo: Path, ruta: str, pregunta: str = "") -> str:
    """El unico lector de `knowledge/cases/holdout/`. El README de cada particion es libre.

    DECIDE SOBRE LA RUTA RESUELTA, no sobre el texto que le pasan. Hasta el 2026-09-21 comparaba
    `Path(ruta).parts` sin resolver, y eso dejaba pasar esto -medido-:

        knowledge/cases/holdout/../holdout/2/caso-secreto.yaml  ->  LEE, sin llamar a `abrir`

    porque el `..` hacia que `resto[0]` no fuera `1|2|3`, mientras que `read_text` si resolvia el
    `..` y leia el fichero reservado. Tres puntos y una barra saltaban la puerta. No se arregla
    buscando `".."` por subcadena -eso es jugar al gato y al raton con la sintaxis-: se resuelve
    la ruta y se decide sobre lo resuelto.

    Y NIEGA POR DEFECTO dentro del directorio guardado. Lo que no es de una particion conocida
    (`CARPETAS_RESERVADAS`) -una carpeta desconocida, una `4/` que aparezca manana, un fichero
    suelto en la raiz, el `README.md` de la raiz o la carpeta misma- se niega SIN pasar por
    `abrir`: no lo abre ninguna autorizacion (rama `trabajo/puerta-antes-de-f26`, D6). Hasta esa
    rama lo juzgaba la autorizacion de `RESERVADAS[0]` -holdout-1, por el orden de una tupla-, y la
    carpeta misma salia por un IndexError. De una particion conocida, el `README.md` es libre y
    todo lo demas pasa por `abrir` con SU particion, despues de comprobar que no es un retirado. No
    se mira antes si el fichero existe: con la puerta cerrada, eso diria que nombres hay dentro.
    """
    raiz = repo.resolve()
    destino = (repo / ruta).resolve()
    base = (raiz / DIRECTORIO_HOLDOUT).resolve()
    try:
        resto = destino.relative_to(base).parts
    except ValueError:
        raise ValueError(f"{ruta} no esta en {DIRECTORIO_HOLDOUT}") from None
    if not resto or resto[0] not in CARPETAS_RESERVADAS:
        raise HoldoutCerradoError(
            f"lo que no esta dentro de ninguna particion conocida de {DIRECTORIO_HOLDOUT} "
            f"({', '.join(f'{c}/' for c in CARPETAS_RESERVADAS)}) no lo abre ninguna "
            f"autorizacion: una carpeta desconocida, un fichero suelto en su raiz (README.md "
            f"incluido) o la carpeta misma. Una particion nueva entra en CARPETAS_RESERVADAS en "
            f"su rama, con su ADR"
        )
    if resto[1:] != ("README.md",):
        if huella_de_caso(destino.stem) in cargar_retirados(repo):
            raise HoldoutCerradoError(_NUNCA_SE_ABRE)
        abrir(repo, CARPETAS_RESERVADAS[resto[0]], pregunta)
    return destino.read_text(encoding="utf-8")


def repartos_commiteables(repo: Path) -> list[Path]:
    """Todos los `particiones.yaml` que existen, de los TRES caminos (kit, fidelidad y dev-visto,
    ADR-0042), en orden estable.

    Los dos, y por eso esta funcion existe en vez de un glob suelto: un camino que se anada y no
    se agregue aqui deja sus dias reservados invisibles para la puerta, que es un exit 0 que no
    comprueba nada. `tests/unit/test_puerta_holdout.py` lo vigila comparando la union.
    """
    ficheros: list[Path] = []
    for directorio in (DIRECTORIO_KIT, DIRECTORIO_FIDELIDAD, DIRECTORIO_VISTO):
        base = repo / directorio
        if base.is_dir():
            ficheros += sorted(base.glob("*/particiones.yaml"))
    return ficheros


def casos_reservados(repo: Path) -> dict[str, str]:
    """`caso -> particion` de todos los casos asignados a una particion reservada, en todos los
    repartos commiteados de los DOS caminos. Leer la ASIGNACION no es abrir: es lo que dice que
    no se puede leer."""
    salida: dict[str, str] = {}
    for fichero in repartos_commiteables(repo):
        try:
            doc = leer_yaml(fichero)
        except (OSError, YamlError) as exc:
            raise RepartoIlegibleError(
                f"{fichero.relative_to(repo).as_posix()}: {exc}. La puerta no sabe que casos "
                f"reservados hay en este reparto, asi que no puede decir que ocultar"
            ) from exc
        asignacion = doc.get("asignacion") if isinstance(doc, dict) else None
        if not isinstance(asignacion, dict):
            continue
        for caso, particion in asignacion.items():
            if particion in RESERVADAS:
                salida[str(caso)] = str(particion)
    return salida


# ---------------------------------------------------------------------------------------------
# LOS DIAS RETIRADOS (ADR-0041): un dia reservado EXPUESTO sale del holdout y no se sustituye.
#
# Retirar no es desreservar. Un dia retirado deja de MEDIRSE -no cuenta en ninguna particion- pero
# sigue OCULTO: sus etiquetas no se leen nunca, ni con autorizacion, porque pasarlo a desarrollo
# seria lo contrario de retirarlo. De ahi dos conjuntos derivados, y cada consumidor usa el suyo:
#
#   medidos = reservados - retirados   (lo que MIDE: la puerta que abre para medir)
#   ocultos = reservados | retirados   (lo que OCULTA: trace, validate, kappa, ingesta)
#
# El reparto (`particiones.yaml`) NO se toca: se reproduce byte a byte y esta anclado (ADR-0036).
# La retirada vive aparte, en `retirados.yaml`, SOLO ANADIR y por la huella del id. La huella no es
# un secreto -un dia laborable de un mes se adivina probando una veintena de fechas-; lo que evita
# es que la fecha aparezca escrita en el repositorio.
# ---------------------------------------------------------------------------------------------

_NUNCA_SE_ABRE = (
    "un dia retirado del holdout no se abre nunca, con o sin autorizacion (ADR-0041): exponerlo "
    "fue el motivo de retirarlo, y abrirlo lo pasaria a desarrollo"
)


def huella_de_caso(caso: str) -> str:
    """El sha256 del id del caso: lo unico de un dia retirado que se escribe en el repositorio."""
    return hashlib.sha256(caso.encode("utf-8")).hexdigest()


def _entradas_retiradas(doc: Any, nombre: str) -> dict[str, dict[str, Any]]:
    if not isinstance(doc, dict) or set(doc) != {"retirados"}:
        raise RetiradosError(f"{nombre}: un mapa con la clave `retirados` y nada mas")
    entradas = doc["retirados"] or {}
    if not isinstance(entradas, dict):
        raise RetiradosError(f"{nombre}: `retirados` es un mapa huella -> entrada")
    return {str(k): v for k, v in entradas.items()}


def _problemas_de_entrada(repo: Path, huella: str, entrada: Any) -> list[str]:
    donde = f"{FICHERO_RETIRADOS}: {huella[:12]}..."
    if not _SHA256.match(huella):
        return [f"{FICHERO_RETIRADOS}: {huella[:16]}... no es un sha256 en hexadecimal minuscula"]
    if not isinstance(entrada, dict) or set(entrada) != CLAVES_RETIRADO:
        return [f"{donde}: claves {sorted(CLAVES_RETIRADO)}, exactamente"]
    problemas: list[str] = []
    if not str(entrada["motivo"]).strip() or not str(entrada["exposicion"]).strip():
        problemas.append(f"{donde}: una retirada sin motivo o sin su exposicion no vale")
    adr = _ADR.match(str(entrada["adr"]))
    if adr is None or not list((repo / "docs" / "adr").glob(f"{adr.group(1)}-*.md")):
        problemas.append(f"{donde}: adr {entrada['adr']!r} no es un ADR que exista")
    if not _FECHA.match(str(entrada["retirado_el"])):
        problemas.append(f"{donde}: retirado_el no es AAAA-MM-DD")
    return problemas


def cargar_retirados(repo: Path) -> dict[str, dict[str, Any]]:
    """`huella -> entrada`. Sin fichero, ninguno. Mal formado, LANZA: un mapa a medias es
    indistinguible de uno completo, y la puerta no responde a medias."""
    ruta = repo / FICHERO_RETIRADOS
    if not ruta.is_file():
        return {}
    try:
        doc = leer_yaml(ruta)
    except (OSError, YamlError) as exc:
        raise RetiradosError(f"{FICHERO_RETIRADOS}: {exc}") from exc
    entradas = _entradas_retiradas(doc, FICHERO_RETIRADOS)
    for huella, entrada in entradas.items():
        problemas = _problemas_de_entrada(repo, huella, entrada)
        if problemas:
            raise RetiradosError("; ".join(problemas))
    return entradas


def casos_retirados(repo: Path) -> dict[str, str]:
    """`caso -> particion` de los reservados cuya huella esta en `retirados.yaml`."""
    huellas = set(cargar_retirados(repo))
    return {c: p for c, p in casos_reservados(repo).items() if huella_de_caso(c) in huellas}


def casos_medidos(repo: Path) -> dict[str, str]:
    """Lo que MIDE: reservados menos retirados. Lanza si no puede saber cuales estan retirados."""
    retirados = casos_retirados(repo)
    return {c: p for c, p in casos_reservados(repo).items() if c not in retirados}


def casos_ocultos(repo: Path) -> dict[str, str]:
    """Lo que OCULTA: reservados mas retirados, con su particion.

    Hoy es el mismo mapa que `casos_reservados`, porque un retirado tiene que ser reservado
    (`problemas_de_retirados` lo exige) y el reparto no se toca al retirar. Existe con su nombre
    para que cada consumidor diga para que lo quiere: si manana un retirado dejara de estar en un
    reparto, seguiria oculto y no habria que ir a buscar a todos los que ocultan.
    """
    return casos_reservados(repo)


def abrir_caso(repo: Path, caso: str, pregunta: str) -> None:
    """La puerta, caso a caso. Un dia retirado se rechaza SIEMPRE; uno medido pasa por `abrir`."""
    if huella_de_caso(caso) in cargar_retirados(repo):
        raise HoldoutCerradoError(_NUNCA_SE_ABRE)
    reservados = casos_reservados(repo)
    if caso not in reservados:
        raise ValueError("ese caso no esta en ninguna particion reservada")
    abrir(repo, reservados[caso], pregunta)


def _version_retirados(texto: str | None, donde: str) -> dict[str, Any]:
    if texto is None:
        return {}
    try:
        return _entradas_retiradas(cargar_yaml(texto), f"{FICHERO_RETIRADOS}@{donde}")
    except YamlError as exc:
        raise RetiradosError(f"{FICHERO_RETIRADOS}@{donde}: {exc}") from exc


def problemas_de_retirados(repo: Path) -> list[str]:
    """Para `knowledge validate`: forma, que cada huella sea de un reservado, y SOLO ANADIR contra
    el historial -el mismo mecanismo que `libros.yaml`-."""
    ruta = repo / FICHERO_RETIRADOS
    if not ruta.is_file():
        return []
    try:
        doc = leer_yaml(ruta)
        entradas = _entradas_retiradas(doc, FICHERO_RETIRADOS)
    except (OSError, YamlError, RetiradosError) as exc:
        return [str(exc)]
    problemas: list[str] = []
    for huella, entrada in entradas.items():
        problemas += _problemas_de_entrada(repo, huella, entrada)
    try:
        huellas_reservadas = {huella_de_caso(c) for c in casos_reservados(repo)}
    except RepartoIlegibleError as exc:
        return [*problemas, str(exc)]
    for huella in sorted(set(entradas) - huellas_reservadas):
        problemas.append(
            f"{FICHERO_RETIRADOS}: {huella[:12]}... no es la huella de ningun caso reservado: "
            f"solo se retira un dia que esta en una particion reservada (ADR-0041)"
        )
    if historial.historial_evaluable(repo) is not None:
        return problemas
    pares = historial.versiones_del_fichero(repo, FICHERO_RETIRADOS)
    if pares is None:
        return problemas
    actual = ruta.read_text(encoding="utf-8")
    for hijo, padre in [*pares, ("arbol de trabajo", "HEAD")]:
        texto_hijo = (
            actual
            if hijo == "arbol de trabajo"
            else historial.contenido_en(repo, hijo, FICHERO_RETIRADOS)
        )
        try:
            antes = _version_retirados(
                historial.contenido_en(repo, padre, FICHERO_RETIRADOS), padre[:7]
            )
            despues = _version_retirados(texto_hijo, hijo[:7])
        except RetiradosError as exc:
            problemas.append(str(exc))
            continue
        for huella, entrada in antes.items():
            if huella not in despues:
                problemas.append(f"{hijo[:16]}: borra la retirada {huella[:12]}...")
            elif despues[huella] != entrada:
                problemas.append(
                    f"{hijo[:16]}: modifica la retirada {huella[:12]}.... El registro es SOLO "
                    f"ANADIR: una retirada no se deshace ni se reescribe (ADR-0041)"
                )
    return problemas


# ---------------------------------------------------------------------------------------------
# LOS MESES RESERVADOS ENTEROS (rama `trabajo/cuarentena-por-condicion`, decision del consultor
# del 2026-10-04): la fuente UNICA de la condicion (b) de la cuarentena del texto. Un mes reservado
# entero lo esta aunque no tenga ningun caso en un reparto -febrero, ciego y sin descargar; marzo,
# recibido y sin abrir-, y hasta esta rama solo lo decia la prosa (CLAUDE.md, PROJECT_STATE) y,
# mezclado con los meses con casos, la lista `MESES_FILTRADOS` de `corpus/cuarentena.py`.
#
# SOLO ANADIR, como `retirados.yaml` y `libros.yaml`: un mes que entra no sale, y sacarlo exigiria
# un ADR. `knowledge validate` exige a cada entrada el formato AAAA-MM y su fuente, y lo compara
# version a version contra el historial.
#
# La cuarentena del texto tapa todo mes que no se pueda DEMOSTRAR libre (`meses_libres`): sin este
# fichero, o si no se puede leer o no valida, no se demuestra ninguno y se tapan los doce.
# ---------------------------------------------------------------------------------------------

FICHERO_MESES_RESERVADOS = "knowledge/cases/meses_reservados.yaml"
CLAVES_MES_RESERVADO = frozenset({"motivo", "fuente", "declarado_el"})
_MES_AAAA_MM = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$", re.ASCII)
# El mes de un id de caso `caso-<simbolo>-AAAA-MM-DD`.
_MES_DE_CASO = re.compile(r"-\d{4}-(0[1-9]|1[0-2])-\d{2}$", re.ASCII)


class MesesReservadosError(ValueError):
    """`meses_reservados.yaml` no tiene la forma declarada: no se sabe que meses hay reservados."""


def _entradas_meses(doc: Any, nombre: str) -> dict[str, dict[str, Any]]:
    if not isinstance(doc, dict) or set(doc) != {"meses"}:
        raise MesesReservadosError(f"{nombre}: un mapa con la clave `meses` y nada mas")
    entradas = doc["meses"] or {}
    if not isinstance(entradas, dict):
        raise MesesReservadosError(f"{nombre}: `meses` es un mapa AAAA-MM -> entrada")
    return {str(k): v for k, v in entradas.items()}


def _fuente_existe(repo: Path, fuente: str) -> bool:
    """Una fuente es un ADR que existe (`ADR-NNNN`) o un fichero del repositorio."""
    if adr := _ADR.match(fuente):
        return bool(list((repo / "docs" / "adr").glob(f"{adr.group(1)}-*.md")))
    return (repo / fuente).is_file()


def _problemas_de_mes(repo: Path, mes: str, entrada: Any) -> list[str]:
    donde = f"{FICHERO_MESES_RESERVADOS}: {mes}"
    if not _MES_AAAA_MM.match(mes):
        return [f"{FICHERO_MESES_RESERVADOS}: {mes!r} no es un mes AAAA-MM"]
    if not isinstance(entrada, dict) or set(entrada) != CLAVES_MES_RESERVADO:
        return [f"{donde}: claves {sorted(CLAVES_MES_RESERVADO)}, exactamente"]
    problemas: list[str] = []
    if not str(entrada["motivo"]).strip():
        problemas.append(f"{donde}: un mes reservado sin motivo no vale")
    fuentes = entrada["fuente"]
    if not isinstance(fuentes, list) or not fuentes:
        problemas.append(f"{donde}: `fuente` es una lista con al menos una fuente")
    else:
        problemas += [
            f"{donde}: la fuente {f!r} no es un ADR ni un fichero que exista"
            for f in fuentes
            if not _fuente_existe(repo, str(f))
        ]
    if not _FECHA.match(str(entrada["declarado_el"])):
        problemas.append(f"{donde}: declarado_el no es AAAA-MM-DD")
    return problemas


def cargar_meses_reservados(repo: Path) -> dict[str, dict[str, Any]]:
    """`AAAA-MM -> entrada`. LANZA si falta, no se puede leer o no valida: quien la usa para tapar
    no puede recibir una lista a medias (`meses_libres` convierte el error en «ninguno libre»)."""
    ruta = repo / FICHERO_MESES_RESERVADOS
    try:
        doc = leer_yaml(ruta)
    except (OSError, YamlError) as exc:
        raise MesesReservadosError(f"{FICHERO_MESES_RESERVADOS}: {exc}") from exc
    entradas = _entradas_meses(doc, FICHERO_MESES_RESERVADOS)
    problemas = [p for m, e in entradas.items() for p in _problemas_de_mes(repo, m, e)]
    if problemas:
        raise MesesReservadosError("; ".join(problemas))
    return entradas


def meses_libres(repo: Path) -> frozenset[int] | None:
    """Los meses (1-12) DEMOSTRADOS libres para la cuarentena del texto, o None si no se puede
    demostrar nada.

    Un mes es libre solo si se comprueban las dos cosas (decision del consultor del 2026-10-04):
    (a) ningun dia suyo, de ningun ano, esta en `casos_ocultos` NI en `casos_reservados` -se leen
    los dos aunque hoy coincidan-; (b) no esta en `meses_reservados.yaml`, en ningun ano. Si algo
    no se puede leer o no valida -el fichero de (b), un reparto, un id de caso sin fecha-, devuelve
    None, y quien construye el filtro tapa los doce meses: ningun fallo deja un mes a la vista."""
    try:
        reservados_enteros = cargar_meses_reservados(repo)
        casos = set(casos_ocultos(repo)) | set(casos_reservados(repo))
    except (MesesReservadosError, RepartoIlegibleError, RetiradosError):
        return None
    tapados = {int(mes[5:7]) for mes in reservados_enteros}
    for caso in casos:
        m = _MES_DE_CASO.search(caso)
        if m is None:
            return None  # un caso cuyo mes no se sabe: no se puede comprobar (a)
        tapados.add(int(m.group(1)))
    return TODOS_LOS_MESES - frozenset(tapados)


def _version_meses(texto: str | None, donde: str) -> dict[str, Any]:
    if texto is None:
        return {}
    try:
        return _entradas_meses(cargar_yaml(texto), f"{FICHERO_MESES_RESERVADOS}@{donde}")
    except YamlError as exc:
        raise MesesReservadosError(f"{FICHERO_MESES_RESERVADOS}@{donde}: {exc}") from exc


def meses_reservados_borrado(repo: Path) -> bool:
    """True si `meses_reservados.yaml` falta del arbol de trabajo y el historial SI lo tuvo: es un
    borrado, que el regimen SOLO ANADIR no admite (un mes que entra no sale, tampoco borrando el
    fichero entero). False si existe, si nunca existio o si el historial no se puede evaluar."""
    if (repo / FICHERO_MESES_RESERVADOS).is_file():
        return False
    if historial.historial_evaluable(repo) is not None:
        return False
    # Dos senales, porque `versiones_del_fichero` da pares (commit, padre) y un commit raiz no
    # tiene padre: que HEAD lo tenga (borrado sin commitear) o que algun commit lo tocara.
    return historial.contenido_en(repo, "HEAD", FICHERO_MESES_RESERVADOS) is not None or bool(
        historial.versiones_del_fichero(repo, FICHERO_MESES_RESERVADOS)
    )


def problemas_de_meses_reservados(repo: Path) -> list[str]:
    """Para `knowledge validate`: que exista, su forma (AAAA-MM, motivo, fuente que exista y
    fecha) y SOLO ANADIR contra el historial, con el mismo mecanismo que `retirados.yaml`."""
    ruta = repo / FICHERO_MESES_RESERVADOS
    if not ruta.is_file():
        if meses_reservados_borrado(repo):
            return [
                f"{FICHERO_MESES_RESERVADOS} se ha BORRADO y el historial lo tenia: es SOLO "
                f"ANADIR, un mes que entra no sale, tampoco borrando el fichero (sacarlo exige ADR)"
            ]
        return [
            f"{FICHERO_MESES_RESERVADOS} no existe: sin el no se demuestra ningun mes libre y la "
            f"cuarentena del texto tapa los doce"
        ]
    try:
        entradas = _entradas_meses(leer_yaml(ruta), FICHERO_MESES_RESERVADOS)
    except (OSError, YamlError, MesesReservadosError) as exc:
        return [str(exc)]
    problemas = [p for m, e in entradas.items() for p in _problemas_de_mes(repo, m, e)]
    if historial.historial_evaluable(repo) is not None:
        return problemas
    pares = historial.versiones_del_fichero(repo, FICHERO_MESES_RESERVADOS)
    if pares is None:
        return problemas
    actual = ruta.read_text(encoding="utf-8")
    for hijo, padre in [*pares, ("arbol de trabajo", "HEAD")]:
        texto_hijo = (
            actual
            if hijo == "arbol de trabajo"
            else historial.contenido_en(repo, hijo, FICHERO_MESES_RESERVADOS)
        )
        try:
            antes = _version_meses(
                historial.contenido_en(repo, padre, FICHERO_MESES_RESERVADOS), padre[:7]
            )
            despues = _version_meses(texto_hijo, hijo[:7])
        except MesesReservadosError as exc:
            problemas.append(str(exc))
            continue
        for mes, entrada in antes.items():
            if mes not in despues:
                problemas.append(
                    f"{hijo[:16]}: saca el mes reservado {mes}. El registro es SOLO ANADIR: un "
                    f"mes que entra no sale, y sacarlo exigiria un ADR"
                )
            elif despues[mes] != entrada:
                problemas.append(f"{hijo[:16]}: modifica el mes reservado {mes}. SOLO ANADIR")
    return problemas
