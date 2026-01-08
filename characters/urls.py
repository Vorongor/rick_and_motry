from django.urls import path
from rest_framework.routers import DefaultRouter

from characters.views import get_random_character, CharacterListView

urlpatterns = [
    path("", CharacterListView.as_view(), name="character_list"),
    path("random/", get_random_character, name="random-character"),
]

app_name = "characters"
