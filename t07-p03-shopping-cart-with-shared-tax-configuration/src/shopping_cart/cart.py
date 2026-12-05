"""7.3 · Shopping Cart with Shared Tax Configuration · Intermediate
Industry scenario: A retailer applies one GST rate to all carts. When the government changes
the rate, it must be changed in one place only.
Task: Create Cart with a class attribute TAX_RATE = 0.18, instance list of items, add_item(name,
price, qty), a @classmethod from_items(items) constructor and a @staticmethod format_money(value).
Provide subtotal, tax and total as properties.
Sample Input:
cart = Cart.from_items([('Pen', 10, 5), ('Notebook', 50, 2)])
 print(cart.subtotal, cart.tax, cart.total)
Sample Output:
150 27.0 177.0
Industry skill learned: Class vs instance attributes, @classmethod factory methods,
@staticmethod and computed properties.
"""

from math import isfinite
from typing import ClassVar, Self


class Cart:
    """A cart with independent items and a tax rate shared by all carts."""

    TAX_RATE: ClassVar[float] = 0.18

    def __init__(self) -> None:
        self.items: list[tuple[str, float, int]] = []

    def add_item(self, name: str, price: float, qty: int) -> None:
        """Append one validated product line."""
        if not name.strip():
            raise ValueError("Item name is required")
        if not isfinite(price) or price < 0:
            raise ValueError("Price must be finite and non-negative")
        if type(qty) is not int or qty <= 0:
            raise ValueError("Quantity must be a positive integer")
        self.items.append((name, price, qty))

    @classmethod
    def from_items(cls, items: list[tuple[str, float, int]]) -> Self:
        """Construct a cart by applying the normal item validation."""
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: float) -> str:
        """Display a monetary value with two decimal places."""
        return f"{value:.2f}"

    @property
    def subtotal(self) -> float:
        """Return the price of all item quantities before tax."""
        return sum(price * qty for _, price, qty in self.items)

    @property
    def tax(self) -> float:
        """Calculate tax using the shared class rate."""
        return round(self.subtotal * self.TAX_RATE, 2)

    @property
    def total(self) -> float:
        """Return the subtotal plus tax."""
        return round(self.subtotal + self.tax, 2)


def main() -> None:
    """Read cart lines and print subtotal, tax, and total."""
    try:
        count = int(input("Number of items: "))
        if count < 0:
            raise ValueError("Item count cannot be negative")
        items = []
        for i in range(count):
            name = input(f"Item {i + 1} name: ")
            price = float(input("Unit price: "))
            qty = int(input("Quantity: "))
            items.append((name, price, qty))
        cart = Cart.from_items(items)
        print(cart.subtotal, cart.tax, cart.total)
        print("Total payable:", Cart.format_money(cart.total))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
