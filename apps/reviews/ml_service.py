import os
import joblib

# Model path — project root se relative
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, 'ml', 'review_trust_model.joblib')

# Model lazy load (sirf ek baar load hoga)
_model = None


def _load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. "
                "Please run: python ml/train_review_model.py"
            )
        _model = joblib.load(MODEL_PATH)
    return _model


def analyze_review_text(text):
    """
    Analyze a single review text.
    Returns dict: {'is_fake': bool, 'fake_probability': float, 'trust_score': float}
    """
    if not text or not str(text).strip():
        return {
            'is_fake': False,
            'fake_probability': 0.0,
            'trust_score': 1.0,
            'error': 'Empty review text',
        }

    model = _load_model()
    proba = model.predict_proba([str(text)])[0]
    # proba[1] = probability of class 1 (fake CG)
    fake_probability = float(proba[1])
    is_fake = fake_probability >= 0.5
    trust_score = 1.0 - fake_probability

    return {
        'is_fake': is_fake,
        'fake_probability': round(fake_probability, 4),
        'trust_score': round(trust_score, 4),
    }


def analyze_reviews_for_listing(listing):
    """
    Analyze all reviews for a ProductListing.
    Returns dict with summary + per-review results.
    """
    reviews = list(listing.reviews.all())
    if not reviews:
        return {
            'has_reviews': False,
            'total_reviews': 0,
            'flagged_count': 0,
            'average_trust_score': None,
            'results': [],
        }

    results = []
    flagged = 0
    trust_sum = 0.0

    for review in reviews:
        analysis = analyze_review_text(review.text)
        if analysis['is_fake']:
            flagged += 1
        trust_sum += analysis['trust_score']
        results.append({
            'review_id': review.id,
            'text': review.text[:200],  # truncate for display
            'rating': review.rating,
            'is_fake': analysis['is_fake'],
            'fake_probability': analysis['fake_probability'],
            'trust_score': analysis['trust_score'],
        })

    return {
        'has_reviews': True,
        'total_reviews': len(reviews),
        'flagged_count': flagged,
        'average_trust_score': round(trust_sum / len(reviews), 4),
        'results': results,
    }