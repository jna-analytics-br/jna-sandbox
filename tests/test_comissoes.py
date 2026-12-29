import pytest

from app.comissoes import calcular_comissao


def test_comissao_normal():
    assert calcular_comissao(1000.0, 5.0) == 50.0


def test_comissao_arredonda_duas_casas():
    assert calcular_comissao(333.33, 7.5) == 25.0


def test_comissao_taxa_zero():
    assert calcular_comissao(1000.0, 0) == 0.0


def test_comissao_vendas_negativas():
    with pytest.raises(ValueError):
        calcular_comissao(-1.0, 5.0)


def test_comissao_taxa_negativa():
    with pytest.raises(ValueError):
        calcular_comissao(100.0, -0.1)


def test_comissao_taxa_acima_de_100():
    with pytest.raises(ValueError):
        calcular_comissao(100.0, 100.1)
