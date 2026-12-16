import pytest

from inventory.product import Product
from inventory.inventory_manager import InventoryManager
from inventory.exceptions import (
    ProductNotFoundError,
    DuplicateProductError,
    InvalidProductError,
    InsufficientStockError
)


def test_add_product():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)

    assert inventory.get_product("P101") == product


def test_duplicate_product():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)

    with pytest.raises(DuplicateProductError):
        inventory.add_product(product)


def test_get_missing_product():
    inventory = InventoryManager()

    with pytest.raises(ProductNotFoundError):
        inventory.get_product("P999")


def test_remove_product():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)
    inventory.remove_product("P101")

    assert inventory.view_products() == []


def test_update_stock():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)
    inventory.update_stock("P101", 20)

    assert inventory.get_product("P101").quantity == 20


def test_sell_product():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)
    inventory.sell_product("P101", 3)

    assert inventory.get_product("P101").quantity == 7


def test_insufficient_stock():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 2)

    inventory.add_product(product)

    with pytest.raises(InsufficientStockError):
        inventory.sell_product("P101", 5)


def test_invalid_price():
    inventory = InventoryManager()
    product = Product("P101", "Book", -200, 10)

    with pytest.raises(InvalidProductError):
        inventory.add_product(product)


def test_negative_quantity():
    inventory = InventoryManager()
    product = Product("P101", "Book", 200, 10)

    inventory.add_product(product)

    with pytest.raises(InvalidProductError):
        inventory.update_stock("P101", -5)