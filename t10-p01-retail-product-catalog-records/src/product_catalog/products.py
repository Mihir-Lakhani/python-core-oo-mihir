"""10.1 · Retail Product Catalog Records · Easy
Industry scenario: A retail catalog service handles thousands of product records. They must
never be modified after loading and must be sortable by price.
Task: Create @dataclass(frozen=True) Product(sku, name, price). Sort a list by price. Show that
assigning to a field raises FrozenInstanceError.
Sample Input:
items = [Product('P3', 'Mouse', 499), Product('P1', 'Keyboard', 1299),
       Product('P2', 'Cable', 99)]
 [p.name for p in sorted(items, key=lambda p: p.price)]
 items[0].price = 1
Sample Output:
['Cable', 'Mouse', 'Keyboard']
 FrozenInstanceError: cannot assign to field 'price'
Industry skill learned: Immutable data transfer objects with almost no boilerplate.
"""

from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Product:
    """An immutable catalog record, sortable by an explicit price key."""

    sku: str
    name: str
    price: float

    def __post_init__(self):
        if not self.sku.strip() or not self.name.strip():
            raise ValueError("SKU and product name are required")
        if self.price < 0:
            raise ValueError("Price must be non-negative")


if __name__ == "__main__":
    try:
        count = int(input("Number of products: "))
        if count < 0:
            raise ValueError("Product count cannot be negative")
        items = []
        for i in range(count):
            sku = input(f"Product {i + 1} SKU: ")
            name = input("Name: ")
            price = float(input("Price: "))
            items.append(Product(sku, name, price))
        print(
            [
                product.name
                for product in sorted(items, key=lambda product: product.price)
            ]
        )
        if items:
            try:
                items[0].price = 1.0  # type: ignore[misc]  # Deliberate frozen-field error.
            except FrozenInstanceError as error:
                print("FrozenInstanceError:", error)
    except ValueError as error:
        print("Invalid input:", error)
