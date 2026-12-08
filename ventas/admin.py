from django.contrib import admin
from personas.models import Cliente,Vendedor 
from .models import Venta
from detalle_ventas.models import detalle_venta
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.html import format_html
from django.urls import path,reverse
from xhtml2pdf import pisa
import os
from django.conf import settings
import base64

def link_callback(uri, rel):
    if uri.startswith(settings.MEDIA_URL):
        # Convertimos MEDIA_ROOT a str() porque en settings.py usa Path
        path = os.path.join(str(settings.MEDIA_ROOT), uri.replace(settings.MEDIA_URL, ""))
    else:
        path = uri
    return os.path.normpath(path)


##################################################################
#esta función permitira genera el pdf de cada factura
def genera_pdf(template_src, context_dict, filename):
    html = render_to_string(template_src, context_dict)
    response = HttpResponse(content_type='aplication/pdf')
    response['Content-Disposition'] = f'inline; filename="{filename}"'
    pisa.CreatePDF(html, dest=response)
    return response 


#esta clase permitira ver el detalle de venta
class VentaInline(admin.TabularInline):
    model = detalle_venta
    extra = 1
    readonly_fields = ('subtotal',)

    #esta funcion muestra el subtotal
    def subtotal(self,obj):
        return f"Q {obj.subtotal:,.2f}" if obj.id else "Q 0.00"
    subtotal.short_description = "Subtotal"
    

class VentasAdmin(admin.ModelAdmin):
    list_display = ("id","fecha_hora", "vendedor","cliente","ver_total","factura")
    search_fields = ("vendedor","fecha_hora")
    inlines = [VentaInline]
    actions = ['exportar_ventas_selecionadas_pdf']

    #funcion permite mostrar el total
    def ver_total(self, obj):
        return f"Q {obj.total:,.2f}"
    ver_total.short_description = "Total"

    #Funcion permitira generar el detalle de cada compra
    def factura(self, obj):
        url = reverse('admin:venta_factura_pdf',args=[obj.pk])
        return format_html('<a class="button" href="{}" target="_blank">Imprimir Factura PDF</a>',url)
    factura.short_description = "Factura"

    def get_urls(self):
        urls= super().get_urls()
        custom_urls = [
            path('<int:venta_id>/factura-pdf/', self.admin_site.admin_view(self.vista_factura_pdf),name = 'venta_factura_pdf'),
        ]
        return custom_urls + urls


    # Esta funcion permitira ver las facturas
    def vista_factura_pdf(self,request,venta_id):
        venta = Venta.objects.get(pk=venta_id)
        detalles = detalle_venta.objects.filter(venta=venta)
        ruta_logo = os.path.join(str(settings.MEDIA_ROOT), 'admin-interface', 'logo', 'images.jpg')
        logo_base64 = ""
        
        logo_base64 = ""
        if os.path.exists(ruta_logo):
            with open(ruta_logo, "rb") as img_file:
                logo_base64 = base64.b64encode(img_file.read()).decode('utf-8')
        
        contexto = {
            'venta': venta,
            'detalles': detalles,
            'logo_base64': logo_base64,
            }
        return genera_pdf('pdf/factura_indi.html',contexto,f'Factura_{venta.id}.pdf')

    #esta funcion  generara facturas de vetas masivas
    @admin.action(description= "Genera informe de ventas selecionadas")
    def exportar_ventas_selecionadas_pdf(self, requests,queryset):
            Total = sum(v.total for v in queryset)
            contexto = {
                    'ventas': queryset,
                    'Total': Total,
                    }
            return genera_pdf('pdf/reporte.html', contexto,f'reporte.pdf')
    
 
admin.site.register(Venta,VentasAdmin)