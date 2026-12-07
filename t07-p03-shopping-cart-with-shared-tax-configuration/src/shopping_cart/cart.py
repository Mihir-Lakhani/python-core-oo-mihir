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


class Cart:
    """A cart with independent items and a tax rate shared by all carts."""

    TAX_RATE = 0.18

    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty):
        if not name.strip():
            raise ValueError("Item name is required")
        if price < 0:
            raise ValueError("Price must be non-negative")
        if type(qty) is not int or qty <= 0:
            raise ValueError("Quantity must be a positive integer")
        self.items.append((name, price, qty))

    @classmethod
    def from_items(cls, items):
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value):
        return f"{value:.2f}"

    @property
    def subtotal(self):
        return sum((price * qty for _, price, qty in self.items))

    @property
    def tax(self):
        return round(self.subtotal * self.TAX_RATE, 2)

    @property
    def total(self):
        return round(self.subtotal + self.tax, 2)


if __name__ == "__main__":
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
