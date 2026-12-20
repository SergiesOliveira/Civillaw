from django.shortcuts import render
from django.http import HttpResponse
# from .models import Cliente

# Create your views here.

def index(request):
    """ pagina principal"""
    return render(request, 'login_app/index.html')

def clientes(request):
    """ lista dos clientes cadastrados """
    clientes = Cliente.objects.order_by('clie_nome')
    context = {'clientes': clientes}
    return render(request, 'login_app/clientes.html',context)

def login_app(request):
    return HttpResponse("Login no sistema Civillaw")

def login(request):
    """ pagina login"""
    return render(request, 'login_app/login.html')
