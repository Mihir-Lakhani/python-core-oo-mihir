"""7.2 · Employee Directory Record · Easy
Industry scenario: An HR directory prints employees in lists and logs. Developers need
readable output for users and unambiguous output for debugging.
Task: Create Employee(emp_id, name, dept, salary) with __str__ (for humans) and __repr__ (for
developers).
Sample Input:
e = Employee(101, 'Asha', 'Engineering', 80000)
 print(e)
 print(repr(e))
Sample Output:
Asha (101) - Engineering
 Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
Industry skill learned: __str__ vs __repr__ and why good repr output saves debugging time.
"""


class Employee:
    """An employee with separate human-readable and debugging displays."""

    def __init__(self, emp_id, name, dept, salary):
        if type(emp_id) is not int or emp_id <= 0:
            raise ValueError("Employee ID must be a positive integer")
        if not name.strip() or not dept.strip():
            raise ValueError("Name and department are required")
        if salary < 0:
            raise ValueError("Salary must be non-negative")
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self):
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self):
        return f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, dept={self.dept!r}, salary={self.salary!r})"


if __name__ == "__main__":
    try:
        employee = Employee(
            int(input("Employee ID: ")),
            input("Name: "),
            input("Department: "),
            float(input("Salary: ")),
        )
        print(employee)
        print(repr(employee))
    except ValueError as error:
        print("Invalid input:", error)
