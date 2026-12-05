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
Existing environments are never overwritten. Use --workspace for another folder.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path


def onboard(workspace: Path) -> Path:
    """Create an isolated environment, install requests, and prove isolation."""
    workspace.mkdir(parents=True, exist_ok=True)
    environment = workspace.resolve() / ".venv"
    if environment.exists():
        raise FileExistsError(f"Preserving existing environment: {environment}")
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run(
        [
            str(python),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "requests==2.34.2",
        ],
        check=True,
    )
    proof = (
        "import sys, requests; "
        "assert sys.prefix != sys.base_prefix; "
        "print('Interpreter:', sys.executable); "
        "print('requests:', requests.__version__)"
    )
    subprocess.run([str(python), "-c", proof], check=True)
    subprocess.run([str(python), "-m", "pip", "list"], check=True)
    if os.name == "nt":
        print(f"Activate in PowerShell: & '{environment / 'Scripts/Activate.ps1'}'")
    else:
        print(f"Activate in your shell: source '{environment / 'bin/activate'}'")
    return python


def main() -> None:
    """Choose the directory in which to create the learning environment."""
    parser = argparse.ArgumentParser(description="Create and verify a project venv")
    parser.add_argument(
        "--workspace", type=Path, default=Path(__file__).resolve().parents[2]
    )
    args = parser.parse_args()
    onboard(args.workspace)


if __name__ == "__main__":
    main()
