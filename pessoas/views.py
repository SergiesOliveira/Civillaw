from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def pessoas(request):
    return render(request, 'pessoas.html')