from django.urls import path
from .views import CustomLoginView, CustomLogoutView
from . import views

app_name = 'sistema'

urlpatterns = [
    path('', views.lista_produtos, name='home'),
    
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    
    path('home/', views.lista_produtos, name='lista_produtos'),
    path('produto/<int:produto_id>/', views.detalhe_produto, name='detalhe_produto'),
    path('adicionar/', views.adicionar_produto, name='adicionar_produto'),
    path('editar/<int:produto_id>/', views.editar_produto, name='editar_produto'),
    path('excluir/<int:produto_id>/', views.excluir_produto, name='excluir_produto'),
    path('movimentar/<int:produto_id>/', views.movimentar_produto, name='movimentar_produto'),
]