from django.db import models

class comentario (models.Model):
    nombre= models.CharField(max_length= 100, verbose_name="Nombre")
    coment = models.TextField(max_length= 250, verbose_name="dejanos tu comentario")
    


# Create your models here.
