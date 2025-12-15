from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        # Define qué campos se quiere que el usuario llene
        fields = ['titulo', 'descripcion', 'completada']