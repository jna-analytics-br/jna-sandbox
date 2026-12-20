from app.vendas import maior_venda, ticket_medio, total_vendas


def test_total_vendas():
    assert total_vendas([10.0, 20.0, 30.0]) == 60.0


def test_ticket_medio():
    assert ticket_medio([10.0, 20.0, 30.0]) == 20.0


def test_ticket_medio_lista_vazia():
    assert ticket_medio([]) == 0.0


def test_maior_venda():
    assert maior_venda([10.0, 50.0, 30.0]) == 50.0


def test_maior_venda_lista_vazia():
    assert maior_venda([]) == 0
