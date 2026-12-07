# Feature 08: Inheritance

Reuse and specialize behavior through inheritance, combine mixins through super(), and compare inheritance with composition.

Branch: `feature/08-inheritance`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Base classes, child classes, overriding, and `super()`.
- Mixins and method resolution order (MRO).
- Composition using separate collaborating objects.
- Abstract methods and a shared template-method workflow.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 8.1 | [Vehicle Rental Pricing](t08-p01-vehicle-rental-pricing/src/vehicle_rental/vehicles.py) | Inherited pricing and overridden methods | `python -m vehicle_rental.vehicles` |
| 8.2 | [Payroll for Engineers and Managers](t08-p02-payroll-for-engineers-and-managers/src/payroll/employees.py) | Extend base employee pay with `super()` | `python -m payroll.employees` |
| 8.3 | [Audit, Timestamp and Soft-Delete Mixins for Hospital Billing](t08-p03-audit-timestamp-and-soft-delete-mixins-for-hospital-billing/src/invoice_mixins/invoice.py) | Cooperative mixins and MRO | `python -m invoice_mixins.invoice` |
| 8.4 | [Escaping Class Explosion: Alerts via Composition](t08-p04-escaping-class-explosion-alerts-via-composition/src/alert_composition/alerts.py) | Compare inheritance with composition | `python -m alert_composition.alerts` |
| 8.5 | [Insurance Premium Engine with Template Method](t08-p05-insurance-premium-engine-with-template-method/src/insurance_premiums/policies.py) | Template Method and policy-specific calculations | `python -m insurance_premiums.policies` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/08-inheritance
cd t08-p01-vehicle-rental-pricing/src
python -m vehicle_rental.vehicles
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
