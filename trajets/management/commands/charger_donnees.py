from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from trajets.models import Commune, Reservation, Trajet

COMMUNES = [
    "Abobo", "Adjamé", "Bingerville", "Cocody", "Koumassi",
    "Marcory", "Plateau", "Port-Bouët", "Treichville", "Yopougon",
]

# conducteur, téléphone, départ, arrivée, jours, heure, minute, places, prix
TRAJETS = [
    ("Koné Ibrahim", "0701020304", "Yopougon", "Plateau", 1, 7, 0, 3, 500),
    ("Bamba Awa", "0505060708", "Abobo", "Cocody", 1, 7, 30, 4, 700),
    ("N’Guessan Serge", "0102030405", "Cocody", "Port-Bouët", 2, 18, 0, 2, 1500),
    ("Traoré Mariam", "0708091011", "Yopougon", "Cocody", 2, 6, 45, 4, 800),
    ("Kouassi Jean", "0545454545", "Marcory", "Plateau", 3, 7, 15, 3, 400),
    ("Diabaté Fanta", "0122334455", "Bingerville", "Plateau", 3, 6, 30, 2, 1000),
    ("Yao Patrick", "0777889900", "Abobo", "Adjamé", 4, 8, 0, 4, 300),
    ("Ouattara Salif", "0566778899", "Yopougon", "Treichville", 5, 17, 30, 3, 600),
]

# numéro du trajet, passager, téléphone, places
RESERVATIONS = [
    (1, "Aka Prisca", "0711111111", 2),
    (1, "Gnagne Eric", "0522222222", 1),
    (2, "Sangaré Lassina", "0133333333", 2),
    (3, "Kra Désiré", "0744444444", 1),
    (4, "Doumbia Rokia", "0555555555", 3),
    (5, "Tanoh Ange", "0166666666", 1),
    (7, "Coulibaly Moussa", "0777777777", 2),
    (7, "Assi Bénédicte", "0588888888", 2),
]


class Command(BaseCommand):
    help = "Remplace les trajets et réservations par le jeu de données du sujet."

    @transaction.atomic
    def handle(self, *args, **options):
        Reservation.objects.all().delete()
        Trajet.objects.all().delete()

        communes = {}
        for nom in COMMUNES:
            communes[nom], _ = Commune.objects.get_or_create(nom=nom)

        maintenant = timezone.localtime()
        trajets = []
        for conducteur, telephone, depart, arrivee, jours, heure, minute, places, prix in TRAJETS:
            date_depart = (maintenant + timedelta(days=jours)).replace(
                hour=heure, minute=minute, second=0, microsecond=0
            )
            trajet = Trajet(
                conducteur=conducteur,
                telephone=telephone,
                depart=communes[depart],
                arrivee=communes[arrivee],
                date_depart=date_depart,
                places=places,
                prix=prix,
            )
            trajet.full_clean()  # vérifie R1, R2, R3
            trajet.save()
            trajets.append(trajet)

        for numero, passager, telephone, places in RESERVATIONS:
            reservation = Reservation(
                trajet=trajets[numero - 1],
                passager=passager,
                telephone=telephone,
                places=places,
            )
            reservation.full_clean()  # vérifie R3, R4
            reservation.save()

        self.stdout.write(self.style.SUCCESS("Jeu de données chargé."))