"""3.4 - Cinema Seat Availability Grid - Intermediate

Industry scenario:
    A ticketing platform stores a seat map as a 2D list where 1 means booked
    and 0 means free. It must list free seats and show how full each row is.

Task:
    Use nested comprehensions to flatten the grid into free seat labels
    (row letter plus seat number) and compute row occupancy percentages.
    Use zip(*grid) for column occupancy.

Sample input:
    grid = [[1, 0, 1],
            [0, 0, 1],
            [1, 1, 0]]

Sample output:
    free = ['A2', 'B1', 'B2', 'C3']
    row_occupancy = [66.7, 33.3, 66.7]

Industry skill learned:
    Nested comprehensions and 2D data handling.
"""


def row_label(index: int) -> str:
    """Return spreadsheet-style row letters: A through Z, then AA, AB, etc."""
    if index < 0:
        raise ValueError("Row index cannot be negative")
    label = ""
    number = index + 1
    while number:
        number, remainder = divmod(number - 1, 26)
        label = chr(65 + remainder) + label
    return label


def seat_availability(
    grid: list[list[int]],
) -> tuple[list[str], list[float], list[float]]:
    """Return free seat labels and row/column occupancy percentages."""
    if not grid:
        return [], [], []
    width = len(grid[0])
    if width == 0 or any(len(row) != width for row in grid):
        raise ValueError("The seat grid must be rectangular with non-empty rows")
    if any(type(seat) is not int or seat not in (0, 1) for row in grid for seat in row):
        raise ValueError("Seats must be 0 (free) or 1 (booked)")

    free = [
        f"{row_label(i)}{j + 1}"
        for i, row in enumerate(grid)
        for j, seat in enumerate(row)
        if seat == 0
    ]
    row_occupancy = [round(sum(row) / width * 100, 1) for row in grid]
    column_occupancy = [
        round(sum(column) / len(grid) * 100, 1) for column in zip(*grid)
    ]
    return free, row_occupancy, column_occupancy


def main() -> None:
    """Read a binary seat grid and print seat availability."""
    try:
        rows = int(input("Number of rows: "))
        columns = int(input("Seats per row: "))
        if rows <= 0 or columns <= 0:
            raise ValueError("Rows and columns must be positive")
        grid = []
        for i in range(rows):
            row = [
                int(value)
                for value in input(
                    f"Row {row_label(i)} (0/1, space-separated): "
                ).split()
            ]
            if len(row) != columns:
                raise ValueError("Each row must contain the specified number of seats")
            grid.append(row)
        free, row_occupancy, column_occupancy = seat_availability(grid)
        print("free =", free)
        print("row_occupancy =", row_occupancy)
        print("column_occupancy =", column_occupancy)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
