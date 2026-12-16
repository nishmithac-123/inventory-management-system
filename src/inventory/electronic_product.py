from .product import Product


class ElectronicProduct(Product):
    """Represents an electronic product."""

    def __init__(self, product_id, name, price, quantity, warranty_years):
        super().__init__(product_id, name, price, quantity)
        self.warranty_years = warranty_years

    def get_category(self):
        return "Electronics"

    def display_details(self):
        return (
            f"{super().display_details()}, "
            f"Warranty: {self.warranty_years} years"
        )