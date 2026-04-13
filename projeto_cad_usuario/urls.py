
from django.urls import path
from app_cad_usuarios import views

urlpatterns = [
  #rota, view responsavel, noome de referencia
  path("", views.home,name='home'),

  #usuarios.com/usuarios
  path('usuario/',views.usuario,name='listagem_usuarios')

]
