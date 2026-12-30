from django import forms

from trajets.models import Trajet


class TrajetForm(forms.ModelForm):
    class Meta:
        model = Trajet
        fields = [
            "conducteur",
            "telephone",
            "depart",
            "arrivee",
            "date_depart",
            "places",
            "prix",
            "commentaire",
        ]
        widgets = {
            "date_depart": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
            ),
            "prix": forms.NumberInput(attrs={"step": "100"}),
        }
        labels = {"telephone": "Téléphone", "depart": "Départ", "arrivee": "Arrivée", "date_depart": "Date de départ"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for champ in self.fields.values():
            champ.widget.attrs["class"] = "form-control"