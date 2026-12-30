from django.db.models import Avg, Count, F, Sum
from django.shortcuts import render

from trajets.models import Commune, Reservation, Trajet


def statistiques(request):
    totaux = Reservation.objects.aggregate(
        total_places=Sum("places"),
        montant=Sum(F("places") * F("trajet__prix")),
    )

    communes = (
        Commune.objects.annotate(nb=Count("departs"))
        .filter(nb__gt=0)
        .order_by("-nb", "nom")
    )

    contexte = {
        "nb_trajets": Trajet.objects.count(),
        "prix_moyen": Trajet.objects.aggregate(moyenne=Avg("prix"))["moyenne"] or 0,
        "places_reservees": totaux["total_places"] or 0,
        "montant": totaux["montant"] or 0,
        "communes": communes,
    }

    return render(request, "trajets/statistiques.html", contexte)