"""Funções simples de margem (projeto de teste da JNA)."""


def margem_percentual(receita: float, custo: float) -> float:
    """Margem percentual: (receita - custo) / receita * 100.

    Levanta ValueError se a receita for menor ou igual a zero.
    """
    if receita <= 0:
        raise ValueError("A receita deve ser maior que zero.")
    return (receita - custo) / receita * 100
