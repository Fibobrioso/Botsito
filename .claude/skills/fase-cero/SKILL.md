---
name: fase-cero
description: Hace la fase 0 de un encargo de Bot v3 -la 0.0 y el inventario medidos en el repo, el encargo contrastado por el auditor, y la PARADA con las decisiones para el consultor, o las decisiones de la sesion si el encargo dice cuando seguir- y, cuando llega su respuesta, la copia tal cual y la aplica punto por punto. Usala cuando un encargo pide «FASE 0», un inventario o una PARADA antes de escribir codigo, y cuando llega la respuesta del consultor a esa PARADA.
argument-hint: "<rama>"
---

# fase-cero

Una fase 0 existe para que el consultor decida sobre lo MEDIDO y no sobre lo supuesto. Esta skill
dice el orden y las puertas; las reglas viven en `CLAUDE.md` («Que se puede mirar y que no»,
«Como se trabaja»), `docs/runbooks/MIRAR-EL-MATERIAL.md` y `docs/runbooks/ERRORES-RECURRENTES.md`.
Si esta skill y esos ficheros discrepan, ganan ellos y se dice en el informe.

## Entradas

| Entrada | De donde sale | Si falta |
|---|---|---|
| El encargo | `docs/encargos/<rama con - en lugar de />.md` | sin el no se empieza: la rama se abre con `abrir-rama` |
| Los puntos a inventariar (a, b, c...) | el encargo, seccion FASE 0 | se pregunta |
| Cuando parar | el encargo: por defecto se para; si dice «no pares: sigue, salvo que...» o es tarea nocturna, se para solo en sus condiciones | se para |
| El informe de la rama | el `artefacto` de `contrato.yaml` | se pregunta |
| El tramo de la rama | el `tramo` de `contrato.yaml`, en `docs/plan/HOJA-DE-RUTA.md` | se pregunta |

## Limites

- **Ni una linea de codigo, spec, knowledge ni parametros** antes de la respuesta, salvo lo que la
  propia FASE 0 del encargo mande escribir (un manifiesto congelado, un test de medida), declarado
  en el informe.
- **Holdout, sin excepciones:**
  - nunca se lista una carpeta que contenga meses reservados, ni su carpeta madre con un filtro
    detras: las rutas se nombran literales EN EL PROPIO COMANDO
    (`git ls-files knowledge/cases/dev knowledge/cases/kit`, no `git ls-files knowledge/cases | grep ...`);
  - lo que pueda contener dias reservados se mide por RECUENTO (`grep -c`, `grep -L`, `wc -l`) y
    sin imprimir contenido ni fechas; `casos_reservados(repo)` se cuenta por mes y no se imprimen
    sus claves;
  - antes de abrir material de desarrollo, `casos_reservados` comprueba que no tiene dias
    reservados (`CLAUDE.md`);
  - ningun agregado de un rango con dias reservados, ninguna captura de Analytics, nada en
    cuarentena ni en tramos no citables;
  - la columna de fechas de un backtest no la lee la sesion ni el auditor: la lee Aleks, una vez
    y antes del sorteo (ADR-0072; `CLAUDE.md`, «Que se puede mirar y que no»); si la fase 0 la
    necesita, es motivo de PARADA;
  - toda exposicion, aunque sea dudosa, se declara el MISMO DIA en
    `docs/validation/HOLDOUT-EXPOSICIONES.md` y en el informe.
- **Una guardia no se rodea.** Ante una negativa de la guardia o del clasificador vale la regla de
  `CLAUDE.md` con ese nombre, entera (letras a) a f)); aqui no se repite.
- **La ayuda de un comando se lee en `src/botsito/cli.py`**, no ejecutando `--help`.
- **Lo que no se puede medir no se afirma**: va en «Lo que no pude medir», con el motivo.

## Herramientas

Read, Grep, Glob y Bash de solo lectura (git de lectura, `uv run python -c` sin escritura,
`uv run pytest <fichero>` de tests concretos), el subagente `auditor-encargo`, y Write o Edit solo
para el informe y lo que la FASE 0 mande escribir.

## El recorrido

1. **Leer el encargo entero**, y las respuestas o añadidos del consultor que ya tenga al final.
2. **Auditarlo antes de usarlo**: lanzar el subagente `auditor-encargo` con la rama y, ademas, la
   LECTURA propia del encargo copiada entera, si la trae (el agente lee por su cuenta
   `docs/runbooks/LECTURA.md`, antes que `CLAUDE.md`). Cada
   afirmacion INCORRECTA o con MATIZ y cada herencia no recogida van al informe en «El encargo
   frente al repo», con su evidencia, y se trabaja con lo medido. Si una cambia lo que se pide, es
   motivo de PARADA aunque el encargo no la prevea.
3. **Inventariar punto por punto**, en el orden del encargo. Cada hallazgo con `fichero:linea` o
   el comando y su salida recortada a lo que demuestra. Cada cifra, contada contra su fuente en
   esta sesion; si la publica mas de un informe, se cita el mas reciente y se dice que hay otro.
   - **Lo primero, «0.0 · Afirmaciones del consultor».** Cada hecho que el encargo da por cierto
     -un fichero, una linea, una cifra, lo que dice una regla, como se comporta un mecanismo- se
     mide en la maquina y se marca CIERTA, FALSA o MATIZ con su evidencia, en una tabla del
     informe, antes del resto del inventario; si el encargo trae su propia lista 0.0, esa entera.
     **Una FALSA que cambia una decision es PARADA**, aunque el encargo diga cuando seguir. Es
     decision de Aleks del 2026-11-29 (la fila de `trabajo/video-enero-2024` en
     `docs/runbooks/ERRORES-RECURRENTES.md`), escrita aqui desde `trabajo/cierre-escrito` (D3).
     El auditor del paso 2 marca lo mismo como CORRECTA, INCORRECTA o MATIZ: CORRECTA es CIERTA e
     INCORRECTA es FALSA.
4. **Las deudas que toca la rama.** Buscar en `docs/state/DEUDA.md` las deudas que nombran los
   ficheros o las piezas que `rutas_permitidas` del contrato deja tocar: un `grep` por cada ruta y
   por el nombre de cada pieza (el modulo, el comando, el test, la skill, la regla). Listarlas en el
   informe, en una seccion «Las deudas que toca la rama», cada una con «se paga», «se deja» o «no
   aplica» y su porque; si no hay ninguna, se dice. Una deuda que la rama pague sale de
   `docs/state/DEUDA.md` a HISTORIA en el commit que la paga, con `docs/state/DEUDA.md` en el
   contrato (`docs/state/README.md`).
5. **Contrastar reglas con su ADR.** Toda regla que el inventario o el encargo usen se busca en el
   ADR del que sale; si no coinciden, manda el ADR y se dice (`CLAUDE.md`, «Una prohibicion escrita
   aqui que no salga de un ADR»). Si ese ADR esta en la lista de `docs/runbooks/LECTURA.md` y el
   encargo no levanta el veto nombrandolo y diciendo que seccion se lee, no se abre: se anota «sin
   contrastar: ADR vetado por LECTURA.md» y lo decide el consultor (`LECTURA.md`, «Quién manda»).
6. **Escribir la seccion de decisiones**, con uno de dos titulos.

   **Si la fase 0 para** (por defecto, o porque se da una condicion del encargo), con esta forma
   exacta:

   ```
   ## Lo que necesito que decidas
   0. <tema>. Opciones: (a) ... (b) ... Recomiendo (a): <porque en una linea>. Coste de (b): <...>.
   1. ...
   ```

   Una decision por punto, numerada desde 0, con opciones, recomendacion y porque. Nunca «lo que
   veas»: si ninguna opcion es recomendable, se dice por que.

   **Si el encargo dice cuando seguir y no se da ninguna de sus condiciones**, la fase 0 no para y
   la seccion se titula exactamente:

   ```
   ## Decisiones de la sesión (sin parada)
   ```

   con «parada» en minusculas, y NINGUNA cabecera de la fase 0 lleva la palabra en mayusculas. Debajo
   va por que no para (ninguna condicion del encargo se da, una por una) y cada decision que la
   sesion toma para seguir, con su porque. El porque del titulo: el hook de arranque
   (`.claude/hooks/estado_sesion.py`) toma por PARADA toda cabecera del informe que contenga
   «PARADA» o «Lo que necesito que decidas» y no «Respuesta del consultor», distinguiendo
   mayusculas; si la ultima va detras de la ultima respuesta del informe y el encargo tiene menos
   respuestas que PARADAS, dice «ESPERANDO al consultor» a la sesion siguiente. Un «(sin PARADA)» o
   un «¿PARADA?» en un titulo lo disparo en ramas anteriores; el hook no cambia (D1 de
   `trabajo/cierre-escrito`).
7. **Sellar y commitear**: `uv run botsito knowledge validate` primero si se toco `knowledge/`;
   despues `make check > make-check.log 2>&1` (exit 0, ningun `failed`, `SELLO`) y commit del
   informe (con `HOLDOUT-EXPOSICIONES.md` si toca).
8. **PARAR, salvo que el encargo diga cuando seguir** (y entonces se sigue y se para solo en sus
   condiciones, dicho en el informe en «Decisiones de la sesión (sin parada)»). Si para, el
   mensaje a Aleks cabe en una pantalla: que se midio (de tres a seis lineas), lo que cambia
   respecto al encargo, la lista numerada de decisiones con la recomendacion, y «Espero tu
   respuesta a la PARADA».

## Cuando llega la respuesta del consultor

1. **Copiarla TAL CUAL al final de `docs/encargos/<rama con - en lugar de />.md` y en el informe**,
   en «Respuesta del consultor a la PARADA», con su fecha. Sin resumir ni corregir.
2. **Aplicarla punto por punto.** Por cada punto numerado: hecho, o PARADA nueva si al aplicarlo
   algo medido lo contradice (un test que dejaria de pasar, un contrato de capas, un fichero
   congelado). Una PARADA nueva lleva el formato del paso 6 para cuando para («## Lo que necesito
   que decidas») y se numera (PARADA 2, 3...). Nunca se ajusta en silencio una decision del
   consultor.
3. Si la respuesta no contesta a un punto de «Lo que necesito que decidas», se pregunta ANTES de
   seguir. Las de «Decisiones de la sesión (sin parada)» no esperan respuesta: el consultor las
   revisa con la rama.

## Artefacto

El informe de la rama con: la 0.0, el inventario por punto, «El encargo frente al repo» (con el
informe del auditor), «Las deudas que toca la rama», «Lo que no pude medir», las exposiciones
declaradas (o «ninguna»), y la seccion de decisiones del paso 6:
«Lo que necesito que decidas» si para, y despues cada respuesta del consultor tal cual; o
«Decisiones de la sesión (sin parada)» si no para.

## Verificacion

- `git diff main --stat` en el commit de la fase 0 (el de la PARADA, o el de antes de seguir si no
  para): el informe, el encargo, el contrato, `PROJECT_STATE.md`, `docs/state/HISTORIA.md`,
  `HOLDOUT-EXPOSICIONES.md` si toca, y lo que la FASE 0 mande escribir.
- La 0.0 esta en el informe, con un veredicto y su evidencia por afirmacion.
- Si no para, ninguna cabecera de la fase 0 lleva «PARADA» ni «Lo que necesito que decidas»: el
  `grep -n "^#"` del informe, filtrado por esas dos, no da ninguna de la fase 0.
- Cada punto de la FASE 0 del encargo tiene su seccion en el informe.
- Toda ruta del inventario se nombra literal en el comando que la mide.
