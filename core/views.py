from django.shortcuts import render

def index(request):
    return render(request, 'core/index.html')

def app(request):
    return render(request, 'core/app.html')

def actividades(request):
    return render(request, 'core/actividades.html')

def rutas(request):
    return render(request, 'core/rutas.html')

def entrenamiento(request):
    return render(request, 'core/entrenamiento.html')