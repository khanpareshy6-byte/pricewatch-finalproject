import csv
from decimal import Decimal, InvalidOperation
from django.utils import timezone
from apps.products.models import Store, Category, Product, ProductListing
from apps.pricing.models import PriceRecord


class CSVImporter:
    def __init__(self, csv_file_path):
        self.csv_file_path = csv_file_path
        self.valid_rows = 0
        self.invalid_rows = 0
        self.errors = []
        self.created_products = 0
        self.created_listings = 0
        self.created_prices = 0

    def import_data(self):
        try:
            with open(self.csv_file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row_num, row in enumerate(reader, start=2):  # start=2 (header is row 1)
                    self._process_row(row, row_num)
        except FileNotFoundError:
            self.errors.append(f"File not found: {self.csv_file_path}")
        except Exception as e:
            self.errors.append(f"Unexpected error: {str(e)}")

        return self._report()

    def _process_row(self, row, row_num):
        # Validate required fields
        required_fields = ['store_name', 'product_name', 'brand', 'title', 'url', 'price']
        for field in required_fields:
            if not row.get(field) or str(row.get(field)).strip() == '':
                self.invalid_rows += 1
                self.errors.append(f"Row {row_num}: Missing required field '{field}'")
                return

        # Validate price
        try:
            price = Decimal(str(row['price']).strip())
            if price <= 0:
                self.invalid_rows += 1
                self.errors.append(f"Row {row_num}: Invalid price (must be > 0)")
                return
        except (InvalidOperation, ValueError):
            self.invalid_rows += 1
            self.errors.append(f"Row {row_num}: Price is not a valid number")
            return

        try:
            # Get or create Store
            store, _ = Store.objects.get_or_create(
                name=row['store_name'].strip(),
                defaults={'base_url': row.get('store_url', '').strip(), 'is_active': True}
            )

            # Get or create Category (optional)
            category = None
            if row.get('category'):
                category, _ = Category.objects.get_or_create(
                    name=row['category'].strip()
                )

            # Get or create Product
            product, product_created = Product.objects.get_or_create(
                brand=row['brand'].strip(),
                canonical_name=row['product_name'].strip(),
                defaults={
                    'category': category,
                    'model_number': row.get('model_number', '').strip(),
                    'specifications': {},
                }
            )
            if product_created:
                self.created_products += 1

            # Get or create ProductListing
            listing, listing_created = ProductListing.objects.get_or_create(
                product=product,
                store=store,
                url=row['url'].strip(),
                defaults={
                    'title': row['title'].strip(),
                    'current_price': price,
                    'match_confidence': float(row.get('match_confidence', 1.0)),
                }
            )
            if listing_created:
                self.created_listings += 1
            else:
                # Update current price if listing already exists
                listing.current_price = price
                listing.title = row['title'].strip()
                listing.save()

            # Create PriceRecord (history)
            PriceRecord.objects.create(listing=listing, price=price)
            self.created_prices += 1

            self.valid_rows += 1

        except Exception as e:
            self.invalid_rows += 1
            self.errors.append(f"Row {row_num}: Database error - {str(e)}")

    def _report(self):
        return {
            'valid_rows': self.valid_rows,
            'invalid_rows': self.invalid_rows,
            'created_products': self.created_products,
            'created_listings': self.created_listings,
            'created_prices': self.created_prices,
            'errors': self.errors,
        }