from django.urls import path
from . import views

urlpatterns = [
        path('', views.index, name='index'),
        path('clientes', views.clientes, name='clientes'),
        path('login_app/', views.login_app, name='login_app'),
        path('login/', views.login, name='login'),
        
]
