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

import json
import os
import subprocess
import sys
from pathlib import Path


def create_environment(directory):
    if directory.exists():
        raise FileExistsError("This environment already exists")
    subprocess.run([sys.executable, "-m", "venv", str(directory)], check=True)
    return directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def audit_and_lock(workspace):
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=True)
    tools = create_environment(workspace / ".audit-tools")
    runtime = create_environment(workspace / ".runtime")
    verified = create_environment(workspace / ".verified")
    subprocess.run(
        [str(tools), "-m", "pip", "install", "pip-audit==2.10.1", "pip-tools==7.7.0"],
        check=True,
    )
    vulnerable = Path(__file__).resolve().parents[2] / "vulnerable-requirements.txt"
    before = subprocess.run(
        [
            str(tools),
            "-m",
            "pip_audit",
            "-r",
            str(vulnerable),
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
        raise RuntimeError("Expected vulnerabilities; audit output: " + before.stderr)
    report = json.loads(before.stdout)
    findings = sum(len(package["vulns"]) for package in report["dependencies"])
    if findings == 0:
        raise RuntimeError("The old dependency had no reported vulnerabilities")
    print("Known vulnerabilities before upgrade:", findings)
    subprocess.run(
        [str(runtime), "-m", "pip", "install", "requests==2.34.2"], check=True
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
    subprocess.run(
        [
            str(tools),
            "-m",
            "piptools",
            "compile",
            "--generate-hashes",
            "--no-emit-index-url",
            "--no-emit-trusted-host",
            "--no-header",
            "--output-file",
            "requirements.lock",
            "requirements.txt",
        ],
        check=True,
        cwd=workspace,
    )
    subprocess.run(
        [
            str(verified),
            "-m",
            "pip",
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
    return (requirements, lock)


if __name__ == "__main__":
    folder = input("Workspace folder [.]: ").strip() or "."
    audit_and_lock(Path(folder))
