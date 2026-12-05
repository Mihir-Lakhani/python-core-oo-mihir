"""4.3 - Multi-Channel Alert Dispatcher - Intermediate

Industry scenario:
    An operations team sends the same alert to many on-call engineers through
    different channels, sometimes with metadata such as region or ticket ID.

Task:
    Write notify(channel, message, *recipients, priority='normal', **metadata)
    returning one dispatch record per recipient.
    Metadata must be copied into every record.

Sample input:
    notify('sms', 'Server down', 'ops1', 'ops2', priority='high', region='south')

Sample output:
    [{'channel': 'sms', 'to': 'ops1', 'msg': 'Server down',
      'priority': 'high', 'region': 'south'},
     {'channel': 'sms', 'to': 'ops2', 'msg': 'Server down',
      'priority': 'high', 'region': 'south'}]

Industry skill learned:
    *args and **kwargs for flexible internal APIs.
"""

from copy import deepcopy


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[dict[str, object]]:
    """Build independent dispatch records; no external messages are sent."""
    if not channel.strip() or not message.strip() or not priority.strip():
        raise ValueError("Channel, message, and priority are required")
    if {"channel", "to", "msg", "priority"}.intersection(metadata):
        raise ValueError("Metadata cannot replace dispatch fields")
    records: list[dict[str, object]] = []
    for recipient in recipients:
        if not recipient.strip():
            raise ValueError("Recipients cannot be empty")
        record: dict[str, object] = {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
        }
        record.update(deepcopy(metadata))
        records.append(record)
    return records


def main() -> None:
    """Read an alert and show the dispatch records."""
    try:
        channel = input("Channel: ").strip()
        message = input("Message: ")
        recipients = input("Recipients (space-separated): ").split()
        priority = input("Priority [normal]: ").strip() or "normal"
        count = int(input("Number of metadata fields: "))
        if count < 0:
            raise ValueError("Metadata count cannot be negative")
        metadata: dict[str, object] = {}
        for i in range(count):
            key = input(f"Metadata {i + 1} key: ").strip()
            if not key or key in {"channel", "message", "recipients", "priority"}:
                raise ValueError("A non-reserved metadata key is required")
            metadata[key] = input("Value: ")
        print(notify(channel, message, *recipients, priority=priority, **metadata))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
