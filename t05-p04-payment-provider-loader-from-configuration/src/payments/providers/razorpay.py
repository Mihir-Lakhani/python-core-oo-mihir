"""Local Razorpay simulation for the dynamic-import exercise."""


def charge(amount):
    if amount <= 0:
        raise ValueError("Charge amount must be positive")
    message = f"Charged {amount:g} via razorpay"
    print(message)
    return message
