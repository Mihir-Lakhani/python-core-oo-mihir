"""2.1 - Hospital OPD Queue Manager - Easy

Industry scenario:
    A hospital outpatient desk registers patients in arrival order, but
    emergency cases jump to the front and cancellations happen.

Task:
    Process a list of operations on a Python list:
        register
        emergency (insert at front)
        cancel
        next (serve the first patient)

    Return who was served and who is still waiting.

Sample input:
    [('register', 'Ravi'), ('register', 'Meena'), ('emergency', 'Kiran'),
     ('next',), ('cancel', 'Meena'), ('next',)]

Sample output:
    served = ['Kiran', 'Ravi']
    waiting = []

Industry skill learned:
    Queue behavior with lists, and awareness that list.pop(0) is O(n)
    (the reason deque exists).
"""

def process_the_list(info : list[tuple[str, ...]]) -> tuple[list[str], list[str]]:
    waiting = []
    served = []

    for item in info:
        if item[0] == "register":
            waiting.append(item[1])
        elif item[0] == "emergency":
            waiting.insert(0,item[1])
        elif item[0] == "cancel":
            if item[1] in waiting: waiting.remove(item[1])
        elif item[0] == "next":
            if waiting: served.append(waiting.pop(0))

    return waiting, served

if __name__ == "__main__":
    try:
        count = int(input("Number of operations: "))

        if count < 0:
            raise ValueError("Number of operations cannot be negative")

        operations: list[tuple[str, ...]] = []

        for i in range(count):
            action = input(
                f"Operation {i + 1} (register/emergency/cancel/next): "
            ).strip().lower()

            if action == "next":
                operations.append((action,))
            elif action in ("register", "emergency", "cancel"):
                name = input("Patient name: ").strip()

                if not name:
                    raise ValueError("Patient name cannot be empty")

                operations.append((action, name))
            else:
                raise ValueError("Unknown operation: " + action)

        waiting, served = process_the_list(operations)

        print("served =", served)
        print("waiting =", waiting)

    except ValueError as error:
        print("Invalid input:", error)
