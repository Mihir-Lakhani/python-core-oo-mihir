import pytest

from salary_revision.revision import revise_salaries


def test_sample():
    assert revise_salaries(
        {
            "Asha": {"dept": "Eng", "salary": 80000},
            "Ravi": {"dept": "HR", "salary": 50000},
            "Meena": {"dept": "Eng", "salary": 90000},
        }
    ) == {"Asha": 88000, "Meena": 99000}


def test_empty():
    assert revise_salaries({}) == {}


def test_other_department():
    assert revise_salaries({"a": {"dept": "HR", "salary": 100}}) == {}


def test_rounding_and_original():
    employees = {"a": {"dept": "Eng", "salary": 101.0}}
    assert revise_salaries(employees) == {"a": 111}
    assert employees["a"]["salary"] == 101.0


@pytest.mark.parametrize("salary", [-1, float("nan"), float("inf")])
def test_invalid_salary(salary):
    with pytest.raises(ValueError):
        revise_salaries({"a": {"dept": "Eng", "salary": salary}})
