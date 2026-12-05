"""1.2 - Employee Payslip Generator - Easy

Industry scenario:
    HR payroll needs a payslip showing gross salary (basic plus HRA),
    provident fund deduction, and net pay.

Task:
    Take name, basic salary, HRA percentage, and PF percentage.
    PF applies to basic salary only.
    Compute and print the payslip using numeric types and f-string formatting.

Sample input:
    name='Asha', basic=50000, hra_pct=40, pf_pct=12

Sample output:
    Employee : Asha
    Gross : 70000.00
    PF : 6000.00
    Net pay : 64000.00

Industry skill learned:
    Translating HR business rules into arithmetic and presentable output.
"""

def print_payslip(
        name:str,
        basic:float,
        hra_pct:float,
        pf_pct:float
) -> None:

    """Calculate and print an employee's payslip."""
    if min(basic, hra_pct, pf_pct) < 0:
        raise ValueError("Salary and percentages cannot be negative")

    hra = (basic * hra_pct)/100
    gross = basic + hra
    pf = (basic * pf_pct)/100
    net = gross - pf

    print(f"Employee: {name}")
    print(f"Gross: {gross:.2f}")
    print(f"PF: {pf:.2f}")
    print(f"net: {net}")


if __name__ == "__main__":
    try:
        name = input("Employee name: ")
        basic = float(input("Basic salary: "))
        hra_pct = float(input("HRA percentage: "))
        pf_pct = float(input("PF percentage: "))

        print_payslip(name, basic, hra_pct, pf_pct)

    except ValueError as error:
        print(f"Invalid input: {error}")

