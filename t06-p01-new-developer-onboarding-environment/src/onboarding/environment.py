"""6.1 · New Developer Onboarding Environment · Easy
Industry scenario: A new joiner installs packages globally and breaks another project on the
same laptop. The team requires a virtual environment for every project.
Task: Create a virtual environment, activate it, install requests, and prove that you are using the
environment's interpreter and not the system one.
Sample Input:
python -m venv .venv
 source .venv/bin/activate
 pip install requests
 which python
 pip list
Sample Output:
/home/asha/project/.venv/bin/python
 Package Version
 ---------- -------
 pip     24.x
 requests   2.x
Industry skill learned: Isolation per project and the first habit of every professional Python
developer.

Solution notes:
Activation changes the shell's PATH. This script uses the environment's
Python explicitly, which provides the same isolation without trying to change
the parent shell. It prints the command to activate the environment yourself.
Existing environments are never overwritten. Enter another workspace folder when prompted.
"""

import os
import subprocess
import sys
from pathlib import Path


def onboard(workspace):
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=True)
    environment = workspace / ".venv"
    if environment.exists():
        raise FileExistsError("This environment already exists")
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run(
        [str(python), "-m", "pip", "install", "requests==2.34.2"], check=True
    )
    proof = "import sys, requests; print('Interpreter:', sys.executable); print('Isolated:', sys.prefix != sys.base_prefix); print('requests:', requests.__version__)"
    subprocess.run([str(python), "-c", proof], check=True)
    subprocess.run([str(python), "-m", "pip", "list"], check=True)
    if os.name == "nt":
        print(f"Activate in PowerShell: & '{environment / 'Scripts/Activate.ps1'}'")
    else:
        print(f"Activate: source '{environment / 'bin/activate'}'")
    return python


if __name__ == "__main__":
    folder = input("Workspace folder [.]: ").strip() or "."
    onboard(Path(folder))
