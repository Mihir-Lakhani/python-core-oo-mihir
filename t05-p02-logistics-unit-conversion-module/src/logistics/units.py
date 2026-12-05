"""5.2 - Logistics Unit Conversion Module - Easy

Industry scenario:
    A shipping company converts distances and weights in many services.
    The module must work as an importable library and command-line tool.

Task:
    Create units.py with constants, km_to_miles, and kg_to_lb.
    Add main() guarded by if __name__ == '__main__'.
    Importing the module must print nothing.

Sample input (run from this problem's src folder):
    python -m logistics.units 5 km

Sample output:
    3.11 miles

Industry skill learned:
    The __name__ == '__main__' guard and module-level constants.
"""

import argparse
from math import isfinite

KM_TO_MILES = 0.621371
KG_TO_LB = 2.2046226218


def km_to_miles(km: float) -> float:
    """Convert a non-negative distance in kilometres to miles."""
    if not isfinite(km) or km < 0:
        raise ValueError("Distance must be finite and non-negative")
    return km * KM_TO_MILES


def kg_to_lb(kg: float) -> float:
    """Convert a non-negative weight in kilograms to pounds."""
    if not isfinite(kg) or kg < 0:
        raise ValueError("Weight must be finite and non-negative")
    return kg * KG_TO_LB


def main() -> None:
    """Read a value and unit from command-line arguments."""
    parser = argparse.ArgumentParser(description="Convert km to miles or kg to lb")
    parser.add_argument("value", type=float)
    parser.add_argument("unit", choices=("km", "kg"))
    args = parser.parse_args()
    try:
        if args.unit == "km":
            print(f"{km_to_miles(args.value):.2f} miles")
        else:
            print(f"{kg_to_lb(args.value):.2f} lb")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
