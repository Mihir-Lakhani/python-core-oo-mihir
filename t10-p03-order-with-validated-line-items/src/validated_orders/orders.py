"""1"""

from dataclasses import dataclass, field
from math import isfinite


@dataclass(frozen=True)
class LineItem:
    """Validate an immutable order line as soon as it is constructed."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        if not self.sku.strip():
            raise ValueError("SKU is required")
        if type(self.qty) is not int or self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if not isfinite(self.unit_price) or self.unit_price < 0:
            raise ValueError(
                f"unit_price must be finite and non-negative for sku {self.sku}"
            )


@dataclass
class Order:
    """An order computes its total from its current validated line items."""

    order_id: str
    items: list[LineItem] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.order_id.strip():
            raise ValueError("Order ID is required")
        if not all(isinstance(item, LineItem) for item in self.items):
            raise ValueError("Every order item must be a LineItem")
        self.items = list(self.items)

    @property
    def total(self) -> float:
        """Calculate quantity times unit price without storing a stale total."""
        return round(sum(item.qty * item.unit_price for item in self.items), 2)


def main() -> None:
    """Read and validate order lines before calculating the total."""
    try:
        order_id = input("Order ID: ")
        count = int(input("Number of line items: "))
        if count < 0:
            raise ValueError("Line-item count cannot be negative")
        items = []
        for i in range(count):
            sku = input(f"Line {i + 1} SKU: ")
            qty = int(input("Quantity: "))
            price = float(input("Unit price: "))
            items.append(LineItem(sku, qty, price))
        print(Order(order_id, items).total)
    except ValueError as error:
        print("ValueError:", error)


if __name__ == "__main__":
    main()
