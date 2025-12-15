from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Se incluyen las URLs de autenticación de Django (Login/Logout automáticos)
    path('accounts/', include('django.contrib.auth.urls')),
    # Se incluyen las URLs de nuestra app
    path('', include('tareas.urls')),
]