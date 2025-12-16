from django.contrib import admin
from .models import Producto, Ingrediente, Pedido

admin.site.register(Producto)
admin.site.register(Ingrediente)
admin.site.register(Pedido)
