from django.contrib import admin

from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("id", "event", "owner", "status")
    list_filter = ("status", "event__date")
    list_select_related = ("event", "owner")
    search_fields = ("event__title", "owner__display_name", "owner__username")
    ordering = ("-event__date", "id")
    autocomplete_fields = ("owner", "event")
