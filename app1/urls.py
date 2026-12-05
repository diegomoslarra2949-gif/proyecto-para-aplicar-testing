from django.urls import path

from . import views

urlpatterns = [
    path('', views.iniciar_sesion, name='login'),
    path('tienda/', views.tienda, name='tienda'),
    path('agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/vaciar/', views.vaciar_carrito, name='vaciar_carrito'),
    path('cerrar-sesion/', views.cerrar_sesion, name='cerrar_sesion'),
]