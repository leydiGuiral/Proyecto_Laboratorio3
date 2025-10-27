from django.contrib import admin
from .models import Usuario, Planta, Bitacora, Seguimiento

admin.site.register(Usuario)
admin.site.register(Planta)
admin.site.register(Bitacora)
admin.site.register(Seguimiento)
