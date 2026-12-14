from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('civillaw_main.urls')),
    path('pessoas/', include('pessoas.urls')),
    # path('pessoas/', include('lista_cliente.urls'))
]
