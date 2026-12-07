"""6.2 · Reproducible Build for Deployment · Easy
Industry scenario: The app works on a developer laptop but fails on the server because
package versions differ.
Task: Freeze exact versions into requirements.txt, create a brand new virtual environment, install
from the file, and prove both environments are identical.
Sample Input:
pip freeze > requirements.txt
 python -m venv .venv2 && .venv2/bin/pip install -r requirements.txt
 diff <(pip freeze) <(.venv2/bin/pip freeze)
Sample Output:
(no output from diff, exit code 0)
Industry skill learned: Pinning dependencies for reproducible deployments.
"""

import os
import subprocess
import sys
from pathlib import Path


def environment_python(directory):
    if directory.exists():
        raise FileExistsError("This environment already exists")
    subprocess.run([sys.executable, "-m", "venv", str(directory)], check=True)
    return directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def frozen_packages(python):
    result = subprocess.run(
        [str(python), "-m", "pip", "freeze"], text=True, capture_output=True, check=True
    )
    return sorted(result.stdout.splitlines())


def reproduce(workspace):
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=True)
    first = environment_python(workspace / ".venv")
    second = environment_python(workspace / ".venv2")
    subprocess.run([str(first), "-m", "pip", "install", "requests==2.34.2"], check=True)
    packages = frozen_packages(first)
    requirements = workspace / "requirements.txt"
    requirements.write_text("\n".join(packages) + "\n", encoding="utf-8")
    subprocess.run(
        [str(second), "-m", "pip", "install", "-r", str(requirements)], check=True
    )
    if packages != frozen_packages(second):
        raise RuntimeError("The installed versions do not match")
    subprocess.run([str(second), "-m", "pip", "check"], check=True)
    print("Both environments have identical frozen package versions.")
    return requirements


if __name__ == "__main__":
    folder = input("Workspace folder [.]: ").strip() or "."
    reproduce(Path(folder))
