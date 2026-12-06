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


def convert(amount, from_cur="USD", to_cur="INR", rates=None, *, fee_pct=0.0):
    """Convert the amount and deduct the service fee."""
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if not 0 <= fee_pct <= 100:
        raise ValueError("Fee percentage must be between 0 and 100")

    if rates is None:
        rates = {("USD", "INR"): 83.0, ("INR", "USD"): 1 / 83.0}

    from_cur = from_cur.strip().upper()
    to_cur = to_cur.strip().upper()
    if not from_cur or not to_cur:
        raise ValueError("Currency codes are required")

    if from_cur == to_cur:
        rate = 1
    else:
        if (from_cur, to_cur) not in rates:
            raise ValueError("Unsupported currency conversion")
        rate = rates[(from_cur, to_cur)]

    if rate <= 0:
        raise ValueError("Exchange rate must be positive")

    converted = amount * rate
    fee = converted * fee_pct / 100
    return round(converted - fee, 2)


if __name__ == "__main__":
    try:
        amount = float(input("Amount: "))
        from_cur = input("From currency [USD]: ").strip() or "USD"
        to_cur = input("To currency [INR]: ").strip() or "INR"
        fee = float(input("Fee percentage [0]: ") or "0")

        result = convert(amount, from_cur, to_cur, fee_pct=fee)
        print(f"{result:.2f}")
    except (ValueError, KeyError) as error:
        print("Invalid input:", error)
