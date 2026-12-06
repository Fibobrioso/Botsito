"""Escribe runner_literal.py: cada mutacion con su fichero, su cambio y su orden de pytest
LITERALES, como pide la guardia (lo que se ejecuta tiene que poder leerse al inspeccionar).

No ejecuta nada: solo lee mutaciones_datos.py y escribe el runner, los dos en AQUI, la carpeta de
trabajo de la sesion donde corrio (rutas literales, como pide la guardia: ni argumentos ni
`__file__`). Para repetirlo: copiar los dos ficheros a una carpeta, poner su ruta en AQUI, crear el
clon de CLON con `git worktree add --detach` y lanzar el runner_literal.py que escribe.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

AQUI = Path("C:/Users/USER/AppData/Local/Temp/claude/s/596325508623/scratchpad")
spec = importlib.util.spec_from_file_location("mutaciones_datos", AQUI / "mutaciones_datos.py")
assert spec is not None and spec.loader is not None
datos = importlib.util.module_from_spec(spec)
spec.loader.exec_module(datos)

CLON = "C:/Users/USER/mut-preparacion-julio-2024"
PYTHON = "C:/Users/USER/Desktop/Bot v3/.venv/Scripts/python.exe"

todas = [(datos.GUION, n, a, d, datos.TESTS, c) for n, a, d, c in datos.MUTACIONES]
todas += [(f, n, a, d, datos.TESTS_YAML, c) for f, n, a, d, c in datos.MUTACIONES_YAML]

lineas = [
    '"""Generado por generar_runner.py: cada paso, literal. Solo escribe en el clon."""',
    "",
    "import subprocess",
    "from pathlib import Path",
    "",
    "resultados = []",
    "",
]
for rel, nombre, arreglo, deshecho, tests, cazan in todas:
    ruta = f"{CLON}/{rel}"
    orden = [PYTHON, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
    orden += [f"{tests}::{c}" for c in cazan]
    lineas += [
        f"ruta = Path({ruta!r})",
        "original = ruta.read_bytes().decode('utf-8')",
        f"if original.count({arreglo!r}) != 1:",
        f"    print('NO APLICA | ' + {nombre!r})",
        f"    resultados.append(({nombre!r}, False))",
        "else:",
        "    try:",
        f"        ruta.write_bytes(original.replace({arreglo!r}, {deshecho!r}).encode('utf-8'))",
        f"        r = subprocess.run({orden!r}, cwd={CLON!r}, capture_output=True, check=False)",
        "    finally:",
        "        ruta.write_bytes(original.encode('utf-8'))",
        "    rojo = r.returncode != 0",
        f"    resultados.append(({nombre!r}, rojo))",
        f"    print(('ROJO  | ' if rojo else 'VERDE | ') + {rel!r} + ' | ' + {nombre!r})",
        "",
    ]
for tests in (datos.TESTS, datos.TESTS_YAML):
    orden = [PYTHON, "-m", "pytest", "-q", "-p", "no:cacheprovider", tests]
    lineas += [
        f"r = subprocess.run({orden!r}, cwd={CLON!r}, capture_output=True, check=False)",
        f"print('con todo intacto, ' + {tests!r} + ': ' + ('verde' if r.returncode == 0 else 'ROJO'))",
    ]
lineas += [
    "print(f'mutaciones cazadas: {sum(1 for _, x in resultados if x)} de {len(resultados)}')",
    "",
]
(AQUI / "runner_literal.py").write_text("\n".join(lineas), encoding="utf-8")
print(f"runner_literal.py: {len(todas)} mutaciones")
