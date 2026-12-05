"""1.5 - Webhook Payload Validator Using Type Hints - Hard

Industry scenario:
    A payment provider sends JSON webhooks. Wrong field types caused
    duplicate refunds at one company. The team wants validation driven
    directly by a TypedDict so the schema lives in one place.

Task:
    Define PaymentEvent(TypedDict) with these fields:
        event_id: str
        amount: int
        currency: Literal['INR', 'USD']
        metadata: dict[str, str] (optional field)

    Write a function with this signature:
        validate(payload: dict, schema: type) -> list[str]

    Use typing.get_type_hints, get_origin, and get_args to return every
    error found.

Sample input:
    {'event_id': 123, 'amount': '500', 'currency': 'EUR'}

Sample output:
    ['event_id: expected str, got int',
     'amount: expected int, got str',
     'currency: expected one of INR, USD, got EUR']

Industry skill learned:
    Runtime validation from type hints, the idea behind Pydantic and FastAPI.
"""

from typing import (
    TypedDict,
    NotRequired,
    Literal,
    get_type_hints,
    get_origin,
    get_args,
)


class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def validate(payload: dict, schema: type) -> list[str]:
    """Return all missing-field and type errors."""
    errors: list[str] = []
    hints = get_type_hints(schema)
    required_fields = getattr(schema, "__required_keys__")

    for field, expected_type in hints.items():

        # Check whether the field is missing.
        if field not in payload:
            if field in required_fields:
                errors.append(f"{field}: missing required field")
            continue

        value = payload[field]
        origin = get_origin(expected_type)

        # Check allowed values, such as INR or USD.
        if origin is Literal:
            allowed = get_args(expected_type)

            if value not in allowed:
                choices = ", ".join(allowed)
                errors.append(
                    f"{field}: expected one of {choices}, got {value}"
                )

        # Check dictionaries and their keys and values.
        elif origin is dict:
            if type(value) is not dict:
                errors.append(
                    f"{field}: expected dict, got {type(value).__name__}"
                )
                continue

            key_type, item_type = get_args(expected_type)

            for key, item in value.items():
                if type(key) is not key_type:
                    errors.append(
                        f"{field}: key {key!r} must be {key_type.__name__}"
                    )

                if type(item) is not item_type:
                    errors.append(
                        f"{field}[{key!r}]: expected {item_type.__name__}, "
                        f"got {type(item).__name__}"
                    )

        # Check ordinary types, such as str and int.
        elif type(value) is not expected_type:
            errors.append(
                f"{field}: expected {expected_type.__name__}, "
                f"got {type(value).__name__}"
            )

    return errors