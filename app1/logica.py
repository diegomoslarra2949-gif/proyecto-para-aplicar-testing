def calcular_subtotal(precio, cantidad):
    """Valor de una línea del carrito: precio por cantidad."""
    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor que cero.")
    return precio * cantidad

def es_correo_valido(texto):
    """Revisión básica: una arroba, algo antes, y un punto después de la arroba."""
    if texto.count("@") != 1:
        return False
    usuario, dominio = texto.split("@")
    return bool(usuario) and "." in dominio and not dominio.startswith(".") and not dominio.endswith(".")


def es_celular_colombiano(texto):
    """10 dígitos, todos números, y empieza por 3 (por ejemplo 3001234567)."""
    return len(texto) == 10 and texto.isdigit() and texto.startswith("3")

def hay_stock(stock, cantidad):
    """True si el inventario alcanza para la cantidad pedida."""
    if stock < 0:
        raise ValueError("El stock no puede ser negativo.")
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor que cero.")
    return cantidad <= stock