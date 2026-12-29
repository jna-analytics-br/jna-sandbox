"""Indicadores de inadimplência (projeto de teste da JNA)."""


def taxa_inadimplencia(inadimplentes: int, total: int) -> float:
    """Percentual de inadimplentes sobre o total.

    Levanta ValueError se o total for menor ou igual a zero, ou se o número
    de inadimplentes for negativo ou maior que o total.
    """
    if total <= 0:
        raise ValueError("O total deve ser maior que zero.")
    if inadimplentes < 0:
        raise ValueError("O número de inadimplentes não pode ser negativo.")
    if inadimplentes > total:
        raise ValueError("O número de inadimplentes não pode ser maior que o total.")
    return inadimplentes / total * 100
