import pytest

from app.estoque import giro_estoque


def test_giro_estoque_normal():
    assert giro_estoque(1000.0, 250.0) == 4.0


def test_giro_estoque_zero_de_vendas():
    assert giro_estoque(0.0, 100.0) == 0.0


@pytest.mark.parametrize("estoque_medio", [0.0, -10.0])
def test_giro_estoque_estoque_medio_invalido(estoque_medio):
    with pytest.raises(ValueError):
        giro_estoque(500.0, estoque_medio)
