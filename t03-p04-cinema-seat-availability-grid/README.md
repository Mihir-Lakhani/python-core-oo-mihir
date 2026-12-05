# T03-P04: Cinema Seat Availability Grid

3.4 - Cinema Seat Availability Grid - Intermediate

Industry scenario:
    A ticketing platform stores a seat map as a 2D list where 1 means booked
    and 0 means free. It must list free seats and show how full each row is.

Task:
    Use nested comprehensions to flatten the grid into free seat labels
    (row letter plus seat number) and compute row occupancy percentages.
    Use zip(*grid) for column occupancy.

Sample input:
    grid = [[1, 0, 1],
            [0, 0, 1],
            [1, 1, 0]]

Sample output:
    free = ['A2', 'B1', 'B2', 'C3']
    row_occupancy = [66.7, 33.3, 66.7]

Industry skill learned:
    Nested comprehensions and 2D data handling.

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
python -m cinema_seats.seats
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
