"""The thing under test: two small functions over the coffee-order data."""


def is_large(order):
    return order["size"] == "large"


def total_sugar(orders):
    return sum(o["sugar"] for o in orders)


def discount(order):
    """Large orders get 10% off."""
    if is_large(order):
        return order["price"] * 0.9
    return order["price"]
