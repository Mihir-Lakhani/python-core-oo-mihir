"""3.1 - In-Stock Product Listing - Easy

Industry scenario:
    An e-commerce storefront must show only products that are in stock,
    with names in upper case on the banner.

Task:
    Use a list comprehension to return upper-cased names of products whose
    stock is greater than 0.

Sample input:
    [{'name': 'Laptop', 'stock': 5}, {'name': 'Mouse', 'stock': 12},
     {'name': 'Webcam', 'stock': 0}]

Sample output:
    ['LAPTOP', 'MOUSE']

Industry skill learned:
    Filtering and transforming records the Pythonic way.
"""

from typing import TypedDict


class Product(TypedDict):
    """One product record."""

    name: str
    stock: int


def in_stock_names(products: list[Product]) -> list[str]:
    """Return uppercase names for products with positive stock."""
    return [product["name"].upper() for product in products if product["stock"] > 0]


def main() -> None:
    """Read products and print the in-stock banner names."""
    try:
        count = int(input("Number of products: "))
        if count < 0:
            raise ValueError("Number of products cannot be negative")
        products: list[Product] = []
        for i in range(count):
            name = input(f"Product {i + 1} name: ").strip()
            stock = int(input("Stock: "))
            if not name or stock < 0:
                raise ValueError("A name and non-negative stock are required")
            products.append({"name": name, "stock": stock})
        print(in_stock_names(products))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
