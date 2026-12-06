"""La capa de MT5 que nunca decide una operacion (ADR-0082; trabajo/ea-conexion, R6a.1), leida por
su texto: las pruebas estaticas de D4 (1), que corren en `make check` y en la CI de Linux sin
MetaTrader.

- D2e: ningun `.mq5` ni `.mqh` de la capa llama a una funcion del grupo de funciones de trading de
  la documentacion oficial de MQL5 (<https://www.mql5.com/en/docs/trading>, consultada el
  2026-10-19: las 33 de `FUNCIONES_DE_TRADING`), ni usa la clase `CTrade` ni incluye la carpeta
  `Trade\\` de la biblioteca estandar, salvo las de `LECTURA_PERMITIDA`, que en R6a.1 esta vacia.
  Niega por defecto: tambien las de lectura (PositionsTotal, HistorySelect...).
- D2a: la condicion de `NegarFueraDeDemo(modo)` es la de `tools/mql5/MedirDemoFTMO.mq5:759`, con el
  modo como argumento, y la funcion no hace nada mas.
- D2a y respuesta a la PARADA, punto 1: `OnInit` la llama lo primero, y si niega devuelve
  `INIT_FAILED`; y hay exactamente otra llamada, con el modo leido al conectar, cuyo bloque hace
  `ExpertRemove()`.
- D2g: en el codigo de la capa no hay cifras con decimales, ni nombres de instrumento ni de firma, y
  los `#define` son solo los del formato y la version (`DEFINES_PERMITIDOS`, mql5/JOURNAL.md). Desde
  R6a.2 (trabajo/capa-generada, D8), `Generado.mqh` puede llevarlos solo si es, byte a byte, lo que
  da `mql5bridge/generar_capa.py`, que el propio test regenera en memoria. Los enteros no se miran.
- D2b y D2c tras un cambio de simbolo: cada global del EA y de sus includes se pone a su valor
  inicial en `OnInit` o en una funcion a la que `OnInit` llame (`globales_sin_reiniciar`; el defecto
  medido en la demo del 2026-10-20, EA-CONEXION.md fase 3).

Cada comprobacion se rompe a proposito en los dos sentidos sobre fuentes de ejemplo; las mismas
comprobaciones se aplican a los ficheros reales de la capa (los tests `test_la_capa_*`).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from botsito.mql5bridge.generar_capa import generar

RAIZ = Path(__file__).resolve().parents[2]
PERFIL = "ftmo-2step-swing-100k"
# La capa: las grafias exactas, porque la CI es Linux (ERRORES-RECURRENTES.md).
CARPETAS_DE_LA_CAPA = ("mql5/Experts", "mql5/Include/Botsito", "mql5/Scripts")
MEDIR = RAIZ / "tools" / "mql5" / "MedirDemoFTMO.mq5"

FUNCIONES_DE_TRADING = (
    "OrderCalcMargin",
    "OrderCalcProfit",
    "OrderCheck",
    "OrderSend",
    "OrderSendAsync",
    "PositionsTotal",
    "PositionGetSymbol",
    "PositionSelect",
    "PositionSelectByTicket",
    "PositionGetDouble",
    "PositionGetInteger",
    "PositionGetString",
    "PositionGetTicket",
    "OrdersTotal",
    "OrderGetTicket",
    "OrderSelect",
    "OrderGetDouble",
    "OrderGetInteger",
    "OrderGetString",
    "HistorySelect",
    "HistorySelectByPosition",
    "HistoryOrderSelect",
    "HistoryOrdersTotal",
    "HistoryOrderGetTicket",
    "HistoryOrderGetDouble",
    "HistoryOrderGetInteger",
    "HistoryOrderGetString",
    "HistoryDealSelect",
    "HistoryDealsTotal",
    "HistoryDealGetTicket",
    "HistoryDealGetDouble",
    "HistoryDealGetInteger",
    "HistoryDealGetString",
)
LECTURA_PERMITIDA: frozenset[str] = frozenset()  # vacia en R6a.1 (D2e)
DEFINES_PERMITIDOS = frozenset({"VERSION_EA", "JOURNAL_VERSION", "LATIDO_SEG", "TOPE_SESIONES"})
TEXTOS_PROHIBIDOS = re.compile(r"\b(EURUSD|XAUUSD|NASDAQ|FTMO|FundedNext)\b")
LLAMADA = "NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE))"


# --- leer MQL5 sin compilarlo -------------------------------------------------------------------


def sin_comentarios(src: str) -> str:
    """Quita `// ...` y `/* ... */` sin tocar los textos entre comillas."""
    salida, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            salida.append(src[i : j + 1])
            i = j + 1
        elif src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 2
            salida.append(" ")
        else:
            salida.append(c)
            i += 1
    return "".join(salida)


def sin_textos(src: str) -> str:
    """Cada texto entre comillas (ya sin comentarios) pasa a `""`: lo que queda es codigo."""
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', src)


def compacto(src: str) -> str:
    """El codigo sin comentarios, sin textos y sin espacios en blanco."""
    return re.sub(r"\s+", "", sin_textos(sin_comentarios(src)))


def bloque(texto: str, inicio: int) -> str:
    """El contenido entre la primera `{` desde `inicio` y su `}`."""
    a = texto.index("{", inicio)
    nivel = 0
    for j in range(a, len(texto)):
        if texto[j] == "{":
            nivel += 1
        elif texto[j] == "}":
            nivel -= 1
            if nivel == 0:
                return texto[a + 1 : j]
    raise ValueError("llave sin cerrar")


# --- las comprobaciones ------------------------------------------------------------------------


def llamadas_de_trading(src: str) -> list[str]:
    """Las funciones de trading que llama `src`, `CTrade` y los `#include <Trade\\...>`."""
    codigo = sin_textos(sin_comentarios(src))
    prohibidas = [f for f in FUNCIONES_DE_TRADING if f not in LECTURA_PERMITIDA]
    halladas = re.findall(r"\b(" + "|".join(prohibidas) + r")\s*\(", codigo)
    halladas += re.findall(r"\bCTrade\b", codigo)
    halladas += re.findall(r"#include\s*[<\"]\s*Trade[\\/]", sin_comentarios(src))
    return halladas


def condicion_de_medir(src: str) -> str:
    """La condicion de la negativa de MedirDemoFTMO, con la lectura del modo como `<MODO>`."""
    linea = next(x for x in sin_comentarios(src).splitlines() if "ACCOUNT_TRADE_MODE_DEMO" in x)
    m = re.fullmatch(r"\s*if\((.*)\)\s*", linea)
    assert m is not None, linea
    return re.sub(r"\s+", "", m.group(1)).replace(
        "AccountInfoInteger(ACCOUNT_TRADE_MODE)", "<MODO>"
    )


def condicion_de_la_capa(src: str) -> str:
    """La condicion de `NegarFueraDeDemo(modo)`, con el parametro como `<MODO>`. La funcion tiene
    que ser exactamente `if(<condicion>) return true; return false;`."""
    c = compacto(src)
    m = re.search(r"boolNegarFueraDeDemo\((?:const)?long(\w+)\)\{", c)
    assert m is not None, "no hay bool NegarFueraDeDemo(const long modo)"
    cuerpo = bloque(c, m.start())
    f = re.fullmatch(r"if\((.*)\)(?:\{returntrue;\}|returntrue;)returnfalse;", cuerpo)
    assert f is not None, f"NegarFueraDeDemo hace algo mas que la condicion: {cuerpo}"
    return re.sub(rf"\b{m.group(1)}\b", "<MODO>", f.group(1))


def primera_de_oninit(src: str) -> str:
    """El bloque del `if` que abre `OnInit`, que tiene que ser la llamada a la negativa."""
    c = compacto(src)
    m = re.search(r"intOnInit\(\)\{", c)
    assert m is not None, "no hay int OnInit()"
    cuerpo = bloque(c, m.start())
    assert cuerpo.startswith(f"if({LLAMADA})"), f"OnInit no empieza por la negativa: {cuerpo[:80]}"
    return bloque(cuerpo, 0)


def bloques_de_la_negativa(src: str) -> list[str]:
    """El bloque de cada `if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))`, y falla si
    la funcion se llama de otra forma."""
    c = compacto(src)
    todas = [m.start() for m in re.finditer(r"(?<!bool)NegarFueraDeDemo\(", c)]
    con_if = [m.start() + 3 for m in re.finditer(re.escape(f"if({LLAMADA})"), c)]
    assert todas == con_if, f"NegarFueraDeDemo se llama fuera de if({LLAMADA})"
    return [bloque(c, p) for p in con_if]


def comprobar_negativa(src_ea: str, src_includes: str, src_medir: str) -> None:
    """D2a y el punto 1 de la respuesta: la condicion, lo primero de OnInit y la segunda llamada."""
    assert condicion_de_la_capa(src_includes) == condicion_de_medir(src_medir)
    primera = primera_de_oninit(src_ea)
    assert re.search(r"return\(?INIT_FAILED\)?;", primera), (
        "la negativa de OnInit no devuelve INIT_FAILED"
    )
    bloques = bloques_de_la_negativa(src_ea + "\n" + src_includes)
    assert len(bloques) == 2, f"{len(bloques)} llamadas a la negativa: tienen que ser dos"
    assert primera in bloques
    otra = bloques[1] if bloques[0] == primera else bloques[0]
    assert "ExpertRemove();" in otra, "la segunda llamada no hace ExpertRemove()"


TIPOS = r"(?:int|long|ulong|uint|short|ushort|char|uchar|bool|string|datetime|double|float|color)"


def globales(src: str) -> list[str]:
    """Las variables declaradas al principio de una linea (las globales, por el estilo de la
    capa)."""
    codigo = sin_textos(sin_comentarios(src))
    return re.findall(
        rf"^(?:static\s+)?{TIPOS}\s+(\w+)\s*(?:\[\w*\])?\s*(?:=[^;]*)?;", codigo, re.MULTILINE
    )


def cuerpo_de(src: str, funcion: str) -> str | None:
    """El cuerpo de la funcion `funcion` definida en `src` (su tipo en la columna 0, como en la
    capa), o None si no esta."""
    codigo = sin_textos(sin_comentarios(src))
    m = re.search(rf"^\w[\w ]*?\s+{funcion}\s*\([^;{{]*\)\s*\{{", codigo, re.MULTILINE)
    return None if m is None else bloque(codigo, m.start())


def sin_la_negativa(cuerpo: str) -> str:
    """El cuerpo de `OnInit` sin el `if` de la negativa con que empieza (con bloque o sin el)."""
    c = cuerpo.lstrip()
    if not c.startswith("if"):
        return cuerpo
    a = c.index("(")
    nivel = 0
    for j in range(a, len(c)):
        nivel += {"(": 1, ")": -1}.get(c[j], 0)
        if nivel == 0:
            break
    resto = c[j + 1 :].lstrip()
    if resto.startswith("{"):
        return resto[len(bloque(resto, 0)) + 2 :]
    return resto[resto.index(";") + 1 :]


def tramo_recto(cuerpo: str) -> str:
    """Lo que se ejecuta siempre: el cuerpo hasta el primer `if`, `else`, `return` o bucle."""
    m = re.search(r"\b(?:if|else|return|while|for|do|switch)\b", cuerpo)
    return cuerpo if m is None else cuerpo[: m.start()]


def globales_sin_reiniciar(src_ea: str, src_includes: str) -> list[str]:
    """Al cambiar el simbolo o el marco del grafico el EA no se recarga: el terminal llama a
    `OnDeinit` y a `OnInit`, pero «values of global variables and static variables are not reset»
    (<https://www.mql5.com/en/docs/runtime/running>, consultada el 2026-10-20). Medido en la demo
    del 2026-10-20 (EA-CONEXION.md, fase 3): una global que se quedo en `true` dejo dos arranques
    sin cuenta, reloj ni sesiones. Cada global tiene que asignarse en `OnInit` o en una funcion a
    la que `OnInit` llame directamente, y SIN CONDICION: solo cuenta el tramo recto de cada
    cuerpo, antes del primer `if`, `return` o bucle (en `OnInit`, despues de la negativa). La
    primera version
    contaba cualquier asignacion y no cazaba el defecto: el `g_cuenta_leida = true;` de
    `AlConectar`, detras de su `if`, pasaba por reinicio."""
    oninit = cuerpo_de(src_ea, "OnInit")
    assert oninit is not None, "no hay OnInit"
    cuerpos = [tramo_recto(sin_la_negativa(oninit))]
    for llamada in set(re.findall(r"\b(\w+)\s*\(", cuerpos[0])):
        for src in (src_ea, src_includes):
            cuerpo = cuerpo_de(src, llamada)
            if cuerpo is not None:
                cuerpos.append(tramo_recto(cuerpo))
    texto = "\n".join(cuerpos)
    asignadas = set(re.findall(r"\b(\w+)\s*=(?!=)", texto))
    asignadas |= set(re.findall(r"\bArray(?:Free|Resize)\(\s*(\w+)", texto))
    return [g for g in globales(src_ea) + globales(src_includes) if g not in asignadas]


def cifras_y_nombres(src: str) -> list[str]:
    """D2g: decimales, instrumentos o firmas en el codigo, y `#define` fuera de la lista. No mira
    los enteros (`int n = 32;` pasa): declarado en R6a.1 (a6) y en R6a.2 (D8)."""
    codigo = sin_comentarios(src)
    malos = re.findall(r"(?<![\w.])\d+\.\d*(?:[eE][-+]?\d+)?|(?<![\w.])\.\d+", sin_textos(codigo))
    malos += TEXTOS_PROHIBIDOS.findall(codigo)
    malos += [d for d in re.findall(r"#define\s+(\w+)", codigo) if d not in DEFINES_PERMITIDOS]
    return malos


def cifras_y_nombres_de_la_capa(capa: dict[str, str], generado: bytes) -> list[str]:
    """`cifras_y_nombres` de cada fichero de la capa, salvo `Generado.mqh` cuando sus bytes son
    EXACTAMENTE `generado` (lo que da el generador, regenerado por quien llama). Si difiere, se le
    aplica como a cualquier otro y ademas se dice (D8 de R6a.2; herencia a6 de EA-CONEXION.md)."""
    malos = []
    for nombre, texto in capa.items():
        if nombre == GENERADO:
            if texto.encode("utf-8") == generado:
                continue
            malos.append(f"{nombre}: no es lo que da el generador")
        malos += [f"{nombre}: {m}" for m in cifras_y_nombres(texto)]
    return malos


# --- fuentes de ejemplo -------------------------------------------------------------------------

INCLUDE_BUENO = """
// la negativa: misma condicion que MedirDemoFTMO.mq5:759
bool NegarFueraDeDemo(const long modo)
  {
   if((ENUM_ACCOUNT_TRADE_MODE)modo != ACCOUNT_TRADE_MODE_DEMO)
      return true;
   return false;
  }
"""
EA_BUENO = """
#define VERSION_EA "1.0"
#define LATIDO_SEG 60
int OnInit()
  {
   if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))
     {
      Print("no es DEMO"); // OrderSend( en un comentario no cuenta
      return(INIT_FAILED);
     }
   EventSetTimer(LATIDO_SEG);
   Print("OrderSend(\\"texto\\")");
   return(INIT_SUCCEEDED);
  }
void AlConectar()
  {
   if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))
     {
      Escribir("negativa");
      ExpertRemove();
      return;
     }
  }
"""
MEDIR_EJEMPLO = """
bool Comprobaciones(string &motivo)
  {
   if((ENUM_ACCOUNT_TRADE_MODE)AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO)
     {
      motivo = "la cuenta NO es DEMO";
      return false;
     }
   return true;
  }
"""


def test_la_lista_de_trading_es_la_de_la_documentacion() -> None:
    assert len(FUNCIONES_DE_TRADING) == len(set(FUNCIONES_DE_TRADING)) == 33
    assert not LECTURA_PERMITIDA


def test_trading_en_los_dos_sentidos() -> None:
    assert llamadas_de_trading(EA_BUENO + INCLUDE_BUENO) == []
    for malo in (
        "void F(){ MqlTradeRequest r; MqlTradeResult s; OrderSend(r, s); }",
        "void F(){ OrderSendAsync (r, s); }",
        "void F(){ int n = PositionsTotal(); }",
        "void F(){ HistorySelect(0, 1); }",
        "CTrade t;",
        "#include <Trade\\Trade.mqh>",
        '#include "Trade/Trade.mqh"',
    ):
        assert llamadas_de_trading(malo), malo
    for bueno in (
        "// OrderSend(r, s);",
        "/* CTrade t; */",
        'Print("OrderSend(");',
        "void MiOrderSendX(){}",
    ):
        assert llamadas_de_trading(bueno) == [], bueno


def test_la_condicion_de_medir_se_lee_del_fichero_real() -> None:
    real = condicion_de_medir(MEDIR.read_text(encoding="utf-8"))
    assert real == "(ENUM_ACCOUNT_TRADE_MODE)<MODO>!=ACCOUNT_TRADE_MODE_DEMO"
    assert real == condicion_de_medir(MEDIR_EJEMPLO)


def test_la_negativa_en_los_dos_sentidos() -> None:
    comprobar_negativa(EA_BUENO, INCLUDE_BUENO, MEDIR_EJEMPLO)
    rotos = {
        "otra condicion": (EA_BUENO, INCLUDE_BUENO.replace("!=", "=="), MEDIR_EJEMPLO),
        "sin el cast": (
            EA_BUENO,
            INCLUDE_BUENO.replace("(ENUM_ACCOUNT_TRADE_MODE)modo", "modo"),
            MEDIR_EJEMPLO,
        ),
        "otra cuenta": (EA_BUENO, INCLUDE_BUENO.replace("_DEMO", "_CONTEST"), MEDIR_EJEMPLO),
        "hace algo mas": (
            EA_BUENO,
            INCLUDE_BUENO.replace("return true;", "Print(1); return true;"),
            MEDIR_EJEMPLO,
        ),
        "no es lo primero": (
            EA_BUENO.replace("int OnInit()\n  {\n", "int OnInit()\n  {\n   Print(0);\n"),
            INCLUDE_BUENO,
            MEDIR_EJEMPLO,
        ),
        "no devuelve INIT_FAILED": (
            EA_BUENO.replace("return(INIT_FAILED);", "return(INIT_SUCCEEDED);", 1),
            INCLUDE_BUENO,
            MEDIR_EJEMPLO,
        ),
        "sin ExpertRemove": (EA_BUENO.replace("ExpertRemove();", ""), INCLUDE_BUENO, MEDIR_EJEMPLO),
        "sin la segunda": (EA_BUENO.split("void AlConectar()")[0], INCLUDE_BUENO, MEDIR_EJEMPLO),
        "una tercera": (
            EA_BUENO + f"void G(){{ if({LLAMADA}) {{ ExpertRemove(); }} }}",
            INCLUDE_BUENO,
            MEDIR_EJEMPLO,
        ),
        "con otro modo": (
            EA_BUENO.replace(LLAMADA, "NegarFueraDeDemo(ACCOUNT_TRADE_MODE_DEMO)", 1),
            INCLUDE_BUENO,
            MEDIR_EJEMPLO,
        ),
        "medir cambia": (EA_BUENO, INCLUDE_BUENO, MEDIR_EJEMPLO.replace("!=", ">")),
    }
    for motivo, (ea, inc, medir) in rotos.items():
        with pytest.raises(AssertionError):
            comprobar_negativa(ea, inc, medir)
            pytest.fail(f"no lo caza: {motivo}")  # pragma: no cover


def test_cifras_y_nombres_en_los_dos_sentidos() -> None:
    assert cifras_y_nombres(EA_BUENO + INCLUDE_BUENO) == []
    for malo in (
        "double lote = 0.01;",
        "double m = .5;",
        'string s = "EURUSD";',
        "#define MAGICO 57057000",
        '// nada\nstring f = "FTMO";',
    ):
        assert cifras_y_nombres(malo), malo
    for bueno in ("// EURUSD y 0.8 en un comentario", 'string v = "1.0";', "int n = 32;"):
        assert cifras_y_nombres(bueno) == [], bueno


GENERADO_EJEMPLO = b'const double P_X = 0.01;\nconst string P_S = "EURUSD";\n'


def test_lo_generado_se_exime_solo_si_es_identico_en_los_dos_sentidos() -> None:
    bueno = {EA: EA_BUENO, GENERADO: GENERADO_EJEMPLO.decode()}
    # identico a lo que da el generador: sus decimales y nombres no cuentan
    assert cifras_y_nombres_de_la_capa(bueno, GENERADO_EJEMPLO) == []
    # un byte distinto: no se exime, y lo dice
    otro = GENERADO_EJEMPLO.replace(b"0.01", b"0.02")
    malos = cifras_y_nombres_de_la_capa(bueno, otro)
    assert any("no es lo que da el generador" in m for m in malos)
    assert any("0.01" in m for m in malos) and any("EURUSD" in m for m in malos)
    # un decimal o un nombre en OTRO fichero no pasa aunque lo generado sea identico
    for malo in ("double lote = 0.01;", 'string f = "FTMO";'):
        con = {**bueno, "mql5/Include/Botsito/Capa/Otra.mqh": malo}
        assert cifras_y_nombres_de_la_capa(con, GENERADO_EJEMPLO) != [], malo
    # el mismo texto con otro nombre de fichero no se exime
    renombrado = {EA: EA_BUENO, "mql5/Include/Botsito/Capa/Copia.mqh": GENERADO_EJEMPLO.decode()}
    assert cifras_y_nombres_de_la_capa(renombrado, GENERADO_EJEMPLO) != []


EA_CON_GLOBALES = """
datetime g_ultimo = 0;
bool     g_leida = false;
int OnInit()
  {
   if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))
      return(INIT_FAILED);
   g_leida = false;
   g_ultimo = 0;
   string c = Abrir("x");
   Conectar();
   return(INIT_SUCCEEDED);
  }
void Conectar()
  {
   if(g_leida)
      return;
   g_leida = true;
  }
void Otra()
  {
   g_dia = "";
  }
"""
INCLUDE_CON_GLOBALES = """
string g_dia = "";
long   g_seq = 0;
uchar  g_buf[];
string Abrir(const string carpeta)
  {
   g_dia = "";
   g_seq = 0;
   ArrayFree(g_buf);
   g_buf[0] = 0;
   return "ninguna";
  }
"""


def test_las_globales_se_reinician_en_los_dos_sentidos() -> None:
    assert globales(EA_CON_GLOBALES) == ["g_ultimo", "g_leida"]
    assert globales(INCLUDE_CON_GLOBALES) == ["g_dia", "g_seq", "g_buf"]
    assert globales_sin_reiniciar(EA_CON_GLOBALES, INCLUDE_CON_GLOBALES) == []
    rotos = {
        "la del EA, sin reiniciar (el defecto del 2026-10-20)": (
            EA_CON_GLOBALES.replace("\n   g_leida = false;\n", "\n"),
            INCLUDE_CON_GLOBALES,
            ["g_leida"],
        ),
        "solo comparada, no asignada": (
            EA_CON_GLOBALES.replace(
                "\n   g_leida = false;\n", "\n   bool b = (g_leida == false);\n"
            ),
            INCLUDE_CON_GLOBALES,
            ["g_leida"],
        ),
        "OnInit no llama a la funcion que reinicia": (
            EA_CON_GLOBALES.replace('string c = Abrir("x");', ""),
            INCLUDE_CON_GLOBALES,
            ["g_dia", "g_seq", "g_buf"],
        ),
        "reiniciada solo en otra funcion": (
            EA_CON_GLOBALES,
            INCLUDE_CON_GLOBALES.replace('   g_dia = "";\n', ""),
            ["g_dia"],
        ),
        "reiniciada detras de un if": (
            EA_CON_GLOBALES.replace("int OnInit()", "void Q()\n  {\n  }\nint OnInit()").replace(
                "\n   g_leida = false;\n   g_ultimo = 0;\n",
                "\n   g_ultimo = 0;\n   if(Q())\n      g_leida = false;\n",
            ),
            INCLUDE_CON_GLOBALES,
            ["g_leida", "g_dia", "g_seq", "g_buf"],
        ),
        "una global nueva": (
            EA_CON_GLOBALES.replace("int OnInit()", "int g_nueva = 0;\nint OnInit()"),
            INCLUDE_CON_GLOBALES,
            ["g_nueva"],
        ),
    }
    for motivo, (ea, inc, esperadas) in rotos.items():
        assert globales_sin_reiniciar(ea, inc) == esperadas, motivo


def test_la_segunda_llamada_puede_ir_antes_en_el_fichero() -> None:
    oninit, resto = EA_BUENO.split("void AlConectar()")
    comprobar_negativa("void AlConectar()" + resto + oninit, INCLUDE_BUENO, MEDIR_EJEMPLO)


# --- la capa de verdad ---------------------------------------------------------------------------

EA = "mql5/Experts/Botsito.mq5"
GENERADO = "mql5/Include/Botsito/Capa/Generado.mqh"  # R6a.2: lo genera mql5bridge/generar_capa.py
LA_CAPA = {
    EA,
    GENERADO,
    "mql5/Include/Botsito/Capa/Cuenta.mqh",
    "mql5/Include/Botsito/Capa/Journal.mqh",
    "mql5/Include/Botsito/Capa/Reloj.mqh",
    "mql5/Include/Botsito/Capa/Sesiones.mqh",
    "mql5/Scripts/BotsitoPruebasCapa.mq5",
}


def _capa() -> dict[str, str]:
    ficheros = sorted(
        p
        for c in CARPETAS_DE_LA_CAPA
        for p in (RAIZ / c).rglob("*")
        if p.suffix.lower() in (".mq5", ".mqh")
    )
    return {p.relative_to(RAIZ).as_posix(): p.read_bytes().decode("utf-8") for p in ficheros}


def test_la_capa_son_los_ficheros_de_la_lista() -> None:
    """Si aparece otro fichero, este test lo nombra: las comprobaciones de abajo lo cubren igual,
    pero la lista se amplia a mano, para que nadie anada capa sin mirarla. (Hasta R6a.2 se llamaba
    `test_la_capa_son_los_ficheros_de_r6a1`; con `Generado.mqh` ya no lo son.)"""
    assert set(_capa()) == LA_CAPA


def test_la_capa_no_llama_a_ninguna_funcion_de_trading() -> None:
    for nombre, texto in _capa().items():
        assert llamadas_de_trading(texto) == [], nombre


def test_la_negativa_de_la_capa_es_la_de_medir_y_va_lo_primero() -> None:
    capa = _capa()
    includes = "\n".join(t for n, t in capa.items() if n.startswith("mql5/Include/"))
    comprobar_negativa(capa[EA], includes, MEDIR.read_text(encoding="utf-8"))


def test_el_ea_reinicia_sus_globales_en_oninit() -> None:
    capa = _capa()
    includes = "\n".join(t for n, t in capa.items() if n.startswith("mql5/Include/"))
    assert globales(capa[EA]), "el EA no declara globales: la comprobacion no comprobaria nada"
    assert globales_sin_reiniciar(capa[EA], includes) == []


def test_la_capa_no_lleva_decimales_ni_nombres_fuera_de_lo_generado() -> None:
    """D2g de R6a.1 y D8 de R6a.2. Hasta R6a.2 se llamaba
    `test_la_capa_no_lleva_cifras_ni_nombres_a_mano`, que prometia mas de lo que comprobaba (a6 del
    revisor de R6a.1): mira decimales, cinco nombres y los `#define`, NO los enteros. Lo generado
    puede llevar decimales y esos nombres solo si es, byte a byte, lo que da el generador hoy."""
    assert cifras_y_nombres_de_la_capa(_capa(), generar(RAIZ, PERFIL)) == []


def test_la_capa_es_utf8_sin_bom_y_lf() -> None:
    """MetaEditor lee UTF-8 sin BOM (medido, EA-CONEXION.md §0.a)."""
    for nombre in LA_CAPA:
        b = (RAIZ / nombre).read_bytes()
        assert not b.startswith(b"\xef\xbb\xbf") and b"\r" not in b, nombre


# --- R6a.8: la vela H4 en curso, y ninguna historia (trabajo/rejilla-h4-servidor) ----------------

# El grupo «Timeseries and Indicators Access» de la documentacion oficial de MQL5
# (<https://www.mql5.com/en/docs/series>, leida el 2026-12-05: las 32 de su tabla, en su orden).
FUNCIONES_DE_SERIES = (
    "SeriesInfoInteger",
    "Bars",
    "BarsCalculated",
    "IndicatorCreate",
    "IndicatorParameters",
    "IndicatorRelease",
    "CopyBuffer",
    "CopyRates",
    "CopySeries",
    "CopyTime",
    "CopyOpen",
    "CopyHigh",
    "CopyLow",
    "CopyClose",
    "CopyTickVolume",
    "CopyRealVolume",
    "CopySpread",
    "CopyTicks",
    "CopyTicksRange",
    "iBars",
    "iBarShift",
    "iClose",
    "iHigh",
    "iHighest",
    "iLow",
    "iLowest",
    "iOpen",
    "iTime",
    "iTickVolume",
    "iRealVolume",
    "iVolume",
    "iSpread",
)
# El grupo «Technical Indicators» (<https://www.mql5.com/en/docs/indicators>, leida el 2026-12-06:
# las 39 de su tabla, en su orden). Cada una crea un indicador sobre una serie y carga su historia
# (revisor de R6a.8, a1). IndicatorCreate, el camino universal, ya esta en la lista de arriba.
FUNCIONES_DE_INDICADORES = (
    "iAC",
    "iAD",
    "iADX",
    "iADXWilder",
    "iAlligator",
    "iAMA",
    "iAO",
    "iATR",
    "iBearsPower",
    "iBands",
    "iBullsPower",
    "iCCI",
    "iChaikin",
    "iCustom",
    "iDEMA",
    "iDeMarker",
    "iEnvelopes",
    "iForce",
    "iFractals",
    "iFrAMA",
    "iGator",
    "iIchimoku",
    "iBWMFI",
    "iMomentum",
    "iMFI",
    "iMA",
    "iOsMA",
    "iMACD",
    "iOBV",
    "iSAR",
    "iRSI",
    "iRVI",
    "iStdDev",
    "iStochastic",
    "iTEMA",
    "iTriX",
    "iWPR",
    "iVIDyA",
    "iVolumes",
)
# La unica peticion de series que la capa puede hacer (D2 del encargo de R6a.8): la hora de apertura
# de la vela H4 EN CURSO del simbolo del grafico. Indice 0: ninguna vela anterior, ninguna historia.
SERIE_PERMITIDA = "iTime(_Symbol,PERIOD_H4,0)"
SCRIPT = "mql5/Scripts/BotsitoPruebasCapa.mq5"


def peticiones_de_series(src: str) -> list[str]:
    """Cada llamada de `src` a una funcion de series o de indicadores, con sus argumentos y sin
    espacios. Una funcion aparte de `llamadas_de_trading`, que importan otros tests (herencia 2 del
    auditor de R6a.8)."""
    codigo = re.sub(r"\s+", "", sin_textos(sin_comentarios(src)))
    salida = []
    nombres = FUNCIONES_DE_SERIES + FUNCIONES_DE_INDICADORES
    for m in re.finditer(r"(?<![\w.])(" + "|".join(nombres) + r")\(", codigo):
        nivel, j = 0, m.end() - 1
        for j in range(m.end() - 1, len(codigo)):
            nivel += {"(": 1, ")": -1}.get(codigo[j], 0)
            if nivel == 0:
                break
        salida.append(codigo[m.start() : j + 1])
    return salida


def series_no_permitidas(src: str) -> list[str]:
    return [p for p in peticiones_de_series(src) if p != SERIE_PERMITIDA]


def test_la_lista_de_series_es_la_de_la_documentacion() -> None:
    assert len(FUNCIONES_DE_SERIES) == len(set(FUNCIONES_DE_SERIES)) == 32
    assert len(FUNCIONES_DE_INDICADORES) == len(set(FUNCIONES_DE_INDICADORES)) == 39
    assert not set(FUNCIONES_DE_SERIES) & set(FUNCIONES_DE_INDICADORES)


def test_las_series_en_los_dos_sentidos() -> None:
    assert series_no_permitidas("datetime a = iTime(_Symbol, PERIOD_H4, 0);") == []
    assert series_no_permitidas("datetime a = iTime( _Symbol ,PERIOD_H4 , 0 );") == []
    for malo in (
        "datetime a = iTime(_Symbol, PERIOD_H4, 1);",
        "datetime a = iTime(_Symbol, PERIOD_D1, 0);",
        'datetime a = iTime("EURUSD", PERIOD_H4, 0);',
        "datetime a = iTime(NULL, 0, 0);",
        "int n = CopyRates(_Symbol, PERIOD_M1, 0, 100, r);",
        "int n = CopyTime(_Symbol, PERIOD_H4, 0, 1, t);",
        "int n = Bars(_Symbol, PERIOD_H4);",
        "double c = iClose(_Symbol, PERIOD_H4, 0);",
        "int n = CopyTicksRange(_Symbol, t, 0, 1);",
        "int h = iMA(_Symbol, PERIOD_H4, 20, 0, MODE_SMA, PRICE_CLOSE);",
        'int h = iCustom(_Symbol, PERIOD_H4, "Examples\\\\ZigZag");',
        "int h = iVolumes(_Symbol, PERIOD_M1, VOLUME_TICK);",
    ):
        assert series_no_permitidas(malo), malo
    for bueno in (
        "// CopyRates(_Symbol, PERIOD_M1, 0, 100, r);",
        'Print("iTime(_Symbol, PERIOD_H4, 1)");',
        "void MiCopyRatesX(){}",
        "datetime t = TimeCurrent();",
    ):
        assert series_no_permitidas(bueno) == [], bueno


def test_la_capa_solo_pide_la_vela_h4_en_curso() -> None:
    """QUE NO ENTRA de R6a.8: ninguna historia. En el EA, una sola peticion, la de D2; el script de
    pruebas la lee una vez sin comparar (LECTURA); los includes, ninguna."""
    capa = _capa()
    for nombre, texto in capa.items():
        assert series_no_permitidas(texto) == [], nombre
    assert peticiones_de_series(capa[EA]) == [SERIE_PERMITIDA]
    assert peticiones_de_series(capa[SCRIPT]) == [SERIE_PERMITIDA]
    for nombre, texto in capa.items():
        if nombre.startswith("mql5/Include/"):
            assert peticiones_de_series(texto) == [], nombre


def _sin_espacios(src: str) -> str:
    """El codigo sin comentarios y sin espacios, CON los textos (para ver los nombres de evento)."""
    return re.sub(r"\s+", "", sin_comentarios(src))


def orden_de_la_vela_h4(src_ea: str) -> list[str]:
    """Lo que D2 pide del EA, leido en su texto; los incumplimientos, o []. No prueba que el EA haga
    eso en el terminal: eso solo lo ensena el journal de la demo."""
    malos = []
    c = _sin_espacios(src_ea)
    m = re.search(r"voidEscribirVelaH4\(constdatetimesrv,constdatetimegmt\)\{", c)
    if m is None:
        return ["no hay void EscribirVelaH4(const datetime srv, const datetime gmt)"]
    cuerpo = bloque(c, m.start())
    esperado = (
        "datetimeapertura=iTime(_Symbol,PERIOD_H4,0);"
        "if(!AperturaNueva(apertura,g_ultima_h4))return;"
        'JournalEscribir(srv,gmt,"vela_h4",DatosVelaH4(apertura));'
        "g_ultima_h4=apertura;"
    )
    if cuerpo != esperado:
        malos.append(f"EscribirVelaH4 no es la de D2: {cuerpo}")
    llamada = "EscribirVelaH4(srv,gmt);"
    if c.count(llamada) != 2 or c.count("EscribirVelaH4(") != 3:
        malos.append("EscribirVelaH4 no se llama exactamente en los dos sitios de D2")
    a = re.search(r"voidAlConectar\(\)\{", c)
    if a is None or not bloque(c, a.start()).endswith(
        'JournalEscribir(srv,gmt,"sesiones",LeerSesiones(_Symbol));' + llamada
    ):
        malos.append("en AlConectar no va al final, detras de sesiones")
    t = re.search(r"voidOnTimer\(\)\{", c)
    timer = "" if t is None else bloque(c, t.start())
    i_dia = timer.find('"cambio_de_dia"')
    i_vela = timer.find("if(g_cuenta_leida)" + llamada)
    i_latido = timer.find('"latido"')
    # revisor de R6a.8, a2: fuera del bloque del cambio de dia, o solo se escribiria al cambiarlo
    i_if = timer.find("if(CambioDeDia(")
    del_dia = "" if i_if < 0 else bloque(timer, i_if)
    if i_if < 0 or llamada in del_dia or not (0 <= i_dia < i_vela < i_latido):
        malos.append(
            "en OnTimer no va fuera del bloque del cambio de dia y detras de el, con la cuenta "
            "leida, antes del latido"
        )
    return malos


EA_CON_VELA = """
void AlConectar()
  {
   JournalEscribir(srv, gmt, "reloj", LeerReloj());
   JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));
   EscribirVelaH4(srv, gmt);
  }
void EscribirVelaH4(const datetime srv, const datetime gmt)
  {
   datetime apertura = iTime(_Symbol, PERIOD_H4, 0);
   if(!AperturaNueva(apertura, g_ultima_h4))
      return;
   JournalEscribir(srv, gmt, "vela_h4", DatosVelaH4(apertura));
   g_ultima_h4 = apertura;
  }
void OnTimer()
  {
   if(CambioDeDia(g_ultimo_srv, srv))
     {
      JournalEscribir(srv, gmt, "cambio_de_dia", DatosCambioDeDia(g_ultimo_srv, srv));
      JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));
     }
   g_ultimo_srv = srv;
   if(g_cuenta_leida)
      EscribirVelaH4(srv, gmt);
   JournalEscribir(srv, gmt, "latido", DatosLatido(true, TimeCurrent()));
   AlConectar();
  }
"""


def test_el_orden_de_d2_en_los_dos_sentidos() -> None:
    assert orden_de_la_vela_h4(EA_CON_VELA) == []
    rotos = {
        "sin la condicion de la cuenta": EA_CON_VELA.replace(
            "   if(g_cuenta_leida)\n      EscribirVelaH4", "   EscribirVelaH4"
        ),
        "detras del latido": EA_CON_VELA.replace(
            "   if(g_cuenta_leida)\n      EscribirVelaH4(srv, gmt);\n", ""
        ).replace(
            "   AlConectar();\n  }\n",
            "   if(g_cuenta_leida)\n      EscribirVelaH4(srv, gmt);\n   AlConectar();\n  }\n",
        ),
        "antes de sesiones en AlConectar": EA_CON_VELA.replace(
            '   JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));\n'
            "   EscribirVelaH4(srv, gmt);\n",
            "   EscribirVelaH4(srv, gmt);\n"
            '   JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));\n',
        ),
        "sin recordar la apertura": EA_CON_VELA.replace("   g_ultima_h4 = apertura;\n", ""),
        "otra vela": EA_CON_VELA.replace("PERIOD_H4, 0)", "PERIOD_H4, 1)"),
        "sin la comprobacion": EA_CON_VELA.replace(
            "   if(!AperturaNueva(apertura, g_ultima_h4))\n      return;\n", ""
        ),
        "un tercer sitio": EA_CON_VELA.replace("void OnTick()", "")
        + "void OnTick()\n  {\n   EscribirVelaH4(srv, gmt);\n  }\n",
        # revisor de R6a.8, a2: dentro del bloque, solo escribiria la vela al cambiar de dia
        "dentro del bloque del cambio de dia": EA_CON_VELA.replace(
            '      JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));\n'
            "     }\n"
            "   g_ultimo_srv = srv;\n"
            "   if(g_cuenta_leida)\n"
            "      EscribirVelaH4(srv, gmt);\n",
            '      JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));\n'
            "      if(g_cuenta_leida)\n"
            "         EscribirVelaH4(srv, gmt);\n"
            "     }\n"
            "   g_ultimo_srv = srv;\n",
        ),
    }
    for motivo, src in rotos.items():
        assert orden_de_la_vela_h4(src) != [], motivo


def test_el_ea_escribe_la_vela_h4_donde_dice_d2() -> None:
    assert orden_de_la_vela_h4(_capa()[EA]) == []
