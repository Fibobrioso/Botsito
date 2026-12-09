"""0.0.11: cuantas preguntas declara el PREREGISTRO.md de main, leido con el lector de la puerta.
Solo imprime recuentos. Se ejecuta desde la raiz del repo: uv run python contar_preguntas.py"""

import subprocess

from botsito.cases.holdout import _PREGUNTA, preguntas_del_preregistro

datos = subprocess.run(
    ["git", "show", "main:docs/validation/PREREGISTRO.md"],
    check=True,
    capture_output=True,
).stdout
texto = datos.decode("utf-8-sig").replace("\r\n", "\n")
print("preguntas (dict de la puerta):", len(preguntas_del_preregistro(texto)))
print("coincidencias de _PREGUNTA.finditer:", sum(1 for _ in _PREGUNTA.finditer(texto)))
print("lineas que empiezan por '- pregunta':", sum(1 for x in texto.splitlines() if x.startswith("- pregunta")))
