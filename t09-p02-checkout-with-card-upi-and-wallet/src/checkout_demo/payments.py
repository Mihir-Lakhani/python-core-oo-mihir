"""9.2 · Checkout with Card, UPI and Wallet · Intermediate
Industry scenario: A checkout page supports several payment methods, each with its own fee
and rules. The checkout code must not change when a new method is added.
Task: Implement CardPayment (2 percent fee), UpiPayment (no fee) and WalletPayment (deducts
from a wallet balance) each with pay(amount) -> str. Write checkout(methods, amount) using duck
typing only.
Sample Input:
methods = [CardPayment('1234'), UpiPayment('asha@upi'), WalletPayment(balance=700)]
 checkout(methods, 500)
Sample Output:
['Card ****1234 charged 500.00 (fee 10.00)',
  'UPI asha@upi paid 500.00 (fee 0.00)',
  'Wallet debited 500.00 (balance left 200.00)']
Industry skill learned: Duck typing and the open-closed principle.

Solution notes:
All payment methods are local demonstrations; no payment services are called.
checkout calls .pay() on each object. This is duck typing: compatible objects
work without a common parent class or type checks in checkout.
"""


def valid_amount(amount):
    if amount <= 0:
        raise ValueError("Payment amount must be positive")


class CardPayment:
    """A local card-payment simulation with a two-percent fee."""

    def __init__(self, card_number):
        if not card_number.isdigit() or len(card_number) < 4:
            raise ValueError("Card reference must contain at least four digits")
        self.last_four = card_number[-4:]

    def pay(self, amount):
        valid_amount(amount)
        fee = amount * 0.02
        return f"Card ****{self.last_four} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    """A local UPI simulation without an additional fee."""

    def __init__(self, upi_id):
        if upi_id.count("@") != 1 or not all(upi_id.split("@")):
            raise ValueError("A UPI ID is required")
        self.upi_id = upi_id

    def pay(self, amount):
        valid_amount(amount)
        return f"UPI {self.upi_id} paid {amount:.2f} (fee 0.00)"


class WalletPayment:
    """A wallet owns its balance and refuses insufficient-funds payments."""

    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Wallet balance must be non-negative")
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def pay(self, amount):
        valid_amount(amount)
        if amount > self._balance:
            raise ValueError("Insufficient wallet balance")
        self._balance = round(self._balance - amount, 2)
        return f"Wallet debited {amount:.2f} (balance left {self._balance:.2f})"


def checkout(methods, amount):
    valid_amount(amount)
    return [method.pay(amount) for method in methods]


if __name__ == "__main__":
    try:
        card = input("Card reference (digits): ").strip()
        upi = input("UPI ID: ").strip()
        balance = float(input("Wallet balance: "))
        amount = float(input("Payment amount: "))
        methods = [CardPayment(card), UpiPayment(upi), WalletPayment(balance)]
        print(checkout(methods, amount))
    except ValueError as error:
        print("Invalid input:", error)
