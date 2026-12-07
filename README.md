# Feature 02: Lists, Tuples, Dictionaries, and Sets

Choose a suitable collection for queues, route coordinates, stock records, recommendations, and transaction histories.

Branch: `feature/02-list-tuple-dict-set`

[Repository overview and all features](https://github.com/Mihir-Lakhani/python-core-oo-mihir/blob/main/README.md)

## Concepts covered

- List methods for adding, inserting, removing, and serving items.
- Tuples, unpacking, and coordinate calculations.
- Dictionary lookups, updates, and combining records.
- Set operations and grouping records for fraud checks.

## Questions and solutions

Each solution file starts with the full question, followed by the implementation.

| Question | Exercise | Main practice | Run from its `src` directory |
| --- | --- | --- | --- |
| 2.1 | [Hospital OPD Queue Manager](t02-p01-hospital-opd-queue-manager/src/opd_queue/queue_manager.py) | List-based queues and tuple commands | `python -m opd_queue.queue_manager` |
| 2.2 | [Delivery Route Waypoints with Tuples](t02-p02-delivery-route-waypoints-with-tuples/src/delivery_route/waypoints.py) | Tuple coordinates and unpacking | `python -m delivery_route.waypoints` |
| 2.3 | [Multi-Warehouse Stock Consolidation](t02-p03-multi-warehouse-stock-consolidation/src/stock_merge/merge.py) | Dictionary-based stock aggregation | `python -m stock_merge.merge` |
| 2.4 | [Social Network Follow Suggestions](t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py) | Set differences and mutual connections | `python -m follow_suggestions.suggestions` |
| 2.5 | [Card Fraud Velocity Detector](t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py) | Grouping transactions and time windows | `python -m fraud_detector.detector` |

## Run a solution

Use Python 3.11 or newer. From the repository root, select this branch and enter a question's `src` folder:

```powershell
git switch feature/02-list-tuple-dict-set
cd t02-p01-hospital-opd-queue-manager/src
python -m opd_queue.queue_manager
```

For another question, start from the repository root, enter that question's `src` folder, and use its command from the table. Most scripts ask for input; some use the sample values in the file.

## Layout

There is one README for this feature at the branch root. Each exercise has its own folder with a `src` package. The `tests` directories are placeholders where present.
