from django.db import models
from ventas.models import Venta
from inventario.models import Producto

#se creara el detalle de la venta

class detalle_venta(models.Model):
     venta = models.ForeignKey(Venta,on_delete = models.PROTECT, related_name='detalles')
     productos = models.ForeignKey(Producto , on_delete= models.PROTECT,related_name= "detalles_ventas")
     cantidad = models.PositiveIntegerField(default = 1)
     precio = models.DecimalField(max_digits = 10, decimal_places = 2, verbose_name = 'Precio unitario (Q)')
     class Meta:
            verbose_name = 'Detalle de Venta'
            verbose_name_plural = 'Detalle de Ventas'
     @property
     def subtotal (self):
           return self.cantidad * self.precio
     def __str__(self):
           return f" "
# Create your models here.
