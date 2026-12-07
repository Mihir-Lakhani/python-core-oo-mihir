"""9.4 · Airline Dynamic Pricing Strategies · Hard
Industry scenario: An airline adjusts fares with several rules at once: last-minute surcharge,
early-bird discount, festival season markup and loyalty-tier discount. Business teams add or
retire rules every month.
Task: Implement a PricingStrategy interface and strategies LastMinute (plus 40 percent when
departure is within 7 days), EarlyBird (minus 15 percent when more than 60 days away), Loyalty
(Gold minus 5 percent). price(base, context, strategies) applies applicable strategies in order.
Sample Input:
price(5000, context={'days_to_departure': 3, 'tier': 'Gold'},
    strategies=[EarlyBird(), LastMinute(), Loyalty()])
Sample Output:
"""

from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    """A strategy decides whether its own pricing rule applies."""

    @abstractmethod
    def apply(self, amount, context):
        raise NotImplementedError


class LastMinute(PricingStrategy):

    def apply(self, amount, context):
        return amount * 1.4 if context["days_to_departure"] <= 7 else amount


class EarlyBird(PricingStrategy):

    def apply(self, amount, context):
        return amount * 0.85 if context["days_to_departure"] > 60 else amount


class Loyalty(PricingStrategy):

    def apply(self, amount, context):
        return amount * 0.95 if context["tier"] == "Gold" else amount


def price(base, context, strategies):
    if base < 0:
        raise ValueError("Base price must be non-negative")
    days = context["days_to_departure"]
    if type(days) is not int or days < 0:
        raise ValueError("Days to departure must be a non-negative integer")
    amount = base
    for strategy in strategies:
        amount = strategy.apply(amount, context)
    return round(amount, 2)


if __name__ == "__main__":
    try:
        base = float(input("Base fare: "))
        days = int(input("Days to departure: "))
        tier = input("Loyalty tier (Gold/etc.): ").strip()
        context = {"days_to_departure": days, "tier": tier}
        print(price(base, context, [EarlyBird(), LastMinute(), Loyalty()]))
    except ValueError as error:
        print("Invalid input:", error)
