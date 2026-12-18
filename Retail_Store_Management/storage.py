
"""Save and load product data from the CSV file."""

import csv
from pathlib import Path

from product import Product


# Locate the data folder outside the application folder.
DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"
PRODUCTS_FILE = DATA_FOLDER / "products.csv"


def save_products(inventory):
    """Save all inventory products to a CSV file."""

    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    with open(
        PRODUCTS_FILE, "w", newline="", encoding="utf-8"
    ) as file:

        fieldnames = [
            "product_id",
            "name",
            "price",
            "quantity"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for product in inventory.products.values():
            writer.writerow({
                "product_id": product.product_id,
                "name": product.name,
                "price": product.price,
                "quantity": product.quantity
            })


def load_products(inventory):
    """Load saved products from the CSV file."""

    if not PRODUCTS_FILE.exists():
        return

    with open(
        PRODUCTS_FILE, "r", newline="", encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            try:
                product = Product(
                    row["product_id"],
                    row["name"],
                    float(row["price"]),
                    int(row["quantity"])
                )

                inventory.add_product(product)

            except (ValueError, KeyError):
                print("Warning: A product record could not be loaded.")
