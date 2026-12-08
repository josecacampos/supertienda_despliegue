from django.contrib import admin
from .models import Producto
from django.utils.html import format_html

class InventarioAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre","marca","present","costo","precio","accion","vista_previa")
    search_fields = ("codigo","nombre")

    ####
    #Eta funcion permite visualizar la imagen y no un enlace
    def vista_previa(self, obj):
        if obj.foto:
            return format_html('<img src = "{}" width = "60" height = "60" style = "object-fit: cover; border-radius: 4px;" />',obj.foto.url)
        return "Sin imagén"
    vista_previa.short_description = 'IMAGEN PRODUCTO'

admin.site.register(Producto, InventarioAdmin)

