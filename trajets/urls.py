from django.urls import path

from . import views

urlpatterns = [
    path("", views.trajet_liste, name="trajet_liste"),
]