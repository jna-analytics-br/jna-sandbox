"""Funções simples de acompanhamento de metas (projeto de teste da JNA)."""


def atingimento_meta(realizado: float, meta: float) -> float:
    """Percentual da meta atingido (realizado / meta * 100).

    Levanta ValueError se a meta for menor ou igual a zero.
    """
    if meta <= 0:
        raise ValueError("A meta deve ser maior que zero.")
    return realizado / meta * 100
