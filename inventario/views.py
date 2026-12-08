from django.shortcuts import render
from .models import Producto

def lista_productos(request):
    # Consulta todos los productos ordenados por el último agregado
    productos = Producto.objects.all().order_by("-id")
    
    return render(request, "productos.html", {
        "productos": productos
    })

# Create your views here.
