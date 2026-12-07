# Feature 05: Modules and Packages

Split Python code across files and packages, expose useful imports, load implementations by name, and understand circular imports.

Branch: `feature/05-modules`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Importing and reusing functions from another module.
- The `__main__` guard and command-line module execution.
- Packages, `__init__.py`, public APIs, and relative imports.
- Dynamic imports and two ways to break an import cycle.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 5.1 | [Signup Form Validators Module](t05-p01-signup-form-validators-module/src/signup_validation/signup.py) | Reusable validation modules | `python -m signup_validation.signup` |
| 5.2 | [Logistics Unit Conversion Module](t05-p02-logistics-unit-conversion-module/src/logistics/units.py) | Constants, `main()`, and command-line arguments | `python -m logistics.units 5 km` |
| 5.3 | [E-Commerce Toolkit Package Layout](t05-p03-e-commerce-toolkit-package-layout/src/ecom/__main__.py) | Package layout and relative imports | `python -m ecom.__main__` |
| 5.4 | [Payment Provider Loader from Configuration](t05-p04-payment-provider-loader-from-configuration/src/payments/loader.py) | Configuration-driven dynamic imports | `python -m payments.loader` |
| 5.5 | [Fixing a Circular Import in a Banking Package](t05-p05-fixing-a-circular-import-in-a-banking-package/src/bank_demo/demo.py) | Shared types and `TYPE_CHECKING` | `python -m bank_demo.demo` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/05-modules
cd t05-p01-signup-form-validators-module/src
python -m signup_validation.signup
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Module demonstrations

- Question 5.2 takes command-line arguments: `python -m logistics.units 5 km`.
- Question 5.3 can also run as `python -m ecom` from its `src` folder.
- Question 5.4 uses local provider simulations.
- Question 5.5 includes an intentionally broken package. The demo catches that import error and shows both working fixes.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
