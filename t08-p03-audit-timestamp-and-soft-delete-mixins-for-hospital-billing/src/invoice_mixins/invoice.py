"""8.3 · Audit, Timestamp and Soft-Delete Mixins for Hospital Billing · Hard
Industry scenario: Compliance requires every hospital invoice to be stamped with creation
time, audited on save and soft-deleted instead of permanently removed. Several models need
the same behaviors.
Task: Build cooperative mixins TimestampMixin, AuditMixin, SoftDeleteMixin and a Base model.
Create Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base). Each save() calls super().save(). Print
the method resolution order and the order in which each step runs.

Sample Input:
inv = Invoice(invoice_id=77)
 inv.save()
 print([c.__name__ for c in Invoice.__mro__])
 print(inv.log)
Sample Output:
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
 ['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
Industry skill learned: Mixins, cooperative super() and reading the MRO, as used in Django-
style frameworks.

Solution notes:
The mixins share Base as a typed interface. C3 method resolution places Base
after all three mixins, so each super().save() advances to the next step.
Base terminates the chain; it does not call a nonexistent object.save().
"""

from collections.abc import Callable
from datetime import datetime, timezone


class Base:
    """Common state and the final persistence step in the cooperative chain."""

    def __init__(
        self, invoice_id: int, *, clock: Callable[[], datetime] | None = None
    ) -> None:
        if type(invoice_id) is not int or invoice_id <= 0:
            raise ValueError("Invoice ID must be a positive integer")
        self.invoice_id = invoice_id
        self.log: list[str] = []
        self.created_at: datetime | None = None
        self.is_deleted = False
        self.persisted = False
        self._clock = clock if clock is not None else lambda: datetime.now(timezone.utc)

    def save(self) -> None:
        """Finish the save chain without making an external database call."""
        self.persisted = True
        self.log.append("base:persisted")


class TimestampMixin(Base):
    """Record creation time on the first save attempt."""

    def save(self) -> None:
        if self.created_at is None:
            self.created_at = self._clock()
        self.log.append("timestamp:set")
        super().save()


class AuditMixin(Base):
    """Add the audit step before delegating to the next MRO class."""

    def save(self) -> None:
        self.log.append("audit:begin")
        super().save()


class SoftDeleteMixin(Base):
    """Keep deleted records in memory and refuse to persist them again."""

    def delete(self) -> None:
        self.is_deleted = True

    def save(self) -> None:
        self.log.append("softdelete:check")
        if self.is_deleted:
            raise ValueError("Cannot save a soft-deleted invoice")
        super().save()


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    """Combine all behaviors through cooperative super() calls."""


def main() -> None:
    """Create an invoice and display its MRO and save-step log."""
    try:
        invoice = Invoice(invoice_id=int(input("Invoice ID: ")))
        invoice.save()
        print([cls.__name__ for cls in Invoice.__mro__])
        print(invoice.log)
        print("Created at:", invoice.created_at)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
