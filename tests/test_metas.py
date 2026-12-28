import pytest

from app.metas import atingimento_meta


def test_meta_atingida():
    assert atingimento_meta(100.0, 100.0) == 100.0


def test_meta_parcial():
    assert atingimento_meta(50.0, 200.0) == 25.0


def test_meta_superada():
    assert atingimento_meta(150.0, 100.0) == 150.0


def test_meta_zero_levanta_erro():
    with pytest.raises(ValueError):
        atingimento_meta(10.0, 0)


def test_meta_negativa_levanta_erro():
    with pytest.raises(ValueError):
        atingimento_meta(10.0, -5.0)
