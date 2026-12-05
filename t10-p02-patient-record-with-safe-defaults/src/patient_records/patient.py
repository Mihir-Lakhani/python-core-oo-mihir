"""1"""

from dataclasses import dataclass, field


@dataclass
class Patient:
    """Each patient receives a separate default allergy list."""

    name: str
    age: int
    allergies: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Patient name is required")
        if type(self.age) is not int or self.age < 0:
            raise ValueError("Age must be a non-negative integer")


def main() -> None:
    """Add allergies to one patient and show the other default list is empty."""
    try:
        first = Patient(
            input("First patient name: "), int(input("First patient age: "))
        )
        second = Patient(
            input("Second patient name: "), int(input("Second patient age: "))
        )
        text = input("Allergies for the first patient (comma-separated): ")
        first.allergies.extend(
            [allergy.strip() for allergy in text.split(",") if allergy.strip()]
        )
        print(first)
        print(second.allergies)
        print("Separate default lists:", first.allergies is not second.allergies)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
