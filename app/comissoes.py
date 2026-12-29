"""Cálculo de comissões sobre vendas (projeto de teste da JNA)."""


def calcular_comissao(vendas: float, taxa_percentual: float) -> float:
    """Comissão = vendas * taxa_percentual / 100, arredondada a 2 casas.

    Levanta ValueError se vendas for negativa ou se a taxa estiver fora de 0 a 100.
    """
    if vendas < 0:
        raise ValueError("O valor de vendas não pode ser negativo.")
    if not 0 <= taxa_percentual <= 100:
        raise ValueError("A taxa percentual deve estar entre 0 e 100.")
    return round(vendas * taxa_percentual / 100, 2)
