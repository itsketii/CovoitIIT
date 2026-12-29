from django.shortcuts import render
from django.utils import timezone

from trajets.models import Trajet


def trajet_liste(request):
    trajets = Trajet.objects.filter(
        date_depart__gte=timezone.now()
    ).select_related("depart", "arrivee")
    return render(request, "trajets/liste.html", {"trajets": trajets})