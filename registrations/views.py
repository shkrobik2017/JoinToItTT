from rest_framework import viewsets

from registrations.models import EventRegistration
from registrations.serializers import EventRegistrationSerializer
from registrations.permissions import IsAdminUserType


class EventRegistrationViewSet(viewsets.ModelViewSet):

    queryset = EventRegistration.objects.all()
    serializer_class = EventRegistrationSerializer
    permission_classes = [IsAdminUserType]

    def get_queryset(self):
        return EventRegistration.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)