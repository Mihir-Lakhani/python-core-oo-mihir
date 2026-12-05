"""4.2 - Patient BMI Screening - Easy

Industry scenario:
    A clinic app computes BMI at check-in and tags the patient for the doctor.

Task:
    Write bmi_and_category(weight_kg, height_m) -> tuple[float, str].
    Categories: below 18.5 Underweight, below 25 Normal, below 30 Overweight,
    otherwise Obese. Reject non-positive inputs with ValueError.

Sample input:
    bmi_and_category(70, 1.75)
    bmi_and_category(95, 1.70)

Sample output:
    (22.86, 'Normal')
    (32.87, 'Obese')

Industry skill learned:
    Returning multiple values cleanly and validating inputs at the boundary.
"""

from math import isfinite


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Return rounded BMI and the category of the unrounded measurement."""
    if not isfinite(weight_kg) or not isfinite(height_m):
        raise ValueError("Weight and height must be finite")
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive")
    bmi = weight_kg / height_m**2
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return round(bmi, 2), category


def main() -> None:
    """Read a patient's measurements and print the screening result."""
    try:
        weight = float(input("Weight in kg: "))
        height = float(input("Height in metres: "))
        print(bmi_and_category(weight, height))
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
