from django.shortcuts import render
from django.db.models import Q
from .models import Product, ProductListing


def product_search(request):
    query = request.GET.get('q', '').strip()
    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(canonical_name__icontains=query) |
            Q(brand__icontains=query) |
            Q(model_number__icontains=query)
        )

    # Har product ke liye listings aur prices
    product_data = []
    for product in products[:50]:  # limit 50
        listings = product.listings.select_related('store').all()
        prices = [float(l.current_price) for l in listings]
        product_data.append({
            'product': product,
            'listings': listings,
            'min_price': min(prices) if prices else None,
            'max_price': max(prices) if prices else None,
            'store_count': listings.count(),
        })

    context = {
        'query': query,
        'product_data': product_data,
        'total_results': len(product_data),
    }
    return render(request, 'products/search.html', context)