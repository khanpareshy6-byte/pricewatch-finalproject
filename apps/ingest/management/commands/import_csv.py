from django.core.management.base import BaseCommand
from apps.ingest.csv_importer import CSVImporter


class Command(BaseCommand):
    help = 'Import products and prices from a CSV file (FR-11)'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to the CSV file')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        self.stdout.write(f'Importing from: {csv_file}')

        importer = CSVImporter(csv_file)
        report = importer.import_data()

        self.stdout.write(self.style.SUCCESS('\n=== IMPORT REPORT ==='))
        self.stdout.write(f"Valid rows: {report['valid_rows']}")
        self.stdout.write(f"Invalid rows: {report['invalid_rows']}")
        self.stdout.write(f"Created products: {report['created_products']}")
        self.stdout.write(f"Created listings: {report['created_listings']}")
        self.stdout.write(f"Created price records: {report['created_prices']}")

        if report['errors']:
            self.stdout.write(self.style.WARNING('\n=== ERRORS ==='))
            for error in report['errors']:
                self.stdout.write(self.style.ERROR(f"  - {error}"))