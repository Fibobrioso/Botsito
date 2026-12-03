# Encargo · trabajo/preparacion-sesion-9

Dado por Aleks (consultor) el 2026-12-02, para correr esa noche sin supervisión. Copiado tal cual:

> Modelo: Opus 5.5 · Esfuerzo: alto
>
> Encargo del consultor (2026-12-02, para correr esta noche sin supervisión): rama trabajo/preparacion-sesion-9, tramo R4 (R4.6 de docs/plan/HOJA-DE-RUTA.md; la F de la Next Action). Ábrela con la skill abrir-rama, riesgo alto (toca engine/), y copia este encargo tal cual en docs/encargos/trabajo-preparacion-sesion-9.md. Tag previsto al cerrar: F39y (no lo crees). Esta noche la rama hace la FASE 0 completa y el pago de la deuda de las láminas, y termina en PARADA: el resto (preguntas, bloque de días, mirador, hoja 09 y láminas) lo decido yo con lo que midas, en la respuesta a esa PARADA. No se graba nada hasta R4.7.
>
> BASE (compruébala con git al abrir): main y origin/main en e8d22ea0, commit de estado sobre el merge 73b5e705, tag stable/F39x-activar-respuestas; CI de main sobre e8d22ea0, run 46996965839, success (con un gh run view suelto); ninguna otra rama local ni remota; PROJECT_STATE en 24.764 bytes. Si algo no cuadra, PARADA antes del primer commit.
>
> OBJETIVO, en una frase: medir todo lo que necesito para decidir la preparación de la sesión 9 y dejar pagada la deuda «`motor laminas` no dibuja las esperas de ADR-0097».
>
> POR QUÉ ESTE ORDEN (lo encontró el auditor del consultor y lo he comprobado en el repo): `motor laminas` corre con una cuenta por mes (cli.py, motor_laminas), y en esa cuenta la sesión 2026-07-13 de 07 a 11 está frenada por RN-032 y el bot no coloca nada (anexos/RECORRIDA-CONSTRUCCION-3/frenos-julio.txt); lo mismo pasa con otras sesiones de julio desde el 10. La pregunta que manda en la sesión 9 (A-35 y A-43 sobre 07-07 y 07-13, R4.6) no se puede enseñar con esa lámina. Antes de elegir preguntas, días y láminas hay que medirlo.
>
> QUÉ NO CAMBIA
> La spec, parametros.yaml, ambiguedades.yaml, el feedback, la evidencia, knowledge/, el holdout, las guardias, .claude/, el Makefile, pyproject.toml y uv.lock. Ninguna decisión del motor: solo el dibujo de las láminas. Ninguna corrida del arnés sobre toda la construcción (decidiré en la PARADA si hace falta y con qué estatus, ADR-0070 §3). Ningún fotograma abierto. Informes cerrados y sus anexos (RECORRIDA-CONSTRUCCION-3, ACTIVAR-RESPUESTAS-2026-12-02, ACTIVAR-SESION-08, LAMINAS, LAMINAS-7B, VIDEO-JULIO, PREPARACION-SESION-7): no se tocan. HOJA-DE-RUTA.md no se toca. scripts/transcribir_sesion.py no se toca esta noche.
>
> CONTRATO
> rama: trabajo/preparacion-sesion-9
> riesgo: alto  # toca engine/laminas.py y prepara una sesión con el trader
> artefacto: docs/validation/PREPARACION-SESION-9.md
> tramo: R4
> rutas_permitidas:
>   - contrato.yaml
>   - docs/encargos/trabajo-preparacion-sesion-9.md
>   - docs/validation/PREPARACION-SESION-9.md
>   - docs/validation/anexos/PREPARACION-SESION-9/
>   - docs/validation/HOLDOUT-EXPOSICIONES.md
>   - docs/state/HISTORIA.md
>   - PROJECT_STATE.md
>   - src/botsito/engine/laminas.py
>   - src/botsito/engine/laminas_svg.py
>   - tests/unit/test_laminas.py
>   - tests/unit/test_laminas_svg.py
>   - tests/unit/test_laminas_registro.py
>   - docs/adr/0097-la-orden-cuyo-0-queda-del-lado-malo-espera.md
> rutas_protegidas:
>   - knowledge/
>   - data/manifests/
>   - docs/plan/
>   - docs/spec/
>   - docs/sesion-7/
>   - .claude/
>   - scripts/
>   - Makefile
>   - pyproject.toml
>   - uv.lock
>   - docs/validation/anexos/RECORRIDA-CONSTRUCCION-3/
>   - docs/validation/anexos/RECORRIDA-CONSTRUCCION-2/
>   - docs/validation/anexos/PREPARACION-SESION-7/
>   - docs/validation/anexos/LAMINAS-7B/
>   - docs/validation/anexos/ACTIVAR-RESPUESTAS-2026-12-02/
> comprobaciones:
>   - make check > make-check.log 2>&1
> Si una medida pide otra ruta, PARADA; no se amplía el contrato sin mí.
>
> LO QUE SE PUEDE MIRAR (CLAUDE.md, «Que se puede mirar y que no»)
> Los días, solo por la compuerta (casos_reservados y casos_ocultos), contando, sin imprimir ids de ocultos. Ninguna transcripción cruda; lo que dijo el trader, de knowledge/evidence/, knowledge/feedback/, los informes y la CLI filtrada. Ningún fotograma. Cada `motor decisiones`, `motor laminas` y make check calientan con el M1 de marzo y el de junio: fila de HOLDOUT-EXPOSICIONES del día, estadiada antes de la primera corrida o del primer make check. En lo que se commitea, ninguna fecha reservada ni ningún resultado de operación (ni R, ni PnL).
>
> FASE 0 (skills fase-cero y auditor-encargo)
> 0.0 · Afirmaciones del consultor. Mide cada una, CIERTA / FALSA / MATIZ con su evidencia:
>  1. La base de arriba, entera.
>  2. PROJECT_STATE.md, Technical Debt: «`motor laminas` no dibuja las esperas de ADR-0097 (ACTIVAR-SESION-08.md). Dueño: la rama que genere las láminas de la sesión siguiente.»
>  3. parametros.yaml: orden_stop_lado_malo = espera (DEFAULT_AMBIGUOUS); toma_antes_de_la_ventana = no_cuenta (CONFIRMED); spec_manifest.yaml en 19.1.6.
>  4. `motor laminas` corre sobre la misma corrida que `motor decisiones`: toda la construcción y la cuenta por mes (docstring de motor_laminas en cli.py); ninguno de los dos admite la cuenta diaria (la de motor decisiones está en G.2 de la hoja de ruta). `motor decisiones` escribe en --carpeta dentro de data/ y admite --meses y --bitacora.
>  5. anexos/RECORRIDA-CONSTRUCCION-3/frenos-julio.txt da 2026-07-13 07-11 frenada por RN-032.
>  6. Las láminas leen los no envíos de ADR-0081 y no la lista de esperas (ACTIVAR-SESION-08.md, hacia :487-490 y :1101-1102; docs/validation/LAMINAS.md, hacia :148 y :426; ADR-0097, «Impacto», hacia :162-163).
>  7. zonas.py y primitivas.py nombran laminas.py solo en comentarios de «SOLO REGISTRO»: ningún módulo del motor que decide importa engine/laminas.py.
>  8. ADR-0093 §3 a) a c) y cobertura_material de knowledge/cases/kit/config.yaml; con §3 b) quedan fuera 2026-01-02, 2026-04-01, 2026-07-01 y 2026-08-03.
>  9. anexos/PREPARACION-SESION-7/dias_d3.py lleva sus candidatas fijas en el código y lee la «posible M» de anexos/RECORRIDA-CONSTRUCCION-2; anexos/LAMINAS-7B/compuerta_7b.py y h4_cargadas.py existen.
>  10. ACTIVAR-SESION-08.md, «Para la sesión siguiente (R4.6)» (hacia :720-749), y ACTIVAR-RESPUESTAS-2026-12-02.md (hacia :1321) dan las candidatas y las herencias (S-1 de A-35 con A-43 sobre 07-07 y 07-13; S-4 de A-58 con 07:28; A-48 con la zona de control validada; B-15; los días gastados 2026-04-24 y 2026-04-15; las reservas 2026-01-22 y 2026-07-16).
>  11. A-20 está RESUELTA, y LAMINAS-7B.md (respuesta del consultor, punto 4) dice que no se vuelve a preguntar cuántas zonas de control.
>  12. VIDEO-JULIO.md: 65 fotogramas localizados y tres declaraciones especiales (el H4 con velas de meses anteriores, la sesión de marzo y la vista de Analytics); 07-07 en v12; v13 con el tramo no citable 0:00:00-0:00:35; las reglas de la respuesta a sus PARADAS 1 (punto 0) y 4 (puntos 1 y 2).
>  13. PROJECT_STATE.md pesa 24.764 bytes (tope 25.000).
>  14. CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1 está puesta (mídelo con echo).
> 0.1 Herencias: busca «sesión 9», «sesion-09», «R4.6», «Para la sesión siguiente», «esperas», «07-07», «07-13», «B-15» en PROJECT_STATE, el final de HISTORIA (tail), docs/validation/ y docs/plan/. Todo lo que se deje a esta rama entra en el informe, con dónde lo resolvería yo.
> 0.2 LO QUE ENSEÑARÍA LA LÁMINA, sesión por sesión. Con `motor decisiones --bitacora`, para todas las sesiones de julio del 1 al 17 y para las candidatas de abril, enero y agosto: si la cuenta por mes deja al bot colocar algo, qué regla lo frena si lo frena, y qué contaría hoy su lámina (sin R). En especial 2026-07-07 07-11 y 2026-07-13 07-11.
> 0.3 LAS TRES SALIDAS para la pregunta fija, cada una con su coste medido (ficheros, líneas, tests, riesgo), sin escribir código: (a) que `motor laminas` y `motor decisiones` admitan la cuenta diaria (paga además la deuda de G.2); (b) preguntar sobre 07-13 sin lámina, solo con el replay del trader; (c) usar solo 07-07 y buscar otra sesión que sirva a A-35 con A-43 y que la cuenta por mes no frene. Tu recomendación, con su porqué, en una línea.
> 0.4 LAS CANDIDATAS: por cada una de 0.1 (A-35 con A-43, A-58, A-13 el margen, «qué ves como zona de control» sobre 2026-04-27 11-15, S-22, A-53, la reentrada con RN-019, B-10, A-59, A-48, B-15), de dónde sale (fichero:línea), qué dijo ya el trader (ids citables), qué está decidido, las filas que puede mover en julio y en total contadas sobre los anexos de RECORRIDA-CONSTRUCCION-3 (spec anterior: dilo, y marca las filas que la regla de toma_antes_de_la_ventana podría cambiar) y en qué parámetro cae cada opción. Cómo se citaría 07:28 de A-58 si no tiene id ev- ni fb-. Ninguna repregunta lo decidido (A-20).
> 0.5 LOS DÍAS: la compuerta de ADR-0093 §3 a) a c) sesión a sesión para todas las candidatas, con un guion de esta rama sobre el patrón de compuerta_7b.py y el criterio de 60 o más H4 cargadas (h4_cargadas.py), contada, excluyendo como día nuevo las sesiones ya operadas en la 7a y la 7b. Con el resultado de 0.2 al lado.
> 0.6 EL MIRADOR, solo la lista, sin abrir nada: los instantes que haría falta mirar para (a) qué hizo el precio antes de las 7 y qué tomó el trader en 07-07 y 07-13 y (b) el instante de cada orden del trader en las sesiones de julio candidatas. Primero los instantes que VIDEO-JULIO §3 ya abrió y los precios de ACTIVAR-RESPUESTAS-2026-12-02.md (hacia :688-690), que se reutilizan; después, los nuevos, localizados por la transcripción filtrada (con `--transcripcion` cuando haga falta la otra versión de v13), solo en v12 y v13, nunca en el arranque, el final de una grabación ni un hueco del ASR, nunca en los instantes ya declarados de v13, y comprobados contra knowledge/corpus/tramos_no_citables.yaml. Con las reglas de VIDEO-JULIO (PARADA 1, punto 0; PARADA 4, puntos 1 y 2) copiadas al lado.
> 0.7 Las esperas en las láminas: cómo dibuja hoy `motor laminas` los no envíos (fichero:línea) y de dónde sacaría la espera (la lista que registra el motor; fichero:línea), y la propuesta: dónde aparece en la lámina y la frase de la sustentación, en el idioma del trader y sin ids de reglas (RUMBO §3).
> Después de 0.0 a 0.7, commit con la apertura, la fase 0 y sus anexos.
> PARADA CONDICIONAL: si 0.0 da una FALSA que cambia la parte de esta noche (las afirmaciones 2, 3, 4, 6 o 7), o si 0.7 muestra que la espera exige tocar un fichero fuera de laminas.py y laminas_svg.py, PARADA aquí. Si no, sigue con F1.
>
> F1 · LAS ESPERAS EN LAS LÁMINAS (sin esperarme, con la propuesta de 0.7).
> - Solo src/botsito/engine/laminas.py y laminas_svg.py, y sus tests. Un test sintético que rompe en main (compruébalo con la skill comparar-con-main en un clon desechable).
> - Control: `git diff main --stat -- src` solo da esos dos ficheros, y la comprobación interna de motor laminas (la base con el recolector y sin él tienen que dar lo mismo) sigue pasando. Si el cambio pidiera tocar otro fichero de engine/, PARADA.
> - El recuadro de corrección en ADR-0097, «Impacto», que dice que desde esta rama las láminas sí dibujan la espera (fecha y rama; el cuerpo no se toca).
> - Una sola prueba real, en una carpeta temporal fuera del repo que se borra después: `uv run botsito motor laminas --sesiones <una sesión de construcción con espera, que eliges tú en 0.7> --salida <carpeta temporal>`. Abre su HTML, comprueba que la espera se ve, y en el informe di qué sesión era y qué se ve; los recuentos de láminas, solo por terminal. Repite la medida de b1 y del LaminaError de la Technical Debt sobre esa corrida (deben dar 0, como en LAMINAS-7B F2.2).
> - Commit propio.
>
> PARADA FINAL (no detiene la entrega): el informe docs/validation/PREPARACION-SESION-9.md con 0.0 a 0.7, F1, las desviaciones, los comandos tal como se ejecutaron y «Lo que necesito que decidas»: (1) la salida para la pregunta fija (0.3); (2) las dos o tres técnicas y el bloque de días que propones, con las filas y la compuerta; (3) si hace falta una corrida sobre toda la construcción con la spec vigente y para qué; (4) la lista del mirador. Push como fix/preparacion-sesion-9 y CI de Linux (el único fallo aceptado es el de state check por el nombre fix/; si se cancela instalando ffmpeg, gh run rerun). Revisor (agente revisor) con estos alcances: (1) 0.2 a 0.6 sin R ni fechas reservadas, y la compuerta contada; (2) F1: el test rompe en main, el diff de src solo en laminas*.py, el recuadro de ADR-0097 con el cuerpo intacto; (3) HOLDOUT-EXPOSICIONES. «Rama lista para la respuesta del consultor a la PARADA final, NO cerrada.»
>
> PARADAS DURANTE LA NOCHE (solo estas; el resto, sigue): las de la PARADA CONDICIONAL; un error de `motor laminas` en la prueba de F1; una negativa de la guardia a algo legítimo (el comando exacto en el informe para que lo lance Aleks con «!»; no se reescribe para que no lo vea); una corrida cortada por memoria (no se relanza; CLAUDE.md).
>
> REGLAS DE SIEMPRE: estadiar, make check a fichero, leer exit, «failed» y SELLO, y commitear. Nunca --no-verify, push --force, cherry-pick ni rebase. Nada escribe en el repo mientras corre make check.
