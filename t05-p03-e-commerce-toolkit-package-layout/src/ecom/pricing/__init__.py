"""Combine discount and tax functions using relative imports."""

from .discount import apply_discount
from .tax import gst


def calculate_total(prices, gst_rate=0.18, discount_pct=0.0):
    if any(price < 0 for price in prices):
        raise ValueError("Prices must be non-negative")
    subtotal = apply_discount(sum(prices), discount_pct)
    return round(subtotal + gst(subtotal, gst_rate), 2)
