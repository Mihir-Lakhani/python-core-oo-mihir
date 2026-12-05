"""Transaction creation depends on shared types instead of accounts.py."""

from .types import Account, Transaction


def create_transaction(account: Account, amount: float) -> Transaction:
    """Create a balance change for the supplied account."""
    return Transaction(account.account_id, amount)
