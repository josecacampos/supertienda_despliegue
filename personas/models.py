from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group


# incia la tarea
class Cliente (models.Model):
    ...
    dpi = models.CharField( max_length= 13, unique = True,verbose_name = "DPI")
    nombres= models.CharField(max_length= 100, verbose_name ="Nombres")
    apellidos = models.CharField(max_length= 100, verbose_name="Apellidos")
    telefono = models.IntegerField( verbose_name= "Teléfono")
    email = models.EmailField(verbose_name= "Correo Electronico")
    direccion = models.CharField(max_length= 100,verbose_name= 'Dirección')
    accion = models.BooleanField(verbose_name= "Estatus")

    class Meta:
            verbose_name = "Cliente"
            verbose_name_plural = "Clientes"



    def __str__(self):
        return f"{self.nombres}"


#esta clase tiene datos del vendedor
class Vendedor (models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    dpi = models.CharField( max_length= 13, unique = True,verbose_name = "DPI")
    nombres= models.CharField(max_length= 100, verbose_name ="Nombres")
    apellidos = models.CharField(max_length= 100, verbose_name="Apellidos")
    telefono = models.IntegerField(verbose_name= "Teléfono")
    email = models.EmailField(verbose_name= "Correo Electronico")
    direccion = models.CharField(max_length= 100,verbose_name= 'Dirección')
    accion = models.BooleanField(verbose_name= "Estatus")
    class Meta:
        verbose_name = "Vendedor"
        verbose_name_plural = "Vendedores"
    
    
    def __str__(self):
        return f"{self.nombres}"
# El decorador receiver permitira enviar los datos del vendedor al sitio Adminitrativo de django en el lugar de usuarios, asignadolos al grupo de vendedores
@receiver(post_save, sender= Vendedor)
    #esta funcion permitira crea los usuarios 
def crear_usuario_vendedor(sender, instance, created, **kwargs):
    if created and not instance.usuario:
        # Crea un nombre de usuario basado en su nombre 
        username = f"{instance.nombres.lower().replace(' ', '_')}_{instance.id}"
        
        # Permitira crear los usuarios vendedores
        nuevo_usuario = User.objects.create_user(
                username=username,
                password="secreto123", # Contraseña default
                is_staff=True  
            
        )
        
        # Permite asignar el vendedor creado al usuario del Administrativo de django
        grupo_vendedores, _ = Group.objects.get_or_create(name='vendedores')
        nuevo_usuario.groups.add(grupo_vendedores)
        
        # Guarda la relación en el vendedor
        instance.usuario = nuevo_usuario
        instance.save()


   