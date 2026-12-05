"""4.4 - Composable Discount Rules Engine - Intermediate

Industry scenario:
    Marketing changes discount campaigns weekly. Engineers do not want a
    new if branch for every campaign.

Task:
    Create rule factories percent_off(pct), flat_off(amount), and
    min_price(floor) that return functions.
    Write apply_discounts(price, rules) that applies the rules in order.

Sample input:
    apply_discounts(2000.0, [percent_off(10), flat_off(100), min_price(500)])
    apply_discounts(550.0, [percent_off(10), flat_off(100), min_price(500)])

Sample output:
    1700.0
    500.0

Industry skill learned:
    First-class functions, closures, and rule pipelines.
"""

from collections.abc import Callable
from math import isfinite

DiscountRule = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    """Create a function that removes the specified percentage."""
    if not isfinite(pct) or not 0 <= pct <= 100:
        raise ValueError("Discount percentage must be between 0 and 100")

    def discount(price: float) -> float:
        return price * (1 - pct / 100)

    return discount


def flat_off(amount: float) -> DiscountRule:
    """Create a function that subtracts a fixed amount."""
    if not isfinite(amount) or amount < 0:
        raise ValueError("Flat discount must be finite and non-negative")

    def discount(price: float) -> float:
        return price - amount

    return discount


def min_price(floor: float) -> DiscountRule:
    """Create a function that prevents the final price falling below a floor."""
    if not isfinite(floor) or floor < 0:
        raise ValueError("Price floor must be finite and non-negative")

    def enforce_floor(price: float) -> float:
        return max(price, floor)

    return enforce_floor


def apply_discounts(price: float, rules: list[DiscountRule]) -> float:
    """Apply the supplied rule functions in their original order."""
    if not isfinite(price) or price < 0:
        raise ValueError("Starting price must be finite and non-negative")
    for rule in rules:
        price = rule(price)
    return price


def main() -> None:
    """Read a price and an ordered list of discount rules."""
    try:
        price = float(input("Starting price: "))
        count = int(input("Number of rules: "))
        if count < 0:
            raise ValueError("Rule count cannot be negative")
        rules: list[DiscountRule] = []
        for i in range(count):
            kind = input(f"Rule {i + 1} (percent/flat/floor): ").strip().lower()
            value = float(input("Rule value: "))
            if kind == "percent":
                rules.append(percent_off(value))
            elif kind == "flat":
                rules.append(flat_off(value))
            elif kind == "floor":
                rules.append(min_price(value))
            else:
                raise ValueError("Unknown rule: " + kind)
        print(apply_discounts(price, rules))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
