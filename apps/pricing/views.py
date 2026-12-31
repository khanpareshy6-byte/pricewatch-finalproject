from django.shortcuts import render, get_object_or_404
from apps.products.models import Product
from .discount_analysis import analyze_discount
from .unit_price import calculate_unit_price


def price_history(request, product_id):
    """Display price history for a product across stores."""
    product = get_object_or_404(Product, id=product_id)
    listings = product.listings.select_related('store').all()

    listings_data = []
    for listing in listings:
        records = listing.price_records.order_by('recorded_at')
        dates = [r.recorded_at.strftime('%Y-%m-%d') for r in records]
        prices = [float(r.price) for r in records]
        discount_info = analyze_discount(listing)
        unit_info = calculate_unit_price(listing)
        listings_data.append({
            'listing_id': listing.id,
            'store_name': listing.store.name,
            'title': listing.title,
            'dates': dates,
            'prices': prices,
            'discount': discount_info,
            'unit': unit_info,
        })

    context = {
        'product': product,
        'listings_data': listings_data,
    }
    return render(request, 'pricing/price_history.html', context)