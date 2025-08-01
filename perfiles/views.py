from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Perfil

def lista_perfiles(request):
    perfiles = Perfil.objects.all()
    return render(request, 'perfiles/lista.html', {'perfiles': perfiles})

def calificar_perfil(request, perfil_id):
    perfil = get_object_or_404(Perfil, id=perfil_id)
    if request.method == 'POST':
        calificacion = int(request.POST['calificacion'])
        if 1 <= calificacion <= 5:
            perfil.calificacion = calificacion
            perfil.save()
    return redirect('lista_perfiles')
