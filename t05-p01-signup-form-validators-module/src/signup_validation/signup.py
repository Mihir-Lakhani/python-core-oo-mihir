"""5.1 - Signup Form Validators Module - Easy

Industry scenario:
    Three web apps each wrote different email and password checks.
    The team creates one shared validation module.

Task:
    Create validators.py with is_valid_email(text) and is_strong_password(text).
    Passwords need at least 8 characters, one uppercase letter, one digit,
    and one symbol. In signup.py, import both and return the combined result.

Sample input:
    signup('asha@x.com', 'Passw0rd!')
    signup('asha', 'abc')

Sample output:
    {'ok': True, 'errors': []}
    {'ok': False, 'errors': ['invalid_email', 'weak_password']}

Industry skill learned:
    Writing reusable modules and importing them across files.
"""

from typing import TypedDict

from .validators import is_strong_password, is_valid_email


class SignupResult(TypedDict):
    """Validation outcome and all failed checks."""

    ok: bool
    errors: list[str]


def signup(email: str, password: str) -> SignupResult:
    """Return the combined email and password validation result."""
    errors = []
    if not is_valid_email(email):
        errors.append("invalid_email")
    if not is_strong_password(password):
        errors.append("weak_password")
    return {"ok": not errors, "errors": errors}


def main() -> None:
    """Read signup fields and display their validation result."""
    email = input("Email: ")
    password = input("Password: ")
    print(signup(email, password))


if __name__ == "__main__":
    main()
