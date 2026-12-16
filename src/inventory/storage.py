import json
import csv
from pathlib import Path


class InventoryStorage:
    """Handles JSON and CSV data storage."""

    def save_json(self, products, filename):
        data = []

        for product in products:
            data.append({
                "product_id": product.product_id,
                "name": product.name,
                "price": product.price,
                "quantity": product.quantity,
                "category": product.get_category()
            })

        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_json(self, filename):
        path = Path(filename)

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def save_csv(self, products, filename):
        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", newline="", encoding="utf-8") as file:
            fieldnames = [
                "product_id", "name", "price", "quantity", "category"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for product in products:
                writer.writerow({
                    "product_id": product.product_id,
                    "name": product.name,
                    "price": product.price,
                    "quantity": product.quantity,
                    "category": product.get_category()
                })

    def load_csv(self, filename):
        path = Path(filename)

        with path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)