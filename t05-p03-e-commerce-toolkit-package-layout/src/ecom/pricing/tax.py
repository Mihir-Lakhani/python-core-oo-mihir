"""Tax calculations shared by the toolkit."""

from math import isfinite


def gst(amount: float, rate: float = 0.18) -> float:
    """Return GST for a non-negative amount and tax rate."""
    if not isfinite(amount) or amount < 0:
        raise ValueError("Amount must be finite and non-negative")
    if not isfinite(rate) or rate < 0:
        raise ValueError("GST rate must be finite and non-negative")
    return round(amount * rate, 2)
