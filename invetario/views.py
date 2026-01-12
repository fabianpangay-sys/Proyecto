# C:\Users\HP\Grupo5\invetario\views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import EquipoInventario
from .forms import EquipoInventarioForm # 
from django.views.generic import TemplateView
from django.contrib.auth.decorators import login_required


class IndexView(TemplateView):
    template_name = 'accesibilidad/index.html'




def lista_equipos(request):
    """
    Obtiene todos los equipos del inventario y los muestra en una lista.
    """
    equipos = EquipoInventario.objects.all().order_by('numero_inventario')
    
    contexto = {
        'equipos': equipos,
        'titulo': 'Inventario General de Equipos'
    }
    
    return render(request, 'invetario/lista_equipos.html', contexto)




def agregar_equipo(request):
    """
    Permite agregar un nuevo equipo al inventario.
    """
    
    if request.method == 'POST':
        form = EquipoInventarioForm(request.POST)
        if form.is_valid():
            equipo = form.save(commit=False) 
            
            
            equipo.usuario_registro = request.user 
            equipo.save() 
            
            
            return redirect('invetario:lista_equipos') 
    
    else:
        form = EquipoInventarioForm()
        
    contexto = {
        'form': form,
        'titulo': 'Agregar Nuevo Equipo'
    }
    
    return render(request, 'invetario/agregar_equipo.html', contexto)


