from decimal import Decimal

from django.core.management.base import BaseCommand

from api.models import Product


class Command(BaseCommand):
    help = 'Seed demo products. Safe to re-run.'

    def handle(self, *args, **options):
        products = [
            ('Notebook', Decimal('4.99')),
            ('Keyboard', Decimal('49.90')),
            ('Monitor', Decimal('199.00')),
        ]

        created_count = 0
        for name, price in products:
            _, created = Product.objects.get_or_create(name=name, defaults={'price': price})
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Seed complete. Created {created_count} product(s).'))
