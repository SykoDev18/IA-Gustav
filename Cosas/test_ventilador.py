import pytest
from ventilador_reglas import velocidad_ventilador

@pytest.mark.parametrize("t,h,esperada", [
    ("fría", "bajo", "lenta"),
    ("templada", "alto", "rápida"),
    ("caliente", "medio", "rápida"),
    ("fría", "alto", "media"),
])
def test_velocidad_ventilador(t, h, esperada):
    assert velocidad_ventilador(t, h) == esperada