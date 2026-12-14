from django.shortcuts import render
from django.http import HttpResponse
# from .models import Cliente

# Create your views here.
def pessoas(request):
    if request.method == "GET":
        return render(request, 'pessoas.html')
    elif request.method == "POST":
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        cpf = request.POST.get('cpf')
        
        # pessoas.save()
    else:
        print("Reprovado")
    
    return HttpResponse('Teste')
            


# def lista_cliente():
    # cliente = Cliente.objects.all().order_by('-id') # Mais recentes primeiro
    # return render(request, 'lista_cliente.html', {'cliente': cliente})
 #   pass

    # return HttpResponse('Teste')