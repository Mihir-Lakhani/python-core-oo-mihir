"""Discount calculations shared by the toolkit."""


def apply_discount(amount, percent=0.0):
    if amount < 0:
        raise ValueError("Amount must be non-negative")
    if not 0 <= percent <= 100:
        raise ValueError("Discount must be between 0 and 100 percent")
    return round(amount * (1 - percent / 100), 2)
