"""5.3 - E-Commerce Toolkit Package Layout - Intermediate

Industry scenario:
    An e-commerce platform splits a 2,000-line shared library into a package
    with clear public APIs.

Task:
    Create ecom with pricing (tax.py, discount.py) and inventory (stock.py).
    Use __init__.py to expose calculate_total at the top level.
    Use relative imports inside the package.

Sample input (run from this problem's src folder):
    python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
    python -c "from ecom.pricing.tax import gst; print(gst(1000))"

Sample output:
    1180.0
    180.0

Industry skill learned:
    Package design, public APIs via __init__.py, and relative imports.
"""

from . import calculate_total


def main() -> None:
    """Read item prices and display a discounted, tax-inclusive total."""
    try:
        prices = [float(value) for value in input("Prices (space-separated): ").split()]
        rate_text = input("GST rate [0.18]: ").strip()
        discount_text = input("Discount percentage [0]: ").strip()
        rate = float(rate_text) if rate_text else 0.18
        discount = float(discount_text) if discount_text else 0.0
        print(calculate_total(prices, gst_rate=rate, discount_pct=discount))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
