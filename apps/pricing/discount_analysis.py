from decimal import Decimal
from django.utils import timezone
from datetime import timedelta


def analyze_discount(listing):
    """
    Compare current price with price history to flag potentially misleading discounts.
    
    Returns a dict with:
    - status: 'genuine' | 'misleading' | 'insufficient_data' | 'no_discount'
    - message: human-readable explanation
    - current_price: Decimal
    - min_history: Decimal or None
    - max_history: Decimal or None
    - avg_history: Decimal or None
    - discount_from_max: float (percentage)
    - records_count: int
    """
    current_price = listing.current_price
    cutoff = timezone.now() - timedelta(days=30)
    
    history = listing.price_records.filter(recorded_at__gte=cutoff)
    records_count = history.count()
    
    if records_count < 3:
        return {
            'status': 'insufficient_data',
            'message': 'Not enough historical price data to verify discount (need at least 3 records).',
            'current_price': current_price,
            'min_history': None,
            'max_history': None,
            'avg_history': None,
            'discount_from_max': None,
            'records_count': records_count,
        }
    
    prices = [r.price for r in history]
    min_history = min(prices)
    max_history = max(prices)
    avg_history = sum(prices) / len(prices)
    
    # Discount from historical max
    discount_from_max = float((max_history - current_price) / max_history * 100) if max_history > 0 else 0
    
    # Logic:
    # - If current price is within 5% of historical max -> no real discount (misleading if advertised)
    # - If current price is at or below historical min -> genuine discount
    # - If current price is more than 10% below max -> genuine
    # - Otherwise -> partially supported
    
    if current_price >= max_history * Decimal('0.95'):
        status = 'misleading'
        message = f"Current price (Rs. {current_price}) is close to historical maximum (Rs. {max_history}). Advertised discount may be misleading."
    elif current_price <= min_history:
        status = 'genuine'
        message = f"Current price (Rs. {current_price}) is at or below historical minimum (Rs. {min_history}). Genuine discount."
    elif discount_from_max >= 10:
        status = 'genuine'
        message = f"Current price is {discount_from_max:.1f}% below historical maximum. Discount appears genuine."
    else:
        status = 'misleading'
        message = f"Current price (Rs. {current_price}) is only {discount_from_max:.1f}% below historical max (Rs. {max_history}). Discount claim may be misleading."
    
    return {
        'status': status,
        'message': message,
        'current_price': current_price,
        'min_history': min_history,
        'max_history': max_history,
        'avg_history': avg_history,
        'discount_from_max': round(discount_from_max, 1),
        'records_count': records_count,
    }