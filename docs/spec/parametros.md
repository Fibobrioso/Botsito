<!-- GENERADO por `botsito spec docs`. No editar a mano: `make check` lo comprueba. -->

# Parametros: la unica puerta de los valores

`spec_version 19.1.6` · hash `bae93101dca2…`

114 en total: 104 con valor y 10 sin el. Ninguna regla contiene un numero: `spec check` exige que cada argumento de una forma ejecutable sea el NOMBRE de un parametro, de un token declarado o de una ligadura (ADR-0002, ADR-0019).

| Parametro | Valor | Estado | Categoria | De donde sale | Unidad |
|---|---|---|---|---|---|
| `anclaje_h4` | `17:00 America/New_York` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-479e68b9` | hora de reloj de pared en el huso declarado; parte la recta UTC en velas H4 |
| `base_calculo_objetivo` | `caja_completa` | CONFIRMED | estrategia | `fb-2026-09-29-sesion-03-f572f1a0` | sobre que distancia se multiplica objetivo_rr |
| `base_calculo_perdida_diaria` | `saldo_inicial_dia` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-462134c7` | sobre que saldo se calcula |
| `base_calculo_perdida_semanal` | `saldo_actual` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-a85b6bc7` | sobre que saldo se calcula |
| `base_calculo_riesgo` | `saldo_actual` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-2603c017` | sobre que saldo se calcula |
| `break_even_condicion` | `cierre` | CONFIRMED | estrategia | `fb-2026-11-16-sesion-07-828031df` | tocar/cierre |
| `break_even_criterio_ruptura` | `cuerpo` | CONFIRMED | estrategia | `fb-2026-11-16-sesion-07-a094ab28` | que hace falta para dar por rota la zona que dispara el break even |
| `breaker_m1_criterio_ruptura` | `mecha` | CONFIRMED | estrategia | `ev-v4-005910-d24c0345` | que hace falta para dar por rota la estructura de M1 que forma el esquema de entrada |
| `broker_dst` | `us` | CONFIRMED | broker | `ADR-0090` | que calendario de cambio de hora sigue el servidor |
| `broker_offset_base` | `120` | CONFIRMED | broker | `ADR-0090` | minutos que el reloj del servidor va por delante de UTC en horario estandar |
| `caja_bloque` | `r6` | CONFIRMED | estrategia | `fb-2026-11-04-sesion-06-a1cc60d0` | que velas dan el 1 de la caja de la orden stop |
| `caja_lado_de_ruido` | `caja_entera` | CONFIRMED | estrategia | `fb-2026-11-04-sesion-06-3f466670` | que parte de la caja se compara con el nivel tomado para descartarla por el lado de ruido |
| `caja_se_fija` | `en_cada_cierre_m1` | CONFIRMED | ejecucion | `ADR-0074` | cuando se fija el 1 de la caja de la orden stop |
| `cartucho_criterio` | `solo_perdida` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-aa2abe65` | que suma al contador |
| `cartuchos_max` | `3` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-1a3064b0` | intentos por zona de liquidez |
| `cartuchos_reinicio` | `siguiente_liquidez_m15` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-e3eedcaa` | cuando se pone a cero el contador |
| `cierre_forzoso_fin_ventana` | `si` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-ffb528d7` | si/no |
| `cierre_h4_antelacion` | `1` | CONFIRMED | estrategia | `ev-v9-002735-472432b8` | minutos antes del fin de la vela H4 en curso, en la rejilla de anclaje_h4 |
| `cierre_pendientes` | `cancelar` | DEFAULT_AMBIGUOUS · en revision por A-55 | ejecucion | `ADR-0068` | que hace el broker con una orden pendiente al empezar la ventana previa a un cierre |
| `comportamiento_sin_regla` | `abstenerse` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-c698bc6a` | abstenerse/regla_mas_parecida |
| `cuenta_objetivo` | `fondeada` | CONFIRMED | prop_firm | `ADR-0012` | tipo de cuenta |
| `cuenta_pruebas` | `demo` | CONFIRMED | prop_firm | `ADR-0012` | tipo de cuenta |
| `dias_operables` | `lunes_a_viernes` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-140d655c` | que dias de la semana se opera |
| `entrada_tipo_orden` | `stop_en_ruptura` | CONFIRMED | estrategia | `fb-2026-09-29-sesion-03-8f091ed8` | el tipo de la orden de entrada (A-47) |
| `filtro_noticias` | `no` | CONFIRMED | prop_firm | `ADR-0026` | regla de filtro, o no si no filtra |
| `filtro_spread` | `False` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-672262d5` | se aplica o no |
| `firma` | `ftmo` | CONFIRMED | prop_firm | `ADR-0026` | prop firm de destino |
| `firma_apalancamiento` | `30` | CONFIRMED | prop_firm | `ADR-0026` | apalancamiento maximo en forex (1:N) |
| `firma_base_perdida_diaria` | `saldo_corte_diario` | CONFIRMED | prop_firm | `ADR-0026` | sobre que saldo se fija el limite del dia |
| `firma_cierre_al_tope` | `si` | CONFIRMED | prop_firm | `ADR-0026` | si/no |
| `firma_gap_cierre_minimo_minutos` | `120` | CONFIRMED | prop_firm | `ADR-0068` | minutos que tiene que durar un cierre de mercado para ser largo |
| `firma_gap_margen_minutos` | `120` | CONFIRMED | prop_firm | `ADR-0068` | minutos antes de un cierre de mercado largo en los que no se abre |
| `firma_magnitud_vigilada` | `equity` | CONFIRMED | prop_firm | `ADR-0026` | que magnitud no puede bajar del limite |
| `firma_margen_seguridad` | `0.5 %` | CONFIRMED | prop_firm | `ADR-0031` | porcentaje del capital simulado inicial (saldo_inicial_cuenta) |
| `firma_mensajes_dia_max` | `2000` | CONFIRMED | prop_firm | `ADR-0026` | peticiones al servidor por dia |
| `firma_noticias_restringe` | `False` | CONFIRMED | prop_firm | `ADR-0026` | si la cuenta restringe operar alrededor de noticias |
| `firma_perdida_diaria_max` | `5 %` | CONFIRMED | prop_firm | `ADR-0026` | porcentaje del capital simulado inicial (saldo_inicial_cuenta) |
| `firma_perdida_total_arrastra` | `False` | CONFIRMED | prop_firm | `ADR-0026` | si el limite total sigue al saldo maximo alcanzado |
| `firma_perdida_total_max` | `10 %` | CONFIRMED | prop_firm | `ADR-0026` | porcentaje del capital simulado inicial (saldo_inicial_cuenta) |
| `firma_programa` | `2-step` | CONFIRMED | prop_firm | `ADR-0026` | programa del reto |
| `firma_tipo_cuenta` | `swing` | CONFIRMED | prop_firm | `ADR-0026` | tipo de cuenta elegido en la compra |
| `freno_bucle_minutos` | `1` | DEFAULT_AMBIGUOUS · en revision por A-54 | ejecucion | `ADR-0067` | minutos de la ventana en que se cuentan las peticiones iguales |
| `freno_bucle_repeticiones` | `5` | DEFAULT_AMBIGUOUS · en revision por A-54 | ejecucion | `ADR-0067` | peticiones iguales dentro de freno_bucle_minutos |
| `freno_peticiones_aviso` | `1000` | DEFAULT_AMBIGUOUS · en revision por A-54 | ejecucion | `ADR-0067` | peticiones al servidor en un dia de la firma |
| `freno_peticiones_corte` | `1500` | DEFAULT_AMBIGUOUS · en revision por A-54 | ejecucion | `ADR-0067` | peticiones al servidor en un dia de la firma |
| `huso_grafico` | `Europe/Madrid` | CONFIRMED | ejecucion | `ADR-0069` | nombre IANA del huso configurado en el grafico del trader |
| `huso_operativa` | `Europe/Madrid` | CONFIRMED | ejecucion | `ADR-0017` | nombre IANA del huso en el que se expresan las horas de la operativa |
| `instrumento` | `EURUSD` | CONFIRMED | estrategia | `ev-v2-003320-a736fd37` | simbolo del instrumento |
| `instrumento_contrato` | `100000` | CONFIRMED | instrumento | `ADR-0071` | unidades de la divisa base por lote |
| `instrumento_digitos` | `5` | CONFIRMED | instrumento | `ADR-0071` | decimales de la cotizacion |
| `instrumento_lote_minimo` | `0.01` | CONFIRMED | instrumento | `ADR-0071` | lotes |
| `instrumento_lote_paso` | `0.01` | CONFIRMED | instrumento | `ADR-0071` | lotes |
| `instrumento_stops_level` | `0` | CONFIRMED | instrumento | `ADR-0071` | puntos de distancia minima a mercado |
| `intentos_tras_toma_nueva` | `vuelven_a_cartuchos_max` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-9f3e9dda` | que pasa con los intentos cuando se toma otra liquidez con el escenario vivo |
| `latencia_ms` | `0` | CONFIRMED | ejecucion | `ADR-0012` | milisegundos de latencia supuesta entre senal y orden |
| `liquidez_m15_criterio_toma` | `cuerpo` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-6e15504f` | cuerpo/mecha |
| `liquidez_m15_mecha_que_vuelve` | `solo_la_contraria` | DEFAULT_AMBIGUOUS · en revision por A-35 | estrategia | `ev-v17-001319-419307f6` | que mecha que pasa el nivel de M15 y vuelve mueve el nivel a esa mecha (A-35) |
| `liquidez_m15_pivote_formado` | `cierre_vela_contraria` | CONFIRMED | estrategia | `fb-2026-10-23-sesion-05-03449065` | en que momento un pivote de M15 cuenta como formado (A-35) |
| `lotaje_base` | `hasta_stop_fraccion` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-17ed6193` | distancia que absorbe riesgo_por_operacion |
| `lote_margen_libre_fraccion` | `0.95` | CONFIRMED | ejecucion | `ADR-0081` | fraccion del margen libre de la cuenta que el lote puede ocupar |
| `lote_si_no_cabe` | `limitar` | CONFIRMED | ejecucion | `ADR-0081` | que hace el bot cuando el lote del riesgo no cabe en la cuenta |
| `mapeo_dos_velas` | `order_block_mayor` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-7ee9cabc` | opcion cerrada (las sostiene `opciones`, aqui debajo) |
| `max_escenarios_por_sesion` | `sin_limite` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-7ad9753b` | escenarios que puede abrir una sesion como maximo |
| `modelo_llenado` | `al_tocar` | CONFIRMED | ejecucion | `ADR-0012` | como se decide que una orden limite se ha llenado |
| `objetivo_extension_activa` | `False` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-9c259e06` | se aplica o no |
| `objetivo_rr` | `3` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-7fbbb2e7` | multiplo de la distancia que declara base_calculo_objetivo |
| `operaciones_simultaneas_max` | `1` | CONFIRMED | estrategia | `ev-v4-003710-c753f3d3` | operaciones abiertas a la vez |
| `orden_limite_nace` | `al_aparecer_punto_de_breaker` | CONFIRMED | estrategia | `fb-2026-09-29-sesion-03-755c534e` | cuando se coloca por primera vez la orden limite de una zona |
| `orden_pendiente_al_abrir_escenario` | `se_mueve` | DEFAULT_AMBIGUOUS · en revision por A-53 | estrategia | `fb-2026-09-29-sesion-03-c7fa3068` | que pasa con una orden sin llenar del escenario anterior cuando la sesion abre otro |
| `orden_pendiente_al_abrir_sesion` | `se_retira` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-45e624c5` | que pasa con una orden sin llenar al abrir la sesion siguiente y al llegar ventana_fin |
| `orden_stop_lado_malo` | `espera` | DEFAULT_AMBIGUOUS · en revision por A-59 | estrategia | `ev-v20-010243-21636d5f` | que hace el bot con la orden stop cuyo 0 ya queda del lado malo del precio al ir a colocarla |
| `orden_stop_punto` | `ultimo_pivote_m1` | DEFAULT_AMBIGUOUS · en revision por A-48 | estrategia | `ev-v7-002201-2b2f20aa` | el posible punto de breaker en el que nace la orden stop |
| `parciales` | `no` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-0905fd59` | si/no |
| `perdida_maxima_diaria` | `4.5 %` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-bff260ea` | porcentaje del saldo que declara base_calculo_perdida_diaria |
| `perdida_maxima_semanal` | `9 %` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-a85b6bc7` | porcentaje del saldo que declara base_calculo_perdida_semanal |
| `perdida_trader_alcance` | `dia` | CONFIRMED | estrategia | `fb-2026-10-23-sesion-05-e9559876` | a que aplica el tope de perdida propio del trader |
| `perdida_trader_magnitud` | `saldo` | CONFIRMED | estrategia | `fb-2026-11-04-sesion-06-a1f5784d` | sobre que magnitud de la cuenta se mide la perdida del trader |
| `perdida_trader_reinicio` | `primera_sesion_dia_siguiente` | CONFIRMED | estrategia | `fb-2026-11-04-sesion-06-6886938e` | cuando vuelve a empezar a contar el trader su perdida del dia (y de la semana) |
| `perdida_trader_unidad` | `porcentaje` | CONFIRMED | estrategia | `fb-2026-10-23-sesion-05-1772d9ef` | en que unidad esta la cifra del tope del trader |
| `racha_perdidas_corte` | `ganadora` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-ecdd0572` | que cierre pone la racha a cero |
| `racha_perdidas_max` | `9` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-b7040095` | perdidas seguidas tras las que no se opera mas ese dia |
| `racha_perdidas_reanudacion` | `dia_siguiente` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-fa5ef0f6` | cuando se vuelve a operar tras la racha |
| `racha_perdidas_reinicio` | `tras_la_detencion` | CONFIRMED | estrategia | `fb-2026-10-23-sesion-05-978be13f` | cuando se pone a cero la racha por calendario o tras la detencion |
| `reentrada_tras_equal` | `si` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-060cd801` | si/no |
| `reloj_dia_riesgo` | `civil_operativa` | CONFIRMED | prop_firm | `ADR-0027` | que reloj marca el corte del dia (y de la semana) de riesgo |
| `reloj_sesiones` | `rejilla_h4` | CONFIRMED | ejecucion | `ADR-0069` | con que reloj del registro se cuentan la ventana operativa y sus sesiones |
| `reubicacion_cadencia` | `al_romper` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-6b29059d` | opcion cerrada (las sostiene `opciones`, aqui debajo) |
| `riesgo_por_operacion` | `0.5 %` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-648ec915` | porcentaje de la cuenta por operacion |
| `saldo_inicial_cuenta` | `100000` | CONFIRMED | prop_firm | `ADR-0026` | USD |
| `salida_sin_ruptura` | `proteger_y_dejar` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-9626d3dd` | cerrar_al_cierre/proteger_y_dejar |
| `sesgo_h4_criterio_ruptura` | `mecha` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-d2e84172` | que hace falta para dar por rota la vela H4 previa |
| `sesgo_h4_rango_nuevo` | `vela_que_rompe_con_su_color` | DEFAULT_AMBIGUOUS · en revision por A-58 | estrategia | `ev-v18-000822-57145b90` | que alto y que bajo forman el rango de H4 cuando una H4 lo rompe, y que pasa con el rango si la que lo rompe cierra del color contrario |
| `sesgo_h4_regla` | `vela_anterior_cierre_mecha` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-8eccf5c0` | opcion cerrada (las sostiene `opciones`, aqui debajo) |
| `sesgo_h4_tope_velas` | `60` | CONFIRMED | ejecucion | `ADR-0044` | velas H4 hacia atras en las que se busca la ultima ruptura que fija el sesgo |
| `sesiones_primera_vela_h4` | `3` | CONFIRMED | ejecucion | `ADR-0069` | numero de la vela H4 del dia de rejilla (1 = la que abre en el ancla) con la que empieza la ventana |
| `stop_en_orden_pendiente` | `en_la_orden` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-76fd91ba` | en_la_orden/tras_el_llenado |
| `stop_fraccion_caja` | `0.8 (fraccion)` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-d34a0222` | fraccion de la distancia completa nivel 0 -> nivel 1 |
| `stop_fraccion_redondeo` | `alejandose_de_la_entrada` | CONFIRMED | estrategia | `fb-2026-09-29-sesion-03-11910e0a` | hacia donde se redondea el nivel de stop_fraccion_caja cuando no cae en un punto exacto |
| `toma_antes_de_la_ventana` | `no_cuenta` | CONFIRMED | estrategia | `fb-2026-11-20-sesion-08-08c80619` | si una toma de liquidez anterior a la primera sesion del dia cuenta |
| `ventana_fin` | `15:00 Europe/Madrid` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-951b7a79` | hora NOMINAL, en el reloj que dice reloj_sesiones |
| `ventana_inicio` | `07:00 Europe/Madrid` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-8741c388` | hora NOMINAL, en el reloj que dice reloj_sesiones |
| `zona_control_criterio_completada` | `mecha` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-a456bc3f` | que hace falta para dar una zona de control por completada |
| `zona_control_limpia` | `solo_una_zona_de_control` | CONFIRMED | estrategia | `fb-2026-10-04-sesion-04-48fb5817` | que hace limpia, sin ruido, una zona de control (A-21) |
| `zonas_control_max_por_esquema` | `1` | CONFIRMED | estrategia | `fb-2026-09-09-sesion-01-1b2203b0` | zonas de control admitidas dentro de un mismo esquema |

## Sin valor, y leerlos FALLA a proposito

No es que falte rellenarlos: es el comportamiento. El motor que intente leer uno de estos revienta, y eso es lo correcto.

- **`objetivo_extension`** (estrategia) — hasta donde se extiende el objetivo; solo si objetivo_extension_activa
- **`perdida_trader_dia_usd`** (estrategia) — el tope de perdida del dia en dinero, si el trader lo da asi (perdida_trader_unidad = usd); con `porcentaje` no se lee
- **`perdida_trader_reinicio_huso`** (estrategia) — con que reloj vuelve a contar el trader su perdida -«¿Cuando vuelves a empezar a contar?»-. Si no dice otro, el motor usa el huso de corte del perfil de cuenta y la traza lo marca como SUPUESTO; por eso puede quedarse UNKNOWN con el tope fijado. reloj_dia_riesgo dice que el dia de riesgo es la medianoche civil de huso_operativa: si el trader confirma, aqui va ese huso. SIN EFECTO con perdida_trader_reinicio = primera_sesion_dia_siguiente (DESDE EL 2026-11-05, sesion 6, S-2; ADR-0089): ese reloj no usa ningun huso, el motor no lee este parametro y se queda UNKNOWN; solo cuenta con `medianoche_huso`
- **`perdida_trader_semana_usd`** (estrategia) — el tope de perdida de la semana en dinero, si el trader lo da asi (perdida_trader_unidad = usd); con `porcentaje` no se lee
- **`spread_maximo`** (estrategia) — spread por encima del cual no se abre la operacion; solo si filtro_spread
- **`stop_colchon_spread`** (estrategia) — si el 0,8 es fijo o es 0,75 mas un colchon variable. RESPONDIDO Y DESCARTADO en la sesion 1 (A-10): el 0,8 ya lleva el colchon dentro, asi que no hay parametro que fijar. Se queda UNKNOWN a proposito -leerlo falla- y la regla vive en strategy_spec
- **`stop_proteccion_capital`** (estrategia) — la fraccion de la caja que queda al otro lado del stop. DERIVADA de stop_fraccion_caja (1 - 0,8 = 0,2), asi que no se fija aqui: se queda UNKNOWN y el invariante vive en strategy_spec, para que no haya dos puertas para el mismo numero. OJO, dos cosas que esta descripcion decia hasta el 2026-09-11: el stop no "se mueve" -nace en la orden, A-11- y ese tramo no es presupuesto de riesgo que se "guarde", porque el lote ya no se dimensiona sobre la caja entera; RN-012 dice que no se arriesga nunca
- **`stop_reduccion_fraccion`** (estrategia) — nivel al que se reduce el stop cuando la vela avanza (A-12)
- **`stop_reduccion_umbral_vela`** (estrategia) — parte de la vela a partir de la cual se baja el stop (40 o 50; A-12)
- **`stop_segundo_esquema`** (estrategia) — UNKNOWN A PROPOSITO desde la auditoria del 2026-09-10 (A-7 sigue resuelta): no hay un stop del segundo esquema distinto del primero. El trader dijo que es el MISMO en los dos, asi que un parametro aparte con el mismo valor son dos puertas para el mismo numero -lo que RN-012 prohibe expresamente para stop_proteccion_capital y ADR-0002 para todo-. Hay un unico esquema de stop y vive en stop_fraccion_caja. Leerlo falla, que es lo que debe pasar

## Quien lee cada valor

Un valor que ninguna regla nombra declara quien lo consumira; si no, seria un valor que nadie usa y nadie vigila (F12).

- `anclaje_h4` → F15
- `broker_dst` → F17, F24, F33
- `broker_offset_base` → F17, F24, F33
- `caja_bloque` → ADR-0064
- `caja_se_fija` → ADR-0064, ADR-0074
- `cierre_pendientes` → ADR-0068
- `cuenta_objetivo` → F33
- `cuenta_pruebas` → F17, F33
- `entrada_tipo_orden` → F20, F22
- `filtro_noticias` → F33
- `firma` → F33
- `firma_apalancamiento` → ADR-0081, F33
- `firma_gap_cierre_minimo_minutos` → ADR-0068
- `firma_gap_margen_minutos` → ADR-0068
- `firma_mensajes_dia_max` → F23, F24, F31
- `firma_noticias_restringe` → F33
- `firma_programa` → F33
- `firma_tipo_cuenta` → F33
- `freno_bucle_minutos` → ADR-0067
- `freno_bucle_repeticiones` → ADR-0067
- `freno_peticiones_aviso` → ADR-0067
- `freno_peticiones_corte` → ADR-0067
- `huso_grafico` → ADR-0017, ADR-0063, ADR-0069
- `huso_operativa` → ADR-0027, ADR-0053, ADR-0063
- `instrumento` → F24, F28, F31, F33
- `latencia_ms` → F24, F27
- `liquidez_m15_mecha_que_vuelve` → ADR-0084
- `liquidez_m15_pivote_formado` → ADR-0045
- `lote_margen_libre_fraccion` → ADR-0081
- `lote_si_no_cabe` → ADR-0081
- `modelo_llenado` → F24, F27
- `orden_stop_lado_malo` → ADR-0097
- `orden_stop_punto` → ADR-0064
- `perdida_trader_alcance` → ADR-0053
- `perdida_trader_magnitud` → ADR-0053
- `perdida_trader_reinicio` → ADR-0089
- `perdida_trader_unidad` → ADR-0053
- `racha_perdidas_corte` → ADR-0077
- `racha_perdidas_reanudacion` → ADR-0077
- `saldo_inicial_cuenta` → F24, F33
- `sesgo_h4_rango_nuevo` → ADR-0094
- `sesgo_h4_regla` → ADR-0019
- `sesgo_h4_tope_velas` → F18
- `sesiones_primera_vela_h4` → ADR-0069
- `stop_fraccion_redondeo` → F21
- `zona_control_limpia` → F20

## Que dice cada uno

### `anclaje_h4`

donde empieza la rejilla H4. Es la medianoche del servidor, que por convencion de los brokers se escribe 17:00 America/New_York (ADR-0005) y que sigue el calendario de Nueva York, como confirmo broker_dst en la demo de FundedNext. En FTMO, A-28 midio el reloj (120 y `us`, ADR-0090) y con el la medianoche del servidor cae a las 17:00 de Nueva York todos los dias de 2026 y 2027; eso es una DERIVACION, no la verificacion contra la rejilla H4 real que pide ADR-0027 §4, que sigue SIN HACER: la mide R6a.8 («La rejilla H4 real en el journal»), con el EA escribiendo en el journal de la demo la hora de apertura de las velas H4 (iTime), antes de R6a.7 y de F33. Si no coincide se abre ambiguedad y este valor no se toca por su cuenta (ADR-0027, recuadro de ADR-0090). El trader lo ve como las 23:00 en su pantalla, que va en Europe/Madrid (huso_grafico), y es cierto 337 dias al año; los otros 28 -en 2026, del 8 al 28 de marzo y del 25 al 31 de octubre, cuando la UE y EE.UU. no cambian la hora el mismo dia- lo ve a las 22:00. Escrito como una hora de un huso FIJO, el ancla caia una hora antes todo el invierno y repartia mal todas las velas H4, que es de donde sale el sesgo (ADR-0017). DESDE EL 2026-10-06 (ADR-0069, A-42 RESUELTA) las dos sesiones del trader son las velas de ESTA rejilla que empiezan en ancla + 8 h y ancla + 12 h: en su grafico, 07-11 y 11-15 esos 337 dias y 06-10 y 10-14 los otros 28

### `base_calculo_objetivo`

distancia sobre la que se mide el objetivo. `caja_completa` es la distancia nivel 0 -> nivel 1; `riesgo_real` seria la distancia hasta stop_fraccion_caja. Hasta el 2026-09-11 esta descripcion anadia que la caja completa es "la misma que dimensiona el lote": desde ADR-0020 ya NO lo es, el lote se dimensiona hasta stop_fraccion_caja y solo el objetivo se mide sobre la caja entera. El RR realizado no es 1:3 sino objetivo_rr / stop_fraccion_caja, y es a proposito (RN-012). OJO (2026-09-16): esta descripcion justificaba el valor con que "el objetivo se traza CON la orden, antes de que el stop se mueva, asi que la unica distancia que existe en ese instante es la caja completa". Esa premisa esta revocada -el stop no se mueve, viaja en la orden desde el principio (A-11)-, asi que el argumento ya no discrimina. El valor NO se cambia: la decision queda para el consultor (A-18, nota en ADR-0014 y en RN-015). CONFIRMADO POR EL TRADER el 2026-09-29 (sesion 3, v9 1:02:32; fb-2026-09-29-sesion-03-f572f1a0, ev-v9-010232-4b049a1e): el objetivo se traza «desde el punto 0 al punto 1», y es «1, 3». Es la caja completa, y el valor no cambia. Hasta el 2026-09-30 la fuente era ev-v2-003256-0197f4e1. RATIFICADO el 2026-10-04 (sesion 4, S-3, v10 0:39:27: «se usa de 0 a 1 para el cálculo de 1 a 3»): A-18 RESUELTA por ADR-0073 (fb-2026-10-04-sesion-04-87ccb0ee); lo que el material contradice (ADR-0040, enmendado) es A-56, una medicion para F26

Opciones: `caja_completa`, `riesgo_real`.

### `base_calculo_perdida_diaria`

base del tope de perdida del dia; el trader dice que el saldo inicial. Coincide en forma con la del tope de la firma -el saldo al corte diario, firma_base_perdida_diaria- y la coincidencia se declara, no se da por obvia: el porcentaje y la base del porcentaje de la firma son otros (ADR-0026, RN-029)

Opciones: `saldo_actual`, `saldo_inicial_dia`.

### `base_calculo_perdida_semanal`

base del tope de perdida de la semana. NO es la misma que la diaria: el trader dijo "9% de la cuenta actual" para la semana y "el saldo inicial del dia" para el dia. Estaba en el literal desde la sesion y no habia parametro donde guardarlo, asi que perdida_maxima_semanal declaraba "porcentaje de la cuenta" sin decir de cual

Opciones: `saldo_actual`, `saldo_inicial_semana`, `saldo_inicial_dia`.

### `base_calculo_riesgo`

base del riesgo por operacion; el trader dice que el saldo actual

Opciones: `saldo_actual`, `saldo_inicial_dia`.

### `break_even_condicion`

si el break even se pone al tocar el nivel o al cierre de la vela (A-4). DESDE EL 2026-11-18 ES `cierre` (sesion 7a, S-2; trabajo/activar-sesion-07, CORRECT fb-2026-11-16-sesion-07-828031df, que supersede al de la sesion 1): «nosotros esperamos a que cierre la vela y si cierra por debajo no vamos a poder» (ev-v18-001327-70f1d014); el break even se pone cuando se desarrolla y se valida una zona de control (ev-v18-001900-1581efbe), en una venta al reves. LA EXCEPCION DEL IMBALANCE QUEDA DESCARTADA POR EL TRADER: «el imbalance nosotros como tal no lo usamos […] no es una regla el uso del imbalance» (ev-v18-001145-901d8aa0). El margen («un par de puntos o un pip», ev-v19-011529-8ae8b581) no se activa: es «en parte», y A-13 sigue ABIERTA solo por el. Con `cierre` no hay vigilancia al tick (ADR-0065 §5): el stop se mueve en el cierre de la M1 que pasa el nivel. Hasta entonces fue CONFIRMED en `tocar` por la sesion 1 («apenas toca»). EN TENSION DESDE LA SESION 6, sin registro ni cambio de valor (trabajo/activar-sesion-06): en S-13 (A-13) empezo por el toque y se corrigio en la misma respuesta, «Apenas toque Se pone en break up No, no no es apenas toque es que la vela la siguiente vela cierre por encima es la condición cierre» (ev-v17-005111-8933dab2), y «la vela tiene que cerrar con un cuerpo por encima … para poder poner en break even» (ev-v17-005200-4f93afa0); sus condiciones, «rompimiento con cuerpo desarrollo de zona de control cierre con cuerpo» (ev-v17-005554-172ecbb2); con la excepcion de un rompimiento muy fuerte, un imbalance, en que bastaria la mecha (ev-v17-005352-cda6245d), y «lo ideal sería dar como un poco de margen» (ev-v17-005454-90ce4feb); con dudas sobre sus ejemplos. En la sesion 1 dijo «apenas toca», en la 4 «apenas cierra» y en la 5 las dos. «Al cierre y con cuerpo» cambiaria este parametro y break_even_criterio_ruptura (dos CORRECT con supersede): es la primera pregunta de la sesion 7

Opciones: `tocar`, `cierre`.

### `break_even_criterio_ruptura`

criterio de ruptura de la zona de control POSTERIOR a la entrada, que es la que dispara el break even. Es lo que pregunta A-13. DESDE EL 2026-11-18 ES `cuerpo` (sesion 7a, S-2; trabajo/activar-sesion-07, CORRECT fb-2026-11-16-sesion-07-a094ab28, que supersede al de la sesion 3): «la entrada tiene que cerrar por encima de su nivel alto de su de su máximo nivel para nosotros pues poder poner en break even» (ev-v18-001327-70f1d014), en una venta al revés (ev-v18-001900-1581efbe): una M1 tiene que CERRAR mas alla del extremo de la zona. LA EXCEPCION DEL IMBALANCE (bastaria la mecha) QUEDA DESCARTADA POR EL TRADER: «no es una regla el uso del imbalance» (ev-v18-001145-901d8aa0). Sin margen: el que dijo una vez, en un ejemplo («un par de puntos o un pip», ev-v19-011529-8ae8b581), es «en parte» y A-13 sigue ABIERTA solo por el. Hasta el 2026-09-29 entraba `mecha` como DEFAULT NUESTRO, porque el trader se desdecia a los doce minutos; en la sesion 3 lo dijo: al tocar («apenas toca, pues se pone en B la entrada», v9 0:55:48), y al tocar basta la mecha. A-13 seguia ABIERTA, hasta la 7a, solo por el corte de audio de v9 de 0:57:00 a 0:58:06. No confundir con break_even_condicion, que dice si el stop se mueve al TOCAR el nivel o al cierre de la vela: son dos preguntas distintas que la prosa mantenia juntas

Opciones: `mecha`, `cuerpo`.

### `breaker_m1_criterio_ruptura`

criterio de ruptura del breaker (BOS) de M1, el que forma los dos esquemas de entrada. Era el unico de su familia que vivia en prosa -dentro de la descripcion de `se_da_esquema`- mientras sus hermanos (sesgo_h4_criterio_ruptura, zona_control_criterio_completada, break_even_criterio_ruptura y liquidez_m15_criterio_toma) ya eran parametros. NO es la toma de liquidez de M15, que exige cuerpo (RN-004): son dos rupturas distintas, y confundirlas es lo que hacia parecer que el corpus se contradecia (docs/validation/BREAKER-M1.md). CONFIRMADO EN LA SESION 5 (2026-10-25, S-18, A-32 RESUELTA; fb-2026-10-23-sesion-05-b8271811, ev-v16-000234-9a4fa375): «en M1 la mecha siempre vale»; solo la ruptura que habilita la zona lineal de M15 pide cuerpo, y una linea que viene de M15 cuenta como de M15 aunque se mire en M1 (ev-v16-000603-6955d127)

Opciones: `mecha`, `cuerpo`.

### `broker_dst`

con que calendario cambia la hora el servidor. El de FundedNext seguia el de Nueva York (valor `us` en su demo) y NO se hereda (ADR-0026): la ficha de FTMO dice "GMT+2 +DST" sin nombrar calendario. MEDIDO observando la transicion (ADR-0090, A-28 DECIDIDA): el 2026-10-29, con Europa ya en horario de invierno (desde el 25) y Nueva York todavia en el de verano (hasta el 1-nov), el desfase fue 180 minutos, que con `eu` habria sido 120; el 2026-10-09 (180) y el 2026-11-05 (120) concuerdan. Desde ADR-0027 este reloj ya no mueve el dia de riesgo, que es civil. Con 120 y `us`, la medianoche del servidor cae a las 17:00 de Nueva York todos los dias (anclaje_h4): es una derivacion, y la rejilla real la mide R6a.8 (ADR-0090 §2). Este reloj y huso_grafico son DOS RELOJES DISTINTOS: este es el del servidor donde se ejecuta, aquel el de la pantalla donde el trader decide

Opciones: `us`, `eu`, `ninguno`.

### `broker_offset_base`

desfase base del reloj del servidor, medido en el terminal y no supuesto. En la demo de FundedNext valia 120 (GMT+2 en horario estandar) y NO se hereda (ADR-0026). FTMO declara "GMT+2 +DST" en su ficha de cuenta, que es una descripcion y no una medicion. MEDIDO en su prueba gratuita (ADR-0090, A-28 DECIDIDA): desfase servidor - GMT de 180, 180 y 120 minutos el 2026-10-09, el 2026-10-29 y el 2026-11-05 (fila 31 de las tres ejecuciones de MedirDemoFTMO), que con broker_dst solo casan con 120 en horario estandar. Desde ADR-0027 no decide el dia de riesgo, que es civil; decide la rejilla de velas del servidor

### `caja_bloque`

el bloque que da el 1 de la caja de cada orden stop, con el 0 en el punto (ADR-0064 §2), con las reglas de docs/validation/CAJA-77.md: `r6`, el extremo opuesto -la maxima en una venta- de las velas desde la que marca el nivel del punto hasta el instante de colocar o reubicar; `r4`, el del tramo de velas contrarias consecutivas que acaba en la ultima contraria; `r1`, el de esa ultima contraria. Es A-48, con las dos lecturas que ADR-0056 §5 documento (ultima_contraria = r1, tramo_de_contrarias = r4) y la de R6. Fue DEFAULT NUESTRO en `r6`, por decision del consultor, con la cita «trazamos el GAN desde el posible punto de breaker hasta el punto mas alto» (v7 0:15:50, ev-v7-001550-82e5cffc), hasta el 2026-11-05. LO DIJO EL TRADER en la sesion 6 (2026-11-04, S-16, v17 1:05:41): «entonces la respuesta sería al punto más alto de todas las velas desde el punto» (ev-v17-010541-05a69879, la opcion c, fb-2026-11-04-sesion-06-a1cc60d0); en una compra, al reves, «el arriba del 0 y el 1 abajo» (ev-v17-011328-a701a547). Pasa a CONFIRMED como DESVIACION declarada de la regla de que las respuestas en parte no fijan nada (precedentes: A-43 en la sesion 4 y A-35 en la sesion 5): A-48 sigue ABIERTA por el 0 (orden_stop_punto), que no eligio. Lo lee el productor (engine/zonas.py), no una regla

Opciones: `r6`, `r4`, `r1`.

### `caja_lado_de_ruido`

que parte de la caja de la orden stop mira RN-005 frente al nivel de M15 tomado (A-50). `solo_el_0`: la entrada; una compra cuyo 0 queda por encima del nivel es ruido aunque el 1 quede del lado del trader (lo que hacia el motor hasta el 2026-10-26, decision de codigo sin fuente de trabajo/preparar-a21). `caja_entera`: el 0 y el 1; una caja a caballo del nivel no se descarta. CONFIRMED DESDE EL 2026-11-05 (trabajo/activar-sesion-06): A-50 RESUELTA por la sesion 6 (S-17, v17 1:25:00): «quedaría el dibujo B, la caja entera por encima quedaría descartado» (ev-v17-012500-39e18f12, fb-2026-11-04-sesion-06-3f466670, la opcion b). Su motivo es otro: «simplemente la caja va a estar por debajo de M15, pero no va a estar por arriba» (ev-v17-012441-2ade00be, la caja de una compra va por debajo del nivel tomado) y «si no existe una toma debajo no puedes tú trazar la caja» (ev-v17-012715-8aaaa59f). Lo que dijo al precisar, de cuanto se pasa el 0 y de la caja a caballo, no esta en ningun item: se remite a SESION-06-EXTRACCION.md §3.4, S-17, sin citarlo. Del 2026-10-26 al 2026-11-05 fue DEFAULT_AMBIGUOUS en `caja_entera` (trabajo/activar-sesion-05-motor, respuesta del consultor a la PARADA, punto 4), LECTURA DEL CONSULTOR bajo A-50, y no una respuesta del trader. Lo que dijo en la sesion 5 (S-12b, v15 1:04:51, ev-v15-010451-5b123278) es que si el 0 queda justo en la linea del nivel, o por encima en una compra, «es indiferente» y que lo importante es validar bien el punto de breaker: eso descarta mirar solo el 0; que haga falta la caja ENTERA del lado de ruido se deduce de su ejemplo (SESION-05-EXTRACCION.md §3.3, fuera del item) y por eso no lleva registro de feedback (precedente: caja_bloque, con fuente evidence bajo A-48). El 0 justo en la linea no es ruido con ninguna de las dos (estrictamente al otro lado). Lo lee la forma de RN-005 (`se_desarrolla_en_el_lado_de_ruido`, engine/zonas.py); el 1 es el de la zona del punto, el mismo que llevara la orden. La sesion 6 lo confirmo (arriba)

Opciones: `solo_el_0`, `caja_entera`.

### `caja_se_fija`

cuando se calcula el 1 de la caja de cada orden stop (ADR-0064, decision 5, y su sensibilidad pedida por el consultor el 2026-09-30). `al_verse_el_punto`: una vez, la primera vez que se ve el punto, y no cambia hasta el punto siguiente. `en_cada_cierre_m1`: en cada cierre de M1 hasta el llenado, con las velas desde el pivote hasta la ultima cerrada, que es lo que se ve hacer al trader en BLOQUE-DE-LA-CAJA.md §2.4 (el 1 es la maxima de la vela en curso o de la anterior en 10 de 12 cajas); un 1 nuevo reubica la orden con su stop y su lote. Es un mecanismo del motor sobre A-49 -cuando se traza la caja-, no una cita del trader: hasta el 2026-10-11 el valor era el de la decision 5 de ADR-0064, la lectura mas conservadora. DESDE ADR-0074 (2026-10-11, sesion 4, S-4: «si ocurre una vela verde, otra vela verde, pues simplemente lo vamos actualizando la caja, mientras no se desarrolle otro punto breaker», ev-v10-004945-59ebac47) el valor es `en_cada_cierre_m1`, por decision; fue DEFAULT_AMBIGUOUS bajo A-49 hasta el 2026-11-05. CONFIRMED DESDE EL 2026-11-05 (trabajo/activar-sesion-06, sesion 6, S-16): A-49 RESUELTA por el trader, «apenas ocurre el rompimiento yo ya voy trazando la caja … tiene que cerrar la vela rompimiento cierra de la vela no importa con mecha o sea con cuerpo» (ev-v17-011254-542726f6, fb-2026-11-04-sesion-06-e0fb393a: la caja con la vela que rompe ya cerrada; que eso conteste por la vela del bloque de la pregunta es lectura del consultor); mientras no aparece otro punto «simplemente se mantiene en el punto anterior» (ev-v17-011419-0862662c); y al volver a entrar, el 0 y el 1 «vamos a estar en constante actualización» (ev-v17-013815-9cf6f076). Pasa a mano, porque es de categoria ejecucion y feedback apply no la escribe; la fuente sigue siendo la decision (ADR-0074), como lote_si_no_cabe (A-57, sesion 5) y reloj_sesiones (ADR-0069). Lo lee el productor (engine/zonas.py), no una regla

Opciones: `al_verse_el_punto`, `en_cada_cierre_m1`.

### `cartucho_criterio`

que cuenta como cartucho gastado. LO QUE DIJO EL TRADER: solo una perdida, y no cuentan un break even, una entrada invalidada ni la reentrada despues de un equal. LO QUE ES NUESTRO (RN-016, RN-019): que el break even se clasifica por mecanismo -el stop que RN-014 llevo a la entrada- y no por el P/L neto de costes; que "la reentrada despues de un equal" se lee como la salida en negativo SIN stop de una entrada que se activo sin ruptura, que no suma; y que un cierre en el que salto el stop de stop_fraccion_caja suma sea cual sea la activacion, que el trader no dijo y pregunta A-31

Opciones: `solo_perdida`, `todo_intento`.

### `cartuchos_max`

numero maximo de intentos por barrido de liquidez (2 o 3; A-2)

### `cartuchos_reinicio`

cuando vuelve a operar tras agotar los cartuchos (no es por fin de dia). Ratificado por el trader el 2026-10-04 (sesion 4, S-18: «detenemos esperamos la siguiente toma de liquidez y nuevamente operamos allí», fb-2026-10-04-sesion-04-e0173b1b); la fuente sigue siendo la de la sesion 1

Opciones: `siguiente_liquidez_m15`, `fin_de_dia`, `nunca`.

### `cierre_forzoso_fin_ventana`

si un trade abierto se cierra en punto al terminar la ventana (A-6)

Opciones: `si`, `no`.

### `cierre_h4_antelacion`

con cuanta antelacion al fin de su vela H4 se cierra toda operacion abierta (RN-002). NACE el 2026-09-30 (rama trabajo/nocturno-01oct, ADR-0060): en la sesion 3 el trader dice que cierra siempre un minuto antes de que termine la vela de cuatro horas, y hasta hoy esa cifra vivia solo en la prosa de RN-002, sin parametro. La vela H4 es la de la rejilla de anclaje_h4, no la ventana operativa. LA FUENTE ES EL ITEM DE EVIDENCIA que recoge la frase, y no el registro de feedback de esa misma frase (fb-2026-09-29-sesion-03-c38c4aef): ese registro es un CORRECT sobre la REGLA, no sobre un parametro, y `feedback pending` lo sigue dando por pendiente mientras RN-002 no lo cite. DESDE EL 2026-10-26 (sesion 5, S-22; rama trabajo/activar-sesion-05-motor) lo leen tambien RN-035 y RN-037 por el predicado en_el_ultimo_tramo_h4: en ese mismo tramo antes del fin de la H4 la orden sin llenar se retira y no se coloca ninguna (ADR-0060 §5, recuadro)

### `cierre_pendientes`

la ventana que R15 prohibe antes de un cierre de mercado largo (ADR-0068): con `cancelar` el broker cancela al empezar la ventana cada pendiente puesta antes, para que no se llene dentro (lo que protege la cuenta: sale y cuenta, ADR-0067); con `mantener` sigue y puede llenarse dentro. R15 dice «opening simulated trades» y no habla de pendientes: PROVISIONAL bajo A-55, en `cancelar`, lo mas restrictivo, hasta que conteste el soporte de FTMO

Opciones: `cancelar`, `mantener`.

### `comportamiento_sin_regla`

que hace el bot cuando la situacion no encaja con ninguna regla

Opciones: `abstenerse`, `regla_mas_parecida`.

### `cuenta_objetivo`

cuenta a la que apunta el bot cuando este validado: la FTMO Account que sale del reto 2-Step (ADR-0026). QUE firma, programa y tipo de cuenta lo dicen firma, firma_programa y firma_tipo_cuenta

Opciones: `fondeada`, `demo`, `propia`.

### `cuenta_pruebas`

cuenta en la que se prueba el funcionamiento antes de la fondeada: la prueba gratuita de FTMO (ADR-0026), donde se midieron A-27 y A-28 (ADR-0071 y ADR-0090). La demo de FundedNext del 2026-09-05 ya no cuenta

Opciones: `fondeada`, `demo`, `propia`.

### `dias_operables`

dias en los que el bot busca entradas. Era `texto` con el valor "lunes a viernes" y RN-001 lo usa como condicion EJECUTABLE, asi que el motor habria tenido que parsear espanol

Opciones: `lunes_a_viernes`, `todos_los_dias`.

### `entrada_tipo_orden`

si la orden de entrada es una STOP en el nivel de ruptura, que espera al otro lado del precio y salta cuando el precio lo rompe, o una LIMITE que espera el retroceso al bloque. Es A-47, RESUELTA el 2026-09-29 en la sesion 3 -«aquí queda confirmado que se entra siempre por stop» / «Sí, exacto», v9 0:01:24-: STOP en la ruptura. Antes de que la respondiera: en pantalla, en v7 y v8, las ordenes legibles eran 38 stop frente a 1 limite (ev-v8-003620-12670f0e, ev-v8-003935-0a0b3f8e, ev-v7-000423-01b2c18a), ninguna de las 77 entradas de construccion es una limite puesta de antemano (docs/validation/ORDEN-STOP-O-LIMITE.md §10), y en el corpus lo decia como limite (ev-v3-004201-bfeb3734). Hasta el 2026-09-29, sin fijar, el motor cableado se negaba salvo en diagnostico etiquetado (--diagnostico-a47, ADR-0056 §1). Lo lee quien coloca la orden en el broker (engine/primitivas_broker.py), no una regla

Opciones: `stop_en_ruptura`, `limite_en_retroceso`.

### `filtro_noticias`

si se deja de operar alrededor de noticias de alto impacto. `no` es lo que hace EL TRADER -"a mi me es indiferente si hay noticia o no", fb-2026-09-09-sesion-01-3565552d- y es tambien lo que hace el BOT desde el 2026-09-14: la cuenta elegida es FTMO 2-Step Swing, que no tiene restricciones de noticias (ADR-0026, firma_noticias_restringe). Del 2026-09-12 al 2026-09-14 corrio con `regla` por ADR-0022, que suponia una cuenta fondeada con prohibicion; ese supuesto es cierto en FTMO Standard y en FundedNext, y por eso NO se eligio ninguna de las dos. La opcion `regla` se conserva: si el bot corre algun dia en una cuenta con restriccion, se cambia este valor, se revive RN-028 y hace falta un calendario economico, que es precondicion del pre-vuelo de F33

Opciones: `no`, `regla`.

### `filtro_spread`

si el bot descarta una entrada por spread alto (el trader dice que no filtra)

### `firma`

la firma de la cuenta fondeada. FundedNext se descarta porque no admite bots en cuentas de 50.000 o mas, ni en el reto ni en la cuenta fondeada

Opciones: `ftmo`, `fundednext`.

### `firma_apalancamiento`

apalancamiento del tipo Swing en forex (el Standard admite mas). Limita el lote: el margen es lotes x instrumento_contrato x precio / este numero, y con riesgo_por_operacion sobre la cuenta un stop muy corto pide mas margen del que hay (ADR-0026, impacto; FTMO-P-D1.md §2: con todo el saldo caben 27,27 lotes a 1,10). Lo comprueba el BROKER SIMULADO desde ADR-0081 (2026-10-17): rechazo `margen_libre` al colocar y al llenar, y el bot limita el lote al que cabe (lote_margen_libre_fraccion). Hasta entonces nadie lo comprobaba («F21 lo comprueba con la distribucion real de cajas» no era verdad). Las ejecuciones 2 y 3 de la demo comprobaron la formula (FTMO-P-D1.md §3; ADR-0090 §4): 3720,77 USD de margen para 1,00 lote al ask 1,11623 y 3744,30 al 1,12329, lotes x 100000 x precio / 30 exactos, con apalancamiento 30 leido en las dos; el pre-vuelo de F33 lo volvera a leer; el valor que lee el codigo es el del perfil, igual que este

### `firma_base_perdida_diaria`

el limite del dia se fija con el saldo al corte diario (medianoche CE(S)T, reloj_dia_riesgo) y no con el capital inicial: "Account balance at midnight CE(S)T of the previous day - 5% of the Initial Simulated Capital"

Opciones: `saldo_inicial_cuenta`, `saldo_corte_diario`.

### `firma_cierre_al_tope`

si, al alcanzar un limite de la firma con una posicion viva, el bot la cierra a mercado (RN-030). Nace el 2026-09-14 para sustituir el literal `si: "si"` que RN-029 llevaba en su cierre, donde RN-002 usa cierre_forzoso_fin_ventana: una opcion de una accion es un valor de negocio y vive aqui (ADR-0002). `si` es lo que decide ADR-0026: con el limite ya alcanzado la cuenta esta en infraccion, y dejar correr la posicion solo puede agrandar la perdida

Opciones: `si`, `no`.

### `firma_gap_cierre_minimo_minutos`

R15: «closed for at least two hours». El borde va dentro («at least»). El corte diario de EURUSD en FTMO dura 10 minutos y no llega (docs/validation/CIERRES-DE-MERCADO.md §0.2)

### `firma_gap_margen_minutos`

R15 de docs/validation/FTMO-REGLAS.md: practica prohibida «perform gap trading [...] by opening simulated trades: [...] two hours or less before a relevant financial market is closed for at least two hours». El borde va dentro («or less»). Lo lee el broker por el perfil de cuenta (ADR-0068): ni abre ni coloca desde este margen antes de un cierre de firma_gap_cierre_minimo_minutos o mas hasta que el cierre acaba

### `firma_magnitud_vigilada`

la firma vigila EQUITY: saldo mas P/L flotante, swaps y comisiones ("equity cannot drop at any time"). Por eso la fase de riesgo del motor va por tick (ADR-0028)

Opciones: `saldo`, `equity`.

### `firma_margen_seguridad`

cuanto antes de cada limite de la firma saltan sus frenos (RN-029, RN-030, RN-031) y deja de caber una operacion nueva (RN-032). Llegar al limite ya es la infraccion, asi que frenar en el limite no evita perder la cuenta. El margen es el colchon para lo que la lectura prospectiva no ve: deslizamiento, gap, costes y el equity flotante antes de que un cierre se ejecute. El valor lo VALIDO EL CONSULTOR el 2026-09-17 (ADR-0031): 0,5 % del capital inicial es aproximadamente un riesgo nominal, y como riesgo_por_operacion va sobre el saldo actual y encoge con el drawdown, el colchon solo crece. Con el, en un dia que empieza en el capital inicial o por encima, la decima perdida seguida del dia ya no se abre. No cubre un gap mayor que el propio margen

### `firma_mensajes_dia_max`

por encima de este numero de peticiones al servidor en un dia, la firma lo trata como practica prohibida ("an excessive number of more than 2,000 server requests per day"). Restriccion de diseño de primera clase: la fase de estrategia va al cierre de M1 para no acercarse (ADR-0028)

### `firma_noticias_restringe`

si la cuenta prohibe o penaliza operar alrededor de noticias. Con firma_tipo_cuenta = swing, no. Si algun dia vale true, filtro_noticias pasa a `regla`, RN-028 se revive y hace falta un calendario economico: el pre-vuelo de F33 lo comprueba

### `firma_perdida_diaria_max`

perdida maxima del dia de la firma. El limite del dia es el saldo al corte diario (firma_base_perdida_diaria, reloj_dia_riesgo) menos este porcentaje del capital INICIAL, y lo vigila sobre firma_magnitud_vigilada. No es perdida_maxima_diaria, que es el freno del trader: con saldo al empezar el dia por encima de 111.111,11 el del trader es el MENOS restrictivo (ADR-0026)

### `firma_perdida_total_arrastra`

si la perdida maxima total arrastra con el saldo mas alto alcanzado. En el programa 2-Step NO: es estatica, capital inicial menos firma_perdida_total_max

### `firma_perdida_total_max`

perdida maxima total de la firma: el limite es el capital inicial menos este porcentaje, fijo en las dos fases y en la cuenta fondeada (firma_perdida_total_arrastra). El semanal del trader no lo cubre: se reinicia cada semana y este no se reinicia nunca

### `firma_programa`

programa del reto: reto, verificacion y cuenta fondeada, con la perdida maxima ESTATICA. El programa de una fase se descarta porque su perdida maxima arrastra y lleva regla del mejor dia

### `firma_tipo_cuenta`

tipo de cuenta. Se elige EN LA COMPRA y no se puede cambiar despues ("Change from Standard to Swing: Not allowed"). `swing` no restringe las noticias; `standard` prohibe abrir o cerrar -incluida la ejecucion de un stop o un objetivo- de dos minutos antes a dos despues de noticias seleccionadas en la cuenta fondeada

Opciones: `standard`, `swing`.

### `freno_bucle_minutos`

la ventana del freno contra bucles (ADR-0067): freno_bucle_repeticiones peticiones iguales dentro de estos minutos cortan el envio el resto del dia. PROVISIONAL bajo A-54. FTMO respondio el 2026-11-20 (ticket MVT-CQNXT-065; parafrasis del consultor en docs/validation/ACTIVAR-SESION-08.md) que para el limite de 2.000 peticiones solo cuentan las acciones de trading (abrir, cerrar y modificar ordenes, incluido mover el stop o el objetivo) y que las lecturas no cuentan; no dijo si cuentan las rechazadas ni las cancelaciones por separado, ni que hace el servidor al pasarse: el valor no cambia y A-54 sigue ABIERTA

### `freno_bucle_repeticiones`

el freno contra bucles (ADR-0067): tantas peticiones IGUALES -el mismo contenido, sin mirar el id: colocar con el mismo lado, precio, stop, objetivo y lote, o modificar lo mismo a los mismos precios- dentro de freno_bucle_minutos cortan el envio el resto del dia, como el corte. Un dia normal no repite una peticion: reubicar cambia el precio. PROVISIONAL bajo A-54. FTMO respondio el 2026-11-20 (ticket MVT-CQNXT-065; parafrasis del consultor en docs/validation/ACTIVAR-SESION-08.md) que para el limite de 2.000 peticiones solo cuentan las acciones de trading (abrir, cerrar y modificar ordenes, incluido mover el stop o el objetivo) y que las lecturas no cuentan; no dijo si cuentan las rechazadas ni las cancelaciones por separado, ni que hace el servidor al pasarse: el valor no cambia y A-54 sigue ABIERTA

### `freno_peticiones_aviso`

el aviso del freno de peticiones (ADR-0067, engine/freno.py): el dia que el bot llega a este numero de peticiones al servidor, el freno lo apunta en la traza y en el log. No frena, y va por debajo de freno_peticiones_corte. PROVISIONAL bajo A-54: es un margen del proyecto, no una cifra de FTMO, y se revisa cuando la demo diga que cuenta como mensaje. El dia mas cargado medido en construccion fueron 13 peticiones (docs/validation/ESCENARIOS-POR-SESION.md §6.4). FTMO respondio el 2026-11-20 (ticket MVT-CQNXT-065; parafrasis del consultor en docs/validation/ACTIVAR-SESION-08.md) que para el limite de 2.000 peticiones solo cuentan las acciones de trading (abrir, cerrar y modificar ordenes, incluido mover el stop o el objetivo) y que las lecturas no cuentan; no dijo si cuentan las rechazadas ni las cancelaciones por separado, ni que hace el servidor al pasarse: el valor no cambia y A-54 sigue ABIERTA

### `freno_peticiones_corte`

el corte del freno de peticiones (ADR-0067): desde aqui, ese dia el broker niega todo lo que no protege la cuenta, y solo deja cancelar, cerrar a mercado y mover el stop hacia el break even, que cuentan igual. Va por debajo de firma_mensajes_dia_max (el broker se niega a armarse si no) y deja ese hueco para lo que protege, que esta acotado por firma_ordenes_simultaneas_max y las posiciones abiertas. PROVISIONAL bajo A-54: margen del proyecto, no cifra de FTMO. FTMO respondio el 2026-11-20 (ticket MVT-CQNXT-065; parafrasis del consultor en docs/validation/ACTIVAR-SESION-08.md) que para el limite de 2.000 peticiones solo cuentan las acciones de trading (abrir, cerrar y modificar ordenes, incluido mover el stop o el objetivo) y que las lecturas no cuentan; no dijo si cuentan las rechazadas ni las cancelaciones por separado, ni que hace el servidor al pasarse: el valor no cambia y A-54 sigue ABIERTA

### `huso_grafico`

como se ETIQUETAN las horas en la pantalla del trader, que es el grafico de FX Replay: Europe/Madrid, CON su cambio de hora (UTC+1 en invierno, UTC+2 en verano). MEDIDO el 2026-10-06 (ADR-0069; docs/validation/RELOJ-INVIERNO.md §5 y ACTIVACION-A42.md §4): en enero el eje de su grafico casa con Dukascopy con UTC+1, mediana 2-4 puntos en tres fotogramas (con UTC+2, 33-151), y sus capturas de graficos H4 de octubre y noviembre de 2024 ponen el ancla de 17:00 America/New_York a las 22:00 y a las 23:00 segun la semana, que es Europe/Madrid y no un UTC+2 fijo. Del 2026-09-25 al 2026-10-06 valio Etc/GMT-2 (ADR-0039) por el "14:29:59 UTC+2" del fotograma de enero de v4 (ABRIL-Y-LA-CAJA.md R0): ese reloj es el del pie, va con el replay y ensena el desfase de hoy, no el del eje. Antes valia Europe/Madrid (ADR-0017 §4), con la premisa de que la plataforma muestra su hora local, que era la buena. El trader lo nombra por su desfase de verano: "De UTC más 2, de 7, claro" (ev-v4-011425-ae028b78) y, por escrito el 2026-10-06, "etc+2 madrid" y "UTC+2"; por eso la fuente es la decision que cita la medida, no su frase (ADR-0069 §3), y por eso es de categoria `ejecucion` desde el 2026-10-06: el registro exige que un valor de estrategia lo diga el trader (tests/unit/test_registro.py), y este lo dice la medida. Sirve para traducir lo que el dice -"la vela empieza a las 23"- a un instante, para nombrar las horas NOMINALES de la ventana (ventana_inicio y ventana_fin declaran este huso) y para pintar las horas como el las ve. NINGUNA regla cuelga de este parametro: las sesiones las fija el reloj que dice reloj_sesiones (desde ADR-0069, la rejilla de anclaje_h4) y el dia de riesgo, huso_operativa. Y NO es el reloj del servidor, que va en broker_offset_base + broker_dst y se midio en la demo de FTMO (A-28, ADR-0090), ni el huso de un libro del trader, que se declara por libro (ADR-0039, knowledge/corpus/libros.yaml)

### `huso_operativa`

reloj del TRADER como persona: la hora a la que se sienta y a la que cierra, y de la que cuelgan ventana_inicio y ventana_fin. Es su reloj civil y por tanto cambia con el horario de verano. ADR-0005 lo fijo en Europe/Madrid, ADR-0012 lo cambio a un offset fijo apoyandose en que "la sesion desmintio Madrid" -que no ocurrio, ver ADR-0015- y ADR-0017 lo revierte: el trader opera siempre a la misma hora SUYA, sea cual sea la fecha. DESDE EL 2026-09-30 (rama trabajo/nocturno-01oct, ADR-0063) YA NO LO LEE NINGUNA FORMA como reloj de la ventana: ese lo elige reloj_sesiones, que hoy apunta aqui (`civil_operativa`). Este parametro queda como el huso del reloj civil del trader y, con el, del DIA DE RIESGO: es lo que reloj_dia_riesgo declara (ADR-0027) y lo que el cableado compara con el reloj de la firma (ADR-0053 §4). Si A-42 lleva las sesiones al reloj del grafico, este valor NO se toca

### `instrumento`

instrumento sobre el que opera la primera version. Sale de la evidencia, no de una respuesta: es el unico instrumento de todo el corpus grabado y se lee en pantalla. Por donde ampliar -NASDAQ, oro, pares sin gaps, futuros- lo dijo el trader y vive en fb-2026-09-09-sesion-01-6eceb844

### `instrumento_contrato`

tamano del contrato; con el se convierte el riesgo en lotes. Medido en la prueba gratuita de FTMO el 2026-10-09 (ejecucion 1 de MedirDemoFTMO, fila 8 del CSV, ADR-0071), con el mismo valor que se conservaba de FundedNext; A-27 DECIDIDA. Las ejecuciones 2 y 3 lo repitieron (ADR-0090) y el pre-vuelo de F33 lo vuelve a leer.

### `instrumento_digitos`

digits del simbolo; con 5 un punto es 0,00001 y un pip son 10 puntos. Medido en la prueba gratuita de FTMO el 2026-10-09 (ejecucion 1 de MedirDemoFTMO, fila 6 del CSV, ADR-0071), con el mismo valor que se conservaba de FundedNext; A-27 DECIDIDA. Las ejecuciones 2 y 3 lo repitieron (ADR-0090) y el pre-vuelo de F33 lo vuelve a leer.

### `instrumento_lote_minimo`

lote minimo que admite el broker; por debajo, la operacion se rechaza. Medido en la prueba gratuita de FTMO el 2026-10-09 (ejecucion 1 de MedirDemoFTMO, fila 9 del CSV, ADR-0071), con el mismo valor que se conservaba de FundedNext; A-27 DECIDIDA. Las ejecuciones 2 y 3 lo repitieron (ADR-0090) y el pre-vuelo de F33 lo vuelve a leer.

### `instrumento_lote_paso`

escalon del lote; el lotaje calculado se redondea a un multiplo de este paso. Medido en la prueba gratuita de FTMO el 2026-10-09 (ejecucion 1 de MedirDemoFTMO, fila 11 del CSV, ADR-0071), con el mismo valor que se conservaba de FundedNext; A-27 DECIDIDA. Las ejecuciones 2 y 3 lo repitieron (ADR-0090) y el pre-vuelo de F33 lo vuelve a leer.

### `instrumento_stops_level`

distancia minima a la que el broker admite un stop o un limite. Si la spec pide uno mas cerca, la respuesta es ABSTENERSE, nunca aproximar (MASTER_PLAN H.2). Medido en la prueba gratuita de FTMO el 2026-10-09 (ejecucion 1 de MedirDemoFTMO, fila 4 del CSV, ADR-0071), con el mismo valor que se conservaba de FundedNext; A-27 DECIDIDA. Las ejecuciones 2 y 3 lo repitieron (ADR-0090) y el pre-vuelo de F33 lo vuelve a leer. El stops level SI cambia de un broker a otro, y con 0 RN-026 no se activa nunca

### `intentos_tras_toma_nueva`

cuando el precio toma una liquidez NUEVA y el escenario vigente sigue vivo -sin ganadora y con intentos- (RN-004, `abrir_escenario`; ADR-0066). `vuelven_a_cartuchos_max`: abre un escenario nuevo con los intentos enteros; `siguen_los_que_quedan`: el mismo escenario sigue sobre la toma nueva con los intentos que le quedaban. Fue PROVISIONAL hasta la pregunta 18 de la sesion 4 («Si el precio toma un alto, gastas dos intentos, y luego toma otro alto más arriba, ¿empiezas de nuevo con tres?», A-25). El valor era el de «serían tres intentos por liquidez [...] no, no, por liquidez» (ev-v9-013054-d49a544e). Con el escenario terminado, una liquidez nueva abre otro siempre. CONFIRMADO POR EL TRADER el 2026-10-04 (sesion 4, S-18, v10 1:51:52): la toma de otra liquidez es «para nuevamente pues reiniciar los tres intentos» (ev-v10-015152-6dad6eb3). A-25 RESUELTA

Opciones: `vuelven_a_cartuchos_max`, `siguen_los_que_quedan`.

### `latencia_ms`

latencia que asume `cruce_mas_latencia`; con `al_tocar` no se usa

### `liquidez_m15_criterio_toma`

si la liquidez de M15 se toma con cierre de cuerpo o basta la mecha

Opciones: `cuerpo`, `mecha`.

### `liquidez_m15_mecha_que_vuelve`

la segunda mitad de A-35: si el precio pasa el alto (o el bajo) de M15 solo con la mecha y vuelve, el nivel pasa a ser el de esa mecha («se actualiza el de la mecha», sesion 5, S-3, v15 0:05:53, ev-v15-000553-9d95178a; ADR-0084, domain/pivotes_m15.py). `no_mueve`: lo que hacia el motor hasta ADR-0084 (el extremo de la racha, sin mechas). `solo_la_contraria`: la mecha de la propia vela contraria que forma el pivote, que es el caso del ejemplo que el trader enseno en su replay (SESION-05-EXTRACCION.md §3.1, S-3, fuera del item). `cualquier_mecha`: ademas, la de cualquier M1 posterior que lo pase con la mecha sin cruzarlo con liquidez_m15_criterio_toma; en cuanto una M1 lo cruza (la toma, ADR-0062) el nivel se congela (DECISION DEL CONSULTOR, respuesta a la PARADA de esa rama, punto 1; no sale de ningun item). Del 2026-10-26 al 2026-11-05 fue DEFAULT_AMBIGUOUS en `cualquier_mecha` (trabajo/activar-sesion-05-motor). DESDE EL 2026-11-05 ES DEFAULT_AMBIGUOUS EN `solo_la_contraria`, LECTURA DEL CONSULTOR bajo A-35, que sigue ABIERTA y bloqueante, y sin registro de feedback: el trader no dijo la letra (trabajo/activar-sesion-06, respuesta del consultor a la PARADA, punto 4). Lo que dijo en la sesion 6 (S-3, v17): a que mecha mueve el alto, «bueno es que si vuelve al alto eso es indiferente tiene que cerrar con cuerpo o sea tiene que cerrar con cuerpo por encima de la zona lineal de m15» (ev-v17-001319-419307f6), sin elegir; a si una M1 que cierra con cuerpo por encima del alto de antes ha tomado, «La respuesta es sí, cerró con cuerpo por encima del alto de antes» (ev-v17-001712-dc155b5d), «si está conforme al bias» (ev-v17-001610-c43239a9); tras la toma, a si una mecha posterior lo vuelve a mover, «No, no, eso ya nos es indiferente … Las velas que vengan después, no sé si es indiferente» (ev-v17-001728-b7b9a32c); y en un bajo, «es todo igual pero al revés» (ev-v17-001847-4e7b7c0b). EL MOTIVO DEL VALOR: la (a) de ev-v17-001712-dc155b5d descarta `cualquier_mecha` (con ella esa vela no tomaria); de las dos que quedan, la que conserva el ejemplo de la sesion 5 (ADR-0084 §1) es `solo_la_contraria`. ev-v15-000553-9d95178a, que contestaba al caso (ii), queda sin CORRECT y en tension hasta la sesion 7. EN LA SESION 7a (S-4, 2026-11-16; trabajo/activar-sesion-07), a la pregunta 2 (¿tu alto es la punta de la mecha de la roja o el alto de las verdes?), la opcion a: «La respuesta es la punta de la mecha.» (ev-v18-002511-eec0acec), y al final «mi alto de M15 es la punta de la mecha en el esquema planteado» (ev-v18-002729-38609240): no contradice `solo_la_contraria` y no fija valor. La pregunta 1 (si una mecha de M1 posterior que pasa el alto y vuelve lo mueve) no la contesto, y la mecha de una verde (ev-v18-002701-62875550) cuenta como «en parte»: A-35 sigue ABIERTA y el valor no cambia (respuesta del consultor a la PARADA 4 de trabajo/sesion-07); la pregunta 1 va a la 7b reformulada. EN LA SESION 7b (S-1, 2026-11-20; trabajo/activar-sesion-08), sobre el esquema, lo unico citable es que la mecha de una M1 que pasa el alto de M15 sin romper con cuerpo no es una toma de liquidez de M15 sino liquidez de M1: «la regla es que rompa con cuerpo y cierre con cuerpo por arriba» y, si no, «se llegaría a considerar liquidez de M1» (ev-v20-000138-82b9ab6a), y si lo hace con mecha la traza «como una zona lineal de liquidez de M1» y espera que el precio rompa (ev-v20-000251-9f6188aa). No dice donde queda su alto de M15 ni elige opcion: su opcion cayo en un tramo no citable (SESION-08-EXTRACCION.md §3.1). No fija valor: A-35 sigue ABIERTA. Lo lee quien construye los datos del dia (arnes y visor), no una regla: engine/motor.py aplica el selector sobre domain/pivotes_m15.py

Opciones: `no_mueve`, `solo_la_contraria`, `cualquier_mecha`.

### `liquidez_m15_pivote_formado`

cuando un alto o un bajo de M15 pasa a estar formado y puede ser la liquidez (ADR-0045: el mas reciente ya formado). RN-004 esta VIGENTE y este parametro CONFIRMED (abajo); la que sigue ABIERTA y bloqueante es A-35, por su segunda mitad (liquidez_m15_mecha_que_vuelve), y la responde el trader (respuesta del consultor del 2026-11-22 a trabajo/activar-sesion-08, punto 5). Al nacer, este parametro NO le ponia valor, solo cierra el conjunto de respuestas que el corpus documenta -`inicio_vela_contraria`, «apenas se inicia una vela contraria en un flujo de ordenes, yo ya lo tomo como un punto» (v4 #942, ev-v4-005749-1e9325cb); y `cierre_vela_contraria`, «Uno ya formado» frente a «aunque sigan en curso» (v4 #846 y #849, ev-v4-005053-885e2773)-, para que activar RN-004 sea escribir UN valor (docs/runbooks/ACTIVAR-A35-A44.md). Sin fijar, el motor se niega a correr salvo en modo diagnostico etiquetado. Lo lee quien construye los datos del dia (arnes y visor), no una regla: la vela contraria al flujo marca el extremo (domain/pivotes_m15.py). FIJADO EL 2026-10-26 (sesion 5, S-3, fb-2026-10-23-sesion-05-03449065): `cierre_vela_contraria`, «en cuanto la vela roja de despues ya cerrado» (ev-v15-000447-6699c708); la vela que cierra sin cuerpo no cuenta como vela de despues (ev-v15-000530-234d4a81). A-35 SIGUE ABIERTA y bloqueante por su segunda mitad -«se actualiza el de la mecha», ev-v15-000553-9d95178a, que contradice lo fijo de pivotes_m15.py y va a la rama de motor-: fijar el parametro con la ambiguedad abierta es una DESVIACION declarada de la skill activar-sesion, por orden del consultor (trabajo/activar-sesion-05, PARADA, punto 0), para que el arnes corra a secas

Opciones: `inicio_vela_contraria`, `cierre_vela_contraria`.

### `lotaje_base`

sobre que distancia se dimensiona el lote. `distancia_completa` es la caja entera, del nivel 0 al nivel 1, y deja la perdida del stop POR DEBAJO del riesgo nominal; `hasta_stop_fraccion` es la distancia del nivel 0 a stop_fraccion_caja, asi que el stop cuesta el riesgo ENTERO y el resto de la caja deja de ser presupuesto de riesgo. La segunda opcion se llamaba `desde_075` hasta el 2026-09-11: nombraba un 0,75 que A-10 habia cerrado en 0,8, y un numero de negocio en el nombre de una opcion es la clase de doble puerta que ADR-0002 prohibe. Ahora el nivel lo pone stop_fraccion_caja y solo el

Opciones: `distancia_completa`, `hasta_stop_fraccion`.

### `lote_margen_libre_fraccion`

el bot dimensiona el lote que cabe sobre esta fraccion del margen libre (equidad menos el margen de lo vivo, ADR-0081 §4), no sobre el margen libre entero: el colchon cubre el deslizamiento del llenado y la diferencia entre el precio que convierte el margen al colocar (el ask de una compra, el bid de una venta, del cierre de M1) y al llenar (el tick que llena). El bot y el broker leen el MISMO margen libre, al tick, con la misma funcion. Decision nuestra, no del trader. Lo lee el cableado junto a lote_si_no_cabe. No es firma_margen_seguridad (ADR-0031), que es el colchon de los frenos de perdida de la firma

### `lote_si_no_cabe`

el lote que dimensiona RN-011 (riesgo_por_operacion sobre la distancia hasta el stop) puede no caber en firma_volumen_max_lotes ni en el margen libre a firma_apalancamiento (los stops del trader son de pips: FTMO-P-D1.md §2, MARGEN-LOTE.md §2.b). Con `limitar` el bot coloca la orden con el menor de tres lotes -el del riesgo, el tope de volumen y el que cabe en el margen libre por lote_margen_libre_fraccion-, redondeado hacia abajo al paso: la misma decision, el mismo resultado en R, menos riesgo en dinero. Con `no_operar` la orden que no cabe no se envia y queda anotada. Lo lee el cableado al preparar la orden (`colocar_orden_limite`), no una regla (patron de cierre_pendientes, ADR-0068). Por debajo de instrumento_lote_minimo no se opera con ninguna de las dos (ADR-0081 §2). Fue DEFAULT NUESTRO en `limitar`, PROVISIONAL bajo A-57 hasta el 2026-10-26: EL TRADER LO CONFIRMO en la sesion 5 (S-5, 2026-10-23, fb-2026-10-23-sesion-05-146c4789, ev-v15-001758-c27d9c4c: «bajo el lote y a lo que cabe y entro igual»), con las reservas de que lo dijo «por ahora» y con «creo», y despues de que Aleks le planteara la disyuntiva; A-57 RESUELTA. La fuente sigue siendo la decision (categoria ejecucion: el valor lo decide ADR-0081 y el trader lo confirma)

Opciones: `limitar`, `no_operar`.

### `mapeo_dos_velas`

cuando dos velas de M1 cuentan como una estructura al mapear (A-8)

Opciones: `order_block_mayor`, `otra`.

### `max_escenarios_por_sesion`

cuantos escenarios -liquidez de M15 tomadas dentro de la sesion- puede abrir una misma sesion (`abrir_escenario`, RN-004; ADR-0066). Con el tope alcanzado, una toma nueva no abre otro. Fue PROVISIONAL hasta la pregunta 20 de la sesion 4 («En una misma sesión, cada vez que el precio toma una liquidez nueva de M15, ¿vuelves a buscar entrada?», A-52: la subpregunta de A-46 que quedo sin numero). El valor `sin_limite` era el de la sesion 3: «Pues, eso no lo podemos definir. [...] en todas estas 4 se va a dar una operación» (ev-v9-003318-c0503fe5), que no da un numero; antes habia dicho «como máximo dos entradas por día» (ev-v4-003350-acb03ee7). Decision del consultor del 2026-10-02. CONFIRMADO POR EL TRADER el 2026-10-04 (sesion 4, S-20, v10 1:54:49-1:55:04 y 1:56:40-1:56:55): sin maximo, «tomamos todas las entradas ganadoras o perdidas que se puedan dar en una sesión» hasta que salta el tope de perdida (ev-v10-015449-8a41513d, ev-v10-015640-d35c5552). A-52 RESUELTA

Opciones: `sin_limite`, `1`, `2`, `3`, `4`, `5`.

### `modelo_llenado`

criterio de llenado en el motor de referencia. `al_tocar` es optimista y `cruce_mas_latencia` exige que el precio cruce y pase `latencia_ms`; F27 mide las dos y la diferencia entre ellas es una cota de cuanto depende el resultado del modelo, no de la estrategia

Opciones: `al_tocar`, `cruce_mas_latencia`.

### `objetivo_extension`

hasta donde se extiende el objetivo; solo si objetivo_extension_activa

### `objetivo_extension_activa`

si el objetivo se extiende mas alla del 1:3 (el trader dice que no se extiende)

### `objetivo_rr`

objetivo fijo, en multiplos de la distancia que fija base_calculo_objetivo. "Riesgo" a secas seria ambiguo: hay dos distancias y no son la misma (ADR-0014). Desde ADR-0020 la diferencia es mayor, porque el lote ya no se dimensiona sobre la caja entera sino hasta stop_fraccion_caja, que es donde acaba el stop. El objetivo es FIJO, no minimo: la sesion 1 cerro la extension en objetivo_extension_activa: false

### `operaciones_simultaneas_max`

cuantas operaciones puede tener abiertas el bot a la vez. Vivia en la prosa de RN-018 -"hay una operacion abierta", "no se abre otra"- y por tanto fuera del registro

### `orden_limite_nace`

en que momento nace la orden limite (A-29). `al_darse_el_esquema`: cuando se da uno de los dos esquemas de entrada, y la orden se marca en su bloque de origen ("apenas el breaker, o sea, marco mi orden limit", ev-v3-004201). `al_tomarse_la_liquidez`: en cuanto la liquidez de M15 esta tomada, en la primera zona de control que se completa, y desde ahi RN-006 la va moviendo (ev-v1-001358, ev-v3-002511, y la sesion 1 en v6 1:22:14, donde la orden ya esta en la zona de "posible breaker" y se activa sin validar). El corpus sostiene las dos. DEFAULT NUESTRO en la primera, porque es la unica frase que nombra el momento y porque con la segunda RN-008 -que prohibe abrir sin esquema- frenaria la propia colocacion y habria que reescribirla. TERCERA LECTURA, `al_aparecer_punto_de_breaker` (2026-09-28, rama trabajo/preparar-a47, docs/validation/DISENO-ENTRADA-RUPTURA.md §2.7): la orden nace ANTES de la ruptura, en el punto que puede ser breaker, como orden STOP que se activa si el precio lo rompe, y se mueve cuando ese punto se actualiza (v7 0:14:57 y 0:22:01, ev-v7-001457-1fe7fdfe y ev-v7-002201-2b2f20aa); solo tiene sentido con `stop_en_ruptura` (A-47), y hoy deja al motor NO_IMPLEMENTADA con nombre, como la segunda. El valor no cambia. DESDE EL 2026-09-30 (rama feature/F35-orden-stop-pivote, ADR-0064, aceptado en su direccion por el consultor) EL VALOR ES `al_aparecer_punto_de_breaker` y el motor la hace: la vida de la orden stop de ADR-0056 §7 -nace tras la toma en el punto que dice orden_stop_punto, con la caja que dice caja_bloque, y se reubica con cada punto nuevo (RN-006)-. Con `al_darse_el_esquema` todo sale como antes. RESUELTA el 2026-10-02 (A-29, rama trabajo/cerrar-a29-a36) con la respuesta grabada de la sesion 3: «primero se desarrolla una toma de liquidez Para recién nosotros poder trazar los posibles puntos de breaker» (v9 0:01:43, ev-v9-000143-214aacde; el contexto, en docs/validation/SESION-03-EXTRACCION.md §3.4); el valor no cambia

Opciones: `al_darse_el_esquema`, `al_tomarse_la_liquidez`, `al_aparecer_punto_de_breaker`.

### `orden_pendiente_al_abrir_escenario`

la orden de entrada que sigue pendiente cuando una toma de otra liquidez abre un escenario nuevo en la misma sesion (`abrir_escenario`, RN-004; ADR-0066). `se_mueve`: sigue viva -y se puede llenar en su punto- hasta el primer punto de breaker de la liquidez nueva, donde RN-006 la reubica; es lo que hacia el motor (medido en tests/unit/test_escenarios_por_sesion.py). `se_retira`: se cancela en el instante en que se abre el escenario nuevo. Nunca conviven dos: RN-011 no coloca con una pendiente. PROVISIONAL hasta la pregunta 21 de la sesion 4 («Tienes una orden stop puesta, sin llenar, y el precio toma otra liquidez de M15. ¿Qué haces con la orden?», A-53). El valor sale de lo unico que dijo el trader de la vida de la orden: «sigue vivo hasta que se desarrolle otra próxima, otro posible punto de breaker» (A-38, fb-2026-09-29-sesion-03-c7fa3068), que habla de la misma liquidez y no de otra. Parametro de la orden del consultor del 2026-10-02 (punto 4); el valor es el comportamiento que el motor ya tenia, no una decision. Tras la sesion 6 (S-14) sigue DEFAULT_AMBIGUOUS en se_mueve, LECTURA DEL CONSULTOR bajo A-53: dijo la letra (a), se_retira, y lo explico hacia la (b) (ev-v17-005730-76948af1, ev-v17-005846-0891a9c9); va a la sesion 7

Opciones: `se_mueve`, `se_retira`.

### `orden_pendiente_al_abrir_sesion`

la orden de entrada que sigue pendiente cuando abre la sesion siguiente o cuando llega ventana_fin (RN-035; ADR-0066). `se_retira`: se cancela en la apertura -y, desde el 2026-10-12, tambien al llegar ventana_fin por la propia regla- y la sesion nueva empieza de cero. `sigue_hasta_ventana_fin`: sigue viva, sin reubicarse con los puntos de la sesion nueva, hasta el llenado o la ventana, que es lo que hacia el motor hasta el 2026-10-01 (DECISION 3 de ADR-0064) y deja la sesion nueva sin poder colocar (RN-011). Fue PROVISIONAL hasta la pregunta 5 de la sesion 4 («Si a las 11 o a las 3 tienes una orden stop puesta que no se ha llenado, ¿qué haces con ella?», A-30 y A-39). El valor salia de que cada sesion es «un mundo diferente» (fb-2026-09-29-sesion-03-5021677e, A-46 RESUELTA). CONFIRMADO POR EL TRADER el 2026-10-04 (sesion 4, S-5, v10 0:54:27): «sí, se quita, porque siempre se va a ir actualizando la orden» (ev-v10-005427-1a0867af). A-30 y A-39 RESUELTAS. La retirada a ventana_fin la hace RN-035 desde el 2026-10-12 (trabajo/activar-sesion-04-motor); la cancelacion del cableado al terminar el dia (ADR-0053 §6) queda como red de seguridad. El nombre del parametro no cambia

Opciones: `se_retira`, `sigue_hasta_ventana_fin`.

### `orden_stop_lado_malo`

la orden stop que, al ir a colocarla, la cotizacion deja con el 0 del lado malo (una compra stop por debajo del ask, una venta stop por encima del bid; ADR-0057 §2-§4), es S-19 (A-59, ADR-0097). `se_gasta_el_punto`: se envia, el broker la rechaza por precio_invalido y el rechazo gasta el punto (ADR-0083 D1; la decision 1 de ADR-0064), lo de antes del 2026-11-22. `espera`: no se envia (ninguna peticion), la caja no queda usada y el punto no se gasta; se envia en el primer cierre de M1 en que el 0 vigente quede del lado bueno, y RN-006 la mueve si el punto cambio; la comprobacion es la del broker (la misma cotizacion, que sin ticks es la M1 anterior al cierre). Lo que dijo el trader: en la sesion 6 (2026-11-04), «se pone la orden igual», y que el nivel de la caja se va actualizando (ev-v17-014103-8cf3e7fb, ev-v17-014235-f3375358, ev-v17-014350-ec133d13); en la 7b (2026-11-20, S-6), la opcion «otra» de la hoja, inclinandose por esperar: «inclinaría más que nada que espero que el cero quede al lado bueno y entonces la pongo» (ev-v20-010243-21636d5f), y que la orden tiene que estar a nivel y «solo toca esperar» (ev-v20-010354-ada60dca); inclinandose, no como regla, en parte y sin regla general clara (SESION-08-EXTRACCION.md §3.6), y sin decir si vale en compra y en venta. Las dos sesiones coinciden en que ese punto no se pierde. DEFAULT_AMBIGUOUS en `espera`: LECTURA DEL CONSULTOR del 2026-11-21 (encargo de trabajo/activar-sesion-08, F2), no una respuesta cerrada. Lo lee el cableado (engine/primitivas_broker.py, colocar_orden_limite), no una regla

Opciones: `se_gasta_el_punto`, `espera`.

### `orden_stop_punto`

donde nace la orden stop con orden_limite_nace = al_aparecer_punto_de_breaker (ADR-0064 §1). `ultimo_pivote_m1`: el ultimo pivote de M1 contrario al sentido de la entrada -un BAJO en una venta- formado con las M1 cerradas (la funcion de R5 de CAJA-77), que se actualiza con cada pivote nuevo, y RN-006 mueve la orden con el. `referencia_de_la_toma`: el pivote de referencia_del_breaker en la vela de la toma, lo que ADR-0056 §7 llamaba el punto; no se mueve. DEFAULT NUESTRO en el primero, por decision del consultor sobre CAJA-77 §3 (medido en construccion: su 0 localiza la entrada del trader en 36 de 77, y en 56 de 77 es un pivote formado despues de la toma). La cita es la del punto que se actualiza «conforme se desarrolla el precio» (v7 0:22:01). Tras la sesion 6 (S-16) sigue DEFAULT_AMBIGUOUS, LECTURA DEL CONSULTOR bajo A-48: el trader no eligio entre las dos (SESION-06-EXTRACCION.md §3.4) y va a la sesion 7. Lo lee el productor (engine/zonas.py), no una regla

Opciones: `ultimo_pivote_m1`, `referencia_de_la_toma`.

### `parciales`

si se toman parciales

Opciones: `si`, `no`.

### `perdida_maxima_diaria`

perdida acumulada en el dia que detiene la operativa; la base la fija base_calculo_perdida_diaria y el corte, reloj_dia_riesgo. Tras corregir la aritmetica de los cartuchos (ver RN-020) este es el UNICO freno del dia que existe

### `perdida_maxima_semanal`

perdida acumulada en la semana que detiene la operativa; la base la fija base_calculo_perdida_semanal y el corte, reloj_dia_riesgo. SIN EFECTO DESDE EL 2026-10-26 (sesion 5, S-4): perdida_trader_alcance = dia, asi que el motor no lee este tope (engine/tope_trader.py), y el trader dijo del 9 % semanal de la sesion 1 «creo que aquí hay un error, sería 9 pérdidas seguidas» (ev-v15-000913-bdb12f92; ya en la sesion 4, ev-v10-010913-c4949417). Queda CONFIRMED en 9 y SIN CORRECT, como DESVIACION declarada del runbook ACTIVAR-A35-A44.md §1 por orden del consultor (trabajo/activar-sesion-05): lo que lo sustituye es la racha de RN-036 (A-51), no otra cifra

### `perdida_trader_alcance`

si el trader deja de operar por una perdida acumulada y en que plazo: en el dia (perdida_maxima_diaria), en la semana (perdida_maxima_semanal), en los dos, o en ninguno (`sin_tope`, que es una respuesta valida: RN-020 nunca bloquea). Es el estado de A-44 -«¿Hay alguna perdida a partir de la cual dejas de operar?»-; sin fijar, el motor se niega. FIJADO EL 2026-10-26 (sesion 5, S-4, fb-2026-10-23-sesion-05-e9559876): `dia`, «no solo el del día y las 9 seguidas la respuesta es la A» (ev-v15-000856-ee8f7ba3): el tope del dia y la racha de RN-036, sin tope de semana; con `dia` el motor no lee perdida_maxima_semanal. A-44 SIGUE ABIERTA por la magnitud (perdida_trader_magnitud) y el reloj del reinicio; fijarlo con ella abierta es una DESVIACION declarada de la skill activar-sesion (trabajo/activar-sesion-05). A-44 RESUELTA EL 2026-11-05: la magnitud por S-1 y el reloj por S-2 de la sesion 6 (perdida_trader_reinicio, ADR-0089; trabajo/activar-sesion-06-motor)

Opciones: `sin_tope`, `dia`, `semana`, `ambos`.

### `perdida_trader_dia_usd`

el tope de perdida del dia en dinero, si el trader lo da asi (perdida_trader_unidad = usd); con `porcentaje` no se lee

### `perdida_trader_magnitud`

si la perdida acumulada que detiene al trader se mide sobre el saldo (operaciones cerradas) o sobre la equity (con las abiertas). La spec no lo declara para perdida_dia ni perdida_semana (ADR-0053 §3.3): es la magnitud de A-44. LO DIJO EL TRADER en la sesion 6 (2026-11-04, S-1, v17 0:02:18): «Pues en este caso sería solo cerradas Solo las operaciones cerradas» (ev-v17-000218-001b08fb, fb-2026-11-04-sesion-06-a1f5784d), y al precisar que pasa si la abierta llega a ese punto: «cerramos nosotros, por lo general si toca ya el stop loss … si se pierde automáticamente y llega al 4.5, tendríamos que en cierta parte parar ese día y continuar al siguiente» (ev-v17-000134-725523bf: por lo general cierra si toca el stop; el dia para y sigue al siguiente). La segunda subpregunta de la hoja (en cada momento o al cierre de la vela) queda sin objeto. Hasta el 2026-11-05 fue DEFAULT NUESTRO en `saldo`, lectura del consultor sobre fb-2026-09-09-sesion-01-bff260ea (la BASE del porcentaje, no si lo abierto cuenta; trabajo/activar-sesion-05): el valor no cambia, cambia quien lo dice. A-44 sigue ABIERTA por el reinicio (S-2) hasta el 2026-11-05, cuando queda RESUELTA con perdida_trader_reinicio (ADR-0089). Con `saldo`, una caida en abierto que se recupera no cuenta (medido: ACTIVAR-SESION-05.md §0.b.3). Lo lee engine/tope_trader.py (`registro.opcion`)

Opciones: `saldo`, `equity`.

### `perdida_trader_reinicio`

con que reloj vuelve a contar el trader su perdida -«¿Cuando vuelves a empezar a contar?», la segunda mitad de A-44-. `medianoche_huso`: en cada medianoche de perdida_trader_reinicio_huso (sin el, del huso de corte del perfil, marcado SUPUESTO) y la semana en la del lunes; es lo que hacia el motor antes de ADR-0089 y lo que hace si este parametro falta. `primera_sesion_dia_siguiente`: en la apertura de la primera sesion del dia siguiente con actividad, con el saldo de ese instante, y la semana en la apertura de la primera sesion del primer dia de la semana con actividad (el lunes, o el siguiente si el lunes no tiene sesiones); no usa ningun huso. Del viernes dijo el trader «se vuelve a contar desde cero el día lunes … siempre es de sesión en sesión» (ev-v17-000351-331daa6d): un viernes no corta el sabado ni el domingo, corta el lunes al abrir. Lo lee engine/tope_trader.py (`registro.opcion`); el corte lo da el cableado con la apertura de cada dia (ADR-0089)

Opciones: `medianoche_huso`, `primera_sesion_dia_siguiente`.

### `perdida_trader_reinicio_huso`

con que reloj vuelve a contar el trader su perdida -«¿Cuando vuelves a empezar a contar?»-. Si no dice otro, el motor usa el huso de corte del perfil de cuenta y la traza lo marca como SUPUESTO; por eso puede quedarse UNKNOWN con el tope fijado. reloj_dia_riesgo dice que el dia de riesgo es la medianoche civil de huso_operativa: si el trader confirma, aqui va ese huso. SIN EFECTO con perdida_trader_reinicio = primera_sesion_dia_siguiente (DESDE EL 2026-11-05, sesion 6, S-2; ADR-0089): ese reloj no usa ningun huso, el motor no lee este parametro y se queda UNKNOWN; solo cuenta con `medianoche_huso`

### `perdida_trader_semana_usd`

el tope de perdida de la semana en dinero, si el trader lo da asi (perdida_trader_unidad = usd); con `porcentaje` no se lee

### `perdida_trader_unidad`

si el tope es un porcentaje de la base que declara la spec (perdida_maxima_diaria y perdida_maxima_semanal, con base_calculo_perdida_diaria y base_calculo_perdida_semanal) o una cifra en la moneda de la cuenta (perdida_trader_dia_usd y perdida_trader_semana_usd). FIJADO EL 2026-10-26 (sesion 5, S-4, fb-2026-10-23-sesion-05-1772d9ef): `porcentaje`, «planteándolo a porcentajes, sería un 4,5» (ev-v15-000913-bdb12f92, con «creo»; sin «creo» en la sesion 4, «Sería un 4,5% de pérdida en el día», ev-v10-010913-c4949417). A-44 sigue ABIERTA: DESVIACION declarada de la skill activar-sesion (trabajo/activar-sesion-05)

Opciones: `porcentaje`, `usd`.

### `racha_perdidas_corte`

lo que corta la racha de perdidas de RN-036 (A-51; ADR-0077). `ganadora`: solo una operacion que cierra en positivo; un break even no la corta ni suma, «un break even no se cuenta como cartucho [...] no corta la racha como tal o sea que luego si se sigue la siguiente operación después de break even es una pérdida pues ahí nuevamente lo contamos como otra» (sesion 4, S-8, v10 1:07:15, ev-v10-010715-fae17215). `ganadora_o_break_even` esta declarada y sin contrato en el motor. La lee engine/racha.py por su nombre

Opciones: `ganadora`, `ganadora_o_break_even`.

### `racha_perdidas_max`

la racha de perdidas seguidas del trader tras la que deja de operar en ese dia de operativa (RN-036, A-51; ADR-0077): «como máximo una racha de pérdidas, una racha de nueve pérdidas, como máximo. Esto es por la condicional que nos da la cuenta de fondeo» (sesion 4, S-8, v10 1:06:53, ev-v10-010653-81316808; ya en la sesion 3, v9 1:11:28, ev-v9-011128-a267338b). Las 9 vienen de una cuenta con un 0,5 % de riesgo por operacion -9 x 0,5 % = 4,5 %, el tope del dia de S-9 (SESION-04-EXTRACCION.md §4.8)-, y el bot tambien arriesga un 0,5 % (riesgo_por_operacion); con menos riesgo el trader dijo que «podríamos extender». Lo que cuenta como perdida es lo que gasta un cartucho en RN-016 (cartucho_criterio)

### `racha_perdidas_reanudacion`

cuando vuelve a operar el trader tras la racha de racha_perdidas_max (A-51; ADR-0077). `dia_siguiente`: «sería el día siguiente operaría ya es al día siguiente» (sesion 4, S-8, v10 1:08:04, ev-v10-010804-5b6ad1a3); el dia es el OPERATIVO del reloj de las sesiones (reloj_sesiones, ADR-0063 y ADR-0069): tras la novena no se opera mas en ese dia y se vuelve en la primera sesion del siguiente. Que vale la racha al reanudar es la lectura de la sesion de ADR-0077 §5. Las otras dos opciones estan declaradas y sin contrato en el motor. La lee engine/racha.py por su nombre

Opciones: `dia_siguiente`, `semana_siguiente`, `sin_fecha`.

### `racha_perdidas_reinicio`

si la racha de RN-036 se reinicia con el calendario o tras parar (A-51; ADR-0077). `nunca`: «la racha sigue de un día a otro y una semana otra» (sesion 4, S-8, v10 1:08:04, ev-v10-010804-5b6ad1a3): solo la corta lo que diga racha_perdidas_corte; era la lectura PROVISIONAL de ADR-0077 §5 (tras la novena, la racha seguia en 9 y la decima volvia a detener). `tras_la_detencion`, DESDE EL 2026-10-26 (sesion 5, S-21, v16 0:21:26, ev-v16-002126-d2376f71; rama trabajo/activar-sesion-05-motor): «Pues al día siguiente Nuevamente en cero» (al dia siguiente de parar por nueve perdidas seguidas, la racha empieza en cero: la afirmacion del item); mientras no se pare, la racha sigue de un dia a otro, que es lo que la sesion 4 dijo (con la reserva de ese item: la linea mezcla la lectura del consultor y la respuesta). Lo lee engine/racha.py por su nombre: al llegar el dia operativo siguiente al de la detencion, la racha empieza en cero. `fin_de_dia` y `fin_de_semana` estan declaradas y sin contrato en el motor

Opciones: `nunca`, `fin_de_dia`, `fin_de_semana`, `tras_la_detencion`.

### `reentrada_tras_equal`

si, tras cerrarse una operacion que se activo sin ruptura -lo que el trader llama cerrar un equal-, se vuelve a entrar sin gastar intento (RN-019). La reentrada va por la via normal de colocacion (RN-011 y RN-015). Hasta el 2026-09-16 decia "se reentra al romper de nuevo", que no es lo que dice el literal

Opciones: `si`, `no`.

### `reloj_dia_riesgo`

en que reloj cae la medianoche que reinicia el tope diario, y el corte que reinicia el semanal. Sin esto, "el saldo inicial del dia" no dice cuando empieza el dia. `civil_operativa` es la medianoche en huso_operativa, el reloj civil del trader. Es lo que dice el reglamento de FTMO -"Account balance at midnight CE(S)T of the previous day"- y CE(S)T tiene hoy las mismas reglas de horario de verano que Europe/Madrid (ADR-0027). Hasta el 2026-09-14 valia `servidor`, un DEFAULT NUESTRO sin verificar (A-19), y la opcion `grafico` se sustituye por esta: el grafico del trader esta en ese mismo huso y serian dos puertas para el mismo instante. COINCIDENCIA DECLARADA, no obvia: la base del trader (base_calculo_perdida_diaria = saldo_inicial_dia) y la de la firma (firma_base_perdida_diaria = saldo_corte_diario) coinciden en FORMA y en el corte; NO coinciden ni el porcentaje ni la base del porcentaje (ADR-0026). FTMO no tiene tope semanal: la semana es un freno del trader y corta con este mismo reloj. Se queda CONFIRMED por el reglamento, y ADEMAS se comprobo en el panel de la prueba gratuita de FTMO: la medianoche del servidor y la CE(S)T se separan una hora y equivocarse cuesta la cuenta. Esa comprobacion iba dentro de A-28; desde ADR-0090 (A-28 DECIDIDA por su desfase y su calendario) fue una linea propia para Aleks en la Next Action, y la declaro HECHA el 2026-11-07: en Account MetriX de la prueba gratuita el limite diario se restablecia a las 00:00 de Espana (CET), no a la medianoche del servidor (HISTORIA, «Next Action HECHA · A · el panel del limite diario»). Este parametro sigue CONFIRMED y A-19 no se reabre

Opciones: `servidor`, `civil_operativa`.

### `reloj_sesiones`

en que reloj caen ventana_inicio y ventana_fin, y con ellas las sesiones del motor. `rejilla_h4` (DESDE EL 2026-10-06, ADR-0069, A-42 RESUELTA): las sesiones son velas H4 de la rejilla de anclaje_h4; el reloj marca ventana_inicio en el instante en que abre la vela numero sesiones_primera_vela_h4 del dia de rejilla y corre desde ahi, asi que las horas del registro y del kit son NOMINALES y los instantes salen de la rejilla, con zoneinfo, nunca de un desfase fijo (src/botsito/engine/relojes.py, la unica puerta). `civil_operativa` es el reloj civil del trader, cuyo huso vive en huso_operativa (la hipotesis H2a: lo que el motor hacia hasta ADR-0069); `grafico`, el de su grafico, cuyo huso vive en huso_grafico: el huso no se escribe aqui, para no tener dos puertas (ADR-0002). Las dos se quedan para que los tests calculen H2a y H1 por el mismo camino y demuestren que fallan las semanas del cambio. NACE el 2026-09-30 (rama trabajo/nocturno-01oct, ADR-0063) para separar este reloj del reloj del dia de riesgo: hasta entonces huso_operativa hacia de los dos y no se podia mover uno sin romper el otro (ADR-0059, desalineacion 9 de docs/validation/ACTIVAR-SESION-03.md); huso_operativa y el corte del dia de la firma no se tocan. La opcion `civil_operativa` se llama igual que la de reloj_dia_riesgo porque es el mismo reloj, leido para otro fin

Opciones: `civil_operativa`, `grafico`, `rejilla_h4`.

### `reubicacion_cadencia`

cada cuanto se reubica la orden limite mientras no se activa (A-5)

Opciones: `cada_vela`, `al_romper`, `otra`.

### `riesgo_por_operacion`

riesgo por operacion (1 en backtest; 0,4-0,5 en fondeo). Desde ADR-0020 es lo que cuesta el stop DE VERDAD, no un nominal: el lote se dimensiona sobre la distancia hasta stop_fraccion_caja (lotaje_base)

### `saldo_inicial_cuenta`

saldo con el que arranca la cuenta: el capital simulado inicial de la cuenta FTMO de 100.000 (ADR-0026). NO es base de ningun calculo DEL TRADER: el lotaje va sobre base_calculo_riesgo (saldo_actual), el tope diario sobre base_calculo_perdida_diaria (saldo_inicial_dia) y el semanal sobre base_calculo_perdida_semanal (saldo_actual). SI es la base de los dos topes DE LA FIRMA: firma_perdida_diaria_max y firma_perdida_total_max son porcentajes de este capital (RN-029)

### `salida_sin_ruptura`

que se hace si la orden se activa sin ruptura (A-3)

Opciones: `cerrar_al_cierre`, `proteger_y_dejar`.

### `sesgo_h4_criterio_ruptura`

criterio de ruptura del extremo de la H4 anterior, del que depende el sesgo. Vivia dentro del nombre del enum `sesgo_h4_regla` (`vela_anterior_cierre_mecha`), que mezclaba sujeto y criterio; la forma ejecutable de F12 lo separa porque el criterio es un ARGUMENTO del predicado `rompe`, y escribirlo a pelo seria un valor de negocio en un campo ejecutable

Opciones: `mecha`, `cuerpo`.

### `sesgo_h4_rango_nuevo`

lo que el trader NO dijo de la regla del rango vigente (A-58; ADR-0094, lecturas b y d). Dijo que el rango es la vela verde grande (ev-v18-000249-bb7b1c07), que el lado cambia con una ruptura, con mecha o con cuerpo, y el color de la vela (ev-v18-000408-c48297b1), y, en parte, que el rango nuevo lo da la vela que rompe, por arriba o por abajo, y su color («tenemos que ver qué vela o sea si es alcista o bajista y rompe o por encima o por debajo», ev-v18-000822-57145b90); no que el rango nuevo sean el alto y el bajo de esa vela, ni que hace con el rango la que lo rompe y cierra del color contrario. `vela_que_rompe_con_su_color` (LECTURA DEL CONSULTOR, 2026-11-18): la H4 que rompe un extremo del rango y cierra del color de esa ruptura, o los dos con color, pasa a ser el rango, su alto y su bajo con sesgo_h4_criterio_ruptura; la que lo rompe y cierra del color contrario, o sin cuerpo, no lo cambia, apoyada en el backtest de julio (v11 0:00:38, ev-v11-000038-fef9789d: «no ha sido mitigado Ni por debajo por una vela bajista Ni por arriba por una vela alcista Para actualizar el rango»). `otra`: lo que conteste el trader; el motor no la hace y se niega con nombre. No es un interruptor entre la regla de ADR-0080 y la del rango: esa no es un parametro (ADR-0094 §3). Lo lee el predicado `sesgo_h4_al_abrir` (domain/sesgo.py)

Opciones: `vela_que_rompe_con_su_color`, `otra`.

### `sesgo_h4_regla`

que vela H4 fija el sesgo y cuando cambia (A-1). Desde F12 ninguna forma lo lee: mezclaba sujeto y criterio, y la forma los separa en el predicado `rompe` (que: vela_h4_previa) y en sesgo_h4_criterio_ruptura. Se conserva porque es lo que el trader respondio; lo que ejecuta el motor es lo otro (ADR-0019). LA REGLA VIGENTE ES LA DE ADR-0094 DESDE EL 2026-11-18 (sesion 7a, S-1, fb-2026-11-16-sesion-07-33fdaa6c): el sesgo es el del RANGO VIGENTE de H4, y solo lo cambia una H4 que rompe el rango -con mecha o con cuerpo- Y cierra del color de esa ruptura (lo de ADR-0080, WhatsApp del trader del 2026-10-14, fb-2026-10-04-sesion-04-6e7da456, que era la vigente hasta ese dia y comparaba la H4 previa con su anterior); este valor queda como historia de la respuesta de la sesion 1, que no hablaba ni del color ni del rango

Opciones: `vela_anterior_color`, `vela_anterior_cierre_mecha`, `otra`.

### `sesgo_h4_tope_velas`

tope de la busqueda hacia atras del estado inicial del sesgo H4 (ADR-0044). DESDE EL 2026-11-18 (ADR-0094, el sesgo del rango vigente) es el ARRANQUE: el rango inicial, sin lado, es la H4 situada estas velas antes de la ultima cerrada (con menos velas cargadas, la primera que haya), y desde ella se recorren hacia delante; si ninguna fija el lado, el sesgo es INSUFICIENTE y no se opera. Hasta entonces se buscaba hacia atras, como mucho en estas velas, la ultima H4 que rompio un extremo de su anterior. CONFIRMED por ADR-0044: es una decision del proyecto, no del trader, y no sale del corpus; por eso es de `ejecucion` y no de `estrategia`, cuyos valores solo los dice el trader

### `sesiones_primera_vela_h4`

con `rejilla_h4` en reloj_sesiones, la ventana operativa empieza al abrir ESTA vela H4 del dia de rejilla de anclaje_h4, contando desde el ancla: la tercera es ancla + 8 h, las 07:00 del grafico del trader (Europe/Madrid) casi todo el año y las 06:00 las semanas en que Europa y EE. UU. no coinciden en el horario de verano (ADR-0069 §1). Cada sesion del kit es una vela H4 entera a partir de ahi, y la puerta se niega si no lo es. NACE el 2026-10-06 (rama trabajo/activacion-a42, ADR-0069): la cifra vive aqui y no en el codigo (ADR-0002)

### `spread_maximo`

spread por encima del cual no se abre la operacion; solo si filtro_spread

### `stop_colchon_spread`

si el 0,8 es fijo o es 0,75 mas un colchon variable. RESPONDIDO Y DESCARTADO en la sesion 1 (A-10): el 0,8 ya lleva el colchon dentro, asi que no hay parametro que fijar. Se queda UNKNOWN a proposito -leerlo falla- y la regla vive en strategy_spec

Opciones: `fijo`, `spread`.

### `stop_en_orden_pendiente`

si el SL viaja en la orden pendiente o se pone tras el llenado (A-11). RESPONDIDO por el trader el 2026-09-10: "el SL se pone junto a la orden limite, no cuando se apertura recien". Deja de ser la inferencia que el barrido de fidelidad habia marcado. Consecuencia para el motor: la orden pendiente NACE con su stop, asi que no hay evento "mover el stop tras el llenado" que implementar, y RN-026 tiene que comprobar instrumento_stops_level en el momento de COLOCAR, no despues

Opciones: `en_la_orden`, `tras_el_llenado`.

### `stop_fraccion_caja`

nivel de la caja donde vive el stop. Se escribe EN la orden limite y no se mueve despues (A-10 lo fijo en 0,8; A-11 cerro que viaja en la orden). Ademas es la distancia que dimensiona el lote desde ADR-0020

### `stop_fraccion_redondeo`

cuando el 0,8 de la caja no cae en un punto exacto, hacia donde va el stop. NACE el 2026-09-29 (rama trabajo/activar-sesion-03): hasta entonces no era un parametro, sino una linea de codigo -escribir_stop_en_la_orden calcula la distancia con ROUND_DOWN (engine/primitivas_broker.py), y eso acerca el stop a la entrada-. El trader, en la sesion 3, lo quiere al reves: hacia fuera, alejandose de la entrada, lo minimo posible, "si es un pip, un pip y ya esta" (ev-v9-010541-0c80d5cf). DESDE EL 2026-09-30 (rama trabajo/nocturno-01oct, ADR-0061) LO LEE LA FORMA de RN-011: el motor redondea la distancia al stop hacia arriba, al punto entero siguiente. LECTURA NUESTRA, declarada: «lo minimo posible» se toma como el minimo incremento del precio -un punto, la ultima cifra de la cotizacion-, no como un pip entero

Opciones: `hacia_la_entrada`, `alejandose_de_la_entrada`.

### `stop_proteccion_capital`

la fraccion de la caja que queda al otro lado del stop. DERIVADA de stop_fraccion_caja (1 - 0,8 = 0,2), asi que no se fija aqui: se queda UNKNOWN y el invariante vive en strategy_spec, para que no haya dos puertas para el mismo numero. OJO, dos cosas que esta descripcion decia hasta el 2026-09-11: el stop no "se mueve" -nace en la orden, A-11- y ese tramo no es presupuesto de riesgo que se "guarde", porque el lote ya no se dimensiona sobre la caja entera; RN-012 dice que no se arriesga nunca

### `stop_reduccion_fraccion`

nivel al que se reduce el stop cuando la vela avanza (A-12)

### `stop_reduccion_umbral_vela`

parte de la vela a partir de la cual se baja el stop (40 o 50; A-12)

### `stop_segundo_esquema`

UNKNOWN A PROPOSITO desde la auditoria del 2026-09-10 (A-7 sigue resuelta): no hay un stop del segundo esquema distinto del primero. El trader dijo que es el MISMO en los dos, asi que un parametro aparte con el mismo valor son dos puertas para el mismo numero -lo que RN-012 prohibe expresamente para stop_proteccion_capital y ADR-0002 para todo-. Hay un unico esquema de stop y vive en stop_fraccion_caja. Leerlo falla, que es lo que debe pasar

### `toma_antes_de_la_ventana`

si una liquidez de M15 que el precio ya tomo antes de la primera sesion del dia -antes de ventana_inicio- vale para operar dentro de ella (RN-004, `la_toma_es_de_la_sesion`; ADR-0066). LA HISTORIA ENTERA, con las dos versiones del trader a la vista. (1) PROVISIONAL `no_cuenta` hasta la pregunta 15 de la sesion 4 («Si el precio toma esa liquidez a las 6:45, antes de tu horario, ¿la usas para operar a partir de las 7?», A-43), por lo que el trader dijo en la sesion 3 de la liquidez formada antes de las 7: vale si el precio «la toma ya dentro» (ev-v9-004533-d075b080; ADR-0062 §2). `cuenta` era lo que hacia el motor hasta el 2026-10-01: la M1 que cerraba en la apertura, o cualquiera despues con el precio todavia pasado, daba la toma. (2) CORREGIDO A `cuenta` POR EL TRADER el 2026-10-04 (sesion 4, S-15, v10 1:46:13): «¿lo usas para operar a partir de las 7? Sí.» (ev-v10-014613-6cf002b2; fb-2026-10-04-sesion-04-c3d0c855), activado el 2026-10-11 como DESVIACION declarada de «las en parte van a la sesion 5» porque el valor provisional decia lo contrario de lo firme, con A-43 ABIERTA por su segunda parte (la toma de las 6:45 y la de las 7:20). Despues dijo en la sesion 6 que «antes de las 7 solo se usa para trazo de liquidez» (ev-v17-010424-6d7f2d3f); en la 7a, que una mitigacion antes de las 7 no es valida (ev-v19-012529-685ae24d, ev-v19-012650-4f9f20ec); y por WhatsApp el 2026-12-01, a si la toma antes de las 7 le sirve: «sí, la 5 es sí, siempre sí, si coincide esa toma de liquidez lineal con la toma dentro de la sesión también es válido, eso está explicado en el vídeo» (nota de las 8:40, 00:42; RESPUESTAS-TRADER-2026-12-01.md). (3) CORREGIDO A `no_cuenta` POR EL TRADER el 2026-12-02 (ACTIVAR-RESPUESTAS-2026-12-02.md): en el video que esa nota anunciaba, «tiene que ser la zona lineal de liquidez no mitigado, se puede usar y es una regla, con esa condicional» (11:05, version de Aleks); y en sus notas de voz de ese dia, como regla, «la vela que toma esa liquidez, esa liquidez tiene que estar en el horario, en la sesión» (audio-whatsapp-2026-12-02-1010-a43.ogg, fb-2026-11-20-sesion-08-08c80619) y, de una vela entre las 6:45 y las 7 que la toma, «Entonces no, y llega a tomar esa liquidez, pues no cuenta» (audio-whatsapp-2026-12-02-1011-2-a43.ogg, 00:00-00:09, confirmado por Aleks tal cual). Que «por lo general, a veces, no necesariamente» de la nota de las 10:10 se refiere a apoyarse en zonas marcadas fuera del horario, y no a la toma, lo dijo Aleks escuchandola. Las dos versiones: S-15 y la nota de las 8:40 frente a la sesion 3, la 7a, el video y las notas del 2026-12-02; manda la ultima, dicha como regla con «tiene que» (respuesta del consultor a la PARADA 1b, punto 1). A-43 SIGUE ABIERTA solo por la retoma (tomada antes de las 7, el precio vuelve y otra M1 la toma dentro de la sesion): lo que `no_cuenta` hace con ella -el nivel mitigado antes de las 7 no vale en toda la sesion, tampoco retomado- es LECTURA DEL CONSULTOR, apoyada en 11:05 del video. Un nivel solo TRAZADO antes de las 7 y tomado despues vale con los dos valores (audio-whatsapp-2026-12-02-1011-a43.ogg). Una toma en una sesion ANTERIOR del dia no la decide este parametro: no cuenta nunca (A-46 RESUELTA)

Opciones: `no_cuenta`, `cuenta`.

### `ventana_fin`

hora a la que el trader deja de operar y cierra lo que quede abierto, tal como la nombra: las 3 de su grafico (A-6, ADR-0017). DESDE EL 2026-10-06 (ADR-0069) es una hora NOMINAL, igual que ventana_inicio: el fin de la segunda vela H4 de la ventana, ocho horas despues de la apertura de la primera. El valor y su fuente no cambian; nombra la segunda sesion del kit (11-15)

### `ventana_inicio`

hora a la que el trader empieza a buscar entradas, tal como la nombra: las 7 de su grafico (huso_grafico, Europe/Madrid). DESDE EL 2026-10-06 (ADR-0069, reloj_sesiones = rejilla_h4) es una hora NOMINAL: el reloj de la rejilla la marca en el instante en que abre la vela H4 numero sesiones_primera_vela_h4 del dia de rejilla, que es esa hora de su grafico casi todo el año y una hora menos las semanas en que Europa y EE. UU. no coinciden en el horario de verano. El valor y su fuente no cambian; nombra tambien la primera sesion del kit (07-11)

### `zona_control_criterio_completada`

criterio de ruptura del punto extremo anterior que completa una zona de control. El trader lo dice con todas las letras -"con mecha no importa"- y hasta ahora vivia solo en la definicion del glosario

Opciones: `mecha`, `cuerpo`.

### `zona_control_limpia`

la condicion que el trader mira para dar por limpia la zona de control antes de entrar (ev-v1-001435-f0586d02, «que no haga mucho ruido, o sea, sea una zona limpia»). Fue A-21, ABIERTA y BLOQUEANTE de RN-008 hasta el 2026-10-12: este parametro no le ponia valor, solo cerraba el conjunto de condiciones de validez de una zona que el corpus enuncia, y que la busqueda de A-21 dio como lo mas cercano (docs/validation/A24-A21-A26-A34-CLASIFICACION.md): `solo_una_zona_de_control`, la unica condicion es la de RN-009 (v3 #624-#627: mas de una zona de control invalida), y `sin_mecha_mas_alla_del_extremo`, una mecha que rompe el nivel deja la entrada sin validez (ev-v4-005310-ce69f8c6; que nivel era es A-32, RESUELTA el 2026-10-25 en la sesion 5: era la liquidez de M15, porque en M1 la mecha siempre vale, fb-2026-10-23-sesion-05-b8271811), leida como que ninguna mecha entre el bloque de origen y el breaker puede pasar el extremo lejano del bloque. RESUELTA POR EL TRADER el 2026-10-04 (sesion 4, S-10, v10 1:17:25): una zona esta limpia si no hay velas verdes y rojas alternandose, «¿Es solo eso? Claro, exacto» (ev-v10-011725-3741e266), y el numero de velas del retroceso no importa (ev-v10-011734-fedd3f8e). Eso es `solo_una_zona_de_control`: cada paso de vela contraria a vela del color de la entrada forma una zona de control que zonas_control_max_por_esquema = 1 rechaza, medido con series sinteticas en compra y en venta (ADR-0076); no entra ninguna opcion nueva. Lo lee quien construye las primitivas, no una regla (engine/zonas.py); con el valor fijado, --diagnostico-a21 ya no existe

Opciones: `solo_una_zona_de_control`, `sin_mecha_mas_alla_del_extremo`.

### `zonas_control_max_por_esquema`

cuantas zonas de control puede desarrollar un esquema sin invalidarlo. Vivia en la prosa de RN-009 -"se desarrolla mas de una zona de control"- y por tanto fuera de la unica puerta (ADR-0002). Fue un default nuestro mientras la unica cita disponible decia "por lo general solo buscamos uno", que no es una prohibicion dura. El 2026-09-11 el trader lo cierra por escrito -"solo 1 zona control bro. si hay 2 se descarta"- y ratifica las dos cosas: el numero y el descarte. A-20 RESUELTA
