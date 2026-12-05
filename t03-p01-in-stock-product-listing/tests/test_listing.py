import subprocess
import sys
from pathlib import Path

from product_listing.listing import in_stock_names


def test_sample():
    assert in_stock_names(
        [
            {"name": "Laptop", "stock": 5},
            {"name": "Mouse", "stock": 12},
            {"name": "Webcam", "stock": 0},
        ]
    ) == ["LAPTOP", "MOUSE"]


def test_empty():
    assert in_stock_names([]) == []


def test_non_positive_stock():
    assert in_stock_names([{"name": "a", "stock": 0}, {"name": "b", "stock": -1}]) == []


def test_order_duplicates_and_original():
    products = [{"name": "a", "stock": 1}, {"name": "a", "stock": 2}]
    assert in_stock_names(products) == ["A", "A"]
    assert products[0]["name"] == "a"


def test_cli():
    result = subprocess.run(
        [sys.executable, "-B", "-m", "product_listing.listing"],
        input="1\nLaptop\n5\n",
        capture_output=True,
        text=True,
        cwd=Path(__file__).parents[1] / "src",
        timeout=10,
        check=False,
    )
    assert result.returncode == 0
    assert "['LAPTOP']" in result.stdout
