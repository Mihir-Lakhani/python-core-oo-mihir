"""9.5 · Multi-Country Tax Calculators · Hard
Industry scenario: A global SaaS company charges GST (18 percent) in India, VAT (5
percent) in the UAE and state sales tax in the US (California 7.25 percent). A new country is
added every few months.
Task: Create TaxPolicy implementations and a registry decorator @register('IN'). Write
tax_for(region, amount: Money) -> Money using your Money class from 7.5. Unknown regions raise
UnknownRegionError.
Sample Input:
tax_for('IN', Money(Decimal('1000'), 'INR'))
 tax_for('AE', Money(Decimal('1000'), 'AED'))
 tax_for('US-CA', Money(Decimal('1000'), 'USD'))
Sample Output:
Money(180.00, 'INR')
 Money(50.00, 'AED')
 Money(72.50, 'USD')
Industry skill learned: Polymorphism with registries, which lets you add countries without
touching existing code.

Solution notes:
The money_value module is the unchanged Money implementation from Q7.5,
included here so this independently based feature branch is runnable.
Tax is returned in the original currency. A region/currency mismatch is an
error rather than an implicit conversion. Registry decorators add policies
without editing tax_for.
The registry stores policy objects. Each country's tax() directly checks its
currency and calculates its tax.
"""

from abc import ABC, abstractmethod
from decimal import Decimal, InvalidOperation

from money_value.money import CurrencyMismatchError, Money


class UnknownRegionError(ValueError):
    """Raised when no tax policy is registered for a region."""


class TaxPolicy(ABC):
    """Polymorphic interface for calculating tax in a region."""

    @abstractmethod
    def tax(self, amount):
        pass


POLICIES: dict = {}


def register(region):
    region = region.upper()
    if not region:
        raise ValueError("Region cannot be empty")

    def decorator(policy_class):
        if region in POLICIES:
            raise ValueError("Region already registered: " + region)
        POLICIES[region] = policy_class()
        return policy_class

    return decorator


@register("IN")
class IndiaTax(TaxPolicy):

    def tax(self, amount):
        if amount.currency != "INR":
            raise CurrencyMismatchError("India tax requires INR")
        return Money(amount.amount * Decimal("0.18"), "INR")


@register("AE")
class UaeTax(TaxPolicy):

    def tax(self, amount):
        if amount.currency != "AED":
            raise CurrencyMismatchError("UAE tax requires AED")
        return Money(amount.amount * Decimal("0.05"), "AED")


@register("US-CA")
class CaliforniaTax(TaxPolicy):

    def tax(self, amount):
        if amount.currency != "USD":
            raise CurrencyMismatchError("California tax requires USD")
        return Money(amount.amount * Decimal("0.0725"), "USD")


def tax_for(region, amount: Money) -> Money:
    key = region.upper()
    if key not in POLICIES:
        raise UnknownRegionError("Unknown tax region: " + region)
    policy = POLICIES[key]
    return policy.tax(amount)


if __name__ == "__main__":
    try:
        region = input("Region (IN/AE/US-CA): ").strip()
        amount = Decimal(input("Amount: "))
        currency = input("Currency: ").strip()
        print(tax_for(region, Money(amount, currency)))
    except (ValueError, TypeError, InvalidOperation) as error:
        print(type(error).__name__ + ":", error)
