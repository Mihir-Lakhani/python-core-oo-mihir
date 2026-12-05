"""Alternative fix: import the transaction class only during type checking."""

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


@dataclass
class Account:
    """An account whose Transaction dependency is annotation-only."""

    account_id: str
    balance: float = 0.0

    def apply_transaction(self, transaction: "Transaction") -> None:
        """Apply a transaction that belongs to this account object."""
        if transaction.account is not self:
            raise ValueError("Transaction belongs to another account")
        self.balance += transaction.amount
