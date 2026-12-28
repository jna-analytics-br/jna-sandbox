import pytest

from app.vendas import (
    amplitude_vendas,
    maior_venda,
    mediana_vendas,
    menor_venda,
    ticket_medio,
    total_vendas,
)


def test_total_vendas():
    assert total_vendas([10.0, 20.0, 30.0]) == 60.0


def test_total_vendas_ignora_negativos():
    assert total_vendas([10.0, -5.0, 30.0]) == 40.0
    assert total_vendas([-1.0, -2.0]) == 0.0


def test_ticket_medio():
    assert ticket_medio([10.0, 20.0, 30.0]) == 20.0


def test_ticket_medio_lista_vazia():
    assert ticket_medio([]) == 0.0


def test_maior_venda():
    assert maior_venda([10.0, 50.0, 30.0]) == 50.0


def test_maior_venda_lista_vazia():
    assert maior_venda([]) == 0


def test_menor_venda():
    assert menor_venda([30.0, 10.0, 20.0]) == 10.0


def test_menor_venda_lista_vazia():
    assert menor_venda([]) == 0.0


def test_amplitude_vendas():
    assert amplitude_vendas([10, 20, 50]) == 40


def test_amplitude_vendas_um_elemento():
    assert amplitude_vendas([25]) == 0


def test_amplitude_vendas_lista_vazia():
    assert amplitude_vendas([]) == 0


def test_mediana_vendas_impar():
    assert mediana_vendas([30.0, 10.0, 20.0]) == 20.0


def test_mediana_vendas_par():
    assert mediana_vendas([40.0, 10.0, 30.0, 20.0]) == 25.0


def test_mediana_vendas_lista_vazia():
    with pytest.raises(ValueError, match="vazia"):
        mediana_vendas([])
