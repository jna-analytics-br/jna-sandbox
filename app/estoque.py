"""Funções simples de indicadores de estoque (projeto de teste da JNA)."""


def giro_estoque(vendas_periodo: float, estoque_medio: float) -> float:
    """Giro de estoque: vendas do período dividido pelo estoque médio.

    Levanta ValueError se o estoque médio for menor ou igual a zero.
    """
    if estoque_medio <= 0:
        raise ValueError("O estoque médio deve ser maior que zero.")
    return vendas_periodo / estoque_medio
