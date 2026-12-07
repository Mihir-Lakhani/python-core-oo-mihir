from .types import Account, Transaction


def apply_transaction(account: Account, transaction: Transaction) -> None:
    if account.account_id != transaction.account_id:
        raise ValueError("Transaction belongs to another account")
    account.balance += transaction.amount
