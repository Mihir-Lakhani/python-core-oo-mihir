from .types import Account, Transaction


def create_transaction(account: Account, amount: float) -> Transaction:
    return Transaction(account.account_id, amount)
