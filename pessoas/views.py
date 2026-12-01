from django.shortcuts import render
from django.http import HttpResponse
from .models import Cliente

# Create your views here.
def pessoas(request):
    return render(request, 'pessoas.html')


def lista_clientes(request):
    clientes = Cliente.objects.all().order_by('-id') # Mais recentes primeiro
    return render(request, 'lista_clientes.html', {'clientes': clientes})