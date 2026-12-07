"""11.5 · Order Fulfillment with Rollback of Completed Steps · Hard
Industry scenario: Fulfilling an order reserves stock, charges the card and creates a shipment.
If shipment creation fails, the customer must be refunded and the stock released.
Task: Implement a Saga runner. Each step has an action and a compensate. On failure, run the
compensations of the completed steps in reverse order, recording a log. Compensation failures
are logged and do not stop the others.
Sample Input:
steps = [('reserve_stock', ok), ('charge_card', ok), ('create_shipment', fail)]
 run_saga(steps)

Sample Output:
['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED',
  'refund:ok', 'release_stock:ok']
Industry skill learned: Compensating transactions, the standard answer to failures across
microservices.

Solution notes:
The sample abbreviates the compensation details. The optional compensations
dictionary maps each step to (undo_name, undo_action); defaults make the exact
sample input work. The runner stores undo operations after successful actions
and calls them in reverse order on failure. The examples are local simulations.
"""


def ok():
    pass


def fail():
    raise RuntimeError("Simulated step failure")


def run_saga(steps, compensations=None):
    if compensations is None:
        compensations = {
            "reserve_stock": ("release_stock", ok),
            "charge_card": ("refund", ok),
            "create_shipment": ("cancel_shipment", ok),
        }
    completed: list = []
    log = []
    for name, action in steps:
        try:
            undo_name, undo = compensations[name]
            action()
        except Exception:
            log.append(f"{name}:FAILED")
            for undo_name, undo in reversed(completed):
                try:
                    undo()
                except Exception:
                    log.append(f"{undo_name}:FAILED")
                else:
                    log.append(f"{undo_name}:ok")
            return log
        completed.append((undo_name, undo))
        log.append(f"{name}:ok")
    return log


if __name__ == "__main__":
    names = ["reserve_stock", "charge_card", "create_shipment"]
    failing_step = input(
        "Fail step (reserve_stock/charge_card/create_shipment/none): "
    ).strip()
    if failing_step not in names + ["none"]:
        print("Choose one of the listed steps or none")
    else:
        steps = [(name, fail if name == failing_step else ok) for name in names]
        print(run_saga(steps))
