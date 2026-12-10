from django.urls import path
from . import views

urlpatterns = [
    path('', views.pessoas, name="pessoas"),
    path('', views.lista_cliente, name="lista_cliente")
]