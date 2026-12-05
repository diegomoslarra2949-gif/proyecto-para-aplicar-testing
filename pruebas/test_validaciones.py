import pytest

from app1.logica import calcular_subtotal, es_celular_colombiano, es_correo_valido


@pytest.mark.parametrize(
    "correo, esperado",
    [
        ("laura@correo.com", True),
        ("laura.gomez@sena.edu.co", True),
        ("laura@correo", False),       # sin punto en el dominio
        ("laura@@correo.com", False),  # dos arrobas
        ("@correo.com", False),        # sin nombre de usuario
        ("laura.correo.com", False),   # sin arroba
        ("", False),                   # vacío
    ],
)
def test_es_correo_valido(correo, esperado):
    assert es_correo_valido(correo) == esperado


@pytest.mark.parametrize(
    "telefono, esperado",
    [
        ("3001234567", True),
        ("3201234567", True),
        ("300123456", False),       # 9 dígitos
        ("30012345678", False),     # 11 dígitos
        ("2001234567", False),      # no empieza por 3
        ("30012345ab", False),      # letras
        ("", False),                # vacío
        ("300 123 4567", False),    # con espacios
    ],
    ids=[
        "valido 300", "valido 320", "9 digitos", "11 digitos",
        "empieza por 2", "con letras", "vacio", "con espacios",
    ],
)
def test_es_celular_colombiano(telefono, esperado):
    assert es_celular_colombiano(telefono) == esperado


@pytest.mark.parametrize(
    "precio, cantidad, esperado",
    [
        (1000, 1, 1000),
        (1000, 10, 10000),
        (0, 3, 0),
        (250.5, 2, 501.0),
    ],
    ids=["una unidad", "diez unidades", "precio cero", "precio con decimales"],
)
def test_subtotal_con_tabla(precio, cantidad, esperado):
    assert calcular_subtotal(precio, cantidad) == esperado