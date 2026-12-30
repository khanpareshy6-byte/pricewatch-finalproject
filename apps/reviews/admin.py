from django.contrib import admin
from .models import Review, ReviewAnalysis


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('listing', 'rating', 'reviewed_at')
    list_filter = ('rating',)


@admin.register(ReviewAnalysis)
class ReviewAnalysisAdmin(admin.ModelAdmin):
    list_display = ('product', 'trust_score', 'analyzed_at')