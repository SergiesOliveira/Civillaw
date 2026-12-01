from django.shortcuts import render
from django.http import HttpResponse
from .models import Cliente

# Create your views here.
def pessoas(request):
    if request.method == "GET":
        return render(request, 'pessoas.html')
    elif request.method == "POST":
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        cpf = request.POST.get('cpf')
        
        pessoa = Cliente(
            nome = 'Caua',
            email = 'caua@gmail.com',
            cpf = '116.271.968-03'
        )

        print(pessoa.nome)
        print(pessoa.email)
        print(pessoa.cpf)

        pessoa.save()
        return HttpResponse('Teste')
            


# def lista_clientes(request):
#    clientes = Cliente.objects.all().order_by('-id') # Mais recentes primeiro
#    return render(request, 'lista_clientes.html', {'clientes': clientes})


# return HttpResponse('Teste')