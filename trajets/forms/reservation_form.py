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

    def __init__(self, trajet, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.trajet = trajet
        for champ in self.fields.values():
            champ.widget.attrs["class"] = "form-control"