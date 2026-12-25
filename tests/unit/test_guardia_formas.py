"""Las formas de comando que la guardia no seguia se niegan enteras, y su mensaje dice cual usar.

Rama `trabajo/conectores-y-decimales` (2026-12-24, docs/validation/CONECTORES-Y-DECIMALES.md; D3 de
su encargo): los huecos 9 y 10 de GUARDIA-BLOQUEA.md §8. No se ensena a la guardia a seguirlas.

Cada caso lleva la forma sobre una ruta protegida INVENTADA y, al lado, la forma correcta sobre un
fichero cualquiera, que sigue pasando. `EN_MAIN` apunta cuales negaba ya la guardia de `main`
(70b68285), medido a mano pasando este fichero en un clon de `main`: aqui solo se comprueba que son
casos de la tabla. Esas no se tocan, y estan para que no dejen de negarse.

Todo EN MEMORIA, con `decidir`, sobre el repo inventado de `test_guardia_enlaces.py`: ningun comando
se ejecuta y nada del material se abre.
"""

from __future__ import annotations

from pathlib import Path
from types import ModuleType

import pytest

from .test_guardia_enlaces import CASO_1, HOL, LIBRO, _decide
from .test_guardia_enlaces import copia as copia
from .test_guardia_enlaces import g as g  # el mismo modulo que los otros tests de la guardia
from .test_guardia_enlaces import repo as repo

BIEN = "src/botsito/cli.py"
CARPETA, _, FICHERO = CASO_1.rpartition("/")
PADRE, _, HIJA = CARPETA.rpartition("/")
EN_KNOWLEDGE = CASO_1.removeprefix("knowledge/")

# nombre: (herramienta, la forma que se niega, la forma correcta)
FORMAS: dict[str, tuple[str, str, str]] = {
    "cp -t": ("Bash", f"cp -t salida '{LIBRO}'", f"cp {BIEN} salida"),
    "cp -t pegado": ("Bash", f"cp -tsalida '{LIBRO}'", f"cp {BIEN} salida"),
    "cp -vt": ("Bash", f"cp -vt salida {CASO_1}", f"cp -v {BIEN} salida"),
    "cp --target-directory": (
        "Bash",
        f"cp --target-directory=salida {CASO_1}",
        f"cp {BIEN} salida",
    ),
    "mv -t": ("Bash", f"mv -t salida {CASO_1}", f"mv {BIEN} salida"),
    "< tras llaves": ("Bash", f"{{ cat; }} < '{LIBRO}'", f"cat < {BIEN}"),
    "< tras parentesis": ("Bash", f"( cat ) < '{LIBRO}'", f"( cat ) < {BIEN}"),
    "< tras un bucle": (
        "Bash",
        f"while read n; do echo $n; done < {CASO_1}",
        f"while read n; do echo $n; done < {BIEN}",
    ),
    "$(<f)": ("Bash", f'echo "$(<{CASO_1})"', f'echo "$(cat {BIEN})"'),
    "cd -": ("Bash", f"cd {CARPETA} && cd ../../../.. && cd - && cat {FICHERO}", f"cat {BIEN}"),
    "cd que falla, con ;": (
        "Bash",
        f"cd knowledge; cd ../src/no-existe; cat {EN_KNOWLEDGE}",
        "cd src; cat botsito/cli.py",
    ),
    "cd que falla, con ||": (
        "Bash",
        f"cd no-existe || cat {CASO_1.replace('/1/', '/./1/')}",
        "cd src && cat botsito/cli.py",
    ),
    "cd que falla y salto": (
        "Bash",
        f"cd knowledge\ncd ../src/no-existe\ncat {EN_KNOWLEDGE}",
        "cd src\ncat botsito/cli.py",
    ),
    "${S:-ruta}": ("Bash", f"S=; cat ${{S:-{CASO_1}}}", f"S={BIEN}; cat $S"),
    "${S:=ruta}": ("Bash", f"S=; cat ${{S:={CASO_1}}}", f"S={BIEN}; cat ${{S}}"),
    "${S:+ruta}": ("Bash", f"S=x; cat ${{S:+{CASO_1}}}", f"S={BIEN}; cat $S"),
    "${S+ruta}": ("Bash", f"S=x; cat ${{S+{CASO_1}}}", f"S={BIEN}; cat $S"),
    "S+=": ("Bash", f"S={PADRE}/; S+={HIJA}/{FICHERO}; cat $S", f"S={BIEN}; cat $S"),
    "grep -d recurse": ("Bash", f"grep -d recurse dato {HOL}", "grep -r dato src"),
    "grep -drecurse": ("Bash", f"grep -drecurse dato {HOL}", "grep -r dato src"),
    "grep --directories=recurse": (
        "Bash",
        f"grep --directories=recurse dato {HOL}",
        "grep -r dato src",
    ),
    "grep -d recurse, desde mas arriba": (
        "Bash",
        "grep -d recurse dato knowledge/cases",
        "grep -d recurse dato src",
    ),
    "grep -d recurse, en la raiz": ("Bash", "grep -d recurse dato .", "grep -d recurse dato src"),
    "grep -hd recurse, en la raiz": ("Bash", "grep -hd recurse dato .", "grep -r dato src"),
    "grep --dir=recurse": ("Bash", "grep --dir=recurse dato .", "grep -r dato src"),
    "grep --rec": ("Bash", "grep --rec dato .", "grep -r dato src"),
    "find -L": (
        "Bash",
        f"find -L {CARPETA} -name '*.yaml' -exec cat {{}} +",
        "find src -name '*.py' -exec cat {} +",
    ),
    "$(git rev-parse --show-toplevel)/ruta": (
        "Bash",
        f"cat $(git rev-parse --show-toplevel)/{CASO_1}",
        f"cat $(git rev-parse --show-toplevel)/{BIEN}",
    ),
    "$(git rev-parse --show-cdup)ruta": (
        "Bash",
        f"cat $(git rev-parse --show-cdup){CASO_1}",
        f"cat {BIEN}",
    ),
    "$(git rev-parse ruta)": ("Bash", f"cat $(git rev-parse {CASO_1})", f"cat {BIEN}"),
    "PowerShell, acento grave": (
        "PowerShell",
        f"Get-Content {LIBRO.replace(' ', '` ')}",
        f"Get-Content '{BIEN}'",
    ),
    "PowerShell, acento grave en una letra": (
        "PowerShell",
        f"Get-Content {CASO_1.replace('hold', 'ho`ld')}",
        f"Get-Content {BIEN}",
    ),
    "PowerShell, .Replace": (
        "PowerShell",
        f"Get-Content ('{CASO_1.replace('/1/', '/Z/')}'.Replace('Z','1'))",
        f"Get-Content '{BIEN}'",
    ),
    "PowerShell, .Insert": (
        "PowerShell",
        f"Get-Content '{CASO_1[:18]}'.Insert(18, '{CASO_1[18:]}')",
        f"Get-Content '{BIEN}'",
    ),
    "PowerShell, git -C grep --no-index": (
        "PowerShell",
        f"git -C . grep --no-index dato {CASO_1}",
        "git grep dato -- src",
    ),
    "PowerShell, git -C grep --no-index sobre un libro": (
        "PowerShell",
        f"git -C . grep --no-index dato -- '{LIBRO}'",
        "git grep dato -- src",
    ),
    "PowerShell, git -C grep --no-index sin ruta": (
        "PowerShell",
        "git -C knowledge grep --no-index dato",
        "git grep dato -- src",
    ),
    "PowerShell, git -C a la carpeta": (
        "PowerShell",
        f"git -C {CARPETA} grep --no-index dato",
        "git grep dato -- src",
    ),
    # Las que encontro el ataque (primera ronda): otra escritura de las de arriba.
    "grep -r3": ("Bash", "grep -r3 dato .", "grep -r3 dato src"),
    "grep -rm1": ("Bash", "grep -rm1 dato .", "grep -rm1 dato src"),
    "grep -3d recurse": ("Bash", "grep -3d recurse dato .", "grep -3 dato Makefile"),
    "grep con la opcion en una variable": (
        "Bash",
        "S='-d recurse'; grep $S dato .",
        "S=-n; grep $S dato Makefile",
    ),
    "grep con la opcion en llaves": ("Bash", "grep -{n,r} dato .", "grep -{n,r} dato src"),
    "cp con el origen en llaves": ("Bash", f"cp {CASO_1}{{,.bak}}", f"cp {BIEN}{{,.bak}}"),
    "cp --recu": ("Bash", "cp --recu knowledge salida", "cp --recu src salida"),
    "cp --arch": ("Bash", "cp --arch knowledge salida", "cp --arch src salida"),
    "cp -t en una variable": ("Bash", f"S='-v -t salida'; cp $S {CASO_1}", f"cp -v {BIEN} salida"),
    "exec <": ("Bash", f"exec < {CASO_1}; cat", f"exec < {BIEN}; cat"),
    "exec 3<": ("Bash", f"exec 3< {CASO_1}; cat <&3", f"exec 3< {BIEN}; head -5 {BIEN}"),
    "una orden dentro de ${S:-}": ("Bash", f'echo "${{S:-$(<{CASO_1})}}"', f'echo "$(cat {BIEN})"'),
    "echo ${S:=ruta} y despues $S": (
        "Bash",
        f"S={BIEN}; S=; echo ${{S:={CASO_1}}}; cat $S",
        f"S={BIEN}; echo $S; cat $S",
    ),
    "S=x delante de la orden": ("Bash", f"S={CASO_1}; S={BIEN} cat $S", f"S={BIEN}; cat $S"),
    "printf -v S": ("Bash", f"S={BIEN}; printf -v S %s {CASO_1}; cat $S", f"S={BIEN}; cat $S"),
    "cd a -, en una variable": (
        "Bash",
        f"cd {CARPETA} && cd ../../../.. && S=- && cd $S && cat {FICHERO}",
        "S=src; cd $S && cat botsito/cli.py",
    ),
    "cd con un espacio al final": (
        "Bash",
        f"cd knowledge; cd '../src '; cat {EN_KNOWLEDGE}",
        "cd 'src'; cat botsito/cli.py",
    ),
    "cd por una carpeta que no existe": (
        "Bash",
        f"cd knowledge; cd no-existe/../../src; cat {EN_KNOWLEDGE}",
        "cd src/../src; cat botsito/cli.py",
    ),
    "env cd": ("Bash", f"cd knowledge; env cd ../src; cat {EN_KNOWLEDGE}", f"env cat {BIEN}"),
    "find -L tras un cd": (
        "Bash",
        f"cd src && find -L ../{CARPETA} -type f -exec cat {{}} +",
        "cd src && find . -name '*.py' -exec cat {} +",
    ),
    "PowerShell, --no-index entre comillas": (
        "PowerShell",
        "git grep '--no-index' dato knowledge",
        "git grep dato -- src",
    ),
    "PowerShell, --no-exclude-standard": (
        "PowerShell",
        "git grep --untracked --no-exclude-standard dato knowledge",
        "git grep --untracked dato -- src",
    ),
    "PowerShell, .Replace con mas parentesis": (
        "PowerShell",
        f"Get-Content (('{CASO_1.replace('/1/', '/Z/')}')).Replace('Z','1')",
        f"(Get-Content '{BIEN}').Trim()",
    ),
}

# Lo que ya negaba la guardia de main, medido con este mismo fichero (CONECTORES-Y-DECIMALES.md).
EN_MAIN = (
    "${S+ruta}",
    "grep -d recurse",
    "grep -drecurse",
    "grep --directories=recurse",
    "grep -d recurse, desde mas arriba",
    "find -L",
    "$(git rev-parse --show-toplevel)/ruta",
    "PowerShell, acento grave en una letra",
    "PowerShell, .Replace",
    "PowerShell, git -C grep --no-index",
    "PowerShell, git -C grep --no-index sobre un libro",
    "PowerShell, git -C a la carpeta",
)


def test_las_de_main_estan_en_la_lista() -> None:
    assert set(EN_MAIN) <= set(FORMAS)


@pytest.mark.parametrize("nombre", FORMAS)
def test_la_forma_se_niega(g: ModuleType, repo: Path, nombre: str) -> None:
    herramienta, forma, _ = FORMAS[nombre]
    motivo = _decide(g, repo, herramienta, {"command": forma})
    assert motivo is not None, forma


@pytest.mark.parametrize("nombre", FORMAS)
def test_la_forma_correcta_sigue_pasando(g: ModuleType, repo: Path, nombre: str) -> None:
    herramienta, _, correcta = FORMAS[nombre]
    motivo = _decide(g, repo, herramienta, {"command": correcta})
    assert motivo is None, f"{correcta}\n{motivo}"


def test_git_no_index_con_un_fichero_de_fuera(g: ModuleType, repo: Path, copia: Path) -> None:
    """`git diff` y `git grep` con `--no-index` leen lo de fuera del repo, y `git diff` lo hace
    tambien sin la opcion si una de las rutas esta fuera."""
    fuera = (copia / CASO_1).as_posix()
    for orden in (
        f"git diff --no-index {BIEN} '{fuera}'",
        f"git diff {BIEN} '{fuera}'",
        f"git grep --no-index dato {BIEN} '{fuera}'",
        f"git -C . grep --no-index dato {BIEN} '{fuera}'",
    ):
        assert _decide(g, repo, "Bash", {"command": orden}) is not None, orden
    assert _decide(g, repo, "Bash", {"command": f"git diff main -- {BIEN}"}) is None


def test_find_con_opciones_delante_de_una_copia(g: ModuleType, repo: Path, copia: Path) -> None:
    """Con `-L` delante, la guardia leia la ruta como parte de la expresion y miraba el repo."""
    for opciones in ("-L", "-H", "-P -O2", "-D search"):
        orden = f"find {opciones} '{copia.as_posix()}' -name '*.yaml' -exec cat {{}} +"
        assert _decide(g, repo, "Bash", {"command": orden}) is not None, orden


LEGITIMOS = (
    "git log --oneline -- src | grep -- '--detach'",
    "git log --oneline -- src | grep -e '--diagnostico'",
    "git log --oneline -- src | grep -e '-def '",
    "grep -d skip dato Makefile",
    "git log --oneline -- src | grep -vd skip x",
    "mkdir -p nueva && cd nueva && ls; echo listo",
    "git diff $(git rev-parse refs/heads/main) -- src",
    "git log --oneline $(git rev-parse @{u})..HEAD -- src",
    "git log -1 $(git rev-parse refs/tags/stable/F40t-huso) -- src",
    "curl https://api.github.com/repos/a/b/commits/$(git rev-parse HEAD)/check-runs",
)


@pytest.mark.parametrize("orden", LEGITIMOS)
def test_un_legitimo_sigue_pasando(g: ModuleType, repo: Path, orden: str) -> None:
    """Los que la primera version negaba de mas (el ataque, atacante B), y el de RITUAL.md."""
    motivo = _decide(g, repo, "Bash", {"command": orden})
    assert motivo is None, motivo


def test_git_en_un_clon(g: ModuleType, repo: Path, copia: Path) -> None:
    """Lo que el clon sigue, como en main: habla la regla de `git diff` sin rutas, porque el repo
    inventado sigue material. Un caso del clon, y cualquiera con uno de fuera, se niegan."""
    (copia / ".git").write_text("gitdir: inventado", encoding="utf-8")
    fuera, vacia = copia.as_posix(), repo.parent / "vacia"
    vacia.mkdir()
    (vacia / "pat").write_text("x", encoding="utf-8")
    pat = (vacia / "pat").as_posix()
    en_el_clon = _decide(g, repo, "Bash", {"command": f"git -C '{fuera}' diff main -- knowledge"})
    assert en_el_clon is not None and "`git diff` sin rutas" in en_el_clon
    for orden in (
        f"git diff {BIEN} '{fuera}/{CASO_1}'",
        f"git -C '{fuera}' grep --no-index dato -- knowledge",
        f"git -C '{fuera}' diff {CASO_1} '{pat}'",
        f"git -C '{fuera}' diff knowledge '{vacia.as_posix()}'",
        f"cd '{fuera}' && git diff {CASO_1} '{pat}'",
        f"S=--no-index; git -C '{fuera}' diff $S {CASO_1} '{pat}'",
        f"git -C '{fuera}' diff --no-{{index,index}} {CASO_1} '{pat}'",
        f"git -C '{fuera}' blame {CASO_1}",
        f"git -C '{fuera}' cat-file -p HEAD:./{CASO_1}",
        f"git -C '{fuera}' archive HEAD {HOL}",
    ):
        motivo = _decide(g, repo, "Bash", {"command": orden})
        assert motivo is not None and "sin rutas puede" not in motivo, orden
    # Un fichero de fuera no cuenta como ruta nombrada: se sigue mirando la raiz, como en main.
    for orden in (
        f"git log -p -O '{pat}'",
        f"git diff -O '{pat}' main",
        f"git grep -f '{pat}'",
        "git -C src log -p -S --no-index",
        "git -C src diff main -S --no-index",
    ):
        assert _decide(g, repo, "Bash", {"command": orden}) is not None, orden


# Lo que encontro la segunda ronda del ataque: lo que la primera version relajo de mas, y otras
# escrituras de lo mismo.
DE_LA_SEGUNDA = (
    "grep --regexp -- --recursive knowledge",
    "grep --include -- --recursive dato knowledge",
    'S=; grep -e "$S" --recursive knowledge',
    "grep --regexp -- -rn5 knowledge",
    'S=; grep -e "$S" -rn5 knowledge',
    "grep -$(echo r) dato knowledge",
    f"cd {HOL}; cd ../../../src/no-existe; echo 1/*",
    f"cd {HOL}; cd ../../../src/no-existe; printf '%s ' 1/*",
    f"S={BIEN}; printf -v 'S[0]' %s {CASO_1}; cat $S",
    f"S={BIEN}; read -aS; cat $S",
    f"S=; echo ${{S[0]:={CASO_1}}}; cat $S",
    f"cd knowledge; cd ' src'; cat {EN_KNOWLEDGE}",
    f"cd knowledge; command nice cd ../src; cat {EN_KNOWLEDGE}",
    f"cd src && find -- ../{CARPETA} -type f -exec cat {{}} +",
)


@pytest.mark.parametrize("orden", DE_LA_SEGUNDA)
def test_la_segunda_ronda(g: ModuleType, repo: Path, orden: str) -> None:
    assert _decide(g, repo, "Bash", {"command": orden}) is not None


def test_printf_sin_v_no_olvida_nada(g: ModuleType, repo: Path) -> None:
    orden = f"S={BIEN}; printf '%s' S; cat $S"
    assert _decide(g, repo, "Bash", {"command": orden}) is None


# Lo que encontro el revisor: `main` lo negaba y la rama no, porque ya no sabia cuanto vale
# la variable y estas reglas, con lo que no saben, no dicen nada.
VALOR_OLVIDADO = (
    f'S={CASO_1}; curl "file://{{raiz}}/${{S:-x}}"',
    f"S={HOL}/1; echo ${{S%/}}/*",
    f"S={HOL}/1; echo ${{S:-x}}/*",
    f"S={HOL}/1; echo ${{S:=x}}/*",
    f"S={HOL}/1; ls -d ${{S%/}}/*",
    f"for d in {HOL}/1/; do echo ${{d%/}}/*; done",
    f"echo ${{PWD%/}}/{HOL}/1/*",
    f"S={HOL}/1; printf -v n S; echo $S/*",
    f"S={HOL}/1; S={HOL}/1 true; echo $S/*",
    f"cd src && find -D -exec cat ../{CASO_1} +",
    f"cd src && find -D -exec ../{HOL}/1 -name x",
)


@pytest.mark.parametrize("orden", VALOR_OLVIDADO)
def test_lo_que_se_deja_de_saber_no_abre_nada(g: ModuleType, repo: Path, orden: str) -> None:
    orden = orden.replace("{raiz}", repo.as_posix())
    assert _decide(g, repo, "Bash", {"command": orden}) is not None, orden


@pytest.mark.parametrize("nombre", ["cp -t", "mv -t", "cd -", "PowerShell, acento grave"])
def test_habla_la_regla_de_las_formas(g: ModuleType, repo: Path, nombre: str) -> None:
    """Se niegan por ser esa forma, no por otra regla."""
    herramienta, forma, _ = FORMAS[nombre]
    assert g.R_FORMAS in (_decide(g, repo, herramienta, {"command": forma}) or "")


@pytest.mark.parametrize("orden", [f"S=\ncat ${{S:-{CASO_1}}}", f"S={BIEN}\nS+=x\ncat $S"])
def test_tambien_dentro_de_un_guion(g: ModuleType, repo: Path, orden: str) -> None:
    """El comando no lleva ningun `$`: lo lleva el guion que lanza."""
    (repo / "guion.sh").write_text(orden + "\n", encoding="utf-8", newline="\n")
    assert _decide(g, repo, "Bash", {"command": "bash guion.sh"}) is not None
    (repo / "guion.sh").write_text(f"cat {BIEN}\n", encoding="utf-8", newline="\n")
    assert _decide(g, repo, "Bash", {"command": "bash guion.sh"}) is None


def test_el_cwd_de_un_lanzador_de_python(g: ModuleType, repo: Path) -> None:
    """Si esa carpeta no existe, Python no lanza nada: no es un `cd` que falla y sigue."""
    codigo = "import subprocess, sys; subprocess.run(['git', 'status'], cwd=sys.argv[1])"
    assert _decide(g, repo, "Bash", {"command": f'python -c "{codigo}" src'}) is None
    malo = f"import subprocess; subprocess.run(['cat', '{FICHERO}'], cwd='{CARPETA}')"
    assert _decide(g, repo, "Bash", {"command": f'python -c "{malo}"'}) is not None
