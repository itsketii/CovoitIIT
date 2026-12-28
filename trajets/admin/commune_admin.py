from django.contrib import admin

from trajets.models import Commune


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ("nom",)
    search_fields = ("nom",)