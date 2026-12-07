"""1"""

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
