"""1.3 - Normalizing Vendor Price Feeds - Intermediate

Industry scenario:
    A marketplace ingests prices from many vendors. One sends integers, one
    floats, one strings with commas and spaces, and some send nothing.
    Dynamic typing hides the mess until the checkout crashes.

Task:
    Write a function with this signature:
        normalize_price(value: int | float | str | None) -> Decimal | None

    Strip spaces and commas.
    Return a Decimal with two decimal places.
    Return None for None.
    Raise TypeError for anything else (for example, a list).

Sample input:
    [499, 499.5, '1,299.00', ' 79 ', None]

Sample output:
    [Decimal('499.00'), Decimal('499.50'), Decimal('1299.00'),
     Decimal('79.00'), None]

Industry skill learned:
    Defensive handling of untyped external data and why money uses Decimal.
"""

from decimal import Decimal


def normalize_price(value: int | float | str | None) -> Decimal | None:
    if value is None:
        return None

    if type(value) not in (int, float, str):
        raise TypeError("Invalid price type")

    text = str(value)
    text = text.replace(" ", "")
    text = text.replace(",", "")

    price = Decimal(text)
    return price.quantize(Decimal("0.01"))


prices = [499, 499.5, "1,299.00", " 79 ", None]
result = [normalize_price(price) for price in prices]

print(result)