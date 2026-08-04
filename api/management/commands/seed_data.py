from django.core.management.base import BaseCommand
from api.models import Category, Product

CATALOG = {
    "Headlights": [
        ("Prado 2022 LED Headlight", 285000, "Toyota Land Cruiser Prado 2018-2023", True, 4.8),
        ("Lexus GX460 LED Headlight", 342000, "Lexus GX460 2014-2021", False, 4.8),
    ],
    "Rear Lights": [
        ("RX350 Rear Light Cluster", 210000, "Lexus RX350 2016-2022", True, 4.6),
        ("Hilux Rear Combination Light", 138000, "Toyota Hilux 2016-2023", True, 4.7),
    ],
    "Bumpers": [
        ("Land Cruiser Front Bumper", 465000, "Toyota Land Cruiser 200 Series", False, 4.9),
    ],
    "Side Mirrors": [
        ("Camry Power Side Mirror", 95000, "Toyota Camry 2015-2020", True, 4.5),
    ],
    "Conversion Kits": [
        ("Prado Facelift Conversion Kit", 620000, "Prado 2010-2017 to 2021 look", True, 4.9),
    ],
    "Accessories": [
        ("Lexus Fog Lamp Set", 78000, "Lexus RX / ES Series", True, 4.4),
    ],
}


class Command(BaseCommand):
    help = "Seeds sample categories and products for local testing."

    def handle(self, *args, **options):
        for category_name, products in CATALOG.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, price, fit, in_stock, rating in products:
                Product.objects.get_or_create(
                    name=name,
                    defaults={
                        "price": price,
                        "fit": fit,
                        "in_stock": in_stock,
                        "rating": rating,
                        "category": category,
                    },
                )
        self.stdout.write(self.style.SUCCESS("Seeded categories and products."))
