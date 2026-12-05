"""2.4 - Social Network Follow Suggestions - Intermediate

Industry scenario:
    A social app suggests people to follow by looking at who the people
    you follow are following.

Task:
    Using a dict of sets, suggest accounts the user does not follow yet,
    ranked by how many of the user's followees follow them.
    Exclude the user.

Sample input:
    follows = {
        'asha': {'ravi', 'meena', 'kiran'},
        'ravi': {'meena', 'john'},
        'meena': {'john', 'kiran', 'priya'},
        'kiran': {'asha'},
    }
    user = 'asha'

Sample output:
    [('john', 2), ('priya', 1)]

Industry skill learned:
    Set operations and graph-like thinking that underlie recommendation
    systems.
"""

def suggest_follows(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
    """Rank new accounts by mutual follows, then alphabetically for ties."""
    if user not in follows:
        raise ValueError("Unknown user: " + user)

    following = follows[user]
    counts: dict[str, int] = {}

    for followee in following:
        # Some accounts may not have their own entry in the input.
        for candidate in follows.get(followee, set()):
            if candidate != user and candidate not in following:
                counts[candidate] = counts.get(candidate, 0) + 1

    # Negative counts put the highest score first; names break ties.
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    try:
        count = int(input("Number of accounts: "))

        if count < 0:
            raise ValueError("Number of accounts cannot be negative")

        follows: dict[str, set[str]] = {}

        for i in range(count):
            account = input(f"Account {i + 1} username: ").strip()

            if not account:
                raise ValueError("Username cannot be empty")
            if account in follows:
                raise ValueError("Account already entered: " + account)

            names = input("Accounts they follow (space-separated): ").split()
            follows[account] = set(names)

        user = input("Suggest accounts for username: ").strip()
        suggestions = suggest_follows(follows, user)

        print(suggestions)

    except ValueError as error:
        print("Invalid input:", error)
