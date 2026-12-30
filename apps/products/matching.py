import re
from difflib import SequenceMatcher


def normalize_text(text):
    """Lowercase karo, extra spaces hatao, special characters clean karo."""
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


def extract_model_number(title):
    """Title se model number nikaalo (e.g., SM-A155, A3090)."""
    patterns = [
        r'\b[A-Z]{1,3}[-\s]?\d{2,4}[A-Z]?\b',
        r'\b[A-Z]\d{3,4}\b',
        r'\b\d{3,4}[A-Z]?\b',
    ]
    upper_title = title.upper()
    for pattern in patterns:
        match = re.search(pattern, upper_title)
        if match:
            return match.group(0).replace(' ', '').replace('-', '')
    return ""


def calculate_similarity(text1, text2):
    """Do strings ki similarity (0.0 to 1.0)."""
    return SequenceMatcher(None, normalize_text(text1), normalize_text(text2)).ratio()


def find_matching_product(listing_title, listing_brand, listing_model, existing_products):
    """
    Given a listing, find the best matching Product from existing_products.
    Returns (best_product, confidence_score) or (None, 0.0)
    """
    best_product = None
    best_score = 0.0

    for product in existing_products:
        score = 0.0

        # 1. Brand match (most important)
        if normalize_text(listing_brand) == normalize_text(product.brand):
            score += 0.4
        else:
            continue  # Brand mismatch - skip

        # 2. Model number match (very important)
        if listing_model and product.model_number:
            if normalize_text(listing_model) == normalize_text(product.model_number):
                score += 0.4
            else:
                continue  # Model mismatch - skip this product

        # 3. Title similarity
        title_score = calculate_similarity(listing_title, product.canonical_name)
        score += title_score * 0.2

        if score > best_score:
            best_score = score
            best_product = product

    # Confidence threshold
    if best_score >= 0.5:
        return best_product, round(best_score, 2)
    return None, 0.0