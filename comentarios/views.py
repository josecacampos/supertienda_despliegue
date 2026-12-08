from django.shortcuts import render, redirect
from django.contrib import messages
from .models import comentario

def vista_comentarios(request):
    if request.method == "POST":
        nombre_usuario = request.POST.get("nombre")
        texto_comentario = request.POST.get("coment")

        # Validación simple para evitar guardar espacios en blanco
        if nombre_usuario and texto_comentario:
            comentario.objects.create(
                nombre=nombre_usuario,
                coment=texto_comentario
            )
            messages.success(request, "¡Gracias! Tu comentario ha sido enviado.")
            # Redirige usando el 'name' definido en urls.py para evitar reenvíos al recargar
            return redirect("comentarios")

    return render(request, "comentario.html")


# Create your views here.
