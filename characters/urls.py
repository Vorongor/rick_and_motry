from django.urls import path

from characters.views import get_random_character

urlpatterns = [
    path("random/", get_random_character, name="random-character"),
]

app_name = "characters"