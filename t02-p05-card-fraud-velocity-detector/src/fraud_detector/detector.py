"""2.5 - Card Fraud Velocity Detector - Hard

Industry scenario:
    A payments company flags a card when it makes more than 3 transactions
    within 60 seconds, or uses 3 or more distinct devices within 10 minutes.

Task:
    Process transactions in time order using a dict of deque per card
    (sliding windows) and sets for devices.
    Emit the first transaction that breaks each rule.

Sample input (txn_id, card, device, timestamp_seconds):
    [('T1', 'C1', 'D1', 0), ('T2', 'C1', 'D1', 10),
     ('T3', 'C1', 'D1', 20), ('T4', 'C1', 'D1', 30),
     ('T5', 'C2', 'D1', 35), ('T6', 'C2', 'D2', 100),
     ('T7', 'C2', 'D3', 200)]

Sample output:
    [('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]

Industry skill learned:
    Sliding-window rules, the backbone of fraud and rate-limit systems,
    and picking deque over list.
"""

from collections import deque


def detect_fraud(
    transactions: list[tuple[str, str, str, int]],
) -> list[tuple[str, str]]:
    """Return the first violation of each rule for each card.

    Transactions are processed in timestamp order. The windows include
    events exactly 60 seconds or 600 seconds before the current event.
    """
    transaction_windows: dict[str, deque[int]] = {}
    device_windows: dict[str, deque[tuple[int, str]]] = {}
    velocity_flagged: set[str] = set()
    device_flagged: set[str] = set()
    alerts: list[tuple[str, str]] = []

    ordered = sorted(transactions, key=lambda transaction: transaction[3])

    for txn_id, card, device, timestamp in ordered:
        if timestamp < 0:
            raise ValueError("Timestamps cannot be negative")

        if card not in transaction_windows:
            transaction_windows[card] = deque()
            device_windows[card] = deque()

        recent_transactions = transaction_windows[card]
        recent_devices = device_windows[card]

        # Keep only transactions in the current 60-second window.
        while recent_transactions and recent_transactions[0] < timestamp - 60:
            recent_transactions.popleft()

        recent_transactions.append(timestamp)

        if len(recent_transactions) > 3 and card not in velocity_flagged:
            alerts.append((txn_id, "VELOCITY"))
            velocity_flagged.add(card)

        # Keep only device visits in the current 10-minute window.
        while recent_devices and recent_devices[0][0] < timestamp - 600:
            recent_devices.popleft()

        recent_devices.append((timestamp, device))
        devices = {device_id for _, device_id in recent_devices}

        if len(devices) >= 3 and card not in device_flagged:
            alerts.append((txn_id, "DEVICE_HOPPING"))
            device_flagged.add(card)

    return alerts


if __name__ == "__main__":
    try:
        count = int(input("Number of transactions: "))

        if count < 0:
            raise ValueError("Number of transactions cannot be negative")

        transactions: list[tuple[str, str, str, int]] = []

        for i in range(count):
            print(f"Transaction {i + 1}:")
            txn_id = input("Transaction ID: ").strip()
            card = input("Card ID: ").strip()
            device = input("Device ID: ").strip()

            if not txn_id or not card or not device:
                raise ValueError("Transaction, card, and device IDs are required")

            timestamp = int(input("Timestamp in seconds: "))

            if timestamp < 0:
                raise ValueError("Timestamps cannot be negative")

            transactions.append((txn_id, card, device, timestamp))

        print(detect_fraud(transactions))

    except ValueError as error:
        print("Invalid input:", error)
