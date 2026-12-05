"""Local Razorpay simulation for the dynamic-import exercise."""

from math import isfinite


def charge(amount: float) -> str:
    """Print and return a simulated charge confirmation."""
    if not isfinite(amount) or amount <= 0:
        raise ValueError("Charge amount must be finite and positive")
    message = f"Charged {amount:g} via razorpay"
    print(message)
    return message
