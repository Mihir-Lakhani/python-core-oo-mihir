def is_valid_email(text):
    if text.count("@") != 1 or any(char.isspace() for char in text):
        return False
    local, domain = text.split("@")
    if not local or "." not in domain or ".." in text:
        return False
    if local.startswith(".") or local.endswith("."):
        return False
    for part in domain.split("."):
        if not part or part.startswith("-") or part.endswith("-"):
            return False
    return True


def is_strong_password(text):
    return (
        len(text) >= 8
        and any(char.isupper() for char in text)
        and any(char.isdigit() for char in text)
        and any(not char.isalnum() and (not char.isspace()) for char in text)
    )
