from django.urls import path

from . import views

urlpatterns = [
    path("", views.trajet_liste, name="trajet_liste"),
    path("trajet/<int:pk>/", views.trajet_detail, name="trajet_detail"),
    path("trajet/nouveau/", views.trajet_nouveau, name="trajet_nouveau"),
    path("trajet/<int:pk>/modifier/", views.trajet_modifier, name="trajet_modifier"),
    path("statistiques/", views.statistiques, name="statistiques"),
    path("reservation/<int:pk>/annuler/", views.reservation_annuler, name="reservation_annuler"),
    path("mon-espace/", views.mon_espace, name="mon_espace"),
]