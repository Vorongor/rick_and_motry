from django.db import models
from  django.utils.translation import gettext_lazy as _


class Character(models.Model):
    class StatusChoises(models.TextChoices):
        ALIVE = "A", _("Alive")
        DEAD = "D", _("Dead")
        UNKNOWN = "U", _("Unknown")

    class Gender(models.TextChoices):
        MAlE = "M", _("Male")
        FEMALE = "F", _("Female")
        GENDERLESS = "G", _("Genderless")
        UNKNOWN = "U", _("Unknown")

    api_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=255)
    status = models.CharField(
        max_length=20,
        choices=StatusChoises.choices,
    )
    species = models.CharField(max_length=255)
    gender = models.CharField(
        max_length=2,
        choices=Gender.choices,
    )
    image = models.URLField(max_length=255, unique=True)

    def __str__(self):
        return self.name

