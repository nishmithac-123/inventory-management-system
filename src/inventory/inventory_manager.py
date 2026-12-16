from .exceptions import (
    ProductNotFoundError,
    DuplicateProductError,
    InvalidProductError,
    InsufficientStockError
)


class InventoryManager:
    """Manages products and their stock."""

    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if not product.product_id:
            raise InvalidProductError("Product ID cannot be empty.")

        if product.price <= 0:
            raise InvalidProductError("Price must be greater than zero.")

        if product.quantity < 0:
            raise InvalidProductError("Quantity cannot be negative.")

        if product.product_id in self.products:
            raise DuplicateProductError("Product ID already exists.")

        self.products[product.product_id] = product

    def view_products(self):
        return list(self.products.values())

    def get_product(self, product_id):
        if product_id not in self.products:
            raise ProductNotFoundError("Product not found.")

        return self.products[product_id]

    def remove_product(self, product_id):
        if product_id not in self.products:
            raise ProductNotFoundError("Product not found.")

        del self.products[product_id]

    def update_stock(self, product_id, quantity):
        product = self.get_product(product_id)

        if quantity < 0:
            raise InvalidProductError("Quantity cannot be negative.")

        product.update_quantity(quantity)

    def sell_product(self, product_id, quantity):
        product = self.get_product(product_id)

        if quantity <= 0:
            raise InvalidProductError("Selling quantity must be positive.")

        if quantity > product.quantity:
            raise InsufficientStockError("Not enough stock available.")

        product.update_quantity(product.quantity - quantity)