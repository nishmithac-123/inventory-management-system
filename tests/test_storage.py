import json
import csv

from inventory.product import Product
from inventory.storage import InventoryStorage


def test_save_and_load_json(tmp_path):
    storage = InventoryStorage()
    product = Product("P101", "Book", 200, 10)

    file_path = tmp_path / "inventory.json"

    storage.save_json([product], file_path)
    data = storage.load_json(file_path)

    assert data[0]["product_id"] == "P101"
    assert data[0]["name"] == "Book"
    assert data[0]["price"] == 200
    assert data[0]["quantity"] == 10


def test_save_and_load_csv(tmp_path):
    storage = InventoryStorage()
    product = Product("P101", "Book", 200, 10)

    file_path = tmp_path / "inventory.csv"

    storage.save_csv([product], file_path)
    data = storage.load_csv(file_path)

    assert data[0]["product_id"] == "P101"
    assert data[0]["name"] == "Book"
    assert data[0]["quantity"] == "10"


def test_json_file_contains_list(tmp_path):
    storage = InventoryStorage()
    product = Product("P101", "Book", 200, 10)

    file_path = tmp_path / "inventory.json"

    storage.save_json([product], file_path)

    with open(file_path, encoding="utf-8") as file:
        data = json.load(file)

    assert isinstance(data, list)
    assert len(data) == 1


def test_csv_file_contains_product(tmp_path):
    storage = InventoryStorage()
    product = Product("P101", "Book", 200, 10)

    file_path = tmp_path / "inventory.csv"

    storage.save_csv([product], file_path)

    with open(file_path, newline="", encoding="utf-8") as file:
        data = list(csv.DictReader(file))

    assert len(data) == 1
    assert data[0]["name"] == "Book"