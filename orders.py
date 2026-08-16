"""The thing under test: two small functions over the coffee-order data."""


def is_large(order):
    return order["size"] == "large"


def total_sugar(orders):
    return sum(o["sugar"] for o in orders)
