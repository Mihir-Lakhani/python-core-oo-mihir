from .accounts import Account


class Transaction:

    def __init__(self, account: Account):
        self.account = account
