"""Indicadores por cliente (projeto de teste da JNA)."""


def ticket_por_cliente(total: float, clientes: int) -> float:
    """Valor médio por cliente. Levanta ValueError se clientes <= 0."""
    if clientes <= 0:
        raise ValueError("O número de clientes deve ser maior que zero.")
    return total / clientes
