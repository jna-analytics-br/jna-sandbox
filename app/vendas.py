"""Funções simples de indicadores de vendas (projeto de teste da JNA)."""


def total_vendas(valores: list[float]) -> float:
    """Soma os valores de venda, ignorando valores negativos."""
    return sum(v for v in valores if v >= 0)


def ticket_medio(valores: list[float]) -> float:
    """Valor médio por venda. Retorna 0 para lista vazia."""
    if not valores:
        return 0.0
    return total_vendas(valores) / len(valores)


def maior_venda(valores: list[float]) -> float:
    """Maior valor de venda. Retorna 0 para lista vazia."""
    if not valores:
        return 0.0
    return max(valores)


def menor_venda(valores: list[float]) -> float:
    """Menor valor de venda. Retorna 0 para lista vazia."""
    if not valores:
        return 0.0
    return min(valores)


def quantidade_vendas(valores: list[float]) -> int:
    """Quantidade de valores na lista."""
    return len(valores)
