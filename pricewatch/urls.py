from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.products.urls')),
    path('', include('apps.pricing.urls')),
    path('', include('apps.reviews.urls')),
]