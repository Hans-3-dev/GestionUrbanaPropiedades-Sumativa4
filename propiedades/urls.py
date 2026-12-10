
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    # Catálogo de propiedades
    path('', views.lista_propiedades, name='lista_propiedades'),

    # Autenticación de usuarios
    path(
        'login/',
        LoginView.as_view(
            template_name='propiedades/login.html',
            next_page='lista_propiedades'
        ),
        name='login'
    ),

    path(
        'logout/',
        LogoutView.as_view(next_page='lista_propiedades'),
        name='logout'
    ),

    # Operaciones CRUD
    path('nueva/', views.crear_propiedad, name='crear_propiedad'),

    path('editar/<int:pk>/', views.editar_propiedad, name='editar_propiedad'),

    path('eliminar/<int:pk>/', views.eliminar_propiedad, name='eliminar_propiedad'),

     # API para la aplicación móvil Ionic
    path('api/propiedades/', views.api_lista_propiedades, name='api_lista_propiedades'),  
]
