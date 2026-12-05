import pytest

from app1.carrito import Carrito


@pytest.fixture
def carrito_vacio():
    return Carrito()


@pytest.fixture
def carrito_con_dos_productos():
    carrito = Carrito()
    carrito.agregar("Concentrado", 100000, 2)
    carrito.agregar("Pelota", 15000, 1)
    return carrito