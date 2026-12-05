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

import argparse
import os
import subprocess
import sys
from pathlib import Path


def environment_python(directory: Path) -> Path:
    """Create a new environment and return its interpreter path."""
    if directory.exists():
        raise FileExistsError(f"Preserving existing environment: {directory}")
    subprocess.run([sys.executable, "-m", "venv", str(directory)], check=True)
    return directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def frozen_packages(python: Path) -> list[str]:
    """Read exactly pinned application packages from one environment."""
    result = subprocess.run(
        [str(python), "-m", "pip", "freeze"], text=True, capture_output=True, check=True
    )
    return sorted(line for line in result.stdout.splitlines() if line)


def reproduce(workspace: Path) -> Path:
    """Freeze one environment, rebuild a second, and compare package versions."""
    workspace.mkdir(parents=True, exist_ok=True)
    first = environment_python(workspace / ".venv")
    second = environment_python(workspace / ".venv2")
    subprocess.run(
        [
            str(first),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "requests==2.34.2",
        ],
        check=True,
    )
    packages = frozen_packages(first)
    requirements = workspace / "requirements.txt"
    requirements.write_text("\n".join(packages) + "\n", encoding="utf-8")
    subprocess.run(
        [
            str(second),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "-r",
            str(requirements),
        ],
        check=True,
    )
    if packages != frozen_packages(second):
        raise RuntimeError("The environment package versions do not match")
    subprocess.run([str(second), "-m", "pip", "check"], check=True)
    print("Both environments have identical frozen package versions.")
    return requirements


def main() -> None:
    """Run the reproducibility demonstration in a chosen workspace."""
    parser = argparse.ArgumentParser(
        description="Rebuild an environment from pinned requirements"
    )
    parser.add_argument(
        "--workspace", type=Path, default=Path(__file__).resolve().parents[2]
    )
    reproduce(parser.parse_args().workspace)


if __name__ == "__main__":
    main()
