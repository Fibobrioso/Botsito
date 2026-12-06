//+------------------------------------------------------------------+
//| BotsitoPruebasCapa.mq5 - las pruebas dinamicas de la capa de MT5 |
//| (D4 (2) de trabajo/ea-conexion, R6a.1; v2 en R6a.2,              |
//| trabajo/capa-generada; v3 en R6a.8, trabajo/rejilla-h4-servidor).|
//| No opera.                                                        |
//|                                                                  |
//| Con los mismos include que el EA:                                |
//| - la negativa con DEMO, CONTEST y REAL;                          |
//| - el escritor del journal: escribe en MQL5\Files\Botsito\pruebas\|
//|   las cadenas de tests/golden/journal_v3/ (continua: un reinicio |
//|   que sigue la cadena y un cambio de dia; rota: tras una ultima  |
//|   linea truncada), con el capa_hash FIJO de prueba y sus lineas  |
//|   vela_h4, que se comparan byte a byte con el golden fuera de MT5|
//|   (src/botsito/mql5bridge/compilar.py);                          |
//| - aparte, fuera del golden, pruebas\capa\capa_hash.jsonl: una    |
//|   linea v3 de JournalLinea con el CAPA_HASH REAL de Generado.mqh,|
//|   que compilar.py compara con el recalculado desde el repo;      |
//| - el cambio de dia con fechas inyectadas;                        |
//| - la decision y los datos de vela_h4 con horas inyectadas (las   |
//|   funciones de Reloj.mqh que usa el EA; no el EA);               |
//| - el SHA-256 y el texto JSON;                                    |
//| - y, sin comparar, la lectura real de la cuenta, el reloj, las   |
//|   sesiones y la apertura de la vela H4 en curso del simbolo del  |
//|   grafico.                                                       |
//| Resultado: MQL5\Files\Botsito\pruebas\resultado.txt, una linea   |
//| OK|... o FALLO|... por prueba y un RESUMEN al final.             |
//+------------------------------------------------------------------+
#property copyright "Bot v3"
#property version   "1.20"
#property description "Pruebas dinamicas de la capa de MT5 (R6a.8, journal v3). No opera."

#include <Botsito/Capa/Generado.mqh>
#include <Botsito/Capa/Journal.mqh>
#include <Botsito/Capa/Cuenta.mqh>
#include <Botsito/Capa/Reloj.mqh>
#include <Botsito/Capa/Sesiones.mqh>

int g_res = INVALID_HANDLE;
int g_ok = 0;
int g_fallos = 0;

void Resultado(const string s)
  {
   uchar b[];
   Utf8(s + "\n", b);
   FileWriteArray(g_res, b);
   FileFlush(g_res);
  }

void Comprobar(const bool ok, const string nombre, const string detalle = "")
  {
   if(ok)
      g_ok++;
   else
      g_fallos++;
   Resultado((ok ? "OK|" : "FALLO|") + nombre + (StringLen(detalle) > 0 ? "|" + detalle : ""));
  }

void Borrar(const string carpeta, const string nombre)
  {
   FileDelete(carpeta + "\\" + nombre);
  }

datetime T(const string texto)
  {
   return StringToTime(texto);
  }

//--- los casos del golden (docs/validation/anexos/EA-CONEXION/fase1/generar_golden.py, el v2 de
//--- docs/validation/anexos/CAPA-GENERADA/fase1/generar_golden_v2.py y el v3 de
//--- docs/validation/anexos/REJILLA-H4/fase2/generar_golden_v3.py) -----------------------------

// El capa_hash FIJO del golden v2 y v3: no es el de Generado.mqh, para que el golden no cambie al
// regenerar (respuesta del consultor a la PARADA de R6a.2, punto 6).
string CapaHashPrueba()
  {
   string r = "";
   for(int i = 0; i < 4; i++)
      r += "0123456789abcdef";
   return r;
  }

string Servidor()
  {
   return "Servidor \"Prueba\" " + ShortToString(241) + "\\" + ShortToString(252);
  }

string ArranqueGolden(const string cadena, const bool conectado)
  {
   return DatosArranque("1.0", 6230, "XYZ.prueba", conectado, cadena);
  }

string CuentaGolden(const string trade_mode)
  {
   return DatosCuenta(trade_mode, "ACCOUNT_MARGIN_MODE_RETAIL_HEDGING", Servidor(), true);
  }

string RelojGolden()
  {
   return DatosReloj(T("2026.10.26 23:51:58"), T("2026.10.26 23:52:00"), T("2026.10.26 21:52:00"),
                     T("2026.10.26 16:52:00"), 18000, 0);
  }

string SesionesGolden()
  {
   string trade[7], quote[7];
   for(int d = 0; d < 7; d++)
     {
      trade[d] = (d >= 1 && d <= 5) ? "[300,86100]" : "";
      quote[d] = trade[d];
     }
   quote[1] = "[0,3600],[3660,86340]";
   return DatosSesiones(JsonSemana(trade), JsonSemana(quote), false);
  }

void E(const string srv, const string gmt, const string ev, const string datos)
  {
   JournalEscribir(T(srv), T(gmt), ev, datos);
  }

void Continua()
  {
   string c = "Botsito\\pruebas\\continua";
   Borrar(c, "journal_20261026.jsonl");
   Borrar(c, "journal_20261027.jsonl");
   string cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "ninguna", "continua: sin journal anterior, cadena ninguna", cadena);
   E("2026.10.26 23:50:00", "2026.10.26 21:50:00", "arranque", ArranqueGolden(cadena, false));
   E("2026.10.26 23:51:00", "2026.10.26 21:51:00", "latido", DatosLatido(false, T("2026.10.23 23:54:59")));
   E("2026.10.26 23:52:00", "2026.10.26 21:52:00", "cuenta", CuentaGolden("ACCOUNT_TRADE_MODE_DEMO"));
   E("2026.10.26 23:52:00", "2026.10.26 21:52:00", "reloj", RelojGolden());
   E("2026.10.26 23:52:00", "2026.10.26 21:52:00", "sesiones", SesionesGolden());
   // v3: la vela H4 detras de sesiones, como al final de AlConectar (D2 de R6a.8)
   E("2026.10.26 23:52:00", "2026.10.26 21:52:00", "vela_h4", DatosVelaH4(T("2026.10.26 20:00:00")));
   E("2026.10.26 23:53:00", "2026.10.26 21:53:00", "latido", DatosLatido(true, T("2026.10.26 23:52:59")));
   E("2026.10.26 23:54:00", "2026.10.26 21:54:00", "fin", DatosFin(REASON_REMOVE));
   JournalCerrar();
   // el reinicio: la cadena sigue en el mismo fichero
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "sigue", "continua: tras el reinicio, cadena sigue", cadena);
   Comprobar(g_journal_seq == 8, "continua: el seq sigue en 8", JEntero(g_journal_seq));
   E("2026.10.26 23:56:00", "2026.10.26 21:56:00", "arranque", ArranqueGolden(cadena, true));
   E("2026.10.26 23:56:00", "2026.10.26 21:56:00", "cuenta", CuentaGolden("ACCOUNT_TRADE_MODE_DEMO"));
   // v3: tras el arranque se repite la apertura de la vela en curso (D2 de R6a.8)
   E("2026.10.26 23:56:00", "2026.10.26 21:56:00", "vela_h4", DatosVelaH4(T("2026.10.26 20:00:00")));
   E("2026.10.26 23:59:00", "2026.10.26 21:59:00", "latido", DatosLatido(true, T("2026.10.26 23:58:59")));
   // el cambio de dia: otro fichero, la misma cadena
   E("2026.10.27 00:00:00", "2026.10.26 22:00:00", "cambio_de_dia",
     DatosCambioDeDia(T("2026.10.26 23:59:00"), T("2026.10.27 00:00:00")));
   E("2026.10.27 00:00:00", "2026.10.26 22:00:00", "sesiones", SesionesGolden());
   // v3: la vela nueva tras cambio_de_dia y sesiones, como en OnTimer (D2 de R6a.8)
   E("2026.10.27 00:00:00", "2026.10.26 22:00:00", "vela_h4", DatosVelaH4(T("2026.10.27 00:00:00")));
   E("2026.10.27 00:01:00", "2026.10.26 22:01:00", "fin", DatosFin(REASON_PROGRAM));
   JournalCerrar();
  }

void Rota()
  {
   string c = "Botsito\\pruebas\\rota";
   Borrar(c, "journal_20261027.jsonl");
   Borrar(c, "journal_20261028.jsonl");
   // sin journal: ninguna; con una ultima linea sin LF o que no es del formato: rota
   string cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "ninguna", "rota: carpeta vacia, cadena ninguna", cadena);
   JournalCerrar();
   string v = "{\"v\":" + JEntero(JOURNAL_VERSION) + ",\"seq\":5,";
   int h = FileOpen(c + "\\journal_20261027.jsonl", FILE_WRITE | FILE_BIN);
   uchar b[];
   Utf8(v + "\"srv\":\"2026-10-27T", b);
   FileWriteArray(h, b);
   FileClose(h);
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "rota", "rota: ultima linea sin LF, cadena rota", cadena);
   JournalCerrar();
   // en los dos sentidos: la misma ultima linea sigue en la version vigente (v3) y es rota en v1 y
   // en v2 (no hay cadena mixta; por eso DEMO-FTMO.md manda apartar los journals sueltos)
   h = FileOpen(c + "\\journal_20261027.jsonl", FILE_WRITE | FILE_BIN);
   Utf8(v + "\"prev\":\"" + Genesis() + "\"}\n", b);
   FileWriteArray(h, b);
   FileClose(h);
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "sigue" && g_journal_seq == 5, "rota: una ultima linea v3 sigue", cadena);
   JournalCerrar();
   h = FileOpen(c + "\\journal_20261027.jsonl", FILE_WRITE | FILE_BIN);
   Utf8("{\"v\":1,\"seq\":5,\"prev\":\"" + Genesis() + "\"}\n", b);
   FileWriteArray(h, b);
   FileClose(h);
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "rota", "rota: una ultima linea v1 no sigue en v3, cadena rota", cadena);
   JournalCerrar();
   h = FileOpen(c + "\\journal_20261027.jsonl", FILE_WRITE | FILE_BIN);
   Utf8("{\"v\":2,\"seq\":5,\"prev\":\"" + Genesis() + "\"}\n", b);
   FileWriteArray(h, b);
   FileClose(h);
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "rota", "rota: una ultima linea v2 no sigue en v3, cadena rota", cadena);
   JournalCerrar();
   h = FileOpen(c + "\\journal_20261027.jsonl", FILE_WRITE | FILE_BIN);
   Utf8(v + "\"prev\":\"no-es-hex\"}\n", b);
   FileWriteArray(h, b);
   FileClose(h);
   cadena = JournalAbrir(c, CapaHashPrueba());
   Comprobar(cadena == "rota", "rota: ultima linea fuera del formato, cadena rota", cadena);
   Comprobar(g_journal_seq == 0, "rota: la cadena nueva empieza en 0", JEntero(g_journal_seq));
   string motivo = "la cuenta NO es DEMO: \"el EA\" se quita\ty no hace nada\n" + ShortToString(1);
   E("2026.10.28 09:00:00", "2026.10.28 07:00:00", "arranque", ArranqueGolden(cadena, true));
   E("2026.10.28 09:00:00", "2026.10.28 07:00:00", "cuenta", CuentaGolden("ACCOUNT_TRADE_MODE_REAL"));
   E("2026.10.28 09:00:00", "2026.10.28 07:00:00", "negativa", DatosNegativa("ACCOUNT_TRADE_MODE_REAL", motivo));
   // v3: una vela_h4 en esta cadena porque D3 de R6a.8 pide una en cada una. NO es el orden del EA:
   // tras una negativa el EA se quita y no la escribe. El golden prueba los bytes del escritor.
   E("2026.10.28 09:00:00", "2026.10.28 07:00:00", "vela_h4", DatosVelaH4(T("2026.10.28 08:00:00")));
   E("2026.10.28 09:00:01", "2026.10.28 07:00:01", "fin", DatosFin(REASON_REMOVE));
   JournalCerrar();
  }

// Aparte del golden: una linea de JournalLinea (v3 desde R6a.8) con el CAPA_HASH real de
// Generado.mqh, que compilar.py valida y compara con el recalculado desde el Generado.mqh del repo
// (punto 6).
void Capa()
  {
   Comprobar(EsHex64(CAPA_HASH), "capa: CAPA_HASH de Generado.mqh son 64 hexadecimales", CAPA_HASH);
   Comprobar(CAPA_HASH != CapaHashPrueba(), "capa: CAPA_HASH no es el fijo de prueba");
   string f = "Botsito\\pruebas\\capa\\capa_hash.jsonl";
   FileDelete(f);
   uchar b[];
   Utf8(JournalLinea(1, T("2026.10.28 09:00:00"), T("2026.10.28 07:00:00"), "arranque",
                     ArranqueGolden("ninguna", true), CAPA_HASH, Genesis()) + "\n", b);
   int h = FileOpen(f, FILE_WRITE | FILE_BIN);
   bool ok = h != INVALID_HANDLE && FileWriteArray(h, b) == (uint)ArraySize(b);
   if(h != INVALID_HANDLE)
      FileClose(h);
   Comprobar(ok, "capa: capa_hash.jsonl escrito");
  }

//--- el resto ---------------------------------------------------------------------------------

void Negativa()
  {
   Comprobar(!NegarFueraDeDemo(ACCOUNT_TRADE_MODE_DEMO), "negativa: DEMO pasa");
   Comprobar(NegarFueraDeDemo(ACCOUNT_TRADE_MODE_CONTEST), "negativa: CONTEST se niega");
   Comprobar(NegarFueraDeDemo(ACCOUNT_TRADE_MODE_REAL), "negativa: REAL se niega");
  }

void CambioDeDiaInyectado()
  {
   Comprobar(CambioDeDia(T("2026.10.26 23:59:00"), T("2026.10.27 00:00:00")), "dia: 23:59 -> 00:00 cambia");
   Comprobar(!CambioDeDia(T("2026.10.26 00:00:00"), T("2026.10.26 23:59:59")), "dia: el mismo dia no cambia");
   Comprobar(CambioDeDia(T("2026.12.31 23:59:00"), T("2027.01.01 00:00:00")), "dia: cambio de anio");
   Comprobar(!CambioDeDia(0, T("2026.10.26 23:59:00")), "dia: sin dia anterior no cambia");
   Comprobar(DatosCambioDeDia(T("2026.10.26 23:59:00"), T("2026.10.27 00:00:00")) ==
             "{\"dia_anterior\":\"2026-10-26\",\"dia_nuevo\":\"2026-10-27\"}", "dia: los datos del cambio");
  }

// R6a.8 (D2): la decision y los datos de vela_h4, con horas inyectadas. Son las funciones de
// Reloj.mqh que usa el EA; el orden en que el EA las llama solo lo ensena el journal de la demo.
void VelaH4()
  {
   Comprobar(DatosVelaH4(T("2026.10.26 20:00:00")) == "{\"apertura\":\"2026-10-26T20:00:00\"}",
             "vela_h4: los datos de la apertura");
   Comprobar(!AperturaNueva(0, 0), "vela_h4: iTime da 0 (error): no se escribe");
   Comprobar(!AperturaNueva(0, T("2026.10.26 20:00:00")), "vela_h4: iTime da 0 tras una apertura: no se escribe");
   Comprobar(AperturaNueva(T("2026.10.26 20:00:00"), 0), "vela_h4: la primera apertura tras arrancar se escribe");
   Comprobar(!AperturaNueva(T("2026.10.26 20:00:00"), T("2026.10.26 20:00:00")),
             "vela_h4: la misma apertura no se repite");
   Comprobar(AperturaNueva(T("2026.10.27 00:00:00"), T("2026.10.26 20:00:00")), "vela_h4: una apertura nueva se escribe");
  }

void HashYTexto()
  {
   uchar b[];
   Utf8("abc", b);
   Comprobar(Sha256Hex(b) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256: abc");
   ArrayResize(b, 0);
   Comprobar(Sha256Hex(b) == "", "sha256: vacio falla y devuelve texto vacio");
   Comprobar(JTexto("a\"b\\c\n" + ShortToString(31) + ShortToString(127)) ==
             "\"a\\\"b\\\\c\\n\\u001f" + ShortToString(127) + "\"", "json: escapes");
  }

// Espera a estar conectado (como mucho un minuto) y unos segundos mas: antes de conectar, la
// cuenta se lee con ceros (EA-CONEXION.md 0.b).
void LecturaReal()
  {
   Resultado("LECTURA|conectado_al_empezar=" + JLogico(TerminalInfoInteger(TERMINAL_CONNECTED) != 0));
   uint t0 = GetTickCount();
   while(!TerminalInfoInteger(TERMINAL_CONNECTED) && GetTickCount() - t0 < 60000 && !IsStopped())
      Sleep(250);
   Sleep(3000);
   Resultado("LECTURA|conectado=" + JLogico(TerminalInfoInteger(TERMINAL_CONNECTED) != 0));
   Resultado("LECTURA|cuenta=" + LeerCuenta());
   Resultado("LECTURA|reloj=" + LeerReloj());
   Resultado("LECTURA|sesiones=" + LeerSesiones(_Symbol));
   // R6a.8: la misma peticion que el EA (solo la vela en curso), sin comparar nada
   Resultado("LECTURA|vela_h4=" + DatosVelaH4(iTime(_Symbol, PERIOD_H4, 0)));
  }

void OnStart()
  {
   g_res = FileOpen("Botsito\\pruebas\\resultado.txt", FILE_WRITE | FILE_BIN);
   if(g_res == INVALID_HANDLE)
     {
      Print("BotsitoPruebasCapa: no se pudo abrir resultado.txt (error ", GetLastError(), ")");
      return;
     }
   Resultado("PRUEBAS|BotsitoPruebasCapa|build=" + JEntero(TerminalInfoInteger(TERMINAL_BUILD)));
   Negativa();
   CambioDeDiaInyectado();
   VelaH4();
   HashYTexto();
   Continua();
   Rota();
   Capa();
   LecturaReal();
   Resultado("RESUMEN|ok=" + JEntero(g_ok) + "|fallos=" + JEntero(g_fallos));
   FileClose(g_res);
  }
//+------------------------------------------------------------------+
