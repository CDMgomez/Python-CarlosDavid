from django.urls import path
from .views import (
    inicio,
    crear_pedido,
    crear_ingrediente,
    buscar_producto,
)

urlpatterns = [
    path("", inicio, name="inicio"),
    path("pedido/", crear_pedido, name="crear_pedido"),
    path("ingrediente/nuevo/", crear_ingrediente, name="crear_ingrediente"),
    path("producto/buscar/", buscar_producto, name="buscar_producto"),
]
