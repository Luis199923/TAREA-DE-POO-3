from django.urls import path
from . import views

app_name = 'sobretiempo'

urlpatterns = [
    path('', views.sobretiempo_list, name='sobretiempo_list'),
    path('nuevo/', views.sobretiempo_create, name='sobretiempo_create'),
    path('editar/<int:pk>/', views.sobretiempo_update, name='sobretiempo_update'),
    path('eliminar/<int:pk>/', views.sobretiempo_delete, name='sobretiempo_delete'),
]
