import pytest

from app.frete import calcular_frete


def test_calcular_frete_normal():
    assert calcular_frete(10.0, 2.5) == 25.0


def test_calcular_frete_arredondamento():
    assert calcular_frete(1.333, 3.0) == 4.0
    assert calcular_frete(2.5, 1.111) == 2.78


@pytest.mark.parametrize(
    "peso, valor",
    [(0, 2.0), (-1, 2.0), (2.0, 0), (2.0, -1.5)],
)
def test_calcular_frete_invalido(peso, valor):
    with pytest.raises(ValueError):
        calcular_frete(peso, valor)
