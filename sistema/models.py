from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    especificacoes = models.TextField(blank=True)
    quantidade_atual = models.IntegerField(default=0)
    estoque_minimo = models.IntegerField(default=0)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nome} ({self.modelo})"
    
class PerfilUsuario(models.Model):
    # Relacionamento 1 para 1 com o User padrão
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Seus campos extras
    cargo = models.CharField(max_length=50) 
    
    # O email e nome estão no modelo User, não precisa duplicar aqui.

    def __str__(self):
        return f"Perfil de {self.user.username}"
    
class Movimentacao(models.Model):
    TIPO_MOVIMENTACAO = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]
    
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo_movimentacao = models.CharField(max_length=20, choices=TIPO_MOVIMENTACAO)
    quantidade = models.IntegerField()
    data_movimentacao = models.DateTimeField(auto_now_add=True)
    observacao = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.tipo_movimentacao} - {self.produto.nome}"
    
class Alerta(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    data_alerta = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='pendente')
    mensagem = models.TextField()

    def __str__(self):
        return f"Alerta: {self.produto.nome} ({self.status})"
