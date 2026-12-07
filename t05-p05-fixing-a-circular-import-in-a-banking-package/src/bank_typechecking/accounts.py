from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


class Account:

    def __init__(self, account_id, balance=0.0):
        self.account_id = account_id
        self.balance = balance

    def apply_transaction(self, transaction: "Transaction") -> None:
        if transaction.account is not self:
            raise ValueError("Transaction belongs to another account")
        self.balance += transaction.amount
