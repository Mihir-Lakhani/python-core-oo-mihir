"""Stock availability helpers."""


def is_available(stock: dict[str, int], sku: str, quantity: int = 1) -> bool:
    """Return whether the requested quantity is available for an SKU."""
    if quantity <= 0:
        raise ValueError("Requested quantity must be positive")
    return stock.get(sku, 0) >= quantity
