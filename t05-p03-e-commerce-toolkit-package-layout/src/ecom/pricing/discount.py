"""Discount calculations shared by the toolkit."""

from math import isfinite


def apply_discount(amount: float, percent: float = 0.0) -> float:
    """Return the amount after a percentage discount."""
    if not isfinite(amount) or amount < 0:
        raise ValueError("Amount must be finite and non-negative")
    if not isfinite(percent) or not 0 <= percent <= 100:
        raise ValueError("Discount must be between 0 and 100 percent")
    return round(amount * (1 - percent / 100), 2)
