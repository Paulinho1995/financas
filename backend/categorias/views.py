from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Categorias
from .serializers import CategoriasSerializer

@api_view(['GET', 'POST'])
def listar_ou_criar_categorias(request):
    if request.method == 'GET':
        categorias = Categorias.objects.all()
        serializer = CategoriasSerializer(categorias, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = CategoriasSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detalhe_categoria(request, id):
    try:
        categoria = Categorias.objects.get(id=id)
    except Categorias.DoesNotExist:
        return Response({'erro': 'Categoria não encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CategoriasSerializer(categoria)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = CategoriasSerializer(categoria, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PATCH':
        serializer = CategoriasSerializer(categoria, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        categoria.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)