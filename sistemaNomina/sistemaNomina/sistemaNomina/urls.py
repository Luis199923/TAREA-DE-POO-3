from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from nomina import views as nomina_views
from nomina.views import LogoutGetView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Autenticación
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', LogoutGetView.as_view(), name='logout'),
    path('register/', nomina_views.register, name='register'),

    # URLs de nómina
    path('', include('nomina.urls')),

    # URLs de préstamos
    path('prestamos/', include('prestamos.urls', namespace='prestamos')),
    # URLs de sobretiempo
    path('sobretiempo/', include('sobretiempo.urls', namespace='sobretiempo')),

    
]
