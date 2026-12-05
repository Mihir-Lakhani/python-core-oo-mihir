"""Shared types; this module does not import either business module."""

from dataclasses import dataclass


@dataclass
class Account:
    """A bank account in the import-structure demonstration."""

    account_id: str
    balance: float = 0.0


@dataclass(frozen=True)
class Transaction:
    """A signed balance change for one account."""

    account_id: str
    amount: float
