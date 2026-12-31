from django.shortcuts import render, get_object_or_404
from apps.products.models import Product
from .ml_service import analyze_reviews_for_listing


def review_trust(request, product_id):
    """Display review trust analysis for a product."""
    product = get_object_or_404(Product, id=product_id)
    listings = product.listings.select_related('store').all()

    listings_data = []
    for listing in listings:
        analysis = analyze_reviews_for_listing(listing)
        listings_data.append({
            'listing_id': listing.id,
            'store_name': listing.store.name,
            'title': listing.title,
            'analysis': analysis,
        })

    context = {
        'product': product,
        'listings_data': listings_data,
    }
    return render(request, 'reviews/review_trust.html', context)