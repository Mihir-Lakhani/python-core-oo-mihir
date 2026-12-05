"""6.5 · Supply-Chain Security Audit and Hash-Locked Install · Hard
Industry scenario: A security review requires the company to prove that every package in
production is free of known vulnerabilities and has not been tampered with.
Task: Run pip-audit on your environment, upgrade the vulnerable package, generate a hash-
pinned requirements file (pip-compile --generate-hashes or equivalent), and install with --require-
hashes. Add a CI step that fails when pip-audit finds issues.

Sample Input:
pip-audit -r requirements.txt
 pip install --require-hashes -r requirements.lock
Sample Output:
Found 1 known vulnerability in 1 package     # before upgrade
 No known vulnerabilities found                  # after upgrade
 Successfully installed ...                      # hash-checked install
Industry skill learned: Software supply-chain security, lock files and dependency auditing in
CI.

Solution notes:
The old requests requirement is used only as an isolated before-upgrade
audit example, never as the application's runtime dependency. Audit findings
are real tool output, not hardcoded. The lock includes all transitive runtime
dependencies and hashes for cross-platform artifacts. The audit tools live
in a separate environment. Audits report known published vulnerabilities;
they are not a proof that software is free from every possible vulnerability.
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from urllib.request import urlopen


def create_environment(directory: Path) -> Path:
    """Create an isolated environment without overwriting an existing one."""
    if directory.exists():
        raise FileExistsError(f"Preserving existing environment: {directory}")
    subprocess.run([sys.executable, "-m", "venv", str(directory)], check=True)
    return directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def generate_hash_lock(requirements: Path, destination: Path) -> None:
    """Add PyPI SHA-256 hashes for every artifact of every pinned dependency."""
    lines = []
    for requirement in requirements.read_text(encoding="utf-8").splitlines():
        if not requirement or requirement.startswith("#"):
            continue
        name, version = requirement.split("==")
        with urlopen(
            f"https://pypi.org/pypi/{name}/{version}/json", timeout=30
        ) as response:
            release = json.load(response)
        hashes = sorted(
            {
                item["digests"]["sha256"]
                for item in release["urls"]
                if not item.get("yanked", False)
            }
        )
        if not hashes:
            raise ValueError("No release hashes available for " + requirement)
        lines.append(requirement + " \\")
        for index, digest in enumerate(hashes):
            suffix = " \\" if index < len(hashes) - 1 else ""
            lines.append("    --hash=sha256:" + digest + suffix)
    destination.write_text("\n".join(lines) + "\n", encoding="utf-8")


def audit_and_lock(workspace: Path) -> tuple[Path, Path]:
    """Audit a vulnerable example, upgrade, hash-lock, and verify a fresh install."""
    workspace.mkdir(parents=True, exist_ok=True)
    tools = create_environment(workspace / ".audit-tools")
    runtime = create_environment(workspace / ".runtime")
    verified = create_environment(workspace / ".verified")
    subprocess.run(
        [
            str(tools),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "pip-audit==2.10.1",
        ],
        check=True,
    )
    before_requirements = (
        Path(__file__).resolve().parents[2] / "vulnerable-requirements.txt"
    )
    before = subprocess.run(
        [
            str(tools),
            "-m",
            "pip_audit",
            "-r",
            str(before_requirements),
            "-f",
            "json",
            "--progress-spinner",
            "off",
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    if before.returncode != 1:
        raise RuntimeError(
            "Expected a vulnerability finding; audit output: " + before.stderr
        )
    report = json.loads(before.stdout)
    findings = sum(len(package["vulns"]) for package in report["dependencies"])
    if findings == 0:
        raise RuntimeError("The before-upgrade audit found no vulnerabilities")
    print("Known vulnerabilities before upgrade:", findings)
    subprocess.run(
        [
            str(runtime),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "requests==2.34.2",
        ],
        check=True,
    )
    frozen = subprocess.run(
        [str(runtime), "-m", "pip", "freeze"],
        text=True,
        capture_output=True,
        check=True,
    )
    requirements = workspace / "requirements.txt"
    requirements.write_text(frozen.stdout, encoding="utf-8")
    subprocess.run(
        [
            str(tools),
            "-m",
            "pip_audit",
            "--no-deps",
            "-r",
            str(requirements),
            "--progress-spinner",
            "off",
        ],
        check=True,
    )
    lock = workspace / "requirements.lock"
    generate_hash_lock(requirements, lock)
    subprocess.run(
        [
            str(verified),
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "--require-hashes",
            "--only-binary=:all:",
            "-r",
            str(lock),
        ],
        check=True,
    )
    subprocess.run([str(verified), "-m", "pip", "check"], check=True)
    subprocess.run(
        [
            str(tools),
            "-m",
            "pip_audit",
            "--require-hashes",
            "-r",
            str(lock),
            "--progress-spinner",
            "off",
        ],
        check=True,
    )
    print("Hash-checked installation and post-upgrade audit passed.")
    return requirements, lock


def main() -> None:
    """Run the real audit workflow in separate disposable environments."""
    parser = argparse.ArgumentParser(
        description="Audit, upgrade, and hash-lock a requests environment"
    )
    parser.add_argument(
        "--workspace", type=Path, default=Path(__file__).resolve().parents[2]
    )
    audit_and_lock(parser.parse_args().workspace)


if __name__ == "__main__":
    main()
