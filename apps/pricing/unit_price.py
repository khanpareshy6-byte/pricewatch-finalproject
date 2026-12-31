import re


def extract_storage_gb(specs):
    """Specs se storage (GB) nikaalo."""
    if not specs or not isinstance(specs, dict):
        return None
    
    # Common keys: storage, storage_gb, memory
    for key in ['storage', 'storage_gb', 'memory', 'ram_storage']:
        if key in specs:
            value = str(specs[key])
            match = re.search(r'(\d+)\s*GB', value, re.IGNORECASE)
            if match:
                return int(match.group(1))
            match = re.search(r'(\d+)\s*TB', value, re.IGNORECASE)
            if match:
                return int(match.group(1)) * 1024
    return None


def extract_capacity_liters(specs):
    """Specs se capacity (litres) nikaalo."""
    if not specs or not isinstance(specs, dict):
        return None
    
    for key in ['capacity', 'capacity_l', 'volume', 'liters']:
        if key in specs:
            value = str(specs[key])
            match = re.search(r'(\d+(?:\.\d+)?)\s*L', value, re.IGNORECASE)
            if match:
                return float(match.group(1))
    return None


def calculate_unit_price(listing):
    """
    Calculate unit price for a listing.
    Returns dict with unit_type, unit_value, unit_price, or None if not applicable.
    """
    product = listing.product
    specs = product.specifications or {}
    
    # Try storage (GB)
    storage_gb = extract_storage_gb(specs)
    if storage_gb and storage_gb > 0:
        unit_price = float(listing.current_price) / storage_gb
        return {
            'unit_type': 'GB',
            'unit_value': storage_gb,
            'unit_price': round(unit_price, 2),
            'label': f'Rs. {unit_price:,.2f} per GB',
        }
    
    # Try capacity (litres)
    capacity_l = extract_capacity_liters(specs)
    if capacity_l and capacity_l > 0:
        unit_price = float(listing.current_price) / capacity_l
        return {
            'unit_type': 'L',
            'unit_value': capacity_l,
            'unit_price': round(unit_price, 2),
            'label': f'Rs. {unit_price:,.2f} per L',
        }
    
    return None