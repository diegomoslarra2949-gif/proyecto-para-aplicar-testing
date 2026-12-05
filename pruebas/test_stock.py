import pytest

from app1.logica import hay_stock


def test_hay_stock_cuando_alcanza():
    assert hay_stock(5, 3) is True


def test_hay_stock_justo_en_el_limite():
    assert hay_stock(5, 5) is True


def test_no_hay_stock_si_se_pide_mas():
    assert hay_stock(5, 6) is False


def test_stock_negativo_es_rechazado():
    with pytest.raises(ValueError, match="negativo"):
        hay_stock(-1, 1)


def test_cantidad_cero_es_rechazada():
    with pytest.raises(ValueError, match="mayor que cero"):
        hay_stock(5, 0)