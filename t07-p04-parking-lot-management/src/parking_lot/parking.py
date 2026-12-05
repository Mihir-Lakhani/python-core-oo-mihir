"""7.4 · Parking Lot Management · Intermediate
Industry scenario: A mall parking system issues tickets, tracks free slots and charges Rs. 30
per hour when a car leaves.
Task: Create ParkingLot(capacity) with park(plate) -> ticket_id, leave(ticket_id, hours) -> fee, and read-
only property available_slots. A full lot raises LotFullError; an unknown ticket raises InvalidTicketError.
Ticket IDs increase from 1.
Sample Input:
lot = ParkingLot(2)
 lot.park('TN01AB1234')
 lot.park('TN02CD5678')
 lot.park('TN03EF9999')
 lot.leave(1, hours=3)
 print(lot.available_slots)
Sample Output:
1
 2
 LotFullError: No free slots
 90
 1
Industry skill learned: Stateful object design, custom exceptions and encapsulated
invariants.
"""

from math import isfinite


class LotFullError(Exception):
    """Raised when no parking slot is available."""


class InvalidTicketError(Exception):
    """Raised when a ticket is unknown or has already been used to leave."""


class ParkingLot:
    """Issue increasing ticket IDs and keep slot availability consistent."""

    RATE_PER_HOUR = 30

    def __init__(self, capacity: int) -> None:
        if type(capacity) is not int or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._tickets: dict[int, str] = {}
        self._next_ticket = 1

    @property
    def available_slots(self) -> int:
        """Return currently unoccupied slots; this property has no setter."""
        return self._capacity - len(self._tickets)

    def park(self, plate: str) -> int:
        """Park a car and return its new ticket ID."""
        if not plate.strip():
            raise ValueError("Plate cannot be empty")
        if plate in self._tickets.values():
            raise ValueError("This vehicle is already parked")
        if self.available_slots == 0:
            raise LotFullError("No free slots")
        ticket = self._next_ticket
        self._tickets[ticket] = plate
        self._next_ticket += 1
        return ticket

    def leave(self, ticket_id: int, hours: float) -> float:
        """Validate the ticket and hours before freeing its slot."""
        if ticket_id not in self._tickets:
            raise InvalidTicketError("Unknown ticket")
        if not isfinite(hours) or hours < 0:
            raise ValueError("Hours must be finite and non-negative")
        fee = round(hours * self.RATE_PER_HOUR, 2)
        del self._tickets[ticket_id]
        return fee


def main() -> None:
    """Run a small command-driven parking lot."""
    try:
        lot = ParkingLot(int(input("Capacity: ")))
        count = int(input("Number of operations: "))
        if count < 0:
            raise ValueError("Operation count cannot be negative")
        for _ in range(count):
            try:
                action = input("Operation (park/leave/slots): ").strip().lower()
                if action == "park":
                    print(lot.park(input("Plate: ").strip()))
                elif action == "leave":
                    ticket = int(input("Ticket ID: "))
                    hours = float(input("Hours: "))
                    print(f"{lot.leave(ticket, hours):g}")
                elif action == "slots":
                    print(lot.available_slots)
                else:
                    raise ValueError("Unknown operation")
            except (ValueError, LotFullError, InvalidTicketError) as error:
                print(type(error).__name__ + ":", error)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
