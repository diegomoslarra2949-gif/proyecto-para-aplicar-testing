import pytest

from app1.logica import calcular_subtotal


def test_subtotal_de_una_unidad():
    # 1. PREPARAR
    precio = 50000
    cantidad = 1

    # 2. ACTUAR
    resultado = calcular_subtotal(precio, cantidad)

    # 3. AFIRMAR
    assert resultado == 50000


def test_subtotal_de_varias_unidades():
    assert calcular_subtotal(15000, 3) == 45000


def test_precio_cero_da_cero():
    assert calcular_subtotal(0, 5) == 0


def test_precio_negativo_es_rechazado():
    with pytest.raises(ValueError, match="negativo"):
        calcular_subtotal(-1, 2)


def test_cantidad_cero_es_rechazada():
    with pytest.raises(ValueError, match="mayor que cero"):
        calcular_subtotal(1000, 0)