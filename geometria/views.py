from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import IntersecaoSerializer
from .services import calcular_intersecoes


@api_view(["GET", "POST"])
def calcular_intersecao(request):
    if request.method == "GET":
        return Response(
            {
                "mensagem": "Envie um POST com os limites do retangulo e os pontos do segmento.",
                "exemplo": {
                    "x_esquerda": 0,
                    "x_direita": 10,
                    "y_inferior": 0,
                    "y_superior": 10,
                    "x1": -5,
                    "y1": 5,
                    "x2": 15,
                    "y2": 5,
                },
            }
        )

    serializer = IntersecaoSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    resultado = calcular_intersecoes(**serializer.validated_data)
    return Response(resultado)
