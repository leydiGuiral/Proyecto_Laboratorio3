from django.apps import AppConfig

class BitacoraFrijolConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bitacora_frijol'

    def ready(self):
        import bitacora_frijol.signals
