from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'categoria', 'marca', 'modelo', 'especificacoes', 'quantidade_atual', 'estoque_minimo']
        labels = {
            'nome': 'Nome do Produto',
            'categoria': 'Categoria',
            'marca': 'Marca',
            'modelo': 'Modelo',
            'especificacoes': 'Especificações',
            'quantidade_atual': 'Quantidade em Estoque',
            'estoque_minimo': 'Estoque Mínimo',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)