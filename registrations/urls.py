from rest_framework.routers import DefaultRouter
from .views import EventRegistrationViewSet

router = DefaultRouter()
router.register(r"registrations", EventRegistrationViewSet)

urlpatterns = router.urls