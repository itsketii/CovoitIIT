from django.core.validators import MinValueValidator
from .validators import valider_telephone
from django.db import models

from base.models import DefaultStandardModel
from .trajet import Trajet



class Reservation(DefaultStandardModel):
    trajet = models.ForeignKey(Trajet, on_delete=models.CASCADE, related_name="reservations")

    passager  = models.CharField(max_length=80)
    telephone = models.CharField(max_length=10, validators=[valider_telephone])
    places    = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)], default=1)

    class Meta:
        ordering = ["cree_le"]

    def __str__(self):
        return f"{self.passager} - Places : {self.places}"