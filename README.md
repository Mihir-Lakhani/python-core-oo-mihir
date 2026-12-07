# Feature 11: Exception Handling

Handle errors deliberately, keep useful work after partial failures, clean up resources, and undo completed steps when a later action fails.

Branch: `feature/11-exception-handling`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- Specific exceptions and `try/except/else`.
- Custom exceptions, with, and `try/finally` cleanup.
- Exception hierarchies, `raise from`, and private error logging.
- `ExceptionGroup`, `except*`, and compensating rollback.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 11.1 | [ATM Withdrawal Flow](t11-p01-atm-withdrawal-flow/src/atm/withdrawal.py) | Friendly messages with `try/except/else` | `python -m atm.withdrawal` |
| 11.2 | [Safe CSV Upload Processing with Clean-up](t11-p02-safe-csv-upload-processing-with-clean-up/src/csv_upload/payments.py) | Row-level errors and guaranteed lock cleanup | `python -m csv_upload.payments` |
| 11.3 | [Consistent API Error Responses](t11-p03-consistent-api-error-responses/src/api_errors/errors.py) | Public error responses and exception chaining | `python -m api_errors.errors` |
| 11.4 | [Bulk Customer Import with ExceptionGroup](t11-p04-bulk-customer-import-with-exceptiongroup/src/customer_import/customers.py) | Collect errors and handle them with `except*` | `python -m customer_import.customers` |
| 11.5 | [Order Fulfillment with Rollback of Completed Steps](t11-p05-order-fulfillment-with-rollback-of-completed-steps/src/order_saga/saga.py) | Reverse completed steps and continue after undo errors | `python -m order_saga.saga` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/11-exception-handling
cd t11-p01-atm-withdrawal-flow/src
python -m atm.withdrawal
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Input examples

For Question 11.2, create a CSV file with these contents and supply its path when prompted:

```csv
id,amount
1,100
2,abc
3,300
```

For Question 11.4, paste this JSON list when prompted:

```json
[{"id": 1, "age": 30}, {"id": 2, "age": -5}, {"id": 3}, {"id": 4, "age": "x"}]
```

`import_customers()` reports the valid IDs and both error groups, then returns the valid IDs.

For Question 11.5, enter `create_shipment` to reproduce the sample rollback, or `none` to let every step succeed. The optional compensation mapping allows other step and undo functions.

Question 11.3 logs the simulated original error separately from the public response. The timeout and order-fulfillment examples use local simulations.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
