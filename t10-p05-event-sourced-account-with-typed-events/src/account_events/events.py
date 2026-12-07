"""10.5 · Event-Sourced Account with Typed Events · Hard
Industry scenario: A bank stores every account change as an immutable event so that
auditors can replay history. Events are serialized to JSON for the event store and rebuilt later.
Task: Create frozen, slotted, keyword-only dataclasses Deposited and Withdrawn. Write to_dict
and from_dict using a type registry, and replay(events) -> int that derives the balance. Unknown
event types raise UnknownEventError.
Sample Input:
events = [Deposited(account_id='A1', amount=500), Withdrawn(account_id='A1',
amount=200)]
 print(replay(events))
 print([to_dict(e) for e in events])
Sample Output:
300
 [{'type': 'Deposited', 'account_id': 'A1', 'amount': 500},
  {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
Industry skill learned: Event sourcing with frozen, slots, kw_only and round-trip serialization.

Solution notes:
The registry selects the dataclass during deserialization; no eval is used.
Amounts are positive integers, while replay applies the event's credit/debit
direction. Replay is a projection, not a withdrawal-authorization function,
and can produce a negative balance. Mixed-account histories are rejected.
Frozen fields, slots, and keyword-only construction are all demonstrated.

"""

import json
from dataclasses import asdict, dataclass


class UnknownEventError(ValueError):
    """Raised when an event type has no entry in the type registry."""


def validate_event(account_id, amount):
    if not isinstance(account_id, str) or not account_id.strip():
        raise ValueError("Account ID must be a non-empty string")
    if type(amount) is not int or amount <= 0:
        raise ValueError("Event amount must be a positive integer")


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    """An immutable credit event."""

    account_id: str
    amount: int

    def __post_init__(self):
        validate_event(self.account_id, self.amount)


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    """An immutable debit event."""

    account_id: str
    amount: int

    def __post_init__(self):
        validate_event(self.account_id, self.amount)


EVENT_TYPES = {"Deposited": Deposited, "Withdrawn": Withdrawn}


def to_dict(event):
    if type(event) not in EVENT_TYPES.values():
        raise UnknownEventError("Unknown event type: " + type(event).__name__)
    return {"type": type(event).__name__, **asdict(event)}


def from_dict(data):
    name = data.get("type")
    if not isinstance(name, str) or name not in EVENT_TYPES:
        raise UnknownEventError(f"Unknown event type: {name!r}")
    if set(data) != {"type", "account_id", "amount"}:
        raise ValueError("Event requires exactly type, account_id, and amount")
    account_id = data["account_id"]
    amount = data["amount"]
    if not isinstance(account_id, str) or type(amount) is not int:
        raise ValueError("Event requires a string account_id and integer amount")
    return EVENT_TYPES[name](account_id=account_id, amount=amount)


def replay(events) -> int:
    balance = 0
    account_id = None
    for event in events:
        if type(event) not in EVENT_TYPES.values():
            raise UnknownEventError("Unknown event type: " + type(event).__name__)
        if account_id is None:
            account_id = event.account_id
        elif account_id != event.account_id:
            raise ValueError("Replay history must belong to one account")
        if isinstance(event, Deposited):
            balance += event.amount
        else:
            balance -= event.amount
    return balance


if __name__ == "__main__":
    try:
        account_id = input("Account ID: ")
        count = int(input("Number of events: "))
        if count < 0:
            raise ValueError("Event count cannot be negative")
        events = []
        for i in range(count):
            kind = input(f"Event {i + 1} (Deposited/Withdrawn): ").strip()
            amount = int(input("Amount: "))
            events.append(
                from_dict({"type": kind, "account_id": account_id, "amount": amount})
            )
        stored = [to_dict(event) for event in events]
        print(replay(events))
        print(stored)
        restored = [from_dict(data) for data in json.loads(json.dumps(stored))]
        print("Replayed JSON balance:", replay(restored))
    except ValueError as error:
        print(type(error).__name__ + ":", error)
