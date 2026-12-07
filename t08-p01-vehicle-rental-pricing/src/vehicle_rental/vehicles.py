"""8.1 · Vehicle Rental Pricing · Easy
Industry scenario: A rental company offers cars and bikes. Cars need mandatory insurance
per day; bikes do not.
Task: Create base class Vehicle(name, daily_rate) with rent_cost(days). Subclass Car (adds
insurance of 300 per day) and Bike. Car daily rate is 2000 and bike daily rate is 500.
Sample Input:
Car('Swift').rent_cost(3)
 Bike('Splendor').rent_cost(3)
Sample Output:
6900
 1500
Industry skill learned: Basic inheritance and method overriding.
"""


class Vehicle:
    """Common rental data and per-day pricing."""

    def __init__(self, name, daily_rate):
        if not name.strip() or daily_rate < 0:
            raise ValueError("A name and a non-negative daily rate are required")
        self.name = name
        self.daily_rate = daily_rate

    def rent_cost(self, days):
        if type(days) is not int or days <= 0:
            raise ValueError("Days must be a positive integer")
        return self.daily_rate * days


class Car(Vehicle):
    """A car adds mandatory daily insurance to the base rental."""

    INSURANCE_PER_DAY = 300

    def __init__(self, name):
        super().__init__(name, daily_rate=2000)

    def rent_cost(self, days):
        return super().rent_cost(days) + self.INSURANCE_PER_DAY * days


class Bike(Vehicle):
    """A bike uses the inherited rental calculation without insurance."""

    def __init__(self, name):
        super().__init__(name, daily_rate=500)


if __name__ == "__main__":
    try:
        kind = input("Vehicle (car/bike): ").strip().lower()
        name = input("Vehicle name: ")
        days = int(input("Days: "))
        vehicle: Vehicle
        if kind == "car":
            vehicle = Car(name)
        elif kind == "bike":
            vehicle = Bike(name)
        else:
            raise ValueError("Choose car or bike")
        print(f"{vehicle.rent_cost(days):g}")
    except ValueError as error:
        print("Invalid input:", error)
