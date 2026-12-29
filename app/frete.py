"""Cálculo de frete (projeto de teste da JNA)."""


def calcular_frete(peso_kg: float, valor_por_kg: float) -> float:
    """Frete = peso * valor por kg, arredondado a 2 casas.

    Levanta ValueError se o peso ou o valor por kg for menor ou igual a zero.
    """
    if peso_kg <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    if valor_por_kg <= 0:
        raise ValueError("O valor por kg deve ser maior que zero.")
    return round(peso_kg * valor_por_kg, 2)
