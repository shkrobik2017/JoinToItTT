from rest_framework.routers import DefaultRouter
from events.views import EventViewSet

router = DefaultRouter()
router.register(r"events", EventViewSet, basename="events")

# Expose router-generated URL patterns for the events API.
urlpatterns = router.urls