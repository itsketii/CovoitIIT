from django import forms

from trajets.models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["passager", "telephone", "places"]
        labels = {
            "passager": "Nom du passager",
            "telephone": "Téléphone",
        }

    def __init__(self, trajet, *args, utilisateur=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.trajet = trajet
        for champ in self.fields.values():
            champ.widget.attrs["class"] = "form-control"
        self.utilisateur = utilisateur

    def clean(self):
        donnees = super().clean()
        if self.utilisateur and self.instance.trajet.proprietaire == self.utilisateur:
            raise forms.ValidationError(
                "Vous ne pouvez pas réserver sur votre propre trajet."
            )
        return donnees