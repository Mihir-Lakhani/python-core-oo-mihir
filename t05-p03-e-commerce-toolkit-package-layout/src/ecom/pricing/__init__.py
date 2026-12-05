"""Combine discount and tax functions using relative imports."""

from math import isfinite

from .discount import apply_discount
from .tax import gst


def calculate_total(
    prices: list[float],
    gst_rate: float = 0.18,
    discount_pct: float = 0.0,
) -> float:
    """Apply a percentage discount to the subtotal, then add GST."""
    if any(not isfinite(price) or price < 0 for price in prices):
        raise ValueError("Prices must be finite and non-negative")
    subtotal = apply_discount(sum(prices), discount_pct)
    return round(subtotal + gst(subtotal, gst_rate), 2)
