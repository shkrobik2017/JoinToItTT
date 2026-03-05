from django.contrib import admin

from events.models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Admin configuration for the `Event` model."""

    list_display = ("title", "date", "location", "organizer")
    search_fields = ("title", "location", "organizer__email")
