"""1.4 - Type-Safe Courier Rate Calculator - Intermediate

Industry scenario:
    A logistics company had an outage when a developer passed 'overnight'
    as a service type that did not exist. The fix was strict typing so that
    the mistake is caught before deployment.

Task:
    Implement a function with this signature:
        ship_cost(
            service: Literal['standard', 'express'],
            weight_kg: float,
            zone: Literal['local', 'national'],
            insured: bool = False,
        ) -> Decimal

    Rates:
        Standard: base 40 plus 12 per kg.
        Express: base 90 plus 20 per kg.
        National zone: multiply by 1.5.
        Insurance: add 2 percent.

    Run mypy and show it rejecting an invalid service.
    A call with 'overnight' must fail mypy.

Sample input:
    ship_cost('express', 2.5, 'national', insured=True)

Sample output:
    Decimal('214.20')

Sample calculation (provided in the question):
    (90 + 2.5 * 20) = 140
    140 * 1.5 = 210
    210 plus 2 percent = 214.20

Industry skill learned:
    Using Literal, Optional, and static analysis as a safety net in a
    dynamic language.
"""

from decimal import Decimal
from typing import Literal


def ship_cost(
        service: Literal["standard", "express"],
        weight_kg: float,
        zone: Literal["local", "national"],
        insured: bool = False,
) -> Decimal:
    """Calculate the courier charge."""
    weight = Decimal(str(weight_kg))

    if weight < 0:
        raise ValueError("Weight cannot be negative")

    if service == "standard":
        cost = Decimal("40") + weight * Decimal("12")
    elif service == "express":
        cost = Decimal("90") + weight * Decimal("20")
    else:
        raise ValueError("Invalid service")

    if zone == "national":
        cost = cost * Decimal("1.5")
    elif zone != "local":
        raise ValueError("Invalid zone")

    if insured:
        cost = cost * Decimal("1.02")

    return cost.quantize(Decimal("0.01"))

ship_cost("overnight", 23, "national")