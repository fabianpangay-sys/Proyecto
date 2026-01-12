from django.contrib import admin
from django.urls import path, include
from . import views  # <-- Importa la vista index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('accounts/', include('django.contrib.auth.urls')),  # <-- esto agrega login/logout
    path('inventario/', include('invetario.urls')),
    path('calificaciones/', include('calificaciones.urls')),
    path('accesibilidad/', include('accesibilidad.urls')),
    
]
