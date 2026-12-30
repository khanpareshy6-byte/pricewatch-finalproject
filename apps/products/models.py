from django.db import models


class Store(models.Model):
    name = models.CharField(max_length=100, unique=True)
    base_url = models.URLField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'


class Product(models.Model):
    canonical_name = models.CharField(max_length=255)
    brand = models.CharField(max_length=100)
    model_number = models.CharField(max_length=100, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )
    specifications = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.canonical_name}"

    class Meta:
        ordering = ['canonical_name']


class ProductListing(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='listings'
    )
    store = models.ForeignKey(
        Store,
        on_delete=models.CASCADE,
        related_name='listings'
    )
    title = models.CharField(max_length=500)
    url = models.URLField(max_length=1000)
    current_price = models.DecimalField(max_digits=12, decimal_places=2)
    match_confidence = models.FloatField(default=1.0)
    last_scraped_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.store.name}"

    class Meta:
        ordering = ['-last_scraped_at']
        unique_together = ['product', 'store', 'url']