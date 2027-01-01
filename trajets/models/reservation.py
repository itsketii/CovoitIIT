from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.conf import settings
from django.db.models import Sum
from .validators import valider_telephone
from django.db import models

from base.models import DefaultStandardModel
from .trajet import Trajet


class Reservation(DefaultStandardModel):
    trajet = models.ForeignKey(
        Trajet, on_delete=models.CASCADE, related_name="reservations"
    )

    passager = models.CharField(max_length=80)
    telephone = models.CharField(max_length=10, validators=[valider_telephone])
    places = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)], default=1
    )

    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reservations_faites",
    )

    class Meta:
        ordering = ["cree_le"]

    def __str__(self):
        return f"{self.passager} - Places : {self.places}"

    def clean(self):
        super().clean()

        if self.trajet_id and self.places:
            deja_prises = (
                self.trajet.reservations.exclude(pk=self.pk).aggregate(
                    total=Sum("places")
                )["total"]
                or 0
            )
            restantes = self.trajet.places - deja_prises

            if self.places > restantes:
                raise ValidationError(
                    {"places": f"Il ne reste que {restantes} place(s) sur ce trajet."}
                )
