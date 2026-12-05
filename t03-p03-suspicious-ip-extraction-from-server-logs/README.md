# T03-P03: Suspicious IP Extraction from Server Logs

3.3 - Suspicious IP Extraction from Server Logs - Intermediate

Industry scenario:
    A security analyst wants the unique IP addresses that produced server
    errors (status 500 and above), and how many errors each caused.

Task:
    Parse log lines, then use a set comprehension for unique IPs and a
    dict comprehension for error counts.

Sample input:
    ['10.0.0.1 GET /home 200', '10.0.0.2 POST /pay 500',
     '10.0.0.3 GET /cart 502', '10.0.0.2 GET /pay 503']

Sample output:
    ips = ['10.0.0.2', '10.0.0.3']  # sorted for display
    counts = {'10.0.0.2': 2, '10.0.0.3': 1}

Industry skill learned:
    Log analysis fundamentals using set and dict comprehensions.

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
python -m log_analysis.logs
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
