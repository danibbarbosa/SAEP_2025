from django.contrib import admin
from .models import PerfilUsuario, Produto, Movimentacao

admin.site.register(PerfilUsuario)
admin.site.register(Produto)
admin.site.register(Movimentacao)
