"""9.1 · Flooring Cost Estimator for Mixed Room Shapes · Easy
Industry scenario: An interior-design firm estimates tiling cost for rooms shaped as rectangles,
circles (round alcoves) and triangles (corner nooks).
Task: Create Shape with area() and subclasses Rectangle, Circle, Triangle. Write
estimate_cost(shapes, rate_per_sqm) that works for any shape without checking its type.
Sample Input:
shapes = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
 estimate_cost(shapes, rate_per_sqm=50)
Sample Output:
areas = [20.0, 12.57, 9.0]
 total_area = 41.57
 cost = 2078.32
Industry skill learned: Method overriding and writing code against a common interface.
"""

from abc import ABC, abstractmethod
from math import pi


def positive_dimension(value):
    if value <= 0:
        raise ValueError("Dimensions must be positive")
    return value


class Shape(ABC):
    """The only interface the estimator needs from a room shape."""

    @abstractmethod
    def area(self):
        raise NotImplementedError


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = positive_dimension(length)
        self.width = positive_dimension(width)

    def area(self):
        return float(self.length * self.width)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = positive_dimension(radius)

    def area(self):
        return pi * self.radius**2


class Triangle(Shape):

    def __init__(self, base, height):
        self.base = positive_dimension(base)
        self.height = positive_dimension(height)

    def area(self):
        return self.base * self.height / 2


def estimate_cost(shapes, rate_per_sqm):
    if rate_per_sqm < 0:
        raise ValueError("Rate must be non-negative")
    areas = [shape.area() for shape in shapes]
    total_area = sum(areas)
    return (
        [round(area, 2) for area in areas],
        round(total_area, 2),
        round(total_area * rate_per_sqm, 2),
    )


if __name__ == "__main__":
    try:
        count = int(input("Number of rooms: "))
        if count < 0:
            raise ValueError("Room count cannot be negative")
        shapes: list[Shape] = []
        for i in range(count):
            kind = input(f"Room {i + 1} (rectangle/circle/triangle): ").strip().lower()
            if kind == "rectangle":
                shapes.append(
                    Rectangle(float(input("Length: ")), float(input("Width: ")))
                )
            elif kind == "circle":
                shapes.append(Circle(float(input("Radius: "))))
            elif kind == "triangle":
                shapes.append(
                    Triangle(float(input("Base: ")), float(input("Height: ")))
                )
            else:
                raise ValueError("Unknown room shape")
        rate = float(input("Rate per square metre: "))
        areas, total_area, cost = estimate_cost(shapes, rate)
        print("areas =", areas)
        print("total_area =", total_area)
        print("cost =", cost)
    except ValueError as error:
        print("Invalid input:", error)
