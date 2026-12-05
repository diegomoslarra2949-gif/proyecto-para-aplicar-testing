from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .logica import calcular_subtotal, hay_stock
from .models import Producto


def iniciar_sesion(request):
    if request.user.is_authenticated:
        return redirect('tienda')
    if request.method == 'POST':
        usuario = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password'),
        )
        if usuario is not None:
            login(request, usuario)
            return redirect('tienda')
        return render(request, 'app1/login.html', {'error': 'Usuario o contraseña incorrectos'})
    return render(request, 'app1/login.html')


@require_POST
def cerrar_sesion(request):
    logout(request)
    return redirect('login')


@login_required
def tienda(request):
    productos = Producto.objects.filter(stock__gt=0)
    return render(request, 'app1/tienda.html', {'productos': productos})


@login_required
@require_POST
def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    try:
        cantidad = max(1, int(request.POST.get('cantidad', 1)))
    except ValueError:
        cantidad = 1
    carrito = request.session.get('carrito', {})
    nueva = carrito.get(str(producto.id), 0) + cantidad
    if hay_stock(producto.stock, nueva):
        carrito[str(producto.id)] = nueva
        request.session['carrito'] = carrito
        messages.success(request, f'{producto.nombre} agregado al carrito.')
    else:
        messages.error(request, f'No hay stock suficiente de {producto.nombre}.')
    return redirect('tienda')


@login_required
def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    lineas = []
    total = 0
    for producto_id, cantidad in carrito.items():
        producto = Producto.objects.filter(id=producto_id).first()
        if producto is None:
            continue
        subtotal = calcular_subtotal(producto.precio, cantidad)
        lineas.append({'producto': producto, 'cantidad': cantidad, 'subtotal': subtotal})
        total += subtotal
    return render(request, 'app1/carrito.html', {'lineas': lineas, 'total': total})


@login_required
@require_POST
def vaciar_carrito(request):
    request.session['carrito'] = {}
    return redirect('ver_carrito')