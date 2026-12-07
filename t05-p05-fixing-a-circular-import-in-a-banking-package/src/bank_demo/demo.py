"""5.5 - Fixing a Circular Import in a Banking Package - Hard

Industry scenario:
    bank.accounts imports bank.transactions, which imports bank.accounts.
    The service fails to start with an ImportError after a refactor.

Task:
    Reproduce the error and fix it in two ways:
        (a) Extract shared types into bank/types.py.
        (b) Use typing.TYPE_CHECKING with string annotations.
    Keep mypy green and document which fix you prefer and why.

Sample input (run from this problem's src folder):
    python -c "import bank.accounts"

Sample output before the fix:
    ImportError: cannot import name 'Transaction' from partially initialized
    module 'bank.transactions'

Sample input after the fix:
    python -c "import bank.accounts; print('OK')"

Sample output after the fix:
    OK

Industry skill learned:
    Dependency direction, layering, and breaking import cycles.

Solution notes:
    bank/ implements the shared-types fix. Both business modules depend on
    types.py, so neither needs to import the other.
    bank_typechecking/ implements the alternative: annotation-only imports
    live under TYPE_CHECKING and cross-module annotations are strings.
    Preferred fix: shared types, because it makes dependency direction clear
    and allows runtime annotation inspection without missing type names.
    TYPE_CHECKING is appropriate when the dependency exists only for typing;
    it does not solve a real runtime dependency on the other module.
    broken_bank/ contains the intentionally broken example. The demo catches
    its ImportError; both fixed packages remain independently importable.
"""

from bank.accounts import apply_transaction
from bank.transactions import create_transaction
from bank.types import Account
from bank_typechecking.accounts import Account as TypedAccount
from bank_typechecking.transactions import (
    create_transaction as create_typed_transaction,
)


def reproduce_circular_import():
    try:
        from broken_bank.accounts import Account as BrokenAccount

        BrokenAccount()
    except ImportError as error:
        return f"ImportError: {error}"
    raise RuntimeError("The broken example did not reproduce the import error")


if __name__ == "__main__":
    print("Before fix:")
    print(reproduce_circular_import())
    account = Account("A1")
    apply_transaction(account, create_transaction(account, 100.0))
    print("Shared-types fix: OK; balance =", account.balance)
    typed_account = TypedAccount("A1")
    typed_account.apply_transaction(create_typed_transaction(typed_account, 100.0))
    print("TYPE_CHECKING fix: OK; balance =", typed_account.balance)
    print("Preferred fix: shared types, for a clear one-way dependency structure.")
