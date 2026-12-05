"""2.3 - Multi-Warehouse Stock Consolidation - Intermediate

Industry scenario:
    A retailer keeps stock counts per SKU in two warehouses and needs one
    consolidated view plus a reorder alert.

Task:
    Merge two dicts by summing quantities per SKU, then return SKUs at or
    below a reorder level, sorted.

Sample input:
    wh_a = {'SKU1': 10, 'SKU2': 0, 'SKU3': 5}
    wh_b = {'SKU1': 4, 'SKU3': 2, 'SKU4': 9}
    reorder_level = 7

Sample output:
    merged = {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
    low_stock = ['SKU2', 'SKU3']

Industry skill learned:
    Dict merging, dict.get, Counter, and inventory reporting.
"""

def consolidate_stock(
    wh_a: dict[str, int],
    wh_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
    """Combine stock counts and return sorted SKUs needing a reorder."""
    if reorder_level < 0:
        raise ValueError("Reorder level cannot be negative")

    for warehouse in (wh_a, wh_b):
        for quantity in warehouse.values():
            if quantity < 0:
                raise ValueError("Stock quantities cannot be negative")

    merged = wh_a.copy()

    for sku, quantity in wh_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    low_stock = []

    for sku in sorted(merged):
        if merged[sku] <= reorder_level:
            low_stock.append(sku)

    return merged, low_stock


def read_warehouse(name: str) -> dict[str, int]:
    """Read SKU quantities for one warehouse from the user."""
    count = int(input(f"Number of SKU entries in warehouse {name}: "))

    if count < 0:
        raise ValueError("Number of SKU entries cannot be negative")

    stock: dict[str, int] = {}

    for i in range(count):
        sku = input(f"Entry {i + 1} SKU: ").strip()

        if not sku:
            raise ValueError("SKU cannot be empty")

        quantity = int(input("Quantity: "))

        if quantity < 0:
            raise ValueError("Stock quantities cannot be negative")

        # Repeated entries for the same SKU are added together.
        stock[sku] = stock.get(sku, 0) + quantity

    return stock


if __name__ == "__main__":
    try:
        warehouse_a = read_warehouse("A")
        warehouse_b = read_warehouse("B")
        level = int(input("Reorder level: "))

        merged, low_stock = consolidate_stock(warehouse_a, warehouse_b, level)

        print("merged =", merged)
        print("low_stock =", low_stock)

    except ValueError as error:
        print("Invalid input:", error)
