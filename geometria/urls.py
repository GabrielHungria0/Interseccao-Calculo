from django.urls import path

from .views import calcular_intersecao


urlpatterns = [
    path("", calcular_intersecao, name="calcular-intersecao"),
]
