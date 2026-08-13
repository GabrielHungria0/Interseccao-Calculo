from rest_framework import serializers


class IntersecaoSerializer(serializers.Serializer):
    x_esquerda = serializers.FloatField()
    x_direita = serializers.FloatField()
    y_inferior = serializers.FloatField()
    y_superior = serializers.FloatField()
    x1 = serializers.FloatField()
    y1 = serializers.FloatField()
    x2 = serializers.FloatField()
    y2 = serializers.FloatField()

    def validate(self, data):
        if data["x_esquerda"] > data["x_direita"]:
            raise serializers.ValidationError("x_esquerda deve ser menor ou igual a x_direita.")

        if data["y_inferior"] > data["y_superior"]:
            raise serializers.ValidationError("y_inferior deve ser menor ou igual a y_superior.")

        return data
