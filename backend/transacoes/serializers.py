from rest_framework import serializers
from .models import Transacao

class TransacoesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transacao
        fields = ['id', 'descricao', 'valor', 'data', 'tipo','status', 'categoria', 'usuario']

    def validate(self, attrs):
        tipo = attrs.get('tipo', getattr(self.instance, 'tipo', None))
        categoria = attrs.get('categoria', getattr(self.instance, 'categoria', None))

        if categoria is not None and categoria.tipo != tipo:
            raise serializers.ValidationError({
                'tipo': 'O tipo da transação deve ser igual ao tipo da categoria.',
            })

        return attrs