from django.contrib import admin
from .models import Cliente
from .models import Vendedor

class ClienteAdmin(admin.ModelAdmin):
    list_display = ("dpi", "nombres","apellidos","direccion","email","telefono","accion")
    search_fields = ("dpi","nombres")

class VendedorAdmin(admin.ModelAdmin):
    list_display = ("dpi", "nombres","apellidos","direccion","email","telefono","accion")
    search_fields = ("dpi","nombres")

admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Vendedor, VendedorAdmin)




# Register your models here.
