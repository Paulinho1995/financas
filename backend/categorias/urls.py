from django.urls import path
from .views import listar_ou_criar_categorias, detalhe_categoria

urlpatterns = [
    path('categorias/', listar_ou_criar_categorias),
    path('categorias/<int:id>/', detalhe_categoria),
]
