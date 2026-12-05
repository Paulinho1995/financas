from django.urls import path
from .views import listar_ou_criar_usuarios, detalhe_usuario

urlpatterns = [
    path('usuarios/', listar_ou_criar_usuarios),
    path('usuarios/<int:id>/', detalhe_usuario),
]
