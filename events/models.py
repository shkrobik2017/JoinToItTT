from django.db import models
from django.conf import settings


class Event(models.Model):
    """
    Represents an event that users can organize and participate in.

    Events have a title, description, date, location, an organizer,
    and a list of participants linked through `EventRegistration`.
    """

    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=255)
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through="registrations.EventRegistration",
        related_name="events"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return the string representation of the event."""
        return self.title