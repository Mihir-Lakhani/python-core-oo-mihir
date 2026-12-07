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

import sys

KM_TO_MILES = 0.621371
KG_TO_LB = 2.2046226218


def km_to_miles(km):
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * KM_TO_MILES


def kg_to_lb(kg):
    if kg < 0:
        raise ValueError("Weight cannot be negative")
    return kg * KG_TO_LB


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python -m logistics.units VALUE km|kg")
    try:
        value = float(sys.argv[1])
        unit = sys.argv[2]
        if unit == "km":
            print(f"{km_to_miles(value):.2f} miles")
        elif unit == "kg":
            print(f"{kg_to_lb(value):.2f} lb")
        else:
            raise ValueError("Choose km or kg")
    except ValueError as error:
        raise SystemExit(str(error))


if __name__ == "__main__":
    main()
