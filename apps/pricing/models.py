from django.db import models
from apps.products.models import ProductListing


class PriceRecord(models.Model):
    listing = models.ForeignKey(
        ProductListing,
        on_delete=models.CASCADE,
        related_name='price_records'
    )
    price = models.DecimalField(max_digits=12, decimal_places=2)
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.listing.title} - {self.price} ({self.recorded_at.date()})"

    class Meta:
        ordering = ['-recorded_at']
        indexes = [
            models.Index(fields=['listing', 'recorded_at']),
        ]