"""2.2 - Delivery Route Waypoints with Tuples - Easy

Industry scenario:
    A food-delivery app stores each stop as a latitude and longitude pair
    that must not be changed accidentally by other code.

Task:
    Given a list of coordinate tuples, unpack the start and end points and
    compute the bounding box (min_lat, max_lat, min_lon, max_lon).
    Show that modifying a tuple raises TypeError.

Sample input:
    [(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]

Sample output:
    start = (13.08, 80.27)
    end = (12.97, 80.22)
    bounding_box = (12.97, 13.08, 80.2, 80.27)

Industry skill learned:
    Immutability for safe domain values and tuple unpacking.
"""


def process_waypoints(
    points: list[tuple[float, float]],
) -> tuple[
    tuple[float, float],
    tuple[float, float],
    tuple[float, float, float, float],
]:
    """Return the route's start, end, and coordinate bounding box."""
    if not points:
        raise ValueError("The route must have at least one waypoint")

    start_lat, start_lon = points[0]
    end_lat, end_lon = points[-1]

    min_lat = start_lat
    max_lat = start_lat
    min_lon = start_lon
    max_lon = start_lon

    for latitude, longitude in points:
        min_lat = min(min_lat, latitude)
        max_lat = max(max_lat, latitude)
        min_lon = min(min_lon, longitude)
        max_lon = max(max_lon, longitude)

    start = (start_lat, start_lon)
    end = (end_lat, end_lon)
    bounding_box = (min_lat, max_lat, min_lon, max_lon)

    return start, end, bounding_box


if __name__ == "__main__":
    try:
        count = int(input("Number of waypoints: "))

        if count <= 0:
            raise ValueError("The route must have at least one waypoint")

        waypoints: list[tuple[float, float]] = []

        for i in range(count):
            latitude = float(input(f"Waypoint {i + 1} latitude: "))
            longitude = float(input(f"Waypoint {i + 1} longitude: "))
            waypoints.append((latitude, longitude))

        start, end, bounding_box = process_waypoints(waypoints)

        print("start =", start)
        print("end =", end)
        print("bounding_box =", bounding_box)

        # Deliberately try to change a tuple to demonstrate immutability.
        try:
            start[0] = 0.0  # type: ignore[index]
        except TypeError as error:
            print("Tuple modification raises TypeError:", error)

    except ValueError as error:
        print("Invalid input:", error)

