from django.urls import path

from catalogo_libros import views


urlpatterns = [
    path('', views.listaLibros, name='libros'),
    path('libros/<int:id>', views.detalle_libro, name='detalle_libro'),
    path('crear/', views.crearLibro, name='crearLibro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    ]