from app.formatacao import formatar_brl


def test_zero():
    assert formatar_brl(0) == "R$ 0,00"


def test_centavos():
    assert formatar_brl(0.5) == "R$ 0,50"
    assert formatar_brl(12.34) == "R$ 12,34"


def test_milhar():
    assert formatar_brl(1234.56) == "R$ 1.234,56"
    assert formatar_brl(1234567.8) == "R$ 1.234.567,80"


def test_negativo():
    assert formatar_brl(-1234.5) == "-R$ 1.234,50"
