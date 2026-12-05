from django.urls import path
from .views import (
    listar_ou_criar_transacoes,
    detalhe_transacao,
    transacoes_pendentes,
    transacoes_pagas,
)

urlpatterns = [
    path('transacoes/', listar_ou_criar_transacoes),
    path('transacoes/<int:id>/', detalhe_transacao),
    path('transacoes/pendentes/', transacoes_pendentes),
    path('transacoes/pagas/', transacoes_pagas),
]