from django.core.management.base import BaseCommand
from shop.models import Category, Product, SiteContent


class Command(BaseCommand):
    help = 'Create editable website content and optional illustrative catalogue'

    def add_arguments(self, parser):
        parser.add_argument('--products', action='store_true')

    def handle(self, *args, **options):
        if not SiteContent.objects.exists():
            SiteContent.objects.create()
        for name, product in [
            ('Televisions', 'Smart Television'), ('Refrigerators', 'Refrigerator'),
            ('Washing Machines', 'Washing Machine'), ('Kitchen Appliances', 'Kitchen Appliance'),
            ('Laptops & Gadgets', 'Laptop'), ('Air Conditioners', 'Air Conditioner'),
            ('Audio Systems', 'Audio System'),
        ]:
            cat, _ = Category.objects.get_or_create(name=name)
            if options['products']:
                Product.objects.get_or_create(
                    category=cat, name=product, demo=True,
                    defaults={'description': 'Contact our team for available models and prices.', 'published': True},
                )