from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Modelo Usuario
class Usuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Relación con el modelo User
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    codigo_estudiantil = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nombre

# Modelo Planta
class Planta(models.Model):
    nombre = models.CharField(max_length=100)
    condiciones_iniciales = models.TextField()
    num_hojas = models.IntegerField()
    nombre_cliente = models.CharField(max_length=100)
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
    dia = models.IntegerField()
    altura = models.FloatField()
    metodo_riego = models.CharField(max_length=100)
    observacion = models.TextField()
    descripcion = models.TextField()
    estado = models.CharField(max_length=50)
    cantidad_agua = models.FloatField()
    fecha_riego = models.DateField()
    foto = models.ImageField(upload_to='seguimientos/', null=True, blank=True)
    bitacora = models.ForeignKey(Bitacora, on_delete=models.CASCADE, related_name='seguimientos')


    def __str__(self):
        return f"Seguimiento Día {self.dia} - Bitácora {self.bitacora.nombre_frijol}"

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
