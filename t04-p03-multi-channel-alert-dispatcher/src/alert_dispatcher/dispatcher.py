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


def notify(channel, message, *recipients, priority="normal", **metadata):
    """Create one dispatch dictionary for each recipient."""
    if not channel.strip() or not message.strip() or not priority.strip():
        raise ValueError("Channel, message, and priority are required")
    if "to" in metadata or "msg" in metadata:
        raise ValueError("Metadata cannot replace the recipient or message")

    records = []

    for recipient in recipients:
        if not recipient.strip():
            raise ValueError("Recipients cannot be empty")

        record = {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
        }
        record.update(metadata)
        records.append(record)

    return records


if __name__ == "__main__":
    try:
        channel = input("Channel: ")
        message = input("Message: ")
        recipients = input("Recipients (space-separated): ").split()
        priority = input("Priority [normal]: ") or "normal"

        metadata = {}
        count = int(input("Number of metadata fields: "))
        if count < 0:
            raise ValueError("Metadata count cannot be negative")

        for i in range(count):
            key = input(f"Metadata {i + 1} key: ").strip()
            if not key or key in ("channel", "message", "priority", "to", "msg"):
                raise ValueError("Enter a non-empty, non-reserved metadata key")
            metadata[key] = input("Value: ")

        result = notify(channel, message, *recipients, priority=priority, **metadata)
        print(result)
    except (ValueError, TypeError) as error:
        print("Invalid input:", error)
