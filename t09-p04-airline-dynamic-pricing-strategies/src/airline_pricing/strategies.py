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
from math import isfinite
from typing import TypedDict


class PricingContext(TypedDict):
    days_to_departure: int
    tier: str


class PricingStrategy(ABC):
    """A strategy decides whether its own pricing rule applies."""

    @abstractmethod
    def apply(self, amount: float, context: PricingContext) -> float:
        raise NotImplementedError


class LastMinute(PricingStrategy):
    def apply(self, amount: float, context: PricingContext) -> float:
        return amount * 1.40 if context["days_to_departure"] <= 7 else amount


class EarlyBird(PricingStrategy):
    def apply(self, amount: float, context: PricingContext) -> float:
        return amount * 0.85 if context["days_to_departure"] > 60 else amount


class Loyalty(PricingStrategy):
    def apply(self, amount: float, context: PricingContext) -> float:
        return amount * 0.95 if context["tier"] == "Gold" else amount


def price(
    base: float, context: PricingContext, strategies: list[PricingStrategy]
) -> float:
    """Apply strategies in caller-supplied order and round only at the end."""
    if not isfinite(base) or base < 0:
        raise ValueError("Base price must be finite and non-negative")
    days = context["days_to_departure"]
    if type(days) is not int or days < 0:
        raise ValueError("Days to departure must be a non-negative integer")
    amount = base
    for strategy in strategies:
        amount = strategy.apply(amount, context)
    return round(amount, 2)


def main() -> None:
    """Read flight context and apply the three workbook strategies."""
    try:
        base = float(input("Base fare: "))
        days = int(input("Days to departure: "))
        tier = input("Loyalty tier (Gold/etc.): ").strip()
        context: PricingContext = {"days_to_departure": days, "tier": tier}
        print(price(base, context, [EarlyBird(), LastMinute(), Loyalty()]))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
