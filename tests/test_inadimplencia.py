import pytest

from app.inadimplencia import taxa_inadimplencia


def test_caso_normal():
    assert taxa_inadimplencia(25, 200) == 12.5


def test_zero_inadimplentes():
    assert taxa_inadimplencia(0, 100) == 0.0


def test_todos_inadimplentes():
    assert taxa_inadimplencia(100, 100) == 100.0


@pytest.mark.parametrize(
    "inadimplentes, total",
    [(1, 0), (1, -5), (-1, 10), (11, 10)],
)
def test_entradas_invalidas(inadimplentes, total):
    with pytest.raises(ValueError):
        taxa_inadimplencia(inadimplentes, total)
