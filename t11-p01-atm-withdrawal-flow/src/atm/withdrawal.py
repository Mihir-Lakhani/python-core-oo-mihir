"""11.1 · ATM Withdrawal Flow · Easy
Industry scenario: An ATM must not crash when a customer types letters instead of an
amount or asks for more than the balance.
Task: Write atm_withdraw(balance, user_input) using try/except/else. Handle non-numeric input and
insufficient funds with friendly messages.
Sample Input:
atm_withdraw(2000, '500')
 atm_withdraw(2000, 'abc')
 atm_withdraw(2000, '2500')
Sample Output:
Dispensed 500. Balance: 1500
 Please enter a valid number
 Insufficient funds. Balance: 2000
Industry skill learned: Catching specific exceptions instead of using a bare except.

Solution notes:
Withdrawals use whole currency units. The function returns the message;
the input section prints it. The supplied balance is not modified.
"""


def atm_withdraw(balance, user_input):
    if balance < 0:
        raise ValueError("Balance cannot be negative")
    try:
        amount = int(user_input)
    except (ValueError, TypeError):
        return "Please enter a valid number"
    else:
        if amount <= 0:
            return "Withdrawal amount must be positive"
        if amount > balance:
            return f"Insufficient funds. Balance: {balance:g}"
        balance -= amount
        return f"Dispensed {amount}. Balance: {balance:g}"


if __name__ == "__main__":
    try:
        balance = int(input("Balance: "))
        user_input = input("Withdrawal amount: ")
        print(atm_withdraw(balance, user_input))
    except ValueError as error:
        print("Invalid input:", error)
