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

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def installed_packages(python: Path) -> dict[str, str]:
    """Read the installed package list without parsing display tables."""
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


def compare_installs(workspace: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Show that runtime installation omits the optional developer tools."""
    workspace.mkdir(parents=True, exist_ok=True)
    environment = workspace / ".venv"
    if environment.exists():
        raise FileExistsError(f"Preserving existing environment: {environment}")
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    project = Path(__file__).resolve().parents[2]
    with TemporaryDirectory(prefix="dependency-groups-build-") as directory:
        source = Path(directory) / "project"
        shutil.copytree(
            project,
            source,
            ignore=shutil.ignore_patterns(
                ".venv*", "__pycache__", "*.egg-info", "build"
            ),
        )
        subprocess.run(
            [
                str(python),
                "-m",
                "pip",
                "--disable-pip-version-check",
                "install",
                str(source),
            ],
            check=True,
        )
        runtime = installed_packages(python)
        if "requests" not in runtime or any(
            name in runtime for name in ("pytest", "ruff", "mypy")
        ):
            raise RuntimeError("The plain install contains the wrong dependency groups")
        subprocess.run(
            [
                str(python),
                "-m",
                "pip",
                "--disable-pip-version-check",
                "install",
                f"{source}[dev]",
            ],
            check=True,
        )
        developer = installed_packages(python)
    if not all(name in developer for name in ("requests", "pytest", "ruff", "mypy")):
        raise RuntimeError("The dev extra is missing required tools")
    print("pytest in runtime install:", int("pytest" in runtime))
    print("pytest in dev install:", int("pytest" in developer))
    print("runtime packages =", runtime)
    print("developer packages =", developer)
    return runtime, developer


def main() -> None:
    """Run the plain-versus-dev installation demonstration."""
    parser = argparse.ArgumentParser(description="Compare runtime and dev extras")
    parser.add_argument(
        "--workspace", type=Path, default=Path(__file__).resolve().parents[2]
    )
    compare_installs(parser.parse_args().workspace)


if __name__ == "__main__":
    main()
