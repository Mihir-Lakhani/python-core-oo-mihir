# T03-P01: In-Stock Product Listing

3.1 - In-Stock Product Listing - Easy

Industry scenario:
    An e-commerce storefront must show only products that are in stock,
    with names in upper case on the banner.

Task:
    Use a list comprehension to return upper-cased names of products whose
    stock is greater than 0.

Sample input:
    [{'name': 'Laptop', 'stock': 5}, {'name': 'Mouse', 'stock': 12},
     {'name': 'Webcam', 'stock': 0}]

Sample output:
    ['LAPTOP', 'MOUSE']

Industry skill learned:
    Filtering and transforming records the Pythonic way.

## Setup

Run these commands from this problem's folder in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m pip install -r requirements-dev.txt
```

## Run

```powershell
python -m product_listing.listing
```

The command prompts for input unless the example explicitly uses command-line arguments.
Importing the library does not prompt for input or print output.

## Check

```powershell
python -m pytest -q
python -m mypy src
python -m ruff check .
python -m black --check .
```
