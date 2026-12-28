from django.contrib import admin

from trajets.models import Reservation, Trajet


class ReservationInline(admin.TabularInline):
    model = Reservation
    extra = 1


@admin.register(Trajet)
class TrajetAdmin(admin.ModelAdmin):
    list_display = ("conducteur", "depart", "arrivee", "date_depart", "places", "places_restantes", "prix")
    list_filter = ("depart", "arrivee")
    search_fields = ("conducteur",)
    inlines = [ReservationInline]