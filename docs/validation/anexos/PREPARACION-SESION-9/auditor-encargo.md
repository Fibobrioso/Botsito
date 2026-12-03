# Informe del auditor del encargo (subagente `auditor-encargo`, 2026-12-02), tal cual

Lanzado al empezar la fase 0, con la rama abierta en local y la apertura estadiada. Solo leyó.

## Auditoría del encargo · trabajo/preparacion-sesion-9 · 2026-12-02

Resumen: 27 afirmaciones; 21 ciertas, 0 falsas, 6 con matiz. 11 herencias no recogidas.
**Ninguna falsa afecta a lo de esta noche.** Las afirmaciones 2, 3, 4, 6 y 7 se sostienen, así que la PARADA condicional del encargo no salta por la 0.0. Además, el código apunta a que F1 cabe en `laminas.py`: la lista de esperas vive en el mismo objeto `c.ctx` del que `laminas.py` ya lee los no envíos.

### Afirmaciones

| # | Afirmación (literal o resumida del encargo) | Veredicto | Evidencia |
|---|---|---|---|
| 1 | La base: main y origin/main en e8d22ea0, commit de estado sobre el merge 73b5e705, tag stable/F39x-activar-respuestas, CI run 46996965839 success, ninguna otra rama local ni remota | CIERTA | `git rev-parse main origin/main` da e8d22ea0… dos veces. `git log -1 --format='%H %P'` da padre 73b5e705. El `^{commit}` del tag da 73b5e705 (el merge). `gh run view 46996965839` da `success`, `headSha` e8d22ea0…, rama main. `git branch -a`: main, la rama en curso y origin/main. `ls-remote --heads`: solo main |
| 2 | Technical Debt: «`motor laminas` no dibuja las esperas de ADR-0097 (ACTIVAR-SESION-08.md). Dueño: la rama que genere las láminas de la sesión siguiente.» | CIERTA | `git show main:PROJECT_STATE.md`, línea 155, literal (también en la estadiada, :155) |
| 3 | orden_stop_lado_malo = espera (DEFAULT_AMBIGUOUS); toma_antes_de_la_ventana = no_cuenta (CONFIRMED); spec en 19.1.6 | CIERTA | parametros.yaml:813, :838-839 (`estado: DEFAULT_AMBIGUOUS`, `valor: espera`); :912, :954-955 (`CONFIRMED`, `no_cuenta`); spec_manifest.yaml:11 `spec_version: "19.1.6"` |
| 4 | `motor laminas` corre sobre la misma corrida que `motor decisiones` (toda la construcción, cuenta por mes); ninguno admite la cuenta diaria (la de decisiones está en G.2); decisiones escribe en `--carpeta` dentro de data/ y admite `--meses` y `--bitacora` | CIERTA | Docstring en cli.py:2733-2735; `meses = list(criterio.construccion)` en cli.py:2769, sin `--meses`. Parsers en cli.py:3379-3416: ninguno lleva `--diagnostico-cuenta-diaria`. `--carpeta` es obligatoria y debe estar dentro de data/ (decisiones.py:62-76). G.2 en HOJA-DE-RUTA.md:841-844. Nota: `--bitacora` solo admite días de los `--meses` pedidos (cli.py:2676-2681) |
| 5 | frenos-julio.txt da 2026-07-13 07-11 frenada por RN-032 | CIERTA | frenos-julio.txt:20, `2026-07-13 07-11 \| 1 \| 0 \| 2 \| RN-032`. Es la corrida 1 de RECORRIDA-3, con toma_antes = cuenta. Con la spec de hoy lo confirma ACTIVAR-RESPUESTAS-2026-12-02.md:1119-1121: «la del 07-13 no existía, porque ese día el freno de la cuenta no dejaba poner ninguna orden» |
| 6 | Las láminas leen los no envíos de ADR-0081 y no la lista de esperas | CIERTA | ACTIVAR-SESION-08.md:487-490 y :1101-1102; LAMINAS.md:148 y :426; ADR-0097:162-163. En el código: `laminas.py:302` lee `c.ctx.no_enviadas` y ningún `esperas` (grep vacío). La lista está en el mismo contexto (`primitivas_broker.py:177-182`), y decisiones.py:504-509 ya la lee así |
| 7 | zonas.py y primitivas.py nombran laminas.py solo en comentarios «SOLO REGISTRO»; ningún módulo del motor importa laminas.py | MATIZ | Los imports son correctos: solo cli.py:2748 y laminas_svg.py:22. Pero también nombran las láminas primitivas.py:221 (un comentario sin «SOLO REGISTRO») y domain/estructura_m1.py:158 (un docstring «REGISTRO de RN-009 (rama trabajo/laminas…)»). Son comentarios: no cambian el fondo |
| 8 | ADR-0093 §3 a)-c) y cobertura_material; con b) quedan fuera 2026-01-02, 2026-04-01, 2026-07-01 y 2026-08-03 | CIERTA | ADR-0093:76-85 (b, :80-82, nombra los cuatro días); config.yaml:64-115 (tramos de enero, abril, julio del 1 al 17 y agosto) |
| 9 | dias_d3.py lleva sus candidatas fijas y lee la «posible M» de RECORRIDA-2; compuerta_7b.py y h4_cargadas.py existen | MATIZ | Lo afirmado es cierto: dias_d3.py:31 y :33 (`CANDIDATAS = {`); compuerta_7b.py:35 también lee RECORRIDA-2. Pero la línea base vigente es RECORRIDA-3 (PROJECT_STATE.md:28), y las líneas con «posible M» no coinciden: `grep -c "posible M"` da 25 en RECORRIDA-3/patrones-cuenta-por-mes.txt y 19 en RECORRIDA-2. Un guion «sobre el patrón de compuerta_7b.py» heredaría el fichero viejo |
| 10 | ACTIVAR-SESION-08 «Para la sesión siguiente (R4.6)» (:720-749) y ACTIVAR-RESPUESTAS (:1321) dan las candidatas y herencias, con «los días gastados 2026-04-24 y 2026-04-15» y las reservas 2026-01-22 y 2026-07-16 | MATIZ | :720-749 y :1321-1322 existen y dicen eso. Pero ninguno de los dos llama gastado al 2026-04-15: ACTIVAR-SESION-08:619 y :748 solo dan el 2026-04-24. Lo del 04-15 sale de LAMINAS-7B.md:50, :134 y :545 (fue sesión 2 de la 7b; «ya no es ciego»). Además, la lista de :720-749 trae en :724-725 una pregunta que el encargo deja fuera sin decirlo: «¿Cuántas zonas de control puede haber antes de que rompa el punto?» (ver #11) |
| 11 | A-20 RESUELTA; LAMINAS-7B (respuesta, punto 4) dice que no se vuelve a preguntar cuántas zonas | MATIZ | ambiguedades.yaml:445-459 `estado: RESUELTA`; LAMINAS-7B.md:543 «A-20 está RESUELTA … y no se vuelve a preguntar (ADR-0093 §1)». Pero ACTIVAR-SESION-08.md:724-725, posterior (F39k frente a F39f), vuelve a poner esa pregunta para R4.6. Y el trader se contradijo sobre las zonas en la 7b (ACTIVAR-SESION-08.md:595-597). LAMINAS-7B:543 dice qué hacer con eso: va a la extracción como contradicción con lo fijado |
| 12 | VIDEO-JULIO: 65 fotogramas y tres declaraciones especiales; 07-07 en v12; v13 con el tramo no citable 0:00:00-0:00:35; las reglas de las PARADAS 1 (punto 0) y 4 (puntos 1 y 2) | CIERTA | VIDEO-JULIO.md:1092 («Total de la rama: 65 fotogramas»); :1090-1091 (dos «declarados aparte», marzo y Analytics) más la PARADA 1 (:1117); :311 (07-07 en v12, ~0:12-0:14). tramos_no_citables.yaml:524-535 (único tramo de v11-v14). Las reglas en :1171-1178 y :1387-1392 |
| 13 | PROJECT_STATE pesa 24.764 bytes (tope 25.000) | CIERTA | `git show main:PROJECT_STATE.md \| wc -c` da 24764. La versión estadiada de la apertura ya pesa 24853: quedan 147 bytes |
| 14 | CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1 está puesta | CIERTA | `echo` da `REAP=[1]` en mi shell |
| 15 | `motor laminas` corre con una cuenta por mes (cli.py, motor_laminas) | CIERTA | cli.py:2735; perfil por defecto (:2787), sin opción de diagnóstico |
| 16 | «lo mismo pasa con otras sesiones de julio desde el 10» | MATIZ | frenos-julio.txt: el 07-10 de 07 a 11 el bot coloca 4 (RN-032 dispara, pero no a cero). Con bot 0 están el 07-10 de 11 a 15 y todas las sesiones del 13 al 17 |
| 17 | La pregunta que manda: A-35 y A-43 sobre 07-07 y 07-13 (R4.6) | CIERTA | HOJA-DE-RUTA.md:436; ACTIVAR-RESPUESTAS:1076 y :1132 |
| 18 | No se graba nada hasta R4.7 | CIERTA | HOJA-DE-RUTA.md:437 y :440; R4.7 ABIERTA (:448) |
| 19 | «Ninguna corrida del arnés sobre toda la construcción (… ADR-0070 §3)» | MATIZ | ADR-0070:44-61 trata de `motor arnes`. Pero `motor laminas` siempre corre el motor (`arnes.correr`) sobre toda la construcción, y dos veces: cli.py:2769 y :2818-2826, laminas.py:1382-1392. La prueba de F1 es, por tanto, una corrida de diagnóstico sobre toda la construcción. Lo mismo `motor decisiones` sin `--meses`, si 0.2 pide enero, abril, julio y agosto. El encargo debería decir que la prohibición es de `motor arnes` |
| 20 | La comprobación interna de motor laminas (base con el recolector y sin él) | CIERTA | laminas.py:1364-1392 (`LaminaError` si no dan lo mismo) |
| 21 | Medida de b1 y del LaminaError; «deben dar 0, como en LAMINAS-7B F2.2» | CIERTA | LAMINAS-7B.md:158 y :276 («(a) = 0 y (b) = 0»); PROJECT_STATE.md:149-150. Que vuelva a dar 0 en otra sesión es una expectativa, y el encargo no dice qué hacer si no da 0 |
| 22 | Tramo R4, R4.6, la F de la Next Action | CIERTA | R4.6 en HOJA:434-440, con `Refs: NA:F`. Depende de R4.3, que está HECHA (:408). PROJECT_STATE.md:28: «Lo siguiente: la rama que prepara la sesión 9 (R4.6)». contrato.yaml:4 `tramo: R4` |
| 23 | Los precios de ACTIVAR-RESPUESTAS «hacia :688-690» | CIERTA | ACTIVAR-RESPUESTAS-2026-12-02.md:684-691 (o1 y o2 del 07-07; las dos tomas de 07-07 y 07-13) |
| 24 | El criterio de 60 o más H4 cargadas (h4_cargadas.py) | CIERTA | h4_cargadas.py:28 `MINIMO = 60` |
| 25 | Tag previsto F39y | CIERTA | El último es stable/F39x-activar-respuestas (HISTORIA.md:23672) |
| 26 | CI de Linux: único fallo aceptado el de state check por `fix/`; ffmpeg se cuelga y se hace rerun | CIERTA | HISTORIA.md:23724-23726 (`test_state_check_ok_on_real_repo`, 1 failed); PROJECT_STATE.md:151 |
| 27 | `--transcripcion` para la otra versión de v13 | CIERTA | cli.py:3222 (`corpus transcript show --transcripcion`); VIDEO-JULIO.md:1387-1390 |

### Lo que el repo pide y el encargo no recoge

| # | Qué | Dónde lo pide | Evidencia |
|---|---|---|---|
| H1 | **La lista para clasificar, sin R, la hace esta rama.** El encargo no la nombra: 0.4 cuenta filas por candidata, pero no pide la lista | HISTORIA.md:20724-20725 (respuesta del consultor a la PARADA final de RECORRIDA-3, punto 0: «la lista sin R la hace la rama que prepare la sesión siguiente (R4.6), con un guion que no imprima R»); HOJA:440 | RECORRIDA-CONSTRUCCION-3.md:751-753. ADR-0093:21-22: las preguntas «salen de diferencias medidas … (la clasificación de la corrida vigente)» |
| H2 | **B-15 cae en un día que la compuerta excluye.** Es el 2026-07-01 de 11 a 15, que §3 b) deja fuera, y el repo lo manda al bloque de días. El encargo pone las dos cosas (afirmación 8 y B-15 en 0.4) sin resolver el choque | ACTIVAR-SESION-08.md:617-618 y :748 | ADR-0093:80-82; PREGUNTAS-7B.md:371 |
| H3 | La pregunta de las zonas de control de ACTIVAR-SESION-08:724-725 sale en silencio. Hay que decir que choca con A-20 y que la contradicción de la 7b va como contradicción, no como pregunta | ACTIVAR-SESION-08.md:724-725 | ERRORES-RECURRENTES.md:126 («antes de reformular una pregunta, buscar si la ambigüedad que roza ya está RESUELTA») |
| H4 | La lección (c) de la última rama: una declaración de filas se escribe sobre la cuenta diaria, o nombra antes el efecto del saldo. 0.4 pide «filas … sobre los anexos de RECORRIDA-3» sin decir si es `cuenta-por-mes.txt` o la diaria | ERRORES-RECURRENTES.md:144 (c); ACTIVAR-RESPUESTAS:1314-1317 | RECORRIDA-3 trae las dos: `cuenta-por-mes.txt` y `diaria.DIAGNOSTICO.cuenta=diaria.txt` |
| H5 | De dónde sale la «posible M» de §3 c): la línea base vigente es RECORRIDA-3, y compuerta_7b.py lee RECORRIDA-2 | PROJECT_STATE.md:28 | Ver #9 (25 frente a 19 líneas) |
| H6 | La regla de fotogramas de la respuesta a la PARADA **final** de VIDEO-JULIO, punto 0: un fotograma solo se abre cuando la voz o un fotograma ya abierto sitúan el tramo en el mes permitido, y nunca en el arranque. El encargo solo manda copiar las PARADAS 1 y 4 | VIDEO-JULIO.md:929-936 | El caso del 07-13 cae en v13, cerca de su arranque y del tramo de precaución |
| H7 | De las 25 esperas de RECORRIDA-3, 5 caen en una hora perdida. Importa para elegir la sesión de la prueba de F1, que debe pasar §3 c) | HISTORIA.md:20735-20739 | ADR-0093:84-85 |
| H8 | R4.6: el bloque es de seis a ocho sesiones y «nunca por cómo le fue al bot». 0.3 c) busca una sesión «que la cuenta por mes no frene», y el freno (RN-032) depende del saldo. El riesgo hay que declararlo | HOJA:436 | RECORRIDA-3, lección (4) en :836 |
| H9 | Deuda de láminas en G.2, opcional y sin dueño: «las etiquetas de nivel fuera de escala se pisan en la esquina de "M1 de cerca"». Toca laminas_svg.py, que está en las rutas | HOJA:838-840 | — |
| H10 | La lección de preparacion-sesion-7: los guiones de la fase 0 escribieron en anexos fechas de fuera de construcción, calculadas por calendario y no por la compuerta, y una era de un día reservado. Aplica al guion de 0.5 (el día anterior de §3 b)) | ERRORES-RECURRENTES.md:118 | — |
| H11 | Un guion nuevo de la rama es código sin revisar, y la guardia niega falsos positivos a guiones nuevos (los lanza Aleks con «!»). El guion de 0.5 puede dar una PARADA a mitad de la noche | PROJECT_STATE.md:79; CLAUDE.md, «Solo un guion idéntico al de main es código revisado» | El encargo ya prevé esa PARADA, pero no la anticipa en 0.5 |

### Comandos del encargo

| # | Comando | ¿Existe y se ejecuta así? | Evidencia |
|---|---|---|---|
| 1 | `motor decisiones --bitacora` (0.2) | Sí, pero el encargo lo da incompleto. Falta `--carpeta`, obligatoria y dentro de data/. `--bitacora` lleva días `AAAA-MM-DD`, no `dia:sesion`, y deben estar en los `--meses`; sin `--meses` corre toda la construcción | cli.py:3384-3395, :2670-2681; decisiones.py:62-76 |
| 2 | `uv run botsito motor laminas --sesiones <…> --salida <carpeta temporal>` | Sí. `--sesiones` es `AAAA-MM-DD:07-11` o `:11-15`; `--salida` va fuera del repo, inexistente o vacía | cli.py:3407-3416; laminas.py:1460-1471; config.yaml:14-20 |
| 3 | `corpus transcript show --transcripcion <id>` | Sí | cli.py:3216-3222 |
| 4 | `git diff main --stat -- src` | Sí (git, solo lectura) | — |
| 5 | `make check > make-check.log 2>&1` | Sí: la forma que exige CLAUDE.md | contrato.yaml:36 |
| 6 | `gh run view` suelto / `gh run rerun` | Existen. `gh run view 46996965839` ejecutado: success | — |

### Lo que no pude comprobar

- Si la guardia deja correr el guion nuevo de 0.5. Copia compuerta_7b.py y h4_cargadas.py, que importan `horas_perdidas.py` y cargan M1 por la compuerta. No lo ejecuté.
- `casos_reservados` y `casos_ocultos`: no ejecuté código, así que no doy ningún recuento.
- Que 0.7 no exija tocar otro fichero. El código lo hace probable, porque `c.ctx.esperas` está en el mismo objeto que `laminas.py:302` ya lee. Pero una frase nueva puede pedir cambios en `comprobar` o en la tabla cerrada de causas: eso solo lo dice el diseño.
- La memoria y el tiempo de `motor laminas` sobre toda la construcción, que corre dos veces.
- Si 2026-07-13 07-11 sigue frenada con la spec 19.1.6 en la cuenta por mes, medido con `motor decisiones`. Lo afirma ACTIVAR-RESPUESTAS:1119-1121 con su corrida final, pero lo mide la 0.2.

### Lo más grave

Ninguna afirmación es falsa, y las que sostienen la parte de esta noche (2, 3, 4, 6, 7) se cumplen: F1 puede seguir.

Lo que más cambia el encargo es **H1**. El repo deja a esta rama, por escrito y con decisión del consultor, la lista para clasificar sin R (HISTORIA.md:20724-20725; HOJA:440). ADR-0093 §1 hace salir las preguntas de esa clasificación. Sin ella, 0.4 y la propuesta de preguntas de la PARADA final se apoyan en recuentos de filas sin la lista que el método exige.

Después vienen tres choques que la sesión resolvería sola si no se le dicen:
- **H2:** B-15 está en un día que la compuerta §3 b) excluye.
- **H5 y #9:** la «posible M» saldría de RECORRIDA-2, no de la vigente RECORRIDA-3 (19 frente a 25 líneas).
- **#19:** la prohibición de «corrida del arnés sobre toda la construcción» choca, leída a la letra, con la propia prueba de F1, porque `motor laminas` siempre corre toda la construcción.

**#11 y H3** también tocan las preguntas: la pregunta de las zonas de control sigue en la lista heredada (ACTIVAR-SESION-08:724-725) aunque A-20 esté RESUELTA, y el encargo la quita sin decirlo.
