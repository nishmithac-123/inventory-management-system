from .product import Product


class ClothingProduct(Product):
    """Represents a clothing product."""

    def __init__(self, product_id, name, price, quantity, size):
        super().__init__(product_id, name, price, quantity)
        self.size = size

    def get_category(self):
        return "Clothing"

    def display_details(self):
        return (
            f"{super().display_details()}, "
            f"Size: {self.size}"
        )