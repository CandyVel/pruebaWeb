from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('app/', views.app, name='app'),    
    path('actividades/', views.actividades, name='actividades'),
    path('rutas/', views.rutas, name='rutas'),
    path('entrenamiento/', views.entrenamiento, name='entrenamiento'),
]