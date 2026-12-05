import pytest

from app1.logica import calcular_subtotal


@pytest.mark.lento
def test_prueba_marcada_como_lenta():
    assert calcular_subtotal(100, 2) == 200


@pytest.mark.skip(reason="La función de IVA aún no está escrita")
def test_iva_pendiente():
    assert False


@pytest.mark.xfail(reason="Pendiente: decidir cómo redondear los decimales")
def test_subtotal_con_decimales():
    assert calcular_subtotal(0.1, 3) == 0.3