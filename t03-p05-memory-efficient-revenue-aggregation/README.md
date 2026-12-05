# T03-P05: Memory-Efficient Revenue Aggregation

3.5 - Memory-Efficient Revenue Aggregation - Hard

Industry scenario:
    A finance job crashed with an out-of-memory error while summing a
    million-row order file using a list comprehension. The fix was a
    generator expression.

Task:
    Generate 1,000,000 orders where amount = i % 2000.
    Compute the total of amounts above 1000 using:
        (a) a list comprehension
        (b) a generator expression

    Measure peak memory with tracemalloc for both and report the difference.

Sample input:
    n = 1_000_000

Sample output:
    Total revenue (amount > 1000): 749250000
    List comprehension peak memory : ~ 8 MB or more
    Generator expression peak memory: < 0.1 MB

    The total is exact; the memory figures are indicative and depend on
    your machine.

Industry skill learned:
    Lazy evaluation and memory profiling, essential for data pipelines.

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
python -m revenue_aggregation.revenue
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

Memory is measured separately for each approach in decimal MB. No million-element input list is prebuilt; both approaches generate `i % 2000` from `range(n)`.
