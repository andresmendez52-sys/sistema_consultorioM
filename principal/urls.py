from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('expedientes/', views.expedientes, name='expedientes'),
    path('pacientes/', views.pacientes, name='pacientes'),
    path('citas/', views.citas, name='citas'),
]