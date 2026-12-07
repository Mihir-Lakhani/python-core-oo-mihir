"""11.2 · Safe CSV Upload Processing with Clean-up · Intermediate
Industry scenario: Finance uploads CSV files of payments. One bad row must not stop the
others, and the file must always be closed and a temporary lock removed, even on failure.
Task: Process a file where each row has id,amount. Collect row-level failures as (line_number,
message) and keep going. Use with and try/finally to guarantee clean-up. Define InvalidAmountError.
Sample Input (file contents):
id,amount
 1,100
 2,abc
 3,300
Sample Output:
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
Industry skill learned: Partial-failure handling and guaranteed resource clean-up.

Solution notes:
The temporary lock is the CSV path followed by .lock. Exclusive creation
preserves an existing lock. Amounts must be positive finite numbers; the
reported total is rounded to two decimal places.
"""

import csv
from math import isfinite
from pathlib import Path


class InvalidAmountError(ValueError):
    pass


def parse_amount(text):
    try:
        amount = float(text)
    except (ValueError, TypeError) as error:
        raise InvalidAmountError(f"invalid amount: {text}") from error
    if not isfinite(amount) or amount <= 0:
        raise InvalidAmountError(f"invalid amount: {text}")
    return amount


def process_payments(path):
    lock = Path(str(path) + ".lock")
    with lock.open("x", encoding="utf-8"):
        pass
    processed = 0
    failed = []
    total = 0.0
    try:
        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != ["id", "amount"]:
                raise ValueError("CSV header must be id,amount")
            for row in reader:
                try:
                    if None in row or not (row.get("id") or "").strip():
                        raise ValueError("row must contain id,amount")
                    amount = parse_amount(row["amount"])
                except ValueError as error:
                    failed.append((reader.line_num, str(error)))
                else:
                    processed += 1
                    total += amount
    finally:
        lock.unlink()
    total = round(total, 2)
    return {
        "processed": processed,
        "failed": failed,
        "total": int(total) if total.is_integer() else total,
    }


if __name__ == "__main__":
    try:
        path = input("CSV file path: ").strip()
        print(process_payments(path))
    except (OSError, ValueError) as error:
        print("Upload failed:", error)
