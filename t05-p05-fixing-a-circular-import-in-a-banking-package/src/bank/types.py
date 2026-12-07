class Account:

    def __init__(self, account_id, balance=0.0):
        self.account_id = account_id
        self.balance = balance


class Transaction:

    def __init__(self, account_id, amount):
        self.account_id = account_id
        self.amount = amount
