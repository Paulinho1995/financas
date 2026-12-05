from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Usuario

class UsuariosSerializer(serializers.ModelSerializer):
    senha = serializers.CharField(write_only=True, min_length=8, required=False)

    class Meta:
        model = Usuario
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro']
        read_only_fields = ['id', 'data_cadastro']

    def validate_email(self, value):
        return value.strip().lower()

    def create(self, validated_data):
        validated_data['senha'] = make_password(validated_data['senha'])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        senha = validated_data.get('senha')
        if senha:
            validated_data['senha'] = make_password(senha)
        return super().update(instance, validated_data)