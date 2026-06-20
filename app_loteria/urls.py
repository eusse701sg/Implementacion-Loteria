from django.urls import path
from . import views

app_name = 'app_loteria'

urlpatterns = [
    path('registrar/', views.registrar_numero, name='registrar_numero'),
    path('listar/', views.listar_numeros, name='listar_numeros'),
    path('actualizar/<int:numero_id>/', views.actualizar_numero, name='actualizar_numero'),
    path('eliminar/<int:numero_id>/', views.eliminar_numero, name='eliminar_numero'),
]
