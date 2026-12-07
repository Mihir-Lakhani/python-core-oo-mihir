"""6.3 · Separating Runtime and Developer Dependencies · Intermediate
Industry scenario: The production container was 400 MB larger than needed because test and
lint tools were installed in it.
Task: Create pyproject.toml declaring runtime dependency requests and an optional group dev
containing pytest, ruff, mypy. Show that a plain install and a dev install produce different package
lists.
Sample Input:
pip install .
 pip list --format=freeze | grep -c "pytest"
 pip install ".[dev]"
 pip list --format=freeze | grep -c "pytest"
Sample Output:
0
 1
Industry skill learned: Optional dependency groups and lean production images.
"""

import json
import os
import subprocess
import sys
from pathlib import Path


def installed_packages(python):
    result = subprocess.run(
        [str(python), "-m", "pip", "list", "--format=json"],
        text=True,
        capture_output=True,
        check=True,
    )
    return {
        package["name"].lower(): package["version"]
        for package in json.loads(result.stdout)
    }


def compare_installs(workspace):
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=True)
    environment = workspace / ".venv"
    if environment.exists():
        raise FileExistsError("This environment already exists")
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    project = Path(__file__).resolve().parents[2]
    subprocess.run([str(python), "-m", "pip", "install", str(project)], check=True)
    runtime = installed_packages(python)
    subprocess.run([str(python), "-m", "pip", "install", f"{project}[dev]"], check=True)
    developer = installed_packages(python)
    print("pytest in runtime install:", int("pytest" in runtime))
    print("pytest in dev install:", int("pytest" in developer))
    print("runtime packages =", runtime)
    print("developer packages =", developer)
    return (runtime, developer)


if __name__ == "__main__":
    folder = input("Workspace folder [.]: ").strip() or "."
    compare_installs(Path(folder))
