# Feature 01: Syntax, Dynamic Typing, and Type Hints

Practice Python expressions, numeric calculations, input handling, and type hints using billing, payroll, pricing, shipping, and webhook examples.

Branch: `feature/01-syntax-dynamic-typing-type-hints`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Variables, arithmetic, numeric types, and f-string formatting.
- `Decimal` values for money and normalization of mixed input types.
- Union types, `Literal`, `TypedDict`, and optional dictionary fields.
- Static checks with mypy and runtime validation of external data.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 1.1 | [Electricity Bill by Tariff Slabs](t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/bill.py) | Tariff slabs and formatted bill output | `python -m electricity_bill.bill` |
| 1.2 | [Employee Payslip Generator](t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py) | Salary percentages and deductions | `python -m employee_payslip.payslip` |
| 1.3 | [Normalizing Vendor Price Feeds](t01-p03-normalizing-vendor-price-feeds/src/vendor_prices/prices.py) | Type checks, string cleanup, and `Decimal` | `python -m vendor_prices.prices` |
| 1.4 | [Type-Safe Courier Rate Calculator](t01-p04-type-safe-courier-rate-calculator/src/courier_rates/courier.py) | `Literal` choices and static type checking | `python -m mypy courier_rates/courier.py` |
| 1.5 | [Webhook Payload Validator Using Type Hints](t01-p05-webhook-payload-validator-using-type-hints/src/payment_webhook/validator.py) | `TypedDict` schemas and runtime validation | `python -m payment_webhook.validator` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/01-syntax-dynamic-typing-type-hints
cd t01-p01-electricity-bill-by-tariff-slabs/src
python -m electricity_bill.bill
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Type-checking example

Question 1.4 deliberately ends with an invalid `overnight` service call. With mypy installed in your chosen environment, run the table's type-checking command to see it rejected. Replace that demonstration call with a valid service before running the module normally.

The runtime validator in Question 1.5 checks data explicitly; type hints alone do not validate incoming values.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
