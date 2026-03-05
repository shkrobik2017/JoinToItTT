from django.urls import path
from users.views import RegisterUserView, AdminCreateUserView, MeView

urlpatterns = [
    path("register/", RegisterUserView.as_view()),
    path("admin/create-user/", AdminCreateUserView.as_view()),
    path("me/", MeView.as_view()),
]