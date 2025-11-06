from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Usuario

@receiver(post_save, sender=User)
def crear_usuario_asociado(sender, instance, created, **kwargs):
    if created:
        # solo crear si no existe
        Usuario.objects.get_or_create(user=instance, defaults={'nombre': instance.username, 'correo': instance.email})
