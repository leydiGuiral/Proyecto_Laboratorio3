from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Modelo Usuario
class Usuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)  # NO unique=True
    correo = models.CharField(max_length=100) 


    def __str__(self):
        return self.nombre

# Modelo Planta
class Planta(models.Model):
    nombre = models.CharField(max_length=100)
    condiciones_iniciales = models.TextField()
    foto_inicial = models.ImageField(upload_to='plantas/', null=True, blank=True)  # Nueva foto inicial

    def __str__(self):
        return self.nombre

# Modelo Bitácora
class Bitacora(models.Model):
    id_bitacora = models.AutoField(primary_key=True)  # 👈 deja este campo como está
    nombre_frijol = models.CharField(max_length=100)
    descripcion_inicial = models.TextField()
    fecha_inicio = models.DateField()
    fecha_final = models.DateField(null=True, blank=True)
    planta = models.ForeignKey('Planta', on_delete=models.CASCADE)
    usuario = models.ForeignKey('Usuario', on_delete=models.CASCADE)

    @property
    def id(self):
        return self.id_bitacora

    def __str__(self):
        return self.nombre_frijol


# Modelo Seguimiento

class Seguimiento(models.Model):
    fecha = models.DateField()
    numero_dia = models.IntegerField()
    altura = models.FloatField()
    metodo_riego = models.CharField(max_length=100)
    descripcion_avance = models.TextField()
    cantidad_agua = models.FloatField()
    foto = models.ImageField(upload_to='seguimientos/', null=True, blank=True)
    bitacora = models.ForeignKey(Bitacora, on_delete=models.CASCADE, related_name='seguimientos')

    def __str__(self):
        return f"Seguimiento Día {self.numero_dia} - {self.bitacora.planta.nombre}"


# Crear automáticamente un objeto Usuario cuando se crea un nuevo User
@receiver(post_save, sender=User)
def crear_usuario_perfil(sender, instance, created, **kwargs):
    if created:
        Usuario.objects.create(user=instance, nombre=instance.username, correo=instance.email)

# Guardar automáticamente el objeto Usuario cuando se guarda el User
@receiver(post_save, sender=User)
def guardar_usuario_perfil(sender, instance, **kwargs):
    if hasattr(instance, 'usuario'):
        instance.usuario.save()
