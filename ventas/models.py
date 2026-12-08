from django.db import models
from personas.models import Cliente, Vendedor



class Venta (models.Model):
    ...
    fecha_hora = models.DateTimeField(verbose_name= "Fecha")
    vendedor = models.ForeignKey(Vendedor, on_delete= models.PROTECT,related_name="ventas" )
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT,related_name = "ventas")

    class Meta:
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'
    #Calculara el total de la venta
    @property
    def total(self):
        return sum(detalle.subtotal for detalle in self.detalles.all())

    def __str__(self):
        return f"Venta # {self.id} - {self.cliente} {self.fecha_hora.strftime('%d/%m/%Y %H:%M' )}"



