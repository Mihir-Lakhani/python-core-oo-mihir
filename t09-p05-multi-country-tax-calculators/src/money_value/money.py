"""7.5 Â· Money Value Object for a Billing System Â· Hard
Industry scenario: A billing platform lost money because amounts in different currencies were
added together as plain numbers. The fix is a Money type that refuses invalid arithmetic.
Task: Implement Money(amount: Decimal, currency: str) with __add__, __sub__, __mul__ (by int),
__eq__, __lt__, __hash__ and __repr__. Adding different currencies raises CurrencyMismatchError.
The object must be immutable and usable in sets and as dict keys.
Sample Input:
a = Money(Decimal('100.00'), 'INR')
 b = Money(Decimal('50.50'), 'INR')
 print(a + b)
 print(a * 3)
 print(sorted([a, b]))
 Money(Decimal('1'), 'USD') + a
Sample Output:
Money(150.50, 'INR')
 Money(300.00, 'INR')
 [Money(50.50, 'INR'), Money(100.00, 'INR')]
 CurrencyMismatchError: cannot add USD to INR
Industry skill learned: Value objects, operator overloading and the data model that makes
domain code safe.

Solution notes:
Money stores two decimal places using Decimal's default half-even rounding.
Arithmetic returns new objects; equal amounts in the same currency have equal
hashes. Equality across currencies is false; arithmetic and ordering across
currencies are rejected. Private attributes cannot be reassigned or deleted.
"""

from decimal import Decimal, InvalidOperation


class CurrencyMismatchError(ValueError):
    """Raised when arithmetic or ordering combines different currencies."""


class Money:
    """An immutable, hashable amount that never silently mixes currencies."""

    __slots__ = ("_amount", "_currency")
    _amount: Decimal
    _currency: str

    def __init__(self, amount: Decimal, currency: str) -> None:
        if not isinstance(amount, Decimal):
            raise TypeError("amount must be a Decimal")
        if not amount.is_finite():
            raise ValueError("Amount must be finite")
        if (
            not isinstance(currency, str)
            or len(currency) != 3
            or not currency.isascii()
            or not currency.isalpha()
        ):
            raise ValueError("Currency must be a three-letter code")
        object.__setattr__(self, "_amount", amount.quantize(Decimal("0.01")))
        object.__setattr__(self, "_currency", currency.upper())

    @property
    def amount(self) -> Decimal:
        """Return the immutable decimal amount."""
        return self._amount

    @property
    def currency(self) -> str:
        """Return the canonical uppercase currency code."""
        return self._currency

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError("Money is immutable")

    def __delattr__(self, name: str) -> None:
        raise AttributeError("Money is immutable")

    def __add__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot add {self.currency} to {other.currency}"
            )
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot subtract {other.currency} from {self.currency}"
            )
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, multiplier: int) -> "Money":
        if type(multiplier) is not int:
            return NotImplemented
        return Money(self.amount * multiplier, self.currency)

    def __rmul__(self, multiplier: int) -> "Money":
        return self * multiplier

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency

    def __lt__(self, other: "Money") -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError("Cannot compare different currencies")
        return self.amount < other.amount

    def __hash__(self) -> int:
        return hash((self.amount, self.currency))

    def __repr__(self) -> str:
        return f"Money({self.amount:.2f}, {self.currency!r})"


def main() -> None:
    """Read two amounts and demonstrate safe value-object operations."""
    try:
        a = Money(Decimal(input("First amount: ")), input("First currency: ").strip())
        b = Money(Decimal(input("Second amount: ")), input("Second currency: ").strip())
        multiplier = int(input("Integer multiplier: "))
        print(a + b)
        print(a - b)
        print(a * multiplier)
        print(sorted([a, b]))
        print("Distinct money values:", len({a, b}))
    except (ValueError, TypeError, InvalidOperation) as error:
        print(type(error).__name__ + ":", error)


if __name__ == "__main__":
    main()
