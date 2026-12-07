# Feature 04: Functions

Organize calculations and reusable behaviors into functions, from simple parameters and return values to closures and decorators.

Branch: `feature/04-functions`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Parameters, defaults, return values, and tuple results.
- `*args`, `**kwargs`, and keyword arguments.
- Functions as values, closures, and reusable rules.
- Decorators for retries and time-limited caching.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 4.1 | [Forex Currency Converter](t04-p01-forex-currency-converter/src/forex/converter.py) | Function inputs, `Decimal`, and return values | `python -m forex.converter` |
| 4.2 | [Patient BMI Screening](t04-p02-patient-bmi-screening/src/bmi_screening/bmi.py) | Return multiple results as a tuple | `python -m bmi_screening.bmi` |
| 4.3 | [Multi-Channel Alert Dispatcher](t04-p03-multi-channel-alert-dispatcher/src/alert_dispatcher/dispatcher.py) | `*args`, `**kwargs`, and dispatch records | `python -m alert_dispatcher.dispatcher` |
| 4.4 | [Composable Discount Rules Engine](t04-p04-composable-discount-rules-engine/src/discount_rules/discounts.py) | Closures and functions as arguments | `python -m discount_rules.discounts` |
| 4.5 | [Resilient Exchange-Rate Client with Retry and Cache Decorators](t04-p05-resilient-exchange-rate-client/src/exchange_client/client.py) | Retry and TTL-cache decorators | `python -m exchange_client.client` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/04-functions
cd t04-p01-forex-currency-converter/src
python -m forex.converter
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
