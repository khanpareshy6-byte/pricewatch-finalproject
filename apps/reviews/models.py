from django.db import models
from apps.products.models import Product, ProductListing


class Review(models.Model):
    listing = models.ForeignKey(
        ProductListing,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    text = models.TextField()
    rating = models.IntegerField()
    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.listing.title} - {self.rating}/5"

    class Meta:
        ordering = ['-reviewed_at']


class ReviewAnalysis(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='review_analyses'
    )
    trust_score = models.FloatField()
    flags = models.JSONField(default=dict, blank=True)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.canonical_name} - Trust: {self.trust_score}"

    class Meta:
        ordering = ['-analyzed_at']