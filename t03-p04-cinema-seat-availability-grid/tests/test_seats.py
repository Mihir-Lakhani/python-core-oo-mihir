import pytest

from cinema_seats.seats import row_label, seat_availability


def test_sample():
    assert seat_availability([[1, 0, 1], [0, 0, 1], [1, 1, 0]]) == (
        ["A2", "B1", "B2", "C3"],
        [66.7, 33.3, 66.7],
        [66.7, 33.3, 66.7],
    )


def test_empty():
    assert seat_availability([]) == ([], [], [])


def test_full_and_free():
    assert seat_availability([[1, 1]]) == ([], [100.0], [100.0, 100.0])
    assert seat_availability([[0], [0]]) == (["A1", "B1"], [0.0, 0.0], [0.0])


def test_more_than_26_rows():
    assert row_label(25) == "Z"
    assert row_label(26) == "AA"
    assert row_label(701) == "ZZ"
    assert seat_availability([[0]] * 27)[0][-1] == "AA1"


@pytest.mark.parametrize("grid", [[[]], [[0], [1, 0]], [[2]], [[True]]])
def test_invalid_grid(grid):
    with pytest.raises(ValueError):
        seat_availability(grid)
