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


def percent_off(pct):
    """Return a function that applies a percentage discount."""
    if not 0 <= pct <= 100:
        raise ValueError("Discount percentage must be between 0 and 100")

    def discount(price):
        return price - price * pct / 100

    return discount


def flat_off(amount):
    """Return a function that subtracts a fixed amount."""
    if amount < 0:
        raise ValueError("Flat discount cannot be negative")

    def discount(price):
        return price - amount

    return discount


def min_price(floor):
    """Return a function that keeps the price at or above the floor."""
    if floor < 0:
        raise ValueError("Minimum price cannot be negative")

    def keep_minimum(price):
        return max(price, floor)

    return keep_minimum


def apply_discounts(price, rules):
    """Apply each rule in the supplied order."""
    if price < 0:
        raise ValueError("Starting price cannot be negative")

    for rule in rules:
        price = rule(price)

    return price


if __name__ == "__main__":
    try:
        price = float(input("Starting price: "))
        count = int(input("Number of rules: "))
        if count < 0:
            raise ValueError("Rule count cannot be negative")
        rules = []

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
