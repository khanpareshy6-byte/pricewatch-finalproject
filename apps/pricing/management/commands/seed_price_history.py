from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import random
from apps.products.models import ProductListing
from apps.pricing.models import PriceRecord


class Command(BaseCommand):
    help = 'Seed dummy price history for testing (FR-04)'

    def handle(self, *args, **options):
        listings = ProductListing.objects.all()
        if not listings.exists():
            self.stdout.write(self.style.ERROR('No listings found. Import products first.'))
            return

        created = 0
        for listing in listings:
            current = float(listing.current_price)
            # 30 din ki history (har 3 din baad ek record)
            for days_ago in range(30, 0, -3):
                variation = random.uniform(0.90, 1.10)
                price = round(current * variation, 2)
                record = PriceRecord.objects.create(
                    listing=listing,
                    price=price,
                )
                # recorded_at ko past date par set karo
                PriceRecord.objects.filter(id=record.id).update(
                    recorded_at=timezone.now() - timedelta(days=days_ago)
                )
                created += 1

        self.stdout.write(self.style.SUCCESS(
            f'Created {created} dummy price records for {listings.count()} listings.'
        ))