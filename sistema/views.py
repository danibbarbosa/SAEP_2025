from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Produto, Movimentacao, Alerta
from .forms import ProdutoForm
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.models import User
from django.db import models

# --- Login e Logout ---
class CustomLoginView(LoginView):
    template_name = 'sistema/login.html'

class CustomLogoutView(LogoutView):
    next_page = 'sistema:login'

# --- LISTAGEM ALFABÉTICA ---
@login_required
def lista_produtos(request):
    query = request.GET.get('q', '')
    
    from django.db.models import Q
    if query:
        
        produtos = Produto.objects.filter(
            models.Q(nome__icontains=query) |
            models.Q(categoria__icontains=query) |
            models.Q(marca__icontains=query) |
            models.Q(modelo__icontains=query)
        ).order_by('nome')
    else:
        produtos = Produto.objects.all().order_by('nome')

    # Gera alerta se algum produto estiver abaixo do estoque mínimo
    for produto in produtos:
        if produto.quantidade_atual < produto.estoque_minimo:
            Alerta.objects.get_or_create(
                produto=produto,
                status='pendente',
                mensagem=f"Estoque do produto '{produto.nome}' está abaixo do mínimo ({produto.quantidade_atual}/{produto.estoque_minimo})."
            )

    return render(request, 'sistema/lista_produtos.html', {'produtos': produtos})

# --- DETALHE DO PRODUTO ---
@login_required
def detalhe_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    movimentacoes = Movimentacao.objects.filter(produto=produto).order_by('-data_movimentacao')
    return render(request, 'sistema/detalhe_produto.html', {'produto': produto, 'movimentacoes': movimentacoes})

# --- CRUD DE PRODUTOS ---
@login_required
def adicionar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sistema:lista_produtos')
    else:
        form = ProdutoForm()
    return render(request, 'sistema/adicionar_produto.html', {'form': form})

@login_required
def editar_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('sistema:detalhe_produto', produto_id=produto.id)
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'sistema/editar_produto.html', {'form': form, 'produto': produto})

@login_required
def excluir_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.method == 'POST':
        produto.delete()
        return redirect('sistema:lista_produtos')
    return render(request, 'sistema/confirmar_exclusao.html', {'produto': produto})

# --- REGISTRAR MOVIMENTAÇÃO (entrada/saída) ---
@login_required
def movimentar_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)

    if request.method == 'POST':
        tipo = request.POST.get('tipo_movimentacao')
        quantidade = int(request.POST.get('quantidade'))
        observacao = request.POST.get('observacao', '')
        
        usuario_logado = get_object_or_404(User, id=request.user.id)

        if tipo == 'entrada':
            produto.quantidade_atual += quantidade
        elif tipo == 'saida':
            if quantidade > produto.quantidade_atual:
                messages.error(request, "Quantidade de saída maior que o estoque disponível.")
                return redirect('sistema:detalhe_produto', produto_id=produto.id)
            produto.quantidade_atual -= quantidade

        produto.save()

        Movimentacao.objects.create(
            produto=produto,
            usuario=usuario_logado,
            tipo_movimentacao=tipo,
            quantidade=quantidade,
            observacao=observacao,
        )

        # Cria alerta automático
        if produto.quantidade_atual < produto.estoque_minimo:
            Alerta.objects.get_or_create(
                produto=produto,
                status='pendente',
                mensagem=f"Estoque de '{produto.nome}' está abaixo do mínimo ({produto.quantidade_atual}/{produto.estoque_minimo})."
            )

        messages.success(request, "Movimentação registrada com sucesso!")
        return redirect('sistema:detalhe_produto', produto_id=produto.id)

    return render(request, 'sistema/movimentar_produto.html', {'produto': produto})
