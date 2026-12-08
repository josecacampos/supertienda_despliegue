from django.db import models
# se creara el modelo de productos
class Producto(models.Model):
    codigo = models.CharField(max_length = 10, verbose_name = "Código Producto")
    nombre = models.CharField(max_length= 100, verbose_name= "Nombre Producto")
    marca = models.CharField(max_length= 100, verbose_name= "Marca")
    present = models.CharField(max_length= 100, verbose_name= "Presentación de Poducto")
    costo = models.FloatField(verbose_name= "Costo de Compra")
    precio = models.FloatField(verbose_name= "Precio de Venta")
    accion = models.BooleanField(verbose_name= "Dispinible/Agotado")
    foto = models.ImageField(verbose_name= "Imagen Producto")

    class Meta:
            verbose_name = 'Producto'
            verbose_name_plural = 'Productos'

    def __str__(self):
        return f"{self.nombre}"
    


