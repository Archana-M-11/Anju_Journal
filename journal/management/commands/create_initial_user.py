
import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):

    def handle(self, *args, **options):
        User = get_user_model()

        username = os.getenv("INITIAL_USERNAME")
        password = os.getenv("INITIAL_PASSWORD")

        if not username or not password:
            self.stdout.write("User credentials not configured.")
            return

        if not User.objects.filter(username=username).exists():
            User.objects.create_user(
                username=username,
                password=password
            )
            self.stdout.write(
                self.style.SUCCESS("Initial user created successfully.")
            )
        else:
            self.stdout.write("Initial user already exists.")
