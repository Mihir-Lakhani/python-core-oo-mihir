# Feature 10: Dataclasses

Use dataclasses to create records with generated methods, safe defaults, validation, copying, and serialization.

Branch: `feature/10-dataclasses`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Generated `__init__`, `__repr__`, and `__eq__` methods.
- Frozen records and independent default lists.
- `__post_init__` validation and computed properties.
- `asdict`, `fields`, `replace`, `slots`, and keyword-only fields.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 10.1 | [Retail Product Catalog Records](t10-p01-retail-product-catalog-records/src/product_catalog/products.py) | Frozen product records and sorting | `python -m product_catalog.products` |
| 10.2 | [Patient Record with Safe Defaults](t10-p02-patient-record-with-safe-defaults/src/patient_records/patient.py) | `field(default_factory=list)` | `python -m patient_records.patient` |
| 10.3 | [Order with Validated Line Items](t10-p03-order-with-validated-line-items/src/validated_orders/orders.py) | Validate line items and compute totals | `python -m validated_orders.orders` |
| 10.4 | [Application Configuration Loader](t10-p04-application-configuration-loader/src/application_config/config.py) | Load, serialize, and copy configuration | `python -m application_config.config` |
| 10.5 | [Event-Sourced Account with Typed Events](t10-p05-event-sourced-account-with-typed-events/src/account_events/events.py) | Immutable events and registry-based reconstruction | `python -m account_events.events` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/10-dataclasses
cd t10-p01-retail-product-catalog-records/src
python -m product_catalog.products
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
