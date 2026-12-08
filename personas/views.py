from django.shortcuts import render
from django.shortcuts import render, redirect
from comentarios.models import comentario 
from .forms import ComentarioForm

def index(request):
    comentarios = comentario.objects.all().order_by("-id")[:3]
    return render(request, "index.html", {"comentarios": comentarios})

def comentario1(request):
    if request.method == "POST":
        form = ComentarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")  # Al volver a index, la lista se recarga actualizada
    else:
        form = ComentarioForm()
    return render(request, "comentario.html", {"form": form})

#def index (request):
 #   return render(request, "index.html")
