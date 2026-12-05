"""6.4 · Resolving a Dependency Conflict · Intermediate
Industry scenario: Two internal SDKs need incompatible versions of the same library, and pip
prints warnings that the team has been ignoring for weeks.
Task: Create two small local packages, legacy-sdk (requires urllib3<2) and modern-sdk (requires
urllib3>=2). Reproduce the conflict with pip check, then resolve it by upgrading or pinning with a
constraints.txt so that pip check reports no problems.
Sample Input:
pip install legacy-sdk modern-sdk
 pip check
Sample Output (conflict):
modern-sdk 1.0 has requirement urllib3>=2, but you have urllib3 1.26.18.
Sample Output (resolved):
No broken requirements found.
Industry skill learned: Reading dependency resolver output and fixing conflicts methodically.

Solution notes:
Normal pip resolution rejects these incompatible SDK requirements.
--no-deps is used only to construct the broken teaching example.
The solution upgrades legacy-sdk to version 2, which supports urllib3>=2,
then pins a compatible urllib3 with constraints.txt. A constraint alone
cannot override the original SDK's urllib3<2 requirement.
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def resolve_conflict(workspace: Path) -> tuple[str, str]:
    """Demonstrate pip check detecting a conflict, then upgrade the legacy SDK."""
    workspace.mkdir(parents=True, exist_ok=True)
    environment = workspace / ".venv"
    if environment.exists():
        raise FileExistsError(f"Preserving existing environment: {environment}")
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    project = Path(__file__).resolve().parents[2]
    with TemporaryDirectory(prefix="local-sdk-build-") as directory:
        packages = Path(directory) / "packages"
        shutil.copytree(project / "local_packages", packages)
        pip = [str(python), "-m", "pip", "--disable-pip-version-check"]
        subprocess.run([*pip, "install", "urllib3==1.26.20"], check=True)
        # Deliberately bypass resolution only to reproduce a broken environment.
        subprocess.run(
            [
                *pip,
                "install",
                "--no-deps",
                str(packages / "legacy_v1"),
                str(packages / "modern"),
            ],
            check=True,
        )
        before = subprocess.run(
            [*pip, "check"], text=True, capture_output=True, check=False
        )
        if before.returncode != 1 or "modern-sdk" not in before.stdout:
            raise RuntimeError("The expected dependency conflict was not reproduced")
        print("Before fix:")
        print(before.stdout.strip())
        # A constraint cannot make <2 and >=2 compatible. Upgrade the SDK first.
        subprocess.run(
            [
                *pip,
                "install",
                "--upgrade",
                "-c",
                str(project / "constraints.txt"),
                str(packages / "legacy_v2"),
                str(packages / "modern"),
            ],
            check=True,
        )
        after = subprocess.run(
            [*pip, "check"], text=True, capture_output=True, check=True
        )
    print("After fix:")
    print(after.stdout.strip())
    return before.stdout.strip(), after.stdout.strip()


def main() -> None:
    """Run the SDK conflict example in an isolated workspace."""
    parser = argparse.ArgumentParser(
        description="Reproduce and fix incompatible SDK dependencies"
    )
    parser.add_argument(
        "--workspace", type=Path, default=Path(__file__).resolve().parents[2]
    )
    resolve_conflict(parser.parse_args().workspace)


if __name__ == "__main__":
    main()
