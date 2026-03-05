from rest_framework import serializers
from events.models import Event


class EventSerializer(serializers.ModelSerializer):
    """
    Serializer for the `Event` model.

    Exposes all event fields and represents participants as a list
    of strings using each related user's string representation.
    """

    participants = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Event
        fields = "__all__"