from django.urls import path
from . import views

app_name = 'pricing'

urlpatterns = [
    path('history/<int:product_id>/', views.price_history, name='price_history'),
]