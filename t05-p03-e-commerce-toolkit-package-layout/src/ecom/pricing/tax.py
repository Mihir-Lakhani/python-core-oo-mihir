"""Tax calculations shared by the toolkit."""


def gst(amount, rate=0.18):
    if amount < 0:
        raise ValueError("Amount must be non-negative")
    if rate < 0:
        raise ValueError("GST rate must be non-negative")
    return round(amount * rate, 2)
