from django.core.management.base import BaseCommand
from apps.products.models import Product
from apps.products.matching import find_matching_product


class Command(BaseCommand):
    help = 'Test product matching engine (FR-02)'

    def handle(self, *args, **options):
        existing = list(Product.objects.all())
        self.stdout.write(f"Existing products: {len(existing)}\n")

        test_cases = [
            ("Samsung Galaxy A15 6GB/128GB Black", "Samsung", "SM-A155", "Galaxy A15"),
            ("Samsung Galaxy A15 (6GB/128GB)", "Samsung", "SM-A155", "Galaxy A15"),
            ("Apple iPhone 15 128GB Black", "Apple", "A3090", "iPhone 15"),
            ("iPhone 15 128GB", "Apple", "A3090", "iPhone 15"),
            ("Samsung Galaxy S24 Ultra", "Samsung", "SM-S928", "Unknown"),
            ("Random Brand XYZ", "Nokia", "", "Unknown"),
        ]

        correct = 0
        for title, brand, model, expected in test_cases:
            product, confidence = find_matching_product(title, brand, model, existing)
            matched_name = product.canonical_name if product else "None"
            status = "✓" if (expected == "Unknown" and product is None) or (product and product.canonical_name == expected) else "✗"
            if status == "✓":
                correct += 1
            self.stdout.write(
                f"{status} '{title}' -> matched: {matched_name} (confidence: {confidence}) | expected: {expected}"
            )

        self.stdout.write(f"\nAccuracy: {correct}/{len(test_cases)} = {correct/len(test_cases)*100:.1f}%")