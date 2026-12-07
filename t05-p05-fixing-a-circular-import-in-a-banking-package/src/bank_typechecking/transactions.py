from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


class Transaction:

    def __init__(self, account: "Account", amount: float) -> None:
        self.account = account
        self.amount = amount


def create_transaction(account: "Account", amount: float) -> Transaction:
    return Transaction(account, amount)
