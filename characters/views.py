import random

from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.request import Request
from rest_framework.response import Response

from characters.models import Character
from characters.serializers import CharacterSerializer

@extend_schema(
    responses={
        status.HTTP_200_OK: CharacterSerializer,
    }
)
@api_view(["GET"])
def get_random_character(request: Request) -> Response:
    pks = Character.objects.all().values_list("pk", flat=True)
    random_pk = random.choice(pks)
    random_character = Character.objects.get(pk=random_pk)

    serializer = CharacterSerializer(random_character)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK,
    )


class ListPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = "page_size"


class CharacterListView(ListAPIView):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    pagination_class = ListPagination
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {
        "name": ["icontains"],
        "status": ["exact"],
        "species": ["icontains"],
        "gender": ["exact"],
    }
