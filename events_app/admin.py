from django.contrib import admin

from registrations_app.models import Registration

from .models import Event


class Participants(admin.TabularInline):
    model = Registration
    extra = 0
    autocomplete_fields = ("owner",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "capacity")
    list_filter = ("date",)
    ordering = ("date", "title")
    search_fields = ("title",)
    inlines = [Participants]
