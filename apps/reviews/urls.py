from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('review-trust/<int:product_id>/', views.review_trust, name='review_trust'),
]