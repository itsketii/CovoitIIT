from django.core.validators import MaxValueValidator, MinValueValidator
from .validators import valider_telephone
from django.db import models

from base.models import DefaultStandardModel
from .commune import Commune



class Trajet(DefaultStandardModel):
    conducteur  = models.CharField(max_length=80)
    telephone   = models.CharField(max_length=10, validators=[valider_telephone])

    depart      = models.ForeignKey(Commune, on_delete=models.PROTECT, related_name="departs")
    arrivee     = models.ForeignKey(Commune, on_delete=models.PROTECT, related_name="arrivees")

    date_depart = models.DateTimeField()
    places      = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(6)])
    prix        = models.PositiveIntegerField(validators=[MaxValueValidator(5000)])
    commentaire = models.TextField(blank=True) 

    class Meta:
        ordering = ["date_depart"]

    def __str__(self):
        return f"{self.depart} → {self.arrivee} ({self.conducteur})"