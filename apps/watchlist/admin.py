from django.contrib import admin
from .models import Watchlist, Alert


@admin.register(Watchlist)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'target_price', 'added_at')
    list_filter = ('user',)


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('watchlist_item', 'status', 'triggered_at')
    list_filter = ('status',)