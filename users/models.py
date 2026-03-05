from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class UserType(models.TextChoices):
        USER = "user", "User"
        ADMIN = "admin", "Admin"

    type = models.CharField(
        max_length=10,
        choices=UserType.choices,
        default=UserType.USER
    )