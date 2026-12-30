from django.shortcuts import render
from django.utils import timezone
from django.contrib import messages
from trajets.forms import TrajetForm


from trajets.models import Trajet
from django.shortcuts import get_object_or_404, render, redirect


def trajet_liste(request):
    trajets = Trajet.objects.filter(
        date_depart__gte=timezone.now()
    ).select_related("depart", "arrivee")
    return render(request, "trajets/liste.html", {"trajets": trajets})


def trajet_detail(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    passagers = trajet.reservations.all()
    return render(request, "trajets/detail.html", {"trajet": trajet, "passagers": passagers})


def trajet_nouveau(request):
    if request.method == "POST":
        form = TrajetForm(request.POST)
        if form.is_valid():
            trajet = form.save()
            messages.success(request, "Votre trajet est publié.")
            return redirect(trajet)
    else:
        form = TrajetForm()
    return render(request, "trajets/formulaire.html", {"form": form})


def trajet_modifier(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    if request.method == "POST":
        form = TrajetForm(request.POST, instance=trajet)
        if form.is_valid():
            form.save()
            messages.success(request, "Le trajet est modifié.")
            return redirect(trajet)
    else:
        form = TrajetForm(instance=trajet)
    return render(request, "trajets/formulaire.html", {"form": form})