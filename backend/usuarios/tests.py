from django.contrib.auth.hashers import check_password
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Usuario


class UsuarioAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_cria_usuario_com_senha_criptografada(self):
        response = self.client.post(
            '/api/usuarios/',
            {'nome': 'Ana', 'email': 'ana@example.com', 'senha': 'senha-segura'},
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        usuario = Usuario.objects.get(email='ana@example.com')
        self.assertTrue(check_password('senha-segura', usuario.senha))
        self.assertNotIn('senha', response.data)

    def test_obtem_detalhe_usuario(self):
        usuario = Usuario.objects.create(
            nome='Ana',
            email='ana@example.com',
            senha='senha-segura',
        )

        response = self.client.get(f'/api/usuarios/{usuario.id}/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['email'], 'ana@example.com')

    def test_normaliza_email(self):
        response = self.client.post(
            '/api/usuarios/',
            {'nome': 'Ana', 'email': '  ANA@EXAMPLE.COM  ', 'senha': 'senha-segura'},
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['email'], 'ana@example.com')
