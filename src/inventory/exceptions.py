class InventoryError(Exception):
    """Base exception for inventory-related errors."""
    pass


class ProductNotFoundError(InventoryError):
    """Raised when a product is not found."""
    pass


class DuplicateProductError(InventoryError):
    """Raised when a product ID already exists."""
    pass


class InvalidProductError(InventoryError):
    """Raised when product details are invalid."""
    pass


class InsufficientStockError(InventoryError):
    """Raised when requested stock is unavailable."""
    pass