"""La suite corre con un perfil de hypothesis sin plazo por ejemplo (trabajo/limpieza-tests-ci, C).

Hypothesis da 200 ms por ejemplo por defecto, y con la laptop cargada un ejemplo lo supera y el test
sale como `Flaky`/`DeadlineExceeded` (F38n: `tests/unit/test_valores.py`, el comentario de su
`@settings(deadline=None)`). `tests/conftest.py` registra y carga un perfil sin plazo para TODA la
suite: afecta a todos los tests de hypothesis, no solo a los que no llevaban `@settings`. El perfil
hereda del que hypothesis tenga activo al importarse: en local, `default`; en GitHub Actions,
`ci`, que hypothesis carga solo y que ya no tiene plazo (medido en hypothesis 6.167.1, su
`_settings.py`). Así, fuera del plazo, no cambia nada: ni los ejemplos ni el azar.
"""

from __future__ import annotations

from hypothesis import settings
from hypothesis._settings import is_in_ci

PERFIL = "botsito"


def test_la_suite_corre_con_el_perfil_sin_plazo() -> None:
    assert settings.get_profile(PERFIL).deadline is None
    assert settings().deadline is None, settings()


def test_el_perfil_no_cambia_nada_mas_que_el_plazo() -> None:
    base = settings.get_profile("ci" if is_in_ci() else "default")
    perfil = settings.get_profile(PERFIL)
    assert perfil.max_examples == base.max_examples
    assert perfil.derandomize == base.derandomize
    assert perfil.database == base.database
    assert perfil.suppress_health_check == base.suppress_health_check
