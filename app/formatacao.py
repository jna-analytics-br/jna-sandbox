"""Funções de formatação de valores."""


def formatar_brl(valor: float) -> str:
    """Formata um número como reais, por exemplo `R$ 1.234,56`."""
    texto = f"{abs(valor):,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    sinal = "-" if valor < 0 and texto != "0,00" else ""
    return f"{sinal}R$ {texto}"
