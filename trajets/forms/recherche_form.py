from django import forms

from trajets.models import Commune


class RechercheForm(forms.Form):
    depart = forms.ModelChoiceField(
        queryset=Commune.objects.all(),
        required=False,
        label="Départ",
    )
    arrivee = forms.ModelChoiceField(
        queryset=Commune.objects.all(),
        required=False,
        label="Arrivée",
    )
    date = forms.DateField(
        required=False,
        label="Date",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    prix_max = forms.IntegerField(
        required=False,
        min_value=0,
        label="Prix maximum",
        widget=forms.NumberInput(attrs={"step": "100"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for champ in self.fields.values():
            champ.widget.attrs["class"] = "form-control"
