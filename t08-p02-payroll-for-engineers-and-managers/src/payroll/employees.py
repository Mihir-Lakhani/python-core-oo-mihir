"""8.2 · Payroll for Engineers and Managers · Intermediate
Industry scenario: Payroll treats engineers (performance bonus) and managers (team
allowance of Rs. 2,000 per direct report) differently, but both share common employee data.
Task: Create Employee(name, base_salary) with monthly_pay(). Subclass Engineer(bonus_pct) and
Manager(team_size). Use super().__init__ and extend, not duplicate, the parent logic.
Sample Input:
Engineer('Asha', 80000, bonus_pct=10).monthly_pay()
 Manager('Ravi', 100000, team_size=5).monthly_pay()
Sample Output:
"""

from math import isfinite


class Employee:
    """Common employee data and base monthly pay."""

    def __init__(self, name: str, base_salary: float) -> None:
        if not name.strip() or not isfinite(base_salary) or base_salary < 0:
            raise ValueError("A name and a finite, non-negative salary are required")
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self) -> float:
        """Return the employee's base pay."""
        return self.base_salary


class Engineer(Employee):
    """An engineer extends base pay with a percentage bonus."""

    def __init__(self, name: str, base_salary: float, bonus_pct: float = 0) -> None:
        super().__init__(name, base_salary)
        if not isfinite(bonus_pct) or bonus_pct < 0:
            raise ValueError("Bonus percentage must be finite and non-negative")
        self.bonus_pct = bonus_pct

    def monthly_pay(self) -> float:
        base = super().monthly_pay()
        return base + base * self.bonus_pct / 100


class Manager(Employee):
    """A manager receives an allowance for each direct report."""

    def __init__(self, name: str, base_salary: float, team_size: int = 0) -> None:
        super().__init__(name, base_salary)
        if type(team_size) is not int or team_size < 0:
            raise ValueError("Team size must be a non-negative integer")
        self.team_size = team_size

    def monthly_pay(self) -> float:
        return super().monthly_pay() + self.team_size * 2000


def main() -> None:
    """Read an employee's role and role-specific pay data."""
    try:
        role = input("Role (engineer/manager): ").strip().lower()
        name = input("Name: ")
        salary = float(input("Base salary: "))
        employee: Employee
        if role == "engineer":
            employee = Engineer(name, salary, float(input("Bonus percentage: ")))
        elif role == "manager":
            employee = Manager(name, salary, int(input("Team size: ")))
        else:
            raise ValueError("Choose engineer or manager")
        print(employee.monthly_pay())
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
