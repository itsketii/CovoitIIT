from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import get_object_or_404, redirect, render
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.utils import timezone

from trajets.forms import RechercheForm, ReservationForm, TrajetForm
from trajets.models import Trajet


def trajet_liste(request):
    trajets = Trajet.objects.filter(date_depart__gte=timezone.now()).select_related(
        "depart", "arrivee"
    )

    form = RechercheForm(request.GET or None)
    if form.is_valid():
        criteres = form.cleaned_data

        if criteres["depart"]:
            trajets = trajets.filter(depart=criteres["depart"])
        if criteres["arrivee"]:
            trajets = trajets.filter(arrivee=criteres["arrivee"])
        if criteres["date"]:
            trajets = trajets.filter(date_depart__date=criteres["date"])
        if criteres["prix_max"] is not None:
            trajets = trajets.filter(prix__lte=criteres["prix_max"])

    return render(
        request,
        "trajets/liste.html",
        {"trajets": trajets, "form": form},
    )


def trajet_detail(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        form = ReservationForm(trajet, request.POST, utilisateur=request.user)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.utilisateur = request.user
            reservation.save()
            messages.success(request, "Votre réservation est enregistrée.")
            return redirect(trajet)
    else:
        form = ReservationForm(trajet)

    passagers = trajet.reservations.all()
    return render(
        request,
        "trajets/detail.html",
        {"trajet": trajet, "passagers": passagers, "form": form},
    )


@login_required
def trajet_nouveau(request):
    if request.method == "POST":
        form = TrajetForm(request.POST)
        if form.is_valid():
            trajet = form.save(commit=False)
            trajet.proprietaire = request.user
            trajet.save()
            messages.success(request, "Votre trajet est publié.")
            return redirect(trajet)
    else:
        form = TrajetForm()
    return render(request, "trajets/formulaire.html", {"form": form})


@login_required
def trajet_modifier(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    if trajet.proprietaire != request.user:
        raise PermissionDenied
    if request.method == "POST":
        form = TrajetForm(request.POST, instance=trajet)
        if form.is_valid():
            form.save()
            messages.success(request, "Le trajet est modifié.")
            return redirect(trajet)
    else:
        form = TrajetForm(instance=trajet)
    return render(request, "trajets/formulaire.html", {"form": form})


@login_required
def mon_espace(request):
    return render(
        request,
        "trajets/mon_espace.html",
        {
            "mes_trajets": request.user.trajets_publies.all(),
            "mes_reservations": request.user.reservations_faites.select_related("trajet"),
        },
    )