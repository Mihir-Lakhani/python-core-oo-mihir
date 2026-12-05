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
    The broken package is created in a temporary directory and imported in
    a subprocess, keeping the working packages importable and mypy-clean.
"""

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from bank.accounts import apply_transaction
from bank.transactions import create_transaction
from bank.types import Account
from bank_typechecking.accounts import Account as TypedAccount
from bank_typechecking.transactions import (
    create_transaction as create_typed_transaction,
)


def reproduce_circular_import() -> str:
    """Reproduce the original ImportError in an isolated temporary package."""
    broken_files = {
        "__init__.py": "from .transactions import Transaction\n",
        "accounts.py": (
            "from .transactions import Transaction\n" "class Account: pass\n"
        ),
        "transactions.py": (
            "from .accounts import Account\n" "class Transaction: pass\n"
        ),
    }
    with TemporaryDirectory(prefix="bank-circular-import-") as directory:
        package = Path(directory) / "bank"
        package.mkdir()
        for name, source in broken_files.items():
            (package / name).write_text(source, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", "-c", "import bank.accounts"],
            cwd=directory,
            text=True,
            capture_output=True,
            check=False,
        )
    if result.returncode == 0 or "ImportError" not in result.stderr:
        raise RuntimeError("The broken example did not reproduce the expected error")
    return result.stderr.strip().splitlines()[-1]


def main() -> None:
    """Show the original failure and both working dependency arrangements."""
    print("Before fix:")
    print(reproduce_circular_import())

    account = Account("A1")
    transaction = create_transaction(account, 100.0)
    apply_transaction(account, transaction)
    print("Shared-types fix: OK; balance =", account.balance)

    typed_account = TypedAccount("A1")
    typed_transaction = create_typed_transaction(typed_account, 100.0)
    typed_account.apply_transaction(typed_transaction)
    print("TYPE_CHECKING fix: OK; balance =", typed_account.balance)
    print("Preferred fix: shared types, for a clear one-way dependency structure.")


if __name__ == "__main__":
    main()
