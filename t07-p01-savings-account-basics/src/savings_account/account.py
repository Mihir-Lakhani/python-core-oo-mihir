"""7.1 · Savings Account Basics · Easy
Industry scenario: A retail bank's mobile app needs an account object that tracks balance and
refuses withdrawals larger than the balance.
Task: Create class Account with owner, balance, deposit(amount) and withdraw(amount). Reject non-
positive amounts and overdrafts with ValueError.
Sample Input:
acc = Account('Asha', 1000)
 acc.deposit(500)
 acc.withdraw(200)
 print(acc.balance)
 acc.withdraw(5000)
Sample Output:
1300
 ValueError: Insufficient balance
Industry skill learned: Encapsulating state and rules inside an object.
"""

from math import isfinite


class Account:
    """Keep the balance and withdrawal rules inside the account object."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if not owner.strip():
            raise ValueError("Owner cannot be empty")
        if not isfinite(balance) or balance < 0:
            raise ValueError("Opening balance must be finite and non-negative")
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        """Return the balance without exposing a balance setter."""
        return self._balance

    def deposit(self, amount: float) -> None:
        """Add a positive, finite amount to this account."""
        if not isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be positive and finite")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """Remove a positive amount, refusing an overdraft."""
        if not isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be positive and finite")
        if amount > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= amount


def main() -> None:
    """Read an account and process user-entered deposits or withdrawals."""
    try:
        account = Account(input("Owner: "), float(input("Opening balance: ")))
        count = int(input("Number of operations: "))
        if count < 0:
            raise ValueError("Operation count cannot be negative")
        for _ in range(count):
            action = input("Operation (deposit/withdraw): ").strip().lower()
            amount = float(input("Amount: "))
            try:
                if action == "deposit":
                    account.deposit(amount)
                elif action == "withdraw":
                    account.withdraw(amount)
                else:
                    raise ValueError("Unknown operation: " + action)
                print(f"Balance: {account.balance:g}")
            except ValueError as error:
                print("ValueError:", error)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
