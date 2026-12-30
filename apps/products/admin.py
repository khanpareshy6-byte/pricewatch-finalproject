from django.contrib import admin
from .models import Store, Category, Product, ProductListing


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'base_url', 'is_active')
    search_fields = ('name',)
    list_filter = ('is_active',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('canonical_name', 'brand', 'model_number', 'category')
    search_fields = ('canonical_name', 'brand', 'model_number')
    list_filter = ('brand', 'category')


@admin.register(ProductListing)
class ProductListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'product', 'store', 'current_price', 'match_confidence')
    search_fields = ('title',)
    list_filter = ('store',)