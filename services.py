"""Business logic. Standard library only, so generated tests can run in the sandbox."""

ITEMS = {
    1: {"name": "Coffee beans", "price": 450.0, "stock": 20},
    2: {"name": "French press", "price": 1200.0, "stock": 5},
}


def get_item(item_id):
    """Return the item with this id, or None if it does not exist."""
    return ITEMS.get(item_id)


def order_total(price, quantity):
    """Return price times quantity. Quantity must be positive."""
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    return price * quantity
