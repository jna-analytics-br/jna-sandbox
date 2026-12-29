import pytest

from app.descontos import aplicar_desconto


def test_desconto_zero():
    assert aplicar_desconto(100.0, 0) == 100.0


def test_desconto_parcial():
    assert aplicar_desconto(200.0, 25) == 150.0


def test_desconto_total():
    assert aplicar_desconto(80.0, 100) == 0.0


def test_valor_negativo():
    with pytest.raises(ValueError):
        aplicar_desconto(-1.0, 10)


def test_percentual_negativo():
    with pytest.raises(ValueError):
        aplicar_desconto(100.0, -5)


def test_percentual_acima_de_100():
    with pytest.raises(ValueError):
        aplicar_desconto(100.0, 101)
