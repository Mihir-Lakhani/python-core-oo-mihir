"""10.3 · Order with Validated Line Items · Intermediate
Industry scenario: An order service must reject impossible data, such as zero quantities,
before it reaches the payment system.
Task: Create LineItem(sku, qty, unit_price) and Order(order_id, items) dataclasses. __post_init__
validates that qty is positive and the price is not negative. Order.total is a computed property.
Sample Input:
Order('O1', [LineItem('P1', 2, 499.0), LineItem('P2', 1, 150.0)]).total
 Order('O2', [LineItem('P2', 0, 150.0)])
Sample Output:
1148.0
 ValueError: qty must be positive for sku P2
Industry skill learned: Validation in __post_init__ so invalid objects cannot exist.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class LineItem:
    """Validate an immutable order line as soon as it is constructed."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self):
        if not self.sku.strip():
            raise ValueError("SKU is required")
        if type(self.qty) is not int or self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if self.unit_price < 0:
            raise ValueError(f"unit_price must be non-negative for sku {self.sku}")


@dataclass
class Order:
    """An order computes its total from its current validated line items."""

    order_id: str
    items: list[LineItem] = field(default_factory=list)

    def __post_init__(self):
        if not self.order_id.strip():
            raise ValueError("Order ID is required")
        if not all(isinstance(item, LineItem) for item in self.items):
            raise ValueError("Every order item must be a LineItem")
        self.items = list(self.items)

    @property
    def total(self):
        return round(sum(item.qty * item.unit_price for item in self.items), 2)


if __name__ == "__main__":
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
