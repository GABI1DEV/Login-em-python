from django.shortcuts import render
from .models import Usuario

def home(request):
    return render(request, 'usuarios/home.html')


def usuario(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        idade = request.POST.get('idade')

        Usuario.objects.create(nome=nome, idade=idade)

    usuarios = Usuario.objects.all()

    return render(request, 'usuarios/usuarios.html', {'usuarios': usuarios})