from django.db import models

class Categorias(models.Model):
    TIPO_CHOICES = [
        ('RECEITA', 'Receita'),
        ('DESPESA', 'Despesa'),
    ]
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['nome', 'tipo'],
                name='categoria_nome_tipo_unicos',
            ),
        ]

    def __str__(self):
        return f"{self.nome} ({self.tipo})"
    
