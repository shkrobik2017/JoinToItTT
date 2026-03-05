from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

from events.models import Event


@receiver(post_save, sender=Event)
def send_event_created_email(sender, instance, created, **kwargs):

    if not created:
        return

    organizer = instance.organizer

    send_mail(
        subject="Event created successfully",
        message=f"Your event '{instance.title}' was created successfully.",
        from_email=None,
        recipient_list=[organizer.email],
        fail_silently=False,
    )