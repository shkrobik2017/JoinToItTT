from rest_framework import serializers
from registrations.models import EventRegistration


class EventRegistrationSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventRegistration
        fields = "__all__"
        read_only_fields = ["user"]