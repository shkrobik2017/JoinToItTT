from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from django_filters.rest_framework import DjangoFilterBackend

from events.models import Event
from events.serializers import EventSerializer
from events.filters import EventFilter
from events.permissions import IsAdminUserType

from registrations.models import EventRegistration


class EventViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing events.

    Provides standard CRUD operations for `Event` instances and custom
    behavior for filtering events based on the current user.
    """

    serializer_class = EventSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = EventFilter
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        """
        Return the list of permissions that this view requires.

        Currently enforces that the user must be authenticated.
        """
        return [IsAuthenticated()]

    def get_queryset(self):
        """
        Return the queryset of events visible to the current user.

        - For admin users: returns all events.
        - For regular users: returns only events they are registered for.
        """

        if getattr(self, "swagger_fake_view", False):
            return Event.objects.none()

        user = self.request.user

        queryset = Event.objects.select_related(
            "organizer"
        ).prefetch_related(
            "registrations"
        )

        if user.type == "admin":
            return queryset

        return queryset.filter(
            registrations__user=user
        ).distinct()

    def perform_create(self, serializer):
        """
        Create a new event and automatically register the organizer.

        The current user is set as the event organizer and an
        `EventRegistration` entry is created for them.
        """
        event = serializer.save(organizer=self.request.user)

        EventRegistration.objects.create(
            user=self.request.user,
            event=event
        )

    def get_filterset(self, *args, **kwargs):
        """
        Return the filterset used for filtering the queryset.

        For non-admin users, the `participants` filter is removed to prevent
        them from filtering by participants explicitly.
        """
        filterset = super().get_filterset(*args, **kwargs)

        if not filterset:
            return filterset

        if self.request.user.type != "admin":
            filterset.filters.pop("participants", None)

        return filterset

    @action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def me(self, request):
        """
        Return a list of events the current user is registered for.

        The same `EventFilter` is applied to allow additional filtering
        on the user's own events.
        """

        queryset = Event.objects.filter(
            registrations__user=request.user
        ).distinct()

        # apply filters
        filterset = EventFilter(request.GET, queryset=queryset)

        if filterset.is_valid():
            queryset = filterset.qs

        serializer = self.get_serializer(queryset, many=True)

        return Response(serializer.data)