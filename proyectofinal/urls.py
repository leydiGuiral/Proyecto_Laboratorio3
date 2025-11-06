"""
URL configuration for proyectofinal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from bitacora_frijol import views  # Importa las vistas directamente
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/login/')),  # Redirige la raíz al login
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home_view, name='home'),
    path('bitacora/crear/<int:planta_id>/', views.crear_bitacora, name='crear_bitacora'),
    path('registrar_planta/', views.registrar_planta, name='registrar_planta'),
    path('plantas/', views.plantas_view, name='plantas'),
    path('bitacora/<int:planta_id>/', views.bitacora_por_planta, name='bitacora_por_planta'),# Ruta para ver las bitácoras
    path('planta/<int:planta_id>/grafica/', views.ver_grafica, name='ver_grafica'),
    path('planta/<int:planta_id>/agregar_seguimiento/', views.agregar_seguimiento, name='agregar_seguimiento'),
    path('planta/<int:planta_id>/bitacora/', views.bitacora_por_planta, name='bitacora_por_planta'),
   path('bitacora/<int:bitacora_id>/', views.detalle_bitacora, name='detalle_bitacora'),
    path('planta/<int:bitacora_id>/agregar_seguimiento/', views.agregar_seguimiento, name='agregar_seguimiento'),
    path('bitacora/<int:bitacora_id>/agregar_seguimiento/', views.agregar_seguimiento, name='agregar_seguimiento'),

    path('planta/<int:planta_id>/agregar_seguimiento/', views.agregar_seguimiento, name='agregar_seguimiento')

]

# Servidor de archivos estáticos
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
