# python-core-oo-mihir

Python practice repository for my BridgeLabz learning journey. It covers core Python, collections, functions, modules, environments, object-oriented programming, dataclasses, and exception handling through practical exercises.

**Author:** Mihir Lakhani

**Completed:** 11 topics and 55 questions

## Repository organization

- `main` contains this repository overview and the feature index.
- Each `feature/NN-...` branch contains that topic's five questions and solutions, plus its own root README.
- `develop` is the starting branch for the independent feature branches.
- Question files include the problem statement and sample input/output before the solution.

Select a feature branch to browse its code. The feature links below open the corresponding branch and README.

## Features

| Topic | Feature branch | What it covers | Questions |
| --- | --- | --- | --- |
| 01: Syntax, Dynamic Typing, and Type Hints | [`feature/01-syntax-dynamic-typing-type-hints`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/01-syntax-dynamic-typing-type-hints) | Arithmetic, Decimal, type hints, and validation | 5 |
| 02: Lists, Tuples, Dictionaries, and Sets | [`feature/02-list-tuple-dict-set`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/02-list-tuple-dict-set) | Queues, tuples, dictionary aggregation, and sets | 5 |
| 03: Comprehensions | [`feature/03-comprehensions`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/03-comprehensions) | List, dictionary, and set comprehensions; generator expressions | 5 |
| 04: Functions | [`feature/04-functions`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/04-functions) | Parameters, return values, closures, and decorators | 5 |
| 05: Modules and Packages | [`feature/05-modules`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/05-modules) | Imports, packages, module entry points, and import cycles | 5 |
| 06: Virtual Environments and pip | [`feature/06-virtual-environments-and-pip`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/06-virtual-environments-and-pip) | venv, pip, dependency groups, conflicts, audits, and hashes | 5 |
| 07: Classes and Objects | [`feature/07-class-and-object`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/07-class-and-object) | State, methods, properties, class settings, and special methods | 5 |
| 08: Inheritance | [`feature/08-inheritance`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/08-inheritance) | Overriding, super(), mixins, MRO, composition, and templates | 5 |
| 09: Polymorphism | [`feature/09-polymorphism`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/09-polymorphism) | Common interfaces, duck typing, factories, strategies, and registries | 5 |
| 10: Dataclasses | [`feature/10-dataclasses`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/10-dataclasses) | Generated methods, safe defaults, validation, and serialization | 5 |
| 11: Exception Handling | [`feature/11-exception-handling`](https://github.com/Mihir-Lakhani/python-core-oo-mihir/tree/feature/11-exception-handling) | Specific errors, cleanup, chaining, grouped errors, and rollback | 5 |

## Get started

Use Python 3.11 or newer. The `ExceptionGroup` and `except*` exercise in Topic 11 requires Python 3.11+.

Clone the repository and select a feature:

```powershell
git clone https://github.com/Mihir-Lakhani/python-core-oo-mihir.git
cd python-core-oo-mihir
git switch feature/11-exception-handling
```

Enter a question's `src` directory and run its module. For example:

```powershell
cd t11-p01-atm-withdrawal-flow/src
python -m atm.withdrawal
```

Each feature README lists its questions, concepts, module names, and any special run instructions. Using module execution also supports exercises with relative imports or sibling packages.

## Problem layout

```text
README.md                         # overview for the selected branch
tNN-pNN-problem-name/
    src/
        package_name/
            __init__.py
            solution.py
    tests/                        # placeholder where present
```

Feature READMEs describe the whole topic; problem statements stay in the solution files. Dependency files and the audit workflow in Topic 6 are part of those environment exercises.

## Dependencies and demonstrations

- The calculation, collection, module, and OOP solutions use Python's standard library.
- Question 1.4 uses mypy to demonstrate an intentionally invalid service type.
- Topic 6 installs the runtime and developer packages needed for its environment exercises, so it needs an internet connection.
- Payment-provider, service-timeout, and order-fulfillment demonstrations use local simulations.

## Commit message format

```text
<action>[Mihir Lakhani] - <what changed>
```

Examples:

```text
add[Mihir Lakhani] - added t11-p01 ATM withdrawal flow
refactor[Mihir Lakhani] - simplified t09-p05 tax policies and registry lookup
chore[Mihir Lakhani] - updated the repository overview
```
