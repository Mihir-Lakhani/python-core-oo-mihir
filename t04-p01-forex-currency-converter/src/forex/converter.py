"""4.1 - Forex Currency Converter - Easy

Industry scenario:
    A travel-booking site shows prices in the traveller's currency and adds
    an optional service fee charged by the payment partner.

Task:
    Write convert(amount, from_cur='USD', to_cur='INR', rates=None, *, fee_pct=0.0).
    Use a default rate table (USD to INR is 83.0).
    fee_pct must be keyword-only. Return the amount rounded to 2 places.

Sample input:
    convert(100)
    convert(100, fee_pct=1.5)

Sample output:
    8300.00
    8175.50

Industry skill learned:
    Default and keyword-only arguments to design clear, hard-to-misuse APIs.
"""

from math import isfinite

DEFAULT_RATES = {("USD", "INR"): 83.0, ("INR", "USD"): 1 / 83.0}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[tuple[str, str], float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert money and deduct the partner fee from the converted amount."""
    if not isfinite(amount) or amount < 0:
        raise ValueError("Amount must be finite and non-negative")
    if not isfinite(fee_pct) or not 0 <= fee_pct <= 100:
        raise ValueError("Fee percentage must be between 0 and 100")
    table = DEFAULT_RATES if rates is None else rates
    source = from_cur.upper()
    destination = to_cur.upper()
    if source == destination:
        rate = 1.0
    else:
        pair = (source, destination)
        if pair not in table:
            raise ValueError(f"No rate for {source} to {destination}")
        rate = table[pair]
    if not isfinite(rate) or rate <= 0:
        raise ValueError("Exchange rate must be finite and positive")
    converted = amount * rate
    return round(converted * (1 - fee_pct / 100), 2)


def main() -> None:
    """Read a conversion using the workbook's fixed example rates."""
    try:
        amount = float(input("Amount: "))
        source = input("From currency [USD]: ").strip() or "USD"
        destination = input("To currency [INR]: ").strip() or "INR"
        fee_text = input("Fee percentage [0]: ").strip()
        fee = float(fee_text) if fee_text else 0.0
        print(f"{convert(amount, source, destination, fee_pct=fee):.2f}")
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
