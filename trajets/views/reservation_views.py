from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from trajets.models import Reservation


def reservation_annuler(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    trajet = reservation.trajet

    if request.method == "POST":
        reservation.delete()
        messages.success(request, "La réservation est annulée.")
        return redirect(trajet)

    return render(request, "trajets/annulation.html", {"reservation": reservation})