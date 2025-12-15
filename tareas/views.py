from django.shortcuts import render, redirect
from .models import Tarea
from .forms import TareaForm
from django.contrib.auth.decorators import login_required

# Vista para listar tareas (Solo usuarios logueados)
@login_required
def lista_tareas(request):
    # Filtra para que el usuario solo vea SUS propias tareas
    tareas = Tarea.objects.filter(usuario=request.user)
    return render(request, 'tareas/lista_tareas.html', {'tareas': tareas})

# Vista para crear tareas (Solo usuarios logueados)
@login_required
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.usuario = request.user  # Asigna la tarea al usuario actual
            tarea.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'tareas/crear_tarea.html', {'form': form})