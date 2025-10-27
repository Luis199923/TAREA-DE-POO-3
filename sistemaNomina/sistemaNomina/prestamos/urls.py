from django.urls import path
from . import views

app_name = 'prestamos'

urlpatterns = [
    path('', views.home, name='prestamos_home'),
    path('tipos/', views.tipo_prestamo_list, name='tipo_prestamo_list'),
    path('tipos/nuevo/', views.tipo_prestamo_create, name='tipo_prestamo_create'),
    path('tipos/<int:pk>/editar/', views.tipo_prestamo_update, name='tipo_prestamo_update'),
    path('tipos/<int:pk>/eliminar/', views.tipo_prestamo_delete, name='tipo_prestamo_delete'),

    path('lista/', views.prestamo_list, name='prestamo_list'),
    path('nuevo/', views.prestamo_create, name='prestamo_create'),
    path('<int:pk>/editar/', views.prestamo_update, name='prestamo_update'),
    path('<int:pk>/eliminar/', views.prestamo_delete, name='prestamo_delete'),
]
