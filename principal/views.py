from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def expedientes(request):
    return render(request, 'expedientes.html')

def pacientes(request):
    return render(request, 'pacientes.html')

def citas(request):
    return render(request, 'citas.html')

