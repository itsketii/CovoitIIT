from django.core.validators import MaxValueValidator, MinValueValidator
from django.core.exceptions import ValidationError
from django.conf import settings
from django.db.models import Sum
from django.urls import reverse
from django.utils import timezone
from .validators import valider_telephone
from django.db import models

from base.models import DefaultStandardModel
from .commune import Commune


class Trajet(DefaultStandardModel):
    conducteur = models.CharField(max_length=80)
    telephone = models.CharField(max_length=10, validators=[valider_telephone])

    depart = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="departs"
    )
    arrivee = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="arrivees"
    )

    date_depart = models.DateTimeField()
    places = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(6)]
    )
    prix = models.PositiveIntegerField(validators=[MaxValueValidator(5000)])
    commentaire = models.TextField(blank=True)

    proprietaire = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="trajets_publies",
    )

    class Meta:
        ordering = ["date_depart"]

    def __str__(self):
        return f"{self.depart} → {self.arrivee} ({self.conducteur})"

    def clean(self):
        super().clean()
        erreurs = {}

        # R1 : l'arrivée est différente du départ
        if self.depart_id and self.arrivee_id and self.depart_id == self.arrivee_id:
            erreurs["arrivee"] = "La commune d’arrivée doit être différente du départ."

        # R2 : le départ est dans le futur
        if self.date_depart and self.date_depart <= timezone.now():
            erreurs["date_depart"] = "Le départ doit être dans le futur."

        if erreurs:
            raise ValidationError(erreurs)

    @property
    def places_reservees(self):
        total = self.reservations.aggregate(total=Sum("places"))["total"]
        return total or 0

    @property
    def places_restantes(self):
        return self.places - self.places_reservees

    @property
    def complet(self):
        return self.places_restantes <= 0

    def get_absolute_url(self):
        return reverse("trajet_detail", kwargs={"pk": self.pk})
