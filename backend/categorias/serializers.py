from rest_framework import serializers
from .models import Categorias

class CategoriasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorias
        fields = ['id', 'nome', 'tipo']