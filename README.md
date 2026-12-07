# Feature 06: Virtual Environments and pip

Create isolated Python environments, reproduce installed dependencies, separate developer tools, resolve conflicts, and verify dependency installs.

Branch: `feature/06-virtual-environments-and-pip`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Virtual environments and selecting their interpreter.
- pip install, pip freeze, and rebuilding an environment.
- Optional developer dependencies and compatible constraints.
- Dependency audits, hash locks, and a fresh verified installation.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 6.1 | [New Developer Onboarding Environment](t06-p01-new-developer-onboarding-environment/src/onboarding/environment.py) | Create a venv and prove interpreter isolation | `python -m onboarding.environment` |
| 6.2 | [Reproducible Build for Deployment](t06-p02-reproducible-build-for-deployment/src/reproducible_build/build.py) | Freeze versions and rebuild a second venv | `python -m reproducible_build.build` |
| 6.3 | [Separating Runtime and Developer Dependencies](t06-p03-separating-runtime-and-developer-dependencies/src/dependency_groups/demo.py) | Compare runtime dependencies and dev extras | `python -m dependency_groups.demo` |
| 6.4 | [Resolving a Dependency Conflict](t06-p04-resolving-a-dependency-conflict/src/dependency_conflict/resolve.py) | Reproduce and resolve an SDK dependency conflict | `python -m dependency_conflict.resolve` |
| 6.5 | [Supply-Chain Security Audit and Hash-Locked Install](t06-p05-supply-chain-security-audit-and-hash-locked-install/src/supply_chain/audit.py) | Audit packages and generate a hash-checked lock | `python -m supply_chain.audit` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/06-virtual-environments-and-pip
cd t06-p01-new-developer-onboarding-environment/src
python -m onboarding.environment
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Environment exercises

These scripts install packages and need an internet connection. Each asks for a workspace folder; choose a fresh folder for each run. The scripts preserve existing environments and stop if the requested environment already exists.

The source uses the environment's Python executable directly. Question 6.1 also prints the activation command for your shell.

- Question 6.2 includes pinned requirements for reproducing an installation.
- Question 6.3 uses the `dev` extra in its `pyproject.toml`.
- Question 6.4 uses local teaching SDKs and `constraints.txt`. The conflicting SDK must be upgraded before compatible versions can be pinned.
- Question 6.5 includes the audit example, runtime requirements, and hash lock. Its dependency-audit workflow is in `.github/workflows/dependency-audit.yml`.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present. This topic also keeps the dependency files required by its exercises.
