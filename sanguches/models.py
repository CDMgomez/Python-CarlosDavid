from django.db import models


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.nombre


class Ingrediente(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)  # carne, pan, salsa, etc.
    stock = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"


class Pedido(models.Model):
    nombre_cliente = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    producto = models.CharField(max_length=100)
    comentario = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nombre_cliente} - {self.producto}"

