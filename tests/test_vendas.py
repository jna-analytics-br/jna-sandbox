from app.vendas import (
    maior_venda,
    menor_venda,
    quantidade_vendas,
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


def test_quantidade_vendas():
    assert quantidade_vendas([10.0, 20.0, 30.0]) == 3


def test_quantidade_vendas_lista_vazia():
    assert quantidade_vendas([]) == 0
