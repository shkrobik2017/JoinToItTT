import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from dotenv import load_dotenv

load_dotenv()


class Command(BaseCommand):
    help = "Create initial admin user"

    def handle(self, *args, **kwargs):
        User = get_user_model()

        if not User.objects.filter(username=os.getenv("ADMIN_USERNAME")).exists():

            User.objects.create_user(
                username=os.getenv("ADMIN_USERNAME"),
                email=os.getenv("ADMIN_EMAIL"),
                password=os.getenv("ADMIN_PASSWORD"),
                type="admin"
            )

            self.stdout.write(self.style.SUCCESS("Admin user created"))
        else:
            self.stdout.write("Admin already exists")