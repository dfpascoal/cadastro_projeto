from django.urls import path
from . import views

urlpatterns = [
    # CLIENTES
    path('', views.lista_clientes, name='lista_clientes'),
    path('clientes/novo/', views.cria_cliente, name='cria_cliente'),
    path('clientes/<int:id>/editar/', views.edita_cliente, name='edita_cliente'),
    path('clientes/<int:id>/excluir/', views.exclui_cliente, name='exclui_cliente'),

    # PRODUTOS
    path('produtos/', views.lista_produtos, name='lista_produtos'),
    path('produtos/novo/', views.cria_produto, name='cria_produto'),
    path('produtos/<int:id>/editar/', views.edita_produto, name='edita_produto'),
    path('produtos/<int:id>/excluir/', views.exclui_produto, name='exclui_produto'),
]
