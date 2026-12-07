"""Stock availability helpers."""


def is_available(stock, sku, quantity=1):
    if quantity <= 0:
        raise ValueError("Requested quantity must be positive")
    return stock.get(sku, 0) >= quantity
