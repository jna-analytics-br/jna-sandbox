import pytest

from app.crescimento import taxa_crescimento


def test_taxa_crescimento_positivo():
    assert taxa_crescimento(100.0, 150.0) == 50.0


def test_taxa_crescimento_queda():
    assert taxa_crescimento(200.0, 150.0) == -25.0


def test_taxa_crescimento_sem_variacao():
    assert taxa_crescimento(100.0, 100.0) == 0.0


def test_taxa_crescimento_inicial_zero():
    with pytest.raises(ValueError):
        taxa_crescimento(0.0, 100.0)


def test_taxa_crescimento_inicial_negativo():
    with pytest.raises(ValueError):
        taxa_crescimento(-10.0, 100.0)
