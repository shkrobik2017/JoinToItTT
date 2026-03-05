from django.apps import AppConfig


class EventsConfig(AppConfig):
    """Application configuration for the `events` app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "events"

    def ready(self):
        """
        Import signal handlers when the app is ready.

        This ensures that event-related signals are registered.
        """
        import events.signals
        