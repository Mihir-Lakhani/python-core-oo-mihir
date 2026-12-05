"""1"""

from dataclasses import FrozenInstanceError, dataclass
from math import isfinite


@dataclass(frozen=True)
class Product:
    """An immutable catalog record, sortable by an explicit price key."""

    sku: str
    name: str
    price: float

    def __post_init__(self) -> None:
        if not self.sku.strip() or not self.name.strip():
            raise ValueError("SKU and product name are required")
        if not isfinite(self.price) or self.price < 0:
            raise ValueError("Price must be finite and non-negative")


def main() -> None:
    """Read products, sort by price, and demonstrate frozen fields."""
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
                # Intentional invalid assignment required by the exercise.
                items[0].price = 1.0  # type: ignore[misc]
            except FrozenInstanceError as error:
                print("FrozenInstanceError:", error)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
