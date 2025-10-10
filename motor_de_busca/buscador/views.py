from django.shortcuts import render
from django.db.models import Q
from .models import Produto

def index(request):
    return render(request, 'buscador/index.html')


def buscar_produtos(request):
    termo = request.GET.get('q', '')
    resultados = Produto.objects.filter(
        Q(nome__icontains=termo) |
        Q(descricao__icontains=termo),
        acessivel_para_idosos=True
    )
    return render(request, 'buscador/resultados.html', {'resultados': resultados})