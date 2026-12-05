from django.test import TestCase
from rest_framework.test import APIClient

from categorias.models import Categorias
from usuarios.models import Usuario
from .models import Transacao


class TransacaoAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.usuario = Usuario.objects.create(
            nome='Ana',
            email='ana@example.com',
            senha='senha-segura',
        )
        self.categoria = Categorias.objects.create(nome='Salario', tipo='RECEITA')

    def test_lista_transacoes_pendentes_e_pagas(self):
        pendente = Transacao.objects.create(
            descricao='Conta',
            valor='100.00',
            data='2026-12-05',
            tipo='DESPESA',
            status='PENDENTE',
            usuario=self.usuario,
            categoria=self.categoria,
        )
        paga = Transacao.objects.create(
            descricao='Salario',
            valor='3000.00',
            data='2026-12-05',
            tipo='RECEITA',
            status='PAGO',
            usuario=self.usuario,
            categoria=self.categoria,
        )

        pendentes = self.client.get('/api/transacoes/pendentes/')
        pagas = self.client.get('/api/transacoes/pagas/')

        self.assertEqual(pendentes.status_code, 200)
        self.assertEqual([item['id'] for item in pendentes.data], [pendente.id])
        self.assertEqual(pagas.status_code, 200)
        self.assertEqual([item['id'] for item in pagas.data], [paga.id])

    def test_rejeita_valor_zero(self):
        response = self.client.post(
            '/api/transacoes/',
            {
                'descricao': 'Conta',
                'valor': '0.00',
                'data': '2026-12-05',
                'tipo': 'DESPESA',
                'status': 'PENDENTE',
                'usuario': self.usuario.id,
                'categoria': self.categoria.id,
            },
            format='json',
        )

        self.assertEqual(response.status_code, 400)

    def test_rejeita_tipo_incompatível_com_categoria(self):
        response = self.client.post(
            '/api/transacoes/',
            {
                'descricao': 'Despesa incompatível',
                'valor': '50.00',
                'data': '2026-12-05',
                'tipo': 'DESPESA',
                'status': 'PENDENTE',
                'usuario': self.usuario.id,
                'categoria': self.categoria.id,
            },
            format='json',
        )

        self.assertEqual(response.status_code, 400)

    def test_rejeita_categoria_duplicada(self):
        primeiro = self.client.post(
            '/api/categorias/',
            {'nome': 'Duplicada', 'tipo': 'DESPESA'},
            format='json',
        )
        segundo = self.client.post(
            '/api/categorias/',
            {'nome': 'Duplicada', 'tipo': 'DESPESA'},
            format='json',
        )

        self.assertEqual(primeiro.status_code, 201)
        self.assertEqual(segundo.status_code, 400)
