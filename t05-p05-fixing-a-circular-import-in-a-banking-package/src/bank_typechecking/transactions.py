"""Alternative fix: Account is imported only for static type checking."""

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


@dataclass(frozen=True)
class Transaction:
    """A transaction referencing an account through a forward annotation."""

    account: "Account"
    amount: float


def create_transaction(account: "Account", amount: float) -> Transaction:
    """Create a transaction without importing accounts.py at runtime."""
    return Transaction(account, amount)
