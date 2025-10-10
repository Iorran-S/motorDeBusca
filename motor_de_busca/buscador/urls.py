from django.urls import path
from .views import index, buscar_produtos

urlpatterns = [
    path('', index, name='index'),  # Página inicial com a barra de busca
    path('buscar/', buscar_produtos, name='buscar_produtos'),  # Resultados
]
