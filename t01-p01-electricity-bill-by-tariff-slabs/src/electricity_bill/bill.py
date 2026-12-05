"""1.1 - Electricity Bill by Tariff Slabs - Easy

Industry scenario:
    A state electricity board bills households using slabs: first 100 units
    free, next 100 units at Rs. 2.50, every unit above 200 at Rs. 4.00, plus
    a fixed monthly charge of Rs. 50. The billing app prints a summary for
    each customer.

Task:
    Read the units consumed, calculate the energy charge with if/elif,
    add the fixed charge, and print a formatted bill.
    Reject negative units.

Sample input:
    Units consumed: 250

Sample output:
    Units: 250
    Energy charge: 450.00
    Fixed charge: 50.00
    Total payable: 500.00

Industry skill learned:
    Slab-based pricing logic (utilities, telecom, tax) and clean formatted
    output with f-strings.
"""


def energy_charge(units: int) -> float:
    """Calculate the energy charge using tariff slabs."""
    if units < 0:
        raise ValueError("Units cannot be negative")

    if units <= 100:
        return 0.0
    elif units <= 200:
        return (units - 100) * 2.5
    else:
        return 100 * 2.5 + (units - 200) * 4.0


if __name__ == "__main__":
    try:
        units = int(input("Units consumed: "))
        energy = energy_charge(units)
        fixed_charge = 50.0
        total = energy + fixed_charge

        print(f"Units: {units}")
        print(f"Energy charge: {energy:.2f}")
        print(f"Fixed charge: {fixed_charge:.2f}")
        print(f"Total payable: {total:.2f}")

    except ValueError as error:
        print(f"Invalid input: {error}")