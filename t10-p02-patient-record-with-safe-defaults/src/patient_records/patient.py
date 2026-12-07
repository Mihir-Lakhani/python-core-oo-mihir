"""10.2 · Patient Record with Safe Defaults · Easy
Industry scenario: A clinic system once showed one patient's allergies on another patient's
chart, because a list was shared as a default value.
Task: Create Patient(name, age, allergies) as a dataclass where allergies defaults to an empty list
using field(default_factory=list). Prove that two patients do not share the list.
Sample Input:
p1 = Patient('Asha', 34)
 p1.allergies.append('penicillin')
 p2 = Patient('Ravi', 41)
 print(p1)
 print(p2.allergies)
Sample Output:
Patient(name='Asha', age=34, allergies=['penicillin'])
 []
Industry skill learned: The mutable default trap and default_factory.
"""

from dataclasses import dataclass, field


@dataclass
class Patient:
    """Each patient receives a separate default allergy list."""

    name: str
    age: int
    allergies: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Patient name is required")
        if type(self.age) is not int or self.age < 0:
            raise ValueError("Age must be a non-negative integer")


if __name__ == "__main__":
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
