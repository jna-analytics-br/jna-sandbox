"""Indicadores de crescimento (projeto de teste da JNA)."""


def taxa_crescimento(inicial: float, final: float) -> float:
    """Taxa de crescimento percentual entre dois valores.

    Levanta ValueError se o valor inicial for menor ou igual a zero.
    """
    if inicial <= 0:
        raise ValueError("O valor inicial deve ser maior que zero.")
    return (final - inicial) / inicial * 100
