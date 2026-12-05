"""3.2 - Department-wise Salary Revision - Easy

Industry scenario:
    HR approves a 10 percent raise for the Engineering department only.

Task:
    Use a dict comprehension to produce a mapping of employee name to
    revised salary (rounded to whole rupees) for Engineering employees.

Sample input:
    {'Asha': {'dept': 'Eng', 'salary': 80000},
     'Ravi': {'dept': 'HR', 'salary': 50000},
     'Meena': {'dept': 'Eng', 'salary': 90000}}

Sample output:
    {'Asha': 88000, 'Meena': 99000}

Industry skill learned:
    Dict comprehensions for bulk data updates.
"""

from math import isfinite
from typing import TypedDict


class Employee(TypedDict):
    """An employee's department and salary."""

    dept: str
    salary: float


def revise_salaries(employees: dict[str, Employee]) -> dict[str, int]:
    """Give Engineering employees a 10 percent raise, in whole rupees."""
    for info in employees.values():
        if not isfinite(info["salary"]) or info["salary"] < 0:
            raise ValueError("Salaries must be finite and non-negative")
    return {
        name: round(info["salary"] * 1.10)
        for name, info in employees.items()
        if info["dept"] == "Eng"
    }


def main() -> None:
    """Read employee records and print revised Engineering salaries."""
    try:
        count = int(input("Number of employees: "))
        if count < 0:
            raise ValueError("Number of employees cannot be negative")
        employees: dict[str, Employee] = {}
        for i in range(count):
            name = input(f"Employee {i + 1} name: ").strip()
            department = input("Department (Eng/HR/etc.): ").strip()
            salary = float(input("Salary: "))
            if not name or not department or name in employees:
                raise ValueError(
                    "Names must be unique; name and department are required"
                )
            employees[name] = {"dept": department, "salary": salary}
        print(revise_salaries(employees))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
