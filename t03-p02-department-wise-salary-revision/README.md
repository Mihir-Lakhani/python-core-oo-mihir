# T03-P02: Department-wise Salary Revision

3.2 - Department-wise Salary Revision - Easy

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

## Setup

Run these commands from this problem's folder in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m pip install -r requirements-dev.txt
```

## Run

```powershell
python -m salary_revision.revision
```

The command prompts for input unless the example explicitly uses command-line arguments.
Importing the library does not prompt for input or print output.

## Check

```powershell
python -m pytest -q
python -m mypy src
python -m ruff check .
python -m black --check .
```

Salaries are rounded with Python's `round`, which uses ties-to-even for exact halves.
