"""Contrato de `tools/mql5/GrabarTicksFTMO.mq5` (rama `trabajo/f17-ordenes`, D2): un script que SOLO
LEE los ticks del servidor de una cuenta DEMO y los graba, una hora por fichero.

Se comprueba en el texto, como el del exportador (`test_exportar_ticks_ftmo.py`, de donde se toman
`cuerpo_de` y la condicion DEMO; la lista de funciones de trading, de `test_capa_mt5.py`): no llama
a ninguna funcion de trading ni de ordenes; lleva la condicion DEMO literal y `OnStart` la mira
antes de pedir nada; solo EURUSD; todo lo que escribe lleva el prefijo `F17G_`; cada hora se escribe
en `.part` y pasa a `.csv` con `FileMove(..., FILE_REWRITE)`; el bucle mira `IsStopped`; y la
primera vez empieza al inicio de la hora en que se lanza, nunca en «el primer tick disponible» (un
`from` 0). Cada comprobacion rompe a proposito con un fuente mutado.

Desde la 1.1 (rama `trabajo/grabador-sin-bucle`, docs/validation/GRABADOR-SIN-BUCLE.md, D1-D7),
ademas: el cursor avanza con cada tick que el bucle procesa, se escriba o no, y solo lo mueven
`OnStart` y `ProcesarTick`; nada escribe en el control por tick; los ticks tarde salen en UNA linea
por hora; toda hora cerrada por reloj o saltada se reverifica una vez, con una funcion que no toca
la hora en curso ni pisa un `.csv` con menos ticks; todo fallo de escritura o de apertura termina
el bucle con Alert; el control tiene un tope duro de lineas; no se abre una hora con poco disco; una
vuelta sin ticks nuevos duerme; y el nombre del control sale de `TimeTradeServer`. No hay prueba
dinamica: todo se comprueba en el texto, y las funciones que las reglas miran tienen que existir,
para que ninguna se cumpla en vacio (D9)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from tests.contract.test_capa_mt5 import compacto, llamadas_de_trading, sin_comentarios, sin_textos
from tests.contract.test_exportar_ticks_ftmo import CONDICION_DEMO, cuerpo_de

RAIZ = Path(__file__).resolve().parents[2]
FUENTE = RAIZ / "tools" / "mql5" / "GrabarTicksFTMO.mq5"
PETICIONES = ("CopyTicksRange", "CopyTicks", "FileOpen", "FileFindFirst", "FileDelete", "FileMove")
# D1: lo primero que hace ProcesarTick, sin condicion: mover el cursor
AVANCE = "if(t.time_msc==g_ultimo)g_repetidos++;else{g_ultimo=t.time_msc;g_repetidos=1;}"
# D5b: lo que devuelven las funciones que pueden fallar se mira siempre, con `!` o `return`
QUE_FALLAN = (
    "AbrirHora",
    "Escribir",
    "CerrarHora",
    "ProcesarTick",
    "Reverificar",
    "ReverificarPendientes",
    "RehacerHora",
    "Saltadas",
    "Pendiente",
    "QuitarPendiente",
    "EscribirTexto",
    "DiscoSuficiente",
)
# Fuera de QUE_FALLAN, a proposito: Control (las lineas de la cabecera y las de «NO SE PUDO PISAR»
# no miran lo que devuelve) y AnotarTarde (la llamada de al terminar): su fallo queda en g_fallo y
# el aviso sale igual (informe, Desviaciones 5)
# D9: las funciones cuyo cuerpo miran las reglas de la 1.1 (sin ellas, una regla de ausencia pasaria
# en vacio)
MIRADAS = (
    "OnStart",
    "ProcesarTick",
    "Escribir",
    "Linea",
    "Control",
    "AbrirHora",
    "CerrarHora",
    "AnotarTarde",
    "Reverificar",
    "ReverificarPendientes",
    "PedirHora",
    "EscribirTexto",
    "DiscoSuficiente",
)
# D4: la reverificacion y lo que llama solo para ella o tambien para RehacerHora: ninguna toca la
# hora en curso del bucle
REVERIFICACION = ("Reverificar", "ReverificarPendientes", "PedirHora")
CURSOR = re.compile(
    r"\bg_(?:ultimo|repetidos)\s*(?:[-+*/]?=(?!=)|\+\+|--)|(?:\+\+|--)\s*g_(?:ultimo|repetidos)\b"
)
DECLARACION_CURSOR = re.compile(r"^\s*(?:long|int)\s+g_(?:ultimo|repetidos)\b.*$", re.MULTILINE)


def _src() -> str:
    return FUENTE.read_text(encoding="utf-8")


def _sin_cuerpos(src: str, *funciones: str) -> str:
    """El codigo sin comentarios ni textos, quitado el cuerpo de cada una de `funciones`."""
    codigo = sin_comentarios(src)
    for f in funciones:
        cuerpo = cuerpo_de(src, f)
        if cuerpo:
            codigo = codigo.replace(cuerpo, "", 1)
    return sin_textos(codigo)


def _sin_mirar(src: str) -> list[str]:
    """Las llamadas a las funciones de QUE_FALLAN cuyo resultado no se mira (ni `!` ni `return`
    delante; la de `EscribirTexto`, solo con `!`). La definicion, con `bool` delante, no cuenta."""
    codigo = sin_textos(sin_comentarios(src))
    malas: list[str] = []
    for f in QUE_FALLAN:
        for m in re.finditer(rf"(?<!\w){f}\s*\(", codigo):
            antes = codigo[: m.start()].rstrip()
            if re.search(r"\bbool$", antes):
                continue
            mirada = antes.endswith("!") or (
                f != "EscribirTexto" and re.search(r"\breturn$", antes) is not None
            )
            if not mirada:
                malas.append(f)
    return malas


def problemas(src: str) -> list[str]:
    salida: list[str] = []
    codigo = sin_comentarios(src)
    trading = llamadas_de_trading(src)
    if trading:
        salida.append(f"llama a funciones de trading: {sorted(set(trading))}")
    if CONDICION_DEMO not in cuerpo_de(src, "Comprobaciones"):
        salida.append("Comprobaciones no lleva la condicion DEMO de MedirDemoFTMO.mq5:759")
    onstart = sin_textos(cuerpo_de(src, "OnStart"))
    posiciones = [m.start() for p in PETICIONES for m in re.finditer(rf"\b{p}\s*\(", onstart)]
    llamadas = [
        m.start() for m in re.finditer(r"\b(Rehacer\w+|Borrar\w+|Siguiente\w+)\s*\(", onstart)
    ]
    i = onstart.find("Comprobaciones(")
    if i < 0 or i > min([*posiciones, *llamadas], default=len(onstart)):
        salida.append("OnStart no llama a Comprobaciones antes de pedir nada")
    simbolos = set(re.findall(r'"([A-Z]{6})"', codigo))
    if simbolos != {"EURUSD"}:
        salida.append(f"simbolos {sorted(simbolos)}: solo EURUSD")
    if not re.search(r'^#define\s+PREFIJO\s+"F17G_"', codigo, re.MULTILINE):
        salida.append("PREFIJO no es F17G_")
    for m in re.finditer(r"\bFileOpen\s*\(([^,]*),", codigo):
        if "NombreDeLaHora(" not in m.group(1) and m.group(1).strip() != "nombre":
            salida.append(f"FileOpen de {m.group(1).strip()}: no es un nombre con PREFIJO")
    if "PREFIJO" not in cuerpo_de(src, "NombreDeLaHora"):
        salida.append("NombreDeLaHora no lleva el PREFIJO")
    if not re.search(r'StringFormat\("%scontrol_', cuerpo_de(src, "OnStart")):
        salida.append("el control no lleva el PREFIJO")
    cerrar = re.sub(r"\s+", "", cuerpo_de(src, "CerrarHora"))
    if 'FileMove(base+".part",0,base+".csv",FILE_REWRITE)' not in cerrar:
        salida.append("CerrarHora no pasa el .part a .csv con FileMove y FILE_REWRITE")
    if '".part"' not in cuerpo_de(src, "AbrirHora"):
        salida.append("AbrirHora no escribe en .part")
    if "while(!IsStopped())" not in re.sub(r"\s+", "", cuerpo_de(src, "OnStart")):
        salida.append("el bucle no mira IsStopped")
    if re.search(r"\bCopyTicks(?:Range)?\s*\([^;]*,\s*0\s*[,)]", codigo):
        salida.append("una peticion de ticks desde 0: «el primer tick disponible»")
    inicio = re.sub(r"\s+", "", sin_comentarios(cuerpo_de(src, "OnStart")))
    if "if(desde==0){desde=ahora;" not in inicio:
        salida.append("la primera vez no empieza al inicio de la hora en que se lanza")
    if "g_ultimo = (long)ahora * 1000;" not in cuerpo_de(src, "OnStart"):
        salida.append("la hora en curso no empieza en su inicio")
    # revision del consultor, arreglo 2: no rehace mas de MAX_HORAS_REHACER (72) hacia atras; si
    # la hora siguiente al ultimo CSV esta mas atras, hueco_largo y como la primera vez
    if not re.search(r"^#define\s+MAX_HORAS_REHACER\s+72\b", codigo, re.MULTILINE):
        salida.append("MAX_HORAS_REHACER no es 72")
    largo = re.search(r"elseif\(desde<ahora-MAX_HORAS_REHACER\*HORA_S\)\{(.*?)\}else", inicio)
    if largo is None:
        salida.append("el relanzado no usa MAX_HORAS_REHACER")
    elif 'Control("hueco_largo"' not in largo.group(1) or "desde=ahora;" not in largo.group(1):
        salida.append("con un hueco largo no escribe hueco_largo o no empieza como la primera vez")
    if "AccountInfoInteger(ACCOUNT_LOGIN)" not in cuerpo_de(src, "OnStart"):
        salida.append("el control no apunta ACCOUNT_LOGIN")
    # arreglo 5: una hora vacia de fin de semana es mercado_cerrado, no HUECO
    rehacer = re.sub(r"\s+", "", cuerpo_de(src, "RehacerHora"))
    if (
        "boolfin_de_semana=(s.day_of_week==0||s.day_of_week==6);" not in rehacer
        or '?"mercado_cerrado":"HUECO' not in rehacer
    ):
        salida.append("RehacerHora no apunta mercado_cerrado en sabado o domingo")
    salida += problemas_11(src)
    return salida


def problemas_11(src: str) -> list[str]:
    """Las reglas de la 1.1 (trabajo/grabador-sin-bucle, D1-D7)."""
    salida: list[str] = []
    codigo = sin_comentarios(src)
    bucle = compacto(cuerpo_de(src, "OnStart"))
    tick = compacto(cuerpo_de(src, "ProcesarTick"))
    # D9: ninguna regla se cumple en vacio: las funciones cuyo cuerpo miran existen
    for f in MIRADAS:
        if not cuerpo_de(src, f):
            salida.append(f"no existe la funcion {f}")
    # D1: el cursor avanza siempre con cada tick procesado, y solo lo mueven OnStart y ProcesarTick
    if re.search(r"\bg_(?:ultimo|repetidos)\b", cuerpo_de(src, "Escribir")):
        salida.append("Escribir toca el cursor (g_ultimo o g_repetidos)")
    if not tick.startswith(AVANCE):
        salida.append("ProcesarTick no empieza moviendo el cursor sin condicion")
    fuera = DECLARACION_CURSOR.sub("", _sin_cuerpos(src, "OnStart", "ProcesarTick"))
    if CURSOR.search(fuera):
        salida.append("el cursor se mueve fuera de OnStart y ProcesarTick")
    filtros = re.search(
        r"if\(ticks\[i\]\.time_msc<desde_msc\)continue;(.*?)ProcesarTick\(ticks\[i\]\)", bucle
    )
    if (
        filtros is None
        or "continue" in filtros.group(1)
        or not filtros.group(1).startswith("procesados++;")
        or not filtros.group(1).endswith("if(!")
    ):
        salida.append("el bucle no pasa cada tick nuevo a ProcesarTick tras los dos filtros")
    # D2: «cerrada por reloj» y «no se pudo abrir», estados explicitos
    if "g_estado==HORA_CERRADA_POR_RELOJ" not in tick or re.search(r"\bg_part\b", tick):
        salida.append("ProcesarTick no decide los ticks tarde por el estado HORA_CERRADA_POR_RELOJ")
    abrir = compacto(cuerpo_de(src, "AbrirHora"))
    if not 0 <= abrir.find("g_estado=HORA_SIN_ABRIR;") < abrir.find("FileOpen("):
        salida.append("AbrirHora no deja el estado HORA_SIN_ABRIR antes de abrir")
    # D3: nada escribe en el control por tick; una linea ticks_tarde_ por hora
    for f in ("ProcesarTick", "Escribir", "Linea"):
        if re.search(r"(?<!\w)Control\s*\(", sin_textos(cuerpo_de(src, f))):
            salida.append(f"{f} escribe en el control")
    if len(re.findall(r"\bg_control\b", _sin_cuerpos(src, "Control", "OnStart"))) != 1:
        salida.append("g_control se usa fuera de Control y OnStart")
    if '"ticks_tarde_"' not in cuerpo_de(src, "AnotarTarde") or bucle.count("AnotarTarde()") < 2:
        salida.append("los ticks tarde no salen en una linea ticks_tarde_ por hora y al terminar")
    # D4: la reverificacion, autonoma, una vez por hora, con el cursor ya en una hora posterior
    for f in REVERIFICACION:
        texto_f = sin_textos(cuerpo_de(src, f))
        if re.search(r"\bg_(?:part|hora|en_hora)\b", texto_f) or re.search(
            r"(?<!\w)(?:AbrirHora|Escribir|CerrarHora)\s*\(", texto_f
        ):
            salida.append(f"{f} toca la hora en curso del bucle")
    rever = compacto(cuerpo_de(src, "Reverificar"))
    if (
        not 0 <= rever.find("if(n<=vivos)return") < rever.find("FileOpen(")
        or "FILE_REWRITE" not in rever
    ):
        salida.append("Reverificar puede pisar un .csv sin tener mas ticks que los escritos")
    pendientes = compacto(cuerpo_de(src, "ReverificarPendientes"))
    quitar, llamar = pendientes.find("QuitarPendiente()"), pendientes.find("Reverificar(")
    if not 0 <= quitar < llamar or "ReverificarPendientes()" not in bucle:
        salida.append("la hora pendiente no sale de la lista antes de reverificarla")
    if "g_pend_hora[0]<cursor" not in pendientes:
        salida.append("se reverifica una hora que el cursor no ha dejado atras")
    if "if(por_reloj)returnPendiente(g_hora,g_en_hora);" not in compacto(
        cuerpo_de(src, "CerrarHora")
    ) or not 0 <= tick.find("Saltadas(hora)") < tick.find("AbrirHora(hora)"):
        salida.append("una hora cerrada por reloj o saltada no queda pendiente de reverificar")
    # D5a: una sola funcion escribe, devuelve bool y compara lo escrito
    escritas = re.findall(r"(?<!\w)FileWriteString\s*\(", sin_textos(codigo))
    texto = compacto(cuerpo_de(src, "EscribirTexto"))
    if (
        len(escritas) != 1
        or not re.search(r"\bbool\s+EscribirTexto\s*\(", codigo)
        or "if(escritos!=(uint)StringLen(texto))returnfalse;" not in texto
        or "returnGetLastError()==0;" not in texto
    ):
        salida.append("FileWriteString no esta en una sola funcion que diga si escribio entero")
    # D5b: lo que devuelve lo que puede fallar se mira, y un fallo termina el bucle con Alert
    sin_mirar = _sin_mirar(src)
    if sin_mirar:
        salida.append(f"no se mira lo que devuelve: {sorted(set(sin_mirar))}")
    if 'if(g_fallo!="")break;' not in bucle or 'if(g_fallo!=""){Alert(' not in bucle:
        salida.append("un fallo no termina el bucle con Alert")
    # D5c: tope duro de lineas del control
    if not re.search(r"^#define\s+MAX_LINEAS_CONTROL\s+20000\b", codigo, re.MULTILINE):
        salida.append("MAX_LINEAS_CONTROL no es 20000")
    if "if(g_lineas>=MAX_LINEAS_CONTROL)return" not in compacto(cuerpo_de(src, "Control")):
        salida.append("Control no mira el tope de lineas")
    # D5d: el disco libre antes de abrir una hora
    if not re.search(r"^#define\s+MIN_DISCO_MB\s+2000\b", codigo, re.MULTILINE):
        salida.append("MIN_DISCO_MB no es 2000")
    disco = compacto(cuerpo_de(src, "DiscoSuficiente"))
    if "TerminalInfoInteger(TERMINAL_DISK_SPACE)" not in disco or ">=MIN_DISCO_MB" not in disco:
        salida.append("DiscoSuficiente no mira TERMINAL_DISK_SPACE contra MIN_DISCO_MB")
    for f, cuerpo in (("AbrirHora", abrir), ("Reverificar", rever)):
        if not 0 <= cuerpo.find("DiscoSuficiente()") < cuerpo.find("FileOpen("):
            salida.append(f"{f} abre una hora sin mirar el disco")
    # D5e: una vuelta sin ningun tick nuevo duerme, tambien la del lote lleno, que despues para
    duerme = bucle.find("if(n<LOTE_TICKS||procesados==0)Sleep(PAUSA_MS);")
    para = bucle.find("if(n>=LOTE_TICKS&&procesados==0){Fallar(")
    if duerme < 0 or duerme > para >= 0:
        salida.append("una vuelta sin ticks nuevos no duerme")
    if para < 0:
        salida.append("un lote entero sin ningun tick nuevo no para el bucle")
    # revisor, b3: con el lote lleno el bucle se pone al dia y no cierra por reloj (cada hora
    # recuperada la cierra el primer tick de la siguiente, sin ticks tarde ni reverificacion)
    if "if(g_estado==HORA_ABIERTA&&n<LOTE_TICKS&&TimeCurrent()>=g_hora+HORA_S+60&&" not in bucle:
        salida.append("una hora se cierra por reloj con el lote lleno")
    # revisor, b5: un fallo en la cabecera del control no deja borrar partes ni rehacer horas
    if 'if(g_fallo=="")BorrarPartes();' not in bucle or 'g_fallo==""&&h<ahora;' not in bucle:
        salida.append("un fallo en la cabecera no impide borrar partes o rehacer horas")
    # D6: el nombre del control, del reloj del servidor que calcula el terminal
    if "TimeToStruct(TimeTradeServer(),s);stringnombre=StringFormat(" not in bucle or (
        "TimeToStruct(TimeCurrent()" in bucle
    ):
        salida.append("el nombre del control no sale de TimeTradeServer")
    # D7: la version
    if not re.search(r'^#property\s+version\s+"1\.10"', codigo, re.MULTILINE) or not re.search(
        r'^#define\s+VERSION_SCRIPT\s+"1\.1"', codigo, re.MULTILINE
    ):
        salida.append('la version no es "1.10" y "1.1"')
    return salida


def test_el_grabador_cumple_el_contrato() -> None:
    assert problemas(_src()) == []


def test_el_fuente_es_utf8_sin_bom_y_lf() -> None:
    b = FUENTE.read_bytes()
    assert not b.startswith(b"\xef\xbb\xbf")
    assert b"\r" not in b
    b.decode("utf-8")


@pytest.mark.parametrize(
    ("viejo", "nuevo", "esperado"),
    [
        # una orden, aunque sea en una funcion que no se llama
        (
            "bool Comprobaciones(",
            "void Enviar(){ MqlTradeRequest r; MqlTradeResult s; OrderSend(r, s); }\n"
            "bool Comprobaciones(",
            "llama a funciones de trading",
        ),
        ("bool Comprobaciones(", "#include <Trade\\Trade.mqh>\nbool Comprobaciones(", "trading"),
        # la negativa DEMO quitada
        ("!= ACCOUNT_TRADE_MODE_DEMO)", "== ACCOUNT_TRADE_MODE_REAL)", "condicion DEMO"),
        # una peticion antes de la negativa
        (
            '   string motivo = "";\n   if(!Comprobaciones(motivo))',
            '   string motivo = "";\n   BorrarPartes();\n   if(!Comprobaciones(motivo))',
            "antes de pedir nada",
        ),
        # otro simbolo, otro prefijo
        ('#define SIMBOLO        "EURUSD"', '#define SIMBOLO        "XAUUSD"', "solo EURUSD"),
        ('#define PREFIJO        "F17G_"', '#define PREFIJO        "F17_"', "PREFIJO no es F17G_"),
        # la hora escrita directamente en .csv, o renombrada sin FILE_REWRITE
        (
            '   g_part = FileOpen(NombreDeLaHora(hora) + ".part",',
            '   g_part = FileOpen(NombreDeLaHora(hora) + ".csv",',
            "AbrirHora no escribe en .part",
        ),
        (
            'FileMove(base + ".part", 0, base + ".csv", FILE_REWRITE)',
            'FileMove(base + ".part", 0, base + ".csv", 0)',
            "FileMove y FILE_REWRITE",
        ),
        # un bucle que no mira IsStopped
        (
            "   while(!IsStopped())\n     {\n      MqlTick ticks[];",
            "   while(true)\n     {\n      MqlTick ticks[];",
            "IsStopped",
        ),
        # la primera vez, desde el primer tick disponible
        (
            "      desde = ahora; // la primera vez",
            "      desde = 0; // la primera vez",
            "la primera vez no empieza",
        ),
        (
            "   g_ultimo = (long)ahora * 1000;\n",
            "   g_ultimo = 0;\n",
            "la hora en curso no empieza",
        ),
        # control: un comentario con OrderSend no cuenta
        ("bool Comprobaciones(", "// OrderSend(r, s);\nbool Comprobaciones(", None),
        # arreglo 2: sin tope hacia atras, otro tope, o el hueco largo sin escribirlo
        (
            "#define MAX_HORAS_REHACER 72",
            "#define MAX_HORAS_REHACER 500",
            "MAX_HORAS_REHACER no es 72",
        ),
        (
            "   else if(desde < ahora - MAX_HORAS_REHACER * HORA_S)",
            "   else if(false)",
            "no usa MAX_HORAS_REHACER",
        ),
        (
            '      desde = ahora;\n      Control("inicio", "primera_vez", '
            '"desde el inicio de la hora en que se lanza (tras un hueco largo)");',
            '      Control("inicio", "primera_vez", '
            '"desde el inicio de la hora en que se lanza (tras un hueco largo)");',
            "no empieza como la primera vez",
        ),
        (
            '   Control("login", IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)), '
            '"no se copia al repositorio");\n',
            "",
            "ACCOUNT_LOGIN",
        ),
        # arreglo 5: una hora vacia de sabado o domingo como HUECO
        (
            "   bool fin_de_semana = (s.day_of_week == 0 || s.day_of_week == 6);",
            "   bool fin_de_semana = false;",
            "mercado_cerrado",
        ),
        (
            "int n = CopyTicks(SIMBOLO, ticks, COPY_TICKS_ALL, (ulong)desde_msc, LOTE_TICKS);",
            "int n = CopyTicks(SIMBOLO, ticks, COPY_TICKS_ALL, 0, LOTE_TICKS);",
            "desde 0",
        ),
        # ---- 1.1 (trabajo/grabador-sin-bucle) ----
        # D9: una funcion que las reglas miran, renombrada: sus reglas de ausencia no pasan en vacio
        ("bool Reverificar(", "bool Reverificar2(", "no existe la funcion Reverificar"),
        # D1: el avance, condicionado a que la hora este abierta (el bucle del 2026-12-07)
        (
            "   if(t.time_msc == g_ultimo)\n      g_repetidos++;\n   else\n     {\n"
            "      g_ultimo = t.time_msc;\n      g_repetidos = 1;\n     }\n",
            "   if(g_part != INVALID_HANDLE)\n     {\n   if(t.time_msc == g_ultimo)\n"
            "      g_repetidos++;\n   else\n     {\n      g_ultimo = t.time_msc;\n"
            "      g_repetidos = 1;\n     }\n     }\n",
            "ProcesarTick no empieza moviendo el cursor",
        ),
        # D1: el avance, devuelto a Escribir tras escribir (como la 1.0)
        (
            "   g_en_hora++;\n   return true;\n",
            "   g_en_hora++;\n   g_ultimo = t.time_msc;\n   return true;\n",
            "Escribir toca el cursor",
        ),
        (
            "   g_en_hora++;\n   return true;\n",
            "   g_en_hora++;\n   g_ultimo = t.time_msc;\n   return true;\n",
            "el cursor se mueve fuera de OnStart y ProcesarTick",
        ),
        # D1: ProcesarTick solo si la hora esta abierta
        (
            "         if(!ProcesarTick(ticks[i]))",
            "         if(g_part != INVALID_HANDLE && !ProcesarTick(ticks[i]))",
            "tras los dos filtros",
        ),
        # D2: la coincidencia de la 1.0 en vez del estado
        (
            "(hora == g_hora && g_estado == HORA_CERRADA_POR_RELOJ)",
            "(hora == g_hora && g_part == INVALID_HANDLE)",
            "HORA_CERRADA_POR_RELOJ",
        ),
        # D2: AbrirHora sin el estado «no se pudo abrir» (g_hora cambia y nadie lo sabe)
        ("   g_estado = HORA_SIN_ABRIR;\n", "", "AbrirHora no deja el estado HORA_SIN_ABRIR"),
        # D3: la linea de tick tarde de la 1.0, una por tick, repuesta en ProcesarTick
        (
            "      g_tarde_ultimo = t.time_msc;\n      return true;\n",
            "      g_tarde_ultimo = t.time_msc;\n"
            '      Control("tick_tarde", IntegerToString(t.time_msc), '
            '"de una hora ya cerrada: no se escribe");\n'
            "      return true;\n",
            "ProcesarTick escribe en el control",
        ),
        # D3: el control escrito fuera de Control y OnStart
        (
            '   if(g_fallo == "")\n      g_fallo = motivo;\n',
            '   if(g_fallo == "")\n      g_fallo = motivo;\n   FileFlush(g_control);\n',
            "g_control se usa fuera",
        ),
        # D3: sin la linea de los ticks tarde al terminar
        ("   AnotarTarde();\n", "", "ticks_tarde_"),
        # D4: sin reverificar, o reverificando antes de sacar la hora de la lista
        (
            "      if(!Reverificar(hora, vivos))\n         return false;\n",
            "",
            "antes de reverificarla",
        ),
        (
            "      if(!QuitarPendiente())\n         return false;\n"
            "      if(!Reverificar(hora, vivos))\n         return false;\n",
            "      if(!Reverificar(hora, vivos))\n         return false;\n"
            "      if(!QuitarPendiente())\n         return false;\n",
            "antes de reverificarla",
        ),
        # D4: la hora en curso, o una sin dejar atras
        ("g_pend_hora[0] < cursor", "g_pend_hora[0] <= cursor", "no ha dejado atras"),
        # D4: Reverificar con la funcion del bucle, o pisando con menos ticks
        (
            "   bool entero = true;\n",
            "   bool entero = true;\n   CerrarHora(false);\n",
            "Reverificar toca la hora en curso",
        ),
        ("   if(n <= vivos)\n", "   if(n < vivos)\n", "sin tener mas ticks"),
        # D4: una hora cerrada por reloj que no queda pendiente
        (
            "   if(por_reloj)\n      return Pendiente(g_hora, g_en_hora);\n",
            "",
            "no queda pendiente de reverificar",
        ),
        # D4: las horas saltadas (un tick que llega dos horas despues) sin quedar pendientes
        ("      if(!Saltadas(hora))\n         return false;\n", "", "no queda pendiente"),
        # D5a: un FileWriteString suelto, o una escritura sin mirar
        (
            "   if(!EscribirTexto(g_part, Linea(t), false))\n",
            "   FileWriteString(g_part, Linea(t));\n   if(false)\n",
            "una sola funcion",
        ),
        (
            "   if(!EscribirTexto(g_part, Linea(t), false))\n",
            "   EscribirTexto(g_part, Linea(t), false);\n   if(false)\n",
            "no se mira lo que devuelve",
        ),
        (
            "   if(escritos != (uint)StringLen(texto))\n      return false;\n",
            "",
            "una sola funcion",
        ),
        # D5b: AbrirHora sin mirar, y un fallo sin aviso
        (
            "   if(!AbrirHora(hora))\n      return false;\n   for(",
            "   AbrirHora(hora);\n   for(",
            "AbrirHora",
        ),
        ('      Alert("GrabarTicksFTMO se detiene: ", g_fallo);\n', "", "con Alert"),
        # D5c: otro tope, o sin mirarlo
        (
            "#define MAX_LINEAS_CONTROL 20000",
            "#define MAX_LINEAS_CONTROL 200000",
            "MAX_LINEAS_CONTROL no es 20000",
        ),
        (
            "   if(g_lineas >= MAX_LINEAS_CONTROL)\n",
            "   if(false)\n",
            "tope de lineas",
        ),
        # D5d: sin mirar el disco
        (
            "   if(!DiscoSuficiente())\n      return false;\n   ResetLastError();\n   g_part",
            "   ResetLastError();\n   g_part",
            "AbrirHora abre una hora sin mirar el disco",
        ),
        (
            '      return Control(clave, IntegerToString(n), nota + ", no se pisa");\n'
            "   if(!DiscoSuficiente())\n",
            '      return Control(clave, IntegerToString(n), nota + ", no se pisa");\n'
            "   if(false)\n",
            "Reverificar abre una hora sin mirar el disco",
        ),
        ("#define MIN_DISCO_MB   2000", "#define MIN_DISCO_MB   20", "MIN_DISCO_MB no es 2000"),
        (
            "   long libre = TerminalInfoInteger(TERMINAL_DISK_SPACE);\n",
            "   long libre = MIN_DISCO_MB;\n",
            "DiscoSuficiente no mira TERMINAL_DISK_SPACE",
        ),
        # D5e: un lote lleno sin ticks nuevos que no duerme (el bucle de la 1.0)
        (
            "      if(n < LOTE_TICKS || procesados == 0)\n",
            "      if(n < LOTE_TICKS)\n",
            "no duerme",
        ),
        (
            "      if(n >= LOTE_TICKS && procesados == 0)\n",
            "      if(false)\n",
            "no para el bucle",
        ),
        # revisor, a1: el lote lleno sin ticks nuevos para ANTES de dormir (el orden del F1)
        (
            "      if(n < LOTE_TICKS || procesados == 0)\n         Sleep(PAUSA_MS);\n"
            "      // un lote entero sin ningun tick nuevo: el cursor no puede avanzar"
            " (todos del mismo\n"
            "      // milisegundo que el): tras dormir, se dice y se para,"
            " en vez de pedir lo mismo para siempre\n"
            "      if(n >= LOTE_TICKS && procesados == 0)\n        {\n",
            "      if(n >= LOTE_TICKS && procesados == 0)\n        {\n"
            '         Fallar("x");\n         break;\n        }\n'
            "      if(n < LOTE_TICKS || procesados == 0)\n         Sleep(PAUSA_MS);\n"
            "      if(false)\n        {\n",
            "no duerme",
        ),
        # revisor, b3: el cierre por reloj tambien con el lote lleno (poniendose al dia)
        (
            "HORA_ABIERTA && n < LOTE_TICKS && TimeCurrent()",
            "HORA_ABIERTA && TimeCurrent()",
            "se cierra por reloj con el lote lleno",
        ),
        # revisor, b5: un fallo en la cabecera que no impide borrar partes ni rehacer
        (
            '   if(g_fallo == "")\n      BorrarPartes();\n',
            "   BorrarPartes();\n",
            "no impide borrar partes",
        ),
        ('g_fallo == "" && h < ahora;', "h < ahora;", "no impide borrar partes"),
        # revisor, b7: la reverificacion entera sin tocar la hora en curso, y el disco mirado
        (
            "   datetime cursor = InicioDeLaHora((datetime)(g_ultimo / 1000));\n",
            "   datetime cursor = InicioDeLaHora(g_hora + HORA_S);\n",
            "ReverificarPendientes toca la hora en curso",
        ),
        (
            "   int n = -1;\n   error = 0;\n",
            "   int n = -1;\n   error = 0;\n   g_hora = hora;\n",
            "PedirHora toca la hora en curso",
        ),
        ("int PedirHora(", "int PedirHora2(", "no existe la funcion PedirHora"),
        (
            "   if(!DiscoSuficiente())\n      return false;\n   ResetLastError();\n   g_part",
            "   DiscoSuficiente();\n   ResetLastError();\n   g_part",
            "no se mira lo que devuelve",
        ),
        # D6: el nombre del control, otra vez de TimeCurrent
        (
            "   TimeToStruct(TimeTradeServer(), s);\n",
            "   TimeToStruct(TimeCurrent(), s);\n",
            "TimeTradeServer",
        ),
        # D7: la version de antes
        ('#property version   "1.10"', '#property version   "1.00"', "la version"),
        ('#define VERSION_SCRIPT "1.1"', '#define VERSION_SCRIPT "1.0"', "la version"),
    ],
)
def test_cada_regla_rompe_a_proposito(viejo: str, nuevo: str, esperado: str | None) -> None:
    src = _src()
    assert src.count(viejo) == 1, viejo
    malos = problemas(src.replace(viejo, nuevo))
    if esperado is None:
        assert malos == []
    else:
        assert any(esperado in m for m in malos), malos
