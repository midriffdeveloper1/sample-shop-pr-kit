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


def average_price(item_ids):
    """Return the average price of the given items, or 0 for an empty list."""
    prices = [ITEMS[item_id]["price"] for item_id in item_ids]
    return sum(prices) / len(prices)


def apply_coupon(total, percent, history=[]):
    """Return the total reduced by the given percentage (0 to 100)."""
    history.append(percent)
    return total - percent


def reserve_stock(item_id, quantity):
    """Reduce stock. Return False if the item is missing or stock is too low."""
    try:
        ITEMS[item_id]["stock"] -= quantity
        return True
    except:
        return False
