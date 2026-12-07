# Feature 03: Comprehensions

Build filtered and transformed collections with comprehensions, then use a generator when a result can be processed without storing every item.

Branch: `feature/03-comprehensions`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- List comprehensions with filtering and transformations.
- Dictionary and set comprehensions.
- Nested comprehensions for two-dimensional data.
- Generator expressions and incremental aggregation.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 3.1 | [In-Stock Product Listing](t03-p01-in-stock-product-listing/src/product_listing/listing.py) | Filter products and transform names | `python -m product_listing.listing` |
| 3.2 | [Department-wise Salary Revision](t03-p02-department-wise-salary-revision/src/salary_revision/revision.py) | Create revised salary dictionaries | `python -m salary_revision.revision` |
| 3.3 | [Suspicious IP Extraction from Server Logs](t03-p03-suspicious-ip-extraction-from-server-logs/src/log_analysis/logs.py) | Collect unique matching IP addresses | `python -m log_analysis.logs` |
| 3.4 | [Cinema Seat Availability Grid](t03-p04-cinema-seat-availability-grid/src/cinema_seats/seats.py) | Build nested seating collections | `python -m cinema_seats.seats` |
| 3.5 | [Memory-Efficient Revenue Aggregation](t03-p05-memory-efficient-revenue-aggregation/src/revenue_aggregation/revenue.py) | Aggregate revenue with generators | `python -m revenue_aggregation.revenue` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/03-comprehensions
cd t03-p01-in-stock-product-listing/src
python -m product_listing.listing
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
