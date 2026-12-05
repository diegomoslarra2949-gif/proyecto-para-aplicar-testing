import pytest


def test_carrito_nuevo_esta_vacio(carrito_vacio):
    assert carrito_vacio.total() == 0
    assert carrito_vacio.unidades() == 0


def test_agregar_suma_unidades(carrito_vacio):
    carrito_vacio.agregar("Pelota", 15000, 3)
    assert carrito_vacio.unidades() == 3
    assert carrito_vacio.total() == 45000


def test_agregar_el_mismo_producto_acumula(carrito_con_dos_productos):
    carrito_con_dos_productos.agregar("Pelota", 15000, 2)
    assert carrito_con_dos_productos.unidades() == 5


def test_total_con_dos_productos(carrito_con_dos_productos):
    assert carrito_con_dos_productos.total() == 215000


def test_quitar_producto(carrito_con_dos_productos):
    carrito_con_dos_productos.quitar("Concentrado")
    assert carrito_con_dos_productos.total() == 15000


def test_quitar_producto_inexistente_no_falla(carrito_vacio):
    carrito_vacio.quitar("Nada")        # no debe lanzar error
    assert carrito_vacio.unidades() == 0


@pytest.mark.parametrize("cantidad", [0, -1, -10])
def test_cantidad_invalida(carrito_vacio, cantidad):
    with pytest.raises(ValueError):
        carrito_vacio.agregar("Pelota", 15000, cantidad)