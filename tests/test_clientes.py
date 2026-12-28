import pytest

from app.clientes import ticket_por_cliente


def test_ticket_por_cliente_normal():
    assert ticket_por_cliente(100.0, 4) == 25.0


def test_ticket_por_cliente_um_cliente():
    assert ticket_por_cliente(80.0, 1) == 80.0


@pytest.mark.parametrize("clientes", [0, -1])
def test_ticket_por_cliente_invalido(clientes):
    with pytest.raises(ValueError):
        ticket_por_cliente(100.0, clientes)
