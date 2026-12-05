import re
from string import punctuation


def is_valid_email(text: str) -> bool:
    """Check a basic ASCII email address for a signup form."""
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    if re.fullmatch(pattern, text) is None or ".." in text:
        return False
    local, domain = text.split("@")
    if local.startswith(".") or local.endswith("."):
        return False
    return all(
        label and not label.startswith("-") and not label.endswith("-")
        for label in domain.split(".")
    )


def is_strong_password(text: str) -> bool:
    """Check length, uppercase, digit, and punctuation requirements."""
    return (
        len(text) >= 8
        and any(char.isupper() for char in text)
        and any(char.isdigit() for char in text)
        and any(char in punctuation for char in text)
    )
