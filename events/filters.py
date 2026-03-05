import django_filters
from events.models import Event


class EventFilter(django_filters.FilterSet):
    """
    FilterSet for filtering events by basic attributes and creation date.

    Supports filtering by title, location, creation date range,
    and participants (via registration).
    """

    title = django_filters.CharFilter(lookup_expr="icontains")
    location = django_filters.CharFilter(lookup_expr="icontains")

    created_after = django_filters.DateFilter(
        field_name="created_at",
        lookup_expr="gte"
    )

    created_before = django_filters.DateFilter(
        field_name="created_at",
        lookup_expr="lte"
    )

    participants = django_filters.NumberFilter(
        field_name="registrations__user"
    )

    class Meta:
        model = Event
        fields = [
            "title",
            "location",
            "created_after",
            "created_before",
            "participants",
        ]