# Feature 07: Classes and Objects

Model accounts, employees, carts, parking spaces, and money as objects that keep their own state and enforce basic rules.

Branch: `feature/07-class-and-object`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Classes, instances, constructors, and instance attributes.
- Instance methods, properties, and controlled state changes.
- Class attributes, class methods, and static methods.
- Special methods, immutable values, equality, and hashing.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 7.1 | [Savings Account Basics](t07-p01-savings-account-basics/src/savings_account/account.py) | Account state, properties, and balance rules | `python -m savings_account.account` |
| 7.2 | [Employee Directory Record](t07-p02-employee-directory-record/src/employee_directory/employee.py) | `__str__` and `__repr__` | `python -m employee_directory.employee` |
| 7.3 | [Shopping Cart with Shared Tax Configuration](t07-p03-shopping-cart-with-shared-tax-configuration/src/shopping_cart/cart.py) | Shared class settings and independent cart items | `python -m shopping_cart.cart` |
| 7.4 | [Parking Lot Management](t07-p04-parking-lot-management/src/parking_lot/parking.py) | Object state, tickets, and custom errors | `python -m parking_lot.parking` |
| 7.5 | [Money Value Object for a Billing System](t07-p05-money-value-object-for-a-billing-system/src/money_value/money.py) | Arithmetic operators, immutability, and hashing | `python -m money_value.money` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/07-class-and-object
cd t07-p01-savings-account-basics/src
python -m savings_account.account
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
