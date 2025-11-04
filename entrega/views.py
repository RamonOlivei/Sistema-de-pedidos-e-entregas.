from django.shortcuts import render

# Create your views here.

# core/views.py
from django.shortcuts import render
from .models import Pedido

def lista_pedidos(request):
    # Busca todos os pedidos, ordenando pelos mais recentes
    pedidos = Pedido.objects.all().order_by('-data_pedido')
    contexto = {'pedidos': pedidos}
    return render(request, 'entrega/lista_pedidos.html', contexto)