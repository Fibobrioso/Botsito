//+------------------------------------------------------------------+
//| GrabarTicksFTMO.mq5                                              |
//| Bot v3 - rama trabajo/f17-ordenes (2026-11-26); version 1.1 en   |
//| trabajo/grabador-sin-bucle (2026-12-07)                          |
//|                                                                  |
//| F17, el grabador (ADR-0099 §5): graba los ticks de EURUSD del    |
//| servidor de la demo de FTMO (time_msc, bid, ask, flags), un CSV  |
//| por hora del servidor, F17G_<AAAA-MM-DD>_<HH>.csv en MQL5/Files, |
//| escrito de forma atomica (se escribe en .part y se renombra al   |
//| cerrar la hora). Lo lee scripts/leer_ordenes_f17.py (grabador).  |
//| Instrucciones: docs/runbooks/F17-ORDENES.md.                     |
//|                                                                  |
//| SOLO LEE (tests/contract/test_grabar_ticks_ftmo.py):             |
//| - no llama a ninguna funcion de trading ni de ordenes;           |
//| - se niega a correr si la cuenta no es DEMO, con la condicion    |
//|   de MedirDemoFTMO.mq5:759; solo EURUSD;                         |
//| - la primera vez empieza al inicio de la hora en que se lanza,   |
//|   nunca en «el primer tick disponible»; al relanzarlo, rehace    |
//|   desde la hora siguiente al ultimo CSV entero, del servidor.    |
//|                                                                  |
//| 1.1 (docs/validation/GRABADOR-SIN-BUCLE.md): el cursor avanza    |
//| con cada tick, se escriba o no; los ticks tarde se cuentan, una  |
//| linea por hora; toda hora cerrada por reloj o saltada se         |
//| reverifica una vez contra el servidor; todo fallo de escritura o |
//| de apertura detiene el bucle con Alert; el control tiene un tope |
//| de lineas; y no abre una hora con poco disco libre.              |
//|                                                                  |
//| Lo que da por supuesto de MT5 (ADR-0082 D7), de la documentacion |
//| de MQL5 (F17-ORDENES.md, 0.3, y GRABADOR-SIN-BUCLE.md): CopyTicks|
//| desde un time_msc y CopyTicksRange con los dos bordes dentro;    |
//| FileMove sin FILE_REWRITE no sobrescribe y con el si; IsStopped; |
//| FileWriteString devuelve los bytes escritos (con FILE_ANSI, uno  |
//| por caracter); FileFlush y FileClose no devuelven nada (se mira  |
//| GetLastError); TERMINAL_DISK_SPACE da MB libres de MQL5/Files.   |
//| POR MEDIR en la corrida: hasta donde guarda el servidor los      |
//| ticks hacia atras (el control dice cuantos da cada hora rehecha) |
//| y que un script no vuelve solo tras reiniciar el terminal (el    |
//| runbook dice que se relanza).                                    |
//+------------------------------------------------------------------+
#property copyright "Bot v3"
#property version   "1.10"
#property description "Graba los ticks de EURUSD de una cuenta DEMO, un CSV por hora del servidor. No opera."

#define VERSION_SCRIPT "1.1"
#define SIMBOLO        "EURUSD"
#define PREFIJO        "F17G_"
#define PAUSA_MS       1000
#define INTENTOS       3
#define LOTE_TICKS     2000
#define HORA_S         3600
// al relanzarlo, cuanto atras rehace como mucho: un fin de semana y una noche (arreglo 2)
#define MAX_HORAS_REHACER 72
// tope duro de lineas del control por ejecucion (D5c); un relanzado de 72 h escribe unas 375
#define MAX_LINEAS_CONTROL 20000
// por debajo de estos MB libres en el disco de MQL5/Files no se abre ninguna hora (D5d)
#define MIN_DISCO_MB   2000

// El estado de la hora g_hora (D2): explicito, no deducido de g_part
enum EstadoDeLaHora
  {
   HORA_NINGUNA,           // el bucle aun no ha abierto ninguna hora
   HORA_ABIERTA,           // su .part esta abierto y sus ticks se escriben
   HORA_CERRADA,           // cerrada al llegar un tick de una hora posterior
   HORA_CERRADA_POR_RELOJ, // cerrada porque la hora del servidor ya paso: sus ticks tarde se cuentan
   HORA_SIN_ABRIR          // AbrirHora no pudo abrirla: el bucle termina
  };

int      g_control  = INVALID_HANDLE;
int      g_part     = INVALID_HANDLE;
int      g_digits   = 5;
datetime g_hora     = 0;  // la hora del servidor que se esta escribiendo (su inicio)
EstadoDeLaHora g_estado = HORA_NINGUNA;
datetime g_primera  = 0;  // la hora en que empieza el bucle (la de `ahora`)
long     g_ultimo   = 0;  // el cursor: el time_msc del ultimo tick procesado
int      g_repetidos = 0; // cuantos ticks con ese mismo time_msc se han procesado ya
int      g_en_hora  = 0;  // ticks escritos en la hora en curso
int      g_lineas   = 0;  // lineas escritas en el control en esta ejecucion (D5c)
string   g_fallo    = ""; // el primer fallo (D5b): si no esta vacio, el bucle termina
// los ticks tarde de una hora, que se cuentan y se anotan en UNA linea (D3)
datetime g_tarde_hora    = 0;
int      g_tarde_n       = 0;
long     g_tarde_primero = 0;
long     g_tarde_ultimo  = 0;
// las horas pendientes de reverificar contra el servidor, en orden, y sus ticks escritos en vivo (D4)
datetime g_pend_hora[];
int      g_pend_vivos[];

//+------------------------------------------------------------------+
//| Utilidades                                                       |
//+------------------------------------------------------------------+
string Campo(const string texto)
  {
   string t = texto;
   StringReplace(t, "\"", "\"\"");
   return "\"" + t + "\"";
  }

// D5b: apunta el primer fallo (el bucle termina y el aviso sale al terminar) y devuelve false
bool Fallar(const string motivo)
  {
   if(g_fallo == "")
      g_fallo = motivo;
   return false;
  }

// D5a: la UNICA funcion que escribe en un fichero. true solo si escribio el texto entero:
// FileWriteString devuelve los bytes escritos (con FILE_ANSI, uno por caracter), y FileFlush no
// devuelve nada, asi que se mira GetLastError.
bool EscribirTexto(const int handle, const string texto, const bool vaciar)
  {
   ResetLastError();
   uint escritos = FileWriteString(handle, texto);
   if(escritos != (uint)StringLen(texto))
      return false;
   if(vaciar)
      FileFlush(handle);
   return GetLastError() == 0;
  }

// Una linea del control. false si no se pudo escribir entera o si ya se llego al tope (D5c); en los
// dos casos el fallo queda apuntado y el bucle termina.
bool Control(const string clave, const string valor, const string nota = "")
  {
   if(g_control == INVALID_HANDLE)
      return Fallar("no hay control abierto");
   if(g_lineas >= MAX_LINEAS_CONTROL)
      return Fallar("el control llego al tope de MAX_LINEAS_CONTROL lineas en esta ejecucion");
   g_lineas++;
   if(!EscribirTexto(g_control, Campo(clave) + "," + Campo(valor) + "," + Campo(nota) + "\r\n", true))
      return Fallar("no se pudo escribir en el control (error " + IntegerToString(GetLastError()) + ")");
   return true;
  }

datetime InicioDeLaHora(const datetime t)
  {
   return t - t % HORA_S;
  }

string NombreDeLaHora(const datetime hora)
  {
   MqlDateTime s;
   TimeToStruct(hora, s);
   return StringFormat("%s%04d-%02d-%02d_%02d", PREFIJO, s.year, s.mon, s.day, s.hour);
  }

// La hora de un nombre F17G_AAAA-MM-DD_HH.csv; 0 si no es de esos.
datetime HoraDelNombre(const string nombre)
  {
   if(StringLen(nombre) != StringLen(PREFIJO) + 17 || StringFind(nombre, PREFIJO) != 0 ||
      StringSubstr(nombre, StringLen(nombre) - 4) != ".csv")
      return 0;
   string f = StringSubstr(nombre, StringLen(PREFIJO), 10);
   StringReplace(f, "-", ".");
   string h = StringSubstr(nombre, StringLen(PREFIJO) + 11, 2);
   return StringToTime(f + " " + h + ":00");
  }

string Linea(const MqlTick &t)
  {
   return IntegerToString(t.time_msc) + "," + DoubleToString(t.bid, g_digits) + "," +
          DoubleToString(t.ask, g_digits) + "," + IntegerToString(t.flags) + "\r\n";
  }

// D5d: antes de abrir una hora, el espacio libre (MB) del disco de MQL5/Files
bool DiscoSuficiente()
  {
   long libre = TerminalInfoInteger(TERMINAL_DISK_SPACE);
   if(libre >= MIN_DISCO_MB)
      return true;
   return Fallar("quedan " + IntegerToString(libre) + " MB libres en el disco de MQL5/Files, menos de MIN_DISCO_MB");
  }

//+------------------------------------------------------------------+
//| La negativa                                                      |
//+------------------------------------------------------------------+
bool Comprobaciones(string &motivo)
  {
   if((ENUM_ACCOUNT_TRADE_MODE)AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO)
     {
      motivo = "la cuenta NO es DEMO: el script no hace nada";
      return false;
     }
   if(!SymbolSelect(SIMBOLO, true))
     {
      motivo = "no existe el simbolo EURUSD en esta cuenta";
      return false;
     }
   return true;
  }

//+------------------------------------------------------------------+
//| Las horas pendientes de reverificar (D4)                         |
//+------------------------------------------------------------------+
bool Pendiente(const datetime hora, const int vivos)
  {
   int k = ArraySize(g_pend_hora);
   if(ArrayResize(g_pend_hora, k + 1) != k + 1 || ArrayResize(g_pend_vivos, k + 1) != k + 1)
      return Fallar("no se pudo apuntar " + NombreDeLaHora(hora) + " como pendiente de reverificar");
   g_pend_hora[k] = hora;
   g_pend_vivos[k] = vivos;
   return true;
  }

// Saca de la lista la primera hora pendiente.
bool QuitarPendiente()
  {
   int k = ArraySize(g_pend_hora);
   for(int i = 1; i < k; i++)
     {
      g_pend_hora[i - 1] = g_pend_hora[i];
      g_pend_vivos[i - 1] = g_pend_vivos[i];
     }
   if(ArrayResize(g_pend_hora, k - 1) != k - 1 || ArrayResize(g_pend_vivos, k - 1) != k - 1)
      return Fallar("no se pudo sacar una hora de la lista de pendientes de reverificar");
   return true;
  }

// Las horas que el cursor salta sin dejar .csv, desde la siguiente a la ultima abierta (o desde la
// primera del bucle) hasta `hasta`, sin ella: pendientes de reverificar, con 0 ticks en vivo.
bool Saltadas(const datetime hasta)
  {
   datetime desde = g_primera;
   if(g_estado != HORA_NINGUNA)
      desde = g_hora + HORA_S;
   for(datetime h = desde; h < hasta; h += HORA_S)
      if(!Pendiente(h, 0))
         return false;
   return true;
  }

//+------------------------------------------------------------------+
//| Una hora entera, de forma atomica: .part y FileMove              |
//+------------------------------------------------------------------+
// Cierra la hora en curso: su .part pasa a .csv (FILE_REWRITE) y el control lo apunta. Con
// `por_reloj` (D2), la hora del servidor ya paso sin que llegara un tick de una hora posterior: sus
// ticks tarde se cuentan (D3) y queda pendiente de reverificar (D4). false si algo fallo (D5b).
bool CerrarHora(const bool por_reloj)
  {
   if(g_estado != HORA_ABIERTA)
      return true;
   ResetLastError();
   FileClose(g_part);
   int error_cierre = GetLastError();
   g_part = INVALID_HANDLE;
   g_estado = por_reloj ? HORA_CERRADA_POR_RELOJ : HORA_CERRADA;
   string base = NombreDeLaHora(g_hora);
   bool movido = false;
   int error_mover = 0;
   if(error_cierre == 0)
     {
      ResetLastError();
      movido = FileMove(base + ".part", 0, base + ".csv", FILE_REWRITE);
      error_mover = GetLastError();
     }
   string nota = por_reloj ? "grabada, cerrada por reloj" : "grabada";
   if(error_cierre != 0)
      nota = "NO SE PUDO CERRAR (error " + IntegerToString(error_cierre) + ")";
   else
      if(!movido)
         nota = "NO SE PUDO RENOMBRAR (error " + IntegerToString(error_mover) + ")";
   if(!Control("hora_" + StringSubstr(base, StringLen(PREFIJO)) + "_ticks", IntegerToString(g_en_hora), nota))
      return false;
   if(!Control("hora_" + StringSubstr(base, StringLen(PREFIJO)) + "_desfase_servidor_gmt_min",
               IntegerToString((int)((TimeTradeServer() - TimeGMT()) / 60)), "al cerrarla"))
      return false;
   if(!movido)
      return Fallar(base + ".part: " + nota);
   if(por_reloj)
      return Pendiente(g_hora, g_en_hora);
   return true;
  }

// Abre la hora `hora` en su .part. false si queda poco disco, si no se pudo abrir o si no se pudo
// escribir la cabecera (D5b, D5d): quien la llama mira lo que devuelve, y el bucle termina.
bool AbrirHora(const datetime hora)
  {
   g_hora = hora;
   g_en_hora = 0;
   g_estado = HORA_SIN_ABRIR;
   if(!DiscoSuficiente())
      return false;
   ResetLastError();
   g_part = FileOpen(NombreDeLaHora(hora) + ".part", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(g_part == INVALID_HANDLE)
      return Fallar("no se pudo abrir " + NombreDeLaHora(hora) + ".part (error " + IntegerToString(GetLastError()) + ")");
   if(!EscribirTexto(g_part, "time_msc,bid,ask,flags\r\n", false))
      return Fallar("no se pudo escribir la cabecera de " + NombreDeLaHora(hora) + ".part (error " +
                    IntegerToString(GetLastError()) + ")");
   g_estado = HORA_ABIERTA;
   return true;
  }

// Escribe un tick en la hora abierta. No mueve el cursor (D1): eso lo hace ProcesarTick.
bool Escribir(const MqlTick &t)
  {
   if(!EscribirTexto(g_part, Linea(t), false))
      return Fallar("no se pudo escribir un tick en " + NombreDeLaHora(g_hora) + ".part (error " +
                    IntegerToString(GetLastError()) + ")");
   g_en_hora++;
   return true;
  }

// D1: lo que hace el bucle con cada tick nuevo (ni ya procesado ni anterior al cursor). El cursor
// avanza SIEMPRE, se escriba el tick o no. Despues, el tick va a su hora, o se cuenta como tarde si
// su hora ya se cerro por reloj (D3: aqui solo se cuenta; la linea la escribe el bucle). false si
// algo fallo: el bucle termina.
bool ProcesarTick(const MqlTick &t)
  {
   if(t.time_msc == g_ultimo)
      g_repetidos++;
   else
     {
      g_ultimo = t.time_msc;
      g_repetidos = 1;
     }
   datetime hora = InicioDeLaHora((datetime)(t.time_msc / 1000));
   if(hora < g_hora || (hora == g_hora && g_estado == HORA_CERRADA_POR_RELOJ))
     {
      // un tick de una hora ya cerrada: no se reabre su fichero (lo truncaria); se cuenta
      if(g_tarde_n == 0)
        {
         g_tarde_hora = hora;
         g_tarde_primero = t.time_msc;
        }
      g_tarde_n++;
      g_tarde_ultimo = t.time_msc;
      return true;
     }
   if(hora != g_hora)
     {
      if(!CerrarHora(false))
         return false;
      if(!Saltadas(hora))
         return false;
      if(!AbrirHora(hora))
         return false;
     }
   return Escribir(t);
  }

// D3: UNA linea por hora con ticks tarde, cuando el cursor sale de esa hora y al terminar: cuantos
// en `valor`, y el primero y el ultimo (time_msc) en `nota`.
bool AnotarTarde()
  {
   if(g_tarde_n == 0)
      return true;
   int n = g_tarde_n;
   g_tarde_n = 0;
   return Control("ticks_tarde_" + StringSubstr(NombreDeLaHora(g_tarde_hora), StringLen(PREFIJO)),
                  IntegerToString(n),
                  "primero " + IntegerToString(g_tarde_primero) + ", ultimo " + IntegerToString(g_tarde_ultimo));
  }

// Pide al servidor la hora `hora` entera, con INTENTOS intentos: devuelve cuantos ticks da (-1 si
// ningun intento salio bien), y deja el ultimo error y cuantos intentos hizo.
int PedirHora(const datetime hora, MqlTick &ticks[], int &error, int &intentos)
  {
   int n = -1;
   error = 0;
   for(intentos = 1; intentos <= INTENTOS; intentos++)
     {
      ResetLastError();
      n = CopyTicksRange(SIMBOLO, ticks, COPY_TICKS_ALL, (ulong)hora * 1000, ((ulong)hora + HORA_S) * 1000 - 1);
      error = GetLastError();
      if(n >= 0 && error == 0)
         break;
      Sleep(PAUSA_MS);
     }
   if(intentos > INTENTOS)
      intentos = INTENTOS;
   return n;
  }

// Rehace del servidor la hora `hora` entera (CopyTicksRange) y la deja en su .csv. false si algo
// fallo al escribirla (D5b).
bool RehacerHora(const datetime hora)
  {
   MqlTick ticks[];
   int error = 0, intentos = 0;
   int n = PedirHora(hora, ticks, error, intentos);
   string clave = "rehecha_" + StringSubstr(NombreDeLaHora(hora), StringLen(PREFIJO));
   // una hora sin ticks en sabado o domingo del servidor es el mercado cerrado, no un hueco
   // (revision del consultor, arreglo 5)
   MqlDateTime s;
   TimeToStruct(hora, s);
   bool fin_de_semana = (s.day_of_week == 0 || s.day_of_week == 6);
   string vacia = fin_de_semana ? "mercado_cerrado" : "HUECO: el servidor no devuelve ticks de esa hora";
   if(!Control(clave + "_ticks", IntegerToString(n), n <= 0 ? vacia : ""))
      return false;
   if(!Control(clave + "_error", IntegerToString(error)))
      return false;
   if(!Control(clave + "_intentos", IntegerToString(intentos)))
      return false;
   if(n <= 0)
      return true;
   if(!AbrirHora(hora))
      return false;
   for(int i = 0; i < n; i++)
      if(!Escribir(ticks[i]))
         return false;
   return CerrarHora(false);
  }

// D4: vuelve a pedir al servidor la hora `hora` entera y la compara con los `vivos` que se
// escribieron en vivo. Si el servidor da MAS, el .csv se rehace con los suyos (FILE_REWRITE); si da
// los mismos o menos, o ninguno, el .csv no se toca. Siempre deja su linea reverificada_. AUTONOMA:
// su handle, su .part y su renombrado; no toca la hora en curso del bucle.
bool Reverificar(const datetime hora, const int vivos)
  {
   MqlTick ticks[];
   int error = 0, intentos = 0;
   int n = PedirHora(hora, ticks, error, intentos);
   string nombre = NombreDeLaHora(hora);
   string clave = "reverificada_" + StringSubstr(nombre, StringLen(PREFIJO));
   string nota = "en vivo " + IntegerToString(vivos) + ", error " + IntegerToString(error) + ", intentos " +
                 IntegerToString(intentos);
   if(n <= vivos)
      return Control(clave, IntegerToString(n), nota + ", no se pisa");
   if(!DiscoSuficiente())
     {
      // el fallo ya esta apuntado: la linea, si se puede, y el bucle termina
      Control(clave, IntegerToString(n), nota + ", NO SE PUDO PISAR: poco disco");
      return false;
     }
   ResetLastError();
   int h = FileOpen(NombreDeLaHora(hora) + ".part", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(h == INVALID_HANDLE)
     {
      string abrir = "no se pudo abrir " + nombre + ".part (error " + IntegerToString(GetLastError()) + ")";
      Control(clave, IntegerToString(n), nota + ", NO SE PUDO PISAR: " + abrir);
      return Fallar(abrir);
     }
   bool entero = true;
   // el error de lo que fallo, guardado al fallar: el ResetLastError de antes de FileClose lo borraria
   int fallo = 0;
   if(!EscribirTexto(h, "time_msc,bid,ask,flags\r\n", false))
     {
      entero = false;
      fallo = GetLastError();
     }
   for(int i = 0; entero && i < n; i++)
      if(!EscribirTexto(h, Linea(ticks[i]), false))
        {
         entero = false;
         fallo = GetLastError();
        }
   ResetLastError();
   FileClose(h);
   if(entero && GetLastError() != 0)
     {
      entero = false;
      fallo = GetLastError();
     }
   bool pisada = false;
   if(entero)
     {
      ResetLastError();
      pisada = FileMove(nombre + ".part", 0, nombre + ".csv", FILE_REWRITE);
      if(!pisada)
         fallo = GetLastError();
     }
   if(!pisada)
     {
      string motivo = (entero ? "no se pudo renombrar " : "no se pudo escribir ") + nombre + ".part (error " +
                      IntegerToString(fallo) + ")";
      Control(clave, IntegerToString(n), nota + ", NO SE PUDO PISAR: " + motivo);
      return Fallar(motivo);
     }
   return Control(clave, IntegerToString(n), nota + ", pisada");
  }

// D4: reverifica las horas pendientes que ya quedaron atras del cursor. Cada una sale de la lista
// ANTES de llamar a Reverificar: una hora se reverifica una sola vez, salga bien o no.
bool ReverificarPendientes()
  {
   datetime cursor = InicioDeLaHora((datetime)(g_ultimo / 1000));
   while(!IsStopped() && ArraySize(g_pend_hora) > 0 && g_pend_hora[0] < cursor)
     {
      datetime hora = g_pend_hora[0];
      int vivos = g_pend_vivos[0];
      if(!QuitarPendiente())
         return false;
      if(!Reverificar(hora, vivos))
         return false;
     }
   return true;
  }

// La hora siguiente al ultimo .csv entero; 0 si no hay ninguno (primera vez).
datetime SiguienteAlUltimo()
  {
   datetime ultima = 0;
   string nombre = "";
   long h = FileFindFirst(PREFIJO + "*.csv", nombre);
   if(h == INVALID_HANDLE)
      return 0;
   do
     {
      datetime t = HoraDelNombre(nombre);
      if(t > ultima)
         ultima = t;
     }
   while(FileFindNext(h, nombre));
   FileFindClose(h);
   return (ultima == 0) ? 0 : ultima + HORA_S;
  }

// Borra los .part de una ejecucion anterior: su hora se rehace del servidor.
void BorrarPartes()
  {
   string nombre = "";
   long h = FileFindFirst(PREFIJO + "*.part", nombre);
   if(h == INVALID_HANDLE)
      return;
   do
     {
      if(FileDelete(nombre))
         Control("parte_borrada", nombre, "se rehace del servidor");
     }
   while(FileFindNext(h, nombre));
   FileFindClose(h);
  }

//+------------------------------------------------------------------+
//| OnStart                                                          |
//+------------------------------------------------------------------+
void OnStart()
  {
   string motivo = "";
   if(!Comprobaciones(motivo))
     {
      Alert("GrabarTicksFTMO: ", motivo);
      return;
     }
   g_digits = (int)SymbolInfoInteger(SIMBOLO, SYMBOL_DIGITS);
   // el nombre del control sale del reloj del servidor que calcula el terminal, que sigue andando
   // sin ticks (D6): TimeCurrent se para en el ultimo tick, y dos relanzados en el mismo fin de
   // semana tendrian el mismo nombre
   MqlDateTime s;
   TimeToStruct(TimeTradeServer(), s);
   string nombre = StringFormat("%scontrol_%04d%02d%02d_%02d%02d%02d.csv", PREFIJO, s.year, s.mon, s.day, s.hour,
                                s.min, s.sec);
   g_control = FileOpen(nombre, FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(g_control == INVALID_HANDLE)
     {
      Alert("GrabarTicksFTMO: no se pudo crear ", nombre, " (error ", GetLastError(), ")");
      return;
     }
   if(!EscribirTexto(g_control, "clave,valor,nota\r\n", true))
      Fallar("no se pudo escribir la cabecera del control");
   // las lineas de la cabecera no miran lo que devuelven: un fallo queda apuntado y el bucle no
   // empieza (D5b)
   Control("version_script", VERSION_SCRIPT);
   Control("cuenta_demo", "si");
   // para saber de que prueba es cada grabacion (arreglo 2); el CSV vive fuera de git y el login no
   // se copia a ningun manifiesto ni informe: el repositorio es publico
   Control("login", IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)), "no se copia al repositorio");
   Control("servidor", AccountInfoString(ACCOUNT_SERVER));
   Control("empresa", AccountInfoString(ACCOUNT_COMPANY));
   Control("build", IntegerToString(TerminalInfoInteger(TERMINAL_BUILD)));
   Control("digits", IntegerToString(g_digits));
   Control("time_trade_server_s", IntegerToString((long)TimeTradeServer()));
   Control("time_current_s", IntegerToString((long)TimeCurrent()), "hora del ultimo tick recibido");
   Control("time_gmt_s", IntegerToString((long)TimeGMT()), "sale del reloj del ordenador: tiene que estar en hora");
   Control("desfase_servidor_gmt_min", IntegerToString((int)((TimeTradeServer() - TimeGMT()) / 60)));
   Control("disco_libre_mb", IntegerToString(TerminalInfoInteger(TERMINAL_DISK_SPACE)), "MQL5/Files");

   // un fallo en la cabecera del control: ni se borran partes ni se rehace ninguna hora (D5b)
   if(g_fallo == "")
      BorrarPartes();
   datetime ahora = InicioDeLaHora(TimeCurrent());
   datetime desde = SiguienteAlUltimo();
   if(desde == 0)
     {
      desde = ahora; // la primera vez: el inicio de la hora en que se lanza
      Control("inicio", "primera_vez", "desde el inicio de la hora en que se lanza");
     }
   else if(desde < ahora - MAX_HORAS_REHACER * HORA_S)
     {
      // mas atras de MAX_HORAS_REHACER (seguramente los CSV de una prueba anterior): no se rehace
      // nada y se empieza como la primera vez (revision del consultor, arreglo 2)
      Control("hueco_largo", IntegerToString((long)((ahora - desde) / HORA_S)),
              "horas entre la siguiente al ultimo CSV y ahora: mas de MAX_HORAS_REHACER, no se rehacen");
      desde = ahora;
      Control("inicio", "primera_vez", "desde el inicio de la hora en que se lanza (tras un hueco largo)");
     }
   else
      Control("inicio", "relanzado", "rehace del servidor desde la hora siguiente al ultimo CSV entero");
   for(datetime h = desde; g_fallo == "" && h < ahora; h += HORA_S)
      if(!RehacerHora(h))
         break;

   // la hora en curso, desde su inicio, y despues en bucle
   g_ultimo = (long)ahora * 1000;
   g_repetidos = 0;
   g_hora = 0;
   g_estado = HORA_NINGUNA;
   g_primera = ahora;
   while(!IsStopped())
     {
      MqlTick ticks[];
      // un fallo (al arrancar, o en la cabecera del control): no se graba (D5b)
      if(g_fallo != "")
         break;
      ResetLastError();
      long desde_msc = g_ultimo;
      int ya = g_repetidos;
      int n = CopyTicks(SIMBOLO, ticks, COPY_TICKS_ALL, (ulong)desde_msc, LOTE_TICKS);
      int saltados = 0;
      int procesados = 0;
      bool bien = true;
      for(int i = 0; i < n; i++)
        {
         // los del mismo milisegundo que el ultimo procesado ya estan procesados: se saltan `ya`
         if(ticks[i].time_msc == desde_msc && saltados < ya)
           {
            saltados++;
            continue;
           }
         if(ticks[i].time_msc < desde_msc)
            continue;
         procesados++;
         // el cursor va a salir de la hora de los ticks tarde: su linea, una por hora (D3)
         if(g_tarde_n > 0 && InicioDeLaHora((datetime)(ticks[i].time_msc / 1000)) != g_tarde_hora && !AnotarTarde())
           {
            bien = false;
            break;
           }
         if(!ProcesarTick(ticks[i]))
           {
            bien = false;
            break;
           }
        }
      if(!bien)
         break;
      // la hora del servidor ya paso (con un minuto de margen, porque TimeCurrent puede ser de otro
      // simbolo) y el lote no vino lleno: se cierra la que estaba abierta aunque no lleguen mas ticks
      // (D2: cerrada por reloj). Con el lote lleno el bucle se esta poniendo al dia (tras una
      // desconexion): no se cierra por reloj, y la cierra el primer tick de la hora siguiente
      if(g_estado == HORA_ABIERTA && n < LOTE_TICKS && TimeCurrent() >= g_hora + HORA_S + 60 && !CerrarHora(true))
         break;
      // D4: las horas pendientes que el cursor ya dejo atras, una vez cada una
      if(!ReverificarPendientes())
         break;
      // D5e: una vuelta que no proceso ningun tick siempre duerme, tambien la de un lote lleno
      if(n < LOTE_TICKS || procesados == 0)
         Sleep(PAUSA_MS);
      // un lote entero sin ningun tick nuevo: el cursor no puede avanzar (todos del mismo
      // milisegundo que el): tras dormir, se dice y se para, en vez de pedir lo mismo para siempre
      if(n >= LOTE_TICKS && procesados == 0)
        {
         Fallar("un lote entero de LOTE_TICKS ticks del mismo milisegundo que el cursor: no puede avanzar");
         break;
        }
     }
   // parado: la hora en curso queda en .part y se rehace al relanzarlo
   if(g_part != INVALID_HANDLE)
     {
      FileClose(g_part);
      g_part = INVALID_HANDLE;
     }
   // al terminar: los ticks tarde que queden (D3) y las horas que quedan sin reverificar (D4)
   AnotarTarde();
   for(int k = 0; k < ArraySize(g_pend_hora); k++)
      Control("sin_reverificar_" + StringSubstr(NombreDeLaHora(g_pend_hora[k]), StringLen(PREFIJO)),
              IntegerToString(g_pend_vivos[k]), "en vivo; el script termino antes de reverificarla");
   if(g_fallo != "")
     {
      // D5b: a la vista
      Alert("GrabarTicksFTMO se detiene: ", g_fallo);
      Print("GrabarTicksFTMO se detiene: ", g_fallo);
      Control("fallo", g_fallo, "el grabador se detuvo; la hora en curso queda en .part y se rehace al relanzarlo");
     }
   Control("terminado", "si", "la hora en curso queda en .part y se rehace al relanzarlo");
   FileClose(g_control);
   g_control = INVALID_HANDLE;
  }
//+------------------------------------------------------------------+
