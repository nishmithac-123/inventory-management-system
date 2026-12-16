import pytest

from inventory.product import Product
from inventory.electronic_product import ElectronicProduct
from inventory.clothing_product import ClothingProduct


def test_create_product():
    product = Product("P101", "Book", 200, 5)

    assert product.product_id == "P101"
    assert product.name == "Book"
    assert product.price == 200
    assert product.quantity == 5


def test_product_category():
    product = Product("P101", "Book", 200, 5)

    assert product.get_category() == "General"


def test_electronic_product():
    product = ElectronicProduct("E101", "Laptop", 50000, 10, 2)

    assert product.get_category() == "Electronics"
    assert product.warranty_years == 2


def test_clothing_product():
    product = ClothingProduct("C101", "Shirt", 800, 15, "M")

    assert product.get_category() == "Clothing"
    assert product.size == "M"


def test_display_details():
    product = Product("P101", "Book", 200, 5)

    assert "Book" in product.display_details()


def test_update_quantity():
    product = Product("P101", "Book", 200, 5)
    product.update_quantity(10)

    assert product.quantity == 10