"""El precio que el fichero guarda con ruido en los decimales, en `scripts/medir_premisa_nasdaq.py`.

Rama `trabajo/conectores-y-decimales` (2026-12-24, D2 de su encargo). La tabla de casos
`docs/validation/CONECTORES-Y-DECIMALES-CASOS.md` se cerro, con su sha256, antes de escribir el
programa y la hizo quien no escribio la regla; aqui se pasa entera, por el comando y por la
lectura propia del oraculo. Y se prueba lo que la tabla no dice: donde sale la linea del recuento
y donde no.
Todos los precios son inventados.
"""

from __future__ import annotations

import hashlib
import importlib.util
import re
import sys
from collections.abc import Iterator, Mapping
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml

import tests.unit.test_medir_premisa_nasdaq as t1
from tests.unit.oraculo_premisa_nasdaq import leer_precios, oraculo

RAIZ = Path(__file__).resolve().parents[2]
CASOS = RAIZ / "docs" / "validation" / "CONECTORES-Y-DECIMALES-CASOS.md"
SHA_DE_LOS_CASOS = "66d9b6770e7155c7a4ba50739eb826734c5760037a075194c3fe186933bffa8f"
MES, DIA = "2024-07", "2024/07/10"
LINEA = "celdas de precio leídas como el múltiplo más cercano de la unidad mínima, por el ruido"


def _los_casos() -> dict[str, dict[str, Any]]:
    texto = CASOS.read_text(encoding="utf-8")
    bloques = re.findall(r"(?ms)^```yaml\n(.*?)^```$", texto)
    assert len(bloques) == 1
    casos = yaml.safe_load(bloques[0])["casos"]
    por_id = {str(c["id"]): c for c in casos}
    assert len(por_id) == len(casos)
    return por_id


LOS_CASOS = _los_casos()


@pytest.fixture(scope="module")
def comando() -> Iterator[ModuleType]:
    spec = importlib.util.spec_from_file_location("medir_premisa_nasdaq", t1.COMANDO)
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["medir_premisa_nasdaq"] = modulo
    try:
        spec.loader.exec_module(modulo)
        modulo.__dict__["cargar_el_criterio"] = t1.con_memoria(modulo.cargar_el_criterio)
        yield modulo
    finally:
        sys.modules.pop("medir_premisa_nasdaq", None)


@pytest.fixture(scope="module")
def repo(tmp_path_factory: pytest.TempPathFactory) -> t1.Repo:
    return t1.Repo(tmp_path_factory.mktemp("decimales") / "repo")


@pytest.fixture(scope="module")
def crit(comando: ModuleType, repo: t1.Repo) -> Any:
    return comando.cargar_el_criterio(repo.raiz)


def test_la_tabla_de_casos_no_ha_cambiado() -> None:
    """Se cerro antes que el programa: cambiarla despues seria acomodarla a lo que el da."""
    assert hashlib.sha256(CASOS.read_bytes()).hexdigest() == SHA_DE_LOS_CASOS
    assert len(LOS_CASOS) == 50


def _cruda(fila: Mapping[str, str]) -> list[str]:
    """La fila del libro, en el orden de CABECERAS, con el cierre cinco minutos despues."""
    hora, minuto = fila["hora"].split(":")
    fin = f"{hora}:{int(minuto) + 5:02d}"
    return [
        f"{DIA} {fila['hora']}:00",
        fila["direccion"],
        fila["entrada"],
        fila["stop"],
        fila["salida"],
        f"{DIA} {fin}:00",
        fila["usd"],
    ]


def _preparado(repo: t1.Repo, caso: Mapping[str, Any]) -> tuple[t1.Caso, list[str]]:
    c = t1.caso({MES: [t1.op("2024-07-10") for _ in caso["filas"]]})
    bloque = c.doc["meses"][MES]
    bloque["unidad_minima"] = caso["unidad_minima"]
    bloque["filas_sin_llenar"] = caso["sin_llenar"]
    bloque["filas_sin_llenar_repetidas"] = caso["sin_llenar_repetidas"]
    return c, t1.preparar(repo, c, crudas={MES: [_cruda(f) for f in caso["filas"]]})


def _exacto(x: Fraction | Decimal | str | None) -> Fraction | None:
    return None if x is None or x == "" else Fraction(x)


@pytest.mark.parametrize("ident", LOS_CASOS)
def test_un_caso_de_la_tabla(comando: ModuleType, repo: t1.Repo, crit: Any, ident: str) -> None:
    caso = LOS_CASOS[ident]
    da = caso["da"]
    c, libros = _preparado(repo, caso)
    decl = comando.interpretar(c.doc, crit)
    (m,) = decl.comprobados()
    con_ruido: dict[str, int] = {}
    if da["error"]:
        # la tabla da el identificador y, en las de una celda, su papel y su causa
        nombre, _, causa = da["error"].partition(" · ")
        with pytest.raises(comando.Parada) as parada:
            comando.leer_libro(m, Path(libros[0].split("=", 1)[1]), crit, repo.raiz, con_ruido)
        assert parada.value.ident == nombre
        assert causa in parada.value.texto
        codigo, lineas = t1.medir(comando, repo, repo.declarar(c.doc), libros)
        assert codigo == 2 and len(lineas) == 1 and LINEA not in lineas[0]
        return
    filas = comando.leer_libro(m, Path(libros[0].split("=", 1)[1]), crit, repo.raiz, con_ruido)
    leidos = [[_exacto(x) for x in (f.entrada, f.stop, f.salida)] for f in filas]
    assert leidos == [[_exacto(x) for x in suyos] for suyos in da["leidos"]]
    assert len(comando.juntar_apuestas(filas)) == da["apuestas"]
    assert con_ruido == {MES: da["celdas_con_ruido"]}


@pytest.mark.parametrize("ident", [i for i, c in LOS_CASOS.items() if not c["da"]["error"]])
def test_el_oraculo_lee_lo_mismo(ident: str) -> None:
    """La segunda implementacion de la regla, escrita sin mirar la del comando. Solo con los libros
    que se leen: de los que paran, la tabla no da los precios."""
    caso = LOS_CASOS[ident]
    da = caso["da"]
    leidos, celdas = [], 0
    for fila in caso["filas"]:
        precios, suyas = leer_precios(
            fila["entrada"], fila["stop"], fila["salida"], caso["unidad_minima"]
        )
        celdas += suyas
        if precios[2]:  # con salida: llenada
            leidos.append([_exacto(x) for x in precios])
    assert leidos == [[_exacto(x) for x in suyos] for suyos in da["leidos"]]
    assert celdas == da["celdas_con_ruido"]


@pytest.mark.parametrize("unidad", ["0.01", "0.25", "0.1", "0.05", "1", "10000", "0.0000001"])
@pytest.mark.parametrize("n", [0, 1, -1, 7, 1899999, 123456789012345678901234567890])
def test_el_limite_es_justo_una_millonesima(comando: ModuleType, unidad: str, n: int) -> None:
    """En el limite se quita, y un pelo mas alla ya no: por los dos lados y con cualquier tamano."""
    u = Fraction(unidad)
    with localcontext() as contexto:
        contexto.prec = 200  # que no redondeen las cuentas del test
        exacto = Decimal(n) * Decimal(unidad)
        borde = Decimal(unidad) * Decimal("0.000001")
        pelo = borde * Decimal("1e-30")
        for signo in (1, -1):
            dentro, fuera = exacto + signo * borde, exacto + signo * (borde + pelo)
            assert comando.precio_sin_ruido(dentro, u) == exacto
            assert comando.precio_sin_ruido(fuera, u) is fuera
        assert comando.precio_sin_ruido(exacto, u) is exacto


# --------------------------------------------------------------- la linea del recuento


def _con_ruido(c: t1.Caso, cuantas: Mapping[str, int]) -> dict[str, list[list[str]]]:
    """Las filas de un caso, con ruido en la entrada de las primeras de cada mes."""
    crudas = {}
    for mes, ops in c.filas.items():
        filas = [t1.fila_de(o) for o in ops]
        for fila in filas[: cuantas.get(mes, 0)]:
            fila[2] = f"{Decimal(fila[2])}.000000000004"
        crudas[mes] = filas
    return crudas


def _solo(lineas: list[str]) -> list[str]:
    return [x for x in lineas if x.startswith(LINEA)]


def _sin_su_sha(lineas: list[str]) -> list[str]:
    """Sin el sha de la declaracion, que lleva dentro el del libro."""
    return [x for x in lineas if not x.startswith("sha256 de la declaración")]


def test_la_linea_dice_el_mes_y_cuantas_celdas(comando: ModuleType, repo: t1.Repo) -> None:
    limpio = t1.lanzar(comando, repo, t1.base())
    c = t1.base()
    codigo, lineas = t1.lanzar(comando, repo, c, crudas=_con_ruido(c, {MES: 3, "2024-08": 1}))
    assert codigo == limpio[0] == 0
    assert _solo(limpio[1]) == []
    (suya,) = _solo(lineas)
    assert suya == f"{LINEA} de sus decimales: 2024-07, 3; 2024-08, 1"
    # va al final de «## La medida», y sin ella y sin los sha de la declaracion todo es igual
    assert lineas[lineas.index(suya) + 1] == "## Costes reales"
    assert [x for x in _sin_su_sha(lineas) if x != suya] == _sin_su_sha(limpio[1])
    # y el oraculo, con las mismas operaciones y las cuentas de ruido, da lo mismo entero
    suyo = oraculo(repo.raiz, c.doc, c.filas, "lectura", {MES: 3, "2024-08": 1})
    assert (codigo, lineas[: -t1.LINEAS_DE_SELLO]) == (suyo[0], list(suyo[1]))


def test_donde_no_sale(comando: ModuleType, repo: t1.Repo) -> None:
    """Ni en el freno, ni antes de leer, ni con la muestra insuficiente, ni en un error."""
    julio, abril = t1.JULIO, t1.ABRIL
    freno = t1.caso({MES: t1.repartir(julio, 69), "2024-04": t1.repartir(abril, 66)})
    antes = t1.caso({MES: t1.repartir(julio, 3)})
    poca = t1.cerrado({MES: t1.repartir(julio, 3), "2024-04": t1.repartir(abril, 3)})
    for c, modo in ((freno, "freno"), (antes, "lectura"), (poca, "lectura")):
        codigo, lineas = t1.lanzar(comando, repo, c, modo, crudas=_con_ruido(c, {MES: 2}))
        assert codigo == 0
        assert _solo(lineas) == []
        otro, limpias = t1.lanzar(comando, repo, c, modo)
        assert (codigo, _sin_su_sha(lineas)) == (otro, _sin_su_sha(limpias))
    mala = t1.base()
    crudas = _con_ruido(mala, {MES: 2})
    crudas[MES][5][2] = "19999.995"  # tres decimales de verdad: la D no es entera
    codigo, lineas = t1.lanzar(comando, repo, mala, crudas=crudas)
    t1.comprobar_error((codigo, lineas), "libro/unidad")
    assert LINEA not in lineas[0]
