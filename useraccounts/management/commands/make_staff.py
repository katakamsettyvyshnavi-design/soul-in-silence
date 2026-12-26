
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = "Grant Django admin access to an existing user"

    def handle(self, *args, **options):
        User = get_user_model()

        try:
            user = User.objects.get(username="Mani_123")
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(
                "User Mani_123 not found."
            ))
            return

        user.is_staff = True
        user.is_superuser = True
        user.save(update_fields=["is_staff", "is_superuser"])

        self.stdout.write(self.style.SUCCESS(
            "Admin access enabled for Mani_123."
        ))
