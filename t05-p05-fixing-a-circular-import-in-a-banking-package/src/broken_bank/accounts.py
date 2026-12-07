from .transactions import Transaction


class Account:

    def __init__(self):
        self.transactions: list[Transaction] = []
