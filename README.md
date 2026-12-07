# Feature 09: Polymorphism

Use a common method call with different implementations so callers can work with new shapes, payment methods, exporters, and policies.

Branch: `feature/09-polymorphism`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Common interfaces and overridden implementations.
- Duck typing with compatible objects.
- Abstract base classes, factories, and strategy objects.
- Decorator-based registries and Money results.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 9.1 | [Flooring Cost Estimator for Mixed Room Shapes](t09-p01-flooring-cost-estimator-for-mixed-room-shapes/src/flooring/shapes.py) | Call `area()` on different shapes | `python -m flooring.shapes` |
| 9.2 | [Checkout with Card, UPI and Wallet](t09-p02-checkout-with-card-upi-and-wallet/src/checkout_demo/payments.py) | Call `pay()` through duck typing | `python -m checkout_demo.payments` |
| 9.3 | [Report Exporters Using ABC and a Factory](t09-p03-report-exporters-using-abc-and-a-factory/src/report_exporters/exporters.py) | Abstract exporters and an output-format factory | `python -m report_exporters.exporters` |
| 9.4 | [Airline Dynamic Pricing Strategies](t09-p04-airline-dynamic-pricing-strategies/src/airline_pricing/strategies.py) | Apply interchangeable pricing strategies | `python -m airline_pricing.strategies` |
| 9.5 | [Multi-Country Tax Calculators](t09-p05-multi-country-tax-calculators/src/country_tax/taxes.py) | Register country tax policies and reuse Money | `python -m country_tax.taxes` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/09-polymorphism
cd t09-p01-flooring-cost-estimator-for-mixed-room-shapes/src
python -m flooring.shapes
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Reusing Money

Question 9.5 includes the Money implementation from Question 7.5 so this branch can run independently. Country policy objects are registered with decorators, and `tax_for()` calls the selected object's `tax()` method.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
