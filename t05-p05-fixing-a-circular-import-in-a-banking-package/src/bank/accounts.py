"""Account operations depend on shared types instead of transactions.py."""

from .types import Account, Transaction


def apply_transaction(account: Account, transaction: Transaction) -> None:
    """Apply a transaction to its matching account."""
    if account.account_id != transaction.account_id:
        raise ValueError("Transaction belongs to another account")
    account.balance += transaction.amount
