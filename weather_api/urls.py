"""
URL configuration for weather_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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

"""
Configuración de URLs principal para el proyecto weather_api.
"""

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth import logout
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# 1. Función para cerrar sesión y regresar a Swagger sin error 404
def logout_view(request):
    logout(request)
    return redirect('schema-swagger-ui')

# 2. Configuración de Swagger
schema_view = get_schema_view(
   openapi.Info(
      title="API de Temperaturas ",
      default_version='v1',
      description="Inicia sesión para poder crear, editar y eliminar datos.",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Redirección inicial
    path('', lambda req: redirect('swagger/', permanent=False)),
    
    path('admin/', admin.site.urls),
    path('api/', include('temperatures.urls')),
    path('api-auth/', include('rest_framework.urls')),
    
    # ESTAS LÍNEAS ARREGLAN TUS ERRORES 404:
    # Redirige el Login de Swagger al login de la API
    path('accounts/login/', lambda req: redirect('/api-auth/login/?next=/swagger/')),
    # Maneja el Logout de Swagger
    path('accounts/logout/', logout_view, name='logout'),
    
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]