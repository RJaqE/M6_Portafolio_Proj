from django.contrib import admin
from .models import Tarea

# Clase opcional para personalizar cómo se ve en el admin
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'usuario', 'completada', 'fecha_creacion')
    list_filter = ('completada', 'usuario')

admin.site.register(Tarea, TareaAdmin)