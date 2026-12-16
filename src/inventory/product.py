class Product:
    """Base class representing a product."""

    def __init__(self, product_id, name, price, quantity):
        self.__product_id = product_id
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    @property
    def product_id(self):
        return self.__product_id

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @property
    def quantity(self):
        return self.__quantity

    def update_quantity(self, quantity):
        self.__quantity = quantity

    def get_category(self):
        return "General"

    def display_details(self):
        return (
            f"ID: {self.__product_id}, "
            f"Name: {self.__name}, "
            f"Price: {self.__price}, "
            f"Quantity: {self.__quantity}, "
            f"Category: {self.get_category()}"
        )