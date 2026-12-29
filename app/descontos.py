"""Funções simples de desconto (projeto de teste da JNA)."""


def aplicar_desconto(valor: float, percentual: float) -> float:
    """Aplica um desconto percentual ao valor.

    Levanta ValueError para valor negativo ou percentual fora de 0 a 100.
    """
    if valor < 0:
        raise ValueError("O valor não pode ser negativo.")
    if percentual < 0 or percentual > 100:
        raise ValueError("O percentual deve estar entre 0 e 100.")
    return valor * (1 - percentual / 100)
