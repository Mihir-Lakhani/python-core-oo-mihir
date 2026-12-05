"""8.4 · Escaping Class Explosion: Alerts via Composition · Hard
Industry scenario: An alerting system grew classes EmailAlert, SmsAlert, UrgentEmailAlert,
UrgentSmsAlert, UrgentSlackAlert... Each new channel or priority doubles the class count.
Task: First implement the inheritance version (at least 6 classes). Then refactor to composition:
Alert(channel, priority) where channel and priority are separate objects. Show that the same tests
pass for both and write a short note on the trade-off.
Sample Input:
Alert(channel=SmsChannel(), priority=Urgent()).send('Disk full')
 Alert(channel=EmailChannel(), priority=Normal()).send('Weekly report')
Sample Output:
SMS[URGENT]: Disk full
 EMAIL[NORMAL]: Weekly report
Industry skill learned: Prefer composition over inheritance and refactor safely under tests.

Solution notes:
Inheritance is simple for a small, fixed set of combinations, but adding
channels and priorities multiplies subclasses. Composition combines independent
objects, so a new channel or priority does not require every combination class.
verify_equivalence runs the same checks against both implementations.
"""

from typing import Protocol


class LegacyAlert:
    """Inheritance design: channel/priority combinations need subclasses."""

    channel = ""
    priority = "NORMAL"

    def send(self, message: str) -> str:
        if not message.strip():
            raise ValueError("Message cannot be empty")
        return f"{self.channel}[{self.priority}]: {message}"


class EmailAlert(LegacyAlert):
    channel = "EMAIL"


class SmsAlert(LegacyAlert):
    channel = "SMS"


class SlackAlert(LegacyAlert):
    channel = "SLACK"


class UrgentEmailAlert(EmailAlert):
    priority = "URGENT"


class UrgentSmsAlert(SmsAlert):
    priority = "URGENT"


class UrgentSlackAlert(SlackAlert):
    priority = "URGENT"


class Channel(Protocol):
    """The behavior required from any composable channel."""

    def send(self, message: str) -> str: ...


class Priority(Protocol):
    """The behavior required from any composable priority."""

    def format(self, message: str) -> str: ...


class SmsChannel:
    def send(self, message: str) -> str:
        return "SMS" + message


class EmailChannel:
    def send(self, message: str) -> str:
        return "EMAIL" + message


class SlackChannel:
    def send(self, message: str) -> str:
        return "SLACK" + message


class Normal:
    def format(self, message: str) -> str:
        return "[NORMAL]: " + message


class Urgent:
    def format(self, message: str) -> str:
        return "[URGENT]: " + message


class Alert:
    """Composition design: choose channel and priority independently."""

    def __init__(self, channel: Channel, priority: Priority) -> None:
        self.channel = channel
        self.priority = priority

    def send(self, message: str) -> str:
        """Format and deliver an alert without external service calls."""
        if not message.strip():
            raise ValueError("Message cannot be empty")
        return self.channel.send(self.priority.format(message))


def verify_equivalence() -> bool:
    """Run identical behavioral checks against all six old/new combinations."""
    pairs: list[tuple[LegacyAlert, Alert]] = [
        (EmailAlert(), Alert(EmailChannel(), Normal())),
        (SmsAlert(), Alert(SmsChannel(), Normal())),
        (SlackAlert(), Alert(SlackChannel(), Normal())),
        (UrgentEmailAlert(), Alert(EmailChannel(), Urgent())),
        (UrgentSmsAlert(), Alert(SmsChannel(), Urgent())),
        (UrgentSlackAlert(), Alert(SlackChannel(), Urgent())),
    ]
    for old, new in pairs:
        for message in ("Disk full", "Weekly report"):
            if old.send(message) != new.send(message):
                return False
    return True


def main() -> None:
    """Choose independent channel and priority objects for an alert."""
    channels: dict[str, Channel] = {
        "sms": SmsChannel(),
        "email": EmailChannel(),
        "slack": SlackChannel(),
    }
    priorities: dict[str, Priority] = {"normal": Normal(), "urgent": Urgent()}
    try:
        channel = input("Channel (sms/email/slack): ").strip().lower()
        priority = input("Priority (normal/urgent): ").strip().lower()
        if channel not in channels or priority not in priorities:
            raise ValueError("Unknown channel or priority")
        message = input("Message: ")
        print(Alert(channels[channel], priorities[priority]).send(message))
        print("Both designs pass the same checks:", verify_equivalence())
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
