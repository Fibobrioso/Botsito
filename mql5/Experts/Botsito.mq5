//+------------------------------------------------------------------+
//| Botsito.mq5 - el EA de la capa de MT5 que nunca decide una       |
//| operacion (ADR-0082). R6a.1, rama trabajo/ea-conexion:           |
//| se niega fuera de DEMO, lee el reloj del servidor, la cuenta y   |
//| las sesiones del simbolo del grafico, y lo escribe en el journal |
//| (mql5/JOURNAL.md). Desde R6a.2 (trabajo/capa-generada, 1.1), el  |
//| journal es v2 y cada linea lleva el CAPA_HASH de Generado.mqh.   |
//| Desde R6a.8 (trabajo/rejilla-h4-servidor, 1.2), el journal es v3:|
//| ademas, la hora de apertura de la vela H4 en curso del servidor  |
//| (vela_h4), para medir la rejilla H4 real (ADR-0027 §4).          |
//|                                                                  |
//| NUNCA envia, modifica ni cancela una orden ni cierra una         |
//| posicion: no llama a ninguna funcion de trading                  |
//| (tests/contract/test_capa_mt5.py). Ni login ni dinero en el      |
//| journal. Ninguna cifra de firma, broker, instrumento ni          |
//| ejecucion a mano: llegan generadas en Generado.mqh (ADR-0082 D5).|
//| Ninguna historia: de las series solo pide la vela H4 en curso.   |
//+------------------------------------------------------------------+
#property copyright "Bot v3"
#property version   "1.20"
#property description "Capa de MT5 (R6a.8): conexion, reloj del servidor, sesiones del simbolo, apertura de la vela H4 del servidor y journal v3 con el capa_hash. No opera."

#define VERSION_EA "1.2"
#define LATIDO_SEG 60

#include <Botsito/Capa/Generado.mqh>
#include <Botsito/Capa/Journal.mqh>
#include <Botsito/Capa/Cuenta.mqh>
#include <Botsito/Capa/Reloj.mqh>
#include <Botsito/Capa/Sesiones.mqh>

datetime g_ultimo_srv = 0;
bool     g_cuenta_leida = false;
datetime g_ultima_h4 = 0;

// R6a.8 (D2 del encargo de trabajo/rejilla-h4-servidor): la apertura de la vela H4 en curso del
// servidor, si es nueva. iTime devuelve «the opening time of the bar (indicated by the 'shift'
// parameter) on the corresponding chart or 0 in case of an error» (documentacion de MQL5,
// series/itime). Indice 0: solo la vela en curso, ninguna historia. Si da 0 o la misma que la ultima
// escrita, no escribe; si no, la escribe y la recuerda. g_ultima_h4 vuelve a 0 en cada OnInit: tras
// cada arranque se repite la apertura de la vela en curso (mql5/JOURNAL.md).
void EscribirVelaH4(const datetime srv, const datetime gmt)
  {
   datetime apertura = iTime(_Symbol, PERIOD_H4, 0);
   if(!AperturaNueva(apertura, g_ultima_h4))
      return;
   JournalEscribir(srv, gmt, "vela_h4", DatosVelaH4(apertura));
   g_ultima_h4 = apertura;
  }

// Al conectar (la primera vez tras arrancar): la negativa otra vez, con el modo leido conectado, y
// la cuenta, el reloj, las sesiones y la vela H4. Antes de conectar, las propiedades de la cuenta
// pueden leerse 0 sin error, y 0 es DEMO (EA-CONEXION.md 0.b).
void AlConectar()
  {
   if(g_cuenta_leida || !TerminalInfoInteger(TERMINAL_CONNECTED))
      return;
   g_cuenta_leida = true;
   datetime srv = TimeTradeServer();
   datetime gmt = TimeGMT();
   JournalEscribir(srv, gmt, "cuenta", LeerCuenta());
   if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))
     {
      JournalEscribir(srv, gmt, "negativa",
                      DatosNegativa(EnumToString((ENUM_ACCOUNT_TRADE_MODE)AccountInfoInteger(ACCOUNT_TRADE_MODE)),
                                    "la cuenta NO es DEMO al conectar: el EA se quita"));
      Print("Botsito: la cuenta NO es DEMO: el EA se quita");
      ExpertRemove();
      return;
     }
   JournalEscribir(srv, gmt, "reloj", LeerReloj());
   JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));
   EscribirVelaH4(srv, gmt);
  }

int OnInit()
  {
   if(NegarFueraDeDemo(AccountInfoInteger(ACCOUNT_TRADE_MODE)))
     {
      Print("Botsito: la cuenta NO es DEMO: el EA no hace nada");
      return(INIT_FAILED);
     }
   // Al cambiar el simbolo o el marco del grafico el EA no se recarga: OnDeinit y OnInit, pero «values
   // of global variables and static variables are not reset» (docs/runtime/running). Cada global del
   // EA se pone aqui a su valor inicial; las del journal, en JournalAbrir. Medido en la demo del
   // 2026-10-20: sin esto, el arranque tras un cambio de simbolo no leia cuenta, reloj ni sesiones.
   g_cuenta_leida = false;
   g_ultimo_srv = 0;
   g_ultima_h4 = 0;
   string cadena = JournalAbrir("Botsito", CAPA_HASH);
   datetime srv = TimeTradeServer();
   JournalEscribir(srv, TimeGMT(), "arranque",
                   DatosArranque(VERSION_EA, TerminalInfoInteger(TERMINAL_BUILD), _Symbol,
                                 TerminalInfoInteger(TERMINAL_CONNECTED) != 0, cadena));
   g_ultimo_srv = srv;
   EventSetTimer(LATIDO_SEG);
   AlConectar();
   return(INIT_SUCCEEDED);
  }

void OnTimer()
  {
   datetime srv = TimeTradeServer();
   datetime gmt = TimeGMT();
   if(CambioDeDia(g_ultimo_srv, srv))
     {
      JournalEscribir(srv, gmt, "cambio_de_dia", DatosCambioDeDia(g_ultimo_srv, srv));
      JournalEscribir(srv, gmt, "sesiones", LeerSesiones(_Symbol));
     }
   g_ultimo_srv = srv;
   // R6a.8 (D2): con la cuenta ya leida, tras el cambio de dia y antes del latido
   if(g_cuenta_leida)
      EscribirVelaH4(srv, gmt);
   JournalEscribir(srv, gmt, "latido", DatosLatido(TerminalInfoInteger(TERMINAL_CONNECTED) != 0, TimeCurrent()));
   AlConectar();
  }

void OnTick()
  {
   AlConectar();
  }

void OnDeinit(const int reason)
  {
   EventKillTimer();
   JournalEscribir(TimeTradeServer(), TimeGMT(), "fin", DatosFin(reason));
   JournalCerrar();
  }
//+------------------------------------------------------------------+
