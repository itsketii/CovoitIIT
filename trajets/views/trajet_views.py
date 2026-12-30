from django.shortcuts import render
from django.utils import timezone

from trajets.models import Trajet
from django.shortcuts import get_object_or_404, render


def trajet_liste(request):
    trajets = Trajet.objects.filter(
        date_depart__gte=timezone.now()
    ).select_related("depart", "arrivee")
    return render(request, "trajets/liste.html", {"trajets": trajets})


def trajet_detail(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    passagers = trajet.reservations.all()
    return render(request, "trajets/detail.html", {"trajet": trajet, "passagers": passagers})