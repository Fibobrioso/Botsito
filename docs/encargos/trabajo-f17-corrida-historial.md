# Encargo · trabajo/f17-corrida-historial

Dado por Aleks (consultor) el 2026-12-03, en un solo mensaje. Copiado tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-12-03): rama nueva trabajo/f17-corrida-historial. Ábrela con la skill abrir-rama y copia este encargo tal cual en docs/encargos/trabajo-f17-corrida-historial.md. Tramo: R4 (R4.7 de docs/plan/HOJA-DE-RUTA.md, que depende de F17, A.5; el mismo que declararon trabajo/f17-historial y trabajo/f17-ordenes). No es una rama de infraestructura: es del camino crítico, lo que R4.7 pide antes de grabar ninguna sesión. Tag previsto al cerrar: F40a (no lo crees).
>
> BASE (compruébala con git al abrir): main y origin/main en e18477df, commit de estado sobre el merge 58c29738, tag stable/F39z-xdist-make-check; ninguna otra rama local ni remota; PROJECT_STATE.md en 23.774 bytes. La CI de main sobre e18477df es, según el informe final del cierre, el run 47246608414, success: verifícalo con un gh run view suelto, porque el repo no lo lleva escrito. Si algo no cuadra, PARADA antes del primer commit.
>
> OBJETIVO, en una frase
> Correr por primera vez la parte del historial de F17 (ADR-0099 §5) en una prueba gratuita de FTMO: instalar el exportador y el grabador, que Aleks exporte los cuatro meses de construcción, congelarlos con su manifiesto y leerlos con el criterio ya pre-registrado, para saber qué meses CUBREN. Y dejar el grabador en marcha. Nada más.
>
> QUÉ NO CAMBIA
> src/, tests/, scripts/, tools/, mql5/, knowledge/, .claude/, .github/, CLAUDE.md, el Makefile y docs/plan/ (la hoja de ruta va en la orden de cierre). docs/plan/F17-HISTORIAL.yaml no se edita: su sha lo fija tests/unit/test_f17_historial_criterio.py, y ninguna cifra del criterio se mueve después de ver un tick. Ningún parámetro cambia de valor: que un mes cubra no autoriza a usar sus ticks como fuente de una medida (ADR-0099 §5; pide un ADR que enmiende ADR-0005 y ADR-0024 §4). Sin ADR en esta rama. El contrato tiene que dejar caber, además de lo de toda rama, data/manifests/f17/ y docs/validation/anexos/F17-CORRIDA-HISTORIAL/.
>
> QUÉ NO SE HACE EN ESTA RAMA
> - La medida de las órdenes stop: MedirOrdenesFTMO.mq5 no se instala ni se lanza (hoja de ruta, A.5: la medida se dejó el 2026-11-27; el historial y el grabador, de solo lectura, siguen). Ninguna orden se envía a la cuenta y no hace falta el botón Algo Trading.
> - Leer el grabador: sus ficheros F17G_* se quedan en MQL5\Files hasta su propia rama, al final de la prueba. No se copian al repo ni se abren aquí. Cómo se compara su spread con el de Dukascopy lo decide el consultor antes de esa rama, con el veredicto de esta delante.
> - Aplicar la regla del puente (la fila spread_menos_1 o spread_menos_2 de docs/plan/PUENTE-TECHO.yaml): el lector no la aplica y tú tampoco. La aplica el consultor en su respuesta a la PARADA final.
> - El calendario de festivos de 2024-25 por las sesiones de MT5, las aperturas H4 del servidor (R6a.8) y la corrida del EA con la capa: cada una en su rama.
> - Arreglar el lector o el exportador. Si alguno falla o da algo incoherente, PARADA con lo medido.
>
> DE DÓNDE VIENE
> - ADR-0099 §5: el historial va antes que nada; si los meses de construcción cubren, el spread de FTMO sale de ahí sin esperar al grabador.
> - trabajo/f17-historial (F17-HISTORIAL.md) dejó hechas y sin correr las herramientas: tools/mql5/ExportarTicksFTMO.mq5 (versión 1.01), scripts/leer_historial_f17.py, el esquema schema_f17_historial: 1 de data/manifests/README.md y el runbook docs/runbooks/F17-HISTORIAL.md, que manda en todo lo que este encargo no diga. La instalación en el terminal (--instalar) quedó para la rama de la corrida: es esta.
> - trabajo/f17-ordenes (F17-ORDENES.md) dejó tools/mql5/GrabarTicksFTMO.mq5 (versión 1.0), compilado sin instalar, y su runbook docs/runbooks/F17-ORDENES.md («Cada vez: el grabador»).
> - En aquella rama la guardia negó a la sesión tanto compilar.py como el lector, por ser guiones cambiados en la rama, y los lanzó Aleks con «!» (F17-HISTORIAL.md §7, punto 6). Ahora los dos son idénticos a los de main: por eso la 0.0 lo mide antes de nada.
> - Aleks abre una prueba gratuita nueva de FTMO (MetaTrader 5, Swing, 100.000 USD; docs/runbooks/DEMO-FTMO.md, «Una vez», paso 1) y entra con ella en MetaTrader antes de pegar este encargo. Dura 14 días.
>
> PARADAS (no se relanza ni se ajusta nada para pasar)
> - Una FALSA en la 0.0 que cambie el encargo.
> - El exportador se niega (la cuenta no es DEMO, un día de otro mes) o termina con algo distinto de «ExportarTicksFTMO: terminado».
> - El control de un mes no cuadra con broker_offset_base y broker_dst del registro, o el lector sale con error o con una traza (un control de más o de menos en la carpeta, un fichero que no es suyo, ticks de Dukascopy que faltan en disco, el calendario de cierres).
> - La compilación no dice «0 errors, 0 warnings» para los dos, o el sha256 de la fuente que dice el log no es el del fichero commiteado.
> - La guardia niega un guion NUEVO del scratchpad (el de validar los manifiestos): PARADA corta con el guion pegado, para que el consultor lo revise y lo lance Aleks. Y cualquier otra negativa que no proponga ella misma la forma alternativa (docs/runbooks/DECISIONES-DE-PROCESO.md, entrada del 2026-10-21). Una guardia no se rodea.
> No es PARADA: que un mes salga NO CUBRE (por ejemplo, porque el servidor ya no guarde ticks tan atrás). Es un resultado; se apunta con sus puntos (a) a (d2) y se sigue con el mes siguiente. Tampoco lo es que la guardia niegue a la sesión un comando que es código de main (la instalación o el lector): lo lanza Aleks con «!».
>
> FASE 0 (skill fase-cero y agente auditor-encargo)
> 0.0 · Afirmaciones del consultor. Mide cada una y márcala CIERTA, FALSA o MATIZ con su evidencia antes de hacer nada más. Las de la guardia se miden sin ejecutar el comando, pasándole a .claude/hooks/guardia.py el JSON de la llamada escrito con Write en el scratchpad.
>  1. La base de arriba, entera. (El registro de cierre de xdist en HISTORIA dice 24.048 bytes de PROJECT_STATE; lo medido en e18477df son 23.774.)
>  2. tools/mql5/ExportarTicksFTMO.mq5 lleva VERSION_SCRIPT "1.01" y tools/mql5/GrabarTicksFTMO.mq5, "1.0"; su sha256 es el que dicen los logs de docs/validation/anexos/F17-HISTORIAL/ExportarTicksFTMO.log y anexos/F17-ORDENES/GrabarTicksFTMO.log.
>  3. El comando de instalación junta los dos de los runbooks en una llamada del subcomando herramienta: «uv run python src/botsito/mql5bridge/compilar.py herramienta --repo . --metaeditor "<ruta de MetaEditor64.exe>" --salida docs/validation/anexos/F17-CORRIDA-HISTORIAL --instalar "<carpeta de datos del terminal>" tools/mql5/ExportarTicksFTMO.mq5 tools/mql5/GrabarTicksFTMO.mq5». Admite varias fuentes, crea la carpeta de --salida si no existe, exige que cada .mq5 esté en el índice de git, deja un .log por fuente en --salida y los .ex5 en MQL5\Scripts\Botsito\ del terminal, solo si la puerta pasa.
>  4. La guardia, con compilar.py, el lector y los dos .mq5 idénticos a los de main. Mide, uno por uno, si deja a la sesión: (a) el comando de 0.0.3; (b) «uv run python scripts/leer_historial_f17.py data/f17/2026-04 --salida <fichero fuera del repo>»; (c) sha256sum y el recuento de filas y del fin de línea sobre data/f17/<mes>/*.csv; (d) un guion nuevo del scratchpad que importe validar_manifiesto y control_cuadra_con_registro de scripts/leer_historial_f17.py. Lo que niegue de (a), (b) y (c) lo lanza Aleks con «!» en el cuadro de Claude Code, con las rutas entre comillas; (d), como dicen las PARADAS. Dilo todo junto al acabar la 0.0, para que Aleks sepa qué le toca.
>  5. scripts/leer_historial_f17.py tiene dos formas, «<carpeta> --salida <fichero>» y «--control-dukascopy --salida <fichero>», y --salida es obligatoria; decide por el nombre de cada CSV antes de abrirlo y sale con 2 ante un día que no sea de construcción o ante cualquier fichero que no sea suyo; exige exactamente un F17_control_*.csv por carpeta; no lee el manifiesto de data/manifests/f17/; y no imprime ninguna fila del puente.
>  6. Los meses de construcción de knowledge/cases/criterio_fidelidad.yaml son enero, abril, julio y agosto de 2026, y los cuatro tienen manifiesto de ticks de Dukascopy en data/manifests/ticks/. El lector abre esos ticks de Dukascopy siempre, antes de calcular ningún punto, desde la carpeta de datos que diga la configuración: verifica que los cuatro están en disco y enteros, por recuento y sin abrirlos. Si falta alguno, dilo antes de F2.
>  7. knowledge/cuentas/cierres/ftmo-2step-swing-100k.yaml cubre los cuatro meses (del 2025-01-09 al 2026-10-07).
>  8. data/manifests/f17/ no existe todavía y data/f17/ tampoco (o está vacía): es la primera corrida. Si hay algo, dilo antes de seguir.
>  9. tests/unit/test_manifiestos_f17.py recorre data/manifests/f17/*.yaml y valida cada uno con validar_manifiesto, que solo mira el esquema: no recalcula control.cuadra ni mira el disco. Un .yaml commiteado bajo data/manifests/ no se puede modificar, borrar ni renombrar (hook pre-commit y knowledge validate), y el esquema no admite campos de más.
>  10. Un fichero sin seguir dentro del repo impide sellar: los .log de la instalación se estadian antes de su make check, y las salidas del lector van primero fuera del repo y entran a los anexos estadiadas.
>  11. docs/validation/anexos/F17-HISTORIAL/ y F17-ORDENES/ no se tocan.
>  12. PROJECT_STATE.md pesa 23.774 bytes (tope 25.000).
> Después, la fila de HOLDOUT-EXPOSICIONES del día, estadiada antes del primer make check: cada make check calienta con el M1 de marzo y de junio (PROJECT_STATE, «Technical Debt»), por recuento y sin fechas. La fase 0 va en su commit. No hay PARADA de fase 0 si las doce salen CIERTA o MATIZ que no cambia el encargo.
>
> QUIÉN HACE QUÉ
> - Aleks, en MetaTrader: lanza el exportador mes a mes, copia los ficheros y lanza el grabador. La sesión le da cada paso exacto, copiado del runbook, y espera. Y lanza con «!» lo que la guardia niegue de 0.0.4 (a), (b) y (c); cada comando para «!» va en un mensaje aparte, solo, listo para copiar.
> - La sesión: todo lo demás (git, make check, manifiestos, informe, push).
> - Al abrir y al entregar la rama, pídele a Aleks el porcentaje de uso semanal del plan que le da /usage y apúntalo en el informe con la hora. Es una medida que quiere Aleks; no hay que buscarle fuente en el repo.
>
> FASES
> F1 · Instalar. Antes, Aleks confirma que en MQL5\Files del terminal no hay ningún fichero F17_*, F17G_* ni F17M_*; si los hay, los mueve a una carpeta propia (runbook F17-ORDENES.md, «Las pruebas»). Después, el comando de 0.0.3 con las dos rutas que te dé Aleks (MetaEditor64.exe y la carpeta de datos del terminal, la de Archivo → Abrir carpeta de datos). Los dos logs, en docs/validation/anexos/F17-CORRIDA-HISTORIAL/, con «0 errors, 0 warnings» y con el sha256 de la fuente igual al de sha256sum del fichero commiteado. Commit propio, con su make check.
>
> F2 · Exportar (Aleks; runbook F17-HISTORIAL.md, «Cada vez: ejecutarlo»). En este orden, un mes entero cada vez: enero (InpDesde 2026.01.01, InpHasta 2026.01.31), abril (2026.04.01 a 2026.04.30), julio (2026.07.01 a 2026.07.31) y agosto (2026.08.01 a 2026.08.31). Tras cada «ExportarTicksFTMO: terminado», y antes de lanzar el mes siguiente, Aleks copia de MQL5\Files a data/f17/<AAAA-MM>/ los F17_<día>_ticks.csv y F17_<día>_m1.csv de ese mes y el F17_control_*.csv más reciente, que es el de esa ejecución, tal cual, sin abrirlos con Excel ni renombrarlos, y nada más en esa carpeta. Apunta cuánto tarda cada mes (el runbook dice que no está medido).
>
> F3 · El grabador (Aleks; runbook F17-ORDENES.md, «Cada vez: el grabador»). Cuando acabe el último mes (el runbook pide el historial primero y recomienda exportar sin otros scripts corriendo), Aleks arrastra GrabarTicksFTMO a un gráfico de EURUSD y lo deja corriendo toda la prueba. En el informe solo se apunta la hora de arranque y que aparece el primer F17G_*.csv entero al cerrar la hora (por el nombre; no se abre). El número de la cuenta que apunta su control no se copia a ningún sitio del repo.
>
> F4 · Congelar, antes de leer ningún tick ni ninguna vela.
>  a) La fila de HOLDOUT-EXPOSICIONES del día, que nombre la rama y declare la clase de lo que se va a leer, sin fechas: los ticks y la M1 de FTMO de los cuatro meses de construcción (comprobado antes con casos_reservados(repo), como manda CLAUDE.md para el material de desarrollo); los ticks de Dukascopy de esos meses, que el lector abre; y que el fichero del primer día de cada mes trae las últimas horas del mes anterior en el reloj del servidor, que el lector descarta sin usar (respuesta del consultor a la PARADA 3 de trabajo/f17-historial, punto 0). El recuento de filas descartadas solo existe después de leer: se declara ese mismo día en una fila nueva, sin editar la anterior.
>  b) El control de cada mes sí se abre aquí: es lo único que se lee antes de congelar, y no trae precios (relojes, lo pedido y recuentos por día). Comprueba que sus filas desde y hasta son las del mes de su carpeta.
>  c) La descarga. Si el control de un mes trae algún dia_*_error distinto de 0, Aleks relanza ese mes UNA vez, antes de congelar: los ficheros nuevos sustituyen a los anteriores en data/f17/<AAAA-MM>/, con un solo control en la carpeta, y el control anterior se guarda fuera del repo y se cuenta en el informe. Se decide solo por esas filas de error, nunca por nada que se haya visto de los ticks. Si tras el relanzamiento sigue habiendo errores, se congela como está y se dice. Decisión del consultor: después de commitear un manifiesto, ese mes no se vuelve a exportar en esta rama.
>  d) Un manifiesto por mes en data/manifests/f17/, escrito a mano según el esquema, validado con validar_manifiesto y con control.cuadra calculado con control_cuadra_con_registro (0.0.4 d), no a ojo. Son inmutables tras el commit: revísalos antes. Commit propio.
>
> F5 · Leer. Para cada mes: «uv run python scripts/leer_historial_f17.py data/f17/<AAAA-MM> --salida <fichero fuera del repo>». Antes de estadiar cada salida en docs/validation/anexos/F17-CORRIDA-HISTORIAL/, comprueba que no lleva ningún precio ni la fecha de ningún día que no sea de construcción. En el informe, una tabla por mes con los puntos (a), (b), (c), (d1) y (d2), su mínimo del yaml y el veredicto CUBRE o NO CUBRE; la línea del control; cuántas filas descartó, por mes vecino y sin fechas de día; y, solo de los meses que cubran, el spread por hora y la diferencia mediana con Dukascopy que da el lector. Copia lo que da el lector: no promedies meses y no interpretes.
>
> F6 · «Lo visto», al estilo de ADR-0098 §5 y ADR-0099 §8: una sección del informe que liste cada cifra de FTMO que esta rama ha puesto a la vista (los veredictos, los spreads por hora, las diferencias), para que el ADR de Aleks que resuelva la salida C la declare (ADR-0070, punto 4). Ninguna se usa aquí para cambiar nada.
>
> PARADA FINAL, antes del revisor
> Con los cuatro veredictos, para que el consultor aplique la regla del puente y decida qué se le pide al grabador. Entrega la tabla de F5, «Lo visto», las desviaciones y tus propuestas para la orden de cierre con sus bytes (la F de PROJECT_STATE, la entrada A.5 y el estado de R4.7 de la hoja de ruta, la fila F:F17 y la fila de ERRORES-RECURRENTES). PROJECT_STATE no puede crecer: di cuántos bytes entran y cuántos salen.
>
> DESPUÉS DE LA RESPUESTA
> Aplícala punto por punto (skill fase-cero), empuja como fix/f17-corrida-historial y espera la CI de Linux, con un solo fallo aceptado (test_state_check_ok_on_real_repo, por el nombre fix/); dame el número del run. Si se cancela instalando ffmpeg, gh run rerun <run> y lo dices. Pasa el revisor (agente revisor), con este alcance además del suyo: que ningún manifiesto afirme algo que su control no dice; que ninguna salida commiteada lleve un precio o el número de la cuenta; que ni el informe ni los anexos escriban la fecha de un día de un mes reservado, tampoco la de un día de borde (el hallazgo que ya costó una pasada en trabajo/f17-historial); que la fila de HOLDOUT de cada día sea anterior a la primera lectura de ese día; y que el informe no diga de ningún mes más de lo que su veredicto sostiene. Pega su informe al final y lo que hiciste con cada hallazgo.
>
> INFORME
> docs/validation/F17-CORRIDA-HISTORIAL.md: la base, la 0.0 con su evidencia, el auditor, cada fase con lo medido, el uso del plan, las desviaciones, «Lo visto», «Para la orden de cierre» y el estado al final. Cada día que corra un make check lleva su fila de HOLDOUT que nombre la rama.
>
> Termina con: «Rama lista para revisión, NO cerrada.»

## Respuesta del consultor a la PARADA 1 (2026-12-04, 00:10, hora de Lima)

Pegada por Aleks. Copiada tal cual.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 1 de trabajo/f17-corrida-historial (2026-12-04, 00:10, hora de Lima). Cópiala tal cual al informe, en su sección de la PARADA 1. Esta noche solo se copia y se commitea con su make check: Aleks se va a dormir y los pasos 0.a a 0.c los hace mañana. Cuando el commit esté sellado, la rama queda esperando a Aleks, y ese es el punto en el que puede arrancar el diagnóstico sin rama NOCHE-2026-12-04 que viene en el mensaje siguiente.
>
> 0. La M1 que no sale: opción (a), con este procedimiento y esta regla, escritos antes de volver a exportar nada.
>    Por qué: la documentación de MQL5 de CopyRates (mql5.com/en/docs/series/copyrates, leída por el consultor el 2026-12-04) dice que la función devuelve -1 si se piden datos fuera de TERMINAL_MAXBARS, el máximo de barras del gráfico; y el ajuste solo se aplica al reiniciar el terminal. Con 100.000 barras de M1, abril queda fuera. No es relanzar para pasar el criterio: no se ha leído ningún tick ni ninguna vela, no se ha calculado ningún punto, y la decisión sale solo del control (dia_*_m1 = -1 en los 30 días) y de un ajuste del terminal. docs/plan/F17-HISTORIAL.yaml no se toca.
>    Lo visto antes de decidir, para «Lo visto»: solo el control de la primera exportación de abril (recuentos de ticks por día, errores, el desfase del servidor y la duración). Ningún precio.
>    a) Mañana, Aleks mira primero el valor de «Max bars in chart» (Tools → Options → Charts) y te lo dice; después lo pone en «Unlimited», cierra MetaTrader, lo vuelve a abrir, espera la conexión en verde y abre un gráfico de EURUSD en M1. Apunta en el informe el valor de antes y el de después, dichos por Aleks: el control no los guarda. Si el valor ya era «Unlimited», no es PARADA: se sigue con (b) y (c), y decide la regla de (d).
>    b) Antes de relanzar, lo de la primera exportación sale de en medio y se conserva: Aleks mueve todo el contenido de data\f17\2026-04\ a una carpeta fuera del repo (Desktop\f17-descartado\2026-04-intento-1\) y, en MQL5\Files, mueve los F17_* que haya a MQL5\Files\intento-1\. La carpeta data\f17\2026-04\ queda vacía. En el informe se cuenta por recuento qué se apartó y por qué; ese control no va a ningún manifiesto.
>    c) Aleks relanza abril una vez (InpDesde 2026.04.01, InpHasta 2026.04.30), comprobando las dos casillas antes de pulsar OK, y copia los ficheros y el control nuevo como en F2.
>    d) La regla de la M1, para abril y para los otros tres meses, decidida solo con las filas dia_*_m1 y dia_*_error del control en los días laborables (los fines de semana con 0 ticks y sin M1 son lo esperado y no cuentan): si algún laborable trae M1 menor o igual que 0, ese mes se relanza UNA vez más por este motivo, porque la primera petición puede haber servido solo para que el terminal baje la serie; lo anterior se aparta igual que en (b). Si tras ese segundo intento sigue faltando, no hay tercero: PARADA, y entonces se elige (b), el exportador 1.02 en su propia rama. Este relanzamiento por la M1 es aparte del de F4c por errores de descarga de ticks, que sigue como estaba.
>    e) De cada control (también del apartado), apunta en el informe primera_m1_servidor_s y primera_m1_terminal_s pasadas a fecha: dicen hasta dónde llega la serie en el servidor y en el terminal, y son metadatos, no precios.
>    f) Para «Para la orden de cierre», una línea de Technical Debt: el exportador llama a CopyRates una sola vez, sin reintento, y no guarda en el control ni el código de error ni TERMINAL_MAXBARS; y el runbook F17-HISTORIAL.md no avisa del ajuste «Max bars in chart». No se arregla en esta rama.
>
> 1. El orden: de acuerdo. Abril queda primero; siguen enero, julio y agosto. Decláralo como desviación (la ventana de entradas traía las fechas de abril y se aceptaron).
>
> 2. El grabador: como dice el encargo, después del último mes. Solo si se llega a (b) por el punto 0.d se arranca en ese momento, para no perder días de la prueba.
>
> Mañana, cuando Aleks escriba, dale los pasos de 0.a a 0.c uno por uno y espera en cada uno.

## Precisión del consultor a la regla de 0.d, sobre el 1 de enero (fechada por el consultor el 2026-12-04, 09:10)

Pegada por Aleks. Copiada tal cual. La hora es la que escribe el consultor; llegó a la sesión antes
de las 09:08 del reloj de la máquina (hora de Lima).

> Del consultor, sobre el 1 de enero (2026-12-04, 09:10). Sustituye a cualquier mensaje anterior mío sobre relanzar enero. Cópialo al informe junto a la regla de 0.d.
>
> Enero NO se relanza. La regla de 0.d estaba mal escrita por el consultor: decía «días laborables» y tenía que decir «los días que cuenta el criterio», que es lo que ya fija docs/plan/F17-HISTORIAL.yaml (dias.regla: los laborables de cada mes menos los días con algún cierre del calendario de cierres de FTMO que toque la ventana de ese día). Con esa definición, que es anterior a cualquier dato de FTMO, el 1 de enero no entra: el calendario commiteado lo da cerrado entero.
>
> La regla queda así, para los cuatro meses: se relanza un mes una vez más si algún día de los que cuenta el criterio trae M1 menor o igual que 0 o un error de descarga distinto de 0. Los fines de semana y los días con cierre en el calendario no cuentan. No cambia nada más de 0.d ni de F4c.
>
> Lo visto al precisarla, para «Lo visto»: el control de enero (0 ticks y M1 0 el día 1, error 0; ningún precio). La precisión no sale de ese dato: alinea la regla con la definición de días del yaml y con el calendario de cierres, los dos commiteados antes. Aplícala con el calendario del repo, no a ojo: si algún otro día de enero que el criterio sí cuenta trae M1 ≤ 0 o error, entonces sí se relanza.
>
> Para la fila de ERRORES-RECURRENTES del cierre, error del consultor: escribió una regla de relanzamiento sobre «laborables» sin copiar la definición de días ya pre-registrada en el yaml. Lección: una regla nueva sobre una pieza con criterio pre-registrado usa las definiciones de ese criterio, no otras parecidas.

## Respuesta del consultor a la PARADA 2 (fechada por el consultor el 2026-12-04, 09:30, hora de Lima)

Pegada por Aleks. Copiada tal cual. La hora es la que escribe el consultor; llegó a la sesión antes
de las 09:27 del reloj de la máquina.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> RESPUESTA DEL CONSULTOR A LA PARADA 2 de trabajo/f17-corrida-historial (2026-12-04, 09:30, hora de Lima). Cópiala tal cual al informe y aplícala. Aleks está fuera unas seis horas.
>
> 0. El guion de los manifiestos: opción (b), la forma que propone la guardia (rutas literales de ficheros por argumento), declarada en el informe. La regla del consultor del 2026-10-21 permite seguir la forma que la propia guardia propone, declarándolo; y lo que pedía el encargo, que el guion lo revise alguien que no lo escribió, queda hecho: el consultor ha leído manifiesto_f17.py entero (sha256 87665b0e…d023, el pegado en la PARADA). Revisión: mide bytes, sha256, filas y fin de línea sin imprimir contenido; usa leer_control, control_cuadra, control_cuadra_con_registro, sufijo_de y validar_manifiesto del lector de main; exige un solo control; escribe fuera del repo. Aprobado con estos cuatro cambios, y ninguno más:
>    a) Cada fichero de ticks y de M1 tiene que llamarse F17_<mes>-…, con <mes> el del argumento; y las filas desde y hasta del control tienen que caer dentro de ese mes. Si no, PARA con código 2 y no escribe nada.
>    b) Un fichero vacío (0 bytes) es PARA con código 2, no una fila con filas = -1.
>    c) Si cuadra es False o validar_manifiesto devuelve algún problema, imprime el motivo, sale con código 2 y NO escribe el YAML.
>    d) Al recibir los ficheros por argumento se pierde la comprobación de que en la carpeta no hay nada más. Se repone así: el guion recibe además el número de ficheros esperado y se niega si no coincide con los argumentos; y tú, antes de lanzarlo, listas la carpeta del mes por nombres y apuntas en el informe que el recuento del listado, el de los argumentos y el de la tabla de F2 son el mismo (enero 43, abril 45, julio 47, agosto 43).
>    Apunta en el informe el sha256 del guion final y pégalo entero en un anexo del informe, para que el revisor y el consultor lo vean.
> 1. Después, como proponías: revisas cada YAML, lo vuelves a validar con el guion de la fase 0, lo copias a data/manifests/f17/ y haces el commit propio con su make check. Antes de commitear, comprueba a mano en un mes (abril) tres ficheros elegidos por posición (el primero, el del medio y el último de la lista): que el sha256 y los bytes del manifiesto son los que da sha256sum y el tamaño del fichero. Los manifiestos son inmutables tras el commit.
> 2. Si la guardia niega también la forma con rutas literales, entonces sí es PARADA y esperas a Aleks: no pruebes una tercera forma.
> 3. Para la fila de ERRORES-RECURRENTES del cierre: el encargo mandaba PARADA con Aleks lanzando el guion, sin prever que la guardia propondría una forma que la sesión puede seguir sola.

## Decisión adelantada del consultor para la PARADA FINAL (fechada por el consultor el 2026-12-04, 09:20, hora de Lima)

Pegada por Aleks. Copiada tal cual. La hora es la que escribe el consultor; llegó a la sesión
después de la respuesta a la PARADA 2 y antes de las 09:45 del reloj de la máquina.

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> DECISIÓN ADELANTADA DEL CONSULTOR PARA LA PARADA FINAL de trabajo/f17-corrida-historial (2026-12-04, 09:20, hora de Lima; escrita antes de F5, sin haber visto ningún tick, ninguna vela ni ningún punto del criterio). Cópiala tal cual al informe, en la sección de la PARADA final. Aleks estará fuera unas seis horas: con esto la rama no espera al consultor si todo sale limpio.
>
> 1. La regla del puente se aplica A LA LETRA y POR MES, y la aplicas tú, de forma mecánica: para cada mes que CUBRA, con la diferencia mediana que da el lector para ese mes, la regla de docs/plan/F17-HISTORIAL.yaml (solo_si_cubre.diferencia_mediana.lectura): si la diferencia es negativa, vale la fila spread_menos_1 o spread_menos_2 de docs/plan/PUENTE-TECHO.yaml cuyo número sea el mayor que no pase de su valor absoluto; si no es negativa, ninguna. Una tabla, un mes por fila: la diferencia, la fila que da la regla (o «ninguna») y los días sobre los que sale (julio y abril salen de menos días de Dukascopy: dilo en la fila).
>    No se junta nada: ni media, ni mediana, ni «lo más frecuente» entre meses. ADR-0099 §5 habla de una sola diferencia y no dice cómo se combinan los meses; cómo se combinan, si hace falta, lo decide el ADR de Aleks que resuelva la salida C, declarando lo visto. Es diagnóstico: ninguna cifra cambia un valor.
> 2. El grabador sigue corriendo. Qué se le pide y cómo se compara su spread con el de Dukascopy se decide en su propia rama, con este informe delante. Esta rama no lo decide.
> 3. Si F4, F5 y F6 salen sin ninguna de las PARADAS del encargo, NO esperes al consultor: escribe la sección de la PARADA final con lo que el encargo pide (la tabla de F5, la del punto 1, «Lo visto», las desviaciones y «Para la orden de cierre» con sus bytes), y sigue con «Después de la respuesta»: push como fix/f17-corrida-historial, la CI de Linux, el revisor con su alcance, y la entrega. Termina con «Rama lista para revisión, NO cerrada.» y no cierres.
> 4. Siguen siendo PARADA, y ahí sí esperas: que el lector salga con error o con traza; que el control de un mes no cuadre con el registro; que una salida lleve un precio o la fecha de un día que no es de construcción; que un manifiesto no valide; y cualquier negativa de la guardia o del clasificador que no proponga la forma alternativa. Que un mes salga NO CUBRE no es PARADA: es un resultado, se apunta y se sigue.
> 5. El uso del plan al entregar queda «pendiente de Aleks»; lo apunta él al volver. El de la apertura fue 64 % semanal a las 22:18 del 2026-12-03; a las 09:16 del 2026-12-04, con la exportación hecha, 71 %.
> 6. Para «Para la orden de cierre», además de lo ya apuntado: la desviación del orden de los meses, el intento rechazado de las 08:49 (el exportador se negó sin pedir nada), las dos precisiones del consultor a la regla de relanzamiento con sus errores, y esta decisión adelantada.
