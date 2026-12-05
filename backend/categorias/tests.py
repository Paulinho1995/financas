from django.test import TestCase
from rest_framework.test import APIClient

from .models import Categorias


class CategoriaAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_crud_detalhe_categoria(self):
        categoria = Categorias.objects.create(nome='Alimentacao', tipo='DESPESA')

        response = self.client.get(f'/api/categorias/{categoria.id}/')
        self.assertEqual(response.status_code, 200)

        response = self.client.patch(
            f'/api/categorias/{categoria.id}/',
            {'nome': 'Mercado'},
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        categoria.refresh_from_db()
        self.assertEqual(categoria.nome, 'Mercado')

        response = self.client.delete(f'/api/categorias/{categoria.id}/')
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Categorias.objects.filter(id=categoria.id).exists())
