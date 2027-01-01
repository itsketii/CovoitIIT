from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.core.exceptions import PermissionDenied

from trajets.models import Reservation


def reservation_annuler(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if (
        reservation.utilisateur is not None
        and reservation.utilisateur != request.user
    ):
        raise PermissionDenied

    trajet = reservation.trajet
    if request.method == "POST":
        reservation.delete()
        messages.success(request, "La réservation est annulée.")
        return redirect(trajet)

    return render(request, "trajets/annulation.html", {"reservation": reservation})