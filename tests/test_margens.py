import pytest

from app.margens import margem_percentual


def test_margem_percentual_lucro():
    assert margem_percentual(200.0, 150.0) == 25.0


def test_margem_percentual_prejuizo():
    assert margem_percentual(100.0, 120.0) == -20.0


def test_margem_percentual_sem_lucro_nem_prejuizo():
    assert margem_percentual(100.0, 100.0) == 0.0


def test_margem_percentual_receita_zero():
    with pytest.raises(ValueError):
        margem_percentual(0.0, 10.0)


def test_margem_percentual_receita_negativa():
    with pytest.raises(ValueError):
        margem_percentual(-50.0, 10.0)
