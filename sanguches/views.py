from django.shortcuts import render, redirect
from .models import Producto, Pedido


def inicio(request):
    productos = Producto.objects.all()
    return render(request, "sanguches/inicio.html", {
        "productos": productos
    })


def crear_pedido(request):
    productos = Producto.objects.all()

    if request.method == "POST":
        nombre_cliente = request.POST.get("nombre_cliente")
        contacto = request.POST.get("contacto")
        producto_id = request.POST.get("producto")
        comentario = request.POST.get("comentario")

        producto = Producto.objects.get(id=producto_id)

        Pedido.objects.create(
            nombre_cliente=nombre_cliente,
            contacto=contacto,
            producto=producto,
            comentario=comentario
        )

        return redirect("inicio")

    return render(request, "sanguches/crear_pedido.html", {
        "productos": productos
    })


def crear_ingrediente(request):
    return render(request, "sanguches/crear_ingrediente.html")


def buscar_producto(request):
    resultados = []
    if request.GET.get("q"):
        q = request.GET.get("q")
        resultados = Producto.objects.filter(nombre__icontains=q)

    return render(request, "sanguches/buscar_producto.html", {
        "resultados": resultados
    })
