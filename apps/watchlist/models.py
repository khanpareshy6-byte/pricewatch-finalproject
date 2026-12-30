from django.db import models
from django.conf import settings
from apps.products.models import Product


class Watchlist(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='watchlist_items'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='watched_by'
    )
    target_price = models.DecimalField(max_digits=12, decimal_places=2)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.canonical_name}"

    class Meta:
        ordering = ['-added_at']
        unique_together = ['user', 'product']


class Alert(models.Model):
    watchlist_item = models.ForeignKey(
        Watchlist,
        on_delete=models.CASCADE,
        related_name='alerts'
    )
    triggered_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='new')
    message = models.TextField(blank=True)

    def __str__(self):
        return f"Alert - {self.watchlist_item.product.canonical_name}"

    class Meta:
        ordering = ['-triggered_at']