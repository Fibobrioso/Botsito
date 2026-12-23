# Encargo · trabajo/guardia-bloquea

Dado por Aleks (consultor) el 2026-12-22, recibido a las 17:40 de Lima (`date`). Copiado tal cual.

> ultracode
>
> Modelo: Opus · Esfuerzo: alto
>
> ENCARGO DE RAMA del consultor, pasado por su auditor independiente (la fecha y la hora de recepción las pones tú con date). Rama: trabajo/guardia-bloquea. Tag previsto al cerrar: stable/F40r-guardia-bloquea (no se crea en esta rama). Nunca cierres.
>
> OBJETIVO: que el libro de julio de 2024 en NAS100 no se pueda abrir antes de su rama, ni porque la guardia falle ni porque no distinga el mercado. Va antes que la enmienda de PREMISA-NASDAQ.yaml, que es la rama siguiente, porque el libro puede llegar hoy o mañana.
>
> QUÉ NO CAMBIA: src/, scripts/, knowledge/, config/, docs/plan/PREMISA-NASDAQ.yaml, las reglas de la guardia sobre todo lo que no sea NAS100 o enero de 2024, y las demás deudas de guardias. Si llega algo del trader, no lo abras, no lo listes y dilo. No se abre ningún mes de NAS100: la lista nace vacía.
>
> BASE (si no cuadra, para y dilo): main y origin/main en 8766f8d7, sobre el merge 5fd4e855 del tag stable/F40q-comando-premisa-nasdaq; árbol limpio; ninguna otra rama. PROJECT_STATE.md, 10.637 bytes; docs/state/DEUDA.md, 102 deudas.
>
> LECTURA: docs/runbooks/LECTURA.md, para ti y para cada agente. Este encargo levanta un solo veto: de tests/unit/test_guardia_claude.py se leen, y si hace falta se cambian, las funciones test_la_guardia_frente_a_la_de_main_caso_a_caso, test_enero_de_2024_se_lee_y_lo_demas_sigue_cerrado, test_el_libro_de_enero_de_2024_se_lee_en_el_repo_real y test_cada_bloqueo_cita_su_regla_en_el_repo_real, con los ayudantes y la matriz que usen. Para qué: P6 cambia tres filas de esa matriz. Y solo si pytest las pone en rojo por D1, D5 o D6, también test_los_ajustes_registran_la_guardia_y_las_denegaciones, test_una_cruda_no_leer_fuera_del_repo_y_un_libro_por_su_nombre y test_julio_se_lee_y_lo_demas_sigue_cerrado; se dice en el informe. Si se pone en rojo otra, es PARADA de esa pieza. Se localizan con grep -n "^def " y se leen por número de línea; lo demás del fichero sigue cerrado. Lo lee solo la sesión, no los agentes, y pytest va siempre con --tb=line.
>
> CONTRATO: riesgo alto (toca la barrera del material), tramo «Carril: guardias y deuda». rutas_permitidas: .claude/settings.json, .claude/hooks/guardia.py, .claude/hooks/solo_lectura.py, .claude/agents/revisor.md y .claude/agents/auditor-encargo.md (solo su bloque hooks), tests/unit/test_guardia_nas100.py y tests/unit/test_guardia_falla_cerrada.py (nuevos), tests/unit/test_guardia_claude.py, tests/unit/test_cuarentena_por_condicion.py, tests/contract/test_libros.py, docs/adr/0100-* (solo su recuadro), docs/adr/README.md (la fila de la 0100), docs/validation/GUARDIAS-CLAUDE.md (solo un recuadro), docs/runbooks/MIRAR-EL-MATERIAL.md y CLAUDE.md (una frase cada uno, más las dos líneas de rescate), docs/state/DEUDA.md, docs/validation/HOLDOUT-EXPOSICIONES.md (las filas de la rama), el encargo, el informe (docs/validation/GUARDIA-BLOQUEA.md), PROJECT_STATE.md y docs/state/HISTORIA.md (el Archivo de abrir-rama y la deuda pagada, literal, bajo «# Technical Debt PAGADA»).
>
> ================ PRIMER COMMIT: LO QUE HAY QUE DECLARAR HOY ================
>
> La regla de LECTURA.md es el mismo día: va en el primer commit después de abrir la rama, aunque el resto se alargue. En HOLDOUT-EXPOSICIONES.md, la fila del día de la rama (con hoy y trabajo/guardia-bloquea enteros, y lo que leen sus make check, como pide abrir-rama), sin leer las demás y mirada solo con git diff -U0, que además diga, sin copiar lo visto: en el diagnóstico sin rama DIA-2026-12-22-PROFESIONALES, dos agentes usaron git grep sobre src/botsito, que incluye src/botsito/corpus/libro.py, y no salió ninguna línea suya; uno obtuvo así unos títulos de ADR que la guardia le había negado en un bucle, y eso es rodearla; un grep sacó dos líneas de docs/state/HISTORIA.md y otro la línea 1037 de docs/plan/HOJA-DE-RUTA.md, de una sección vetada. Ningún resultado ni ninguna fecha de un día reservado que conste, y nada se usó. En el diagnóstico DIA-2026-12-22-ENSAYO, un borrador recogió de un informe commiteado cómo acabó una operación de enero de 2024, mes de construcción; se quitó. Lo cuentan los dos RESUMEN; la sesión de esta rama no los vio, y se dice. Si la rama pasa de medianoche, hace falta otra fila con esa fecha.
>
> ================ 0.0 · AFIRMACIONES DEL CONSULTOR (CIERTA, FALSA o MATIZ, con evidencia) ================
>
> 1. .claude/settings.json lanza guardia.py con timeout 30 y sin onFailure; .claude/agents/revisor.md y auditor-encargo.md lanzan solo_lectura.py igual.
> 2. La documentación de Claude Code (code.claude.com/docs/en/hooks.md) dice que un PreToolUse que no arranca, sale con un código distinto de 0 y 2 o agota su plazo NO bloquea, y que con "onFailure": "block" los tres bloquean, desde la versión 2.1.295. No dice de forma expresa que valga en el bloque hooks de un agente.
> 3. La versión que corre aquí es igual o posterior. MÍDELO con claude --version. Si es anterior, el ajuste se ignora sin avisar: PARADA.
> 4. guardia.py, en su main, deja pasar (return 0) un fallo interno si el comando no menciona material sensible; solo_lectura.py no captura un fallo propio.
> 5. Si falta el guion, Python sale con 2 y eso ya bloquea hoy, así que GUARDIAS-CLAUDE.md §1.7 se equivoca en esa parte. MÍDELO ejecutando python con un nombre que no existe.
> 6. MESES_DE_DESARROLLO incluye 2024-01, y la guardia no mira el mercado (DEUDA.md:119).
> 7. .claude/settings.local.json está en .gitignore, y Claude Code recoge un cambio de settings sin reiniciar (GUARDIAS-CLAUDE.md §1.6). MÍDELO al hacer la prueba de D3.
> 8. Las líneas del ANEXO son de 6d9b2795, y guardia.py no ha cambiado desde entonces.
> Una FALSA que cambie una decisión es PARADA. Una que no la cambie se corrige a favor del repo y se sigue.
>
> ================ DECISIONES ================
>
> D1. FALLA CERRADA. "onFailure": "block" en los tres sitios de la afirmación 1. En guardia.py, un fallo interno bloquea siempre, mencione o no material, y el mensaje lo dice; _menciona_material se quita si no la usa nadie más, y se corrige la frase de la cabecera de guardia.py que dice lo contrario (líneas 68-69). Un evento que es JSON válido pero no un objeto también tiene que salir con 2, en los dos guiones. En solo_lectura.py, un fallo propio también sale con 2. No se toca el plazo de 30 s sin medir. Si el modo automático niega editar .claude/settings.json o los agentes, no se rodea: se deja escrito el cambio exacto para Aleks.
>
> D2. CUÁNTO TARDA. Antes de D1, mide la guardia como proceso: 30 llamadas de Read y 30 de Bash corrientes, mediana y máximo, con la máquina en reposo y otra tanda mientras corre un make check. Si el máximo pasa de 10 segundos, PARADA: el ajuste pararía el trabajo. Las cifras van al informe. Cómo se hace: la guardia niega un guion del scratchpad que lance guardia.py con subprocess, y niega ejecutar suelta una guardia.py distinta de la de main. Se mide y se prueba con pytest desde un fichero de tests/unit/ (-s --tb=line); el de medir es temporal y no se commitea. La sintaxis se mira con uv run ruff check, no con py_compile. Es la vía admitida, no un rodeo.
>
> D3. LA PRUEBA EN VIVO, que es la única que vale. Un hook aparte en .claude/settings.local.json, con matcher solo "Glob", para que la sesión no se pueda quedar encerrada: Read y Bash siguen con su guardia de siempre, y Edit y Write no tienen ninguna. Si la sesión no tiene la herramienta Glob, se para D3, se dice y se sigue con lo demás. Cuatro casos, con un Glob inocuo: un guion que sale con 1, sin el ajuste (pasa) y con él (bloquea); y uno que duerme más que su timeout de 2 segundos, sin el ajuste (pasa) y con él (bloquea). Los guiones viven en el scratchpad. Al acabar, el fichero vuelve a como estaba, byte a byte si existía, y se comprueba. Si la guardia o el modo automático niega algo de esto, no se rodea: se deja escrito el paso exacto para que lo haga Aleks. Lo mismo con el hook de un agente, si se puede sin tocar los dos agentes de verdad; si no se puede, se dice «sin comprobar en vivo». Los agentes se leen al arrancar la sesión (GUARDIAS-CLAUDE.md §1.7): el revisor que se lance en esta puede llevar el frontmatter viejo. Se dice en el informe y no es PARADA.
>
> D4. LOS TESTS DE D1, en tests/unit/test_guardia_falla_cerrada.py: todo hook PreToolUse de settings.json y de cada fichero de .claude/agents/ lleva el ajuste, y uno nuevo sin él lo pone rojo; un fallo interno provocado (Politica o decidir que lanza) sale con 2 sin material de por medio; solo_lectura igual. Se ven en rojo contra main antes de darlos por buenos.
>
> D5. LA GUARDIA DISTINGUE NAS100: el ANEXO, bloques A, B y C, con sus tests del §4. Es un borrador que nadie ejecutó: vale lo que sus tablas del §2 dicen que tiene que pasar, no su código. Si el código no da la tabla, se corrige el código; si la tabla está mal, PARADA. Lo que el anexo da por «sin comprobar» se comprueba. MESES_LEGIBLES_NAS100 nace vacía. El borrador deja pasar un Grep recursivo sobre una carpeta «Backtest… 2024» que esté dentro del repo pero fuera del material (medido por el auditor): motivo_carpeta_backtest tiene que aplicar también la regla del bloque C a la carpeta misma, con su caso en el test 11. Una búsqueda desde una carpeta de más arriba del repo se declara como hueco. La primera línea de R_NAS100 pasa de 100 caracteres: se parte.
>
> D6. UN AÑADIDO al bloque C: el libro o el vídeo pueden esperar en Descargas o en el Escritorio sueltos. Un fichero de libro o de vídeo con la marca de NAS100 en su propio nombre o en el de la carpeta que lo contiene, dentro o fuera del repo salvo bajo data/ del repo (las velas), se decide con MESES_LEGIBLES_NAS100: R_NAS100 mientras su mes no esté en ella, y pasa cuando esté. Si está dentro de una carpeta «Backtest…», decide el bloque A, B o C y D6 no añade nada. Un CSV de velas de NAS100 fuera del repo también se niega: es el precio, y se declara. Medido por el auditor con A, B y C puestos: sin D6 pasan `Escritorio/NAS100 julio 2024/`, `para-revisar/NAS100 julio 2024/` y un `nas100 enero 2024.mp4` suelto en el material. Un fichero sin marca, sin mes y sin carpeta «Backtest» sigue sin verse: es el hueco 2 del anexo, se declara y lo cubre la instrucción a Aleks.
>
> D7. ATAQUE, con un workflow. Con la rama en verde, tres agentes que no escribieron el código buscan, cada uno por su lado y solo con rutas inventadas en el scratchpad: (a) cómo leer un libro de NAS100 de los cuatro meses (otra grafía, enlace, unión, copia, mayúsculas, PowerShell, argumento de un guion, comodín); (b) qué lectura legítima de hoy se niega ahora sin motivo, con la matriz de main al lado; (c) cómo hacer que la guardia o solo_lectura fallen o tarden, y qué pasa entonces. Un hallazgo se arregla con su test o se declara. Dos rondas como mucho. Como mucho 3 agentes, y ninguno trabajando mientras corre un make check.
>
> D8. TEXTOS.
>  a) ADR-0100 §2, al final y antes de «### 3.», este recuadro, con la fecha: «> **RECUADRO (<fecha>, `trabajo/guardia-bloquea`; el cuerpo y los recuadros anteriores no se tocan). Decisión del consultor.** Para los libros de NAS100, la lista que amplía cada rama de entrada no es `MESES_DE_DESARROLLO`, que no distingue el mercado, sino `MESES_LEGIBLES_NAS100`, que empieza vacía. Cada rama añade solo su mes, con sus tests. La carpeta de esos libros lleva NAS100 en el nombre, y así la guardia los distingue. Enero de 2024 en EURUSD se lee solo en su carpeta, `Backtest enero 2024`: fuera de ella la guardia lo niega, porque un libro de NAS100 del mismo mes se llama igual. Lo demás de «Cómo entra» no cambia.» Y su frase en la fila 0100 de docs/adr/README.md.
>  b) Un recuadro en GUARDIAS-CLAUDE.md §1.7 con lo medido en la afirmación 5 y en D3. El cuerpo no se toca.
>  c) CLAUDE.md y MIRAR-EL-MATERIAL.md: una frase sobre las carpetas de NAS100; y el rescate, dos líneas: si la guardia lo bloquea todo, Aleks quita el ajuste de .claude/settings.json a mano, fuera de la sesión, y lo repone al arreglarla. Lo que Aleks escribe con @ delante de una ruta no pasa por este hook: con un libro no se hace.
>  d) DEUDA.md: se paga la de enero de 2024 y NAS100, y entran los huecos que queden, cada uno con su dueño. PROJECT_STATE no cambia de Next Action en la rama: lo pone la orden de cierre.
>
> D9. No entran: las demás deudas de guardias, el falso positivo de gh run view, ni negar los ficheros de LECTURA.md. Si alguna estorba, se apunta.
>
> ================ RECORRIDO ================
>
> 1. BASE, abrir-rama con este encargo copiado entero, anexo incluido, y el primer commit de la exposición.
> 2. 0.0 y D2, al informe. Si no hay PARADA, sigues sin esperar respuesta.
> 3. D4 y la parte de D1 que va en guardia.py y solo_lectura.py, sin poner aún "onFailure". Después D3, que no depende de ella.
> 4. Los tests del anexo, vistos en rojo contra main, y D5 con D6. Con todo en verde, y no antes, "onFailure": "block" en los tres sitios, en un commit con el test de D4 que lo exige: ese test no se commitea antes, para que ningún commit quede en rojo. Justo antes se leen con Read settings.json, guardia.py y solo_lectura.py. Desde ahí, cada cambio de esos guiones se hace en un solo Edit que deje el fichero válido. Si aun así se bloquea todo, Edit no pasa por la guardia: se quita con Edit la línea de onFailure, se arregla y se repone; si Edit no puede, lo hace Aleks con el rescate de D8.
> 5. D7 y D8.
> 6. make check sellado. CI de Linux por fix/guardia-bloquea (RITUAL.md:143): toca hooks y rutas, así que es obligatoria. Vale solo con el fallo conocido test_state_check_ok_on_real_repo; pega el número del run.
> 7. El revisor, con estos alcances: que ninguna ruta de los cuatro meses de NAS100 pase; que nada legible en main se niegue, salvo las tres filas de enero de 2024; que el ajuste esté en los tres sitios; que D3 se hiciera de verdad y el fichero local esté restaurado; que los tests puedan fallar; y que HOLDOUT-EXPOSICIONES.md solo gane las filas de esta rama. Lo que encuentre se arregla o se responde.
> 8. Informe docs/validation/GUARDIA-BLOQUEA.md: 0.0, tiempos, prueba en vivo con lo que salió en cada caso, tabla del §2 del anexo con lo medido al lado, ataque, revisor, negativas con su hora, huecos que quedan y «Lo que necesito que decidas», con tu propuesta.
>
> Si hay una PARADA, deja hecho y commiteado todo lo que no dependa de ella. Acaba con «Rama lista para revisión, NO cerrada» y, en cinco líneas, qué cambia para Aleks.
>
> ================ ANEXO · BORRADOR DE LA GUARDIA DE NAS100 (del ensayo del 2026-12-22, sin ejecutar) ================
>
> # P6 · La guardia y los libros de NAS100
>
> «G» es `.claude/hooks/guardia.py`. «EE» es `docs/validation/ENTRADA-ENERO-2024.md`. «MAT» es `corpus/Estrategia del trader/Material adicional de su operativa`. Los nombres de carpeta de este texto son ejemplos.
>
> ## Conclusión
>
> 1. **La marca sola NO basta: si Aleks la olvida, falla abierta en enero.** `2024-01` ya está en la lista común (G:357) y la guardia no mira el mercado. Un libro de NAS100 de enero sin marca se lee hoy, y con P6 a la letra se seguiría leyendo.
> 2. **Arreglo, igual de sencillo: una línea más, «el ancla».** Enero de 2024 solo se lee dentro de `Backtest enero 2024`, la carpeta de EURUSD que ya entró. En cualquier otro sitio se niega. Así, olvidar la marca acaba siempre en «negado» para los cuatro meses de la medida, salvo el hueco 1 del §6.
> 3. **Julio, abril y agosto de 2024 sin marca ya se niegan** (no están en G:357), y con P6 se siguen negando incluso después de abrir ese mes de NAS100. Es lo que se quiere.
> 4. **Falta otra pieza: fuera del repo.** El material está ahí hasta su rama (`docs/plan/PREMISA-NASDAQ.yaml:33`), y ahí el vídeo y las capturas se leen hoy sin que nada lo impida (EE:187-191). El bloque C lo cierra para las carpetas `Backtest… 2024` o con la marca.
> 5. **Recomiendo P6 + ancla + fuera del repo (bloques A, B y C).** P6 a la letra es solo el bloque A.
> 6. **EURUSD de enero de 2024 se sigue leyendo en su carpeta.** Deja de leerse suelto o en otra carpeta: tres rutas de la matriz de 174 de EE:529-549. Eso pide tocar un test vetado (§5).
>
> ## 1. El diff de la guardia
>
> Tres bloques: A (P6), B (el ancla) y C (fuera del repo). Las líneas son las de 6d9b2795.
>
> ```diff
> --- a/.claude/hooks/guardia.py
> +++ b/.claude/hooks/guardia.py
> @@ docstring, :16-21
>     - los libros del trader (xlsx, csv...) de un mes que no sea de DESARROLLO legible -enero, abril,
>       julio y agosto de 2026, y enero de 2024 por ADR-0100, y solo mientras ninguno tenga un dia
>       reservado-; por mes, porque un agregado no se trocea por dia (ADR-0037);
> +   - los de NAS100 (ADR-0102), que se reconocen por la marca en el nombre y tienen su propia lista,
> +     `MESES_LEGIBLES_NAS100`; y enero de 2024 fuera de `Backtest enero 2024`, porque un libro de
> +     NAS100 sin marca se llama igual que el de EURUSD;
>     - toda imagen del material adicional: puede ser una captura de Analytics (ADR-0038);
> @@ docstring, la entrada de la carpeta `Backtest <mes> <ano>` de un mes no legible (recortada aqui:
> @@ solo se anade al final, detras de su parentesis y en lugar de su punto y coma)
> +     ; si es de 2024 o de NAS100, tambien fuera del repo;
> @@ detras de R_SIN_ABRIR, :115
> +R_NAS100 = (
> +    "CLAUDE.md, «Que se puede mirar y que no», punto 3: los meses del backtest en NAS100 (ADR-0102) "
> +    "se leen solo desde su rama de entrada, que los anade a `MESES_LEGIBLES_NAS100` "
> +    "(.claude/hooks/guardia.py). Su carpeta se llama `Backtest NAS100 <mes> <ano>`. Enero de 2024 "
> +    "sin esa marca se lee solo en `Backtest enero 2024`, la carpeta de EURUSD que ya entro "
> +    "(ADR-0100)"
> +)
> @@ :357
>  MESES_DE_DESARROLLO = ("2026-01", "2026-04", "2026-07", "2026-08", "2024-01")
> +# Los libros de NAS100 (ADR-0102) no usan la lista de arriba, que no distingue el mercado: la suya
> +# empieza VACIA y cada rama de entrada anade SOLO su mes (ADR-0100 §2, recuadro).
> +MESES_LEGIBLES_NAS100: tuple[str, ...] = ()
> +_NAS100 = re.compile(r"(?:nas|us)[\s_.-]{0,3}100(?!\d)|nasdaq|ustec|usatech|ndx")
> +# Enero de 2024 se lee solo en la carpeta de EURUSD que ya entro. Un libro de NAS100 del mismo mes
> +# guardado sin la marca se llama igual: fuera de esta carpeta se niega.
> +ENERO_2024 = "2024-01"
> +CARPETA_DE_ENERO_2024 = "backtest enero 2024"
> @@ detras de meses_legibles, :442
> +    @cached_property
> +    def meses_legibles_nas100(self) -> frozenset[str]:
> +        return frozenset(m for m in MESES_LEGIBLES_NAS100 if m not in self.meses_reservados)
> @@ detras de mes_de, :629
> +    def _motivo_del_mes(
> +        self, nombre: str, del_material: Sequence[str], otros: Sequence[str] = ()
> +    ) -> str | None:
> +        """Por que no se lee lo que `nombre` (una carpeta `Backtest <mes>` o un libro) dice ser, o
> +        None. `del_material`: la ruta desde el material adicional, en cada forma que caiga en el;
> +        vacia si no cae ninguna. `otros`: los tramos de una ruta de fuera. Con la marca de NAS100
> +        en cualquiera de ellos decide SOLO su lista."""
> +        mes = self.mes_de(nombre)
> +        if any(_NAS100.search(t) for t in (nombre, *del_material, *otros)):
> +            return None if mes in self.meses_legibles_nas100 else R_NAS100
> +        if mes not in self.meses_legibles:
> +            return self.regla_del_mes(mes)
> +        en_su_carpeta = bool(del_material) and all(
> +            t.split("/", 1)[0] == CARPETA_DE_ENERO_2024 for t in del_material
> +        )
> +        return R_NAS100 if mes == ENERO_2024 and not en_su_carpeta else None
> @@ motivo_fichero, :635-646
>          formas = tuple(dict.fromkeys((ruta, _textual(ruta))))
>          if any("cruda-no-leer" in _normcase(f) for f in formas):
>              return R_CUARENTENA
> +        relativas = self.relativas(ruta)
> +        del_material = [r[len(MATERIAL) + 1 :] for r in relativas if r.startswith(MATERIAL + "/")]
> +        ultimos = ["/".join(_normcase(f).split("/")[-2:]) for f in formas]  # la carpeta y el nombre
>          for nombre in dict.fromkeys(os.path.basename(f).lower() for f in formas):
> -            es_libro = nombre.endswith(EXT_LIBRO) and "backtesting-analytics" in nombre
> -            if es_libro and self.mes_de(nombre) not in self.meses_legibles:
> -                return self.regla_del_mes(self.mes_de(nombre))
> -        for rel in self.relativas(ruta):
> +            if nombre.endswith(EXT_LIBRO) and "backtesting-analytics" in nombre:
> +                motivo = self._motivo_del_mes(nombre, del_material, ultimos)
> +                if motivo:
> +                    return motivo
> +        for rel in relativas:
>              motivo = self._motivo_en_el_sitio(ruta, rel)
>              if motivo:
>                  return motivo
> -        return None
> +        return next((m for f in formas if (m := self._motivo_backtest_fuera(f))), None)
> +
> +    def _motivo_backtest_fuera(self, forma: str) -> str | None:
> +        """Una carpeta `Backtest...` de 2024 o de NAS100 que NO esta en el material adicional: lo
> +        recibido espera fuera del repo hasta su rama (ADR-0100 §2). Decide la mas interior. Se
> +        mira forma a forma: un enlace del material puede llevar a una carpeta de fuera."""
> +        n = _normcase(forma)
> +        if f"/{self.ANCLAJES[0][0]}/" in n:  # en el material o en una copia: ya decidido arriba
> +            return None
> +        tramos = n.split("/")
> +        carpetas = [
> +            t
> +            for t in tramos[:-1]
> +            if t.startswith("backtest") and ("2024" in t or _NAS100.search(t))
> +        ]
> +        if not carpetas:
> +            return None
> +        if tramos[-1].endswith(EXT_IMAGEN):
> +            return R_CAPTURA
> +        return self._motivo_del_mes(carpetas[-1], [], carpetas[-1:])
> @@ _motivo_material, :686-688
> -        if nombre.endswith(EXT_LIBRO) and self.mes_de(nombre) not in self.meses_legibles:
> -            return self.regla_del_mes(self.mes_de(nombre))
> -        return None
> +        return self._motivo_del_mes(nombre, [resto]) if nombre.endswith(EXT_LIBRO) else None
> @@ _motivo_backtest, :700-704
>          es_carpeta = "/" in resto or re.match(r"backtest(?![a-z])", carpeta)
> -        no_legible = self.mes_de(carpeta) not in self.meses_legibles
> -        if es_carpeta and carpeta.startswith("backtest") and no_legible:
> -            return self.regla_del_mes(self.mes_de(carpeta))
> +        if es_carpeta and (carpeta.startswith("backtest") or _NAS100.search(carpeta)):
> +            return self._motivo_del_mes(carpeta, [resto])
>          return None
> ```
>
> **Por qué así**
> - `meses_legibles` y `MESES_DE_DESARROLLO` no cambian: los tests que fijan ese conjunto (EE:499-500) no deberían notar nada.
> - La marca se mira en la carpeta y en el nombre, porque el libro exportado no la lleva: el de enero se llama `backtesting-analytics_ENERO_2024.xlsx` (`knowledge/corpus/libros.yaml:85`).
> - No se mira en la ruta entera. Un clon en una carpeta con «nasdaq» en el nombre cambiaría de lista sin motivo.
> - Si hay marca, manda solo la lista de NAS100. Así `2026-01` en NAS100 también se niega, aunque enero de 2026 sea legible en EURUSD.
> - La marca se busca con variantes (`NAS100`, `NAS-100`, `NAS_100`, `NASDAQ`, `US100`…). Una errata, como `NAS10`, cuenta como «sin marca», y sin marca se niega.
>
> **Cada rama de entrada** añade solo su mes: `MESES_LEGIBLES_NAS100: tuple[str, ...] = ("2024-07",)`, con la misma línea en los tests del §4.
>
> ## 2. Qué pasa con cada nombre
>
> «Hoy» es 6d9b2795. «Con el diff» es con la lista vacía. «Abierto julio» es con `2024-07` en la lista de NAS100. Vale para Read, Grep, `cat`, `ffprobe` y el argumento de un guion: todos preguntan a `motivo_fichero` (G:5169, G:4086, G:2113). Listar y hashear sigue pasando (G:5966-5969).
>
> ### Dentro del material adicional, y en una copia o un clon que conserve esa estructura (G:577-594)
>
> | Carpeta | Hoy | Con el diff | Abierto julio |
> |---|---|---|---|
> | `Backtest NAS100 julio 2024` | negado | negado, R_NAS100 | **pasa** |
> | Lo mismo en mayúsculas o minúsculas, con `NAS-100`, `NAS_100`, `NAS 100`, `NASDAQ` o `US100`, con guiones entre palabras, o con la marca al final | negado | negado | pasa |
> | `Backtest NAS100 enero 2024` | **PASA** | negado, R_NAS100 | negado |
> | `Backtest julio 2024`, sin marca | negado, R_SIN_ABRIR | igual | **negado**: hay que renombrarla |
> | `Backtest enero 2024`, la de EURUSD | pasa | pasa | pasa |
> | `Backtest enero 2024 (2)`, `Backtest enero 2024 nuevo` | **PASA** | negado, R_NAS100 | negado |
> | `Backtest NAS100 enero 2026` | **PASA** | negado, R_NAS100 | negado |
> | `NAS100 julio 2024` (no empieza por «Backtest»): vídeo y texto | **PASA** (G:702) | negado | pasa |
> | Mes que la guardia no entiende: `julio de 2024`, `July 2024`, `2024-07`, `julio NAS100 2024` | negado (G:398, G:625-629) | negado | **negado**: hay que renombrarla |
> | Un libro de otro mes dentro de la carpeta de julio | negado | negado | negado, si su nombre dice el mes |
> | Un libro sin mes en el nombre | negado | negado | negado: se renombra la copia |
> | Un libro de enero de 2024 suelto, sin carpeta | **PASA** | negado, R_NAS100 | negado |
> | Cualquier imagen | R_CAPTURA | R_CAPTURA | R_CAPTURA |
>
> ### Fuera del repo, sin esa estructura (Escritorio, Descargas), o en otro sitio del repo
>
> | Qué | Hoy | Con el diff | Abierto julio |
> |---|---|---|---|
> | `Backtest NAS100 julio 2024/`: vídeo, texto o libro con otro nombre | **PASA** | negado, R_NAS100 | pasa |
> | La misma: libro `backtesting-analytics…JULIO_2024` | negado (G:639-641) | negado | pasa |
> | La misma: imagen | **PASA** | negado, R_CAPTURA | negado |
> | `Backtest julio 2024/`, sin marca: vídeo | **PASA** | negado, R_SIN_ABRIR | negado |
> | `Backtest enero 2024/`, sin marca: vídeo o libro | **PASA** | negado, R_NAS100 | negado |
> | `backtest-costes-2024/`, la carpeta del Escritorio de enero (`knowledge/corpus/fuentes.yaml:353-354`): vídeo o texto | **PASA** | negado, R_SIN_ABRIR | negado |
> | Libro suelto `backtesting-analytics_ENERO_2024.xlsx` | **PASA** | negado, R_NAS100 | negado |
> | Carpeta sin «Backtest», como `Descargas/julio/`: vídeo, texto u `operaciones.xlsx` | PASA | **PASA** (hueco) | PASA |
>
> Tres efectos que hay que saber:
> - **`ffprobe` sobre un vídeo de NAS100 en el Escritorio** pasa hoy y se negaría hasta abrir su mes. En la rama de entrada, abrir la guardia va antes que medir el vídeo: es el primer commit de esa rama, `MESES_LEGIBLES_NAS100` con su mes y su test, antes de transcribir y antes de leer las velas junto al libro.
> - **Un clon en una carpeta que empiece por `backtest` y lleve la marca** quedaría negado entero. Basta con no llamarla así.
> - **Sin abrir julio, Aleks puede seguir copiando y renombrando a mano.** La guardia solo mira las herramientas de la sesión.
>
> ## 3. Enero de 2024 en EURUSD
>
> - **Sigue legible donde está.** El inventario tiene tres ficheros en `Backtest enero 2024/`: el libro (`knowledge/corpus/manifest.yaml:34`) y los vídeos v22 y v23 (`:2639`, `:2650`). El diff no los toca.
> - **También en la copia de D:**, porque lleva la estructura del material (G:583-594).
> - **Deja de leerse en tres sitios** que la matriz de EE:540-549 daba por legibles: `MAT/operaciones enero 2024.csv`, `MAT/backtesting-analytics ENERO 2024.xlsx` y `para-revisar/backtesting-analytics ENERO 2024.xlsx`. En el inventario no hay ningún libro de enero de 2024 fuera de su carpeta. Es el precio del ancla y es barato: el EURUSD está congelado y no se espera más material suyo (ADR-0102, punto 3).
> - **La lista común no se toca.** Quitar `2024-01` cerraría v22, v23 y el libro.
>
> ## 4. Tests
>
> ### `tests/contract/test_libros.py`
>
> Hoy el nombre es «MES AÑO» (:177-180). Con un enero de NAS100 habría dos «ENERO 2024», y `formatos` (:190) se quedaría en silencio con uno solo. Además, el patrón pide el mes en MAYÚSCULAS: un libro renombrado `backtesting-analytics NAS100 julio 2024.xlsx`, que es lo que propone `2-GUARDIA.md`, haría fallar el `assert`. El arreglo mira la carpeta y no exige mayúsculas:
>
> ```diff
> --- a/tests/contract/test_libros.py
> +++ b/tests/contract/test_libros.py
> @@ antes de test_el_registro_real_declara_..., :160
> +def _mes_del_libro(ruta: str) -> str:
> +    """«MES AÑO», y « NAS100» detras si la carpeta o el nombre llevan la marca (ADR-0102): los
> +    libros de los dos mercados se pueden llamar igual."""
> +    m = re.search(r"([A-Za-z]{4,})\D{0,3}(\d{4})", Path(ruta).name)
> +    assert m is not None, ruta
> +    marca = re.search(r"(?:nas|us)[\s_.-]{0,3}100(?!\d)|nasdaq|ustec|usatech|ndx", ruta.lower())
> +    return f"{m.group(1).upper()} {m.group(2)}" + (" NAS100" if marca else "")
> +
> +
> +@pytest.mark.contract
> +def test_enero_de_2024_no_se_confunde_entre_eurusd_y_nas100() -> None:
> +    nombre = "backtesting-analytics_ENERO_2024.xlsx"
> +    assert _mes_del_libro(f"M/Backtest enero 2024/{nombre}") == "ENERO 2024"
> +    assert _mes_del_libro(f"M/Backtest NAS100 enero 2024/{nombre}") == "ENERO 2024 NAS100"
> +    suelto = "M/Backtest NAS100 julio 2024/backtesting-analytics NAS100 julio 2024.xlsx"
> +    assert _mes_del_libro(suelto) == "JULIO 2024 NAS100"
> +
> +
> @@ :177-180
>      def mes(sha: str) -> str:
> -        m = re.search(r"([A-Z]{4,})\D{0,3}(\d{4})", Path(por_sha[sha]).name)
> -        assert m is not None, por_sha[sha]
> -        return f"{m.group(1)} {m.group(2)}"
> +        return _mes_del_libro(por_sha[sha])
>
> +    assert len({mes(s) for s in libros}) == len(libros), "dos libros con el mismo nombre"
>      assert sorted(mes(s) for s in libros) == [
> ```
>
> La lista de :182-189 no cambia en la rama de la guardia. La cambia la rama de entrada, en el commit que declara el libro: `"JULIO 2024 NAS100"` detrás de `"ENERO 2026"`, y su línea de formato y huso.
>
> ### `tests/unit/test_cuarentena_por_condicion.py`
>
> - `:282`: `for m in _guardia().MESES_DE_DESARROLLO` pasa a `for m in (*g.MESES_DE_DESARROLLO, *g.MESES_LEGIBLES_NAS100)`, con `g = _guardia()`.
> - `:289-293`: el test «no es decorativo» se repite con `MESES_LEGIBLES_NAS100`.
>
> ### Fichero nuevo: `tests/unit/test_guardia_nas100.py`
>
> Con un repo inventado, como el de `test_guardia_enlaces.py:100-180` (`_hacer_repo`, `_decide`, `_regla`, `_lecturas`). La carpeta temporal de pytest lleva el nombre del test: un test con «nas100» en su nombre pondría la marca en un libro suelto en ella. Se crea una subcarpeta neutra, o el nombre del test no la lleva.
>
> | # | Test | Qué espera | Con la guardia de hoy |
> |---|---|---|---|
> | 1 | La lista de NAS100 empieza vacía, y todo mes que tenga está en `meses.lista` de PREMISA-NASDAQ.yaml | igualdad y contenido | rojo |
> | 2 | Los cuatro meses con marca, sin abrir: vídeo, texto y libro, por las cuatro lecturas | R_NAS100 | rojo |
> | 3 | Las variantes de la marca, una por fila | R_NAS100 | rojo |
> | 4 | Enero de 2024 sin marca: en su carpeta pasa; en `(2)`, suelto y fuera del repo se niega | pasa / R_NAS100 | rojo |
> | 5 | Julio, abril y agosto sin marca | R_SIN_ABRIR, con la lista vacía y con el mes abierto | verde la primera parte: es guarda |
> | 6 | Abierto julio (con `monkeypatch`): pasan su libro y su vídeo; siguen negados los otros tres meses, julio sin marca, un libro de abril en su carpeta y toda imagen | como el §2 | rojo |
> | 7 | Una errata en la marca (`NAS10`) con julio y con enero | negado | rojo en enero |
> | 8 | `Backtest NAS100 enero 2026` negado, y `Backtest enero 2026` pasa | R_NAS100 / pasa | rojo |
> | 9 | `NAS100 julio 2024/` sin «Backtest»: el vídeo | R_NAS100 | rojo |
> | 10 | Una copia con la estructura del material, fuera del repo | igual que dentro | rojo |
> | 11 | Fuera del repo y sin estructura: con marca, sin ella, `backtest-costes-2024/`, una imagen, y una carpeta con marca dentro de esa (decide la interior) | como el §2 | rojo |
> | 12 | Fuera del repo, una carpeta cualquiera y `Backtest agosto 2026/` con un vídeo | pasa: no se pasa de frenada | verde: es guarda |
> | 13 | Listar y hashear una carpeta y un libro negados | pasa | verde: es guarda |
> | 14 | `python guion.py --libro 2024-07=<ruta>` | negado; con el mes abierto, pasa | rojo solo con enero |
> | 15 | Un caso reservado inventado de `2024-07`, con el mes en la lista de NAS100 | R_NAS100: un mes reservado nunca se abre | rojo |
> | 16 | Una carpeta con marca que es un enlace o una unión hacia otra sin ella, y al revés | negado | rojo |
> | 17 | En el repo real: el libro y los dos vídeos de `Backtest enero 2024` | pasa | verde: es guarda |
>
> Mutantes a mano: quitar el ancla (cae el 4), mirar la marca solo en el nombre del libro (caen el 2 y el 6), y quitar `_motivo_backtest_fuera` (cae el 11).
>
> ## 5. El fichero vetado: qué mira quien pueda
>
> `tests/unit/test_guardia_claude.py` no se abrió. Lo que sigue sale de lo que EE cuenta de él.
>
> 1. **`test_la_guardia_frente_a_la_de_main_caso_a_caso`.** Casi seguro se pone ROJO por el ancla. Compara 174 rutas con la guardia de `main`, y tres pasarían de legible a R_NAS100: las del §3. Con la misma lista en las dos guardias no espera ningún cambio (EE:990-992). Hay que decirle que espere esas tres, con el nombre de la rama. EE:1061 pone los sitios en `:451-454` y `:567`.
> 2. **`test_enero_de_2024_se_lee_y_lo_demas_sigue_cerrado`** (EE:1062: `:276-342`). Usa dos grafías del libro (EE:506-508). Hay que ver si la segunda, `backtesting-analytics ENERO 2024.xlsx`, está dentro de `Backtest enero 2024/` o suelta. Si está suelta, se pone rojo y se mete en la carpeta.
> 3. **`test_el_libro_de_enero_de_2024_se_lee_en_el_repo_real`.** Verde si usa la ruta entera; rojo si usa solo el nombre.
> 4. **Los dos que fijan `meses_legibles`** (EE:499-500). Verdes, por lectura: ese conjunto no cambia.
> 5. **Los «rotos»** que cambian `MESES_DE_DESARROLLO` con `monkeypatch` (EE:516-521). Verdes, por lectura: la lista sigue existiendo y mandando sin marca.
> 6. **`test_cada_bloqueo_cita_su_regla_en_el_repo_real`.** Ver si lleva una lista cerrada de reglas `R_*`. Si la lleva, falta R_NAS100.
> 7. **Si algún test usa una carpeta `Backtest` de 2024 fuera del material**, el bloque C la niega.
>
> La vía corta: que el encargo de la rama de la guardia levante el veto de ese fichero solo para esas dos funciones y la matriz, por su número de línea. **Sin el bloque B no habría que tocarlo** (por lectura), pero enero sin marca quedaría abierto.
>
> `tests/unit/test_medir_premisa_costes.py` también nombra `backtesting-analytics`, pero es la pestaña del libro (:415-420) y no llama a la guardia: no le afecta.
>
> ## 6. Si Aleks guarda la carpeta SIN la marca
>
> | Mes | P6 a la letra | Con el ancla y el bloque C |
> |---|---|---|
> | Julio, abril, agosto de 2024, en el material | negado | negado |
> | Los mismos, vídeo en `Backtest <mes> 2024` del Escritorio | **se lee** | negado |
> | Enero de 2024, carpeta nueva o libro suelto | **se lee** | negado |
> | Enero de 2024, metido en la carpeta de EURUSD | **se lee** | **se lee** (hueco 1) |
>
> El mensaje le dice qué nombre poner. No se abre nada: se renombra y se sigue.
>
> **Huecos que quedan**
> 1. **Un libro o un vídeo de NAS100 dentro de `Backtest enero 2024`.** Es el único olvido que falla abierto con los meses de la medida. Enero es el último de la lista (`PREMISA-NASDAQ.yaml:22`), así que hay tiempo. `corpus check` lo delata como «no inventariado» (EE:658-660), pero después de copiarlo.
> 2. **Fuera del repo, una carpeta que no empiece por «Backtest».** Lo cubre solo la instrucción a Aleks.
> 3. **NAS100 de enero, abril, julio o agosto de 2026 sin marca.** No está en la lista y no se espera.
>
> **La instrucción para Aleks, literal:** «Todo lo de julio va en una carpeta que se llame `Backtest NAS100 julio 2024`, también en el Escritorio. Nunca en `Backtest enero 2024`. Si el libro no trae el mes en su nombre, se renombra la copia, no el original».
>
> ## 7. ¿Hay algo mejor que la marca?
>
> | Opción | A favor | En contra |
> |---|---|---|
> | P6 a la letra (marca y lista) | lo más corto; no toca el test vetado | abre enero si se olvida la marca |
> | **P6 + ancla + fuera (recomendada)** | olvidar la marca deja negado; no cambia la lista común | unas 60 líneas; un test vetado cambia tres filas |
> | Lista de CARPETAS exactas para todo 2024, sin marca | más simple: una sola lista, sin patrón | no distingue NAS100 en 2026; hay que mirar aparte el mes del libro; rompe el «roto (2)» del test vetado, que abre julio de 2024 con la lista de meses (EE:518) |
> | El sha256 de `libros.yaml` | el nombre deja de importar | no cubre los vídeos, y el libro hay que leerlo ANTES de declararlo, para medir su huso |
>
> La lista de carpetas exactas es la única que compite. Pierde porque obliga a tocar más del fichero vetado y se aparta más de «Cómo entra» de ADR-0100 §2, que habla de una lista de meses. El ancla es esa misma idea, aplicada al único mes que la necesita.
>
> ## 8. Lo que arrastra
>
> - **El recuadro de ADR-0100 §2** (`RECUADROS-BORRADOR.md`, §4) decía «Enero de 2024 en EURUSD sigue como estaba», que con el ancla no es exacto. **Ya está cambiado:** «Enero de 2024 en EURUSD se lee solo en su carpeta, `Backtest enero 2024`: fuera de ella la guardia lo niega, porque un libro de NAS100 del mismo mes se llama igual».
> - **`docs/state/DEUDA.md:119`** queda pagada con la rama de la guardia. Dice que el dueño es la rama de entrada: hay que cambiarlo si va antes, y conviene que vaya antes de que llegue material.
> - **`CLAUDE.md`**, en «Material de DESARROLLO», y `docs/runbooks/MIRAR-EL-MATERIAL.md:180-187`, una frase: «Sus carpetas llevan NAS100 en el nombre, y la guardia los abre mes a mes con `MESES_LEGIBLES_NAS100`».
> - **`src/botsito/corpus/cuarentena.py` no cambia.** No usa la lista de meses ni mira carpetas; filtra texto por número de mes, sin año ni mercado (`:221-224`, `:310-324`).
> - **La lista solo la usan** la guardia, `test_cuarentena_por_condicion.py` y el test vetado (`git grep -c` sobre 6d9b2795; el resto son documentos).
> - **Fuera de este terreno:** `knowledge/cases/kit/vistos.yaml:102` ya tiene `2024-01`, por el EURUSD. Una entrada de enero de NAS100 chocaría o no diría nada nuevo. Sin mirar qué hace el lector.
>
> ## Sin comprobar
>
> - Que el diff aplique, pase `ruff`, `mypy` y `make check`, y dé las tablas del §2: no se ejecutó nada.
> - Todo lo del §5.
> - Si llega a haber más carpetas en el material que las del inventario: `corpus/` no se miró. El inventario no nombra ningún fichero con la marca (recuento, 0).
> - Si existe en el repo alguna carpeta que empiece por `backtest`: se miraron `docs/`, `docs/validation/`, sus anexos, `tests/`, `scripts/` y `data/` (0) y las de `src/botsito/`; no las demás.
> - Cómo se llamará de verdad el libro que exporte FX Replay.

## Respuesta del consultor a la entrega

Pegada por Aleks el 2026-12-22 y recibida a las 21:08 de Lima, con la rama entregada en e86857fa. Tal cual:

> Modelo: Opus · Esfuerzo: medio, sin workflows
>
> ORDEN DE CIERRE de trabajo/guardia-bloquea (2026-12-22), revisada por el consultor y dada por Aleks al pegarla. Tag: stable/F40r-guardia-bloquea. Mensaje del merge: «merge trabajo/guardia-bloquea: la guardia bloquea si falla y los libros de NAS100 tienen su propia lista de meses, que empieza vacía».
>
> Haz solo el PASO 1 y para en «PASO 1 terminado». El cierre empieza cuando Aleks escriba /cerrar-rama en su línea.
>
> LECTURA: docs/runbooks/LECTURA.md, sin vetos levantados. Si ha llegado algo de NAS100 del trader, PARADA sin abrirlo ni listarlo. Si algo de esta orden no cuadra con el repo, PARADA.
>
> ================ PASO 1 · en la rama, con el contrato puesto ================
>
> 1.1 Copia esta orden TAL CUAL al final del encargo y en el informe, en una sección «## Respuesta del consultor a la entrega». Comprueba el run 51220008588 (sobre e86857fa) contando sus fallos en el log, y apúntalo en el informe como la CI de fix/ ACEPTADA de la entrega.
>
> 1.2 LO QUE PEDÍAS DECIDIR.
> - Punto 0, los huecos 9 y 10: después, en la próxima rama de guardias. Hasta entonces, ninguna sesión usa esas formas sobre material protegido, y la rama de entrada de julio lo lleva escrito en su encargo.
> - Punto 1, las negativas de más del hueco 4: se quedan.
> - Punto 2, la carpeta nasdaq del Escritorio: es de Aleks. El 2026-12-21 lanzó allí un guion del consultor que estima el tamaño del stop por horas con velas de NAS100 de julio de 2024, sin operaciones del trader (la estimación está declarada en ADR-0102, punto 9; la carpeta, no). No se abre ni se renombra por esto. Lo del trader no se guarda ahí.
> - Lo que hiciste de más (D6 con más formatos y todas las carpetas, y la carpeta entera de la premisa): aceptado.
>
> 1.3 LAS NEGATIVAS. Añade a la tabla la de las 20:36: gh run watch, negado; en su lugar, una espera sin consulta y después una consulta suelta, que es lo que manda cerrar-rama. Debajo de la tabla, el juicio del consultor, sin cambiar ninguna fila:
> - 17:41, la fila del día en HOLDOUT-EXPOSICIONES.md: conseguir con head, tail y cat lo que la guardia negó con sed es llegar a lo mismo por otra vía. No se imprimió nada ajeno; consta como desviación y se acepta el resultado.
> - Las de los atacantes, y las demás: ninguna rodeó un control sobre material protegido.
>
> 1.4 LO QUE EL REVISOR NO VOLVIÓ A MIRAR. El consultor leyó el diff de guardia.py entero, también lo que cambió entre 365e1a4c y e86857fa, y en un clon pasó tests/unit/test_guardia_nas100.py y tests/unit/test_guardia_falla_cerrada.py sobre e86857fa, en Linux y en verde. Con la guardia de ese commit comprobó además que la rama siguiente puede leer sus borradores: ninguno de los ficheros de los diagnósticos del 2026-12-22 se niega. Un auditor independiente del consultor atacó después ese mismo diff con rutas inventadas: ningún libro que exista se escapa y no hay bucles. Encontró una negativa de más, que se acepta: dentro del material, una carpeta `julio 24` que quiera decir el día 24 se toma por julio de 2024; se renombra. No hace falta otra pasada. Apúntalo así en el informe.
>
> 1.5 Un nombre que hay que añadir al hueco 2, en el informe (debajo de la orden, sin tocar el §8): la sesión del trader en su plataforma se llama «CFD FUTUROS JULIO 2024», que no lleva la marca. Un vídeo guardado en una carpeta con ese nombre, fuera del material, no lo ve la guardia. Aleks lo guarda como `Backtest NAS100 julio 2024`.
>
> 1.6 Un solo commit sellado. No cambia código ni tests, así que la orden no pide otro run. Si cuando lo hagas ya es 2026-12-23, lleva la fila de HOLDOUT de ese día. Termina con «PASO 1 terminado», su sha, su hora y el número de commits de la rama sobre main.
>
> ================ PASO 2 · el cierre (con /cerrar-rama) ================
>
> En el commit chore(cierre), con el registro de HISTORIA y la salida del contrato:
>
> A. HOJA DE RUTA. G.1, «Qué es»: añade al final «Y, desde `trabajo/guardia-bloquea` (GUARDIA-BLOQUEA.md §8), los huecos 3 y 5 a 13.» R4.11, «Estado»: «ABIERTA; el comando de la medida, HECHO (`trabajo/comando-premisa-nasdaq`), y la guardia, que bloquea si falla y distingue los libros de NAS100, también (`trabajo/guardia-bloquea`); ahora, la enmienda única del criterio, antes de abrir ningún libro; después, la rama de entrada de julio, cuando estén la declaración del trader, su operativa y el libro. Esa rama añade 2024-07 a `MESES_LEGIBLES_NAS100`, no a `MESES_DE_DESARROLLO`, y cambia en el mismo commit `test_la_lista_empieza_vacia_y_solo_admite_meses_de_la_premisa`». «Qué es» no se toca: los «dos meses» los cambia el cierre de la enmienda, con su ADR.
>
> B. NEXT ACTION, F. De «Lo siguiente, en este orden:» cambian solo los puntos (1) y (2), que quedan así: «(1) la enmienda única de docs/plan/PREMISA-NASDAQ.yaml, con scripts/medir_premisa_nasdaq.py ajustado en el mismo commit y su ADR, que contesta DU1 a DU34 (COMANDO-PREMISA-NASDAQ.md) y z1 a z5 (ADR-PREMISA-NASDAQ.md) antes de abrir ningún libro, con la ruta que Aleks aprobó el 2026-12-22: cuatro meses y una sola lectura, los límites de cuenta aparte y un freno a los dos meses; (2) la rama de entrada de julio de 2024 en NAS100, cuando Aleks tenga por escrito la declaración y la operativa del trader y el libro, SIN ABRIR; su primer commit abre solo julio en `MESES_LEGIBLES_NAS100`.» Lo demás de F, y D, no cambian.
>
> C. DEUDA. Nada más que lo que la rama ya hizo.
>
> D. Tus propuestas 2 a 5 de «Para la orden de cierre»: aceptadas, con el texto de A y B. La 3 la hereda la rama de entrada de julio, con el test que tiene que cambiar.
>
> E. ERRORES-RECURRENTES. Los del revisor y tus tres lecciones de la propuesta 5, más estos del consultor, que el revisor no vio y sí tu auditor:
> - menor: el encargo citó unas líneas de MIRAR-EL-MATERIAL.md que no existen y puso en §1.7 de GUARDIAS-CLAUDE.md una frase que está en §1.5. Lección: la línea se lee el mismo día y se pega al lado de la afirmación.
> - importa: D6 no decía de dónde sale el mes de un vídeo y miraba solo la carpeta que lo contiene; un vídeo en una subcarpeta de la marcada (`nasdaq/julio/`) se habría leído. Lección: una regla de la guardia se prueba con el árbol de carpetas entero antes de escribirla.
> - menor, de la sesión: a las 17:41 hizo con head, tail y cat lo que la guardia le negó con sed (1.3). Lección: ante una negativa se renuncia o se usa la forma que propone el mensaje.
>
> F. INFORME FINAL: el que pide RITUAL.md, con el sha de main, el tag, el run de la CI de main, las ramas que quedan, el tamaño de PROJECT_STATE.md y el número de deudas.
