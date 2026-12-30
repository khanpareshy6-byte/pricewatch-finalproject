from django.contrib import admin
from .models import PriceRecord


@admin.register(PriceRecord)
class PriceRecordAdmin(admin.ModelAdmin):
    list_display = ('listing', 'price', 'recorded_at')
    list_filter = ('listing__store',)
    search_fields = ('listing__title',)