from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Create or update demo user credentials for API auth demos.'

    def handle(self, *args, **options):
        User = get_user_model()
        username = 'demo'
        password = 'demo123'

        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = False
        user.save()

        if created:
            self.stdout.write(self.style.SUCCESS('Demo user created: demo/demo123'))
        else:
            self.stdout.write(self.style.SUCCESS('Demo user updated: demo/demo123'))
